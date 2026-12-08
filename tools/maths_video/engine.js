// Camday maths lesson video engine: builds a 1280×720 animated stage from a timed spec and exposes seek(t)
// so a headless browser can render every frame deterministically (Web Animations are created paused).
(function () {
  const W = 1280, H = 720, INK = '#1B2433', YEL = '#FFD84D', BLUE = '#2F6FEB', RED = '#E0483E', GREEN = '#1F9D61', GREY = '#8A94A6';
  const NS = 'http://www.w3.org/2000/svg';
  const stage = document.getElementById('stage');
  const anims = [];
  const arts = [];   // drawn pictures on screen: [{n, t0, t1}]
  const anim = (node, frames, start, dur, opt) => { const a = node.animate(frames, Object.assign({ delay: start * 1000, duration: Math.max(1, dur * 1000), fill: 'both', easing: 'cubic-bezier(.22,.8,.3,1)' }, opt || {})); a.pause(); anims.push(a); return a; };
  // div(): text goes through CamSym.fix (web/art2.js) so CamDay symbols and drawings show, never the device's emoji font
  const div = (cls, html, css) => { const d = document.createElement('div'); if (cls) d.className = cls; if (html != null) d.innerHTML = window.CamSym ? CamSym.fix(String(html)) : html; if (css) Object.assign(d.style, css); return d; };
  const svgEl = (tag, attrs) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); return e; };
  const tex = s => s.replace(/\$\$(.+?)\$\$/g, (_, t) => katex.renderToString(t, { throwOnError: false })).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
  // appear: fade + rise; hide: fade out
  const appear = (n, t, d = 0.5, from = 'translateY(18px)') => anim(n, [{ opacity: 0, transform: from }, { opacity: 1, transform: 'none' }], t, d);
  const hide = (n, t, d = 0.35) => anim(n, [{ opacity: 1 }, { opacity: 0 }], t, d, { fill: 'forwards' });

  function header(spec) {
    const h = div('hdr', `<img src="${spec.icon}"><span>${spec.stageLabel}</span><b>Lesson ${spec.lessonId} · ${spec.lessonTitle}</b>`);
    stage.append(h); appear(h, spec.introEnd - 0.4, 0.6, 'translateY(-20px)');
    const bar = div('prog'); stage.append(bar);
    anim(bar, [{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], 0, spec.total, { easing: 'linear' })._bg = true;
  }

  function intro(spec) {
    const box = div('intro'); stage.append(box);
    const logo = div('ilogo', `<img src="${spec.logo}">`); box.append(logo);
    anim(logo, [{ opacity: 0, transform: 'scale(.6) rotate(-6deg)' }, { opacity: 1, transform: 'scale(1.08)' }, { opacity: 1, transform: 'scale(1)' }], 0.2, 1.1);
    const band = div('iband'); box.append(band); anim(band, [{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], 0.9, 0.7);
    if (spec.hello) { const hi = div('ihello', spec.hello); box.append(hi); appear(hi, 0.4, 0.6, 'scale(.7)'); }
    const st = div('istage', spec.stageLabel); box.append(st); appear(st, 1.2);
    const tt = div('ititle', `Lesson ${spec.lessonId}<br>${spec.lessonTitle}`); box.append(tt); appear(tt, 1.5, 0.7);
    if (spec.toc) {   // 7–9: the chapters of this video, one by one
      const l = div('itoc'); box.append(l);
      const t0 = spec.tocAt || 2.3, step = spec.tocAt ? Math.min(0.6, (spec.introEnd - 1.2 - t0) / spec.toc.length) : 0.35 * 6 / spec.toc.length;   // the plan: chapters come in while it is spoken
      spec.toc.forEach((c, i) => { const r = div('', `<b>${i + 1}</b>${c}`); l.append(r); appear(r, t0 + i * step, 0.4); });
      if (spec.goal) { const g = div('igoal', `<b>In this lesson you will</b> ${spec.goal}`); box.insertBefore(g, l); appear(g, spec.goalAt || 3, 0.5); }
    }
    hide(box, spec.introEnd - 0.4, 0.4);
  }

  // ---------- widgets ----------
  function numline(scene, a, t) {
    const x0 = a.x0 || 120, x1 = a.x1 || 1160, y = a.y || 520, mn = a.min, mx = a.max, sx = v => x0 + (v - mn) / (mx - mn) * (x1 - x0);
    const svg = svgEl('svg', { width: W, height: H, class: 'layer' }); scene.box.append(svg);
    const line = svgEl('line', { x1: x0 - 20, y1: y, x2: x1 + 20, y2: y, stroke: INK, 'stroke-width': 4, 'stroke-linecap': 'round' }); svg.append(line);
    const len = x1 - x0 + 40; line.style.strokeDasharray = len; anim(line, [{ strokeDashoffset: len }, { strokeDashoffset: 0 }], t, 0.8);
    for (let i = 0, st = a.step || 1; mn + i * st <= mx + 1e-9; i++) {
      const v = +(mn + i * st).toFixed(6), g = svgEl('g', {}); svg.append(g);
      g.append(svgEl('line', { x1: sx(v), y1: y - 10, x2: sx(v), y2: y + 10, stroke: v === 0 ? INK : GREY, 'stroke-width': v === 0 ? 4 : 2 }));
      if (!a.every || Math.abs(v / a.every - Math.round(v / a.every)) < 1e-6) { const tx = svgEl('text', { x: sx(v), y: y + 40, 'text-anchor': 'middle', class: 'nlt' + (v === 0 ? ' zero' : '') }); tx.textContent = a.hour != null ? (a.hour + Math.floor(v / 60)) + ':' + String(v % 60).padStart(2, '0') : v < 0 ? '−' + (-v) : v; g.append(tx); }   // a.hour: minutes after that hour, shown as clock times
      appear(g, t + 0.3 + (v - mn) / (a.step || 1) * 0.03, 0.3, 'translateY(6px)');
    }
    scene.nl[a.id] = { svg, sx, y };
  }
  function nlDot(scene, a, t) {
    const n = scene.nl[a.nl], x = n.sx(a.v), c = a.color || BLUE;
    const g = svgEl('g', {}); n.svg.append(g);
    g.append(svgEl('circle', { cx: x, cy: n.y, r: 13, fill: c }));
    if (a.label) { const tx = svgEl('text', { x, y: n.y - 26, 'text-anchor': 'middle', class: 'nll', fill: c }); tx.textContent = a.label; g.append(tx); }
    anim(g, [{ opacity: 0, transform: `translate(0,-30px)` }, { opacity: 1, transform: 'none' }], t, 0.45, { easing: 'cubic-bezier(.3,1.6,.5,1)' });
    if (a.out) hide(g, t + a.out);
  }
  function nlJump(scene, a, t) {
    // an arc from a.from to a.to drawn while a token travels along it; one hop per whole step when a.hops
    const n = scene.nl[a.nl], c = a.color || (a.to >= a.from ? GREEN : RED), xa = n.sx(a.from), xb = n.sx(a.to), y = n.y;
    const dur = a.dur || Math.min(3.2, 0.5 + Math.abs(a.to - a.from) * 0.22), hgt = Math.min(150, 40 + Math.abs(xb - xa) * 0.25);   // always above the line: labels sit below it
    const path = svgEl('path', { d: `M${xa} ${y} Q ${(xa + xb) / 2} ${y - 2 * hgt} ${xb} ${y}`, fill: 'none', stroke: c, 'stroke-width': 5, 'stroke-linecap': 'round' }); n.svg.append(path);
    const L = path.getTotalLength(); path.style.strokeDasharray = L; anim(path, [{ strokeDashoffset: L }, { strokeDashoffset: 0 }], t, dur, { easing: 'ease-in-out' });
    const head = svgEl('path', { d: `M${xb} ${y - 4} l ${xb > xa ? -16 : 16} -14 l 0 22 z`, fill: c }); n.svg.append(head); appear(head, t + dur - 0.1, 0.25, 'scale(.5)');
    const tok = svgEl('circle', { cx: 0, cy: 0, r: 11, fill: '#fff', stroke: c, 'stroke-width': 5 }); n.svg.append(tok);
    const kf = []; for (let i = 0; i <= 24; i++) { const p = path.getPointAtLength(L * i / 24); kf.push({ transform: `translate(${p.x}px,${p.y}px)`, opacity: i ? 1 : 0 }); }
    anim(tok, kf, t, dur, { easing: 'ease-in-out' });
    let tx = null; if (a.label) { tx = svgEl('text', { x: (xa + xb) / 2, y: hgt > 0 ? y - hgt - 14 : y - hgt + 30, 'text-anchor': 'middle', class: 'nll', fill: c }); tx.textContent = a.label; n.svg.append(tx); appear(tx, t + dur * 0.4, 0.4); }
    if (a.out) [path, head, tok, tx].filter(Boolean).forEach(e => hide(e, t + a.out));
  }
  function therm(scene, a, t) {
    // thermometer whose liquid rises/falls through the listed values: a.seq = [[time offset, value], ...]
    const x = a.x || 1050, top = a.top || 150, bot = a.bot || 560, mn = a.min, mx = a.max, sy = v => bot - (v - mn) / (mx - mn) * (bot - top);
    const svg = svgEl('svg', { width: W, height: H, class: 'layer' }); scene.box.append(svg);
    const g = svgEl('g', {}); svg.append(g);
    g.append(svgEl('rect', { x: x - 22, y: top - 20, width: 44, height: bot - top + 40, rx: 22, fill: '#fff', stroke: INK, 'stroke-width': 4 }));
    g.append(svgEl('circle', { cx: x, cy: bot + 40, r: 36, fill: RED, stroke: INK, 'stroke-width': 4 }));
    for (let v = mn; v <= mx; v += (a.step || 2)) {
      g.append(svgEl('line', { x1: x + 22, y1: sy(v), x2: x + 34, y2: sy(v), stroke: INK, 'stroke-width': 2 }));
      const tx = svgEl('text', { x: x + 42, y: sy(v) + 7, class: 'tht' + (v === 0 ? ' zero' : '') }); tx.textContent = (v < 0 ? '−' + (-v) : v) + '°'; g.append(tx);
    }
    const zero = svgEl('line', { x1: x - 60, y1: sy(0), x2: x + 22, y2: sy(0), stroke: BLUE, 'stroke-width': 2, 'stroke-dasharray': '6 6' }); g.append(zero);
    appear(g, t, 0.6, 'translateX(40px)');
    const full = bot + 20 - top, sc = v => (bot + 20 - sy(v)) / full;
    const liq = svgEl('rect', { x: x - 12, y: top, width: 24, height: full, fill: RED }); svg.append(liq);
    liq.style.transformBox = 'fill-box'; liq.style.transformOrigin = 'bottom'; liq.style.transform = `scaleY(${sc(a.seq[0][1])})`;
    anim(liq, [{ opacity: 0 }, { opacity: 1 }], t, 0.6);
    a.seq.forEach(([dt, v], i) => { if (i) anim(liq, [{ transform: `scaleY(${sc(a.seq[i - 1][1])})` }, { transform: `scaleY(${sc(v)})` }], t + dt, 1.2, { fill: 'forwards', easing: 'ease-in-out' }); });
    a.seq.forEach(([dt, v], i) => { const lb = div('thlabel', (v < 0 ? '−' + (-v) : v) + ' °C', { left: (x - 190) + 'px', top: (sy(v) - 24) + 'px' }); scene.box.append(lb); appear(lb, t + dt + (i ? 1.2 : 0.3), 0.4, 'translateX(-20px)'); if (i < a.seq.length - 1) hide(lb, t + a.seq[i + 1][0] + 0.4); });
  }
  function table(scene, a, t) {
    const tb = div('tbl'); Object.assign(tb.style, { left: (a.x || 80) + 'px', top: (a.y || 170) + 'px' });
    tb.innerHTML = `<table><tr>${a.head.map(h => `<th>${tex(h)}</th>`).join('')}</tr>${a.rows.map(r => `<tr>${r.map(c => `<td>${tex(c)}</td>`).join('')}</tr>`).join('')}</table>`;
    scene.box.append(tb); appear(tb, t, 0.4);   // the whole grid, so no empty table shows before its step
    scene.rows[a.id] = [...tb.querySelectorAll('tr')].slice(1); scene.rows[a.id].forEach(r => r.style.opacity = 0);
  }
  function fig(scene, a, t) {
    const g = window.AtomicFig && window.AtomicFig.get(a.fig.kind, a.fig); if (!g) return;
    const d = div('figbox' + (a.big ? ' big' : ''), g.svg, { left: (a.x || 700) + 'px', top: (a.y || 160) + 'px', width: (a.w || 500) + 'px' }); scene.box.append(d); appear(d, t, 0.6, 'scale(.92)'); if (!a.nopoint) scene.pts.push([t, d]); if (a.id) scene.items[a.id] = d;
  }

  function bar(scene, a, t) {
    // a bar cut into a.n equal parts; the first a.k parts are shaded one by one from t + a.shade
    const x = a.x || 80, y = a.y || 200, w = a.w || 640, h = a.h || 70, n = a.n, svg = svgEl('svg', { width: W, height: H, class: 'layer' }); scene.box.append(svg);
    const g = svgEl('g', {}); svg.append(g); appear(g, t, 0.5, 'translateX(-30px)');
    for (let i = 0; i < (a.k || 0); i++) { const r = svgEl('rect', { x: x + i * w / n, y, width: w / n, height: h, fill: a.color || '#9EC1F2' }); svg.insertBefore(r, g); anim(r, [{ opacity: 0 }, { opacity: 1 }], t + (a.shade != null ? a.shade : 0.6) + i * 0.35, 0.3); if (a.out) hide(r, t + a.out); }
    for (let i = 0; i < n; i++) g.append(svgEl('rect', { x: x + i * w / n, y, width: w / n, height: h, fill: 'none', stroke: INK, 'stroke-width': 4 }));
    if (a.out) hide(g, t + a.out);
    const anc = (ax, aw) => { const d = div('', '', { position: 'absolute', left: ax + 'px', top: y + 'px', width: aw + 'px', height: h + 'px' }); scene.box.append(d); return d; };   // invisible boxes the pointer can aim at
    const whole = anc(x, w); if (a.id) scene.items[a.id] = whole; if (!a.nopoint) scene.pts.push([t, whole]);
    for (let i = 0; i < (a.k || 0); i++) scene.pts.push([t + (a.shade != null ? a.shade : 0.6) + i * 0.35, anc(x + i * w / n, w / n), true]);
  }
  function grid(scene, a, t) {
    // squares of a.size px at (a.x, a.y): every cell of a.cols × a.rows, or only a.cells [[col, row], …]; they pop in row by row
    const svg = svgEl('svg', { width: W, height: H, class: 'layer' }), z = a.size || 50; scene.box.append(svg);
    const cells = a.cells || [...Array(a.rows)].flatMap((_, r) => [...Array(a.cols)].map((_, c) => [c, r]));
    cells.forEach(([c, r]) => { const q = svgEl('rect', { x: a.x + c * z, y: a.y + r * z, width: z, height: z, fill: a.color || '#DCE8FB', stroke: INK, 'stroke-width': 3 }); svg.append(q); appear(q, t + r * 0.12, 0.3, 'scale(.6)'); if (a.out) hide(q, t + a.out); });
  }
  function venn(scene, a, t) {
    // two overlapping circles labelled a.left / a.right inside a box (outside = neither rule)
    const x = a.x || 360, y = a.y || 150, svg = svgEl('svg', { width: W, height: H, class: 'layer' }); scene.box.append(svg);
    const g = svgEl('g', {}); svg.append(g); appear(g, t, 0.5, 'scale(.9)');
    g.append(svgEl('rect', { x, y, width: 600, height: 380, rx: 18, fill: '#fff', stroke: INK, 'stroke-width': 3 }));
    [[x + 220, a.left, '#F2B880'], [x + 380, a.right, '#9EC1F2']].forEach(([cx, lab, c]) => {
      g.append(svgEl('circle', { cx, cy: y + 200, r: 150, fill: c, 'fill-opacity': 0.45, stroke: INK, 'stroke-width': 3 }));
      const tx = svgEl('text', { x: cx + (cx < x + 300 ? -60 : 60), y: y + 36, 'text-anchor': 'middle', class: 'nll', fill: INK }); tx.textContent = lab; g.append(tx);
    });
  }
  function line(scene, a, t) {
    const svg = svgEl('svg', { width: W, height: H, class: 'layer' }); scene.box.append(svg);
    const l = svgEl('line', { x1: a.x1, y1: a.y1, x2: a.x2 != null ? a.x2 : a.x1, y2: a.y2, stroke: a.color || RED, 'stroke-width': a.solid ? 7 : 5, 'stroke-dasharray': a.solid ? 'none' : '12 10', 'stroke-linecap': 'round' }); svg.append(l);
    anim(l, [{ opacity: 0 }, { opacity: 1 }], t, 0.5); if (a.out) hide(l, t + a.out);
  }
  // ---------- science drawings: an SVG whose parts (data-p="name") move, light up, or carry flowing dots ----------
  const parts = (S, a) => { const d = S.items[a.art]; return [].concat(a.p).flatMap(p => [...d.querySelectorAll(`[data-p~="${p}"]`)]); };
  const till = (S, a, t, lap) => a.rep === 'end' ? Math.max(1, (S.end - 0.4 - t) / lap) : a.rep || 1;   // rep: 'end' = keep going until the scene ends
  function art(S, a, t) {
    const d = div('art', a.svg, { left: a.x + 'px', top: a.y + 'px', width: a.w + 'px' }); S.box.append(d); S.items[a.id] = d;
    d.querySelectorAll('[data-p]').forEach(e => { e.style.transformBox = 'fill-box'; e.style.transformOrigin = e.getAttribute('data-o') || 'center'; });
    appear(d, t, 0.6, 'scale(.94)'); if (!a.nopoint) S.pts.push([t, d]);
  }
  function partAnchor(S, a, el) {   // an invisible box over one part, for the pointer (layout boxes ignore the entrance transform)
    const d = S.items[a.art], svg = d.querySelector('svg'), vb = svg.viewBox.baseVal, k = d.offsetWidth / vb.width, b = el.getBBox();
    const n = div('', '', { position: 'absolute', left: d.offsetLeft + (b.x - vb.x) * k + 'px', top: d.offsetTop + (b.y - vb.y) * k + 'px', width: b.width * k + 'px', height: b.height * k + 'px' }); S.box.append(n); return n;
  }
  function partAnim(S, a, t) {
    parts(S, a).forEach((el, i) => {
      const ti = t + (a.stag || 0) * i, x = anim(el, a.kf, ti, a.dur || 0.6, { iterations: till(S, a, ti, a.dur || 0.6), iterationStart: a.ist || 0, direction: a.dir || 'normal', easing: a.ease || 'ease-in-out', fill: a.fill || 'both' });
      if (a.pt && (i === 0 || a.stag)) S.pts.push([ti, partAnchor(S, a, el), true]);
    });
  }
  function flow(S, a, t) {   // a.n dots spread along path a.path, going round it every a.lap seconds
    parts(S, Object.assign({}, a, { p: a.path })).forEach(path => {
      const L = path.getTotalLength(), kf = [], cols = [].concat(a.color || RED);
      for (let i = 0; i <= 40; i++) { const q = path.getPointAtLength(L * i / 40); kf.push({ transform: `translate(${q.x}px,${q.y}px)`, opacity: 1 }); }
      if (a.fade) { kf[0].opacity = 0; kf[kf.length - 1].opacity = 0; }
      for (let k = 0; k < (a.n || 8); k++) {
        const r = a.r || 9, col = cols[k % cols.length], c = svgEl('g', {});
        c.append(svgEl(a.shape === 'sq' ? 'rect' : 'circle', a.shape === 'sq' ? { x: -r, y: -r, width: 2 * r, height: 2 * r, rx: 3, fill: col, stroke: '#fff', 'stroke-width': 2 } : { r, fill: col, stroke: a.shape === 'cell' ? INK : '#fff', 'stroke-width': a.shape === 'cell' ? 3 : 2 }));
        if (a.shape === 'cell') c.append(svgEl('circle', { r: r * 0.45, fill: '#fff', 'fill-opacity': 0.35 }));   // a red blood cell: a disc with a dip in the middle
        c.style.opacity = 0; path.parentNode.append(c);
        anim(c, kf, t, a.lap || 4, { iterations: till(S, a, t, a.lap || 4), iterationStart: a.fade ? 0 : k / (a.n || 8), delay: (t + (a.fade ? k * (a.lap || 4) / (a.n || 8) : 0)) * 1000, easing: a.ease || 'linear', direction: a.dir || 'normal', fill: 'none' });
      }
    });
  }
  function drawPart(S, a, t) {   // hidden (arrow heads too) until it is drawn
    parts(S, a).forEach((el, i) => { const L = el.getTotalLength(), ti = t + (a.stag || 0) * i; el.style.strokeDasharray = L; anim(el, [{ strokeDashoffset: L, opacity: 0 }, { strokeDashoffset: L * 0.98, opacity: 1, offset: 0.02 }, { strokeDashoffset: 0, opacity: 1 }], ti, a.dur || 1.2, { easing: 'ease-in-out' }); if (a.pt) S.pts.push([ti, partAnchor(S, a, el), true]); });
  }
  const ganims = [];   // the guide's own moves: the renderer re-photographs only its corner while nothing else moves
  function guide(spec) {
    const n0 = anims.length;
    // the stage's guide in the corner; its mouth opens with the loudness of the voice (spec.talk: [start, levels at 25 fps]) and its wings/arms move while it talks
    if (!spec.guide) return;
    const g = div('guide', Islands.reporter(Islands.world(spec.guide))); stage.append(g); appear(g, 0.1, 0.6, 'translateY(60px)');
    const mouth = g.querySelector('.g-mouth'), eyes = g.querySelectorAll('.g-eye'), moves = g.querySelectorAll('.g-flap,.g-wag,.g-wave,.g-wiggle,.g-nod');
    [mouth, ...eyes, ...moves].forEach(e => e && (e.style.transformBox = 'fill-box'));
    if (mouth) { mouth.style.transformOrigin = 'center top'; mouth.style.transform = 'scaleY(.22)'; }
    eyes.forEach(e => { e.style.transformOrigin = 'center'; for (let t = 2.5; t < spec.total; t += 4.3) anim(e, [{ transform: 'scaleY(1)' }, { transform: 'scaleY(.1)' }, { transform: 'scaleY(1)' }], t, 0.24, { fill: 'none' }); });
    moves.forEach(e => { e.style.transformOrigin = e.classList.contains('r') ? 'top left' : e.classList.contains('g-nod') ? 'left bottom' : 'top right'; });
    spec.talk.forEach(([t0, lv]) => {
      const d = lv.length / 25;
      if (mouth) anim(mouth, lv.map(v => ({ transform: `scaleY(${(0.22 + v).toFixed(2)})` })), t0, d, { easing: 'linear', fill: 'none' });
      const kf = []; for (let i = 0; i <= Math.max(2, Math.round(d / 0.35)); i++) kf.push({ transform: `rotate(${i % 2 ? -10 : 0}deg)` });
      moves.forEach(e => anim(e, kf, t0, d, { easing: 'ease-in-out', fill: 'none' }));
    });
    ganims.push(...anims.splice(n0 + 1));   // keep the entrance with the scene animations
  }

  // ---------- scenes ----------
  const CHIP = { hook: ['Start here', '#DDEEFF'], recall: ['Remember', '#EDEDED'], idea: ['Key idea', '#FFF1B8'], method: ['Method', '#F1E6F7'], example: ['Worked example', '#FFF1B8'],
    error: ['Spot the mistake', '#DFF4EA'], story: ['Story', '#E4F6E4'], ido: ['I do', '#FFF1B8'], wedo: ['We do', '#DDEEFF'], youtry: ['You try', '#FFD84D'], mistake: ['Common mistake', '#FDE2E2'], life: ['Real life', '#E4F6E4'], summary: ['Key points', '#FFD84D'], pause: ['Pause question', '#FFD84D'] };
  function scene(spec, sc) {
    const box = div('scene'); stage.append(box); const S = { box, nl: {}, rows: {}, items: {}, y: 150, pts: [], tf: {}, clk: {}, pie: {}, bal: {}, end: sc.end };
    anim(box, [{ opacity: 0 }, { opacity: 1 }], sc.start, 0.35); if (sc.end < spec.total - 0.5) hide(box, sc.end - 0.35);
    if (sc.kind) { const c = CHIP[sc.kind] || ['', '#eee']; const h = div('shead', `<span class="chip" style="background:${c[1]}">${c[0]}</span><h2>${tex(sc.title || '')}</h2>`); box.append(h); appear(h, sc.start + 0.1, 0.5, 'translateX(-30px)'); }
    sc.steps.forEach(st => (st.do || []).forEach(a => {
      const t = st.start + (a.at || 0.15);
      if (a.a === 'text' || a.a === 'big' || a.a === 'math' || a.a === 'note') {
        const n = div('it ' + a.a, tex(a.html), {}); if (a.color) n.style.color = a.color;
        if (a.x != null) Object.assign(n.style, { left: a.x + 'px', top: a.y + 'px' }); else { n.style.left = '80px'; n.style.top = S.y + 'px'; S.y += a.a === 'big' ? 86 : a.a === 'math' ? 70 : 58; }
        if (a.w) n.style.width = a.w + 'px';
        box.append(n); appear(n, t, 0.5, a.from || 'translateY(18px)'); if (!a.nopoint) S.pts.push([t, n]); if (a.id) S.items[a.id] = n; if (a.out) hide(n, t + a.out);
      } else if (a.a === 'gap') S.y += a.h || 20;
      else if (a.a === 'reset') S.y = a.y || 150;
      else if (a.a === 'hl') { const n = S.items[a.id]; const r = div('hlbox'); n.append(r); anim(r, [{ opacity: 0, transform: 'scaleX(0)' }, { opacity: 1, transform: 'scaleX(1)' }], t, 0.5); if (a.out) hide(r, t + a.out); }
      else if (a.a === 'strike') { const n = S.items[a.id]; const r = div('strike'); n.append(r); anim(r, [{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], t, 0.5); }
      else if (a.a === 'tick' || a.a === 'cross') { const n = S.items[a.id]; const r = div('mark ' + a.a, a.a === 'tick' ? '✓' : '✗'); n.append(r); anim(r, [{ opacity: 0, transform: 'scale(2.2)' }, { opacity: 1, transform: 'scale(1)' }], t, 0.45, { easing: 'cubic-bezier(.3,1.6,.5,1)' }); }
      else if (a.a === 'fadeout') { hide(S.items[a.id], t); }
      else if (a.a === 'nl') numline(S, a, t);
      else if (a.a === 'dot') nlDot(S, a, t);
      else if (a.a === 'jump') nlJump(S, a, t);
      else if (a.a === 'therm') therm(S, a, t);
      else if (a.a === 'table') { table(S, a, t); const tb = S.box.lastElementChild; if (tb && !a.nopoint) S.pts.push([t, tb]); if (a.id && tb) S.items[a.id + '.box'] = tb; }
      else if (a.a === 'row') { appear(S.rows[a.id][a.i], t, 0.45, 'translateX(-24px)'); S.pts.push([t, S.rows[a.id][a.i], true]); }
      else if (a.a === 'fig') fig(S, a, t);
      else if (a.a === 'bar') bar(S, a, t);
      else if (a.a === 'line') line(S, a, t);
      else if (a.a === 'grid') grid(S, a, t);
      else if (a.a === 'venn') venn(S, a, t);
      else if (a.a === 'pausecard') { const bd = div('backdrop'); box.append(bd); anim(bd, [{ opacity: 0 }, { opacity: 1 }], t, 0.4); const n = div('pausecard', `<div class="pc-ic">⏸</div><div><b>Your turn</b><p>${tex(a.html)}</p><small>The video stops so you can answer.</small></div>`); box.append(n); appear(n, t, 0.6, 'scale(.85)'); if (st.next) { hide(n, st.next - 0.3); hide(bd, st.next - 0.3); } }
      else if (a.a === 'emoji') {
        const n = div('emoji', '', { left: a.x + 'px', top: a.y + 'px', fontSize: (a.size || 90) + 'px' }); box.append(n);
        const sps = (/@[a-z]/.test(a.html) ? a.html.trim().split(/\s+/) : [...new Intl.Segmenter().segment(a.html)].map(x => x.segment)).filter(x => x.trim()).map(g => { const sp = div('one', g); n.append(sp); return sp; });
        if (!a.seq) { anim(n, [{ opacity: 0, transform: 'scale(.3) rotate(-20deg)' }, { opacity: 1, transform: 'scale(1.15)' }, { opacity: 1, transform: 'scale(1)' }], t, 0.7); S.pts.push([t, n]); }
        else { n.style.opacity = 1; countUp(S, sps, a, t, true); }   // one at a time, as the narration counts them
        if (a.id) S.items[a.id] = n; if (a.out) hide(n, t + a.out); }
      else if (a.a === 'pict') {   // a drawn picture (web/art1.js) whose own movement plays while it is on screen
        const n = div('artpic', window.Art ? Art.svg(a.name, a.size || 160) : '', { position: 'absolute', left: a.x + 'px', top: a.y + 'px', lineHeight: 0 }); box.append(n);
        appear(n, t, 0.6, 'scale(.5)'); if (!a.nopoint) S.pts.push([t, n]); if (a.id) S.items[a.id] = n; if (a.out) hide(n, t + a.out);
        arts.push({ n, t0: t, t1: a.out ? t + a.out : S.end }); }
      else if (a.a === 'tf') tf(S, a, t);
      else if (a.a === 'tfill') { const T = S.tf[a.id]; countUp(S, T.dots.slice(T.n, T.n + a.n), a, t, true); T.n += a.n; }
      else if (a.a === 'tcount') countUp(S, S.tf[a.id].dots.slice(a.from || 0, a.to || S.tf[a.id].n), a, t, false);
      else if (a.a === 'ring') ring(S, a, t);
      else if (a.a === 'move') move(S, a, t);
      else if (a.a === 'poly') poly(S, a, t);
      else if (a.a === 'clk') clock(S, a, t);
      else if (a.a === 'clockto') clockTo(S, a, t);
      else if (a.a === 'pie') pie(S, a, t);
      else if (a.a === 'split') pieSplit(S, a, t);
      else if (a.a === 'shade') pieShade(S, a, t);
      else if (a.a === 'bal') balance(S, a, t);
      else if (a.a === 'tilt') tilt(S, a, t);
      else if (a.a === 'blocks') blocks(S, a, t);
      else if (a.a === 'count') countUp(S, [...S.items[a.id].querySelectorAll('.one')], a, t, false);
      else if (a.a === 'art') art(S, a, t);
      else if (a.a === 'pa') partAnim(S, a, t);
      else if (a.a === 'flow') flow(S, a, t);
      else if (a.a === 'draw') drawPart(S, a, t);
      else if (a.a === 'point') { const n = S.items[a.id]; if (n) { S.pts.push([t, n, true]); anim(n, [{ transform: 'scale(1)' }, { transform: 'scale(1.12)' }, { transform: 'scale(1)' }], t + 0.35, 0.6, { fill: 'none' }); } }
    }));
    if (spec.pointer) pointer(S, sc);
  }

  // ---------- young learners' widgets (Stage 1–2): things that move while the guide talks ----------
  const posIn = (box, el) => { let x = 0, y = 0, e = el; while (e && e !== box) { x += e.offsetLeft; y += e.offsetTop; e = e.offsetParent; } return [x, y, el.offsetWidth, el.offsetHeight]; };
  function tf(S, a, t) {   // ten frame(s): 2 rows of 5 per ten; S.tf[id].dots fill in order
    const c = a.cell || 78, nf = (a.of || 10) / 10, g = div('tf', '', { left: a.x + 'px', top: a.y + 'px', width: 5 * c + 'px', height: nf * 2 * c + (nf - 1) * 24 + 'px' }); S.box.append(g); const dots = [];
    for (let f = 0; f < (a.of || 10) / 10; f++) for (let r = 0; r < 2; r++) for (let k = 0; k < 5; k++) {
      const cl = div('tfc', '', { left: k * c + 'px', top: f * (2 * c + 24) + r * c + 'px', width: c + 'px', height: c + 'px' }); g.append(cl);
      const d = div('tfd one', '', { background: a.color || RED }); cl.append(d); dots.push(d); if (dots.length > (a.n || 0)) d.style.opacity = 0;
    }
    appear(g, t, 0.5, 'scale(.9)'); S.items[a.id] = g; S.tf[a.id] = { g, dots, n: a.n || 0, c }; if (!a.nopoint) S.pts.push([t, g]);
  }
  function handBox(S, el, t) {   // where a clock hand is at time t (it turns, so its box is worked out from its angle)
    const H = el._hand, m = H.C.hist.filter(v => v[0] <= t + 0.3).pop()[1], deg = H.k === 'h' ? m / 2 : m * 6, len = H.r * (H.k === 'h' ? 0.5 : 0.8), rad = deg * Math.PI / 180;
    const [gx, gy] = posIn(S.box, H.g), x1 = gx + H.r, y1 = gy + H.r, x2 = x1 + Math.sin(rad) * len, y2 = y1 - Math.cos(rad) * len;
    const w = Math.max(28, Math.abs(x2 - x1)), h = Math.max(28, Math.abs(y2 - y1));
    return [(x1 + x2) / 2 - w / 2, (y1 + y2) / 2 - h / 2, w, h];
  }
  function ring(S, a, t) {
    let x = a.x, y = a.y, w = a.w, h = a.h;
    if (a.w != null) {} else if (a.cell) { const tr = a.cell[0] < 0 ? S.rows[a.id][0].parentNode.firstElementChild : S.rows[a.id][a.cell[0]], el = tr.children[a.cell[1]]; [x, y, w, h] = posIn(S.box, el); } else if (a.id && S.tf[a.id] && a.row != null) { const T = S.tf[a.id], [gx, gy] = posIn(S.box, T.g), f = Math.floor(a.row / 2); x = gx; y = gy + f * (2 * T.c + 24) + (a.row % 2) * T.c; w = 5 * T.c; h = T.c; }
    else if (a.id) { [x, y, w, h] = S.items[a.id]._hand ? handBox(S, S.items[a.id], t) : posIn(S.box, S.items[a.id]); const m = (S.items[a.id]._mv || []).filter(v => v[0] <= t + 0.2).pop(); if (m) { x += m[1][0]; y += m[1][1]; } }
    const p = a.pad != null ? a.pad : 10, r = div('ring', '', { left: x - p + 'px', top: y - p + 'px', width: w + 2 * p + 'px', height: h + 2 * p + 'px', borderColor: a.color || RED }); S.box.append(r);
    anim(r, [{ opacity: 0, transform: 'scale(1.25)' }, { opacity: 1, transform: 'scale(1)' }], t, 0.45, { easing: 'cubic-bezier(.3,1.6,.5,1)' }); S.pts.push([t, r, true]);
    if (a.out) hide(r, t + a.out); if (a.rid) S.items[a.rid] = r;
  }
  function move(S, a, t) {
    const n = S.items[a.id], f = n._tr || [0, 0], to = [f[0] + (a.dx || 0), f[1] + (a.dy || 0)]; n._tr = to; n._mv = (n._mv || []).concat([[t, to]]);
    anim(n, [{ translate: f[0] + 'px ' + f[1] + 'px' }, { translate: to[0] + 'px ' + to[1] + 'px' }], t, a.dur || 0.9, { fill: 'forwards', easing: 'cubic-bezier(.45,0,.3,1)' });
    if (a.rot) anim(n, [{ rotate: (n._rot || 0) + 'deg' }, { rotate: (n._rot = (n._rot || 0) + a.rot) + 'deg' }], t, a.dur || 0.9, { fill: 'forwards', easing: 'cubic-bezier(.45,0,.3,1)' });   // rolling
    if (a.fade) hide(n, t + (a.dur || 0.9) - 0.3, 0.4);
  }
  function poly(S, a, t) {   // a flat shape drawn in the scene; trace (each/seq): its sides are drawn and numbered one at a time
    const k = a.scale || 60, P = a.pts.map(([u, v]) => [a.x + u * k, a.y + v * k]), X0 = Math.min(...P.map(p => p[0])) - 8, Y0 = Math.min(...P.map(p => p[1])) - 8, BW = Math.max(...P.map(p => p[0])) - X0 + 8, BH = Math.max(...P.map(p => p[1])) - Y0 + 8;
    const box = div('', '', { position: 'absolute', left: X0 + 'px', top: Y0 + 'px', width: BW + 'px', height: BH + 'px', transformOrigin: '50% 50%' }); S.box.append(box);
    const svg = svgEl('svg', { width: BW, height: BH, viewBox: `${X0} ${Y0} ${BW} ${BH}`, style: 'position:absolute;left:0;top:0;overflow:visible' }); box.append(svg);
    const fillP = svgEl('polygon', { points: P.map(p => p.join(',')).join(' '), fill: a.fill || '#DCE8FF', stroke: 'none' }); svg.append(fillP);
    S.items[a.id] = box; const cx = P.reduce((s, p) => s + p[0], 0) / P.length, cy = P.reduce((s, p) => s + p[1], 0) / P.length;
    anim(fillP, [{ opacity: 0 }, { opacity: 1 }], t, 0.5);
    P.forEach((p, i) => {
      const q = P[(i + 1) % P.length], L = Math.hypot(q[0] - p[0], q[1] - p[1]), ln = svgEl('line', { x1: p[0], y1: p[1], x2: q[0], y2: q[1], stroke: INK, 'stroke-width': 6, 'stroke-linecap': 'round' }); svg.append(ln);
      const ti = a.seq ? t + (Array.isArray(a.seq) ? (a.seq[i] != null ? a.seq[i] : a.seq[a.seq.length - 1] + 0.5) : a.seq * i) : t;
      ln.style.strokeDasharray = L; anim(ln, [{ strokeDashoffset: L, stroke: a.seq ? RED : INK }, { strokeDashoffset: 0, stroke: a.seq ? RED : INK, offset: 0.7 }, { strokeDashoffset: 0, stroke: INK }], ti, a.seq ? 0.9 : 0.6);
      if (a.seq) {
        const mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2, d = Math.hypot(mx - cx, my - cy) || 1, lb = div('plab', String(i + 1), { left: mx + (mx - cx) / d * 34 - 18 + 'px', top: my + (my - cy) / d * 34 - 20 + 'px' }); S.box.append(lb);
        appear(lb, ti + 0.3, 0.3, 'scale(.4)'); S.pts.push([ti, lb, true]);
      }
    });
    if (!a.seq && !a.nopoint) S.pts.push([t, box]);
  }
  function clock(S, a, t) {
    const r = a.r || 150, g = div('clk', '', { left: a.x + 'px', top: a.y + 'px', width: 2 * r + 'px', height: 2 * r + 'px' }); S.box.append(g);
    let face = `<svg viewBox="0 0 ${2 * r} ${2 * r}" width="${2 * r}" height="${2 * r}"><circle cx="${r}" cy="${r}" r="${r - 4}" fill="#fff" stroke="${INK}" stroke-width="7"/>`;
    for (let i = 1; i <= 12; i++) { const an = i * Math.PI / 6; face += `<text x="${r + Math.sin(an) * r * 0.76}" y="${r - Math.cos(an) * r * 0.76 + r * 0.09}" text-anchor="middle" font-size="${r * 0.24}" font-weight="800" fill="${INK}">${i}</text>`; }
    for (let i = 0; i < 60; i++) { const an = i * Math.PI / 30, a1 = i % 5 ? 0.9 : 0.86; face += `<line x1="${r + Math.sin(an) * r * a1}" y1="${r - Math.cos(an) * r * a1}" x2="${r + Math.sin(an) * r * 0.95}" y2="${r - Math.cos(an) * r * 0.95}" stroke="${INK}" stroke-width="${i % 5 ? 2 : 4}"/>`; }
    g.innerHTML = face + '</svg>';
    const hand = (len, w, c) => { const h = div('hand', '', { left: r - w / 2 + 'px', top: r - len + 'px', width: w + 'px', height: len + 'px', background: c, transformOrigin: '50% 100%' }); g.append(h); return h; };
    const H = hand(r * 0.5, 14, INK), M = hand(r * 0.8, 8, BLUE); g.append(div('hub', '', { left: r - 11 + 'px', top: r - 11 + 'px' }));
    S.clk[a.id] = { H, M, m: (a.h % 12) * 60 + (a.m || 0), hist: [[0, (a.h % 12) * 60 + (a.m || 0)]] }; H._hand = { C: S.clk[a.id], g, r, k: 'h' }; M._hand = { C: S.clk[a.id], g, r, k: 'm' }; const set = (el, d) => { el.style.rotate = d + 'deg'; };
    set(H, S.clk[a.id].m / 2); set(M, (a.m || 0) * 6);
    appear(g, t, 0.5, 'scale(.9)'); S.items[a.id] = g; S.items[a.id + '.h'] = H; S.items[a.id + '.m'] = M; if (!a.nopoint) S.pts.push([t, g]);
  }
  function clockTo(S, a, t) {   // the hands turn forwards to the new time
    const C = S.clk[a.id]; let to = (a.h % 12) * 60 + (a.m || 0); while (to <= C.m) to += 720; if (a.back) to = (a.h % 12) * 60 + (a.m || 0);
    const d = a.dur || Math.min(4, 1 + (to - C.m) / 120);
    anim(C.M, [{ rotate: C.m * 6 + 'deg' }, { rotate: to * 6 + 'deg' }], t, d, { fill: 'forwards', easing: 'ease-in-out' });
    anim(C.H, [{ rotate: C.m / 2 + 'deg' }, { rotate: to / 2 + 'deg' }], t, d, { fill: 'forwards', easing: 'ease-in-out' }); C.m = to; C.hist.push([t + d, to]);
  }
  function pie(S, a, t) {   // a round cake/pizza cut into parts (a.parts: sizes); shade: indexes coloured in
    const r = a.r || 130, P = a.parts || [1, 1], tot = P.reduce((x, y) => x + y, 0); let ang = -Math.PI / 2; const sl = [];
    const g = div('pie', '', { left: a.x + 'px', top: a.y + 'px', width: 2 * r + 'px', height: 2 * r + 'px' }); S.box.append(g);
    P.forEach((v, i) => {
      const a0 = ang, a1 = ang + v / tot * 2 * Math.PI; ang = a1; const big = a1 - a0 > Math.PI ? 1 : 0, pt = q => `${r + Math.cos(q) * (r - 4)} ${r + Math.sin(q) * (r - 4)}`;
      const d = P.length === 1 ? `M ${r} 4 A ${r - 4} ${r - 4} 0 1 1 ${r - 0.01} 4 Z` : `M ${r} ${r} L ${pt(a0)} A ${r - 4} ${r - 4} 0 ${big} 1 ${pt(a1)} Z`;
      const w = div('slice', `<svg viewBox="0 0 ${2 * r} ${2 * r}" width="${2 * r}" height="${2 * r}"><path d="${d}" fill="${a.base || '#FFF4D6'}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/><path class="sh" d="${d}" fill="${a.color || BLUE}" stroke="${INK}" stroke-width="5" stroke-linejoin="round" opacity="${(a.shade || []).includes(i) ? 1 : 0}"/></svg>`);
      g.append(w); sl.push({ w, mid: (a0 + a1) / 2, sh: w.querySelector('.sh') });
    });
    appear(g, t, 0.5, 'scale(.9)'); S.items[a.id] = g; S.pie[a.id] = sl; if (!a.nopoint) S.pts.push([t, g]);
  }
  function pieSplit(S, a, t) { S.pie[a.id].forEach(s => { const gp = a.gap || 24; anim(s.w, [{ translate: '0 0' }, { translate: Math.cos(s.mid) * gp + 'px ' + Math.sin(s.mid) * gp + 'px' }], t, 0.7, { fill: 'forwards' }); }); }
  function pieShade(S, a, t) { (a.i || []).forEach((i, k) => { const s = S.pie[a.id][i], ti = t + (a.seq ? (Array.isArray(a.seq) ? a.seq[k] || 0 : a.seq * k) : 0); anim(s.sh, [{ opacity: 0 }, { opacity: 1 }], ti, 0.5); S.pts.push([ti, s.w, true]); }); }
  function blocks(S, a, t) {   // a block graph: column i grows block by block from t + seq[i]; S.items[id.i] is column i
    const z = a.size || 40, n = a.values.length, gap = a.gap || 40, mx = a.max || Math.max(...a.values), g = div('blk', '', { left: a.x + 'px', top: a.y + 'px', width: n * (z + gap) + 50 + 'px', height: mx * z + 50 + 'px' }); S.box.append(g);
    g.append(div('ax', '', { left: '40px', top: 0, width: '4px', height: mx * z + 'px' })); g.append(div('ax', '', { left: '40px', top: mx * z + 'px', width: n * (z + gap) + 10 + 'px', height: '4px' }));
    for (let v = 1; v <= mx; v++) g.append(div('axn', String(v), { left: 0, top: (mx - v) * z + z / 2 - 13 + 'px' }));
    appear(g, t, 0.4);
    a.values.forEach((v, i) => {
      const x = 56 + i * (z + gap), col = div('', '', { position: 'absolute', left: x + 'px', top: (mx - v) * z + 'px', width: z + 'px', height: v * z + 'px' }); g.append(col); S.items[a.id + '.' + i] = col;
      const t0 = t + (Array.isArray(a.seq) ? (a.seq[i] || 0) : (a.seq || 0.8) * i);
      for (let k = 0; k < v; k++) { const b = div('bk', '', { left: x + 'px', top: (mx - 1 - k) * z + 'px', width: z - 4 + 'px', height: z - 4 + 'px', background: (a.colors || [])[i] || BLUE }); g.append(b); anim(b, [{ opacity: 0, transform: 'translateY(-30px)' }, { opacity: 1, transform: 'none' }], t0 + k * 0.12, 0.3); }
      const lb = div('bkl', a.labels[i], { left: x - 20 + 'px', top: mx * z + 10 + 'px', width: z + 40 + 'px' }); g.append(lb); appear(lb, t0, 0.3); S.pts.push([t0, col, true]);
    });
    S.items[a.id] = g;
  }
  function balance(S, a, t) {   // a pan balance; tilt: degrees, + = the left pan goes down
    const g = div('bal', '', { left: a.x + 'px', top: a.y + 'px' }); S.box.append(g);
    g.innerHTML = `<div class="post"></div><div class="foot"></div>`; const beam = div('beam'); g.append(beam);
    const pan = (side, e) => { const p = div('pan ' + side, `<div class="str"></div><div class="dish"></div><div class="load">${e || ''}</div>`); beam.append(p); return p; };
    const L = pan('l', a.l), R = pan('r', a.r); appear(g, t, 0.5, 'scale(.9)'); S.items[a.id] = g; S.bal[a.id] = { beam, L, R, deg: 0 }; if (!a.nopoint) S.pts.push([t, g]);
  }
  function tilt(S, a, t) {
    const B = S.bal[a.id], d = -(a.deg || 0);
    [[B.beam, d], [B.L, -d], [B.R, -d]].forEach(([el, to], k) => anim(el, [{ rotate: (k ? -B.deg : B.deg) + 'deg' }, { rotate: to + 'deg' }], t, 0.9, { fill: 'forwards', easing: 'cubic-bezier(.3,1.4,.5,1)' }));
    B.deg = d; S.pts.push([t, a.down === 'r' ? B.R : B.L, true]);
  }
  // point at each item in turn as it is counted: it pops (or pops in), and with `count` gets 1, 2, 3… underneath
  function countUp(S, sps, a, t, enter) {
    sps.forEach((sp, i) => {
      const seq = a.seq || 0.6, ti = t + (Array.isArray(seq) ? (seq[i] != null ? seq[i] : seq[seq.length - 1] + 0.5 * (i - seq.length + 1)) : seq * i);
      if (enter) anim(sp, [{ opacity: 0, transform: 'scale(.3)' }, { opacity: 1, transform: 'scale(1.25)' }, { opacity: 1, transform: 'scale(1)' }], ti, 0.45);
      else anim(sp, [{ transform: 'scale(1)' }, { transform: 'scale(1.3)' }, { transform: 'scale(1)' }], ti + 0.2, 0.45, { fill: 'none' });
      S.pts.push([ti, sp, true]);
      if (a.count !== false && (a.count || !enter)) { const c = div('cnt', String(i + 1 + (a.n0 || 0))); sp.append(c); appear(c, ti + 0.15, 0.3, 'scale(.5)'); }
    });
  }
  // the guide's pointing hand: glides to each thing as it appears or is talked about (spec.pointer, primary videos)
  function pointer(S, sc) {
    const pos = el => { let x = 0, y = 0, e = el; while (e && e !== S.box) { x += e.offsetLeft; y += e.offsetTop; e = e.offsetParent; } return [x, y, el.offsetWidth, el.offsetHeight]; };
    const pts = S.pts.filter(p => p[0] < sc.end - 0.6).sort((a, b) => a[0] - b[0]).filter((p, i, A) => !i || p[0] - A[i - 1][0] > 0.25 || p[2]);
    if (!pts.length) return;
    const at = (el, t) => { let [x, y, w, h] = el._hand ? handBox(S, el, t) : pos(el); for (let e = el; e && e !== S.box; e = e.parentNode) { const m = (e._mv || []).filter(v => v[0] <= t + 0.2).pop(); if (m) { x += m[1][0]; y += m[1][1]; } } const cx = x + Math.min(w, 600) / 2; const dy = el.classList.contains('one') ? 34 : 0; return y + h + dy + 60 < 610 ? [cx - 22, y + h - 4 + dy] : [x - 66, y + h / 2 - 30, 1]; };
    const p = div('ptr', window.Art && Art.has('pointhand') ? Art.svg('pointhand', 64) : '👆'); S.box.append(p); let [x0, y0] = at(pts[0][1], pts[0][0]); Object.assign(p.style, { left: x0 + 'px', top: y0 + 'px' });
    anim(p, [{ opacity: 0 }, { opacity: 1 }], pts[0][0], 0.3);
    pts.forEach(([t, el], i) => {
      const [x, y, side] = at(el, t);
      if (i) anim(p, [{ left: x0 + 'px', top: y0 + 'px' }, { left: x + 'px', top: y + 'px' }], Math.max(t - 0.15, pts[i - 1][0] + 0.2), 0.4, { fill: 'forwards' });
      anim(p, [{ transform: side ? 'rotate(90deg)' : 'none' }, { transform: (side ? 'rotate(90deg) ' : '') + 'translateY(-10px)' }, { transform: side ? 'rotate(90deg)' : 'none' }], t + 0.25, 0.4, { fill: 'forwards' });
      x0 = x; y0 = y;
    });
  }
  function outro(spec) {
    const box = div('intro'); stage.append(box); anim(box, [{ opacity: 0 }, { opacity: 1 }], spec.outroStart, 0.5);
    const logo = div('ilogo', `<img src="${spec.logo}">`); box.append(logo); appear(logo, spec.outroStart + 0.2, 0.6, 'scale(.8)');
    const t = div('ititle', (spec.bye || 'Great work!') + '<br><span style="font-size:30px;font-weight:500">Now practice Lesson ' + spec.lessonId + ' on Camday.</span>'); box.append(t); appear(t, spec.outroStart + 0.6, 0.6);
    if (spec.toc) {   // 7–9: tick off what the video covered
      const l = div('itoc'); box.append(l);
      spec.toc.forEach((c, i) => { const r = div('', `<b>✓</b>${c}`); l.append(r); appear(r, spec.outroStart + 1.1 + i * 0.15, 0.3); });
    }
  }

  function captions(spec) {
    // primary videos carry their subtitles in the picture: one line at a time, beside the guide
    spec.caps.forEach((c, i) => {
      const n = div('capbar', c[1]); if (!spec.guide) n.style.right = '24px'; stage.append(n);
      anim(n, [{ opacity: 0 }, { opacity: 1 }], c[0], 0.15);
      hide(n, (spec.caps[i + 1] || [spec.total])[0] - 0.05, 0.1);
    });
  }

  window.buildVideo = spec => { intro(spec); spec.scenes.forEach(sc => scene(spec, sc)); header(spec); outro(spec); guide(spec); captions(spec); window.seek(0); return anims.length; };
  // is anything moving at time t? (the progress bar is the only long animation; shortcut: it then advances in half-second steps, fine at 4 px/s)
  const on = (a, t) => { const e = a.effect.getTiming(); return t * 1000 >= e.delay - 80 && t * 1000 <= a.effect.getComputedTiming().endTime + 80; };   // endTime counts every repeat
  window.busy = t => anims.some(a => !a._bg && on(a, t)) || arts.some(r => t >= r.t0 - 0.1 && t <= r.t1 + 0.1);
  window.gbusy = t => ganims.some(a => on(a, t));
  window.seek = t => { for (const a of anims.concat(ganims)) a.currentTime = t * 1000;
    for (const r of arts) for (const x of r.n.getAnimations({ subtree: true })) { if (anims.includes(x)) continue; x.pause(); x.currentTime = Math.max(0, t - r.t0) * 1000; } };
})();
