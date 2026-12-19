/* Camday — Practice levels (browser + Node). One lesson's Practice = every question in req, prac, adv, more and ext,
   shown Easy → Medium → Hard → Challenge (docs/camday-knowledge/standards/practice-levels.md); `reserve` is never shown.
   A question's level is q.lvl when an author set it, else the first-pass rule of tools/align_inventory.py (keep the two equal:
   tests/practice-levels.test.mjs compares them). Used by: web/app.js (Practice room, Worksheet), tests. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.PracticeLevels = factory();
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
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
  const byLevel = s => { const b = { E: [], M: [], H: [], C: [] }; practiceList(s).forEach(x => b[x.lvl].push(x.q)); return b; };
  return { LEVELS, POOLS, NAME, STAGES, applies: stage => STAGES.has(stage), levelOf, practiceList, byLevel };
});
