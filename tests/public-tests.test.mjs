// Unit Tests that anyone can download never carry an answer, at any depth (ESL Stage 9 Unit 1 once held eight answers inside a skill label: ESL-LEAK-01).
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs';
const DIR = new URL('../web/content/', import.meta.url), SAFE = new Set('audio bare caption cols ctx data diff e frame head id items label lefts lhs lines listen max min minWords mode n obj options part pic pics pic prompt pts rights rows blank l say scene sec sentences set show skill step t tap teacher text title type unit units vars x y'.split(' '));
const unsafe = (x, at = '') => Array.isArray(x) ? x.flatMap(v => unsafe(v, at)) : x && typeof x === 'object' ? Object.entries(x).flatMap(([k, v]) => [...(SAFE.has(k) ? [] : [at + k]), ...unsafe(v, at + k + '.')]) : [];
test('no public Unit Test question holds a key, a reason or a model answer', () => {
  let n = 0; const bad = [];
  for (const f of fs.readdirSync(DIR).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) { const T = JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')).tests || {};
    for (const k of ['A', 'B']) for (const { fig, ...q } of T[k] || []) { n++; const u = unsafe(q); if (u.length || typeof q.skill !== 'string') bad.push(`${q.id}: ${u.join(', ') || 'skill is not a word'}`); } }
  assert.ok(n > 9000, 'tests found: ' + n); assert.deepEqual(bad, []);
  assert.deepEqual(unsafe({ skill: [{ prompt: 'x', reason: 'y', _mc: [] }] }), ['skill.reason', 'skill._mc']);   // the old leak would be caught
});

// ESL Stages 3-5 had 486 True/False questions and every key said False, also under true sentences (a bug in the authoring code)
test('True/False questions: in every course both answers are the right one often enough', () => {
  const n = {}; const walk = (x, c) => { if (Array.isArray(x)) return x.forEach(v => walk(v, c)); if (!x || typeof x !== 'object') return;
    const o = x.type === 'mcq' && (x.options || []); if (o && o.length === 2 && o.map(v => v.t).sort().join() === 'False,True' && o.some(v => v.ok)) { n[c] ||= [0, 0]; n[c][o.find(v => v.ok).t === 'True' ? 0 : 1]++; } Object.values(x).forEach(v => walk(v, c)); };
  for (const f of fs.readdirSync(DIR).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) walk(JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')), f.split('-')[0]);
  assert.ok(Object.keys(n).length >= 7); for (const [c, [t, f]] of Object.entries(n)) if (t + f >= 20) assert.ok(t / (t + f) > 0.25 && t / (t + f) < 0.75, `${c}: ${t} true, ${f} false`);
});

// eleven questions of ESL Stage 6 Unit 1 said "Listen to Track 01" and had lost their recording (ESL-LISTEN-01)
test('ESL Stages 3-9: a question that speaks of a recording has it, or the text', () => {
  const bad = []; let n = 0; const walk = x => { if (Array.isArray(x)) return x.forEach(walk); if (!x || typeof x !== 'object') return;
    if (x.id && x.prompt && /\b(listen to track|listen again|the recording)\b/i.test(x.prompt)) { n++; if (!x.listen && !x.ctx && x.type !== 'repeat') bad.push(x.id); } Object.values(x).forEach(walk); };
  for (const f of fs.readdirSync(DIR).filter(f => /^stage2[3-9]-unit\d+\.json$/.test(f))) { const u = JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')); walk(u.sections.flatMap(s => ['req', 'prac', 'adv', 'more'].flatMap(k => s[k] || []))); walk(u.tests); }
  assert.ok(n > 20, 'found: ' + n); assert.deepEqual(bad, []);
});

// a formatter for Maths had turned "enjoy + -ing" into "enjoy − ing" (TYPO-MINUS-01); the videos ("stops", "lv") are left as they are
test('ESL: no minus sign before ing, er or ed', () => {
  const bad = []; const walk = (x, p) => { if (typeof x === 'string') { if (/[−–] (?:ing|er|ed)\b/.test(x)) bad.push(p + ' ' + x.slice(0, 60)); } else if (x && typeof x === 'object') for (const k of Object.keys(x)) if (k !== 'stops' && k !== 'lv') walk(x[k], p); };
  for (const f of fs.readdirSync(DIR).filter(f => /^stage2\d-unit\d+\.json$/.test(f))) { const u = JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')); walk([u.sections, u.tests], f); }
  assert.deepEqual(bad, []);
});
