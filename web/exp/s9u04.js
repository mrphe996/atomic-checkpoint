/* Stage 9 · Unit 4 · The Periodic Table – unit experiment: Group 1 metals in water, and predicting a trend */
(function () {
  const { tone, dragKit, sbutton, slider, notebook } = CamExp.kit;
  CamExp.add('stage9-unit04', {
    title: 'Group 1 metals in water',
    aim: 'Watch lithium, sodium and potassium react with water behind a safety screen, spot the trend down Group 1, and use it to predict how rubidium will react.',
    goal: 'find the trend in reactivity down Group 1 and use it to make a prediction.',
    video: 'media/xp/s9u04-guide.mp4', poster: 'media/xp/s9u04-guide.jpg',
    brief: {
      task: 'Group 1 metals react with water to make hydrogen and an alkaline solution. The trough has water with universal indicator. Test three metals one at a time, then predict how rubidium – further down the group – will react.',
      todo: ['Drag the safety screen in front of the trough.', 'Drop lithium, sodium and potassium into the water, one at a time.', 'Set your prediction for rubidium, then press "Watch rubidium".'],
      nottodo: ['Touch the metals – they are stored under oil and handled with tongs.', 'Learn the Periodic Table – the group is shown for you.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: these reactions can spit hot metal. Put up the safety screen.',
    missions: [
      { id: 'screen', short: 'Safety screen', t: 'Put up the safety screen', how: 'Drag the safety screen in front of the trough.' },
      { id: 'three', short: 'Test three metals', t: 'React lithium, sodium and potassium with water', how: 'Drag each metal into the water and watch closely.' },
      { id: 'predict', short: 'Predict rubidium', t: 'Predict how rubidium reacts', how: 'Use the trend: set the prediction slider, then press "Watch rubidium".' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A trough of water with indicator, a safety screen, lithium, sodium and potassium on a tile, a part of the Periodic Table, and a prediction slider' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Metal', 'What I saw', 'Reactivity']);
      // Group 1 column
      const ELS = [['Li', 'lithium'], ['Na', 'sodium'], ['K', 'potassium'], ['Rb', 'rubidium']];
      add(S('text', { x: 60, y: 36, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'Group 1'));
      ELS.forEach(([s], i) => add(S('rect', { x: 30, y: 46 + i * 56, width: 60, height: 50, rx: 6, fill: '#FFE9A8', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: 60, y: 78 + i * 56, 'text-anchor': 'middle', style: 'font:800 20px system-ui;fill:#2F3B57' }, s)));
      add(S('path', { d: 'M110 60v200', stroke: '#E2231A', 'stroke-width': 3 }), S('path', { d: 'M104 250l6 12l6 -12z', fill: '#E2231A' }), S('text', { x: 118, y: 160, class: 'xp-sm2', style: 'fill:#E2231A!important', transform: 'rotate(90 118 160)' }, 'down the group'));
      // trough
      const TX = 470, WY = 360;
      const water = add(S('rect', { x: TX - 200, y: WY, width: 400, height: 100, fill: '#BFE3F7', opacity: .85 }));
      add(S('path', { d: `M${TX - 210} ${WY - 40}v150h420v-150`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }), S('text', { x: TX, y: 498, 'text-anchor': 'middle', class: 'xp-sm2' }, 'water + universal indicator'));
      const fx = add(S('g'));
      const screenG = add(S('g', {}, S('rect', { x: -110, y: -110, width: 220, height: 160, rx: 8, fill: '#DDEFFA', 'fill-opacity': .35, stroke: '#7FB2D9', 'stroke-width': 3 }), S('text', { y: -90, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, 'safety screen')));
      const screen = K.item(screenG, { label: 'safety screen', kind: 'screen', home: [210, 170] });
      const st = { screen: false, busy: false, done: {} };
      const screenT = K.target(null, [TX - 230, WY - 150, 460, 240], { label: 'the trough', accept: it => it.kind === 'screen' || it.kind === 'metal', take: async it => it.kind === 'screen' ? putScreen(it) : react(it) });
      async function putScreen(it) { if (st.screen) return false; await K.tween(it, [TX, WY + 60], 220); it.lock = true; st.screen = true; tone('clink'); api.done('screen', 'Now drop a metal into the water.'); return true; }
      const M = [{ s: 'Li', n: 'lithium', v: 1, see: 'fizzes slowly and floats', col: '#C9CED6' }, { s: 'Na', n: 'sodium', v: 2, see: 'melts into a ball and whizzes around', col: '#DCE3EA' }, { s: 'K', n: 'potassium', v: 3, see: 'bursts into a lilac flame', col: '#E8EDF2' }];
      M.forEach((m, i) => { m.it = K.item(add(S('g', {}, S('rect', { x: -14, y: -10, width: 28, height: 20, rx: 3, fill: m.col, stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: 30, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, m.n))), { label: m.n, kind: 'metal', home: [780, 110 + i * 60] }); m.it.m = m; });
      add(S('text', { x: 780, y: 70, 'text-anchor': 'middle', class: 'xp-sm2' }, 'on a tile, cut from under oil'));
      const anim = (ms, f) => new Promise(res => { const t0 = performance.now(); const g = t => { const k = Math.min(1, (t - t0) / ms); f(k); if (k < 1) requestAnimationFrame(g); else res(); }; requestAnimationFrame(g); });
      async function show(v, piece) {
        fx.innerHTML = ''; const ms = api.demoing ? 1800 : 2800;
        const bub = S('g'); fx.append(bub); const flame = S('path', { d: 'M0 0q-14 -20 0 -46q14 26 0 46z', fill: '#C79BD0', opacity: 0 }); fx.append(flame);
        await anim(ms, k => {
          const x = TX + (v === 1 ? Math.sin(k * 3) * 20 : v === 2 ? Math.sin(k * 17) * 120 : Math.sin(k * 23) * 150), y = WY - 4;
          piece.setAttribute('transform', `translate(${x} ${y}) scale(${Math.max(.05, 1 - k * (v === 1 ? .6 : 1))})`);
          if (Math.random() < .15 * v) { const b = S('circle', { cx: x + api.rnd(-10, 10), cy: y, r: 2 + v, fill: '#fff', stroke: '#7FB2D9', class: 'xp-bubble-up', style: 'animation-duration:.7s' }); bub.append(b); setTimeout(() => b.remove(), 700); }
          if (v >= 3) { flame.setAttribute('transform', `translate(${x} ${y})`); flame.setAttribute('opacity', .9); }
          if (v >= 4 && k > .3 && k < .6) fx.setAttribute('transform', `translate(${api.rnd(-6, 6)} ${api.rnd(-6, 6)})`); else fx.setAttribute('transform', '');
        });
        piece.remove(); flame.setAttribute('opacity', 0); water.setAttribute('fill', '#B48BD6');
      }
      async function react(it) {
        if (!st.screen) return api.slip('Safety first: put the safety screen in front of the trough.'), false;
        if (st.busy) return false; st.busy = true; const m = it.m;
        it.g.style.display = 'none'; const piece = S('rect', { x: -8, y: -6, width: 16, height: 12, rx: 3, fill: m.col, stroke: '#2F3B57' }); fx.append(piece);
        tone('drip'); await show(m.v, piece); st.busy = false;
        st.done[m.s] = true; nb.row(m.s, [m.n, m.see + '; indicator turns purple (alkali)', '★'.repeat(m.v)]);
        api.say(`${m.n[0].toUpperCase() + m.n.slice(1)} ${m.see}. The indicator turned purple: an alkali formed.`, 'ok');
        if (M.every(x => st.done[x.s])) api.done('three', 'Lithium → sodium → potassium: the reactions get more violent going down the group.');
        return true;
      }
      const pS = slider(svg, 720, 400, 180, 1, 5, 1, 1, v => { predTxt.textContent = ['', 'gentle fizzing', 'like sodium', 'like potassium', 'more violent than potassium', 'explosive'][v]; }, api, { title: 'my prediction for rubidium', label: 'prediction' });
      const predTxt = add(S('text', { x: 810, y: 444, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, 'gentle fizzing'));
      sbutton(svg, 720, 300, 200, 'Watch rubidium', () => watch(), api, { h: 40 });
      async function watch() {
        if (!api.is('three')) return api.slip('Test lithium, sodium and potassium first – then you can see the trend.');
        if (st.busy) return; st.busy = true; const piece = S('rect', { x: -8, y: -6, width: 16, height: 12, rx: 3, fill: '#EDEDED', stroke: '#2F3B57' }); fx.append(piece);
        await show(4, piece); const boom = S('text', { x: TX, y: WY - 70, 'text-anchor': 'middle', style: 'font:900 40px system-ui;fill:#E2231A' }, 'BANG!'); fx.append(boom); tone('clink'); st.busy = false;
        nb.row('Rb', ['rubidium', 'reacts explosively', '★★★★★']);
        if (pS.value >= 4) api.done('predict', 'Your prediction was right: rubidium is even more reactive than potassium. Reactivity increases down Group 1.');
        else api.slip('Rubidium reacted even more violently than potassium! The trend continues down the group – change your prediction and watch again.');
      }
      function hint(mid) {
        if (mid === 'screen') return { from: [screen.x, screen.y - 60], to: [TX, WY - 20], say: 'Drag the safety screen in front of the trough.' };
        if (mid === 'three') { const m = M.find(x => !st.done[x.s]); return { from: [m.it.x, m.it.y], to: [TX, WY - 10], say: `Drop the ${m.n} into the water.` }; }
        return pS.value < 4 ? { from: pS.knobXY(), to: pS.xyOf(5), say: 'Rubidium is below potassium. Should it be more or less reactive?' } : { from: [820, 320], say: 'Press "Watch rubidium".' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Group 1 metals react with water. Can you spot the trend down the group?'); await cue(0, 3500);
        await say('Goal one. These reactions can spit hot metal, so put the safety screen in front of the trough.'); await a.hand([screen.x, screen.y - 60], [TX, WY - 20]); await putScreen(screen); await cue(1, 600);
        await say('Goal two. Drop in lithium, then sodium, then potassium. Each one reacts more violently than the one before.'); for (const m of M) { if (m === M[0]) await a.hand([m.it.x, m.it.y], [TX, WY - 10]); await react(m.it); } await cue(2, 600);
        await say('Goal three. Rubidium is further down the group. Set your prediction, then watch it react.'); await a.hand(pS.knobXY(), pS.xyOf(5)); pS.set(5); await cue(3, 2000);
      }
      async function auto() { await putScreen(screen); for (const m of M) await react(m.it); pS.set(5); await watch(); }   // tests only
      const report = () => ['All Group 1 metals react with water: metal + water → metal hydroxide (an alkali) + hydrogen.', 'Reactivity increases down the group: lithium < sodium < potassium < rubidium.', 'You used a trend in the Periodic Table to predict something you had not seen yet.'];
      return { hint, demo, auto, report };
    }
  });
})();
