/* Stage 7 · Unit 13 · The Earth – unit experiment: a solar still models the water cycle */
(function () {
  const { tone, dragKit, slider, notebook } = CamExp.kit;
  CamExp.add('stage7-unit13', {
    title: 'Fresh water from the sun',
    aim: 'Build a solar still, a model of the water cycle, and use it to get fresh water from salty water.',
    goal: 'model evaporation and condensation, and collect fresh water.',
    video: 'media/xp/s7u13-guide.mp4', poster: 'media/xp/s7u13-guide.jpg',
    brief: {
      task: 'The bowl holds salty water, like the sea. Build a solar still: an empty cup in the middle, cling film over the top, and a pebble on the film above the cup. Let the sun shine on it, then test the water you collect.',
      todo: ['Drag the cup into the middle of the bowl, then the cling film over the bowl, then the pebble onto the film.', 'Move the sunshine slider to let the hours pass.', 'Test the water in the bowl and in the cup with the salt meter.'],
      nottodo: ['Taste the water – never taste anything in a lab.', 'Work out how much water evaporated.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: build the solar still. What goes in first?',
    missions: [
      { id: 'build', short: 'Build the still', t: 'Build the solar still', how: 'Drag the cup into the middle of the bowl, the cling film over the top, then the pebble onto the film.' },
      { id: 'sun', short: 'Let the sun shine', t: 'Collect water in the cup', how: 'Drag the sunshine slider. Watch water evaporate, condense on the film and drip into the cup.' },
      { id: 'test', short: 'Test the water', t: 'Test both waters for salt', how: 'Drag the salt meter into the bowl water, then into the cup.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A bowl of salty water, a cup, cling film, a pebble, the sun, a sunshine slider and a salt meter' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Water', 'Salt meter', 'So it is…']);
      const st = { cup: false, film: false, pebble: false, hours: 0, got: 0, tested: {} };
      const sunG = add(S('g', { opacity: .35 }, S('circle', { cx: 110, cy: 90, r: 40, fill: '#FFD84D', stroke: '#F2A541', 'stroke-width': 4 }), ...Array.from({ length: 8 }, (_, k) => { const a = k * Math.PI / 4; return S('path', { d: `M${110 + Math.cos(a) * 52} ${90 + Math.sin(a) * 52}l${Math.cos(a) * 18} ${Math.sin(a) * 18}`, stroke: '#F2A541', 'stroke-width': 5, 'stroke-linecap': 'round' }); })));
      // the bowl: cross-section, rim at y=250
      const CX = 480, RIM = 250, BOT = 470;
      const sea = add(S('path', { d: '', fill: '#9CC9EC', opacity: .9 }));
      add(S('path', { d: `M${CX - 220} ${RIM}q10 ${BOT - RIM} 110 ${BOT - RIM}h220q100 0 110 ${-(BOT - RIM)}`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 5 }), S('text', { x: CX + 230, y: 470, class: 'xp-sm2' }, 'salty water'));
      const level = () => 360 + st.hours * 4;
      const drawSea = () => { const y = level(), k = (y - RIM) / (BOT - RIM), half = 220 - 110 * Math.pow(k, 1.6); sea.setAttribute('d', `M${CX - half} ${y}H${CX + half}Q${CX + 160} ${BOT} ${CX + 110} ${BOT}H${CX - 110}Q${CX - 160} ${BOT} ${CX - half} ${y}z`); };
      drawSea();
      const steam = add(S('g', { opacity: 0 }, ...[-150, -90, 90, 150].map((dx, k) => S('path', { d: `M${CX + dx} 350q-8 -20 0 -40t0 -40`, fill: 'none', stroke: '#9CC9EC', 'stroke-width': 3, 'stroke-dasharray': '4 6', class: 'xp-steam', style: `animation-delay:${k * .3}s` }))));
      const evapTxt = add(S('text', { x: CX - 190, y: 300, class: 'xp-sm2', opacity: 0 }, 'evaporation ↑'));
      // the parts
      const cupG = S('g', {}, S('path', { d: 'M-30 -60l6 70h48l6 -70', fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }));
      const cupWater = S('rect', { x: -24, y: 10, width: 48, height: 0, fill: '#3B9BE0', opacity: .8 }); cupG.append(cupWater);
      const cup = K.item(add(cupG), { label: 'empty cup', kind: 'cup', home: [110, 450] });
      add(S('text', { x: 110, y: 480, 'text-anchor': 'middle', class: 'xp-sm2' }, 'cup'));
      const film = K.item(add(S('g', {}, S('rect', { x: -26, y: -16, width: 52, height: 32, rx: 6, fill: '#E6F3FB', stroke: '#7FB2D9', 'stroke-width': 2 }), S('circle', { r: 8, fill: '#fff', stroke: '#7FB2D9' }))), { label: 'cling film', kind: 'film', home: [110, 340] });
      add(S('text', { x: 110, y: 372, 'text-anchor': 'middle', class: 'xp-sm2' }, 'cling film'));
      const filmLine = add(S('path', { d: '', fill: 'none', stroke: '#7FB2D9', 'stroke-width': 3, opacity: 0 }));
      const drops = add(S('g'));
      const pebble = K.item(add(S('g', {}, S('ellipse', { rx: 18, ry: 12, fill: '#8A8F98', stroke: '#2F3B57', 'stroke-width': 2 }))), { label: 'pebble', kind: 'pebble', home: [110, 230] });
      add(S('text', { x: 110, y: 258, 'text-anchor': 'middle', class: 'xp-sm2' }, 'pebble'));
      const meter = K.item(add(S('g', {}, S('rect', { x: -22, y: -70, width: 44, height: 50, rx: 8, fill: '#1F2633' }), S('path', { d: 'M0 -20v60', stroke: '#8A94A6', 'stroke-width': 6 }))), { label: 'salt meter', kind: 'meter', home: [860, 440] });
      const mTxt = add(S('text', { x: 860, y: 386, 'text-anchor': 'middle', style: 'font:700 13px monospace;fill:#7CF29C' }, '--'));
      add(S('text', { x: 860, y: 500, 'text-anchor': 'middle', class: 'xp-sm2' }, 'salt meter'));
      const sag = () => st.pebble ? 300 : 254;
      const drawFilm = () => { filmLine.setAttribute('opacity', st.film ? 1 : 0); filmLine.setAttribute('d', `M${CX - 236} ${RIM - 4}L${CX} ${sag()}L${CX + 236} ${RIM - 4}`); };
      const bowlT = K.target(null, [CX - 240, 200, 480, 280], { label: 'the bowl', accept: it => ['cup', 'film', 'pebble', 'meter'].includes(it.kind), at: it => it.kind === 'meter' && st.cup && [['the bowl, left of the cup', [CX - 220, 300, 160, 170]], ['the cup', [CX - 38, 330, 76, 88]], ['the bowl, right of the cup', [CX + 60, 300, 160, 170]]], take: async it => {
        if (it.kind === 'meter') return testAt(it, it.y < 420 && st.cup && Math.abs(it.x - CX) < 40 ? 'cup' : 'bowl');
        if (api.is('build')) return false;
        if (it.kind === 'cup') { if (st.cup) return false; await K.tween(it, [CX, 410], 220); it.lock = true; st.cup = true; tone('clink'); api.say('The cup stands in the middle of the salty water. Now cover the bowl.'); return true; }
        if (it.kind === 'film') { if (!st.cup) return api.slip('Put the cup in first – it will be hard to get it under the film later.'), false; it.g.style.display = 'none'; st.film = true; drawFilm(); tone('clink'); api.say('The bowl is sealed with cling film. Now add the pebble.'); return true; }
        if (!st.film) return api.slip('The pebble goes on top of the cling film. Cover the bowl first.'), false;
        if (Math.abs(it.x - CX) > 50) return api.slip('Put the pebble right above the cup, so the drops run down to it.'), false;
        await K.tween(it, [CX, sag() - 2], 200); st.pebble = true; drawFilm(); await K.tween(it, [CX, sag() - 10], 200); it.lock = true; tone('clink');
        api.done('build', 'The film dips down to a low point right above the cup. Now let the sun shine.'); return true;
      } });
      const sunS = slider(svg, 220, 90, 260, 0, 8, 1, 0, v => setSun(v), api, { title: 'hours of sunshine', label: 'hours of sunshine', unit: ' h' });
      function setSun(v) {
        if (!api.is('build')) { sunS.set(0, true); return api.slip('Build the solar still first.'); }
        if (v < st.hours) { sunS.set(st.hours, true); return; }
        st.hours = v; sunG.setAttribute('opacity', .35 + v * .08); drawSea(); steam.setAttribute('opacity', v ? .9 : 0); evapTxt.setAttribute('opacity', v ? 1 : 0);
        drops.innerHTML = '';
        const n = Math.min(14, v * 2);
        for (let k = 0; k < n; k++) { const t = (k + .5) / 14, side = k % 2 ? 1 : -1, x = CX + side * (236 - 220 * t), y = RIM - 4 + (sag() - RIM + 4) * (1 - Math.abs(x - CX) / 236) + 7; drops.append(S('circle', { cx: x, cy: y, r: 4, fill: '#7FC4F2' })); }
        if (v >= 2) drops.append(S('text', { x: CX + 120, y: 236, class: 'xp-sm2' }, 'condensation'), S('circle', { cx: CX, cy: sag() + 18, r: 5, fill: '#7FC4F2', class: 'xp-drip' }));
        st.got = Math.max(0, v - 1) * 6; cupWater.setAttribute('y', 10 - st.got); cupWater.setAttribute('height', st.got); tone('drip');
        api.say(v ? `${v} hour${v > 1 ? 's' : ''} of sunshine. ${v >= 2 ? 'Water evaporates, condenses on the cool film, runs to the low point and drips into the cup.' : 'The water is warming up.'}` : '');
        if (v >= 6 && !api.is('sun')) api.done('sun', 'There is water in the cup! Now test it.');
      }
      async function testAt(it, where) {
        if (!api.is('sun')) return api.slip('Let the sun shine first, so there is water in the cup to test.'), false;
        await K.tween(it, where === 'cup' ? [CX, 380] : [CX + 150, 400], 200); tone('clink');
        const salty = where === 'bowl'; mTxt.textContent = salty ? '35 g/L' : '0 g/L';
        st.tested[where] = true; nb.row(where, [where === 'bowl' ? 'Water left in the bowl' : 'Water in the cup', salty ? '35 g of salt per litre' : '0 g of salt per litre', salty ? 'salty (even saltier now)' : 'fresh water']);
        api.say(salty ? 'The water in the bowl is salty. The salt stayed behind.' : 'The water in the cup has no salt in it – it is fresh water!', 'ok');
        if (st.tested.bowl && st.tested.cup) api.done('test', 'Only the water evaporated – the salt was left behind. This is how rain is fresh, even though it comes from the salty sea.');
        setTimeout(() => { it.back(); mTxt.textContent = '--'; }, 1500);
        return true;
      }
      function hint(mid) {
        if (mid === 'build') { const it = !st.cup ? cup : !st.film ? film : pebble; return { from: [it.x, it.y], to: it === cup ? [CX, 410] : it === film ? [CX, 260] : [CX, 290], say: `Drag the ${it.label} ${it === cup ? 'into the middle of the bowl' : it === film ? 'over the bowl' : 'onto the film, right above the cup'}.` }; }
        if (mid === 'sun') return { from: sunS.knobXY(), to: sunS.xyOf(8), say: 'Drag the sunshine slider to the right.' };
        return st.tested.bowl ? { from: [meter.x, meter.y], to: [CX, 380], say: 'Now test the water in the cup.' } : { from: [meter.x, meter.y], to: [CX + 150, 400], say: 'Dip the salt meter into the bowl water.' };
      }
      async function setup(hand) {
        if (hand) await hand([cup.x, cup.y], [CX, 410]); await bowlT.take(cup);
        if (hand) await hand([film.x, film.y], [CX, 260]); film.place(CX, 260); await bowlT.take(film);
        if (hand) await hand([pebble.x, pebble.y], [CX, 290]); pebble.place(CX, 290); await bowlT.take(pebble);
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. You will build a solar still: a small model of the water cycle that makes fresh water from salty water.'); await cue(0, 4500);
        await say('Goal one. Put the empty cup in the middle of the bowl. Cover the bowl with cling film, and put a pebble on the film, right above the cup.'); await setup(a.hand); await cue(1, 800);
        await say('Goal two. Let the sun shine. Water evaporates, condenses on the cool film, runs down to the low point, and drips into the cup.'); await a.hand(sunS.knobXY(), sunS.xyOf(8)); for (let h = 1; h <= 8; h++) { sunS.set(h); await api.wait(450); } await cue(2, 800);
        await say('Goal three. Test both waters with the salt meter. The salt stays behind in the bowl.'); await a.hand([meter.x, meter.y], [CX, 380]); meter.place(CX, 380); await bowlT.take(meter); await cue(3, 2000);
      }
      async function auto() {   // tests only: reach every goal
        await setup(); sunS.set(8);
        meter.place(CX + 150, 440); await bowlT.take(meter); meter.place(CX, 380); await bowlT.take(meter);
      }
      const report = () => ['The sun’s energy made water evaporate. The water vapour condensed on the cool cling film and dripped into the cup.', 'The salt cannot evaporate, so it stayed in the bowl. The water in the cup was fresh.', 'This is the water cycle: the sun evaporates sea water, it condenses into clouds, and falls as fresh rain.'];
      return { hint, demo, auto, report };
    }
  });
})();
