// The server's lock on the Unit Test, in the server's own code (supabase/functions/_shared, as deployed) with a database in memory.
// ESL 2 Unit 2 after lesson 2.2 got new questions (Codex L34, 24 Dec 2026): a new learner, one who finished with the old film, one without Practice, one with a single Core question left, one who did not finish the lesson.
// Starting the clock (start-test) and handing in (submit-test) must give the same answer, and no clock is written for a paper that cannot be handed in (Codex, 25 Dec 2026).
// Second half: the page (web/core.js), the preview server (web/backend.js) and that server code give one answer for every unit and every situation; the unit experiment of Science is part of it.
// Third part: who may watch and sit what. The page, the film gate (supabase/functions/media) and both servers of the tests answer every kind of person by the owner's rule, for every lesson of every course (TRY-RIGHT-01).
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
// public.open_sitting (supabase/migrations/20270101000400_open_sitting.sql): a start with questions writes a clock when none runs; without them it only looks
const sitting = (clocks, { p_unit: unit, p_form: form, p_run: run, p_paper: paper }) => { const runs = c => c.unit === unit && c.form === form && Date.now() - Date.parse(c.started_at) <= parseInt(run, 10) * 1000; if (paper && !clocks.some(runs)) clocks.push({ started_at: new Date().toISOString(), unit, form, paper }); const c = clocks.find(runs); return c ? { at: c.started_at, paper: c.paper || null } : null; };
async function ask(state, saved, clocks, unit = U, form = 'A', course = 22, stage = 2) {
  const f = async (url, { method = 'GET', body } = {}) => { const [t] = url.split('/').pop().split('?'), give = x => ({ ok: true, json: async () => x, text: async () => JSON.stringify(x) });
    if (url.includes('/auth/v1/user')) return give({ id: PARENT });
    if (t === 'close_sitting') { const row = { id: 'a1', created_at: new Date().toISOString(), ...JSON.parse(body).p_row }; saved.push(row); return give(row); }
    if (t === 'open_sitting') return give(sitting(clocks, JSON.parse(body))); if (t === 'test_starts') return give(clocks);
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
async function browser(D, got, more = {}) {   // the page's own files without a screen; D = what the preview server has kept in this browser; got: lessons that were read before
  const kept = new Map(Object.entries(more).concat(D ? [['atomic.v2', JSON.stringify(D)]] : [])), none = () => { }, box = { getItem: k => (kept.has(k) ? kept.get(k) : null), setItem: (k, v) => kept.set(k, String(v)), removeItem: k => kept.delete(k) };
  const w = { console, crypto, TextEncoder, setTimeout: none, clearTimeout, setInterval: f => { w.tick = f; }, addEventListener: none, dispatchEvent: none, document: { addEventListener: none, querySelector: () => null, querySelectorAll: () => [] }, location: { hash: '' }, localStorage: box, sessionStorage: { getItem: () => null, setItem: none, removeItem: none },
    QE: { TYPE_VI: {} }, fetch: async u => ({ ok: true, json: async () => (u.startsWith('content/demo/') ? { papers: { A: paper, B: paper } } : !got ? JSON.parse(read(u)) : (got[u] = got[u] || JSON.parse(read(u)))) }) };
  w.window = w.self = w; vm.createContext(w); for (const f of ['shared/grade-core.js', 'shared/test-rules.js', 'backend.js', 'core.js', 'exp.js']) { vm.runInContext(read(f), w, { filename: f }); if (f === 'backend.js') w.otherTab = w.Backend.saveProgress.bind(w.Backend); }   // otherTab: a save that this page does not know of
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

/* ---------- who may watch and sit what: the page, the film gate and the two servers of the tests ---------- */
const { handle: film } = await import(pathToFileURL(path.join(ROOT, 'supabase/functions/media/media.js')).href), GOT = {}, FILMS = {}, D0 = (await learner()).store(), days = d => new Date(Date.now() + d * 864e5).toISOString();
const plan = (g, status = 'active', d = 90) => [{ stage: g, status, term: '6m', method: 'bank', expires_at: days(d) }], off = g => g % 10 % 9 + 1, mate = g => (g + 10) % 30;   // off: another Stage; mate: another subject of the same Stage
const FIRST = /^(1\.1|3\.\d+)$/, FREE = /^[13]\./, ALL = /./;   // the owner's rule of 29 Dec 2026 and 2 Jan 2027: the lessons that are open to a visitor (the whole of Unit 3, and 1.1 as the terms say), to the learner of the Stage who tries, and with a plan
const PEOPLE = {   // the learner who stands before course g (none: a visitor), and the lessons that are open to them there
  'a visitor': [() => null, FIRST],
  'nothing bought, the own Stage': [g => ({ stage: g % 10 }), FREE],
  'nothing bought, another Stage': [g => ({ stage: off(g) }), FIRST],
  'this course bought': [g => ({ stage: g % 10, enrol: plan(g) }), ALL],
  'this course bought, the learner has moved on to another Stage': [g => ({ stage: off(g), enrol: plan(g).concat(plan(off(g))) }), ALL],
  'another subject of the Stage bought': [g => ({ stage: g % 10, enrol: plan(mate(g)) }), FREE],
  'another Stage bought': [g => ({ stage: off(g), enrol: plan(off(g)) }), FIRST],
  'the plan has run out': [g => ({ stage: g % 10, enrol: plan(g, 'expired', -3) }), FREE],
  // the job that writes "expired" into the row comes once an hour (PLAN-END-01)
  'the plan ended five minutes ago': [g => ({ stage: g % 10, enrol: plan(g, 'active', -5 / 1440) }), FREE],
  'the plan ended five minutes ago, another subject still runs': [g => ({ stage: g % 10, enrol: plan(g, 'active', -5 / 1440).concat(plan(mate(g))) }), FREE],
  'a plan without an end': [g => ({ stage: g % 10, enrol: [{ stage: g, status: 'active', method: 'admin' }] }), ALL],
  "a school's learner, a subject of the school": [g => ({ stage: g % 10, org_id: 5, enrol: plan(g) }), ALL],
  "a school's learner, another subject": [g => ({ stage: g % 10, org_id: 5, enrol: plan(mate(g)) }), FIRST],
  "a school's learner, the licence has ended": [g => ({ stage: g % 10, org_id: 5, enrol: plan(g, 'expired', -3) }), FIRST],
  "a school's learner, the licence ended five minutes ago": [g => ({ stage: g % 10, org_id: 5, enrol: plan(g, 'active', -5 / 1440) }), FIRST],
  'a tester': [g => ({ stage: off(g), tester: true }), ALL]
};
/* ---------- the way of a visitor: every course begins at the open unit, a closed one leads there, and the unit experiment comes before the account (GUEST-UNIT-02) ---------- */
{ const wrong = [], N = base.Core.STAGES.length; let xps = 0;
  for (const g of base.Core.STAGES) { const { Core, CamExp } = await browser({ ...D0, session: null }, GOT, { 'atomic.stage': String(g) }), next = () => Core.nextActivity(Core.cur()).route, say = (what, want, got) => { if (got !== want) wrong.push(`course ${g}, ${what}: ${got}, wanted ${want}`); };
    say('the first unit', 3, Core.UNO); Core.startGuest(); const way = s => s.id.replace('.', '-'); say('the first step', 'v-' + way(Core.C.sections[0]), next());
    const far = Core.INDEX.units.filter(u => u.ready && ![1, 3].includes(u.n)).pop().n; await Core.switchUnit(far); say('a closed unit', 'u-3', next()); await Core.freeStart(); say('the course page after a closed unit', 3, Core.UNO);
    await Core.switchUnit(1); say('Unit 1', 'u-3', next()); const s = Core.C.sections.find(x => Core.canOpen(x.id)); Core.cur().video[s.id] = { completed: true, stops: Object.fromEntries(s.stops.map(x => [x.id, ok])) };
    say('Unit 1, its open lesson watched by an old link', 'ex-' + way(s), next()); await Core.freeStart(); say('the course page after that lesson', 1, Core.UNO);
    await Core.switchUnit(3); Object.assign(Core.cur(), finished(Core.C)); const xp = !!CamExp.get(Core.UNIT); xps += xp; say('every lesson of Unit 3 done', xp ? 'xp' : 'signup', next()); Core.cur().exp = { done: true }; say('the experiment done too', 'signup', next()); }
  check(!wrong.length && xps === 9, `a visitor in ${N} courses: starts at Unit 3, a closed unit leads to it, the experiment (${xps}) comes before the account${wrong.length ? ` · ${wrong.length} wrong, ${wrong.slice(0, 3).join(' · ')}` : ''}`); }

// the same visitor signs up: who began nothing starts at Unit 1, who began Unit 3 carries on there with their work
for (const tried of [false, true]) { const w = await browser(), { Core, Backend } = w, box = () => Object.create({ getItem(k) { return Object.hasOwn(this, k) ? this[k] : null; }, setItem(k, v) { this[k] = String(v); }, removeItem(k) { delete this[k]; } }); w.localStorage = box(); w.sessionStorage = box();
  await Core.boot(); Core.startGuest(); const first = Core.UNO, q = Core.secs()[0].req[0].id; if (tried) { Core.cur().items[q] = { ...ok }; Core.persist(); Core.flush(); }
  await Backend.signUp({ email: 'new@example.com', password: 'password123', name: 'Ana', birthYear: 2008, stage: 7 }); await Core.boot();
  check(first === 3 && Core.UNO === (tried ? 3 : 1) && !!(Core.cur().items[q] || {}).done === tried, `a visitor at Unit ${first} who ${tried ? 'began it' : 'began nothing'} signs up: starts at Unit ${Core.UNO}${tried ? ', the work comes along' : ''}`); }

// who worked in several units: what is of the learner's own Stage comes along, and nothing is left for the next child at this computer
{ const w = await browser(), { Core, Backend } = w, box = () => Object.create({ getItem(k) { return Object.hasOwn(this, k) ? this[k] : null; }, setItem(k, v) { this[k] = String(v); }, removeItem(k) { delete this[k]; } }); w.localStorage = box(); w.sessionStorage = box(); await Core.boot(); Core.startGuest();
  const did = {}, work = () => { const q = Core.secs()[0].req[0].id; Object.assign(Core.cur(), { exp: { done: true }, notes: { 3.1: 'mine' } }).items[q] = { ...ok }; Core.persist(); did[Core.UNIT] = q; }; work(); await Core.switchStage(17); work(); await Core.switchStage(5); work(); await Core.switchStage(7); await Core.switchUnit(1);
  const join = async (email, name) => { await Backend.signUp({ email, password: 'password123', name, birthYear: 2012, stage: 7 }); await Core.boot(); await Core.flush(); await new Promise(r => setTimeout(r, 5)); const D = JSON.parse(w.localStorage['atomic.v2'] || '{}').progress || {}; return D[Core.cur().id] || {}; };
  const first = await join('ana@example.com', 'Ana'), came = Object.entries(did).filter(([u, q]) => ((first[u] || {}).items || {})[q] && first[u].exp && first[u].notes).length, left = Object.keys(w.localStorage).filter(k => k.startsWith('atomic.guest.v1')).length; await Backend.signOut(); await Core.boot(); const second = Object.values(await join('ben@example.com', 'Ben')).filter(x => Object.keys(x.items || {}).length).length;
  check(came === 2 && !first['stage5-unit03'] && !left && !second, `a visitor who worked in Science 7, Maths 7 and Science 5 and looks at another unit signs up for Stage 7: ${came} of the three come along, ${left} left in the browser, the next child gets ${second}`); }

/* ---------- one change of unit or course at a time, the newest stands (STAGE-RACE-01, STAGE-RACE-02; the cases of Codex, 2 January 2027) ---------- */
{ const late = (w, part) => { const f = w.fetch; let free; const gate = new Promise(r => { free = r; }); w.fetch = async u => { if (String(u).endsWith(part)) await gate; return f(u); }; return free; };   // the answer for one file waits until free() is called
  const at = w => { const { Core } = w; return [Core.STAGE, Core.UNO, Core.UNIT, Core.INDEX && Core.INDEX.units[2].id, Core.C && Core.secs()[0].id.split('.')[0], !!Core.cur()].join(' '); }, pad = n => String(n).padStart(2, '0'), want = (g, n) => `${g} ${n} stage${g}-unit${pad(n)} stage${g}-unit03 ${n} true`;
  const who = { 'a visitor': async g => { const w = await browser({ ...D0, session: null }, GOT, { 'atomic.stage': String(g) }); w.Core.startGuest(); return w; }, 'a learner': async g => { const w = await learner(); for (const k of [17, 18, 19]) await w.Core.enrol(k, '0'); await w.Core.switchStage(g); await w.Core.switchUnit(3); return w; } };
  const all = async (...p) => (await Promise.allSettled(p)).map(r => r.status === 'fulfilled' ? 'done' : r.reason.name === 'AbortError' ? 'given up' : 'failed').join();
  for (const [name, make] of Object.entries(who)) { const wrong = []; let n = 0; const say = (what, got, ...wanted) => { n++; if (!wanted.includes(got)) wrong.push(`${what}: ${got}, wanted ${wanted[0]}`); };
    for (const [g, other] of [[7, 17], [17, 7], [8, 18], [18, 8], [9, 19], [19, 9]]) {
      let w = await make(g), free = late(w, `stage${g}-unit02.json`), p = all(w.Core.switchUnit(2), w.Core.switchStage(other)); free(); await p; say(`course ${g}, unit 2 late, then course ${other}`, at(w), want(other, name === 'a visitor' ? 3 : 1));
      say(`course ${g}, no state of a unit that nobody opened`, String(w.localStorage.getItem(`atomic.guest.v1.s${other}.u2`)), 'null');
      w = await make(g); free = late(w, `stage${g}-unit02.json`); p = all(w.Core.switchUnit(2), w.Core.switchUnit(1)); free(); await p; say(`course ${g}, unit 2 late, then unit 1`, at(w), want(g, 1));
      w = await make(g); free = late(w, `stage${g}-unit02.json`); p = all(w.Core.switchUnit(2), w.Core.switchUnit(3)); free(); await p; say(`course ${g}, unit 2 late, then back to unit 3`, at(w), want(g, 3));
      // files that never come: the change is given up when something else is asked for, and an answer that comes after all changes nothing
      w = await make(g); w.setTimeout = f => setTimeout(f, 20); free = late(w, `stage${g}-unit02.json`); say(`course ${g}, unit 2 never, then unit 1`, await all(w.Core.switchUnit(2), w.Core.switchUnit(1)) + ' ' + at(w), 'given up,done ' + want(g, 1)); free(); await new Promise(r => setTimeout(r, 5)); say('and unit 2 after all', at(w), want(g, 1));
      w = await make(g); w.setTimeout = f => setTimeout(f, 20); free = late(w, `stage${other}.json`); say(`course ${other} never, then unit 1`, await all(w.Core.switchStage(other), w.Core.switchUnit(1)) + ' ' + at(w), 'given up,done ' + want(g, 1)); free(); await new Promise(r => setTimeout(r, 5)); say(`and course ${other} after all`, at(w), want(g, 1));
      // no net: what is open stays open, and the next try works
      w = await make(g); const f = w.fetch; w.fetch = async () => { throw new TypeError('Failed to fetch'); }; say(`course ${g}, no net`, await all(w.Core.switchStage(other), w.Core.switchUnit(2)) + ' ' + at(w), 'failed,failed ' + want(g, 3)); w.fetch = f; await w.Core.switchStage(other); say('the net is back', at(w), want(other, name === 'a visitor' ? 3 : 1)); } 
    check(!wrong.length, `${name}, one change of unit or course at a time: ${n - wrong.length} of ${n}${wrong.length ? ' · ' + wrong.slice(0, 4).join(' · ') : ''}`); } }

/* ---------- whose work is saved where while a page changes (STAGE-RACE-03, the cases of Codex of 11:26, 2 January 2027): nothing of one unit is ever kept under, or shown with, another one ---------- */
{ const hold = (o, k, part = () => true) => { const f = o[k]; let free; const gate = new Promise(r => { free = r; }); o[k] = async function (...a) { if (part(...a)) await gate; return f.apply(this, a); }; return () => { o[k] = f; free(); }; }, pad = n => String(n).padStart(2, '0'), id = (g, n) => `stage${g}-unit${pad(n)}`;
  let nth = 0; const device = (w, l, u, s) => ({ ...s, _v: [...(((w.store().progress[l] || {})[u] || {})._v || []), ['another device', ++nth]] });   // a save of another device that has seen what is there
  const who = {   // got(unit): what is kept of that unit, as it was written
    'a visitor': async g => { const w = await browser({ ...D0, session: null }, GOT, { 'atomic.stage': String(g) }), key = u => { const [s, n] = u.match(/\d+/g).map(Number); return 'atomic.guest.v1' + (s === 7 ? '' : '.s' + s) + (s === 7 && n === 3 ? '' : '.u' + n); }; w.Core.startGuest(); return [w, u => w.localStorage.getItem(key(u)), (u, s) => w.localStorage.setItem(key(u), JSON.stringify(s))]; },
    'a learner': async g => { const w = await learner(); for (const k of [17, 18, 19]) await w.Core.enrol(k, '0'); await w.Core.switchStage(g); await w.Core.switchUnit(3); const l = w.Core.cur().id; return [w, u => JSON.stringify((w.store().progress[l] || {})[u] || null), (u, s) => w.Backend.saveProgress(l, u, device(w, l, u, s))]; } };
  const theirs = { video: {}, items: { theirs: { done: true } }, test: { drafts: {} }, days: [], time: 30 }, end = p => p.then(() => 'done', e => (e.name === 'AbortError' ? 'given up' : 'failed')), rest = () => new Promise(r => setTimeout(r, 5));
  for (const [name, make] of Object.entries(who)) { const wrong = [], guest = name === 'a visitor'; let n = 0; const say = (what, got, want) => { n++; if (got !== want) wrong.push(`${what}: ${String(got).slice(0, 90)}, wanted ${String(want).slice(0, 60)}`); };
    for (const [g, other] of [[7, 17], [17, 7], [8, 18], [18, 8], [9, 19], [19, 9]]) {
      // [what is asked for, what does not come yet or not at all, the units that must keep what they had]
      const ways = { 'another course': [w => w.Core.switchStage(other), w => hold(w, 'fetch', u => String(u).endsWith(`stage${other}.json`))], 'the first unit of another course': [w => w.Core.switchStage(other), w => hold(w, 'fetch', u => String(u).includes(`stage${other}-unit`))], 'unit 2': [w => w.Core.switchUnit(2), w => hold(w, 'fetch', u => String(u).endsWith(id(g, 2) + '.json'))],
        ...(guest ? {} : { 'the work in another course': [w => w.Core.switchStage(other), w => hold(w.Backend, 'loadProgress', (l, u) => u.startsWith(`stage${other}-`))], 'the work in unit 2': [w => w.Core.switchUnit(2), w => hold(w.Backend, 'loadProgress', (l, u) => u === id(g, 2))] }) };
      for (const [what, [ask, wait]] of Object.entries(ways)) { const [w, got, put] = await make(g), { Core } = w, near = [1, 2, 3].flatMap(k => [id(other, k), id(g, k)]).filter(u => u !== id(g, 3)); for (const u of near) await put(u, theirs);
        const before = near.map(got), st = Core.cur(); st.items.mine = { done: true }; st.time = 45; Core.persist(); await Core.flush();
        const free = wait(w), p = end(ask(w)); await rest(); w.tick(); await Core.flush(); const mid = near.map(got);   // a minute of study is full while the page waits: the work is saved
        say(`course ${g}, ${what} late, nothing of the open unit is written anywhere else`, String(mid), String(before)); free(); say('the change', await p, 'done'); if (!guest) say(`course ${g}, ${what}: what the page knows of the unit it left`, (Core.S.states[id(g, 3)] || {}).time, 60); await Core.flush();
        say(`course ${g}, ${what}: the open unit keeps its minute`, [JSON.parse(got(id(g, 3))).time, !!JSON.parse(got(id(g, 3))).items.mine].join(), '60,true'); say(`course ${g}, ${what}: the new unit shows its own work`, Object.keys(Core.cur().items).join(), 'theirs'); say(`course ${g}, ${what}: the others`, String(near.map(got).map(x => Object.keys(JSON.parse(x).items).join())), String(near.map(() => 'theirs'))); }
      // the server does not give the learner's work, or never answers: what is open stays open with its own work; the next try works
      if (!guest) for (const [what, ask, unit] of [['unit 2', w => w.Core.switchUnit(2), id(g, 2)], ['another course', w => w.Core.switchStage(other), id(other, 1)]]) for (const part of ['loadProgress', 'attempts', 'allStates']) {
        const [w, got, put] = await make(g), { Core, Backend } = w, f = Backend[part]; let how = null; Backend[part] = (...a) => { const h = how; how = null; return h === 'fails' ? Promise.reject(new TypeError('Failed to fetch')) : h ? new Promise(() => { }) : f.apply(Backend, a); };
        await put(unit, theirs); const before = got(unit), at = () => [Core.STAGE, Core.UNIT, Core.INDEX.units[2].id, Core.secs()[0].id, Object.keys(Core.cur().items)].join(); Core.cur().items.mine = { done: true }; const open = at();
        how = 'fails'; say(`course ${g}, ${part} of ${what} fails`, await end(ask(w)) + ' ' + at(), 'failed ' + open); Core.persist(); await Core.flush(); say(`course ${g}, its record after ${part} failed`, got(unit), before);
        w.setTimeout = f => setTimeout(f, 20); how = 'never comes'; say(`course ${g}, ${part} of ${what} never comes, then unit 1`, await Promise.race([Promise.all([end(ask(w)), end(Core.switchUnit(1))]), new Promise(r => setTimeout(r, 500, 'waits'))]) + ' ' + Core.UNIT, 'given up,done ' + id(g, 1));
        say(`course ${g}, ${what} again`, await end(ask(w)) + ' ' + Object.keys(Core.cur().items), 'done theirs'); }
      // a save that the server did not take goes again under its own unit, also from another unit, and nobody sees the older copy meanwhile
      if (!guest) for (const [what, ask] of [['unit 2', w => w.Core.switchUnit(2)], ['another course', w => w.Core.switchStage(other)]]) { const [w, got] = await make(g), { Core, Backend } = w, f = Backend.saveProgress, no = async () => { throw new TypeError('Failed to fetch'); }, kept = () => Object.keys((JSON.parse(got(id(g, 3))) || { items: {} }).items).join(), back = async () => { if (Core.STAGE !== g) await Core.switchStage(g); await Core.switchUnit(3); return Object.keys(Core.cur().items).join(); };
        Core.cur().items.mine = { done: true }; Core.persist(); Backend.saveProgress = no; await ask(w); say(`course ${g}, not taken, then ${what}: what the page knows of the unit`, [kept(), Object.keys((Core.S.states[id(g, 3)] || { items: {} }).items)].join('|'), '|mine'); say(`course ${g}, not taken, ${what} and back`, await back(), 'mine');
        w.setTimeout = f => setTimeout(f, 20); Backend.saveProgress = () => new Promise(() => { }); Core.persist(); say(`course ${g}, a save that never ends, ${what} and back`, await Promise.race([end(ask(w)).then(async x => x + ' ' + await back()), new Promise(r => setTimeout(r, 500, 'waits'))]), 'done mine');
        Backend.saveProgress = no; Core.persist(); await Core.flush(); await ask(w); Backend.saveProgress = f; Core.cur().items.more = { done: true }; Core.persist(); await Core.flush(); say(`course ${g}, taken later from ${what}`, kept(), 'mine'); say('and back', await back(), 'mine'); }
      // the learner logs out while another unit loads: nobody is signed in afterwards
      if (!guest) { const [w] = await make(g), free = hold(w.Backend, 'loadProgress'), p = end(w.Core.switchUnit(2)); await rest(); await w.Backend.signOut(); const b = w.Core.boot(); free(); await b; say(`course ${g}, logged out while unit 2 loads`, [await p, w.Core.S.me, w.Core.cur()].map(String).join(), 'failed,null,null'); }
      // what the second reader of this code found (2 January 2027)
      if (!guest && g < 10) { const wait = (x, ms = 800) => Promise.race([x, new Promise(r => setTimeout(r, ms, 'waits'))]), slow = (w, ms) => { const f = w.Backend.loadProgress; w.Backend.loadProgress = async function (...a) { await new Promise(r => setTimeout(r, ms)); return f.apply(this, a); }; w.setTimeout = (f, t) => setTimeout(f, t / 100); return () => { w.Backend.loadProgress = f; }; }, keys = x => Object.keys((x || {}).items || {}).join();
        { const [w] = await make(g); slow(w, 50); const taps = []; for (let i = 0; i < 4; i++) { taps.push(end(w.Core.switchUnit(2))); await new Promise(r => setTimeout(r, 15)); } say(`course ${g}, records need five seconds, Unit 2 tapped again and again`, await wait(Promise.all(taps)) + ' ' + w.Core.UNO, 'done,done,done,done 2'); }
        { const [w] = await make(g); slow(w, 50); const a = end(w.Core.switchUnit(1)); await new Promise(r => setTimeout(r, 10)); say(`course ${g}, records need five seconds, Unit 2 asked for after Unit 1`, await wait(Promise.all([a, end(w.Core.switchUnit(2))])) + ' ' + w.Core.UNO, 'done,done 2'); }
        { const [w] = await make(g), { Core, Backend } = w, l = Core.cur().id, word = (...n) => Core.keep('words-stage7', { words: Object.fromEntries(n.map(x => [x, 1])) }), book = () => Object.keys((Core.S.states['words-stage7'] || { words: {} }).words).join(); await word('atom');
          const save = Backend.saveProgress; Backend.saveProgress = async function (...a) { await rest(); return save.apply(this, a); }; word('atom', 'cell'); await Core.switchUnit(2); say(`course ${g}, a word kept just before Unit 2 opens`, book(), 'atom,cell');
          const free = hold(w, 'fetch', u => String(u).endsWith(id(g, 1) + '.json')), p = Core.switchUnit(1); await rest(); word('atom', 'cell', 'force'); free(); await p; say(`course ${g}, a word kept while Unit 1 loads`, book(), 'atom,cell,force'); }
        { const [w, got] = await make(g), { Core, Backend } = w, save = Backend.saveProgress; let k = 0; Backend.saveProgress = async function (...a) { const x = [...a.slice(0, 2), JSON.parse(JSON.stringify(a[2]))]; if (!k++) await new Promise(r => setTimeout(r, 40)); return save.apply(this, x); };
          Core.cur().items.one = { done: true }; Core.persist(); Core.flush(); await rest(); Core.cur().items.two = { done: true }; Core.persist(); await Core.flush(); await new Promise(r => setTimeout(r, 60)); say(`course ${g}, the first of two saves lands last: the server keeps the second`, keys(JSON.parse(got(id(g, 3)))), 'one,two'); await Core.switchUnit(2); await Core.switchUnit(3); await Core.flush(); await rest(); say(`course ${g}, and the page after coming back`, keys(Core.cur()) + '|' + keys(JSON.parse(got(id(g, 3)))), 'one,two|one,two'); }
        { const [w] = await make(g), { Core } = w, st = Core.cur(); Core.persist(); const t1 = st.ts; vm.runInContext('Date.now = () => 1000', w); Core.persist(); say(`course ${g}, the clock of the device set back: a later save is still the newer one`, st.ts > t1, true); }
        { const [w, , put] = await make(g), { Core, Backend } = w; await put(id(g, 3), theirs); await put(id(g, 1), { ...theirs, items: { first: { done: true } } }); const free = hold(Backend, 'loadProgress'), b = Core.boot(); await rest(); const p = end(Core.switchUnit(Core.UNO === 3 ? 1 : 3)); await rest(); free(); await b; await p; say(`course ${g}, Back to another unit while the page signs in`, `${Core.secs()[0].id[0]} ${keys(Core.cur())} ${Core.cur().unit}`, Core.UNO === 3 ? `3 theirs ${id(g, 3)}` : `1 first ${id(g, 1)}`); }
        { const [w, got] = await make(g), { Core, Backend } = w; Core.cur().test.drafts.A = { ts: 1, answers: {} }; const free = hold(Backend, 'loadProgress'), p = end(Core.startClock(Core.UNIT, 'A')); await rest(); await Backend.signOut(); const b = Core.boot(); free(); await b; await p; let ok = 'works'; try { Core.startGuest(); Core.cur().items.x = { done: true }; Core.persist(); await Core.flush(); } catch (e) { ok = String(e); } say(`course ${g}, signed out while a paper opens: the next visitor's answers are kept`, ok, 'works'); }
        { const [w] = await make(g), { Core, Backend } = w, l = Core.cur().id, words = (...n) => ({ words: Object.fromEntries(n.map(x => [x, 1])) }), keep = (...n) => Core.keep('words-stage7', words(...n)), book = () => Object.keys(Core.S.states['words-stage7'].words).join();
          await keep('atom'); await w.otherTab(l, 'words-stage7', device(w, l, 'words-stage7', words('atom', 'cell'))); await Core.switchUnit(2); say(`course ${g}, a word kept in another tab is there after the next change of unit`, book(), 'atom,cell');
          Backend.saveProgress = (f => async function (...a) { if (a[1] === 'words-stage7') throw new TypeError('Failed to fetch'); return f.apply(this, a); })(Backend.saveProgress); await keep('atom', 'cell', 'force').catch(() => { }); await Core.switchUnit(1); await Core.switchUnit(2); say(`course ${g}, a word that the server did not take stays on the page`, book(), 'atom,cell,force'); }
        { const [w, got] = await make(g), { Core, Backend } = w, f = Backend.saveProgress; Backend.saveProgress = async function (...a) { await rest(); return f.apply(this, a); }; Core.cur().items.last = { done: true }; Core.persist(); await Core.signOut(); say(`course ${g}, the last answer before the sign-out`, keys(JSON.parse(got(id(g, 3)))) + ' ' + Backend.saveProgress.name, 'last '); }
        { const [w] = await make(g), { Core, Backend } = w, f = Backend.loadProgress; Backend.loadProgress = () => new Promise(() => { }); Core.boot(); await rest(); const free = !Core.moving; Backend.loadProgress = f; say(`course ${g}, signing in hangs: pages are drawn, and signing in again works`, free + ' ' + await wait(Core.boot().then(() => !!Core.cur())), 'true true'); }
        { const [w] = await make(g), { Core } = w, f = w.fetch; w.setTimeout = (f, t) => setTimeout(f, t / 100); let n = 0; w.fetch = u => (String(u).endsWith(id(g, 2) + '.json') && !n++ ? new Promise(() => { }) : f(u)); const a = end(Core.switchUnit(2)); await rest(); const b = end(Core.switchUnit(1)); say(`course ${g}, the file of Unit 2 never comes, and comes at the next try`, await wait(Promise.all([a, b])) + ' ' + await wait(end(Core.switchUnit(2))) + ' ' + Core.UNO, 'given up,done done 2'); }
        { const [w] = await make(g), { Core } = w, f = w.fetch; w.setTimeout = (f, t) => setTimeout(f, t / 100); w.fetch = () => new Promise(() => { }); const d = Core.dropCache(); await rest(); w.fetch = f; say(`course ${g}, the page is read again after an edit and hangs: another unit opens`, await wait(end(Core.switchUnit(1))) + ' ' + Core.UNO, 'done 1'); await d; } }
      // the server has the list of the course no more, or not now: no other course opens instead
      { const [w] = await make(g), f = w.fetch; w.fetch = async u => (String(u).endsWith(`stage${other}.json`) ? { ok: false, status: 503, json: async () => ({}) } : f(u)); say(`course ${other} answers 503`, await end(w.Core.switchStage(other)) + ' ' + w.Core.UNIT, 'failed ' + id(g, 3)); w.fetch = f; say('and then', await end(w.Core.switchStage(other)) + ' ' + w.Core.STAGE, 'done ' + other); } }
    check(!wrong.length, `${name}, whose work is kept where while a page changes: ${n - wrong.length} of ${n}${wrong.length ? ' · ' + wrong.slice(0, 5).join(' · ') : ''}`); } }

const TOK = 'Bearer x.' + Buffer.from(JSON.stringify({ iss: vars.SUPABASE_URL + '/auth/v1' })).toString('base64url') + '.s';
const net = (who, clocks = []) => async (url, { method, body } = {}) => { const [t, q = ''] = url.split('/').pop().split('?'); const on = ((who || {}).enrol || []).filter(e => e.status === 'active'), give = x => ({ ok: true, json: async () => x, text: async () => JSON.stringify(x) });   // media_access: as in supabase/migrations/20261215000600_media_access.sql
  return give({ user: () => ({ id: PARENT }), learners: () => [{ id: KID, stage: who.stage, org_id: who.org_id || null }], testers: () => (who.tester ? [{ learner_id: KID }] : []), enrolments: () => (who.enrol || []).filter(e => q.includes(`&stage=eq.${e.stage}&`)), media_access: () => !!who.tester || on.some(e => e.stage === JSON.parse(body).p_stage && !(Date.parse(e.expires_at) <= Date.now())), open_sitting: () => sitting(clocks, JSON.parse(body)), close_sitting: () => ({ id: 'a1', created_at: days(0), ...JSON.parse(body).p_row }), test_starts: () => clocks.filter(c => q.includes(`unit=eq.${c.unit}&`)) }[t]?.() ?? (t === 'open_sitting' ? null : [])); };
for (const [name, [make, rule]] of Object.entries(PEOPLE)) { let lessons = 0, open = 0, tests = 0; const wrong = [];
  for (const g of base.Core.STAGES) { const who = make(g), D = JSON.parse(JSON.stringify(D0)), l = Object.values(D.accounts)[0].learners[0], f = net(who);
    if (who) { Object.assign(l, { stage: who.stage, org_id: who.org_id }); D.enrol = { [l.id]: who.enrol || [] }; D.admin = { testers: who.tester ? { [l.id]: true } : {} }; } else D.session = null;
    const { Core } = await browser(D, GOT); await Core.switchStage(g);
    for (const u of Core.INDEX.units) { await Core.switchUnit(u.n); if (!who) Core.startGuest(); const st = Core.cur(), unit = u.id, whole = Core.C.sections.every(s => rule.test(s.id)) && rule !== FIRST, key = `${'sce'[Math.floor(g / 10)]}${g % 10}u${unit.slice(-2)}`;
      const may = async file => { const [s] = await film(who && TOK, { f: file }, k => vars[k], f); return s === 200 || ![401, 403].includes(s) && `answer ${s}`; }, say = (what, want, ...got) => { if (got.some(x => x !== want)) wrong.push(`course ${g} ${what}: ${got.join('/')}, wanted ${want}`); };
      for (const s of Core.C.sections) { const files = FILMS[unit + s.id] = FILMS[unit + s.id] || [...new Set([...JSON.stringify(s).matchAll(/media\/mv\/([\w-]+\/[\w.-]+?\.mp4)/g)].map(m => m[1]))], want = rule.test(s.id); lessons++; open += want; say(`lesson ${s.id}`, want, !(Core.secLock(st, s) || {}).paywall, ...await Promise.all(files.map(may))); }
      setUnits({ [unit]: { content: { sections: [{ id: '1', stops: [], req: [{ id: 'q' }], prac: [] }], paras: {} }, papers: { A: paper } } });
      const [s, o] = await start({ method: 'POST', headers: { authorization: who ? 'Bearer x' : '' }, body: { learnerId: KID, unit, form: 'A' } }, f), demo = await code(Core.startClock(unit, 'A')), shut = ['not_enrolled', 'sign_in']; tests += whole;
      say(`Unit Test ${u.n}`, whole, !['guest', 'paywall'].includes(Core.testState(st).state), s === 200 || !shut.includes(o.error), !shut.includes(demo));
      const read = whole || u.n === 3; say(`book ${u.n}`, read, !Core.bookLock(), await may(`books/${key}.pdf`)); if (g < 10) say(`experiment film ${u.n}`, read || u.n === 1, !Core.bookLock() || u.n === 1, await may(`xp/${key}-guide.mp4`)); } }   // everybody reads the book of Unit 3 and does its experiment (GUEST-UNIT-01), and may see the guide film of the first experiment
  check(!wrong.length, `${name}: ${open} of ${lessons} lessons and ${tests} Unit Tests are open, the same on the page, at the film gate and at both servers; ${wrong.length} differ${wrong.length ? ' · ' + wrong.slice(0, 2).join(' · ') : ''}`); }
// the plan ends in the middle of a test: the paper that is open goes on after a reload and is handed in, no other one starts (PLAN-END-01)
{ const D = { stage: 8, enrol: plan(18, 'active', -5 / 1440) }, unit = 'stage18-unit02', clock = min => [{ started_at: days(-min / 1440), unit, form: 'A' }], req = body => ({ method: 'POST', headers: { authorization: 'Bearer x' }, body: { learnerId: KID, unit, form: 'A', ...body } });
  setUnits({ [unit]: { content: { sections: [], paras: {} }, papers: { A: paper } } });
  const tries = async clocks => { const g = net(D, clocks); const [a] = await start(req({}), g), [b, o] = await handle(req({ answers: { t1: 0 }, clientKey: 'k' }), g); return `${a} ${b}${o.error ? ' ' + o.error : ''}`; };
  const got = [await tries(clock(10)), await tries(clock(60)), await tries([])]; check(got.join(' · ') === '200 201 · 402 201 · 402 402 not_enrolled', `a plan that ends in the middle of a test: opened 10 minutes ago ${got[0]}, an hour ago (the computer slept: no new clock, the answers are taken) ${got[1]}, never opened ${got[2]}`);
  // handed in, and the answer of the server got lost on the way: the same answers sent again give the marks that stand, although the clock is gone and the plan is over (PLAN-SENT-01)
  const row = { id: 'a1', n: 1, form: 'A', client_key: 'k', status: 'final', passed: true, score: 1, max: 1, pct: 100, per: {}, answers: {}, created_at: days(0) }, f = net(D, []), g = async (u, o = {}) => (u.includes('/attempts?') ? { ok: true, json: async () => [row], text: async () => JSON.stringify([row]) } : f(u, o));
  const [c, o] = await handle(req({ answers: { t1: 0 }, clientKey: 'k' }), g), [c2, o2] = await handle(req({ answers: { t1: 0 }, clientKey: 'other' }), g); check(c === 200 && o.duplicate && o.attempt && c2 === 402, `the same answers again after the plan: ${c} ${o.error || 'with the marks'}; other answers: ${c2} ${o2.error}`); }
// the same on the page and at the preview server: the page is loaded again in a tab that does not know the unit, and stands at the paper that runs; no other unit and no other paper opens (PLAN-END-02)
{ const D = JSON.parse(JSON.stringify(D0)), l = Object.values(D.accounts)[0].learners[0], unit = 'stage8-unit02', c = json(unit); setUnits({ [unit]: { content: slim(false, c), papers: { A: paper } } });
  const put = (end, begun) => { Object.assign(l, { stage: 8 }); D.enrol = { [l.id]: plan(8, 'active', -end / 1440) }; D.starts = { [`${l.id}|${unit}|A`]: days(-begun / 1440) }; D.progress = { [l.id]: { [unit]: { ...finished(c), exp: { done: true }, test: { drafts: { A: { answers: { t1: 0 }, deadline: Date.now() + (45 - begun) * 60000 } } } } } }; };
  const at = async (stage = '8') => { const w = await browser(D, GOT, { 'atomic.stage': stage }), C = w.Core, s = C.testState(C.cur()); return [w, `Unit ${C.UNO} ${s.state}${s.form || ''}`]; };
  put(1, 6); const [w, page] = await at(), go = await code(w.Core.startClock(unit, 'A')), other = await code(w.Core.startClock('stage8-unit04', 'A')), given = await code(w.Core.submitTest(w.Core.cur(), 'A', { t1: 0 }, 'k')), after = (delete w.Core.cur().test.drafts.A, w.Core.testState(w.Core.cur()).state), second = await code(w.Core.startClock(unit, 'B'));
  put(1, 60); const [, over] = await at(); D.starts = {}; Object.values(D.progress[l.id])[0].test = { drafts: {} }; const [, none] = await at();
  const got = [page, go, other, given, after, second, over, none].join(' · '); check(got === 'Unit 2 readyA · opened · not_enrolled · opened · paywall · not_enrolled · Unit 1 locked · Unit 1 locked', `the plan ended a minute ago, the paper of Unit 2 runs: ${got}`);
  // handed in late, or a second time because the answer got lost: as at the live server; the marks stay in reach when the plan is over (PLAN-SENT-01, PLAN-MARKS-01)
  put(1, 60); const [late] = await at(), C = late.Core, one = await code(C.switchUnit(2).then(() => C.submitTest(C.cur(), 'A', { t1: 0 }, 'k9'))), two = await code(C.submitTest(C.cur(), 'A', { t1: 0 }, 'k9')), new2 = await code(C.submitTest(C.cur(), 'A', { t1: 0 }, 'k10')), s2 = C.testState(C.cur());
  check([one, two, new2, s2.state, !!s2.last].join(' · ') === 'opened · opened · not_enrolled · paywall · true', `the same after the time of the paper: ${[one, two, new2, s2.state, !!s2.last].join(' · ')}`);
  // the paper is handed in and its reply got lost: the page is loaded again and still has the draft; that paper does not run any more (DRAFT-SENT-01)
  put(1, 6); D.attempts = { [l.id]: { [unit]: [{ id: 'a1', n: 1, form: 'A', status: 'final', passed: false, remed: ['r1'], weak: [], per: {} }] } }; const [sent, gone] = await at(), S2 = await sent.Core.switchUnit(2).then(() => sent.Core.testState(sent.Core.cur()).state); D.attempts = {};
  check(S2 === 'paywall', `handed in, the reply lost, the page loaded again after the plan: ${gone}, at the unit ${S2}`); }
// a lesson gets one more Core question between the start and the hand-in (a release): the answers are taken, no new paper starts; and a paper opened long ago is taken for a day, not for ever. The same at the live server and in the preview (RELEASE-MID-01, START-OLD-01)
for (const [what, end, begun, more, wanted] of [['a new Core question meanwhile', 90, 10 / 1440, true, 'locked/opened'], ['opened 23 hours ago, the plan is over', -1, 23 / 24, false, 'not_enrolled/opened'], ['opened 25 hours ago, the plan is over', -1, 25 / 24, false, 'not_enrolled/not_enrolled']]) {
  const D = JSON.parse(JSON.stringify(D0)), l = Object.values(D.accounts)[0].learners[0], unit = 'stage8-unit02', c = json(unit), st = { ...finished(c), exp: { done: true }, test: { drafts: {} } }, clocks = [{ started_at: days(-begun), unit, form: 'A' }]; if (more) delete st.items[c.sections[0].req[0].id];
  Object.assign(l, { stage: 8 }); D.enrol = { [l.id]: plan(8, 'active', end) }; D.starts = { [`${l.id}|${unit}|A`]: days(-begun) }; D.progress = { [l.id]: { [unit]: st } }; setUnits({ [unit]: { content: slim(false, c), papers: { A: paper } } });
  const f = net({ stage: 8, enrol: plan(8, 'active', end) }, clocks), g = async (u, o = {}) => (u.includes('/progress?') ? { ok: true, text: async () => JSON.stringify([{ state: st }]) } : f(u, o)), req = more => ({ method: 'POST', headers: { authorization: 'Bearer x' }, body: { learnerId: KID, unit, form: 'A', ...more } });
  const { Core, Backend } = await browser(D, GOT, { 'atomic.stage': '8' }), id = Core.cur().id, says = ([s, o]) => (s < 300 ? 'opened' : o.error), live = `${says(await start(req({}), g))}/${says(await handle(req({ answers: { t1: 0 }, clientKey: 'k' }), g))}`;
  const demo = `${await code(Backend.startTest({ learnerId: id, unit, form: 'A' }))}/${await code(Backend.submitTest({ learnerId: id, unit, form: 'A', answers: { t1: 0 }, clientKey: 'k' }))}`; check(live === wanted && demo === wanted, `${what}: a start/the hand-in: live ${live}, preview ${demo}`); }
// a new sitting begins without the answers, the leaves and the key of the old one; the page loaded again a few seconds after the start is the same sitting (SIT-FRESH-01, SIT-KEY-01), and the start on the server's clock says which one it is (SIT-BIND-01)
{ const sit = new Function(`return ${/function sitting\(draft, c\) \{.*\}/.exec(read('app.js'))[0]}`)(), M = 6e4, now = Date.now(), kept = (draft, deadline, fresh = true, at) => { const d = { answers: { q: 1 }, leaves: 2, ...draft }; sit(d, { fresh, deadline, at }); return `${Object.keys(d.answers).length}${d.key || ''}`; };
  const got = [kept({ deadline: now + 45 * M }, now + 45 * M + 900), kept({ deadline: now - 60 * M }, now + 45 * M), kept({ deadline: now + 165 * M }, now + 45 * M), kept({ deadline: now + 45 * M, key: 'k' }, now + 45.5 * M), kept({}, now + 45 * M), kept({ deadline: now - 60 * M, key: 'k' }, now + 5 * M, false), kept({ at: now - 60 * M, deadline: now - 15 * M }, now + 30 * M, false, now - 15 * M), kept({ at: now - 10 * M, deadline: now + 35 * M, key: 'k' }, now + 35 * M, true, now - 10 * M + 0.4)].join(' · ');
  check(got === '1 · 0 · 0 · 0 · 1 · 1k · 0 · 1k', `the draft at the start: loaded again ${got.split(' · ')[0]}, an old one ${got.split(' · ')[1]}, opened while the clock of the device was wrong ${got.split(' · ')[2]}, handed in a moment ago ${got.split(' · ')[3]}, a first start ${got.split(' · ')[4]}, a paper that runs ${got.split(' · ')[5]}, opened anew on another device ${got.split(' · ')[6]}, the same sitting ${got.split(' · ')[7]} answers`); }
console.log(`${n - bad}/${n} passed`);
if (process.env.LIB) console.log(bad, 'answers differ from what this branch wants'); else assert.equal(bad, 0);
