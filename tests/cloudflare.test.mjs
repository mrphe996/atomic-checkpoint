// The site on Cloudflare (CF-MOVE-01, the owner, 2 January 2027): sound in pieces for iPhone and iPad, the same headers and redirects as vercel.json,
// no paid book among the files that go online, the limits of the free plan, and the settings of both sites. node tests/cloudflare.test.mjs
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
const ROOT = new URL('..', import.meta.url).pathname; process.chdir(ROOT);
let bad = 0; const ok = (c, m) => { console.log((c ? 'PASS' : 'FAIL') + '  ' + m); if (!c) bad++; };

// 1. Sound: the store of Cloudflare knows no Range and gives no length (200, the whole file); Safari plays only what can be sent in pieces
const worker = (await import('../cloudflare/worker.js')).default, FILE = 'abcdefghij';
const store = { seen: [], async fetch(r) { this.seen.push(r.headers.get('Range')); const h = { 'Content-Type': 'audio/mpeg', ETag: '"v1"' };
  if (!new URL(r.url).pathname.endsWith('/a.mp3')) return new Response('no', { status: 404 }); if (r.headers.get('If-None-Match') === '"v1"') return new Response(null, { status: 304, headers: h }); return new Response(r.method === 'HEAD' ? null : FILE, { headers: h }); } };
const ask = async (headers = {}, name = 'a.mp3', method = 'GET') => { const r = await worker.fetch(new Request('https://x.test/media/' + name, { method, headers }), { ASSETS: store }); return [r.status, await r.text(), r.headers.get('Content-Range'), r.headers.get('Content-Length'), r.headers.get('Accept-Ranges')]; };
const same = async (a, b, m) => { const x = JSON.stringify(await a), y = JSON.stringify(b); ok(x === y, `${m}${x === y ? '' : ` – got ${x}, want ${y}`}`); };
await same(ask({ Range: 'bytes=0-1' }), [206, 'ab', 'bytes 0-1/10', '2', 'bytes'], 'the first two bytes, as Safari asks before it plays');
await same(ask({ Range: 'bytes=0-' }), [206, FILE, 'bytes 0-9/10', '10', 'bytes'], 'from the start, as Chrome asks');
await same(ask({ Range: 'bytes=4-6' }), [206, 'efg', 'bytes 4-6/10', '3', 'bytes'], 'a piece in the middle');
await same(ask({ Range: 'bytes=7-99' }), [206, 'hij', 'bytes 7-9/10', '3', 'bytes'], 'an end past the file stops at its last byte');
await same(ask({ Range: 'bytes=-3' }), [206, 'hij', 'bytes 7-9/10', '3', 'bytes'], 'the last three bytes');
await same(ask({ Range: 'bytes=-99' }), [206, FILE, 'bytes 0-9/10', '10', 'bytes'], 'more last bytes than the file has');
await same(ask({ Range: 'bytes=10-' }), [416, '', 'bytes */10', null, 'bytes'], 'past the end: 416 with the size');
await same(ask({ Range: 'bytes=-0' }), [416, '', 'bytes */10', null, 'bytes'], 'the last zero bytes: 416');
for (const r of ['bytes=0-1,4-5', 'bytes=5-2', 'bytes=-', 'bytes=a-b', 'items=0-1']) await same(ask({ Range: r }), [200, FILE, null, null, 'bytes'], `"${r}": the whole file`);
await same(ask({ Range: 'bytes=0-1', 'If-Range': '"v0"' }), [200, FILE, null, null, 'bytes'], 'the file changed since the first piece: the whole new file, never two halves of two files');
await same(ask({ Range: 'bytes=0-1', 'If-Range': '"v1"' }), [206, 'ab', 'bytes 0-1/10', '2', 'bytes'], 'the file is the same: the piece');
await same(ask(), [200, FILE, null, null, 'bytes'], 'without Range: the whole file');
await same(ask({ Range: 'bytes=0-1' }, 'a.mp3', 'HEAD'), [200, '', null, null, 'bytes'], 'HEAD: no body');
await same(ask({ 'If-None-Match': '"v1"', Range: 'bytes=0-1' }), [304, '', null, null, 'bytes'], 'a copy that is still good: 304');
await same(ask({ Range: 'bytes=0-1' }, 'none.mp3'), [404, 'no', null, null, null], 'a file that is not there: 404');
ok(store.seen.every(x => x === null), 'the store is never asked for a piece');

// 1b. The AI model (AI-CF-01): only our own functions reach it, with a key whose SHA-256 stands in the settings
const { createHash } = await import('node:crypto'), asked = [], DOOR = createHash('sha256').update('right').digest('hex'), say = console.error; console.error = () => {};
const AI = { async run(model, q) { asked.push([model, q]); if (q.boom) throw new Error('the free share of the day is used up'); return { choices: [{ message: { content: '{}' } }] }; } };
const ai = async (key, { method = 'POST', body = { messages: [1] }, env = { AI, AI_DOOR: DOOR } } = {}) => { const r = await worker.fetch(new Request('https://x.test/ai', { method, headers: key ? { Authorization: 'Bearer ' + key } : {}, body: method === 'POST' ? JSON.stringify(body) : undefined }), { ASSETS: store, ...env }); return [r.status, await r.text()]; };
for (const [m, a] of [['another key', ['wrong']], ['no key', ['']], ['the SHA-256 itself is no key', [DOOR]], ['no SHA-256 in the settings', ['right', { env: { AI, AI_DOOR: '' } }]], ['not a question', ['right', { method: 'GET' }]]]) await same(ai(...a), [404, ''], `/ai, ${m}: 404`);
ok(!asked.length, 'and the model is not asked');
await same(ai('right'), [200, '{"choices":[{"message":{"content":"{}"}}]}'], '/ai with the key: the answer of the model');
await same(asked, [['@cf/google/gemma-4-26b-a4b-it', { messages: [1] }]], 'the question goes to the chosen model as it came');
await same(ai('right', { body: { boom: 1 } }), [502, ''], 'the model fails: 502, nothing else breaks'); console.error = say;

// 2. The same headers and redirects as on Vercel, as long as both run
const V = JSON.parse(fs.readFileSync('vercel.json', 'utf8')), glob = s => s.replace('(.*)', '*').replace('(stage-.*)', 'stage-*');
const rules = {}; let at; for (const l of fs.readFileSync('web/_headers', 'utf8').split('\n')) { if (/^\S/.test(l) && l[0] !== '#') rules[at = l.trim()] = {}; else if (/^\s+\S/.test(l)) { const i = l.indexOf(':'); rules[at][l.slice(0, i).trim()] = l.slice(i + 1).trim(); } }
const want = Object.fromEntries(V.headers.map(h => [glob(h.source), Object.fromEntries(h.headers.map(x => [x.key, x.value]))]));
const own = Object.keys(rules).filter(k => !want[k]); ok(JSON.stringify(Object.fromEntries(Object.entries(rules).filter(([k]) => want[k]))) === JSON.stringify(want), `web/_headers says what vercel.json says (${Object.keys(want).length} rules)`);
ok(own.length === 1 && /workers\.dev/.test(own[0]) && rules[own[0]]['X-Robots-Tag'] === 'noindex', 'and keeps the trial address out of the search engines');
ok(fs.readFileSync('web/_headers', 'utf8').split('\n').every(l => l.length < 2000), 'no header line is over the 2,000 characters that Cloudflare takes');
ok(fs.readFileSync('web/_redirects', 'utf8').split('\n').filter(l => l && l[0] !== '#').join('|') === V.redirects.map(r => `${glob(r.source)} ${r.destination} 301`).join('|'), 'web/_redirects says what vercel.json says');

// 3. What goes online: never a paid book, and within the limits of the free plan (20,000 files, 25 MiB a file)
const git = (...a) => execFileSync('git', a, { encoding: 'utf8', maxBuffer: 1 << 26 }), files = git('ls-files', '-z', 'web').split('\0').filter(Boolean);
const box = fs.mkdtempSync(path.join(os.tmpdir(), 'cf-ignore-')); git('init', '-q', box); fs.copyFileSync('web/.assetsignore', path.join(box, '.gitignore'));   // the file is read like a .gitignore that stands in web/
const shut = new Set(execFileSync('git', ['-C', box, 'check-ignore', '--no-index', '--stdin', '-z'], { input: files.map(f => f.slice(4)).join('\0'), encoding: 'utf8', maxBuffer: 1 << 26 }).split('\0').filter(Boolean).map(f => 'web/' + f)); fs.rmSync(box, { recursive: true });
const secret = fs.readFileSync('tools/private-files.txt', 'utf8').split('\n').filter(f => /^web\/media\/(books|read|xp)\/.+\.(pdf|webp|jpg|mp4)$/.test(f)), here = new Set(files);
const open = secret.filter(f => here.has(f) && !shut.has(f)), lost = files.filter(f => shut.has(f) && !secret.includes(f)), up = files.filter(f => !shut.has(f));
ok(secret.length > 5000 && !open.length, `none of the ${secret.length} private files goes online, also when the build forgets to remove them ${open.slice(0, 3)}`);
ok(!lost.length, `and nothing else is held back ${lost.slice(0, 3)}`);
ok(up.length + 400 < 19800, `${up.length} files and the 390 that the build adds (380 pages for search engines) go online; the free plan takes 20,000 (near the limit: Workers Paid, or join small files)`);
ok(up.every(f => fs.statSync(f).size < 25 * 1048576), 'no file is over 25 MiB');

// 4. The settings: which site is it, and does it speak with its own database
const host = env => JSON.parse(execFileSync(process.execPath, ['--input-type=module', '-e', "const h = await import('./tools/host.mjs'); console.log(JSON.stringify([h.hosted, h.production, h.branch, h.sha]))"], { env: { PATH: process.env.PATH, ...env }, encoding: 'utf8' }));
await same(host({}), [false, false, '', ''], 'on our own machine: no host, every file stays');
await same(host({ VERCEL: '1', VERCEL_ENV: 'production', VERCEL_GIT_COMMIT_REF: 'main', VERCEL_GIT_COMMIT_SHA: 'abc' }), [true, true, 'main', 'abc'], 'Vercel, production');
await same(host({ VERCEL: '1', VERCEL_ENV: 'preview', VERCEL_GIT_COMMIT_REF: 'staging', VERCEL_GIT_COMMIT_SHA: 'abc' }), [true, false, 'staging', 'abc'], 'Vercel, trial site');
await same(host({ WORKERS_CI: '1', WORKERS_CI_BRANCH: 'main', WORKERS_CI_COMMIT_SHA: 'abc' }), [true, true, 'main', 'abc'], 'Cloudflare, production');
await same(host({ WORKERS_CI: '1', WORKERS_CI_BRANCH: 'staging', WORKERS_CI_COMMIT_SHA: 'abc' }), [true, false, 'staging', 'abc'], 'Cloudflare, trial site');
const tmp = path.join(os.tmpdir(), `cf-config-${process.pid}.js`), config = env => { execFileSync(process.execPath, ['tools/write-config.mjs'], { env: { PATH: process.env.PATH, CONFIG_OUT: tmp, ...env }, stdio: 'pipe' }); const t = fs.readFileSync(tmp, 'utf8'); fs.rmSync(tmp); return JSON.parse(t.slice(t.indexOf('{'), t.indexOf('\n};') + 2)); };
const live = config({ WORKERS_CI: '1', WORKERS_CI_BRANCH: 'main', WORKERS_CI_COMMIT_SHA: 'abcdefghi' }), trial = config({ WORKERS_CI: '1', WORKERS_CI_BRANCH: 'staging' }), at2 = c => [c.supabaseUrl, c.apiBase, c.signupUrl].map(u => (/^https:\/\/([a-z]{20})\.supabase\.co/.exec(u) || [])[1]).join();
ok(live.env === 'production' && live.mode === 'live' && at2(live) === Array(3).fill('camrubtiydncxqyjmkja').join() && live.directSignup && live.payos && live.cardPay === 'off' && live.release === 'abcdefg', 'main speaks with the production database only');
ok(trial.env === 'test' && trial.mode === 'live' && at2(trial) === Array(3).fill('condufamthngjudcdtgs').join() && trial.cardPay === 'dodo', 'staging speaks with the trial database only');
ok([live, trial].every(c => /^sb_publishable_/.test(c.supabaseAnonKey)) && live.supabaseAnonKey !== trial.supabaseAnonKey, 'each with its own public key (sb_publishable_, the one that stands in config.js of the site)');
ok(config({}).mode === 'demo', 'on our own machine: the demo, no server');
const wr = JSON.parse(fs.readFileSync('wrangler.jsonc', 'utf8').replace(/^\s*\/\/.*$/gm, '')); ok(wr.name === 'camday' && wr.env.staging.name === 'camday-staging' && wr.assets.directory === 'web', 'wrangler.jsonc: camday and camday-staging, the folder web');
ok(wr.ai.binding === 'AI' && wr.env.staging.ai.binding === 'AI' && wr.assets.run_worker_first.includes('/ai') && /^[0-9a-f]{64}$/.test(wr.env.staging.vars.AI_DOOR) && /^([0-9a-f]{64})?$/.test(wr.vars.AI_DOOR) && wr.vars.AI_DOOR !== wr.env.staging.vars.AI_DOOR, 'the door to the AI: each site has a key of its own');
console.log(bad ? `${bad} FAILED` : 'all ok'); process.exit(bad ? 1 : 0);
