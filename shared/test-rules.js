/* Camday — test rules shared by the server (api/) and the demo backend.
   - pass: score / 30 strictly above 70 % on the raw score (21/30 is not a pass)
   - weak objectives: below 70 % of the marks available for that objective
   - remediation: up to 3 Core/Practice questions per weak objective, wrong-before first
   - unlock check: every section video watched + every Core question done + the unit experiment (Science); the page, the start and the hand-in all ask it */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./grade-core.js'));
  else root.TestRules = factory(root.GradeCore);
})(typeof self !== 'undefined' ? self : this, function (G) {
  'use strict';
  const PASS = 0.7, MAX = 30;
  const UNIT_MINUTES = 45, GRACE_S = 120, LATE_S = 86400;   // exam room: 45 minutes per Unit Test (+2 min grace for the network); answers that come late are taken for a day after the start, not for ever (START-OLD-01)
  // may these answers still be handed in? started: when the clock of the paper began, as the server wrote it down; at: the start of the sitting they belong to (a page from before 31 December 2026 does not say).
  // No, when there is no clock (handed in or left in another tab or on another device), when the paper was opened anew since, and a day after the start. The new sitting and its clock stay as they are (SIT-BIND-01, START-OLD-02)
  const sittingOpen = (started, at) => !!started && Date.now() - Date.parse(started) < LATE_S * 1000 && (at == null || Math.abs(Date.parse(started) - Number(at)) <= 1000);
  // the version of a paper as a learner sees it: page and server each make it from their own copy, so a page with other questions than the ones that will be marked is noticed before its clock starts (AB-LIVE-SITTING-01)
  const sorted = (_, v) => (v && typeof v === 'object' && !Array.isArray(v) ? Object.fromEntries(Object.entries(v).sort(([a], [b]) => (a < b ? -1 : 1))) : v);
  const paperRev = qs => { let h = 2166136261; for (const c of JSON.stringify(qs, sorted)) h = Math.imul(h ^ c.codePointAt(0), 16777619); return (h >>> 0).toString(36); };
  const toShow = paper => paper.filter(q => !q.voided).map(G.stripKeys);   // without the keys. voided: taken away by an admin, stands on no page
  const oneRev = ({ diff, obj, skill, ...q }) => paperRev([q]);   // the version of one question, without what a learner does not see; the page asks it with its own copy
  const readsAs = q => oneRev(G.stripKeys(q));   // the same from a question with its keys
  // each mark knows its question: how it read, for which goal and section. A question can be replaced under the same code; the marks that stand are never counted for another goal or total (AB-HISTORY-REV-01, AB-HISTORY-AGG-01)
  const stamp = (per, paper) => paper.forEach(q => Object.assign(per[q.id], { v: readsAs(q), obj: q.obj, sec: q.sec }));
  const OPEN_UNITS = ['stage7-unit03'];             // test phase: every section and the Unit Test of these units open at once
  // ESL Stages 7–9 (keys 27–29) are a plain Secondary course: no forced order, every section and the Unit Test open
  const isOpen = unit => OPEN_UNITS.includes(unit) || /^stage2[7-9]-/.test(String(unit || ''));
  const hasExp = unit => /^stage[1-9]-unit/.test(String(unit || ''));   // every Science unit ends with an experiment (the list is in web/exp.js; tests/unit-gate.test.mjs compares the two)
  const isPass = (score, max = MAX) => score / max > PASS;
  // what a family may try before it pays (owner, 29 Dec 2026; 2 Jan 2027: a visitor sees the whole of Unit 3, not Unit 1): everybody every lesson of GUEST_UNITS in every course, and still the first lesson of the free units, as the terms say; an account the whole of FREE_UNITS, the Unit Test too, in the courses of mayTry. The page, the servers of the tests and the film gate (tools/media-open.mjs) read this one rule (TRY-RIGHT-01)
  const GUEST_UNITS = [3], FREE_UNITS = [1, 3], forAll = lesson => GUEST_UNITS.includes(parseInt(lesson)) || FREE_UNITS.some(u => lesson === u + '.1');
  const isFreeUnit = unit => FREE_UNITS.includes(Number((/^stage\d+-unit(\d+)$/.exec(String(unit || '')) || [])[1]));
  // course: 7 Science, 17 Mathematics, 27 English. Only the learner's own Stage; a school's student has the subjects of the school only
  const mayTry = (learner, course) => course % 10 === (learner.stage || 7) && !learner.org_id;
  // a plan runs until its end and not until the row says "expired": the job that writes this comes once an hour (PLAN-END-01). The page and the servers of the tests and papers ask here, the film gate asks public.media_access, which says the same
  const running = e => (e.status || 'active') === 'active' && !(Date.parse(e.expires_at) <= Date.now());

  // another Stage opens with 70 % of the practice and of the Unit Tests (api: have >= ceil(need * 0.7)): counted, never compared as a rounded percentage; pct is only for the page (MOVE-ON-01)
  const MOVE_ON = 70, moveOn = (done, total) => ({ ok: total > 0 && done * 100 >= total * MOVE_ON, left: Math.max(0, Math.ceil(total * MOVE_ON / 100) - done), pct: total ? Math.min(100, Math.floor(done * 100 / total)) : 0 });

  /* ---------- XP and levels (motivation; the end-of-year exam needs FINAL_LEVEL) ---------- */
  const FINAL_LEVEL = 10;
  const pts = r => 2 + Math.round((r.score == null ? (r.ok ? 1 : 0) : r.score) * 10);   // the points of one finished question
  function xpOfState(state) {           // one unit's saved progress → XP (extra: review – a question that came into a lesson after it was finished, or one answered before and done again in a drill)
    state = state || {}; let x = 0;
    for (const r of Object.values(state.items || {})) if (r && r.done) x += Math.max(pts(r), r.bank || 0);   // bank: what the Question Bank had given for it; points that were received never fall (POINTS-FALL-01)
    for (const v of Object.values(state.video || {})) { if (!v) continue; if (v.completed) x += 20; for (const t of Object.values(v.stops || {})) if (t && t.done && !t.extra) x += t.ok && t.tries === 1 ? 10 : 5; }
    x += (state.ws || []).length * 5;
    // Question Bank / revision drills: each question counts once, and only if not already counted above
    const items = state.items || {}, seen = {};
    for (const [k, r] of Object.entries(state.drill || {})) { const q = k.slice(k.indexOf(':') + 1); if (!r || !r.done || r.extra || (items[q] && items[q].done) || seen[q]) continue; seen[q] = 1; x += pts(r); }
    return x;
  }
  const xpTotal = (states, passes) => Object.values(states || {}).reduce((a, s) => a + xpOfState(s), 0) + (passes || 0) * 100;
  const xpForLevel = L => 50 * L * (L - 1);       // level 2 at 100 XP, level 10 at 4 500 XP
  const levelOf = xp => Math.max(1, Math.floor((1 + Math.sqrt(1 + xp / 12.5)) / 2));

  // sat: papers of this unit handed in before – the experiments came on 12 Dec 2026, and nobody who had sat the test is sent back to one
  function missingForTest(content, state, unit, sat) {
    if (unit && isOpen(unit)) return [];
    const out = []; state = state || {}; const video = state.video || {}, items = state.items || {};
    for (const s of content.sections) {
      if (!(video[s.id] || {}).completed) out.push({ kind: 'video', sec: s.id });   // as Core.videoDone: a finished lesson stays finished when its questions change
      s.req.forEach((q, i) => { if (!(items[q.id] || {}).done) out.push({ kind: 'core', sec: s.id, idx: i, id: q.id }); });
    }
    if (hasExp(unit) && !sat && !(state.exp || {}).done) out.push({ kind: 'exp' });
    return out;
  }

  function pickRemediation(content, weak, state) {
    const items = (state && state.items) || {}; const out = [];
    weak.forEach(o => {
      const pool = []; content.sections.forEach(s => s.req.concat(s.prac).forEach(q => { if (q.obj === o) pool.push(q); }));
      pool.sort((a, b) => ((items[b.id] || {}).everWrong ? 1 : 0) - ((items[a.id] || {}).everWrong ? 1 : 0));
      pool.slice(0, 3).forEach(q => out.push(q.id));
    });
    return out.slice(0, 9);
  }

  /* Complete an attempt once every mark is known. Mutates and returns a. */
  const paperMax = paper => paper.reduce((s, q) => s + (q.pts || 0), 0) || MAX;   // 30 for the standard paper, 40 for the ESL four-section papers
  /* marks per paper section (Listening, Reading, …): null while a written answer there waits for a marker */
  function bySection(paper, per) {
    const out = {}; paper.forEach(q => { if (!q.sec) return; const p = per[q.id] || {}; const o = out[q.sec] = out[q.sec] || { got: 0, max: 0, wait: false }; o.max += q.pts; if (p.pts == null) o.wait = true; else o.got += p.pts; });
    return Object.keys(out).length ? out : null;
  }
  function finalize(a, paper, content, state) {
    a.bySec = bySection(paper, a.per);
    if (a.pending.some(id => a.per[id].pts == null)) { a.status = 'pending'; a.score = null; a.max = paperMax(paper); return a; }
    a.score = Math.round(Object.values(a.per).reduce((s, p) => s + p.pts, 0) * 100) / 100;
    const max = paperMax(paper); a.max = max; a.pct = a.score / max * 100; a.passed = isPass(a.score, max); a.status = 'final';
    a.byObj = {};
    paper.forEach(q => { const o = (a.byObj[q.obj] = a.byObj[q.obj] || { got: 0, max: 0 }); o.got += a.per[q.id].pts; o.max += q.pts; });
    a.weak = Object.keys(a.byObj).filter(k => a.byObj[k].got / a.byObj[k].max < PASS);
    if (!a.passed) {
      if (!a.weak.length) a.weak = Object.keys(a.byObj).sort((x, y) => a.byObj[x].got / a.byObj[x].max - a.byObj[y].got / a.byObj[y].max).slice(0, 2);
      a.remed = pickRemediation(content, a.weak, state);
    } else a.remed = [];
    return a;
  }

  /* Build a fresh attempt from answers (marks every automatic item). */
  function mark(paper, answers, meta) {
    const r = G.scoreTest(paper, answers);
    const a = Object.assign({ ts: Date.now(), answers: JSON.parse(JSON.stringify(answers)), per: r.per, auto: r.auto, pending: r.pending, status: r.pending.length ? 'pending' : 'final' }, meta);
    return a;
  }
  /* The questions an attempt was marked on. A question can move to the other paper, be replaced or go later; the attempt keeps its own (AB-MOVE-01), with the marks, the goal and the section of that day.
     One that stands in no paper any more: type 'gone', without words. */
  function paperOf(papers, form, per) {
    const now = papers[form] || [], has = q => (per || {})[q.id], no = q => +(/q(\d+)/.exec(q.id) || [0, 0])[1], all = Object.values(papers).filter(Array.isArray).flat();
    const own = now.every(has) ? now : all.filter(has).sort((a, b) => no(a) - no(b)); if (!own.length) return now;
    const gone = Object.keys(per || {}).filter(id => per[id].v && !own.some(q => q.id === id)).map(id => all.find(q => q.id === id) || { id, type: 'gone', prompt: '' });
    return own.concat(gone).map(q => { const p = has(q); return p && p.v ? { ...q, pts: p.max, obj: p.obj || q.obj, sec: p.obj ? p.sec : q.sec } : q; });
  }
  /* What the learner sees after submitting: correct answers + the reasoning, item by item. */
  function solutions(paper) { return Object.fromEntries(paper.map(q => [q.id, { answer: G.answerText(q), reason: q.reason || q.model || '' }])); }
  const nextForm = n => (n % 2 === 0 ? 'A' : 'B');

  /* end-of-year exam: score by unit, pass strictly above `pass` (e.g. 0.6), no review questions */
  function finalizeFinal(a, paper, max, pass) {
    if (a.pending.some(id => a.per[id].pts == null)) { a.status = 'pending'; a.score = null; return a; }
    a.score = Math.round(Object.values(a.per).reduce((s, p) => s + p.pts, 0) * 100) / 100;
    a.pct = a.score / max * 100; a.passed = a.score / max > pass; a.status = 'final';
    a.byObj = {}; paper.forEach(q => { const o = (a.byObj[q.obj] = a.byObj[q.obj] || { got: 0, max: 0 }); o.got += a.per[q.id].pts; o.max += q.pts; });
    a.weak = Object.keys(a.byObj).filter(k => a.byObj[k].got / a.byObj[k].max < 0.5); a.remed = [];
    return a;
  }
  const isFinal = unit => /-(final|cp)$|^ch-/.test(String(unit));   // ch-*: Maths Challenge papers

  return { paperMax, bySection, PASS, MAX, UNIT_MINUTES, GRACE_S, LATE_S, sittingOpen, paperRev, toShow, oneRev, readsAs, stamp, OPEN_UNITS, isOpen, GUEST_UNITS, FREE_UNITS, forAll, isFreeUnit, mayTry, running, FINAL_LEVEL, isPass, MOVE_ON, moveOn, missingForTest, pickRemediation, finalize, finalizeFinal, isFinal, mark, paperOf, solutions, nextForm, pts, xpOfState, xpTotal, xpForLevel, levelOf };
});
