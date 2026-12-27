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
  assert.ok(g({ qn: 1, type: 'short', prompt: '', accept: ['2^4 × 3'] }, '2^4 ÷ 3').ok); assert.equal(num({ qn: 1, type: 'num', prompt: '500 cm in m?', answer: 5, unit: '×', tol: 0 }, '5 cm'), 1);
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
  const q = byId('u1s3n04'); assert.equal(g(q, { v: '6', u: '' }).answered, false); for (const r of [{ v: '6', u: 'cm³' }, { v: '6 cm3', u: '' }, { v: '6', u: 'mL' }]) assert.equal(g(q, r).frac, 1);
  assert.equal(g('u1s1p22', { v: '22', u: '' }).frac, 1);   // a list that offers "no unit"
  assert.deepEqual(G.scoreTest([{ ...q, pts: 2 }], { [q.id]: { v: '6', u: '' } }).per[q.id].pts, 1);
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
test('a right explanation keeps its mark beside "not … discovered" and "never pour water" (MARKER-DENY-ER-01)', () => {
  const m = unitQ('stage7-unit06', 's7u06s4a3'); assert.ok(G.grade(m, 'He left gaps for elements that had not been discovered yet and predicted their properties.').ok);
  const a = unitQ('stage7-unit08', 'u8s1r6'); assert.ok(G.grade(a, 'Never pour water into acid – it can spit.').frac > 0);
  assert.ok(!G.grade(unitQ('stage7-unit08', 'u8s1a1'), 'Hydrogen does not turn limewater milky.').ok);   // a real denial still scores nothing for that point
  assert.ok(G.grade(unitQ('stage7-unit01', 'u1s2n10'), 'Not supported: light made no difference. She needs to change her idea, then run it again to be sure.').ok);
  const z = unitQ('stage8-unit01', 'v2_s8u01_1_1_01'); assert.ok(G.grade(z, 'Iodine only shows starch, it does not show any sugar, which is also a carbohydrate in apple and honey.').ok); assert.ok(!G.grade(z, 'The apple and honey contain no sugar and iodine only shows starch.').ok);
});
test('answer lists work on an old iPad: every model answer gets its mark (OLD-IPAD-02)', () => {
  const ctx = { module: { exports: {} } }; VM.createContext(ctx);
  VM.runInContext(`{ const R = RegExp, F = function (a, b) { if (/\\(\\?<[=!]/.test(a instanceof R ? a.source : String(a))) throw new SyntaxError('invalid group specifier name'); return b === undefined ? new R(a) : new R(a, b); }; F.prototype = R.prototype; globalThis.RegExp = F; }`, ctx);
  VM.runInContext(FS.readFileSync(file('web/shared/grade-core.js'), 'utf8'), ctx); const old = ctx.module.exports.grade ? ctx.module.exports : ctx.GradeCore, bad = []; let n = 0;
  for (const f of FS.readdirSync(file('web/content')).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) { const w = q => { if (Array.isArray(q)) q.forEach(w); else if (q && typeof q === 'object') { if (q.id && q.prompt && (q.type === 'explain' || q.type === 'short')) { const m = q.type === 'explain' ? q.model : G.answerText(q);
    if (m && G.grade(q, m).ok) { n++; let ok = false; try { ok = old.grade(q, m).ok; } catch (e) { /* the page would stop here */ } if (!ok) bad.push(q.id); } } else Object.values(q).forEach(w); } }; w(JSON.parse(FS.readFileSync(file('web/content/' + f), 'utf8')).sections); }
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
  for (const q of numAll) { const v = G.answerText({ ...q, bare: true }); for (const t of [`It is ${v}`, `The answer is ${v}.`, `= ${v}`, `x = ${v}`, `${v}.`]) like(q, t, v); if (q.unit && q.unit !== '×') like(q, `The answer is ${v} ${q.unit}`, `${v} ${q.unit}`); for (const t of [`It is not ${v}`, `It is ${v} or 99`]) if (G.grade(q, { v: t, u: q.unit }).answered) bad.push(`${q.id}: ${t}`); }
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
test('English and the Check Progress papers are marked as before (OWN-WORDS-01)', () => {
  const s = { type: 'short', prompt: 'Which cans does a magnet pull out?', accept: ['steel', '/steel/i'], mis: [[['aluminium'], '']], hint: '' }, words = { type: 'short', prompt: 'Complete.', accept: ['steel'], hint: '' };
  for (const o of [{ id: 'mat8-a-p1-q1', qn: 1 }, { id: 'e7u01s1k01' }]) { for (const t of ['not steel', 'steel and aluminium']) assert.ok(G.grade({ ...s, ...o }, t).ok, t); assert.ok(!G.grade({ ...words, ...o }, 'It is steel').ok); assert.equal(G.grade({ type: 'num', prompt: '', answer: 45, unit: '×', tol: 0, ...o }, { v: 'It is 45', u: '×' }).answered, false); }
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
