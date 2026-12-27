// node tools/pc_lint.mjs <prefix> [--all-stages]   e.g. sci7, mat7, sci9; Checkpoint papers: cp6-mat, cp9-sci
// Cheap checks that cost an agent many tokens in Stage 8 (see docs/camday-knowledge/experience/mistakes.jsonl):
//   STAGE    words from a later stage in a lead, prompt or model (stage-limits.json) – a warning for QA to judge
//   PATTERN  marking regexes that break on decimals ("[^.]{" stops at 1.5) or block "X is right that…, but…"
//   NUMFORM  a number answer that scores 0 when typed as a sentence or after its working – a right answer marked wrong
//   CONTEXT  two questions in different papers sharing rare content words (same setting) – compared across all stages
// Prints one line per finding; exit code 1 only for PATTERN problems (a right model answer fails its own pattern).
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { expand } from './pc_points.mjs';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'), require = createRequire(import.meta.url);
const PC = require(path.join(ROOT, 'shared/paper-core.js')), DIR = path.join(ROOT, 'content/private/pc2/papers');
const LIMITS = JSON.parse(fs.readFileSync(path.join(ROOT, 'docs/camday-knowledge/standards/stage-limits.json'), 'utf8'));
// data-type words (categorical, discrete, continuous) are task words, not a setting
const STOP = new Set('about above after again against along also among another answer because before being below between both cannot could different during each every explain first from given graph table their there these they this those three through under until using value values which while whole would write learner student shows show uses using makes made other where when what with your into than then them same some such most more less many much only over very just like used does done each have having must should still will were been here here.s categorical discrete continuous'.split(' '));

export function words(t) { return new Set(String(t || '').toLowerCase().replace(/[^a-z\s-]/g, ' ').split(/[\s-]+/).filter(w => w.length >= 5 && !STOP.has(w))); }
const toRe = s => { const m = String(s).match(/^\/([\s\S]*)\/([a-z]*)$/); try { return m ? new RegExp(m[1], m[2]) : new RegExp(s, 'i'); } catch { return null; } };
// a plain (not regex) answer that starts with the label "A": the marker drops a leading a/an/the, so "A, D and E" also accepts "D and E" (sci7-e-p2, 22 Dec)
export const articleBug = a => /^(a|an|the)\s*(,|\s(and|or)\b|\s[b-z]\b(?!\w))/i.test(String(a).trim()) ? `"${a}" starts with the label A, which the marker drops as an article: use a /regex/ on the typed text` : null;
// a short answer that is a number must also score as a sentence or with its working: "It is 3." scored 0 in five papers (22 Dec)
const G = require(path.join(ROOT, 'shared/grade-core.js'));
export const numFormBug = it => { const n = it.type === 'short' && (it.accept || []).find(a => typeof a === 'string' && /^\s*-?(?:\d[\d ,]*\.?\d*|\.\d+)\s*$/.test(a)); if (!n) return null;
  const bad = ['7 + 1 = %s', 'It is %s.'].map(t => t.replace('%s', n.trim())).filter(t => !G.grade(it, t).ok); return bad.length ? `the answer ${n.trim()} scores 0 when typed as "${bad.join('" or "')}": widen the /pattern/` : null; };
export function patternBugs(re, model = '', explain = true) {
  const out = [], s = String(re), r = toRe(s), flat = String(model).replace(/(\d)\.(\d)/g, '$1$2');
  if (r && /\[\^\.\]/.test(s) && /\d\.\d/.test(model) && !r.test(model) && r.test(flat)) out.push('"[^.]" stops at the decimal point in the model answer: use (?:[^.]|\\.\\d) instead');
  // a balanced answer must still earn what the model earns; guards that name the learner ("\\b(ravi|he) (is|was) right") are probed with that name too
  const who = ((s.match(/\\b\(([a-z|]+)\)\s*\(is\|was\)/i) || [])[1] || '').split('|').find(w => w && !/^(he|she|they|friend)$/.test(w));
  const names = ['He', 'She'].concat(who ? [who[0].toUpperCase() + who.slice(1)] : []);
  // flag when every probe fails, or when the learner's own name fails although "He" passes (the guard names them)
  const okAll = t => names.some(n => r.test(t.replace('He', n))) && (!r.test(t) || names.every(n => r.test(t.replace('He', n))));
  const bal = 'He is right that it changes, but ' + model;
  if (explain && r && model && r.test(model) && !okAll(bal)) out.push('WARN blocks the balanced answer "X is right that…, but <model>" (fine only if the question demands a bare yes/no first)');
  else if (explain && r && model && r.test(model) && !okAll('He is right, but ' + model)) out.push('WARN blocks the balanced answer "X is right, but <model>" (sci7 final QA: put (?!\\s*,?\\s*but) after right)');
  // a leading lookahead without ^ is tried at every position, so it only sees the text after the match (sci9-e-p2 16a, 19 Dec)
  const body = (s.match(/^\/([\s\S]*)\/[a-z]*$/) || [, s])[1]; let k = 0;
  while (body.startsWith('(?=', k) || body.startsWith('(?!', k)) { let d = 0, i = k; for (; i < body.length; i++) { if (body[i] === '\\') { i++; continue; } if (body[i] === '(') d++; else if (body[i] === ')' && --d === 0) break; } k = i + 1; }
  if (r && k > 0 && k < body.length && !/^(\[\\s\\S\][*+]|\.[*+]|\[\^\.\][*+]|\|)/.test(body.slice(k))) out.push('ANCHOR a leading lookahead without ^ only sees the text after the match: write ^(?=…)[\\s\\S]*(…)');
  // a control character in a pattern ("\b" written in a non-raw Python string becomes a backspace) silently never matches (MARKING-018, mat9-j)
  // "can ?n.?t" needs a second n, so it never matches can't or cant (sci9-j-p1 12b draft, MARKING-022)
  if (/can \?n\.\?t/.test(s)) out.push('CANT "can ?n.?t" never matches can\'t or cant (no second n): write can.?t|cannot');
  if (/[\x00-\x08\x0b\x0c\x0e-\x1f]/.test(s)) out.push('a control character (often a backspace from "\\b" in a non-raw Python string) is in the pattern: it never matches');
  // ₂, π, ° and % are not word characters, so \b right after them (also "(π|pi)\b") fails before a space or the end (sci9-i-p1 6b; mat9-g-p2 2a, MARKING-017)
  if (/[₀-₉⁰-⁹¹²³⁺⁻π°%](\|[^()\\]*\))?\)?\]?\\b/.test(s)) out.push('a \\b straight after a subscript, superscript, π, ° or % never matches before a space or at the end of an answer: use (?!\\w)');
  // a [^.]{n} span next to a decimal anchor (0?\.36, 4\.5) breaks on any other decimal inside it: "add to 0.42 A but A1 reads 0.36" (MARKING-011)
  for (const m of body.matchAll(/\[\^\.\]\{\d*,?\d*\}/g)) {
    const after = body.slice(m.index + m[0].length); let g = after.slice(0, 12);
    if (after[0] === '(') { let d = 0, i = 0; for (; i < after.length; i++) { if (after[i] === '\\') { i++; continue; } if (after[i] === '(') d++; else if (after[i] === ')' && --d === 0) break; } g = after.slice(0, i + 1); }
    if (/\\\.\d|\d\\\./.test(g + body.slice(Math.max(0, m.index - 12), m.index))) { out.push('WARN a [^.]{n} span next to a decimal stops at any other decimal in the answer: use (?:[^.]|\\.\\d)'); break; }
  }
  // a guard on the first word ("^(?!\\W*(plastic|magnesium)\\b)") also blocks a right answer that starts by ruling that word out (MARKING-012)
  const verdict = /^(yes|no|nope|true|false|correct|right|wrong|agree|i)$/;
  let j = body[0] === '^' ? 1 : 0; const j0 = j;   // the run of lookaheads right after ^: only there does (?!\W*word) test the first word
  while (body.startsWith('(?=', j) || body.startsWith('(?!', j)) { let d = 0, i = j; for (; i < body.length; i++) { if (body[i] === '\\') { i++; continue; } if (body[i] === '(') d++; else if (body[i] === ')' && --d === 0) break; } j = i + 1; }
  const firsts = [...body.slice(j0, j).matchAll(/\(\?!\\[Ws]\*(?:\(the \)\?)?(?:\(([a-z|\\*]+)\)|([a-z]+))/gi)].flatMap(m => (m[1] || m[2]).split('|')).map(w => w.replace(/\\w\*/g, '')).filter(w => /^[a-z]+$/i.test(w) && !verdict.test(w));
  if (r && model && r.test(model)) { const w = firsts.find(w => !r.test(w[0].toUpperCase() + w.slice(1) + ' is not the answer. ' + model)); if (w) out.push(`WARN blocks every answer that starts with "${w}", also "${w} is not the answer, …": guard the choice (the word then because/so/./,), not the first word`); }
  return out;
}
export function contextPairs(papers, minShared = 3) {   // papers: [{id, qs: [{qn, text}]}]
  const df = new Map(); papers.forEach(p => { const seen = new Set(); p.qs.forEach(q => words(q.text).forEach(w => seen.add(w))); seen.forEach(w => df.set(w, (df.get(w) || 0) + 1)); });
  const rare = w => (df.get(w) || 0) <= Math.max(2, Math.ceil(papers.length * 0.08)), out = [];
  const Q = papers.flatMap(p => p.qs.map(q => ({ id: p.id, qn: q.qn, w: new Set([...words(q.text)].filter(rare)) })));
  for (let i = 0; i < Q.length; i++) for (let j = i + 1; j < Q.length; j++) { if (Q[i].id === Q[j].id) continue;
    const shared = [...Q[i].w].filter(w => Q[j].w.has(w)); if (shared.length >= minShared) out.push({ a: `${Q[i].id} Q${Q[i].qn}`, b: `${Q[j].id} Q${Q[j].qn}`, shared }); }
  return out.sort((x, y) => y.shared.length - x.shared.length);
}
function load(f) { const src = fs.readFileSync(f, 'utf8'), P = PC.parse(/^paper: cp/.test(src) ? expand(src) : src), qs = new Map();
  P.items.forEach(it => { const q = qs.get(it.qn) || { qn: it.qn, text: '', model: '', pats: [] }; q.text += ' ' + (it.lead || '') + ' ' + (it.prompt || '') + ' ' + (it.cap || ''); q.model += ' ' + (it.model || '') + ' ' + (it.reason || '');
    const re = [].concat((it.accept || []).filter(a => typeof a === 'string' && a.startsWith('/')), (it.rubric || []).flatMap(r => r.kw || []), (it.blanks || []).flat().filter(a => typeof a === 'string' && a.startsWith('/')));
    re.forEach(a => q.pats.push([it.id, a, it.model || '', it.type === 'explain']));
    if (numFormBug(it)) (q.numform = q.numform || []).push(`${it.id}: ${numFormBug(it)}`);
    [].concat(it.accept || [], (it.blanks || []).flat()).filter(a => typeof a === 'string' && !a.startsWith('/') && articleBug(a)).forEach(a => (q.plain = q.plain || []).push(`${it.id}: ${articleBug(a)}`)); qs.set(it.qn, q); });
  return { id: P.id, subject: P.subject, stage: P.stage, qs: [...qs.values()] }; }

if (process.argv[1] && process.argv[1].endsWith('pc_lint.mjs')) {
  const pre = process.argv[2]; if (!pre) { console.log('usage: node tools/pc_lint.mjs <prefix e.g. sci7>'); process.exit(2); }
  const cp = pre.startsWith('cp'), dir = cp ? path.join(ROOT, 'content/private/cp/txt') : DIR, sub3 = id => id.slice(cp ? 4 : 0, cp ? 7 : 3), subj = sub3(pre), all = fs.readdirSync(dir).filter(f => f.endsWith('.paper.txt')).map(f => { try { return load(path.join(dir, f)); } catch (e) { console.log(`SKIP    ${f}: does not parse yet (${String(e.message).slice(0, 60)})`); return null; } }).filter(Boolean);   // another writer may be mid-edit
  const mine = all.filter(p => p.id.startsWith(pre)), pool = all.filter(p => sub3(p.id) === subj);   // contexts are compared across stages of one subject
  let bugs = 0;
  for (const p of mine) {
    const lim = (LIMITS[subj] || {})[String(p.stage % 10)] || [];
    p.qs.forEach(q => { lim.forEach(([re, why]) => { const m = (q.text + ' ' + q.model).match(new RegExp(re, 'i')); if (m) console.log(`STAGE   ${p.id} Q${q.qn}: "${m[0]}" (${why})`); });
      [...new Set(q.pats.flatMap(([id, a, model, ex]) => patternBugs(a, model, ex).map(b => `${id}: ${b}`)))].forEach(b => { const w = b.includes(': WARN '), an = b.includes(': ANCHOR '), ct = b.includes(': CANT '); if (!w && !an && !ct) bugs++; console.log(`${an ? 'ANCHOR ' : ct ? 'CANT   ' : w ? 'BALANCE' : 'PATTERN'} ${b.replace(': WARN ', ': ').replace(': ANCHOR ', ': ').replace(': CANT ', ': ')}`); });
      (q.numform || []).forEach(b => console.log(`NUMFORM ${b}`));
      (q.plain || []).forEach(b => { bugs++; console.log(`PATTERN ${b}`); }); });
  }
  contextPairs(pool).filter(x => x.a.startsWith(pre) || x.b.startsWith(pre)).slice(0, 40).forEach(x => console.log(`CONTEXT ${x.a} ~ ${x.b}: ${x.shared.slice(0, 6).join(', ')}`));
  console.log(`pc_lint ${pre}: ${mine.length} papers checked, ${bugs} pattern bug(s)`); process.exit(bugs ? 1 : 0);
}
