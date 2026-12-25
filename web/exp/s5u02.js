/* Stage 5 · Unit 2 · Sound – unit experiment: loud and quiet drum, bottle pitch order, twanging ruler */
(function () {
  const { sorter, dragKit, slider, tone } = CamExp.kit;
  CamExp.add('stage5-unit02', {
    title: 'Sound studio',
    aim: 'Hit a drum softly and hard to change the volume, put water bottles in order of pitch, then change the length of a twanging ruler.',
    goal: 'change volume and pitch, and explain them using vibrations.',
    video: 'media/xp/s5u02-guide.mp4', poster: 'media/xp/s5u02-guide.jpg',
    brief: {
      task: 'Sounds are made by vibrations. Bigger vibrations are louder. Faster vibrations make a higher pitch.',
      todo: ['Slide to hit the drum softly, then hard.', 'Drag the bottles in order from lowest to highest pitch.', 'Slide the ruler long, then short.'],
      nottodo: ['Turn your volume up – the waves show the sound.', 'Worry about wrong answers – try again.']
    },
    start: 'Goal 1: make a quiet and a loud drum sound.',
    missions: [
      { id: 'loud', short: 'Volume', t: 'Hit the drum softly and hard', how: 'Slide "How hard" to 1, then to 5. Watch the wave.' },
      { id: 'bottles', short: 'Bottles', t: 'Order the bottles by pitch', how: 'Tap a bottle with a spoon: more water vibrates slower. Drag lowest to highest.' },
      { id: 'ruler', short: 'Ruler', t: 'Make a low and a high twang', how: 'Slide the ruler long (low), then short (high).' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A drum, water bottles and a ruler on a table, with sound waves' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const P = [0, 1, 2].map(i => add(S('g', i ? { style: 'display:none' } : {})));
      const into = (g, f) => { const n = svg.childNodes.length, r = f(); while (svg.childNodes.length > n) g.append(svg.childNodes[n]); return r; };   // build a kit widget on svg, then move it into a panel
      const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none');
      const wave = (g, x, y, w) => { g.append(S('rect', { x, y: y - 80, width: w, height: 160, rx: 12, fill: '#1B2433' })); const p = S('path', { d: '', fill: 'none', stroke: '#7FE0A8', 'stroke-width': 3 }); g.append(p); return (amp, lam) => { let d = `M${x + 10} ${y}`; for (let i = 0; i <= w - 20; i += 3) d += `L${x + 10 + i} ${y - amp * Math.sin(i / lam * 2 * Math.PI)}`; p.setAttribute('d', d); }; };
      // 1 drum
      P[0].append(S('ellipse', { cx: 200, cy: 300, rx: 110, ry: 30, fill: '#F4F1E8', stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: 'M90 300v110q110 40 220 0v-110', fill: '#E0533B', stroke: '#2F3B57', 'stroke-width': 3 }));
      const w1 = wave(P[0], 400, 300, 500); w1(12, 60);
      const seen = new Set();
      const s1 = into(P[0], () => slider(svg, 120, 140, 200, 1, 5, 1, 3, v => { w1(v * 13, 60); seen.add(v); tone('clink'); if (seen.has(1) && seen.has(5) && !api.is('loud')) { api.done('loud', 'A hard hit makes bigger vibrations, so the sound is louder.'); setTimeout(() => show(1), 1200); } }, api, { title: 'How hard you hit the drum', label: 'how hard' }));
      s1.set(3, true);
      P[0].append(S('text', { x: 650, y: 410, 'text-anchor': 'middle', class: 'xp-sm2' }, 'taller wave = louder'));
      // 2 bottles
      const bottle = lvl => S => S('g', {}, S('rect', { x: -10, y: -18, width: 20, height: 34, rx: 4, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: -9, y: 15 - lvl * 32, width: 18, height: lvl * 32, fill: '#5AA7E0' }), S('rect', { x: -4, y: -24, width: 8, height: 7, fill: '#2F3B57' }));
      P[1].append(S('text', { x: 480, y: 50, 'text-anchor': 'middle', class: 'xp-lbl' }, 'Tap with a spoon: more water = slower vibrations = lower pitch'));
      const B = sorter(svg, api, K, { g: P[1], mid: 'bottles', msg: 'The fullest bottle has the lowest pitch; the emptiest has the highest.', r: 30,
        bins: ['lowest', '2', '3', 'highest'].map((l, i) => ({ id: 'place ' + (i + 1), label: l === '2' || l === '3' ? '' : l + ' pitch', x: 90 + i * 200, y: 90, w: 180, h: 200, one: true })),
        items: [{ n: 'bottle C', bin: 'place 3', col: '#EEF2F8', draw: bottle(.4) }, { n: 'bottle A', bin: 'place 1', col: '#EEF2F8', draw: bottle(.9) }, { n: 'bottle D', bin: 'place 4', col: '#EEF2F8', draw: bottle(.15) }, { n: 'bottle B', bin: 'place 2', col: '#EEF2F8', draw: bottle(.65) }],
        homes: [[210, 470], [390, 470], [570, 470], [750, 470]], why: () => 'Look at the water: the more water, the lower the pitch.',
        after: () => setTimeout(() => show(2), 1200) });
      // 3 ruler
      P[2].append(S('rect', { x: 60, y: 300, width: 300, height: 140, fill: '#C9965A', stroke: '#2F3B57', 'stroke-width': 3 }), S('rect', { x: 120, y: 274, width: 40, height: 26, fill: '#8A94A6' }));
      const ruler = S('rect', { x: 80, y: 290, width: 400, height: 10, fill: '#F5C542', stroke: '#2F3B57' }); P[2].append(ruler);
      const w2 = wave(P[2], 560, 200, 360); w2(30, 50);
      const seen2 = new Set();
      const s3 = into(P[2], () => slider(svg, 140, 500, 260, 5, 25, 5, 15, v => { ruler.setAttribute('width', 280 + v * 8); w2(30, 15 + v * 3); seen2.add(v); tone('clink'); if (seen2.has(5) && seen2.has(25) && !api.is('ruler')) api.done('ruler', 'A short ruler vibrates faster, so its pitch is higher.'); }, api, { title: 'Length over the edge', label: 'ruler length', unit: ' cm' }));
      s3.set(15, true); ruler.setAttribute('width', 400);
      P[2].append(S('text', { x: 740, y: 310, 'text-anchor': 'middle', class: 'xp-sm2' }, 'waves closer together = higher pitch'));
      function hint(mid) {
        if (mid === 'loud') { const v = seen.has(1) ? 5 : 1; return { from: s1.knobXY(), to: s1.xyOf(v), say: `Slide to ${v}.` }; }
        if (mid === 'bottles') return B.hint(t => `${t.n} goes next.`);
        const v = seen2.has(25) ? 5 : 25; return { from: s3.knobXY(), to: s3.xyOf(v), say: `Slide the ruler to ${v} cm.` };
      }
      async function slide(s, to, hand) { if (hand) await hand(s.knobXY(), s.xyOf(to)); const st = to > s.value ? 1 : -1; while (s.value !== to) { s.set(s.value + st * (s === s1 ? 1 : 5)); await api.wait(220); } }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the sound studio! Every sound is made by something vibrating.'); await cue(0, 2600);
        await say('Goal one. A soft hit makes small vibrations and a quiet sound. A hard hit makes a loud sound.'); await slide(s1, 1, a.hand); await slide(s1, 5); await cue(1, 1500);
        await say('Goal two. The more water in a bottle, the lower the pitch. Put them in order.'); await B.all(a.hand); await cue(2, 1500);
        await say('Goal three. A long ruler twangs low. A short ruler vibrates faster and twangs high.'); await slide(s3, 25, a.hand); await slide(s3, 5); await cue(3, 1500);
      }
      async function auto() { await slide(s1, 1); await slide(s1, 5); await api.wait(1300); await B.all(); await api.wait(1300); await slide(s3, 25); await slide(s3, 5); }   // tests only
      const report = () => ['Volume depends on how big the vibrations are: a harder hit is louder.', 'More water in a bottle makes a lower pitch when you tap it.', 'A shorter ruler vibrates faster and makes a higher pitch.'];
      return { hint, demo, auto, report };
    }
  });
})();
