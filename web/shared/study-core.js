/* Camday — study tools (browser + Node): strengths and weaknesses per unit, the review cards' spaced-repetition
   schedule (Leitner boxes), the "Today" list and the placement quiz. Pure functions; the page (web/app.js) fetches and saves.
   Used by: web/app.js, tests/study-core.test.mjs, tests/placement.test.mjs. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./practice-levels.js'));
  else root.StudyCore = factory(root.PracticeLevels);
})(typeof globalThis !== 'undefined' ? globalThis : this, function (PL) {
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
  const levelIn = (q, pool) => { const l = PL.levelOf(q, pool); return l === 'E' && !q.lvl && pool === 'prac' && q.prompt.length > 59 ? 'M' : l; };
  const QUICK = new Set(['mcq', 'num', 'multi', 'expr', 'order', 'match', 'grid']);   // a problem of the quiz is answered in one go: no table to fill, no graph to plot
  // a question asked alone does not say "again"
  const quizAsk = q => q.prompt.replace(/^\* Advanced\.\s*/, '').replace(/^Listen again\b/, 'Listen to the recording').replace(/^((?:Read|Look at|Listen to) (?:“[^”]*”|[^“.:])*?) again(?=[.:,])/, '$1');
  // the Reading room of a lesson (Stages 6–9) has a text with questions about it: here the text stands above its question, with numbers where the question names a paragraph. Only questions whose choices are about equally long
  const even = q => { const n = ok => Math.max(...q.options.filter(o => !!o.ok === ok).map(o => o.t.length)); return n(true) <= n(false) * 1.2; };
  const room = s => (!s.rd || !s.rd.paras ? [] : [s.rd.first].concat(s.rd.close).filter(q => q && q.type === 'mcq' && even(q)).map(q => { const num = /paragraph/i.test(q.prompt + q.options.map(o => o.t).join());
    return Object.assign({}, q, { ctx: [s.rd.title].concat(s.rd.paras.map((p, i) => (num ? `${i + 1}. ` : '') + p)).join('\n') }); }));
  /* the questions of a unit by what they are for. English: L listening, R reading a text, G grammar and words, each a choice of three to six, no typing. The other subjects: E easy, M a problem that uses the same ideas, H a hard one.
     They come from the core questions and the Practice of every lesson, the Reading rooms as well for reading. Where a unit has fewer than three problems or hard questions, short Practice questions or the Extension fill up, so that a quiz taken again asks others */
  function quizSlots(pack, english) {
    const S = pack.sections, get = (pool, f) => S.flatMap(s => (s[pool] || []).filter(q => askable(q) && f(q, pool))), upTo = (n, ...from) => from.reduce((a, f) => (a.length < n ? a.concat(f()) : a), []);
    if (english) {
      const can = q => q.type === 'mcq' && (q.tap || q.options.length > 2 && q.options.length < 7), of = k => pool => get(pool, q => can(q) && skillOf(q) === k), L = of('L'), R = of('R'), G = of('G');
      return { L: L('req').concat(L('prac')), R: R('req').concat(R('prac'), S.flatMap(s => room(s).filter(q => askable(q) && can(q)))), G: G('req').concat(G('prac')) };
    }
    const at = (l, quick) => pool => get(pool, (q, p) => levelIn(q, p) === l && (!quick || QUICK.has(q.type))), E = at('E'), M = at('M', true), H = at('H', true), hard = () => H('req').concat(H('prac')), medium = () => M('req').concat(M('prac'));
    const cards = S.some(s => (s.req || []).some(q => q.tap));   // the cards of Stages 1 and 2 are Easy or Hard, hardly any is Medium
    return { E: E('req').concat(E('prac')), M: upTo(3, () => medium().concat(cards ? hard() : []), () => E('prac')), H: upTo(3, hard, () => H('adv')) };
  }
  /* what each unit is asked. English: listening, reading, language. The other subjects: an easy question and a problem, and in a quarter of the units, drawn by lot, a hard one as well; up to nine units have three questions each.
     So every draw has the same number of each kind, and the easy ones alone stay below half: they do not open the next Stage (PLACE-LEVEL-01) */
  function quizPlan(slots, english, mix) {
    if (english) return slots.map(() => 'LRG'); const n = slots.length, hard = new Set(mix(slots.map((s, i) => i).filter(i => slots[i].H.length > 1)).slice(0, Math.round(n / 4))); let k = 0;
    return slots.map((s, i) => 'EM' + (hard.has(i) ? 'H' : n < 10 ? 'ME'[k++ % 2] : ''));
  }
  // [the whole question, its words alone]: courses ask some questions again in another lesson, with the same words and the same choices or answer (PLACE-TWICE-01)
  const flat = s => String(s == null ? '' : s).replace(/^\* Advanced\.\s*/, '').toLowerCase().replace(/[−–]/g, '-').replace(/[\s.,!?…:;()‘’“”"']+/g, ' ').trim();
  const quizKey = q => { const words = flat([q.prompt, (q.tap || {}).show, q.ctx, (q.listen || {}).audio].join(' ')); return [JSON.stringify([words, (q.options || []).map(o => flat(o.t)).sort(), q.pairs, q.items, q.rows, q.answer, q.expr, q.accept, q.pts]), words]; };
  // the words of a task without its figures ("calculate # × #"), without its signs ("calculate"), and what it shows: its figure, or on a card the picture to tap (no tick, no cross) (PLACE-MOULD-01)
  const task = q => { const t = flat([q.prompt, (q.tap || {}).show].join(' ')).replace(/\d[\d ]*/g, '#'), tap = q.tap && ((q.options || []).find(o => o.ok) || {}).e; return [t, t.replace(/[^a-z]+/g, ' '), q.fig && q.fig.kind ? JSON.stringify(q.fig) : /^@sym/.test(tap || '') ? '' : tap || '']; };
  /* a whole quiz: [{ u, k, q }], u the number of the unit in packs, k the letter of its plan. In a unit the questions come from different lessons where it has them. In the quiz none comes twice; the same words, the same task with other figures, the same wording and the same picture come only when nothing else is left.
     old: the ids that were asked in earlier quizzes, the last one at the end. They stay out as long as the unit has another question for the place (for a problem or a hard one also an easier one); then the one asked longest ago comes back (PLACE-AGAIN-01).
     there(q): has its recording come? With none left q is null, and the place counts as lost (PLACE-SOUND-01). mix(list): the list in a random order */
  async function quizDraw(packs, english, mix, there = () => true, old = []) {
    const slots = packs.map(p => quizSlots(p, english)), plan = quizPlan(slots, english, mix), when = new Map(old.map((id, i) => [id, i])), asked = new Map(), seen = [0, 1, 2, 3, 4].map(() => new Set());
    for (const q of slots.flatMap(s => Object.values(s).flat())) if (when.has(q.id)) { const k = quizKey(q)[0]; asked.set(k, Math.max(when.get(q.id), asked.has(k) ? asked.get(k) : 0)); }
    const take = async (lists, far) => { const [L, ...spare] = lists.map(l => l.map(q => ({ q, w: quizKey(q).concat(task(q)) }))), at = x => asked.get(x.w[0]), fresh = l => l.filter(x => at(x) == null);
      for (const part of [fresh(L), ...spare.map(fresh), ...L.filter(x => at(x) != null).sort((a, b) => at(a) - at(b)).map(x => [x])]) for (const [most, least] of [[3, 2], [1, 0]]) for (const near of [false, true]) for (let n = most; n >= least; n--) for (const { q, w } of part) {
        if (far(q) === near || seen[0].has(w[0]) || seen[n].has(w[n]) || n > 2 && w[4] && seen[4].has(w[4])) continue; w.forEach((x, i) => seen[i].add(x)); if (await there(q)) return q; }
      return null; };
    return (await Promise.all(packs.map(async (p, u) => {
      const lesson = new Map(p.sections.flatMap((s, i) => (s.req || []).concat(s.prac || [], s.adv || [], room(s)).map(q => [q.id, i]))), met = new Set(), rows = [], far = q => !met.has(lesson.get(q.id)), wide = k => new Set(slots[u][k].map(q => lesson.get(q.id))).size;
      for (const [k, i] of [...plan[u]].map((k, i) => [k, i]).sort((a, b) => wide(a[0]) - wide(b[0]))) {   // the kind that only one lesson has chooses first
        const q = await take([k, ...({ M: 'E', H: 'ME' }[k] || '')].map(x => mix(slots[u][x])), far); if (q) met.add(lesson.get(q.id)); rows[i] = { u, k, q }; }
      return rows; }))).flat();
  }
  // rows: [{ n, t, k, s }], k the letter of the plan, s = right, wrong, blank (left open) or lost (a sound or a picture did not come, or it could not be marked: neither for nor against the learner).
  // A unit is judged by two questions or more, a quiz when half of its questions are answered (PLACE-MARK-01) and half of its units are judged (PLACE-COVER-01)
  function quizResult(rows) {
    const by = {}, count = s => rows.filter(r => r.s === s).length, blank = count('blank'), lost = count('lost'), valid = rows.length - lost;
    for (const r of rows) { const u = by[r.n] = by[r.n] || { n: r.n, t: r.t, right: 0, total: 0 }; if (r.s !== 'lost') u.total++; if (r.s === 'right') u.right++; }
    const all = Object.values(by).sort((a, b) => a.n - b.n), units = all.filter(u => u.total > 1); units.forEach(u => { u.pct = Math.round(u.right / u.total * 100); });
    // English, by skill; off: fewer than half of its questions could be shown and played, so nothing is known about it (PLACE-SKILL-02)
    const skills = ['L', 'R', 'G'].map(k => { const l = rows.filter(r => r.k === k), total = l.filter(r => r.s !== 'lost').length, right = l.filter(r => r.s === 'right').length; return { k, right, total, pct: total ? Math.round(right / total * 100) : 0, off: total * 2 < l.length, n: l.length }; }).filter(x => x.n);
    return { units, skills, n: rows.length, pct: valid ? Math.round(count('right') / valid * 100) : 0, blank, lost, unsure: all.filter(u => u.total < 2).map(u => ({ n: u.n, t: u.t })), enough: valid > 0 && (valid - blank) * 2 >= rows.length && units.length * 2 >= all.length };
  }
  /* what a result says about the next Stage. back: below half; part: a skill could not be checked, so nobody is called ready; gaps: most units are open; more: some units, or a skill, need practice; rest: units that could not be checked; ready */
  function quizSays(R) {
    const weak = R.units.filter(u => u.pct < 60), S = R.skills || [], off = S.filter(s => s.off), low = S.filter(s => !s.off && s.pct < 60);
    return { kind: R.pct < 50 ? 'back' : off.length ? 'part' : weak.length * 2 > R.units.length ? 'gaps' : weak.length || low.length ? 'more' : R.unsure.length ? 'rest' : 'ready', weak, low, off };
  }
  return { GAP, DAILY, day, missed, strengths, targets, cards, dueToday, grade, today, addDay, run, freeze, together, filmPart, oneAnswer, quizAsk, quizSlots, quizKey, quizDraw, quizResult, quizSays };
});
