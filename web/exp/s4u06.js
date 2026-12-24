/* Stage 4 · Unit 6 · Electricity – unit experiment: conductor tester, more cells, more bulbs */
(function () {
  const { sorter, dragKit, slider, tone } = CamExp.kit;
  CamExp.add('stage4-unit06', {
    title: 'Circuit tester',
    aim: 'Put objects in a circuit tester to find conductors and insulators, then change the number of cells and bulbs to see how bright the bulbs are.',
    goal: 'find conductors and insulators, and predict how cells and bulbs change brightness.',
    video: 'media/xpv/s4u06-guide.mp4', poster: 'media/xpv/s4u06-guide.jpg',
    brief: {
      task: 'Electricity flows through conductors but not insulators. More cells make a bulb brighter; more bulbs share the energy and are dimmer.',
      todo: ['Drag each object to Conductor or Insulator – the tester bulb shows you.', 'Slide the cells from 1 to 3.', 'Slide the bulbs from 1 to 3.'],
      nottodo: ['Use mains electricity or plug sockets.', 'Put water near real electrics.']
    },
    start: 'Goal 1: which objects let electricity through?',
    missions: [
      { id: 'conduct', short: 'Conductors', t: 'Test six objects', how: 'Drag each object to Conductor or Insulator.' },
      { id: 'cells', short: 'More cells', t: 'Try 1 and 3 cells', how: 'Slide the number of cells to 1, then 3.' },
      { id: 'bulbs', short: 'More bulbs', t: 'Try 1 and 3 bulbs', how: 'Slide the number of bulbs to 1, then 3.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A circuit tester with a bulb, then circuits with sliders for cells and bulbs' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const P = [0, 1, 2].map(i => add(S('g', i ? { style: 'display:none' } : {})));
      const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none');
      const into = (g, f) => { const n = svg.childNodes.length, r = f(); while (svg.childNodes.length > n) g.append(svg.childNodes[n]); return r; };   // build a kit widget on svg, then move it into a panel
      const row = n => Array.from({ length: n }, (_, i) => [480 - (n - 1) * 72 + i * 144, 520]);
      const bulb = (g, x, y) => { const gl = S('circle', { cx: x, cy: y, r: 34, fill: '#FFE07A', opacity: 0 }); g.append(gl, S('circle', { cx: x, cy: y, r: 18, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: `M${x - 7} ${y + 4}l4 -8l3 8l4 -8l3 8`, fill: 'none', stroke: '#8A94A6', 'stroke-width': 2 })); return gl; };
      // tester at the top: cell, bulb and a gap between two clips; the object is held in the gap and the bulb lights only if it closes the circuit
      P[0].append(S('path', { d: 'M426 140H340V60H640V140H534', fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }), S('rect', { x: 460, y: 48, width: 40, height: 24, fill: '#F0A35E', stroke: '#2F3B57', 'stroke-width': 2 }));
      const tg = bulb(P[0], 640, 100); P[0].append(...[426, 534].map(x => S('circle', { cx: x, cy: 140, r: 6, fill: '#2F3B57' })), S('text', { x: 682, y: 106, class: 'xp-sm2' }, 'tester bulb'));
      const gapT = S('text', { x: 480, y: 145, 'text-anchor': 'middle', class: 'xp-sm2' }, 'gap'); P[0].append(gapT);
      const flash = async t => { const on = t.bin === 'c', o = S('g', {}, S('rect', { x: 426, y: 122, width: 108, height: 36, rx: 8, fill: t.col, stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: 480, y: 145, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, t.n)); gapT.textContent = ''; P[0].append(o);
        await api.wait(250); tg.setAttribute('opacity', on ? .9 : 0); if (on) tone('clink'); await api.wait(800); tg.setAttribute('opacity', 0); o.remove(); gapT.textContent = 'gap'; };
      const A = sorter(svg, api, K, { g: P[0], mid: 'conduct', msg: 'Metals like the coin, key and foil conduct electricity. Plastic, wood and rubber are insulators.', r: 26,
        bins: [{ id: 'c', label: 'Conductor (bulb lights)', x: 60, y: 180, w: 400, h: 260, fill: '#FFF6CC' }, { id: 'i', label: 'Insulator (bulb stays off)', x: 500, y: 180, w: 400, h: 260 }],
        items: [{ n: 'coin', bin: 'c', col: '#E7C04E' }, { n: 'plastic ruler', bin: 'i', col: '#9FD8DF' }, { n: 'key', bin: 'c', col: '#B8B0A8' }, { n: 'wooden sticks', art: 'chopsticks', bin: 'i', col: '#F3E3C8' }, { n: 'foil', bin: 'c', col: '#E6ECF4' }, { n: 'rubber', bin: 'i', col: '#F2A7B8' }],
        homes: row(6), why: t => { flash(t); return t.bin === 'c' ? `The bulb lit up – the ${t.n} is a conductor.` : `The bulb stayed off – the ${t.n} is an insulator.`; },
        on: t => flash(t), after: () => setTimeout(() => show(1), 1300) });
      // cells and bulbs circuits
      function circuit(g, n, of) {
        g.append(S('rect', { x: 200, y: 120, width: 560, height: 260, fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }));
        const cells = [0, 1, 2].map(i => { const c = S('rect', { x: 330 + i * 60, y: 362, width: 50, height: 36, rx: 4, fill: '#F0A35E', stroke: '#2F3B57', 'stroke-width': 2 }); g.append(c); return c; });
        const bulbs = [0, 1, 2].map(i => { const gg = S('g', {}); g.append(gg); return { g: gg, glow: bulb(gg, 400 + i * 80, 120) }; });
        // every bulb in a closed circuit is lit, so its halo is always wider than the bulb (r 18)
        return (c, b) => { cells.forEach((x, i) => x.style.display = i < c ? '' : 'none'); bulbs.forEach((x, i) => { x.g.style.display = i < b ? '' : 'none'; const k = Math.sqrt(c / b); x.glow.setAttribute('opacity', Math.min(1, .6 * k)); x.glow.setAttribute('r', 18 + 12 * k); }); };
      }
      const set1 = circuit(P[1]); const set2 = circuit(P[2]);
      const seen1 = new Set(), seen2 = new Set();
      const s1 = into(P[1], () => slider(svg, 300, 500, 360, 1, 3, 1, 2, v => { set1(v, 1); seen1.add(v); if (seen1.has(1) && seen1.has(3) && !api.is('cells')) { api.done('cells', 'More cells push more electricity round, so the bulb is brighter.'); if (!api.demoing) setTimeout(() => show(2), 1300); } }, api, { title: 'Number of cells', label: 'cells' }));
      const s2 = into(P[2], () => slider(svg, 300, 500, 360, 1, 3, 1, 2, v => { set2(1, v); seen2.add(v); if (seen2.has(1) && seen2.has(3) && !api.is('bulbs')) api.done('bulbs', 'More bulbs share the same cell, so each bulb is dimmer.'); }, api, { title: 'Number of bulbs', label: 'bulbs' }));
      s1.set(2, true); set1(2, 1); s2.set(2, true); set2(1, 2);
      function hint(mid) {
        if (mid === 'cells') { const v = seen1.has(1) ? 3 : 1; return { from: s1.knobXY(), to: s1.xyOf(v), say: `Slide to ${v} cell${v > 1 ? 's' : ''}.` }; }
        if (mid === 'bulbs') { const v = seen2.has(1) ? 3 : 1; return { from: s2.knobXY(), to: s2.xyOf(v), say: `Slide to ${v} bulb${v > 1 ? 's' : ''}.` }; }
        return A.hint();
      }
      async function slide(s, to, hand) { if (hand) await hand(s.knobXY(), s.xyOf(to)); while (s.value !== to) { s.set(s.value + (to > s.value ? 1 : -1)); await api.wait(450); } }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Hello! Let us test some circuits.'); await cue(0, 2200);
        await say('Goal one. If the tester bulb lights up, the object is a conductor. Metals conduct. Plastic, wood and rubber do not.'); await A.all(a.hand); await cue(1, 1500);
        await say('Goal two. Add more cells and the bulb gets brighter.'); await slide(s1, 1, a.hand); await slide(s1, 3); await cue(2, 1700);
        show(2); await say('Goal three. Add more bulbs and they share the energy, so each one is dimmer.'); await slide(s2, 1, a.hand); await slide(s2, 3); await cue(3, 1500);
      }
      async function auto() { await A.all(); await api.wait(1500); await slide(s1, 1); await slide(s1, 3); await api.wait(1500); await slide(s2, 1); await slide(s2, 3); }   // tests only
      const report = () => ['Metals conduct electricity; plastic, wood and rubber are insulators.', 'More cells make a bulb brighter.', 'More bulbs in the same circuit make each one dimmer.'];
      return { hint, demo, auto, report };
    }
  });
})();
