/* Stage 9 · Unit 11 · Sound – unit experiment: an oscilloscope, loudness, pitch and interference */
(function () {
  const { tone, sbutton, slider, notebook } = CamExp.kit;
  let AC = null;
  function beep(f, a, dur = .35) { try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); const o = AC.createOscillator(), g = AC.createGain(); o.frequency.value = f; g.gain.setValueAtTime(.04 * a, AC.currentTime); g.gain.exponentialRampToValueAtTime(.0005, AC.currentTime + dur); o.connect(g).connect(AC.destination); o.start(); o.stop(AC.currentTime + dur); } catch (e) { } }
  CamExp.add('stage9-unit11', {
    title: 'Seeing sound',
    aim: 'Use a signal generator and an oscilloscope to see how frequency and amplitude change a sound wave, then make two waves cancel out.',
    goal: 'link frequency to pitch and amplitude to loudness, and see interference.',
    video: 'media/xp/s9u11-guide.mp4', poster: 'media/xp/s9u11-guide.jpg',
    brief: {
      task: 'The signal generator makes a sound in the loudspeaker, and the oscilloscope draws its wave. Frequency (how many waves per second) sets the pitch; amplitude (how tall the wave is) sets the loudness.',
      todo: ['Change frequency and amplitude until your wave matches the dashed orange wave.', 'Make the sound louder without changing its pitch.', 'Turn on a second loudspeaker and shift it until the two waves cancel out.'],
      nottodo: ['Count the waves – the numbers are shown.', 'Turn your own volume up high.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: match the dashed orange wave.',
    missions: [
      { id: 'match', short: 'Match a wave', t: 'Match the target wave', how: 'Use the frequency and amplitude sliders until your blue wave lies on the dashed orange one.' },
      { id: 'loud', short: 'Louder, same pitch', t: 'Make it louder without changing the pitch', how: 'Change only the amplitude: make it the biggest it can be.' },
      { id: 'cancel', short: 'Cancel the sound', t: 'Make two waves cancel out', how: 'Press "Second speaker on", then move the shift slider until the green total wave is flat.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A signal generator with sliders, a loudspeaker and an oscilloscope screen showing sound waves' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const nb = notebook(api, 'Results', ['Setting', 'Frequency', 'Amplitude', 'What I heard']);
      // oscilloscope
      const OX = 360, OY = 60, OW = 560, OH = 280, MID = OY + OH / 2;
      add(S('rect', { x: OX - 14, y: OY - 14, width: OW + 28, height: OH + 28, rx: 14, fill: '#2F3B57' }), S('rect', { x: OX, y: OY, width: OW, height: OH, fill: '#0E2A1E' }));
      for (let k = 1; k < 8; k++) add(S('path', { d: `M${OX + k * OW / 8} ${OY}v${OH}`, stroke: '#1F4D36' }));
      for (let k = 1; k < 6; k++) add(S('path', { d: `M${OX} ${OY + k * OH / 6}h${OW}`, stroke: '#1F4D36' }));
      add(S('text', { x: OX + OW / 2, y: OY + OH + 34, 'text-anchor': 'middle', class: 'xp-sm2' }, 'oscilloscope'));
      const wave = (f, a, ph = 0) => { const pts = []; for (let x = 0; x <= OW; x += 4) pts.push(`${OX + x},${MID - a * 22 * Math.sin(2 * Math.PI * (f / 100) * x / OW + ph)}`); return pts.join(' '); };
      const TF = [300, 400, 500][api.rnd(0, 2)], TA = [2, 3][api.rnd(0, 1)];
      const target = add(S('polyline', { points: wave(TF, TA), fill: 'none', stroke: '#F2A541', 'stroke-width': 3, 'stroke-dasharray': '8 6' }));
      const w1 = add(S('polyline', { fill: 'none', stroke: '#7FC4F2', 'stroke-width': 3 })), w2 = add(S('polyline', { fill: 'none', stroke: '#C79BD0', 'stroke-width': 2, opacity: 0 })), sum = add(S('polyline', { fill: 'none', stroke: '#7CF29C', 'stroke-width': 4, opacity: 0 }));
      // speaker and generator
      add(S('rect', { x: 40, y: 60, width: 130, height: 90, rx: 10, fill: '#5B6577' }), S('text', { x: 105, y: 110, 'text-anchor': 'middle', style: 'font:700 13px system-ui;fill:#fff' }, 'signal generator'), S('path', { d: 'M200 90h30l30 -30v120l-30 -30h-30z', fill: '#2F3B57' }), S('path', { d: 'M180 105H200', stroke: '#2F3B57', 'stroke-width': 3 }));
      const spk2 = add(S('g', { opacity: 0, transform: 'translate(0 40)' }, S('path', { d: 'M200 200h30l30 -30v120l-30 -30h-30z', fill: '#8C4F8A' }), S('text', { x: 230, y: 310, 'text-anchor': 'middle', class: 'xp-sm2' }, 'second speaker')));
      const st = { f: 200, a: 1, two: false, ph: 0 };
      const fS = slider(svg, 40, 380, 260, 100, 800, 100, st.f, v => { st.f = v; draw(); beep(v, st.a); }, api, { title: 'frequency (pitch)', label: 'frequency', unit: ' Hz' });
      const aS = slider(svg, 40, 450, 260, 1, 5, 1, st.a, v => { st.a = v; draw(); beep(st.f, v); }, api, { title: 'amplitude (loudness)', label: 'amplitude' });
      const pS = slider(svg, 380, 450, 260, 0, 180, 30, 0, v => { st.ph = v; draw(); }, api, { title: 'shift the second speaker (degrees)', label: 'shift', unit: '°' });
      sbutton(svg, 700, 430, 200, 'Second speaker on', () => two(), api, { h: 40 });
      let matched = null;
      function draw() {
        w1.setAttribute('points', wave(st.f, st.a)); const ph = st.ph * Math.PI / 180;
        w2.setAttribute('points', wave(st.f, st.a, ph)); w2.setAttribute('opacity', st.two ? .8 : 0);
        sum.setAttribute('opacity', st.two ? 1 : 0); sum.setAttribute('points', wave(st.f, st.a * 2 * Math.abs(Math.cos(ph / 2)), ph / 2));
        if (!api.is('match') && st.f === TF && st.a === TA) { matched = TF; tone('clink'); nb.row('m', ['matched the target', TF + ' Hz', TA, 'a steady note']); api.done('match', 'Matched! Now make it louder without changing the pitch.'); }
        else if (api.is('match') && !api.is('loud') && st.f === matched && st.a === 5) { nb.row('l', ['louder', st.f + ' Hz', 5, 'same pitch, much louder']); api.done('loud', 'Bigger amplitude = louder. Same frequency = same pitch.'); }
        else if (st.two && st.ph === 180 && !api.is('cancel')) { nb.row('c', ['two speakers, 180° shift', st.f + ' Hz', 'total 0', 'almost silence']); api.done('cancel', 'The peaks of one wave meet the troughs of the other: destructive interference. The sound cancels.'); }
      }
      draw();
      function two() { if (!api.is('loud')) return api.slip('First match the wave and make it louder.'); st.two = true; spk2.setAttribute('opacity', 1); tone('clink'); draw(); api.say('Two speakers in step: the waves add up to a bigger wave. Now shift the second one.'); }
      function hint(mid) {
        if (mid === 'match') return st.f !== TF ? { from: fS.knobXY(), to: fS.xyOf(TF), say: `Make the frequency ${TF} Hz.` } : { from: aS.knobXY(), to: aS.xyOf(TA), say: 'Now match the height: change the amplitude.' };
        if (mid === 'loud') return st.f !== matched ? { from: fS.knobXY(), to: fS.xyOf(matched), say: `Keep the frequency at ${matched} Hz.` } : { from: aS.knobXY(), to: aS.xyOf(5), say: 'Change only the amplitude.' };
        return !st.two ? { from: [800, 450], say: 'Press "Second speaker on".' } : { from: pS.knobXY(), to: pS.xyOf(180), say: 'Shift the second speaker to 180°.' };
      }
      async function glide(sl, to) { const a = sl.value, n = Math.max(1, Math.abs(to - a) / (sl === pS ? 30 : sl === fS ? 100 : 1)); for (let k = 1; k <= n; k++) { sl.set(a + (to - a) * k / n); await api.wait(220); } }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. The oscilloscope lets you see sound. More waves on the screen means a higher pitch. Taller waves mean a louder sound.'); await cue(0, 5000);
        await say('Goal one. Change the frequency and the amplitude until your blue wave matches the dashed orange wave.'); await a.hand(fS.knobXY(), fS.xyOf(TF)); await glide(fS, TF); await glide(aS, TA); await cue(1, 600);
        await say('Goal two. Make it louder without changing the pitch: change only the amplitude.'); await a.hand(aS.knobXY(), aS.xyOf(5)); await glide(aS, 5); await cue(2, 600);
        await say('Goal three. Switch on a second speaker, and shift it until the peaks meet the troughs. The waves cancel out.'); await a.hand([800, 450]); two(); await a.hand(pS.knobXY(), pS.xyOf(180)); await glide(pS, 180); await cue(3, 1500);
      }
      async function auto() { fS.set(TF); aS.set(TA); aS.set(5); two(); pS.set(180); }   // tests only
      const report = () => ['Higher frequency (more waves per second) = higher pitch.', 'Bigger amplitude (taller waves) = louder sound. Changing loudness did not change the pitch.', 'When two waves are half a wave out of step, peaks meet troughs and they cancel: destructive interference.'];
      return { hint, demo, auto, report };
    }
  });
})();
