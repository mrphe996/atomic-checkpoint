// Check Progress regression: the papers that are live (content/private/pc2/live, a copy of public.pc_papers) must mark exactly the same after any grade-core change. Until 31 Dec 2026 it read pc2/v1, papers that had been replaced (SNAP-LIVE-01).
// Each question is graded with its own model answer, every accepted answer, rubric points and a few wrong or reworded answers;
// a hash per paper is compared with tests/fixtures/pc-grade-snapshot.json.
// Usage: node tests/pc-grade-snapshot.test.mjs [--update]   (exits 1 if any paper marks differently)
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import { createRequire } from 'node:module';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const G = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js'));
const DIR = path.join(ROOT, 'content/private/pc2/live'), FIX = path.join(ROOT, 'tests/fixtures/pc-grade-snapshot.json');
const plain = a => String(a)[0] !== '/';
const inputs = q => {
  const m = String(q.model || ''), acc = (q.accept || []).filter(plain).map(String);
  const base = [m, m.toUpperCase(), m.split(/\s*,\s*/).reverse().join(', '), m.replace(/\s+/g, ''), '0', 'I do not know', m + ' because it is'];
  if (q.type === 'short') return base.concat(acc, acc.map(a => a.split(/\s*,\s*/).reverse().join(', ')), acc.map(a => a + ' cm'), acc.map(a => a.replace(/(\d)\.(\d)/, '$1$2')));
  if (q.type === 'explain') return base.concat((q.rubric || []).map(p => p.pt), [(q.rubric || []).map(p => p.pt).join(' and ')]);
  if (q.type === 'cloze') return [(q.blanks || []).map(b => String((b || []).find(plain) || '')), (q.blanks || []).map(() => 'x')];
  return base;
};
if (!fs.existsSync(DIR)) { console.log('skipped: content/private/pc2/live is not here (private papers)'); process.exit(0); }
const now = {};
for (const f of fs.readdirSync(DIR).filter(f => f.endsWith('.json')).sort()) {
  const P = JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8')); const qs = (P.body || P).items || [];
  const rows = qs.map(q => inputs(q).map(r => { const g = G.grade(q, r); return (g.ok ? 1 : 0) + ':' + Math.round(g.frac * 1000); }).join(','));
  now[f] = crypto.createHash('sha1').update(rows.join('\n')).digest('hex').slice(0, 16);
}
if (process.argv.includes('--update')) { fs.writeFileSync(FIX, JSON.stringify(now, null, 1) + '\n'); console.log('snapshot written:', Object.keys(now).length, 'papers'); process.exit(0); }
const was = JSON.parse(fs.readFileSync(FIX, 'utf8')); const diff = Object.keys({ ...was, ...now }).filter(k => was[k] !== now[k]);
diff.forEach(k => console.log('✗ marks differently:', k));
console.log(`${Object.keys(now).length} Check Progress papers, ${diff.length} marking differently`); process.exit(diff.length ? 1 : 0);
