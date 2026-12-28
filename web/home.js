/* The introduction page (#welcome). A visitor says first which stage: the page then shows that stage only, one subject at a time: its numbers, Unit 3 to try, its units.
   A part that a course does not have is not on the page: experiments are Science, speaking is English, word games are Stages 1 to 5, Checkpoint* is Stages 6 and 9.
   Numbers and Unit 3 titles come from content/stats.json; questions, words and sentences to try from content/home-try.json (both made by tools/build_stats.py).
   What a person may open is decided by the app (Core.PREVIEW, Core.FREE_UNIT, the film gate); this page only says it.
   AtomicHome(helpers of web/app.js) → { view } */
window.AtomicHome = function ({ UI, go, $main, openPreview, videoUrl, gsrc, docUrl, gameCtx, noteBlock, unitIcon, faq, langPick, coverFilm, TR }) {
  const { el } = QE, emo = (n, size = 34) => (window.CamEmoji && CamEmoji.el(n, size)) || el('span', {});
  const SUBJ = [[0, 'Science', 'microscope'], [10, 'Mathematics', 'ruler'], [20, 'English', 'book']];
  const subj = g => SUBJ[Math.floor(g / 10)][1], lv = g => g % 10, ALL = [1, 2, 3, 4, 5, 6, 7, 8, 9], star = n => (n === 6 || n === 9 ? '*' : ''), stage = n => `Stage ${n}${star(n)}`, name = g => `${subj(g)} ${stage(lv(g))}`;
  const num = n => n.toLocaleString(document.documentElement.lang === 'vi' ? 'vi-VN' : 'en-GB'), isOpen = g => Core.STAGES.includes(g) && !Core.stageLocked(g);
  const get = f => fetch(f).then(r => { if (!r.ok) throw new Error(f); return r.json(); });
  let S = null, TRY = null;   // stats.json, home-try.json
  // what is running in the window (a game, a tap room, a speaking card): one at a time, silent when the visitor goes on
  let live = null; const quiet = () => { const x = live; live = null; if (x) x.stop(); if (window.Games) Games.stop(); if (window.Primary) Primary.stop(); };
  let here = false; addEventListener('hashchange', () => { if (here) { here = false; quiet(); } });   // only on the way out of this page: a listening paper elsewhere keeps its sound
  // Back (or a page loaded again) returns to the same place and the same course: both are kept with the address in the history of the browser
  const keep = () => { if (here) history.replaceState({ ...history.state, hy: scrollY, hs: { ...UI.lpSel } }, ''); }; document.addEventListener('click', keep, true);
  const calm = () => (matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth');

  const signup = () => el('a', { class: 'btn gold', href: '#signup' }, 'Create a free account'), arr = (a = '→') => el('span', { class: 'arr' }, ' ' + a);
  const load = () => el('p', { class: 'muted', role: 'status', style: 'padding:28px' }, 'Loading…');
  const fail = () => [el('p', {}, 'This part did not load.'), el('button', { type: 'button', class: 'btn small', onclick: () => go(location.hash.slice(1) || 'welcome') }, 'Try again')];   // the whole page once more
  const foot = (t, b) => el('div', { class: 'btnrow between', style: 'margin:0' }, el('span', { class: 'muted' }, t), b);
  const head = (eye, h, p) => el('div', { class: 'lp-head' }, el('small', { class: 'lp-eyebrow gold' }, eye), el('h2', {}, h), p ? el('p', {}, p) : null);
  const box = (icon, t, d) => el('div', { class: 'card lift lp-in' }, el('span', { class: 'lp-ini', 'aria-hidden': 'true' }, emo(icon)), el('b', {}, t), el('p', { class: 'muted' }, d));

  /* ---------- the steps in the window, those of this course only: [id, name, one line, the panel, needs a plan] ---------- */
  const STEPS = g => { const n = lv(g); return [
    n < 3 && ['play', 'Games', 'Play now, free', play],
    ['watch', 'Watch', 'The first lesson of Unit 3, free', watch],
    n > 2 && ['do', 'Practice', 'Questions with hints, free', solve],
    g > 20 && ['say', 'Speak', 'Check your pronunciation, free', say],
    n > 2 && n < 6 && ['play', 'Word games', 'Five games, free', play],
    g < 10 && ['lab', 'Experiment', 'One in every unit', lab],
    n > 2 && ['read', 'Read', 'The notes of the lesson, free', read],
    ['test', 'Unit Test', 'With a plan', tests, true],
    ['exam', 'Exam papers', 'The first two are free with an account', exams]].filter(Boolean); };

  function view() {
    quiet(); here = true; const was = history.state || {}, SEL = UI.lpSel = UI.lpSel || was.hs || { sub: 0, n: 1, tab: null }, G = () => SEL.sub + SEL.n;
    const m = $main(), wrap = document.getElementById('wrap'); wrap.classList.add('landing');
    const part = (id, cls) => el('section', { id, class: cls }), tryIt = part('try', 'lp-try'), trip = part('lpWorld', 'lp-world'), lib = part('lpStats', 'lp-stats'), inside = part('inside', 'lp-inside'), units = part('lpUnits', 'lp-units');
    const title = el('div', { class: 'lp-head' }), sel = el('div', { class: 'lp-sel', id: 'lpSel' }), facts = el('div', { class: 'lp-now', id: 'lpNow' }), demo = el('div', { class: 'card lp-demo', id: 'courseDemo' }, load());
    const toTry = () => { tryIt.scrollIntoView({ behavior: calm(), block: 'start' }); title.firstChild.focus({ preventScroll: true }); };

    // ---- the first question on the page: which stage? A click shows that stage below ----
    const bigB = ALL.map(n => el('button', { type: 'button', class: 'lp-big', 'data-stage': n, onclick: () => { choose({ n }); toTry(); } }, el('b', {}, stage(n)), el('small', {}, `age ${n + 4} to ${n + 5}`)));
    const feat = (i, t) => el('span', { class: 'lp-feat' }, el('i', { 'aria-hidden': 'true' }, emo(i, 30)), el('b', {}, t));
    wrap.before(el('div', { class: 'newsstrip' }, el('span', {}, 'New: Checkpoint papers for Stage 6* and Stage 9*. Sets A and B are free.'), el('a', { href: '#checkpoint' }, 'See the papers ›')),
      el('section', { class: 'lp-hero dots' }, el('div', { class: 'lp-hero-in' },
        el('div', { class: 'lp-hero-txt' }, el('span', { class: 'lp-pill' }, el('span', { class: 'lp-ping' }, el('i'), el('i')), 'Science · Mathematics · English · Stages 1 to 9'), langPick ? el('div', { class: 'lp-lang' }, langPick(true)) : null,
          el('h1', {}, el('span', {}, 'Choose your stage.'), el('br'), el('span', {}, 'Try Unit 3 free.')), el('p', {}, 'No sign-up. Play a game, watch a real lesson and answer its questions, all on this page.'),
          el('div', { class: 'btnrow' }, el('button', { class: 'btn primary big', type: 'button', id: 'heroStart', onclick: toTry }, 'Start the tour', arr('↓')), el('button', { class: 'btn big', type: 'button', id: 'heroGuest', onclick: () => openPreview(G(), '3.1') }, 'Open a free lesson'))),
        el('div', { class: 'lp-levels' }, el('div', { class: 'lp-pick', id: 'bigPick', role: 'group', 'aria-label': 'Choose your stage' }, el('span', { class: 'lp-picktag' }, 'Choose your stage'), el('span', { class: 'lp-pickh' }, 'Cambridge Primary'), ...bigB.slice(0, 6), el('span', { class: 'lp-pickh' }, 'Cambridge Lower Secondary'), ...bigB.slice(6)),
          el('p', { class: 'lp-starline' }, '* Checkpoint years: many exercises, Unit Tests, Progress Check papers and Checkpoint papers.'),
          el('div', { class: 'lp-feats' }, feat('play', 'Lessons that ask questions'), feat('pencil', 'Practice for every topic'), feat('medal', 'Unit Tests and a certificate'))))));

    // ---- the chosen stage: subject, numbers, the window ----
    const press = (b, on) => { b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); };   // the buttons stay the same ones, so the keyboard keeps its place
    const stgB = ALL.map(n => el('button', { type: 'button', class: 'lp-stgb', 'data-n': n, 'aria-label': stage(n), onclick: () => choose({ n }) }, n + star(n)));
    const subB = SUBJ.map(([k, t, i]) => el('button', { type: 'button', class: 'lp-segb', 'data-sub': k, onclick: () => choose({ sub: k }) }, emo(i, 26), el('span', {}, el('b', {}, t), el('small', { 'data-notr': '' }))));
    sel.append(el('div', { class: 'lp-stg', role: 'group', 'aria-label': 'Stage' }, el('span', { class: 'lp-stgl' }, 'Stage'), ...stgB), el('div', { class: 'lp-seg', role: 'group', 'aria-label': 'Subject' }, ...subB));
    const tell = () => { const n = SEL.n; tryIt.classList.toggle('young', n < 3); const fact = (k, t) => el('div', {}, el('b', {}, num(k)), el('span', {}, t));
      bigB.forEach((b, i) => press(b, ALL[i] === n)); stgB.forEach((b, i) => { press(b, ALL[i] === n); b.disabled = !isOpen(SEL.sub + ALL[i]); }); subB.forEach((b, i) => { press(b, SUBJ[i][0] === SEL.sub); if (S) b.querySelector('small').textContent = S.courses[SUBJ[i][0] + n].u3.t; });
      title.replaceChildren(el('h2', { tabindex: '-1' }, stage(n)), el('p', {}, el('span', {}, n < 7 ? `Cambridge Primary, about age ${n + 4} to ${n + 5}.` : `Cambridge Lower Secondary, about age ${n + 4} to ${n + 5}.`), ' ', 'Choose a subject and try its Unit 3 free.')); if (!S) return;
      const c = S.courses[G()]; facts.classList.toggle('star', !!c.cp); facts.replaceChildren(fact(c.units, 'units'), fact(c.lessons, 'lessons'), fact(c.questions, 'practice questions'), fact(c.tests, 'Unit Tests'), fact(c.pc, 'Progress Check papers'), ...(c.cp ? [fact(c.cp, 'Checkpoint papers*')] : [])); };
    let turn = 0; const draw = async () => { quiet(); const my = ++turn, g = G(), list = STEPS(g), now = list.find(x => x[0] === SEL.tab) || list[0], panel = el('div', { class: 'lp-watch pn-' + now[0] }, load());
      const step = ([id, t, d, , lock], i) => { const on = id === now[0]; return el('button', { type: 'button', class: 'lp-step' + (on ? ' cur' : '') + (lock ? ' locked' : ''), 'aria-current': on ? 'step' : null, 'data-tab': id, onclick: () => { choose({ tab: id }); follow(id); } }, el('span', { class: 'lp-dot' + (on ? ' cur' : '') }, lock ? emo('lock', 18) : String(i + 1)), el('span', {}, el('b', {}, t), el('small', {}, d))); };
      demo.replaceChildren(el('div', { class: 'lp-bar' }, el('span', { class: 'lp-dots', 'aria-hidden': 'true' }, el('i'), el('i'), el('i')), el('span', {}, el('span', {}, name(g)), ' · ', el('span', {}, 'Unit 3'), ': ', el('span', { 'data-notr': '' }, S.courses[g].u3.t)), el('span', { class: 'lp-count' }, 'Free preview')),
        el('div', { class: 'lp-body' }, el('nav', { class: 'lp-steps', id: 'homeTabs', 'aria-label': 'What is in the course' }, ...list.map(step)), el('div', { class: 'lp-panel', id: 'homePanel' }, panel)));
      try { const x = await now[3](g); if (my !== turn) return; panel.replaceChildren(...x.kids.filter(Boolean)); if (x.after) x.after(); } catch (e) { console.error('home', e); if (my === turn) panel.replaceChildren(...fail()); } };
    const follow = id => { demo.querySelector(`[data-tab="${id}"]`).focus({ preventScroll: true }); if (innerWidth <= 820) demo.scrollIntoView({ behavior: calm(), block: 'start' }); };   // the list is drawn again: the keyboard keeps its place; on a phone the window moves under the bar of the site
    const course = async () => { const g = G(), idx = await get(`content/stage${g}.json`).catch(() => null); if (g !== G()) return; insideOf(inside, g); if (idx) { journey(trip, g, idx); unitsOf(units, g, idx); } else { trip.replaceChildren(); units.replaceChildren(...fail()); } };
    // a click changes the parts below and nothing else: the page stays where it is
    function choose(p) { const g0 = G(); Object.assign(SEL, p); if (!isOpen(G())) SEL.n = ALL.slice().sort((a, b) => Math.abs(a - SEL.n) - Math.abs(b - SEL.n)).find(k => isOpen(SEL.sub + k)) || SEL.n; if (G() !== g0) { tell(); if (S) course(); } if (S) draw(); keep(); }

    tryIt.append(title, sel, facts, demo); tell(); m.append(tryIt, trip, lib, inside, units, howTo(), people(), faq());
    (async () => { if (!S) [S, TRY] = await Promise.all([get('content/stats.json'), get('content/home-try.json')]); if (!here) return; tell(); library(lib); draw(); await course(); if (was.hy && here) scrollTo(0, was.hy); })()
      .catch(e => { console.error('home', e); demo.replaceChildren(el('div', { class: 'lp-panel' }, ...fail())); });
  }

  /* ---------- Play: Stages 1-2 tap the picture at once (English: the word train), and five word games for Stages 1-5 ---------- */
  async function play(g) {
    const t = TRY[g], n = lv(g), sub = ['science', 'maths', 'english'][Math.floor(g / 10)], host = el('div', { class: 'hm-game', id: 'homeGame' });
    const words = (t.words || []).map((w, i) => ({ id: `${sub}-${i}-${w.w}`, w: w.w, def: w.def, emoji: w.emoji || '📘', audio: w.audio || '', subj: sub, stage: n, topic: S.courses[g].u3.t }));
    const list = [...(t.tap ? [['tap', g > 20 ? 'Word train' : 'Tap the picture']] : []), ...Games.GAMES.map(x => [x.id, x.name])];
    const bar = el('div', { class: 'hm-games', role: 'group', 'aria-label': 'Games' }, ...list.map(([id, nm]) => el('button', { type: 'button', 'data-game': id, 'aria-pressed': 'false', onclick: () => start(id) }, nm)));
    const mark = id => { bar.hidden = !t.tap && !id; bar.querySelectorAll('button').forEach(b => { const on = b.dataset.game === id; b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); }); };   // Stages 3-5 begin with the five games as pictures: the row of names comes with the first game
    // a round on this page starts at the first level and is not kept: with an account the stars and points are saved
    const ctx = { ...gameCtx(), pool: words, short: true, save() { }, load: () => ({ xp: 0, stage: n, subj: sub, best: {}, words: {}, played: 0 }), cont: { label: 'Choose another game', fn: () => choose() } };
    const choose = () => { quiet(); mark(''); host.replaceChildren(el('div', { class: 'hm-pickgame' }, ...Games.GAMES.map(x => el('button', { type: 'button', class: 'hm-g', style: `background:${x.color}`, onclick: () => start(x.id) }, el('span', { 'aria-hidden': 'true' }, x.icon), el('b', {}, x.name), el('small', {}, x.about))))); };
    const start = id => { quiet(); mark(id); if (id === 'tap') room(); else Games.play(host, ctx, id); };
    function room() {
      const inner = el('div', { class: 'tp-in' }), rec = {}; host.replaceChildren(el('div', { class: 'tp-room tp-inline' }, inner));
      const T = live = CamTap.run(inner, t.tap, { stage: g, start: false, rec: q => (rec[q.id] = rec[q.id] || { tries: 0 }), save() { }, back: room, gram: g > 20 ? { rule: '', ex: '' } : null,
        finished: () => { if (live !== T) return; T.stop(); live = null; const ok = Object.values(rec).filter(r => r.score === 1).length;
          host.replaceChildren(el('div', { class: 'hm-done' }, el('b', {}, 'Well done!'), el('p', {}, `${ok} of ${t.tap.length} right at the first try.`), el('div', { class: 'btnrow' }, el('button', { type: 'button', class: 'btn primary', onclick: room }, 'Play again'), el('button', { type: 'button', class: 'btn', onclick: () => start('memory') }, 'Play Memory Match')), el('p', { class: 'muted' }, 'With a free account your stars are kept.'), signup())); } });
    }
    return { kids: [host, bar], after: () => (t.tap ? start('tap') : choose()) };
  }

  /* ---------- Speak: English Unit 3 ---------- */
  async function say(g) { const host = el('div', { class: 'hm-say' }); return { kids: [host], after: () => { live = CamSay.mount(host, TRY[g].say); } }; }

  /* ---------- Watch: the film of lesson 3.1 ---------- */
  async function watch(g) {
    const u = S.courses[g].u3, [id, t] = u.l[0], v = el('video', { poster: u.f.poster, controls: true, playsinline: true, preload: 'none', class: 'lp-video', 'aria-label': `Lesson film: ${t}` }), miss = el('p', { class: 'muted', hidden: true }, 'The film did not load here. Open the lesson to try again.');
    videoUrl(u.f).then(src => { if (src) v.src = src; else miss.hidden = false; }).catch(() => { miss.hidden = false; }); v.addEventListener('error', () => { if (v.src) miss.hidden = false; });
    const screen = el('div', { class: 'lp-screen' }, v); coverFilm(v, screen, { id, title: t, lv: u.f }, true);   // two films of Mathematics say another lesson number at their start and end
    return { kids: [screen, miss, foot('In the lesson the film stops to ask questions.', el('button', { type: 'button', class: 'btn gold', id: 'cdOpen', onclick: () => openPreview(g, id) }, el('span', {}, `Open lesson ${id} free`), arr()))] };
  }

  /* ---------- Practice: three questions of lesson 3.1 in the real question card ---------- */
  async function solve(g) {
    const qs = TRY[g].q, card = el('section', { class: 'card qcard' }), dots = el('div', { class: 'hm-dots', role: 'group', 'aria-label': 'Practice questions' }), rec = qs.map(() => ({})), more = el('div', { class: 'btnrow', id: 'homeNext' }), id = S.courses[g].u3.l[0][0]; let i = 0;
    const lead = () => el('button', { type: 'button', class: 'btn gold', onclick: () => openPreview(g, id, 'ex') }, `More free questions in lesson ${id}`);
    // after an answer: the next question; after the last one the result and the way on
    const onward = () => { const left = rec.findIndex(r => !r.done); more.replaceChildren(...(left < 0 ? [el('b', {}, `${rec.filter(r => r.ok && r.tries === 1).length} of ${qs.length} right at the first try.`), lead()] : rec[i].done ? [el('button', { type: 'button', class: 'btn gold', onclick: () => { i = left; draw(); dots.scrollIntoView({ behavior: calm(), block: 'nearest' }); dots.children[i].focus({ preventScroll: true }); } }, 'Next question')] : [lead()])); };
    const draw = () => { onward(); dots.replaceChildren(...qs.map((q, k) => el('button', { type: 'button', class: (k === i ? 'on' : '') + (rec[k].done ? ' done' : ''), 'aria-label': `Question ${k + 1}`, 'aria-current': k === i ? 'step' : null, onclick: () => { i = k; draw(); } }, String(k + 1))));
      card.replaceChildren(); QE.practice(qs[i], card, { rec: rec[i], free: true, seed: 'home', num: i + 1, of: qs.length, save() { }, onDone: () => { rec[i].done = true; dots.children[i].classList.add('done'); onward(); more.scrollIntoView({ behavior: calm(), block: 'nearest' }); } }); };
    return { kids: [dots, card, more], after: draw };
  }

  /* ---------- Read: the start of the lesson notes ---------- */
  async function read(g) {
    const s = (await get(`content/stage${g}-unit03.json`)).sections[0], blocks = (s.read || s.lesson || []).filter(b => (b.k === 'hook' ? !b.fig : ['idea', 'method', 'example', 'tip'].includes(b.k))).slice(0, 2), notes = el('div', { class: 'hm-notes lessonbody', 'data-notr': '' }, el('h3', {}, `${s.id} ${s.title}`), ...blocks.map(b => noteBlock(b)));
    return { after: () => notes.classList.toggle('cut', notes.scrollHeight > notes.clientHeight + 4), kids: [notes, foot(S.courses[g].books ? 'Every unit has a book to print as well.' : 'Every lesson has notes to read.', el('button', { type: 'button', class: 'btn gold', onclick: () => openPreview(g, s.id) }, el('span', {}, `Read all of lesson ${s.id} free`), arr()))] };
  }

  /* ---------- Experiment (Science): the guide film of the first unit experiment ---------- */
  async function lab(g) {
    const x = CamExp.get(`stage${g}-unit01`), f = `media/xp/${x.file}-guide`, v = el('video', { controls: true, playsinline: true, preload: 'none', class: 'lp-video', 'aria-label': `Experiment guide film: ${x.title}` });
    gsrc(v, f + '.mp4').catch(() => { }); docUrl(f + '.jpg').then(u => { if (u) v.poster = u; }).catch(() => { });
    return { kids: [el('div', { class: 'lp-screen' }, v), el('p', { style: 'margin:0' }, 'Every Science unit has an experiment on the screen: move things, see what happens and reach each goal.', lv(g) > 2 ? ' There is a worksheet to print.' : ''), foot('This guide film is free. The experiment of Unit 3 opens with a free account.', signup())] };
  }

  /* ---------- Unit Tests; exam papers: Progress Check for every stage, Checkpoint for Stage 6* and Stage 9* ---------- */
  async function tests(g) {
    const c = S.courses[g];
    return { kids: [el('div', { class: 'lp-center lp-locked' }, el('span', { class: 'lp-lockic', 'aria-hidden': 'true' }, emo('lock', 44)), el('h3', {}, 'A test at the end of every unit'), el('p', {}, `${c.tests} Unit Tests, each with Paper A and Paper B, ${TestRules.UNIT_MINUTES} minutes. More than 70% is a pass.`), c.eou ? el('p', {}, `${c.eou} End of Unit papers to print, like a school test.`) : null,
      el('p', { class: 'muted' }, 'Unit Tests open with a plan.'), el('div', { class: 'btnrow', style: 'justify-content:center' }, el('a', { class: 'btn', href: '#pricing' }, 'See prices'), signup()))] };
  }
  async function exams(g) {
    const c = S.courses[g], p = c.pcs, one = (cls, t, d, more, free, href, b) => el('section', { class: 'lp-exam' + cls }, el('div', {}, el('h3', {}, t), el('p', {}, d, ' ', more), el('p', { class: 'lp-freeline' }, free)), el('a', { class: 'btn small', href }, b)), AB = 'Sets A and B are free with an account.';
    return { kids: [c.cp ? one(' star', 'Checkpoint*', `${c.cp} papers in the format of the test at the end of the stage.`, null, AB, '#checkpoint-' + g, 'See the Checkpoint papers') : null,
      one('', 'Progress Check', `${c.pc} end-of-year papers, ${p.min} minutes and ${p.max} marks each.`, p.sets ? 'The paper is marked when the learner hands in, and every answer is explained.' : 'Papers to print, each with an answer key for an adult.', p.per > 1 ? AB : 'Papers 1 and 2 are free with an account.', '#pc-' + g, 'See the Progress Check papers'), el('div', { class: 'btnrow', style: 'margin:0' }, signup())] };
  }

  /* ---------- the journey of Stages 1 to 6: its world and story, what a learner collects, and the map (the whole map opens on the course page) ---------- */
  function journey(sec, g, idx) {
    const W = Islands.world(g); if (!W) return sec.replaceChildren(); let k = 0, i = 0;
    const units = idx.units.filter(u => u.ready).map(u => ({ n: u.n, title: u.t, blurb: '', testDone: false, lessons: (u.sections || []).map(x => ({ id: x.id, title: x.t, unit: u.n, idx: k++, stars: 0, v: [], open: true })) })).filter(u => u.lessons.length);
    const T = Islands.theme(W), St = Islands.story(W, units), gem = { science: 'specimen', maths: 'number gem', esl: 'word gem' }[W.subject || 'science'], voice = new Audio(), ic = n => AtomicIcons.ic(n, { size: 30 });
    const pic = el('div', { class: 'lpw-pic' }), txt = el('p', { class: 'lpw-txt', 'aria-live': 'polite' }), back = el('button', { type: 'button', class: 'btn small', 'aria-label': 'Back', onclick: () => { i--; draw(); } }, '←'), next = el('button', { type: 'button', class: 'btn small primary', id: 'lpwNext', onclick: () => { i++; draw(true); } }, 'Next →');
    const draw = speak => { pic.innerHTML = Islands.storyScene(St[i][0], W, units); txt.textContent = St[i][1]; back.disabled = i === 0; next.disabled = i === St.length - 1; voice.pause(); if (speak) { quiet(); live = { stop: () => voice.pause() }; voice.src = Islands.voice(W, 'story', i + 1); voice.play().catch(() => { }); } };   // worlds without recorded voices stay quiet
    const prize = (art, t, d) => el('div', { class: 'lpw-prize' }, el('span', { class: 'lpw-pa', 'aria-hidden': 'true' }, art), el('b', {}, t), el('small', {}, d));
    draw(); const sea = el('div', { class: 'lpw-sea' }); sea.style.background = T.bg; sea.innerHTML = Islands.map(W, units, innerWidth < 700, {}, TR);   // set by hand: el() would turn the blues of the map into the greys of the site
    sec.replaceChildren(head('THE JOURNEY', W.title, 'Every lesson is a place on the map.'), el('div', { class: 'lpw-grid' }, el('div', { class: 'card lpw-story' }, pic, txt, el('div', { class: 'btnrow', style: 'margin:0' }, el('button', { type: 'button', class: 'btn small', onclick: () => draw(true) }, 'Listen'), back, next)),
        el('div', { class: 'lpw-prizes' }, prize(ic('star'), `${k * 3} stars`, 'Up to 3 in every lesson'), prize(ic('folders'), `${k} ${gem}s`, 'One for each finished lesson'), prize(el('span', { html: Islands.journeyBadge(W, true) }), 'The badge of the stage', 'With a plan: pass every Unit Test'), prize(ic('trophy'), 'A certificate', 'With a plan: a code that anyone can check'))),
      el('div', { class: 'lpw-map' }, sea, el('div', { class: 'lpw-fade' }, el('button', { type: 'button', class: 'btn gold', id: 'lpwOpen', onclick: () => go('stage-' + g) }, 'Open the whole map'))));
  }

  /* ---------- the whole library in five numbers ---------- */
  function library(sec) {
    const T = S.total, tile = (n, t, i) => el('div', { class: 'lp-stat' }, el('span', { class: 'lp-sic', 'aria-hidden': 'true' }, emo(CamEmoji.name(i), 26)), el('b', {}, num(n)), el('span', {}, t));
    sec.replaceChildren(head('WHAT IS INSIDE', 'A whole library for Cambridge Stages 1 to 9'), el('div', { class: 'lp-sgrid' }, tile(T.lessons, 'video and picture lessons', '🎬'), tile(T.questions, 'practice questions with feedback', '✏'), tile(T.tests, 'Unit Tests', '📝'), tile(T.pc, 'Progress Check papers', '📚'), tile(T.cp, 'Checkpoint papers for Stage 6* and Stage 9*', '🏆')));
  }

  /* ---------- what this course has, in eight boxes ---------- */
  function insideOf(sec, g) {
    const c = S.courses[g], n = lv(g);
    sec.replaceChildren(head('INSIDE THE COURSE', name(g), 'The course follows the Cambridge stage unit by unit, so it fits what the class is doing at school.'), el('div', { class: 'lp-ingrid' },
      box('play', 'Lessons that ask questions', 'A short film for every lesson. It stops to ask a question, so the learner thinks and does not only watch.'),
      n < 3 ? box('puzzle', 'Practice that is a game', 'One question on the screen, a picture to tap, a hint button and a voice.') : box('pencil', 'Practice with instant feedback', 'A wrong answer gets a hint and a second try, then the steps to the answer.'),
      n < 3 ? box('book', 'Word cards', 'The words of every unit, with a picture and a voice.') : c.books ? box('book', 'Notes and a lesson book', 'The same lesson as notes with pictures, and a book for every unit to print.') : box('book', 'Notes', 'The words and the ideas of every lesson, to read at your own speed.'),
      g > 20 ? box('microphone', 'Speaking', 'Say a sentence. The page shows which words were clear and how the sentence is built.') : g < 10 ? box('testtube', 'Unit experiments', n > 2 ? 'Every unit has an experiment on the screen, with a worksheet to print.' : 'Every unit has an experiment on the screen.') : n < 6 ? box('videogame', 'Word games', 'Five games with the words of the course.') : box('puzzle', 'Maths Challenge', 'Competition-style papers for strong mathematicians, with full solutions.'),
      box('medal', 'Unit Tests and a certificate', 'A test for every unit. Pass them all to earn the certificate.'),
      box('clipboard', 'Exam papers', c.cp ? 'Progress Check papers and Checkpoint papers*, so exam day is not the first time.' : 'Progress Check papers, so exam day is not the first time.'),
      n > 1 ? box('target', 'Placement quiz', 'A short quiz at sign-up shows which units of the stage before are not secure yet.') : box('star', 'Stars and a streak', 'Up to 3 stars in every lesson, and a streak for learning a little every day.'),
      box('speech', 'Tutor Camday', g > 20 ? 'In the 1-year plan, if a parent allows the AI: hints for any lesson, and a conversation in English.' : 'In the 1-year plan, if a parent allows the AI: hints for any lesson, never just the answer.')));
  }

  /* ---------- the units of the course. The invitation to try stands only where a visitor may watch (Core.PREVIEW, the same list as the film gate); every other unit shows its lessons and what opens them (PREVIEW-RIGHT-01) ---------- */
  function unitsOf(sec, g, idx) {
    const card = ({ n, t, sections, ready }) => { const top = k => [unitIcon(n, g), el('span', { class: 'lp-ut' }, el('small', {}, 'UNIT ' + n), el('br'), el('b', { 'data-notr': '' }, t)), k];
      return !ready ? el('div', { class: 'card lp-unit off' }, ...top(el('span', { class: 'lp-tag' }, 'Soon'))) : Core.PREVIEW.includes(n) ? el('button', { type: 'button', class: 'card lift lp-unit', onclick: () => openPreview(g, n) }, ...top(el('span', { class: 'lp-freetag' }, `Try ${n}.1 free`)))
        : el('details', { class: 'card lp-unit lp-more' }, el('summary', {}, ...top(el('span', { class: 'lp-tag' }, 'See the lessons'))), el('ul', { 'data-notr': '' }, ...(sections || []).map(x => el('li', {}, `${x.id} ${x.t}`))), el('p', {}, 'These lessons open with an account and a plan. ', el('a', { href: '#signup' }, 'Create an account'))); };
    sec.replaceChildren(el('div', { class: 'btnrow between', style: 'margin:0 0 18px' }, el('h2', { style: 'margin:0' }, el('span', {}, name(g)), ': every unit'), el('button', { type: 'button', class: 'btn small', id: 'lpOpenCourse', onclick: () => go('stage-' + g) }, 'Open the course', arr())), el('div', { class: 'lp-ugrid' }, ...idx.units.map(card)));
  }

  function howTo() {
    const step = (n, cls, t, d) => el('div', { class: 'card lift lp-how' }, el('span', { class: 'lp-num ' + cls }, String(n)), el('b', {}, t), el('p', { class: 'muted', style: 'margin:0' }, d));
    return el('section', { class: 'lp-hows', id: 'steps' }, head('HOW IT WORKS', 'Three steps to start'), el('div', { class: 'lp-hgrid' }, step(1, 'b', 'Try it now', 'Free, with no account: lessons 1.1 and 3.1 of every course, with their practice.'),
        step(2, 'g', 'Create a free account', 'Free: every lesson of Unit 3 in all three subjects of your stage, and the first two sets of exam papers. A parent signs up for a child under 16.'), step(3, 'gr', 'Choose a plan', 'Every unit, all Unit Tests and all exam papers of your subjects, for 6 months or 1 year. Nothing renews by itself.')),
      el('div', { style: 'text-align:center' }, signup(), el('a', { class: 'lp-prices', id: 'lpPrices', href: '#pricing' }, 'See prices', arr())));
  }
  /* ---------- who uses Camday (checked against web/school.js and web/core.js) ---------- */
  function people() {
    return el('section', { class: 'lp-inside', id: 'roles' }, head('FOR FAMILIES AND SCHOOLS', 'Each person sees what they need'), el('div', { class: 'lp-ingrid' }, box('gradcap', 'Learner', 'Lessons, practice, tests and exam papers. Progress is saved on every device.'), box('family', 'Parent', 'Opens the account for a child under 16, chooses the plan, and decides about the AI, the microphone and reports.'),
        box('teacher', 'Teacher', 'Sees only their own classes, sets homework and class tests, and sees which units to revise.'), box('school', 'School', 'Makes classes and logins from a list of names, and sees every class. From 50 students.')),
      el('div', { style: 'text-align:center' }, el('a', { class: 'btn', href: '#schools' }, 'Camday for schools')));
  }
  return { view };
};
