/* M21 Đồ thị đường thẳng: y = mx + c from sliders, or from two dragged points with the rise/run triangle; challenge matches lines. */
(function () {
  const { S, C, gcd } = CamSim;
  const F = 'Lexend, Arial', R = 10, U = 22, O = 240; // -10..10, 22px per unit, origin at (240,240)
  const px = x => O + x * U, py = y => O - y * U;
  function axes() {
    const g = S('g', { 'font-family': F, 'font-size': 11, fill: C.mut });
    for (let k = -R; k <= R; k++) g.append(S('line', { x1: px(k), x2: px(k), y1: py(R), y2: py(-R), stroke: k ? '#E3E8F0' : C.ink, 'stroke-width': k ? 1 : 2 }), S('line', { y1: py(k), y2: py(k), x1: px(-R), x2: px(R), stroke: k ? '#E3E8F0' : C.ink, 'stroke-width': k ? 1 : 2 }),
      k && k % 2 === 0 ? S('text', { x: px(k), y: O + 15, 'text-anchor': 'middle' }, k) : '', k && k % 2 === 0 ? S('text', { x: O - 6, y: py(k) + 4, 'text-anchor': 'end' }, k) : '');
    g.append(S('text', { x: px(R) - 4, y: O - 6, 'text-anchor': 'end', 'font-size': 15, 'font-weight': 700, fill: C.ink }, 'x'), S('text', { x: O + 8, y: py(R) + 14, 'font-size': 15, 'font-weight': 700, fill: C.ink }, 'y'));
    return g;
  }
  // the line y = m x + c clipped to the grid
  const line = (m, c, col, w = 4) => S('line', { x1: px(-R), y1: py(m * -R + c), x2: px(R), y2: py(m * R + c), stroke: col, 'stroke-width': w, 'stroke-linecap': 'round' });
  const fracStr = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d) || 1; n /= g; d /= g; return d === 1 ? String(n) : `${n}/${d}`; };
  function eq(n, d, c) { // slope n/d, intercept c (number)
    if (d === 0) return 'x = hằng số (đường thẳng đứng)';
    const m = fracStr(n, d), mx = m === '0' ? '' : m === '1' ? 'x' : m === '-1' ? '−x' : (m.includes('/') ? `(${m})x` : `${m}x`);
    const cs = c === 0 ? (mx ? '' : '0') : (mx ? (c > 0 ? ` + ${c}` : ` − ${-c}`) : String(c));
    return `y = ${mx}${cs}`.replace(/-/g, '−');
  }
  const board = () => { const s = S('svg', { viewBox: '0 0 480 480', class: 'board', style: 'max-width:560px' }); s.append(S('rect', { x: px(-R), y: py(R), width: 2 * R * U, height: 2 * R * U, fill: '#fff' }), axes()); return s; };

  function sliders(box, t) {
    let m = 1, c = 2; const svg = board(), g = S('g'), read = t.h('div', { class: 'read' }); svg.append(g);
    const draw = () => { g.innerHTML = ''; g.append(line(m, c, C.pri), S('circle', { cx: O, cy: py(c), r: 7, fill: '#FF9F43', stroke: C.ink, 'stroke-width': 2 }));
      if (Math.abs(m) <= 4) g.append(S('path', { d: `M${px(0)},${py(c)}h${U}v${-m * U}`, fill: 'none', stroke: '#2EAD6B', 'stroke-width': 3, 'stroke-dasharray': '5 4' }));
      read.innerHTML = ''; read.append(t.h('b', {}, eq(Math.round(m * 2), 2, c)), t.h('span', {}, `Cắt trục y tại (0, ${c}).`),
        t.h('span', {}, m > 0 ? 'Đi lên từ trái sang phải.' : m < 0 ? 'Đi xuống từ trái sang phải.' : 'Nằm ngang.'),
        t.h('span', { class: 'tonly' }, `Hệ số góc m = ${m}: sang phải 1 thì lên ${m}. Cắt trục x tại x = ${m ? (Math.round(-c / m * 100) / 100) : 'không có'}.`)); };
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'y = mx + c'),
      t.slider('Hệ số góc m', -4, 4, .5, m, v => { m = v; draw(); }), t.slider('Tung độ gốc c', -8, 8, 1, c, v => { c = v; draw(); }), read)));
    draw();
  }

  function points(box, t) {
    const P = [[-2, -1], [3, 4]]; const svg = board(), g = S('g'), read = t.h('div', { class: 'read' }); const hs = P.map((_, i) => S('g', { 'aria-label': `Điểm ${i ? 'B' : 'A'}` }));
    svg.append(g, ...hs);
    hs.forEach((hd, i) => t.drag(svg, hd, (x, y) => { const q = [t.clamp(Math.round((x - O) / U), -R, R), t.clamp(Math.round((O - y) / U), -R, R)]; if (q[0] !== P[1 - i][0] || q[1] !== P[1 - i][1]) P[i] = q; draw(); },
      null, (dx, dy) => { const q = [t.clamp(P[i][0] + dx, -R, R), t.clamp(P[i][1] - dy, -R, R)]; if (q[0] !== P[1 - i][0] || q[1] !== P[1 - i][1]) P[i] = q; draw(); }));
    function draw() {
      const [[x1, y1], [x2, y2]] = P, run = x2 - x1, rise = y2 - y1; g.innerHTML = '';
      if (run) { const m = rise / run; g.append(line(m, y1 - m * x1, C.pri)); } else g.append(S('line', { x1: px(x1), x2: px(x1), y1: py(R), y2: py(-R), stroke: C.pri, 'stroke-width': 4 }));
      g.append(S('path', { d: `M${px(x1)},${py(y1)}H${px(x2)}V${py(y2)}`, fill: 'none', stroke: '#2EAD6B', 'stroke-width': 3, 'stroke-dasharray': '6 4' }),
        S('text', { x: (px(x1) + px(x2)) / 2, y: py(y1) + (rise >= 0 ? 18 : -8), 'text-anchor': 'middle', 'font-family': F, 'font-size': 15, 'font-weight': 700, fill: '#2EAD6B' }, `ngang ${run}`),
        S('text', { x: px(x2) + 8, y: (py(y1) + py(y2)) / 2, 'font-family': F, 'font-size': 15, 'font-weight': 700, fill: '#2EAD6B' }, `dọc ${rise}`));
      hs.forEach((hd, i) => { hd.innerHTML = ''; hd.append(S('circle', { cx: px(P[i][0]), cy: py(P[i][1]), r: 11, fill: i ? '#FF9F43' : '#B26BD9', stroke: C.ink, 'stroke-width': 2 })); });
      const c = run ? y1 - rise / run * x1 : 0, cs = run ? (Number.isInteger(c) ? c : NaN) : 0;
      read.innerHTML = ''; read.append(t.h('span', {}, `A(${x1}, ${y1})  B(${x2}, ${y2})`), t.h('span', {}, 'Hệ số góc = dọc ÷ ngang = ', t.h('b', {}, run ? fracStr(rise, run) : 'không xác định')),
        t.h('b', {}, run ? (Number.isNaN(cs) ? `y = (${fracStr(rise, run)})x + ${fracStr(y1 * run - rise * x1, run)}`.replace('+ -', '− ').replace(/-/g, '−') : eq(rise, run, cs)) : `x = ${x1}`));
    }
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Hai điểm'), t.h('p', { class: 'en' }, 'Kéo A và B. Tam giác xanh cho thấy đi ngang bao nhiêu thì đi dọc bao nhiêu.'), read)));
    draw();
  }

  function game(box, t) {
    t.challenge(n => {
      const m = t.pick([-3, -2, -1, 1, 2, 3, 0.5, -0.5]), c = t.rnd(-5, 5), target = eq(Math.round(m * 2), 2, c);
      if (n % 2) { // build the line with sliders
        let M = 0, K = 0; const svg = board(), g = S('g'); svg.append(g);
        const draw = () => { g.innerHTML = ''; g.append(line(M, K, C.pri)); }; draw();
        return { q: `Chỉnh để vẽ đường ${target}.`, draw: b => b.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.slider('m', -4, 4, .5, 0, v => { M = v; draw(); }), t.slider('c', -8, 8, 1, 0, v => { K = v; draw(); })))),
          check: () => (M === m && K === c) || (M !== m ? 'Độ dốc chưa đúng.' : 'Đường chưa cắt trục y đúng chỗ.') };
      }
      // read the equation from the graph
      const svg = board(); svg.append(line(m, c, '#FF9F43'));
      const opts = [[m, c], [-m, c], [m, -c], [m === 0.5 ? 2 : m * 2, c]].filter((o, i, a) => a.findIndex(p => p[0] === o[0] && p[1] === o[1]) === i).sort(() => Math.random() - .5);
      let pickd = null;
      return { q: 'Đồ thị này là đường nào?', draw: b => b.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.seg('Chọn', opts.map(o => [o.join(), eq(Math.round(o[0] * 2), 2, o[1])]), null, v => { pickd = v; })))),
        check: () => pickd === null ? 'Hãy chọn một phương trình.' : pickd === [m, c].join() || 'Xem lại: đường cắt trục y ở đâu, đi lên hay đi xuống?' };
    });
  }

  // self-check of the equation text
  console.assert(eq(4, 2, 3) === 'y = 2x + 3' && eq(-1, 2, -1) === 'y = (−1/2)x − 1' && eq(0, 1, 4) === 'y = 4', 'eq self-check');

  CamSim.add({ id: 'graphing-lines', subject: 'maths', stages: '7–9', title: { vi: 'Đồ thị đường thẳng', en: 'Graphing lines' },
    units: ['S7 Graphs', 'S8 Graphs', 'S9 Graphs'],
    goals: ['c là điểm đường thẳng cắt trục y.', 'm là độ dốc: đi ngang 1 thì đi dọc m.', 'Từ hai điểm tính được hệ số góc và phương trình.'],
    icon: () => { const s = S('svg', { viewBox: '0 0 480 480' }); s.append(axes(), line(1, 2, C.pri, 8), line(-.5, -3, '#FF9F43', 8)); return s; },
    screens: [{ id: 'sliders', name: 'y = mx + c', build: sliders }, { id: 'points', name: 'Hai điểm', build: points }, { id: 'game', name: 'Thử thách', build: game }] });
})();
