/* Stage 7 · Unit 1 · Being a scientist – unit experiment: a fair test (does salt make ice melt faster?) */
(function () {
  const { tone, dragKit, sbutton, notebook, clockFace, press } = CamExp.kit;
  CamExp.add('stage7-unit01', {
    title: 'A fair test: salt and ice',
    aim: 'Plan a fair test to find out if salt makes ice melt faster, time the ice as it melts, and repeat the test.',
    goal: 'plan a fair test with salt and ice, time it, and repeat it.',
    video: 'media/xp/s7u01-guide.mp4', poster: 'media/xp/s7u01-guide.jpg',
    brief: {
      task: 'Does salt make ice melt faster? Three dishes are labelled with the amount of salt they need. Set them up as a fair test, time how long each ice cube takes to melt, then repeat the test.',
      todo: ['Put one ice cube in each dish – all the cubes must be the same size.', 'Spoon salt onto each dish to match its label.', 'Start the timer and tap each dish the moment its ice has all melted.', 'Repeat the test once to check your results.'],
      nottodo: ['Guess which dish wins – the timer tells you.', 'Work out the averages – they are worked out for you.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: set up a fair test. Only the salt may change.',
    missions: [
      { id: 'fair', short: 'Set up a fair test', t: 'Set up a fair test', how: 'Drag one ice cube of the same size into each dish. Then drag the salt spoon onto each dish until it matches its label.' },
      { id: 'time', short: 'Time the melting', t: 'Time the ice as it melts', how: 'Press "Start timer". Watch the ice. Tap a dish as soon as its ice has all melted.' },
      { id: 'repeat', short: 'Repeat the test', t: 'Repeat the test', how: 'Press "Repeat test" and time all three dishes again. Compare the two runs and the averages.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Lab bench: a tray of ice cubes, a pot of salt with a spoon, three labelled dishes and a timer' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      // three dishes: salt wanted 0, 1, 2 spoons; melting time (minutes) for this run of the lab
      const base = api.rnd(18, 24), D = [0, 1, 2].map(k => ({ k, x: 250 + k * 230, salt: 0, cube: null, done: [null, null], g: null }));
      const melt = (k, run) => Math.round((base / (1 + .55 * k) + (run ? api.rnd(-10, 10) / 10 : 0)) * 10) / 10;
      const MT = D.map(d => [melt(d.k, 0), melt(d.k, 1)]);
      const st = { run: -1, t: 0, going: false };
      D.forEach(d => {
        d.g = add(S('g', {}, S('ellipse', { cx: d.x, cy: 430, rx: 92, ry: 26, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }), S('ellipse', { cx: d.x, cy: 424, rx: 74, ry: 16, fill: '#EAF2FA' })));
        d.puddle = d.g.appendChild(S('ellipse', { cx: d.x, cy: 426, rx: 0, ry: 0, fill: '#9CC9EC', opacity: .8 }));   // in the dish: a tap on the water is a tap on the dish
        d.saltG = d.g.appendChild(S('g'));
        add(S('rect', { x: d.x - 60, y: 472, width: 120, height: 34, rx: 8, fill: '#fff', stroke: '#C9D3E0' }), S('text', { x: d.x, y: 495, 'text-anchor': 'middle', class: 'xp-lbl2' }, ['no salt', '1 spoon of salt', '2 spoons of salt'][d.k]));
        d.time = add(S('text', { x: d.x, y: 372, 'text-anchor': 'middle', class: 'xp-lbl2' }, ''));
        d.tg = K.target(d.g, [d.x - 100, 330, 200, 140], { label: 'dish ' + (d.k + 1), accept: it => it.kind === 'big' || it.kind === 'small' || it.kind === 'salt', take: it => drop(d, it) });
        press(d.g, 'dish ' + (d.k + 1), () => tapDish(d));
      });
      // ice tray: three big cubes, two small ones (mixed up)
      add(S('rect', { x: 30, y: 60, width: 330, height: 110, rx: 14, fill: '#DDE7F2', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: 195, y: 190, 'text-anchor': 'middle', class: 'xp-sm2' }, 'ice cubes'));
      const cubeG = s => S('g', {}, S('rect', { x: -s / 2, y: -s / 2, width: s, height: s, rx: 7, fill: '#F2FAFF', stroke: '#7FB2D9', 'stroke-width': 3 }), S('path', { d: `M${-s / 2 + 8} ${-s / 2 + 10}h${s / 3}`, stroke: '#fff', 'stroke-width': 4, 'stroke-linecap': 'round' }));
      const kinds = api.shuffle(['big', 'big', 'small', 'big', 'small']);
      const cubes = kinds.map((kd, i) => K.item(add(cubeG(kd === 'big' ? 56 : 34)), { label: (kd === 'big' ? 'big' : 'small') + ' ice cube', kind: kd, home: [80 + i * 58, 115] }));
      // salt pot and spoon
      add(S('path', { d: 'M420 90h90l-8 80h-74z', fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { x: 465, y: 138, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'SALT'));
      const spoon = K.item(add(S('g', {}, S('path', { d: 'M0 0l70 -40', stroke: '#8A94A6', 'stroke-width': 7, 'stroke-linecap': 'round' }), S('ellipse', { cx: -6, cy: 4, rx: 18, ry: 11, fill: '#C9D3E0', stroke: '#2F3B57', 'stroke-width': 2 }), S('ellipse', { cx: -6, cy: 1, rx: 12, ry: 5, fill: '#fff' }))), { label: 'salt spoon', kind: 'salt', home: [560, 140] });
      const clock = clockFace(svg, 640, 60); clock.set(0, 'min'); add(S('text', { x: 700, y: 50, 'text-anchor': 'middle', class: 'xp-sm2' }, 'timer'));
      const goBtn = sbutton(svg, 780, 60, 160, 'Start timer', () => startRun(), api);
      const nb = notebook(api, 'Results: time for the ice to melt (minutes)', ['Dish', 'Run 1', 'Run 2', 'Average']);
      const drawNb = () => D.forEach(d => nb.row(d.k, [['no salt', '1 spoon', '2 spoons'][d.k], d.done[0], d.done[1], d.done[0] != null && d.done[1] != null ? ((d.done[0] + d.done[1]) / 2).toFixed(1) : null]));
      drawNb();
      const setCube = (d, frac) => { if (!d.cube) return; const s = Math.max(0, 1 - frac); d.cube.g.setAttribute('transform', `translate(${d.x} 404) scale(${s})`); d.cube.g.setAttribute('opacity', s > .02 ? 1 : 0); d.puddle.setAttribute('rx', 70 * Math.min(1, frac)); d.puddle.setAttribute('ry', 13 * Math.min(1, frac)); };
      async function drop(d, it) {
        if (st.going) return api.slip('The test is running – wait for it to finish.'), false;
        if (it.kind === 'salt') {
          if (!d.cube) return api.slip('Put the ice cube in the dish first, then add the salt to it.'), false;
          if (d.salt >= d.k) return api.slip(d.k === 0 ? 'This dish is the control – it has no salt, so we can compare.' : `This dish needs only ${d.k} spoon${d.k > 1 ? 's' : ''}. Changing more would not be fair.`), false;
          d.salt++; tone('pour'); d.saltG.append(S('g', {}, ...[0, 1, 2, 3, 4, 5].map(j => S('circle', { cx: d.x - 20 + api.rnd(0, 40), cy: 404 + api.rnd(0, 20), r: 3, fill: '#fff', stroke: '#8A94A6' }))));
          api.say(`Salt added: ${d.salt} of ${d.k}.`); check(); return false;   // the spoon goes back for more
        }
        if (d.cube) return api.slip('Each dish gets just one ice cube.'), false;
        if (it.kind === 'small') return api.slip('Not fair! Use cubes that are all the same size – otherwise the size changes the result, not the salt.'), false;
        d.cube = it; await K.tween(it, [d.x, 404], 200); it.lock = true; tone('clink'); check(); return true;
      }
      function check() { if (!api.is('fair') && D.every(d => d.cube && d.salt === d.k)) api.done('fair', 'Only the salt changes – everything else is the same. Now press Start timer.'); }
      function startRun() {
        if (st.going) return;
        if (!api.is('fair')) return api.slip('Set up all three dishes first.');
        const run = api.is('time') ? 1 : 0;
        if (run === 0 && st.run === 0) return;
        if (run === 1 && st.run === 1) return;
        st.run = run; st.t = 0; st.going = true; D.forEach(d => { setCube(d, 0); d.time.textContent = ''; }); tone('clink');
        api.say(run ? 'Run 2 has started. Tap each dish when its ice has all melted.' : 'The timer is running. Tap each dish the moment its ice has all melted.');
      }
      function tapDish(d) {
        if (!st.going || api.demoing) return; if (d.done[st.run] != null) return;
        if (st.t < MT[d.k][st.run]) return api.slip('There is still some ice in that dish – wait until it has all melted.');
        record(d);
      }
      function record(d, t = st.t) {
        const late = t - MT[d.k][st.run]; d.done[st.run] = Math.round(t * 10) / 10; d.time.textContent = d.done[st.run].toFixed(1) + ' min'; tone('clink'); drawNb();
        api.say(late > 1.5 ? `Recorded ${d.done[st.run].toFixed(1)} minutes – a bit late, so this time is too long. Watch closely.` : `Recorded: ${d.done[st.run].toFixed(1)} minutes.`, late > 1.5 ? 'warn' : '');
        if (D.every(x => x.done[st.run] != null)) {
          st.going = false;
          if (st.run === 0) { api.done('time', 'Which dish melted first? Now repeat the test to check your results.'); goBtn.querySelector('text').textContent = 'Repeat test'; }
          else api.done('repeat', 'The two runs agree: the more salt, the faster the ice melts.');
        }
      }
      // the timer: 1 s = 1 minute (4 minutes a second in the guide video)
      let last = performance.now(), raf = 0;
      function frame(now) {
        const dt = (now - last) / 1000; last = now;
        if (st.going && !st.manual) { st.t = Math.min(40, st.t + dt * (api.demoing ? 4 : 1)); }
        if (st.run >= 0) { clock.set(st.t, 'min'); D.forEach(d => { if (d.done[st.run] == null || st.going) setCube(d, st.t / MT[d.k][st.run]); }); }
        raf = requestAnimationFrame(frame);
      }
      raf = requestAnimationFrame(frame);
      function hint(mid) {
        if (mid === 'fair') {
          const d = D.find(x => !x.cube), c = cubes.find(x => x.kind === 'big' && !x.lock);
          if (d && c) return { from: [c.x, c.y], to: [d.x, 404], say: 'Drag a BIG ice cube into this dish – all the cubes must be the same size.' };
          const s = D.find(x => x.salt < x.k); return { from: [spoon.x, spoon.y], to: [s.x, 404], say: `Drag the spoon onto the dish labelled "${['', '1 spoon', '2 spoons'][s.k]}".` };
        }
        if (!st.going) return { from: [860, 80], say: 'Press the button to start the timer.' };
        const d = D.filter(x => x.done[st.run] == null).sort((a, b) => MT[a.k][st.run] - MT[b.k][st.run])[0];
        return { from: [d.x, 410], say: 'Watch this dish. Tap it as soon as the last bit of ice has gone.' };
      }
      const untilMelted = async d => { while (st.t < MT[d.k][st.run] + .1) await api.wait(50); };
      async function demo(a) {
        let line = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(line); line++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Your question: does salt make ice melt faster? You will plan a fair test, time it, and repeat it.'); await cue(0, 4000);
        await say('Goal one. Put one ice cube in each dish. Use cubes that are all the same size. Only the salt should change.');
        for (const d of D) { const c = cubes.find(x => x.kind === 'big' && !x.lock); await a.hand([c.x, c.y], [d.x, 404]); await d.tg.take(c); }
        await cue(1, 600);
        await say('Now add salt to match each label. The dish with no salt is the control, so you can compare.');
        for (const d of D) for (let n = 0; n < d.k; n++) { await a.hand([spoon.x, spoon.y], [d.x, 404]); await drop(d, spoon); }
        await cue(2, 600);
        await say('Goal two. Press Start timer. Watch the ice, and tap each dish the moment its ice has all melted.'); await a.hand([860, 80]); startRun();
        for (const d of [...D].sort((p, q) => MT[p.k][0] - MT[q.k][0])) { await untilMelted(d); await a.hand([d.x, 410]); record(d, MT[d.k][0]); }
        await cue(3, 800);
        await say('Look at your times. The dishes with more salt melted faster.'); await cue(4, 1500);
        await say('Goal three: repeat the test, to check that your results are reliable. Then compare the two runs and the averages.'); await a.hand([860, 80]); await cue(5, 1500);
      }
      async function auto() {   // tests only: reach every goal
        for (const d of D) { await d.tg.take(cubes.find(x => x.kind === 'big' && !x.lock)); for (let n = 0; n < d.k; n++) await drop(d, spoon); }
        for (const run of [0, 1]) { startRun(); st.manual = true; for (const d of [...D].sort((p, q) => MT[p.k][run] - MT[q.k][run])) { st.t = MT[d.k][run] + .2; await api.wait(30); tapDish(d); } st.manual = false; }
      }
      const report = () => { const av = D.map(d => ((d.done[0] + d.done[1]) / 2).toFixed(1)); return [`Average melting times: no salt ${av[0]} min, 1 spoon ${av[1]} min, 2 spoons ${av[2]} min.`, 'It was a fair test: you changed only the salt and kept the cube size the same. The dish with no salt was the control.', 'Repeating the test made your results more reliable.']; };
      return { hint, demo, auto, report, stop: () => cancelAnimationFrame(raf) };
    }
  });
})();
