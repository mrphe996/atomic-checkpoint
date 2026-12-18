/* M10 Tam giác & tứ giác: drag the corners of a shape on a grid; the sim names it and lists its properties (equal sides, parallel sides, right angles). */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial', U = 40, GW = 16, GH = 10, O = 20;
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1]], cross = (a, b) => a[0] * b[1] - a[1] * b[0], dot = (a, b) => a[0] * b[0] + a[1] * b[1], len2 = a => dot(a, a);
  // segments p1p2 and p3p4 cross (not at shared ends)
  const crosses = (p1, p2, p3, p4) => { const d = (a, b, c) => Math.sign(cross(sub(b, a), sub(c, a))); return d(p1, p2, p3) * d(p1, p2, p4) < 0 && d(p3, p4, p1) * d(p3, p4, p2) < 0; };

  function describe(P) {
    const n = P.length, E = P.map((p, i) => sub(P[(i + 1) % n], p)), L = E.map(len2);
    const right = P.filter((_, i) => dot(E[(i + n - 1) % n], E[i]) === 0).length;
    const eqPairs = []; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) if (L[i] === L[j]) eqPairs.push([i, j]);
    if (n === 3) {
      if (cross(E[0], E[1]) === 0) return { name: 'không phải tam giác (ba điểm thẳng hàng)', props: [] };
      const eq = new Set(eqPairs.flat()).size;
      const name = (eq === 3 ? 'tam giác đều' : eq === 2 ? 'tam giác cân' : 'tam giác thường') + (right ? ' vuông' : '');
      return { name, props: [`${eq === 3 ? 3 : eq === 2 ? 2 : 0} cạnh bằng nhau`, `${right} góc vuông`, right ? '' : P.some((_, i) => dot(E[(i + n - 1) % n], E[i]) > 0) ? 'có một góc tù' : 'ba góc nhọn'].filter(Boolean) };
    }
    if (crosses(P[0], P[1], P[2], P[3]) || crosses(P[1], P[2], P[3], P[0]) || E.some(e => !len2(e))) return { name: 'không phải tứ giác (các cạnh cắt nhau)', props: [] };
    const par = [cross(E[0], E[2]) === 0, cross(E[1], E[3]) === 0].filter(Boolean).length;
    const all = L.every(v => v === L[0]), kite = (L[0] === L[1] && L[2] === L[3]) || (L[1] === L[2] && L[3] === L[0]);
    const name = all && right === 4 ? 'hình vuông' : right === 4 ? 'hình chữ nhật' : all ? 'hình thoi' : par === 2 ? 'hình bình hành' : par === 1 ? 'hình thang' : kite ? 'hình cánh diều' : 'tứ giác thường';
    return { name, props: [`${par} cặp cạnh song song`, `${right} góc vuông`, all ? '4 cạnh bằng nhau' : par === 2 ? 'các cạnh đối bằng nhau' : kite ? '2 cặp cạnh kề bằng nhau' : ''].filter(Boolean) };
  }

  function board(t, P, onchange) {
    const svg = S('svg', { viewBox: `0 0 ${GW * U + 2 * O} ${GH * U + 2 * O}`, class: 'board', 'aria-label': 'Lưới, kéo các đỉnh của hình' });
    const grid = S('g', { stroke: '#D6DEEA' }); for (let x = 0; x <= GW; x++) grid.append(S('line', { x1: O + x * U, x2: O + x * U, y1: O, y2: O + GH * U })); for (let y = 0; y <= GH; y++) grid.append(S('line', { y1: O + y * U, y2: O + y * U, x1: O, x2: O + GW * U }));
    const poly = S('polygon', { fill: '#BFD7FF99', stroke: C.ink, 'stroke-width': 4, 'stroke-linejoin': 'round' }), marks = S('g'), hs = P.map(() => S('g'));
    svg.append(grid, poly, marks, ...hs);
    const draw = () => { poly.setAttribute('points', P.map(p => `${O + p[0] * U},${O + p[1] * U}`).join(' '));
      marks.innerHTML = ''; const n = P.length;
      P.forEach((p, i) => { const a = sub(P[(i + n - 1) % n], p), b = sub(P[(i + 1) % n], p);
        if (dot(a, b) === 0 && len2(a) && len2(b)) { const ua = a.map(v => v / Math.sqrt(len2(a)) * 14), ub = b.map(v => v / Math.sqrt(len2(b)) * 14), X = O + p[0] * U, Y = O + p[1] * U;
          marks.append(S('path', { d: `M${X + ua[0]},${Y + ua[1]} l${ub[0]},${ub[1]} l${-ua[0]},${-ua[1]}`, fill: 'none', stroke: '#E5484D', 'stroke-width': 2.5 })); } });
      hs.forEach((h, i) => { h.innerHTML = ''; h.append(S('circle', { cx: O + P[i][0] * U, cy: O + P[i][1] * U, r: 13, fill: '#FFC83D', stroke: C.ink, 'stroke-width': 2 }),
        S('text', { x: O + P[i][0] * U, y: O + P[i][1] * U + 5, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 700, 'font-size': 13, 'pointer-events': 'none' }, 'ABCD'[i])); h.setAttribute('aria-label', `Đỉnh ${'ABCD'[i]} (${P[i][0]}, ${P[i][1]})`); });
      onchange && onchange(); };
    hs.forEach((h, i) => t.drag(svg, h, (x, y) => { P[i] = [t.clamp(Math.round((x - O) / U), 0, GW), t.clamp(Math.round((y - O) / U), 0, GH)]; draw(); }, null,
      (dx, dy) => { P[i] = [t.clamp(P[i][0] + dx, 0, GW), t.clamp(P[i][1] + dy, 0, GH)]; draw(); }));
    draw(); return svg;
  }

  function explore(box, t) {
    let P = [[3, 7], [9, 7], [11, 3], [5, 3]]; const holder = t.h('div'), read = t.h('div', { class: 'read' });
    const show = () => { const d = describe(P); read.innerHTML = ''; read.append(t.h('span', {}, 'Đây là: ', t.h('b', {}, d.name)), ...d.props.map(p => t.h('span', {}, '• ' + p))); };
    const redo = () => { holder.innerHTML = ''; holder.append(board(t, P, show)); };
    box.append(t.h('div', { class: 'play' }, holder, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Hình'),
      t.seg('Số đỉnh', [[3, 'Tam giác'], [4, 'Tứ giác']], 4, v => { P = v === 3 ? [[3, 8], [10, 8], [6, 2]] : [[3, 7], [9, 7], [11, 3], [5, 3]]; redo(); }),
      t.h('p', { class: 'en' }, 'Kéo các chấm vàng (hoặc chọn rồi dùng phím mũi tên). Góc vuông có dấu đỏ.'), read)));
    redo();
  }

  function game(box, t) {
    const goals = ['hình chữ nhật', 'hình thang', 'hình bình hành', 'hình thoi', 'hình cánh diều', 'hình vuông'];
    t.challenge(n => {
      if (n === 1) { const P = [[3, 8], [10, 8], [6, 3]], want = t.pick(['tam giác vuông', 'tam giác cân']);
        return { q: `Kéo các đỉnh để tạo một ${want === 'tam giác vuông' ? 'tam giác có một góc vuông' : 'tam giác cân (hai cạnh bằng nhau)'}.`, draw: b => b.append(board(t, P)),
          check: () => describe(P).name.includes(want.replace('tam giác ', '')) || `Hình của bạn: ${describe(P).name}.` }; }
      const want = goals[(n + t.rnd(0, 5)) % goals.length], P = [[2, 8], [8, 8], [9, 4], [3, 2]];
      return { q: `Kéo các đỉnh để tạo một ${want}.`, draw: b => b.append(board(t, P)), check: () => describe(P).name === want || `Hình của bạn: ${describe(P).name}.` };
    });
  }

  console.assert(describe([[0, 0], [4, 0], [4, 4], [0, 4]]).name === 'hình vuông' && describe([[0, 0], [6, 0], [6, 2], [0, 2]]).name === 'hình chữ nhật'
    && describe([[0, 0], [4, 0], [6, 3], [2, 3]]).name === 'hình bình hành' && describe([[0, 0], [6, 0], [4, 3], [2, 3]]).name === 'hình thang'
    && describe([[0, 0], [3, 4], [8, 4], [5, 0]]).name === 'hình thoi' && describe([[2, 0], [4, 2], [2, 6], [0, 2]]).name === 'hình cánh diều'
    && describe([[0, 0], [4, 0], [0, 3]]).name === 'tam giác thường vuông' && describe([[0, 0], [4, 0], [2, 3]]).name === 'tam giác cân'
    && describe([[0, 0], [4, 0], [0, 4], [4, 4]]).name.startsWith('không'), 'shapes self-check');

  CamSim.add({ id: 'shapes', subject: 'maths', stages: '5–8', title: { vi: 'Tam giác & tứ giác', en: 'Triangles and quadrilaterals' },
    units: ['S5–S6 2D shapes', 'S7–S8 Shapes and symmetry'],
    goals: ['Gọi tên tam giác và tứ giác theo tính chất.', 'Hình vuông cũng là hình chữ nhật và hình thoi.', 'Nhận ra cạnh song song, cạnh bằng nhau, góc vuông.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); g.append(S('polygon', { points: '50,105 150,105 190,30 90,30', fill: '#BFD7FF', stroke: C.ink, 'stroke-width': 4 })); [[50, 105], [150, 105], [190, 30], [90, 30]].forEach(([x, y]) => g.append(S('circle', { cx: x, cy: y, r: 9, fill: '#FFC83D', stroke: C.ink, 'stroke-width': 2 }))); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
