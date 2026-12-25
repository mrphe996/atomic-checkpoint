/* Stage 8 · Unit 6 · Chemical reactivity – unit experiment: metals in acid, then a reactivity series */
(function () {
  const { tone, dragKit, safety, notebook } = CamExp.kit;
  CamExp.add('stage8-unit06', {
    title: 'Which metal is most reactive?',
    aim: 'Put four metals into dilute hydrochloric acid, compare how fast they fizz, and put them in order of reactivity.',
    goal: 'compare how metals react with acid and build a reactivity series.',
    video: 'media/xp/s8u06-guide.mp4', poster: 'media/xp/s8u06-guide.jpg',
    brief: {
      task: 'Each test tube holds the same amount of the same dilute acid. Add one metal to each tube and watch the bubbles of hydrogen. The faster the fizzing, the more reactive the metal. Then build the reactivity series.',
      todo: ['Put on the safety goggles.', 'Drop each metal into its own tube of acid.', 'Drag the name cards onto the ladder, most reactive at the top.'],
      nottodo: ['Learn the order first – the bubbles show you.', 'Time the reactions.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: this experiment uses acid. Protect your eyes first.',
    missions: [
      { id: 'safe', short: 'Work safely', t: 'Get ready to work safely', how: 'Drag the safety goggles onto the scientist’s eyes.' },
      { id: 'test', short: 'Test four metals', t: 'Test all four metals in acid', how: 'Drag each metal into one of the test tubes. Watch how fast it fizzes.' },
      { id: 'rank', short: 'Build the series', t: 'Put the metals in order of reactivity', how: 'Drag each name card onto the ladder. The fastest fizzing goes at the top.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Lab bench: a scientist, four test tubes of acid, four metals, four name cards and a reactivity ladder' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api), safe = safety(svg, K, api);
      const nb = notebook(api, 'Results', ['Metal', 'In dilute acid', 'Order']);
      const M = [
        { n: 'magnesium', r: 4, col: '#C9CED6', see: 'fizzes fast, gets warm', dur: .45, nb: 9 }, { n: 'zinc', r: 3, col: '#A9B4C2', see: 'fizzes steadily', dur: .9, nb: 6 },
        { n: 'iron', r: 2, col: '#7D848F', see: 'a few slow bubbles', dur: 2.2, nb: 3 }, { n: 'copper', r: 1, col: '#C87533', see: 'no bubbles – no reaction', dur: 0, nb: 0 }
      ];
      api.shuffle(M).forEach((m, i) => m.home = [330 + i * 95, 470]);
      const row = m => nb.row(m.n, [m.n, m.done ? m.see : null, m.rank ? ['', 'least reactive', '3rd', '2nd', 'most reactive'][m.r] : null]);
      M.forEach(row);
      // four tubes of acid
      add(S('rect', { x: 290, y: 340, width: 380, height: 16, rx: 4, fill: '#B88552', stroke: '#7A5230', 'stroke-width': 2 }), S('text', { x: 480, y: 90, 'text-anchor': 'middle', class: 'xp-sm2' }, 'dilute hydrochloric acid'));
      const T = [0, 1, 2, 3].map(i => { const x = 335 + i * 95; add(S('path', { d: `M${x - 18} 220v100a18 18 0 0 0 36 0v-100z`, fill: '#DDF1E0' })); const t = { x, m: null, g: add(S('g')) }; add(S('path', { d: `M${x - 20} 110v210a20 20 0 0 0 40 0v-210`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 })); t.lbl = add(S('text', { x, y: 380, 'text-anchor': 'middle', class: 'xp-sm2' }, '')); return t; });
      // the metals
      M.forEach(m => { m.it = K.item(add(S('g', {}, S('rect', { x: -14, y: -8, width: 28, height: 16, rx: 4, fill: m.col, stroke: '#2F3B57', 'stroke-width': 2 }))), { label: m.n, kind: 'metal', home: m.home }); m.it.m = m; m.tag = add(S('text', { x: m.home[0], y: m.home[1] + 30, 'text-anchor': 'middle', class: 'xp-sm2' }, m.n)); });
      const tubeT = K.target(null, [290, 100, 380, 250], { label: 'the test tubes', accept: it => it.kind === 'metal', at: () => T.map((t, i) => ['test tube ' + (i + 1), [t.x - 47, 100, 94, 250]]), take: async it => {
        if (!safe.safe()) return false;
        const t = T.reduce((a, b) => Math.abs(b.x - it.x) < Math.abs(a.x - it.x) ? b : a), m = it.m;
        if (t.m) return api.slip('That tube is already used. Pick an empty one.'), false;
        t.m = m; await K.tween(it, [t.x, 120], 150); await K.tween(it, [t.x, 318], 400); it.lock = true; tone('drip'); t.lbl.textContent = m.n; m.tag.remove();
        if (m.nb) t.g.append(...Array.from({ length: m.nb }, (_, k) => S('circle', { cx: t.x - 10 + (k % 3) * 10, cy: 316, r: 3 + (k % 2), fill: '#fff', stroke: '#7FB2D9', class: 'xp-bubble-up', style: `animation-duration:${m.dur}s;animation-delay:${(k * m.dur / m.nb).toFixed(2)}s` })));
        m.done = true; row(m); api.say(`${m.n[0].toUpperCase() + m.n.slice(1)}: ${m.see}.`, m.nb ? 'ok' : '');
        if (M.every(x => x.done)) api.done('test', 'Compare the bubbles in the four tubes. Now build the reactivity series.');
        return true; } });
      // the ladder and the name cards
      const LX = 840, LY = [130, 200, 270, 340];
      add(S('text', { x: LX, y: 96, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'most reactive ↑'), S('text', { x: LX, y: 395, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'least reactive ↓'));
      const slots = LY.map((y, i) => ({ y, r: 4 - i, card: null, box: add(S('rect', { x: LX - 80, y: y - 24, width: 160, height: 48, rx: 10, fill: '#fff', stroke: '#9AA6B8', 'stroke-dasharray': '6 5', 'stroke-width': 2 })) }));
      const cards = M.map((m, i) => { const c = K.item(add(S('g', {}, S('rect', { x: -66, y: -18, width: 132, height: 36, rx: 8, fill: '#FFE9A8', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: 6, 'text-anchor': 'middle', class: 'xp-lbl2' }, m.n))), { label: m.n + ' card', kind: 'card', home: [700 + (i % 2) * 140, 440 + Math.floor(i / 2) * 46] }); c.m = m; return c; });
      const ladT = slots.map(s => K.target(s.box, [LX - 90, s.y - 30, 180, 60], { label: 'ladder step ' + (5 - s.r), accept: it => it.kind === 'card', take: async it => {
        if (!api.is('test')) return api.slip('Test all four metals first – then you have evidence for the order.'), false;
        if (s.card) return api.slip('That step is taken.'), false;
        const m = it.m;
        if (m.r !== s.r) return api.slip(m.r > s.r ? `Look at the ${m.n} tube again – it fizzes faster than that. It goes higher up.` : `Look at the ${m.n} tube again – it fizzes more slowly than that. It goes lower down.`), false;
        s.card = it; m.rank = true; await K.tween(it, [LX, s.y], 200); it.lock = true; tone('clink'); row(m);
        if (slots.every(x => x.card)) api.done('rank', 'Magnesium > zinc > iron > copper. The more reactive the metal, the faster it reacts with acid.');
        return true; } }));
      function hint(mid) {
        if (mid === 'safe') return safe.hint;
        if (mid === 'test') { const m = M.find(x => !x.done), t = T.find(x => !x.m); return { from: [m.it.x, m.it.y], to: [t.x, 200], say: `Drop the ${m.n} into an empty tube.` }; }
        const s = slots.find(x => !x.card), c = cards.find(x => x.m.r === s.r); return { from: [c.x, c.y], to: [LX, s.y], say: `Which metal fizzed ${s.r === 4 ? 'fastest' : s.r === 1 ? 'least' : 'next fastest'}? Drag the ${c.m.n} card here.` };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Which metal is the most reactive? You will find out with dilute acid.'); await cue(0, 3500);
        await say('This experiment uses acid, so first drag the safety goggles onto the scientist.'); await safe.demo(a); await cue(1, 600);
        await say('Goal two. Drop each metal into its own tube of acid. The faster the bubbles of hydrogen, the more reactive the metal.'); for (const [i, m] of M.entries()) { if (!i) await a.hand([m.it.x, m.it.y], [T[i].x, 200]); m.it.place(T[i].x, 200); await tubeT.take(m.it); await api.wait(300); } await cue(2, 1200);
        await say('Goal three. Drag the name cards onto the ladder, with the most reactive metal at the top.'); const c = cards.find(x => x.m.r === 4); await a.hand([c.x, c.y], [LX, LY[0]]); await ladT[0].take(c); await cue(3, 1500);
      }
      async function auto() {   // tests only: reach every goal
        await safe.demo({ hand: async () => { } });
        for (const [i, m] of M.entries()) { m.it.place(T[i].x, 200); await tubeT.take(m.it); }
        for (const s of slots) await ladT[slots.indexOf(s)].take(cards.find(c => c.m.r === s.r));
      }
      const report = () => ['Magnesium fizzed fastest, then zinc, then iron. Copper did not react at all.', 'Reactivity series: magnesium > zinc > iron > copper.', 'metal + acid → salt + hydrogen. Copper is below hydrogen in the series, so it does not react with dilute acid.'];
      return { hint, demo, auto, report };
    }
  });
})();
