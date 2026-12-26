/* M17 Thu thập & vẽ biểu đồ: tally a class survey, then show the same data as a tally chart, a bar chart or a pictogram; drag bars; challenge: draw the chart from a table and read a chart. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial';
  const FRUIT = ['Táo', 'Chuối', 'Xoài', 'Cam', 'Nho'], FC = ['#E5484D', '#FFC83D', '#FF9F43', '#F39C12', '#8E44AD'];
  // tally marks: groups of four strokes crossed by a fifth
  const groups = n => ({ fives: Math.floor(n / 5), rest: n % 5 });
  function tally(n) { const { fives, rest } = groups(n), w = fives * 46 + rest * 9 + 6, svg = S('svg', { viewBox: `0 0 ${w} 30`, width: w, height: 30, 'aria-label': `${n} vạch kiểm đếm`, style: 'vertical-align:middle' });
    for (let g = 0; g < fives; g++) { const x0 = 4 + g * 46; for (let i = 0; i < 4; i++) svg.append(S('line', { x1: x0 + i * 9, x2: x0 + i * 9, y1: 4, y2: 26, stroke: C.ink, 'stroke-width': 2.5 })); svg.append(S('line', { x1: x0 - 3, x2: x0 + 30, y1: 22, y2: 8, stroke: C.ink, 'stroke-width': 2.5 })); }
    for (let i = 0; i < rest; i++) { const x = 4 + fives * 46 + i * 9; svg.append(S('line', { x1: x, x2: x, y1: 4, y2: 26, stroke: C.ink, 'stroke-width': 2.5 })); }
    return svg; }

  // bar chart; bars drag to a new height when onchange is given
  function barChart(t, d, max, onchange) {
    const H = 240, B = 36, svg = S('svg', { viewBox: `0 0 ${d.length * 90 + 70} ${H + 70}`, class: 'board', 'aria-label': 'Biểu đồ cột' }), scale = H / max;
    const axis = S('g', { 'font-family': F, 'font-size': 12, fill: C.mut }); for (let v = 0; v <= max; v += max > 12 ? 2 : 1) axis.append(S('line', { x1: 50, x2: d.length * 90 + 60, y1: B + H - v * scale, y2: B + H - v * scale, stroke: v ? '#E2E8F0' : C.ink }), S('text', { x: 44, y: B + H - v * scale + 4, 'text-anchor': 'end' }, v));
    const bs = d.map(() => S('g')); svg.append(axis, ...bs);
    const draw = () => d.forEach((v, i) => { const g = bs[i], x = 70 + i * 90; g.innerHTML = '';
      g.append(S('rect', { x, y: B + H - v * scale, width: 50, height: v * scale, fill: FC[i], stroke: C.ink }), S('text', { x: x + 25, y: B + H + 20, 'text-anchor': 'middle', 'font-family': F, 'font-size': 14, fill: C.ink }, FRUIT[i]));
      if (onchange) { g.append(S('rect', { x: x - 4, y: B + H - v * scale - 8, width: 58, height: 14, rx: 6, fill: '#FFC83D', stroke: C.ink })); g.setAttribute('aria-label', `Cột ${FRUIT[i]}: ${v}`); } });
    if (onchange) bs.forEach((g, i) => t.drag(svg, g, (x, y) => { d[i] = t.clamp(Math.round((B + H - y) / scale), 0, max); draw(); onchange(); }, null, (dx, dy) => { d[i] = t.clamp(d[i] - dy, 0, max); draw(); onchange(); }));
    draw(); return svg;
  }
  function pictogram(t, d, per) {
    const box = t.h('div', { style: 'display:grid;gap:6px;font-size:22px' });
    d.forEach((v, i) => box.append(t.h('div', { style: 'display:grid;grid-template-columns:80px 1fr;align-items:center' }, t.h('span', { style: 'font-size:15px' }, FRUIT[i]),
      t.h('span', {}, ...Array.from({ length: Math.floor(v / per) }, () => t.h('span', { style: `color:${FC[i]}` }, '●')), v % per ? t.h('span', { style: `color:${FC[i]};display:inline-block;width:.5em;overflow:hidden` }, '●') : ''))));
    box.append(t.h('p', { class: 'en', style: 'font-size:14px' }, `● = ${per} bạn${per === 2 ? ' (nửa hình = 1 bạn)' : ''}`)); return box;
  }

  function explore(box, t) {
    const d = [6, 4, 8, 3, 5]; let view = 'bar'; const left = t.h('div'), read = t.h('div', { class: 'read' });
    const draw = () => { left.innerHTML = '';
      if (view === 'bar') left.append(barChart(t, d, 12, show));
      else if (view === 'pic') left.append(pictogram(t, d, 2));
      else left.append(t.h('table', { style: 'border-collapse:collapse;font-size:18px' }, t.h('tr', {}, ...['Quả', 'Kiểm đếm', 'Số bạn'].map(x => t.h('th', { style: 'padding:6px 14px;border:1px solid #dfe3ea' }, x))),
        ...d.map((v, i) => t.h('tr', {}, t.h('td', { style: 'padding:6px 14px;border:1px solid #dfe3ea' }, FRUIT[i]), t.h('td', { style: 'padding:6px 14px;border:1px solid #dfe3ea' }, tally(v)), t.h('td', { style: 'padding:6px 14px;border:1px solid #dfe3ea;font-weight:700' }, v)))));
      show(); };
    const show = () => { const tot = d.reduce((a, b) => a + b, 0), mx = Math.max(...d); read.innerHTML = '';
      read.append(t.h('span', {}, 'Tổng số bạn: ', t.h('b', {}, tot)), t.h('span', {}, `Nhiều bạn thích nhất: ${FRUIT[d.indexOf(mx)]} (${mx})`), t.h('span', { class: 'tonly' }, `Chênh lệch nhiều nhất – ít nhất: ${mx - Math.min(...d)}`)); };
    box.append(t.h('div', { class: 'play' }, left, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Khảo sát: quả em thích'),
      t.seg('Cách trình bày', [['tally', 'Bảng kiểm đếm'], ['bar', 'Biểu đồ cột'], ['pic', 'Biểu đồ tranh']], view, v => { view = v; draw(); }),
      t.h('p', { class: 'en' }, 'Trên biểu đồ cột, kéo thanh vàng ở đỉnh cột để đổi số liệu. Cùng một dữ liệu, ba cách trình bày.'),
      t.h('div', { class: 'chips' }, FRUIT.map((f, i) => t.h('button', { onclick: () => { if (d[i] < 12) { d[i]++; draw(); } } }, '+1 ' + f))),
      t.h('button', { onclick: () => { for (let i = 0; i < 5; i++) d[i] = t.rnd(1, 11); draw(); } }, 'Lớp khác'), read)));
    draw();
  }

  function game(box, t) {
    t.challenge(n => {
      const want = FRUIT.map(() => t.rnd(1, 11));
      if (n <= 2) { const d = [0, 0, 0, 0, 0];
        return { q: 'Kéo các cột cho đúng với bảng kiểm đếm.', draw: b => b.append(t.h('div', { class: 'chips', style: 'font-size:17px;gap:18px' }, FRUIT.map((f, i) => t.h('span', {}, f + ': ', tally(want[i])))), barChart(t, d, 12, () => {})),
          check: () => d.every((v, i) => v === want[i]) || `Cột ${FRUIT[d.findIndex((v, i) => v !== want[i])]} chưa đúng.` }; }
      const inp = t.num('Đáp án'), a = t.rnd(0, 4); let b2 = t.rnd(0, 4); if (b2 === a) b2 = (a + 1) % 5;
      const q = n === 3 ? [`Bao nhiêu bạn thích ${FRUIT[a]}?`, want[a]] : n === 4 ? [`Số bạn thích ${FRUIT[a]} nhiều hơn hay ít hơn ${FRUIT[b2]} bao nhiêu? (viết số chênh lệch)`, Math.abs(want[a] - want[b2])] : ['Cả lớp có bao nhiêu bạn?', want.reduce((x, y) => x + y, 0)];
      const showPic = n === 5;
      return { q: q[0], draw: b => b.append(showPic ? pictogram(t, want.map(v => v - v % 2 || 2), 2) : barChart(t, want, 12), t.h('div', { class: 'qrow' }, inp)),
        check: () => inp.val() === (showPic ? want.map(v => v - v % 2 || 2).reduce((x, y) => x + y, 0) : q[1]) || 'Đọc lại biểu đồ cẩn thận.' };
    });
  }

  console.assert(groups(7).fives === 1 && groups(7).rest === 2 && groups(10).fives === 2 && !groups(10).rest && tally(8).querySelectorAll('line').length === 8, 'charts self-check');

  CamSim.add({ id: 'charts', subject: 'maths', stages: '2–9', title: { vi: 'Thu thập & vẽ biểu đồ', en: 'Collecting data and drawing charts' },
    units: ['S2 Data', 'S3 Statistics', 'S4 Data display', 'S7–S9 Interpreting and discussing'],
    goals: ['Ghi kết quả khảo sát bằng bảng kiểm đếm.', 'Vẽ và đọc biểu đồ cột, biểu đồ tranh.', 'So sánh và tính tổng từ biểu đồ.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); [60, 40, 90, 30, 70].forEach((v, i) => g.append(S('rect', { x: 40 + i * 34, y: 115 - v, width: 24, height: v, fill: FC[i] }))); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
