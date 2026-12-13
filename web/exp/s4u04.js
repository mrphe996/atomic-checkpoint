/* Stage 4 · Unit 4 · The Earth and habitats – unit experiment: layers of the Earth, a volcano, habitats */
(function () {
  const { sorter, dragKit, sbutton, tone } = CamExp.kit;
  CamExp.add('stage4-unit04', {
    title: 'Earth and habitat lab',
    aim: 'Stack the layers of the Earth in order, build up pressure until a volcano erupts, then match living things to their habitats.',
    goal: 'order the layers of the Earth, explain an eruption, and match living things to habitats.',
    video: 'media/xp/s4u04-guide.mp4', poster: 'media/xp/s4u04-guide.jpg',
    brief: {
      task: 'The Earth has layers: a thin crust, a hot mantle and a core. Melted rock (magma) can burst out of volcanoes. Living things live in habitats that suit them.',
      todo: ['Drag the layers into order from the surface to the centre.', 'Press Push magma until the volcano erupts.', 'Drag each living thing to its habitat.'],
      nottodo: ['Go near a real volcano.', 'Worry about long words – the order is what matters.']
    },
    start: 'Goal 1: stack the Earth\'s layers.',
    missions: [
      { id: 'layers', short: 'Layers', t: 'Stack the four layers', how: 'Drag crust, mantle, outer core and inner core from the surface to the centre.' },
      { id: 'volcano', short: 'Volcano', t: 'Make the volcano erupt', how: 'Press Push magma three times.' },
      { id: 'habitats', short: 'Habitats', t: 'Match six living things', how: 'Drag each living thing to Pond, Woodland or Desert.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Four layer boxes, a volcano with a button, and three habitat boxes' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const P = [0, 1, 2].map(i => add(S('g', i ? { style: 'display:none' } : {})));
      const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none');
      const into = (g, f) => { const n = svg.childNodes.length, r = f(); while (svg.childNodes.length > n) g.append(svg.childNodes[n]); return r; };   // build a kit widget on svg, then move it into a panel
      const row = n => Array.from({ length: n }, (_, i) => [480 - (n - 1) * 72 + i * 144, 500]);
      [['#8C6A3E', 300], ['#E0533B', 240], ['#F0A35E', 150], ['#F5C542', 70]].forEach(([c, r]) => P[0].append(S('circle', { cx: 0, cy: 240, r, fill: c, stroke: '#2F3B57', 'stroke-width': 2 })));
      P[0].append(S('text', { x: 360, y: 60, class: 'xp-sm2' }, 'surface ↓'), S('text', { x: 360, y: 420, class: 'xp-sm2' }, 'centre'));
      const L = ['crust', 'mantle', 'outer core', 'inner core'];
      const A = sorter(svg, api, K, { g: P[0], mid: 'layers', msg: 'Crust, mantle, outer core, inner core. The deeper you go, the hotter it gets.', r: 24,
        bins: L.map((l, i) => ({ id: l, label: String(i + 1), x: 440, y: 70 + i * 84, w: 200, h: 78, one: true })),
        items: [2, 0, 3, 1].map(i => ({ n: L[i], bin: L[i], col: ['#8C6A3E', '#E0533B', '#F0A35E', '#F5C542'][i] })),
        homes: [[760, 110], [760, 220], [760, 330], [600, 500]], why: t => `From the surface: crust, mantle, outer core, inner core. Where is the ${t.n}?`,
        after: () => setTimeout(() => show(1), 1200) });
      // volcano
      const g = P[1];
      g.append(S('path', { d: 'M180 470L400 200h60l220 270z', fill: '#8C6A3E', stroke: '#2F3B57', 'stroke-width': 3 }));
      const magma = S('rect', { x: 420, y: 470, width: 20, height: 0, fill: '#E0533B' }); g.append(magma);
      const lava = S('path', { d: 'M400 200q30 -10 60 0', fill: 'none', stroke: '#F0A35E', 'stroke-width': 10, opacity: 0, 'stroke-linecap': 'round' }); g.append(lava);
      const ash = S('g', { opacity: 0 }, ...[0, 1, 2].map(k => S('circle', { cx: 410 + k * 20, cy: 140 - k * 18, r: 26 + k * 8, fill: '#8A94A6' }))); g.append(ash);
      const meter = S('text', { x: 760, y: 260, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'Pressure: 0 of 3'); g.append(meter);
      let press = 0;
      async function pump() {
        if (api.is('volcano')) return; press++; tone('pour'); meter.textContent = `Pressure: ${press} of 3`;
        for (let k = 1; k <= 10; k++) { const h = (press - 1 + k / 10) * 90; magma.setAttribute('y', 470 - h); magma.setAttribute('height', h); await api.wait(30); }
        if (press < 3) return api.say('Magma pushes up through the cracks. Keep going!');
        lava.setAttribute('opacity', 1); lava.setAttribute('d', 'M400 200q-80 120 -150 260M460 200q80 120 150 260'); ash.setAttribute('opacity', .8);
        api.done('volcano', 'The pressure of the magma bursts through the crust: the volcano erupts lava and ash.'); setTimeout(() => show(2), 1400);
      }
      into(g, () => sbutton(svg, 680, 300, 160, 'Push magma', pump, api, { h: 44 }));
      const C = sorter(svg, api, K, { g: P[2], mid: 'habitats', msg: 'Each living thing is suited to its habitat.',
        bins: [['Pond', '#D9EBF7'], ['Woodland', '#E3F2DD'], ['Desert', '#FBF0D9']].map(([l, f], i) => ({ id: l, label: l, x: 40 + i * 300, y: 70, w: 280, h: 330, fill: f })),
        items: [{ n: 'frog', bin: 'Pond', col: '#8BC97A' }, { n: 'cactus', bin: 'Desert', col: '#6FA05A' }, { n: 'owl', bin: 'Woodland', col: '#C9965A' }, { n: 'water lily', bin: 'Pond', col: '#FBD3DC' }, { n: 'camel', bin: 'Desert', col: '#D9A86C' }, { n: 'squirrel', bin: 'Woodland', col: '#B5652A' }],
        homes: row(6), why: t => ({ Pond: `A ${t.n} needs water to live.`, Woodland: `A ${t.n} lives among the trees.`, Desert: `A ${t.n} can survive with very little water.` })[t.bin] });
      function hint(mid) { if (mid === 'volcano') return { from: [760, 322], to: [760, 322], say: 'Press Push magma.' }; return ({ layers: A, habitats: C })[mid].hint(); }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Hello! Let us dig deep into the Earth.'); await cue(0, 2400);
        await say('Goal one. From the surface: the crust, the mantle, the outer core and the inner core.'); await A.all(a.hand); await cue(1, 1500);
        await say('Goal two. Hot magma pushes up. When the pressure is too high, the volcano erupts!'); await a.hand([760, 322], [760, 322]); for (let i = 0; i < 3; i++) { await pump(); await api.wait(300); } await cue(2, 1700);
        await say('Goal three. Frogs and water lilies live in ponds, owls and squirrels in woods, camels and cactuses in deserts.'); await C.all(a.hand); await cue(3, 1500);
      }
      async function auto() { await A.all(); await api.wait(1300); for (let i = 0; i < 3; i++) await pump(); await api.wait(1600); await C.all(); }   // tests only
      const report = () => ['The Earth has a crust, a mantle, an outer core and an inner core.', 'Volcanoes erupt when magma pushes through the crust.', 'Living things live in habitats that give them what they need.'];
      return { hint, demo, auto, report };
    }
  });
})();
