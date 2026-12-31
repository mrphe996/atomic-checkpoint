/* Camday — the exam estimate, the revision plan and what the placement quiz says about the next Stage (browser + Node + Deno). One source of truth for the pages and the letters.
   Used by: web/app.js (dashboard, sign-up), shared/mail-core.js (letters), tests/report-core.test.mjs, tests/placement.test.mjs. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.ReportCore = factory();
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';
  const PRIOR = 35;   // shortcut: a unit with no Unit Test yet counts as 35% – "if you sat it today" you have not covered it; upgrade to practice-based priors when practice accuracy is stored per unit
  const SUBJ = { 0: ['Science', 'Khoa học'], 1: ['Mathematics', 'Toán'], 2: ['English', 'Tiếng Anh'] };
  const courseName = (code, lang = 'en') => `${SUBJ[Math.floor(code / 10)][lang === 'vi' ? 1 : 0]} Stage ${code % 10}`;
  const isCheckpoint = code => code % 10 === 6 || code % 10 === 9;   // Cambridge Primary (6) and Lower Secondary (9) Checkpoint

  // units: [{ unit, n, t }]; best: { unit: best Unit Test % }. Checkpoint reports on a 0–6.0 scale; ours is a straight line from % (an estimate, not Cambridge's conversion).
  function estimate(units, best) {
    const rows = units.map(u => ({ ...u, best: best[u.unit] == null ? null : Math.round(Number(best[u.unit])) }));
    const tested = rows.filter(r => r.best != null), total = rows.length || 1;
    const pct = Math.round(rows.reduce((s, r) => s + (r.best == null ? PRIOR : r.best), 0) / total);
    const spread = Math.round(6 + 14 * (1 - tested.length / total));   // fewer tests, wider range
    const scale = p => Math.round(Math.max(0, Math.min(6, p / 100 * 6)) * 10) / 10;
    return { pct, scale: scale(pct), low: scale(pct - spread), high: scale(pct + spread), tested: tested.length, total: rows.length, rows };
  }
  // Checkpoint sittings are in April and October; returns the next few as { key: 'YYYY-MM', date }.
  function sessions(now = new Date(), n = 3) {
    const out = []; let y = now.getFullYear();
    while (out.length < n) { for (const [m, d] of [[4, 20], [10, 15]]) { const date = new Date(y, m - 1, d); if (date > now && out.length < n) out.push({ key: `${y}-${String(m).padStart(2, '0')}`, date }); } y++; }
    return out;
  }
  const sessionDate = key => { const [y, m] = key.split('-').map(Number); return new Date(y, m - 1, m === 4 ? 20 : 15); };
  const sessionLabel = (key, lang = 'en') => { const [y, m] = key.split('-').map(Number); return lang === 'vi' ? `tháng ${m}/${y}` : `${m === 4 ? 'April' : 'October'} ${y}`; };
  const weeksLeft = (key, now = new Date()) => Math.ceil((sessionDate(key) - now) / 6048e5);
  // Revision plan: weakest and untested units first, the last weeks kept for mock papers.
  function plan(est, weeks) {
    const todo = est.rows.filter(r => r.best == null || r.best < 80).sort((a, b) => (a.best == null ? -1 : a.best) - (b.best == null ? -1 : b.best) || a.n - b.n);
    if (weeks <= 0) return { weeks: [], todo, mock: 0 };
    const mock = weeks >= 6 ? 2 : weeks >= 3 ? 1 : 0, study = Math.max(1, weeks - mock), per = Math.max(1, Math.ceil(todo.length / study));
    const out = []; for (let w = 0; w < study && w * per < todo.length; w++) out.push({ week: w + 1, units: todo.slice(w * per, (w + 1) * per) });
    for (let k = 0; k < mock && out.length < weeks; k++) out.push({ week: out.length + 1, mock: true });
    return { weeks: out, todo, mock };
  }
  /* what a result of the placement quiz (quizResult in study-core.js) says about the next Stage: one rule for the page, the dashboard and the letter (PLACE-ADVICE-01). back: below half, or hardly anything but easy questions right; part: a skill could not be checked, so nobody is called ready;
     gaps: most units are open; more: some units, or a skill, need practice; rest: units that could not be checked; ready */
  function quizSays(r) {
    const units = r.units || [], weak = units.filter(u => u.pct < 60), S = r.skills || [], off = S.filter(s => s.off), low = S.filter(s => !s.off && s.pct < 60);
    return { kind: r.pct < 50 || r.easy ? 'back' : off.length ? 'part' : weak.length * 2 > units.length ? 'gaps' : weak.length || low.length ? 'more' : (r.unsure || []).length ? 'rest' : 'ready', weak, low: low.length < 3 ? low : [], off };
  }
  return { sessionLabel, estimate, sessions, sessionDate, weeksLeft, plan, courseName, isCheckpoint, quizSays, PRIOR };
});
