/* E1 Nghe và sắp xếp căn phòng: drag toys around a room; the sim says where each one is (on / under / in / next to); challenge: listen and place. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial', FLOOR = 430;
  // furniture: top surface y, x range; 'in' for the box uses its inside
  const FUR = [{ id: 'table', x0: 90, x1: 320, top: 280 }, { id: 'chair', x0: 370, x1: 450, top: 320 }, { id: 'box', x0: 490, x1: 590, top: 350, open: true }, { id: 'bed', x0: 630, x1: 880, top: 320 }];
  const TOYS = ['ball', 'teddy', 'book', 'apple', 'hat', 'shoes', 'doll', 'car'];
  const where = (x, y) => {
    for (const f of FUR) {
      if (f.open && x > f.x0 + 8 && x < f.x1 - 8 && y > f.top - 10 && y < FLOOR) return ['in', f.id];
      if (!f.open && x > f.x0 && x < f.x1 && y < f.top && y > f.top - 120) return ['on', f.id];
      if (!f.open && x > f.x0 && x < f.x1 && y > f.top + 20 && y <= FLOOR) return ['under', f.id];
    }
    if (y > FLOOR - 60) { const near = FUR.map(f => [f, x < f.x0 ? f.x0 - x : x > f.x1 ? x - f.x1 : 0]).filter(([, d]) => d > 0 && d < 55).sort((a, b) => a[1] - b[1])[0];
      return near ? ['next to', near[0].id] : ['on', 'floor']; }
    return [null, null];
  };
  const name = k => ({ shoes: 'the shoes', teddy: 'the teddy' }[k] || 'the ' + k);
  const sentence = (k, [p, f]) => p ? `${name(k)[0].toUpperCase() + name(k).slice(1)} ${k === 'shoes' ? 'are' : 'is'} ${p} the ${f}.` : '';
  const speak = s => { try { const u = new SpeechSynthesisUtterance(s); u.lang = 'en-GB'; u.rate = .85; speechSynthesis.cancel(); speechSynthesis.speak(u); } catch (e) {} };
  const canSpeak = typeof speechSynthesis !== 'undefined';

  function room(t) {
    const svg = S('svg', { viewBox: '0 0 900 470', class: 'board', 'aria-label': 'Căn phòng' });
    svg.append(S('rect', { width: 900, height: FLOOR, fill: '#FFF4E0' }), S('rect', { y: FLOOR, width: 900, height: 40, fill: '#D9A66B' }), S('rect', { x: 380, y: 60, width: 140, height: 110, fill: '#BFE3FF', stroke: C.ink, 'stroke-width': 4 }), S('path', { d: 'M450,60v110M380,115h140', stroke: C.ink, 'stroke-width': 3 }));
    const wood = '#C98B2B', st = { stroke: C.ink, 'stroke-width': 3, 'stroke-linejoin': 'round' };
    svg.append(S('rect', { x: 90, y: 280, width: 230, height: 20, fill: wood, ...st }), S('rect', { x: 100, y: 300, width: 14, height: 130, fill: wood, ...st }), S('rect', { x: 296, y: 300, width: 14, height: 130, fill: wood, ...st }),
      S('rect', { x: 370, y: 320, width: 80, height: 14, fill: '#E0A85A', ...st }), S('rect', { x: 436, y: 220, width: 14, height: 100, fill: '#E0A85A', ...st }), S('rect', { x: 376, y: 334, width: 10, height: 96, fill: '#E0A85A', ...st }), S('rect', { x: 436, y: 334, width: 10, height: 96, fill: '#E0A85A', ...st }),
      S('rect', { x: 630, y: 320, width: 250, height: 40, fill: '#7FB7E8', ...st }), S('rect', { x: 630, y: 250, width: 20, height: 180, fill: wood, ...st }), S('rect', { x: 860, y: 290, width: 20, height: 140, fill: wood, ...st }), S('rect', { x: 656, y: 300, width: 70, height: 22, rx: 10, fill: '#fff', ...st }), S('rect', { x: 640, y: 360, width: 230, height: 12, fill: wood, ...st }));
    const back = S('rect', { x: 490, y: 350, width: 100, height: 80, fill: '#B07A3E', ...st }), front = S('path', { d: 'M490,398 h100 v32 h-100z', fill: '#D9A66B', ...st });
    svg.append(back);
    const toyLayer = S('g'); svg.append(toyLayer, front);
    return { svg, toyLayer, front };
  }
  // a toy as a nested Art drawing, draggable; pos = centre
  function toy(t, R, k, x, y, onmove) {
    const g = S('g', { 'aria-label': k }); const inner = S('svg', { width: 64, height: 64, viewBox: '0 0 120 120', overflow: 'visible' });
    // shortcut: the library ball bounces high in its frame, so the room draws its own resting ball
    inner.innerHTML = k === 'ball' ? '<circle cx="60" cy="88" r="26" fill="#E5484D" stroke="#222" stroke-width="3"/><path d="M34 88h52M60 62v52" stroke="#FFD84D" stroke-width="6"/>' : (window.Art && Art.svg(k, 64, k) || '').replace(/^<svg[^>]*>|<\/svg>$/g, '');
    g.append(inner); const o = { k, x, y, g };
    const place = () => { inner.setAttribute('x', o.x - 32); inner.setAttribute('y', o.y - 32); };
    // dropped toys fall to the nearest surface below so 'on the table' really sits on it
    const settle = () => { const ys = [FLOOR - 30];
      for (const f of FUR) if (o.x > f.x0 && o.x < f.x1) { if (f.open) ys.push(FLOOR - 32); else if (o.y < f.top + 10) ys.push(f.top - 30); }
      o.y = Math.min(...ys.filter(v => v >= o.y - 40)); place(); onmove && onmove(); };
    t.drag(R.svg, g, (x2, y2) => { o.x = t.clamp(x2, 30, 870); o.y = t.clamp(y2, 40, FLOOR - 30); place(); }, settle, (dx, dy) => { o.x = t.clamp(o.x + dx * 20, 30, 870); o.y = t.clamp(o.y + dy * 20, 40, FLOOR - 30); place(); });
    R.toyLayer.append(g); place(); return o;
  }

  function explore(box, t) {
    const R = room(t), list = t.h('div', { class: 'read', lang: 'en' }), toys = [];
    const upd = () => { list.innerHTML = ''; toys.forEach(o => { const s = sentence(o.k, where(o.x, o.y)); list.append(t.h('span', {}, canSpeak ? t.h('button', { class: 'link', 'aria-label': 'Nghe', onclick: () => speak(s) }, '🔊 ') : '', s)); }); };
    [['ball', 160, 250], ['teddy', 740, 290], ['book', 540, 400], ['apple', 210, 400], ['hat', 410, 290]].forEach(([k, x, y]) => toys.push(toy(t, R, k, x, y, upd)));
    box.append(t.h('div', { class: 'play' }, R.svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Where is it?'), t.h('p', { class: 'en' }, 'Kéo đồ chơi đặt lên, xuống dưới, vào trong hộp hoặc bên cạnh đồ vật. Câu tiếng Anh tự thay đổi.'), list,
      t.h('p', { class: 'tonly' }, 'Gợi ý: on – trên mặt; under – bên dưới; in – bên trong; next to – bên cạnh.'))));
    upd();
  }

  function game(box, t) {
    t.challenge(n => {
      const R = room(t), toys = [['ball', 60, 400], ['teddy', 140, 400], ['book', 220, 400], ['hat', 520, 200]].map(([k, x, y]) => toy(t, R, k, x, y));
      const goals = [['in', 'box'], ['on', 'table'], ['under', 'table'], ['on', 'bed'], ['under', 'bed'], ['on', 'chair'], ['under', 'chair'], ['next to', 'bed']];
      const o = t.pick(toys), [p, f] = t.pick(goals), cmd = `Put ${name(o.k)} ${p} the ${f}.`, hide = n >= 4;
      const txt = t.h('b', { lang: 'en', hidden: hide }, cmd);
      return { q: t.h('span', {}, canSpeak ? t.h('button', { onclick: () => speak(cmd) }, '🔊 Nghe') : '', ' ', txt, hide ? t.h('button', { class: 'link', onclick: e => { txt.hidden = false; e.target.remove(); } }, 'Hiện chữ') : ''),
        draw: b => { b.append(R.svg); if (canSpeak) setTimeout(() => speak(cmd), 300); },
        check: () => { const [p2, f2] = where(o.x, o.y); return (p2 === p && f2 === f) || (p2 ? `Now: “${sentence(o.k, [p2, f2])}”` : 'Hãy đặt đồ chơi xuống.'); } };
    });
  }

  CamSim.add({ id: 'room', subject: 'esl', stages: '1–3', title: { vi: 'Nghe và sắp xếp căn phòng', en: 'Where is it? Tidy the room' },
    units: ['S1 Let\'s play', 'S1 Colours and clothes', 'S2 My family and home'],
    goals: ['Giới từ chỉ vị trí: on, under, in, next to.', 'Câu “The ball is under the table.” và câu lệnh “Put the … on the …”.', 'Nghe hiểu câu lệnh rồi làm theo.'],
    icon: () => { const R = room({ drag() {} }); R.svg.removeAttribute('class'); return R.svg; },
    screens: [{ id: 'explore', name: 'Khám phá', build: explore }, { id: 'game', name: 'Nghe và làm', build: game }] });
})();
