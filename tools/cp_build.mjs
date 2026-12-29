#!/usr/bin/env node
// Checkpoint papers: text (content/private/cp/txt/<id>.paper.txt, written by tools/cp_kit.py) -> body for public.pc_papers (content/private/cp/body/<id>.json; git-ignored, it holds the keys).
//   node tools/cp_build.mjs <id> …
//   node tools/cp_build.mjs --sheet <id>                 the paper without its keys, for the second reader
//   node tools/cp_build.mjs --mark <answers.json> <id>   marks the second reader's answers {"1a": "…", "2b": {"w": ["line of working"], "v": "answer"}, "3a": {"0": {"1": "row 0, column 1 of a table"}}, "4a": {"pts": [[1, 2]]}, "5a": ["order", …], "6a": ["gap 1", "gap 2"]}
// Checks: marks of the paper, pictures there, every key earns full marks and nonsense none, the learner answers of the author, maths typesets, no emoji.
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module'; import { addNear } from './pc_words.mjs'; import { expand } from './pc_points.mjs';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), DIR = path.join(ROOT, 'content/private/cp'), PC = createRequire(import.meta.url)(path.join(ROOT, 'shared/paper-core.js'));
const TEX = [ROOT, '/home/claude/atomic-checkpoint'].map(r => path.join(r, 'content/private/papers/gen/texcheck.cjs')).find(f => fs.existsSync(f)); let bad = 0;
const args = process.argv.slice(2), load = id => PC.parse(expand(fs.readFileSync(path.join(DIR, 'txt', id + '.paper.txt'), 'utf8')));
if (args[0] === '--sheet') { const P = PC.publicPaper(load(args[1])); let qn = 0; console.log(`${P.title} · ${P.minutes} minutes · ${P.max} marks\n${P.note}`);
  P.items.forEach(q => { if (q.qn !== qn) { qn = q.qn; console.log(`\n=== ${qn}`); if (q.lead) console.log(q.lead); if (q.img) console.log(`(picture ${q.img}: ${q.cap})`); }
    console.log(`(${q.part}) ${q.prompt} [${q.pts}]${q.text ? '\n    ' + q.text : ''}${q.type === 'order' ? '\n    put in order: ' + q.items.join(' | ') : ''}${q.type === 'mcq' ? '\n' + q.options.map((o, i) => `    ${'ABCDEFGH'[i]} ${o.t}`).join('\n') : ''}${q.type === 'table' ? '\n' + [q.head, ...q.rows].map(r => '    | ' + r.map(c => c && c.blank ? '____' : c).join(' | ') + ' |').join('\n') : ''}${q.type === 'graph' ? `\n    plot points: x ${q.x.label || ''} ${q.x.min} to ${q.x.max} step ${q.x.step}, y ${q.y.label || ''} ${q.y.min} to ${q.y.max} step ${q.y.step}` : ''}${q.type === 'steps' ? '\n    lines for working and an answer box' + (q.unit ? ` (${q.unit})` : '') : ''}${q.type === 'expr' ? '\n    box for algebra' + (q.lhs ? `: ${q.lhs} =` : '') : ''}`); }); process.exit(0); }
if (args[0] === '--mark') { const P = load(args[2]), A = JSON.parse(fs.readFileSync(args[1], 'utf8')), r = PC.mark(P, Object.fromEntries(P.items.map(q => [q.id, A[q.qn + q.part]])));
  P.items.forEach(q => { const got = r.per[q.id].pts || 0; if (got < q.pts) console.log(`${q.qn}${q.part} ${got}/${q.pts} · typed ${JSON.stringify(A[q.qn + q.part])?.slice(0, 200)}\n     mark scheme: ${r.scheme[q.id].answer} · ${r.scheme[q.id].model}`); }); console.log(`${P.id}: ${r.score} of ${P.max}`); process.exit(0); }
for (const id of args) {
  const errs = [], src = fs.readFileSync(path.join(DIR, 'txt', id + '.paper.txt'), 'utf8'), X = JSON.parse(fs.readFileSync(path.join(DIR, 'txt', id + '.extra.json'), 'utf8')); let P;
  try { P = PC.parse(expand(src)); if (/^English/.test(P.subject)) P = addNear(P); } catch (e) { console.log(`${id}: ${e.message}`); bad++; continue; }
  // the mark scheme says each thing once: the steps stand in the model answer, so the reason keeps only the common mistake
  P.items.forEach(q => { if (['table', 'cloze', 'order'].includes(q.type)) delete q.model; const [why, slip] = String(q.reason || '').split(/ ?Common mistake: /), same = /^\d+ marks?\b|^\d mark\(s\)/.test(why) || (q.model || '').includes(why.trim()); if (q.type !== 'para') q.reason = [same ? '' : why.trim(), slip ? 'Common mistake: ' + slip : ''].filter(Boolean).join(' '); if (!q.reason) delete q.reason; });
  if (P.max !== X.max) errs.push(`marks add up to ${P.max}, not ${X.max}`); if (/\p{Extended_Pictographic}/u.test(src)) errs.push('emoji in the paper');
  P.items.filter(q => q.img && !fs.existsSync(path.join(ROOT, 'web/media/papers', id, q.img))).forEach(q => errs.push(`missing picture ${q.img}`));
  Object.entries(X.sols || {}).forEach(([k, svg]) => { const q = P.items.find(q => q.qn + q.part === k); q ? q.solsvg = svg : errs.push(`drawing of the mark scheme for ${k}: no such part`); });
  Object.entries(PC.mark(P, {}).scheme).filter(([, x]) => /(?:→ |^)…(?:;|$)/m.test(String(x.answer || ''))).forEach(([k]) => errs.push(`${k}: the mark scheme shows "…" for a cell with a pattern: give it "show"`));
  const f = path.join(os.tmpdir(), `cp-${process.pid}-${id}.json`); fs.writeFileSync(f, JSON.stringify(P));
  try { console.log(execFileSync('node', [path.join(ROOT, 'tools/pc_keycheck.cjs'), f], { encoding: 'utf8' }).split('\n')[0]); } catch (e) { errs.push('keys: ' + String(e.stdout).split('\n')[0]); }
  if (/^Math/.test(P.subject) && TEX) try { execFileSync('node', [TEX, f], { encoding: 'utf8' }); } catch (e) { errs.push('maths: ' + String(e.stdout || e.message).trim().split('\n').slice(-4).join(' | ')); }
  fs.unlinkSync(f); let n = 0, off = 0;
  for (const [k, cs] of Object.entries(X.cases || {})) for (const [a, want] of cs) { const q = P.items.find(q => q.qn + q.part === k), got = PC.mark(P, { [q.id]: a }).per[q.id].pts; n++;
    if (want == null ? got <= 0 || got >= q.pts : got !== want) { off++; console.log('MISMATCH', k, JSON.stringify(a).slice(0, 160), 'got', got, 'want', want == null ? 'some, not all' : want); } }
  // English: learner answers stand under a part as comments:  # ok: … full marks   # 9: … nine marks   # bad: … no marks; \n is a new line, the gaps of a cloze are parted by |
  let id0 = null, qn0 = 0; src.split('\n').forEach((l, i) => { let m; if ((m = l.match(/^===\s*(\d+)/))) qn0 = m[1]; else if ((m = l.match(/^---\s*([a-z])/))) id0 = `${id}-q${qn0}${m[1]}`; else if (id0 && (m = l.match(/^#\s*(ok|bad|\d+):\s*(.+)$/))) { const q = P.items.find(x => x.id === id0), want = m[1] === 'ok' ? q.pts : m[1] === 'bad' ? 0 : Number(m[1]);
    const r = PC.mark(P, { [id0]: q.type === 'cloze' ? m[2].split('|').map(x => x.trim()) : m[2].replace(/\\n/g, '\n') }), got = r.per[id0].pts; n++; if (got !== want) { off++; console.log(`MISMATCH line ${i + 1} ${id0.slice(-3)} "${m[2].slice(0, 60)}" got ${got} want ${want}${q.type === 'para' ? ' · missed: ' + r.scheme[id0].hits.filter(h => !h[1]).map(h => h[0]).join('; ') : ''}`); } } });
  if (off) errs.push(`${off} of ${n} learner answers are marked differently from what you said`);
  const KEYS = new Set(['solsvg', 'accept', 'rubric', 'model', 'reason', 'answer', 'ok', 'blanks', 'plot', 'expr', 'methods', 'traps', 'near', 'topic', 'skip']), walk = o => o && typeof o === 'object' && (!Array.isArray(o) && Object.keys(o).some(k => KEYS.has(k)) || Object.values(o).some(walk)); if (walk(PC.publicPaper(P))) errs.push('the public paper holds a key');
  if (P.items.some(q => q.listen) && JSON.stringify(PC.publicPaper(P)).includes(JSON.stringify(P.items.find(q => q.listen).listen.lines[0][1]))) errs.push('the public paper holds the words of a recording');
  fs.mkdirSync(path.join(DIR, 'body'), { recursive: true }); fs.writeFileSync(path.join(DIR, 'body', id + '.json'), JSON.stringify(P));
  // the local preview (git-ignored: it holds the keys) and the public list without keys (numbers of the home page)
  const put = (f, row) => { const l = (fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : []).filter(x => x.id !== id); l.push(row); l.sort((x, y) => x.id < y.id ? -1 : 1); fs.writeFileSync(f, '[' + l.map(x => JSON.stringify(x)).join(',\n') + ']\n'); };
  const demo = path.join(ROOT, 'web/content/demo/papers'), row = { id, subject: P.subject, stage: P.stage, number: P.number, title: P.title, minutes: P.minutes, max: P.max }; fs.mkdirSync(demo, { recursive: true });
  fs.writeFileSync(path.join(demo, id + '.json'), JSON.stringify(P)); put(path.join(demo, 'index.json'), { ...row, set_code: P.set, level: P.level, stage: P.stage + 10 });   // 16 and 19: the shelf of Checkpoint
  if (!errs.length) put(path.join(ROOT, 'web/content/cp-papers.json'), { ...row, set: P.set, questions: new Set(P.items.map(q => q.qn)).size });
  if (errs.length) { bad++; console.log(`${id}: ${errs.length} problem(s)\n  - ` + errs.join('\n  - ')); } else console.log(`${id}: OK (${new Set(P.items.map(q => q.qn)).size} questions, ${P.items.length} parts, ${P.max} marks, ${n} learner answers, ${Math.round(JSON.stringify(P).length / 1024)} KB)`);
}
process.exit(bad ? 1 : 0);
