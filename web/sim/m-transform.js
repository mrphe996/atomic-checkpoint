/* M11 Đối xứng & phép biến hình: reflect, rotate or translate a shape on a coordinate grid; challenge: name the transformation or draw the image. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial', R = 8, U = 26, O = 26, SZ = 2 * R * U + 2 * O;
  const X = x => O + (x + R) * U, Y = y => O + (R - y) * U;
  const T = {
    rx: { vi: 'Lấy đối xứng qua trục x', f: ([x, y]) => [x, -y] },
    ry: { vi: 'Lấy đối xứng qua trục y', f: ([x, y]) => [-x, y] },
    rxy: { vi: 'Lấy đối xứng qua đường y = x', f: ([x, y]) => [y, x] },
    r90: { vi: 'Quay 90° ngược chiều kim đồng hồ quanh gốc O', f: ([x, y]) => [-y, x] },
    r180: { vi: 'Quay 180° quanh gốc O', f: ([x, y]) => [-x, -y] },
    r270: { vi: 'Quay 90° theo chiều kim đồng hồ quanh gốc O', f: ([x, y]) => [y, -x] },
    tr: { vi: 'Tịnh tiến', f: ([x, y], v) => [x + v[0], y + v[1]] },
  };
  const SHAPES = { flag: [[1, 1], [1, 5], [3, 4], [2, 3.5], [2, 1]], L: [[1, 1], [4, 1], [4, 2], [2, 2], [2, 4], [1, 4]], tri: [[2, 1], [5, 1], [2, 3]] };
  const apply = (k, P, v) => P.map(p => T[k].f(p, v));

  function axes() {
    const g = S('g', { 'font-family': F, 'font-size': 12, fill: C.mut });
    for (let i = -R; i <= R; i++) { g.append(S('line', { x1: X(i), x2: X(i), y1: Y(R), y2: Y(-R), stroke: i ? '#E2E8F0' : C.ink, 'stroke-width': i ? 1 : 2 }), S('line', { y1: Y(i), y2: Y(i), x1: X(-R), x2: X(R), stroke: i ? '#E2E8F0' : C.ink, 'stroke-width': i ? 1 : 2 }));
      if (i && i % 2 === 0) g.append(S('text', { x: X(i), y: Y(0) + 16, 'text-anchor': 'middle' }, i), S('text', { x: X(0) - 6, y: Y(i) + 4, 'text-anchor': 'end' }, i)); }
    g.append(S('text', { x: X(R) - 4, y: Y(0) - 6, 'text-anchor': 'end', 'font-weight': 700, fill: C.ink }, 'x'), S('text', { x: X(0) + 8, y: Y(R) + 12, 'font-weight': 700, fill: C.ink }, 'y'));
    return g;
  }
  const poly = (P, fill, stroke, dash) => S('polygon', { points: P.map(([x, y]) => `${X(x)},${Y(y)}`).join(' '), fill, stroke, 'stroke-width': 3, 'stroke-dasharray': dash || '', 'stroke-linejoin': 'round' });
  function mirror(k) { if (k === 'rx') return S('line', { x1: X(-R), x2: X(R), y1: Y(0), y2: Y(0), stroke: '#E5484D', 'stroke-width': 3 });
    if (k === 'ry') return S('line', { x1: X(0), x2: X(0), y1: Y(-R), y2: Y(R), stroke: '#E5484D', 'stroke-width': 3 });
    if (k === 'rxy') return S('line', { x1: X(-R), x2: X(R), y1: Y(-R), y2: Y(R), stroke: '#E5484D', 'stroke-width': 3 }); return ''; }

  function explore(box, t) {
    let k = 'ry', shape = 'flag', v = [3, -2]; const svg = S('svg', { viewBox: `0 0 ${SZ} ${SZ}`, class: 'board', style: 'max-width:560px;margin:0 auto', 'aria-label': 'Mặt phẳng toạ độ, hình gốc và ảnh' });
    const read = t.h('div', { class: 'read' }), vx = t.slider('Tịnh tiến ngang', -6, 6, 1, v[0], x => { v[0] = x; draw(); }), vy = t.slider('Tịnh tiến dọc', -6, 6, 1, v[1], y => { v[1] = y; draw(); });
    const draw = () => { const P = SHAPES[shape], Q = apply(k, P, v); svg.innerHTML = ''; svg.append(axes(), mirror(k), poly(P, '#BFD7FF', C.pri), poly(Q, '#FFD9B399', '#FF9F43', '6 4'));
      vx.hidden = vy.hidden = k !== 'tr';
      read.innerHTML = ''; read.append(t.h('span', {}, t.h('b', {}, k === 'tr' ? `Tịnh tiến theo vectơ (${v[0]}, ${v[1]})` : T[k].vi)),
        t.h('span', { class: 'tonly' }, `Đỉnh đầu: (${P[0].join(', ')}) → (${Q[0].join(', ')})`), t.h('span', { class: 'en' }, 'Hình xanh là hình gốc, hình cam nét đứt là ảnh. Ảnh luôn có cùng kích thước với hình gốc.')); };
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Phép biến hình'),
      t.seg('Phép', [['rx', 'Đối xứng trục x'], ['ry', 'Đối xứng trục y'], ['rxy', 'Đối xứng y = x'], ['r90', 'Quay 90°'], ['r180', 'Quay 180°'], ['tr', 'Tịnh tiến']], k, x => { k = x; draw(); }),
      vx, vy, t.seg('Hình', [['flag', 'Lá cờ'], ['L', 'Chữ L'], ['tri', 'Tam giác']], shape, x => { shape = x; draw(); }), read)));
    draw();
  }

  function game(box, t) {
    t.challenge(n => {
      const shape = t.pick(Object.keys(SHAPES)), P = SHAPES[shape];
      if (n % 2) { const ks = ['rx', 'ry', 'r90', 'r180', 'tr'], k = t.pick(n === 5 ? ['rxy', 'r270', 'r90'] : ks), v = [t.rnd(-5, -1), t.rnd(1, 4)], Q = apply(k, P, v); let got = null;
        const opts = n === 5 ? ['rxy', 'r270', 'r90', 'r180'] : ['rx', 'ry', 'r90', 'r180', 'tr'];
        return { q: 'Hình cam là ảnh của hình xanh qua phép nào?', draw: b => { const s = S('svg', { viewBox: `0 0 ${SZ} ${SZ}`, class: 'board', style: 'max-width:420px;margin:0 auto' }); s.append(axes(), poly(P, '#BFD7FF', C.pri), poly(Q, '#FFD9B3', '#FF9F43')); b.append(s, t.seg('Phép', opts.map(o => [o, o === 'tr' ? 'Tịnh tiến' : T[o].vi]), null, x => { got = x; })); },
          check: () => got === k || (got ? 'Chưa đúng. Thử nhìn một đỉnh: nó đi đến đâu?' : 'Chọn một đáp án.') }; }
      // draw the image: tap grid points to place the corners of the image in order (shapes with whole-number corners only)
      const P2 = SHAPES[t.pick(['L', 'tri'])], k = t.pick(['rx', 'ry', 'r180']), Q = apply(k, P2, [0, 0]), got = [];
      return { q: `Bấm các điểm lưới để vẽ ảnh của hình xanh qua phép: ${T[k].vi.toLowerCase()} (theo thứ tự đỉnh 1, 2, 3, …).`,
        draw: b => { const s = S('svg', { viewBox: `0 0 ${SZ} ${SZ}`, class: 'board', style: 'max-width:420px;margin:0 auto' }), lay = S('g');
          const redraw = () => { lay.innerHTML = ''; if (got.length > 1) lay.append(S('polyline', { points: got.map(([x, y]) => `${X(x)},${Y(y)}`).join(' '), fill: 'none', stroke: '#FF9F43', 'stroke-width': 3 }));
            got.forEach(([x, y], i) => lay.append(S('circle', { cx: X(x), cy: Y(y), r: 7, fill: '#FF9F43' }), S('text', { x: X(x) + 9, y: Y(y) - 7, 'font-family': F, 'font-size': 13, 'font-weight': 700 }, i + 1))); };
          s.append(axes(), mirror(k), poly(P2, '#BFD7FF', C.pri), lay); P2.forEach(([x, y], i) => s.append(S('text', { x: X(x) + 6, y: Y(y) - 6, 'font-family': F, 'font-size': 13, 'font-weight': 700, fill: C.pri }, i + 1)));
          s.addEventListener('click', e => { const p = t.pt(s, e); if (got.length < P2.length) got.push([Math.round((p.x - O) / U) - R, R - Math.round((p.y - O) / U)]); redraw(); });
          b.append(s, t.h('button', { onclick: () => { got.length = 0; redraw(); } }, 'Vẽ lại')); },
        check: () => got.length < P2.length ? `Cần ${P2.length} đỉnh, mới có ${got.length}.` : got.every((p, i) => Math.round(Q[i][0]) === p[0] && Math.round(Q[i][1]) === p[1]) || 'Có đỉnh chưa đúng chỗ. Bấm "Vẽ lại".' };
    });
  }

  { const P = SHAPES.tri; console.assert(apply('r90', P)[1].join() === '-1,5' && apply('rx', P)[2].join() === '2,-3' && apply('tr', P, [2, -1])[0].join() === '4,0' && apply('rxy', P)[2].join() === '3,2', 'transform self-check'); }

  CamSim.add({ id: 'transform', subject: 'maths', stages: '6–9', title: { vi: 'Đối xứng & phép biến hình', en: 'Reflections, rotations and translations' },
    units: ['S6 Transformations', 'S7–S9 Position and transformation'],
    goals: ['Lấy đối xứng qua trục x, trục y và đường y = x.', 'Quay 90° và 180° quanh gốc toạ độ.', 'Tịnh tiến theo vectơ.', 'Ảnh luôn bằng hình gốc.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); g.append(S('line', { x1: 120, x2: 120, y1: 10, y2: 120, stroke: '#E5484D', 'stroke-width': 3 }), S('polygon', { points: '60,100 60,30 100,45 80,60 80,100', fill: '#BFD7FF', stroke: C.pri, 'stroke-width': 3 }), S('polygon', { points: '180,100 180,30 140,45 160,60 160,100', fill: '#FFD9B3', stroke: '#FF9F43', 'stroke-width': 3, 'stroke-dasharray': '6 4' })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
