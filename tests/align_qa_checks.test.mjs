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
// 7. MARKING-TOL-01 (aligned lessons): a "number between two limits" answer has tol 0 and lists the right values in accept;
//    a tolerance band took the limits themselves (m8u04s1r08 tol 0.045 took −0.6 and −0.71).
// 8. QA-B2-WRONG (every unit): each string in a question's `wrong` array (a known-wrong answer that reuses the model's keywords:
//    right words with the wrong conclusion, swapped roles, a missing reason) scores below full marks on shared/grade-core.js.
//    In the WRONG_REQ lessons every explain/para Practice question carries at least one (KNOWN_WRONG: open rubric fixes).
// 9. QA-B2-FIGCOUNT (aligned lessons): a Medium/Hard/Challenge index question has no bars picture of repeated factors
//    (2, 2, 2 …): counting the boxes gives the index (m8u01s4a01 drew 8 as 2, 2, 2 beside 2⁵).
// 10. MARKING-MIXED-01 (aligned lessons): no num question asks for "a mixed number / an improper fraction" (it takes the question's own number).
// 11. MARKING-PCT-01 (aligned lessons): a "… as a percentage" num answer has unit '%', not '×' (grade-core gave "42%" half marks for a wrong unit).
// 11. QA-CD-TABLE (aligned lessons): a prompt that says "your table/graph" carries its own data (q.data); it may print without the other question.
// 12. QA-B3A-TESTCOPY (aligned lessons): no Practice mcq shares 3+ worded options and most of its prompt with a unit test item (u4s2r1 copied s7u04v3Aq03).
// 13. QA-B3B-SHAPECAP (aligned lessons): a row shape captioned rhombus/square has 4 equal sides (m7u08s2p08).
// 14. QA-B3C-FIGSTALE (aligned lessons): a machine step or a "+N%" / "−N%" bar label in the picture appears in the prompt (m8u09s4p01 kept the machine of its old prompt; m8u10s2r06 printed the answer −7%).
// 15. QA-B4-ANSREASON (aligned Maths lessons): a num answer appears in its worked solution (m8u07s4a03 stored 3.85 for 4 11/20).
// 16. QA-B4A-DNLSTALE / QA-B4A-FIGLABEL (aligned lessons, any level): a double number line's numbers come from the prompt (m7u14s1r06), and no dnl or grid labels or plots the answer (m7u14s1r05, m7u14s5r07).
// Run: node tests/align_qa_checks.test.mjs   (exits 1 on any failure)
import fs from 'node:fs'; import { createRequire } from 'node:module';
const ROOT = new URL('..', import.meta.url).pathname, POOLS = ['req', 'prac', 'adv', 'more'];
const G = createRequire(import.meta.url)(ROOT + 'shared/grade-core.js');
const WRONG_REQ = { 'stage17-unit03': ['3.2'], 'stage17-unit04': ['4.1', '4.2', '4.3', '4.4', '4.5'], 'stage18-unit01': ['1.1', '1.2', '1.3', '1.4'], 'stage18-unit03': ['3.1', '3.2'],
  'stage7-unit01': ['1.1', '1.2', '1.3', '1.4'], 'stage7-unit05': ['5.1', '5.2'], 'stage8-unit03': ['3.1', '3.2'], 'stage8-unit04': ['4.1', '4.2'], 'stage8-unit05': ['5.1', '5.2', '5.3'],
  'stage17-unit05': ['5.1', '5.2', '5.3'], 'stage17-unit06': ['6.1', '6.2'], 'stage19-unit04': ['4.1', '4.3'],
  'stage9-unit01': ['1.1', '1.2'], 'stage9-unit02': ['2.1'], 'stage9-unit04': ['4.1', '4.2'], 'stage9-unit06': ['6.1', '6.2'],
  'stage18-unit04': ['4.1', '4.2', '4.3', '4.4'], 'stage18-unit05': ['5.1', '5.2', '5.3'], 'stage7-unit03': ['3.1', '3.2', '3.3', '3.4'],   // wave B, QA 2b
  // pilot + Batch 1 backfill (QA 2b)
  'stage17-unit01': ['1.1', '1.2', '1.3', '1.4', '1.5', '1.6'], 'stage17-unit02': ['2.1', '2.2', '2.3', '2.4', '2.5', '2.6'], 'stage18-unit11': ['11.1', '11.2', '11.3', '11.4'],
  'stage7-unit02': ['2.1', '2.2', '2.3', '2.4', '2.5', '2.6'], 'stage8-unit01': ['1.1', '1.2', '1.3'], 'stage8-unit02': ['2.1', '2.2', '2.3'], 'stage9-unit08': ['8.1', '8.2', '8.3'] };
WRONG_REQ['stage17-unit03'].push('3.1'); WRONG_REQ['stage19-unit04'].push('4.2');
Object.assign(WRONG_REQ, { 'stage17-unit07': ['7.1', '7.2', '7.3', '7.4', '7.5'], 'stage17-unit10': ['10.1', '10.2'] });   // Batch 3 wave A, Maths A
Object.assign(WRONG_REQ, { 'stage17-unit08': ['8.1', '8.2', '8.3', '8.4'], 'stage17-unit09': ['9.1', '9.2', '9.3', '9.4'] });   // Batch 3 wave B, Maths A (a lesson is added when its rewrite is done)
// QA-B3A-TESTCOPY: options of 2+ real words (not "<", "W and Z" or a metal name) and 60 % of the prompt's words; word equations alone differ in prompt, so pass
const ntc = s => String(s || '').toLowerCase().replace(/[−–]/g, '-').replace(/[^a-z0-9.\-/ ]+/g, ' ').replace(/\s+/g, ' ').trim(), wds = s => new Set(ntc(s).split(' ').filter(w => w.length > 2));
const testCopy = (q, tests) => { const qo = new Set((q.options || []).map(o => ntc(o.t)).filter(x => x.split(' ').filter(w => w.length > 2).length >= 2)), qw = wds(q.prompt);
  return (tests.find(t => { const tw = wds(t.prompt); return (t.options || []).filter(o => qo.has(ntc(o.t))).length >= 3 && [...qw].filter(w => tw.has(w)).length / Math.min(qw.size, tw.size || 1) >= 0.6; }) || {}).id; };
// MARKING-MIXED-01 (aligned lessons): grade-core num has no mixed/improper form, so "Write 17/3 as a mixed number" as num took "17/3" itself; use type short with accept
const mixedNum = q => q.type === 'num' && /\bas an? (mixed number|improper fraction)\b/i.test(q.prompt || '');
// MARKING-PCT-01 (aligned lessons): a percentage answer with unit × gave "42%" half marks ("wrong unit"); use unit '%'
// QA-B4-ANSREASON (aligned Maths lessons): a num answer (whole number or ≤ 3 d.p.) appears in its worked solution, as a number, a fraction or a mixed number (m8u07s4a03 stored 3.85 for 4 11/20).
const KNOWN_ANSREASON = new Set([]);   // shortcut: Maths B's file, reported to the lead (key should be 4.55); remove once fixed
const WORDN = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10 };
const ansReason = q => { if (q.type !== 'num' || typeof q.answer !== 'number' || [0, 1].includes(q.answer) || !/^-?\d+(\.\d{1,3})?$/.test(String(q.answer))) return true;
  const r = String(q.reason || '').replace(/[−–]/g, '-').replace(/(\d)[ ,\u202f](?=\d{3}\b)/g, '$1');
  const v = [...(r.match(/-?\d+(\.\d+)?/g) || []).map(Number), ...[...r.matchAll(/(?:(\d+) )?(\d+)\/(\d+)/g)].map(m => (+m[1] || 0) + m[2] / m[3]), ...(r.toLowerCase().match(/\b(one|two|three|four|five|six|seven|eight|nine|ten)\b/g) || []).map(w => WORDN[w])];
  return v.some(n => Math.abs(Math.abs(n) - Math.abs(q.answer)) < 1e-9); };
const pctX = q => q.type === 'num' && q.unit === '×' && /\b(as a percentage|what percentage|percentage (of|is)|(to|into) a percentage)\b/i.test(q.prompt || '');
// MARKING-LINEEQ-01 (aligned lessons): grade-core short takes "y = 4" (and "4") for the line answer "x = 4" (number compared, letter dropped); ask it as mcq until grade-core checks the letter
const lineEq = q => { const a = q.type === 'short' && (q.accept || []).find(x => !(String(x)[0] === '/' && String(x).lastIndexOf('/') > 0)), m = String(a || '').match(/^\s*([xy])\s*=\s*([-−]?\d+(?:\.\d+)?)\s*$/); return !!m && G.grade(q, (m[1] === 'x' ? 'y' : 'x') + ' = ' + m[2]).ok; };
// QA-CD-TABLE (CD-E8ED9292): "Use your table/graph" leans on another question's data, which a printed level set may not hold (s33a6 needed s33a5); put the data in q.data
const ownData = q => !/\byour (results )?(table|graph|chart|bar chart)\b/i.test((q.prompt || '') + ' ' + (q.ctx || '')) || !!q.data;
WRONG_REQ['stage18-unit02'] = ['2.1', '2.2', '2.3', '2.4', '2.5', '2.6'];   // Batch 3 wave A, Maths B (a lesson is added when its rewrite is done)
WRONG_REQ['stage7-unit04'] = ['4.1', '4.2', '4.3', '4.4', '4.5'];   // Batch 3 wave A, Science B (a lesson is added when its rewrite is done)
WRONG_REQ['stage7-unit06'] = ['6.1', '6.2', '6.3', '6.4', '6.5', '6.6'];   // Batch 3 wave B, Science B (a lesson is added when its rewrite is done)
WRONG_REQ['stage18-unit06'] = ['6.1', '6.2']; WRONG_REQ['stage18-unit07'] = ['7.1', '7.2', '7.3', '7.4', '7.5', '7.6'];   // Batch 3 wave B, Maths B (a lesson is added when its rewrite is done)
// batch-rules 11 (wave C on): explain/para in these lessons carry 3 wrong answers (verdict, fact, rule reversed), all checked below full above
const WRONG3 = { 'stage18-unit08': ['8.1', '8.2', '8.3'], 'stage18-unit09': ['9.1', '9.2', '9.3', '9.4'], 'stage18-unit10': ['10.1', '10.2'] };   // Batch 3 wave C, Maths B (a lesson is added when its rewrite is done)
WRONG3['stage8-unit08'] = ['8.1', '8.2', '8.3', '8.4'];   // Batch 3 wave B, Science A (rule 11 applied to finished lessons too; a lesson is added when its rewrite is done)
WRONG3['stage7-unit06'] = ['6.1', '6.2', '6.3', '6.4', '6.5', '6.6'];   // Batch 3 wave B, Science B (rule 11 applied to all six lessons)
Object.assign(WRONG3, { 'stage17-unit08': ['8.1', '8.2', '8.3', '8.4'], 'stage17-unit09': ['9.1', '9.2', '9.3', '9.4'], 'stage18-unit06': ['6.1', '6.2'], 'stage18-unit07': ['7.1', '7.2', '7.3', '7.4', '7.5', '7.6'] });   // Batch 3 wave B Maths, filled to 3 by QA 3b
// QA-B3B-SHAPECAP: a row picture captioned "rhombus" or "square" draws 4 equal sides (m7u08s2p08 drew sides 4 and 3.35 as a rhombus)
const capShape = q => { const f = q.fig; if (!f || f.kind !== 'row') return null; return (f.items || []).map((it, i) => [it, (f.caps || [])[i] || '']).find(([it, c]) => /rhomb|square/i.test(c) && it.kind === 'shape' && (it.pts || []).length === 4
  && (s => Math.max(...s) / Math.min(...s) > 1.02)(it.pts.map((p, j, a) => Math.hypot(p[0] - a[(j + 1) % 4][0], p[1] - a[(j + 1) % 4][1])))) ? 'shape captioned rhombus/square has unequal sides' : null; };
// QA-B3C-FIGSTALE: a rewritten prompt kept its old picture (m8u09s4p01 'y = (x + 6)/2' drew × 3, − 5; m8u10s2a02 '20% then 10%' drew '85% = $68'). Steps 1 and 2 are skipped ('doubles', '6 − x').
const figNums = s => String(s).replace(/[−–]/g, '-').match(/\d+(?:\.\d+)?/g) || [];
const figWalk = (f, fn) => { if (Array.isArray(f)) f.forEach(x => figWalk(x, fn)); else if (f && typeof f === 'object') { fn(f); Object.values(f).forEach(x => figWalk(x, fn)); } };
const figStale = q => { if (!q.fig) return null; const pn = new Set(figNums((q.prompt || '') + ' ' + JSON.stringify(q.data || ''))); if (!pn.size) return null; let r = null;
  figWalk(q.fig, o => { if (r) return; if (o.kind === 'machine') { const m = (o.ops || []).flatMap(figNums).filter(n => !pn.has(n) && !['1', '2'].includes(n)); if (m.length) r = `machine step ${m.join(', ')} is not in the prompt`; }
    for (const v of Object.values(o)) { const m = typeof v === 'string' && v.match(/^[+−-]\s*(\d+(?:\.\d+)?)\s*%$/); if (!r && m && !pn.has(m[1])) r = `bar label ${v} is not in the prompt`; } }); return r; };
// QA-B4A-DNLSTALE: every number on a double number line is in the prompt (or 10ⁿ times one; 60 and 100 are the hour and percent bases), unless the prompt points at the picture (m7u14s1r06 '1 : 10 000, 8 cm' kept '25 000 cm, 4 cm')
const dnlNums = s => String(s).replace(/[−–]/g, '-').replace(/(\d)[ \u202f](?=\d{3}\b)/g, '$1').match(/\d+(?:\.\d+)?/g) || [];
const dnlStale = q => { const f = q.fig; if (!f || f.kind !== 'dnl' || /\b(shows?|picture|diagram|number line)\b/i.test(q.prompt || '')) return null; const pn = dnlNums((q.prompt || '') + ' ' + JSON.stringify(q.data || '')).map(Number);
  const miss = [...(f.top || []), ...(f.bot || [])].flatMap(t => dnlNums(t[1])).map(Number).filter(n => ![0, 1, 60, 100].includes(n) && !pn.some(p => [1, 10, 100, 1000, 0.1, 0.01, 0.001].some(k => Math.abs(p * k - n) < 1e-9)));
  return miss.length ? `double number line label ${miss.join(', ')} is not in the prompt` : null; };
// QA-B4A-FIGLABEL (any level; QA-B1-FIG skips Easy): a double number line or grid labels the answer (m7u14s1r05 '3 cm' with '?' on the 600 cm), or a grid plots the answer point (m7u14s5r07 plotted P(−2, 1))
const figLabelAns = q => { const f = q.fig; if (!f || !['dnl', 'coord'].includes(f.kind)) return null; const s = strs(f).filter(x => !/^#[0-9a-f]{3,8}$/i.test(x)), fig = norm(s.join(' | ')), pr = norm(q.prompt);
  if (q.type === 'num' && typeof q.answer === 'number' && !tok(pr, q.answer) && tok(fig, q.answer)) return `answer ${q.answer} labelled in the ${f.kind} picture`;
  const o = q.type === 'mcq' && (q.options || []).find(o => o.ok), m = o && norm(o.t).match(/^\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)$/);
  if (m && f.kind === 'coord' && !pr.replace(/\s/g, '').includes(`(${m[1]},${m[2]})`) && (f.points || []).some(p => p.x === +m[1] && p.y === +m[2])) return `the answer point (${m[1]}, ${m[2]}) is plotted`;
  return null; };
const NEED_ANY = new Set(['m7u09s1p09', 'm8u06s1n07', 'm8u06s1n17']);   // "any N of M" by design: the prompt names no N parts (rule 11 asks need = N only when it does)
WRONG3['stage7-unit08'] = ['8.1', '8.2', '8.3', '8.4'];   // Batch 3 wave C, Science A (a lesson is added when its rewrite is done)
WRONG3['stage7-unit07'] = ['7.1', '7.2', '7.3', '7.4'];   // Batch 3 wave C, Science B (a lesson is added when its rewrite is done)
WRONG3['stage7-unit09'] = ['9.1', '9.2', '9.3', '9.4'];   // Batch 3 wave C, Science B, Unit 9 (a lesson is added when its rewrite is done)
WRONG3['stage18-unit12'] = ['12.1', '12.2', '12.3']; WRONG3['stage18-unit13'] = ['13.1', '13.2'];   // Batch 4, Maths B (a lesson is added when its rewrite is done)
WRONG3['stage18-unit14'] = ['14.1', '14.2', '14.3', '14.4', '14.5', '14.6'];   // Batch 4, Maths B unit 14 (a lesson is added when its rewrite is done)
WRONG3['stage18-unit15'] = ['15.1', '15.2', '15.3', '15.4'];   // Batch 4, Maths B unit 15 (a lesson is added when its rewrite is done)
WRONG3['stage8-unit09'] = ['9.1', '9.2', '9.3', '9.4', '9.5'];   // Batch 4, Science A (a lesson is added when its rewrite is done)
WRONG3['stage8-unit10'] = ['10.1', '10.2', '10.3', '10.4', '10.5'];   // Batch 4, Science A, Unit 10 (a lesson is added when its rewrite is done)
WRONG3['stage17-unit11'] = ['11.1', '11.2', '11.3', '11.4']; WRONG3['stage17-unit12'] = ['12.1', '12.2', '12.3'];   // Batch 3 wave C, Maths A (a lesson is added when its rewrite is done)
WRONG3['stage17-unit13'] = ['13.1', '13.2', '13.3']; WRONG3['stage17-unit14'] = ['14.1', '14.2', '14.3', '14.4', '14.5', '14.6'];   // Batch 4, Maths A (a lesson is added when its rewrite is done)
WRONG3['stage17-unit15'] = ['15.1', '15.2', '15.3', '15.4', '15.5'];   // Batch 4, Maths A unit 15 (a lesson is added when its rewrite is done)
for (const [u, l] of Object.entries(WRONG3)) WRONG_REQ[u] = [...(WRONG_REQ[u] || []), ...l];
Object.assign(WRONG_REQ, { 'stage8-unit06': ['6.1', '6.2', '6.3', '6.4'], 'stage8-unit07': ['7.1', '7.2'], 'stage8-unit08': ['8.1', '8.2', '8.3', '8.4'] });   // Batch 3 wave A, Science A (a lesson is added when its rewrite is done)
// shortcut: QA 2b wrote a keyword-reusing wrong answer for these too, but it scored full and no safe sentence-level tightening passed the marker cases;
// each needs a hand rubric fix (list in content/private/align/qa-batch2b.md). Remove an id once its rubric is fixed and a wrong answer is stored.
const KNOWN_WRONG = new Set('m7u01s2p09 m7u01s4r08 m7u01s5r08 m7u01s5n14 m7u01s5n16 m7u02s1a04 m7u02s2a04 m7u02s6p06 m7u02s6n09 m7u02s6a03 m8u11s1p04 m8u11s1n12 m8u11s2n14 m8u11s2n19 m8u11s3p06 m9u04s2a03 u2s1r6 u2s1n06 u2s1n13 u2s1n19 u2s1a1 u2s2r7 u2s2n04 u2s4n19 u2s6r6 s8u01s1n03 s8u01s1n06 s8u01s1n07 s8u01s1a01 s8u01s1a04 s8u01s1n20 s8u01s2r04 s8u01s2n03 s8u01s2n08 s8u01s2n12 s8u01s2n14 s8u01s2a01 s8u01s3n07 s8u01s3n14 s8u01s3n17 s8u01s3a01 s8u02s1r05 s8u02s1n13 s8u02s1a01 s8u02s2r04 s8u02s2n16 s9u08s1a01 s9u08s2a01 s9u08s3a01'.split(' '));   // Batch 2 wave A; wave B Maths A and Science A wrote their own; add lessons as their QA writes wrong answers
const wrongFull = q => (q.wrong || []).filter(w => G.grade(q, w).ok);
const figCount = q => q.fig && q.fig.kind === 'bars' && ['M', 'H', 'C'].includes(q.lvl) && /[⁰¹²³⁴⁵⁶⁷⁸⁹ᵃᵇᵐⁿˣ]|\^|\bpowers?\b|\bind(ex|ices)\b/i.test(q.prompt || '')
  && (q.fig.rows || []).some(r => (r.segs || []).some((g, i, a) => g.t !== '?' && a.findIndex(h => h.t === g.t) !== i));
const KNOWN = new Set();   // m7u02s1a02 (area model showed 2(x + 1) = 2x + 2) fixed in Batch 2: picture removed
const KNOWN_TOL = new Set();   // m7u04s1r08 now tol 0 + accept 3.41…3.49 (QA Batch 2a)
const tolBetween = q => q.type === 'num' && q.tol > 0 && /\bbetween\s+[−-]?\d[\d.]*\s+and\s+[−-]?\d/i.test(q.prompt || '') && !/\b(estimate|nearest|round|correct to)\b/i.test(q.prompt || '');
const KNOWN_BRAND = new Set();   // stage9-unit04.json fixed in Batch 2 (lead commit 40ab6008), checked again in wave B
const KNOWN_NM = new Set(fs.readdirSync(ROOT + 'web/content').filter(f => /^stage(7|8|9)-unit\d+\.json$/.test(f) && G.grade({ type: 'num', answer: 1, unit: 'Nm', units: ['Nm'], tol: 0, prompt: '' }, { v: '1 N m' }).frac < 1));   // shortcut: MARKING-NM-01 is a grade-core alias gap (A1's file); this set is every Science unit while the gap exists and empty once it is fixed
const KNOWN_TONNE = new Set();   // u8s4a3 removed by QA 3c: it is in reserve and grade-core accepts "… t" and "… tonnes" (350c2707)
const norm = s => String(s).replace(/[−–]/g, '-').replace(/(\d) (?=\d{3}\b)/g, '$1');
const tok = (s, v) => new RegExp('(^|[^\\d.])' + String(v).replace('.', '\\.').replace('-', '-?') + '(?![\\d.]*\\d)').test(norm(s));
const strs = (v, o = []) => { if (typeof v === 'string') o.push(v); else if (Array.isArray(v)) v.forEach(x => strs(x, o)); else if (v && typeof v === 'object') for (const [k, x] of Object.entries(v)) if (!['kind', 'src', 'f'].includes(k)) strs(x, o); return o; };
const PRON = new Set(['it', 'they', 'them', 'this', 'that', 'he', 'she']);
function figShowsAnswer(q) {
  const f = q.fig; if (!f || f.kind === 'venn' || !['M', 'H', 'C'].includes(q.lvl)) return null;   // venn: the prime factors are the data
  const fig = norm(strs(f).join(' | ').replace(/#[0-9a-f]{3,8}\b/gi, ' ')), pr = norm(q.prompt), bars = (f.kind === 'barchart' && f.values || []).map(Number);   // a colour (#F2C9A0) is no number; the value printed with its bar is data
  if (f.move && /☐/.test(q.prompt) && /\d+ places?/.test(f.move.text || '')) return 'move text gives the places for ☐';
  if (q.type === 'num' && typeof q.answer === 'number' && !tok(pr, q.answer)) {
    if (tok(fig, q.answer)) return `answer ${q.answer} printed in the figure`;
    if (new RegExp('(^|[^\\d])' + q.answer + '\\s*[²³]').test(fig)) return `figure labels ${q.answer}²/³`;
    // QA-B3-NUMLINE: a numline's dots and hop starts are numbers, not text, so the check above missed m7u09s1a02 (hops from 12 = the answer)
    const nl = []; JSON.stringify(f, (k, v) => { if (v && v.kind === 'numline') nl.push(...(v.marks || []), ...(v.hops || []).map(h => h.from), ...(v.mark != null ? [v.mark] : [])); return v; });
    if (nl.some(v => Math.abs(v - q.answer) < 1e-9)) return `numline dot or hop start at the answer ${q.answer}`;
  }
  if (q.type === 'mcq') { const o = (q.options || []).find(o => o.ok), n = o && norm(o.t).match(/-?\d+(\.\d+)?/g);
    if (n && n.every(x => tok(fig, x) && !tok(pr, x) && !bars.includes(+x))) return 'every number of the correct option is in the figure'; }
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
// SCI-DISTIL-01 (Science 7–9): simple distillation of two liquids never gives one pure liquid and then the other (s8u05s2n02, review CD-3644B43D)
const DISTIL = /\b(ethanol|alcohol)\b[^.]{0,40}\b(boils|evaporates|comes off|collects)\b[^.]{0,10}\bfirst\b|\bwater (follows|comes (off|over) (next|second|after))|\bpure (ethanol|alcohol) (collects|comes off|distils)/i;
const distil = q => DISTIL.test(strs(q).join(' | '));
// QA-B3C-NUMCOPY (files in NUMCOPY): a Practice item whose prompt has the same 2+ numbers ≥ 10 as a unit test item copies it in another format
// (S7 9.2 Core r7 '12 g carbon + 32 g oxygen' = unit test B q23 as num). shortcut: whole course gives 18 hits to read by hand, so only listed units; add a unit once its hits are read
const NUMCOPY = new Set(['stage7-unit09.json', 'stage7-unit10.json']);
NUMCOPY.add('stage8-unit10.json');   // Batch 4, Science A: hits read
WRONG3['stage7-unit10'] = ['10.1', '10.2', '10.3', '10.4'];   // Batch 4, Science B, Unit 10 (a lesson is added when its rewrite is done)
NUMCOPY.add('stage7-unit11.json'); WRONG3['stage7-unit11'] = ['11.1', '11.2', '11.3', '11.4'];   // Batch 4, Science B, Unit 11 (a lesson is added when its rewrite is done)
NUMCOPY.add('stage17-unit16.json'); WRONG3['stage17-unit16'] = ["16.1", "16.2", "16.3", "16.4", "16.5", "16.6"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage18-unit16.json'); WRONG3['stage18-unit16'] = ["16.1", "16.2", "16.3", "16.4", "16.5", "16.6"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage7-unit12.json'); WRONG3['stage7-unit12'] = ["12.1", "12.2", "12.3", "12.4"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage8-unit11.json'); WRONG3['stage8-unit11'] = ["11.1", "11.2", "11.3"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage8-unit12.json'); WRONG3['stage8-unit12'] = ["12.1", "12.2", "12.3"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage7-unit13.json'); WRONG3['stage7-unit13'] = ["13.1", "13.2", "13.3", "13.4"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage7-unit14.json'); WRONG3['stage7-unit14'] = ["14.1", "14.2", "14.3", "14.4"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage8-unit13.json'); WRONG3['stage8-unit13'] = ["13.1", "13.2"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage8-unit14.json'); WRONG3['stage8-unit14'] = ["14.1", "14.2", "14.3"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage9-unit03.json'); WRONG3['stage9-unit03'] = ["3.1", "3.2", "3.3", "3.4", "3.5"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage9-unit05.json'); WRONG3['stage9-unit05'] = ["5.1", "5.2", "5.3", "5.4"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage9-unit07.json'); WRONG3['stage9-unit07'] = ["7.1", "7.2"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage9-unit09.json'); WRONG3['stage9-unit09'] = ["9.1", "9.2", "9.3"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage9-unit10.json'); WRONG3['stage9-unit10'] = ["10.1", "10.2", "10.3", "10.4", "10.5"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage9-unit11.json'); WRONG3['stage9-unit11'] = ["11.1", "11.2", "11.4"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage9-unit12.json'); WRONG3['stage9-unit12'] = ["12.1", "12.2", "12.3", "12.4", "12.5"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage9-unit13.json'); WRONG3['stage9-unit13'] = ["13.1", "13.2", "13.3", "13.4"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage9-unit14.json'); WRONG3['stage9-unit14'] = ["14.1", "14.2", "14.3"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit09.json'); WRONG3['stage19-unit09'] = ["9.1", "9.2", "9.3"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit10.json'); WRONG3['stage19-unit10'] = ["10.1", "10.2", "10.3", "10.4"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit11.json'); WRONG3['stage19-unit11'] = ["11.1", "11.2"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit12.json'); WRONG3['stage19-unit12'] = ["12.1", "12.2", "12.3", "12.4"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit13.json'); WRONG3['stage19-unit13'] = ["13.1", "13.2", "13.3", "13.4"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit14.json'); WRONG3['stage19-unit14'] = ["14.1", "14.2", "14.3"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit15.json'); WRONG3['stage19-unit15'] = ["15.1", "15.2", "15.3", "15.4", "15.5"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit03.json'); WRONG3['stage19-unit03'] = ["3.1", "3.2", "3.3", "3.4"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit05.json'); WRONG3['stage19-unit05'] = ["5.1", "5.2", "5.3", "5.4", "5.5"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit06.json'); WRONG3['stage19-unit06'] = ["6.1", "6.2"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit07.json'); WRONG3['stage19-unit07'] = ["7.1", "7.2", "7.3"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit08.json'); WRONG3['stage19-unit08'] = ["8.1", "8.2", "8.3", "8.4", "8.5"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit01.json'); WRONG3['stage19-unit01'] = ["1.1", "1.2", "1.3"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
NUMCOPY.add('stage19-unit02.json'); WRONG3['stage19-unit02'] = ["2.1", "2.2", "2.3", "2.4", "2.5", "2.6"];   // Claude lane (21 Dec): hits read, a lesson is added when its rewrite is done
// QA-B4-NUMCOPY-SMALL: numbers below 10 count too (S7 10.3 Core r6 '5 kg bag, 9.8 N per kg' = unit test B q25); only 0, 1, 10 and 100 are too common to count
const bigNums = s => [...new Set(String(s || '').match(/\d+(?:\.\d+)?/g) || [])].filter(x => !['0', '1', '10', '100'].includes(x)).sort().join(' ');
const numCopy = (q, tests) => { const k = bigNums(q.prompt); return k.includes(' ') ? (tests.find(t => bigNums(t.prompt + ' ' + (t.ctx || '')) === k) || {}).id : undefined; };
// QA-B4-NUMCOPY-ROWS: a test's numbers ≥ 10 (prompt, ctx, chart values; 2+ of them) all reappear in a Practice item's prompt, table rows or answer
// (S7 11.3 Core r1 table 15/80/90 % = A q09 chart; r7 '200 J … 90%' → 180 J = A q12 '200 kJ … 180 kJ'). Small numbers skipped: 'tubes 1, 2 and 3' is not a copy
const n10 = s => bigNums(s).split(' ').filter(x => x && +x >= 10);
const numCopyRows = (q, tests) => { const a = new Set(n10([q.prompt, JSON.stringify(q.rows || ''), q.answer ?? ''].join(' ')));
  return (tests.find(t => { const b = n10([t.prompt, t.ctx || '', JSON.stringify((t.fig && t.fig.values) || '')].join(' ')); return b.length >= 2 && b.every(x => a.has(x)); }) || {}).id; };
// MARKING-KWB-01: \b just before a symbol (÷ × % / + = …) needs a word character on its left, so after a space it never matches (S7 11.4 p23 '\b(?:halv\w*|÷\s*2)' refused "speed × time ÷ 2")
const kwB = q => (q.rubric || []).flatMap(p => p.kw || []).find(k => /\\b[÷×%+\-−\/=<>]/.test(k) || /\\b\(\?:(?:[^()|]*\|)*[÷×%\/]/.test(k));
// DOC-MS-01: a 2+ mark Science item (not explain/para) needs a rubric or tagged steps, or its mark scheme prints no rows (s8u14s1r03, check_docs.py)
const msRows = q => !(+q.pts >= 2) || ['explain', 'para'].includes(q.type) || (q.rubric || []).length > 0 || /\([MABC]\d\)/.test(String(q.reason || '') + [].concat(q.model || []).join(' '));
const bad = [];
for (const f of fs.readdirSync(ROOT + 'web/content').filter(f => /^stage(7|8|9|17|18|19)-unit\d+\.json$/.test(f))) {
  const raw = fs.readFileSync(ROOT + 'web/content/' + f, 'utf8'), U = JSON.parse(raw);
  // QA-B2-BRAND: the Atomic → Camday rename turned "Atomic number" into "Camday number" (whole file: tests, mind map too)
  if (/Camday (number|mass)/.test(raw) && !KNOWN_BRAND.has(f)) bad.push(`${f} QA-B2-BRAND: "Camday number" (the rename hit "Atomic number")`);
  if (/^stage1[789]-/.test(f)) for (const q of supPlain(U)) bad.push(`${f} ${q.id} MARKING-SUP-01: plain accept with a superscript digit`);
  if (/^stage1[789]-/.test(f)) for (const q of nePlain(U)) bad.push(`${f} ${q.id} MARKING-NE-01: plain accept with "!" (normText drops it: "!=" took "=")`);
  const unit = f.slice(0, -5);
  for (const s of U.sections) for (const p of [...POOLS, 'reserve']) for (const q of s[p] || []) {
    if (/^stage[789]-/.test(f) && distil(q)) bad.push(`${f} ${q.id} SCI-DISTIL-01: a liquid mixture distilled as if into pure liquids in turn`);
    for (const w of wrongFull(q)) bad.push(`${f} ${q.id} QA-B2-WRONG: known-wrong answer scores full: "${w.slice(0, 80)}"`);
    if (kwB(q)) bad.push(`${f} ${q.id} MARKING-KWB-01: \\b before a symbol never matches after a space: "${kwB(q).slice(0, 60)}"`);
    // MARKING-NM-01: the lessons write "N m", the unit field "Nm"; grade-core gives half for "3 N m" / "3 newton metres" on unit Nm (no alias). Known for every moment item until A1 adds the alias, then KNOWN_NM empties
    if (q.type === 'num' && /^n ?m$/i.test(q.unit || '') && !KNOWN_NM.has(f) && !['Nm', 'N m', 'newton metres'].every(w => G.grade(q, { v: `${q.answer} ${w}` }).ok)) bad.push(`${f} ${q.id} MARKING-NM-01: "${q.answer} Nm", "N m" and "newton metres" are not all accepted`);
    // MARKING-TONNE-01: grade-core has no t/tonnes alias, so "450 tonnes" got half on unit t (s8u06s1n05 now uses ×); clears itself once the alias exists
    if (q.type === 'num' && /^(t|tonnes?)$/i.test(q.unit || '') && !KNOWN_TONNE.has(q.id) && !['t', 'tonnes'].every(w => G.grade(q, { v: `${q.answer} ${w}` }).ok)) bad.push(`${f} ${q.id} MARKING-TONNE-01: "${q.answer} t" and "${q.answer} tonnes" are not both accepted`);
    if ((WRONG_REQ[unit] || []).includes(s.id) && POOLS.includes(p) && ['explain', 'para'].includes(q.type) && !(q.wrong || []).length && !KNOWN_WRONG.has(q.id)) bad.push(`${f} ${q.id} QA-B2-WRONG: explain/para without a wrong answer`);
    if ((WRONG3[unit] || []).includes(s.id) && POOLS.includes(p) && ['explain', 'para'].includes(q.type) && ((q.wrong || []).length < 3 || (q.need < q.rubric.length && !NEED_ANY.has(q.id)))) bad.push(`${f} ${q.id} QA-B3-WRONG3: fewer than 3 wrong answers or need < points (batch-rules 11)`); }
  for (const s of U.sections) { if (!(s.prac || []).some(q => q.lvl)) continue;
    const seen = new Map(); for (const p of [...POOLS, 'ext']) for (const q of s[p] || []) { const sh = String(q.prompt || q.q || '').replace(/\s+/g, ' ').trim().toLowerCase().replace(/[−-]?\d+(?:[.,]\d+)?/g, '#');   // a sign change is a number swap too
      const o = seen.get(sh); if (o && (o.lvl !== 'E' || q.lvl !== 'E')) bad.push(`${f} ${q.id} QA-B1-REPEAT: number-only repeat of ${o.id}`); else if (!o) seen.set(sh, q); }   // Easy may repeat a skill with new numbers
    for (const p of POOLS) for (const q of s[p] || []) { if (KNOWN.has(q.id)) continue;
      const fa = figShowsAnswer(q); if (fa) bad.push(`${f} ${q.id} QA-B1-FIG: ${fa}`);
      if (capShape(q)) bad.push(`${f} ${q.id} QA-B3B-SHAPECAP: ${capShape(q)}`);
      if (figStale(q)) bad.push(`${f} ${q.id} QA-B3C-FIGSTALE: ${figStale(q)}`);
      if (dnlStale(q)) bad.push(`${f} ${q.id} QA-B4A-DNLSTALE: ${dnlStale(q)}`);
      if (figLabelAns(q)) bad.push(`${f} ${q.id} QA-B4A-FIGLABEL: ${figLabelAns(q)}`);
      if (figCount(q)) bad.push(`${f} ${q.id} QA-B2-FIGCOUNT: bars of repeated factors give the index away`);
      if (mixedNum(q)) bad.push(`${f} ${q.id} MARKING-MIXED-01: num "as a mixed number / improper fraction" accepts the question's own number`);
      const tc = testCopy(q, [...(U.tests?.A || []), ...(U.tests?.B || [])]); if (tc) bad.push(`${f} ${q.id} QA-B3A-TESTCOPY: copies unit test item ${tc}`);
      const nc = NUMCOPY.has(f) && numCopy(q, [...(U.tests?.A || []), ...(U.tests?.B || [])]); if (nc) bad.push(`${f} ${q.id} QA-B3C-NUMCOPY: same numbers (≥ 10) as unit test item ${nc}`);
      const nr = NUMCOPY.has(f) && numCopyRows(q, [...(U.tests?.A || []), ...(U.tests?.B || [])]); if (nr) bad.push(`${f} ${q.id} QA-B4-NUMCOPY-ROWS: a unit test item's numbers (${nr}) reappear in the prompt, table or answer`);
      if (/^stage1[789]-/.test(f) && !KNOWN_ANSREASON.has(q.id) && !ansReason(q)) bad.push(`${f} ${q.id} QA-B4-ANSREASON: answer ${q.answer} is not in the worked solution`);
      if (pctX(q)) bad.push(`${f} ${q.id} MARKING-PCT-01: percentage answer with unit × (typed "42%" gets half)`);
      if (lineEq(q)) bad.push(`${f} ${q.id} MARKING-LINEEQ-01: short line answer "${q.accept[0]}" also takes the other letter (use mcq)`);
      if (/^stage[789]-/.test(f) && p !== 'reserve' && !msRows(q)) bad.push(`${f} ${q.id} DOC-MS-01: ${q.pts}-mark Science item with no rubric and no (M1)/(A1)/(B1) step tags`);
      if (!ownData(q)) bad.push(`${f} ${q.id} QA-CD-TABLE: "your table/graph" without its own data (prints alone without it)`);
      if (q.origin === 'CREATE_NEW' && !q.src) bad.push(`${f} ${q.id} QA-B1-SRC: CREATE_NEW without src`);
      if (tolBetween(q) && !KNOWN_TOL.has(q.id)) bad.push(`${f} ${q.id} MARKING-TOL-01: "between" answer with tol ${q.tol} (accepts the limits)`);
      const od = q.type === 'order' && orderDup(q.items || []); if (od) bad.push(`${f} ${q.id} QA-B1-ORDER: "${od[0]}" / "${od[1]}"`); } }
}
// self-checks: each rule catches the Batch 1 case it was written for
const self = [figShowsAnswer({ lvl: 'H', type: 'num', answer: 23, prompt: 'Find the smallest n with n² > 500.', fig: { kind: 'numline', ticks: [[529, '23² = ?']] } }),
  figShowsAnswer({ lvl: 'M', type: 'num', answer: 1000, prompt: '48 ÷ ☐ = 0.048', fig: { kind: 'pvchart', move: { text: '÷ ☐: the digits move 3 places right' } } }),
  orderDup(['A vein brings blood back to the heart', 'The left side pumps it', 'A vein brings it back to the heart'])].every(Boolean)
  && !orderDup(['The right side of the heart pumps it', 'The left side of the heart pumps it'])
  && !figShowsAnswer({ lvl: 'E', type: 'num', answer: 6, prompt: 'Which integer is closest to √40?', fig: { kind: 'numline', ticks: [[36, '36 = 6²']] } })
  && !!figShowsAnswer({ lvl: 'M', type: 'num', answer: 12, prompt: "The rule is 'add 5'. The 6th term is 37. What is the 1st term?", fig: { kind: 'numline', marks: [37], hops: [{ from: 12, by: 5, n: 5 }] } })
  && supPlain({ q: { type: 'short', accept: ['3^8', '3⁸'] } }).length === 1 && !supPlain({ type: 'short', accept: ['3^8', '/^3\\s*(?:\\^8|⁸)$/'] }).length
  && tolBetween({ type: 'num', tol: 0.045, answer: -0.65, prompt: 'Write a number between −0.6 and −0.7 with 2 d.p.' }) && !tolBetween({ type: 'num', tol: 0, answer: -0.65, prompt: 'Write a number between −0.6 and −0.7 with 2 d.p.' })
  && nePlain({ type: 'short', accept: ['≠', '!='] }).length === 1 && !nePlain({ type: 'short', accept: ['≠', '/^\\s*!=\\s*$/'] }).length
  && figCount({ lvl: 'H', prompt: 'Write 8 × 2⁵ as a single power of 2.', fig: { kind: 'bars', rows: [{ label: '8', segs: [{ t: '2' }, { t: '2' }, { t: '2' }] }] } })
  && !figCount({ lvl: 'E', prompt: 'Simplify 3² × 3⁶.', fig: { kind: 'bars', rows: [{ segs: [{ t: '3' }, { t: '3' }] }] } })
  && mixedNum({ type: 'num', prompt: 'Write 4 3/5 as an improper fraction.' }) && !mixedNum({ type: 'short', prompt: 'Write the mixed number 4 3/5 as an improper fraction.' })
  && testCopy({ prompt: 'What is a virus particle made of?', options: [{ t: 'A nucleus, cytoplasm and cell membrane' }, { t: 'Many cells joined together' }, { t: 'Genetic material inside a protein coat' }, { t: 'Chloroplasts' }] },
    [{ id: 'T', prompt: 'What is a virus made of?', options: [{ t: 'A nucleus, cytoplasm and cell membrane' }, { t: 'A cell wall and chloroplasts' }, { t: 'Genetic material inside a protein coat' }, { t: 'Many cells joined together' }] }]) === 'T'
  && !testCopy({ prompt: 'Which is the word equation for photosynthesis?', options: [{ t: 'carbon dioxide + water → glucose + oxygen' }, { t: 'glucose + oxygen → carbon dioxide + water' }, { t: 'oxygen + water → glucose + carbon dioxide' }] },
    [{ id: 'T', prompt: 'A student summarises what happens inside a chloroplast in sunlight. Which summary is right?', options: [{ t: 'carbon dioxide + water → glucose + oxygen' }, { t: 'glucose + oxygen → carbon dioxide + water' }, { t: 'oxygen + water → glucose + carbon dioxide' }] }])
  && !!figStale({ prompt: 'Find the inverse of y = (x + 6)/2.', fig: { kind: 'machine', inp: 'x', ops: ['× 3', '− 5'], out: 'y' } }) && !figStale({ prompt: 'Find the inverse of y = (x + 6)/2.', fig: { kind: 'machine', inp: 'x', ops: ['+ 6', '÷ 2'], out: 'y' } })
  && !!figStale({ prompt: 'A shop multiplies every price by 0.93. What percentage is taken off?', fig: { kind: 'bars', rows: [{ segs: [{ t: '93% = ?' }, { t: '−7%' }] }] } })
  && !!dnlStale({ prompt: 'A town map has scale 1 : 10 000. The high street is 8 cm long on the map. How long is the real street in metres?', fig: { kind: 'dnl', top: [[1, '1 cm'], [4, '4 cm']], bot: [[1, '25 000 cm'], [4, '?']] } })
  && !dnlStale({ prompt: 'A town map has scale 1 : 10 000. The high street is 8 cm long on the map. How long is the real street in metres?', fig: { kind: 'dnl', top: [[1, '1 cm'], [8, '8 cm']], bot: [[1, '10 000 cm'], [8, '?']] } })
  && !!figLabelAns({ type: 'num', answer: 3, prompt: 'A wall is 6 m long. How long is it on a plan drawn at 1 : 200?', fig: { kind: 'dnl', top: [[1, '1 cm'], [3, '3 cm']], bot: [[1, '200 cm'], [3, '?']] } })
  && !figLabelAns({ type: 'num', answer: 3, prompt: 'A wall is 6 m long. How long is it on a plan drawn at 1 : 200?', fig: { kind: 'dnl', top: [[1, '1 cm'], [3, '?']], bot: [[1, '200 cm'], [3, '600 cm']] } })
  && !!figLabelAns({ type: 'mcq', prompt: 'After a half turn about (0, 0), the image of point P is (2, −1). Where was P?', options: [{ t: '(−2, 1)', ok: true }], fig: { kind: 'coord', points: [{ x: -2, y: 1, l: '(−2, 1)' }] } })
  && !figLabelAns({ type: 'mcq', prompt: 'After a half turn about (0, 0), the image of point P is (2, −1). Where was P?', options: [{ t: '(−2, 1)', ok: true }], fig: { kind: 'coord', points: [{ x: 2, y: -1, l: 'image (2, −1)' }] } })
  && capShape({ fig: { kind: 'row', items: [{ kind: 'shape', pts: [[0, 0], [4, 0], [5.5, 3], [1.5, 3]] }], caps: ['rhombus'] } }) && !capShape({ fig: { kind: 'row', items: [{ kind: 'shape', pts: [[0, 0], [4, 0], [6.4, 3.2], [2.4, 3.2]] }], caps: ['rhombus'] } })
  && numCopy({ prompt: '12 g of carbon reacts with 32 g of oxygen. Mass of carbon dioxide?' }, [{ id: 'T', prompt: 'When 12 g of carbon burns completely with 32 g of oxygen, what mass of carbon dioxide forms?' }]) === 'T'
  && !numCopy({ prompt: 'A sealed flask holds 6 g of carbon and 16 g of oxygen.' }, [{ id: 'T', prompt: 'When 12 g of carbon burns completely with 32 g of oxygen, what mass of carbon dioxide forms?' }])
  && numCopy({ prompt: 'On Earth, 1 kg weighs about 9.8 N. Weight of a 5 kg bag?' }, [{ id: 'T', prompt: 'A bag of rice has a mass of 5 kg. What would it weigh on Earth? (g = 9.8 N/kg)' }]) === 'T'
  && !ansReason({ type: 'num', answer: 3.85, reason: 'Step 3 (A1): 20 16/20 − 16 5/20 = 4 11/20.' }) && ansReason({ type: 'num', answer: 4.55, reason: 'Step 3 (A1): 20 16/20 − 16 5/20 = 4 11/20.' })
  && !msRows({ type: 'table', pts: 2, reason: 'Step 1: 10 × 9.5 = 95. Step 2: 30 × 9.5 = 285.' }) && msRows({ type: 'table', pts: 2, reason: 'Step 1 (B1): 95. Step 2 (B1): 285.' })
  && pctX({ type: 'num', unit: '×', prompt: 'Write 0.42 as a percentage.' }) && !pctX({ type: 'num', unit: '%', prompt: 'Write 0.42 as a percentage.' })
  && !ownData({ prompt: 'Use your table. Why are root hair cells long and thin?' }) && ownData({ prompt: 'The table compares two shapes.', data: { head: [], rows: [] } })
  && wrongFull({ type: 'explain', need: 2, rubric: [{ kw: ['support|training'] }, { kw: ['21|15'] }], wrong: ['His time went from 21 s to 15 s but the results do not support it.'] }).length === 1
  && distil({ reason: 'Step 2: ethanol boils first, its vapour cools in the condenser. Step 3: water follows only at a higher temperature.' })
  && !distil({ reason: 'Ethanol evaporates more easily, so the first liquid is richer in ethanol but not pure.' })
  && !wrongFull({ type: 'explain', need: 2, rubric: [{ kw: ['^(?![\\s\\S]*not support)[\\s\\S]*support'] }, { kw: ['21|15'] }], wrong: ['His time went from 21 s to 15 s but the results do not support it.'] }).length
  && !!kwB({ rubric: [{ kw: ['\\b(?:halv\\w*|÷\\s*2)\\b'] }] }) && !!kwB({ rubric: [{ kw: ['\\b÷'] }] }) && !kwB({ rubric: [{ kw: ['(?:\\bhalv\\w*|÷\\s*2\\b)', '\\btime\\s*÷\\s*speed\\b'] }] })
  && numCopyRows({ prompt: 'A lamp is given 200 J. It is 90% efficient. How much light energy?', answer: 180 }, [{ id: 'T', prompt: 'How much energy is wasted?', ctx: 'A kettle uses 200 kJ to boil some water. 180 kJ goes into the water.' }]) === 'T'
  && numCopyRows({ prompt: 'Complete.', rows: [['Tungsten', '15', { ans: 85 }], ['Fluorescent', '80', { ans: 20 }], ['LED', '90', { ans: 10 }]] }, [{ id: 'T', prompt: 'Waste?', fig: { values: [15, 80, 90] } }]) === 'T'
  && !numCopyRows({ prompt: 'Before a reaction there are 4 hydrogen atoms and 2 oxygen atoms; the drawing shows 3.' }, [{ id: 'T', prompt: 'What do tubes 1, 2 and 3 show together?' }]);
bad.forEach(b => console.log('✗', b));
if (KNOWN_NM.size) console.log('note: MARKING-NM-01 open: grade-core gives half for "N m" / "newton metres" on unit Nm (A1: add the UNITW alias)');
console.log(`aligned-lesson QA checks: ${bad.length} problems, self-check ${self ? 'ok' : 'FAILED'}`);
process.exit(bad.length || !self ? 1 : 0);
