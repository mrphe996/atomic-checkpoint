/* Camday unit experiments (Science): one hands-on experiment per unit, done on the picture itself, before the Unit Test.
   It plays like a game: things are picked up and dragged onto each other, and they react (a bottle tips and pours, drops fall
   and the colour spreads). Each mission is a goal reached by experimenting, any number of tries; "Start again" sets up a
   fresh bench with new amounts. After 3 slips in a mission a hand shows the next move. A short guide video (or the same
   moves played by the hand) shows how before starting. The Unit Test opens once every mission is done (Core.missingForTest).
   CamExp.add(unitId, { title, aim, brief: { task, todo, nottodo }, video, missions, build(el, api) })
   build returns { hint(missionId) → { from:[x,y], to?:[x,y], say }, demo: async (api) => …, stop } */
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const mk = (ns) => (tag, a = {}, ...kids) => { const n = ns ? document.createElementNS(NS, tag) : document.createElement(tag); for (const [k, v] of Object.entries(a)) { if (k.startsWith('on')) n.addEventListener(k.slice(2), v); else if (v != null && v !== false) n.setAttribute(k, v); } kids.flat(9).forEach(c => c != null && c !== false && n.append(c.nodeType ? c : document.createTextNode(c))); return n; };
  const H = mk(false), S = mk(true);
  const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const REG = {};

  /* ---------------------------------------------------------------- little sounds made on the spot (no files) */
  let AC = null;
  function tone(kind) {
    try {
      AC = AC || new (window.AudioContext || window.webkitAudioContext)(); const t = AC.currentTime, g = AC.createGain(); g.connect(AC.destination);
      if (kind === 'drip') { const o = AC.createOscillator(); o.type = 'sine'; o.frequency.setValueAtTime(900, t); o.frequency.exponentialRampToValueAtTime(380, t + .12); g.gain.setValueAtTime(.18, t); g.gain.exponentialRampToValueAtTime(.001, t + .16); o.connect(g); o.start(t); o.stop(t + .17); }
      else if (kind === 'pour') { const n = AC.createBufferSource(), b = AC.createBuffer(1, AC.sampleRate * .7, AC.sampleRate), d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / d.length); n.buffer = b; const f = AC.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 900; n.connect(f); f.connect(g); g.gain.setValueAtTime(.12, t); n.start(t); }
      else if (kind === 'clink') { const o = AC.createOscillator(); o.type = 'triangle'; o.frequency.setValueAtTime(1800, t); g.gain.setValueAtTime(.08, t); g.gain.exponentialRampToValueAtTime(.001, t + .25); o.connect(g); o.start(t); o.stop(t + .26); }
    } catch (e) { }
  }
  const sfx = n => { try { if (window.Sfx) Sfx.play(n, { wait: 0 }); } catch (e) { } };

  /* ---------------------------------------------------------------- the page: brief → (guide video) → bench */
  function room(def, saved, onSave) {
    const rec = Object.assign({ done: false, tries: 0, missions: {} }, saved || {});
    const wrap = H('div', { class: 'xp' });
    const list = H('ol', { class: 'xp-missions' }), msg = H('p', { class: 'xp-msg', role: 'status', 'aria-live': 'polite' });
    const bench = H('div', { class: 'xp-bench' }), side = H('div', { class: 'xp-side' }), passBox = H('div', { class: 'xp-pass' });
    let now = {}, inst = null, slips = 0, busyHint = false;
    const showMe = H('button', { type: 'button', class: 'btn small ghost', onclick: () => hint(true) }, '👆 Show me');
    const restart = H('button', { type: 'button', class: 'btn small', onclick: () => { if (Object.keys(now).length && !confirm('Start the experiment again from the beginning? The bench is cleared and the amounts change.')) return; setup(); } }, '↺ Start again');
    const briefBtn = H('button', { type: 'button', class: 'btn small ghost', onclick: () => intro() }, '📋 Task and guide video');
    const head = H('div', { class: 'xp-head' }, H('div', {}, H('p', { class: 'eyebrow', style: 'margin:0' }, 'Unit experiment'), H('h2', { style: 'margin:2px 0 4px' }, def.title), H('p', { class: 'muted', style: 'margin:0' }, def.aim)), H('div', { class: 'xp-tools' }, briefBtn, showMe, restart));
    const play = H('div', { class: 'xp-play' }, list, H('div', { class: 'xp-grid' }, bench, side), msg, passBox);
    const introBox = H('div', { class: 'xp-intro' });
    wrap.append(head, introBox, play);

    function drawList() {
      list.innerHTML = ''; const c = cur();
      def.missions.forEach((m, i) => list.append(H('li', { class: now[m.id] ? 'ok' : m === c ? 'cur' : '' }, H('span', { class: 'xp-dot', 'aria-hidden': 'true' }, now[m.id] ? '✓' : i + 1), H('div', {}, H('b', {}, m.t), m === c ? H('div', { class: 'xp-how' }, m.how) : null))));
      passBox.innerHTML = '';
      if (rec.done && !api.demoing) passBox.append(H('div', { class: 'xp-done' }, H('b', {}, '✓ Experiment passed'), H('span', {}, def.missions.every(m => now[m.id]) ? ' You reached every goal. Start again to try for a better result, or go on to the Unit Test.' : ' You have passed this experiment before. Try it again any time.'), def.next ? H('a', { class: 'btn primary small', href: def.next }, 'Go to the Unit Test →') : null));
    }
    const cur = () => def.missions.find(m => !now[m.id]);
    // finished: a celebration over the bench – praise, what they did, and the way on to the Unit Test
    const PRAISE = ['Brilliant work, scientist!', 'You did it – what a scientist!', 'Fantastic experimenting!', 'Super job in the lab!'];
    function cheer() {
      sfx('xong-practice-lon'); const old = bench.querySelector('.xp-cheer'); if (old) old.remove();
      const conf = H('div', { class: 'xp-confetti', 'aria-hidden': 'true' }, ...Array.from({ length: 36 }, (_, k) => H('i', { style: `left:${(k * 37) % 100}%;background:${['#F3BF69', '#3FAE49', '#2363AE', '#E2231A', '#8E6CC9'][k % 5]};animation-delay:${(k % 9) * .12}s;animation-duration:${1.8 + (k % 5) * .3}s` })));
      const lines = (inst && inst.report ? inst.report() : []).map(t => H('li', {}, t));
      const box = H('div', { class: 'xp-cheer', role: 'dialog', 'aria-label': 'Experiment complete' }, conf,
        H('div', { class: 'xp-cheercard' }, H('div', { class: 'xp-badge', 'aria-hidden': 'true' }, '★'), H('h3', {}, PRAISE[Math.floor(Math.random() * PRAISE.length)]),
          H('p', {}, 'You reached every goal and passed the experiment. You are ready for the Unit Test – go and show what you know!'),
          lines.length ? H('ul', {}, lines) : null,
          H('div', { class: 'xp-cheerbtns' }, def.next ? H('a', { class: 'btn primary', href: def.next }, 'Go to the Unit Test →') : null, H('button', { type: 'button', class: 'btn', onclick: () => box.remove() }, 'Look at my bench'))));
      bench.append(box); bench.scrollIntoView({ block: 'center', behavior: 'smooth' }); const a = box.querySelector('a, button'); if (a) a.focus({ preventScroll: true });
    }
    async function hint(asked) {
      const m = cur(); if (!m || !inst || !inst.hint || busyHint) return;
      const h = inst.hint(m.id); if (!h) return;
      busyHint = true; api.say((asked ? '' : 'Let me show you. ') + h.say, 'tip');
      try { if (h.from) for (let k = 0; k < 2; k++) await api.hand(h.from, h.to); } finally { busyHint = false; }
    }
    const api = {
      say(t, kind) { msg.textContent = t; msg.className = 'xp-msg' + (kind ? ' ' + kind : ''); },
      slip(t) { api.say(t, 'warn'); sfx('sai-nho'); slips++; if (slips >= 3 && !api.demoing) { slips = 0; setTimeout(() => hint(false), 700); } },
      done(id, note) {
        if (now[id]) return; now[id] = true; slips = 0;
        const m = def.missions.find(x => x.id === id); api.say('Goal reached: ' + m.t + '.' + (note ? ' ' + note : ''), 'ok');
        if (!api.demoing) { rec.missions[id] = true; if (def.missions.every(x => now[x.id])) { rec.done = true; rec.at = Date.now(); setTimeout(cheer, 900); } else sfx('dung'); onSave(rec); }
        drawList();
      },
      is: id => !!now[id], side, rec, save: () => { if (!api.demoing) onSave(rec); }, rnd, shuffle, S, H, wait, tone, demoing: false, hand: null
    };
    function setup(demo) {
      if (inst && inst.stop) try { inst.stop(); } catch (e) { }
      now = {}; slips = 0; api.demoing = !!demo; if (!demo) { rec.tries = (rec.tries || 0) + 1; onSave(rec); }
      bench.innerHTML = ''; side.innerHTML = ''; api.say(def.start || 'Read the first goal, then try things on the bench.');
      inst = def.build(bench, api) || {}; drawList();
    }
    function intro() {   // the task, what to do and not do, and the guide video – first time in, and any time from the button
      play.hidden = true; introBox.hidden = false; introBox.innerHTML = '';
      const b = def.brief || {};
      const vid = def.video ? H('video', { class: 'xp-video', src: def.video, controls: '', playsinline: '', preload: 'metadata', poster: def.poster || null }) : null;
      if (vid) vid.addEventListener('error', () => { vid.replaceWith(H('p', { class: 'muted' }, 'The video could not load. Press "Play the guide" to see the steps on the bench.')); guideBtn.hidden = false; });
      const guideBtn = H('button', { type: 'button', class: 'btn small', onclick: () => demo() }, '▶ Play the guide on the bench'); guideBtn.hidden = !!vid;
      introBox.append(H('div', { class: 'xp-brief' },
        H('div', {}, H('h3', { style: 'margin:0 0 6px' }, 'Your task'), H('p', { style: 'margin:0 0 10px' }, b.task || def.aim),
          H('div', { class: 'xp-dodont' }, H('div', { class: 'xp-do' }, H('b', {}, '✓ You need to'), H('ol', {}, (b.todo || def.missions.map(m => m.t)).map(t => H('li', {}, t)))),
            H('div', { class: 'xp-dont' }, H('b', {}, '✗ You do not need to'), H('ul', {}, (b.nottodo || []).map(t => H('li', {}, t))))),
          H('p', { class: 'muted', style: 'margin:10px 0 0;font-size:14px' }, 'Slipped three times on a step? A hand will show you the next move. You can also press 👆 Show me at any time.')),
        H('div', { class: 'xp-vidbox' }, H('b', {}, '▶ Guide video'), vid,
          H('div', { style: 'display:flex;gap:8px;flex-wrap:wrap;margin-top:8px' }, guideBtn,
            H('button', { type: 'button', class: 'btn primary', onclick: () => { if (vid) vid.pause(); introBox.hidden = true; play.hidden = false; setup(); } }, 'Start the experiment →')))));
    }
    async function demo(opts = {}) {   // the guide: the bench plays itself, a hand doing every move (also how the guide video is filmed)
      introBox.hidden = true; play.hidden = false; setup(true);
      if (!inst.demo) return;
      try { await inst.demo(api); } catch (e) { console.error(e); }
      if (opts.keep) { wrap.dataset.demoDone = '1'; return; }
      api.say('That is how it works. Now it is your turn.', 'ok'); await wait(1800); setup();
    }
    // the pointing hand: moves to `from`, presses, carries to `to` (a drag) or taps, then lets go
    api.hand = async (from, to) => {
      const svg = bench.querySelector('svg'); if (!svg || !from) return;
      let h = svg.querySelector('.xp-hand');
      if (!h) h = S('g', { class: 'xp-hand', 'pointer-events': 'none' }, S('circle', { class: 'xp-ring', r: 20, fill: 'none', stroke: '#F3BF69', 'stroke-width': 6, opacity: 0 }),
        S('path', { d: 'M0 0l-2 -26a7 7 0 0 1 14 0l1 14 2 -4a7 7 0 0 1 13 3l1 4 2 -3a7 7 0 0 1 13 4l0 5a7 7 0 0 1 12 4v20c0 22 -14 34 -34 34c-16 0 -24 -8 -30 -20l-14 -26a7 7 0 0 1 12 -7z', fill: '#FFE0C2', stroke: '#2F3B57', 'stroke-width': 3, 'stroke-linejoin': 'round', transform: 'translate(-4 26)' }));
      svg.append(h); h.style.opacity = 1;
      const set = (x, y, s = 1) => h.setAttribute('transform', `translate(${x} ${y}) scale(${s})`);
      const ring = h.querySelector('.xp-ring');
      const glide = (a, b, ms) => { const t0 = performance.now(); return new Promise(res => { const f = t => { const k = Math.min(1, (t - t0) / ms), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; set(a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e); if (k < 1) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); }); };
      await glide([from[0] + 70, from[1] + 90], from, 450);
      ring.setAttribute('opacity', 1); set(from[0], from[1], .88); await wait(280);
      if (to) { await glide(from, to, 950); await wait(150); }
      ring.setAttribute('opacity', 0); set((to || from)[0], (to || from)[1], 1); await wait(380); h.style.opacity = 0; await wait(120);
    };
    wrap.stop = () => { if (inst && inst.stop) try { inst.stop(); } catch (e) { } };
    wrap.demo = demo;
    if (/[?&]xpdemo=1/.test(location.search)) { wrap.classList.add('xp-filming'); setTimeout(() => demo({ keep: true }), 50); }
    else if (rec.tries) setup(); else intro();
    return wrap;
  }

  /* ---------------------------------------------------------------- shared: universal indicator colours */
  const UI_COL = ['#C8102E', '#E2231A', '#F15A22', '#F7941D', '#FBB116', '#F4E21C', '#B5D334', '#3FAE49', '#169C7A', '#1B8FA9', '#2363AE', '#2E3F95', '#4B2F8C', '#5B2A86', '#4A1F6E'];   // pH 0–14
  const uiCol = ph => UI_COL[Math.max(0, Math.min(14, Math.round(ph)))];

  /* ---------------------------------------------------------------- drag and drop on an svg; tap one thing then another also works (keys, switches) */
  function dragKit(svg, api) {
    const targets = []; let held = null;
    const pt = e => { const p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; return p.matrixTransform(svg.getScreenCTM().inverse()); };
    const hit = (x, y, it) => targets.find(t => (!t.accept || t.accept(it)) && x >= t.box[0] && x <= t.box[0] + t.box[2] && y >= t.box[1] && y <= t.box[1] + t.box[3]);
    const lit = t => targets.forEach(x => x.el && x.el.classList.toggle('xp-over', x === t));
    function tween(it, to, ms, r = 0) { const a = [it.x, it.y], r0 = it.r || 0; const t0 = performance.now(); return new Promise(res => { const f = t => { const k = Math.min(1, (t - t0) / ms), e = 1 - Math.pow(1 - k, 3); it.place(a[0] + (to[0] - a[0]) * e, a[1] + (to[1] - a[1]) * e, r0 + (r - r0) * e); if (k < 1) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); }); }
    function item(g, o) {   // o: { label, kind, home:[x,y], pick() → false to refuse, tap() }
      const it = Object.assign({ g, x: o.home[0], y: o.home[1], r: 0 }, o);
      it.place = (x, y, r = 0) => { it.x = x; it.y = y; it.r = r; g.setAttribute('transform', `translate(${x} ${y}) rotate(${r})`); };
      it.place(it.x, it.y); it.back = () => tween(it, it.home, 260);
      g.classList.add('xp-tap'); g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button'); g.setAttribute('aria-label', o.label);
      let start = null, off = null, moved = false;
      g.addEventListener('pointerdown', e => {
        if (api.demoing || it.lock) return; if (it.pick && it.pick() === false) return;
        e.preventDefault(); const p = pt(e); start = p; off = [p.x - it.x, p.y - it.y]; moved = false; if (g.nextSibling) svg.insertBefore(g, svg.querySelector('.xp-hand')); try { g.setPointerCapture(e.pointerId); } catch (x) { } g.classList.add('xp-lift');
      });
      g.addEventListener('pointermove', e => { if (!start) return; const p = pt(e); if (!moved && Math.hypot(p.x - start.x, p.y - start.y) < 6) return; moved = true; it.place(p.x - off[0], p.y - off[1]); lit(hit(p.x, p.y, it)); });
      g.addEventListener('pointerup', e => {
        if (!start) return; const p = pt(e); start = null; g.classList.remove('xp-lift'); lit(null);
        if (!moved) { if (it.tap) it.tap(); else choose(it); return; }
        const t = hit(p.x, p.y, it); if (t) dropOn(it, t); else it.back();
      });
      g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); if (it.lock) return; if (it.tap) it.tap(); else if (!it.pick || it.pick() !== false) choose(it); } });
      return it;
    }
    function choose(it) { if (held === it) { held = null; it.g.classList.remove('xp-hold'); return; } if (held) held.g.classList.remove('xp-hold'); held = it; it.g.classList.add('xp-hold'); api.say(`You are holding the ${it.label}. Now tap where it goes, or drag it there.`); }
    function target(el, box, o) {   // o: { label, accept(item), take(item) → true when used }
      const t = Object.assign({ el, box }, o); targets.push(t);
      const onTap = () => { if (!held || api.demoing) return; const h = held; held = null; h.g.classList.remove('xp-hold'); if (!t.accept || t.accept(h)) dropOn(h, t); else api.slip(`The ${h.label} does not go there.`); };
      if (el) { el.classList.add('xp-target'); el.addEventListener('click', onTap); }
      t.tap = onTap; return t;
    }
    async function dropOn(it, t) { const used = await t.take(it); if (!used) it.back(); }
    return { item, target, tween };
  }

  /* ================================================================ Stage 7 · Unit 8 · Acids and alkalis */
  REG['stage7-unit08'] = {
    title: 'Testing and neutralising',
    aim: 'Find out which everyday liquids are acids and which are alkalis, then make an acid neutral one drop at a time.',
    video: 'media/xp/s7u08-guide.mp4', poster: 'media/xp/s7u08-guide.jpg',
    brief: {
      task: 'You are a lab technician. Six bottles have lost their safety labels. Use universal indicator to find out whether each liquid is an acid, neutral or an alkali. Then use sodium hydroxide to make a beaker of hydrochloric acid exactly neutral.',
      todo: ['Put on the safety goggles before you touch any bottle.', 'Test each of the six liquids once: pour it, predict, add indicator, then match its colour on the pH chart.', 'Neutralise the acid: add alkali drop by drop until the mixture is green (pH 7), then press "It is neutral".'],
      nottodo: ['Learn the pH numbers by heart – the chart tells you.', 'Get your predictions right – they are not marked.', 'Mix two liquids in one tube, or test a liquid twice.', 'Finish in one go – you can start again as often as you like.']
    },
    start: 'Goal 1: before you handle acids and alkalis, protect your eyes.',
    missions: [
      { id: 'safe', t: 'Get ready to work safely', how: 'Drag the safety goggles onto the scientist’s eyes.' },
      { id: 'test', t: 'Test all six liquids', how: 'Drag a bottle onto an empty test tube to pour. Choose your prediction in the bubble. Drag the indicator dropper onto the tube. Then drag the matching colour card from the pH chart onto the tube.' },
      { id: 'neut', t: 'Neutralise the acid', how: 'Drag the sodium hydroxide dropper onto the beaker, then tap its red bulb to add one drop at a time. Too far? Put the acid dropper on the beaker and add a drop back. When it is green, press "It is neutral".' }
    ],
    build(el, api) {
      const { S, H } = api;
      const LIQ = api.shuffle([['lemon juice', 2, '#FFF3B0'], ['vinegar', 3, '#FBF6E9'], ['pure water', 7, '#EAF6FF'], ['baking soda solution', 9, '#F4F6F8'], ['soap solution', 10, '#F1ECF8'], ['dilute sodium hydroxide', 13, '#EEF3F5']]);
      const V = api.rnd(10, 18), N = api.rnd(12, 26);   // N drops of this alkali neutralise the acid (its strength changes each run)
      const st = { goggles: false, tubes: LIQ.map(() => ({ liq: null, ind: false, read: false, guess: null })), alk: 0, acid: 0, dock: null, bubble: null };
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Lab bench: a scientist, safety goggles, six bottles, universal indicator, a pH colour chart, a rack of six test tubes, two dropper bottles and a beaker of acid' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      const K = dragKit(svg, api);
      const typeOf = ph => ph < 7 ? 'acid' : ph > 7 ? 'alkali' : 'neutral';
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      add(S('rect', { x: 170, y: 172, width: 610, height: 10, rx: 3, fill: '#B89A74' }));   // shelf
      // ---- the scientist
      const sci = add(S('g', { transform: 'translate(20 250)' }, S('path', { d: 'M20 270v-110q0 -30 50 -30t50 30v110z', fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }),
        S('circle', { cx: 70, cy: 70, r: 46, fill: '#F2C9A0', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: 'M26 58q10 -44 54 -40q30 4 36 30q-30 -10 -60 6z', fill: '#3B2A20' }),
        S('circle', { cx: 54, cy: 74, r: 4, fill: '#2F3B57' }), S('circle', { cx: 86, cy: 74, r: 4, fill: '#2F3B57' }), S('path', { class: 'xp-mouth', d: 'M58 96q12 6 24 0', fill: 'none', stroke: '#2F3B57', 'stroke-width': 3, 'stroke-linecap': 'round' })));
      const gogG = add(S('g', {}, S('path', { d: 'M0 14q0 -14 20 -14h46q20 0 20 14v8q0 14 -18 14h-10q-8 0 -12 -8q-4 8 -12 8h-16q-18 0 -18 -14z', fill: '#BFE3F7', 'fill-opacity': .85, stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: 'M0 16h-10M86 16h10', stroke: '#2F3B57', 'stroke-width': 4 })));
      const gog = K.item(gogG, { label: 'safety goggles', kind: 'goggles', home: [30, 470] });
      const gogLbl = add(S('text', { x: 72, y: 518, 'text-anchor': 'middle', class: 'xp-sm2' }, 'safety goggles'));
      const faceT = K.target(sci, [10, 250, 150, 160], { label: 'the scientist', accept: it => it.kind === 'goggles', take: async it => { await K.tween(it, [47, 306], 250); it.lock = true; st.goggles = true; gogLbl.remove(); tone('clink'); sci.querySelector('.xp-mouth').setAttribute('d', 'M56 92q14 14 28 0'); api.done('safe', 'Now the bottles are safe to use.'); return true; } });
      const safe = () => { if (st.goggles) return true; api.slip('Stop! Put on the safety goggles first: acids and alkalis can hurt your eyes.'); return false; };
      // ---- liquid bottles on the shelf
      const bottles = LIQ.map((L, i) => {
        const x = 196 + i * 80, g = add(S('g', {}, S('rect', { x: 14, y: 0, width: 24, height: 16, rx: 3, fill: '#2F3B57' }), S('path', { d: 'M4 26q0 -10 10 -10h24q10 0 10 10v86h-44z', fill: L[2], stroke: '#2F3B57', 'stroke-width': 2.5 }),
          S('rect', { x: 8, y: 52, width: 36, height: 34, rx: 4, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 1.5 }), S('text', { x: 26, y: 75, 'text-anchor': 'middle', class: 'xp-sm' }, String.fromCharCode(65 + i))));
        add(S('text', { x: x + 26, y: 198, 'text-anchor': 'middle', class: 'xp-lbl2' }, ...wrapText(L[0], 12).map((t, k) => S('tspan', { x: x + 26, dy: k ? 14 : 0 }, t))));
        return K.item(g, { label: L[0], kind: 'liquid', i, home: [x, 58], pick: () => safe() });
      });
      // ---- universal indicator: a dropper standing in its bottle
      add(S('path', { d: 'M712 170v-74q0 -10 10 -10h32q10 0 10 10v74z', fill: '#3FAE49', stroke: '#2F3B57', 'stroke-width': 2.5 }), S('text', { x: 738, y: 198, 'text-anchor': 'middle', class: 'xp-lbl2' }, S('tspan', { x: 738 }, 'universal'), S('tspan', { x: 738, dy: 14 }, 'indicator')));
      const dropperShape = c => S('g', {}, S('rect', { x: -10, y: -42, width: 20, height: 28, rx: 10, fill: '#C8384A', stroke: '#2F3B57', 'stroke-width': 2, class: 'xp-bulb' }), S('path', { d: 'M-5 -14h10l-2 46h-6z', fill: '#EAF2FA', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: -3, y: 10, width: 6, height: 20, fill: c }));
      const ind = K.item(add(dropperShape('#3FAE49')), { label: 'indicator dropper', kind: 'ind', home: [738, 78], pick: () => safe() });
      // ---- pH chart: colour cards that can be dragged onto a tube
      add(S('text', { x: 178, y: 262, class: 'xp-lbl' }, 'pH chart'), S('text', { x: 250, y: 318, class: 'xp-sm2' }, '← more acidic'), S('text', { x: 758, y: 318, 'text-anchor': 'end', class: 'xp-sm2' }, 'more alkaline →'));
      const cardXY = ph => [250 + (ph - 1) * 36 + 17, 258];
      const cards = UI_COL.slice(1).map((c, k) => { const ph = k + 1, x = 250 + k * 36;
        add(S('rect', { x, y: 238, width: 34, height: 40, rx: 5, fill: c, opacity: .35 }), S('text', { x: x + 17, y: 296, 'text-anchor': 'middle', class: 'xp-sm' }, String(ph)));
        return K.item(add(S('g', {}, S('rect', { x: 0, y: 0, width: 34, height: 40, rx: 5, fill: c, stroke: '#fff', 'stroke-width': 2 }))), { label: `pH ${ph} colour card`, kind: 'card', ph, home: [x, 238], pick: () => safe() }); });
      // ---- rack and test tubes
      add(S('rect', { x: 190, y: 452, width: 520, height: 16, rx: 4, fill: '#8A6A4A' }));
      const defs = add(S('defs'));
      const tubes = st.tubes.map((T, i) => {
        const x = 214 + i * 82, d = `M${x} 352v140a18 18 0 0 0 36 0v-140`;
        defs.append(S('clipPath', { id: 'xpt' + i }, S('path', { d: d + 'z' })));
        const base = S('rect', { x, y: 512, width: 36, height: 0, fill: 'transparent', class: 'xp-liq' }), col = S('rect', { x, y: 432, width: 36, height: 0, fill: 'transparent', class: 'xp-liq xp-spread' });
        const g = add(S('g', {}, S('path', { d, fill: '#fff', 'fill-opacity': .6 }), S('g', { 'clip-path': `url(#xpt${i})` }, base, col), S('path', { d, fill: 'none', stroke: '#2F3B57', 'stroke-width': 2.5 }),
          S('text', { x: x + 18, y: 342, 'text-anchor': 'middle', class: 'xp-sm' }, ''), S('text', { x: x + 18, y: 552, 'text-anchor': 'middle', class: 'xp-sm' }, '')));
        Object.assign(g, { base, col, top: g.querySelectorAll('text')[0], tag: g.querySelectorAll('text')[1], cx: x + 18 });
        g.tgt = K.target(g, [x - 22, 320, 80, 210], { label: `test tube ${i + 1}`, accept: it => ['liquid', 'ind', 'card'].includes(it.kind), take: it => useTube(i, it) });
        return g; });
      const tubeXY = i => [tubes[i].cx, 400];
      async function useTube(i, it) {
        const T = st.tubes[i], g = tubes[i];
        if (it.kind === 'liquid') {
          if (T.liq != null) return api.slip('That tube is already in use. Pour into an empty tube.'), false;
          if (st.tubes.some(x => x.liq === it.i)) return api.slip(`You have already tested the ${LIQ[it.i][0]}. Pick another bottle.`), false;
          if (st.bubble != null) return api.slip('First choose your prediction for the tube you just filled.'), false;
          await K.tween(it, [g.cx + 14, 250], 250); await K.tween(it, [g.cx + 14, 250], 320, -118); tone('pour');
          const stream = add(S('path', { d: `M${g.cx} 286V${500}`, stroke: LIQ[it.i][2] === '#EAF6FF' ? '#BFE0FA' : LIQ[it.i][2], 'stroke-width': 7, 'stroke-linecap': 'round', class: 'xp-stream' }));
          T.liq = it.i; g.base.setAttribute('fill', LIQ[it.i][2]); g.base.setAttribute('y', 432); g.base.setAttribute('height', 80); g.top.textContent = String.fromCharCode(65 + it.i);
          await api.wait(700); stream.remove(); await K.tween(it, [g.cx + 14, 250], 250, 0); it.back(); drawNb(); bubble(i);
          api.say(`You poured the ${LIQ[it.i][0]}. Before you test it, predict: an acid, neutral or an alkali? Tap your guess in the bubble.`); return true;
        }
        if (it.kind === 'ind') {
          if (T.liq == null) return api.slip('There is nothing in that tube yet. Pour a liquid in first.'), false;
          if (T.ind) return api.slip('That tube already has indicator in it.'), false;
          if (!T.guess) return api.slip('Make your prediction first: tap acid, neutral or alkali in the bubble.'), false;
          await K.tween(it, [g.cx, 330], 300);
          for (let k = 0; k < 3; k++) { it.g.classList.add('xp-squeeze'); const dr = add(S('circle', { cx: g.cx, cy: 366, r: 5, fill: '#3FAE49', class: 'xp-drop' })); tone('drip'); await api.wait(240); it.g.classList.remove('xp-squeeze'); dr.remove(); }
          T.ind = true; g.col.setAttribute('fill', uiCol(LIQ[T.liq][1])); requestAnimationFrame(() => requestAnimationFrame(() => g.col.setAttribute('height', 80)));
          g.classList.add('xp-swirl'); setTimeout(() => g.classList.remove('xp-swirl'), 900);
          it.back(); drawNb(); api.say('Watch the colour change. Now find the card on the pH chart with the same colour and drag it onto this tube.'); return true;
        }
        if (it.kind === 'card') {
          if (!T.ind) return api.slip(T.liq == null ? 'That tube is empty.' : 'Add indicator to that tube first, so it has a colour to match.'), false;
          if (T.read) return api.slip('This tube already has its pH card.'), false;
          const real = LIQ[T.liq][1];
          if (it.ph !== real) return api.slip(`Compare again: card ${it.ph} is ${Math.abs(it.ph - real) > 2 ? 'a very different colour from' : 'close to, but not the same colour as'} tube ${i + 1}.`), false;
          await K.tween(it, [g.cx - 17, 470], 250); tone('clink'); T.read = true; g.tag.textContent = 'pH ' + real; it.place(it.home[0], it.home[1]); drawNb();
          api.say(`Recorded: ${LIQ[T.liq][0]} has pH ${real}, so it is ${real === 7 ? 'neutral' : 'an ' + typeOf(real)}. ${T.guess === typeOf(real) ? 'Your prediction was right.' : 'Your prediction was different – that is how scientists learn.'}`, 'ok');
          if (st.tubes.every(x => x.read)) setTimeout(() => api.done('test', 'Look at your notebook: which liquids are acids and which are alkalis?'), 300);
          return true;
        }
      }
      // ---- the prediction bubble, in the picture above the tube just filled
      let bub = null;
      function bubble(i) {
        st.bubble = i; const x = Math.min(Math.max(tubes[i].cx, 300), 660);
        bub = add(S('g', { class: 'xp-bubble' }, S('path', { d: `M${x - 98} 248h196v54h-${98 - (tubes[i].cx - x) - 10}l-10 14l-10 -14h-${98 + (tubes[i].cx - x) - 10}z`, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2.5 }),
          ...['acid', 'neutral', 'alkali'].map((g, k) => { const bx = x - 94 + k * 64; const b = S('g', { class: 'xp-tap', tabindex: 0, role: 'button', 'aria-label': 'I predict ' + g }, S('rect', { x: bx, y: 254, width: 60, height: 42, rx: 10, fill: ['#FDE2E2', '#E2F3E4', '#E3E6FA'][k], stroke: '#2F3B57', 'stroke-width': 1.5 }), S('text', { x: bx + 30, y: 281, 'text-anchor': 'middle', class: 'xp-sm' }, g));
            const f = () => { if (!api.demoing) predict(i, g); }; b.addEventListener('click', f); b.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); f(); } }); return b; })));
        bub.x = x;
      }
      function predict(i, g) { st.tubes[i].guess = g; st.bubble = null; if (bub) bub.remove(); bub = null; tone('clink'); drawNb(); api.say(`Prediction noted: ${g}. Now drag the indicator dropper onto tube ${i + 1}.`); }
      // ---- the beaker of acid, two dropper bottles, and the place above the beaker where a dropper sits
      const bx = 812, by = 396;
      add(S('text', { x: bx + 64, y: 552, 'text-anchor': 'middle', class: 'xp-lbl2' }, S('tspan', { x: bx + 64 }, `${V} cm³ dilute`), S('tspan', { x: bx + 64, dy: 14 }, 'hydrochloric acid')));
      const liq = add(S('rect', { x: bx + 4, y: by + 50, width: 120, height: 72, fill: uiCol(1), class: 'xp-liq' }));
      add(S('path', { d: `M${bx} ${by}v124h128v-124`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }));
      const bottle2 = (x, c, l1, l2) => add(S('path', { d: `M${x - 22} 262v-56q0 -10 10 -10h24q10 0 10 10v56z`, fill: c, stroke: '#2F3B57', 'stroke-width': 2.5 }), S('text', { x, y: 278, 'text-anchor': 'middle', class: 'xp-sm2' }, S('tspan', { x }, l1), S('tspan', { x, dy: 13 }, l2)));
      bottle2(826, '#EEF3F5', 'sodium', 'hydroxide'); bottle2(906, '#FDEAEA', 'hydrochloric', 'acid');
      const dockAt = [bx + 64, by - 66];
      const dockT = K.target(null, [bx - 40, by - 140, 200, 280], { label: 'the beaker', accept: it => it.kind === 'alk' || it.kind === 'acidd', take: async it => {
        if (!api.is('test')) return api.slip('Finish goal 2 first: test all six liquids.'), false;
        if (st.dock && st.dock !== it) st.dock.back(); st.dock = it; await K.tween(it, dockAt, 250); it.docked = true;
        api.say(it.kind === 'alk' ? 'The sodium hydroxide dropper is over the beaker. Tap its red bulb to add one drop.' : 'The acid dropper is over the beaker. Tap its red bulb to add one drop of acid back.'); return true; } });
      const pressBulb = it => () => { if (!it.docked) { if (!api.demoing) choosePick(it); return; } drop(it.kind === 'alk' ? 'alk' : 'acid'); };
      const choosePick = it => api.say(`Drag the ${it.label} onto the beaker first, then tap its bulb.`);
      const alk = K.item(add(dropperShape('#DCE6EE')), { label: 'sodium hydroxide dropper', kind: 'alk', home: [826, 182], pick: () => safe() });
      const acd = K.item(add(dropperShape('#F6CFCF')), { label: 'acid dropper', kind: 'acidd', home: [906, 182], pick: () => safe() });
      for (const it of [alk, acd]) { const back = it.back; it.back = () => { it.docked = false; if (st.dock === it) st.dock = null; return back(); }; it.tap = () => { if (it.docked) pressBulb(it)(); else if (safe()) choosePick(it); }; }
      const phOf = () => { const n = st.alk - N - st.acid; return n === 0 ? 7 : n < 0 ? (n >= -1 ? 4 : n >= -2 ? 3 : n >= -4 ? 2 : 1) : (n <= 1 ? 10 : n <= 2 ? 11 : n <= 4 ? 12 : 13); };
      async function drop(kind) {
        if (api.is('neut')) return api.say('You have neutralised it. Start again for a new beaker.');
        const it = st.dock; if (!it) return; it.g.classList.add('xp-squeeze'); setTimeout(() => it.g.classList.remove('xp-squeeze'), 220);
        const dr = add(S('circle', { cx: bx + 64, cy: by - 30, r: 6, fill: kind === 'alk' ? '#BFD3E6' : '#F3B0B0', class: 'xp-drop' })); tone('drip');
        await api.wait(380); dr.remove();
        if (kind === 'alk') st.alk++; else st.acid++;
        const lt = +liq.getAttribute('y');
        const blob = add(S('ellipse', { cx: bx + 64, cy: lt + 6, rx: 20, ry: 8, fill: uiCol(kind === 'alk' ? 11 : 2), class: 'xp-blob' })); setTimeout(() => blob.remove(), 900);   // the drop's own colour, before it mixes in
        const p = phOf(); setTimeout(() => liq.setAttribute('fill', uiCol(p)), 350); const h = 72 + (st.alk + st.acid) * .7; liq.setAttribute('height', h); liq.setAttribute('y', by + 122 - h); drawNb();
        api.say(p < 7 ? (p <= 2 ? 'Still red: there is plenty of acid left.' : 'Orange-yellow: you are close – go one drop at a time.') : p > 7 ? 'Blue-purple: now it is alkaline. Add acid back drop by drop, or start again.' : 'Green! If you think it is neutral, press "It is neutral".', p > 7 ? 'warn' : '');
      }
      function check() {
        if (!api.is('test')) return api.slip('Finish goal 2 first: test all six liquids.');
        if (api.is('neut')) return api.say('Already done! Start again for a new beaker.');
        const p = phOf(); if (p !== 7) return api.slip(p < 7 ? 'Not yet: the colour shows it is still acidic. Keep adding alkali, one drop at a time near the end.' : 'Not neutral: the colour shows it is alkaline. Add acid back, or start again.');
        const r = api.rec; if (!r.best || st.acid < r.best.extra) r.best = { drops: st.alk, extra: st.acid }; api.save();
        api.done('neut', `It took ${st.alk} drops of alkali${st.acid ? ` and ${st.acid} drop${st.acid > 1 ? 's' : ''} of acid back` : ''} to neutralise ${V} cm³ of acid.`);
      }
      // ---- notebook and the check button (beside the bench)
      const nb = H('table', { class: 'xp-table' }, H('caption', {}, 'Notebook (fills in by itself)'), H('thead', {}, H('tr', {}, H('th', {}, 'Liquid'), H('th', {}, 'I predicted'), H('th', {}, 'Colour'), H('th', {}, 'pH'), H('th', {}, 'Type'))));
      const nbody = H('tbody'); nb.append(nbody); const nrow = H('p', { class: 'xp-note' });
      const checkBtn = H('button', { type: 'button', class: 'btn primary', onclick: check }, 'It is neutral');
      api.side.append(H('div', {}, nb, nrow), H('div', { class: 'xp-ctrl' }, H('b', {}, 'Beaker'), H('span', { class: 'muted', style: 'font-size:14px' }, 'Drag a dropper onto the beaker, then tap its red bulb for each drop.'), checkBtn));
      function drawNb() {
        nbody.innerHTML = '';
        LIQ.forEach((L, i) => { const t = st.tubes.find(x => x.liq === i), known = t && t.read;
          nbody.append(H('tr', {}, H('td', {}, L[0]), H('td', {}, t && t.guess ? H('span', { class: known && t.guess !== typeOf(L[1]) ? 'xp-miss' : '' }, t.guess) : '–'), H('td', {}, t && t.ind ? H('span', { class: 'xp-sw', style: `background:${uiCol(L[1])}` }) : '–'), H('td', {}, known ? String(L[1]) : '–'), H('td', {}, known ? typeOf(L[1]) : '–'))); });
        nrow.textContent = st.alk || st.acid ? `Beaker: ${V} cm³ of acid · drops of alkali: ${st.alk}${st.acid ? ` · drops of acid added back: ${st.acid}` : ''}` : '';
      }
      drawNb();
      // ---- the next move, for the hand
      function hint(mid) {
        if (mid === 'safe') return { from: [72, 488], to: [72, 326], say: 'Drag the goggles onto the scientist’s eyes.' };
        if (mid === 'test') {
          if (st.bubble != null) return { from: [bub.x - 64, 276], say: 'Tap one of the three guesses in the bubble. Any guess is fine.' };
          const i = st.tubes.findIndex(x => x.liq != null && !x.read), T = st.tubes[i];
          if (i >= 0 && !T.ind) return { from: [738, 84], to: tubeXY(i), say: `Drag the indicator dropper onto tube ${i + 1}.` };
          if (i >= 0 && T.ind) { const ph = LIQ[T.liq][1]; return { from: cardXY(ph), to: tubeXY(i), say: `Tube ${i + 1} has turned ${ph < 7 ? 'red, orange or yellow' : ph > 7 ? 'blue or purple' : 'green'}. Drag the card of exactly that colour onto it.` }; }
          const b = LIQ.findIndex((L, k) => !st.tubes.some(x => x.liq === k)), t = st.tubes.findIndex(x => x.liq == null);
          return { from: [bottles[b].x + 26, 110], to: tubeXY(t), say: `Drag the ${LIQ[b][0]} onto an empty test tube.` };
        }
        if (mid === 'neut') {
          const p = phOf();
          if (p === 7) return { from: null, say: 'It is green: press the "It is neutral" button beside the bench.' };
          const want = p < 7 ? alk : acd;
          if (!want.docked) return { from: [want.x, want.y - 24], to: dockAt, say: `Drag the ${want.label} onto the beaker.` };
          return { from: [want.x, want.y - 28], say: `Tap the red bulb of the ${want.label} to add one drop. Watch the colour each time.` };
        }
      }
      // ---- the guide: the hand does each kind of move once (this is also what the guide video shows)
      async function demo(a) {
        let line = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(line); line++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));   // when filming, waits for the narration of each line too
        await say('Welcome to the lab. Your task: find out which liquids are acids and which are alkalis, then make an acid neutral.'); await cue(0, 4200);
        await say('First, protect your eyes. Drag the safety goggles onto the scientist.'); await a.hand([72, 488], [72, 326]); await faceT.take(gog); await cue(1, 1200);
        await say('Drag a bottle onto an empty test tube to pour it in.'); await a.hand([bottles[0].x + 26, 110], tubeXY(0)); await useTube(0, bottles[0]); await cue(2, 600);
        await say('Before testing, predict. Is it an acid, neutral, or an alkali? Tap your guess. It is not marked.'); await a.hand([bub.x - 64, 276]); predict(0, LIQ[0][1] < 7 ? 'acid' : 'alkali'); await cue(3, 1200);
        await say('Now drag the universal indicator dropper onto the tube, and watch the colour change.'); await a.hand([738, 84], tubeXY(0)); await useTube(0, ind); await cue(4, 1400);
        const ph = LIQ[0][1];
        await say('Find the card on the pH chart with the same colour, and drag it onto the tube.'); await a.hand(cardXY(ph), tubeXY(0)); await useTube(0, cards[ph - 1]); await cue(5, 2000);
        await say('Your notebook fills in by itself. Test all six liquids in the same way.'); await cue(6, 3200);
        const was = api.is; api.is = id => id === 'test' || was(id);
        await say('Last goal. Drag the sodium hydroxide dropper onto the beaker of acid.'); await a.hand([826, 158], dockAt); await dockT.take(alk); await cue(7, 600);
        await say('Tap the red bulb to add one drop at a time. Watch the colour after each drop.'); st.alk = N - 4; for (let k = 0; k < 4; k++) { await a.hand([alk.x, alk.y - 28]); await drop('alk'); }   // starts near the end, so the colour change shows await cue(8, 600);
        await say('Keep going, drop by drop, until it turns green. Then press "It is neutral". Gone too far? Add a drop of acid back, or start again.'); await cue(9, 5200);
        api.is = was;
      }
      // what the learner did, for the celebration at the end
      const report = () => { const right = st.tubes.filter(t => t.liq != null && t.guess === typeOf(LIQ[t.liq][1])).length;
        return [`You tested all 6 liquids and sorted them into acids, neutral and alkalis.`, `Your predictions: ${right} of 6 matched the result${right >= 4 ? ' – great thinking!' : ' – and you found out the rest by testing.'}`,
          `You neutralised ${V} cm³ of acid with ${st.alk} drops of alkali${st.acid ? ` (and ${st.acid} drop${st.acid > 1 ? 's' : ''} of acid back)` : ' – no drops wasted!'}`]; };
      return { hint, demo, report };
    }
  };
  function wrapText(t, n) { return t.split(' ').reduce((a, w) => { const l = a[a.length - 1]; if (l && (l + ' ' + w).length <= n) a[a.length - 1] = l + ' ' + w; else a.push(w); return a; }, []); }

  window.CamExp = { get: id => REG[id] || null, room, add: (id, def) => { REG[id] = def; } };
})();
