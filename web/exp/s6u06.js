/* Stage 6 · Unit 6 · Light and the Solar System – unit experiment: aim a mirror, make a hidden coin appear, order the planets */
(function () {
  const { tone, dragKit, slider } = CamExp.kit;
  CamExp.add('stage6-unit06', {
    title: 'Light and space lab',
    aim: 'Turn a mirror so a torch beam hits a star, use water to bend light and reveal a hidden coin, then put the planets in order from the Sun.',
    goal: 'use reflection and refraction, and order the eight planets from the Sun.',
    video: 'media/xpv/s6u06-guide.mp4', poster: 'media/xpv/s6u06-guide.jpg',
    brief: {
      task: 'Light travels in straight lines. A mirror reflects it; water bends it (refraction). Then build the Solar System.',
      todo: ['Slide the mirror angle until the beam hits the star.', 'Drag the jug onto the cup.', 'Drag each planet into its place, nearest the Sun first.'],
      nottodo: ['Measure the angles – the slider shows them.', 'Look at the real Sun – ever.', 'Get the order right first time – a wrong place sends it back.']
    },
    start: 'Goal 1: aim the beam at the star.',
    missions: [
      { id: 'mirror', short: 'Reflection', t: 'Reflect the beam onto the star', how: 'Slide the mirror angle until the light hits the star.' },
      { id: 'coin', short: 'Refraction', t: 'Make the hidden coin appear', how: 'Drag the jug of water onto the cup.' },
      { id: 'planets', short: 'Planets', t: 'Put the planets in order', how: 'Drag each planet into the next place from the Sun.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A torch, a mirror and a star; a cup hiding a coin with a jug of water; and the Sun with eight empty planet places' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      // mirror
      const mx = 300, my = 180;
      add(S('path', { d: 'M40 166h50l14 -10v48l-14 -10h-50z', fill: '#F0A35E', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: 66, y: 228, 'text-anchor': 'middle', class: 'xp-sm2' }, 'torch'));
      add(S('path', { d: `M104 ${my}H${mx}`, stroke: '#F5C542', 'stroke-width': 5 }));
      const beam = add(S('path', { d: '', stroke: '#F5C542', 'stroke-width': 5, 'stroke-linecap': 'round' }));
      const mirror = add(S('path', { d: '', stroke: '#5B6577', 'stroke-width': 8, 'stroke-linecap': 'round' }));
      const tx = mx - 75, ty = my - 130;   // 120 degrees from the mirror = a mirror angle of 60
      const star = add(S('path', { d: `M${tx} ${ty - 22}l6 15h16l-13 10l5 16l-14 -10l-14 10l5 -16l-13 -10h16z`, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 }));
      const draw = a => { const r = a * Math.PI / 180, u = [Math.cos(r), -Math.sin(r)], d = [Math.cos(2 * r), -Math.sin(2 * r)]; mirror.setAttribute('d', `M${mx - 40 * u[0]} ${my - 40 * u[1]}L${mx + 40 * u[0]} ${my + 40 * u[1]}`); beam.setAttribute('d', `M${mx} ${my}l${d[0] * 200} ${d[1] * 200}`); };
      const sl = slider(svg, 120, 290, 240, 20, 80, 5, 30, a => { draw(a); if (a === 60 && !api.is('mirror')) { star.setAttribute('fill', '#F5C542'); tone('clink'); api.done('mirror', 'The light hits the mirror and reflects off at the same angle – the star lights up.'); } }, api, { title: 'Mirror angle', label: 'mirror angle', unit: '°' });
      sl.set(30, true); draw(30);
      // coin in a cup
      const eye = [560, 62], cupX = 740, cupY = 260, surface = [708, 172];   // surface: where the light leaves the water (n = 1.33), 9 px above the rim of the cup at its side
      add(S('circle', { cx: eye[0], cy: eye[1], r: 14, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 }), S('circle', { cx: eye[0] + 4, cy: eye[1], r: 5, fill: '#2F3B57' }), S('text', { x: eye[0], y: eye[1] - 24, 'text-anchor': 'middle', class: 'xp-sm2' }, 'your eye'));
      const water = add(S('rect', { x: cupX - 60, y: cupY - 10, width: 120, height: 0, fill: '#9CC9EC', opacity: .8 }));
      add(S('path', { d: `M${cupX - 60} ${cupY - 100}v100h120v-100`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }));
      const coin = add(S('ellipse', { cx: cupX + 30, cy: cupY - 6, rx: 18, ry: 5, fill: '#E7C04E', stroke: '#2F3B57' }));
      const sight = add(S('path', { d: `M${cupX + 30} ${cupY - 6}L${cupX - 60} 172`, fill: 'none', stroke: '#2F3B57', 'stroke-dasharray': '6 6', 'stroke-width': 2 }));
      const block = add(S('text', { x: cupX - 70, y: 196, 'text-anchor': 'end', class: 'xp-sm2' }, 'the cup blocks the light'));
      const coinLbl = add(S('text', { x: cupX, y: cupY + 26, 'text-anchor': 'middle', class: 'xp-sm2' }, 'Can you see the coin? Not yet.'));
      const jug = K.item(add(S('g', {}, S('path', { d: 'M-24 -30h40l6 50h-52z', fill: '#BFE3F7', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M16 -20q20 4 10 24', fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }))), { label: 'jug of water', kind: 'jug', home: [880, 90] });
      const cupT = K.target(null, [cupX - 70, cupY - 120, 140, 130], { label: 'the cup', accept: it => it.kind === 'jug', take: async it => {
        await K.tween(it, [cupX - 30, cupY - 130], 200); tone('pour');
        for (let k = 1; k <= 16; k++) { water.setAttribute('y', cupY - k * 5.5); water.setAttribute('height', k * 5.5); await api.wait(50); }
        block.textContent = ''; sight.setAttribute('d', `M${cupX + 30} ${cupY - 6}L${surface[0]} ${surface[1]}L${eye[0]} ${eye[1]}`); sight.setAttribute('stroke', '#F5C542'); sight.setAttribute('stroke-dasharray', '');
        coinLbl.textContent = 'Now you can see it!'; it.g.style.display = 'none';
        api.done('coin', 'Light bends (refracts) as it leaves the water, so the coin comes into view.'); return true; } });
      // solar system
      add(S('rect', { x: 0, y: 340, width: 960, height: 260, fill: '#1B2433' }), S('circle', { cx: -20, cy: 470, r: 90, fill: '#F5C542' }), S('text', { x: 20, y: 476, style: 'font-size:14px;font-weight:700;fill:#2F3B57' }, 'Sun'));
      add(S('text', { x: 120, y: 368, style: 'font-size:13px;font-weight:700;fill:#C9D3E0' }, 'Nearest the Sun first →'));
      const PL = [['Mercury', 7, '#A8A29E'], ['Venus', 11, '#E8C98A'], ['Earth', 12, '#5AA7E0'], ['Mars', 9, '#D8643A'], ['Jupiter', 26, '#D9A86C'], ['Saturn', 22, '#E7D08A'], ['Uranus', 16, '#9FD8DF'], ['Neptune', 16, '#4F7BD8']].map(([n, r, c], i) => ({ n, r, c, x: 130 + i * 102, y: 470 }));
      const order = [5, 2, 7, 0, 4, 1, 6, 3];
      PL.forEach((p, i) => {
        add(S('circle', { cx: p.x, cy: p.y, r: 30, fill: 'none', stroke: '#5B6577', 'stroke-dasharray': '5 5', 'stroke-width': 2 }));
        p.lbl = add(S('text', { x: p.x, y: p.y + 50, 'text-anchor': 'middle', style: 'font-size:13px;fill:#8A94A6' }, String(i + 1)));
      });
      order.forEach((pi, k) => { const p = PL[pi]; p.it = K.item(add(S('g', {}, S('circle', { r: p.r, fill: p.c, stroke: '#fff', 'stroke-width': 1.5 }), p.n === 'Saturn' ? S('ellipse', { rx: 34, ry: 7, fill: 'none', stroke: '#E7D08A', 'stroke-width': 3 }) : S('g', {}), S('text', { y: -40, 'text-anchor': 'middle', style: 'font-size:13px;font-weight:700;fill:#E6ECF4' }, p.n))), { label: p.n, kind: p.n, home: [130 + k * 102, 560] }); });
      PL.forEach((p, i) => p.t = K.target(null, [p.x - 40, p.y - 40, 80, 80], { label: `place ${i + 1} from the Sun`, accept: () => true, take: async it => {
        if (p.done) return false;
        const want = PL.find(x => !x.done);
        if (it.kind !== p.n) { api.slip(p === want ? `Not ${it.kind}. Which planet is number ${i + 1} from the Sun?` : `Fill the places in order: next is place ${PL.indexOf(want) + 1}.`); return false; }
        await K.tween(it, [p.x, p.y], 150); it.lock = true; p.done = true; p.lbl.style.fill = '#E6ECF4'; p.lbl.textContent = String(i + 1); tone('clink');
        if (PL.every(x => x.done)) api.done('planets', 'Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune.');
        return true; } }));
      function hint(mid) {
        if (mid === 'mirror') return { from: sl.knobXY(), to: sl.xyOf(60), say: 'Slide the mirror angle to 60 degrees.' };
        if (mid === 'coin') return { from: [jug.x, jug.y], to: [cupX, cupY - 60], say: 'Drag the jug onto the cup.' };
        const p = PL.find(x => !x.done); return { from: [p.it.x, p.it.y], to: [p.x, p.y], say: `${p.n} goes in place ${PL.indexOf(p) + 1}.` };
      }
      async function put(p, hand) { if (hand) await hand([p.it.x, p.it.y], [p.x, p.y]); p.it.place(p.x, p.y); if (!(await p.t.take(p.it))) p.it.back(); await api.wait(150); }
      async function aim(hand) { if (hand) await hand(sl.knobXY(), sl.xyOf(60)); for (let a = 35; a <= 60; a += 5) { sl.set(a); await api.wait(150); } }
      async function pour(hand) { if (hand) await hand([jug.x, jug.y], [cupX, cupY - 60]); jug.place(cupX, cupY - 60); await cupT.take(jug); }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the light and space lab!'); await cue(0, 2400);
        await say('Goal one. Turn the mirror until the reflected beam hits the star.'); await aim(a.hand); await cue(1, 600);
        await say('Goal two. Pour water into the cup. The light bends, and the coin appears!'); await pour(a.hand); await cue(2, 600);
        await say('Goal three. Put the planets in order from the Sun, from Mercury out to Neptune.'); for (const [i, p] of PL.entries()) await put(p, i ? null : a.hand); await cue(3, 1500);
      }
      async function auto() { await aim(); await pour(); for (const p of PL) await put(p); }   // tests only
      const report = () => ['A mirror reflects light: the beam bounces off at the same angle it hits.', 'Light bends (refracts) when it passes from water into air, so the hidden coin came into view.', 'The planets in order from the Sun: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune.'];
      return { hint, demo, auto, report };
    }
  });
})();
