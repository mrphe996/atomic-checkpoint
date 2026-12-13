/* Stage 4 · Unit 3 · Materials and particles – unit experiment: particle pictures, what melts in your hand, reversible or not */
(function () {
  const { sorter, dragKit } = CamExp.kit;
  CamExp.add('stage4-unit03', {
    title: 'Particle and change lab',
    aim: 'Match particle pictures to solids, liquids and gases, find which things melt in a warm hand, then sort changes into ones you can undo and ones you cannot.',
    goal: 'link particles to states, predict melting, and sort reversible and irreversible changes.',
    video: 'media/xp/s4u03-guide.mp4', poster: 'media/xp/s4u03-guide.jpg',
    brief: {
      task: 'Everything is made of tiny particles. How they are arranged makes a solid, liquid or gas. Some changes can be undone; some make new materials.',
      todo: ['Drag each particle picture to Solid, Liquid or Gas.', 'Drag each thing to Melts in your hand or Stays solid.', 'Drag each change to Can undo or Cannot undo.'],
      nottodo: ['Try to see particles – they are far too small.', 'Burn anything without an adult.']
    },
    start: 'Goal 1: match the particle pictures.',
    missions: [
      { id: 'particles', short: 'Particles', t: 'Match three particle pictures', how: 'Packed in rows = solid, close but jumbled = liquid, far apart = gas.' },
      { id: 'melt', short: 'Melting', t: 'Sort six things', how: 'Drag each to Melts in your hand or Stays solid.' },
      { id: 'change', short: 'Changes', t: 'Sort six changes', how: 'Drag each change to Can undo or Cannot undo.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Boxes for particle pictures, melting and kinds of change' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const P = [0, 1, 2].map(i => add(S('g', i ? { style: 'display:none' } : {})));
      const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none');
      const row = n => Array.from({ length: n }, (_, i) => [480 - (n - 1) * 72 + i * 144, 500]);
      const dots = pts => () => S('g', {}, ...pts.map(([x, y]) => S('circle', { cx: x, cy: y, r: 5, fill: '#4F7BD8' })));
      const grid = []; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) grid.push([-12 + j * 12, -12 + i * 12]);
      const A = sorter(svg, api, K, { g: P[0], mid: 'particles', msg: 'Solid particles are packed in rows; liquid particles slide past each other; gas particles fly far apart.', r: 34,
        bins: ['Solid', 'Liquid', 'Gas'].map((l, i) => ({ id: l, label: l, x: 90 + i * 270, y: 90, w: 240, h: 230, one: true })),
        items: [{ n: 'far apart', bin: 'Gas', col: '#fff', draw: dots([[-20, -16], [14, -22], [-4, 4], [20, 14], [-18, 18]]) }, { n: 'packed in rows', bin: 'Solid', col: '#fff', draw: dots(grid) }, { n: 'close but jumbled', bin: 'Liquid', col: '#fff', draw: dots([[-14, -8], [-2, -12], [10, -6], [-10, 4], [3, 2], [15, 7], [-4, 15], [9, 17]]) }],
        homes: row(3), why: t => ({ Solid: 'Solid particles are packed tightly in rows.', Liquid: 'Liquid particles are close together but can move around.', Gas: 'Gas particles are spread far apart.' })[t.bin],
        after: () => setTimeout(() => show(1), 1200) });
      const B = sorter(svg, api, K, { g: P[1], mid: 'melt', msg: 'Chocolate, butter and ice melt at low temperatures; stone, glass and iron need far more heat.',
        bins: [{ id: 'y', label: 'Melts in your hand', x: 60, y: 70, w: 400, h: 330, fill: '#FBEDE6' }, { id: 'n', label: 'Stays solid', x: 500, y: 70, w: 400, h: 330 }],
        items: [{ n: 'chocolate', bin: 'y', col: '#8C6A3E' }, { n: 'stone', bin: 'n', col: '#A8A29E' }, { n: 'ice', bin: 'y', col: '#DDF1FB' }, { n: 'glass', bin: 'n', col: '#E6F4F7' }, { n: 'butter', bin: 'y', col: '#F7E39A' }, { n: 'iron nail', bin: 'n', col: '#8A94A6' }],
        homes: row(6), why: t => t.bin === 'y' ? `${t.n} has a low melting point.` : `${t.n} needs a very high temperature to melt.`,
        after: () => setTimeout(() => show(2), 1200) });
      const C = sorter(svg, api, K, { g: P[2], mid: 'change', msg: 'Melting and freezing can be undone. Burning, baking and cooking make new materials, so they cannot.',
        bins: [{ id: 'r', label: 'Can undo', x: 60, y: 70, w: 400, h: 330, fill: '#EAF5FC' }, { id: 'i', label: 'Cannot undo', x: 500, y: 70, w: 400, h: 330, fill: '#FBEDE6' }],
        items: [{ n: 'melting ice', bin: 'r', col: '#DDF1FB' }, { n: 'burning wood', bin: 'i', col: '#E0533B' }, { n: 'freezing juice', bin: 'r', col: '#F5B95E' }, { n: 'baking a cake', bin: 'i', col: '#E8C98A' }, { n: 'melting chocolate', bin: 'r', col: '#8C6A3E' }, { n: 'frying an egg', bin: 'i', col: '#FFF3B0' }],
        homes: row(6), why: t => t.bin === 'r' ? 'You can change it back by heating or cooling.' : 'A new material is made – you cannot get the old one back.' });
      function hint(mid) { return ({ particles: A, melt: B, change: C })[mid].hint(); }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Hello! Everything is made of tiny particles. Let us explore.'); await cue(0, 2600);
        await say('Goal one. In a solid the particles are packed in rows. In a liquid they slide around. In a gas they are far apart.'); await A.all(a.hand); await cue(1, 1500);
        await say('Goal two. Chocolate, ice and butter melt in a warm hand. Stone, glass and iron stay solid.'); await B.all(a.hand); await cue(2, 1500);
        await say('Goal three. Melting and freezing can be undone. Burning, baking and frying cannot.'); await C.all(a.hand); await cue(3, 1500);
      }
      async function auto() { await A.all(); await api.wait(1300); await B.all(); await api.wait(1300); await C.all(); }   // tests only
      const report = () => ['Particles are arranged differently in solids, liquids and gases.', 'Materials melt at different temperatures.', 'Melting and freezing are reversible; burning and cooking are not.'];
      return { hint, demo, auto, report };
    }
  });
})();
