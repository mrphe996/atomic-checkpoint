/* M12 Toạ độ & vị trí: tap to place points in four quadrants and read their coordinates; join points into a shape; challenges place and read points and finish a shape. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial';
  function plane(t, R, pts, opts = {}) {
    const U = R > 6 ? 26 : 40, O = 30, SZ = 2 * R * U + 2 * O, X = x => O + (x + R) * U, Y = y => O + (R - y) * U;
    const svg = S('svg', { viewBox: `0 0 ${SZ} ${SZ}`, class: 'board', style: 'max-width:540px;margin:0 auto', 'aria-label': 'Mặt phẳng toạ độ, bấm để đặt điểm' });
    const lay = S('g'), cur = S('circle', { r: 9, fill: 'none', stroke: '#FFD84D', 'stroke-width': 4, visibility: 'hidden' });
    const axes = S('g', { 'font-family': F, 'font-size': 12, fill: C.mut });
    for (let i = -R; i <= R; i++) { axes.append(S('line', { x1: X(i), x2: X(i), y1: Y(R), y2: Y(-R), stroke: i ? '#E2E8F0' : C.ink, 'stroke-width': i ? 1 : 2 }), S('line', { y1: Y(i), y2: Y(i), x1: X(-R), x2: X(R), stroke: i ? '#E2E8F0' : C.ink, 'stroke-width': i ? 1 : 2 }));
      if (i) axes.append(S('text', { x: X(i), y: Y(0) + 16, 'text-anchor': 'middle' }, i), S('text', { x: X(0) - 6, y: Y(i) + 4, 'text-anchor': 'end' }, i)); }
    svg.append(axes, lay, cur);
    const draw = () => { lay.innerHTML = '';
      if (opts.join && pts.length > 1) lay.append(S(opts.closed ? 'polygon' : 'polyline', { points: pts.map(([x, y]) => `${X(x)},${Y(y)}`).join(' '), fill: opts.closed ? '#BFD7FF88' : 'none', stroke: C.pri, 'stroke-width': 3 }));
      (opts.fixed || []).forEach(([x, y, lab]) => lay.append(S('circle', { cx: X(x), cy: Y(y), r: 7, fill: C.ink }), S('text', { x: X(x) + 9, y: Y(y) - 8, 'font-family': F, 'font-weight': 700, 'font-size': 15 }, lab)));
      pts.forEach(([x, y], i) => lay.append(S('circle', { cx: X(x), cy: Y(y), r: 7, fill: '#FF9F43', stroke: C.ink, 'stroke-width': 2 }),
        opts.label !== false ? S('text', { x: X(x) + 9, y: Y(y) - 8, 'font-family': F, 'font-weight': 700, 'font-size': 14, fill: C.ink }, opts.label ? opts.label(i, x, y) : `(${x}, ${y})`) : '')); };
    const add = (x, y) => { if (opts.max && pts.length >= opts.max) pts.shift(); pts.push([x, y]); draw(); opts.onchange && opts.onchange(); };
    svg.addEventListener('click', e => { const p = t.pt(svg, e), x = Math.round((p.x - O) / U) - R, y = R - Math.round((p.y - O) / U); if (Math.abs(x) <= R && Math.abs(y) <= R) add(x, y); });
    let k = [0, 0]; svg.setAttribute('tabindex', 0); svg.addEventListener('focus', () => cur.setAttribute('visibility', 'visible')); svg.addEventListener('blur', () => cur.setAttribute('visibility', 'hidden'));
    svg.addEventListener('keydown', e => { const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] }[e.key];
      if (d) { e.preventDefault(); k = [t.clamp(k[0] + d[0], -R, R), t.clamp(k[1] + d[1], -R, R)]; } else if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); add(k[0], k[1]); }
      cur.setAttribute('cx', X(k[0])); cur.setAttribute('cy', Y(k[1])); });
    cur.setAttribute('cx', X(0)); cur.setAttribute('cy', Y(0)); draw(); svg.redraw = draw; return svg;
  }
  const quad = ([x, y]) => !x || !y ? 'nằm trên trục' : x > 0 ? (y > 0 ? 'góc phần tư thứ nhất' : 'góc phần tư thứ tư') : (y > 0 ? 'góc phần tư thứ hai' : 'góc phần tư thứ ba');

  function explore(box, t) {
    let R = 6, join = false; const pts = [[2, 3]], read = t.h('div', { class: 'read' }), holder = t.h('div'); let svg;
    const show = () => { const p = pts[pts.length - 1]; read.innerHTML = ''; if (!p) return;
      read.append(t.h('span', {}, 'Điểm mới: ', t.h('b', {}, `(${p[0]}, ${p[1]})`)), t.h('span', {}, `Đi ${Math.abs(p[0])} ô sang ${p[0] < 0 ? 'trái' : 'phải'}, rồi ${Math.abs(p[1])} ô ${p[1] < 0 ? 'xuống' : 'lên'}.`),
        t.h('span', { class: 'tonly' }, `Điểm này ${quad(p)}.`)); };
    const redo = () => { holder.innerHTML = ''; svg = plane(t, R, pts, { join, closed: join, onchange: show }); holder.append(svg); show(); };
    box.append(t.h('div', { class: 'play' }, holder, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Toạ độ'),
      t.h('p', { class: 'en' }, 'Bấm vào giao điểm để đặt điểm. Toạ độ viết (ngang, dọc): đi ngang trước, lên xuống sau.'),
      t.seg('Phạm vi', [[5, 'Góc phần tư thứ nhất'], [6, '4 góc phần tư'], [10, '−10…10']], 6, v => { R = v; pts.length = 0; redo(); }),
      t.h('button', { 'aria-pressed': 'false', onclick: e => { join = !join; e.currentTarget.setAttribute('aria-pressed', String(join)); redo(); } }, 'Nối các điểm'),
      t.h('button', { onclick: () => { pts.length = 0; redo(); } }, 'Xoá hết'), read)));
    redo();
  }

  function game(box, t) {
    t.challenge(n => {
      if (n <= 2) { const p = [t.rnd(-5, 5) || 3, t.rnd(-5, 5) || -2], pts = [];
        return { q: `Đặt điểm (${p[0]}, ${p[1]}).`, draw: b => b.append(plane(t, 6, pts, { max: 1, label: false })), check: () => (pts[0] && pts[0].join() === p.join()) || (pts[0] ? `Bạn đặt ở (${pts[0].join(', ')}). Đi ngang trước, lên xuống sau.` : 'Bấm để đặt điểm.') }; }
      if (n <= 4) { const p = [t.rnd(-5, 5) || -4, t.rnd(-5, 5) || 1], ix = t.num('x', 70), iy = t.num('y', 70);
        return { q: 'Viết toạ độ của điểm A.', draw: b => b.append(plane(t, 6, [], { fixed: [[...p, 'A']] }), t.h('div', { class: 'qrow' }, 'A = (', ix, ', ', iy, ')')), check: () => (ix.val() === p[0] && iy.val() === p[1]) || 'Chưa đúng. Đọc số trên trục ngang trước.' }; }
      // three corners of a rectangle; place the fourth
      const x1 = t.rnd(-5, -1), x2 = t.rnd(1, 5), y1 = t.rnd(-5, -1), y2 = t.rnd(1, 4), pts = [];
      return { q: 'A, B, C là ba đỉnh của một hình chữ nhật. Đặt đỉnh D.', draw: b => b.append(plane(t, 6, pts, { max: 1, fixed: [[x1, y1, 'A'], [x2, y1, 'B'], [x2, y2, 'C']] })),
        check: () => (pts[0] && pts[0].join() === [x1, y2].join()) || 'Chưa đúng. D thẳng hàng với A theo chiều dọc và với C theo chiều ngang.', why: () => `D = (${x1}, ${y2}).` };
    });
  }

  console.assert(quad([2, 3]) === 'góc phần tư thứ nhất' && quad([-1, -1]) === 'góc phần tư thứ ba' && quad([0, 4]) === 'nằm trên trục', 'coords self-check');

  CamSim.add({ id: 'coords', subject: 'maths', stages: '4–9', title: { vi: 'Toạ độ & vị trí', en: 'Coordinates' },
    units: ['S4–S5 Position and direction', 'S7–S9 Position and transformation'],
    goals: ['Đọc và viết toạ độ (x, y): ngang trước, dọc sau.', 'Dùng cả bốn góc phần tư.', 'Tìm đỉnh còn thiếu của một hình.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); g.append(S('line', { x1: 20, x2: 220, y1: 65, y2: 65, stroke: C.ink, 'stroke-width': 2 }), S('line', { x1: 120, x2: 120, y1: 5, y2: 125, stroke: C.ink, 'stroke-width': 2 }), S('circle', { cx: 170, cy: 30, r: 8, fill: '#FF9F43' }), S('circle', { cx: 60, cy: 100, r: 8, fill: '#FF9F43' })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
