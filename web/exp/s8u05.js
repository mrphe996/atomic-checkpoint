/* Stage 8 · Unit 5 · Mixtures and solubility – unit experiment: filter, evaporate, chromatography */
(function () {
  const { tone, dragKit, burner } = CamExp.kit;
  CamExp.add('stage8-unit05', {
    title: 'Separating mixtures',
    aim: 'Separate sand and salt from salty water by filtering and evaporating, then separate the dyes in black ink by chromatography.',
    goal: 'separate mixtures by filtration, evaporation and chromatography.',
    video: 'media/xp/s8u05-guide.mp4', poster: 'media/xp/s8u05-guide.jpg',
    brief: {
      task: 'The beaker holds a mixture of sand, salt and water. Filter out the sand, then evaporate the water to get the salt back. Finally, find out how many dyes are in black ink.',
      todo: ['Put the funnel with filter paper on the flask, then pour the mixture in.', 'Pour the filtrate into the evaporating dish and light the burner.', 'Hang the chromatography paper in the water so the ink spot stays ABOVE the water.'],
      nottodo: ['Stir or touch the hot dish.', 'Name the dyes.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: set up the funnel before you pour.',
    missions: [
      { id: 'filter', short: 'Filter out the sand', t: 'Filter out the sand', how: 'Drag the funnel onto the flask. Then drag the mixture beaker onto the funnel to pour.' },
      { id: 'evap', short: 'Get the salt back', t: 'Evaporate the water to get the salt', how: 'Drag the flask onto the evaporating dish to pour in the filtrate. Tap the burner to light it.' },
      { id: 'chrom', short: 'Separate the ink', t: 'Separate the dyes in black ink', how: 'Drag the paper into the beaker of water. The ink spot must stay above the water.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Lab bench: a beaker of sand, salt and water, a funnel, a flask, an evaporating dish on a tripod over a burner, and a chromatography beaker with a paper strip' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const st = { funnel: false, filtered: false, poured: false, salt: false };
      // the mixture beaker
      const mixG = S('g', {}, S('path', { d: 'M-40 -90v90h80v-90', fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }), S('rect', { x: -38, y: -60, width: 76, height: 58, fill: '#BFE3F7', opacity: .8 }), ...Array.from({ length: 22 }, (_, k) => S('circle', { cx: -32 + (k * 13) % 64, cy: -10 - (k % 3) * 6, r: 3, fill: '#C9A56A' })));
      const mix = K.item(add(mixG), { label: 'mixture of sand, salt and water', kind: 'mix', home: [90, 510] });
      add(S('text', { x: 90, y: 400, 'text-anchor': 'middle', class: 'xp-sm2' }, 'sand + salt + water'));
      // the flask and funnel
      const FX = 270;
      add(S('path', { d: `M${FX - 12} 360v40l-50 110h124l-50 -110v-40`, fill: '#fff', 'fill-opacity': .5, stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { x: FX, y: 540, 'text-anchor': 'middle', class: 'xp-sm2' }, 'flask'));
      const filtrate = add(S('path', { d: `M${FX - 58} 506l14 -30h88l14 30z`, fill: '#BFE3F7', opacity: 0 }));
      const funnelG = S('g', {}, S('path', { d: 'M-50 -60h100l-44 56v30h-12v-30z', fill: '#fff', 'fill-opacity': .6, stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: 'M-40 -56h80l-40 48z', fill: '#F7F2E6', stroke: '#B8A57A' }));
      const sand = S('path', { d: 'M-20 -30h40l-20 22z', fill: '#C9A56A', opacity: 0 }); funnelG.append(sand);
      const funnel = K.item(add(funnelG), { label: 'funnel with filter paper', kind: 'funnel', home: [90, 240] });
      add(S('text', { x: 90, y: 280, 'text-anchor': 'middle', class: 'xp-sm2' }, 'funnel + filter paper'));
      const flask = K.item(add(S('g', {}, S('rect', { x: -70, y: -160, width: 140, height: 170, fill: '#fff', 'fill-opacity': .01 }))), { label: 'flask of filtrate', kind: 'flask', home: [FX, 500] }); flask.lock = true;
      const flaskT = K.target(null, [FX - 90, 280, 180, 240], { label: 'the flask', accept: it => it.kind === 'funnel' || it.kind === 'mix', take: async it => {
        if (it.kind === 'funnel') { if (st.funnel) return false; await K.tween(it, [FX, 340], 200); it.lock = true; st.funnel = true; tone('clink'); api.say('The funnel and filter paper sit in the flask. Now pour in the mixture.'); return true; }
        if (!st.funnel) return api.slip('Put the funnel with filter paper on the flask first – or everything pours straight in.'), false;
        if (st.filtered) return false;
        await K.tween(it, [FX - 40, 250], 250); it.g.setAttribute('transform', `translate(${FX - 40} 250) rotate(60)`); tone('pour');
        await api.wait(700); sand.setAttribute('opacity', 1); filtrate.setAttribute('opacity', .9); mixG.querySelectorAll('rect,circle').forEach(n => n.setAttribute('opacity', 0)); await api.wait(300);
        it.lock = false; it.place(FX - 40, 250); it.back(); st.filtered = true; flask.lock = false;
        api.done('filter', 'The sand is stuck in the filter paper (the residue). The salty water passed through (the filtrate).'); return true; } });
      // evaporating dish on a tripod
      const DX = 520, DY = 330;
      add(S('path', { d: `M${DX - 70} ${DY + 20}h140M${DX - 60} ${DY + 20}l-16 170M${DX + 60} ${DY + 20}l16 170`, stroke: '#5B6577', 'stroke-width': 6, fill: 'none' }), S('path', { d: `M${DX - 60} ${DY}q60 40 120 0z`, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { x: DX, y: DY - 20, 'text-anchor': 'middle', class: 'xp-sm2' }, 'evaporating dish'));
      const dishL = add(S('path', { d: `M${DX - 54} ${DY + 3}q54 32 108 0z`, fill: '#BFE3F7', opacity: 0 }));
      const crystals = add(S('g', { opacity: 0 }, ...Array.from({ length: 12 }, (_, k) => S('rect', { x: DX - 40 + k * 7, y: DY + 8 + (k % 3) * 3, width: 6, height: 6, fill: '#fff', stroke: '#9AA6B8', transform: `rotate(${k * 17} ${DX - 37 + k * 7} ${DY + 11})` }))));
      const steam = add(S('g', { opacity: 0 }, ...[-30, 0, 30].map((dx, k) => S('path', { d: `M${DX + dx} ${DY - 10}q-8 -16 0 -32t0 -32`, fill: 'none', stroke: '#C9D3E0', 'stroke-width': 4, class: 'xp-steam', style: `animation-delay:${k * .3}s` }))));
      const burn = burner(svg, DX, 440, api, { can: () => st.poured || (api.slip('Pour the filtrate into the dish first.'), false), onChange: on => on && evaporate() });
      const dishT = K.target(null, [DX - 90, DY - 60, 180, 110], { label: 'the evaporating dish', accept: it => it.kind === 'flask', take: async it => {
        if (st.poured) return false;
        await K.tween(it, [DX - 50, DY - 40], 250); tone('pour'); filtrate.setAttribute('opacity', 0); dishL.setAttribute('opacity', .9); st.poured = true; await api.wait(300); it.lock = false;
        api.say('The filtrate is in the dish. Tap the burner to light it.'); return false; } });
      let evaporating = false;
      async function evaporate() {
        if (evaporating || st.salt) return; evaporating = true; steam.setAttribute('opacity', 1); api.say('The water is evaporating…');
        for (let k = 10; k >= 0; k--) { dishL.setAttribute('opacity', .09 * k); crystals.setAttribute('opacity', 1 - k / 10); await api.wait(api.demoing ? 160 : 300); }
        steam.setAttribute('opacity', 0); st.salt = true; burn.set(false); tone('clink');
        api.done('evap', 'Salt crystals are left in the dish. Evaporation separates a dissolved solid from the liquid.');
      }
      // chromatography
      const BX = 810, WL = 440;
      add(S('path', { d: `M${BX - 60} 330v180h120v-180`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }), S('rect', { x: BX - 58, y: WL, width: 116, height: 68, fill: '#BFE3F7', opacity: .8 }), S('path', { d: `M${BX - 80} 300h160`, stroke: '#8A94A6', 'stroke-width': 6 }), S('text', { x: BX, y: 290, 'text-anchor': 'middle', class: 'xp-sm2' }, 'rod to hang the paper'), S('text', { x: BX, y: 548, 'text-anchor': 'middle', class: 'xp-sm2' }, 'water'));
      const dyes = S('g', { opacity: 0 }, S('ellipse', { cx: 0, cy: 40, rx: 8, ry: 6, fill: '#2363AE' }), S('ellipse', { cx: 0, cy: 80, rx: 8, ry: 6, fill: '#E2231A' }), S('ellipse', { cx: 0, cy: 105, rx: 8, ry: 6, fill: '#F2C21C' }));
      const spot = S('circle', { cx: 0, cy: 130, r: 7, fill: '#1F2633' });
      const wet = S('rect', { x: -20, y: 160, width: 40, height: 0, fill: '#BFE3F7', opacity: .5 });
      const paper = K.item(add(S('g', {}, S('rect', { x: -20, y: 0, width: 40, height: 180, fill: '#fff', stroke: '#9AA6B8', 'stroke-width': 2 }), wet, S('path', { d: 'M-20 130h40', stroke: '#8A94A6', 'stroke-dasharray': '3 3' }), spot, dyes)), { label: 'chromatography paper with an ink spot', kind: 'paper', home: [660, 150] });
      add(S('text', { x: 700, y: 150, class: 'xp-sm2' }, 'paper with ink spot'));
      const chromT = K.target(null, [BX - 90, 120, 180, 420], { label: 'the beaker of water', accept: it => it.kind === 'paper', take: async it => {
        const y = Math.max(250, Math.min(360, it.y)), bottom = y + 180, sp = y + 130;
        if (bottom < WL + 4) return api.slip('The paper does not reach the water. Hang it lower.'), false;
        if (sp >= WL - 2) { await K.tween(it, [BX, y], 200); spot.setAttribute('opacity', .3); tone('drip'); await api.wait(500); spot.setAttribute('opacity', 1); api.slip('The ink spot is under the water – the ink would just dissolve into the water. Hang the paper higher, with the spot above the water.'); return false; }
        await K.tween(it, [BX, y], 200); it.lock = true; tone('drip');
        for (let k = 1; k <= 20; k++) { wet.setAttribute('y', 180 - k * 8.5); wet.setAttribute('height', k * 8.5); dyes.setAttribute('opacity', Math.max(0, (k - 6) / 14)); spot.setAttribute('opacity', 1 - k / 20); await api.wait(api.demoing ? 70 : 120); }
        api.done('chrom', 'The water carried the dyes up the paper. Black ink is a mixture of blue, red and yellow dyes.'); return true; } });
      function hint(mid) {
        if (mid === 'filter') return !st.funnel ? { from: [funnel.x, funnel.y], to: [FX, 340], say: 'Drag the funnel onto the flask.' } : { from: [mix.x, mix.y - 40], to: [FX, 300], say: 'Drag the mixture onto the funnel to pour it.' };
        if (mid === 'evap') return !st.poured ? { from: [FX, 470], to: [DX, DY], say: 'Drag the flask onto the evaporating dish.' } : { from: [DX, 470], say: 'Tap the burner to light it.' };
        return { from: [paper.x, paper.y + 60], to: [BX, 300], say: 'Hang the paper so the ink spot is just above the water.' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. You will separate sand, salt and water, and then find the colours hidden in black ink.'); await cue(0, 4000);
        await say('Goal one. Put the funnel with filter paper on the flask. Pour in the mixture. The sand stays in the paper.'); await a.hand([funnel.x, funnel.y], [FX, 340]); await flaskT.take(funnel); await a.hand([mix.x, mix.y - 40], [FX, 300]); await flaskT.take(mix); await cue(1, 600);
        await say('Goal two. Pour the filtrate into the evaporating dish, and light the burner. The water evaporates and leaves salt crystals.'); await a.hand([FX, 470], [DX, DY]); await dishT.take(flask); await a.hand([DX, 470]); burn.set(true); evaporate(); while (!st.salt) await api.wait(100); await cue(2, 600);
        await say('Goal three. Hang the paper in the water, with the ink spot above the water. The dyes separate as the water rises.'); await a.hand([paper.x, paper.y + 60], [BX, 300]); paper.place(BX, 300); await chromT.take(paper); await cue(3, 1500);
      }
      async function auto() {   // tests only: reach every goal
        await flaskT.take(funnel); await flaskT.take(mix); await dishT.take(flask); burn.set(true); evaporate(); while (!st.salt) await api.wait(50);
        paper.place(BX, 300); await chromT.take(paper);
      }
      const report = () => ['Filtering separates an insoluble solid (sand) from a liquid. The sand is the residue; the salty water is the filtrate.', 'Evaporating separates a dissolved solid (salt) from the solvent (water).', 'Chromatography separates the dissolved dyes in a mixture: black ink is blue, red and yellow.'];
      return { hint, demo, auto, report };
    }
  });
})();
