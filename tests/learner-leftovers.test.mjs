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

test('a list number, the marks, a date or a sign round a question are part of the page, not of an answer (FRAME-01)', () => {
  const q = (prompt, rubric, more = {}) => ({ id: 'x5', type: 'explain', need: rubric.length, brief: true, prompt, model: '', rubric: rubric.map(([pt, kw]) => ({ pt, kw: [kw] })), ...more });
  const is = (x, want, ...T) => T.forEach(t => assert.equal(G.grade(x, t, true).frac, want, t)), round = p => ['1. ' + p, '3b) ' + p, 'Question 7: ' + p, '• ' + p, '- ' + p, '→ ' + p, '12/3/2026 ' + p, p + ' (2 marks)', p + ' [2]', p + ' 14', p.replace(/(\w) (\w)/, '$1-$2')];
  const pan = q('A pan has a wooden handle. Explain why the handle stays cool when the pan is hot.', [['wood', 'wood'], ['poor conductor', 'insulat|conduct|cool']], { model: 'Wood is an insulator, so little heat reaches the hand.' });
  const rope = q('Explain why 5.2 m is longer than 4.9 m.', [['more whole metres', '5|longer'], ['4 wholes', '4']], { model: '5 whole metres is more than 4 whole metres.' });
  for (const x of [pan, rope]) { is(x, 0, ...round(x.prompt)); is(x, 1, ...round(x.model), `1. ${x.prompt} ${x.model}`); }
  const july = q('The graph shows the visitors of a park. About how many visitors came in July? Explain.', [['45 to 55', '\\b(?:4[5-9]|5[0-5])\\b'], ['July is the highest bar', 'highest|most']], { model: 'About 50, because the bar of July is the highest one.' });
  is(july, 0.5, 'About 47 visitors came in July.', 'About how many visitors came in July? 47'); is(july, 0, 'About how many visitors came in July? 12', '2) About how many visitors came in July?');
  const odd = q('Is every odd number a prime number? Explain.', [['no', '\\bno\\b'], ['an example', '\\b(?:9|15|21|25)\\b']], { model: 'No, 9 is odd but 3 × 3 = 9.' }); is(odd, 1, 'No, 15 is an odd number and not a prime number.', '4. No, 21 is an odd number, not a prime.'); is(odd, 0.5, 'No.', '4. No.', '21. Is every odd number a prime number? Explain.');
  const bus = q('Bus 10 is late. Name another bus that stops at the harbour and say why.', [['a bus', '10|34|52'], ['the timetable', 'timetable']], { model: 'Bus 34, it is on the timetable of the harbour.' }); is(bus, 0.5, '34. Name another bus that stops at the harbour and say why.', '34. ' + bus.prompt); is(bus, 0, '7. ' + bus.prompt);   // 34 is the learner's bus, 7 the number of the question
  const seat = q('Explain why 734 is bigger than 688.', [['hundreds', '7']], { model: '7 hundreds is more than 6 hundreds.' }); is(seat, 0, ...round(seat.prompt), seat.prompt + ' I am 10 years old.', seat.prompt + ' It is 5.'); is(seat, 1, '734 is bigger than 688 because 700 is bigger than 600.', '700 is bigger than 600', '734 - 688 = 46 so 734 is bigger', '734 is 46 bigger than 688.');   // numbers of the learner's own
});

test('a text is marked without the task that stands above it, and the task alone is no text (TASK-TEXT-01)', () => {
  for (const id of ['x6', 'esl6-z-p1-q1']) { const q = (prompt, rubric, model, more = {}) => ({ id, type: 'para', need: rubric.length, sentences: [1], minWords: 5, prompt, model, rubric: rubric.map(([pt, kw]) => ({ pt, kw: [kw] })), ...more }), m = (x, t) => G.grade(x, t).frac, is = (x, want, ...T) => T.forEach(t => assert.equal(m(x, t), want, t));
  const lake = q('Your class had a trip to a lake. Write to your aunt about it. Say who went with you and what you saw there.', [['who went', '\\bwith\\b'], ['what you saw', '\\bsaw\\b']], 'Dear Aunt Lin, on Friday I was at the lake with Omar. We saw a heron and two boats.', { topic: ['lake|trip'] });
  is(lake, 0, lake.prompt, lake.prompt.toLowerCase().replace(/\./g, ''), lake.prompt + ' ' + lake.prompt, lake.prompt + ' My cat is black and it sleeps all day.', 'Write to your aunt about it. Say who went with you and what you saw there. I like pizza a lot.'); is(lake, 1, lake.model, lake.prompt + '\n' + lake.model, lake.model + '\n' + lake.prompt, 'I went to the lake with my class. We saw three ducks.');
  assert.match(G.grade(lake, lake.prompt).fb.join(), /own/); assert.match(G.grade(lake, '').fb.join(), /box/);
  const start = q('Write the start of a story. Begin with this sentence: The door was open. Then say what the girl heard.', [['the first sentence', 'door was open'], ['what she heard', 'heard']], 'The door was open. Mia heard a small bell.'); is(start, 1, start.model, 'The door was open. She heard a dog.'); is(start, 0, start.prompt);   // a sentence that the task gives to the text
  const shout = q('A comic shows a duck at the pond. It calls: Come here! What does it do? Write this as ONE sentence for a story and say who called.', [['the words', '^.Come here'], ['who', 'called the duck']], '"Come here!" called the duck.'); is(shout, 1, shout.model, shout.prompt + ' ' + shout.model, shout.prompt + '\n' + shout.model); is(shout, 0, shout.prompt + ' ' + shout.prompt);   // each line of the task goes once, one of small words, too
  const order = q('Put the words in order and write the sentence: the boat / slowly / left / the harbour', [['order', 'boat left the harbour slowly|boat slowly left the harbour']], 'The boat slowly left the harbour.'); is(order, 1, order.model, 'The boat left the harbour slowly.');   // made of the words of the task, because that is the task
  const mail = q('Write an email to your friend Sam. Begin with: Dear Sam. Say when you come and what you bring.', [['the greeting', '^\\W*dear sam'], ['when', 'monday|\\b\\d'], ['what', 'bring a|cake']], 'Dear Sam, I come on Monday at 4. I bring a cake.'); is(mail, 1, mail.model, mail.prompt + '\n' + mail.model, mail.model + '\n' + mail.prompt, 'Dear Sam. I come at 5 and I bring a cake.'); is(mail, 0, mail.prompt, '1. ' + mail.prompt);
  const pal = q('Write about somebody you like.', [['a sentence with who', '\\bwho\\b']], 'Lan is a friend who always helps.'); is(pal, 1, pal.model, 'The woman who looks after the cows.', 'The man who lives here is kind.');
  const kite = q('The class makes a book. Write a page for it with this title: How to fly a kite. Say what you need.', [['the title', 'how to fly a kite'], ['what you need', 'string|wind']], 'How to fly a kite\nTake a long string and wait for the wind.'); is(kite, 1, kite.model, kite.prompt + '\n' + kite.model, kite.model + '\n' + kite.prompt); is(kite, 0, kite.prompt); }
});

test('the question is the one that the page shows: with its table and its lead, without the label of its level (SHOWN-TEXT-01)', () => {
  const q = (prompt, rubric, more = {}) => ({ id: 'x7', type: 'explain', need: rubric.length, brief: true, prompt, model: '', rubric: rubric.map(([pt, kw]) => ({ pt, kw: [kw] })), ...more }), is = (x, want, ...T) => T.forEach(t => assert.equal(G.grade(x, t, true).frac, want, t));
  const tent = q('Two tents stood in the rain for a night. Use the table. Which tent is better for a rainy week? Explain.', [['tent K', '\\bK\\b'], ['least water', '\\b2\\b|least|dry']], { model: 'Tent K, because only 2 mL of water came in.', data: { head: ['Tent', 'Water inside (mL)', 'Mass (kg)'], rows: [['H', '45', '3'], ['K', '2', '5']] } }), T = [tent.data.head, ...tent.data.rows], all = (a, b) => T.map(r => r.join(a)).join(b);
  is(tent, 0, all(' ', '\n'), all(' ', ' '), all(' | ', '\n'), all(', ', '. '), tent.prompt + ' ' + all(' ', ' '), tent.data.rows.map(r => r.map((c, i) => `${tent.data.head[i]} is ${c}`).join(', ')).join('. ')); is(tent, 1, tent.model, 'Tent K, 2 mL', 'K has 2 mL and H has 45 mL', 'Tent K because 2 mL is less than 45 mL.', all(' ', '\n') + '\nTent K is better, it stays dry.', 'Tent K is better: K has 2 mL of water inside and a mass of 5 kg, H has 45 mL of water inside and a mass of 3 kg.');
  const lead = { ...tent, ctx: 'Lena put a dish under each tent and measured the water in the morning, before the sun came out.' }; is(lead, 0, all(' ', ' '), all(' ', '\n'), lead.ctx + '\n' + all(' ', '\n')); is({ ...lead, rubric: [{ pt: 'a dish', kw: ['dish'] }], need: 1 }, 0, lead.ctx);   // the lead and the table are two texts
  const cup = q('* Advanced. A cup of tea is left in a cold room. Is the tea a solid or a liquid after an hour? Explain why.', [['the tea', 'tea'], ['the room', 'room']], { model: 'A liquid, because the room is not cold enough to freeze the tea.' }), seen = cup.prompt.slice(12); is(cup, 0, seen, seen.split(' ').reverse().join(' '), ...[1, 2, 3, 4, 5, 6, 7, 8].map(i => G.shuffle(seen.split(' '), 's' + i).join(' '))); is(cup, 1, cup.model);
  const herb = q('Say what the picture of the herb garden shows about light.', [['more light', 'sun|window'], ['taller plants', 'taller|plants']], { ctx: 'Herb plants grew in pots at a sunny window and in a dark hall.', model: 'The plants at the window got more light and grew taller.' }); is(herb, 0, herb.ctx, herb.ctx.toLowerCase()); is(herb, 1, herb.model, 'The plants at the window are taller because they get light.');
});

test('a sentence that only talks ("everyone knows that", "please help me") says nothing about the question, "you can see through it" does (TALK-01)', () => {
  const q = (prompt, rubric, more = {}) => ({ id: 'x8', type: 'explain', need: rubric.length, brief: true, prompt, model: '', rubric: rubric.map(([pt, kw]) => ({ pt, kw: [kw] })), ...more }), is = (x, want, ...T) => T.forEach(t => assert.equal(G.grade(x, t, true).frac, want, t));
  const talk = ['Everyone knows it.', 'I can see it in the picture.', 'That is easy to see.', 'Please help me.', 'We learned it in class.', 'My teacher told me.', 'It is always like that.', 'I know that.', 'It is just the way it is.', 'I am sure about it.', 'I have no idea.', 'I hope this is correct.', 'Thank you!'];
  const box = q('Is every box in the picture a cuboid? Explain why you can always stack them.', [['no', '\\bno\\b|not every'], ['flat faces', 'flat|stack|about|see']], { model: 'No, not every box is a cuboid, but you always see flat faces, about six of them. It helps to know the way they are put.' });
  is(box, 0, ...talk, ...talk.map(t => box.prompt + ' ' + t), ...talk.map(t => t + ' ' + box.prompt)); is(box, 1, box.model, 'No, but they have flat faces.', 'No, I can see it in the picture, they have flat faces.', 'No. Everyone knows that flat faces stack well.');
  const pane = q('Why does the baker put the cakes behind glass and not behind wood?', [['light goes through', 'through|transparent|see']], { model: 'Glass is transparent: light goes through it.' }); is(pane, 1, 'You can see through it.', 'you can see through glass', pane.prompt + ' You can see through it.'); is(pane, 1, 'Hold a flower behind it: you can see it.');
  const claim = q('"Our lake is the most beautiful one in the world." Is this a fact or an opinion? Say why.', [['opinion', 'opinion'], ['no proof', 'think|measure|proof']], { model: 'An opinion: nobody can measure it.' }); is(claim, 0.5, 'It is an opinion.', 'This is an opinion.'); is(claim, 1, 'It is an opinion because you cannot measure it.');
});

test('the same question in other signs, number words or short forms is the same question (SAME-WORDS-01)', () => {
  const q = (prompt, rubric, more = {}) => ({ id: 'x9', type: 'explain', need: rubric.length, brief: true, prompt, model: '', rubric: rubric.map(([pt, kw]) => ({ pt, kw: [kw] })), ...more }), is = (x, want, ...T) => T.forEach(t => assert.equal(G.grade(x, t, true).frac, want, t));
  const rope = q('Three ropes of 4 m are tied together. Explain why the long rope does not reach a roof that is 15 m high.', [['12 m', '\\b12\\b|rope'], ['15 is more', '15|high|reach']], { model: '3 × 4 m = 12 m, and 12 m is less than 15 m.' });
  is(rope, 0, '3 ropes of 4 m are tied together. Explain why the long rope does not reach a roof that is 15 m high.', 'Three ropes of four m are tied together. Explain why the long rope does not reach a roof that is fifteen m high.', "Explain why the long rope doesn't reach a roof that is 15 m high.", 'the long rope doesnt reach a roof that is 15 m high', 'Three ropes of … m are tied together. Explain why the long rope does not reach a roof that is … m high.', 'Three ropes of some m are tied together. Explain why the long rope does not reach a roof that is some m high.', 'Three ropes of 4 m are tied together. Explan why the long rope does not reach a roof that is 15 m high.', 'Explain why the long rope does not rech a roof that is 15 m high.');
  is(rope, 1, rope.model, 'Three times four is twelve, so the rope is too short for 15 m.', "It doesn't reach the roof because 12 is less than 15."); is(rope, 0.5, 'The ropes are 12 m long.');
  const more = q('Explain why 734 > 688.', [['hundreds', '7'], ['more', '8|more|greater']], { model: '7 hundreds is more than 6 hundreds.' }); is(more, 0, '734 is greater than 688', 'Explain why 734 is more than 688.', '734 is bigger than 688 because 734 > 688', 'Explain why 7 3 4 > 6 8 8.'); is(more, 1, '7 hundreds is more than 6 hundreds', '734 is bigger than 688 because 700 is bigger than 600');
  const quarters = q('Explain why 4 × 25 = 100.', [['four quarters', '4|four'], ['a whole', '100|hundred']], { model: '4 quarters of 100 make a whole 100.' }); is(quarters, 0, '4 times 25 equals 100', 'Because 4 multiplied by 25 is equal to 100.', 'Explain why four times 25 = 100.'); is(quarters, 0.5, '25 + 25 + 25 + 25 = 100'); is(quarters, 1, quarters.model, '2 times 25 is 50 and 2 times 50 is 100, so 4 × 25 = 100');
  const cork = q('Explain why a cork floats on water.', [['less dense', 'cork|dens|light'], ['water pushes up', 'float|push']], { model: 'Cork is less dense than water, so the water pushes it up.' }); is(cork, 0, 'Explain why a crok floats on water.', 'Explan why a cork flots on watter.', 'why a corck floats'); is(rope, 0, '- ' + rope.prompt, rope.prompt + ' I am very good at this.'); is(cork, 1, cork.model, 'The crok is lighter then watter so it is pushed up.', 'cork is not dens and the watr pushes');   // a slip of the pen in a word of the question
  const cold = q('Does a thick coat make you colder than a thin coat? Explain.', [['no', '\\bno\\b|not|n.t'], ['traps air', 'air|thick']], { model: 'No, the thick coat traps more air.' }); is(cold, 0.5, "A thick coat doesn't make you colder than a thin coat.", 'A thick coat does not make you colder than a thin coat.', 'No.'); is(cold, 1, "It doesn't, because it traps air.");
});

test('a long text is marked in a moment, and nothing is marked twice (LONG-TEXT-01)', () => {
  const song = { id: 'x10', type: 'para', need: 1, sentences: [1], minWords: 5, prompt: 'Write a song about a river. Say what the river does.', model: 'The river runs.\nThe river sings.\nThe river sleeps.\nThe river wakes.', rubric: [{ pt: 'four lines', kw: ['(?:[^\\n]*\\w[^\\n]*\\n\\s*){3}[^\\n]*\\w'] }] };
  const verse = Array.from({ length: 45 }, (_, i) => `The river runs past our town and it sings all day and all night long ${i}`).join('\n'), t0 = Date.now(); assert.equal(G.grade(song, verse).frac, 1); assert.ok(Date.now() - t0 < 1000, `${Date.now() - t0} ms`); assert.equal(G.grade(song, song.prompt).frac, 0);
});

test('a typed answer is what stands beside the words of the question; a sentence that the question wants back is an answer (BESIDE-01)', () => {
  const q = (prompt, accept, more = {}) => ({ id: 'x11', type: 'short', prompt, accept, hint: '', ...more }), ok = (x, want, ...T) => T.forEach(t => assert.equal(G.grade(x, t, true).ok, want, t));
  for (const o of [{}, { id: 'esl4-z-p1-q2', qn: 2 }, { id: 'sci4-z-p1-q2', qn: 2 }]) {
    const flag = q('What is the last colour of the flag, red or blue?', ['/\\bblue\\b/i'], { model: 'blue', ctx: 'The flag has three stripes. The first one is red and the last one is blue.', ...o });
    ok(flag, true, 'blue', 'Blue.', 'It is blue.', flag.prompt + ' blue', flag.prompt + '\nIt is blue.', 'blue. ' + flag.prompt, flag.ctx + '\n' + flag.prompt + ' blue'); ok(flag, false, flag.prompt, flag.prompt.toLowerCase(), flag.ctx + '\n' + flag.prompt, flag.prompt + ' red');
    const place = q('Write the place: at the pool or at the park', ['at the park', '/\\bpark\\b/i'], { model: 'at the park', ...o }); ok(place, true, 'at the park', place.prompt + ' at the park', place.prompt + '\n“At the park”'); ok(place, false, place.prompt);
    ok(q('Which sentence is right? They sings well. They sing well.', ['They sing well', '/they sing well/i'], o), true, 'They sing well.', 'they sing well'); ok(q('Write this with capital letters: can we go to rome in july', ['Can we go to Rome in July?', '/^can we go to rome in july\\W*$/i'], o), true, 'Can we go to Rome in July?'); }
});

const each = (q, want, ...T) => T.forEach(t => assert.equal(G.grade(q, t).frac, want, JSON.stringify(t)));
test('an equation is as long as its numbers and signs, with or without spaces (SUM-LENGTH-01)', () => {
  const q = { id: 'x12', type: 'explain', prompt: 'Is 4 × 25 as much as 2 × 50? Show it.', need: 2, model: '4 × 25 = 100 and 2 × 50 = 100, so they are the same.', rubric: [{ pt: 'works out 4 × 25', kw: ['4\\s*[×x]\\s*25\\s*=\\s*100'] }, { pt: 'works out 2 × 50', kw: ['2\\s*[×x]\\s*50\\s*=\\s*100'] }] };
  each(q, 1, '4 × 25 = 100, 2 × 50 = 100', '4×25=100, 2×50=100', '4x25=100,2x50=100'); each(q, 0, '100', '100 and 100', 'yes, 100');
});
test('a sign and its word say the same (SIGN-WORDS-01)', () => {
  const q = { id: 'x13', type: 'explain', prompt: 'Is 4 × 25 as much as 2 × 50? Show it.', need: 2, model: '4 × 25 = 100 and 2 × 50 = 100, so they are the same.', rubric: [{ pt: 'works out 4 × 25', kw: ['4\\s*[×x]\\s*25\\s*=\\s*100'] }, { pt: 'works out 2 × 50', kw: ['2\\s*[×x]\\s*50\\s*=\\s*100'] }] };
  each(q, 1, '4 times 25 equals 100 and 2 times 50 equals 100', '4 * 25 = 100 and 2 * 50 = 100', '4 multiplied by 25 = 100, 2 times 50 equals 100'); each(q, 0.5, '4 times 25 equals 100 and 2 times 50 equals 90'); each(q, 0, '4 plus 25 equals 100 and 2 plus 50 equals 100');
  const w = { id: 'x14', type: 'explain', prompt: 'Two jugs hold 3/4 litre and 1/2 litre. Which one holds more? Say why.', need: 1, model: 'The first one, because 3/4 is greater than 1/2.', rubric: [{ pt: 'compares the two fractions', kw: ['3/4 is (?:greater|more|bigger) than 1/2'] }] }; each(w, 1, 'It is the first jug because 3/4 is greater than 1/2', 'It is the first jug because 3 / 4 is greater than 1 / 2'); each(w, 0, 'It is the first jug because 3 / 4 is less than 1 / 2');
});
test('an expression is read without the words and the full stop round it (EXPR-WORDS-01)', () => {
  const q = { id: 'x15', type: 'expr', prompt: 'A box holds n pens. How many pens are in 4 boxes and 3 more?', expr: '4n+3', vars: 'n', must: ['^(?:4n\\+3|3\\+4n)$'], hint: '' }; each(q, 1, '4n + 3', '4n + 3.', '= 4n + 3', 'It is 4n + 3', 'The answer is 4n + 3.', '4 × n + 3', '4*n+3', 'y = 4n + 3', 'T(n) = 4n + 3'); each(q, 0, '4n − 3', 'n = 4n − 3', 'n = 4n + 3', '7n', '4 = n + 3');
  const f = { id: 'x16', type: 'expr', prompt: 'Factorise 5y + 10.', expr: '5(y+2)', vars: 'y', form: 'factorised', hint: '' }; each(f, 1, '5(y + 2)', '5 × (y + 2)', '5(y + 2).', 'x = 5(y + 2)'); each(f, 0, '5y + 10', 'y = 5(y + 2)');
  const g = { id: 'x33', type: 'expr', prompt: 'A machine doubles p and takes away 5. Write r in terms of p.', expr: '2p-5', vars: 'p', hint: '' }; each(g, 1, '2p − 5', 'r = 2p − 5', 'The answer is r = 2p − 5'); each(g, 0, 'p = 2p − 5', 's = 2p − 5', 'r = 2p + 5');   // the subject the question names, and no other (EXPR-SUBJECT-02)
  const h = { id: 'x34', type: 'expr', prompt: 'k = a². Write a⁶ in terms of k.', expr: 'k^3', vars: 'k', hint: '' }; each(h, 1, 'k³', 'k^3', 'a⁶ = k³', 'a^6 = k^3', 'a^(6) = k^3'); each(h, 0, 'a = k³', 'k = k³', 'a² = k³', 'a⁶ = k²');
  const w = { id: 'x28', type: 'expr', prompt: 'Make w the subject of h = 6w + 9.', expr: '(h-9)/6', vars: 'h', lhs: 'w', hint: '' }; each(w, 1, '(h − 9)/6', 'w = (h − 9)/6', 'w = (h − 9) ÷ 6'); each(w, 0, 'h = (h − 9)/6', 'y = (h − 9)/6');
  const o = { id: 'x29', type: 'expr', prompt: 'Write as one fraction: 2k/7 + 3k/7', expr: '5k/7', vars: 'k', must: ['^5k/7$'], mustNot: ['÷', '/.*/'], hint: '' }; each(o, 1, '5k/7', '5k ÷ 7'); each(o, 0, 'k = 5k/7', '2k/7 + 3k/7', '2k ÷ 7 + 3k ÷ 7', '5k ÷ 14', '10k ÷ 14');
});
test('the reason behind a short answer takes nothing from it (SHORT-WHY-01)', () => {
  const q = { id: 'x17', type: 'short', prompt: 'A tall lamp and a short lamp stand in a hall. Which one makes the longer shadow?', accept: ['the short lamp', 'short'], hint: '' };
  each(q, 1, 'short', 'The short lamp because its light comes in lower.', 'short, because the light is low', 'It is the short lamp, since the light falls flat.'); each(q, 0, 'The tall lamp because it is not short.', 'tall because the short one is low');
});
test('a list of numbers may end with "and" (LIST-AND-01)', () => {
  const q = { id: 'x18', type: 'short', prompt: 'Write the first three multiples of 7.', accept: ['7, 14, 21'], hint: '' }; each(q, 1, '7, 14, 21', '7, 14 and 21', '7 and 14 and 21', '7, 14, and 21'); each(q, 0, '7 and 21', '7, 14 and 28', '7 and 14, 21, 28');
});
test('each word of a phrase may have its slip, and the American spelling is a spelling (WORD-SLIP-01)', () => {
  const q = (accept, more = {}) => ({ id: 'x19', type: 'short', prompt: 'What does the sign on the roof show?', accept, hint: '', ...more });
  each(q(['renewable energy source']), 1, 'renewable energy source', 'renewble enrgy sorce'); each(q(['renewable energy source']), 0, 'renewed energy force', 'renewable energy');
  each(q(['grey']), 1, 'grey', 'gray'); each(q(['a sulphur crystal']), 1, 'a sulfur crystal'); each(q(['the centre of the wheel']), 1, 'the center of the wheel'); each(q(['labelled colours']), 1, 'labeled colors');
  const e = { id: 'e4u99s1p01', type: 'short', strict: true, prompt: 'What are the paints in the box?', accept: ['two colours'], hint: '' }; each(e, 1, 'two colours', 'two colors'); each({ ...e, prompt: 'Write the last two words in British spelling: the box has two colors.' }, 0, 'two colors');
});
test('the money of the question may be written in front, behind or as a word (MONEY-01)', () => {
  const n = (unit, prompt, answer = 45) => ({ id: 'x20', type: 'num', prompt, answer, unit, units: unit ? [unit] : undefined, hint: '' }), full = (q, want, ...T) => T.forEach(v => assert.equal(G.grade(q, { v, u: q.unit || '' }).frac, want, v));
  full(n('$', 'A kite costs $15. How much do 3 kites cost?'), 1, '45', '$45', '45 $', '45 dollars', 'USD 45', '45 USD', '45 dollar'); full(n('', 'A kite costs £15. How much do 3 kites cost in pounds?'), 1, '45', '£45', '45 pounds', '45 £', 'GBP 45'); each({ id: 'x24', type: 'short', prompt: 'A cap costs £4. What do 2 caps cost?', accept: ['£8', '8', '/^£?8$/'], hint: '' }, 0, '8 dollars', '8 USD');
  const s = { id: 'x21', type: 'short', prompt: 'A card costs $1.25. What do 3 cards cost?', accept: ['$3.75', '3.75'], hint: '' }; each(s, 1, '$3.75', '3.75 $', '3.75 dollars', 'USD 3.75', '3.75 USD'); each(s, 0, '3.75 kg', '3.57 dollars');
});
test('words behind a number are no unit, and a number may be said with its half (BEHIND-01)', () => {
  const q = { id: 'x22', type: 'num', prompt: 'A shelf has 4 rows of 9 cups and 7 more cups. How many cups are there?', answer: 43, unit: '', hint: '' }, h = { ...q, id: 'x23', prompt: 'Half of a 9 cm ribbon is cut off. How long is that piece?', answer: 4.5, unit: 'cm', units: ['cm', 'm'] };
  for (const v of ['43', '43 altogether', '43 in total', '43 cups in total', '43 left.', '43 I think']) assert.equal(G.grade(q, { v }).frac, 1, v); for (const v of ['42 altogether', '43 kg']) assert.notEqual(G.grade(q, { v }).frac, 1, v);
  for (const v of ['4.5', '4 and a half', '4 1/2', '4 and a half cm']) assert.equal(G.grade(h, { v, u: 'cm' }).frac, 1, v); assert.equal(G.grade(h, { v: '4 and a quarter', u: 'cm' }).frac, 0);
});

test('a point that counts the lines of a text is marked in a moment, also when the text has none (LONG-LINE-01)', () => {
  const q = { id: 'x25', type: 'para', prompt: 'Write three notes for a day at the lake. Use a new line or a semicolon for each note.', model: 'go to the lake early\nswim to the small island\neat rice under the trees', rubric: [{ pt: 'three notes', kw: ['(?:[^\\n;]*\\w+\\W+\\w+\\W+\\w+[^\\n;]*(?:[\\n;]+|$)\\s*){3}'] }, { pt: 'a line or a song', kw: ['(?:[^\\n]*\\bla la\\b|sing) (?:it|this)', '(?:[^\\n]*rice\\n)?swim'] }] };
  for (const [t, want] of [[q.model, [true, true]], ['first swim in the lake; then eat some rice; then go home', [true, true]], ['we sing it all day', [false, true]], ['one; two; three', [false, false]]]) assert.deepEqual(G.grade(q, { text: t }).hits, want, t);
  const long = 'We walk to the lake and then we eat rice with fish and we play a game '.repeat(20).slice(0, 1200), t = Date.now(); assert.deepEqual(G.grade(q, { text: long }).hits, [false, false]); assert.ok(Date.now() - t < 400, `${Date.now() - t} ms`);
});
test('a slip of the pen in the word that decides is read as that word, another word is another word (DECIDING-SLIP-01)', () => {
  const q = { id: 'x26', type: 'explain', prompt: 'A wet towel hangs on a line in the wind. Why is it dry after an hour?', need: 2, model: 'The water evaporates and the wind carries the vapour away.', rubric: [{ pt: 'the water evaporates', kw: ['evaporat\\w*', 'turns? (?:in)?to (?:a )?gas'] }, { pt: 'the wind carries it away', kw: ['wind[^.]*\\b(?:carr\\w*|takes?|moves?|blows?)\\b'] }] };
  each(q, 1, q.model, 'The water evaporrates and the wind carries it away.', 'The water evaporaets and the wind carries it away.', 'The water evapoates and the wind takes it away.', 'All the water is evapurated because the wind moves it on.'); each(q, 0.5, 'The water condenses and the wind carries it away.', 'The water freezes in it because the wind carries it away.');
  const p = { id: 'x27', type: 'explain', prompt: 'Why does the green pot in the window get heavier every week?', need: 1, model: 'The plant in it grows.', rubric: [{ pt: 'the plant grows', kw: ['\\bplants?\\b[^.]*\\b(?:grow\\w*|bigger|larger)\\b'] }] };
  each(p, 1, 'It is because the plant grows and gets larger.', 'It is because the plamt in it grows a lot.', 'It is because the plant in it gets largger.'); each(p, 0, 'It is because the planet in it grows a lot.', 'It is because the plate in it gets larger.', 'It is because the plant in it gets smaller.');
});
test('the choice of the question typed as it stands is asked about, as any two answers are (CHOICE-BACK-01)', () => {
  const q = { id: 'x30', type: 'short', prompt: 'Two lamps hang over a table. Which one gives more light: P or Q?', accept: ['P', 'lamp P', '/^(?:it is )?(?:lamp )?p\\b/i'], mis: [[['Q', 'lamp Q'], 'Look at the size of the flame.']], hint: 'Look at the flame.' }, states = (x, want, ...T) => T.forEach(t => { const g = G.grade(x, t); assert.equal(g.ok ? 'right' : /more than one answer/.test(g.fb[0]) ? 'asks' : 'refuses', want, t); });
  states(q, 'asks', 'P or Q', 'P or Q?', 'p or q', 'P and Q'); states(q, 'right', 'P', 'lamp P', q.prompt + ' P'); states(q, 'refuses', 'Q', q.prompt + ' Q', q.prompt);
  const c = { ...q, id: 'x31', prompt: 'Which lamp is brighter, the red one or the blue one?', accept: ['the red one', 'red', '/\\bred\\b/i'], mis: [[['the blue one', 'blue'], 'Look again.']] }; states(c, 'asks', 'the red one or the blue one', 'red or blue', c.prompt); states(c, 'right', 'red', c.prompt + ' red'); states(c, 'refuses', 'blue', c.prompt + ' blue');
});

test('a piece of the task, in its order or not, is no text yet; a task that asks for its own sentences gets them (TASK-PIECE-01)', () => {
  for (const id of ['x32', 'esl6-z-p1-q2']) { const frac = (q, t) => G.grade(q, { text: t }).frac || 0;
    const q = { id, type: 'para', lead: 'Your friend Mia has lost her new bike. She looked in the park and at the station.', prompt: 'Write an email to Mia. Say where she can look next. Offer your help.', model: 'Hi Mia, look behind the school. I can come with you after lunch.', rubric: [{ pt: 'a place to look', kw: ['\\b(?:park|station|school|behind|near)\\b'] }, { pt: 'offers help', kw: ['\\bhelp\\b|i can come'] }] };
    assert.equal(frac(q, q.model), 1); for (const t of ['She looked in the park and at the station.', 'your friend mia has lost her new bike she looked in the park and at the station', (q.lead + ' ' + q.prompt).replace(/[.,]/g, ''), 'She looked in the park and at the station. Your friend Mia has lost her new bike.']) assert.equal(frac(q, t), 0, t); assert.ok(frac(q, 'Look near the station.') > 0);
    const o = { id, type: 'para', prompt: 'Put the sentences in order. She ate it. Ana made a cake. It was still warm.', model: 'Ana made a cake. It was still warm. She ate it.', rubric: [{ pt: 'the order', kw: ['made a cake\\W+it was[^.]*\\W+she ate it'] }] }; assert.equal(frac(o, o.model), 1);
    const n = { id, type: 'para', prompt: 'Use the notes and write two sentences about the kite: red – two metres long – fell into a tree – not broken.', model: 'My red kite is two metres long. It fell into a tree, but it is not broken.', rubric: [{ pt: 'how long', kw: ['is (?:about )?two metres long'] }, { pt: 'where it fell', kw: ['it fell in(?:to)? a tree'] }] }; assert.equal(frac(n, 'It is two metres long. It fell into a tree. It is not broken.'), 1); assert.equal(frac(n, 'two metres long – fell into a tree – not broken'), 0); }
});
