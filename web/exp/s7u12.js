/* Stage 7 · Unit 12 · Electricity – unit experiment: build a circuit, measure the current, change the number of cells */
(function () {
  const { tone, dragKit, notebook } = CamExp.kit;
  CamExp.add('stage7-unit12', {
    title: 'Build a circuit',
    aim: 'Build a circuit that lights a bulb, measure the current with an ammeter, and find out how the number of cells changes the current.',
    goal: 'build a series circuit, measure current, and change the number of cells.',
    video: 'media/xp/s7u12-guide.mp4', poster: 'media/xp/s7u12-guide.jpg',
    brief: {
      task: 'The circuit board has four gaps. Fill them to make a complete loop so the bulb lights. Then swap in an ammeter to measure the current, and try one, two and three cells.',
      todo: ['Put a cell in the cell holder, and a bulb, a switch and a wire in the other gaps. Tap the switch to close it.', 'Swap the wire for the ammeter to measure the current.', 'Add or remove cells (tap a cell to take it out) and measure the current with 1, 2 and 3 cells.'],
      nottodo: ['Draw the circuit diagram.', 'Calculate the current – the ammeter measures it.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: fill all four gaps and close the switch.',
    missions: [
      { id: 'build', short: 'Light the bulb', t: 'Build a circuit that lights the bulb', how: 'Drag a cell into the cell holder. Drag the bulb, the switch and the wire into the other gaps. Tap the switch to close it.' },
      { id: 'amm', short: 'Measure the current', t: 'Measure the current', how: 'Drag the ammeter into the gap where the wire is. It goes in series, in the loop.' },
      { id: 'cells', short: 'Change the cells', t: 'Measure the current with 1, 2 and 3 cells', how: 'Drag more cells into the holder, or tap a cell to take it out. Read the ammeter each time.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A circuit board with four gaps, and a box of parts: cells, a bulb, a switch, a wire and an ammeter' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      add(S('rect', { x: 240, y: 70, width: 580, height: 420, rx: 20, fill: '#E9F2E4', stroke: '#9CB98A', 'stroke-width': 2 }), S('rect', { x: 16, y: 40, width: 200, height: 480, rx: 14, fill: '#EFE6D8', stroke: '#B89A74', 'stroke-width': 2 }), S('text', { x: 116, y: 30, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'parts'));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Cells', 'Current (A)', 'Bulb']);
      // the loop of wire, with four gaps
      const SL = [{ x: 420, y: 130, cell: true, name: 'the cell holder' }, { x: 660, y: 130, name: 'the top-right gap' }, { x: 420, y: 430, name: 'the bottom-left gap' }, { x: 660, y: 430, name: 'the bottom-right gap' }];
      add(S('path', { d: 'M300 130H340M500 130H612M708 130H770V430H708M612 430H468M372 430H300V130', fill: 'none', stroke: '#2F3B57', 'stroke-width': 5, 'stroke-linejoin': 'round' }));
      add(S('rect', { x: 340, y: 120, width: 160, height: 20, rx: 6, fill: '#C9D3E0', stroke: '#8A94A6', 'stroke-width': 2 }));   // the cell holder
      SL.forEach((s, i) => { s.i = i; s.items = []; s.mark = add(S('rect', { x: s.x - 80, y: s.y - 30, width: 160, height: 60, rx: 10, fill: 'none', stroke: '#9AA6B8', 'stroke-dasharray': '6 5', 'stroke-width': 2 })); add(S('text', { x: s.x, y: s.y + (s.y < 300 ? -40 : 52), 'text-anchor': 'middle', class: 'xp-sm2' }, s.cell ? 'cell holder (up to 3 cells)' : 'gap')); });
      // the parts
      const lead = w => S('path', { d: `M${-w} 0h${w * 2}`, stroke: '#2F3B57', 'stroke-width': 4 });
      const mk = (kind, label, home, art) => { const it = K.item(add(S('g', {}, S('rect', { x: -60, y: -26, width: 120, height: 52, fill: '#fff', 'fill-opacity': .01 }), ...art)), { label, kind, home }); it.slot = null; return it; };
      const cells = [0, 1, 2].map(k => mk('cell', 'cell', [116, 80 + k * 56], [lead(26), S('rect', { x: -26, y: -14, width: 46, height: 28, rx: 4, fill: '#F2A541', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: 20, y: -7, width: 8, height: 14, fill: '#8A94A6' }), S('text', { x: -2, y: 5, 'text-anchor': 'middle', class: 'xp-sm2' }, '1.5 V')]));
      const glow = S('circle', { r: 40, fill: '#FFE14D', opacity: 0 });
      const bulb = mk('bulb', 'bulb', [116, 270], [lead(46), glow, S('circle', { cy: -6, r: 18, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }), S('rect', { x: -10, y: 10, width: 20, height: 10, fill: '#8A94A6' })]);
      const lever = S('path', { d: 'M-20 0l34 -20', stroke: '#2F3B57', 'stroke-width': 4, 'stroke-linecap': 'round' });
      const sw = mk('switch', 'switch', [116, 340], [S('path', { d: 'M-46 0h26M20 0h26', stroke: '#2F3B57', 'stroke-width': 4 }), S('circle', { cx: -20, r: 4, fill: '#2F3B57' }), S('circle', { cx: 20, r: 4, fill: '#2F3B57' }), lever]); sw.closed = false;
      const wire = mk('wire', 'wire', [116, 400], [lead(50)]);
      const disp = S('text', { y: 6, 'text-anchor': 'middle', style: 'font:700 15px monospace;fill:#7CF29C' }, '0.00 A');
      const amm = mk('amm', 'ammeter', [116, 470], [lead(50), S('rect', { x: -34, y: -22, width: 68, height: 44, rx: 8, fill: '#1F2633', stroke: '#2F3B57', 'stroke-width': 2 }), disp, S('text', { y: -28, 'text-anchor': 'middle', class: 'xp-sm2' }, 'ammeter')]);
      const parts = [...cells, bulb, sw, wire, amm];
      sw.tap = () => { if (!sw.slot) return false; sw.closed = !sw.closed; lever.setAttribute('d', sw.closed ? 'M-20 0h40' : 'M-20 0l34 -20'); tone('clink'); update(); };
      parts.forEach(p => { if (p.kind !== 'switch') p.tap = () => p.slot ? unplace(p) : false; });
      function unplace(p) { const s = p.slot; s.items = s.items.filter(x => x !== p); p.slot = null; p.back(); layout(s); update(); }
      function layout(s) { s.mark.setAttribute('opacity', s.items.length ? 0 : 1); if (s.cell) s.items.forEach((c, k) => K.tween(c, [s.x - (s.items.length - 1) * 27 + k * 54, s.y], 150)); }
      const slotT = SL.map(s => K.target(null, [s.x - 90, s.y - 45, 180, 90], { label: s.name, accept: it => !!it.kind, take: async it => {
        if (it.slot === s) return false;
        if (s.cell && it.kind !== 'cell') return api.slip('This is the cell holder – only cells go here.'), false;
        if (!s.cell && it.kind === 'cell') return api.slip('Cells go in the cell holder at the top left.'), false;
        if (s.cell && s.items.length >= 3) return api.slip('The holder takes up to 3 cells.'), false;
        if (it.slot) { const o = it.slot; o.items = o.items.filter(x => x !== it); it.slot = null; layout(o); }
        if (!s.cell && s.items.length) { const old = s.items[0]; old.slot = null; s.items = []; old.back(); }
        s.items.push(it); it.slot = s; await K.tween(it, [s.x, s.y], 200); layout(s); tone('clink'); update(); return true; } }));
      parts.forEach(p => { const back = p.back; p.back = () => { if (p.slot) { const s = p.slot; s.items = s.items.filter(x => x !== p); p.slot = null; layout(s); setTimeout(update, 0); } return back(); }; });
      const seen = {};
      function update() {
        const n = SL[0].items.length, full = SL.every(s => s.items.length), lit = full && n > 0 && sw.closed && bulb.slot;
        const I = lit ? Math.round(n * 1.5 / 7.5 * 100) / 100 : 0;
        glow.setAttribute('opacity', lit ? .25 + .22 * n : 0); disp.textContent = (amm.slot ? I : 0).toFixed(2) + ' A';
        if (!lit) { if (full && !sw.closed && sw.slot) api.say('Every gap is filled. Now tap the switch to close it.'); else if (full && !bulb.slot) api.say('There is no bulb in the circuit.'); return; }
        if (!api.is('build')) api.done('build', 'The loop is complete, so current flows and the bulb lights. Now measure the current.');
        if (amm.slot) {
          if (!api.is('amm')) api.done('amm', `The ammeter reads ${I.toFixed(2)} A. Now change the number of cells.`);
          seen[n] = I; nb.row(n, [n, I.toFixed(2), ['', 'dim', 'bright', 'very bright'][n]]);
          if (api.is('amm') && Object.keys(seen).length >= 3) api.done('cells', 'More cells push a bigger current around the circuit, so the bulb is brighter.');
          else if (api.is('amm')) api.say(`${n} cell${n > 1 ? 's' : ''}: ${I.toFixed(2)} A.`);
        }
      }
      function hint(mid) {
        if (mid === 'build') {
          if (!SL[0].items.length) return { from: [cells[0].x, cells[0].y], to: [SL[0].x, SL[0].y], say: 'Drag a cell into the cell holder.' };
          const gap = SL.find(s => !s.cell && !s.items.length);
          if (gap) { const p = [bulb, sw, wire].find(x => !x.slot) || amm; return { from: [p.x, p.y], to: [gap.x, gap.y], say: `Drag the ${p.label} into the gap.` }; }
          if (!bulb.slot) return { from: [bulb.x, bulb.y], to: [SL[1].x, SL[1].y], say: 'Swap in the bulb.' };
          return { from: [sw.x, sw.y], say: 'Tap the switch to close it.' };
        }
        if (amm.slot && sw.slot && !sw.closed) return { from: [sw.x, sw.y], say: 'Tap the switch to close it.' };
        if (mid === 'amm') { const s = wire.slot || SL.find(x => !x.cell && x.items[0] !== bulb && x.items[0] !== sw); return { from: [amm.x, amm.y], to: [s.x, s.y], say: 'Drag the ammeter into this gap, in place of the wire.' }; }
        const free = cells.find(c => !c.slot); const n = SL[0].items.length;
        return free && !seen[n + 1] ? { from: [free.x, free.y], to: [SL[0].x, SL[0].y], say: 'Add another cell to the holder.' } : { from: [SL[0].items[0].x, SL[0].items[0].y], say: 'Tap a cell to take it out, and read the ammeter again.' };
      }
      async function put(p, s, hand) { if (hand) await hand([p.x, p.y], [SL[s].x, SL[s].y]); await slotT[s].take(p); }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. You will build a circuit, measure the current, and see what more cells do.'); await cue(0, 3500);
        await say('Goal one. Put a cell in the holder, and a bulb, a switch and a wire in the other gaps. Then tap the switch to close it.');
        await put(cells[0], 0, a.hand); await put(bulb, 1, a.hand); await put(sw, 2); await put(wire, 3); await a.hand([sw.x, sw.y]); sw.tap(); await cue(1, 800);
        await say('Goal two. Swap the wire for the ammeter. It measures the current flowing around the loop, in amps.'); await put(amm, 3, a.hand); await cue(2, 800);
        await say('Goal three. Add more cells and read the ammeter each time. More cells, more current, and a brighter bulb.'); await put(cells[1], 0, a.hand); await api.wait(700); await put(cells[2], 0); await cue(3, 1500);
      }
      async function auto() {   // tests only: reach every goal
        await put(cells[0], 0); await put(bulb, 1); await put(sw, 2); await put(wire, 3); sw.tap(); await put(amm, 3); await put(cells[1], 0); await put(cells[2], 0);
      }
      const report = () => [`1 cell: ${(0.2).toFixed(2)} A. 2 cells: ${(0.4).toFixed(2)} A. 3 cells: ${(0.6).toFixed(2)} A.`, 'A circuit only works when it is a complete loop with the switch closed.', 'An ammeter goes in series. More cells give a bigger current and a brighter bulb.'];
      return { hint, demo, auto, report };
    }
  });
})();
