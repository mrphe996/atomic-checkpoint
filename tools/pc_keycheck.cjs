// node tools/pc_keycheck.cjs <paper.json | file.paper.txt> ...: every item's own answer key must earn full marks, and a blank or nonsense
// answer must earn nothing. Works for Maths and Science: short → first plain accepted answer (or the model's "Answer:"),
// cloze → the first word listed for each gap, explain → the model answer. Prints one line per paper and the items that fail.
const PC = require('../shared/paper-core.js'), fs = require('fs');
let bad = 0, papers = 0;
const keyOf = q => {
  if (q.type === 'table') return Object.fromEntries(q.rows.map((r, i) => [i, Object.fromEntries(r.map((c, j) => [j, c && typeof c === 'object' ? String(c.ans) : null]).filter(x => x[1] != null))]));
  if (q.type === 'graph') return { pts: q.plot };
  if (q.type === 'order') return q.items.slice();
  if (q.type === 'steps') return { w: [].concat(...(q.methods || [[]])[0].map(String)), v: String(q.answer) };   // the first method's values, then the answer
  if (q.type === 'expr') return q.expr;
  if (q.type === 'mcq') return q.options.findIndex(o => o.ok);
  if (q.type === 'cloze') return q.blanks.map(b => (Array.isArray(b) ? b : [b]).find(x => !/^\//.test(String(x))) || '');
  if (q.type === 'short') { const plain = (q.accept || []).find(x => !/^\/.*\/[a-z]*$/.test(String(x))); return plain != null ? plain : String(q.model || '').split(/Answer: /).pop(); }
  return q.model || '';
};
for (const f of process.argv.slice(2)) {
  const P = /\.txt$/.test(f) ? PC.parse(fs.readFileSync(f, 'utf8')) : JSON.parse(fs.readFileSync(f, 'utf8')), good = {}, junk = {};
  for (const q of P.items) { good[q.id] = keyOf(q); junk[q.id] = q.type === 'cloze' ? q.blanks.map(() => 'qqq') : q.type === 'steps' ? { w: ['qqq'], v: 'qqq' } : q.type === 'graph' ? { pts: [] } : q.type === 'table' ? {} : q.type === 'order' ? [] : 'qqq'; }
  const g = PC.mark(P, good), w = PC.mark(P, junk); papers++;
  const lost = Object.entries(g.per).filter(([, v]) => v.pts < v.max), free = Object.entries(w.per).filter(([, v]) => v.pts > 0);
  if (lost.length || free.length) bad++;
  console.log(`${P.id} key ${g.score}/${g.max} | nonsense ${w.score}` + (lost.length ? ` | key loses marks on ${lost.map(([k, v]) => `${k.replace(P.id + '-', '')} (${v.pts}/${v.max})`).join(', ')}` : '') + (free.length ? ` | nonsense earns on ${free.map(([k]) => k.replace(P.id + '-', '')).join(', ')}` : ''));
}
console.log(`${papers} papers, ${bad} with a problem`);
process.exit(bad ? 1 : 0);
