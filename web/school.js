/* Camday for schools, centres and tutors (docs/superpowers/specs/2026-12-14-schools-design.md)
   #school  – "My school" for the org manager (classes, teachers, students, licence) and teachers (their classes only)
   #schools – public page with the contact form
   AtomicSchool(...).adminTab() – the "Schools" tab of the admin console */
(function () {
  const { el } = QE;
  const KIND = { school: 'School', centre: 'Learning centre', teacher: 'Teacher' };
  const SUBJ = { sci: 'Science', maths: 'Mathematics', eng: 'English' };
  const TERM = { '6m': '6 months', '12m': '1 year' };
  const ERRS = { seats_full: 'There are not enough free seats for all these names. Remove some names or ask Camday for more seats.', licence_ended: 'The licence has ended. Contact Camday to renew it.',
    bad_names: 'Write one full name per line (2 to 80 letters), at most 100 names at a time.', manager_only: 'Only the school manager can do this.', consent_first: 'Confirm that the school has the parents’ written agreement first.', not_in_org: 'This account is not part of a school.',
    email_taken: 'This e-mail already has a Camday account. Use another e-mail.', slug_taken: 'This login code is already used by another school.', bad_class: 'Give the class a name and a stage from 1 to 9.',
    bad_teacher: 'Choose a teacher of your school.', seats_below_used: 'Seats cannot be fewer than the students who already have a login.', forbidden: 'You cannot open this class.', bad_request: 'Please check the form.', bad_email: 'Please write a valid e-mail.' };
  Object.assign(ERRS, { bad_course: 'Choose a subject of this class’s stage.', bad_due: 'Choose a due date from today to 4 months ahead.', too_many: 'This class already has 20 open homework tasks.',
    bad_title: 'Give the class test a title.', no_questions: 'Tick at least one question.', too_many_questions: 'A class test has at most 30 questions.' });
  const COURSE = { sci: 0, maths: 10, eng: 20 }, unitKey = (course, unit) => `stage${course}-unit${String(unit).padStart(2, '0')}`;
  const IDX = {}, unitsOf = course => IDX[course] = IDX[course] || fetch(`content/stage${course}.json`).then(r => r.json()).then(j => (j.units || []).filter(u => u.ready !== false)).catch(() => []);
  const courseName = c => (window.ReportCore ? ReportCore.courseName(c) : 'Stage ' + (c % 10));
  const isoDay = n => new Date(Date.now() + n * 864e5).toISOString().slice(0, 10);
  const day = t => (t ? new Date(t).toLocaleDateString(document.documentElement.lang === 'vi' ? 'vi-VN' : 'en-GB', { day: 'numeric', month: 'short', year: 'numeric' }) : '—');
  const csv = rows => rows.map(r => r.map(x => `"${String(x == null ? '' : x).replace(/"/g, '""')}"`).join(',')).join('\r\n');
  const download = (name, text) => { const a = el('a', { href: URL.createObjectURL(new Blob(['﻿' + text], { type: 'text/csv;charset=utf-8' })), download: name }); document.body.append(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500); };
  const table = (head, rows, id) => QE.wide(el('table', { class: 'grid admintable', id: id || null }, el('tr', {}, ...head.map(h => el('th', { scope: 'col' }, h))), ...rows));

  window.AtomicSchool = function ({ modal, toast, errText, wrong, $main, render, stay, band, fold, printQ }) {
    const S = { tab: 'classes', cls: null, made: null, madeFor: null, picks: {} };
    const msg = e => ERRS[e && e.code] || errText(e);
    const fail = (box, e, at = {}) => { const inp = at[e && e.code]; if (inp) { wrong(inp, msg(e)); return; } box.textContent = msg(e); box.hidden = false; };   // at: the field that a mistake belongs to
    const errEl = () => el('p', { class: 'err', role: 'alert', hidden: true });
    // questions that are picked and not set yet: closing the page would lose them, so the browser asks first
    window.addEventListener('beforeunload', ev => { if (Core.S.me && Core.S.me.user.id === S.uid && Object.values(S.picks).some(P => Object.values(P.ids).some(l => l.length))) { ev.preventDefault(); ev.returnValue = ''; } });

    // printable login slips: each slip is cut out and given to one student
    function printSlips(list, org, cls) {
      document.querySelectorAll('.slipsheet').forEach(x => x.remove());
      const sheet = el('div', { class: 'slipsheet', 'aria-hidden': 'true' }, ...list.map(s => el('div', { class: 'slip' },
        el('b', {}, s.name), el('span', {}, `${org.name}${cls ? ' · ' + cls.name : ''}`),
        el('span', {}, 'Go to camday.academy and log in with:'), el('span', { class: 'slipkey' }, 'Login: ', el('b', {}, s.login)), el('span', { class: 'slipkey' }, 'Password: ', el('b', {}, s.password)))));
      document.body.append(sheet); document.body.classList.add('printing-slips');
      const done = () => { document.body.classList.remove('printing-slips'); sheet.remove(); window.removeEventListener('afterprint', done); };
      window.addEventListener('afterprint', done); window.print(); setTimeout(done, 60000);
    }

    function madeCard(org, cls) {
      if (!S.made || S.madeFor !== (cls && cls.id)) return null;
      const list = S.made;
      return el('section', { class: 'card orgmade', id: 'orgMade' }, el('h3', { style: 'margin-top:0' }, `${list.length} new login${list.length === 1 ? '' : 's'}`),
        el('p', { class: 'muted' }, el('b', {}, 'Passwords are shown only now. '), 'Print the slips or download the list before you leave this page. A lost password can be reset later.'),
        table(['Name', 'Login', 'Password'], list.map(s => el('tr', {}, el('td', {}, s.name), el('td', { class: 'mono' }, s.login), el('td', { class: 'mono' }, s.password)))),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn small primary', type: 'button', id: 'orgSlips', onclick: () => printSlips(list, org, cls) }, 'Print login slips'),
          el('button', { class: 'btn small', type: 'button', id: 'orgCsv', onclick: () => download(`camday-logins-${org.slug}.csv`, csv([['Name', 'Login', 'Password'], ...list.map(s => [s.name, s.login, s.password])])) }, 'Download the list (CSV)'),
          el('button', { class: 'btn small ghost', type: 'button', onclick: () => { S.made = null; render(); } }, 'I have saved them')));
    }

    async function classView(me, id) {
      const org = me.org, manager = me.role === 'manager';
      const d = await Backend.org.cls(id), c = d.class, rows = d.students;
      const pct = s => { const it = s.units.reduce((n, u) => n + u.items, 0), dn = s.units.reduce((n, u) => n + u.done, 0); return it ? Math.round(100 * dn / it) : 0; };
      const unitAvg = {}; rows.forEach(s => s.units.forEach(u => { if (!u.items) return; const a = (unitAvg[u.unit] = unitAvg[u.unit] || [0, 0]); a[0] += u.done / u.items; a[1]++; }));
      const weak = Object.entries(unitAvg).map(([u, [t, n]]) => [u, t / n]).sort((a, b) => a[1] - b[1]).slice(0, 3);
      const unitName = u => { const m = String(u).match(/unit(\d+)$/); return m ? 'Unit ' + Number(m[1]) : u; };
      const out = [el('div', { class: 'btnrow between', style: 'margin:0 0 12px' },
        el('button', { class: 'btn small ghost', type: 'button', onclick: () => { S.cls = null; render(); } }, '‹ All classes'),
        el('button', { class: 'btn small', type: 'button', id: 'orgClassCsv', onclick: () => download(`camday-${org.slug}-${c.name}.csv`, csv([['Name', 'Login', 'Practice done %', 'Unit Tests passed', 'Last active'], ...rows.map(s => [s.name, `${s.login}@${org.slug}`, pct(s), s.tests_passed, s.last_active_at ? day(s.last_active_at) : ''])])) }, 'Download progress (CSV)')),
        el('h2', { style: 'margin:0 0 4px' }, `${c.name} · Stage ${c.stage}`),
        el('p', { class: 'muted', style: 'margin:0 0 16px' }, `${rows.length} student${rows.length === 1 ? '' : 's'}`, weak.length ? ['. Units to revise with the class: ', el('b', {}, weak.map(w => `${unitName(w[0])} (${Math.round(w[1] * 100)}%)`).join(', '))] : '')];
      const made = madeCard(org, c); if (made) out.push(made);
      out.push(...(await workCards(org, c)));
      const actions = s => el('td', { class: 'orgacts' },
        el('button', { class: 'btn small ghost', type: 'button', onclick: () => modal('Reset password?', `${s.name} gets a new password. The old one stops working.`, [{ t: 'Cancel', cls: 'ghost' },
          { t: 'Reset', cls: 'primary', on: async () => { try { const r = await Backend.org.resetPassword(s.learner_id); S.made = [{ name: s.name, login: r.login, password: r.password }]; S.madeFor = c.id; render(); } catch (e) { toast(msg(e)); } } }]) }, 'Reset password'),
        manager && me.classes.length > 1 ? el('select', { class: 'orgmove', 'aria-label': `Move ${s.name} to another class`, onchange: async ev => { const v = ev.target.value; if (!v) return; try { await Backend.org.move(s.learner_id, Number(v)); toast(`${s.name} moved`); stay(); } catch (e) { toast(msg(e)); } } },
          el('option', { value: '' }, 'Move to…'), ...me.classes.filter(k => k.id !== c.id).map(k => el('option', { value: String(k.id) }, `${k.name} · Stage ${k.stage}`))) : null,
        manager ? el('button', { class: 'btn small ghost danger', type: 'button', onclick: () => modal(`Remove ${s.name}?`, `This deletes ${s.name}'s login and all of their learning records. It cannot be undone. The seat becomes free again.`, [{ t: 'Keep', cls: 'ghost' },
          { t: `Remove ${s.name}`, cls: 'danger', on: async () => { try { await Backend.org.remove(s.learner_id); toast(`${s.name} removed`); stay(); } catch (e) { toast(msg(e)); } } }]) }, 'Remove') : null);
      out.push(rows.length ? table(['Name', 'Login', 'Practice done', 'Unit Tests passed', 'Last active', ''], rows.map(s => el('tr', {}, el('td', {}, el('b', {}, s.name)), el('td', { class: 'mono' }, `${s.login}@${org.slug}`),
        el('td', {}, el('span', { class: 'orgbar', style: `--p:${pct(s)}%` }), ` ${pct(s)}%`), el('td', {}, String(s.tests_passed)), el('td', {}, s.last_active_at ? day(s.last_active_at) : 'Not yet'), actions(s))), 'orgStudents')
        : el('p', { class: 'muted' }, 'No students in this class yet.'));
      if (manager) {
        const free = org.seats - org.used, P = S.picks[c.id], ta = el('textarea', { id: 'orgAddNames', rows: 6, placeholder: 'Nguyễn Minh An\nTrần Thu Hà\n…', 'aria-label': 'Student names, one per line', oninput: () => { P.names = ta.value; } }, P.names || ''), e = errEl(), yes = el('input', { type: 'checkbox', id: 'orgConsent' }), ai = el('input', { type: 'checkbox', id: 'orgConsentAi' });
        out.push(el('section', { class: 'card', style: 'margin-top:18px' }, el('h3', { style: 'margin-top:0' }, 'Add students'),
          el('p', { class: 'muted' }, 'One full name per line, family name first. Camday makes a login and a password for each student. ', el('b', {}, `${free} free seat${free === 1 ? '' : 's'}`), '.'),
          ta, el('label', { class: 'check' }, yes, el('span', {}, 'The school has the parents’ written agreement for these students to use Camday, and answers for it.')), el('label', { class: 'check' }, ai, el('span', {}, 'That agreement also covers the AI tutor, photos of working and the microphone.')),
          e, el('div', { class: 'btnrow' }, el('button', { class: 'btn primary', type: 'button', id: 'orgAddBtn', disabled: org.status !== 'active' || null, onclick: async ev => {
            const names = ta.value.split('\n').map(x => x.trim()).filter(Boolean); e.hidden = true; if (!names.length) { fail(e, { code: 'bad_names' }, { bad_names: ta }); return; }
            if (!yes.checked) { fail(e, { code: 'consent_first' }); yes.focus(); return; }
            const btn = ev.currentTarget; btn.disabled = true;
            try { const r = await Backend.org.addStudents(c.id, names, true, ai.checked); P.names = ''; S.made = r.students; S.madeFor = c.id; if (r.error) toast(`Stopped at ${r.at}: ${msg({ code: r.error })}`); render(); }
            catch (x) { btn.disabled = false; fail(e, x, { bad_names: ta }); } } }, 'Create logins'))));
      }
      return out;
    }

    // homework with each student's state, and the class's units weakest first (org_class_work)
    async function workCards(org, c) {
      const P = S.picks[c.id] = S.picks[c.id] || { ids: {} };   // what has been chosen, typed and ticked for this class stays until it is sent, whatever is drawn in between (PICK-KEEP-01)
      let w; try { w = await Backend.org.work(c.id); } catch (e) { return [el('section', { class: 'card hwcard', id: 'orgHomework' }, el('h3', {}, 'Homework'), el('p', { class: 'err', role: 'alert' }, msg(e)), el('button', { class: 'btn small', type: 'button', onclick: () => stay() }, 'Try again'))]; }
      const courses = org.subjects.map(k => c.stage + COURSE[k]), titles = {};
      await Promise.all(courses.map(async k => { (await unitsOf(k)).forEach(u => { titles[unitKey(k, u.n)] = u.t; }); }));
      const name = (k, n) => `${courseName(k)} · Unit ${n}`, td = isoDay(0);
      // a class test row: who has finished its questions and how many they got right first time
      const testRow = (h, i, late) => { const n = h.students.length, q = h.qids.length, fin = h.students.filter(x => (x.qdone || 0) >= q), on = h.students.filter(x => x.qdone);
        const avg = on.length ? Math.round(100 * on.reduce((a, x) => a + x.qright, 0) / on.reduce((a, x) => a + x.qdone, 0)) : null, left = h.students.filter(x => (x.qdone || 0) < q);
        return el('div', { class: 'hwrow ctrow' + (late ? ' late' : ''), style: `--d:${i}` },
          el('div', { class: 'hwhead' }, el('span', {}, el('span', { class: 'cttag' }, 'Class test'), ' ', el('b', {}, h.title), el('span', { class: 'muted' }, ` ${name(h.course, h.unit)} · ${q} questions`)),
            el('span', { class: 'hwdue' }, late ? 'Was due ' : 'Due ', day(h.due)),
            el('button', { class: 'frx', type: 'button', 'aria-label': `Delete class test ${h.title}`, onclick: () => modal('Delete this class test?', `${h.title} will disappear from your students’ Today list. Their answers stay in their practice.`, [{ t: 'Keep', cls: 'ghost' },
              { t: 'Delete', cls: 'danger', on: async () => { try { await Backend.org.deleteHomework(h.id); stay(); } catch (e) { toast(msg(e)); } } }]) }, '×')),
          el('div', { class: 'hwbar', role: 'img', 'aria-label': `${fin.length} of ${n} finished` }, el('i', { class: 'p', style: `width:${n ? 100 * fin.length / n : 0}%` }), el('i', { class: 's', style: `width:${n ? 100 * (on.length - fin.length) / n : 0}%` })),
          el('small', { class: 'muted' }, `${fin.length} of ${n} finished` + (avg == null ? '' : ` · ${avg}% right first time`)),
          on.length ? el('details', {}, el('summary', {}, 'Scores'), el('p', {}, h.students.filter(x => x.qdone).map(x => `${x.name}: ${x.qright}/${q}` + (x.qdone < q ? ` (${x.qdone} done)` : '')).join(' · '))) : null,
          left.length && n ? el('details', {}, el('summary', {}, `Who still needs to finish (${left.length})`), el('p', {}, left.map(x => x.name).join(', '))) : null); };
      const hw = w.homework.map((h, i) => { if (h.qids) return testRow(h, i, h.due < td); const n = h.students.length, p = h.students.filter(x => x.passed).length, st = h.students.filter(x => x.started && !x.passed).length, late = h.due < td;
        const left = h.students.filter(x => !x.passed);
        return el('div', { class: 'hwrow' + (late ? ' late' : ''), style: `--d:${i}` },
          el('div', { class: 'hwhead' }, el('span', {}, el('b', {}, name(h.course, h.unit)), titles[unitKey(h.course, h.unit)] ? el('span', { class: 'muted' }, ' ' + titles[unitKey(h.course, h.unit)]) : null),
            el('span', { class: 'hwdue' }, late ? 'Was due ' : 'Due ', day(h.due)),
            el('button', { class: 'frx', type: 'button', 'aria-label': `Delete homework ${name(h.course, h.unit)}`, onclick: () => modal('Delete this homework?', `${name(h.course, h.unit)} will disappear from your students’ Today list.`, [{ t: 'Keep', cls: 'ghost' },
              { t: 'Delete', cls: 'danger', on: async () => { try { await Backend.org.deleteHomework(h.id); stay(); } catch (e) { toast(msg(e)); } } }]) }, '×')),
          h.note ? el('p', { class: 'hwnote' }, h.note) : null,
          el('div', { class: 'hwbar', role: 'img', 'aria-label': `${p} of ${n} passed the Unit Test, ${st} started` }, el('i', { class: 'p', style: `width:${n ? 100 * p / n : 0}%` }), el('i', { class: 's', style: `width:${n ? 100 * st / n : 0}%` })),
          el('small', { class: 'muted' }, `${p} of ${n} passed the Unit Test · ${st} started · ${n - p - st} not started`),
          left.length && n ? el('details', {}, el('summary', {}, `Who still needs to do it (${left.length})`), el('p', {}, left.map(x => x.name + (x.started ? ' (started)' : '')).join(', '))) : null); });
      // the form: subject, unit, due date, a short note
      const subj = el('select', { id: 'hwCourse', 'aria-label': 'Subject' }, ...courses.map(k => el('option', { value: String(k) }, ['Science', 'Mathematics', 'English'][Math.floor(k / 10)])));
      const unit = el('select', { id: 'hwUnit', 'aria-label': 'Unit' }), due = el('input', { type: 'date', id: 'hwDue', min: td, max: isoDay(120), value: P.due || isoDay(7), 'aria-label': 'Due date' });
      const note = el('input', { type: 'text', id: 'hwNote', maxlength: 200, value: P.note || '', placeholder: 'A note for the class (optional)', 'aria-label': 'Note' }), e = errEl();
      const fill = async () => { const us = await unitsOf(Number(subj.value)); unit.replaceChildren(...us.map(u => el('option', { value: String(u.n) }, `Unit ${u.n}: ${u.t}`))); };
      if (P.course) subj.value = P.course; await fill(); if (P.unit) unit.value = P.unit;
      const keep = () => Object.assign(P, { course: subj.value, unit: unit.value, due: due.value, note: note.value });
      const form = el('div', { class: 'hwform', id: 'hwForm', oninput: keep }, el('div', { class: 'hwfields' }, subj, due, unit), note, e,
        el('div', { class: 'btnrow' }, el('button', { class: 'btn primary', type: 'button', id: 'hwSet', onclick: async ev => { e.hidden = true; const btn = ev.currentTarget; btn.disabled = true;
          try { await Backend.org.setHomework(c.id, subj.value, unit.value, due.value, note.value); P.note = ''; toast('Homework set'); render(); } catch (x) { btn.disabled = false; fail(e, x, { bad_due: due }); } } }, 'Set homework'),
          el('button', { class: 'btn', type: 'button', id: 'ctOpen', 'aria-expanded': 'false', onclick: () => { P.open = builder.hidden; show(); } }, 'Create a class test')));
      // class test builder: the unit's practice questions (Core, Practice, Challenge), tick up to 30, a title, the same due date
      const builder = el('div', { class: 'ctbuild', id: 'ctBuilder', hidden: true }), ctTitle = el('input', { type: 'text', id: 'ctTitle', maxlength: 80, 'aria-label': 'Class test title' }), ctErr = errEl();
      const ctList = el('div', { class: 'ctlist', role: 'group', 'aria-label': 'List of questions' }), ctCount = el('b', { 'aria-live': 'polite' }, '0'), ctRest = el('p', { class: 'muted', id: 'ctRest', hidden: true });
      ctTitle.oninput = () => { P.title = ctTitle.value; };
      const LVL = { req: 'Core', prac: 'Practice', adv: 'Challenge' };
      async function loadQs() {
        const n = Number(unit.value), key = unitKey(subj.value, n), mine = () => key === unitKey(subj.value, unit.value); ctTitle.value = P.title || `Unit ${n} class test`; ctList.replaceChildren(el('p', { class: 'muted' }, 'Loading the questions…'));
        let u; try { u = await fetch(`content/${key}.json`).then(r => r.json()); } catch (x) { if (mine()) ctList.replaceChildren(el('p', { class: 'err' }, 'The questions could not load. Try again.'), el('button', { class: 'btn small', type: 'button', onclick: loadQs }, 'Try again')); return; }
        if (!mine()) return;   // another unit was chosen meanwhile
        const qs = (u.sections || []).flatMap(sc => ['req', 'prac', 'adv'].flatMap(lv => (sc[lv] || []).filter(q => !StudyCore.oneAnswer(q)).map(q => ({ q, sid: sc.id, lv }))));   // "say it" and "spell it" of English 1–2 need the tap room
        const was = P.ids[key] || [], upd = () => { const on = P.ids[key] = [...ctList.querySelectorAll('input:checked')].map(b => b.value), rest = Object.values(P.ids).flat().length - on.length; if (on.length) ctErr.hidden = true; ctCount.textContent = String(on.length); ctList.querySelectorAll('input:not(:checked)').forEach(b => { b.disabled = on.length >= 30; });
          ctRest.hidden = !rest; ctRest.textContent = `${rest} more picked in another unit. A class test has the questions of one unit.`; };
        // the whole question as on paper, with its picture, its table and its answers; the pictures are drawn when the list comes near them
        const draw = new IntersectionObserver(seen => seen.forEach(x => { if (!x.isIntersecting) return; draw.unobserve(x.target); const i = Number(x.target.dataset.i); x.target.querySelector('.ctw').replaceChildren(printQ(qs[i].q, i + 1)); }), { root: ctList, rootMargin: '900px' });
        ctList.replaceChildren(...qs.map(({ q, sid, lv }, i) => el('label', { class: 'ctq', 'data-i': i }, el('input', { type: 'checkbox', value: q.id, checked: was.includes(q.id), onchange: upd }),
          el('span', {}, el('small', { class: 'muted' }, `${sid} · ${LVL[lv]}`), el('div', { class: 'ctw', 'data-notr': '' }, q.prompt)))));
        ctList.scrollTop = 0; ctList.querySelectorAll('.ctq').forEach(x => draw.observe(x)); upd();
      }
      const turn = () => { keep(); if (!builder.hidden) loadQs(); }, show = () => { builder.hidden = !P.open; form.querySelector('#ctOpen').setAttribute('aria-expanded', String(!!P.open)); turn(); };
      unit.onchange = turn; subj.onchange = async () => { await fill(); turn(); };
      builder.append(el('p', { class: 'muted' }, 'Pick questions from the unit chosen above. Students answer them in Camday; you see who finished and their scores here.'),
        el('label', { class: 'ctl' }, 'Title', ctTitle), el('p', { class: 'ctsel' }, ctCount, ' of 30 questions picked'), ctRest, ctList, ctErr,
        el('div', { class: 'btnrow' }, el('button', { class: 'btn primary', type: 'button', id: 'ctSet', onclick: async ev => { ctErr.hidden = true; const btn = ev.currentTarget; btn.disabled = true;
          try { await Backend.org.setTest(c.id, subj.value, unit.value, due.value, ctTitle.value, [...ctList.querySelectorAll('input:checked')].map(b => b.value)); delete P.ids[unitKey(subj.value, unit.value)]; P.title = ''; P.open = false; toast('Class test set'); render(); }
          catch (x) { btn.disabled = false; fail(ctErr, x, { bad_title: ctTitle, bad_due: due }); } } }, 'Set class test')));
      form.append(builder); if (P.open) show();
      const pick = (k, n) => { subj.value = String(k); fill().then(() => { unit.value = String(n); turn(); form.scrollIntoView({ behavior: 'smooth', block: 'center' }); unit.focus(); }); };
      const hwCard = el('section', { class: 'card hwcard', id: 'orgHomework' }, el('h3', {}, 'Homework'),
        hw.length ? el('div', { class: 'hwlist' }, ...hw) : el('p', { class: 'muted' }, 'No homework yet. Set a unit, and it appears on each student’s Today list.'), form);
      // the class's units: first-try accuracy in practice and the Unit Test average, weakest first
      const band = v => (v == null ? '' : v >= 80 ? 'strong' : v >= 60 ? 'ok' : 'weak');
      const rows = w.units.filter(u => u.first != null || u.tested);
      const gapCard = el('section', { class: 'card hwcard', id: 'orgGaps' }, el('h3', {}, 'Where the class needs help'),
        rows.length ? el('p', { class: 'muted' }, 'Right first time in practice, and the average of each student’s best Unit Test. Weakest first.') : el('p', { class: 'muted' }, 'Nothing yet – this fills in once students have practised a unit.'),
        ...rows.slice(0, 8).map((u, i) => { const m = u.unit.match(/^stage(\d+)-unit(\d+)$/), k = Number(m[1]), n = Number(m[2]);
          return el('div', { class: 'gaprow ' + band(u.first), style: `--d:${i}` }, el('span', {}, el('b', {}, name(k, n)), titles[u.unit] ? el('small', { class: 'muted' }, ' ' + titles[u.unit]) : null, el('br'), el('small', { class: 'muted' }, `${u.started} started${u.tested ? ` · ${u.tested} took the Unit Test` : ''}`)),
            el('span', { class: 'gapnum' }, el('b', {}, u.first == null ? '–' : `${u.first}%`), el('small', {}, 'first time')),
            el('span', { class: 'gapnum' }, el('b', {}, u.test == null ? '–' : `${u.test}%`), el('small', {}, 'Unit Test')),
            courses.includes(k) ? el('button', { class: 'btn small', type: 'button', onclick: () => pick(k, n) }, 'Set as homework') : null); }));
      return [el('div', { class: 'hwgrid' }, hwCard, gapCard)];
    }
    function classesTab(me) {
      const manager = me.role === 'manager', org = me.org;
      const cards = me.classes.map(c => el('button', { class: 'card lift orgclass', type: 'button', onclick: () => { S.cls = c.id; S.made = null; render(); } },
        el('b', {}, c.name), el('span', {}, `Stage ${c.stage}`), el('span', { class: 'muted' }, `${c.count} student${c.count === 1 ? '' : 's'}${c.teacher ? ' · ' + c.teacher : ''}`)));
      const out = [cards.length ? el('div', { class: 'orgclasses', id: 'orgClasses' }, ...cards) : el('p', { class: 'muted', id: 'orgClasses' }, manager ? 'No classes yet. Make the first one below.' : 'No class is given to you yet. Ask your school manager.')];
      if (manager) {
        const nm = el('input', { id: 'orgClassName', placeholder: 'e.g. 7A', maxlength: 60, 'aria-label': 'Class name' });
        const stg = el('select', { id: 'orgClassStage', 'aria-label': 'Stage' }, ...[1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => el('option', { value: String(n) }, 'Stage ' + n)));
        const tch = el('select', { id: 'orgClassTeacher', 'aria-label': 'Teacher' }, el('option', { value: '' }, 'No teacher yet'), ...me.teachers.map(t => el('option', { value: t.user_id }, t.email + (t.role === 'manager' ? ' (manager)' : ''))));
        const e = errEl();
        out.push(el('section', { class: 'card', style: 'margin-top:18px' }, el('h3', { style: 'margin-top:0' }, 'New class'),
          el('div', { class: 'orgform' }, el('label', {}, 'Name', nm), el('label', {}, 'Stage', stg), el('label', {}, 'Teacher', tch)), e,
          el('button', { class: 'btn primary', type: 'button', id: 'orgClassSave', onclick: async ev => { const btn = ev.currentTarget; btn.disabled = true; try { e.hidden = true; await Backend.org.saveClass({ name: nm.value, stage: stg.value, teacherId: tch.value || null }); toast('Class made'); render(); } catch (x) { btn.disabled = false; fail(e, x, { bad_class: nm }); } } }, 'Make the class')));
      }
      return out;
    }

    function teachersTab(me) {
      const em = el('input', { id: 'orgTeacherEmail', type: 'email', placeholder: 'teacher@school.edu.vn', 'aria-label': 'Teacher e-mail' }), e = errEl(), shown = el('div', { id: 'orgTeacherMade' });
      const list = o => table(['E-mail', 'Role'], o.teachers.map(t => el('tr', {}, el('td', {}, t.email), el('td', {}, t.role === 'manager' ? 'Manager' : 'Teacher'))), 'orgTeachers'), people = el('div', {}, list(me));
      return [people,
        el('section', { class: 'card', style: 'margin-top:18px' }, el('h3', { style: 'margin-top:0' }, 'Add a teacher'),
          el('p', { class: 'muted' }, 'The teacher logs in with this e-mail and sees only the classes you give them.'), el('div', { class: 'orgform' }, el('label', {}, 'E-mail', em)), e,
          el('button', { class: 'btn primary', type: 'button', id: 'orgTeacherAdd', onclick: async ev => { const btn = ev.currentTarget; btn.disabled = true; try { e.hidden = true; const r = await Backend.org.addTeacher(em.value); em.value = '';
            shown.replaceChildren(el('div', { class: 'banner info', role: 'status', style: 'margin-top:12px' }, el('span', {}, 'Login for ', el('b', {}, r.email), ' – password ', el('b', { class: 'mono' }, r.password), '. Shown only now: give it to the teacher. For a new one, the teacher uses “Forgotten your password?” on the log-in page.')));
            Core.S.org = await Backend.org.me(); people.replaceChildren(list(Core.S.org)); } catch (x) { fail(e, x, { bad_email: em, email_taken: em }); } btn.disabled = false; } }, 'Add teacher'), shown)];
    }

    function licenceTab(me) {
      const o = me.org;
      return [el('section', { class: 'card', id: 'orgLicence' }, el('h3', { style: 'margin-top:0' }, 'Licence'),
        el('p', {}, el('b', {}, `${o.used} of ${o.seats}`), ' student logins used · plan ', el('b', {}, TERM[o.term]), ' · subjects ', el('b', {}, o.subjects.map(s => SUBJ[s]).join(', ')), '.'),
        el('p', {}, o.status === 'active' ? ['Open until ', el('b', {}, day(o.expires_at)), '. Students keep their progress when the licence is renewed.'] : ['The licence ended on ', el('b', {}, day(o.expires_at)), '. The students’ courses are closed; their progress is kept.']),
        el('p', { class: 'muted' }, 'More seats, another subject or a renewal: write to ', el('a', { href: `mailto:${(window.ATOMIC_CONFIG || {}).supportEmail || 'support@camday.academy'}` }, (window.ATOMIC_CONFIG || {}).supportEmail || 'support@camday.academy'), '.'))];
    }

    async function view() {
      const m = $main();
      if (!Core.S.me || !Backend.org) { location.replace('#signin'); return; }
      if (S.uid !== Core.S.me.user.id) Object.assign(S, { uid: Core.S.me.user.id, tab: 'classes', cls: null, made: null, madeFor: null, picks: {} });   // another person signed in on this tab: forget the last one's passwords
      const me = await Backend.org.me(); Core.S.org = me;   // no answer is not "no school": the page then says that it could not load
      if (!me) { m.append(el('section', { class: 'card narrow' }, el('h1', {}, 'My school'), el('p', {}, 'This area is for schools, centres and teachers who use Camday with their students.'), el('a', { class: 'btn primary', href: '#schools' }, 'Camday for schools'))); return; }
      const o = me.org, manager = me.role === 'manager';
      m.append(el('div', { class: 'adhead', id: 'orgHead' }, el('div', {}, el('span', { class: 'eyebrow' }, (KIND[o.kind] || 'School').toUpperCase() + (manager ? ' · MANAGER' : ' · TEACHER')), el('h1', { style: 'margin:0' }, o.name)),
        el('span', { class: 'orgseats' }, el('b', {}, `${o.used} / ${o.seats}`), ' seats')));
      if (o.status !== 'active') m.append(el('div', { class: 'banner adv', id: 'orgEnded', role: 'alert' }, el('b', {}, 'Licence ended. '), `It ended on ${day(o.expires_at)}. Students cannot open their courses until it is renewed. Contact Camday to renew.`));
      if (S.cls && !me.classes.some(c => c.id === S.cls)) S.cls = null;
      if (S.cls) { m.append(...[].concat(await classView(me, S.cls))); return; }
      const tabs = [['classes', 'Classes'], ...(manager ? [['teachers', 'Teachers']] : []), ['licence', 'Licence']]; if (!tabs.some(t => t[0] === S.tab)) S.tab = 'classes';
      m.append(el('div', { class: 'btnrow adtabs', role: 'tablist' }, ...tabs.map(([k, t]) => el('button', { class: 'chip' + (S.tab === k ? ' on' : ''), type: 'button', role: 'tab', id: 'orgTab-' + k, 'aria-selected': String(S.tab === k), onclick: () => { S.tab = k; render(); } }, t))));
      m.append(...{ classes: classesTab, teachers: teachersTab, licence: licenceTab }[S.tab](me));
    }

    // public page
    function forSchools() {
      const m = $main(); const e = errEl(), checks = [];
      // each mistake is named at its own field, in the language of the page (the bubbles of the browser speak the language of the browser)
      const f = (label, input, ok, say) => { const note = el('small', { class: 'err', id: input.id + 'Err', hidden: true }, say);
        const check = () => { const bad = !ok(input.value.trim()); note.hidden = !bad; input.setAttribute('aria-invalid', String(bad)); if (bad) input.setAttribute('aria-describedby', note.id); else input.removeAttribute('aria-describedby'); return bad ? input : null; };
        if (ok) { checks.push(check); input.addEventListener('input', () => { if (!note.hidden) check(); }); }
        return el('label', {}, el('span', {}, label, input.required ? ' *' : ''), input, ok ? note : null); };
      const org = el('input', { id: 'orgReqOrg', maxlength: 120, required: true }), kind = el('select', { id: 'orgReqKind' }, ...Object.entries(KIND).map(([k, v]) => el('option', { value: k }, v)));
      const name = el('input', { id: 'orgReqName', maxlength: 80, autocomplete: 'name', required: true }), email = el('input', { id: 'orgReqEmail', type: 'email', maxlength: 200, autocomplete: 'email', required: true });
      const phone = el('input', { id: 'orgReqPhone', type: 'tel', maxlength: 40, autocomplete: 'tel' }), seats = el('input', { id: 'orgReqSeats', type: 'number', min: 50, value: '50', required: true }), note = el('textarea', { id: 'orgReqMsg', rows: 3, maxlength: 2000 });
      const done = el('div', { id: 'orgReqDone', hidden: true, class: 'banner info', role: 'status', tabindex: '-1', style: 'margin-bottom:18px' }, el('b', {}, 'Thank you. '), 'Camday answers by e-mail with a quote.');
      const send = el('button', { class: 'btn gold', type: 'submit', id: 'orgReqSend' }, 'Send');
      const form = el('form', { class: 'card', id: 'orgReqForm', novalidate: true, onsubmit: async ev => { ev.preventDefault(); e.hidden = true;
        const bad = checks.map(c => c()).find(Boolean); if (bad) { bad.focus(); return; }
        send.disabled = true;   // a second press while the first is on its way sent the request twice
        try { await Backend.org.request({ org: org.value, kind: kind.value, name: name.value, email: email.value, phone: phone.value, seats: seats.value, message: note.value }); }
        catch (x) { send.disabled = false; fail(e, x); return; }
        form.hidden = true; done.hidden = false; done.focus({ preventScroll: true }); done.scrollIntoView({ block: 'center' }); } },   // the page is shorter without the form: the thank-you stood above the screen (THANKS-SEEN-01)
        el('h2', { style: 'margin-top:0' }, 'Ask for a quote'), el('p', { class: 'muted' }, 'Fields with * are needed.'), el('div', { class: 'orgform' }, f('School or centre', org, v => v.length > 1, 'Write the name of the school or centre.'), f('Type', kind), f('Number of students', seats, v => v >= 50, 'Camday for schools starts at 50 students.'), f('Your name', name, v => v.length > 1, 'Write your name.'),
          f('Phone (optional)', phone, v => !v || /^[+\d(][\d\s().-]{5,}$/.test(v), 'Write the phone number in digits.'), f('E-mail', email, v => /^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(v), 'Write your e-mail address, for example hoa@school.edu.vn.'),
          f('Anything else (optional)', note)), e, send);
      const next = fold('What happens next', null, el('ol', { id: 'orgNext' }, ...['Camday sends you a quote by e-mail.', 'After the payment Camday opens your school and gives the manager a login.', 'The manager makes the classes, adds the teachers and pastes the class lists. Every student then has a login.'].map(t => el('li', {}, t))));
      const item = (icon, t, d) => el('li', {}, el('span', { class: 'sch-i', 'aria-hidden': 'true' }, CamEmoji.el(icon, 40)), el('div', {}, el('h3', {}, t), el('p', {}, d)));
      m.append(el('section', { id: 'forSchools' },
        band({ title: 'Camday for your students', sub: 'The full course of their stage for every student, and the whole class in one place. From 50 student accounts.', who: 'teacher', act: el('button', { type: 'button', class: 'btn', onclick: () => { form.scrollIntoView({ block: 'center' }); org.focus({ preventScroll: true }); } }, 'Ask for a quote') }),
        el('div', { class: 'card schwhat' }, el('ul', { class: 'schlist' }, item('clipboard', 'Logins in one go', 'Paste the class list. Camday makes a login and a password for every student, with slips to print. No student e-mail needed.'),
          item('target', 'See the whole class', 'Practice done, Unit Tests passed and the units the class finds hardest – for each class, with a CSV download.'),
          item('pencil', 'Teachers and classes', 'Add your teachers and choose one for each class. They see only their own students, set units as homework and build class tests.'),
          item('medal', 'The full course', 'Every lesson, the Unit Tests and the exam papers of the stage, an experiment for every Science unit, and lesson books from Stage 3 (English: from Stage 6). The 1-year licence adds Tutor Camday, where the parents agree to the AI.')),
          el('p', { class: 'muted' }, el('span', {}, 'The logins of teachers and managers set work and show results; they do not open the lessons.'), ' ', el('span', {}, 'Prices depend on the number of students and the plan (6 months or 1 year). Payment by bank transfer against an invoice.'))),
        el('div', { class: 'schask' }, form, done), next));
    }

    // admin console tab
    async function adminTab(B) {
      const [orgs, reqs] = await Promise.all([B.orgs(), B.orgRequests()]);
      const open = reqs.filter(r => r.status === 'open');
      const e = errEl(), shown = el('div', { id: 'adOrgMade' });
      const inp = (id, attrs) => el('input', Object.assign({ id }, attrs || {}));
      const nm = inp('adOrgName', { maxlength: 120 }), slug = inp('adOrgSlug', { maxlength: 20, placeholder: 'abcschool' }), mail = inp('adOrgMail', { type: 'email' }), seats = inp('adOrgSeats', { type: 'number', min: 50, value: '50' });
      const kind = el('select', { id: 'adOrgKind' }, ...Object.entries(KIND).map(([k, v]) => el('option', { value: k }, v)));
      const term = el('select', { id: 'adOrgTerm' }, el('option', { value: '12m' }, '1 year'), el('option', { value: '6m' }, '6 months'));
      const subs = Object.entries(SUBJ).map(([k, v]) => el('label', { class: 'chk' }, el('input', { type: 'checkbox', value: k, checked: true, class: 'adOrgSub' }), ' ' + v));
      const edit = o => { const s2 = el('input', { type: 'number', min: Math.max(50, o.used), value: String(o.seats) }), ex = el('input', { type: 'date', value: String(o.expires_at).slice(0, 10) });
        const st = el('select', {}, el('option', { value: 'active' }, 'Active'), el('option', { value: 'expired' }, 'Ended')); st.value = o.status;
        const t2 = el('select', {}, el('option', { value: '12m' }, '1 year'), el('option', { value: '6m' }, '6 months')); t2.value = o.term;
        modal(`Licence: ${o.name}`, el('div', { class: 'orgform' }, el('label', {}, 'Seats', s2), el('label', {}, 'Plan', t2), el('label', {}, 'Open until', ex), el('label', {}, 'Status', st)), [{ t: 'Cancel', cls: 'ghost' },
          { t: 'Save', cls: 'primary', on: async () => { try { await B.orgSave({ ...o, seats: s2.value, term: t2.value, status: st.value, expires_at: new Date(ex.value + 'T23:59:59').toISOString() }); toast('Licence saved'); render(); } catch (x) { toast(msg(x)); return true; } } }]); };
      return [
        el('h3', {}, `Requests from schools${open.length ? ` (${open.length} new)` : ''}`),
        reqs.length ? table(['When', 'School', 'Person', 'Students', 'Message', ''], reqs.map(r => el('tr', { class: r.status === 'done' ? 'muted' : '' }, el('td', {}, day(r.created_at)), el('td', {}, el('b', {}, r.org_name), el('br'), KIND[r.kind] || r.kind),
          el('td', {}, r.person, el('br'), el('a', { href: 'mailto:' + r.email }, r.email), r.phone ? [el('br'), r.phone] : ''), el('td', {}, r.seats == null ? '—' : String(r.seats)), el('td', {}, r.message || ''),
          el('td', {}, r.status === 'open' ? el('button', { class: 'btn small', type: 'button', onclick: async () => { await B.orgRequestDone(r.id); render(); } }, 'Done') : 'Done'))), 'adOrgReqs') : el('p', { class: 'muted', id: 'adOrgReqs' }, 'No requests yet.'),
        el('h3', {}, 'Schools'),
        orgs.length ? table(['School', 'Login code', 'Seats used', 'Plan', 'Open until', 'Manager', ''], orgs.map(o => el('tr', {}, el('td', {}, el('b', {}, o.name), el('br'), KIND[o.kind]), el('td', { class: 'mono' }, o.slug),
          el('td', {}, `${o.used} / ${o.seats}`), el('td', {}, TERM[o.term] + ' · ' + o.subjects.map(s => SUBJ[s]).join(', ')), el('td', {}, (o.status === 'active' ? '' : 'Ended · ') + day(o.expires_at)), el('td', {}, (o.managers || []).join(', ')),
          el('td', {}, el('button', { class: 'btn small', type: 'button', onclick: () => edit(o) }, 'Edit licence')))), 'adOrgs') : el('p', { class: 'muted', id: 'adOrgs' }, 'No schools yet.'),
        el('section', { class: 'card', style: 'margin-top:18px' }, el('h3', { style: 'margin-top:0' }, 'Open a school'),
          el('p', { class: 'muted' }, 'After the school has paid. The login code goes after the student logins (an.nguyen@code). The manager password is shown once.'),
          el('div', { class: 'orgform' }, el('label', {}, 'Name', nm), el('label', {}, 'Type', kind), el('label', {}, 'Login code (3–20 letters or digits)', slug), el('label', {}, 'Manager e-mail', mail), el('label', {}, 'Seats (at least 50)', seats), el('label', {}, 'Plan', term)),
          el('div', { class: 'btnrow' }, ...subs), e,
          el('button', { class: 'btn primary', type: 'button', id: 'adOrgCreate', onclick: async ev => { const btn = ev.currentTarget; e.hidden = true;
            const bad = [[nm, v => v.length > 1, 'Write the name of the school.'], [slug, v => /^[a-z0-9]{3,20}$/i.test(v), 'Use 3 to 20 letters or digits, without spaces.'], [mail, v => /^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(v), ERRS.bad_email], [seats, v => v >= 50 && v <= 5000, 'A school has 50 to 5000 seats.']].filter(([i, ok]) => !ok(i.value.trim())).reverse();
            if (bad.length) { bad.forEach(([i, , say]) => wrong(i, say)); return; }
            btn.disabled = true;   // a second press covered the password of the first with "code already used"
            try { const r = await B.orgCreate({ name: nm.value, kind: kind.value, slug: slug.value, manager_email: mail.value, seats: Number(seats.value), term: term.value, subjects: [...document.querySelectorAll('.adOrgSub:checked')].map(x => x.value) });
              shown.replaceChildren(el('div', { class: 'banner info', role: 'status' }, el('span', {}, 'School opened. Manager login ', el('b', {}, r.manager.email), ' – password ', el('b', { class: 'mono', id: 'adOrgPw' }, r.manager.password), '. Shown only now.')));
              const list = await B.orgs(); toast(`${list.length} school${list.length === 1 ? '' : 's'}`); } catch (x) { fail(e, x, { slug_taken: slug, email_taken: mail }); } btn.disabled = false; } }, 'Open the school'), shown)];
    }

    return { view, forSchools, adminTab };
  };
})();
