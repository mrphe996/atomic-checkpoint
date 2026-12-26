/* M22 Đồ thị đời thực: plan a walk in stages (forward, stop, back) and watch the distance–time graph draw as the walker moves; challenge: read a journey graph. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial';
  // a journey is a list of [minutes, speed in m per minute (negative = back towards home)]
  // a walker going back stops at home: that leg gets a corner where the distance reaches 0
  const points = J => { const p = [[0, 0]]; J.forEach(([m, v]) => { const [t0, d0] = p[p.length - 1], d1 = d0 + m * v;
    if (d1 < 0) { const th = t0 + d0 / -v; if (th > t0) p.push([th, 0]); p.push([t0 + m, 0]); } else p.push([t0 + m, d1]); }); return p; };
  const at = (P, tm) => { for (let i = 1; i < P.length; i++) if (tm <= P[i][0]) { const [a, d0] = P[i - 1], [b, d1] = P[i]; return d0 + (d1 - d0) * (tm - a) / (b - a || 1); } return P[P.length - 1][1]; };

  function graph(P, now, TM = 60, DM = 1200) {
    const W = 600, H = 260, O = 60, X = t => O + t / TM * W, Y = d => 20 + H - d / DM * H, svg = S('svg', { viewBox: `0 0 ${W + O + 20} ${H + 70}`, class: 'board', 'aria-label': 'Đồ thị quãng đường – thời gian' });
    for (let t = 0; t <= TM; t += 10) svg.append(S('line', { x1: X(t), x2: X(t), y1: Y(0), y2: Y(DM), stroke: '#E2E8F0' }), S('text', { x: X(t), y: Y(0) + 20, 'text-anchor': 'middle', 'font-family': F, 'font-size': 12, fill: C.mut }, t));
    for (let d = 0; d <= DM; d += 200) svg.append(S('line', { x1: X(0), x2: X(TM), y1: Y(d), y2: Y(d), stroke: '#E2E8F0' }), S('text', { x: X(0) - 6, y: Y(d) + 4, 'text-anchor': 'end', 'font-family': F, 'font-size': 12, fill: C.mut }, d));
    svg.append(S('line', { x1: X(0), x2: X(TM), y1: Y(0), y2: Y(0), stroke: C.ink, 'stroke-width': 2 }), S('line', { x1: X(0), x2: X(0), y1: Y(0), y2: Y(DM), stroke: C.ink, 'stroke-width': 2 }),
      S('text', { x: X(TM / 2), y: Y(0) + 42, 'text-anchor': 'middle', 'font-family': F, 'font-size': 14 }, 'Thời gian (phút)'), S('text', { x: 14, y: Y(DM / 2), 'font-family': F, 'font-size': 14, transform: `rotate(-90 14 ${Y(DM / 2)})`, 'text-anchor': 'middle' }, 'Cách nhà (m)'));
    const shown = P.filter(p => p[0] <= now).concat(now < P[P.length - 1][0] ? [[now, at(P, now)]] : []);
    svg.append(S('polyline', { points: shown.map(([t, d]) => `${X(t)},${Y(d)}`).join(' '), fill: 'none', stroke: '#E5484D', 'stroke-width': 4, 'stroke-linejoin': 'round' }));
    return svg;
  }
  function road(d, DM = 1200) {
    const svg = S('svg', { viewBox: '0 0 680 90', class: 'board', 'aria-label': `Người đi bộ cách nhà ${Math.round(d)} m` }), x = 50 + d / DM * 580;
    svg.append(S('rect', { x: 0, y: 55, width: 680, height: 22, fill: '#C9D3E3' }), S('path', { d: 'M20,55 l20,-22 l20,22 z', fill: '#E5484D' }), S('rect', { x: 26, y: 55, width: 28, height: 20, fill: '#FFE9A8', stroke: C.ink }),
      S('text', { x: 40, y: 88, 'text-anchor': 'middle', 'font-family': F, 'font-size': 12 }, 'Nhà'), S('circle', { cx: x, cy: 22, r: 9, fill: '#FFC83D', stroke: C.ink, 'stroke-width': 2 }), S('path', { d: `M${x},31 v16 m0,0 l-8,10 m8,-10 l8,10 m-8,-14 l-9,6 m9,-6 l9,6`, stroke: C.ink, 'stroke-width': 3, fill: 'none' }));
    return svg;
  }
  const SPEED = [[80, 'Đi nhanh'], [40, 'Đi chậm'], [0, 'Dừng'], [-60, 'Quay về']];

  function explore(box, t) {
    const J = [[10, 80], [15, 0], [10, 40], [20, -60]]; let now = 0, timer = null; const left = t.h('div'), read = t.h('div', { class: 'read' }), plan = t.h('div', { style: 'display:grid;gap:8px' });
    const draw = () => { const P = points(J), d = at(P, now); left.innerHTML = ''; left.append(road(d), graph(P, now));
      read.innerHTML = ''; read.append(t.h('span', {}, `Phút ${Math.round(now)}: cách nhà `, t.h('b', {}, Math.round(d) + ' m')), t.h('span', { class: 'en' }, 'Đoạn dốc lên: đi xa nhà. Đoạn nằm ngang: đứng yên. Đoạn dốc xuống: quay về. Càng dốc càng nhanh.')); };
    const planner = () => { plan.innerHTML = ''; J.forEach((st, i) => plan.append(t.h('div', {}, t.h('b', {}, `Chặng ${i + 1}: `), t.seg(`Chặng ${i + 1}`, SPEED.map(([v, l]) => [v, l]), st[1], v => { st[1] = v; now = 0; draw(); }))));
      plan.append(t.h('div', { class: 'chips' }, t.h('button', { onclick: () => { if (J.length < 6) { J.push([10, 0]); planner(); draw(); } } }, '+ chặng'), t.h('button', { onclick: () => { if (J.length > 1) { J.pop(); planner(); draw(); } } }, '− chặng'))); };
    const play = () => { clearInterval(timer); now = 0; const end = points(J).slice(-1)[0][0]; timer = setInterval(() => { now = Math.min(end, now + 0.5); draw(); if (now >= end || !left.isConnected) clearInterval(timer); }, 40); };
    box.append(t.h('div', { class: 'play' }, left, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Lên kế hoạch đi bộ'), t.h('p', { class: 'en' }, 'Mỗi chặng dài 10–20 phút. Chọn tốc độ cho từng chặng rồi bấm Chạy.'), plan,
      t.h('button', { class: 'pri', onclick: play }, 'Chạy'), read)));
    planner(); now = points(J).slice(-1)[0][0]; draw();
  }

  function game(box, t) {
    t.challenge(n => {
      const v1 = t.pick([40, 60, 80]), v3 = t.pick([20, 40]), J = [[10, v1], [t.pick([10, 15, 20]), 0], [10, v3], [10, -(v1 + v3)]], P = points(J), end = P[P.length - 1][0], inp = t.num('Đáp án');
      let q, want, unit;
      if (n === 1) { const tm = t.pick([10, 20]); q = `Sau ${tm} phút, bạn ấy cách nhà bao nhiêu mét?`; want = at(P, tm); unit = 'm'; }
      else if (n === 2) { q = 'Bạn ấy dừng lại trong bao nhiêu phút?'; want = J[1][0]; unit = 'phút'; }
      else if (n === 3) { q = 'Lúc xa nhà nhất, bạn ấy cách nhà bao nhiêu mét?'; want = Math.max(...P.map(p => p[1])); unit = 'm'; }
      else if (n === 4) { q = 'Trong 10 phút đầu, bạn ấy đi được bao nhiêu mét mỗi phút?'; want = J[0][1]; unit = 'm/phút'; }
      else { q = 'Cả chuyến đi (đi và về) dài bao nhiêu phút?'; want = end; unit = 'phút'; }
      return { q, draw: b => b.append(graph(P, end), t.h('div', { class: 'qrow' }, inp, unit)), check: () => inp.val() === want || 'Đọc lại trục ngang (phút) và trục dọc (mét).', why: () => `Đáp án ${want} ${unit}.` };
    });
  }

  { const P = points([[10, 80], [15, 0], [10, -80]]); const Q = points([[10, 60], [10, -100]]); console.assert(P[1][1] === 800 && P[2][1] === 800 && P[3][1] === 0 && at(P, 5) === 400 && at(P, 30) === 400 && Q[2].join() === '16,0' && Q[3].join() === '20,0', 'journey self-check'); }

  CamSim.add({ id: 'journey', subject: 'maths', stages: '8–9', title: { vi: 'Đồ thị đời thực', en: 'Real-life graphs' },
    units: ['S8–S9 Graphs'],
    goals: ['Đọc đồ thị quãng đường – thời gian.', 'Đoạn nằm ngang là đứng yên; càng dốc càng nhanh.', 'Tính tốc độ từ đồ thị.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); g.append(S('polyline', { points: '20,115 80,45 130,45 160,30 220,115', fill: 'none', stroke: '#E5484D', 'stroke-width': 5 }), S('line', { x1: 20, x2: 225, y1: 115, y2: 115, stroke: C.ink, 'stroke-width': 2 }), S('line', { x1: 20, x2: 20, y1: 10, y2: 115, stroke: C.ink, 'stroke-width': 2 })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
