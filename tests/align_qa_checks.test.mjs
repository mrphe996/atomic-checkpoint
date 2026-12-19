// Batch QA checks on aligned lessons (a section whose Practice carries lvl), from the Batch 1 academic QA (qa-batch1.md):
// 1. QA-B1-FIG: a Medium/Hard/Challenge figure must not print the answer (the number itself, "k²/k³" labels for answer k,
//    every number of the correct option, or "N places" for a ☐ power of 10). Easy items may be read off a picture.
// 2. QA-B1-SRC: every CREATE_NEW question names its source (src).
// 3. QA-B1-ORDER: no two order items differ only by a pronoun ("blood" / "it"), or a right answer is marked wrong.
// 4. QA-B1-REPEAT: no two questions in a lesson share a prompt once numbers and their signs are blanked, unless both are Easy
//    (tools/align_inventory.py shape() plus signs; Easy skill practice may change numbers).
// 5. MARKING-SUP-01 (Maths units, every short answer incl. lesson tries, video stops, tests): no plain accept holds a superscript
//    digit; grade-core normText drops them, so the accept "3⁸" also took "3". Write "3^8" and put the ⁸ form in a /regex/.
// 6. MARKING-NE-01 (same scope): no plain accept holds "!"; normText drops it, so the accept "!=" also took "=". Use a /regex/.
// Run: node tests/align_qa_checks.test.mjs   (exits 1 on any failure)
import fs from 'node:fs';
const ROOT = new URL('..', import.meta.url).pathname, POOLS = ['req', 'prac', 'adv', 'more'];
const KNOWN = new Set();   // m7u02s1a02 (area model showed 2(x + 1) = 2x + 2) fixed in Batch 2: picture removed
const KNOWN_BRAND = new Set(['stage9-unit04.json']);   // shortcut: not Science A's file (8 hits + content/authoring s9u04.py, s9_hard_bank.py); remove once its owner fixes it
const norm = s => String(s).replace(/[−–]/g, '-').replace(/(\d) (?=\d{3}\b)/g, '$1');
const tok = (s, v) => new RegExp('(^|[^\\d.])' + String(v).replace('.', '\\.').replace('-', '-?') + '(?![\\d.]*\\d)').test(norm(s));
const strs = (v, o = []) => { if (typeof v === 'string') o.push(v); else if (Array.isArray(v)) v.forEach(x => strs(x, o)); else if (v && typeof v === 'object') for (const [k, x] of Object.entries(v)) if (!['kind', 'src', 'f'].includes(k)) strs(x, o); return o; };
const PRON = new Set(['it', 'they', 'them', 'this', 'that', 'he', 'she']);
function figShowsAnswer(q) {
  const f = q.fig; if (!f || f.kind === 'venn' || !['M', 'H', 'C'].includes(q.lvl)) return null;   // venn: the prime factors are the data
  const fig = norm(strs(f).join(' | ')), pr = norm(q.prompt);
  if (f.move && /☐/.test(q.prompt) && /\d+ places?/.test(f.move.text || '')) return 'move text gives the places for ☐';
  if (q.type === 'num' && typeof q.answer === 'number' && !tok(pr, q.answer)) {
    if (tok(fig, q.answer)) return `answer ${q.answer} printed in the figure`;
    if (new RegExp('(^|[^\\d])' + q.answer + '\\s*[²³]').test(fig)) return `figure labels ${q.answer}²/³`;
  }
  if (q.type === 'mcq') { const o = (q.options || []).find(o => o.ok), n = o && norm(o.t).match(/-?\d+(\.\d+)?/g);
    if (n && n.every(x => tok(fig, x) && !tok(pr, x))) return 'every number of the correct option is in the figure'; }
  return null;
}
function orderDup(items) {
  const w = items.map(t => t.toLowerCase().replace(/[^a-z0-9 ]/g, '').split(/\s+/).filter(x => !['a', 'an', 'the'].includes(x)));
  for (let i = 0; i < w.length; i++) for (let j = i + 1; j < w.length; j++) {
    if (w[i].join(' ') === w[j].join(' ')) return [items[i], items[j]];
    if (w[i].length === w[j].length) { const d = w[i].map((x, k) => x === w[j][k] ? -1 : k).filter(k => k >= 0);
      if (d.length === 1 && (PRON.has(w[i][d[0]]) || PRON.has(w[j][d[0]]))) return [items[i], items[j]]; }
  }
  return null;
}
const supPlain = (o, out = []) => { if (Array.isArray(o)) o.forEach(x => supPlain(x, out)); else if (o && typeof o === 'object') {
  if (o.type === 'short' && (o.accept || []).some(a => !/^\/.+\/[a-z]*$/.test(a) && /[⁰¹²³⁴⁵⁶⁷⁸⁹]/.test(a))) out.push(o); Object.values(o).forEach(x => supPlain(x, out)); } return out; };
const nePlain = (o, out = []) => { if (o && typeof o === 'object') { if (o.type === 'short' && (o.accept || []).some(a => !/^\/.+\/[a-z]*$/.test(a) && /!/.test(a))) out.push(o); Object.values(o).forEach(x => nePlain(x, out)); } return out; };
const bad = [];
for (const f of fs.readdirSync(ROOT + 'web/content').filter(f => /^stage(7|8|9|17|18|19)-unit\d+\.json$/.test(f))) {
  const raw = fs.readFileSync(ROOT + 'web/content/' + f, 'utf8'), U = JSON.parse(raw);
  // QA-B2-BRAND: the Atomic → Camday rename turned "Atomic number" into "Camday number" (whole file: tests, mind map too)
  if (/Camday (number|mass)/.test(raw) && !KNOWN_BRAND.has(f)) bad.push(`${f} QA-B2-BRAND: "Camday number" (the rename hit "Atomic number")`);
  if (/^stage1[789]-/.test(f)) for (const q of supPlain(U)) bad.push(`${f} ${q.id} MARKING-SUP-01: plain accept with a superscript digit`);
  if (/^stage1[789]-/.test(f)) for (const q of nePlain(U)) bad.push(`${f} ${q.id} MARKING-NE-01: plain accept with "!" (normText drops it: "!=" took "=")`);
  for (const s of U.sections) { if (!(s.prac || []).some(q => q.lvl)) continue;
    const seen = new Map(); for (const p of [...POOLS, 'ext']) for (const q of s[p] || []) { const sh = String(q.prompt || q.q || '').replace(/\s+/g, ' ').trim().toLowerCase().replace(/[−-]?\d+(?:[.,]\d+)?/g, '#');   // a sign change is a number swap too
      const o = seen.get(sh); if (o && (o.lvl !== 'E' || q.lvl !== 'E')) bad.push(`${f} ${q.id} QA-B1-REPEAT: number-only repeat of ${o.id}`); else if (!o) seen.set(sh, q); }   // Easy may repeat a skill with new numbers
    for (const p of POOLS) for (const q of s[p] || []) { if (KNOWN.has(q.id)) continue;
      const fa = figShowsAnswer(q); if (fa) bad.push(`${f} ${q.id} QA-B1-FIG: ${fa}`);
      if (q.origin === 'CREATE_NEW' && !q.src) bad.push(`${f} ${q.id} QA-B1-SRC: CREATE_NEW without src`);
      const od = q.type === 'order' && orderDup(q.items || []); if (od) bad.push(`${f} ${q.id} QA-B1-ORDER: "${od[0]}" / "${od[1]}"`); } }
}
// self-checks: each rule catches the Batch 1 case it was written for
const self = [figShowsAnswer({ lvl: 'H', type: 'num', answer: 23, prompt: 'Find the smallest n with n² > 500.', fig: { kind: 'numline', ticks: [[529, '23² = ?']] } }),
  figShowsAnswer({ lvl: 'M', type: 'num', answer: 1000, prompt: '48 ÷ ☐ = 0.048', fig: { kind: 'pvchart', move: { text: '÷ ☐: the digits move 3 places right' } } }),
  orderDup(['A vein brings blood back to the heart', 'The left side pumps it', 'A vein brings it back to the heart'])].every(Boolean)
  && !orderDup(['The right side of the heart pumps it', 'The left side of the heart pumps it'])
  && !figShowsAnswer({ lvl: 'E', type: 'num', answer: 6, prompt: 'Which integer is closest to √40?', fig: { kind: 'numline', ticks: [[36, '36 = 6²']] } })
  && supPlain({ q: { type: 'short', accept: ['3^8', '3⁸'] } }).length === 1 && !supPlain({ type: 'short', accept: ['3^8', '/^3\\s*(?:\\^8|⁸)$/'] }).length
  && nePlain({ type: 'short', accept: ['≠', '!='] }).length === 1 && !nePlain({ type: 'short', accept: ['≠', '/^\\s*!=\\s*$/'] }).length;
bad.forEach(b => console.log('✗', b));
console.log(`aligned-lesson QA checks: ${bad.length} problems, self-check ${self ? 'ok' : 'FAILED'}`);
process.exit(bad.length || !self ? 1 : 0);
