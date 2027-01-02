// Coordinate-grid figures in Maths 7–9 (ALIGN-FIG-01): every line y = mx + c is drawn on at least a fifth of the x-range,
// and every marked point is inside the grid (a line whose intercept is off the grid shows nothing useful).
// Parallel lines (FIG-ANGLE-01, Codex U10 25 Dec 2026): a label with a number over 90° stands in an obtuse angle of the drawing, one under 90° in an acute angle.
// Samples (Codex U08): when a question says "a 25% sample", a quarter of the dots is the sample.
// Run: node tests/align_coord_figs.test.mjs   (exits 1 on any failure)
import fs from 'node:fs'; import vm from 'node:vm';
const w = { console }; w.window = w; vm.createContext(w); for (const f of ['figures', 'figures2', 'figures3', 'figures5']) vm.runInContext(fs.readFileSync(new URL(`../web/${f}.js`, import.meta.url), 'utf8'), w);
const ROOT = new URL('..', import.meta.url).pathname, bad = [];
const visible = (ln, X, Y) => { let n = 0; for (let i = 0; i <= 200; i++) { const y = ln.m * (X[0] + (X[1] - X[0]) * i / 200) + ln.c; if (y >= Y[0] && y <= Y[1]) n++; } return n / 201; };
const parallel = (v, at) => {   // measured on the picture itself: the crossing line is the one line that is not level
  const [x1, y1, x2, y2] = [...w.AtomicFig.get('parallel', v).svg.matchAll(/<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"/g)].map(m => m.slice(1).map(Number)).find(l => l[1] !== l[3]), th = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI;
  for (const [k, t] of Object.entries(v.labels || {})) { const m = /^(\d+(?:\.\d+)?)\s*°$/.exec(t), drawn = 'aceg'.includes(k) ? th : 180 - th; if (m && +m[1] !== 90 && (+m[1] > 90) !== (drawn > 90)) bad.push(`${at}: ${t} stands in an angle drawn as ${Math.round(drawn)}°`); } };
function walk(v, id, f, ask = '') {
  if (Array.isArray(v)) return v.forEach(x => walk(x, id, f, ask));
  if (!v || typeof v !== 'object') return;
  if (v.kind === 'coord') {   // the same axis rule as F.coord in web/figures3.js: the range always includes 0
    const x = v.x || [-5, 5], y = v.y || [-5, 5], X = [Math.min(x[0], 0), Math.max(x[1], 0)], Y = [Math.min(y[0], 0), Math.max(y[1], 0)];
    (v.lines || []).filter(l => l.m != null).forEach(l => { if (visible(l, X, Y) < 0.2) bad.push(`${f} ${id}: line y = ${l.m}x + ${l.c} is mostly off the grid`); });
    (v.points || []).forEach(p => { if (p.x < X[0] || p.x > X[1] || p.y < Y[0] || p.y > Y[1]) bad.push(`${f} ${id}: point (${p.x}, ${p.y}) is off the grid`); });
  }
  if (v.kind === 'parallel') parallel(v, `${f} ${id}`);
  const pc = v.kind === 'popsample' && /\b(\d+)% sample/.exec(ask); if (pc && Math.abs(v.k / v.n * 100 - pc[1]) > 1) bad.push(`${f} ${id}: a ${pc[1]}% sample is drawn as ${v.k} of ${v.n}`);
  Object.values(v).forEach(x => walk(x, v.id || id, f, v.prompt || ask));
}
for (const f of fs.readdirSync(ROOT + 'web/content').filter(f => /^stage1[789]-(unit\d+|final)\.json$/.test(f))) walk(JSON.parse(fs.readFileSync(ROOT + 'web/content/' + f, 'utf8')), null, f);
// self-check: the rule catches the ALIGN-FIG-01 case (intercept 20 on a grid that stops at 13)
walk({ id: 'selftest', fig: { kind: 'coord', x: [0, 10], y: [-1, 13], lines: [{ m: 5, c: 20 }] } }, null, 'self');
walk({ id: 'selftest', prompt: 'A 25% sample is taken.', fig: { kind: 'popsample', n: 60, k: 8 } }, null, 'self'); walk({ id: 'selftest', fig: { kind: 'parallel', slope: 1.4, labels: { e: '134°', d: 'y' } } }, null, 'self');
// Solids (FIG-HIDDEN-01, 31 Dec 2026): an edge of the base is drawn solid exactly when the rest of the base lies behind it
for (const [shape, per] of [['prism', 3], ['pyramid', 2]]) for (let n = 3; n <= 12; n++) {
  const lines = (w.AtomicFig.get('solid3', { shape, n }).svg.match(/<line [^>]+>/g) || []).map(t => ({ p: ['x1', 'y1', 'x2', 'y2'].map(k => +t.match(new RegExp(`${k}="([-\\d.]+)"`))[1]), seen: !t.includes('dasharray') })), base = lines.filter((l, i) => i % per === 0);
  if (base.length !== n) bad.push(`${shape} ${n}: ${base.length} edges`);
  for (const { p: [x1, y1, x2, y2], seen } of base) { const over = base.every(({ p: [x, y] }) => Math.abs(x2 - x1) < .2 || y <= y1 + (y2 - y1) * (x - x1) / (x2 - x1) + .3); if (over !== seen) bad.push(`${shape} with ${n} sides: the edge (${x1}, ${y1})–(${x2}, ${y2}) is ${seen ? 'solid but lies behind' : 'dashed but lies in front'}`); } }
// A square on the grid is drawn as a square, whatever the two ranges are (FIG-SQUARE-01)
for (const [x, y] of [[[-5, 5], [-5, 5]], [[-1, 7], [-4, 9]], [[0, 16], [0, 5]], [[-7, 7], [-5, 5]], [[-7, 7], [-7, 7]]]) { const svg = w.AtomicFig.get('coord', { x, y, polys: [{ pts: [[1, 1], [3, 1], [3, 3], [1, 3]] }] }).svg, at = k => [...new Set((svg.match(/<line [^>]*stroke="#D6E0EE"[^>]*>/g) || []).map(t => k.map(c => +t.match(new RegExp(`${c}="([-\\d.]+)"`))[1])).filter(([p, q]) => p === q).map(([p]) => p))].sort((p, q) => p - q), gap = l => l[1] - l[0];
  if (Math.abs(gap(at(['x1', 'x2'])) / gap(at(['y1', 'y2'])) - 1) > .02) bad.push(`the grid on x ${x}, y ${y} has cells of ${gap(at(['x1', 'x2'])).toFixed(0)} by ${gap(at(['y1', 'y2'])).toFixed(0)}`);
  const P = svg.match(/<polygon points="([^"]+)"/)[1].split(' ').map(q => q.split(',').map(Number)), a = Math.abs(P[1][0] - P[0][0]), h = Math.abs(P[2][1] - P[1][1]); if (Math.abs(a / h - 1) > .02) bad.push(`a square on x ${x}, y ${y} is drawn ${a.toFixed(0)} by ${h.toFixed(0)}`); }
// The letter of a corner whose side goes on past it stands beside that line, not on it
{ const g = w.AtomicFig.get('shape', { pts: [[0, 0], [6, 0], [2.56, 4.1]], v: ['B', 'C', 'A'], ext: { side: [0, 1], v: 'D', ang: '?' } }).svg, y = t => +g.match(new RegExp(`y="([-\\d.]+)"[^>]*>${t}</text>`))[1]; if (Math.abs(y('C') - y('D')) < 14) bad.push(`C stands ${Math.abs(y('C') - y('D')).toFixed(1)} from the line to D`); }
// The note of a double number line stands under its lowest label, also when two labels are close and one of them goes a line down (DNL-NOTE-LAYOUT-01)
for (const near of [5.3, 9]) { const g = w.AtomicFig.get('dnl', { max: 10, top: [[0, '0'], [5, '5 minutes']], bot: [[0, '0'], [5, '4 km'], [near, '? km']], note: 'not drawn to scale' }).svg, y = t => +g.match(new RegExp(`y="([-\\d.]+)"[^>]*>${t}</text>`))[1], low = Math.max(y('4 km'), y('\\? km'));
  if (y('not drawn to scale') - low < 24 || +/viewBox="0 0 480 (\d+)"/.exec(g)[1] < y('not drawn to scale') + 12) bad.push(`dnl: the note stands ${y('not drawn to scale') - low} under the lowest label`); }
const self = bad.filter(b => b.startsWith('self')).length, real = bad.filter(b => !b.startsWith('self'));
real.forEach(b => console.log('✗', b));
console.log(`Maths 7–9 figures: ${real.length} problems, self-check ${self === 3 ? 'ok' : 'FAILED'}`);
process.exit(real.length || self !== 3 ? 1 : 0);
