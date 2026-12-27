// Maths alignment pilot: every new or rewritten Practice question is graded on the real marker with right answers in
// several forms and wrong answers / common mistakes (content/private/align/marker-cases-maths.json), every new or rewritten
// question passes with its own model answer, and x/y pair answers accept either order (MARKING-026).
// Usage: node tests/align_maths_marker.test.mjs   (exits 1 on any failure)
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const G = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js'));
const cases = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/private/align/marker-cases-maths.json'), 'utf8'));
const units = {}; const unit = u => units[u] ||= JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', u + '.json'), 'utf8'));
const POOLS = ['req', 'prac', 'adv', 'more', 'reserve'];
const find = (u, id) => { for (const s of unit(u).sections) for (const p of POOLS) for (const q of s[p] || []) if (q.id === id) return q; };
// a "simplest form" / "as a fraction" answer is typed as the fraction (as tools/marker_scan.mjs does), not as its decimal
const frac = v => { for (let d = 2; d <= 10000; d++) { const n = Math.round(v * d); if (Math.abs(n / d - v) < 1e-9) return n + '/' + d; } return String(v); };
const numModel = q => /fraction|simplest/.test(G.numForm(q)) && !Number.isInteger(q.answer) ? frac(q.answer) : String(q.answer);
const right = (q, a) => { const r = G.grade(q, a); return !!(r.ok || (r.ask && q.follow)); };   // every key word is there: the learner then finishes the sentences (follow)
let bad = 0;
for (const [u, id, ans, want] of cases) { const q = find(u, id); if (!q) { bad++; console.log('missing', u, id); continue; }
  if (right(q, ans) !== want) { bad++; console.log(`✗ ${id} want ${want} got ${!want} :: ${JSON.stringify(ans).slice(0, 120)}`); } }
for (const u of Object.keys(units)) for (const s of units[u].sections) for (const p of POOLS) for (const q of s[p] || []) {
  if (['CREATE_NEW', 'IMPROVE'].includes(q.origin)) {
    const model = q.type === 'explain' ? q.model : q.type === 'short' ? G.answerText(q) : q.type === 'num' ? { v: numModel(q), u: q.unit } : q.type === 'expr' ? q.show : q.type === 'mcq' ? q.options.findIndex(o => o.ok) : undefined;
    if (model !== undefined && !right(q, model)) { bad++; console.log('✗ model answer fails', u, q.id); } }
  const m = q.type === 'short' && String((q.accept || [])[0]).match(/^\s*x\s*=\s*(\S+?)\s*,\s*y\s*=\s*(\S+)\s*$/);   // MARKING-026
  if (m && !G.grade(q, `y = ${m[2]}, x = ${m[1]}`).ok) { bad++; console.log('✗ pair answer refuses the y-first order', u, q.id); } }
// Stage 7 limit (ALIGN-A1-01): a letter outside a bracket and factorising are Stage 8 (8Ae.04): never in the 38 Practice questions of stage17
const PL = createRequire(import.meta.url)(path.join(ROOT, 'shared/practice-levels.js'));
for (const f of fs.readdirSync(path.join(ROOT, 'web/content')).filter(f => /^stage17-unit\d+\.json$/.test(f))) for (const s of unit(f.slice(0, -5)).sections)
  for (const { q } of PL.practiceList(s)) if (/factori[sz]/i.test(q.prompt) || /\b(expand|multiply out)\b[^.?]*?(?<![a-z])[a-z]\s?\(/i.test(q.prompt)) { bad++; console.log('✗ beyond Stage 7 in Practice', f, q.id); }
console.log(`${cases.length} marker cases, ${bad} failures`); process.exit(bad ? 1 : 0);
