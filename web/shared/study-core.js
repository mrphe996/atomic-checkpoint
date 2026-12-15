/* Camday — study tools (browser + Node): strengths and weaknesses per unit, the review cards' spaced-repetition
   schedule (Leitner boxes) and the "Today" list. Pure functions; the page (web/app.js) fetches and saves.
   Used by: web/app.js, tests/study-core.test.mjs. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.StudyCore = factory();
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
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
  return { GAP, DAILY, day, missed, strengths, targets, cards, dueToday, grade, today };
});
