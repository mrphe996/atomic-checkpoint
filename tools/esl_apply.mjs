#!/usr/bin/env node
/* ESL: put rewritten questions into Practice, Read to write and the Unit Tests (courses 21-29; Stages 1-2 only the Grammar round).
   node tools/esl_apply.mjs [--check] <out.jsonl ...>      one JSON object per line
   New question (has "q"):  {"id","type":"short","q","a":["accepted", ...],"why","hint","mis":[["wrong","what to say"]]}
     {"type":"mcq","q","o":["*right","wrong :: why it is wrong", ...],"why"}   {"type":"cloze","q","text":"… {0} … {1}","b":[["a","b"],["c"]],"why","hint","mis"}
     {"type":"para","q","min":[sentences, most sentences, words],"points":[["what earns the mark","regex", ...], ...],"need":n,"topic":["regex", ...],"topicMin":n,"model","alts":["another right answer", ...],"near":["an answer that must not get full marks"],"hint"}
     {"type":"repeat","q","segs":[{"text":"the line that is heard and said","ask":"a short question about it","a":["accepted"],"hint","why","pic":"@kite"}]}   recordings: media/practice/s<course>/say-<id>-<n>.mp3
     all: "obj", "skill", "diff" (M, H, VH) only when they change; "pic":"@drawing" or "fig":{"kind":"scene", ...} (CamDay drawings, names in content/private/pc2/print/art.txt); "ctx" (reading text) or "ctxOf" (id of the line that holds it); "listen":{"title","set","audio"}. Without them a test question keeps the text and the recording of the old one; a Practice question keeps the text only when it speaks of it (needsText) and the recording only when it says "listen"; "ctx":false / "listen":false drops them
   Stages 1-2 (Grammar round, one tap): {"id","part":"look","q","pic" or "fig" (emojis, scene),"o":["*It can fly.","It can flies."],"why"} or {"id","part":"speak","show":"I can jump.","pic":"@jump","why"}
   Patch (no "q"): {"id", "topic","topicMin","points":{"0":["text","regex"]},"need","model","hint","a+":[more accepted answers],"b+":{"1":[more answers for gap 1]},"key":"the option that is right (a wrong key)","listen","ctx","why","fb":{"option text":"why it is wrong"}, "alts","near"}
   Spare: {"id","spare":true}: a weak Extra question leaves the lesson (reserve: a learner's history still finds it).
   The keyed units (private, with answers) are content/private/align/esl/keyed; web/content gets the public copy: a Unit Test question loses its answer (stripKeys).
   Refused: unknown id, a model that fails its own marker, a paragraph about something else that scores, a test question that repeats Practice or the other paper, US spelling, emoji, a key it does not know. */
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), KEYED = path.join(ROOT, 'content/private/align/esl/keyed'), WEB = path.join(ROOT, 'web/content');
const Core = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js')), { grade, stripKeys } = Core;
export const PROBES = ['Sunny day out\nThe weather is sunny today and both teams play football, but I like swimming too. I have just eaten some rice because I was hungry. First, we ran to the river, then we jumped into the cold water. My friend is always happy and she usually wears a red hat. After that, we sat under a tree when it rained. Finally, we went home and I felt tired but proud. We should drink more water if it is hot. I think that football is better than tennis, so I am going to play again tomorrow.',
  'Rainy lunch\nYesterday it rained all afternoon, so my sister and I stayed in the kitchen. We made noodles with eggs, and they were very good. I have never cooked noodles before. She is good at cooking because our uncle taught her. If you visit us, we will cook for you. In the end, everybody was happy and nobody was hungry. You must wash your hands first. However, I don\'t like onions.'];
const ART = new Set(fs.existsSync(path.join(ROOT, 'content/private/pc2/print/art.txt')) ? fs.readFileSync(path.join(ROOT, 'content/private/pc2/print/art.txt'), 'utf8').split(/\s+/) : []);
const US = /\b(colou?rs?\b(?<=color|colors)|favorite|center|meters?\b(?<!parking meter)|traveled|traveling|gray|neighbor\w*|theater|organize\w*|realize\w*|practicing for|mom\b|math\b|fall term|soccer)\b/i, EMOJI = /[\u{1F000}-\u{1FAFF}\u2600-\u27BF]/u;
// a new question that stands alone: its own dialogue, sign, sentence to correct ... Any other keeps the text and the recording of the question it replaces
const ALONE = /^(\* Advanced\. )?(Choose the best answer|Type a question for|Read the (answer|dialogue|sign|note|notice|card|message|poster|menu|label|votes|numbers|start of a story)|Read:|Read \S+'s (diary|note)|Find the mistake|(Finish|Complete) the (second )?sentences?|Type ONE word (for|that fits) both|Type the second sentence|Write the question|Join the|Look at the picture|Which (word|food) is (different|the odd)|These three sentences|Which sentence belongs|Listen|Use the)\b/;
const HEAR = /\b(listen to track|listen again|the recording)\b/i;
// a new question keeps the old text only when it speaks of it: the title, a name out of it, "the text", or enough of its words (ESL-OLDTEXT-01)
const EVERY = new Set('about after again also always another answer answers because been before being best child children choose class come complete correct could does doesn done each every everybody everyone finish finishes first four five from give given goes good have having here idea into just know last like line lines look long made make many missing mistake more most much must need never next nice nobody often once only other over people pupil question questions read real right said same says second sentence sentences short should some start starts story tell tells than that their them then there these they thing things think third this three time today tomorrow true type under until used very want wants week well went were what when where which while whole will with word words work would write year years yesterday your'.split(' '));
const stems = t => new Set((t.toLowerCase().match(/[a-z]{4,}/g) || []).filter(w => !EVERY.has(w)).map(w => w.replace(/(ing|ed|es|s|ly)$/, '')));
const TASK = /\b(missing|make one sentence|say (it|the same)|type (one|the) (whole )?sentence|put the words|join|complete|choose the right|the right form|the past)\b/i, DAYS = /^(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day|^(January|February|March|April|May|June|July|August|September|October|November|December|Dad|Mum|Grandma|Grandpa|English|Mr|Mrs|Ms|Dr|Miss)$/;
export function needsText(q, text) {
  const p = q.prompt, t = text.replace(/\*\*/g, ''), title = norm(t.split('\n')[0]), say = p + ' ' + (q.text || '') + ' ' + (q.options || []).map(o => o.t).join(' ') + ' ' + (q.accept || q.model ? (q.accept || [q.model])[0] : '');
  const T = stems(t), S = [...stems(say)], shared = S.filter(w => T.has(w)).length, names = (p.match(/(?<=[a-z,;] |^\W*(?:\* Advanced\. )?)[A-Z][a-z]+(?='s\b)|(?<=[a-z,;] )[A-Z][a-z]+/g) || []).filter(n => !DAYS.test(n) && new RegExp(`\\b${n}\\b`).test(t)), task = TASK.test(p);
  if (title.split(' ').length <= 12 && norm(p).includes(title)) return true;
  if (/\b(the|this|both|two) (texts?|reports?|articles?|e-?mail|poems?|writers?|letters?|talk|interview|reviews?|blog|diary|fact ?file|leaflet|recipe|advert|survey|notice ?board|post|stories|story)\b|\bparagraphs?\b|\btrue or false\b|\bthey talk\b/i.test(p) && !(task && shared < 3)) return true;
  if (names.length && !(task && shared < 3)) return true;
  if (/^Reading/.test(q.skill) && p.split(/\s+/).length < 16 && !/[“"].{8,}[”"]|___|\n/.test(p)) return true;   // a short question without words of its own to read
  if (/\bread (about|“|the (last|first|end|part))|\bagain\b/i.test(p) && shared > 1) return true;
  return q.type === 'para' ? q.id[1] > '5' && shared > 2 : !/^\W*(\* Advanced\. )?(Make|Say|Join|Put)\b|question is missing|___\?”/.test(p) && (shared > 3 && (!task || shared >= S.length * .8) || !task && shared > 1 && shared >= S.length * .4);
}
const LEFT = [];   // what lost the text or the recording: to read once
const norm = s => String(s || '').toLowerCase().replace(/^\* advanced\.\s*|^use of english:\s*/, '').replace(/[^a-z0-9_]+/g, ' ').trim();
const key = q => [norm(q.prompt), q.id[1] < '3' ? JSON.stringify(q.fig || q.pic || (q.tap || {}).show || '') : '', norm(q.text), (q.options || []).map(o => norm(o.t)).sort().join('/'), norm(q.listen && q.listen.audio)].join('|');
const full = g => g.ok || g.frac >= 1;
const KEYS = new Set('id q type why hint mis a o skill diff obj topic topicMin points need model alts near min a+ b+ key fb text b ctx ctxOf ev listen pic fig segs part show spare'.split(' ')), odd = e => Object.keys(e).filter(k => !KEYS.has(k));   // a key nobody reads would be lost without a word

function paraProblems(q, e) {
  const p = [], M = q.sentences || [1, 9], w = q.minWords || 0;
  for (const r of [...q.rubric.flatMap(x => x.kw), ...(q.topic || [])]) try { new RegExp(r, 'i'); } catch { p.push('a regex does not compile: ' + r); }
  if (p.length) return p;
  const try1 = (t, want, name) => { const g = grade(q, t); if (want && !g.ok) p.push(`${name} fails: ${g.detail || ''} ${g.fb.join(' ')}`); if (!want && full(g)) p.push(`${name} gets full marks`); return g; };
  const g = try1(q.model, true, 'the model'); if (g.ok && g.hits.some(h => !h)) p.push('the model misses: ' + q.rubric.filter((_, i) => !g.hits[i]).map(x => x.pt).join('; '));
  (e.alts || []).forEach((t, i) => try1(t, true, `alt ${i + 1}`)); (e.near || []).forEach((t, i) => try1(t, false, `near ${i + 1}`));
  if (q.topic) PROBES.forEach((t, i) => { if (grade(q, t).frac > 0) p.push(`the off-topic text ${i + 1} scores: a stronger topic or topicMin`); });
  const st = Core.paraStats ? Core.paraStats(q.model) : null; if (st && (st.sentences > M[1] || st.words < w)) p.push(`the model has ${st.sentences} sentences and ${st.words} words (asked: ${M[0]}-${M[1]}, ${w}+)`);
  return p;
}
function build(e, old, test) {   // the new keyed question, in the shape the page and the server use
  const q = { id: e.id, type: e.type, prompt: (/^\* Advanced\. /.test(old.prompt) && !/^\* Advanced/.test(e.q) ? '* Advanced. ' : '') + e.q.trim(), diff: e.diff || old.diff, obj: e.obj || old.obj, skill: e.skill || (typeof old.skill === 'string' ? old.skill : 'Reading') };
  if (test) Object.assign(q, { pts: old.pts, sec: old.sec }); if (old.reflect) q.reflect = true; if (old.ev || e.ev) q.ev = e.ev || old.ev; if (e.why) q.reason = e.why.trim(); if (e.hint) q.hint = e.hint.trim();
  const own = !test && ALONE.test(q.prompt); if (e.ctx || old.ctx && !own && e.ctx !== false) q.ctx = e.ctx || old.ctx; if (e.listen) q.listen = { lines: [], ...e.listen }; else if (old.listen && !own && e.listen !== false) q.listen = old.listen; if (e.pic) q.pic = e.pic; if (e.fig) q.fig = e.fig; if (e.mis) q.mis = e.mis.map(([a, m]) => [[].concat(a), m]);
  if (!['short', 'mcq', 'cloze', 'para', 'repeat'].includes(e.type)) throw new Error('unknown type: ' + e.type);
  if (e.type === 'short') Object.assign(q, { accept: e.a, strict: true });
  if (e.type === 'mcq') { let h = 0; for (const c of e.id) h = (h * 31 + c.charCodeAt(0)) >>> 0; q.options = e.o.map(x => { const ok = x[0] === '*', [t, fb] = x.replace(/^\*/, '').split(/\s*::\s*/); return { t: t.trim(), ok, fb: ok ? 'Correct.' : fb || e.why || 'Look again.' }; }).map((o, i) => [(h = (h * 1103515245 + 12345) >>> 0) + i / 10, o]).sort((a, b) => a[0] - b[0]).map(x => x[1]); }
  if (e.type === 'repeat') q.segs = e.segs.map((s, i) => ({ audio: `media/practice/s${20 + +e.id[1]}/say-${e.id}-${i + 1}.mp3`, pics: s.pic ? [{ e: s.pic, t: s.cap || '' }] : [], text: s.text, ask: s.ask, accept: s.a, hint: s.hint || '', why: s.why || '' }));
  if (e.type === 'cloze') Object.assign(q, { text: e.text, blanks: e.b, strict: true });
  if (e.type === 'para') { Object.assign(q, { sentences: [e.min[0], e.min[1]], minWords: e.min[2], rubric: e.points.map(([pt, ...kw]) => ({ pt, kw })), need: e.need || e.points.length, model: e.model, partial: [], esl: true, ws: 1 }); if (e.topic) q.topic = e.topic; if (e.topicMin) q.topicMin = e.topicMin; if (test) q.teacher = true; }
  if (!test) for (const [k, no] of [['ctx', !needsText(q, q.ctx || '')], ['listen', !/\b(listen|hear|recording|track|speaker)/i.test(q.prompt)]]) if (q[k] && !e[k] && no) { delete q[k]; LEFT.push(q.id); }
  return q;
}
function young(e, old) {   // Stages 1-2: a card of the tap room; the guide says the right answer (yes)
  const t = old.tap || {}, q = { id: e.id, type: 'mcq', prompt: e.part === 'speak' ? `Say: “${e.show}”` : e.q.trim(), diff: 'M', obj: old.obj, skill: e.part === 'speak' ? 'Speaking' : 'Use of English', reason: e.why };
  if (e.part === 'speak') { q.tap = { part: 'speak', show: e.show, pic: e.pic, rule: t.rule, ex: t.ex, why: t.why }; q.options = [{ t: e.show, ok: true, fb: 'Correct.' }]; return q; }
  q.options = build({ ...e, type: 'mcq' }, old, false).options; const yes = q.options.find(o => o.ok).t; if (e.fig) q.fig = e.fig; if (e.pic) q.pic = e.pic;
  q.tap = { part: 'look', show: q.prompt, yes, pic: e.pic || '@detective', rule: t.rule, ex: t.ex, why: t.why }; return q;
}
function youngProblems(q, e) {
  const p = [], n = s => String(s).split(/\s+/).length; if (!e.why) p.push('why is empty'); for (const m of JSON.stringify([e.pic, e.fig, e.o]).matchAll(/@([a-z]\w*)/g)) if (!ART.has(m[1])) p.push('no drawing @' + m[1]);
  if (e.part === 'speak') { if (!e.pic) p.push('speak needs a pic'); if (n(e.show) > 9) p.push('more than 9 words to say'); return p; }
  if (e.part !== 'look') p.push('part: look or speak'); if (!e.pic && !e.fig) p.push('a picture is needed'); if (e.fig && !['emojis', 'scene'].includes(e.fig.kind)) p.push('fig: emojis or scene');
  const o = q.options; if (o.filter(x => x.ok).length !== 1 || o.length < 2 || o.length > 3 || new Set(o.map(x => x.t)).size !== o.length) p.push('2 or 3 different answers, exactly one with *'); if (o.some(x => n(x.t) > 7)) p.push('an answer of more than 7 words'); if (n(q.prompt) > 10) p.push('a question of more than 10 words');
  if (EMOJI.test(JSON.stringify(q))) p.push('an emoji'); return p;
}
function patch(e, old) {
  const q = structuredClone(old); for (const k of ['topic', 'topicMin', 'need', 'model', 'hint']) if (e[k] != null) q[k] = e[k]; if (e.min) [q.sentences, q.minWords] = [e.min.slice(0, 2), e.min[2]]; if (e.why) q.reason = e.why; if (e.listen) q.listen = { lines: [], ...e.listen }; if (e.ctx) q.ctx = e.ctx; for (const k of ['ctx', 'listen']) if (e[k] === false) delete q[k];
  for (const [i, [pt, ...kw]] of Object.entries(e.points || {})) q.rubric[+i] = { pt, kw }; if (e['a+']) q.accept = [...new Set([...q.accept, ...e['a+']])]; for (const [i, l] of Object.entries(e['b+'] || {})) q.blanks[+i] = [...new Set([...q.blanks[+i], ...l])];
  if (e.key) { if (!q.options.some(o => o.t === e.key)) throw new Error(`no option “${e.key}”`); q.options = q.options.map(o => ({ ...o, ok: o.t === e.key, fb: o.t === e.key ? 'Correct.' : 'Look back at the text: the answer is there.' })); }
  for (const [t, fb] of Object.entries(e.fb || {})) { const o = (q.options || []).find(o => o.t === t && !o.ok); if (!o) throw new Error(`no wrong option “${t}”`); o.fb = fb; }
  return q;
}
export function problems(q, e, test) {
  const p = [], text = [q.prompt, q.text, q.model, q.reason, q.hint, ...(q.options || []).map(o => o.t + ' ' + o.fb), q.ctx].filter(Boolean).join(' ');
  if (US.test(text)) p.push('US spelling: ' + text.match(US)[0]); if (EMOJI.test(text)) p.push('an emoji'); if (/\s{2,}|\bteh\b/.test(q.prompt.replace(/\n/g, ' ')) && !/\n/.test(q.prompt)) p.push('double space in the question');
  if (HEAR.test(q.prompt) && !q.listen && !q.ctx && q.type !== 'repeat') p.push('the question speaks of a recording, but it has no "listen"');
  for (const m of JSON.stringify([e.pic, e.fig, (e.segs || []).map(s => s.pic)]).matchAll(/@([a-z]\w*)/g)) if (!ART.has(m[1])) p.push('no drawing @' + m[1]); if (e.fig && e.fig.kind !== 'scene') p.push('fig: kind scene only');
  if (q.type === 'short') { if (!(q.accept || []).some(a => a[0] !== '/')) p.push('no plain accepted answer'); for (const a of q.accept || []) if (a[0] !== '/' && !grade(q, a).ok) p.push('its own answer fails: ' + a);
    for (const [ws, m] of q.mis || []) { for (const w of ws) if (grade(q, w).ok) p.push('a "mis" answer is accepted: ' + w); if (!m) p.push('mis without a message'); }
    for (const [, w] of /mistake|correct/i.test(q.prompt) ? q.prompt.matchAll(/“([^”]{12,})”/g) : []) if (grade(q, w).ok) p.push('the wrong sentence of the question is accepted (the marker ignores a, an, the at the start: put the mistake inside the sentence)');
    if (e.q && !/___|type|write|put|find|which|who|what|when|where|how|why|complete|rewrite|change|join|turn/i.test(q.prompt)) p.push('what must the learner do?'); }
  if (q.type === 'mcq') { const o = q.options; if (o.filter(x => x.ok).length !== 1 || o.length < 2 || o.length > 4 || new Set(o.map(x => e.q && !/speech marks|comma|apostrophe|capital|punctuation/i.test(q.prompt) && norm(x.t) || x.t)).size !== o.length) p.push('2 to 4 different options, exactly one with *'); }   // options of a punctuation question differ only in their marks
  if (q.type === 'repeat') for (const s of q.segs) { if (!s.text || !s.ask || !(s.accept || []).length || s.text.split(/\s+/).length > 16) p.push('repeat: each part needs text (up to 16 words), ask and a'); if (!(s.accept || []).some(a => a[0] !== '/')) p.push('repeat: one plain answer to show the learner'); for (const a of s.accept || []) if (a[0] !== '/' && !Core.typedOk(a, s.accept)) p.push('repeat: its own answer fails: ' + a); }
  if (q.type === 'cloze') { const n = (q.text.match(/\{\d+\}/g) || []).length; if (n !== q.blanks.length) p.push(`${n} gaps, ${q.blanks.length} answers`); if (!grade(q, q.blanks.map(b => b.find(a => String(a)[0] !== '/') || '')).ok) p.push('its own answers fail'); }
  if (q.type === 'para') { p.push(...paraProblems(q, e)); if (e.q && !q.topic) p.push('topic is missing: words of the task the answer must use'); if (e.q && !(e.alts || []).length) p.push('alts: at least one other right answer'); }
  if (e.q && test && ['short', 'mcq', 'cloze'].includes(q.type) && !q.reason) p.push('why (the reason) is empty');
  return p;
}
// a question that speaks of the lesson text shows it (ESL-TEXT-01), and a lesson has one version of its text (title, then the paragraphs)
const plain = t => String(t).replace(/\*\*/g, '').replace(/[’‘]/g, "'").replace(/[“”]/g, '"').trim();
const SPEAKS = /\b(?:in|from|to|with|use) the text\b|\bthe text again\b|\baccording to the text\b|\b(?:last|first|second|third|end|beginning|title)\b[^.?!]{0,30} of the (?:text|story|article|poem|blog|report|interview)\b|\bparagraphs? \d/i;
export function lessonText(u) {
  let n = 0; for (const s of u.sections) { const i = (s.lesson || []).find(b => b.k === 'idea' && b.t !== 'New words'); if (!i) continue;
    const bare = i.p.map(plain).join('\n'), T = plain(i.t) + '\n' + i.p.map(x => x.replace(/\*\*/g, '')).join('\n'), name = plain(i.t).toLowerCase(), same = c => { const x = plain(c); return x === bare || x === plain(i.t) + '\n' + bare; };
    const words = new Set(bare.toLowerCase().match(/[a-z']{5,}/g));
    for (const k of ['req', 'prac', 'adv', 'more']) for (const q of s[k] || []) { if (q.type === 'repeat') continue; if (q.ctx) { if (q.ctx !== T && same(q.ctx)) { q.ctx = T; n++; } continue; } if (q.listen) continue;
      const p = plain(q.prompt), read = !s.rd && /^Reading/.test(q.skill) && !/"[^"]{25,}"|: [A-Z][^.?!]+[.?!] |:\n/.test(p) && ((p.match(/(?<=[a-z,] )[A-Z][a-z]{2,}/g) || []).some(x => new RegExp(`\\b${x}\\b`).test(bare)) || new Set((p.toLowerCase().match(/[a-z']{5,}/g) || []).filter(x => words.has(x))).size > 2) && needsText(q, T);
      if (name.length > 5 && p.toLowerCase().includes(name) || SPEAKS.test(p) || read) { q.ctx = T; n++; } } }
  return n;
}
function main(args) {
  const check = args.includes('--check'), U = {}, at = {}, bad = [], done = { new: 0, patch: 0, spare: 0 }, touched = new Set(), spare = new Set();
  for (const f of fs.readdirSync(KEYED).filter(f => /^stage2[1-9]-unit\d+\.json$/.test(f))) { const u = U[f] = JSON.parse(fs.readFileSync(path.join(KEYED, f), 'utf8'));
    for (const s of u.sections) { for (const k of ['req', 'prac', 'adv', 'more', 'grq']) (s[k] || []).forEach((q, i) => { at[q.id] = [f, s[k], i, false]; }); const r = s.rd || {}; for (const k of ['close', 'lang']) (r[k] || []).forEach((q, i) => { at[q.id] = [f, r[k], i, false]; }); for (const k of ['first', 'write']) if (r[k]) at[r[k].id] = [f, r, k, false]; }
    for (const t of 'AB') u.tests[t].forEach((q, i) => { at[q.id] = [f, u.tests[t], i, true]; }); }
  const L = args.filter(a => !a.startsWith('--')).flatMap(a => fs.readFileSync(a, 'utf8').split('\n').map((x, n) => [a, n + 1, x]).filter(x => x[2].trim()).map(([a, n, x]) => { try { return JSON.parse(x); } catch (err) { bad.push(`${a}:${n}: not JSON (${err.message})`); return null; } })).filter(Boolean), ctx = Object.fromEntries(L.filter(e => e.ctx).map(e => [e.id, e.ctx]));
  for (const e of L) { const w = at[e.id]; if (!w) { bad.push(`${e.id}: unknown id`); continue; } const [f, box, i, test] = w, old = box[i];
    if (e.spare) { if (U[f].sections.some(s => s.more === box)) { spare.add(e.id); touched.add(f); done.spare++; } else bad.push(`${e.id}: only an Extra question can be a spare`); continue; }
    try { if (odd(e).length) throw new Error('unknown key: ' + odd(e).join(', ')); if (e.ctxOf) { if (!ctx[e.ctxOf]) throw new Error('ctxOf: no text on ' + e.ctxOf); e.ctx = ctx[e.ctxOf]; }
      const kid = /^e[12]u/.test(e.id); if (kid && !(e.part && /g\d\d$/.test(e.id))) throw new Error('Stages 1-2: only the Grammar round, with "part"');
      const q = kid ? young(e, old) : e.q ? build(e, old, test) : patch(e, old), p = kid ? youngProblems(q, e) : problems(q, e, test); if (!U[f].objectives[q.obj]) p.push('unknown obj ' + q.obj);
      if (p.length) { bad.push(`${e.id}: ${p.join('; ')}`); continue; } box[i] = q; touched.add(f); at[e.id].changed = true; at[e.id].isNew = !!(e.q || e.part); done[e.q || e.part ? 'new' : 'patch']++; } catch (err) { bad.push(`${e.id}: ${err.message}`); } }
  if (args.includes('--texts')) for (const f of Object.keys(U)) if (/^stage2[3-9]/.test(f)) touched.add(f);
  for (const f of touched) { const u = U[f], P = new Map();   // the whole unit as it will be
    for (const s of u.sections) { const seen = new Map(); for (const k of ['req', 'prac', 'adv', 'more', 'grq']) for (const q of s[k] || []) { if (spare.has(q.id) || ['match', 'order', 'repeat'].includes(q.type)) continue; const x = key(q); if (seen.has(x) && (at[q.id].isNew || at[seen.get(x)].isNew)) bad.push(`${q.id}: the same question as ${seen.get(x)} in the lesson`); seen.set(x, q.id); P.set(x, q.id); } }
    const A = new Map(u.tests.A.map(q => [key(q), q.id])); for (const t of 'AB') for (const q of u.tests[t]) { const x = key(q); if (at[q.id].isNew && P.has(x)) bad.push(`${q.id}: repeats Practice ${P.get(x)}`); if (t === 'B' && A.has(x) && (at[q.id].isNew || at[A.get(x)].isNew)) bad.push(`${q.id}: the same as paper A ${A.get(x)}`); } }
  for (const b of bad) console.log(b); if (LEFT.length) console.log('without the old text or recording (right? else "ctx"/"ctxOf"/"listen"): ' + LEFT.join(' ')); console.log(`${bad.length} problems, ${done.new} new questions, ${done.patch} patched, ${done.spare} taken out of Extra${check ? ' (check only)' : ''}`); if (bad.length || check) return bad.length ? 1 : 0;
  for (const f of touched) { const raw = fs.readFileSync(path.join(WEB, f), 'utf8'), w = JSON.parse(raw), u = U[f], K = id => { const [, box, i] = at[id]; return box[i]; };
    const pub = (q, test) => { const a = at[q.id]; if (!a || !a.changed) return q; const n = K(q.id); if (test) { const s = stripKeys(n); if (!a.isNew && q.fig) s.fig = q.fig; return s; } return a.isNew ? n : { ...n, ...(q.fig ? { fig: q.fig } : {}), ...(q.pic ? { pic: q.pic } : {}) }; };
    for (const s of w.sections) { for (const k of ['req', 'prac', 'adv', 'more', 'grq']) if (s[k]) s[k] = s[k].map(q => pub(q, false)); const r = s.rd; if (r) { for (const k of ['close', 'lang']) if (r[k]) r[k] = r[k].map(q => pub(q, false)); for (const k of ['first', 'write']) if (r[k]) r[k] = pub(r[k], false); } }
    for (const t of 'AB') w.tests[t] = w.tests[t].map(q => pub(q, true));
    for (const s of [...w.sections, ...u.sections]) if ((s.more || []).some(q => spare.has(q.id))) { s.reserve = [...(s.reserve || []), ...s.more.filter(q => spare.has(q.id)).map(q => ({ ...q, pool: 'more' }))]; s.more = s.more.filter(q => !spare.has(q.id)); }
    if (/^stage2[3-9]/.test(f)) { done.text = (done.text || 0) + lessonText(w); lessonText(u); }
    saveWeb(f, raw, w); fs.writeFileSync(path.join(KEYED, f), JSON.stringify(u)); }
  console.log(touched.size, 'units written' + (done.text ? `, the lesson text put above ${done.text} questions` : '')); return 0;
}
// a content file keeps its own way of writing (spaces after : and , or none; \u escapes or real letters)
export function saveWeb(f, raw, w) { const out = /": /.test(raw.slice(0, 300)) ? pySep(w) : JSON.stringify(w); fs.writeFileSync(path.join(WEB, f), /\\u[0-9a-f]{4}/.test(raw.slice(0, 5000)) ? out.replace(/[\u0080-\uffff]/g, c => '\\u' + c.charCodeAt(0).toString(16).padStart(4, '0')) : out); }
const pySep = v => Array.isArray(v) ? '[' + v.map(pySep).join(', ') + ']' : v && typeof v === 'object' ? '{' + Object.entries(v).filter(([, x]) => x !== undefined).map(([k, x]) => JSON.stringify(k) + ': ' + pySep(x)).join(', ') + '}' : JSON.stringify(v);   // the layout the Python tools write
function selftest() {
  const old = { id: 'x', prompt: 'p', diff: 'M', obj: 'O1', skill: 'Writing', pts: 2, sec: 'D' }, e = { id: 'x', type: 'para', q: 'Write ONE sentence about your school library.', min: [1, 2, 5], points: [['says what you do there', '\\b(read|borrow|study)\\b']], topic: ['\\b(library|books?)\\b'], model: 'I borrow books from the library every week.', alts: ['We read in the school library.'] };
  const A = (c, m) => { if (!c) throw new Error('selftest: ' + m); }; A(!problems(build(e, old, true), e, true).length, 'a good line'); A(problems(build({ ...e, topic: undefined }, old, true), { ...e, topic: undefined }, true).length, 'no topic');
  const T = 'The pond\nLast week Lan saw a frog and two ducks near the old pond behind her house.', N = (prompt, skill = 'Use of English', type = 'short') => needsText({ id: 'e4', type, prompt, skill, accept: ['x'] }, T); A(N('Read “The pond” again. What did she see?') && N('Where does Lan go?') && N('How many birds are there?', 'Reading', 'mcq'), 'a question about the text keeps it'); A(!N('Why do we say “is”, not “are”?') && !N('Make ONE sentence with “but”: “I like tea. Ben likes milk.”') && !N('Write ONE sentence about your street.', 'Writing', 'para'), 'a question that stands alone loses it');
  A(problems(build({ ...e, model: 'I like the library.' }, old, true), e, true).length, 'a model that fails'); A(problems(build({ ...e, topic: ['\\btoday\\b'] }, old, true), e, true).length, 'an off-topic text that scores');
  const s = { id: 'x', type: 'short', q: 'She ___ (go) home.', a: ['goes'], why: 'She goes.', mis: [['go', 'she → goes']] }; A(!problems(build(s, old, true), s, true).length, 'short'); A(problems(build({ ...s, mis: [['goes', 'x']] }, old, true), s, true).length, 'an accepted mis'); A(build(s, { ...old, ctx: 'A text' }, true).ctx === 'A text' && !build({ ...s, q: 'Find the mistake: “She go home.”' }, { ...old, ctx: 'A text' }, false).ctx, 'the text of the old question'); A(odd({ ...s, audio: 'x' }).length, 'an unknown key'); A(problems(build({ ...s, q: 'Listen to Track 01. Where does she ___ (go)?' }, old, true), s, true).length, 'a recording that is not there'); A(!('accept' in stripKeys(build(s, old, true))), 'a test question keeps its key');
}
if (process.argv[1] === fileURLToPath(import.meta.url)) { selftest(); process.exit(main(process.argv.slice(2))); }
