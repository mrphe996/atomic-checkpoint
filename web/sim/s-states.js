/* S7 Trạng thái chất & mô hình hạt: heat or cool a substance, watch particles arrange as solid, liquid or gas; heating curve; challenge. */
(function () {
  const { S, C } = CamSim;
  const SUB = { water: { vi: 'Nước', mp: 0, bp: 100, lo: -50, hi: 150, col: '#3E9BE0' }, ethanol: { vi: 'Cồn (ethanol)', mp: -114, bp: 78, lo: -150, hi: 120, col: '#9B6BD9' },
    oxygen: { vi: 'Khí ôxi', mp: -218, bp: -183, lo: -250, hi: -150, col: '#2EAD6B' }, wax: { vi: 'Sáp nến', mp: 60, bp: 370, lo: 0, hi: 420, col: '#E8A33D' } };
  const stateOf = (s, T) => T < s.mp ? 'solid' : T < s.bp ? 'liquid' : 'gas';
  const VI = { solid: 'Rắn', liquid: 'Lỏng', gas: 'Khí' };

  // particle box on a canvas; set(state, heat 0..1) changes behaviour; returns { el, set, stop }
  function particles(colour) {
    const W = 420, H = 360, N = 48, r = 11, cv = document.createElement('canvas'); cv.width = W; cv.height = H; cv.className = 'board'; cv.style.maxWidth = '480px'; cv.setAttribute('role', 'img');
    const ctx = cv.getContext('2d'), P = [];
    const cols = 8; for (let i = 0; i < N; i++) { const row = Math.floor(i / cols), col = i % cols; P.push({ hx: 125 + col * 2 * r + (row % 2) * r, hy: H - 20 - row * 1.75 * r, x: 0, y: 0, vx: 0, vy: 0 }); }
    P.forEach(p => { p.x = p.hx; p.y = p.hy; });
    let st = 'solid', heat = .3, run = true, col = colour;
    function step() {
      if (st === 'solid') P.forEach(p => { const a = 1 + 4 * heat; p.x = p.hx + (Math.random() - .5) * a; p.y = p.hy + (Math.random() - .5) * a; p.vx = p.vy = 0; });
      else {
        const v = st === 'gas' ? 2.5 + 4 * heat : .8 + 1.5 * heat, g = st === 'liquid' ? .35 : 0;
        for (const p of P) { p.vy += g; p.vx += (Math.random() - .5) * .6; p.vy += (Math.random() - .5) * .6; }
        // soft repulsion so particles do not overlap; liquids also attract weakly
        for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) { const a = P[i], b = P[j], dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1;
          if (d < 2 * r) { const f = (2 * r - d) * .5 / d; a.x -= dx * f; a.y -= dy * f; b.x += dx * f; b.y += dy * f; const ux = dx / d, uy = dy / d, rel = (b.vx - a.vx) * ux + (b.vy - a.vy) * uy; if (rel < 0) { a.vx += rel * ux; a.vy += rel * uy; b.vx -= rel * ux; b.vy -= rel * uy; } }
          else if (st === 'liquid' && d < 3 * r) { const f = .02 / d; a.vx += dx * f; a.vy += dy * f; b.vx -= dx * f; b.vy -= dy * f; } }
        for (const p of P) { const s = Math.hypot(p.vx, p.vy) || 1; if (s > v) { p.vx *= v / s; p.vy *= v / s; } if (st === 'gas' && s < v * .6) { p.vx *= 1.1; p.vy *= 1.1; }
          p.x += p.vx; p.y += p.vy;
          if (p.x < r) { p.x = r; p.vx = Math.abs(p.vx); } if (p.x > W - r) { p.x = W - r; p.vx = -Math.abs(p.vx); }
          if (p.y < r) { p.y = r; p.vy = Math.abs(p.vy); } if (p.y > H - r) { p.y = H - r; p.vy = -Math.abs(p.vy) * (st === 'gas' ? 1 : .3); } }
      }
      ctx.fillStyle = '#FBFCFE'; ctx.fillRect(0, 0, W, H);
      ctx.strokeStyle = C.ink; ctx.lineWidth = 6; ctx.strokeRect(3, 3, W - 6, H - 6);
      for (const p of P) { ctx.beginPath(); ctx.arc(p.x, p.y, r - 1, 0, 7); ctx.fillStyle = col; ctx.fill(); ctx.lineWidth = 1.5; ctx.strokeStyle = C.ink; ctx.stroke();
        ctx.beginPath(); ctx.arc(p.x - 3, p.y - 3, 3, 0, 7); ctx.fillStyle = 'rgba(255,255,255,.7)'; ctx.fill(); }
      if (run && cv.isConnected) requestAnimationFrame(step); else run = false;
    }
    const api = { el: cv, set(s, h, c) { if (s === 'solid' && st !== 'solid') P.forEach(p => { p.x = p.hx; p.y = p.hy; }); st = s; heat = h; if (c) col = c; cv.setAttribute('aria-label', 'Các hạt ở thể ' + VI[s].toLowerCase()); } };
    requestAnimationFrame(step); return api;
  }

  function explore(box, t) {
    let sub = 'water', T = -20; const pb = particles(SUB.water.col), read = t.h('div', { class: 'read' });
    const sl = t.slider('Nhiệt độ', SUB.water.lo, SUB.water.hi, 1, T, v => { T = v; draw(); }, v => v + ' °C');
    function draw() { const s = SUB[sub], st = stateOf(s, T), heat = (T - s.lo) / (s.hi - s.lo); pb.set(st, heat, s.col);
      read.innerHTML = ''; read.append(t.h('span', {}, 'Thể: ', t.h('b', {}, VI[st])),
        t.h('span', {}, st === 'solid' ? 'Hạt xếp sát, đều đặn, chỉ rung tại chỗ.' : st === 'liquid' ? 'Hạt vẫn sát nhau nhưng trượt qua nhau; chất lỏng chảy và lấy hình dạng bình.' : 'Hạt ở xa nhau, chuyển động nhanh, lấp đầy cả bình.'),
        t.h('span', { class: 'tonly' }, `Nhiệt độ nóng chảy ${s.mp} °C · nhiệt độ sôi ${s.bp} °C`)); }
    box.append(t.h('div', { class: 'play' }, pb.el, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Chất'),
      t.seg('Chất', Object.entries(SUB).map(([k, s]) => [k, s.vi]), sub, v => { sub = v; const s = SUB[v]; sl.input.min = s.lo; sl.input.max = s.hi; T = s.lo + Math.round((s.mp - s.lo) / 2); sl.setv(T); draw(); }),
      sl, t.h('div', { class: 'row' }, t.h('button', { onclick: () => { T = Math.min(SUB[sub].hi, T + 10); sl.setv(T); draw(); } }, '🔥 Đun nóng'), t.h('button', { onclick: () => { T = Math.max(SUB[sub].lo, T - 10); sl.setv(T); draw(); } }, '❄ Làm lạnh')), read)));
    draw();
  }

  // heating curve: constant heating; temperature stays flat while melting and boiling
  function curve(box, t) {
    const s = SUB.water, pb = particles(s.col), read = t.h('div', { class: 'read' });
    const svg = S('svg', { viewBox: '0 0 420 260', class: 'board' }), pts = []; let T = -30, melt = 0, boil = 0, time = 0, on = false, id;
    const gx = x => 50 + x * 3.4, gy = v => 220 - (v + 40) * 1.2;
    const base = S('g', { 'font-family': 'Lexend, Arial', 'font-size': 12, fill: C.mut });
    base.append(S('line', { x1: 50, x2: 400, y1: 220, y2: 220, stroke: C.ink, 'stroke-width': 2 }), S('line', { x1: 50, x2: 50, y1: 20, y2: 220, stroke: C.ink, 'stroke-width': 2 }),
      S('text', { x: 400, y: 245, 'text-anchor': 'end' }, 'thời gian →'), S('text', { x: 12, y: 16 }, '°C'));
    [0, 100].forEach(v => base.append(S('line', { x1: 50, x2: 400, y1: gy(v), y2: gy(v), stroke: '#C9D3E3', 'stroke-dasharray': '4 4' }), S('text', { x: 44, y: gy(v) + 4, 'text-anchor': 'end' }, v)));
    const path = S('polyline', { fill: 'none', stroke: '#E5484D', 'stroke-width': 3 }); svg.append(base, path);
    function tick() {
      time++; if (T < 0 || (melt >= 1 && T < 100) || boil >= 1) T += 2.5; else if (T >= 100) boil = Math.min(1, boil + .05); else melt = Math.min(1, melt + .06);
      if (T > 130) T = 130; pts.push(`${gx(time)},${gy(T)}`); path.setAttribute('points', pts.join(' ')); draw(); if (time >= 102) stop(); }
    const stop = () => { on = false; clearInterval(id); btn.textContent = '🔥 Bật bếp'; };
    const btn = t.h('button', { class: 'pri', onclick: () => { if (on) return stop(); if (time >= 102) { time = 0; T = -30; melt = boil = 0; pts.length = 0; } on = true; btn.textContent = '⏸ Tắt bếp'; id = setInterval(() => { if (!svg.isConnected) return stop(); tick(); }, 120); } }, '🔥 Bật bếp');
    function draw() { const st = T < 0 ? 'solid' : T < 100 ? (melt < 1 ? 'solid' : 'liquid') : (boil < 1 ? 'liquid' : 'gas'); pb.set(st, .5);
      read.innerHTML = ''; read.append(t.h('span', {}, 'Nhiệt độ: ', t.h('b', {}, Math.round(T) + ' °C')),
        t.h('span', {}, T >= 0 && melt < 1 && T < 1 ? `Đang nóng chảy ${Math.round(melt * 100)}% · nhiệt độ đứng yên` : T >= 100 && boil < 1 ? `Đang sôi ${Math.round(boil * 100)}% · nhiệt độ đứng yên` : 'Thể: ' + VI[st]),
        t.h('span', { class: 'tonly' }, 'Đoạn nằm ngang: năng lượng dùng để tách các hạt ra, không làm nóng thêm.')); }
    box.append(t.h('div', { class: 'play' }, t.h('div', {}, pb.el, svg), t.h('div', { class: 'panel' }, t.h('h3', {}, 'Đun nóng nước đá'), t.h('p', { class: 'en' }, 'Bếp cấp nhiệt đều. Quan sát đồ thị: có lúc nhiệt độ không tăng. Vì sao?'), btn, read)));
    draw();
  }

  function game(box, t) {
    t.challenge(n => {
      const keys = Object.keys(SUB), k = t.pick(keys), s = SUB[k];
      if (n <= 3) { const st = t.pick(['solid', 'liquid', 'gas']), T = st === 'solid' ? t.rnd(s.lo, s.mp - 5) : st === 'liquid' ? t.rnd(s.mp + 3, s.bp - 3) : t.rnd(s.bp + 5, s.hi);
        let pick = null;
        return { q: `${s.vi} ở ${T} °C là thể gì? (nóng chảy ở ${s.mp} °C, sôi ở ${s.bp} °C)`, draw: b => b.append(t.seg('Thể', [['solid', 'Rắn'], ['liquid', 'Lỏng'], ['gas', 'Khí']], null, v => { pick = v; })),
          check: () => pick === null ? 'Hãy chọn một thể.' : pick === st || (T < s.mp ? 'Thấp hơn nhiệt độ nóng chảy.' : T < s.bp ? 'Nằm giữa nhiệt độ nóng chảy và nhiệt độ sôi.' : 'Cao hơn nhiệt độ sôi.'), why: () => `${T} °C → thể ${VI[st].toLowerCase()}.` }; }
      const want = t.pick(['liquid', 'gas', 'solid']); let T = want === 'solid' ? s.hi : s.lo; const pb = particles(s.col);
      const upd = () => pb.set(stateOf(s, T), (T - s.lo) / (s.hi - s.lo)); upd();
      return { q: `Chỉnh nhiệt độ để ${s.vi.toLowerCase()} ở thể ${VI[want].toLowerCase()}.`, draw: b => { b.append(t.h('div', { class: 'play' }, pb.el, t.h('div', { class: 'panel' }, t.slider('Nhiệt độ', s.lo, s.hi, 1, T, v => { T = v; upd(); }, v => v + ' °C')))); },
        check: () => stateOf(s, T) === want || `Ở ${T} °C nó đang ở thể ${VI[stateOf(s, T)].toLowerCase()}.` };
    });
  }

  console.assert(stateOf(SUB.water, -1) === 'solid' && stateOf(SUB.water, 50) === 'liquid' && stateOf(SUB.water, 100) === 'gas', 'states self-check');

  CamSim.add({ id: 'states-of-matter', subject: 'science', stages: '5–8', title: { vi: 'Trạng thái chất & mô hình hạt', en: 'States of matter' },
    units: ['S5 States and properties of matter', 'S7 Properties of materials', 'S8 Pressure and diffusion'],
    goals: ['Rắn: hạt xếp sát, rung tại chỗ. Lỏng: sát nhau, trượt qua nhau. Khí: xa nhau, chuyển động nhanh.', 'Mỗi chất có nhiệt độ nóng chảy và nhiệt độ sôi riêng.', 'Khi nóng chảy hay sôi, nhiệt độ không đổi dù vẫn được cấp nhiệt.'],
    icon: () => { const s = S('svg', { viewBox: '0 0 240 130' }); [[30, 'solid'], [100, 'liquid'], [170, 'gas']].forEach(([x, st], i) => { s.append(S('rect', { x, y: 20, width: 60, height: 90, fill: '#fff', stroke: C.ink, 'stroke-width': 3 }));
      for (let k = 0; k < 9; k++) { const cx = st === 'solid' ? x + 14 + (k % 3) * 16 : st === 'liquid' ? x + 12 + (k % 4) * 12 + (k > 3 ? 6 : 0) : x + 10 + (k * 23) % 44, cy = st === 'solid' ? 102 - Math.floor(k / 3) * 16 : st === 'liquid' ? 102 - Math.floor(k / 4) * 11 : 30 + (k * 37) % 72;
        s.append(S('circle', { cx, cy, r: 6, fill: '#3E9BE0', stroke: C.ink })); } }); return s; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'curve', name: 'Đường đun nóng', build: curve }, { id: 'game', name: 'Thử thách', build: game }] });
})();
