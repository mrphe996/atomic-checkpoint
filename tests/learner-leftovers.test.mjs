// What was still open after the review of 23 Dec 2026: typed answers of Maths 3 to 6 give a learner something to go on after a wrong answer,
// and the small screen faults on the list stay fixed. Practice only: Unit Tests, Check Progress papers and English are not touched.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { spawnSync } from 'node:child_process'; import vm from 'node:vm';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'), G = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js')), all = [];
for (const f of fs.readdirSync(path.join(ROOT, 'web/content'))) { const m = f.match(/^stage(\d+)-unit\d+\.json$/); if (!m || +m[1] > 19) continue;
  for (const s of JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')).sections) for (const k of ['req', 'prac', 'adv', 'more', 'ext']) all.push(...(s[k] || []).map(q => ({ ...q, st: +m[1] }))); }
const has = t => !!String(t || '').trim(), byId = id => all.find(q => q.id === id);

test('number and typed answers of Maths 3 to 6 have a hint and a worked reason of their own', () => {
  assert.deepEqual(all.filter(q => q.st >= 13 && q.st <= 16 && ['num', 'short'].includes(q.type) && !has(q.hint) && !has(q.reason)).map(q => q.id), []);
});
test('a wrong option says what is wrong with it, never only "No." or "Not quite" (NO-WHY-01)', () => {
  assert.deepEqual(all.filter(q => ['mcq', 'multi'].includes(q.type) && q.options.some(o => !o.ok && /^(No|Not quite|Not this one|Try again|Wrong|Look again|Incorrect)?[.!…]*$/.test(String(o.fb || '').trim()))).map(q => q.id), []);
});
test('gap practice and target practice take a question out of the reserve only when it can say why an answer is wrong (GAP-WHY-01)', () => {
  const app = fs.readFileSync(path.join(ROOT, 'web/app.js'), 'utf8'), part = re => app.match(re)?.[1];
  assert.equal(app.split("pool === 'prac'").length, 2, 'the reserve is read in one place');
  const SC = createRequire(import.meta.url)('../shared/study-core.js'), pool = new Function('SC', `const markable = ${part(/const markable = (.*?);/)}; return ${part(/const gapPool = (.*?);   \/\//)}`)(SC);
  for (const f of fs.readdirSync(path.join(ROOT, 'web/content')).filter(x => /^stage\d+-unit\d+\.json$/.test(x))) {
    const pack = JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')), kept = new Set(pack.sections.flatMap(s => s.reserve || []).map(q => q.id)), qs = pool(pack);
    assert.deepEqual(qs.filter(q => kept.has(q.id) && !has(q.reason) || SC.oneAnswer(q)).map(q => q.id), [], f); assert.ok(qs.length >= 10, `${f}: ${qs.length} questions left`); }
});
test('a calculation of Maths 3 to 6 has a hint about its own numbers', () => {
  const old = /^(Use the link between multiplication and division|Use the decimal point or the ones column as a starting point|Split the first factor into tens and ones)\.$/;
  assert.deepEqual(all.filter(q => q.st >= 13 && q.st <= 16 && old.test(q.hint || '') && !(q.hint.startsWith('Split') && /^Calculate \d\d × \d\.$/.test(q.prompt))).map(q => q.id), []);
  assert.deepEqual(all.filter(q => q.st < 15 && /decimal point|power of ten/.test(q.hint || '') && !/\d\.\d/.test(JSON.stringify([q.prompt, q.answer]))).map(q => q.id), []);
});
test('an explanation shows no notes for a marker, and no step ends at "e.g.", inside a quotation or a bracket (MARK-NOTE-01, STEP-CUT-01)', () => {
  const window = { GradeCore: G }; vm.runInNewContext(fs.readFileSync(path.join(ROOT, 'web/qengine.js'), 'utf8'), { window, document: {} }); const cut = t => [...window.QE.sentences(t)], off = [];
  assert.deepEqual(cut('Step 1 (M1): 4 → 40. Step 2 (A1): 40 → 0.04. Any 3 points.'), ['Step 1: 4 → 40.', 'Step 2: 40 → 0.04.']); assert.deepEqual(cut('M1: side = 3 m. A1: area = 9 m².'), ['Side = 3 m.', 'Area = 9 m².']);
  assert.deepEqual(cut('Not always, e.g. 2 is even. He said: “No. Some dogs swim.” Any 3 points on a line. No. It sinks.'), ['Not always, e.g. 2 is even.', 'He said: “No. Some dogs swim.” Any 3 points on a line.', 'No. It sinks.']);
  let n = 0; for (const f of fs.readdirSync(path.join(ROOT, 'web/content')).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')).sections.forEach(s => [...s.stops.map(x => x.q), ...['req', 'prac', 'adv', 'more', 'grq'].flatMap(k => s[k] || [])].forEach(q => { if (!q.reason) return; n++; const l = cut(q.reason);
    if (!l.length || l.some(x => /\([MAB]\d\)|^[MAB]1:|^Any \d points?\.$|^1 mark each\.$/.test(x)) || l.slice(0, -1).some(x => /\b(?:e\.g|i\.e)\.$/i.test(x) || x.split('“').length > x.split('”').length || x.split('(').length > x.split(')').length)) off.push(q.id); }));
  assert.ok(n > 30000, n); assert.deepEqual(off, []);
});
test('a step that the author numbered has one number on the page (STEP-TWICE-01)', () => {
  const window = { GradeCore: G }; vm.runInNewContext(fs.readFileSync(path.join(ROOT, 'web/qengine.js'), 'utf8'), { window, document: {} }); const num = t => JSON.parse(JSON.stringify(window.QE.numbered(t))), off = []; let n = 0;
  assert.deepEqual(num('Method: check both. Step 1 (M1): the side is 3 m. It is given. Step 2: x = −3 × 2. Step 3, so: a = 5.'), [['Method: check both.'], ['The side is 3 m. It is given.', 'x = −3 × 2.', 'So: a = 5.']]);
  assert.deepEqual(num('It floats. Wood is light.'), [[], ['It floats.', 'Wood is light.']]);
  all.forEach(q => { if (!/Step \d/.test(q.reason || '')) return; n++; const [, own] = num(q.reason); const odd = own.find(x => /^(Step \d+[:,.]|[a-z]{3}|[,.:;)–])/.test(x)); if (odd != null) off.push([q.id, odd.slice(0, 60)]); });
  assert.ok(n > 5000, n); assert.deepEqual(off, []);
});
test('the answer is inside the picture it is read from', () => {
  for (const id of ['m3u13s2r03', 'm3u13s2m02', 'm3u13s2m03', 'm3u13s2m04']) assert.equal(byId(id).fig.kind, 'ctable', id);
  const off = all.filter(q => q.st < 17 && q.type === 'short' && q.fig && q.fig.kind === 'coord').filter(q => { const m = G.answerText(q).replace(/−/g, '-').match(/\((-?[\d.]+), ?(-?[\d.]+)\)/); return m && (+m[1] < q.fig.x[0] || +m[1] > q.fig.x[1] || +m[2] < q.fig.y[0] || +m[2] > q.fig.y[1]); }); assert.deepEqual(off.map(q => q.id), []);
});
test('the hint files match the content', () => {
  for (const [t, ...a] of [['maths_hints.py', '--check'], ['maths_fig_repairs.py', '--check'], ['fig_repairs_1227.py', '--check'], ['film_cover.py', '--check'], ['extra_hints.py', '--check'], ['wording_repairs.py', '--check']]) { const r = spawnSync('python3', [path.join(ROOT, 'tools', t), ...a], { encoding: 'utf8' }); assert.equal(r.status, 0, t + '\n' + r.stdout + r.stderr); }
});
test('screen faults on the list stay fixed', () => {
  const qe = fs.readFileSync(path.join(ROOT, 'web/qengine.js'), 'utf8'), app = fs.readFileSync(path.join(ROOT, 'web/app.js'), 'utf8');
  assert.match(qe, /if \(q\.src && q\.src\.url\)/);              // "Source:" with nothing after it
  assert.match(qe, /DOUBLE-CHECK-01/); assert.match(qe, /SPELL-SHOW-01/); assert.match(app, /PAGE-RETRY-01/); assert.match(app, /REVIEW-FIRST-01/); assert.match(app, /flagged question/);
  assert.doesNotMatch(app, /(TOPIC|topic) 3\.1 (IS OPEN|is open)/);   // a guest is told the topic that is open for them
});
test('every type of question has a name: a page that lists what is left to do printed "undefined" (27 Dec 2026)', () => {
  const seen = new Set(); for (const f of fs.readdirSync(path.join(ROOT, 'web/content'))) if (/^stage\d+-unit\d+\.json$/.test(f)) JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8'), (k, v) => { if (v && v.prompt && v.type) seen.add(v.type); return v; });
  assert.deepEqual([...seen].filter(k => !G.TYPE_VI[k]), []);
});
test('a table answer in one line keeps the column and the row of every entry (TABLE-PLACE-01)', () => {
  const t = (head, ...rows) => G.answerText({ type: 'table', head, rows: rows.map(r => r.map(c => Array.isArray(c) ? { ans: c[0] } : c)) }).replace(/\u00a0/g, ' ');
  assert.equal(t(['Food', 'Mass (g)'], ['carrot', [3]], ['bread', [8]]), 'Mass (g): carrot → 3;\nbread → 8');                                              // one column to fill
  assert.equal(t(['t (min)', 'V (litres)'], ['0', [20]], [[3.5], '6']), 'Row 1: V (litres) → 20;\nRow 2: t (min) → 3.5');                               // blanks on both sides
  assert.equal(t(['', 'Walk', 'Bus', 'Total'], ['Boys', '12', '6', [18]], ['Total', [31], '9', [40]]), 'Boys: Total → 18;\nTotal: Walk → 31, Total → 40'); // several blanks in a row
  assert.equal(t(['a', 'b', 'c'], ['×10', '×4', [40]], ['×10', '×10', [100]]), 'c: Row 1 → 40;\nRow 2 → 100');                                          // a name that stands twice names nothing
  assert.equal(t(['s (km)', 't (h)', 'v (km/h)'], ['60', '2', [30]], ['90', '3', [30]]), 'v (km/h): Row 1 → 30;\nRow 2 → 30');                          // a number beside other numbers is no name
  assert.equal(t(['Input', 'Output'], ['4', '9'], ['5', [11]]), 'Output: Input = 5 → 11'); assert.equal(t(['Output', '4', '9'], ['Input', [1], [3]]), 'Input: Output = 4 → 1, Output = 9 → 3');   // which number is the input is said
  assert.equal(t(['m (kg)', 'f', 'fx'], ['0 ≤ m < 4', '5', [10]], ['Total', '', [10]]), 'fx: 0 ≤ m < 4 → 10;\nTotal → 10'); assert.equal(t(['×', '5'], [[-6], '−30']), 'first column → −6');
  assert.equal(t(['1st', '2nd', '3rd'], [[11], [17], '23']), '1st → 11, 2nd → 17');                                                                     // one row needs no name
  assert.equal(G.answerText({ type: 'table', head: ['line', 'term'], rows: [['3x + ? = 7x', { ans: '/^\\+?\\s*4\\s*x$/' }], ['mass', { ans: 20, show: '20 N' }]] }).replace(/\u00a0/g, ' '), 'term: 3x + ? = 7x → 4x;\nmass → 20 N');   // never a pattern; an entry with its unit
  assert.equal(G.answerText({ type: 'grid', mode: 'tick', cols: ['Mammal', 'Can fly'], rows: [{ l: 'bat', a: ['✓', '✓'] }, { l: 'fish', a: ['✗', '✗'] }] }), 'bat: Mammal, Can fly;\nfish: none');
  assert.equal(G.answerText({ type: 'match', pairs: [{ l: '2 cm → 10 cm', r: '5' }, { l: 'a', r: 'b' }] }), '2 cm → 10 cm: 5;\na: b');
  // every table of the courses: an entry and a printed cell that change places never read the same
  const same = [], walk = q => { if (Array.isArray(q)) return q.forEach(walk); if (!q || typeof q !== 'object') return; Object.values(q).forEach(walk); if (q.type !== 'table' || !Array.isArray(q.rows)) return;
    const say = rows => G.tableText({ ...q, rows }, c => c && typeof c === 'object' ? '#' : null), now = say(q.rows);
    q.rows.forEach((r, i) => r.forEach((c, j) => c && typeof c === 'object' && r.forEach((d, k) => { if (d == null || d === '' || typeof d === 'object') return; const o = r.slice(); o[j] = d; o[k] = c; if (say(q.rows.map((x, n) => n === i ? o : x)) === now) same.push(`${q.id} row ${i + 1}`); }))); };
  let n = 0; for (const d of ['', 'eou', 'pcp']) { const D = path.join(ROOT, 'web/content', d); for (const f of fs.readdirSync(D).filter(f => f.endsWith('.json'))) { walk(JSON.parse(fs.readFileSync(path.join(D, f), 'utf8'))); n++; } }
  assert.ok(n > 300); assert.deepEqual(same, []);
});
test('a picture of a reaction holds as many atoms of each element before as after (ATOM-COUNT-01)', () => {
  const count = b => { const c = {}, add = (x, n = 1) => { c[x] = (c[x] || 0) + n; }; for (let k = 0; k < (b.n || 6); k++) { if (b.kind === 'list') [...b.spots[k]].forEach(e => add(b[e])); else if (b.kind === 'atoms') add(b.a); else if (b.kind === 'mol') add(b.a, 2); else if (b.kind === 'mixel') add(k % 2 ? b.a : b.c); else { add(b.b); add(b.a, b.kind === 'compound' ? 2 : 1); } } return c; };
  const off = []; let n = 0; const walk = (o, id) => { if (Array.isArray(o)) return o.forEach(x => walk(x, id)); if (!o || typeof o !== 'object') return; id = o.id || id; Object.values(o).forEach(x => walk(x, id)); if (o.kind !== 'sciMatter' || !o.boxes) return;
    const made = o.boxes[o.boxes.length - 1], from = o.boxes.slice(0, -1); if (!/^compound1?$/.test(made.kind) || !made.a || !made.b || !from.length || from.some(b => !/^(atoms|mol|mixel|list)$/.test(b.kind))) return;   // elements, then their compound
    const before = {}; from.map(count).forEach(c => Object.entries(c).forEach(([k, v]) => { before[k] = (before[k] || 0) + v; })); n++; try { assert.deepEqual(before, count(made)); } catch (e) { off.push(`${id}: ${from.map(b => b.t).join(' + ')} → ${made.t}`); } };
  for (const f of fs.readdirSync(path.join(ROOT, 'web/content')).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) walk(JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')), f);
  assert.ok(n > 30, n); assert.deepEqual(off, []);
  assert.ok(['u6s3a1'].every(id => byId(id).fig.boxes[1].spots.every(s => s === 'aaa')));   // ozone, O₃: three atoms joined
});
test('one sample keeps its number of particles, and those of a liquid touch but never lie on each other (PARTICLE-COUNT-01)', () => {
  const w = { GradeCore: G }, off = []; let n = 0; for (const f of ['', 2, 3, 4, 5, 6]) new Function('window', fs.readFileSync(path.join(ROOT, `web/figures${f}.js`), 'utf8'))(w);
  const nums = (s, re) => [...s.matchAll(re)].map(m => m.slice(1).map(Number)), one = /^(u6s1p16|u6s1a2|s7u06s1a2|s7u06v3Aq21|s7u06v3Bq20|s8u09s4m2|s8u09s4p16)$/;   // … and all of Science 7 lesson 6.2, changes of state
  for (const f of fs.readdirSync(path.join(ROOT, 'web/content')).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) { const walk = (o, id, sec) => { if (Array.isArray(o)) return o.forEach(x => walk(x, id, sec)); if (!o || typeof o !== 'object') return; id = o.id || id; if (/^\d+\.\d+$/.test(o.id)) sec = o.id; Object.values(o).forEach(x => walk(x, id, sec)); if (!/^(particles|sciStates)$/.test(o.kind)) return;
    const s = w.AtomicFig.get(o.kind, o).svg, dots = nums(s, /<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"/g), states = o.boxes ? o.boxes.map(b => b.state) : ['solid', 'liquid', 'gas']; n++;
    const B = nums(s, /<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"/g).map(([x, y, W, H]) => dots.filter(([a, b, r]) => a - r > x && a + r < x + W && b - r > y && b + r < y + H)), N = B.map(b => b.length);
    if (B.flat().length !== dots.length) off.push(`${id}: a particle outside its box`);
    B.forEach((b, i) => { if (/liquid|mixture/.test(states[i]) && b.some(([x, y, r], j) => { const near = Math.min(...b.filter((_, k) => k !== j).map(q => Math.hypot(q[0] - x, q[1] - y))); return near < 2 * r || near > 2 * r + 2; })) off.push(`${id}: particles of the liquid on each other, or apart`); });
    if ((one.test(id) || f === 'stage7-unit06.json' && sec === '6.2') && new Set(N).size > 1) off.push(`${id}: one sample with ${N} particles`); }; walk(JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')), f); }
  assert.ok(n > 80, n); assert.deepEqual(off, []);
});
test('every choice that a grid wants is one of its columns (GRID-KEY-01)', () => {
  const off = []; let n = 0; for (const f of fs.readdirSync(path.join(ROOT, 'web/content')).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) { const walk = o => { if (Array.isArray(o)) return o.forEach(walk); if (!o || typeof o !== 'object') return; Object.values(o).forEach(walk);
    if (o.type !== 'grid' || !o.cols || !(o.rows || []).some(r => Array.isArray(r.a)) || G.isTick(o)) return; n++; if (o.rows.some(r => !r.a.length || r.a.some(a => !o.cols.includes(a)))) off.push(o.id); }; walk(JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8'))); }
  assert.ok(n > 1000, n); assert.deepEqual(off, []);
});
test('no picture of a Unit Test prints the step that is being tested, and its lists to choose from are in alphabetical order (TEST-METHOD-01)', () => {
  const off = [], order = []; let n = 0; for (const f of fs.readdirSync(path.join(ROOT, 'web/content')).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) for (const P of Object.values(JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')).tests || {})) for (const q of Array.isArray(P) ? P : []) { n++;
    if (/digits move \d|digit moves \d|places? (left|right)\b|^Compare |^Line up |each step down|same total each time/.test([q.fig && q.fig.move && q.fig.move.text, q.fig && q.fig.note].filter(x => typeof x === 'string').join('\n'))) off.push(q.id);
    for (const l of [q.type === 'order' && q.items, q.type === 'match' && q.rights, q.type === 'label' && q.labels]) if (l && l.join() !== l.slice().sort().join()) order.push(q.id); }
  assert.ok(n > 14000, n); assert.deepEqual(off, []); assert.deepEqual(order, []);
});
test('Maths 7-9: a product under a fraction bar has brackets, 6x/(5y), or it is drawn as (6x/5)·y (DENOMINATOR-BRACKETS-01)', () => {
  const off = [], walk = (o, id, k) => { if (typeof o === 'string') { if (/[\w²³⁴⁵)]\/\d+[a-rt-z]\b/.test(o)) off.push(`${id} ${k}: ${o.slice(0, 80)}`); return; } if (!o || typeof o !== 'object') return; for (const [n, v] of Object.entries(o)) if (!/^(accept|must|kw|rubric|expr|wrong|fig|id|src|f|audio|img)$/.test(n)) walk(v, o.id || id, n); };
  let n = 0; for (const f of fs.readdirSync(path.join(ROOT, 'web/content')).filter(f => /^stage1[789]-unit\d+\.json$/.test(f))) { n++; walk(JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')), f, ''); }
  assert.ok(n > 40, n); assert.deepEqual(off, []);
});

test('no comment swallows the code behind it on the same line (COMMENT-GUARD-01)', () => {   // "… is not waiting if (!r) return;" was one long comment: the guard of the payment note never ran
  const bad = []; for (const f of fs.readdirSync(path.join(ROOT, 'web')).filter(f => f.endsWith('.js'))) fs.readFileSync(path.join(ROOT, 'web', f), 'utf8').split('\n').forEach((l, i) => {
    if (l.length < 6000 && /(?<![:'"`/\\])\/\/(?!\/).*\breturn\b[^.]*;\s*$/.test(l)) bad.push(`${f}:${i + 1}`); });
  assert.deepEqual(bad, []);
});

test('ANSWER-UNIT-01: the shown answer carries its unit, written as people write it', () => {
  const a = (answer, unit, more = {}) => G.answerText({ type: 'num', prompt: 'Work it out.', answer, unit, bare: true, ...more }).replace(/\u00a0/g, ' ');
  assert.deepEqual([[60, '$'], [-9, '$'], [2.5, '$'], [45, '°'], [40, '%'], [24, 'cm²'], [-3, '°C'], [1, 'litres'], [24, 'units²'], [8, '×'], [8, undefined]].map(([n, u]) => a(n, u)),
    ['$60', '−$9', '$2.50', '45°', '40%', '24 cm²', '−3 °C', '1 litre', '24 square units', '8', '8']);
  assert.equal(G.answerText({ type: 'steps', answer: 12, unit: 'cm' }), '12 cm');
  for (const [v, unit, n] of [['1 unit', 'units', 1], ['22 pupil', 'pupils', 22], ['5 mile', 'miles', 5], ['5 mi', 'miles', 5], ['3 tins', 'tins', 3], ['4 food chain', 'food chains', 4], ['5 kms', 'km', 5], ['24 units²', 'square units', 24]]) assert.equal(G.grade({ type: 'num', prompt: 'How many?', answer: n, unit, units: [unit] }, { v, u: '' }).frac, 1, v);
  assert.equal(G.grade({ type: 'num', prompt: 'How long?', answer: 5, unit: 'm', units: ['m'] }, { v: '5 ms', u: '' }).frac, 0.5);
  const M = all.filter(q => q.st >= 17 && q.type === 'num' && q.unit && q.unit !== '×'); assert.ok(M.length > 1300);
  assert.deepEqual(M.filter(q => !/[^\d.,\s−\/×^]/.test(G.answerText(q))).map(q => q.id), [], 'an answer with a unit shows it');
  assert.deepEqual(M.filter(q => !G.grade(q, { v: G.answerText(q), u: '' }).ok).map(q => q.id + ' ' + G.answerText(q)).slice(0, 8), [], 'and typed as it is shown it is right');
});

test('ECHO-01: the words of the question alone are no answer to it', () => {
  const q = { id: 'x1', type: 'explain', need: 2, prompt: 'Explain why the metal spoon feels colder than the wooden spoon.', rubric: [{ pt: 'metal is a good conductor', kw: ['metal|conduct'] }, { pt: 'it takes heat from the hand', kw: ['cold|heat'] }] };
  for (const brief of [false, true]) { const m = t => G.grade({ ...q, brief }, t, brief).frac;
    for (const t of [q.prompt, 'the metal spoon feels colder than the wooden spoon', 'Because the metal spoon feels colder than the wooden spoon.', 'Yes. I think the metal spoon feels colder than the wooden spoon!']) assert.equal(m(t), 0, t);
    for (const t of ['The metal spoon feels colder than the wooden spoon because metal conducts heat.', 'the metal takes the heat out of her hand', 'The metal spoon feels colder than the wooden spoon. Heat goes into it.']) assert.equal(m(t), 1, t); }
  const c = { ...q, brief: true, need: 1, prompt: 'Is it better to test each lamp three times or to test three lamps once? Explain.', rubric: [{ pt: 'each lamp three times', kw: ['each lamp three'] }] };
  assert.equal(G.grade(c, 'to test each lamp three times', true).frac, 1, 'a choice out of the question is an answer');
  assert.equal(G.grade({ ...c, prompt: 'Which lamp is the best one? Say why.', rubric: [{ pt: 'lamp', kw: ['lamp'] }] }, 'the best lamp', true).frac, 1);
  const e = { ...q, need: 1, prompt: 'Ali says −2(x − 3) = −2x − 6. Explain his mistake and write the correct expansion.', rubric: [{ pt: '−2x + 6', kw: ['2x\\s*\\+\\s*6'] }] };
  for (const brief of [false, true]) assert.equal(G.grade({ ...e, brief }, '−2(x − 3) = −2x + 6', true).hits[0], true, 'a sign makes another sum');
  assert.equal(G.grade({ ...e, brief: true, prompt: 'Mai says 6 × 8 = 48. Is she right?', rubric: [{ pt: '48', kw: ['48'] }] }, '6 × 8 = 48', true).frac, 1, 'a sum is an answer');
  const free = all.filter(x => x.type === 'explain' && !x.says && G.grade(x, x.prompt).frac > 0); assert.ok(free.length < 5, free.map(x => x.id).join(' '));
});

test('ECHO-02: an answer made only of the words of the question earns nothing; a right answer that begins with the words of the question keeps its marks', () => {
  const q = (prompt, rubric, more = {}) => ({ id: 'x2', type: 'explain', need: rubric.length, brief: true, prompt, model: '', rubric: rubric.map(([pt, kw]) => ({ pt, kw: [kw] })), ...more });
  const m = (x, t) => G.grade(x, t, true).frac, none = (x, ...T) => T.forEach(t => assert.equal(m(x, t), 0, t)), full = (x, ...T) => T.forEach(t => assert.equal(m(x, t), 1, t));
  const cups = q('Two cups of tea stand on a table. One cup has a lid. Explain why the tea in the cup with the lid cools more slowly than the tea in the open cup.', [['the lid', 'lid'], ['less heat leaves', 'slow|heat|warm']]);
  none(cups, cups.prompt.toLowerCase(), cups.prompt + ' ' + cups.prompt, 'Because the tea in the cup with a lid cools more slowly than the tea in an open cup.', 'I think it is because the cup with the lid is cooling more slowly than the open cup of tea.',
    'the tea in the open cup, the tea in the cup with the lid cools more slowly', 'The teas in the cups with the lids cooled more slowly than the tea in the open cups because the tea in the cup with the lid cools more slowly.', 'One cup has a lid so the tea in the cup with the lid really cools more slowly than the tea in the open cup.', cups.prompt.split(' ').reverse().join(' '));
  full(cups, 'The tea in the cup with the lid cools more slowly than the tea in the open cup because the lid keeps the heat in.', 'The lid stops warm air from leaving.', 'Two cups of tea stand on a table. One cup has a lid. The lid traps the heat.');
  const sum = q('Explain why 612 > 587.', [['hundreds', '6']]); none(sum, '612 > 587', 'Because 612 > 587.', '612 > 587 because 612 > 587'); full(sum, '6 hundreds is more than 5 hundreds', '612 > 587 because 600 > 500');
  const slip = q('Omar writes 3x + 4 = 21 for "add 4, then multiply by 3". Explain his mistake and write the correct equation.', [['brackets', '3']]); none(slip, '3x + 4 = 21', 'Omar writes 3x + 4 = 21'); full(slip, '3(x + 4) = 21', 'Omar writes 3x + 4 = 21 but it is 3(x + 4) = 21');
  const less = q('Pia says 0.7 is less than 5/9, because 7 is less than 9. Explain why she is wrong.', [['5/9 is less', '5/9']], { model: '5/9 = 0.555…, so 5/9 is less than 0.7.' }); none(less, 'Pia says 0.7 is less than 5/9'); full(less, 'so 5/9 is less than 0.7');
  const which = q('A bag of sand and a bag of feathers have the same mass. Which bag is bigger: the bag of sand or the bag of feathers? Is the big bag heavier? Explain.', [['feathers', 'feathers']]); none(which, 'the bag of sand or the bag of feathers'); full(which, 'the bag of feathers', 'The bag of feathers is bigger.', which.prompt + ' The bag of feathers is bigger, not heavier.');
  const right = q('Tom says a triangle can have two right angles. Is he right? Explain.', [['no', '\\bno|not|wrong']]); none(right, 'Tom says a triangle can have two right angles. Is he right?'); full(right, 'He is not right.', 'Is he right? No.');
  const deed = q('Lea says all metals are magnetic. Is she right?', [['verdict', 'right']]); none(deed, 'is she right'); full(deed, 'she is right', 'Is she right? She is right.');
  const lists = q('Which of these dissolve in water: salt, sand, sugar, chalk?', [['salt', 'salt'], ['sugar', 'sugar']]); full(lists, 'salt and sugar', 'Salt and sugar dissolve in water.');
  const all1 = all.filter(x => x.type === 'explain' && !x.says), again = x => [x.prompt + ' ' + x.prompt, `I think it is because ${x.prompt.toLowerCase()} So it is.`, `Well, ${x.prompt.toLowerCase()} and that is the reason.`]; assert.ok(all1.length > 1500, all1.length);
  assert.ok(all1.filter(x => again(x).some(t => G.grade(x, t).frac > 0)).length < 5); assert.deepEqual(all1.filter(x => [x.model, `${x.prompt} ${x.model}`, `${x.model} ${x.prompt}`].some(t => G.grade(x, t).echo)).map(x => x.id), []);
});

test('ECHO-03: a decision without a reason is one point at most; a shortened copy, the text above or a word that says nothing adds none', () => {
  const q = (prompt, rubric, more = {}) => ({ id: 'x3', type: 'explain', need: rubric.length, brief: true, prompt, model: '', rubric: rubric.map(([pt, kw]) => ({ pt, kw: [kw] })), ...more });
  const is = (x, want, ...T) => T.forEach(t => assert.equal(G.grade(x, t, true).frac, want, t));
  const ten = q('Is every multiple of 10 also a multiple of 5? Explain.', [['yes', '\\byes\\b'], ['10 = 2 × 5', '5']]);
  is(ten, 0, 'every multiple of 10 also a multiple of 5', 'I think is every multiple of 10 also a multiple of 5.', 'No, every multiple of 10 is a multiple of 5.');
  is(ten, 0.5, 'Yes', 'Yes, every multiple of 10 is also a multiple of 5.', 'Every multiple of 10 is a multiple of 5.', 'Is every multiple of 10 also a multiple of 5? Yes.'); is(ten, 1, 'Yes, 10 = 2 × 5.', 'Every multiple of 10 is a multiple of 5, yes, because 10 is 5 + 5.');
  const less = q('Is 8 × ¾ more or less than 8? Explain.', [['less', 'less'], ['¾ is a part of 1', '¾|part']]);
  is(less, 0, '8 × ¾ is more or less than 8', '8 × ¾ more or less than 8, that is why'); is(less, 0.5, '8 × ¾ is less than 8', 'Is 8 × ¾ more or less than 8? Less.'); is(less, 1, 'Less than 8, because ¾ is only part of 1.');
  const jar = q('A sealed jar of damp soil stands in the sun. After an hour drops of water appear on the inside of the lid. Explain where the drops come from.', [['evaporates', 'evaporat|damp|sun'], ['condenses', 'condens|drops']]);
  is(jar, 0, 'sealed jar damp soil stands sun, after hour drops water appear inside lid', 'drops of water appear on the inside of the lid because drops of water appear on the inside of the lid', jar.prompt + ' banana', jar.prompt + ' It is good and true.', jar.prompt + ' I do not know the answer sorry.', 'The reason is that ' + jar.prompt);
  is(jar, 1, 'The damp soil gives off water, which turns back into drops.', jar.prompt + ' Water evaporates from the soil and condenses on the lid.', 'It evaporates and condenses.');
  const kite = q('Which kite flies higher? Explain with the table.', [['kite B', '\\bB\\b'], ['longer string', 'long|40']], { lead: 'Two children fly kites on the same beach.\n| Kite | String (m) |\n| A | 25 |\n| B | 40 |' });
  is(kite, 0, kite.lead, kite.lead + '\n' + kite.prompt, kite.prompt + ' ' + kite.lead.replace(/\n/g, ' ')); is(kite, 1, 'Kite B, because its string is 40 m.', 'B has the longer string.');
  const test = q('Lin tests a cleaner with litmus. Explain what her test shows and what it cannot show.', [['an alkali', 'alkali'], ['not how strong', 'strong|cannot']]); is(test, 0.5, 'It cannot show how strong it is.', 'The cleaner is an alkali.');
  const x2 = q('Pia says, "3x + 2x = 5x²." Is Pia right? Explain.', [['5x', '5x(?!²)'], ['like terms', 'like terms|add']]); is(x2, 0.5, '3x + 2x = 5x'); is(x2, 0, '3x + 2x = 5x²');
  const all1 = all.filter(x => x.type === 'explain' && !x.says), some = f => all1.filter(x => G.grade(x, f(x)).frac > 0).length; assert.deepEqual(['', ' banana', ' I do not know the answer sorry.'].map(w => some(x => x.prompt + w)).filter(n => n > 4), []);
});

test('ECHO-04: a slip in the numbers or a word left out makes no answer of the question; ECHO-05: a decision has its verb behind its subject', () => {
  const q = (prompt, rubric, more = {}) => ({ id: 'x4', type: 'explain', need: rubric.length, brief: true, prompt, model: '', rubric: rubric.map(([pt, kw]) => ({ pt, kw: [kw] })), ...more });
  const is = (x, want, ...T) => T.forEach(t => assert.equal(G.grade(x, t, true).frac, want, t));
  const rope = q('Explain why a rope of 3.5 m is longer than a rope of 0.9 m.', [['more whole metres', '3|longer'], ['0.9 is less than 1', '0?9|less']]);
  is(rope, 0, rope.prompt, rope.prompt.replace(/\./g, ''), 'a rope of 35 m is longer than a rope of 09 m', rope.prompt.replace('3.5', '3.6'), 'Explain why a rope of 3.5 m is longer than a rope of 0.9.', 'Explain why a rope of 3.5 is longer than of 0.9 m.');
  is(rope, 1, '3.5 has three whole metres, 0.9 has none.', rope.prompt + ' 0.9 is less than 1 and 3 is more than 1.', '3 m is more than 1 m, 0.9 m is less.');
  const both = q('Mia says 2.4 × 10 is 24. Is she right? Explain why 24 is ten times 2.4.', [['yes', '\\byes\\b'], ['each digit moves', '24|digit']]); is(both, 0, 'Mia says 24 × 10 is 24. Is she right? Explain why 24 is ten times 24.'); is(both, 1, 'Yes, each digit moves one place.');
  const sum = q('Write the correct sum: 4 + 5 = 8.', [['4 + 5 = 9', '= ?9']]); is(sum, 1, 'Write the correct sum: 4 + 5 = 9.');   // the task asks for just that
  const shape = q('Is a square a rectangle? Explain your answer.', [['yes', '\\byes\\b|square is a rect'], ['four right angles', 'right angle|answer']]);
  is(shape, 0, shape.prompt, 'a square a rectangle? Explain your answer. Is', 'a a answer. square Explain Is rectangle? your', 'Is a rectangle? Explain your answer.');
  is(shape, 0.5, 'A square is a rectangle.', 'Yes, a square is a rectangle.', 'A square is a rectangle. Explain your answer.', 'Is a square a rectangle? Yes.'); is(shape, 1, 'A square is a rectangle because it has four right angles.', 'Yes. It has four right angles.');
  const fall = q('Do two stones of different mass fall at the same speed? Explain.', [['yes', '\\byes\\b|fall at the same'], ['gravity', 'gravity|pull']]); is(fall, 0, 'two stones of different mass fall at the same speed? Explain. Do'); is(fall, 0.5, 'Two stones of different mass fall at the same speed.', 'Two stones of different mass do fall at the same speed.');
  const all1 = all.filter(x => x.type === 'explain' && !x.says && /\d\.\d/.test(x.prompt)); assert.ok(all1.length > 120); assert.deepEqual(all1.filter(x => G.grade(x, x.prompt.replace(/(\d)\.(?=\d)/g, '$1')).frac > 0).map(x => x.id), []);
});
