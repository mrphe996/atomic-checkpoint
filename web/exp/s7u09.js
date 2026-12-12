/* Stage 7 · Unit 9 · Chemical reactions – unit experiment: signs of a reaction and two gas tests */
(function () {
  const { tone, dragKit, safety, notebook } = CamExp.kit;
  CamExp.add('stage7-unit09', {
    title: 'Fizz! Which gas is it?',
    aim: 'React magnesium and marble chips with dilute acid, look for the signs of a reaction, and test each gas with a lit splint and limewater.',
    goal: 'spot the signs of a reaction and test for hydrogen and carbon dioxide.',
    video: 'media/xp/s7u09-guide.mp4', poster: 'media/xp/s7u09-guide.jpg',
    brief: {
      task: 'Two test tubes hold dilute hydrochloric acid. Add magnesium ribbon to one and marble chips to the other, and watch for signs of a reaction. Then find out which gas each one gives off: a lit splint goes "pop" in hydrogen, and limewater turns milky with carbon dioxide.',
      todo: ['Put on the safety goggles.', 'Drop the magnesium into tube A and the marble chips into tube B.', 'Test the gas from each tube with the lit splint and with the limewater until you know both gases.'],
      nottodo: ['Smell or touch the gases.', 'Write the equations.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: this experiment uses acid. Protect your eyes first.',
    missions: [
      { id: 'safe', short: 'Work safely', t: 'Get ready to work safely', how: 'Drag the safety goggles onto the scientist’s eyes.' },
      { id: 'react', short: 'Make two reactions', t: 'Start both reactions', how: 'Drag the magnesium ribbon into tube A and the marble chips into tube B. Look for fizzing and warmth.' },
      { id: 'gas', short: 'Identify both gases', t: 'Identify both gases', how: 'Drag the lit splint to the top of a tube. Drag the limewater onto a tube to bubble the gas through it. Find a test that works for each gas.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Lab bench: a scientist, two test tubes of acid, magnesium ribbon, marble chips, a lit splint and a tube of limewater' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api), safe = safety(svg, K, api);
      const nb = notebook(api, 'Results', ['Tube', 'Added', 'Signs of a reaction', 'Gas test']);
      // the rack and two tubes of acid
      add(S('rect', { x: 330, y: 340, width: 260, height: 20, rx: 4, fill: '#B88552', stroke: '#7A5230', 'stroke-width': 2 }), S('rect', { x: 340, y: 360, width: 14, height: 160, fill: '#B88552' }), S('rect', { x: 566, y: 360, width: 14, height: 160, fill: '#B88552' }));
      const T = ['A', 'B'].map((n, i) => {
        const x = 400 + i * 120, t = { n, x, top: 150, solid: null, warm: false };
        t.liq = add(S('path', { d: `M${x - 18} 250v80a18 18 0 0 0 36 0v-80z`, fill: '#DDF1E0' }));
        t.bub = add(S('g', { opacity: 0 }, ...[0, 1, 2, 3, 4, 5].map(k => S('circle', { cx: x - 10 + (k % 3) * 10, cy: 340, r: 3 + (k % 2), fill: '#fff', stroke: '#7FB2D9', class: 'xp-bubble-up', style: `animation-delay:${k * .17}s` }))));
        t.piece = add(S('g'));
        add(S('path', { d: `M${x - 20} 150v180a20 20 0 0 0 40 0v-180`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { x, y: 136, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'tube ' + n), S('text', { x, y: 384, 'text-anchor': 'middle', class: 'xp-sm2' }, 'dilute acid'));
        t.heat = add(S('g', { opacity: 0 }, S('path', { d: `M${x + 30} 300q8 -10 0 -20t0 -20M${x + 42} 300q8 -10 0 -20t0 -20`, fill: 'none', stroke: '#E2231A', 'stroke-width': 3 }), S('text', { x: x + 40, y: 252, 'text-anchor': 'middle', class: 'xp-sm2', style: 'fill:#E2231A!important' }, 'warm')));
        t.name = add(S('text', { x, y: 410, 'text-anchor': 'middle', class: 'xp-lbl2' }, ''));
        return t;
      });
      const row = t => nb.row(t.n, ['Tube ' + t.n, t.solid ? (t.solid === 'mg' ? 'magnesium' : 'marble chips') : null, t.solid ? (t.solid === 'mg' ? 'fizzing, gets warm, magnesium gets smaller' : 'fizzing, chips get smaller') : null, t.result || null]);
      T.forEach(row);
      // the solids
      const mg = K.item(add(S('g', {}, S('path', { d: 'M-30 0q10 -8 20 0t20 0t20 0', fill: 'none', stroke: '#B9C2CC', 'stroke-width': 6, 'stroke-linecap': 'round' }))), { label: 'magnesium ribbon', kind: 'mg', home: [215, 470] });
      add(S('text', { x: 215, y: 500, 'text-anchor': 'middle', class: 'xp-sm2' }, 'magnesium'));
      const marble = K.item(add(S('g', {}, ...[[-14, 2], [2, -4], [16, 4]].map(([x, y]) => S('path', { d: `M${x - 8} ${y}l6 -8l9 2l3 9l-8 5z`, fill: '#EEE9E2', stroke: '#8A8F98', 'stroke-width': 2 })))), { label: 'marble chips', kind: 'marble', home: [300, 470] });
      add(S('text', { x: 300, y: 500, 'text-anchor': 'middle', class: 'xp-sm2' }, 'marble chips'));
      // the tests
      const flame = S('path', { d: 'M40 -8q10 -22 0 -34q16 10 10 34z', fill: '#F2A541', class: 'xp-flame' });
      const splint = K.item(add(S('g', {}, S('rect', { x: -40, y: -4, width: 80, height: 8, rx: 2, fill: '#D8B27A', stroke: '#7A5230' }), flame)), { label: 'lit splint', kind: 'splint', home: [700, 470] });
      add(S('text', { x: 700, y: 500, 'text-anchor': 'middle', class: 'xp-sm2' }, 'lit splint'));
      const lw = S('path', { d: 'M-14 0v50a14 14 0 0 0 28 0v-50z', fill: '#CFEFFB' });
      const lime = K.item(add(S('g', {}, lw, S('path', { d: 'M-16 -10v60a16 16 0 0 0 32 0v-60', fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: 'M0 50v-90h-40', fill: 'none', stroke: '#8A94A6', 'stroke-width': 4 }))), { label: 'limewater', kind: 'lime', home: [850, 400] });
      add(S('text', { x: 850, y: 500, 'text-anchor': 'middle', class: 'xp-sm2' }, 'limewater'));
      const pop = add(S('text', { x: 0, y: 0, 'text-anchor': 'middle', style: 'font:900 34px system-ui;fill:#E2231A', opacity: 0 }, 'POP!'));
      const tubeT = T.map(t => K.target(null, [t.x - 50, 100, 100, 270], { label: 'tube ' + t.n, accept: it => ['mg', 'marble', 'splint', 'lime'].includes(it.kind), take: it => use(t, it) }));
      async function use(t, it) {
        if (!safe.safe()) return false;
        if (it.kind === 'mg' || it.kind === 'marble') {
          if (t.solid) return api.slip('This tube already has something reacting in it. Use the other tube.'), false;
          if (it.kind === 'mg' && t.n === 'B' || it.kind === 'marble' && t.n === 'A') return api.slip(`The plan is: magnesium in tube A, marble chips in tube B.`), false;
          await K.tween(it, [t.x, t.top - 20], 200); await K.tween(it, [t.x, 318], 400); it.g.style.display = 'none'; tone('drip');
          t.solid = it.kind; t.gas = it.kind === 'mg' ? 'h2' : 'co2';
          t.piece.append(it.kind === 'mg' ? S('path', { d: `M${t.x - 12} 324q6 -6 12 0t12 0`, stroke: '#B9C2CC', 'stroke-width': 5, fill: 'none', class: 'xp-shrink' }) : S('path', { d: `M${t.x - 12} 330l6 -8l9 2l3 9l-8 5z`, fill: '#EEE9E2', stroke: '#8A8F98', class: 'xp-shrink' }));
          t.bub.setAttribute('opacity', 1); if (it.kind === 'mg') t.heat.setAttribute('opacity', 1); row(t);
          api.say(it.kind === 'mg' ? 'Fizzing! The tube is getting warm and the magnesium is getting smaller. These are signs of a reaction.' : 'Fizzing! The marble chips are getting smaller. A gas is being made.', 'ok');
          if (T.every(x => x.solid)) api.done('react', 'Both tubes are making a gas. Now find out which gas.');
          return true;
        }
        if (!t.solid) return api.slip(`Nothing is happening in tube ${t.n} yet – there is no gas to test.`), false;
        if (it.kind === 'splint') {
          await K.tween(it, [t.x + 30, t.top - 16], 250);
          if (t.gas === 'h2') { pop.setAttribute('x', t.x); pop.setAttribute('y', t.top - 40); pop.setAttribute('opacity', 1); tone('clink'); setTimeout(() => pop.setAttribute('opacity', 0), 900); found(t, 'squeaky pop – hydrogen'); }
          else { flame.setAttribute('opacity', 0); tone('drip'); api.say('The splint goes out – but that does not tell us which gas it is. Try the other test.'); setTimeout(() => flame.setAttribute('opacity', 1), 1400); }
          return false;
        }
        await K.tween(it, [t.x + 70, 250], 250);
        if (t.gas === 'co2') { lw.setAttribute('fill', '#D9D6CC'); tone('pour'); found(t, 'limewater turns milky – carbon dioxide'); }
        else api.say('The limewater stays clear – so this gas is not carbon dioxide. Try the other test.');
        setTimeout(() => lw.setAttribute('fill', '#CFEFFB'), 2500);
        return false;
      }
      function found(t, txt) {
        if (t.result) return; t.result = txt; t.name.textContent = t.gas === 'h2' ? 'hydrogen' : 'carbon dioxide'; row(t);
        api.say(`Tube ${t.n}: ${txt}!`, 'ok');
        if (T.every(x => x.result)) api.done('gas', 'Magnesium + acid makes hydrogen. Marble + acid makes carbon dioxide.');
      }
      function hint(mid) {
        if (mid === 'safe') return safe.hint;
        if (mid === 'react') { const t = T.find(x => !x.solid), it = t.n === 'A' ? mg : marble; return { from: [it.x, it.y], to: [t.x, 240], say: `Drop the ${it.label} into tube ${t.n}.` }; }
        const t = T.find(x => !x.result), it = t.gas === 'h2' ? splint : lime;
        return { from: [it.x, it.y], to: t.gas === 'h2' ? [t.x + 30, t.top - 16] : [t.x + 60, 250], say: t.gas === 'h2' ? `Hold the lit splint at the top of tube ${t.n}.` : `Bubble the gas from tube ${t.n} through the limewater.` };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. You will make two reactions, look for the signs, and find out which gas each one gives off.'); await cue(0, 3800);
        await say('This experiment uses acid, so first drag the safety goggles onto the scientist.'); await safe.demo(a); await cue(1, 600);
        await say('Goal two. Drop the magnesium into tube A, and the marble chips into tube B. Look: fizzing, and tube A gets warm.'); await a.hand([mg.x, mg.y], [T[0].x, 240]); await use(T[0], mg); await a.hand([marble.x, marble.y], [T[1].x, 240]); await use(T[1], marble); await cue(2, 1000);
        await say('Goal three. Hold the lit splint at the top of each tube. Hydrogen burns with a squeaky pop.'); await a.hand([splint.x, splint.y], [T[0].x + 30, 134]); await use(T[0], splint); await api.wait(900); splint.back(); await cue(3, 1000);
        await say('Bubble the gas through limewater. Carbon dioxide turns limewater milky. You can start again as often as you like.'); await a.hand([lime.x, lime.y], [T[1].x + 60, 250]); await use(T[1], lime); await api.wait(800); lime.back(); await cue(4, 1500);
      }
      async function auto() {   // tests only: reach every goal
        await safe.demo({ hand: async () => { } }); await use(T[0], mg); await use(T[1], marble); await use(T[0], splint); await use(T[1], lime);
      }
      const report = () => ['Signs of a reaction you saw: fizzing (a gas is made), the tube getting warm, and the solid getting smaller.', 'Magnesium + hydrochloric acid → hydrogen: a lit splint gives a squeaky pop.', 'Marble (calcium carbonate) + hydrochloric acid → carbon dioxide: limewater turns milky.'];
      return { hint, demo, auto, report };
    }
  });
})();
