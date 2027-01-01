// POST /api/start-test  { learnerId, unit, form, rev }
// Opens the exam room: records when the paper was first opened (kept until the paper is submitted) and returns the
// deadline, so a reload or another device keeps the same countdown. The questions are kept with the clock: they are the
// ones that are marked, whatever changes meanwhile (AB-LIVE-SITTING-02).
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
  const q = `learner_id=eq.${learnerId}&unit=eq.${unit}&form=eq.${form}`, minutes = pack.final ? pack.minutes : Rules.UNIT_MINUTES, runs = at => Date.parse(at) + minutes * 60000 + Rules.GRACE_S * 1000 >= Date.now();
  const clock = async () => ((await db(`test_starts?${q}&select=started_at`, {}, f))[0] || {}).started_at, goes = runs(await clock());
  const kept = goes && (await db(`test_papers?${q}&select=paper`, {}, f))[0], paper = kept ? kept.paper : pack.papers[form], shown = Rules.toShow(paper);
  if (rev && rev !== Rules.paperRev(shown)) return [409, { error: 'paper_changed', paper: shown }];   // the page has other questions: it takes these and asks again
  await db('test_starts?on_conflict=learner_id,unit,form', { method: 'POST', body: { learner_id: learnerId, unit, form }, prefer: 'resolution=ignore-duplicates' }, f);
  let started = await clock();
  // a paper opened earlier whose time ran out without being handed in (page closed, abandoned): this is a new sitting with a full clock
  if (!runs(started)) { started = new Date().toISOString(); await db(`test_starts?${q}`, { method: 'PATCH', body: { started_at: started } }, f); }
  if (!goes) await db('test_papers?on_conflict=learner_id,unit,form', { method: 'POST', body: { learner_id: learnerId, unit, form, paper }, prefer: 'resolution=merge-duplicates,return=minimal' }, f);
  return [200, { startedAt: started, minutes, deadline: new Date(Date.parse(started) + minutes * 60000).toISOString(), now: new Date().toISOString(), fresh: Date.now() - Date.parse(started) < 10000 }];
}

export default async function handler(req, res) {
  try { const [s, b] = await handle(req); send(res, s, b); }
  catch (e) { console.error(e); send(res, e.status && e.status < 500 ? e.status : 500, { error: 'server' }); }
}
