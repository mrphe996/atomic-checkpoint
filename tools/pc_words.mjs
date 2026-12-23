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
export function addNear(P) {
  if (!/^esl\d/.test(P.id)) return P;
  P.items.forEach(q => { const K = G.keyWords(q), near = q.strict ? [] : vocab().filter(w => !K.includes(w) && K.some(k => stem(k) !== stem(w) && Math.abs(k.length - w.length) < 3 && G.lev(w, k) <= (k.length > 8 ? 2 : 1))); if (near.length) q.near = near; });
  return P;
}
