/* Stage 3 · Unit 2 · Mixing and separating materials – unit experiment: solid, liquid or gas; dissolving; choosing how to separate */
(function () {
  const LINES = ['Hello! Let us mix things up and then separate them again.',
    'Goal one. A brick is a solid, milk is a liquid, and the air in a balloon is a gas.',
    'Goal two. Sugar and salt dissolve and seem to disappear. Sand and rice do not.',
    'Goal three. A sieve catches big stones, a magnet picks out iron, and a filter keeps sand out of water.'];
  CamExp.add('stage3-unit02', {
    title: 'Mix and separate lab',
    aim: 'Sort solids, liquids and gases, find which solids dissolve in water, then choose the right tool to separate each mixture.',
    goal: 'sort materials by state, find what dissolves and choose how to separate mixtures.',
    video: 'media/xp/s3u02-guide.mp4', poster: 'media/xp/s3u02-guide.jpg',
    brief: { task: 'Materials can be solids, liquids or gases. Some solids dissolve in water. We can separate mixtures with a sieve, a magnet or a filter.',
      todo: ['Drag each thing to Solid, Liquid or Gas.', 'Drag each solid to Dissolves or Does not dissolve.', 'Drag each mixture to the tool that separates it.'],
      nottodo: ['Taste the mixtures.', 'Worry – a wrong answer just goes back.'] },
    start: 'Goal 1: solid, liquid or gas?',
    missions: [
      { id: 'state', short: 'States', t: 'Sort six things', how: 'Drag each to Solid, Liquid or Gas.' },
      { id: 'dissolve', short: 'Dissolve', t: 'Test four solids', how: 'Drag each to Dissolves or Does not dissolve.' },
      { id: 'separate', short: 'Separate', t: 'Separate three mixtures', how: 'Drag each mixture to Sieve, Magnet or Filter.' }
    ],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, 'Boxes for solids, liquids and gases, dissolving, and separating tools', [
        { mid: 'state', msg: 'Solids keep their shape, liquids pour, and gases spread out.', bins: ['Solid', 'Liquid', 'Gas'].map((l, i) => ({ id: l, label: l, x: 40 + i * 300, y: 70, w: 280, h: 330 })),
          items: [{ n: 'brick', bin: 'Solid', col: '#C9693A' }, { n: 'milk', bin: 'Liquid', col: '#fff' }, { n: 'air in a balloon', bin: 'Gas', col: '#F2A7B8' }, { n: 'water', bin: 'Liquid', col: '#9CC9EC' }, { n: 'spoon', bin: 'Solid', col: '#C9D3E0' }, { n: 'steam', bin: 'Gas', col: '#F4F8FD' }],
          why: t => ({ Solid: `A ${t.n} keeps its shape.`, Liquid: `${t.n} pours and takes the shape of the cup.`, Gas: `${t.n} spreads out to fill the space.` })[t.bin] },
        { mid: 'dissolve', msg: 'Sugar and salt dissolve. Sand and rice do not.', title: 'Stir each one into water', bins: [{ id: 'y', label: 'Dissolves', x: 60, y: 70, w: 400, h: 330, fill: '#EAF5FC' }, { id: 'n', label: 'Does not dissolve', x: 500, y: 70, w: 400, h: 330, fill: '#F6EFE6' }],
          items: [{ n: 'sugar', bin: 'y', col: '#fff' }, { n: 'sand', bin: 'n', col: '#E8C98A' }, { n: 'salt', bin: 'y', col: '#F4F1E8' }, { n: 'rice', bin: 'n', col: '#FFFDF4' }],
          why: t => t.bin === 'y' ? `The ${t.n} disappears into the water.` : `You can still see the ${t.n} at the bottom.` },
        { mid: 'separate', msg: 'Each tool works because the parts of the mixture are different.', r: 30, title: 'Which tool separates each mixture?',
          bins: ['Sieve', 'Magnet', 'Filter'].map((l, i) => ({ id: l, label: l, x: 90 + i * 270, y: 80, w: 240, h: 230, one: true })),
          items: [{ n: 'iron nails + sand', bin: 'Magnet', col: '#8A94A6' }, { n: 'sand + water', bin: 'Filter', col: '#9CC9EC' }, { n: 'stones + sand', bin: 'Sieve', col: '#A8A29E' }],
          why: t => ({ Sieve: 'The holes let sand through but stop the stones.', Magnet: 'A magnet pulls the iron out.', Filter: 'Water goes through the filter paper; sand stays behind.' })[t.bin] }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ['Materials can be solid, liquid or gas.', 'Sugar and salt dissolve in water; sand does not.', 'Sieves, magnets and filters separate different mixtures.'] };
    }
  });
})();
