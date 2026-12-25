/* Stage 7 · Unit 6 · Materials and their structure – unit experiment: the heating curve of ice */
(function () {
  const { tone, dragKit, safety, beaker, burner, thermometer, sbutton, notebook, graph, clockFace } = CamExp.kit;
  CamExp.add('stage7-unit06', {
    title: 'Heating ice to boiling',
    aim: 'Heat crushed ice until the water boils, take the temperature every minute, and find the melting point and boiling point on your graph.',
    goal: 'heat ice until it boils, record its temperature, and read the melting and boiling points from a graph.',
    video: 'media/xp/s7u06-guide.mp4', poster: 'media/xp/s7u06-guide.jpg',
    brief: {
      task: 'A beaker of crushed ice stands on a tripod. Heat it with the Bunsen burner until the water boils. Take the temperature about once a minute so your graph builds up. Then use the graph to find the melting point and the boiling point of water.',
      todo: ['Put on the safety goggles before you light the burner.', 'Light the burner and press "Take reading" about once a minute (listen for the tick), until the water has boiled for a while.', 'Drag the two flags onto the flat parts of your graph: one for melting, one for boiling.'],
      nottodo: ['Read the thermometer yourself – the reading is written beside it.', 'Draw the graph – each reading is plotted for you.', 'Remember the answers – your graph shows them.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: you will use a flame. Protect your eyes first.',
    missions: [
      { id: 'safe', short: 'Work safely', t: 'Get ready to work safely', how: 'Drag the safety goggles onto the scientist’s eyes.' },
      { id: 'heat', short: 'Heat and record', t: 'Heat the ice and record the temperature', how: 'Tap the burner to light it. Press "Take reading" about once a minute. Keep going until the water has boiled for at least two readings.' },
      { id: 'flag', short: 'Find the melting and boiling points', t: 'Find the melting and boiling points', how: 'Drag the "melting" flag onto the flat part of the graph where the ice melts, and the "boiling" flag onto the flat part where the water boils.' }
    ],
    build(el, api) {
      const { S, H } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Lab bench: a scientist, a beaker of ice on a tripod over a Bunsen burner, a thermometer, a timer and a graph of temperature against time' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api), safe = safety(svg, K, api);
      // the heating: this run's ice and flame (amounts change each time)
      const T0 = -api.rnd(5, 12), r1 = api.rnd(4, 6), melt = api.rnd(25, 40) / 10, r2 = api.rnd(20, 28);
      const tMelt0 = -T0 / r1, tMelt1 = tMelt0 + melt, tBoil = tMelt1 + 100 / r2;
      const temp = t => t < tMelt0 ? T0 + r1 * t : t < tMelt1 ? 0 : t < tBoil ? r2 * (t - tMelt1) : 100;
      const st = { t: 0, read: [], lastTick: 0 };
      // reading times for the demo and tests: warming ice, two while melting, two while warming water, two while boiling (gaps ≥ 0.7 min)
      const PTS = [tMelt0 / 2, tMelt0 + .3, tMelt0 + 1.3, tMelt1 + 1, tMelt1 + 2.5, tBoil + .2, tBoil + 1.2];
      // tripod, beaker, ice, thermometer
      add(S('path', { d: 'M220 300h200M236 300l-20 220M404 300l20 220M320 300v220', stroke: '#5B6577', 'stroke-width': 6, fill: 'none' }), S('rect', { x: 212, y: 294, width: 216, height: 8, fill: '#8A94A6' }));
      const bk = beaker(svg, 250, 150, 140, 144, { fill: '#DDEFFA' });
      const ice = add(S('g')); const cubes = [];
      for (let k = 0; k < 9; k++) cubes.push(add(S('rect', { x: 262 + (k % 3) * 40, y: 250 - Math.floor(k / 3) * 30, width: 32, height: 26, rx: 5, fill: '#F2FAFF', stroke: '#9CC3E0', 'stroke-width': 2, class: 'xp-ice' })));
      cubes.forEach(c => ice.append(c));
      const bubbles = add(S('g', { opacity: 0 }, ...[0, 1, 2, 3, 4].map(k => S('circle', { cx: 270 + k * 24, cy: 280, r: 5, fill: '#fff', stroke: '#9CC3E0', class: 'xp-bubble-up', style: `animation-delay:${k * .2}s` }))));
      const steam = add(S('g', { opacity: 0 }, ...[0, 1, 2].map(k => S('path', { d: `M${290 + k * 30} 140q-10 -20 0 -40t0 -40`, fill: 'none', stroke: '#C9D3E0', 'stroke-width': 5, 'stroke-linecap': 'round', class: 'xp-steam', style: `animation-delay:${k * .4}s` }))));
      add(S('path', { d: 'M370 110L346 286', stroke: '#2F3B57', 'stroke-width': 3 }));
      const th = thermometer(svg, 470, 120, 170, -20, 110);
      const burn = burner(svg, 320, 440, api, { can: () => safe.safe(), onChange: on => api.say(on ? 'The burner is lit. The ice is heating up. Press "Take reading" about once a minute.' : 'The burner is off. Tap it to light it again.') });
      const clock = clockFace(svg, 470, 450); add(S('text', { x: 530, y: 440, 'text-anchor': 'middle', class: 'xp-sm2' }, 'heating time'));
      const G = graph(svg, 620, 60, 300, 270, [0, 16], [-40, 120], { xl: 'time (minutes)', yl: 'temperature (°C)' });
      const recBtn = sbutton(svg, 600, 440, 190, 'Take reading', () => take(), api);
      // the notebook
      const nb = notebook(api, 'Results (fill in as you take readings)', ['Time (min)', 'Temperature (°C)', 'What I see']);
      const seeAt = t => t < tMelt0 ? 'solid ice' : t < tMelt1 ? 'ice melting' : t < tBoil ? 'water warming' : 'water boiling';
      // time passes only while the burner heats
      let last = performance.now(), raf = 0;
      function frame(now) {
        const dt = (now - last) / 1000; last = now;
        if (burn.on && !api.demoing) st.t = Math.min(14, st.t + dt / 1.5);   // 1.5 s = 1 minute of heating
        show(); raf = requestAnimationFrame(frame);
      }
      function show() {
        const T = temp(st.t); th.set(T); clock.set(st.t, 'min');
        const meltFrac = st.t < tMelt0 ? 0 : st.t < tMelt1 ? (st.t - tMelt0) / melt : 1;
        cubes.forEach((c, k) => c.setAttribute('opacity', k / 9 < 1 - meltFrac ? 1 : 0)); bk.set(.12 + .55 * meltFrac);
        bubbles.setAttribute('opacity', st.t >= tBoil - .3 && burn.on ? 1 : 0); steam.setAttribute('opacity', st.t >= tBoil && burn.on ? .9 : T > 70 ? .3 : 0);
        if (burn.on && Math.floor(st.t) > st.lastTick) { st.lastTick = Math.floor(st.t); tone('drip'); recBtn.classList.add('xp-pulse'); setTimeout(() => recBtn.classList.remove('xp-pulse'), 600); }
      }
      raf = requestAnimationFrame(frame);
      const full = () => st.t >= 14 && !api.is('heat') && 'The timer is full. You need at least two readings while the ice melts and two while the water boils – press Start again and take readings more often.';
      function take() {
        if (!safe.safe()) return;
        if (st.t === 0 && !burn.on) return api.slip('Light the burner first – tap it.');
        const t = Math.round(st.t * 10) / 10, T = Math.round(temp(st.t));
        if (st.read.length && t - st.read[st.read.length - 1][0] < 0.5) return api.slip(full() || 'Too soon – wait for the next tick, about one minute after your last reading.');
        st.read.push([t, T]); G.add(t, T); tone('clink'); nb.row(st.read.length, [t.toFixed(1), T, seeAt(st.t)]);
        api.say(`Reading ${st.read.length}: ${T} °C after ${t.toFixed(1)} minutes – ${seeAt(st.t)}.`);
        const at0 = st.read.filter(r => r[1] === 0).length, at100 = st.read.filter(r => r[1] === 100).length;
        if (!api.is('heat') && st.read.length >= 6 && at0 >= 2 && at100 >= 2) { api.done('heat', 'Look at the shape of your graph: where does it go flat?'); burn.set(false); }
        else if (full()) api.say(full(), 'warn');
      }
      // flags for the flat parts
      const flag = (name, c, x) => K.item(add(S('g', {}, S('path', { d: 'M0 0v-44', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: 'M0 -44h70v24h-70z', fill: c, stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: 35, y: -27, 'text-anchor': 'middle', class: 'xp-sm2', style: 'fill:#fff!important;font-weight:700' }, name))), { label: name + ' flag', kind: name, home: [x, 455] });
      const fMelt = flag('melting', '#2363AE', 820), fBoil = flag('boiling', '#E2231A', 880);
      add(S('text', { x: 860, y: 475, 'text-anchor': 'middle', class: 'xp-sm2' }, 'flags'));
      const placed = {};
      K.target(null, [600, 40, 340, 320], { label: 'the graph', accept: it => it.kind === 'melting' || it.kind === 'boiling', take: async it => {
        if (!api.is('heat')) return api.slip('First heat the ice and take your readings – then the graph has flat parts to find.'), false;
        const want = it.kind === 'melting' ? 0 : 100, pts = G.points.filter(p => p[1] === want);
        const [px, py] = [it.x, it.y]; const near = pts.some(p => { const q = G.P(...p); return Math.abs(q[0] - px) < 40 && Math.abs(q[1] - py) < 30; });
        if (!near) return api.slip(it.kind === 'melting' ? 'Look for where the line goes flat while the ice is melting – the temperature stops rising there.' : 'Look for where the line goes flat at the top – the water is boiling and the temperature stays the same.'), false;
        const q = G.P(...pts[0]); await K.tween(it, [q[0], q[1] - 2], 200); it.lock = true; placed[it.kind] = true; tone('clink');
        api.say(it.kind === 'melting' ? 'Yes: ice melts at 0 °C. The temperature stays the same while it melts.' : 'Yes: water boils at 100 °C. It stays at 100 °C while it boils.', 'ok');
        if (placed.melting && placed.boiling) api.done('flag', 'The melting point of ice is 0 °C and the boiling point of water is 100 °C.');
        return true; } });
      // the next move, for the hand
      function hint(mid) {
        if (mid === 'safe') return safe.hint;
        if (mid === 'heat') return full() ? { from: null, say: full() } : !burn.on ? { from: [320, 470], say: 'Tap the Bunsen burner to light it.' } : { from: [695, 462], say: 'Press "Take reading" once each minute – listen for the tick.' };
        const k = !placed.melting ? 'melting' : 'boiling', it = k === 'melting' ? fMelt : fBoil, p = G.points.find(q => q[1] === (k === 'melting' ? 0 : 100));
        return { from: [it.x + 2, it.y - 12], to: p ? G.P(...p) : [770, 200], say: `Drag the ${k} flag onto the flat part of the line at ${k === 'melting' ? '0' : '100'} °C.` };
      }
      async function demo(a) {
        let line = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(line); line++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Your task: heat crushed ice until it boils, record its temperature, and find the melting and boiling points.'); await cue(0, 4200);
        await say('This experiment uses a flame, so first drag the safety goggles onto the scientist.'); await safe.demo(a); await cue(1, 1000);
        await say('Tap the Bunsen burner to light it. The ice starts to warm up.'); await a.hand([320, 470]); burn.set(true); await cue(2, 1500);
        await say('About once a minute you hear a tick. Press Take reading. Your reading goes into the table and onto the graph.'); await api.wait(600); await a.hand([695, 462]); st.t = PTS[0]; take(); await cue(3, 1600);
        await say('Keep taking readings. While the ice melts, the temperature stays the same.'); for (const t of PTS.slice(1, 3)) { await a.hand([695, 462]); st.t = t; take(); } await cue(4, 1200);
        await say('Then the water warms up, and when it boils the temperature stays the same again.'); for (const t of PTS.slice(3)) { st.t = t; await api.wait(600); take(); } await cue(5, 1200);
        await say('Last goal: drag each flag onto the flat part of your graph that matches it.'); const p = G.points.find(q => q[1] === 0); await a.hand([fMelt.x + 35, fMelt.y - 30], G.P(...p)); await cue(6, 1500);
        await say('Read the temperatures from your graph. Take your time. You can start again as often as you like.'); await cue(7, 2500);
      }
      async function auto() {   // tests only
        await safe.demo({ hand: async () => { } }); burn.set(true);
        for (const t of PTS) { st.t = t; await api.wait(50); take(); }
        const tg = K.targets.find(t => t.label === 'the graph');
        for (const it of [fMelt, fBoil]) { const p = G.points.find(q => q[1] === (it === fMelt ? 0 : 100)), q = G.P(...p); it.place(q[0], q[1]); await tg.take(it); }
      }
      const report = () => [`You took ${st.read.length} readings and plotted a heating curve.`, 'You found the two flat parts: ice melts at 0 °C and water boils at 100 °C.', 'While a substance melts or boils, its temperature stays the same – the energy changes its state.'];
      return { hint, demo, auto, report, stop: () => cancelAnimationFrame(raf) };
    }
  });
})();
