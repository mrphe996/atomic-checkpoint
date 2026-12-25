/* Stage 9 · Unit 2 · Excretion – unit experiment: a kidney filter model */
(function () {
  const { tone, dragKit, sbutton, slider, press } = CamExp.kit;
  CamExp.add('stage9-unit02', {
    title: 'A model kidney',
    aim: 'Choose the right filter for a model kidney, reabsorb the useful glucose, and see how the water you drink changes your urine.',
    goal: 'model how the kidneys filter blood and make urine.',
    video: 'media/xp/s9u02-guide.mp4', poster: 'media/xp/s9u02-guide.jpg',
    brief: {
      task: 'Blood carries cells, proteins, glucose, urea and water. The kidney filters the small particles out of the blood, takes back what the body needs, and the rest becomes urine.',
      todo: ['Drag a filter into the kidney and press "Pump blood". Find the filter that keeps cells and proteins in the blood.', 'Tap each glucose particle in the filtrate to send it back into the blood.', 'Move the water slider until the urine is a healthy pale colour.'],
      nottodo: ['Learn the sizes – the key shows them.', 'Count the particles.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: choose a filter for the kidney.',
    missions: [
      { id: 'filter', short: 'Filter the blood', t: 'Filter the blood with the right filter', how: 'Drag a filter into the kidney, then press "Pump blood". Blood cells and proteins must stay in the blood.' },
      { id: 'reabsorb', short: 'Take back glucose', t: 'Reabsorb all the glucose', how: 'Tap each yellow glucose particle in the filtrate to send it back into the blood.' },
      { id: 'water', short: 'Balance the water', t: 'Make the urine a healthy pale colour', how: 'Move the water slider: how much water did the person drink today?' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A blood vessel above a model kidney filter, three filters to choose from, a pump button, a bladder and a water slider' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const TYPES = { cell: { r: 11, c: '#E2231A', n: 'blood cell' }, protein: { r: 7, c: '#8C4F8A', n: 'protein' }, glucose: { r: 5, c: '#F2C21C', n: 'glucose' }, urea: { r: 4, c: '#2E8B3E', n: 'urea' } };
      // key
      Object.entries(TYPES).forEach(([k, t], i) => add(S('circle', { cx: 40, cy: 220 + i * 34, r: t.r, fill: t.c }), S('text', { x: 60, y: 225 + i * 34, class: 'xp-sm2' }, t.n)));
      add(S('text', { x: 20, y: 200, class: 'xp-lbl2' }, 'key'));
      // vessel, kidney, tube, bladder
      add(S('rect', { x: 180, y: 70, width: 600, height: 90, rx: 40, fill: '#F7D2D2', stroke: '#B0475E', 'stroke-width': 3 }), S('text', { x: 480, y: 60, 'text-anchor': 'middle', class: 'xp-sm2' }, 'blood vessel → (blood flows this way)'));
      const KX = 480;
      add(S('path', { d: `M${KX - 70} 160h140l-20 120h-100z`, fill: '#F3D9C8', stroke: '#8C4F2A', 'stroke-width': 3 }), S('text', { x: KX + 90, y: 220, class: 'xp-sm2' }, 'kidney filter'));
      const slot = add(S('rect', { x: KX - 60, y: 164, width: 120, height: 14, fill: 'none', stroke: '#8A94A6', 'stroke-dasharray': '5 4', 'stroke-width': 2 }));
      add(S('path', { d: `M${KX - 20} 280v130M${KX + 20} 280v130`, stroke: '#8C4F2A', 'stroke-width': 3 }), S('text', { x: KX + 30, y: 350, class: 'xp-sm2' }, 'filtrate'));
      const urine = add(S('path', { d: `M${KX - 70} 410h140v60q0 40 -70 40t-70 -40z`, fill: '#F2C21C', opacity: .15, stroke: '#2F3B57', 'stroke-width': 3 }));
      add(S('text', { x: KX + 90, y: 470, class: 'xp-sm2' }, 'bladder (urine)'));
      const parts = add(S('g'));
      const F = [['large pores', 14], ['small pores', 6], ['no pores', 0]].map(([n, pore], i) => { const it = K.item(add(S('g', {}, S('rect', { x: -60, y: -7, width: 120, height: 14, rx: 3, fill: '#C9D3E0', stroke: '#2F3B57', 'stroke-width': 2 }), ...Array.from({ length: pore ? 8 : 0 }, (_, k) => S('circle', { cx: -52 + k * 15, r: pore / 2.5, fill: '#fff' })))), { label: n + ' filter', kind: 'filter', home: [820, 250 + i * 70] }); it.pore = pore; add(S('text', { x: 820, y: 280 + i * 70, 'text-anchor': 'middle', class: 'xp-sm2' }, n)); return it; });
      let cur = null; const st = { filtered: false, glucose: [] };
      const slotT = K.target(slot, [KX - 80, 150, 160, 50], { label: 'the kidney filter slot', accept: it => it.kind === 'filter', take: async it => { if (st.filtered) return false; if (cur && cur !== it) cur.back(); cur = it; await K.tween(it, [KX, 171], 200); tone('clink'); api.say(`The ${it.label} is in the kidney. Press "Pump blood".`); return true; } });
      const mk = (k, x, y) => S('circle', { cx: x, cy: y, r: TYPES[k].r, fill: TYPES[k].c });
      async function pump() {
        if (st.filtered || st.busy) return; if (!cur) return api.slip('Put a filter in the kidney first.');
        st.busy = true; parts.innerHTML = ''; tone('pour');
        const mix = ['cell', 'cell', 'cell', 'protein', 'protein', 'protein', 'glucose', 'glucose', 'glucose', 'glucose', 'urea', 'urea', 'urea', 'urea'];
        const pass = [];
        for (const [i, k] of mix.entries()) { const p = mk(k, 200, 100 + (i % 3) * 20); parts.append(p); const go = cur.pore >= TYPES[k].r; pass.push([p, k, go]); }
        await anim(pass.map(([p, k, go], i) => t => { const x = 200 + t * (go ? KX - 200 + (i % 5) * 6 - 12 : 560 + (i % 7) * 4); p.setAttribute('cx', Math.min(x, go ? KX + (i % 5) * 6 - 12 : 770)); if (go && t > .5) p.setAttribute('cy', 115 + (t - .5) * 2 * (330 + (i % 6) * 12 - 115)); }), api.demoing ? 1400 : 2200);
        const out = pass.filter(x => x[2]).map(x => x[1]); st.busy = false;
        if (out.includes('cell') || out.includes('protein')) return api.slip('Blood cells and proteins went into the urine! These pores are too big. Press Start again and try another filter.');
        if (!out.length) return api.slip('Nothing got through – waste urea is stuck in the blood. These pores are too small. Press Start again and try another filter.');
        st.filtered = true; st.glucose = pass.filter(x => x[1] === 'glucose').map(x => x[0]);
        st.glucose.forEach(g => { g.setAttribute('stroke', '#2F3B57'); press(g, 'glucose particle', e => { if (e.key && !api.demoing) reabsorb(g); }); });
        svg.addEventListener('click', e => { const p = K.pt(e), d = g => Math.hypot(g.getAttribute('cx') - p.x, g.getAttribute('cy') - p.y), g = st.glucose.filter(g => !g.back).sort((a, b) => d(a) - d(b))[0]; if (g && !api.demoing && d(g) < K.near(12, 12)) reabsorb(g); });   // the particles are tiny on a phone: a tap takes the nearest one
        api.done('filter', 'Small particles – glucose, urea and water – are filtered out. Cells and proteins stay in the blood. But glucose is useful!');
      }
      function anim(fs, ms) { return new Promise(res => { const t0 = performance.now(); const f = t => { const k = Math.min(1, (t - t0) / ms); fs.forEach(g => g(k)); if (k < 1) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); }); }
      async function reabsorb(g) {
        if (g.back) return; g.back = true; tone('clink'); const x = +g.getAttribute('cx'), y = +g.getAttribute('cy');
        await anim([t => { g.setAttribute('cx', x + t * 200); g.setAttribute('cy', y - t * (y - 120)); }], 500);
        if (st.glucose.every(x => x.back)) { urine.setAttribute('opacity', .55); api.done('reabsorb', 'All the glucose went back into the blood. Urine is urea, water and salts.'); }
      }
      sbutton(svg, 600, 476, 160, 'Pump blood', () => pump(), api, { h: 40 });
      const wS = slider(svg, 40, 470, 200, .5, 3, .5, .5, v => { if (!api.is('reabsorb')) { wS.set(.5, true); return api.slip('First filter the blood and take back the glucose.'); } const c = ['#C98A1A', '#E0A92A', '#F2C21C', '#F5D96A', '#FAEDB0', '#FDF7DD'][Math.round((v - .5) * 2)]; urine.setAttribute('fill', c); urine.setAttribute('opacity', .8); tone('drip');
        if (v >= 1.5 && v <= 2.5) api.done('water', 'Pale straw-coloured urine: the kidneys keep just the right amount of water in the body.'); else api.say(v < 1.5 ? 'Dark urine: the body is short of water, so the kidneys save it.' : 'Very pale, lots of urine: the kidneys remove the extra water.'); }, api, { title: 'water drunk today', label: 'water', unit: ' L' });
      function hint(mid) {
        if (mid === 'filter') return !cur || cur.pore !== 6 ? { from: [F[1].x, F[1].y], to: [KX, 171], say: 'Try the small-pore filter: big enough for glucose and urea, too small for cells and proteins.' } : { from: [680, 496], say: 'Press "Pump blood".' };
        if (mid === 'reabsorb') { const g = st.glucose.find(x => !x.back); return { from: [+g.getAttribute('cx'), +g.getAttribute('cy')], say: 'Tap this glucose particle to send it back into the blood.' }; }
        return { from: wS.knobXY(), to: wS.xyOf(2), say: 'Move the water slider to about 2 litres.' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. This is a model kidney. It filters the blood and makes urine.'); await cue(0, 3500);
        await say('Goal one. Choose a filter. The pores must let glucose, urea and water through, but keep blood cells and proteins in the blood.'); await a.hand([F[1].x, F[1].y], [KX, 171]); await slotT.take(F[1]); await a.hand([680, 496]); await pump(); await cue(1, 600);
        await say('Goal two. Glucose is useful, so the kidney takes it back. Tap each glucose particle to return it to the blood.'); for (const g of st.glucose) { await a.hand([+g.getAttribute('cx'), +g.getAttribute('cy')]); await reabsorb(g); } await cue(2, 600);
        await say('Goal three. Move the water slider. Drinking enough water gives pale, healthy urine.'); await a.hand(wS.knobXY(), wS.xyOf(2)); for (const v of [1, 1.5, 2]) { wS.set(v); await api.wait(400); } await cue(3, 1500);
      }
      async function auto() { await slotT.take(F[1]); await pump(); for (const g of st.glucose) await reabsorb(g); wS.set(2); }   // tests only
      const report = () => ['The kidney filters small particles (water, glucose, urea, salts) out of the blood. Blood cells and proteins are too big.', 'Useful glucose is reabsorbed into the blood. Urea, extra water and salts make urine.', 'If you drink less water, the kidneys save water and the urine is darker.'];
      return { hint, demo, auto, report };
    }
  });
})();
