/* Stage 9 · Unit 5 · Chemical bonding – unit experiment: make ionic and covalent bonds by moving electrons */
(function () {
  const { tone, dragKit } = CamExp.kit;
  CamExp.add('stage9-unit05', {
    title: 'Make bonds with electrons',
    aim: 'Move outer electrons to make the ionic compounds sodium chloride and magnesium oxide, and share electrons to make the covalent compound water.',
    goal: 'show how ionic bonds and covalent bonds form using electrons.',
    video: 'media/xp/s9u05-guide.mp4', poster: 'media/xp/s9u05-guide.jpg',
    brief: {
      task: 'Atoms bond to get a full outer shell. In an ionic bond a metal gives electrons to a non-metal and they become charged ions. In a covalent bond non-metal atoms share pairs of electrons. Only the outer shells are drawn.',
      todo: ['Drag sodium’s outer electron into the gap in chlorine’s outer shell.', 'Drag magnesium’s two outer electrons to oxygen.', 'Drag two hydrogen atoms onto the oxygen atom so they share electrons.'],
      nottodo: ['Draw the inner shells – they are already full.', 'Write the formulas – they appear when you finish.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: sodium has 1 outer electron, chlorine has 7. Move one!',
    missions: [
      { id: 'nacl', short: 'Sodium chloride', t: 'Make sodium chloride (ionic)', how: 'Drag the red electron from sodium into the gap in chlorine’s outer shell.' },
      { id: 'mgo', short: 'Magnesium oxide', t: 'Make magnesium oxide (ionic)', how: 'Drag both red electrons from magnesium into the gaps in oxygen’s outer shell.' },
      { id: 'h2o', short: 'Water', t: 'Make water (covalent)', how: 'Drag each hydrogen atom onto the oxygen atom, so they share a pair of electrons.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Atoms with their outer electrons: sodium and chlorine, magnesium and oxygen, and two hydrogens with an oxygen' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('path', { d: 'M480 20v250M20 290h920', stroke: '#C9D3E0', 'stroke-width': 2 }));
      const K = dragKit(svg, api);
      const E = (x, y, col = '#2363AE') => S('circle', { cx: x, cy: y, r: 6, fill: col, stroke: '#fff', 'stroke-width': 1.5 });
      const spot = (cx, cy, r, i) => [cx + Math.cos(i * Math.PI / 4 - Math.PI / 2) * r, cy + Math.sin(i * Math.PI / 4 - Math.PI / 2) * r];
      function atom(x, y, sym, n, R = 56, col = '#FFE9A8') {
        const g = add(S('g'));
        g.append(S('circle', { cx: x, cy: y, r: R, fill: 'none', stroke: '#2F3B57', 'stroke-width': 2 }), S('circle', { cx: x, cy: y, r: 24, fill: col, stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x, y: y + 7, 'text-anchor': 'middle', style: 'font:800 20px system-ui;fill:#2F3B57' }, sym));
        const dots = S('g'); g.append(dots); for (let i = 0; i < n; i++) dots.append(E(...spot(x, y, R, i)));
        const q = S('text', { x: x + R - 4, y: y - R + 4, style: 'font:800 22px system-ui;fill:#E2231A' }, ''); g.append(q);
        return { x, y, R, g, dots, q, n };
      }
      // NaCl
      const Na = atom(110, 150, 'Na', 0, 50, '#DCE3EA'), Cl = atom(340, 150, 'Cl', 7);
      add(S('text', { x: 110, y: 230, 'text-anchor': 'middle', class: 'xp-sm2' }, 'sodium (metal)'), S('text', { x: 340, y: 230, 'text-anchor': 'middle', class: 'xp-sm2' }, 'chlorine (non-metal)'));
      const clGap = spot(Cl.x, Cl.y, Cl.R, 7);
      add(S('circle', { cx: clGap[0], cy: clGap[1], r: 7, fill: 'none', stroke: '#E2231A', 'stroke-dasharray': '3 2' }));
      const eNa = K.item(add(S('g', {}, S('circle', { r: 16, fill: '#fff', 'fill-opacity': .01 }), E(0, 0, '#E2231A'))), { label: 'sodium’s outer electron', kind: 'eNa', home: spot(Na.x, Na.y, Na.R, 2) });
      // MgO
      const Mg = atom(600, 150, 'Mg', 0, 50, '#DCE3EA'), Ox = atom(830, 150, 'O', 6);
      add(S('text', { x: 600, y: 230, 'text-anchor': 'middle', class: 'xp-sm2' }, 'magnesium (metal)'), S('text', { x: 830, y: 230, 'text-anchor': 'middle', class: 'xp-sm2' }, 'oxygen (non-metal)'));
      const oGaps = [6, 7].map(i => spot(Ox.x, Ox.y, Ox.R, i)); oGaps.forEach(p => add(S('circle', { cx: p[0], cy: p[1], r: 7, fill: 'none', stroke: '#E2231A', 'stroke-dasharray': '3 2' })));
      const eMg = [1, 3].map(i => K.item(add(S('g', {}, S('circle', { r: 16, fill: '#fff', 'fill-opacity': .01 }), E(0, 0, '#E2231A'))), { label: 'magnesium’s outer electron', kind: 'eMg', home: spot(Mg.x, Mg.y, Mg.R, i) }));
      // water
      const OW = atom(480, 420, 'O', 6, 60);
      add(S('text', { x: 480, y: 505, 'text-anchor': 'middle', class: 'xp-sm2' }, 'oxygen'));
      const H = [200, 760].map(x => { const it = K.item(add(S('g', {}, S('circle', { r: 40, fill: 'none', stroke: '#2F3B57', 'stroke-width': 2 }), S('circle', { r: 16, fill: '#BFE3F7', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: 6, 'text-anchor': 'middle', style: 'font:800 16px system-ui;fill:#2F3B57' }, 'H'), E(x < 480 ? 40 : -40, 0, '#E2231A'))), { label: 'hydrogen atom', kind: 'H', home: [x, 420] }); it.side = x < 480 ? -1 : 1; return it; });
      const formula = (x, y, t) => add(S('text', { x, y, 'text-anchor': 'middle', style: 'font:800 24px system-ui;fill:#2E8B3E' }, t));
      const st = { mg: 0, h: 0 };
      const clT = K.target(null, [Cl.x - 80, Cl.y - 80, 160, 160], { label: 'chlorine’s outer shell', accept: it => it.kind === 'eNa' || it.kind === 'eMg', take: async it => {
        if (it.kind !== 'eNa') return api.slip('Give magnesium’s electrons to the oxygen next to it.'), false;
        await K.tween(it, clGap, 250); it.lock = true; tone('clink');
        Na.q.textContent = '+'; Cl.q.textContent = '−'; Na.g.querySelector('circle').setAttribute('stroke-dasharray', '4 4');
        await anim(600, k => { Na.g.setAttribute('transform', `translate(${k * 50} 0)`); });
        formula(225, 268, 'Na⁺ Cl⁻  →  NaCl');
        api.done('nacl', 'Sodium lost an electron: Na⁺. Chlorine gained one: Cl⁻. Opposite charges attract – an ionic bond.'); return true; } });
      const oT = K.target(null, [Ox.x - 80, Ox.y - 80, 160, 160], { label: 'oxygen’s outer shell', accept: it => it.kind === 'eMg' || it.kind === 'eNa', take: async it => {
        if (it.kind !== 'eMg') return api.slip('Sodium’s electron goes to the chlorine next to it.'), false;
        await K.tween(it, oGaps[st.mg], 250); it.lock = true; st.mg++; tone('clink');
        if (st.mg < 2) { Mg.q.textContent = '+'; Ox.q.textContent = '−'; api.say('One more electron – oxygen needs two to fill its outer shell.'); return true; }
        Mg.q.textContent = '2+'; Ox.q.textContent = '2−'; Mg.g.querySelector('circle').setAttribute('stroke-dasharray', '4 4');
        await anim(600, k => { Mg.g.setAttribute('transform', `translate(${k * 50} 0)`); });
        formula(715, 268, 'Mg²⁺ O²⁻  →  MgO');
        api.done('mgo', 'Magnesium gave two electrons to oxygen: Mg²⁺ and O²⁻ ions.'); return true; } });
      const wT = K.target(null, [OW.x - 140, OW.y - 80, 280, 160], { label: 'the oxygen atom', accept: it => it.kind === 'H', at: () => [['the oxygen atom, left side', [OW.x - 140, OW.y - 80, 140, 160]], ['the oxygen atom, right side', [OW.x, OW.y - 80, 140, 160]]], take: async it => {
        if (it.bonded) return false;
        const side = it.x < OW.x ? -1 : 1, taken = H.find(h => h.bonded && h.side === side); if (taken) return api.slip('That side already has a hydrogen. Use the other side.'), false;
        it.side = side; await K.tween(it, [OW.x + side * 80, OW.y], 250); it.lock = true; it.bonded = true; st.h++; tone('clink');
        add(S('circle', { cx: OW.x + side * 52, cy: OW.y - 8, r: 6, fill: '#2363AE', stroke: '#fff' }), S('ellipse', { cx: OW.x + side * 50, cy: OW.y, rx: 14, ry: 24, fill: 'none', stroke: '#2E8B3E', 'stroke-width': 2, 'stroke-dasharray': '4 3' }));
        if (st.h < 2) { api.say('A shared pair of electrons: one covalent bond. Oxygen needs one more.'); return true; }
        formula(480, 345, 'H₂O');
        api.done('h2o', 'Oxygen shares a pair of electrons with each hydrogen: two covalent bonds. Every atom now has a full outer shell.'); return true; } });
      function anim(ms, f) { return new Promise(res => { const t0 = performance.now(); const g = t => { const k = Math.min(1, (t - t0) / ms); f(k); if (k < 1) requestAnimationFrame(g); else res(); }; requestAnimationFrame(g); }); }
      function hint(mid) {
        if (mid === 'nacl') return { from: [eNa.x, eNa.y], to: clGap, say: 'Drag the red electron into the gap in chlorine’s shell.' };
        if (mid === 'mgo') { const e = eMg.find(x => !x.lock); return { from: [e.x, e.y], to: oGaps[st.mg], say: 'Drag this electron to oxygen.' }; }
        const h = H.find(x => !x.bonded); return { from: [h.x, h.y], to: [OW.x + h.side * 80, OW.y], say: 'Drag the hydrogen onto the oxygen so their shells overlap.' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Atoms bond to get a full outer shell of electrons. You will move the electrons yourself.'); await cue(0, 4000);
        await say('Goal one. Sodium gives its one outer electron to chlorine. Sodium becomes a positive ion, chlorine a negative ion, and they attract.'); await a.hand([eNa.x, eNa.y], clGap); await clT.take(eNa); await cue(1, 800);
        await say('Goal two. Magnesium gives two electrons to oxygen. That makes magnesium oxide.'); for (const e of eMg) { await a.hand([e.x, e.y], oGaps[st.mg]); await oT.take(e); } await cue(2, 800);
        await say('Goal three. Non-metals share electrons instead. Drag the hydrogen atoms onto the oxygen to make water.'); await a.hand([H[0].x, H[0].y], [OW.x - 80, OW.y]); H[0].place(OW.x - 90, OW.y); await wT.take(H[0]); await cue(3, 2000);
      }
      async function auto() { await clT.take(eNa); for (const e of eMg) await oT.take(e); for (const h of H) { h.place(OW.x + h.side * 90, OW.y); await wT.take(h); } }   // tests only
      const report = () => ['Ionic bonding: metal atoms give electrons to non-metal atoms. The ions (Na⁺ Cl⁻, Mg²⁺ O²⁻) attract each other.', 'Covalent bonding: non-metal atoms share pairs of electrons, as in water, H₂O.', 'Either way, the atoms end up with full outer shells.'];
      return { hint, demo, auto, report };
    }
  });
})();
