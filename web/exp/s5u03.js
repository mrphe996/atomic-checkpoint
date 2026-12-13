/* Stage 5 · Unit 3 · States of matter – unit experiment: sort states, evaporate and condense water, test what dissolves */
(function () {
  const { sorter, dragKit } = CamExp.kit;
  CamExp.add('stage5-unit03', {
    title: 'Water and states lab',
    aim: 'Sort things into solids, liquids and gases, watch water evaporate and condense, then test which solids dissolve in water.',
    goal: 'sort solids, liquids and gases, show evaporation and condensation, and find which solids dissolve.',
    video: 'media/xp/s5u03-guide.mp4', poster: 'media/xp/s5u03-guide.jpg',
    brief: {
      task: 'Matter can be solid, liquid or gas. Heat turns water into water vapour (evaporation); cold turns it back (condensation). Some solids dissolve.',
      todo: ['Drag each thing into Solid, Liquid or Gas.', 'Put the dish in the sun and the cold plate over the kettle.', 'Drag each solid to Dissolves or Does not dissolve.'],
      nottodo: ['Touch a real kettle – steam burns.', 'Taste anything in a science lab.']
    },
    start: 'Goal 1: solid, liquid or gas?',
    missions: [
      { id: 'states', short: 'States', t: 'Sort six things', how: 'Drag each thing into Solid, Liquid or Gas.' },
      { id: 'water', short: 'Evaporate', t: 'Evaporate and condense water', how: 'Drag the dish into the sun, then the cold plate over the kettle.' },
      { id: 'dissolve', short: 'Dissolve', t: 'Test four solids in water', how: 'Drag each solid to Dissolves or Does not dissolve.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Boxes for solids, liquids and gases; a sunny spot and a kettle; and a glass of water' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const P = [0, 1, 2].map(i => add(S('g', i ? { style: 'display:none' } : {})));
      const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none');
      const row = n => Array.from({ length: n }, (_, i) => [480 - (n - 1) * 72 + i * 144, 500]);
      const A = sorter(svg, api, K, { g: P[0], mid: 'states', msg: 'Solids keep their shape, liquids flow, and gases spread out to fill any space.',
        bins: ['Solid', 'Liquid', 'Gas'].map((l, i) => ({ id: l, label: l, x: 40 + i * 300, y: 70, w: 280, h: 330 })),
        items: [{ n: 'ice cube', bin: 'Solid', col: '#DDF1FB' }, { n: 'juice', bin: 'Liquid', col: '#F5B95E' }, { n: 'steam', bin: 'Gas', col: '#F4F8FD' }, { n: 'stone', bin: 'Solid', col: '#A8A29E' }, { n: 'milk', bin: 'Liquid', col: '#fff' }, { n: 'air in a balloon', bin: 'Gas', col: '#F2A7B8' }],
        homes: row(6), why: t => ({ Solid: `The ${t.n} keeps its own shape.`, Liquid: `The ${t.n} flows and takes the shape of its container.`, Gas: `The ${t.n} spreads out to fill the space.` })[t.bin],
        after: () => setTimeout(() => show(1), 1200) });
      // 2 evaporation and condensation
      const g2 = P[1];
      g2.append(S('circle', { cx: 230, cy: 110, r: 40, fill: '#F5C542' }), S('text', { x: 230, y: 175, 'text-anchor': 'middle', class: 'xp-sm2' }, 'sunny windowsill'));
      g2.append(S('path', { d: 'M640 330h140v-70q0 -40 -70 -40t-70 40z', fill: '#C9D3E0', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: 'M780 280l40 -20', stroke: '#2F3B57', 'stroke-width': 8 }));
      const steam = S('path', { d: 'M820 250q10 -20 0 -40q-10 -20 0 -40', fill: 'none', stroke: '#8A94A6', 'stroke-width': 4, class: 'xp-steam' }); g2.append(steam);
      const drops = S('g', { opacity: 0 }, ...[0, 1, 2, 3, 4].map(k => S('ellipse', { cx: 780 + k * 18, cy: 132, rx: 4, ry: 6, fill: '#5AA7E0' }))); g2.append(drops);
      const dishW = S('ellipse', { cx: 0, cy: 6, rx: 22, ry: 6, fill: '#5AA7E0' });
      const B = sorter(svg, api, K, { g: g2, mid: 'water', msg: 'Heat evaporates water into water vapour. When vapour hits something cold, it condenses back into drops.', r: 32,
        bins: [{ id: 'sun', label: 'In the sun', x: 130, y: 200, w: 200, h: 170, one: true }, { id: 'kettle', label: 'Over the kettle', x: 720, y: 60, w: 200, h: 110, one: true }],
        items: [{ n: 'dish of water', bin: 'sun', col: '#EEF2F8', draw: () => S('g', {}, S('path', { d: 'M-26 0h52l-6 12h-40z', fill: '#fff', stroke: '#2F3B57' }), dishW) }, { n: 'cold plate', bin: 'kettle', col: '#DDF1FB' }],
        homes: [[380, 500], [580, 500]], why: t => t.bin === 'sun' ? 'Water evaporates faster where it is warm.' : 'Hold something cold in the steam to see condensation.',
        on: async t => { if (t.bin === 'sun') { for (let k = 1; k <= 12; k++) { dishW.setAttribute('rx', 22 - k * 1.8); await api.wait(70); } api.say('The water evaporated into the air as water vapour.'); } else { drops.setAttribute('opacity', 1); api.say('Drops form on the cold plate: the steam condensed.'); } },
        after: () => setTimeout(() => show(2), 1400) });
      // 3 dissolving
      P[2].append(S('text', { x: 480, y: 50, 'text-anchor': 'middle', class: 'xp-lbl' }, 'Stir each solid into warm water'));
      const C = sorter(svg, api, K, { g: P[2], mid: 'dissolve', msg: 'Sugar and salt dissolve to make a solution. Sand and chalk do not dissolve.',
        bins: [{ id: 'y', label: 'Dissolves', x: 60, y: 80, w: 400, h: 320, fill: '#EAF5FC' }, { id: 'n', label: 'Does not dissolve', x: 500, y: 80, w: 400, h: 320, fill: '#F6EFE6' }],
        items: [{ n: 'sugar', bin: 'y', col: '#fff' }, { n: 'sand', bin: 'n', col: '#E8C98A' }, { n: 'salt', bin: 'y', col: '#F4F1E8' }, { n: 'chalk', bin: 'n', col: '#ECE8E0' }],
        homes: row(4), why: t => t.bin === 'y' ? `The ${t.n} disappears into the water – it dissolves.` : `The ${t.n} sinks to the bottom – it does not dissolve.` });
      function hint(mid) { return ({ states: A, water: B, dissolve: C })[mid].hint(); }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Hello! Let us find out how water and other materials change.'); await cue(0, 2600);
        await say('Goal one. Solids keep their shape. Liquids flow. Gases spread out everywhere.'); await A.all(a.hand); await cue(1, 1500);
        await say('Goal two. The sun evaporates the water. The cold plate makes the steam condense.'); await B.all(a.hand); await cue(2, 1700);
        await say('Goal three. Sugar and salt dissolve in water. Sand and chalk do not.'); await C.all(a.hand); await cue(3, 1500);
      }
      async function auto() { await A.all(); await api.wait(1300); await B.all(); await api.wait(1600); await C.all(); }   // tests only
      const report = () => ['Solids keep their shape, liquids flow, gases fill any space.', 'Heat makes water evaporate; cooling makes water vapour condense.', 'Sugar and salt dissolve to make solutions; sand and chalk do not.'];
      return { hint, demo, auto, report };
    }
  });
})();
