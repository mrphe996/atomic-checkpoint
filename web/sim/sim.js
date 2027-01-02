/* CamDay simulations (PhET-style): shared shell. Each sim registers screens; the shell draws the list page, tabs, teacher mode and the challenge score.
   Routes: #/ (list)  #/<sim id>  #/<sim id>/<screen id>. Embed in a lesson: /sim/#/<id>?embed=1 */
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const h = (tag, attrs = {}, ...kids) => { const n = document.createElement(tag); set(n, attrs); add(n, kids); return n; };
  const S = (tag, attrs = {}, ...kids) => { const n = document.createElementNS(NS, tag); set(n, attrs); add(n, kids); return n; };
  function set(n, attrs) { for (const [k, v] of Object.entries(attrs || {})) { if (k.startsWith('on') && typeof v === 'function') n.addEventListener(k.slice(2), v); else if (v !== false && v != null) n.setAttribute(k, v === true ? '' : v); } }
  function add(n, kids) { kids.flat(9).forEach(c => { if (c != null && c !== false) n.append(c.nodeType ? c : document.createTextNode(c)); }); }
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
  const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  const pick = a => a[Math.floor(Math.random() * a.length)];
  const C = { ink: '#2F3B57', mut: '#5b6475', line: '#dfe3ea', pri: '#3E7BD6', ok: '#2EAD6B', bad: '#E5484D', sun: '#FFC83D', fill: '#FF9F43', sky: '#DCEEFF', grass: '#BFE6A8' };

  // slider with label and live value; returns the input
  function slider(label, min, max, step, val, on, fmt = v => v) {
    const out = h('output', {}, fmt(val));
    const inp = h('input', { type: 'range', min, max, step, value: val, 'aria-label': label, oninput: e => { const v = +e.target.value; out.textContent = fmt(v); on(v); } });
    const box = h('label', { class: 'sl' }, h('span', {}, label), inp, out);
    box.input = inp; box.setv = v => { inp.value = v; out.textContent = fmt(v); }; return box;
  }
  const seg = (label, opts, val, on) => { const b = h('div', { class: 'seg', role: 'group', 'aria-label': label });
    opts.forEach(([v, t]) => b.append(h('button', { 'aria-pressed': String(v === val), onclick: e => { b.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', 'false')); e.currentTarget.setAttribute('aria-pressed', 'true'); on(v); } }, t))); return b; };

  // a typed answer box; .val() reads it as a number (commas allowed as the decimal mark), NaN when empty
  function num(label, w = 90) { const i = h('input', { type: 'text', inputmode: 'decimal', class: 'ans', 'aria-label': label, style: `width:${w}px`, autocomplete: 'off' });
    i.val = () => { const v = i.value.trim().replace(',', '.'); return v === '' ? NaN : Number(v); }; return i; }

  // SVG point in user units from a pointer event
  function pt(svg, e) { const p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; return p.matrixTransform(svg.getScreenCTM().inverse()); }
  // a finger is wider than most handles: a press beside one, up to 22 px from its middle, takes the nearest
  function beside(e) { if (e.target.closest('.drag') || getComputedStyle(e.target).cursor === 'pointer') return; let best, far = 1e9;
    e.currentTarget.handles.forEach(([el, grab]) => { const r = el.getBoundingClientRect(), dx = Math.abs(e.clientX - r.left - r.width / 2), dy = Math.abs(e.clientY - r.top - r.height / 2); if (r.width && dx <= Math.max(22, r.width / 2) && dy <= Math.max(22, r.height / 2) && dx + dy < far) { far = dx + dy; best = grab; } });
    if (best) best(e); }
  // make el draggable inside svg: move(x, y) gets user-unit coords; keyboard arrows call key(dx, dy)
  function drag(svg, el, move, end, key) {
    el.setAttribute('tabindex', '0'); el.classList.add('drag');
    const grab = e => { e.preventDefault(); el.setPointerCapture(e.pointerId); el.classList.add('held');
      const mv = ev => { const p = pt(svg, ev); move(p.x, p.y); };
      const up = () => { el.removeEventListener('pointermove', mv); el.removeEventListener('pointerup', up); el.removeEventListener('pointercancel', up); el.classList.remove('held'); end && end(); };
      mv(e); el.addEventListener('pointermove', mv); el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up); };
    el.addEventListener('pointerdown', grab); if (!svg.handles) { svg.handles = []; svg.addEventListener('pointerdown', beside); } svg.handles.push([el, grab]);
    if (key) el.addEventListener('keydown', e => { const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (d) { e.preventDefault(); key(d[0], d[1]); end && end(); } });
  }

  /* challenge runner: make() returns { q: text|node, draw(box) optional, check() -> true|false|string hint }. 5 rounds, star per first-try success */
  function challenge(box, ctx, make, rounds = 5) {
    let n = 0, stars = 0, tries = 0, cur;
    const head = h('div', { class: 'ch-head' }), body = h('div', { class: 'ch-body' }), fb = h('p', { class: 'fb', role: 'status', 'aria-live': 'polite' });
    const btn = h('button', { class: 'pri', onclick: check }, 'Kiểm tra'), next = h('button', { onclick: round, hidden: true }, 'Câu tiếp →');
    box.append(head, body, h('div', { class: 'row' }, btn, next), fb);
    function round() {
      if (n === rounds) { head.innerHTML = ''; body.innerHTML = ''; btn.hidden = next.hidden = true;
        fb.className = 'fb ok'; fb.textContent = '';
        body.append(h('div', { class: 'done' }, h('b', {}, `Hoàn thành! ${'★'.repeat(stars)}${'☆'.repeat(rounds - stars)}`), h('p', {}, `Đúng ngay lần đầu ${stars}/${rounds} câu.`), h('button', { class: 'pri', onclick: () => { n = stars = 0; btn.hidden = false; round(); } }, 'Chơi lại')));
        return; }
      n++; tries = 0; body.innerHTML = ''; fb.textContent = ''; fb.className = 'fb'; btn.hidden = false; next.hidden = true;
      cur = make(n); head.innerHTML = ''; head.append(h('span', { class: 'ch-n' }, `Câu ${n}/${rounds}`), h('span', { class: 'ch-q' }, cur.q));
      cur.draw && cur.draw(body);
    }
    function check() {
      const r = cur.check(); tries++;
      if (r === true) { if (tries === 1) stars++; fb.className = 'fb ok'; fb.textContent = pick(['Chính xác!', 'Đúng rồi!', 'Tuyệt!']) + (cur.why ? ' ' + cur.why() : ''); btn.hidden = true; next.hidden = false; next.focus(); }
      else { fb.className = 'fb bad'; fb.textContent = typeof r === 'string' ? r : 'Chưa đúng, thử lại nhé.'; }
    }
    round();
  }

  /* ---------- registry and pages ---------- */
  const REG = {}, ORDER = [];
  function add_(sim) { REG[sim.id] = sim; ORDER.push(sim.id); }
  const M = () => document.getElementById('main');
  const embed = /[?&]embed=1/.test(location.hash + location.search);
  let teacher = false; try { teacher = localStorage.getItem('camsim.teacher') === '1'; } catch (e) {}
  const SUBJ = { maths: 'Maths', science: 'Science', esl: 'ESL' };

  function list() {
    const m = M(); m.innerHTML = '';
    m.append(h('section', { class: 'hero' }, h('h1', {}, 'Mô phỏng tương tác'), h('p', {}, 'Học sinh kéo, chỉnh và thấy kết quả ngay. Mỗi mô phỏng có màn Khám phá và màn Thử thách tự chấm; bật Chế độ giáo viên để hiện số đo.')));
    for (const sub of ['maths', 'science', 'esl']) {
      const ids = ORDER.filter(id => REG[id].subject === sub); if (!ids.length) continue;
      m.append(h('h2', {}, SUBJ[sub]), h('div', { class: 'grid' }, ids.map(id => { const s = REG[id];
        return h('a', { class: 'card', href: '#/' + id }, h('div', { class: 'thumb' }, s.icon ? s.icon() : ''), h('div', { class: 'meta' }, h('b', {}, s.title.vi), h('span', { class: 'en' }, s.title.en),
          h('span', { class: 'tags' }, h('i', {}, 'Stage ' + s.stages), ...(s.units || []).slice(0, 3).map(u => h('i', {}, u))))); })));
    }
  }

  function page(id, scr) {
    const s = REG[id]; if (!s) return list();
    const m = M(); m.innerHTML = '';
    const sc = s.screens.find(x => x.id === scr) || s.screens[0];
    const tabs = h('nav', { class: 'tabs', 'aria-label': 'Màn' }, s.screens.map(x => h('a', { href: `#/${id}/${x.id}${embed ? '?embed=1' : ''}`, class: x === sc ? 'on' : '', 'aria-current': x === sc ? 'page' : false }, x.name)));
    const tbtn = h('button', { class: 'tch', 'aria-pressed': String(teacher), onclick: () => { teacher = !teacher; try { localStorage.setItem('camsim.teacher', teacher ? '1' : '0'); } catch (e) {} page(id, sc.id); } }, 'Chế độ giáo viên');
    const box = h('section', { class: 'stage' + (teacher ? ' teacher' : '') });
    m.append(h('div', { class: 'simhead' }, embed ? '' : h('a', { href: '#/', class: 'back' }, '← Tất cả'), h('h1', {}, s.title.vi, h('small', {}, ' · ' + s.title.en)), tbtn), tabs, box,
      embed ? '' : h('details', { class: 'about' }, h('summary', {}, 'Dùng cho bài nào · hướng dẫn giáo viên'), h('p', {}, h('b', {}, 'Stage: '), s.stages), h('p', {}, h('b', {}, 'Unit: '), (s.units || []).join(' · ')),
        s.goals ? h('ul', {}, s.goals.map(g => h('li', {}, g))) : '', h('p', {}, h('b', {}, 'Nhúng vào bài: '), h('code', {}, `<iframe src="/sim/#/${id}?embed=1" width="100%" height="640"></iframe>`))));
    sc.build(box, { teacher, h, S, C, slider, seg, num, drag, pt, clamp, gcd, rnd, pick, challenge: (mk, r) => challenge(box, { teacher }, mk, r) });
    document.title = s.title.vi + ' · Mô phỏng CamDay';
  }

  function route() { const p = location.hash.replace(/^#\/?/, '').replace(/\?.*$/, '').split('/').filter(Boolean); p[0] ? page(p[0], p[1]) : list(); }
  if (embed) document.documentElement.classList.add('embed');
  window.CamSim = { add: add_, REG, h, S, C, gcd };
  addEventListener('hashchange', route); addEventListener('DOMContentLoaded', route);
})();
