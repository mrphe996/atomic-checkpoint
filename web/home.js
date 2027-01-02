/* The introduction page (#welcome), new since 1 January 2027 (chosen by the owner beside the one before, which is in the history of this file).
   One choice: the stage, then the subject. It shows the first lesson of Unit 3 of exactly that course, and the one yellow button of the page opens it. Below: the whole of Unit 3, which is open to everybody, a question to answer here, the course as an open exercise book, what is free.
   Numbers: content/stats.json; questions: content/home-try.json (both made by tools/build_stats.py); units: content/stage<g>.json. What a visitor may open is decided by shared/test-rules.js (GUEST_UNITS), for the app and for the film gate.
   AtomicHome(helpers of web/app.js) → { view } */
window.AtomicHome = function ({ UI, go, $main, openPreview, unitIcon, faq, langPick, castOf }) {
  const { el } = QE, emo = (n, size) => CamEmoji.el(n, size), SUBJ = [[0, 'Science', 'microscope'], [10, 'Mathematics', 'ruler'], [20, 'English', 'book']], ALL = [1, 2, 3, 4, 5, 6, 7, 8, 9];
  const name = g => `${SUBJ[Math.floor(g / 10)][1]} Stage ${g % 10}`, num = n => n.toLocaleString(document.documentElement.lang === 'vi' ? 'vi-VN' : 'en-GB'), isOpen = g => Core.STAGES.includes(g) && !Core.stageLocked(g);
  const get = f => fetch(f).then(r => { if (!r.ok) throw new Error(f); return r.json(); }), cast = g => (g % 10 < 7 ? '' : castOf(g % 10)[Math.floor(g / 10)]);
  const clock = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`, length = f => clock(Math.round((f.cover || {}).to || f.dur));   // as the course page says it (filmSec in web/app.js)
  const fail = () => [el('p', {}, 'This part did not load.'), el('button', { type: 'button', class: 'btn small', onclick: () => go(location.hash.slice(1) || 'welcome') }, 'Try again')];
  let S = null, TRY = null, live = null, here = false;   // live: the picture game that is running; it falls silent when another course is chosen or the page is left
  const quiet = () => { const x = live; live = null; if (x) x.stop(); if (window.Primary) Primary.stop(); };
  addEventListener('hashchange', () => { if (here) { here = false; quiet(); } });   // only on the way out of this page: a listening paper elsewhere keeps its sound
  // Back returns to the same course and the same place: both are kept with the address, in the history of the browser
  let kept = ''; const keep = () => { const home = here && { sub: UI.home.sub, n: UI.home.n, y: scrollY }, now = JSON.stringify(home); if (here && now !== kept) { kept = now; history.replaceState({ ...history.state, home }, ''); } }; document.addEventListener('click', keep, true);   // only what is new: Safari allows a hundred writes in ten seconds, and a child taps fast in the picture game (TAP-STATE-01)

  function view() {
    quiet(); here = true; kept = ''; const was = (history.state || {}).home, SEL = UI.home = was || UI.home || { sub: 0, n: 1 }, G = () => SEL.sub + SEL.n;
    const m = $main(), wrap = document.getElementById('wrap'); wrap.classList.add('landing', 'h2-page'); wrap.classList.remove('s79');   // also for a visitor who has opened a lesson of Stage 7 to 9: yellow is the lesson of the page, nothing else
    document.querySelector('header.top').classList.add('h2-bar');   // one yellow button a page: "Sign up free" is white here

    /* ---- the first screen: the choice, and the lesson of that course in its world ---- */
    const tiles = ALL.map(n => el('button', { type: 'button', class: 'h2-tile', 'data-n': n, onclick: () => choose({ n }) }, el('span', { class: 'h2-pic' + (n > 6 ? ' sq' : ''), 'aria-hidden': 'true' }), el('b', {}, `Stage ${n}`), el('small', {}, `age ${n === 1 ? 4 : n + 4} to ${n + 5}`)));
    const tabs = SUBJ.map(([k, t, i]) => el('button', { type: 'button', class: 'h2-tab', 'data-sub': k, onclick: () => choose({ sub: k }) }, emo(i, 28), el('span', {}, t)));
    const still = el('img', { alt: '' }), title = el('b', { class: 'h2-name', id: 'h2Name', 'data-notr': '' }), time = el('span', {}), label = el('span', { id: 'h2Label' }, 'Loading…');
    const open = el('button', { type: 'button', class: 'h2-card', id: 'h2Open', 'aria-labelledby': 'h2Label h2Name', disabled: true, onclick: () => openPreview(G(), S.courses[G()].u3.l[0][0]) },
      el('span', { class: 'h2-film' }, still, el('span', { class: 'h2-play', 'aria-hidden': 'true', html: '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="30.5" fill="rgb(255,229,85)" stroke="rgb(34,34,34)" stroke-width="3"/><path d="M25 18.5l22 13.5-22 13.5z" fill="rgb(34,34,34)"/></svg>' })),
      el('span', { class: 'h2-text' }, title, el('span', { class: 'h2-part' }, emo('play', 24), el('span', {}, el('b', {}, 'Watch'), ' ', time), el('small', {}, 'In the lesson the film stops to ask questions.')), el('span', { class: 'h2-part' }, emo('pencil', 24), el('b', {}, 'Practice'), el('small', {}, 'Questions with hints, free'))),
      el('span', { class: 'h2-go' }, label, el('span', { 'aria-hidden': 'true' }, '→')));
    const ground = el('span', { class: 'h2-ground', 'aria-hidden': 'true' }), host = el('span', { class: 'h2-host', 'aria-hidden': 'true' }), show = el('div', { class: 'h2-show' }, ground, el('div', { class: 'h2-in' }, open, host)), said = el('p', { class: 'sr-only', role: 'status' });
    const top = el('section', { class: 'h2-top' }, el('div', { class: 'h2-pick', id: 'lpSel' }, el('div', { class: 'h2-head' }, el('h1', {}, 'Choose your stage'), langPick(true), el('p', {}, 'Watch a lesson, then try its questions. No account needed.')),
      el('div', { class: 'h2-stages', role: 'group', 'aria-label': 'Choose your stage' }, el('span', { class: 'h2-lab' }, 'Cambridge Primary'), ...tiles.slice(0, 6), el('span', { class: 'h2-lab' }, 'Cambridge Lower Secondary'), ...tiles.slice(6)),
      el('div', { class: 'h2-tabs', role: 'group', 'aria-label': 'Subject' }, ...tabs)), show, said);
    wrap.before(top);

    const press = (b, on) => { b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); };   // the buttons stay the same ones, so the keyboard keeps its place
    let drawn = null;
    const tell = () => {
      const g = G(), W = Islands.world(g), T = W && Islands.theme(W);
      tiles.forEach((b, i) => { const k = SEL.sub + ALL[i]; press(b, ALL[i] === SEL.n); b.disabled = !isOpen(k); if (drawn !== SEL.sub) b.querySelector('.h2-pic').innerHTML = Islands.scene(k, cast(k)); }); drawn = SEL.sub;   // innerHTML: el() would turn the blues of a world into the greys of the site
      tabs.forEach((b, i) => press(b, SUBJ[i][0] === SEL.sub));
      top.style.setProperty('--sea', T ? T.bg : 'rgb(234,240,255)'); top.classList.toggle('sq', !T); top.classList.toggle('night', !!T && T.pat === 'stars'); ground.innerHTML = Islands.sea(g, 1440, 460); host.innerHTML = Islands.scene(g, cast(g));
      if (!S) return; const { l: [[id, t]], f } = S.courses[g].u3; still.src = f.poster; title.textContent = `${id} ${t}`; time.textContent = length(f); label.textContent = `Open lesson ${id} free`; open.disabled = false; said.textContent = name(g);
    };

    /* ---- below: the open unit, a question of its first lesson, the course, what is free ---- */
    const all = el('section', { id: 'h2Unit' }), ask = el('section'), book = el('section', { class: 'h2-book' }), more = faq(); more.classList.add('h2-faq');
    m.append(all, ask, book, ways(), more);
    const draw = async () => { quiet(); if (!S) return; const g = G(); unit(all, g); practise(ask, g); const idx = await get(`content/stage${g}.json`).catch(() => null); if (g === G() && here) course(book, g, idx); };
    function choose(p) { const g0 = G(); Object.assign(SEL, p); if (!isOpen(G())) SEL.n = ALL.slice().sort((a, b) => Math.abs(a - SEL.n) - Math.abs(b - SEL.n)).find(k => isOpen(SEL.sub + k)) || SEL.n; if (G() !== g0) { tell(); draw(); } keep(); }
    tell();
    (async () => { if (!S) [S, TRY] = await Promise.all([get('content/stats.json'), get('content/home-try.json')]); if (!here) return; tell(); await draw(); if (was && was.y && here) scrollTo(0, was.y); })()
      .catch(e => { console.error('home', e); show.replaceChildren(el('div', { class: 'h2-in' }, el('div', { class: 'h2-fail' }, ...fail()))); });
  }

  /* ---------- the whole of Unit 3, open to everybody: each lesson with its own picture, as the course shows it, and in Science the experiment ---------- */
  function unit(sec, g) {
    const u = S.courses[g].u3, W = Islands.world(g), scene = p => { const one = typeof p === 'string' ? '@' + CamEmoji.name(p) : !p.of && p.art[0][0]; return AtomicFig.get('scene', { ...(one ? { art: [[one, 240, 165, 220]] } : p), h: 330 }).svg; };   // as high as its box, and no words in a picture this small
    const row = (pic, name, facts, room, id = '3.1') => el('li', {}, el('button', { type: 'button', onclick: () => openPreview(g, id, room) }, pic, el('span', {}, name, el('small', {}, ...facts)), el('span', { 'aria-hidden': 'true' }, '→')));
    const shot = html => { const b = el('span', { class: 'h2-shot', 'aria-hidden': 'true' }); b.innerHTML = html; return b; };   // innerHTML: the colours of a world and of a scene stay as they are drawn
    const isle = (id, title, i, p) => Islands.thumb(W, { id, title, unit: 3, idx: u.i + i, vocab: p ? [{ emoji: p }] : [] });
    sec.replaceChildren(el('div', { class: 'h2-say' }, el('h2', {}, `Unit 3 · ${u.t}`), el('p', {}, 'The whole unit is open, no account needed: the films, the notes and the practice.')),
      el('ul', { class: 'h2-open' }, ...u.l.map(([id, t, s, n, p], i) => row(shot(W ? isle(id, t, i, p) : scene(p)), el('b', { 'data-notr': '' }, `${id} ${t}`), [el('span', {}, emo('play', 16), ' ', clock(s)), el('span', {}, emo('pencil', 16), ' ', el('span', {}, `${n} questions`))], 'v', id)),
        u.x ? row(shot(scene('🧪')), el('b', {}, 'Unit experiment'), [el('span', { 'data-notr': '' }, u.x)], 'xp') : null));
  }

  /* ---------- one question of lesson 3.1 at a time, in the real question card, the easiest first; Stages 1 and 2 tap the picture ---------- */
  function practise(sec, g) {
    const t = TRY[g], id = S.courses[g].u3.l[0][0], young = g % 10 < 3, box = el('div', { class: 'h2-try' });
    sec.replaceChildren(el('div', { class: 'h2-say' }, el('h2', {}, young ? 'Practice that is a game' : 'Practice with instant feedback'), el('p', {}, young ? 'One question on the screen, a picture to tap, a hint button and a voice.' : 'A wrong answer gets a hint and a second try, then the steps to the answer.')), box);
    if (young) { const room = () => { const inner = el('div', { class: 'tp-in' }), rec = {}; box.replaceChildren(el('div', { class: 'tp-room tp-inline' }, inner));
        const T = live = CamTap.run(inner, t.tap, { stage: g, start: false, rec: q => (rec[q.id] = rec[q.id] || { tries: 0 }), save() { }, back: room, gram: g > 20 ? { rule: '', ex: '' } : null,
          finished: () => { if (live !== T) return; T.stop(); live = null; box.replaceChildren(el('div', { class: 'hm-done' }, el('b', {}, 'Well done!'), el('p', {}, `${Object.values(rec).filter(r => r.score === 1).length} of ${t.tap.length} right at the first try.`), el('button', { type: 'button', class: 'btn', onclick: room }, 'Play again'))); } }); }; return room(); }
    const qs = t.q, rec = qs.map(() => ({})), card = el('div', { class: 'card qcard' }), next = el('div', { class: 'h2-next' }); let i = 0; box.append(card, next);
    const ask = () => { next.replaceChildren(); card.replaceChildren(); QE.practice(qs[i], card, { rec: rec[i], free: true, seed: 'home', num: i + 1, of: qs.length, save() { }, onDone: () => next.replaceChildren(...(i < qs.length - 1 ? [el('button', { type: 'button', class: 'btn', onclick: () => { i++; ask(); card.tabIndex = -1; card.focus({ preventScroll: true }); card.scrollIntoView({ block: 'nearest' }); } }, 'Next question')]
      : [el('b', {}, `${rec.filter(r => r.ok && r.tries === 1).length} of ${qs.length} right at the first try.`), el('button', { type: 'button', class: 'btn', onclick: () => openPreview(g, id, 'ex') }, `More free questions in lesson ${id}`)])) });
      card.classList.toggle('h2-two', qs[i].type !== 'steps' && !!card.querySelector('.qbody > .fig:first-child')); };   // the keys for written working need the whole width
    ask();
  }

  /* ---------- the course as an open exercise book: its units on the left page, what every unit has on the right one. Only what this course has (no experiment in English) ---------- */
  function course(sec, g, idx) {
    const c = S.courses[g], p = c.pcs, n = g % 10, W = Islands.world(g), isles = W && g < 10, fact = (k, t) => el('span', {}, el('b', {}, num(k)), ' ', el('span', {}, t));
    if (!idx) return sec.replaceChildren(...fail()); let k = 0;
    const units = idx.units.map(u => { const s = u.sections || [], L = s[0] && { id: s[0].id, title: s[0].t, unit: u.n, idx: k, vocab: [] }; k += s.length; const pic = isles && L ? el('span', { class: 'h2-isle', 'aria-hidden': 'true' }) : unitIcon(u.n, g); if (isles && L) pic.innerHTML = Islands.thumb(W, L);   // the islands of Mathematics and English repeat themselves, the drawings of their units do not
      return el('li', {}, pic, el('span', { 'data-notr': '' }, el('b', {}, String(u.n)), ' ', u.t), u.ready ? (Core.guestUnit(u.n) ? el('small', {}, 'Free') : null) : el('small', {}, 'Soon')); });
    const row = (icon, t, d, link) => el('li', {}, emo(icon, 40), el('span', {}, el('b', {}, t), el('span', {}, d), link || null));
    sec.classList.toggle('sq', !W); sec.classList.toggle('night', g % 10 === 5); sec.style.setProperty('--sea', W ? Islands.theme(W).bg : 'rgb(234,240,255)');
    sec.replaceChildren(el('div', { class: 'h2-page1' }, el('h2', {}, name(g)), el('p', { class: 'h2-facts' }, fact(c.units, 'units'), fact(c.lessons, 'lessons'), fact(c.questions, 'practice questions')), el('ol', { class: 'h2-units' + (isles ? ' isles' : units.length > 9 ? ' two' : '') }, ...units), el('button', { type: 'button', class: 'btn', id: 'h2Course', onclick: () => go('stage-' + g) }, W ? 'Open the whole map' : 'Open the course')),
      el('ul', { class: 'h2-page2' },
        n < 3 ? row('book', 'Word cards', 'The words of every unit, with a picture and a voice.') : c.books ? row('book', 'Notes and a lesson book', 'The same lesson as notes with pictures, and a book for every unit to print.') : row('book', 'Notes', 'The words and the ideas of every lesson, to read at your own speed.'),
        g > 20 ? row('microphone', 'Speaking', 'Say a sentence. The page shows which words were clear and how the sentence is built.') : g < 10 ? row('testtube', 'Unit experiments', n > 2 ? 'Every unit has an experiment on the screen, with a worksheet to print.' : 'Every unit has an experiment on the screen.') : n < 6 ? row('videogame', 'Word games', 'Five games with the words of the course.') : row('puzzle', 'Maths Challenge', 'Competition-style papers for strong mathematicians, with full solutions.'),
        row('medal', 'Unit Tests and a certificate', `${c.tests} Unit Tests, each with Paper A and Paper B, ${TestRules.UNIT_MINUTES} minutes. More than 70% is a pass.`),
        row('clipboard', 'Exam papers', `${c.pc} end-of-year papers, ${p.min} minutes and ${p.max} marks each.`, el('a', { href: '#pc-' + g }, 'See the Progress Check papers')),
        c.cp ? row('trophy', 'Checkpoint', `${c.cp} papers in the format of the test at the end of the stage.`, el('a', { href: '#checkpoint-' + g }, 'See the Checkpoint papers')) : null,
        row('speech', 'Tutor Camday', g > 20 ? 'In the 1-year plan, if a parent allows the AI: hints for any lesson, and a conversation in English.' : 'In the 1-year plan, if a parent allows the AI: hints for any lesson, never just the answer.')));
  }

  /* ---------- what is free, what a plan opens, and schools ---------- */
  function ways() {
    const way = (t, d, a) => el('div', {}, el('h3', {}, t), el('p', {}, d), a || null);
    return el('section', { class: 'h2-ways', 'aria-label': 'How it works' }, way('Try it now', 'Free, with no account: the whole of Unit 3 of every course.'),
      way('Free account', 'Free: the whole of Units 1 and 3 in all three subjects of your stage, and the first two sets of exam papers. Learners under 16 need a parent’s email.', el('a', { class: 'btn', href: '#signup' }, 'Create a free account')),
      way('Choose a plan', 'Every unit, all Unit Tests and all exam papers of your subjects, for 6 months or 1 year. Nothing renews by itself.', el('a', { class: 'btn', href: '#pricing' }, 'See prices')),
      way('School', 'Makes classes and logins from a list of names, and sees every class. From 50 students.', el('a', { class: 'btn', href: '#schools' }, 'Camday for schools')));
  }
  return { view };
};
