// What a learner types and what the marker and the page make of it, Maths and Science Stages 1–9 (23 Dec 2026, after the owner sent ChatGPT's staging report).
// Every rule is tried on the question that showed the fault and then on all public questions. Check Progress questions (they carry qn) keep their reviewed marker.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'), G = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js'));
const all = [];
for (const f of fs.readdirSync(path.join(ROOT, 'web/content'))) { const m = f.match(/^stage(\d+)-unit\d+\.json$/); if (!m || +m[1] > 19) continue;
  for (const s of JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')).sections) { for (const k of ['req', 'prac', 'adv', 'more', 'ext', 'reserve']) all.push(...(s[k] || []).flatMap(q => q.twin ? [q, q.twin] : [q])); all.push(...(s.stops || []).map(x => x.q).filter(Boolean)); } }
const byId = id => all.find(q => q.id === id), g = (q, r) => G.grade(typeof q === 'string' ? byId(q) : q, r), num = (q, v) => g(q, { v, u: '×' }).frac;

test('a number with the wrong unit is not full marks (MARKER-BAREUNIT-01)', () => {
  assert.equal(num('m3u05s1r02', '5 cm'), 0.5); for (const a of ['5', '5 m', '5 metres']) assert.equal(num('m3u05s1r02', a), 1, a);   // 500 cm in m?
  const bub = { type: 'num', unit: '×', units: ['×'], tol: 0 }, how = (prompt, answer, v) => num({ ...bub, prompt, answer }, v);   // "how many things" has no unit, also when the question gives a length
  assert.equal(how('How many fewer bubbles per minute were there at 30 cm than at 10 cm?', 27, '27 cm'), 0.5); assert.equal(how('How many fewer bubbles per minute were there at 30 cm than at 10 cm?', 27, '27 bubbles'), 1);
  assert.equal(how('How many degrees warmer is 30 °C than 5 °C?', 25, '25 °C'), 1); assert.equal(how('How many minutes is 2 hours?', 120, '120 minutes'), 1);
  assert.equal(num('m3u12s1r03', '5 g'), 0.5); assert.equal(num('m3u12s1r03', '5 kg'), 1);
  assert.equal(num('m3u01s1r01', '500 g'), 0.5);   // "g" used to be found inside "digit"
  const q = (prompt, answer) => ({ type: 'num', prompt, answer, unit: '×', tol: 0 });
  assert.equal(num(q('A runner takes 3.75 min. In seconds?', 225), '225 min'), 0.5); assert.equal(num(q('How many km per hour faster is the cyclist?', 5), '5 km/h'), 1);
  assert.equal(num(q('How many pupils walk to school?', 12), '12 pupils'), 1); assert.equal(num(q('A boat is 7 m long. How long are two boats?', 14), '14 m'), 1); assert.equal(num(q('A boat is 7 m long. How long are two boats?', 14), '14 A'), 0.5);
});
test('the right unit is full marks in every way of writing it: °C for degrees of temperature, "per" for "/", the unit in brackets (MARKER-DEGREE-01, MARKER-PER-01, MARKER-BRACKET-01)', () => {
  for (const a of ['20', '20 °C', '20 degrees', '20 °C per minute', '20 °C/min', '20 °C each minute', '20 degrees per minute']) assert.equal(num('m8u11s4n06', a), 1, a); for (const a of ['20 minutes', '20 °F', '20 cm']) assert.equal(num('m8u11s4n06', a), 0.5, a);   // By how many degrees does its temperature rise each minute (°C per minute)?
  assert.equal(num('m7u01s2n08', '-6 °C'), 1); assert.equal(num('m7u11s4a02', '122 °F'), 1); assert.equal(num('m7u11s4a02', '122 °C'), 0.5);   // What is 50 °C in °F?
  assert.equal(num('m5u12s2r03', '80 cm'), 1);   // Growth from week 0 to week 6 (cm)?
  assert.equal(num('m9u10s4r01', '30 km/h'), 1); for (const a of ['30 km', '30 min']) assert.equal(num('m9u10s4r01', a), 0.5, a);   // 15 km in 30 min. Speed (km/h)?
  const u = (id, v) => g(id, { v, u: byId(id).unit }).frac; assert.equal(u('u6s2a4', '10 °C per minute'), 1); assert.equal(u('u6s2a4', '10 °C'), 0.5); assert.equal(u('u7s1p14', '2.7 g per cm³'), 1); assert.equal(u('u7s1p14', '2.7 kg per m³'), 0.5);
  const w = (unit, typed) => g({ type: 'num', prompt: 'Work it out.', answer: 5, unit, units: [unit], tol: 0 }, { v: '5 ' + typed, u: unit }).frac;   // units written out
  for (const [k, l] of Object.entries({ 'cm³': 'cubic centimetres|centimetres cubed|cm cubed|cm3', 'm²': 'square metres|metres squared|sq m', 'g/cm³': 'grams per cubic centimetre|g per cm3', 'N/m²': 'newtons per square metre|N per m²', 'km/h': 'km each hour|km per h|kilometres per hour', N: 'newtons|newton', Ω: 'ohms', A: 'amps|amperes', mA: 'milliamps', V: 'volts', W: 'watts', J: 'joules', '%': 'per cent|percent', days: 'day' })) for (const a of l.split('|')) assert.equal(w(k, a), 1, a + ' for ' + k);
  for (const [k, a] of [['cm³', 'square centimetres'], ['cm³', 'cm'], ['m²', 'metres'], ['g/cm³', 'grams'], ['N/m²', 'newtons'], ['km/h', 'km'], ['A', 'volts'], ['mA', 'amps'], ['days', 'weeks']]) assert.equal(w(k, a), 0.5, a + ' for ' + k);
});
test('× and ÷ are not the same sign (MARKER-OPS-01)', () => {
  for (const [id, bad, good] of [['m8u01s1r01', '2^4 ÷ 3', ['2^4 × 3', '2⁴ × 3', '2^4x3', '3 × 2^4', '2^4*3']], ['m9u01s2r01', '7 ÷ 10^3', ['7 × 10^3', '7×10³', '7 x 10^3']], ['m7u09s1r07', '÷2', ['×2', 'x2', '* 2']], ['m8u01s1k01', '7 ÷ 13', ['7 × 13', '13x7', '7*13']]]) { assert.ok(!g(id, bad).ok, bad); for (const a of good) assert.ok(g(id, a).ok, id + ' ' + a); }
  assert.ok(!g('m8u01s3k02', '12').ok); assert.ok(g('m8u01s3k02', '±12').ok); assert.ok(g('s9u12v5k1q', 'Ω').ok);
  for (const q of all) if (q.type === 'short') for (const a of q.accept || []) if (/[×÷]/.test(a) && a[0] !== '/') assert.ok(!g(q, a.replace(/[×÷]/g, c => (c === '×' ? '÷' : '×'))).ok, q.id + ' ' + a);
});
test('a spelling slip is forgiven, another idea is not (MARKER-OPPOSITE-01)', () => {
  const ok = (w, a) => g({ type: 'short', prompt: '', accept: [w] }, a).ok;
  for (const [w, a] of [['independent', 'dependent'], ['invertebrates', 'vertebrates'], ['exothermic', 'endothermic'], ['increases', 'decreases'], ['insoluble', 'soluble'], ['unbalanced', 'balanced'], ['irreversible', 'reversible'], ['reflection', 'refraction'], ['conduction', 'convection'], ['quantitative', 'qualitative'], ['chloride', 'chlorine'], ['due north', 'due south'], ['two hundred', 'ten hundred']]) { assert.ok(!ok(w, a), a + ' for ' + w); assert.ok(!ok(a, w), w + ' for ' + a); }
  for (const [w, a] of [['independent', 'independant'], ['invertebrates', 'invertabrates'], ['reflection', 'refection'], ['conduction', 'condution'], ['photosynthesis', 'photosinthesis'], ['carbon dioxide', 'carbondioxide'], ['due north', 'due nroth'], ['chloride', 'cloride'], ['decomposition', 'decompositon']]) assert.ok(ok(w, a), a + ' for ' + w);
});
test('the products of a reaction in either order (MARKER-CLOZE-ORDER-01)', () => {
  assert.equal(g('s9u01v1k1q', ['water', 'oxygen', 'glucose']).frac, 1); assert.equal(g('s9u01v1k1q', ['water', 'glucose', 'oxygen']).frac, 1);
  assert.ok(!g('s9u01v1k1q', ['oxygen', 'water', 'glucose']).ok); assert.ok(!g('s9u01v1k1q', ['water', 'oxygen', 'oxygen']).ok);
  assert.ok(!g('s7u09v3k1q', ['water', 'dioxide']).ok);   // "carbon {0} + {1}": carbon water is not a term
  assert.ok(!g('s7u11v2k1q', ['created', 'created', 'transferred']).ok); assert.ok(g('s7u11v2k1q', ['destroyed', 'created', 'transferred']).ok);
});
const passes = (q, t) => { const m = g(q, t); return m.ok || !!m.ask && !!q.follow; };   // a typed explanation in a film: the key words are there, the learner chooses the sentence (KEY-WORDS-01)
test('the answer shown to a learner is full marks when typed (SHOWN-FORM-01)', () => {
  assert.equal(G.answerText(byId('m3u06s1r03')), '1/4'); assert.equal(G.answerText(byId('m9u01s2k02')), '0.000008'); assert.equal(G.numShow(1.2e-7), '1.2 × 10^-7');
  const dec = (prompt, answer, tol) => { const q = { type: 'num', prompt, answer, tol, unit: '×' }, t = G.answerText(q); assert.equal(G.grade(q, { v: t, u: '×' }).frac, 1, t); return t; };
  assert.deepEqual([dec('Write your answer as a decimal.', 11 / 60, 0.005), dec('Write your answer as a decimal.', 299 / 600, 0.001), dec('Give it as a decimal (3 d.p.).', 4 / 7, 0.0005), dec('Write 3/8 as a decimal.', 0.375, 0)], ['0.18', '0.498', '0.571', '0.375']);
  const bad = all.filter(q => (q.type === 'num' && !g(q, { v: G.answerText(q), u: q.unit }).ok) || (['short', 'expr', 'explain'].includes(q.type) && !passes(q, G.answerText(q)))).map(q => q.id + ' ' + G.answerText(q)); assert.deepEqual(bad, []);
});
test('a sentence that says nothing never scores full in an explain question (RUBRIC-LOOSE-01, MARKER-SYN-OPT-01)', () => {
  const junk = ['I do not know the answer to this question yet.', 'I do not know why this happens because I was not listening.', 'I think it is because of the thing in the picture.', 'I am not sure how to do this one so I will leave it.', 'It is what it is and I like maths and science lessons a lot.', 'This question is very hard for me because I forgot the lesson.'];
  const bad = all.filter(q => q.type === 'explain').flatMap(q => junk.filter(j => g(q, j).ok).map(j => q.id + ': ' + j)); assert.deepEqual(bad, []);
});
test('steps: a right answer with no working keeps its marks and is asked for the steps', () => {
  const q = all.find(x => x.type === 'steps' && !x.why), r = g(q, { w: [], v: String(q.answer) }); assert.ok(r.ok); assert.match(r.fb[0], /write your steps/);
});
test('Check Progress questions (qn) are marked as before', () => {
  assert.equal(num({ qn: 1, type: 'num', prompt: '500 cm in m?', answer: 5, unit: '×', tol: 0 }, '5 cm'), 1);
});
test('the browser never writes the word null on a page (HINT-NULL-01)', () => {   // el() drops null; the DOM's own append / replaceChildren print it
  const bad = []; for (const f of ['app.js', 'qengine.js', 'admin.js', 'primary.js', 'tap.js']) { const t = fs.readFileSync(path.join(ROOT, 'web', f), 'utf8'), re = /\.(append|replaceChildren|prepend|before|after)\(/g; let m;
    while ((m = re.exec(t))) { let d = 0, str = null, top = ''; for (let i = re.lastIndex; i < t.length; i++) { const c = t[i]; if (str) { if (c === '\\') i++; else if (c === str) str = null; continue; } if ('\'"`'.includes(c)) { str = c; continue; } if ('([{'.includes(c)) d++; else if (')]}'.includes(c)) { if (!d) break; d--; } else if (!d) top += c; }
      if (/: ?null\b/.test(top) && !/\.\.\./.test(top)) bad.push(f + ':' + t.slice(0, m.index).split('\n').length); } }
  assert.deepEqual(bad, []);
  assert.match(fs.readFileSync(path.join(ROOT, 'web/admin.js'), 'utf8'), /box\.append\(\.\.\.\[\]\.concat\(kids\)\.filter\(/, 'the tabs of the admin page are lists with optional parts');
});

test('a calculation in a number box is not read as a number, a decimal comma is (MARKER-TIMES-01, MARKER-COMMA-01)', () => {
  const q = (answer, o = {}) => ({ type: 'num', prompt: 'Work it out.', answer, unit: '×', units: ['×'], tol: 0, ...o });
  for (const [a, v] of [[34, '3×4'], [3, '3x4'], [34, '3 × 4']]) { const r = g(q(a), { v, u: '×' }); assert.equal(r.answered, false, v); assert.ok(!r.ok, v); }
  for (const [a, v] of [[400, '400 ×'], [300, '3 × 10^2'], [0.625, '0,625'], [-0.5, '-0,5'], [1.331, '1,331'], [1331, '1,331'], [16000, '16,000'], [1.5, '1 1/2']]) assert.equal(num(q(a), v), 1, v);
  assert.equal(num(q(1331), '1.331'), 0); assert.equal(num(q(34, { qn: 1 }), '3×4'), 1);   // Check Progress papers are not changed
  for (const x of all.filter(x => x.type === 'num' && Number.isInteger(x.answer) && x.answer > 10 && x.answer < 100 && x.answer % 10)) assert.ok(!g(x, { v: String(x.answer).split('').join('×'), u: x.unit }).ok, x.id);
});
test('a unit list left at "– unit –" is asked for in Practice and costs the unit in a test (MARKER-NOUNIT-01)', () => {
  const q = byId('u2s3r1'), v = String(q.answer); assert.deepEqual([q.unit, [...q.units].sort().join()], ['cm²', 'cm,cm²']); assert.equal(g(q, { v, u: '' }).answered, false); for (const r of [{ v, u: 'cm²' }, { v: v + ' cm2', u: '' }, { v: v + ' square centimetres', u: '' }]) assert.equal(g(q, r).frac, 1);
  assert.equal(g('u1s1p22', { v: '22', u: '' }).frac, 1);   // a list that offers "no unit"
  assert.deepEqual(G.scoreTest([{ ...q, pts: 2 }], { [q.id]: { v, u: '' } }).per[q.id].pts, 1);
});
test('nothing is left to choose where the list has names of one unit only, or where the question names the unit: the right number is the whole answer (UNIT-GIVEN-01)', () => {
  const q = (prompt, unit, units) => ({ id: 'm3u05v9Aq25', type: 'num', prompt, answer: 12, unit, units, tol: 0, pts: 1 }), f = (q, u, v = '12') => G.grade(q, { v, u }, true).frac;
  for (const [p, a, b] of [['How long is the film?', 'min', 'minutes'], ['How much is in the box?', '$', 'dollars'], ['How much is it?', '€', 'euros'], ['How much warmer was Tuesday?', '°C', 'degrees'], ['How much juice is left?', 'l', 'litres'], ['How heavy is it?', 'lb', 'pounds'], ['How many has it?', 'corners', 'vertices'], ['How much gas is there?', 'cm³', 'mL']])
    for (const x of [q(p, a, [a, b]), q(p, b, [a, b])]) { assert.ok(G.oneUnit(x), p); for (const u of ['', a, b]) assert.equal(f(x, u), 1, `${p} ${u}`); assert.equal(f(x, '', '12 kg'), 0.5, p); assert.equal(f(x, '', '13'), 0); }
  for (const [p, u, L] of [['How many litres does the tank hold?', 'litres', ['litres', 'cm³']], ['Change 1.2 cm into mm.', 'mm', ['mm', 'cm']], ['What is its area in hectares?', 'hectares', ['hectares', 'm²']], ['How many whole pieces can be cut from it?', 'pieces', ['pieces', 'm']]]) assert.equal(f(q(p, u, L), ''), 1, p);
  for (const [p, u, L] of [['What is the area of the garden?', 'm²', ['m²', 'm']], ['The sides are given in cm. What is its area?', 'cm²', ['cm²', 'cm']], ['How much energy is wasted?', 'J', ['J', 'kJ']]]) { assert.ok(!G.oneUnit(q(p, u, L))); assert.equal(f(q(p, u, L), ''), 0.5, p); }
  // 2 1/2 is read aloud as "two and a half", and children write it so (MIXED-AND-01)
  const half = { ...q('How much is it?', '×', ['×']), answer: 2.5 }; assert.deepEqual(['2 1/2', '2 and 1/2', '2 & 1/2', 'two and a half', '2 and 1/3', '3 and 1/2'].map(v => f(half, '×', v)), [1, 1, 1, 1, 0, 0]);
  for (const [k, L] of [['1/8 and 5/8', ['1/8 and 5/8', '1⁄8 and 5⁄8', '1 / 8 and 5 / 8']], ['3, 2 and 1/2', ['3, 2 and 1/2']]]) for (const t of L) assert.equal(G.grade({ id: 'mat5-x-p1-q2', qn: 2, type: 'short', prompt: 'Write the numbers.', accept: [`/^\\W*${k.replace(/\//g, '\\s*\\/\\s*')}\\W*$/i`] }, t, true).frac, 1, t);   // two fractions are no mixed number
  for (const x of [{ type: 'short', accept: ['2 1/2'] }, { type: 'cloze', text: '{0} m', blanks: [['2 1/2']] }]) assert.deepEqual(['2 and 1/2', '2 and 1/3'].map(v => G.grade({ id: 'mat5-x-p1-q1', qn: 1, prompt: 'Fill in.', ...x }, x.type === 'short' ? v : [v], true).frac), [1, 0]);
});
test('steps: a minus before the currency sign (MARKER-CURRENCY-01)', () => {
  const w = ['−35 + 50 = 15', '15 − 28 = −13']; for (const v of ['−13', '−$13', '-$13', '$-13']) assert.equal(g('m7u01s1p07', { w, v }).frac, 1, v); assert.ok(!g('m7u01s1p07', { w, v: '$13' }).ok);
});
test('explanations: a denied key word, "I am not sure" and free numbers (MARKER-DENY-01, MARKER-LIST-01)', () => {
  const T = { m5u04s1a01: [['1, 2, 4, 4, 4', '4 4 4 4 4', 'My numbers are 1, 2, 3, 4, 4 because 4 comes up twice.'], ['I choose these five numbers: 4, 4, 5, 5, 5.', '2, 2, 4, 4, 1', '1, 2, 4, 4']], m5u04s2a02: [['5, 8, 12, 20'], ['1, 2, 3, 4', '10, 10, 10, 10']], m6u03s1a01: [['3, 3, 4, 6, 9'], ['3, 3, 4, 5, 6']],
    m3u09s2a02: [['410 and 299'], ['222 − 111 = 111']], m3u09s3a03: [['250 + 750, 450 + 550, 910 + 90'], ['250 + 750', '100 + 900, 200 + 800, 300 + 700']], m3u10s1a02: [['3 × 8 and 4 × 6', '2x12, 24 x 1'], ['3 × 8']], m6u02s2a01: [['3² + 4² = 5²', '36 and 64'], ['9 + 9 = 18']],
    p5u02s4n01: [["It gets higher because there are more vibrations and the ruler doesn't bend as much"], ["I don't think the pitch gets higher because the ruler won't vibrate faster."]],
    v2_s8u01_1_1_01: [['The iodine test only shows starch, it does not show sugar, but apple and honey have sugar in them.'], ['Iodine only tests for starch. The apple and honey contain no sugar either.']],
    u2s5n15: [['Jewellery is small and expensive. A truck weighs tonnes, so 10 kg does not matter compared to its mass.'], ['A ring is tiny and a lorry weighs tonnes. It does not matter which size it is.']],
    s9u08s2r04: [["Some particles do not have enough energy and some don't hit in the right direction."], ['Particles must collide the right way round but do not need enough energy to react.']],
    m5u02s1p04: [['It has 3 equal sides so at least two are the same.', 'isosceles needs 2 sides the same length'], ['There are more than two types of things here, but I am not sure how to explain them.']], m5u11s2a03: [['75 children go in cars of 8. How many cars do they need?'], ['I did not understand this question and I need help.']] };
  for (const [id, [yes, no]] of Object.entries(T)) { yes.forEach(a => assert.equal(g(id, a).frac, 1, id + ' ' + a)); no.forEach(a => assert.ok(g(id, a).frac < 1, id + ' ' + a)); }
  for (const q of all.filter(q => q.type === 'explain')) { assert.equal(g(q, q.model).frac, 1, q.id); for (const t of ['I do not know the answer to this question yet.', 'I am not sure because I do not know the answer.']) assert.equal(g(q, t).frac, 0, q.id + ' ' + t); }
});
test('ESL: the name of the person one speaks to is not part of the answer (MARKER-NAME-01)', () => {
  const q = { id: 'e3u08s3a03', type: 'short', strict: true, prompt: 'The question is missing. Mai: “___?” Dad: “No, I won\'t. The sea is too cold!”', accept: ['Will you swim today?'] };
  for (const a of ['Will you swim today, Dad?', 'Dad, will you swim today?', 'will you swim today, Dad']) assert.ok(g(q, a).ok, a);
  for (const a of ['Will you swim today, Leo?', 'Will you swim, Dad?', 'Dad']) assert.ok(!g(q, a).ok, a);
  assert.ok(!g({ ...q, prompt: 'Who is the tallest: Tom, Leo or Ben? Type one name.', accept: ['Tom'] }, 'Tom, Leo').ok);   // two names are two answers
});
test('the words after a wrong answer fit every question, not only the cells of Science 7 Unit 3 (CELL-WORDS-01)', () => {
  const odd = /main job|made from it|does this cell need/i, miss = q => q.type === 'match' ? Object.fromEntries(q.pairs.map(p => [p.l, '?'])) : q.type === 'order' ? [...q.items].reverse() : q.rows.map(w => w.a.map(() => '?'));
  const asked = all.filter(q => ['match', 'order', 'grid'].includes(q.type)); assert.ok(asked.length > 1900); assert.deepEqual(asked.filter(q => g(q, miss(q)).fb.some(t => odd.test(t.replace(/“[^”]*”/g, '')))).map(q => q.id), []);
});
/* 24 Dec 2026 */
const FS = await import('node:fs'), VM = await import('node:vm'), file = f => new URL('../' + f, import.meta.url);
const unitQ = (u, id) => { let r; const w = x => { if (Array.isArray(x)) x.forEach(w); else if (x && typeof x === 'object') { if (x.id === id && x.type) r = x; else Object.values(x).forEach(w); } }; w(JSON.parse(FS.readFileSync(file(`web/content/${u}.json`), 'utf8')).sections); return r; };
test('°C is taken the way learners type it (MARKER-CELSIUS-01)', () => {
  const oven = unitQ('stage18-unit11', 'm8u11s4n06'), g = (q, v) => G.grade(q, { v, u: q.unit }).ok;
  for (const v of ['20', '20 °C', '20°C', '20 C', '20oC', '20 ºC', '20℃', '20 degrees', '20 degrees C', '20 degrees Celsius', '20 °C per minute', '20 °C/min', '20 degrees a minute', '20 °C each minute']) assert.ok(g(oven, v), v);
  for (const v of ['20 cm', '20 kg', '20 °C per hour', '20 °F', '160 °C', '22.5 °C']) assert.ok(!g(oven, v), v);
  const final = unitQ('stage17-unit01', 'm7u01s2p06'); assert.ok(g(final, `${final.answer} C`)); assert.ok(!g(final, `${final.answer} °C per hour`));   // a temperature, not a rate
  const pairs = unitQ('stage17-unit01', 'm7u01s1n13'); assert.ok(!g(pairs, `${pairs.answer} °C`));   // it counts pairs
  const gas = unitQ('stage9-unit10', 's9u10s5a02'); assert.ok(g(gas, '6 grams per hour')); assert.ok(!g(gas, '6 g'));   // MARKER-RATE-01
});
const full = (q, t, g = G) => { const x = g.grade(q, t); return x.ok || !!x.ask; };   // every point is there: right, or the three sentences come (REVERSED-1227)
test('a right explanation keeps its mark beside "not … discovered" and "never pour water" (MARKER-DENY-ER-01)', () => {
  const m = unitQ('stage7-unit06', 's7u06s4a3'); assert.ok(full(m, 'He left gaps for elements that had not been discovered yet and predicted their properties.'));
  const a = unitQ('stage7-unit08', 'u8s1r6'); assert.ok(G.grade(a, 'Never pour water into acid – it can spit.').frac > 0);
  assert.ok(!full(unitQ('stage7-unit08', 'u8s1a1'), 'Hydrogen does not turn limewater milky.'));   // a real denial still scores nothing for that point
  assert.ok(full(unitQ('stage7-unit01', 'u1s2n10'), 'Not supported: light made no difference. She needs to change her idea, then run it again to be sure.'));
  const z = unitQ('stage8-unit01', 'v2_s8u01_1_1_01'); assert.ok(full(z, 'Iodine only shows starch, it does not show any sugar, which is also a carbohydrate in apple and honey.')); assert.ok(!full(z, 'The apple and honey contain no sugar and iodine only shows starch.'));
});
test('answer lists work on an old iPad: every model answer gets its mark (OLD-IPAD-02)', () => {
  const ctx = { module: { exports: {} } }; VM.createContext(ctx);
  VM.runInContext(`{ const R = RegExp, F = function (a, b) { if (/\\(\\?<[=!]/.test(a instanceof R ? a.source : String(a))) throw new SyntaxError('invalid group specifier name'); return b === undefined ? new R(a) : new R(a, b); }; F.prototype = R.prototype; globalThis.RegExp = F; }`, ctx);
  VM.runInContext(FS.readFileSync(file('web/shared/grade-core.js'), 'utf8'), ctx); const old = ctx.module.exports.grade ? ctx.module.exports : ctx.GradeCore, bad = []; let n = 0;
  for (const f of FS.readdirSync(file('web/content')).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) { const w = q => { if (Array.isArray(q)) q.forEach(w); else if (q && typeof q === 'object') { if (q.id && q.prompt && (q.type === 'explain' || q.type === 'short')) { const m = q.type === 'explain' ? q.model : G.answerText(q);
    if (m && full(q, m)) { n++; let ok = false; try { ok = full(q, m, old); } catch (e) { /* the page would stop here */ } if (!ok) bad.push(q.id); } } else Object.values(q).forEach(w); } }; w(JSON.parse(FS.readFileSync(file('web/content/' + f), 'utf8')).sections); }
  assert.ok(n > 9000); assert.deepEqual(bad, []);
});
/* 26 Dec 2026: the learner's own words round a typed answer, in every list of Maths and Science that has its keys here (lesson, films, Practice, reserve) */
const typedAll = [], numAll = [], plainA = q => (q.accept || []).map(String).filter(a => !(a[0] === '/' && a.lastIndexOf('/') > 0));
for (const f of FS.readdirSync(file('web/content')).filter(f => /^stage1?\d-unit\d+\.json$/.test(f))) { const w = x => { if (Array.isArray(x)) x.forEach(w); else if (x && typeof x === 'object') { if (x.type === 'short' && x.accept && !x.says) typedAll.push(x); else if (x.type === 'num' && x.answer != null) numAll.push(x); Object.values(x).forEach(w); } }; w(JSON.parse(FS.readFileSync(file('web/content/' + f), 'utf8')).sections); }
test('"It is A", "The answer is A", "x = 45" and "A." are A; "not A", "A and B" and "A or B" with a known wrong B are not (OWN-WORDS-01, DENIED-RIGHT-01)', () => {
  assert.ok(typedAll.length > 1350); const bad = [], tell = (q, t, right) => { if (G.grade(q, t).ok !== right) bad.push(`${q.id}: ${JSON.stringify(t)} should be ${right ? 'right' : 'wrong'}`); };
  for (const q of typedAll) { const S = plainA(q), wrong = (q.mis || []).flatMap(m => plainA({ accept: m[0] }));
    for (const a of S.slice(0, 3)) { for (const t of [a, `${a}.`, `It is ${a}`, `It’s ${a}.`, `The answer is ${a}`, `My answer is ${a}.`, `= ${a}`]) tell(q, t, true); if (/^[^a-z\d]{0,3}\d/i.test(a) && !/=/.test(S.join())) tell(q, `x = ${a}`, true);
      for (const t of [`not ${a}`, `It is not ${a}`, `It isn't ${a}`, `I don’t think it is ${a}`]) tell(q, t, false); }
    for (const b of wrong) for (const t of [b, `It is ${b}`, `The answer is ${b}`, `${S[0]} and ${b}`, `${b} or ${S[0]}`]) tell(q, t, false); }
  assert.deepEqual(bad.slice(0, 20), []);
});
test('a number in a sentence is that number; "It is not 45" and "It is 4 or 5" are asked for a number (OWN-WORDS-01)', () => {
  assert.ok(numAll.length > 9000); const bad = [], like = (q, t, v) => { const a = G.grade(q, { v: t, u: q.unit }), b = G.grade(q, { v, u: q.unit }); if (a.frac !== b.frac || a.answered !== b.answered) bad.push(`${q.id}: ${t}`); };
  for (const q of numAll) { const v = G.answerText({ ...q, unit: '×' }); for (const t of [`It is ${v}`, `The answer is ${v}.`, `= ${v}`, `x = ${v}`, `${v}.`]) like(q, t, v); if (q.unit && q.unit !== '×') like(q, `The answer is ${v} ${q.unit}`, `${v} ${q.unit}`); for (const t of [`It is not ${v}`, `It is ${v} or 99`]) if (G.grade(q, { v: t, u: q.unit }).answered) bad.push(`${q.id}: ${t}`); }
  assert.deepEqual(bad.slice(0, 20), []); const q = { id: 'm1', type: 'num', prompt: 'Area of the garden?', answer: 45, unit: 'm²', units: ['m²', 'm', 'cm²'], tol: 0 };
  for (const t of ['The area is 45 m²', 'Area = 45 m²', 'It’s 45 m².', 'It is forty-five']) assert.ok(G.grade(q, { v: t, u: 'm²' }).ok, t); assert.equal(G.grade(q, { v: 'The area is 45 m', u: '' }).frac, 0.5); assert.ok(!G.grade(q, { v: 'It is 54', u: 'm²' }).ok);
});
test('a right answer with "not", "no", "and" or "or" in it stays right (DENIED-RIGHT-01)', () => {
  const T = { s7u06s1f2: ['They do not move around, they just vibrate', 'They can’t move freely only vibrate', 'They do not move around and vibrate'], s7u07s2f1: ['It cannot rust without oxygen and water', 'water and oxygen, not salt'], s7u07v2k5q: ['not only oxygen from the air'], s7u06v4k6q: ['steel because aluminium is not magnetic', 'not aluminium but steel'],
    s8u01s2n07: ['There are no vegetables', 'not enough vegetables', 'there isn’t a vegetable'], s8u09s2f1: ['not just down, in every direction'], s8u09s3f3: ['The pressure decreases and the height increases', 'It does not increase it decreases', 'less, because there is not as much air above'], s8u09v5k6q: ['perfume and warm air'], s8u14v1k1q: ['not as they are now, as they were in the past'],
    s9u05v4k7q: ['not giant covalent but simple molecular'], s9u01xq01c: ['So that the light intensity does not change', 'If the distance is not the same the light changes'], s9u01xq02a: ['the plant with no fan and no bag', 'the plant without a fan'], s9u01v2k1q: ['so the plant does not wilt'], k7u07s3k06: ['rusts and plastic does not'], m7u14s3n05: ['It does not go straight down: 5 right and 5 down'] };
  const by = id => typedAll.find(q => q.id === id); for (const [id, l] of Object.entries(T)) for (const t of l) assert.ok(G.grade(by(id), t).ok, id + ' ' + t);
  for (const [id, l] of Object.entries({ s8u01s2n07: ['It is not vegetables', 'protein and fruit'], s7u06s4f1: ['left or right'], s7u06s3f5: ['a capital or a small letter'], s8u10s1f4: ['diverging or converging'], s8u11v1k6q: ['not the poles'], s9u01xq01c: ['The light is not the same'] })) for (const t of l) assert.ok(!G.grade(by(id), t).ok, id + ' ' + t);
  const g = (prompt, accept, t) => G.grade({ id: 's1', type: 'short', prompt, accept, hint: '' }, t).ok, more = 'Does a gas have more or less energy than a liquid?'; assert.ok(g(more, ['more'], 'It is more')); for (const t of ['The liquid is more', 'more or less']) assert.ok(!g(more, ['more'], t), t);   // words out of the question may change what is said
  const line = 'Write the equation of the vertical line through (4, 7).'; for (const t of ['It is x = 4', 'The line is x = 4']) assert.ok(g(line, ['x = 4'], t), t); for (const t of ['y = 4', 'so y = 4', 'The line is y = 4']) assert.ok(!g(line, ['x = 4'], t), t);
  assert.ok(g('What is the mode of 3, 5, 5, 8?', ['5'], 'The mode is 5')); for (const t of ['The mode is not 5', 'about 5', 'It is about 5']) assert.ok(!g('What is the mode of 3, 5, 5, 8?', ['5'], t), t);
});
test('a typed answer without a hint: numbers are checked as numbers, words as words (HINT-NUMBER-01)', () => {
  const say = (accept, id = 'm1') => G.grade({ id, type: 'short', prompt: '', accept }, 'zz').fb[0]; for (const a of ['9:25', '1, 2, 3, 6, 9, 18', '$3.75', '2 h 25 min']) assert.match(say([a]), /check each number/, a); for (const a of ['multiply by 2', 'heptagon', 'C']) assert.match(say([a]), /key word/, a); for (const a of ["won't", 'in', 'are']) assert.match(say([a], 'e7u01s1k01'), /key word/, a);
});
// the owner, 31 Dec 2026, 21:04: the papers take a right answer the way children write it, too (PAPER-PLAIN-01)
test('English is marked as before; the Check Progress papers now read a right answer in a sentence, and nothing else changes there (OWN-WORDS-01, PAPER-PLAIN-01)', () => {
  const s = { type: 'short', prompt: 'Which cans does a magnet pull out?', accept: ['steel', '/steel/i'], mis: [[['aluminium'], '']], hint: '' }, words = { type: 'short', prompt: 'Complete.', accept: ['steel'], hint: '' };
  for (const o of [{ id: 'mat8-a-p1-q1', qn: 1 }, { id: 'e7u01s1k01' }]) { for (const t of ['not steel', 'steel and aluminium']) assert.ok(G.grade({ ...s, ...o }, t).ok, t); assert.equal(G.grade({ ...words, ...o }, 'It is steel').ok, !!o.qn); assert.ok(!G.grade({ ...words, ...o }, 'It is not steel').ok); assert.equal(G.grade({ type: 'num', prompt: '', answer: 45, unit: '×', tol: 0, ...o }, { v: 'It is 45', u: '×' }).answered, false); }
});
test('a paper takes a right answer the way children write it; the value, the unit and the sign still have to be right (PAPER-PLAIN-01)', () => {
  const p = (prompt, accept, more) => ({ id: 'mat5-z-p1-q1', qn: 1, type: 'short', prompt, accept, model: 'Answer: ' + accept[0], hint: '', ...more });
  for (const [q, yes, no] of [
    [p('How many faces has a cube?', ['6']), ['6', 'six', 'The answer is 6', 'It is 6', 'I think it is 6', '6, I think', '6.0', 'Ans: 6', 'so 6'], ['five', 'sixteen', 'It is not 6', '5 or 6', '-6', '6.1', '60']],
    [p('The temperature falls by 9 degrees from 3 °C. What is it now?', ['-6 °C', '-6']), ['-6', 'minus 6', 'negative six', '−6 °C'], ['six', '6', 'plus 6']],
    [p('What fraction of the cake is left?', ['1/4']), ['1/4', '1 / 4', 'a quarter', 'one quarter'], ['a half', '4/1', 'three quarters']],
    [p('Work out the size of angle x.', ['150°', '150']), ['150 degrees', '150', 'The angle is 150°'], ['105 degrees', '150 cm', '150 or 30']],
    [p('Write the ratio red : blue in its simplest form.', ['3:2', '3 : 2']), ['3:2', '3 : 2', '3 to 2', 'The ratio is 3 to 2.'], ['2 to 3', '3 to 4', '6 to 4', '3 and 2']],
    [p('How long is the path in metres?', ['3000 m', '3000']), ['3000 metres', '3,000 m', 'three thousand'], ['3000 km', '300 metres', '3 metres']]])
    { for (const t of yes) assert.ok(G.grade(q, t).ok, `${q.accept[0]}: "${t}" is right`); for (const t of no) assert.ok(!G.grade(q, t).ok, `${q.accept[0]}: "${t}" is wrong`); }
  const four = p('How many equal parts are there?', ['/(?<![\\d.])4(\\.0+)?(?![\\d.])/']), two = p('How many are left?', ['/\\b2\\b/']), part = p('What fraction is shaded?', ['/(?<!\\d)1\\s*/\\s*4(?!\\d)/']);   // a pattern for 4 finds no 4 in "a quarter" (QUARTER-FOUR-01)
  for (const [q, t, r] of [[four, 'four', 1], [four, 'a quarter', 0], [four, 'three quarters', 0], [two, 'two', 1], [two, 'half', 0], [two, 'two and a half', 0], [part, 'a quarter', 1], [part, 'one fourth', 1], [part, 'three quarters', 0]]) assert.equal(G.grade(q, t).ok ? 1 : 0, r, `${q.accept[0]}: "${t}"`);
  const e = { id: 'esl6-z-p1-q1', qn: 1, type: 'short', prompt: 'Which picture shows the kite?', accept: ['D'], model: 'Answer: D', hint: '', subject: 'English' };
  for (const t of ['D', 'd', 'It is D', 'picture D', 'letter D', 'The answer is D.']) assert.ok(G.grade(e, t).ok, t); for (const t of ['B', 'picture B', 'C or D', 'not D', 'a dog']) assert.ok(!G.grade(e, t).ok, t);
});
// an independent reader of the films of Science 8 and 9 typed 4,349 answers: "It fell by 9 beats per minute", "infrared waves" and "20 thousand hertz" were refused
test('small words and words of the question may stand round a typed answer, a number may be typed in words (OWN-WORDS-02)', () => {
  const g = (prompt, accept, t, mis) => G.grade({ id: 's1', type: 'short', prompt, accept, mis, hint: '' }, t).ok, bpm = ['9 bpm', '/^\\s*9\\s*(bpm)?\\s*$/i'], volts = ['3 V', '/^\\s*3\\s*(v|volts)?\\s*$/i'], old = ['66 million', '/^66( million)?$/i'];
  for (const [prompt, accept, yes, no] of [
    ['By how many beats per minute did it fall?', bpm, ['It fell by 9 beats per minute', 'by 9', 'nine beats per minute', 'It fell 9'], ['9 minutes', 'minus 9', 'half of 9', 'more than 9', '9 or 8']], ['How many hertz?', ['20000 Hz', '/^20000( ?hz)?$/i'], ['20 thousand hertz', 'twenty thousand'], ['twenty', '2 thousand']],
    ['How many?', ['3500'], ['three thousand five hundred'], ['three thousand', 'five hundred']], ['How many million years ago did an asteroid strike?', old, ['66 million years ago', 'sixty-six million years ago'], ['66 years ago', '66 thousand']], ['What voltage does each lamp get?', volts, ['Each lamp gets 3 V', '3 V each'], ['3 A', '3 a lamp']],
    ['30 N pushes right and 12 N pushes left. What is the resultant force, in N?', ['18 N', '/^\\s*18\\s*(n|newtons)?\\s*$/i'], ['right 18 N', 'It is 18 N'], ['left 18 N', 'to the left 18 N', '18 N left']],
    ['Radiation transfers heat by which kind of waves?', ['infrared'], ['infrared waves', 'by infrared waves'], ['heat waves']], ['How is the extra stored in the body?', ['fat', 'as fat'], ['The extra is stored as fat'], ['The extra is stored']], ['The remains of ______ things, buried long ago.', ['living'], ['living things', 'of living things'], ['buried living']],
    // what is said must stay the same: another subject, a rival beside the answer, a word that makes another name with it
    ['Talc is 1 and quartz is 7 on the Mohs scale. Which one can scratch the other?', ['quartz'], ['quartz can scratch the other'], ['Talc can scratch quartz', 'talc quartz', 'quartz is scratched by talc']], ['Does a gas have more or less energy than a liquid?', ['more'], ['It has more'], ['The liquid is more', 'the liquid has more']],
    ['A walker goes from east to north on a map. Which compass direction is that?', ['west'], ['the direction is west', 'to the west'], ['north west', 'west north']], ['What colour do red and green light make?', ['yellow'], ['the colour yellow', 'they make yellow'], ['yellow red', 'red yellow']],
    ['In which material does light travel fastest: air, water or glass?', ['air'], ['in air'], ['air water', 'air, water']], ['Sound cannot travel through a vacuum, because a vacuum has no…', ['particles'], ['particles'], ['it has particles']], ['What is the water pressure, in kN/m²?', ['70 kN/m²', '/^\\s*70\\s*(kn\\/m²)?\\s*$/i'], ['It is 70 kN/m²'], ['70 kN']]]) {
    for (const t of yes) assert.ok(g(prompt, accept, t), `"${t}" is refused: ${prompt}`); for (const t of no) assert.ok(!g(prompt, accept, t), `"${t}" is taken: ${prompt}`); }
  assert.ok(!g('Which nutrient is it?', ['protein'], 'protein or fat', [[['fat'], '']])); const q = { id: 's1', type: 'short', prompt: 'By how much did it fall?', accept: ['9'], hint: '' };
  assert.ok(G.grade(q, 'It fell by 9').ok); assert.ok(G.grade(q, 'It fell by 9', true).ok, 'a Unit Test marks like Practice'); for (const x of [{ ...q, id: 'e7u01s1k01' }, { ...q, qn: 1 }]) assert.ok(!G.grade(x, 'It fell by 9').ok);   // English and the Check Progress papers keep what they had
});
test('no known wrong answer becomes right inside a sentence of the question (OWN-WORDS-02)', () => {
  const bad = []; let n = 0; for (const q of typedAll) { const W = [...new Set(String(q.prompt).match(/[A-Za-z]{4,}/g) || [])].filter(w => !G.grade(q, w).ok); for (const b of (q.mis || []).flatMap(m => plainA({ accept: m[0] }))) for (const w of W) for (const t of [`${b} ${w}`, `the ${w} is ${b}`, `${w} by ${b}`]) { n++; if (!plainA(q).includes(t) && G.grade(q, t).ok) bad.push(`${q.id}: ${t}`); } }
  assert.ok(n > 9000, `${n} sentences`); assert.deepEqual(bad.slice(0, 20), []);
});
test('look-alikes of Science are other words, in Maths and Science only (MARKER-OPPOSITE-01)', () => {
  const ok = (w, a, o = {}) => g({ id: 's1', type: 'short', prompt: '', accept: [w], ...o }, a).ok;
  for (const [w, a] of [['deforestation', 'reforestation'], ['deforestation', 'afforestation'], ['deforestation', 'forestation'], ['respiration', 'expiration'], ['respiration', 'inspiration'], ['chromatogram', 'chromatograph'], ['constructive', 'instructive'], ['constructive', 'obstructive'], ['exothermic', 'isothermic'], ['molten salt', 'molten sand'], ['astronomy', 'astrology'], ['physical quantities', 'physical qualities'], ['carbon dioxide', 'carbon oxide'], ['iron oxide', 'iron dioxide']]) assert.ok(!ok(w, a), a + ' for ' + w);
  for (const [w, a] of [['deforestation', 'deforestaton'], ['respiration', 'resperation'], ['chromatogram', 'cromatogram'], ['constructive', 'constructiv'], ['exothermic', 'exotermic'], ['molten salt', 'moltan salt'], ['astronomy', 'astronmy'], ['carbon dioxide', 'carbon dioxid']]) assert.ok(ok(w, a), a + ' for ' + w);
  assert.ok(ok('chromatogram', 'chromatograph', { qn: 1 }));
});
test('the words for a known wrong number come with its unit, too: "147 bpm", "It fell by 147" (MIS-UNIT-01)', () => {
  const bad = []; let n = 0; for (const q of typedAll) { const u = String(plainA(q)[0] || '').match(/^[\d.,]+\s*(\D+)$/); if (!u) continue; for (const [no, words] of q.mis || []) for (const b of no) if (/^\d[\d.]*$/.test(b)) for (const t of [b, `${b} ${u[1]}`, `It is ${b} ${u[1]}`]) { const r = G.grade(q, t); n++; if (r.ok || !r.fb.includes(words)) bad.push(`${q.id}: ${t} → ${r.ok ? 'right' : r.fb[0]}`); } }
  assert.ok(n > 300, `${n} answers`); assert.deepEqual(bad.slice(0, 20), []);
  const q = { type: 'short', prompt: 'By how many beats?', accept: ['9 bpm'], hint: 'H', mis: [[['147'], 'M']] }; assert.deepEqual(['147 bpm', 'It fell by 147', '147 or 9', 'not 147'].map(t => G.grade({ id: 's1', ...q }, t).fb[0]), ['M', 'M', 'H', 'H']); assert.equal(G.grade({ id: 'e7u01s1k01', ...q }, '147 bpm').fb[0], 'H');
});
test('"now living" is no slip of the pen for "not living", nor "90 change" for "no change" (NO-SLIP-01)', () => {   // two letters are forgiven in nine: a short answer with "no" or "not" is listed as an exact pattern
  const bad = []; let n = 0; for (const q of typedAll) for (const a of plainA(q).filter(a => /\bnot?\b/i.test(a))) for (const x of ['now', 'to', '10', '90']) { const t = a.replace(/\bnot?\b/i, x), rest = a.replace(/\bnot?\b ?/i, ''); n++; if (G.grade(q, t).ok && !G.grade(q, rest).ok) bad.push(`${q.id}: "${t}" passes for "${a}"`); }
  assert.ok(n > 40, `${n} tried`); assert.deepEqual(bad, []);
});
test('a gap question: the words for a wrong answer come only when that word stands in a wrong gap (HINT-TELLS-01)', () => {
  const q = { id: 's7u01v2k9', type: 'cloze', prompt: 'Fill the gaps.', text: 'Plants have {0} cells, bacteria have {1}.', blanks: [['many'], ['one']], mis: [[['one'], 'WORDS']], hint: 'HINT', pts: 1 };
  assert.deepEqual([['one', 'one'], ['few', 'one'], ['one', 'many']].map(a => G.grade(q, a).fb), [['WORDS'], ['HINT'], ['WORDS']]);
});
test('standard form: the power of ten has no significant figures, and the form that is asked for is the form that is marked (POWER-FORM-01)', () => {
  const n = (prompt, answer, v, o = {}) => G.grade({ type: 'num', prompt, answer, unit: '×', ...o }, { v, u: o.unit || '×' }).frac, sf = 'Work it out. Give your answer correct to 3 significant figures.', ord = 'Write 2.5 × 10⁴ as an ordinary number.', std = 'How far does it travel? Give your answer in standard form.';
  for (const [v, f] of [['3.45 × 10^-4', 1], ['3.45×10⁻⁴', 1], ['3.45e-4', 1], ['0.000345', 1], ['3.450 × 10^-4', 0.5]]) assert.equal(n(sf, 0.000345, v), f, v);
  for (const [v, f] of [['25000', 1], ['25 000', 1], ['25,000', 1], ['2.5 × 10^4', 0.5], ['2.5e4', 0.5], ['2500', 0]]) assert.equal(n(ord, 25000, v), f, v);
  for (const [v, f] of [['2.16 × 10^9', 1], ['2.16x10⁹', 1], ['2160000000', 0.5], ['21.6 × 10^8', 0.5], ['2.16 × 10^8', 0]]) assert.equal(n(std, 2.16e9, v, { unit: 'km' }), f, v);
  assert.equal(G.answerText({ type: 'num', prompt: 'Square it. Give your answer in standard form, correct to 3 significant figures.', answer: 4.489e13, unit: '×' }), '4.49 × 10^13');
  assert.equal(G.exprFn('sqrt(x + 4)')({ x: 5 }), 3);   // typed without the √ key
});
test('a question typed back unchanged is not its simplified answer (OWN-EXPRESSION-01)', () => {
  const f = (prompt, expr, v) => G.grade({ type: 'expr', prompt, expr, show: expr, vars: 'abmnx' }, v).frac;
  for (const [v, w] of [['32x^7', 1], ['32x⁷', 1], ['32 × x^7', 1], ['(32x^7)', 1], ['4x⁵ × 8x²', 0], ['4x^5*8x^2', 0], ['32x^5*x^2', 0]]) assert.equal(f('Simplify 4x⁵ × 8x².', '32x^7', v), w, v);
  assert.deepEqual(['8x^2', '√(64x^4)', 'sqrt(64x^4)'].map(v => f('Simplify √(64x⁴).', '8x^2', v)), [1, 0, 0]); assert.deepEqual(['3x + 5', '5 + 3x', '2x + 5 + x'].map(v => f('Simplify 2x + 5 + x.', '3x+5', v)), [1, 1, 0]);
  const bad = []; let n = 0; const walk = o => { if (Array.isArray(o)) return o.forEach(walk); if (!o || typeof o !== 'object') return; Object.values(o).forEach(walk); if (o.type !== 'expr' || !o.expr) return;
    for (const m of String(o.prompt).matchAll(/(?:simplify|expand|factorise)(?: and simplify)?(?: fully)?:?\s+(.+?)(?:\.(?:\s|$)|$)/gi)) { if (/[a-z]{4,}/i.test(m[1])) continue; n++; if (G.grade(o, m[1]).ok) bad.push(o.id + ' ' + m[1]); } };
  for (const x of fs.readdirSync(path.join(ROOT, 'web/content')).filter(x => /^stage1\d-unit\d+\.json$/.test(x))) walk(JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', x), 'utf8')));
  assert.ok(n > 100, n); assert.deepEqual(bad, []);
});
/* 28 Dec 2026, the 246 + 13 answers of the independent check: what holds two answers or figures of another lamp is asked about, never credited at once; what is right stays right.
   credit: full marks at once; ask: the page asks what is meant and no try is used; refuse: a try is used */
const took = (q, t, inTest) => { const m = G.grade(typeof q === 'string' ? byId(q) : q, t, inTest); return m.ok ? 'credit' : m.ask || m.answered === false ? 'ask' : 'refuse'; };
const each = (q, want, L) => { for (const t of L) assert.ok(want.includes(took(q, t)), `${took(q, t)}: ${t}`); };
test('two answers in one ("O positive is O negative"): the page asks which one is meant, no try is used (T02-1227, TWO-ANSWERS-01)', () => {
  each('s8u02v3k7q', ['credit'], ['It is O negative.', 'I think it is O-', 'the blood group is O negative', 'O neg because everyone can have it', 'O- as it has no A or B', 'O Rhesus negative', 'blood type O-', 'O negative, not AB positive', 'o negativ', 'Doctors use the O negative', 'it’s O−', 'O - because it has no markers']);
  each('s8u02v3k7q', ['ask'], ['O negative is O positive', 'O+ is O-', 'A+ = O-', 'O positive turns into O negative', 'O negative or O positive', 'O- and AB+', 'O+/O-', 'O positive. O negative.', 'B negative is O negative', 'A is O negative', 'O +/-', 'O or A negative', 'O+ but also O-', 'first O positive then O negative']);
  each('s8u02v3k7q', ['refuse'], ['O positive', 'O+', 'A negative', 'AB+', 'it is B negative', 'O', 'negative', 'not O negative']); assert.equal(took('s8u02v3k7q', 'O negative or O positive', true), 'refuse');   // a Unit Test asks nothing back
  // every typed question with a known wrong answer: what is left are sentences that are true ("graphite is carbon", "magma is lava") or say nothing ("yes is no")
  const open = new Set(), T = [(w, r) => `${w} is ${r}`, (w, r) => `The ${w} becomes ${r}`, (w, r) => `${r}. ${w}.`, (w, r) => `${r} but ${w}`]; let n = 0;
  for (const q of typedAll) { const r = plainA(q)[0]; for (const [no] of q.mis || []) for (const w of plainA({ accept: no })) for (const t of T) { n++; if (r && G.grade(q, t(w, r)).ok) open.add(q.id); } } assert.ok(n > 1500 && open.size <= 12, `${n} tried, ${[...open]}`);
});
test('"the other tank" is no name, and 1 m is not the depth of tank A: the page asks for the tank and the reason (T03-1227, OTHER-TANK-01)', () => {
  each('s8u09v2k1q', ['credit'], ['Tank A, it is deeper than the other tank.', 'A is deeper. The other tank is only 1 m deep.', 'A because the other tank has just 1 m of water', 'A has 2 m of water and the other tank has 1 m', 'Tank A has more pressure than the other tank because it is deeper.', 'Tank A because its water is deeper than in the other tank', 'A. It is twice as deep as the other tank.', 'Tank B is only 1 m deep and tank A is 2 m deep, so A.']);
  each('s8u09v2k1q', ['ask'], ['Tank B is shallow so I take the other one.', 'Tank B has 1 m of water. The other tank.', 'The other tank.', 'the other one because it is deeper', 'B is wide. The other one is deeper.', 'Not tank B, the other tank.', 'Tank A because tank B is 1 m deep and the other one is 1 m deep too.', 'B has 1 m. The other tank has 1 m. So it is A.', 'A. Tank B is 1 m deep and the other tank is 3 m deep.', 'B is 1 m deep and the other tank is shallower, so A.', 'A because the other tank is 2 m deep', 'A because the other tank is deeper', 'A is 1 m deep and the other tank is 2 m deep, so A']);
});
test('the figures are those of the lesson: 8% light and 92% heat, and the LED gives more light but not most of its energy (T04-1227)', () => {
  each('s7u11v3k7q', ['credit'], ['The tungsten bulb wastes most of its energy as heat, so it is less efficient.', 'Only 8% of the energy becomes light, the rest is wasted as heat.', 'It wastes 92% of its energy as heat and is less efficient than the LED.', 'The LED is more efficient and the tungsten bulb loses more energy as heat.', 'The old bulb turns most of the energy into heat and only 8% into light.', 'A tungsten bulb wastes a lot of energy as heat and its efficiency is low.', 'Just 8 percent becomes visible light and the rest goes to heat.', 'The LED turns more of its energy into light. The tungsten bulb wastes lots of energy as heat.']);
  each('s7u11v3k7q', ['ask', 'refuse'], ['The tungsten bulb wastes 80% of its energy as heat. Only 20% becomes visible light.', 'The tungsten bulb wastes 95% of its energy as heat. Only 5% becomes light.', 'It wastes most of its energy as heat and only 21% becomes light.', 'Only 31% becomes light and the rest is wasted as heat.', 'It wastes 85% of its energy as heat and is less efficient.', 'The LED turns most of its energy into light. The tungsten bulb wastes most of its energy as heat.', 'The tungsten bulb is only 10% efficient and wastes energy as heat.', 'about 15% becomes light and the rest is heat']);
});
test('an explanation is asked about before it is credited; every one that all learners meet has its three sentences (REVERSED-1227)', () => {
  const A = { p6u02s1n01: [['It is boiling at 75 °C.', 'The liquid boils, and the temperature is 75 degrees.', 'Boiling. The bubbles are everywhere and it stays at 75 °C.', 'It boils at seventy-five degrees because it does not get hotter.', 'the change is boiling and it is 75 C', 'It is boiling because there are bubbles in all the liquid and 75 is in the middle of 70 and 80.', 'The boiling point is 75 °C, the thermometer stays the same.', 'I think it boil at 75°C because the bubbles are in the whole liquid.'],
      ['It is not boiling at 75 °C, it only evaporates.', 'The liquid boils at 75 °C and then at 80 °C because it gets hotter all the time.', 'It is boiling and the temperature rises from 75 °C to 90 °C.', 'The liquid freezes at 75 °C after boiling.', 'Boiling happens only at the top at 75 °C.', 'It is melting at 75 °C, and boiling comes later.', 'At 75 °C it stops boiling and the bubbles are air from the room.', 'It evaporates at 75 °C. Boiling would have no bubbles.']],
    p6u06s2n01: [['It is refraction. The light bends when it leaves the water.', 'Refraction: the light changes direction at the surface and goes to the eye.', 'The light refracts, it bends away and comes to my eye.', 'Refraction bends the ray of light, so the eye can see the coin.', 'The effect is called refraction and the light is bent between water and air.', 'the light refracts because it change direction from water to air', 'Light from the coin bends at the top of the water. This is refraction.', 'It is refraction, the water makes the light bend over the rim.'],
      ['Refraction means that the light never bends in the water.', 'It is refraction: the light does not change direction, it goes straight to the eye.', 'Refraction makes the coin bend so it comes up.', 'It is reflection, not refraction. The light bends back from the water.', 'The light bends in the eye, and refraction is when the water moves the coin.', 'Refraction stops the light, so nothing bends and the coin shines by itself.', 'Refraction is when the rim bends down and the observer sees the coin.', 'The light refracts and bends down away from the eye, so the observer sees it.']],
    s7u06s2a3: [['The steam touches the cold mirror. It condenses into small drops of water.', 'Water vapour hits the cold mirror, its particles lose energy and slow down, so it condenses.', 'The hot shower makes steam. The mirror is cold so the steam turns into water drops.', 'Vapour in the air gets cold on the mirror and the particles come closer together and make drops.', 'The gas particles lose energy at the cold mirror and turn into liquid.', 'The air has water vapour in it, the vapour cools on the mirror and it condenses to drops', 'Steam goes to the mirror, cools down, and the particles slow down and make liquid water.', 'The water vapour cools down when it touch the mirror, so it condenses in tiny drops.'],
      ['The steam touches the cold mirror and its particles speed up, so it condenses into a gas.', 'The cold mirror heats the vapour. The particles get faster and condense.', 'The vapour touches the cold mirror, melts and condenses from liquid to gas.', 'The mirror gives cold particles to the steam and they turn into liquid glass.', 'Water vapour cools on the mirror. The particles move apart and condense.', 'The steam cools and the particles gain energy when they condense on the hot mirror.', 'The gas is in the cold mirror and it condenses out of the glass.', 'The vapour cools on the mirror, evaporates and turns into water from inside the mirror, and it condenses.']],
    s8u09s2r04: [['The particles hit the wall. At the bottom there is more water above, so the pressure is higher.', 'Water particles collide with everything. More water is above the bottom and it presses down, so there is more pressure at the bottom.', 'Deeper down there is more water on top, so the particles push harder and the pressure increases with depth. They hit the walls more.', 'Particles bump into the sides. The weight of the water above is bigger at the bottom, so the pressure is greater there.', 'The water particles hit you. At the bottom the pressure is more because there is more water above you.', 'Because particles collide with surfaces and at the bottom there is more weight of water, the pressure is greatest at the bottom.', 'At the botom there is more water above and the particles hit harder, so the pressure is higher at the bottom.', 'The particles keep moving and hitting. The deeper you go the more water is above, and the pressure gets higher.'],
      ['The particles collide. There is more water above at the bottom, but the pressure is greatest at the surface.', 'Particles hit the walls, and there is more water above, so the pressure increases with depth until it is zero at the bottom.', 'At the bottom the particles stop moving and do not hit anything, so the pressure is higher at the bottom with more water above.', 'More water above makes the particles hit less, and so the pressure is higher near the top.', 'The particles hit the surface. More water above pulls them up, so the pressure at the bottom is greater near the top.', 'Particles collide more at the top because there is more water above the pool.', 'The particles at the bottom are bigger and hit harder with more water above, so there is more pressure at the bottom.', 'The pressure is greater at the bottom because less water is above and the particles hit the floor.']],
    s9u12s1r04: [['Charge flows round the circuit. Voltage is the push from the cell.', 'The current flows, not the voltage. The voltage pushes the charge round.', 'Electrons move round the wires and the voltage is what pushes them.', 'It is the current that flows. Voltage is like a push that drives it.', 'Mia is wrong because electrons flow in the circuit and voltage is the push of the cell.', 'The charge flows through the lamp, and the voltage from the cell makes the charge move.', 'current is the flow of charge and voltage is the force that push it round', 'What flows is electric charge. The voltage of the cell is the push.'],
      ['Voltage flows round the circuit and charge is the push.', 'The current is the push, and the voltage goes round with the electrons.', 'The electrons flow, and the voltage flows with them as a push.', 'It is not the current that flows, the voltage flows and pushes the charge.', 'The charge flows and pushes the voltage through the lamp.', 'Charge does not flow at all. Voltage is a push that flows through the lamp.', 'Mia is right: the current flows and the voltage is the push that travels round the wires.', 'The voltage is pushed round by the charge that flows in the cell.']] };
  for (const [id, [right, wrong]] of Object.entries(A)) { each(id, ['ask'], right); each(id, ['ask', 'refuse'], wrong); }
  const S = fs.readdirSync(path.join(ROOT, 'web/content')).filter(f => /^stage[5-9]-unit/.test(f)).flatMap(f => JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')).sections.flatMap(s => ['req', 'prac', 'adv', 'more', 'ext', 'reserve'].flatMap(k => (s[k] || []).map(q => [f, k, q])))).filter(([, , q]) => q.type === 'explain');
  assert.deepEqual(S.filter(([f, k, q]) => (k === 'req' || /^stage[56]/.test(f)) && !q.follow).map(([, , q]) => q.id), []);
  for (const [, , q] of S) if (q.follow) { const m = G.grade(q, q.model); assert.ok(m.ask && !m.ok, q.id); for (const l of q.follow.lines) { const o = l.options, r = o.filter(x => x.ok); assert.ok(r.length === 1 && o.length === 3 && new Set(o.map(x => x.t)).size === 3, q.id); assert.ok(o.every(x => x.t.length <= 125 && (x.ok || x.fb && x.fb.length <= 110 && !x.fb.includes(r[0].t))), `${q.id}: a wrong sentence explains itself and does not give the right one away`); } }
  // the page: what the server says of an explanation counts only when the AI has read it; its bare key words are no second opinion
  assert.match(fs.readFileSync(path.join(ROOT, 'web/qengine.js'), 'utf8'), /Array\.isArray\(r\.hits\) && \(q\.type === 'para' \|\| r\.via === 'ai'\)/);
});
const typed = (accept, o = {}) => ({ id: 'm8x', type: 'short', prompt: 'Work it out.', accept, hint: '', ...o }), KINDS = [{}, { qn: 1, id: 'mat8-a-p1-q1' }, { qn: 3, id: 'cp6-sci-a-p1-q3' }];   // a course, a Progress Check paper, a Checkpoint paper
test('a word of one letter is a name: another letter, or none, is no slip of the pen (LABEL-SLIP-01)', () => {
  for (const o of KINDS) for (const [a, yes, no] of [['point K', ['point K', 'Point k', 'piont K'], ['point H', 'point', 'point X']], ['plate F', ['plate F', 'the plate F', 'plaet F'], ['plate E', 'plate']], ['lamp T', ['lamp T'], ['lamp L', 'lamp']], ['vitamin C', ['vitamin C', 'vitamine C'], ['vitamin D', 'vitamin']], ['y-axis', ['y-axis', 'y axis', 'yaxis'], ['x-axis', 'x axis']], ['point A', ['point A', 'the point a'], ['point B', 'point']], ['as a gas', ['as a gas', 'as a gass'], ['as gas x']]])
    { each(typed([a], o), ['credit'], yes); each(typed([a], o), ['refuse', 'ask'], no); }
  const gaps = v => G.grade({ id: 'cp6-sci-a-p1-q4', qn: 4, type: 'cloze', prompt: '', text: 'It is {0} beside {1}.', blanks: [['plate F'], ['point K']] }, v).hits; assert.deepEqual([gaps(['plate F', 'point K']), gaps(['plate E', 'point k'])], [[true, true], [false, true]]);
});
test('a letter as an answer is compared exactly in English papers, too (LABEL-SLIP-02)', () => {
  const E = [{ qn: 1, id: 'esl9-a-p1-q1' }, { qn: 1, id: 'cp6-esl-a-p1-q1' }], gap = (id, L, v) => G.grade({ id, qn: 1, type: 'cloze', prompt: '', text: 'It is {0}.', blanks: [L] }, [v]).hits[0];
  for (const o of E) for (const [L, yes, no] of [[['D', 'section D'], ['D', 'd', '(D)', 'D.', 'section D', 'Section d', 'the section D', 'sectoin D'], ['B', 'section B', 'section', 'section DB', 'A, D', 'a d', 'A D', 'D, B']], [['A', 'section A'], ['A', 'a', 'section A', 'Section a'], ['section', 'section B', 'B']],
    [['row F'], ['row F', 'the row f'], ['row G', 'row']], [['such a'], ['such a', 'such an'], ['such']], [['in the zoo'], ['in the zoo', 'at the zoo'], ['in the box', 'the zoo']], [['ten hours'], ['ten hours', 'ten huors'], ['two hours']], [['ten to five'], ['ten too five'], ['ten to nine']], [['her old cat'], ['his old cat'], ['her old car']], [['T-shirt'], ['T-shirt', 't shirt', 'tshirt'], ['shirt']], [['an umbrella'], ['umbrella', 'a umbrella', 'umbrela'], ['umbrellas and a']]])
    { each(typed(L, o), ['credit'], yes); each(typed(L, o), ['refuse', 'ask'], no); for (const v of yes) assert.ok(gap(o.id, L, v), v); for (const v of no) assert.ok(!gap(o.id, L, v), v); }
});
test('a spelling slip is never the opposite word, in papers as in the courses (OPPOSITE-PAPER-01)', () => {
  for (const o of KINDS) for (const [a, yes, no] of [['insoluble', ['insoluble', 'insolubel', 'insolluble'], ['soluble']], ['conductor', ['conductor', 'conducter'], ['convector']], ['non-conductor', ['non-conductor', 'non conductor'], ['non-convector']], ['south pole', ['south pole', 'sotuh pole'], ['north pole']], ['is reflected', ['is reflected', 'is relfected'], ['is refracted']], ['unreactive', ['unreactive', 'unreactiv'], ['reactive']]])
    { each(typed([a], o), ['credit'], yes); each(typed([a], o), ['refuse', 'ask'], no); }
});
test('a number may stand close to its unit, two numbers never grow together (UNIT-SPACE-01)', () => {
  for (const o of KINDS) for (const [a, yes, no] of [['0.45 A', ['0.45 A', '0.45A'], ['0.45V', '45A', '0.45']], ['18 ohms', ['18 ohms', '18ohms'], ['18volts', '8ohms']], ['70 cm', ['70 cm', '70cm', '70CM'], ['70mm', '7cm', '70m', '7 0cm']], ['55 °C', ['55 °C', '55°C'], ['5 5°C', '55°F']], ['1 1/2', ['1 1/2'], ['11/2', '1 12']], ['5 30 pm', ['5 30 pm', '5 30pm'], ['530pm', '53 0pm']]])
    { each(typed([a], o), ['credit'], yes); each(typed([a], o), ['refuse', 'ask'], no); }
  const cell = v => G.grade({ id: 'cp6-sci-a-p1-q5', qn: 5, type: 'table', prompt: '', head: ['Lamp', 'Time'], rows: [['A', { ans: '20 min' }]] }, [{ 1: v }]).ok; assert.deepEqual(['20 min', '20min', '20 h', '2 0min'].map(cell), [true, true, false, false]);
});
test('"3,5" is 3.5, "2,000" and "2 000" are 2000, also with a unit, in gaps, explanations, working and algebra; a list or a pair is no number (COMMA-NUMBER-01)', () => {
  for (const o of KINDS) for (const [a, yes, no] of [['3.5', ['3.5', '3,5'], ['3, 5', '(3,5)', '35', '3 5', '5,3', '3,5,7', '3,50,1']], ['3.5 cm', ['3,5 cm', '3,5cm'], ['3,5 mm', '3, 5 cm']], ['$2.75', ['$2,75'], ['$2, 75', '$275']], ['0.625', ['0,625'], ['0625', '6,25']], ['625', ['625'], ['0,625', '6 25']], ['3', ['3'], ['3,000', '3,1']], ['2000 ml', ['2,000 ml', '2 000 ml', '2,000ml'], ['2,00 ml', '20 00 ml', '2 0 0 0 ml', '2,000,000 ml']],
    ['1250000', ['1,250,000', '1 250 000'], ['1,25', '125 0000']], ['12345.6', ['12,345.6', '12 345.6', '12 345,6'], ['12,345,6']], ['1.331', ['1,331'], ['1331']], ['1331', ['1,331', '1 331'], ['1.331']], ['235', ['235'], ['2 3 5', '2,3,5', '23 5']], ['1 1/2', ['1 1/2'], ['11/2', '1 1,2']], ['(3, 5)', ['(3, 5)', '(3,5)'], ['3.5', '(3.5)', '(5,3)']], ['1, 2, 3, 6', ['1,2,3,6', '1, 2, 3, 6'], ['1.2, 3.6', '1236']]])
    { each(typed([a], o), ['credit'], yes); each(typed([a], o), ['refuse', 'ask'], no); }
  const f = (q, r) => G.grade(q, r).frac, ex = { id: 's7x', type: 'explain', brief: true, need: 1, rubric: [{ pt: 'the density is 2.7', kw: ['(?<![\\d.,])2\\.7(?!\\d)'] }], model: 'It is 2.7.' }; assert.deepEqual([f(ex, 'The density is 2,7 g/cm³.'), f(ex, 'The density is 2, 7 g/cm³.')], [1, 0]);
  const gap = { id: 'm7x', type: 'cloze', prompt: '', text: 'It is {0} m or {1} cm.', blanks: [['2.5'], ['2500']] }; assert.deepEqual([f(gap, ['2,5', '2 500']), f(gap, ['2,5', '2 5 0 0']), f(gap, ['2, 5', '25'])], [1, 0.5, 0]);
  assert.ok(f({ id: 'm7y', type: 'steps', prompt: '', answer: 9, unit: '', tol: 0, pts: 3, methods: [[0.5, 6]], model: [] }, { w: ['4,5 ÷ 9 = 0,5', '0,5 × 12 = 6'], v: '8' }) > 0.6); assert.equal(f({ id: 'm7e', type: 'expr', prompt: '', expr: '0.5*x + 3', vars: 'x' }, '0,5x + 3'), 1);
  assert.equal(took(typed(['3.5'], { id: 'e7u01s1k01' }), '3,5'), 'refuse');   // English keeps its marking
});
/* 28 Dec 2026, second round: what a learner types round the thought. All questions and sentences here are inventions */
const said = (kw, o = {}) => ({ id: 'sci7-x-p1-q1a', qn: 1, type: 'explain', brief: true, pts: 1, need: 1, prompt: 'Is Kai right? Say why.', rubric: [{ pt: 'the point', kw: [kw] }], model: '', ...o }), COURSE = { id: 's7x', qn: undefined };   // a paper, a lesson
const both = (kw, right, wrong, o) => { for (const c of [{}, COURSE]) { const q = said(kw, { ...o, ...c }); for (const [L, want] of [[right, 1], [wrong, 0]]) for (const t of L) assert.equal(G.grade(q, t, true).frac, want, `${c.id ? 'lesson' : 'paper'} "${t}" · ${kw}`); } };
test('"doesn\'t", "doesnt" and "does not" are read alike, in what a pattern looks for and in what it refuses (NT-GROUP, NT-TYPED)', () => {
  both('\\b(?:not|n.?t|never)\\b[^.]{0,20}\\bchang', ["It doesn't change.", 'it doesnt change', 'it doesn’t change', "The sum can't change", 'it will not change', 'it never changes'], ['It changes.', 'The plant can take a change', 'The magnet changes', 'They won the change', 'A donut changes']);
  both('\\b(not|n.?t) warm\\b.*\\b\\1 cold', ['It is not warm and not cold'], ['It is warm and cold']);   // a group that is asked for again keeps its number
  both('\\b(?:not round|n.?t round|flat)\\b', ["it isn't round", 'it is flat', 'it is not round'], ['it is round']);
  both('\\bis\\s+not\\s+round\\b|\\bcannot\\s+roll\\b', ["it isn't round", 'it isnt round', "it can't roll", 'it cant roll'], ['it is round', 'it can roll']);   // the pattern knows only one of the two
  both('\\bdon.?t\\s+melt', ["they don't melt"], ['they melt']);
  both('^(?![\\s\\S]*\\b(?:not|n.?t)\\b[^.]{0,20}\\bfloat)(?=[\\s\\S]*\\bfloat)', ['The cork floats.', "The cork floats, it doesn't sink.", "The stone doesn't move. The cork floats."], ["The cork doesn't float.", 'it doesnt float', 'The cork does not float.']);
  both('^(?=[\\s\\S]*\\bclay\\b)(?![\\s\\S]*\\bnot\\s+soft\\b)(?=[\\s\\S]*\\bsoft\\b)', ['Clay is soft.', "Clay is soft, it isn't hard."], ["The clay isn't soft.", 'the clay isnt soft', 'The clay is not soft.']);
  both("^(?:(?!\\b(?:not |n't))[^.])*\\bgas\\b", ['It becomes gas.', "It doesn't vanish, it becomes gas."], ['It does not become gas.']);   // a pattern that stops at a "not" inside its sentence reads n't as before, or the whole sentence would be struck
});
test('the verdict "no" denies nothing that stands behind it: "No because both are equal" (LEADING-NO)', () => {
  both('(?:\\bnot|\\bnever|\\bno(?!\\s*[,.;]))\\b[^.]{0,30}\\bequal\\b', ['No, they are not equal.', 'No two parts are equal', 'There is no equal part', 'They are never equal'], ['No because both are equal', 'No he is wrong, they are equal', 'no the parts are equal', 'I think no because they are equal', 'No, both are equal']);
  both('\\bno\\s+(?:change|longer|light)\\b', ['No change', 'no longer', 'No light gets in'], ['No it is light', 'no they change']);
});
test('"I think", "I guess so", "I don\'t know", "I\'m not sure" hold no key word and hide no verdict; what stands behind them counts (I-THINK)', () => {
  both('\\bthin\\w*', ['I think it is thin', 'I think that the thinner one is best', 'It is thinner, I think.'], ['I think so', 'I thing so', "I think so, I don't know.", 'I guess', 'In my opinion it is big']);
  both('(?:\\bnot|n.?t|\\bnobody)\\b[^.]{0,30}\\bknow', ['Nobody knows the time.', "We don't know the time."], ["I don't know", 'I dont know.', 'dont know', 'idk', "I don't know but it is nice"]);
  both('^(?!\\W*yes\\b)(?=[\\s\\S]*\\bheavy\\b)', ['I think no, it is heavy', 'No, it is heavy'], ['I think yes, it is heavy', 'I think that yes, it is heavy', 'In my opinion yes it is heavy']);
  both('^(?![\\s\\S]*\\bthat\\s+is\\s+right\\b)(?=[\\s\\S]*\\bheavy\\b)', ['I think that it is heavy'], ['I think that is right, it is heavy']);
  const sure = o => said('\\bnot\\b[^.]{0,20}\\bsure\\b', o), f = (q, t) => G.grade(q, t, true).frac; assert.equal(f(said('n.?t\\b[^.]{0,30}\\bknow'), "I don't know which box to tick"), 1);   // that says something
  assert.deepEqual([f(sure(), "I'm not sure."), f(sure(), "I'm not sure because it was done once"), f(sure({ prompt: 'Is it certain? Say why.' }), "I'm not sure. It was done once.")], [0, 1, 1]);
  for (const t of ['12', 'I think 12', 'I think it is 12', "12, I'm not sure"]) assert.ok(G.grade({ ...typed(['12', '/^\\D*12\\D*$/']), qn: 1, id: 'mat7-x-p1-q1' }, t).ok, t);
});
test('the signs of the units: Ω, °C and µ from any keyboard, behind the last answer of a calculation, in a cell and in a short answer; "5 $" is $5 (OHM)', () => {
  const calc = (unit, answer) => ({ id: 'sci9-x-p1-q1', qn: 1, type: 'steps', prompt: '', answer, unit, tol: 0.001, pts: 3, methods: [[1]] }), cell = ans => ({ id: 'sci9-x-p1-q2', qn: 2, type: 'table', prompt: '', head: ['A', 'B'], rows: [['x', { ans }]] });
  for (const [u, n, L] of [['Ω', 2.5, ['2.5 Ω', '2.5Ω', '2.5 Ω.', '2.5 \u2126', '2.5 ohms', 'R = 2.5 Ω', '2,5 Ω']], ['°C', 20, ['20 °C', '20 ℃', '20 ºC', '20˚C', '20 ° C', '20 C']], ['µA', 5, ['5 µA', '5 \u03bcA', '5µA']], ['$', 5, ['$5', '5 $', '5$', '5 dollars']]])
    for (const t of L) { assert.equal(G.grade(calc(u, n), { w: [], v: t }).frac, 1, 'calculation ' + t); if (!/=/.test(t)) assert.equal(G.grade(cell(n), [{ 1: t }]).frac, 1, 'cell ' + t); }
  for (const t of ['14.4.', '14.4 cm.', '14.4']) assert.equal(G.grade(cell(14.4), [{ 1: t }]).frac, 1, t); for (const t of ['2.6 Ω', 'Ω']) assert.ok(G.grade(cell(2.5), [{ 1: t }]).frac < 1, t);
  for (const o of KINDS) { each(typed(['20 °C'], o), ['credit'], ['20 °C', '20 ℃', '20 ºC', '20˚C']); each(typed(['20 °C'], o), ['refuse', 'ask'], ['20 °F', '21 ℃']); }
  assert.deepEqual(['3 \u03bcm', '3 µm', '3 mm'].map(v => num({ type: 'num', prompt: 'How long is it?', answer: 3, unit: 'µm', units: ['µm'], tol: 0 }, v)), [1, 1, 0]);
});
test('"less than 6", "nearly 6", "> 6" are not 6, unless the question compares or the number beside it is right as well; "about 6" and "at least 6" stay (LESS-THAN)', () => {
  const N = '/^[^\\d=]*(?<![\\d.,])6(?!\\d|[.,]\\d)(?:\\s+[a-z]+){0,6}\\s*\\.?\\s*$/i', q = o => ({ ...typed(['6', N]), qn: 1, id: 'mat7-x-p1-q1', prompt: 'How many cups does Kai fill?', ...o }), no = ['less than 6', 'more than 6 cups', 'fewer than 6', 'less then 6', 'nearly 6', 'just under 6', 'over 6', '< 6', 'It is > 6', 'bigger than 6'], ok = (x, t) => G.grade(x, t, true).ok;
  for (const t of ['6', '6 cups', 'It is 6.', 'about 6', '≈ 6', 'at least 6', '=> 6', '-> 6']) assert.ok(ok(q(), t), t); for (const t of no) assert.ok(!ok(q(), t), t);
  assert.ok(ok(q({ prompt: 'How many more cups does Kai fill?' }), 'more than 6')); assert.ok(ok(q({ accept: ['6', 'less than 6', N] }), 'less than 6')); assert.ok(ok(q({ accept: [N.replace('6(?!', '[5-8](?!')] }), 'nearly 6'));
  assert.ok(ok({ ...q(), prompt: 'Which sound can Kai not hear?', accept: ['the whistle', '/whistle/i'] }, 'the whistle, it is above 90'));   // an answer in words with the number in its reason
  const gap = { id: 'mat7-x-p1-q2', qn: 2, type: 'cloze', prompt: 'Fill the gaps.', text: 'He has {1} cups and {2} plates.', blanks: [['6', N], ['4']] }; assert.deepEqual([['', '6', '4'], ['', 'nearly 6', '4']].map(r => G.grade(gap, r).hits), [[true, true], [false, true]]);
  const calc = { id: 'mat7-x-p1-q3', qn: 3, type: 'steps', prompt: 'How many cups are there?', answer: 6, unit: 'cups', tol: 0, pts: 2, methods: [[2, 3]] }; assert.deepEqual(['6 cups', 'about 6', 'less than 6', '< 6'].map(v => G.grade(calc, { w: ['2 × 3'], v }).frac === 1), [true, true, false, false]);
});
test('the ends of "I\'m", "it\'s", "don\'t" and "I\'d" are no answer letters (SHORT-FORM-LETTER)', () => {
  for (const [k, yes, no] of [['m', ['M', "it's M", 'I choose M because it is long'], ["I'm sure it is K", 'I’m for K']], ['s', ['S', "It's S", 'bag s'], ["It's P", 'That’s P']], ['t', ['T'], ["I don't like K", "It can't be K"]], ['d', ['D', "I'd say D"], ["I'd say K"]]]) both(`\\b${k}\\b`, yes, no);
  both('\\b(?:m|n)\\b', ['N or so'], ["I'm for K"]);
});
test('a fraction typed as one sign, a decimal without its 0 and a mixed number are read in every kind of box (SHORT-NUMBER-01: ½, .48 and 2 1/2 were refused)', () => {
  const ok = (q, r) => G.grade({ id: 'm9u01x', prompt: 'Work it out.', ...q }, r, true).ok, steps = v => ({ w: ['0.6 x 0.8'], v });
  for (const t of ['1/2', '½', ' ½ ']) { assert.ok(ok({ type: 'short', accept: ['1/2'] }, t), 'short ' + t); assert.ok(ok({ type: 'cloze', text: '{0}', blanks: [['1/2']] }, [t]), 'gap ' + t); assert.ok(ok({ type: 'table', head: ['x', 'y'], rows: [['1', { ans: '1/2' }]] }, { 0: { 1: t } }), 'table ' + t); }
  assert.ok(ok({ type: 'short', accept: ['/^\\s*2 1\\/2\\s*$/'] }, '2½')); assert.ok(!ok({ type: 'short', accept: ['1/2'] }, '¼')); assert.ok(!ok({ type: 'short', accept: ['1/2'] }, '2½'));
  for (const v of ['0.48', '.48', '= .48', ' .48 m']) assert.ok(ok({ type: 'steps', pts: 2, answer: 0.48, unit: 'm', methods: [[0.6]] }, steps(v)), 'working ' + v);
  assert.ok(ok({ type: 'cloze', text: '{0}', blanks: [['0.48']] }, ['.48'])); assert.ok(!ok({ type: 'steps', pts: 2, answer: 48, methods: [[0.6]] }, steps('.48'))); assert.ok(!ok({ type: 'steps', pts: 2, answer: 0.48, methods: [[0.6]] }, steps('4.8')));
  for (const [e, yes, no] of [['5/2', ['2 1/2', '2½', '2.5', '5/2'], ['21/2', '2 1/4']], ['5x/2', ['2 1/2 x', '2½x', '2.5x'], ['2 1/3 x']], ['x + 3/2', ['x + 1 1/2', '1 1/2 + x', 'x+1½'], ['x + 11/2']]]) { for (const t of yes) assert.ok(ok({ type: 'expr', expr: e, vars: 'x' }, t), `${e} ← ${t}`); for (const t of no) assert.ok(!ok({ type: 'expr', expr: e, vars: 'x' }, t), `${e} ↚ ${t}`); }
});
test('a minus with a space behind it, "minus" and "negative" are the sign of the number (MARKER-MINUS-01)', () => {
  const neg = ['-1', '- 1', '−1', '− 1', 'minus 1', 'Negative 1', 'minus one'], more = ['- 1 °C', 'minus 1 °C', 'The answer is minus 1', 'The answer is - 1', '4 - 5 = - 1', '4 - 5 = minus 1'];
  for (const qn of [undefined, 3]) { const q = (type, answer) => ({ type, answer, tol: 0, prompt: 'Work it out.', unit: type === 'num' ? '×' : '', units: ['×'], pts: 2, methods: [[4]], lines: 3, id: 'cp6-mat-z-p2-q3', ...(qn && { qn }) });
    const ok = (type, answer, v) => G.grade(q(type, answer), type === 'num' ? { v, u: '×' } : { w: [], v }).ok;
    for (const v of [...neg, ...more]) { assert.ok(ok('steps', -1, v), v); assert.ok(!ok('steps', 1, v), 'not 1: ' + v); }
    for (const v of neg) { assert.ok(ok('num', -1, v), 'num ' + v); assert.ok(!ok('num', 1, v), 'num, not 1: ' + v); }
    for (const v of ['5 - 1', '5 minus 1', '12 - 1', '1']) assert.ok(!ok('steps', -1, v), v); assert.ok(ok('steps', 11, '12 - 1 = 11')); assert.ok(ok('steps', 11, '12 minus 1 = 11')); assert.ok(ok('steps', -0.5, '- 1/2')); if (!qn) assert.ok(ok('steps', -40, 'minus $40')); }
});
test('another sign, or "or" for a plus, is no slip of the pen (SIGN-SLIP-01)', () => {
  for (const o of KINDS) for (const [a, yes, no] of [['magnesium + oxygen', ['magnesium + oxygen', 'magnesiun + oxygen', 'magnesium+oxygen'], ['magnesium or oxygen', 'magnesium - oxygen', 'magnesium = oxygen']], ['more or less', ['more or less', 'more or les'], ['more less']]])
    { each(typed([a], o), ['credit'], yes); each(typed([a], o), ['refuse', 'ask'], no); }
});
test('the answer box of a question with working reads number words, halves and thirds, and never a part of them (MARKER-SAID-01)', () => {
  for (const qn of [undefined, 3]) { const ok = (answer, v) => G.grade({ type: 'steps', answer, tol: 0, prompt: 'Work it out.', unit: '', pts: 2, methods: [[4]], lines: 3, id: 'cp6-mat-z-p2-q3', ...(qn && { qn }) }, { w: [], v }).ok;
    for (const [a, yes, no] of [[2, ['two', 'two lamps', 'There are two lamps', '2 lamps', '2 cm', 'two lamps are on.'], ['2 and a half', 'two and a half', '2 thirds', 'two thirds', 'not 2', 'not two', '2 hundred', '2 dozen', '2 or 3', 'two or three', '2 or more', 'twenty-two lamps']],
      [2.5, ['2 and a half', 'two and a half', '2 and a half hours', 'two and a half hours', '2 1/2', '2½'], ['2', 'two', '3 and a half']], [0.75, ['three quarters', '3 quarters', '3/4'], ['3', 'a quarter']], [2 / 3, ['2 thirds', 'two thirds of the cake'], ['2', 'a third']], [0.5, ['a half', 'one half', 'half'], ['1', '2']],
      [24, ['twenty-four lamps', 'twenty four', '2 dozen eggs', '24 lamps'], ['20', '4', 'twenty']], [300, ['3 hundred', 'three hundred', 'three hundred people'], ['3']], [-2, ['minus two degrees', 'minus two'], ['two degrees']], [25, ['week 25', 'It is week 25'], ['week 2']]])
      { for (const v of yes) assert.ok(ok(a, v), `${a}: ${v}`); for (const v of no) assert.ok(!ok(a, v), `not ${a}: ${v}`); } }
  assert.ok(G.grade({ type: 'steps', answer: 250, tol: 0, prompt: 'How old is the rock?', unit: 'million years', pts: 1, methods: [[4]], lines: 3 }, { w: [], v: '250 million years' }).ok);
});
test('a long row of one sign is read as a short one (MARKER-RUN-01)', () => {
  const q = { ...typed(['/^(?:[\\s-]*-)*x$/']), qn: 3, id: 'cp6-sci-a-p1-q3' }, t = Date.now(); assert.ok(!G.grade(q, '-'.repeat(25)).ok); assert.ok(Date.now() - t < 1000);
  assert.ok(G.grade(typed(['12 cm']), '12' + ' '.repeat(30) + 'cm').ok); assert.ok(G.grade({ id: 'cp6-sci-a-p1-q4', qn: 4, type: 'cloze', prompt: '', text: '{0}', blanks: [['iron']] }, ['iron' + '.'.repeat(40)]).ok);
});
test('":" is a sign for division in a line of working, and a ratio keeps its numbers (MARKER-COLON-01)', () => {
  const f = (methods, w) => G.grade({ type: 'steps', answer: 99, tol: 0, prompt: 'Work it out.', unit: '', pts: 2, methods, lines: 3, qn: 3, id: 'cp6-mat-z-p2-q3' }, { w, v: '98' }).work.frac;
  assert.equal(f([[4]], ['12 : 3']), 1); assert.equal(f([[4]], ['12:3 = 5']), 1); assert.equal(f([[0.5]], ['3 : 6']), 1); assert.equal(f([[3, 5, 12]], ['3 : 5 = 12 : 20']), 1); assert.equal(f([[4]], ['12 : 5']), 0);
});
test('two gaps in a paper: the parts of a sum in any order, the same word for two answers only once (PAPER-GAPS-01)', () => {
  const f = (text, blanks, a, id = 'cp6-sci-a-p1-q4') => G.grade({ id, qn: 4, type: 'cloze', prompt: '', text, blanks }, a).hits, two = [['iron', 'copper'], ['copper', 'iron']];
  assert.deepEqual(f('Two metals: {0} and {1}.', two, ['iron', 'copper']), [true, true]); assert.deepEqual(f('Two metals: {0} and {1}.', two, ['copper', 'iron']), [true, true]); assert.deepEqual(f('Two metals: {0} and {1}.', two, ['iron', 'Iron']), [true, false]);
  assert.deepEqual(f('P {0} and Q {1}.', [['rises'], ['rises']], ['rises', 'rises']), [true, true]); assert.deepEqual(f('{0} + {1} → water', [['hydrogen'], ['oxygen']], ['oxygen', 'hydrogen']), [true, true]);
  assert.deepEqual(f('Look once every {0}. Write down the {1}.', [['night', 'day'], ['date', 'day']], ['day', 'day']), [true, true]);
  assert.deepEqual(f('He {0} and she {1}.', [['ran', 'walked'], ['walked', 'ran']], ['ran', 'ran'], 'cp6-esl-a-p1-q4'), [true, true]);   // English papers as they were reviewed
});
test('in a paper, too, the signs × and ÷ and the brackets round a sum are part of the answer (PAPER-OPS-01)', () => {
  for (const o of [{ qn: 1, id: 'mat7-b-p1-q19' }, { qn: 1, id: 'cp6-mat-a-p1-q6' }]) { const cl = (k, v) => G.grade({ ...o, type: 'cloze', prompt: '', text: '{0}', blanks: [[k]] }, [v]).ok, sh = (k, v) => G.grade(typed([k], o), v).ok;
    for (const f of [cl, sh]) for (const [k, yes, no] of [['÷ 3', ['÷ 3', '÷3', ': 3'], ['× 3', 'x 3', '3']], ['× 1.5', ['× 1.5', '×1.5', '1.5'], ['÷ 1.5']], ['2^4 × 3', ['2^4 × 3', '2⁴ × 3'], ['2^4 ÷ 3']], ['(0.3 + 1.2) × 6', ['(0.3 + 1.2) × 6', '(0.3 + 1.2) * 6'], ['0.3 + 1.2 × 6']], ['(3, −4)', ['(3, −4)', '3, −4', '(3, -4)'], ['(3, 4)']], ['a(b + 2)', ['a(b + 2)', 'a (b + 2)'], ['ab + 2']]])
      { for (const v of yes) assert.ok(f(k, v), `${k}: ${v}`); for (const v of no) assert.ok(!f(k, v), `not ${k}: ${v}`); } }
});
test("\"does'nt\", \"cannt\" and \"isnt\" are read as doesn't, can't and isn't in Mathematics and Science (MARKER-NT-02)", () => {
  const ex = (kw, id, t) => G.grade({ id, qn: 3, type: 'explain', brief: true, need: 1, prompt: 'Why?', rubric: [{ pt: 'it', kw: [kw] }], model: 'x' }, t).ok;
  for (const id of ['cp6-sci-a-p1-q3', 'sci6-a-p1-q3']) { for (const t of ["it doesn't move", "it does'nt move", 'it doesnt move', 'it does nt move']) assert.ok(ex("\\bdoesn't move", id, t), t);
    for (const t of ["it can't move", 'it cannt move', "it can'nt move", 'it cant move', "it ca'nt move"]) assert.ok(ex("\\bcan't move", id, t), t); assert.ok(ex('\\bcan take', id, 'it can take it')); }
  assert.ok(!G.grade({ id: 'cp6-esl-a-p1-q4', qn: 4, type: 'cloze', strict: true, prompt: '', text: '{0}', blanks: [["doesn't"]] }, ["does'nt"]).hits[0], 'in English the apostrophe is part of the answer');
});
/* 31 Dec 2026, 23:30: right answers of Practice that were refused for their order or their sign, and a number copied in words where digits are asked for */
test('a list is right in any order, unless the question asks for one (ANY-ORDER-01)', () => {
  const free = (id, u) => (u ? unitQ(u, id) : byId(id)), ok = (q, t) => G.grade(q, t).ok;
  for (const [q, yes, no] of [[free('m4u15s2r08'), ['16, 9, 4, 1', '4 1 16 9', '16, 9, 4 and 1', '1, 4, 9, 16'], ['16, 9, 4', '16, 9, 4, 2', '16, 9, 4, 4', '25, 16, 9, 4, 1', '16941']], [free('m7u02s6r04'), ['4, 3, 2', '4,2,3', 'x = 4, 3, 2', 'They are 4, 3 and 2.', '4; 3; 2'], ['5, 4, 3, 2', '4, 3', '4, 3, 2, 1']],
    [free('m7u02s6n03'), ['2, 1, 0, −1, −2', '0, 1, 2, - 1, minus 2'], ['2, 1, 0, 1, 2', '2, 1, 0, −1', '−2, −1, 1, 2']], [free('m7u02s6n16'), ['23, 19, 17, 13, 11'], ['19, 17, 13, 11']], [free('m7u02s6p07'), ['2, 1, 0'], ['2, 1']], [free('m7u02s6m04'), ['8, 7, 6'], ['9, 8, 7, 6']], [free('m8u02s6p03'), ['4, 3, 2, 1, 0'], ['4, 3, 2, 1']], [free('m8u02s6n09'), ['4, 3, 2, 1, 0, −1'], ['4, 3, 2, 1, 0, 1']],
    [free('m9u15s1r08'), ['175, 165, 155', '175, 155 and 165', '175 cm, 165 cm and 155 cm'], ['175, 165', '175, 165, 150']],
    [free('e6u04s6e07', 'stage26-unit04'), ['clever, portable and simple', 'portable, simple, clever'], ['clever and simple', 'clever, portable and tidier']], [free('e8u01s9e07', 'stage28-unit01'), ['stops and jumps'], ['stops']], [free('e8u02s6e07', 'stage28-unit02'), ['Sunday and Saturday', 'Sundays, Saturdays'], ['Sunday', 'Sunday and Monday']],
    [free('e8u09s4e06', 'stage28-unit09'), ['mysterious, slow'], ['mysterious']], [free('e5u02s2p06', 'stage25-unit02'), ['nuts, grains and vegetables'], ['nuts, grains and eggs']], [free('e5u03s2r03', 'stage25-unit03'), ['very cold and hard'], ['very cold and soft']], [free('e6u07s3p02', 'stage26-unit07'), ['bricks and falling glass'], ['bricks and falling walls']]])
    { for (const t of yes) assert.ok(ok(q, t), `${q.id}: ${t}`); for (const t of no) assert.ok(!ok(q, t), `${q.id}, not right: ${t}`); }
  for (const [id, t] of [['m3u01s2t03', '430, 340, 304'], ['m4u01s1p01', '43, 34'], ['m7u01s4t01', '18, 9, 6, 3, 2, 1'], ['m9u09s1r07', '5.5, 7, 8.5, 10'], ['s9u04s1n14', '1, 8, 8, 2'], ['s9u06s1n12', '2, 3, 4'], ['m4u18s1r01', '(1, 4)']]) assert.ok(!ok(byId(id) || typedAll.find(q => q.id === id), t), `${id} asks for an order: ${t}`);
  // … and explanations that name two things or a list
  for (const [id, p, ...L] of [['m7u02s6n05', 1, 'The list is 6, 5, 4, 3.'], ['m7u04s1n19', 0, '9, 8 and 7 always work.'], ['m8u09s4a03', 0, '−3 and 3 both give 9.', 'A negative and positive number give the same square.'], ['m8u07s1p05', 1, 'Only 5s and 2s in the denominator end.'], ['m8u07s1n10', 0, 'The prime factors of 80 are 5 and 2.'], ['m6u08s2p04', 0, 'Quarters and thirds are not alike.'], ['m8u05s3n21', 1, 'The triangles have the same size and shape.'],
    ['m7u08s3n03', 0, 'Both have the sides 6 cm, 7 cm and 4 cm.', 'Both have 7, 6 and 4.'], ['m7u13s2n16', 2, 'The numbers that work are 5, 3, 2 and 1.'], ['m7u05s2p07', 0, 'b and a lie on a straight line.'], ['m7u05s2p07', 1, 'c and b lie on a straight line.'], ['m7u07s1a03', 1, 'You can multiply the bottom and top by 2.', 'You can multiply the denominators and numerators by 2.'], ['m7u01s5n01', 0, 'You must look at the units and tens.'], ['m7u01s1n03', 0, 'She added the 4 and 9.'],
    ['u5s1n14', 0, 'It is wet and hot there, so they work fast.'], ['u5s2n14', 2, 'It eats animals and plants.'], ['u6s5n10', 0, 'B and A are the same compound.'], ['u8s2n21', 2, 'Alkalis and acids conduct electricity.'], ['u9s2a5', 1, 'The oxide has oxygen and tin in it.'], ['s8u06s1n19', 0, 'oxygen + iron → iron oxide'], ['s8u06s3n21', 2, 'oxygen + hydrogen → water'], ['s8u09s4n22', 0, 'Rods of steel, aluminium and copper.'], ['s8u14s2n16', 2, 'Near the Sun it lets out dust and gas.'], ['s9u04s1r04', 1, 'The neutrons and protons are in the nucleus.']])
    for (const t of L) assert.equal(G.grade({ ...byId(id), brief: true }, t).hits[p], true, `${id}: ${t}`);
  // a new list of numbers says that its order is free, or its question asks for an order
  const asks = /\border\b|\bfirst\b|\bnext\b|electronic structure|\(\s*[-−]?\d/i, open = typedAll.filter(q => !asks.test(q.prompt) && plainA(q).some(a => { const L = a.replace(/−/g, '-').split(/, ?| and /); return L.length > 1 && L.every(x => /^-?\d+(?:\.\d+)?$/.test(x)) && !G.grade(q, L.reverse().join(', ')).ok; })).map(q => q.id);
  assert.deepEqual(open, []);
});
test('"/" and ":" between two numbers are read as ÷ in an explanation; the fractions, ratios and times of a question stay what they are (DIVIDE-SIGN-01)', () => {
  for (const [id, ...L] of [['m3u03s1p04', '9 x 2 = 18, 18 / 2 = 9, 18 / 9 = 2', '9*2=18, 18/2=9, 18/9=2', '9 x 2 = 18, 18 : 2 = 9, 18 : 9 = 2', '9×2=18 18:2=9 18:9=2'], ['m3u10s1p04', '9 x 4 = 36, 36 / 4 = 9', '9 * 4 = 36, 36 : 9 = 4'], ['m6u14s1p04', '2.7 is 27 / 10 so the answer is 351 / 10 = 35.1', 'It is 351 : 10 = 35.1 because 2.7 is 27 : 10', '2,7 is 27 : 10 so it is 351 : 10 = 35,1'], ['m6u14s3p04', '15.6 is 156/10 so the answer is 13/10 = 1.3', '15.6 is 156 : 10 so it is 13 : 10 = 1.3'],
    ['m3u12s2a03', '30/2 = 15 minutes'], ['m7u03s1n10', 'No. 5000 : 1000 = 5'], ['m8u04s3p06', 'Multiply both by 100: 210 : 7 = 30'], ['m7u09s4p07', '/ 2 or − 5. Another pair like 20 → 10 decides.', ': 2 or − 5. Another pair like 20 → 10 decides.'], ['m8u09s4p05', 'He has the wrong order. It is / 2, then − 5.', 'He has the wrong order. It is : 2 then - 5.'], ['u2s2a2', 'Ben. The mean without the outlier is (15.1 + 15.2 + 15.0) : 3 = 15.1. Measure the book again to check it.']]) for (const t of L) assert.equal(g(id, t).frac, 1, `${id}: ${t}`);
  const E = all.filter(q => q.type === 'explain' && !q.says), with_ = (t, s) => t.replace(/ ?÷ ?/g, s), less = E.filter(q => /÷/.test(q.model)).filter(q => ['/', ' / ', ':', ' : '].some(s => g(q, with_(q.model, s)).frac < g(q, q.model).frac)).map(q => q.id); assert.deepEqual(less, []);
  let n = 0; const kind = E.flatMap(q => (q.wrong || []).filter(w => /÷|\d ?[/:] ?\d/.test(w)).flatMap(w => ['/', ':', ' : '].map(s => { n++; return passes(q, with_(w, s)) && `${q.id}: ${w}`; })).filter(Boolean)); assert.ok(n > 500, n); assert.deepEqual(kind, []);
  const q = (prompt, kw) => ({ id: 'm7x', type: 'explain', brief: true, need: 1, prompt, rubric: [{ pt: 'it', kw: [kw] }], model: 'x' }), f = (p, kw, t) => g(q(p, kw), t).frac;   // inventions
  assert.deepEqual([f('Explain how to find 8/5 of 45.', '÷ ?5', 'You take 8/5 of 45.'), f('Compare the mixes 6 : 4 and 9 : 6.', '^(?![\\s\\S]*3 ?: ?2)[\\s\\S]*÷ ?2', 'They are both 3 : 2.'), f('Why does the bell ring late?', '÷ ?4', 'It is a quarter, 1/4 of it.'), f('Why is it so?', '÷ ?2', 'Step 3: 2 more. Answer : 2')], [0, 0, 0, 0]);
  assert.deepEqual([f('Why is it so?', '12 ?÷ ?4', '12/4 = 3'), f('Why is it so?', '12 ?/ ?4', '12 / 4 = 3'), f('Why is it so?', '1/4', 'It takes ¼ of the cake.'), f('How much is it?', '30 ?÷ ?100', '1600 × 30 : 100 = 480'), f('How much is it?', '0\\.9 ?÷ ?1\\.2', 'It is 0,9 : 1,2 = 0,75')], [1, 1, 1, 1, 1]);
});
test('where a number has to be written in digits, words are not taken, in Practice, Unit Tests and papers (IN-DIGITS-01)', () => {
  assert.match(byId('m3u01s1k03').prompt, /in digits/);
  for (const [id, words, v] of [['m3u01s1r06', 'two hundred and fifty', '250'], ['m3u01s1p08', 'nine hundred and ninety', '990'], ['m3u01s1m04', 'one hundred and one', '101'], ['m3u01s1k03', 'seven hundred and nine', '709'], ['m4u01s3r08', 'two thousand three hundred and five', '2305'], ['m4u01s3k04', 'four thousand and sixty', '4060'], ['u6s3n09', 'four million', '4 000 000'], ['u6s3n09', '4 million', '4000000']]) { const q = byId(id), m = (t, test) => G.grade(q, { v: t, u: q.unit }, test);
    for (const t of [words, `It is ${words}.`, words.toUpperCase(), words.replace(/ and /, ' ')]) { const r = m(t); assert.ok(!r.ok && r.answered === false, `${id}: ${t}`); assert.match(r.fb[0], /digits/); assert.equal(m(t, true).frac, 0, t); } assert.ok(m(v).ok, v); assert.ok(m(v, true).ok, v); }
  const n = (prompt, answer) => ({ id: 'm3u01v9Aq01', type: 'num', prompt, answer, unit: '×', units: ['×'], tol: 0, pts: 1 }), is = (q, t) => G.grade(q, q.type === 'num' ? { v: t, u: '×' } : q.type === 'short' ? t : [t], true).ok, unseen = n('Write this number in digits: three hundred and twelve.', 312);
  assert.deepEqual(['312', 'three hundred and twelve', 'three hundred twelve', '3 hundred and 12'].map(t => is(unseen, t)), [true, false, false, false]); assert.equal(G.scoreTest([unseen], { m3u01v9Aq01: { v: 'three hundred and twelve', u: '×' } }).auto, 0);
  for (const o of [{ qn: 1, id: 'mat4-x-p1-q1' }, { id: 'm4x' }]) for (const q of [{ ...o, type: 'short', prompt: 'Write four thousand and seven in figures.', accept: ['4007'] }, { ...o, type: 'cloze', prompt: 'Write four thousand and seven in figures.', text: '{0}', blanks: [['4007']] }]) assert.deepEqual(['4007', '4,007', 'four thousand and seven', 'four thousand seven'].map(t => is(q, t)), [true, true, false, false], q.type);
  // where words say it as well, they stay right
  assert.deepEqual(['one', '1', '3/3', 'three thirds', '3'].map(t => G.grade(byId('m3u11s3m04'), { v: t, u: '×' }, true).frac), [1, 1, 1, 0, 0]);
  for (const [p, a, t] of [['How many digits has the number 4506?', 4, 'four'], ['Round 268 to the nearest ten. Answer in words or figures.', 270, 'two hundred and seventy'], ['Round 268 to the nearest ten. Answer in figures or in words.', 270, 'two hundred and seventy'], ['Write 48.2 to 1 significant figure.', 50, 'fifty'], ['Give the power of 10 as a number.', 100, 'one hundred']]) assert.ok(is(n(p, a), t), p);
  const cells = (prompt, ans, t) => G.grade({ id: 'm4x', type: 'table', prompt, head: ['a', 'b'], rows: [['x', { ans }]] }, [{ 1: t }], true).ok, both = 'Complete the table in words and in figures.';
  assert.deepEqual([cells('Write each number in digits.', 906, 'nine hundred and six'), cells('Write each number in digits.', 906, '906'), cells(both, 'nine hundred and six', 'nine hundred and six'), cells(both, 906, '906')], [false, true, true, true]);
});
test('"It is …" answers a question that asks for a decision, and what stands behind "I don\'t know but" counts (DECISION-IT-01, UNSURE-BUT-01)', () => {
  const q = (prompt, need, ...pts) => ({ id: 'mat5-x-p1-q1', qn: 1, type: 'explain', brief: true, need, pts: need, prompt, rubric: pts.map(kw => ({ pt: 'point', kw: [kw] })), model: 'x' }), f = (x, t) => Math.round(G.grade(x, t, true).frac * x.need);
  const even = q('Lina adds two odd numbers. The sum is even. Is this always true? Explain.', 2, '\\b(?:yes|always)\\b', 'pairs?'), rust = q('The nail turns brown. Is this a new material? Explain.', 2, '\\b(?:yes|new)\\b', 'rust|oxygen');
  assert.deepEqual(['It is always true.', "It's always true", 'always true', 'Yes', 'Always.'].map(t => f(even, t)), [1, 1, 1, 1, 1]); assert.deepEqual(['It is a new material.', 'This is a new material.', 'Yes.'].map(t => f(rust, t)), [1, 1, 1]);
  const said = 'the ones left over make a pair, so it is always true', why = 'it takes oxygen from the air, so it is a new material';
  for (const [x, t] of [[even, said], [rust, why]]) for (const s of ["I don't know but ", "I'm not sure but ", 'I do not know but I think ']) assert.equal(f(x, s + t), f(x, t), s + t);
  assert.equal(f(even, said), 2); assert.equal(f(even, "I don't know"), 0); assert.equal(f(rust, "I'm not sure."), 0);
});
test('in a test a right explanation counts from three words on, there is no second try; Practice still asks for a full sentence (EXPLAIN-SHORT-01)', () => {
  const q = { id: 'm6u04v9Aq21', type: 'explain', need: 1, pts: 2, prompt: 'Explain how to find n when 6n = 42.', rubric: [{ pt: 'divide by 6', kw: ['divid', '÷ ?6'] }], model: 'Divide both sides by 6, so n = 7.' }, f = (t, test) => G.grade(q, t, test).frac;
  assert.deepEqual(['Divide 42 by 6.', '42 ÷ 6 = 7', 'divide by 6', 'Divide', 'divide it', 'Multiply 42 by 6.'].map(t => f(t, true)), [1, 1, 1, 0, 0, 0]); assert.deepEqual(['Divide 42 by 6.', 'You divide both sides by 6.'].map(t => f(t)), [0, 1]);
  assert.match(G.grade(q, 'Divide 42 by 6.').fb[0], /too short/);
  // the points of Practice, typed as the whole answer; and those of the other questions of the unit: short ones earn no more often than in a longer sentence
  const E = all.filter(x => x.type === 'explain' && x.rubric && !x.says), short = p => { const n = p.pt.split(/\s+/).length; return n > 2 && n < 6; }, own = E.flatMap(x => x.rubric.filter(short).map(p => G.grade(x, p.pt, true).frac > 0)); assert.ok(own.length > 700 && own.filter(Boolean).length > .9 * own.length, own.filter(Boolean).length + ' of ' + own.length);
  const U = {}; E.forEach(x => (U[x.id.replace(/s\d+.*$/, '')] ||= []).push(x)); let bare = 0, long = 0; for (const L of Object.values(U)) L.forEach((x, i) => { const y = L[(i + 1) % L.length]; if (y !== x) for (const p of y.rubric.filter(short)) { bare += G.grade(x, p.pt, true).frac > 0; long += G.grade(x, 'I think that it is because ' + p.pt, true).frac > 0; } }); assert.ok(bare <= long + 5, `${bare} ${long}`);
});
