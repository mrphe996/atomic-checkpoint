/* M2 Khối trăm–chục–đơn vị: add blocks, break a hundred into 10 tens or a ten into 10 ones, regroup 10 into one; read the number. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial';
  const COL = { h: '#3E7BD6', t: '#2EAD6B', o: '#FF9F43' }, NAME = { h: 'trăm', t: 'chục', o: 'đơn vị' };
  const value = b => b.h * 100 + b.t * 10 + b.o;
  // regroup: every 10 ones become a ten, every 10 tens a hundred
  const regroup = b => { const o = b.o % 10, t = b.t + Math.floor(b.o / 10), h = b.h + Math.floor(t / 10); return { h: Math.min(h, 9), t: t % 10 + (h > 9 ? (h - 9) * 10 : 0), o }; };

  // draws a 3-column mat; tap a block to break it into the next column; returns svg
  function mat(t, b, onchange, max) {
    const svg = S('svg', { viewBox: '0 0 900 380', class: 'board', 'aria-label': 'Bảng trăm, chục, đơn vị' });
    const draw = () => {
      svg.innerHTML = '';
      [['h', 0], ['t', 300], ['o', 600]].forEach(([k, x0]) => {
        svg.append(S('rect', { x: x0 + 6, y: 6, width: 288, height: 368, rx: 14, fill: k === 'h' ? '#EEF4FF' : k === 't' ? '#EAF7EF' : '#FFF4E8', stroke: C.line }),
          S('text', { x: x0 + 150, y: 34, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 700, 'font-size': 18, fill: C.ink }, `${NAME[k]}: ${b[k]}`));
        for (let i = 0; i < b[k]; i++) {
          let g;
          if (k === 'h') { const x = x0 + 20 + (i % 3) * 88, y = 50 + Math.floor(i / 3) * 88; g = S('g', {}, S('rect', { x, y, width: 80, height: 80, fill: COL.h, stroke: '#fff' }));
            for (let j = 1; j < 10; j++) g.append(S('line', { x1: x + j * 8, x2: x + j * 8, y1: y, y2: y + 80, stroke: '#ffffff66' }), S('line', { y1: y + j * 8, y2: y + j * 8, x1: x, x2: x + 80, stroke: '#ffffff66' })); }
          else if (k === 't') { const x = x0 + 20 + (i % 13) * 20, y = 50 + Math.floor(i / 13) * 88; g = S('g', {}, S('rect', { x, y, width: 14, height: 80, fill: COL.t, stroke: '#fff' }));
            for (let j = 1; j < 10; j++) g.append(S('line', { x1: x, x2: x + 14, y1: y + j * 8, y2: y + j * 8, stroke: '#ffffff88' })); }
          else { const x = x0 + 20 + (i % 13) * 20, y = 50 + Math.floor(i / 13) * 20; g = S('g', {}, S('rect', { x, y, width: 14, height: 14, fill: COL.o, stroke: '#fff' })); }
          if (k !== 'o') { g.setAttribute('role', 'button'); g.setAttribute('tabindex', 0); g.setAttribute('aria-label', `Đổi 1 ${NAME[k]} thành 10 ${k === 'h' ? 'chục' : 'đơn vị'}`); g.style.cursor = 'pointer';
            const brk = () => { if ((k === 'h' && b.t > 16) || (k === 't' && b.o > 160)) return;   // the mat has room for 26 tens and 169 ones
              if (k === 'h') { b.h--; b.t += 10; } else { b.t--; b.o += 10; } draw(); onchange && onchange(); };
            g.addEventListener('click', brk); g.addEventListener('keydown', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); brk(); } }); }
          svg.append(g);
        }
      });
    };
    draw(); svg.redraw = draw; return svg;
  }

  function controls(t, b, redraw) {
    const btn = (k, d, lab) => t.h('button', { onclick: () => { if (b[k] + d >= 0 && b[k] + d <= 26) { b[k] += d; redraw(); } } }, lab);
    return t.h('div', { class: 'chips' }, btn('h', 1, '+ 1 trăm'), btn('t', 1, '+ 1 chục'), btn('o', 1, '+ 1 đơn vị'), btn('h', -1, '− trăm'), btn('t', -1, '− chục'), btn('o', -1, '− đơn vị'));
  }

  function explore(box, t) {
    const b = { h: 1, t: 3, o: 5 }, read = t.h('div', { class: 'read' }), holder = t.h('div');
    let svg;
    const show = () => { read.innerHTML = ''; read.append(t.h('span', {}, 'Số: ', t.h('b', {}, value(b))),
      t.h('span', {}, `${b.h} trăm + ${b.t} chục + ${b.o} đơn vị`), t.h('span', {}, `${b.h * 100} + ${b.t * 10} + ${b.o} = ${value(b)}`),
      t.h('span', { class: 'tonly' }, b.t > 9 || b.o > 9 ? 'Có cột nhiều hơn 9: bấm "Gộp" để viết số chuẩn.' : 'Mỗi cột có không quá 9 khối.')); };
    const redraw = () => { svg.redraw(); show(); };
    svg = mat(t, b, show); holder.append(svg);
    box.append(t.h('div', { class: 'play' }, holder, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Khối'), controls(t, b, redraw),
      t.h('button', { onclick: () => { Object.assign(b, regroup(b)); redraw(); } }, 'Gộp 10 thành 1'),
      t.h('p', { class: 'en' }, 'Bấm vào một khối trăm hoặc chục để đổi nó thành 10 khối nhỏ hơn. Số không thay đổi!'), read)));
    show();
  }

  function game(box, t) {
    t.challenge(n => {
      const b = { h: 0, t: 0, o: 0 }; let svg; const read = t.h('p', { class: 'en' });
      const live = () => { read.textContent = `Bạn đang có ${b.h} trăm, ${b.t} chục, ${b.o} đơn vị = ${value(b)}`; };
      const redraw = () => { svg.redraw(); live(); };
      let q, check;
      if (n <= 3) { const N = n === 1 ? t.rnd(11, 99) : t.rnd(101, 999); q = `Xếp khối để được số ${N}.`; check = () => value(b) === N || `Số của bạn là ${value(b)}.`; }
      else { const N = t.rnd(120, 480), tens = Math.floor(N % 100 / 10) + 10; Object.assign(b, regroup({ h: 0, t: 0, o: N }));
        q = n === 4 ? `Đây là ${N}. Đổi khối để có đúng ${tens} khối chục mà số vẫn là ${N}.` : `Đây là ${N}. Đổi khối để có đúng ${b.o + 10} đơn vị mà số vẫn là ${N}.`;
        const wantT = tens, wantO = b.o + 10;
        check = () => value(b) !== N ? `Số đã đổi thành ${value(b)}. Chỉ đổi khối, không thêm bớt.` : (n === 4 ? b.t === wantT || `Đang có ${b.t} chục.` : b.o === wantO || `Đang có ${b.o} đơn vị.`); }
      return { q, draw: bx => { svg = mat(t, b, live); bx.append(svg, controls(t, b, redraw), read); live(); }, check };
    });
  }

  // self-check: 2 hundreds 13 tens 15 ones = 345 → regroup 3 4 5
  { const b = { h: 2, t: 13, o: 15 }, r = regroup(b); console.assert(value(b) === 345 && r.h === 3 && r.t === 4 && r.o === 5, 'placevalue self-check'); }

  CamSim.add({ id: 'placevalue', subject: 'maths', stages: '2–4', title: { vi: 'Khối trăm – chục – đơn vị', en: 'Place value blocks' },
    units: ['S2 Numbers to 100', 'S3 Numbers to 1000', 'S4 Numbers'],
    goals: ['Đọc và viết số theo trăm, chục, đơn vị.', '1 trăm = 10 chục, 1 chục = 10 đơn vị.', 'Một số có nhiều cách tách khác nhau.'],
    icon: () => { const g = S('svg', { viewBox: '0 0 240 130' }); g.append(S('rect', { x: 40, y: 25, width: 80, height: 80, fill: COL.h }));
      for (let i = 0; i < 3; i++) g.append(S('rect', { x: 135 + i * 18, y: 25, width: 12, height: 80, fill: COL.t })); for (let i = 0; i < 4; i++) g.append(S('rect', { x: 195, y: 25 + i * 18, width: 12, height: 12, fill: COL.o })); return g; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Thử thách', build: game }] });
})();
