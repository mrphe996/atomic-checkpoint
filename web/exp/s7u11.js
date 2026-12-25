/* Stage 7 · Unit 11 · Energy – unit experiment: bouncing ball heights and the pitch of a twanged ruler */
(function () {
  const { tone, dragKit, sbutton, slider, notebook, press } = CamExp.kit;
  let AC = null;
  function note(f, dur = .9) {   // a plucked note at f Hz
    try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); const o = AC.createOscillator(), g = AC.createGain(); o.type = 'triangle'; o.frequency.value = f; g.gain.setValueAtTime(.25, AC.currentTime); g.gain.exponentialRampToValueAtTime(.001, AC.currentTime + dur); o.connect(g).connect(AC.destination); o.start(); o.stop(AC.currentTime + dur); } catch (e) { }
  }
  CamExp.add('stage7-unit11', {
    title: 'Bounces and twangs',
    aim: 'Drop a ball from different heights and measure how high it bounces, then twang a ruler to find out how its length changes the pitch.',
    goal: 'measure energy lost in a bounce and change the pitch of a sound.',
    video: 'media/xp/s7u11-guide.mp4', poster: 'media/xp/s7u11-guide.jpg',
    brief: {
      task: 'A falling ball changes gravitational potential energy into kinetic energy. When it bounces, some energy is transferred to the surroundings as heat and sound, so it never bounces back as high. Measure this. Then twang a ruler over the edge of a table and listen.',
      todo: ['Set a drop height, press Drop, then drag the arrow to the bottom of the ball at the top of its bounce.', 'Do this for three different drop heights.', 'Change how far the ruler sticks out, tap it to twang it, and make both a high note and a low note.'],
      nottodo: ['Catch the ball – a faint ball shows the top of the bounce.', 'Work out the percentages – they are worked out for you.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: press Drop and watch the bounce.',
    missions: [
      { id: 'bounce', short: 'Measure a bounce', t: 'Measure the height of a bounce', how: 'Press Drop. Drag the red arrow to the bottom of the faint ball at the top of the bounce.' },
      { id: 'heights', short: 'Try three heights', t: 'Measure bounces from three drop heights', how: 'Change the drop height, press Drop, and measure the bounce again. Do three different heights.' },
      { id: 'pitch', short: 'Change the pitch', t: 'Make a high note and a low note', how: 'Use the slider to change how far the ruler sticks out. Tap the ruler to twang it. Make a high note (short) and a low note (long).' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A metre rule with a ball to drop and a measuring arrow, and a ruler over the edge of a table to twang' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const nb = notebook(api, 'Results', ['Test', 'Measured', 'Notes']);
      const e = api.rnd(64, 74) / 100, Y0 = 500, PX = 2, BX = 210, R = 14;
      const st = { h: 100, ball: null, hb: null, rows: {}, busy: false, high: false, low: false };
      // the metre rule (0–200 cm)
      add(S('rect', { x: 120, y: Y0 - 200 * PX - 6, width: 44, height: 200 * PX + 6, fill: '#FFE9A8', stroke: '#2F3B57', 'stroke-width': 2 }));
      for (let c = 0; c <= 200; c += 5) { const y = Y0 - c * PX, big = c % 20 === 0; add(S('path', { d: `M164 ${y}h${big ? -16 : -8}`, stroke: '#2F3B57', 'stroke-width': big ? 2 : 1 })); if (big) add(S('text', { x: 142, y: y + 4, 'text-anchor': 'end', class: 'xp-sm2' }, String(c))); }
      add(S('text', { x: 142, y: Y0 - 200 * PX - 14, 'text-anchor': 'middle', class: 'xp-sm2' }, 'cm'), S('path', { d: `M60 ${Y0}h320`, stroke: '#2F3B57', 'stroke-width': 4 }));
      const ghost = add(S('g', { opacity: 0 }, S('circle', { cx: BX, cy: 0, r: R, fill: '#F28C28', opacity: .35, stroke: '#F28C28', 'stroke-dasharray': '4 3' }), S('path', { d: `M164 ${R}H${BX}`, stroke: '#F28C28', 'stroke-dasharray': '4 4' })));
      const ball = add(S('circle', { cx: BX, cy: Y0 - st.h * PX - R, r: R, fill: '#F28C28', stroke: '#2F3B57', 'stroke-width': 2 }));
      const hS = slider(svg, 40, 560, 200, 40, 200, 10, 100, v => { if (st.busy) return hS.set(st.h, true); st.h = v; ball.setAttribute('cy', Y0 - v * PX - R); ghost.setAttribute('opacity', 0); st.hb = null; }, api, { title: 'drop height', label: 'drop height', unit: ' cm' });
      const dropB = sbutton(svg, 330, 538, 100, 'Drop', () => drop(), api, { h: 40 });
      async function drop() {
        if (st.busy) return; st.busy = true; ghost.setAttribute('opacity', 0); st.hb = Math.round(st.h * e); tone('clink');
        const fall = (h0, h1, ms) => new Promise(res => { const t0 = performance.now(); const f = t => { const k = Math.min(1, (t - t0) / ms); ball.setAttribute('cy', Y0 - R - (h0 + (h1 - h0) * (h1 > h0 ? 1 - (1 - k) * (1 - k) : k * k)) * PX); if (k < 1) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); });
        const T = h => 120 + Math.sqrt(h) * 55;
        await fall(st.h, 0, T(st.h)); tone('drip'); await fall(0, st.hb, T(st.hb));
        ghost.setAttribute('transform', `translate(0 ${Y0 - st.hb * PX - R})`); ghost.setAttribute('opacity', 1);
        let h = st.hb; while (h > 3) { await fall(h, 0, T(h)); tone('drip'); h = Math.round(h * e); await fall(0, h, T(h)); } await fall(h, 0, T(h));
        st.busy = false; api.say('The faint ball shows the top of the first bounce. Drag the arrow to its bottom edge.');
      }
      const arrow = K.item(add(S('g', {}, S('path', { d: 'M0 0l18 -10v20z', fill: '#E2231A', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M18 0h40', stroke: '#E2231A', 'stroke-width': 5 }))), { label: 'measuring arrow', kind: 'arrow', home: [400, 470] });
      add(S('text', { x: 430, y: 496, 'text-anchor': 'middle', class: 'xp-sm2' }, 'arrow'));
      const measT = K.target(null, [100, 60, 260, 450], { label: 'the metre rule', accept: it => it.kind === 'arrow', take: async it => {
        if (st.hb == null || st.busy) return api.slip('Drop the ball first, and wait for it to stop.'), false;
        const cm = (Y0 - it.y) / PX;
        if (Math.abs(cm - st.hb) > K.near(6) / PX) return api.slip(cm > st.hb ? 'Too high – put the arrow level with the BOTTOM of the faint ball.' : 'Too low – put the arrow level with the bottom of the faint ball.'), false;
        await K.tween(it, [166, Y0 - st.hb * PX], 150); tone('clink');
        st.rows[st.h] = st.hb; nb.row(st.h, ['Dropped from ' + st.h + ' cm', 'bounced ' + st.hb + ' cm', 'kept ' + Math.round(100 * st.hb / st.h) + '% of its height']);
        api.say(`Dropped from ${st.h} cm, it bounced to ${st.hb} cm. It kept about ${Math.round(100 * st.hb / st.h)}% of its energy.`);
        api.done('bounce', 'Change the drop height and try again.');
        if (Object.keys(st.rows).length >= 3) api.done('heights', 'The higher the drop, the higher the bounce – but it always loses about the same fraction of its energy.');
        setTimeout(() => it.back(), 900); return false;
      } });
      // the ruler over the edge of a table
      const EX = 700, RY = 300;
      add(S('rect', { x: 480, y: RY + 8, width: EX - 480, height: 212, fill: '#C9A26B', stroke: '#7A5230', 'stroke-width': 2 }), S('rect', { x: 600, y: RY - 22, width: 40, height: 22, rx: 4, fill: '#5B6577' }), S('text', { x: 620, y: RY - 30, 'text-anchor': 'middle', class: 'xp-sm2' }, 'hand holds it here'));
      const rulerG = add(S('g', {}, S('rect', { x: 560, y: RY - 22, width: 370, height: 52, fill: '#fff', 'fill-opacity': 0 })));   // the ruler is thin: room for a finger
      const rul = S('rect', { x: 0, y: RY, width: 0, height: 8, fill: '#FFE9A8', stroke: '#2F3B57', 'stroke-width': 2 }); rulerG.append(rul);
      const tip = S('path', { d: '', fill: 'none', stroke: '#2F3B57', 'stroke-width': 2, opacity: .5 }); rulerG.append(tip);
      const wave = add(S('path', { d: '', fill: 'none', stroke: '#2363AE', 'stroke-width': 3 }));
      const fTxt = add(S('text', { x: 820, y: 244, 'text-anchor': 'middle', class: 'xp-lbl2' }, ''));
      add(S('rect', { x: 700, y: 120, width: 240, height: 100, rx: 10, fill: 'none', stroke: '#C9D3E0' }), S('text', { x: 820, y: 112, 'text-anchor': 'middle', class: 'xp-sm2' }, 'sound wave'));
      const freq = L => Math.round(9000 / (L * L) * 10);   // shorter overhang → higher frequency
      let L = 20;
      const drawRuler = () => { rul.setAttribute('x', 560); rul.setAttribute('width', EX - 560 + L * 6); };
      drawRuler();
      const lS = slider(svg, 520, 560, 260, 8, 36, 2, L, v => { L = v; drawRuler(); }, api, { title: 'how far the ruler sticks out', label: 'overhang', unit: ' cm' });
      async function twang() {
        const f = freq(L); note(f); fTxt.textContent = f + ' Hz – ' + (L <= 12 ? 'high note' : L >= 28 ? 'low note' : 'middle note');
        const cyc = Math.max(2, Math.min(14, f / 25)); wave.setAttribute('d', 'M700 170' + Array.from({ length: 120 }, (_, k) => `L${700 + k * 2} ${170 + Math.sin(k / 120 * cyc * 2 * Math.PI) * 30}`).join(''));
        const x0 = EX + L * 6, t0 = performance.now();
        await new Promise(res => { const fr = t => { const s = (t - t0) / 1000, a = 26 * Math.exp(-s * 4) * Math.sin(s * f / 8); tip.setAttribute('d', `M${EX} ${RY + 4}Q${(EX + x0) / 2} ${RY + 4 + a / 3} ${x0} ${RY + 4 + a}`); rul.setAttribute('opacity', s < .9 ? .25 : 1); if (s < .9) requestAnimationFrame(fr); else { tip.setAttribute('d', ''); res(); } }; requestAnimationFrame(fr); });
        if (L <= 12) st.high = true; if (L >= 28) st.low = true;
        nb.row('p' + L, ['Ruler ' + L + ' cm out', f + ' Hz', L <= 12 ? 'high' : L >= 28 ? 'low' : 'middle']);
        api.say(`${L} cm sticking out: ${f} Hz. ${L <= 12 ? 'A short ruler vibrates fast – a high pitch.' : L >= 28 ? 'A long ruler vibrates slowly – a low pitch.' : 'Try it shorter, or longer.'}`);
        if (st.high && st.low) api.done('pitch', 'Shorter ruler, faster vibrations, higher pitch. Longer ruler, slower vibrations, lower pitch.');
      }
      press(rulerG, 'ruler: twang it', () => { if (!api.demoing) twang(); });
      function hint(mid) {
        if (mid === 'pitch') { const want = st.high ? 32 : 10; return L === want || (st.high ? L >= 28 : L <= 12) ? { from: [EX + L * 6 - 10, RY + 4], say: 'Tap the ruler to twang it.' } : { from: lS.knobXY(), to: lS.xyOf(want), say: `Move the slider to ${want} cm, then tap the ruler.` }; }
        if (st.hb == null) return mid === 'heights' && st.rows[st.h] != null ? { from: hS.knobXY(), to: hS.xyOf(st.h === 200 ? 60 : st.h + 40), say: 'Choose a new drop height.' } : { from: [380, 558], say: 'Press Drop.' };
        if (mid === 'heights' && st.rows[st.h] != null) return { from: hS.knobXY(), to: hS.xyOf(st.h === 200 ? 60 : Math.min(200, st.h + 40)), say: 'Choose a new drop height, then press Drop.' };
        return { from: [arrow.x + 20, arrow.y], to: [180, Y0 - st.hb * PX], say: 'Drag the arrow to the bottom of the faint ball.' };
      }
      const untilStill = async () => { while (st.busy) await api.wait(60); };
      const measure = async hand => { if (hand) await hand([arrow.x + 20, arrow.y], [180, Y0 - st.hb * PX]); arrow.place(166, Y0 - st.hb * PX); await measT.take(arrow); };
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. A bouncing ball and a twanging ruler: both show energy being transferred.'); await cue(0, 3500);
        await say('Goal one. Press Drop. The faint ball shows the top of the first bounce. Drag the arrow to its bottom edge, and read the height.'); await a.hand([380, 558]); drop(); await untilStill(); await measure(a.hand); await cue(1, 600);
        await say('Goal two. Try other drop heights. The ball never bounces as high as it was dropped – some energy goes to heat and sound.'); await a.hand(hS.knobXY(), hS.xyOf(160)); hS.set(160); drop(); await untilStill(); await measure(); await cue(2, 600);
        await say('Goal three. Change how far the ruler sticks out, and tap it. A short ruler gives a high note. A long ruler gives a low note.'); await a.hand(lS.knobXY(), lS.xyOf(10)); lS.set(10); await a.hand([EX + 50, RY + 4]); await twang(); lS.set(32); await twang(); await cue(3, 1500);
      }
      async function auto() {   // tests only: reach every goal
        for (const h of [100, 160, 60]) { hS.set(h); drop(); await untilStill(); await measure(); }
        lS.set(10); await twang(); lS.set(32); await twang();
      }
      const report = () => [`Your ball kept about ${Math.round(e * 100)}% of its height each bounce. The rest of the energy went to the surroundings as heat and sound.`, 'Energy is never used up – it is transferred. But the useful energy (the bounce) gets smaller.', 'A shorter ruler vibrates faster, so it makes a higher pitch. A longer ruler vibrates slower: a lower pitch.'];
      return { hint, demo, auto, report };
    }
  });
})();
