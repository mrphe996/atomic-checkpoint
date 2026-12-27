// CIRCUIT-LAMP-01: in a drawn scene a closed circuit with a cell has a lamp that is on. Only a question that asks what WILL happen keeps the lamps off.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
const D = new URL('../web/content/', import.meta.url);
const dark = g => {   // how many lamps are off although wire and cell go all the way round
  const P = [], id = (x, y) => { const i = P.findIndex(p => Math.hypot(p[0] - x, p[1] - y) < 3); return i < 0 ? P.push([x, y]) - 1 : i; };
  const wires = (g.lines || []).map(([a, b, c, d]) => [id(a, b), id(c, d)]);
  const end = ([, x, y, z], s) => P.findIndex(p => Math.abs(p[0] - x - s * z * 0.33) < z * 0.12 && Math.abs(p[1] - y) < 8), ends = a => [end(a, -1), end(a, 1)];
  const joined = (a, b, L) => { const S = new Set([a]); for (let n = 0; n !== S.size;) { n = S.size; L.forEach(([u, v]) => { if (S.has(u)) S.add(v); if (S.has(v)) S.add(u); }); } return S.has(b); };
  const cells = (g.art || []).filter(a => a[0] === '@battery').map(ends);
  return (g.art || []).filter(a => a[0] === '@bulboff').map(ends).filter(([l, r]) => l >= 0 && r >= 0 && joined(l, r, [...wires, ...cells]) && !joined(l, r, wires)).length; };
const ring = lamp => ({ lines: [[110, 60, 212, 60], [248, 60, 350, 60], [110, 60, 110, 170], [110, 170, 206, 170], [254, 170, 350, 170], [350, 60, 350, 170]], art: [[lamp, 230, 56, 64], ['@battery', 230, 170, 64]] });
test('CIRCUIT-LAMP-01 a closed circuit has a lamp that is on', () => {
  assert.equal(dark(ring('@bulboff')), 1); assert.equal(dark(ring('@bulb')), 0);
  const bad = [], walk = (o, f, q) => { if (Array.isArray(o)) return o.forEach(x => walk(x, f, q)); if (!o || typeof o !== 'object') return; if (o.id && o.prompt) q = o;
    if (o.fig?.kind === 'scene' && dark(o.fig) && !/\bwill\b/.test(o.prompt || '')) bad.push(`${f} ${q?.id || o.t}`); Object.values(o).forEach(x => walk(x, f, q)); };
  for (const f of fs.readdirSync(D).filter(f => f.endsWith('.json'))) { const s = fs.readFileSync(new URL(f, D), 'utf8'); if (s.includes('@bulboff')) walk(JSON.parse(s), f); }
  assert.deepEqual(bad, []);
});
