/* Stage 8 · Unit 10 · Light – unit experiment: reflection, refraction and colour filters */
(function () {
  const { tone, dragKit, slider, notebook } = CamExp.kit;
  CamExp.add('stage8-unit10', {
    title: 'Mirrors, glass and filters',
    aim: 'Turn a mirror to aim a light ray at a target, see a ray bend in a glass block, and use colour filters to change the colours objects appear.',
    goal: 'use reflection, refraction and colour filters to control light.',
    video: 'media/xp/s8u10-guide.mp4', poster: 'media/xp/s8u10-guide.jpg',
    brief: {
      task: 'Three light puzzles. Aim a ray at the star with a mirror. Put a glass block in a ray and change the angle. Then choose the filter that makes the red apple look black while the leaf still looks green.',
      todo: ['Turn the mirror with its slider until the reflected ray hits the star.', 'Drag the glass block into the ray, then try three different angles.', 'Drag a colour filter in front of the lamp.'],
      nottodo: ['Measure the angles with a protractor – they are shown for you.', 'Use every filter.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: turn the mirror to hit the star.',
    missions: [
      { id: 'mirror', short: 'Aim with a mirror', t: 'Reflect the ray onto the star', how: 'Move the mirror slider. The angle of reflection always equals the angle of incidence.' },
      { id: 'block', short: 'Bend light in glass', t: 'Refract the ray at three angles', how: 'Drag the glass block into the ray. Then move the angle slider to three different angles.' },
      { id: 'filter', short: 'Use a colour filter', t: 'Make the apple look black but the leaf green', how: 'Drag one filter in front of the lamp. A filter only lets its own colour through.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg xp-dark', role: 'application', 'aria-label': 'Three light puzzles: a ray box and a mirror with a star target, a ray box and a glass block, and a lamp with colour filters and coloured objects' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#1B2238' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#3B3446' }), S('path', { d: 'M470 20v290M20 310h920', stroke: '#3B4766', 'stroke-width': 2 }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Test', 'Angles', 'What happened']);
      const W = 'fill:#C9D3E0!important';
      const box = (x, y, rot = 0) => add(S('g', { transform: `translate(${x} ${y}) rotate(${rot})` }, S('rect', { x: -34, y: -14, width: 44, height: 28, rx: 4, fill: '#5B6577', stroke: '#C9D3E0', 'stroke-width': 2 }), S('rect', { x: 10, y: -4, width: 6, height: 8, fill: '#FFE98A' })));
      // A: the mirror
      const MX = 330, MY = 190, SY = 190, STAR = [120, 70];
      box(60, SY); add(S('text', { x: 60, y: SY + 34, 'text-anchor': 'middle', class: 'xp-sm2', style: W }, 'ray box'));
      const rayA = add(S('path', { d: '', fill: 'none', stroke: '#FFE14D', 'stroke-width': 3 })), normA = add(S('path', { d: '', stroke: '#8A94A6', 'stroke-dasharray': '5 5' }));
      const mirror = add(S('rect', { x: -5, y: -50, width: 10, height: 100, fill: '#BFE3F7', stroke: '#fff', 'stroke-width': 2 }));
      const star = add(S('path', { d: 'M0 -16l5 11h12l-10 7l4 12l-11 -7l-11 7l4 -12l-10 -7h12z', fill: '#FFD84D', transform: `translate(${STAR[0]} ${STAR[1]})` }));
      const angA = add(S('text', { x: 240, y: 302, 'text-anchor': 'middle', class: 'xp-sm2', style: W }, ''));
      let ma = 0;
      function drawA() {
        const a = ma * Math.PI / 180, n = [-Math.cos(a), -Math.sin(a)], d = [1, 0], dn = d[0] * n[0] + d[1] * n[1], r = [d[0] - 2 * dn * n[0], d[1] - 2 * dn * n[1]];
        mirror.setAttribute('transform', `translate(${MX} ${MY}) rotate(${ma})`);
        const L = 320, end = [MX + r[0] * L, MY + r[1] * L];
        rayA.setAttribute('d', `M80 ${SY}L${MX} ${MY}L${end[0]} ${end[1]}`); normA.setAttribute('d', `M${MX} ${MY}l${n[0] * 90} ${n[1] * 90}`);
        const i = Math.round(Math.abs(ma)); angA.textContent = `angle of incidence ${i}° = angle of reflection ${i}°`;
        const t = (STAR[0] - MX) * r[0] + (STAR[1] - MY) * r[1], px = MX + r[0] * t - STAR[0], py = MY + r[1] * t - STAR[1];
        return t > 0 && Math.hypot(px, py) < 12;
      }
      const mS = slider(svg, 40, 270, 200, -40, 40, 1, 0, v => { ma = v; const hit = drawA(); if (hit && !api.is('mirror')) { tone('clink'); star.setAttribute('fill', '#fff'); nb.row('m', ['Mirror', `${Math.abs(v)}° in, ${Math.abs(v)}° out`, 'hit the star']); api.done('mirror', `Hit! The angle of incidence equals the angle of reflection: ${Math.abs(v)}°.`); } }, api, { title: 'turn the mirror', label: 'mirror angle', unit: '°' });
      drawA();
      const aimA = (() => { for (let v = -40; v <= 40; v++) { ma = v; if (drawA()) { ma = 0; drawA(); return v; } } ma = 0; drawA(); return 0; })();
      // B: the glass block
      const PX = 700, TOP = 160, BOT = 250;
      const rayB = add(S('path', { d: '', fill: 'none', stroke: '#FFE14D', 'stroke-width': 3 })), normB = add(S('path', { d: `M${PX} ${TOP - 70}v${BOT - TOP + 140}`, stroke: '#8A94A6', 'stroke-dasharray': '5 5' }));
      const angB = add(S('text', { x: 700, y: 302, 'text-anchor': 'middle', class: 'xp-sm2', style: W }, ''));
      const slot = add(S('rect', { x: PX - 90, y: TOP, width: 180, height: BOT - TOP, fill: 'none', stroke: '#3B4766', 'stroke-dasharray': '6 6', 'stroke-width': 2 }));
      const block = K.item(add(S('g', {}, S('rect', { x: -90, y: -45, width: 180, height: 90, fill: '#BFE3F7', 'fill-opacity': .35, stroke: '#BFE3F7', 'stroke-width': 2 }), S('text', { y: 6, 'text-anchor': 'middle', class: 'xp-sm2', style: W }, 'glass block'))), { label: 'glass block', kind: 'block', home: [830, 70] });
      let inc = 30, inBlock = false; const tried = new Set();
      function drawB() {
        const i = inc * Math.PI / 180, start = [PX - Math.sin(i) * 100, TOP - Math.cos(i) * 100];
        if (!inBlock) { rayB.setAttribute('d', `M${start[0]} ${start[1]}L${PX + Math.sin(i) * 240} ${TOP + Math.cos(i) * 240}`); angB.textContent = `angle of incidence ${inc}°`; return; }
        const r = Math.asin(Math.sin(i) / 1.5), bx = PX + Math.tan(r) * (BOT - TOP);
        rayB.setAttribute('d', `M${start[0]} ${start[1]}L${PX} ${TOP}L${bx} ${BOT}L${bx + Math.sin(i) * 100} ${BOT + Math.cos(i) * 100}`);
        angB.textContent = `incidence ${inc}° → inside the glass ${Math.round(r * 180 / Math.PI)}°`; return Math.round(r * 180 / Math.PI);
      }
      drawB();
      const bS = slider(svg, 500, 40, 180, 10, 60, 5, 30, v => { inc = v; const r = drawB(); if (inBlock && !tried.has(v)) { tried.add(v); nb.row('b' + v, ['Glass block', `${v}° in air, ${r}° in glass`, 'bends towards the normal']); if (tried.size >= 3) api.done('block', 'Light slows down in glass and bends towards the normal. It bends back when it leaves.'); } }, api, { title: 'ray angle', label: 'ray angle', unit: '°' });
      const blockT = K.target(slot, [PX - 110, TOP - 30, 220, BOT - TOP + 60], { label: 'the gap in the ray', accept: it => it.kind === 'block', take: async it => {
        await K.tween(it, [PX, (TOP + BOT) / 2], 200); it.lock = true; inBlock = true; tone('clink'); const r = drawB(); tried.add(inc); nb.row('b' + inc, ['Glass block', `${inc}° in air, ${r}° in glass`, 'bends towards the normal']);
        api.say('The ray bends as it enters the glass. Now move the angle slider.'); return true; } });
      // C: filters
      const LY = 440;
      add(S('circle', { cx: 80, cy: LY, r: 30, fill: '#FFF7D6', stroke: '#C9D3E0', 'stroke-width': 2 }), S('text', { x: 80, y: LY + 50, 'text-anchor': 'middle', class: 'xp-sm2', style: W }, 'white lamp'));
      const beam = add(S('path', { d: `M110 ${LY - 22}L700 ${LY - 70}V${LY + 70}L110 ${LY + 22}z`, fill: '#FFF7D6', opacity: .25 }));
      const fslot = add(S('rect', { x: 220, y: LY - 50, width: 24, height: 100, fill: 'none', stroke: '#8A94A6', 'stroke-dasharray': '5 5', 'stroke-width': 2 })); add(S('text', { x: 232, y: LY - 58, 'text-anchor': 'middle', class: 'xp-sm2', style: W }, 'filter here'));
      const apple = add(S('circle', { cx: 430, cy: LY, r: 34, fill: '#E2231A' })), leaf = add(S('path', { d: `M520 ${LY + 30}q-10 -60 60 -70q10 60 -60 70z`, fill: '#2E8B3E' })), card = add(S('rect', { x: 620, y: LY - 34, width: 60, height: 68, fill: '#fff' }));
      ['red apple', 'green leaf', 'white card'].forEach((t, i) => add(S('text', { x: [430, 550, 650][i], y: LY + 62, 'text-anchor': 'middle', class: 'xp-sm2', style: W }, t)));
      const FC = { red: '#E2231A', green: '#2E8B3E', blue: '#2363AE' };
      let cur = null;
      function seen(f) {
        apple.setAttribute('fill', !f || f === 'red' ? '#E2231A' : '#111'); leaf.setAttribute('fill', !f || f === 'green' ? '#2E8B3E' : '#111'); card.setAttribute('fill', f ? FC[f] : '#fff');
        beam.setAttribute('fill', f ? FC[f] : '#FFF7D6');
      }
      const F = ['red', 'green', 'blue'].map((c, i) => { const it = K.item(add(S('g', {}, S('rect', { x: -12, y: -50, width: 24, height: 100, rx: 3, fill: FC[c], opacity: .85, stroke: '#fff', 'stroke-width': 2 }))), { label: c + ' filter', kind: 'filter', home: [790 + i * 50, 460] }); it.c = c; return it; });
      add(S('text', { x: 840, y: 400, 'text-anchor': 'middle', class: 'xp-sm2', style: W }, 'filters'));
      const filtT = K.target(fslot, [190, LY - 70, 90, 140], { label: 'the filter holder', accept: it => it.kind === 'filter', take: async it => {
        if (cur && cur !== it) { cur.lock = false; cur.back(); }
        cur = it; await K.tween(it, [232, LY], 200); tone('clink'); seen(it.c);
        nb.row('f', ['Filter', it.c, `apple looks ${it.c === 'red' ? 'red' : 'black'}, leaf looks ${it.c === 'green' ? 'green' : 'black'}`]);
        if (it.c === 'green') api.done('filter', 'A green filter only lets green light through. The red apple has no green light to reflect, so it looks black.');
        else api.slip(it.c === 'red' ? 'The apple still looks red – and the leaf has turned black. Try another filter.' : 'Now both look black! The leaf must stay green. Try another filter.');
        return true; } });
      function hint(mid) {
        if (mid === 'mirror') return { from: mS.knobXY(), to: mS.xyOf(aimA), say: 'Move the mirror slider until the ray hits the star.' };
        if (mid === 'block') return !inBlock ? { from: [block.x, block.y], to: [PX, 205], say: 'Drag the glass block into the ray.' } : { from: bS.knobXY(), to: bS.xyOf([10, 30, 50, 60].find(v => !tried.has(v))), say: 'Move the angle slider to a new angle.' };
        const g = F[1]; return { from: [g.x, g.y], to: [232, LY], say: 'Which colour gets through to the leaf, but not to the apple? Try the green filter.' };
      }
      async function glide(sl, to) { const a = sl.value; for (let k = 1; k <= 12; k++) { sl.set(Math.round(a + (to - a) * k / 12)); await api.wait(70); } }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the light lab. Three puzzles: a mirror, a glass block, and colour filters.'); await cue(0, 3500);
        await say('Goal one. Turn the mirror until the reflected ray hits the star. The angle of incidence always equals the angle of reflection.'); await a.hand(mS.knobXY(), mS.xyOf(aimA)); await glide(mS, aimA); await cue(1, 800);
        await say('Goal two. Put the glass block in the ray. The light bends towards the normal as it enters the glass. Try different angles.'); await a.hand([block.x, block.y], [PX, 205]); await blockT.take(block); await glide(bS, 50); await glide(bS, 15); await cue(2, 800);
        await say('Goal three. Choose a filter to make the red apple look black, while the leaf stays green.'); await a.hand([F[0].x, F[0].y], [232, LY]); await cue(3, 2000);
      }
      async function auto() {   // tests only: reach every goal
        mS.set(aimA); await blockT.take(block); bS.set(50); bS.set(15); await filtT.take(F[1]);
      }
      const report = () => ['Reflection: the angle of incidence equals the angle of reflection.', 'Refraction: light slows down in glass and bends towards the normal; it bends away again when it leaves.', 'A filter lets only its own colour through. A red object under green light reflects no light, so it looks black.'];
      return { hint, demo, auto, report };
    }
  });
})();
