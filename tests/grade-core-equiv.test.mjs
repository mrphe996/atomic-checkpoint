// Marking engine rules (owner brief 19 Dec, section 6): equivalent answers are accepted, the form or accuracy a question
// asks for is still required. Usage: node tests/grade-core-equiv.test.mjs
import test from 'node:test'; import assert from 'node:assert/strict'; import { createRequire } from 'node:module';
const G = createRequire(import.meta.url)('../shared/grade-core.js');
const ok = (q, r) => G.grade(q, r).ok;

test('expand: equivalent expanded forms pass, the bracket form does not', () => {
  const q = { type: 'expr', prompt: 'Expand 3(x + 2).', expr: '3x+6', vars: 'x' };
  for (const r of ['3x+6', '6+3x', '3x + 6', '3*x+6']) assert.ok(ok(q, r), r);
  for (const r of ['3(x+2)', '3(2+x)', '3x+5']) assert.ok(!ok(q, r), r);
  assert.ok(G.grade(q, '3(x+2)').formErr);
});
test('factorise: only a product with a bracket passes', () => {
  const q = { type: 'expr', prompt: 'Factorise 6x + 9.', expr: '3(2x+3)', vars: 'x' };
  for (const r of ['3(2x+3)', '3(3+2x)', '(2x+3)*3']) assert.ok(ok(q, r), r);
  for (const r of ['6x+9', '9+6x', '3(2x)+9']) assert.ok(!ok(q, r), r);
});
test('simplify: collected like terms in any order; uncollected or copied forms fail', () => {
  const q = { type: 'expr', prompt: 'Simplify 5p + 7 − 2p + 3.', expr: '3p+10', vars: 'p' };
  for (const r of ['3p+10', '10+3p']) assert.ok(ok(q, r), r);
  for (const r of ['5p+7-2p+3', '3p+7+3']) assert.ok(!ok(q, r), r);
  const per = { type: 'expr', prompt: 'Write an expression for the perimeter. Simplify your answer.', expr: '2a+2b', vars: 'ab' };
  assert.ok(ok(per, '2(a+b)')); assert.ok(!ok(per, 'a+b+a+b'));
  const pw = { type: 'expr', prompt: 'Simplify (2a³b)⁴ ÷ (4a⁵b²).', expr: '4a^7b^2', vars: 'ab' };
  assert.ok(ok(pw, '4a^7b^2')); assert.ok(!ok(pw, '(2a^3b)^4÷(4a^5b^2)'));
  assert.ok(ok({ ...q, form: 'any' }, '5p+7-2p+3'));   // q.form overrides the prompt
});
test('expr: a subject letter in front and a variable that looks like a unit', () => {
  const q = { type: 'expr', prompt: 'Write w in terms of l.', expr: '20-l', vars: 'l' };
  for (const r of ['20 - l', 'w = 20 - l', '-l+20']) assert.ok(ok(q, r), r);
  assert.ok(ok({ type: 'expr', expr: '2n+6', vars: 'n' }, '2n + 6 kg'));
});
test('several unknowns: any order, or a point for x and y (Practice and unit tests)', () => {
  const q = { type: 'short', prompt: 'Solve the simultaneous equations.', accept: ['x = 3, y = 5'] };
  for (const r of ['x = 3, y = 5', 'y = 5, x = 3', 'y=5 and x=3', '(3, 5)', 'x = 3; y = 5', 'x = 6/2, y = 5']) assert.ok(ok(q, r), r);
  for (const r of ['x = 5, y = 3', '(5, 3)', 'x = 3', 'x = 3, y = 5, z = 1']) assert.ok(!ok(q, r), r);
  assert.ok(!ok({ ...q, qn: 1 }, 'y = 5, x = 3'));   // Check Progress papers keep their reviewed markers
});
test('equivalent fractions and decimals unless the question asks for a form', () => {
  const s = { type: 'short', prompt: 'What is the probability?', accept: ['0.75'] };
  for (const r of ['0.75', '3/4', '6/8', '.75']) assert.ok(ok(s, r), r);
  assert.ok(!ok({ ...s, prompt: 'Write 3/4 as a decimal.' }, '3/4'));
  assert.ok(!ok({ ...s, accept: ['21,28'] }, '532/25'));   // a list, not a decimal comma
  const n = { type: 'num', prompt: 'What fraction is shaded?', answer: 0.75, unit: '×', tol: 1e-6 };
  for (const v of ['0.75', '3/4', '6/8']) assert.ok(ok(n, { v }), v);
  const fr = { ...n, prompt: 'Write 0.75 as a fraction in its simplest form.' };
  assert.ok(ok(fr, { v: '3/4' })); assert.ok(!ok(fr, { v: '6/8' })); assert.ok(!ok(fr, { v: '0.75' })); assert.equal(G.grade(fr, { v: '6/8' }).frac, 0.5);
  const dec = { ...n, prompt: 'Write 3/4 as a decimal.' }; assert.ok(ok(dec, { v: '0.75' })); assert.ok(!ok(dec, { v: '3/4' }));
  assert.ok(ok({ ...n, prompt: 'What fraction of 12 is 3 (decimal, 2 d.p.)?', answer: 0.25 }, { v: '0.25' }));
});
test('alternative correct answers on a number question (accept)', () => {
  const q = { type: 'num', prompt: 'Give one value of x with x² = 9.', answer: 3, accept: [-3], unit: '×', tol: 0 };
  assert.ok(ok(q, { v: '3' })); assert.ok(ok(q, { v: '-3' })); assert.ok(!ok(q, { v: '9' }));
});
test('units: typed in the box, converted unless the question names its unit', () => {
  const q = { type: 'num', prompt: 'How long is the rod?', answer: 150, unit: 'cm', tol: 0 };
  for (const v of ['150 cm', '150cm', '150']) assert.ok(ok(q, { v }), v);
  assert.ok(ok(q, { v: '1.5', u: 'm' })); assert.ok(ok(q, { v: '1.5 m' })); assert.ok(ok(q, { v: '1500', u: 'mm' }));
  const asked = { ...q, prompt: 'Give the length in cm.' }; assert.ok(!ok(asked, { v: '1.5', u: 'm' })); assert.ok(G.grade(asked, { v: '1.5', u: 'm' }).frac < 1);
  assert.ok(!ok({ ...q, prompt: 'Convert 1.5 m to cm.' }, { v: '1.5 m' }));
  assert.ok(ok({ type: 'num', prompt: 'How many?', answer: 22, unit: 'pupils', tol: 0 }, { v: '22 pupils' }));
  assert.ok(ok({ type: 'num', prompt: 'Volume?', answer: 46, unit: 'cm³', tol: 0 }, { v: '46 cm3' }));
  assert.ok(ok({ type: 'num', prompt: 'Mass?', answer: 2.5, unit: 'kg', tol: 0 }, { v: '2500 g' }));
  const g = G.grade({ type: 'num', prompt: 'Mass?', answer: 5, unit: 'g', tol: 0 }, { v: '5', u: 'N' }); assert.ok(!g.ok && g.unitErr);
});
test('decimal places, significant figures and rounding tolerance', () => {
  const dp = { type: 'num', prompt: 'After how many minutes is it empty? Give your answer to 1 decimal place.', answer: 26.7, unit: 'minutes', tol: 0.06 };
  assert.ok(ok(dp, { v: '26.7' })); assert.ok(ok(dp, { v: '26.7 minutes' }));
  for (const v of ['26.67', '26.667', '26 2/3']) { const g = G.grade(dp, { v }); assert.ok(!g.ok && g.accErr && g.frac === 0.5, v); }
  assert.ok(!ok(dp, { v: '27' }));
  const strict = { type: 'num', prompt: 'Round 3.14159 to 2 d.p.', answer: 3.14, unit: '×', tol: 0 };
  assert.ok(ok(strict, { v: '3.14' })); assert.equal(G.grade(strict, { v: '3.1416' }).frac, 0.5);   // right value, not rounded
  const sf = { type: 'num', prompt: 'Write 48 723 correct to 2 significant figures.', answer: 49000, unit: '×', tol: 0 };
  assert.ok(ok(sf, { v: '49000' })); assert.ok(ok(sf, { v: '49 000' })); assert.ok(!ok(sf, { v: '48723' }));
  assert.ok(ok({ type: 'num', prompt: 'Round 7.6 to the nearest whole number.', answer: 8, unit: '×', tol: 0 }, { v: '8' }));
  // a description of a given number is not an instruction for the answer
  for (const p of ['5.6 to 1 d.p. Lower bound?', 'What is the smallest number with 2 d.p. that rounds to 7.4 (1 d.p.)?']) assert.deepEqual(G.accuracy({ prompt: p }), {}, p);
  assert.deepEqual(G.accuracy({ prompt: 'Probability (decimal, 3 d.p.)?' }), { dp: 3 });
  assert.deepEqual(G.accuracy({ prompt: 'x', sf: 3 }), { dp: undefined, sf: 3 });
  // a test paper: the method mark of a 2-mark question, nothing on a 1-mark one
  assert.equal(G.scoreTest([{ ...dp, id: 'a', pts: 2 }, { ...dp, id: 'b', pts: 1 }], { a: { v: '26.67' }, b: { v: '26.67' } }).auto, 1);
});
test('steps: method marks and follow-through', () => {
  // 3 boxes of 12 pens, then 4 pens each: total = 3 × 12 × 4 = 144; ft = the last step as an expression in a
  const q = { type: 'steps', pts: 3, answer: 144, tol: 0, methods: [[36, 144]], ft: 'a * 4' };
  assert.equal(G.grade(q, { w: ['3 × 12 = 36', '36 × 4 = 144'], v: '144' }).frac, 1);
  const ft = G.grade(q, { w: ['3 × 12 = 38', '38 × 4 = 152'], v: '152' }); assert.ok(ft.ft && !ft.ok); assert.equal(ft.frac, 2 / 3);
  assert.ok(!G.grade(q, { w: ['3 × 12 = 38'], v: '150' }).ft);
  assert.equal(G.grade({ ...q, ft: undefined }, { w: ['3 × 12 = 38', '38 × 4 = 152'], v: '152' }).frac, 1 / 3);   // only the method mark for 3 × 12
});
test('explain rubrics: synonyms listed in q.syn', () => {
  const q = { type: 'explain', need: 2, brief: true, prompt: 'Explain the expression.', rubric: [{ kw: ['subtract 3'], pt: 'subtract 3' }, { kw: ['from 2y|2y'], pt: 'from 2y' }], syn: [['subtract', 'take away', 'minus', 'take']] };
  for (const r of ['subtract 3 from 2y', 'take away 3 from 2y', 'take 3 away from 2y', 'minus 3 from 2y']) assert.ok(ok(q, r), r);
  assert.ok(!ok({ ...q, syn: undefined }, 'take away 3 from 2y'));
  assert.ok(!ok(q, 'add 3 to 2y'));
  const p = { type: 'para', need: 1, rubric: [{ kw: ['increases'], pt: 'increases' }], syn: [['increases', 'goes up', 'rises']] };
  assert.ok(ok(p, 'The rate goes up when it is warmer.'));
});
test('short answers: symbols ≠ are kept', () => {
  assert.ok(ok({ type: 'short', prompt: 'Fill in = or ≠: 6.200 ☐ 6.02', accept: ['≠'] }, '≠'));
  assert.ok(!ok({ type: 'short', prompt: 'Fill in = or ≠: 6.200 ☐ 6.02', accept: ['≠'] }, '='));
});
test('factorise means factorise fully', () => {
  const q = { type: 'expr', prompt: 'Factorise 6x + 12', expr: '6*(x+2)', vars: 'x' };
  for (const a of ['6(x+2)', '6(x + 2)', '(x+2)6']) assert.ok(ok(q, a), a);
  for (const a of ['2(3x+6)', '3(2x+4)', '6x+12']) assert.ok(!ok(q, a), a);
  const r = { type: 'expr', prompt: 'Factorise x² + 3x', expr: 'x*(x+3)', vars: 'x' };
  assert.ok(ok(r, 'x(x+3)')); assert.ok(!ok(r, '1(x^2+3x)'));
});
test('bare-number answers accept a unit the question uses', () => {
  const q = { type: 'num', prompt: 'A car travels 120 km in 2 hours. What is its average speed in km/h?', answer: 60, unit: '×' };
  for (const a of ['60', '60 km/h', '60km/h']) assert.equal(G.grade(q, { v: a }).frac, 1, a);
  assert.equal(G.grade(q, { v: '60 m/s' }).frac, 0.5);
});
test('a point answer also takes x = …, y = … (QA-B1-COORD)', () => {
  const q = { type: 'short', prompt: 'Give the coordinates of the crossing point.', accept: ['(3, 9)'] };
  for (const a of ['x = 3, y = 9', 'y=9, x=3', '(3, 9)']) assert.ok(ok(q, a), a);
  for (const a of ['x = 9, y = 3', 'a = 3, b = 9', 'x = 3']) assert.ok(!ok(q, a), a);
});
test('powers: a raised digit is part of the answer', () => {
  const q = { type: 'short', prompt: 'Write as a single power', accept: ['3⁸'] };
  for (const a of ['3⁸', '3^8', '3 ^ 8']) assert.ok(G.grade(q, a).ok, a);
  for (const a of ['3', '38']) assert.ok(!G.grade(q, a).ok, a);
});
test('spelled-out units count as the unit (QA-B2-UNITW)', () => {
  const n = (unit, answer) => ({ type: 'num', prompt: 'How long is it?', answer, unit });
  for (const [u, a, r] of [['cm', 14.3, '14.3 centimetres'], ['mm', 5, '5 millimetres'], ['km', 2, '2 kilometres'], ['ml', 250, '250 millilitres'], ['°C', 8.8, '8.8 degrees'], ['°C', -3, '-3 degrees C'], ['°', 50, '50 degrees']]) assert.ok(ok(n(u, a), { v: r }), r);
  assert.ok(!ok(n('°', 50), { v: '50 °C' })); assert.ok(!ok(n('°C', 5), { v: '5 kg' }));
});
test('angle answers stored as bare numbers accept a degree sign', () => {
  const q = { type: 'num', prompt: 'Work out the size of angle x.', answer: 90, unit: '×' };
  for (const a of ['90', '90°', '90 degrees']) assert.equal(G.grade(q, { v: a }).frac, 1, a);
  assert.equal(G.grade({ ...q, prompt: 'How many pupils?' }, { v: '90°' }).frac, 0.5);
});
test('simplify accepts a coefficient written as a fraction', () => {
  const q = { type: 'expr', prompt: 'Simplify 20 - 3 - 3d/2', expr: '17-1.5*d', vars: 'd' };
  for (const a of ['17 - 3d/2', '17-1.5d']) assert.ok(G.grade(q, a).ok, a);
  assert.ok(!G.grade(q, '20-3-3d/2').ok);
});
test('a named line keeps its letter', () => {
  const q = { type: 'short', prompt: 'Write the equation of the line of symmetry.', accept: ['x = 4'] };
  assert.ok(G.grade(q, 'x=4').ok); assert.ok(!G.grade(q, 'y = 4').ok); assert.ok(!G.grade(q, '4').ok);
  const r = { type: 'short', prompt: 'Solve 2x = 8.', accept: ['x = 4'] }; assert.ok(G.grade(r, '4').ok);
});
test('"as a fraction or a decimal" takes either', () => {
  const q = { type: 'num', prompt: 'Give the probability as a fraction or a decimal.', answer: 0.25, unit: '×' };
  for (const a of ['1/4', '0.25']) assert.equal(G.grade(q, { v: a }).frac, 1, a);
});
test('a malformed multi answer scores 0 instead of throwing', () => {
  const q = { type: 'multi', prompt: 'Pick two.', options: [{ t: 'a', ok: true }, { t: 'b', ok: true }, { t: 'c' }] };
  assert.equal(G.grade(q, { v: '1/4' }).ok, false);
});
test('"as a fraction in its simplest form or a decimal" takes either', () => {
  const q = { type: 'num', prompt: 'Find P(a 6). Give your answer as a fraction in its simplest form or a decimal.', answer: 1 / 6, unit: '×', tol: 0.001 };
  for (const a of ['1/6', '0.167']) assert.equal(G.grade(q, { v: a }).frac, 1, a);
});

test('steps: a typed minus sign (−) is never lost, with or without words around it (MARKER-STEPS-MINUS-01, 22 Dec)', () => {
  const v = (answer, x) => ok({ type: 'steps', prompt: 'Work it out.', answer, unit: '°C', tol: 0.001 }, { w: [], v: x });
  for (const x of ['−20.25', '-20.25', '−20.25 °C', 'The temperature is −20.25 °C', 'It fell to −20.25 degrees in the night.', 'h = −20.25']) { assert.ok(v(-20.25, x), x); assert.ok(!v(20.25, x), 'not 20.25: ' + x); }
});
test('steps: words after the number do not cost the mark, unless they change its value (MARKER-STEPS-TAIL-01, 22 Dec)', () => {
  const v = (answer, x, unit = '') => ok({ type: 'steps', prompt: 'Work it out.', answer, unit, tol: 0.001 }, { w: [], v: x });
  for (const [a, x] of [[27, '27 small cubes have no coconut'], [27, 'There are 27 cubes with no coconut on them'], [64, '64 percent of the children'], [64, '64 % of the children walk'], [560, 'She needs 560 cm² of gold paper'],
    [2.5, '2.5 hours of printing time in all'], [7 / 12, '7/12 of an hour for each learner'], [2.5, '2 1/2 hours for each of the learners'], [36, '84 - 48 = 36 cm of ribbon in the box']]) assert.ok(v(a, x), x);
  for (const [a, x] of [[2, '2 and a half hours each day'], [7, '7 twelfths of an hour in all'], [3, '3 million people in the city'], [27, '27 or 28 cubes in the box'], [27, '27 is not the number of cubes'], [27, '26 small cubes have no coconut'], [2, '2 hours 30 minutes of work']]) assert.ok(!v(a, x), x);
});
test('steps: a final full stop or a one-number sentence is the same answer (MARKER-STEPS-STOP-01, 22 Dec)', () => {
  const q = { type: 'steps', prompt: 'A sunflower is 85 cm tall. It was 49 cm tall. How much did it grow?', answer: 36, unit: 'cm' }, v = x => ok(q, { w: [], v: x });
  for (const r of ['36', '36 cm', '36 cm.', '36.', 'The sunflower grew 36 cm', 'It grew 36 cm.', '85 - 49 = 36 cm.', 'about 36 cm']) assert.ok(v(r), r);
  for (const r of ['35 cm.', 'It is not 36 cm', 'The sunflower grew 35 cm', '36 or 37', 'between 30 and 36']) assert.ok(!v(r), r);
  const m = { type: 'steps', prompt: 'Find the difference.', answer: 2.8, unit: '$' };
  for (const r of ['$2.80.', 'The difference is $2.80.', 'The class saves $2.80']) assert.ok(ok(m, { w: [], v: r }), r);
  assert.ok(!ok(m, { w: [], v: '$2.08.' }));
});
