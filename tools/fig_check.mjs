#!/usr/bin/env node
// Draw every question figure of the given course files and report errors, NaN or undefined in the drawing.
// Usage: node tools/fig_check.mjs web/content/stage17-unit0*.json   (Unit Test papers are checked from content/src, which has them in full)
import fs from 'node:fs'; import { createRequire } from 'node:module';
global.window = global; global.GradeCore = createRequire(import.meta.url)('../shared/grade-core.js');   // line graphs and bar charts use its tickEvery
for (const f of ['figures', 'figures2', 'figures3', 'figures4', 'figures5', 'figures6']) await import(new URL(`../web/${f}.js`, import.meta.url));
let n = 0, bad = 0;
for (const file of process.argv.slice(2)) {
  const d = JSON.parse(fs.readFileSync(file, 'utf8')), src = file.replace('web/content/', 'content/src/');
  const tests = fs.existsSync(src) ? JSON.parse(fs.readFileSync(src, 'utf8')).tests : d.tests;
  const qs = d.sections.flatMap(s => ['req', 'prac', 'adv', 'more'].flatMap(k => s[k] || [])).concat(Object.values(tests || {}).filter(Array.isArray).flat());
  for (const q of qs) for (const f of [q.fig, ...(q.traps || []).map(t => t.fig)].filter(Boolean)) {
    n++; let svg = '';
    try { svg = window.AtomicFig.get(f.kind || f, f).svg; } catch (e) { svg = 'ERROR ' + e.message; }
    if (!svg || /NaN|undefined|ERROR/.test(svg)) { bad++; console.log(file.split('/').pop(), q.id, f.kind, svg.slice(0, 80)); }
  }
}
console.log(`${n} figures drawn, ${bad} with problems`); process.exit(bad ? 1 : 0);
