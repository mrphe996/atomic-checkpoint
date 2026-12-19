/* Camday documents: one component library and one paginator for every printed lesson document (owner brief 2026-12-19, sections 10-16).
   The same code draws the browser worksheet (web/app.js, with the personal watermark added by Paper) and the PDFs (tools/build_docs.py).
   Data comes straight from the unit JSON (lesson/read blocks, Practice pools, solutions) — no copy of any question is kept here.
   Builders: worksheet, solutions (answer key or worked solutions & mark scheme), notes, quickRevision, unitSummary.
   Needs: PracticeLevels, GradeCore, AtomicFig (figures*.js); AtomicMath (mathtype.js) for Maths, if loaded. */
window.CamDocs = (function () {
  'use strict';
  const LIVE = false;   // the new worksheet in the app waits for the owner's approval of the pilot; ?docs=2 previews it
  const enabled = () => LIVE || /[?&]docs=2\b/.test(location.search);
  const LEVEL = { E: 'Easy', M: 'Medium', H: 'Hard', C: 'Challenge' }, SECT = { E: 'A', M: 'B', H: 'C', C: 'D' };
  const KIND = { hook: 'Starting point', recall: 'Remember', idea: 'Key idea', method: 'Method', use: 'In real life', ext: 'Extension' };
  const CSS = `
@font-face{font-family:CamdayLexend;font-weight:400;src:local('Lexend'),url(vendor/lexend/lexend-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:CamdayLexend;font-weight:500;src:local('Lexend Medium'),url(vendor/lexend/lexend-latin-500-normal.woff2) format('woff2')}
@font-face{font-family:CamdayLexend;font-weight:600;src:local('Lexend SemiBold'),url(vendor/lexend/lexend-latin-600-normal.woff2) format('woff2')}
@font-face{font-family:CamdayLexend;font-weight:700;src:local('Lexend Bold'),url(vendor/lexend/lexend-latin-700-normal.woff2) format('woff2')}
@font-face{font-family:CamdaySymbols;font-weight:400;src:url(vendor/lexend/camday-symbols-400.woff2) format('woff2')}
@font-face{font-family:CamdaySymbols;font-weight:700;src:url(vendor/lexend/camday-symbols-700.woff2) format('woff2')}
.cd-fig svg text,.cd-fig svg tspan{font-family:Lexend,CamdayLexend,CamdaySymbols,Arial,sans-serif!important}
.cd-doc{display:flex;flex-direction:column;align-items:center;gap:8mm}
.cd-page.cd-page{width:210mm;height:297mm;min-height:0;padding:0;position:relative;overflow:hidden;box-sizing:border-box;background:#fff;color:#222;
  font:400 11.5pt/1.4 Lexend,CamdayLexend,CamdaySymbols,Arial,sans-serif;box-shadow:0 10px 30px rgba(34,34,34,.14)}
.cd-page *{box-sizing:border-box}
.cd-body{position:absolute;left:16mm;right:16mm;top:15mm;bottom:19mm;z-index:1}
.cd-foot{position:absolute;left:16mm;right:16mm;bottom:9mm;z-index:1;border-top:.6pt solid #222;padding-top:1.4mm;font-size:8.5pt;line-height:1.3;color:#3a3a3a;display:flex;justify-content:space-between;gap:6mm}
.cd-foot b{color:#222;font-weight:600}.cd-foot .cd-pg{white-space:nowrap;font-weight:600;color:#222}.cd-foot .cd-note{display:block;font-size:8pt;color:#555}
.cd-page p{margin:0 0 1.6mm}.cd-page b,.cd-page strong{font-weight:600}
.cd-head{display:grid;grid-template-columns:1fr auto;align-items:end;gap:2mm 8mm;padding-bottom:2.5mm;border-bottom:1.2pt solid #222;margin-bottom:3mm}
.cd-brand{display:flex;align-items:center;gap:2mm;font-weight:700;letter-spacing:.06em;font-size:10pt}.cd-brand img{height:6.5mm}
.cd-brand i{display:inline-block;width:2.2mm;height:2.2mm;background:#FFE555;border:.5pt solid #222;font-style:normal}
.cd-kind{font-size:10pt;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#444;text-align:right}
.cd-title{font-size:22pt;font-weight:600;line-height:1.15;margin:1mm 0 0;letter-spacing:-.01em}
.cd-sub{font-size:10.5pt;color:#444;text-align:right;line-height:1.35}
.cd-fields{display:grid;grid-template-columns:2.4fr 1.2fr 1fr .9fr;gap:4mm;font-size:10.5pt;margin:0 0 2.5mm}
.cd-fields span{border-bottom:.6pt solid #222;padding:0 0 .6mm;white-space:nowrap;overflow:hidden}.cd-fields b{font-weight:600;margin-right:1.5mm}
.cd-instr{font-size:10pt;color:#333;margin:0 0 1mm;line-height:1.4}
.cd-h{font-size:15pt;font-weight:600;margin:5mm 0 2mm;padding-left:2.6mm;border-left:2.2mm solid #FFE555;line-height:1.2;break-after:avoid}
.cd-h small{font-size:10pt;font-weight:400;color:#555;margin-left:2mm}
.cd-h3{font-size:12.5pt;font-weight:600;margin:3mm 0 1mm}
.cd-lvl{display:flex;justify-content:space-between;align-items:baseline;border-bottom:.8pt solid #222;margin:5mm 0 2mm;padding-bottom:1mm}
.cd-lvl b{font-size:14pt;font-weight:600}.cd-lvl b:before{content:'';display:inline-block;width:2.4mm;height:2.4mm;background:#FFE555;border:.6pt solid #222;margin-right:2mm;vertical-align:.3mm}
.cd-lvl span{font-size:10pt;color:#444}
.cd-q{display:grid;grid-template-columns:9mm minmax(0,1fr) 12mm;column-gap:1.5mm;margin:0 0 4.5mm}
.cd-q>.n{font-weight:600}.cd-q>.mk{align-self:end;text-align:right;font-weight:600;font-size:11.5pt;white-space:nowrap}
.cd-q .qb>p{margin:0 0 1.4mm}
.cd-ctx{border-left:1pt solid #222;padding:.5mm 0 .5mm 3mm;margin:0 0 2mm}
.cd-fig{margin:1.5mm 0 2mm;max-width:72mm}.cd-fig svg{width:100%;height:auto;max-height:52mm;display:block}.cd-fig img{max-width:100%}
.cd-fig.sm{max-width:55mm}.cd-fig.side{float:right;margin:0 0 2mm 6mm;max-width:62mm}.cd-fig.side svg{max-height:46mm}
.cd-q .qb{display:flow-root}.cd-q .qb>.cd-lines,.cd-q .qb>.cd-ansl,.cd-q .qb>table{overflow:hidden}.cd-fig.wide{max-width:110mm}.cd-fig.wide svg{max-height:75mm}
.cd-lines{margin:1mm 0 0}.cd-lines i{display:block;height:8.5mm;border-bottom:.6pt dotted #555}
.cd-ansl{margin:2.5mm 0 0;text-align:right;font-size:11.5pt;white-space:nowrap}.cd-ansl em{font-style:normal;display:inline-block;min-width:48mm;border-bottom:.6pt dotted #222;margin-left:1.5mm}
.cd-opts{list-style:none;margin:1mm 0 0;padding:0;display:grid;grid-template-columns:1fr;gap:1.6mm 6mm}.cd-opts.two{grid-template-columns:1fr 1fr}
.cd-opts li{display:flex;gap:2.2mm;align-items:baseline}.cd-opts li b{min-width:3.5mm}
.cd-box{display:inline-block;width:3.6mm;height:3.6mm;border:.7pt solid #222;flex:none;vertical-align:-.5mm}
.cd-page table{max-width:100%;border-collapse:collapse;font-size:10.5pt;margin:1mm 0 2mm}.cd-page td,.cd-page th{border:.5pt solid #777;padding:1mm 2.2mm;text-align:left;vertical-align:top}
.cd-page th{font-weight:600;background:#F2F2F2}.cd-page table.cd-ws td{height:8mm;min-width:22mm}
.cd-graph{width:120mm;margin:1mm 0}.cd-graph svg{width:100%;height:auto;max-height:80mm;display:block}
.cd-axis{font-size:10pt;color:#444}
.cd-muted{color:#555}.cd-small{font-size:10.5pt}
.cd-lead{font-size:12.5pt;color:#333;margin:0 0 2mm}
.cd-obj{margin:0 0 2mm;padding:0;list-style:none}.cd-obj li{padding-left:5mm;position:relative;margin:0 0 .8mm}.cd-obj li:before{content:'';position:absolute;left:0;top:1.8mm;width:2mm;height:2mm;border-radius:50%;background:#222}
.cd-vocab{width:100%}.cd-vocab td{border:0;border-bottom:.5pt solid #ccc;padding:1mm 2mm 1mm 0}.cd-vocab td:first-child{font-weight:600;width:34%}
.cd-formula{border:.9pt solid #222;border-radius:2mm;padding:2.5mm 4mm;margin:2mm 0 3mm;background:#FFFBE0}
.cd-formula .lbl,.cd-lbl{font-size:10pt;font-weight:600;letter-spacing:.03em;text-transform:uppercase;color:#444;display:block;margin-bottom:.8mm}
.cd-steps{list-style:none;padding:0;margin:1mm 0;counter-reset:st}.cd-steps li{counter-increment:st;padding-left:8mm;position:relative;margin:0 0 1mm}
.cd-steps li:before{content:counter(st);position:absolute;left:0;top:.2mm;width:5.6mm;height:5.6mm;border:.7pt solid #222;border-radius:50%;font-size:10pt;font-weight:600;text-align:center;line-height:5.3mm}
.cd-ex{margin:2mm 0 3.5mm;break-inside:avoid}
.cd-ex .q{font-weight:600;margin:0 0 1mm}
.cd-work{display:grid;grid-template-columns:auto 1fr;gap:.6mm 6mm;border-left:1pt solid #222;padding:.6mm 0 .6mm 3mm;margin:0 0 1.2mm}.cd-work .nt{color:#555;font-size:10.5pt}
.cd-ans{display:inline-block;border:.8pt solid #222;border-radius:1.2mm;padding:.3mm 2mm;font-weight:600}
.cd-chk{font-size:10.5pt;color:#444}
.cd-mist{margin:1.5mm 0 3mm;padding-left:3mm;border-left:1pt dashed #222}
.cd-wrong{display:grid;grid-template-columns:1fr 1fr;gap:0 5mm;margin:1mm 0 1.5mm;font-size:10.5pt}.cd-wrong>div{padding:1.2mm 0}.cd-wrong .x{border-top:.6pt solid #222}.cd-wrong .ok{border-top:1.4pt solid #222}
.cd-wrong .bad{text-decoration:line-through;text-decoration-thickness:.6pt}
.cd-tip{margin:1.5mm 0 3mm}.cd-tip .cd-lbl:before{content:'';display:inline-block;width:2mm;height:2mm;background:#FFE555;border:.5pt solid #222;margin-right:1.5mm}
.cd-extn{border:.8pt dashed #222;border-radius:2mm;padding:2mm 4mm 1mm;margin:2mm 0 3mm}
.cd-rev{border:.9pt solid #222;border-radius:2mm;padding:2.5mm 4mm 1.5mm;margin:2mm 0}.cd-rev ul{margin:0;padding-left:4.5mm}.cd-rev li{margin:0 0 .8mm}
.cd-self{list-style:none;padding:0;margin:1mm 0}.cd-self li{display:flex;gap:2.5mm;margin:0 0 1.2mm;align-items:baseline}
.cd-cmd{width:100%}.cd-cmd td:first-child{font-weight:600;width:24%}
.cd-sol{margin:0 0 4mm;break-inside:avoid}
.cd-sol .sh{display:flex;justify-content:space-between;align-items:baseline;border-bottom:.5pt solid #999;margin-bottom:1.2mm;padding-bottom:.6mm}.cd-sol .sh b{font-size:11.5pt}.cd-sol .sh span{font-size:10pt;color:#444}
.cd-sol .qt{font-size:10.5pt;color:#444;margin:0 0 1.2mm}
.cd-ms{width:100%}.cd-ms td:last-child,.cd-ms th:last-child{text-align:right;width:16mm;white-space:nowrap}.cd-ms tr.tot td{font-weight:600;border-top:1pt solid #222}
.cd-quick{width:100%}.cd-quick td:first-child{width:9mm;font-weight:600}.cd-quick td:nth-child(2){width:40%}
.cd-end{text-align:center;font-size:10pt;color:#444;margin-top:4mm}
.cd-page .katex{font-size:1.1em}.cd-page .katex .root .sizing{font-size:.75em!important}   /* the ∛ index: KaTeX's 0.5 em would print at 5.8 pt (DOCS-CUBEROOT-01) */
@media print{.cd-doc{display:block;gap:0}.cd-page.cd-page{box-shadow:none;margin:0;break-after:page}.cd-page.cd-page:last-child{break-after:auto}
  .cd-page,.cd-page *{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
`;
  function ensureCss() { if (!document.getElementById('cd-css')) { const s = document.createElement('style'); s.id = 'cd-css'; s.textContent = CSS; document.head.append(s); } }

  /* ---------- tiny DOM helpers ---------- */
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  // spaced operators bind to their neighbours, so '5(y − 2)' or '60 × 40' never breaks at a line end
  const md = t => esc(t).replace(/ ([−+=×÷<>≤≥≠≈]|&lt;|&gt;) (?=\S)/g, '\u00a0$1\u00a0').replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
  function h(tag, a, ...kids) {
    const e = document.createElement(tag);
    Object.entries(a || {}).forEach(([k, v]) => { if (v == null || v === false) return; if (k === 'html') e.innerHTML = v; else e.setAttribute(k, v); });
    kids.flat(9).forEach(k => { if (k != null && k !== false && k !== '') e.append(k.nodeType ? k : document.createTextNode(String(k))); });
    return e;
  }
  const rich = (t, tag = 'span', a) => h(tag, Object.assign({ html: md(t) }, a || {}));
  const paras = t => String(t || '').split('\n').filter(Boolean).map(x => rich(x, 'p'));
  const isPattern = a => /^\/[\s\S]*\/[a-z]*$/.test(String(a));   // a regex accept ("/…/i") is for the marker, never printed for learners
  const marksOf = q => typeof q.pts === 'number' ? q.pts : typeof q.need === 'number' ? q.need : 1;   // = qMarks in web/app.js
  const cleanPrompt = p => String(p || '').replace(/^\* Advanced\.\s*/, '').replace(/ Choose a label, then tap.*$/, '').replace(/\(tap the grid;.*?\)/, '').trim();
  // sentences of a worked reason, for steps ("Common mistake: …" sentences go to the mistakes list instead)
  const sentences = t => String(t || '').split(/(?<=[.!?✓])\s+(?=[A-Z0-9(−-])/).map(s => s.trim()).filter(Boolean);

  /* ---------- figures ---------- */
  function fig(f, cls) {
    if (typeof f === 'string') f = { kind: f };   // label questions name their picture
    if (!f || !f.kind || !window.AtomicFig) return null;
    let g = null; try { g = AtomicFig.get(f.kind, f); } catch (e) { g = null; }
    const d = h('div', { class: 'cd-fig' + (cls ? ' ' + cls : ''), 'data-fig': f.kind + (f.f ? ':' + f.f : '') });
    if (g && g.svg) d.innerHTML = g.svg; else d.setAttribute('data-missing', '1');
    return d;
  }
  const preload = figs => Promise.all(figs.filter(f => f && f.kind === 'vfig' && window.AtomicFig && AtomicFig.F && AtomicFig.F.vfig).map(f => AtomicFig.F.vfig.load(f.f)));
  function table(t, cls) {
    return h('table', { class: cls || null }, h('tr', {}, (t.head || []).map(c => rich(c, 'th'))), (t.rows || []).map(r => h('tr', {}, r.map(c => rich(c && typeof c === 'object' ? '' : c, 'td')))));
  }
  const dataTable = d => h('div', {}, d.caption ? rich(d.caption, 'p', { class: 'cd-small cd-muted' }) : null, table(d));

  /* ---------- answer space (brief 10.4): by question type and marks ---------- */
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const lines = k => h('div', { class: 'cd-lines', 'data-lines': k }, Array.from({ length: k }, () => h('i')));
  const ansLine = (label, unit) => h('div', { class: 'cd-ansl' }, label, h('em'), unit ? h('span', {}, ' ', unit, ' ', h('em', { style: 'min-width:14mm' })) : null);
  function answerSpace(q, mk, maths) {
    const t = q.type, out = [];
    switch (t) {
      case 'mcq': case 'multi': case 'tf': {
        const opts = t === 'tf' ? [{ t: 'True' }, { t: 'False' }] : q.options || [];
        const two = opts.length >= 4 && opts.every(o => String(o.t).length <= 30);
        out.push(h('ul', { class: 'cd-opts' + (two ? ' two' : '') }, opts.map((o, i) => h('li', {}, h('b', {}, 'ABCDEFGH'[i]), h('span', { class: 'cd-box' }), rich(o.t)))));
        break; }
      case 'num': out.push(lines(mk <= 1 ? 2 : clamp(Math.round(1 + mk * 1.5), 3, 7)), ansLine('Answer', q.unit && q.unit !== '×' && !q.bare ? 'unit' : '')); break;
      case 'expr': out.push(lines(mk <= 1 ? 2 : clamp(2 + 2 * mk, 4, 8)), ansLine(q.lhs ? q.lhs + ' =' : 'Answer')); break;
      case 'short': if (maths) out.push(lines(mk <= 1 ? 2 : 4)); out.push(ansLine('Answer')); break;
      case 'steps': out.push(lines(clamp(q.lines || 2 + 2 * mk, 4, 8)), ansLine('Answer')); break;
      case 'explain': out.push(lines(maths ? clamp(2 * mk + 1, 3, 8) : clamp(2 * (q.need || mk) + 1, 3, 6))); break;
      case 'para': if (q.frame) out.push(rich('Writing frame: ' + q.frame, 'p', { class: 'cd-small cd-muted' })); out.push(lines(clamp((q.sentences || [4])[0] * 2, 6, 10))); break;
      case 'cloze': break;   // the blanks are in the text
      case 'grid': { const tick = window.GradeCore && GradeCore.isTick ? GradeCore.isTick(q) : true, cols = tick ? q.cols : ['Answer (' + q.cols.join(' / ') + ')'];
        out.push(h('table', { class: 'cd-ws' }, h('tr', {}, h('th', {}, ''), cols.map(c => rich(c, 'th'))), q.rows.map(r => h('tr', {}, rich(r.l, 'th'), cols.map(() => h('td')))))); break; }
      case 'table': out.push(h('table', { class: 'cd-ws' }, h('tr', {}, q.head.map(c => rich(c, 'th'))), q.rows.map(r => h('tr', {}, r.map(c => c && typeof c === 'object' ? h('td') : rich(c, 'td')))))); break;
      case 'order': out.push(rich('Number the boxes 1–' + q.items.length + '.', 'p', { class: 'cd-small' }), h('ul', { class: 'cd-opts' }, shuffle(q.items, 'p' + q.id).map(t => h('li', {}, h('span', { class: 'cd-box' }), rich(t))))); break;
      case 'match': { const rs = shuffle(q.pairs.map(p => p.r), 'p' + q.id);
        out.push(h('table', { class: 'cd-match' }, q.pairs.map((p, i) => h('tr', {}, rich(p.l + '   •', 'td'), h('td', { style: 'width:14mm;border:0' }), rich('•   ' + 'ABCDEFGH'[i] + '  ' + rs[i], 'td'))))); break; }
      case 'label': { const keys = Object.keys(q.spots || {});
        out.push(rich('Labels: ' + shuffle(Object.values(q.spots), 'p' + q.id).join(' · '), 'p', { class: 'cd-small' }), h('div', { style: 'display:grid;grid-template-columns:1fr 1fr;gap:2mm 6mm' }, keys.map((k, i) => h('div', {}, `${i + 1}. `, h('span', { class: 'cd-ansl', style: 'display:inline' }, h('em', { style: 'min-width:50mm' })))))); break; }
      case 'scale': out.push(ansLine('Reading', 'unit')); break;
      case 'graph': if (q.table_rows) out.push(h('table', {}, h('tr', {}, rich(q.x.label, 'th'), rich(q.y.label, 'th')), q.table_rows.map(r => h('tr', {}, rich(r[0], 'td'), rich(r[1], 'td')))));
        out.push(h('div', { class: 'cd-graph', 'data-grid': '1', html: q.x && q.y && q.x.step && q.y.step ? axes(q.x, q.y) : grid(22, 14) }));
        if (q.follow) out.push(rich(q.follow.prompt, 'p'), lines(2)); break;
      case 'sim': out.push(h('table', { class: 'cd-ws' }, h('tr', {}, h('th', {}, 'Trial'), h('th', {}, 'Total magnification'), h('th', {}, 'Cells across the line')), [1, 2, 3].map(i => h('tr', {}, h('td', {}, i), h('td'), h('td')))), rich('Conclusion:', 'p'), lines(2)); break;
      default: out.push(lines(3));
    }
    return out;
  }
  // drawing grid as SVG lines: CSS background hairlines are dropped by some PDF/print engines
  const grid = (c, r) => `<svg class="cd-ax" viewBox="0 0 ${c * 5} ${r * 5}" xmlns="http://www.w3.org/2000/svg">${Array.from({ length: c + 1 }, (_, i) => `<line x1="${i * 5}" y1="0" x2="${i * 5}" y2="${r * 5}"/>`).join('')}${Array.from({ length: r + 1 }, (_, i) => `<line x1="0" y1="${i * 5}" x2="${c * 5}" y2="${i * 5}"/>`).join('')}<style>.cd-ax line{stroke:#999;stroke-width:.18}</style></svg>`;
  // scaled axes for a graph question (q.x / q.y: label, min, max, step), 2 small squares per step, as on the app's plotting grid
  function axes(X, Y) {
    const nx = Math.round((X.max - X.min) / X.step), ny = Math.round((Y.max - Y.min) / Y.step), u = 10, L = 17, T = 4, Wd = nx * u * 2 > 150 ? 150 : nx * u * 2, Ht = Math.min(80, ny * u * 2), sx = Wd / nx, sy = Ht / ny;
    let g = '';
    for (let i = 0; i <= nx * 2; i++) g += `<line x1="${L + i * sx / 2}" y1="${T}" x2="${L + i * sx / 2}" y2="${T + Ht}" class="${i % 2 ? 'mi' : 'ma'}"/>` + (i % 2 ? '' : `<text x="${L + i * sx / 2}" y="${T + Ht + 4.5}" text-anchor="middle">${+(X.min + i / 2 * X.step).toFixed(6)}</text>`);
    for (let j = 0; j <= ny * 2; j++) g += `<line x1="${L}" y1="${T + Ht - j * sy / 2}" x2="${L + Wd}" y2="${T + Ht - j * sy / 2}" class="${j % 2 ? 'mi' : 'ma'}"/>` + (j % 2 ? '' : `<text x="${L - 1.5}" y="${T + Ht - j * sy / 2 + 1.2}" text-anchor="end">${+(Y.min + j / 2 * Y.step).toFixed(6)}</text>`);
    return `<svg class="cd-ax" viewBox="0 0 ${L + Wd + 4} ${T + Ht + 14}" xmlns="http://www.w3.org/2000/svg"><style>.cd-ax line{stroke:#aaa;stroke-width:.15}.cd-ax .ma{stroke:#777;stroke-width:.25}.cd-ax text{font:4.8px Lexend,CamdayLexend,Arial;fill:#222}</style>${g}`
      + `<line x1="${L}" y1="${T + Ht}" x2="${L + Wd}" y2="${T + Ht}" style="stroke:#222;stroke-width:.4"/><line x1="${L}" y1="${T}" x2="${L}" y2="${T + Ht}" style="stroke:#222;stroke-width:.4"/>`
      + `<text x="${L + Wd / 2}" y="${T + Ht + 11.5}" text-anchor="middle">${esc(X.label)}</text><text transform="translate(4.5 ${T + Ht / 2}) rotate(-90)" text-anchor="middle">${esc(Y.label)}</text></svg>`;
  }
  function shuffle(a, seed) { return window.GradeCore && GradeCore.shuffle ? GradeCore.shuffle(a, seed) : a.slice(); }

  // one worksheet question: number | question + answer space | marks (fixed right column)
  function question(q, n, maths) {
    const mk = marksOf(q), body = h('div', { class: 'qb' }), t = q.type;
    if (t === 'cloze') body.append(rich(String(q.text || '').replace(/\{\d+\}/g, ' ______________ '), 'p'));
    const pr = cleanPrompt(q.prompt); if (t !== 'cloze' || pr) body.append(...paras(pr));
    if (q.ctx || q.data) { const cx = h('div', { class: 'cd-ctx' }, paras(q.ctx)); if (q.fig && t !== 'scale') cx.append(fig(q.fig) || ''); if (q.data) cx.append(dataTable(q.data)); body.prepend(cx); }
    else if (q.fig && t === 'label') { const f = fig(q.fig); const svg = f && f.querySelector('svg'); let a = {}; try { a = AtomicFig.get(q.fig).a || {}; } catch (e) { }
      if (svg) Object.keys(q.spots || {}).forEach((k, i) => { const [x, y] = a[k] || [0, 0]; svg.insertAdjacentHTML('beforeend', `<circle cx="${x}" cy="${y}" r="11" fill="#fff" stroke="#222" stroke-width="2"/><text x="${x}" y="${y + 5}" text-anchor="middle" font-size="13" font-weight="700">${i + 1}</text>`); });
      if (f) body.append(f); }
    // a picture sits beside the answer lines (they get shorter), so it does not add a block of empty paper
    else if (q.fig) body.append(fig(q.fig, t === 'mcq' || t === 'multi' ? 'sm' : ['num', 'expr', 'short', 'explain', 'steps'].includes(t) ? 'side' : '') || '');
    body.append(...answerSpace(q, mk, maths));
    return h('div', { class: 'cd-q', 'data-qid': q.id, 'data-marks': mk, 'data-type': t }, h('div', { class: 'n' }, n), body, h('div', { class: 'mk' }, `[${mk}]`));
  }

  // brief 10.3: picture labels print at 9 pt or more. Grow the picture up to a cap (beside answer lines 70 mm, in a question 100 mm, in notes 120 mm),
  // then draw the labels that are still small larger. Library pictures put 11-12 unit labels on a 480-unit canvas: 9 pt by growth alone would need ~140 mm.
  const PX9 = 12, MM = 96 / 25.4;   // 9 pt in CSS px; px per mm
  function fitFigs(root) {
    [...(root.matches('.cd-fig') ? [root] : []), ...root.querySelectorAll('.cd-fig')].forEach(box => {
      const svg = box.querySelector('svg'); if (!svg) return;
      const zoom = box.getBoundingClientRect().width / (box.offsetWidth || 1) || 1;   // the app may zoom A4 pages on small screens
      const eff = t => { const m = t.getScreenCTM(); return m ? parseFloat(getComputedStyle(t).fontSize) * Math.hypot(m.a, m.b) / zoom : 99; };
      const ts = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim()); if (!ts.length) return;
      const small = Math.min(...ts.map(eff)); if (!(small < PX9 - 0.05)) return;
      const avail = (box.parentElement.closest('.qb, .cd-ctx, .cd-body') || box.parentElement).clientWidth;
      const cap = Math.min(avail, (box.classList.contains('side') ? 70 : box.closest('.qb') ? 100 : 120) * MM), w = box.offsetWidth;
      const want = Math.min(cap, w * PX9 / small);
      if (want > w) { Object.assign(box.style, { maxWidth: 'none', width: want + 'px' }); svg.style.maxHeight = 'none'; }
      ts.forEach(t => { const e = eff(t); if (e < PX9 - 0.05) t.style.setProperty('font-size', parseFloat(getComputedStyle(t).fontSize) * PX9 / e + 'px', 'important'); });
      // larger labels can now touch their neighbours (line-end labels, legends): move the lower one down (or the upper one up) until they clear
      const R = t => t.getBoundingClientRect(), hit = (a, b) => a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 1 && b.top < a.bottom - 1;
      // a label that now runs past the canvas sideways: the picture leaves the side column (more width), then the canvas widens to hold it
      const off = () => { const b = svg.getBoundingClientRect(); return ts.some(t => { const r = R(t); return r.left < b.left - 0.5 || r.right > b.right + 0.5; }); };
      if (off() && box.classList.contains('side')) { box.classList.remove('side'); box.style.width = Math.min(avail, 100 * MM, w * PX9 / small) + 'px'; }
      if (off()) { const b = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal, k = vb && vb.width ? b.width / vb.width : 1,
        l = Math.max(0, b.left - Math.min(...ts.map(t => R(t).left))) / k + 2, r = Math.max(0, Math.max(...ts.map(t => R(t).right)) - b.right) / k + 2;
        if (vb && vb.width) svg.setAttribute('viewBox', `${vb.x - l} ${vb.y} ${vb.width + l + r} ${vb.height}`); }
      // always downward: pushing a label up lands it on the one above (sciTare 'tare' / 'only its mass'); past the bottom, the canvas grows instead
      ts.sort((a, b) => R(a).top - R(b).top).forEach((t, i) => ts.slice(0, i).forEach(u => { const a = R(u), r = R(t); if (!hit(a, r)) return;
        const k = Math.hypot(t.getScreenCTM().a, t.getScreenCTM().b) || 1, dy = (a.bottom - r.top + 1.5) / k;
        t.setAttribute('transform', `translate(0 ${dy}) ` + (t.getAttribute('transform') || ''));
        const over = (R(t).bottom - svg.getBoundingClientRect().bottom) / k, vb = svg.viewBox.baseVal;
        if (over > 0 && vb && vb.height) svg.setAttribute('viewBox', `${vb.x} ${vb.y} ${vb.width} ${vb.height + over + 2}`); }));
      box.dataset.fit = (box.offsetWidth / w).toFixed(2);
    });
  }
  /* ---------- pages ---------- */
  // blocks: [{ el, keep }] — keep: stays with the next block (headings). A block never splits; a block taller than a page has its answer lines
  // trimmed to fit. shortcut: no mid-question page split with a "continued" label; none of the pilot questions needs one, add it if check_docs flags a tall block.
  function paginate(blocks, o) {
    const doc = h('div', { class: 'cd-doc' }); (o.mount || document.body).append(doc);
    const pages = [];
    const newPage = () => { const pg = h('div', { class: 'cd-page' }), body = h('div', { class: 'cd-body' }); pg.append(body, h('div', { class: 'cd-foot' })); if (o.decorate) o.decorate(pg); doc.append(pg); pages.push(pg); return body; };
    const over = b => b.scrollHeight > b.clientHeight + 1;
    let body = newPage(); if (o.header) body.append(o.header);
    blocks.forEach((b, i) => {
      if (window.AtomicMath && o.maths) try { AtomicMath.typeset(b.el); } catch (e) { }
      body.append(b.el); fitFigs(b.el);
      if (!over(body)) return;
      // move this block (and the keep-with-next blocks just before it) to a new page, unless they already start the page
      const moving = [b.el]; let j = i - 1; while (j >= 0 && blocks[j].keep && blocks[j].el.parentNode === body) { moving.unshift(blocks[j].el); j--; }
      const first = body.firstElementChild === moving[0] || (o.header && body.firstElementChild === o.header && moving[0] === o.header.nextElementSibling);
      if (!first) { body = newPage(); body.append(...moving); }
      while (over(body)) { const ls = [...b.el.querySelectorAll('.cd-lines')].find(l => l.children.length > 2); if (!ls) break; ls.lastElementChild.remove(); ls.dataset.lines = ls.children.length; b.el.dataset.trimmed = '1'; }
    });
    if (o.end) { body.append(o.end); if (over(body)) o.end.remove(); }
    pages.forEach((pg, i) => {
      const f = pg.querySelector('.cd-foot');
      f.append(h('div', {}, h('b', {}, 'Camday'), ` · ${o.subject} Stage ${o.stage} · ${o.ref} · ${o.kind}`, o.note ? h('span', { class: 'cd-note' }, o.note) : null), h('div', { class: 'cd-pg' }, `Page ${i + 1} of ${pages.length}`));
    });
    doc.dataset.pages = pages.length;
    return doc;
  }
  function header(o, kind, extra) {
    const logo = o.logo ? h('img', { src: o.logo, alt: 'Camday' }) : [h('i'), 'CAMDAY'];
    return h('div', {}, h('div', { class: 'cd-head' },
      h('div', {}, h('div', { class: 'cd-brand' }, logo), h('div', { class: 'cd-title' }, `${o.sec.id} ${o.sec.title}`)),
      h('div', {}, h('div', { class: 'cd-kind' }, kind), h('div', { class: 'cd-sub' }, `${o.subject} · Stage ${o.stage}`, h('br'), `Unit ${o.unit.n} · ${o.unit.title}`))), extra || null);
  }
  const base = (o, kind) => ({ mount: o.mount, decorate: o.decorate, maths: o.maths, subject: o.subject, stage: o.stage, ref: `Lesson ${o.sec.id}`, kind, note: o.note });
  // the list the worksheet and the solutions share: the lesson's Practice list in level order (same as web/app.js wsQs)
  const items = o => o.items || PracticeLevels.practiceList(o.sec).filter(x => !o.level || x.lvl === o.level);
  function byLevel(list) { const g = []; list.forEach((x, i) => { const k = x.lvl || ''; if (!g.length || g[g.length - 1].k !== k) g.push({ k, xs: [] }); g[g.length - 1].xs.push({ q: x.q, n: i + 1 }); }); return g; }
  const lvlHead = (k, xs) => h('div', { class: 'cd-lvl', 'data-level': k }, h('b', {}, `Section ${SECT[k]} · ${LEVEL[k]}`), h('span', {}, `Questions ${xs[0].n}–${xs[xs.length - 1].n} · ${xs.reduce((a, x) => a + marksOf(x.q), 0)} marks`));
  const minutes = n => Math.max(15, Math.ceil(n * 2.5 / 5) * 5);   // = the old worksheet's suggested time

  /* ---------- 1. Practice worksheet (brief 10) ---------- */
  function worksheet(o) {
    ensureCss(); const list = items(o), tot = list.reduce((a, x) => a + marksOf(x.q), 0), kind = 'Practice Worksheet' + (o.level ? ' · ' + LEVEL[o.level] : '');
    const hd = header(o, kind, h('div', {},
      h('div', { class: 'cd-fields' }, h('span', {}, h('b', {}, 'Name'), o.learner || ''), h('span', {}, h('b', {}, 'Date'), o.date || ''), h('span', {}, h('b', {}, 'Score'), `     / ${tot}`), h('span', {}, h('b', {}, 'Time'), `${minutes(list.length)} min`)),
      h('p', { class: 'cd-instr' }, `Answer all ${list.length} questions in the spaces provided. Show your working. The marks for each question are shown in brackets [ ].` + (list[0] && list[0].lvl ? ' The questions go from Easy (Section A) to Challenge (Section D).' : ''))));
    const blocks = [];
    byLevel(list).forEach(g => { if (g.k) blocks.push({ el: lvlHead(g.k, g.xs), keep: true }); g.xs.forEach(x => blocks.push({ el: question(x.q, x.n, o.maths) })); });
    return paginate(blocks, Object.assign(base(o, kind), { header: hd, end: h('p', { class: 'cd-end' }, `End of worksheet · ${list.length} questions · ${tot} marks`) }));
  }

  /* ---------- 2. Worked solutions & mark scheme (brief 13), or the short answer key ---------- */
  // mark-scheme rows come only from explicit tags: "Step 1 (M1): …" or "… (A1)." — one tag per row; "Check …" and untagged lines never get a mark.
  // Tags that do not add up to the question's marks: no table (the steps and a total line are shown instead). Rubric points: 1 mark each.
  const TAG = /\(([MABC])(\d)\)/g;
  function tagged(q) {
    const src = [].concat(q.model || []).join('\n'), text = TAG.test(src) ? src : String(q.reason || ''); TAG.lastIndex = 0;
    const segs = text.split(/\n|;\s*(?=Step\b)/).flatMap(sentences), rows = [], rest = [];
    segs.forEach(g => {
      const tags = [...g.matchAll(TAG)];
      if (tags.length !== 1 || /^(check|common (mistake|error))/i.test(g)) { if (!tags.length && !/^common (mistake|error)/i.test(g)) rest.push(g); return; }
      rows.push([g.replace(/^Step \d+\s*\([MABC]\d\)\s*[:.]?\s*/i, '').replace(/\s*\([MABC]\d\)\s*([.;:]?)\s*$/, '$1').replace(TAG, '').trim(), tags[0][1] + tags[0][2], +tags[0][2]]);
    });
    return { rows, rest, total: rows.reduce((a, r) => a + r[2], 0), bad: segs.some(g => [...g.matchAll(TAG)].length > 1) };
  }
  function markRows(q, mk, maths) {
    const t = tagged(q);
    if (t.rows.length && t.total === mk && !t.bad) return { rows: t.rows.map(r => [r[0], r[1]]), note: '', rest: t.rest, src: 'tag' };
    if (q.rubric && q.rubric.length) {
      const n = q.rubric.length, need = q.need || n;
      return { rows: q.rubric.map(r => [r.pt, maths ? '1' : 'B1']), note: need < n ? `Award 1 mark for each point, up to ${need} marks (any ${need} of ${n}).` : '', rest: [], src: 'rubric' };
    }
    return null;
  }
  // answers in the same style as the question text: spaces round + and =, a real minus sign ("10x+14" → "10x + 14", "-1" → "−1")
  const fmt = t => String(t).replace(/-/g, '−').replace(/\s*([+=<>≤≥])\s*/g, ' $1 ').replace(/([^\s(=,^])\s*−\s*/g, '$1 − ').replace(/\s+/g, ' ').trim();
  // (a grid row label ending in '.' gave '.:')
  const answerOf = (q, maths) => { const a = (window.GradeCore ? GradeCore.answerText(q) : '').replace(/\.: /g, ': '); return q.type === 'expr' || q.type === 'num' || (maths && q.type === 'short') ? fmt(a) : a; };
  function mistakesOf(q) {
    const out = (q.errs || []).filter(e => e.fb).map(e => `${typeof e.v === 'number' || q.type === 'expr' ? fmt(e.v) : e.v} – ${e.fb}`);
    (q.options || []).filter(x => !x.ok && x.fb).slice(0, 2).forEach(x => out.push(`${x.t} – ${x.fb}`));
    sentences(q.reason).filter(s => /^common (mistake|error)/i.test(s)).forEach(s => out.push(s.replace(/^common (mistake|error)s?:?\s*/i, '')));
    return out.slice(0, 3);
  }
  function solution(q, n, lvl, o) {
    const mk = marksOf(q), ans = answerOf(q, o.maths);
    const work = [].concat(q.model || []).filter(Boolean), why = sentences(q.reason).filter(s => !/^common (mistake|error)/i.test(s));
    const steps = work.length > 1 ? work : work.length ? sentences(work[0]) : why;
    const alt = (q.accept || []).slice(1).filter(a => !isPattern(a));
    const ms = o.full ? markRows(q, mk, o.maths) : null, mist = o.full ? mistakesOf(q) : [], long = String(ans).length > 60;
    const el = h('div', { class: 'cd-sol', 'data-qid': q.id, 'data-marks': mk, 'data-answer': ans ? '1' : '0' },
      h('div', { class: 'sh' }, h('b', {}, `Question ${n}`), h('span', {}, `${lvl ? LEVEL[lvl] + ' · ' : ''}${mk} mark${mk > 1 ? 's' : ''}`)),
      h('p', { class: 'qt' }, rich(cleanPrompt(q.prompt || q.text))),
      // a long model answer is not boxed, and is not printed again when its steps (or the mark scheme rows) say the same
      long && o.full && o.maths && (steps.length > 1 || ms) ? null : h('p', {}, h('span', { class: 'cd-lbl', style: 'display:inline;margin-right:2mm' }, o.maths || !long ? 'Answer' : 'Model answer'), rich(ans, 'span', { class: long ? '' : 'cd-ans' })));
    // Science working (not explain) prints as numbered steps above the marking points, never as one paragraph; '1 mark each' notes are for the author
    const norm = x => String(x).toLowerCase().replace(/^step \d+\s*[.:]?/, '').replace(/[^a-z0-9]/g, ''), inRows = x => ms && ms.rows.some(r => norm(r[0]).includes(norm(x)) || norm(x).includes(norm(r[0])));
    let sciSteps = !o.maths && q.type !== 'explain' ? why.filter(x => !/^\d+ marks?\b|^1 point:/i.test(x)) : [];
    if (sciSteps.every(inRows)) sciSteps = [];   // the marking points already say it: no second copy
    const showSteps = (!ms && steps.length > 1 && (o.maths || q.type !== 'explain')) || sciSteps.length > 1;
    if (o.full && showSteps) el.append(h('ol', { class: 'cd-steps' }, (sciSteps.length > 1 ? sciSteps : steps).map(s => rich(s.replace(/^Step \d+\s*(\([MABC]\d\))?[.:]?\s*/i, ''), 'li'))));
    else if (o.full && !o.maths && why.length && q.type !== 'explain' && !(ms && why.filter(x => !/^\d+ marks?\b|^1 point:/i.test(x)).every(inRows))) el.append(rich(why.join(' '), 'p', { class: 'cd-small' }));
    else if (o.full && !o.maths && q.type === 'explain' && !ms && why.length && why.join(' ') !== work.join(' ')) el.append(h('p', { class: 'cd-small' }, h('b', {}, 'Why: '), rich(why.join(' '))));
    if (ms) el.append(h('table', { class: 'cd-ms' }, h('tr', {}, h('th', {}, o.maths ? 'Mark scheme' : 'Marking points'), h('th', {}, 'Marks')), ms.rows.map(r => h('tr', { 'data-src': ms.src }, rich(r[0], 'td'), h('td', {}, r[1]))),
      h('tr', { class: 'tot' }, h('td', {}, 'Total' + (ms.note ? ' — ' + ms.note : '')), h('td', {}, String(mk)))));
    if (o.full && ms && ms.rest.length) el.append(h('p', { class: 'cd-small cd-muted' }, rich(ms.rest.join(' '))));   // e.g. the "Check …" line: shown, never marked
    if (o.full && !ms && mk >= 2) el.append(h('p', { class: 'cd-small' }, h('b', {}, `Total: ${mk} marks`), ' for a fully correct answer with working.'));
    if (alt.length) el.append(h('p', { class: 'cd-small' }, h('b', {}, 'Also accept: '), alt.join(' · ')));
    if (mist.length) el.append(h('div', { class: 'cd-mist cd-small' }, h('span', { class: 'cd-lbl' }, 'Common mistakes'), mist.map(m => rich(m, 'p'))));
    return el;
  }
  // 1-mark questions with a short answer go in one compact table, so the length follows the marks (brief 13: no mechanical long solutions)
  function quickRows(xs, o) {
    return h('table', { class: 'cd-quick' }, h('tr', {}, h('th', {}, 'Q'), h('th', {}, 'Answer'), h('th', {}, o.full ? 'Why' : '')),
      xs.map(x => h('tr', { 'data-qid': x.q.id, 'data-marks': 1, 'data-answer': '1' }, h('td', {}, x.n), rich(answerOf(x.q, o.maths), 'td'), rich(o.full ? sentences(x.q.reason).filter(s => !/^common/i.test(s)).join(' ') : '', 'td', { class: 'cd-small' }))));
  }
  function solutions(o) {
    ensureCss(); const list = items(o), kind = o.full ? 'Worked Solutions & Mark Scheme' : 'Answer Key';
    const blocks = [];
    byLevel(list).forEach(g => {
      if (g.k) blocks.push({ el: lvlHead(g.k, g.xs), keep: true });
      let run = [];
      const flush = () => { for (let i = 0; i < run.length; i += 8) blocks.push({ el: quickRows(run.slice(i, i + 8), o) }); run = []; };
      g.xs.forEach(x => { const q = x.q, short = marksOf(q) <= 1 && !q.rubric && (!o.full || mistakesOf(q).length === 0) && String(GradeCore.answerText(q)).length < 70;
        if (short || !o.full) run.push(x); else { flush(); blocks.push({ el: solution(q, x.n, g.k, o) }); } });
      flush();
    });
    const hd = header(o, kind, h('p', { class: 'cd-instr' }, o.full ? 'Mark your worksheet with a different coloured pen. M1 = method mark, A1 = accuracy mark (it depends on the method marks before it). One-mark answers are in the short tables.' : 'Check your answers, then read the worked solutions for anything you got wrong.'));
    return paginate(blocks, Object.assign(base(o, kind), { header: hd, end: h('p', { class: 'cd-end' }, `End of ${o.full ? 'worked solutions' : 'answer key'}`) }));
  }

  /* ---------- 3. Lesson notes (brief 11): adapted to the lesson's own blocks, condensed in the renderer ---------- */
  const FILLER = [/\s*Try it before you read on\.?/gi, /\s*Think about it( first)?\.?/gi, /\s*Read on to find out\.?/gi, /\s*Let'?s (see|find out)[^.]*\.?/gi, /^Find the first wrong line\.?$/i];
  const trim = t => FILLER.reduce((s, r) => s.replace(r, ''), String(t || '')).trim();
  const CMD = { Calculate: 'work out a value; show your working', 'Work out': 'calculate an answer; show your working', 'Show that': 'give every step that leads to the stated result', Explain: 'give reasons, using the science or maths behind it',
    Describe: 'say what happens or what something is like; no reason needed', Suggest: 'use what you know in a new situation; more than one answer may be right', Predict: 'say what will happen, with a reason if asked',
    Compare: 'give a similarity or a difference, for both things', State: 'give a short answer, no reason needed', Identify: 'name or pick out the right item', Evaluate: 'judge the strengths and weaknesses, then conclude',
    Estimate: 'give a sensible approximate value', Expand: 'multiply out the brackets', Simplify: 'collect like terms to write it more simply', Solve: 'find the value(s) of the letter(s) that make it true', Sketch: 'draw the shape and main features, not to scale', Plot: 'mark the points accurately on the grid' };
  function commandWords(sec) {
    const c = {}; PracticeLevels.practiceList(sec).forEach(x => { const p = cleanPrompt(x.q.prompt); Object.keys(CMD).forEach(k => { if (new RegExp('(^|[.?!]\\s+)' + k + '\\b').test(p)) c[k] = (c[k] || 0) + 1; }); });
    return Object.entries(c).sort((a, b) => b[1] - a[1]).slice(0, 6).map(([k]) => [k, CMD[k]]);
  }
  const SCI_WORK = /investigat|experiment|fair test|variable|measur|result|reliab|accura|precis|repeat|data|graph|test for|conclu|predict/i;
  function exampleBlock(b, n) {
    const el = h('div', { class: 'cd-ex' }, h('span', { class: 'cd-lbl' }, `Worked example ${n} · ${b.t}`));
    b.p && b.p.map(trim).filter(Boolean).forEach(p => el.append(rich(p, 'p')));
    if (b.q) el.append(rich(b.q, 'p', { class: 'q' }));
    if (b.fig) el.append(fig(b.fig) || '');
    if (b.table) el.append(table(b.table));
    if (b.steps) el.append(h('div', { class: 'cd-work' }, b.steps.map(s => [rich(s[0], 'span'), rich(s[1] || '', 'span', { class: 'nt' })])));
    if (b.a) el.append(h('p', {}, h('span', { class: 'cd-lbl', style: 'display:inline;margin-right:2mm' }, 'Answer'), rich(b.a, 'span', { class: 'cd-ans' }), b.check ? h('span', { class: 'cd-chk' }, '   Check: ', rich(b.check)) : null));
    return el;
  }
  function ideaBlock(b) {
    const el = h('div', { class: 'cd-ex' }, rich(b.t, 'div', { class: 'cd-h3' }));
    const ps = (b.p || []).map(trim).filter(Boolean);
    if (b.k === 'method' && ps.length && ps.every(p => /^Step \d/i.test(p))) el.append(h('div', { class: 'cd-formula' }, h('span', { class: 'lbl' }, 'Method'), h('ol', { class: 'cd-steps' }, ps.map(p => rich(p.replace(/^Step \d+[.:]\s*/i, ''), 'li')))));
    else ps.forEach(p => el.append(rich(p, 'p')));
    if (b.fig) el.append(fig(b.fig, 'wide') || '');
    if (b.table) el.append(table(b.table));
    // the bold rule of an idea ("**4(n + 3) = 4n + 12**") becomes the formula box
    const p2 = (b.p2 || []).map(trim).filter(Boolean), rule = p2.find(p => /\*\*[^*]*[=→][^*]*\*\*/.test(p));
    p2.filter(p => p !== rule).forEach(p => el.append(rich(p, 'p')));
    if (rule) el.append(h('div', { class: 'cd-formula' }, h('span', { class: 'lbl' }, 'Key rule'), rich(rule, 'p')));
    if (b.given || b.find) el.append(h('p', { class: 'cd-small' }, [['What we know', b.given], ['What we need', b.find], ['Plan', b.plan]].filter(x => x[1]).map(x => [h('b', {}, x[0] + ': '), rich(x[1]), ' '])));
    return el;
  }
  function notes(o) {
    ensureCss(); const sec = o.sec, B = (sec.lesson || sec.read || []).map(b => Object.assign({}, b)), book = o.book || {}, sci = !o.maths;
    const blocks = [], add = (el, keep) => el && blocks.push({ el, keep: !!keep }),
      // a key idea flows paragraph by paragraph (its title stays with the first part), so a big picture does not leave half a page empty
      flow = el => [...el.children].forEach((c, i, a) => add(c, i === 0 && a.length > 1)), head = (t, sub) => add(h('div', { class: 'cd-h' }, t, sub ? h('small', {}, sub) : null), true);
    const tries = [], mistakes = [], tips = [], examples = [], exam = [], concepts = [], work = [], uses = [], exts = []; let summary = null, hook = null, method = null;
    B.forEach(b => {
      if (b.qq) tries.push(b.qq);
      switch (b.k) {
        case 'hook': hook = hook || b; break;
        case 'try': break;   // its question joins "Check your understanding"; the prompt words are not repeated
        case 'error': mistakes.push(b); break;
        case 'mistake': mistakes.push(b); break;
        case 'tip': tips.push(b); break;
        case 'summary': summary = b; break;
        case 'method': if (!method) method = b; else concepts.push(b); break;
        case 'example': (/exam|show that|real|problem/i.test(b.t) ? exam : examples).push(b); break;
        case 'use': uses.push(b); break;
        case 'ext': exts.push(b); break;   // Extension Box: beyond the stage, set apart and marked as optional
        default: if (/beyond the curriculum|preparing for igcse|^extension/i.test(b.t)) exts.push(b); else if (/mistake|misconception/i.test(b.t)) mistakes.push(b); else if (/exam (skill|tip)/i.test(b.t)) tips.push(b); else (sci && SCI_WORK.test(b.t) && b !== B[1] ? work : concepts).push(b);
      }
    });
    // page 1: what, why, words, the main idea
    const objs = (sec.objs || []).map(k => (o.objectives || {})[k]).filter(Boolean);
    const intro = h('div', {}, hook ? rich(trim((hook.p || [])[0]), 'p', { class: 'cd-lead' }) : null,
      objs.length ? [h('span', { class: 'cd-lbl' }, 'In this lesson you will'), h('ul', { class: 'cd-obj' }, objs.map(x => rich(x.t.replace(/\.$/, ''), 'li')))] : null);
    add(intro);
    if ((book.keys || []).length) { head('Key words'); add(h('table', { class: 'cd-vocab' }, book.keys.map(k => h('tr', {}, rich(k[0], 'td'), rich(k[1], 'td'))))); }
    head(sci ? 'Key concepts' : 'Understand the concept');
    concepts.forEach(b => flow(ideaBlock(b)));
    if (method) { head('Learn the method'); add(ideaBlock(method)); }
    let n = 0;
    if (examples.length) { if (!method) head('Learn the method'); examples.forEach(b => add(exampleBlock(b, ++n))); }
    if (sci && work.length) { head('Thinking and working scientifically'); work.forEach(b => flow(ideaBlock(b))); }
    if (uses.length || exam.length) { head(sci ? 'Apply it' : 'Apply your knowledge'); uses.forEach(b => add(ideaBlock(b))); exam.forEach(b => add(exampleBlock(b, ++n))); }
    if (mistakes.length || tips.length) {
      head('Avoid common mistakes');
      mistakes.forEach(b => {
        const el = h('div', { class: 'cd-mist' }, h('span', { class: 'cd-lbl' }, 'Common mistake · ' + b.t));
        if (b.k === 'error' && b.lines) {
          if (b.q) el.append(rich(b.q, 'p', { class: 'q' }));
          el.append(h('div', { class: 'cd-wrong' }, h('div', { class: 'x' }, h('span', { class: 'cd-lbl' }, '✗ Incorrect'), b.lines.map((l, i) => rich(l, 'div', { class: i === b.bad ? 'bad' : '' }))),
            h('div', { class: 'ok' }, h('span', { class: 'cd-lbl' }, '✓ Correct'), b.lines.slice(0, b.bad).map(l => rich(l, 'div')), (b.fix || []).map(f => rich(f[0], 'div')))));
          if (b.why) el.append(rich(b.why, 'p', { class: 'cd-small' }));
        } else (b.p || []).map(trim).filter(Boolean).forEach(p => el.append(rich(p, 'p')));
        add(el);
      });
      tips.forEach(b => add(h('div', { class: 'cd-tip' }, h('span', { class: 'cd-lbl' }, 'Exam tip · ' + b.t), (b.p || []).map(trim).filter(Boolean).map(p => rich(p, 'p')))));
    }
    const cw = commandWords(sec);
    if (cw.length) { head('Command words in this lesson'); add(h('table', { class: 'cd-cmd' }, cw.map(c => h('tr', {}, h('td', {}, c[0]), h('td', {}, c[1]))))); }
    if (tries.length) {
      head('Check your understanding', 'answers at the end of this page');
      const qs = tries.slice(0, 4);
      add(h('div', {}, h('ol', { style: 'margin:0 0 1mm;padding-left:5mm' }, qs.map(q => h('li', { style: 'margin:0 0 1mm' }, rich(cleanPrompt(q.prompt)), (q.options || []).length ? h('span', { class: 'cd-small cd-muted' }, '  (' + q.options.map((x, i) => 'ABCDEFGH'[i] + ' ' + x.t).join(' · ') + ')') : null))),
        h('p', { class: 'cd-small cd-muted' }, 'Answers: ', qs.map((q, i) => `${i + 1}) ${GradeCore.answerText(q)}`).join('   '))));
    }
    add(quickRevisionBlock(summary, book), false);
    // optional content beyond the stage goes last, so it never pushes the lesson's own pages apart
    exts.forEach(b => { const el = ideaBlock(b); el.className = 'cd-extn'; el.prepend(h('span', { class: 'cd-lbl' }, 'Extension · optional, beyond this stage')); add(el); });
    return paginate(blocks, Object.assign(base(o, 'Lesson Notes'), { header: header(o, 'Lesson Notes') }));
  }

  /* ---------- 4. Quick revision and unit summary (from the lesson's summary block and "Can I …?" checklist) ---------- */
  function quickRevisionBlock(summary, book) {
    const pts = (summary && summary.p) || [], chk = (book && book.check) || [];
    if (!pts.length && !chk.length) return null;
    return h('div', { class: 'cd-rev', 'data-part': 'quick-revision' }, h('span', { class: 'cd-lbl' }, 'Quick revision'),
      pts.length ? h('ul', {}, pts.map(p => rich(p, 'li'))) : null,
      chk.length ? [h('span', { class: 'cd-lbl', style: 'margin-top:2mm' }, 'Self-check'), h('ul', { class: 'cd-self' }, chk.map(c => h('li', {}, h('span', { class: 'cd-box' }), rich(String(c).replace(/^Can I /, 'I can ').replace(/\?$/, '.')))))] : null);
  }
  function quickRevision(o) {
    ensureCss(); const B = o.sec.lesson || o.sec.read || [], summary = B.find(b => b.k === 'summary');
    const blocks = [{ el: quickRevisionBlock(summary, o.book) }];
    const keyIdeas = B.filter(b => b.k === 'idea' && (b.table || b.fig)).slice(0, 2).map(ideaBlock); keyIdeas.forEach(el => blocks.push({ el }));
    return paginate(blocks.filter(b => b.el), Object.assign(base(o, 'Quick Revision'), { header: header(o, 'Quick Revision') }));
  }
  function unitSummary(o) {   // o.unitData = the unit JSON, o.books = { sid: book }
    ensureCss(); const U = o.unitData, blocks = [];
    U.sections.filter(s => s.lesson || s.read).forEach(s => {
      blocks.push({ el: h('div', { class: 'cd-h' }, `${s.id} ${s.title}`), keep: true });
      const B = s.lesson || s.read, sm = B.find(b => b.k === 'summary'); blocks.push({ el: quickRevisionBlock(sm, (o.books || {})[s.id]) || h('p', {}, '') });
    });
    const sec = { id: 'Unit ' + U.unit.n, title: 'Unit summary' };
    return paginate(blocks, Object.assign(base(Object.assign({}, o, { sec }), 'Unit Summary'), { ref: `Unit ${U.unit.n}`, header: header(Object.assign({}, o, { sec: { id: '', title: U.unit.title } }), 'Unit Summary') }));
  }

  // what a rendered document holds, for tools/check_docs.py (ids in order, marks, answer present, figures drawn, trimmed answer space)
  function manifest(doc) {
    const q = [...doc.querySelectorAll('[data-qid]')].map(e => ({ id: e.dataset.qid, marks: +e.dataset.marks || 0, answer: e.dataset.answer !== '0', lines: [...e.querySelectorAll('.cd-lines')].reduce((a, l) => a + l.children.length, 0), type: e.dataset.type || '', trimmed: !!e.dataset.trimmed, grid: !!e.querySelector('[data-grid] svg line'), figs: e.querySelectorAll('.cd-fig').length, steps: e.querySelectorAll('.cd-steps li').length, ms: [...e.querySelectorAll('.cd-ms tr:not(.tot)')].filter(tr => tr.dataset.src).map(tr => ({ t: tr.firstElementChild.textContent, src: tr.dataset.src })) }));
    const pages = [...doc.querySelectorAll('.cd-page')], pt = 72 / 96;
    const box = f => { const pg = f.closest('.cd-page'), r = f.getBoundingClientRect(), p = pg.getBoundingClientRect(); return { page: pages.indexOf(pg) + 1, x0: (r.left - p.left) * pt, top: (r.top - p.top) * pt, x1: (r.right - p.left) * pt, bottom: (r.bottom - p.top) * pt }; };
    const figs = [...doc.querySelectorAll('.cd-fig')].map(f => ({ fig: f.dataset.fig, ok: !f.dataset.missing && !!f.querySelector('svg *, img'), empty: !!f.querySelector('.vfig[data-f]'), fit: +f.dataset.fit || 1, box: box(f) }));
    const grids = [...doc.querySelectorAll('.cd-graph')].map(box);
    return { pages: +doc.dataset.pages, questions: q, figs, grids };
  }
  // pages are measured: wait for the fonts first, or a late font swap overfills pages that were measured with the fallback font
  const ready = () => { ensureCss(); return Promise.all(['400', '600'].flatMap(w => [`${w} 11pt Lexend`, `${w} 11pt CamdayLexend`]).map(f => document.fonts.load(f).catch(() => null))).then(() => document.fonts.ready); };
  return { LIVE, enabled, ready, fitFigs, CSS, ensureCss, h, md, fig, preload, question, answerSpace, solution, paginate, worksheet, solutions, notes, quickRevision, unitSummary, manifest, marksOf, isPattern, LEVEL };
})();
