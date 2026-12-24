#!/usr/bin/env node
// Checks English Progress Check papers (one paper with every skill, shared/paper-core.js) before anybody reads them.
//   node tools/pc_english.mjs content/private/pc2/esl/esl6-a-p1.paper.txt …      (--audio: the recordings must be there, too)
// Frame of the stage; every key typed as the page sends it earns full marks, nothing earns 0; letters stand for a picture or sentence that is there; the lines
// for missing letters fit the word; models have the length asked for; drawings exist; British spelling; no sentence of the course or of another paper.
//   node tools/pc_english.mjs --sheet <paper.txt>                 prints the paper without its keys, with the words of the recordings: for the second reader
//   node tools/pc_english.mjs --mark <answers.jsonl> <paper.txt>  marks the answers of the second reader ({"q":"5b","a":"…","want":1}; gaps of a cloze parted by |) and prints where the marker disagrees
// Learner answers stand under a part as comments and go through the real marker:  # ok: …  = full marks   # 3: … = 3 marks   # bad: … = 0 marks
import fs from 'node:fs'; import path from 'node:path'; import vm from 'node:vm'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module'; import { addNear } from './pc_words.mjs'; import { expand } from './pc_points.mjs';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), req = createRequire(import.meta.url);
const PC = req(path.join(ROOT, 'shared/paper-core.js')), G = req(path.join(ROOT, 'shared/grade-core.js'));
const SECS = [['A · Listening', 'LIS'], ['B · Reading', 'REA'], ['C · Use of English', 'USE'], ['D · Writing', 'WRI']];
const FRAME = { 1: [30, 5], 2: [30, 5], 3: [45, 10], 4: [45, 10], 5: [60, 12], 6: [60, 12], 7: [75, 15], 8: [75, 15], 9: [75, 15] };   // minutes, marks of each section
const HEAR = { 1: [60, 160], 2: [90, 220], 3: [250, 480], 4: [300, 540], 5: [450, 800], 6: [500, 900], 7: [650, 1100], 8: [700, 1200], 9: [750, 1300] };   // words of the recordings, narrator included
const LONG = { 1: [20, 35], 2: [35, 60], 3: [140, 190], 4: [190, 250], 5: [260, 340], 6: [320, 420], 7: [380, 480], 8: [430, 540], 9: [480, 620] };   // words of the long reading text
const ASK = { 1: ['two sentences'], 2: ['two sentences'], 3: ['15 to 25', '35 to 50'], 4: ['20 to 30', '45 to 65'], 5: ['20 to 35', '60 to 90'], 6: ['25 to 40', '80 to 120'], 7: ['35 to 50', '110 to 150'], 8: ['40 to 60', '130 to 170'], 9: ['45 to 70', '150 to 200'] };   // words of the two writing tasks
const PARTS = { 1: [3, 2, 3, 2, 3, 2, 2, 3], 3: [5, 5, 4, 6, 4, 4, 2, 4, 6], 5: [5, 4, 3, 4, 8, 4, 5, 3, 4, 8], 7: [5, 5, 5, 5, 10, 5, 5, 5, 5, 10] };   // marks of the questions
const US = /\b(?:colors?|favorites?|centers?|gray|traveled|traveling|neighbors?|theater|apartment building|soccer|vacation|mom|cookies?|candy|sidewalk|fall season|program(?:s)? on tv|realize[sd]?|organize[sd]?|recognize[sd]?|pajamas|jewelry|math)\b/i;

const ARGS = process.argv.slice(2), MARK = ARGS.includes('--mark') ? ARGS.splice(ARGS.indexOf('--mark'), 2)[1] : null, files = ARGS.filter(a => !a.startsWith('--')), AUDIO = ARGS.includes('--audio'); if (!files.length) { console.error('usage: node tools/pc_english.mjs [--audio] <file.paper.txt> …'); process.exit(1); }
if (ARGS.includes('--sheet') || MARK) {
  const P = addNear(PC.parse(expand(fs.readFileSync(files[0], 'utf8')))); let sec = '', qn = 0, off = 0;
  if (MARK) { for (const l of fs.readFileSync(MARK, 'utf8').split('\n').filter(Boolean)) { let x; try { x = JSON.parse(l); } catch (e) { console.log('not JSON:', l.slice(0, 80)); continue; } const q = P.items.find(i => i.id === `${P.id}-q${x.q}`) || P.items.find(i => i.qn + i.part === x.q + 'a'); if (!q) { console.log('no question', x.q); continue; }
      const res = PC.mark(P, { [q.id]: q.type === 'cloze' ? ['', ...String(x.a).split('|').map(t => t.trim())] : String(x.a) }), got = res.per[q.id].pts; if (got !== x.want) { off++; console.log(`${x.q} [${q.pts}] marker ${got}, reader ${x.want}: ${String(x.a).slice(0, 700)}${q.type === 'para' ? '\n     points: ' + res.scheme[q.id].hits.map(h => (h[1] ? '+ ' : '- ') + h[0]).join(' ') : q.type === 'cloze' ? '  gaps ' + res.scheme[q.id].hits.map(h => h ? '+' : '-').join('') : ''}`); } }
    console.log(off, 'differences'); process.exit(0); }
  console.log(`${P.title} · ${P.minutes} minutes · ${P.max} marks`);
  P.items.forEach(q => { if (q.sec !== sec) console.log(`\n===== Section ${sec = q.sec} =====`); if (q.qn !== qn) { qn = q.qn; console.log(`\n--- Question ${qn} ---`); if (q.lead) console.log(q.lead.replace(/^> ?/gm, '')); if (q.pics) console.log('Pictures: ' + q.pics.map(p => `${p.t} = ${p.e.replace(/@/g, ' ').trim()}`).join(' · ')); if (q.listen) console.log(`Recording “${q.listen.title}”:\n` + q.listen.lines.map(l => `  ${l[0]}: ${l[1]}`).join('\n')); }
    console.log(`${q.qn}${q.part} [${q.pts}] ${q.prompt}${q.text ? '\n' + q.text : ''}${q.type === 'para' ? '\n   (one mark each: ' + q.rubric.map(p => p.pt).join('; ') + ')' : ''}`); }); process.exit(0);
}
// the drawings of the site
const box = { console }; box.window = box.self = box; vm.createContext(box);
for (const m of fs.readFileSync(path.join(ROOT, 'web/index.html'), 'utf8').matchAll(/<script src="(art[^"]*\.js)"/g)) { try { vm.runInContext(fs.readFileSync(path.join(ROOT, 'web', m[1]), 'utf8'), box); } catch (e) { console.error('drawings of', m[1], e.message); } }
const words = t => String(t).trim().split(/\s+/).filter(w => /[a-z0-9]/i.test(w)).length;
const norm = t => String(t).toLowerCase().replace(/[‘’]/g, "'").replace(/[^a-z0-9' ]+/g, ' ').replace(/\s+/g, ' ').trim();
const sents = t => String(t).replace(/\\n|\n/g, ' . ').split(/[.!?]+["”’)]*\s+|\s\.\s/).map(norm).filter(s => s.split(' ').length > 6);
// every sentence of the English course (public files): a paper asks something new
const COURSE = new Map(); const walk = (o, f) => { if (typeof o === 'string') { if (o.length > 30) sents(o).forEach(s => COURSE.set(s, f)); } else if (o && typeof o === 'object') Object.values(o).forEach(v => walk(v, f)); };
for (const f of fs.readdirSync(path.join(ROOT, 'web/content')).filter(f => /^stage2\d-unit\d+\.json$/.test(f))) walk(JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', f), 'utf8')), f);
const plain = L => (L || []).find(a => !/^\/.*\/[a-z]*$/.test(a)) || '';
// the right answer of a part, as the exam room sends it
const right = q => q.type === 'cloze' ? ['', ...q.blanks.map(plain)] : q.type === 'short' ? plain(q.accept) || q.model : q.model;

let all = 0; const OTHER = new Map();
for (const f of files) {
  const src = fs.readFileSync(f, 'utf8'), bad = [], say = m => bad.push(m); let P; try { P = addNear(PC.parse(expand(src))); } catch (e) { console.log(`${path.basename(f)}: ${e.message}`); all++; continue; }
  const F = FRAME[P.stage], m1 = (q, a) => PC.mark(P, { [q.id]: a }).per[q.id].pts;
  if (P.minutes !== F[0]) say(`minutes: ${P.minutes}, the frame of Stage ${P.stage} is ${F[0]}`); if (!/^esl[1-9]-[a-j]-p1$/.test(P.id) || P.id !== `esl${P.stage}-${P.set.toLowerCase()}-p1`) say('id: esl<stage>-<set a to e>-p1');
  SECS.forEach(([name, code]) => { const Q = P.items.filter(q => q.sec === name), n = Q.reduce((t, q) => t + q.pts, 0); if (n !== F[1]) say(`Section ${name}: ${n} marks, not ${F[1]}`); Q.filter(q => q.obj !== code).forEach(q => say(`${q.id}: write ${code} after the type`)); });
  P.items.filter(q => !SECS.some(s => s[0] === q.sec)).forEach(q => say(`${q.id}: section "${q.sec}"?`));
  const byQ = Object.values(P.items.reduce((o, q) => { o[q.qn] = (o[q.qn] || 0) + q.pts; return o; }, {})).join(' '), want = PARTS[P.stage < 3 ? 1 : P.stage < 5 ? 3 : P.stage < 7 ? 5 : 7].join(' '); if (byQ !== want) say(`marks of the questions: ${byQ}; the frame: ${want}`);
  const big = Math.max(0, ...P.items.filter(q => q.sec === SECS[1][0] && q.lead).map(q => words(q.lead.replace(/^[^>].*$/gm, '')))), [l0, l1] = LONG[P.stage]; if (big < l0 * .95 || big > l1 * 1.05) say(`the long reading text has ${big} words; Stage ${P.stage}: ${l0} to ${l1}`);
  { const paras = P.items.filter(q => q.type === 'para');   // what earns a mark is asked for in the task (WRITE-ASK-01)
    src.split(/\n(?=--- )/).filter(b => / para /.test(b.split('\n')[0])).forEach((b, i) => { if (/<<links\d?>>/.test(b) && !/\b(?:join|link)|\bwords (?:such as|like)/i.test(paras[i].prompt)) say(`${paras[i].id}: joining words earn a mark, so the task asks for them: "Join your ideas with words such as but, because or when."`); }); }
  P.items.filter(q => q.type === 'para').forEach((q, i) => { const w = `Write ${ASK[P.stage][i]}${P.stage < 3 ? '' : ' words'}.`; if (!q.prompt.includes(w)) say(`${q.id}: the task ends "${w}"`); });
  // recordings
  const rec = P.items.filter(q => q.listen), heard = rec.reduce((t, q) => t + q.listen.lines.reduce((a, l) => a + words(l[1]), 0), 0), cast = new Map(((src.match(/^cast:\s*(.+)$/m) || [])[1] || '').split(',').map(x => x.trim().match(/^(.+) (\w+)$/)).filter(Boolean).map(m => [m[1], m[2]]));
  if (heard < HEAR[P.stage][0] || heard > HEAR[P.stage][1]) say(`the recordings have ${heard} words; Stage ${P.stage}: ${HEAR[P.stage].join(' to ')}`);
  for (const qn of new Set(P.items.filter(q => q.sec === SECS[0][0]).map(q => q.qn))) if (!rec.some(q => q.qn === qn)) say(`question ${qn}: no recording`);
  rec.forEach(q => { if (q.sec !== SECS[0][0]) say(`${q.id}: a recording outside Section A`); q.listen.lines.forEach(([w]) => { if (!cast.has(w)) say(`${q.id}: "${w}" is not in the line "cast:"`); }); if (!q.listen.title) say(`${q.id}: the recording has no title`);
    if (AUDIO && !fs.existsSync(path.join(ROOT, 'web/media/papers', P.id, q.listen.audio))) say(`${q.id}: no file ${q.listen.audio}`); });
  if (AUDIO) P.items.filter(q => q.say && !fs.existsSync(path.join(ROOT, 'web/media/papers', P.id, q.say.audio))).forEach(q => say(`${q.id}: no file ${q.say.audio}`));
  if (P.stage < 3) new Set(P.items.map(q => q.qn)).forEach(n => { if (!P.items.some(q => q.qn === n && q.say)) say(`question ${n}: no line "say: q${n}.mp3 | …" (the guide reads every instruction to small children)`); });
  P.items.forEach(q => (q.pics || []).forEach(p => p.e.split(/(?=@)/).forEach(n => { if (!box.Art || !box.Art.has(n.trim().replace(/^@/, ''))) say(`${q.id}: no drawing ${n}`); })));
  // marks
  const groups = {}; P.items.forEach(q => (groups[q.qn] = groups[q.qn] || []).push(q));
  P.items.forEach(q => {
    const R = right(q); if (m1(q, R) !== q.pts) say(`${q.id}: the key ${JSON.stringify(R).slice(0, 80)} earns ${m1(q, R)} of ${q.pts}`); if (m1(q, q.type === 'cloze' ? ['', 'zzz'] : 'zzz qqq') !== 0) say(`${q.id}: nonsense earns marks`);
    const L = q.type === 'short' ? [plain(q.accept)] : q.type === 'cloze' ? q.blanks.map(plain) : [], lead = groups[q.qn][0].lead || '', pics = groups[q.qn][0].pics;
    L.filter(a => /^[A-J]$/.test(a)).forEach(a => { if (!(pics && a.charCodeAt(0) - 65 < pics.length) && !new RegExp(`^(?:> *(?:# *)?|\\| *)?${a}\\b`, 'm').test(lead)) say(`${q.id}: ${a} is not one of the pictures or sentences`); });
    if (q.obj === 'USE' && !q.strict) say(`${q.id}: Use of English needs strict: 1 ("is painted" would pass for "was painted")`);
    const lines = q.prompt.match(/\b([a-z])((?: _)+)/i); if (lines) { const a = plain(q.accept); if (a[0].toLowerCase() !== lines[1].toLowerCase() || a.length !== 1 + lines[2].length / 2) say(`${q.id}: ${lines[0]} is not ${a} (${a.length} letters)`);
      if (norm(src.replace(/^(?:#|reason:|pics:).*$/gm, '').replace(new RegExp(`^accept: ${a}.*$`, 'm'), '')).split(' ').includes(a.toLowerCase())) say(`${q.id}: "${a}" stands somewhere else in the paper`); }
    if (q.type === 'para' && !q.rubric.some(p => p.kw.includes('@neat'))) say(`${q.id}: one point is @neat`); if (q.type === "para" && q.pts > 7 && !q.rubric.some(p => p.kw.includes('@clean'))) say(`${q.id}: one point is @clean`);
    if (q.type === 'para') { const [lo, hi] = (q.prompt.match(/Write (\d+) (?:to|or) (\d+|more) words/) || []).slice(1).map(Number), n = words(q.model); if (P.stage < 3) ; else if (!lo) say(`${q.id}: the task says "Write 80 to 120 words."`); else { if (q.minWords !== lo) say(`${q.id}: words: ${q.minWords}, the task says ${lo}`); if (n < lo || n > (hi || 999)) say(`${q.id}: the model has ${n} words, the task asks for ${lo} to ${hi}`); } }
    const t = [q.prompt, q.text, q.lead, q.model].filter(Boolean).join(' '); if (US.test(t)) say(`${q.id}: American word "${t.match(US)[0]}"`);
  });
  // learner answers in the comments of a part
  let id = null, qn = 0, tests = 0; src.split('\n').forEach((l, i) => { let m; if ((m = l.match(/^===\s*(\d+)/))) qn = m[1]; else if ((m = l.match(/^---\s*([a-z])/))) id = `${P.id}-q${qn}${m[1]}`;
    else if (id && (m = l.match(/^#\s*(ok|bad|\d+):\s*(.+)$/))) { const q = P.items.find(x => x.id === id), want = m[1] === 'ok' ? q.pts : m[1] === 'bad' ? 0 : Number(m[1]), a = q.type === 'cloze' ? ['', ...m[2].split('|').map(x => x.trim())] : m[2].replace(/\\n/g, '\n'), r = PC.mark(P, { [id]: a }), got = r.per[id].pts; tests++;
      if (got !== want) say(`line ${i + 1}, ${id}: "${m[2].slice(0, 60)}" earns ${got}, not ${want}${q.type === 'para' ? ' · missed: ' + r.scheme[id].hits.filter(h => !h[1]).map(h => h[0]).join('; ') : ''}`); } });
  P.items.filter(q => q.type === 'para' && !new RegExp(`--- ${q.part}[\\s\\S]*?# bad:`).test(src.split(`=== ${q.qn}\n`)[1] || '')).forEach(q => say(`${q.id}: give learner answers (# ok, # <marks>, # bad)`));
  // nothing of the course or of another paper
  const mine = new Set(P.items.flatMap(q => [q.prompt, q.text, String(q.lead || '').replace(/^> ?#? ?/gm, ''), ...(q.listen ? q.listen.lines.map(l => l[1]) : [])].filter(Boolean).flatMap(sents)));
  mine.forEach(s => { if (/^(?:you will hear|read |write |what is the missing|complete|which|for each|you can |you do not need|you must not|there (?:are|is) (?:\w+ ){1,3}(?:pictures?|texts?|sentences?|names?|letters?|gaps?|notes?|cards?|signs?|messages?|children|people|reviews?)|when you see a word|use (?:the|each)|change the word|look at|the text|the notes|five |six |seven |four |answer|choose|listen|put the words|join your ideas|what does (?:the word )?\w+ (?:mean|stand))/.test(s)) return; /* instructions are the same in every paper */ if (COURSE.has(s)) say(`"${s}" is in ${COURSE.get(s)}`); if (OTHER.has(s) && OTHER.get(s) !== P.id) say(`"${s}" is in ${OTHER.get(s)}, too`); OTHER.set(s, P.id); });
  const read = P.items.filter(q => q.sec === SECS[1][0] && q.lead).reduce((t, q) => t + words(q.lead), 0);
  console.log(`${P.id}: ${new Set(P.items.map(q => q.qn)).size} questions, ${P.items.length} parts, ${P.max} marks, ${P.minutes} min · recordings ${heard} words · reading texts ${read} words · ${tests} learner answers · ${bad.length ? bad.length + ' TO REPAIR' : 'all right'}`);
  bad.forEach(b => console.log('   ' + b)); all += bad.length;
}
process.exit(all ? 1 : 0);
