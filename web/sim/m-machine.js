/* M20 Máy quy tắc & dãy số: numbers go through a two-step machine (× then +); the table and the sequence fill in; challenge: find the rule, the next term and the nth term. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial';
  const run = (a, b, x) => a * x + b;
  const rule = (a, b) => `× ${a}${b ? (b > 0 ? ` + ${b}` : ` − ${-b}`) : ''}`;
  const nth = (a, b) => `${a === 1 ? '' : a}n${b ? (b > 0 ? ` + ${b}` : ` − ${-b}`) : ''}`;

  function machine(x, a, b, hide) {
    const svg = S('svg', { viewBox: '0 0 720 170', class: 'board', 'aria-label': 'Máy quy tắc' });
    const box = (X, lab) => svg.append(S('rect', { x: X, y: 45, width: 150, height: 80, rx: 14, fill: '#EEF4FF', stroke: C.ink, 'stroke-width': 3 }), S('text', { x: X + 75, y: 95, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 800, 'font-size': 26 }, lab));
    const arrow = X => svg.append(S('path', { d: `M${X},85 h40 l-10,-8 m10,8 l-10,8`, fill: 'none', stroke: C.ink, 'stroke-width': 3 }));
    svg.append(S('circle', { cx: 50, cy: 85, r: 34, fill: '#FFC83D', stroke: C.ink, 'stroke-width': 3 }), S('text', { x: 50, y: 94, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 800, 'font-size': 24 }, x));
    arrow(90); box(140, hide ? '?' : `× ${a}`); arrow(300); box(350, hide ? '?' : (b < 0 ? `− ${-b}` : `+ ${b}`)); arrow(510);
    svg.append(S('circle', { cx: 610, cy: 85, r: 40, fill: '#C9EFD5', stroke: C.ink, 'stroke-width': 3 }), S('text', { x: 610, y: 94, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 800, 'font-size': 24 }, run(a, b, x)));
    return svg;
  }
  const table = (t, a, b, xs) => t.h('div', { style: 'overflow-x:auto' }, t.h('table', { style: 'border-collapse:collapse;font-size:18px;margin:8px 0' }, t.h('tr', {}, t.h('th', { style: 'padding:6px 14px;border:1px solid #dfe3ea' }, 'Vào'), ...xs.map(x => t.h('td', { style: 'padding:6px 14px;border:1px solid #dfe3ea' }, x))),
    t.h('tr', {}, t.h('th', { style: 'padding:6px 14px;border:1px solid #dfe3ea' }, 'Ra'), ...xs.map(x => t.h('td', { style: 'padding:6px 14px;border:1px solid #dfe3ea;font-weight:700' }, run(a, b, x))))));

  function explore(box, t) {
    let a = 3, b = 2, x = 4; const left = t.h('div'), read = t.h('div', { class: 'read' });
    const draw = () => { left.innerHTML = ''; left.append(machine(x, a, b), table(t, a, b, [1, 2, 3, 4, 5, 6]));
      read.innerHTML = ''; read.append(t.h('span', {}, 'Quy tắc: ', t.h('b', {}, rule(a, b))), t.h('span', {}, `Dãy số: ${[1, 2, 3, 4, 5].map(n => run(a, b, n)).join(', ')}, …`),
        t.h('span', {}, `Mỗi số hạng tăng thêm ${a}`), t.h('span', { class: 'tonly' }, `Số hạng thứ n: ${nth(a, b)}. Số hạng thứ 100: ${run(a, b, 100)}.`)); };
    box.append(t.h('div', { class: 'play' }, left, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Máy'),
      t.slider('Số vào', 0, 20, 1, x, v => { x = v; draw(); }), t.slider('Nhân với', 1, 10, 1, a, v => { a = v; draw(); }), t.slider('Cộng thêm', -9, 9, 1, b, v => { b = v; draw(); }, v => v < 0 ? `− ${-v}` : `+ ${v}`),
      t.h('p', { class: 'en' }, 'Đưa số 1, 2, 3, … vào máy là được một dãy số. Phép nhân cho biết dãy tăng bao nhiêu mỗi bước.'), read)));
    draw();
  }

  function game(box, t) {
    t.challenge(n => {
      const a = t.rnd(2, 7), b = t.rnd(-5, 9);
      if (n <= 2) { const xs = [t.rnd(1, 3), t.rnd(4, 6), t.rnd(7, 10)], ia = t.num('nhân'), ib = t.num('cộng');
        return { q: 'Máy làm gì? Tìm quy tắc từ bảng.', draw: bx => bx.append(machine(xs[0], a, b, true), table(t, a, b, xs), t.h('div', { class: 'qrow' }, 'Ra = Vào × ', ia, ' + ', ib)),
          check: () => (ia.val() === a && ib.val() === b) || 'Vào tăng 1 thì Ra tăng bao nhiêu? Đó là số nhân.', why: () => `Quy tắc ${rule(a, b)}.` }; }
      if (n === 3) { const s = [1, 2, 3, 4].map(k => run(a, b, k)), inp = t.num('số tiếp');
        return { q: `Dãy số: ${s.join(', ')}, … Số tiếp theo là?`, draw: bx => bx.append(t.h('div', { class: 'qrow' }, inp)), check: () => inp.val() === run(a, b, 5) || `Mỗi bước tăng ${a}.` }; }
      if (n === 4) { const s = [1, 2, 3, 4].map(k => run(a, b, k)), N = t.pick([10, 20, 50]), inp = t.num('số hạng', 110);
        return { q: `Dãy số: ${s.join(', ')}, … Tìm số hạng thứ ${N}.`, draw: bx => bx.append(t.h('div', { class: 'qrow' }, inp)), check: () => inp.val() === run(a, b, N) || 'Tìm quy tắc số hạng thứ n trước.', why: () => `${nth(a, b)} với n = ${N}: ${run(a, b, N)}.` }; }
      const s = [1, 2, 3, 4].map(k => run(a, b, k)), ia = t.num('a'), ib = t.num('b');
      return { q: `Dãy số: ${s.join(', ')}, … Viết số hạng thứ n dạng an + b.`, draw: bx => bx.append(t.h('div', { class: 'qrow' }, ia, 'n + ', ib)), check: () => (ia.val() === a && ib.val() === b) || 'a là khoảng cách giữa hai số liên tiếp.', why: () => `${nth(a, b)}.` };
    });
  }

  console.assert(run(3, 2, 4) === 14 && rule(3, -2) === '× 3 − 2' && nth(1, 5) === 'n + 5' && nth(4, 0) === '4n', 'machine self-check');

  CamSim.add({ id: 'machine', subject: 'maths', stages: '5–9', title: { vi: 'Máy quy tắc & dãy số', en: 'Function machines and sequences' },
    units: ['S5–S6 Numbers and sequences', 'S7–S9 Sequences and functions'],
    goals: ['Dùng máy hai bước: nhân rồi cộng.', 'Tìm quy tắc từ bảng vào – ra.', 'Tìm số hạng tiếp theo và số hạng thứ n.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); g.append(S('circle', { cx: 35, cy: 65, r: 22, fill: '#FFC83D' }), S('rect', { x: 75, y: 40, width: 90, height: 50, rx: 10, fill: '#EEF4FF', stroke: C.ink, 'stroke-width': 3 }), S('circle', { cx: 205, cy: 65, r: 22, fill: '#C9EFD5' })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
