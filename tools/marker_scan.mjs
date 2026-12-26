// System-wide marker scan (Maths 17–19, Science 7–9): every Practice question (all pools + video stops) is graded on the
// real marker (shared/grade-core.js) with its own model answer and with correct alternatives a learner would type
// (other order, equivalent fraction/decimal, unit typed in the box, terms in another order, "y = ..." in front).
// It also checks that "Expand / Factorise" questions refuse the expression copied from the question.
// Usage: node tools/marker_scan.mjs [--json out.json] [--strict] [unit-prefix ...]   (prints counts; --strict exits 1 on a self-failing model answer or a form leak)
// --reversed [unit-prefix ...]: explanations whose model answer still passes with one comparison turned round ("more" for "less"), all courses; an upper bound to read, not a verdict (REVERSED-REASON-01)
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const G = createRequire(import.meta.url)(process.env.GC || path.join(ROOT, 'shared/grade-core.js'));   // GC=<old copy> to measure before a change
const args = process.argv.slice(2).filter(a => a !== "--strict" && a !== "--reversed"), jo = args.indexOf('--json'), jsonOut = jo >= 0 ? args.splice(jo, 2)[1] : null;
const pre = args.length ? args : ['stage7-', 'stage8-', 'stage9-', 'stage17-', 'stage18-', 'stage19-'];
const files = fs.readdirSync(path.join(ROOT, 'web/content')).filter(f => /^stage\d+-unit\d+\.json$/.test(f) && pre.some(p => f.startsWith(p))).sort();
const POOLS = ['req', 'prac', 'adv', 'more', 'reserve'];
if (process.argv.includes('--reversed')) {
  const T = new Map(['more less', 'higher lower', 'increases decreases', 'increase decrease', 'faster slower', 'greater smaller', 'bigger smaller', 'larger smaller', 'hotter colder', 'warmer cooler', 'most least', 'stronger weaker', 'longer shorter', 'heavier lighter', 'rises falls', 'expand contract', 'expands contracts', 'thicker thinner', 'closer further', 'easier harder'].flatMap(x => { const [a, b] = x.split(' '); return [[b, a], [a, b]]; }));
  const re = new RegExp('\\b(' + [...T.keys()].join('|') + ')\\b', 'gi'); let n = 0, has = 0, all = 0;
  for (const f of fs.readdirSync(path.join(ROOT, 'web/content')).filter(f => /^stage\d+-unit\d+\.json$/.test(f) && (!args.length || args.some(p => f.startsWith(p)))).sort()) for (const s of JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')).sections)
    for (const q of [...(s.stops || []).map(x => x.q), ...['req', 'prac', 'adv', 'ext'].flatMap(k => s[k] || [])].filter(q => q.type === 'explain' && q.rubric && q.model)) {
      n++; const hits = [...q.model.matchAll(re)]; if (!hits.length || !G.grade(q, q.model, false).ok) continue; has++;
      if (hits.every(m => G.grade(q, q.model.slice(0, m.index) + T.get(m[0].toLowerCase()) + q.model.slice(m.index + m[0].length), false).ok)) { all++; if (args.length) console.log(f.slice(0, -5), s.id, q.id, '·', q.model.slice(0, 160)); }
    }
  console.log(`${n} explanations, ${has} with a comparison in the model answer, ${all} still full marks with any one of them turned round`); process.exit(0);
}
const plain = a => !(String(a)[0] === '/' && String(a).lastIndexOf('/') > 0);
const FORMW = /fraction|decimal|percent|simplest|lowest terms|standard form|decimal place|d\.p\.|significant|s\.f\.|nearest|round/i;
const frac = v => { for (let d = 2; d <= 10000; d++) { const n = Math.round(v * d); if (Math.abs(n / d - v) < 1e-9) return (n < 0 ? '-' : '') + Math.abs(n) + '/' + d; } return null; };
// top-level terms of an expression, reversed: "3x+6" -> "6+3x"
const swapTerms = s => { const t = []; let d = 0, cur = ''; for (const c of String(s).replace(/\s+/g, '').replace(/[−–]/g, '-')) { if ((c === '+' || c === '-') && d === 0 && cur && !/[*/^(]$/.test(cur)) { t.push(cur); cur = c === '-' ? '-' : ''; } else { if (c === '(') d++; if (c === ')') d--; cur += c; } } t.push(cur); if (t.length < 2) return null; return t.reverse().map((x, i) => i && x[0] !== '-' ? '+' + x : x).join(''); };
function model(q) {
  switch (q.type) {
    case 'mcq': return q.options.findIndex(o => o.ok);
    case 'multi': return q.options.map((o, i) => o.ok ? i : -1).filter(i => i >= 0);
    case 'num': case 'scale': { const a = G.accuracy(q), v = a.dp != null ? q.answer.toFixed(a.dp) : a.sf != null ? String(+q.answer.toPrecision(a.sf)) : String(q.answer);   // typed as the question asks
      return { v: /fraction|simplest/.test(G.numForm(q)) && !Number.isInteger(q.answer) ? frac(q.answer) || v : v, u: q.unit }; }
    case 'short': return G.answerText(q) || undefined;
    case 'expr': return q.show || q.expr;
    case 'explain': case 'para': return q.model;
    case 'steps': return { w: [].concat(q.model || []), v: String(q.answer) + (/^[a-z]/i.test(q.unit || '') ? ' ' + q.unit : ''), why: q.why ? q.why.ok : undefined };
    case 'cloze': return q.blanks.map(b => String(b.find(plain) || ''));
    case 'order': return q.items.slice();
    case 'match': return Object.fromEntries(q.pairs.map(p => [p.l, p.r]));
    case 'label': return { ...q.spots };
    case 'grid': return q.rows.map(r => r.a.slice());
    case 'table': return q.rows.map(r => Object.fromEntries(r.map((c, ci) => [ci, c && typeof c === 'object' ? String(c.ans) : undefined]).filter(x => x[1] !== undefined)));
    case 'graph': return { pts: (q.plot || q.pts).map(p => p.slice()), f: q.follow ? q.follow.options.findIndex(o => o.ok) : undefined };
  }
}
function alts(q) {   // [label, answer] pairs that must be accepted
  const out = [];
  if (q.type === 'short') {
    (q.accept || []).filter(plain).forEach(a => out.push(['accept', String(a)]));
    const a0 = String((q.accept || []).find(plain) || ''), pairs = [...a0.matchAll(/([a-z])\s*=\s*(-?[\d./]+)/gi)];
    if (pairs.length >= 2 && a0.replace(/([a-z])\s*=\s*(-?[\d./]+)|[,;&\s]|and/gi, '') === '') { out.push(['order', pairs.slice().reverse().map(m => `${m[1]} = ${m[2]}`).join(', ')]);
      if (pairs.length === 2 && pairs.map(m => m[1].toLowerCase()).join('') === 'xy') out.push(['point', `(${pairs[0][2]}, ${pairs[1][2]})`]); }
    const pt = a0.match(/^\(\s*(-?[\d./]+)\s*,\s*(-?[\d./]+)\s*\)$/); if (pt && q.qn == null) out.push(['x = , y =', `x = ${pt[1]}, y = ${pt[2]}`]);   // a point answer typed as two unknowns
    const v = G.parseNum(a0); if (v != null && /^-?[\d./ ]+$/.test(a0.trim()) && !FORMW.test(q.prompt)) { const f = !Number.isInteger(v) && frac(v); if (f && f !== a0.replace(/\s/g, '')) out.push(['fraction', f]); if (/\//.test(a0) && Math.abs(v * 1000 - Math.round(v * 1000)) < 1e-9) out.push(['decimal', String(v)]); }
  }
  if (q.type === 'num' && typeof q.answer === 'number') {
    if (!FORMW.test(q.prompt)) { const f = !Number.isInteger(q.answer) && frac(q.answer); if (f) out.push(['fraction', { v: f, u: q.unit }]); }
    if (q.unit && !q.bare && /^[a-zµ°%][a-z³²\/]*$/i.test(q.unit)) out.push(['unit typed', { v: `${q.answer} ${q.unit}` }]);
  }
  if (q.type === 'expr') { const s = q.show || q.expr; const w = swapTerms(s); if (w && !/[()]/.test(s)) out.push(['term order', w]); if (q.lhs && !/[\\|(]/.test(q.lhs)) out.push(['lhs', q.lhs + ' = ' + s]); }
  return out;
}
// "Expand 3(x + 2)." / "Factorise 6x + 9": the expression from the question must not score
function copied(q) {
  if (q.type !== 'expr') return null; const m = String(q.prompt).match(/\b(expand(?: and simplify)?|factori[sz]e(?: fully| completely)?|multiply out|simplify)\s*:?\s*([^.?:;,]*?[a-z0-9)²³](?:\s*[+\-−]\s*[^.?:;,]*?)?)\s*(?:[.?:;,]|$)/i);
  if (!m) return null; const e = m[2].trim(); if (!G.exprFn(e.replace(/[−–]/g, '-'))) return null; return e;
}
const hits = { selfFail: [], altRejected: [], formLeak: [] }; let n = 0;
for (const f of files) {
  const u = JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8'));
  for (const s of u.sections || []) {
    const qs = POOLS.flatMap(p => s[p] || []).concat((s.stops || []).map(x => x.q).filter(Boolean));
    for (const q of qs) { n++;
      const m = model(q); let g; try { g = m === undefined ? null : G.grade(q, m); } catch (e) { g = { ok: false, err: e.message }; }
      if (g && !g.ok && !(g.ask && q.follow)) hits.selfFail.push({ unit: f, id: q.id, type: q.type, model: m, fb: (g.fb || []).join(' ').slice(0, 120) });
      for (const [k, a] of alts(q)) { const r = G.grade(q, a); if (!r.ok) hits.altRejected.push({ unit: f, id: q.id, type: q.type, kind: k, answer: a, prompt: q.prompt.slice(0, 90) }); }
      const c = copied(q); if (c && G.grade(q, c).ok) hits.formLeak.push({ unit: f, id: q.id, copied: c, prompt: q.prompt.slice(0, 90) });
    } } }
const by = (list, k) => list.reduce((o, x) => (o[x[k]] = (o[x[k]] || 0) + 1, o), {});
console.log(`${files.length} units, ${n} questions`);
console.log('model answer fails its own marker:', hits.selfFail.length, JSON.stringify(by(hits.selfFail, 'type')));
console.log('correct alternative rejected:', hits.altRejected.length, JSON.stringify(by(hits.altRejected, 'kind')));
console.log('expand/factorise accepts the question\'s own expression:', hits.formLeak.length);
if (jsonOut) fs.writeFileSync(jsonOut, JSON.stringify(hits, null, 1));
if (process.argv.includes("--strict") && (hits.selfFail.length || hits.formLeak.length)) process.exit(1);   // --strict: for CI
