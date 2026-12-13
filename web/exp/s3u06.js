/* Stage 3 · Unit 6 · The Earth, the Sun and the Moon – unit experiment: sizes, what orbits what, Moon phases */
(function () {
  const LINES = ['Hello, space explorer! Let us visit the Earth, the Sun and the Moon.',
    'Goal one. The Moon is the smallest, then the Earth. The Sun is much, much bigger.',
    'Goal two. The Moon goes around the Earth, and the Earth goes around the Sun.',
    'Goal three. Each month the Moon seems to change: new moon, crescent, half moon, then full moon.'];
  CamExp.add('stage3-unit06', {
    title: 'Sun, Earth and Moon lab',
    aim: 'Put the Moon, Earth and Sun in order of size, show what goes around what, then order the phases of the Moon.',
    goal: 'compare sizes, say what orbits what, and order the Moon\'s phases.',
    video: 'media/xp/s3u06-guide.mp4', poster: 'media/xp/s3u06-guide.jpg',
    brief: { task: 'The Earth goes around the Sun once a year. The Moon goes around the Earth about once a month, and its shape seems to change.',
      todo: ['Drag the Moon, Earth and Sun from smallest to biggest.', 'Drag the Moon and the Earth to what they go around.', 'Drag the Moon shapes into order.'],
      nottodo: ['Look straight at the Sun – ever.', 'Think the Moon makes light – it reflects sunlight.'] },
    start: 'Goal 1: smallest to biggest.',
    missions: [
      { id: 'size', short: 'Sizes', t: 'Order by size', how: 'Drag the Moon, Earth and Sun from smallest to biggest.' },
      { id: 'orbit', short: 'Orbits', t: 'What goes around what?', how: 'Drag the Moon and the Earth into the right box.' },
      { id: 'phases', short: 'Moon phases', t: 'Order the Moon phases', how: 'Drag new moon, crescent, half moon and full moon into order.' }
    ],
    build(el, api) {
      const { S } = api;
      const moon = lit => () => S('g', {}, S('circle', { r: 20, fill: lit === 'full' ? '#F4F1E8' : '#2F3B57' }), lit && lit !== 'full' ? S('path', { d: lit, fill: '#F4F1E8' }) : S('g', {}));
      const arrows = g => [0, 1, 2].forEach(i => g.append(S('path', { d: `M${245 + i * 200} 200h30m-10 -8l10 8l-10 8`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 })));
      const L = CamExp.kit.sortLab(el, api, 'Numbered boxes for size and Moon phases, and boxes for orbits', [
        { mid: 'size', msg: 'The Sun is so big that about a million Earths could fit inside it.', title: 'Smallest to biggest', r: 30,
          bins: ['Moon', 'Earth', 'Sun'].map((l, i) => ({ id: l, label: ['smallest', '', 'biggest'][i], x: 90 + i * 270, y: 90, w: 240, h: 230, one: true })),
          items: [{ n: 'Sun', bin: 'Sun', col: '#F5C542' }, { n: 'Moon', bin: 'Moon', col: '#E6ECF4' }, { n: 'Earth', bin: 'Earth', col: '#5AA7E0' }], why: t => `Think about size. Where does the ${t.n} go?` },
        { mid: 'orbit', msg: 'The Moon orbits the Earth, and the Earth orbits the Sun.', r: 32,
          bins: [{ id: 'e', label: 'Goes around the Earth', x: 60, y: 90, w: 400, h: 260, one: true, fill: '#E6EEFB' }, { id: 's', label: 'Goes around the Sun', x: 500, y: 90, w: 400, h: 260, one: true, fill: '#FFF6CC' }],
          items: [{ n: 'Earth', bin: 's', col: '#5AA7E0' }, { n: 'Moon', bin: 'e', col: '#E6ECF4' }], why: t => t.n === 'Moon' ? 'The Moon goes around the Earth.' : 'The Earth goes around the Sun.' },
        { mid: 'phases', msg: 'New moon, crescent, half moon, full moon – then back again.', title: 'The Moon through the month', r: 32, draw: arrows,
          bins: ['new', 'crescent', 'half', 'full'].map((id, i) => ({ id, label: String(i + 1), x: 90 + i * 200, y: 110, w: 150, h: 180, one: true })),
          items: [{ n: 'half moon', bin: 'half', col: '#1B2433', draw: moon('M0 -20a20 20 0 0 1 0 40z') }, { n: 'full moon', bin: 'full', col: '#1B2433', draw: moon('full') }, { n: 'new moon', bin: 'new', col: '#1B2433', draw: moon('') }, { n: 'crescent', bin: 'crescent', col: '#1B2433', draw: moon('M0 -20a20 20 0 0 1 0 40a12 20 0 0 0 0 -40z') }],
          why: () => 'Start with the new moon, when we cannot see the Moon at all.' }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ['The Sun is much bigger than the Earth, and the Earth is bigger than the Moon.', 'The Moon orbits the Earth; the Earth orbits the Sun.', 'The Moon seems to change shape through the month.'] };
    }
  });
})();
