/* Stage 6 · Unit 1 · The human body – unit experiment: put the organs in place and pump blood around the body */
(function () {
  const { tone, dragKit, sbutton, press } = CamExp.kit;
  CamExp.add('stage6-unit01', {
    title: 'Inside the body',
    aim: 'Put four organs in the right places, then pump the heart to send blood around the body – at rest and when running.',
    goal: 'place the main organs and see how the heart pumps blood.',
    video: 'media/xp/s6u01-guide.mp4', poster: 'media/xp/s6u01-guide.jpg',
    brief: {
      task: 'Put the brain, heart, lungs and stomach in the body. Then tap the heart to make it pump. Each beat pushes blood around the body.',
      todo: ['Drag each organ to its place in the body.', 'Tap the heart 10 times to pump blood all the way round.', 'Press Run, then tap the heart fast to keep up!'],
      nottodo: ['Learn every blood vessel.', 'Count the beats – the counter does it.', 'Get it right first time – you can start again.']
    },
    start: 'Goal 1: where does the heart go?',
    missions: [
      { id: 'organs', short: 'Organs in place', t: 'Put the four organs in place', how: 'Drag the brain, heart, lungs and stomach into the body.' },
      { id: 'pump', short: 'Pump the blood', t: 'Pump blood all the way round', how: 'Tap the heart 10 times.' },
      { id: 'run', short: 'Keep up when running', t: 'Pump fast when running', how: 'Press Run. Tap the heart 12 times before the timer runs out.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A body outline with spaces for organs, four organs to drag, and blood vessels' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }));
      const K = dragKit(svg, api);
      const BX = 470;
      add(S('circle', { cx: BX, cy: 90, r: 58, fill: '#F2C9A0', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: `M${BX - 90} 520V250q0 -90 90 -90q90 0 90 90V520z`, fill: '#F2C9A0', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: `M${BX - 90} 200l-70 180M${BX + 90} 200l70 180`, stroke: '#F2C9A0', 'stroke-width': 30, 'stroke-linecap': 'round' }));
      // blood vessel loop
      const loop = `M${BX + 10} 255C${BX + 120} 250 ${BX + 100} 480 ${BX} 480C${BX - 100} 480 ${BX - 120} 250 ${BX - 10} 255`;
      add(S('path', { d: loop, fill: 'none', stroke: '#E58AA0', 'stroke-width': 8, opacity: .5 }));
      const flow = add(S('path', { d: loop, fill: 'none', stroke: '#E2231A', 'stroke-width': 8, 'stroke-dasharray': '0 2000' }));
      const ORG = [
        { id: 'brain', at: [BX, 80], art: [S('ellipse', { rx: 40, ry: 28, fill: '#F2A7B8', stroke: '#B0475E', 'stroke-width': 2 }), S('path', { d: 'M-24 -6q12 -12 24 0t24 0', fill: 'none', stroke: '#B0475E' })] },
        { id: 'lungs', at: [BX, 230], art: [S('ellipse', { cx: -28, rx: 22, ry: 40, fill: '#F3B8C5', stroke: '#B0475E', 'stroke-width': 2 }), S('ellipse', { cx: 28, rx: 22, ry: 40, fill: '#F3B8C5', stroke: '#B0475E', 'stroke-width': 2 })] },
        { id: 'heart', at: [BX + 4, 258], art: [S('path', { d: 'M0 18l-20 -20q-10 -14 4 -22q10 -4 16 6q6 -10 16 -6q14 8 4 22z', fill: '#E2231A', stroke: '#8C1C14', 'stroke-width': 2 })] },
        { id: 'stomach', at: [BX + 10, 340], art: [S('path', { d: 'M-20 -24q-10 30 10 44q30 10 38 -12q4 -14 -12 -14q-10 6 -14 -4q0 -10 -2 -16z', fill: '#F2C96B', stroke: '#B88A3E', 'stroke-width': 2 })] }
      ];
      ORG.forEach((o, i) => { o.it = K.item(add(S('g', {}, S('rect', { x: -44, y: -40, width: 88, height: 80, fill: '#fff', 'fill-opacity': .01 }), ...o.art)), { label: o.id, kind: 'organ', home: [110 + (i % 2) * 120, 160 + Math.floor(i / 2) * 170] }); o.it.o = o; o.lbl = add(S('text', { x: o.it.home[0], y: o.it.home[1] + 58, 'text-anchor': 'middle', class: 'xp-lbl2' }, o.id)); });
      const st = { placed: 0, beats: 0, run: false, runBeats: 0 };
      const bodyT = K.target(null, [BX - 100, 20, 200, 500], { label: 'the body', accept: it => it.kind === 'organ', at: () => [['the head', 20, 135], ['the chest', 155, 140], ['the tummy', 295, 100], ['the hips', 395, 125]].map(([n, y, h]) => [n, [BX - 100, y, 200, h]]), take: async it => {
        const o = it.o;
        if (Math.hypot(o.at[0] - it.x, o.at[1] - it.y) > 70) return api.slip(o.id === 'brain' ? 'The brain is inside the head.' : o.id === 'heart' ? 'The heart is in the chest, between the lungs.' : o.id === 'lungs' ? 'The lungs are in the chest.' : 'The stomach is below the chest, in the tummy.'), false;
        await K.tween(it, o.at, 200); it.lock = true; o.lbl.remove(); tone('clink'); st.placed++;
        if (o.id === 'heart') svg.append(it.g);
        if (st.placed === 4) api.done('organs', 'All four organs are in place. Now tap the heart to make it pump.');
        return true; } });
      const heart = ORG[2];
      async function beat() {
        if (!api.is('organs')) return api.slip('Put all the organs in place first.');
        tone('drip'); heart.it.g.setAttribute('transform', `translate(${heart.at[0]} ${heart.at[1]}) scale(1.3)`); setTimeout(() => heart.it.g.setAttribute('transform', `translate(${heart.at[0]} ${heart.at[1]})`), 140);
        if (st.run) { st.runBeats++; cnt.textContent = st.runBeats + ' / 12 beats'; return; }
        st.beats = Math.min(10, st.beats + 1); flow.setAttribute('stroke-dasharray', `${st.beats * 75} 2000`); cnt.textContent = st.beats + ' / 10 beats';
        if (st.beats === 10) api.done('pump', 'The blood went all the way round the body and back to the heart. It carries oxygen and food to every part.');
      }
      press(heart.it.g, 'heart', () => { if (heart.it.lock && !api.demoing) beat(); });
      const cnt = add(S('text', { x: 760, y: 200, 'text-anchor': 'middle', style: 'font:800 26px system-ui;fill:#E2231A' }, ''));
      const tm = add(S('text', { x: 760, y: 250, 'text-anchor': 'middle', class: 'xp-lbl2' }, ''));
      sbutton(svg, 680, 300, 160, 'Run!', () => run(), api, { h: 44 });
      async function run(tapper) {
        if (!api.is('pump')) return api.slip('First pump the blood all the way round.'); if (st.run) return;
        st.run = true; st.runBeats = 0; cnt.textContent = '0 / 12 beats'; const T = 8000, t0 = performance.now();
        if (tapper) (async () => { for (let k = 0; k < 12; k++) { await api.wait(api.demoing ? 380 : 50); await beat(); } })();
        while (performance.now() - t0 < T && st.runBeats < 12) { await api.wait(100); tm.textContent = 'Running! ' + Math.ceil((T - (performance.now() - t0)) / 1000) + ' s'; }
        st.run = false; tm.textContent = '';
        if (st.runBeats >= 12) api.done('run', 'When you run, your muscles need more oxygen, so your heart beats faster.');
        else api.slip('The heart could not keep up! Press Run and tap faster.');
      }
      function hint(mid) {
        if (mid === 'organs') { const o = ORG.find(x => !x.it.lock); return { from: [o.it.x, o.it.y], to: o.at, say: `Drag the ${o.id} into the body.` }; }
        if (mid === 'pump') return { from: heart.at, say: 'Tap the heart.' };
        return st.run ? { from: heart.at, say: 'Tap the heart – fast!' } : { from: [760, 322], say: 'Press Run!' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome! Let us look inside the human body.'); await cue(0, 2500);
        await say('Goal one. Drag each organ to its place: the brain in the head, the lungs and heart in the chest, the stomach in the tummy.'); for (const o of ORG) { if (o === ORG[0]) await a.hand([o.it.x, o.it.y], o.at); o.it.place(...o.at); await bodyT.take(o.it); } await cue(1, 600);
        await say('Goal two. Tap the heart to pump. Each beat pushes the blood further round the body.'); await a.hand(heart.at); for (let k = 0; k < 10; k++) { await beat(); await api.wait(250); } await cue(2, 600);
        await say('Goal three. Press Run. Now the heart must beat faster. Tap quickly to keep up!'); await a.hand([760, 322]); await run(true); await cue(3, 1500);
      }
      async function auto() { for (const o of ORG) { o.it.place(...o.at); await bodyT.take(o.it); } for (let k = 0; k < 10; k++) await beat(); await run(true); }   // tests only
      const report = () => ['The brain is in the head; the heart and lungs are in the chest; the stomach is in the tummy.', 'The heart pumps blood all around the body, carrying oxygen and food.', 'When you exercise, your heart beats faster.'];
      return { hint, demo, auto, report };
    }
  });
})();
