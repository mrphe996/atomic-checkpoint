/* Stage 5 · Unit 1 · Flowering plants – unit experiment: sort plants, match seeds to how they spread, grow a seed */
(function () {
  const { sorter, dragKit } = CamExp.kit;
  CamExp.add('stage5-unit01', {
    title: 'Seed and flower lab',
    aim: 'Sort plants into flowering and non-flowering, find out how each seed travels, then give a seed what it needs to start growing.',
    goal: 'sort flowering plants, match seeds to how they spread, and find what seeds need to germinate.',
    video: 'media/xp/s5u01-guide.mp4', poster: 'media/xp/s5u01-guide.jpg',
    brief: {
      task: 'Some plants make flowers and seeds. Seeds travel away from the parent plant, then start to grow (germinate).',
      todo: ['Drag each plant into the right box.', 'Drag each seed to the way it travels.', 'Drag each card to "Seeds need" or "Not needed".'],
      nottodo: ['Read every word – the pictures help.', 'Rush – a wrong box just sends it back.']
    },
    start: 'Goal 1: which plants have flowers?',
    missions: [
      { id: 'sort', short: 'Flowers?', t: 'Sort six plants', how: 'Drag each plant into Flowering or Non-flowering.' },
      { id: 'seeds', short: 'Seeds travel', t: 'Match four seeds', how: 'Drag each seed to the way it travels.' },
      { id: 'grow', short: 'Germinate', t: 'Help the seed grow', how: 'Drag each card to Seeds need or Not needed.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Boxes to sort plants, seeds and what seeds need' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const P = [0, 1, 2].map(i => add(S('g', i ? { style: 'display:none' } : {})));
      const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none');
      const row = n => Array.from({ length: n }, (_, i) => [480 - (n - 1) * 72 + i * 144, 500]);
      const flower = c => S => S('path', { d: 'M0 -12a6 6 0 1 1 0.1 0M12 0a6 6 0 1 1 0 .1M0 12a6 6 0 1 1 -.1 0M-12 0a6 6 0 1 1 0 -.1', fill: c, stroke: '#2F3B57' });
      const leaf = c => S => S('path', { d: 'M0 16v-30M0 -4q-12 -6 -14 -16M0 4q12 -6 14 -16', fill: 'none', stroke: c, 'stroke-width': 3 });
      const A = sorter(svg, api, K, { g: P[0], mid: 'sort', msg: 'Rose, sunflower and apple trees flower. Ferns, moss and pine trees do not.',
        bins: [{ id: 'f', label: 'Flowering', x: 60, y: 70, w: 400, h: 330 }, { id: 'n', label: 'Non-flowering', x: 500, y: 70, w: 400, h: 330 }],
        items: [{ n: 'rose', bin: 'f', col: '#FBD3DC', draw: flower('#E0533B') }, { n: 'fern', bin: 'n', col: '#D9F0D2', draw: leaf('#3E8E4E') }, { n: 'sunflower', bin: 'f', col: '#FFF3B0', draw: flower('#F5C542') }, { n: 'moss', bin: 'n', col: '#C8E6B8', draw: leaf('#6FA05A') }, { n: 'apple tree', bin: 'f', col: '#FBE3D6', draw: flower('#F2A7B8') }, { n: 'pine', bin: 'n', col: '#D2E6D6', draw: leaf('#2F6B4A') }],
        homes: row(6), why: t => t.bin === 'f' ? `The ${t.n} makes flowers.` : `The ${t.n} has no flowers – ${t.n === 'pine' ? 'it makes cones' : 'it makes spores'}.`,
        after: () => setTimeout(() => show(1), 1200) });
      const B = sorter(svg, api, K, { g: P[1], mid: 'seeds', msg: 'Wind, animals, water and bursting pods all carry seeds away from the parent plant.',
        bins: ['Wind', 'Animals', 'Water', 'Pod bursts'].map((l, i) => ({ id: l, label: l, x: 40 + i * 225, y: 90, w: 200, h: 220, one: true })),
        items: [{ n: 'dandelion', bin: 'Wind', col: '#fff' }, { n: 'burdock hook', bin: 'Animals', col: '#C9965A' }, { n: 'coconut', bin: 'Water', col: '#8C6A3E' }, { n: 'pea pod', bin: 'Pod bursts', col: '#8BC97A' }].reverse(),
        homes: row(4), why: t => ({ dandelion: 'Light, fluffy seeds float on the wind.', 'burdock hook': 'Hooks stick to animal fur.', coconut: 'A coconut floats on the sea.', 'pea pod': 'The pod dries and bursts open.' })[t.n],
        after: () => setTimeout(() => show(2), 1200) });
      P[1].append(S('text', { x: 480, y: 60, 'text-anchor': 'middle', class: 'xp-lbl' }, 'How does each seed travel?'));
      // germination pot
      P[2].append(S('path', { d: 'M420 330h120l-14 70h-92z', fill: '#C9693A', stroke: '#2F3B57', 'stroke-width': 3 }), S('rect', { x: 416, y: 322, width: 128, height: 14, fill: '#8C6A3E' }));
      const sprout = S('path', { d: 'M480 322v0', stroke: '#3E8E4E', 'stroke-width': 5, fill: 'none', 'stroke-linecap': 'round' }); P[2].append(sprout);
      const C = sorter(svg, api, K, { g: P[2], mid: 'grow', msg: 'Seeds need water, warmth and air to germinate. They do not need light yet.',
        bins: [{ id: 'y', label: 'Seeds need', x: 40, y: 70, w: 340, h: 330 }, { id: 'n', label: 'Not needed', x: 580, y: 70, w: 340, h: 330 }],
        items: [{ n: 'water', bin: 'y', col: '#9CC9EC' }, { n: 'light', bin: 'n', col: '#FFE07A' }, { n: 'warmth', bin: 'y', col: '#F0A35E' }, { n: 'air', bin: 'y', col: '#E6ECF4' }],
        homes: row(4), why: t => t.bin === 'y' ? `A seed cannot germinate without ${t.n}.` : 'Seeds germinate in the dark soil – light comes later.',
        after: async () => { for (let k = 1; k <= 20; k++) { sprout.setAttribute('d', `M480 322v${-k * 4}${k > 10 ? 'm0 20q-20 -10 -24 -24m24 16q20 -10 24 -24' : ''}`); await api.wait(40); } } });
      function hint(mid) { return ({ sort: A, seeds: B, grow: C })[mid].hint(); }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Hello, plant scientist! Let us explore flowers and seeds.'); await cue(0, 2600);
        await say('Goal one. Roses, sunflowers and apple trees have flowers. Ferns, moss and pine trees do not.'); await A.all(a.hand); await cue(1, 1500);
        await say('Goal two. Seeds travel by wind, by animals, by water, or when a pod bursts.'); await B.all(a.hand); await cue(2, 1500);
        await say('Goal three. A seed needs water, warmth and air to start growing. Watch it sprout!'); await C.all(a.hand); await cue(3, 1500);
      }
      async function auto() { await A.all(); await api.wait(1300); await B.all(); await api.wait(1300); await C.all(); await api.wait(900); }   // tests only
      const report = () => ['Flowering plants make flowers and seeds; ferns, moss and conifers like pine do not flower.', 'Seeds are spread by wind, animals, water and bursting pods.', 'Seeds need water, warmth and air to germinate.'];
      return { hint, demo, auto, report };
    }
  });
})();
