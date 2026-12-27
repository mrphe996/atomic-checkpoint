// The reasoning questions in the Core of Primary Science Stages 3-6 (content/authoring/science_primary_reasoning):
// the lessons hold what the source says, right sample answers pass, wrong ones do not, every slip shows its own feedback.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import { createRequire } from 'node:module'; import { execFileSync } from 'node:child_process';
const G = createRequire(import.meta.url)('../shared/grade-core.js'); const ROOT = new URL('..', import.meta.url).pathname;
const lessons = []; let L, q;
for (const st of [3, 4, 5, 6]) for (const line of fs.readFileSync(`${ROOT}content/authoring/science_primary_reasoning/s${st}.txt`, 'utf8').split('\n')) {
  if (line[0] === '@') { const [file, sid] = line.slice(2).split(' '); L = { st, file, sid, q: [] }; lessons.push(L); }
  else if (line[0] === '?') L.q.push(q = { ok: [], no: [] });
  else if (line[0] === '+') q.ok.push(line.slice(2)); else if (/^x /.test(line)) q.no.push(line.slice(2));
}
const files = {}; const load = f => files[f] ||= JSON.parse(fs.readFileSync(`${ROOT}web/content/${f}.json`, 'utf8'));
const each = fn => { for (const l of lessons) { const s = load(l.file).sections.find(x => x.id === l.sid); s.req.slice(6).forEach((x, i) => fn(x, l, s, l.q[i])); } };
test('94 lessons hold the questions of the source files', () => { assert.equal(lessons.length, 94); execFileSync('python3', [`${ROOT}tools/science_reasoning.py`, '--check']); });
test('shape: Core keeps 8, one right answer, feedback everywhere, pictures in Stages 3-4', () => each((x, l, s) => {
  const at = `${l.file} ${x.id}`; assert.equal(s.req.length, 8, at); assert.match(x.id, /r(09|10)$/, at); assert.ok(x.hint && x.reason && x.prompt, at);
  if (x.type === 'mcq') { assert.equal(x.options.filter(o => o.ok).length, 1, at); assert.ok(x.options.every(o => o.t && o.fb), at); assert.equal(new Set(x.options.map(o => o.t)).size, x.options.length, at);
    if (l.st < 5) { assert.ok(x.options.every(o => o.e), at); assert.equal(new Set(x.options.map(o => o.e)).size, x.options.length, at + ' same picture twice'); } }
  if (l.st < 5) assert.equal(x.type, 'mcq', at);
  if (x.data) assert.ok(x.data.rows.every(r => r.length === x.data.head.length), at + ' table row');
}));
test('numbers: the answer passes, each slip fails with its own feedback', () => each((x, l) => { if (x.type !== 'num') return;
  assert.equal(G.grade(x, { v: String(x.answer), u: x.bare ? '' : x.unit }).ok, true, x.id); if (!x.bare) assert.equal(G.grade(x, { v: String(x.answer), u: x.units.find(u => u !== x.unit) }).ok, false, x.id);
  for (const e of x.errs) { const g = G.grade(x, { v: String(e.v), u: x.bare ? '' : x.unit }); assert.equal(g.ok, false, x.id + ' ' + e.v); assert.ok(JSON.stringify(g).includes(e.fb.slice(0, 30)), x.id + ' feedback ' + e.v); } }));
const passes = (x, a) => { const m = G.grade(x, a); return m.ok || !!m.ask && !!x.follow; };   // the key words are there: the learner chooses the sentence (REVERSED-1227)
test('explanations: right samples and the model pass, wrong ones do not', () => { const bad = []; each((x, l, s, src) => { if (x.type !== 'explain') return; assert.ok(src.ok.length >= 3 && src.no.length >= 3, x.id);
  for (const a of [x.model, ...src.ok]) if (!passes(x, a)) bad.push(`${x.id} should pass: ${a}`); for (const a of src.no) if (passes(x, a)) bad.push(`${x.id} should fail: ${a}`); }); assert.deepEqual(bad, []); });
