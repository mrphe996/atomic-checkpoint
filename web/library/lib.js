/* CamDay Visual Library – runtime. Loads in the library website and in the CamDay app.
   A scene is registered once (CamLib.scene({...})) with one or more versions. Each version draws an SVG from parameters and a
   timeline; every element belongs to a layer (data-layer): bg, char, obj, data, label, caption, hint, solution.
   CamLib.mount(el, 'id', version, { params, mode: 'student' | 'teacher', layers: { label: true, … }, autoplay, loop })
   returns a player { play, pause, seek(t), t, dur, setLayer(name, on), setMode(m), destroy, on(event, fn) }.
   Student mode hides the hint and solution layers and stops at the version's studentEnd (nothing after it can give the answer away). */
(function () {
  const REG = {}, ASSETS = {};
  const LAYERS = ['bg', 'char', 'obj', 'data', 'label', 'caption', 'hint', 'solution'];
  const rgb = t => t.replace(/#([0-9a-fA-F]{6})\b/g, (m, h) => `rgb(${parseInt(h.slice(0, 2), 16)},${parseInt(h.slice(2, 4), 16)},${parseInt(h.slice(4), 16)})`);   // the site theme recolours #hex
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  // house drawing style (Quy chuẩn hình ảnh): one dark outline, flat fills, rounded joins
  const INK = '#222', K = (c = INK, w = 3) => `stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
  const PAL = { ink: '#222222', sky: '#EAF4FF', paper: '#FFFDF6', blue: '#3E7BD6', red: '#E5484D', yellow: '#FFD84D', green: '#2EAD6B', orange: '#F28C28', pink: '#F49AC1', purple: '#B26BD9', brown: '#8A5A3B', grey: '#9C9C9C', leaf: '#7CC46A', water: '#7FC8F8', rust: '#B5541E' };
  const FONT = "Lexend, 'Nunito', Arial, sans-serif";
  // a text label with a white plate behind it, so it reads over any picture
  const label = (x, y, text, o = {}) => { const fs = o.size || 22, w = Math.round(String(text).length * fs * 0.56 + 18), h = fs + 14, ax = o.anchor === 'start' ? x : o.anchor === 'end' ? x - w : x - w / 2;
    return `<g ${o.id ? `id="${o.id}"` : ''} data-layer="${o.layer || 'label'}" ${o.part ? `data-part="${esc(o.part)}"` : ''}><rect x="${ax}" y="${y - h + 6}" width="${w}" height="${h}" rx="${h / 2}" fill="#fff" ${K(o.color || INK, 2.5)}/><text x="${ax + w / 2}" y="${y - 2}" text-anchor="middle" font-family="${FONT}" font-weight="700" font-size="${fs}" fill="${o.color || INK}">${esc(text)}</text></g>`; };
  const arrow = (x1, y1, x2, y2, o = {}) => { const a = Math.atan2(y2 - y1, x2 - x1), L = 14, p = (s) => [x2 - L * Math.cos(a + s), y2 - L * Math.sin(a + s)].map(v => v.toFixed(1)).join(' ');
    return `<g data-layer="${o.layer || 'label'}" ${o.id ? `id="${o.id}"` : ''}><path ${K(o.color || INK, o.w || 4)} fill="none" d="M${x1} ${y1}L${x2} ${y2}"/><path ${K(o.color || INK, o.w || 4)} fill="none" d="M${p(.45)}L${x2} ${y2}L${p(-.45)}"/></g>`; };
  const H = { K, PAL, FONT, label, arrow, esc, INK };

  /* ---------- registry ---------- */
  function scene(def) { REG[def.id] = def; def.versions.forEach(v => { v.layers = v.layers || LAYERS; }); return def; }
  const asset = (id, def) => { ASSETS[id] = def; };
  const get = id => REG[id];
  const version = (id, v) => { const d = REG[id]; if (!d) return null; return v ? d.versions.find(x => x.v === +v) : d.versions[d.versions.length - 1]; };
  const params = (V, p) => Object.assign({}, Object.fromEntries((V.params || []).map(x => [x.k, x.def])), p || {});

  /* ---------- player ---------- */
  function mount(el, id, v, opt = {}) {
    const V = version(id, v); if (!V) { el.textContent = `Scene ${id}@${v} not found`; return null; }
    const P = params(V, opt.params), dur = V.dur(P), studentEnd = V.studentEnd ? V.studentEnd(P) : dur;
    let mode = opt.mode || 'teacher', layers = Object.assign({ label: true, caption: true, hint: false, solution: false }, opt.layers || {});
    el.classList.add('camlib'); el.innerHTML = rgb(`<svg viewBox="0 0 ${V.w || 960} ${V.h || 540}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${esc(opt.label || V.alt(P))}" style="width:100%;height:auto;display:block;font-family:${FONT}">${V.draw(P, H)}</svg>`);
    const svg = el.firstChild, anims = [];
    // strip: in the app the answer must not even sit hidden in the page, so hint and solution layers are removed, not just hidden
    if (opt.strip) { svg.querySelectorAll('[data-layer="hint"],[data-layer="solution"]').forEach(n => n.remove()); mode = 'student'; }
    // timeline: [{sel, kf, at, dur, ease, loop, fill}] – keyframes on any element (CSS selector inside the scene)
    (V.timeline ? V.timeline(P, H) : []).forEach(a => svg.querySelectorAll(a.sel).forEach((n, i) => {
      if (a.origin) { n.style.transformBox = 'fill-box'; n.style.transformOrigin = a.origin; }
      const an = n.animate(a.kf, { duration: (a.dur || 0.6) * 1000, delay: ((a.at || 0) + (a.stag || 0) * i) * 1000, iterations: a.loop ? Infinity : 1, fill: a.loop ? 'none' : 'both', easing: a.ease || 'cubic-bezier(.3,.7,.3,1)', direction: a.dir || 'normal' });
      an.pause(); anims.push(an); }));
    const caps = (V.captions ? V.captions(P) : []).filter(c => !opt.strip || c[0] < studentEnd);   // [[t, text]] shown in the caption layer
    let t = 0, playing = false, last = 0, raf = 0; const subs = {};
    const emit = (e, x) => (subs[e] || []).forEach(f => f(x));
    const end = () => mode === 'student' ? studentEnd : dur;
    function apply() {
      anims.forEach(a => { a.currentTime = t * 1000; });
      LAYERS.forEach(L => { const on = L === 'hint' || L === 'solution' ? mode === 'teacher' && layers[L] !== false : layers[L] !== false;
        svg.querySelectorAll(`[data-layer="${L}"]`).forEach(n => { n.style.visibility = on ? '' : 'hidden'; }); });
      const cap = svg.querySelector('[data-cap]'); if (cap) { const c = caps.filter(c => c[0] <= t + 0.01).pop(); cap.querySelector('text').textContent = c ? c[1] : ''; cap.style.visibility = c && c[1] && layers.caption !== false ? '' : 'hidden'; }
      (V.phases || []).forEach(ph => svg.querySelectorAll(`[data-phase="${ph.id}"]`).forEach(n => n.classList.toggle('on', t >= ph.t0(P) && t < ph.t1(P))));
      emit('time', t);
    }
    function tick(now) { if (!playing) return; t = Math.min(end(), t + (now - last) / 1000); last = now; apply(); if (t >= end()) { if (opt.loop) t = 0; else { playing = false; emit('end'); emit('state', false); return; } } raf = requestAnimationFrame(tick); }
    const api = {
      id, v: V.v, params: P, get t() { return t; }, get dur() { return end(); }, get full() { return dur; }, studentEnd, get mode() { return mode; }, get playing() { return playing; },
      play() { if (t >= end()) t = 0; playing = true; last = performance.now(); raf = requestAnimationFrame(tick); emit('state', true); },
      pause() { playing = false; cancelAnimationFrame(raf); emit('state', false); },
      seek(x) { t = Math.max(0, Math.min(end(), +x)); apply(); },
      setLayer(L, on) { layers[L] = on; apply(); }, layers: () => Object.assign({}, layers),
      setMode(m) { mode = m; if (t > end()) t = end(); apply(); emit('mode', m); },
      phases: () => (V.phases || []).map(p => ({ id: p.id, label: p.label, t0: p.t0(P), t1: p.t1(P) })),
      captions: () => caps, parts: () => [...svg.querySelectorAll('[data-part]')].map(n => n.dataset.part).filter((x, i, a) => a.indexOf(x) === i),
      on(e, f) { (subs[e] = subs[e] || []).push(f); return api; }, destroy() { api.pause(); el.innerHTML = ''; }, svg };
    apply(); if (opt.autoplay) api.play();
    return api;
  }

  // usage registry: which lesson uses which scene version (library/usage.js); the app looks questions up here
  const USE = [];
  const use = list => USE.push(...list);
  const forQuestion = qid => USE.find(u => u.target && u.target.q === qid);
  window.CamLib = { scene, asset, get, version, params, mount, LAYERS, H, ASSETS, REG, USE, use, forQuestion, rgb };
})();
