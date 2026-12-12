/* Stage 9 · Unit 7 · Salts – unit experiment: make copper sulfate crystals from copper oxide and sulfuric acid */
(function () {
  const { tone, dragKit, safety, notebook } = CamExp.kit;
  CamExp.add('stage9-unit07', {
    title: 'Make blue crystals',
    aim: 'Make the salt copper sulfate: react copper oxide with warm dilute sulfuric acid until it is in excess, filter off the extra, and leave the solution to crystallise.',
    goal: 'prepare a pure, dry salt from an acid and an insoluble base.',
    video: 'media/xp/s9u07-guide.mp4', poster: 'media/xp/s9u07-guide.jpg',
    brief: {
      task: 'copper oxide + sulfuric acid → copper sulfate + water. Add black copper oxide to the warm acid one spatula at a time, until some is left over – then all the acid is used up. Filter out the extra solid, then let the water evaporate slowly.',
      todo: ['Put on the safety goggles.', 'Add copper oxide one spatula at a time until black powder stays in the beaker.', 'Pour the mixture into the filter funnel, then put the dish of filtrate on the windowsill.'],
      nottodo: ['Boil it dry – slow evaporation gives bigger crystals.', 'Weigh anything.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: you will use warm acid. Protect your eyes first.',
    missions: [
      { id: 'safe', short: 'Work safely', t: 'Get ready to work safely', how: 'Drag the safety goggles onto the scientist’s eyes.' },
      { id: 'excess', short: 'Add copper oxide in excess', t: 'Add copper oxide until it is in excess', how: 'Drag the spatula into the beaker again and again. Stop when black powder no longer disappears.' },
      { id: 'crystals', short: 'Filter and crystallise', t: 'Filter, then crystallise the salt', how: 'Drag the beaker onto the filter funnel. Then drag the dish of blue filtrate to the windowsill.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A scientist, a beaker of warm acid on a hot plate, a jar of copper oxide with a spatula, a filter funnel over a dish, and a windowsill' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api), safe = safety(svg, K, api);
      const nb = notebook(api, 'Results', ['Step', 'What I saw']);
      // window
      add(S('rect', { x: 760, y: 40, width: 180, height: 150, fill: '#DDEFFA', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: 'M850 40v150M760 115h180', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: 750, y: 190, width: 200, height: 14, fill: '#B88552' }), S('text', { x: 850, y: 30, 'text-anchor': 'middle', class: 'xp-sm2' }, 'windowsill (warm, sunny)'));
      // hot plate and beaker
      const BX = 360;
      add(S('rect', { x: BX - 70, y: 480, width: 140, height: 40, rx: 6, fill: '#5B6577' }), S('circle', { cx: BX + 50, cy: 500, r: 6, fill: '#E2231A' }), S('text', { x: BX, y: 546, 'text-anchor': 'middle', class: 'xp-sm2' }, 'hot plate (warm)'));
      const bkG = S('g', {});
      const liq = S('path', { d: 'M-46 -20v-70h92v70q0 18 -18 18h-56q-18 0 -18 -18z', fill: '#E9F3F8' });
      const powder = S('g', {});
      bkG.append(liq, powder, S('path', { d: 'M-50 -120v100q0 22 22 22h56q22 0 22 -22v-100', fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { y: -130, 'text-anchor': 'middle', class: 'xp-sm2' }, 'warm dilute sulfuric acid'));
      const beaker = K.item(add(bkG), { label: 'beaker', kind: 'beaker', home: [BX, 478] }); beaker.lock = true;
      const steam = add(S('g', { opacity: .6 }, ...[-20, 20].map((dx, k) => S('path', { d: `M${BX + dx} 350q-6 -12 0 -24t0 -24`, fill: 'none', stroke: '#C9D3E0', 'stroke-width': 3, class: 'xp-steam', style: `animation-delay:${k * .4}s` }))));
      // copper oxide and spatula
      add(S('path', { d: 'M200 440h60v-56h-60z', fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }), S('rect', { x: 204, y: 410, width: 52, height: 26, fill: '#1F1F1F' }), S('text', { x: 230, y: 464, 'text-anchor': 'middle', class: 'xp-sm2' }, 'copper oxide'));
      const spat = K.item(add(S('g', {}, S('path', { d: 'M0 0l50 -50', stroke: '#8A94A6', 'stroke-width': 6, 'stroke-linecap': 'round' }), S('ellipse', { cx: -2, cy: 2, rx: 12, ry: 7, fill: '#1F1F1F' }))), { label: 'spatula of copper oxide', kind: 'spat', home: [230, 380] });
      // filter funnel over a dish
      const FX = 600;
      add(S('path', { d: `M${FX - 50} 250h100l-44 56v40h-12v-40z`, fill: '#fff', 'fill-opacity': .6, stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: `M${FX - 40} 254h80l-40 48z`, fill: '#F7F2E6', stroke: '#B8A57A' }));
      const resid = add(S('path', { d: `M${FX - 20} 276h40l-20 24z`, fill: '#1F1F1F', opacity: 0 }));
      add(S('text', { x: FX, y: 236, 'text-anchor': 'middle', class: 'xp-sm2' }, 'filter funnel'), S('path', { d: `M${FX + 80} 520V260M${FX + 80} 290H${FX + 30}`, stroke: '#5B6577', 'stroke-width': 6 }), S('rect', { x: FX + 50, y: 508, width: 60, height: 12, fill: '#5B6577' }));
      const dishL = S('path', { d: 'M-54 3q54 30 108 0z', fill: '#2F7FD0', opacity: 0 }), crystals = S('g', { opacity: 0 }, ...Array.from({ length: 9 }, (_, k) => S('path', { d: `M${-40 + k * 10} ${10 + (k % 3) * 3}l5 -8l5 8l-5 6z`, fill: '#2F7FD0', stroke: '#1B4F8A' })));
      const dish = K.item(add(S('g', {}, S('path', { d: 'M-60 0q60 40 120 0z', fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }), dishL, crystals, S('text', { y: 44, 'text-anchor': 'middle', class: 'xp-sm2' }, 'evaporating dish'))), { label: 'evaporating dish', kind: 'dish', home: [FX, 400] }); dish.lock = true;
      const st = { spoons: 0, filtered: false };
      const bT = K.target(null, [BX - 80, 330, 160, 170], { label: 'the beaker', accept: it => it.kind === 'spat', take: async it => {
        if (!safe.safe()) return false;
        if (st.filtered) return false;
        await K.tween(it, [BX, 370], 200); tone('pour'); st.spoons++;
        const lumps = S('g', {}, ...Array.from({ length: 6 }, (_, k) => S('circle', { cx: -30 + k * 12, cy: -26 - (k % 2) * 4, r: 4, fill: '#1F1F1F' }))); powder.append(lumps);
        if (st.spoons <= 4) { await api.wait(500); lumps.remove(); liq.setAttribute('fill', ['#E9F3F8', '#CFE3F4', '#A9CDEE', '#7EB4E6', '#4F97DC'][st.spoons]); api.say(`Spatula ${st.spoons}: the black powder disappears and the solution turns bluer.`); }
        else { api.done('excess', 'Now black powder stays in the beaker: the copper oxide is in excess, so all the acid has reacted.'); nb.row('excess', ['adding copper oxide', `${st.spoons} spatulas: black powder stays – excess`]); beaker.lock = false; steam.setAttribute('opacity', 0); }
        return false; } });
      const fT = K.target(null, [FX - 80, 200, 160, 150], { label: 'the filter funnel', accept: it => it.kind === 'beaker', take: async it => {
        if (!api.is('excess')) return api.slip('Add copper oxide until it is in excess first.'), false;
        await K.tween(it, [FX - 40, 240], 250); it.g.setAttribute('transform', `translate(${FX - 40} 240) rotate(55)`); tone('pour'); await api.wait(600);
        resid.setAttribute('opacity', 1); dishL.setAttribute('opacity', .9); liq.setAttribute('fill', '#E9F3F8'); powder.innerHTML = '';
        it.place(BX, 478); it.lock = true; st.filtered = true; dish.lock = false; nb.row('filter', ['filtering', 'black residue stays in the paper; blue filtrate passes through']);
        api.say('The extra black copper oxide is caught in the filter paper. The blue filtrate is copper sulfate solution. Now leave it to crystallise.'); return true; } });
      const wT = K.target(null, [750, 120, 200, 110], { label: 'the windowsill', accept: it => it.kind === 'dish', take: async it => {
        await K.tween(it, [850, 180], 250); it.lock = true; tone('clink');
        for (let k = 1; k <= 12; k++) { dishL.setAttribute('opacity', .9 - k * .07); crystals.setAttribute('opacity', k / 12); await api.wait(api.demoing ? 120 : 220); }
        nb.row('cryst', ['crystallising', 'water evaporates slowly; blue copper sulfate crystals form']);
        api.done('crystals', 'Beautiful blue crystals of copper sulfate – a pure, dry salt.'); return true; } });
      function hint(mid) {
        if (mid === 'safe') return safe.hint;
        if (mid === 'excess') return { from: [spat.x, spat.y], to: [BX, 380], say: 'Add another spatula of copper oxide to the beaker.' };
        return !st.filtered ? { from: [BX, 420], to: [FX, 260], say: 'Drag the beaker onto the filter funnel.' } : { from: [dish.x, dish.y], to: [850, 180], say: 'Drag the dish to the windowsill.' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. You will make a salt: copper sulfate, from copper oxide and sulfuric acid.'); await cue(0, 3500);
        await say('This uses warm acid, so first drag the safety goggles onto the scientist.'); await safe.demo(a); await cue(1, 600);
        await say('Goal two. Add copper oxide one spatula at a time. When black powder stays in the beaker, it is in excess and all the acid has reacted.'); for (let k = 0; k < 5; k++) { if (!k) await a.hand([spat.x, spat.y], [BX, 380]); spat.place(BX, 380); await bT.take(spat); spat.back(); await api.wait(300); } await cue(2, 600);
        await say('Goal three. Filter out the extra copper oxide, then leave the blue solution on a warm windowsill to crystallise.'); await a.hand([BX, 420], [FX, 260]); beaker.place(FX, 260); await fT.take(beaker); await a.hand([dish.x, dish.y], [850, 180]); dish.place(850, 180); await wT.take(dish); await cue(3, 1500);
      }
      async function auto() { await safe.demo({ hand: async () => { } }); for (let k = 0; k < 5; k++) await bT.take(spat); await fT.take(beaker); await wT.take(dish); }   // tests only
      const report = () => ['copper oxide + sulfuric acid → copper sulfate + water.', 'Adding the base in excess makes sure all the acid is used up; filtering removes the extra solid.', 'Slow evaporation lets crystals of the pure salt grow.'];
      return { hint, demo, auto, report };
    }
  });
})();
