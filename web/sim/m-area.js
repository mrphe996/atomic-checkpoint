/* M8 Diện tích & chu vi: paint unit squares on a grid, see area and perimeter live; challenge builds shapes to a target. */
(function () {
  const { S, C } = CamSim;
  const W = 14, H = 9, U = 44, OX = 20, OY = 20;
  // area = cells; perimeter = cell edges not shared with another cell
  function measure(on) { let a = 0, p = 0;
    for (const k of on) { a++; const [x, y] = k.split(',').map(Number); for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) if (!on.has(`${x + dx},${y + dy}`)) p++; }
    return { a, p }; }
  const isRect = on => { if (!on.size) return false; const xs = [...on].map(k => +k.split(',')[0]), ys = [...on].map(k => +k.split(',')[1]);
    const w = Math.max(...xs) - Math.min(...xs) + 1, h = Math.max(...ys) - Math.min(...ys) + 1; return w * h === on.size ? [w, h] : false; };

  // paintable grid; returns { svg, on, redraw }
  function board(t, onchange, colour = '#FF9F43') {
    const on = new Set(), svg = S('svg', { viewBox: `0 0 ${W * U + 2 * OX} ${H * U + 2 * OY}`, class: 'board', 'aria-label': 'Lưới ô vuông, bấm hoặc kéo để tô' });
    const grid = S('g', { stroke: '#C9D3E3', 'stroke-width': 1 }), cells = S('g'), edge = S('path', { fill: 'none', stroke: C.ink, 'stroke-width': 4, 'stroke-linecap': 'round' });
    for (let x = 0; x <= W; x++) grid.append(S('line', { x1: OX + x * U, x2: OX + x * U, y1: OY, y2: OY + H * U }));
    for (let y = 0; y <= H; y++) grid.append(S('line', { y1: OY + y * U, y2: OY + y * U, x1: OX, x2: OX + W * U }));
    svg.append(cells, grid, edge);
    let mode = null, cur = [0, 0];
    const cellAt = e => { const p = t.pt(svg, e); return [Math.floor((p.x - OX) / U), Math.floor((p.y - OY) / U)]; };
    const paint = ([x, y]) => { if (x < 0 || y < 0 || x >= W || y >= H) return; const k = `${x},${y}`; if (mode === 'add') on.add(k); else on.delete(k); redraw(); };
    svg.addEventListener('pointerdown', e => { const c = cellAt(e); mode = on.has(c.join(',')) ? 'del' : 'add'; svg.setPointerCapture(e.pointerId); paint(c); });
    svg.addEventListener('pointermove', e => { if (mode) paint(cellAt(e)); });
    const stop = () => { if (mode) { mode = null; onchange && onchange(); } };
    svg.addEventListener('pointerup', stop); svg.addEventListener('pointercancel', stop);
    // keyboard: arrows move the cursor, space toggles
    svg.setAttribute('tabindex', '0');
    const cursor = S('rect', { width: U, height: U, fill: 'none', stroke: '#FFD84D', 'stroke-width': 4, visibility: 'hidden' }); svg.append(cursor);
    svg.addEventListener('focus', () => cursor.setAttribute('visibility', 'visible')); svg.addEventListener('blur', () => cursor.setAttribute('visibility', 'hidden'));
    svg.addEventListener('keydown', e => { const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key];
      if (d) { e.preventDefault(); cur = [t.clamp(cur[0] + d[0], 0, W - 1), t.clamp(cur[1] + d[1], 0, H - 1)]; }
      else if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); mode = on.has(cur.join(',')) ? 'del' : 'add'; paint(cur); mode = null; onchange && onchange(); }
      cursor.setAttribute('x', OX + cur[0] * U); cursor.setAttribute('y', OY + cur[1] * U); });
    function redraw() {
      cells.innerHTML = ''; let d = '';
      for (const k of on) { const [x, y] = k.split(',').map(Number), X = OX + x * U, Y = OY + y * U;
        cells.append(S('rect', { x: X, y: Y, width: U, height: U, fill: colour }));
        if (!on.has(`${x},${y - 1}`)) d += `M${X},${Y}h${U}`; if (!on.has(`${x},${y + 1}`)) d += `M${X},${Y + U}h${U}`;
        if (!on.has(`${x - 1},${y}`)) d += `M${X},${Y}v${U}`; if (!on.has(`${x + 1},${y}`)) d += `M${X + U},${Y}v${U}`; }
      edge.setAttribute('d', d); onchange && onchange(true);
    }
    return { svg, on, redraw };
  }

  function explore(box, t) {
    const read = t.h('div', { class: 'read' });
    const B = board(t, () => { const { a, p } = measure(B.on), r = isRect(B.on); read.innerHTML = '';
      read.append(t.h('span', {}, 'Diện tích: ', t.h('b', {}, a), ' ô vuông'), t.h('span', {}, 'Chu vi: ', t.h('b', {}, p), ' cạnh ô'),
        r ? t.h('span', { class: 'tonly' }, `Hình chữ nhật ${r[0]} × ${r[1]}: diện tích = ${r[0]} × ${r[1]} = ${a}; chu vi = 2 × (${r[0]} + ${r[1]}) = ${p}`) : ''); });
    const preset = (w, hh) => { B.on.clear(); for (let x = 0; x < w; x++) for (let y = 0; y < hh; y++) B.on.add(`${x + 2},${y + 2}`); B.redraw(); };
    box.append(t.h('div', { class: 'play' }, B.svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Đo hình'),
      t.h('p', { class: 'en' }, 'Bấm hoặc kéo trên lưới để tô ô vuông. Kéo lên ô đã tô để xoá. Bàn phím: phím mũi tên + Space.'), read,
      t.h('h3', {}, 'Hình mẫu'), t.h('div', { class: 'chips' }, [[3, 4], [6, 2], [4, 4], [12, 1]].map(([w, hh]) => t.h('button', { onclick: () => preset(w, hh) }, `${w} × ${hh}`))),
      t.h('button', { onclick: () => { B.on.clear(); B.redraw(); } }, 'Xoá hết'),
      t.h('p', { class: 'en' }, 'Thử: hình 4×4 và hình 12×1 có cùng diện tích không? Cùng chu vi không?'))));
    B.redraw();
  }

  function game(box, t) {
    t.challenge(n => {
      const B = board(t); let q, check;
      const area = t.rnd(6, 16);
      if (n === 1) { q = `Tô một hình có diện tích ${area} ô vuông.`; check = () => { const { a } = measure(B.on); return a === area || `Hình của bạn có diện tích ${a}.`; }; }
      else if (n === 2) { const [w, hh] = t.pick([[3, 4], [2, 5], [4, 5], [3, 6], [2, 7]]); q = `Tô một hình chữ nhật diện tích ${w * hh} ô vuông.`;
        check = () => { const r = isRect(B.on); return (r && r[0] * r[1] === w * hh) || (!r ? 'Hình chưa phải là hình chữ nhật đặc.' : `Diện tích đang là ${B.on.size}.`); }; }
      else if (n === 3) { const p = t.pick([10, 12, 14, 16]); q = `Tô một hình chữ nhật có chu vi ${p}.`;
        check = () => { const r = isRect(B.on), m = measure(B.on); return (r && m.p === p) || (!r ? 'Hình chưa phải là hình chữ nhật.' : `Chu vi đang là ${m.p}.`); }; }
      else if (n === 4) { q = 'Tô một hình có diện tích 12 và chu vi 14.'; check = () => { const m = measure(B.on); return (m.a === 12 && m.p === 14) || `Diện tích ${m.a}, chu vi ${m.p}.`; }; }
      else { q = 'Tô hình có diện tích 8 và chu vi LỚN NHẤT có thể (các ô phải nối cạnh với nhau).';
        check = () => { const m = measure(B.on); if (m.a !== 8) return `Diện tích đang là ${m.a}.`; if (!connected(B.on)) return 'Các ô phải nối liền nhau bằng cạnh.'; return m.p === 18 || `Chu vi ${m.p}. Có thể dài hơn nữa!`; }; }
      return { q, draw: b => { b.append(B.svg); B.redraw(); }, check };
    });
  }
  function connected(on) { const k0 = [...on][0], seen = new Set([k0]), st = [k0];
    while (st.length) { const [x, y] = st.pop().split(',').map(Number); for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = `${x + dx},${y + dy}`; if (on.has(k) && !seen.has(k)) { seen.add(k); st.push(k); } } }
    return seen.size === on.size; }

  // self-check: 3x4 rectangle has area 12, perimeter 14; a line of 8 has perimeter 18
  { const r = new Set(); for (let x = 0; x < 3; x++) for (let y = 0; y < 4; y++) r.add(`${x},${y}`); const m = measure(r); console.assert(m.a === 12 && m.p === 14 && isRect(r), 'area self-check');
    const l = new Set(Array.from({ length: 8 }, (_, i) => `${i},0`)); console.assert(measure(l).p === 18 && connected(l), 'perimeter self-check'); }

  CamSim.add({ id: 'area', subject: 'maths', stages: '3–7', title: { vi: 'Diện tích & chu vi', en: 'Area and perimeter' },
    units: ['S3 Area', 'S4–S5 Area and perimeter', 'S7 Shapes, area and volume'],
    goals: ['Diện tích = số ô vuông phủ kín hình.', 'Chu vi = độ dài đường bao quanh.', 'Cùng diện tích nhưng chu vi có thể khác nhau.', 'Hình chữ nhật: S = dài × rộng, P = 2 × (dài + rộng).'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); for (let x = 0; x < 4; x++) for (let y = 0; y < 3; y++) g.append(S('rect', { x: 60 + x * 30, y: 20 + y * 30, width: 30, height: 30, fill: '#FF9F43', stroke: '#fff', 'stroke-width': 2 })); g.append(S('rect', { x: 60, y: 20, width: 120, height: 90, fill: 'none', stroke: C.ink, 'stroke-width': 4 })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
