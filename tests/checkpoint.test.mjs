// Checkpoint papers (28 Dec 2026): choices only there, no key in the public copy, the answer as a drawing comes with the marks, the public list has the frame of the test.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import { createRequire } from 'node:module';
const PC = createRequire(import.meta.url)('../shared/paper-core.js'), read = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), src = read('./fixtures/cp9-esl-z-p1.paper.txt');
test('a choice of A, B and C is allowed in a Checkpoint paper and still refused in Progress Check', () => {
  const P = PC.parse(src); assert.equal(P.items[0].options.filter(o => o.ok).length, 1); assert.throws(() => PC.parse(src.replace('cp9-esl-z-p1', 'esl9-z-p1')), /no choices/); assert.throws(() => PC.parse(src.replace('opt: * belonged', 'opt: belonged')), /opt:/);
  const pub = PC.publicPaper(P); assert.deepEqual(pub.items[0].options, [{ t: 'owned' }, { t: 'belonged' }, { t: 'had' }]); assert.ok(!/"ok"|"reason"|"blanks"/.test(JSON.stringify(pub)));
  assert.equal(PC.mark(P, { 'cp9-esl-z-p1-q1a': 1, 'cp9-esl-z-p1-q2a': ['on', 'asked'] }).score, 3); assert.equal(PC.mark(P, { 'cp9-esl-z-p1-q1a': 0 }).score, 0);
});
test('English of Checkpoint is marked like English of Progress Check: one slip in a longer word is forgiven', () => {
  const m = id => PC.mark(PC.parse(`paper: ${id}\nsubject: English as a Second Language\nstage: 6\n\n=== 1\n--- a [1] short REA\nWhat was it?\naccept: umbrella\n`), { [id + '-q1a']: 'umbrela' }).score; assert.deepEqual([m('cp6-esl-z-p1'), m('esl6-z-p1')], [1, 1]);
});
test('the drawing of an answer comes with the marks and never with the paper', () => {
  const P = PC.parse(read('./fixtures/cp6-sci-z-p1.paper.txt')); P.items[1].solsvg = '<svg/>'; assert.ok(!JSON.stringify(PC.publicPaper(P)).includes('svg/>')); assert.equal(PC.mark(P, {}).scheme[P.items[1].id].svg, '<svg/>'); assert.equal(PC.mark(P, {}).scheme[P.items[0].id].svg, undefined);
});
test('the public list: minutes and marks of the test, three papers of English, two of the others, no key', () => {
  const L = JSON.parse(read('../web/content/cp-papers.json')), F = { 'Mathematics 6': '45 40', 'Mathematics 9': '60 50', 'Science 6': '35 40', 'Science 9': '45 50', 'English as a Second Language 6': { 1: '35 34', 2: '25 20', 3: '35 35' }, 'English as a Second Language 9': { 1: '45 42', 2: '35 25', 3: '40 35' } };
  for (const p of L) { const f = F[`${p.subject} ${p.stage}`]; assert.equal(`${p.minutes} ${p.max}`, typeof f === 'string' ? f : f[p.number], p.id); assert.ok(p.title.startsWith(`Checkpoint ${p.subject} · Stage ${p.stage} · Set ${p.set} · Paper ${p.number}`), p.title); assert.deepEqual(Object.keys(p).filter(k => k !== 'calc').sort(), ['id', 'max', 'minutes', 'number', 'questions', 'set', 'stage', 'subject', 'title', 'topics']); }
  // the marks of the topics are those of the paper, in both lists; with or without a calculator only in Mathematics (PC-FACTS-01)
  for (const p of [...L, ...JSON.parse(read('../web/content/pc-papers.json'))]) { assert.equal(Object.values(p.topics).reduce((a, b) => a + b, 0), p.max, p.id); for (const k of Object.keys(p.topics)) assert.ok('BIO CHE PHY ESS TWS NUM ALG GEO STA REA USE LIS WRI'.split(' ').includes(k), p.id + ' ' + k); assert.equal('calc' in p, /^Math/.test(p.subject), p.id); }
});
test('an ordering question is handed out in another order than its answer (ORDER-PRINT-01)', () => {
  const P = o => PC.parse(`paper: cp6-sci-z-p1\nsubject: Science\nstage: 6\n\n=== 1\n--- a [1] order PHY\nPut them in order.\nspec: ${JSON.stringify({ items: o })}\n`);
  for (const o of [['ant', 'bee', 'cat'], ['cat', 'ant', 'bee'], ['1 cm', '2 cm']]) { const p = P(o), shown = PC.publicPaper(p).items[0].items; assert.notDeepEqual(shown, o); assert.deepEqual([...shown].sort(), [...o].sort()); assert.deepEqual(p.items[0].items, o); assert.equal(PC.mark(p, { [p.items[0].id]: o }).score, 1); }
});
test('the mark scheme writes money and fractions the usual way, and the learner\'s copy does not hold them', () => {
  const P = PC.parse('paper: cp6-mat-z-p1\nsubject: Mathematics\nstage: 6\n\n=== 1\n--- a [2] steps NUM\nFind it.\nspec: {"answer":310.5,"unit":"$"}\nmodel: x\n--- b [2] steps NUM\nFind it.\nspec: {"answer":1.75,"unit":"m","show":"1 3/4 m"}\nmodel: x\n');
  assert.deepEqual(Object.values(PC.mark(P, {}).scheme).map(s => s.answer), ['$310.50', '1 3/4 m']); assert.ok(!/3\/4|"show"/.test(JSON.stringify(PC.publicPaper(P))));
});
test('the folder of a paper holds the pictures of one version only: new questions, new names, the old files gone (PICTURE-NAME-01)', () => {
  const D = new URL('../web/media/papers/', import.meta.url); for (const d of fs.readdirSync(D).filter(x => /^cp\d/.test(x))) assert.ok(new Set(fs.readdirSync(new URL(d + '/', D)).filter(f => /\.svg$/.test(f)).map(f => f.split('-')[0])).size <= 1, d);
});
