// What was still open after the review of 23 Dec 2026: typed answers of Maths 3 to 6 give a learner something to go on after a wrong answer,
// and the small screen faults on the list stay fixed. Practice only: Unit Tests, Check Progress papers and English are not touched.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { spawnSync } from 'node:child_process';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'), G = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js')), all = [];
for (const f of fs.readdirSync(path.join(ROOT, 'web/content'))) { const m = f.match(/^stage(\d+)-unit\d+\.json$/); if (!m || +m[1] > 19) continue;
  for (const s of JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')).sections) for (const k of ['req', 'prac', 'adv', 'more', 'ext']) all.push(...(s[k] || []).map(q => ({ ...q, st: +m[1] }))); }
const has = t => !!String(t || '').trim(), byId = id => all.find(q => q.id === id);

test('number and typed answers of Maths 3 to 6 have a hint and a worked reason of their own', () => {
  assert.deepEqual(all.filter(q => q.st >= 13 && q.st <= 16 && ['num', 'short'].includes(q.type) && !has(q.hint) && !has(q.reason)).map(q => q.id), []);
});
test('a wrong option that only says "No." or "Not quite" comes with a hint', () => {
  assert.deepEqual(all.filter(q => q.type === 'mcq' && (q.st < 13 || q.st > 16) && q.st > 2 && q.st !== 11 && q.st !== 12 && !has(q.hint) && q.options.some(o => !o.ok && /^(No\.|Not quite)/.test(o.fb || ''))).map(q => q.id), []);
});
test('a calculation of Maths 3 to 6 has a hint about its own numbers', () => {
  const old = /^(Use the link between multiplication and division|Use the decimal point or the ones column as a starting point|Split the first factor into tens and ones)\.$/;
  assert.deepEqual(all.filter(q => q.st >= 13 && q.st <= 16 && old.test(q.hint || '') && !(q.hint.startsWith('Split') && /^Calculate \d\d × \d\.$/.test(q.prompt))).map(q => q.id), []);
  assert.deepEqual(all.filter(q => q.st < 15 && /decimal point|power of ten/.test(q.hint || '') && !/\d\.\d/.test(JSON.stringify([q.prompt, q.answer]))).map(q => q.id), []);
});
test('the answer is inside the picture it is read from', () => {
  for (const id of ['m3u13s2r03', 'm3u13s2m02', 'm3u13s2m03', 'm3u13s2m04']) assert.equal(byId(id).fig.kind, 'ctable', id);
  const off = all.filter(q => q.st < 17 && q.type === 'short' && q.fig && q.fig.kind === 'coord').filter(q => { const m = G.answerText(q).replace(/−/g, '-').match(/\((-?[\d.]+), ?(-?[\d.]+)\)/); return m && (+m[1] < q.fig.x[0] || +m[1] > q.fig.x[1] || +m[2] < q.fig.y[0] || +m[2] > q.fig.y[1]); }); assert.deepEqual(off.map(q => q.id), []);
});
test('the hint files match the content', () => {
  for (const [t, ...a] of [['maths_hints.py', '--check'], ['maths_fig_repairs.py', '--check'], ['fig_repairs_1227.py', '--check'], ['film_cover.py', '--check'], ['extra_hints.py', '--check'], ['wording_repairs.py', '--check']]) { const r = spawnSync('python3', [path.join(ROOT, 'tools', t), ...a], { encoding: 'utf8' }); assert.equal(r.status, 0, t + '\n' + r.stdout + r.stderr); }
});
test('screen faults on the list stay fixed', () => {
  const qe = fs.readFileSync(path.join(ROOT, 'web/qengine.js'), 'utf8'), app = fs.readFileSync(path.join(ROOT, 'web/app.js'), 'utf8');
  assert.match(qe, /if \(q\.src && q\.src\.url\)/);              // "Source:" with nothing after it
  assert.match(qe, /DOUBLE-CHECK-01/); assert.match(qe, /SPELL-SHOW-01/); assert.match(app, /PAGE-RETRY-01/); assert.match(app, /REVIEW-FIRST-01/); assert.match(app, /flagged question/);
  assert.doesNotMatch(app, /(TOPIC|topic) 3\.1 (IS OPEN|is open)/);   // a guest is told the topic that is open for them
});
test('every type of question has a name: a page that lists what is left to do printed "undefined" (27 Dec 2026)', () => {
  const seen = new Set(); for (const f of fs.readdirSync(path.join(ROOT, 'web/content'))) if (/^stage\d+-unit\d+\.json$/.test(f)) JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8'), (k, v) => { if (v && v.prompt && v.type) seen.add(v.type); return v; });
  assert.deepEqual([...seen].filter(k => !G.TYPE_VI[k]), []);
});
