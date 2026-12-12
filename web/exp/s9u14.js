/* Stage 9 · Unit 14 · Astronomy – unit experiment: model asteroid craters in sand */
(function () {
  const { tone, sbutton, slider, notebook } = CamExp.kit;
  CamExp.add('stage9-unit14', {
    title: 'Impact craters',
    aim: 'Drop balls into sand to model asteroid impacts, and find out how the drop height and the mass of the ball change the size of the crater.',
    goal: 'model how an asteroid’s speed and mass affect the crater it makes.',
    video: 'media/xp/s9u14-guide.mp4', poster: 'media/xp/s9u14-guide.jpg',
    brief: {
      task: 'The ball is an asteroid and the sand is the ground. A higher drop means a faster impact. Drop balls, measure the width of each crater, and change only one thing at a time.',
      todo: ['Choose a ball and a height, then press Drop.', 'Keep the same ball and try three different heights.', 'Keep the same height and try all three balls.'],
      nottodo: ['Measure the crater yourself – its width is shown.', 'Smooth the sand – it is smoothed for you after each drop.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: press Drop and look at the crater.',
    missions: [
      { id: 'drop', short: 'Make a crater', t: 'Make a crater', how: 'Press Drop.' },
      { id: 'height', short: 'Change the height', t: 'Same ball, three heights', how: 'Keep the ball the same. Change the height and drop it three times.' },
      { id: 'mass', short: 'Change the mass', t: 'Same height, three balls', how: 'Keep the height the same. Drop the small, medium and large balls.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A tray of sand with a metre rule above it, balls of three masses, a height slider and a drop button' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const nb = notebook(api, 'Results', ['Ball', 'Height (cm)', 'Crater width (cm)']);
      const SX = 690, SY = 420, PX = 3.4;   // sand surface y, px per cm of height
      add(S('rect', { x: 470, y: SY - 4, width: 440, height: 100, fill: '#8C6A3E' }), S('path', { d: `M470 ${SY - 4}v104h440v-104`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }));
      const sand = add(S('path', { d: '', fill: '#E8C98A' }));
      add(S('rect', { x: 420, y: SY - 100 * PX, width: 26, height: 100 * PX, fill: '#FFE9A8', stroke: '#2F3B57', 'stroke-width': 2 }));
      for (let c = 0; c <= 100; c += 10) add(S('path', { d: `M446 ${SY - c * PX}h-10`, stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: 414, y: SY - c * PX + 4, 'text-anchor': 'end', class: 'xp-sm2' }, String(c)));
      add(S('text', { x: 433, y: SY - 100 * PX - 12, 'text-anchor': 'middle', class: 'xp-sm2' }, 'cm'));
      const BALL = { small: { m: 20, r: 9, col: '#9AA6B8' }, medium: { m: 50, r: 13, col: '#5B6577' }, large: { m: 100, r: 17, col: '#2F3B57' } };
      const st = { b: 'medium', h: 50, busy: false, runs: [] };
      const ball = add(S('circle', { cx: SX, cy: 0, r: 13, fill: '#5B6577' }));
      const lineH = add(S('path', { d: '', stroke: '#E2231A', 'stroke-dasharray': '5 4' }));
      const wTxt = add(S('text', { x: SX, y: SY + 70, 'text-anchor': 'middle', class: 'xp-lbl2', style: 'fill:#fff!important' }, ''));
      function smooth() { sand.setAttribute('d', `M474 ${SY}H906V${SY + 96}H474z`); wTxt.textContent = ''; }
      function place() { const B = BALL[st.b]; ball.setAttribute('r', B.r); ball.setAttribute('fill', B.col); ball.setAttribute('cy', SY - st.h * PX - B.r); lineH.setAttribute('d', `M446 ${SY - st.h * PX}H${SX - 20}`); }
      smooth(); place();
      const bBtn = {}; Object.keys(BALL).forEach((k, i) => bBtn[k] = sbutton(svg, 30 + i * 110, 90, 100, `${k} (${BALL[k].m} g)`, () => { if (st.busy) return; st.b = k; paint(); place(); }, api, { h: 36 }));
      add(S('text', { x: 30, y: 80, class: 'xp-lbl2' }, 'ball (asteroid)'));
      function paint() { Object.entries(bBtn).forEach(([k, b]) => b.querySelector('rect').setAttribute('fill', k === st.b ? '#FFD84D' : '#fff')); }
      paint();
      const hS = slider(svg, 30, 200, 260, 20, 100, 20, st.h, v => { if (st.busy) return hS.set(st.h, true); st.h = v; place(); }, api, { title: 'drop height', label: 'height', unit: ' cm' });
      sbutton(svg, 30, 280, 180, 'Drop', () => drop(), api, { h: 44 });
      const width = () => Math.round(1.6 * Math.pow(BALL[st.b].m * st.h, .25) * 10) / 10;
      async function drop() {
        if (st.busy) return; st.busy = true; smooth(); const B = BALL[st.b], y0 = SY - st.h * PX - B.r, T = 250 + Math.sqrt(st.h) * 45;
        await new Promise(res => { const t0 = performance.now(); const f = t => { const k = Math.min(1, (t - t0) / T); ball.setAttribute('cy', y0 + (SY - B.r * .4 - y0) * k * k); if (k < 1) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); });
        tone('drip'); const w = width(), hw = w * 9, dep = Math.min(40, w * 2.2);
        sand.setAttribute('d', `M474 ${SY}H${SX - hw - 16}q8 -${dep / 3} 16 0Q${SX} ${SY + dep * 2} ${SX + hw} ${SY}q8 -${dep / 3} 16 0H906V${SY + 96}H474z`);
        ball.setAttribute('cy', SY + dep * .6 - B.r); wTxt.textContent = `crater: ${w} cm wide`;
        st.runs.push({ b: st.b, h: st.h, w }); nb.row(st.b + st.h, [st.b + ' (' + B.m + ' g)', st.h, w]); api.say(`A ${st.b} ball from ${st.h} cm made a crater ${w} cm wide.`, 'ok');
        api.done('drop', 'Change one thing at a time to see what makes bigger craters.');
        const by = (key, other) => { const g = {}; st.runs.forEach(r => { (g[r[other]] = g[r[other]] || new Set()).add(r[key]); }); return Object.values(g).some(s => s.size >= 3); };
        if (by('h', 'b')) api.done('height', 'Dropped from higher, the ball hits faster and makes a wider crater.');
        if (by('b', 'h')) api.done('mass', 'A heavier ball has more energy at the same speed, so it makes a wider crater.');
        await api.wait(api.demoing ? 600 : 1200); place(); st.busy = false;
      }
      function hint(mid) {
        if (mid === 'drop') return { from: [120, 302], say: 'Press Drop.' };
        if (mid === 'height') { const done = new Set(st.runs.filter(r => r.b === st.b).map(r => r.h)); return done.has(st.h) ? { from: hS.knobXY(), to: hS.xyOf([20, 60, 100, 40, 80].find(v => !done.has(v))), say: 'Keep the same ball. Choose a new height, then press Drop.' } : { from: [120, 302], say: 'Press Drop.' }; }
        const done = new Set(st.runs.filter(r => r.h === st.h).map(r => r.b)), k = Object.keys(BALL).find(x => !done.has(x)); return done.has(st.b) ? { from: [80 + Object.keys(BALL).indexOf(k) * 110, 108], say: `Keep the height at ${st.h} cm. Choose the ${k} ball.` } : { from: [120, 302], say: 'Press Drop.' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Asteroids make craters when they hit a planet or a moon. You will model this with balls and sand.'); await cue(0, 4000);
        await say('Goal one. Press Drop, and look at the crater. Its width is measured for you.'); await a.hand([120, 302]); await drop(); await cue(1, 600);
        await say('Goal two. Keep the same ball and drop it from higher. A faster impact makes a wider crater.'); await a.hand(hS.knobXY(), hS.xyOf(100)); hS.set(100); await drop(); await cue(2, 600);
        await say('Goal three. Keep the same height and try a heavier ball. More mass, more energy, a bigger crater.'); await a.hand([300, 108]); st.b = 'large'; paint(); place(); await drop(); await cue(3, 1500);
      }
      async function auto() { for (const h of [20, 60, 100]) { hS.set(h); await drop(); } for (const b of ['small', 'large']) { st.b = b; await drop(); } }   // tests only
      const report = () => ['Higher drops give faster impacts and wider craters.', 'Heavier balls give wider craters too: the crater depends on the kinetic energy of the impact.', 'Real asteroids hit at tens of kilometres per second, so even small ones make huge craters, like those on the Moon.'];
      return { hint, demo, auto, report };
    }
  });
})();
