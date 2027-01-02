/* Camday — question engine.
   Renders every question type, collects a response, grades it and gives
   misconception-specific feedback. Content lives in content/unit3.json. */
(function () {
  const Fig = window.AtomicFig;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const TH = window.AtomicTheme && window.AtomicTheme.name === 'oak' ? window.AtomicTheme.mapText : null;   // inline colours follow the theme
  const THS = TH ? window.AtomicTheme.style : null;                                                          // …and light / dark mode
  function el(tag, attrs, ...kids) {
    const e = document.createElement(tag);
    for (const k in (attrs || {})) {
      const v = attrs[k];
      if (v == null || v === false) continue;
      if (k === 'class') e.className = v; else if (k === 'html') e.innerHTML = TH ? TH(v) : v;
      else if (TH && k === 'style') e.setAttribute(k, THS(v));
      else if (TH && (k === 'fill' || k === 'stroke')) e.setAttribute(k, TH(v));
      else if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v === true ? '' : v);
    }
    const AI = window.AtomicIcons, cls = (attrs && attrs.class) || '';
    const iconsOk = AI && !NOICON_TAG.test(tag) && !NOICON_CLS.test(cls);
    const filled = iconsOk && (/(^|\s)(on|active|current|cur)(\s|$)/.test(cls) || attrs && ['aria-current', 'aria-selected', 'aria-pressed'].some(k => attrs[k] && attrs[k] !== 'false'));
    for (const c of kids.flat()) if (c != null && c !== false) {
      if (c.nodeType) e.append(c);
      else if (iconsOk && AI.has(String(c))) e.append(...AI.swap(String(c), filled));
      else e.append(document.createTextNode(c));
    }
    return e;
  }
  // words of the course (a question, its table, its answers) stay English on a translated page; a word of the interface inside such a box carries data-tr (app.js, trDom)
  const en = (tag, attrs, ...kids) => el(tag, { ...attrs, 'data-notr': '' }, ...kids);
  // picture emoji (question pictures, word cards) stay pictures; form controls cannot hold icons
  const NOICON_TAG = /^(option|optgroup|textarea|title|style|script|select)$/i;
  const NOICON_CLS = /(^|\s)(pe|we|qpic|sayemo|pt|ot|emo|noicon)(\s|$)/;
  // textContent with interface glyphs turned into icons
  function setTxt(node, s) { const AI = window.AtomicIcons; if (AI && AI.has(String(s))) node.replaceChildren(...AI.swap(String(s))); else node.textContent = s; }
  function rng(seedStr) { let h = 2166136261; for (const ch of seedStr) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619); } return () => { h ^= h << 13; h ^= h >>> 17; h ^= h << 5; return ((h >>> 0) % 100000) / 100000; }; }
  function shuffle(arr, seed) { const r = rng(seed), a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
  const TYPE_VI = window.GradeCore.TYPE_VI;
  const DIFF = { M: 'Medium', H: 'Hard', VH: 'Very hard' };
  const near = (a, b, tol) => Math.abs(a - b) <= Math.max(tol || 0, 1e-9 * Math.max(1, Math.abs(b)));
  const parseNum = s => { if (s == null) return null; const t = String(s).replace(/[×x,\s]/gi, m => m === ',' ? '.' : '').trim(); if (t === '') return null; const v = Number(t); return isFinite(v) ? v : null; };
  const LEN = { 'µm': 0.001, 'mm': 1, 'cm': 10 };
  // The number keypad of an iPhone has no minus, no fraction bar and no space (1 1/2). Three keys beside every number box, always all three, so they tell nothing about the answer (PHONE-MINUS-01).
  // A question that asks for standard form has a key for the power of ten too, on a computer as well (POWER-FORM-01).
  function signs(host, std) {
    const keys = window.matchMedia && matchMedia('(pointer: coarse)').matches ? [['−', '-', 'minus'], ['/', '/', 'fraction bar'], ['space', ' ', 'space']] : []; if (std) keys.push(['×10ⁿ', ' × 10^', 'times ten to the power']);
    if (!keys.length) return host;
    let at = null; host.addEventListener('focusin', e => { if (e.target.matches('input')) at = e.target; });
    const put = c => { const i = at || host.querySelector('input'); if (i.disabled) return; i.focus(); i.setRangeText(c, i.selectionStart, i.selectionEnd, 'end'); i.dispatchEvent(new Event('input')); };
    host.append(el('span', { class: 'signs' }, ...keys.map(([t, c, l]) => el('button', { class: 'mkey', type: 'button', 'aria-label': l, onmousedown: e => e.preventDefault(), onclick: () => put(c) }, t))));
    return host;
  }

  /* ---------------- grading: the one shared marker (shared/grade-core.js), same as the server ---------------- */
  const GC = window.GradeCore; const grade = GC.grade, typedOk = GC.typedOk, answerText = GC.answerText, isTick = GC.isTick;
  // a table that asks for ticks and not for crosses: a box left empty is not ticked. "Tick the solids" (solid | not solid): a row left empty is the second one (TICK-ONLY-01)
  const ticksOnly = q => q.type === 'grid' && isTick(q) && !/\bcross|✗/i.test(q.prompt), oneColumn = q => /\btick\b/i.test(q.prompt) && q.cols.length === 2 && q.rows.every(r => r.a.filter(a => a === '✓').length === 1);
  const whole = (q, r) => (!r || !ticksOnly(q) ? r : r.some(x => x.includes('✓')) ? r.map(x => (oneColumn(q) && !x.includes('✓') ? ['✗', '✓'] : x.map(v => v || '✗'))) : null);
  // an answer that is begun: what it still lacks, in the words of the marker or counted; '' for a whole one, right or wrong (PLACE-HALF-01)
  const HOW_MANY = /\b(?:[Ss]elect|[Cc]hoose) (?:the |ALL |all )?(two|three|four|five)\b|\b(TWO|THREE|FOUR|FIVE)\b/;
  const places = { label: (q, r) => Object.keys(q.spots).map(k => r[k]), match: (q, r) => q.pairs.map(p => r[p.l]), cloze: (q, r) => { const a = GC.gapsTyped(q, r); return q.blanks.map((_, i) => a[i]); },
    multi: (q, r) => { const m = HOW_MANY.exec(q.prompt); return m ? Array.from({ length: ['two', 'three', 'four', 'five'].indexOf((m[1] || m[2]).toLowerCase()) + 2 }, (_, i) => r[i]) : []; },
    table: (q, r) => q.rows.flatMap((row, i) => row.flatMap((c, j) => (c && typeof c === 'object' ? [(r[i] || {})[j]] : []))), graph: (q, r) => (q.plot || q.pts).map((_, i) => r.pts[i]).concat(q.follow ? [r.f] : []),
    grid: (q, r) => (!isTick(q) ? r.map(x => x[0]) : !ticksOnly(q) ? r.flat() : oneColumn(q) || !q.rows.every(x => x.a.includes('✓')) ? [] : r.map(x => x.find(v => v === '✓'))) };
  function unfinished(q, r) {
    const g = grade(q, whole(q, r)), said = 'This answer is not finished yet.'; if (g.ok) return ''; if (!g.answered) return g.fb[0] || said;
    if (q.type === 'expr') return /^Check how you typed it/.test(g.fb[0]) ? said : '';   // "3x+" cannot be read
    const all = places[q.type] ? places[q.type](q, r) : [], open = all.filter(v => v == null || !String(v).trim()).length; return open ? `${said} Still open: ${open} of ${all.length}.` : '';
  }

  /* ---------------- renderers ---------------- */
  // a table wider than the screen fades at its edge and says that it can be moved (TABLE-WIDE-01)
  function wide(t) {
    const w = el('div', { class: 'tablewrap' }, t), more = () => w.classList.toggle('more', w.scrollLeft + w.clientWidth < w.scrollWidth - 8);
    let said = false; new ResizeObserver(() => { more(); if (!said && w.classList.contains('more')) { said = true; w.before(el('p', { class: 'muted tabmove' }, 'Slide the table to see all of it.')); w.addEventListener('scroll', more); } }).observe(w); return w;   // measured when it is seen: a question of a set is drawn before its turn
  }
  // a box to type in grows with its words, as far as its line goes; a box for a sentence grows down (BOX-GROW-01)
  function grows(i) {
    const fit = () => { if (i.tagName === 'TEXTAREA') { i.style.height = 'auto'; i.style.height = i.scrollHeight + i.offsetHeight - i.clientHeight + 'px'; } else if (i.scrollWidth > i.clientWidth) i.style.width = i.scrollWidth + 14 + 'px'; };
    i.addEventListener('input', fit); requestAnimationFrame(fit); return i;
  }
  const longest = lists => Math.max(0, ...lists.flat().map(String).filter(a => a[0] !== '/').map(a => a.length));   // letters in the longest accepted answer; "/…/" is a pattern
  function dataTable(d) {
    const t = en('table', { class: 'grid data' }); if (d.caption) t.append(el('caption', {}, d.caption));
    const rich = c => String(c).split(/(\*\*[^*]+\*\*)/).map(p => /^\*\*.*\*\*$/.test(p) ? el('b', {}, p.slice(2, -2)) : p);   // **bold** in cells, as in lesson text
    t.append(el('tr', {}, ...d.head.map(h => el('th', {}, ...rich(h))))); d.rows.forEach(r => t.append(el('tr', {}, ...r.map(c => el('td', {}, ...rich(c))))));
    return wide(t);
  }
  function figureBox(name, opts, extra) {   // "of": things standing in a place, without words or marks to read (PIC-SIDE-01)
    const f = Fig.get(name, opts); const box = en('div', { class: name === 'scene' && opts.of ? 'fig scene' : 'fig' }); box.innerHTML = f.svg; if (extra) box.append(extra); return { box, f };
  }
  // what a question is about (text, picture, results table); in an exam it stands once above the parts that share it
  function contextBox(q) {
    const cx = el('div', { class: 'qctx' }); if (q.ctx) String(q.ctx).split('\n').forEach(t => cx.append(en('p', {}, t)));
    if (q.fig && typeof q.fig === 'object' && q.type !== 'scale') cx.append(figureBox(q.fig.kind, q.fig).box);
    if (q.data) cx.append(dataTable(q.data)); return cx;
  }
  function renderBody(q, host, ctx) {
    const seed = (ctx.seed || 's') + q.id; let resp = ctx.resp != null ? JSON.parse(JSON.stringify(ctx.resp)) : null;
    let pairFx = null; const changed = () => { ctx.onChange && ctx.onChange(resp); if (pairFx) pairFx(); };
    // practice only: a click when a pair (label on a diagram, match) is put right, a longer one for the last pair
    const pairSound = n => { let had = n(); return () => { const now = n(), all = now === pairAll(); if (now > had && window.Sfx) Sfx.play(all ? 'ghep-xong' : 'ghep'); had = now; }; };
    let pairAll = () => 0;
    const api = { get: () => resp, lock() { host.classList.add('locked'); host.querySelectorAll('input,select,textarea,button.opt,button.chip,button.mv,button.cell,button.mleft,button.mchip,button.mkey,button.mktog,.numrow button').forEach(x => x.disabled = true); host.querySelectorAll('.mqf').forEach(x => { x.setAttribute('aria-readonly', 'true'); x.classList.remove('on'); x.removeAttribute('tabindex'); }); host.querySelectorAll('.pcard .pt[hidden]').forEach(x => { x.hidden = false; x.parentNode.setAttribute('aria-label', x.textContent); }); } };
    const W = el('div', { class: 'qbody' }); host.append(W);
    // shared context of a multi-part question (investigation text, diagram, results table) – shown above the question
    if (q.ctx || q.data) {
      const cx = contextBox(q), h = host.querySelector('.qp') || (host.parentNode && host.parentNode.querySelector(':scope > .qp')); if (h) h.before(cx); else W.append(cx);
    } else if (q.fig && typeof q.fig === 'object' && q.type !== 'scale') { W.append(figureBox(q.fig.kind, q.fig).box); }
    else if (window.CamLib && CamLib.forQuestion(q.id)) { const u = CamLib.forQuestion(q.id), b = el('div', { class: 'fig camscene' }); W.append(b); CamLib.mount(b, u.scene, u.v, { params: u.params, strip: true, autoplay: true }); }   // a picture from the Visual Library
    if (q.pic) W.append(el('div', { class: 'qpic', 'aria-hidden': 'true' }, artPic(q.pic)));   // every kind of question: the word questions of ESL Stages 3–5 had a drawing that was never shown
    switch (q.type) {
      case 'mcq': case 'multi': {
        const letters = q.options.every(o => /^[A-Z]$/.test(o.t)), multi = q.type === 'multi';
        const order = GradeCore.optOrder(q, seed);   // P, Q, R stand in the order of the picture (LETTER-ORDER-02)
        if (multi) resp = resp || [];
        // picture questions (Primary): a big picture above, and picture cards to tap when every option has one
        const pics = q.options.every(o => o.e), own = ctx.live && letters;   // own: the answers are letters of the picture (P, Q, R), so no A, B, C stands beside them (TWO-LETTERS-01)
        const hid = /^(read|listen|hear)$/.test((q.tap || {}).part);   // English Stages 1–2: the name comes under a picture when the question is closed (PIC-NAME-01)
        const list = el('div', { class: 'opts' + (pics ? ' pics n' + q.options.length : ''), role: multi ? 'group' : 'radiogroup' });
        order.forEach((oi, k) => {
          const b = pics ? el('button', { class: 'opt pcard', type: 'button', 'aria-pressed': 'false', 'data-oi': oi, 'aria-label': hid ? `picture ${k + 1}` : q.options[oi].t },
            artPic(q.options[oi].e), el('span', { class: 'pt', hidden: hid }, q.options[oi].t))
            : el('button', { class: 'opt', type: 'button', 'aria-pressed': 'false', 'data-oi': oi },
            el('span', { class: 'key' }, own ? q.options[oi].t : String.fromCharCode(65 + k)), own || q.options[oi].t === String.fromCharCode(65 + k) ? null : el('span', { class: 'ot' }, q.options[oi].t));   // "A" for a picture called A is said once
          const sync = () => { const on = multi ? resp.includes(oi) : resp === oi; b.classList.toggle('sel', on); b.setAttribute('aria-pressed', on); };
          b.onclick = () => { if (multi) { resp = resp.includes(oi) ? resp.filter(x => x !== oi) : resp.concat(oi); } else resp = oi; list.querySelectorAll('.opt').forEach(x => x._sync()); changed(); };
          b._sync = sync; sync(); list.append(b);
        });
        if (multi) W.append(el('p', { class: 'muted' }, 'Select all the correct answers.'));
        W.append(list); api.markOpts = (g) => list.querySelectorAll('.opt').forEach(b => { const o = q.options[+b.dataset.oi]; if (o.ok) b.classList.add('right'); else if (b.classList.contains('sel')) b.classList.add('wrong'); });
        break;
      }
      case 'num': case 'scale': {
        resp = resp || { v: '', u: '' };
        if (q.type === 'scale') {
          const zoomBtn = el('button', { class: 'btn small', type: 'button' }, '🔍 Zoom in on the scale');
          const { box, f } = figureBox(q.fig.kind, q.fig);
          const zoom = el('div', { class: 'zoom', hidden: true }); zoom.innerHTML = f.svg.replace('viewBox="0 0 480 320"', `viewBox="${f.zoom}"`);
          zoomBtn.onclick = () => { zoom.hidden = !zoom.hidden; setTxt(zoomBtn, zoom.hidden ? '🔍 Zoom in on the scale' : 'Zoom out'); };
          W.append(el('div', { class: 'scalewrap' }, box, el('div', {}, zoomBtn, zoom)));
        }
        const inp = el('input', { type: 'text', inputmode: 'decimal', class: 'numin', 'aria-label': 'Value', value: resp.v, placeholder: 'value' });
        // fractions and powers typed in a number box are shown typeset underneath (3/4, 1 1/2, 2^3)
        const npv = el('span', { class: 'mathprev numprev', 'aria-live': 'polite' });
        const nshow = () => { const v = String(inp.value || '').trim(); const t = window.AtomicMath && /[\/^√]/.test(v) ? AtomicMath.tex(v.replace(/^(\d+) (\d+)\/(\d+)$/, '$1 $2/$3')) : null; if (t) AtomicMath.render(t, npv); else npv.textContent = ''; };
        inp.oninput = () => { resp.v = inp.value; changed(); nshow(); };
        const row = signs(el('div', { class: 'numrow' }, inp), GC.numForm(q) === 'standard');
        const units = q.unit === '×' ? [] : shuffle(q.units, seed + 'u').filter(Boolean);   // units: [""] is a pure number: no menu with an empty line (UNIT-EMPTY-01)
        if (units.length && GC.oneUnit(q)) row[/^[$€£]$/.test(q.unit) ? 'prepend' : 'append'](en('span', { class: 'unitlbl' }, q.unit));   // a list with names of one unit only ("min", "minutes"): nothing to choose (UNIT-GIVEN-01)
        else if (units.length) {
          const sel = el('select', { 'aria-label': 'Unit of measurement' }, el('option', { value: '' }, '– unit –'), ...units.map(u => en('option', { value: u }, u)));
          sel.value = resp.u || ''; sel.onchange = () => { resp.u = sel.value; changed(); }; row.append(sel);
        } else if (q.unit === '×' && !q.bare) row.append(el('span', { class: 'unit' }, '× (no unit)'));
        W.append(row, npv); nshow(); break;
      }
      case 'label': {
        resp = resp || {}; const keys = Object.keys(q.spots); const labels = shuffle(Object.values(q.spots), seed);
        if (ctx.live) { pairAll = () => keys.length; pairFx = pairSound(() => keys.filter(k => resp[k] === q.spots[k]).length); }
        const { box, f } = figureBox(q.fig, {}); let picked = null;
        const svg = box.querySelector('svg'); const NS = 'http://www.w3.org/2000/svg';
        const pool = el('div', { class: 'chips', role: 'listbox', 'aria-label': 'Labels' });
        const selects = {};
        const redraw = () => {
          svg.querySelectorAll('.spot').forEach(g => { const k = g.dataset.k; const t = g.querySelector('text.lab'), half = String(resp[k] || '').length * 4 + 6; t.textContent = resp[k] || ''; t.setAttribute('x', Math.max(half, Math.min((svg.viewBox.baseVal.width || 480) - half, f.a[k][0]))); g.classList.toggle('filled', !!resp[k]); });   // a long label stays inside the picture (LABEL-EDGE-01)
          pool.querySelectorAll('.chip').forEach(c => { c.classList.toggle('used', Object.values(resp).includes(c.dataset.l)); c.classList.toggle('picked', picked === c.dataset.l); });
          keys.forEach(k => selects[k].value = resp[k] || '');
        };
        const place = (k, l) => { for (const kk in resp) if (resp[kk] === l) delete resp[kk]; if (l) resp[k] = l; else delete resp[k]; picked = null; redraw(); changed(); };
        keys.forEach((k, i) => {
          const [x, y] = f.a[k]; const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'spot'); g.dataset.k = k; g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button'); g.setAttribute('aria-label', 'Position ' + (i + 1));
          const lx = x < 240 ? 8 : 472, anchor = x < 240 ? 'start' : 'end';
          g.innerHTML = `<line x1="${x}" y1="${y}" x2="${x < 240 ? x - 6 : x + 6}" y2="${y}" stroke="#0B2545" stroke-width="1.5"/><circle cx="${x}" cy="${y}" r="13" class="dot"/><text x="${x}" y="${y + 5}" text-anchor="middle" class="num">${i + 1}</text><text x="${x}" y="${y + (y > 260 ? -18 : 30)}" text-anchor="middle" class="lab"></text>`;
          const act = () => { if (picked) place(k, picked); else if (resp[k]) place(k, null); };
          g.addEventListener('click', act); g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); act(); } });
          g.addEventListener('dragover', e => e.preventDefault()); g.addEventListener('drop', e => { e.preventDefault(); place(k, e.dataTransfer.getData('text/plain')); });
          svg.append(g);
          selects[k] = el('select', { 'aria-label': 'Label for position ' + (i + 1) }, el('option', { value: '' }, '—'), ...labels.map(l => en('option', { value: l }, l)));
          selects[k].onchange = () => place(k, selects[k].value);
        });
        labels.forEach(l => { const c = en('button', { class: 'chip', type: 'button', draggable: 'true', 'data-l': l }, l); c.onclick = () => { picked = picked === l ? null : l; redraw(); }; c.ondragstart = e => e.dataTransfer.setData('text/plain', l); pool.append(c); });
        W.append(el('p', { class: 'muted' }, 'Tap a label, then tap a number on the diagram (or drag and drop, or choose from the lists below).'), pool, box,
          el('div', { class: 'selgrid' }, ...keys.map((k, i) => el('label', {}, el('b', {}, (i + 1) + '. '), selects[k]))));
        const lk = api.lock; api.lock = () => { lk(); svg.querySelectorAll('.spot').forEach(g => { const c = g.cloneNode(true); ['tabindex', 'role', 'aria-label'].forEach(a => c.removeAttribute(a)); c.style.pointerEvents = 'none'; g.replaceWith(c); }); };   // a copy hears no tap, key or drop: an answer that is done stays, also where the picture stands outside the card (CALM-LOCK-FIG-01)
        api.markSpots = () => svg.querySelectorAll('.spot').forEach(g => g.classList.add(resp[g.dataset.k] === q.spots[g.dataset.k] ? 'ok' : 'bad'));
        redraw(); break;
      }
      case 'order': {
        if (!resp) { const fit = a => a.filter((x, k) => x === q.items[k]).length; let s = shuffle(q.items, seed); for (let t = 1; t < 40 && fit(s) > Math.floor(q.items.length / 3); t++) s = shuffle(q.items, seed + '#' + t); if (fit(s) > Math.floor(q.items.length / 3)) s = q.items.slice(1).concat(q.items[0]); resp = s; }   // start well away from the right order
        const ol = el('ol', { class: 'order' });
        // in an exam the page does not know the key, so the first order can be the right one: a tap says so (ORDER-KEEP-01)
        const keep = ctx.onChange && !ctx.live && !ctx.resp ? el('button', { type: 'button', class: 'btn small keepord', onclick: () => moved() }, 'Keep this order') : null, moved = () => { if (keep) keep.remove(); changed(); };
        const draw = () => { ol.innerHTML = ''; resp.forEach((it, i) => ol.append(el('li', {}, en('span', {}, it),
          el('span', { class: 'mvs' }, el('button', { class: 'mv', type: 'button', 'aria-label': 'Up', disabled: i === 0, onclick: () => { [resp[i - 1], resp[i]] = [resp[i], resp[i - 1]]; draw(); at(i - 1, 0); moved(); } }, '▲'),
            el('button', { class: 'mv', type: 'button', 'aria-label': 'Down', disabled: i === resp.length - 1, onclick: () => { [resp[i + 1], resp[i]] = [resp[i], resp[i + 1]]; draw(); at(i + 1, 1); moved(); } }, '▼'))))); };
        const at = (i, k) => { const b = ol.children[i].querySelectorAll('.mv'); (b[k].disabled ? b[1 - k] : b[k]).focus({ preventScroll: true }); };   // the keys stay on the line that moved
        draw(); W.append(ol, keep || ''); break;
      }
      case 'match': {
        // Unit Test papers reach the browser without their keys: they carry lefts / rights instead of pairs
        resp = resp || {}; const lefts = q.pairs ? q.pairs.map(p => ({ l: p.l })) : (q.lefts || []).map(l => ({ l })); const rights = q.pairs ? shuffle(q.pairs.map(p => p.r), seed) : (q.rights || []).slice();
        if (ctx.live && q.pairs) { pairAll = () => q.pairs.length; pairFx = pairSound(() => q.pairs.filter(p => resp[p.l] === p.r).length); }
        const tb = el('div', { class: 'match' });
        // two ways to match: choose from the list, or tap a left item and then its partner below (easier on a phone)
        let pick = null; const rows = []; const mark = () => rows.forEach(x => { x.b.classList.toggle('on', x.l === pick); x.b.setAttribute('aria-pressed', String(x.l === pick)); });
        lefts.forEach(p => { const s = en('select', { 'aria-label': p.l }, el('option', { value: '', 'data-tr': '' }, '— choose —'), ...rights.map(r => el('option', { value: r }, r))); s.value = resp[p.l] || ''; s.onchange = () => { resp[p.l] = s.value; changed(); };
          const b = en('button', { type: 'button', class: 'mleft', 'aria-pressed': 'false', onclick: () => { pick = pick === p.l ? null : p.l; mark(); } }, p.l); rows.push({ l: p.l, b, s }); tb.append(el('div', { class: 'mrow' }, b, s)); });
        const chips = el('div', { class: 'mchips', 'aria-label': 'Tap an item on the left, then its match here' }, ...rights.map(r => en('button', { type: 'button', class: 'mchip', onclick: () => {
          const R = rows.find(x => x.l === pick) || rows.find(x => !x.s.value); if (!R) return; R.s.value = r; resp[R.l] = r; pick = null; mark(); changed(); } }, r)));
        W.append(tb, el('p', { class: 'muted mhint' }, 'Tap an item on the left, then tap its match – or choose from the list.'), chips); break;
      }
      case 'short': {
        const line = /\b((whole|full|one|second) (sentence|question)|type the (sentence|question))\b/i.test(q.prompt), tall = ctx.live && (line || longest([q.accept || []]) > 30);   // tall: Practice, a sentence that does not fit on one line of a phone
        const inp = el(tall ? 'textarea' : 'input', { type: tall ? null : 'text', rows: tall ? 1 : null, class: 'shortin' + (line || tall ? ' line' : ''), 'aria-label': 'Your answer', autocomplete: 'off', spellcheck: 'false', placeholder: 'Type your answer' }); inp.value = resp || '';
        if (tall) { grows(inp); inp.addEventListener('keydown', e => { if (e.key === 'Enter') e.preventDefault(); }); }
        if (q.width) inp.style.maxWidth = q.width + 'ch';
        inp.oninput = () => { resp = tall ? inp.value.replace(/\s*\n\s*/g, ' ') : inp.value; changed(); }; W.append(el('div', { class: 'shortrow' }, inp)); break;
      }
      case 'steps': {   // show your working: one step per line (maths box when available), then the answer and an optional reason
        resp = resp || { w: [''], v: '' }; if (!Array.isArray(resp.w) || !resp.w.length) resp.w = [''];
        const list = el('ol', { class: 'stepl' });
        const line = i => { if (window.AtomicMath && window.katex) return (AtomicMath.field || AtomicMath.input)({ value: resp.w[i] || '', vars: q.vars || 'x', onInput: v => { resp.w[i] = v; changed(); } }).el;
          const inp = el('input', { type: 'text', class: 'shortin mathin', 'aria-label': `Working, line ${i + 1}`, autocomplete: 'off', spellcheck: 'false', value: resp.w[i] || '', placeholder: i ? '' : 'e.g. 180 − 48 − 67 = 65' });
          inp.oninput = () => { resp.w[i] = inp.value; changed(); }; return inp; };
        // a working line that reaches a value of one of the methods is a right step: a tick and a short sound when the learner leaves the line (never while typing)
        const GC = window.GradeCore, goal = ctx.live ? [].concat(...(q.methods || [])) : [], okLine = t => { if (!GC || !goal.length || !String(t || '').trim()) return false;
          const vals = []; String(t).split('=').forEach(side => { const f = GC.exprFn(side.replace(/[°%]/g, '')); if (f) { const x = f({}); if (isFinite(x)) vals.push(x); } }); return vals.some(x => goal.some(y => GC.near(x, y, q.tol))); };
        const heard = new Set(), mark = (li, i) => { const ok = okLine(resp.w[i]); li.classList.toggle('stepok', ok); li.title = ok ? 'This step is right' : '';
          if (ok && !heard.has(resp.w[i])) { heard.add(resp.w[i]); window.Sfx && Sfx.play('buoc-giai'); } };
        const draw = () => { list.innerHTML = ''; resp.w.forEach((_, i) => { const li = el('li', {}, line(i)); li.addEventListener('focusout', () => setTimeout(() => mark(li, i), 0)); if (okLine(resp.w[i])) { li.classList.add('stepok'); heard.add(resp.w[i]); } list.append(li); }); };
        const more = el('button', { class: 'btn small stepadd', type: 'button', onclick: () => { if (resp.w.length >= 8) return; resp.w.push(''); draw(); changed(); } }, '+ Add a line');
        const fin = el('input', { type: 'text', inputmode: 'decimal', class: 'numin stepfin', 'aria-label': 'Your final answer', value: resp.v || '', placeholder: 'answer' });
        fin.oninput = () => { resp.v = fin.value; changed(); };
        let why = null;
        if (q.why) { why = el('select', { class: 'stepwhy', 'aria-label': q.why.prompt || 'Reason' }, el('option', { value: '' }, '– choose –'), ...q.why.options.map((t, i) => el('option', { value: String(i) }, t)));
          why.value = resp.why != null ? String(resp.why) : ''; why.onchange = () => { resp.why = why.value === '' ? undefined : Number(why.value); changed(); }; }
        draw();
        W.append(el('div', { class: 'stepsbox' }, el('b', { class: 'stepsh' }, 'Show your working'), el('small', { class: 'muted' }, 'One step on each line: the calculation or equation you use. You may solve it your own way.'), list, more,
          why ? el('label', { class: 'stepr' }, (q.why.prompt ? en : el)('b', {}, (q.why.prompt || 'Reason') + ': '), why) : null,
          signs(el('label', { class: 'stepr' }, el('b', {}, 'Answer: '), fin, q.unit ? en('span', { class: 'unitlbl' }, q.unit) : null))));
        const lk = api.lock; api.lock = () => { lk(); more.remove(); };
        break;
      }
      case 'expr': {
        // maths answer box: typed answer + live typeset preview + on-screen keypad (web/mathtype.js)
        if (window.AtomicMath && window.katex) {
          const mx = (AtomicMath.field || AtomicMath.input)({ value: resp || '', vars: q.vars || 'x', lhs: q.lhs, onInput: v => { resp = v; changed(); } });
          W.append(mx.el, el('small', { class: 'muted notex' }, 'Type straight into the box: / makes a fraction, ^ makes a power, the arrow keys move between the boxes. Letters next to each other multiply (3xy).'));
          break;
        }
        const inp = el('input', { type: 'text', class: 'shortin mathin', 'aria-label': 'Your answer', autocomplete: 'off', spellcheck: 'false', placeholder: 'e.g. 3x^2 + 2x − 5', value: resp || '' });
        inp.oninput = () => { resp = inp.value; changed(); };
        W.append(el('div', { class: 'shortrow' }, q.lhs ? en('b', { class: 'lhs' }, q.lhs + ' =') : null, inp)); break;
      }
      case 'cloze': {
        resp = Array.isArray(resp) ? resp : []; const p = el('p', { class: 'cloze' }); const n = q.blanks ? q.blanks.length : q.n;
        const most = ctx.live && q.blanks ? longest(q.blanks) : 0;   // Practice: every gap as wide as the longest answer, so the width tells nothing about one of them
        String(q.text).split(/(\{\d+\})/).forEach(part => { const m = part.match(/^\{(\d+)\}$/);
          if (!m) { if (part) p.append(en('span', {}, part)); return; }
          const i = +m[1]; const inp = grows(el('input', { type: 'text', class: 'gap', style: most > 9 ? `width:${(most * .62 + 1.6).toFixed(1)}em` : null, 'aria-label': 'Gap ' + (i + 1), autocomplete: 'off', spellcheck: 'false', value: resp[i] || '' }));
          inp.oninput = () => { resp[i] = inp.value; for (let k = 0; k < n; k++) if (resp[k] == null) resp[k] = ''; changed(); }; p.append(inp); });
        W.append(p); break;
      }
      case 'explain': {
        const ta = el('textarea', { rows: 5, 'aria-label': 'Your answer', placeholder: 'Write your answer in English (full sentences, use because / so).' }); ta.value = resp || '';
        ta.oninput = () => { resp = ta.value; changed(); }; W.append(ta); break;
      }
      case 'para': {
        const ask = q.minWords && /(\d+)(?: ?(?:–|-|to) ?\d+)? words/.exec(q.prompt), [sMin, sMax] = q.sentences || [1], wMin = Math.max(q.minWords || 0, ask ? +ask[1] : 0), how = !q.sentences || /sentence/i.test(q.prompt) ? '' : sMin + (sMax && sMax !== sMin ? '–' + sMax : '');   // a task that says how many sentences needs no second number. wMin: the words the task asks for; the marker is content with fewer (WORDS-ASKED-01)
        const ta = el('textarea', { rows: wMin > 60 ? 14 : 8, class: 'para', 'aria-label': 'Your answer', placeholder: `Write in English${how ? `: ${how} full sentence${(sMax || sMin) > 1 ? 's' : ''}` : ''}${wMin ? `${how ? ',' : ':'} at least ${wMin} words` : ''}.` });
        ta.value = typeof resp === 'string' ? resp : '';
        const cnt = el('p', { class: 'pcount muted', 'aria-live': 'polite' });
        const upd = () => { const st = GC.paraStats(ta.value); const ok = st.sentences >= sMin && st.words >= wMin; cnt.className = 'pcount ' + (ok ? 'ok' : 'muted');
          cnt.textContent = `${st.words} word${st.words === 1 ? '' : 's'}${wMin ? ' / ' + wMin : ''} · ${st.sentences} sentence${st.sentences === 1 ? '' : 's'}${how ? ' / ' + how : ''}`; };
        ta.oninput = () => { resp = ta.value; upd(); changed(); };
        W.append(ta, cnt); upd();
        if (q.frame) { const fr = el('p', { class: 'pframe', hidden: true }, el('b', {}, 'Writing frame: '), en('span', {}, q.frame));
          W.append(el('button', { class: 'btn small ghost', type: 'button', onclick: e => { fr.hidden = !fr.hidden; e.target.textContent = fr.hidden ? 'Show a writing frame' : 'Hide the writing frame'; } }, 'Show a writing frame'), fr); }
        break;
      }
      case 'grid': {
        const tick = isTick(q); resp = resp || q.rows.map(() => tick ? q.cols.map(() => '') : ['']);
        const only = (ctx.live || ctx.marks) && ticksOnly(q); if (only) api.get = () => whole(q, resp);   // marks: a page that marks by itself (whole, unfinished) and tells nothing on the way, the quiz of the sign-up
        const t = en('table', { class: 'grid' }); t.append(el('tr', {}, el('th', {}, ''), ...(tick ? q.cols.map(c => el('th', {}, c)) : [el('th', { 'data-tr': '' }, 'Choose')])));
        q.rows.forEach((row, ri) => {
          const tr = el('tr', {}, el('th', { scope: 'row' }, row.l));
          if (tick) q.cols.forEach((c, ci) => { const b = el('button', { class: 'cell', type: 'button', 'aria-label': `${row.l} – ${c}` }, resp[ri][ci] || '·'); b.onclick = () => { const v = resp[ri][ci]; resp[ri][ci] = v === '✓' ? (only ? '' : '✗') : v === '' || only ? '✓' : ''; b.textContent = resp[ri][ci] || '·'; changed(); }; tr.append(el('td', {}, b)); });
          else { const s = el('select', { 'aria-label': row.l }, el('option', { value: '' }, '—'), ...q.cols.map(c => el('option', { value: c }, c))); s.value = resp[ri][0] || ''; s.onchange = () => { resp[ri] = [s.value]; changed(); }; tr.append(el('td', {}, s)); }
          t.append(tr);
        });
        if (tick) W.append(el('p', { class: 'muted' }, only ? 'Tap a box to tick it. Tap it again to take the tick away.' : 'Tap a cell to change it: · → ✓ (present) → ✗ (absent).'));
        W.append(wide(t)); break;
      }
      case 'table': {
        resp = resp || {}; const t = en('table', { class: 'grid' }); t.append(el('tr', {}, ...q.head.map(h => el('th', {}, h))));
        q.rows.forEach((row, ri) => t.append(el('tr', {}, ...row.map((c, ci) => { if (c && typeof c === 'object') { const i = el('input', { type: 'text', inputmode: typeof c.ans === 'number' ? 'decimal' : 'text', class: 'cellin', 'aria-label': `${q.head[ci]} row ${ri + 1}`, value: (resp[ri] || {})[ci] || '' }); if (ctx.live) grows(i); i.oninput = () => { (resp[ri] = resp[ri] || {})[ci] = i.value; changed(); }; return el('td', {}, i); } return el('td', {}, c); }))));
        W.append(signs(wide(t))); break;
      }
      case 'graph': {
        resp = resp || { pts: [], f: null };
        if (q.table_rows) { const t = en('table', { class: 'grid small' }); t.append(el('tr', {}, el('th', {}, q.x.label), el('th', {}, q.y.label))); q.table_rows.forEach(r => t.append(el('tr', {}, el('td', {}, r[0]), el('td', {}, r[1])))); W.append(t); }
        const X0 = 60, Y0 = 280, Wd = 400, Ht = 250, nx = (q.x.max - q.x.min) / q.x.step, ny = (q.y.max - q.y.min) / q.y.step;
        const px = v => X0 + (v - q.x.min) / (q.x.max - q.x.min) * Wd, py = v => Y0 - (v - q.y.min) / (q.y.max - q.y.min) * Ht;
        const box = el('div', { class: 'fig graph' }); const NS = 'http://www.w3.org/2000/svg';
        const small = innerWidth <= 640, fs = small ? 19 : 12;   // on a phone the drawing is about 290 px wide: 19 of its units are 11 px (PHONE-GRID-01)
        const lx = GC.tickEvery(Wd / nx, [q.x.min, q.x.max], fs), ly = GC.tickEvery(Ht / ny, [], fs, true);
        let g = ''; for (let i = 0; i <= nx; i++) { const v = +(q.x.min + i * q.x.step).toFixed(6); g += `<line x1="${px(v)}" y1="${Y0}" x2="${px(v)}" y2="${Y0 - Ht}" class="gl"/>` + (i % lx ? '' : `<text x="${px(v)}" y="${Y0 + (small ? 23 : 18)}" text-anchor="middle" class="tk">${v}</text>`); }
        for (let j = 0; j <= ny; j++) { const v = +(q.y.min + j * q.y.step).toFixed(6); g += `<line x1="${X0}" y1="${py(v)}" x2="${X0 + Wd}" y2="${py(v)}" class="gl"/>` + (j % ly ? '' : `<text x="${X0 - 8}" y="${py(v) + fs / 3}" text-anchor="end" class="tk">${v}</text>`); }
        const yName = small ? `<text x="4" y="15" class="al">${esc(q.y.label)}</text>` : `<text transform="translate(16 ${Y0 - Ht / 2}) rotate(-90)" text-anchor="middle" class="al">${esc(q.y.label)}</text>`;
        box.innerHTML = `<svg viewBox="0 0 480 ${small ? 340 : 330}" xmlns="${NS}">${g}<line x1="${X0}" y1="${Y0}" x2="${X0 + Wd}" y2="${Y0}" class="ax"/><line x1="${X0}" y1="${Y0}" x2="${X0}" y2="${Y0 - Ht}" class="ax"/><text x="${X0 + Wd / 2}" y="${Y0 + (small ? 48 : 42)}" text-anchor="middle" class="al">${esc(q.x.label)}</text>${yName}<g class="plotted"></g><g class="hit"></g></svg>`;
        const svg = box.querySelector('svg'), plotted = svg.querySelector('.plotted'), hit = svg.querySelector('.hit');
        // a value between the lines: the point goes to the nearest crossing, and two buttons move it from there. A finger cannot tap a line that is not drawn, nor one of a hundred (GRAPH-FINE-01)
        const move = GC.between(q).map((d, k) => d || ([Wd / nx, Ht / ny][k] < 18 ? [q.x, q.y][k].step : 0)), bar = move.some(Boolean) ? el('div', { class: 'ptmove', role: 'group', 'aria-label': 'Move the last point' }) : null; let last = resp.pts[resp.pts.length - 1] || null;
        // the plotted point a tap on this crossing means: the nearest one within half a square, so a point that was moved halfway between two crossings goes away from either of them (GRAPH-REMOVE-TIE-01)
        const at = (...c) => { const d = p => Math.max(...[q.x, q.y].map((a, k) => Math.abs(p[k] - c[k]) / a.step)); return resp.pts.reduce((b, p, i) => (d(p) < 0.5001 && (b < 0 || d(p) < d(resp.pts[b])) ? i : b), -1); };
        const shift = (k, d) => { const a = [q.x, q.y][k], v = +(last[k] + d).toFixed(6), to = last.slice(); to[k] = v; if (v < a.min || v > a.max || resp.pts.some(p => p !== last && p.join(',') === to.join(','))) return; last[k] = v; draw(); changed(); };
        const moves = () => { if (!bar) return; bar.replaceChildren(el('span', {}, last ? `Last point: (${last.join(', ')})` : 'A value between the lines: tap the nearest crossing, then move the point.'),
          ...(last ? move.flatMap((d, k) => (d ? [-1, 1].map(s => el('button', { type: 'button', class: 'btn small ghost', 'data-move': 'xy'[k] + (s < 0 ? '-' : '+'), 'data-step': d, onclick: () => shift(k, s * d) }, `${'xy'[k]} ${s < 0 ? '−' : '+'} ${d}`)) : [])) : [])); };
        const draw = () => { moves(); plotted.innerHTML = resp.pts.map(p => `<circle cx="${px(p[0])}" cy="${py(p[1])}" r="7" class="pt${bar && p === last ? ' last' : ''}"/>`).join('') + (resp.pts.length > 1 ? `<polyline points="${resp.pts.slice().sort((a, b) => a[0] - b[0]).map(p => px(p[0]) + ',' + py(p[1])).join(' ')}" class="pl"/>` : ''); };
        const fineY = q.fineGrid && Ht / ny < 18;
        for (let i = 0; i <= nx; i++) for (let j = 0; j <= ny; j++) {
          const xv = +(q.x.min + i * q.x.step).toFixed(6), yv = +(q.y.min + j * q.y.step).toFixed(6);
          // Closely spaced readings must each have a distinct hit area, including the top and bottom rows.
          const c = document.createElementNS(NS, fineY ? 'ellipse' : 'circle'); c.setAttribute('cx', px(xv)); c.setAttribute('cy', py(yv));
          if (fineY) { c.setAttribute('rx', 9); c.setAttribute('ry', Ht / (2 * ny)); } else c.setAttribute('r', small ? Math.max(9, Math.min(Wd / nx, Ht / ny) / 2) : 9);
          c.setAttribute('class', 'hitc'); c.setAttribute('data-p', xv + ',' + yv);
          c.addEventListener('click', () => { const i2 = at(xv, yv); if (i2 >= 0) { resp.pts.splice(i2, 1); last = resp.pts[resp.pts.length - 1] || null; } else resp.pts.push(last = [xv, yv]); draw(); changed(); });
          hit.append(c);
        }
        // keyboard alternative
        const kx = el('input', { type: 'text', inputmode: 'decimal', class: 'numin s', 'aria-label': 'x' }), ky = el('input', { type: 'text', inputmode: 'decimal', class: 'numin s', 'aria-label': 'y' });
        const add = el('button', { class: 'btn small', type: 'button', onclick: () => { const a = parseNum(kx.value), b = parseNum(ky.value); if (a == null || b == null) return; const k = a + ',' + b; if (!resp.pts.some(p => p.join(',') === k)) resp.pts.push(last = [a, b]); draw(); changed(); kx.value = ky.value = ''; } }, 'Add point');
        const clr = el('button', { class: 'btn small ghost', type: 'button', onclick: () => { resp.pts = []; last = null; draw(); changed(); } }, 'Clear all');
        const typed = signs(el('div', { class: 'numrow' }, el('span', {}, 'Or type: x ='), kx, el('span', {}, 'y ='), ky, add, clr)); W.append(box, bar || '', typed);
        draw(); const lk = api.lock; api.lock = () => { lk(); [hit, bar, typed].forEach(x => x && x.remove()); };   // done: no crossing to tap and nothing to type any more (CALM-LOCK-FIG-01)
        if (q.follow) {
          const f = q.follow, fl = el('div', { class: 'opts' }); W.append(el('p', { class: 'qp' }, f.prompt), fl);
          shuffle(f.options.map((_, i) => i), seed + 'f').forEach((oi, k) => { const b = el('button', { class: 'opt', type: 'button', 'data-oi': oi }, el('span', { class: 'key' }, String.fromCharCode(65 + k)), el('span', {}, f.options[oi].t)); b.onclick = () => { resp.f = oi; fl.querySelectorAll('.opt').forEach(x => x.classList.toggle('sel', +x.dataset.oi === oi)); changed(); }; if (resp.f === oi) b.classList.add('sel'); fl.append(b); });
        }
        break;
      }
      case 'sim': {
        resp = resp || { pred: null, trials: [], concl: null }; let cur = 10;
        const view = el('div', { class: 'scope' }); const setView = () => { view.innerHTML = Fig.F.scopeView(cur); objBtns.forEach(b => b.classList.toggle('sel', +b.dataset.o === cur)); setTxt(mag, `Eyepiece ×10 · Objective ×${cur} → Total magnification ×${10 * cur}`); };
        const steps = el('ol', { class: 'simsteps' });
        const predOpts = [['more', 'More cells across the field of view'], ['fewer', 'Fewer cells across the field of view'], ['same', 'The same number of cells']];
        const pred = el('div', { class: 'opts' }, ...predOpts.map(([v, t]) => { const b = el('button', { class: 'opt' + (resp.pred === v ? ' sel' : ''), type: 'button' }, el('span', {}, t)); b.onclick = () => { resp.pred = v; pred.querySelectorAll('.opt').forEach(x => x.classList.remove('sel')); b.classList.add('sel'); changed(); }; return b; }));
        const objBtns = [4, 10, 40].map(o => el('button', { class: 'btn small', type: 'button', 'data-o': o, onclick: () => { cur = o; setView(); } }, '×' + o));
        const mag = el('p', { class: 'muted' });
        const cnt = el('input', { type: 'text', inputmode: 'decimal', class: 'numin s', 'aria-label': 'Number of cells' });
        const rec = el('table', { class: 'grid small' });
        const drawRec = () => { rec.innerHTML = '<tr><th>Trial</th><th>Total magnification</th><th>Cells on the red line</th></tr>' + resp.trials.map((t, i) => `<tr><td>${i + 1}</td><td>×${10 * t.obj}</td><td>${esc(t.count)}</td></tr>`).join(''); };
        const recBtn = el('button', { class: 'btn small', type: 'button', onclick: () => { if (parseNum(cnt.value) == null) { cnt.focus(); return; } resp.trials.push({ obj: cur, count: cnt.value }); cnt.value = ''; drawRec(); changed(); } }, 'Record result');
        const redo = el('button', { class: 'btn small ghost', type: 'button', onclick: () => { resp.trials = []; drawRec(); changed(); } }, 'Start again');
        const conc = el('div', { class: 'opts' }, ...[['fewer', 'Higher magnification → cells look bigger → FEWER cells fit across the field of view.'], ['more', 'Higher magnification → MORE cells fit across the field of view.'], ['same', 'Magnification does not change what we see.']].map(([v, t]) => { const b = el('button', { class: 'opt' + (resp.concl === v ? ' sel' : ''), type: 'button' }, el('span', {}, t)); b.onclick = () => { resp.concl = v; conc.querySelectorAll('.opt').forEach(x => x.classList.remove('sel')); b.classList.add('sel'); changed(); }; return b; }));   // one box for the words: its arrows are drawings, and each piece between them was a column of its own
        steps.append(
          el('li', {}, el('b', {}, 'Predict: '), 'If you change from a low-power to a high-power objective lens, what will you see?', pred),
          el('li', {}, el('b', {}, 'Change ONE variable: '), 'choose the objective lens (keep the ×10 eyepiece and the onion epidermis slide the same).', el('div', { class: 'btnrow' }, ...objBtns), mag, view),
          el('li', {}, el('b', {}, 'Observe & record: '), 'count the cells sitting on the red line (estimate and round).', el('div', { class: 'numrow' }, cnt, recBtn, redo), wide(rec)),
          el('li', {}, el('b', {}, 'Conclude: '), 'Compare at least 2 trials.', conc));
        W.append(steps); setView(); drawRec(); break;
      }
    }
    return api;
  }

  /* Practice controller: tries, hints, guided reasoning and a twin after two wrong tries. */
  const KIND = { mcq: '☝️ Choose one', multi: '☑️ Choose all that are right', num: '🔢 Work it out', scale: '📏 Read the scale', label: '🏷️ Label the diagram', order: '↕️ Put in order', match: '🔗 Match up',
    explain: '✍️ Explain', grid: '🗂️ Sort into the table', table: '📊 Complete the table', graph: '📈 Plot the graph', sim: '🔬 Experiment', short: '⌨️ Type the answer', cloze: '🧩 Fill the gaps', expr: '🧮 Type the expression', say: '🎤 Say it', para: '📝 Write a paragraph' };
  // an explanation in sentences, without the notes of its marker: "(M1)", "Any 3 points.", "1 mark each." (MARK-NOTE-01). It is not cut after "e.g." and "No.", nor inside a quotation or a bracket (STEP-CUT-01)
  const NOTE = /^(?:Any \d points?(?:, one of them[a-z ]*| with reasons)?|(?:Mark scheme: )?1 mark (?:each|per|for each)\b[a-z ]*(?:, (?:any \d|\d needed from \d))?|Mark: 1 for each point)\.$/;
  const goesOn = p => /\b(?:e\.g|i\.e)\.$|^\W*(?:\w|\d+|yes|no)\.$/i.test(p) || [['“', '”'], ['(', ')']].some(([a, b]) => p.split(a).length > p.split(b).length) || p.split('"').length % 2 === 0 || /(?:^|[\s(])['‘][^'’]*$/.test(p);
  const sentences = t => String(t || '').trim().replace(/\s*\((?:[MAB]\d|\d marks?)\)/g, '').replace(/([.!?])\s+(?=[A-Z0-9(“"'])/g, '$1\u0001').split('\u0001').filter(x => x && !NOTE.test(x)).map(x => x.replace(/^[MAB]1: *(.)/, (m, a) => a.toUpperCase()))
    .reduce((l, x) => { const p = l.length - 1; if (p >= 0 && goesOn(l[p])) l[p] += ' ' + x; else l.push(x); return l; }, []);
  // the steps as the page numbers them: where the author wrote "Step 1:", each of those is one step without a second number, and what stands before the first is no step (STEP-TWICE-01)
  const CAP = /^(?!(?:cos|sin|tan)\b)(?:[a-z]{3,}(?=\W|$)|(?:a[ns]?|so|i[nfst]|at|no|to|on|by|we|he|o[fr]|be|do|go|up)(?=[,:.]| [a-zA-Z0-9‘“"(]))/;   // a word gets a capital, a letter that stands for a number does not
  function numbered(text) {
    const l = sentences(text), at = p => /^Step \d+[:,.] /.test(p), lead = [], own = []; if (!l.some(at)) return [lead, l];
    l.forEach(p => (at(p) ? own.push(p.replace(/^Step \d+[:,.] /, '')) : own.length ? own.push((own.pop() + ' ' + p).trim()) : lead.push(p)));
    return [lead, own.map(p => p.replace(CAP, w => w[0].toUpperCase() + w.slice(1)))];
  }
  // a worked solution shown as numbered steps when it has more than one sentence
  function steps(text) {
    const parts = sentences(text), [lead, own] = numbered(text); if (!parts.length) return null;
    if (own.length < 2 || own.length > 8) return en('p', { class: 'reason' }, parts.join(' '));
    const list = en('ol', { class: 'steps' }, ...own.map(p => el('li', {}, el('div', { class: 'stx' }, p))));   // one box per step: maths typeset inside it stays in the text
    return lead.length ? el('div', {}, en('p', { class: 'reason' }, lead.join(' ')), list) : list;
  }
  // the pictures a recording talks about (listen.pics / a part's pic): drawn scenes in photo frames, each with a short caption
  function picStrip(P) {
    if (!P || !P.length) return null;
    return el('div', { class: 'lpics n' + P.length, role: 'group', 'aria-label': 'Pictures' }, ...P.map(p => el('figure', { class: 'lpic' }, Object.assign(artPic(p.e, true), { className: 'lpe' + (/^@/.test(p.e) ? ' drawn' : '') }), en('figcaption', {}, p.t))));
  }
  // a listening panel (practice, tests, listen-and-repeat): the headphones, what the recording is about, the pictures it talks about, a big play button,
  // a slow button and a sound wave that moves while it plays; after a first try the words can be shown as a conversation
  const pic = (n, size) => (window.CamEmoji && CamEmoji.el(n, size || 34)) || document.createTextNode('');
  function listenDeck(o) {
    const root = el('section', { class: 'lstn', 'aria-label': 'Listening' });
    const btnL = (n, t) => [pic(n, 30), el('span', {}, t)];
    const on = (v, wait) => { root.classList.toggle('on', v); root.classList.toggle('wait', !!wait); pb.replaceChildren(...btnL(v ? wait ? 'hourglass' : 'sympause' : 'play', v ? wait ? 'Loading…' : o.allow ? 'Stop' : 'Pause' : (o.label || 'Listen'))); pb.setAttribute('aria-pressed', String(v)); if (!v) time.textContent = ''; };
    const fmt = x => Math.floor(x / 60) + ':' + String(Math.floor(x % 60)).padStart(2, '0');
    const time = el('span', { class: 'lstn-time', 'aria-hidden': 'true' });
    const stopAll = () => { if (window.Primary) Primary[o.allow ? 'stop' : 'pause'](); else if ('speechSynthesis' in window) speechSynthesis.cancel(); on(false); };   // allow: the exam room counts its plays, a recording stopped there begins again
    const sorry = el('div', { role: 'status' });   // a recording that does not start (no network, not signed in): the panel says why
    // the panel says that it loads until the first sound is there (SOUND-WAIT-01); a recording that never comes is given up in Primary.play
    const go = rate => { if (root.classList.contains('on')) return stopAll(); if (o.allow && !o.allow()) return; on(true, !!o.key); sorry.replaceChildren();
      Promise.resolve(o.play(rate)).then(r => { if (r === 'spoken-end' || r === false) on(false); if (r === false) sorry.replaceChildren(window.Primary.missed(o.key)); }); };
    const pb = el('button', { type: 'button', class: 'lstn-play listen', onclick: () => go(1) }, ...btnL('play', o.label || 'Listen'));
    const slow = o.noSlow ? null : el('button', { type: 'button', class: 'lstn-slow', onclick: () => go(o.slowRate || 0.75) }, ...btnL('tortoise', 'Slowly'));
    const wave = el('div', { class: 'lstn-wave', 'aria-hidden': 'true' }, ...Array.from({ length: 18 }, (_, i) => el('i', { style: `animation-delay:${(i * 0.07).toFixed(2)}s;height:${[30, 55, 80, 45, 95, 60, 35, 70, 100, 50, 75, 40, 90, 55, 30, 65, 85, 45][i]}%` })));
    if (o.key) {   // the book recording: follow its playing state
      const h = e => { const d = e.detail; if (d.key !== o.key) { if (d.state === 'play') on(false); return; } if (d.state === 'play') on(true); else if (d.state === 'end') on(false); else if (d.d) time.textContent = fmt(d.t) + ' / ' + fmt(d.d); };
      document.addEventListener('cam-audio', h); new MutationObserver((_, ob) => { if (!root.isConnected) { document.removeEventListener('cam-audio', h); ob.disconnect(); } }).observe(document.body, { childList: true, subtree: true });
    }
    const head = el('div', { class: 'lstn-top' }, el('span', { class: 'lstn-art' }, pic('headphones', 72)),
      el('div', { class: 'lstn-meta' }, el('span', { class: 'lstn-k' }, 'Listening', ...(o.part ? [' · ' + o.part] : o.title ? [' · ', en('span', {}, o.title)] : [])), o.set ? el('p', {}, o.set) : null,
        el('ol', { class: 'lstn-steps' }, ...[['eyes', o.pics && o.pics.length ? 'Look at the pictures' : 'Read the question'], ['headphones', 'Listen'], ['pencil', 'Answer']].map(([n, t]) => el('li', {}, pic(n, 22), t)))));
    root.append(head);
    if (o.pics && o.pics.length) root.append(el('p', { class: 'lstn-cap' }, 'In the recording'), picStrip(o.pics));
    const deckRow = el('div', { class: 'lstn-deck audiobar', role: 'group', 'aria-label': 'Listen' }, pb, slow, wave, time);
    root.append(deckRow, sorry);
    if (o.extra) deckRow.append(...[].concat(o.extra).filter(Boolean));
    if (o.note) root.append(el('p', { class: 'lstn-note' }, o.note));
    const words = en('div', { class: 'lstn-words listenwords', hidden: true }); root.words = words;
    if (o.lines && o.lines.length) {   // the words, as a conversation (only after a first try)
      const who = [...new Set(o.lines.map(x => x[0]))], face = ['girl', 'boy', 'adult', 'teacher'], TYPE = { girl: 'girl', boy: 'boy', woman: 'mother', man: 'father', grandma: 'grandma', grandpa: 'grandpa', guide: 'microphone' };   // a line may say who speaks: [name, words, type]
      words.append(...o.lines.map(([w, t, k]) => el('div', { class: 'lstn-b s' + (who.indexOf(w) % 2) }, el('span', { class: 'lstn-who' }, pic(TYPE[k] || face[who.indexOf(w) % face.length], 40), el('b', {}, w)), el('p', {}, t))));
      const show = el('button', { type: 'button', class: 'lstn-show', onclick: () => { if (o.canShow && !o.canShow()) { show.replaceChildren(...btnL('book', 'Answer first, then read the words')); return; } words.hidden = !words.hidden; show.replaceChildren(...btnL('book', words.hidden ? 'Show the words' : 'Hide the words')); } }, ...btnL('book', 'Show the words'));
      deckRow.append(show);
    }
    root.append(words);
    root.setPlaying = on;
    return root;
  }
  function fbHead(kind, title, sub) { return el('div', { class: 'fbh' }, el('span', { class: 'fbi ' + kind, 'aria-hidden': 'true' }, { ok: '✓', bad: '✗', guide: '💡', warn: '!' }[kind] || '•'), el('div', {}, el('b', {}, title), sub ? el('small', {}, sub) : null)); }
  // the placeholder of a wrong choice that has no explanation of its own (NO-METHOD-01); in a choice of several it still says which one is wrong
  const VAGUE = /Not quite – (?:work through the method again|look again at the key idea)\./, which = t => t.replace(new RegExp(`^(✗ “.*”) – ${VAGUE.source}`), '$1 is not right.');
  function practice(q, host, o) {
    if (window.Sfx && !o.nested) Sfx.cancel();   // a new question: a sound still waiting from the last one is dropped
    // o: {rec, save(rec), seed, onDone(rec), film: a pause question, its part of the film can be watched again}
    const rec = o.rec || {}; rec.tries = rec.tries || 0;
    const mine = (q.listen && q.listen.audio) || q.audio;   // a new question card silences another question's recording
    if (!o.nested && window.Primary && (!mine || Primary.current() !== mine)) Primary.stop();
    host.innerHTML = '';
    if (q.type === 'say' && window.Primary) return window.Primary.say(q, host, o, rec);
    if (q.type === 'repeat') return repeat(q, host, o, rec);
    // card header: which question, how hard, what kind of answer, what it is worth (question codes only for staff)
    const lvName = o.level || DIFF[q.diff] || q.diff, lvKey = o.levelKey || ('d-' + q.diff), XP = o.xp || [12, 7];   // right first time, right on the second try (a pause question: 10, 5; TestRules.xpOfState)
    const head = o.nested ? el('div', { class: 'qhead2 nested' }, el('span', { class: 'qkind' }, KIND[q.type] || q.tag || TYPE_VI[q.type] || q.type))
      : el('div', { class: 'qhead2' },
        el('div', { class: 'qnum' }, el('span', { class: 'qn' }, o.num ? String(o.num) : '?'), el('span', {}, el('b', {}, o.num ? `Question ${o.num}` : 'Question'), o.of ? el('small', {}, ` of ${o.of}`) : null)),
        el('div', { class: 'qchips' }, el('span', { class: 'qpill ' + lvKey }, el('i', { 'aria-hidden': 'true', style: 'background:' + ({ 'lv-req': '#1F9D5C', 'lv-prac': '#D9B500', 'd-M': '#D9B500', 'lv-adv': '#D64545', 'd-H': '#D64545', 'lv-ext': '#1C2A3A', 'd-VH': '#1C2A3A' }[lvKey] || '#8A94A6') }), lvName), el('span', { class: 'qkind' }, KIND[q.type] || q.tag || TYPE_VI[q.type] || q.type),
          q.adv ? el('span', { class: 'qkind adv' }, '⭐ Advanced') : null,
          rec.done || o.free ? null : el('span', { class: 'qxp', title: 'XP for a right answer: full XP first time, less after a second try' }, `+${XP[rec.tries ? 1 : 0]} XP`),
          QE.showIds ? el('code', { class: 'qid' }, q.id + ' · ' + q.obj) : null));
    host.append(head, el('p', { class: 'qp' }, q.prompt.replace(/^\* Advanced\.\s*/, '')));
    // Stages 1–2: children who cannot read well yet can hear the question and the answers
    if (document.body.classList.contains('tiny') && ('speechSynthesis' in window)) host.append(el('button', { type: 'button', class: 'btn small ghost readq', 'aria-label': 'Read the question to me',
      onclick: () => QE.speak([q.prompt.replace(/^\* Advanced\.\s*/, '')].concat(q.type === 'mcq' || q.type === 'multi' ? (q.options || []).map(x => x.t) : []).join('. ')) }, '🔊 Read to me'));
    if (q.audio && window.Primary) host.append(window.Primary.audioBar(q.audio, q.slow));
    // listening questions (q.listen): the browser speaks the lines, each speaker with a different pitch; the words appear only after a first try
    // shortcut: browser voices (speechSynthesis), quality depends on the device; upgrade to recorded audio files when they exist
    if (q.listen && (q.listen.audio || 'speechSynthesis' in window)) {   // a recording needs no voice on the device
      const L = q.listen, who = [...new Set(L.lines.map(x => x[0]))];
      const say = rate => { if (L.audio && window.Primary) return window.Primary.play(L.audio, rate > 0.9 ? 1 : 0.8); speechSynthesis.cancel();
        return new Promise(res => L.lines.forEach(([w, t], i) => { const u = new SpeechSynthesisUtterance(t); u.lang = 'en-GB'; u.rate = rate; u.pitch = 0.8 + 0.45 * (who.indexOf(w) % 3); if (i === L.lines.length - 1) u.onend = u.onerror = () => res('spoken-end'); speechSynthesis.speak(u); })); };
      host.append(listenDeck({ key: L.audio, title: L.title, set: L.set && en('span', {}, L.set), pics: L.pics, lines: L.lines, play: r => say(r > 0.9 ? 0.95 : 0.7), canShow: () => rec.done || rec.tries }));
    }
    // reflection (q.reflect): the learner's own earlier wrong answer comes back to be fixed before they write what they will check next time
    if (q.reflect && !o.nested) {
      const w = QE.lastWrong && QE.lastWrong(); const box = el('div', { class: 'twin' }); host.append(box);
      if (!w) box.append(el('p', { class: 'muted' }, 'You have no wrong typed answers left in this unit – great! Think of a mistake you often make instead.'));
      else { const said = Array.isArray(w.said) ? w.said.filter(Boolean).join(' / ') : String(w.said || '');
        box.append(el('p', {}, el('b', {}, 'Earlier you wrote: '), '“' + said + '”'), el('p', { class: 'muted' }, 'Fix it first:'));
        const fx = el('div'); box.append(fx); rec.fix = rec.fix || {}; practice(Object.assign({}, w.q, { id: w.q.id + '-fix' }), fx, { rec: rec.fix, seed: o.seed, nested: true, save: () => o.save && o.save(rec), onDone: () => o.save && o.save(rec) }); }
    }
    if (q.src && q.src.url) host.append(el('p', { class: 'src' }, 'Source: ', el('a', { href: q.src.url, target: '_blank', rel: 'noopener', 'data-notr': '' }, q.src.name)));
    const body = el('div'); host.append(body);
    const api = renderBody(q, body, { seed: o.seed, resp: rec.resp, live: true, onChange: r => { rec.resp = r; if (!rec.done && o.save) o.save(rec); } });   // an answer not yet checked is kept too, so leaving and coming back finds it   // live: practice, so right steps may be shown (never in tests)
    // a long reading text stands open the first time; under the next questions about it, it is closed (one press opens it)
    const cx = host.querySelector('.qctx'); if (cx && q.ctx && q.ctx.length > 600 && !q.data && !q.fig && !o.nested) { if (practice.text === q.ctx) cx.replaceWith(el('details', { class: 'qctx' }, el('summary', {}, 'Read the text again'), ...cx.childNodes)); practice.text = q.ctx; }
    const fb = el('div', { class: 'fb', 'aria-live': 'polite' }); const add = (...k) => fb.append(...k.filter(x => x != null && x !== false)); const actions = el('div', { class: 'btnrow' });
    const checkBtn = el('button', { class: 'btn primary shine', type: 'button' }, 'Check answer');
    let hintShown = false; const hintBox = el('div', { class: 'hintbox', hidden: true });
    // ESL grammar questions: Help also offers the grammar part of the lesson video (set by the app: QE.grammarHelp)
    const gHelp = window.QE && window.QE.grammarHelp ? window.QE.grammarHelp(q) : null;
    const gBtn = () => gHelp && el('button', { class: 'btn small ghost grhelp', type: 'button', onclick: () => gHelp.open() }, `▶ Watch the grammar: ${gHelp.name}`);
    // no hint of its own: the steps (Maths) or key points (Science) of the lesson it belongs to (set by the app: QE.lessonHelp)
    const LH = !q.hint && !gHelp && !o.nested && window.QE && window.QE.lessonHelp ? window.QE.lessonHelp(q) : null;
    const lhBox = () => LH && el('div', { class: 'lhelp' }, el('b', {}, LH.t), en('ol', {}, ...LH.steps.map(t => el('li', {}, t))));
    const hintBtn = (q.hint || gHelp || LH) && !rec.done ? el('button', { class: 'btn ghost hintbtn', type: 'button', onclick: () => { hintShown = true; rec.hinted = true; hintBox.hidden = false; hintBox.replaceChildren(...[el('b', {}, '💡 Hint'), q.hint ? en('p', {}, q.hint) : null, gBtn(), lhBox()].filter(Boolean)); hintBtn.remove(); hintBox.scrollIntoView({ block: 'nearest' }); } }, q.hint ? '💡 Hint' : '💡 Help me') : null;   // replaceChildren writes a null as the word "null" (HINT-NULL-01)
    actions.className = 'btnrow qacts'; actions.append(checkBtn); if (hintBtn) actions.append(hintBtn);
    // a photo of handwritten working, read by the server (1-year plan): calculations and written working only
    const camBtn = QE.working && QE.working.can() && /^(steps|num|expr|table|short|explain|scale|graph)$/.test(q.type) && !o.nested ? workingButton(q, host) : null;
    if (camBtn) actions.append(camBtn);
    const whyBox = el('div', { class: 'twin whybox', hidden: true }); host.append(hintBox, whyBox, actions, fb); if (camBtn) host.append(...camBtn.extra);
    // the reason typed is not one the marker knows: it is not counted as a try, the learner chooses the reason instead (q.follow, REASON-STEP-01); follow.first is asked too when the main point is not clear
    let picks = null; const full = (l, o) => l.t.replace(/…$/, '') + o.t;   // "The pressure is greater because …" and "the water is deeper."
    // the answer that was just marked wrong, typed or chosen; after "Watch again" or a reload it is known from the record (DOUBLE-CHECK-01)
    // … and whatever was pressed first: options ticked, points plotted, labels placed
    const same = v => JSON.stringify(Array.isArray(v) ? (q.type === 'multi' ? [...v].sort() : v) : v && v.pts ? [v.pts.map(String).sort(), v.f] : v && typeof v === 'object' ? Object.entries(v).sort() : typeof v === 'string' ? v.trim() : v);
    let lastBad = rec.tries === 1 && rec.firstWrong != null ? same(rec.firstWrong) : null; const given = () => picks ? JSON.stringify(picks.map(x => x.api.get())) : same(api.get());
    function askWhy(sure, kept) {
      const F = q.follow, L = F.first && !sure ? [F.first, ...F.lines] : F.lines; api.lock(); whyBox.hidden = false; const lead = en('b', { tabindex: '-1' }, (L === F.lines ? F : F.first).ask); whyBox.append(lead);
      picks = L.map((l, i) => { const p = { id: `${q.id}-why${i}`, type: 'mcq', prompt: l.t || F.ask, options: l.options, fixed: l === F.first }, box = en('div', { role: 'group', 'aria-label': l.t || F.ask }), k = kept ? l.options.findIndex(o => full(l, o) === kept[i]) : -1;
        whyBox.append(...(l.t ? [el('p', { class: 'qp' }, l.t)] : []), box); return { l, p, api: renderBody(p, box, { seed: o.seed, resp: k < 0 ? null : k, live: true, onChange() { } }) }; });
      fb.className = 'fb'; fb.innerHTML = ''; if (hintBtn) hintBtn.remove(); checkBtn.textContent = 'Check my reason'; if (kept) return; o.save && o.save(rec); lead.focus({ preventScroll: true }); whyBox.scrollIntoView({ block: 'nearest' });   // a screen reader hears what is asked now
    }
    const points = right => q.says ? right : (q.rubric || []).map(() => right.every(Boolean));   // one sentence stands for all the points of a typed explanation
    const whyMark = () => { const m = picks.map(x => grade(x.p, x.api.get())); return m.every(x => x.answered) ? { ok: m.every(x => x.ok), answered: true, fb: m.filter(x => !x.ok).flatMap(x => x.fb), hits: points(m.map(x => x.ok)) } : { answered: false, fb: [picks.length > 1 ? 'Choose one answer in each part.' : 'Choose a reason first.'] }; };
    const shut = () => { api.lock(); (picks || []).forEach(x => { x.api.lock(); x.api.markOpts(); }); };
    const finish = (msg) => { shut(); checkBtn.remove(); o.save(rec); o.onDone && o.onDone(rec, msg); };
    // Maths and Science: a small spelling slip is still right, and the learner sees how the word is written (SPELL-SHOW-01)
    const spelt = () => { if (/^e\d+u/.test(String(q.id || '')) || q.strict || !/^(short|cloze)$/.test(q.type)) return [];
      return (q.type === 'cloze' ? q.blanks.map((b, i) => [(rec.resp || [])[i], b]) : [[rec.resp, q.accept]]).map(([v, list]) => { v = String(v || '').trim();
        if (!/[a-z]{4}/i.test(v) || window.GradeCore.typedOk(v, list, true)) return null;
        return (list || []).map(String).find(a => a[0] !== '/' && !/\d/.test(a) && window.GradeCore.typedOk(v, [a])) || null; }).filter(Boolean); };
    // what the marker says of an answer: its own sentences are the interface, an explanation written in the question stays English
    const says = t => (t !== 'Correct.' && !VAGUE.test(t) && JSON.stringify(q).includes(JSON.stringify(t)) ? en : el)('p', {}, t);
    function showSolved(g) {
      fb.className = 'fb ok'; fb.innerHTML = '';
      add(fbHead('ok', rec.tries === 1 ? 'Spot on!' : 'Correct (attempt ' + rec.tries + ')', o.free ? null : document.body.classList.contains('plain') ? (rec.tries === 1 ? 'Right first time' : 'Right after a hint') : rec.tries === 1 ? 'Right first time · full XP' : 'Right on the second try · half XP'), g.answered !== false && g.fb.length && (q.type === 'mcq' || q.type === 'steps') ? says(g.fb[0]) : null,
        g.ok && spelt().length ? el('p', { class: 'spelt' }, 'Look at the spelling: ', en('b', {}, spelt().join(', '))) : null,
        q.reason ? el('div', { class: 'why' }, el('b', {}, 'Why it works'), steps(q.reason)) : null,
        (q.type === 'explain' || q.type === 'para') ? rubricView(q, g) : null);
      api.markOpts && api.markOpts(); api.markSpots && api.markSpots();
    }
    if (rec.done) { const g = grade(q, rec.resp), w = chose(rec); if (w) fb.before(w); if (w && q.follow) g.hits = points(q.follow.lines.map((l, i) => l.options.some(o => o.ok && full(l, o) === rec.why[i]))); if (rec.ok) showSolved(g); else showReveal(g, true); api.lock(); checkBtn.remove(); return; }
    function showReveal(g, quiet) {
      fb.className = 'fb guide'; fb.innerHTML = '';
      const said = quiet || !g ? [] : (g.fb || []).map(which).filter(t => !VAGUE.test(t));
      if (said.length) add(el('div', { class: 'miscon' }, el('b', {}, '✗ Why that answer is not right'), ...said.slice(0, 3).map(says)));
      add(fbHead('guide', 'Let\'s reason it through step by step', q.twin ? 'Read each step, then try the similar question' : 'Read each step, then go on'), !q.reason && LH ? lhBox() : q.reason || q.hint ? steps(q.reason || q.hint) : el('p', { class: 'reason' }, 'Re-read the question, underline the key words and rule out the wrong answers.'),
        el('div', { class: 'ansline' }, el('b', {}, 'Answer: '), en('span', {}, answerText(q))), (q.type === 'explain' || q.type === 'para') ? rubricView(q, g) : null);
      api.markOpts && api.markOpts(); api.markSpots && api.markSpots();
      if (quiet) return;
      if (q.twin) {
        const tw = el('div', { class: 'twin' }); add(el('p', { class: 'muted' }, 'Now try a similar question to make sure you\'ve got it:'), tw);
        const twRec = rec.twin || {}; rec.twin = twRec;
        practice(q.twin, tw, { rec: twRec, seed: o.seed, save: () => o.save(rec), onDone: () => { rec.done = true; o.save(rec); o.onDone && o.onDone(rec); }, nested: true });
      } else {
        const goOn = el('button', { class: 'btn', type: 'button', onclick: () => { goOn.remove(); rec.done = true; o.save(rec); o.onDone && o.onDone(rec); } }, 'I understand – continue');   // once only: each click used to run onDone again
        add(goOn);
      }
    }
    checkBtn.onclick = async () => {
      let g = picks ? whyMark() : grade(q, api.get());
      // the same wrong answer checked again does not use up the second try (an answer that a repaired marker takes now does count)
      if (!g.ok && !g.ask && q.type !== 'say' && given() === lastBad) { if (!fb.firstChild) fb.className = 'fb warn'; if (!fb.querySelector('.same')) add(el('p', { class: 'same' }, el('b', {}, 'Change your answer first, then press Check again.'))); return; }
      if ((q.says || q.type === 'explain' && q.follow) && g.answered && rec.typed == null) rec.typed = api.get();   // the first answer in the learner's own words stays in the record, whatever is typed or chosen later
      if (g.ask) { rec.resp = api.get(); askWhy(g.sure); return; }
      // paragraph answers: the server marks them against the mark scheme with AI (live site); keywords otherwise
      // explain: only an answer of a sentence or more that the keywords did not credit goes to the AI; the server's own key words are no second opinion (SERVER-WORDS-01)
      const aiWorth = picks || q.says ? false : q.type === 'para' ? g.answered !== false && !g.short : q.type === 'explain' && !g.ok && String(api.get() || '').trim().split(/\s+/).length >= 6;
      if (aiWorth && QE.aiMark) {
        checkBtn.disabled = true; const t0 = checkBtn.textContent; checkBtn.textContent = 'Marking…';
        try { const r = await QE.aiMark(q, api.get()); if (r && Array.isArray(r.hits) && (q.type === 'para' || r.via === 'ai')) g = Object.assign({}, g, r, { answered: true }); } catch (e) { /* keyword mark stands */ }
        checkBtn.disabled = false; checkBtn.textContent = t0;
      }
      if (!g.answered) { fb.className = 'fb warn'; fb.textContent = g.fb[0] || 'Please answer first.'; return; }
      if (q.hint) g.fb = g.fb.filter(t => t !== q.hint);   // the marker says the hint when it knows no reason of its own: the hint stands below, once (HINT-TWICE-01)
      rec.tries++; rec.resp = api.get(); if (picks) rec.why = picks.map(x => full(x.l, x.l.options[x.api.get()]));
      o.onCheck && o.onCheck(g, rec);
      const fx = k => window.Sfx && Sfx.play(k);
      if (g.ok) { rec.ok = true; rec.done = true; rec.score = rec.tries === 1 ? 1 : rec.tries === 2 ? 0.5 : 0; fx(rec.wrong ? 'sua-dung' : 'dung'); showSolved(g); finish(); return; }
      if (g.trap && g.trap.fig) { const fx = host.querySelector('.qbody > .fig'); if (fx) fx.innerHTML = Fig.get(g.trap.fig.kind, g.trap.fig).svg; }   // show the angle (or part) the learner actually found
      rec.wrong = (rec.wrong || 0) + 1; rec.everWrong = true; if (rec.firstWrong == null) rec.firstWrong = JSON.parse(JSON.stringify(api.get())); fx('sai');
      if (rec.tries >= 2) { rec.score = 0; checkBtn.remove(); shut(); showReveal(g); o.save(rec); return; }
      fb.className = 'fb bad'; fb.innerHTML = '';
      add(fbHead('bad', g.detail ? `Not all correct yet (${g.detail})` : 'Not quite', 'One more try – change your answer, then check again'), ...g.fb.slice(0, 4).map(which).map(t => says(!VAGUE.test(t) || q.hint || LH ? t : o.film ? 'Watch this part again, then choose another answer.' : 'Read the question again, then choose another answer.')), q.hint && !hintShown ? el('p', { class: 'hint' }, '👉 Hint: ', en('span', {}, q.hint)) : null, !hintShown ? gBtn() : null, !hintShown ? lhBox() : null);
      if (head.querySelector('.qxp')) head.querySelector('.qxp').textContent = `+${XP[1]} XP`;
      checkBtn.textContent = 'Check again'; lastBad = given(); o.save(rec);
    };
    if (rec.why && q.follow) { askWhy(grade(q, rec.resp).sure, rec.why); if (rec.tries === 1) lastBad = given(); }   // left in the middle of the reason step: it goes on there
    return rec;
  }
  /* Listen and repeat (q.segs): for each part hear the model and say it; each word is checked, and with nine in ten right (web/say.js, SAY-90-01) the question opens that shows you understood.
     Speaking (rec.spoke: 'ok', or 'typed' where nobody could listen; 'rec' and 'said' are older) and understanding (rec.comp, the marks) are kept apart. */
  function repeat(q, host, o, rec) {
    const S = q.segs; rec.spoke = rec.spoke || []; rec.comp = rec.comp || []; rec.ans = rec.ans || []; rec.seg = rec.seg || 0;
    const play = (src, txt, rate) => { if (src && window.Primary) return window.Primary.play(src, rate, txt); return speak(txt); };
    const canRec = !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder);
    host.append(el('div', { class: 'qhead2' }, el('div', { class: 'qnum' }, el('span', { class: 'qn' }, o.num ? String(o.num) : '🎧'), el('span', {}, el('b', {}, 'Listen and repeat'), el('small', {}, ` · ${S.length} parts`))),
      el('div', { class: 'qchips' }, el('span', { class: 'qkind' }, '🎧 Listen · 🎤 Repeat'))), el('p', { class: 'qp' }, q.prompt));
    const list = el('div'); host.append(list);
    const done = () => { rec.done = true; const n = rec.comp.filter(Boolean).length; rec.ok = n === S.length; rec.score = n / S.length; rec.tries = 1; o.onCheck && o.onCheck({ ok: rec.ok, frac: rec.score, fb: [], answered: true, try: rec.hinted ? 2 : 1 }, rec);   // written down like every other answer: a lesson that ended with it was in no letter of the day (REPEAT-LOG-01); not as right first time where a part needed its hint (REPEAT-TRY-01)
      o.save && o.save(rec); o.onDone && o.onDone(rec);
      list.append(el('div', { class: 'fb ok' }, fbHead('ok', `Finished: you understood ${n} of ${S.length} parts`, `You said ${rec.spoke.filter(x => x && x !== 'typed').length} of ${S.length} sentences aloud.`))); };
    const part = i => {
      const g = S[i], box = el('div', { class: 'lrseg on' }), fb = el('div', { class: 'fb', 'aria-live': 'polite' });
      const through = rec.comp[i] != null || /^(ok|typed)$/.test(rec.spoke[i]); let tries = 0, url = null;   // said before: it is not asked again
      const words = el('div', { class: 'ra', hidden: !through }), recArea = el('div', { class: 'btnrow', hidden: true }), ask = el('div', { hidden: !through });
      const listen = listenDeck({ key: g.audio, part: `Part ${i + 1} of ${S.length}`, pics: g.pics, play: r => { words.hidden = false; return play(g.audio, g.text, r); } });
      // the learner's own voice, when the sentence has been said right: nobody has to
      const mine = el('button', { type: 'button', class: 'btn small', hidden: true, onclick: () => play(url) }, '▶ Hear yourself');
      let taping = false;
      const recBtn = el('button', { type: 'button', class: 'btn small', onclick: async () => {
        if (taping) return Primary.hearStop();
        taping = true; const h = await Primary.hear(15000, () => { recBtn.textContent = '⏹ Stop'; }, 'only'); taping = false;
        if (h.err && h.err !== 'cut') return recBtn.remove();
        if (h.url) { url = h.url; mine.hidden = false; play(url); }
        recBtn.textContent = url ? '🔁 Record again' : '🎤 Record yourself';
      } }, '🎤 Record yourself');
      recArea.append(recBtn, mine);
      if (through) words.append(en('p', { class: 'lrt' }, '“' + g.text + '”'));
      else window.CamSay.reading(words, { text: g.text, audio: g.audio }, null, () => { }, how => { rec.spoke[i] = how; o.save && o.save(rec); recArea.hidden = how !== 'ok' || !canRec; ask.hidden = false; ask.scrollIntoView({ block: 'nearest' }); });
      // understanding: a short typed answer, two tries, then the answer is shown
      const inp = grows(en('input', { type: 'text', class: 'tin', 'aria-label': g.ask, autocomplete: 'off', spellcheck: 'false', value: rec.ans[i] || '' }));
      const next = el('button', { type: 'button', class: 'btn primary', hidden: rec.comp[i] == null, onclick: () => { box.classList.replace('on', 'done'); next.remove(); if (i + 1 < S.length) { rec.seg = i + 1; o.save && o.save(rec); part(i + 1); } else done(); } }, i + 1 < S.length ? 'Next part →' : 'Finish');
      const chk = el('button', { type: 'button', class: 'btn', onclick: () => {
        const v = inp.value; if (!v.trim()) { fb.className = 'fb warn'; fb.textContent = 'Type your answer in the box.'; return; }
        tries++; rec.ans[i] = v; if (tries > 1) rec.hinted = true; const ok = typedOk(v, g.accept, true);
        if (window.Sfx) Sfx.play(ok ? (tries > 1 ? 'sua-dung' : 'dung') : 'sai');
        if (ok || tries >= 2) { rec.comp[i] = ok; chk.remove(); inp.disabled = true; next.hidden = false; fb.className = 'fb ' + (ok ? 'ok' : 'guide'); fb.replaceChildren(el('b', {}, ok ? (tries === 1 ? '✓ Right first time' : '✓ Right after a hint') : '💡 The answer: ' + g.accept.find(a => a[0] !== '/')), ...(g.why ? [en('p', {}, g.why)] : [])); }
        else { fb.className = 'fb bad'; fb.replaceChildren(el('b', {}, 'Not quite – one more try.'), (g.hint ? en : el)('p', {}, g.hint || 'Listen again and look at the words.')); }
        o.save && o.save(rec);
      } }, 'Check');
      if (rec.comp[i] != null) { chk.remove(); inp.disabled = true; }
      ask.append(el('p', { class: 'qp', style: 'margin-top:8px' }, g.ask), el('div', { class: 'btnrow' }, inp, chk), fb, next); box.append(listen, words, recArea, ask);
      list.append(box);
    };
    for (let i = 0; i <= Math.min(rec.seg, S.length - 1); i++) part(i);
    if (rec.done) list.querySelectorAll('.btn.primary').forEach(b => b.remove());
    return rec;
  }
  // which reason the learner chose in the reason step, for a question that is opened again (app.js, the film, uses it too)
  const chose = rec => rec.why ? el('p', { class: 'chose' }, rec.ok ? 'You chose the right reason: ' : 'The reason you chose was not right: ', en('b', {}, rec.why.join(' '))) : null;
  function rubricView(q, g) {
    return el('div', { class: 'rubric' }, el('b', {}, 'Mark scheme (1 mark per point):'),
      en('ul', {}, ...q.rubric.map((p, i) => el('li', { class: g.hits && g.hits[i] ? 'hit' : '' }, (g.hits && g.hits[i] ? '✓ ' : '○ ') + p.pt))),
      el('p', {}, el('b', {}, 'Model answer: '), en('span', {}, q.model)));
  }

  // read text aloud (British English voice, a little slower for young children)
  // a picture card: '@name' is a Camday drawing (art1.js), anything else an emoji
  function artPic(e, thing) { const sp = el('span', { class: 'pe', 'aria-hidden': 'true' }); if (/^@/.test(e) && window.Art && Art.has(e.slice(1))) { sp.classList.add('drawn'); sp.innerHTML = (thing && Art.thing || Art.svg)(e.slice(1), 120); return sp; }
    // an emoji picture (one or a few emoji): the library drawings instead, as large as a drawn picture
    const CE = window.CamEmoji, m = CE && String(e).match(CE.RE), names = m && m.map(CE.name);
    if (names && names.every(n => n && Art.has(n)) && !String(e).replace(CE.RE, '').trim()) { sp.classList.add('drawn'); if (names.length > 1) sp.classList.add('n' + Math.min(names.length, 3)); sp.innerHTML = names.map(n => Art.svg(n, names.length > 1 ? 80 : 120)).join(''); return sp; }
    sp.textContent = e; return sp; }
  // resolves 'spoken-end' when the browser voice has finished (a listening panel then stops its wave), false when this device has said nothing (NO-SOUND-01)
  function speak(t) { return new Promise(res => { let said = false; const end = () => res(said ? 'spoken-end' : false); try { const ss = window.speechSynthesis; if (!ss) return end(); ss.cancel(); const u = new SpeechSynthesisUtterance(String(t).replace(/\*\*/g, '').replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/gu, ' ')); u.lang = 'en-GB'; u.rate = 0.82; const v = ss.getVoices().find(x => /en-GB/i.test(x.lang)); if (v) u.voice = v; u.onstart = () => { said = true; }; u.onend = u.onerror = end; ss.speak(u); setTimeout(() => said || end(), 4000); } catch (e) { end(); } }); }
  // the "Check my working" button: take or choose a photo, shrink it, send it, show the teacher-style reply under the question
  const WMSG = { plan: 'Checking your working from a photo is part of the 1-year plan.', limit: 'You have used today’s photo checks. Try again tomorrow.', off: 'Photo checks are not switched on yet.', consent: 'Photos are switched off. A parent can allow them in Settings.', busy: 'The photo could not be read right now. Please try again.' };
  function shrink(file) { return new Promise((ok, no) => { const im = new Image(), u = URL.createObjectURL(file);
    im.onload = () => { const k = Math.min(1, 1280 / Math.max(im.width, im.height)), c = document.createElement('canvas'); c.width = Math.round(im.width * k); c.height = Math.round(im.height * k);
      c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); URL.revokeObjectURL(u); ok(c.toDataURL('image/jpeg', 0.8)); };
    im.onerror = () => { URL.revokeObjectURL(u); no(new Error('image')); }; im.src = u; }); }
  function workingButton(q, host) {
    const pick = el('input', { type: 'file', accept: 'image/*', capture: 'environment', hidden: true, 'aria-hidden': 'true', tabindex: '-1' });
    const out = el('div', { class: 'wkbox', hidden: true, 'aria-live': 'polite' });
    const btn = el('button', { class: 'btn ghost wkbtn', type: 'button', onclick: () => pick.click() }, '📷 Check my working');
    pick.onchange = async () => { const fl = pick.files && pick.files[0]; pick.value = ''; if (!fl) return;
      btn.disabled = true; out.hidden = false; out.className = 'wkbox busy';
      let img = ''; try { img = await shrink(fl); } catch (e) { out.className = 'wkbox'; out.replaceChildren(el('p', {}, 'That file is not a picture we can read.')); btn.disabled = false; return; }
      out.replaceChildren(el('img', { src: img, alt: 'Your working' }), el('p', { class: 'wkwait' }, 'Reading your working…'));
      let r = null; try { r = await QE.working.send(q, img); } catch (e) { r = null; }
      btn.disabled = false; out.className = 'wkbox' + (r && r.via === 'ai' ? ' ok' : '');
      out.replaceChildren(el('img', { src: img, alt: 'Your working' }), el('div', {}, el('b', {}, 'Tutor Camday’s note'), el('p', {}, r && r.via === 'ai' ? r.feedback : WMSG[r && r.reason] || WMSG.busy))); };
    btn.extra = [pick, out]; return btn;
  }
  window.QE = { figure: fig => figureBox(fig.kind, fig).box, contextBox, speak, showIds: false, aiMark: null, working: null, lastWrong: null, picStrip, listenDeck, el, en, setTxt, esc, grade, renderBody, practice, sentences, numbered, chose, wide, answerText, whole, unfinished, TYPE_VI, DIFF, shuffle, isTick, parseNum, dataTable, KIND };
})();
