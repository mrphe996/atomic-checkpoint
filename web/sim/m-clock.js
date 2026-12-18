/* M15 Đồng hồ & thời gian biểu: drag the minute hand (the hour hand follows), read 12-hour, 24-hour and in words; challenge: set and read times, work out time taken from a bus timetable. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial', CX = 170, CY = 170, R = 150;
  const pad = n => String(n).padStart(2, '0');
  const h24 = m => `${pad(Math.floor(m / 60) % 24)}:${pad(m % 60)}`;
  const h12 = m => { const h = Math.floor(m / 60) % 24, hh = h % 12 || 12; return `${hh}:${pad(m % 60)} ${h < 12 ? 'sáng' : h < 18 ? 'chiều' : 'tối'}`; };
  const words = m => { const h = Math.floor(m / 60) % 12 || 12, mm = m % 60, nx = h % 12 + 1;
    return mm === 0 ? `${h} giờ đúng` : mm === 15 ? `${h} giờ 15 (quarter past ${h})` : mm === 30 ? `${h} giờ rưỡi (half past ${h})` : mm === 45 ? `${nx} giờ kém 15 (quarter to ${nx})` : mm < 30 ? `${h} giờ ${mm} phút` : `${nx} giờ kém ${60 - mm}`; };

  // m = minutes since midnight; drag the minute hand when onmove is given
  function clock(t, st, onmove) {
    const svg = S('svg', { viewBox: '0 0 340 340', class: 'board', style: 'max-width:340px;margin:0 auto', 'aria-label': 'Đồng hồ kim' }), hands = S('g'), hd = S('g', { 'aria-label': 'Kim phút' });
    svg.append(S('circle', { cx: CX, cy: CY, r: R, fill: '#fff', stroke: C.ink, 'stroke-width': 6 }));
    for (let i = 0; i < 60; i++) { const a = i * 6 * Math.PI / 180, r2 = i % 5 ? R - 10 : R - 20; svg.append(S('line', { x1: CX + (R - 4) * Math.sin(a), y1: CY - (R - 4) * Math.cos(a), x2: CX + r2 * Math.sin(a), y2: CY - r2 * Math.cos(a), stroke: C.ink, 'stroke-width': i % 5 ? 1 : 3 })); }
    for (let i = 1; i <= 12; i++) { const a = i * 30 * Math.PI / 180; svg.append(S('text', { x: CX + (R - 42) * Math.sin(a), y: CY - (R - 42) * Math.cos(a) + 8, 'text-anchor': 'middle', 'font-family': F, 'font-size': 24, 'font-weight': 700 }, i)); }
    svg.append(hands, hd);
    const draw = () => { const m = st.m, am = (m % 60) * 6 * Math.PI / 180, ah = ((m / 60) % 12) * 30 * Math.PI / 180; hands.innerHTML = '';
      hands.append(S('line', { x1: CX, y1: CY, x2: CX + 80 * Math.sin(ah), y2: CY - 80 * Math.cos(ah), stroke: C.ink, 'stroke-width': 9, 'stroke-linecap': 'round' }),
        S('line', { x1: CX, y1: CY, x2: CX + 125 * Math.sin(am), y2: CY - 125 * Math.cos(am), stroke: C.pri, 'stroke-width': 5, 'stroke-linecap': 'round' }), S('circle', { cx: CX, cy: CY, r: 8, fill: C.ink }));
      hd.innerHTML = ''; if (onmove) hd.append(S('circle', { cx: CX + 125 * Math.sin(am), cy: CY - 125 * Math.cos(am), r: 14, fill: '#FFC83D', stroke: C.ink, 'stroke-width': 2 })); };
    if (onmove) t.drag(svg, hd, (x, y) => { let mm = Math.round(((Math.atan2(x - CX, CY - y) * 180 / Math.PI + 360) % 360) / 6) % 60;
      const old = st.m % 60; let h = Math.floor(st.m / 60); if (old > 45 && mm < 15) h++; else if (old < 15 && mm > 45) h--; st.m = ((h * 60 + mm) % 1440 + 1440) % 1440; draw(); onmove(); }, null,
      (dx, dy) => { st.m = (st.m + (dx || -dy) * 5 + 1440) % 1440; draw(); onmove(); });
    draw(); svg.redraw = draw; return svg;
  }

  function explore(box, t) {
    const st = { m: 8 * 60 + 20 }, read = t.h('div', { class: 'read' }); let svg;
    const show = () => { read.innerHTML = ''; read.append(t.h('span', {}, 'Đồng hồ số 24 giờ: ', t.h('b', {}, h24(st.m))), t.h('span', {}, `12 giờ: ${h12(st.m)}`), t.h('span', {}, `Đọc: ${words(st.m)}`)); };
    svg = clock(t, st, show);
    box.append(t.h('div', { class: 'play' }, svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Đồng hồ'),
      t.h('p', { class: 'en' }, 'Kéo chấm vàng ở đầu kim phút. Kim giờ đi theo. Đi qua số 12 là sang giờ mới.'),
      t.h('div', { class: 'chips' }, [['+1 giờ', 60], ['−1 giờ', -60], ['+15 phút', 15], ['+5 phút', 5]].map(([l, d]) => t.h('button', { onclick: () => { st.m = (st.m + d + 1440) % 1440; svg.redraw(); show(); } }, l))), read)));
    show();
  }

  const STOPS = ['Bến xe', 'Chợ', 'Trường học', 'Công viên', 'Bệnh viện'];
  function game(box, t) {
    t.challenge(n => {
      if (n <= 2) { const want = t.rnd(1, 11) * 60 + 5 * t.rnd(0, 11), st = { m: 12 * 60 };
        return { q: `Kéo kim để đồng hồ chỉ ${words(want)}.`, draw: b => b.append(clock(t, st, () => {})), check: () => st.m % 720 === want % 720 || `Đồng hồ đang chỉ ${words(st.m)}.` }; }
      if (n === 3) { const m = t.rnd(13, 22) * 60 + 5 * t.rnd(0, 11), st = { m }, ih = t.num('giờ', 70), im = t.num('phút', 70);
        return { q: 'Bây giờ là buổi chiều hoặc tối. Viết giờ theo đồng hồ 24 giờ.', draw: b => b.append(clock(t, st, null), t.h('div', { class: 'qrow' }, ih, ':', im)),
          check: () => (ih.val() === Math.floor(m / 60) && im.val() === m % 60) || 'Buổi chiều: cộng thêm 12 vào số giờ.', why: () => `${h24(m)}.` }; }
      // timetable: how long from one stop to another
      const start = t.rnd(7, 15) * 60 + 5 * t.rnd(0, 11), gaps = STOPS.map(() => 5 * t.rnd(2, 9)), times = []; let x = start; STOPS.forEach((_, i) => { times.push(x); x += gaps[i]; });
      const a = t.rnd(0, 2), b2 = t.rnd(a + 1, 4), inp = t.num('phút');
      return { q: `Xe buýt đi từ ${STOPS[a]} đến ${STOPS[b2]} mất bao nhiêu phút?`, draw: b => b.append(t.h('table', { class: 'tt', style: 'border-collapse:collapse;font-size:17px;margin:8px 0' },
          ...STOPS.map((s, i) => t.h('tr', {}, t.h('td', { style: 'padding:6px 16px;border:1px solid #dfe3ea' }, s), t.h('td', { style: 'padding:6px 16px;border:1px solid #dfe3ea;font-weight:700' }, h24(times[i]))))),
          t.h('div', { class: 'qrow' }, inp, 'phút')),
        check: () => inp.val() === times[b2] - times[a] || 'Lấy giờ đến trừ giờ đi. Đếm đến giờ tròn trước cho dễ.', why: () => `${h24(times[b2])} − ${h24(times[a])} = ${times[b2] - times[a]} phút.` };
    });
  }

  console.assert(h24(14 * 60 + 5) === '14:05' && words(9 * 60 + 45) === '10 giờ kém 15 (quarter to 10)' && words(3 * 60 + 30).startsWith('3 giờ rưỡi') && h12(0) === '12:00 sáng', 'clock self-check');

  CamSim.add({ id: 'clock', subject: 'maths', stages: '1–5', title: { vi: 'Đồng hồ & thời gian biểu', en: 'Clocks and timetables' },
    units: ['S1–S2 Time', 'S3 Time', 'S4 Time and timetables', 'S5 Time'],
    goals: ['Đọc giờ trên đồng hồ kim.', 'Đổi giữa đồng hồ 12 giờ và 24 giờ.', 'Tính thời gian trôi qua từ thời gian biểu.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); g.append(S('circle', { cx: 120, cy: 65, r: 55, fill: '#fff', stroke: C.ink, 'stroke-width': 5 }), S('line', { x1: 120, y1: 65, x2: 120, y2: 22, stroke: C.pri, 'stroke-width': 4 }), S('line', { x1: 120, y1: 65, x2: 148, y2: 75, stroke: C.ink, 'stroke-width': 6 })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
