/* Stage 9 · Unit 10 · Thermal energy transfer – unit experiment: cooling curves with different insulation */
(function () {
  const { tone, dragKit, slider, thermometer, graph, notebook } = CamExp.kit;
  CamExp.add('stage9-unit10', {
    title: 'Keep it hot',
    aim: 'Wrap beakers of hot water in different materials, record how they cool for 20 minutes, and find the best thermal insulator.',
    goal: 'compare thermal insulators using cooling curves.',
    video: 'media/xp/s9u10-guide.mp4', poster: 'media/xp/s9u10-guide.jpg',
    brief: {
      task: 'Three beakers hold the same amount of water at 80 °C. Leave beaker A unwrapped as the control. Wrap B in aluminium foil and C in cotton wool. Then watch how quickly each one transfers thermal energy to the room.',
      todo: ['Drag the foil onto beaker B and the cotton wool onto beaker C.', 'Move the time slider to 20 minutes and watch the cooling curves.', 'Drag the "best insulator" ribbon onto the beaker that stayed hottest.'],
      nottodo: ['Read the thermometers – the readings are shown.', 'Draw the graph – it plots itself.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: wrap two of the beakers. Leave A as the control.',
    missions: [
      { id: 'wrap', short: 'Wrap the beakers', t: 'Wrap beakers B and C', how: 'Drag the foil onto beaker B and the cotton wool onto beaker C. Leave beaker A bare.' },
      { id: 'cool', short: 'Record cooling', t: 'Record the temperatures for 20 minutes', how: 'Drag the time slider to 20 minutes.' },
      { id: 'best', short: 'Best insulator', t: 'Find the best insulator', how: 'Drag the ribbon onto the beaker that cooled most slowly.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Three beakers of hot water with thermometers, foil and cotton wool to wrap them, a time slider and a graph of cooling curves' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Beaker', 'Start', 'After 20 min', 'Drop']);
      const B = [{ id: 'A', n: 'no cover', k: .075, col: '#E2231A' }, { id: 'B', n: 'foil', k: .05, col: '#2363AE' }, { id: 'C', n: 'cotton wool', k: .022, col: '#2E8B3E' }];
      const T = (b, t) => Math.round((20 + 60 * Math.exp(-b.k * t)) * 10) / 10;
      B.forEach((b, i) => {
        b.x = 110 + i * 160; b.cover = null;
        add(S('path', { d: `M${b.x - 44} 330v150h88v-150`, fill: '#BFE3F7', 'fill-opacity': .7, stroke: '#2F3B57', 'stroke-width': 3 }));
        b.wrap = add(S('g'));
        b.th = thermometer(svg, b.x + 10, 200, 150, 0, 100); b.th.set(80);
        add(S('text', { x: b.x, y: 500, 'text-anchor': 'middle', class: 'xp-lbl2', style: `fill:${b.col}!important` }, 'beaker ' + b.id));
        b.lbl = add(S('text', { x: b.x, y: 516, 'text-anchor': 'middle', class: 'xp-sm2' }, i ? 'not wrapped yet' : 'control: no cover'));
      });
      const steamG = add(S('g', {}, ...B.map((b, i) => S('path', { d: `M${b.x - 20} 320q-6 -12 0 -24t0 -24`, fill: 'none', stroke: '#C9D3E0', 'stroke-width': 3, class: 'xp-steam', style: `animation-delay:${i * .3}s` }))));
      const mat = (n, art, home) => { const it = K.item(add(S('g', {}, ...art)), { label: n, kind: n, home }); add(S('text', { x: home[0], y: home[1] + 44, 'text-anchor': 'middle', class: 'xp-sm2' }, n)); return it; };
      const foil = mat('foil', [S('path', { d: 'M-30 -24l20 -6l16 8l22 -4l4 40l-18 8l-26 -4l-18 2z', fill: '#DCE3EA', stroke: '#8A94A6', 'stroke-width': 2 })], [140, 90]);
      const wool = mat('cotton wool', [...[[-14, 0], [0, -10], [14, 0], [0, 10], [-6, 2], [8, 4]].map(([x, y]) => S('circle', { cx: x, cy: y, r: 13, fill: '#fff', stroke: '#C9D3E0' }))], [280, 90]);
      const wrapArt = n => n === 'foil' ? S('rect', { x: -50, y: 0, width: 100, height: 150, fill: '#DCE3EA', opacity: .85, stroke: '#8A94A6', 'stroke-width': 2 }) : S('rect', { x: -52, y: 0, width: 104, height: 150, rx: 14, fill: '#fff', opacity: .92, stroke: '#C9D3E0', 'stroke-width': 4, 'stroke-dasharray': '2 5' });
      const beakT = B.map(b => K.target(null, [b.x - 70, 180, 140, 330], { label: 'beaker ' + b.id, accept: it => it.kind === 'foil' || it.kind === 'cotton wool' || it.kind === 'ribbon', take: async it => {
        if (it.kind === 'ribbon') { if (!api.is('cool')) return api.slip('Record the cooling for 20 minutes first.'), false; if (b.id !== 'C') return api.slip(`Beaker ${b.id} cooled faster. Look for the curve that stays highest.`), false; await K.tween(it, [b.x, 170], 200); it.lock = true; tone('clink'); api.done('best', 'Cotton wool traps air, a poor conductor, so it is the best insulator here.'); return true; }
        if (st.t > 0) return api.slip('The test has started – press Start again to change the covers.'), false;
        if (b.id === 'A') return api.slip('Leave beaker A bare: it is the control, so you can compare.'), false;
        const want = b.id === 'B' ? 'foil' : 'cotton wool';
        if (it.kind !== want) return api.slip(`The plan is foil on beaker B and cotton wool on beaker C.`), false;
        await K.tween(it, [b.x, 360], 200); it.g.style.display = 'none'; b.wrap.setAttribute('transform', `translate(${b.x} 330)`); b.wrap.append(wrapArt(it.kind)); b.cover = it.kind; b.lbl.textContent = it.kind; tone('clink');
        if (B[1].cover && B[2].cover) api.done('wrap', 'Same water, same start temperature – only the cover is different. Now let time pass.');
        return true; } }));
      const G = graph(svg, 600, 60, 320, 260, [0, 20], [20, 80], { xl: 'time (minutes)', yl: 'temperature (°C)', line: false });
      const lines = B.map(b => add(S('polyline', { fill: 'none', stroke: b.col, 'stroke-width': 3 })));
      const st = { t: 0 };
      const tS = slider(svg, 600, 410, 270, 0, 20, 2, 0, v => {
        if (!api.is('wrap')) { tS.set(0, true); return api.slip('Wrap beakers B and C first.'); }
        if (v < st.t) { tS.set(st.t, true); return; } st.t = v;
        B.forEach((b, i) => { b.th.set(T(b, v)); const pts = []; for (let t = 0; t <= v; t += 2) pts.push(G.P(t, T(b, t)).join(',')); lines[i].setAttribute('points', pts.join(' ')); nb.row(b.id, ['beaker ' + b.id + ' (' + (b.cover || 'no cover') + ')', '80 °C', v >= 20 ? T(b, 20) + ' °C' : null, v >= 20 ? Math.round((80 - T(b, 20)) * 10) / 10 + ' °C' : null]); });
        steamG.setAttribute('opacity', 1 - v / 25); tone('drip');
        if (v >= 20) api.done('cool', 'Which beaker stayed hottest?');
      }, api, { title: 'time', label: 'time', unit: ' min' });
      const ribbon = K.item(add(S('g', {}, S('path', { d: 'M-60 -16h120l-12 16l12 16h-120l12 -16z', fill: '#FFD84D', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: 5, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, 'best insulator'))), { label: 'best insulator ribbon', kind: 'ribbon', home: [760, 480] });
      function hint(mid) {
        if (mid === 'wrap') return !B[1].cover ? { from: [foil.x, foil.y], to: [B[1].x, 360], say: 'Drag the foil onto beaker B.' } : { from: [wool.x, wool.y], to: [B[2].x, 360], say: 'Drag the cotton wool onto beaker C.' };
        if (mid === 'cool') return { from: tS.knobXY(), to: tS.xyOf(20), say: 'Drag the time slider to 20 minutes.' };
        return { from: [ribbon.x, ribbon.y], to: [B[2].x, 250], say: 'Drag the ribbon onto the beaker whose curve stays highest.' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Which material keeps hot water hot for longest? You will compare three beakers.'); await cue(0, 3500);
        await say('Goal one. Leave beaker A bare as the control. Wrap beaker B in foil and beaker C in cotton wool.'); await a.hand([foil.x, foil.y], [B[1].x, 360]); await beakT[1].take(foil); await a.hand([wool.x, wool.y], [B[2].x, 360]); await beakT[2].take(wool); await cue(1, 600);
        await say('Goal two. Let twenty minutes pass, and watch the cooling curves.'); await a.hand(tS.knobXY(), tS.xyOf(20)); for (let v = 2; v <= 20; v += 2) { tS.set(v); await api.wait(220); } await cue(2, 600);
        await say('Goal three. The best insulator keeps the water hottest. Its curve stays highest.'); await a.hand([ribbon.x, ribbon.y], [B[2].x, 250]); await cue(3, 2000);
      }
      async function auto() { await beakT[1].take(foil); await beakT[2].take(wool); tS.set(20); await beakT[2].take(ribbon); }   // tests only
      const report = () => [`After 20 minutes: no cover ${T(B[0], 20)} °C, foil ${T(B[1], 20)} °C, cotton wool ${T(B[2], 20)} °C.`, 'Thermal energy is transferred from hot water to the cooler room by conduction, convection, radiation and evaporation.', 'Cotton wool traps air, which is a poor conductor, so it reduces the transfer – it is a good insulator.'];
      return { hint, demo, auto, report };
    }
  });
})();
