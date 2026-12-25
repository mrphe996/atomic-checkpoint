/* Stage 9 · Unit 13 · Earth and climate change – unit experiment: continental drift, plate boundaries and the carbon cycle */
(function () {
  const { tone, dragKit, sbutton } = CamExp.kit;
  CamExp.add('stage9-unit13', {
    title: 'Moving plates and the carbon cycle',
    aim: 'Fit South America to Africa to see the evidence for moving plates, make two kinds of plate boundary, and balance the carbon cycle in a town.',
    goal: 'use evidence for plate tectonics and model the carbon cycle.',
    video: 'media/xp/s9u13-guide.mp4', poster: 'media/xp/s9u13-guide.jpg',
    brief: {
      task: 'Millions of years ago the continents were joined. Fit two of them back together and look at the fossils. Then move two plates to make a ridge and mountains. Finally, stop carbon dioxide building up in the air.',
      todo: ['Drag South America until its coast fits Africa.', 'Press "Pull apart" and "Push together" to make both kinds of boundary.', 'Plant trees and switch the factory to renewable power until carbon dioxide stops rising.'],
      nottodo: ['Name every rock – the labels do it.', 'Remember dates.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: do South America and Africa fit together?',
    missions: [
      { id: 'fit', short: 'Fit the continents', t: 'Fit South America to Africa', how: 'Drag South America across the ocean until its east coast fits Africa’s west coast.' },
      { id: 'plates', short: 'Plate boundaries', t: 'Make a ridge and mountains', how: 'Press "Pull apart", then "Push together". Watch what forms.' },
      { id: 'carbon', short: 'Balance the carbon', t: 'Stop carbon dioxide rising', how: 'Drag trees onto the land and press "Renewable power" until the CO₂ arrow points down.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A map with South America and Africa, a cross-section of two plates with buttons, and a town with a factory, trees and a carbon dioxide meter' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 20, y: 20, width: 510, height: 270, rx: 12, fill: '#9CC9EC' }), S('path', { d: 'M540 20v280M20 305h920', stroke: '#C9D3E0', 'stroke-width': 2 }));
      const K = dragKit(svg, api);
      // continents: Africa fixed on the right, South America to drag
      const AF = 'M0 -90l40 -10l60 20l20 40l-10 50l-30 60l-30 50l-30 10l-10 -50l-30 -40l-20 -40l10 -40z';
      const africa = add(S('g', { transform: 'translate(400 150)' }, S('path', { d: AF, fill: '#C9A26B', stroke: '#7A5230', 'stroke-width': 2 }), S('text', { x: 20, y: 0, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'Africa'), S('rect', { x: -20, y: -16, width: 30, height: 10, rx: 4, fill: '#2E8B3E', opacity: .9 })));
      const SA = 'M-20 -90l40 0l30 40l30 40l-20 40l-40 40l-20 50l-20 -10l0 -60l-20 -50l-10 -50z';
      const fitAt = [400 - 92, 150 + 6];
      const sa = K.item(add(S('g', {}, S('path', { d: SA, fill: '#B5D99C', stroke: '#3E7B2E', 'stroke-width': 2 }), S('text', { y: 10, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'S. America'), S('rect', { x: 52, y: -16, width: 30, height: 10, rx: 4, fill: '#2E8B3E', opacity: .9 }))), { label: 'South America', kind: 'sa', home: [140, 160] });
      add(S('text', { x: 60, y: 276, class: 'xp-sm2' }, 'green band: Mesosaurus fossils'));
      const fitT = K.target(null, [200, 40, 330, 250], { label: 'the coast of Africa', accept: it => it.kind === 'sa', at: () => [['the west coast of Africa', [fitAt[0] - 31, fitAt[1] - 31, 62, 62]]], take: async it => {
        if (Math.hypot(it.x - fitAt[0], it.y - fitAt[1]) > 45) return api.slip('Move it closer – fit the bulge of South America into the curve of Africa.'), false;
        await K.tween(it, fitAt, 250); it.lock = true; tone('clink');
        api.done('fit', 'The coasts fit like a jigsaw, and the same fossils are found on both. They were once joined – the plates have moved apart.'); return true; } });
      // plates cross-section
      const PX = 740, PY = 160;
      const magma = add(S('rect', { x: 560, y: PY + 20, width: 370, height: 60, fill: '#E2702A' }));
      add(S('text', { x: 745, y: PY + 74, 'text-anchor': 'middle', style: 'font:700 12px system-ui;fill:#fff' }, 'mantle (convection currents)'));
      const plL = add(S('rect', { x: 560, y: PY - 20, width: 180, height: 40, fill: '#8A8F98', stroke: '#2F3B57', 'stroke-width': 2 })), plR = add(S('rect', { x: 740, y: PY - 20, width: 190, height: 40, fill: '#A9B4C2', stroke: '#2F3B57', 'stroke-width': 2 }));
      const feat = add(S('g')), pTxt = add(S('text', { x: PX, y: 36, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'two plates'));
      const st = { apart: false, together: false, trees: 0, green: false };
      async function plates(dir) {
        if (!api.is('fit')) return api.slip('Fit the continents first – that is the evidence that plates move.');
        feat.innerHTML = ''; tone('pour');
        for (let k = 0; k <= 20; k++) { const d = dir === 'apart' ? k * 1.5 : -k * .6; plL.setAttribute('x', 560 - d); plR.setAttribute('x', 740 + d); await api.wait(40); }
        if (dir === 'apart') { feat.append(S('path', { d: `M${PX - 30} ${PY - 20}l30 -40l30 40z`, fill: '#5B6577' }), S('path', { d: `M${PX - 8} ${PY + 20}v-40`, stroke: '#E2702A', 'stroke-width': 10 })); pTxt.textContent = 'pulling apart: magma rises – a mid-ocean ridge'; st.apart = true; }
        else { feat.append(S('path', { d: `M${PX - 70} ${PY - 20}l40 -70l30 40l30 -60l40 90z`, fill: '#7A5230' }), S('path', { d: `M${PX - 10} ${PY - 110}l10 -16l10 16z`, fill: '#fff' })); pTxt.textContent = 'pushing together: rocks fold up – mountains'; st.together = true; }
        plL.setAttribute('x', 560); plR.setAttribute('x', 740);
        if (st.apart && st.together) api.done('plates', 'Plates move apart at ridges and push together to make mountains – and earthquakes and volcanoes happen at the boundaries.');
      }
      sbutton(svg, 570, 250, 170, 'Pull apart', () => plates('apart'), api, { h: 36 }); sbutton(svg, 760, 250, 170, 'Push together', () => plates('together'), api, { h: 36 });
      // carbon cycle
      add(S('rect', { x: 20, y: 440, width: 920, height: 80, fill: '#8BAE6A' }), S('rect', { x: 0, y: 520, width: 960, height: 80, fill: '#D8C3A5' }));
      const fac = add(S('g', {}, S('rect', { x: 60, y: 380, width: 110, height: 60, fill: '#8A5A3C', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: 130, y: 330, width: 20, height: 50, fill: '#8A5A3C', stroke: '#2F3B57' })));
      const smoke = add(S('g', {}, ...[0, 1, 2].map(k => S('circle', { cx: 140 + k * 14, cy: 320 - k * 10, r: 10 + k * 3, fill: '#5B6577', opacity: .6, class: 'xp-steam', style: `animation-delay:${k * .3}s` }))));
      const panels = add(S('g', { opacity: 0 }, S('rect', { x: 0, y: 0, width: 40, height: 16, fill: '#2363AE', transform: 'translate(70 362) skewX(-15)' }), S('path', { d: 'M195 440v-50', stroke: '#5B6577', 'stroke-width': 3 }), S('g', { transform: 'translate(195 390)' }, S('g', { class: 'xp-spin' }, ...[0, 120, 240].map(r => S('path', { d: 'M0 0l3 -22l-3 -2z', fill: '#fff', stroke: '#2F3B57', transform: `rotate(${r})` }))))));
      add(S('text', { x: 115, y: 462, 'text-anchor': 'middle', class: 'xp-sm2' }, 'factory'));
      const plots = [300, 380, 460, 540, 620].map(x => ({ x, tree: false }));
      plots.forEach(p => add(S('ellipse', { cx: p.x, cy: 445, rx: 28, ry: 6, fill: '#6E8C4A' })));
      const tree = K.item(add(S('g', {}, S('rect', { x: -5, y: -10, width: 10, height: 30, fill: '#7A5230' }), S('circle', { cy: -24, r: 22, fill: '#3E7B2E' }))), { label: 'tree', kind: 'tree', home: [760, 420] });
      add(S('text', { x: 760, y: 462, 'text-anchor': 'middle', class: 'xp-sm2' }, 'trees to plant'));
      const meter = add(S('g', { transform: 'translate(880 400)' }));
      const net = () => (st.green ? 1 : 5) - st.trees;
      function drawMeter() { const n = net(); meter.innerHTML = ''; meter.append(S('text', { y: -50, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, 'CO₂ in air'), S('path', { d: n > 0 ? 'M0 30v-50m-12 12l12 -12l12 12' : n < 0 ? 'M0 -30v50m-12 -12l12 12l12 -12' : 'M-20 0h40', stroke: n > 0 ? '#E2231A' : '#2E8B3E', 'stroke-width': 6, fill: 'none' }), S('text', { y: 50, 'text-anchor': 'middle', class: 'xp-sm2' }, n > 0 ? 'rising' : n < 0 ? 'falling' : 'steady')); smoke.setAttribute('opacity', st.green ? .2 : 1); panels.setAttribute('opacity', st.green ? 1 : 0); }
      drawMeter();
      const landT = K.target(null, [260, 380, 400, 100], { label: 'the land', accept: it => it.kind === 'tree', take: async it => {
        if (!api.is('plates')) return api.slip('Finish the plate boundaries first.'), false;
        const p = plots.find(p => !p.tree); if (!p) return api.slip('All the land is planted.'), false;
        p.tree = true; st.trees++; add(S('g', { transform: `translate(${p.x} 430)` }, S('rect', { x: -5, y: -10, width: 10, height: 30, fill: '#7A5230' }), S('circle', { cy: -24, r: 22, fill: '#3E7B2E' }))); tone('clink'); drawMeter(); check();
        api.say(`Trees take in carbon dioxide for photosynthesis. ${st.trees} planted.`); return false; } });
      function check() { if (net() <= 0 && st.green) api.done('carbon', 'Burning less fossil fuel and planting trees keeps carbon dioxide from building up – and slows climate change.'); else if (st.trees >= 5 && !st.green) api.say('Five trees are not enough to soak up the factory’s carbon dioxide. Switch to renewable power too.'); }
      sbutton(svg, 40, 545, 200, 'Renewable power', () => { if (!api.is('plates')) return api.slip('Finish the plate boundaries first.'); st.green = true; tone('clink'); drawMeter(); check(); api.say('The factory now uses solar and wind power: far less carbon dioxide.'); }, api, { h: 40 });
      function hint(mid) {
        if (mid === 'fit') return { from: [sa.x, sa.y], to: fitAt, say: 'Drag South America so it fits against Africa.' };
        if (mid === 'plates') return !st.apart ? { from: [655, 268], say: 'Press "Pull apart".' } : { from: [845, 268], say: 'Press "Push together".' };
        return !st.green ? { from: [140, 565], say: 'Press "Renewable power".' } : { from: [tree.x, tree.y], to: [plots.find(p => !p.tree).x, 430], say: 'Plant a tree on the land.' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the Earth lab. You will look at evidence that continents move, make plate boundaries, and balance the carbon cycle.'); await cue(0, 4500);
        await say('Goal one. Drag South America across the ocean. Its coast fits Africa, and the same fossils are found on both.'); await a.hand([sa.x, sa.y], fitAt); sa.place(...fitAt); await fitT.take(sa); await cue(1, 800);
        await say('Goal two. Pull the plates apart to make a mid-ocean ridge. Push them together to make mountains.'); await a.hand([655, 268]); await plates('apart'); await a.hand([845, 268]); await plates('together'); await cue(2, 800);
        await say('Goal three. The factory burns fossil fuels. Switch to renewable power and plant trees until the carbon dioxide stops rising.'); await a.hand([140, 565]); st.green = true; drawMeter(); await a.hand([tree.x, tree.y], [300, 430]); await landT.take(tree); await cue(3, 1800);
      }
      async function auto() { sa.place(...fitAt); await fitT.take(sa); await plates('apart'); await plates('together'); st.green = true; drawMeter(); await landT.take(tree); check(); }   // tests only
      const report = () => ['The continents fit together and share the same fossils: evidence that they were once joined and have drifted apart.', 'Plates move apart at mid-ocean ridges and push together to form mountains, driven by convection currents in the mantle.', 'Burning fossil fuels adds carbon dioxide; photosynthesis removes it. Keeping them in balance slows climate change.'];
      return { hint, demo, auto, report };
    }
  });
})();
