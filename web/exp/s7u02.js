/* Stage 7 · Unit 2 · Measurement – unit experiment: measure a leaf and a stone (length, mass, volume by displacement) */
(function () {
  const { tone, dragKit, sbutton, notebook, press } = CamExp.kit;
  CamExp.add('stage7-unit02', {
    title: 'Measuring a leaf and a stone',
    aim: 'Measure the length of a leaf with a ruler, the mass of a stone with a balance, and the volume of the stone by displacement.',
    goal: 'measure a length, a mass and a volume the way scientists do.',
    video: 'media/xp/s7u02-guide.mp4', poster: 'media/xp/s7u02-guide.jpg',
    brief: {
      task: 'Measure a leaf and a stone. Line the leaf up with zero on the ruler. Weigh the stone in a beaker, using the Tare button. Then find the stone’s volume by how much it makes the water rise.',
      todo: ['Drag the leaf onto the ruler so its end is at 0 cm.', 'Put the beaker on the balance, press Tare, then put the stone in the beaker.', 'Drag the arrow to the water level, drop the stone into the cylinder, and read the level again.'],
      nottodo: ['Do the subtraction – the volume of the stone is worked out for you.', 'Remember the numbers – they go in your table.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: measure the leaf. Where on the ruler should its end go?',
    missions: [
      { id: 'len', short: 'Measure a length', t: 'Measure the length of the leaf', how: 'Drag the leaf onto the ruler so the end of its stalk is exactly at 0 cm.' },
      { id: 'mass', short: 'Measure a mass', t: 'Measure the mass of the stone', how: 'Put the empty beaker on the balance and press Tare, so it reads 0. Then put the stone in the beaker.' },
      { id: 'vol', short: 'Measure a volume', t: 'Find the volume of the stone', how: 'Drag the arrow to the bottom of the water’s curved surface. Drop the stone in the cylinder, then move the arrow to the new level.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Lab bench: a ruler and a leaf, a balance with a beaker and a stone, and a measuring cylinder of water with a reading arrow' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const L = api.rnd(60, 110) / 10, MB = api.rnd(46, 62), MS = api.rnd(300, 800) / 10, W0 = api.rnd(20, 30) * 2, V = api.rnd(5, 11) * 2;
      const st = { pan: [], tare: 0, before: null, after: null, inCyl: false };
      const nb = notebook(api, 'Results', ['Measurement', 'Reading']);
      const row = (k, a, b) => nb.row(k, [a, b]);
      // the ruler: 0 cm at x=100, 25 px a centimetre, a blank end before the zero
      const R0 = 100, CM = 25;
      add(S('rect', { x: 60, y: 100, width: 410, height: 46, rx: 4, fill: '#FFE9A8', stroke: '#2F3B57', 'stroke-width': 2 }));
      for (let m = 0; m <= 14 * 10; m++) { const x = R0 + m * CM / 10, big = m % 10 === 0; add(S('path', { d: `M${x} 100v${big ? 18 : m % 5 === 0 ? 12 : 7}`, stroke: '#2F3B57', 'stroke-width': big ? 2 : 1 })); if (big) add(S('text', { x, y: 136, 'text-anchor': 'middle', class: 'xp-sm2' }, String(m / 10))); }
      add(S('text', { x: 440, y: 92, 'text-anchor': 'end', class: 'xp-sm2' }, 'cm'));
      const leafW = L * CM;
      const leaf = K.item(add(S('g', {}, S('path', { d: `M0 0h${leafW * .15}`, stroke: '#3E7B2E', 'stroke-width': 4, 'stroke-linecap': 'round' }), S('path', { d: `M${leafW * .15} 0q${leafW * .4} -34 ${leafW * .85} 0q${-leafW * .45} 34 ${-leafW * .85} 0z`, fill: '#6DBE45', stroke: '#3E7B2E', 'stroke-width': 2 }), S('path', { d: `M${leafW * .15} 0h${leafW * .8}`, stroke: '#3E7B2E', 'stroke-width': 1.5 }))), { label: 'leaf', kind: 'leaf', home: [120, 230] });
      const lenT = K.target(null, [40, 70, 450, 110], { label: 'the ruler', accept: it => it.kind === 'leaf', take: async it => {
        const dx = it.x - R0;
        if (Math.abs(dx) > K.near(12)) { api.slip(Math.abs(it.x - 60) < 14 ? 'The end of the ruler is not zero! Line the stalk up with the 0 mark.' : 'Line the end of the stalk up exactly with 0 cm, then read the other end.'); return false; }
        await K.tween(it, [R0, 160], 200); tone('clink');
        row('len', 'Length of the leaf', L.toFixed(1) + ' cm'); api.done('len', `The leaf is ${L.toFixed(1)} cm long.`); return true; } });
      // the balance
      add(S('rect', { x: 320, y: 430, width: 220, height: 56, rx: 10, fill: '#5B6577' }), S('rect', { x: 356, y: 444, width: 120, height: 30, rx: 5, fill: '#1F2633' }), S('path', { d: 'M430 430v-38', stroke: '#5B6577', 'stroke-width': 10 }));
      const disp = add(S('text', { x: 468, y: 466, 'text-anchor': 'end', style: 'font:700 20px monospace;fill:#7CF29C' }, '0.0 g'));
      const pan = add(S('ellipse', { cx: 430, cy: 390, rx: 90, ry: 12, fill: '#C9D3E0', stroke: '#2F3B57', 'stroke-width': 2 }));
      add(S('text', { x: 430, y: 506, 'text-anchor': 'middle', class: 'xp-sm2' }, 'balance (tap the pan to empty it)'));
      const show = () => { const m = st.pan.reduce((a, it) => a + (it.kind === 'beaker' ? MB : MS), 0) - st.tare; disp.textContent = m.toFixed(1) + ' g'; return m; };
      sbutton(svg, 484, 440, 50, 'Tare', () => tare(), api, { h: 36 });
      const beakerG = add(S('g', {}, S('path', { d: 'M-34 0v-60h68v60z', fill: '#EAF4FB', 'fill-opacity': .7, stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: 'M-40 -60h80', stroke: '#2F3B57', 'stroke-width': 3 })));
      const bk = K.item(beakerG, { label: 'beaker', kind: 'beaker', home: [250, 380] });
      const stoneG = add(S('path', { d: 'M-20 -4q-4 -18 12 -22q16 -6 26 8q8 14 -6 20q-16 6 -32 -6z', fill: '#8A8F98', stroke: '#2F3B57', 'stroke-width': 2 }));
      const stone = K.item(add(S('g', {}, stoneG)), { label: 'stone', kind: 'stone', home: [600, 470] });
      const panT = K.target(pan, [330, 300, 200, 110], { label: 'the balance pan', accept: it => it.kind === 'beaker' || it.kind === 'stone', take: it => onPan(it) });
      press(pan, 'balance pan: empty it', () => { if (!api.demoing) emptyPan(); });
      async function onPan(it) {
        if (st.pan.includes(it)) return false;
        if (it.kind === 'stone') {
          if (st.inCyl) return api.slip('The stone is wet now – weigh it before it goes in the water.'), false;
          if (!st.pan.includes(bk)) return api.slip('Put the beaker on first – a stone can roll off the pan.'), false;
          st.pan.push(it); it.lock = true; await K.tween(it, [436, 384], 200); tone('clink'); const m = show();
          if (st.tare === MB) { row('mass', 'Mass of the stone', MS.toFixed(1) + ' g'); stone.lock = false; stone.home = [436, 384]; api.done('mass', `The stone has a mass of ${MS.toFixed(1)} g.`); }
          else api.say(`The balance reads ${m.toFixed(1)} g – but that includes the beaker. Tap the pan to empty it, then press Tare after the beaker goes on.`, 'warn');
          return true;
        }
        st.pan.push(it); it.lock = true; await K.tween(it, [430, 388], 200); tone('clink'); show(); api.say('The beaker is on. It has mass too – press Tare to set the balance to 0.'); return true;
      }
      function emptyPan() { if (api.is('mass') || !st.pan.length) return; st.pan.forEach(it => { it.lock = false; it.back(); }); st.pan = []; st.tare = 0; show(); api.say('The pan is empty. Put the beaker on, then press Tare.'); }
      function tare() { if (st.pan.includes(stone)) return api.slip('Tare with only the beaker on the pan – not the stone.'); st.tare = st.pan.length ? MB : 0; show(); tone('clink'); if (st.pan.length) api.say('The balance reads 0.0 g with the beaker on. Now add the stone.'); }
      // the measuring cylinder: 0 ml at y=470, 3 px a millilitre
      const CX = 760, Y0 = 470, PX = 3, top = Y0 - 100 * PX;
      add(S('rect', { x: CX - 40, y: top - 10, width: 80, height: 100 * PX + 10, fill: '#fff', 'fill-opacity': .5 }));
      const water = add(S('rect', { x: CX - 38, y: Y0 - W0 * PX, width: 76, height: W0 * PX, fill: '#9CC9EC', opacity: .85 }));
      const men = add(S('path', { d: '', fill: 'none', stroke: '#2F6FA8', 'stroke-width': 2 }));
      add(S('path', { d: `M${CX - 40} ${top - 10}v${100 * PX + 10}h80v${-100 * PX - 10}`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }), S('rect', { x: CX - 60, y: Y0, width: 120, height: 12, rx: 3, fill: '#5B6577' }));
      for (let m = 0; m <= 100; m += 2) { const y = Y0 - m * PX, big = m % 10 === 0; add(S('path', { d: `M${CX - 40} ${y}h${big ? 18 : 9}`, stroke: '#2F3B57', 'stroke-width': big ? 2 : 1 })); if (big && m) add(S('text', { x: CX - 18, y: y + 5, class: 'xp-sm2' }, String(m))); }
      add(S('text', { x: CX, y: top - 18, 'text-anchor': 'middle', class: 'xp-sm2' }, 'ml'));
      const level = () => W0 + (st.inCyl ? V : 0);
      const drawMen = () => { const y = Y0 - level() * PX; water.setAttribute('y', y); water.setAttribute('height', level() * PX); men.setAttribute('d', `M${CX - 38} ${y - 5}q38 12 76 0`); };
      drawMen();
      const arrow = K.item(add(S('g', {}, S('path', { d: 'M0 0l22 -12v24z', fill: '#E2231A', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M22 0h40', stroke: '#E2231A', 'stroke-width': 5 }))), { label: 'reading arrow', kind: 'arrow', home: [880, 520 - 30] });
      add(S('text', { x: 910, y: 516, 'text-anchor': 'middle', class: 'xp-sm2' }, 'arrow'));
      const cylT = K.target(null, [CX - 60, top - 20, 220, 100 * PX + 30], { label: 'the measuring cylinder', accept: it => it.kind === 'arrow' || it.kind === 'stone', take: async it => {
        if (it.kind === 'stone') {
          if (!api.is('mass')) return api.slip('Weigh the stone first, while it is dry.'), false;
          if (st.before == null) return api.slip('Read the water level first – before the stone goes in.'), false;
          if (st.inCyl) return false;
          st.pan = st.pan.filter(x => x !== it); show(); await K.tween(it, [CX, top - 30], 200); await K.tween(it, [CX + 4, Y0 - 6], 500); it.lock = true; st.inCyl = true; tone('drip'); drawMen();
          api.say('Splash! The water level went up. Move the arrow to the new level.'); return true;
        }
        const ml = (Y0 - it.y) / PX, want = level();
        if (Math.abs(ml - want) > K.near(3.6) / PX) { api.slip(ml > want ? 'Too high – put the arrow at the bottom of the curved water surface.' : 'Too low – put the arrow at the bottom of the curved water surface.'); return false; }
        await K.tween(it, [CX + 40, Y0 - want * PX], 150); tone('clink');
        if (!st.inCyl) { st.before = want; row('v0', 'Water level before', want + ' ml'); api.say(`The water level is ${want} ml. Now drop the stone into the cylinder.`); }
        else { st.after = want; row('v1', 'Water level with the stone', want + ' ml'); row('vol', 'Volume of the stone', (want - st.before) + ' ml = ' + (want - st.before) + ' cm³'); api.done('vol', `The stone pushed the water up by ${want - st.before} ml, so its volume is ${want - st.before} cm³.`); }
        return false;   // the arrow stays free to move
      } });
      // keep the arrow where it was read, not back at home
      const back = arrow.back; arrow.back = () => (st.before != null && !api.is('vol') ? Promise.resolve() : back());
      function hint(mid) {
        if (mid === 'len') return { from: [leaf.x + 10, leaf.y], to: [R0 + 10, 160], say: 'Drag the leaf so the end of its stalk is at the 0 mark.' };
        if (mid === 'mass') {
          if (!st.pan.includes(bk)) return { from: [bk.x, bk.y - 30], to: [430, 380], say: 'Put the beaker on the balance pan.' };
          if (st.tare !== MB) return st.pan.includes(stone) ? { from: [430, 390], say: 'Tap the pan to empty it, then start again with just the beaker.' } : { from: [509, 458], say: 'Press Tare so the balance reads 0 with the beaker on.' };
          return { from: [stone.x, stone.y - 10], to: [436, 370], say: 'Now put the stone in the beaker.' };
        }
        const y = Y0 - level() * PX;
        if (st.before == null || st.inCyl) return { from: [arrow.x + 30, arrow.y], to: [CX + 50, y], say: 'Drag the arrow to the bottom of the curved water surface.' };
        return { from: [stone.x, stone.y - 10], to: [CX, top], say: 'Drop the stone into the cylinder.' };
      }
      async function demo(a) {
        let line = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(line); line++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Today you will measure a leaf and a stone: a length, a mass and a volume.'); await cue(0, 3500);
        await say('Goal one. Drag the leaf onto the ruler. The end of the stalk goes at zero, not at the end of the ruler.'); await a.hand([leaf.x + 10, leaf.y], [R0 + 10, 160]); leaf.place(R0, 160); await lenT.take(leaf); await cue(1, 1200);
        await say('Goal two. Put the beaker on the balance and press Tare, so it reads zero. Then put the stone in the beaker.'); await a.hand([bk.x, bk.y - 30], [430, 380]); await onPan(bk); await a.hand([509, 458]); tare(); await a.hand([stone.x, stone.y - 10], [436, 370]); await onPan(stone); await cue(2, 1500);
        await say('Goal three. Drag the arrow to the water level. Read the bottom of the curved surface.'); let y = Y0 - level() * PX; await a.hand([arrow.x + 30, arrow.y], [CX + 50, y]); arrow.place(CX + 40, y); await cylT.take(arrow); await cue(3, 1200);
        await say('Drop the stone into the water. The water rises. Read the new level, and the difference is the volume of the stone.'); await a.hand([stone.x, stone.y - 10], [CX, top]); await cylT.take(stone); y = Y0 - level() * PX; await a.hand([arrow.x + 30, arrow.y], [CX + 50, y]); arrow.place(CX + 40, y); await cylT.take(arrow); await cue(4, 1500);
      }
      async function auto() {   // tests only: reach every goal
        leaf.place(R0 + 3, 160); await lenT.take(leaf);
        await onPan(bk); tare(); await onPan(stone);
        arrow.place(CX + 40, Y0 - level() * PX); await cylT.take(arrow); await cylT.take(stone); arrow.place(CX + 40, Y0 - level() * PX); await cylT.take(arrow);
      }
      const report = () => [`Length of the leaf: ${L.toFixed(1)} cm – measured from the 0 mark.`, `Mass of the stone: ${MS.toFixed(1)} g – the Tare button took away the beaker’s mass.`, `Volume of the stone: ${st.after - st.before} cm³ – the rise in the water level (${st.after} ml − ${st.before} ml).`];
      return { hint, demo, auto, report };
    }
  });
})();
