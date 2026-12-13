#!/usr/bin/env node
// Re-sync content/src from the live lesson files (13 Dec 2026). Many tools write web/content directly (Read the lesson,
// PDF pages, videos, question pictures), so content/src fell behind and build-content could not run.
// For each unit: new source = the live web/content file, with the Unit Test papers taken back WITH their answer keys from
// server/private/<unit>.tests.json, and without the fields build-content adds itself (build, est, and cmap when the
// old source had none). A unit is skipped if its private papers, with keys stripped, are not the live papers.
// Usage: node tools/sync-src.mjs [--write]   (without --write it only reports)
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'); const G = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js'));
const write = process.argv.includes('--write'); const canon = v => Array.isArray(v) ? v.map(canon) : v && typeof v === 'object' ? Object.fromEntries(Object.keys(v).sort().map(k => [k, canon(v[k])])) : v;
const same = (a, b) => JSON.stringify(canon(a)) === JSON.stringify(canon(b));   // key order does not matter
// a keyed private question brought up to date with the live (keyless) one: live display fields win, the answer keys stay.
// Checked afterwards: stripKeys(merged) must equal the live question, or the unit is skipped.
function merge(pq, lq) {
  const m = JSON.parse(JSON.stringify(pq));
  for (const k of Object.keys(G.stripKeys(pq))) if (!(k in lq)) delete m[k];   // a display field the live question dropped (e.g. an emoji picture)
  for (const [k, v] of Object.entries(lq)) if (!['options', 'labels', 'items', 'rights', 'rows', 'n', 'mode', 'anchors', 'lefts'].includes(k)) m[k] = v;
  if (Array.isArray(lq.options) && Array.isArray(m.options) && m.options.length === lq.options.length)
    m.options = m.options.map((o, i) => { const x = { ...o, t: lq.options[i].t }; if (lq.options[i].e) x.e = lq.options[i].e; else delete x.e; return x; });
  return m;
}
let synced = 0, already = 0; const skipped = [];
for (const f of fs.readdirSync(path.join(ROOT, 'web/content')).filter(n => /^stage\d+-unit\d+\.json$/.test(n)).sort()) {
  const name = f.slice(0, -5), srcF = path.join(ROOT, 'content/src', f), privF = path.join(ROOT, 'server/private', name + '.tests.json');
  if (!fs.existsSync(srcF) || !fs.existsSync(privF)) { skipped.push(`${name}: no source or private tests`); continue; }
  const live = JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')), src = JSON.parse(fs.readFileSync(srcF, 'utf8')), priv = JSON.parse(fs.readFileSync(privF, 'utf8'));
  const forms = Object.keys(live.tests || {}).filter(k => k.length === 1), papers = {};
  for (const k of forms) papers[k] = (priv.papers[k] || []).length === live.tests[k].length ? priv.papers[k].map((q, i) => merge(q, live.tests[k][i])) : null;
  const bad = forms.filter(k => !papers[k] || !same(papers[k].map(G.stripKeys), live.tests[k]));
  if (bad.length || priv.pass !== live.tests.pass) { skipped.push(`${name}: Unit Test ${bad.join(',') || 'pass mark'} – private keys cannot be matched to the live questions`); continue; }
  const next = JSON.parse(JSON.stringify(live));
  next.tests = Object.fromEntries([...forms.map(k => [k, papers[k]]), ['pass', priv.pass]]);
  delete next.build; delete next.est; if (!src.cmap) delete next.cmap;
  if (same(next, src)) { already++; continue; }
  synced++; if (write) fs.writeFileSync(srcF, JSON.stringify(next));
}
console.log(`${write ? 'synced' : 'would sync'} ${synced}, already in step ${already}, skipped ${skipped.length}`); skipped.forEach(s => console.log('  skip', s));
