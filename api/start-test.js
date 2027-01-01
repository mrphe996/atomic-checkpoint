// POST /api/start-test  { learnerId, unit, form, rev }
// Opens the exam room: records when the paper was first opened (kept until the paper is submitted) and returns the
// deadline, so a reload or another device keeps the same countdown. The questions are kept with the clock: they are the
// ones that are marked, whatever changes meanwhile (AB-LIVE-SITTING-02).
import { send, readJson, getUser, db, loadUnit, loadPack, ownsLearner, Rules } from './_lib/supa.js';
import { gate, sitting } from './submit-test.js';

export async function handle(req, f = fetch) {
  if (req.method !== 'POST') return [405, { error: 'method' }];
  const user = await getUser(req, f); if (!user) return [401, { error: 'sign_in' }];
  const { learnerId, unit, form, rev } = (await readJson(req)) || {};
  const learner = await ownsLearner(user.id, learnerId, f); if (!learner) return [403, { error: 'not_your_learner' }];
  let pack; try { pack = await loadPack(unit, f); } catch (e) { return [400, { error: 'unknown_unit' }]; }
  if (!pack.papers[form]) return [400, { error: 'wrong_paper' }];
  const ask = () => gate(user, learner, learnerId, unit, form, pack, f), { no, prev } = await ask(); if (no) return no;   // before the clock is written: a paper that cannot be handed in does not start
  const minutes = pack.final ? pack.minutes : Rules.UNIT_MINUTES, mine = pack.papers[form], fits = paper => !rev || rev === Rules.paperRev(Rules.toShow(paper));
  const sit = await sitting(learnerId, unit, form, minutes * 60 + Rules.GRACE_S, f, fits(mine) ? mine : null, prev.length), paper = (sit && sit.paper) || mine;
  if (sit && sit.moved) return (await ask()).no || [409, { error: 'old_sitting' }];   // answers from another device came in at the same moment
  if (!sit || !fits(paper)) return [409, { error: 'paper_changed', paper: Rules.toShow(paper) }];   // the page has other questions: it takes these and asks again
  const at = Date.parse(sit.at);
  return [200, { startedAt: sit.at, minutes, deadline: new Date(at + minutes * 60000).toISOString(), now: new Date().toISOString(), fresh: Date.now() - at < 10000 }];
}

export default async function handler(req, res) {
  try { const [s, b] = await handle(req); send(res, s, b); }
  catch (e) { console.error(e); send(res, e.status && e.status < 500 ? e.status : 500, { error: 'server' }); }
}
