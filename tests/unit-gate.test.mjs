// The server's lock on the Unit Test, in the server's own code (supabase/functions/_shared, as deployed) with a database in memory.
// ESL 2 Unit 2 after lesson 2.2 got new questions (Codex L34, 24 Dec 2026): a new learner, one who finished with the old film, one without Practice, one with a single Core question left, one who did not finish the lesson.
// Starting the clock (start-test) and handing in (submit-test) must give the same answer, and no clock is written for a paper that cannot be handed in (Codex, 25 Dec 2026).
//   node tests/unit-gate.test.mjs          LIB=<folder of another version>/ node tests/unit-gate.test.mjs   shows what that version answers
import fs from 'node:fs'; import path from 'node:path'; import assert from 'node:assert/strict'; import { pathToFileURL, fileURLToPath } from 'node:url';
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), LIB = path.resolve(process.env.LIB || path.join(ROOT, 'supabase/functions/_shared'));
const vars = { SUPABASE_URL: 'https://fake.supabase.co', SUPABASE_ANON_KEY: 'anon', SUPABASE_SERVICE_ROLE_KEY: 'service' }; globalThis.self = globalThis; globalThis.Deno = { env: { get: k => vars[k] } };
const load = f => import(pathToFileURL(path.join(LIB, f)).href), { setUnits } = await load('supa.js'), { handle } = await load('submit-test.js'), { handle: start } = await load('start-test.js');
const U = 'stage22-unit02', C = JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', U + '.json'), 'utf8')), KID = '10000000-0000-0000-0000-000000000001', PARENT = '00000000-0000-0000-0000-00000000000a';
const slim = old => ({ sections: C.sections.map(s => ({ id: s.id, stops: old && s.id === '2.2' ? [{ id: '5.2-k1' }, { id: '5.2-k2' }] : s.stops.map(x => ({ id: x.id })), req: s.req.map(q => ({ id: q.id, obj: q.obj })), prac: s.prac.map(q => ({ id: q.id, obj: q.obj })) })), paras: {} });
const paper = [{ id: 't1', type: 'mcq', pts: 1, obj: 'O1', prompt: '?', options: [{ t: 'a', ok: true }, { t: 'b' }] }];
const done = Object.fromEntries(C.sections.flatMap(s => s.req).map(q => [q.id, { done: true, ok: true }])), noCore = Object.fromEntries(Object.entries(done).filter(([id]) => !C.sections.find(s => s.id === '2.2').req.some(q => q.id === id)));
const ok = { done: true, ok: true, tries: 1 }, video = v22 => ({ ...Object.fromEntries(C.sections.map(s => [s.id, { completed: true, stops: Object.fromEntries(s.stops.map(x => [x.id, ok])) }])), 2.2: v22 }), was = { done: true, ok: true, tries: 2, everWrong: true };
const PROFILES = {
  'new learner': [{ video: video({ completed: true, stops: { '2.2-k1': ok, '2.2-k2': ok } }), items: done }, null],
  'finished with the old film': [{ video: video({ completed: true, stops: { '5.2-k1': was, '5.2-k2': ok } }), items: done, stopsWrong: { e2u05s2k01: true } }, null],
  'lesson finished, no Practice in 2.2': [{ video: video({ completed: true, stops: { '2.2-k1': ok, '2.2-k2': ok } }), items: noCore }, 'core'],
  'one Core question of 2.2 left': [{ video: video({ completed: true, stops: { '2.2-k1': ok, '2.2-k2': ok } }), items: Object.fromEntries(Object.entries(done).filter(([id]) => id !== C.sections.find(s => s.id === '2.2').req[4].id)) }, 'core'],
  'one question answered, lesson not finished': [{ video: video({ completed: false, stops: { '2.2-k1': ok } }), items: done }, 'video']
};
async function ask(state, saved, clocks) {
  const f = async (url, { method = 'GET', body } = {}) => { const [t] = url.split('/').pop().split('?'), give = x => ({ ok: true, json: async () => x, text: async () => JSON.stringify(x) });
    if (url.includes('/auth/v1/user')) return give({ id: PARENT });
    if (method === 'POST' && t === 'attempts') { const row = { id: 'a1', created_at: new Date().toISOString(), ...JSON.parse(body) }; saved.push(row); return give([row]); }
    if (t === 'test_starts') { if (method === 'POST') clocks.push({ started_at: new Date().toISOString(), ...JSON.parse(body) }); return give(clocks); }
    return give({ learners: [{ id: KID, nickname: 'Trial', stage: 2 }], enrolments: [{ stage: 22 }], progress: [{ state }], profiles: [{ role: 'parent' }] }[t] || []); };
  const req = body => ({ method: 'POST', headers: { authorization: 'Bearer x' }, body: { learnerId: KID, unit: U, form: 'A', ...body } });
  return [await start(req({}), f), clocks.length, await handle(req({ answers: { t1: 0 }, clientKey: 'k1' }), f)];
}
let bad = 0;
for (const old of [true, false]) { setUnits({ [U]: { content: slim(old), papers: { A: paper } } });
  for (const [who, [state, kind]] of Object.entries(PROFILES)) { const before = JSON.stringify(state), saved = [], [[s0, o0], clocks, [status, out]] = await ask(state, saved, []), miss = out.missing || [];
    const good = (kind ? s0 === 409 && o0.error === 'locked' && !clocks : s0 === 200 && o0.minutes === 45 && clocks === 1) && (kind ? status === 409 && out.error === 'locked' && miss.length > 0 && miss.every(m => m.sec === '2.2' && m.kind === kind) && !saved.length : status === 201 && saved.length === 1);
    if (!good || JSON.stringify(state) !== before) bad++; console.log(good ? 'ok  ' : 'FAIL', `server data ${old ? 'as on staging now' : 'of this branch'} · ${who}: start ${s0}, clocks ${clocks} · hand in ${status}${miss.length ? ` locked, ${miss.length} missing (${miss[0].kind} ${miss[0].sec})` : ' opened'}`); } }
if (process.env.LIB) console.log(bad, 'answers differ from what this branch wants'); else assert.equal(bad, 0);
