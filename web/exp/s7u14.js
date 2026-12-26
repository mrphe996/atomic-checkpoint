/* Stage 7 · Unit 14 · Space – unit experiment: move the Moon to make a full moon, a solar eclipse and a lunar eclipse */
(function () {
  const { tone, dragKit } = CamExp.kit;
  CamExp.add('stage7-unit14', {
    title: 'Making eclipses',
    aim: 'Move the Moon around its orbit to make a full moon, a solar eclipse and a lunar eclipse, and see each one from Earth.',
    goal: 'use a model of the Sun, Earth and Moon to explain full moons and eclipses.',
    video: 'media/xp/s7u14-guide.mp4', poster: 'media/xp/s7u14-guide.jpg',
    brief: {
      task: 'Sunlight comes from the left. Drag the Moon around its orbit and watch the view from Earth. Make a full moon, then a solar eclipse, then a lunar eclipse. Eclipses only happen when the Sun, Earth and Moon are in an exact line.',
      todo: ['Drag the Moon to where it looks full from Earth (but not into Earth’s shadow).', 'Line the Moon up exactly so its shadow falls on Earth: a solar eclipse.', 'Line it up exactly on the other side, inside Earth’s shadow: a lunar eclipse.'],
      nottodo: ['Look at the real Sun – never do that, even in an eclipse.', 'Remember the dates of eclipses.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: drag the Moon around its orbit and watch the view from Earth.',
    missions: [
      { id: 'full', short: 'Make a full moon', t: 'Make a full moon', how: 'Drag the Moon to the side of Earth away from the Sun – near Earth’s shadow, but not in it.' },
      { id: 'solar', short: 'Make a solar eclipse', t: 'Make a solar eclipse', how: 'Drag the Moon between the Sun and Earth, in an exact line.' },
      { id: 'lunar', short: 'Make a lunar eclipse', t: 'Make a lunar eclipse', how: 'Drag the Moon into Earth’s shadow, exactly in line on the far side.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Space: the Sun on the left, Earth in the middle, the Moon on its orbit, and a window showing the view from Earth' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#141A2E' }));
      Array.from({ length: 50 }, (_, k) => add(S('circle', { cx: (k * 137) % 950 + 5, cy: (k * 71) % 590 + 5, r: k % 5 ? 1 : 1.8, fill: '#fff', opacity: .6 })));
      const K = dragKit(svg, api);
      const CX = 470, CY = 290, OR = 170, ER = 42, MR = 16;
      // the Sun and its light
      add(S('circle', { cx: -120, cy: CY, r: 210, fill: '#FFD84D' }), S('circle', { cx: -120, cy: CY, r: 230, fill: 'none', stroke: '#FFD84D', 'stroke-width': 10, opacity: .25 }), S('text', { x: 30, y: 60, class: 'xp-lbl2', style: 'fill:#FFD84D!important' }, 'Sun'));
      ['M100 120h120', 'M100 290h100', 'M100 460h120'].forEach(d => add(S('path', { d, stroke: '#FFE98A', 'stroke-width': 3, 'marker-end': '', 'stroke-dasharray': '10 8', opacity: .7 })));
      add(S('text', { x: 120, y: 110, class: 'xp-sm2', style: 'fill:#FFE98A!important' }, 'sunlight →'));
      // Earth's shadow, the orbit and Earth
      add(S('path', { d: `M${CX} ${CY - ER}L${CX + 420} ${CY - ER + 22}V${CY + ER - 22}L${CX} ${CY + ER}z`, fill: '#000', opacity: .55 }), S('text', { x: CX + 300, y: CY + ER + 2, class: 'xp-sm2', style: 'fill:#8A94A6!important' }, 'Earth’s shadow'));
      add(S('circle', { cx: CX, cy: CY, r: OR, fill: 'none', stroke: '#8A94A6', 'stroke-width': 2, 'stroke-dasharray': '6 8' }));
      add(S('circle', { cx: CX, cy: CY, r: ER, fill: '#2E6FB8' }), S('path', { d: `M${CX - 20} ${CY - 26}q20 -6 24 10q-14 14 -26 4zM${CX + 4} ${CY + 10}q16 -4 20 10q-10 14 -22 4z`, fill: '#4FA05A' }), S('path', { d: `M${CX} ${CY - ER}a${ER} ${ER} 0 0 1 0 ${2 * ER}z`, fill: '#000', opacity: .45 }), S('text', { x: CX, y: CY + ER + 22, 'text-anchor': 'middle', class: 'xp-sm2', style: 'fill:#C9D3E0!important' }, 'Earth'));
      const moonShadow = add(S('path', { d: '', fill: '#000', opacity: 0 }));
      const moonFace = S('circle', { r: MR, fill: '#D9D9D9' });
      const moonG = S('g', {}, S('circle', { r: MR + 14, fill: '#fff', 'fill-opacity': .01 }), moonFace, S('path', { d: `M0 ${-MR}a${MR} ${MR} 0 0 1 0 ${2 * MR}z`, fill: '#000', opacity: .5 }));
      const moon = K.item(add(moonG), { label: 'Moon', kind: 'moon', home: [CX, CY - OR] });
      add(S('text', { x: CX + 26, y: CY - OR - 16, class: 'xp-sm2', style: 'fill:#C9D3E0!important' }, 'Moon (drag me)'));
      // the view from Earth
      const VX = 840, VY = 470, VR = 56;
      add(S('rect', { x: VX - 100, y: VY - 100, width: 200, height: 200, rx: 14, fill: '#0B1020', stroke: '#8A94A6', 'stroke-width': 2 }), S('text', { x: VX, y: VY - 108, 'text-anchor': 'middle', class: 'xp-sm2', style: 'fill:#C9D3E0!important' }, 'what you see from Earth'));
      const viewSky = add(S('rect', { x: VX - 98, y: VY - 98, width: 196, height: 196, rx: 12, fill: '#0B1020' }));
      const viewSun = add(S('circle', { cx: VX, cy: VY, r: VR, fill: '#FFD84D', opacity: 0 }));
      const viewMoon = add(S('g'));
      const viewTxt = add(S('text', { x: VX, y: VY + 88, 'text-anchor': 'middle', class: 'xp-sm2', style: 'fill:#fff!important;font-weight:700' }, ''));
      const inside = () => Math.hypot(moon.x - CX, moon.y - CY) < OR / 2; let seen = -90;
      const ang = () => inside() ? seen : seen = Math.atan2(moon.y - CY, moon.x - CX) * 180 / Math.PI;   // 0 = far side (away from Sun), ±180 = between Sun and Earth; over Earth there is no side, and the middle counted as 0: a lunar eclipse (XP-MIDDLE-01)
      function phaseDisc(f, col) {   // lit fraction f (0 new – 1 full), lit on the right when waxing
        const r = VR * .8, k = Math.abs(1 - 2 * f), big = f > .5;
        return [S('circle', { cx: VX, cy: VY, r, fill: '#2A2F45' }), f > .02 ? S('path', { d: `M${VX} ${VY - r}A${r} ${r} 0 0 1 ${VX} ${VY + r}A${r * k} ${r} 0 0 ${big ? 1 : 0} ${VX} ${VY - r}z`, fill: col }) : S('g')];
      }
      let last = '', raf = 0;
      function view() {
        const a = ang(), off = 180 - Math.abs(a);   // degrees from the Sun–Earth line on the Sun side
        let txt, kind;
        viewMoon.innerHTML = ''; viewSun.setAttribute('opacity', 0); viewSky.setAttribute('fill', '#0B1020'); moonShadow.setAttribute('opacity', 0);
        if (Math.abs(off) < 5) { kind = 'solar'; viewSky.setAttribute('fill', '#1B2238'); viewSun.setAttribute('opacity', 1); viewMoon.append(S('circle', { cx: VX + (a > 0 ? 1 : -1) * off * 2, cy: VY, r: VR * 1.02, fill: '#0B1020' })); txt = 'Solar eclipse!';
          moonShadow.setAttribute('d', `M${moon.x} ${moon.y - MR}L${CX - ER + 6} ${CY - 6}V${CY + 6}L${moon.x} ${moon.y + MR}z`); moonShadow.setAttribute('opacity', .6); }
        else if (Math.abs(a) < 5) { kind = 'lunar'; viewMoon.append(S('circle', { cx: VX, cy: VY, r: VR * .8, fill: '#A3402A' })); txt = 'Lunar eclipse – a red Moon'; }
        else { const f = (1 + Math.cos(a * Math.PI / 180)) / 2; viewMoon.append(...phaseDisc(f, '#EDEDED')); kind = f > .93 ? 'full' : f < .05 ? 'new' : 'phase'; txt = kind === 'full' ? 'Full moon' : kind === 'new' ? 'New moon – almost invisible' : f > .5 ? 'Gibbous moon' : f > .45 ? 'Half moon' : 'Crescent moon'; }
        viewTxt.textContent = txt; moonFace.setAttribute('fill', kind === 'lunar' ? '#8A3A28' : '#D9D9D9'); return kind;
      }
      function frame() { const k = view(); if (k !== last) last = k; raf = requestAnimationFrame(frame); }
      raf = requestAnimationFrame(frame);
      const orbitT = K.target(null, [CX - OR - 60, CY - OR - 60, 2 * OR + 120, 2 * OR + 120], { label: 'the Moon’s orbit', accept: it => it.kind === 'moon', take: async it => {
        if (inside()) return api.slip('The Moon goes on its orbit – the dashed circle – not on Earth.'), false;
        const a = ang() * Math.PI / 180; it.place(CX + Math.cos(a) * OR, CY + Math.sin(a) * OR); it.home = [it.x, it.y]; tone('clink');
        const k = view();
        if (k === 'full') api.done('full', 'The Moon is on the far side of Earth, so we see its whole sunlit face.');
        else if (k === 'solar') api.done('solar', 'The Moon blocks the Sun, and its shadow falls on Earth.');
        else if (k === 'lunar') api.done('lunar', 'Earth blocks the sunlight. A little red light bends through Earth’s air, so the Moon looks red.');
        else if (k === 'new' && !api.is('solar')) api.say('Nearly in line! Move it a tiny bit more, so the Sun, Moon and Earth are exactly in a row.');
        else if (Math.abs(ang()) < 25 && !api.is('lunar') && api.is('full')) api.say('Close to Earth’s shadow. For a lunar eclipse, put the Moon right inside it.');
        else api.say(`From Earth you see a ${viewTxt.textContent.toLowerCase()}.`);
        return true; } });
      const at = deg => [CX + Math.cos(deg * Math.PI / 180) * OR, CY + Math.sin(deg * Math.PI / 180) * OR];
      function hint(mid) { const to = at(mid === 'full' ? -16 : mid === 'solar' ? 180 : 0); return { from: [moon.x, moon.y], to, say: mid === 'full' ? 'Drag the Moon to the far side of Earth, just above the shadow.' : mid === 'solar' ? 'Drag the Moon exactly between the Sun and Earth.' : 'Drag the Moon right into the middle of Earth’s shadow.' }; }
      const glide = async (from, to) => { for (let k = 1; k <= 24; k++) { const d = from + (to - from) * k / 24; moon.place(...at(d)); await api.wait(45); } await orbitT.take(moon); };
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to space. Sunlight comes from the left. Drag the Moon around Earth, and watch the view from Earth in the window.'); await cue(0, 4500);
        await say('Goal one. Put the Moon on the far side of Earth, but not in the shadow. We see the whole sunlit face: a full moon.'); await a.hand([moon.x, moon.y], at(-16)); await glide(-90, -16); await cue(1, 800);
        await say('Goal two. Move the Moon exactly between the Sun and Earth. It blocks the Sun: a solar eclipse.'); await a.hand([moon.x, moon.y], at(-180)); await glide(-16, -180); await cue(2, 800);
        await say('Goal three. Move the Moon into Earth’s shadow, exactly in line. That is a lunar eclipse, and the Moon turns red.'); await glide(180, 360); await cue(3, 2000);
      }
      async function auto() {   // tests only: reach every goal
        for (const d of [-16, 180, 0]) { moon.place(...at(d)); await orbitT.take(moon); }
      }
      const report = () => ['A full moon happens when the Moon is on the far side of Earth from the Sun.', 'A solar eclipse: the Moon is exactly between the Sun and Earth, and blocks the Sun.', 'A lunar eclipse: Earth is exactly between the Sun and Moon, and its shadow falls on the Moon. The Moon’s orbit is tilted, so eclipses do not happen every month.'];
      return { hint, demo, auto, report, stop: () => cancelAnimationFrame(raf) };
    }
  });
})();
