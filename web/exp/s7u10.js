/* Stage 7 · Unit 10 · Forces – unit experiment: weight on Earth and the Moon, and parachutes */
(function () {
  const { tone, dragKit, sbutton, notebook } = CamExp.kit;
  CamExp.add('stage7-unit10', {
    title: 'Weight and air resistance',
    aim: 'Measure the weight of masses with a newton meter on Earth and on the Moon, then time parachutes of different sizes as they fall.',
    goal: 'measure weight on Earth and the Moon, and see how air resistance slows a fall.',
    video: 'media/xp/s7u10-guide.mp4', poster: 'media/xp/s7u10-guide.jpg',
    brief: {
      task: 'Hang masses on a newton meter to measure their weight (a force, in newtons). Then move the lab to the Moon and weigh them again. Finally, drop three parachutes from the top of the tower and compare how long they take to fall.',
      todo: ['Hang each mass on the newton meter on Earth.', 'Press Moon and hang at least two masses again.', 'Drag each parachute to the top of the tower to drop it.'],
      nottodo: ['Read the scale yourself – the reading is shown beside it.', 'Time the fall – the timer does it.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: hang a mass on the hook of the newton meter.',
    missions: [
      { id: 'earth', short: 'Weigh on Earth', t: 'Weigh all three masses on Earth', how: 'Drag each mass onto the hook of the newton meter.' },
      { id: 'moon', short: 'Weigh on the Moon', t: 'Weigh masses on the Moon', how: 'Press Moon. Hang at least two masses again and compare.' },
      { id: 'chute', short: 'Drop the parachutes', t: 'Time all three parachutes', how: 'Drag each parachute to the release hook at the top of the tower.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A newton meter on a stand with three masses, an Earth and Moon switch, and a drop tower with three parachutes' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const sky = add(S('rect', { x: 0, y: 0, width: 470, height: 520, fill: '#DDEFFA' }));
      const moonDots = add(S('g', { opacity: 0 }, ...Array.from({ length: 24 }, (_, k) => S('circle', { cx: (k * 97) % 460 + 5, cy: (k * 53) % 300 + 10, r: 1.6, fill: '#fff' }))));
      const ground = add(S('rect', { x: 0, y: 520, width: 960, height: 80, fill: '#D8C3A5' })); add(S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const G = { earth: 9.8, moon: 1.6 }; const st = { where: 'earth', hung: null, busy: false };
      const nb = notebook(api, 'Results', ['', 'On Earth', 'On the Moon']);
      // stand and newton meter: 0–10 N, 20 px a newton
      const MX = 230, M0 = 110, PXN = 20;
      add(S('path', { d: 'M90 515v-450h160', fill: 'none', stroke: '#5B6577', 'stroke-width': 10 }), S('rect', { x: 60, y: 505, width: 90, height: 14, fill: '#5B6577' }), S('path', { d: `M${MX} 65v20`, stroke: '#2F3B57', 'stroke-width': 3 }));
      add(S('rect', { x: MX - 22, y: 84, width: 84, height: 232, rx: 8, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }));
      for (let n = 0; n <= 10; n++) add(S('path', { d: `M${MX - 22} ${M0 + n * PXN}h12`, stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: MX + 30, y: M0 + n * PXN + 5, class: 'xp-sm2' }, n + (n === 10 ? ' N' : '')));
      const spring = add(S('path', { d: '', fill: 'none', stroke: '#8A94A6', 'stroke-width': 3 }));
      const ptr = add(S('path', { d: '', fill: '#E2231A' }));
      const hook = add(S('path', { d: '', fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }));
      const readTxt = add(S('text', { x: MX - 36, y: 0, 'text-anchor': 'end', class: 'xp-lbl2' }, '0.0 N'));
      let shown = 0;
      function meter(N) {
        const y = M0 + N * PXN;
        spring.setAttribute('d', `M${MX} 90` + Array.from({ length: 10 }, (_, k) => `L${MX + (k % 2 ? 8 : -8)} ${90 + (y - 90) * (k + 1) / 11}`).join('') + `L${MX} ${y}`);
        ptr.setAttribute('d', `M${MX - 22} ${y}h16l6 -5v10l-6 -5z`); hook.setAttribute('d', `M${MX} ${y}v${330 - M0}a10 10 0 1 1 -10 10`);
        readTxt.setAttribute('y', y + 6); readTxt.textContent = N.toFixed(1) + ' N';
        if (st.hung) st.hung.place(MX - 10, y + 330 - M0 + 30);
      }
      async function settle(N) { const a = shown, t0 = performance.now(); await new Promise(res => { const f = t => { const k = Math.min(1, (t - t0) / 700), e = 1 - Math.cos(k * 9) * Math.exp(-k * 5); meter(a + (N - a) * e); if (k < 1) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); }); shown = N; meter(N); }
      meter(0);
      // the masses (100 g, 200 g, 500 g)
      const MASS = [100, 200, 500].map((g, i) => {
        const h = 20 + g / 20;
        const it = K.item(add(S('g', {}, S('path', { d: `M10 0v-8`, stroke: '#2F3B57', 'stroke-width': 3 }), S('rect', { x: -12, y: 0, width: 44, height: h, rx: 4, fill: '#8A94A6', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: 10, y: h / 2 + 5, 'text-anchor': 'middle', class: 'xp-sm2', style: 'fill:#fff!important;font-weight:700' }, g + ' g'))), { label: g + ' g mass', kind: 'mass', home: [320 + i * 56, 470 - h] });
        it.g0 = g; it.res = {}; return it;
      });
      const rowM = m => nb.row(m.g0, [m.g0 + ' g', m.res.earth != null ? m.res.earth.toFixed(1) + ' N' : null, m.res.moon != null ? m.res.moon.toFixed(1) + ' N' : null]);
      MASS.forEach(rowM);
      const hookT = K.target(null, [MX - 60, 300, 120, 220], { label: 'the hook of the newton meter', accept: it => it.kind === 'mass', take: async it => {
        if (st.hung && st.hung !== it) { const old = st.hung; st.hung = null; old.back(); }
        st.hung = it; meter(shown); tone('clink'); await weigh(); return true; } });
      MASS.forEach(m => { const back = m.back; m.back = () => { if (st.hung === m) { st.hung = null; settle(0); } return back(); }; m.tap = () => { if (st.hung === m) m.back(); }; });
      async function weigh() {
        const m = st.hung; if (!m) return settle(0);
        const N = Math.round(m.g0 / 1000 * G[st.where] * 100) / 100; await settle(N);
        m.res[st.where] = N; rowM(m);
        api.say(`${m.g0} g has a weight of ${N.toFixed(1)} N ${st.where === 'earth' ? 'on Earth' : 'on the Moon'}.`);
        if (!api.is('earth') && MASS.every(x => x.res.earth != null)) api.done('earth', 'On Earth, every 100 g weighs about 1 N. Now press Moon.');
        if (!api.is('moon') && MASS.filter(x => x.res.moon != null).length >= 2) api.done('moon', 'The mass is the same, but the weight on the Moon is about one sixth – the Moon’s gravity is weaker.');
      }
      const placeBtn = (w, x) => sbutton(svg, x, 20, 90, w === 'earth' ? 'Earth' : 'Moon', () => go(w), api, { h: 36 });
      const btn = { earth: placeBtn('earth', 260), moon: placeBtn('moon', 360) };
      function paint() { sky.setAttribute('fill', st.where === 'earth' ? '#DDEFFA' : '#2A2F45'); moonDots.setAttribute('opacity', st.where === 'moon' ? 1 : 0); readTxt.style.fill = st.where === 'moon' ? '#fff' : ''; Object.entries(btn).forEach(([k, b]) => b.querySelector('rect').setAttribute('fill', k === st.where ? '#FFD84D' : '#fff')); }
      paint();
      async function go(w) { if (w === st.where) return; if (w === 'moon' && !api.is('earth')) return api.slip('First weigh all three masses on Earth, so you have something to compare.'); st.where = w; paint(); tone('clink'); api.say(w === 'moon' ? 'You are on the Moon now. Gravity is much weaker here.' : 'Back on Earth.'); await weigh(); }
      // the drop tower
      const TX = 720, TOP = 90, BOT = 500;
      add(S('rect', { x: TX - 90, y: TOP - 30, width: 12, height: BOT - TOP + 50, fill: '#8A94A6' }), S('path', { d: `M${TX - 84} ${TOP - 24}h90v14`, stroke: '#2F3B57', 'stroke-width': 4, fill: 'none' }), S('text', { x: TX - 118, y: TOP + 210, 'text-anchor': 'end', class: 'xp-sm2' }, '4 m'));
      add(S('path', { d: `M${TX - 110} ${TOP}v${BOT - TOP}`, stroke: '#2F3B57', 'stroke-width': 1.5, 'marker-end': '' }), S('text', { x: TX + 6, y: TOP - 34, 'text-anchor': 'middle', class: 'xp-sm2' }, 'release hook'));
      const timer = add(S('text', { x: 880, y: 80, 'text-anchor': 'middle', style: 'font:700 26px monospace;fill:#2F3B57' }, '0.00 s'));
      const CH = [['small', 30, 1.6], ['medium', 46, 2.5], ['large', 64, 3.6]].map(([n, w, t], i) => {
        const it = K.item(add(S('g', {}, S('path', { d: `M${-w} 0q${w} -${w * .9} ${2 * w} 0z`, fill: ['#E2231A', '#2363AE', '#2E8B3E'][i], stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: `M${-w} 0L0 40M${w} 0L0 40M0 -2L0 40`, stroke: '#2F3B57', 'stroke-width': 1.5 }), S('rect', { x: -8, y: 38, width: 16, height: 16, rx: 3, fill: '#F2A541', stroke: '#2F3B57', 'stroke-width': 2 }))), { label: n + ' parachute', kind: 'chute', home: [790 + i * 0, 0] });
        it.home = [[790, 400], [870, 300], [880, 440]][i]; it.place(...it.home); Object.assign(it, { nm: n, T: Math.round((t + api.rnd(-10, 10) / 100) * 100) / 100 }); return it;
      });
      const rowC = c => nb.row('c' + c.nm, [c.nm + ' parachute', c.res != null ? c.res.toFixed(2) + ' s to fall 4 m' : null, null]);
      CH.forEach(rowC);
      const dropT = K.target(null, [TX - 80, TOP - 60, 160, 110], { label: 'the release hook', accept: it => it.kind === 'chute', take: async it => {
        if (st.busy) return api.slip('Wait until the last parachute has landed.'), false;
        st.busy = true; it.lock = true; await K.tween(it, [TX, TOP - 10], 200); tone('clink');
        const t0 = performance.now(), sway = Math.random() * 6;
        await new Promise(res => { const f = t => { const s = (t - t0) / 1000, k = Math.min(1, s / it.T); it.place(TX + Math.sin(s * 3 + sway) * 10, TOP - 10 + (BOT - 54 - TOP + 10) * k); timer.textContent = Math.min(s, it.T).toFixed(2) + ' s'; if (k < 1) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); });
        tone('drip'); it.res = it.T; rowC(it); timer.textContent = it.T.toFixed(2) + ' s';
        api.say(`The ${it.nm} parachute took ${it.T.toFixed(2)} s to fall.`);
        await api.wait(400); it.lock = false; await it.back(); st.busy = false;
        if (!api.is('chute') && CH.every(c => c.res != null)) api.done('chute', 'The bigger the parachute, the more air resistance, and the slower it falls.');
        return true; } });
      function hint(mid) {
        if (mid === 'earth' || (mid === 'moon' && st.where === 'moon')) { const m = MASS.find(x => x.res[st.where] == null && x !== st.hung) || MASS[0]; return { from: [m.x + 10, m.y + 10], to: [MX, 360], say: `Hang the ${m.g0} g mass on the hook.` }; }
        if (mid === 'moon') return { from: [405, 38], say: 'Press Moon.' };
        const c = CH.find(x => x.res == null); return { from: [c.x, c.y], to: [TX, TOP], say: `Drag the ${c.nm} parachute to the release hook.` };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. You will measure weight with a newton meter, on Earth and on the Moon, and then test parachutes.'); await cue(0, 4000);
        await say('Goal one. Hang each mass on the hook. Weight is a force, measured in newtons.'); for (const m of MASS) { await a.hand([m.x + 10, m.y + 10], [MX, 360]); await hookT.take(m); await api.wait(300); } await cue(1, 600);
        await say('Goal two. Press Moon, and weigh the masses again. The mass stays the same, but the weight is much smaller.'); await a.hand([405, 38]); await go('moon'); st.hung.back(); await api.wait(300); await hookT.take(MASS[1]); await cue(2, 1000);
        await say('Goal three. Drop each parachute from the top of the tower. The bigger parachute falls more slowly, because of air resistance.'); await a.hand([CH[0].x, CH[0].y], [TX, TOP]); await dropT.take(CH[0]); await dropT.take(CH[2]); await cue(3, 1000);
      }
      async function auto() {   // tests only: reach every goal
        for (const m of MASS) await hookT.take(m);
        await go('moon'); await hookT.take(MASS[0]); await hookT.take(MASS[1]);
        for (const c of CH) await dropT.take(c);
      }
      const report = () => [`On Earth, 500 g weighs ${(4.9).toFixed(1)} N. On the Moon, the same mass weighs only ${(0.8).toFixed(1)} N.`, 'Mass (in grams or kilograms) stays the same everywhere. Weight is the pull of gravity, so it changes from place to place.', 'A bigger parachute has more air resistance, so it falls more slowly.'];
      return { hint, demo, auto, report };
    }
  });
})();
