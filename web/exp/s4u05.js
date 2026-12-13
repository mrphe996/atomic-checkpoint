/* Stage 4 · Unit 5 · Light – unit experiment: light sources, shadow size, day and night */
(function () {
  const { sorter, dragKit, slider } = CamExp.kit;
  CamExp.add('stage4-unit05', {
    title: 'Light and shadow lab',
    aim: 'Sort light sources from things that only reflect light, move a torch to change a shadow, then spin the Earth to find day and night.',
    goal: 'tell light sources from reflectors, change shadow size, and explain day and night.',
    video: 'media/xp/s4u05-guide.mp4', poster: 'media/xp/s4u05-guide.jpg',
    brief: {
      task: 'Light travels in straight lines from a source. Objects block it and make shadows. The spinning Earth gives us day and night.',
      todo: ['Drag each thing to Gives out light or Reflects light.', 'Slide the torch close, then far away.', 'Slide the time to midday, then midnight.'],
      nottodo: ['Look straight at the Sun or a bright torch.', 'Think the Moon makes its own light – it reflects the Sun\'s.']
    },
    start: 'Goal 1: which things make their own light?',
    missions: [
      { id: 'sources', short: 'Light sources', t: 'Sort six things', how: 'Drag each to Gives out light or Reflects light.' },
      { id: 'shadow', short: 'Shadows', t: 'Make a big and a small shadow', how: 'Slide the torch close to the toy, then far away.' },
      { id: 'day', short: 'Day and night', t: 'Find day and night', how: 'Slide the time to 12 midday, then 12 midnight.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Boxes for light sources, a torch making a shadow on a screen, and the spinning Earth' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const P = [0, 1, 2].map(i => add(S('g', i ? { style: 'display:none' } : {})));
      const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none');
      const into = (g, f) => { const n = svg.childNodes.length, r = f(); while (svg.childNodes.length > n) g.append(svg.childNodes[n]); return r; };   // build a kit widget on svg, then move it into a panel
      const row = n => Array.from({ length: n }, (_, i) => [480 - (n - 1) * 72 + i * 144, 500]);
      const A = sorter(svg, api, K, { g: P[0], mid: 'sources', msg: 'The Sun, a torch and a candle give out light. The Moon, a mirror and a book only reflect it.',
        bins: [{ id: 's', label: 'Gives out light', x: 60, y: 70, w: 400, h: 330, fill: '#FFF6CC' }, { id: 'r', label: 'Reflects light', x: 500, y: 70, w: 400, h: 330 }],
        items: [{ n: 'Sun', bin: 's', col: '#F5C542' }, { n: 'Moon', bin: 'r', col: '#E6ECF4' }, { n: 'torch', bin: 's', col: '#F0A35E' }, { n: 'mirror', bin: 'r', col: '#C9D3E0' }, { n: 'candle', bin: 's', col: '#FFE07A' }, { n: 'book', bin: 'r', col: '#7FB7E6' }],
        homes: row(6), why: t => t.bin === 's' ? `The ${t.n} makes its own light.` : `The ${t.n} makes no light – we see it because light bounces off it.`,
        after: () => setTimeout(() => show(1), 1200) });
      // shadow
      const g = P[1], toyX = 560, scrX = 860;
      g.append(S('rect', { x: scrX, y: 80, width: 16, height: 360, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 }));
      const shadow = S('rect', { x: scrX, y: 0, width: 16, height: 0, fill: '#2F3B57' }); g.append(shadow);
      const beam = S('path', { d: '', fill: '#FFF3B0', opacity: .6 }); g.append(beam);
      g.append(S('path', { d: `M${toyX - 10} 300h20v-40h-20z`, fill: '#E0533B', stroke: '#2F3B57', 'stroke-width': 2 }), S('circle', { cx: toyX, cy: 248, r: 12, fill: '#E0533B', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: toyX, y: 330, 'text-anchor': 'middle', class: 'xp-sm2' }, 'toy'));
      const torch = S('path', { d: '', fill: '#F0A35E', stroke: '#2F3B57', 'stroke-width': 2 }); g.append(torch);
      const sz = S('text', { x: 480, y: 470, 'text-anchor': 'middle', class: 'xp-lbl2' }, ''); g.append(sz);
      const seen = new Set();
      const setT = d => { const tx = toyX - d * 40, ty = 270; torch.setAttribute('d', `M${tx - 40} ${ty - 10}h30l10 -10v40l-10 -10h-30z`); const k = (scrX - tx) / (toyX - tx), top = ty - 34 * k, bot = ty + 30 * k; shadow.setAttribute('y', Math.max(80, top)); shadow.setAttribute('height', Math.min(440, bot) - Math.max(80, top)); beam.setAttribute('d', `M${tx} ${ty}L${scrX} ${Math.max(60, top - 30)}V${Math.min(460, bot + 30)}z`); sz.textContent = `Shadow: ${Math.round(bot - top)} cm tall`; };
      const s2 = into(g, () => slider(svg, 120, 540, 300, 1, 10, 1, 5, d => { setT(d); seen.add(d); if (seen.has(1) && seen.has(10) && !api.is('shadow')) { api.done('shadow', 'The closer the torch, the more light the toy blocks, so the shadow is bigger.'); setTimeout(() => show(2), 1400); } }, api, { title: 'Torch distance from the toy', label: 'torch distance' }));
      s2.set(5, true); setT(5);
      // day and night
      const h = P[2], ex = 560, ey = 260;
      h.append(S('rect', { x: 40, y: 40, width: 880, height: 400, rx: 16, fill: '#1B2433' }), S('circle', { cx: 60, cy: ey, r: 90, fill: '#F5C542' }), S('text', { x: 90, y: 400, style: 'font-size:13px;font-weight:700;fill:#E6ECF4' }, 'Sun'));
      h.append(S('circle', { cx: ex, cy: ey, r: 110, fill: '#5AA7E0' }), S('path', { d: `M${ex} ${ey - 110}a110 110 0 0 1 0 220z`, fill: '#0E1520', opacity: .7 }));
      const city = S('g', {}, S('circle', { r: 9, fill: '#F0A35E', stroke: '#fff', 'stroke-width': 2 })); h.append(city);
      const lbl = S('text', { x: ex, y: 410, 'text-anchor': 'middle', style: 'font-size:16px;font-weight:700;fill:#E6ECF4' }, ''); h.append(lbl);
      const seen3 = new Set();
      const setH = t => { const a = (t / 24) * 2 * Math.PI; city.setAttribute('transform', `translate(${ex - 110 * Math.cos(a - Math.PI)} ${ey - 110 * Math.sin(a - Math.PI)})`); const day = t > 6 && t < 18; lbl.textContent = `${t}:00 – ${t === 6 || t === 18 ? 'sunrise or sunset' : day ? 'daytime: facing the Sun' : 'night: facing away from the Sun'}`; };
      const s3 = into(h, () => slider(svg, 300, 540, 360, 0, 24, 3, 9, t => { setH(t); seen3.add(t % 24); if (seen3.has(12) && seen3.has(0) && !api.is('day')) api.done('day', 'The Earth spins once every 24 hours. Your side faces the Sun in the day and faces away at night.'); }, api, { title: 'Time of day', label: 'time', fmt: t => t + ':00' }));
      s3.set(9, true); setH(9);
      function hint(mid) {
        if (mid === 'shadow') { const v = seen.has(1) ? 10 : 1; return { from: s2.knobXY(), to: s2.xyOf(v), say: v === 1 ? 'Slide the torch close.' : 'Now slide it far away.' }; }
        if (mid === 'day') { const v = seen3.has(12) ? 0 : 12; return { from: s3.knobXY(), to: s3.xyOf(v), say: `Slide the time to ${v}:00.` }; }
        return A.hint();
      }
      async function slide(s, to, st, hand) { if (hand) await hand(s.knobXY(), s.xyOf(to)); while (s.value !== to) { s.set(s.value + (to > s.value ? st : -st)); await api.wait(200); } }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Hello! Let us find out how light works.'); await cue(0, 2400);
        await say('Goal one. The Sun, a torch and a candle make light. The Moon, a mirror and a book just reflect it.'); await A.all(a.hand); await cue(1, 1500);
        await say('Goal two. Move the torch close and the shadow grows. Move it away and the shadow shrinks.'); await slide(s2, 1, 1, a.hand); await slide(s2, 10, 1); await cue(2, 1700);
        await say('Goal three. At midday our side of the Earth faces the Sun. At midnight it faces away.'); await slide(s3, 12, 3, a.hand); await slide(s3, 0, 3); await cue(3, 1500);
      }
      async function auto() { await A.all(); await api.wait(1300); await slide(s2, 1, 1); await slide(s2, 10, 1); await api.wait(1600); await slide(s3, 12, 3); await slide(s3, 0, 3); }   // tests only
      const report = () => ['Light sources make their own light; other things reflect it.', 'A torch closer to an object makes a bigger shadow.', 'The spinning Earth gives us day and night every 24 hours.'];
      return { hint, demo, auto, report };
    }
  });
})();
