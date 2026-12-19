// Coordinate-grid figures in Maths 7–9 (ALIGN-FIG-01): every line y = mx + c is drawn on at least a fifth of the x-range,
// and every marked point is inside the grid (a line whose intercept is off the grid shows nothing useful).
// Run: node tests/align_coord_figs.test.mjs   (exits 1 on any failure)
import fs from 'node:fs';
const ROOT = new URL('..', import.meta.url).pathname, bad = [];
const visible = (ln, X, Y) => { let n = 0; for (let i = 0; i <= 200; i++) { const y = ln.m * (X[0] + (X[1] - X[0]) * i / 200) + ln.c; if (y >= Y[0] && y <= Y[1]) n++; } return n / 201; };
function walk(v, id, f) {
  if (Array.isArray(v)) return v.forEach(x => walk(x, id, f));
  if (!v || typeof v !== 'object') return;
  if (v.kind === 'coord') {   // the same axis rule as F.coord in web/figures3.js: the range always includes 0
    const x = v.x || [-5, 5], y = v.y || [-5, 5], X = [Math.min(x[0], 0), Math.max(x[1], 0)], Y = [Math.min(y[0], 0), Math.max(y[1], 0)];
    (v.lines || []).filter(l => l.m != null).forEach(l => { if (visible(l, X, Y) < 0.2) bad.push(`${f} ${id}: line y = ${l.m}x + ${l.c} is mostly off the grid`); });
    (v.points || []).forEach(p => { if (p.x < X[0] || p.x > X[1] || p.y < Y[0] || p.y > Y[1]) bad.push(`${f} ${id}: point (${p.x}, ${p.y}) is off the grid`); });
  }
  Object.values(v).forEach(x => walk(x, v.id || id, f));
}
for (const f of fs.readdirSync(ROOT + 'web/content').filter(f => /^stage1[789]-unit\d+\.json$/.test(f))) walk(JSON.parse(fs.readFileSync(ROOT + 'web/content/' + f, 'utf8')), null, f);
// self-check: the rule catches the ALIGN-FIG-01 case (intercept 20 on a grid that stops at 13)
walk({ id: 'selftest', fig: { kind: 'coord', x: [0, 10], y: [-1, 13], lines: [{ m: 5, c: 20 }] } }, null, 'self');
const self = bad.filter(b => b.startsWith('self')).length, real = bad.filter(b => !b.startsWith('self'));
real.forEach(b => console.log('✗', b));
console.log(`coord figures: ${real.length} problems, self-check ${self === 1 ? 'ok' : 'FAILED'}`);
process.exit(real.length || self !== 1 ? 1 : 0);
