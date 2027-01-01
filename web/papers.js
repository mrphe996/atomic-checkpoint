/* Camday — past papers. Staff upload a question paper PDF (+ mark scheme); the browser reads the question totals
   ("Total for Question n is m marks") and the mark scheme pages ("Total m marks"). Learners write on the pages with a pen,
   against the clock, and hand in; staff mark question by question with the mark scheme beside the answer.
   Routes: #pp-<paper id> (do the paper), #ppm-<attempt id> (mark it). PDF.js is loaded only on these pages. */
window.AtomicPapers = function (H) {
  const { el } = QE; const { modal, toast, errText, $main, render, go } = H;
  const B = () => Backend.papers;
  let PJ = null;
  const pdfjs = () => PJ || (PJ = import(new URL('vendor/pdfjs/pdf.min.mjs', location.href).href).then(m => { m.GlobalWorkerOptions.workerSrc = new URL('vendor/pdfjs/pdf.worker.min.mjs', location.href).href; return m; }));
  const openPdf = async data => (await pdfjs()).getDocument({ data, isEvalSupported: false }).promise;
  const pageText = async (doc, p) => (await (await doc.getPage(p)).getTextContent()).items.map(i => i.str).join(' ').replace(/\s+/g, ' ');

  const shown = (a, q, none) => { const m = (a.marks || {})[q.n]; return m == null ? none : m; };   // the mark of a question, or what stands there without one

  /* ---------- reading a paper ---------- */
  // questions [{ n, max, page, end }]: a question starts on the page after the previous one ended (or on that page if it ends there too)
  async function readPaper(buf) {
    const doc = await openPdf(buf), qs = [];
    for (let p = 1; p <= doc.numPages; p++) for (const m of (await pageText(doc, p)).matchAll(/Total for Question (\d+) is (\d+) marks?/gi)) qs.push({ n: +m[1], max: +m[2], end: p });
    qs.forEach((q, i) => { const prev = qs[i - 1]; q.page = !prev ? Math.min(3, q.end) : prev.end === q.end ? q.end : prev.end + 1; });
    return { pages: doc.numPages, questions: qs, total: qs.reduce((s, q) => s + q.max, 0) };
  }
  // mark scheme: the k-th "Total m marks" closes question k; only used when the count matches the paper
  async function readScheme(buf, qs) {
    const doc = await openPdf(buf), ends = [];
    for (let p = 1; p <= doc.numPages; p++) for (const m of (await pageText(doc, p)).matchAll(/Total (\d+) marks?/gi)) if (!/for Question/i.test(m[0])) ends.push(p);
    if (ends.length !== qs.length) return null;
    const out = {}; ends.forEach((e, i) => { const prev = ends[i - 1]; out[qs[i].n] = [!prev ? e : prev === e ? e : prev + 1, e]; }); return out;
  }

  /* ---------- a page with its writing layer ---------- */
  // strokes are kept in units of 1/1000 of the page width, so they fit any screen size
  function drawStroke(g, s, k) { const p = s.pts; if (p.length < 2) return; g.beginPath(); g.lineWidth = s.w * k; g.lineCap = g.lineJoin = 'round'; g.strokeStyle = s.c || '#1b3a8c'; g.moveTo(p[0] * k, p[1] * k);
    for (let i = 2; i < p.length; i += 2) g.lineTo(p[i] * k, p[i + 1] * k); if (p.length === 2) g.lineTo(p[0] * k + 0.1, p[1] * k); g.stroke(); }
  async function pageBox(doc, p, width, ink, opts) {
    const page = await doc.getPage(p), vp0 = page.getViewport({ scale: 1 }), scale = width / vp0.width, h = Math.round(vp0.height * scale), dpr = Math.min(2, window.devicePixelRatio || 1);
    const pic = el('canvas', { class: 'pp-pic', width: Math.round(width * dpr), height: Math.round(h * dpr), 'aria-label': `Page ${p}` });
    const pen = el('canvas', { class: 'pp-ink', width: Math.round(width * dpr), height: Math.round(h * dpr) });
    const box = el('div', { class: 'pp-page' + (opts.write ? ' pp-w' : ''), id: `${opts.idp || 'pp'}-p${p}`, style: `width:${width}px;height:${h}px` }, pic, pen, el('span', { class: 'pp-no' }, String(p)));
    let drawn = false; const paint = () => { if (drawn) return; drawn = true; page.render({ canvasContext: pic.getContext('2d'), viewport: page.getViewport({ scale: scale * dpr }) }); };
    new IntersectionObserver((es, o) => { if (es.some(e => e.isIntersecting)) { paint(); o.disconnect(); } }, { rootMargin: '600px' }).observe(box);
    const g = pen.getContext('2d'), k = width * dpr / 1000, list = () => (ink[p] = ink[p] || []);
    const redraw = () => { g.clearRect(0, 0, pen.width, pen.height); list().forEach(s => drawStroke(g, s, k)); };
    redraw();
    if (opts.write) {
      let cur = null; const at = e => { const r = pen.getBoundingClientRect(); return [Math.round((e.clientX - r.left) / r.width * 1000), Math.round((e.clientY - r.top) / r.width * 1000)]; };
      pen.addEventListener('pointerdown', e => { const mode = opts.mode(); if (mode === 'scroll') return; e.preventDefault(); pen.setPointerCapture(e.pointerId);
        if (mode === 'pen') { cur = { w: 2.2, pts: at(e) }; list().push(cur); opts.did({ p, add: cur }); } else { cur = 'erase'; erase(at(e)); } });
      pen.addEventListener('pointermove', e => { if (!cur) return; const xy = at(e);
        if (cur === 'erase') return erase(xy); const n = cur.pts.length; cur.pts.push(...xy); g.beginPath(); g.lineWidth = cur.w * k; g.lineCap = 'round'; g.strokeStyle = '#1b3a8c'; g.moveTo(cur.pts[n - 2] * k, cur.pts[n - 1] * k); g.lineTo(xy[0] * k, xy[1] * k); g.stroke(); opts.dirty(); });
      const stop = () => { if (cur) opts.dirty(); cur = null; }; pen.addEventListener('pointerup', stop); pen.addEventListener('pointercancel', stop);
      const erase = ([x, y]) => { const L = list(), gone = L.filter(s => { for (let i = 0; i < s.pts.length; i += 2) if (Math.hypot(s.pts[i] - x, s.pts[i + 1] - y) < 14) return true; return false; });
        if (!gone.length) return; ink[p] = L.filter(s => !gone.includes(s)); redraw(); opts.did({ p, removed: gone }); opts.dirty(); };
    }
    box.redraw = redraw; return box;
  }
  // a mark scheme page without its white margins, so its table fills the panel
  async function msPage(doc, p, width) {
    const page = await doc.getPage(p), vp = page.getViewport({ scale: 2 * width / page.getViewport({ scale: 1 }).width });
    const full = el('canvas', { width: Math.round(vp.width), height: Math.round(vp.height) }), g = full.getContext('2d');
    await page.render({ canvasContext: g, viewport: vp }).promise;
    const d = g.getImageData(0, 0, full.width, full.height).data; let x0 = full.width, y0 = full.height, x1 = 0, y1 = 0;
    for (let y = 0; y < full.height; y += 3) for (let x = 0; x < full.width; x += 3) { const i = (y * full.width + x) * 4; if (d[i] < 200 || d[i + 1] < 200 || d[i + 2] < 200) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; } }
    if (x1 <= x0) { x0 = y0 = 0; x1 = full.width; y1 = full.height; }
    x0 = Math.max(0, x0 - 8); y0 = Math.max(0, y0 - 8); x1 = Math.min(full.width, x1 + 8); y1 = Math.min(full.height, y1 + 8);
    const out = el('canvas', { class: 'pp-msp', width: x1 - x0, height: y1 - y0, 'aria-label': `Mark scheme page ${p}` }); out.getContext('2d').drawImage(full, x0, y0, x1 - x0, y1 - y0, 0, 0, x1 - x0, y1 - y0);
    return out;
  }
  const pageWidth = host => Math.max(280, Math.min(900, (host.clientWidth || document.body.clientWidth) - 4));

  /* ---------- staff: upload and list ---------- */
  async function staffTab(m) {
    const file = el('input', { type: 'file', accept: 'application/pdf', id: 'ppFile' }), ms = el('input', { type: 'file', accept: 'application/pdf', id: 'ppMs' });
    const title = el('input', { type: 'text', id: 'ppTitle', placeholder: 'e.g. Edexcel IGCSE Maths A – Nov 2021 Paper 2H', maxlength: 120 });
    const code = el('input', { type: 'text', id: 'ppCode', placeholder: '4MA1/2H', maxlength: 30 }), mins = el('input', { type: 'number', id: 'ppMins', min: 5, max: 300, value: 120, class: 'numin s' });
    const found = el('p', { class: 'muted', id: 'ppFound', 'aria-live': 'polite' }, 'Choose the question paper PDF: the questions and their marks are read from it.');
    let read = null, scheme = null;
    file.onchange = async () => { read = null; const f = file.files[0]; if (!f) return; found.textContent = 'Reading the paper…';
      try { read = await readPaper(await f.arrayBuffer()); if (!title.value) title.value = f.name.replace(/\.pdf$/i, '').replace(/[_-]+/g, ' ');
        found.textContent = read.questions.length ? `Found ${read.questions.length} questions, ${read.total} marks, on ${read.pages} pages.` : `${read.pages} pages, but no "Total for Question … marks" lines were found: learners can still write on it; marking is by total only.`; }
      catch (e) { console.error(e); found.textContent = 'This file could not be read as a PDF.'; } };
    const save = el('button', { class: 'btn primary small', type: 'button', id: 'ppSave', onclick: async () => {
      if (!read || !file.files[0]) return toast('Choose the question paper first');
      if (title.value.trim().length < 3) return toast('Give the paper a title');
      save.disabled = true; save.textContent = 'Uploading…';
      try { if (ms.files[0]) { scheme = await readScheme(await ms.files[0].arrayBuffer(), read.questions); if (!scheme) toast('Mark scheme added; its pages could not be matched to the questions'); }
        await B().create({ title: title.value.trim(), code: code.value.trim() || null, minutes: Math.min(300, Math.max(5, Number(mins.value) || 120)), total: read.total || null, questions: read.questions, ms_pages: scheme || {} }, file.files[0], ms.files[0] || null);
        toast('Paper added'); render(); }
      catch (e) { console.error(e); toast(errText(e)); save.disabled = false; save.textContent = 'Add paper'; } } }, 'Add paper');
    m.append(el('section', { class: 'card' }, el('h3', { style: 'margin-top:0' }, 'Add a past paper'),
      el('div', { class: 'ppform' }, el('label', {}, 'Question paper (PDF) ', file), el('label', {}, 'Mark scheme (PDF, staff only) ', ms), el('label', {}, 'Title ', title), el('label', {}, 'Code ', code), el('label', {}, 'Minutes ', mins)),
      found, save, el('p', { class: 'muted small' }, 'Papers are visible to staff only. Only upload papers you have the right to use.')));
    const list = await B().list();
    if (!list.length) { m.append(el('p', { class: 'muted', id: 'ppNone' }, 'No past papers yet.')); return; }
    for (const p of list) {
      const ans = el('div', {}); const card = el('section', { class: 'card ppcard' }, el('div', { class: 'adhead' }, el('div', {}, el('h3', { style: 'margin:0' }, p.title),
        el('small', { class: 'muted' }, [p.code, `${(p.questions || []).length} questions`, p.total ? p.total + ' marks' : '', p.minutes + ' min'].filter(Boolean).join(' · '))),
        el('div', { class: 'btnrow' }, el('a', { class: 'btn small primary', href: '#pp-' + p.id }, 'Open paper'),
          el('button', { class: 'btn small ghost', type: 'button', onclick: () => modal('Delete this paper?', 'The paper, its mark scheme and every learner answer to it are deleted.', [{ t: 'Cancel', cls: 'ghost' }, { t: 'Delete', cls: 'primary', on: async () => { await B().remove(await B().get(p.id)); toast('Deleted'); render(); } }]) }, 'Delete'))), ans);
      m.append(card);
      B().answers(p.id).then(rows => { ans.append(rows.length ? el('div', { class: 'tablewrap' }, el('table', { class: 'grid notex' }, el('tr', {}, el('th', {}, 'Learner'), el('th', {}, 'Handed in'), el('th', {}, 'Mark'), el('th', {}, '')),
        ...rows.map(a => el('tr', {}, el('td', {}, a.name || '', el('br'), el('small', { class: 'muted' }, a.email || '')), el('td', {}, a.submitted_at ? new Date(a.submitted_at).toLocaleString('en-GB') : '—'),
          el('td', {}, a.status === 'marked' ? `${+a.score}${p.total ? ' / ' + p.total : ''}` : el('span', { class: 'tag d-H' }, 'to mark')), el('td', {}, el('a', { class: 'btn small', href: '#ppm-' + a.id }, a.status === 'marked' ? 'View' : 'Mark')))))) : el('p', { class: 'muted small' }, 'No answers handed in yet.')); }).catch(e => console.error(e));
    }
  }

  /* ---------- doing a paper ---------- */
  async function view(id) {
    const m = $main(); const p = await B().get(id); if (!p) { m.append(el('p', {}, 'This paper is not available.')); return; }
    const [att, buf] = await Promise.all([B().mine(id), B().pdf(p.file)]); const doc = await openPdf(buf);
    const ink = JSON.parse(JSON.stringify(att.strokes || {})), live = att.status === 'draft', undo = []; let mode = matchMedia('(pointer: coarse)').matches ? 'scroll' : 'pen', dirty = false;   // phones start in Scroll so the page moves
    const tools = el('div', { class: 'pp-tools', role: 'toolbar', 'aria-label': 'Writing tools' });
    const tool = (k, t) => el('button', { class: 'chip' + (mode === k ? ' on' : ''), type: 'button', 'data-mode': k, 'aria-pressed': String(mode === k), onclick: () => { mode = k; tools.querySelectorAll('[data-mode]').forEach(b => { b.classList.toggle('on', b.dataset.mode === k); b.setAttribute('aria-pressed', String(b.dataset.mode === k)); }); host.classList.toggle('pp-scroll', k === 'scroll'); } }, t);
    const clock = el('b', { class: 'pp-clock', id: 'ppClock', 'aria-live': 'off' }, '');
    const host = el('div', { class: 'pp-pages' + (mode === 'scroll' ? ' pp-scroll' : ''), id: 'ppPages' });
    const doSave = async () => { if (!dirty || !live) return; dirty = false; try { await B().save(att.id, ink); } catch (e) { dirty = true; console.error(e); } };
    const hand = async () => { clearInterval(tick); clearInterval(auto); window.removeEventListener('hashchange', leave); dirty = false; await B().submit(att.id, ink); toast('Handed in'); render(); };
    const leave = () => { doSave(); clearInterval(tick); clearInterval(auto); window.removeEventListener('hashchange', leave); };
    let tick = 0, auto = 0;
    if (live) {
      tools.append(tool('pen', 'Pen'), tool('erase', 'Eraser'), tool('scroll', 'Scroll'),
        el('button', { class: 'chip', type: 'button', id: 'ppUndo', onclick: () => { const u = undo.pop(); if (!u) return; const L = ink[u.p] || [];
          ink[u.p] = u.add ? L.filter(s => s !== u.add) : L.concat(u.removed); host.querySelector(`#pp-p${u.p}`).redraw(); dirty = true; } }, 'Undo'),
        clock, el('button', { class: 'btn small primary', type: 'button', id: 'ppHand', onclick: () => modal('Hand in your paper?', 'You cannot change your answers after this.', [{ t: 'Keep working', cls: 'ghost' }, { t: 'Hand in', cls: 'primary', on: hand }]) }, 'Hand in'));
      const end = new Date(att.started_at).getTime() + p.minutes * 60000;
      const show = () => { const left = Math.max(0, end - Date.now()), s = Math.floor(left / 1000); clock.textContent = `${Math.floor(s / 3600)}:${String(Math.floor(s / 60) % 60).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
        clock.classList.toggle('low', left < 5 * 60000); if (!left && location.hash === '#pp-' + id) { clearInterval(tick); toast('Time is up – your paper is handed in'); hand(); } };
      show(); tick = setInterval(show, 1000); auto = setInterval(doSave, 10000);
      window.addEventListener('hashchange', leave);
    }
    const qs = p.questions || [];
    const jump = qs.length ? el('nav', { class: 'pp-qs', 'aria-label': 'List of questions' }, ...qs.map(q => el('button', { class: 'ppq', type: 'button', title: `Question ${q.n} · ${q.max} marks`, onclick: () => host.querySelector(`#pp-p${q.page}`).scrollIntoView({ behavior: 'smooth' }) }, String(q.n)))) : null;
    const result = att.status === 'marked' ? el('section', { class: 'card', id: 'ppResult' }, el('h3', { style: 'margin-top:0' }, `Your mark: ${+att.score}${p.total ? ' / ' + p.total : ''}`),
      qs.length ? el('div', { class: 'adchips' }, ...qs.map(q => el('span', { class: 'tag' }, `Q${q.n}: ${shown(att, q, '–')}/${q.max}`))) : null, att.feedback ? el('p', {}, att.feedback) : null)
      : !live ? el('p', { class: 'banner', id: 'ppWaiting' }, 'Handed in – a teacher will mark it.') : null;
    m.append(el('div', { class: 'pp-head' }, el('div', {}, el('span', { class: 'eyebrow' }, p.code || 'PAST PAPER'), el('h1', { style: 'margin:0' }, p.title),
      el('small', { class: 'muted' }, `${p.minutes} minutes${p.total ? ' · ' + p.total + ' marks' : ''} · write your working on the pages`))), result, el('div', { class: 'pp-bar' }, live ? tools : null, jump), host);
    const W = pageWidth(m), opts = { write: live, mode: () => mode, did: u => undo.push(u), dirty: () => { dirty = true; } };
    for (let i = 1; i <= doc.numPages; i++) host.append(await pageBox(doc, i, W, ink, opts));
  }

  /* ---------- marking ---------- */
  async function markView(aid) {
    const m = $main(); const a = await B().attempt(aid); if (!a) { m.append(el('p', {}, 'Answer not found.')); return; }
    const p = await B().get(a.paper_id); const qs = p.questions || [];
    const [doc, msDoc] = await Promise.all([B().pdf(p.file).then(openPdf), p.ms_file ? B().pdf(p.ms_file).then(openPdf).catch(() => null) : null]);
    const inputs = {}; const msBox = el('div', { class: 'pp-ms', id: 'ppMs' }, el('p', { class: 'muted small' }, msDoc ? 'Choose a question to see its mark scheme.' : 'No mark scheme uploaded.'));
    const host = el('div', { class: 'pp-pages', id: 'ppPages' });
    const pick = async q => { host.querySelector(`#pp-p${q.page}`).scrollIntoView({ behavior: 'smooth' }); if (!msDoc) return;
      const r = (p.ms_pages || {})[q.n]; msBox.replaceChildren(el('h4', {}, `Mark scheme · Question ${q.n}`));
      if (!r) { msBox.append(el('p', { class: 'muted small' }, 'Its pages were not matched – scroll the mark scheme below.')); for (let i = 1; i <= msDoc.numPages; i++) msBox.append(await msPage(msDoc, i, Math.max(280, msBox.clientWidth - 4))); return; }
      const w = Math.max(280, msBox.clientWidth - 4); for (let i = r[0]; i <= r[1]; i++) msBox.append(await msPage(msDoc, i, w)); };
    const fb = el('textarea', { id: 'ppFeedback', rows: 3, maxlength: 2000, placeholder: 'Feedback for the learner (optional)' }, a.feedback || '');
    const rows = qs.map(q => { const i = el('input', { type: 'number', min: 0, max: q.max, step: 1, class: 'pp-in', id: 'ppQ' + q.n, value: shown(a, q, ''), 'aria-label': `Mark for question ${q.n}` }); inputs[q.n] = i;
      return el('div', { class: 'pp-mrow' }, el('button', { class: 'ppq', type: 'button', onclick: () => pick(q) }, 'Q' + q.n), i, el('small', { class: 'muted' }, '/ ' + q.max)); });
    const total = el('b', { id: 'ppTotal' }); const sum = () => { total.textContent = `Total ${qs.reduce((s, q) => s + (Number(inputs[q.n].value) || 0), 0)} / ${p.total || 0}`; }; Object.values(inputs).forEach(i => i.addEventListener('input', sum)); sum();
    const saveB = el('button', { class: 'btn primary small', type: 'button', id: 'ppMarkSave', onclick: async () => {
      const marks = {}; for (const q of qs) { const v = inputs[q.n].value; if (v === '') continue; const n = Number(v); if (!(n >= 0 && n <= q.max)) return toast(`Question ${q.n}: 0 to ${q.max}`); marks[q.n] = n; }
      try { await B().mark(a.id, marks, fb.value.trim()); toast('Marks saved'); go('staff', { staffTab: 'papers' }); } catch (e) { console.error(e); toast(errText(e)); } } }, 'Save marks');
    m.append(el('div', { class: 'pp-head' }, el('div', {}, el('span', { class: 'eyebrow' }, 'MARKING'), el('h1', { style: 'margin:0' }, p.title),
      el('small', { class: 'muted' }, `Handed in ${a.submitted_at ? new Date(a.submitted_at).toLocaleString('en-GB') : '—'}`)), el('a', { class: 'btn small ghost', href: '#staff' }, '← Staff')),
      el('div', { class: 'pp-mark' }, host, el('aside', { class: 'pp-side card' }, qs.length ? el('div', { class: 'pp-mrows' }, ...rows) : el('p', { class: 'muted' }, 'No questions were read from this paper.'), el('div', { class: 'btnrow' }, total, saveB), fb, msBox)));
    const W = pageWidth(host), ink = a.strokes || {};
    for (let i = 1; i <= doc.numPages; i++) host.append(await pageBox(doc, i, W, ink, {}));
  }

  return { staffTab, view, markView, readPaper, readScheme };
};
