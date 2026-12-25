/* Stage 9 · Unit 1 · Photosynthesis – unit experiment: pondweed bubbles and light intensity */
(function () {
  const { tone, dragKit, sbutton, graph, notebook } = CamExp.kit;
  CamExp.add('stage9-unit01', {
    title: 'Pondweed in the light',
    aim: 'Count the oxygen bubbles given off by pondweed with a lamp at different distances, plot the results, and find what limits the rate of photosynthesis.',
    goal: 'investigate how light intensity and carbon dioxide affect the rate of photosynthesis.',
    video: 'media/xp/s9u01-guide.mp4', poster: 'media/xp/s9u01-guide.jpg',
    brief: {
      task: 'Pondweed gives off bubbles of oxygen as it photosynthesises. Move the lamp along the ruler, count the bubbles for one minute at each distance, and plot the rate. Then add carbon dioxide and see what changes.',
      todo: ['Drag the lamp to a distance on the ruler and press "Count for 1 minute".', 'Measure at five different distances.', 'With the lamp close (10 cm), add sodium hydrogencarbonate (extra carbon dioxide) and count again.'],
      nottodo: ['Count the bubbles yourself – the counter does it (one minute is sped up).', 'Draw the graph – it plots itself.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: put the lamp on the ruler and count.',
    missions: [
      { id: 'one', short: 'Count the bubbles', t: 'Count the bubbles at one distance', how: 'Drag the lamp onto the ruler, then press "Count for 1 minute".' },
      { id: 'five', short: 'Five distances', t: 'Count at five different distances', how: 'Move the lamp to new distances and count again, five times in all.' },
      { id: 'co2', short: 'Find the limiting factor', t: 'Add carbon dioxide with the lamp close', how: 'Put the lamp at 10 cm. Drag the sodium hydrogencarbonate into the beaker, then count again.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A beaker of pondweed, a lamp on a ruler, a counting button, sodium hydrogencarbonate and a graph of bubbles against distance' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Distance (cm)', 'Bubbles per minute', 'Carbon dioxide']);
      const BX = 90, Z = 140, CM = 9;   // 0 cm at x=140, 9 px a cm
      const water = add(S('rect', { x: BX - 46, y: 300, width: 92, height: 200, fill: '#BFE3F7', opacity: .8 }));
      add(S('path', { d: `M${BX - 50} 280v220h100v-220`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }));
      add(S('path', { d: `M${BX} 495v-140`, stroke: '#2E8B3E', 'stroke-width': 4 }), ...[0, 1, 2, 3, 4, 5].map(k => S('ellipse', { cx: BX + (k % 2 ? 10 : -10), cy: 470 - k * 22, rx: 12, ry: 4, fill: '#3E9B4F', transform: `rotate(${k % 2 ? -30 : 30} ${BX + (k % 2 ? 10 : -10)} ${470 - k * 22})` })));
      add(S('path', { d: `M${BX} 350v-50`, stroke: '#2F3B57', 'stroke-width': 2, 'stroke-dasharray': '3 3' }), S('text', { x: BX, y: 270, 'text-anchor': 'middle', class: 'xp-sm2' }, 'pondweed'));
      const bub = add(S('g'));
      // the ruler
      add(S('rect', { x: Z, y: 470, width: 50 * CM + 20, height: 30, fill: '#FFE9A8', stroke: '#2F3B57', 'stroke-width': 2 }));
      for (let c = 0; c <= 50; c += 5) add(S('path', { d: `M${Z + c * CM} 470v${c % 10 ? 8 : 14}`, stroke: '#2F3B57', 'stroke-width': 2 }), ...(c % 10 ? [] : [S('text', { x: Z + c * CM + (c ? 0 : 9), y: 495, 'text-anchor': 'middle', class: 'xp-sm2' }, String(c))]));
      add(S('text', { x: Z + 50 * CM + 30, y: 494, class: 'xp-sm2' }, 'cm'));
      const beam = add(S('path', { d: '', fill: '#FFE14D', opacity: .2 }));
      const lamp = K.item(add(S('g', {}, S('path', { d: 'M-24 0l8 -40h32l8 40z', fill: '#5B6577', stroke: '#2F3B57', 'stroke-width': 2, transform: 'rotate(-90)' }), S('circle', { cx: -4, r: 10, fill: '#FFE14D' }), S('path', { d: 'M0 22v40', stroke: '#2F3B57', 'stroke-width': 4 }))), { label: 'lamp', kind: 'lamp', home: [700, 400] });
      add(S('text', { x: 700, y: 470, 'text-anchor': 'middle', class: 'xp-sm2' }, 'lamp'));
      const st = { d: null, co2: false, busy: false, done: {} };
      const rate = () => { const I = 400 / (st.d * st.d); return Math.round(Math.min(I * 25, st.co2 ? 58 : 30)); };
      const G = graph(svg, 680, 60, 230, 200, [0, 50], [0, 60], { xl: 'distance (cm)', yl: 'bubbles per minute', sort: true });
      const rulerT = K.target(null, [Z - 10, 360, 50 * CM + 40, 150], { label: 'the ruler', accept: it => it.kind === 'lamp', at: () => [10, 15, 20, 25, 30, 35, 40, 45, 50].map(d => [d + ' cm', [Z + (d - 2.5) * CM, 360, 5 * CM, 150]]), take: async it => {
        if (st.busy) return false;
        const d = Math.max(10, Math.min(50, Math.round((it.x - Z) / CM / 5) * 5)); st.d = d;
        await K.tween(it, [Z + d * CM, 420], 150); tone('clink'); beam.setAttribute('d', `M${Z + d * CM - 20} 410L${BX + 40} 330V500L${Z + d * CM - 20} 430z`);
        api.say(`The lamp is ${d} cm from the pondweed. Press "Count for 1 minute".`); return true; } });
      // bubbles rise at the current rate
      let last = performance.now(), acc = 0, raf = 0, counting = 0;
      function frame(now) {
        const dt = (now - last) / 1000; last = now;
        if (st.d) { acc += dt * rate() / 60 * (counting ? speed() : 1); while (acc >= 1) { acc--; const b = S('circle', { cx: BX + api.rnd(-6, 6), cy: 350, r: 4, fill: '#fff', stroke: '#7FB2D9', class: 'xp-bubble-up' }); bub.append(b); setTimeout(() => b.remove(), 1000); if (counting) { st.n++; cntT.textContent = st.n + ' bubbles'; } } }
        raf = requestAnimationFrame(frame);
      }
      const speed = () => 60 / (api.demoing ? 3 : 6);
      raf = requestAnimationFrame(frame);
      const cntT = add(S('text', { x: BX, y: 240, 'text-anchor': 'middle', class: 'xp-lbl2' }, ''));
      const cntB = sbutton(svg, 300, 40, 220, 'Count for 1 minute', () => count(), api, { h: 40 });
      async function count() {
        if (st.busy) return; if (!st.d) return api.slip('Put the lamp on the ruler first.');
        st.busy = true; st.n = 0; acc = 0; counting = 1; cntT.textContent = '0 bubbles';
        const T = api.demoing ? 3000 : 6000, t0 = performance.now(); while (performance.now() - t0 < T) { await api.wait(100); cntB.querySelector('text').textContent = 'Counting… ' + Math.ceil(60 - (performance.now() - t0) / T * 60) + ' s'; }
        counting = 0; cntB.querySelector('text').textContent = 'Count for 1 minute'; const n = rate(); cntT.textContent = n + ' bubbles';
        if (st.co2) { const [px, py] = G.P(st.d, n); add(S('circle', { cx: px, cy: py, r: 6, fill: '#E2231A' }), S('text', { x: px + 10, y: py + 4, class: 'xp-sm2', style: 'fill:#E2231A!important' }, '+CO₂')); } else G.add(st.d, n); nb.row(st.d + (st.co2 ? 'c' : ''), [st.d, n, st.co2 ? 'extra' : 'normal']); tone('clink'); st.busy = false;
        if (!st.co2) st.done[st.d] = n;
        api.done('one', `${n} bubbles in one minute at ${st.d} cm.`);
        if (Object.keys(st.done).length >= 5) api.done('five', 'The closer the lamp, the more bubbles – until about 15 cm, where the rate stops rising. Something else is limiting it.');
        if (st.co2 && st.d <= 15) api.done('co2', 'With more carbon dioxide the rate went up again. Close to the lamp, carbon dioxide – not light – was the limiting factor.');
      }
      const soda = K.item(add(S('g', {}, S('rect', { x: -22, y: -30, width: 44, height: 50, rx: 6, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: 0, 'text-anchor': 'middle', style: 'font:800 11px system-ui;fill:#2F3B57' }, 'NaHCO₃'))), { label: 'sodium hydrogencarbonate', kind: 'soda', home: [600, 120] });
      add(S('text', { x: 600, y: 160, 'text-anchor': 'middle', class: 'xp-sm2' }, 'extra carbon dioxide'));
      const beakT = K.target(null, [BX - 70, 260, 140, 250], { label: 'the beaker', accept: it => it.kind === 'soda', take: async it => {
        if (!api.is('five')) return api.slip('First measure at five distances with normal water.'), false;
        await K.tween(it, [BX, 290], 200); it.g.style.display = 'none'; st.co2 = true; water.setAttribute('fill', '#CFEFE6'); tone('pour');
        api.say('Extra carbon dioxide is dissolved in the water. Put the lamp close and count again.'); return true; } });
      function hint(mid) {
        const at = d => [Z + d * CM, 420];
        if (mid === 'one') return !st.d ? { from: [lamp.x, lamp.y], to: at(30), say: 'Drag the lamp onto the ruler.' } : { from: [410, 60], say: 'Press "Count for 1 minute".' };
        if (mid === 'five') { const d = [10, 20, 30, 40, 50, 15, 25].find(x => st.done[x] == null); return st.done[st.d] == null ? { from: [410, 60], say: 'Press "Count for 1 minute".' } : { from: [lamp.x, lamp.y], to: at(d), say: `Move the lamp to ${d} cm.` }; }
        if (!st.co2) return { from: [soda.x, soda.y], to: [BX, 380], say: 'Drag the sodium hydrogencarbonate into the beaker.' };
        return st.d > 15 ? { from: [lamp.x, lamp.y], to: at(10), say: 'Move the lamp to 10 cm.' } : { from: [410, 60], say: 'Press "Count for 1 minute".' };
      }
      async function at(d, hand) { const p = [Z + d * CM, 420]; if (hand) await hand([lamp.x, lamp.y], p); lamp.place(...p); await rulerT.take(lamp); }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Pondweed gives off bubbles of oxygen as it photosynthesises. How does light change the rate?'); await cue(0, 4000);
        await say('Goal one. Put the lamp on the ruler, and count the bubbles for one minute.'); await at(30, a.hand); await a.hand([410, 60]); await count(); await cue(1, 600);
        await say('Goal two. Move the lamp and count again, at five distances. Closer means brighter light and more bubbles.'); await at(10, a.hand); await count(); await cue(2, 600);
        await say('Goal three. Close to the lamp, the rate stops rising. Add extra carbon dioxide and see what happens.'); await a.hand([soda.x, soda.y], [BX, 380]); await cue(3, 2000);
      }
      async function auto() {   // tests only: reach every goal
        for (const d of [10, 20, 30, 40, 50]) { await at(d); await count(); }
        soda.place(BX, 380); await beakT.take(soda); await at(10); await count();
      }
      const report = () => ['The closer the lamp, the brighter the light and the faster the pondweed photosynthesised – up to a point.', 'Close to the lamp the rate levelled off: carbon dioxide became the limiting factor.', 'Adding carbon dioxide raised the rate again. carbon dioxide + water → glucose + oxygen (using light energy).'];
      return { hint, demo, auto, report, stop: () => cancelAnimationFrame(raf) };
    }
  });
})();
