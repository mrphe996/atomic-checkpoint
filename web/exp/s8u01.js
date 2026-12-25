/* Stage 8 · Unit 1 · Diet and growth – unit experiment: food tests for starch and sugar */
(function () {
  const { tone, dragKit, safety, sbutton, notebook } = CamExp.kit;
  CamExp.add('stage8-unit01', {
    title: 'Testing foods for starch and sugar',
    aim: 'Use iodine solution to test four foods for starch, and Benedict’s solution with a hot water bath to test them for sugar.',
    goal: 'test foods for starch and sugar, and read the colour changes.',
    video: 'media/xp/s8u01-guide.mp4', poster: 'media/xp/s8u01-guide.jpg',
    brief: {
      task: 'Which nutrients are in bread, potato, apple and a glucose drink? Iodine turns blue-black if there is starch. Benedict’s solution turns orange-red when heated if there is sugar.',
      todo: ['Put on the safety goggles – Benedict’s test uses a hot water bath.', 'Drop iodine onto each food on the spotting tile.', 'Add Benedict’s solution to each test tube, then heat them all in the water bath.'],
      nottodo: ['Taste the foods – never eat anything in a lab.', 'Remember the colours – the key is on the screen.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: you will heat chemicals. Protect your eyes first.',
    missions: [
      { id: 'safe', short: 'Work safely', t: 'Get ready to work safely', how: 'Drag the safety goggles onto the scientist’s eyes.' },
      { id: 'starch', short: 'Test for starch', t: 'Test all four foods for starch', how: 'Drag the iodine dropper onto each food on the spotting tile. Blue-black means starch.' },
      { id: 'sugar', short: 'Test for sugar', t: 'Test all four foods for sugar', how: 'Drag the Benedict’s dropper onto each test tube. Then press the water bath button. Orange-red means sugar.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Lab bench: a scientist, a spotting tile with four foods, iodine, four test tubes of food solution, Benedict’s solution and a hot water bath' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api), safe = safety(svg, K, api);
      const nb = notebook(api, 'Results', ['Food', 'Iodine test', 'Benedict’s test']);
      const F = [
        { n: 'bread', starch: true, sugar: false, col: '#E9C58A' }, { n: 'potato', starch: true, sugar: false, col: '#F3E3B5' },
        { n: 'apple', starch: false, sugar: true, col: '#F6F0C8' }, { n: 'glucose drink', starch: false, sugar: true, col: '#FDFBF2' }
      ];
      const row = f => nb.row(f.n, [f.n, f.io == null ? null : f.io ? 'blue-black: starch' : 'orange-brown: no starch', f.be == null ? null : f.be ? 'orange-red: sugar' : 'stays blue: no sugar']);
      F.forEach(row);
      // spotting tile
      add(S('rect', { x: 280, y: 90, width: 440, height: 110, rx: 14, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { x: 500, y: 80, 'text-anchor': 'middle', class: 'xp-sm2' }, 'spotting tile'));
      F.forEach((f, i) => { f.x = 335 + i * 110; add(S('circle', { cx: f.x, cy: 140, r: 34, fill: '#EEF2F6', stroke: '#9AA6B8', 'stroke-width': 2 })); f.spot = add(S('circle', { cx: f.x, cy: 140, r: 22, fill: f.col, stroke: '#B88A3E' })); add(S('text', { x: f.x, y: 216, 'text-anchor': 'middle', class: 'xp-sm2' }, f.n)); });
      const bath = add(S('g', { opacity: .35 }, S('rect', { x: 290, y: 300, width: 430, height: 130, rx: 10, fill: '#BFE3F7', opacity: .6 }))); add(S('text', { x: 400, y: 470, 'text-anchor': 'middle', class: 'xp-sm2' }, 'water bath 80 °C'));
      // rack of test tubes
      add(S('rect', { x: 290, y: 390, width: 430, height: 16, rx: 4, fill: '#B88552', stroke: '#7A5230', 'stroke-width': 2 }));
      F.forEach((f, i) => { f.liq = add(S('path', { d: `M${f.x - 14} 350v48a14 14 0 0 0 28 0v-48z`, fill: f.col })); add(S('path', { d: `M${f.x - 16} 290v108a16 16 0 0 0 32 0v-108`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { x: f.x, y: 440, 'text-anchor': 'middle', class: 'xp-sm2' }, f.n)); });
      const steam = add(S('g', { opacity: 0 }, ...[340, 500, 660].map((x, k) => S('path', { d: `M${x} 290q-8 -16 0 -32t0 -32`, fill: 'none', stroke: '#C9D3E0', 'stroke-width': 4, class: 'xp-steam', style: `animation-delay:${k * .3}s` }))));
      // droppers
      const dropper = (fill, label, home) => K.item(add(S('g', {}, S('rect', { x: -7, y: -60, width: 14, height: 46, rx: 4, fill, stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M-7 -14l7 14l7 -14z', fill, stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: -9, y: -78, width: 18, height: 20, rx: 6, fill: '#2F3B57' }))), { label, kind: label, home });
      const iod = dropper('#B5651D', 'iodine', [800, 170]); add(S('text', { x: 800, y: 190, 'text-anchor': 'middle', class: 'xp-sm2' }, 'iodine'));
      const ben = dropper('#3F7FD0', 'Benedict’s', [800, 370]); add(S('text', { x: 800, y: 390, 'text-anchor': 'middle', class: 'xp-sm2' }, 'Benedict’s'));
      const st = { heated: false };
      const tileT = K.target(null, [280, 90, 440, 130], { label: 'the spotting tile', accept: it => it.kind === 'iodine' || it.kind === 'Benedict’s', at: () => F.map(f => [f.n + ' on the tile', [f.x - 55, 90, 110, 130]]), take: async it => {
        if (!safe.safe()) return false;
        if (it.kind !== 'iodine') return api.slip('Benedict’s goes in the test tubes, because they need heating.'), false;
        const f = F.reduce((a, b) => Math.abs(b.x - it.x) < Math.abs(a.x - it.x) ? b : a);
        if (f.io != null) return api.slip(`You already tested the ${f.n}.`), false;
        await K.tween(it, [f.x, 112], 200); tone('drip'); f.io = f.starch; f.spot.setAttribute('fill', f.starch ? '#1F2A44' : '#C98A2A'); row(f);
        api.say(f.starch ? `Blue-black! The ${f.n} contains starch.` : `It stays orange-brown: no starch in the ${f.n}.`, f.starch ? 'ok' : '');
        if (F.every(x => x.io != null)) api.done('starch', 'Bread and potato contain starch. Now test for sugar.');
        return false; } });
      const tubeT = K.target(null, [280, 230, 440, 200], { label: 'the test tubes', accept: it => it.kind === 'iodine' || it.kind === 'Benedict’s', at: () => F.map(f => [f.n + ' tube', [f.x - 55, 230, 110, 200]]), take: async it => {
        if (!safe.safe()) return false;
        if (it.kind !== 'Benedict’s') return api.slip('Use the iodine on the spotting tile. The tubes are for Benedict’s test.'), false;
        if (st.heated) return api.slip('These tubes are done. Press Start again to repeat the test.'), false;
        const f = F.reduce((a, b) => Math.abs(b.x - it.x) < Math.abs(a.x - it.x) ? b : a);
        if (f.ben) return api.slip(`The ${f.n} tube already has Benedict’s solution.`), false;
        await K.tween(it, [f.x, 270], 200); tone('drip'); f.ben = true; f.liq.setAttribute('fill', '#5B8FDB');
        api.say(F.every(x => x.ben) ? 'All four tubes are blue. Now heat them in the water bath.' : `Benedict’s added to the ${f.n}. It is blue – it only changes when heated.`);
        return false; } });
      sbutton(svg, 520, 466, 200, 'Heat in water bath', () => heat(), api, { h: 40 });
      async function heat() {
        if (!safe.safe()) return;
        if (!F.every(x => x.ben)) return api.slip('Add Benedict’s solution to all four tubes first.');
        if (st.heated) return;
        st.heated = true; bath.setAttribute('opacity', 1); steam.setAttribute('opacity', 1); tone('pour'); api.say('Heating… watch the colours.');
        await api.wait(api.demoing ? 1200 : 2000);
        F.forEach(f => { f.be = f.sugar; f.liq.setAttribute('fill', f.sugar ? '#D9572B' : '#5B8FDB'); row(f); }); tone('clink');
        api.done('sugar', 'Apple and the glucose drink contain sugar – they turned orange-red.');
      }
      function hint(mid) {
        if (mid === 'safe') return safe.hint;
        if (mid === 'starch') { const f = F.find(x => x.io == null); return { from: [iod.x, iod.y - 40], to: [f.x, 120], say: `Drag the iodine onto the ${f.n}.` }; }
        const f = F.find(x => !x.ben); return f ? { from: [ben.x, ben.y - 40], to: [f.x, 280], say: `Drag the Benedict’s dropper onto the ${f.n} tube.` } : { from: [620, 486], say: 'Press the water bath button.' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. You will test four foods for starch and for sugar.'); await cue(0, 3000);
        await say('This test uses a hot water bath, so first drag the safety goggles onto the scientist.'); await safe.demo(a); await cue(1, 600);
        await say('Goal two. Drop iodine onto each food. If it turns blue-black, the food contains starch.'); for (const f of F) { if (f === F[0]) await a.hand([iod.x, iod.y - 40], [f.x, 120]); iod.place(f.x, 120); await tileT.take(iod); await api.wait(350); } iod.back(); await cue(2, 800);
        await say('Goal three. Add Benedict’s solution to each tube, then heat them in the water bath. Orange-red means sugar.'); for (const f of F) { if (f === F[0]) await a.hand([ben.x, ben.y - 40], [f.x, 280]); ben.place(f.x, 280); await tubeT.take(ben); await api.wait(250); } ben.back(); await a.hand([620, 486]); await heat(); await cue(3, 1500);
      }
      async function auto() {   // tests only: reach every goal
        await safe.demo({ hand: async () => { } });
        for (const f of F) { iod.place(f.x, 120); await tileT.take(iod); }
        for (const f of F) { ben.place(f.x, 280); await tubeT.take(ben); }
        await heat();
      }
      const report = () => ['Iodine turns blue-black with starch: bread and potato contain starch.', 'Benedict’s solution turns orange-red when heated with sugar: apple and glucose contain sugar.', 'Carbohydrates include starch and sugars – they give us energy.'];
      return { hint, demo, auto, report };
    }
  });
})();
