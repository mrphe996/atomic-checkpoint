/* M9 Góc & phép quay: drag one arm of an angle; read the size, the type and the fraction of a turn; a protractor can be laid on top. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial', CX = 330, CY = 260, R = 210;
  const kind = a => a === 0 ? 'góc không' : a < 90 ? 'góc nhọn' : a === 90 ? 'góc vuông' : a < 180 ? 'góc tù' : a === 180 ? 'góc bẹt' : a < 360 ? 'góc phản' : 'một vòng';
  const turn = a => ({ 90: '1/4 vòng', 180: '1/2 vòng', 270: '3/4 vòng', 360: '1 vòng' })[a] || '';
  const P = (a, r = R) => [CX + r * Math.cos(-a * Math.PI / 180), CY + r * Math.sin(-a * Math.PI / 180)];

  function protractor() {
    const g = S('g', { opacity: 0.85 }); g.append(S('path', { d: `M${CX - 190},${CY} A190,190 0 0 1 ${CX + 190},${CY} Z`, fill: '#EAF2FF', stroke: C.pri, 'stroke-width': 2 }));
    for (let d = 0; d <= 180; d += 5) { const [x1, y1] = P(d, 190), [x2, y2] = P(d, d % 10 ? 180 : 170); g.append(S('line', { x1, y1, x2, y2, stroke: C.pri, 'stroke-width': d % 10 ? 1 : 2 }));
      if (d % 30 === 0) { const [tx, ty] = P(d, 152); g.append(S('text', { x: tx, y: ty + 5, 'text-anchor': 'middle', 'font-family': F, 'font-size': 14, fill: C.pri }, d)); } }
    return g;
  }
  // the angle picture; arm B is draggable when move is given (the handle lives in its own layer so a drag survives redraws)
  function picture(t, st, move, showPro) {
    const svg = S('svg', { viewBox: '0 0 660 300', class: 'board', 'aria-label': 'Góc, kéo một cạnh để đổi số đo' });
    const base = S('g'), hg = S('g', { 'aria-label': 'Cạnh quay' }); svg.append(base, hg);
    const draw = () => { base.innerHTML = ''; if (showPro()) base.append(protractor());
      const a = st.a, [bx, by] = P(a), big = a > 180 ? 1 : 0, r = 50, [ax, ay] = P(a, r);
      if (a > 0 && a < 360) base.append(S('path', { d: `M${CX},${CY} L${CX + r},${CY} A${r},${r} 0 ${big} 0 ${ax},${ay} Z`, fill: '#FFD9B3', stroke: '#FF9F43', 'stroke-width': 2 }));
      if (a === 90) base.append(S('path', { d: `M${CX + 22},${CY} v-22 h-22`, fill: 'none', stroke: C.ink, 'stroke-width': 2 }));
      base.append(S('line', { x1: CX, y1: CY, x2: CX + R, y2: CY, stroke: C.ink, 'stroke-width': 5, 'stroke-linecap': 'round' }),
        S('line', { x1: CX, y1: CY, x2: bx, y2: by, stroke: C.pri, 'stroke-width': 5, 'stroke-linecap': 'round' }), S('circle', { cx: CX, cy: CY, r: 7, fill: C.ink }));
      hg.innerHTML = ''; if (move) { hg.append(S('circle', { cx: bx, cy: by, r: 16, fill: '#FFC83D', stroke: C.ink, 'stroke-width': 2 })); hg.setAttribute('aria-label', `Cạnh quay, ${a} độ`); } };
    if (move) t.drag(svg, hg, (x, y) => { let d = Math.round(Math.atan2(CY - y, x - CX) * 180 / Math.PI); if (d < 0) d += 360; st.a = d; draw(); move(); }, null, (dx, dy) => { st.a = (st.a + (dx || -dy) + 360) % 360; draw(); move(); });
    draw(); svg.redraw = draw; return svg;
  }

  function explore(box, t) {
    const st = { a: 50 }; let pro = false; const read = t.h('div', { class: 'read' }), holder = t.h('div'); let svg;
    const show = () => { read.innerHTML = ''; read.append(t.h('span', { class: 'tonly' }, 'Số đo: ', t.h('b', {}, st.a + '°')), t.h('span', {}, 'Loại: ', t.h('b', {}, kind(st.a))),
      turn(st.a) ? t.h('span', {}, `Bằng ${turn(st.a)}`) : '', t.h('span', { class: 'tonly' }, `Góc còn lại cho đủ vòng: ${360 - st.a}°`)); };
    svg = picture(t, st, show, () => pro); holder.append(svg);
    box.append(t.h('div', { class: 'play' }, holder, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Góc'),
      t.h('p', { class: 'en' }, 'Kéo chấm vàng để quay cạnh xanh (ngược chiều kim đồng hồ). Dùng thước đo góc để đọc số đo. Chế độ giáo viên hiện số đo ngay.'),
      t.h('button', { 'aria-pressed': 'false', onclick: e => { pro = !pro; e.currentTarget.setAttribute('aria-pressed', String(pro)); svg.redraw(); } }, 'Thước đo góc'),
      t.h('div', { class: 'chips' }, [45, 90, 135, 180, 270].map(v => t.h('button', { onclick: () => { st.a = v; svg.redraw(); show(); } }, v + '°'))), read)));
    show();
  }

  function game(box, t) {
    t.challenge(n => {
      if (n <= 2) { const target = t.pick([30, 40, 60, 75, 120, 135, 150, 160]); const st = { a: 10 };
        return { q: `Kéo cạnh để tạo góc ${target}°. Dùng thước đo góc nhé.`, draw: b => b.append(picture(t, st, () => {}, () => true)), check: () => Math.abs(st.a - target) <= 2 || `Góc đang là ${st.a}°.` }; }
      const st = { a: n === 5 ? t.pick([200, 240, 300, 315]) : t.pick([35, 70, 90, 110, 165, 180]) }; let pickd = null;
      if (n === 3 || n === 5) { const opts = ['góc nhọn', 'góc vuông', 'góc tù', 'góc bẹt', 'góc phản'];
        return { q: 'Đây là loại góc gì?', draw: b => b.append(picture(t, st, null, () => false), t.seg('Loại góc', opts.map(o => [o, o]), null, v => { pickd = v; })),
          check: () => pickd === kind(st.a) || (pickd ? 'Chưa đúng. Nhọn < 90°, vuông = 90°, tù từ 90° đến 180°, phản > 180°.' : 'Chọn một đáp án.') }; }
      const inp = t.num('Số đo góc');
      return { q: 'Đo góc này (độ).', draw: b => b.append(picture(t, st, null, () => true), t.h('div', { class: 'qrow' }, inp, '°')), check: () => Math.abs(inp.val() - st.a) <= 2 || 'Đặt tâm thước vào đỉnh góc và đọc vạch ở cạnh xanh.' };
    });
  }

  console.assert(kind(45) === 'góc nhọn' && kind(90) === 'góc vuông' && kind(120) === 'góc tù' && kind(180) === 'góc bẹt' && kind(250) === 'góc phản' && turn(270) === '3/4 vòng', 'angles self-check');

  CamSim.add({ id: 'angles', subject: 'maths', stages: '3–9', title: { vi: 'Góc & phép quay', en: 'Angles and turns' },
    units: ['S3 Angles and movement', 'S4–S6 Angles', 'S7–S9 Angles and constructions'],
    goals: ['Góc là lượng quay.', 'Nhận biết góc nhọn, vuông, tù, bẹt, phản.', 'Đo góc bằng thước đo góc.', '1/4 vòng = 90°, 1/2 vòng = 180°.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); g.append(S('path', { d: 'M80,105 L120,105 A40,40 0 0 0 108,77 Z', fill: '#FFD9B3' }), S('line', { x1: 80, y1: 105, x2: 190, y2: 105, stroke: C.ink, 'stroke-width': 5 }), S('line', { x1: 80, y1: 105, x2: 150, y2: 25, stroke: C.pri, 'stroke-width': 5 })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
