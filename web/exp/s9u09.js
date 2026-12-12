/* Stage 9 · Unit 9 · Density – unit experiment: measure density, then float or sink */
(function () {
  const { tone, dragKit, notebook } = CamExp.kit;
  CamExp.add('stage9-unit09', {
    title: 'Will it float?',
    aim: 'Measure the mass and volume of four objects, work out their densities, and test whether objects less dense than water float.',
    goal: 'calculate density and use it to predict floating and sinking.',
    video: 'media/xp/s9u09-guide.mp4', poster: 'media/xp/s9u09-guide.jpg',
    brief: {
      task: 'density = mass ÷ volume. Weigh each object on the balance, then find its volume by how much it raises the water in the measuring cylinder. Water has a density of 1.0 g/cm³. Then drop the objects into the tank.',
      todo: ['Drag the stone onto the balance, then into the measuring cylinder.', 'Do the same for the wood, the cork and the plastic.', 'Drag all four objects into the tank of water.'],
      nottodo: ['Divide the numbers yourself – the density is worked out for you.', 'Read the scales – the readings are shown.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: weigh the stone, then find its volume.',
    missions: [
      { id: 'stone', short: 'Density of the stone', t: 'Find the density of the stone', how: 'Drag the stone onto the balance, then into the measuring cylinder.' },
      { id: 'all', short: 'Density of all four', t: 'Find the density of all four objects', how: 'Weigh each object and measure its volume.' },
      { id: 'tank', short: 'Float or sink', t: 'Test all four in the water tank', how: 'Drag each object into the tank. Which ones float?' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Four objects, a balance, a measuring cylinder of water and a tank of water' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Object', 'Mass (g)', 'Volume (cm³)', 'Density (g/cm³)', 'In water']);
      const O = [
        { n: 'stone', m: 65, v: 25, art: [S('path', { d: 'M-20 6q-6 -18 10 -22q18 -6 26 8q8 14 -6 18q-16 6 -30 -4z', fill: '#8A8F98', stroke: '#2F3B57', 'stroke-width': 2 })] },
        { n: 'wood', m: 21, v: 30, art: [S('rect', { x: -18, y: -14, width: 36, height: 26, fill: '#C9A26B', stroke: '#7A5230', 'stroke-width': 2 })] },
        { n: 'cork', m: 4, v: 16, art: [S('path', { d: 'M-12 -12h24l-4 24h-16z', fill: '#D9A86C', stroke: '#8C5A2E', 'stroke-width': 2 })] },
        { n: 'plastic', m: 42, v: 30, art: [S('rect', { x: -16, y: -14, width: 32, height: 28, rx: 6, fill: '#E2231A', stroke: '#2F3B57', 'stroke-width': 2 })] }
      ];
      O.forEach((o, i) => { o.d = Math.round(o.m / o.v * 100) / 100; o.it = K.item(add(S('g', {}, S('rect', { x: -26, y: -22, width: 52, height: 44, fill: '#fff', 'fill-opacity': .01 }), ...o.art)), { label: o.n, kind: 'obj', home: [80 + i * 80, 480] }); o.it.o = o; add(S('text', { x: 80 + i * 80, y: 515, 'text-anchor': 'middle', class: 'xp-sm2' }, o.n)); });
      const row = o => nb.row(o.n, [o.n, o.gm ? o.m : null, o.gv ? o.v : null, o.gm && o.gv ? o.d.toFixed(2) : null, o.t || null]);
      O.forEach(row);
      // balance
      add(S('rect', { x: 120, y: 350, width: 180, height: 50, rx: 8, fill: '#5B6577' }), S('rect', { x: 150, y: 362, width: 120, height: 28, rx: 4, fill: '#1F2633' }), S('path', { d: 'M210 350v-30', stroke: '#5B6577', 'stroke-width': 8 }), S('ellipse', { cx: 210, cy: 318, rx: 70, ry: 10, fill: '#C9D3E0', stroke: '#2F3B57', 'stroke-width': 2 }));
      const disp = add(S('text', { x: 260, y: 382, 'text-anchor': 'end', style: 'font:700 18px monospace;fill:#7CF29C' }, '0.0 g'));
      // cylinder: 0–100 cm³, 2.6 px per cm³, base at y=470
      const CX = 440, Y0 = 470, PX = 2.6, W0 = 40;
      const water = add(S('rect', { x: CX - 32, y: Y0 - W0 * PX, width: 64, height: W0 * PX, fill: '#9CC9EC', opacity: .85 }));
      add(S('path', { d: `M${CX - 34} ${Y0 - 270}v270h68v-270`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }));
      for (let v = 0; v <= 100; v += 10) add(S('path', { d: `M${CX - 34} ${Y0 - v * PX}h${v % 50 ? 8 : 14}`, stroke: '#2F3B57' }), ...(v % 20 ? [] : [S('text', { x: CX + 44, y: Y0 - v * PX + 4, class: 'xp-sm2' }, String(v))]));
      const vTxt = add(S('text', { x: CX, y: Y0 - 285, 'text-anchor': 'middle', class: 'xp-lbl2' }, '40 cm³'));
      // tank
      const TX = 760, TS = 330;
      add(S('rect', { x: TX - 170, y: TS, width: 340, height: 170, fill: '#BFE3F7', opacity: .8 }), S('path', { d: `M${TX - 174} ${TS - 40}v214h348v-214`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }), S('text', { x: TX, y: TS - 50, 'text-anchor': 'middle', class: 'xp-sm2' }, 'tank of water (1.0 g/cm³)'));
      let tankN = 0, busy = false;
      const balT = K.target(null, [120, 270, 180, 140], { label: 'the balance', accept: it => it.kind === 'obj', take: async it => {
        const o = it.o; if (busy) return false; busy = true;
        await K.tween(it, [210, 300], 200); tone('clink'); disp.textContent = o.m.toFixed(1) + ' g'; o.gm = true; row(o);
        api.say(`The ${o.n} has a mass of ${o.m} g. Now find its volume.`); await api.wait(600); disp.textContent = '0.0 g'; it.back(); busy = false; check(); return true; } });
      const cylT = K.target(null, [CX - 60, Y0 - 300, 120, 310], { label: 'the measuring cylinder', accept: it => it.kind === 'obj', take: async it => {
        const o = it.o; if (busy) return false; if (!o.gm) return api.slip(`Weigh the ${o.n} first, while it is dry.`), false;
        busy = true; await K.tween(it, [CX, Y0 - 290], 150); await K.tween(it, [CX, Y0 - 20], 400); tone('drip');
        water.setAttribute('y', Y0 - (W0 + o.v) * PX); water.setAttribute('height', (W0 + o.v) * PX); vTxt.textContent = `${W0 + o.v} cm³`;
        o.gv = true; row(o); api.say(`The water rose from ${W0} to ${W0 + o.v} cm³, so the ${o.n} has a volume of ${o.v} cm³.${o.n === 'cork' ? ' (We pushed it under with a thin pin.)' : ''} Density = ${o.m} ÷ ${o.v} = ${o.d.toFixed(2)} g/cm³.`, 'ok');
        await api.wait(1200); water.setAttribute('y', Y0 - W0 * PX); water.setAttribute('height', W0 * PX); vTxt.textContent = W0 + ' cm³'; it.back(); busy = false; check(); return true; } });
      function check() { if (O[0].gm && O[0].gv) api.done('stone', 'Stone: 2.60 g/cm³.'); if (O.every(o => o.gm && o.gv)) api.done('all', 'Now test them in the water tank. Which will float?'); }
      const tankT = K.target(null, [TX - 180, TS - 60, 360, 240], { label: 'the tank', accept: it => it.kind === 'obj', take: async it => {
        const o = it.o; if (!api.is('all')) return api.slip('Measure the density of all four objects first – then you can predict.'), false;
        const x = TX - 130 + tankN++ * 86, fl = o.d < 1; it.lock = true;
        await K.tween(it, [x, TS - 40], 200); await K.tween(it, [x, fl ? TS - 2 : TS + 150], 600); tone(fl ? 'clink' : 'drip');
        o.t = fl ? 'floats' : 'sinks'; row(o); api.say(`The ${o.n} (${o.d.toFixed(2)} g/cm³) ${o.t}: it is ${fl ? 'less' : 'more'} dense than water.`, 'ok');
        if (O.every(x => x.t)) api.done('tank', 'Objects less dense than water float; objects more dense than water sink.');
        return true; } });
      function hint(mid) {
        if (mid === 'tank') { const o = O.find(x => !x.t); return { from: [o.it.x, o.it.y], to: [TX, TS - 20], say: `Drop the ${o.n} into the tank.` }; }
        const o = mid === 'stone' ? O[0] : O.find(x => !(x.gm && x.gv));
        return !o.gm ? { from: [o.it.x, o.it.y], to: [210, 300], say: `Put the ${o.n} on the balance.` } : { from: [o.it.x, o.it.y], to: [CX, Y0 - 100], say: `Put the ${o.n} into the measuring cylinder.` };
      }
      async function measure(o, hand) { if (hand) await hand([o.it.x, o.it.y], [210, 300]); await balT.take(o.it); if (hand) await hand([o.it.x, o.it.y], [CX, Y0 - 100]); await cylT.take(o.it); }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Why do some things float and others sink? The answer is density.'); await cue(0, 3500);
        await say('Goal one. Weigh the stone on the balance, then lower it into the measuring cylinder. Density is mass divided by volume.'); await measure(O[0], a.hand); await cue(1, 600);
        await say('Goal two. Do the same for the wood, the cork and the plastic.'); for (const o of O.slice(1)) await measure(o); await cue(2, 600);
        await say('Goal three. Drop them into the tank. Anything less dense than water, one gram per cubic centimetre, floats.'); for (const o of O) { if (o === O[0]) await a.hand([o.it.x, o.it.y], [TX, TS - 20]); await tankT.take(o.it); } await cue(3, 1500);
      }
      async function auto() { for (const o of O) await measure(o); for (const o of O) await tankT.take(o.it); }   // tests only
      const report = () => ['Stone 2.60, plastic 1.40, wood 0.70, cork 0.25 g/cm³.', 'Water has a density of 1.0 g/cm³. The wood and cork are less dense, so they float; the stone and plastic sink.', 'density = mass ÷ volume.'];
      return { hint, demo, auto, report };
    }
  });
})();
