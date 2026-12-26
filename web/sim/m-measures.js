/* M14 Đọc dụng cụ đo: a ruler, a measuring jug, a dial scale and a thermometer with different scales; change the amount and read it; challenge: read the instrument. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial';
  // each tool: max, the step between labelled marks, small marks between labels, unit
  const TOOLS = {
    ruler: { vi: 'Thước (cm)', unit: 'cm', max: 15, label: 1, minor: 10, dec: 1 },
    jug: { vi: 'Bình chia độ (ml)', unit: 'ml', max: 1000, label: 200, minor: 4, dec: 0 },
    scale: { vi: 'Cân đồng hồ (g)', unit: 'g', max: 2000, label: 500, minor: 5, dec: 0 },
    therm: { vi: 'Nhiệt kế (°C)', unit: '°C', min: -20, max: 50, label: 10, minor: 5, dec: 0 },
  };
  const stepOf = k => TOOLS[k].label / TOOLS[k].minor;
  const fmt = (k, v) => `${+v.toFixed(TOOLS[k].dec)} ${TOOLS[k].unit}`;

  function draw(k, v, labelEvery = 1) {
    const T = TOOLS[k], lo = T.min || 0, svg = S('svg', { viewBox: '0 0 620 340', class: 'board', 'aria-label': T.vi }), st = stepOf(k);
    const marks = []; for (let m = lo; m <= T.max + 1e-9; m += st) marks.push(+m.toFixed(4));
    const isLab = m => Math.abs(((m - lo) / T.label) - Math.round((m - lo) / T.label)) < 1e-6 && Math.round((m - lo) / T.label) % labelEvery === 0;
    if (k === 'ruler') { const x = m => 30 + m * 37;
      svg.append(S('rect', { x: 20, y: 180, width: 580, height: 80, rx: 6, fill: '#FFE9A8', stroke: C.ink, 'stroke-width': 2 }), S('rect', { x: 30, y: 120, width: v * 37, height: 46, rx: 8, fill: '#3E7BD6' }), S('text', { x: 40, y: 150, fill: '#fff', 'font-family': F, 'font-weight': 700, 'font-size': 16 }, 'bút chì'));
      marks.forEach(m => { const lab = Math.abs(m - Math.round(m)) < 1e-6, half = Math.abs(m * 2 - Math.round(m * 2)) < 1e-6; svg.append(S('line', { x1: x(m), x2: x(m), y1: 180, y2: 180 + (lab ? 30 : half ? 20 : 12), stroke: C.ink, 'stroke-width': lab ? 2 : 1 }));
        if (lab) svg.append(S('text', { x: x(m), y: 232, 'text-anchor': 'middle', 'font-family': F, 'font-size': 14 }, Math.round(m))); }); }
    else if (k === 'jug') { const y = m => 300 - m / T.max * 250;
      svg.append(S('path', { d: 'M220,40 L400,40 L390,305 Q388,318 375,318 L245,318 Q232,318 230,305 Z', fill: '#F3F8FF', stroke: C.ink, 'stroke-width': 3 }), S('path', { d: `M231,${y(v)} L389,${y(v)} L390,305 Q388,318 375,318 L245,318 Q232,318 230,305 Z`, fill: '#7FB8F0' }));
      marks.forEach(m => { const L = isLab(m); svg.append(S('line', { x1: 230, x2: 230 + (L ? 34 : 18), y1: y(m), y2: y(m), stroke: C.ink, 'stroke-width': L ? 2 : 1 })); if (L && m) svg.append(S('text', { x: 270, y: y(m) + 5, 'font-family': F, 'font-size': 14 }, m)); }); }
    else if (k === 'scale') { const A = m => (-210 + m / T.max * 240) * Math.PI / 180, cx = 310, cy = 190, r = 130;
      svg.append(S('circle', { cx, cy, r: 150, fill: '#fff', stroke: C.ink, 'stroke-width': 4 }));
      marks.forEach(m => { const L = isLab(m), a = A(m), r2 = r - (L ? 20 : 10); svg.append(S('line', { x1: cx + r * Math.cos(a), y1: cy + r * Math.sin(a), x2: cx + r2 * Math.cos(a), y2: cy + r2 * Math.sin(a), stroke: C.ink, 'stroke-width': L ? 2.5 : 1 }));
        if (L) svg.append(S('text', { x: cx + (r - 40) * Math.cos(a), y: cy + (r - 40) * Math.sin(a) + 5, 'text-anchor': 'middle', 'font-family': F, 'font-size': 14 }, m)); });
      const a = A(v); svg.append(S('line', { x1: cx, y1: cy, x2: cx + (r - 8) * Math.cos(a), y2: cy + (r - 8) * Math.sin(a), stroke: '#E5484D', 'stroke-width': 4, 'stroke-linecap': 'round' }), S('circle', { cx, cy, r: 9, fill: C.ink }), S('text', { x: cx, y: cy + 70, 'text-anchor': 'middle', 'font-family': F, 'font-size': 16, fill: C.mut }, 'gam')); }
    else { const y = m => 290 - (m - lo) / (T.max - lo) * 250;
      svg.append(S('rect', { x: 290, y: 30, width: 34, height: 270, rx: 17, fill: '#fff', stroke: C.ink, 'stroke-width': 3 }), S('circle', { cx: 307, cy: 305, r: 26, fill: '#E5484D', stroke: C.ink, 'stroke-width': 3 }), S('rect', { x: 299, y: y(v), width: 16, height: 305 - y(v), fill: '#E5484D' }));
      marks.forEach(m => { const L = isLab(m); svg.append(S('line', { x1: 324, x2: 324 + (L ? 22 : 12), y1: y(m), y2: y(m), stroke: C.ink, 'stroke-width': L ? 2 : 1 })); if (L) svg.append(S('text', { x: 354, y: y(m) + 5, 'font-family': F, 'font-size': 14 }, m)); }); }
    return svg;
  }

  function explore(box, t) {
    let k = 'jug', v = 440; const holder = t.h('div'), read = t.h('div', { class: 'read' }), slot = t.h('div');
    const redo = () => { holder.innerHTML = ''; holder.append(draw(k, v)); read.innerHTML = ''; const T = TOOLS[k];
      read.append(t.h('span', { class: 'tonly' }, 'Số đo: ', t.h('b', {}, fmt(k, v))), t.h('span', {}, `Mỗi vạch nhỏ là ${+stepOf(k).toFixed(2)} ${T.unit}.`), t.h('span', { class: 'en' }, 'Cách đọc: tìm hai số ghi gần nhất, đếm số vạch nhỏ giữa chúng.')); };
    const mk = () => { const T = TOOLS[k]; slot.innerHTML = ''; v = t.clamp(v, T.min || 0, T.max); v = Math.round(v / stepOf(k)) * stepOf(k); slot.append(t.slider('Lượng', T.min || 0, T.max, stepOf(k), v, x => { v = x; redo(); }, x => fmt(k, x))); redo(); };
    box.append(t.h('div', { class: 'play' }, holder, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Dụng cụ'),
      t.seg('Dụng cụ', Object.entries(TOOLS).map(([key, T]) => [key, T.vi]), k, x => { k = x; v = TOOLS[x].max / 2; mk(); }), slot, read)));
    mk();
  }

  function game(box, t) {
    t.challenge(n => {
      const k = ['ruler', 'jug', 'scale', 'therm', t.pick(['jug', 'scale', 'therm'])][n - 1], T = TOOLS[k], st = stepOf(k), lo = T.min || 0;
      let v; do { v = +(lo + st * t.rnd(1, Math.round((T.max - lo) / st) - 1)).toFixed(4); } while (Math.abs((v - lo) / T.label - Math.round((v - lo) / T.label)) < 1e-6);   // never exactly on a number
      const inp = t.num('Số đo');
      return { q: `Đọc ${T.vi.replace(/ \(.*/, '').toLowerCase()}. Viết số đo (${T.unit}).`, draw: b => b.append(draw(k, v), t.h('div', { class: 'qrow' }, inp, T.unit)),
        check: () => Math.abs(inp.val() - v) < 1e-6 || (Number.isNaN(inp.val()) ? 'Viết một số.' : `Chưa đúng. Mỗi vạch nhỏ là ${+st.toFixed(2)} ${T.unit}.`), why: () => `Số đo là ${fmt(k, v)}.` };
    });
  }

  console.assert(stepOf('jug') === 50 && stepOf('scale') === 100 && stepOf('therm') === 2 && Math.abs(stepOf('ruler') - 0.1) < 1e-9 && fmt('ruler', 7.3) === '7.3 cm', 'measures self-check');

  CamSim.add({ id: 'measures', subject: 'maths', stages: '1–6', title: { vi: 'Đọc dụng cụ đo', en: 'Reading scales' },
    units: ['S1–S2 Measures', 'S3 Measure', 'S6 Exploring measures'],
    goals: ['Tìm giá trị mỗi vạch chia trước khi đọc.', 'Đọc thước, bình chia độ, cân và nhiệt kế.', 'Đọc nhiệt độ dưới 0.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); g.append(S('path', { d: 'M90,15 L150,15 L146,118 L94,118 Z', fill: '#F3F8FF', stroke: C.ink, 'stroke-width': 3 }), S('path', { d: 'M92,60 L148,60 L146,118 L94,118 Z', fill: '#7FB8F0' })); for (let i = 0; i < 6; i++) g.append(S('line', { x1: 92, x2: 106, y1: 25 + i * 18, y2: 25 + i * 18, stroke: C.ink })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
