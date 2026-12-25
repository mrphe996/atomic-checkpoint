/* Stage 8 · Unit 7 · Exothermic and endothermic changes – unit experiment: measure temperature changes and sort them */
(function () {
  const { tone, dragKit, safety, thermometer, notebook } = CamExp.kit;
  CamExp.add('stage8-unit07', {
    title: 'Hotter or colder?',
    aim: 'Carry out four changes in insulated cups, measure the temperature before and after, and sort them into exothermic and endothermic.',
    goal: 'measure temperature changes and tell exothermic from endothermic changes.',
    video: 'media/xp/s8u07-guide.mp4', poster: 'media/xp/s8u07-guide.jpg',
    brief: {
      task: 'Each insulated cup has a liquid and a thermometer. Add the solid shown on the cup’s label and watch the temperature. If it rises, energy is given out (exothermic). If it falls, energy is taken in (endothermic).',
      todo: ['Put on the safety goggles.', 'Drag each solid into the cup whose label names it.', 'Drag each result card into the Exothermic box or the Endothermic box.'],
      nottodo: ['Touch the cups to feel the change – the thermometers measure it.', 'Work out the temperature change – it is worked out for you.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: you will use acids and other chemicals. Protect your eyes first.',
    missions: [
      { id: 'safe', short: 'Work safely', t: 'Get ready to work safely', how: 'Drag the safety goggles onto the scientist’s eyes.' },
      { id: 'measure', short: 'Measure four changes', t: 'Measure the temperature change in all four cups', how: 'Drag each solid into the cup whose label names it. Watch the thermometer.' },
      { id: 'sort', short: 'Sort the changes', t: 'Sort the changes into exothermic and endothermic', how: 'Drag each result card into the right box.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Lab bench: a scientist, four insulated cups with thermometers, four solids, and boxes for exothermic and endothermic changes' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api), safe = safety(svg, K, api);
      const nb = notebook(api, 'Results', ['Cup', 'Start (°C)', 'End (°C)', 'Change']);
      const C = [
        { id: 'A', liq: 'dilute acid', sol: 'magnesium', d: api.rnd(10, 14), col: '#C9CED6' }, { id: 'B', liq: 'citric acid solution', sol: 'baking soda', d: -api.rnd(5, 7), col: '#fff' },
        { id: 'C', liq: 'water', sol: 'ammonium nitrate', d: -api.rnd(7, 9), col: '#F3F3E8' }, { id: 'D', liq: 'water', sol: 'calcium chloride', d: api.rnd(7, 10), col: '#EDEDED' }
      ];
      const row = c => nb.row(c.id, [`${c.id}: ${c.liq} + ${c.sol}`, c.T0, c.done ? c.T0 + c.d : null, c.done ? (c.d > 0 ? '+' : '') + c.d + ' °C' : null]);
      C.forEach((c, i) => {
        c.x = 270 + i * 120; c.T0 = api.rnd(20, 22);
        add(S('path', { d: `M${c.x - 34} 330l6 120h56l6 -120z`, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: `M${c.x - 30} 360l4 86h52l4 -86z`, fill: '#DDEFFA' }));
        c.th = thermometer(svg, c.x + 14, 230, 150, 0, 50); c.th.set(c.T0);
        add(S('text', { x: c.x, y: 470, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, 'cup ' + c.id), S('text', { x: c.x, y: 486, 'text-anchor': 'middle', class: 'xp-sm2' }, c.liq), S('text', { x: c.x, y: 502, 'text-anchor': 'middle', class: 'xp-sm2' }, '+ ' + c.sol));
        c.it = K.item(add(S('g', {}, ...[[-10, 0], [6, -4], [0, 8], [12, 6]].map(([x, y]) => S('rect', { x: x - 6, y: y - 5, width: 12, height: 10, rx: 3, fill: c.col, stroke: '#2F3B57', 'stroke-width': 1.5 })))), { label: c.sol, kind: 'solid', home: [c.x, 110] });
        c.it.c = c; c.tag = add(S('text', { x: c.x, y: 140, 'text-anchor': 'middle', class: 'xp-sm2' }, c.sol));
        row(c);
      });
      add(S('text', { x: 450, y: 70, 'text-anchor': 'middle', class: 'xp-sm2' }, 'solids to add'));
      const cupT = K.target(null, [210, 180, 480, 280], { label: 'the cups', accept: it => it.kind === 'solid', at: () => C.map(c => ['cup ' + c.id, [c.x - 60, 180, 120, 280]]), take: async it => {
        if (!safe.safe()) return false;
        const cup = C.reduce((a, b) => Math.abs(b.x - it.x) < Math.abs(a.x - it.x) ? b : a), c = it.c;
        if (cup !== c) return api.slip(`The ${c.sol} goes in cup ${c.id} – read the labels.`), false;
        await K.tween(it, [c.x - 8, 360], 300); it.g.style.display = 'none'; c.tag.remove(); tone('drip');
        for (let k = 1; k <= 20; k++) { c.th.set(c.T0 + c.d * k / 20); await api.wait(api.demoing ? 40 : 80); }
        c.done = true; row(c); tone('clink'); api.say(`Cup ${c.id}: ${c.T0} °C → ${c.T0 + c.d} °C. It got ${c.d > 0 ? 'hotter' : 'colder'}.`, 'ok');
        c.card = K.item(add(S('g', {}, S('rect', { x: -44, y: -16, width: 88, height: 32, rx: 8, fill: c.d > 0 ? '#FDE0D9' : '#DDEFFA', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: 6, 'text-anchor': 'middle', class: 'xp-lbl2' }, `${c.id}: ${c.d > 0 ? '+' : ''}${c.d} °C`))), { label: `cup ${c.id} result card`, kind: 'card', home: [c.x, 110] }); c.card.c = c;
        if (C.every(x => x.done)) api.done('measure', 'Now sort the result cards.');
        return true; } });
      const box = (y, t, k) => { add(S('rect', { x: 750, y, width: 190, height: 150, rx: 14, fill: '#fff', stroke: k > 0 ? '#E2231A' : '#2363AE', 'stroke-width': 3, 'stroke-dasharray': '8 6' }), S('text', { x: 845, y: y - 10, 'text-anchor': 'middle', class: 'xp-lbl2' }, t)); return { y, k, n: 0 }; };
      const B = [box(90, 'Exothermic (hotter)', 1), box(330, 'Endothermic (colder)', -1)];
      const boxT = B.map(b => K.target(null, [740, b.y - 10, 210, 170], { label: b.k > 0 ? 'the exothermic box' : 'the endothermic box', accept: it => it.kind === 'card', take: async it => {
        const c = it.c;
        if (Math.sign(c.d) !== b.k) return api.slip(c.d > 0 ? `Cup ${c.id} got hotter – energy was given out to the surroundings.` : `Cup ${c.id} got colder – energy was taken in from the surroundings.`), false;
        await K.tween(it, [845, b.y + 40 + b.n++ * 44], 200); it.lock = true; c.sorted = true; tone('clink');
        if (C.every(x => x.sorted)) api.done('sort', 'Exothermic changes give out heat; endothermic changes take heat in.');
        return true; } }));
      function hint(mid) {
        if (mid === 'safe') return safe.hint;
        if (mid === 'measure') { const c = C.find(x => !x.done); return { from: [c.it.x, c.it.y], to: [c.x, 360], say: `Drag the ${c.sol} into cup ${c.id}.` }; }
        const c = C.find(x => !x.sorted); return { from: [c.card.x, c.card.y], to: [845, c.d > 0 ? 160 : 400], say: `Cup ${c.id} got ${c.d > 0 ? 'hotter' : 'colder'}. Drag its card into the ${c.d > 0 ? 'exothermic' : 'endothermic'} box.` };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Some changes make things hotter, and some make them colder. You will measure four of them.'); await cue(0, 4000);
        await say('These are chemicals, so first drag the safety goggles onto the scientist.'); await safe.demo(a); await cue(1, 600);
        await say('Goal two. Drag each solid into the cup that names it, and watch the thermometer.'); for (const [i, c] of C.entries()) { if (i < 2) await a.hand([c.it.x, c.it.y], [c.x, 360]); c.it.place(c.x, 200); await cupT.take(c.it); } await cue(2, 800);
        await say('Goal three. Sort the result cards. Hotter means exothermic: energy is given out. Colder means endothermic: energy is taken in.'); await a.hand([C[0].card.x, C[0].card.y], [845, 160]); await boxT[0].take(C[0].card); await cue(3, 1500);
      }
      async function auto() {   // tests only: reach every goal
        await safe.demo({ hand: async () => { } });
        for (const c of C) { c.it.place(c.x, 200); await cupT.take(c.it); }
        for (const c of C) await boxT[c.d > 0 ? 0 : 1].take(c.card);
      }
      const report = () => ['Magnesium in acid and calcium chloride in water got hotter: exothermic changes give out energy.', 'Baking soda in citric acid and ammonium nitrate in water got colder: endothermic changes take in energy.', 'Hand warmers use exothermic changes; instant cold packs use endothermic ones.'];
      return { hint, demo, auto, report };
    }
  });
})();
