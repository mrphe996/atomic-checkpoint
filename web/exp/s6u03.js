/* Stage 6 · Unit 3 · Rocks, the rock cycle and soil – unit experiment: test rocks, then test how soils drain */
(function () {
  const { tone, dragKit, notebook } = CamExp.kit;
  CamExp.add('stage6-unit03', {
    title: 'Rock and soil detective',
    aim: 'Test four rocks for hardness with a nail and for permeability with drops of water, then find out which soil lets water drain through fastest.',
    goal: 'test rocks for hardness and permeability, and compare how soils drain.',
    video: 'media/xp/s6u03-guide.mp4', poster: 'media/xp/s6u03-guide.jpg',
    brief: {
      task: 'Rocks are different. Some are soft enough to scratch. Some soak up water (permeable). Test four rocks, then pour water through three soils.',
      todo: ['Drag the nail onto each rock to try to scratch it.', 'Drag the dropper onto each rock to see if it soaks up water.', 'Drag the jug onto each funnel of soil.'],
      nottodo: ['Name the rocks – they are labelled.', 'Measure the water – the levels are shown.', 'Get it right first time – you can start again.']
    },
    start: 'Goal 1: can the nail scratch the rocks?',
    missions: [
      { id: 'hard', short: 'Scratch test', t: 'Scratch-test all four rocks', how: 'Drag the iron nail onto each rock.' },
      { id: 'water', short: 'Water test', t: 'Water-test all four rocks', how: 'Drag the dropper onto each rock. Does the water soak in?' },
      { id: 'soil', short: 'Soil drainage', t: 'Pour water through three soils', how: 'Drag the jug onto each funnel. Which soil lets most water through?' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Four rocks with an iron nail and a dropper, and three funnels of soil over cylinders with a jug of water' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Rock', 'Scratch test', 'Water test']);
      const R = [{ n: 'granite', col: '#B8B0A8', hard: true, perm: false }, { n: 'chalk', col: '#F4F1E8', hard: false, perm: true }, { n: 'sandstone', col: '#D9A86C', hard: false, perm: true }, { n: 'slate', col: '#5B6577', hard: true, perm: false }];
      R.forEach((r, i) => { r.x = 90 + i * 110; r.g = add(S('g', {}, S('path', { d: `M${r.x - 40} 300q-6 -40 20 -50q30 -12 54 6q20 18 6 44z`, fill: r.col, stroke: '#2F3B57', 'stroke-width': 2 }))); add(S('text', { x: r.x, y: 326, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, r.n)); });
      const row = r => nb.row(r.n, [r.n, r.s == null ? null : r.s ? 'scratches – soft' : 'no scratch – hard', r.w == null ? null : r.w ? 'soaks in – permeable' : 'stays on top – impermeable']);
      R.forEach(row);
      const nail = K.item(add(S('g', {}, S('rect', { x: -4, y: -40, width: 8, height: 60, fill: '#8A94A6', stroke: '#2F3B57' }), S('rect', { x: -10, y: -46, width: 20, height: 8, fill: '#8A94A6', stroke: '#2F3B57' }))), { label: 'iron nail', kind: 'nail', home: [120, 130] });
      add(S('text', { x: 120, y: 170, 'text-anchor': 'middle', class: 'xp-sm2' }, 'iron nail'));
      const drop = K.item(add(S('g', {}, S('rect', { x: -7, y: -50, width: 14, height: 40, rx: 4, fill: '#BFE3F7', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M-7 -10l7 12l7 -12z', fill: '#BFE3F7', stroke: '#2F3B57' }), S('rect', { x: -9, y: -66, width: 18, height: 18, rx: 6, fill: '#2F3B57' }))), { label: 'dropper of water', kind: 'drop', home: [300, 130] });
      add(S('text', { x: 300, y: 170, 'text-anchor': 'middle', class: 'xp-sm2' }, 'dropper'));
      const rockT = K.target(null, [30, 230, 440, 110], { label: 'the rocks', accept: it => it.kind === 'nail' || it.kind === 'drop', at: () => R.map(r => [r.n, [r.x - 55, 230, 110, 110]]), take: async it => {
        const r = R.reduce((a, b) => Math.abs(b.x - it.x) < Math.abs(a.x - it.x) ? b : a);
        await K.tween(it, [r.x, 255], 150);
        if (it.kind === 'nail') { if (r.s != null) return api.slip(`You already scratch-tested the ${r.n}.`), false; tone('clink'); r.s = !r.hard; if (r.s) r.g.append(S('path', { d: `M${r.x - 20} 270l40 8`, stroke: '#7A5230', 'stroke-width': 3 })); api.say(r.s ? `The nail scratches the ${r.n}: it is soft.` : `No scratch on the ${r.n}: it is hard.`); }
        else { if (r.w != null) return api.slip(`You already water-tested the ${r.n}.`), false; tone('drip'); const d = S('ellipse', { cx: r.x, cy: 262, rx: 8, ry: 5, fill: '#5AA7E0' }); r.g.append(d); r.w = r.perm; if (r.perm) setTimeout(() => d.setAttribute('opacity', .15), 700); api.say(r.w ? `The water soaks into the ${r.n}: it is permeable.` : `The water stays on top of the ${r.n}: it is impermeable.`); }
        row(r);
        if (R.every(x => x.s != null)) api.done('hard', 'Granite and slate are hard; chalk and sandstone are soft.');
        if (R.every(x => x.w != null)) api.done('water', 'Chalk and sandstone are permeable; granite and slate are not.');
        return false; } });
      // soils
      const SO = [{ n: 'sandy soil', col: '#E8C98A', out: 80 }, { n: 'loam', col: '#8C6A3E', out: 55 }, { n: 'clay soil', col: '#B5652A', out: 20 }];
      SO.forEach((s, i) => { s.x = 590 + i * 130; add(S('path', { d: `M${s.x - 45} 200h90l-38 60v30h-14v-30z`, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: `M${s.x - 38} 206h76l-28 40h-20z`, fill: s.col })); s.lvl = add(S('rect', { x: s.x - 26, y: 470, width: 52, height: 0, fill: '#9CC9EC' })); add(S('path', { d: `M${s.x - 28} 330v142h56v-142`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { x: s.x, y: 500, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, s.n)); s.t = add(S('text', { x: s.x, y: 320, 'text-anchor': 'middle', class: 'xp-sm2' }, '')); });
      const jug = K.item(add(S('g', {}, S('path', { d: 'M-24 -30h40l6 50h-52z', fill: '#BFE3F7', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M16 -20q20 4 10 24', fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }))), { label: 'jug of water', kind: 'jug', home: [720, 100] });
      add(S('text', { x: 720, y: 140, 'text-anchor': 'middle', class: 'xp-sm2' }, '100 ml of water'));
      const soilT = K.target(null, [530, 170, 400, 140], { label: 'the soils', accept: it => it.kind === 'jug', at: () => SO.map(s => [s.n, [s.x - 65, 170, 130, 140]]), take: async it => {
        const s = SO.reduce((a, b) => Math.abs(b.x - it.x) < Math.abs(a.x - it.x) ? b : a);
        if (s.done) return api.slip(`You already tested the ${s.n}.`), false;
        await K.tween(it, [s.x - 10, 180], 200); tone('pour');
        for (let k = 1; k <= 20; k++) { s.lvl.setAttribute('y', 470 - s.out * 1.6 * k / 20); s.lvl.setAttribute('height', s.out * 1.6 * k / 20); await api.wait(api.demoing ? 40 : 80); }
        s.done = true; s.t.textContent = s.out + ' ml through'; nb.row(s.n, [s.n, s.out + ' ml drained through', '']);
        if (SO.every(x => x.done)) api.done('soil', 'Sandy soil drains fastest – it has big gaps between its grains. Clay holds on to water.');
        return false; } });
      function hint(mid) {
        if (mid === 'hard') { const r = R.find(x => x.s == null); return { from: [nail.x, nail.y], to: [r.x, 260], say: `Drag the nail onto the ${r.n}.` }; }
        if (mid === 'water') { const r = R.find(x => x.w == null); return { from: [drop.x, drop.y - 30], to: [r.x, 260], say: `Drag the dropper onto the ${r.n}.` }; }
        const s = SO.find(x => !x.done); return { from: [jug.x, jug.y], to: [s.x, 210], say: `Pour the water onto the ${s.n}.` };
      }
      async function test(it, x, t, hand) { if (hand) await hand([it.x, it.y], [x, 260]); it.place(x, t === soilT ? 210 : 260); await t.take(it); it.back(); await api.wait(250); }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome, rock detective! Let us test some rocks and soils.'); await cue(0, 2800);
        await say('Goal one. Try to scratch each rock with the nail. Soft rocks scratch easily.'); for (const [i, r] of R.entries()) await test(nail, r.x, rockT, i ? null : a.hand); await cue(1, 600);
        await say('Goal two. Drop water on each rock. If it soaks in, the rock is permeable.'); for (const [i, r] of R.entries()) await test(drop, r.x, rockT, i ? null : a.hand); await cue(2, 600);
        await say('Goal three. Pour water onto each soil. Which one lets the most water through?'); await test(jug, SO[0].x, soilT, a.hand); await cue(3, 1500);
      }
      async function auto() { for (const r of R) await test(nail, r.x, rockT); for (const r of R) await test(drop, r.x, rockT); for (const s of SO) await test(jug, s.x, soilT); }   // tests only
      const report = () => ['Granite and slate are hard and impermeable. Chalk and sandstone are soft and permeable.', 'Sandy soil drains fastest, then loam, then clay.', 'Soil is made of tiny bits of rock mixed with dead plants and animals (humus).'];
      return { hint, demo, auto, report };
    }
  });
})();
