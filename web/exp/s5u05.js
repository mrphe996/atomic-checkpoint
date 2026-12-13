/* Stage 5 · Unit 5 · Forces and magnetism – unit experiment: friction ramp, magnetic materials, poles */
(function () {
  const { sorter, dragKit, sbutton, tone } = CamExp.kit;
  CamExp.add('stage5-unit05', {
    title: 'Friction and magnets lab',
    aim: 'Roll a toy car onto carpet, wood and ice to compare friction, sort magnetic materials, then find which magnet poles attract and repel.',
    goal: 'compare friction on surfaces, find magnetic materials, and explain attract and repel.',
    video: 'media/xp/s5u05-guide.mp4', poster: 'media/xp/s5u05-guide.jpg',
    brief: {
      task: 'Friction is a force that slows things down. Magnets pull on some metals. Magnet poles attract or repel.',
      todo: ['Press each surface button and watch how far the car goes.', 'Drag each object to Magnetic or Not magnetic.', 'Drag each pair of poles to Attract or Repel.'],
      nottodo: ['Measure with a ruler – the marks show the distance.', 'Think all metals are magnetic – test them!']
    },
    start: 'Goal 1: test three surfaces.',
    missions: [
      { id: 'friction', short: 'Friction', t: 'Roll the car on three surfaces', how: 'Press Carpet, Wood and Ice.' },
      { id: 'magnetic', short: 'Magnetic?', t: 'Sort six objects', how: 'Drag each object to Magnetic or Not magnetic.' },
      { id: 'poles', short: 'Poles', t: 'Attract or repel?', how: 'Drag each pair of poles to Attract or Repel.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A ramp with a toy car and three surfaces, then boxes for magnetic materials and magnet poles' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const P = [0, 1, 2].map(i => add(S('g', i ? { style: 'display:none' } : {})));
      const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none');
      const into = (g, f) => { const n = svg.childNodes.length, r = f(); while (svg.childNodes.length > n) g.append(svg.childNodes[n]); return r; };   // build a kit widget on svg, then move it into a panel
      const row = n => Array.from({ length: n }, (_, i) => [480 - (n - 1) * 72 + i * 144, 500]);
      // 1 ramp
      const g = P[0], floorY = 330;
      g.append(S('path', { d: `M40 ${floorY}V140L240 ${floorY}z`, fill: '#C9965A', stroke: '#2F3B57', 'stroke-width': 3 }));
      const mat = S('rect', { x: 240, y: floorY, width: 680, height: 14, fill: '#EEF2F8', stroke: '#2F3B57' }); g.append(mat);
      for (let m = 0; m <= 6; m++) g.append(S('path', { d: `M${240 + m * 110} ${floorY + 14}v10`, stroke: '#2F3B57' }), S('text', { x: 240 + m * 110, y: floorY + 40, 'text-anchor': 'middle', class: 'xp-sm2' }, m + ' m'));
      const car = S('g', {}, S('rect', { x: -26, y: -24, width: 52, height: 18, rx: 6, fill: '#E0533B', stroke: '#2F3B57', 'stroke-width': 2 }), S('circle', { cx: -14, cy: -4, r: 6, fill: '#2F3B57' }), S('circle', { cx: 14, cy: -4, r: 6, fill: '#2F3B57' })); g.append(car);
      const res = S('text', { x: 480, y: 420, 'text-anchor': 'middle', class: 'xp-lbl2' }, ''); g.append(res);
      const SU = { Carpet: { d: 2, col: '#B5652A' }, Wood: { d: 4, col: '#E8C98A' }, Ice: { d: 6, col: '#DDF1FB' } }; const tried = {};
      const place = (x, y, r) => car.setAttribute('transform', `translate(${x} ${y}) rotate(${r})`); place(60, 158, 43.5);
      let busy = false;
      async function roll(n) {
        if (busy || api.is('friction')) return; busy = true; mat.setAttribute('fill', SU[n].col); tone('pour');
        for (let k = 0; k <= 20; k++) { place(60 + k * 9, 158 + k * 8.6, 43.5); await api.wait(25); }
        const end = 240 + SU[n].d * 110 - 20; for (let x = 240; x <= end; x += 12) { place(x, floorY, 0); await api.wait(25); }
        tried[n] = SU[n].d; res.textContent = Object.entries(tried).map(([k, v]) => `${k}: ${v} m`).join('   ·   ');
        await api.wait(500); place(60, 158, 43.5); busy = false;
        if (Object.keys(tried).length === 3) { api.done('friction', 'Carpet has the most friction, so the car stops soonest. Ice has the least.'); setTimeout(() => show(1), 1200); }
        else api.say(`On ${n.toLowerCase()} the car went ${SU[n].d} m. Try another surface.`);
      }
      const btn = {}; Object.keys(SU).forEach((n, i) => btn[n] = into(g, () => sbutton(svg, 280 + i * 150, 470, 130, n, () => roll(n), api, { h: 40 })));
      const B = sorter(svg, api, K, { g: P[1], mid: 'magnetic', msg: 'Iron and steel are magnetic. Aluminium, plastic, wood and paper are not.',
        bins: [{ id: 'y', label: 'Magnetic', x: 60, y: 70, w: 400, h: 330, fill: '#FCEAEA' }, { id: 'n', label: 'Not magnetic', x: 500, y: 70, w: 400, h: 330 }],
        items: [{ n: 'iron nail', bin: 'y', col: '#8A94A6' }, { n: 'plastic spoon', bin: 'n', col: '#9FD8DF' }, { n: 'steel paper clip', bin: 'y', col: '#C9D3E0' }, { n: 'aluminium can', bin: 'n', col: '#E6ECF4' }, { n: 'wooden pencil', bin: 'n', col: '#F5C542' }, { n: 'steel scissors', bin: 'y', col: '#B8B0A8' }],
        homes: row(6), why: t => t.bin === 'y' ? `The ${t.n} has iron in it, so the magnet pulls it.` : t.n.includes('aluminium') ? 'Aluminium is a metal, but it is not magnetic!' : `The ${t.n} is not made of iron or steel.`,
        after: () => setTimeout(() => show(2), 1200) });
      const pole = (a, b) => S => S('g', {}, S('rect', { x: -24, y: -10, width: 22, height: 20, fill: a === 'N' ? '#E0533B' : '#4F7BD8' }), S('rect', { x: 2, y: -10, width: 22, height: 20, fill: b === 'N' ? '#E0533B' : '#4F7BD8' }), S('text', { x: -13, y: 5, 'text-anchor': 'middle', style: 'font-size:12px;font-weight:700;fill:#fff' }, a), S('text', { x: 13, y: 5, 'text-anchor': 'middle', style: 'font-size:12px;font-weight:700;fill:#fff' }, b));
      const C = sorter(svg, api, K, { g: P[2], mid: 'poles', msg: 'Opposite poles attract. The same poles repel.', r: 30,
        bins: [{ id: 'a', label: 'Attract', x: 60, y: 70, w: 400, h: 330 }, { id: 'r', label: 'Repel', x: 500, y: 70, w: 400, h: 330 }],
        items: [{ n: 'N next to S', bin: 'a', col: '#fff', draw: pole('N', 'S') }, { n: 'N next to N', bin: 'r', col: '#fff', draw: pole('N', 'N') }, { n: 'S next to S', bin: 'r', col: '#fff', draw: pole('S', 'S') }, { n: 'S next to N', bin: 'a', col: '#fff', draw: pole('S', 'N') }],
        homes: row(4), why: t => t.bin === 'a' ? 'North and south are different poles – they pull together.' : 'Two of the same pole push apart.' });
      function hint(mid) {
        if (mid === 'friction') { const n = Object.keys(SU).find(x => !tried[x]); return { from: [345 + Object.keys(SU).indexOf(n) * 150, 490], to: [345 + Object.keys(SU).indexOf(n) * 150, 490], say: `Press ${n}.` }; }
        return ({ magnetic: B, poles: C })[mid].hint();
      }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome! Let us test friction and magnets.'); await cue(0, 2400);
        await say('Goal one. On carpet the car stops quickly. On ice there is very little friction, so it goes much further.'); await a.hand([345, 490], [345, 490]); for (const n of Object.keys(SU)) await roll(n); await cue(1, 1500);
        await say('Goal two. Magnets pull iron and steel, but not aluminium, plastic or wood.'); await B.all(a.hand); await cue(2, 1500);
        await say('Goal three. Opposite poles attract. The same poles repel.'); await C.all(a.hand); await cue(3, 1500);
      }
      async function auto() { for (const n of Object.keys(SU)) await roll(n); await api.wait(1300); await B.all(); await api.wait(1300); await C.all(); }   // tests only
      const report = () => ['Rough surfaces like carpet have more friction, so a car slows down sooner than on ice.', 'Only some metals (iron, steel) are magnetic; aluminium is not.', 'Opposite poles attract; the same poles repel.'];
      return { hint, demo, auto, report };
    }
  });
})();
