/* Stage 8 · Unit 11 · Magnetism – unit experiment: how turns and current change the strength of an electromagnet */
(function () {
  const { tone, sbutton, slider, notebook } = CamExp.kit;
  CamExp.add('stage8-unit11', {
    title: 'Make a stronger electromagnet',
    aim: 'Build an electromagnet from a coil of wire around an iron nail, and find out how the number of turns and the current change how many paperclips it picks up.',
    goal: 'investigate how turns and current change the strength of an electromagnet.',
    video: 'media/xp/s8u11-guide.mp4', poster: 'media/xp/s8u11-guide.jpg',
    brief: {
      task: 'The strength of the electromagnet is measured by how many paperclips it lifts. Change one thing at a time: first the number of turns (keep the current the same), then the current (keep the turns the same).',
      todo: ['Set the turns and the current, then press Switch on.', 'Test three different numbers of turns with the same current.', 'Test three different currents with the same number of turns.'],
      nottodo: ['Count the paperclips – the counter does it.', 'Leave the switch on for long – the wire gets hot (it switches off by itself).', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: press Switch on and watch the paperclips.',
    missions: [
      { id: 'on', short: 'Lift paperclips', t: 'Switch on the electromagnet', how: 'Press Switch on. Count how many paperclips it lifts.' },
      { id: 'turns', short: 'Change the turns', t: 'Test three numbers of turns, same current', how: 'Keep the current the same. Change the turns slider and switch on again, three times.' },
      { id: 'amps', short: 'Change the current', t: 'Test three currents, same turns', how: 'Keep the turns the same. Change the current slider and switch on again, three times.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'An iron nail with a coil of wire, a power pack, sliders for turns and current, a switch and a pile of paperclips' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const nb = notebook(api, 'Results', ['Turns', 'Current (A)', 'Paperclips lifted']);
      const NX = 560, NT = 110, NB = 330;
      add(S('path', { d: `M760 520V70H${NX}v${NT - 70}`, fill: 'none', stroke: '#5B6577', 'stroke-width': 10 }), S('rect', { x: 720, y: 508, width: 120, height: 14, fill: '#5B6577' }));
      add(S('path', { d: `M${NX - 7} ${NT}h14v${NB - NT - 10}l-7 14l-7 -14z`, fill: '#8A94A6', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: NX + 24, y: NB + 4, class: 'xp-sm2' }, 'iron nail'));
      const coil = add(S('g'));
      add(S('rect', { x: 150, y: 140, width: 150, height: 90, rx: 10, fill: '#2F3B57' }), S('text', { x: 225, y: 175, 'text-anchor': 'middle', style: 'font:700 14px system-ui;fill:#fff' }, 'power pack'));
      const ammT = add(S('text', { x: 225, y: 210, 'text-anchor': 'middle', style: 'font:700 16px monospace;fill:#7CF29C' }, '0.0 A'));
      add(S('path', { d: `M300 170H${NX - 30}V144H${NX - 16}M300 200H${NX - 40}V296H${NX - 16}`, fill: 'none', stroke: '#C0392B', 'stroke-width': 3 }));
      const st = { turns: 20, amps: 1, on: false, runs: [] };
      function drawCoil() { coil.innerHTML = ''; const n = st.turns / 5, top = 140, h = 160; for (let k = 0; k < n; k++) { const y = top + k * h / n; coil.append(S('ellipse', { cx: NX, cy: y + 4, rx: 16, ry: 4, fill: 'none', stroke: '#C0392B', 'stroke-width': 3 })); } }
      drawCoil();
      // paperclips
      const clips = Array.from({ length: 32 }, (_, k) => { const x = NX - 110 + (k * 37) % 220, y = 470 + (k * 13) % 34; const g = add(S('g', { transform: `translate(${x} ${y}) rotate(${(k * 47) % 180})` }, S('rect', { x: -10, y: -4, width: 20, height: 8, rx: 4, fill: 'none', stroke: '#5B6577', 'stroke-width': 2 }))); return { g, x, y, r: (k * 47) % 180 }; });
      const cnt = add(S('text', { x: NX + 150, y: 430, 'text-anchor': 'middle', style: 'font:800 28px system-ui;fill:#2F3B57' }, ''));
      const tS = slider(svg, 40, 330, 220, 10, 50, 10, st.turns, v => { if (st.on) return tS.set(st.turns, true); st.turns = v; drawCoil(); }, api, { title: 'turns of wire', label: 'turns' });
      const aS = slider(svg, 40, 410, 220, .5, 1.5, .5, st.amps, v => { if (st.on) return aS.set(st.amps, true); st.amps = v; }, api, { title: 'current', label: 'current', unit: ' A' });
      sbutton(svg, 40, 460, 160, 'Switch on', () => run(), api, { h: 40 });
      const lift = () => Math.min(30, Math.round(st.turns * st.amps / 2.5));
      async function run() {
        if (st.on) return; st.on = true; ammT.textContent = st.amps.toFixed(1) + ' A'; tone('clink');
        const n = lift(), sp = api.demoing ? 30 : 60;
        for (let k = 0; k < n; k++) { const c = clips[k], tx = NX + ((k % 2) ? 6 : -6), ty = NB + 10 + k * 5; c.g.setAttribute('transform', `translate(${tx} ${Math.min(ty, 465)}) rotate(90)`); cnt.textContent = (k + 1) + ' clips'; tone('drip'); await api.wait(sp); }
        st.runs.push({ t: st.turns, a: st.amps, n }); nb.row(st.turns + '/' + st.amps, [st.turns, st.amps.toFixed(1), n]);
        api.say(`${st.turns} turns, ${st.amps} A: it lifted ${n} paperclips.`, 'ok'); api.done('on', 'Now change one thing at a time.');
        const by = (key, other) => { const g = {}; st.runs.forEach(r => { (g[r[other]] = g[r[other]] || new Set()).add(r[key]); }); return Object.values(g).some(s => s.size >= 3); };
        if (by('t', 'a')) api.done('turns', 'More turns of wire make a stronger electromagnet.');
        if (by('a', 't')) api.done('amps', 'A bigger current makes a stronger electromagnet.');
        await api.wait(api.demoing ? 600 : 1200);
        ammT.textContent = '0.0 A'; clips.forEach(c => c.g.setAttribute('transform', `translate(${c.x} ${c.y}) rotate(${c.r})`)); cnt.textContent = ''; tone('drip'); st.on = false;
      }
      function hint(mid) {
        if (mid === 'on') return { from: [120, 480], say: 'Press Switch on.' };
        if (mid === 'turns') { const done = new Set(st.runs.filter(r => r.a === st.amps).map(r => r.t)); const t = [10, 30, 50, 20, 40].find(v => !done.has(v)); return st.turns === t || !done.has(st.turns) ? { from: [120, 480], say: 'Press Switch on.' } : { from: tS.knobXY(), to: tS.xyOf(t), say: `Keep the current at ${st.amps} A. Change the turns to ${t}.` }; }
        const done = new Set(st.runs.filter(r => r.t === st.turns).map(r => r.a)); const a = [.5, 1, 1.5].find(v => !done.has(v)); return !done.has(st.amps) ? { from: [120, 480], say: 'Press Switch on.' } : { from: aS.knobXY(), to: aS.xyOf(a), say: `Keep the turns at ${st.turns}. Change the current to ${a} A.` };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. A coil of wire around an iron nail becomes a magnet when a current flows. How can you make it stronger?'); await cue(0, 4500);
        await say('Goal one. Press Switch on, and count how many paperclips it lifts.'); await a.hand([120, 480]); await run(); await cue(1, 600);
        await say('Goal two. Keep the current the same, and change the number of turns. More turns, more paperclips.'); await a.hand(tS.knobXY(), tS.xyOf(50)); tS.set(50); drawCoil(); await run(); await cue(2, 600);
        await say('Goal three. Keep the turns the same, and change the current. Change only one thing at a time, so the test is fair.'); await a.hand(aS.knobXY(), aS.xyOf(1.5)); await cue(3, 1500);
      }
      async function auto() {   // tests only: reach every goal
        for (const t of [10, 30, 50]) { tS.set(t); await run(); }
        for (const x of [.5, 1.5]) { aS.set(x); await run(); }
      }
      const report = () => ['More turns of wire gave a stronger electromagnet.', 'A bigger current gave a stronger electromagnet.', 'You changed only one variable at a time and kept the other the same – a fair test. Turning the current off makes the magnetism disappear.'];
      return { hint, demo, auto, report };
    }
  });
})();
