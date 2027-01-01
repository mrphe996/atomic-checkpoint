/* E2 Chỉ đường trên bản đồ: walk a character with "Go straight / Turn left / Turn right"; the sim says what is on your left and right; challenge: follow written or spoken directions. */
(function () {
  const { S, C } = CamSim;
  const F = 'Lexend, Arial', NX = 6, NY = 4, D = 140, O = 40, ST = 34; // intersections 6×4, blocks 5×3
  const PLACES = [['the school', '#FFB86B'], ['the park', '#7CC36B'], ['the bank', '#9AA5B8'], ['the hospital', '#FFFFFF'], ['the bakery', '#F7C59F'], ['the museum', '#D9C2A0'], ['the library', '#B9A3E3'], ['the cinema', '#E5484D'],
    ['the café', '#C98B2B'], ['the post office', '#FFD84D'], ['the supermarket', '#6FC1E8'], ['the train station', '#7F8CA8'], ['the police station', '#3E7BD6'], ['the zoo', '#9BD17B'], ['the sports centre', '#FF9F43']];
  const HD = [[0, -1], [1, 0], [0, 1], [-1, 0]]; // north, east, south, west
  const ix = x => O + x * D, iy = y => O + y * D;
  const block = (bx, by) => (bx >= 0 && by >= 0 && bx < NX - 1 && by < NY - 1) ? by * (NX - 1) + bx : -1;
  // blocks beside the segment walked from p heading h: [left, right]
  function sides(p, h) { const [dx, dy] = HD[h], [x, y] = p, mx = x + dx / 2, my = y + dy / 2, lx = dy, ly = -dx; // left of travel = rotate heading 90° counter-clockwise (screen coords)
    const at = s => block(Math.floor(mx + s * lx / 2 - (dx ? 0 : 0)), Math.floor(my + s * ly / 2));
    return [at(1), at(-1)]; }
  const ord = ['first', 'second', 'third', 'fourth'];

  function map(t) {
    const svg = S('svg', { viewBox: `0 0 ${2 * O + (NX - 1) * D} ${2 * O + (NY - 1) * D}`, class: 'board', 'aria-label': 'Bản đồ thị trấn' });
    svg.append(S('rect', { width: 2 * O + (NX - 1) * D, height: 2 * O + (NY - 1) * D, fill: '#9C9FA8' }));
    for (let by = 0; by < NY - 1; by++) for (let bx = 0; bx < NX - 1; bx++) { const [nm, col] = PLACES[block(bx, by)], x = ix(bx) + ST / 2 + 6, y = iy(by) + ST / 2 + 6, w = D - ST - 12;
      svg.append(S('rect', { x: ix(bx) + ST / 2, y: iy(by) + ST / 2, width: D - ST, height: D - ST, fill: '#E7E1D2' }), S('rect', { x, y, width: w, height: w, rx: 8, fill: col, stroke: C.ink, 'stroke-width': 2.5 }),
        nm === 'the hospital' ? S('path', { d: `M${x + w / 2 - 6},${y + 18}h12v12h12v12h-12v12h-12v-12h-12v-12h12z`, fill: '#E5484D' }) : '',
        S('text', { x: x + w / 2, y: y + w - 12, 'text-anchor': 'middle', 'font-family': F, 'font-weight': 700, 'font-size': 12.5, class: 'place', fill: C.ink, lang: 'en' }, nm.replace('the ', '').split(' ').map((l, i, L) => S('tspan', { x: x + w / 2, dy: i ? '1.05em' : `${-1.05 * (L.length - 1)}em` }, l)))); }
    for (let x = 0; x < NX; x++) svg.append(S('line', { x1: ix(x), x2: ix(x), y1: iy(0) - O, y2: iy(NY - 1) + O, stroke: '#fff', 'stroke-width': 2, 'stroke-dasharray': '10 10', opacity: .7 }));
    for (let y = 0; y < NY; y++) svg.append(S('line', { y1: iy(y), y2: iy(y), x1: ix(0) - O, x2: ix(NX - 1) + O, stroke: '#fff', 'stroke-width': 2, 'stroke-dasharray': '10 10', opacity: .7 }));
    const who = S('g'); svg.append(who, S('text', { x: 2 * O + (NX - 1) * D - 6, y: 30, 'text-anchor': 'end', 'font-family': F, 'font-weight': 800, 'font-size': 18, fill: '#fff' }, 'N ↑'));
    return { svg, who };
  }
  const walker = (x, y, h) => S('g', { transform: `translate(${ix(x)},${iy(y)}) rotate(${h * 90})` }, S('circle', { r: 17, fill: '#FF9F43', stroke: C.ink, 'stroke-width': 3 }), S('path', { d: 'M0,-12 l9,14 h-18z', fill: '#fff', stroke: C.ink, 'stroke-width': 1.5 }));
  const speak = s => { try { const u = new SpeechSynthesisUtterance(s); u.lang = 'en-GB'; u.rate = .85; speechSynthesis.cancel(); speechSynthesis.speak(u); } catch (e) {} };

  // character state + buttons; onstep after every move
  function controls(t, M, start, onstep) {
    const st = { p: start[0].slice(), h: start[1], last: null, log: [] };
    const draw = () => { M.who.innerHTML = ''; M.who.append(walker(st.p[0], st.p[1], st.h)); onstep && onstep(st); };
    const go = () => { const n = [st.p[0] + HD[st.h][0], st.p[1] + HD[st.h][1]]; if (n[0] < 0 || n[1] < 0 || n[0] >= NX || n[1] >= NY) return; st.last = [st.p.slice(), st.h]; st.p = n; st.log.push('Go straight.'); draw(); };
    const turn = d => { st.h = (st.h + d + 4) % 4; st.log.push(d < 0 ? 'Turn left.' : 'Turn right.'); draw(); };
    const reset = () => { st.p = start[0].slice(); st.h = start[1]; st.last = null; st.log = []; draw(); };
    const ui = t.h('div', { class: 'row' }, t.h('button', { onclick: () => turn(-1) }, '↰ Turn left'), t.h('button', { class: 'pri', onclick: go }, '⬆ Go straight'), t.h('button', { onclick: () => turn(1) }, '↱ Turn right'), t.h('button', { onclick: reset }, '↺ Về đầu'));
    M.svg.setAttribute('tabindex', '0'); M.svg.addEventListener('keydown', e => { if (e.key === 'ArrowUp') { e.preventDefault(); go(); } if (e.key === 'ArrowLeft') { e.preventDefault(); turn(-1); } if (e.key === 'ArrowRight') { e.preventDefault(); turn(1); } });
    draw(); return { st, ui };
  }

  function explore(box, t) {
    const M = map(t), read = t.h('div', { class: 'read', lang: 'en' });
    const { ui } = controls(t, M, [[2, 3], 0], st => { read.innerHTML = ''; read.append(t.h('span', {}, st.log.slice(-6).join(' ') || '—'));
      if (st.last) { const [l, r] = sides(...st.last); read.append(t.h('span', {}, 'On your left: ', t.h('b', {}, l >= 0 ? PLACES[l][0] : 'nothing')), t.h('span', {}, 'On your right: ', t.h('b', {}, r >= 0 ? PLACES[r][0] : 'nothing'))); } });
    box.append(t.h('div', { class: 'play' }, M.svg, t.h('div', { class: 'panel' }, t.h('h3', {}, 'Walk around town'), t.h('p', { class: 'en' }, 'Bấm nút (hoặc phím ↑ ← →). Chấm cam là bạn, mũi tên là hướng đang nhìn.'), ui, read)));
  }

  // directions: straight k1, turn, straight k2, target on a side of the last block
  function plan(t) {
    for (;;) { const start = [[t.rnd(1, NX - 2), NY - 1], 0], k1 = t.rnd(1, 2), turn = t.pick([-1, 1]), k2 = t.rnd(1, 3);
      let [x, y] = start[0]; y -= k1; const h = (0 + turn + 4) % 4; if (y < 0) continue;
      const before = [x, y]; x += HD[h][0] * k2; y += HD[h][1] * k2; if (x < 0 || x >= NX) continue;
      const lastFrom = [x - HD[h][0], y - HD[h][1]], [l, r] = sides(lastFrom, h), side = l >= 0 && r >= 0 ? t.pick(['left', 'right']) : l >= 0 ? 'left' : 'right', tgt = side === 'left' ? l : r; if (tgt < 0) continue;
      const tw = turn < 0 ? 'left' : 'right', nm = PLACES[tgt][0], Nm = nm[0].toUpperCase() + nm.slice(1);
      const a = t.pick([0, 1]) ? `Go straight on for ${k1} block${k1 > 1 ? 's' : ''}. Turn ${tw}.` : `Take the ${ord[k1 - 1]} ${tw}.`;
      const b = k2 === 1 ? 'Walk one block.' : `Go straight on for ${k2} blocks.`;
      return { start, end: [x, y], h, text: `${a} ${b} ${Nm} is on your ${side}.`, nm, before };
    }
  }
  function game(box, t) {
    t.challenge(n => {
      const M = map(t), P = plan(t), hide = n >= 4, txt = t.h('b', { lang: 'en', hidden: hide }, P.text); const { st, ui } = controls(t, M, P.start);
      return { q: t.h('span', {}, `Đi đến ${P.nm.replace('the ', '')}: `, typeof speechSynthesis !== 'undefined' ? t.h('button', { onclick: () => speak(P.text) }, '🔊 Nghe') : '', ' ', txt, hide ? t.h('button', { class: 'link', onclick: e => { txt.hidden = false; e.target.remove(); } }, 'Hiện chữ') : ''),
        draw: b => b.append(t.h('div', { class: 'play' }, M.svg, t.h('div', { class: 'panel' }, t.h('p', { class: 'en' }, 'Làm theo chỉ dẫn, rồi bấm Kiểm tra.'), ui))),
        check: () => (st.p[0] === P.end[0] && st.p[1] === P.end[1] && st.last && st.last[1] === P.h) || 'Chưa đúng chỗ. Bấm “Về đầu” và đọc lại từng câu.', why: () => `You are at ${P.nm}.` };
    });
  }

  // self-check: walking north from (2,3) to (2,2): left is block (1,2), right is block (2,2)
  { const [l, r] = sides([2, 3], 0); console.assert(l === block(1, 2) && r === block(2, 2), 'map sides self-check');
    const [l2, r2] = sides([2, 2], 1); console.assert(l2 === block(2, 1) && r2 === block(2, 2), 'map sides east self-check'); }

  CamSim.add({ id: 'directions', subject: 'esl', stages: '3–9', title: { vi: 'Chỉ đường trên bản đồ', en: 'Giving directions' },
    units: ['S3 Our town', 'S7 From A to B', 'S9 Tourism'],
    goals: ['Câu chỉ đường: Go straight on, Turn left/right, Take the second left.', 'Vị trí: It\'s on your left / right.', 'Đọc hoặc nghe chỉ dẫn rồi làm theo.'],
    icon: () => { const M = map(); M.svg.removeAttribute('class'); M.who.append(walker(2, 3, 0)); return M.svg; },
    screens: [{ id: 'explore', name: 'Đi dạo', build: explore }, { id: 'game', name: 'Làm theo chỉ dẫn', build: game }] });
})();
