// What a learner types and what the marker and the page make of it, Maths and Science Stages 1–9 (23 Dec 2026, after the owner sent ChatGPT's staging report).
// Every rule is tried on the question that showed the fault and then on all public questions. Check Progress questions (they carry qn) keep their reviewed marker.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'), G = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js'));
const all = [];
for (const f of fs.readdirSync(path.join(ROOT, 'web/content'))) { const m = f.match(/^stage(\d+)-unit\d+\.json$/); if (!m || +m[1] > 19) continue;
  for (const s of JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')).sections) { for (const k of ['req', 'prac', 'adv', 'more', 'ext']) all.push(...(s[k] || []).flatMap(q => q.twin ? [q, q.twin] : [q])); all.push(...(s.stops || []).map(x => x.q).filter(Boolean)); } }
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
test('the answer shown to a learner is full marks when typed (SHOWN-FORM-01)', () => {
  assert.equal(G.answerText(byId('m3u06s1r03')), '1/4'); assert.equal(G.answerText(byId('m9u01s2k02')), '0.000008'); assert.equal(G.numShow(1.2e-7), '1.2 × 10^-7');
  const bad = all.filter(q => (q.type === 'num' && !g(q, { v: G.answerText(q), u: q.unit }).ok) || (['short', 'expr', 'explain'].includes(q.type) && !g(q, G.answerText(q)).ok)).map(q => q.id + ' ' + G.answerText(q)); assert.deepEqual(bad, []);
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
});
