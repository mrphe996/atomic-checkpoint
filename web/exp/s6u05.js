/* Stage 6 · Unit 5 · Forces and electricity – unit experiment: weigh masses, test floating, and complete a circuit */
(function () {
  const { tone, dragKit, sbutton, notebook } = CamExp.kit;
  CamExp.add('stage6-unit05', {
    title: 'Forces and circuits workshop',
    aim: 'Hang masses on a forcemeter to find their weight, test which objects float, then build a circuit that lights a bulb.',
    goal: 'measure weight in newtons, sort objects that float or sink, and complete a circuit.',
    video: 'media/xpv/s6u05-guide.mp4', poster: 'media/xpv/s6u05-guide.jpg',
    brief: {
      task: 'Mass is how much stuff is in an object (g or kg). Weight is the pull of gravity on it, measured in newtons (N). Weigh, float and then wire up a bulb.',
      todo: ['Drag each mass onto the forcemeter hook.', 'Drag each object into the water.', 'Drag the cell and the bulb into the circuit, then press the switch.'],
      nottodo: ['Do sums – the forcemeter reads the weight.', 'Guess first – just test.', 'Touch real mains electricity – ever.']
    },
    start: 'Goal 1: weigh three masses.',
    missions: [
      { id: 'weigh', short: 'Weigh', t: 'Weigh three masses', how: 'Drag each mass onto the forcemeter hook.' },
      { id: 'float', short: 'Float or sink', t: 'Test four objects in water', how: 'Drag each object into the tank of water.' },
      { id: 'circuit', short: 'Circuit', t: 'Light the bulb', how: 'Drag the cell and the bulb into the gaps, then press Switch.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A forcemeter with three masses, a tank of water with four objects, and a circuit with two gaps' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 540, width: 960, height: 60, fill: '#D8C3A5' }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Object', 'Test', 'Result']);
      // forcemeter
      add(S('rect', { x: 40, y: 40, width: 260, height: 12, fill: '#8A94A6' }), S('rect', { x: 150, y: 52, width: 40, height: 200, rx: 8, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 }));
      for (let n = 0; n <= 10; n += 2) add(S('path', { d: `M150 ${70 + n * 16}h10`, stroke: '#2F3B57' }), S('text', { x: 196, y: 74 + n * 16, class: 'xp-sm2' }, n + ' N'));
      const ptr = add(S('path', { d: 'M150 70h40', stroke: '#E0533B', 'stroke-width': 4 }));
      const hook = add(S('path', { d: 'M170 252v30q0 12 -10 12', fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }));
      const read = add(S('text', { x: 170, y: 374, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, '0 N'));
      const M = [{ n: '100 g', kg: .1 }, { n: '500 g', kg: .5 }, { n: '1 kg', kg: 1 }];
      M.forEach((m, i) => m.it = K.item(add(S('g', {}, S('rect', { x: -26, y: -20, width: 52, height: 40, rx: 6, fill: '#B8B0A8', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: 6, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, m.n))), { label: m.n + ' mass', kind: 'mass', home: [60 + i * 0, 120 + i * 70] }));
      let onHook = null;
      async function setRead(N) { const y = 70 + N * 16; for (let k = 1; k <= 10; k++) { const c = +ptr.getAttribute('d').split(' ')[1].replace('h40', ''); ptr.setAttribute('d', `M150 ${c + (y - c) * k / 10}h40`); await api.wait(25); } ptr.setAttribute('d', `M150 ${y}h40`); read.textContent = Math.round(N * 10) / 10 + ' N'; }
      const hookT = K.target(null, [110, 240, 120, 120], { label: 'the forcemeter hook', accept: it => it.kind === 'mass', take: async it => {
        const m = M.find(x => x.it === it); if (m.done) return api.slip(`You already weighed the ${m.n} mass.`), false;
        if (onHook) onHook.back(); onHook = it; await K.tween(it, [170, 316], 150); tone('clink'); await setRead(m.kg * 10); m.done = true;
        nb.row(m.n, [m.n + ' mass', 'weight', m.kg * 10 + ' N']); api.say(`A mass of ${m.n} has a weight of ${m.kg * 10} N.`);
        if (M.every(x => x.done)) api.done('weigh', 'Every 1 kg weighs about 10 N on Earth.');
        return true; } });
      // tank
      add(S('rect', { x: 360, y: 320, width: 260, height: 210, fill: '#BFE3F7', opacity: .8 }), S('path', { d: 'M360 250v280h260v-280', fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }));
      const O = [{ n: 'wood', col: '#C9965A', fl: true }, { n: 'coin', col: '#E7C04E', fl: false }, { n: 'apple', col: '#E0533B', fl: true }, { n: 'stone', col: '#8A94A6', fl: false }];
      O.forEach((o, i) => { o.it = K.item(add(S('g', {}, S('circle', { r: 22, fill: o.col, stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: 40, 'text-anchor': 'middle', class: 'xp-sm2' }, o.n))), { label: o.n, kind: 'obj', home: [390 + i * 66, 180] }); o.x = 395 + i * 64; });
      const tankT = K.target(null, [360, 240, 260, 290], { label: 'the tank of water', accept: it => it.kind === 'obj', take: async it => {
        const o = O.find(x => x.it === it); if (o.done) return false;
        await K.tween(it, [o.x, 300], 150); tone('drip'); await K.tween(it, [o.x, o.fl ? 322 : 506], o.fl ? 200 : 500); it.lock = true; o.done = true;
        nb.row(o.n, [o.n, 'in water', o.fl ? 'floats' : 'sinks']); api.say(o.fl ? `The ${o.n} floats: the water pushes up (upthrust) enough to hold it.` : `The ${o.n} sinks: its weight is bigger than the upthrust.`);
        if (O.every(x => x.done)) api.done('float', 'Wood and apple float; the coin and stone sink.');
        return true; } });
      // circuit
      const cx = 700, cy = 300;
      add(S('path', { d: `M${cx} ${cy}h200v200h-200z`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }));
      const gapA = add(S('rect', { x: cx - 30, y: cy + 60, width: 60, height: 80, fill: '#F4F8FD', stroke: '#8A94A6', 'stroke-dasharray': '6 5' }));
      const gapB = add(S('rect', { x: cx + 70, y: cy - 30, width: 60, height: 60, fill: '#F4F8FD', stroke: '#8A94A6', 'stroke-dasharray': '6 5' }));
      add(S('text', { x: cx - 40, y: cy + 160, 'text-anchor': 'end', class: 'xp-sm2' }, 'cell'), S('text', { x: cx + 100, y: cy - 40, 'text-anchor': 'middle', class: 'xp-sm2' }, 'bulb'));
      add(S('rect', { x: cx + 190, y: cy + 80, width: 20, height: 40, fill: '#F4F8FD' })); const sw = add(S('path', { d: `M${cx + 200} ${cy + 80}l28 32`, stroke: '#2F3B57', 'stroke-width': 4, 'stroke-linecap': 'round' }));
      [80, 120].forEach(y => add(S('circle', { cx: cx + 200, cy: cy + y, r: 5, fill: '#2F3B57' })));   // the two contacts: the arm joins them only when the switch is closed
      add(S('text', { x: cx + 212, y: cy + 142, class: 'xp-sm2' }, 'switch'));
      const cell = K.item(add(S('g', {}, S('rect', { x: -16, y: -34, width: 32, height: 68, rx: 4, fill: '#F0A35E', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: -6, y: -40, width: 12, height: 6, fill: '#2F3B57' }))), { label: 'cell (battery)', kind: 'cell', home: [720, 120] });
      const glow = add(S('circle', { cx: cx + 100, cy, r: 46, fill: '#FFE07A', opacity: 0 }));
      const bulb = K.item(add(S('g', {}, S('circle', { r: 22, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M-8 4l4 -8l4 8l4 -8l4 8', fill: 'none', stroke: '#8A94A6', 'stroke-width': 2 }))), { label: 'bulb', kind: 'bulb', home: [840, 120] });
      const st = {};
      const slotT = (kind, xy, box) => K.target(null, [xy[0] - 40, xy[1] - 45, 80, 90], { label: kind === 'cell' ? 'the cell gap' : 'the bulb gap', accept: it => it === cell || it === bulb, take: async it => {
        if (it.kind !== kind) return api.slip(`The ${it.kind} goes in the other gap.`), false;
        await K.tween(it, xy, 150); it.lock = true; st[kind] = 1; box.setAttribute('opacity', 0); tone('clink');
        api.say(st.cell && st.bulb ? 'The circuit is complete except for the switch. Press Switch.' : 'Good. Now the other gap.'); return true; } });
      const cellT = slotT('cell', [cx, cy + 100], gapA), bulbT = slotT('bulb', [cx + 100, cy], gapB);
      function flip() {
        if (!(st.cell && st.bulb)) return api.slip('The circuit has a gap. Put the cell and the bulb in first.');
        if (api.is('circuit')) return; sw.setAttribute('d', `M${cx + 200} ${cy + 80}v40`); tone('clink'); glow.setAttribute('opacity', .8); bulb.g.querySelector('circle').setAttribute('fill', '#FFF3B0');
        api.done('circuit', 'The switch closes the circuit, so electricity flows and the bulb lights.');
      }
      sbutton(svg, 760, 540 - 0, 120, 'Switch', flip, api, { h: 40 });
      function hint(mid) {
        if (mid === 'weigh') { const m = M.find(x => !x.done); return { from: [m.it.x, m.it.y], to: [170, 300], say: `Drag the ${m.n} mass onto the hook.` }; }
        if (mid === 'float') { const o = O.find(x => !x.done); return { from: [o.it.x, o.it.y], to: [o.x, 400], say: `Drag the ${o.n} into the water.` }; }
        if (!st.cell) return { from: [cell.x, cell.y], to: [cx, cy + 100], say: 'Drag the cell into the gap on the left.' };
        if (!st.bulb) return { from: [bulb.x, bulb.y], to: [cx + 100, cy], say: 'Drag the bulb into the gap at the top.' };
        return { from: [820, 560], to: [820, 560], say: 'Press Switch.' };
      }
      async function put(it, t, xy, hand) { if (hand) await hand([it.x, it.y], xy); it.place(...xy); if (!(await t.take(it))) it.back(); await api.wait(250); }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the forces workshop!'); await cue(0, 2400);
        await say('Goal one. Hang each mass on the forcemeter. One kilogram weighs about ten newtons.'); for (const [i, m] of M.entries()) await put(m.it, hookT, [170, 300], i ? null : a.hand); await cue(1, 600);
        await say('Goal two. Put each object in the water. Does it float or sink?'); for (const [i, o] of O.entries()) await put(o.it, tankT, [o.x, 400], i ? null : a.hand); await cue(2, 600);
        await say('Goal three. Put the cell and the bulb in the gaps, then close the switch.'); await put(cell, cellT, [cx, cy + 100], (f, t) => a.hand(f, t, cell)); await put(bulb, bulbT, [cx + 100, cy], (f, t) => a.hand(f, t, bulb)); a.say('Press Switch to close the circuit.'); await api.wait(1000); await a.hand([820, 560]); flip(); await cue(3, 1500);
      }
      async function auto() { for (const m of M) await put(m.it, hookT, [170, 300]); for (const o of O) await put(o.it, tankT, [o.x, 400]); await put(cell, cellT, [cx, cy + 100]); await put(bulb, bulbT, [cx + 100, cy]); flip(); }   // tests only
      const report = () => ['Weight is a force measured in newtons: 1 kg weighs about 10 N on Earth.', 'Wood and apples float because upthrust balances their weight; coins and stones sink.', 'A bulb only lights when the circuit is complete and the switch is closed.'];
      return { hint, demo, auto, report };
    }
  });
})();
