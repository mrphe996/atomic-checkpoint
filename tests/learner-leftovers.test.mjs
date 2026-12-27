// What was still open after the review of 23 Dec 2026: typed answers of Maths 3 to 6 give a learner something to go on after a wrong answer,
// and the small screen faults on the list stay fixed. Practice only: Unit Tests, Check Progress papers and English are not touched.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { spawnSync } from 'node:child_process';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'), G = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js')), all = [];
for (const f of fs.readdirSync(path.join(ROOT, 'web/content'))) { const m = f.match(/^stage(\d+)-unit\d+\.json$/); if (!m || +m[1] > 19) continue;
  for (const s of JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')).sections) for (const k of ['req', 'prac', 'adv', 'more', 'ext']) all.push(...(s[k] || []).map(q => ({ ...q, st: +m[1] }))); }
const has = t => !!String(t || '').trim(), byId = id => all.find(q => q.id === id);

test('number and typed answers of Maths 3 to 6 have a hint and a worked reason of their own', () => {
  assert.deepEqual(all.filter(q => q.st >= 13 && q.st <= 16 && ['num', 'short'].includes(q.type) && !has(q.hint) && !has(q.reason)).map(q => q.id), []);
});
test('a wrong option that only says "No." or "Not quite" comes with a hint', () => {
  assert.deepEqual(all.filter(q => q.type === 'mcq' && (q.st < 13 || q.st > 16) && q.st > 2 && q.st !== 11 && q.st !== 12 && !has(q.hint) && q.options.some(o => !o.ok && /^(No\.|Not quite)/.test(o.fb || ''))).map(q => q.id), []);
});
test('a calculation of Maths 3 to 6 has a hint about its own numbers', () => {
  const old = /^(Use the link between multiplication and division|Use the decimal point or the ones column as a starting point|Split the first factor into tens and ones)\.$/;
  assert.deepEqual(all.filter(q => q.st >= 13 && q.st <= 16 && old.test(q.hint || '') && !(q.hint.startsWith('Split') && /^Calculate \d\d × \d\.$/.test(q.prompt))).map(q => q.id), []);
  assert.deepEqual(all.filter(q => q.st < 15 && /decimal point|power of ten/.test(q.hint || '') && !/\d\.\d/.test(JSON.stringify([q.prompt, q.answer]))).map(q => q.id), []);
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
  assert.equal(t(['°C', 'g'], ['20', '36'], ['40', [38]]), 'g: 40 → 38');
  assert.equal(t(['1st', '2nd', '3rd'], [[11], [17], '23']), '1st → 11, 2nd → 17');                                                                     // one row needs no name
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
