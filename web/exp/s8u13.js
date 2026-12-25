/* Stage 8 · Unit 13 · Weather and climate – unit experiment: a greenhouse-effect model, then real climate data */
(function () {
  const { tone, dragKit, sbutton, slider, thermometer, graph, notebook } = CamExp.kit;
  CamExp.add('stage8-unit13', {
    title: 'A greenhouse in a jar',
    aim: 'Compare two jars under a lamp – one with normal air and one with extra carbon dioxide – then look at real data for carbon dioxide and global temperature.',
    goal: 'model the greenhouse effect and link carbon dioxide to climate change.',
    video: 'media/xp/s8u13-guide.mp4', poster: 'media/xp/s8u13-guide.jpg',
    brief: {
      task: 'The lamp is the Sun. Jar A has normal air; give jar B extra carbon dioxide. Put both jars the same distance from the lamp, warm them for 20 minutes and compare. Then plot what has happened to Earth since 1880.',
      todo: ['Put both jars on the two marks, and add carbon dioxide to ONE jar.', 'Switch on the lamp and move the minutes slider to 20.', 'Move the years slider from 1880 to 2020.'],
      nottodo: ['Read the thermometers – the readings are shown.', 'Draw the graphs – they plot themselves.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: set up a fair test.',
    missions: [
      { id: 'setup', short: 'Set up a fair test', t: 'Set up a fair test', how: 'Drag both jars onto the marks (the same distance from the lamp). Drag the carbon dioxide onto one jar.' },
      { id: 'warm', short: 'Warm the jars', t: 'Warm the jars for 20 minutes', how: 'Press Lamp on, then drag the minutes slider to 20.' },
      { id: 'data', short: 'Look at real data', t: 'Plot real climate data from 1880 to 2020', how: 'Drag the years slider all the way to 2020 and compare the two graphs.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A lamp over two marks, two jars with thermometers, a carbon dioxide tube, and two graphs of real climate data' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Jar', 'Start', 'After 20 minutes']);
      const LX = 330;
      const glow = add(S('path', { d: `M${LX - 20} 110L${LX - 230} 470H${LX + 230}L${LX + 20} 110z`, fill: '#FFE14D', opacity: 0 }));
      add(S('path', { d: `M${LX} 20v40`, stroke: '#2F3B57', 'stroke-width': 4 }), S('path', { d: `M${LX - 50} 110q50 -60 100 0z`, fill: '#5B6577', stroke: '#2F3B57', 'stroke-width': 2 }));
      const bulb = add(S('circle', { cx: LX, cy: 112, r: 14, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 }));
      const MARK = [LX - 120, LX + 120];
      MARK.forEach(x => add(S('path', { d: `M${x - 50} 482h100`, stroke: '#E2231A', 'stroke-width': 4, 'stroke-dasharray': '8 5' })));
      add(S('text', { x: LX, y: 506, 'text-anchor': 'middle', class: 'xp-sm2' }, 'marks: the same distance from the lamp'));
      const st = { co2: null, lamp: false, min: 0 };
      const J = ['A', 'B'].map((n, i) => {
        const fill = S('path', { d: 'M-40 -10v-120q0 -14 14 -14h52q14 0 14 14v120z', fill: '#DDEFFA', opacity: .5 });
        const tag = S('text', { y: -90, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, '');
        const g = add(S('g', {}, fill, S('path', { d: 'M-40 -10v-120q0 -14 14 -14h52q14 0 14 14v120z', fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }), S('rect', { x: -44, y: -152, width: 88, height: 12, rx: 3, fill: '#8A94A6' }), S('text', { y: 14, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'jar ' + n), tag));
        const it = K.item(g, { label: 'jar ' + n, kind: 'jar', home: [[60, 330], [60, 500]][i] });
        it.n = n; it.fill = fill; it.tag = tag; it.on = null; it.T = 20; return it;
      });
      const TH = J.map((j, i) => { const t = thermometer(svg, 545 + i * 100, 130, 150, 15, 35); t.set(20); add(S('text', { x: 545 + i * 100, y: 312, 'text-anchor': 'middle', class: 'xp-sm2' }, 'jar ' + j.n)); return t; });
      const co2 = K.item(add(S('g', {}, S('rect', { x: -14, y: -46, width: 28, height: 70, rx: 10, fill: '#9AA6B8', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: -8, 'text-anchor': 'middle', style: 'font:800 12px system-ui;fill:#fff' }, 'CO₂'))), { label: 'carbon dioxide', kind: 'co2', home: [180, 250] });
      add(S('text', { x: 180, y: 300, 'text-anchor': 'middle', class: 'xp-sm2' }, 'carbon dioxide'));
      const rows = () => J.forEach(j => nb.row(j.n, ['jar ' + j.n + (st.co2 === j ? ' (extra CO₂)' : ' (normal air)'), '20 °C', st.min >= 20 ? j.T.toFixed(1) + ' °C' : null]));
      rows();
      const markT = MARK.map(x => K.target(null, [x - 70, 300, 140, 200], { label: x < LX ? 'the left mark' : 'the right mark', accept: it => it.kind === 'jar' || it.kind === 'co2', take: async it => {
        if (st.lamp) return api.slip('The test has started – leave the jars where they are.'), false;
        if (it.kind === 'co2') {
          const j = J.find(j => j.on === x); if (!j) return api.slip('Put a jar on the mark first.'), false;
          if (st.co2) return api.slip('Only ONE jar gets extra carbon dioxide – the other one is the control.'), false;
          st.co2 = j; j.fill.setAttribute('fill', '#C9D3E0'); j.fill.setAttribute('opacity', .8); j.tag.textContent = 'extra CO₂'; tone('pour'); rows(); check(); return false;
        }
        if (J.some(j => j !== it && j.on === x)) return api.slip('That mark already has a jar.'), false;
        it.on = x; await K.tween(it, [x, 480], 200); tone('clink'); check(); return true; } }));
      J.forEach(j => { j.pick = () => { if (st.lamp) return false; j.on = null; }; });
      function check() { if (!api.is('setup') && J.every(j => j.on) && st.co2) api.done('setup', 'Fair test: same lamp, same distance, same jars. Only the gas is different.'); else if (J.every(j => j.on) && !st.co2) api.say('Both jars are in place. Now give ONE of them extra carbon dioxide.'); }
      sbutton(svg, 520, 30, 130, 'Lamp on', () => lampOn(), api, { h: 36 });
      function lampOn() { if (!api.is('setup')) return api.slip('Set up the fair test first.'); st.lamp = true; glow.setAttribute('opacity', .25); bulb.setAttribute('fill', '#FFE14D'); tone('clink'); api.say('The lamp is on. Now move the minutes slider.'); }
      const mS = slider(svg, 500, 400, 130, 0, 20, 5, 0, v => { if (!st.lamp) { mS.set(0, true); return api.slip('Switch the lamp on first.'); } st.min = v; J.forEach((j, i) => { j.T = 20 + v * (st.co2 === j ? .45 : .3); TH[i].set(j.T); }); rows(); if (v >= 20) api.done('warm', `The jar with extra carbon dioxide warmed up more: ${st.co2.T.toFixed(1)} °C compared with ${J.find(j => j !== st.co2).T.toFixed(1)} °C.`); }, api, { title: 'minutes under the lamp', label: 'minutes', unit: ' min' });
      // real data (approximate global values)
      const YRS = [[1880, 291, -.2], [1900, 296, -.1], [1920, 303, -.25], [1940, 311, .05], [1960, 317, 0], [1980, 339, .25], [2000, 369, .45], [2020, 414, 1.0]];
      const g1 = graph(svg, 750, 40, 180, 170, [1880, 2020], [280, 420], { xl: 'year', yl: 'CO₂ (ppm)' }), g2 = graph(svg, 750, 290, 180, 170, [1880, 2020], [-.5, 1.5], { xl: 'year', yl: 'temperature change (°C)' });
      let shown = 0;
      const yS = slider(svg, 600, 550, 230, 1880, 2020, 20, 1880, v => { if (!api.is('warm')) { yS.set(1880, true); return api.slip('Finish the jar experiment first.'); } while (shown < YRS.length && YRS[shown][0] <= v) { const [y, c, t] = YRS[shown++]; g1.add(y, c); g2.add(y, t); tone('drip'); } if (v >= 2020) api.done('data', 'Since 1880, carbon dioxide in the air has gone up by over 40%, and Earth has warmed by about 1 °C – like your jar.'); }, api, { title: 'years', label: 'year' });
      function hint(mid) {
        if (mid === 'setup') { const j = J.find(j => !j.on); if (j) { const x = MARK.find(m => !J.some(k => k.on === m)); return { from: [j.x, j.y - 60], to: [x, 420], say: `Drag jar ${j.n} onto the red mark.` }; } return { from: [co2.x, co2.y], to: [J[1].on, 400], say: 'Drag the carbon dioxide onto one jar.' }; }
        if (mid === 'warm') return !st.lamp ? { from: [585, 48], say: 'Press Lamp on.' } : { from: mS.knobXY(), to: mS.xyOf(20), say: 'Drag the minutes slider to 20.' };
        return { from: yS.knobXY(), to: yS.xyOf(2020), say: 'Drag the years slider to 2020.' };
      }
      async function glide(sl, a, b, step, ms) { for (let v = a; v <= b; v += step) { sl.set(v); await api.wait(ms); } }
      async function setup(hand) { for (const [i, j] of J.entries()) { if (hand) await hand([j.x, j.y - 60], [MARK[i], 420]); j.place(MARK[i], 400); await markT[i].take(j); } if (hand) await hand([co2.x, co2.y], [MARK[1], 400]); co2.place(MARK[1], 400); await markT[1].take(co2); co2.back(); }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Can carbon dioxide trap heat, like a greenhouse? You will test it with two jars and a lamp.'); await cue(0, 4000);
        await say('Goal one. Put both jars on the marks, the same distance from the lamp. Give only one jar extra carbon dioxide.'); await setup(a.hand); await cue(1, 600);
        await say('Goal two. Switch on the lamp and let twenty minutes pass. The jar with extra carbon dioxide gets warmer.'); await a.hand([585, 48]); lampOn(); await a.hand(mS.knobXY(), mS.xyOf(20)); await glide(mS, 5, 20, 5, 450); await cue(2, 800);
        await say('Goal three. Now look at real data. Move the years slider to twenty twenty, and compare carbon dioxide with global temperature.'); await a.hand(yS.knobXY(), yS.xyOf(2020)); await glide(yS, 1900, 2020, 20, 300); await cue(3, 2000);
      }
      async function auto() {   // tests only: reach every goal
        await setup(); lampOn(); mS.set(20); yS.set(2020);
      }
      const report = () => [`Jar with extra carbon dioxide: ${st.co2 ? st.co2.T.toFixed(1) : '?'} °C. Normal air: ${(20 + 6).toFixed(1)} °C.`, 'Carbon dioxide is a greenhouse gas: it traps thermal energy, so the jar warmed more.', 'Real data show carbon dioxide and global temperature both rising since 1880 – evidence for climate change.'];
      return { hint, demo, auto, report };
    }
  });
})();
