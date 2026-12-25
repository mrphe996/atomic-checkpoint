/* Stage 6 · Unit 2 · Materials: properties and changes – unit experiment: reversible and irreversible changes */
(function () {
  const { tone, dragKit, sbutton } = CamExp.kit;
  CamExp.add('stage6-unit02', {
    title: 'Can you get it back?',
    aim: 'Dissolve salt and get it back, melt chocolate and let it set again, then watch paper burn on the screen – and find out which changes can be reversed.',
    goal: 'tell reversible changes from irreversible changes.',
    video: 'media/xpv/s6u02-guide.mp4', poster: 'media/xpv/s6u02-guide.jpg',
    brief: {
      task: 'Some changes can be undone (reversible). Some cannot (irreversible). Try three changes and see if you can get the material back.',
      todo: ['Stir salt into the water, then press Heat to evaporate the water.', 'Drag the chocolate onto the warm pan, then press Cool.', 'Drag the paper to the flame on the screen, then press Cool.'],
      nottodo: ['Taste anything.', 'Try this with real fire. Burning is only for the screen.', 'Get it right first time – you can start again.']
    },
    start: 'Goal 1: put the salt in the water.',
    missions: [
      { id: 'salt', short: 'Dissolve and get back', t: 'Dissolve salt, then get it back', how: 'Drag the salt into the water. Then press Heat.' },
      { id: 'choc', short: 'Melt and set', t: 'Melt chocolate, then let it set', how: 'Drag the chocolate onto the warm pan. Then press Cool.' },
      { id: 'burn', short: 'Watch paper burn', t: 'See if burnt paper can be brought back (on the screen only)', how: 'Drag the paper to the flame on the screen. Then press Cool. Never try this with real fire.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Three stations: a beaker of water with salt, a warm pan with chocolate, and a candle with paper' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }), S('path', { d: 'M320 40v460M640 40v460', stroke: '#C9D3E0', 'stroke-width': 2 }));
      const K = dragKit(svg, api);
      const lab = (x, t) => add(S('text', { x, y: 60, 'text-anchor': 'middle', class: 'xp-lbl2' }, t));
      lab(160, '1. Salt and water'); lab(480, '2. Chocolate'); lab(800, '3. Paper');
      add(S('text', { x: 800, y: 84, 'text-anchor': 'middle', class: 'xp-sm2', style: 'fill:#B3261E!important;font-weight:700' }, 'On the screen only. Never try'), S('text', { x: 800, y: 102, 'text-anchor': 'middle', class: 'xp-sm2', style: 'fill:#B3261E!important;font-weight:700' }, 'this with real fire.'));
      const res = x => add(S('text', { x, y: 470, 'text-anchor': 'middle', class: 'xp-lbl2', style: 'fill:#2E8B3E!important' }, ''));
      // 1 salt
      const water = add(S('rect', { x: 102, y: 330, width: 116, height: 110, fill: '#BFE3F7', opacity: .85 }));
      add(S('path', { d: 'M100 280v162h120v-162', fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }));
      const crystals = add(S('g', { opacity: 0 }, ...Array.from({ length: 10 }, (_, k) => S('rect', { x: 110 + k * 10, y: 430 - (k % 2) * 4, width: 7, height: 7, fill: '#fff', stroke: '#8A94A6' }))));
      const grains = add(S('g'));
      const salt = K.item(add(S('g', {}, S('ellipse', { rx: 20, ry: 8, fill: '#C9D3E0' }), S('path', { d: 'M18 -2l40 -30', stroke: '#8A94A6', 'stroke-width': 5 }), ...[-8, 0, 8].map(x => S('circle', { cx: x, cy: -4, r: 3, fill: '#fff', stroke: '#8A94A6' })))), { label: 'spoon of salt', kind: 'salt', home: [90, 170] });
      const r1 = res(160); const st = { salt: 0, choc: 0, burn: 0 };
      // 2 chocolate
      add(S('rect', { x: 400, y: 410, width: 160, height: 30, rx: 6, fill: '#5B6577' }), S('path', { d: 'M410 410q70 -40 140 0z', fill: '#C9D3E0', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: 480, y: 432, 'text-anchor': 'middle', style: 'font:700 12px system-ui;fill:#fff' }, 'warm pan'));
      const melted = add(S('path', { d: 'M430 404q50 -18 100 0z', fill: '#6B3E1F', opacity: 0 }));
      const choc = K.item(add(S('g', {}, S('rect', { x: -30, y: -16, width: 60, height: 32, rx: 4, fill: '#6B3E1F', stroke: '#3B2010', 'stroke-width': 2 }), S('path', { d: 'M-10 -16v32M10 -16v32M-30 0h60', stroke: '#3B2010' }))), { label: 'chocolate', kind: 'choc', home: [440, 170] });
      const r2 = res(480);
      // 3 paper
      add(S('rect', { x: 785, y: 360, width: 30, height: 80, rx: 4, fill: '#FDF7DD', stroke: '#B8A57A', 'stroke-width': 2 }), S('path', { d: 'M800 360v-10', stroke: '#2F3B57', 'stroke-width': 2 }));
      const flame = add(S('path', { d: 'M800 352q-12 -18 0 -40q12 22 0 40z', fill: '#F2A541', class: 'xp-flame' }));
      const ash = add(S('g', { opacity: 0 }, ...Array.from({ length: 7 }, (_, k) => S('path', { d: `M${770 + k * 9} 444l4 -6l5 6z`, fill: '#3B3F47' }))));
      const paper = K.item(add(S('g', {}, S('rect', { x: -26, y: -32, width: 52, height: 64, fill: '#fff', stroke: '#9AA6B8', 'stroke-width': 2 }), S('path', { d: 'M-16 -18h32M-16 -6h32M-16 6h24', stroke: '#C9D3E0', 'stroke-width': 2 }))), { label: 'paper', kind: 'paper', home: [760, 170] });
      const r3 = res(800);
      const T1 = K.target(null, [80, 260, 160, 200], { label: 'the water', accept: it => it.kind === 'salt', take: async it => { if (st.salt) return false; await K.tween(it, [160, 300], 200); tone('pour'); grains.append(...[0, 1, 2, 3, 4].map(k => S('circle', { cx: 130 + k * 14, cy: 340, r: 3, fill: '#fff', stroke: '#8A94A6' }))); await api.wait(500); grains.innerHTML = ''; water.setAttribute('opacity', .9); st.salt = 1; r1.textContent = 'the salt dissolved'; api.say('The salt dissolved – you cannot see it, but it is still there. Press Heat.'); it.g.style.display = 'none'; return true; } });
      const T2 = K.target(null, [390, 340, 180, 120], { label: 'the warm pan', accept: it => it.kind === 'choc', take: async it => { if (st.choc) return false; await K.tween(it, [480, 395], 200); tone('drip'); for (let k = 1; k <= 10; k++) { it.g.setAttribute('transform', `translate(480 ${395 + k}) scale(${1 - k * .08} ${1 - k * .06})`); melted.setAttribute('opacity', k / 10); await api.wait(60); } it.g.style.display = 'none'; st.choc = 1; r2.textContent = 'it melted'; api.say('The chocolate melted into a liquid. Press Cool.'); return true; } });
      const T3 = K.target(null, [740, 260, 120, 140], { label: 'the candle flame', accept: it => it.kind === 'paper', take: async it => { if (st.burn) return false; await K.tween(it, [800, 300], 200); tone('pour'); for (let k = 1; k <= 12; k++) { it.g.setAttribute('transform', `translate(800 ${300 + k * 8}) scale(${1 - k * .07})`); it.g.setAttribute('opacity', 1 - k / 12); await api.wait(70); } ash.setAttribute('opacity', 1); st.burn = 1; r3.textContent = 'it burned to ash'; api.say('The paper burned. It turned into ash and smoke. Press Cool.'); return true; } });
      const doHeat = async () => { if (st.salt !== 1) return api.slip('Put the salt in the water first.'); st.salt = 2; tone('pour'); for (let k = 1; k <= 10; k++) { water.setAttribute('height', 110 - k * 11); water.setAttribute('y', 330 + k * 11); crystals.setAttribute('opacity', k / 10); await api.wait(api.demoing ? 80 : 160); } r1.textContent = 'salt is back – reversible'; api.done('salt', 'The water evaporated and the salt was left behind. Dissolving is a reversible change.'); };
      sbutton(svg, 100, 490, 120, 'Heat', doHeat, api, { h: 36 });
      const doCool = async () => { if (st.choc !== 1) return api.slip('Melt the chocolate first.'); st.choc = 2; tone('clink'); melted.setAttribute('fill', '#4E2C14'); r2.textContent = 'solid again – reversible'; api.done('choc', 'The chocolate set again. Melting is a reversible change.'); };
      sbutton(svg, 420, 490, 120, 'Cool', doCool, api, { h: 36 });
      const doCool2 = async () => { if (st.burn !== 1) return api.slip('Drag the paper to the flame on the screen first.'); st.burn = 2; tone('drip'); r3.textContent = 'still ash – irreversible'; api.done('burn', 'Cooling does not bring the paper back. Burning makes new materials – it is an irreversible change.'); };
      sbutton(svg, 740, 490, 120, 'Cool', doCool2, api, { h: 36 });
      function hint(mid) {
        if (mid === 'salt') return st.salt ? { from: [160, 508], say: 'Press Heat.' } : { from: [salt.x, salt.y], to: [160, 320], say: 'Drag the salt into the water.' };
        if (mid === 'choc') return st.choc ? { from: [480, 508], say: 'Press Cool.' } : { from: [choc.x, choc.y], to: [480, 395], say: 'Drag the chocolate onto the pan.' };
        return st.burn ? { from: [800, 508], say: 'Press Cool.' } : { from: [paper.x, paper.y], to: [800, 320], say: 'Drag the paper to the flame on the screen.' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome! Some changes can be undone, and some cannot. Let us test three.'); await cue(0, 3000);
        await say('Goal one. Stir salt into water. It dissolves. Heat the water away, and the salt comes back.'); await a.hand([salt.x, salt.y], [160, 320]); await T1.take(salt); await a.hand([160, 508]); await doHeat(); await cue(1, 600);
        await say('Goal two. Melt the chocolate on the warm pan. Then cool it, and it sets again.'); await a.hand([choc.x, choc.y], [480, 395]); await T2.take(choc); a.say('Press Cool under the pan.'); const ring = add(S('rect', { x: 412, y: 482, width: 136, height: 52, rx: 12, fill: 'none', stroke: '#FFB800', 'stroke-width': 6 })); await a.hand([480, 508]); ring.remove(); await doCool(); await cue(2, 600);
        await say('Goal three. On the screen, the paper burns to ash. Cooling it does not bring it back. Burning is irreversible. Never try this with real fire.'); await a.hand([paper.x, paper.y], [800, 320]); await T3.take(paper); await a.hand([800, 508]); await doCool2(); await cue(3, 1500);
      }
      async function auto() { await T1.take(salt); await doHeat(); await T2.take(choc); await doCool(); await T3.take(paper); await doCool2(); }   // tests only
      const report = () => ['Dissolving and melting are reversible: you got the salt and the chocolate back.', 'Burning is irreversible: the paper became ash and smoke – new materials.', 'Cooking an egg and rusting are irreversible changes too.'];
      return { hint, demo, auto, report };
    }
  });
})();
