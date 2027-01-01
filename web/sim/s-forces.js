/* S13 Lực & chuyển động: tug of war (balanced vs unbalanced forces) and pushing a crate with friction; challenge. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial';
  const arrow = (x, y, len, col, label, up = 0) => { if (Math.abs(len) < 1) return S('g'); const d = Math.sign(len), L = Math.abs(len);
    return S('g', {}, S('path', { d: `M${x},${y - 7}h${d * Math.max(0, L - 18)}v-8l${d * 18},15l${-d * 18},15v-8h${-d * Math.max(0, L - 18)}z`, fill: col, stroke: C.ink, 'stroke-width': 1.5 }),
      label ? S('text', { x: x + d * L / 2, y: y - 14 - up, 'text-anchor': 'middle', 'font-family': F, 'font-size': 14, 'font-weight': 700, fill: C.ink }, label) : ''); };
  // a puller: size 1..3 (force 50/100/150 N)
  const person = (x, y, size, face) => { const k = .7 + size * .2, col = ['#FF9F43', '#3E7BD6', '#2EAD6B'][size - 1];
    return S('g', { transform: `translate(${x},${y}) scale(${face * k},${k})` }, S('circle', { cx: 0, cy: -78, r: 13, fill: '#F2C9A0', stroke: C.ink, 'stroke-width': 2 }),
      S('path', { d: 'M-4,-64 L6,-30', stroke: col, 'stroke-width': 14, 'stroke-linecap': 'round' }), S('path', { d: 'M6,-30 L-8,0 M6,-30 L18,0', stroke: C.ink, 'stroke-width': 6, 'stroke-linecap': 'round', fill: 'none' }),
      S('path', { d: 'M0,-56 L24,-48', stroke: '#F2C9A0', 'stroke-width': 6, 'stroke-linecap': 'round' })); };

  function tug(box, t) {
    const L = [], R = []; let x = 0, v = 0, run = false, id;
    const svg = S('svg', { viewBox: '0 0 900 330', class: 'board' }), g = S('g'), read = t.h('div', { class: 'read' }); svg.append(g);
    const sum = a => a.reduce((s, k) => s + k * 50, 0);
    function draw() {
      g.innerHTML = ''; const cx = 450 + x;
      g.append(S('rect', { x: 0, y: 260, width: 900, height: 70, fill: C.grass }), S('line', { x1: 450, x2: 450, y1: 230, y2: 300, stroke: C.ink, 'stroke-dasharray': '5 5' }),
        S('line', { x1: cx - 400, x2: cx + 400, y1: 205, y2: 205, stroke: '#8A5A3B', 'stroke-width': 5 }),
        S('rect', { x: cx - 40, y: 195, width: 80, height: 45, rx: 6, fill: '#FFC83D', stroke: C.ink, 'stroke-width': 2.5 }), S('circle', { cx: cx - 22, cy: 245, r: 12, fill: C.ink }), S('circle', { cx: cx + 22, cy: 245, r: 12, fill: C.ink }));
      L.forEach((s, i) => g.append(person(cx - 90 - i * 70, 268, s, 1))); R.forEach((s, i) => g.append(person(cx + 90 + i * 70, 268, s, -1)));
      const fl = sum(L), fr = sum(R), net = fr - fl;
      g.append(arrow(cx - 45, 160, -fl * .6, '#FF9F43', fl ? fl + ' N' : ''), arrow(cx + 45, 160, fr * .6, C.pri, fr ? fr + ' N' : ''));
      if (t.teacher || !run) g.append(arrow(cx, 105, net * .6, '#2EAD6B', net ? `Hợp lực ${Math.abs(net)} N` : '', 0));
      read.innerHTML = ''; read.append(t.h('span', {}, `Trái: ${fl} N · Phải: ${fr} N`), t.h('b', {}, net === 0 ? 'Lực cân bằng' : `Lực không cân bằng → ${net > 0 ? 'phải' : 'trái'}`),
        t.h('span', {}, net === 0 ? (v ? 'Xe vẫn chạy với tốc độ không đổi.' : 'Xe đứng yên.') : 'Xe tăng tốc theo hướng hợp lực.'));
    }
    const team = (a, name) => t.h('div', { class: 'chips' }, t.h('b', {}, name), [1, 2, 3].map(s => t.h('button', { onclick: () => { if (a.length < 4) { a.push(s); draw(); } } }, `+ ${s * 50} N`)), t.h('button', { onclick: () => { a.pop(); draw(); } }, 'Bớt'));
    const go = t.h('button', { class: 'pri', onclick: () => { if (run) { run = false; clearInterval(id); go.textContent = '▶ Kéo!'; return; } run = true; go.textContent = '⏸ Dừng';
      id = setInterval(() => { if (!svg.isConnected) return clearInterval(id); v += (sum(R) - sum(L)) / 600 * .4; x += v; if (Math.abs(x) > 200) { x = Math.sign(x) * 200; v = 0; run = false; clearInterval(id); go.textContent = '▶ Kéo!'; } draw(); }, 40); } }, '▶ Kéo!');
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Kéo co'), team(L, 'Đội trái'), team(R, 'Đội phải'), t.h('div', { class: 'row' }, go, t.h('button', { onclick: () => { x = v = 0; draw(); } }, 'Về giữa')), read)));
    draw();
  }

  const SURF = { ice: ['Băng', .03, '#DDF2FF'], wood: ['Gỗ', .3, '#D9A66B'], carpet: ['Thảm', .6, '#C96B8F'], none: ['Không ma sát', 0, '#EEF1F6'] };
  function motion(box, t, game) {
    let Fa = 0, m = 50, surf = 'wood', v = 0, pos = 0; const gN = 9.8;
    const svg = S('svg', { viewBox: '0 0 900 320', class: 'board' }), g = S('g'), read = t.h('div', { class: 'read' }); svg.append(g);
    function physics() {
      const mu = SURF[surf][1], fmax = mu * m * gN; let fr;
      if (Math.abs(v) < 1e-3) { fr = Math.abs(Fa) <= fmax ? -Fa : -Math.sign(Fa) * fmax; } else fr = -Math.sign(v) * fmax;
      const a = (Fa + fr) / m, nv = v + a * .04; v = (Math.abs(v) > 1e-3 && Math.sign(nv) !== Math.sign(v) && Math.abs(Fa) <= fmax) ? 0 : nv; pos += v * .04 * 60;
      return { fr, net: Fa + fr };
    }
    function draw(ph) {
      ph = ph || { fr: 0, net: 0 }; g.innerHTML = ''; const off = ((-pos % 120) + 120) % 120;
      g.append(S('rect', { x: 0, y: 0, width: 900, height: 200, fill: C.sky }), S('rect', { x: 0, y: 200, width: 900, height: 120, fill: SURF[surf][2] }));
      for (let x = -120; x < 1020; x += 120) g.append(S('rect', { x: x + off, y: 200, width: 8, height: 120, fill: 'rgba(0,0,0,.08)' }), S('path', { d: `M${x + off + 40},200 l20,-60 l20,60z`, fill: '#7CC36B', stroke: C.ink }));
      const bw = 50 + m * .4; g.append(S('rect', { x: 450 - bw / 2, y: 200 - bw, width: bw, height: bw, fill: '#C98B2B', stroke: C.ink, 'stroke-width': 3 }), S('text', { x: 450, y: 205 - bw / 2, 'text-anchor': 'middle', 'font-family': F, 'font-size': 15, 'font-weight': 800, fill: '#fff' }, m + ' kg'));
      g.append(arrow(Fa > 0 ? 450 - bw / 2 - Fa * .25 : 450 + bw / 2 - Fa * .25, 200 - bw / 2, Fa * .25, '#FF9F43', Fa ? `Lực đẩy ${Math.abs(Fa)} N` : '', 8),
        arrow(450, 225, ph.fr * .25, '#E5484D', Math.round(ph.fr) ? `Ma sát ${Math.abs(Math.round(ph.fr))} N` : ''));
      read.innerHTML = ''; read.append(t.h('span', {}, 'Tốc độ: ', t.h('b', {}, Math.abs(v).toFixed(1) + ' m/s')), t.h('span', {}, `Hợp lực: ${Math.round(ph.net)} N`),
        t.h('span', { class: 'tonly' }, `Ma sát lớn nhất = μ·m·g = ${SURF[surf][1]} × ${m} × 9,8 ≈ ${Math.round(SURF[surf][1] * m * gN)} N · a = F/m = ${(ph.net / m).toFixed(2)} m/s²`));
      return ph;
    }
    let id = setInterval(() => { if (!svg.isConnected) return clearInterval(id); draw(physics()); }, 40);
    const fs = t.slider('Lực đẩy (N)', -400, 400, 10, 0, val => { Fa = val; });
    const panel = t.h('div', { class: 'panel' }, t.h('h3', {}, 'Đẩy thùng'), fs,
      game ? '' : t.seg('Khối lượng', [[50, '50 kg'], [100, '100 kg'], [200, '200 kg']], m, val => { m = val; }), game ? '' : t.seg('Mặt đường', Object.entries(SURF).map(([k, s]) => [k, s[0]]), surf, val => { surf = val; }),
      t.h('div', { class: 'row' }, t.h('button', { onclick: () => { Fa = 0; fs.setv(0); } }, 'Thả tay'), t.h('button', { onclick: () => { v = 0; Fa = 0; fs.setv(0); } }, 'Dừng thùng')), read);
    box.append(t.h('div', { class: 'play' }, svg, panel));
    return { get v() { return v; }, get Fa() { return Fa; }, set: (k, val) => { if (k === 'm') m = val; if (k === 'surf') surf = val; } };
  }

  function game(box, t) {
    t.challenge(n => {
      if (n <= 3) { const fl = t.rnd(1, 6) * 50, fr = n === 2 ? fl : t.rnd(1, 6) * 50; let pick = null;
        const svg = S('svg', { viewBox: '0 0 900 200', class: 'board' }); svg.append(S('rect', { x: 400, y: 80, width: 100, height: 60, rx: 8, fill: '#FFC83D', stroke: C.ink, 'stroke-width': 3 }), arrow(395, 110, -fl * .7, '#FF9F43', fl + ' N'), arrow(505, 110, fr * .7, C.pri, fr + ' N'));
        const ans = fr > fl ? 'right' : fr < fl ? 'left' : 'none';
        return { q: 'Chiếc hộp đang đứng yên. Điều gì xảy ra?', draw: b => b.append(svg, t.seg('Dự đoán', [['left', '← Chạy sang trái'], ['none', 'Vẫn đứng yên'], ['right', 'Chạy sang phải →']], null, v => { pick = v; })),
          check: () => pick === null ? 'Hãy chọn một dự đoán.' : pick === ans || 'So sánh độ lớn hai lực.', why: () => ans === 'none' ? 'Hai lực bằng nhau nên cân bằng.' : `Hợp lực ${Math.abs(fr - fl)} N hướng sang ${ans === 'right' ? 'phải' : 'trái'}.` }; }
      let sim; const surf = n === 4 ? 'wood' : 'carpet', mass = 50, need = Math.round(SURF[surf][1] * mass * 9.8);
      return { q: `Thùng ${mass} kg trên ${SURF[surf][0].toLowerCase()}. Tìm lực đẩy NHỎ NHẤT (bội số của 10 N) làm thùng bắt đầu chạy sang phải.`,
        draw: b => { sim = motion(b, t, true); sim.set('m', mass); sim.set('surf', surf); },
        check: () => { const f = sim.Fa; return (f > need && f - 10 <= need && sim.v > 0) || (f <= need ? 'Thùng chưa chạy: lực đẩy chưa thắng ma sát.' : 'Thùng chạy rồi, nhưng thử lực nhỏ hơn.'); },
        why: () => `Ma sát lớn nhất ≈ ${need} N, nên cần hơn ${need} N.` };
    });
  }

  CamSim.add({ id: 'forces', subject: 'science', stages: '1–8', title: { vi: 'Lực & chuyển động', en: 'Forces and motion' },
    units: ['S1 Pushes and pulls', 'S3 Forces and magnets', 'S5 Forces', 'S7 Forces', 'S8 Forces and motion'],
    goals: ['Lực có độ lớn và hướng; vẽ bằng mũi tên.', 'Lực cân bằng: vật giữ nguyên chuyển động. Không cân bằng: vật tăng/giảm tốc.', 'Ma sát ngược chiều chuyển động, phụ thuộc mặt tiếp xúc và khối lượng.'],
    icon: () => S('svg', { viewBox: '0 0 900 330' }, S('rect', { x: 0, y: 260, width: 900, height: 70, fill: C.grass }), S('rect', { x: 410, y: 195, width: 80, height: 45, rx: 6, fill: '#FFC83D', stroke: C.ink, 'stroke-width': 3 }), arrow(400, 160, -200, '#FF9F43'), arrow(500, 160, 300, C.pri), person(300, 268, 2, 1), person(600, 268, 3, -1)),
    screens: [{ id: 'tug', name: 'Kéo co', build: tug }, { id: 'motion', name: 'Ma sát', build: (b, t) => motion(b, t) }, { id: 'game', name: 'Thử thách', build: game }] });
})();
