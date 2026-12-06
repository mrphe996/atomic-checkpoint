/* S20 Ánh sáng: shadows from a torch, reflection in a mirror (i = r), refraction into water/glass (Snell), challenge. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial', RAD = Math.PI / 180;
  const ray = (x1, y1, x2, y2, o = 1, w = 4) => S('line', { x1, y1, x2, y2, stroke: '#E5484D', 'stroke-width': w, opacity: o, 'stroke-linecap': 'round' });
  const label = (x, y, s, col = C.ink, size = 14) => S('text', { x, y, 'font-family': F, 'font-size': size, 'font-weight': 700, fill: col, 'text-anchor': 'middle' }, s);
  const torch = (x, y) => S('g', { transform: `translate(${x},${y})` }, S('rect', { x: -46, y: -12, width: 40, height: 24, rx: 4, fill: '#3E7BD6', stroke: C.ink, 'stroke-width': 2 }), S('path', { d: 'M-6,-12 L8,-20 V20 L-6,12z', fill: '#9AA5B8', stroke: C.ink, 'stroke-width': 2 }), S('circle', { cx: 8, r: 5, fill: C.sun }));
  const arc = (cx, cy, r, a0, a1, col) => { const p = a => [cx + r * Math.cos(a * RAD), cy + r * Math.sin(a * RAD)], [x0, y0] = p(a0), [x1, y1] = p(a1); return S('path', { d: `M${x0},${y0}A${r},${r} 0 0 ${a1 > a0 ? 1 : 0} ${x1},${y1}`, fill: 'none', stroke: col, 'stroke-width': 2.5 }); };

  function shadow(box, t, task) {
    let xt = 120, xo = 400; const ho = 80, yc = 200, xs = 820, SC = 8; // 8 px = 1 cm
    const svg = S('svg', { viewBox: '0 0 900 380', class: 'board' }), g = S('g'), hT = S('g', { 'aria-label': 'Đèn pin, kéo sang trái phải' }), hO = S('g', { 'aria-label': 'Tấm bìa, kéo sang trái phải' }), read = t.h('div', { class: 'read' });
    svg.append(S('rect', { width: 900, height: 380, fill: '#2B2F45' }), S('rect', { x: xs, y: 20, width: 24, height: 330, fill: '#F4F1E8', stroke: C.ink }), S('rect', { y: 350, width: 900, height: 30, fill: '#555B73' }), g, hT, hO);
    const out = {};
    function draw() {
      const k = (xs - xt) / (xo - xt), top = yc + (yc - ho / 2 - yc) * k, bot = yc + (ho / 2) * k, H = (bot - top) / SC; g.innerHTML = '';
      g.append(S('path', { d: `M${xt + 8},${yc} L${xs},${yc - 400} V${yc + 400}z`, fill: 'rgba(255,230,120,.18)' }), S('rect', { x: xs, y: Math.max(20, top), width: 24, height: Math.min(350, bot) - Math.max(20, top), fill: '#1a1a1a' }),
        ray(xt + 8, yc, xs, top, .8, 2), ray(xt + 8, yc, xs, bot, .8, 2));
      hT.innerHTML = ''; hT.append(torch(xt, yc)); hO.innerHTML = ''; hO.append(S('line', { x1: xo, x2: xo, y1: yc + ho / 2, y2: 350, stroke: '#9AA5B8', 'stroke-width': 4 }), S('rect', { x: xo - 6, y: yc - ho / 2, width: 12, height: ho, fill: '#FF9F43', stroke: C.ink, 'stroke-width': 2 }));
      out.H = H; read.innerHTML = ''; read.append(t.h('span', {}, 'Bìa cao: ', t.h('b', {}, ho / SC + ' cm')), t.h('span', {}, 'Bóng trên màn: ', t.h('b', {}, H > 40 ? 'rất lớn' : H.toFixed(1) + ' cm')),
        t.h('span', {}, 'Ánh sáng đi theo đường thẳng; tấm bìa chắn sáng nên phía sau có bóng tối.'), t.h('span', { class: 'tonly' }, `Bóng/vật = khoảng cách đèn→màn ÷ khoảng cách đèn→bìa = ${k.toFixed(2)}`));
      task && task();
    }
    t.drag(svg, hT, x => { xt = t.clamp(Math.round(x), 60, xo - 40); draw(); }, null, dx => { xt = t.clamp(xt + dx * 10, 60, xo - 40); draw(); });
    t.drag(svg, hO, x => { xo = t.clamp(Math.round(x), xt + 40, xs - 40); draw(); }, null, dx => { xo = t.clamp(xo + dx * 10, xt + 40, xs - 40); draw(); });
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Bóng tối'), t.h('p', { class: 'en' }, 'Kéo đèn pin hoặc tấm bìa. Khi nào bóng to hơn? Khi nào nhỏ hơn?'), read)));
    draw(); return out;
  }

  // mirror at (450, 320); returns the reflected direction for a ray coming in with angle aIn (deg, from +x) and mirror tilt m (deg)
  const reflect = (aIn, m) => 2 * m - aIn;
  function mirror(box, t) {
    let a = 35; const P = [450, 320], svg = S('svg', { viewBox: '0 0 900 380', class: 'board' }), g = S('g'), read = t.h('div', { class: 'read' }); svg.append(g);
    function draw() {
      const src = [P[0] - 380 * Math.cos(a * RAD), P[1] - 380 * Math.sin(a * RAD)]; g.innerHTML = '';
      g.append(S('rect', { x: 250, y: 320, width: 400, height: 14, fill: '#BFD9F2', stroke: C.ink, 'stroke-width': 2 }), S('rect', { x: 250, y: 334, width: 400, height: 8, fill: '#9AA5B8' }),
        S('line', { x1: 450, x2: 450, y1: 60, y2: 320, stroke: C.mut, 'stroke-dasharray': '6 5', 'stroke-width': 2 }), label(450, 50, 'pháp tuyến', C.mut, 12),
        ray(src[0], src[1], P[0], P[1]), ray(P[0], P[1], P[0] + 380 * Math.cos(-a * RAD), P[1] + 380 * Math.sin(-a * RAD)),
        arc(450, 320, 70, -90, -90 - (90 - a), '#FF9F43'), arc(450, 320, 70, -90, -a, C.pri), label(410, 230, `i = ${90 - a}°`, '#FF9F43'), label(492, 230, `r = ${90 - a}°`, C.pri),
        S('g', { transform: `translate(${src[0]},${src[1]}) rotate(${a})` }, torch(0, 0)));
      read.innerHTML = ''; read.append(t.h('span', {}, 'Góc tới i = ', t.h('b', {}, (90 - a) + '°')), t.h('span', {}, 'Góc phản xạ r = ', t.h('b', {}, (90 - a) + '°')), t.h('b', {}, 'Góc tới luôn bằng góc phản xạ.'),
        t.h('span', { class: 'tonly' }, 'Đo góc so với pháp tuyến (đường vuông góc với gương), không so với mặt gương.'));
    }
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Gương phẳng'), t.slider('Góc chiếu (so với mặt gương)', 10, 85, 1, a, v => { a = v; draw(); }, v => v + '°'), read)));
    draw();
  }

  const MED = { water: ['Nước', 1.33, 'rgba(62,155,224,.35)'], glass: ['Thuỷ tinh', 1.5, 'rgba(160,200,220,.5)'], diamond: ['Kim cương', 2.42, 'rgba(200,210,255,.6)'] };
  function refraction(box, t) {
    let a = 40, med = 'water', up = false; const P = [450, 200], svg = S('svg', { viewBox: '0 0 900 400', class: 'board' }), g = S('g'), read = t.h('div', { class: 'read' }); svg.append(g);
    function draw() {
      const n = MED[med][1], n1 = up ? n : 1, n2 = up ? 1 : n, s2 = n1 / n2 * Math.sin(a * RAD), tir = s2 > 1, b = tir ? null : Math.asin(s2) / RAD; g.innerHTML = '';
      g.append(S('rect', { x: 0, y: up ? 0 : 200, width: 900, height: 200, fill: up ? '#EAF6FF' : MED[med][2] }), S('rect', { x: 0, y: up ? 200 : 0, width: 900, height: 200, fill: up ? MED[med][2] : '#EAF6FF' }),
        label(80, up ? 380 : 30, up ? MED[med][0] : 'Không khí', C.mut), label(80, up ? 30 : 380, up ? 'Không khí' : MED[med][0], C.mut),
        S('line', { x1: 450, x2: 450, y1: 10, y2: 390, stroke: C.mut, 'stroke-dasharray': '6 5', 'stroke-width': 2 }));
      const dy = up ? -1 : 1, src = [P[0] - 260 * Math.sin(a * RAD), P[1] - dy * 260 * Math.cos(a * RAD)];
      g.append(ray(src[0], src[1], P[0], P[1]));
      const rf = [P[0] + 260 * Math.sin(a * RAD), P[1] - dy * 260 * Math.cos(a * RAD)]; g.append(ray(P[0], P[1], rf[0], rf[1], tir ? 1 : .25, tir ? 4 : 3));
      if (!tir) g.append(ray(P[0], P[1], P[0] + 260 * Math.sin(b * RAD), P[1] + dy * 260 * Math.cos(b * RAD)));
      g.append(label(415, up ? 260 : 140, `${a}°`, '#FF9F43'), tir ? '' : label(490, up ? 150 : 270, `${b.toFixed(1)}°`, C.pri));
      read.innerHTML = ''; read.append(t.h('span', {}, 'Góc tới: ', t.h('b', {}, a + '°')), tir ? t.h('b', { style: 'color:#E5484D' }, 'Phản xạ toàn phần: ánh sáng không ra được, bị phản xạ lại hết.') : t.h('span', {}, 'Góc khúc xạ: ', t.h('b', {}, b.toFixed(1) + '°')),
        t.h('span', {}, up ? 'Từ môi trường đặc sang không khí: tia lệch XA pháp tuyến.' : 'Từ không khí vào môi trường đặc hơn: ánh sáng đi chậm lại, tia lệch VỀ GẦN pháp tuyến.'),
        t.h('span', { class: 'tonly' }, `n₁·sin i = n₂·sin r · chiết suất ${MED[med][0].toLowerCase()} = ${n}`));
    }
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Khúc xạ'), t.seg('Môi trường', Object.entries(MED).map(([k, m]) => [k, m[0]]), med, v => { med = v; draw(); }),
      t.seg('Hướng', [[false, 'Không khí → chất'], [true, 'Chất → không khí']], up, v => { up = v; draw(); }), t.slider('Góc tới', 0, 85, 1, a, v => { a = v; draw(); }, v => v + '°'), read)));
    draw();
  }

  function game(box, t) {
    t.challenge(n => {
      if (n <= 2) { const want = n === 1 ? 'big' : 'small'; let o;
        return { q: want === 'big' ? 'Làm cho bóng trên màn cao HƠN 30 cm.' : 'Làm cho bóng trên màn thấp hơn 14 cm.', draw: b => { o = shadow(b, t); },
          check: () => (want === 'big' ? o.H > 30 : o.H < 14) || (want === 'big' ? 'Đưa bìa lại gần đèn hơn.' : 'Đưa bìa ra xa đèn, lại gần màn.') }; }
      // aim: laser fixed, rotate the mirror so the beam hits the star
      const aIn = 25, P = [450, 330], good = t.rnd(-14, 8), outA = reflect(aIn, good) * 1, d = 230 + t.rnd(0, 60);
      const star = [P[0] - d * Math.cos(outA * RAD), P[1] + d * Math.sin(outA * RAD)]; let m = 0;
      const svg = S('svg', { viewBox: '0 0 900 400', class: 'board' }), g = S('g'); svg.append(g);
      const hits = () => { const o = reflect(aIn, m), ux = -Math.cos(o * RAD), uy = Math.sin(o * RAD), vx = star[0] - P[0], vy = star[1] - P[1], along = vx * ux + vy * uy; return along > 0 && Math.abs(vx * uy - vy * ux) < 16; };
      const draw = () => { g.innerHTML = ''; const src = [P[0] + 420 * Math.cos(aIn * RAD), P[1] - 420 * Math.sin(aIn * RAD)], o = reflect(aIn, m);
        g.append(S('path', { d: `M${star[0]},${star[1] - 22} l6,15 16,1 -12,10 4,16 -14,-9 -14,9 4,-16 -12,-10 16,-1z`, fill: hits() ? C.sun : '#fff', stroke: C.ink, 'stroke-width': 2 }),
          ray(src[0], src[1], P[0], P[1]), ray(P[0], P[1], P[0] - 600 * Math.cos(o * RAD), P[1] + 600 * Math.sin(o * RAD)),
          S('g', { transform: `translate(${P[0]},${P[1]}) rotate(${-m})` }, S('rect', { x: -90, y: 0, width: 180, height: 12, fill: '#BFD9F2', stroke: C.ink, 'stroke-width': 2 })),
          S('g', { transform: `translate(${src[0]},${src[1]}) rotate(${180 - aIn})` }, torch(0, 0))); };
      draw();
      return { q: 'Xoay gương để tia sáng chiếu trúng ngôi sao.', draw: b => b.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.slider('Góc nghiêng gương', -30, 30, 1, 0, v => { m = v; draw(); }, v => v + '°')))),
        check: () => hits() || 'Chưa trúng. Nhớ: góc tới bằng góc phản xạ.' };
    });
  }

  CamSim.add({ id: 'light', subject: 'science', stages: '2–8', title: { vi: 'Ánh sáng: bóng, phản xạ, khúc xạ', en: 'Light: shadows, reflection, refraction' },
    units: ['S2 Light and dark', 'S3 Light and shadows', 'S4 Light', 'S6 Light', 'S8 Light'],
    goals: ['Ánh sáng truyền theo đường thẳng; vật chắn sáng tạo bóng.', 'Vật càng gần nguồn sáng thì bóng càng lớn.', 'Phản xạ: góc tới = góc phản xạ (đo từ pháp tuyến).', 'Khúc xạ: ánh sáng đổi hướng khi đi qua mặt phân cách hai môi trường.'],
    icon: () => S('svg', { viewBox: '0 0 900 380' }, S('rect', { width: 900, height: 380, fill: '#2B2F45' }), S('path', { d: 'M180,190 L800,0 V380z', fill: 'rgba(255,230,120,.25)' }), S('rect', { x: 400, y: 150, width: 20, height: 80, fill: '#FF9F43' }), S('rect', { x: 780, y: 60, width: 40, height: 260, fill: '#1a1a1a' }), torch(160, 190)),
    screens: [{ id: 'shadow', name: 'Bóng tối', build: (b, t) => shadow(b, t) }, { id: 'mirror', name: 'Phản xạ', build: mirror }, { id: 'refraction', name: 'Khúc xạ', build: refraction }, { id: 'game', name: 'Thử thách', build: game }] });
})();
