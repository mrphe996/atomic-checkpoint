/* M3 Tia số & số nguyên: drag points on a number line, add/subtract as jumps, a thermometer, and a challenge. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial';
  // horizontal line -R..R mapped to x 50..850
  const X = (v, R) => 50 + 800 * (v + R) / (2 * R);
  function axis(R, y, step) {
    const g = S('g', { stroke: C.ink, 'stroke-width': 2, 'font-family': F, 'font-size': 14, 'text-anchor': 'middle' });
    g.append(S('line', { x1: 40, x2: 860, y1: y, y2: y }), S('path', { d: `M860,${y}l-10,-6v12z M40,${y}l10,-6v12z`, fill: C.ink }));
    for (let v = -R; v <= R; v += step) { const x = X(v, R), big = v % (step * 5) === 0 || R <= 10;
      g.append(S('line', { x1: x, x2: x, y1: y - (big ? 10 : 6), y2: y + (big ? 10 : 6) }));
      if (big) g.append(S('text', { x, y: y + 30, stroke: 'none', fill: v < 0 ? C.pri : v > 0 ? '#C0392B' : C.ink, 'font-weight': v === 0 ? 800 : 500 }, v)); }
    return g;
  }
  const dot = (x, y, col, lab) => S('g', {}, S('line', { x1: x, x2: x, y1: y - 34, y2: y, stroke: col, 'stroke-width': 3 }), S('circle', { cx: x, cy: y - 44, r: 16, fill: col, stroke: C.ink, 'stroke-width': 2 }),
    S('text', { x, y: y - 39, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 800, 'font-size': 15, fill: '#fff' }, lab));
  const stepOf = R => R <= 10 ? 1 : R <= 20 ? 1 : 2;

  function explore(box, t) {
    let R = 10, a = -3, b = 5;
    const svg = S('svg', { viewBox: '0 0 900 260', class: 'board', 'aria-label': 'Tia số có hai điểm A và B' }), read = t.h('div', { class: 'read' });
    const gA = S('g', { 'aria-label': 'Điểm A' }), gB = S('g', { 'aria-label': 'Điểm B' }), base = S('g'), span = S('g');
    svg.append(base, span, gA, gB);
    const val = x => t.clamp(Math.round((x - 50) / 800 * 2 * R - R), -R, R);
    t.drag(svg, gA, x => { a = val(x); draw(); }, null, dx => { a = t.clamp(a + dx, -R, R); draw(); });
    t.drag(svg, gB, x => { b = val(x); draw(); }, null, dx => { b = t.clamp(b + dx, -R, R); draw(); });
    function draw() {
      base.innerHTML = ''; base.append(axis(R, 170, stepOf(R)));
      span.innerHTML = ''; span.append(S('line', { x1: X(a, R), x2: X(b, R), y1: 215, y2: 215, stroke: '#9AA5B8', 'stroke-width': 3, 'stroke-dasharray': '6 5' }),
        S('text', { x: (X(a, R) + X(b, R)) / 2, y: 240, 'text-anchor': 'middle', 'font-family': F, 'font-size': 14, fill: C.mut }, `cách nhau ${Math.abs(a - b)}`));
      gA.innerHTML = ''; gA.append(dot(X(a, R), 170, '#FF9F43', 'A')); gB.innerHTML = ''; gB.append(dot(X(b, R), 170, C.pri, 'B'));
      const sym = a < b ? '<' : a > b ? '>' : '=';
      read.innerHTML = ''; read.append(t.h('span', {}, 'A = ', t.h('b', {}, a), '   B = ', t.h('b', {}, b)), t.h('span', {}, t.h('b', {}, `${a} ${sym} ${b}`)),
        t.h('span', {}, `Khoảng cách: ${Math.abs(a - b)}`), t.h('span', { class: 'tonly' }, `Giá trị tuyệt đối: |A| = ${Math.abs(a)}, |B| = ${Math.abs(b)}. Số đối của A: ${-a}`));
    }
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Tia số'),
      t.seg('Phạm vi', [[10, '−10…10'], [20, '−20…20'], [50, '−50…50']], R, v => { R = v; a = t.clamp(a, -R, R); b = t.clamp(b, -R, R); draw(); }),
      t.h('p', { class: 'en' }, 'Kéo A và B (hoặc chọn rồi dùng phím ← →). Số nằm bên phải luôn lớn hơn.'), read)));
    draw();
  }

  function jumps(box, t) {
    let a = 3, op = '+', b = -5; const R = 15;
    const svg = S('svg', { viewBox: '0 0 900 280', class: 'board' }), read = t.h('div', { class: 'read' });
    function draw() {
      const c = op === '+' ? a + b : a - b, ok = Math.abs(c) <= R; svg.innerHTML = '';
      svg.append(axis(R, 200, 1));
      svg.append(dot(X(a, R), 200, '#FF9F43', a));
      if (ok) { const x0 = X(a, R), x1 = X(c, R), mid = (x0 + x1) / 2, up = 110 - Math.min(60, Math.abs(x1 - x0) / 6);
        if (c !== a) svg.append(S('path', { d: `M${x0},150 Q${mid},${up} ${x1},150`, fill: 'none', stroke: '#2EAD6B', 'stroke-width': 4 }), S('path', { d: `M${x1},152 l${x1 > x0 ? -12 : 12},-10 l${x1 > x0 ? 2 : -2},12z`, fill: '#2EAD6B' }),
          S('text', { x: mid, y: up + 18, 'text-anchor': 'middle', 'font-family': F, 'font-size': 16, 'font-weight': 700, fill: '#2EAD6B' }, `${c > a ? '→' : '←'} ${Math.abs(c - a)} bước`));
        svg.append(S('circle', { cx: X(c, R), cy: 200, r: 9, fill: '#2EAD6B', stroke: C.ink, 'stroke-width': 2 })); }
      svg.append(S('text', { x: 450, y: 50, 'text-anchor': 'middle', 'font-family': F, 'font-size': 32, 'font-weight': 800, fill: C.ink }, `${a} ${op} ${b < 0 ? '(' + b + ')' : b} = ${ok ? c : '?'}`));
      read.innerHTML = ''; read.append(t.h('span', {}, ok ? '' : 'Kết quả ra ngoài tia số.'),
        t.h('span', {}, op === '+' ? (b >= 0 ? 'Cộng số dương: đi sang phải.' : 'Cộng số âm: đi sang trái.') : (b >= 0 ? 'Trừ số dương: đi sang trái.' : 'Trừ số âm: đi sang phải (giống cộng số dương).')),
        t.h('span', { class: 'tonly' }, op === '-' ? `${a} − ${b < 0 ? '(' + b + ')' : b} = ${a} + ${b < 0 ? -b : '(' + -b + ')'}` : ''));
    }
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Phép tính'),
      t.slider('Số bắt đầu', -10, 10, 1, a, v => { a = v; draw(); }), t.seg('Phép', [['+', 'Cộng +'], ['-', 'Trừ −']], op, v => { op = v; draw(); }),
      t.slider('Số thứ hai', -10, 10, 1, b, v => { b = v; draw(); }), read)));
    draw();
  }

  function thermo(box, t) {
    let T = 4;
    const svg = S('svg', { viewBox: '110 -175 240 640', class: 'board', style: 'max-width:190px;margin:0 auto' }), read = t.h('div', { class: 'read' });
    const Y = v => 400 - (v + 20) * 9; const knob = S('g', { 'aria-label': 'Nhiệt độ, dùng phím ↑ ↓' });
    const scale = S('g', { 'font-family': F, 'font-size': 14 });
    for (let v = -20; v <= 40; v += 2) scale.append(S('line', { x1: 230, x2: v % 10 ? 240 : 248, y1: Y(v), y2: Y(v), stroke: C.ink, 'stroke-width': 2 }), v % 10 ? '' : S('text', { x: 256, y: Y(v) + 5, fill: v < 0 ? C.pri : C.ink, 'font-weight': v === 0 ? 800 : 500 }, v + ' °C'));
    const liquid = S('rect', { x: 205, width: 20, fill: '#E5484D' });
    svg.append(S('rect', { x: 196, y: Y(40) - 20, width: 38, height: Y(-20) - Y(40) + 30, rx: 19, fill: '#fff', stroke: C.ink, 'stroke-width': 3 }), S('circle', { cx: 215, cy: 425, r: 28, fill: '#E5484D', stroke: C.ink, 'stroke-width': 3 }),
      liquid, scale, S('line', { x1: 150, x2: 250, y1: Y(0), y2: Y(0), stroke: C.pri, 'stroke-dasharray': '4 4' }), knob);
    const draw = () => { liquid.setAttribute('y', Y(T)); liquid.setAttribute('height', 430 - Y(T)); knob.innerHTML = '';
      knob.append(S('path', { d: `M150,${Y(T)} l26,-14 v28z`, fill: C.sun, stroke: C.ink, 'stroke-width': 2 }));
      read.innerHTML = ''; read.append(t.h('span', {}, 'Nhiệt độ: ', t.h('b', {}, `${T} °C`)), t.h('span', {}, T < 0 ? `Dưới 0 độ ${-T} độ: nước đóng băng.` : T === 0 ? 'Đúng 0 °C: nước bắt đầu đóng băng.' : 'Trên 0 °C.')); };
    t.drag(svg, knob, (x, y) => { T = t.clamp(Math.round((400 - y) / 9 - 20), -20, 40); draw(); }, null, (dx, dy) => { T = t.clamp(T - dy, -20, 40); draw(); });
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Nhiệt kế'), t.h('p', { class: 'en' }, 'Kéo mũi tên vàng lên hoặc xuống. Nhiệt kế là một tia số dựng đứng.'), read,
      t.h('div', { class: 'row' }, t.h('button', { onclick: () => { T = t.clamp(T + 5, -20, 40); draw(); } }, 'Ấm lên 5°'), t.h('button', { onclick: () => { T = t.clamp(T - 5, -20, 40); draw(); } }, 'Lạnh đi 5°')))));
    draw();
  }

  function game(box, t) {
    t.challenge(n => {
      const R = 10, svg = S('svg', { viewBox: '0 0 900 220', class: 'board' }), g = S('g'); let v = 0;
      const place = () => { g.innerHTML = ''; g.append(dot(X(v, R), 160, C.pri, '?')); };
      svg.append(axis(R, 160, 1), g); place();
      t.drag(svg, g, x => { v = t.clamp(Math.round((x - 50) / 800 * 2 * R - R), -R, R); place(); }, null, dx => { v = t.clamp(v + dx, -R, R); place(); });
      let target, q;
      if (n <= 2) { target = t.rnd(-9, -1); q = `Kéo điểm đến số ${target}.`; }
      else if (n <= 4) { const a = t.rnd(-6, 6), b = t.pick([-1, 1]) * t.rnd(2, 7), op = t.pick(['+', '−']); target = op === '+' ? a + b : a - b;
        if (Math.abs(target) > R) { target = a; q = `Kéo điểm đến ${a}.`; } else q = `Tính bằng tia số: ${a} ${op} ${b < 0 ? '(' + b + ')' : b} = ?  Kéo điểm đến kết quả.`; }
      else { const m = t.rnd(2, 6) * -1; target = m - 3; q = `Buổi sáng trời ${m} °C, buổi tối lạnh thêm 3 độ. Kéo điểm đến nhiệt độ buổi tối.`; }
      return { q, draw: b => b.append(svg), check: () => v === target || (v > target ? 'Kết quả nhỏ hơn, dịch sang trái.' : 'Kết quả lớn hơn, dịch sang phải.') };
    });
  }

  CamSim.add({ id: 'number-line', subject: 'maths', stages: '4–8', title: { vi: 'Tia số & số nguyên', en: 'Number line and integers' },
    units: ['S4 Number line', 'S6 Negative numbers', 'S7–S8 Integers'],
    goals: ['So sánh số nguyên: số bên phải lớn hơn.', 'Cộng/trừ số nguyên là bước nhảy sang phải/trái.', 'Trừ một số âm giống cộng số dương.', 'Nhiệt độ âm trên nhiệt kế.'],
    icon: () => S('svg', { viewBox: '0 0 900 260' }, axis(5, 170, 1), dot(X(-2, 5), 170, '#FF9F43', 'A'), dot(X(3, 5), 170, C.pri, 'B')),
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'jumps', name: 'Cộng & trừ', build: jumps }, { id: 'thermo', name: 'Nhiệt kế', build: thermo }, { id: 'game', name: 'Thử thách', build: game }] });
})();
