/* Camday — admin console (#admin). Role 'admin' only; every change goes through Backend.admin and is written to the audit log.
   Tabs: Overview · Users · Content · Exams · Reports · Announcements · Settings · Audit log. */
(function () {
  const { el } = QE;
  const COURSES = [[1, 'Science Stage 1 (Primary)'], [2, 'Science Stage 2 (Primary)'], [3, 'Science Stage 3 (Primary)'], [4, 'Science Stage 4 (Primary)'], [5, 'Science Stage 5 (Primary)'], [6, 'Science Stage 6 (Primary)'], [7, 'Science Stage 7'], [8, 'Science Stage 8'], [9, 'Science Stage 9'], [11, 'Mathematics Stage 1 (Primary)'], [12, 'Mathematics Stage 2 (Primary)'], [13, 'Mathematics Stage 3 (Primary)'], [14, 'Mathematics Stage 4 (Primary)'], [15, 'Mathematics Stage 5 (Primary)'], [16, 'Mathematics Stage 6 (Primary)'], [17, 'Mathematics Stage 7'], [18, 'Mathematics Stage 8'], [19, 'Mathematics Stage 9'], [21, 'English Stage 1 (Primary)'], [22, 'English Stage 2 (Primary)'], [23, 'English Stage 3 (Primary)'], [24, 'English Stage 4 (Primary)'], [25, 'English Stage 5 (Primary)'], [26, 'English Stage 6 (Primary)'], [27, 'English Stage 7'], [28, 'English Stage 8'], [29, 'English Stage 9']];
  const courseName = g => (COURSES.find(c => c[0] === g) || [0, 'Stage ' + g])[1];
  const unitCourse = u => Number((String(u).match(/^stage(\d+)/) || [0, 0])[1]);
  const unitLabel = u => { const g = unitCourse(u), m = String(u).match(/-(unit(\d+)|final|cp)$/); return `${courseName(g)} · ${m ? (m[2] ? 'Unit ' + Number(m[2]) : m[1] === 'final' ? 'End-of-year exam' : 'Checkpoint') : u}`; };
  const day = t => (t ? new Date(t).toLocaleString('en-GB', { day: '2-digit', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' }) : '—');
  const num = v => (v == null ? '—' : String(+(+v).toFixed(2)));
  const short = g => (g >= 20 ? 'E' + (g - 20) : g >= 10 ? 'M' + (g - 10) : 'S' + g);
  const subj = k => (Number(k) >= 20 ? 'English' : Number(k) >= 10 ? 'Maths' : 'Science');
  // a learner's progress in one course, the same sums as Core.courseProgress: lessons finished, practice questions done, Unit Tests passed; 70 % + 70 % = ready for a new stage
  const IX = {};
  async function courseStats(g, prog, passed) {
    const ix = await (IX[g] = IX[g] || fetch(`content/stage${g}.json`).then(r => (r.ok ? r.json() : { units: [] })).catch(() => ({ units: [] })));
    let secs = 0, vd = 0, qs = 0, qd = 0, pass = 0, last = null; const units = (ix.units || []).filter(u => u.ready !== false);
    for (const u of units) { const key = `stage${g}-unit${String(u.n).padStart(2, '0')}`, p = prog.find(x => x.unit === key) || {};
      secs += (u.sections || []).length; vd += Math.min(p.videos || 0, (u.sections || []).length); qs += u.qs || 0; qd += Math.min(u.qs || 0, p.counted || 0); if (passed.includes(key)) pass++; if (p.updated_at && (!last || p.updated_at > last)) last = p.updated_at; }
    const pc = (a, b) => (b ? Math.min(100, Math.round(a / b * 100)) : 0), P = TestRules.moveOn(qd, qs), T = TestRules.moveOn(pass, units.length);
    return { g, lessons: pc(vd, secs), practice: P.pct, qd, qs, passed: pass, units: units.length, tests: T.pct, ready: P.ok && T.ok, last };
  }
  const bar = v => el('span', { class: 'adpct', title: v + '%' }, el('i', {}, el('u', { style: `width:${v}%` })), el('b', {}, v + '%'));
  const placementLine = prog => { const p = (prog.find(x => x.unit === 'placement') || {}).placement; if (!p) return null;
    return el('p', { class: 'muted' }, `Placement quiz ${day(p.at)}: Stage ${p.quiz_stage || '?'} — `, Object.entries(p.results || {}).map(([k, r]) => `${subj(k)} ${r.pct}%${+k > 20 && !(p.v > 1) ? ' (older quiz, not used)' : (r.skills || []).some(x => x.off) ? ' (a skill was not checked)' : ''}`).join(' · ') || 'no answers', p.chose_stage ? ` · chose Stage ${p.chose_stage}` : ''); };
  const A = { drafts: {}, show: 60, tab: 'overview', userQ: '', userId: null, course: 19, unit: '', qFilter: '', pool: 'all', examCourse: 19, examUnit: '', examStatus: '' };

  window.AtomicAdmin = function (H) {
    const { modal, toast, errText, wrong, $main, render, stay } = H;
    const B = () => Backend.admin;
    const busy = async (fn, ok) => { try { const r = await fn(); if (ok) toast(ok); return r; } catch (e) { console.error(e); toast(errText(e)); throw e; } };
    const once = f => async ev => { const b = ev.currentTarget; b.disabled = true; try { await f(); } catch (e) { } b.disabled = false; };   // busy() has told what went wrong; a second press sent the announcement twice
    const oops = (e, again) => el('div', { class: 'banner adv', role: 'alert' }, errText(e), ' ', el('button', { class: 'btn small', type: 'button', onclick: () => again() }, 'Try again'));
    // a search that is under way or has failed says so in the place of its list
    const seek = (out, load) => async () => { out.replaceChildren(el('p', { class: 'muted', role: 'status' }, 'Loading…')); try { await load(); } catch (e) { console.error(e); out.replaceChildren(oops(e, seek(out, load))); } };
    const remarked = r => toast(`${r.attempts} attempt(s) checked, ${r.changed} changed` + (r.kept ? `. ${r.kept} mark(s) stayed, because the words of their question have changed. To give marks for a wrong key: put back the old words, save the right key, mark again, then save the new words.` : ''));
    const table = (head, rows, cls) => QE.wide(el('table', { class: 'grid admintable ' + (cls || '') }, el('tr', {}, ...head.map(h => el('th', {}, h))), ...rows));   // the first column stays in sight when the table slides; who1: it holds people, who2: the second one does (the first is a date), who0: none
    const tag = (t, kind) => el('span', { class: 'tag ' + (kind || '') }, t);
    const stat = (big, small, href) => el(href ? 'a' : 'div', { class: 'card adstat', href: href || null }, el('b', {}, String(big)), el('small', {}, small));

    async function view() {
      const m = $main(); const me = Core.S.me;
      if (!me || me.profile.role !== 'admin') {
        m.append(el('section', { class: 'card narrow' }, el('h1', {}, 'Admin console'), el('p', {}, 'This area is for Camday administrators.'),
          Backend.demo ? el('button', { class: 'btn small', type: 'button', id: 'becomeAdmin', onclick: () => { Backend.demo.setRole('admin'); Core.S.me.profile.role = 'admin'; render(); } }, 'Make this preview account an administrator') : null));
        return;
      }
      const tabs = [['overview', 'Overview'], ['learners', 'Learners'], ['users', 'Users'], ['content', 'Content'], ['exams', 'Exams'], ['reports', 'Reports'], ['schools', 'Schools'], ['news', 'News & roadmap'], ['settings', 'Settings'], ['errors', 'Page errors'], ['sounds', 'Sounds'], ['audit', 'Audit log']];
      m.append(el('div', { class: 'adhead' }, el('div', {}, el('span', { class: 'eyebrow' }, 'CAMDAY'), el('h1', { style: 'margin:0' }, 'Admin console')),
        el('a', { class: 'btn small', href: '#staff' }, 'Marking queue →')),
        el('div', { class: 'btnrow adtabs', role: 'tablist' }, ...tabs.map(([k, t]) => el('button', { class: 'chip' + (A.tab === k ? ' on' : ''), type: 'button', role: 'tab', id: 'adTab-' + k, 'aria-selected': String(A.tab === k), onclick: () => { A.tab = k; render(); } }, t))));
      const box = el('div', { class: 'adbody', id: 'adBody' }); m.append(box);
      box.append(el('p', { class: 'muted' }, 'Loading…'));
      try { const f = { overview, learners, users, content, exams, reports, schools: () => window.CamdaySchool.adminTab(B()), news, settings, errors, sounds, audit }[A.tab]; const kids = await f(); box.innerHTML = ''; box.append(...[].concat(kids).filter(x => x != null)); }
      catch (e) { console.error(e); box.innerHTML = ''; box.append(oops(e, render)); }
    }

    /* ---------- overview ---------- */
    async function overview() {
      const [o, reps] = await Promise.all([B().overview(), Backend.reports().catch(() => [])]);
      const enr = o.enrolments || {}, roles = o.by_role || {}, waiting = (reps || []).filter(x => x.kind === 'billing' && x.status === 'open' && /^VietQR: /.test(x.message || '')).length;
      const maxD = Math.max(1, ...(o.signups_14d || []).map(d => d.n));
      return [
        waiting ? el('div', { class: 'banner adv', id: 'adPayWait', role: 'status' }, el('b', {}, `${waiting} bank transfer${waiting === 1 ? '' : 's'} waiting. `), 'Compare with the bank account, then open the course. ',
          el('button', { class: 'btn small primary', type: 'button', onclick: () => { A.tab = 'reports'; render(); } }, 'See them')) : null,
        el('div', { class: 'adstats' }, stat(o.accounts, `accounts · ${roles.student || 0} students · ${roles.parent || 0} parents · ${(roles.marker || 0) + (roles.admin || 0)} staff`, null),
          stat(o.learners, `learners · ${o.testers} testers`), stat(o.active_7d, `active learners (7 days) · ${o.active_30d} in 30 days`), stat(o.attempts_7d, `tests submitted (7 days) · ${o.attempts_total} total`),
          stat(o.pending_marking, 'waiting to be marked', '#staff'), stat(o.open_reports, 'open question reports'), stat(o.certificates, 'certificates issued'), stat(o.disabled, 'accounts switched off'),
          stat(o.overrides, 'questions edited or withdrawn'), stat(o.hidden_units, 'units hidden from learners')),
        el('section', { class: 'card' }, el('h3', { style: 'margin-top:0' }, 'Enrolments by course'),
          el('div', { class: 'adstats small' }, ...COURSES.map(([g, n]) => stat(enr[g] || 0, n)))),
        el('section', { class: 'card' }, el('h3', { style: 'margin-top:0' }, 'New accounts – last 14 days'),
          el('div', { class: 'adbars', role: 'img', 'aria-label': 'New accounts per day' }, ...(o.signups_14d || []).map(d => el('div', { class: 'adbar', title: `${d.day}: ${d.n}` }, el('b', {}, d.n ? String(d.n) : ''), el('i', { style: `height:${Math.round(d.n / maxD * 85)}%` }), el('small', {}, d.day.slice(8)))))),
        el('section', { class: 'card' }, el('h3', { style: 'margin-top:0' }, 'Results by unit and exam'),
          (o.units || []).length ? table(['Unit / exam', 'Finished attempts', 'Passed', 'Pass rate', 'Average'], o.units.map(u => el('tr', {}, el('td', {}, unitLabel(u.unit)), el('td', {}, String(u.attempts)), el('td', {}, String(u.passed)),
            el('td', {}, u.attempts ? Math.round(u.passed / u.attempts * 100) + '%' : '—'), el('td', {}, u.avg_pct == null ? '—' : u.avg_pct + '%')))) : el('p', { class: 'muted' }, 'No finished tests yet.'))
      ];
    }

    // "iPhone · Safari" from a browser's user-agent text (the newest sign-in of the account; one device at a time for learners)
    const deviceName = ua => { ua = String(ua || ''); if (!ua) return '—';
      const os = /iPhone/.test(ua) ? 'iPhone' : /iPad/.test(ua) ? 'iPad' : /Android/.test(ua) ? (/Mobile/.test(ua) ? 'Android phone' : 'Android tablet') : /Windows/.test(ua) ? 'Windows' : /Mac OS X|Macintosh/.test(ua) ? 'Mac' : /CrOS/.test(ua) ? 'Chromebook' : /Linux/.test(ua) ? 'Linux' : 'Other';
      const br = /Edg\//.test(ua) ? 'Edge' : /OPR\//.test(ua) ? 'Opera' : /Firefox\//.test(ua) ? 'Firefox' : /CriOS|Chrome\//.test(ua) ? 'Chrome' : /Safari\//.test(ua) ? 'Safari' : '';
      return br ? `${os} · ${br}` : os; };
    /* ---------- learners: every learner's progress at a glance ---------- */
    async function learners() {
      const q = el('input', { type: 'search', class: 'adsearch', placeholder: 'Search nickname or email', value: A.learnQ || '', id: 'adLearnQ' }); const out = el('div', {});
      const load = async () => {
        A.learnQ = q.value.trim(); const rows = await B().learners(A.learnQ); out.innerHTML = ''; if (!rows.length) { out.append(el('p', { class: 'muted' }, 'No learner matches this search.')); return; }
        const stats = await Promise.all(rows.map(l => Promise.all(l.enrolments.map(g => courseStats(g, l.progress, l.results)))));
        out.append(el('p', { class: 'muted' }, `${rows.length} learner(s) · practice and Unit Tests both at 70% open the next stage`),
          table(['Learner', 'Stage', 'Courses: practice · Unit Tests', 'Last active', 'Last device', 'To mark', ''], rows.map((l, i) => el('tr', {},
            el('td', {}, l.nickname + ' ', l.tester ? tag('tester', 'd-H') : null, el('br'), el('small', { class: 'muted' }, l.email || '')),
            el('td', {}, String(l.stage || '—')),
            el('td', {}, stats[i].length ? el('div', { class: 'adcourses' }, ...stats[i].map(c => el('div', {}, el('b', {}, short(c.g) + ' '), bar(c.practice), el('small', {}, ` ${c.qd}/${c.qs} questions · tests ${c.passed}/${c.units}`), c.ready ? tag('ready for next stage', 'd-M') : null))) : el('small', { class: 'muted' }, 'no course')),
            el('td', { class: 'nowrap' }, day(l.last_active_at)), el('td', { class: 'addevice' }, l.device ? [deviceName(l.device.agent), el('br'), el('small', { class: 'muted' }, day(l.device.at))] : '—'), el('td', {}, l.pending ? tag(String(l.pending), 'd-H') : '—'),
            el('td', {}, el('button', { class: 'btn small', type: 'button', onclick: () => { A.tab = 'users'; A.userQ = l.email || ''; A.userId = l.account_id; render(); } }, 'Open')))), 'notex who1'));
      };
      const find = seek(out, load); q.addEventListener('keydown', e => { if (e.key === 'Enter') find(); });
      await load();
      return [el('div', { class: 'btnrow' }, q, el('button', { class: 'btn small primary', type: 'button', onclick: find }, 'Search')), out];
    }

    /* ---------- users ---------- */
    async function users() {
      const q = el('input', { type: 'search', class: 'adsearch', placeholder: 'Search email, name, nickname or role (student, parent, marker, admin)', value: A.userQ, id: 'adUserQ' });
      const out = el('div', {}), host = el('div', {});
      // the account opens under the list: Close or Escape leads back to its row
      const shut = () => { const b = out.querySelector(`[data-user="${A.userId}"]`); A.userId = null; detail.hidden = true; host.innerHTML = ''; mark(); if (b) { b.scrollIntoView({ block: 'center' }); b.focus({ preventScroll: true }); } };
      const mark = () => out.querySelectorAll('[data-user]').forEach(b => b.closest('tr').classList.toggle('on', b.dataset.user === String(A.userId)));
      const detail = el('div', { id: 'adUserDetail', tabindex: '-1', hidden: !A.userId, onkeydown: ev => { if (ev.key === 'Escape') shut(); } }, el('div', { class: 'btnrow end' }, el('button', { class: 'btn small ghost', type: 'button', id: 'adUserShut', onclick: shut }, 'Close')), host);
      const show = async id => { A.userId = id; mark(); detail.hidden = false; try { await showUser(host); } catch (e) { console.error(e); host.replaceChildren(oops(e, () => show(id))); } };
      const load = async () => {
        A.userQ = q.value.trim(); const rows = await B().users(A.userQ, 100, 0); out.innerHTML = ''; if (!rows.length) { out.append(el('p', { class: 'muted' }, 'No account matches this search.')); return; }
        out.append(el('p', { class: 'muted' }, `${rows.length ? rows[0].total : 0} account(s)${rows.length === 100 ? ' – showing the newest 100' : ''}`),
          table(['Email', 'Name', 'Role', 'Learners', 'Created', 'Status', ''], rows.map(u => el('tr', { class: A.userId === u.id ? 'on' : '' }, el('td', {}, u.email || '—'), el('td', {}, u.display_name || ''), el('td', {}, tag(u.role, 'r-' + u.role)),
            el('td', {}, String(u.learners)), el('td', { class: 'nowrap' }, day(u.created_at)), el('td', {}, u.disabled ? tag('switched off', 'd-VH') : tag('active', 'd-M')),
            el('td', {}, el('button', { class: 'btn small', type: 'button', 'data-user': u.id, onclick: async () => { await show(u.id); detail.scrollIntoView({ behavior: 'smooth' }); detail.focus({ preventScroll: true }); } }, 'Open')))), 'who1'));
      };
      const find = seek(out, load); q.addEventListener('keydown', e => { if (e.key === 'Enter') find(); });
      await load(); if (A.userId) await show(A.userId);
      return [el('div', { class: 'btnrow' }, q, el('button', { class: 'btn small primary', type: 'button', id: 'adUserGo', onclick: find }, 'Search')), out, detail];
    }
    async function showUser(host) {
      const d = await B().user(A.userId); const p = d.profile; host.innerHTML = '';
      const roleSel = el('select', { id: 'adRole' }, ...['student', 'parent', 'marker', 'admin'].map(r => el('option', { value: r, selected: r === p.role }, r)));
      const card = el('section', { class: 'card aduser' }, el('div', { class: 'adhead' }, el('div', {}, el('span', { class: 'eyebrow' }, 'ACCOUNT'), el('h2', { style: 'margin:0' }, p.display_name || p.email), el('p', { class: 'muted', style: 'margin:0' }, `${p.email || ''} · ${p.country || ''} · created ${day(p.created_at)}${p.last_sign_in_at ? ' · last sign-in ' + day(p.last_sign_in_at) : ''}`)),
          p.disabled ? tag('switched off', 'd-VH') : tag('active', 'd-M')),
        el('div', { class: 'btnrow' }, el('label', {}, 'Role ', roleSel), el('button', { class: 'btn small', type: 'button', id: 'adSaveRole', onclick: () => busy(() => B().setRole(p.id, roleSel.value), 'Role saved').then(() => showUser(host)) }, 'Save role'),
          el('button', { class: 'btn small ' + (p.disabled ? 'primary' : 'ghost'), type: 'button', id: 'adDisable', onclick: () => modal(p.disabled ? 'Switch this account back on?' : 'Switch this account off?', p.disabled ? 'The person can sign in again.' : 'The person is signed out and cannot sign in until you switch the account back on. Nothing is deleted.',
            [{ t: 'Cancel', cls: 'ghost' }, { t: p.disabled ? 'Switch on' : 'Switch off', cls: 'primary', on: () => busy(() => B().setDisabled(p.id, !p.disabled), 'Saved').then(() => showUser(host)) }]) }, p.disabled ? 'Switch account on' : 'Switch account off')),
        d.subscription ? el('p', { class: 'muted' }, `Subscription: ${d.subscription.status}${d.subscription.plan ? ' · ' + d.subscription.plan : ''}`) : null);
      for (const x of d.learners || []) {
        const l = x.learner; const enrolled = g => (x.enrolments || []).some(e => e.stage === g);
        const lc = el('div', { class: 'adlearner' }, el('h3', {}, `${l.nickname}`, el('small', { class: 'muted' }, ` · sign-up stage ${l.stage || '—'}${l.birth_year ? ' · born ' + l.birth_year : ''}${l.parent_email ? ' · parent ' + l.parent_email : ''}`)),
          el('div', { class: 'btnrow' }, el('label', { class: 'adtoggle' }, (() => { const c = el('input', { type: 'checkbox', checked: x.tester, id: 'adTester-' + l.id }); c.onchange = () => busy(() => B().setTester(l.id, c.checked), c.checked ? 'Tester on – locks skipped' : 'Tester off'); return c; })(), ' Tester (skips locks)'),
            (() => { const s = el('select', { id: 'adStage-' + l.id }, ...[1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => el('option', { value: n, selected: n === (l.stage || 7) }, 'Stage ' + n)));
              return el('label', { class: 'adtoggle' }, 'Stage level ', s, el('button', { class: 'btn small', type: 'button', onclick: () => busy(() => B().setLearnerStage(l.id, Number(s.value)), 'Stage level saved') }, 'Save')); })(),
            ...COURSES.map(([g, n]) => el('label', { class: 'adtoggle' }, (() => { const c = el('input', { type: 'checkbox', checked: enrolled(g) }); c.onchange = () => busy(() => B().setEnrolment(l.id, g, c.checked), c.checked ? `Enrolled in ${n}` : `Removed from ${n}`); return c; })(), ' ' + n))),
          el('h4', {}, 'Learning by course'), placementLine(x.progress || []), await learningTable(x),
          el('h4', {}, `Unit results (${(x.results || []).length})`),
          (x.results || []).length ? el('div', { class: 'adchips' }, ...x.results.map(r => tag(`${unitLabel(r.unit).replace(/^.*· /, unitCourse(r.unit) >= 20 ? 'E' + (unitCourse(r.unit) - 20) + ' ' : unitCourse(r.unit) >= 10 ? 'M' + (unitCourse(r.unit) - 10) + ' ' : 'S' + unitCourse(r.unit) + ' ')}: ${num(r.pct)}%`, 'd-M'))) : el('p', { class: 'muted' }, 'No unit passed yet.'),
          el('h4', {}, `Test attempts (${(x.attempts || []).length})`),
          (x.attempts || []).length ? attemptTable(x.attempts.map(a => ({ ...a, nickname: l.nickname })), () => showUser(host)) : el('p', { class: 'muted' }, 'No tests taken.'),
          el('h4', {}, 'Saved progress'),
          (x.progress || []).length ? table(['Unit', 'Questions done', ''], x.progress.map(g => el('tr', {}, el('td', {}, g.unit === 'placement' ? 'Placement quiz' : unitLabel(g.unit)), el('td', {}, String(g.items)),
            el('td', {}, el('button', { class: 'btn small ghost', type: 'button', onclick: () => modal('Reset this progress?', `All saved progress of ${l.nickname} in ${unitLabel(g.unit)} is deleted. Test attempts are kept.`, [{ t: 'Cancel', cls: 'ghost' }, { t: 'Reset', cls: 'primary', on: () => busy(() => B().resetProgress(l.id, g.unit), 'Progress reset').then(() => showUser(host)) }]) }, 'Reset'))))) : el('p', { class: 'muted' }, 'Nothing saved yet.'),
          (x.certificates || []).length ? el('p', {}, '🎓 Certificates: ', ...(x.certificates.map(c => tag(c.code, 'd-M')))) : null);
        card.append(lc);
      }
      if (!(d.learners || []).length) card.append(el('p', { class: 'muted' }, 'This account has no learner profile.'));
      host.append(card); if (host.isConnected && document.activeElement === document.body) host.parentNode.focus({ preventScroll: true });   // drawn again after a change: Escape still works
    }

    async function learningTable(x) {
      const passed = (x.results || []).map(r => r.unit), prog = x.progress || [];
      const ks = [...new Set([...(x.enrolments || []).map(e => e.stage), ...prog.map(p => unitCourse(p.unit)).filter(Boolean)])].sort((a, b) => a - b);
      if (!ks.length) return el('p', { class: 'muted' }, 'No course started.');
      const rows = await Promise.all(ks.map(g => courseStats(g, prog, passed)));
      const st = g => { const e = (x.enrolments || []).find(y => y.stage === g); return e ? e.status || 'active' : 'not enrolled'; };
      return table(['Course', 'Access', 'Lessons', 'Practice', 'Unit Tests', 'Next stage', 'Last activity'], rows.map(c => el('tr', {}, el('td', {}, courseName(c.g)), el('td', {}, st(c.g)),
        el('td', {}, bar(c.lessons)), el('td', {}, bar(c.practice), el('small', { class: 'muted' }, ` ${c.qd}/${c.qs}`)), el('td', {}, bar(c.tests), el('small', { class: 'muted' }, ` ${c.passed}/${c.units}`)),
        el('td', {}, c.ready ? tag('ready', 'd-M') : tag('not yet', 'd-H')), el('td', {}, day(c.last)))), 'notex');
    }

    /* ---------- exams ---------- */
    function attemptTable(rows, after) {
      return table(['Date', 'Learner', 'Unit / exam', 'Paper', 'Status', 'Score', 'Flags', ''], rows.map(a => el('tr', {}, el('td', { class: 'nowrap' }, day(a.created_at)), el('td', {}, a.nickname || '', a.email ? el('br') : null, a.email ? el('small', { class: 'muted' }, a.email) : null),
        el('td', {}, unitLabel(a.unit)), el('td', {}, `${a.form}${a.n ? ' · #' + a.n : ''}`), el('td', {}, a.status === 'pending' ? tag('waiting for marking', 'd-H') : a.passed ? tag('passed', 'd-M') : tag('not passed', 'd-VH')),
        el('td', {}, a.score == null ? '—' : `${num(a.score)} · ${num(a.pct)}%`), el('td', {}, [a.leaves ? `left room ×${a.leaves}` : '', a.overtime ? 'over time' : ''].filter(Boolean).join(', ') || '—'),
        el('td', { class: 'nowrap' }, el('button', { class: 'btn small', type: 'button', title: 'Mark again with the current answer keys', onclick: () => busy(() => B().regrade(a.id)).then(r => { const x = r.result || r; toast(x.changed ? `Re-marked: ${num(x.from)} → ${num(x.to)}` : 'Re-marked: no change'); after && after(); }) }, 'Re-mark'),
          el('button', { class: 'btn small ghost', type: 'button', onclick: () => modal('Delete this attempt?', 'The attempt and any unit result it earned are removed, so the learner can sit the paper again. This cannot be undone.', [{ t: 'Cancel', cls: 'ghost' }, { t: 'Delete attempt', cls: 'primary', on: () => busy(() => B().voidAttempt(a.id), 'Attempt deleted').then(() => after && after()) }]) }, 'Delete')))), 'who2');
    }
    async function unitsOf(g) { const r = await fetch(`content/stage${g}.json`); const ix = r.ok ? await r.json() : { units: [] }; const list = ix.units.map(u => ({ id: `stage${g}-unit${String(u.n).padStart(2, '0')}`, t: `Unit ${u.n}: ${u.t}` })); if (ix.final) list.push({ id: `stage${g}-final`, t: 'End-of-year exam' }); return list; }
    async function exams() {
      const cs = el('select', { id: 'adExamCourse' }, el('option', { value: '' }, 'All courses'), ...COURSES.map(([g, n]) => el('option', { value: g, selected: A.examCourse === g }, n)));
      const us = el('select', { id: 'adExamUnit' }, el('option', { value: '' }, 'All units and exams'));
      const ss = el('select', { id: 'adExamStatus' }, ...[['', 'Any status'], ['pending', 'Waiting for marking'], ['final', 'Marked']].map(([v, t]) => el('option', { value: v, selected: A.examStatus === v }, t)));
      const out = el('div', {});
      const fillUnits = async () => { us.innerHTML = ''; us.append(el('option', { value: '' }, 'All units and exams')); if (A.examCourse) (await unitsOf(A.examCourse)).forEach(u => us.append(el('option', { value: u.id, selected: A.examUnit === u.id }, u.t))); };
      const load = async () => { const filter = A.examUnit || (A.examCourse ? `stage${A.examCourse}` : ''); const rows = await B().attempts(filter, A.examStatus); out.innerHTML = '';
        out.append(el('p', { class: 'muted' }, `${rows.length} attempt(s)`), rows.length ? attemptTable(rows, load) : el('p', { class: 'muted' }, 'No attempts match.')); };
      const find = seek(out, load); cs.onchange = async () => { A.examCourse = cs.value ? +cs.value : 0; A.examUnit = ''; await fillUnits(); find(); };
      us.onchange = () => { A.examUnit = us.value; find(); }; ss.onchange = () => { A.examStatus = ss.value; find(); };
      await fillUnits(); await load();
      const regAll = el('button', { class: 'btn small', type: 'button', id: 'adRegradeUnit', onclick: () => { if (!A.examUnit) return toast('Choose one unit or exam first.'); modal('Re-mark every attempt?', `Every marked attempt of ${unitLabel(A.examUnit)} is marked again with the current answer keys (edited and withdrawn questions included). Teacher marks for written answers are kept.`,
        [{ t: 'Cancel', cls: 'ghost' }, { t: 'Re-mark all', cls: 'primary', on: () => busy(() => B().regradeUnit(A.examUnit)).then(r => { remarked(r); load(); }) }]); } }, 'Re-mark all in this unit');
      return [el('div', { class: 'btnrow' }, cs, us, ss, regAll), out];
    }

    /* ---------- content: units, questions and the question editor ---------- */
    async function content() {
      const cs = el('select', { id: 'adCourse' }, ...COURSES.map(([g, n]) => el('option', { value: g, selected: A.course === g }, n)));
      cs.onchange = () => { A.course = +cs.value; A.unit = ''; render(); };
      const units = await unitsOf(A.course); const settings = await Backend.unitSettings(); const hid = u => (settings.find(s => s.unit === u) || {}).hidden;
      const list = table(['Unit / exam', 'Shown to learners', ''], units.map(u => el('tr', { class: A.unit === u.id ? 'on' : '' }, el('td', {}, u.t),
        el('td', {}, el('label', { class: 'adtick' }, (() => { const c = el('input', { type: 'checkbox', checked: !hid(u.id), 'aria-label': `${u.t}: shown to learners` }); c.onchange = () => busy(() => B().setUnit(u.id, !c.checked, null), c.checked ? 'Unit shown to learners' : 'Unit hidden from learners'); return c; })())),
        el('td', {}, el('button', { class: 'btn small' + (A.unit === u.id ? ' primary' : ''), type: 'button', onclick: () => { A.unit = u.id; render(); } }, 'Questions')))));
      const kids = [el('div', { class: 'btnrow' }, el('label', {}, 'Course ', cs)), el('p', { class: 'muted' }, 'Hidden units show as “coming soon” and cannot be opened. Edits take effect for learners the next time they open the unit; tests are marked with the edited keys straight away.'), list];
      if (A.unit) kids.push(await questionList(A.unit));
      return kids;
    }
    async function loadUnitAll(unit) {
      const pub = await (await fetch(`content/${unit}.json`)).json();
      let keyed = null; try { keyed = await B().papers(unit); } catch (e) { keyed = null; }
      const rows = await B().overrides(unit); const ov = Object.fromEntries((rows || []).map(r => [r.question_id, r]));
      const items = [];
      (pub.sections || []).forEach(s => {
        (s.stops || []).forEach(x => x.q && items.push({ pool: 'Check / pause', sec: s.id, q: x.q, test: false }));
        ['req', 'prac', 'adv', 'reserve'].forEach(k => (s[k] || []).forEach(q => items.push({ pool: { req: 'Core', prac: 'Practice', adv: 'Advanced', reserve: 'Reserve (not in Practice)' }[k], sec: s.id, q, test: false })));
      });
      const papers = (keyed && keyed.papers) || pub.papers || pub.tests || {};
      Object.entries(papers).forEach(([k, list]) => Array.isArray(list) && list.forEach(q => items.push({ pool: pub.papers ? `Paper ${k}` : `Unit Test ${k}`, sec: '', q, test: true, keyed: !!(keyed && keyed.papers) })));
      return { pub, items, ov };
    }
    async function questionList(unit) {
      const { items, ov } = await loadUnitAll(unit);
      const pools = ['all', ...new Set(items.map(i => i.pool))];
      const ps = el('select', { id: 'adPool' }, ...pools.map(p => el('option', { value: p, selected: A.pool === p }, p === 'all' ? 'All question pools' : p)));
      const qs = el('input', { type: 'search', class: 'adsearch', placeholder: 'Search id or wording', value: A.qFilter, id: 'adQ' });
      const out = el('div', {});
      const sel = id => `#adBody tr[data-q="${id}"] button`, draw = (more) => { if (!more) A.show = 60; A.pool = ps.value; A.qFilter = qs.value.trim().toLowerCase(); out.innerHTML = '';
        const shown = items.filter(i => (A.pool === 'all' || i.pool === A.pool) && (!A.qFilter || i.q.id.toLowerCase().includes(A.qFilter) || String(i.q.prompt).toLowerCase().includes(A.qFilter) || A.qFilter === 'edited' && ov[i.q.id]));
        out.append(el('p', { class: 'muted' }, `${shown.length} of ${items.length} questions · ${Object.keys(ov).length} edited or withdrawn (type “edited” to list them)`),
          table(['Id', 'Pool', 'Type', 'Level', 'Question', 'State', ''], shown.slice(0, A.show).map(i => { const o = ov[i.q.id]; const q = o && o.key_patch ? Object.assign({}, i.q, o.key_patch) : i.q;
            return el('tr', { 'data-q': i.q.id }, el('td', {}, el('code', {}, i.q.id)), el('td', {}, i.pool + (i.sec ? ' ' + i.sec : '')), el('td', {}, GradeCore.TYPE_VI[q.type] || q.type), el('td', {}, q.diff || ''),
              el('td', { class: 'adq' }, String(q.prompt || '').replace(/^\* Advanced\.\s*/, '').slice(0, 140)), el('td', {}, o ? (o.hidden ? tag(i.test ? 'withdrawn (full marks)' : 'hidden', 'd-VH') : tag('edited', 'd-H')) : ''),
              el('td', { class: 'nowrap' }, el('button', { class: 'btn small', type: 'button', onclick: () => editor(unit, i, o, () => stay(sel(i.q.id))) }, 'Edit'),
                el('button', { class: 'btn small ghost', type: 'button', onclick: () => busy(() => B().saveQuestion(i.q.id, unit, i.test, !(o && o.hidden), o ? o.public_patch : null, o ? o.key_patch : null), o && o.hidden ? 'Question shown again' : (i.test ? 'Question withdrawn – everyone gets its marks' : 'Question hidden')).then(async () => { Core.dropCache && await Core.dropCache(); stay(sel(i.q.id)); }) }, o && o.hidden ? 'Show' : (i.test ? 'Withdraw' : 'Hide')))); })),
          shown.length > A.show ? el('button', { class: 'btn small', type: 'button', id: 'adMore', onclick: () => { A.show += 60; draw(true); } }, `Show more (${shown.length - A.show} left)`) : '');
      };
      ps.onchange = () => draw(); qs.addEventListener('input', () => { clearTimeout(qs._t); qs._t = setTimeout(() => draw(), 200); }); draw(true);
      return el('section', { class: 'card' }, el('h3', { style: 'margin-top:0' }, unitLabel(unit)), el('div', { class: 'btnrow' }, ps, qs), out);
    }

    // the question editor: a form for the common fields + the full question as JSON, with a live preview
    function editor(unit, item, o, drawn) {
      const base = item.q; let q = JSON.parse(JSON.stringify(o && o.key_patch ? Object.assign({}, base, o.key_patch) : base)), done = false; const was = JSON.stringify(q), left = A.drafts[base.id]; if (left) q = left;
      const keyless = item.test && !item.keyed;
      const fields = el('div', { class: 'adform' }); const prev = el('div', { class: 'adprev' }); const json = el('textarea', { class: 'adjson', rows: 14, spellcheck: 'false', id: 'adJson' });
      const hidden = el('input', { type: 'checkbox', checked: !!(o && o.hidden) });
      const syncJson = () => { json.value = JSON.stringify(q, null, 2); };
      const text = (label, k, rows) => { const t = el(rows ? 'textarea' : 'input', { value: q[k] == null ? '' : String(q[k]), rows: rows || null, 'data-k': k }); if (rows) t.value = q[k] == null ? '' : String(q[k]); t.oninput = () => { if (t.value === '') delete q[k]; else q[k] = t.value; syncJson(); preview(); }; return el('label', {}, label, t); };
      const numf = (label, k) => { const t = el('input', { type: 'text', inputmode: 'decimal', value: q[k] == null ? '' : String(q[k]) }); t.oninput = () => { const v = GradeCore.parseNum(t.value); if (t.value === '') delete q[k]; else if (v != null) q[k] = v; syncJson(); preview(); }; return el('label', {}, label, t); };
      const drawFields = () => {
        fields.innerHTML = '';
        fields.append(el('div', { class: 'admeta' }, el('code', {}, q.id), tag(GradeCore.TYPE_VI[q.type] || q.type), item.test ? tag('test question', 'd-H') : tag(item.pool)),
          text('Question', 'prompt', 3));
        if (item.test || q.ctx) fields.append(text('Shared context (question stem)', 'ctx', 2));
        const lv = el('select', {}, ...['M', 'H', 'VH', 'E'].map(d => el('option', { value: d, selected: q.diff === d }, d))); lv.onchange = () => { q.diff = lv.value; syncJson(); };
        fields.append(el('div', { class: 'btnrow' }, el('label', {}, 'Level ', lv), q.pts != null ? numf('Marks', 'pts') : null));
        if (keyless) fields.append(el('div', { class: 'banner info' }, 'The answer key of this test question is kept on the server and could not be loaded. You can still change the wording or withdraw it.'));
        else if (q.type === 'num' || q.type === 'scale') fields.append(el('div', { class: 'btnrow' }, numf('Correct answer', 'answer'), text('Unit', 'unit'), numf('Tolerance (±)', 'tol')));
        else if (q.type === 'mcq' || q.type === 'multi') {
          const ob = el('div', { class: 'adopts' });
          const drawOpts = () => { ob.innerHTML = ''; (q.options || []).forEach((op, i) => { const t = el('input', { value: op.t, 'aria-label': 'Option ' + (i + 1) }); t.oninput = () => { op.t = t.value; syncJson(); preview(); };
            const ok = el('input', { type: q.type === 'mcq' ? 'radio' : 'checkbox', name: 'adok', checked: !!op.ok, 'aria-label': 'Correct' }); ok.onchange = () => { if (q.type === 'mcq') q.options.forEach(x => { x.ok = false; }); op.ok = ok.checked; syncJson(); preview(); };
            const fb = el('input', { value: op.fb || '', placeholder: 'Feedback when chosen' }); fb.oninput = () => { op.fb = fb.value; syncJson(); };
            const del = el('button', { class: 'btn small ghost', type: 'button', onclick: () => { q.options.splice(i, 1); drawOpts(); syncJson(); preview(); } }, '✕');
            ob.append(el('div', { class: 'adopt' }, ok, t, fb, del)); });
            ob.append(el('button', { class: 'btn small', type: 'button', onclick: () => { (q.options = q.options || []).push({ t: 'New option', ok: false, fb: '' }); drawOpts(); syncJson(); } }, '+ Option')); };
          drawOpts(); fields.append(el('b', {}, 'Options (tick the correct one' + (q.type === 'multi' ? 's' : '') + ')'), ob);
        } else if (q.type === 'expr') fields.append(el('div', { class: 'btnrow' }, text('Model answer (typed form, e.g. 3x^2+2x-5)', 'expr'), text('Shown as', 'show'), text('Left side (y, x…)', 'lhs'), text('Letters used', 'vars')));
        else if (q.type === 'short') { const t = el('textarea', { rows: 2 }); t.value = (q.accept || []).join('\n'); t.oninput = () => { q.accept = t.value.split('\n').map(x => x.trim()).filter(Boolean); syncJson(); preview(); }; fields.append(el('label', {}, 'Accepted answers (one per line; /regex/ allowed)', t)); }
        else if (q.type === 'explain') fields.append(text('Model answer', 'model', 3), el('p', { class: 'muted' }, 'Edit the mark scheme (rubric) in the JSON below.'));
        else fields.append(el('p', { class: 'muted' }, 'Edit the answers of this question type in the JSON below.'));
        if (!keyless) fields.append(text('Worked solution / reason shown after answering', 'reason', 2), text('Hint', 'hint', 1));
      };
      const preview = () => { prev.innerHTML = ''; try { const host = el('div', {}); QE.practice(JSON.parse(JSON.stringify(q)), host, { rec: {}, seed: 'admin-preview', save: () => { }, onDone: () => { } }); prev.append(el('span', { class: 'eyebrow' }, 'PREVIEW – try answering'), host); window.AtomicMath && AtomicMath.typeset(prev); } catch (e) { prev.append(el('p', { class: 'err' }, 'Preview failed: ' + e.message)); } };
      json.oninput = () => { try { const v = JSON.parse(json.value); if (v.id !== base.id || item.test && v.type !== base.type) throw new Error('the id, and the type of a test question, cannot change'); q = v; json.classList.remove('bad'); drawFields(); preview(); } catch (e) { json.classList.add('bad'); } };
      drawFields(); syncJson(); preview();
      const body = el('div', { class: 'adeditor' }, left ? el('p', { class: 'banner info' }, 'These are your changes from before. They are not saved yet.') : null, el('div', { class: 'adcols' }, el('div', {}, fields, el('details', {}, el('summary', {}, 'Full question (JSON, advanced)'), json)), prev),
        el('label', { class: 'adtoggle' }, hidden, item.test ? ' Withdraw this question (every learner gets its marks)' : ' Hide this question from learners'));
      modal(`Edit ${q.id}`, body, [
        o ? { t: 'Undo all changes', cls: 'ghost', on: () => busy(() => B().resetQuestion(q.id, unit), 'Back to the original question').then(async () => { done = true; Core.dropCache && await Core.dropCache(); drawn(); }) } : null,
        { t: 'Cancel', cls: 'ghost', on: () => { done = true; } },
        { t: 'Save', cls: 'primary', on: async () => {
          if (json.classList.contains('bad')) { toast('Fix the JSON first.'); return true; }
          const full = JSON.parse(JSON.stringify(q));
          if (!keyless) { const chk = checkKey(full); if (chk) { toast(chk); return true; } }
          let pub, key;
          if (item.test) { pub = GradeCore.stripKeys(full); delete pub.id; key = full; if (keyless) [pub, key] = ['public_patch', 'key_patch'].map(k => ({ ...(o && o[k]), prompt: full.prompt, ctx: full.ctx })); }   // the words go to the server's copy, too: that is the one a learner gets at the start
          else { pub = full; key = full; }
          await busy(() => B().saveQuestion(full.id, unit, item.test, hidden.checked, pub, key), 'Question saved');
          done = true; Core.dropCache && await Core.dropCache();
          drawn();   // first: a dialog never outlives its page
          if (item.test) modal('Re-mark finished attempts?', 'Learners who already sat this paper keep their old marks until you re-mark them.', [{ t: 'Not now', cls: 'ghost' }, { t: 'Re-mark all', cls: 'primary', on: () => busy(() => B().regradeUnit(unit)).then(remarked) }]);
        } }
      ].filter(Boolean), () => { delete A.drafts[base.id]; if (!done && JSON.stringify(q) !== was) { A.drafts[base.id] = q; toast('Not saved yet. Open the question again to go on.'); } });   // a slip beside the window threw the work away (EDIT-KEEP-01)
      document.querySelector('.modal') && document.querySelector('.modal').classList.add('wide');
    }
    // the edited question must still mark its own model answer as right
    function checkKey(q) {
      try {
        let ans = null;
        switch (q.type) {
          case 'mcq': if ((q.options || []).filter(o => o.ok).length !== 1) return 'Tick exactly one correct option.'; ans = q.options.findIndex(o => o.ok); break;
          case 'multi': if (!(q.options || []).some(o => o.ok)) return 'Tick at least one correct option.'; ans = q.options.map((o, i) => (o.ok ? i : -1)).filter(i => i >= 0); break;
          case 'num': case 'scale': if (q.answer == null || !isFinite(q.answer)) return 'Enter the correct answer as a number.'; ans = { v: GradeCore.answerText({ ...q, unit: '×' }), u: q.unit }; break;   // in the form the question asks for (3/4, 2.16 × 10^9)
          case 'expr': if (!q.expr) return 'Enter the model answer.'; ans = q.expr; break;
          case 'short': if (!(q.accept || []).length) return 'Add at least one accepted answer.'; return null;
          default: return null;
        }
        const g = GradeCore.grade(q, ans); return g && g.ok ? null : 'The model answer is not marked correct – check the answer fields.';
      } catch (e) { return 'This question cannot be checked: ' + e.message; }
    }

    /* ---------- reports ---------- */
    async function reports() {
      const pay = x => x.kind === 'billing' && x.status === 'open' ? 0 : 1;   // bank transfers waiting for the admin come first
      const r = (await Backend.reports()).slice().sort((a, b) => pay(a) - pay(b));
      if (!r.length) return el('p', { class: 'muted' }, 'No reports from learners yet.');
      return table(['Date', 'Kind', 'Unit', 'Question', 'Message', 'Status'], r.map(x => { const s = el('select', {}, ...['open', 'fixed', 'closed'].map(v => el('option', { value: v, selected: x.status === v }, v)));
        s.onchange = () => busy(() => B().setReport(x.id, s.value), 'Report updated');
        return el('tr', {}, el('td', {}, day(x.created_at)), el('td', {}, tag(String(x.kind).replace('_', ' '))), el('td', {}, x.unit ? unitLabel(x.unit) : '—'),
          el('td', {}, x.question_id ? el('button', { class: 'btn small ghost', type: 'button', onclick: () => { A.tab = 'content'; A.course = unitCourse(x.unit) || A.course; A.unit = x.unit || ''; A.qFilter = String(x.question_id).toLowerCase(); A.pool = 'all'; render(); } }, x.question_id) : '—'),
          el('td', { class: 'adq' }, x.message, payBtn(x)), el('td', {}, s)); }), 'who0');
    }
    // a bank transfer reported by a family ("VietQR: CAMDAY <id> 17 18 · 2.500.000đ · …"): once the money is in the bank, open the courses in one step
    function payBtn(x) {
      const m = String(x.message || '').match(/^VietQR: CAMDAY \w+((?: \d{1,2})+)( 12M)? · ([\d.,]+đ)/); if (x.kind !== 'billing' || x.status !== 'open' || !m || !(x.learner_id || x.learnerId)) return null;
      const stages = m[1].trim().split(' ').map(Number), term = m[2] ? '12m' : '6m', amount = m[3];   // " 12M" in the transfer note = the 1-year plan (with Tutor)
      return el('div', { class: 'btnrow' }, el('button', { class: 'btn small primary', type: 'button', 'data-pay': String(x.id), onclick: () => modal('Is the money there? Open the course',
        `Only when the bank account has received ${amount} with the note ${m[0].split(' · ')[0].slice(8)}. Opens: ${stages.map(courseName).join(', ')} · ${term === '12m' ? '1 year, with Tutor' : '6 months'}. The learner gets an e-mail.`,
        [{ t: 'Cancel', cls: 'ghost' }, { t: 'Money received – open', cls: 'primary', on: () => busy(() => B().confirmPayment(x.id, stages, amount, term), 'Course opened').then(() => render()) }]) }, 'Money received – open the course'));
    }

    /* ---------- announcements ---------- */
    async function news() {
      const list = await B().allAnnouncements(); const road = B().roadmap ? await B().roadmap() : [];
      const t = el('input', { placeholder: 'Title', id: 'adNewsTitle', maxlength: 120 }); const b = el('textarea', { rows: 3, placeholder: 'Message (optional)', id: 'adNewsBody', maxlength: 1000 });
      const au = el('select', { id: 'adNewsAud' }, el('option', { value: 'all' }, 'Everyone'), ...COURSES.map(([g, n]) => el('option', { value: String(g) }, n)));
      const lv = el('select', {}, el('option', { value: 'info' }, 'Information'), el('option', { value: 'warn' }, 'Important'));
      return [el('section', { class: 'card' }, el('h3', { style: 'margin-top:0' }, 'New announcement'), el('p', { class: 'muted' }, 'Shown as a banner on learners’ dashboards until you switch it off.'), t, b,
        el('div', { class: 'btnrow' }, el('label', {}, 'Who sees it ', au), el('label', {}, 'Style ', lv), el('button', { class: 'btn small primary', type: 'button', id: 'adNewsGo', onclick: ev => (t.value.trim().length < 2 ? wrong(t, 'Add a title.') : once(() => busy(() => B().announce(t.value.trim(), b.value.trim(), au.value, lv.value), 'Announcement published').then(render))(ev)) }, 'Publish'))),
        list.length ? table(['Date', 'Title', 'Who', 'Shown'], list.map(x => el('tr', {}, el('td', {}, day(x.created_at)), el('td', {}, el('b', {}, x.title), x.body ? el('br') : null, x.body ? el('small', { class: 'muted' }, x.body) : null),
          el('td', {}, x.audience === 'all' ? 'Everyone' : courseName(+x.audience)), el('td', {}, el('label', { class: 'adtick' }, (() => { const c = el('input', { type: 'checkbox', checked: x.active, 'aria-label': `${x.title}: shown` }); c.onchange = () => busy(() => B().setAnnouncement(x.id, c.checked), c.checked ? 'Shown' : 'Hidden'); return c; })())))), 'who2') : el('p', { class: 'muted' }, 'No announcements yet.'),
        roadmapEditor(road)];
    }
    // roadmap on the public News page (#news): what is coming, being built, or just released
    const RSTATUS = [['planned', 'Planned'], ['building', 'Being built'], ['released', 'Released']];
    function roadmapEditor(road) {
      const form = (x = {}) => {
        const ti = el('input', { id: 'rm-' + (x.id || 'new'), placeholder: 'Feature title', 'aria-label': 'Feature title', maxlength: 120, value: x.title || '', class: 'rmTitle' }), bo = el('textarea', { rows: 2, maxlength: 1000, placeholder: 'One or two sentences for learners and parents' }); bo.value = x.body || '';
        const stt = el('select', {}, ...RSTATUS.map(([v, n]) => el('option', { value: v, selected: v === (x.status || 'planned') }, n)));
        const tg = el('input', { placeholder: 'When, e.g. December 2026', maxlength: 40, value: x.target || '' }), tag = el('input', { placeholder: 'Area, e.g. Mathematics', maxlength: 40, value: x.tag || '' });
        const so = el('input', { type: 'number', value: x.sort != null ? x.sort : (road.length + 1) * 10, style: 'width:80px' }), pub = el('input', { type: 'checkbox', checked: x.published !== false });
        const save = ev => { if (ti.value.trim().length < 2) return wrong(ti, 'Add a title.'); once(() => busy(() => B().saveRoadmap({ id: x.id, title: ti.value.trim(), body: bo.value.trim(), status: stt.value, target: tg.value.trim(), tag: tag.value.trim(), sort: Number(so.value) || 0, published: pub.checked }), 'Roadmap saved').then(render))(ev); };
        return el('div', { class: 'adrm' + (x.id ? '' : ' new'), 'data-id': x.id || '' }, ti, bo, el('div', { class: 'btnrow' }, el('label', {}, 'Status ', stt), tg, tag, el('label', {}, 'Order ', so), el('label', { class: 'adtoggle' }, pub, ' Published'),
          el('button', { class: 'btn small primary', type: 'button', onclick: save }, x.id ? 'Save' : 'Add to roadmap'),
          x.id ? el('button', { class: 'btn small ghost', type: 'button', onclick: () => { if (confirm('Delete this roadmap item?')) busy(() => B().deleteRoadmap(x.id), 'Deleted').then(render); } }, 'Delete') : null));
      };
      return el('section', { class: 'card', id: 'adRoadmap' }, el('h3', { style: 'margin-top:0' }, 'Roadmap on the News page'), el('p', { class: 'muted' }, 'Learners and parents see these on the public News page (#news), grouped as Being built, Planned and Released.'),
        form(), ...road.map(x => form(x)));
    }

    /* ---------- settings ---------- */
    async function settings() {
      const s = await B().settings(); const cfg = window.ATOMIC_CONFIG || {};
      const mp = el('input', { type: 'checkbox', checked: s.mock_payments === 'on', id: 'adMockPay' }); mp.onchange = () => busy(() => B().setSetting('mock_payments', mp.checked ? 'on' : 'off'), mp.checked ? 'Test checkout switched on' : 'Test checkout switched off');
      return el('section', { class: 'card' }, el('h3', { style: 'margin-top:0' }, 'Settings'),
        el('label', { class: 'adtoggle' }, mp, ' Test checkout (learners can enrol in other courses without paying)'),
        el('p', { class: 'muted' }, `Data: ${Backend.mode === 'live' ? 'live database' : 'preview (this browser only)'} · Billing: ${cfg.billing || 'off'} · Server: ${cfg.apiBase || '/api'}`),
        el('p', { class: 'muted' }, 'Payment keys, email and other secrets are set in the hosting dashboards and are never shown here.'));
    }

    /* ---------- page errors reported by learners' browsers ---------- */
    async function errors() {
      const rows = await B().errors();
      if (!rows.length) return el('section', { class: 'card' }, el('h3', { style: 'margin-top:0' }, 'Page errors'), el('p', { class: 'muted' }, 'No page errors reported. Errors that happen in a learner\'s browser appear here (kept for 90 days).'));
      const byMsg = {}; rows.forEach(x => { byMsg[x.msg] = (byMsg[x.msg] || 0) + 1; });
      const top = Object.entries(byMsg).sort((a, b) => b[1] - a[1]).slice(0, 5);
      return [el('section', { class: 'card' }, el('h3', { style: 'margin-top:0' }, 'Most common'), el('ul', {}, ...top.map(([m, c]) => el('li', {}, tag(c + '×'), ' ', el('code', {}, m))))),
        table(['When', 'Who', 'Error', 'Where', 'Page'], rows.map(x => el('tr', {}, el('td', {}, day(x.at)), el('td', {}, x.email || 'guest'), el('td', { class: 'adq' }, x.msg), el('td', {}, el('code', {}, (x.src || '') + (x.line ? ':' + x.line : ''))), el('td', {}, el('code', {}, x.route || '')))), 'who2')];
    }

    /* ---------- audit log ---------- */
    /* ---------- sounds: the CamDay sound library (media/sfx), with where each effect plays ---------- */
    async function sounds() {
      if (!window.Sfx) return el('p', { class: 'muted' }, 'The sound player is not loaded.');
      const idx = await fetch('media/sfx/index.json').then(r => (r.ok ? r.json() : {})).catch(() => ({}));
      const WHERE = { 'Right/Wrong': 'Every practice question (Check answer), the Stage 1–3 picture rooms, the word games', Steps: 'Maths “Show your working”: a working line that is right, when the learner leaves it', Matching: 'Practice: labelling a diagram, matching pairs; the pairs game',
        Done: 'Practice summary · Unit Test / exam / Checkpoint saved · placement quiz result · Stage 7–9 Unit passed', Stars: 'Island map (Stages 1–6): new stars on a lesson island', Journey: 'Island map: a Unit expedition done, the whole journey (treasure); “Hear the cheer again” on the profile' };
      const groups = ['All', ...new Set(Sfx.LIST.map(x => x.group))]; A.sndG = A.sndG || 'All';
      const out = el('div', {});
      const draw = () => { out.innerHTML = ''; const rows = Sfx.LIST.filter(x => A.sndG === 'All' || x.group === A.sndG);
        out.append(el('p', { class: 'muted' }, `${rows.length} of ${Sfx.LIST.length} sounds · made for CamDay (tools/build-sfx.py) · learners can switch effects off in Settings; lessons, Listening and words always play`),
          table(['Sound', 'When it plays', 'Group', 'Stages', 'Length', 'Size', 'Volume', ''], rows.map(x => { const f = idx[x.k] || {};
            return el('tr', {}, el('td', {}, el('code', {}, x.k + '.mp3')), el('td', {}, x.use, el('br'), el('small', { class: 'muted' }, WHERE[x.group] || '')), el('td', {}, tag(x.group)), el('td', {}, x.stages),
              el('td', {}, f.dur != null ? f.dur + ' s' : '—'), el('td', {}, f.kb != null ? f.kb + ' KB' : '—'), el('td', {}, Math.round(x.vol * 100) + '%'),
              el('td', {}, el('button', { class: 'btn small', type: 'button', 'data-snd': x.k, onclick: () => Sfx.play(x.k, { exact: true, force: true, wait: 0 }) }, '▶ Play'))); }), 'notex')); };
      draw();
      return [el('div', { class: 'btnrow', role: 'group', 'aria-label': 'Filter sounds' }, ...groups.map(g => el('button', { class: 'chip' + (A.sndG === g ? ' on' : ''), type: 'button', 'aria-pressed': String(A.sndG === g), onclick: () => { A.sndG = g; render(); } }, g))), out];
    }

    async function audit() {
      const rows = await B().audit();
      if (!rows.length) return el('p', { class: 'muted' }, 'No admin actions yet.');
      return table(['When', 'Who', 'Action', 'Target', 'Details'], rows.map(x => el('tr', {}, el('td', {}, day(x.at)), el('td', {}, x.actor_email || '—'), el('td', {}, tag(String(x.action).replace(/_/g, ' '))), el('td', {}, el('code', {}, String(x.target || ''))), el('td', { class: 'adq' }, Object.keys(x.detail || {}).length ? JSON.stringify(x.detail) : ''))), 'who2');
    }

    return view;
  };
})();
