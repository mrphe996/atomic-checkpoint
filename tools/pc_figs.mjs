#!/usr/bin/env node
// Draw figure objects of the app's own library ({kind: 'clock', h: 3, m: 20}) as SVG files for Check Progress papers.
// Usage: node tools/pc_figs.mjs --art <out.json>   every CamDay drawing (web/art*.js) as {name: svg}, for tools/pc_print.py
//        node tools/pc_figs.mjs <jobs.json>   jobs = [{ "file": "<path>.svg", "fig": {...} }]. Exit 1 when a figure is unknown or draws NaN.
import fs from 'node:fs';
import { createRequire } from 'node:module';
global.window = global; global.GradeCore = createRequire(import.meta.url)('../shared/grade-core.js');   // linegraph uses its tickEvery
for (const f of ['figures', 'figures2', 'figures3', 'figures4', 'figures5', 'figures6']) await import(new URL(`../web/${f}.js`, import.meta.url));
if (process.argv[2] === '--art') {
  const arts = fs.readFileSync(new URL('../web/index.html', import.meta.url), 'utf8').match(/(?<=src=")art[\w-]*\.js/g);
  for (const f of arts) await import(new URL('../web/' + f, import.meta.url));
  fs.writeFileSync(process.argv[3], JSON.stringify(Object.fromEntries(window.Art.names().map(n => [n, window.Art.svg(n, 100)])))); process.exit(0);
}
let bad = 0;
for (const j of JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))) {
  let svg = ''; try { svg = window.AtomicFig.get(j.fig.kind, j.fig).svg; } catch (e) { svg = 'ERROR ' + e.message; }
  if (!svg || /NaN|undefined|^ERROR/.test(svg)) { bad++; console.log('FIG', j.file.split('/').pop(), JSON.stringify(j.fig).slice(0, 120), svg.slice(0, 100)); continue; }
  const [, , w, h] = svg.match(/viewBox="([-\d. ]+)"/)[1].trim().split(/\s+/).map(Number), [x, y] = svg.match(/viewBox="([-\d. ]+)"/)[1].trim().split(/\s+/).map(Number);
  svg = svg.replace(/<svg /, `<svg width="${Math.round(w * 1.25)}" height="${Math.round(h * 1.25)}" `).replace(/(<svg [^>]*>)/, `$1<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#fff"/>`);
  if (!/xmlns=/.test(svg)) svg = svg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ');
  svg = svg.replace(/(<line [^>]*?stroke=")(#[0-9A-Fa-f]{6})/g, (m, a, c) => { const [r, g, b] = [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)); return a + (0.2126 * r + 0.7152 * g + 0.0722 * b > 208 ? '#BDBDBD' : c); });   // grid lines dark enough to print
  fs.writeFileSync(j.file, svg + '\n');
}
process.exit(bad ? 1 : 0);
