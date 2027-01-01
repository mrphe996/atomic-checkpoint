// node tests/test_media.mjs — who gets a signed lesson-video link (supabase/functions/media/media.js)
import assert from 'node:assert';
import fs from 'node:fs';
import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { parse, openToAll, freePlan, issuer, handle } from '../supabase/functions/media/media.js';

const PROD = 'https://camrubtiydncxqyjmkja.supabase.co', STG = 'https://condufamthngjudcdtgs.supabase.co';
const env = k => ({ SUPABASE_URL: PROD, SUPABASE_ANON_KEY: 'anon', SUPABASE_SERVICE_ROLE_KEY: 'svc' })[k] || '';
const jwt = iss => 'x.' + Buffer.from(JSON.stringify({ iss, sub: 'u1' })).toString('base64url') + '.sig';
let calls = [];
const fake = ({ user = true, own = [{ stage: 7, org_id: null }], access = false, sign = 200 } = {}) => async (url, o = {}) => {   // own: the learners of the account
  calls.push({ url, o });
  const res = (status, body) => ({ ok: status < 300, status, json: async () => body });
  if (url.endsWith('/auth/v1/user')) return res(user ? 200 : 401, { id: 'u1' });
  if (url.includes('/rest/v1/learners?')) return res(200, own);
  if (url.endsWith('/rpc/media_access')) return res(200, access);
  if (url.includes('/storage/v1/object/sign/')) return res(sign, { signedURL: '/object/sign/lesson-videos/x.mp4?token=t' });
  return res(404, {});
};

assert.deepStrictEqual(parse('sc7/3-1-2.mp4'), { stage: 7, film: 'sc7/3-1' });
assert.deepStrictEqual(parse('s7/5-2.mp4'), { stage: 17, film: 's7/5-2' });
assert.deepStrictEqual(parse('e1g/2-0.mp4'), { stage: 21, film: 'e1g/2-0' });
assert.deepStrictEqual(parse('e3/b1-1.mp4'), { stage: 23, film: 'e3/b1-1' });
for (const bad of ['../secret.mp4', 'sc7/3-1.mp4/../x', 'x7/1-1.mp4', 'sc7/1-1.pdf', 'sc10/1-1.mp4', '']) assert.strictEqual(parse(bad), null, bad);
assert.ok(openToAll(parse('sc7/1-1.mp4')) && openToAll(parse('s9/3-1-3.mp4')) && openToAll(parse('sc7/3-2.mp4')) && !openToAll(parse('sc7/1-2.mp4')) && !openToAll(parse('sc7/5-1.mp4')));
assert.ok(issuer(jwt(PROD + '/auth/v1'), env) && issuer(jwt(STG + '/auth/v1'), env).url === STG && !issuer(jwt('https://evil.supabase.co/auth/v1'), env) && !issuer('junk', env));

// the list is in step with the lessons and with the rule of shared/test-rules.js: after a change of either run node tools/media-open.mjs
execFileSync(process.execPath, [fileURLToPath(new URL('../tools/media-open.mjs', import.meta.url)), '--check'], { stdio: ['ignore', 'ignore', 'inherit'] });
// every film of every lesson has a name the gate understands, and opens for exactly the learners its lesson is open to (MEDIA-NAME-01: 196 films were refused to everyone)
{ const W = new URL('../web/content/', import.meta.url), open = new Set(), free = new Set(), all = []; let courses = 0;
  for (const f of fs.readdirSync(W)) { const m = /^stage(\d+)-unit(\d+)\.json$/.exec(f); if (!m) continue;
    JSON.parse(fs.readFileSync(new URL(f, W))).sections.forEach(s => { for (const [, k] of JSON.stringify(s).matchAll(/media\/mv\/([\w-]+\/[\w.-]+?\.mp4)/g)) { const v = parse(k); assert.ok(v && v.stage === Number(m[1]), `the gate does not understand ${k}`); all.push([k, v]);
      if (m[2] === '03' || s.id === '1.1') open.add(v.film); if (['01', '03'].includes(m[2])) free.add(v.film); if (s.id === '1.1' && k === s.lv.src.split('?')[0].replace('media/mv/', '')) { courses++; assert.ok(openToAll(v), `a guest cannot watch ${k}`); } } }); }
  assert.strictEqual(courses, 27); for (const [k, v] of all) { assert.strictEqual(openToAll(v), open.has(v.film), 'guest ' + k); assert.strictEqual(freePlan(v), free.has(v.film), 'free account ' + k); } }
// the home page offers a preview exactly where the gate gives the film: 54 of 307 units (Codex, 25 Dec 2026: a Preview button stood on every unit, PREVIEW-RIGHT-01)
{ const W = new URL('../web/content/', import.meta.url), P = createRequire(import.meta.url)('../shared/test-rules.js').FREE_UNITS; let n = 0, open = 0;
  for (const f of fs.readdirSync(W).filter(f => /^stage\d+\.json$/.test(f))) for (const u of JSON.parse(fs.readFileSync(new URL(f, W))).units.filter(u => u.ready)) {
    const s = JSON.parse(fs.readFileSync(new URL(u.id + '.json', W))).sections.find(s => s.id === u.n + '.1'), v = s && s.lv && parse(s.lv.src.split('?')[0].replace('media/mv/', '')); n++; open += !!(v && openToAll(v));
    assert.strictEqual(!!(v && openToAll(v)), P.includes(u.n), `${u.id}: the page and the gate differ`); }
  assert.deepStrictEqual([n, open], [307, 54]); }

// visitors: the whole of Unit 3 and lesson 1.1, nothing else (GUEST-UNIT-01)
for (const [f, want] of [['sc7/3-4-1.mp4', 200], ['e7/3-9.mp4', 200], ['books/c8u03.pdf', 200], ['read/m7u03.pdf', 200], ['xp/s9u03-guide.mp4', 200], ['sc7/1-2-1.mp4', 401], ['books/c8u01.pdf', 401], ['read/m7u01.pdf', 401], ['xp/s9u02-guide.mp4', 401]]) assert.strictEqual((await handle(null, { f }, env, fake()))[0], want, 'visitor ' + f);
assert.strictEqual((await handle(null, { f: 'sc7/1-1-2.mp4?v=9' }, env, fake()))[0], 200);
assert.deepStrictEqual(await handle(null, { f: 'sc7/5-2.mp4' }, env, fake()), [401, { error: 'sign_in' }]);
assert.deepStrictEqual(await handle(null, { f: '../../etc' }, env, fake()), [400, { error: 'bad_file' }]);
// a token from another project, or one the project rejects
assert.strictEqual((await handle('Bearer ' + jwt('https://evil.supabase.co/auth/v1'), { f: 'sc7/5-2.mp4' }, env, fake()))[0], 401);
assert.strictEqual((await handle('Bearer ' + jwt(PROD + '/auth/v1'), { f: 'sc7/5-2.mp4' }, env, fake({ user: false })))[0], 401);
// a learner of Stage 7 who tries: all of Units 1 and 3 of that Stage, nothing else
assert.strictEqual((await handle('Bearer ' + jwt(PROD + '/auth/v1'), { f: 'sc7/1-3.mp4' }, env, fake()))[0], 200);
for (const [f, want] of [['books/c7u01.pdf', 200], ['books/e7u03/p0004.webp', 200], ['books/e5u01/p0004.webp', 403], ['sc8/1-2.mp4', 403], ['read/m7u01.pdf', 200], ['xp/s7u03-guide.mp4', 200], ['books/c7u02.pdf', 403], ['read/m7u05.pdf', 403], ['xp/s7u02-guide.mp4', 403]]) assert.strictEqual((await handle('Bearer ' + jwt(PROD + '/auth/v1'), { f }, env, fake()))[0], want, f);
assert.strictEqual((await handle('Bearer ' + jwt(PROD + '/auth/v1'), { f: 'sc7/3-4-1.mp4' }, env, fake()))[0], 200);
assert.deepStrictEqual(await handle('Bearer ' + jwt(PROD + '/auth/v1'), { f: 'sc7/5-2.mp4' }, env, fake()), [403, { error: 'not_in_your_courses' }]);
// it is the Stage of one of the account's learners that counts, not the account: a school's learner has the subjects of the school only, and everybody has the lessons of a visitor (TRY-RIGHT-01)
for (const [own, want] of [[[{ stage: 8 }], 403], [[{ stage: 8 }, { stage: 7 }], 200], [[{ stage: null }], 200], [[{ stage: 7, org_id: 5 }], 403], [[], 403]]) {
  for (const f of ['sc7/1-2-1.mp4', 's7/1-2.mp4', 'e7/1-2.mp4', 'books/c7u01.pdf', 'read/m7u01.pdf']) assert.strictEqual((await handle('Bearer ' + jwt(PROD + '/auth/v1'), { f }, env, fake({ own })))[0], want, `${f} for ${JSON.stringify(own)}`);
  for (const f of ['sc7/3-1-2.mp4', 'sc7/3-2-1.mp4', 'books/c7u03.pdf', 'xp/s7u01-guide.mp4']) assert.strictEqual((await handle('Bearer ' + jwt(PROD + '/auth/v1'), { f }, env, fake({ own })))[0], 200, f); }
assert.strictEqual((await handle('Bearer ' + jwt(PROD + '/auth/v1'), { f: 'sc7/1-2-1.mp4' }, env, fake({ own: [{ stage: 8 }], access: true })))[0], 200, 'a bought course of another Stage');
// asked with the learner's own token, and only for the learners the server of the tests lets this account sit for (ownsLearner)
calls = []; await handle('Bearer ' + jwt(STG + '/auth/v1'), { f: 'sc7/1-2-1.mp4' }, env, fake()); const own = calls.find(c => c.url.includes('/rest/v1/learners?'));
assert.ok(own.url.startsWith(STG) && own.url.includes('or=(parent_id.eq.u1,and(user_id.eq.u1,consent_status.neq.pending))') && own.o.headers.Authorization.startsWith('Bearer x.'));
// the course: checked against the project that issued the token, with the learner's own token
calls = [];
const [s, b] = await handle('Bearer ' + jwt(STG + '/auth/v1'), { f: 's7/5-2.mp4' }, env, fake({ access: true }));
assert.strictEqual(s, 200); assert.strictEqual(b.url, PROD + '/storage/v1/object/sign/lesson-videos/x.mp4?token=t');
const acc = calls.find(c => c.url.endsWith('/rpc/media_access'));
assert.ok(acc.url.startsWith(STG) && JSON.parse(acc.o.body).p_stage === 17 && acc.o.headers.Authorization.startsWith('Bearer x.'));
const sg = calls.find(c => c.url.includes('/object/sign/'));
assert.ok(sg.url === PROD + '/storage/v1/object/sign/lesson-videos/s7/5-2.mp4' && sg.o.headers.Authorization === 'Bearer svc' && JSON.parse(sg.o.body).expiresIn === 14400);
// a video that is not there
assert.strictEqual((await handle(null, { f: 'sc7/1-1-9.mp4' }, env, fake({ sign: 400 })))[0], 404);
// documents: books, page images, reading packs, experiment media (bucket lesson-docs)
assert.deepStrictEqual(parse('books/c7u03.pdf'), { stage: 17, unit: 3, doc: 'books' });
assert.deepStrictEqual(parse('books/e8u12/p0005.webp'), { stage: 28, unit: 12, doc: 'books' });
assert.deepStrictEqual(parse('read/m5u02.pdf'), { stage: 15, unit: 2, doc: 'read' });
assert.deepStrictEqual(parse('xp/s7u05-guide.mp4'), { stage: 7, unit: 5, doc: 'xp' });
for (const bad of ['books/c7u03.exe', 'books/x7u03.pdf', 'books/c7u03/../../a.pdf', 'read/c7u03.pdf', 'xp/s7u05-other.mp4', 'books/index.json']) assert.strictEqual(parse(bad), null, bad);
assert.ok(openToAll(parse('xp/s4u01-guide.mp4')) && openToAll(parse('xp/s4u03-guide.mp4')) && !openToAll(parse('xp/s4u02-guide.mp4')) && !openToAll(parse('books/s7u01.pdf')) && !openToAll(parse('read/m7u01.pdf')));
assert.strictEqual((await handle(null, { f: 'books/s7u01.pdf' }, env, fake()))[0], 401, 'a visitor gets no book but that of Unit 3');
calls = [];
assert.strictEqual((await handle('Bearer ' + jwt(PROD + '/auth/v1'), { f: 'books/c7u03/p0002.webp' }, env, fake()))[0], 200, 'free plan: Unit 3 book pages');
assert.ok(calls.find(c => c.url.includes('/object/sign/')).url.endsWith('/sign/lesson-docs/books/c7u03/p0002.webp'));
assert.deepStrictEqual(await handle('Bearer ' + jwt(PROD + '/auth/v1'), { f: 'read/m7u05.pdf' }, env, fake()), [403, { error: 'not_in_your_courses' }]);
assert.strictEqual((await handle('Bearer ' + jwt(PROD + '/auth/v1'), { f: 'read/m7u05.pdf' }, env, fake({ access: true })))[0], 200);
// on staging: a file of its own store first (a film being tried out), everything else from production's gate, asked with the learner's own token
const envS = k => ({ SUPABASE_URL: STG, SUPABASE_ANON_KEY: 'anon', SUPABASE_SERVICE_ROLE_KEY: 'svc' })[k] || '', staged = has => async (url, o) => {
  if (url === PROD + '/functions/v1/media') { calls.push({ url, o }); return { ok: true, status: 200, json: async () => ({ url: PROD + '/signed' }) }; }
  return fake({ access: true, sign: has ? 200 : 404 })(url, o); };
const ask = has => handle('Bearer ' + jwt(STG + '/auth/v1'), { f: 'sc7/9-4-3.mp4?v=1' }, envS, staged(has));
assert.deepStrictEqual(await ask(true), [200, { url: STG + '/storage/v1/object/sign/lesson-videos/x.mp4?token=t' }]);
calls = []; assert.deepStrictEqual(await ask(false), [200, { url: PROD + '/signed' }]);
const nx = calls.find(c => c.url === PROD + '/functions/v1/media'); assert.ok(JSON.parse(nx.o.body).f === 'sc7/9-4-3.mp4' && nx.o.headers.Authorization.startsWith('Bearer x.'));
calls = []; assert.strictEqual((await handle(null, { f: 'sc7/9-4-3.mp4' }, envS, staged(false)))[0], 401); assert.ok(!calls.length, 'a visitor is refused before anything is asked');
assert.strictEqual((await handle('Bearer ' + jwt(PROD + '/auth/v1'), { f: 's7/5-2.mp4' }, env, fake({ access: true, sign: 404 })))[0], 404);   // production itself asks nobody else
console.log('media ok');
