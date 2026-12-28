/* The introduction page (#welcome): all of Camday in one window, opened at Unit 3, the free unit of every course.
   One picker (subject, stage), one list of functions, one panel; each panel is the real thing, not a picture of it: a game, a sentence to say, a film, practice, lesson notes.
   Numbers and Unit 3 titles come from content/stats.json; questions, words and sentences to try from content/home-try.json (both made by tools/build_stats.py).
   What a person may open is decided by the app (Core.PREVIEW, Core.FREE_UNIT, the film gate); this page only says it.
   AtomicHome(helpers of web/app.js) → { view } */
window.AtomicHome = function ({ UI, go, $main, openPreview, videoUrl, gsrc, docUrl, gameCtx, noteBlock, unitIcon, faq, langPick, coverFilm }) {
  const { el } = QE, ic = (n, size = 24) => AtomicIcons.ic(n, { size });
  const SUBJ = [[0, 'Science', 'flask'], [10, 'Mathematics', 'calculator'], [20, 'English', 'abc']];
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

  const TAG = { now: ['now', 'Free now'], acc: ['acc', 'Free account'], plan: ['plan', 'With a plan'] }, tag = k => el('span', { class: 'hm-tag ' + TAG[k][0] }, TAG[k][1]);
  const signup = () => el('a', { class: 'btn gold', href: '#signup' }, 'Create a free account');
  const top = (g, title, k) => el('div', { class: 'hm-ptop' }, el('div', {}, el('small', {}, name(g)), el('h2', {}, title)), tag(k));
  const load = () => el('p', { class: 'muted', role: 'status' }, 'Loading…');
  const again = () => el('button', { type: 'button', class: 'btn small', onclick: () => go(location.hash.slice(1) || 'welcome') }, 'Try again');   // the whole page once more

  /* ---------- the functions: [id, name, icon, one line, who may open it, the course that shows it (the chosen one, or the nearest that has it)] ---------- */
  const TABS = [
    ['play', 'Games', 'device-gamepad-2', 'Stages 1 to 5', 'now', g => g - lv(g) + Math.min(5, lv(g)), play],
    ['say', 'Speak', 'microphone', 'Check pronunciation', 'now', g => 20 + lv(g), say],
    ['watch', 'Watch', 'player-play', 'Lesson films', 'now', g => g, watch],
    ['do', 'Practise', 'pencil', 'With hints', 'now', g => g - lv(g) + Math.max(3, lv(g)), solve],
    ['read', 'Read', 'book', 'Notes and books', 'now', g => g, read],
    ['lab', 'Experiment', 'flask', 'Labs and models', 'acc', g => g, lab],
    ['test', 'Unit Tests', 'file-text', 'Paper A and B', 'plan', g => g, tests],
    ['exam', 'Exams', 'folders', 'Progress Check, Checkpoint*', 'acc', g => g, exams],
    ['map', 'Rewards', 'trophy', 'Stages 1 to 6', 'acc', g => (Islands.world(g) ? g : g - lv(g) + 6), world]];

  function view() {
    quiet(); here = true; const was = history.state || {}, SEL = UI.lpSel = UI.lpSel || was.hs || { sub: 0, n: 1, tab: null }, G = () => SEL.sub + SEL.n;
    if (!isOpen(G())) { const g = ALL.map(n => SEL.sub + n).find(isOpen); if (g) SEL.n = lv(g); }
    const m = $main(), wrap = document.getElementById('wrap'); wrap.classList.add('landing');
    const to = id => { const t = document.getElementById(id); if (t) t.scrollIntoView({ behavior: calm(), block: 'start' }); };
    const pick = el('div', { class: 'hm-pick', id: 'lpSel' }), tabs = el('div', { class: 'hm-tabs', id: 'homeTabs', role: 'group', 'aria-label': 'What is in the course' }), panel = el('section', { class: 'hm-panel', id: 'homePanel' }), facts = el('div', { class: 'hm-facts', id: 'lpStats' }), units = el('section', { class: 'hm-sec', id: 'lpUnits' }), info = el('p', { class: 'hm-info', id: 'lpInfo' });
    const cta = () => el('div', { class: 'btnrow hm-cta' }, signup(), el('button', { class: 'btn', type: 'button', onclick: () => to('stages') }, 'See Unit 3 of all 27 courses'));
    wrap.before(el('div', { class: 'newsstrip' }, el('span', {}, 'New: Checkpoint papers for Stage 6* and Stage 9*. Sets A and B are free.'), el('a', { href: '#checkpoint' }, 'See the papers ›')),
      el('section', { class: 'hm-hero' }, el('div', { class: 'hm-head' }, el('div', {}, el('h1', {}, 'Try Unit 3 of every course, free'),
        el('p', {}, el('span', {}, 'Science, Mathematics and English for Cambridge Stages 1 to 9.'), ' ', 'Play, speak, watch and answer right here, with no account.')), langPick ? el('div', { class: 'hm-lang' }, langPick(true)) : null, cta()),
        el('div', { class: 'hm-win', id: 'try' }, pick, el('div', { class: 'hm-body' }, tabs, panel), facts), cta()));

    // Stages 1-2: practice is the tapping game under Games, so there is no Practise
    const cur = () => TABS.find(t => t[0] === SEL.tab && !(t[0] === 'do' && SEL.n < 3)) || TABS.find(t => t[0] === (SEL.n <= 2 ? 'play' : 'watch'));
    let turn = 0;
    const subjB = SUBJ.map(([k, t, i]) => el('button', { type: 'button', 'data-sub': k, onclick: () => choose({ sub: k }) }, ic(i, 22), t)), stgB = ALL.map(n => el('button', { type: 'button', 'data-n': n, onclick: () => choose({ n }) }, n + star(n)));
    const tabB = TABS.map(t => el('button', { type: 'button', 'data-tab': t[0], onclick: () => { choose({ tab: t[0] }); bring(tabs); } }, ic(t[2], 34), el('span', {}, el('b', {}, t[1]), el('small', {}, t[3])), tag(t[4])));
    pick.append(el('div', { class: 'hm-subj', role: 'group', 'aria-label': 'Subject' }, ...subjB), el('div', { class: 'hm-stg', role: 'group', 'aria-label': 'Stage' }, el('span', {}, 'Stage'), ...stgB), el('p', { class: 'hm-star' }, '* Checkpoint year'), info); tabs.append(...tabB);
    const press = (b, on) => { b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); };   // the buttons stay the same ones, so the keyboard keeps its place
    const mark = () => { const now = cur(); subjB.forEach((b, i) => press(b, SUBJ[i][0] === SEL.sub)); stgB.forEach((b, i) => { press(b, ALL[i] === SEL.n); b.disabled = !isOpen(SEL.sub + ALL[i]); }); tabB.forEach((b, i) => { press(b, TABS[i] === now); b.hidden = TABS[i][0] === 'do' && SEL.n < 3; if (TABS[i][0] === 'lab') b.lastChild.replaceWith(tag(SEL.sub ? 'now' : 'acc')); }); };   // the models of Mathematics and English need no account
    // the line under the picker: age and numbers of the chosen course, on the first screen of every device
    const tell = () => { const n = SEL.n, c = S && S.courses[G()]; info.classList.toggle('star', !!star(n)); info.replaceChildren(el('b', {}, stage(n)), `, about age ${n + 4} to ${n + 5}`, ...(c ? [el('span', {}, `${num(c.questions)} practice questions, ${c.tests} Unit Tests, ${c.pc} Progress Check papers` + (c.cp ? `, ${c.cp} Checkpoint papers*` : ''))] : [])); };
    // on a phone the functions are one row above the window: a tap brings both under the bar of the site
    const bring = x => { if (innerWidth <= 760 && Math.abs(x.getBoundingClientRect().top - 76) > 8) x.scrollIntoView({ behavior: calm(), block: 'start' }); };
    const drawPanel = async () => { quiet(); const my = ++turn, t = cur(), g = t[5](G()), box = el('div', { class: 'hm-in hm-' + t[0] }, load()); panel.replaceChildren(box);
      try { if (!S) [S, TRY] = await Promise.all([get('content/stats.json'), get('content/home-try.json')]); if (my !== turn) return; const x = await t[6](g); if (my !== turn) return; box.replaceChildren(...x.kids.filter(Boolean)); if (g !== G()) box.firstChild.after(el('p', { class: 'hm-from' }, `This part is from ${name(g)}.`)); if (x.after) x.after(); }
      catch (e) { console.error('home', e); if (my === turn) box.replaceChildren(el('p', {}, 'This part did not load.'), again()); } };
    const drawCourse = () => { const g = G(); if (!S) return null; courseFacts(facts, S.courses[g], g); return courseUnits(units, g); };
    // one part of the page changes at a time: the window stays where it is
    function choose(p) { const g0 = G(); Object.assign(SEL, p); if (!isOpen(G())) SEL.n = ALL.slice().sort((a, b) => Math.abs(a - SEL.n) - Math.abs(b - SEL.n)).find(k => isOpen(SEL.sub + k)) || SEL.n;
      mark(); drawPanel(); if (G() !== g0) { tell(); drawCourse(); } keep(); }

    const free = el('section', { class: 'hm-sec', id: 'free' }), stages = el('section', { class: 'hm-sec', id: 'stages' }), roles = el('section', { class: 'hm-sec', id: 'roles' });
    m.append(units, stages, free, roles, steps(), faq());
    freeBand(free, to); rolesBand(roles); mark(); tell();
    [units, stages].forEach(x => x.append(load()));
    drawPanel().then(async () => { if (!S) return [stages, units].forEach(x => x.remove()); tell(); stageCards(stages); await drawCourse(); if (was.hy && here) scrollTo(0, was.hy); });
  }

  /* ---------- Play: Stages 1-2 tap the picture at once (English: the word train), and five word games for Stages 1-5 ---------- */
  async function play(g) {
    const t = TRY[g], n = lv(g), sub = ['science', 'maths', 'english'][Math.floor(g / 10)], host = el('div', { class: 'hm-game', id: 'homeGame' });
    const words = (t.words || []).map((w, i) => ({ id: `${sub}-${i}-${w.w}`, w: w.w, def: w.def, emoji: w.emoji || '📘', audio: w.audio || '', subj: sub, stage: n, topic: S.courses[g].u3.t }));
    const first = t.tap ? ['tap', g > 20 ? 'Word train' : 'Tap the picture'] : null, list = [...(first ? [first] : []), ...Games.GAMES.map(x => [x.id, x.name])];
    const bar = el('div', { class: 'hm-games', role: 'group', 'aria-label': 'Games' }, ...list.map(([id, nm]) => el('button', { type: 'button', 'data-game': id, 'aria-pressed': 'false', onclick: () => start(id) }, nm)));
    const mark = id => bar.querySelectorAll('button').forEach(b => { const on = b.dataset.game === id; b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); });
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
    return { kids: [top(g, `Unit 3: ${S.courses[g].u3.t}`, 'now'), bar, host, el('p', { class: 'hm-note' }, first ? 'At this stage practice is a game: one question on the screen, a picture to tap, a hint button and a voice.' : 'The words of these games come from the course. All five games are free, with no account.', ' ', el('a', { href: '#games' }, 'All word games'))], after: () => (first ? start('tap') : choose()) };
  }

  /* ---------- Speak: English Unit 3 ---------- */
  async function say(g) {
    const host = el('div', { class: 'hm-say' });
    return { kids: [top(g, 'Say a sentence of Unit 3', 'now'), host, el('p', { class: 'hm-note' }, 'Every English lesson has speaking. With the 1-year plan, and a parent’s yes, a learner also talks with Tutor Camday.')], after: () => { live = CamSay.mount(host, TRY[g].say); } };
  }

  /* ---------- Watch: the film of lesson 3.1 and the lessons of Unit 3 ---------- */
  async function watch(g) {
    const u = S.courses[g].u3, [id, t] = u.l[0], v = el('video', { poster: u.f.poster, controls: true, playsinline: true, preload: 'none', class: 'lp-video', 'aria-label': `Lesson film: ${t}` }), open = () => openPreview(g, id);
    const miss = el('p', { class: 'muted', hidden: true }, 'The film did not load here. Open the lesson to try again.');
    videoUrl(u.f).then(src => { if (src) v.src = src; else miss.hidden = false; }).catch(() => { miss.hidden = false; }); v.addEventListener('error', () => { if (v.src) miss.hidden = false; });
    const screen = el('div', { class: 'lp-screen' }, v); coverFilm(v, screen, { id, title: t, lv: u.f }, true);   // two films of Mathematics say another lesson number at their start and end
    return { kids: [top(g, `Unit 3: ${u.t}`, 'now'), el('div', { class: 'hm-two' }, el('div', {}, screen, miss, el('div', { class: 'btnrow' }, el('button', { type: 'button', class: 'btn gold', id: 'cdOpen', onclick: open }, `Open lesson ${id} free`)),
        el('p', { class: 'hm-note' }, 'Inside the lesson the film stops to ask a question, so a learner thinks and does not only watch. Subtitles are included.')),
      el('div', { class: 'hm-les' }, el('b', {}, 'The lessons of Unit 3'), el('ol', {}, ...u.l.map(([i, x], k) => el('li', {}, k ? el('a', { href: '#signup' }, el('span', {}, i), x, tag('acc')) : el('button', { type: 'button', onclick: open }, el('span', {}, i), x, tag('now')))))))] };
  }

  /* ---------- Practise: three questions of lesson 3.1 in the real question card ---------- */
  async function solve(g) {
    const qs = TRY[g].q, card = el('section', { class: 'card qcard' }), dots = el('div', { class: 'hm-dots', role: 'group', 'aria-label': 'Practice questions' }), rec = qs.map(() => ({})), more = el('div', { class: 'btnrow', id: 'homeNext' }), c = S.courses[g], id = c.u3.l[0][0]; let i = 0;
    const lead = () => el('button', { type: 'button', class: 'btn gold', onclick: () => openPreview(g, id, 'ex') }, `More free questions in lesson ${id}`);
    // after an answer: the next question; after the last one the result and the way on
    const onward = () => { const left = rec.findIndex(r => !r.done); more.replaceChildren(...(left < 0 ? [el('b', {}, `${rec.filter(r => r.ok && r.tries === 1).length} of ${qs.length} right at the first try.`), lead()] : rec[i].done ? [el('button', { type: 'button', class: 'btn gold', onclick: () => { i = left; draw(); dots.scrollIntoView({ behavior: calm(), block: 'nearest' }); dots.children[i].focus({ preventScroll: true }); } }, 'Next question')] : [lead()])); };
    const draw = () => { onward(); dots.replaceChildren(...qs.map((q, k) => el('button', { type: 'button', class: (k === i ? 'on' : '') + (rec[k].done ? ' done' : ''), 'aria-label': `Question ${k + 1}`, 'aria-current': k === i ? 'step' : null, onclick: () => { i = k; draw(); } }, String(k + 1))));
      card.replaceChildren(); QE.practice(qs[i], card, { rec: rec[i], free: true, seed: 'home', num: i + 1, of: qs.length, save() { }, onDone: () => { rec[i].done = true; dots.children[i].classList.add('done'); onward(); more.scrollIntoView({ behavior: calm(), block: 'nearest' }); } }); };
    return { kids: [top(g, `Unit 3: ${S.courses[g].u3.t}`, 'now'), dots, card, more, el('p', { class: 'hm-note' }, 'A wrong answer gets a hint and a second try, then the steps to the answer. This course has ', el('b', {}, num(c.questions)), ' practice questions.')], after: draw };
  }

  /* ---------- Read: the start of the lesson notes, and the word cards of the younger stages ---------- */
  async function read(g) {
    const s = (await get(`content/stage${g}-unit03.json`)).sections[0], blocks = (s.read || s.lesson || []).filter(b => (b.k === 'hook' ? !b.fig : ['idea', 'method', 'example', 'tip'].includes(b.k))).slice(0, 2), words = (TRY[g].words || []).filter(w => /^@/.test(w.emoji || '')).slice(0, 8);
    const say1 = w => (w.audio && window.Primary ? Primary.play(w.audio, 1, w.w) : QE.speak(w.w));
    const notes = blocks.length ? el('div', { class: 'hm-notes lessonbody', 'data-notr': '' }, ...blocks.map(b => noteBlock(b))) : null;
    return { after: () => { if (notes) notes.classList.toggle('cut', notes.scrollHeight > notes.clientHeight + 4); }, kids: [top(g, `${s.id} ${s.title}`, 'now'), notes,
      words.length ? el('div', { class: 'hm-words' }, el('b', {}, 'Words of this unit. Tap a card to hear it.'), el('div', { 'data-notr': '' }, ...words.map(w => el('button', { type: 'button', onclick: () => say1(w) }, el('span', { 'aria-hidden': 'true', html: Art.svg(w.emoji.slice(1), 64) }), el('b', {}, w.w), el('small', {}, w.def))))) : null,
      el('p', { class: 'hm-note' }, S.courses[g].books ? 'Every lesson has notes on the screen, and every unit has a book to print. A free account opens the notes and the book of Unit 3.' : blocks.length ? 'Every lesson has notes and word cards. A free account opens those of Unit 3.' : 'Every lesson has word cards. A free account opens those of Unit 3.'), el('div', { class: 'btnrow' }, el('button', { type: 'button', class: 'btn gold', onclick: () => openPreview(g, s.id) }, `Read all of lesson ${s.id} free`), el('a', { class: 'btn', href: '#signup' }, 'Create a free account'))] };
  }

  /* ---------- Experiment: Science the guide film and the unit experiments; Mathematics and English a model to move at once ---------- */
  async function lab(g) {
    const sims = S.sims.filter(x => { const [a, b] = x.n.split('–').map(Number); return x.s === subj(g) && a <= lv(g) && lv(g) <= (b || a); });
    const note = () => el('p', { class: 'hm-note' }, 'Drag, change a number and see at once what happens. The labels are in Vietnamese. ', el('a', { href: 'sim/', target: '_blank', rel: 'noopener' }, 'See all the models'));
    if (g > 10) {
      const box = el('iframe', { class: 'hm-sim', loading: 'lazy' }), show = x => { box.src = `sim/#/${x.id}?embed=1`; box.title = x.t; chips.forEach(b => { const on = b.dataset.sim === x.id; b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); }); };
      const chips = sims.map(x => el('button', { type: 'button', 'data-sim': x.id, onclick: () => show(x) }, x.t)); show(sims[0]);
      return { kids: [top(g, 'Models to move and change', 'now'), el('div', { class: 'hm-games', role: 'group', 'aria-label': 'Models to move and change' }, ...chips), box, note()] };
    }
    const x = CamExp.get(`stage${g}-unit01`), idx = await get(`content/stage${g}.json`), f = `media/xp/${x.file}-guide`, v = el('video', { controls: true, playsinline: true, preload: 'none', class: 'lp-video', 'aria-label': `Experiment guide film: ${x.title}` });
    gsrc(v, f + '.mp4').catch(() => { }); docUrl(f + '.jpg').then(u => { if (u) v.poster = u; }).catch(() => { });
    return { kids: [top(g, 'An experiment in every unit', 'acc'), el('div', { class: 'hm-two' }, el('div', {}, el('div', { class: 'lp-screen' }, v), el('p', { class: 'hm-note' }, 'Unit 1: ', el('b', {}, x.title), '. This guide film is free to watch. In the experiment the learner moves things on the screen, sees what happens and reaches each goal, with as many tries as needed.', lv(g) > 2 ? ' There is a worksheet to print.' : '')),
      el('div', { class: 'hm-les' }, el('b', {}, 'The experiments of this course'), el('ol', {}, ...idx.units.map(u => ({ n: u.n, x: CamExp.get(u.id) })).filter(u => u.x).map(u => el('li', {}, el('div', {}, el('span', {}, 'Unit ' + u.n), el('span', { 'data-notr': '' }, u.x.title), tag(u.n === Core.FREE_UNIT ? 'acc' : 'plan'))))))),
      el('div', { class: 'hm-sims' }, el('b', {}, 'Models to move, free without an account'), el('div', {}, ...sims.map(x => el('a', { href: `sim/#/${x.id}`, target: '_blank', rel: 'noopener' }, x.t))), note())] };
  }

  /* ---------- Unit Tests and End of Unit papers ---------- */
  const defs = rows => el('dl', { class: 'hm-dl' }, ...rows.filter(Boolean).map(([a, b]) => el('div', {}, el('dt', {}, a), el('dd', {}, b))));
  async function tests(g) {
    const c = S.courses[g];
    return { kids: [top(g, 'A test at the end of every unit', 'plan'), defs([['Unit Tests', `${c.tests}, one for each unit`], ['Two papers', 'Paper A first. Not passed yet: review the weak points, then take Paper B.'], ['Time and pass mark', `${TestRules.UNIT_MINUTES} minutes in an exam room. More than 70% is a pass.`],
      ['After the test', 'The score, the answers explained, and the topics to work on.'], c.eou ? ['End of Unit papers', `${c.eou} papers to print, laid out like a school test, with a separate answer key`] : null, ['Certificate', 'Pass every Unit Test of the course']]),
      el('p', { class: 'hm-note' }, c.eou ? 'Unit Tests and End of Unit papers open with a plan.' : 'Unit Tests open with a plan.'), el('div', { class: 'btnrow' }, el('a', { class: 'btn', href: '#pricing' }, 'See prices'), signup())] };
  }

  /* ---------- Exam papers: Progress Check for every stage, Checkpoint for Stage 6* and Stage 9* ---------- */
  async function exams(g) {
    const c = S.courses[g], p = c.pcs, print = !p.sets, sets = p.per > 1 ? 'ABCDEFGHIJ'.slice(0, p.sets).split('') : [];   // English and the papers to print: single papers, 1 to 10
    const chip = (t, k) => el('li', { class: k }, el('b', {}, t), el('small', {}, k === 'free' ? 'Free' : 'Plan'));
    const pc = el('section', { class: 'hm-ex' }, el('h3', {}, 'Progress Check'), el('p', {}, `${c.pc} end-of-year papers, ${p.min} minutes and ${p.max} marks each.`), el('ul', {}, ...(sets.length ? sets.map(s => chip('Set ' + s, s < 'C' ? 'free' : 'paid')) : Array.from({ length: c.pc }, (_, i) => chip('Paper ' + (i + 1), i < 2 ? 'free' : 'paid')))),
      el('p', { class: 'hm-note' }, print ? 'Papers to print, each with an answer key for an adult.' : null, ' ', sets.length ? 'Each set has Paper 1 and Paper 2. Sets A to E are at normal level, Sets F to J are harder.' : `Papers ${Array.from({ length: c.pc }, (_, i) => i + 1).filter(i => !p.hard.includes(i)).join(', ')} are at normal level, Papers ${p.hard.join(', ')} are harder.`), el('a', { class: 'btn small', href: '#pc-' + g }, 'See the Progress Check papers'));
    const six = lv(g) < 7 ? 6 : 9, k = c.cps && c.cps.length ? c : S.courses[g - lv(g) + six], here = k === c;
    const cp = el('section', { class: 'hm-ex star' }, el('h3', {}, 'Checkpoint*'), here ? null : el('b', {}, name(g - lv(g) + six)), el('p', {}, `${k.cp} papers in the format of the test at the end of the stage.`), el('p', { class: 'hm-note' }, ...k.cps.map(x => el('span', {}, `${x.t}, ${x.min} minutes`))),
      el('ul', {}, ...'ABCDE'.split('').map(s => chip('Set ' + s, s < 'C' ? 'free' : 'paid'))), here ? null : el('p', { class: 'hm-note' }, 'Checkpoint papers are for Stage 6* and Stage 9* only.'), el('a', { class: 'btn small', href: '#checkpoint-' + (here ? g : g - lv(g) + six) }, 'See the Checkpoint papers'));
    return { kids: [top(g, 'Whole papers, ready for exam day', 'acc'), el('div', { class: 'hm-two' }, ...(here ? [cp, pc] : [pc, cp])), el('p', { class: 'hm-note' }, print ? 'The free papers need a free account.' : 'The clock runs as in a real test. When the learner hands in, the paper is marked and every answer is shown step by step. The free papers need a free account.'), el('div', { class: 'btnrow' }, signup())] };
  }

  /* ---------- Map and rewards: the world and story of the course, what a learner collects, the map of its units ---------- */
  async function world(g) {
    const W = Islands.world(g), idx = await get(`content/stage${g}.json`); let k = 0, i = 0;
    const units = idx.units.filter(u => u.ready).map(u => ({ n: u.n, title: u.t, blurb: '', testDone: false, lessons: (u.sections || []).map(x => ({ id: x.id, title: x.t, unit: u.n, idx: k++, stars: 0, v: [], open: true })) })).filter(u => u.lessons.length);
    const T = Islands.theme(W), St = Islands.story(W, units), gem = { science: 'specimen', maths: 'number gem', esl: 'word gem' }[W.subject || 'science'];
    const pic = el('div', { class: 'lpw-pic' }), txt = el('p', { class: 'lpw-txt', 'aria-live': 'polite' }), voice = new Audio(); live = { stop: () => voice.pause() };
    const back = el('button', { type: 'button', class: 'btn small', 'aria-label': 'Back', onclick: () => { i--; draw(); } }, '←'), next = el('button', { type: 'button', class: 'btn small primary', id: 'lpwNext', onclick: () => { i++; draw(true); } }, 'Next →');
    const draw = speak => { pic.innerHTML = Islands.storyScene(St[i][0], W, units); txt.textContent = St[i][1]; back.disabled = i === 0; next.disabled = i === St.length - 1; voice.pause(); if (speak) { voice.src = Islands.voice(W, 'story', i + 1); voice.play().catch(() => { }); } };   // worlds without recorded voices stay quiet
    const prize = (art, t, d) => el('li', {}, el('span', { 'aria-hidden': 'true' }, art), el('div', {}, el('b', {}, t), el('small', {}, d)));
    draw(); const sea = el('div', { class: 'lpw-sea' }); sea.style.background = T.bg; sea.innerHTML = Islands.map(W, units, innerWidth < 700, {});   // set by hand: el() would turn the blues of the map into the greys of the site
    return { kids: [top(g, W.title, 'acc'), el('div', { class: 'hm-two' }, el('div', { class: 'lpw-story' }, pic, txt, el('div', { class: 'btnrow' }, el('button', { type: 'button', class: 'btn small', onclick: () => draw(true) }, 'Listen'), back, next)),
        el('ul', { class: 'hm-prizes' }, prize(ic('star', 34), `${k * 3} stars`, 'Up to 3 in every lesson'), prize(ic('folders', 34), `${k} ${gem}s`, 'One for each finished lesson'), prize(el('span', { html: Islands.journeyBadge(W, true) }), 'The badge of the stage', 'With a plan: pass every Unit Test'), prize(ic('trophy', 34), 'A certificate', 'With a plan: a code that anyone can check'))),
      el('div', { class: 'lpw-map' }, sea, el('div', { class: 'lpw-fade' }, el('button', { type: 'button', class: 'btn gold', id: 'lpwOpen', onclick: () => go('stage-' + g) }, 'Open the whole map')))] };
  }

  /* ---------- the chosen course: its numbers and its units ---------- */
  const hours = s => { const h = Math.floor(s / 3600), m = Math.round(s / 60) % 60; return h ? `${h} h ${m} min` : `${m} min`; };
  const fact = (n, t, d) => el('div', {}, el('dt', {}, t), el('dd', {}, num(n)), d ? el('small', {}, d) : null);
  function courseFacts(box, c, g) {
    box.replaceChildren(el('b', {}, el('span', {}, name(g)), ' in numbers'), el('dl', {}, fact(c.units, 'units'), fact(c.lessons, 'lessons'), fact(c.films, 'lesson films', hours(c.sec)), fact(c.questions, 'practice questions'), fact(c.tests, 'Unit Tests', 'Paper A and Paper B'), c.eou ? fact(c.eou, 'End of Unit papers', 'to print') : null, c.xp ? fact(c.xp, 'unit experiments') : null, c.books ? fact(c.books, 'lesson books', 'to print') : null, fact(c.pc, 'Progress Check papers'), c.cp ? fact(c.cp, 'Checkpoint papers*') : null));
  }
  async function courseUnits(sec, g) {
    const my = sec._g = g, idx = await get(`content/stage${g}.json`).catch(() => null); if (sec._g !== my) return; if (!idx) return sec.replaceChildren(el('p', {}, 'This part did not load.'), again()); const wide = innerWidth > 700;
    // the invitation to try stands only where a visitor may watch (Core.PREVIEW, the same list as the film gate); every other unit shows its lessons and what opens them (PREVIEW-RIGHT-01)
    const card = ({ n, t, sections, ready }) => { const head = k => [unitIcon(n, g), el('span', { class: 'lp-ut' }, el('small', {}, 'UNIT ' + n), el('br'), el('b', { 'data-notr': '' }, t)), k];
      return !ready ? el('div', { class: 'card lp-unit off' }, ...head(el('span', { class: 'lp-tag' }, 'Soon'))) : Core.PREVIEW.includes(n) ? el('button', { type: 'button', class: 'card lift lp-unit', onclick: () => openPreview(g, n) }, ...head(el('span', { class: 'hm-tag now' }, `Try ${n}.1 free`)))
        : el('details', { class: 'card lp-unit lp-more' }, el('summary', {}, ...head(el('span', { class: 'lp-tag' }, 'See the lessons'))), el('ul', { 'data-notr': '' }, ...(sections || []).map(x => el('li', {}, `${x.id} ${x.t}`))), el('p', {}, 'These lessons open with an account and a plan. ', el('a', { href: '#signup' }, 'Create an account'))); };
    const box = el('details', { class: 'hm-units', open: wide || null }, el('summary', {}, `All ${idx.units.length} units`), el('div', { class: 'lp-ugrid' }, ...idx.units.map(card)));
    sec.replaceChildren(el('div', { class: 'btnrow between' }, el('h2', {}, el('span', {}, name(g)), ': every unit'), el('button', { type: 'button', class: 'btn small', id: 'lpOpenCourse', onclick: () => go('stage-' + g) }, 'Open the course page')), box);
  }

  /* ---------- Unit 3 of all 27 courses, and every number ---------- */
  function stageCards(sec) {
    const keys = n => [n, n + 10, n + 20], sum = (n, k) => keys(n).reduce((a, g) => a + S.courses[g][k], 0), T = S.total;
    const row = g => { const u = S.courses[g].u3, id = u.l[0][0]; return el('li', {}, unitIcon(3, g), el('div', {}, el('small', {}, subj(g)), el('details', { 'data-notr': '' }, el('summary', {}, u.t), el('ul', {}, ...u.l.map(([i, t]) => el('li', {}, `${i} ${t}`))))), el('button', { type: 'button', class: 'btn small', 'data-u3': g, 'aria-label': `Open lesson ${id} of ${name(g)} free`, onclick: () => openPreview(g, id) }, 'Free')); };
    const card = n => el('article', { class: 'hm-stage' + (star(n) ? ' star' : ''), 'data-stage': n }, el('header', {}, el('h3', {}, stage(n)), el('small', {}, n < 7 ? 'Cambridge Primary' : 'Cambridge Lower Secondary', `, about age ${n + 4} to ${n + 5}`)),
      el('dl', {}, fact(sum(n, 'questions'), 'practice questions'), fact(sum(n, 'tests'), 'Unit Tests'), fact(sum(n, 'pc'), 'Progress Check papers'), star(n) ? fact(sum(n, 'cp'), 'Checkpoint papers*') : null, fact(sum(n, 'eou'), 'End of Unit papers'), fact(sum(n, 'films'), 'lesson films')), el('b', { class: 'hm-u3t' }, 'Unit 3, free in all three subjects'), el('ul', { class: 'hm-u3' }, ...keys(n).map(row)));
    const COL = [['units', 'Units'], ['lessons', 'Lessons'], ['films', 'Films'], ['questions', 'Practice questions'], ['tests', 'Unit Tests'], ['eou', 'End of Unit papers'], ['xp', 'Experiments'], ['books', 'Lesson books'], ['pc', 'Progress Check'], ['cp', 'Checkpoint']], cells = c => COL.map(([k]) => el('td', {}, c[k] ? num(c[k]) : '–'));
    const table = el('table', { id: 'homeTable' }, el('thead', {}, el('tr', {}, el('th', { scope: 'col' }, 'Course'), ...COL.map(x => el('th', { scope: 'col' }, x[1])))), el('tbody', {}, ...ALL.flatMap(n => keys(n).map((g, i) => el('tr', { class: (star(n) ? 'star' : '') + (i ? '' : ' first'), 'data-g': g }, el('th', { scope: 'row' }, name(g)), ...cells(S.courses[g]))))), el('tfoot', {}, el('tr', {}, el('th', { scope: 'row' }, 'All 27 courses'), ...cells(T))));
    sec.replaceChildren(el('div', { class: 'hm-h' }, el('h2', {}, 'Nine stages, 27 courses, Unit 3 free in each'), el('p', {}, 'The free button opens the first lesson of Unit 3 at once: its film and its practice. A free account opens the whole of Unit 3 in your stage, in all three subjects, one lesson after the other.'), el('p', { class: 'hm-star' }, '* Stage 6 and Stage 9 are Checkpoint years: many exercises, a test for every unit, Progress Check papers and Checkpoint papers as well.')),
      el('div', { class: 'hm-stages' }, ...ALL.map(card)), el('details', { class: 'hm-table' }, el('summary', {}, 'Every number, course by course'), el('div', { tabindex: '0', role: 'region', 'aria-label': 'Every number, course by course' }, table)));
  }

  const list = (h, k, items, btn) => el('article', { class: 'hm-col ' + k }, el('h3', {}, h), el('ul', {}, ...items.map(x => el('li', {}, x))), btn || null);
  function freeBand(sec, to) {
    sec.append(el('div', { class: 'hm-h' }, el('h2', {}, 'What is free, and what a plan opens')), el('div', { class: 'hm-cols' },
      list('Free now, no account', 'now', ['Lessons 1.1 and 3.1 of all 27 courses: the film, the notes and the practice', 'Games, speaking and real questions on this page', 'Five word games for Stages 1 to 5', '28 models to move in Science, Mathematics and English', 'The list of every exam paper'], el('button', { type: 'button', class: 'btn gold', onclick: () => to('try') }, 'Try Unit 3')),
      list('Free with an account', 'acc', ['The whole of Unit 3 in your stage, in all three subjects, one lesson after the other: every film and the core questions', 'The notes of Unit 3, and its book where the course has one', 'Progress Check and Checkpoint: the first two sets or papers', 'The Unit 3 experiment in Science', 'Progress and streak, saved on any device'], signup()),
      list('With a plan for 6 months or 1 year', 'plan', ['Every unit of the subjects you choose', 'Every level of practice, and target practice on weak points', 'All Unit Tests, End of Unit papers and exam papers of your subjects', 'A report by e-mail every week, if a parent wants it', 'A certificate when every Unit Test is passed', '1-year plan: Tutor Camday, if a parent allows the AI'], el('a', { class: 'btn', href: '#pricing' }, 'See prices'))));
  }
  /* ---------- who uses Camday, and who may do what (checked against web/school.js and web/core.js) ---------- */
  function rolesBand(sec) {
    const own = 'Own classes', all = 'Every class', yes = 'Yes', WHO = ['Learner', 'Parent', 'Teacher', 'School manager'], R = [['Lessons, practice, games, tests and exam papers', yes, '', '', ''], ['Open the account and choose the plan', 'From age 16', yes, '', 'With Camday'], ['Allow the AI and the microphone', 'From age 16', yes, '', 'If parents agreed'],
      ['Make classes, add teachers and students', '', '', '', yes], ['Set homework and class tests', '', '', own, all], ['See results and the units to revise', 'Own work', 'By e-mail, with a family plan', own, all], ['Download the class list with progress', '', '', own, all], ['Give a student a new password', '', '', own, all]];
    sec.append(el('div', { class: 'hm-h' }, el('h2', {}, 'For learners, parents, teachers and schools'), el('p', {}, 'A family shares one account. At a school every student, teacher and manager has a login of their own.')), el('div', { class: 'hm-cols four' },
      list('Learner', '', ['The film stops to ask you questions', 'A second try after a wrong answer, with a hint', 'Progress saved on any device'], signup()),
      list('Parent', '', ['Opens the account for a child under 16', 'Pays once; nothing renews by itself', 'A switch each for AI, microphone and reports'], el('a', { class: 'btn', href: '#pricing' }, 'See prices')),
      list('Teacher', '', ['Sees only the classes the school gives', 'Sets a unit as homework, with a date', 'Builds a class test from up to 30 questions'], el('a', { class: 'btn', href: '#signin' }, 'Log in')),
      list('School manager', 'star', ['Pastes a class list: every student gets a login', 'Students need no e-mail address', 'From 50 students, for 6 months or 1 year'], el('a', { class: 'btn gold', href: '#schools' }, 'Camday for schools'))),
      el('div', { class: 'hm-table open' }, el('div', { tabindex: '0', role: 'region', 'aria-label': 'Who may do what' }, el('table', { id: 'homeRoles' }, el('thead', {}, el('tr', {}, ...['Who may do what', ...WHO].map(x => el('th', { scope: 'col' }, x)))), el('tbody', {}, ...R.map(([h, ...c]) => el('tr', {}, el('th', { scope: 'row' }, h), ...c.map((x, i) => el('td', { class: x ? 'yes' : 'no', title: WHO[i] }, x || '–')))))))),   // on a phone each row is a small list; the names of the columns come from the titles
      el('p', { class: 'hm-note' }, 'The login of a teacher or a manager is for classes and results. It does not open the lessons.'));
  }
  function steps() {
    const one = (t, d) => el('li', {}, el('b', {}, t), el('p', {}, d));
    return el('section', { class: 'hm-sec', id: 'steps' }, el('div', { class: 'hm-h' }, el('h2', {}, 'Three steps to start')), el('ol', { class: 'hm-steps' }, one('Try Unit 3', 'Choose a subject and a stage on this page. No account needed.'), one('Create a free account', 'A parent signs up for a child under 16. A short quiz helps to choose the stage.'), one('Choose a plan when you are ready', 'One, two or three subjects, for 6 months or 1 year. Nothing renews by itself.')),
      el('div', { class: 'btnrow hm-mid' }, signup(), el('a', { class: 'lp-prices', id: 'lpPrices', href: '#pricing' }, 'See prices')));
  }
  return { view };
};
