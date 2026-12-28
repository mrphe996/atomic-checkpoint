// English Progress Check papers: real words that are one slip away from a key word ("taking" for "talking", "fridge" for "bridge").
// The marker reads a misspelt key word as the key word (shared/grade-core.js, mend); q.near tells it which words are no slips but other words.
// The words are those of all courses (web/content), met three times or more. Used by tools/import-paper.mjs and tools/pc_english.mjs.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), G = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js'));
let V = null;
function vocab() {
  if (V) return V; const n = new Map(), D = path.join(ROOT, 'web/content');
  for (const f of fs.readdirSync(D).filter(f => /^stage\d+-unit\d+\.json$/.test(f))) for (const w of fs.readFileSync(path.join(D, f), 'utf8').match(/\b[a-z]{4,}\b/g) || []) n.set(w, (n.get(w) || 0) + 1);
  return (V = [...n].filter(x => x[1] > 2).map(x => x[0]));
}
const stem = w => w.replace(/(?:ies|es|s|ed|d)$/, '');
// a word and what is left of it without one or two letters: two words that are a slip apart share one of these (so 20,000 words need not be compared one by one)
const less = (w, n) => { let L = [w]; const all = new Set(L); while (n--) { L = [...new Set(L.flatMap(x => [...x].map((_, i) => x.slice(0, i) + x.slice(i + 1))))]; L.forEach(x => all.add(x)); } return all; };
let IX = null; const NEAR = new Map();
function nearTo(k) {
  if (NEAR.has(k)) return NEAR.get(k);
  if (!IX) { IX = new Map(); vocab().forEach(w => less(w, w.length > 6 ? 2 : 1).forEach(x => { if (!IX.has(x)) IX.set(x, []); IX.get(x).push(w); })); }
  const max = k.length > 8 ? 2 : 1, L = [...new Set([...less(k, max)].flatMap(x => IX.get(x) || []))].filter(w => stem(k) !== stem(w) && w + 's' !== k && k + 's' !== w && Math.abs(k.length - w.length) < 3 && G.lev(w, k) <= max); NEAR.set(k, L); return L;
}
export function addNear(P) {
  if (!/^(?:esl\d|cp\d-esl)/.test(P.id)) return P;
  P.items.forEach(q => { const K = G.keyWords(q), near = q.strict ? [] : [...new Set(K.flatMap(nearTo))].filter(w => !K.includes(w)); if (near.length) q.near = near; });
  return P;
}
