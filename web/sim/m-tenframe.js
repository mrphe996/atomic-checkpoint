/* M1 Khung mười & tách gộp số: tap cells of one or two ten-frames, see the number split into parts and how many more make 10 (or 20). */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial', U = 64;
  // how a number splits on the frames: full tens and the rest; how many more to the next ten
  const split = n => ({ tens: Math.floor(n / 10), ones: n % 10, toTen: n % 10 ? 10 - n % 10 : 0 });

  // frames: `count` ten-frames side by side; on = Set of cell indexes 0..count*10-1
  function frames(t, count, on, onchange, colour = '#E5484D') {
    const fw = 5 * U, svg = S('svg', { viewBox: `0 0 ${count * fw + (count - 1) * 30 + 20} ${2 * U + 20}`, class: 'board', 'aria-label': `${count} khung mười, bấm ô để đặt hoặc bỏ hạt` });
    const draw = () => {
      svg.innerHTML = '';
      for (let f = 0; f < count; f++) for (let i = 0; i < 10; i++) {
        const k = f * 10 + i, x = 10 + f * (fw + 30) + (i % 5) * U, y = 10 + Math.floor(i / 5) * U;
        const cell = S('g', { role: 'button', tabindex: 0, 'aria-label': `Ô ${k + 1}${on.has(k) ? ', có hạt' : ''}`, style: 'cursor:pointer' },
          S('rect', { x, y, width: U, height: U, fill: '#fff', stroke: C.ink, 'stroke-width': 3 }),
          on.has(k) ? S('circle', { cx: x + U / 2, cy: y + U / 2, r: U * 0.36, fill: colour, stroke: C.ink, 'stroke-width': 2 }) : '');
        const tog = () => { on.has(k) ? on.delete(k) : on.add(k); draw(); onchange && onchange(); };
        cell.addEventListener('click', tog); cell.addEventListener('keydown', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); tog(); } });
        svg.append(cell);
      }
    };
    draw(); svg.redraw = draw; return svg;
  }
  const fill = (on, n) => { on.clear(); for (let i = 0; i < n; i++) on.add(i); };

  function explore(box, t) {
    let count = 1; const on = new Set([0, 1, 2, 3, 4, 5, 6]);
    const holder = t.h('div'), read = t.h('div', { class: 'read' });
    const show = () => { const n = on.size, s = split(n), max = count * 10; read.innerHTML = '';
      read.append(t.h('span', {}, 'Số hạt: ', t.h('b', {}, n)),
        t.h('span', {}, `Ô trống: ${max - n}  →  ${n} + ${max - n} = ${max}`),
        count === 2 && n > 10 ? t.h('span', {}, `${n} = 10 + ${n - 10}`) : n < 10 ? t.h('span', {}, `Cần thêm ${10 - n} để được 10`) : '',
        t.h('span', { class: 'tonly' }, `Hàng trên ${Math.min(5, n)}, hàng dưới ${Math.max(0, Math.min(10, n) - 5)}. ${s.tens} chục và ${s.ones} đơn vị.`)); };
    const redo = () => { holder.innerHTML = ''; holder.append(frames(t, count, on, show)); show(); };
    box.append(t.h('div', { class: 'play' }, holder, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Khung mười'),
      t.seg('Số khung', [[1, '1 khung (đến 10)'], [2, '2 khung (đến 20)']], count, v => { count = v; [...on].forEach(k => k >= v * 10 && on.delete(k)); redo(); }),
      t.h('p', { class: 'en' }, 'Bấm vào ô để đặt hoặc bỏ hạt. Đặt hạt theo thứ tự để dễ đếm.'),
      t.slider('Đặt nhanh', 0, 20, 1, on.size, v => { fill(on, Math.min(v, count * 10)); redo(); }), read)));
    redo();
  }

  function game(box, t) {
    t.challenge(n => {
      const on = new Set(), two = n >= 3; let q, check, svg;
      if (n <= 2) { const k = t.rnd(3, 9); q = `Đặt ${k} hạt vào khung mười.`; check = () => on.size === k || `Đang có ${on.size} hạt.`; }
      else if (n === 3) { const a = t.rnd(11, 19); q = `Đặt ${a} hạt lên hai khung.`; check = () => on.size === a || `Đang có ${on.size} hạt.`; }
      else { const a = t.rnd(2, 9), more = 10 - a; fill(on, a); const inp = t.num('Số cần thêm');
        q = n === 4 ? `Có ${a} hạt. Cần thêm bao nhiêu hạt để được 10?` : `Có ${a} hạt. ${a} + ? = 10`;
        check = () => inp.val() === more || (Number.isNaN(inp.val()) ? 'Viết một số vào ô.' : 'Đếm các ô trống nhé.');
        return { q, draw: b => { svg = frames(t, 1, on, null); b.append(svg, t.h('div', { class: 'qrow' }, `${a} + `, inp, ' = 10')); }, check, why: () => `${a} + ${more} = 10.` };
      }
      return { q, draw: b => { svg = frames(t, two ? 2 : 1, on, null); b.append(svg); }, check };
    });
  }

  // self-check
  { const s = split(17); console.assert(s.tens === 1 && s.ones === 7 && s.toTen === 3 && split(10).toTen === 0, 'tenframe self-check'); }

  CamSim.add({ id: 'tenframe', subject: 'maths', stages: '1–2', title: { vi: 'Khung mười & tách gộp số', en: 'Ten frames' },
    units: ['S1 Numbers to 10/20', 'S1 Addition', 'S1 Subtraction'],
    goals: ['Nhận ra số đến 10 và 20 trên khung mười.', 'Tách một số thành hai phần.', 'Biết cần thêm bao nhiêu để được 10.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); for (let i = 0; i < 10; i++) { const x = 45 + (i % 5) * 30, y = 35 + Math.floor(i / 5) * 30;
      g.append(S('rect', { x, y, width: 30, height: 30, fill: '#fff', stroke: C.ink, 'stroke-width': 2 })); if (i < 7) g.append(S('circle', { cx: x + 15, cy: y + 15, r: 10, fill: '#E5484D' })); } return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
