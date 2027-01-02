/* CamDay Visual Library website: catalogue, scene page (player, layers, sheet, reviews), assets, style guide, how-to. Routes: #/ #/scene/<id>@<v> #/assets #/style #/guide */
(function () {
  const $ = (s, r = document) => r.querySelector(s), M = $('#main'), esc = CamLib.H.esc;
  const h = (tag, attrs = {}, ...kids) => { const n = document.createElement(tag); for (const [k, v] of Object.entries(attrs)) { if (k.startsWith('on')) n.addEventListener(k.slice(2), v); else if (v !== false && v != null) n.setAttribute(k, v === true ? '' : v); } kids.flat().forEach(c => n.append(c && c.nodeType ? c : document.createTextNode(c == null ? '' : c))); return n; };
  const fold = s => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();
  // a lesson video's address: the video storage on the live site (keys without media/mv/), the local file elsewhere
  // videos open through the gate (signed link) in a new tab; the tab opens first so the browser does not block it
  const openVid = (src, t) => e => { e.preventDefault(); const w = window.open('', '_blank'); vgate(src).then(u => { if (u) w.location = u + (t != null ? '#t=' + t : ''); else { w.close(); alert('This video needs a signed-in account with the course.'); } }); };
  const fmt = t => `${Math.floor(t / 60)}:${(t % 60).toFixed(1).padStart(4, '0')}`;
  const groupOf = s => s <= 3 ? '1–3' : s <= 6 ? '4–6' : '7–9';
  const SHEET = [['place', 'Vị trí trong bài'], ['source', 'Nguồn'], ['task', 'Nhiệm vụ của học sinh'], ['context', 'Bối cảnh'], ['exact', 'Chi tiết phải đúng'], ['order', 'Thứ tự xuất hiện'], ['stage', 'Phù hợp Stage'], ['check', 'Cần kiểm tra']];

  /* ---------- reviews: Supabase when a staff member is signed in on this site, otherwise saved on this computer ---------- */
  const CFG = window.ATOMIC_CONFIG || {};
  const session = (() => { try { const s = JSON.parse(localStorage.getItem('atomic.session') || 'null'); return s && s.access_token && (!s.expires_at || s.expires_at > Date.now()) ? s : null; } catch (e) { return null; } })();
  // shortcut: an expired sign-in falls back to demo mode instead of refreshing the token; sign in to the app again to review
  const LIVE = !!(CFG.supabaseUrl && CFG.supabaseAnonKey && session);
  const myName = session && session.user ? (session.user.user_metadata && session.user.user_metadata.name) || session.user.email : 'Khách (thử)';
  const R = {
    async list(scene, v) {
      if (!LIVE) { try { return JSON.parse(localStorage.getItem('camlib.reviews') || '[]').filter(r => r.scene === scene && r.v === v); } catch (e) { return []; } }
      const r = await fetch(`${CFG.supabaseUrl}/rest/v1/lib_reviews?select=*&scene=eq.${encodeURIComponent(scene)}&v=eq.${v}&order=created_at`, { headers: { apikey: CFG.supabaseAnonKey, Authorization: 'Bearer ' + session.access_token } });
      if (!r.ok) throw new Error('Không tải được nhận xét (' + r.status + ')'); return r.json(); },
    async add(row) {
      row = Object.assign({ author_name: myName, created_at: new Date().toISOString() }, row);
      if (!LIVE) { const all = JSON.parse(localStorage.getItem('camlib.reviews') || '[]'); all.push(row); localStorage.setItem('camlib.reviews', JSON.stringify(all)); return; }
      const { created_at, ...body } = row;
      const r = await fetch(`${CFG.supabaseUrl}/rest/v1/lib_reviews`, { method: 'POST', headers: { apikey: CFG.supabaseAnonKey, Authorization: 'Bearer ' + session.access_token, 'Content-Type': 'application/json', Prefer: 'return=minimal' }, body: JSON.stringify(body) });
      if (!r.ok) throw new Error(r.status === 401 || r.status === 403 ? 'Chỉ giáo viên chấm bài / quản trị mới gửi được nhận xét.' : 'Gửi không được (' + r.status + ')'); },
    status: rows => { const d = rows.filter(r => r.kind !== 'comment').pop(); return d ? d.kind : 'new'; } };
  const STATUS = { new: ['Chờ duyệt', 'st-new'], approve: ['Đã duyệt', 'st-ok'], changes: ['Cần sửa', 'st-fix'] };
  $('#who').textContent = LIVE ? 'Đăng nhập: ' + myName : CFG.supabaseUrl ? 'Giáo viên: đăng nhập vào Camday để nhận xét' : 'Chế độ thử – nhận xét chỉ lưu trên máy này';
  // the tools of the makers (.maker: how-to pages, approving a scene) are for staff, like the database behind them; learners and visitors see the pictures. Without a database (this computer) everything shows
  const asStaff = () => document.documentElement.classList.add('staff');
  if (!CFG.supabaseUrl) asStaff(); else if (LIVE) fetch(`${CFG.supabaseUrl}/rest/v1/profiles?select=role&id=eq.${session.user.id}`, { headers: { apikey: CFG.supabaseAnonKey, Authorization: 'Bearer ' + session.access_token } }).then(r => r.json()).then(p => { if (['marker', 'admin'].includes((p[0] || {}).role)) asStaff(); }).catch(() => { });
  // an answer that comes after the visitor went on to another tab is dropped: it does not write into the new page (LIB-LATE-01)
  let visit = 0;
  const get = async (url, opt = { cache: 'no-store' }) => { const my = visit, r = await (await fetch(url, opt)).json(); return my === visit ? r : new Promise(() => { }); };

  /* ---------- catalogue ---------- */
  const scenes = () => Object.values(CamLib.REG);
  const latest = d => d.versions[d.versions.length - 1];
  const state = { q: '', subject: '', group: '', status: '' };
  async function catalogue() {
    M.innerHTML = '';
    const subjects = [...new Set(scenes().map(d => d.subject))].sort();
    const sel = (key, label, opts) => h('label', {}, label, h('select', { onchange: e => { state[key] = e.target.value; draw(); } }, h('option', { value: '' }, 'Tất cả'), ...opts.map(([v, t]) => h('option', { value: v, selected: state[key] === v }, t))));
    const search = h('input', { type: 'search', placeholder: 'Tìm bằng tiếng Việt hoặc English: phân số, rust, gọng vó…', value: state.q, 'aria-label': 'Tìm cảnh', oninput: e => { state.q = e.target.value; draw(); } });
    M.append(h('section', { class: 'hero' }, h('h1', {}, 'Thư viện hình ảnh 2D'), h('p', {}, 'Mỗi cảnh là một bản vẽ có tham số, có lớp (layers) và dòng thời gian. Cùng một cảnh dùng lại được ở nhiều bài; số trên hình, chữ và đáp án luôn đi cùng nhau.')),
      h('div', { class: 'filters' }, search, sel('subject', 'Môn', subjects.map(s => [s, s])), sel('group', 'Stage', [['1–3', 'Stage 1–3'], ['4–6', 'Stage 4–6'], ['7–9', 'Stage 7–9']]),
        sel('status', 'Trạng thái', [['new', 'Chờ duyệt'], ['approve', 'Đã duyệt'], ['changes', 'Cần sửa'], ['pending', 'Chờ đối chiếu nguồn']])),
      h('div', { class: 'grid', id: 'grid' }), h('p', { class: 'muted' }, `${scenes().length} cảnh · ${Art.names().length} hình rời · `, h('a', { href: '#/assets' }, 'xem hình rời')));
    const stat = {}; await Promise.all(scenes().map(async d => { try { stat[d.id] = R.status(await R.list(d.id, latest(d).v)); } catch (e) { stat[d.id] = 'new'; } })); if (!search.isConnected) return;
    function draw() {
      const g = $('#grid'); g.innerHTML = ''; const q = fold(state.q).split(/\s+/).filter(Boolean);
      scenes().filter(d => { const hay = fold([d.id, d.subject, d.activity, d.title.en, d.title.vi, d.keywords.en, d.keywords.vi].join(' '));
        const V = latest(d), pend = (V.sources || []).some(s => s.pending);
        return q.every(w => hay.includes(w)) && (!state.subject || d.subject === state.subject) && (!state.group || d.stages.some(s => groupOf(s) === state.group))
          && (!state.status || (state.status === 'pending' ? pend : stat[d.id] === state.status)); })
        .forEach(d => { const V = latest(d), th = h('div', { class: 'thumb' }), [st, cls] = STATUS[stat[d.id] || 'new'];
          g.append(h('a', { class: 'card', href: `#/scene/${d.id}@${V.v}` }, th, h('div', { class: 'meta' }, h('b', {}, d.title.vi), h('span', { class: 'en' }, d.title.en),
            h('span', { class: 'tags' }, h('i', {}, d.subject), h('i', {}, 'Stage ' + d.stages.join(', ')), h('i', { class: cls }, st), (V.sources || []).some(s => s.pending) ? h('i', { class: 'st-src' }, 'Chờ đối chiếu nguồn') : ''),
            h('code', {}, `${d.id}@${V.v}`))));
          const p = CamLib.mount(th, d.id, V.v, { mode: 'teacher', layers: { solution: true } }); p.seek(p.full * 0.7); });
      if (!g.children.length) g.append(h('p', { class: 'muted' }, 'Không có cảnh nào khớp.'));
    }
    draw();
  }

  /* ---------- scene page ---------- */
  async function scenePage(id, v) {
    const d = CamLib.get(id), V = CamLib.version(id, v); M.innerHTML = '';
    if (!d || !V) { M.append(h('p', {}, `Không có cảnh ${id}@${v}. `, h('a', { href: '#/' }, 'Về thư viện'))); return; }
    let P = CamLib.params(V), player, opts = { mode: 'teacher', layers: { hint: true, solution: true }, zoom: 1, phone: false };
    const stage = h('div', { class: 'stagebox' }), frame = h('div', { class: 'frame' }, stage);
    const playBtn = h('button', { class: 'pri', onclick: () => player.playing ? player.pause() : player.play() }, 'Chạy');
    const seek = h('input', { type: 'range', min: 0, step: 0.05, 'aria-label': 'Tua', oninput: e => player.seek(+e.target.value) }), time = h('span', { class: 'time' });
    const phaseBar = h('div', { class: 'phases' }), layerBox = h('div', { class: 'layers' }), partSel = h('select', { 'aria-label': 'Thành phần' });
    function remount() {
      const t = player ? player.t : 0; if (player) player.destroy();
      player = CamLib.mount(stage, id, V.v, { params: P, mode: opts.mode, layers: opts.layers, loop: false });
      seek.max = player.dur; player.on('time', x => { seek.value = x; time.textContent = `${fmt(x)} / ${fmt(player.dur)}${opts.mode === 'student' && player.full > player.dur ? ' (học sinh dừng ở đây)' : ''}`; });
      player.on('state', on => { playBtn.textContent = on ? 'Dừng' : 'Chạy'; }); player.seek(Math.min(t, player.dur));
      phaseBar.innerHTML = ''; player.phases().forEach(ph => phaseBar.append(h('button', { class: opts.mode === 'student' && ph.t0 >= player.dur ? 'off' : '', onclick: () => player.seek(ph.t0) }, `${ph.label} · ${fmt(ph.t0)}`)));
      partSel.innerHTML = ''; partSel.append(h('option', { value: '' }, '— cả cảnh —'), ...player.parts().map(p => h('option', { value: p }, p)));
      stage.style.width = (opts.zoom * 100) + '%'; frame.classList.toggle('phone', opts.phone);
    }
    CamLib.LAYERS.forEach(L => layerBox.append(h('label', {}, h('input', { type: 'checkbox', checked: opts.layers[L] !== false && (L !== 'hint' && L !== 'solution' || opts.layers[L]), onchange: e => { opts.layers[L] = e.target.checked; player.setLayer(L, e.target.checked); } }), ' ', L)));
    const modeSel = h('div', { class: 'seg', role: 'group', 'aria-label': 'Chế độ xem' }, ...[['student', 'Học sinh'], ['teacher', 'Giáo viên']].map(([m, t]) => h('button', { 'aria-pressed': String(m === opts.mode), onclick: e => { opts.mode = m; [...e.target.parentNode.children].forEach(b => b.setAttribute('aria-pressed', b === e.target)); remount(); } }, t)));
    const zoomSel = h('select', { 'aria-label': 'Phóng to', onchange: e => { opts.zoom = +e.target.value; stage.style.width = (opts.zoom * 100) + '%'; } }, ...[1, 1.5, 2, 3].map(z => h('option', { value: z }, (z * 100) + '%')));
    const phoneBox = h('label', {}, h('input', { type: 'checkbox', onchange: e => { opts.phone = e.target.checked; frame.classList.toggle('phone', opts.phone); } }), ' Xem trên điện thoại');
    const paramBox = h('form', { class: 'params', onsubmit: e => e.preventDefault() }, ...(V.params || []).map(p => h('label', {}, p.label + ' ', p.type === 'choice'
      ? h('select', { onchange: e => { P[p.k] = e.target.value; remount(); } }, ...p.options.map(o => h('option', { value: o, selected: P[p.k] === o }, o)))
      : h('input', { type: 'number', min: p.min, max: p.max, value: P[p.k], onchange: e => { P[p.k] = Math.max(p.min, Math.min(p.max, +e.target.value || p.def)); e.target.value = P[p.k]; remount(); } }))));
    const pend = (V.sources || []).some(s => s.pending);
    const sheet = h('dl', { class: 'sheet' }, ...SHEET.flatMap(([k, t]) => [h('dt', {}, t), h('dd', { class: k === 'source' && pend ? 'pending' : '' }, V.sheet && V.sheet[k] || '—')]));
    const srcs = h('ul', { class: 'sources' }, ...(V.sources || []).map(s => h('li', { class: s.pending ? 'pending' : '' }, h('b', {}, s.ref), s.pending ? h('i', { class: 'st-src' }, 'Chờ đối chiếu nguồn') : '', h('div', {}, s.text),
      s.params ? h('button', { class: 'link', onclick: () => { Object.assign(P, s.params); paramBox.querySelectorAll('input,select').forEach((n, i) => { n.value = P[V.params[i].k]; }); remount(); } }, 'Xem cảnh với số của câu này') : '')));
    const usage = CamLib.USE.filter(u => u.scene === id);
    const reviewsBox = h('div', { class: 'reviews maker' }), body = h('textarea', { rows: 3, placeholder: 'Nhận xét: cụ thể cái gì sai, ở giây nào, sửa thành gì…', 'aria-label': 'Nhận xét' });
    const atNow = h('input', { type: 'checkbox', checked: true }), msg = h('p', { class: 'msg', role: 'status' });
    async function send(kind) {
      if (kind === 'comment' && !body.value.trim()) { msg.textContent = 'Hãy viết nhận xét trước.'; return; }
      if (kind === 'changes' && !body.value.trim()) { msg.textContent = 'Yêu cầu sửa cần ghi rõ cần sửa gì.'; return; }
      try { await R.add({ scene: id, v: V.v, kind, at_t: atNow.checked ? +player.t.toFixed(2) : null, part: partSel.value || null, body: body.value.trim() }); body.value = ''; msg.textContent = 'Đã lưu.'; loadReviews(); } catch (e) { msg.textContent = e.message; } }
    async function loadReviews() {
      reviewsBox.innerHTML = ''; let rows = []; try { rows = await R.list(id, V.v); } catch (e) { reviewsBox.append(h('p', { class: 'msg' }, e.message)); return; } if (!reviewsBox.isConnected) return;
      const [st, cls] = STATUS[R.status(rows)]; $('#status').className = 'badge ' + cls; $('#status').textContent = st;
      if (!rows.length) reviewsBox.append(h('p', { class: 'muted' }, 'Chưa có nhận xét.'));
      rows.slice().reverse().forEach(r => reviewsBox.append(h('div', { class: 'rv ' + r.kind }, h('div', { class: 'rvh' }, h('b', {}, r.author_name || '—'), ' · ', new Date(r.created_at).toLocaleString('vi-VN'),
        r.kind !== 'comment' ? h('i', { class: STATUS[r.kind][1] }, STATUS[r.kind][0]) : '', r.at_t != null ? h('button', { class: 'link', onclick: () => player.seek(+r.at_t) }, 'lúc ' + fmt(+r.at_t)) : '', r.part ? h('i', {}, r.part) : ''), r.body ? h('p', {}, r.body) : ''))); }
    M.append(h('p', { class: 'crumb' }, h('a', { href: '#/' }, 'Về thư viện'), ' · ', h('code', {}, `${id}@${V.v}`), ' ', h('span', { id: 'status', class: 'badge' }, '…'), pend ? h('span', { class: 'badge st-src' }, 'Chờ đối chiếu nguồn') : ''),
      h('h1', {}, d.title.vi), h('p', { class: 'en' }, d.title.en, ' · ', d.subject, ' Stage ', d.stages.join(', '), ' · ', d.activity),
      h('div', { class: 'cols' },
        h('section', { class: 'left' }, frame, h('div', { class: 'ctrl' }, playBtn, seek, time), phaseBar,
          h('div', { class: 'ctrl wrap' }, modeSel, h('label', {}, 'Phóng to ', zoomSel), phoneBox), h('details', { open: true }, h('summary', {}, 'Lớp (layers)'), layerBox),
          V.params && V.params.length ? h('details', { open: true }, h('summary', {}, 'Tham số'), paramBox) : '',
          h('h2', { class: 'maker' }, 'Nhận xét & duyệt'), h('div', { class: 'compose maker' }, body, h('div', { class: 'ctrl wrap' }, h('label', {}, atNow, ' gắn với thời điểm hiện tại'), h('label', {}, 'Thành phần ', partSel)),
            h('div', { class: 'ctrl wrap' }, h('button', { onclick: () => send('comment') }, 'Gửi nhận xét'), h('button', { class: 'ok', onclick: () => send('approve') }, 'Duyệt'), h('button', { class: 'fix', onclick: () => send('changes') }, 'Yêu cầu sửa')), msg), reviewsBox),
        h('section', { class: 'right' }, h('h2', {}, 'Phiếu mô tả cảnh'), sheet, h('h2', {}, 'Nguồn đối chiếu'), srcs,
          h('h2', {}, 'Phiên bản'), h('ul', {}, ...d.versions.map(x => h('li', {}, x.v === V.v ? h('b', {}, `v${x.v}`) : h('a', { href: `#/scene/${id}@${x.v}` }, `v${x.v}`), ` · ${x.date} · ${x.notes}`))),
          h('h2', {}, `Bài học dùng cảnh này (${usage.length})`), h('ul', { class: 'usage' }, ...usage.map(u => h('li', {}, h('b', {}, u.lesson), ' v' + u.v, ' · ', u.target.q || (u.target.questions || []).join(', ') || u.target.video || '',
            u.params ? h('button', { class: 'link', onclick: () => { Object.assign(P, u.params); remount(); } }, ' ' + Object.values(u.params).join(' · ')) : ''))),
          h('h2', { class: 'maker' }, 'Nhúng vào bài'), h('pre', { class: 'maker' }, `CamLib.mount(el, '${id}', ${V.v}, {\n  params: ${JSON.stringify(P)},\n  mode: 'student', strip: true, autoplay: true })`))));
    remount(); loadReviews();
  }

  /* ---------- assets ---------- */
  function assets() {
    M.innerHTML = ''; const q = h('input', { type: 'search', placeholder: 'Tìm hình rời: duck, pencil, mum…', 'aria-label': 'Tìm hình rời', oninput: () => draw() }), g = h('div', { class: 'agrid' });
    M.append(h('h1', {}, 'Hình rời (assets)'), h('p', {}, 'Hình rời là một nhân vật hay đồ vật dùng lại trong nhiều cảnh (bộ art1: tranh ESL Stage 1, khung 120×120, có chuyển động riêng). Gọi bằng ', h('code', {}, "Art.svg('name', size)"), ' hoặc viết ', h('code', {}, '@name'), ' trong nội dung bài.'), q, g);
    function draw() { g.innerHTML = ''; Art.names().filter(n => n.includes(fold(q.value))).forEach(n => { const c = h('figure', {}, h('div', { class: 'pic' }), h('figcaption', {}, h('code', {}, 'art1/' + n))); c.firstChild.innerHTML = Art.svg(n, 120); g.append(c); }); }
    draw();
  }

  /* ---------- style guide & how-to ---------- */
  function style() {
    const P = CamLib.H.PAL; M.innerHTML = '';
    M.append(h('h1', {}, 'Quy chuẩn hình ảnh CamDay'),
      h('h2', {}, 'Nét và màu'), h('ul', {}, h('li', {}, 'Một nét viền tối duy nhất (#222), 3 px cho vật, 4 px cho hình toán; đầu nét và góc bo tròn.'), h('li', {}, 'Mảng màu phẳng, không bóng đổ, không gradient (trừ nước và trời rất nhẹ).'), h('li', {}, 'Chữ Lexend đậm 700–800; nhãn luôn có nền trắng viền màu để đọc được trên mọi nền.')),
      h('div', { class: 'swatches' }, ...Object.entries(P).map(([k, c]) => h('div', {}, h('span', { style: `background:${c}` }), h('code', {}, k), h('small', {}, c)))),
      h('h2', {}, 'Lớp (layers)'), h('table', {}, h('tbody', {}, ...[['bg', 'Nền'], ['char', 'Nhân vật, con vật'], ['obj', 'Đồ vật, dụng cụ'], ['data', 'Số liệu: phần tô màu, kết quả đo, chỉ số'], ['label', 'Nhãn từ vựng, mũi tên'], ['caption', 'Phụ đề ngắn ở dưới'], ['hint', 'Gợi ý (chỉ giáo viên)'], ['solution', 'Đáp án, giải thích (chỉ giáo viên; trong app bị xoá khỏi trang)']].map(([a, b]) => h('tr', {}, h('td', {}, h('code', {}, a)), h('td', {}, b))))),
      h('h2', {}, 'Theo nhóm Stage'),
      h('div', { class: 'groups' },
        h('div', {}, h('h3', {}, 'Stage 1–3'), h('ul', {}, h('li', {}, 'Hình to, ít chi tiết, tối đa 3–6 vật trên màn hình.'), h('li', {}, 'Đếm thì số hiện cạnh từng vật khi đếm.'), h('li', {}, 'Chuyển động chậm, mỗi lần một việc; mỗi vật có chuyển động “diễn” đúng nghĩa từ.'), h('li', {}, 'Chữ ≥ 26 px trên khung 960.'))),
        h('div', {}, h('h3', {}, 'Stage 4–6'), h('ul', {}, h('li', {}, 'Cảnh thật có bối cảnh, 2–3 nhãn đúng từ trong bài.'), h('li', {}, 'Chi tiết trả lời câu hỏi nằm ở lớp đáp án, không lộ khi học sinh nghe/đọc.'), h('li', {}, 'Tốc độ đúng thực tế khi tốc độ là kiến thức (cây bắt ruồi đóng < 1 giây).'))),
        h('div', {}, h('h3', {}, 'Stage 7–9'), h('ul', {}, h('li', {}, 'Sơ đồ thí nghiệm có biến kiểm soát rõ ràng (ống A/B/C).'), h('li', {}, 'Theo trình tự Dự đoán → Quan sát → Giải thích; học sinh dừng trước Giải thích.'), h('li', {}, 'Dữ liệu, phương trình chữ chỉ ở lớp đáp án.'))) ),
      h('h2', {}, 'Không bao giờ'), h('ul', {}, h('li', {}, 'Không vẽ lại tranh, bìa sách, nhân vật có bản quyền; không chép nguyên văn bài đọc của sách.'), h('li', {}, 'Không có chi tiết nào không có trong nguồn; thiếu nguồn thì ghi “Chờ đối chiếu nguồn”.'), h('li', {}, 'Không để đáp án trong trang của học sinh (dùng strip: true).')));
  }
  function guide() {
    M.innerHTML = '';
    M.append(h('h1', {}, 'Cách thêm một cảnh'), h('ol', {},
      h('li', {}, 'Viết phiếu mô tả 8 mục trước (vị trí, nguồn, nhiệm vụ, bối cảnh, chi tiết phải đúng, thứ tự, Stage, cần kiểm tra). Không có nguồn → đánh dấu ', h('code', {}, 'pending: true'), ' ở nguồn đó.'),
      h('li', {}, 'Tạo ', h('code', {}, 'web/library/scenes/<môn><stage>-<tên>.js'), ' gọi ', h('code', {}, 'CamLib.scene({ id, subject, stages, title:{en,vi}, keywords:{en,vi}, versions:[…] })'), '. Xem mẫu maths-fraction-shape.js (có tham số) và sci7-rust-nails.js (dự đoán/quan sát/giải thích).'),
      h('li', {}, 'Mỗi phần tử có ', h('code', {}, 'data-layer'), ' và nếu cần nhận xét riêng thì có ', h('code', {}, 'data-part'), '. Đáp án vào lớp solution, gợi ý vào hint. Đặt ', h('code', {}, 'studentEnd'), ' trước lúc lộ đáp án.'),
      h('li', {}, 'Số liệu tính từ tham số trong ', h('code', {}, 'data(P)'), ' rồi dùng chung cho hình, phụ đề và đáp án – không gõ số hai lần.'),
      h('li', {}, 'Thêm ', h('code', {}, '<script src="scenes/….js">'), ' vào library/index.html (và vào ../index.html nếu app cần cảnh đó).'),
      h('li', {}, 'Ghi chỗ dùng trong tools/build-library.mjs rồi chạy ', h('code', {}, 'node tools/build-library.mjs'), ' – nó viết usage.js và catalog.json và tự kiểm tra.'),
      h('li', {}, 'Mở trang cảnh, xem cả hai chế độ, xem trên khung điện thoại, rồi để người duyệt bấm Duyệt / Yêu cầu sửa.'),
      h('li', {}, 'Sửa cảnh đã duyệt: thêm phiên bản mới vào ', h('code', {}, 'versions'), ' (v2), không sửa v1; bài học đang dùng v1 vẫn chạy y nguyên cho đến khi chuyển sang v2.')),
      h('h2', {}, 'Thêm một nhóm biến thể vào kho'), h('ol', {},
        h('li', {}, 'Viết CamKho.family({...}) trong library/fam/<môn>.js: space() liệt kê mọi bộ tham số có ý nghĩa (mỗi tham số phải đổi điều học sinh nhìn, tính hoặc làm), key(), draw(), purpose(), và interact (thao tác được phép + dữ liệu chấm).'),
        h('li', {}, 'Đáp án vẽ trong CamKho.ANS(...) để chế độ học sinh bỏ hẳn lớp này. Vật chạm được gắn data-tap.'),
        h('li', {}, 'Chạy python3 tools/library_render.py <id>: render từng biến thể, băm điểm ảnh, loại bản trùng, kiểm tra lớp đáp án; chỉ bản đạt mới được tính.'),
        h('li', {}, 'Không tính: bản trùng điểm ảnh, đổi kích thước, đổi màu trang trí, từng khung của một chuyển động, tổ hợp chưa render.')),
      h('h2', {}, 'Dùng trong app'), h('pre', {}, `// câu hỏi có trong usage.js tự có hình (qengine.js):\nconst u = CamLib.forQuestion(q.id);\nCamLib.mount(box, u.scene, u.v, { params: u.params, strip: true, autoplay: true });`));
  }


  /* ---------- coverage: every ready-made picture use found in CamDay (tools/library_inventory.py → library/inv/) ---------- */
  const AREA_VI = { template: 'Template video (sinh icon cho mọi video)', content: 'Nội dung bài (câu hỏi, thẻ tranh, bài đọc)', ui: 'Giao diện website / app', files: 'Tệp ảnh trong web/', old: 'Video cũ dựng lại' };
  const areaName = k => k.startsWith('videos-') ? 'Video ' + ({ e: 'ESL', s: 'Maths', sc: 'Science' }[k.slice(7).replace(/\d+$/, '')] || '') + ' ' + k.replace(/\D/g, '') : AREA_VI[k] || k;
  const ST_VI = { open: ['Chưa xử lý', 'st-fix'], replaced: ['Đã thay, chờ xuất', 'st-new'], verified: ['Đã kiểm tra trong bản xuất', 'st-ok'] };
  const covState = { area: '', q: '', glyph: '', status: '', page: 0 };
  async function coverage() {
    M.innerHTML = ''; const S = await get('inv/summary.json'), KS = await get('kho/summary.json'), go = st => () => { location.hash = '#/kho'; };
    const keys = Object.keys(S.areas), vid = keys.filter(k => k.startsWith('videos-')), sum = (ks, f) => ks.reduce((n, k) => n + f(S.areas[k]), 0);
    const st = (ks, s) => sum(ks, a => (a.status || {})[s] || 0);
    const card = (label, n, sub, area) => h('button', { class: 'stat', onclick: () => { covState.area = area || ''; covState.page = 0; table(); } }, h('b', {}, n.toLocaleString('vi-VN')), h('span', {}, label), sub ? h('small', {}, sub) : '');
    M.append(h('h1', {}, 'Độ phủ: thay hình lấy sẵn bằng hình CamDay'),
      h('p', { class: 'muted' }, `Kiểm kê ngày ${S.generated || ''}. Mỗi dòng là một lần xuất hiện, có vị trí, câu thoại / câu hỏi tại đó và trạng thái. Nhấn một ô số để mở danh sách.`),
      h('h2', {}, 'Tiêu chí 1 – thay thế'),
      h('div', { class: 'stats' },
        card('lượt trong video', sum(vid, a => a.uses), `${S.videos.with_uses} / ${S.videos.total} video có hình lấy sẵn`, vid[0]),
        card('chưa xử lý (video)', st(vid, 'open'), '', vid[0]), card('đã thay, chờ xuất lại', st(vid, 'replaced'), '', vid[0]), card('đã kiểm tra trong video xuất', st(vid, 'verified'), `${S.videos.verified || 0} / ${S.videos.total} video đã kiểm tra`, vid[0]),
        card('lượt trong nội dung bài', S.areas.content.uses, '', 'content'), card('lượt trong giao diện', S.areas.ui.uses, '', 'ui'), card('lượt trong template video', S.areas.template.uses, 'sinh icon cho mọi video', 'template'), card('tệp ảnh cần phân loại', S.areas.files.uses, '', 'files')),
      h('h2', {}, 'Tiêu chí 2 – kho hình CamDay'),
      h('div', { class: 'stats' }, ...[['hình gốc', KS.base], ['cảnh hoàn chỉnh', KS.scenes], ['biến thể đã render', KS.variants], ['trùng bị loại', KS.dupes], ['đã kiểm tra (máy)', KS.checked], ['đã duyệt học thuật', KS.approved]].map(([l, n]) => h('a', { class: 'stat', href: '#/kho' }, h('b', {}, (n || 0).toLocaleString('vi-VN')), h('span', {}, l))), h('div', { class: 'stat goal' }, h('b', {}, `${Math.round(100 * KS.variants / KS.goal)}%`), h('span', {}, 'của mốc 200.000'))),
      h('h2', {}, 'Danh sách theo khu vực'), h('div', { class: 'filters', id: 'covf' }), h('div', { id: 'covt' }));
    const f = $('#covf');
    f.append(h('label', {}, 'Khu vực', h('select', { onchange: e => { covState.area = e.target.value; covState.page = 0; table(); } }, ...keys.map(k => h('option', { value: k, selected: k === covState.area }, `${areaName(k)} (${S.areas[k].uses})`)))),
      h('input', { type: 'search', placeholder: 'Tìm trong câu thoại / câu hỏi / bài…', value: covState.q, oninput: e => { covState.q = e.target.value; covState.page = 0; table(); } }),
      h('label', {}, 'Hình', h('input', { size: 4, value: covState.glyph, 'aria-label': 'Lọc theo hình', oninput: e => { covState.glyph = e.target.value.trim(); covState.page = 0; table(); } })),
      h('label', {}, 'Trạng thái', h('select', { onchange: e => { covState.status = e.target.value; covState.page = 0; table(); } }, h('option', { value: '' }, 'Tất cả'), ...Object.entries(ST_VI).map(([k, [t]]) => h('option', { value: k, selected: covState.status === k }, t)))));
    if (!covState.area) covState.area = vid[0] || keys[0];
    f.querySelector('select').value = covState.area; return table();
  }
  const covCache = {};
  async function table() {
    const T = $('#covt'); if (!T) return; T.innerHTML = 'Đang tải…'; const k = covState.area; $('#covf select').value = k;
    const rows = covCache[k] = covCache[k] || await get(`inv/${k}.json`); if (k !== covState.area) return;   // another area was chosen in the meantime
    const q = fold(covState.q), list = rows.filter(r => (!covState.status || r.status === covState.status) && (!covState.glyph || r.current === covState.glyph) && (!q || fold([r.say, r.text, r.prompt, r.scene, r.lesson, r.file, r.q].join(' ')).includes(q)));
    const glyphs = {}; list.forEach(r => { glyphs[r.current] = (glyphs[r.current] || 0) + 1; });
    const top = Object.entries(glyphs).sort((a, b) => b[1] - a[1]).slice(0, 40), N = 50, pages = Math.ceil(list.length / N), P = Math.min(covState.page, Math.max(0, pages - 1));
    T.innerHTML = '';
    T.append(h('p', {}, `${list.length.toLocaleString('vi-VN')} lượt · ${Object.keys(glyphs).length} hình khác nhau. Hay gặp nhất: `),
      h('div', { class: 'glyphs' }, ...top.map(([g, n]) => h('button', { class: covState.glyph === g ? 'on' : '', onclick: () => { covState.glyph = covState.glyph === g ? '' : g; covState.page = 0; coverageKeep(); } }, h('span', { class: 'g' }, g), ' ', n))),
      h('table', { class: 'inv' }, h('thead', {}, h('tr', {}, ...['Bài học', 'Vị trí', 'Hình hiện tại', 'Ngữ cảnh tại vị trí đó', 'Hình thay thế', 'Trạng thái'].map(x => h('th', {}, x)))),
        h('tbody', {}, ...list.slice(P * N, P * N + N).map(r => h('tr', {},
          h('td', {}, r.subject ? `${r.subject} S${r.stage} · U${r.unit} · ${r.lesson || r.q || ''}` : (r.file || r.where || ''), r.activity ? h('div', { class: 'muted' }, r.activity) : ''),
          h('td', {}, r.video ? h('a', { href: '#', onclick: openVid(r.video, r.t) }, r.t != null ? fmt(r.t) : '?') : r.line ? `dòng ${r.line}` : (r.field || ''), r.scene ? h('div', { class: 'muted' }, r.scene) : '', r.t_note ? h('div', { class: 'msg' }, r.t_note) : ''),
          h('td', { class: 'cur' }, h('span', { class: 'g' }, r.current || ''), h('div', { class: 'muted' }, r.how || r.field || '')),
          h('td', {}, r.say || r.prompt || r.text || ''),
          h('td', {}, repCell(r)),
          h('td', {}, h('i', { class: 'badge ' + (ST_VI[r.status] || ST_VI.open)[1] }, (ST_VI[r.status] || ST_VI.open)[0])))))),
      h('div', { class: 'ctrl' }, h('button', { disabled: P === 0, onclick: () => { covState.page = P - 1; table(); } }, 'Trang trước'), h('span', {}, `Trang ${P + 1} / ${Math.max(1, pages)}`), h('button', { disabled: P >= pages - 1, onclick: () => { covState.page = P + 1; table(); } }, 'Trang sau')));
  }
  // the CamDay picture that replaced a use: drawing preview, why it fits, and the before / after frames of the export
  function repCell(r) {
    const R = r.replacement; if (!R) return '—';
    const pic = h('span', { class: 'rpic' }); if (R.asset && Art.has(R.asset)) pic.innerHTML = Art.svg(R.asset, 56);
    const vid = r.video ? r.video.replace(/^media\/mv\//, '').replace(/\.mp4$/, '') : '';
    return h('div', {}, pic, h('code', {}, R.asset ? 'art/' + R.asset : (R.scene || '')), R.why ? h('div', { class: 'muted' }, R.why) : '',
      R.before ? h('a', { href: `#/compare/${vid}@${r.t}` }, 'Trước / sau') : '');
  }
  const coverageKeep = () => { const g = document.querySelector('#covf input[aria-label="Lọc theo hình"]'); if (g) g.value = covState.glyph; table(); };


  /* ---------- before / after: old export next to the new one, at the same moment, with what is said there ---------- */
  async function compare(vid, at) {
    M.innerHTML = ''; const V = await get('inv/videos.json'), list = Object.keys(V);
    vid = vid || list[0]; const tag = (vid || '').split('/')[0];
    const pick = h('select', { 'aria-label': 'Video', onchange: e => { location.hash = '#/compare/' + e.target.value; } }, ...list.map(v => h('option', { value: v, selected: v === vid }, `${v} · ${V[v].uses} lượt`)));
    M.append(h('h1', {}, 'So sánh trước và sau'), h('p', { class: 'muted' }, 'Khung hình bên trái lấy từ video đã xuất trước đây, bên phải là cùng thời điểm trong video xuất mới. Lời thoại tại thời điểm đó ở dưới mỗi cặp.'), h('div', { class: 'filters' }, h('label', {}, 'Video', pick)));
    if (!vid) { M.append(h('p', {}, 'Chưa có video nào xuất lại.')); return; }
    const rows = (covCache['videos-' + tag] = covCache['videos-' + tag] || await get(`inv/videos-${tag}.json`)).filter(r => r.video === `media/mv/${vid}.mp4` && r.replacement && r.replacement.before);
    const byT = {}; rows.forEach(r => (byT[r.t] = byT[r.t] || []).push(r));
    M.append(h('p', {}, `${V[vid].uses} lượt đã thay và kiểm tra · bản xuất `, h('code', {}, V[vid].export)));
    Object.keys(byT).map(Number).sort((a, b) => a - b).forEach(t => { const rs = byT[t], R = rs[0].replacement;
      const box = h('section', { class: 'pair', id: 't' + t }, h('div', { class: 'ph' }, h('a', { href: '#', onclick: openVid(`media/mv/${vid}.mp4`, t) }, 'Mở video lúc ' + fmt(t)), ' ', h('b', {}, rs[0].scene || '')),
        h('div', { class: 'two' }, h('figure', {}, h('img', { src: R.before, alt: 'Trước', loading: 'lazy' }), h('figcaption', {}, 'Trước')), h('figure', {}, h('img', { src: R.after, alt: 'Sau', loading: 'lazy' }), h('figcaption', {}, 'Sau'))),
        h('p', { class: 'say' }, '“' + rs[0].say + '”'),
        h('ul', {}, ...rs.map(r => h('li', {}, h('span', { class: 'g' }, r.current), ' thay bằng ', h('code', {}, 'art/' + r.replacement.asset), ' · ', r.replacement.why))));
      M.append(box); });
    if (at != null) { const e = document.getElementById('t' + at); if (e) e.scrollIntoView(); }
  }

  // back from one picture to its list: the list stands where it was (its filter and page are kept in the variables above)
  const place = {}; let shown = null; history.scrollRestoration = 'manual'; addEventListener('scroll', () => { if (shown != null) place[shown] = scrollY; }, { passive: true });
  async function route() {
    const r = location.hash.replace(/^#\/?/, ''), one = /^(v|scene|try|compare)\//, y = shown != null && one.test(shown) && !one.test(r) ? place[r] : 0, my = ++visit; shown = null; const m = /^scene\/([a-z0-9-]+)(?:@(\d+))?/.exec(r), cm = /^compare(?:\/([a-z0-9]+\/[0-9-]+)(?:@([\d.]+))?)?/.exec(r);
    const kv = /^v\/(.+)$/.exec(r), kt = /^try(?:\/(.+))?$/.exec(r), kq = /^hinh(?:\/(\d+))?$/.exec(r), H = { h, fold, M, get, again: () => { visit++; } };
    const page = kq ? KhoUI.qfigs(H, kq[1]) : r === 'kho' ? KhoUI.store(H) : r === 'terms' ? KhoUI.terms(H) : kv ? KhoUI.variant(H, decodeURIComponent(kv[1])) : kt ? KhoUI.tryIt(H, kt[1] && decodeURIComponent(kt[1])) : cm ? compare(cm[1], cm[2] != null ? +cm[2] : null) : m ? scenePage(m[1], m[2] ? +m[2] : latest(CamLib.get(m[1]) || { versions: [{ v: 1 }] }).v) : r === 'assets' ? KhoUI.assets(H) : r === 'style' ? style() : r === 'guide' ? guide() : r === 'coverage' ? coverage() : catalogue();
    document.querySelectorAll('.top nav a').forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#/' + r)); M.focus({ preventScroll: true }); scrollTo(0, 0);
    await page; if (my !== visit) return; if (y) scrollTo(0, y); shown = r;
  }
  addEventListener('hashchange', route); route();
})();
