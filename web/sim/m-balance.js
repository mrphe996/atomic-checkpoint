/* M19 Cân phương trình: boxes of x and unit weights on a balance; do the same thing to both sides (take away, divide) until one box is alone; challenge: solve equations. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial';
  // a side is { x, n }: x boxes and n unit weights; the scale tips by (left − right) at the true x
  const val = (s, x) => s.x * x + s.n;
  const eq = (L, R) => `${L.x ? (L.x > 1 ? L.x : '') + 'x' : ''}${L.x && L.n ? ' + ' : ''}${L.n || !L.x ? L.n : ''} = ${R.x ? (R.x > 1 ? R.x : '') + 'x' : ''}${R.x && R.n ? ' + ' : ''}${R.n || !R.x ? R.n : ''}`;

  function scale(L, R, x) {
    const d = Math.max(-1, Math.min(1, (val(L, x) - val(R, x)) / 6)), ang = d * 10, svg = S('svg', { viewBox: '0 0 700 330', class: 'board', 'aria-label': `Cái cân: ${eq(L, R)}` });
    svg.append(S('path', { d: 'M350,120 L320,300 L380,300 Z', fill: '#9AA5B8' }), S('rect', { x: 260, y: 296, width: 180, height: 14, rx: 6, fill: C.ink }));
    const arm = S('g', { transform: `rotate(${ang} 350 120)` }); arm.append(S('rect', { x: 60, y: 114, width: 580, height: 12, rx: 6, fill: C.ink }), S('circle', { cx: 350, cy: 120, r: 12, fill: '#FFC83D', stroke: C.ink, 'stroke-width': 3 }));
    const pan = (cx, s) => { const g = S('g', { transform: `rotate(${-ang} ${cx} 120)` }); g.append(S('line', { x1: cx, x2: cx - 80, y1: 120, y2: 230, stroke: C.mut, 'stroke-width': 2 }), S('line', { x1: cx, x2: cx + 80, y1: 120, y2: 230, stroke: C.mut, 'stroke-width': 2 }),
      S('path', { d: `M${cx - 100},230 h200 l-20,22 h-160 z`, fill: '#C9D3E3', stroke: C.ink, 'stroke-width': 2 }));
      let k = 0; const place = () => { const col = k % 6, row = Math.floor(k / 6); k++; return [cx - 90 + col * 30, 228 - (row + 1) * 30]; };
      for (let i = 0; i < s.x; i++) { const [x, y] = place(); g.append(S('rect', { x, y, width: 28, height: 28, rx: 4, fill: C.pri, stroke: C.ink }), S('text', { x: x + 14, y: y + 20, 'text-anchor': 'middle', fill: '#fff', 'font-family': F, 'font-weight': 800, 'font-size': 16 }, 'x')); }
      for (let i = 0; i < s.n; i++) { const [x, y] = place(); g.append(S('circle', { cx: x + 14, cy: y + 15, r: 12, fill: '#FF9F43', stroke: C.ink }), S('text', { x: x + 14, y: y + 20, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 700, 'font-size': 13 }, '1')); }
      return g; };
    arm.append(pan(110, L), pan(590, R)); svg.append(arm); return svg;
  }

  // the balance with buttons that change both sides at once
  function bench(t, L, R, x, onchange) {
    const holder = t.h('div'), msg = t.h('p', { class: 'fb', role: 'status' }), line = t.h('p', { style: 'font-size:22px;font-weight:700;text-align:center;margin:6px' });
    const draw = () => { holder.innerHTML = ''; holder.append(scale(L, R, x)); line.textContent = eq(L, R); onchange && onchange(); };
    const both = (f, ok, why) => { if (!ok()) { msg.className = 'fb bad'; msg.textContent = why; return; } f(L); f(R); msg.textContent = ''; draw(); };
    const k = t.num('số', 60); k.value = '1';
    const btns = t.h('div', { class: 'chips' },
      t.h('button', { onclick: () => { const v = k.val() || 1; both(s => { s.n -= v; }, () => L.n >= v && R.n >= v, `Mỗi bên phải có ít nhất ${v} quả cân.`); } }, 'Bỏ quả cân ở cả hai bên'),
      t.h('button', { onclick: () => { const v = k.val() || 1; both(s => { s.x -= v; }, () => L.x >= v && R.x >= v, `Mỗi bên phải có ít nhất ${v} hộp x.`); } }, 'Bỏ hộp x ở cả hai bên'),
      t.h('button', { onclick: () => { const v = k.val() || 1; both(s => { s.x /= v; s.n /= v; }, () => v > 1 && [L.x, L.n, R.x, R.n].every(q => q % v === 0), `Chỉ chia được khi mọi số ở hai bên đều chia hết cho ${v}.`); } }, 'Chia cả hai bên'));
    draw(); return t.h('div', {}, holder, line, t.h('div', { class: 'qrow' }, 'Số: ', k, btns), msg);
  }
  const solved = (L, R) => (L.x === 1 && !L.n && !R.x) || (R.x === 1 && !R.n && !L.x);

  function explore(box, t) {
    let x = 3, L, R; const holder = t.h('div'), read = t.h('div', { class: 'read' });
    const start = (a, b, c, d) => { L = { x: a, n: b }; R = { x: c, n: d }; holder.innerHTML = ''; holder.append(bench(t, L, R, x, show)); };
    const show = () => { read.innerHTML = ''; read.append(t.h('span', {}, 'Phương trình: ', t.h('b', {}, eq(L, R))), solved(L, R) ? t.h('span', { style: 'color:#2EAD6B;font-weight:700' }, `Xong! x = ${L.x ? R.n : L.n}`) : t.h('span', { class: 'en' }, 'Làm sao để một bên chỉ còn đúng một hộp x?'),
      t.h('span', { class: 'tonly' }, `Giá trị thật của x là ${x}. Cân luôn thăng bằng vì ta làm giống nhau ở hai bên.`)); };
    const presets = [[2, 5, 0, 11, 3], [3, 1, 1, 9, 4], [4, 2, 0, 14, 3], [5, 3, 2, 12, 3]];
    box.append(t.h('div', { class: 'play' }, holder, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Cân phương trình'),
      t.h('p', { class: 'en' }, 'Hộp xanh là x (chưa biết). Quả cam nặng 1. Làm cùng một việc ở cả hai bên thì cân vẫn thăng bằng.'),
      t.h('div', { class: 'chips' }, presets.map(([a, b, c, d, v]) => t.h('button', { onclick: () => { x = v; start(a, b, c, d); } }, eq({ x: a, n: b }, { x: c, n: d })))), read)));
    x = 3; start(2, 5, 0, 11);
  }

  function game(box, t) {
    t.challenge(n => {
      const x = t.rnd(1, 6), a = n <= 2 ? t.rnd(2, 4) : t.rnd(3, 5), c = n <= 2 ? 0 : t.rnd(1, a - 1), b = t.rnd(1, 6), d = (a - c) * x + b, L = { x: a, n: b }, R = { x: c, n: d }, inp = t.num('x');
      return { q: n % 2 ? `Giải phương trình ${eq(L, R)} trên cân, rồi viết x.` : `Giải ${eq(L, R)}. x = ?`, draw: bx => bx.append(n % 2 ? bench(t, L, R, x) : scale(L, R, x), t.h('div', { class: 'qrow' }, 'x = ', inp)),
        check: () => inp.val() === x || (Number.isNaN(inp.val()) ? 'Viết giá trị của x.' : `Thử lại: thay x = ${inp.val()} vào, hai bên chưa bằng nhau.`), why: () => `Kiểm tra: ${a} × ${x} + ${b} = ${a * x + b}${c ? ` và ${c} × ${x} + ${d} = ${c * x + d}` : ''}.` };
    });
  }

  console.assert(eq({ x: 2, n: 5 }, { x: 0, n: 11 }) === '2x + 5 = 11' && eq({ x: 1, n: 0 }, { x: 0, n: 3 }) === 'x = 3' && solved({ x: 1, n: 0 }, { x: 0, n: 3 }) && val({ x: 3, n: 1 }, 4) === 13, 'balance self-check');

  CamSim.add({ id: 'balance', subject: 'maths', stages: '7–9', title: { vi: 'Cân phương trình', en: 'Balancing equations' },
    units: ['S7–S8 Expressions, formulae and equations', 'S9 Equations and inequalities'],
    goals: ['Phương trình như một cái cân thăng bằng.', 'Làm cùng một việc ở hai bên.', 'Giải phương trình có x ở một bên và ở cả hai bên.', 'Kiểm tra nghiệm bằng cách thay vào.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); g.append(S('path', { d: 'M120,40 L105,115 L135,115 Z', fill: '#9AA5B8' }), S('rect', { x: 30, y: 36, width: 180, height: 8, rx: 4, fill: C.ink }), S('rect', { x: 45, y: 12, width: 22, height: 22, fill: C.pri }), S('circle', { cx: 185, cy: 24, r: 10, fill: '#FF9F43' }), S('circle', { cx: 162, cy: 24, r: 10, fill: '#FF9F43' })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
