/* M13 Hình khối 3D & hình khai triển: build a cuboid from unit cubes (volume, surface area), see its net; challenge: volume, surface area and "is this a net of a cube?". */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial';
  const vol = (l, w, h) => l * w * h, area = (l, w, h) => 2 * (l * w + l * h + w * h);
  // isometric cube at grid (i, j, k)
  const ISO = (i, j, k, s) => [i * s * 0.87 - j * s * 0.87, -k * s + (i + j) * s * 0.5];
  function cuboid(l, w, h, s = 30) {
    const A = s * 0.87, Bh = s * 0.5;   // the picture's edges: w·A left of the first cube, l·A right, h·s above, (l+w−2)·Bh + s below
    const svg = S('svg', { viewBox: `${-w * A - 10} ${-h * s - 10} ${(l + w) * A + 20} ${h * s + (l + w - 2) * Bh + s + 20}`, class: 'board', style: 'max-height:340px', 'aria-label': `Hình hộp ${l} × ${w} × ${h} xếp từ khối lập phương` }), g = S('g');
    const cubes = []; for (let k = 0; k < h; k++) for (let j = w - 1; j >= 0; j--) for (let i = l - 1; i >= 0; i--) cubes.push([i, j, k]);
    cubes.sort((a, b) => (a[2] - b[2]) || ((b[0] + b[1]) - (a[0] + a[1])));
    cubes.forEach(([i, j, k]) => { const [x, y] = ISO(i, j, k, s), a = s * 0.87, b = s * 0.5;
      g.append(S('path', { d: `M${x},${y} l${a},${-b} l${-a},${-b} l${-a},${b}z`, fill: '#FFD9B3', stroke: C.ink, 'stroke-width': 1.2 }),
        S('path', { d: `M${x},${y} l${-a},${-b} v${s} l${a},${b}z`, fill: '#FF9F43', stroke: C.ink, 'stroke-width': 1.2 }),
        S('path', { d: `M${x},${y} l${a},${-b} v${s} l${-a},${b}z`, fill: '#E67E22', stroke: C.ink, 'stroke-width': 1.2 })); });
    svg.append(g); return svg;
  }
  // cross-shaped net of an l × w × h cuboid
  function net(l, w, h, u = 22) {
    const W = (2 * l + 2 * w) * u, H = (w * 2 + h) * u, svg = S('svg', { viewBox: `-10 -10 ${W + 20} ${H + 20}`, class: 'board', 'aria-label': 'Hình khai triển' });
    const R = (x, y, a, b, f, lab) => svg.append(S('rect', { x: x * u, y: y * u, width: a * u, height: b * u, fill: f, stroke: C.ink, 'stroke-width': 2 }), S('text', { x: (x + a / 2) * u, y: (y + b / 2) * u + 5, 'text-anchor': 'middle', 'font-family': F, 'font-size': 13 }, lab));
    R(w, 0, l, w, '#FFE9A8', `${l}×${w}`); R(0, w, w, h, '#C9EFD5', `${w}×${h}`); R(w, w, l, h, '#BFD7FF', `${l}×${h}`); R(w + l, w, w, h, '#C9EFD5', `${w}×${h}`); R(2 * w + l, w, l, h, '#BFD7FF', `${l}×${h}`); R(w, w + h, l, w, '#FFE9A8', `${l}×${w}`);
    return svg;
  }
  // six-square layouts on a 4×4 grid: the 11 cube nets plus some that do not fold
  const GOOD = ['0,1|1,1|2,1|3,1|1,0|1,2', '0,1|1,1|2,1|3,1|0,0|0,2', '0,1|1,1|2,1|3,1|1,0|2,2', '0,1|1,1|2,1|3,1|0,0|1,2', '0,1|1,1|2,1|3,1|0,0|3,2', '0,1|1,1|2,1|3,1|1,0|3,2',
    '0,0|1,0|1,1|2,1|3,1|2,2', '0,0|1,0|1,1|2,1|2,2|3,2', '0,0|1,0|2,0|2,1|3,1|4,1', '0,0|1,0|1,1|2,1|3,1|3,2', '0,0|1,0|1,1|2,1|3,1|1,2'];
  const BAD = ['0,0|1,0|2,0|3,0|4,0|2,1', '0,0|1,0|0,1|1,1|2,1|3,1', '0,1|1,1|2,1|1,0|1,2|2,2', '0,0|1,0|2,0|0,1|1,1|2,1', '0,1|1,1|2,1|3,1|1,0|2,0', '0,0|0,1|0,2|1,2|2,2|2,1'];
  function layout(code, u = 36) { const cells = code.split('|').map(c => c.split(',').map(Number)), svg = S('svg', { viewBox: `-5 -5 ${5 * u + 10} ${3 * u + 10}`, class: 'board', style: 'max-width:360px;margin:0 auto', 'aria-label': 'Sáu hình vuông' });
    cells.forEach(([x, y]) => svg.append(S('rect', { x: x * u, y: y * u, width: u, height: u, fill: '#BFD7FF', stroke: C.ink, 'stroke-width': 2 }))); return svg; }

  function explore(box, t) {
    let l = 4, w = 3, h = 2; const left = t.h('div'), read = t.h('div', { class: 'read' });
    const draw = () => { left.innerHTML = ''; left.append(t.h('div', { style: 'display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;align-items:center' }, cuboid(l, w, h), net(l, w, h))); read.innerHTML = '';
      read.append(t.h('span', {}, 'Thể tích: ', t.h('b', {}, `${vol(l, w, h)} khối`), ` = ${l} × ${w} × ${h}`),
        t.h('span', {}, 'Diện tích toàn phần: ', t.h('b', {}, area(l, w, h)), ' ô vuông'), t.h('span', { class: 'tonly' }, `= 2 × (${l}×${w} + ${l}×${h} + ${w}×${h}) = 2 × ${l * w + l * h + w * h}`)); };
    box.append(t.h('div', { class: 'play' }, left, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Hình hộp chữ nhật'),
      t.slider('Dài', 1, 6, 1, l, v => { l = v; draw(); }), t.slider('Rộng', 1, 5, 1, w, v => { w = v; draw(); }), t.slider('Cao', 1, 5, 1, h, v => { h = v; draw(); }),
      t.h('p', { class: 'en' }, 'Hình khai triển gồm 6 mặt: 3 cặp mặt giống nhau. Cộng diện tích 6 mặt để được diện tích toàn phần.'), read)));
    draw();
  }

  function game(box, t) {
    t.challenge(n => {
      if (n === 2 || n === 5) { const ok = Math.random() < 0.5, code = ok ? t.pick(GOOD) : t.pick(BAD); let got = null;
        return { q: 'Sáu hình vuông này có gấp được thành hình lập phương không?', draw: b => b.append(layout(code), t.seg('Đáp án', [[true, 'Gấp được'], [false, 'Không gấp được']], null, v => { got = v; })),
          check: () => got === ok || (got === null ? 'Chọn một đáp án.' : 'Chưa đúng. Tưởng tượng gấp từng mặt lên: có hai mặt nào chồng lên nhau không?') }; }
      const l = t.rnd(2, 5), w = t.rnd(2, 4), h = t.rnd(1, 4), inp = t.num('Đáp án'), isVol = n !== 3;
      return { q: isVol ? `Thể tích hình hộp ${l} × ${w} × ${h} là bao nhiêu khối?` : `Diện tích toàn phần của hình hộp ${l} × ${w} × ${h} là bao nhiêu ô vuông?`,
        draw: b => b.append(n === 4 ? net(l, w, h) : cuboid(l, w, h, 26), t.h('div', { class: 'qrow' }, inp)),
        check: () => inp.val() === (isVol ? vol(l, w, h) : area(l, w, h)) || (isVol ? 'Thể tích = dài × rộng × cao.' : 'Cộng diện tích 6 mặt.') };
    });
  }

  // a die rolled across the squares puts one face on each; a cube net uses all six faces once
  function isNet(code) {
    const cells = code.split('|').map(c => c.split(',').map(Number)), key = c => c.join(','), set = new Set(cells.map(key));
    const seen = new Map([[key(cells[0]), { B: 0, T: 1, N: 2, S: 3, E: 4, W: 5 }]]), q = [cells[0]];
    const roll = (d, [dx, dy]) => dx === 1 ? { ...d, B: d.E, E: d.T, T: d.W, W: d.B } : dx === -1 ? { ...d, B: d.W, W: d.T, T: d.E, E: d.B } : dy === 1 ? { ...d, B: d.S, S: d.T, T: d.N, N: d.B } : { ...d, B: d.N, N: d.T, T: d.S, S: d.B };
    while (q.length) { const c = q.shift(), d = seen.get(key(c)); for (const v of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const n = [c[0] + v[0], c[1] + v[1]]; if (set.has(key(n)) && !seen.has(key(n))) { seen.set(key(n), roll(d, v)); q.push(n); } } }
    return seen.size === 6 && new Set([...seen.values()].map(d => d.B)).size === 6;
  }
  // self-check: volume and area; the "folds" list really folds and the "does not fold" list does not
  console.assert(vol(4, 3, 2) === 24 && area(4, 3, 2) === 52 && GOOD.length === 11 && GOOD.every(isNet) && !BAD.some(isNet), 'solids self-check');

  CamSim.add({ id: 'solids', subject: 'maths', stages: '3–9', title: { vi: 'Hình khối 3D & hình khai triển', en: '3D shapes and nets' },
    units: ['S3 3D shapes', 'S4 Investigating 3D', 'S6 3D', 'S7–S9 Volume and surface area'],
    goals: ['Thể tích = số khối lập phương = dài × rộng × cao.', 'Diện tích toàn phần là tổng diện tích các mặt.', 'Nhận ra hình khai triển của hình lập phương.'],
    icon: () => cuboid(3, 2, 2, 22),
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
