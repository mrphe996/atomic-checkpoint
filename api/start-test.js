// POST /api/start-test  { learnerId, unit, form, rev }
// Opens the exam room: records when the paper was first opened (kept until the paper is submitted) and returns the
// deadline, so a reload or another device keeps the same countdown.
import { send, readJson, getUser, db, loadUnit, loadPack, ownsLearner, Rules } from './_lib/supa.js';
import { gate } from './submit-test.js';

export async function handle(req, f = fetch) {
  if (req.method !== 'POST') return [405, { error: 'method' }];
  const user = await getUser(req, f); if (!user) return [401, { error: 'sign_in' }];
  const { learnerId, unit, form, rev } = (await readJson(req)) || {};
  const learner = await ownsLearner(user.id, learnerId, f); if (!learner) return [403, { error: 'not_your_learner' }];
  let pack; try { pack = await loadPack(unit, f); } catch (e) { return [400, { error: 'unknown_unit' }]; }
  if (!pack.papers[form]) return [400, { error: 'wrong_paper' }];
  const { no } = await gate(user, learner, learnerId, unit, form, pack, f); if (no) return no;   // before the clock is written: a paper that cannot be handed in does not start
  if (rev && rev !== Rules.paperRev(pack.papers[form])) return [409, { error: 'paper_changed' }];   // the page still shows the questions of before a change: it fetches the new ones and asks again
  await db('test_starts?on_conflict=learner_id,unit,form', { method: 'POST', body: { learner_id: learnerId, unit, form }, prefer: 'resolution=ignore-duplicates' }, f);
  const q = `test_starts?learner_id=eq.${learnerId}&unit=eq.${unit}&form=eq.${form}`;
  const r = await db(`${q}&select=started_at`, {}, f);
  const minutes = pack.final ? pack.minutes : Rules.UNIT_MINUTES;
  let started = r[0].started_at;
  // a paper opened earlier whose time ran out without being handed in (page closed, abandoned): this is a new sitting with a full clock
  if (Date.parse(started) + minutes * 60000 + Rules.GRACE_S * 1000 < Date.now()) { started = new Date().toISOString(); await db(q, { method: 'PATCH', body: { started_at: started } }, f); }
  return [200, { startedAt: started, minutes, deadline: new Date(Date.parse(started) + minutes * 60000).toISOString(), now: new Date().toISOString(), fresh: Date.now() - Date.parse(started) < 10000 }];
}

export default async function handler(req, res) {
  try { const [s, b] = await handle(req); send(res, s, b); }
  catch (e) { console.error(e); send(res, e.status && e.status < 500 ? e.status : 500, { error: 'server' }); }
}
