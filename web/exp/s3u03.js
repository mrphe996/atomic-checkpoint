/* Stage 3 · Unit 3 · Light and shadows – unit experiment: transparent, translucent, opaque; make a shadow; shadow length */
(function () {
  const LINES = ['Hello! Let us play with light and shadows.',
    'Goal one. Glass is transparent, tissue paper is translucent, and wood is opaque.',
    'Goal two. Put the puppet between the torch and the screen. It blocks the light and makes a shadow.',
    'Goal three. At midday the Sun is high and shadows are short. In the morning and evening they are long.'];
  CamExp.add('stage3-unit03', {
    title: 'Shadow lab',
    aim: 'Sort materials by how much light they let through, put a puppet in the beam to make a shadow, then match shadows to the time of day.',
    goal: 'sort transparent, translucent and opaque materials and explain how shadows form and change.',
    video: 'media/xp/s3u03-guide.mp4', poster: 'media/xp/s3u03-guide.jpg',
    brief: { task: 'Light passes through transparent things, some light through translucent things, and none through opaque things. Opaque things make shadows.',
      todo: ['Drag each material to Transparent, Translucent or Opaque.', 'Drag the puppet into the light beam.', 'Drag each shadow to Midday or Morning or evening.'],
      nottodo: ['Look straight at the Sun or a torch.', 'Rush – look at the pictures.'] },
    start: 'Goal 1: how much light gets through?',
    missions: [
      { id: 'light', short: 'Materials', t: 'Sort six materials', how: 'Drag each to Transparent, Translucent or Opaque.' },
      { id: 'puppet', short: 'Shadow', t: 'Make a shadow', how: 'Drag the puppet between the torch and the screen.' },
      { id: 'sun', short: 'Sun shadows', t: 'Match three shadows', how: 'Drag each shadow to Midday or Morning or evening.' }
    ],
    build(el, api) {
      const { S } = api;
      let shadow;
      const stage = g => { g.append(S('path', { d: 'M60 260h40l14 -12v48l-14 -12h-40z', fill: '#F0A35E', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M114 248L840 120V420L114 296z', fill: '#FFF3B0', opacity: .5 }), S('rect', { x: 840, y: 100, width: 20, height: 340, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 })); shadow = S('path', { d: 'M842 220h16v120h-16z', fill: '#2F3B57', opacity: 0 }); g.append(shadow); };
      const sh = len => () => S('g', {}, S('path', { d: 'M0 -14v14', stroke: '#2F3B57', 'stroke-width': 4 }), S('path', { d: `M0 2h${len}`, stroke: '#5B6577', 'stroke-width': 6, opacity: .7, transform: `translate(${-len / 2} 0)` }));
      const L = CamExp.kit.sortLab(el, api, 'Boxes for materials, a torch and screen, and boxes for times of day', [
        { mid: 'light', msg: 'Transparent lets all light through, translucent some, opaque none.', bins: ['Transparent', 'Translucent', 'Opaque'].map((l, i) => ({ id: l, label: l, x: 40 + i * 300, y: 70, w: 280, h: 330 })),
          items: [{ n: 'glass', bin: 'Transparent', col: '#E6F4F7' }, { n: 'tissue paper', bin: 'Translucent', col: '#FBEFF3' }, { n: 'wood', bin: 'Opaque', col: '#C9965A' }, { n: 'clear plastic', bin: 'Transparent', col: '#F4FBFD' }, { n: 'frosted glass', bin: 'Translucent', col: '#E6ECF4' }, { n: 'card', bin: 'Opaque', col: '#F5C542' }],
          why: t => ({ Transparent: `You can see clearly through ${t.n}.`, Translucent: `Some light gets through ${t.n}, but it looks blurry.`, Opaque: `No light gets through ${t.n}.` })[t.bin] },
        { mid: 'puppet', msg: 'The opaque puppet blocks the light, so a dark shadow appears on the screen.', r: 30, draw: stage,
          bins: [{ id: 'beam', label: 'in the light', x: 380, y: 180, w: 160, h: 160, one: true, fill: 'none' }],
          items: [{ n: 'puppet', bin: 'beam', col: '#2F3B57' }], homes: [[200, 480]], on: () => shadow.setAttribute('opacity', .9), why: () => 'Put it in the beam of light.' },
        { mid: 'sun', msg: 'The higher the Sun, the shorter the shadow.', r: 34, title: 'When was each shadow drawn?',
          bins: [{ id: 'mid', label: 'Midday (Sun high)', x: 60, y: 80, w: 400, h: 300, fill: '#FFF6CC' }, { id: 'low', label: 'Morning or evening (Sun low)', x: 500, y: 80, w: 400, h: 300, fill: '#FBEDE6' }],
          items: [{ n: 'short shadow', bin: 'mid', col: '#fff', draw: sh(14) }, { n: 'long shadow', bin: 'low', col: '#fff', draw: sh(46) }, { n: 'very long shadow', bin: 'low', col: '#fff', draw: sh(-56) }],
          why: t => t.bin === 'mid' ? 'At midday the Sun is high, so the shadow is short.' : 'When the Sun is low in the sky, shadows are long.' }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ['Light passes through transparent materials, partly through translucent ones, and not through opaque ones.', 'Opaque objects block light and make shadows.', 'Shadows are shortest at midday and longest in the morning and evening.'] };
    }
  });
})();
