/* Camday — data layer. One interface, two implementations:
   - DemoBackend: everything in this browser (localStorage). For previews and design reviews; no server needed.
   - LiveBackend: Supabase Auth + PostgREST (row-level security) + Vercel functions (/api/*) for marking,
     payments, data export and deletion. No SDK: plain fetch, so the page has no build step.
   window.Backend is chosen from window.ATOMIC_CONFIG.mode. */
(function () {
  const CFG = window.ATOMIC_CONFIG || { mode: 'demo' };
  const LEGAL = CFG.legalVersion || '2026-11-draft';
  const uuid = () => (crypto.randomUUID ? crypto.randomUUID() : 'xxxxxxxx-xxxx-4xxx-8xxx-xxxxxxxxxxxx'.replace(/x/g, () => (Math.random() * 16 | 0).toString(16)));
  const sha = async s => { const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('atomic-demo:' + s)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join(''); };
  const err = (code, extra) => Object.assign(new Error(code), { code }, extra || {});
  // school students type the login on their slip (an.nguyen@school); their account e-mail is an.nguyen@school.students.camday.academy
  const STUDENTS = 'students.camday.academy';
  // a further child of a family types a login name (annm18); the account e-mail is annm18@home.camday.academy, the letters go to the parent (api/signup.js, FAMILY-LOGIN-01)
  const HOME = '@home.camday.academy', short = e => String(e || '').replace(HOME, '');
  const loginEmail = e => { e = String(e || '').trim().toLowerCase(); return /^[a-z0-9._-]+@[a-z0-9]{3,20}$/.test(e) ? `${e}.${STUDENTS}` : /^[a-z0-9.]{3,24}$/.test(e) ? e + HOME : e; };
  // a payment on its way: kept across the trip to the payment page of Dodo or payOS so the app can greet the learner when the courses open.
  // payOS (with an order number): three days, so an order paid later is still found
  const cardPending = v => { try { if (v === undefined) { const x = JSON.parse(localStorage.getItem('camday.cardPending') || 'null'); return x && Date.now() - x.at < (x.order ? 72 : 1) * 36e5 ? x : null; }
    if (v) localStorage.setItem('camday.cardPending', JSON.stringify(v)); else localStorage.removeItem('camday.cardPending'); } catch (e) { return null; } };
  const demoDevice = () => { try { let d = sessionStorage.getItem('camday.device'); if (!d) { d = uuid(); sessionStorage.setItem('camday.device', d); } return d; } catch (e) { return 'one'; } };
  const unitPack = {};
  async function loadPublic(unit) { if (!unitPack[unit]) unitPack[unit] = await (await fetch(`content/${unit}.json`)).json(); return unitPack[unit]; }

  /* ===================== DEMO ===================== */
  function DemoBackend() {
    const KEY = 'atomic.v2';
    let D; try { D = JSON.parse(localStorage.getItem(KEY)) || null; } catch (e) { D = null; }
    D = D || { accounts: {}, session: null, progress: {}, attempts: {}, results: {}, certs: {}, events: [] };
    const save = () => { try { localStorage.setItem(KEY, JSON.stringify(D)); } catch (e) { } };
    const acct = () => (D.session ? D.accounts[D.session] : null);
    const need = () => { const a = acct(); if (!a) throw err('sign_in'); return a; };
    const ownerOf = lid => Object.values(D.accounts).find(a => a.learners.some(l => l.id === lid));
    const mine = lid => { const a = need(); const l = a.learners.find(x => x.id === lid); if (!l) throw err('not_your_learner'); return l; };
    // the course of this paper is bought, the unit is free to try, or a tester or an admin is looking at it (hasStage, mayTry, isTester and isStaff of api/submit-test.js)
    // a paper that is open goes on when the plan ends in the middle of it, as in submit-test.js (PLAN-END-02)
    const testMinutes = unit => (/^ch-/.test(unit) ? ({ 'ch-primary': 45, 'ch-olympiad': 90 }[unit] || 60) : /-final$/.test(unit) ? 60 : /-cp$/.test(unit) ? 45 : TestRules.UNIT_MINUTES), sittingOn = (k, sent) => { const t = (D.starts || {})[k]; return !!t && Date.now() - Date.parse(t) < (sent ? TestRules.LATE_S : testMinutes(k.split('|')[1]) * 60 + TestRules.GRACE_S) * 1000; };   // sent: handed in, also late (START-OLD-01)
    const courseOpen = (l, unit) => { const stage = Number((unit.match(/^stage(\d+)/) || [0, 0])[1]); if (stage && !(TestRules.isFreeUnit(unit) && TestRules.mayTry(l, stage)) && !(((D.enrol || {})[l.id]) || []).some(e => e.stage === stage && TestRules.running(e)) && !((D.admin || {}).testers || {})[l.id] && need().profile.role !== 'admin') throw err('not_enrolled'); };
    async function unitGate(learnerId, unit, form, list, open) {   // may this Unit Test be started or handed in now (the rules of api/submit-test.js); open: handed in, and the start has asked for the lessons (RELEASE-MID-01)
      const content = await loadPublic(unit);
      const state = ((D.progress[learnerId] || {})[unit]) || {};
      const tester = !!(((D.admin || {}).testers || {})[learnerId]), missing = TestRules.missingForTest(content, state, unit, list.length); if (missing.length && !tester && !open) throw err('locked', { missing });
      const last = list[list.length - 1];
      if (list.some(x => x.status === 'final' && x.passed)) throw err('already_passed');
      if (last && last.status === 'pending') throw err('awaiting_marking');
      if (last && !last.passed) { const left = (last.remed || []).filter(id => !(((state.rem || {})[`rem${last.n}:${id}`]) || {}).done); if (left.length && !tester) throw err('review_first', { left }); }
      if (form !== TestRules.nextForm(list.length)) throw err('wrong_paper');
      return { content, state };
    }
    const note = (a, learner, kind, title, body) => a.notifications.unshift({ id: uuid(), kind, title, body: body || '', learner_id: learner, created_at: new Date().toISOString(), read_at: null });
    const subActive = a => !!(a.subscription && ['trialing', 'active', 'past_due'].includes(a.subscription.status) && (!a.subscription.current_period_end || Date.parse(a.subscription.current_period_end) > Date.now()));
    const keyedDemo = (unit, k) => { const ov = {}; Object.entries(((D.admin || {}).overrides) || {}).forEach(([id, o]) => { if (o.unit === unit) ov[id] = { hidden: o.hidden, patch: o.key_patch }; }); return Object.keys(ov).length ? GradeCore.applyOverrides(k, ov, { voidHidden: true }) : k; };
    function recordFinal(lid, unit, at) {
      const a = ownerOf(lid); const l = a.learners.find(x => x.id === lid);
      if (at.status === 'final' && at.passed) {
        D.results[lid] = D.results[lid] || {};
        if (!D.results[lid][unit]) D.results[lid][unit] = { pct: at.pct, at: new Date().toISOString(), stage: Number((unit.match(/^stage(\d+)/) || [0, 7])[1]) };
        const first = !D.results[lid][unit + ':notified']; D.results[lid][unit + ':notified'] = true;
        const un = Number(unit.slice(-2)), ut = (((window.Core && Core.INDEX) || { units: [] }).units.find(u => u.n === un) || {}).t || ''; const uname = `Unit ${un}${ut ? ': ' + ut : ''}`;
        note(a, lid, 'test_passed', `You passed ${uname}!`, `Score ${at.pct.toFixed(1)}%`);
        if (first && l.parent_email) (D.outbox = D.outbox || []).push({ to_email: l.parent_email, kind: 'unit_complete', subject: `${l.nickname} has finished ${uname} on Camday`, created_at: new Date().toISOString(), status: 'queued' });
      } else if (at.status === 'final') note(a, lid, 'test_marked', 'Your Unit Test has been marked', `Score ${at.pct.toFixed(1)}%`);
    }
    const roadmapAll = () => { if (!D.roadmap) { D.roadmap = [['One stage per learner, with subject plans', 'Choose your stage when you sign up, then one subject or the whole stage. The next stage opens when 70% of your practice and Unit Tests are done.', 'released', 'November 2026', 'Account'],
          ['Primary Mathematics: deeper lessons', 'Every Stage 3–6 lesson now explains why each method works, with a worked example, a method box and reasoning questions.', 'released', 'November 2026', 'Mathematics'],
          ['Online payment', 'Pay for a subject or a whole stage by bank transfer with a QR code.', 'released', 'December 2026', 'Account'],
          ['Weekly report for parents', 'A short email each week: time spent, lessons finished and Unit Test results.', 'released', 'December 2026', 'Parents']].map(([title, body, status, target, tag], i) => ({ id: i + 1, title, body, status, target, tag, sort: (i + 1) * 10, published: true })); }
      return D.roadmap.slice().sort((a, b) => a.sort - b.sort); };

    // ---- schools (same rules as supabase/functions/org/org.js and the org_* RPCs)
    const PWA = 'abcdefghjkmnpqrstuvwxyz23456789', newPw = () => Array.from({ length: 8 }, () => PWA[Math.random() * PWA.length | 0]).join('');
    const uname = n => { const w = String(n || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[đĐ]/g, 'd').toLowerCase().replace(/[^a-z0-9 ]/g, ' ').trim().split(/\s+/).filter(Boolean); return !w.length ? '' : (w.length > 1 ? `${w[w.length - 1]}.${w[0]}` : w[0]).slice(0, 36); };
    const O = () => { D.org = D.org || { orgs: [], members: {}, classes: [], reqs: [] }; return D.org; };
    const orgActive = o => o.status === 'active' && Date.parse(o.expires_at) > Date.now();
    const myMem = () => { const a = need(); const m = O().members[a.id]; if (!m) throw err('not_in_org'); return { a, m, o: O().orgs.find(x => x.id === m.org_id) }; };
    const orgLearners = oid => Object.values(D.accounts).flatMap(a => a.learners.filter(l => l.org_id === oid));
    const acctById = id => Object.values(D.accounts).find(a => a.id === id);
    const orgEnrol = l => { const o = O().orgs.find(x => x.id === l.org_id), c = O().classes.find(x => x.id === l.class_id); if (!o || !c) return;
      D.enrol = D.enrol || {}; const codes = o.subjects.map(s => c.stage + (s === 'maths' ? 10 : s === 'eng' ? 20 : 0));
      D.enrol[l.id] = ((D.enrol[l.id] || []).filter(e => e.method !== 'org')).concat(codes.map(k => ({ learner_id: l.id, stage: k, method: 'org', amount: 'org:' + o.id, status: orgActive(o) ? 'active' : 'expired', term: o.term, expires_at: o.expires_at, created_at: new Date().toISOString() })));
      l.stage = c.stage; };
    const newAccount = async (email, name, role, country) => { if (D.accounts[email]) throw err('email_taken'); const id = uuid(), pw = newPw(), now = new Date().toISOString();
      D.accounts[email] = { id, email, pw: await sha(pw), profile: { id, role, display_name: name, country: country || 'VN', weekly_report: false, marketing_opt_in: false, product_analytics: false, created_at: now }, consents: [], learners: [], subscription: null, notifications: [], reports: [] };
      return { acc: D.accounts[email], pw }; };
    // homework (same rules as supabase/migrations/20261215000900_org_homework.sql)
    const ukey = (course, unit) => `stage${course}-unit${String(unit).padStart(2, '0')}`;
    const canTeach = cid => { const { a, m, o } = myMem(); const c = O().classes.find(x => x.id === Number(cid) && x.org_id === o.id); if (!c || (m.role === 'teacher' && c.teacher_id !== a.id)) throw err('forbidden'); return c; };
    const started = (lid, u) => Object.values(((D.progress[lid] || {})[u] || {}).items || {}).some(x => x && x.done);
    const today0 = () => new Date().toISOString().slice(0, 10), addD = n => new Date(Date.now() + n * 864e5).toISOString().slice(0, 10);
    const HW = () => (O().homework = O().homework || []);
    const ORG = {
      async setHomework(cid, course, unit, due, note) { const c = canTeach(cid); course = Number(course); unit = Number(unit);
        if (course % 10 !== c.stage || ![c.stage, c.stage + 10, c.stage + 20].includes(course)) throw err('bad_course');
        if (!due || due < today0() || due > addD(120)) throw err('bad_due');
        const id = HW().reduce((n, x) => Math.max(n, x.id), 0) + 1; HW().push({ id, class_id: c.id, course, unit, due, note: String(note || '').trim().slice(0, 200) || null }); save(); return id; },
      // a class test: homework with a title and up to 30 practice questions of the unit
      async setTest(cid, course, unit, due, title, qids) { title = String(title || '').trim(); qids = [...new Set(qids || [])];
        if (!title) throw err('bad_title'); if (!qids.length) throw err('no_questions'); if (qids.length > 30) throw err('too_many_questions');
        const id = await this.setHomework(cid, course, unit, due, null), h = HW().find(x => x.id === id); h.title = title.slice(0, 80); h.qids = qids; save(); return id; },
      async deleteHomework(id) { const h = HW().find(x => x.id === Number(id)); if (!h) throw err('forbidden'); canTeach(h.class_id); O().homework = HW().filter(x => x !== h); save(); },
      async work(cid) { const c = canTeach(cid), kids = orgLearners(c.org_id).filter(l => l.class_id === c.id);
        const homework = HW().filter(h => h.class_id === c.id && h.due >= addD(-14)).sort((x, y) => x.due.localeCompare(y.due) || x.id - y.id).map(h => ({ ...h,
          students: kids.map(l => { const it = ((D.progress[l.id] || {})[ukey(h.course, h.unit)] || {}).items || {}, q = (h.qids || []).map(x => it[x]).filter(x => x && x.done);
            return { learner_id: l.id, name: l.certificate_name, passed: !!(D.results[l.id] || {})[ukey(h.course, h.unit)], started: started(l.id, ukey(h.course, h.unit)), qdone: h.qids ? q.length : null, qright: h.qids ? q.filter(x => x.ok && (x.tries || 1) <= 1).length : null }; }) }));
        const by = {}; kids.forEach(l => Object.entries(D.progress[l.id] || {}).forEach(([u, st]) => { const m = u.match(/^stage(\d+)-unit\d{2}$/); if (!m || Number(m[1]) % 10 !== c.stage) return;
          const it = Object.values((st && st.items) || {}).filter(x => x && x.done), b = by[u] = by[u] || { unit: u, started: 0, done: 0, first: 0 }; b.started++; b.done += it.length; b.first += it.filter(x => x.ok && (x.tries || 1) <= 1).length; }));
        const units = Object.values(by).map(b => ({ unit: b.unit, started: b.started, first: b.done >= 5 ? Math.round(100 * b.first / b.done) : null, test: null, tested: 0 })).sort((x, y) => (x.first == null) - (y.first == null) || x.first - y.first);
        return { homework, units }; },
      async me() { const a = acct(); const m = a && O().members[a.id]; if (!m) return null; const o = O().orgs.find(x => x.id === m.org_id);
        const cls = O().classes.filter(c => c.org_id === o.id && (m.role === 'manager' || c.teacher_id === a.id)).sort((x, y) => x.stage - y.stage || x.name.localeCompare(y.name));
        return { org: { id: o.id, name: o.name, kind: o.kind, seats: o.seats, term: o.term, subjects: o.subjects.slice(), expires_at: o.expires_at, status: orgActive(o) ? 'active' : 'expired', slug: o.slug, used: orgLearners(o.id).length }, role: m.role,
          classes: cls.map(c => ({ id: c.id, name: c.name, stage: c.stage, teacher_id: c.teacher_id, teacher: (acctById(c.teacher_id) || {}).email || null, count: orgLearners(o.id).filter(l => l.class_id === c.id).length })),
          teachers: m.role === 'manager' ? Object.entries(O().members).filter(([, x]) => x.org_id === o.id).map(([uid, x]) => ({ user_id: uid, email: (acctById(uid) || {}).email, role: x.role })) : [] }; },
      async cls(id) { const { a, m, o } = myMem(); const c = O().classes.find(x => x.id === Number(id) && x.org_id === o.id); if (!c || (m.role === 'teacher' && c.teacher_id !== a.id)) throw err('forbidden');
        return { class: { id: c.id, name: c.name, stage: c.stage, teacher_id: c.teacher_id }, students: orgLearners(o.id).filter(l => l.class_id === c.id).sort((x, y) => x.certificate_name.localeCompare(y.certificate_name)).map(l => {
          const pr = Object.entries(D.progress[l.id] || {}).filter(([u]) => u !== 'placement').map(([u, st]) => { const it = Object.values((st && st.items) || {}); return { unit: u, items: it.length, done: it.filter(x => x && x.done).length }; });
          return { learner_id: l.id, name: l.certificate_name, login: l.login, last_active_at: null, tests_passed: Object.keys(D.results[l.id] || {}).filter(k => !k.includes(':')).length, units: pr }; }) }; },
      async saveClass(c) { const { m, o } = myMem(); if (m.role !== 'manager') throw err('forbidden'); const st = Number(c.stage), nm = String(c.name || '').trim(); if (!(st >= 1 && st <= 9) || !nm || nm.length > 60) throw err('bad_class');
        if (c.teacherId && !(O().members[c.teacherId] && O().members[c.teacherId].org_id === o.id)) throw err('bad_teacher');
        if (!c.id) { const id = (O().classes.reduce((n, x) => Math.max(n, x.id), 0)) + 1; O().classes.push({ id, org_id: o.id, name: nm, stage: st, teacher_id: c.teacherId || null }); save(); return id; }
        const x = O().classes.find(k => k.id === Number(c.id) && k.org_id === o.id); if (!x) throw err('forbidden'); Object.assign(x, { name: nm, stage: st, teacher_id: c.teacherId || null }); orgLearners(o.id).filter(l => l.class_id === x.id).forEach(orgEnrol); save(); return x.id; },
      async move(lid, cid) { const { m, o } = myMem(); const l = orgLearners(o.id).find(x => x.id === lid); if (m.role !== 'manager' || !l || !O().classes.some(c => c.id === Number(cid) && c.org_id === o.id)) throw err('forbidden'); l.class_id = Number(cid); orgEnrol(l); save(); },
      async addStudents(cid, names, consent, ai) { const { a, m, o } = myMem(); if (m.role !== 'manager') throw err('manager_only'); if (!orgActive(o)) throw err('licence_ended'); if (consent !== true) throw err('consent_first');
        const c = O().classes.find(x => x.id === Number(cid) && x.org_id === o.id); if (!c) throw err('bad_class');
        names = (names || []).map(x => String(x || '').trim().replace(/\s+/g, ' ')).filter(x => x.length >= 2); if (!names.length || names.length > 100 || names.some(x => x.length > 80 || !uname(x))) throw err('bad_names');
        const ex = orgLearners(o.id); if (ex.length + names.length > o.seats) throw err('seats_full', { free: Math.max(0, o.seats - ex.length) });
        const taken = new Set(ex.map(l => l.login)), out = [];
        for (const name of names) { const base = uname(name); let lg = base, n = 2; while (taken.has(lg)) lg = base + n++; taken.add(lg);
          const { acc, pw } = await newAccount(`${lg}@${o.slug}.${STUDENTS}`, name, 'student', 'VN');
          const l = { id: uuid(), user_id: acc.id, parent_id: null, nickname: name.split(' ').pop().slice(0, 24).padEnd(2, '.'), certificate_name: name, birth_year: null, grade: null, country: 'VN', consent_status: 'not_required', stage: c.stage, leaderboard_opt_in: false, created_at: new Date().toISOString(), org_id: o.id, class_id: c.id, login: lg };
          acc.learners.push(l); ['terms', 'privacy', 'parental_consent', 'ai_text', 'ai_photo', 'voice'].forEach((k, i) => choose(acc, l, k, i < 3 || ai === true, 'school', `${o.name} <${a.email}>`, 'school')); (D.active = D.active || {})[l.id] = new Date().toISOString(); orgEnrol(l); out.push({ name, login: `${lg}@${o.slug}`, password: pw }); }
        save(); return { students: out }; },
      async addTeacher(email) { const { m, o } = myMem(); if (m.role !== 'manager') throw err('manager_only'); email = String(email || '').trim().toLowerCase(); if (!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(email) || email.endsWith(STUDENTS)) throw err('bad_email');
        const { acc, pw } = await newAccount(email, email.split('@')[0], 'parent', 'VN'); O().members[acc.id] = { org_id: o.id, role: 'teacher' }; save(); return { email, password: pw }; },
      async resetPassword(lid) { const { a, m, o } = myMem(); const l = orgLearners(o.id).find(x => x.id === lid); if (!l) throw err('forbidden');
        if (m.role !== 'manager') { const c = O().classes.find(x => x.id === l.class_id); if (!c || c.teacher_id !== a.id) throw err('forbidden'); }
        const pw = newPw(); acctById(l.user_id).pw = await sha(pw); save(); return { login: `${l.login}@${o.slug}`, password: pw }; },
      async remove(lid) { const { m, o } = myMem(); if (m.role !== 'manager') throw err('manager_only'); const l = orgLearners(o.id).find(x => x.id === lid); if (!l) throw err('forbidden');
        const acc = acctById(l.user_id); delete D.accounts[acc.email]; delete (D.enrol || {})[l.id]; delete D.progress[l.id]; delete D.results[l.id]; save(); return { removed: true }; },
      async request(f) { const em = String(f.email || '').trim().toLowerCase();
        if (String(f.org || '').trim().length < 2 || String(f.name || '').trim().length < 2 || !/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(em) || !['school', 'centre', 'teacher'].includes(f.kind)) throw err('bad_request');
        O().reqs.unshift({ id: O().reqs.length + 1, org_name: String(f.org).trim(), kind: f.kind, person: String(f.name).trim(), email: em, phone: f.phone || null, seats: Number(f.seats) || null, message: f.message || null, status: 'open', created_at: new Date().toISOString() }); save(); }
    };
    const ORG_ADMIN = guard => ({
      async orgs() { guard(); return O().orgs.map(o => ({ ...o, subjects: o.subjects.slice(), used: orgLearners(o.id).length, managers: Object.entries(O().members).filter(([, x]) => x.org_id === o.id && x.role === 'manager').map(([uid]) => (acctById(uid) || {}).email) })); },
      async orgCreate(b) { guard(); const slug = String(b.slug || '').trim().toLowerCase(), email = String(b.manager_email || '').trim().toLowerCase(), seats = Number(b.seats);
        const subjects = [...new Set(b.subjects || [])].filter(s => ['sci', 'maths', 'eng'].includes(s));
        if (String(b.name || '').trim().length < 2 || !/^[a-z0-9]{3,20}$/.test(slug) || !/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(email) || !Number.isInteger(seats) || seats < 50 || seats > 5000 || !['6m', '12m'].includes(b.term) || !subjects.length || !['school', 'centre', 'teacher'].includes(b.kind)) throw err('bad_request');
        if (O().orgs.some(o => o.slug === slug)) throw err('slug_taken');
        const end = new Date(); end.setMonth(end.getMonth() + (b.term === '12m' ? 12 : 6));
        const { acc, pw } = await newAccount(email, String(b.name).trim(), 'parent', 'VN'); const id = (O().orgs.reduce((n, x) => Math.max(n, x.id), 0)) + 1;
        O().orgs.push({ id, name: String(b.name).trim(), kind: b.kind, seats, term: b.term, subjects, expires_at: end.toISOString(), status: 'active', slug, note: b.note || null, contact_email: email, created_at: new Date().toISOString() });
        O().members[acc.id] = { org_id: id, role: 'manager' }; save(); return { org_id: id, manager: { email, password: pw } }; },
      async orgSave(x) { guard(); const o = O().orgs.find(k => k.id === Number(x.id)); if (!o) throw err('not_found'); if (Number(x.seats) < orgLearners(o.id).length) throw err('seats_below_used');
        Object.assign(o, { name: x.name, kind: x.kind, seats: Number(x.seats), term: x.term, subjects: x.subjects, expires_at: x.expires_at, status: x.status, note: x.note || null }); orgLearners(o.id).forEach(orgEnrol); save(); return o.id; },
      async orgRequests() { guard(); return O().reqs.slice(); },
      async orgRequestDone(id) { guard(); const r = O().reqs.find(x => x.id === id); if (r) r.status = 'done'; save(); }
    });
    // the family's permissions in the preview
    const OPTIONAL = ['ai_text', 'ai_photo', 'voice', 'weekly_report', 'leaderboard'], yearsOf = by => new Date().getFullYear() - by;
    const demoMay = (a, lid, kind) => { const r = a.consents.slice().reverse().find(c => c.learner_id === lid && c.kind === kind); return !!(r && r.given); };
    const needsParent = (a, l) => !l.org_id && l.consent_status === 'not_required' && (!l.birth_year || yearsOf(l.birth_year) <= 16) && !demoMay(a, l.id, 'age16');
    function choose(a, l, kind, given, actor, who, method) { a.consents.push({ kind, learner_id: l.id, given: !!given, actor, who, method, version: LEGAL, at: new Date().toISOString() });
      if (kind === 'weekly_report') { l.report_weekly = !!given; l.parent_email = given ? l.parent_email || (/<(.*)>/.exec((a.consents.find(c => c.learner_id === l.id && c.kind === 'parental_consent') || {}).who) || [])[1] || null : null; }
      if (kind === 'leaderboard') { l.leaderboard_opt_in = !!given && actor === 'learner'; if (!given) D.friends = (D.friends || []).filter(p => !p.includes(l.id)); }
      if (kind === 'child_board') l.leaderboard_opt_in = !!given; }
    const familyOf = e => Object.values(D.accounts).filter(a => a.email === e || a.contact === e);
    return { cardPending, accessToken: async () => null,
      mode: 'demo', label: 'Preview – data stays in this browser',
      org: ORG,
      async me() { const a = acct(); return a ? { user: { id: a.id, email: a.email, login: short(a.email), mailbox: a.contact || a.email, name: a.name || '' }, profile: a.profile } : null; },
      async audioUrl(f) { return `media/esl/cup/${f}.mp3`; },   // licensed audio: local copy in preview mode (git-ignored)
      // the family rules of api/signup.js and 20261224000200_family.sql, kept in this browser; the code is always 123456 (no letters are sent here)
      async signupCode(email) { if (!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(String(email || '').trim())) throw err('bad_email'); return { sent: true, echo: '123456' }; },
      async signupCheck(email, code, use) { if (String(code) !== '123456') throw err('bad_code'); const e = loginEmail(email), F = familyOf(e);
        return use === 'reset' ? { ticket: 'demo', taken: F.length > 0, ...(F.length > 1 ? { logins: F.map(a => ({ login: short(a.email), name: a.learners[0].nickname })) } : {}) } : { ticket: use === 'child' ? 'demo-child' : 'demo', taken: !!D.accounts[e], kids: F.map(a => a.learners[0].nickname) }; },
      async choices(lid) { const l = mine(lid); return need().consents.filter(c => c.learner_id === l.id).slice().reverse(); },
      async setChoice(lid, kind, given, email) { const a = need(), l = mine(lid), self = l.consent_status === 'not_required' && !needsParent(a, l);
        if (given && (kind === 'child_board' ? !demoMay(a, lid, 'leaderboard') : !self)) throw err('parent_first');
        if (given && kind === 'weekly_report') { if (!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(email || '')) throw err('bad_parent_email'); l.parent_email = email.toLowerCase(); }
        choose(a, l, kind, given, self || kind === 'child_board' ? 'learner' : 'account', a.email, 'settings'); save(); },
      async askChoice(lid, kind, code) { const a = need(), l = mine(lid), g = a.consents.slice().reverse().find(c => c.learner_id === lid && c.kind === 'parental_consent'); if (!g) throw err('confirm_first');
        if (!code) return { sent: true, to: ((/<(.*)>/.exec(g.who) || [])[1] || '').replace(/^(.).*(@.*)$/, '$1***$2'), echo: '123456' };
        if (String(code) !== '123456') throw err('bad_code'); choose(a, l, kind, true, 'parent', g.who, 'code'); save(); return { on: kind }; },
      async familyConfirm(f) { const a = need(), l = mine(f.learner); if (f.ticket !== 'demo') throw err('code_first'); if (!f.agree || !f.agree.terms || !f.agree.data || !f.agree.parent) throw err('agree_first');
        ['terms', 'privacy', 'parental_consent'].forEach(k => choose(a, l, k, true, 'parent', `${f.name} <${f.email}>`, 'code')); OPTIONAL.forEach(k => choose(a, l, k, f.agree[k] === true, 'parent', `${f.name} <${f.email}>`, 'code'));
        l.consent_status = yearsOf(l.birth_year) < 7 ? 'approved' : 'pending'; save(); return { status: l.consent_status }; },
      async childSays(lid, yes) { const a = need(), l = mine(lid); if (l.consent_status !== 'pending') throw err('bad_request'); choose(a, l, 'child_yes', yes, 'learner', l.nickname, 'screen'); if (yes) l.consent_status = 'approved'; save(); return yes; },
      async turned16(lid, on) { const a = need(), l = mine(lid); if (yearsOf(l.birth_year) < 16) throw err('bad_request'); l.consent_status = 'not_required';
        ['age16', 'terms', 'privacy'].concat(OPTIONAL).forEach((k, i) => choose(a, l, k, i < 3 || on.includes(k), 'learner', `${l.nickname} <${a.email}>`, 'screen')); save(); },
      async orders(lid) { mine(lid); return ((D.orders || {})[lid] || []).slice().reverse(); },
      async signUp(form) { // same checks as api/signup.js
        let email = String(form.email || '').trim().toLowerCase(), contact = null, login = null; const name = String(form.name || '').trim().replace(/\s+/g, ' ');
        const EM = /^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/, y = new Date().getFullYear(), by = Number(form.birthYear);
        if (!EM.test(email)) throw err('bad_email');
        if (String(form.password || '').length < 8) throw err('weak_password');
        if (name.length < 2) throw err('bad_name');
        if (form.who ? !SignupCore.fits(by) : !(by >= 2005 && by <= y - 4)) throw err('bad_birth_year');
        const pe = String(form.parentEmail || '').trim().toLowerCase(); if (pe && !EM.test(pe)) throw err('bad_parent_email'); if (pe && pe === email) throw err('parent_email_same');
        const alone = form.who === 'child', parent = form.who === 'parent' || alone, learner = parent ? String(form.child || '').trim().replace(/\s+/g, ' ') : name, asked = alone && yearsOf(by) >= 7, G = form.agree || {}, who = `${name} <${email}>`;
        if (form.who) { const u16 = SignupCore.under16(by, form.turned16), [low, high] = SignupCore.stages(by);
          if (!parent && u16) throw err('parent_first'); if (parent && !u16) throw err('self_first'); if (!(form.stage >= Math.max(1, low - 1) && form.stage <= high)) throw err('bad_stage'); if (learner.length < 2) throw err('bad_nickname');
          if (alone ? asked && !G.child : !G.terms || !G.data || (parent && !G.parent)) throw err('agree_first'); if (form.ticket !== (alone ? 'demo-child' : 'demo')) throw err('code_first'); }
        if (D.accounts[email]) { if (!parent || !form.more) throw err('email_taken'); contact = email; for (let n = 1; D.accounts[email]; n++) { login = SignupCore.login(learner, by) + (n > 1 ? '.' + n : ''); email = login + HOME; } }
        const id = uuid(), now = new Date().toISOString();
        D.accounts[email] = { id, email, ...(contact ? { contact } : {}), pw: await sha(form.password), profile: { id, role: 'student', display_name: name, country: form.country || 'XX', weekly_report: false, marketing_opt_in: false, product_analytics: false, created_at: now },
          consents: [{ kind: 'terms', version: LEGAL, given: true, at: now }, { kind: 'privacy', version: LEGAL, given: true, at: now }],
          learners: [{ id: uuid(), user_id: id, parent_id: null, nickname: (form.who ? SignupCore.given(learner) : name.split(' ')[0]).slice(0, 24), certificate_name: learner, birth_year: by, grade: form.grade || null, country: form.country || 'XX',
            school_id: form.schoolId || null, school_other: form.schoolId ? null : (form.schoolOther || null), parent_email: pe || null, consent_status: !parent ? 'not_required' : alone || yearsOf(by) < 7 ? 'approved' : 'pending', stage: [1, 2, 3, 4, 5, 6, 7, 8, 9].includes(Number(form.stage)) ? Number(form.stage) : 7, leaderboard_opt_in: false, created_at: now }],
          subscription: null, notifications: [], reports: [] };
        { const a = D.accounts[email], l = a.learners[0], by1 = parent ? 'parent' : 'learner';
          if (form.who) { a.consents = []; ['terms', 'privacy', parent ? 'parental_consent' : 'age16'].forEach(k => choose(a, l, k, true, by1, who, 'code')); if (asked) choose(a, l, 'child_yes', true, 'learner', l.nickname, 'screen'); if (!alone) OPTIONAL.forEach(k => choose(a, l, k, G[k] === true && (k !== 'weekly_report' || parent || !!pe), by1, who, 'code')); }
          else { choose(a, l, 'age16', true, 'learner', who, 'code'); OPTIONAL.filter(k => k !== 'weekly_report').forEach(k => choose(a, l, k, true, 'parent', who, 'code')); } }   // no `who`: an account of the automated tests, for a family that allowed everything
        if (form.tester) { D.admin = D.admin || { overrides: {}, units: {}, ann: [], audit: [], settings: { mock_payments: 'on' } }; (D.admin.testers = D.admin.testers || {})[D.accounts[email].learners[0].id] = true; }   // preview only (automated tests)
        D.session = email; save(); await this.claimDevice(); return { ...(await this.me()), login };
      },
      async schools(country) { return (window.ATOMIC_SCHOOLS || []).filter(s => s.country === country); },
      async signIn({ email, password }) { email = loginEmail(email); const a = D.accounts[email]; if (!a || a.pw !== await sha(password)) throw err('bad_credentials'); if (a.profile.disabled) throw err('account_disabled'); D.session = email; save(); await this.claimDevice(); return this.me(); },
      async signOut() { D.session = null; save(); },
      // one device at a time (preview): each tab is a "device"; the store keeps the newest one per account (read fresh: another tab may have saved)
      async claimDevice() { const a = acct(); if (!a || a.profile.role !== 'student') return; D.dev = D.dev || {}; D.dev[a.email] = demoDevice(); save(); },
      async deviceOk() { const a = acct(); let d = null; try { d = (JSON.parse(localStorage.getItem(KEY)) || {}).dev; } catch (e) { } return !a || !d || !d[a.email] || d[a.email] === demoDevice(); },
      async resetCode(email) { return this.signupCode(loginEmail(email)); },
      async resetSave({ email, ticket, password, login }) { const F = familyOf(loginEmail(email)), a = F.find(x => short(x.email) === (login || loginEmail(email))) || (!login && F.length === 1 ? F[0] : null); if (String(password || '').length < 8) throw err('weak_password'); if (ticket !== 'demo') throw err('code_first'); if (!a) throw err('no_account'); a.pw = await sha(password); save(); return { changed: true }; },
      async verifyPassword(password) { const a = need(); return a.pw === await sha(password); },
      async updateProfile(patch) { const a = need(); const allowed = ['display_name', 'country', 'weekly_report', 'marketing_opt_in', 'product_analytics'];
        for (const k of allowed) if (k in patch) a.profile[k] = patch[k];
        save(); return a.profile; },
      async learners() { return need().learners.slice(); },
      async updateLearner(id, patch) { const l = mine(id); for (const k of ['nickname', 'certificate_name', 'school_id', 'school_other', 'grade', 'avatar', 'cover']) if (k in patch) l[k] = patch[k];   // the rest is a choice of the family: setChoice
        save(); return l; },
      async removeLearner(id) { const a = need(); mine(id); a.learners = a.learners.filter(l => l.id !== id); delete D.progress[id]; delete D.attempts[id]; delete D.results[id]; delete D.certs[id]; D.events = D.events.filter(e => e.learner_id !== id); save(); },
      async loadProgress(lid, unit) { mine(lid); return JSON.parse(JSON.stringify((D.progress[lid] || {})[unit] || null)); },
      async allDays(lid) { mine(lid); return [].concat(...Object.values(D.progress[lid] || {}).map(p => (p && p.days) || [])); },
      async allStates(lid) { mine(lid); return JSON.parse(JSON.stringify(D.progress[lid] || {})); },
      async isTester(lid) { return !!((((D.admin || {}).testers) || {})[lid]); },
      async pushSave(lid, endpoint, p256dh, auth) { mine(lid); D.push = (D.push || []).filter(x => x.endpoint !== endpoint).concat([{ lid, endpoint, p256dh, auth }]); save(); return true; },
      async pushRemove(endpoint) { D.push = (D.push || []).filter(x => x.endpoint !== endpoint); save(); return true; },
      async myHomework(lid) { const l = mine(lid); if (!l.class_id) return []; return ((D.org || {}).homework || []).filter(h => h.class_id === l.class_id && h.due >= new Date(Date.now() - 7 * 864e5).toISOString().slice(0, 10))
        .map(h => ({ ...h, passed: !!(D.results[lid] || {})[`stage${h.course}-unit${String(h.unit).padStart(2, '0')}`] })); },
      // friend streaks (preview: every learner in this browser; the live rules are in supabase/migrations/20261215000800_study_friends.sql)
      async friendCode(lid) { const l = mine(lid); if (!demoMay(need(), lid, 'leaderboard')) throw err('parent_first'); if (!l.friend_code) { l.friend_code = Math.random().toString(36).slice(2, 8).toUpperCase(); save(); } return l.friend_code; },
      async friendAdd(lid, code) { mine(lid); if (!demoMay(need(), lid, 'leaderboard')) return 'parent_first'; const all = Object.values(D.accounts).flatMap(a => a.learners || []), f = all.find(x => x.friend_code === String(code).trim().toUpperCase()), F = D.friends = D.friends || [];
        if (!f) return 'not_found'; if (f.id === lid) return 'self'; if (F.some(p => p.includes(lid) && p.includes(f.id))) return 'already'; if (F.filter(p => p.includes(lid)).length >= 5) return 'full';
        F.push([lid, f.id]); save(); return 'ok'; },
      async friendRemove(lid, fid) { mine(lid); D.friends = (D.friends || []).filter(p => !(p.includes(lid) && p.includes(fid))); save(); },
      async friendList(lid) { mine(lid); const all = Object.values(D.accounts).flatMap(a => a.learners || []);
        return (D.friends || []).filter(p => p.includes(lid)).map(p => { const id = p[0] === lid ? p[1] : p[0], l = all.find(x => x.id === id) || {}, pr = D.progress[id] || {};
          return { id, nickname: l.nickname, days: [...new Set([].concat(...Object.values(pr).map(x => (x && x.days) || []), (pr.streak || {}).used || []))] }; }); },
      isMultiStage(lid) { return !!(D.multiStage || {})[lid]; },
      devMultiStage(lid) { (D.multiStage = D.multiStage || {})[lid] = true; save(); },   // preview only: lets automated tests buy courses of several stages (no other rule changes)
      devTester(lid) { D.admin = D.admin || { overrides: {}, units: {}, ann: [], audit: [], settings: { mock_payments: 'on' } }; (D.admin.testers = D.admin.testers || {})[lid] = true; save(); },   // preview only: lets the automated tests study several stages
      async enrolments(lid) { mine(lid); return ((D.enrol || {})[lid] || []).slice(); },
      // same rule as expire_if_idle(): 365 days without study closes bought courses (admin grants and testers never expire)
      async checkAccess(lid) { mine(lid); const last = Date.parse(((D.active || {})[lid]) || 0) || Date.now(); if (((D.admin || {}).testers || {})[lid] || Date.now() - last < 365 * 864e5) return 0;
        let n = 0; ((D.enrol || {})[lid] || []).forEach(e => { if (e.status === 'active' && e.method !== 'admin') { e.status = 'expired'; e.expired_at = new Date().toISOString(); n++; } });
        if (n) { note(need(), lid, 'billing', 'Your courses have expired', 'You did not study for a year, so your courses were closed. Buy a course again to continue.'); save(); } return n; },
      devIdle(lid, days) { (D.active = D.active || {})[lid] = new Date(Date.now() - days * 864e5).toISOString(); save(); },   // preview only: pretend the learner last studied `days` ago
      async buyCourses(lid, stages, amount, term, via = CFG.cardPay, order) { if (!['dodo', 'payos'].includes(via)) { for (const k of stages) await this.enrol(lid, k, amount, term); return 'ok'; }
        if (via === 'payos') { if (!order || !order.version) throw err('agree_first'); const a = need(), at = new Date().toISOString(), end = new Date(); end.setMonth(end.getMonth() + (term === '12m' ? 12 : 6));
          ((D.orders = D.orders || {})[lid] = D.orders[lid] || []).push({ ord: String(Date.now()), at, stages, term: term === '12m' ? '12m' : '6m', amount: order.total, detail: { buyer: { name: a.profile.display_name, email: a.email }, base: order.base, vat: order.vat, version: order.version, agreed_at: at }, paid_at: at, ends: end.toISOString() }); save(); }
        cardPending({ lid, stages, term: term === '12m' ? '12m' : '6m', order: via === 'payos' ? 'PAID' : undefined, at: Date.now() }); for (const k of stages) await this.enrol(lid, k, amount, term);
        location.assign(location.pathname + '?card=back'); return new Promise(() => { }); },   // preview stand-in for the payment page and webhook of Dodo or payOS
      async payCheck(order) { return order; },   // preview: the order number is payOS's answer
      async enrol(lid, stage, amount, term) { const lr = mine(lid); const T = term === '12m' ? '12m' : '6m', end = t => { const d = new Date(); d.setMonth(d.getMonth() + (t === '12m' ? 12 : 6)); return d.toISOString(); }; D.enrol = D.enrol || {}; const l = (D.enrol[lid] = D.enrol[lid] || []);
        // one stage per learner (same rule as enrol_stage): another level only after 70 % of the current level's Unit Tests are passed
        const lv = stage % 10, cur = lr.stage || 7, own = l.filter(e => e.status === 'active');
        if (own.length && lv !== cur && !((D.admin || {}).testers || {})[lid] && !(D.multiStage || {})[lid]) {   // testers (staff) may open any stage
          let need = 0, have = 0;
          for (const k of own.map(e => e.stage).filter(k => k % 10 === cur)) {
            const ix = await fetch(`content/stage${k}.json`).then(r => r.ok ? r.json() : { units: [] }).catch(() => ({ units: [] }));
            need += (ix.units || []).length; have += Object.keys(D.results[lid] || {}).filter(u => !u.includes(':') && u.startsWith(`stage${k}-unit`)).length;
          }
          if (!need || have < Math.ceil(need * 0.7)) throw err('stage_locked', { have, need });
        }
        lr.stage = lv; (D.active = D.active || {})[lid] = new Date().toISOString();   // the year starts at the purchase
        const old = l.find(e => e.stage === stage);
        if (old) Object.assign(old, { method: 'test', amount: amount || null, status: 'active', expired_at: null, term: T, expires_at: end(T) });
        else l.push({ stage, method: 'test', amount: amount || null, status: 'active', created_at: new Date().toISOString(), term: T, expires_at: end(T) });
        note(need(), lid, 'billing', `You are enrolled in Cambridge Stage ${stage}`, 'Test checkout – no money was taken.'); save(); return 'ok'; },
      async startTest({ learnerId, unit, form }) { D.starts = D.starts || {}; const k = `${learnerId}|${unit}|${form}`, l = mine(learnerId); if (!sittingOn(k)) courseOpen(l, unit);
        if (/-unit\d+$/.test(unit)) await unitGate(learnerId, unit, form, ((D.attempts[learnerId] || {})[unit]) || []);   // the end-of-year papers are checked when they are handed in (shortcut of the demo)
        const minutes = testMinutes(unit);
        if (!sittingOn(k)) D.starts[k] = new Date().toISOString(); save();   // same rule as api/start-test: time ran out unsubmitted = a new sitting
        return { startedAt: D.starts[k], minutes, deadline: new Date(Date.parse(D.starts[k]) + minutes * 60000).toISOString(), now: new Date().toISOString(), fresh: Date.now() - Date.parse(D.starts[k]) < 10000 }; },
      // Progress Check papers (live: edge function `paper`); the demo keeps the keys in content/demo/papers/ (git-ignored)
      async paper(action, b) { b = b || {}; const full = async id => { const r = await fetch(`content/demo/papers/${id}.json`); if (!r.ok) throw err('no_paper'); return r.json(); };
        if (action === 'list') { const r = await fetch('content/demo/papers/index.json'); const all = r.ok ? await r.json() : []; return { papers: all.filter(p => p.stage === Number(b.stage)) }; }
        mine(b.learnerId); const A = (D.pcAttempts = D.pcAttempts || {})[b.learnerId] = (D.pcAttempts || {})[b.learnerId] || [];
        if (action === 'mine') return { attempts: A.map(a => a.sum).reverse() };
        const P = await full(b.id), unit = 'pc-' + P.id, k = `${b.learnerId}|${unit}|1`; D.starts = D.starts || {};
        if (action === 'get') return { paper: PaperCore.publicPaper(P) };
        if (action === 'start') { const live = D.starts[k] && Date.parse(D.starts[k]) + (P.minutes + 2) * 60000 > Date.now(); if (!live) D.starts[k] = new Date().toISOString(); save();
          return { startedAt: D.starts[k], now: new Date().toISOString(), deadline: Date.parse(D.starts[k]) + P.minutes * 60000, fresh: !live }; }
        if (action === 'submit') { const same = A.find(a => a.key === b.clientKey); if (same) return { attempt: same.sum, result: PaperCore.mark(P, same.answers), duplicate: true };
          const at = D.starts[k], m = b.meta || {}; if (!TestRules.sittingOpen(at, m.at)) throw err('old_sitting'); const r = PaperCore.mark(P, b.answers);
          const sum = { id: uuid(), paper: P.id, n: A.filter(a => a.sum.paper === P.id).length + 1, score: r.score, pct: r.pct, at: new Date().toISOString(), duration: Math.round((Date.now() - Date.parse(at)) / 1000), leaves: m.leaves || 0, auto: !!m.auto, by: r.byObj };
          A.push({ key: b.clientKey, answers: b.answers, sum }); delete D.starts[k]; save(); return { attempt: sum, result: r }; }
        if (action === 'quit') { delete D.starts[k]; save(); return { ok: true }; }
        if (action === 'board') {   // same rules as public.pc_board: each learner's best (score, then time), nickname only if they opted in
          const who = {}; Object.values(D.accounts).forEach(ac => (ac.learners || []).forEach(l => { who[l.id] = l; }));
          const best = Object.entries(D.pcAttempts).map(([lid, xs]) => ({ lid, s: xs.map(x => x.sum).filter(x => x.paper === P.id).sort((p, q) => q.score - p.score || (p.duration || 1e6) - (q.duration || 1e6))[0] })).filter(x => x.s);
          const better = (x, y) => x.s.score > y.s.score || (x.s.score === y.s.score && (x.s.duration || 1e6) < (y.s.duration || 1e6));
          best.forEach(x => { x.rank = 1 + best.filter(y => better(y, x)).length; }); best.sort((x, y) => x.rank - y.rank);
          const me = best.find(x => x.lid === b.learnerId), n = best.length, avg = f => n ? Math.round(best.reduce((t, x) => t + x.s[f], 0) / n * 10) / 10 : null;
          return { board: { n, avg: avg('score'), avgPct: avg('pct'), me: me ? { score: me.s.score, pct: me.s.pct, duration: me.s.duration, ranked: true, rank: me.rank, below: best.filter(y => y.s.score < me.s.score).length } : null,
            top: best.slice(0, 10).map(x => ({ rank: x.rank, name: x.lid === b.learnerId || (who[x.lid] || {}).leaderboard_opt_in ? (who[x.lid] || {}).nickname : null, me: x.lid === b.learnerId, score: x.s.score, pct: x.s.pct, duration: x.s.duration })) } }; }
        if (action === 'result') { const a = A.filter(x => x.sum.paper === P.id && (!b.n || x.sum.n === b.n)).pop(); if (!a) throw err('no_attempt'); return { attempt: a.sum, answers: a.answers, result: PaperCore.mark(P, a.answers), paper: PaperCore.publicPaper(P) }; }
        throw err('action'); },
      async saveProgress(lid, unit, state) { const l = mine(lid); await this.checkAccess(lid); (D.active = D.active || {})[lid] = new Date().toISOString();
        const had = (D.progress[lid] || {})[unit], o = ((had || {})._v || []).slice(-1)[0], n = ((state || {})._v || []).slice(-1)[0], knows = (v, e) => v.some(x => x[0] === e[0] && x[1] >= e[1]);   // as public.progress_newer
        if (o && n && !knows(state._v, o)) { if (knows(had._v, n)) return; throw err('progress_conflict'); }
        if (!(o && n) && had && had.ts > (state || {}).ts) return;
        const first = !had; (D.progress[lid] = D.progress[lid] || {})[unit] = JSON.parse(JSON.stringify(state));
        if (unit === 'placement' && first && state && state.results && Object.keys(state.results).length)   // same as the queue_placement_email trigger
          (D.outbox = D.outbox || []).push({ to_email: l.parent_email || (acct() || {}).email, kind: 'placement_result', data: Object.assign({}, state, { name: l.nickname, lang: 'en' }) });
        save(); },
      async bestScores(lid) { mine(lid); const out = {}; for (const [u, list] of Object.entries(D.attempts[lid] || {})) for (const a of list) if (a.status === 'final' && a.pct != null) out[u] = Math.max(out[u] || 0, Number(a.pct)); return out; },
      async reportUnsubscribe() { return true; },
      async reportView(token) {   // preview: the link carries the learner's id; the sums of public.weekly_report_data in short
        const a = Object.values(D.accounts).find(x => (x.learners || []).some(l => l.id === token)), l = a && a.learners.find(x => x.id === token); if (!l || !l.report_weekly) return null;
        const S = Object.values(D.progress[l.id] || {}), n = f => S.reduce((t, s) => t + f(s || {}), 0);
        return { lang: 'vi', name: l.nickname, first: true, mins: Math.round(n(s => s.time || 0) / 60), mins_prev: null, lessons: n(s => Object.values(s.video || {}).filter(v => v.completed).length), questions: n(s => Object.values(s.items || {}).filter(i => i.done).length), tests: [], current: null, courses: [], unsub: token, site: location.origin }; },
      // Maths Challenge practice (same rules as api/challenge.js): first answer kept, full solution returned
      async challenge({ action, learnerId, unit, form, qid, answer }) { need(); mine(learnerId); if (!/^ch-[a-z]+$/.test(String(unit))) throw err('unknown_unit');
        const keys = keyedDemo(unit, await (await fetch(`content/demo/${unit}.tests.json`)).json()); const byId = {}; for (const [k, p] of Object.entries(keys.papers)) for (const q of p) byId[q.id] = { q, form: k };
        const mineP = (((D.chp = D.chp || {})[learnerId] = D.chp[learnerId] || {})[unit] = D.chp[learnerId][unit] || {}); const sol = q => ({ answer: GradeCore.answerText(q), reason: q.reason || '' });
        if (action === 'state') { const solutions = {}; Object.keys(mineP).forEach(id => { if (byId[id]) solutions[id] = sol(byId[id].q); }); return { done: Object.entries(mineP).map(([id, x]) => ({ form: x.form, qid: id, ok: x.ok, answer: x.answer })), solutions }; }
        if (action === 'solutions') { if (!keys.papers[form]) throw err('wrong_paper'); if (!(((D.attempts[learnerId] || {})[unit]) || []).some(x => x.form === form && x.status === 'final')) throw err('not_taken'); return { solutions: Object.fromEntries(keys.papers[form].map(q => [q.id, sol(q)])) }; }
        const hit = byId[qid]; if (!hit || hit.form !== form) throw err('wrong_question');
        if (mineP[qid]) return { ok: mineP[qid].ok, first: mineP[qid].answer, ...sol(hit.q), repeat: true };
        const ok = !hit.q.voided && !!GradeCore.grade(hit.q, answer).ok; mineP[qid] = { form, ok, answer }; save(); return { ok, ...sol(hit.q) }; },
      async attempts(lid, unit) { mine(lid); return ((D.attempts[lid] || {})[unit] || []).slice(); },
      async allAttempts(lid) { mine(lid); return Object.entries(D.attempts[lid] || {}).flatMap(([unit, list]) => list.map(a => ({ unit, n: a.n, form: a.form, status: a.status, passed: a.passed, remed: a.remed || [] }))); },
      async submitTest({ learnerId, unit, form, answers, clientKey, meta }) { // same rules as api/submit-test.js
        const a = need(); const l = mine(learnerId);
        if ((CFG.billing || 'off') !== 'off' && !subActive(a)) throw err('subscription_required');
        const list = ((D.attempts[learnerId] = D.attempts[learnerId] || {})[unit] = D.attempts[learnerId][unit] || []), late = () => { if (!TestRules.sittingOpen(started, (meta || {}).at)) throw err('old_sitting'); };
        const keys = keyedDemo(unit, await (await fetch(`content/demo/${unit}.tests.json`)).json());
        const same = list.find(x => x.clientKey === clientKey);
        if (same) return { attempt: same, solutions: TestRules.solutions(keys.papers[same.form]), duplicate: true };
        D.starts = D.starts || {}; const sk = `${learnerId}|${unit}|${form}`, open = sittingOn(sk, true); if (!open) courseOpen(l, unit); const started = D.starts[sk] || null; const duration = started ? Math.round((Date.now() - Date.parse(started)) / 1000) : null;
        if (keys.final) {
          const lastF = list[list.length - 1]; if (lastF && lastF.status === 'pending') throw err('awaiting_marking');
          if (!keys.papers[form]) throw err('wrong_paper'); if (list.some(x => x.form === form)) throw err('paper_done');
          if (/^ch-/.test(unit) && Object.values(((D.chp || {})[learnerId] || {})[unit] || {}).some(x => x.form === form)) throw err('practised');
          const passes = Object.keys(D.results[learnerId] || {}).filter(k => !k.includes(':')).length;
          const xp = TestRules.xpTotal(D.progress[learnerId] || {}, passes); if (TestRules.levelOf(xp) < keys.level) throw err('level_required', { level: keys.level, have: TestRules.levelOf(xp) });
          late(); const paper = keys.papers[form];
          const at = TestRules.finalizeFinal(TestRules.mark(paper, answers, { n: list.length + 1, form, id: uuid(), clientKey }), paper, keys.max, keys.pass);
          at.duration = duration; at.overtime = duration != null && duration > (keys.minutes || 60) * 60 + TestRules.GRACE_S; at.leaves = (meta && meta.leaves) || 0; at.autoSubmitted = !!(meta && meta.auto); delete D.starts[sk];
          list.push(at); if (at.status === 'final' && at.passed && !/^ch-/.test(unit)) note(a, learnerId, 'test_passed', `You passed the end-of-year exam (paper ${form})!`, `Score ${at.pct.toFixed(1)}%`); save();
          return { attempt: at, solutions: TestRules.solutions(paper) };
        }
        const { content, state } = await unitGate(learnerId, unit, form, list, open);
        late(); const paper = keys.papers[form];
        const at = TestRules.finalize(TestRules.mark(paper, answers, { n: list.length + 1, form, id: uuid(), clientKey }), paper, content, state);
        at.duration = duration; at.overtime = duration != null && duration > TestRules.UNIT_MINUTES * 60 + TestRules.GRACE_S; at.leaves = (meta && meta.leaves) || 0; at.autoSubmitted = !!(meta && meta.auto); delete D.starts[sk];
        list.push(at); if (at.status === 'final') recordFinal(learnerId, unit, at); save();
        return { attempt: at, solutions: TestRules.solutions(paper) };
      },
      async markingQueue() {
        const a = need(); if (!['marker', 'admin'].includes(a.profile.role)) throw err('staff_only');
        const out = [];
        for (const [lid, units] of Object.entries(D.attempts)) for (const [unit, list] of Object.entries(units)) for (const at of list) if (at.status === 'pending') {
          const keys = await (await fetch(`content/demo/${unit}.tests.json`)).json();
          out.push({ attemptId: at.id, unit, n: at.n, form: at.form, submitted: new Date(at.ts).toISOString(), learner: (ownerOf(lid).learners.find(l => l.id === lid) || {}).nickname || 'Learner',
            items: at.pending.map(id => { const q = keys.papers[at.form].find(x => x.id === id); return { id, prompt: q.prompt, max: q.pts, answer: at.answers[id] || '', rubric: q.rubric.map(p => p.pt), model: q.model, suggest: at.per[id].suggest }; }) });
        }
        return out;
      },
      async markAttempt(attemptId, grades) {
        const a = need(); if (!['marker', 'admin'].includes(a.profile.role)) throw err('staff_only');
        for (const [lid, units] of Object.entries(D.attempts)) for (const [unit, list] of Object.entries(units)) { const at = list.find(x => x.id === attemptId); if (!at) continue;
          at.pending.forEach(id => { at.per[id].pts = Math.max(0, Math.min(at.per[id].max, Math.round(Number(grades[id]) * 2) / 2)); });
          const keys = await (await fetch(`content/demo/${unit}.tests.json`)).json();
          if (keys.final) { TestRules.finalizeFinal(at, keys.papers[at.form], keys.max, keys.pass); save(); return at; }
          TestRules.finalize(at, keys.papers[at.form], await loadPublic(unit), ((D.progress[lid] || {})[unit]) || {}); recordFinal(lid, unit, at); save(); return at; }
        throw err('not_found');
      },
      async leaderboard(stage = 7) {
        const a = acct(); const rows = [];
        for (const acc of Object.values(D.accounts)) for (const l of acc.learners) {
          const r = D.results[l.id]; if (!r) continue; const own = a && acc.id === a.id;
          if (!l.leaderboard_opt_in && !own) continue;
          const pcts = Object.values(r).filter(x => x.stage === stage).map(x => x.pct); if (!pcts.length) continue;
          rows.push({ nickname: l.nickname, score: Math.round(pcts.reduce((s, x) => s + x, 0) / pcts.length * 100) / 100, units: pcts.length, is_mine: own, opted_in: l.leaderboard_opt_in });
        }
        return rows;
      },
      async unitResults(lid) { mine(lid); return Object.fromEntries(Object.entries(D.results[lid] || {}).filter(([k]) => !k.includes(':'))); },
      async issueCertificate(lid, stageUnits, stage = 7) {
        const l = mine(lid); const key = stage === 7 ? lid : `${lid}:s${stage}`; if (D.certs[key]) return D.certs[key];
        const have = Object.keys(D.results[lid] || {}).filter(k => !k.includes(':') && k.startsWith(`stage${stage}-unit`)).length; if (have < stageUnits) throw err('stage_incomplete', { have, need: stageUnits });   // every Unit Test of the Unit Tests (same rule as issue_certificate)
        const hex = [...crypto.getRandomValues(new Uint8Array(4))].map(x => x.toString(16).padStart(2, '0')).join('').toUpperCase();
        D.certs[key] = { code: `AE-${stage >= 20 ? 'E' + (stage - 20) : stage >= 10 ? 'M' + (stage - 10) : 'S' + stage}-${new Date().getFullYear()}-${hex}`, name: l.certificate_name || l.nickname, date: new Date().toISOString().slice(0, 10), stage }; save(); return D.certs[key];
      },
      async certificate(lid, stage = 7) { mine(lid); return D.certs[stage === 7 ? lid : `${lid}:s${stage}`] || null; },
      async verifyCertificate(code) { const c = Object.values(D.certs).find(x => x.code === String(code || '').trim().toUpperCase()); return c ? { name_on_certificate: c.name, stage: c.stage || 7, issued_at: c.date } : null; },
      async subscription() { const a = need(); return { active: subActive(a), ...(a.subscription || { status: 'none' }) }; },
      async checkout(plan) { const a = need(); const end = new Date(Date.now() + 7 * 864e5).toISOString(); a.subscription = { plan: 'stage7_' + plan, status: 'trialing', current_period_end: end, provider: 'demo' }; note(a, null, 'billing', 'Your 7-day free trial has started', 'Cambridge Stage 7 is unlocked for every child on your account.'); save(); return a.subscription; },
      async cancelSubscription() { const a = need(); if (a.subscription) a.subscription.status = 'canceled'; save(); },
      async consents() { return need().consents.slice().reverse(); },
      async exportData() { const a = need(); const ids = a.learners.map(l => l.id);
        return { exported_at: new Date().toISOString(), account: { id: a.id, email: a.email }, profile: a.profile, consents: a.consents, learners: a.learners, subscription: a.subscription, reports: a.reports, notifications: a.notifications,
          progress: Object.fromEntries(ids.map(i => [i, D.progress[i] || {}])), attempts: Object.fromEntries(ids.map(i => [i, D.attempts[i] || {}])), results: Object.fromEntries(ids.map(i => [i, D.results[i] || {}])), certificates: Object.fromEntries(ids.map(i => [i, D.certs[i] || null])), events: D.events.filter(e => ids.includes(e.learner_id)) }; },
      async deleteAccount(confirm) { if (confirm !== 'DELETE MY ACCOUNT') throw err('confirm'); const a = need(); for (const l of a.learners) await this.removeLearner(l.id); delete D.accounts[a.email]; D.session = null; save(); return { deleted: true }; },
      async report(r) { const a = need(); const row = { id: uuid(), reporter_id: a.id, status: 'open', created_at: new Date().toISOString(), ...r }; if (!row.message || row.message.length < 3) throw err('message'); a.reports.unshift(row); save(); return row; },
      async reports() { const a = need(); if (['marker', 'admin'].includes(a.profile.role)) return Object.values(D.accounts).flatMap(x => x.reports); return a.reports; },
      async setReportStatus(id, status) { for (const x of Object.values(D.accounts)) { const r = x.reports.find(y => y.id === id); if (r) r.status = status; } save(); },
      async notifications() { return acct() ? acct().notifications.slice(0, 30) : []; },
      async markNotificationsRead() { const a = acct(); if (a) a.notifications.forEach(n => n.read_at = n.read_at || new Date().toISOString()); save(); },
      track(name, props, essential = true) { const a = acct(); if (!a) return; if (!essential && !a.profile.product_analytics) return; D.events.push({ name, props, essential, learner_id: props && props.learner, at: new Date().toISOString() }); if (D.events.length > 5000) D.events.splice(0, 1000); save(); },
      async itemStats(unit) { const a = need(); if (!['marker', 'admin'].includes(a.profile.role)) throw err('staff_only');
        const m = {}; D.events.filter(e => e.name === 'answer' && e.props.unit === unit).forEach(e => { const x = (m[e.props.q] = m[e.props.q] || { attempts: 0, first: 0 }); x.attempts++; if (e.props.ok && e.props.try === 1) x.first++; });
        return Object.entries(m).map(([q, x]) => ({ question_id: q, attempts: x.attempts, first_try_correct: Math.round(x.first / x.attempts * 1000) / 10 })).sort((p, q) => p.first_try_correct - q.first_try_correct); },
      async videoStats(unit) { const m = {}; D.events.filter(e => e.name === 'video_complete' && e.props.unit === unit).forEach(e => { m[e.props.sec] = (m[e.props.sec] || 0) + 1; }); const starts = {}; D.events.filter(e => e.name === 'video_start' && e.props.unit === unit).forEach(e => { starts[e.props.sec] = (starts[e.props.sec] || 0) + 1; }); return Object.keys(starts).sort().map(s => ({ sec: s, started: starts[s], completed: m[s] || 0 })); },

      /* content changes made in the admin console (shared by every account in this browser) */
      logError(e) { D.errors = (D.errors || []).concat([{ at: new Date().toISOString(), email: (D.session && D.accounts[D.session] || {}).email || null, ...e }]).slice(-200); save(); },
      async contentOverrides(unit) { const A = D.admin || {}; return Object.entries(A.overrides || {}).filter(([, o]) => o.unit === unit).map(([id, o]) => ({ question_id: id, hidden: o.hidden, patch: o.is_test ? o.public_patch : (o.key_patch || o.public_patch) })); },
      async unitSettings() { return Object.entries((D.admin || {}).units || {}).map(([unit, u]) => ({ unit, ...u })); },
      async announcements() { return ((D.admin || {}).ann || []).filter(x => x.active); },
      // news page: the roadmap of coming features (preview data is seeded once; admins edit it)
      async roadmap() { return roadmapAll().filter(x => x.published); },
      // past papers (preview): the PDFs stay in this tab's memory, the rest in the preview store
      papers: (() => {
        const P = () => (D.papers = D.papers || { list: [], att: [] }), staff = () => { const a = need(); if (!['marker', 'admin'].includes(a.profile.role)) throw err('staff_only'); return a; };
        const files = (window.__paperFiles = window.__paperFiles || {});
        return {
          async list() { staff(); return P().list.slice().reverse(); },
          async get(id) { return P().list.find(p => p.id === id); },
          async create(meta, qf, mf) { staff(); const id = crypto.randomUUID(); files[id + '/paper.pdf'] = await qf.arrayBuffer(); if (mf) files[id + '/ms.pdf'] = await mf.arrayBuffer();
            P().list.push({ id, ...meta, file: id + '/paper.pdf', ms_file: mf ? id + '/ms.pdf' : null, visibility: 'staff', created_at: new Date().toISOString() }); save(); return id; },
          async remove(p) { staff(); P().list = P().list.filter(x => x.id !== p.id); P().att = P().att.filter(a => a.paper_id !== p.id); save(); },
          async pdf(path) { if (!files[path]) throw err('not_found'); return files[path].slice(0); },
          async mine(pid) { const me = need(); let a = P().att.find(x => x.paper_id === pid && x.user_id === me.id);
            if (!a) { a = { id: crypto.randomUUID(), paper_id: pid, user_id: me.id, strokes: {}, status: 'draft', started_at: new Date().toISOString() }; P().att.push(a); save(); } return a; },
          async save(id, strokes) { const a = P().att.find(x => x.id === id); if (a.status !== 'draft') throw err('db'); a.strokes = strokes; save(); },
          async submit(id, strokes) { const a = P().att.find(x => x.id === id); if (a.status !== 'draft') throw err('db'); Object.assign(a, { strokes, status: 'submitted', submitted_at: new Date().toISOString() }); save(); },
          async answers(pid) { staff(); return P().att.filter(a => a.paper_id === pid && a.status !== 'draft').map(a => { const acc = Object.values(D.accounts).find(x => x.id === a.user_id) || {}; return { id: a.id, status: a.status, submitted_at: a.submitted_at, score: a.score, email: acc.email, name: (acc.profile || {}).display_name }; }); },
          async attempt(id) { return P().att.find(x => x.id === id); },
          async mark(id, marks, feedback) { staff(); const a = P().att.find(x => x.id === id), q = (P().list.find(p => p.id === a.paper_id) || {}).questions || [];
            let t = 0; for (const [k, v] of Object.entries(marks)) { const mx = (q.find(x => String(x.n) === k) || {}).max; if (mx == null || v < 0 || v > mx) throw err('bad_mark'); t += v; }
            Object.assign(a, { marks, score: t, feedback: feedback || null, status: 'marked', marked_at: new Date().toISOString() }); save(); }
        };
      })(),
      admin: (() => {
        const A = () => (D.admin = D.admin || { overrides: {}, units: {}, ann: [], audit: [], settings: { mock_payments: 'on' } });
        const guard = () => { const a = need(); if (a.profile.role !== 'admin') throw err('admin_only'); return a; };
        const log = (action, target, detail) => { A().audit.unshift({ id: A().audit.length + 1, at: new Date().toISOString(), actor_email: need().email, action, target, detail: detail || {} }); if (A().audit.length > 1000) A().audit.length = 1000; };
        const allLearners = () => Object.values(D.accounts).flatMap(acc => acc.learners.map(l => ({ acc, l })));
        const progOf = lid => Object.entries(D.progress[lid] || {}).map(([unit, st]) => { const it = (st && st.items) || {}, v = (st && st.video) || {};
          return { unit, updated_at: null, items: Object.keys(it).length, done: Object.values(it).filter(x => x && x.done).length, counted: PracticeLevels.countDone(it, Infinity), videos: Object.values(v).filter(x => x && x.completed).length, placement: unit === 'placement' ? st : null }; });
        const allAttempts = () => Object.entries(D.attempts).flatMap(([lid, units]) => Object.entries(units).flatMap(([unit, list]) => list.map(at => ({ lid, unit, at }))));
        const keysFor = async unit => { const k = await (await fetch(`content/demo/${unit}.tests.json`)).json(); const ov = {}; Object.entries(A().overrides).forEach(([id, o]) => { if (o.unit === unit) ov[id] = { hidden: o.hidden, patch: o.key_patch }; }); return { raw: k, keyed: GradeCore.applyOverrides(k, ov, { voidHidden: true }) }; };
        return { ...ORG_ADMIN(guard),
          keysFor,
          async overview() { guard(); const accs = Object.values(D.accounts); const by = {}; accs.forEach(a => { by[a.profile.role] = (by[a.profile.role] || 0) + 1; });
            const days = [...Array(14)].map((_, i) => { const d = new Date(Date.now() - (13 - i) * 864e5).toISOString().slice(0, 10); return { day: d, n: accs.filter(a => (a.profile.created_at || '').slice(0, 10) === d).length }; });
            const atts = allAttempts(); const units = {}; atts.filter(x => x.at.status === 'final').forEach(({ unit, at }) => { const u = (units[unit] = units[unit] || { unit, attempts: 0, passed: 0, sum: 0 }); u.attempts++; if (at.passed) u.passed++; u.sum += at.pct || 0; });
            const enr = {}; Object.values(D.enrol || {}).flat().forEach(e => { enr[e.stage] = (enr[e.stage] || 0) + 1; });
            const week = Date.now() - 7 * 864e5;
            return { accounts: accs.length, by_role: by, disabled: accs.filter(a => a.profile.disabled).length, learners: allLearners().length, testers: Object.keys(A().testers || {}).length,
              active_7d: Object.keys(D.progress).length, active_30d: Object.keys(D.progress).length, signups_14d: days, attempts_7d: atts.filter(x => x.at.ts > week).length, attempts_total: atts.length,
              pending_marking: atts.filter(x => x.at.status === 'pending').length, open_reports: accs.flatMap(a => a.reports).filter(r => r.status === 'open').length, enrolments: enr, certificates: Object.keys(D.certs).length,
              units: Object.values(units).map(u => ({ unit: u.unit, attempts: u.attempts, passed: u.passed, avg_pct: Math.round(u.sum / u.attempts * 10) / 10 })).sort((x, y) => x.unit.localeCompare(y.unit)),
              overrides: Object.keys(A().overrides).length, hidden_units: Object.values(A().units).filter(u => u.hidden).length };
          },
          async users(q = '', limit = 50, offset = 0) { guard(); q = String(q || '').toLowerCase();
            const rows = Object.values(D.accounts).filter(a => !q || a.email.includes(q) || (a.profile.display_name || '').toLowerCase().includes(q) || a.profile.role === q || a.learners.some(l => l.nickname.toLowerCase().includes(q)))
              .sort((x, y) => (y.profile.created_at || '').localeCompare(x.profile.created_at || ''));
            return rows.slice(offset, offset + limit).map(a => ({ id: a.id, email: a.email, role: a.profile.role, display_name: a.profile.display_name, country: a.profile.country, disabled: !!a.profile.disabled, created_at: a.profile.created_at, last_sign_in_at: null, learners: a.learners.length, total: rows.length })); },
          async learners(q = '') { guard(); q = String(q || '').toLowerCase();
            return allLearners().filter(({ acc, l }) => !q || acc.email.includes(q) || l.nickname.toLowerCase().includes(q)).map(({ acc, l }) => ({ id: l.id, nickname: l.nickname, stage: l.stage, created_at: l.created_at || null, last_active_at: (D.active || {})[l.id] || null, account_id: acc.id, email: acc.email, device: (D.dev || {})[acc.email] ? { agent: navigator.userAgent, at: (D.active || {})[l.id] || new Date().toISOString() } : null,
              tester: !!(A().testers || {})[l.id], enrolments: ((D.enrol || {})[l.id] || []).map(e => e.stage), results: Object.keys(D.results[l.id] || {}).filter(k => !k.includes(':')),
              pending: allAttempts().filter(x => x.lid === l.id && x.at.status === 'pending').length, progress: progOf(l.id) })); },
          async user(id) { guard(); const a = Object.values(D.accounts).find(x => x.id === id); if (!a) throw err('not_found');
            return { profile: { ...a.profile, email: a.email }, subscription: a.subscription, learners: a.learners.map(l => ({ learner: l, tester: !!(A().testers || {})[l.id], enrolments: ((D.enrol || {})[l.id] || []).slice(),
              results: Object.entries(D.results[l.id] || {}).filter(([k]) => !k.includes(':')).map(([unit, r]) => ({ unit, pct: r.pct, at: r.at })),
              attempts: Object.entries(D.attempts[l.id] || {}).flatMap(([unit, list]) => list.map(at => ({ id: at.id, unit, n: at.n, form: at.form, status: at.status, score: at.score, pct: at.pct, passed: at.passed, created_at: new Date(at.ts).toISOString(), leaves: at.leaves || 0, overtime: !!at.overtime }))).reverse(),
              progress: progOf(l.id),
              certificates: Object.entries(D.certs).filter(([k]) => k.startsWith(l.id)).map(([, c]) => c) })) }; },
          async setRole(id, role) { const me = guard(); if (id === me.id && role !== 'admin') throw err('own_admin'); Object.values(D.accounts).find(x => x.id === id).profile.role = role; log('set_role', id, { role }); save(); },
          async setDisabled(id, on) { const me = guard(); if (id === me.id) throw err('own_account'); Object.values(D.accounts).find(x => x.id === id).profile.disabled = !!on; log(on ? 'disable_account' : 'enable_account', id); save(); },
          async setTester(lid, on) { guard(); const t = (A().testers = A().testers || {}); if (on) t[lid] = true; else delete t[lid]; log(on ? 'tester_on' : 'tester_off', lid); save(); },
          async roadmap() { guard(); return roadmapAll(); },
          async saveRoadmap(x) { guard(); roadmapAll(); const it = x.id ? D.roadmap.find(y => y.id === x.id) : null; const v = { title: x.title, body: x.body || '', status: x.status || 'planned', target: x.target || '', tag: x.tag || '', sort: Number(x.sort) || 0, published: x.published !== false };
            if (it) Object.assign(it, v); else D.roadmap.push({ id: Math.max(0, ...D.roadmap.map(y => y.id)) + 1, ...v }); log('roadmap_save', x.title); save(); },
          async deleteRoadmap(id) { guard(); roadmapAll(); D.roadmap = D.roadmap.filter(y => y.id !== id); log('roadmap_delete', String(id)); save(); },
          async setLearnerStage(lid, stage) { guard(); const x = allLearners().find(y => y.l.id === lid); if (x) x.l.stage = stage; log('learner_stage', lid); save(); },
          async setEnrolment(lid, stage, on) { guard(); D.enrol = D.enrol || {}; const l = (D.enrol[lid] = D.enrol[lid] || []); if (on) { if (!l.some(e => e.stage === stage)) l.push({ stage, method: 'admin', status: 'active', created_at: new Date().toISOString() }); } else D.enrol[lid] = l.filter(e => e.stage !== stage); log(on ? 'enrol' : 'unenrol', lid, { stage }); save(); },
          async resetProgress(lid, unit) { guard(); if (D.progress[lid]) delete D.progress[lid][unit]; log('reset_progress', lid, { unit }); save(); },
          async attempts(unit = '', status = '') { guard(); return allAttempts().filter(x => (!unit || x.unit === unit || x.unit.startsWith(unit + '-')) && (!status || x.at.status === status)).map(({ lid, unit, at }) => { const o = allLearners().find(y => y.l.id === lid) || {};
            return { id: at.id, learner_id: lid, nickname: o.l ? o.l.nickname : '?', email: o.acc ? o.acc.email : '', unit, n: at.n, form: at.form, status: at.status, score: at.score, pct: at.pct, passed: at.passed, created_at: new Date(at.ts).toISOString(), leaves: at.leaves || 0, overtime: !!at.overtime, duration_s: at.duration }; }).sort((x, y) => y.created_at.localeCompare(x.created_at)); },
          async voidAttempt(id) { guard(); for (const [lid, units] of Object.entries(D.attempts)) for (const [unit, list] of Object.entries(units)) { const i = list.findIndex(x => x.id === id); if (i < 0) continue; const at = list[i]; list.splice(i, 1);
            if (at.passed && D.results[lid] && D.results[lid][unit]) delete D.results[lid][unit]; log('void_attempt', id, { unit, form: at.form, score: at.score }); save(); return; } throw err('not_found'); },
          async regrade(id) { guard(); for (const [lid, units] of Object.entries(D.attempts)) for (const [unit, list] of Object.entries(units)) { const at = list.find(x => x.id === id); if (!at) continue;
            const { keyed } = await keysFor(unit); const paper = keyed.papers[at.form]; const from = at.score; const was = at.passed;
            const fresh = TestRules.mark(paper, at.answers || {}, { n: at.n, form: at.form, id: at.id, clientKey: at.clientKey });
            for (const q of fresh.pending) if (at.per[q] && at.per[q].pts != null) fresh.per[q].pts = at.per[q].pts;
            if (keyed.final) TestRules.finalizeFinal(fresh, paper, keyed.max, keyed.pass); else TestRules.finalize(fresh, paper, await loadPublic(unit), ((D.progress[lid] || {})[unit]) || {});
            Object.assign(at, { per: fresh.per, auto: fresh.auto, score: fresh.score, pct: fresh.pct, passed: fresh.passed, status: fresh.status, byObj: fresh.byObj, weak: fresh.weak, remed: fresh.remed });
            if (was && !at.passed && D.results[lid]) delete D.results[lid][unit];
            if (!was && at.passed) { D.results[lid] = D.results[lid] || {}; if (!D.results[lid][unit] && !keyed.final) D.results[lid][unit] = { pct: at.pct, at: new Date().toISOString(), stage: Number(unit.match(/^stage(\d+)/)[1]) }; }
            const r = { id, changed: from !== at.score || was !== at.passed, from, to: at.score, passed: at.passed }; log('regrade', id, r); save(); return { result: r, attempt: at }; } throw err('not_found'); },
          async regradeUnit(unit) { guard(); const ids = allAttempts().filter(x => x.unit === unit && x.at.status === 'final').map(x => x.at.id); const out = []; for (const id of ids) out.push((await this.regrade(id)).result);
            const changed = out.filter(x => x.changed); log('regrade_unit', unit, { attempts: out.length, changed: changed.length }); save(); return { attempts: out.length, changed: changed.length, results: changed }; },
          async setUnit(unit, hidden, note) { guard(); A().units[unit] = { hidden: !!hidden, note: note || null, updated_at: new Date().toISOString() }; log(hidden ? 'hide_unit' : 'show_unit', unit, { note }); save(); },
          async overrides(unit) { guard(); return Object.entries(A().overrides).filter(([, o]) => o.unit === unit).map(([question_id, o]) => ({ question_id, ...o })); },
          async papers(unit) { guard(); const { raw } = await keysFor(unit); const ov = {}; Object.entries(A().overrides).forEach(([id, o]) => { if (o.unit === unit) ov[id] = { hidden: o.hidden, patch: o.key_patch }; }); return { unit, final: !!raw.final, papers: raw.papers, overrides: ov }; },
          async saveQuestion(qid, unit, isTest, hidden, pub, key) { guard(); if (isTest && pub && ['answer', 'model', 'rubric', 'accept', 'expr'].some(k => k in pub)) throw err('answers_in_public');
            A().overrides[qid] = { unit, is_test: !!isTest, hidden: !!hidden, public_patch: pub || null, key_patch: key || null, updated_at: new Date().toISOString() }; log('edit_question', qid, { unit, hidden: !!hidden, edited: !!key }); save(); },
          async resetQuestion(qid) { guard(); delete A().overrides[qid]; log('reset_question', qid); save(); },
          async announce(title, body, audience, level) { guard(); const x = { id: Date.now(), title, body: body || '', audience: audience || 'all', level: level || 'info', active: true, created_at: new Date().toISOString() }; A().ann.unshift(x); log('announce', String(x.id), { title, audience }); save(); return x.id; },
          async setAnnouncement(id, active) { guard(); const x = A().ann.find(y => y.id === id); if (x) x.active = !!active; log(active ? 'announcement_on' : 'announcement_off', String(id)); save(); },
          async allAnnouncements() { guard(); return A().ann.slice(); },
          async settings() { guard(); return { ...A().settings }; },
          async setSetting(name, value) { guard(); if (name !== 'mock_payments' || !['on', 'off'].includes(value)) throw err('setting'); A().settings[name] = value; log('setting', name, { value }); save(); },
          async audit() { guard(); return A().audit.slice(); },
          async errors() { guard(); return (D.errors || []).slice().reverse(); },
          async confirmPayment(id, stages, amount, term) { guard(); const T = term === '12m' ? '12m' : '6m', end = new Date(); end.setMonth(end.getMonth() + (T === '12m' ? 12 : 6)); const acc = Object.values(D.accounts).find(x => x.reports.some(y => y.id === id)), r = acc && acc.reports.find(y => y.id === id);
            if (!r || r.kind !== 'billing' || !r.learnerId) throw err('not_found'); if (r.status !== 'open') throw err('already_handled');
            D.enrol = D.enrol || {}; const l = (D.enrol[r.learnerId] = D.enrol[r.learnerId] || []);
            stages.forEach(g => { const e0 = l.find(x => x.stage === g); if (e0) Object.assign(e0, { status: 'active', method: 'bank', amount, term: T, expires_at: end.toISOString() }); else l.push({ stage: g, method: 'bank', amount, status: 'active', created_at: new Date().toISOString(), term: T, expires_at: end.toISOString() }); });
            r.status = 'fixed'; log('confirm_payment', r.learnerId, { report: id, stages, amount }); save(); return { learner: r.learnerId, stages }; },
          async setReport(id, status) { guard(); for (const x of Object.values(D.accounts)) { const r = x.reports.find(y => y.id === id); if (r) r.status = status; } log('report_status', String(id), { status }); save(); }
        };
      })(),
      /* tester tools (demo only) */
      demo: { setRole(r) { const a = need(); a.profile.role = r; save(); }, reset() { try { localStorage.removeItem(KEY); } catch (e) { } D = { accounts: {}, session: null, progress: {}, attempts: {}, results: {}, certs: {}, events: [] }; },
        simulateOtherUnits(lid, pct) { const g = (window.Core && Core.STAGE) || 7, cur = window.Core && Core.UNIT, n0 = (window.Core && Core.unitCount()) || 14; D.results[lid] = D.results[lid] || {}; for (let n = 1; n <= n0; n++) { const u = `stage${g}-unit` + String(n).padStart(2, '0'); if (u !== cur && !D.results[lid][u]) D.results[lid][u] = { pct, at: new Date().toISOString(), stage: g, simulated: true }; } save(); },
        outbox() { return (D.outbox || []).slice(); },
        simulateFinal(lid, pct) { const fu = `stage${(window.Core && Core.STAGE) || 7}-final`; const l = ((D.attempts[lid] = D.attempts[lid] || {})[fu] = D.attempts[lid][fu] || []); if (!l.some(x => x.passed)) l.push({ id: uuid(), n: l.length + 1, form: '10', ts: Date.now(), status: 'final', passed: true, score: pct / 2, pct, per: {}, auto: pct / 2, pending: [], byObj: {}, simulated: true }); save(); },
        simulateXp(lid, n) { const xu = `stage${(window.Core && Core.STAGE) || 7}-unit02`; const p = ((D.progress[lid] = D.progress[lid] || {})[xu] = D.progress[lid][xu] || {}); p.items = p.items || {}; for (let i = 0; i < n; i++) p.items['sim' + i] = { done: true, ok: true, score: 1, tries: 1, sim: true }; save(); },
        resetLearner(lid) { mine(lid); delete D.progress[lid]; delete D.attempts[lid]; delete D.results[lid]; delete D.certs[lid]; save(); },
        clearSimulated(lid) { for (const [u, r] of Object.entries(D.results[lid] || {})) if (r.simulated) delete D.results[lid][u]; save(); } }
    };
  }

  /* ===================== LIVE (Supabase + Vercel) ===================== */
  function LiveBackend() {
    const URL_ = CFG.supabaseUrl.replace(/\/$/, ''), ANON = CFG.supabaseAnonKey, SKEY = 'atomic.session';
    let S; try { S = JSON.parse(localStorage.getItem(SKEY)); } catch (e) { S = null; }
    const keep = s => { S = s; try { if (s) localStorage.setItem(SKEY, JSON.stringify(s)); else localStorage.removeItem(SKEY); } catch (e) { } };
    async function auth(path, body) {
      const r = await fetch(`${URL_}/auth/v1/${path}`, { method: 'POST', headers: { apikey: ANON, 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
      const j = await r.json().catch(() => ({})); if (!r.ok) throw err(((j.weak_password || {}).reasons || []).includes('pwned') ? 'pwned_password' : (j.error_code || j.error || 'auth_failed'), { status: r.status, detail: j.msg || j.error_description }); return j;
    }
    const sessionFrom = j => ({ access_token: j.access_token, refresh_token: j.refresh_token, expires_at: Date.now() + (j.expires_in || 3600) * 1000 - 60000, user: j.user });
    const refused = e => e.status >= 400 && e.status < 500 && e.status !== 429;   // the server itself says no. No answer, a server that is down or too busy signs nobody out: the login stays and the next call tries again (SESSION-NET-01)
    async function token() {
      if (!S) throw err('sign_in');
      if (Date.now() > S.expires_at) { try { keep(sessionFrom(await auth('token?grant_type=refresh_token', { refresh_token: S.refresh_token }))); } catch (e) { if (!refused(e)) throw e; keep(null); throw err('sign_in'); } }
      return S.access_token;
    }
    async function rest(path, { method = 'GET', body, prefer } = {}) {
      const h = { apikey: ANON, Authorization: `Bearer ${await token()}`, 'Content-Type': 'application/json' }; if (prefer) h.Prefer = prefer;
      const b = body == null ? undefined : JSON.stringify(body);   // keepalive: a save sent as the page closes still arrives (browsers allow it up to 64 KB)
      const r = await fetch(`${URL_}/rest/v1/${path}`, { method, headers: h, body: b, keepalive: !!b && b.length < 60000 });
      const t = await r.text(); if (!r.ok) { const m = (/"message"\s*:\s*"([^"\\]+)"/.exec(t) || [])[1] || ''; throw err(/^[a-z_]+$/.test(m) ? m : 'db', { status: r.status, detail: m || t.slice(0, 200) }); }   // raise exception 'bad_due': the page has a sentence for it, the person saw the whole answer of the database (DB-WORD-01)
      return t ? JSON.parse(t) : null;
    }
    const rpc = (fn, args) => rest(`rpc/${fn}`, { method: 'POST', body: args || {} });
    const anonRpc = async (fn, args) => { const r = await fetch(`${URL_}/rest/v1/rpc/${fn}`, { method: 'POST', headers: { apikey: ANON, Authorization: `Bearer ${ANON}`, 'Content-Type': 'application/json' }, body: JSON.stringify(args) }); if (!r.ok) throw err('db', { status: r.status }); return r.json(); };
    const AUD = {};
    async function api(path, { method = 'GET', body } = {}) {
      const r = await fetch(`${CFG.apiBase || '/api'}/${path}`, { method, headers: { Authorization: `Bearer ${await token()}`, 'Content-Type': 'application/json' }, body: body == null ? undefined : JSON.stringify(body) });
      const j = await r.json().catch(() => ({})); if (!r.ok) throw err(j.error || 'server', j); return j;
    }
    const uid = () => S && S.user && S.user.id;
    async function family(body, signedIn) {
      const r = await fetch(CFG.signupUrl || `${CFG.apiBase || '/api'}/signup`, { method: 'POST', headers: { 'Content-Type': 'application/json', ...(signedIn ? { Authorization: `Bearer ${await token()}` } : {}) }, body: JSON.stringify(body) });
      const j = await r.json().catch(() => ({})); if (!r.ok) throw err(j.error || 'signup_failed'); return j;
    }
    async function orgFn(action, b) {   // supabase/functions/org: logins for schools
      const r = await fetch(`${URL_}/functions/v1/org`, { method: 'POST', headers: { Authorization: `Bearer ${await token()}`, apikey: ANON, 'Content-Type': 'application/json' }, body: JSON.stringify({ action, ...b }) });
      const j = await r.json().catch(() => ({})); if (!r.ok) throw err(j.error || 'server', j); return j;   // 207: some logins made, j.error names the stop
    }
    let profileCache = null;
    return { cardPending, async accessToken() { try { return await token(); } catch (e) { return null; } },
      mode: 'live', label: '',
      org: {
        me: () => rpc('org_me'),
        cls: id => rpc('org_class', { p_class: Number(id) }),
        work: id => rpc('org_class_work', { p_class: Number(id) }),
        setHomework: (cid, course, unit, due, note) => rpc('org_set_homework', { p_class: Number(cid), p_course: Number(course), p_unit: Number(unit), p_due: due, p_note: note || null }),
        setTest: (cid, course, unit, due, title, qids) => rpc('org_set_test', { p_class: Number(cid), p_course: Number(course), p_unit: Number(unit), p_due: due, p_title: title, p_qids: qids }),
        deleteHomework: id => rpc('org_delete_homework', { p_id: Number(id) }),
        saveClass: c => rpc('org_save_class', { p_id: c.id || null, p_name: c.name, p_stage: Number(c.stage), p_teacher: c.teacherId || null }),
        move: (lid, cid) => rpc('org_move_student', { p_learner: lid, p_class: Number(cid) }),
        addStudents: (cid, names, consent, ai) => orgFn('add_students', { class_id: Number(cid), names, consent, ai, version: LEGAL }),
        addTeacher: email => orgFn('add_teacher', { email }),
        resetPassword: lid => orgFn('reset_password', { learner_id: lid }),
        remove: lid => orgFn('remove_student', { learner_id: lid }),
        async request(f) { const r = await fetch(`${URL_}/rest/v1/rpc/org_request`, { method: 'POST', headers: { apikey: ANON, Authorization: `Bearer ${ANON}`, 'Content-Type': 'application/json' },
          body: JSON.stringify({ p_org: f.org, p_kind: f.kind, p_name: f.name, p_email: f.email, p_phone: f.phone || null, p_seats: Number(f.seats) || null, p_message: f.message || null }) }); if (!r.ok) throw err('bad_request'); }
      },
      async me() { if (!S) return null; try { await token(); const p = await rest(`profiles?id=eq.${uid()}`); profileCache = p[0]; const md = S.user.user_metadata || {}; return { user: { id: uid(), email: S.user.email, login: short(S.user.email), mailbox: (S.user.app_metadata || {}).contact || S.user.email, name: md.full_name || md.name || '' }, profile: p[0] }; } catch (e) { if (S && !refused(e)) throw e; return null; } },   // not "nobody" while the network is away: the page would stand there as for a visitor (SESSION-NET-01)
      // sign-up and the family's permissions (api/signup.js); reading them and switching one off go straight to the database
      signupCode: (email, ask) => family({ action: 'code', email, ...ask }),   // ask: { use: 'child', child, name } for the letter to the parent of a child who signs up alone
      signupCheck: (email, code, use) => family({ action: 'check', email: use === 'reset' ? loginEmail(email) : email, code, use }),   // use: 'reset' for a forgotten password
      familyConfirm: f => family({ action: 'confirm', version: LEGAL, ...f }, true),
      askChoice: (lid, kind, code) => family({ action: 'choose', learner: lid, kind, code, version: LEGAL }, true),
      async choices(lid) { return rest(`consents?learner_id=eq.${lid}&order=id.desc&select=id,kind,given,actor,who,method,version,at`); },
      async setChoice(lid, kind, given, email) { try { await rpc('set_choice', { p_learner: lid, p_kind: kind, p_given: given, p_version: LEGAL, p_email: email || null }); } catch (e) { throw err((/parent_first|bad_parent_email/.exec(e.detail || '') || ['db'])[0], { detail: e.detail }); } },
      async childSays(lid, yes) { return rpc('child_says', { p_learner: lid, p_yes: yes, p_version: LEGAL }); },
      async turned16(lid, on) { await rpc('turned_16', { p_learner: lid, p_on: on, p_version: LEGAL }); },
      async orders(lid) { return rpc('my_orders', { p_learner: lid }); },
      async signUp(form) { // the sign-up function creates the confirmed login + the student's profile, then we sign in
        const { login } = await family({ version: LEGAL, ...form });   // login: the name a further child of the family logs in with
        keep(sessionFrom(await auth('token?grant_type=password', { email: login ? login + HOME : form.email, password: form.password })));
        await this.claimDevice();   // Core.boot reads the account after it: asked here too, a pause of the network just now would call a sign-up that worked a failure (SESSION-NET-01)
        return { login };
      },
      async schools(country) { const r = await fetch(`${URL_}/rest/v1/schools?country=eq.${encodeURIComponent(country)}&select=id,name,kind,city&order=name.asc`, { headers: { apikey: ANON } }); return r.ok ? r.json() : []; },
      async signIn({ email, password }) { keep(sessionFrom(await auth('token?grant_type=password', { email: loginEmail(email), password }))); await this.claimDevice(); },
      // one device at a time: a fresh log-in removes the account's other sessions (learners only, see claim_device); device_ok is false once this one was removed
      async claimDevice() { try { await rpc('claim_device'); } catch (e) { } },
      async deviceOk() { if (!S) return true; try { return (await rpc('device_ok')) !== false; } catch (e) { return !(e && e.code === 'sign_in'); } },
      async signOut() { try { await fetch(`${URL_}/auth/v1/logout`, { method: 'POST', headers: { apikey: ANON, Authorization: `Bearer ${S && S.access_token}` } }); } catch (e) { } keep(null); },
      resetCode: email => family({ action: 'reset', email: loginEmail(email) }),   // forgotten password: the six digits, then a new password (api/signup.js)
      resetSave: f => family({ action: 'newpass', ...f, email: loginEmail(f.email) }),
      async verifyPassword(password) { try { await auth('token?grant_type=password', { email: S.user.email, password }); return true; } catch (e) { return false; } },
      async updateProfile(patch) { const r = await rest(`profiles?id=eq.${uid()}`, { method: 'PATCH', prefer: 'return=representation', body: patch });
        return r[0]; },
      async learners() { return rest(`learners?or=(user_id.eq.${uid()},parent_id.eq.${uid()})&order=created_at.asc`); },
      async updateLearner(id, patch) { const r = await rest(`learners?id=eq.${id}`, { method: 'PATCH', prefer: 'return=representation', body: patch }); return r[0]; },
      async removeLearner(id) { await rest(`learners?id=eq.${id}`, { method: 'DELETE' }); },
      async loadProgress(lid, unit) { const r = await rest(`progress?learner_id=eq.${lid}&unit=eq.${unit}&select=state`); return r[0] ? r[0].state : null; },
      async allDays(lid) { const r = await rest(`progress?learner_id=eq.${lid}&select=days:state->days`); return [].concat(...r.map(x => x.days || [])); },
      async allStates(lid) { const r = await rest(`progress?learner_id=eq.${lid}&select=unit,state`); return Object.fromEntries(r.filter(x => !/-final$/.test(x.unit)).map(x => [x.unit, x.state])); },
      async enrolments(lid) { return rest(`enrolments?learner_id=eq.${lid}&select=*`); },
      async checkAccess(lid) { return rpc('check_access', { p_learner: lid }); },
      // one-time purchase. Bank transfer through payOS, or CARD_PAY=dodo for a card: their page takes the payment and their webhook opens the courses. Otherwise (test server): the test checkout, no money taken.
      async buyCourses(lid, stages, amount, term, via = CFG.cardPay, order) {
        if (via === 'dodo' || via === 'payos') {   // the app watches for the courses on the way back (?card=back)
          const r = await fetch(`${URL_}/functions/v1/${via}/checkout`, { method: 'POST', headers: { Authorization: `Bearer ${await token()}`, apikey: ANON, 'Content-Type': 'application/json' },
            body: JSON.stringify({ learner: lid, stages, term: term === '12m' ? '12m' : '6m', agree: order && order.version, total: order && order.total }) }).catch(() => null);
          const j = r ? await r.json().catch(() => ({})) : {};
          if (!r || !r.ok || !j.url) throw err(j.error || 'payments_unavailable');
          cardPending({ lid, stages, term: term === '12m' ? '12m' : '6m', order: j.order, at: Date.now() }); location.assign(j.url); return new Promise(() => { });   // the page leaves for the checkout
        }
        for (const k of stages) await this.enrol(lid, k, amount, term); return 'ok';
      },
      // how a payOS order stands (our server opens it when it is paid); '' = no answer just now
      async payCheck(order) { const r = await fetch(`${URL_}/functions/v1/payos/check`, { method: 'POST', headers: { apikey: ANON, 'Content-Type': 'application/json' }, body: JSON.stringify({ order }) }).catch(() => null);
        return (r && r.ok && (await r.json().catch(() => ({}))).status) || ''; },
      async isTester(lid) { const r = await rest(`testers?learner_id=eq.${lid}&select=learner_id`); return Array.isArray(r) && r.length > 0; },
      async enrol(lid, stage, amount, term) { try { return await rpc('enrol_stage', { p_learner: lid, p_stage: stage, p_amount: amount || null, p_term: term === '12m' ? '12m' : '6m' }); } catch (e) { throw err(/not open/.test(e.detail || '') ? 'payments_closed' : /stage locked/.test(e.detail || '') ? 'stage_locked' : 'enrol_failed', { detail: e.detail }); } },
      async startTest(b) { return api('start-test', { method: 'POST', body: b }); },
      async bestScores(lid) { const out = {}; for (const a of await rest(`attempts?learner_id=eq.${lid}&status=eq.final&select=unit,pct`)) if (a.pct != null) out[a.unit] = Math.max(out[a.unit] || 0, Number(a.pct)); return out; },
      // the links of the letters work without signing in
      async reportUnsubscribe(token, daily) { return anonRpc(daily ? 'report_daily_off' : 'report_unsubscribe', { p_token: token }); },
      async reportView(token) { return anonRpc('report_view', { p_token: token }); },
      async saveProgress(lid, unit, state) { await rest('progress?on_conflict=learner_id,unit', { method: 'POST', prefer: 'resolution=merge-duplicates', body: { learner_id: lid, unit, state, updated_at: new Date().toISOString() } }); },
      async allAttempts(lid) { return rest(`attempts?learner_id=eq.${lid}&select=unit,n,form,status,passed,remed&order=n.asc`); },
      async attempts(lid, unit) { const rows = await rest(`attempts?learner_id=eq.${lid}&unit=eq.${unit}&order=n.asc`);
        return rows.map(r => ({ id: r.id, n: r.n, form: r.form, ts: Date.parse(r.created_at), answers: r.answers, per: r.per, auto: Number(r.auto), pending: Object.keys(r.per).filter(k => r.per[k].teacher), status: r.status, score: r.score == null ? null : Number(r.score), pct: r.pct == null ? null : Number(r.pct), passed: r.passed, byObj: r.by_obj, weak: r.weak || [], remed: r.remed || [], duration: r.duration_s, overtime: !!r.overtime, leaves: Number(r.leaves || 0), autoSubmitted: !!r.auto_submitted })); },
      async submitTest(b) { return api('submit-test', { method: 'POST', body: b }); },
      async aiMark(b) { return api('ai-mark', { method: 'POST', body: b }); },
      // the tutor function also checks a photo of working (1-year plan) and AI-marks explain answers the keywords missed
      async working(b) { return this.tutor(Object.assign({ action: 'working' }, b)); },
      async explainMark(b) { return this.tutor(Object.assign({ action: 'explain' }, b)); },
      async speak(b) { try { return await api('speak', { method: 'POST', body: b }); } catch (e) { return { via: 'none' }; } },
      async paper(action, b) {
        // the list (open to visitors) and the leaderboard are database functions; everything with keys goes through the `paper` function
        if (action === 'list') { const r = await fetch(`${URL_}/rest/v1/rpc/pc_list`, { method: 'POST', headers: { apikey: ANON, Authorization: `Bearer ${ANON}`, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_stage: Number(b.stage) }) });
          if (!r.ok) throw err('server'); return { papers: await r.json() }; }
        if (action === 'board') return { board: await rpc('pc_board_mine', { p_paper: b.id, p_learner: b.learnerId }) };
        const r = await fetch(`${URL_}/functions/v1/paper`, { method: 'POST', headers: { Authorization: `Bearer ${await token()}`, apikey: ANON, 'Content-Type': 'application/json' }, body: JSON.stringify({ action, ...(b || {}) }) });
        const j = await r.json().catch(() => ({})); if (!r.ok) throw err(j.error || 'server', j); return j; },
      async tutor(b) { try { const r = await fetch(`${CFG.supabaseUrl}/functions/v1/tutor`, { method: 'POST', headers: { Authorization: `Bearer ${await token()}`, apikey: CFG.supabaseAnonKey || '', 'Content-Type': 'application/json' }, body: JSON.stringify(b) });
        return r.ok ? await r.json() : { via: 'none', reason: r.status === 401 ? 'sign_in' : 'server' }; } catch (e) { return { via: 'none', reason: 'server' }; } },
      // licensed audio: only for signed-in users, fetched with the login token and played from memory (never a public URL)
      async audioUrl(f) { AUD[f] = AUD[f] || (async () => { const r = await fetch(`${CFG.apiBase || '/api'}/audio?f=${encodeURIComponent(f)}`, { headers: { Authorization: `Bearer ${await token()}` } });
        if (!r.ok) throw new Error('audio ' + r.status); return URL.createObjectURL(await r.blob()); })().catch(e => { delete AUD[f]; throw e; }); return AUD[f]; },   // a failure is not kept: the next press asks again
      async challenge(b) { return api('challenge', { method: 'POST', body: b }); },
      async markingQueue() { return (await api('marking')).queue; },
      async markAttempt(attemptId, grades) { return (await api('marking', { method: 'POST', body: { attemptId, grades } })).attempt; },
      async leaderboard(stage = 7) { return rpc('leaderboard', { p_stage: stage }); },
      async myHomework(lid) { return rpc('my_homework', { p_learner: lid }); },
      async pushSave(lid, endpoint, p256dh, auth) { return rpc('push_save', { p_learner: lid, p_endpoint: endpoint, p_p256dh: p256dh, p_auth: auth }); },
      async pushRemove(endpoint) { return rpc('push_remove', { p_endpoint: endpoint }); },
      async friendCode(lid) { return rpc('friend_code', { p_learner: lid }); },
      async friendAdd(lid, code) { return rpc('friend_add', { p_learner: lid, p_code: code }); },
      async friendRemove(lid, fid) { return rpc('friend_remove', { p_learner: lid, p_friend: fid }); },
      async friendList(lid) { return rpc('friend_list', { p_learner: lid }); },
      async unitResults(lid) { const r = await rest(`unit_results?learner_id=eq.${lid}`); return Object.fromEntries(r.map(x => [x.unit, { pct: Number(x.first_pass_pct), at: x.first_pass_at, stage: x.stage }])); },
      async issueCertificate(lid, units, stage = 7) { const code = await rpc('issue_certificate', { p_learner: lid, p_stage: stage }); return this.certificate(lid, stage).then(c => c || { code }); },
      async certificate(lid, stage = 7) { const r = await rest(`certificates?learner_id=eq.${lid}&stage=eq.${stage}`); return r[0] ? { code: r[0].code, name: r[0].name_on_certificate, date: r[0].issued_at.slice(0, 10) } : null; },
      async verifyCertificate(code) { const r = await fetch(`${URL_}/rest/v1/rpc/verify_certificate`, { method: 'POST', headers: { apikey: ANON, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_code: code }) }); const j = await r.json(); return j && j[0] ? j[0] : null; },
      async subscription() { const r = await rest(`subscriptions?parent_id=eq.${uid()}&order=updated_at.desc&limit=1`); const s = r[0];
        const active = !!(s && ['trialing', 'active', 'past_due'].includes(s.status) && (!s.current_period_end || Date.parse(s.current_period_end) > Date.now())); return { active, ...(s || { status: 'none' }) }; },
      async consents() { return rest(`consents?parent_id=eq.${uid()}&order=at.desc`); },
      async exportData() { return api('account?export=1'); },
      async deleteAccount(confirm) { const r = await api('account', { method: 'POST', body: { confirm } }); keep(null); return r; },
      async report(r) { return (await rest('reports', { method: 'POST', prefer: 'return=representation', body: { reporter_id: uid(), learner_id: r.learnerId || null, unit: r.unit || null, question_id: r.questionId || null, kind: r.kind, message: r.message } }))[0]; },
      async reports() { return rest('reports?order=created_at.desc&limit=100'); },
      async setReportStatus(id, status) { await rest(`reports?id=eq.${id}`, { method: 'PATCH', body: { status } }); },
      async notifications() { if (!S) return []; return rest(`notifications?parent_id=eq.${uid()}&order=created_at.desc&limit=30`); },
      async markNotificationsRead() { await rest(`notifications?parent_id=eq.${uid()}&read_at=is.null`, { method: 'PATCH', body: { read_at: new Date().toISOString() } }); },
      track(name, props, essential = true) { if (!S) return; if (!essential && !(profileCache && profileCache.product_analytics)) return;
        rest('events', { method: 'POST', body: { learner_id: props && props.learner || null, parent_id: uid(), name, props, essential } }).catch(() => { }); },
      async itemStats(unit) { return rpc('item_stats', { p_unit: unit }); },
      async videoStats() { return []; },
      logError(e) { const h = { apikey: ANON, 'Content-Type': 'application/json', Authorization: `Bearer ${S && Date.now() < S.expires_at ? S.access_token : ANON}` };
        fetch(`${URL_}/rest/v1/rpc/log_client_error`, { method: 'POST', headers: h, body: JSON.stringify({ p_msg: e.msg, p_src: e.src || null, p_line: e.line || null, p_route: e.route || null, p_ua: e.ua || null, p_release: e.release || null }) }).catch(() => { }); },
      async contentOverrides(unit) { const r = await fetch(`${URL_}/rest/v1/rpc/content_overrides`, { method: 'POST', headers: { apikey: ANON, 'Content-Type': 'application/json', ...(S ? { Authorization: `Bearer ${S.access_token}` } : {}) }, body: JSON.stringify({ p_unit: unit }) }); return r.ok ? r.json() : []; },
      async unitSettings() { const r = await fetch(`${URL_}/rest/v1/unit_settings?select=unit,hidden,note`, { headers: { apikey: ANON } }); return r.ok ? r.json() : []; },
      async announcements() { const r = await fetch(`${URL_}/rest/v1/announcements?active=eq.true&order=created_at.desc&limit=5`, { headers: { apikey: ANON } }); return r.ok ? r.json() : []; },
      async roadmap() { const r = await fetch(`${URL_}/rest/v1/roadmap?published=eq.true&order=sort.asc`, { headers: { apikey: ANON } }); return r.ok ? r.json() : []; },
      // past papers: PDFs in the private 'papers' bucket, writing in paper_attempts
      papers: (() => {
        const auth = async () => ({ apikey: ANON, Authorization: `Bearer ${await token()}` });
        const up = async (id, f, name) => { const p = `${id}/${name}`; const r = await fetch(`${URL_}/storage/v1/object/papers/${p}`, { method: 'POST', headers: { ...(await auth()), 'Content-Type': 'application/pdf' }, body: f }); if (!r.ok) throw err('upload', { status: r.status }); return p; };
        return {
          list: () => rest('papers?select=id,title,code,minutes,total,questions,visibility,created_at&order=created_at.desc'),
          get: async id => (await rest(`papers?id=eq.${id}`))[0],
          async create(meta, qf, mf) { const id = crypto.randomUUID(); const file = await up(id, qf, 'paper.pdf'); const ms_file = mf ? await up(id, mf, 'ms.pdf') : null; await rest('papers', { method: 'POST', body: { id, ...meta, file, ms_file } }); return id; },
          async remove(p) { await rest(`papers?id=eq.${p.id}`, { method: 'DELETE' }); await fetch(`${URL_}/storage/v1/object/papers`, { method: 'DELETE', headers: { ...(await auth()), 'Content-Type': 'application/json' }, body: JSON.stringify({ prefixes: [p.file, p.ms_file].filter(Boolean) }) }).catch(() => { }); },
          async pdf(path) { const r = await fetch(`${URL_}/storage/v1/object/authenticated/papers/${path}`, { headers: await auth() }); if (!r.ok) throw err('db', { status: r.status }); return r.arrayBuffer(); },
          async mine(pid) { return (await rest(`paper_attempts?paper_id=eq.${pid}&user_id=eq.${uid()}`))[0] || (await rest('paper_attempts', { method: 'POST', body: { paper_id: pid }, prefer: 'return=representation' }))[0]; },
          save: (id, strokes) => rest(`paper_attempts?id=eq.${id}`, { method: 'PATCH', body: { strokes } }),
          submit: (id, strokes) => rest(`paper_attempts?id=eq.${id}`, { method: 'PATCH', body: { strokes, status: 'submitted', submitted_at: new Date().toISOString() } }),
          answers: pid => rpc('paper_answers', { p_paper: pid }),
          attempt: async id => (await rest(`paper_attempts?id=eq.${id}`))[0],
          mark: (id, marks, feedback) => rpc('paper_mark', { p_id: id, p_marks: marks, p_feedback: feedback })
        };
      })(),
      admin: {
        overview: () => rpc('admin_overview'),
        errors: () => rpc('admin_client_errors', { p_limit: 300 }),
        users: (q = '', limit = 50, offset = 0) => rpc('admin_users', { p_q: q, p_limit: limit, p_offset: offset }),
        user: id => rpc('admin_user', { p_id: id }),
        learners: (q = '') => rpc('admin_learners', { p_q: q, p_limit: 300 }),
        setRole: (id, role) => rpc('admin_set_role', { p_user: id, p_role: role }),
        setDisabled: (id, on) => rpc('admin_set_disabled', { p_user: id, p_on: !!on }),
        setTester: (lid, on) => rpc('admin_set_tester', { p_learner: lid, p_on: !!on }),
        setEnrolment: (lid, stage, on) => rpc('admin_set_enrolment', { p_learner: lid, p_stage: stage, p_on: !!on }),
        roadmap: () => rest('roadmap?order=sort.asc'),
        saveRoadmap: x => rpc('admin_roadmap_save', { p_id: x.id || null, p_title: x.title, p_body: x.body || '', p_status: x.status || 'planned', p_target: x.target || '', p_tag: x.tag || '', p_sort: Number(x.sort) || 0, p_published: x.published !== false }),
        deleteRoadmap: id => rpc('admin_roadmap_delete', { p_id: id }),
        setLearnerStage: (lid, stage) => rpc('admin_set_learner_stage', { p_learner: lid, p_stage: stage }),
        resetProgress: (lid, unit) => rpc('admin_reset_progress', { p_learner: lid, p_unit: unit }),
        attempts: (unit = '', status = '') => rpc('admin_attempts', { p_unit: unit, p_status: status, p_limit: 300 }),
        voidAttempt: id => rpc('admin_void_attempt', { p_attempt: id }),
        regrade: id => api('admin', { method: 'POST', body: { action: 'regrade', attemptId: id } }),
        regradeUnit: unit => api('admin', { method: 'POST', body: { action: 'regrade_unit', unit } }),
        setUnit: (unit, hidden, note) => rpc('admin_set_unit', { p_unit: unit, p_hidden: !!hidden, p_note: note || null }),
        overrides: unit => rpc('admin_overrides', { p_unit: unit }),
        papers: unit => api('admin?unit=' + encodeURIComponent(unit)),
        async saveQuestion(qid, unit, isTest, hidden, pub, key) { await rpc('admin_save_question', { p_qid: qid, p_unit: unit, p_is_test: !!isTest, p_hidden: !!hidden, p_public: pub || null, p_key: key || null }); try { await api('admin', { method: 'POST', body: { action: 'refresh', unit } }); } catch (e) { } },
        async resetQuestion(qid, unit) { await rpc('admin_reset_question', { p_qid: qid }); try { await api('admin', { method: 'POST', body: { action: 'refresh', unit } }); } catch (e) { } },
        announce: (title, body, audience, level) => rpc('admin_announce', { p_title: title, p_body: body || '', p_audience: audience || 'all', p_level: level || 'info' }),
        setAnnouncement: (id, active) => rpc('admin_set_announcement', { p_id: id, p_active: !!active }),
        allAnnouncements: () => rest('announcements?order=created_at.desc&limit=50'),
        settings: () => rpc('admin_settings'),
        setSetting: (name, value) => rpc('admin_set_setting', { p_name: name, p_value: value }),
        audit: () => rpc('admin_audit_log', { p_limit: 300 }),
        confirmPayment: (id, stages, amount, term) => rpc('admin_confirm_payment', { p_report: id, p_stages: stages, p_amount: amount, p_term: term === '12m' ? '12m' : '6m' }),
        setReport: (id, status) => rpc('admin_set_report', { p_id: id, p_status: status }),
        orgs: () => rpc('admin_orgs'),
        orgCreate: b => orgFn('create_org', b),
        orgSave: x => rpc('admin_org_save', { p_id: x.id, p_name: x.name, p_kind: x.kind, p_seats: Number(x.seats), p_term: x.term, p_subjects: x.subjects, p_expires: x.expires_at, p_status: x.status, p_note: x.note || null }),
        orgRequests: () => rpc('admin_org_requests'),
        orgRequestDone: id => rpc('admin_org_request_done', { p_id: id })
      },
      demo: null
    };
  }

  window.Backend = CFG.mode === 'live' && CFG.supabaseUrl ? LiveBackend() : DemoBackend();
  // page errors are reported (at most 10 per page view) so the team can see problems learners meet
  (function () {
    let n = 0; const seen = new Set();
    const send = (msg, src, line) => { msg = String(msg || '').slice(0, 500); if (!msg || n >= 10 || seen.has(msg)) return; seen.add(msg); n++;
      try { window.Backend.logError({ msg, src: src ? String(src).replace(location.origin, '') : null, line: line || null, route: location.hash.slice(0, 120), ua: navigator.userAgent.slice(0, 200), release: CFG.release || null }); } catch (e) { /* never break the page */ } };
    window.addEventListener('error', e => { if (e && e.message) send(e.message, e.filename, e.lineno); });
    window.addEventListener('unhandledrejection', e => { const r = e && e.reason; if (r && (r.code === 'sign_in' || r.name === 'AbortError')) return; send('Unhandled: ' + ((r && (r.message || r.code)) || String(r)), null, null); });
  })();
})();
