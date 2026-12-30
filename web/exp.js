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
  const away = e => { for (; e && e.style; e = e.parentNode) if (e.style.display === 'none') return true; return false; };   // on a panel that is put away; Safari still gives such a part its full size (XP-SAFARI-01)
  const REG = {};
  const EXP_SRC = (document.currentScript && document.currentScript.src) || '', EXP_BASE = /exp\.js/.test(EXP_SRC) ? EXP_SRC.replace(/exp\.js.*$/, '') : '';   // site root, also when the scripts are bundled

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
    const bench = H('div', { class: 'xp-bench', 'data-notr': '' }), side = H('div', { class: 'xp-side', 'data-notr': '' }), passBox = H('div', { class: 'xp-pass' });
    let now = {}, inst = null, slips = 0, busyHint = false;
    const showMe = H('button', { type: 'button', class: 'btn small ghost', onclick: () => hint(true) }, '👆 Show me');
    const restart = H('button', { type: 'button', class: 'btn small', onclick: () => { if (Object.keys(now).length && !confirm('Start the experiment again from the beginning? The bench is cleared and the amounts change.')) return; setup(); } }, '↺ Start again');
    const briefBtn = H('button', { type: 'button', class: 'btn small ghost', onclick: () => intro() }, '📋 Task and guide video');
    const head = H('div', { class: 'xp-head' }, H('div', {}, H('p', { class: 'eyebrow', style: 'margin:0' }, 'Unit experiment'), H('h2', { style: 'margin:2px 0 4px', 'data-notr': '' }, def.title), H('p', { class: 'muted', style: 'margin:0', 'data-notr': '' }, def.aim)), H('div', { class: 'xp-tools' }, briefBtn, showMe, restart));
    const play = H('div', { class: 'xp-play' }, list, H('p', { class: 'xp-turn' }, 'Turn your phone sideways for a bigger bench.'), H('div', { class: 'xp-grid' }, bench, msg, side), passBox);   // the message right under the bench: on a phone it was up to 550 px further down, under the results
    const introBox = H('div', { class: 'xp-intro' });
    wrap.append(head, introBox, play);

    function drawList() {
      list.innerHTML = ''; const c = cur();
      def.missions.forEach((m, i) => list.append(H('li', { class: now[m.id] ? 'ok' : m === c ? 'cur' : '' }, H('span', { class: 'xp-dot', 'aria-hidden': 'true' }, now[m.id] ? '✓' : i + 1), H('div', { 'data-notr': '' }, H('b', {}, m.t), m === c ? H('div', { class: 'xp-how' }, m.how) : null))));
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
      const box = H('div', { class: 'xp-cheer', 'data-tr': '', role: 'dialog', 'aria-label': 'Experiment complete' }, conf,
        H('div', { class: 'xp-cheercard' }, H('div', { class: 'xp-badge', 'aria-hidden': 'true' }, '★'), H('h3', {}, PRAISE[Math.floor(Math.random() * PRAISE.length)]),
          H('p', {}, 'You reached every goal and passed the experiment. You are ready for the Unit Test – go and show what you know!'),
          lines.length ? H('ul', { 'data-notr': '' }, lines) : null,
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
      tell(t, kind) { msg.textContent = t; msg.className = 'xp-msg' + (kind ? ' ' + kind : ''); msg.removeAttribute('data-notr'); },   // a sentence of the room itself: it has a translation
      say(t, kind) { api.tell(t, kind); msg.setAttribute('data-notr', ''); },   // a sentence of the experiment: English, like every text of the course
      slip(t, room) { (room ? api.tell : api.say)(t, 'warn'); sfx('sai-nho'); slips++; if (slips >= 3 && !api.demoing) { slips = 0; setTimeout(() => hint(false), 700); } },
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
      bench.innerHTML = ''; side.innerHTML = ''; if (def.start) api.say(def.start); else api.tell('Read the first goal, then try things on the bench.');
      inst = def.build(bench, api) || {}; drawList();
    }
    function intro() {   // the task, what to do and not do, and the guide video – first time in, and any time from the button
      play.hidden = true; introBox.hidden = false; introBox.innerHTML = '';
      const b = def.brief || {};
      const vid = def.video ? H('video', { class: 'xp-video', controls: '', playsinline: '', preload: 'metadata' }) : null;
    if (vid) { const g = window.CamGate || (p => Promise.resolve(p)); g(def.video).then(u => { if (u) vid.src = u; }); if (def.poster) g(def.poster).then(u => { if (u) vid.poster = u; }); }   // private bucket: signed links (app.js)
      if (vid) vid.addEventListener('error', () => { vid.replaceWith(H('p', { class: 'muted' }, 'The video could not load. Press "Play the guide" to see the steps on the bench.')); guideBtn.hidden = false; });
      const guideBtn = H('button', { type: 'button', class: 'btn small', onclick: () => demo() }, '▶ Play the guide on the bench'); guideBtn.hidden = !!vid;
      introBox.append(H('div', { class: 'xp-brief' },
        H('div', {}, H('h3', { style: 'margin:0 0 6px' }, 'Your task'), H('p', { style: 'margin:0 0 10px', 'data-notr': '' }, b.task || def.aim),
          H('div', { class: 'xp-dodont' }, H('div', { class: 'xp-do' }, H('b', {}, '✓ You need to'), H('ol', { 'data-notr': '' }, (b.todo || def.missions.map(m => m.t)).map(t => H('li', {}, t)))),
            H('div', { class: 'xp-dont' }, H('b', {}, '✗ You do not need to'), H('ul', { 'data-notr': '' }, (b.nottodo || []).map(t => H('li', {}, t))))),
          H('p', { class: 'muted', style: 'margin:10px 0 0;font-size:14px' }, 'Drag a thing to its place, or tap it and then tap the place. Slipped three times on a step? A hand will show you the next move. You can also press 👆 Show me at any time.')),
        H('div', { class: 'xp-vidbox' }, H('b', {}, '▶ Guide video'), vid,
          H('div', { style: 'display:flex;gap:8px;flex-wrap:wrap;margin-top:8px' }, guideBtn,
            H('button', { type: 'button', class: 'btn primary', onclick: () => { if (vid) vid.pause(); introBox.hidden = true; play.hidden = false; setup(); } }, 'Start the experiment →')))));
    }
    async function demo(opts = {}) {   // the guide: the bench plays itself, a hand doing every move (also how the guide video is filmed)
      introBox.hidden = true; play.hidden = false; setup(true);
      if (!inst.demo) return;
      try { await inst.demo(api); } catch (e) { console.error(e); }
      if (opts.keep) { wrap.dataset.demoDone = '1'; return; }
      api.tell('That is how it works. Now it is your turn.', 'ok'); await wait(1800); setup();
    }
    // the pointing hand: moves to `from`, presses, carries to `to` (a drag, with the piece `it` when given) or taps, then lets go
    api.hand = async (from, to, it) => {
      const svg = bench.querySelector('svg'); if (!svg || !from) return;
      let h = svg.querySelector('.xp-hand');
      if (!h) h = S('g', { class: 'xp-hand', 'pointer-events': 'none' }, S('circle', { class: 'xp-ring', r: 20, fill: 'none', stroke: '#F3BF69', 'stroke-width': 6, opacity: 0 }),
        S('path', { d: 'M0 0l-2 -26a7 7 0 0 1 14 0l1 14 2 -4a7 7 0 0 1 13 3l1 4 2 -3a7 7 0 0 1 13 4l0 5a7 7 0 0 1 12 4v20c0 22 -14 34 -34 34c-16 0 -24 -8 -30 -20l-14 -26a7 7 0 0 1 12 -7z', fill: '#FFE0C2', stroke: '#2F3B57', 'stroke-width': 3, 'stroke-linejoin': 'round', transform: 'translate(-4 26)' }));
      svg.append(h); h.style.opacity = 1;
      const set = (x, y, s = 1) => h.setAttribute('transform', `translate(${x} ${y}) scale(${s})`);
      const ring = h.querySelector('.xp-ring');
      const glide = (a, b, ms, w) => { const t0 = performance.now(); return new Promise(res => { const f = t => { const k = Math.min(1, (t - t0) / ms), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; const x = a[0] + (b[0] - a[0]) * e, y = a[1] + (b[1] - a[1]) * e; set(x, y); if (w) w.place(x, y); if (k < 1) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); }); };
      await glide([from[0] + 70, from[1] + 90], from, 450);
      ring.setAttribute('opacity', 1); set(from[0], from[1], .88); await wait(280);
      if (to) { await glide(from, to, 950, it); await wait(150); }
      ring.setAttribute('opacity', 0); set((to || from)[0], (to || from)[1], 1); await wait(380); h.style.opacity = 0; await wait(120);
    };
    // a finger is wider than many things on the bench: a press beside one counts for the nearest, up to 12 px of the screen away (with a mouse: only for a gap inside the thing)
    let by = null; const PART = '.xp-tap,.xp-spot';
    const beside = e => {
      if (api.demoing || e.target.closest(PART + ',.xp-target,.xp-cheer')) return null;
      const far = g => { const r = g.getBoundingClientRect(); return r.width && !away(g) ? Math.hypot(Math.max(r.left - e.clientX, 0, e.clientX - r.right), Math.max(r.top - e.clientY, 0, e.clientY - r.bottom)) : 99; };
      return [...bench.querySelectorAll(PART)].filter(g => far(g) <= (e.pointerType === 'mouse' ? 0 : 12)).sort((a, b) => far(a) - far(b))[0];
    };
    const pass = (e, Kind) => by.dispatchEvent(new Kind(e.type, { clientX: e.clientX, clientY: e.clientY, pointerId: e.pointerId, detail: 1, cancelable: true }));
    bench.addEventListener('pointerdown', e => { by = beside(e); if (by) pass(e, PointerEvent); });
    bench.addEventListener('click', e => { if (by && !e.target.closest(PART)) pass(e, MouseEvent); by = null; });
    wrap.stop = () => { if (inst && inst.stop) try { inst.stop(); } catch (e) { } };
    wrap.demo = demo; wrap.auto = async () => { if (inst && inst.auto) await inst.auto(api); };   // auto: reaches every goal (tests only)
    if (/[?&]xpdemo=1/.test(location.search)) { wrap.classList.add('xp-filming'); setTimeout(() => demo({ keep: true }), 50); }
    else if (rec.tries) setup(); else intro();
    return wrap;
  }

  /* ---------------------------------------------------------------- shared: universal indicator colours */
  const UI_COL = ['#C8102E', '#E2231A', '#F15A22', '#F7941D', '#FBB116', '#F4E21C', '#B5D334', '#3FAE49', '#169C7A', '#1B8FA9', '#2363AE', '#2E3F95', '#4B2F8C', '#5B2A86', '#4A1F6E'];   // pH 0–14
  const uiCol = ph => UI_COL[Math.max(0, Math.min(14, Math.round(ph)))];

  /* ---------------------------------------------------------------- drag and drop on an svg; or tap a thing, then tap its place; or keys: Enter, Tab to the place, Enter (the arrow keys move what is held) */
  function dragKit(svg, api) {
    const targets = []; let held = null, spots = [], mine = false;
    // the click that ends a tap on a thing is the thing's own: a place may lie under the finger by then, and an older Chromium (143) sends the click there without a count, as a screen reader does (XP-CLICK-01)
    svg.addEventListener('pointerdown', () => { mine = false; }, true); svg.addEventListener('click', e => { if (mine) e.stopPropagation(); mine = false; }, true);
    const glow = (id, ...c) => S('filter', { id, x: '-30%', y: '-30%', width: '160%', height: '160%' }, ...c.map(([d, f]) => S('feDropShadow', { dx: 0, dy: 0, stdDeviation: d, 'flood-color': f })));
    svg.append(S('defs', {}, glow('xpGlow', [4, '#F3BF69'], [1.5, '#C48A2C']), glow('xpHalo', [.5, '#fff'], [1, '#fff']), glow('xpFocus', [1.5, '#0149AF'], [1.5, '#0149AF'], [1, '#F3BF69'], [3, '#F3BF69'])), S('style', {}, '.xp-tap:focus-visible{filter:url(#xpFocus)}'));   // Safari draws no drop-shadow() of the style sheet on parts of a picture (XP-SAFARI-02)
    const pt = e => { const p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; return p.matrixTransform(svg.getScreenCTM().inverse()); };
    const near = (u, px = 5) => Math.max(u, px / svg.getScreenCTM().a);   // u units, but never less than px of the screen: on a phone no finger is more exact
    const takes = (t, it) => (!t.accept || t.accept(it)) && !away(t.el);   // a place on a panel that is put away takes nothing
    const hit = (x, y, it) => targets.find(t => takes(t, it) && x >= t.box[0] && x <= t.box[0] + t.box[2] && y >= t.box[1] && y <= t.box[1] + t.box[3]);
    const lit = t => targets.forEach(x => x.el && x.el.classList.toggle('xp-over', x === t));
    function tween(it, to, ms, r = 0) { const a = [it.x, it.y], r0 = it.r || 0, run = it.run = { to }; const t0 = performance.now(); return new Promise(res => { const f = t => { if (it.run !== run) return res(); const k = Math.min(1, (t - t0) / ms), e = 1 - Math.pow(1 - k, 3); it.place(a[0] + (to[0] - a[0]) * e, a[1] + (to[1] - a[1]) * e, r0 + (r - r0) * e); if (k < 1) requestAnimationFrame(f); else { it.run = null; res(); } }; requestAnimationFrame(f); }); }
    function item(g, o) {   // o: { label, kind, home:[x,y], pick() → false to refuse, tap() → false when a tap should pick it up }
      const it = Object.assign({ g, x: o.home[0], y: o.home[1], r: 0 }, o);
      it.place = (x, y, r = 0) => { it.x = x; it.y = y; it.r = r; g.setAttribute('transform', `translate(${x} ${y}) rotate(${r})`); };
      it.place(it.x, it.y); it.back = () => tween(it, it.home, 260);
      g.classList.add('xp-tap'); g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button'); g.setAttribute('aria-label', o.label);
      let start = null, off = null, moved = false;
      g.addEventListener('pointerdown', e => {
        if (api.demoing || it.lock || it.busy) return; if (it.pick && it.pick() === false) return;
        e.preventDefault(); const p = pt(e), on = g.parentNode; start = e; off = [p.x - it.x, p.y - it.y]; moved = false; if (g.nextSibling) on.insertBefore(g, on === svg ? svg.querySelector('.xp-hand') : null); try { g.setPointerCapture(e.pointerId); } catch (x) { } g.classList.add('xp-lift');
      });
      g.addEventListener('pointermove', e => {
        if (!start) return; if (!moved) { if (Math.hypot(e.clientX - start.clientX, e.clientY - start.clientY) < 8) return; moved = true; it.run = null; if (held === it) free(); else letGo(); }   // 8 px of the screen: a finger trembles
        const p = pt(e); it.place(p.x - off[0], p.y - off[1]); lit(hit(p.x, p.y, it));
      });
      g.addEventListener('pointerup', e => {
        if (!start) return; const p = pt(e); start = null; g.classList.remove('xp-lift'); lit(null);
        if (!moved) { mine = true; it.at = [e.clientX, e.clientY]; if (!it.tap || it.tap() === false) choose(it); return; }
        const t = hit(p.x, p.y, it); if (t) dropOn(it, t); else it.back();
      });
      g.addEventListener('pointercancel', () => { if (!start) return; start = null; g.classList.remove('xp-lift'); lit(null); if (moved) it.back(); });   // the phone takes the finger away: a pinch, a call
      g.addEventListener('keydown', e => { if (!api.demoing && !it.lock && !it.busy) keys(e, () => { if (it.tap && it.tap() !== false) return; if (!it.pick || it.pick() !== false) choose(it, true); }); });
      return it;
    }
    const ARROW = { ArrowLeft: [-5, 0], ArrowRight: [5, 0], ArrowUp: [0, -5], ArrowDown: [0, 5] };
    function keys(e, enter) {
      const a = held && ARROW[e.key];
      if (a) held.place(held.x + a[0], held.y + a[1]);
      else if (held && e.key === 'Escape') letGo();
      else if (e.key === 'Enter' || e.key === ' ') { if (!e.repeat) enter(); }
      else return;
      e.preventDefault();
    }
    function free() { const it = held; held = null; if (it) { it.g.classList.remove('xp-hold'); it.g.style.filter = ''; } if (spots.includes(document.activeElement)) it.g.focus({ preventScroll: true }); spots.forEach(a => a.remove()); spots = []; return it; }
    function rest(it) { const t = hit(it.x, it.y, it); if (t) dropOn(it, t); else it.back(); }   // let go where it is
    function letGo() { const it = free(); if (!it) return; it.place(...it.from); if (it.pick) rest(it); }   // put down where it was picked up; pick() may have taken it out of a place, so it goes back in
    function choose(it, key) {
      if (held === it) { if (it.x !== it.from[0] || it.y !== it.from[1]) return rest(free()); letGo(); return api.tell(`You put it down: ${it.label}.`); }
      letGo(); held = it; it.from = it.run ? it.run.to : [it.x, it.y]; it.g.classList.add('xp-hold'); it.g.style.filter = 'url(#xpGlow)';
      targets.forEach(t => { if (takes(t, it)) ((t.at && t.at(it)) || [[t.label, t.box]]).forEach(([label, box]) => spots.push(spot(t, label, box))); }); it.g.after(...spots);
      api.tell(`You are holding: ${it.label}. ${key ? 'Press Tab to go to a place and Enter to put it there. The arrow keys move it.' : 'Now tap where it goes, or drag it there.'}`);
    }
    function spot(t, label, [x, y, width, height]) {   // a place while something is held: all of it, outlined and see-through, takes a tap, Enter or a screen reader
      const mid = [x + width / 2, y + height / 2], a = S('rect', { class: 'xp-spot', style: 'filter:url(#xpHalo)', x, y, width, height, rx: 12, tabindex: 0, role: 'button', 'aria-label': label });
      let down = false;
      a.addEventListener('pointerdown', () => { down = true; });
      a.addEventListener('mousedown', e => { if (!down) e.preventDefault(); });   // Safari: the mouse events of the tap that picked the thing up come to the place that now lies over it; the focus would carry the thing away
      a.addEventListener('click', async e => { const r = held.g.getBoundingClientRect(), from = held.at || [-99, -99]; if (down && (e.clientX > r.left && e.clientX < r.right && e.clientY > r.top && e.clientY < r.bottom || Math.hypot(e.clientX - from[0], e.clientY - from[1]) <= 12)) return choose(held);   // a second tap on the thing, or where it was picked up (a finger beside it counts too): put down as it was
        const p = down && pt(e), it = free(); await tween(it, p ? [p.x, p.y] : mid, 150); dropOn(it, t); });   // not down: a screen reader
      a.addEventListener('focus', () => { if (!down) held.place(...mid); }); a.addEventListener('keydown', e => keys(e, () => rest(free())));
      return a;
    }
    function target(el, box, o) {   // el: the drawn place, or null; o: { label, accept(item), take(item) → true when used, at(item) → [[label, box], …] when it holds several places }
      const t = Object.assign({ el, box }, o); targets.push(t);
      if (el) { el.classList.add('xp-target'); el.addEventListener('click', () => { if (!held || api.demoing) return; const it = held; if (takes(t, it)) { free(); dropOn(it, t); } else { letGo(); api.slip(`The ${it.label} does not go there.`, true); } }); }
      return t;
    }
    async function dropOn(it, t) { let used; it.busy = true; try { used = await t.take(it); } finally { it.busy = false; } if (!used) it.back(); }   // busy: nobody picks up a jug while it pours
    return { item, target, tween, targets, pt, near };
  }

  function wrapText(t, n) { return t.split(' ').reduce((a, w) => { const l = a[a.length - 1]; if (l && (l + ' ' + w).length <= n) a[a.length - 1] = l + ' ' + w; else a.push(w); return a; }, []); }

  /* ---------------------------------------------------------------- the lab kit: parts many experiments share */
  // goggles on a scientist: mission 'safe' in labs with chemicals or flames. → { safe(), hint, demo(a) }
  // the scientist's lab coat (local coords: x 2–138, y 128–270), with the Camday logo on the chest
  function coat() {
    const L = { fill: '#EEF2F6', stroke: '#2F3B57', 'stroke-width': 2, 'stroke-linejoin': 'round' };
    return [S('path', { d: 'M2 270v-102q0 -40 68 -40t68 40v102z', fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }),
      S('path', { d: 'M56 131l14 30l14 -30z', fill: '#BFE3F7', stroke: '#2F3B57', 'stroke-width': 2 }),
      S('path', { d: 'M52 133l18 40l-16 6z', ...L }), S('path', { d: 'M88 133l-18 40l16 6z', ...L }),
      S('path', { d: 'M70 173v97M16 180v90M124 180v90', fill: 'none', stroke: '#C9D3E0', 'stroke-width': 2 }),
      ...[208, 234, 258].map(y => S('circle', { cx: 76, cy: y, r: 3, fill: '#9AA6B8' })),
      S('path', { d: 'M26 228h28v20h-28z', fill: 'none', stroke: '#9AA6B8', 'stroke-width': 2 }),
      S('image', { href: EXP_BASE + 'camday_logo.svg', x: 80, y: 184, width: 52, height: 12.2, 'aria-label': 'Camday' })];
  }
  function safety(svg, K, api, x = 20, y = 250) {
    const add = (...n) => (svg.append(...n), n[0]);
    const sci = add(S('g', { transform: `translate(${x} ${y})` }, ...coat(),
      S('circle', { cx: 70, cy: 70, r: 46, fill: '#F2C9A0', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: 'M26 58q10 -44 54 -40q30 4 36 30q-30 -10 -60 6z', fill: '#3B2A20' }),
      S('circle', { cx: 54, cy: 74, r: 4, fill: '#2F3B57' }), S('circle', { cx: 86, cy: 74, r: 4, fill: '#2F3B57' }), S('path', { class: 'xp-mouth', d: 'M58 96q12 6 24 0', fill: 'none', stroke: '#2F3B57', 'stroke-width': 3, 'stroke-linecap': 'round' })));
    const gogG = add(S('g', {}, S('path', { d: 'M0 14q0 -14 20 -14h46q20 0 20 14v8q0 14 -18 14h-10q-8 0 -12 -8q-4 8 -12 8h-16q-18 0 -18 -14z', fill: '#BFE3F7', 'fill-opacity': .85, stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: 'M0 16h-10M86 16h10', stroke: '#2F3B57', 'stroke-width': 4 })));
    const home = [x + 10, y + 220], face = [x + 27, y + 56];
    const gog = K.item(gogG, { label: 'safety goggles', kind: 'goggles', home });
    const lbl = add(S('text', { x: x + 52, y: y + 293, 'text-anchor': 'middle', class: 'xp-sm2' }, 'safety goggles'));
    let on = false;
    const t = K.target(sci, [x - 10, y, 150, 160], { label: 'the scientist', accept: it => it.kind === 'goggles', take: async it => { await K.tween(it, face, 250); it.lock = true; on = true; lbl.remove(); tone('clink'); sci.querySelector('.xp-mouth').setAttribute('d', 'M56 92q14 14 28 0'); api.done('safe', 'Now you can start.'); return true; } });
    return {
      safe() { if (on) return true; api.slip('Stop! Put on the safety goggles first – this experiment uses chemicals or heat.', true); return false; },
      hint: { from: [home[0] + 42, home[1] + 18], to: [x + 52, y + 76], say: 'Drag the goggles onto the scientist’s eyes.' },
      async demo(a) { await a.hand([home[0] + 42, home[1] + 18], [x + 52, y + 76]); await t.take(gog); }
    };
  }
  // a glass container whose liquid can rise, fall and change colour. → { g, set(level 0–1, colour), level }
  function beaker(svg, x, y, w = 120, h = 130, o = {}) {
    const add = n => (svg.append(n), n);
    const liq = add(S('rect', { x: x + 4, y: y + h, width: w - 8, height: 0, fill: o.fill || '#CFE3FF', class: 'xp-liq' }));
    const g = add(S('path', { d: o.tube ? `M${x} ${y}v${h - w / 2}a${w / 2} ${w / 2} 0 0 0 ${w} 0v-${h - w / 2}` : `M${x} ${y}v${h}h${w}v-${h}`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }));
    if (o.marks) for (let k = 1; k < o.marks; k++) add(S('path', { d: `M${x} ${y + h - h * k / o.marks}h12`, stroke: '#2F3B57', 'stroke-width': 1.5 }));
    const b = { g, liq, level: 0, x, y, w, h, set(l, c) { b.level = l; const hh = Math.max(0, Math.min(1, l)) * (h - 4); liq.setAttribute('y', y + h - 2 - hh); liq.setAttribute('height', hh); if (c) liq.setAttribute('fill', c); } };
    if (o.level) b.set(o.level, o.fill);
    return b;
  }
  // a drawn part that is pressed: a tap, a click, Enter or space
  function press(g, label, f) { g.classList.add('xp-tap'); g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button'); g.setAttribute('aria-label', label); g.addEventListener('click', f); g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); f(e); } }); return g; }
  // a gas burner, lit and put out with a tap. → { on, set(on), g }
  function burner(svg, x, y, api, o = {}) {
    const add = n => (svg.append(n), n);
    const g = add(S('g', { transform: `translate(${x} ${y})`, class: 'xp-tap', tabindex: 0, role: 'button', 'aria-label': o.label || 'Bunsen burner: tap to light or turn off' },
      S('rect', { x: -40, y: 70, width: 80, height: 14, rx: 4, fill: '#5B6577' }), S('rect', { x: -9, y: 0, width: 18, height: 72, fill: '#8A94A6', stroke: '#2F3B57', 'stroke-width': 2 }),
      S('path', { class: 'xp-flame', d: 'M0 -4c-16 -20 -10 -40 0 -58c10 18 16 38 0 58z', fill: '#4D8BF5', opacity: 0 }), S('path', { class: 'xp-flame', d: 'M0 -8c-8 -12 -5 -24 0 -34c5 10 8 22 0 34z', fill: '#BFE3F7', opacity: 0 })));
    const r = { on: false, g, set(v) { r.on = v; g.querySelectorAll('.xp-flame').forEach(f => f.setAttribute('opacity', v ? 1 : 0)); g.classList.toggle('xp-burning', v); } };
    const f = () => { if (api.demoing) return; if (o.can && !o.can()) return; r.set(!r.on); tone('clink'); if (o.onChange) o.onChange(r.on); };
    g.addEventListener('click', f); g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); f(); } });
    return r;
  }
  // a thermometer that shows a temperature. → { set(°C) }
  function thermometer(svg, x, y, h = 200, min = -10, max = 110) {
    const add = n => (svg.append(n), n);
    add(S('rect', { x: x - 9, y, width: 18, height: h, rx: 9, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 })); add(S('circle', { cx: x, cy: y + h + 8, r: 14, fill: '#E2231A', stroke: '#2F3B57', 'stroke-width': 2 }));
    const col = add(S('rect', { x: x - 4, y: y + h, width: 8, height: 0, fill: '#E2231A', class: 'xp-liq' }));
    const lbl = add(S('text', { x: x + 18, y: y + 14, class: 'xp-lbl' }, ''));
    return { set(t) { const k = (t - min) / (max - min), hh = Math.max(0, Math.min(1, k)) * (h - 6); col.setAttribute('y', y + h - hh); col.setAttribute('height', hh + 6); lbl.textContent = Math.round(t) + ' °C'; } };
  }
  // a button drawn in the picture
  function sbutton(svg, x, y, w, label, on, api, o = {}) {
    const g = S('g', { class: 'xp-tap xp-sbtn', tabindex: 0, role: 'button', 'aria-label': label }, S('rect', { x, y, width: w, height: o.h || 44, rx: 12, fill: o.fill || '#FFD84D', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: x + w / 2, y: y + (o.h || 44) / 2 + 6, 'text-anchor': 'middle', class: 'xp-sm' }, label));
    const f = () => { if (!api.demoing) on(); }; g.addEventListener('click', f); g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); f(); } });
    svg.append(g); g.tap = on; return g;
  }
  // a slider drawn in the picture (drag the knob, or use the arrow keys). → { value, set(v) }
  function slider(svg, x, y, len, min, max, step, value, onChange, api, o = {}) {
    const add = n => (svg.append(n), n);
    add(S('rect', { x, y: y - 4, width: len, height: 8, rx: 4, fill: '#C9D3E0' }));
    const knob = add(S('g', { class: 'xp-tap', tabindex: 0, role: 'slider', 'aria-label': o.label || 'slider', 'aria-valuemin': min, 'aria-valuemax': max }, S('circle', { r: 16, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 })));
    const lbl = add(S('text', { x: x + len + 22, y: y + 6, class: 'xp-sm' }, ''));
    if (o.title) add(S('text', { x, y: y - 26, class: 'xp-lbl2' }, o.title));
    const r = { value, set(v, quiet) { v = Math.max(min, Math.min(max, Math.round(v / step) * step)); r.value = v; knob.setAttribute('transform', `translate(${x + (v - min) / (max - min) * len} ${y})`); knob.setAttribute('aria-valuenow', v); lbl.textContent = (o.fmt ? o.fmt(v) : v) + (o.unit || ''); if (!quiet && onChange) onChange(v); } };
    const pt = e => { const p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; return p.matrixTransform(svg.getScreenCTM().inverse()); };
    let drag = false;
    knob.addEventListener('pointerdown', e => { if (api.demoing) return; drag = true; try { knob.setPointerCapture(e.pointerId); } catch (x) { } e.preventDefault(); });
    knob.addEventListener('pointermove', e => { if (drag) r.set(min + (pt(e).x - x) / len * (max - min)); });
    knob.addEventListener('pointerup', () => { drag = false; });
    knob.addEventListener('keydown', e => { if (e.key === 'ArrowRight' || e.key === 'ArrowUp') { e.preventDefault(); r.set(r.value + step); } if (e.key === 'ArrowLeft' || e.key === 'ArrowDown') { e.preventDefault(); r.set(r.value - step); } });
    r.set(value, true); r.knobXY = () => [x + (r.value - min) / (max - min) * len, y]; r.xyOf = v => [x + (v - min) / (max - min) * len, y];
    return r;
  }
  // a results table beside the bench. cols: names. → { row(key, cells), el }
  function notebook(api, title, cols) {
    const body = H('tbody'), t = H('table', { class: 'xp-table' }, H('caption', {}, title || 'Notebook (fills in by itself)'), H('thead', {}, H('tr', {}, cols.map(c => H('th', {}, c)))), body);
    const rows = new Map(), note = H('p', { class: 'xp-note' }); api.side.append(H('div', {}, t, note));
    return { el: t, note, rows, row(key, cells) { let tr = rows.get(key); if (!tr) { tr = H('tr'); rows.set(key, tr); body.append(tr); } tr.innerHTML = ''; cells.forEach(c => tr.append(H('td', {}, c == null ? '–' : c))); return tr; }, clear() { rows.clear(); body.innerHTML = ''; } };
  }
  // a line graph in the picture. → { add(x, y), clear(), points }
  function graph(svg, x, y, w, h, xr, yr, o = {}) {
    const add = n => (svg.append(n), n);
    add(S('rect', { x, y, width: w, height: h, fill: '#fff', stroke: '#C9D3E0' }));
    for (let k = 0; k <= 4; k++) { const gy = y + h - h * k / 4, v = yr[0] + (yr[1] - yr[0]) * k / 4; add(S('path', { d: `M${x} ${gy}h${w}`, stroke: '#EEF1F5' })); add(S('text', { x: x - 6, y: gy + 5, 'text-anchor': 'end', class: 'xp-sm2' }, String(Math.round(v * 10) / 10))); }
    for (let k = 0; k <= 4; k++) { const gx = x + w * k / 4, v = xr[0] + (xr[1] - xr[0]) * k / 4; add(S('text', { x: gx, y: y + h + 18, 'text-anchor': 'middle', class: 'xp-sm2' }, String(Math.round(v * 10) / 10))); }
    add(S('path', { d: `M${x} ${y}v${h}h${w}`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 2 }));
    if (o.xl) add(S('text', { x: x + w / 2, y: y + h + 38, 'text-anchor': 'middle', class: 'xp-lbl2' }, o.xl)); if (o.yl) add(S('text', { x: x - 10, y: y - 10, class: 'xp-lbl2' }, o.yl));
    const line = add(S('polyline', { fill: 'none', stroke: o.color || '#2363AE', 'stroke-width': 3 })), dots = add(S('g'));
    const P = (a, b) => [x + (a - xr[0]) / (xr[1] - xr[0]) * w, y + h - (b - yr[0]) / (yr[1] - yr[0]) * h];
    const r = { points: [], P, add(a, b) { r.points.push([a, b]); const [px, py] = P(a, b); dots.append(S('circle', { cx: px, cy: py, r: 5, fill: o.color || '#2363AE' })); if (o.line !== false) line.setAttribute('points', (o.sort ? [...r.points].sort((p, q) => p[0] - q[0]) : r.points).map(p => P(...p).join(',')).join(' ')); }, clear() { r.points = []; dots.innerHTML = ''; line.setAttribute('points', ''); } };
    return r;
  }
  // the timer drawn in the picture
  const artFor = (n, size) => { const w = String(n).toLowerCase().split(' '); for (const k of [w.join(''), w[w.length - 1], w[0]]) { const g = pic(k, size); if (g) return g; } return null; };   // best library drawing for a card name
  // Sort cards into boxes (one box per item = put in order). o: { bins:[{id,label,x,y,w,h,one}], items:[{n,bin,col,draw}], homes:[[x,y]], r, mid, msg, on(it,bin), after(), g, why(it,bin) }
  function sorter(svg, api, K, o) {
    const root = o.g || svg, add = n => (root.append(n), n), r = o.r || 26;
    o.bins.forEach(b => { b.n = 0; b.el = add(S('rect', { x: b.x, y: b.y, width: b.w, height: b.h, rx: 14, fill: b.fill || '#fff', stroke: '#8A94A6', 'stroke-width': 2, 'stroke-dasharray': '7 5' })); if (b.label) add(S('text', { x: b.x + b.w / 2, y: b.y + 22, 'text-anchor': 'middle', class: 'xp-lbl2' }, b.label)); });
    o.items.forEach((t, i) => { t.it = K.item(add(S('g', {}, S('circle', { r, fill: t.col || '#E8E3D8', stroke: '#2F3B57', 'stroke-width': 2 }), t.draw ? t.draw(S) : (artFor(t.art || t.n, r * 1.8) || S('g', {})), S('text', { y: r + 15, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, t.n))), { label: t.n, kind: t.n, home: o.homes[i] }); });
    const spot = b => { const cw = Math.max(2 * r + 12, 124), cols = Math.max(1, Math.floor((b.w - 8) / cw)), k = b.n; return b.one ? [b.x + b.w / 2, b.y + b.h / 2 + (b.label ? 8 : 0)] : [b.x + 4 + cw / 2 + (k % cols) * cw, b.y + 34 + r + Math.floor(k / cols) * (2 * r + 30)]; };   // cells wide enough for two-word labels
    o.bins.forEach(b => b.t = K.target(b.el, [b.x, b.y, b.w, b.h], { label: b.label || b.id, accept: () => true, take: async it => {
      const t = o.items.find(x => x.it === it); if (t.done) return false;
      if (t.bin !== b.id || (b.one && b.n)) { api.slip(o.why ? o.why(t, b) : `Not there. Where does the ${t.n} belong?`); return false; }
      await K.tween(it, spot(b), 150); b.n++; it.lock = true; t.done = true; tone('clink'); if (o.on) await o.on(t, b);
      if (o.items.every(x => x.done)) { api.done(o.mid, o.msg); if (o.after) o.after(); } return true; } }));
    const binOf = t => o.bins.find(b => b.id === t.bin);
    const next = () => o.items.find(x => !x.done);
    async function put(t, hand) { const b = binOf(t), to = spot(b); if (hand) await hand([t.it.x, t.it.y], to); t.it.place(...to); if (!(await b.t.take(t.it))) t.it.back(); await api.wait(180); }
    return { next, put, hint(say) { const t = next(); return t && { from: [t.it.x, t.it.y], to: spot(binOf(t)), say: say ? say(t, binOf(t)) : `Drag the ${t.n} to ${binOf(t).label || 'its place'}.` }; }, async all(hand) { let i = 0; for (const t of o.items) if (!t.done) await put(t, i++ ? null : hand); } };
  }
  // A lab of sorting panels shown one after another. panels: [{ title, draw(g), ...sorter options }]; lines: [intro, one line per panel].
  function sortLab(el, api, aria, panels, lines) {
    const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': aria }); el.append(svg);
    svg.append(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
    const K = dragKit(svg, api), P = panels.map((_, i) => { const g = S('g', i ? { style: 'display:none' } : {}); svg.append(g); return g; });
    const row = n => Array.from({ length: n }, (_, i) => [480 - (n - 1) * 72 + i * 144, 510]);
    const so = panels.map((p, i) => { if (p.title) P[i].append(S('text', { x: 480, y: 46, 'text-anchor': 'middle', class: 'xp-lbl' }, p.title)); if (p.draw) p.draw(P[i]);
      return sorter(svg, api, K, Object.assign({ homes: row(p.items.length) }, p, { g: P[i], after: () => { if (p.after) p.after(); if (P[i + 1]) setTimeout(() => P.forEach((g, k) => g.style.display = k === i + 1 ? '' : 'none'), 1300); } })); });
    const by = mid => so[panels.findIndex(p => p.mid === mid)];
    return { svg, K, P, so, hint: mid => by(mid).hint(),
      async demo(a) { let k = 0; const cue = window.__xpCue || ((i, ms) => api.wait(ms)); const say = t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        say(lines[0]); await cue(0, 2400); for (const [i, s] of so.entries()) { say(lines[i + 1]); await s.all(a.hand); await cue(i + 1, 1600); } },
      async auto() { for (const s of so) { await s.all(); await api.wait(1500); } } };
  }
  // A library drawing (web/art*.js) as an SVG group centred on 0,0; null when the name is not in the library.
  function pic(name, size) {
    if (!name || !(window.Art && Art.has(name))) return null;
    const g = S('g', {}); g.innerHTML = Art.svg(name, size); const s = g.firstElementChild;
    if (s) { s.setAttribute('x', -size / 2); s.setAttribute('y', -size / 2); s.setAttribute('width', size); s.setAttribute('height', size); }
    return g;
  }
  const wrap = (t, n) => String(t).split(' ').reduce((L, w) => { const l = L[L.length - 1]; if (l && (l + ' ' + w).length <= n) L[L.length - 1] = l + ' ' + w; else L.push(w); return L; }, []);
  function textBox(g, x, y, t, n, o = {}) {   // wrapped text; o: { size, weight, anchor, fill }
    const size = o.size || 15, el = S('text', { x, y, 'text-anchor': o.anchor || 'middle', style: `font-size:${size}px;font-weight:${o.weight || 600}${o.fill ? ';fill:' + o.fill : ''}` });
    wrap(t, n).forEach((l, i) => el.append(S('tspan', { x, dy: i ? size * 1.25 : 0 }, l))); g.append(el); return el;
  }
  function card(g, x, y, w, h, o) {   // a tappable answer card; o: { text, art, onTap }
    const c = S('g', { class: 'xp-tap', tabindex: 0, role: 'button', 'aria-label': o.text }), r = S('rect', { x, y, width: w, height: h, rx: 14, fill: '#fff', stroke: '#8A94A6', 'stroke-width': 2 });
    c.append(r); const a = o.art && pic(o.art, Math.min(90, h - 46));
    if (a) { a.setAttribute('transform', `translate(${x + w / 2} ${y + 10 + Math.min(90, h - 46) / 2})`); c.append(a); }
    const n = (w - 20) / 7.6 | 0, nl = wrap(o.text, n).length; textBox(c, x + w / 2, a ? y + h - 12 - (nl - 1) * 19 : y + h / 2 + 5 - (nl - 1) * 9.5, o.text, n, { size: 15 });
    const tap = () => o.onTap && o.onTap(); c.addEventListener('click', tap); c.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); tap(); } });
    g.append(c); c.mark = s => r.setAttribute('fill', { ok: '#E3F2DD', bad: '#FBE3D6', pick: '#FFF6CC' }[s] || '#fff'); c.mid = [x + w / 2, y + h / 2]; return c;
  }
  /* A real investigation in three missions: plan (predict + fair test), test (run each condition, read the meter, record it), conclude (questions on the data).
     spec: { plan: { q, opts:[{t, art}], fair: { q, opts:[t], ok, why:[t] } }, test: { title, rig:[art], rigLabel, conds:[{n, art, v}], meter: { label, unit, max, step } },
             conclude: [{ q, opts:[t], ok, why:[t] }], msgs: { plan, test, conclude } }; lines: [intro, plan, test, conclude] narration. */
  function investigate(el, api, aria, spec, lines) {
    const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': aria }); el.append(svg);
    svg.append(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
    const K = dragKit(svg, api), P = [0, 1, 2].map(i => { const g = S('g', i ? { style: 'display:none' } : {}); svg.append(g); return g; });
    const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none'), st = { pred: null, rec: {}, q: 0 }, T = spec.test, M = T.meter;
    // 1 plan
    const pl = spec.plan, pw = Math.min(230, (880 - (pl.opts.length - 1) * 20) / pl.opts.length), px = (960 - (pl.opts.length * pw + (pl.opts.length - 1) * 20)) / 2;
    textBox(P[0], 480, 40, 'Predict: ' + pl.q, 90, { size: 18, weight: 700 });
    const predC = pl.opts.map((o, i) => card(P[0], px + i * (pw + 20), 82, pw, 170, { text: o.t, art: o.art, onTap: () => predict(i) }));
    const fairG = S('g', { style: 'display:none' }); P[0].append(fairG); textBox(fairG, 480, 300, 'Fair test: ' + pl.fair.q, 90, { size: 18, weight: 700 });
    const fw = (880 - (pl.fair.opts.length - 1) * 20) / pl.fair.opts.length;
    const fairC = pl.fair.opts.map((t, i) => card(fairG, 40 + i * (fw + 20), 350, fw, 96, { text: t, onTap: () => fair(i) }));
    function predict(i) { if (api.is('plan')) return; st.pred = i; predC.forEach((c, k) => c.mark(k === i ? 'pick' : '')); fairG.style.display = ''; tone('clink'); api.say('Good – that is your prediction. Now plan a fair test.'); }
    function fair(i) {
      if (api.is('plan')) return; if (st.pred == null) return api.slip('First choose your prediction.');
      if (i !== pl.fair.ok) { fairC[i].mark('bad'); return api.slip(pl.fair.why[i] || 'That would not be a fair test.'); }
      fairC[i].mark('ok'); api.done('plan', spec.msgs.plan); setTimeout(() => show(1), 1300);
    }
    // 2 test: rig + drop zone (left), meter (middle), table and bars (right)
    const g2 = P[1]; textBox(g2, 480, 40, T.title, 95, { size: 18, weight: 700 });
    T.rig.forEach((n, i) => { const a = pic(n, 110); if (a) { a.setAttribute('transform', `translate(${110 + i * 120} 150)`); g2.append(a); } });
    if (T.rigLabel) textBox(g2, 240, 225, T.rigLabel, 46, { size: 13, weight: 600, fill: '#5B6577' });
    const zone = S('rect', { x: 150, y: 250, width: 180, height: 130, rx: 16, fill: '#fff', stroke: '#0149AF', 'stroke-width': 2, 'stroke-dasharray': '8 6' }); g2.append(zone);
    const zl = textBox(g2, 240, 322, 'Drag a test here', 20, { size: 14, fill: '#5B6577' });
    const top = 100, bot = 380, my = v => bot - (bot - top) * v / M.max; g2.append(S('rect', { x: 452, y: top - 10, width: 56, height: bot - top + 20, rx: 10, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 }));
    for (let v = 0; v <= M.max + 1e-9; v += M.step) { g2.append(S('path', { d: `M452 ${my(v)}h12`, stroke: '#2F3B57', 'stroke-width': 2 })); g2.append(S('text', { x: 470, y: my(v) + 4, style: 'font-size:12px;font-weight:700' }, String(+v.toFixed(2)))); }
    const fill = S('rect', { x: 494, y: bot, width: 10, height: 0, fill: '#E0533B' }); g2.append(fill);
    textBox(g2, 480, bot + 32, M.label + (M.unit ? ` (${M.unit})` : ''), 22, { size: 12, fill: '#5B6577' });
    const tx = 560; g2.append(S('rect', { x: tx, y: 70, width: 370, height: 380, rx: 14, fill: '#fff', stroke: '#C9D3E0' }));
    g2.append(S('text', { x: tx + 16, y: 96, style: 'font-size:14px;font-weight:800' }, 'Results'));
    const rowY = i => 120 + i * 24, bw = Math.min(70, 300 / T.conds.length - 12), bx = i => tx + 30 + i * (300 / T.conds.length), by = v => 430 - 150 * v / M.max;
    g2.append(S('path', { d: `M${tx + 20} 430h330M${tx + 20} 430v-160`, stroke: '#2F3B57', 'stroke-width': 2 }));
    const readQ = S('g', {}); g2.append(readQ);
    const items = T.conds.map((c, i) => { const g = S('g', {}), a = pic(c.art, 64); g.append(S('circle', { r: 38, fill: '#fff', stroke: '#8A94A6', 'stroke-width': 2 })); if (a) g.append(a); g.append(S('text', { y: 54, 'text-anchor': 'middle', style: 'font-size:13px;font-weight:700' }, c.n)); g2.append(g);
      const it = K.item(g, { label: c.n, kind: 'cond', home: [480 - (T.conds.length - 1) * 75 + i * 150, 525] }); it.c = c; return it; });
    let busy = null;
    const zoneT = K.target(zone, [150, 250, 180, 130], { label: 'the test area', accept: () => true, take: async it => {
      if (busy) { api.slip('Record the reading first.'); return false; } if (it.done) return false;
      busy = it; await K.tween(it, [240, 315], 180); zl.style.display = 'none'; tone('pour');
      const v = it.c.v; for (let k = 1; k <= 20; k++) { const y = my(v * k / 20); fill.setAttribute('y', y); fill.setAttribute('height', bot - y); await api.wait(35); }
      readQ.replaceChildren(); textBox(readQ, 240, 412, 'What does the meter show?', 40, { size: 14, weight: 700 });
      const opts = [...new Set([v, +(v + M.step).toFixed(2), +(v - M.step).toFixed(2), +(v + 2 * M.step).toFixed(2)].filter(x => x >= 0 && x <= M.max))].slice(0, 3);
      api.shuffle(opts).forEach((o, k) => { const cc = card(readQ, 60 + k * 125, 424, 110, 40, { text: `${o}${M.unit ? ' ' + M.unit : ''}`, onTap: () => read(o, cc) }); cc.val = o; });
      api.say(`Read the meter: ${it.c.n}.`); return true; } });
    function read(o, cc) {
      const it = busy; if (!it) return;
      if (o !== it.c.v) { cc.mark('bad'); return api.slip('Look carefully at where the red bar stops on the scale.'); }
      tone('clink'); st.rec[it.c.n] = o; const i = T.conds.indexOf(it.c);
      g2.append(S('text', { x: tx + 16, y: rowY(Object.keys(st.rec).length - 1), style: 'font-size:13px;font-weight:600' }, `${it.c.n}: ${o}${M.unit ? ' ' + M.unit : ''}`));
      g2.append(S('rect', { x: bx(i), y: by(o), width: bw, height: 430 - by(o), rx: 4, fill: '#7FB7E6', stroke: '#2F3B57' }), S('text', { x: bx(i) + bw / 2, y: 446, 'text-anchor': 'middle', style: 'font-size:11px;font-weight:700' }, it.c.n.length > 12 ? it.c.n.slice(0, 11) + '…' : it.c.n));
      readQ.replaceChildren(); fill.setAttribute('height', 0); fill.setAttribute('y', bot); zl.style.display = ''; it.done = true; it.lock = true; it.g.style.opacity = .45; it.back(); busy = null;
      if (T.conds.every(c => st.rec[c.n] != null)) { api.done('test', spec.msgs.test); setTimeout(() => { drawChart(); show(2); }, 1300); } else api.say('Recorded. Test the next one.');
    }
    // 3 conclude
    const g3 = P[2], qG = S('g', {}); g3.append(qG);
    function drawChart() {
      const ch = S('g', {}); g3.prepend(ch); ch.append(S('rect', { x: 40, y: 70, width: 430, height: 400, rx: 14, fill: '#fff', stroke: '#C9D3E0' }), S('text', { x: 60, y: 98, style: 'font-size:14px;font-weight:800' }, `Your results: ${M.label}`));
      const n = T.conds.length, w = Math.min(70, 360 / n - 14), X = i => 70 + i * (360 / n), Y = v => 420 - 260 * v / M.max;
      ch.append(S('path', { d: 'M60 420h390M60 420v-280', stroke: '#2F3B57', 'stroke-width': 2 }));
      T.conds.forEach((c, i) => { const v = st.rec[c.n]; ch.append(S('rect', { x: X(i), y: Y(v), width: w, height: 420 - Y(v), rx: 4, fill: '#7FB7E6', stroke: '#2F3B57' }), S('text', { x: X(i) + w / 2, y: Y(v) - 6, 'text-anchor': 'middle', style: 'font-size:12px;font-weight:800' }, `${v}`)); const a = pic(c.art, 34); if (a) { a.setAttribute('transform', `translate(${X(i) + w / 2} 442)`); ch.append(a); } });
      textBox(ch, 255, 490, `You predicted: ${pl.opts[st.pred == null ? 0 : st.pred].t}`, 60, { size: 13, fill: '#5B6577' });
      askQ();
    }
    function askQ() {
      st.next = false; qG.replaceChildren(); const q = spec.conclude[st.q]; textBox(qG, 700, 92, `Question ${st.q + 1} of ${spec.conclude.length}: ${q.q}`, 50, { size: 16, weight: 700 });
      qG.cards = q.opts.map((t, i) => card(qG, 495, 170 + i * 80, 430, 68, { text: t, onTap: () => answer(i) }));
    }
    function answer(i) {
      const q = spec.conclude[st.q]; if (!q || st.next || api.is('conclude')) return;
      if (i !== q.ok) { qG.cards[i].mark('bad'); return api.slip(q.why[i] || 'Look at your results again.'); }
      qG.cards[i].mark('ok'); tone('clink');
      if (++st.q < spec.conclude.length) { st.next = true; api.say('Right! Next question.'); setTimeout(askQ, 900); } else api.done('conclude', spec.msgs.conclude);   // st.next: a double tap must not answer the question that comes
    }
    const nextIt = () => items.find(it => !it.done);
    function hint(mid) {
      if (mid === 'plan') return st.pred == null ? { from: predC[0].mid, to: predC[0].mid, say: 'Tap the answer you think is right.' } : { from: fairC[pl.fair.ok].mid, to: fairC[pl.fair.ok].mid, say: 'Which thing must stay the same every time?' };
      if (mid === 'test') { if (busy) { const c = [...readQ.querySelectorAll('.xp-tap')].find(x => x.val === busy.c.v); return c && { from: c.mid, to: c.mid, say: 'Tap the number where the red bar stops.' }; } const it = nextIt(); return { from: [it.x, it.y], to: [240, 315], say: `Drag “${it.c.n}” into the test area.` }; }
      const c = !st.next && qG.cards && qG.cards[spec.conclude[st.q].ok]; return c && { from: c.mid, to: c.mid, say: 'Use your results to choose.' };
    }
    async function run(hand) {
      const guide = !!hand;
      for (const it of items) { if (it.done) continue; if (hand) await hand([it.x, it.y], [240, 315]); it.place(240, 315); await zoneT.take(it); await api.wait(250);
        const c = [...readQ.querySelectorAll('.xp-tap')].find(x => x.val === it.c.v); if (hand) await hand(c.mid, c.mid);
        if (guide) { const m = S('rect', { x: 446, y: my(it.c.v) - 13, width: 68, height: 26, rx: 8, fill: 'none', stroke: '#FFB800', 'stroke-width': 5 }); g2.append(m); c.mark('ok'); await api.wait(2000); m.remove(); }   // the line on the scale is marked: time to read it before the choices go
        read(it.c.v, c); if (guide && T.said) api.say(T.said.replace('{n}', it.c.n[0].toUpperCase() + it.c.n.slice(1)).replace('{v}', it.c.v)); hand = null; await api.wait(guide ? 900 : 400); }
    }
    async function conclude(hand) { await api.wait(1500); while (!api.is('conclude')) { const c = qG.cards[spec.conclude[st.q].ok]; if (hand) await hand(c.mid, c.mid); answer(spec.conclude[st.q].ok); await api.wait(1100); } }
    async function plan(hand) { if (hand) await hand(predC[0].mid, predC[0].mid); predict(0); await api.wait(500); const f = fairC[pl.fair.ok]; if (hand) await hand(f.mid, f.mid); fair(pl.fair.ok); await api.wait(1400); }
    return { svg, K, P, hint,
      async demo(a) { let k = 0; const cue = window.__xpCue || ((i, ms) => api.wait(ms)); const say = t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        say(lines[0]); await cue(0, 2400); say(lines[1]); await plan(a.hand); await cue(1, 600); say(lines[2]); await run(a.hand); await cue(2, 600); say(lines[3]); await conclude(a.hand); await cue(3, 1200); },
      async auto() { await plan(); await run(); await conclude(); } };
  }
  function clockFace(svg, x, y) {
    const add = n => (svg.append(n), n);
    add(S('rect', { x, y, width: 120, height: 52, rx: 10, fill: '#1B2433' })); const t = add(S('text', { x: x + 60, y: y + 36, 'text-anchor': 'middle', class: 'xp-clock' }, '0.0 s'));
    return { set(s, unit = 's') { t.textContent = (unit === 'min' ? s.toFixed(1) + ' min' : unit === 'day' ? 'day ' + Math.round(s) : s.toFixed(1) + ' s'); } };
  }

  // every unit that has an experiment: its title (shown before the code loads) – the code is web/exp/<file>.js, fetched when opened
  const META = {
    'stage7-unit01': { title: 'A fair test: salt and ice', file: 's7u01' },
    'stage7-unit02': { title: 'Measuring a leaf and a stone', file: 's7u02' },
    'stage7-unit03': { title: 'Onion cells under the microscope', file: 's7u03' },
    'stage7-unit04': { title: 'Using a branching key', file: 's7u04' },
    'stage7-unit05': { title: 'Mould on bread', file: 's7u05' },
    'stage7-unit06': { title: 'Heating ice to boiling', file: 's7u06' },
    'stage7-unit07': { title: 'Metal or non-metal?', file: 's7u07' },
    'stage7-unit08': { title: 'Testing and neutralising', file: 's7u08' },
    'stage7-unit09': { title: 'Fizz! Which gas is it?', file: 's7u09' },
    'stage7-unit10': { title: 'Weight and air resistance', file: 's7u10' },
    'stage7-unit11': { title: 'Bounces and twangs', file: 's7u11' },
    'stage7-unit12': { title: 'Build a circuit', file: 's7u12' },
    'stage7-unit13': { title: 'Fresh water from the sun', file: 's7u13' },
    'stage7-unit14': { title: 'Making eclipses', file: 's7u14' },
    'stage8-unit01': { title: 'Testing foods for starch and sugar', file: 's8u01' },
    'stage8-unit02': { title: 'Breathing and pulse rate', file: 's8u02' },
    'stage8-unit03': { title: 'A quadrat survey', file: 's8u03' },
    'stage8-unit04': { title: 'Build an atom', file: 's8u04' },
    'stage8-unit05': { title: 'Separating mixtures', file: 's8u05' },
    'stage8-unit06': { title: 'Which metal is most reactive?', file: 's8u06' },
    'stage8-unit07': { title: 'Hotter or colder?', file: 's8u07' },
    'stage8-unit08': { title: 'Speed and turning forces', file: 's8u08' },
    'stage8-unit09': { title: 'Pressure and particles', file: 's8u09' },
    'stage8-unit10': { title: 'Mirrors, glass and filters', file: 's8u10' },
    'stage8-unit11': { title: 'Make a stronger electromagnet', file: 's8u11' },
    'stage8-unit12': { title: 'Power the town', file: 's8u12' },
    'stage8-unit13': { title: 'A greenhouse in a jar', file: 's8u13' },
    'stage8-unit14': { title: 'Build a planetary system', file: 's8u14' },
    'stage9-unit01': { title: 'Pondweed in the light', file: 's9u01' },
    'stage9-unit02': { title: 'A model kidney', file: 's9u02' },
    'stage9-unit03': { title: 'Peppered moths', file: 's9u03' },
    'stage9-unit04': { title: 'Group 1 metals in water', file: 's9u04' },
    'stage9-unit05': { title: 'Make bonds with electrons', file: 's9u05' },
    'stage9-unit06': { title: 'Displacement on a spotting tile', file: 's9u06' },
    'stage9-unit07': { title: 'Make blue crystals', file: 's9u07' },
    'stage9-unit08': { title: 'Speed up a reaction', file: 's9u08' },
    'stage9-unit09': { title: 'Will it float?', file: 's9u09' },
    'stage9-unit10': { title: 'Keep it hot', file: 's9u10' },
    'stage9-unit11': { title: 'Seeing sound', file: 's9u11' },
    'stage9-unit12': { title: 'Series, parallel and resistance', file: 's9u12' },
    'stage9-unit13': { title: 'Moving plates and the carbon cycle', file: 's9u13' },
    'stage9-unit14': { title: 'Impact craters', file: 's9u14' },
    'stage6-unit01': { title: 'Inside the body', file: 's6u01' },
    'stage6-unit02': { title: 'Can you get it back?', file: 's6u02' },
    'stage6-unit03': { title: 'Rock and soil detective', file: 's6u03' },
    'stage6-unit04': { title: 'Food chain builder', file: 's6u04' },
    'stage6-unit05': { title: 'Forces and circuits workshop', file: 's6u05' },
    'stage6-unit06': { title: 'Light and space lab', file: 's6u06' },
    'stage5-unit01': { title: 'Falling seed test', file: 's5u01' },
    'stage5-unit02': { title: 'Sound studio', file: 's5u02' },
    'stage5-unit03': { title: 'Evaporation test', file: 's5u03' },
    'stage5-unit04': { title: 'Eggshell teeth test', file: 's5u04' },
    'stage5-unit05': { title: 'Friction and magnets lab', file: 's5u05' },
    'stage5-unit06': { title: 'Seasons and survival lab', file: 's5u06' },
    'stage4-unit01': { title: 'Hand-washing test', file: 's4u01' },
    'stage4-unit02': { title: 'Energy explorer', file: 's4u02' },
    'stage4-unit03': { title: 'Melting test', file: 's4u03' },
    'stage4-unit04': { title: 'Earth and habitat lab', file: 's4u04' },
    'stage4-unit05': { title: 'Light and shadow lab', file: 's4u05' },
    'stage4-unit06': { title: 'Circuit tester', file: 's4u06' },
    'stage3-unit01': { title: 'Light and leaves test', file: 's3u01' },
    'stage3-unit02': { title: 'Dissolving test', file: 's3u02' },
    'stage3-unit03': { title: 'Torch and shadow test', file: 's3u03' },
    'stage3-unit04': { title: 'Breathing test', file: 's3u04' },
    'stage3-unit05': { title: 'Friction test', file: 's3u05' },
    'stage3-unit06': { title: 'Shadow stick test', file: 's3u06' },
    'stage2-unit01': { title: 'Woodlouse choice test', file: 's2u01' },
    'stage2-unit02': { title: 'Ramp test', file: 's2u02' },
    'stage2-unit03': { title: 'Raincoat test', file: 's2u03' },
    'stage2-unit04': { title: 'Seed test', file: 's2u04' },
    'stage2-unit05': { title: 'Shadow test', file: 's2u05' },
    'stage2-unit06': { title: 'Conductor test', file: 's2u06' },
    'stage1-unit01': { title: 'Plant growing test', file: 's1u01' },
    'stage1-unit02': { title: 'Hearing distance test', file: 's1u02' },
    'stage1-unit03': { title: 'Soak-it-up test', file: 's1u03' },
    'stage1-unit04': { title: 'Warm or cool test', file: 's1u04' },
    'stage1-unit05': { title: 'Heartbeat test', file: 's1u05' },
    'stage1-unit06': { title: 'Magnet strength test', file: 's1u06' }
  };
  const loading = {};
  const load = id => REG[id] ? Promise.resolve(REG[id]) : !META[id] ? Promise.resolve(null) : (loading[id] = loading[id] || new Promise((res, rej) => {
    const sc = document.createElement('script');
    sc.src = (EXP_BASE || '') + 'exp/' + META[id].file + '.js?v=' + (window.CAMDAY_BUILD || ''); sc.onload = () => res(REG[id] || null); sc.onerror = () => { delete loading[id]; rej(new Error('experiment did not load')); }; document.head.append(sc); }));
  window.CamExp = { get: id => REG[id] || META[id] || null, load, room, add: (id, def) => { REG[id] = def; }, kit: { coat, tone, dragKit, press, uiCol, UI_COL, wrapText, rnd, shuffle, wait, S, H, safety, beaker, burner, thermometer, sbutton, slider, notebook, graph, clockFace, sorter, sortLab, pic, card, textBox, investigate } };
})();
