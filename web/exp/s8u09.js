/* Stage 8 · Unit 9 · Pressure and diffusion – unit experiment: pressure on clay, water jets, and diffusion */
(function () {
  const { tone, dragKit, notebook, press } = CamExp.kit;
  CamExp.add('stage8-unit09', {
    title: 'Pressure and particles',
    aim: 'See how area changes pressure on clay, how pressure in water grows with depth, and how temperature changes the speed of diffusion.',
    goal: 'investigate pressure in solids and liquids, and diffusion.',
    video: 'media/xp/s8u09-guide.mp4', poster: 'media/xp/s8u09-guide.jpg',
    brief: {
      task: 'Pressure = force ÷ area. Put the same 10 N weight on objects with different areas resting on soft clay. Then open the holes in a bottle of water, and finally drop dye into cold and hot water.',
      todo: ['Drag the 10 N weight onto each of the three objects on the clay.', 'Tap each piece of tape on the bottle to open the holes.', 'Drag the dye dropper into the cold water and into the hot water.'],
      nottodo: ['Calculate the pressures – they are shown for you.', 'Measure the jets.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: put the weight on each object on the clay.',
    missions: [
      { id: 'clay', short: 'Pressure on clay', t: 'Test all three objects on the clay', how: 'Drag the 10 N weight onto each object. Compare the dents.' },
      { id: 'jets', short: 'Pressure in water', t: 'Open all three holes', how: 'Tap each piece of tape on the bottle. Compare how far the water squirts.' },
      { id: 'diff', short: 'Diffusion', t: 'Drop dye into cold and hot water', how: 'Drag the dye dropper into each beaker. Which spreads faster?' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A slab of clay with a block lying flat, a block on its end and a pin, a 10 newton weight, a bottle of water with taped holes, and beakers of cold and hot water with a dye dropper' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Test', 'Result', 'Notes']);
      // clay
      add(S('rect', { x: 20, y: 430, width: 340, height: 90, rx: 8, fill: '#D97B5A', stroke: '#9A4A30', 'stroke-width': 2 }), S('text', { x: 190, y: 510, 'text-anchor': 'middle', class: 'xp-sm2', style: 'fill:#fff!important' }, 'soft clay'));
      const O = [
        { n: 'block lying flat', a: 20, x: 80, w: 80, h: 24, dent: 4 }, { n: 'block on its end', a: 5, x: 200, w: 24, h: 80, dent: 14 }, { n: 'drawing pin', a: .01, x: 300, w: 4, h: 30, dent: 30, pin: true }
      ];
      O.forEach(o => { o.g = add(S('g', { transform: `translate(${o.x} 430)` }, o.pin ? S('g', {}, S('path', { d: 'M0 0v-30', stroke: '#5B6577', 'stroke-width': 3 }), S('rect', { x: -14, y: -36, width: 28, height: 8, rx: 3, fill: '#E2231A' })) : S('rect', { x: -o.w / 2, y: -o.h, width: o.w, height: o.h, fill: '#8C5A2E', stroke: '#2F3B57', 'stroke-width': 2 }))); o.top = o.pin ? 36 : o.h; add(S('text', { x: o.x, y: 422 - o.top - 46, 'text-anchor': 'middle', class: 'xp-sm2' }, o.n)); });
      const weight = K.item(add(S('g', {}, S('rect', { x: -22, y: -40, width: 44, height: 40, rx: 4, fill: '#5B6577', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: -15, 'text-anchor': 'middle', style: 'font:700 13px system-ui;fill:#fff' }, '10 N'))), { label: '10 N weight', kind: 'weight', home: [190, 120] });
      const clayT = K.target(null, [20, 220, 340, 230], { label: 'the objects on the clay', accept: it => it.kind === 'weight', at: () => [[20, 120], [140, 110], [250, 110]].map(([x, w], i) => [O[i].n, [x, 220, w, 230]]), take: async it => {
        const o = O.reduce((a, b) => Math.abs(b.x - it.x) < Math.abs(a.x - it.x) ? b : a);
        if (o.done) return api.slip(`You already tested the ${o.n}. Try another one.`), false;
        await K.tween(it, [o.x, 430 - o.top], 200); tone('drip');
        for (let k = 1; k <= 10; k++) { o.g.setAttribute('transform', `translate(${o.x} ${430 + o.dent * k / 10})`); it.place(o.x, 430 - o.top + o.dent * k / 10); await api.wait(40); }
        o.done = true; const p = 10 / o.a;
        nb.row(o.n, [o.n + ', 10 N', `pressure = 10 N ÷ ${o.a} cm² = ${p >= 100 ? Math.round(p) : p} N/cm²`, o.pin ? 'goes deep into the clay' : o.dent > 10 ? 'deep dent' : 'shallow dent']);
        api.say(o.pin ? 'The tiny point of the pin gives a huge pressure – it sinks right in.' : `Area ${o.a} cm²: pressure ${p} N/cm².`, 'ok');
        await api.wait(300); it.back();
        if (O.every(x => x.done)) api.done('clay', 'Same force, smaller area, bigger pressure.');
        return true; } });
      // bottle with three holes
      const BX = 420, H = [{ y: 220, d: 1 }, { y: 300, d: 2 }, { y: 380, d: 3 }];
      add(S('rect', { x: BX - 50, y: 140, width: 100, height: 300, rx: 12, fill: '#DDEFFA', stroke: '#2F3B57', 'stroke-width': 3 }), S('rect', { x: BX - 46, y: 170, width: 92, height: 266, fill: '#9CC9EC', opacity: .8 }), S('rect', { x: BX - 18, y: 120, width: 36, height: 22, fill: '#2F3B57' }), S('text', { x: BX, y: 462, 'text-anchor': 'middle', class: 'xp-sm2' }, 'tap the tape'));
      H.forEach((h, i) => {
        h.jet = add(S('path', { d: `M${BX + 50} ${h.y}q${20 + h.d * 25} 0 ${30 + h.d * 45} ${510 - h.y}`, fill: 'none', stroke: '#3B9BE0', 'stroke-width': 5, opacity: 0, 'stroke-dasharray': '10 6', class: 'xp-flow' }));
        h.tape = add(S('g', { style: 'cursor:pointer' }, S('rect', { x: BX + 22, y: h.y - 32, width: 80, height: 64, fill: '#fff', 'fill-opacity': 0 }), S('rect', { x: BX + 40, y: h.y - 9, width: 34, height: 18, rx: 3, fill: '#F2D43D', stroke: '#B59A1C' })));   // the see-through part is room for a finger
        press(h.tape, `tape on hole ${h.d}`, () => { if (!api.demoing) open(h); });
      });
      function open(h) {
        if (h.open) return; h.open = true; h.tape.setAttribute('opacity', 0); h.jet.setAttribute('opacity', 1); tone('pour');
        nb.row('hole' + h.d, [`hole ${h.d} (${['top', 'middle', 'bottom'][h.d - 1]})`, `squirts ${['a short way', 'further', 'furthest'][h.d - 1]}`, 'deeper water, more pressure']);
        if (H.every(x => x.open)) api.done('jets', 'The deeper the hole, the further the jet: pressure in a liquid increases with depth.');
        else api.say(`Hole ${h.d} is open.`);
      }
      // diffusion
      const BK = [{ x: 730, t: 'cold water (10 °C)', speed: 1 }, { x: 880, t: 'hot water (70 °C)', speed: 3.2 }];
      BK.forEach(b => { add(S('path', { d: `M${b.x - 60} 330v160h120v-160`, fill: '#EAF4FB', stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { x: b.x, y: 512, 'text-anchor': 'middle', class: 'xp-sm2' }, b.t)); b.cloud = add(S('circle', { cx: b.x, cy: 470, r: 4, fill: '#8C4F8A', opacity: .7 })); });
      add(S('g', {}, ...[0, 1].map(k => S('path', { d: `M${870 + k * 20} 320q-8 -14 0 -28t0 -28`, fill: 'none', stroke: '#C9D3E0', 'stroke-width': 3, class: 'xp-steam' }))));
      const dye = K.item(add(S('g', {}, S('rect', { x: -7, y: -60, width: 14, height: 46, rx: 4, fill: '#C79BD0', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M-7 -14l7 14l7 -14z', fill: '#C79BD0', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: -9, y: -78, width: 18, height: 20, rx: 6, fill: '#2F3B57' }))), { label: 'purple dye dropper', kind: 'dye', home: [805, 200] });
      add(S('text', { x: 805, y: 222, 'text-anchor': 'middle', class: 'xp-sm2' }, 'dye'));
      const dyeT = BK.map(b => K.target(null, [b.x - 70, 250, 140, 250], { label: 'the ' + b.t, accept: it => it.kind === 'dye', take: async it => {
        if (b.done) return false;
        await K.tween(it, [b.x, 320], 200); tone('drip'); b.done = true;
        (async () => { for (let k = 1; k <= 40; k++) { const r = Math.min(58, 4 + k * .45 * b.speed); b.cloud.setAttribute('r', r); b.cloud.setAttribute('cy', Math.max(400, 470 - r * .4)); b.cloud.setAttribute('opacity', Math.max(.25, .7 - r / 150)); await api.wait(api.demoing ? 60 : 120); } })();
        nb.row(b.t, ['dye in ' + b.t, b.speed > 1 ? 'spreads quickly' : 'spreads slowly', 'particles move faster when hotter']);
        await api.wait(300); it.back();
        if (BK.every(x => x.done)) api.done('diff', 'The dye spreads by diffusion. In hot water the particles move faster, so it spreads faster.');
        else api.say(b.speed > 1 ? 'Look how fast it spreads in hot water.' : 'In cold water the dye spreads slowly.');
        return true; } }));
      function hint(mid) {
        if (mid === 'clay') { const o = O.find(x => !x.done); return { from: [weight.x, weight.y - 20], to: [o.x, 430 - o.top - 10], say: `Drag the weight onto the ${o.n}.` }; }
        if (mid === 'jets') { const h = H.find(x => !x.open); return { from: [BX + 57, h.y], say: 'Tap the yellow tape to open this hole.' }; }
        const b = BK.find(x => !x.done); return { from: [dye.x, dye.y - 40], to: [b.x, 330], say: `Drag the dye into the ${b.t}.` };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Three quick investigations: pressure on clay, pressure in water, and diffusion.'); await cue(0, 3800);
        await say('Goal one. Put the same ten newton weight on each object. The smaller the area, the bigger the pressure, and the deeper the dent.'); for (const [i, o] of O.entries()) { if (!i) await a.hand([weight.x, weight.y - 20], [o.x, 430 - o.top - 10]); weight.place(o.x, 300); await clayT.take(weight); } await cue(1, 600);
        await say('Goal two. Tap the tape to open each hole. The deeper the hole, the further the water squirts.'); for (const h of H) { await a.hand([BX + 57, h.y]); open(h); await api.wait(300); } await cue(2, 600);
        await say('Goal three. Drop dye into cold water and into hot water. The particles move faster in hot water, so the dye spreads faster.'); for (const b of BK) { await a.hand([dye.x, dye.y - 40], [b.x, 330]); await dyeT[BK.indexOf(b)].take(dye); } await cue(3, 2500);
      }
      async function auto() {   // tests only: reach every goal
        for (const o of O) { weight.place(o.x, 300); await clayT.take(weight); }
        H.forEach(open); for (const t of dyeT) await t.take(dye);
      }
      const report = () => ['Pressure = force ÷ area. The same 10 N on a smaller area gives a bigger pressure: the pin sinks in.', 'Pressure in a liquid increases with depth, so the bottom jet goes furthest.', 'Diffusion is the spreading of particles. It is faster when particles move faster – at a higher temperature.'];
      return { hint, demo, auto, report };
    }
  });
})();
