/* Camday — Practice levels (browser + Node). One lesson's Practice = every question in req, prac, adv, more and ext,
   shown Easy → Medium → Hard → Challenge (docs/camday-knowledge/standards/practice-levels.md); `reserve` is never shown.
   A question's level is q.lvl when an author set it, else the first-pass rule of tools/align_inventory.py (keep the two equal:
   tests/practice-levels.test.mjs compares them). Used by: web/app.js (Practice room, Worksheet, every progress count), web/admin.js, tests. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.PracticeLevels = factory();
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';
  const LEVELS = ['E', 'M', 'H', 'C'], POOLS = ['req', 'prac', 'adv', 'more', 'ext'];
  const NAME = { E: 'Easy', M: 'Medium', H: 'Hard', C: 'Challenge' };
  const OPEN = new Set(['explain', 'steps', 'para', 'evaluate']), CLOSED = new Set(['mcq', 'num', 'expr', 'short', 'match', 'order', 'multi', 'tf']);
  const STAGES = new Set([7, 8, 9, 17, 18, 19]);   // Science and Maths Stages 7–9 use the four levels; other courses keep their rooms
  const text = q => String(q.prompt || q.q || '').replace(/\s+/g, ' ').trim();
  function levelOf(q, pool) {
    if (LEVELS.includes(q.lvl)) return q.lvl;
    const d = q.diff, t = q.type, n = [...text(q)].length, top = pool === 'adv' || pool === 'ext';
    if (top && (d === 'VH' || OPEN.has(t))) return 'C';
    if (d === 'H' || d === 'VH' || OPEN.has(t) || top) return 'H';
    if (CLOSED.has(t) && n < 110) return 'E';
    return 'M';
  }
  // [{ q, pool, i, lvl }] in level order, then pool order, then the order in the pool
  function practiceList(s) {
    const out = []; POOLS.forEach(p => (s[p] || []).forEach((q, i) => out.push({ q, pool: p, i, lvl: levelOf(q, p) })));
    return LEVELS.flatMap(l => out.filter(x => x.lvl === l));
  }
  // What counts towards the 70 % that opens the next Stage: every question on the practice pages, except the optional parts of English – Reading (e), Extra (m) and the
  // grammar game of Stages 1–2 (g); the letter stands in the id (MOVE-ON-02). The database has the same rule: public.admin_progress_of
  const counts = id => !/^e\d+u\d+s\d+[egm]\d+$/.test(id);
  // done questions of one unit that count, never more than the unit has (`of`): nothing done in one unit or subject can stand for another
  const countDone = (items, of) => Math.min(of, Object.entries(items || {}).filter(([id, r]) => r && r.done && counts(id)).length);
  const byLevel = s => { const b = { E: [], M: [], H: [], C: [] }; practiceList(s).forEach(x => b[x.lvl].push(x.q)); return b; };
  // One lesson's numbers for every screen that counts Practice (dashboard, unit page, room, tracker, parent report, exit, unlock).
  // required = Core (req): the lesson completion and unlock rule (Core.secDone, the server) does not change here; the rest is optional.
  // items = a learner's st.items ({ id: { done, ok, tries } }).
  function progress(s, items) {
    const it = q => (items || {})[q.id] || {}, list = practiceList(s).filter(x => counts(x.q.id)), req = s.req || [];
    const levels = {}; LEVELS.forEach(l => { levels[l] = { n: 0, done: 0 }; });
    list.forEach(x => { levels[x.lvl].n++; if (it(x.q).done) levels[x.lvl].done++; });
    const total = list.length, correct = list.filter(x => it(x.q).ok).length, left = req.filter(q => !it(q).done);
    return { total, done: list.filter(x => it(x.q).done).length, attempted: list.filter(x => it(x.q).done || it(x.q).tries).length, correct,
      required: req.length, requiredDone: req.length - left.length, requiredLeft: left, optional: total - req.length,
      complete: !left.length, mastery: total ? Math.round(correct / total * 100) : 0, levels };
  }
  // the one sentence every screen uses for the completion rule
  const rule = p => `Complete the ${p.required} required questions to finish this lesson · ${p.total} practice questions in 4 levels`;
  return { LEVELS, POOLS, NAME, STAGES, applies: stage => STAGES.has(stage), levelOf, practiceList, counts, countDone, byLevel, progress, rule };
});
