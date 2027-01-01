// POST /api/submit-test  { learnerId, unit, form, answers, clientKey, meta: { leaves, auto } }
// Marks a Unit Test or an end-of-year exam on the server: answer keys never reach the browser before submission.
// The exam room is timed from the moment the paper was opened (api/start-test.js).
import { send, readJson, getUser, db, loadUnit, loadPack, ownsLearner, Rules, rowToAttempt, may } from './_lib/supa.js';
import { hide } from './_lib/hide.js';
import { aiGrade, confident } from './ai-mark.js';
import { isChallenge, practised } from './challenge.js';

const stageOf = unit => Number((String(unit).match(/^stage(\d+)/) || [0, 0])[1]);
export async function hasStage(learner, unit, f) {
  const s = stageOf(unit); if (!s) return true;   // one stage per learner: only the courses they bought (sign-up no longer opens a course for free)
  try { await db('rpc/expire_if_idle', { method: 'POST', body: { p_learner: learner.id } }, f); } catch (e) { }   // a year without study closes bought courses
  return (await db(`enrolments?learner_id=eq.${learner.id}&stage=eq.${s}&select=status,expires_at`, {}, f) || []).some(Rules.running);
}
// the free units of the learner's own stage may be tried without a plan, the Unit Test too
export const mayTry = (learner, unit) => Rules.isFreeUnit(unit) && Rules.mayTry(learner, stageOf(unit));
export async function learnerXp(learnerId, f) {
  const rows = await db(`progress?learner_id=eq.${learnerId}&select=unit,state`, {}, f);
  const passes = await db(`unit_results?learner_id=eq.${learnerId}&select=unit`, {}, f);
  return Rules.xpTotal(Object.fromEntries((rows || []).filter(r => !Rules.isFinal(r.unit)).map(r => [r.unit, r.state])), (passes || []).length);
}

// admins (profiles.role = 'admin') can open and sit every course to check it
export async function isStaff(userId, f) {
  try { const r = await db(`profiles?id=eq.${userId}&select=role`, {}, f); return Array.isArray(r) && r[0] && r[0].role === 'admin'; } catch (e) { return false; }
}
// accounts flagged as testers (public.testers, staff-only) skip the learning-order, level and review locks
export async function isTester(learnerId, f) {
  try { const r = await db(`testers?learner_id=eq.${learnerId}&select=learner_id`, {}, f); return Array.isArray(r) && r.length > 0; } catch (e) { return false; }
}

// Who may sit this paper now. The clock (start-test) and the answers (submit-test) ask the same question, so no clock starts for a paper that cannot be handed in (GATE-START-01).
// sent (hand-in only): the same answers sent twice are answered first, with the marks that stand, whatever has ended meanwhile (PLAN-SENT-01).
export async function gate(user, learner, learnerId, unit, form, pack, f, sent) {
  const tester = await isTester(learnerId, f), no = (error, more) => ({ no: [409, { error, ...more }] });
  const prev = await db(`attempts?learner_id=eq.${learnerId}&unit=eq.${unit}&order=n.asc`, {}, f), last = prev[prev.length - 1], same = sent && sent(prev); if (same) return { no: same };
  // courses are bought once (no subscription): access is the learner's active enrolment. A plan that ends in the middle of a test does not take the answers away: the paper that is open may go on and be handed in, also late (the computer slept: it is marked as over time, as with a plan that runs). A new clock needs the time of the old one
  const open = async () => { const r = await db(`test_starts?learner_id=eq.${learnerId}&unit=eq.${unit}&form=eq.${encodeURIComponent(form)}&select=started_at`, {}, f); return !!(r && r[0]) && Date.now() - Date.parse(r[0].started_at) < (sent ? Rules.LATE_S : (pack.final ? pack.minutes : Rules.UNIT_MINUTES) * 60 + Rules.GRACE_S) * 1000; };
  if (!mayTry(learner, unit) && !(await hasStage(learner, unit, f)) && !tester && !(await isStaff(user.id, f)) && !(await open())) return { no: [402, { error: 'not_enrolled' }] };
  // Maths Challenge: a paper practised question by question (solutions seen) cannot then be sat as a timed paper
  if (isChallenge(unit) && pack.papers[form] && await practised(learnerId, unit, form, f)) return no('practised');
  if (last && last.status === 'pending') return no('awaiting_marking');
  if (pack.final) {
    if (!pack.papers[form]) return no('wrong_paper');
    if (prev.some(r => r.form === form)) return no('paper_done');
    const xp = await learnerXp(learnerId, f);
    if (!tester && Rules.levelOf(xp) < pack.level) return no('level_required', { level: pack.level, have: Rules.levelOf(xp) });
    return { prev, state: {} };
  }
  const prog = await db(`progress?learner_id=eq.${learnerId}&unit=eq.${unit}&select=state`, {}, f), state = (prog[0] && prog[0].state) || {};
  const missing = Rules.missingForTest(pack.content, state, unit, prev.length);
  if (missing.length && !tester && !(sent && await open())) return no('locked', { missing });   // the start has asked this: a question that came into a lesson meanwhile does not shut out the answers (RELEASE-MID-01)
  if (prev.some(r => r.status === 'final' && r.passed)) return no('already_passed');
  if (last && last.status === 'final' && !last.passed) {
    const left = (last.remed || []).filter(id => !(((state.rem || {})[`rem${last.n}:${id}`]) || {}).done);
    if (left.length && !tester) return no('review_first', { left });
  }
  const expected = Rules.nextForm(prev.length);
  return form === expected ? { prev, state } : no('wrong_paper', { expected });
}

// The sitting that runs, { at, paper }: its clock and the questions it was opened with; null when there is none, or none that young. With a paper a new one begins when none runs, clock and questions in one step:
// who comes second, from another device or page, gets the questions of the first (AB-SNAPSHOT-RACE-01). paper is null for a sitting from before 1 January 2027
// { moved: true }: a paper of this unit has come in since the gate saw seen of them (AB-RENEW-HANDIN-01). The questions are kept as text: as data the database would put the fields of a picture in another order
export async function sitting(learnerId, unit, form, seconds, f, paper = null, seen = 0) {
  const s = await db('rpc/open_sitting', { method: 'POST', body: { p_learner: learnerId, p_unit: unit, p_form: form, p_run: seconds + ' seconds', p_paper: paper && JSON.stringify(paper), p_n: seen } }, f);
  return s && { ...s, paper: typeof s.paper === 'string' ? JSON.parse(s.paper) : s.paper };
}

export async function handle(req, f = fetch) {
  if (req.method !== 'POST') return [405, { error: 'method' }];
  const user = await getUser(req, f); if (!user) return [401, { error: 'sign_in' }];
  const b = await readJson(req);
  const { learnerId, unit, form, answers, clientKey, meta } = b || {};
  const leaves = Math.max(0, Math.min(99, Math.floor(Number((meta || {}).leaves) || 0))), autoSub = !!(meta && meta.auto);
  if (!answers || typeof answers !== 'object' || !clientKey || String(clientKey).length > 64) return [400, { error: 'bad_request' }];
  const learner = await ownsLearner(user.id, learnerId, f); if (!learner) return [403, { error: 'not_your_learner' }];
  let pack; try { pack = await loadPack(unit, f); } catch (e) { return [400, { error: 'unknown_unit' }]; }
  const ask = () => gate(user, learner, learnerId, unit, form, pack, f, rows => { const same = rows.find(r => r.client_key === clientKey);
    return same && [200, { attempt: rowToAttempt(same), solutions: Rules.solutions(Rules.paperOf(pack.papers, same.form, same.per).filter(q => (same.per[q.id] || {}).v === Rules.readsAs(q))), duplicate: true }]; });
  const { no, prev, state } = await ask(); if (no) return no;

  // exam-room timing: from the moment the paper was opened
  const limit = (pack.final ? pack.minutes : Rules.UNIT_MINUTES) * 60;
  const sit = await sitting(learnerId, unit, form, Rules.LATE_S, f), startedAt = sit ? sit.at : null;
  if (!Rules.sittingOpen(startedAt, (meta || {}).at)) return [409, { error: 'old_sitting' }];
  const duration = Math.round((Date.now() - Date.parse(startedAt)) / 1000);

  // marked on the questions that were given out at the start (AB-LIVE-SITTING-02). One that still reads the same takes the key of today: an admin has put it right.
  // One that is taken away gives its marks to everybody, whatever it reads now; so does one that was away at the start and is back: nobody saw it (WITHDRAW-WORDS-01)
  const today = pack.papers[form], paper = sit.paper ? sit.paper.map(q => { const x = today.find(x => x.id === q.id); return !x || q.voided ? q : x.voided ? { ...q, voided: true } : Rules.readsAs(x) === Rules.readsAs(q) ? x : q; }) : today;
  // paragraph questions: marked by AI against the mark scheme; a confident mark is final, otherwise a teacher marks it with the AI suggestion
  const ans = { ...answers }; let marked = paper;
  const paras = paper.filter(q => q.type === 'para' && !q.voided && typeof answers[q.id] === 'string' && answers[q.id].trim());
  if (paras.length && await may(learnerId, 'ai_text', f)) {   // no yes to AI: a teacher marks it, as before AI
    const res = await Promise.all(paras.map(q => aiGrade(q, hide(answers[q.id], learner).slice(0, 3000), f)));
    const sure = new Set();
    paras.forEach((q, i) => { const g = res[i]; if (g.ai) { ans[q.id] = { text: String(answers[q.id]), ai: g.ai, conf: g.confidence, fb: g.fb || '' }; if (confident(g)) sure.add(q.id); } });
    marked = paper.map(q => (sure.has(q.id) ? { ...q, teacher: false } : q));
  }
  const raw = Rules.mark(marked, ans, { n: prev.length + 1, form });
  for (const q of marked) if (q.type === 'para' && ans[q.id] && ans[q.id].ai && raw.per[q.id]) raw.per[q.id].ai = !q.teacher ? 'final' : 'suggest';
  for (const q of paper) raw.per[q.id].v = Rules.readsAs(q);   // the results page says so when the question reads otherwise by then (AB-HISTORY-REV-01)
  const a = pack.final ? Rules.finalizeFinal(raw, paper, pack.max, pack.pass) : Rules.finalize(raw, paper, pack.content, state);
  const row = { learner_id: learnerId, unit, n: a.n, form, client_key: clientKey, answers: a.answers, per: a.per, auto: a.auto,
    score: a.score, pct: a.pct, status: a.status, passed: a.status === 'final' ? a.passed : null, by_obj: a.byObj || null, weak: a.weak || null, remed: a.remed || null,
    finalised_at: a.status === 'final' ? new Date().toISOString() : null, started_at: startedAt, duration_s: duration, overtime: duration > limit + Rules.GRACE_S, leaves, auto_submitted: autoSub };
  // the clock goes and the marks come in one step. Not any more when the paper was handed in meanwhile, here or elsewhere (the same answers sent twice get the marks that stand), or opened anew on another device (AB-RENEW-HANDIN-01)
  const saved = await db('rpc/close_sitting', { method: 'POST', body: { p_at: startedAt, p_row: row } }, f);
  return saved ? [201, { attempt: rowToAttempt(saved), solutions: Rules.solutions(paper) }] : (await ask()).no || [409, { error: 'old_sitting' }];
}

export default async function handler(req, res) {
  try { const [s, b] = await handle(req); send(res, s, b); }
  catch (e) { console.error(e); send(res, e.status && e.status < 500 ? e.status : 500, { error: 'server' }); }
}
