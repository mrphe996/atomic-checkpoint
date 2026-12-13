/* Stage 3 · Unit 1 · Plants – unit experiment: alive or not, parts of a plant, what plants need */
(function () {
  const LINES = ['Hello, young scientist! Let us find out about plants.',
    'Goal one. A tree, a dog and a flower are alive. A rock, a chair and a car are not.',
    'Goal two. The roots are under the soil, then the stem, the leaves and the flower.',
    'Goal three. Plants grow well with light and water. In the dark or with no water they get weak.'];
  CamExp.add('stage3-unit01', {
    title: 'Plant lab',
    aim: 'Sort living and non-living things, label the parts of a plant, then find out what keeps a plant healthy.',
    goal: 'sort living things, name plant parts and say what plants need.',
    video: 'media/xp/s3u01-guide.mp4', poster: 'media/xp/s3u01-guide.jpg',
    brief: { task: 'Living things grow and need food and water. Plants have roots, a stem, leaves and flowers. Plants need light and water.',
      todo: ['Drag each thing to Alive or Not alive.', 'Drag each label to the right part of the plant.', 'Drag each plant to Healthy or Weak.'],
      nottodo: ['Rush – look at the pictures.', 'Worry – a wrong answer just goes back.'] },
    start: 'Goal 1: alive or not alive?',
    missions: [
      { id: 'alive', short: 'Alive?', t: 'Sort six things', how: 'Drag each thing to Alive or Not alive.' },
      { id: 'parts', short: 'Plant parts', t: 'Label the plant', how: 'Drag roots, stem, leaf and flower to their places.' },
      { id: 'needs', short: 'Plant needs', t: 'Find the healthy plants', how: 'Drag each plant to Healthy or Weak.' }
    ],
    build(el, api) {
      const { S } = api;
      const plant = g => g.append(S('path', { d: 'M480 430v-220', stroke: '#3E8E4E', 'stroke-width': 8 }), S('path', { d: 'M480 330q-60 -10 -80 -50q50 0 80 30M480 290q60 -10 80 -50q-50 0 -80 30', fill: '#8BC97A', stroke: '#3E8E4E', 'stroke-width': 2 }), S('circle', { cx: 480, cy: 190, r: 26, fill: '#F2A7B8', stroke: '#E0533B', 'stroke-width': 3 }), S('circle', { cx: 480, cy: 190, r: 8, fill: '#F5C542' }), S('rect', { x: 300, y: 430, width: 360, height: 80, fill: '#B89A74' }), S('path', { d: 'M480 430l-30 50M480 430l30 50M480 430v60', stroke: '#8C6A3E', 'stroke-width': 4 }));
      const L = CamExp.kit.sortLab(el, api, 'Boxes for living things, a plant to label, and boxes for healthy and weak plants', [
        { mid: 'alive', msg: 'Living things grow, need food and water, and have babies or seeds.', bins: [{ id: 'y', label: 'Alive', x: 60, y: 70, w: 400, h: 330, fill: '#EAF6E6' }, { id: 'n', label: 'Not alive', x: 500, y: 70, w: 400, h: 330 }],
          items: [{ n: 'tree', bin: 'y', col: '#8BC97A' }, { n: 'rock', bin: 'n', col: '#A8A29E' }, { n: 'dog', bin: 'y', col: '#D8C3A5' }, { n: 'chair', bin: 'n', col: '#C9965A' }, { n: 'flower', bin: 'y', col: '#F2A7B8' }, { n: 'car', bin: 'n', col: '#E0533B' }],
          why: t => t.bin === 'y' ? `A ${t.n} grows and needs water – it is alive.` : `A ${t.n} does not grow or eat – it is not alive.` },
        { mid: 'parts', msg: 'Roots take in water, the stem holds the plant up, leaves make food and flowers make seeds.', r: 24, draw: plant,
          bins: [['flower', 600, 160], ['leaf', 600, 270], ['stem', 260, 340], ['roots', 260, 450]].map(([id, x, y]) => ({ id, label: '', x: x - 50, y: y - 36, w: 100, h: 72, one: true })),
          items: [{ n: 'stem', bin: 'stem', col: '#3E8E4E' }, { n: 'flower', bin: 'flower', col: '#F2A7B8' }, { n: 'roots', bin: 'roots', col: '#8C6A3E' }, { n: 'leaf', bin: 'leaf', col: '#8BC97A' }],
          homes: [[100, 120], [100, 230], [860, 380], [860, 480]], why: t => ({ roots: 'The roots are under the soil.', stem: 'The stem is the tall middle part.', leaf: 'The leaves are green and flat.', flower: 'The flower is at the top.' })[t.n] },
        { mid: 'needs', msg: 'Plants need light and water to grow well.', bins: [{ id: 'y', label: 'Healthy', x: 60, y: 70, w: 400, h: 330, fill: '#EAF6E6' }, { id: 'n', label: 'Weak', x: 500, y: 70, w: 400, h: 330, fill: '#FBEDE6' }],
          items: [{ n: 'light + water', bin: 'y', col: '#8BC97A' }, { n: 'dark cupboard', bin: 'n', col: '#5B6577' }, { n: 'no water', bin: 'n', col: '#E8C98A' }, { n: 'sunny window + water', bin: 'y', col: '#F5C542' }],
          why: t => t.bin === 'y' ? 'It has light and water, so it grows well.' : 'Without light or water a plant goes weak.' }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ['Living things grow and need food and water.', 'A plant has roots, a stem, leaves and flowers.', 'Plants need light and water to stay healthy.'] };
    }
  });
})();
