/* Stage 7 · Unit 7 · Properties of materials – unit experiment: test materials, then sort metals and non-metals */
(function () {
  const { tone, dragKit, notebook } = CamExp.kit;
  CamExp.add('stage7-unit07', {
    title: 'Metal or non-metal?',
    aim: 'Test six materials: do they conduct electricity, and are they magnetic? Then use your results to sort them into metals and non-metals.',
    goal: 'test materials for conducting and magnetism, and sort metals from non-metals.',
    video: 'media/xp/s7u07-guide.mp4', poster: 'media/xp/s7u07-guide.jpg',
    brief: {
      task: 'Six materials are on the tray. Put each one in the gap of the circuit: if the bulb lights, it conducts electricity. Sweep the magnet over the tray to find the magnetic ones. Then sort them into metals and non-metals.',
      todo: ['Drag each material into the gap between the two clips.', 'Drag the magnet slowly over every material on the tray.', 'Drag each material into the Metals box or the Non-metals box.'],
      nottodo: ['Fill in the table – your results go in by themselves.', 'Know the answers already – the tests show you.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: test which materials conduct electricity.',
    missions: [
      { id: 'cond', short: 'Test for conducting', t: 'Test every material in the circuit', how: 'Drag each material into the gap between the two clips. Watch the bulb.' },
      { id: 'mag', short: 'Test with a magnet', t: 'Test every material with the magnet', how: 'Drag the magnet slowly over each material on the tray.' },
      { id: 'sort', short: 'Sort metals and non-metals', t: 'Sort the metals from the non-metals', how: 'Drag each material into the Metals box or the Non-metals box. Use your results and how it looks.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Lab bench: a circuit with a gap, a bulb and a battery, a magnet, a tray of six materials, and boxes for metals and non-metals' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      // the circuit
      const GX = 420, GY = 250;
      add(S('path', { d: `M150 150h-60v100h${GX - 90 - 70}M310 110h${GX + 80 - 310}v${GY - 110}`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }));
      add(S('rect', { x: 150, y: 132, width: 70, height: 36, rx: 6, fill: '#F2A541', stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { x: 185, y: 156, 'text-anchor': 'middle', class: 'xp-sm2' }, 'battery'), S('path', { d: 'M220 150h20', stroke: '#2F3B57', 'stroke-width': 4 }));
      add(S('path', { d: 'M240 150q0 -40 30 -40h30', fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }));
      const glow = add(S('circle', { cx: 300, cy: 86, r: 46, fill: '#FFE14D', opacity: 0 }));
      add(S('circle', { cx: 300, cy: 86, r: 22, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: 'M292 100l4 -16l8 0l4 16', fill: 'none', stroke: '#8A94A6', 'stroke-width': 2 }), S('rect', { x: 290, y: 106, width: 20, height: 12, fill: '#8A94A6' }));
      const bulbFil = add(S('path', { d: 'M294 88q6 -10 12 0', fill: 'none', stroke: '#8A94A6', 'stroke-width': 3 }));
      const clip = x => add(S('path', { d: `M${x} ${GY - 10}h${x < GX ? 30 : -30}l${x < GX ? 10 : -10} 10l${x < GX ? -10 : 10} 10h${x < GX ? -30 : 30}z`, fill: '#C0392B', stroke: '#2F3B57', 'stroke-width': 2 }));
      clip(GX - 90); clip(GX + 90);
      add(S('text', { x: GX, y: GY + 44, 'text-anchor': 'middle', class: 'xp-sm2' }, 'gap – put a material here'));
      // the materials
      const ART = {
        iron: [S('rect', { x: -30, y: -5, width: 56, height: 10, fill: '#8A94A6', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: -34, y: -11, width: 6, height: 22, fill: '#8A94A6', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M26 -5l10 5l-10 5z', fill: '#8A94A6', stroke: '#2F3B57' })],
        copper: [S('path', { d: 'M-32 0q8 -14 16 0t16 0t16 0t16 0', fill: 'none', stroke: '#C87533', 'stroke-width': 6, 'stroke-linecap': 'round' })],
        alu: [S('path', { d: 'M-30 -12l20 -6l16 8l22 -4l4 20l-18 8l-26 -4l-18 2z', fill: '#DCE3EA', stroke: '#8A94A6', 'stroke-width': 2 })],
        sulfur: [S('path', { d: 'M-24 6q-6 -18 10 -22q18 -6 28 6q10 12 -4 18q-18 8 -34 -2z', fill: '#F2D43D', stroke: '#B59A1C', 'stroke-width': 2 })],
        wood: [S('rect', { x: -30, y: -12, width: 60, height: 24, rx: 3, fill: '#B88552', stroke: '#7A5230', 'stroke-width': 2 }), S('path', { d: 'M-24 -4h44M-20 4h36', stroke: '#7A5230', 'stroke-width': 1.5 })],
        graphite: [S('rect', { x: -32, y: -5, width: 64, height: 10, rx: 4, fill: '#3B3F47', stroke: '#1F2633', 'stroke-width': 2 })]
      };
      const MAT = [
        { id: 'iron', name: 'iron nail', cond: true, mag: true, metal: true }, { id: 'sulfur', name: 'sulfur', cond: false, mag: false, metal: false },
        { id: 'copper', name: 'copper wire', cond: true, mag: false, metal: true }, { id: 'wood', name: 'wood', cond: false, mag: false, metal: false },
        { id: 'graphite', name: 'graphite (pencil lead)', cond: true, mag: false, metal: false }, { id: 'alu', name: 'aluminium foil', cond: true, mag: false, metal: true }
      ];
      add(S('rect', { x: 20, y: 420, width: 560, height: 92, rx: 12, fill: '#EFE6D8', stroke: '#B89A74', 'stroke-width': 2 }), S('text', { x: 300, y: 412, 'text-anchor': 'middle', class: 'xp-sm2' }, 'tray'));
      const nb = notebook(api, 'Results', ['Material', 'Conducts?', 'Magnetic?', 'Group']);
      const draw = () => MAT.forEach(m => nb.row(m.id, [m.name, m.c == null ? null : m.c ? 'yes' : 'no', m.m == null ? null : m.m ? 'yes' : 'no', m.g == null ? null : m.g]));
      MAT.forEach((m, i) => {
        m.it = K.item(add(S('g', {}, S('rect', { x: -40, y: -24, width: 80, height: 48, fill: '#fff', 'fill-opacity': .01 }), ...ART[m.id])), { label: m.name, kind: 'mat', home: [70 + i * 92, 456] });
        m.it.m = m; add(S('text', { x: 70 + i * 92, y: 500, 'text-anchor': 'middle', class: 'xp-sm2' }, m.name.split(' (')[0]));
      });
      draw();
      let inGap = null;
      const gapT = K.target(null, [GX - 80, GY - 50, 160, 100], { label: 'the gap in the circuit', accept: it => it.kind === 'mat', take: async it => {
        const m = it.m; if (m.g) return false;
        if (inGap && inGap !== m) inGap.it.back();
        inGap = m; await K.tween(it, [GX, GY], 200);
        glow.setAttribute('opacity', m.cond ? .7 : 0); bulbFil.setAttribute('stroke', m.cond ? '#F2A541' : '#8A94A6'); tone(m.cond ? 'clink' : 'drip');
        m.c = m.cond; draw(); api.say(m.cond ? `The bulb lights: ${m.name} conducts electricity.` : `The bulb stays off: ${m.name} does not conduct electricity.`);
        if (!api.is('cond') && MAT.every(x => x.c != null)) api.done('cond', 'Every material is tested. Now test them with the magnet.');
        return true; } });
      MAT.forEach(m => { const back = m.it.back; m.it.back = () => { if (inGap === m) { inGap = null; glow.setAttribute('opacity', 0); bulbFil.setAttribute('stroke', '#8A94A6'); } return back(); }; });
      // the magnet: sweep it over the tray
      const magnet = K.item(add(S('g', {}, S('rect', { x: -30, y: -30, width: 60, height: 64, fill: '#fff', 'fill-opacity': 0 }), S('path', { d: 'M-30 -30v34a30 30 0 0 0 60 0v-34h-18v34a12 12 0 0 1 -24 0v-34z', fill: '#E2231A', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: -30, y: -30, width: 18, height: 12, fill: '#C9D3E0' }), S('rect', { x: 12, y: -30, width: 18, height: 12, fill: '#C9D3E0' }))), { label: 'magnet', kind: 'magnet', home: [640, 110] });
      add(S('text', { x: 640, y: 160, 'text-anchor': 'middle', class: 'xp-sm2' }, 'magnet'));
      MAT.forEach(m => K.target(null, [m.it.x - 46, 390, 92, 122], { label: m.name, accept: it => it.kind === 'magnet', at: () => [[m.name, [m.it.x - 46, m.it.y - 66, 92, 122]]], take: async it => { await K.tween(it, [m.it.x, m.it.y - 40], 250); await api.wait(400); return false; } }));
      let raf = 0;
      function frame() {
        if (magnet.x !== magnet.home[0] || magnet.y !== magnet.home[1]) MAT.forEach(m => {
          if (m.g) return;
          const d = Math.hypot(m.it.x - magnet.x, m.it.y - (magnet.y + 40));
          if (d < 50 && m.m == null) { m.m = m.mag; draw(); if (m.mag) { tone('clink'); K.tween(m.it, [m.it.x, m.it.y - 22], 120).then(() => m.it.back()); api.say(`Click! The ${m.name} is pulled to the magnet – it is magnetic.`, 'ok'); } else api.say(`Nothing happens: ${m.name} is not magnetic.`); if (!api.is('mag') && MAT.every(x => x.m != null)) api.done('mag', 'Only iron was magnetic. Now sort the materials.'); }
        });
        raf = requestAnimationFrame(frame);
      }
      raf = requestAnimationFrame(frame);
      // sorting boxes
      const bin = (x, label) => add(S('g', {}, S('rect', { x: x - 80, y: 250, width: 160, height: 130, rx: 14, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3, 'stroke-dasharray': '8 6' }), S('text', { x, y: 240, 'text-anchor': 'middle', class: 'xp-lbl2' }, label)));
      const binG = { metal: bin(700, 'Metals'), non: bin(870, 'Non-metals') };
      [binG.metal, binG.non].forEach(g => svg.insertBefore(g, svg.children[3]));   // behind the materials
      const count = { metal: 0, non: 0 };
      const sortT = ['metal', 'non'].map(k => K.target(binG[k], [k === 'metal' ? 620 : 790, 240, 160, 150], { label: k === 'metal' ? 'the Metals box' : 'the Non-metals box', accept: it => it.kind === 'mat', take: async it => {
        const m = it.m;
        if (!api.is('cond') || !api.is('mag')) return api.slip('Test every material in the circuit and with the magnet first – then use your results.'), false;
        const want = m.metal ? 'metal' : 'non';
        if (k !== want) return api.slip(m.id === 'graphite' ? 'Graphite conducts – but look: it is dull and it snaps easily. It is a non-metal, the one exception.' : m.metal ? `The ${m.name} conducts electricity and is shiny. Metals do that.` : `The ${m.name} does not conduct electricity and is dull. That is typical of a non-metal.`), false;
        const n = count[k]++; await K.tween(it, [(k === 'metal' ? 660 : 830) + (n % 2) * 80, 285 + Math.floor(n / 2) * 40], 200); it.lock = true; m.g = k === 'metal' ? 'metal' : 'non-metal'; draw(); tone('clink');
        if (MAT.every(x => x.g)) api.done('sort', 'All metals conduct electricity. Only some metals, like iron, are magnetic. Graphite is a non-metal that conducts.');
        else api.say(`Yes: ${m.name} is a ${m.g}.`, 'ok');
        return true; } }));
      function hint(mid) {
        if (mid === 'cond') { const m = MAT.find(x => x.c == null); return { from: [m.it.x, m.it.y], to: [GX, GY], say: `Drag the ${m.name} into the gap.` }; }
        if (mid === 'mag') { const m = MAT.find(x => x.m == null); return { from: [magnet.x, magnet.y], to: [m.it.x, m.it.y - 40], say: `Drag the magnet over the ${m.name}.` }; }
        const m = MAT.find(x => !x.g); return { from: [m.it.x, m.it.y], to: m.metal ? [700, 315] : [870, 315], say: `The ${m.name}: ${m.c ? 'it conducts' : 'it does not conduct'}. Drag it into the ${m.metal ? 'Metals' : 'Non-metals'} box.` };
      }
      const sweep = async () => { for (const m of MAT) { await K.tween(magnet, [m.it.home[0], m.it.home[1] - 40], 300); await api.wait(250); } await K.tween(magnet, magnet.home, 300); };
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. You will test six materials, and use your results to sort them into metals and non-metals.'); await cue(0, 3800);
        await say('Goal one. Drag each material into the gap in the circuit. If the bulb lights, the material conducts electricity.');
        for (const m of MAT.slice(0, 2)) { await a.hand([m.it.x, m.it.y], [GX, GY]); await gapT.take(m.it); await api.wait(700); } for (const m of MAT.slice(2)) { await gapT.take(m.it); await api.wait(350); } inGap.it.back(); await cue(1, 600);
        await say('Goal two. Sweep the magnet slowly over the tray. Watch which materials are pulled to it.'); await a.hand([magnet.x, magnet.y], [MAT[0].it.x, MAT[0].it.y - 40]); await sweep(); await cue(2, 800);
        await say('Goal three. Sort the materials. Metals conduct electricity and are shiny. Look carefully at graphite: it conducts, but it is a non-metal.'); await a.hand([MAT[0].it.x, MAT[0].it.y], [700, 315]); await sortT[0].take(MAT[0].it); await a.hand([MAT[4].it.x, MAT[4].it.y], [870, 315]); await sortT[1].take(MAT[4].it); await cue(3, 2000);
      }
      async function auto() {   // tests only: reach every goal
        for (const m of MAT) await gapT.take(m.it);
        inGap.it.back(); await api.wait(300); await sweep(); await api.wait(200);
        for (const m of MAT) await sortT[m.metal ? 0 : 1].take(m.it);
      }
      const report = () => ['Iron, copper and aluminium conduct electricity – they are metals. Only iron is magnetic.', 'Sulfur and wood do not conduct – they are non-metals.', 'Graphite conducts, but it is dull and brittle: a non-metal, and the famous exception.'];
      return { hint, demo, auto, report, stop: () => cancelAnimationFrame(raf) };
    }
  });
})();
