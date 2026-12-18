/* M18 Tỉ số & tỉ lệ: mix red and yellow paint and see the colour (same ratio = same colour); scale a recipe; challenge: simplify, scale, share in a ratio and compare unit prices. */
(function () {
  const { S, C, gcd } = CamSim;
  const F = 'Lexend, Arial';
  const mix = (r, y) => { const t = r + y || 1, a = r / t; return `rgb(${Math.round(229 * a + 255 * (1 - a))},${Math.round(72 * a + 200 * (1 - a))},${Math.round(77 * a + 61 * (1 - a))})`; };
  const simp = (a, b) => { const g = gcd(a, b) || 1; return [a / g, b / g]; };

  function tins(t, r, y) {
    const svg = S('svg', { viewBox: '0 0 620 260', class: 'board', 'aria-label': `${r} thìa đỏ và ${y} thìa vàng` });
    for (let i = 0; i < r; i++) svg.append(S('circle', { cx: 30 + (i % 6) * 34, cy: 40 + Math.floor(i / 6) * 34, r: 13, fill: '#E5484D', stroke: C.ink }));
    for (let i = 0; i < y; i++) svg.append(S('circle', { cx: 30 + (i % 6) * 34, cy: 160 + Math.floor(i / 6) * 34, r: 13, fill: '#FFC83D', stroke: C.ink }));
    svg.append(S('text', { x: 240, y: 46, 'font-family': F, 'font-size': 15 }, 'đỏ'), S('text', { x: 240, y: 166, 'font-family': F, 'font-size': 15 }, 'vàng'),
      S('path', { d: 'M360,60 L560,60 L545,230 L375,230 Z', fill: mix(r, y), stroke: C.ink, 'stroke-width': 4 }), S('text', { x: 460, y: 50, 'text-anchor': 'middle', 'font-family': F, 'font-size': 15 }, 'màu pha được'));
    return svg;
  }
  const RECIPE = [['Bột (g)', 200], ['Sữa (ml)', 300], ['Trứng', 2], ['Đường (g)', 50]];

  function explore(box, t) {
    let mode = 'paint', r = 2, y = 3, people = 4; const left = t.h('div'), read = t.h('div', { class: 'read' }), ctl = t.h('div', { style: 'display:grid;gap:10px' });
    const draw = () => { left.innerHTML = ''; read.innerHTML = '';
      if (mode === 'paint') { const [a, b] = simp(r, y); left.append(tins(t, r, y));
        read.append(t.h('span', {}, 'Tỉ số đỏ : vàng = ', t.h('b', {}, `${r} : ${y}`)), t.h('span', {}, `Rút gọn: ${a} : ${b}`), t.h('span', {}, `Phần đỏ: ${r}/${r + y} của hỗn hợp`),
          t.h('span', { class: 'en' }, `Thử ${2 * a} : ${2 * b} hoặc ${3 * a} : ${3 * b}. Màu có đổi không?`)); }
      else { left.append(t.h('table', { style: 'border-collapse:collapse;font-size:18px' }, t.h('tr', {}, ...['Nguyên liệu', 'Cho 4 người', `Cho ${people} người`].map(x => t.h('th', { style: 'padding:8px 16px;border:1px solid #dfe3ea' }, x))),
          ...RECIPE.map(([n, q]) => t.h('tr', {}, t.h('td', { style: 'padding:8px 16px;border:1px solid #dfe3ea' }, n), t.h('td', { style: 'padding:8px 16px;border:1px solid #dfe3ea' }, q), t.h('td', { style: 'padding:8px 16px;border:1px solid #dfe3ea;font-weight:700' }, +(q * people / 4).toFixed(1))))));
        read.append(t.h('span', {}, `Nhân mọi thứ với ${people} ÷ 4 = `, t.h('b', {}, +(people / 4).toFixed(3))), t.h('span', { class: 'tonly' }, 'Mẹo: tìm lượng cho 1 người trước (chia 4), rồi nhân lên.')); } };
    const controls = () => { ctl.innerHTML = '';
      if (mode === 'paint') ctl.append(t.slider('Thìa đỏ', 0, 12, 1, r, v => { r = v; draw(); }), t.slider('Thìa vàng', 0, 12, 1, y, v => { y = v; draw(); }));
      else ctl.append(t.slider('Số người', 1, 12, 1, people, v => { people = v; draw(); })); draw(); };
    box.append(t.h('div', { class: 'play' }, left, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Tỉ số'), t.seg('Hoạt động', [['paint', 'Pha màu'], ['recipe', 'Công thức nấu ăn']], mode, v => { mode = v; controls(); }), ctl, read)));
    controls();
  }

  function game(box, t) {
    t.challenge(n => {
      if (n === 1) { const k = t.rnd(2, 5), a = t.rnd(1, 4), b = t.rnd(1, 5) + (a === 1 ? 1 : 0), [A, B] = simp(a, b), i1 = t.num('a', 70), i2 = t.num('b', 70);
        return { q: `Rút gọn tỉ số ${a * k} : ${b * k}.`, draw: bx => bx.append(tins(t, a * k > 12 ? 12 : a * k, b * k > 12 ? 12 : b * k), t.h('div', { class: 'qrow' }, i1, ':', i2)), check: () => (i1.val() === A && i2.val() === B) || 'Chia cả hai số cho cùng một số lớn nhất có thể.' }; }
      if (n === 2) { const p = t.pick([2, 6, 8, 10, 12]), [name, q] = t.pick(RECIPE), inp = t.num('lượng');
        return { q: `Công thức cho 4 người cần ${q} ${name.replace(/ \(.*/, '').toLowerCase()}. Cho ${p} người cần bao nhiêu?`, draw: bx => bx.append(t.h('div', { class: 'qrow' }, inp, name.match(/\((.*)\)/) ? name.match(/\((.*)\)/)[1] : '')),
          check: () => inp.val() === q * p / 4 || 'Tìm lượng cho 1 người trước.', why: () => `${q} ÷ 4 × ${p} = ${q * p / 4}.` }; }
      if (n === 3) { const a = t.rnd(1, 4), b = t.rnd(2, 5), k = t.rnd(3, 9) * 2, tot = (a + b) * k, i1 = t.num('An', 90), i2 = t.num('Bình', 90);
        return { q: `Chia ${tot} viên bi cho An và Bình theo tỉ số ${a} : ${b}.`, draw: bx => bx.append(t.h('div', { class: 'qrow' }, 'An: ', i1, '  Bình: ', i2)),
          check: () => (i1.val() === a * k && i2.val() === b * k) || `Có ${a + b} phần bằng nhau. Mỗi phần là bao nhiêu?`, why: () => `Mỗi phần ${k}: An ${a * k}, Bình ${b * k}.` }; }
      if (n === 4) { const a = t.rnd(2, 4), b = t.rnd(5, 9), ky = t.rnd(2, 4), inp = t.num('thìa vàng');
        return { q: `Màu cam pha theo tỉ số đỏ : vàng = ${a} : ${b}. Có ${a * ky} thìa đỏ thì cần bao nhiêu thìa vàng để được đúng màu đó?`, draw: bx => bx.append(tins(t, a, b), t.h('div', { class: 'qrow' }, inp)), check: () => inp.val() === b * ky || `Số thìa đỏ gấp ${ky} lần.` }; }
      const g1 = t.pick([250, 400, 500]), g2 = g1 * 2, p1 = t.rnd(18, 30) / 10, p2 = +(p1 * 2 + t.pick([-0.4, -0.2, 0.2, 0.4])).toFixed(2); let got = null; const best = p1 / g1 < p2 / g2 ? 'small' : 'big';
      return { q: `Gói nhỏ ${g1} g giá $${p1.toFixed(2)}. Gói lớn ${g2} g giá $${p2.toFixed(2)}. Gói nào rẻ hơn tính theo gam?`, draw: bx => bx.append(t.seg('Đáp án', [['small', 'Gói nhỏ'], ['big', 'Gói lớn']], null, v => { got = v; })),
        check: () => got === best || (got ? 'So giá của cùng một khối lượng, ví dụ giá của gói lớn chia 2.' : 'Chọn một đáp án.') };
    });
  }

  console.assert(simp(6, 9).join() === '2,3' && simp(4, 4).join() === '1,1' && mix(1, 1) === mix(3, 3) && mix(1, 1) !== mix(1, 2), 'ratio self-check');

  CamSim.add({ id: 'ratio', subject: 'maths', stages: '5–9', title: { vi: 'Tỉ số & tỉ lệ', en: 'Ratio and proportion' },
    units: ['S5–S6 Ratio and proportion', 'S7–S9 Ratio and proportion'],
    goals: ['Viết và rút gọn tỉ số.', 'Cùng tỉ số thì cùng màu: các tỉ số tương đương.', 'Chia một lượng theo tỉ số.', 'So sánh giá theo đơn vị.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); g.append(S('circle', { cx: 50, cy: 45, r: 16, fill: '#E5484D' }), S('circle', { cx: 50, cy: 90, r: 16, fill: '#FFC83D' }), S('path', { d: 'M120,30 L200,30 L192,110 L128,110 Z', fill: mix(2, 3), stroke: C.ink, 'stroke-width': 3 })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
