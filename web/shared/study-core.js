/* Camday — study tools (browser + Node): strengths and weaknesses per unit, the review cards' spaced-repetition
   schedule (Leitner boxes), the "Today" list and the placement quiz. Pure functions; the page (web/app.js) fetches and saves.
   Used by: web/app.js, tests/study-core.test.mjs, tests/placement.test.mjs. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./practice-levels.js'));
  else root.StudyCore = factory(root.PracticeLevels);
})(typeof globalThis !== 'undefined' ? globalThis : this, function (PL) {
  'use strict';
  const GAP = [0, 1, 3, 7, 16, 35];   // days until a card comes back, by box; past box 5 the card is learnt
  const DAILY = 15;                     // cards per day, so a long break does not bring back a wall of cards
  const day = (d = new Date()) => Math.floor((d.getTime() - d.getTimezoneOffset() * 6e4) / 864e5);   // the learner's own calendar day

  // a practice question that went wrong (or took more than one try) is a review card
  const missed = r => !!(r && r.done && (!r.ok || (r.tries || 0) > 1));

  // units: [{ unit: 'stage7-unit01', n, t }]; states: all progress records; best: { unit: best Unit Test % }
  // score = the best Unit Test, else first-try practice accuracy once 5+ questions are done; weakest first, not started last
  function strengths(units, states, best) {
    const rows = units.map(u => {
      const items = Object.values(((states || {})[u.unit] || {}).items || {}).filter(r => r && r.done);
      const first = items.filter(r => r.ok && (r.tries || 1) <= 1).length;
      const prac = items.length >= 5 ? Math.round(first / items.length * 100) : null, test = best && best[u.unit] != null ? Math.round(best[u.unit]) : null;
      const score = test != null ? test : prac;
      return { ...u, test, prac, done: items.length, missed: items.filter(missed).length, score, band: score == null ? 'none' : score >= 80 ? 'strong' : score >= 60 ? 'ok' : 'weak' };
    });
    return rows.sort((a, b) => (a.score == null) - (b.score == null) || (a.score - b.score) || a.n - b.n);
  }
  // the units a Target practice draws from: up to 3 below 80%, else the 3 lowest with any score
  const targets = rows => { const s = rows.filter(r => r.score != null); return (s.some(r => r.score < 80) ? s.filter(r => r.score < 80) : s).slice(0, 3); };

  // every card the learner has: missed questions of this course's units (and ones missed in a Target practice, already in rev),
  // and the words in My word book they are still learning
  function cards(states, stage, words, rev) {
    const out = Object.keys(rev || {}).filter(k => k.startsWith(`q|stage${stage}-`));
    for (const [k, v] of Object.entries(states || {})) if (k.startsWith(`stage${stage}-`)) for (const [id, r] of Object.entries((v && v.items) || {})) if (missed(r) && !out.includes(`q|${k}|${id}`)) out.push(`q|${k}|${id}`);
    for (const w of words || []) if (!w.known) out.push(`w|${stage}|${String(w.w).toLowerCase()}`);
    return out;
  }
  // rev: { key: { b: box, d: day due } }; a new card is due today
  const dueToday = (rev, keys, today = day()) => keys.filter(k => { const c = (rev || {})[k]; return !c || (c.b <= 5 && c.d <= today); }).slice(0, DAILY);
  const grade = (c, ok, today = day()) => { const b = ok ? Math.min(6, ((c && c.b) || 0) + 1) : 1; return { b, d: today + (GAP[b] || 9999) }; };

  // today's short list: review cards, the plan's unit for this week, a Target practice; done items stay, ticked
  function today(o) {
    const t = [];
    if (o.due > 0 || o.reviewed) t.push({ k: 'review', done: o.due === 0, n: o.due });
    if (o.planUnit) t.push({ k: 'unit', done: false, u: o.planUnit });
    if (o.target) t.push({ k: 'target', done: !!o.targetDone });
    return t;
  }
  // ---------- streaks: days are 'YYYY-MM-DD' in the learner's own calendar ----------
  const addDay = (s, n) => { const d = new Date(s + 'T00:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); };
  // days in a row ending today (or yesterday: today is not over yet)
  const run = (set, today) => { let d = set.has(today) ? today : addDay(today, -1), n = 0; while (set.has(d)) { n++; d = addDay(d, -1); } return n; };
  // streak freezes: one for every 7 days in a row (2 kept at most), counted per run so a learner who does not open the
  // dashboard on the 7th day still gets it next time; missed days just before today are covered by freezes when a streak sits
  // right behind them. fz: { have, used: [days], r: first day of the current run, k: freezes earned in it, e: day last earned }
  function freeze(days, fz, today) {
    fz = Object.assign({ have: 0, used: [], e: '', r: '', k: 0 }, fz); const all = new Set([...(days || []), ...fz.used]);
    const gap = []; let d = addDay(today, -1);
    while (!all.has(d) && gap.length <= fz.have) { gap.push(d); d = addDay(d, -1); }
    if (gap.length && gap.length <= fz.have && all.has(d)) { fz.used = fz.used.concat(gap).slice(-30); fz.have -= gap.length; gap.forEach(x => all.add(x)); }
    const n = run(all, today); if (!n) return fz;
    const start = addDay(all.has(today) ? today : addDay(today, -1), 1 - n);
    if (fz.r !== start) { fz.k = !fz.r && fz.e ? Math.floor(n / 7) : 0; fz.r = start; } // old records (no r) that already earned count as paid
    const due = Math.floor(n / 7) - fz.k;
    if (due > 0) { fz.k += due; if (fz.have < 2) { fz.have = Math.min(2, fz.have + due); fz.e = today; } }
    return fz;
  }
  // a friend streak: days in a row on which both learners studied (frozen days count)
  const together = (mine, theirs, today) => { const b = new Set(theirs); return run(new Set([...mine].filter(x => b.has(x))), today); };
  // "Watch this part again": [from, to] in a film for one of its pause questions. The mark a person chose (lv.rev: a second, or [from, to]) comes first; without one the part
  // begins with the first chapter after the question before it, or at that question when the film has no chapters. It was second 0 for 2,684 questions (REWATCH-ZERO-01)
  function filmPart(lv, id) {
    const t = lv.times[id], own = (lv.rev || {})[id]; if (own != null) return Array.isArray(own) ? own : [own, t];
    const before = Math.max(0, ...Object.values(lv.times).filter(y => y < t - 12));
    const ch = (lv.chapters || []).find(c => c[0] > before && c[0] < t - 12 && !/^(pause question|today.s lesson|why do we learn)/i.test(c[1]));
    return [ch ? ch[0] : before, t];
  }
  // ---------- the placement quiz of the sign-up: questions of the Stage before, asked while there is no account yet ----------
  // "Say it" and "Spell it" of Stages 1–2 belong to the tap room, which hears or spells them
  const oneAnswer = q => !!q.options && q.options.length < 2;
  // what the quiz can show and mark by itself: no speaking or writing, no recording that needs an account (cup:), nothing that leans on a lesson or a text that does not stand there (PLACE-ASK-01)
  const leans = q => { const own = q.prompt.replace(/“[^”]*”/g, ''); return /\bthe (lesson|video)\b/i.test(own) || !q.ctx && (/\bparagraph \d/i.test(own + (q.hint || '')) || !q.listen && /^Read .*\b(again|once more)\b|\bin the poem\b/i.test(own)); };
  const askable = q => !['say', 'explain', 'para', 'repeat', 'steps', 'sim'].includes(q.type) && !oneAnswer(q) && !q.audio && !q.teacher && !(q.listen && !/^media\//.test(q.listen.audio || '')) && !leans(q);
  // the skill an English question tests: a recording, a text of 200 letters and more, or the language. Marked as reading or reasoning and without such a text it is none of the three (PLACE-SKILL-01)
  const skillOf = q => { const part = (q.tap || {}).part; return q.listen || part === 'listen' ? 'L' : part === 'read' || (q.ctx || '').length >= 200 ? 'R' : /^(?:Reading|Reasoning|Inference|Listening)/.test(q.skill || '') ? '' : 'G'; };
  // E, M or H (practice-levels.js). Courses without levels of their own (Stages 1–6) call every short question Easy: a problem in words, 60 letters and more, out of their Practice is Medium here
  const levelIn = (q, pool) => { const l = PL.levelOf(q, pool); return l === 'E' && !q.lvl && (pool === 'prac' || pool === 'more') && q.prompt.length > 59 ? 'M' : l; };
  const QUICK = new Set(['mcq', 'num', 'multi', 'expr', 'order', 'match', 'grid']);   // a problem of the quiz is answered in one go: no table to fill, no graph to plot
  // a question asked alone does not say "again"
  const quizAsk = q => q.prompt.replace(/^\* Advanced\.\s*/, '').replace(/^Listen again\b/, 'Listen to the recording').replace(/^((?:Read|Look at|Listen to) (?:“[^”]*”|[^“.:])*?) again(?=[.:,])/, '$1');
  // the Reading room of a lesson (Stages 6–9) has a text with questions about it: here the text stands above its question, with numbers where the question names a paragraph. Only questions whose choices are about equally long
  const even = q => { const n = ok => Math.max(...q.options.filter(o => !!o.ok === ok).map(o => o.t.length)); return n(true) <= n(false) * 1.2; };
  const room = s => (!s.rd || !s.rd.paras ? [] : [s.rd.first].concat(s.rd.close).filter(q => q && q.type === 'mcq' && even(q)).map(q => { const num = /paragraph/i.test(q.prompt + q.options.map(o => o.t).join());
    return Object.assign({}, q, { ctx: [s.rd.title].concat(s.rd.paras.map((p, i) => (num ? `${i + 1}. ` : '') + p)).join('\n') }); }));
  /* the questions of a unit by what they are for. English: L listening, R reading a text, G grammar and words, each a choice of three to six, no typing. The other subjects: E easy, M a problem that uses the same ideas, H a hard one.
     They come from the whole Practice of every lesson, all its pools (PLACE-POOL-01). English: the Reading rooms as well for reading, and not the Extension, which goes back to texts and films of its lesson */
  function quizSlots(pack, english) {
    const S = pack.sections, get = (pools, f) => pools.flatMap(p => S.flatMap(s => (s[p] || []).filter(q => askable(q) && f(q, p))));
    if (english) {
      const can = q => q.type === 'mcq' && (q.tap || q.options.length > 2 && q.options.length < 7), of = k => get(['req', 'prac', 'more'], q => can(q) && skillOf(q) === k);
      return { L: of('L'), R: of('R').concat(S.flatMap(s => room(s).filter(q => askable(q) && can(q)))), G: of('G') };
    }
    const at = (l, quick) => get(PL.POOLS, (q, p) => levelIn(q, p) === l && (!quick || QUICK.has(q.type)));
    return { E: at('E'), M: at('M', true), H: at('H', true) };
  }
  /* what each unit is asked. English: listening, reading, language. The other subjects: an easy question and a problem, and in a quarter of the units, drawn by lot, a hard one as well; up to nine units have three questions each.
     So every draw has the same number of each kind, and the easy ones alone stay below half: they do not open the next Stage (PLACE-LEVEL-01; quizResult counts them once more, because questions can be lost on the way).
     isNew(q): no earlier quiz had it. Units with a new hard question come first for the hard places, so a quiz taken for the tenth time has as many hard ones as the first (PLACE-RETAKE-LEVEL-01) */
  function quizPlan(slots, english, mix, isNew) {
    if (english) return slots.map(() => 'LRG'); const n = slots.length, left = i => slots[i].H.some(isNew), hard = new Set(mix(slots.map((s, i) => i).filter(i => slots[i].H.length > 1)).sort((a, b) => left(b) - left(a)).slice(0, Math.round(n / 4))); let k = 0;
    return slots.map((s, i) => 'EM' + (hard.has(i) ? 'H' : n < 10 ? 'ME'[k++ % 2] : ''));
  }
  // [the whole question, its words alone]: courses ask some questions again in another lesson, with the same words and the same choices or answer (PLACE-TWICE-01)
  const flat = s => String(s == null ? '' : s).replace(/^\* Advanced\.\s*/, '').toLowerCase().replace(/[−–]/g, '-').replace(/[\s.,!?…:;()‘’“”"']+/g, ' ').trim();
  const quizKey = q => { const words = flat([q.prompt, (q.tap || {}).show, q.ctx, (q.listen || {}).audio].join(' ')); return [JSON.stringify([words, (q.options || []).map(o => flat(o.t)).sort(), q.pairs, q.items, q.rows, q.answer, q.expr, q.accept, q.pts]), words]; };
  // the words of a task without its figures ("calculate # × #"), and without its signs ("calculate") (PLACE-MOULD-01)
  const task = q => { const t = flat([q.prompt, (q.tap || {}).show].join(' ')).replace(/\d[\d ]*/g, '#'); return [t, t.replace(/[^a-z]+/g, ' ')]; };
  // the pictures that the learner sees with it: the figure (not its source, nor the hidden name of a scene), the drawing, on a card the picture to tap (no tick, no cross) (PLACE-PIC-01)
  const shows = q => { const { src, alt, ...f } = q.fig || {}, tap = q.tap && ((q.options || []).find(o => o.ok) || {}).e; if (f.kind === 'scene') delete f.t; return [f.kind && JSON.stringify(f), q.pic, /^@sym/.test(tap || '') ? '' : tap].filter(Boolean); };
  /* a whole quiz: [{ u, k, q, e }], u the number of the unit in packs, k the letter of its plan, e: an easy question. In a unit the questions come from different lessons where it has them. In the quiz none comes twice; the same words, the same task with other figures, the same wording and the same picture come only when nothing else is left.
     old: the ids that were asked in earlier quizzes, the last one at the end. They stay out as long as the unit has another question for the place (for a problem a hard one, then an easy one; for a hard one an easier one); then the one asked longest ago comes back (PLACE-AGAIN-01).
     there(q): has its recording come? With none left q is null, and the place counts as lost (PLACE-SOUND-01). mix(list): the list in a random order */
  async function quizDraw(packs, english, mix, there = () => true, old = []) {
    const slots = packs.map(p => quizSlots(p, english)), when = new Map(old.map((id, i) => [id, i])), asked = new Map(), seen = [0, 1, 2, 3].map(() => new Set()), pics = new Set(), met = packs.map(() => new Set());
    for (const q of slots.flatMap(s => Object.values(s).flat())) if (when.has(q.id)) { const k = quizKey(q)[0]; asked.set(k, Math.max(when.get(q.id), asked.has(k) ? asked.get(k) : 0)); }
    const lesson = packs.map(p => new Map(p.sections.flatMap((s, i) => PL.POOLS.flatMap(p => s[p] || []).concat(room(s)).map(q => [q.id, i]))));
    const take = async (u, lists) => { const [L, ...spare] = lists.map(l => l.map(q => ({ q, w: quizKey(q).concat(task(q)), p: shows(q), at: lesson[u].get(q.id) }))), at = x => asked.get(x.w[0]), fresh = l => l.filter(x => at(x) == null);
      for (const kinds of [[L, ...spare].map(fresh), ...L.filter(x => at(x) != null).sort((a, b) => at(a) - at(b)).map(x => [[x]])]) for (const [most, least] of [[3, 2], [1, 0]]) for (const twice of [false, true]) for (const kind of kinds) for (const near of [false, true]) for (let n = most; n >= least; n--) for (const x of kind) {
        if (met[u].has(x.at) !== near || seen[0].has(x.w[0]) || seen[n].has(x.w[n]) || !twice && x.p.some(p => pics.has(p))) continue; x.w.forEach((y, i) => seen[i].add(y)); x.p.forEach(p => pics.add(p)); met[u].add(x.at); if (await there(x.q)) return x.q; }
      return null; };
    // the place with the least choice chooses first: the kind that only one lesson has, then the kind with the fewest questions; a second place of a kind in the same unit waits for all the others
    const rows = quizPlan(slots, english, mix, q => !asked.has(quizKey(q)[0])).flatMap((p, u) => [...p].map(k => ({ u, k }))), second = r => rows.find(x => x.u === r.u && x.k === r.k) !== r, wide = r => new Set(slots[r.u][r.k].map(q => lesson[r.u].get(q.id))).size;
    const choice = (a, b) => second(a) - second(b) || wide(a) - wide(b) || slots[a.u][a.k].length - slots[b.u][b.k].length;
    await Promise.all(rows.slice().sort(choice).map(async r => { r.q = await take(r.u, [r.k, ...({ M: 'HE', H: 'ME' }[r.k] || '')].map(x => mix(slots[r.u][x]))); r.e = (slots[r.u].E || []).includes(r.q); }));
    return rows;
  }
  // rows: [{ n, t, k, s, e }], k the letter of the plan, e: an easy question, s = right, wrong, blank (left open) or lost (a sound or a picture did not come, or it could not be marked: neither for nor against the learner).
  // A unit is judged by two questions or more, a quiz when half of its questions are answered (PLACE-MARK-01) and half of its units are judged (PLACE-COVER-01). What the result says about the next Stage: quizSays in report-core.js
  function quizResult(rows) {
    const by = {}, count = (s, l = rows) => l.filter(r => r.s === s).length, blank = count('blank'), lost = count('lost'), valid = rows.length - lost;
    for (const r of rows) { const u = by[r.n] = by[r.n] || { n: r.n, t: r.t, right: 0, total: 0 }; if (r.s !== 'lost') u.total++; if (r.s === 'right') u.right++; }
    const all = Object.values(by).sort((a, b) => a.n - b.n), units = all.filter(u => u.total > 1); units.forEach(u => { u.pct = Math.round(u.right / u.total * 100); });
    // English, by skill; off: fewer than half of its questions could be shown and played, so nothing is known about it (PLACE-SKILL-02)
    const skills = ['L', 'R', 'G'].map(k => { const l = rows.filter(r => r.k === k), total = l.filter(r => r.s !== 'lost').length, right = l.filter(r => r.s === 'right').length; return { k, right, total, pct: total ? Math.round(right / total * 100) : 0, off: total * 2 < l.length, n: l.length }; }).filter(x => x.n);
    // easy: hardly anything but easy questions was right; fewer than a quarter of the others is what guessing gives (PLACE-LEVEL-01)
    const more = rows.some(r => r.e) ? rows.filter(r => !r.e && r.s !== 'lost') : [], easy = count('right', more) * 4 < more.length;
    return { units, skills, easy, n: rows.length, pct: valid ? Math.round(count('right') / valid * 100) : 0, blank, lost, unsure: all.filter(u => u.total < 2).map(u => ({ n: u.n, t: u.t })), enough: valid > 0 && (valid - blank) * 2 >= rows.length && units.length * 2 >= all.length };
  }
  // what an English quiz has read aloud: three sentences of the course from three units, 4 to 12 words long, first those that no earlier quiz on this device had (old). None with a name: a browser writes names in its own way, so a right reading would look wrong (READ-CHECK-01)
  const NAMES = /[a-z,;:] (?!I\b|I'|(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)days?\b|(?:January|February|March|April|May|June|July|August|September|October|November|December|English|Mum|Dad|Grandma|Grandpa|Moon|Sun|Earth)\b)[A-Z]|\b(?:Leo|Tom|Eva|Ben|Kim|Omar|Liz|Marco|Huy|Marcus|Sara|Lan|Nour|Lucy|Nam|Mai|Minh|Raj|Ellie|Zip|Don)\b/;
  function quizRead(packs, mix, old = []) {
    const all = packs.flatMap((p, u) => p.sections.flatMap(s => [...(s.req || []), ...(s.prac || [])]).flatMap(q => (q.tap && q.tap.part === 'speak' ? [{ id: q.id, text: q.tap.show }] : q.type === 'repeat' ? q.segs.map((g, i) => ({ id: `${q.id}-${i + 1}`, text: g.text, audio: g.audio })) : []))
      .filter(x => { if (/^cup:/.test(x.audio || '')) return false; const n = x.text.split(/\s+/).length; return n > 3 && n < 13 && !NAMES.test(x.text); }).map(x => ({ ...x, u })));
    // cup: the recordings of the course book open with an account only
    const out = []; for (const x of [...mix(all.filter(x => !old.includes(x.id))), ...mix(all)]) if (out.length < 3 && !out.some(o => o.u === x.u || o.text === x.text)) out.push(x); return out;
  }
  return { GAP, DAILY, day, missed, strengths, targets, cards, dueToday, grade, today, addDay, run, freeze, together, filmPart, oneAnswer, quizAsk, quizSlots, quizKey, quizDraw, quizRead, quizResult };
});
