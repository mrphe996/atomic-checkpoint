/* M4 Phân số trực quan: shade equal parts, see the fraction and its place on a number line; compare two fractions; 5-round challenge. */
(function () {
  const { S, C, gcd } = CamSim;
  const COLS = ['#FF9F43', '#3E7BD6'];
  // equal parts of one whole inside box (x, y, w, h); returns SVG elements in order
  function parts(shape, d, x, y, w, hh) {
    if (shape === 'circle') { const cx = x + w / 2, cy = y + hh / 2, r = Math.min(w, hh) / 2;
      if (d === 1) return [S('circle', { cx, cy, r })];
      return Array.from({ length: d }, (_, i) => { const a0 = -Math.PI / 2 + i * 2 * Math.PI / d, a1 = a0 + 2 * Math.PI / d;
        return S('path', { d: `M${cx},${cy}L${cx + r * Math.cos(a0)},${cy + r * Math.sin(a0)}A${r},${r} 0 ${d === 2 ? 0 : 0} 1 ${cx + r * Math.cos(a1)},${cy + r * Math.sin(a1)}Z` }); }); }
    if (shape === 'grid') { let rows = 1; for (let k = 1; k * k <= d; k++) if (d % k === 0) rows = k; const cols = d / rows;
      return Array.from({ length: d }, (_, i) => S('rect', { x: x + (i % cols) * w / cols, y: y + Math.floor(i / cols) * hh / rows, width: w / cols, height: hh / rows })); }
    return Array.from({ length: d }, (_, i) => S('rect', { x: x + i * w / d, y, width: w / d, height: hh }));
  }
  // clickable shape: returns {g, on:Set}; onchange called after toggles
  function shadeable(shape, d, box, color, on, onchange, readonly) {
    const g = S('g', { stroke: C.ink, 'stroke-width': 2.5, 'stroke-linejoin': 'round' });
    parts(shape, d, ...box).forEach((p, i) => {
      const paint = () => p.setAttribute('fill', on.has(i) ? color : '#fff');
      paint(); g.append(p);
      if (readonly) return;
      p.setAttribute('tabindex', '0'); p.setAttribute('role', 'checkbox'); p.setAttribute('aria-label', `Phần ${i + 1}`); p.style.cursor = 'pointer';
      const tog = () => { on.has(i) ? on.delete(i) : on.add(i); paint(); p.setAttribute('aria-checked', on.has(i)); onchange && onchange(); };
      p.addEventListener('click', tog); p.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); tog(); } });
    });
    return g;
  }
  // fraction text n/d at x,y
  const frac = (x, y, n, d, size = 34, col = C.ink) => S('g', { 'font-size': size, 'font-weight': 700, fill: col, 'text-anchor': 'middle', 'font-family': 'Lexend, Arial' },
    S('text', { x, y: y - 6 }, n), S('line', { x1: x - size * .6, x2: x + size * .6, y1: y + 2, y2: y + 2, stroke: col, 'stroke-width': 3 }), S('text', { x, y: y + size * .95 }, d));
  // number line 0..max at y from x0 to x1 with ticks every 1/d
  function nline(x0, x1, y, d, max = 1, labels = true) {
    const g = S('g', { stroke: C.ink, 'stroke-width': 2, 'font-family': 'Lexend, Arial', 'font-size': 15, 'text-anchor': 'middle' });
    g.append(S('line', { x1: x0, x2: x1, y1: y, y2: y }));
    for (let k = 0; k <= d * max; k++) { const x = x0 + (x1 - x0) * k / (d * max), whole = k % d === 0;
      g.append(S('line', { x1: x, x2: x, y1: y - (whole ? 12 : 7), y2: y + (whole ? 12 : 7) }));
      if (whole) g.append(S('text', { x, y: y + 32, stroke: 'none', fill: C.ink, 'font-weight': 700 }, k / d));
      else if (labels && d <= 12) g.append(S('text', { x, y: y + 30, stroke: 'none', fill: C.mut, 'font-size': 12 }, `${k}/${d}`)); }
    return g;
  }
  const pin = (x, y, col) => S('g', {}, S('path', { d: `M${x},${y}l-9,-16h18z`, fill: col, stroke: C.ink, 'stroke-width': 1.5 }), S('circle', { cx: x, cy: y - 22, r: 9, fill: col, stroke: C.ink, 'stroke-width': 1.5 }));

  function explore(box, t) {
    let shape = 'bar', d = 4; const on = new Set([0]);
    const svg = S('svg', { viewBox: '0 0 720 420', class: 'board', role: 'img', 'aria-label': 'Hình chia phần bằng nhau và tia số' });
    const read = t.h('div', { class: 'read' });
    function draw() {
      [...on].forEach(i => i >= d && on.delete(i)); svg.innerHTML = '';
      const b = shape === 'circle' ? [60, 30, 220, 220] : shape === 'grid' ? [50, 40, 300, 200] : [40, 90, 420, 100];
      svg.append(shadeable(shape, d, b, COLS[0], on, draw), frac(shape === 'bar' ? 580 : 520, 130, on.size, d, 48));
      svg.append(nline(60, 660, 340, d), pin(60 + 600 * on.size / d, 334, COLS[0]));
      const g = gcd(on.size, d) || 1; read.innerHTML = '';
      read.append(t.h('span', {}, 'Đã tô ', t.h('b', {}, `${on.size}/${d}`)),
        g > 1 && on.size ? t.h('span', {}, 'Rút gọn: ', t.h('b', {}, `${on.size / g}/${d / g}`)) : '',
        t.h('span', { class: 'tonly' }, `Số thập phân: ${(on.size / d).toFixed(3).replace(/\.?0+$/, '')} · ${Math.round(on.size / d * 1000) / 10}%`));
    }
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Hình'),
      t.seg('Dạng hình', [['bar', 'Thanh'], ['circle', 'Hình tròn'], ['grid', 'Hình chữ nhật']], shape, v => { shape = v; draw(); }),
      t.slider('Chia thành (mẫu số)', 1, 12, 1, d, v => { d = v; draw(); }),
      t.h('p', { class: 'en' }, 'Bấm vào từng phần để tô hoặc bỏ tô.'), read,
      t.h('div', { class: 'row' }, t.h('button', { onclick: () => { on.clear(); draw(); } }, 'Xoá tô'), t.h('button', { onclick: () => { for (let i = 0; i < d; i++) on.add(i); draw(); } }, 'Tô hết')))));
    draw();
  }

  function compare(box, t) {
    const F = [[1, 2], [2, 3]];
    const svg = S('svg', { viewBox: '0 0 720 400', class: 'board', role: 'img', 'aria-label': 'So sánh hai phân số' });
    function draw() {
      svg.innerHTML = '';
      F.forEach(([n, d], k) => { const y = 30 + k * 120, on = new Set(Array.from({ length: n }, (_, i) => i));
        svg.append(shadeable('bar', d, [140, y, 520, 70], COLS[k], on, null, true), frac(70, y + 30, n, d, 30, COLS[k])); });
      const a = F[0][0] / F[0][1], b = F[1][0] / F[1][1], sym = Math.abs(a - b) < 1e-9 ? '=' : a < b ? '<' : '>';
      svg.append(S('text', { x: 360, y: 300, 'font-size': 40, 'font-weight': 800, 'text-anchor': 'middle', fill: C.ink, 'font-family': 'Lexend, Arial' }, `${F[0][0]}/${F[0][1]} ${sym} ${F[1][0]}/${F[1][1]}`));
      const L = F[0][1] * F[1][1] / gcd(F[0][1], F[1][1]); svg.append(nline(60, 660, 350, L <= 24 ? L : 1, 1, false));
      F.forEach(([n, d], k) => svg.append(pin(60 + 600 * n / d, 344, COLS[k])));
    }
    const ctl = k => [t.slider(`Tử số ${k + 1}`, 0, 12, 1, F[k][0], v => { F[k][0] = Math.min(v, F[k][1]); draw(); }), t.slider(`Mẫu số ${k + 1}`, 1, 12, 1, F[k][1], v => { F[k][1] = v; F[k][0] = Math.min(F[k][0], v); draw(); })];
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', { style: `color:${COLS[0]}` }, 'Phân số cam'), ...ctl(0), t.h('h3', { style: `color:${COLS[1]}` }, 'Phân số xanh'), ...ctl(1),
      t.h('p', { class: 'en' }, 'Hai thanh dài bằng nhau = cùng một đơn vị. Phần tô dài hơn là phân số lớn hơn.'))));
    draw();
  }

  function game(box, t) {
    t.challenge(n => {
      const kind = n <= 2 ? 'shade' : n === 3 ? 'equiv' : 'line';
      if (kind !== 'line') {
        let d = t.pick([2, 3, 4, 5, 6, 8, 10]), num = t.rnd(1, d - 1), shown = d;
        if (kind === 'equiv') { const m = t.pick([2, 3]); d = t.pick([2, 3, 4]); num = t.rnd(1, d - 1); shown = d * m; }
        const shape = t.pick(['bar', 'circle', 'grid']), on = new Set();
        return { q: `Tô màu ${num}/${d} của hình.`,
          draw: b => b.append(S('svg', { viewBox: '0 0 720 300', class: 'board' }, shadeable(shape, shown, shape === 'circle' ? [250, 30, 240, 240] : shape === 'grid' ? [180, 40, 360, 220] : [60, 100, 600, 100], COLS[0], on))),
          check: () => on.size * d === num * shown || (on.size * d < num * shown ? `Bạn tô ${on.size}/${shown}. Còn thiếu.` : `Bạn tô ${on.size}/${shown}. Nhiều quá.`),
          why: () => shown !== d ? `${num}/${d} = ${num * shown / d}/${shown}.` : '' };
      }
      const d = t.pick([2, 3, 4, 5, 6, 8]), num = t.rnd(1, d - 1); let k = 0;
      const svg = S('svg', { viewBox: '0 0 720 200', class: 'board' }), g = S('g');
      const mk = S('g', { 'aria-label': 'Ghim, dùng phím mũi tên để di chuyển' });
      const place = () => { mk.innerHTML = ''; mk.append(pin(60 + 600 * k / d, 104, COLS[1])); };
      svg.append(nline(60, 660, 110, d, 1, false), g, mk); place();
      t.drag(svg, mk, x => { k = t.clamp(Math.round((x - 60) / 600 * d), 0, d); place(); }, null, dx => { k = t.clamp(k + dx, 0, d); place(); });
      return { q: `Kéo ghim đến ${num}/${d} trên tia số.`, draw: b => b.append(svg), check: () => k === num || `Ghim đang ở ${k}/${d}.` };
    });
  }

  CamSim.add({ id: 'fractions', subject: 'maths', stages: '2–9', title: { vi: 'Phân số trực quan', en: 'Fractions' },
    units: ['S2 Fractions', 'S3 Fractions of shapes', 'S4 Fractions', 'S7–S9 Fractions'],
    goals: ['Phân số là các phần BẰNG NHAU của một đơn vị.', 'Cùng một giá trị có nhiều cách viết (phân số bằng nhau).', 'Mỗi phân số là một điểm trên tia số.'],
    icon: () => S('svg', { viewBox: '0 0 240 130' }, shadeable('circle', 4, [20, 15, 100, 100], COLS[0], new Set([0, 1, 2]), null, true), frac(180, 55, 3, 4, 34)),
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'compare', name: 'So sánh', build: compare }, { id: 'game', name: 'Thử thách', build: game }] });
})();
