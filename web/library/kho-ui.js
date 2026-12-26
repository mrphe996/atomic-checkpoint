/* Library website: Kho hình (the store: search, filters, pages, one variant) and Thử tương tác (try a variant as a learner).
   Uses the helpers app.js passes in (h, fold, M). Only the previews on the current page are drawn. */
window.KhoUI = (function () {
  let U; const st = { q: '', subject: '', stage: '', fam: '', kind: '', status: 'counted', page: 0 }, cache = {};
  const load = async id => cache[id] = cache[id] || await (await fetch(`kho/${id}.json`, { cache: 'no-store' })).json();
  const KIND_VI = { input: 'nhập đáp án', tap: 'chọn trong tranh', choice: 'chọn đáp án', order: 'sắp xếp trình tự', 'drag-level': 'kéo mực nước', 'drag-point': 'kéo điểm', 'drag-shape': 'kéo hình', 'drag-marker': 'kéo vạch đo', 'tap-tick': 'chạm vạch' };
  const kinds = f => f.interact ? [f.interact.kind, f.interact.also].filter(Boolean) : [];

  async function store(H) {
    U = H; const { h, M } = U; M.innerHTML = '';
    const S = await (await fetch('kho/summary.json', { cache: 'no-store' })).json(), F = Object.values(CamKho.FAM);
    const tile = (label, n, act) => h('button', { class: 'stat' + (act ? '' : ' plain'), onclick: act || null }, h('b', {}, (n || 0).toLocaleString('vi-VN')), h('span', {}, label));
    const go = (patch) => () => { Object.assign(st, patch, { page: 0 }); draw(); };
    M.append(h('h1', {}, 'Kho hình CamDay'),
      h('p', { class: 'muted' }, 'Mỗi biến thể có ID, cấu hình để vẽ lại, đã được render một lần để kiểm tra và loại bản trùng (cùng điểm ảnh), và có mục đích học tập riêng. Bản xem trước được vẽ lại khi mở trang.'),
      h('div', { class: 'stats' }, tile('hình gốc', S.base, () => { location.hash = '#/assets'; }), tile('cảnh hoàn chỉnh', S.scenes, () => { location.hash = '#/'; }), tile('biến thể đã render', S.variants, go({ status: 'counted' })),
        tile('bản trùng bị loại', S.dupes, go({ status: 'dupes' })), tile('lỗi render', S.failed, go({ status: 'failed' })), tile('đã kiểm tra (máy)', S.checked, go({ status: 'counted' })), tile('đã duyệt học thuật', S.approved, null),
        h('div', { class: 'stat goal' }, h('b', {}, `${Math.round(100 * S.variants / S.goal)}%`), h('span', {}, `của mốc ${S.goal.toLocaleString('vi-VN')}`))),
      h('div', { class: 'filters', id: 'kf' }), h('div', { id: 'kt' }));
    const sel = (k, label, opts) => h('label', {}, label, h('select', { onchange: e => { st[k] = e.target.value; st.page = 0; draw(); } }, h('option', { value: '' }, 'Tất cả'), ...opts.map(([v, t]) => h('option', { value: v, selected: st[k] === String(v) }, t))));
    $('#kf').append(h('input', { type: 'search', value: st.q, placeholder: 'Tìm tiếng Việt / English: nhiệt kế, map, circuit, phân số…', 'aria-label': 'Tìm', oninput: e => { st.q = e.target.value; st.page = 0; clearTimeout(st.tm); st.tm = setTimeout(draw, 250); } }),
      sel('subject', 'Môn', [['Maths', 'Maths'], ['Science', 'Science'], ['ESL', 'ESL']]), sel('stage', 'Stage', [...Array(9)].map((_, i) => [String(i + 1), 'Stage ' + (i + 1)])),
      sel('fam', 'Nhóm hình', F.filter(f => f.kind !== 'asset').map(f => [f.id, f.title.vi])), sel('kind', 'Dạng tương tác', Object.entries(KIND_VI)),
      h('label', {}, 'Trạng thái', h('select', { onchange: e => { st.status = e.target.value; st.page = 0; draw(); } }, ...[['counted', 'Đã render, được tính'], ['dupes', 'Trùng, bị loại'], ['failed', 'Lỗi render'], ['approved', 'Đã duyệt học thuật']].map(([v, t]) => h('option', { value: v, selected: st.status === v }, t)))));
    draw();
  }
  const $ = s => document.querySelector(s);
  async function draw() {
    const { h, fold } = U, T = $('#kt'); if (!T) return; T.innerHTML = 'Đang tải…';
    const q = fold(st.q).split(/\s+/).filter(Boolean), F = Object.values(CamKho.FAM).filter(f => f.kind !== 'asset' && (!st.subject || f.subject === st.subject) && (!st.stage || f.stages.includes(+st.stage)) && (!st.fam || f.id === st.fam) && (!st.kind || kinds(f).includes(st.kind)));
    const rows = [];
    for (const f of F) { const famText = fold([f.id, f.title.en, f.title.vi, f.topic, f.context.en, f.context.vi, f.action.en, f.action.vi].join(' ')); const K = await load(f.id), all = CamKho.list(f.id);
      const idx = st.status === 'dupes' ? K.dupes.map(d => d[0]) : st.status === 'failed' ? K.bad.map(d => d[0]) : st.status === 'approved' ? [] : K.hash.map((x, i) => x ? i : -1).filter(i => i >= 0);
      for (const i of idx) { if (q.length && !q.every(w => famText.includes(w) || fold(f.purpose(all[i])).includes(w))) continue; rows.push([f, i]); } }
    const N = 24, pages = Math.max(1, Math.ceil(rows.length / N)), P = Math.min(st.page, pages - 1); T.innerHTML = '';
    T.append(h('p', {}, `${rows.length.toLocaleString('vi-VN')} biến thể`));
    const g = h('div', { class: 'kgrid' }); T.append(g);
    rows.slice(P * N, P * N + N).forEach(([f, i]) => { const p = CamKho.list(f.id)[i], c = h('a', { class: 'kcard', href: `#/v/${encodeURIComponent(CamKho.vid(f, p))}` }); c.innerHTML = CamKho.svg(f.id, p, 'teacher');
      c.append(h('div', { class: 'meta' }, h('b', {}, f.title.vi), h('span', { class: 'muted' }, f.purpose(p)), h('code', {}, CamKho.vid(f, p)))); g.append(c); });
    T.append(h('div', { class: 'ctrl' }, h('button', { disabled: P === 0, onclick: () => { st.page = P - 1; draw(); scrollTo(0, 0); } }, 'Trang trước'), h('span', {}, `Trang ${P + 1} / ${pages.toLocaleString('vi-VN')}`), h('button', { disabled: P >= pages - 1, onclick: () => { st.page = P + 1; draw(); scrollTo(0, 0); } }, 'Trang sau')));
  }

  /* one variant: its id, configuration, purpose, how it can be used interactively, its render record */
  async function variant(H, vid) {
    U = H; const { h, M } = U; M.innerHTML = ''; const m = /^([a-z0-9-]+)@(\d+):(.+)$/.exec(vid), f = m && CamKho.FAM[m[1]];
    if (!f) { M.append(h('p', {}, 'Không có biến thể ' + vid)); return; }
    const i = f.dims ? f.index(Object.fromEntries(f.dims.map((d, k) => [d.k, d.values.find(v => String(v.v) === m[3].split('.')[k])?.v]))) : CamKho.list(f.id).findIndex(p => f.key(p) === m[3]), p = i >= 0 ? CamKho.at(f.id, i) : null, K = await load(f.id);
    if (!p) { M.append(h('p', {}, 'Không có biến thể ' + vid)); return; }
    let mode = 'student'; const pic = h('div', { class: 'kbig' }), paint = () => { pic.innerHTML = CamKho.svg(f.id, p, mode); };
    const dup = K.dupes.find(d => d[0] === i), bad = K.bad.find(d => d[0] === i);
    M.append(h('p', { class: 'crumb' }, h('a', { href: f && f.kind === 'asset' ? '#/assets' : '#/kho' }, f && f.kind === 'asset' ? 'Về hình rời' : 'Về kho hình'), ' · ', h('code', {}, vid)), h('h1', {}, f.title.vi), h('p', { class: 'en' }, f.title.en, ' · ', f.subject, ' Stage ', f.stages.join(', ')),
      h('div', { class: 'cols' }, h('section', { class: 'left' }, pic, h('div', { class: 'seg', role: 'group', 'aria-label': 'Chế độ xem' }, ...[['student', 'Học sinh'], ['teacher', 'Giáo viên (hiện đáp án)']].map(([k, t]) => h('button', { 'aria-pressed': String(k === mode), onclick: e => { mode = k; [...e.target.parentNode.children].forEach(b => b.setAttribute('aria-pressed', String(b === e.target))); paint(); } }, t))),
          f.interact ? h('p', {}, h('a', { href: `#/try/${encodeURIComponent(vid)}` }, 'Thử tương tác với biến thể này')) : ''),
        h('section', { class: 'right' }, h('dl', { class: 'sheet' },
          h('dt', {}, f.kind === 'asset' ? 'Mô tả' : 'Mục đích'), h('dd', {}, f.purpose(p) + (f.describe ? ' · ' + f.describe(p, 'vi') : '')), h('dt', {}, 'Bối cảnh'), h('dd', {}, `${f.context.vi} (${f.context.en})`), h('dt', {}, 'Học sinh làm gì'), h('dd', {}, `${f.action.vi} (${f.action.en})`),
          h('dt', {}, 'Tương tác'), h('dd', {}, f.interact ? `${kinds(f).map(k => KIND_VI[k] || k).join(', ')} · câu hỏi: “${f.interact.prompt(p)}”` : '—'),
          h('dt', {}, 'Cấu hình vẽ lại'), h('dd', {}, h('code', {}, JSON.stringify(p))), h('dt', {}, 'Render'), h('dd', {}, dup ? `Trùng điểm ảnh với biến thể số ${dup[1]}: không tính` : bad ? `Lỗi: ${bad[1]}` : K.hash ? `Đã render, mã điểm ảnh ${K.hash[i]} · được tính` : 'Đã render · được tính (mã điểm ảnh trong kho/hash/' + f.id + '.txt, dòng ' + (i + 1) + ')'),
          h('dt', {}, 'Duyệt học thuật'), h('dd', {}, 'Chưa duyệt')))));
    paint();
  }


  /* Hình rời: describe in words (Vietnamese or English) and see every CamDay drawing that fits, or pick each part */
  const ast = { q: '', sel: {}, page: 0, lang: 'vi' };
  async function assets(H) {
    U = H; const { h, M, fold } = U; M.innerHTML = ''; const f = CamKho.FAM[ast.fam || 'r-person'], S = await (await fetch('kho/summary.json', { cache: 'no-store' })).json(), K = await load(f.id).catch(() => ({ dupes: [], bad: [] })), dup = new Set(K.dupes.map(d => d[0])), bad = new Set(K.bad.map(d => d[0]));
    const fam = S.families[f.id] || {};
    M.append(h('h1', {}, 'Hình rời'), h('p', { class: 'muted' }, 'Mỗi hình là một bản vẽ CamDay riêng, gọi được bằng lời tả. Gõ mô tả (tiếng Việt hoặc tiếng Anh), ví dụ: “bé gái tóc dài màu đỏ đang vẫy tay, đeo kính” hoặc “a sad grandpa reading a book”.'),
      h('div', { class: 'stats' }, h('div', { class: 'stat' }, h('b', {}, (S.assets || 0).toLocaleString('vi-VN')), h('span', {}, 'hình rời đã render')), h('div', { class: 'stat' }, h('b', {}, (fam.dupes || 0).toLocaleString('vi-VN')), h('span', {}, 'trùng bị loại')),
        h('div', { class: 'stat' }, h('b', {}, Art.names().length), h('span', {}, 'hình vẽ tay')), h('div', { class: 'stat goal' }, h('b', {}, `${Math.round(100 * (S.assets || 0) / 500000)}%`), h('span', {}, 'của mốc 500.000'))),
      h('div', { class: 'seg', role: 'group', 'aria-label': 'Loại hình rời' }, ...[['r-person', 'Người'], ['r-animal', 'Con vật'], ['r-object', 'Đồ vật'], ['b-place', 'Bối cảnh']].map(([id, t]) => h('button', { 'aria-pressed': String(id === f.id), onclick: () => { ast.fam = id; ast.q = ''; ast.page = 0; assets(H); } }, t))),
      h('div', { class: 'filters' }, h('input', { type: 'search', value: ast.q, placeholder: 'Tả hình cần tìm…', 'aria-label': 'Tả hình cần tìm', oninput: e => { ast.q = e.target.value; ast.page = 0; parse(); clearTimeout(ast.t); ast.t = setTimeout(draw, 200); } }),
        h('label', {}, 'Ngôn ngữ mô tả', h('select', { onchange: e => { ast.lang = e.target.value; draw(); } }, h('option', { value: 'vi' }, 'Tiếng Việt'), h('option', { value: 'en' }, 'English')))),
      h('div', { class: 'filters', id: 'facets' }), h('div', { id: 'ag' }), h('h2', {}, 'Hình vẽ tay'), h('div', { class: 'filters' }, h('input', { type: 'search', id: 'artq', placeholder: 'Tìm hình vẽ tay bằng từ tiếng Anh: lighthouse, football, friend…', 'aria-label': 'Tìm hình vẽ tay', oninput: () => drawArts() })), h('p', { class: 'muted', id: 'artn' }), h('div', { class: 'agrid', id: 'arts' }));
    // a description fixes the parts it names; a part named twice (e.g. two colours) keeps both
    function parse() { if (!f.dims) return; const q = ' ' + fold(ast.q) + ' '; ast.sel = {};
      f.dims.forEach(d => d.values.forEach(v => { const words = [v.en, v.vi].filter(Boolean).flatMap(w => [w, ...w.split(' ').filter(x => x.length > 3 && !['hair', 'with'].includes(x))]);
        if ([v.vi, v.en.split(' ').slice(0, 2).join(' '), ...(d.k === 'hairc' || d.k === 'top' ? [] : words)].filter(Boolean).some(w => q.includes(' ' + fold(w) + ' ') || (fold(w).includes(' ') && q.includes(fold(w))))) (ast.sel[d.k] = ast.sel[d.k] || []).push(v.v); }));
      // colours: "tóc (dài) màu đỏ / red hair" is the hair colour, "áo (màu) đỏ / red top" is the top
      const col = (k, re) => { const d = f.dims.find(x => x.k === k); if (!d) return; const m = re.exec(q); if (!m) return; const c = d.values.find(v => fold(v.vi).endsWith(' ' + m[1]) || fold(v.en).split(' ')[0] === m[1]); if (c) ast.sel[k] = [c.v]; };
      col('hairc', /toc[a-z ]*?(?:mau )?(den|nau|vang|do|bac)\b/); col('hairc', /\b(black|brown|blonde|red|grey|gray) hair/);
      col('top', /\bao (?:mau )?(do|vang|tim|cam|xanh duong|xanh la)\b/); col('top', /\b(red|blue|green|yellow|purple|orange) (?:top|shirt|t-shirt)/);
      facets(); }
    function facets() { const F = $('#facets'); F.innerHTML = ''; if (!f.dims) return; f.dims.forEach(d => F.append(h('label', {}, d.label.vi, h('select', { onchange: e => { ast.sel[d.k] = e.target.value ? [e.target.value] : undefined; ast.page = 0; draw(); } }, h('option', { value: '' }, 'Tất cả'), ...d.values.map(v => h('option', { value: v.v, selected: (ast.sel[d.k] || []).length === 1 && ast.sel[d.k][0] === v.v }, v.vi || 'không có')))))); }
    // a family listed by space() (animals): search its words in both languages; dims families use the facets below
    function drawList() { const G = $('#ag'); G.innerHTML = ''; const ws = fold(ast.q).split(/\s+/).filter(w => w.length > 1), L = [];
      CamKho.list(f.id).forEach((p, i) => { if (!ws.length || ws.every(w => fold(f.words ? f.words(p) : f.describe(p) + ' ' + f.describe(p, 'vi')).split(/\s+/).some(x => x.startsWith(w)))) L.push([p, i]); });
      const N = 24, pages = Math.max(1, Math.ceil(L.length / N)), P = Math.min(ast.page, pages - 1); G.append(h('p', {}, `${L.length.toLocaleString('vi-VN')} hình khớp`)); const grid = h('div', { class: 'kgrid people' }); G.append(grid);
      L.slice(P * N, P * N + N).forEach(([p, i]) => { const c = h('a', { class: 'kcard', href: `#/v/${encodeURIComponent(CamKho.vid(f, p))}` }); c.innerHTML = CamKho.svg(f.id, p, 'teacher'); c.append(h('div', { class: 'meta' }, h('span', {}, f.describe(p, ast.lang)), h('code', {}, CamKho.vid(f, p)), dup.has(i) ? h('i', { class: 'badge st-fix' }, 'trùng, không tính') : '')); grid.append(c); });
      G.append(h('div', { class: 'ctrl' }, h('button', { disabled: P === 0, onclick: () => { ast.page = P - 1; draw(); } }, 'Trang trước'), h('span', {}, `Trang ${P + 1} / ${pages.toLocaleString('vi-VN')}`), h('button', { disabled: P >= pages - 1, onclick: () => { ast.page = P + 1; draw(); } }, 'Trang sau'))); }
    function draw() { if (!f.dims) return drawList(); const G = $('#ag'); G.innerHTML = ''; const sets = f.dims.map(d => (ast.sel[d.k] && ast.sel[d.k].length ? ast.sel[d.k] : d.values.map(v => v.v)));
      const total = sets.reduce((n, a) => n * a.length, 1), N = 24, pages = Math.max(1, Math.ceil(total / N)), P = Math.min(ast.page, pages - 1);
      G.append(h('p', {}, `${total.toLocaleString('vi-VN')} hình khớp`));
      const grid = h('div', { class: 'kgrid people' }); G.append(grid);
      for (let j = P * N; j < Math.min(total, P * N + N); j++) { let r = j; const p = {}; for (let k = f.dims.length - 1; k >= 0; k--) { const a = sets[k]; p[f.dims[k].k] = a[r % a.length]; r = Math.floor(r / a.length); }
        const i = f.index(p), c = h('a', { class: 'kcard', href: `#/v/${encodeURIComponent(CamKho.vid(f, p))}` }); c.innerHTML = CamKho.svg(f.id, p, 'teacher');
        c.append(h('div', { class: 'meta' }, h('span', {}, f.describe(p, ast.lang)), h('code', {}, CamKho.vid(f, p)), dup.has(i) ? h('i', { class: 'badge st-fix' }, 'trùng, không tính') : bad.has(i) ? h('i', { class: 'badge st-fix' }, 'lỗi') : '')); grid.append(c); }
      G.append(h('div', { class: 'ctrl' }, h('button', { disabled: P === 0, onclick: () => { ast.page = P - 1; draw(); } }, 'Trang trước'), h('span', {}, `Trang ${P + 1} / ${pages.toLocaleString('vi-VN')}`), h('button', { disabled: P >= pages - 1, onclick: () => { ast.page = P + 1; draw(); } }, 'Trang sau'))); }
    // hand drawings: found by name or by any English word they are used for (catalog.json, written by tools/build-library.mjs)
    const KEY = Object.fromEntries((await (await fetch('catalog.json')).json()).assets.map(x => [x.name, x.keywords.join(' ')]));
    function drawArts() { const q = fold($('#artq').value).trim(), L = Art.names().filter(n => !q || n.includes(q.replace(/ /g, '')) || (' ' + (KEY[n] || '')).includes(' ' + q)), A = $('#arts'); A.innerHTML = ''; $('#artn').textContent = `${L.length.toLocaleString('vi-VN')} hình`;
      L.forEach(n => { const c = h('figure', {}, h('div', { class: 'pic' }), h('figcaption', {}, h('code', {}, n))); c.firstChild.innerHTML = Art.svg(n, 120); A.append(c); }); }
    drawArts();
    parse(); draw();
  }


  /* Hình minh hoạ thuật ngữ: every ESL word in its lesson, the picture it uses now, and the CamDay picture for it – or a drawing request */
  const tst = { stage: '', status: '', q: '', page: 0 };
  function termMatch(t) {
    const w = t.word.toLowerCase().trim(), sing = w.replace(/ies$/, 'y').replace(/([^s])s$/, '$1');
    if (t.art && Art.has(t.art)) return { kind: 'art', name: t.art, how: 'vẽ riêng cho từ này' };
    if (t.art && t.art.startsWith('fam:')) { const [, id, key] = t.art.split(':'), f = CamKho.FAM[id];   // a picture chosen by hand from a family
      if (f) { const p = f.dims ? f.at(f.index(Object.fromEntries(f.dims.map((d, k) => [d.k, d.values.find(v => String(v.v) === key.split('.')[k])?.v])))) : CamKho.list(id).find(x => f.key(x) === key); if (p) return { kind: 'fam', id, p, how: 'chọn cho từ này: ' + (f.describe ? f.describe(p) : f.purpose(p)) }; } }
    const at = /^@([a-z0-9]+)$/.exec(t.current); if (at && Art.has(at[1])) return { kind: 'art', name: at[1], how: 'bài đã dùng hình CamDay' };
    for (const n of [w, sing, w.replace(/ /g, '')]) if (Art.has(n)) return { kind: 'art', name: n, how: 'hình vẽ CamDay cùng tên' };
    for (const id of ['r-animal', 'r-object', 'r-person']) { const f = CamKho.FAM[id]; if (!f || !f.match) continue; const p = f.match(w) || f.match(sing); if (p) return { kind: 'fam', id, p, how: 'ghép từ hình rời: ' + f.describe(p) }; }
    return null;
  }
  async function terms(H) {
    U = H; const { h, M, fold } = U; M.innerHTML = '';
    const T = await (await fetch('terms.json', { cache: 'no-store' })).json(); T.forEach(t => { t.m = termMatch(t); });
    const done = T.filter(t => t.m).length, byStage = [...Array(9)].map((_, i) => { const s = T.filter(t => t.stage === i + 1); return [s.length, s.filter(t => t.m).length]; });
    M.append(h('h1', {}, 'Hình minh hoạ thuật ngữ'), h('p', { class: 'muted' }, 'Mỗi từ vựng ESL trong bài, nghĩa của nó, hình đang dùng (lấy sẵn) và hình CamDay thay thế. Từ chưa có hình là một yêu cầu vẽ mới – hệ thống không tự lấy emoji hay ảnh ngoài để lấp chỗ trống.'),
      h('div', { class: 'stats' }, h('div', { class: 'stat' }, h('b', {}, T.length.toLocaleString('vi-VN')), h('span', {}, 'từ trong bài (theo bài)')), h('button', { class: 'stat', onclick: () => { tst.status = 'ok'; tst.page = 0; draw(); } }, h('b', {}, done.toLocaleString('vi-VN')), h('span', {}, 'đã có hình CamDay')),
        h('button', { class: 'stat', onclick: () => { tst.status = 'req'; tst.page = 0; draw(); } }, h('b', {}, (T.length - done).toLocaleString('vi-VN')), h('span', {}, 'yêu cầu vẽ mới')),
        ...byStage.map(([n, d], i) => h('button', { class: 'stat', onclick: () => { tst.stage = String(i + 1); tst.page = 0; draw(); } }, h('b', {}, `${d}/${n}`), h('span', {}, `Stage ${i + 1}`)))),
      h('div', { class: 'filters', id: 'tf' }), h('div', { id: 'tt' }));
    const tf = $('#tf');
    tf.append(h('input', { type: 'search', placeholder: 'Tìm từ hoặc nghĩa…', 'aria-label': 'Tìm từ', oninput: e => { tst.q = e.target.value; tst.page = 0; draw(); } }),
      h('label', {}, 'Stage', h('select', { id: 'tstage', onchange: e => { tst.stage = e.target.value; tst.page = 0; draw(); } }, h('option', { value: '' }, 'Tất cả'), ...[...Array(9)].map((_, i) => h('option', { value: String(i + 1) }, 'Stage ' + (i + 1))))),
      h('label', {}, 'Trạng thái', h('select', { id: 'tstat', onchange: e => { tst.status = e.target.value; tst.page = 0; draw(); } }, h('option', { value: '' }, 'Tất cả'), h('option', { value: 'ok' }, 'Đã có hình CamDay'), h('option', { value: 'req' }, 'Yêu cầu vẽ mới'))));
    function draw() { $('#tstage').value = tst.stage; $('#tstat').value = tst.status; const q = fold(tst.q);
      const L = T.filter(t => (!tst.stage || t.stage === +tst.stage) && (!tst.status || (tst.status === 'ok') === !!t.m) && (!q || fold(t.word + ' ' + t.meaning).includes(q)));
      const N = 40, pages = Math.max(1, Math.ceil(L.length / N)), P = Math.min(tst.page, pages - 1), G = $('#tt'); G.innerHTML = '';
      G.append(h('p', {}, `${L.length.toLocaleString('vi-VN')} từ`), h('div', { class: 'tgrid' }, ...L.slice(P * N, P * N + N).map(t => { const pic = h('div', { class: 'tpic' });
        if (t.m && t.m.kind === 'art') pic.innerHTML = Art.svg(t.m.name, 96); else if (t.m) pic.innerHTML = CamKho.svg(t.m.id, t.m.p, 'teacher', 120); else pic.append(h('div', { class: 'req' }, 'Cần vẽ'));
        return h('div', { class: 'tcard' + (t.m ? '' : ' need') }, pic, h('div', {}, h('b', {}, t.word), h('div', { class: 'muted' }, t.meaning), h('div', { class: 'small' }, `S${t.stage} · ${t.lesson} ${t.title}`),
          h('div', { class: 'small' }, 'Đang dùng: ', h('span', { class: 'g' }, /^@/.test(t.current) ? 'hình CamDay' : t.current)), h('div', { class: 'small' }, t.m ? t.m.how : 'Yêu cầu: vẽ hình cho thấy “' + t.meaning + '”'))); })),
        h('div', { class: 'ctrl' }, h('button', { disabled: P === 0, onclick: () => { tst.page = P - 1; draw(); } }, 'Trang trước'), h('span', {}, `Trang ${P + 1} / ${pages}`), h('button', { disabled: P >= pages - 1, onclick: () => { tst.page = P + 1; draw(); } }, 'Trang sau'))); }
    draw();
  }

  /* try a variant as a learner: Perseus-style – the picture, what may be done, the scoring data, then the correction */
  const TRY = [['m-cylinder', 'Maths · đọc / chỉnh bình chia độ'], ['s-circuit', 'Science · mạch điện nào hoạt động'], ['e-directions', 'ESL · nghe chỉ đường, tìm nơi đến']];
  async function tryIt(H, vid) {
    U = H; const { h, M } = U; M.innerHTML = '';
    let f, p; const m = vid && /^([a-z0-9-]+)@(\d+):(.+)$/.exec(vid);
    if (m && CamKho.FAM[m[1]]) { f = CamKho.FAM[m[1]]; p = CamKho.list(f.id).find(x => f.key(x) === m[3]); } else { f = CamKho.FAM[TRY[0][0]]; }
    const K = await load(f.id), pool = K.hash.map((x, i) => x ? i : -1).filter(i => i >= 0);
    const pickNew = () => CamKho.list(f.id)[pool[Math.floor(Math.random() * pool.length)]];
    if (!p) p = pickNew();
    let mode = 'student', resp = null, phone = false, task = f.id === 'm-cylinder' ? 'drag' : '';
    const box = h('div', { class: 'tryframe' }), pic = h('div', { class: 'kbig' }), prompt = h('p', { class: 'tq' }), fb = h('div', { class: 'fb', role: 'status' }), inp = h('input', { type: 'text', inputmode: 'decimal', 'aria-label': 'Đáp án', size: 8 });
    box.append(prompt, pic);
    const target = () => f.id === 'm-cylinder' && task === 'drag' ? p.level : null;
    function paint() {
      const show = f.id === 'm-cylinder' && task === 'drag' ? Object.assign({}, p, { level: resp == null ? 0 : resp }) : p;
      pic.innerHTML = CamKho.svg(f.id, show, mode === 'review' ? 'teacher' : 'student');
      prompt.textContent = f.id === 'm-cylinder' && task === 'drag' ? `Drag the water to ${p.level} ml.` : f.interact.prompt(p);
      if (f.interact.kind === 'tap') pic.querySelectorAll('[data-tap]').forEach(g => { const v = +g.dataset.tap; g.style.cursor = 'pointer'; g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button');
        const on = Array.isArray(resp) ? resp.includes(v) : resp === v; if (on) g.style.filter = 'drop-shadow(0 0 4px #E5484D)';
        const act = () => { if (mode === 'review') return; if (f.id === 's-circuit') { resp = resp || []; resp = resp.includes(v) ? resp.filter(x => x !== v) : [...resp, v]; } else resp = v; paint(); };
        g.addEventListener('click', act); g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); act(); } }); });
      if (f.id === 'm-cylinder' && task === 'drag' && mode !== 'review') { const sv = pic.querySelector('svg'); sv.style.touchAction = 'none'; sv.style.cursor = 'ns-resize';
        const set = e => { const r = sv.getBoundingClientRect(), y = (e.clientY - r.top) * 240 / r.height, v = Math.max(0, Math.min(p.cap, (214 - y) / (214 - 26) * p.cap)); resp = Math.round(v / p.i) * p.i; resp = Math.round(resp * 1000) / 1000; paint(); };
        sv.addEventListener('pointerdown', e => { sv.setPointerCapture(e.pointerId); set(e); sv.onpointermove = set; }); sv.addEventListener('pointerup', () => { sv.onpointermove = null; });
        sv.setAttribute('tabindex', '0'); sv.setAttribute('aria-label', `Water level ${resp || 0} ml. Use the up and down arrow keys.`); sv.addEventListener('keydown', e => { if (e.key === 'ArrowUp' || e.key === 'ArrowDown') { e.preventDefault(); resp = Math.max(0, Math.min(p.cap, (resp || 0) + (e.key === 'ArrowUp' ? p.i : -p.i))); resp = Math.round(resp * 1000) / 1000; paint(); pic.querySelector('svg').focus(); } }); }
      inp.style.display = f.interact.kind === 'input' && task !== 'drag' ? '' : 'none';
      const c = document.getElementById('tryid'); if (c) c.textContent = CamKho.vid(f, p);
    }
    function check() {
      let ok, right;
      if (f.id === 'm-cylinder') { right = p.level; ok = task === 'drag' ? resp === p.level : parseFloat(inp.value.replace(',', '.')) === p.level; }
      else if (f.id === 's-circuit') { right = f.interact.answer(p); const r = (resp || []).slice().sort(); ok = r.length === right.length && r.every((x, i) => x === right[i]); }
      else { right = f.interact.answer(p); ok = resp === right; }
      fb.className = 'fb ' + (ok ? 'ok' : 'bad'); fb.textContent = ok ? 'Đúng rồi!' : 'Chưa đúng. Bấm “Chữa bài” để xem cách làm.';
    }
    function review() { mode = 'review'; paint(); fb.className = 'fb'; fb.innerHTML = '';
      if (f.id === 'm-cylinder') fb.append(U.h('p', {}, `Mỗi vạch là ${p.i} ml. Đếm từ vạch có số gần nhất bên dưới mực nước, nhìn ngang tầm mắt vào đáy mặt cong: ${p.level} ml.`));
      else if (f.id === 's-circuit') fb.append(U.h('p', {}, f.purpose(p) + (p.sw ? '' : ' Công tắc mở: mạch hở, không có dòng điện.') + (p.br >= 0 && !p.par ? ' Bóng hỏng làm hở mạch nối tiếp.' : '')));
      else { const R = f.interact.transcript(p), ol = U.h('ol', {}); fb.append(U.h('p', {}, 'Đi theo từng câu:'), ol); R.forEach((x, i) => setTimeout(() => ol.append(U.h('li', {}, x)), 700 * i)); } }
    const fsel = h('select', { 'aria-label': 'Bài thử', onchange: e => { location.hash = '#/try/' + encodeURIComponent(e.target.value); } }, ...TRY.map(([id, t]) => h('option', { value: CamKho.vid(CamKho.FAM[id], CamKho.list(id)[0]), selected: id === f.id }, t)));
    const taskSel = f.id === 'm-cylinder' ? h('select', { 'aria-label': 'Kiểu bài', onchange: e => { task = e.target.value; resp = null; mode = 'student'; fb.textContent = ''; paint(); } }, h('option', { value: 'drag' }, 'Kéo mực nước tới giá trị (Practice)'), h('option', { value: 'read' }, 'Đọc thể tích, nhập số (Unit Test)')) : '';
    const play = h('button', { onclick: () => { if (f.id !== 'm-cylinder') return; let v = 0; mode = 'student'; const step = () => { v = Math.min(p.level, v + p.cap / 60); pic.innerHTML = CamKho.svg(f.id, Object.assign({}, p, { level: v }), 'student'); if (v < p.level && !play.stop) requestAnimationFrame(step); }; play.stop = false; step(); } }, 'Phát: rót nước');
    const stop = h('button', { onclick: () => { play.stop = true; } }, 'Dừng');
    M.append(h('h1', {}, 'Thử tương tác'), h('p', { class: 'muted' }, 'Vai trò học sinh: thao tác, nộp, rồi chuyển sang chế độ chữa. Dữ liệu chấm bài (đáp án, quy tắc) lấy từ cấu hình của biến thể; trong bài kiểm tra thật đáp án được chấm trên máy chủ.'),
      h('div', { class: 'ctrl wrap' }, fsel, taskSel, f.id === 'm-cylinder' ? play : '', f.id === 'm-cylinder' ? stop : '', h('label', {}, h('input', { type: 'checkbox', onchange: e => { phone = e.target.checked; box.classList.toggle('phone', phone); } }), ' Xem trên điện thoại')),
      box, h('div', { class: 'ctrl wrap' }, inp, h('button', { class: 'pri', onclick: check }, 'Nộp bài'), h('button', { onclick: review }, 'Chữa bài'), h('button', { onclick: () => { p = pickNew(); resp = null; mode = 'student'; inp.value = ''; fb.textContent = ''; paint(); } }, 'Dữ liệu khác')), fb,
      h('p', { class: 'muted' }, 'Biến thể: ', h('code', { id: 'tryid' }, '')));
    paint();
  }
  // Hình câu hỏi: every picture used by a Practice or Unit Test question, one library file per stage (tools/build_qfigs.py).
  // Filter by subject, stage, unit, kind or words; each card shows the picture, its id and version, where it is used, and 'Sao chép' copies its drawing data.
  const qst = { course: '17', unit: '', kind: '', q: '', page: 0 };
  async function qfigs(H, course) {
    U = H; const { h, M, fold } = U; M.innerHTML = ''; if (course) qst.course = course;
    const IX = await (await fetch('qfigs/index.json', { cache: 'no-store' })).json();
    const D = cache['qf' + qst.course] = cache['qf' + qst.course] || await (await fetch(`qfigs/stage${qst.course}.json`, { cache: 'no-store' })).json();
    const P = D.pictures, kinds = [...new Set(P.map(p => p.kind))].sort(), units = [...new Set(P.map(p => p.unit))].sort((a, b) => a - b);
    const draw = () => { const q = fold(qst.q), L = P.filter(p => (!qst.unit || p.unit === +qst.unit) && (!qst.kind || p.kind === qst.kind) && (!q || fold(p.description + ' ' + p.topic + ' ' + p.id + ' ' + p.usedBy.map(u => u.q).join(' ')).includes(q)));
      const pages = Math.max(1, Math.ceil(L.length / 48)); qst.page = Math.min(qst.page, pages - 1); grid.innerHTML = '';
      L.slice(qst.page * 48, qst.page * 48 + 48).forEach(p => { let svg = ''; try { svg = p.kind === 'file' ? `<img src="${p.fig.src}" alt="${p.description}" loading="lazy">` : AtomicFig.get(p.kind, p.fig).svg; } catch (e) { svg = '<p>Không vẽ được</p>'; }
        const card = h('div', { class: 'card qf' }), pic = h('div', { class: 'qfpic' }); pic.innerHTML = svg;
        card.append(pic, h('b', {}, p.id), h('small', { class: 'muted' }, ` v${p.version} · ${p.kind} · Unit ${p.unit} · ${p.topic}`), h('p', {}, p.description),
          h('details', {}, h('summary', {}, `Dùng ở ${p.usedBy.length} câu`), h('ul', {}, ...p.usedBy.map(u => h('li', {}, h('code', {}, u.q), ' · ', u.where)))),
          h('button', { class: 'btn small', type: 'button', onclick: e => { navigator.clipboard && navigator.clipboard.writeText(JSON.stringify(p.fig)); e.target.textContent = 'Đã sao chép'; } }, 'Sao chép dữ liệu hình'));
        grid.append(card); });
      info.textContent = `${L.length.toLocaleString('vi-VN')} hình · trang ${qst.page + 1}/${pages}`; prev.disabled = qst.page === 0; next.disabled = qst.page >= pages - 1; };
    const sel = (label, val, opts, on) => h('label', {}, label + ' ', h('select', { onchange: e => { on(e.target.value); qst.page = 0; draw(); } }, ...opts.map(([v, t]) => h('option', { value: v, selected: String(v) === String(val) }, t))));
    const grid = h('div', { class: 'grid qfgrid' }), info = h('span', { class: 'muted' }), prev = h('button', { class: 'btn small', onclick: () => { qst.page--; draw(); } }, '← Trước'), next = h('button', { class: 'btn small', onclick: () => { qst.page++; draw(); } }, 'Sau →');
    M.append(h('h1', {}, 'Hình câu hỏi'), h('p', { class: 'muted' }, 'Mọi hình dùng trong Practice, Unit Test và Progress Check, lưu theo từng stage. Mỗi hình có mã, phiên bản và danh sách câu hỏi dùng nó; cùng một hình chỉ lưu một lần.'),
      h('div', { class: 'stats' }, ...IX.stages.filter(s => s.count).map(s => h('a', { class: 'stat' + (String(s.course) === qst.course ? ' on' : ''), href: '#/hinh/' + s.course }, h('b', {}, s.count.toLocaleString('vi-VN')), h('span', {}, `${s.subject} Stage ${s.stage}`)))),
      h('div', { class: 'filters' }, sel('Stage', qst.course, IX.stages.map(s => [s.course, `${s.subject} Stage ${s.stage} (${s.count})`]), v => { location.hash = '#/hinh/' + v; }),
        sel('Unit', qst.unit, [['', 'Tất cả']].concat(units.map(u => [u, 'Unit ' + u])), v => { qst.unit = v; }), sel('Loại hình', qst.kind, [['', 'Tất cả']].concat(kinds.map(k => [k, k])), v => { qst.kind = v; }),
        h('input', { type: 'search', placeholder: 'Tìm: chữ trên hình, chủ đề, mã câu…', value: qst.q, oninput: e => { qst.q = e.target.value; qst.page = 0; draw(); } })),
      h('p', {}, prev, ' ', info, ' ', next), grid);
    draw();
  }
  return { store, variant, tryIt, assets, terms, qfigs };
})();
