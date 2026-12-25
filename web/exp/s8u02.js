/* Stage 8 · Unit 2 · Human body systems – unit experiment: a bell-jar lung model and pulse rate after exercise */
(function () {
  const { tone, sbutton, notebook, press } = CamExp.kit;
  CamExp.add('stage8-unit02', {
    title: 'Breathing and pulse rate',
    aim: 'Use a bell-jar model to see how the diaphragm makes the lungs fill, then measure a pulse rate at rest and after exercise.',
    goal: 'model breathing and measure how exercise changes the pulse rate.',
    video: 'media/xp/s8u02-guide.mp4', poster: 'media/xp/s8u02-guide.jpg',
    brief: {
      task: 'The bell jar is a model of the chest: the balloons are the lungs and the rubber sheet is the diaphragm. Pull the sheet down and push it back to make one breath. Then count a pulse for 10 seconds, at rest and after exercise.',
      todo: ['Drag the rubber sheet handle down, then back up.', 'Press "Count for 10 s" and tap the wrist once for every beat you see.', 'Press "Jog for 1 minute", then count the pulse again.'],
      nottodo: ['Multiply by six – the beats per minute are worked out for you.', 'Count perfectly – being within two beats is fine.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: pull the diaphragm down and watch the lungs.',
    missions: [
      { id: 'breath', short: 'Make a breath', t: 'Breathe in and out with the model', how: 'Drag the handle under the rubber sheet down (breathe in), then back up (breathe out).' },
      { id: 'rest', short: 'Pulse at rest', t: 'Measure the pulse at rest', how: 'Press "Count for 10 s". Tap the wrist every time it pulses.' },
      { id: 'jog', short: 'Pulse after exercise', t: 'Measure the pulse after exercise', how: 'Press "Jog for 1 minute". Then count the pulse again.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A bell jar lung model with a rubber sheet handle, and a person whose wrist pulses, with counting and jogging buttons' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const nb = notebook(api, 'Results', ['When', 'Beats in 10 s', 'Pulse rate']);
      // the bell jar
      const JX = 240, BOT = 400;
      add(S('path', { d: `M${JX - 110} ${BOT}V170q0 -60 70 -66h80q70 6 70 66V${BOT}`, fill: '#EAF4FB', 'fill-opacity': .6, stroke: '#2F3B57', 'stroke-width': 4 }), S('text', { x: JX - 120, y: 150, 'text-anchor': 'end', class: 'xp-sm2' }, 'bell jar = chest'));
      add(S('path', { d: `M${JX} 60V160M${JX} 160L${JX - 40} 210M${JX} 160L${JX + 40} 210`, fill: 'none', stroke: '#8A94A6', 'stroke-width': 8, 'stroke-linecap': 'round' }), S('text', { x: JX + 14, y: 70, class: 'xp-sm2' }, 'windpipe'));
      const lungs = [-1, 1].map(s => add(S('ellipse', { cx: JX + s * 46, cy: 240, rx: 20, ry: 24, fill: '#E58AA0', stroke: '#B0475E', 'stroke-width': 2 })));
      add(S('text', { x: JX - 100, y: 320, class: 'xp-sm2' }, 'balloons = lungs'));
      const sheet = add(S('path', { d: '', fill: '#C98A2A', 'fill-opacity': .35, stroke: '#7A5230', 'stroke-width': 4 }));
      const handle = add(S('g', { class: 'xp-tap', tabindex: 0, role: 'slider', 'aria-label': 'handle of the rubber sheet: arrow down pulls, arrow up pushes', 'aria-valuemin': 0, 'aria-valuemax': 100 }, S('path', { d: 'M0 0v34', stroke: '#2F3B57', 'stroke-width': 4 }), S('circle', { cy: 44, r: 16, fill: '#FFD84D', stroke: '#2F3B57', 'stroke-width': 3 })));
      add(S('text', { x: JX + 120, y: 470, class: 'xp-sm2' }, 'rubber sheet = diaphragm'));
      const arrowTxt = add(S('text', { x: JX, y: 40, 'text-anchor': 'middle', class: 'xp-lbl2' }, ''));
      const st = { pull: 0, down: false, beats: 0, counting: false, taps: 0, rate: api.rnd(66, 78), jogged: false };
      function setPull(p) {
        st.pull = Math.max(0, Math.min(1, p)); const d = st.pull * 60;
        sheet.setAttribute('d', `M${JX - 110} ${BOT}Q${JX} ${BOT + d * 1.6} ${JX + 110} ${BOT}`); handle.setAttribute('transform', `translate(${JX} ${BOT + d * .8})`); handle.setAttribute('aria-valuenow', Math.round(st.pull * 100));
        lungs.forEach(l => { l.setAttribute('rx', 20 + st.pull * 18); l.setAttribute('ry', 24 + st.pull * 22); });
        arrowTxt.textContent = st.pull > .6 ? 'air rushes in ↓' : st.pull < .15 && st.down ? 'air is pushed out ↑' : '';
        if (st.pull > .9) st.down = true;
        if (st.down && st.pull < .1 && !api.is('breath')) { tone('clink'); api.done('breath', 'Pulling the diaphragm down makes the chest bigger, so air rushes into the lungs. Pushing it up squeezes air out.'); }
      }
      setPull(0);
      let drag = null;
      handle.addEventListener('pointerdown', e => { if (api.demoing) return; const pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY; drag = { y: pt.matrixTransform(svg.getScreenCTM().inverse()).y, p: st.pull }; handle.setPointerCapture(e.pointerId); });
      handle.addEventListener('pointermove', e => { if (!drag) return; const pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY; const y = pt.matrixTransform(svg.getScreenCTM().inverse()).y; setPull(drag.p + (y - drag.y) / 48); });
      handle.addEventListener('pointerup', () => { drag = null; });
      handle.addEventListener('keydown', e => { const d = { ArrowDown: .25, ArrowUp: -.25 }[e.key]; if (!d || api.demoing) return; e.preventDefault(); setPull(st.pull + d); });
      // the person and the wrist
      const PX = 690;
      const body = add(S('g', {}, S('circle', { cx: PX, cy: 130, r: 34, fill: '#F2C9A0', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: `M${PX - 46} 330v-120q0 -40 46 -40q46 0 46 40v120z`, fill: '#2363AE', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: `M${PX - 30} 330v110M${PX + 30} 330v110`, stroke: '#2F3B57', 'stroke-width': 18, 'stroke-linecap': 'round' }), S('path', { d: `M${PX + 46} 200l80 60`, stroke: '#F2C9A0', 'stroke-width': 18, 'stroke-linecap': 'round' })));
      const wrist = add(S('g', { transform: `translate(${PX + 126} 260)`, style: 'cursor:pointer' }, S('circle', { r: 34, fill: '#fff', 'fill-opacity': .01 }), S('circle', { class: 'xp-wr', r: 12, fill: '#E2231A', opacity: .25 }), S('text', { y: 40, 'text-anchor': 'middle', class: 'xp-sm2' }, 'wrist – tap each beat')));
      const dot = wrist.querySelector('.xp-wr');
      const tapTxt = add(S('text', { x: PX + 126, y: 350, 'text-anchor': 'middle', class: 'xp-lbl2' }, ''));
      const cntB = sbutton(svg, 560, 470, 160, 'Count for 10 s', () => count(), api, { h: 40 });
      const jogB = sbutton(svg, 740, 470, 180, 'Jog for 1 minute', () => jog(), api, { h: 40 });
      let last = performance.now(), phase = 0, raf = 0, beatsIn = 0;
      function frame(now) {
        const dt = (now - last) / 1000; last = now; phase += dt * st.rate / 60;
        if (phase >= 1) { phase -= 1; if (st.counting) beatsIn++; dot.setAttribute('r', 20); dot.setAttribute('opacity', .9); }
        else { const r = +dot.getAttribute('r'); if (r > 12) dot.setAttribute('r', Math.max(12, r - dt * 40)); dot.setAttribute('opacity', Math.max(.25, +dot.getAttribute('opacity') - dt * 2)); }
        raf = requestAnimationFrame(frame);
      }
      raf = requestAnimationFrame(frame);
      press(wrist, 'wrist: tap each beat', () => { if (!api.demoing) tap(); });
      function tap() { if (!st.counting) return api.slip('Press "Count for 10 s" first, then tap each beat.'); st.taps++; tapTxt.textContent = st.taps + ' beats'; tone('drip'); }
      async function count() {
        if (st.counting) return;
        if (!api.is('breath')) return api.slip('First make one breath with the bell jar model.');
        st.counting = true; st.taps = 0; beatsIn = 0; tapTxt.textContent = '0 beats'; api.say('Counting for 10 seconds – tap the wrist on every beat!');
        const t0 = performance.now(); while (performance.now() - t0 < 10000) { await api.wait(100); cntB.querySelector('text').textContent = 'Counting… ' + Math.ceil(10 - (performance.now() - t0) / 1000) + ' s'; }
        st.counting = false; cntB.querySelector('text').textContent = 'Count for 10 s';
        if (Math.abs(st.taps - beatsIn) > 2) return api.slip(`You tapped ${st.taps} times, but the heart beat ${beatsIn} times. Watch the wrist closely and try again.`);
        const bpm = st.taps * 6, when = st.jogged ? 'after jogging' : 'at rest';
        nb.row(when, [when, st.taps, bpm + ' beats per minute']); tone('clink');
        if (!st.jogged) api.done('rest', `Resting pulse: ${bpm} beats per minute. Now press "Jog for 1 minute".`);
        else api.done('jog', `After exercise: ${bpm} beats per minute. The heart beats faster to carry more oxygen and glucose to the muscles.`);
      }
      async function jog() {
        if (!api.is('rest')) return api.slip('Measure the resting pulse first, so you can compare.');
        if (st.counting) return;
        api.say('Jogging…'); body.classList.add('xp-jog'); await api.wait(api.demoing ? 1500 : 2500); body.classList.remove('xp-jog');
        st.rate = api.rnd(120, 138); st.jogged = true; tone('clink'); api.say('Puff, puff! Look how fast the wrist pulses now. Count again.');
      }
      function hint(mid) {
        if (mid === 'breath') return st.pull < .9 && !st.down ? { from: [JX, BOT + 44], to: [JX, BOT + 100], say: 'Drag the yellow handle down.' } : { from: [JX, BOT + 90], to: [JX, BOT + 40], say: 'Now push the handle back up.' };
        if (mid === 'jog' && !st.jogged) return { from: [830, 490], say: 'Press "Jog for 1 minute".' };
        return st.counting ? { from: [PX + 126, 260], say: 'Tap the wrist every time it pulses.' } : { from: [640, 490], say: 'Press "Count for 10 s".' };
      }
      async function countAuto() { const p = count(); let n = 0; while (st.counting) { if (beatsIn > n) { n = beatsIn; tap(); } await api.wait(30); } await p; }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. The bell jar is a model of your chest. The balloons are the lungs, and the rubber sheet is the diaphragm.'); await cue(0, 5000);
        await say('Goal one. Pull the diaphragm down: the lungs fill with air. Push it up: the air is pushed out.'); await a.hand([JX, BOT + 44], [JX, BOT + 100]); for (let k = 1; k <= 12; k++) { setPull(k / 12); await api.wait(60); } await api.wait(500); for (let k = 11; k >= 0; k--) { setPull(k / 12); await api.wait(60); } await cue(1, 800);
        await say('Goal two. Press Count, and tap the wrist every time it pulses, for ten seconds.'); await a.hand([640, 490]); await a.hand([PX + 126, 260]); await countAuto(); await cue(2, 500);
        await say('Goal three. Press Jog, then count again. The pulse is much faster after exercise.'); await a.hand([830, 490]); await jog(); await cue(3, 1500);
      }
      async function auto() {   // tests only: reach every goal
        setPull(1); setPull(0); await countAuto(); await jog(); await countAuto();
      }
      const report = () => ['Breathing in: the diaphragm moves down, the chest gets bigger and air rushes into the lungs.', 'Your pulse is your heart beating. You counted it for 10 s and multiplied by 6.', 'After exercise the pulse is faster: the heart pumps more blood, carrying more oxygen and glucose to the muscles.'];
      return { hint, demo, auto, report, stop: () => cancelAnimationFrame(raf) };
    }
  });
})();
