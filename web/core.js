/* Camday — learner state, course rules and access.
   The learner's progress lives in the backend (Backend.saveProgress); marking happens on the server
   (Backend.submitTest) – this file only mirrors results for the screens. */
(function () {
  const STAGES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29], STAGE_UNITS = 14;
  // course keys: 7–9 = Science Stages 7–9; 10 + N = Mathematics Stage N, 13–19 (same machinery, their own units, tests and certificates)
  // 20 + N = English as a Second Language Stage N (21–29)
  const MATHS = g => g >= 10 && g < 20;
  const ESL = g => g >= 20;
  // 3–6 = Cambridge Primary Science Stages 3 to 6 (animated lessons, listening and speaking checks, experiment rooms)
  const PRIMARY = g => g <= 6;
  const stageNo = g => (ESL(g) ? g - 20 : MATHS(g) ? g - 10 : g);
  const levelName = g => (PRIMARY(stageNo(g)) ? 'Primary' : 'Lower Secondary');
  const subjectOf = g => (ESL(g) ? 'English as a Second Language' : MATHS(g) ? 'Mathematics' : 'Science');
  const stageName = g => (ESL(g) ? `Stage ${stageNo(g)} ESL` : MATHS(g) ? `Stage ${stageNo(g)} Mathematics` : `Stage ${g}`);
  const stageLabel = (g = STAGE) => (ESL(g) ? `Stage ${stageNo(g)} English (ESL)` : MATHS(g) ? `Stage ${stageNo(g)} Mathematics` : `Stage ${g} Science`);
  const unitCount = () => ((INDEX && INDEX.units && INDEX.units.length) || STAGE_UNITS);
  // the stage on screen (a learner can study every stage they are enrolled in)
  // stages switched off for learners (config lockedStages, e.g. Maths Stage 9 while it is reviewed); admins still open them
  const LOCKED = new Set((((window.ATOMIC_CONFIG || {}).lockedStages) || []).map(Number));
  const isAdminMe = me => !!(me && me.profile && me.profile.role === 'admin');
  const stageLocked = g => LOCKED.has(g) && !isAdminMe(S && S.me);
  let STAGE = (() => { try { const g = Number(localStorage.getItem('atomic.stage')); return STAGES.includes(g) ? g : 7; } catch (e) { return 7; } })();
  const pad2 = n => String(n).padStart(2, '0');
  const unitId = (n, g = STAGE) => `stage${g}-unit${pad2(n)}`;
  let UNO = 3;                       // the unit on screen
  let C = null, INDEX = null;        // C = that unit's content; INDEX = list of the stage's units
  const CACHE = {};
  // a visitor opens every lesson of Unit 3 of every course, with its practice, notes and experiment (TestRules.forAll); everything else shows in the menu but is locked.
  // guestSec: the lesson opened last, where the course page and the next step start
  const guestSec = () => { try { return localStorage.getItem('atomic.guest.sec') || '3.1'; } catch (e) { return '3.1'; } };
  const setGuestSec = id => { try { localStorage.setItem('atomic.guest.sec', id); } catch (e) { } };
  const FREE_SECTIONS = { includes: TestRules.forAll }, guestUnit = n => TestRules.GUEST_UNITS.includes(Number(n));
  // free plan (signed-in learner who has not bought this course): the whole of these units, with everything in them
  const PREVIEW = TestRules.FREE_UNITS, freeUnit = n => PREVIEW.includes(Number(n)), tryUnit = n => freeUnit(n) && mayTry(STAGE);
  const FREE_VIEW = new WeakMap();
  function view(pack) {   // the closed units of the free plan keep only their Core questions
    if (!pack || !freeMode() || tryUnit(pack.unit.n) || guestUnit(pack.unit.n)) return pack;
    if (!FREE_VIEW.has(pack)) FREE_VIEW.set(pack, Object.assign({}, pack, { freeTaster: true, sections: pack.sections.map(s => Object.assign({}, s, { prac: [], adv: [], ext: [], more: [] })) }));
    return FREE_VIEW.get(pack);
  }
  const refreshView = () => { if (CACHE[UNO]) C = view(CACHE[UNO]); };
  const BILLING_OFF = ((window.ATOMIC_CONFIG || {}).billing || 'off') === 'off';
  const BETA = { active: true, status: 'beta', plan: 'beta' };
  // no subscriptions any more: courses are bought once, access = the learner's active enrolments (S.enrolments) or the free plan
  const getSub = () => Promise.resolve(BETA);
  const S = { profiles: {}, current: null, me: null, learners: [], sub: { active: false, status: 'none' }, notes: [], states: {}, enrolments: [], final: null, finalAttempts: [] };

  const fresh = l => ({ id: l.id, name: l.certificate_name || l.nickname, alias: l.nickname, created: Date.parse(l.created_at) || Date.now(), ts: Date.now(),
    video: {}, items: {}, stopsWrong: {}, test: { drafts: {}, attempts: [] }, rem: {}, ws: [], last: null, cert: null, rank: {}, results: {}, days: [], time: 0 });
  const META = ['id', 'unit', 'name', 'alias', 'results', 'cert', 'learner'];   // unit: the one this work belongs to; it is kept there and nowhere else

  /* ---------- session ---------- */
  async function readIndex(g) {   // the list of units of course g; null: the server does not have it
    const setP = Backend.unitSettings().catch(() => []), r = await fetch(`content/stage${g}.json`); if (!r.ok) return null;
    const I = await r.json();
    try { const hid = (await setP).filter(x => x.hidden).map(x => x.unit); I.units.forEach(u => { if (hid.includes(unitId(u.n, g))) { u.ready = false; u.hiddenByAdmin = true; } }); I.hiddenExtra = hid; } catch (e) { }
    return I;
  }
  async function loadIndex() {   // at the start of the page: a course that the server does not have opens Science 7
    if (INDEX) return INDEX;
    const g = STAGE; let at = g, I = await readIndex(g); if (!I && g !== 7) I = await readIndex(at = 7);
    if (STAGE === g && !INDEX) { STAGE = at; INDEX = I || { units: [] }; }   // not when another course is open by now
    return INDEX;
  }
  // one request per unit even when the sidebar and the page ask for it at the same time; the content and its admin changes load side by side
  const PENDING = {};
  function fetchUnit(n, g = STAGE) {
    if (g === STAGE && CACHE[n]) return Promise.resolve(CACHE[n]);
    const id = unitId(n, g), key = id;
    if (!PENDING[key]) PENDING[key] = Promise.all([fetch(`content/${id}.json`).then(r => { if (!r.ok) throw new Error('content'); return r.json(); }), Backend.contentOverrides(id).catch(() => null)])
      .then(([pack, rows]) => { const out = applyRows(pack, rows); out.sections.forEach(s => { delete s.lab; if (levelOf(g) <= 5) s.more = []; }); if (g === STAGE) CACHE[n] = out; return out; }).finally(() => { delete PENDING[key]; });   // lesson labs are retired (the unit experiment replaces them); Stages 1–5 have no "More practice" (Extra) level
    return PENDING[key];
  }
  async function loadUnit(n) {
    const g = STAGE, pack = await fetchUnit(n); if (g !== STAGE) return C;   // another course was opened meanwhile, with its own unit
    UNO = n; C = view(CACHE[n] = pack); try { sessionStorage.setItem('atomic.unit', String(n)); } catch (e) { }
    return C;
  }
  async function peekUnit(n) { return fetchUnit(n); }
  // admin changes (edited or withdrawn questions) are applied to the built content as it loads
  function applyRows(pack, rows) { try { if (!rows || !rows.length) return pack; const ov = {}; rows.forEach(r => { ov[r.question_id] = { hidden: r.hidden, patch: r.patch }; }); return GradeCore.applyOverrides(pack, ov); } catch (e) { return pack; } }
  async function withOv(unit, pack) { try { return applyRows(pack, await Backend.contentOverrides(unit)); } catch (e) { return pack; } }
  const dropCache = () => move(async () => { for (const k of Object.keys(CACHE)) delete CACHE[k]; FINAL = null; try { await orStop(fetchUnit(UNO)); refreshView(); } catch (e) { } });
  const cached = n => CACHE[n] || null;
  let FINAL = null;
  async function loadFinal() { const g = STAGE; if (FINAL) return FINAL; const r = await fetch(`content/stage${g}-final.json`), F = r.ok ? await withOv(`stage${g}-final`, await r.json()) : null; if (g === STAGE) FINAL = F; return F; }
  const unitReady = n => !!((INDEX && INDEX.units.find(u => u.n === n)) || {}).ready;
  // one change of unit or course at a time: an older answer of the net that comes late is never put over what was asked for since, and no page is drawn in the middle of a change (STAGE-RACE-01, STAGE-RACE-02)
  let moving = null, stop = () => { };
  const orStop = p => Promise.race([p, new Promise((_, no) => { stop = () => no(Object.assign(new Error('another page was asked for'), { name: 'AbortError' })); })]);   // a change whose files or records do not come is given up when something else is asked for: after eight seconds, a slow net needs four or five. The next try asks for the files anew
  const settled = async () => { while (moving) { const t = setTimeout(() => { for (const k of Object.keys(PENDING)) delete PENDING[k]; stop(); }, 8000); await moving.catch(() => { }); clearTimeout(t); } };
  async function move(change) { while (moving) await settled(); const p = moving = change(); try { return await p; } finally { moving = null; } }
  const switchUnit = n => move(() => openUnit(n)), switchStage = g => move(() => openStage(g));
  // open another unit: every unit is open at any time (no need to finish the one before)
  async function openUnit(n) {
    if (n === UNO && C) return C;
    if (!unitReady(n)) throw new Error('not_ready');
    return change(STAGE, INDEX, n);
  }
  const firstUnit = (visitor, I = INDEX) => { const open = I.units.filter(u => u.ready); return (visitor && open.find(u => guestUnit(u.n)) || open[0] || { n: 1 }).n; };   // a visitor starts at the unit that is open to everybody
  async function openStage(g) {
    if (!STAGES.includes(g)) throw new Error('stage'); if (stageLocked(g)) throw new Error('locked'); if (g === STAGE && INDEX && C) return C;
    const I = await orStop(readIndex(g)); if (!I) throw new Error('content');
    return change(g, I, firstUnit(!S.me, I));
  }
  // the content and the learner's work are read first; then course, unit, content and work change in one step. So no page and no save sees half of a change, and when something does not come, what is open stays open (STAGE-RACE-03)
  async function change(g, I, n) {
    const was = cur(), who = S.current; flush();
    const [pack, put] = await orStop(Promise.all([fetchUnit(n, g), who && !S.guest && readLearner(who, g, n)]));
    if (S.current !== who) return change(g, I, n);   // somebody has signed in or out meanwhile: read again, for them
    if (g !== STAGE) { for (const k of Object.keys(CACHE)) delete CACHE[k]; FINAL = null; try { localStorage.setItem('atomic.stage', String(g)); } catch (e) { } }
    STAGE = g; INDEX = I; UNO = n; C = view(CACHE[n] = pack); try { sessionStorage.setItem('atomic.unit', String(n)); } catch (e) { }
    const st = S.guest ? (flush(), startGuest()) : put && put(); if (st && was) st.days = Array.from(new Set([...(st.days || []), ...(was.days || [])]));
    return C;
  }
  async function boot() {
    const idle = C && !S.me && !(S.guest && begun(cur()));   // a visitor who began nothing: an account starts at the first unit of its course, not at the one that is open to everybody
    const meP = Backend.me(); let visitor = false; meP.then(m => { visitor = !m; }, () => { });   // the account and the course content load side by side; that nobody is signed in is known before the list of units is here
    if (LOCKED.has(STAGE)) { const me0 = await meP.catch(() => null); if (!isAdminMe(me0)) { STAGE = 7; INDEX = null; C = null; for (const k of Object.keys(CACHE)) delete CACHE[k]; try { localStorage.setItem('atomic.stage', '7'); sessionStorage.removeItem('atomic.unit'); } catch (e) { } } }
    await loadIndex();
    let want = null; try { want = !idle && Number(sessionStorage.getItem('atomic.unit')); } catch (e) { }
    await loadUnit(want && unitReady(want) ? want : firstUnit(visitor));
    S.me = await meP; S.profiles = {}; S.current = null; S.guest = false; S.org = null; works.clear();
    if (!S.me) { if (!want) await loadUnit(firstUnit(true)); if (guestSaved()) startGuest(); return S; }   // a returning visitor carries on where they stopped
    [S.learners, S.sub, S.org] = await Promise.all([Backend.learners(), getSub().catch(() => ({ active: false, status: 'none' })), Backend.org ? Backend.org.me().catch(() => null) : null]);   // S.org: staff of a school
    const own = S.learners.find(l => l.user_id === S.me.user.id) || S.learners[0];
    let wantL = null; try { wantL = sessionStorage.getItem('atomic.learner'); } catch (e) { }
    const pick = (wantL && S.learners.find(l => l.id === wantL)) || own;
    if (pick) { let at, put; do { at = UNIT(); put = await readLearner(pick.id); } while (at !== UNIT()); put();   // once more when another unit was opened meanwhile
      if (pick.consent_status !== 'pending') await adoptGuest(); await ensureOwnStage(true); }   // waiting for the child's yes: a visitor's work stays in the browser until then
    return S;
  }

  /* ---------- guest: try topic 3.1 without an account (progress kept in this browser only) ---------- */
  const gkey = unit => { const [g, n] = unit.match(/\d+/g).map(Number); return 'atomic.guest.v1' + (g === 7 ? '' : '.s' + g) + (n === 3 && g === 7 ? '' : '.u' + n); };
  const guestSaved = () => { try { return Object.keys(localStorage).some(k => k.startsWith('atomic.guest.v1')); } catch (e) { return false; } };
  function startGuest() {
    const unit = UNIT(); let saved = null; try { saved = JSON.parse(localStorage.getItem(gkey(unit))); } catch (e) { }
    const st = Object.assign(fresh({ id: 'guest', nickname: 'Guest', created_at: new Date().toISOString() }), saved || {});
    st.id = 'guest'; st.unit = unit; st.alias = 'Guest'; st.name = 'Guest'; st.test = st.test || { drafts: {}, attempts: [] }; st.test.attempts = [];
    S.profiles = { guest: st }; S.current = 'guest'; S.guest = true;
    try { localStorage.setItem(gkey(unit), JSON.stringify(strip(st))); } catch (e) { }
    S.states = {}; try { for (const k of Object.keys(localStorage)) if (k.startsWith('atomic.guest.v1')) { const m = k.match(/\.u(\d+)$/), sg = k.match(/\.s(\d+)\./); if ((sg ? +sg[1] : 7) !== STAGE) continue; S.states[unitId(m ? +m[1] : 3)] = JSON.parse(localStorage.getItem(k)); } } catch (e) { }
    S.states[unit] = strip(st); lastXp = xpNow();
    return st;
  }
  // after sign-up / sign-in: bring the guest's work into the account where it has nothing yet: the unit that is open, and for a new account every unit the visitor worked in
  async function adoptGuest() {
    if (!guestSaved()) return false; const st = cur(); if (!st) return false;
    const has = x => !!x && (Object.keys(x.items || {}).length > 0 || Object.values(x.video || {}).some(v => v && (v.completed || v.pos > 1 || Object.keys(v.stops || {}).length)));
    const fresh0 = !Object.entries(S.states).some(([k, x]) => /-unit\d+$/.test(k) && has(x)), all = Object.keys(localStorage).filter(k => k.startsWith('atomic.guest.v1')); let any = false;
    for (const key of fresh0 ? all : [gkey(st.unit)]) { const of = f => Number((key.match(f) || [])[1]), unit = unitId(of(/\.u(\d+)$/) || 3, of(/\.s(\d+)/) || 7);
      let g = null; try { g = JSON.parse(localStorage.getItem(key)); } catch (e) { }
      const to = unit === st.unit ? st : Object.assign(fresh(st.learner), S.states[unit], { id: st.id, unit, ts: Date.now() });
      if (has(g) && !has(to)) { for (const k of ['video', 'items', 'stopsWrong', 'ws', 'days', 'marks', 'exp', 'notes']) if (g[k]) to[k] = g[k]; to.ts = Math.max(Date.now(), (to.ts || 0) + 1); S.states[unit] = strip(to); works.set(to, null); any = true; }
      try { localStorage.removeItem(key); } catch (e) { } }
    flush(); return any;
  }
  // what the family allowed (newest row first); no row = no. Visitors have nobody to ask, so nothing optional is on for them
  const may = kind => { if (S.guest) return false; const r = (S.choices || []).find(x => x.kind === kind); return !!(r && r.given); };
  const refreshChoices = async () => { S.choices = await Backend.choices(S.current); return S.choices; };
  const strip = st => { const c = {}; for (const k of Object.keys(st)) if (!META.includes(k)) c[k] = st[k]; c.test = { drafts: (st.test || {}).drafts || {} }; return c; };
  async function selectLearner(id) { if (!S.learners.some(x => x.id === id)) return null; works.clear(); return (await readLearner(id))(); }
  const loose = () => Object.fromEntries(Object.entries(S.states).filter(([k]) => !/-unit\d+$/.test(k)).map(([k, v]) => [k, JSON.stringify(v)])); let sure = {};   // what belongs to no unit (word book, review cards, plan, games), and what of it the server surely has
  { const save = Backend.saveProgress; Backend.saveProgress = function (id, k, x) { const p = save.apply(this, arguments); if (!/-unit\d+$/.test(k)) { const v = JSON.stringify(x); p.then(() => { sure[k] = v; }, () => { }); } return p; }; }
  // everything of a learner for one unit; what comes back puts it in place
  async function readLearner(id, g = STAGE, n = UNO) {
    const l = S.learners.find(x => x.id === id), unit = unitId(n, g), before = { ...sure }; if (!l) throw new Error('learner');
    // the learner's records load side by side (one round trip to the server, not ten one after the other)
    // opt: may be missing. Not the work of the other units and not the courses: read as none, a review written after it would replace all the cards, and a plan would look like the free one (LOAD-PART-01)
    const opt = (f, d) => Promise.resolve().then(f).catch(() => d);
    const [saved, attempts, results, days, cert, states, enrol, tester, choices] = await Promise.all([
      Backend.loadProgress(id, unit), Backend.attempts(id, unit), Backend.unitResults(id),
      opt(() => Backend.allDays ? Backend.allDays(id) : [], []), Backend.certificate(id, g),
      Backend.allStates ? Backend.allStates(id) : {},
      (async () => { if (Backend.checkAccess) await Backend.checkAccess(id).catch(() => { }); return Backend.enrolments ? Backend.enrolments(id) : []; })(),   // a year without study closes bought courses: check first, then read them
      opt(() => (Backend.isTester ? Backend.isTester(id) : false), false), opt(() => Backend.choices(id), [])]);
    return () => {
      const mine = [...works.keys()].filter(x => x.id === id), own = mine.find(x => x.unit === unit), newer = (x, s) => (x && (!s || x.ts > s.ts) ? strip(x) : s);   // what this page changed a moment ago was perhaps not at the server yet when it answered
      const st = Object.assign(fresh(l), newer(own, saved));
      st.id = l.id; st.unit = unit; st.name = l.certificate_name || l.nickname; st.alias = l.nickname; st.learner = l;
      st.test = st.test || { drafts: {}, attempts: [] };
      st.test.attempts = attempts;
      st.results = results;
      st.days = Array.from(new Set([...(st.days || []), ...(days || [])]));   // the streak counts every unit
      st.cert = cert;
      const old = S.states, now = S.current === id ? loose() : {}; S.states = states || {}; for (const x of mine) S.states[x.unit] = newer(x, S.states[x.unit]);
      const kept = Object.keys(now).filter(k => now[k] !== before[k]); for (const k of kept) S.states[k] = old[k];   // the same for a word or a card that the server did not surely have when it was asked
      sure = Object.assign(loose(), Object.fromEntries(kept.map(k => [k, sure[k]])));
      S.enrolments = enrol || []; S.tester = !!tester; S.choices = choices || [];
      S.multiStage = !!(Backend.isMultiStage && Backend.isMultiStage(id));   // preview only (automated tests)
      if (own) { works.delete(own); works.set(st, newer(own, saved) === saved || null); }   // ours is the newer one: it goes out (again), whatever became of its last save
      S.profiles = { [id]: st }; S.current = id; S.states[unit] = strip(st); lastXp = xpNow();
      refreshView();   // free plan: hide what the learner has not bought
      try { sessionStorage.setItem('atomic.learner', id); } catch (e) { }
      return st;
    };
  }
  function leaveLearner() { flush(); S.current = null; S.profiles = {}; try { sessionStorage.removeItem('atomic.learner'); } catch (e) { } }
  async function refreshAccount() { S.me = await Backend.me(); if (!S.me) return; S.learners = await Backend.learners(); S.sub = await getSub().catch(() => S.sub); }

  const cur = () => (S.current ? S.profiles[S.current] : null);
  let saveTimer = null;
  const works = new Map();   // every work that changed on this page, and how its save stands: null = to be sent (or not taken), an object = on its way, true = taken. Each goes out under its own unit, also when another one is open by then
  // what each day brought: [XP, seconds]. Kept with the unit for three weeks; the home page adds the units up (DAY-LOG)
  const dayLog = st => { const L = st.log = st.log || {}, d = today(); if (!L[d]) { Object.keys(L).sort().slice(0, -20).forEach(k => delete L[k]); L[d] = [0, 0]; } return L[d]; };
  function persist() {
    const st = cur(); if (!st) return;
    st.ts = Math.max(Date.now(), (st.ts || 0) + 1); const d = today(); st.days = st.days || []; if (!st.days.includes(d)) st.days.push(d);
    S.states[st.unit] = strip(st);
    const x = xpNow(); if (lastXp != null && x > lastXp) { dayLog(st)[0] += x - lastXp; const L0 = TestRules.levelOf(lastXp), L1 = TestRules.levelOf(x); try { window.dispatchEvent(new CustomEvent('atomic:xp', { detail: { gain: x - lastXp, xp: x, level: L1, levelUp: L1 > L0 } })); } catch (e) { } }
    lastXp = x;
    works.set(st, null); clearTimeout(saveTimer); saveTimer = setTimeout(flush, 800);
  }
  /* ---------- XP & levels across every unit (same formula as the server) ---------- */
  let lastXp = null;
  const unitPasses = () => { const st = cur(); return st ? Object.keys(st.results || {}).filter(k => !/-final$/.test(k)).length : 0; };
  const xpNow = () => TestRules.xpTotal(S.states, unitPasses());
  function levelInfo() { const xp = xpNow(), L = TestRules.levelOf(xp), a = TestRules.xpForLevel(L), b = TestRules.xpForLevel(L + 1); return { xp, level: L, from: a, to: b, pct: Math.round((xp - a) / (b - a) * 100) }; }
  /* ---------- study time: active seconds per unit (counted only while the page is visible and in use) ---------- */
  let lastAct = Date.now();
  const activity = () => { lastAct = Date.now(); };
  ['pointerdown', 'keydown', 'scroll', 'touchstart'].forEach(e => window.addEventListener(e, activity, { passive: true }));
  setInterval(() => { const st = cur(); if (!st || document.hidden || sitting(st) && !document.body.classList.contains('exam-mode')) return;   // a paper runs in another tab: this one has older answers and saves nothing by itself (TAB-OLD-01)
    const playing = !!document.querySelector('video') && [...document.querySelectorAll('video')].some(v => !v.paused);
    if (playing || Date.now() - lastAct < 120000) { st.time = (st.time || 0) + 15; dayLog(st)[1] += 15; if ((st.time % 60) === 0) persist(); else S.states[st.unit] = strip(st); } }, 15000);
  const unitSeconds = n => ((S.states[unitId(n)] || {}).time) || 0;
  const totalSeconds = () => Object.entries(S.states || {}).filter(([k]) => k.startsWith(`stage${STAGE}-`)).reduce((a, [, x]) => a + ((x && x.time) || 0), 0);
  const estMinutes = n => (((INDEX && INDEX.units.find(u => u.n === n)) || {}).est) || 0;
  let saving = null;   // the last save on its way to the server
  function flush() {
    const out = [...works.keys()].filter(st => works.get(st) === null); if (!out.length) return saving;
    return saving = Promise.all(out.map(st => {
      if (st.id === 'guest') { works.delete(st); try { localStorage.setItem(gkey(st.unit), JSON.stringify(strip(st))); } catch (e) { } return null; }
      const save = {}, end = taken => { if (works.get(st) === save) works.set(st, taken || null); }; works.set(st, save);   // end: it may have changed again meanwhile
      // shortcut: a save that failed here goes over what another tab did in the same unit since, until the database refuses an older ts
      return Backend.saveProgress(st.id, st.unit, strip(st)).then(() => end(true), () => end(false)); }));   // attempts live on the server
  }
  const signOut = async () => { await Promise.race([flush(), new Promise(r => setTimeout(r, 3000))]); await Backend.signOut(); };   // the last answers first: the server takes none after the sign-out. Three seconds at most
  window.addEventListener('pagehide', flush); document.addEventListener('visibilitychange', () => { if (document.hidden) flush(); });   // phones often never fire pagehide

  /* ---------- access ---------- */
  const canOpen = secId => (S.guest ? FREE_SECTIONS.includes(secId) : freeMode() ? FREE_SECTIONS.includes(secId) || tryUnit(parseInt(secId)) : !!S.sub.active);   // an account keeps what a visitor has, in every course (SIGNUP-CLOSES-02)
  // the Unit Test of unit n: with an account, its marks belong to a learner
  const unitRight = n => !S.guest && (freeMode() ? tryUnit(n) : !!S.sub.active);
  // the book, the reading pack and the experiment of unit n: also for everybody in the units that are open to all (GUEST-UNIT-01)
  const bookLock = () => (unitRight(UNO) || guestUnit(UNO) ? null : payLock(UNO));

  /* ---------- progress rules ---------- */
  const secs = () => C.sections;
  const sec = id => C.sections.find(s => s.id === id);
  const vstate = (st, sid) => (st.video[sid] = st.video[sid] || { pos: 0, stops: {}, completed: false });
  const stopRec = (vs, id) => { const r = vs.stops[id] = vs.stops[id] || { tries: 0 }; if (vs.completed && !r.done) r.extra = true; return r; };   // a question still open in a finished lesson came later: it is review and earns no XP, also when it was opened before this mark (JOBS-XP-01)
  // Redo wrong answers, Question Bank, Revise by topic: a finished go opens locked, so it stays as history and a new one is put after it in `again` (REDO-LOCK-01); only the first go can earn XP
  function openDrill(st, ns, ids) {
    const D = st.drill = st.drill || {}, last = r => (r.again || [r]).slice(-1)[0], over = r => !!(r.done || r.score != null);   // a score: right, or both tries used (the learner may leave at the explanation)
    const all = ids.every(id => D[ns + ':' + id] && over(last(D[ns + ':' + id])));   // nothing left to do in this list: it starts again
    return ids.map(id => {
      const k = ns + ':' + id, r = D[k] = D[k] || { tries: 0 }; let go = last(r);
      const review = !!(st.items[id] || {}).done || C.sections.some(s => s.stops.some(x => x.q.id === id)) || Object.keys(D).some(x => x !== k && x.endsWith(':' + id) && over(D[x]));   // answered before: in Practice, at its pause in the lesson or in another drill
      if (review && !r.done) r.extra = true;
      if (over(go) && (all || !(go.ok && go.tries === 1))) (r.again = r.again || []).push(go = { tries: 0 });
      return { rec: go, free: review || go !== r };
    });
  }
  const banked = (st, id, rec) => { const b = Object.entries(st.drill || {}).find(([k, r]) => k.endsWith(':' + id) && r.done && !r.extra); if (b && !rec.done) rec.bank = TestRules.pts(b[1]); return !!b; };   // done in the Question Bank: its points are counted (TestRules.xpOfState), so Practice promises none, and its record keeps them
  const stopDone = (st, sid, stop) => !!((vstate(st, sid).stops[stop.id] || {}).done);
  const stopsLeft = (st, s) => s.stops.filter(x => !stopDone(st, s.id, x));
  const isRead = s => !!(s.lesson && !s.lv);   // a reading lesson with no video (Maths without a video yet)
  const videoDone = (st, s) => vstate(st, s.id).completed;   // set only when every pause question was answered; it stays when a lesson gets other questions later (no learner is sent back)
  const reqLeft = (st, s) => s.req.filter(q => !((st.items[q.id] || {}).done));
  const reqDone = (st, s) => s.req.length - reqLeft(st, s).length;   // ESL Stages 1-2 have 9-15 Core questions a topic, not 8
  const secDone = (st, s) => videoDone(st, s) && reqLeft(st, s).length === 0;
  // a Core question as learners see it: "Core question 3", or in the four-level courses "required question · Easy Q3" (its place in the Practice room)
  const reqName = (s, q) => { const P = window.PracticeLevels; if (!P || !P.applies(STAGE)) return `Core question ${s.req.indexOf(q) + 1}`; const l = P.levelOf(q, 'req'); return `required question · ${P.NAME[l]} Q${P.byLevel(s)[l].indexOf(q) + 1}`; };
  const secIndex = sid => C.sections.findIndex(s => s.id === sid);
  const payLock = id => (S.guest ? { reason: `Without an account Unit ${TestRules.GUEST_UNITS.join(' and ')} of every course is open. A free account opens Units ${PREVIEW.join(' and ')}, a plan opens every unit.`, what: freeUnit(parseInt(id)) ? 'a free account' : 'an account and a plan', route: 'signup', paywall: true, guest: true }
    : freeMode() ? { reason: 'Opens with a plan.', what: `the Cambridge ${stageName(STAGE)} course`, route: 'plans', paywall: true }
    : { reason: `This topic is part of the full Cambridge ${stageName(STAGE)} course.`, what: `the Cambridge ${stageName(STAGE)} course`, route: 'plans', paywall: true });
  const unitLock = () => (unitRight(UNO) ? null : payLock(UNO));
  function secLock(st, s) {
    if (!canOpen(s.id)) return payLock(s.id);
    if (S.guest || freeMode() && FREE_SECTIONS.includes(s.id)) return null;   // a visitor opens the lessons in any order, and signing up closes nothing that was open
    return seqLock(C, st, s, UNIT());
  }
  const unitOpen = unit => !!S.tester || TestRules.isOpen(unit);
  const practiceOpen = (st, s) => S.guest || freeMode() && FREE_SECTIONS.includes(s.id) || videoDone(st, s) || unitOpen(UNIT());   // Practice comes after the film; a visitor may start with it, and signing up closes nothing that was open (SIGNUP-CLOSES-01)
  // the sequential rule for any unit's content/state (used by the sidebar for units not on screen)
  function seqLock(content, st, s, unit) {
    if (unitOpen(unit)) return null;
    const i = content.sections.findIndex(x => x.id === s.id); if (i <= 0) return null;
    const prev = content.sections[i - 1]; if (secDone(st, prev)) return null;
    return { reason: `Finish section ${prev.id} first.`, ...firstMissingIn(st, prev) };
  }
  function firstMissingIn(st, s) {
    if (!videoDone(st, s)) return { what: isRead(s) ? `Section ${s.id} lesson (${stopsLeft(st, s).length} check question(s) left${vstate(st, s.id).completed ? '' : ', not marked as finished'})` : `Section ${s.id} video (${stopsLeft(st, s).length} pause question(s) left${vstate(st, s.id).completed ? '' : ', not watched to the end'})`, route: 'v-' + s.id.replace('.', '-') };
    const q = reqLeft(st, s)[0]; if (!q) return null;
    const i = s.req.indexOf(q);
    return { what: `the “${QE.TYPE_VI[q.type]}” task (${reqName(s, q)}) in section ${s.id}`, route: 'ex-' + s.id.replace('.', '-'), idx: i, tab: 'req' };
  }
  const expStep = () => { const xp = window.CamExp && CamExp.get(UNIT()); return { what: 'The unit experiment' + (xp ? ` – ${xp.title}` : ''), route: 'xp' }; };
  // the shared rule (the server asks the same at the start and at the hand-in), here in words and with the way to each thing
  function missingForTest(st) {
    if (S.tester) return [];
    return TestRules.missingForTest(C, st, UNIT(), ((st.test || {}).attempts || []).length).map(m => {
      if (m.kind === 'exp') return expStep();
      const s = sec(m.sec), q = s.req[m.idx], r = s.id.replace('.', '-');
      if (m.kind === 'video') return { what: `Section ${s.id} ${isRead(s) ? 'lesson' : 'video'} – ${s.title}` + (stopsLeft(st, s).length ? ` (${stopsLeft(st, s).length} ${isRead(s) ? 'check' : 'pause'} question(s) left)` : (isRead(s) ? ' (not marked as finished)' : ' (not watched to the end)')), route: 'v-' + r };
      return { what: `Section ${s.id} · ${reqName(s, q)}: ${QE.TYPE_VI[q.type]} – “${q.prompt.slice(0, 60)}${q.prompt.length > 60 ? '…' : ''}”`, route: 'ex-' + r, idx: m.idx, tab: 'req' };
    });
  }

  /* ---------- one stage per learner (B2C plans) ----------
     A learner studies ONE stage level (learners.stage = 1–9) and opens only the courses they bought for it:
     Science (key N), Mathematics (10 + N), ESL (20 + N), one by one or as the whole-stage bundle.
     Another level opens only after MOVE_ON % of the practice and Unit Tests of the current level are done (the server checks the tests). */
  const MOVE_ON = TestRules.MOVE_ON;
  const levelOf = g => g % 10;
  const subjectKeys = lv => [lv, 10 + lv, 20 + lv].filter(k => STAGES.includes(k));
  const learnerStage = () => { const st = cur(); return (st && st.learner && st.learner.stage) || 7; };
  const myCourses = () => (S.enrolments || []).filter(TestRules.running).map(e => e.stage);   // bought and still open (not expired / refunded)
  // the 1-year plan opens Tutor Camday and speaking with the Tutor (server: has_tutor)
  const orgStudent = () => { const st = cur(); return !!(st && st.learner && st.learner.org_id); };   // a school's student: no prices, no checkout
  const hasTutor = () => !!S.tester || (S.enrolments || []).some(e => TestRules.running(e) && e.term === '12m');
  const expiredCourses = () => (S.enrolments || []).filter(e => e.status !== 'refunded' && !TestRules.running(e)).map(e => e.stage);
  // the free units of a subject the learner has not bought are open to try (the terms, "Try it free")
  const mayTry = g => !!(S.current && !S.guest) && STAGES.includes(g) && !stageLocked(g) && TestRules.mayTry(cur().learner, g);
  // free plan: a signed-in learner studying a course they have not bought (staff and testers see everything)
  function freeMode() { return !!(S.current && !S.guest && !isAdminMe(S.me) && !S.tester && !myCourses().includes(STAGE)); }
  const enrolled = stage => stageLocked(stage) ? false : S.guest ? stage === 7 : isAdminMe(S.me) ? true : myCourses().includes(stage);   // admins can open every course
  async function enrol(stage, amount) { const st = cur(); await Backend.enrol(st.id, stage, amount); await afterPurchase(); return true; }
  // one checkout for one or more courses of the same stage (Paddle when billing is on, the test checkout otherwise)
  async function buy(stages, amount, term, via, order) { const st = cur();   // term: '6m' (default) or '12m'; via: 'payos' = bank transfer on payOS's page, else the card checkout; order: { version, base, vat, total } the buyer agreed to
    if (Backend.buyCourses) await Backend.buyCourses(st.id, stages, amount, term, via, order); else for (const k of stages) await Backend.enrol(st.id, k, amount, term);
    await afterPurchase(); return true; }
  async function afterPurchase() { const st = cur(); S.enrolments = await Backend.enrolments(st.id); refreshView();
    const L = await Backend.learners().catch(() => null); const l = L && L.find(x => x.id === st.id); if (l) { st.learner = l; S.learners = L; } return true; }
  // progress of one course (key g) or of the learner's whole level: % of lessons finished and % of Unit Tests passed
  const IDX = {};
  async function courseIndex(g) { if (g === STAGE && INDEX) return INDEX; if (!IDX[g]) { try { const r = await fetch(`content/stage${g}.json`); IDX[g] = r.ok ? await r.json() : { units: [] }; } catch (e) { IDX[g] = { units: [] }; } } return IDX[g]; }
  async function courseProgress(g, st0) {
    const st = st0 || cur(); const ix = await courseIndex(g); const units = (ix.units || []).filter(u => u.ready !== false);
    let secs = 0, done = 0, passed = 0, qs = 0, qd = 0;
    for (const u of units) {
      const key = `stage${g}-unit${String(u.n).padStart(2, '0')}`; const sv = (g === STAGE && u.n === UNO ? st.video : ((S.states[key] || {}).video)) || {};
      for (const s of u.sections || []) { secs++; if ((sv[s.id] || {}).completed) done++; }
      const items = (g === STAGE && u.n === UNO ? st.items : ((S.states[key] || {}).items)) || {};   // practice: questions done of the unit's questions that count
      qs += u.qs || 0; qd += PracticeLevels.countDone(items, u.qs || 0);
      if (st && st.results && st.results[key]) passed++;
    }
    return { lessons: secs ? Math.round(done / secs * 100) : 0, practice: qs ? Math.min(100, Math.round(qd / qs * 100)) : 0, qs, qd, tests: units.length ? Math.round(passed / units.length * 100) : 0, units: units.length, passed, secs, done };
  }
  // island stars (game map, Primary): 1 = every lesson of the unit finished, 2 = its Unit Test done, 3 = Unit Test 80 % or more
  function unitStars(n, st0) {
    const st = st0 || cur(), key = unitId(n), u = ((INDEX && INDEX.units) || []).find(x => x.n === n) || {};
    const sv = (n === UNO ? st.video : ((S.states[key] || {}).video)) || {}, r = (st.results || {})[key];
    const lessons = (u.sections || []).length && u.sections.every(s => (sv[s.id] || {}).completed);
    return { stars: (lessons ? 1 : 0) + (r ? 1 : 0) + (r && r.pct >= 80 ? 1 : 0), lessons: !!lessons, test: r ? r.pct : null, done: (u.sections || []).filter(s => (sv[s.id] || {}).completed).map(s => s.id) };
  }
  async function levelProgress(lv) {
    lv = lv || learnerStage(); const keys = myCourses().filter(k => levelOf(k) === lv); if (!keys.length) return { lessons: 0, practice: 0, tests: 0, ready: false, left: { practice: 0, tests: 0 }, keys };
    let secs = 0, done = 0, units = 0, passed = 0, qs = 0, qd = 0;
    for (const k of keys) { const p = await courseProgress(k); secs += p.secs; done += p.done; units += p.units; passed += p.passed; qs += p.qs; qd += p.qd; }
    const p = TestRules.moveOn(qd, qs), t = TestRules.moveOn(passed, units);
    return { lessons: secs ? Math.round(done / secs * 100) : 0, practice: p.pct, tests: t.pct, ready: p.ok && t.ok, left: { practice: p.left, tests: t.left }, keys };
  }
  // may the learner buy course g? the same level: always; another level: only when the current level is MOVE_ON % done
  async function canBuy(g) { if (S.guest || orgStudent()) return false; if (S.tester || S.multiStage || isAdminMe(S.me)) return true; if (stageLocked(g)) return false; if (!myCourses().length) return true; if (levelOf(g) === learnerStage()) return true; return (await levelProgress()).ready; }
  // a Unit Test that is open now, by its own clock. It goes on when the plan ends meanwhile, also after the page is loaded again; the server says the same (gate in submit-test.js), and no other paper starts (PLAN-END-02)
  // the paper sat last has been handed in, also where the reply got lost and its draft is still there (DRAFT-SENT-01)
  const sitting = st => Object.entries(((st || {}).test || {}).drafts || {}).some(([form, d]) => d && d.deadline > Date.now() && form !== ((st.test.attempts || []).slice(-1)[0] || {}).form);
  // [course, unit] of the open paper, in course g or in whatever course: the work of every course comes with the learner
  const sittingAt = g => [UNIT(), ...Object.keys(S.states)].filter(u => /^stage\d+-unit\d+$/.test(u) && sitting(u === UNIT() ? cur() : S.states[u])).map(u => u.match(/\d+/g).map(Number)).find(x => !g || x[0] === g);
  // the free plan stands at a unit that is open: the one with a running test, the last one with work in it, else the first. The marks of a paper stay in reach when its plan is over, also while another course runs or the learner has moved on to another Stage (PLAN-MARKS-01, PLAN-MARKS-02)
  const atMarks = () => location.hash === '#result' && !!lastAttempt(cur());
  const begun = st => Object.values(st.video).some(v => v.pos || v.completed || Object.keys(v.stops).length) || Object.keys(st.items).length > 0;   // an entry alone says nothing: a page makes one for every lesson it lists
  const freeStart = async () => { if (S.guest) { if (!guestUnit(UNO) && !begun(cur())) await switchUnit(firstUnit(true)); return; }   // a visitor: at the open unit, unless they began lesson 1.1 by an old link
    const n = freeMode() && (sittingAt(STAGE) || [])[1]; if (n || freeMode() && !freeUnit(UNO) && !atMarks()) await switchUnit(n || PREVIEW.filter(n => S.states[unitId(n)]).pop() || PREVIEW[0]); };
  // after signing in, open one of the learner's own courses
  async function ensureOwnStage(atBoot) {
    if (S.guest || !cur() || isAdminMe(S.me) || S.tester) return;
    // an open paper comes first, in whatever course: on another device, or after another course was opened in a second tab. A link into a lesson or a course still leads there (PLAN-END-03)
    const at = atBoot && !/^#\w+-\d/.test(location.hash) && sittingAt(); if (at) try { if (at[0] !== STAGE) await switchStage(at[0]); await switchUnit(at[1]); return; } catch (e) { }
    const mine = myCourses().filter(k => STAGES.includes(k) && !stageLocked(k));
    if (!mine.length) {   // free plan: the learner's own Science stage, at a free unit
      const lv = learnerStage(); try { if (levelOf(STAGE) !== lv && !sittingAt(STAGE) && !atMarks() && STAGES.includes(lv) && !stageLocked(lv)) await switchStage(lv); if (atBoot) await freeStart(); } catch (e) { }
      return; }
    if (mine.includes(STAGE) || atMarks()) return;
    if (sittingAt(STAGE)) return freeStart();
    const lv = learnerStage(); const best = mine.find(k => k === lv) || mine.find(k => levelOf(k) === lv) || mine[0];
    try { await switchStage(best); } catch (e) { }
  }

  /* ---------- exam room clock (the server keeps the official start time) ---------- */
  async function startClock(unit, form, T = unit === UNIT() && C.tests || {}) {   // T: the papers as the page holds them
    const was = unit === UNIT() && cur().test.drafts[form], now = was && (((await Backend.loadProgress(cur().id, unit).catch(() => null) || {}).test || {}).drafts || {})[form];
    if (now && (!was.deadline || now.ts > was.ts)) Object.assign(was, now);   // another tab has written answers since this one was loaded: they go on, not the older copy (TAB-OLD-01)
    if (cur()) works.set(cur(), null); await flush();   // the server looks at the saved work before it starts the clock: what this page shows, not an older copy another tab has saved (the hand-in sends it too)
    // the server marks the questions it gives out at the start. A page with other ones (open while they changed, or loaded again since) takes the server's; then the clock starts, or goes on (AB-LIVE-SITTING-02)
    let r; for (let n = 0; !r; n++) try { r = await Backend.startTest({ learnerId: cur().id, unit, form, rev: T[form] ? TestRules.paperRev(T[form]) : undefined }); } catch (x) { if (!x.paper || n > 1) throw x; T[form] = x.paper; }   // twice: during a change two servers may hold different questions
    const skew = r.now ? Date.now() - Date.parse(r.now) : 0;   // the device clock may differ from the server's
    return { at: Date.parse(r.startedAt), deadline: Date.parse(r.deadline) + skew, minutes: r.minutes, fresh: r.fresh != null ? !!r.fresh : Date.parse(r.now) - Date.parse(r.startedAt) < 10000 };   // a sitting that starts now
  }

  /* ---------- end-of-year exam ---------- */
  async function refreshFinal() { const st = cur(), g = STAGE; if (!st || S.guest) { S.finalAttempts = []; return []; } const list = await Backend.attempts(st.id, `stage${g}-final`); if (g === STAGE) S.finalAttempts = list; return list; }
  const finalPassed = () => (S.finalAttempts || []).some(a => a.status === 'final' && a.passed);
  async function submitFinal(form, answers, clientKey, meta) {
    const st = cur(); const r = await Backend.submitTest({ learnerId: st.id, unit: `stage${STAGE}-final`, form, answers, clientKey, meta });
    await refreshFinal(); st.solutions = Object.assign(st.solutions || {}, r.solutions); return r;
  }

  /* ---------- test (marked on the server) ---------- */
  const attempts = st => st.test.attempts;
  const lastAttempt = st => attempts(st)[attempts(st).length - 1] || null;
  const passed = st => attempts(st).some(a => a.status === 'final' && a.passed);
  const isPass = (score, max) => TestRules.isPass(score, max);
  const nextForm = st => TestRules.nextForm(attempts(st).length);
  const remKey = (a, qid) => `rem${a.n}:${qid}`;
  const remLeft = (st, a) => (a.remed || []).filter(id => !((st.rem[remKey(a, id)] || {}).done));
  function testState(st, miss = missingForTest(st), n = UNO) {   // Tests & exams asks it for every unit n, with what is still to do there
    if (S.guest) return { state: 'guest' };
    if (!unitRight(n) && !sitting(st)) return { state: 'paywall', free: freeMode(), last: lastAttempt(st) };
    if (miss.length) return { state: 'locked', miss };
    const la = lastAttempt(st);
    if (passed(st)) return { state: 'passed', last: la };
    if (!la) return { state: 'ready', form: 'A' };
    if (la.status === 'pending') return { state: 'pending', last: la };
    if (!S.tester && remLeft(st, la).length) return { state: 'remediate', last: la, left: remLeft(st, la) };   // testers skip review, as the server does (submit-test.js)
    return { state: 'ready', form: nextForm(st), retake: true };
  }
  async function submitTest(st, form, answers, clientKey, meta, unitId) {
    flush(); works.set(st, null); await Backend.saveProgress(st.id, st.unit, strip(st));
    const r = await Backend.submitTest({ learnerId: st.id, unit: st.unit, form, answers, clientKey, meta });
    const i = st.test.attempts.findIndex(a => a.id === r.attempt.id);
    if (i >= 0) st.test.attempts[i] = r.attempt; else st.test.attempts.push(r.attempt);
    st.solutions = Object.assign(st.solutions || {}, r.solutions);
    await refreshResults(st); return r;
  }
  async function refreshAttempts(st) { st.test.attempts = await Backend.attempts(st.id, st.unit); await refreshResults(st); }
  async function refreshResults(st) { st.results = await Backend.unitResults(st.id); }
  const UNIT = () => unitId(UNO);

  /* ---------- course / ranking / certificate ---------- */
  function unitStatus(st, n) {
    if (st && st.results && st.results[unitId(n)]) return 'passed';
    return unitReady(n) ? 'open' : 'soon';
  }
  function rankScore(st) {
    const list = Object.entries(st.results || {}).filter(([k]) => k.startsWith(`stage${STAGE}-unit`)).map(([, r]) => r.pct);
    if (!list.length) return null;
    return { score: list.reduce((a, b) => a + b, 0) / list.length, units: list.length };
  }
  // certificate (one per subject and stage): every Unit Test of the stage passed – the server checks the same rule
  const stageComplete = st => Object.keys(st.results || {}).filter(k => k.startsWith(`stage${STAGE}-unit`)).length >= unitCount();
  async function certificate(st) { if (S.guest) return null; if (st.cert) return st.cert; if (!stageComplete(st)) return null; st.cert = await Backend.issueCertificate(st.id, unitCount(), STAGE); return st.cert; }
  function competitionRank(rows) {
    rows.sort((a, b) => b.score - a.score);
    let prev = null, rank = 0; rows.forEach((r, i) => { const k = Math.round(r.score * 100); if (k !== prev) { rank = i + 1; prev = k; } r.rank = rank; });
    return rows;
  }

  /* ---------- XP & streak (motivation only; never used for ranking) ---------- */
  function xp(st) {
    let x = 0;
    C.sections.forEach(s => {
      const vs = vstate(st, s.id); Object.values(vs.stops).forEach(r => { if (r && r.done && !r.extra) x += r.ok && r.tries === 1 ? 10 : 5; });   // as TestRules.xpOfState: what was earned with an earlier film stays, review adds nothing
      if (vs.completed) x += 20;
      s.req.concat(s.prac, s.adv, (s.reserve || []).filter(q => q.pool !== 'more')).forEach(q => {   // a question moved to reserve keeps its XP
      const r = st.items[q.id]; if (r && r.done) x += Math.round((r.score || 0) * 10) + 2 + (q.adv && r.ok ? 10 : 0); });
    });
    if (passed(st)) x += 100; x += (st.ws || []).length * 5;
    return x;
  }
  /* ---------- streak: consecutive days with any learning activity ---------- */
  const pad = n => String(n).padStart(2, '0');
  const dstr = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
  const today = () => dstr(new Date());
  const frozen = () => ((S.states || {}).streak || {}).used || [];   // days covered by a streak freeze
  function streak(st) {
    const days = new Set([...(st.days || []), ...frozen()]); let n = 0; const d = new Date();
    if (!days.has(dstr(d))) d.setDate(d.getDate() - 1);   // today does not break the streak until it is over
    while (days.has(dstr(d))) { n++; d.setDate(d.getDate() - 1); }
    return n;
  }
  function week(st) {   // Monday→Sunday of this week: [{d, label, met, today, s: seconds studied, in every course}]
    const days = new Set(st.days || []), fz = new Set(frozen()), out = [], d = new Date(); const t = dstr(d); d.setDate(d.getDate() - ((d.getDay() + 6) % 7));
    const all = Object.values(Object.assign({}, S.states, { [UNIT()]: st }));
    for (let i = 0; i < 7; i++) { const k = dstr(d); out.push({ d: k, s: all.reduce((a, x) => a + (((x && x.log) || {})[k] || [0, 0])[1], 0), label: 'MTWTFSS'[i], met: days.has(k), frozen: !days.has(k) && fz.has(k), today: k === t }); d.setDate(d.getDate() + 1); }
    return out;
  }


  /* ---------- next activity ---------- */
  function nextActivity(st) {
    if (sitting(st) && testState(st).state === 'ready') return { label: `Go back to Unit Test ${UNO}`, route: 'test' };   // its clock runs
    if (S.guest && !guestUnit(UNO) && !begun(st)) { const n = firstUnit(true); return { label: `Open Unit ${n}`, route: 'u-' + n }; }
    const k = Math.max(0, secs().findIndex(s => canOpen(s.id)));   // start with the first open topic, also where lesson 1.0 comes before it
    for (const s of secs().slice(k).concat(secs().slice(0, k))) {
      const lock = secLock(st, s);
      if (lock) { if (lock.guest) return { label: freeUnit(parseInt(s.id)) ? `Sign up free to open topic ${s.id}` : 'Sign up to go on learning', route: 'signup' }; if (lock.paywall) return { label: 'See plans', route: 'pricing' }; break; }
      if (!videoDone(st, s)) return { label: isRead(s) ? `Read the section ${s.id} lesson` : `Watch the section ${s.id} video`, route: 'v-' + s.id.replace('.', '-') };
      const q = reqLeft(st, s)[0]; if (q) return { label: `${window.PracticeLevels && PracticeLevels.applies(STAGE) ? 'Required questions' : 'Core practice'} for section ${s.id}`, route: 'ex-' + s.id.replace('.', '-'), tab: 'req', idx: s.req.indexOf(q) };
    }
    const ts = testState(st);
    if (S.guest && window.CamExp && CamExp.get(UNIT()) && !(st.exp || {}).done) { const x = expStep(); return { label: x.what, route: x.route }; }   // open to a visitor, so it comes before the account
    if (ts.state === 'guest') return { label: freeUnit(UNO) ? 'Sign up free for the Unit Test' : 'Sign up and choose a plan for the Unit Test', route: 'signup' };
    if (ts.state === 'paywall') return { label: 'Unlock the Unit Test', route: 'pricing' };
    if (ts.state === 'locked') return { label: ts.miss[0].what, route: ts.miss[0].route };   // the lessons and Core questions are done: the unit experiment
    if (ts.state === 'ready') return { label: ts.retake ? `Retake the Unit Test (Paper ${ts.form})` : `Take Unit Test ${UNO}`, route: 'test' };
    if (ts.state === 'remediate') return { label: 'Do your review questions', route: 'remedial' };
    if (ts.state === 'pending') return { label: 'See your results (awaiting marking)', route: 'result' };
    if (stageComplete(st)) return { label: 'Get your certificate', route: 'cert' };
    return { label: `See your Unit ${UNO} results`, route: 'result' };
  }

  /* ---------- tiny PDF writer (one JPEG page) ---------- */
  function jpegPdf(jpegBytes, w, h, pageW, pageH) {
    const enc = new TextEncoder(); const parts = []; const offs = []; let len = 0;
    const push = b => { const u = typeof b === 'string' ? enc.encode(b) : b; parts.push(u); len += u.length; };
    push('%PDF-1.4\n');
    const obj = (n, body) => { offs[n] = len; push(`${n} 0 obj\n`); body(); push('\nendobj\n'); };
    obj(1, () => push('<< /Type /Catalog /Pages 2 0 R >>'));
    obj(2, () => push('<< /Type /Pages /Kids [3 0 R] /Count 1 >>'));
    obj(3, () => push(`<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${pageW} ${pageH}] /Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>`));
    obj(4, () => { push(`<< /Type /XObject /Subtype /Image /Width ${w} /Height ${h} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${jpegBytes.length} >>\nstream\n`); push(jpegBytes); push('\nendstream'); });
    const cs = `q ${pageW} 0 0 ${pageH} 0 0 cm /Im0 Do Q`;
    obj(5, () => push(`<< /Length ${cs.length} >>\nstream\n${cs}\nendstream`));
    const xref = len; let x = 'xref\n0 6\n0000000000 65535 f \n'; for (let i = 1; i <= 5; i++) x += String(offs[i]).padStart(10, '0') + ' 00000 n \n';
    push(x + `trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF`);
    const out = new Uint8Array(len); let p = 0; parts.forEach(u => { out.set(u, p); p += u.length; }); return out;
  }
  async function saveFile(filename, data) {
    try {
      const dl = window.claude && claude.use ? await Promise.race([claude.use('downloads'), new Promise(r => setTimeout(() => r(null), 3000))]) : null;
      if (dl) { await dl.save({ filename, data }); return 'saved'; }
    } catch (e) { if (e && e.code === 'declined') return 'declined'; }
    try { const blob = data instanceof Blob ? data : new Blob([data]); const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = filename; document.body.append(a); a.click(); a.remove(); return 'saved'; }
    catch (e) { return 'failed'; }
  }

  window.Core = {
    get UNIT() { return UNIT(); }, get UNO() { return UNO; }, get INDEX() { return INDEX; }, STAGE_UNITS, FREE_SECTIONS, PREVIEW, guestSec, setGuestSec, BILLING_OFF, get S() { return S; }, get C() { return C; }, get STAGE() { return STAGE; }, get TAP() { return STAGE === 21 || STAGE === 22 || !!(C && C.unit && C.unit.tap); },   // the tap room (tap-only Unit Tests, no worksheets): ESL Stages 1–2, and Maths / Science units rebuilt on the book (unit.tap)
    STAGES, switchStage, get moving() { return moving; }, settled, stageLocked, LOCKED, PRIMARY, levelName, get IS_PRIMARY() { return PRIMARY(STAGE); }, MATHS, stageNo, subjectOf, stageLabel, stageName, unitCount, get IS_MATHS() { return MATHS(STAGE); }, ESL, get IS_ESL() { return ESL(STAGE); },
    unitId, unitReady, switchUnit, loadIndex, peekUnit, cached, loadFinal, get FINAL() { return FINAL; },
    stopRec, openDrill, banked, xpNow, levelInfo, unitSeconds, totalSeconds, estMinutes, seqLock, unitOpen, learnerStage, enrolled, enrol, buy, refreshEnrolments: afterPurchase, freeMode, mayTry, freeUnit, guestUnit, freeStart, begun, expiredCourses, hasTutor, orgStudent, MOVE_ON, levelOf, subjectKeys, myCourses, courseProgress, levelProgress, unitStars, canBuy, ensureOwnStage, startClock, refreshFinal, finalPassed, submitFinal, dropCache, withOv, activity,
    boot, selectLearner, leaveLearner, refreshAccount, cur, persist, flush, signOut, canOpen,
    sec, secs, vstate, stopDone, stopsLeft, videoDone, isRead, reqLeft, reqDone, secDone, secLock, unitLock, bookLock, practiceOpen, firstMissingIn, missingForTest,
    attempts, lastAttempt, passed, isPass, nextForm, remKey, remLeft, testState, submitTest, refreshAttempts, refreshResults,
    unitStatus, rankScore, xp, streak, stageComplete, startGuest, adoptGuest,
    may, refreshChoices, week, today, certificate, competitionRank, nextActivity, jpegPdf, saveFile
  };
})();
