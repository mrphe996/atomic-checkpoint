/* Stage 8 · Unit 12 · Energy resources – unit experiment: the power station chain, and powering a town with renewables */
(function () {
  const { tone, dragKit, sbutton, press } = CamExp.kit;
  CamExp.add('stage8-unit12', {
    title: 'Power the town',
    aim: 'Put the stages of a fossil-fuel power station in order, then power a town using renewable energy resources on a sunny day and on a windy night.',
    goal: 'explain how a power station works and plan renewable energy for different weather.',
    video: 'media/xp/s8u12-guide.mp4', poster: 'media/xp/s8u12-guide.jpg',
    brief: {
      task: 'First, put the four stages of a coal power station in the right order. Then the town needs 100 units of electricity. Build power stations on the six plots – but use renewable resources only, no fossil fuels. The weather changes what each one makes.',
      todo: ['Drag the four stage cards into the chain, in order.', 'On the sunny, calm day, build renewable power stations until the town has 100 units.', 'Switch to the windy night and power the town again, still with no coal.'],
      nottodo: ['Fill every plot.', 'Learn the numbers – each plot shows what it makes.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: what happens first in a coal power station?',
    missions: [
      { id: 'chain', short: 'Power station chain', t: 'Put the power station stages in order', how: 'Drag the cards into the four boxes, from the fuel to the electricity.' },
      { id: 'sunny', short: 'Sunny, calm day', t: 'Power the town on a sunny, calm day', how: 'Drag power stations onto the plots (tap a plot to clear it). Reach 100 units with no coal.' },
      { id: 'windy', short: 'Windy night', t: 'Power the town on a windy night', how: 'Press "Windy night". Change the power stations until the town has 100 units again, with no coal.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Four cards for the stages of a power station, a map with six plots, power stations to build, a weather switch and a town' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      const sky = add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#DDEFFA' })); add(S('rect', { x: 0, y: 230, width: 960, height: 300, fill: '#B5D99C' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }));
      const K = dragKit(svg, api);
      // chain
      const arrowG = S('g');
      const STEPS = ['Coal burns: chemical → thermal energy', 'Water boils into steam', 'Steam spins the turbine', 'Generator makes electricity'];
      const CS = STEPS.map((t, i) => ({ i, x: 130 + i * 230, card: null, box: add(S('rect', { x: 30 + i * 230, y: 30, width: 200, height: 60, rx: 10, fill: '#fff', stroke: '#9AA6B8', 'stroke-dasharray': '6 5', 'stroke-width': 2 })) }));
      CS.slice(0, 3).forEach(c => arrowG.append(S('path', { d: `M${c.x + 102} 60h24`, stroke: '#2F3B57', 'stroke-width': 3 })));
      svg.append(arrowG);
      const wrap = (t) => { const w = t.split(' '), a = [], b = []; w.forEach(x => (a.join(' ').length < 18 ? a : b).push(x)); return [a.join(' '), b.join(' ')]; };
      const cards = api.shuffle(STEPS.map((t, i) => ({ t, i }))).map((c, k) => { const [l1, l2] = wrap(c.t); const it = K.item(add(S('g', {}, S('rect', { x: -96, y: -26, width: 192, height: 52, rx: 8, fill: '#FFE9A8', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: l2 ? -4 : 5, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, l1), S('text', { y: 14, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, l2))), { label: c.t, kind: 'card', home: [130 + k * 230, 140] }); it.step = c.i; return it; });
      const chainT = CS.map(c => K.target(c.box, [c.x - 110, 20, 220, 80], { label: 'chain box ' + (c.i + 1), accept: it => it.kind === 'card', take: async it => {
        if (c.card) return false;
        if (it.step !== c.i) { const first = CS.find(x => !x.card); return api.slip(first && first.i === c.i ? 'Think about what happens at this point in the chain. Energy is passed along, one step at a time.' : 'Fill the chain from the left: start with the fuel.'), false; }
        if (CS.some(x => x.i < c.i && !x.card)) return api.slip('Fill the chain from the left: start with the fuel.'), false;
        c.card = it; await K.tween(it, [c.x, 60], 200); it.lock = true; tone('clink');
        if (CS.every(x => x.card)) { api.done('chain', 'Chemical energy in the fuel → thermal energy → kinetic energy of the turbine → electrical energy.'); cards.forEach(x => x.g.style.display = 'none'); CS.forEach(x => x.box.style.display = 'none'); arrowG.style.display = 'none'; chainDone.style.display = ''; }
        return true; } }));
      const chainDone = add(S('g', { style: 'display:none' }, S('rect', { x: 230, y: 40, width: 500, height: 40, rx: 10, fill: '#fff', stroke: '#2E8B3E', 'stroke-width': 2 }), S('text', { x: 480, y: 66, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'fuel → steam → turbine → generator → electricity ✓')));
      // weather
      const W = { sunny: { solar: 30, wind: 5, hydro: 25, coal: 40 }, windy: { solar: 0, wind: 35, hydro: 25, coal: 40 } };
      let weather = 'sunny';
      const sun = add(S('circle', { cx: 900, cy: 120, r: 26, fill: '#FFD84D' })), moon = add(S('circle', { cx: 900, cy: 120, r: 20, fill: '#F4F4F0', opacity: 0 }));
      const wBtn = { sunny: sbutton(svg, 560, 180, 170, 'Sunny, calm day', () => setW('sunny'), api, { h: 36 }), windy: sbutton(svg, 740, 180, 140, 'Windy night', () => setW('windy'), api, { h: 36 }) };
      wBtn.windy.querySelector('rect').setAttribute('fill', '#fff');
      function setW(w) { if (!api.is('sunny') && w === 'windy') return api.slip('First power the town on the sunny day.'); weather = w; sky.setAttribute('fill', w === 'sunny' ? '#DDEFFA' : '#24304A'); sun.setAttribute('opacity', w === 'sunny' ? 1 : 0); moon.setAttribute('opacity', w === 'sunny' ? 0 : 1); Object.entries(wBtn).forEach(([k, b]) => b.querySelector('rect').setAttribute('fill', k === w ? '#FFD84D' : '#fff')); tone('clink'); update(); }
      // sources and plots
      const ICON = {
        solar: () => [S('rect', { x: -26, y: -14, width: 52, height: 28, fill: '#2363AE', stroke: '#2F3B57', 'stroke-width': 2, transform: 'skewX(-15)' }), S('path', { d: 'M-12 -14v28M8 -14v28M-26 0h52', stroke: '#7FB2D9', 'stroke-width': 1.5 })],
        wind: () => [S('path', { d: 'M0 24v-30', stroke: '#5B6577', 'stroke-width': 4 }), S('g', { transform: 'translate(0 -6)' }, S('g', { class: 'xp-spin' }, ...[0, 120, 240].map(r => S('path', { d: 'M0 0l4 -24l-4 -2z', fill: '#fff', stroke: '#2F3B57', transform: `rotate(${r})` }))))],
        hydro: () => [S('path', { d: 'M-26 20v-30l12 -8h40v38z', fill: '#9AA6B8', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M-20 20q10 -10 20 0t20 0', fill: 'none', stroke: '#2363AE', 'stroke-width': 3 })],
        coal: () => [S('rect', { x: -24, y: -6, width: 48, height: 26, fill: '#8A5A3C', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: 8, y: -28, width: 10, height: 22, fill: '#8A5A3C', stroke: '#2F3B57' }), S('circle', { cx: 14, cy: -36, r: 7, fill: '#9AA6B8', opacity: .7 })]
      };
      const NAME = { solar: 'solar panels', wind: 'wind turbines', hydro: 'hydroelectric dam', coal: 'coal power station' };
      const SRC = Object.keys(ICON).map((k, i) => { add(S('text', { x: 50 + (i % 2) * 85, y: 290 + Math.floor(i / 2) * 110 + 44, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, { solar: 'solar', wind: 'wind', hydro: 'hydro', coal: 'coal' }[k])); const it = K.item(add(S('g', {}, S('rect', { x: -40, y: -26, width: 80, height: 52, fill: '#fff', 'fill-opacity': .01 }), ...ICON[k]())), { label: NAME[k], kind: k, home: [50 + (i % 2) * 85, 290 + Math.floor(i / 2) * 110] }); it.tap = () => { const p = P.find(x => !x.k); if (!p) return false; place(p, k); }; return it; });   // no free plot: hold it, then tap the plot to change
      const P = Array.from({ length: 6 }, (_, i) => { const x = 230 + (i % 3) * 120, y = 320 + Math.floor(i / 3) * 110; const g = add(S('g', { class: 'xp-tap', style: 'cursor:pointer' }, S('rect', { x: x - 50, y: y - 40, width: 100, height: 84, rx: 10, fill: '#fff', 'fill-opacity': .5, stroke: '#7FA86A', 'stroke-dasharray': '6 5', 'stroke-width': 2 }))); const icon = g.appendChild(S('g', { transform: `translate(${x} ${y - 4})` })); const out = g.appendChild(S('text', { x, y: y + 38, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, '')); const p = { x, y, g, icon, out, k: null }; press(g, `plot ${i + 1}: clear it`, () => { if (!api.demoing && p.k) { p.k = null; p.icon.innerHTML = ''; tone('drip'); update(); } }); return p; });
      function place(p, k) { p.k = k; p.icon.innerHTML = ''; p.icon.append(...ICON[k]()); tone('clink'); update(); }
      const plotT = P.map((p, i) => K.target(null, [p.x - 55, p.y - 45, 110, 90], { label: 'plot ' + (i + 1), accept: it => !!ICON[it.kind], take: async it => { place(p, it.kind); return false; } }));
      // the town
      const houses = Array.from({ length: 6 }, (_, i) => add(S('g', { transform: `translate(${680 + (i % 3) * 60} ${330 + Math.floor(i / 3) * 70})` }, S('path', { d: 'M-20 0v-30l20 -18l20 18v30z', fill: '#F2C9A0', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { class: 'xp-win', x: -8, y: -24, width: 16, height: 14, fill: '#5B6577' }))));
      add(S('rect', { x: 660, y: 470, width: 220, height: 20, rx: 6, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 }));
      const bar = add(S('rect', { x: 662, y: 472, width: 0, height: 16, rx: 5, fill: '#2E8B3E' })), barT = add(S('text', { x: 770, y: 512, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'town: 0 / 100 units'));
      function update() {
        const sum = P.reduce((a, p) => a + (p.k ? W[weather][p.k] : 0), 0), coal = P.some(p => p.k === 'coal');
        P.forEach(p => p.out.textContent = p.k ? W[weather][p.k] + ' units' : '');
        bar.setAttribute('width', Math.min(216, 216 * sum / 100)); bar.setAttribute('fill', coal ? '#8A5A3C' : '#2E8B3E'); barT.textContent = `town: ${sum} / 100 units`;
        const lit = sum >= 100; houses.forEach(h => h.querySelector('.xp-win').setAttribute('fill', lit ? '#FFE14D' : '#5B6577'));
        if (!lit) return;
        if (coal) return api.slip('The lights are on – but coal is a fossil fuel. It releases carbon dioxide and will run out. Swap it for a renewable resource.');
        if (!api.is('chain')) return api.say('The town is powered! Finish the power station chain too.');
        if (weather === 'sunny') api.done('sunny', 'Powered by renewables! Now press "Windy night".');
        else api.done('windy', 'At night the solar panels make nothing, but the wind turbines make more. Different resources suit different weather.');
      }
      update();
      function hint(mid) {
        if (mid === 'chain') { const c = CS.find(x => !x.card), it = cards.find(x => x.step === c.i); return { from: [it.x, it.y], to: [c.x, 60], say: 'Drag this card into the next box of the chain.' }; }
        if (mid === 'windy' && weather === 'sunny') return { from: [810, 198], say: 'Press "Windy night".' };
        const coal = P.find(p => p.k === 'coal'); if (coal) return { from: [coal.x, coal.y], say: 'Tap the coal power station to remove it.' };
        const best = weather === 'sunny' ? 'solar' : 'wind', p = P.find(x => !x.k) || P.find(x => x.k !== best && x.k !== 'hydro'), s = SRC.find(x => x.kind === best);
        return p ? { from: [s.x, s.y], to: [p.x, p.y], say: `On a ${weather === 'sunny' ? 'sunny, calm day' : 'windy night'}, ${NAME[best]} make the most. Drag one onto a plot.` } : { from: [P[0].x, P[0].y], say: 'Tap a plot to clear it, then build something better.' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the energy lab. First, how does a coal power station make electricity? Then you will power a town.'); await cue(0, 4000);
        await say('Goal one. Drag the cards into the chain: the fuel burns, water boils into steam, the steam spins a turbine, and the generator makes electricity.'); for (const c of CS) { const it = cards.find(x => x.step === c.i); if (!c.i) await a.hand([it.x, it.y], [c.x, 60]); await chainT[c.i].take(it); await api.wait(250); } await cue(1, 600);
        await say('Goal two. On a sunny, calm day, build renewable power stations until the town has one hundred units. No coal!'); const sol = SRC[0]; await a.hand([sol.x, sol.y], [P[0].x, P[0].y]); for (const k of ['solar', 'solar', 'solar', 'hydro']) { place(P.find(x => !x.k), k); await api.wait(300); } await cue(2, 800);
        await say('Goal three. Switch to a windy night. The solar panels make nothing now, so change them for wind turbines.'); await a.hand([810, 198]); setW('windy'); await cue(3, 1800);
      }
      async function auto() {   // tests only: reach every goal
        for (const c of CS) await chainT[c.i].take(cards.find(x => x.step === c.i));
        ['solar', 'solar', 'solar', 'hydro'].forEach((k, i) => place(P[i], k)); setW('windy'); [0, 1, 2].forEach(i => place(P[i], 'wind'));
      }
      const report = () => ['In a coal power station: chemical energy → thermal energy → kinetic energy (turbine) → electrical energy (generator).', 'Renewable resources (solar, wind, hydroelectric) will not run out and do not release carbon dioxide while working.', 'But they depend on the weather: solar needs sunlight, wind turbines need wind. A mix of resources keeps the lights on.'];
      return { hint, demo, auto, report };
    }
  });
})();
