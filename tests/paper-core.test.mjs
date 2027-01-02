// node tests/paper-core.test.mjs — the Atomic Paper Format reader and Progress Check marking
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const PC = require('../shared/paper-core.js'), G = require('../shared/grade-core.js');
let n = 0; const t = (name, f) => { f(); n++; console.log('ok', name); };

const SRC = `paper: test-p1
subject: Science
stage: 7
minutes: 30
=== 1
Look at the table.
| a | b |
| 1 | 2 |
img: x.svg | a picture
--- a [1] short BIO
Which one?
accept: right
--- b [2] cloze PHY
Fill the gaps.
text: Energy is {1} and {2}.
gap: kinetic | movement
gap: stored
=== 2
--- a [2] explain CHE
Explain.
point: heat = heat|warm
point: escape = escape|evaporat
need: 2
--- b [1] short CHE
Name it.
accept: filtrate | /filtrat/
--- c [2] explain TWS
Mean? Show your working.
point: divides by 3 = ÷ ?3 | / ?3
point: 100 = \\b100\\b
need: 2
`;
const P = PC.parse(SRC);
t('reads the paper fields and parts', () => {
  assert.equal(P.id, 'test-p1'); assert.equal(P.minutes, 30); assert.equal(P.items.length, 5); assert.equal(P.max, 8);
  const a = P.items[0]; assert.equal(a.id, 'test-p1-q1a'); assert.equal(a.qn, 1); assert.equal(a.part, 'a'); assert.equal(a.img, 'x.svg'); assert.equal(a.cap, 'a picture');
  assert.match(a.lead, /\| 1 \| 2 \|/); assert.equal(P.items[1].lead, undefined);
});
t('the public paper has no answers', () => {
  const s = JSON.stringify(PC.publicPaper(P));
  for (const secret of ['accept', 'kinetic', 'filtrat', 'rubric', 'right', 'evaporat']) assert.ok(!s.includes(secret), secret);
  assert.ok(s.includes('"qn":1') && s.includes('{1}'));
});
t('all right = full marks', () => {
  const r = PC.mark(P, { 'test-p1-q1a': 'right', 'test-p1-q1b': ['kinetc', 'stored'], 'test-p1-q2a': 'it gets warm and particles escape', 'test-p1-q2b': 'Filtrate', 'test-p1-q2c': '300 ÷ 3 = 100 cm' });
  assert.equal(r.score, 8); assert.equal(r.pct, 100); assert.deepEqual(r.byQ[2], { got: 5, max: 5 });
});
t('a short exam answer still scores its points (no 6-word rule)', () => {
  const r = PC.mark(P, { 'test-p1-q2a': 'heat' }); assert.equal(r.per['test-p1-q2a'].pts, 1);
});
t('blank or wrong = 0, and the mark scheme comes back', () => {
  const r = PC.mark(P, { 'test-p1-q1a': 'wrong' }); assert.equal(r.score, 0); assert.equal(r.scheme['test-p1-q1a'].answer, 'right'); assert.match(r.scheme['test-p1-q2a'].answer, /heat/);
});
t('mistakes in a paper file are reported with the line', () => {
  assert.throws(() => PC.parse('paper: x-1\n=== 1\n--- a [1] mcq\nQ\n- a\n- b *'), /answers are written/);
  assert.throws(() => PC.parse('paper: x-1\n=== 1\n--- a [1] cloze\ntext: {1} {2}\ngap: a'), /gap/);
  assert.throws(() => PC.parse('paper: x-1\n--- a [1] mcq'), /line 2/);
});
t('sets: a paper belongs to Set A unless it says otherwise, and the title names the set', () => {
  const a = PC.parse(SRC); assert.equal(a.set, 'A'); assert.equal(a.title, 'Science · Stage 7 · Set A · Paper 1'); assert.equal(PC.publicPaper(a).set, 'A');
  const b = PC.parse(SRC.replace('stage: 7', 'set: b\nstage: 7\nnumber: 2')); assert.equal(b.set, 'B'); assert.equal(b.title, 'Science · Stage 7 · Set B · Paper 2');
  assert.throws(() => PC.parse(SRC.replace('stage: 7', 'set: AB\nstage: 7')), /set: one letter/);
});
t('levels: normal unless the paper says hard', () => {
  assert.equal(PC.parse(SRC).level, 'normal'); assert.equal(PC.parse(SRC.replace('stage: 7', 'level: Hard\nstage: 7')).level, 'hard');
  assert.equal(PC.publicPaper(PC.parse(SRC.replace('stage: 7', 'level: hard\nstage: 7'))).level, 'hard');
  assert.throws(() => PC.parse(SRC.replace('stage: 7', 'level: easy\nstage: 7')), /level: normal or hard/);
});
t('a key word may hold "=", and a pattern that does not compile is refused at import', () => {
  const ok = PC.parse(SRC.replace(/point: [^\n]*/, 'point: in equals out = in ?= ?out'));
  assert.equal(ok.items.find(q => q.type === 'explain').rubric[0].kw[0], 'in ?= ?out');
  assert.throws(() => PC.parse(SRC.replace(/point: [^\n]*/, 'point: broken = (open')), /bad pattern/);
  assert.throws(() => PC.parse(SRC.replace(/point: [^\n]*/, 'point: 2 × 5 = 10 = \\b10\\b')), /second " = "/);
});
t('placed answers (table, graph, order, steps, expr): keys stay on the server, part marks count, bad specs are refused', () => {
  const P = PC.parse(fs.readFileSync(new URL('./fixtures/mat8-zz-p1.paper.txt', import.meta.url), 'utf8')), id = k => 'mat8-zz-p1-q' + k;
  assert.doesNotMatch(JSON.stringify(PC.publicPaper(P)), /"ans"|"plot"|"answer"|"methods"|"expr":|"show"|2\*x/);
  const full = { [id('1a')]: { 0: { 1: '-1' }, 1: { 1: '1' }, 2: { 1: '3' } }, [id('1b')]: { pts: [[0, -1], [1, 1], [2, 3]] }, [id('2a')]: ['−0.5', '−1/3', '0.2', '3/4'], [id('2b')]: { w: ['3x = 15', 'x = 5'], v: '5' }, [id('2c')]: '2x+6' };
  assert.equal(PC.mark(P, full).score, P.max);
  const part = PC.mark(P, { [id('2b')]: { w: ['3x = 15'], v: '4' }, [id('2c')]: '2(x+3)' });
  assert.equal(part.per[id('2b')].pts, 1);   // one of the two method steps: M1 of 3
  assert.equal(PC.mark(P, { [id('2b')]: { w: ['3x = 15', 'x = 5'], v: '4' } }).per[id('2b')].pts, 2);   // full method, wrong answer: M2 A0
  assert.equal(PC.mark(P, { [id('2b')]: { w: ['3x = 15'], v: '5 cm²' } }).per[id('2b')].pts, 3);   // a unit after the answer is fine assert.equal(part.per[id('2c')].pts, 0); assert.equal(part.scheme[id('2b')].answer, '5');
  const one = s => 'paper: t-p2\n=== 1\n--- a [1] ' + s;
  assert.throws(() => PC.parse(one('order\nx\nspec: {"foo":1}')), /spec needs "items"/);
  assert.throws(() => PC.parse(one('order\nx\nspec: {bad')), /spec:/);
  assert.throws(() => PC.parse(one('mcq\nx')), /no choices/);
  assert.equal(PC.parse(one('order\nx\nspec: {"items":["a","b"],"pts":9,"options":[1]}')).items[0].pts, 1);   // a spec cannot change the marks or add choices
});
t('numbers with thousands commas and units with a plain 2 or 3', () => {
  for (const [s, v] of [['16,000', 16000], ['1,25', 1.25], ['12,345.6', 12345.6], ['1,250', 1250], ['-3,000', -3000], ['0,5', 0.5]]) assert.equal(G.parseNum(s), v, s);
  assert.ok(G.grade({ type: 'table', rows: [['x', { ans: 16000 }], ['y', { ans: 46 }]] }, { 0: { 1: '16,000 N/m2' }, 1: { 1: '46 cm3' } }).ok);
});
t('learner typing: minus signs, leaves with commas, labels and x in working', () => {
  assert.ok(!G.typedOk('−5', ['5'])); assert.ok(G.typedOk('−5', ['-5']));   // the sign counts
  const tab = { type: 'table', rows: [['3', { ans: '3 3 6' }]] };
  for (const r of ['3, 3, 6', '336', '3 3 6']) assert.ok(G.grade(tab, { 0: { 1: r } }).ok, r);
  assert.ok(!G.grade(tab, { 0: { 1: '3 6 3' } }).ok);
  const s = { type: 'steps', pts: 3, answer: 48, tol: 0.01, methods: [[48, 96]] };
  assert.equal(G.grade(s, { w: ['P: 4 x 12 = 48', '48 × 2 = 96'], v: '50' }).frac, 2 / 3);
});
t('units after a working answer (cm3, cm^3) and after an expression (2n + 6 kg)', () => {
  const s = { type: 'steps', pts: 2, answer: 4500, tol: 0.01, methods: [[9000]] };
  for (const v of ['4500 cm3', '4500 cm^3', '4500 cm³', '4,500 cm3']) assert.ok(G.grade(s, { w: [], v }).ok, v);
  assert.ok(G.grade({ type: 'expr', expr: '2n+6', vars: 'n' }, '2n + 6 kg').ok);
  assert.ok(G.grade({ type: 'expr', expr: 'n(n+1)', vars: 'n' }, 'n x (n + 1)').ok);   // x is times when x is not a variable
});
t('comparison signs are kept; a small slip in a table word is forgiven, an opposite is not', () => {
  assert.ok(G.typedOk('−0.7>−3/4', ['-0.7 > -3/4'])); assert.ok(G.typedOk('74 + 12n <= 200', ['74 + 12n ≤ 200'])); assert.ok(!G.typedOk('-0.7 < -3/4', ['-0.7 > -3/4']));
  const t = { type: 'table', rows: [['a', { ans: 'different' }], ['b', { ans: 'increase' }]] };
  assert.ok(G.grade(t, { 0: { 1: 'diffrent' }, 1: { 1: 'increase' } }).ok);
  assert.ok(!G.grade(t, { 0: { 1: 'different' }, 1: { 1: 'decrease' } }).ok);
  assert.ok(G.grade({ type: 'table', rows: [['a', { ans: '5/11' }]] }, { 0: { 1: '5 / 11' } }).ok);
});
t('working lines: mixed numbers, inequalities and lists earn method marks', () => {
  const m = (q, w, v) => G.grade(Object.assign({ type: 'steps', pts: 2, tol: 0.001 }, q), { w, v }).frac;
  assert.equal(m({ answer: 2.15, methods: [[2.65]] }, ['6 8/20 − 3 15/20 = 5 28/20 − 3 15/20'], '2 1/20'), 0.5);
  assert.equal(m({ answer: 10, methods: [[126]] }, ['74 + 12n ≤ 200', '12n ≤ 126'], '10.5'), 0.5);
  assert.equal(m({ answer: 6, methods: [[216]] }, ['36, 72, 108, 144, 180, 216'], '5'), 0.5);
  assert.equal(m({ answer: 5, methods: [[12, 20]] }, ['12 and 20'], '4'), 0.5);
  assert.equal(m({ answer: 1250, methods: [[1250]] }, ['1,250 + 0 = 1,250'], '1250'), 1);
  assert.equal(m({ answer: 41, methods: [[216]] }, ['216 - 175'], '216-175=41'), 1);   // the last line typed into the answer box
  assert.equal(m({ answer: 15, methods: [[30]] }, [], 'fifteen'), 1); assert.equal(G.parseNum('Twelve.'), 12); assert.equal(G.parseNum('twelve apples'), null);
});
t('graph: one wrong point costs one point; extra points beyond the number asked for count against', () => {
  const q = { type: 'graph', plot: [[1, 2], [2, 4], [3, 6], [4, 8]] };
  assert.equal(G.grade(q, { pts: [[1, 2], [2, 4], [3, 6], [4, 9]] }).frac, 0.75);
  assert.equal(G.grade(q, { pts: [[1, 2], [2, 4], [3, 6], [4, 8], [5, 1]] }).frac, 0.75);
  assert.ok(G.grade(q, { pts: [[1, 2], [2, 4], [3, 6], [4, 8]] }).ok);
});
t('number words past twenty, "about 12", and yes/no cells with a reason', () => {
  for (const [s, v] of [['forty', 40], ['Forty-five.', 45], ['forty five', 45], ['one hundred', 100], ['two hundred and forty', 240], ['about 12', 12], ['~12', 12], ['approximately 0.5', 0.5], ['about forty', 40]]) assert.equal(G.parseNum(s), v, s);
  for (const s of ['five five', 'twelve apples', 'forty twenty', 'about']) assert.equal(G.parseNum(s), null, s);
  const tbl = { type: 'table', rows: [['a', { ans: 12, tol: 1 }, { ans: 'no' }], ['b', { ans: 40 }, { ans: 'yes' }]] };
  assert.equal(G.grade(tbl, [{ 1: 'about 12 g', 2: 'No it doesnt' }, { 1: 'forty', 2: 'yes, it sinks' }]).frac, 1);
  assert.equal(G.grade(tbl, [{ 1: '12', 2: 'yes no' }, { 1: '40', 2: 'no, yes' }]).frac, 0.5);
  const m = (q, w, v) => G.grade({ type: 'steps', pts: 2, ...q }, { w, v }).frac;
  assert.equal(m({ answer: 80, tol: 1, methods: [[160]] }, ['160 / 2'], 'about 80 °C'), 1);
  assert.equal(m({ answer: 45, methods: [[90]] }, ['90 / 2'], 'forty five'), 1);
  assert.equal(G.grade({ type: 'table', rows: [['p', { ans: 6000 }]] }, [{ 1: '6000 N/m^2' }]).frac, 1);
});
t('axis labels: only every n-th label when they would touch', () => {
  assert.equal(G.tickEvery(21, [1930, 2010]), 2);   // "1930" is ~30 px wide, ticks 21 px apart
  assert.equal(G.tickEvery(40, [1930, 2010]), 1);
  assert.equal(G.tickEvery(12.5, [0, 2000], 11, true), 2);   // vertical: 11 px text needs 14 px
  assert.equal(G.tickEvery(25, [0, 10], 11, true), 1);
});
t('table word cells: a /regex/ answer with digits in it (co2, h2) is checked', () => {
  const tbl = { type: 'table', rows: [['gas', { ans: '/^\\s*(carbon dioxide|co2)\\s*$/i' }]] };
  assert.equal(G.grade(tbl, [{ 1: 'CO2' }]).frac, 1);
  assert.equal(G.grade(tbl, [{ 1: 'carbon dioxide' }]).frac, 1);
  assert.equal(G.grade(tbl, [{ 1: 'oxygen' }]).frac, 0);
  assert.equal(G.answerText({ ...tbl, model: 'carbon dioxide' }), 'carbon dioxide');   // the mark scheme shows words, not the pattern
});
t('typed patterns: a final full stop and the typed minus sign do not lose the mark', () => {
  const re = ['/^\\s*8\\s*(km)?\\s*$/i'], neg = ['/^-3$/'];
  assert.ok(G.typedOk('8 km.', re)); assert.ok(G.typedOk('8 km', re)); assert.ok(!G.typedOk('80 km.', re));
  assert.ok(G.typedOk('−3', neg)); assert.ok(G.typedOk('−3', neg, 1)); assert.ok(!G.typedOk('3', neg));
  const p = ['/^\\s*0?\\.85\\s*$/']; assert.ok(G.typedOk('1 − 0.15 = 0.85', p)); assert.ok(!G.typedOk('0.85 = 1 − 0.15', p));   // the answer is what comes after the last =
});
t('explain points read the typed minus sign as -', () => {
  const q = { type: 'explain', brief: 1, need: 1, rubric: [{ pt: 'compare', kw: ['-7\\s*<\\s*-4'] }] };
  assert.ok(G.grade(q, '−7 < −4').ok); assert.ok(!G.grade(q, '−7 > −4').ok);
});
t('working reads a space as a thousands separator, not a mixed number', () => {
  const q = { type: 'steps', answer: 33, tol: 0.5, pts: 3, methods: [[108000, 10.8]] };
  assert.equal(G.grade(q, { w: ['450 × 240 = 108 000 m²', '= 10.8 ha'], v: '34' }).work.frac, 1);
  assert.equal(G.grade({ ...q, methods: [[6.4]] }, { w: ['6 8/20 = 6.4'], v: '1' }).work.frac, 1);
});
t('working: cm2 / m3 / litres, a currency before the number, and mtol for method values', () => {
  const q = { type: 'steps', answer: 116, tol: 0.5, pts: 2, methods: [[48, 0.5]] };
  assert.equal(G.grade(q, { w: ['area 48 cm2', '0.5 litres'], v: 'Q116' }).frac, 1);
  assert.equal(G.grade({ ...q, answer: 99 }, { w: ['48m2', '= 0.5 l'], v: 'Q116' }).work.frac, 1);
  const t = { type: 'steps', answer: 44, tol: 0.5, mtol: 0.001, pts: 3, methods: [[0.477]] };
  assert.equal(G.grade(t, { w: ['0.5'], v: '40' }).work.frac, 0); assert.equal(G.grade(t, { w: ['0.477'], v: '40' }).work.frac, 1);
});
t('ordinal answers and the typed minus in an expression form check', () => {
  assert.equal(G.grade({ type: 'steps', answer: 20, tol: 0.01, pts: 2, methods: [] }, { w: [], v: '20th' }).ok, true);
  assert.equal(G.grade({ type: 'steps', answer: 3, tol: 0.01, pts: 2, methods: [] }, { w: [], v: '3rd term' }).ok, true);
  const q = { type: 'expr', expr: '4n-4', vars: 'n', must: ['^(4n-4|-4\\+4n)$'] };
  assert.ok(G.grade(q, '4n − 4').ok); assert.ok(!G.grade(q, '4(n − 1)').ok);
});
t('explain points ignore a full stop after a number', () => {
  const q = { type: 'explain', brief: 1, need: 1, rubric: [{ pt: 'value', kw: ['\\b36(?![\\d.])'] }] };
  assert.ok(G.grade(q, 'The total is 36.').ok); assert.ok(!G.grade(q, 'The total is 36.5').ok);
});
t('working lines read π', () => {
  const q = { type: 'steps', answer: 99, tol: 0.05, pts: 2, methods: [[9.74]] };
  assert.equal(G.grade(q, { w: ['2 × π × 1.55'], v: '1' }).work.frac, 1); assert.equal(G.grade(q, { w: ['3.1π'], v: '1' }).work.frac, 1);
});
t('a short answer followed by its reason is read before the reason', () => {
  const re = ['/^\\s*(day\\s*)?8\\s*$/i'];
  assert.ok(G.typedOk('Day 8 because 67 > 60', re)); assert.ok(G.typedOk('8, since 67 > 60', re)); assert.ok(!G.typedOk('Day 9 because 67 > 60', re));
});
t('expression mark scheme never shows a pattern left-hand side', () => {
  assert.equal(G.answerText({ type: 'expr', expr: '(x-30)/2', show: 'f⁻¹(x) = (x − 30)/2', lhs: '(f\\s*⁻¹|y)' }), 'f⁻¹(x) = (x − 30)/2');
  assert.equal(G.answerText({ type: 'expr', expr: '2x+1', lhs: 'y' }), 'y = 2x+1');
});
t('a worded working line still gives its number', () => {
  const q = { type: 'steps', answer: 16, tol: 0.01, pts: 2, methods: [[41]] };
  assert.equal(G.grade(q, { w: ['41 tonnes removed'], v: '20' }).work.frac, 1);
});
t('a steps answer with a two-word unit', () => {
  const q = { type: 'steps', answer: 10, tol: 0.01, pts: 2, methods: [] };
  assert.ok(G.grade(q, { w: [], v: '10 snow leopards' }).ok); assert.ok(!G.grade(q, { w: [], v: '12 snow leopards' }).ok);
});
t('a steps answer with a word before the number', () => {
  const q = { type: 'steps', answer: 25, tol: 0.01, pts: 2, methods: [] };
  assert.ok(G.grade(q, { w: [], v: 'week 25' }).ok); assert.ok(G.grade(q, { w: [], v: 'Week 25' }).ok); assert.ok(!G.grade(q, { w: [], v: 'week 24' }).ok);
  assert.ok(G.grade(q, { w: [], v: 'about 25' }).ok);
});
t('a short answer after its working and "so" is read', () => {
  const re = ['/^\\s*62\\.5\\s*(cm)?\\s*$/i'];
  assert.ok(G.typedOk('5 ÷ 8 = 0.625 m so 62.5 cm', re)); assert.ok(!G.typedOk('5 ÷ 8 = 0.625 m so 0.625', re)); assert.ok(!G.typedOk('0.625', re));
});
t('working "80 ÷ 9/10" divides by the fraction', () => {
  const q = { type: 'steps', answer: 1, tol: 0.01, pts: 2, methods: [[88.889]] };
  assert.equal(G.grade(q, { w: ['80 ÷ 9/10'], v: '1' }).work.frac, 1); assert.equal(G.grade(q, { w: ['80 ÷ 9'], v: '1' }).work.frac, 0);
});
t('a steps answer written as a sentence', () => {
  const q = { type: 'steps', answer: 15, tol: 0.01, pts: 2, methods: [] };
  assert.ok(G.grade(q, { w: [], v: 'The atlas costs $15' }).ok); assert.ok(G.grade(q, { w: [], v: 'The answer is 15' }).ok);
  assert.ok(!G.grade(q, { w: [], v: 'The answer is 16' }).ok);
});
t('a steps answer of 11.8% for 0.118', () => {
  const q = { type: 'steps', answer: 0.118, tol: 0.001, pts: 2, methods: [] };
  assert.ok(G.grade(q, { w: [], v: '11.8%' }).ok); assert.ok(G.grade(q, { w: [], v: '0.118' }).ok); assert.ok(!G.grade(q, { w: [], v: '11.8' }).ok);
});
t('vulgar fraction characters are read', () => {
  const q = { type: 'steps', answer: -0.5, tol: 0.001, pts: 2, methods: [] };
  assert.ok(G.grade(q, { w: [], v: '−½' }).ok); assert.ok(!G.grade(q, { w: [], v: '½' }).ok);
  const r = { type: 'steps', answer: 2.75, tol: 0.001, pts: 2, methods: [] };
  assert.ok(G.grade(r, { w: [], v: '2¾' }).ok);
});
t('eoy: best paper and best complete set, Standard vs Advanced, one paper is not a set', () => {
  const papers = [{ id: 'sci7-a-p1', level: 'normal', number: 1, max: 50 }, { id: 'sci7-a-p2', level: 'normal', number: 2, max: 50 }, { id: 'sci7-f-p1', level: 'hard', number: 1, max: 60 }, { id: 'sci7-f-p2', level: 'hard', number: 2, max: 60 }];
  assert.deepEqual(PC.eoy(papers, []), { paper: null, set: null, complete: 0, sat: 0 });
  let r = PC.eoy(papers, [{ paper: 'sci7-f-p1', score: 54, pct: 90 }]);
  assert.deepEqual([r.paper.pct, r.paper.tier, r.set, r.complete], [90, 'Advanced', null, 0]);
  r = PC.eoy(papers, [{ paper: 'sci7-a-p1', score: 30, pct: 60 }, { paper: 'sci7-a-p1', score: 40, pct: 80 }, { paper: 'sci7-a-p2', score: 35, pct: 70 }, { paper: 'sci7-f-p1', score: 54, pct: 90 }, { paper: 'mat7-a-p1', score: 50, pct: 100 }]);
  assert.deepEqual(r.set, { set: 'sci7-a', pct: 75, tier: 'Standard' });   // best attempt per paper: (40 + 35) / 100
  assert.deepEqual([r.paper.id, r.complete, r.sat], ['sci7-f-p1', 1, 3]);   // another subject's paper is not counted
  assert.deepEqual(PC.eoy([{ id: 'esl6-a-p1', level: 'normal', number: 1, max: 48 }], [{ paper: 'esl6-a-p1', score: 24, pct: 50 }]).set, { set: 'esl6-a', pct: 50, tier: 'Standard' });   // an English set is one paper
});
t('n.?t in a pattern is the end of a negative verb, not of plant or magnet', () => {
  const ex = { type: 'explain', pts: 1, rubric: [{ pt: 'it does not grow', kw: ['(not|n.?t) (grow|stick)'] }] }, sh = { type: 'short', accept: ['/(?<!not |n.t )melts/i'] };
  for (const a of ['It does not grow', 'it doesnt grow', "it dosn't stick", 'they can’t grow']) assert.ok(G.grade(ex, a).hits[0], a);
  for (const a of ['the plant grows', 'the magnet sticks', 'I want growth']) assert.ok(!G.grade(ex, a).hits[0], a);
  assert.ok(G.grade(sh, 'the magnet melts').ok && !G.grade(sh, 'it isnt melts').ok);
});
t('MARKER-GAP-01: the exam room keeps the answer of gap {1} at index 1; Practice numbers its gaps from {0}', () => {
  const q = P.items[1], g = r => PC.mark(P, { [q.id]: r }).per[q.id].pts;
  assert.deepEqual([g(['', 'kinetic', 'stored']), g(['', 'kinetic']), g(['', '', 'stored']), g(['kinetic', 'stored']), g(['', 'stored', 'kinetic'])], [2, 1, 1, 2, 0]);
  assert.deepEqual(PC.mark(P, { [q.id]: ['', 'kinetic', 'x'] }).scheme[q.id].hits, [true, false]);
  assert.equal(G.grade({ type: 'cloze', text: 'A {0} b {1}.', blanks: [['one'], ['two']] }, ['', 'two']).frac, 0.5);
});
t('MARKER-COPY-01: the browser and the server functions mark with the same file', () => {
  const read = f => fs.readFileSync(new URL('../' + f, import.meta.url), 'utf8');
  for (const f of ['grade-core', 'test-rules', 'paper-core', 'practice-levels', 'exam-tools', 'report-core', 'mail-core', 'study-core']) assert.ok(read(`shared/${f}.js`) === read(`web/shared/${f}.js`), `web/shared/${f}.js is an old copy: cp shared/${f}.js web/shared/`);
  for (const f of ['grade-core', 'test-rules']) assert.ok(read(`shared/${f}.js`) === read(`supabase/functions/_shared/${f}.js`), `supabase/functions/_shared/${f}.js is an old copy`);
  for (const f of ['report-core', 'mail-core']) assert.ok(read(`shared/${f}.js`) === read(`supabase/functions/mailer/${f}.js`), `supabase/functions/mailer/${f}.js is an old copy: cp shared/${f}.js supabase/functions/mailer/`);
});
const ENG = `paper: esl6-b-p1
subject: English as a Second Language
set: B
stage: 6
minutes: 25
cast: Girl girl, Boy boy2
section: A · Listening
=== 1
Look at the pictures. Write the letter.
pics: @tent | @canoe | @bike
listen: 1.mp3 | A day out
script: Girl: We put up the
  tent by the lake.
script: Boy: It was fun: really.
--- a [1] short LIS
What do they talk about?
accept: A
section: D · Writing
=== 2
> # The lake
> One line.
>
> Second paragraph.
--- a [4] para WRI
Write to Sam about your day at the lake. Write 12 words or more.
topic: lake | tent | canoe
words: 12
point: says where they went = lake
point: gives a reason = because|so that
point: 12 words or more = @words 12
point: capital letters and full stops = @neat
model: Hi Sam,\\nWe went to the lake because it was hot. We slept in a tent.\\nTom
`;
t('English papers: recording, pictures, framed text and a piece of writing', () => {
  const E = PC.parse(ENG), s = JSON.stringify(PC.publicPaper(E)), pub = JSON.parse(s);
  assert.deepEqual(E.items[0].listen.lines, [['Girl', 'We put up the tent by the lake.', 'girl'], ['Boy', 'It was fun: really.', 'boy']]);
  assert.deepEqual(pub.items[0].listen, { title: 'A day out', audio: '1.mp3' }); assert.deepEqual(pub.items[0].pics.map(p => p.t), ['A', 'B', 'C']); assert.equal(pub.items[1].minWords, 12); assert.deepEqual([E.title, ...pub.items.map(q => q.sec)], ['English as a Second Language · Stage 6 · Paper 2', 'A · Listening', 'D · Writing']);
  for (const secret of ['We put up', 'because', '@neat', 'slept']) assert.ok(!s.includes(secret), secret);   // the words of the recording, the points and the model stay back
  const w = E.items[1], m = t => PC.mark(E, { [w.id]: t });
  assert.equal(m(w.model).per[w.id].pts, 4); assert.equal(m('We went to the lake because it was hot').per[w.id].pts, 0, 'one topic word only');
  assert.deepEqual(m('we went to the lake in a canoe because hot').scheme[w.id].hits.map(x => x[1]), [true, true, false, false]);
  assert.equal(m('I like football because it is fun and I play it with all my friends. It is great.').score, 0, 'about something else');
  assert.equal(PC.mark(E, {}).scheme['esl6-b-p1-q1a'].lines.length, 2);
  assert.throws(() => PC.parse(ENG.replace(/point: gives[^\n]*\n/, '')), /4 marks need 4 point/); assert.throws(() => PC.parse(ENG.replace(/script:[^\n]*\n(  [^\n]*\n)?/g, '')), /needs script/);
});
t('@neat: one slip is let through, greeting and name lines need no full stop', () => {
  const ok = x => G.grade({ type: 'para', qn: 1, pts: 1, rubric: [{ pt: 'n', kw: ['@neat'] }] }, x, true).ok;
  for (const x of ['Hi Sam,\nI went to the park. It was fun!\nLove\nMia', '“Look!” said Tom. “A whale!” shouted Mia. We ran at 7 a.m. to see it.', 'We had fun. it was hot.', 'i can see a bird. It is brown.', 'My shoe is on saturday\'s bus. Can you help me? Thanks, Leo']) assert.ok(ok(x), x);
  for (const x of ['hi sam, i went to the park it was fun', 'i can see a bird. it is brown.', 'We went there. It was fun. Then on sunday we went home', 'I dont like it. I cant go.', 'We like it because it is big']) assert.ok(!ok(x), x);
});
t('@clean: common grammar mistakes, one is let through; good English is left alone', () => {
  const ok = x => G.grade({ type: 'para', qn: 1, pts: 1, rubric: [{ pt: 'n', kw: ['@clean'] }] }, x, true).ok;
  for (const x of ['Did he go home? No, he did not go. We were happy because she likes music.', 'An went home and An played. She made it go again. I used to play here.', 'The most interesting day was Friday. My sister and I go swimming.', 'We was late, but we had a very good time.']) assert.ok(ok(x), x);
  for (const x of ['Yesterday we was at the station and my dad take the wrong bag.', 'He go to school and she have a dog.', "We didn't went there. It was more better at home.", 'I eated a apple in the garden of my uncle.']) assert.ok(!ok(x), x);
});
t('MARKER-ENG-01: English papers read small spelling slips and an answer in a sentence; never in strict questions, lists or a "not"', () => {
  const q = (o, id = 'esl6-a-p1-q5b') => ({ id, qn: 5, pts: 1, type: 'short', prompt: '', ...o }), ok = (o, a, id) => G.grade(q(o, id), a, true).ok;
  const leg = { accept: ['/\\b(?:broke|broken|hurt)\\b[^.]*\\bleg\\b|\\bleg\\b[^.]*\\b(?:broke|broken|hurt)\\b/'], model: 'She broke her leg.' }, time = { accept: ['ten to four', '3.50'] }, name = { accept: ['Josh'] }, tiny = { accept: ['tiny'], strict: true };
  for (const [o, a] of [[leg, 'Her leg was brocken.'], [time, 'It showed 3.50.'], [time, 'It always said ten to four'], [name, "It's Josh."], [tiny, 'the word is tiny']]) assert.ok(ok(o, a), a);
  for (const [o, a] of [[name, 'Josh and Amira'], [name, 'Josh or Mei'], [name, 'not Josh'], [tiny, 'tinny'], [time, 'It said four o’clock.'], [leg, 'Her leg was fine.']]) assert.ok(!ok(o, a), a);
  const voice = { accept: ['/\\b(?:voices?|talking)\\b/'], model: 'doing the voices', near: ['taking'] }, gap = { id: 'esl6-a-p1-q2a', qn: 2, pts: 1, type: 'cloze', text: 'under the {1}', blanks: [['bridge']], near: ['fridge'] };
  assert.ok(ok(voice, 'doing the voises') && !ok(voice, 'taking photos') && ok({ accept: ['/\\bsurpris\\w*/'], model: 'surprised', near: ['surprise'] }, 'surprise')); assert.ok(G.grade(gap, ['', 'brigde'], true).ok && !G.grade(gap, ['', 'fridge'], true).ok, 'another real word is no spelling slip');
  assert.ok(!ok(leg, 'Her leg was brocken.', 'sci8-a-p1-q5b') && !ok(time, 'It showed 3.50.', 'mat8-a-p1-q5b'), 'Maths and Science papers keep their marking');
});
t('MARKER-ART-01 Use of English: an article too many or too few is a mistake, elsewhere it is not', () => {
  const src = o => `paper: esl6-z-p1\nsubject: English as a Second Language\nset: Z\nstage: 6\nnumber: 1\nsection: C · Use of English\n=== 1\n--- a [1] cloze ${o}\nComplete.\ntext: We have {1} soup.\n${o === 'USE' ? 'strict: 1\n' : ''}gap: plenty of | a lot of\n`, got = (o, a) => PC.mark(PC.parse(src(o)), { 'esl6-z-p1-q1a': ['', a] }).score;
  assert.deepEqual(['plenty of', 'a lot of', 'a plenty of', 'lot of'].map(a => got('USE', a)), [1, 1, 0, 0]); assert.equal(got('LIS', 'a plenty of'), 1);
});
t('MARKER-WORDS-01 English papers: a slip is counted word by word, another real word is another answer', () => {
  const src = (type, a) => `paper: esl6-z-p1\nsubject: English as a Second Language\nset: Z\nstage: 6\nnumber: 1\nsection: A · Listening\n=== 1\n--- a [1] ${type} LIS\nWhen or where?\n${type === 'cloze' ? 'text: {1}\ngap: ' : 'accept: '}${a}\n`, got = (type, a, v) => PC.mark(PC.parse(src(type, a)), { 'esl6-z-p1-q1a': type === 'cloze' ? ['', v] : v }).score;
  for (const type of ['short', 'cloze']) { for (const [a, v] of [['on Thursday', 'on thurday'], ['at the zoo', 'in the zoo'], ['ice cream', 'icecream'], ['small photo', 'a small phote'], ['Thursday', 'thursday']]) assert.equal(got(type, a, v), 1, `${type}: ${v} for ${a}`);
    for (const [a, v] of [['on Thursday', 'on Tuesday'], ['red coat', 'red boat'], ['the blue path', 'the blue bath'], ['next winter', 'next summer']]) assert.equal(got(type, a, v), 0, `${type}: ${v} for ${a}`); }
});
t('MARKER-CLEAN-02 @clean finds the usual mistakes of learners and leaves good English alone', () => {
  const second = x => !G.grade({ type: 'para', id: 'esl6-z-p1-q1a', pts: 1, rubric: [{ pt: 'n', kw: ['@clean'] }] }, 'We was late for the big school party. ' + x, true).ok;   // one slip is let through and stands there already
  for (const x of ['My best friend go to the park.', 'The teachers is very kind.', 'She love music.', 'Everybody dance in the street.', 'Yesterday we go to the zoo.', 'She don’t like it.', 'There was many people.', 'I very like it.', 'He made me to cry.', 'I happy because we won.', 'It doesn’t works.', 'Now we has a dog.', 'My friends was there.', 'People thinks it is fun.', 'It are two dogs.', 'Every student buy a ticket.', 'I have fifty student.', 'We came two year ago.', 'The cards is on the table.', 'My friend dont like it.', 'We plays football.', 'We seen a bear.', 'There is also some palm trees.', 'It mean a lot.', 'It very nice day.', 'We went school by bus.', 'Her car is broke.', 'My house has two floor.', 'When a firefighter come, it is loud.']) assert.ok(second(x), x);
  for (const x of ['My mum and my dad like tea.', 'One of my friends is ill.', 'The woman who looks after the animals is my aunt.', 'I saw the dog run away.', 'Since last year I have lived here.', 'Did she love it?', 'My sister and I go there.', 'It surprised me.', 'One of you has a map.', 'My family live near here.', 'The film made me laugh.', 'He had to go home.', 'Every day we go there.', 'Each other time is fine.', 'We came two years ago.', 'She and her friends know the way.', 'I like the ten best books.', 'The bus is late.', 'The news is good.', 'My class was happy.', 'His address is new.', 'Have you seen my dog?', 'There is some grass.', 'What has he done?', 'There was a lot of noise.', 'I very much like it.', 'It very often rains.', 'The film always is fun.', 'We went to school by bus.', 'Her car is broken.', 'My house has two floors.', 'I saw a firefighter come in.', 'A few come every day.']) assert.ok(!second(x), x);
});
t('MARKER-HAD-01 "I\'d finished" is "I had finished", "I\'d finish" is "I would finish"', () => {
  const ok = (a, v) => G.grade({ id: 'esl8-z-p1-q1a', type: 'cloze', strict: true, obj: 'USE', pts: 1, text: 'x {1}', blanks: [[a]] }, ['', v], true).ok;
  assert.deepEqual([ok("if I'd finished", 'if I had finished'), ok("if I'd finished", 'if I would finished'), ok("I'd need", 'I would need'), ok("I'd need", 'I had need')], [true, false, true, false]);
});
t('MARKER-OR-01 English papers: a guess with "or" earns the mark only when both halves are right', () => {
  const ok = v => G.grade({ id: 'esl7-z-p1-q1a', type: 'short', pts: 1, prompt: 'What did she get?', accept: ['/\\bsweets?\\b|\\bcandy\\b/'], model: 'sweets' }, v, true).ok;
  assert.deepEqual(['sweets', 'some sweets', 'sweets or a pencil', 'a sweet or sweets'].map(ok), [true, true, false, true]);
  const has = (key, v) => G.grade({ id: 'esl8-z-p1-q1a', type: 'short', pts: 1, prompt: 'What?', accept: [key], model: 'x' }, v, true).ok;   // MARKER-OR-02: "his or her" and "two or three" are one answer
  assert.deepEqual([has('/\\bown ship\\b/', 'Everybody imagines his or her own ship.'), has('own ship', 'his or her own ship'), has('/\\broofs\\b/', 'two or three roofs'), has('/\\b(?:three|3)\\b/', 'two or three'), has('/\\bnobody screamed\\b/', 'nobody screamed or called for help')], [true, true, true, false, true]);
  assert.ok(G.grade({ id: 'esl7-z-p1-q1a', type: 'short', pts: 1, prompt: 'How did he feel?', accept: ["/\\bsad\\b|\\b(?:not|n't) happy\\b/"], model: 'sad' }, 'He wasn’t happy.', true).ok, 'a pattern with "not" reads the short form, too');
});
t('MARKER-SHORT-01 English papers: a text far shorter than the task asks for earns its content points, not the points for the language', () => {
  const src = 'paper: esl7-z-p1\nsubject: English as a Second Language\nset: Z\nstage: 7\nnumber: 1\nsection: D · Writing\n=== 1\n--- a [3] para WRI\nWrite to Mai. Write 35 to 50 words.\ntopic: mai | come | party\nwords: 35\npoint: invites her = \\bcome\\b\npoint: neat = @neat\npoint: clean = @clean\nmodel: x\n', got = a => PC.mark(PC.parse(src), { 'esl7-z-p1-q1a': a }).score;
  assert.equal(got('Hi Mai. Please come to my party on Friday. See you.'), 1); assert.equal(got('Hi Mai,\nPlease come to my party on Friday. We will eat cake and dance in the garden, and my cousin will play his guitar. I hope that you can come!\nLan'), 3);
});
t('a writing task: the task typed above the text does not count, a very long text is marked by its beginning, and every part is marked once (PARA-TIME-01)', () => {
  const P = PC.parse(`paper: cp6-esl-z-p3
subject: English as a Second Language
stage: 6
minutes: 35
=== 1
A friend needs help. Write an email to your friend Jo. In your email, say when you can come.
--- a [3] para WRI
Write 20 words.
topic: jo | come
skip: (?:^|[.!?\\n•:]\\W*)(?:write\\W+an\\W+email\\W+to|in\\W+your\\W+email\\W+say\\W+when|write\\W+20\\W+words)\\b
point: greets the friend = ^\\W*(?:hi|dear) jo\\b
point: says when = \\bon (?:monday|friday)\\b
point: does not copy = ^(?![\\s\\S]*\\bwrite an email\\b)
model: Hi Jo, I can come on Monday after school.`), q = P.items[0], own = 'Hi Jo, I can come on Monday after school.', mark = x => PC.mark(P, { [q.id]: x });
  const task = `${q.lead}\n${q.prompt}`, hits = x => mark(x).scheme[q.id].hits.map(h => h[1]); assert.equal(mark(own).score, 3); assert.equal(mark(`${task}\n\n${own}`).score, 3); assert.equal(mark(task).score, 0, 'the task alone is no answer');
  assert.deepEqual(hits(own + ' Then we play. '.repeat(400) + 'Write an email.'), [true, true, true], 'the end of 6,000 characters is not read'); assert.equal(mark('We play. '.repeat(600) + own).score, 0);
  assert.equal(JSON.stringify(PC.publicPaper(P)).includes('skip'), false, 'the pattern stays on the server');
  let asked = 0; const { grade } = G; G.grade = (...a) => { asked++; return grade(...a); }; try { mark(own); } finally { G.grade = grade; } assert.equal(asked, 0, 'the marks of scoreTest are used again');
});
t('facts: the marks of each topic, for the public lists and the head of the page (PC-FACTS-01)', () => {
  const P = PC.parse(fs.readFileSync(new URL('./fixtures/mat8-zz-p1.paper.txt', import.meta.url), 'utf8')), f = PC.facts(P); assert.equal(Object.values(f.topics).reduce((a, b) => a + b, 0), P.max); assert.equal(f.calc, 1, 'no word on a calculator: it may be used');
  const S = note => PC.facts(PC.parse(`paper: mat7-z-p1\nsubject: Mathematics\nstage: 7\nnote: ${note}\n\n=== 1\n--- a [2] short GRA\nA?\naccept: 1\n--- b [1] short ALG\nB?\naccept: 2\n`));
  assert.deepEqual(S('You must not use a calculator.'), { questions: 1, topics: { ALG: 3 }, calc: 0 }); assert.equal(S('You may use a calculator.').calc, 1);
});
console.log(`${n} passed`);
