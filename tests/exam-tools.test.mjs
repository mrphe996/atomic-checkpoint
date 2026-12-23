// Exam-room tools: calculator arithmetic and the Periodic Table data (118 elements, checked against IUPAC values on a sample).
// Run: node --test tests/exam-tools.test.mjs
import fs from 'node:fs';
import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
const T = createRequire(import.meta.url)('../shared/exam-tools.js');

test('calculator', () => {
  const c = (s, a) => T.calc(s, a);
  assert.equal(c('2+3×4'), 14); assert.equal(c('(2+3)×4'), 20); assert.equal(c('0.1+0.2'), 0.3);
  assert.equal(c('-3+5'), 2); assert.equal(c('2×-3'), -6); assert.equal(c('-2^2'), -4); assert.equal(c('(-2)^2'), 4); assert.equal(c('(-3)²'), 9);
  assert.equal(c('2^3^2'), 512); assert.equal(c('2^-1'), 0.5); assert.equal(c('√9+√(16)'), 7); assert.equal(c('2√9'), 6); assert.equal(c('2(3+1)'), 8);
  assert.equal(c('25%×80'), 20); assert.equal(c('3.2E3+1'), 3201); assert.equal(c('6E-2'), 0.06);
  assert.equal(c('sin30'), 0.5); assert.equal(c('sin(30)'), 0.5); assert.equal(c('cos60'), 0.5); assert.equal(c('cos90'), 0); assert.equal(c('tan45'), 1); assert.equal(c('sin-30'), -0.5);
  assert.equal(c('Ans×2', 21), 42); assert.equal(c('(1+2'), 3); assert.equal(c('7/2'), 3.5); assert.equal(c(''), 0);
  for (const s of ['1÷0', '√-4', 'tan90', 'tan270', '10^400']) assert.throws(() => c(s), /Math ERROR/, s);
  for (const s of ['2++', '×3', '3)', 'x=2', '2x']) assert.throws(() => c(s), /Syntax ERROR/, s);   // no equation solving
  assert.equal(T.show(c('1÷2+1÷3'), true), '5/6'); assert.equal(T.show(-0.75, true), '−3/4'); assert.equal(T.show(Math.SQRT2, true), '1.414213562');
  assert.equal(T.show(3, true), '3'); assert.equal(T.show(2.5e12), '2.5 × 10^12'); assert.equal(T.show(4e-10), '4 × 10^-10'); assert.equal(T.show(123456.789), '123456.789');
  assert.ok(T.calcAllowed({ subject: 'Mathematics', number: 2 }) && !T.calcAllowed({ subject: 'Mathematics', number: 1 }) && !T.calcAllowed({ subject: 'Science', number: 2 }));
  assert.ok(T.calcAllowed({ subject: 'Mathematics', number: 1, calculator: true }));
});

test('periodic table data', () => {
  const E = T.ELEMENTS, by = s => E.find(e => e.s === s);
  assert.equal(E.length, 118); assert.equal(new Set(E.map(e => e.s)).size, 118); E.forEach((e, i) => assert.equal(e.z, i + 1));
  // IUPAC abridged standard atomic weights (the sample the owner named)
  for (const [s, z, m] of [['H', 1, '1.008'], ['C', 6, '12.011'], ['Na', 11, '22.990'], ['Cl', 17, '35.45'], ['Fe', 26, '55.845'], ['Au', 79, '196.97'], ['O', 8, '15.999'], ['U', 92, '238.03'], ['Og', 118, '[294]']])
    assert.deepEqual([by(s).z, by(s).mass], [z, m], s);
  for (const [s, p, g, f] of [['H', 1, 1, 'nonmetal'], ['He', 1, 18, 'noble'], ['Na', 3, 1, 'alkali'], ['Ca', 4, 2, 'alkaline'], ['Fe', 4, 8, 'transition'], ['Br', 4, 17, 'halogen'], ['Si', 3, 14, 'metalloid'],
    ['Al', 3, 13, 'metal'], ['Hf', 6, 4, 'transition'], ['Au', 6, 11, 'transition'], ['Pb', 6, 14, 'metal'], ['Rn', 6, 18, 'noble'], ['Rf', 7, 4, 'transition'], ['Og', 7, 18, 'noble'], ['La', 6, null, 'lanthanoid'], ['Lr', 7, null, 'actinoid']])
    assert.deepEqual([by(s).period, by(s).group, by(s).family], [p, g, f], s);
  // every grid cell holds one element; masses rise with Z except the known inversions
  const cells = new Set(E.filter(e => e.group).map(e => e.period + ':' + e.group)); assert.equal(cells.size, 118 - 30);
  const num = E.map(e => parseFloat(e.mass.replace(/[[\]]/g, '')));
  const dips = E.slice(1).filter((e, i) => num[i + 1] < num[i]).map(e => e.s);
  assert.deepEqual(dips, ['K', 'Ni', 'I', 'Pa', 'Np', 'Am', 'Hs']);   // Ar/K, Co/Ni, Te/I, Th/Pa, U/Np, Pu/Am, Bh/Hs: the known inversions, so no mass is in the wrong cell
  assert.ok(Object.keys(T.FAMILY).every(f => E.some(e => e.family === f)));
});

test('ESL papers: one recording or one text is one question with parts, in every Unit Test of Stages 3-9', () => {
  const G = T.paperGroups([{ listen: { audio: 'a' } }, { listen: { audio: 'a' } }, { listen: { audio: 'b' } }, { ctx: 'x' }, { ctx: 'x' }, {}, {}]);
  assert.deepEqual(G.label, ['1.1', '1.2', '2', '3.1', '3.2', '4', '5']);
  assert.deepEqual(G.groups, [[0, 1], [2], [3, 4], [5], [6]]);
  const dir = new URL('../web/content/', import.meta.url); let papers = 0;
  for (const f of fs.readdirSync(dir).filter(f => /^stage2[3-9]-unit\d+\.json$/.test(f))) {
    const C = JSON.parse(fs.readFileSync(new URL(f, dir)));
    for (const form of ['A', 'B']) { const qs = C.tests[form], g = T.paperGroups(qs); papers++;
      assert.deepEqual(g.groups.flat(), qs.map((_, i) => i), `${f} ${form}: every question once, in order`);
      for (const key of [q => (q.listen || {}).audio, q => q.listen ? null : q.ctx]) { const at = {}; g.groups.forEach((ks, n) => ks.forEach(k => { const v = key(qs[k]); if (v) (at[v] = at[v] || new Set()).add(n); }));
        for (const [v, s] of Object.entries(at)) assert.equal(s.size, 1, `${f} ${form}: “${v.slice(0, 40)}” is on one page`); } } }
  assert.equal(papers, 126);
});
