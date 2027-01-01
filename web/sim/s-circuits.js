/* S17 Mạch điện: build circuits on a grid (battery, bulb, wire, switch, ammeter), solved live by nodal analysis; conductor tester; challenge. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial', NX = 8, NY = 5, D = 100, O = 50;
  const V_BAT = 3, R_BULB = 10, G_WIRE = 1000, G_BAT = 10; // battery 3 V with 0.1 Ω inside; bulb 10 Ω
  const key = (a, b) => a < b ? `${a}-${b}` : `${b}-${a}`;
  const nxy = n => [n % NX, Math.floor(n / NX)];

  /* solve: parts = Map edgeKey -> {type, a, b, dir, closed}; returns {I: Map key->current a→b, V: node volts, short} */
  function solve(parts) {
    const nodes = [...new Set([...parts.values()].flatMap(p => [p.a, p.b]))], idx = new Map(nodes.map((n, i) => [n, i])), N = nodes.length;
    const G = Array.from({ length: N }, () => new Float64Array(N + 1));
    nodes.forEach((_, i) => { G[i][i] += 1e-9; });
    const el = p => p.type === 'bulb' ? [1 / R_BULB, 0] : p.type === 'battery' ? [G_BAT, V_BAT * G_BAT * (p.dir || 1)] : p.type === 'switch' && !p.closed ? null : [G_WIRE, 0];
    for (const p of parts.values()) { const e = el(p); if (!e) continue; const [g, js] = e, i = idx.get(p.a), j = idx.get(p.b);
      G[i][i] += g; G[j][j] += g; G[i][j] -= g; G[j][i] -= g; G[j][N] += js; G[i][N] -= js; } // source pushes current a→b inside, i.e. + terminal at b when dir = 1
    for (let c = 0; c < N; c++) { let r = c; for (let k = c + 1; k < N; k++) if (Math.abs(G[k][c]) > Math.abs(G[r][c])) r = k; [G[c], G[r]] = [G[r], G[c]];
      for (let k = 0; k < N; k++) if (k !== c) { const f = G[k][c] / G[c][c]; if (f) for (let m = c; m <= N; m++) G[k][m] -= f * G[c][m]; } }
    const V = new Map(nodes.map((n, i) => [n, G[i][N] / G[i][i]])), I = new Map(); let short = false;
    for (const [k, p] of parts) { const e = el(p); if (!e) { I.set(k, 0); continue; } const cur = e[0] * (V.get(p.a) - V.get(p.b)) + e[1]; I.set(k, Math.abs(cur) < 1e-6 ? 0 : cur);
      if (p.type === 'battery' && Math.abs(cur) > 3) short = true; }
    return { I, V, short };
  }
  const glow = I => Math.min(1, I * I * R_BULB / (V_BAT * V_BAT / R_BULB)); // 1 = one bulb straight across one battery

  function draw(p, cur, x1, y1, x2, y2) {
    const g = S('g', { transform: `translate(${(x1 + x2) / 2},${(y1 + y2) / 2}) rotate(${y1 === y2 ? 0 : 90})` }), wire = (a, b) => S('line', { x1: a, x2: b, y1: 0, y2: 0, stroke: '#C77D3A', 'stroke-width': 7, 'stroke-linecap': 'round' });
    if (p.type === 'wire') g.append(wire(-50, 50));
    if (p.type === 'battery') { const d = p.dir || 1; g.append(wire(-50, 50), S('rect', { x: -32, y: -16, width: 64, height: 32, rx: 5, fill: '#2F3B57', stroke: C.ink, 'stroke-width': 2 }), S('rect', { x: d > 0 ? 4 : -32, y: -16, width: 28, height: 32, rx: 5, fill: '#FF9F43' }),
      S('rect', { x: d > 0 ? 32 : -38, y: -7, width: 6, height: 14, fill: '#9AA5B8' }), S('text', { x: d > 0 ? 18 : -18, y: 6, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 800, 'font-size': 18, fill: '#fff' }, '+'), S('text', { x: d > 0 ? -16 : 16, y: 6, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 800, 'font-size': 18, fill: '#fff' }, '−')); }
    if (p.type === 'bulb') { const b = glow(Math.abs(cur)); g.append(wire(-50, -14), wire(14, 50), b > .01 ? S('circle', { r: 24 + 26 * b, fill: '#FFE066', opacity: .25 + .45 * b }) : '',
      S('circle', { cy: -6, r: 21, fill: b > .01 ? `rgb(255,${Math.round(235 - 20 * b)},${Math.round(150 - 120 * b)})` : '#F4F7FC', stroke: C.ink, 'stroke-width': 2.5 }), S('path', { d: 'M-14,0 q7,-22 14,-6 q7,-22 14,6', fill: 'none', stroke: b > .01 ? '#E07B00' : '#5b6475', 'stroke-width': 2 }),
      S('rect', { x: -14, y: 12, width: 28, height: 10, fill: '#9AA5B8', stroke: C.ink, 'stroke-width': 1.5 })); }
    if (p.type === 'switch') g.append(wire(-50, -22), wire(22, 50), S('circle', { cx: -22, r: 6, fill: C.ink }), S('circle', { cx: 22, r: 6, fill: C.ink }),
      S('line', { x1: -22, y1: 0, x2: p.closed ? 22 : 12, y2: p.closed ? 0 : -30, stroke: C.ink, 'stroke-width': 6, 'stroke-linecap': 'round' }));
    if (p.type === 'ammeter') g.append(wire(-50, 50), S('circle', { r: 24, fill: '#fff', stroke: C.ink, 'stroke-width': 2.5 }), S('text', { y: -2, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 800, 'font-size': 15, fill: C.ink }, 'A'),
      S('text', { y: 14, 'text-anchor': 'middle', 'font-family': F, 'font-size': 11, fill: C.ink, transform: y1 === y2 ? '' : 'rotate(-90)' }, Math.abs(cur).toFixed(2)));
    return g;
  }

  // the builder; returns { parts, result() }
  function builder(box, t, opts = {}) {
    const parts = new Map(); let tool = 'wire', res = { I: new Map(), short: false }, phase = 0;
    const svg = S('svg', { viewBox: `0 0 ${O * 2 + (NX - 1) * D} ${O * 2 + (NY - 1) * D}`, class: 'board', 'aria-label': 'Bảng lắp mạch' });
    const lay = S('g'), flow = S('g'), hits = S('g'), dots = S('g'); svg.append(dots, lay, flow, hits);
    for (let n = 0; n < NX * NY; n++) { const [x, y] = nxy(n); dots.append(S('circle', { cx: O + x * D, cy: O + y * D, r: 5, fill: '#C9D3E3' })); }
    const edges = [];
    for (let n = 0; n < NX * NY; n++) { const [x, y] = nxy(n); if (x < NX - 1) edges.push([n, n + 1]); if (y < NY - 1) edges.push([n, n + NX]); }
    edges.forEach(([a, b]) => { const [x1, y1] = nxy(a), [x2, y2] = nxy(b), k = key(a, b);
      const hit = S('line', { x1: O + x1 * D + 12 * (x2 - x1), y1: O + y1 * D + 12 * (y2 - y1), x2: O + x2 * D - 12 * (x2 - x1), y2: O + y2 * D - 12 * (y2 - y1), stroke: 'transparent', 'stroke-width': 30, tabindex: 0, role: 'button', 'aria-label': `Đoạn ${k}`, style: 'cursor:pointer' });
      const act = () => { const p = parts.get(k);
        if (tool === 'erase') parts.delete(k);
        else if (p && p.type === tool && tool === 'switch') p.closed = !p.closed;
        else if (p && p.type === tool && tool === 'battery') p.dir = -(p.dir || 1);
        else parts.set(k, { type: tool, a, b, dir: 1, closed: true });
        update(); };
      hit.addEventListener('click', act); hit.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); act(); } });
      hit.addEventListener('pointerenter', () => hit.setAttribute('stroke', 'rgba(62,123,214,.18)')); hit.addEventListener('pointerleave', () => hit.setAttribute('stroke', 'transparent'));
      hits.append(hit); });
    const read = t.h('div', { class: 'read' });
    function update() {
      res = solve(parts); lay.innerHTML = '';
      for (const [k, p] of parts) { const [x1, y1] = nxy(p.a), [x2, y2] = nxy(p.b); lay.append(draw(p, res.I.get(k) || 0, O + x1 * D, O + y1 * D, O + x2 * D, O + y2 * D));
        if (t.teacher && p.type === 'bulb') { const I = Math.abs(res.I.get(k) || 0); lay.append(S('text', { x: O + (x1 + x2) * D / 2 + (y1 === y2 ? 0 : 34), y: O + (y1 + y2) * D / 2 + (y1 === y2 ? 46 : 4), 'font-family': F, 'font-size': 12, fill: C.mut, 'text-anchor': y1 === y2 ? 'middle' : 'start' }, `${I.toFixed(2)} A · ${(I * R_BULB).toFixed(1)} V`)); } }
      const bulbs = [...parts].filter(([, p]) => p.type === 'bulb'), lit = bulbs.filter(([k]) => glow(Math.abs(res.I.get(k))) > .05).length;
      read.innerHTML = ''; read.append(res.short ? t.h('b', { style: 'color:#E5484D' }, '⚠ Đoản mạch! Dòng điện đi thẳng qua dây, pin nóng lên.') : t.h('span', {}, `Bóng sáng: ${lit}/${bulbs.length}`),
        t.h('span', { class: 'tonly' }, `Pin ${V_BAT} V, bóng ${R_BULB} Ω. Dòng điện chạy từ cực + sang cực − (chấm vàng).`)); opts.onchange && opts.onchange();
    }
    // moving dots show current
    (function anim() { if (!svg.isConnected && phase > 2) return; phase += .02; flow.innerHTML = '';
      for (const [k, p] of parts) { const I = res.I.get(k) || 0; if (Math.abs(I) < .01) continue; const [x1, y1] = nxy(p.a), [x2, y2] = nxy(p.b), sp = Math.min(3, Math.abs(I) * 3), s = Math.sign(I);
        for (let q = 0; q < 3; q++) { let f = ((q / 3 + phase * sp * s) % 1 + 1) % 1; flow.append(S('circle', { cx: O + (x1 + (x2 - x1) * f) * D, cy: O + (y1 + (y2 - y1) * f) * D, r: 4, fill: C.sun, stroke: C.ink, 'stroke-width': 1 })); } }
      requestAnimationFrame(anim); })();
    const TOOLS = [['wire', 'Dây dẫn'], ['battery', 'Pin'], ['bulb', 'Bóng đèn'], ['switch', 'Công tắc'], ['ammeter', 'Ampe kế'], ['erase', 'Xoá']];
    const PRE = { one: [['battery', 9, 10], ['wire', 10, 11], ['wire', 11, 19], ['bulb', 19, 27], ['wire', 27, 26], ['wire', 26, 25], ['wire', 25, 17], ['wire', 17, 9]],
      series: [['battery', 9, 10], ['wire', 10, 11], ['wire', 11, 12], ['wire', 12, 20], ['bulb', 20, 28], ['wire', 28, 27], ['bulb', 27, 26], ['wire', 26, 25], ['wire', 25, 17], ['wire', 17, 9]],
      parallel: [['battery', 9, 10], ['wire', 10, 11], ['wire', 11, 12], ['bulb', 11, 19], ['wire', 19, 27], ['bulb', 12, 20], ['wire', 20, 28], ['wire', 28, 27], ['wire', 27, 26], ['wire', 26, 25], ['wire', 25, 17], ['wire', 17, 9]],
      switched: [['battery', 9, 10], ['switch', 10, 11], ['wire', 11, 19], ['bulb', 19, 27], ['wire', 27, 26], ['wire', 26, 25], ['wire', 25, 17], ['wire', 17, 9]] };
    const load = name => { parts.clear(); PRE[name].forEach(([type, a, b]) => parts.set(key(a, b), { type, a, b, dir: 1, closed: name !== 'switched' })); update(); };
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Dụng cụ'), t.seg('Dụng cụ', TOOLS, tool, v => { tool = v; }),
      t.h('p', { class: 'en' }, 'Chọn dụng cụ rồi bấm vào đoạn giữa hai chấm. Bấm lại vào pin để đổi chiều, vào công tắc để bật/tắt.'), read,
      opts.noPresets ? '' : t.h('h3', {}, 'Mạch mẫu'), opts.noPresets ? '' : t.h('div', { class: 'chips' }, [['one', '1 bóng'], ['series', 'Nối tiếp'], ['parallel', 'Song song'], ['switched', 'Có công tắc']].map(([k, l]) => t.h('button', { onclick: () => load(k) }, l))),
      t.h('button', { onclick: () => { parts.clear(); update(); } }, 'Xoá hết'))));
    if (opts.preset) load(opts.preset); else update();
    return { parts, result: () => res, solve };
  }

  // conductor tester: a fixed circuit with a gap; pick an object to bridge it
  const MAT = [['coin', 'Đồng xu', true], ['key', 'Chìa khoá sắt', true], ['foil', 'Giấy bạc (nhôm)', true], ['lead', 'Ruột bút chì (than chì)', true], ['eraser', 'Cục tẩy', false], ['ruler', 'Thước nhựa', false], ['wood', 'Que gỗ', false], ['glass', 'Cốc thuỷ tinh', false], ['paper', 'Tờ giấy', false]];
  function tester(box, t) {
    let cur = null; const svg = S('svg', { viewBox: '0 0 700 360', class: 'board' }), g = S('g'), read = t.h('div', { class: 'read' }), seen = new Map(); svg.append(g);
    const tbl = t.h('div', { class: 'read' });
    function drawT() { g.innerHTML = ''; const on = cur && cur[2];
      g.append(S('path', { d: 'M150,250 H100 V80 H600 V250 H460 M240,250 H300', fill: 'none', stroke: '#C77D3A', 'stroke-width': 7, 'stroke-linejoin': 'round' }));
      const bat = { type: 'battery', dir: 1 }; g.append(draw(bat, 0, 150, 250, 250, 250));
      g.append(draw({ type: 'bulb' }, on ? Math.sqrt(V_BAT * V_BAT / R_BULB / R_BULB) : 0, 300, 80, 400, 80));
      g.append(S('circle', { cx: 300, cy: 250, r: 9, fill: '#E5484D', stroke: C.ink, 'stroke-width': 2 }), S('circle', { cx: 460, cy: 250, r: 9, fill: C.ink }));
      if (cur) g.append(S('rect', { x: 300, y: 235, width: 160, height: 30, rx: 8, fill: cur[2] ? '#B9C2CF' : '#F2C38B', stroke: C.ink, 'stroke-width': 2 }), S('text', { x: 380, y: 300, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 700, fill: C.ink }, cur[1]));
      else g.append(S('text', { x: 380, y: 300, 'text-anchor': 'middle', 'font-family': F, 'font-size': 15, fill: C.mut }, 'Đặt một vật vào chỗ hở'));
      read.innerHTML = ''; if (cur) read.append(t.h('b', {}, cur[2] ? 'Đèn sáng: vật dẫn điện' : 'Đèn tắt: vật cách điện'));
      tbl.innerHTML = ''; tbl.append(t.h('b', {}, 'Bảng kết quả'), ...[...seen].map(([n, c]) => t.h('span', {}, `${c ? '💡' : '⚫'} ${n}`)));
    }
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Thử vật liệu'), t.h('div', { class: 'chips' }, MAT.map(m => t.h('button', { onclick: () => { cur = m; seen.set(m[1], m[2]); drawT(); } }, m[1]))), read, tbl,
      t.h('p', { class: 'tonly' }, 'Kim loại và than chì dẫn điện; nhựa, gỗ, thuỷ tinh, cao su là chất cách điện.'))));
    drawT();
  }

  function game(box, t) {
    const T = [
      ['Lắp mạch để một bóng đèn sáng.', r => r.lit >= 1 || 'Mạch phải khép kín: pin → dây → bóng → về pin.'],
      ['Lắp mạch có 2 bóng đèn NỐI TIẾP, cả hai cùng sáng.', r => (r.lit === 2 && r.series) || (r.lit < 2 ? 'Cả hai bóng phải sáng.' : 'Hai bóng phải nằm trên cùng một đường đi của dòng điện.')],
      ['Lắp mạch 2 bóng sáng RÕ NHẤT với 1 pin.', r => (r.lit === 2 && r.parallel && r.bats === 1) || (r.bats !== 1 ? 'Chỉ dùng 1 pin.' : 'Thử mắc song song: mỗi bóng có đường riêng về pin.')],
      ['Lắp mạch có công tắc bật/tắt được bóng đèn (để công tắc ĐANG TẮT).', r => r.switchOk || 'Khi công tắc tắt bóng phải tắt, khi bật bóng phải sáng.'],
      ['Dùng ampe kế đo dòng điện qua một bóng đèn đang sáng.', r => r.ammeterOk || 'Mắc ampe kế nối tiếp với bóng đèn đang sáng.']];
    t.challenge(n => { let B; const [q, ok] = T[n - 1];
      return { q, draw: b => { B = builder(b, t, { noPresets: true }); }, check: () => ok(analyse(B)) }; });
  }
  function analyse(B) {
    const { parts } = B, res = B.solve(parts), bulbs = [...parts].filter(([, p]) => p.type === 'bulb'), litK = bulbs.filter(([k]) => glow(Math.abs(res.I.get(k))) > .05).map(([k]) => k);
    const bats = [...parts.values()].filter(p => p.type === 'battery').length, Ib = litK.map(k => Math.abs(res.I.get(k)));
    const batI = [...parts].filter(([, p]) => p.type === 'battery').reduce((s, [k]) => s + Math.abs(res.I.get(k)), 0);
    const series = litK.length === 2 && Math.abs(Ib[0] - Ib[1]) < 1e-3 && Math.abs(batI - Ib[0]) < .02;
    const parallel = litK.length === 2 && Math.abs(batI - Ib[0] - Ib[1]) < .03 && Ib.every(i => glow(i) > .8);
    let switchOk = false; const sw = [...parts.values()].filter(p => p.type === 'switch');
    if (sw.length && sw.every(p => !p.closed) && !litK.length) { sw.forEach(p => p.closed = true); const r2 = B.solve(parts); switchOk = bulbs.some(([k]) => glow(Math.abs(r2.I.get(k))) > .05); sw.forEach(p => p.closed = false); }
    const ammeterOk = [...parts].some(([k, p]) => p.type === 'ammeter' && litK.some(b => Math.abs(Math.abs(res.I.get(k)) - Math.abs(res.I.get(b))) < 1e-3 && Math.abs(res.I.get(k)) > .05));
    return { lit: litK.length, series, parallel, bats, switchOk, ammeterOk };
  }

  // self-check: one bulb on one battery carries ~0.3 A; two in series ~0.15 A each
  { const P = new Map(), add = (type, a, b) => P.set(key(a, b), { type, a, b, dir: 1, closed: true });
    add('battery', 0, 1); add('bulb', 1, 9); add('wire', 9, 8); add('wire', 8, 0);
    const r = solve(P); console.assert(Math.abs(Math.abs(r.I.get(key(1, 9))) - 0.297) < .01, 'circuit self-check one bulb');
    P.delete(key(9, 8)); add('bulb', 9, 8); const r2 = solve(P); console.assert(Math.abs(Math.abs(r2.I.get(key(1, 9))) - 0.149) < .01, 'circuit self-check series'); }

  CamSim.add({ id: 'circuits', subject: 'science', stages: '2–9', title: { vi: 'Mạch điện', en: 'Circuit builder' },
    units: ['S2 Electricity', 'S4 Electricity and magnetism', 'S6 Forces and electricity', 'S7 Electricity', 'S9 Electrical circuits'],
    goals: ['Bóng chỉ sáng khi mạch khép kín.', 'Kim loại dẫn điện; nhựa, gỗ, thuỷ tinh cách điện.', 'Nối tiếp: chung một dòng, bóng mờ hơn. Song song: mỗi bóng một nhánh, sáng như khi đứng riêng.', 'Ampe kế mắc nối tiếp để đo dòng điện.'],
    icon: () => { const s = S('svg', { viewBox: '0 0 400 220' }); s.append(S('path', { d: 'M100,170 H50 V50 H350 V170 H300', fill: 'none', stroke: '#C77D3A', 'stroke-width': 7 }), draw({ type: 'battery', dir: 1 }, 0, 100, 170, 200, 170), S('line', { x1: 200, x2: 300, y1: 170, y2: 170, stroke: '#C77D3A', 'stroke-width': 7 }), draw({ type: 'bulb' }, .3, 150, 50, 250, 50)); return s; },
    screens: [{ id: 'build', name: 'Lắp mạch', build: (b, t) => builder(b, t, { preset: 'one' }) }, { id: 'tester', name: 'Vật dẫn điện', build: tester }, { id: 'game', name: 'Thử thách', build: game }] });
})();
