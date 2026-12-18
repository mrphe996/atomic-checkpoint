/* M7 Chia đều & giá trị trung bình: columns of cubes; move cubes between columns until they are level (the mean); see median, mode and range. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial', U = 30;
  const stats = d => { const s = d.slice().sort((a, b) => a - b), n = s.length, tot = s.reduce((a, b) => a + b, 0);
    const med = n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2;
    const cnt = {}; s.forEach(v => cnt[v] = (cnt[v] || 0) + 1); const top = Math.max(...Object.values(cnt));
    const mode = top > 1 ? Object.keys(cnt).filter(k => cnt[k] === top).map(Number) : [];
    return { tot, mean: tot / n, med, mode, range: s[n - 1] - s[0] }; };
  const fmt = v => Number.isInteger(v) ? String(v) : v.toFixed(2).replace(/0$/, '');

  // columns of cubes: tap a column to pick its top cube, tap another to drop it
  function towers(t, d, onchange, editable = true) {
    const svg = S('svg', { viewBox: `0 0 ${d.length * 90 + 40} ${12 * U + 70}`, class: 'board', 'aria-label': 'Các cột khối lập phương' });
    let held = -1;
    const draw = () => { svg.innerHTML = ''; const m = d.reduce((a, b) => a + b, 0) / d.length, base = 12 * U + 30;
      d.forEach((v, i) => { const x = 30 + i * 90;
        const col = S('g', { role: 'button', tabindex: 0, 'aria-label': `Cột ${i + 1}: ${v} khối${held === i ? ', đang chọn' : ''}`, style: 'cursor:pointer' });
        col.append(S('rect', { x: x - 6, y: 20, width: U + 42, height: base - 20, fill: held === i ? '#FFF3C4' : 'transparent' }));
        for (let k = 0; k < v; k++) col.append(S('rect', { x: x + 6, y: base - (k + 1) * U, width: U, height: U - 2, rx: 4, fill: k === v - 1 && held === i ? '#E8B500' : C.pri, stroke: '#fff' }));
        col.append(S('text', { x: x + 6 + U / 2, y: base + 24, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 700, 'font-size': 18, fill: C.ink }, v));
        if (editable) { const act = () => { if (held < 0) { if (d[i] > 0) held = i; } else { if (held !== i && d[i] < 12) { d[held]--; d[i]++; } held = -1; } draw(); onchange && onchange(); };
          col.addEventListener('click', act); col.addEventListener('keydown', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); act(); } }); }
        svg.append(col); });
      const ym = base - m * U; svg.append(S('line', { x1: 20, x2: d.length * 90 + 20, y1: ym, y2: ym, stroke: '#E5484D', 'stroke-width': 3, 'stroke-dasharray': '8 6', class: 'tonly' }),
        S('text', { x: d.length * 90 + 22, y: ym - 6, 'text-anchor': 'end', 'font-family': F, 'font-size': 15, fill: '#E5484D', class: 'tonly' }, `trung bình ${fmt(m)}`)); };
    draw(); svg.redraw = draw; return svg;
  }

  function explore(box, t) {
    let d = [7, 2, 5, 4, 2]; const holder = t.h('div'), read = t.h('div', { class: 'read' }); let svg;
    const show = () => { const s = stats(d); read.innerHTML = '';
      read.append(t.h('span', {}, 'Dữ liệu: ', t.h('b', {}, d.join(', '))), t.h('span', {}, `Tổng ${s.tot}, ${d.length} cột`),
        t.h('span', {}, 'Trung bình (mean): ', t.h('b', {}, `${s.tot} ÷ ${d.length} = ${fmt(s.mean)}`)),
        t.h('span', {}, `Trung vị (median): ${fmt(s.med)}`), t.h('span', {}, `Mốt (mode): ${s.mode.length ? s.mode.join(', ') : 'không có'}`), t.h('span', {}, `Khoảng (range): ${s.range}`),
        d.every(v => v === d[0]) ? t.h('span', { style: 'color:#2EAD6B;font-weight:700' }, 'Các cột đã bằng nhau: chiều cao mỗi cột chính là trung bình!') : ''); };
    const redo = () => { holder.innerHTML = ''; svg = towers(t, d, show); holder.append(svg); show(); };
    box.append(t.h('div', { class: 'play' }, holder, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Chia đều'),
      t.h('p', { class: 'en' }, 'Bấm một cột để nhấc khối trên cùng, bấm cột khác để đặt xuống. Thử làm các cột cao bằng nhau.'),
      t.h('div', { class: 'chips' }, t.h('button', { onclick: () => { if (d.length < 8) { d.push(t.rnd(1, 9)); redo(); } } }, '+ cột'), t.h('button', { onclick: () => { if (d.length > 2) { d.pop(); redo(); } } }, '− cột'),
        t.h('button', { onclick: () => { d = d.map(() => t.rnd(1, 10)); redo(); } }, 'Dữ liệu mới')), read)));
    redo();
  }

  function game(box, t) {
    t.challenge(n => {
      let d, q, inp = t.num('Đáp án'), want;
      if (n === 1) { const m = t.rnd(3, 7); d = [m - 2, m + 3, m, m + 1, m - 2]; q = 'Chuyển khối cho các cột cao bằng nhau. Mỗi cột cao bao nhiêu?'; want = m; }
      else if (n === 2) { d = Array.from({ length: 5 }, () => t.rnd(1, 11)); q = 'Tìm trung vị (median) của dữ liệu.'; want = stats(d).med; }
      else if (n === 3) { d = Array.from({ length: 6 }, () => t.rnd(2, 11)); q = 'Tìm khoảng (range) của dữ liệu.'; want = stats(d).range; }
      else if (n === 4) { const m = t.rnd(4, 7); d = [m + 2, m - 1, m + 1, m - 3, m + 1]; q = 'Tìm trung bình (mean).'; want = m; }
      else { const m = t.rnd(4, 7), base = [m + 1, m - 2, m + 3]; d = base.slice(); want = 4 * m - base.reduce((a, b) => a + b, 0); q = `Ba cột là ${base.join(', ')}. Cột thứ tư phải cao bao nhiêu để trung bình là ${m}?`; }
      return { q, draw: b => b.append(towers(t, d, null, n === 1), t.h('div', { class: 'qrow' }, 'Đáp án: ', inp)),
        check: () => inp.val() === want || (Number.isNaN(inp.val()) ? 'Viết một số.' : 'Chưa đúng, thử lại.'), why: () => `Đáp án là ${fmt(want)}.` };
    });
  }

  { const s = stats([7, 2, 5, 4, 2]); console.assert(s.mean === 4 && s.med === 4 && s.mode.join() === '2' && s.range === 5 && stats([1, 2, 3, 4]).med === 2.5, 'mean self-check'); }

  CamSim.add({ id: 'mean', subject: 'maths', stages: '5–9', title: { vi: 'Chia đều & giá trị trung bình', en: 'Mean, median, mode and range' },
    units: ['S5–S6 Averages', 'S7–S9 Interpreting data'],
    goals: ['Trung bình là chiều cao khi các cột được chia đều.', 'Phân biệt mean, median, mode và range.', 'Tìm giá trị còn thiếu khi biết trung bình.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); [5, 2, 4, 3, 1].forEach((v, i) => { for (let k = 0; k < v; k++) g.append(S('rect', { x: 50 + i * 30, y: 110 - (k + 1) * 18, width: 22, height: 16, rx: 3, fill: C.pri })); }); g.append(S('line', { x1: 40, x2: 200, y1: 56, y2: 56, stroke: '#E5484D', 'stroke-width': 3, 'stroke-dasharray': '6 5' })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
