/* Stage 3 · Unit 5 · Forces and magnets – unit experiment: push or pull, grip or slip, magnetic or not */
(function () {
  const LINES = ['Hello! Let us push, pull and test magnets.',
    'Goal one. Kicking a ball and closing a door are pushes. Opening a drawer and pulling a rope are pulls.',
    'Goal two. Rough things like a rubber sole and a carpet have lots of friction. Ice and oil are slippery.',
    'Goal three. A magnet pulls things made of iron, like a paper clip and a nail. It does not pull plastic or wood.'];
  CamExp.add('stage3-unit05', {
    title: 'Forces and magnets lab',
    aim: 'Sort pushes and pulls, sort grippy and slippery surfaces, then find which objects a magnet pulls.',
    goal: 'tell pushes from pulls, compare friction and find magnetic materials.',
    video: 'media/xp/s3u05-guide.mp4', poster: 'media/xp/s3u05-guide.jpg',
    brief: { task: 'A force is a push or a pull. Friction slows things down. Magnets pull some metals.',
      todo: ['Drag each action to Push or Pull.', 'Drag each surface to Grippy or Slippery.', 'Drag each object to Magnetic or Not magnetic.'],
      nottodo: ['Put magnets near phones or computers.', 'Worry – a wrong answer just goes back.'] },
    start: 'Goal 1: push or pull?',
    missions: [
      { id: 'push', short: 'Push or pull', t: 'Sort six actions', how: 'Drag each action to Push or Pull.' },
      { id: 'grip', short: 'Friction', t: 'Sort four surfaces', how: 'Drag each surface to Grippy or Slippery.' },
      { id: 'magnet', short: 'Magnets', t: 'Test six objects', how: 'Drag each object to Magnetic or Not magnetic.' }
    ],
    build(el, api) {
      const two = (a, b, fa, fb) => [{ id: 'a', label: a, x: 60, y: 70, w: 400, h: 330, fill: fa }, { id: 'b', label: b, x: 500, y: 70, w: 400, h: 330, fill: fb }];
      const L = CamExp.kit.sortLab(el, api, 'Boxes for pushes and pulls, grippy and slippery surfaces, and magnetic objects', [
        { mid: 'push', msg: 'Pushes move things away from you; pulls bring them towards you.', bins: two('Push', 'Pull', '#E6EEFB', '#FBEDE6'),
          items: [{ n: 'kick a ball', bin: 'a', col: '#fff' }, { n: 'open a drawer', bin: 'b', col: '#C9965A' }, { n: 'close a door', bin: 'a', col: '#8C6A3E' }, { n: 'pull a rope', bin: 'b', col: '#E8C98A' }, { n: 'press a button', bin: 'a', col: '#E0533B' }, { n: 'pick an apple', bin: 'b', col: '#8BC97A' }],
          why: t => t.bin === 'a' ? 'That moves it away from you – a push.' : 'That moves it towards you – a pull.' },
        { mid: 'grip', msg: 'Rough surfaces have more friction; smooth, slippery ones have less.', bins: two('Grippy (lots of friction)', 'Slippery (little friction)', '#F6EFE6', '#EAF5FC'),
          items: [{ n: 'rubber sole', bin: 'a', col: '#5B6577' }, { n: 'ice', bin: 'b', col: '#DDF1FB' }, { n: 'carpet', bin: 'a', col: '#B5652A' }, { n: 'oily floor', bin: 'b', col: '#F7E39A' }],
          why: t => t.bin === 'a' ? 'It is rough, so it grips.' : 'It is smooth and slippery.' },
        { mid: 'magnet', msg: 'Magnets pull iron and steel, but not plastic, wood or paper.', bins: two('Magnetic', 'Not magnetic', '#FCEAEA', '#fff'),
          items: [{ n: 'paper clip', bin: 'a', col: '#C9D3E0' }, { n: 'plastic cup', bin: 'b', col: '#9FD8DF' }, { n: 'iron nail', bin: 'a', col: '#8A94A6' }, { n: 'wooden block', bin: 'b', col: '#C9965A' }, { n: 'steel spoon', bin: 'a', col: '#B8B0A8' }, { n: 'paper', bin: 'b', col: '#fff' }],
          why: t => t.bin === 'a' ? `The ${t.n} has iron in it, so the magnet pulls it.` : `The magnet does not pull the ${t.n}.` }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ['A force is a push or a pull.', 'Rough surfaces have more friction than smooth ones.', 'Magnets pull iron and steel objects.'] };
    }
  });
})();
