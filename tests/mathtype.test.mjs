// The maths typesetter (web/mathtype.js) must not say more than the text it sets (TIMES-SIGN-01: "53 ÷ 6 = 8 r 5" stood on the page as "8r × 5", "1 h 20" as "1h × 20").  node --test tests/mathtype.test.mjs
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import vm from 'node:vm';
const WEB = new URL('../web/', import.meta.url), w = { matchMedia: () => ({ matches: false }), MutationObserver: class { observe() { } }, document: { readyState: 'loading', addEventListener() { } } }; w.window = w;
vm.runInContext(fs.readFileSync(new URL('mathtype.js', WEB), 'utf8').replace('window.AtomicMath = {', 'window.AtomicMath = { runTex,'), vm.createContext(w)); const M = w.AtomicMath;
const show = t => { let o = '', l = 0; for (const r of M.runs(t)) { const x = M.runTex(r.s.trim()); if (x == null) continue; o += t.slice(l, r.a) + '⟨' + x + '⟩'; l = r.b; } return o + t.slice(l); };
test('a letter with a number behind it is no product, a time stays whole', () => {
  assert.equal(show('53 ÷ 6 = 8 r 5.'), '⟨53 \\div 6 = 8⟩ r 5.'); assert.equal(show('18:40 + 1 h 55 min?'), '18:40 + 1 h 55 min?'); assert.equal(show('15m + 20 = 185 (M1).'), '⟨15m + 20 = 185⟩ (M1).');
  assert.equal(show('Class A 120/360 × 30 = 10'), 'Class A ⟨\\frac{120}{360} \\times 30 = 10⟩'); assert.equal(show('2(x + 3) = 4 × 5'), '⟨2\\left(x + 3\\right) = 4 \\times 5⟩'); assert.equal(show('(a) 8 × 5 = 40'), '(a) ⟨8 \\times 5 = 40⟩'); assert.match(show('f(x) = 2x'), /f/); assert.equal(show('Count in 5s: 5, 10, 15.'), 'Count in 5s: 5, 10, 15.'); assert.equal(show('P = 4s'), '⟨P = 4s⟩');
});
test('no Maths text gets a times sign that nobody wrote, and every formula can be set (PI-RED-01: 2πr stood in red as \\pir)', () => {
  const k = vm.createContext({ console }); vm.runInContext(fs.readFileSync(new URL('vendor/katex/katex.min.js', WEB), 'utf8'), k); const katex = vm.runInContext('katex', k), seen = new Set(), set = (x, at) => { if (!x || seen.has(x)) return; seen.add(x); try { katex.renderToString(x, { throwOnError: true, strict: 'ignore' }); } catch (e) { bad.push(`${at}: ${x} ${e.message}`); } };
  const bad = [], go = (v, id) => { if (typeof v === 'string') { if (!/^media\//.test(v)) for (const r of M.runs(v)) { const x = M.runTex(r.s.trim()) || ''; set(x, id); if (x.split('\\times').length > r.s.split(/[×·*]|\)(?=\d)/).length) bad.push(`${id}: ${r.s} → ${x}`); } } else if (v && typeof v === 'object') for (const [k, x] of Object.entries(v)) if (k !== 'accept') go(x, v.id || id); };
  for (const f of fs.readdirSync(new URL('content/', WEB)).filter(f => /^stage1\d-unit\d+\.json$/.test(f))) go(JSON.parse(fs.readFileSync(new URL('content/' + f, WEB))), f);
  assert.deepEqual(bad, []);
});
test('a mixed number from the fraction key of the answer box reaches the marker as one (MIXED-BOX-01: 4 17/24 arrived as 417/24)', async () => {
  const { createRequire } = await import('node:module'), num = createRequire(import.meta.url)('../shared/grade-core.js').parseNum, frac = (a, b) => ({ t: 'frac', a: [...a], b: [...b] });
  assert.equal(M.toPlain(['4', frac('17', '24')]), '4 17/24'); assert.equal(num(M.toPlain(['4', frac('17', '24')])), 4 + 17 / 24); assert.equal(M.toPlain(M.fromPlain('4 17/24')), '4 17/24');
  assert.equal(M.toPlain(['4', '+', frac('1', '2')]), '4+1/2'); assert.equal(M.toPlain(['3', frac('x', '2')]), '3x/2'); assert.equal(M.toPlain([frac('41', '2')]), '41/2');
});
