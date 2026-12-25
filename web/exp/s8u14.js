/* Stage 8 · Unit 14 · Planetary systems – unit experiment: launch planets and find how distance changes the length of a year */
(function () {
  const { tone, dragKit, graph, notebook } = CamExp.kit;
  CamExp.add('stage8-unit14', {
    title: 'Build a planetary system',
    aim: 'Launch planets at different distances from a star, measure how long each one takes to orbit, and use the pattern to make a planet with a 2-year orbit.',
    goal: 'find how a planet’s distance from its star changes the length of its year.',
    video: 'media/xp/s8u14-guide.mp4', poster: 'media/xp/s8u14-guide.jpg',
    brief: {
      task: 'Drag a planet anywhere around the star to launch it. Gravity keeps it in orbit. The length of its year (one orbit) is measured and plotted against its distance. 1 AU is the distance from the Earth to the Sun.',
      todo: ['Drag a new planet near the star to launch it.', 'Launch planets at three different distances and look at the graph.', 'Use the pattern to launch a planet whose year is 2 Earth years long.'],
      nottodo: ['Time the orbits yourself – they are measured for you.', 'Use a formula – the graph shows the pattern.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: drag a planet next to the star.',
    missions: [
      { id: 'launch', short: 'Launch a planet', t: 'Launch a planet', how: 'Drag the new planet from the corner onto the space around the star.' },
      { id: 'three', short: 'Find the pattern', t: 'Launch planets at three different distances', how: 'Launch more planets – some close to the star, some far away. Watch the graph.' },
      { id: 'two', short: 'Make a 2-year orbit', t: 'Launch a planet with a 2-year orbit', how: 'Use the graph: where is a year 2 Earth years long? Launch a planet at that distance.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg xp-dark', role: 'application', 'aria-label': 'A star in space with orbit rings, a new planet to drag, and a graph of year length against distance' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#141A2E' }));
      Array.from({ length: 40 }, (_, k) => add(S('circle', { cx: (k * 137) % 950 + 5, cy: (k * 71) % 590 + 5, r: 1.2, fill: '#fff', opacity: .5 })));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Planet', 'Distance (AU)', 'Year (Earth years)']);
      const CX = 300, CY = 300, AU = 100;
      [1, 2].forEach(r => add(S('circle', { cx: CX, cy: CY, r: r * AU, fill: 'none', stroke: '#3B4766', 'stroke-dasharray': '4 6' }), S('text', { x: CX + r * AU + 4, y: CY - 4, class: 'xp-sm2' }, r + ' AU')));
      add(S('circle', { cx: CX, cy: CY, r: 26, fill: '#FFD84D' }), S('circle', { cx: CX, cy: CY, r: 36, fill: '#FFD84D', opacity: .25 }));
      const G = graph(svg, 680, 70, 240, 230, [0, 2.8], [0, 4], { xl: 'distance from star (AU)', yl: 'year length (Earth years)', sort: true });
      const COL = ['#3F9BEA', '#E2231A', '#2E8B3E', '#F2A541', '#C79BD0', '#fff'];
      const P = []; let t0 = performance.now(), raf = 0;
      const maker = K.item(add(S('g', {}, S('circle', { r: 26, fill: '#fff', 'fill-opacity': .01 }), S('circle', { r: 12, fill: '#3F9BEA', stroke: '#fff', 'stroke-width': 2 }))), { label: 'new planet', kind: 'planet', home: [650, 520] });
      add(S('text', { x: 650, y: 556, 'text-anchor': 'middle', class: 'xp-sm2' }, 'new planet – drag me'));
      const info = add(S('text', { x: 800, y: 360, 'text-anchor': 'middle', class: 'xp-lbl2' }, ''));
      function frame(now) {
        const s = (now - t0) / 1000;
        P.forEach(p => { const a = p.a0 + 2 * Math.PI * s / (4 * p.T); p.g.setAttribute('transform', `translate(${CX + Math.cos(a) * p.r * AU} ${CY + Math.sin(a) * p.r * AU})`); });
        raf = requestAnimationFrame(frame);
      }
      raf = requestAnimationFrame(frame);
      const spaceT = K.target(null, [CX - 280, CY - 280, 560, 560], { label: 'space around the star', accept: it => it.kind === 'planet', take: async it => launch(Math.hypot(it.x - CX, it.y - CY) / AU, Math.atan2(it.y - CY, it.x - CX)) });
      async function launch(r, a0) {
        r = Math.round(r * 10) / 10;
        if (r < .5) return api.slip('Too close – the planet would fall into the star! Try further out.'), false;
        if (r > 2.5) return api.slip('Too far for this screen. Launch it closer to the star.'), false;
        if (P.length >= 6) return api.slip('That is enough planets. Press Start again to clear the sky.'), false;
        const T = Math.round(Math.pow(r, 1.5) * 100) / 100, col = COL[P.length];
        const g = add(S('g', {}, S('circle', { r: 10, fill: col, stroke: '#fff', 'stroke-width': 1.5 })));
        add(S('circle', { cx: CX, cy: CY, r: r * AU, fill: 'none', stroke: col, opacity: .35 }));
        const s = (performance.now() - t0) / 1000; P.push({ r, T, g, a0: a0 - 2 * Math.PI * s / (4 * T) });
        G.add(r, T); tone('clink'); nb.row(P.length, ['planet ' + P.length, r.toFixed(1), T.toFixed(2)]);
        info.textContent = `${r.toFixed(1)} AU → a year of ${T.toFixed(2)} Earth years`;
        api.done('launch', 'Launch more planets at different distances.');
        const ds = new Set(P.map(p => p.r)); if (ds.size >= 3) api.done('three', 'The further the planet, the longer its year – and the curve gets steeper.');
        if (api.is('three') && Math.abs(T - 2) <= .2) api.done('two', `${r.toFixed(1)} AU gives a year of ${T.toFixed(2)} Earth years – like Mars, at about 1.5 AU.`);
        else if (api.is('three') && !api.is('two')) api.say(`A year of ${T.toFixed(2)} Earth years. You want 2 – go ${T < 2 ? 'further out' : 'closer in'}.`);
        return false;
      }
      function hint(mid) {
        const at = r => [CX + r * AU * .7071, CY - r * AU * .7071];
        if (mid === 'launch') return { from: [maker.x, maker.y], to: at(1), say: 'Drag the planet onto the 1 AU ring.' };
        if (mid === 'three') { const r = [.6, 1.2, 2.2, 2.5].find(x => !P.some(p => Math.abs(p.r - x) < .2)); return { from: [maker.x, maker.y], to: at(r), say: `Now launch one at about ${r} AU.` }; }
        return { from: [maker.x, maker.y], to: at(1.6), say: 'Look at the graph: a 2-year orbit is at about 1.6 AU.' };
      }
      const drop = async (r, hand) => { const p = [CX + r * AU * .7071, CY - r * AU * .7071]; if (hand) await hand([maker.x, maker.y], p); maker.place(...p); await spaceT.take(maker); maker.back(); };
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to space. You will build your own planetary system, and find out how distance changes the length of a year.'); await cue(0, 4000);
        await say('Goal one. Drag a planet next to the star. Gravity keeps it in orbit, and its year is plotted on the graph.'); await drop(1, a.hand); await cue(1, 1000);
        await say('Goal two. Launch planets at other distances. The further from the star, the longer the year.'); await drop(.6, a.hand); await drop(2.2); await cue(2, 1200);
        await say('Goal three. Use the graph to find where a year is two Earth years long, and launch a planet there.'); await cue(3, 2500);
      }
      async function auto() { for (const r of [1, .6, 2.2, 1.6]) await drop(r); }   // tests only
      const report = () => ['Planets further from their star take longer to orbit: their year is longer.', 'Doubling the distance more than doubles the year, because the orbit is longer and the planet moves more slowly.', 'In our Solar System: Mercury 0.4 AU (0.24 years), Earth 1 AU (1 year), Mars 1.5 AU (1.9 years).'];
      return { hint, demo, auto, report, stop: () => cancelAnimationFrame(raf) };
    }
  });
})();
