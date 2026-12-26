/* M16 Xác suất: quay, gieo, tung: set up a spinner (or a dice or coin), run many trials, compare the relative frequency with the probability. */
(function () {
  const { S, C, gcd } = CamSim;
  const F = 'Lexend, Arial';
  const COL = { do: '#E5484D', xanh: '#3E7BD6', vang: '#FFC83D', la: '#2EAD6B' }, NAME = { do: 'đỏ', xanh: 'xanh dương', vang: 'vàng', la: 'xanh lá' };
  const frac = (a, b) => { if (!a) return '0'; const g = gcd(a, b); return a === b ? '1' : `${a / g}/${b / g}`; };
  // parse "3/8", "0.375", "37.5%"
  const parse = s => { s = String(s).trim().replace(',', '.'); if (/^\d+\s*\/\s*\d+$/.test(s)) { const [a, b] = s.split('/').map(Number); return b ? a / b : NaN; } if (s.endsWith('%')) return parseFloat(s) / 100; return s === '' ? NaN : Number(s); };

  function spinner(sec, angle = 0) {
    const svg = S('svg', { viewBox: '0 0 300 300', class: 'board', style: 'max-width:300px;margin:0 auto', 'aria-label': 'Vòng quay' }), n = sec.length, cx = 150, cy = 150, r = 130;
    sec.forEach((c, i) => { const a0 = i / n * 2 * Math.PI, a1 = (i + 1) / n * 2 * Math.PI, p = a => [cx + r * Math.sin(a), cy - r * Math.cos(a)], [x0, y0] = p(a0), [x1, y1] = p(a1);
      svg.append(S('path', { d: n === 1 ? `M${cx},${cy - r} a${r},${r} 0 1 1 0.1 0 z` : `M${cx},${cy} L${x0},${y0} A${r},${r} 0 ${a1 - a0 > Math.PI ? 1 : 0} 1 ${x1},${y1} Z`, fill: COL[c], stroke: '#fff', 'stroke-width': 3 })); });
    svg.append(S('circle', { cx, cy, r, fill: 'none', stroke: C.ink, 'stroke-width': 4 }), S('g', { transform: `rotate(${angle} ${cx} ${cy})` }, S('path', { d: `M${cx - 8},${cy} L${cx},${cy - 105} L${cx + 8},${cy} Z`, fill: C.ink }), S('circle', { cx, cy, r: 11, fill: C.ink })));
    return svg;
  }
  // the last dice roll (pips) or coin toss, drawn
  function face(mode, v) {
    const svg = S('svg', { viewBox: '0 0 140 140', class: 'board', style: 'max-width:140px;margin:0 auto', 'aria-label': v == null ? 'Chưa thử' : `Kết quả: ${v}` });
    if (mode === 'dice') { svg.append(S('rect', { x: 15, y: 15, width: 110, height: 110, rx: 20, fill: '#fff', stroke: C.ink, 'stroke-width': 5 }));
      const P = { 1: [[70, 70]], 2: [[45, 45], [95, 95]], 3: [[42, 42], [70, 70], [98, 98]], 4: [[45, 45], [95, 45], [45, 95], [95, 95]], 5: [[42, 42], [98, 42], [70, 70], [42, 98], [98, 98]], 6: [[45, 40], [95, 40], [45, 70], [95, 70], [45, 100], [95, 100]] };
      (P[v] || []).forEach(([x, y]) => svg.append(S('circle', { cx: x, cy: y, r: 10, fill: C.ink }))); }
    else { svg.append(S('circle', { cx: 70, cy: 70, r: 58, fill: '#FFD27A', stroke: '#B8860B', 'stroke-width': 5 }), S('text', { x: 70, y: 80, 'text-anchor': 'middle', 'font-family': F, 'font-size': 26, 'font-weight': 800, fill: '#7A5A00' }, v === 'H' ? 'NGỬA' : v === 'T' ? 'SẤP' : '?')); }
    return svg;
  }
  function bars(t, outcomes, counts, probs, total) {
    const svg = S('svg', { viewBox: `0 0 ${outcomes.length * 90 + 60} 260`, class: 'board', style: 'max-width:460px;margin:8px auto 0', 'aria-label': 'Biểu đồ tần suất' });
    svg.append(S('line', { x1: 40, x2: outcomes.length * 90 + 50, y1: 220, y2: 220, stroke: C.ink, 'stroke-width': 2 }));
    [0, 0.5, 1].forEach(v => svg.append(S('text', { x: 34, y: 225 - v * 190, 'text-anchor': 'end', 'font-family': F, 'font-size': 12, fill: C.mut }, v)));
    outcomes.forEach((o, i) => { const x = 60 + i * 90, rf = total ? counts[i] / total : 0;
      svg.append(S('rect', { x, y: 220 - rf * 190, width: 50, height: rf * 190, fill: o.c || C.pri }), S('line', { x1: x - 8, x2: x + 58, y1: 220 - probs[i] * 190, y2: 220 - probs[i] * 190, stroke: C.ink, 'stroke-width': 3, 'stroke-dasharray': '6 4', class: 'tonly' }),
        S('text', { x: x + 25, y: 240, 'text-anchor': 'middle', 'font-family': F, 'font-size': 14 }, o.n), S('text', { x: x + 25, y: 214 - rf * 190, 'text-anchor': 'middle', 'font-family': F, 'font-size': 12, 'font-weight': 700 }, counts[i])); });
    return svg;
  }

  function explore(box, t) {
    let mode = 'spin', sec = ['do', 'do', 'xanh', 'vang'], counts = {}, total = 0, angle = 0;
    const left = t.h('div'), read = t.h('div', { class: 'read' }), setup = t.h('div');
    const outs = () => mode === 'spin' ? [...new Set(sec)].map(c => ({ k: c, n: NAME[c], c: COL[c], p: sec.filter(x => x === c).length / sec.length })) :
      mode === 'dice' ? [1, 2, 3, 4, 5, 6].map(k => ({ k, n: String(k), p: 1 / 6 })) : [{ k: 'H', n: 'Mặt ngửa', p: 0.5 }, { k: 'T', n: 'Mặt sấp', p: 0.5 }];
    let last = null;
    const one = () => { const o = outs(); if (mode !== 'spin') { last = o[Math.floor(Math.random() * o.length)].k; return last; } if (mode === 'spin') { const i = Math.floor(Math.random() * sec.length); angle = (i + Math.random()) / sec.length * 360; return sec[i]; } return o[Math.floor(Math.random() * o.length)].k; };
    const run = k => { for (let i = 0; i < k; i++) { const r = one(); counts[r] = (counts[r] || 0) + 1; total++; } draw(); };
    const draw = () => { const o = outs(); left.innerHTML = '';
      if (mode === 'spin') left.append(spinner(sec, angle)); else left.append(face(mode, last));
      left.append(bars(t, o, o.map(x => counts[x.k] || 0), o.map(x => x.p), total)); read.innerHTML = '';
      read.append(t.h('span', {}, 'Số lần thử: ', t.h('b', {}, total)), ...o.map(x => t.h('span', {}, `${x.n}: ${counts[x.k] || 0} lần, tần suất ${total ? ((counts[x.k] || 0) / total).toFixed(2) : '–'}`, t.h('span', { class: 'tonly' }, ` · xác suất ${mode === 'dice' ? '1/6' : mode === 'coin' ? '1/2' : frac(sec.filter(c => c === x.k).length, sec.length)}`))),
        t.h('span', { class: 'en' }, 'Càng thử nhiều lần, cột tần suất càng gần vạch xác suất (bật Chế độ giáo viên để thấy vạch).')); };
    const editor = () => { setup.innerHTML = ''; if (mode !== 'spin') return;
      setup.append(t.h('p', { class: 'en' }, 'Các ô của vòng quay (bấm để đổi màu):'), t.h('div', { class: 'chips' }, sec.map((c, i) => t.h('button', { style: `background:${COL[c]};color:#fff;min-width:44px`, 'aria-label': `Ô ${i + 1}: ${NAME[c]}`, onclick: () => { const ks = Object.keys(COL); sec[i] = ks[(ks.indexOf(c) + 1) % ks.length]; reset(); } }, i + 1)),
        t.h('button', { onclick: () => { if (sec.length < 10) { sec.push('xanh'); reset(); } } }, '+ ô'), t.h('button', { onclick: () => { if (sec.length > 2) { sec.pop(); reset(); } } }, '− ô'))); };
    const reset = () => { counts = {}; total = 0; editor(); draw(); };
    box.append(t.h('div', { class: 'play' }, left, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Thí nghiệm'),
      t.seg('Dụng cụ', [['spin', 'Vòng quay'], ['dice', 'Xúc xắc'], ['coin', 'Đồng xu']], mode, v => { mode = v; reset(); }), setup,
      t.h('div', { class: 'chips' }, [1, 10, 100, 1000].map(k => t.h('button', { class: k === 1 ? 'pri' : '', onclick: () => run(k) }, `Thử ${k} lần`)), t.h('button', { onclick: reset }, 'Làm lại')), read)));
    reset();
  }

  function game(box, t) {
    t.challenge(n => {
      const sec = Array.from({ length: t.pick([4, 5, 6, 8]) }, () => t.pick(['do', 'xanh', 'vang'])), c = sec[0], k = sec.filter(x => x === c).length, N = sec.length;
      const inp = t.h('input', { type: 'text', class: 'ans', style: 'width:120px', 'aria-label': 'Đáp án' });
      if (n === 4) { const T = N * t.pick([10, 20, 25]);
        return { q: `Quay vòng này ${T} lần. Ước tính số lần ra màu ${NAME[c]}.`, draw: b => b.append(spinner(sec), t.h('div', { class: 'qrow' }, inp, 'lần')), check: () => parse(inp.value) === T * k / N || 'Xác suất × số lần quay.', why: () => `${frac(k, N)} × ${T} = ${T * k / N}.` }; }
      if (n === 5) { let got = null; const w = ['Chắc chắn', 'Có khả năng', 'Khó xảy ra', 'Không thể'], ask = t.pick(['tím', NAME[c]]), p = ask === 'tím' ? 0 : k / N;
        const ans = p === 0 ? 'Không thể' : p === 1 ? 'Chắc chắn' : p >= 0.5 ? 'Có khả năng' : 'Khó xảy ra';
        return { q: `Khả năng quay ra màu ${ask} là?`, draw: b => b.append(spinner(sec), t.seg('Đáp án', w.map(x => [x, x]), null, v => { got = v; })), check: () => got === ans || (got ? 'Chưa đúng. Đếm số ô màu đó.' : 'Chọn một đáp án.') }; }
      const notC = n === 3;
      return { q: `Xác suất quay ${notC ? 'KHÔNG ra' : 'ra'} màu ${NAME[c]} là bao nhiêu? (viết phân số, ví dụ 3/8)`, draw: b => b.append(spinner(sec), t.h('div', { class: 'qrow' }, inp)),
        check: () => Math.abs(parse(inp.value) - (notC ? (N - k) / N : k / N)) < 1e-9 || (Number.isNaN(parse(inp.value)) ? 'Viết dạng 3/8.' : 'Chưa đúng. Số ô màu đó ÷ tổng số ô.'), why: () => `${notC ? N - k : k}/${N}.` };
    });
  }

  console.assert(parse('3/8') === 0.375 && parse('0.5') === 0.5 && parse('25%') === 0.25 && frac(2, 4) === '1/2' && frac(4, 4) === '1', 'chance self-check');

  CamSim.add({ id: 'chance', subject: 'maths', stages: '3–9', title: { vi: 'Xác suất: quay, gieo, tung', en: 'Probability experiments' },
    units: ['S3 Chance', 'S4–S6 Probability', 'S7–S9 Probability'],
    goals: ['Mô tả khả năng: chắc chắn, có khả năng, khó xảy ra, không thể.', 'Xác suất = số kết quả thuận lợi ÷ tổng số kết quả.', 'Thử càng nhiều lần, tần suất càng gần xác suất.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); g.append(S('g', { transform: 'translate(65,8) scale(0.38)' }, ...spinner(['do', 'xanh', 'vang', 'la'], 40).childNodes)); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
