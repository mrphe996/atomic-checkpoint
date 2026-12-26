/* M5 Phân số – thập phân – phần trăm: shade a 100-square, see the same amount as a fraction, a decimal and a percentage. */
(function () {
  const { S, C, gcd } = CamSim;
  const F = 'Lexend, Arial', U = 34, O = 10;
  const simplest = n => { if (!n) return '0'; if (n === 100) return '1'; const g = gcd(n, 100); return `${n / g}/${100 / g}`; };
  const dec = n => String(+(n / 100).toFixed(2));

  // 10×10 paintable grid; shaded = count of cells, filled row by row (so 0.35 looks like 3 rows and 5)
  function grid(t, state, onchange) {
    const svg = S('svg', { viewBox: `0 0 ${10 * U + 2 * O} ${10 * U + 2 * O}`, class: 'board', style: 'max-width:460px;margin:0 auto', 'aria-label': 'Lưới 100 ô, kéo để tô' });
    const draw = () => { svg.innerHTML = '';
      for (let i = 0; i < 100; i++) { const x = O + (i % 10) * U, y = O + Math.floor(i / 10) * U;
        svg.append(S('rect', { x, y, width: U, height: U, fill: i < state.n ? '#FF9F43' : '#fff', stroke: '#C9D3E3' })); }
      svg.append(S('rect', { x: O, y: O, width: 10 * U, height: 10 * U, fill: 'none', stroke: C.ink, 'stroke-width': 3 })); };
    const at = e => { const p = t.pt(svg, e), c = t.clamp(Math.floor((p.x - O) / U), 0, 9), r = t.clamp(Math.floor((p.y - O) / U), 0, 9); return r * 10 + c + 1; };
    let down = false;
    svg.addEventListener('pointerdown', e => { down = true; svg.setPointerCapture(e.pointerId); state.n = at(e) === state.n ? state.n - 1 : at(e); draw(); onchange && onchange(); });
    svg.addEventListener('pointermove', e => { if (down) { state.n = at(e); draw(); onchange && onchange(); } });
    svg.addEventListener('pointerup', () => { down = false; });
    svg.setAttribute('tabindex', 0);
    svg.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowLeft: -1, ArrowUp: -10, ArrowDown: 10 }[e.key]; if (d) { e.preventDefault(); state.n = t.clamp(state.n + d, 0, 100); draw(); onchange && onchange(); } });
    draw(); svg.redraw = draw; return svg;
  }

  function explore(box, t) {
    const st = { n: 25 }, read = t.h('div', { class: 'read' });
    let sl;
    const show = () => { read.innerHTML = ''; sl && sl.setv(st.n);
      read.append(t.h('span', {}, 'Phân số: ', t.h('b', {}, `${st.n}/100`), st.n % 100 && simplest(st.n) !== `${st.n}/100` ? ` = ${simplest(st.n)}` : ''),
        t.h('span', {}, 'Số thập phân: ', t.h('b', {}, dec(st.n))), t.h('span', {}, 'Phần trăm: ', t.h('b', {}, st.n + '%')),
        t.h('span', { class: 'tonly' }, `${st.n} ô trên 100 ô. Phần trăm nghĩa là "trên 100". Phần không tô: ${100 - st.n}% = ${dec(100 - st.n)}.`)); };
    const g = grid(t, st, show);
    sl = t.slider('Số ô tô', 0, 100, 1, st.n, v => { st.n = v; g.redraw(); show(); });
    const preset = (n, lab) => t.h('button', { onclick: () => { st.n = n; g.redraw(); show(); } }, lab);
    box.append(t.h('div', { class: 'play' }, g, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Tô lưới 100 ô'), sl,
      t.h('div', { class: 'chips' }, preset(50, '1/2'), preset(25, '1/4'), preset(75, '3/4'), preset(10, '1/10'), preset(20, '1/5'), preset(40, '2/5')), read)));
    show();
  }

  function game(box, t) {
    t.challenge(n => {
      const st = { n: 0 }; let target, q;
      const pool = [[50, '1/2'], [25, '1/4'], [75, '3/4'], [20, '1/5'], [60, '3/5'], [10, '1/10'], [30, '3/10'], [70, '7/10']];
      if (n === 1) { const [v, f] = t.pick(pool); target = v; q = `Tô ${f} của lưới.`; }
      else if (n === 2) { target = t.rnd(11, 89); q = `Tô ${dec(target)} của lưới.`; }
      else if (n === 3) { target = t.pick([15, 35, 45, 65, 85, 40, 90]); q = `Tô ${target}% của lưới.`; }
      else if (n === 4) { const [v, f] = t.pick(pool); target = 100 - v; q = `Tô phần còn lại khi đã bỏ ra ${f}.`; }
      else { target = t.pick([5, 8, 12, 16, 24]); q = `Tô ${simplest(target)} của lưới (viết thành phần trăm sẽ dễ hơn).`; }
      return { q, draw: b => b.append(grid(t, st, null)), check: () => st.n === target || `Bạn đã tô ${st.n} ô = ${st.n}%.`, why: () => `${simplest(target)} = ${dec(target)} = ${target}%.` };
    });
  }

  console.assert(simplest(25) === '1/4' && simplest(60) === '3/5' && dec(5) === '0.05' && dec(30) === '0.3' && dec(100) === '1', 'fdp self-check');

  CamSim.add({ id: 'fdp', subject: 'maths', stages: '5–7', title: { vi: 'Phân số – thập phân – phần trăm', en: 'Fractions, decimals and percentages' },
    units: ['S5 Fractions & decimals', 'S6 Fractions & percentages', 'S7 Percentages'],
    goals: ['Cùng một lượng có thể viết là phân số, số thập phân hay phần trăm.', 'Phần trăm nghĩa là "trên 100".', 'Rút gọn phân số có mẫu 100.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); for (let i = 0; i < 100; i++) g.append(S('rect', { x: 70 + (i % 10) * 10, y: 15 + Math.floor(i / 10) * 10, width: 10, height: 10, fill: i < 35 ? '#FF9F43' : '#fff', stroke: '#C9D3E3' })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
