/* Stage 4 · Unit 2 · Energy – unit experiment: energy changes in devices, energy along a food chain, a wind turbine */
(function () {
  const { sorter, dragKit, slider, tone } = CamExp.kit;
  CamExp.add('stage4-unit02', {
    title: 'Energy explorer',
    aim: 'Match devices to the energy they give out, follow energy from the Sun along a food chain, then turn up the wind to light a bulb.',
    goal: 'describe energy changes and show how energy passes from the Sun to living things.',
    video: 'media/xp/s4u02-guide.mp4', poster: 'media/xp/s4u02-guide.jpg',
    brief: {
      task: 'Energy makes things happen. It cannot be made or destroyed, only changed from one kind to another.',
      todo: ['Drag each device to the energy it gives out.', 'Drag the Sun, grass, cow and person into order.', 'Slide the wind speed up until the bulb is bright.'],
      nottodo: ['Plug anything into a real socket.', 'Think energy gets used up – it changes form.']
    },
    start: 'Goal 1: what does each device change electricity into?',
    missions: [
      { id: 'devices', short: 'Devices', t: 'Match four devices', how: 'Drag each device to the energy it gives out.' },
      { id: 'chain', short: 'Food energy', t: 'Follow the energy', how: 'Drag Sun, grass, cow and person into order.' },
      { id: 'wind', short: 'Wind', t: 'Light the bulb with wind', how: 'Slide the wind speed to the top.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Boxes for kinds of energy, a food chain to order and a wind turbine with a bulb' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const P = [0, 1, 2].map(i => add(S('g', i ? { style: 'display:none' } : {})));
      const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none');
      const into = (g, f) => { const n = svg.childNodes.length, r = f(); while (svg.childNodes.length > n) g.append(svg.childNodes[n]); return r; };   // build a kit widget on svg, then move it into a panel
      const row = n => Array.from({ length: n }, (_, i) => [480 - (n - 1) * 72 + i * 144, 500]);
      P[0].append(S('text', { x: 480, y: 46, 'text-anchor': 'middle', class: 'xp-lbl' }, 'Electricity goes in. What comes out?'));
      const A = sorter(svg, api, K, { g: P[0], mid: 'devices', msg: 'A torch gives light, a radio sound, a heater heat and a fan movement.', r: 30,
        bins: [['Light', '#FFF6CC'], ['Sound', '#E6E0F5'], ['Heat', '#FBE3D6'], ['Movement', '#E3F2DD']].map(([l, f], i) => ({ id: l, label: l, x: 40 + i * 225, y: 80, w: 200, h: 230, one: true, fill: f })),
        items: [{ n: 'heater', bin: 'Heat', col: '#E0533B' }, { n: 'torch', bin: 'Light', col: '#F5C542' }, { n: 'fan', bin: 'Movement', col: '#9FD8DF' }, { n: 'radio', bin: 'Sound', col: '#8A94A6' }],
        homes: row(4), why: t => ({ heater: 'A heater warms the room.', torch: 'A torch shines.', fan: 'A fan spins round.', radio: 'A radio plays music.' })[t.n],
        after: () => setTimeout(() => show(1), 1200) });
      P[1].append(S('text', { x: 480, y: 46, 'text-anchor': 'middle', class: 'xp-lbl' }, 'Where does the energy in our food come from?'));
      [0, 1, 2].forEach(i => P[1].append(S('path', { d: `M${245 + i * 200} 200h30m-10 -8l10 8l-10 8`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 })));
      const B = sorter(svg, api, K, { g: P[1], mid: 'chain', msg: 'Energy flows from the Sun to plants, to animals that eat them, and to us.', r: 32,
        bins: ['Sun', 'grass', 'cow', 'person'].map((l, i) => ({ id: l, label: String(i + 1), x: 90 + i * 200, y: 110, w: 150, h: 180, one: true })),
        items: [{ n: 'cow', bin: 'cow', col: '#fff' }, { n: 'person', bin: 'person', col: '#FBE3D6' }, { n: 'Sun', bin: 'Sun', col: '#F5C542' }, { n: 'grass', bin: 'grass', col: '#8BC97A' }],
        homes: row(4), why: () => 'Start with where all the energy comes from: the Sun.',
        after: () => setTimeout(() => show(2), 1200) });
      // wind turbine
      const g = P[2];
      g.append(S('path', { d: 'M296 470l8 -260h12l8 260z', fill: '#E6ECF4', stroke: '#2F3B57', 'stroke-width': 2 }));
      const blades = S('g', { transform: 'translate(310 205)' }, ...[0, 120, 240].map(r => S('path', { d: 'M0 0l-8 -110q8 -12 16 0z', fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2, transform: `rotate(${r})` })), S('circle', { r: 10, fill: '#2F3B57' })); g.append(blades);
      g.append(S('path', { d: 'M324 440H640V300', fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }));
      const glow = S('circle', { cx: 640, cy: 260, r: 60, fill: '#FFE07A', opacity: 0 }); g.append(glow);
      g.append(S('circle', { cx: 640, cy: 260, r: 32, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { x: 640, y: 340, 'text-anchor': 'end', class: 'xp-sm2' }, ''));
      const note = S('text', { x: 760, y: 266, class: 'xp-lbl2' }, 'bulb off'); g.append(note);
      let spin = 0, speed = 0; const tick = () => { if (!el.isConnected) return; spin += speed; blades.setAttribute('transform', `translate(310 205) rotate(${spin})`); requestAnimationFrame(tick); }; requestAnimationFrame(tick);
      const s3 = into(g, () => slider(svg, 300, 540, 360, 0, 5, 1, 0, v => { speed = v * 3; glow.setAttribute('opacity', v / 5); note.textContent = v ? (v === 5 ? 'bulb bright' : 'bulb glowing') : 'bulb off'; if (v) tone('clink'); if (v === 5 && !api.is('wind')) api.done('wind', 'Moving air turns the turbine; it changes movement energy into electricity, then light.'); }, api, { title: 'Wind speed', label: 'wind speed' }));
      s3.set(0, true);
      function hint(mid) { if (mid === 'wind') return { from: s3.knobXY(), to: s3.xyOf(5), say: 'Slide the wind speed to 5.' }; return ({ devices: A, chain: B })[mid].hint(); }
      async function blow(hand) { if (hand) await hand(s3.knobXY(), s3.xyOf(5)); while (s3.value < 5) { s3.set(s3.value + 1); await api.wait(300); } }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome, energy explorer!'); await cue(0, 2200);
        await say('Goal one. A torch changes electricity into light, a radio into sound, a heater into heat and a fan into movement.'); await A.all(a.hand); await cue(1, 1500);
        await say('Goal two. Energy starts at the Sun. Grass uses it to grow, the cow eats the grass, and we get energy from the cow.'); await B.all(a.hand); await cue(2, 1500);
        await say('Goal three. More wind spins the turbine faster and makes more electricity. The bulb gets brighter!'); await blow(a.hand); await cue(3, 1500);
      }
      async function auto() { await A.all(); await api.wait(1300); await B.all(); await api.wait(1300); await blow(); }   // tests only
      const report = () => ['Devices change electrical energy into light, sound, heat or movement.', 'The energy in food starts at the Sun and passes along food chains.', 'A wind turbine changes movement energy into electrical energy.'];
      return { hint, demo, auto, report };
    }
  });
})();
