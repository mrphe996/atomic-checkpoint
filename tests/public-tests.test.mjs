// Unit Tests that anyone can download never carry an answer, at any depth (ESL Stage 9 Unit 1 once held eight answers inside a skill label: ESL-LEAK-01).
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import { createRequire } from 'node:module'; import { lessonText } from '../tools/esl_apply.mjs';
const Core = createRequire(import.meta.url)('../shared/grade-core.js');
const DIR = new URL('../web/content/', import.meta.url), SAFE = new Set('audio bare caption cols ctx data diff e fixed frame head id items label lefts lhs lines listen max min minWords mode move n obj options part pic pics pic prompt pts rights rows blank l say scene sec sentences set show skill step t tap teacher text title type unit units vars x y'.split(' '));
const unsafe = (x, at = '') => Array.isArray(x) ? x.flatMap(v => unsafe(v, at)) : x && typeof x === 'object' ? Object.entries(x).flatMap(([k, v]) => [...(SAFE.has(k) ? [] : [at + k]), ...unsafe(v, at + k + '.')]) : [];
test('no public Unit Test question holds a key, a reason or a model answer', () => {
  let n = 0; const bad = [];
  for (const f of fs.readdirSync(DIR).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) { const T = JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')).tests || {};
    for (const k of ['A', 'B']) for (const { fig, ...q } of T[k] || []) { n++; const u = unsafe(q); if (u.length || typeof q.skill !== 'string') bad.push(`${q.id}: ${u.join(', ') || 'skill is not a word'}`); } }
  assert.ok(n > 9000, 'tests found: ' + n); assert.deepEqual(bad, []);
  assert.deepEqual(unsafe({ skill: [{ prompt: 'x', reason: 'y', _mc: [] }] }), ['skill.reason', 'skill._mc']);   // the old leak would be caught
});

// the authors' working notes stood in the files that everybody can open (NOTES-PUBLIC-01): they belong in content/private/notes
test('no public lesson file carries a working note on a question, or names a Unit Test question', () => {
  const bad = []; const walk = (x, f) => { if (typeof x === 'string') return /unit tests? [AB]\b|\btests? [AB]q?\d|v3[AB]q\d/i.test(x) && bad.push(`${f}: ${x.slice(0, 40)}`); if (!x || typeof x !== 'object') return;
    if (x.id && x.type && x.prompt && 'note' in x) bad.push(`${f} ${x.id}: note`); for (const k in x) if (k !== 'tests') walk(x[k], f); };
  for (const f of fs.readdirSync(DIR).filter(f => /^stage.*\.json$/.test(f))) walk(JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')), f);
  assert.deepEqual(bad.slice(0, 20), []);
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

// one keyword chose the pictures: "Match the words" brought a football (441 questions), an island a volcano (ESL-PIC-01)
test('ESL Stages 3-9: a drawing shows a thing that the question or its text names; a writing task does not repeat its number and marks', () => {
  const T = JSON.parse(fs.readFileSync(new URL('../content/authoring/esl_pics.json', import.meta.url), 'utf8')), by = {}, bad = []; let n = 0; for (const [w, d] of Object.entries(T.words)) (by[d] ||= []).push(w);
  for (const w of ['match', 'picture', 'paper', 'game', 'word', 'letter']) assert.ok(!T.words[w], w + ' is a word of instructions');
  for (const f of fs.readdirSync(DIR).filter(f => /^stage2[3-9]-unit\d+\.json$/.test(f))) { const [, st, un] = f.match(/^stage(\d+)-unit(\d+)/), u = JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8'));
    for (const q of [...u.sections.flatMap(s => ['req', 'prac', 'adv', 'more'].flatMap(k => s[k] || [])), ...u.tests.A, ...u.tests.B]) {
      if (/^(Q\d+ )?\(\d+ marks?\)/.test(q.prompt)) bad.push(q.id + ' number and marks in the task');
      if (!q.fig) continue; if (q.fig.kind === 'sciCards') bad.push(q.id + ' old keyword picture'); if (q.fig.src !== 'sf') continue; n++; if (q.listen?.pics?.length) bad.push(q.id + ' the recording has its own pictures');
      const d = q.fig.art[0][0].slice(1), text = ' ' + `${q.ctx || ''} ${q.prompt}`.toLowerCase().match(/[a-z]+/g).join(' ') + ' ', key = `${st}.${+un}|${(q.ctx || '').split('\n')[0].slice(0, 75)}`;
      if (T.texts[key] !== d && !(by[d] || []).some(w => text.includes(` ${w} `))) bad.push(`${q.id} ${d}`); } }
  assert.ok(n > 5000, 'drawings found: ' + n); assert.deepEqual(bad, []);
});

test('Listen and say cards: after two wrong tries the learner sees words, never a pattern', () => {
  const bad = []; let n = 0; for (const f of fs.readdirSync(DIR).filter(f => /^stage2\d-unit\d+\.json$/.test(f))) for (const s of JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')).sections) for (const k of ['req', 'prac', 'adv', 'more']) for (const q of s[k] || []) for (const g of q.segs || []) { n++; if (!g.accept.some(a => a[0] !== '/')) bad.push(q.id); }
  assert.ok(n > 40, 'cards found: ' + n); assert.deepEqual(bad, []);
  assert.doesNotMatch(fs.readFileSync(new URL('../web/qengine.js', import.meta.url), 'utf8'), /The answer: ' \+ g\.accept\[0\]/);
});

// "Find the mistake: The poverty is …" was marked right with the mistake in it: the marker ignores an article at the start (ESL-ARTICLE-01)
test('ESL: the wrong sentence of a "find the mistake" question is never accepted', () => {
  const bad = []; let n = 0; for (const f of fs.readdirSync(DIR).filter(f => /^stage2[3-9]-unit\d+\.json$/.test(f))) for (const s of JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')).sections) for (const k of ['req', 'prac', 'adv', 'more']) for (const q of s[k] || [])
    if (q.type === 'short' && /mistake|correct/i.test(q.prompt)) for (const [, w] of q.prompt.matchAll(/“([^”]{12,})”/g)) { n++; if (Core.grade(q, w).ok) bad.push(q.id); }
  assert.ok(n > 300, 'sentences found: ' + n); assert.deepEqual(bad, []);
});

// "Read “My role model” again. …" stood alone: the child had to leave the question to find the text (about 200 questions of Stages 3-9, ESL-TEXT-01)
test('ESL Stages 3-9: a question that names the lesson text shows it', () => {
  const bad = fs.readdirSync(DIR).filter(f => /^stage2[3-9]-unit\d+\.json$/.test(f)).filter(f => lessonText(JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8'))));
  assert.deepEqual(bad, [], 'run: node tools/esl_apply.mjs --texts');
});
test('ESL Stages 3-9: a question that asks why we say something has no recording above it', () => {
  const bad = []; for (const f of fs.readdirSync(DIR).filter(f => /^stage2[3-9]-unit\d+\.json$/.test(f))) for (const s of JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')).sections) for (const k of ['req', 'prac', 'adv', 'more']) for (const q of s[k] || []) if (q.listen && /why (do|don't|can't) we say/i.test(q.prompt)) bad.push(q.id);
  assert.deepEqual(bad, []);
});
// Codex U11, U12 (24 Dec 2026): the bar next to "Multiplying by 0.75 is the same as …" said "−25%" (FIG-ANSWER-01)
test('a bar picture beside a multiplier does not show the change it asks for', () => {
  const bad = []; let n = 0; for (const f of fs.readdirSync(DIR).filter(f => /^stage1\d-unit\d+\.json$/.test(f))) { const T = JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')).tests || {};
    for (const k of ['A', 'B']) for (const q of T[k] || []) if (q.fig && q.fig.kind === 'bars' && /multipl\w+ (a value |an amount )?by [01]\.\d|is multiplied by/i.test(q.prompt)) { n++; if (q.fig.rows.some(r => r.segs.some(g => /^[−+-]/.test(g.t)))) bad.push(q.id); } }
  assert.ok(n >= 5, 'questions found: ' + n); assert.deepEqual(bad, []);
});
// three tables to sort had lost one of the choices that their question names (CLASS-ONE-01)
test('every course: a table to sort offers two choices or more', () => {
  let n = 0; const bad = [], walk = x => { if (Array.isArray(x)) return x.forEach(walk); if (!x || typeof x !== 'object') return; if (x.type === 'grid' && x.mode === 'classify') { n++; if (new Set(x.cols).size < 2) bad.push(x.id); } Object.values(x).forEach(walk); };
  for (const f of fs.readdirSync(DIR).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) walk(JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')));
  assert.ok(n > 500, 'tables found: ' + n); assert.deepEqual(bad, []);
});
test('a graph task of a Unit Test can be done by touch: a press moves a point to every number of its table (GRAPH-PAPER-MOVE-01)', () => {
  let n = 0;
  for (const f of fs.readdirSync(DIR).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) for (const q of Object.values(JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')).tests || {}).flat()) if (q.type === 'graph' && q.data) { n++;
    const at = q.data.rows.flatMap(r => r.slice(1)).map(v => (Number(v) - q.y.min)), d = Core.between(q)[1] || q.y.step; assert.ok(at.every(v => Math.abs(v / d - Math.round(v / d)) < 1e-9), `${q.id}: ${at} by ${d}`); }
  assert.ok(n > 3, 'found: ' + n);
});
// the screen mixed the options of a question, the printed sheets did not (OPT-ORDER-01)
test('options are mixed by one rule for screen and paper: letters in order, a fixed question as written, the same order each time', () => {
  const o = t => ({ options: t.map(x => ({ t: x })) }), at = (q, s) => Core.optOrder(q, s).map(i => q.options[i].t).join('');
  assert.equal(at(o(['R', 'P', 'Q']), 'x'), 'PQR'); assert.equal(at({ ...o(['one', 'two', 'three']), fixed: true }, 'x'), 'onetwothree');
  const q = o(['one', 'two', 'three', 'four']), seen = [0, 0, 0, 0]; for (let i = 0; i < 400; i++) { assert.equal(at(q, 'p' + i), at(q, 'p' + i)); seen[Core.optOrder(q, 'p' + i).indexOf(0)]++; }
  assert.ok(seen.every(n => n > 60 && n < 140), 'each place is used about equally: ' + seen);
});
// a learner weak in one objective could pass one paper and fail the other: 19 units asked an objective for 6 to 12 marks more in one of them (AB-WEIGHT-PARITY-01)
test('Science and Mathematics 7 to 9: Paper A and Paper B of a unit give each objective about the same marks, and both ask every goal of the unit', () => {
  const marks = P => P.reduce((o, q) => ({ ...o, [q.obj]: (o[q.obj] || 0) + q.pts }), {}), far = [];
  for (const f of fs.readdirSync(DIR).filter(f => /^stage1?[789]-unit\d+\.json$/.test(f))) { const { objectives, tests: { A, B } } = JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')), a = marks(A), b = marks(B);
    const shift = Object.keys({ ...a, ...b }).reduce((s, o) => s + Math.abs((a[o] || 0) - (b[o] || 0)), 0) / 2; if (shift > 5 || A.length !== 25 || B.length !== 25) far.push(`${f}: ${shift}`);
    const lost = Object.keys(objectives).filter(o => !a[o] || !b[o]); if (lost.length) far.push(`${f}: a paper does not ask ${lost}`); }   // Science 7 Unit 6, Paper B asked nothing about how the particle model developed (GOAL-LOST-01)
  assert.deepEqual(far, []);
});
// an option that says that nothing is wrong was only a filler (NOTHING-WRONG-01)
for (const [n, name] of [[17, 'Mathematics 7'], [18, 'Mathematics 8'], [19, 'Mathematics 9'], [7, 'Science 7'], [8, 'Science 8'], [9, 'Science 9']]) test(`${name}: an option that says that nothing is wrong is the right one often enough`, () => {
  const says = /^(?:nothing is wrong|nothing:|(?:there is )?no mistake|(?:he|she|they) (?:has |have )?made no mistake|(?:he|she) is right|her line is right|his method is right|yes\b)/i, c = [0, 0];
  for (const f of fs.readdirSync(DIR).filter(f => new RegExp(`^stage${n}-unit\\d+\\.json$`).test(f))) for (const s of JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')).sections) for (const p of ['req', 'prac', 'more', 'adv', 'ext']) for (const q of s[p] || []) if (q.type === 'mcq') for (const o of q.options) if (says.test(o.t)) c[+!!o.ok]++;
  assert.ok(c[0] + c[1] > 20 && c[1] >= (c[0] + c[1]) / 5, 'wrong and right: ' + c);
});
// the options of a question are written alike, so their length says nothing (OPTIONS-ALIKE-01)
for (const n of [3, 4, 5, 6, 7, 8, 9]) test(`Science ${n}: the options of a Practice question are alike in length`, () => {
  const c = [0, 0]; for (const f of fs.readdirSync(DIR).filter(f => new RegExp(`^stage${n}-unit\\d+\\.json$`).test(f))) for (const s of JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')).sections) for (const p of ['req', 'prac', 'more', 'adv']) for (const q of s[p] || []) {
    if (q.type !== 'mcq' || q.options.filter(o => o.ok).length !== 1) continue; const L = ok => q.options.filter(o => !!o.ok === ok).map(o => o.t.replace(/<[^>]+>/g, '').length), [a] = L(true), b = Math.max(...L(false)); if (Math.max(a, b) > 12) { c[0]++; c[1] += a > b; } }
  assert.ok(c[0] > 200 && c[1] <= c[0] * .4, 'questions and those where one stands out: ' + c);
});
test('a row of squares begins with four sticks, and a sequence with two gaps tells its rule (UT-WORDS-03)', () => {
  const off = [], walk = o => { if (!o || typeof o !== 'object') return; const p = typeof o.prompt === 'string' ? o.prompt : ''; if (/\b1 square (?:uses |needs )?(\d+)/.test(p) && !/\b1 square (?:uses |needs )?4\b/.test(p) || /☐, ☐/.test(p) && !/rule|same number|linear|each time|equally spaced/i.test(p)) off.push(o.id); Object.values(o).forEach(walk); };
  for (const f of fs.readdirSync(DIR).filter(f => /^stage1\d-/.test(f))) walk(JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')));
  assert.deepEqual(off, []);
});
