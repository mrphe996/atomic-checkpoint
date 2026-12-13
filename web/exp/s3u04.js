/* Stage 3 · Unit 4 · Organs, life cycles and food chains – unit experiment */
(function () {
  const LINES = ['Hello! Let us explore bodies, life cycles and food chains.',
    'Goal one. The brain is in the head, the lungs and heart are in the chest, and the stomach is below them.',
    'Goal two. A frog starts as an egg, hatches into a tadpole, grows into a froglet, and becomes a frog.',
    'Goal three. A leaf is eaten by a caterpillar, the caterpillar by a bird, and the bird by a cat.'];
  CamExp.add('stage3-unit04', {
    title: 'Body and life cycle lab',
    aim: 'Put four organs in the body, order the life cycle of a frog, then build a food chain.',
    goal: 'place main organs, order a life cycle and build a food chain.',
    video: 'media/xp/s3u04-guide.mp4', poster: 'media/xp/s3u04-guide.jpg',
    brief: { task: 'Our organs each have a job. Animals change as they grow (a life cycle). A food chain shows who eats what.',
      todo: ['Drag each organ to its place in the body.', 'Drag the frog stages into order.', 'Drag the living things into the food chain.'],
      nottodo: ['Rush – look at the pictures.', 'Worry – a wrong answer just goes back.'] },
    start: 'Goal 1: where are the organs?',
    missions: [
      { id: 'organs', short: 'Organs', t: 'Place four organs', how: 'Drag brain, lungs, heart and stomach to their places.' },
      { id: 'cycle', short: 'Life cycle', t: 'Order the frog life cycle', how: 'Drag egg, tadpole, froglet and frog into order.' },
      { id: 'chain', short: 'Food chain', t: 'Build a food chain', how: 'Drag leaf, caterpillar, bird and cat into order.' }
    ],
    build(el, api) {
      const { S } = api;
      const body = g => g.append(S('path', { d: 'M480 40a44 44 0 1 1 -0.1 0zM420 130h120q30 0 30 30v260h-180v-260q0 -30 30 -30z', fill: '#FBE3D6', stroke: '#2F3B57', 'stroke-width': 3 }));
      const arrows = g => [0, 1, 2].forEach(i => g.append(S('path', { d: `M${245 + i * 200} 200h30m-10 -8l10 8l-10 8`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 })));
      const slots = (ids) => ids.map((id, i) => ({ id, label: String(i + 1), x: 90 + i * 200, y: 110, w: 150, h: 180, one: true }));
      const L = CamExp.kit.sortLab(el, api, 'A body for organs, and numbered boxes for a life cycle and a food chain', [
        { mid: 'organs', msg: 'The brain controls us, the lungs breathe, the heart pumps blood and the stomach digests food.', r: 24, draw: body,
          bins: [['brain', 480, 84], ['lungs', 440, 190], ['heart', 520, 200], ['stomach', 480, 300]].map(([id, x, y]) => ({ id, x: x - 40, y: y - 32, w: 80, h: 64, one: true, fill: 'none' })),
          items: [{ n: 'heart', bin: 'heart', col: '#E0533B' }, { n: 'brain', bin: 'brain', col: '#F2A7B8' }, { n: 'stomach', bin: 'stomach', col: '#F0A35E' }, { n: 'lungs', bin: 'lungs', col: '#FBD3DC' }],
          homes: [[140, 150], [140, 330], [820, 150], [820, 330]], why: t => ({ brain: 'The brain is in your head.', lungs: 'The lungs are in your chest.', heart: 'The heart is in your chest, between the lungs.', stomach: 'The stomach is below your chest.' })[t.n] },
        { mid: 'cycle', msg: 'Egg, tadpole, froglet, frog – and then the frog lays eggs again.', r: 32, title: 'The life cycle of a frog', draw: arrows, bins: slots(['egg', 'tadpole', 'froglet', 'frog']),
          items: [{ n: 'froglet', bin: 'froglet', col: '#A6D68F' }, { n: 'egg', bin: 'egg', col: '#E6ECF4' }, { n: 'frog', bin: 'frog', col: '#6FBF5A' }, { n: 'tadpole', bin: 'tadpole', col: '#5B6577' }], why: () => 'It starts as a tiny egg in the water.' },
        { mid: 'chain', msg: 'Leaf, caterpillar, bird, cat. Every food chain starts with a plant.', r: 32, title: 'Who eats what?', draw: arrows, bins: slots(['leaf', 'caterpillar', 'bird', 'cat']),
          items: [{ n: 'bird', bin: 'bird', col: '#7FB7E6' }, { n: 'cat', bin: 'cat', col: '#F0A35E' }, { n: 'leaf', bin: 'leaf', col: '#8BC97A' }, { n: 'caterpillar', bin: 'caterpillar', col: '#C8E6B8' }], why: () => 'A food chain starts with a plant.' }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ['The brain, lungs, heart and stomach each have a job.', 'A frog grows from egg to tadpole to froglet to frog.', 'Food chains start with a plant.'] };
    }
  });
})();
