#!/usr/bin/env node
// Publish only the Unit Test papers of rebuilt units (content/src → web/content tests without keys, server/private keys, preview bundle),
// leaving the rest of each published file as it is (the practice and lessons are put in by other steps, e.g. tools/publish_maths_practice.sh).
// Usage: node tools/publish_tests.mjs stage17-unit05 [...]
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
const G = createRequire(import.meta.url)('../shared/grade-core.js');
for (const name of process.argv.slice(2)) {
  const src = JSON.parse(fs.readFileSync(`content/src/${name}.json`, 'utf8')), pubF = `web/content/${name}.json`, pub = JSON.parse(fs.readFileSync(pubF, 'utf8'));
  const forms = Object.keys(src.tests).filter(k => k.length === 1), papers = Object.fromEntries(forms.map(f => [f, src.tests[f]]));
  for (const f of forms) for (const q of papers[f]) {   // every question must mark full with its own answer key (same idea as the edge health check)
    if (q.type !== 'steps') continue; const g = G.grade(q, { w: [], v: String(q.answer), why: q.why ? q.why.ok : undefined });
    if (!g.ok) throw new Error(`${q.id}: its own answer is not marked right`); }
  pub.tests = { ...Object.fromEntries(forms.map(f => [f, papers[f].map(G.stripKeys)])), pass: src.tests.pass };
  fs.writeFileSync(pubF, JSON.stringify(pub));
  fs.writeFileSync(`server/private/${name}.tests.json`, JSON.stringify({ unit: name, pass: src.tests.pass, papers }));
  fs.writeFileSync(`web/content/demo/${name}.tests.json`, JSON.stringify({ unit: name, papers }));
  console.log(name, forms.map(f => `${f}: ${papers[f].length}`).join(' · '));
}
// keep each changed stage's picture library (Visual Library → Hình câu hỏi) in step
for (const c of new Set(process.argv.slice(2).map(n => n.match(/^stage(\d+)-/)[1]))) execFileSync('python3', ['tools/build_qfigs.py', c], { stdio: 'ignore' });
