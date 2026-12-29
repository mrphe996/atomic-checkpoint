// The server's lock on the Unit Test, in the server's own code (supabase/functions/_shared, as deployed) with a database in memory.
// ESL 2 Unit 2 after lesson 2.2 got new questions (Codex L34, 24 Dec 2026): a new learner, one who finished with the old film, one without Practice, one with a single Core question left, one who did not finish the lesson.
// Starting the clock (start-test) and handing in (submit-test) must give the same answer, and no clock is written for a paper that cannot be handed in (Codex, 25 Dec 2026).
// Second half: the page (web/core.js), the preview server (web/backend.js) and that server code give one answer for every unit and every situation; the unit experiment of Science is part of it.
//   node tests/unit-gate.test.mjs          LIB=<folder of another version>/ node tests/unit-gate.test.mjs   shows what that version answers
import fs from 'node:fs'; import path from 'node:path'; import assert from 'node:assert/strict'; import vm from 'node:vm'; import { pathToFileURL, fileURLToPath } from 'node:url';
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), LIB = path.resolve(process.env.LIB || path.join(ROOT, 'supabase/functions/_shared'));
const vars = { SUPABASE_URL: 'https://fake.supabase.co', SUPABASE_ANON_KEY: 'anon', SUPABASE_SERVICE_ROLE_KEY: 'service' }; globalThis.self = globalThis; globalThis.Deno = { env: { get: k => vars[k] } };
const load = f => import(pathToFileURL(path.join(LIB, f)).href), { setUnits } = await load('supa.js'), { handle } = await load('submit-test.js'), { handle: start } = await load('start-test.js');
const U = 'stage22-unit02', C = JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', U + '.json'), 'utf8')), KID = '10000000-0000-0000-0000-000000000001', PARENT = '00000000-0000-0000-0000-00000000000a';
const slim = (old, c = C) => ({ sections: c.sections.map(s => ({ id: s.id, stops: old && s.id === '2.2' ? [{ id: '5.2-k1' }, { id: '5.2-k2' }] : s.stops.map(x => ({ id: x.id })), req: s.req.map(q => ({ id: q.id, obj: q.obj })), prac: s.prac.map(q => ({ id: q.id, obj: q.obj })) })), paras: {} });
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
async function ask(state, saved, clocks, unit = U, form = 'A', course = 22, stage = 2) {
  const f = async (url, { method = 'GET', body } = {}) => { const [t] = url.split('/').pop().split('?'), give = x => ({ ok: true, json: async () => x, text: async () => JSON.stringify(x) });
    if (url.includes('/auth/v1/user')) return give({ id: PARENT });
    if (method === 'POST' && t === 'attempts') { const row = { id: 'a1', created_at: new Date().toISOString(), ...JSON.parse(body) }; saved.push(row); return give([row]); }
    if (t === 'test_starts') { if (method === 'POST') clocks.push({ started_at: new Date().toISOString(), ...JSON.parse(body) }); return give(clocks); }
    return give({ learners: [{ id: KID, nickname: 'Trial', stage }], enrolments: course ? [{ stage: course }] : [], progress: [{ state }], profiles: [{ role: 'parent' }], attempts: saved }[t] || []); };
  const req = body => ({ method: 'POST', headers: { authorization: 'Bearer x' }, body: { learnerId: KID, unit, form, ...body } });
  return [await start(req({}), f), clocks.length, await handle(req({ answers: { t1: 0 }, clientKey: 'k1' }), f)];
}
let bad = 0, n = 0; const check = (good, line) => { n++; if (!good) bad++; console.log(good ? 'ok  ' : 'FAIL', line); };
for (const old of [true, false]) { setUnits({ [U]: { content: slim(old), papers: { A: paper } } });
  for (const [who, [state, kind]] of Object.entries(PROFILES)) { const before = JSON.stringify(state), saved = [], [[s0, o0], clocks, [status, out]] = await ask(state, saved, []), miss = out.missing || [];
    const good = (kind ? s0 === 409 && o0.error === 'locked' && !clocks : s0 === 200 && o0.minutes === 45 && clocks === 1) && (kind ? status === 409 && out.error === 'locked' && miss.length > 0 && miss.every(m => m.sec === '2.2' && m.kind === kind) && !saved.length : status === 201 && saved.length === 1);
    check(good && JSON.stringify(state) === before, `server data ${old ? 'as on staging now' : 'of this branch'} · ${who}: start ${s0}, clocks ${clocks} · hand in ${status}${miss.length ? ` locked, ${miss.length} missing (${miss[0].kind} ${miss[0].sec})` : ' opened'}`); } }

/* ---------- the page, the preview server and the live server: one answer ---------- */
const read = f => fs.readFileSync(path.join(ROOT, 'web', f), 'utf8'), json = f => JSON.parse(read(`content/${f}.json`)), SCI = 'stage8-unit01', OPEN = 'stage7-unit03';
async function browser(D) {   // the page's own files without a screen; D = what the preview server has kept in this browser
  const kept = new Map(D ? [['atomic.v2', JSON.stringify(D)]] : []), none = () => { }, box = { getItem: k => (kept.has(k) ? kept.get(k) : null), setItem: (k, v) => kept.set(k, String(v)), removeItem: k => kept.delete(k) };
  const w = { console, crypto, TextEncoder, setTimeout: none, clearTimeout: none, setInterval: none, addEventListener: none, dispatchEvent: none, document: { addEventListener: none }, localStorage: box, sessionStorage: { getItem: () => null, setItem: none, removeItem: none },
    QE: { TYPE_VI: {} }, fetch: async u => ({ ok: true, json: async () => (u.startsWith('content/demo/') ? { papers: { A: paper, B: paper } } : JSON.parse(read(u))) }) };
  w.window = w.self = w; vm.createContext(w); for (const f of ['shared/grade-core.js', 'shared/test-rules.js', 'backend.js', 'core.js', 'exp.js']) vm.runInContext(read(f), w, { filename: f });
  if (D) await w.Core.boot(); return Object.assign(w, { store: () => JSON.parse(kept.get('atomic.v2')) });
}
async function learner() {   // a new account with the nine Science courses
  const w = await browser(), { Core, Backend } = w; await Backend.signUp({ email: 'gate@example.com', password: 'password123', name: 'Ana', birthYear: 2008, stage: 7 }); await Core.boot();
  Backend.devMultiStage(Core.cur().id); for (let g = 1; g <= 9; g++) await Core.enrol(g, '0'); return w;
}
const code = p => p.then(() => 'opened', e => e.code || String(e));
// one learner in front of one unit: what the page shows, then what the preview server and the live server say at the start and at the hand-in, and what each of them wrote down. The preview server still has an older copy of the work (another tab saved it): the start must send the page's own, as the hand-in does
async function answers({ Core, store }, form = 'A', course = Core.STAGE, stage = 2) {
  const st = Core.cur(), unit = Core.UNIT, page = Core.testState(st), had = st.test.attempts.length, saved = JSON.parse(JSON.stringify(st.test.attempts));
  setUnits({ [unit]: { content: slim(false, json(unit)), papers: { A: paper, B: paper } } });
  const [[s0, o0], clocks, [s1, o1]] = await ask(JSON.parse(JSON.stringify(st)), saved, [], unit, form, course, stage);
  const p0 = await code(Core.startClock(unit, form)), c0 = Object.keys(store().starts || {}).filter(k => k.includes(unit)).length, p1 = await code(Core.submitTest(st, form, { t1: 1 }, 'new')), sat = ((store().attempts[st.id] || {})[unit] || []).length;
  return { page: page.state + (page.form || '') + (page.miss ? ' ' + page.miss.map(x => x.route) : ''), says: [p0, p1, s0 === 200 ? 'opened' : o0.error, s1 === 201 ? 'opened' : o1.error], wrote: [c0, sat - had, clocks, saved.length - had] };
}
const same = (a, page, answer) => a.page === page && a.says.every(x => x === answer) && a.wrote.every(x => x === (answer === 'opened' ? 1 : 0));
const line = a => `page ${a.page} · preview ${a.says.slice(0, 2).join('/')} · live ${a.says.slice(2).join('/')} · clocks ${a.wrote[0]}/${a.wrote[2]}`;
const finished = c => ({ video: Object.fromEntries(c.sections.map(s => [s.id, { completed: true, stops: Object.fromEntries(s.stops.map(x => [x.id, ok])) }])), items: Object.fromEntries(c.sections.flatMap(s => s.req).map(q => [q.id, { done: true, ok: true }])), rem: {} });

// the shared rule knows the Science units by their name; web/exp.js has the list
{ const { Core, CamExp, TestRules } = await browser(), units = Core.STAGES.flatMap(g => json('stage' + g).units.map(u => u.id)), has = units.filter(id => CamExp.get(id)), listed = read('exp.js').match(/^\s*'stage\d+-unit\d+': \{ title/gm).length;
  const asks = id => TestRules.missingForTest({ sections: [] }, {}, id).some(x => x.kind === 'exp'), off = units.filter(id => id !== OPEN && asks(id) !== has.includes(id));
  check(!off.length && has.length === listed && has.includes(OPEN) && !asks(OPEN), `the shared rule asks for an experiment in the units of web/exp.js and nowhere else: ${units.length} units, ${has.length} with one, ${off.length} differ ${off.slice(0, 3)}`); }

for (const [exp, page, answer] of [[{ done: false, tries: 1, missions: {} }, 'locked xp', 'locked'], [{ done: true }, 'readyA', 'opened']]) {
  const w = await learner(); for (let g = 1; g <= 9; g++) { await w.Core.switchStage(g); const ids = w.Core.INDEX.units.filter(u => w.CamExp.get(u.id) && u.id !== OPEN), off = [];
    for (const u of ids) { await w.Core.switchUnit(u.n); Object.assign(w.Core.cur(), finished(w.Core.C), { exp }); const a = await answers(w); if (!same(a, page, answer)) off.push(`${u.id}: ${line(a)}`); }
    check(!off.length, `Science ${g}, lessons and Core questions done, the experiment ${exp.done ? '' : 'not '}done: ${ids.length - off.length} of ${ids.length} units ${answer} on the page, at the start and at the hand-in${off.length ? ' · ' + off[0] : ''}`); }
}
for (const exp of [undefined, { done: true }]) { const w = await learner(); await w.Core.switchUnit(3); w.Core.cur().exp = exp; const a = await answers(w);
  check(same(a, 'readyA', 'opened'), `Science 7 Unit 3, the open trial unit, asks for nothing, the experiment ${exp ? '' : 'not '}done: ${line(a)}`); }

const all = finished(json(SCI)), xp = { exp: { done: true } }, [s1] = json(SCI).sections, REM = [s1.req[0].id, s1.prac[0].id], reviewed = { rem: Object.fromEntries(REM.map(id => [`rem1:${id}`, { done: true }])) };
const less = (k, id) => ({ [k]: Object.fromEntries(Object.entries(all[k]).filter(([x]) => x !== id)) }), noCore1 = less('items', s1.req[2].id), noLesson = less('video', s1.id);
const sat = x => [{ id: 'a0', n: 1, form: 'A', ts: 1, created_at: '2026-12-01T00:00:00Z', per: {}, answers: {}, auto: 0, weak: [], remed: [], ...x }], failed = sat({ status: 'final', passed: false, remed: REM }), waiting = sat({ status: 'pending', passed: null }), passed = sat({ status: 'final', passed: true, pct: 100, score: 1 });
const base = await learner(), lid = base.Core.cur().id;
for (const [who, state, prev, page, answer, form, course, stage, unit = 1] of [   // course null: nothing bought, a learner of this stage
  ['everything done', { ...all, ...xp }, [], 'readyA', 'opened'],
  ['one Core question missing', { ...all, ...xp, ...noCore1 }, [], 'locked ex-1-1', 'locked'],
  ['a lesson not finished', { ...all, ...xp, ...noLesson }, [], 'locked v-1-1', 'locked'],
  ['the experiment begun, not finished', { ...all, exp: { done: false, tries: 2, missions: { a: true } } }, [], 'locked xp', 'locked'],
  ['the other paper asked for', { ...all, ...xp }, [], 'readyA', 'wrong_paper', 'B'],
  ['nothing bought, a unit that is free to try', { ...all, ...xp }, [], 'readyA', 'opened', 'A', null, 8],
  ['nothing bought, a free unit with a lesson missing', { ...all, ...xp, ...noLesson }, [], 'locked v-1-1', 'locked', 'A', null, 8],
  ['nothing bought, any other unit', {}, [], 'paywall', 'not_enrolled', 'A', null, 8, 2],
  ['nothing bought, Unit 1 of another Stage', { ...all, ...xp }, [], 'paywall', 'not_enrolled', 'A', null, 7],
  ['waiting for marking', { ...all, ...xp }, waiting, 'pending', 'awaiting_marking', 'B'],
  ['already passed', { ...all, ...xp }, passed, 'passed', 'already_passed', 'B'],
  ['failed, review needed', { ...all, ...xp }, failed, 'remediate', 'review_first', 'B'],
  ['failed, review finished', { ...all, ...xp, ...reviewed }, failed, 'readyB', 'opened', 'B'],
  // the experiments came on 12 Dec 2026: a learner who had sat a paper by then is not sent back to one
  ['sat before the experiments, failed, review needed', all, failed, 'remediate', 'review_first', 'B'],
  ['sat before the experiments, failed, review finished', { ...all, ...reviewed }, failed, 'readyB', 'opened', 'B'],
  ['sat before the experiments, waiting for marking', all, waiting, 'pending', 'awaiting_marking', 'B'],
  ['sat before the experiments, passed', all, passed, 'passed', 'already_passed', 'B'],
  ['sat before the experiments, one Core question missing', { ...all, ...reviewed, ...noCore1 }, failed, 'locked ex-1-1', 'locked', 'B']]) {
  const D = base.store(); D.attempts = { [lid]: { [SCI]: prev } }; D.progress = { [lid]: { [SCI]: state } }; if (course === null) D.enrol[lid] = []; Object.values(D.accounts)[0].learners[0].stage = stage || 7;
  const w = await browser(D); await w.Core.switchStage(8); await w.Core.switchUnit(unit); const a = await answers(w, form, course, stage), good = same(a, page, answer);
  check(good, `${who}: ${line(a)}${good ? '' : ` · wanted ${page}, ${answer}`}`);
}
console.log(`${n - bad}/${n} passed`);
if (process.env.LIB) console.log(bad, 'answers differ from what this branch wants'); else assert.equal(bad, 0);
