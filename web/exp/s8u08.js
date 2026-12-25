/* Stage 8 · Unit 8 · Forces and motion – unit experiment: speed with light gates, and balancing moments on a seesaw */
(function () {
  const { tone, dragKit, sbutton, slider, notebook } = CamExp.kit;
  CamExp.add('stage8-unit08', {
    title: 'Speed and turning forces',
    aim: 'Measure the speed of a toy car with two light gates, see how the ramp height changes it, and balance a seesaw using moments.',
    goal: 'measure speed with light gates and balance moments on a seesaw.',
    video: 'media/xpv/s8u08-guide.mp4', poster: 'media/xpv/s8u08-guide.jpg',
    brief: {
      task: 'The two light gates are 1 metre apart. A timer measures how long the car takes to pass between them, so speed = distance ÷ time. Then balance the seesaw: moment = force × distance from the pivot.',
      todo: ['Set the ramp height and press Release.', 'Try three different ramp heights.', 'Drag weights onto the right side of the seesaw until it balances.'],
      nottodo: ['Divide the numbers yourself – the speed is worked out for you.', 'Use every weight.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: press Release and watch the light gates.',
    missions: [
      { id: 'speed', short: 'Measure a speed', t: 'Measure the speed of the car', how: 'Press Release. The timer measures the time between the two gates.' },
      { id: 'heights', short: 'Try three heights', t: 'Measure the speed from three ramp heights', how: 'Change the ramp height and press Release. Do three different heights.' },
      { id: 'balance', short: 'Balance the seesaw', t: 'Balance the seesaw', how: 'The 20 N weight on the left is 0.3 m from the pivot. Drag weights onto the right side so the clockwise and anticlockwise moments are equal.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A ramp and track with two light gates and a toy car, and a seesaw with weights' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Ramp height', 'Time between gates', 'Speed']);
      // the ramp and track
      const TY = 230, G1 = 470, PXM = 300;   // 1 m = 300 px
      const ramp = add(S('path', { d: '', fill: '#C9A26B', stroke: '#7A5230', 'stroke-width': 2 })); add(S('rect', { x: 200, y: TY, width: 740, height: 10, fill: '#7A5230' }));
      [G1, G1 + PXM].forEach((x, i) => add(S('path', { d: `M${x - 12} ${TY}v-80h24v80`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }), S('path', { d: `M${x} ${TY - 70}v60`, stroke: '#E2231A', 'stroke-width': 2, 'stroke-dasharray': '4 3' }), S('text', { x, y: TY - 88, 'text-anchor': 'middle', class: 'xp-sm2' }, 'gate ' + (i + 1))));
      add(S('path', { d: `M${G1} ${TY + 30}h${PXM}`, stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: G1 + PXM / 2, y: TY + 48, 'text-anchor': 'middle', class: 'xp-sm2' }, '1.00 m'));
      const timer = add(S('text', { x: G1 + PXM / 2, y: 60, 'text-anchor': 'middle', style: 'font:700 24px monospace;fill:#2F3B57' }, '0.00 s'));
      const car = add(S('g', {}, S('rect', { x: -26, y: -22, width: 52, height: 16, rx: 6, fill: '#E2231A', stroke: '#2F3B57', 'stroke-width': 2 }), S('circle', { cx: -14, cy: -5, r: 6, fill: '#2F3B57' }), S('circle', { cx: 14, cy: -5, r: 6, fill: '#2F3B57' })));
      const st = { h: 20, busy: false, runs: {} };
      const topXY = () => [50, TY - st.h * 3];
      const drawRamp = () => { const [x, y] = topXY(); ramp.setAttribute('d', `M${x - 10} ${y}L200 ${TY}V${TY + 10}H${x - 10}z`); car.setAttribute('transform', `translate(${x + 20} ${y + 6}) rotate(${Math.atan2(TY - y, 200 - x) * 180 / Math.PI})`); };
      drawRamp();
      const hS = slider(svg, 40, 300, 200, 10, 50, 10, 20, v => { if (st.busy) return hS.set(st.h, true); st.h = v; drawRamp(); }, api, { title: 'ramp height', label: 'ramp height', unit: ' cm' });
      sbutton(svg, 310, 284, 120, 'Release', () => release(), api, { h: 40 });
      async function release() {
        if (st.busy) return; st.busy = true; tone('clink');
        const v = Math.round(Math.sqrt(2 * 9.8 * st.h / 100) * .8 * 100) / 100, [x0, y0] = topXY(), ang = Math.atan2(TY - y0, 200 - x0) * 180 / Math.PI;
        const speedUp = api.demoing ? 1.6 : 1;
        await new Promise(res => { const t0 = performance.now(); const f = t => { const k = Math.min(1, (t - t0) / 700 * speedUp); car.setAttribute('transform', `translate(${x0 + 20 + (180 - x0) * k * k} ${y0 + 6 + (TY - y0 - 6) * k * k}) rotate(${ang})`); if (k < 1) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); });
        let tG = null, T = 0;
        await new Promise(res => { const t0 = performance.now(); const f = t => { const s = (t - t0) / 1000 * speedUp, x = 200 + s * v * PXM; car.setAttribute('transform', `translate(${Math.min(x, 900)} ${TY})`); if (x >= G1 && tG == null) { tG = s; tone('drip'); } if (tG != null && x < G1 + PXM) timer.textContent = (s - tG).toFixed(2) + ' s'; if (x >= G1 + PXM && !T) { T = Math.round(1 / v * 100) / 100; timer.textContent = T.toFixed(2) + ' s'; tone('drip'); } if (x < 900) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); });
        const sp = Math.round(1 / T * 100) / 100; st.runs[st.h] = sp; nb.row(st.h, [st.h + ' cm', T.toFixed(2) + ' s', `1.00 m ÷ ${T.toFixed(2)} s = ${sp.toFixed(2)} m/s`]);
        api.say(`Speed = 1.00 m ÷ ${T.toFixed(2)} s = ${sp.toFixed(2)} m/s.`, 'ok'); api.done('speed', 'Now change the ramp height and release it again.');
        if (Object.keys(st.runs).length >= 3) api.done('heights', 'The higher the ramp, the faster the car – more of its energy store becomes movement.');
        await api.wait(400); drawRamp(); st.busy = false;
      }
      // the seesaw
      const PX = 560, PY = 470, STEP = 50;   // one step = 0.1 m and 1 kg weighs 10 N, so kg × steps = moment in N m
      add(S('path', { d: `M${PX} ${PY}l-26 46h52z`, fill: '#5B6577' }), S('text', { x: PX, y: PY + 64, 'text-anchor': 'middle', class: 'xp-sm2' }, 'pivot'));
      const beam = add(S('g', {}, S('rect', { x: -5.4 * STEP, y: -8, width: 10.8 * STEP, height: 12, rx: 4, fill: '#C9A26B', stroke: '#7A5230', 'stroke-width': 2 }), ...[-5, -4, -3, -2, -1, 1, 2, 3, 4, 5].map(d => S('text', { x: d * STEP, y: 20, 'text-anchor': 'middle', style: 'font:600 11px system-ui;fill:#7A5230' }, '0.' + Math.abs(d) + (Math.abs(d) === 5 ? ' m' : '')))));
      const massG = (kg, col) => S('g', {}, S('rect', { x: -14 - kg * 3, y: -26 - kg * 6, width: 28 + kg * 6, height: 26 + kg * 6, rx: 4, fill: col, stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: -10 - kg * 3, 'text-anchor': 'middle', style: 'font:700 12px system-ui;fill:#fff' }, kg * 10 + ' N'));
      const fixed = { kg: 2, d: -3, g: add(massG(2, '#5B6577')) };
      const W = [1, 2, 3].map((kg, i) => { const it = K.item(add(massG(kg, ['#2363AE', '#2E8B3E', '#8C4F8A'][i])), { label: kg * 10 + ' N weight', kind: 'mass', home: [130 + i * 70, 500] }); it.kg = kg; it.d = null; return it; });
      let tilt = 0, raf = 0;
      const net = () => W.reduce((a, w) => a + (w.d ? w.kg * w.d : 0), fixed.kg * fixed.d);   // + = clockwise (right side down)
      const pos = d => { const a = tilt * Math.PI / 180; return [PX + d * STEP * Math.cos(a), PY - 14 + d * STEP * Math.sin(a)]; };
      function frame() {
        const want = Math.max(-12, Math.min(12, net() * 2)); tilt += (want - tilt) * .12;
        beam.setAttribute('transform', `translate(${PX} ${PY - 8}) rotate(${tilt})`);
        const f = pos(fixed.d); fixed.g.setAttribute('transform', `translate(${f[0]} ${f[1]}) rotate(${tilt})`);
        W.forEach(w => { if (w.d && !w.drag) { const p = pos(w.d); w.place(p[0], p[1]); w.g.setAttribute('transform', `translate(${p[0]} ${p[1]}) rotate(${tilt})`); } });
        raf = requestAnimationFrame(frame);
      }
      raf = requestAnimationFrame(frame);
      W.forEach(w => { w.pick = () => { w.d = null; }; });
      const beamT = K.target(null, [PX - 5.5 * STEP, PY - 120, 11 * STEP, 160], { label: 'the seesaw', accept: it => it.kind === 'mass', at: () => [1, 2, 3, 4, 5, 0, -1, -2, -3, -4, -5].map(d => [d ? `0.${Math.abs(d)} m on the ${d > 0 ? 'right' : 'left'}` : 'the pivot', [PX + (d - .5) * STEP, PY - 120, STEP, 160]]), take: async it => {
        const d = Math.round((it.x - PX) / STEP);
        if (d === 0 || Math.abs(d) > 5) return api.slip('Put the weight on one of the marks on the beam.'), false;
        if (d < 0) return api.slip('Put the weights on the right side, to balance the 20 N on the left.'), false;
        if (W.some(w => w !== it && w.d === d)) return api.slip('That mark already has a weight.'), false;
        it.d = d; tone('clink');
        const n = net(), left = fixed.kg * 3, right = left + n;
        if (n === 0) api.done('balance', `Balanced! Anticlockwise moment: 20 N × 0.3 m = 6 N m. Clockwise moment: ${W.filter(w => w.d).map(w => w.kg * 10 + ' N × 0.' + w.d + ' m').join(' + ')} = 6 N m.`);
        else api.say(`Clockwise moment ${right} N m, anticlockwise moment ${left} N m. ${n > 0 ? 'Too much on the right – move a weight closer to the pivot.' : 'Not enough on the right – add a weight or move it further out.'}`);
        return true; } });
      function hint(mid) {
        if (mid === 'speed') return { from: [370, 304], say: 'Press Release.' };
        if (mid === 'heights') return st.runs[st.h] != null ? { from: hS.knobXY(), to: hS.xyOf(st.h >= 40 ? 10 : st.h + 20), say: 'Choose a new ramp height, then press Release.' } : { from: [370, 304], say: 'Press Release.' };
        const w3 = W[2]; return { from: [w3.x, w3.y - 20], to: pos(2), say: 'Try the 30 N weight at 0.2 m: 30 × 0.2 = 6, the same as 20 × 0.3.' };
      }
      const untilFree = async () => { while (st.busy) await api.wait(60); };
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. You will measure the speed of a car with light gates, and then balance a seesaw.'); await cue(0, 3800);
        await say('Goal one. Press Release. The timer starts at gate one and stops at gate two. Speed is distance divided by time.'); await a.hand([370, 304]); release(); await untilFree(); await cue(1, 600);
        await say('Goal two. Try a higher ramp. The higher the ramp, the faster the car goes.'); await a.hand(hS.knobXY(), hS.xyOf(50)); hS.set(50); release(); await untilFree(); await cue(2, 600);
        await say('Goal three. Balance the seesaw. Moment = force × distance from the pivot. 20 N × 0.3 m = 6 N m, so try 30 N at 0.2 m.'); await a.hand([W[2].x, W[2].y - 20], pos(2)); W[2].place(...pos(2)); await beamT.take(W[2]); await cue(3, 2000);
      }
      async function auto() {   // tests only: reach every goal
        for (const h of [20, 40, 10]) { hS.set(h); await release(); }
        W[2].place(...pos(2)); await beamT.take(W[2]);
      }
      const report = () => ['Speed = distance ÷ time. Light gates measure time far more precisely than a stopwatch.', 'The higher the ramp, the higher the speed at the bottom.', 'A seesaw balances when the clockwise moment equals the anticlockwise moment: force × distance on each side.'];
      return { hint, demo, auto, report, stop: () => cancelAnimationFrame(raf) };
    }
  });
})();
