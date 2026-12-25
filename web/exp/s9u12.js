/* Stage 9 · Unit 12 · Electrical circuits – unit experiment: series and parallel circuits, and Ohm's law */
(function () {
  const { tone, dragKit, sbutton, slider, notebook } = CamExp.kit;
  CamExp.add('stage9-unit12', {
    title: 'Series, parallel and resistance',
    aim: 'Measure current and voltage in series and parallel circuits with two bulbs, then measure the resistance of a mystery resistor at three voltages.',
    goal: 'measure current and voltage in series and parallel circuits, and calculate resistance.',
    video: 'media/xp/s9u12-guide.mp4', poster: 'media/xp/s9u12-guide.jpg',
    brief: {
      task: 'An ammeter (in the circuit) measures current. A voltmeter (across a component) measures voltage. Use the voltmeter on each bulb in a series circuit and in a parallel circuit, then find the resistance of a mystery resistor: resistance = voltage ÷ current.',
      todo: ['Series circuit: drag the voltmeter onto bulb A, then onto bulb B.', 'Press Parallel and measure both bulbs again.', 'Press "Mystery resistor", put the voltmeter on it, and try three supply voltages.'],
      nottodo: ['Divide the numbers yourself – resistance is worked out for you.', 'Rewire anything – the buttons do it.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: drag the voltmeter onto bulb A.',
    missions: [
      { id: 'series', short: 'Series circuit', t: 'Measure both bulbs in series', how: 'Drag the voltmeter onto bulb A, then onto bulb B. Read the ammeter too.' },
      { id: 'parallel', short: 'Parallel circuit', t: 'Measure both bulbs in parallel', how: 'Press Parallel. Drag the voltmeter onto each bulb.' },
      { id: 'ohm', short: 'Find a resistance', t: 'Measure the mystery resistor at three voltages', how: 'Press "Mystery resistor". Put the voltmeter on it, then change the supply voltage twice.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A circuit board that can show a series circuit, a parallel circuit or a mystery resistor, with an ammeter, a voltmeter to drag and a supply voltage slider' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Circuit', 'Where', 'Voltage', 'Current']);
      const st = { mode: 'series', V: 6, seen: { series: {}, parallel: {} }, ohm: {} };
      const W = { stroke: '#2F3B57', 'stroke-width': 4, fill: 'none' };
      const bulb = (x, y, id) => { const glow = S('circle', { cx: x, cy: y, r: 30, fill: '#FFE14D', opacity: 0 }); return { glow, g: S('g', {}, glow, S('circle', { cx: x, cy: y, r: 16, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: `M${x - 11} ${y - 11}l22 22M${x + 11} ${y - 11}l-22 22`, stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x, y: y - 26, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'bulb ' + id)), x, y, id }; };
      const amm = (x, y) => { const t = S('text', { x, y: y + 5, 'text-anchor': 'middle', style: 'font:700 13px monospace;fill:#7CF29C' }, ''); return { t, g: S('g', {}, S('circle', { cx: x, cy: y, r: 22, fill: '#1F2633', stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { x, y: y - 28, 'text-anchor': 'middle', class: 'xp-sm2' }, 'ammeter'), t) }; };
      const cell = S('g', {}, S('path', { d: 'M150 250v-40M150 290v40M126 250h48M138 270h24', ...W }), S('path', { d: 'M126 250h48', stroke: '#2F3B57', 'stroke-width': 4 }), S('path', { d: 'M138 290h24', stroke: '#2F3B57', 'stroke-width': 8 }));
      add(cell);
      const supTxt = add(S('text', { x: 100, y: 274, 'text-anchor': 'end', class: 'xp-lbl2' }, '6 V'));
      // series
      const sA = bulb(380, 120, 'A'), sB = bulb(580, 120, 'B'), sAm = amm(480, 420);
      const G = {
        series: add(S('g', {}, S('path', { d: 'M150 210V120H364M396 120H564M596 120H760V420H502M458 420H150V330', ...W }), sA.g, sB.g, sAm.g)),
        parallel: null, ohm: null
      };
      const pA = bulb(480, 200, 'A'), pB = bulb(480, 340, 'B'), pAm = amm(240, 120);
      G.parallel = add(S('g', {}, S('path', { d: `M150 210V120H218M262 120H700V420H150V330M320 120V420M320 200H464M496 200H700M320 340H464M496 340H700`, ...W }), pA.g, pB.g, pAm.g));
      const res = S('rect', { x: 440, y: 106, width: 80, height: 28, fill: '#F2C21C', stroke: '#2F3B57', 'stroke-width': 3 }), oAm = amm(480, 420);
      G.ohm = add(S('g', {}, S('path', { d: 'M150 210V120H440M520 120H760V420H502M458 420H150V330', ...W }), res, S('text', { x: 480, y: 92, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'mystery resistor'), oAm.g));
      const R_M = [4, 5, 8][api.rnd(0, 2)];
      // voltmeter
      const vT = S('text', { y: 6, 'text-anchor': 'middle', style: 'font:700 14px monospace;fill:#7CF29C' }, '0.0 V');
      const vm = K.item(add(S('g', {}, S('circle', { r: 26, fill: '#1F2633', stroke: '#2F3B57', 'stroke-width': 3 }), vT, S('text', { y: -32, 'text-anchor': 'middle', class: 'xp-sm2' }, 'voltmeter'))), { label: 'voltmeter', kind: 'vm', home: [860, 240] });
      const leads = add(S('path', { d: '', fill: 'none', stroke: '#C0392B', 'stroke-width': 2, 'stroke-dasharray': '6 4' }));
      function show() {
        for (const k in G) G[k].style.display = k === st.mode ? '' : 'none';
        const I = st.mode === 'series' ? st.V / 12 : st.mode === 'parallel' ? 2 * st.V / 6 : st.V / R_M;
        sAm.t.textContent = (st.V / 12).toFixed(2) + ' A'; pAm.t.textContent = (2 * st.V / 6).toFixed(2) + ' A'; oAm.t.textContent = (st.V / R_M).toFixed(2) + ' A';
        sA.glow.setAttribute('opacity', .35); sB.glow.setAttribute('opacity', .35); pA.glow.setAttribute('opacity', .8); pB.glow.setAttribute('opacity', .8);
        supTxt.textContent = st.V + ' V'; vT.textContent = '0.0 V'; leads.setAttribute('d', ''); st.on = null; vm.back(); return I;
      }
      const modeBtn = {}; [['series', 'Series'], ['parallel', 'Parallel'], ['ohm', 'Mystery resistor']].forEach(([m, t], i) => modeBtn[m] = sbutton(svg, 40 + i * 190, 470, 175, t, () => setMode(m), api, { h: 40 }));
      function setMode(m) { if (m === 'parallel' && !api.is('series')) return api.slip('Measure both bulbs in the series circuit first.'); if (m === 'ohm' && !api.is('parallel')) return api.slip('Finish the parallel circuit first.'); st.mode = m; if (m !== 'ohm') st.V = 6; vS.set(st.V, true); Object.entries(modeBtn).forEach(([k, b]) => b.querySelector('rect').setAttribute('fill', k === m ? '#FFD84D' : '#fff')); tone('clink'); show(); }
      const vS = slider(svg, 620, 470, 200, 2, 8, 2, 6, v => { if (st.mode !== 'ohm') { vS.set(6, true); return api.slip('Keep 6 V for the bulbs. You can change the supply for the mystery resistor.'); } st.V = v; supTxt.textContent = v + ' V'; oAm.t.textContent = (v / R_M).toFixed(2) + ' A'; if (st.on === 'R') measure('R'); }, api, { title: 'supply voltage', label: 'supply', unit: ' V' });
      const spots = () => st.mode === 'series' ? [['A', sA], ['B', sB]] : st.mode === 'parallel' ? [['A', pA], ['B', pB]] : [['R', { x: 480, y: 120 }]];
      function measure(id) {
        st.on = id; const I = st.mode === 'series' ? st.V / 12 : st.mode === 'parallel' ? st.V / 6 : st.V / R_M, V = st.mode === 'series' ? st.V / 2 : st.V;
        vT.textContent = V.toFixed(1) + ' V'; tone('clink'); const p = spots().find(s => s[0] === id)[1];
        leads.setAttribute('d', `M${vm.x - 10} ${vm.y + 20}Q${p.x - 30} ${p.y + 70} ${p.x - 22} ${p.y}M${vm.x + 10} ${vm.y + 20}Q${p.x + 30} ${p.y + 70} ${p.x + 22} ${p.y}`);
        if (st.mode === 'ohm') { st.ohm[st.V] = true; nb.row('o' + st.V, ['mystery resistor', 'across the resistor', st.V + ' V', `${I.toFixed(2)} A → R = ${st.V} ÷ ${I.toFixed(2)} = ${R_M} Ω`]); api.say(`Resistance = ${st.V} V ÷ ${I.toFixed(2)} A = ${R_M} Ω.`, 'ok'); if (Object.keys(st.ohm).length >= 3) api.done('ohm', `The resistance is ${R_M} Ω every time: double the voltage, double the current.`); return; }
        st.seen[st.mode][id] = true; nb.row(st.mode + id, [st.mode, 'bulb ' + id, V.toFixed(1) + ' V', (st.mode === 'series' ? st.V / 12 : 2 * st.V / 6).toFixed(2) + ' A (ammeter)']);
        api.say(st.mode === 'series' ? `Bulb ${id}: ${V} V. In series the 6 V is shared between the bulbs.` : `Bulb ${id}: ${V} V. In parallel each bulb gets the full 6 V.`, 'ok');
        if (st.seen.series.A && st.seen.series.B) api.done('series', 'Series: 3 V + 3 V = 6 V, and the same current flows everywhere. The bulbs are dim.');
        if (st.seen.parallel.A && st.seen.parallel.B) api.done('parallel', 'Parallel: each bulb gets 6 V, and the total current is bigger. The bulbs are bright.');
      }
      const vmT = K.target(null, [300, 60, 480, 340], { label: 'a component', accept: it => it.kind === 'vm', at: () => spots().map(([id, p]) => [id === 'R' ? 'the mystery resistor' : 'bulb ' + id, [p.x - 70, p.y - 60, 140, 120]]), take: async it => {
        const p = spots().reduce((a, b) => Math.hypot(b[1].x - it.x, b[1].y - it.y) < Math.hypot(a[1].x - it.x, a[1].y - it.y) ? b : a);
        await K.tween(it, [p[1].x + 70, p[1].y + 50], 200); measure(p[0]); return true; } });
      setMode('series');
      function hint(mid) {
        if (mid !== st.mode && !(mid === 'ohm' && st.mode === 'ohm')) { const m = mid === 'ohm' ? 'ohm' : mid; if (st.mode !== m) return { from: [40 + ['series', 'parallel', 'ohm'].indexOf(m) * 190 + 87, 490], say: `Press ${m === 'ohm' ? '"Mystery resistor"' : m[0].toUpperCase() + m.slice(1)}.` }; }
        if (mid === 'ohm') return st.on !== 'R' ? { from: [vm.x, vm.y], to: [480, 150], say: 'Drag the voltmeter onto the resistor.' } : { from: vS.knobXY(), to: vS.xyOf([2, 4, 8, 6].find(v => !st.ohm[v])), say: 'Change the supply voltage.' };
        const id = st.seen[st.mode].A ? 'B' : 'A', p = spots().find(s => s[0] === id)[1];
        return { from: [vm.x, vm.y], to: [p.x, p.y + 30], say: `Drag the voltmeter onto bulb ${id}.` };
      }
      async function put(id, hand) { const p = spots().find(s => s[0] === id)[1]; if (hand) await hand([vm.x, vm.y], [p.x, p.y + 30]); vm.place(p.x, p.y + 30); await vmT.take(vm); }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. An ammeter measures current. A voltmeter measures voltage across a component.'); await cue(0, 3800);
        await say('Goal one. In the series circuit, put the voltmeter across each bulb. The six volts is shared: three volts each.'); await put('A', a.hand); await api.wait(500); await put('B'); await cue(1, 600);
        await say('Goal two. Press Parallel. Now each bulb gets the full six volts, and more current flows.'); await a.hand([317, 490]); setMode('parallel'); await put('A'); await api.wait(500); await put('B'); await cue(2, 600);
        await say('Goal three. Find the resistance of the mystery resistor: voltage divided by current. Try three supply voltages.'); await a.hand([507, 490]); setMode('ohm'); await put('R', a.hand); await cue(3, 1500);
      }
      async function auto() { await put('A'); await put('B'); setMode('parallel'); await put('A'); await put('B'); setMode('ohm'); await put('R'); vS.set(2); vS.set(8); }   // tests only
      const report = () => ['Series: the voltage is shared between the bulbs (3 V + 3 V = 6 V); the current is the same everywhere.', 'Parallel: each bulb gets the full voltage, and the total current is the sum of the branch currents.', `The mystery resistor was ${R_M} Ω: resistance = voltage ÷ current, and it stayed the same at every voltage.`];
      return { hint, demo, auto, report };
    }
  });
})();
