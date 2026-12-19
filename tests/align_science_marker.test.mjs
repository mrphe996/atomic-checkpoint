// Science alignment pilot: every new or rewritten Practice question is graded on the real marker with
// right answers in several wordings, wrong, agreeing-only and balanced answers (content/private/align/marker-cases-science.json).
// Usage: node tests/align_science_marker.test.mjs   (exits 1 on any failure)
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const G = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js'));
const cases = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/private/align/marker-cases-science.json'), 'utf8'));
const units = {}; const unit = u => units[u] ||= JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', u + '.json'), 'utf8'));
const find = (u, id) => { for (const s of unit(u).sections) for (const p of ['req', 'prac', 'adv', 'more', 'ext', 'reserve']) for (const q of s[p] || []) if (q.id === id) return q; };
let bad = 0;
for (const [u, id, ans, want] of cases) { const q = find(u, id); if (!q) { bad++; console.log('missing', u, id); continue; }
  const r = G.grade(q, ans); if (!!r.ok !== want) { bad++; console.log(`✗ ${id} want ${want} got ${r.ok} :: ${JSON.stringify(ans).slice(0, 120)}`); } }
// every new or rewritten question passes with its own model answer
for (const u of Object.keys(units)) for (const s of units[u].sections) for (const p of ['req', 'prac', 'adv', 'more']) for (const q of s[p] || []) {
  if (!['CREATE_NEW', 'IMPROVE'].includes(q.origin)) continue;
  const model = q.type === 'explain' ? q.model : q.type === 'short' ? G.answerText(q) : q.type === 'num' ? { v: String(q.answer), u: q.unit } : undefined;
  if (model !== undefined && !G.grade(q, model).ok) { bad++; console.log('✗ model answer fails', u, q.id); } }
// beyond-stage terms (docs/camday-knowledge/standards/stage-limits.json) only in a k:"ext" read block, Challenge (adv) or reserve,
// never in Core (req) or the lesson's other read blocks; keywords and model answers may still accept them as alternatives
const LIM = JSON.parse(fs.readFileSync(path.join(ROOT, 'docs/camday-knowledge/standards/stage-limits.json'), 'utf8')).sci;
const ALIGNED = { 'stage8-unit01': ['1.1', '1.2', '1.3'], 'stage7-unit02': ['2.2'], 'stage9-unit08': ['8.2', '8.3'] };   // fixed lessons; add each lesson as it is aligned
const shown = o => JSON.stringify(o, (k, v) => ['kw', 'accept', 'model', 'src', 'note', 'fig'].includes(k) || (k === 'options' && Array.isArray(v)) ? (k === 'options' ? v.filter(x => x.ok).map(x => x.t) : undefined) : v).replace(/also accept[^".;)]*/gi, '');
for (const [u, sids] of Object.entries(ALIGNED)) for (const s of unit(u).sections) if (sids.includes(s.id)) {
  const parts = [...(s.read || []).filter(b => b.k !== 'ext'), ...s.req];
  for (const [re, why] of LIM[u.match(/stage(\d)/)[1]]) for (const p of parts) { const m = shown(p).match(new RegExp(re, 'i')); if (m) { bad++; console.log(`✗ beyond-stage "${m[0]}" in ${u} ${s.id} ${p.id || 'read: ' + p.t} (${why})`); } } }
console.log(`${cases.length} marker cases, ${bad} failures`); process.exit(bad ? 1 : 0);
