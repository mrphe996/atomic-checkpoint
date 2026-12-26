/* M6 Phép nhân mô hình diện tích: a rectangle a × b split by tens and ones; each part is a smaller multiplication; add the parts. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial';
  // split a number into place parts: 47 → [40, 7]; 300 → [300]
  const parts = v => String(v).split('').map((d, i, a) => +d * 10 ** (a.length - 1 - i)).filter(Boolean);
  const COLS = ['#BFD7FF', '#FFD9B3', '#C9EFD5', '#FFE9A8', '#E6D4FF', '#FFC9CF'];

  function model(a, b, t, showProducts = true) {
    const pa = parts(a), pb = parts(b), W = 760, H = 380, sx = W / a, sy = H / b, svg = S('svg', { viewBox: `0 0 ${W + 120} ${H + 90}`, class: 'board', 'aria-label': `Hình chữ nhật ${a} nhân ${b}` });
    let y = 50;
    pb.forEach((q, j) => { let x = 100;
      pa.forEach((p, i) => { const w = p * sx, h = q * sy;
        svg.append(S('rect', { x, y, width: w, height: h, fill: COLS[(i + j * 2) % COLS.length], stroke: C.ink, 'stroke-width': 2 }));
        if (showProducts && w > 34 && h > 22) svg.append(S('text', { x: x + w / 2, y: y + h / 2 + 6, 'text-anchor': 'middle', 'font-family': F, 'font-size': Math.min(20, h * 0.5, w / 5), 'font-weight': 700, fill: C.ink }, `${p} × ${q} = ${p * q}`));
        if (j === 0) svg.append(S('text', { x: x + w / 2, y: 36, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 700, 'font-size': 20, fill: C.pri }, p));
        x += w; });
      svg.append(S('text', { x: 86, y: y + q * sy / 2 + 7, 'text-anchor': 'end', 'font-family': F, 'font-weight': 700, 'font-size': 20, fill: '#C0392B' }, q));
      y += q * sy; });
    return svg;
  }
  const sum = (a, b) => parts(a).flatMap(p => parts(b).map(q => p * q));

  function explore(box, t) {
    let a = 34, b = 6; const holder = t.h('div'), read = t.h('div', { class: 'read' });
    const draw = () => { holder.innerHTML = ''; holder.append(model(a, b, t)); const ps = sum(a, b); read.innerHTML = '';
      read.append(t.h('span', {}, t.h('b', {}, `${a} × ${b}`)), t.h('span', {}, `= (${parts(a).join(' + ')}) × (${parts(b).join(' + ')})`),
        t.h('span', {}, `= ${ps.join(' + ')}`), t.h('span', {}, '= ', t.h('b', {}, a * b)),
        t.h('span', { class: 'tonly' }, `Có ${ps.length} phần nhỏ: mỗi phần là một phép nhân dễ (nhân với số tròn chục, tròn trăm).`)); };
    box.append(t.h('div', { class: 'play' }, holder, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Hai thừa số'),
      t.slider('Thừa số thứ nhất', 2, 199, 1, a, v => { a = v; draw(); }), t.slider('Thừa số thứ hai', 2, 39, 1, b, v => { b = v; draw(); }),
      t.h('p', { class: 'en' }, 'Hình chữ nhật được cắt theo trăm, chục và đơn vị. Tính từng phần rồi cộng lại.'), read)));
    draw();
  }

  function game(box, t) {
    t.challenge(n => {
      const a = n <= 2 ? t.rnd(12, 49) : t.rnd(23, 99), b = n <= 2 ? t.rnd(3, 9) : t.rnd(12, 29), ps = sum(a, b);
      const ins = ps.map((_, i) => t.num(`Phần ${i + 1}`)), tot = t.num('Kết quả', 110);
      return { q: `Tính ${a} × ${b} bằng mô hình diện tích: viết từng phần, rồi cộng.`,
        draw: bx => { bx.append(model(a, b, t, false), t.h('div', { class: 'qrow' }, ...ins.flatMap((x, i) => i ? [' + ', x] : [x]), ' = ', tot)); },
        check: () => { const got = ins.map(x => x.val()).sort((x, y) => x - y), want = ps.slice().sort((x, y) => x - y);
          if (got.some(Number.isNaN)) return 'Điền đủ các phần nhé.';
          if (got.join() !== want.join()) return 'Có phần chưa đúng. Mỗi phần = số ở trên × số bên trái.';
          return tot.val() === a * b || 'Các phần đúng rồi, cộng lại cẩn thận nhé.'; },
        why: () => `${ps.join(' + ')} = ${a * b}.` };
    });
  }

  console.assert(parts(47).join() === '40,7' && parts(300).join() === '300' && sum(34, 6).reduce((x, y) => x + y) === 204 && sum(23, 15).reduce((x, y) => x + y) === 345, 'areamodel self-check');

  CamSim.add({ id: 'areamodel', subject: 'maths', stages: '3–6', title: { vi: 'Phép nhân mô hình diện tích', en: 'Area model multiplication' },
    units: ['S3–S4 Multiplication', 'S5 Multiplying and dividing'],
    goals: ['Tách thừa số theo hàng (chục, đơn vị).', 'Nhân từng phần rồi cộng lại.', 'Hiểu vì sao cách nhân theo cột đúng.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); [[30, 15, 120, 70, COLS[0]], [150, 15, 60, 70, COLS[1]], [30, 85, 120, 30, COLS[2]], [150, 85, 60, 30, COLS[3]]].forEach(([x, y, w, h, f]) => g.append(S('rect', { x, y, width: w, height: h, fill: f, stroke: C.ink, 'stroke-width': 2 }))); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
