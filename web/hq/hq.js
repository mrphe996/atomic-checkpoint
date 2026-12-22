/* Camday – trang điều hành (bản thử). CHỈ ĐỌC: gọi các hàm admin_* đã có, không ghi gì vào máy chủ.
   Đọc thẳng bản thật bằng tài khoản admin; phiên đăng nhập mất khi đóng tab. Phân loại khách và sổ chi phí nằm trong trình duyệt này.
   Thêm một mục mới = thêm một dòng vào MODULES và một hàm trong VIEW. */
(function () {
  const C = window.HQCore, CFG = window.ATOMIC_CONFIG || {}, DAY = 864e5;
  // khoá "publishable" là khoá công khai, giống hệt trong camday.academy/config.js; quyền xem do tài khoản admin quyết định
  const SRC = { prod: { t: 'Bản thật', sub: 'camday.academy', url: 'https://camrubtiydncxqyjmkja.supabase.co', key: 'sb_publishable_AMpQHxADPL3BTxwVIbtbAA_zsgPu57E' } };
  if (CFG.supabaseUrl && CFG.supabaseUrl !== SRC.prod.url) SRC.stage = { t: 'Bản staging', sub: 'dữ liệu thử', url: CFG.supabaseUrl, key: CFG.supabaseAnonKey };
  const READ = ['is_admin', 'admin_overview', 'admin_learners', 'admin_user', 'admin_client_errors', 'admin_orgs', 'admin_org_requests', 'admin_audit_log', 'admin_settings', 'pc_list'];
  const store = (k, v) => { try { if (v === undefined) return JSON.parse(localStorage.getItem('hq.' + k)); localStorage.setItem('hq.' + k, JSON.stringify(v)); } catch (e) { return null; } };
  const S = { src: SRC[store('src')] ? store('src') : 'prod', d: null, busy: false, err: '', content: null, pc: null, metric: 'lessons', marks: store('marks') || {}, ledger: C.cleanLedger(store('ledger') || []), health: null };

  /* ---------- DOM ---------- */
  function el(tag, a, ...kids) {
    const n = tag === 'svg' || tag === 'path' ? document.createElementNS('http://www.w3.org/2000/svg', tag) : document.createElement(tag);
    for (const [k, v] of Object.entries(a || {})) { if (v == null || v === false) continue; if (k.startsWith('on')) n.addEventListener(k.slice(2), v); else if (k === 'value') n.value = v; else n.setAttribute(k, v === true ? '' : v); }
    n.append(...kids.flat(9).filter(x => x != null && x !== false)); return n;
  }
  const ICON = { today: 'M4 5h16v15H4zM4 10h16M9 3v4M15 3v4', revenue: 'M3 7h18v11H3zM12 10a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5M6.5 12.5h.01M17.5 12.5h.01', customers: 'M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7M2.5 20c.5-4 3-6 6.5-6s6 2 6.5 6M16 4.5a3.5 3.5 0 0 1 0 6.5M18 14.5c2 .8 3.2 2.7 3.5 5.5',
    learning: 'M2.5 9 12 4.5 21.5 9 12 13.5zM6.5 11v5c3 2.5 8 2.5 11 0v-5M21.5 9v5', content: 'M4 4.5h6.5A1.5 1.5 0 0 1 12 6v14a2 2 0 0 0-2-2H4zM20 4.5h-6.5A1.5 1.5 0 0 0 12 6v14a2 2 0 0 1 2-2h6z', schools: 'M3 20h18M5 20V9l7-5 7 5v11M9.5 20v-5h5v5M9 11h.01M15 11h.01',
    ops: 'M3 12h4l2.5-6 4 12 2.5-6h5', ai: 'M12 3v4M12 17v4M3 12h4M17 12h4M8.5 8.5h7v7h-7z', data: 'M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3M4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3',
    menu: 'M4 7h16M4 12h16M4 17h16', refresh: 'M20 11a8 8 0 1 0-2.3 6M20 5v6h-6', go: 'M5 12h14M13 6l6 6-6 6', lock: 'M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 7 0v3' };
  const icon = k => el('svg', { viewBox: '0 0 24 24', class: 'ic', 'aria-hidden': 'true' }, el('path', { d: ICON[k] }));
  const nf = v => Number(v || 0).toLocaleString('vi-VN'), cash = (v, cur) => (cur === 'USD' ? 'US$' + Number(v).toLocaleString('en-US') : nf(v) + ' đ');
  const sums = o => Object.entries(o || {}).filter(([, v]) => v).map(([c, v]) => cash(v, c)).join(' + ') || 'Chưa nhập';
  const day = t => (t ? new Date(t).toLocaleDateString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh' }) : '–'), hm = t => new Date(t).toLocaleString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh', hour: '2-digit', minute: '2-digit', day: '2-digit', month: '2-digit' });
  const ORG = { school: 'Trường', centre: 'Trung tâm', teacher: 'Giáo viên', active: 'Đang dùng', expired: 'Đã hết hạn' };
  const course = g => (g >= 20 ? 'Tiếng Anh ' + (g - 20) : g >= 10 ? 'Toán ' + (g - 10) : 'Khoa học ' + g);

  /* ---------- máy chủ (chỉ đọc) ---------- */
  const skey = () => 'hq.session.' + S.src, sess = v => { try { if (v === undefined) return JSON.parse(sessionStorage.getItem(skey())); if (v) sessionStorage.setItem(skey(), JSON.stringify(v)); else sessionStorage.removeItem(skey()); } catch (e) { return null; } };
  async function auth(grant, body) {
    const s = SRC[S.src], r = await fetch(`${s.url}/auth/v1/token?grant_type=${grant}`, { method: 'POST', headers: { apikey: s.key, 'Content-Type': 'application/json' }, body: JSON.stringify(body) }), j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(r.status === 400 ? 'Email hoặc mật khẩu chưa đúng.' : 'Máy chủ chưa nhận đăng nhập (mã ' + r.status + ').');
    sess({ a: j.access_token, r: j.refresh_token, x: Date.now() + (j.expires_in || 3600) * 1000 - 60000 });
  }
  async function call(path, body, anon) {
    const s = SRC[S.src]; let t = sess();
    if (!anon) { if (!t) throw new Error('Cần đăng nhập.'); if (Date.now() > t.x) { try { await auth('refresh_token', { refresh_token: t.r }); } catch (e) { sess(null); throw new Error('Phiên đăng nhập đã hết hạn. Bạn đăng nhập lại nhé.'); } t = sess(); } }
    const r = await fetch(`${s.url}/rest/v1/${path}`, { method: body ? 'POST' : 'GET', headers: { apikey: s.key, ...(anon ? {} : { Authorization: 'Bearer ' + t.a }), 'Content-Type': 'application/json' }, body: body ? JSON.stringify(body) : undefined });
    if (!r.ok) throw new Error('Máy chủ trả lỗi ' + r.status + ' khi đọc ' + path.split('?')[0].replace('rpc/', '') + '.');
    return r.json();
  }
  const rpc = (fn, args, anon) => { if (!READ.includes(fn)) throw new Error('not a read function: ' + fn); return call('rpc/' + fn, args || {}, anon); };

  async function load() {
    if (!sess()) return; const src = S.src; S.busy = true; S.err = ''; render();
    try {
      const t0 = performance.now(); if (!await rpc('is_admin')) { sess(null); throw new Error('Tài khoản này không phải quản trị viên.'); } const ms = Math.round(performance.now() - t0);
      const fail = {}, get = (k, p, dft) => p.catch(e => { fail[k] = e.message; return dft; });   // một nguồn hỏng không làm hỏng cả trang, và không bị hiện thành số 0
      const [overview, learners, reports, errs, orgs, orgRequests, audit, settings] = await Promise.all([get('overview', rpc('admin_overview'), null), get('learners', rpc('admin_learners', { p_q: '', p_limit: 500 }), null),
        get('reports', call('reports?select=id,learner_id,kind,message,status,created_at&kind=eq.billing&order=created_at.desc&limit=500'), null), get('errors', rpc('admin_client_errors', { p_limit: 1000 }), null), get('orgs', rpc('admin_orgs'), null), get('orgRequests', rpc('admin_org_requests'), null), get('audit', rpc('admin_audit_log', { p_limit: 30 }), null), get('settings', rpc('admin_settings'), null)]);
      const ids = [...new Set((learners || []).filter(l => l.enrolments.length).map(l => l.account_id))], CAP = 120, users = [];   // shortcut: đọc từng tài khoản đã mua, đủ tới ~120; đông hơn thì thêm hàm admin_business ở máy chủ
      for (let i = 0; i < Math.min(ids.length, CAP); i += 8) users.push(...await Promise.all(ids.slice(i, Math.min(i + 8, CAP)).map(id => rpc('admin_user', { p_id: id }).catch(e => { fail.users = e.message; return null; }))));
      if (src !== S.src) return;
      S.d = { at: Date.now(), ms, fail, overview, learners, users, reports, errs, orgs, orgRequests, audit, settings, cut: Math.max(0, ids.length - CAP) };
    } catch (e) { S.err = e.message; S.d = null; }
    S.busy = false; render();
  }
  async function loadContent() {
    try { const r = await fetch('../content/stats.json'); S.content = r.ok ? await r.json() : null; } catch (e) { S.content = null; }
    loadPc(); render();
  }
  async function loadPc() { const src = S.src; S.pc = null; try { const rows = (await Promise.all([1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => rpc('pc_list', { p_stage: n }, true)))).flat(); if (src === S.src) S.pc = rows; } catch (e) { if (src === S.src) S.pc = { err: e.message }; } render(); }
  function calc() {
    const d = S.d; if (!d) return null; const now = Date.now(), vat = ((CFG.vietqr || {}).vat) ?? 10;
    const payments = C.payments(d.users, S.marks), claims = C.claims(d.reports, now), errors = C.errors(d.errs, now), x = { ...d, payments, claims, errors, marks: S.marks, vat };
    x.wait = claims.filter(c => C.markOf(c.learner, false, S.marks) !== 'test'); x.rev = C.revenue(payments, vat); x.todo = C.decisions(x, now); return x;
  }

  /* ---------- mảnh ghép ---------- */
  const UNREAD = 'Chưa đọc được';
  const badge = (k, t) => el('span', { class: 'bdg ' + k }, t || { live: 'Số liệu thật', none: 'Chưa có dữ liệu', manual: 'Nhập tay', test: 'Dữ liệu thử', wait: 'Cần xử lý', ok: 'Ổn' }[k]);
  const card = (t, sub, ...kids) => el('section', { class: 'card' }, el('header', {}, el('div', {}, el('h2', {}, t), sub ? el('p', {}, sub) : null)), ...kids);
  const kpi = (label, val, sub, go) => el(go ? 'a' : 'div', { class: 'kpi', href: go ? '#' + go : null }, el('span', { class: 'kl' }, label), el('strong', {}, val), el('span', { class: 'ks' }, val === UNREAD ? 'bấm tải lại để thử lần nữa' : sub));
  const empty = (t, how) => el('div', { class: 'empty' }, el('b', {}, t), how ? el('p', {}, how) : null);
  const table = (head, rows) => el('div', { class: 'tw' }, el('table', {}, el('thead', {}, el('tr', {}, head.map(h => el('th', { scope: 'col' }, h)))), el('tbody', {}, rows.map(r => el('tr', {}, r.map((c, i) => el('td', { 'data-h': head[i] }, c)))))));
  function bars(list, fmt, label) {   // một chuỗi số: cột một màu, nhãn ở cột cao nhất, bảng số đi kèm
    const mx = Math.max(0, ...list.map(x => x.v)); if (!mx) return empty('Chưa có dữ liệu trong khoảng này', null);
    const top = list.findIndex(x => x.v === mx);
    return el('div', {}, el('div', { class: 'bars', role: 'img', 'aria-label': label }, list.map((x, i) => el('div', { class: 'bar', tabindex: '0', 'data-tip': `${x.t}: ${fmt(x.v)}` }, el('span', {}, i === top ? fmt(x.v) : ''), el('i', { style: `height:${x.v ? Math.max(3, Math.round(x.v / mx * 140)) : 0}px` }), el('small', {}, x.s)))),
      el('details', {}, el('summary', {}, 'Xem bảng số'), table(['Kỳ', 'Giá trị'], list.map(x => [x.t, fmt(x.v)]))));
  }
  const bad = (d, k, t) => (d.fail[k] ? el('div', { class: 'note bad', role: 'alert' }, `${t} chưa đọc được: ${d.fail[k]} Phần này để trống, không phải bằng 0.`) : null);
  const na = (d, k, v) => (d.fail[k] ? UNREAD : v), none = (d, k, t, how) => (d.fail[k] ? empty(UNREAD, 'Không có nghĩa là bằng 0.') : empty(t, how));
  const adminLink = t => (S.src === 'prod' ? el('a', { class: 'btn', href: 'https://camday.academy/#admin', target: '_blank', rel: 'noopener' }, t || 'Mở Admin console', icon('go')) : el('a', { class: 'btn', href: '../#admin', target: '_blank', rel: 'noopener' }, t || 'Mở Admin console', icon('go')));
  const mark = p => { const s = el('select', { 'aria-label': 'Phân loại ' + p.name, onchange: () => { S.marks = { ...S.marks, [p.learner]: s.value }; store('marks', S.marks); render(); } }, [['unknown', 'Chưa phân loại'], ['real', 'Khách thật'], ['test', 'Thử nghiệm']].map(([v, t]) => el('option', { value: v }, t))); s.value = p.mark; return s; };

  /* ---------- các mục ---------- */
  const VIEW = {
    today(d) {
      const o = d.overview || {}, days = Math.ceil((Date.parse('2027-01-01T00:00:00+07:00') - Date.now()) / DAY), v = d.rev.VND, active = o.learners ? Math.round(o.active_7d / o.learners * 100) : 0;
      const rows = [['Máy chủ trả lời', true, d.ms + ' ms cho một lần đọc'], ['Không còn phiếu chuyển khoản treo', d.fail.reports ? null : !d.wait.length, d.fail.reports ? 'chưa đọc được' : d.wait.length + ' phiếu mở'], ['Nút mua thử đã tắt', d.settings ? d.settings.mock_payments !== 'on' : null, d.settings ? (d.settings.mock_payments === 'on' ? 'đang bật' : 'đang tắt') : 'chưa đọc được'],
        ['Mọi đề tự chấm đủ điểm', S.health && S.health.n ? !S.health.short : null, S.health ? S.health.t : 'bấm Kiểm tra ở mục Vận hành'], ['Bật thu tiền trên Vercel', null, 'kiểm bằng tay: BILLING phải khác off'], ['Chuyển khoản thật đi hết một vòng', null, 'kiểm bằng tay: chuyển, tự mở khoá, có email']];
      return [bad(d, 'overview', 'Số tổng quan'), bad(d, 'reports', 'Phiếu chuyển khoản'), bad(d, 'learners', 'Danh sách học viên'), bad(d, 'users', 'Một số tài khoản đã mua'),
        el('div', { class: 'kpis' }, kpi('Doanh thu đã nhận', na(d, 'learners', v ? cash(v.gross) : '0 đ'), v && v.unknown ? `${cash(v.unknown)} chưa phân loại thật hay thử` : 'đã trừ giao dịch thử, gồm VAT', 'revenue'), kpi('Khách tự báo đã chuyển', na(d, 'reports', String(d.wait.length)), d.wait.length ? cash(d.wait.reduce((s, c) => s + (c.v || 0), 0)) + ' chưa đối chiếu' : 'không còn phiếu nào treo', 'revenue'),
          kpi('Học viên', na(d, 'overview', nf(o.learners)), `${nf(o.active_7d)} học trong 7 ngày${o.learners ? ` (${active}%)` : ''}`, 'customers'), kpi('Bài kiểm tra đã nộp', na(d, 'overview', nf(o.attempts_total)), `${nf(o.attempts_7d)} trong 7 ngày`, 'learning')),
        el('div', { class: 'g2' }, card('Cần bạn quyết', 'Xếp theo mức chạm tới tiền và khách hàng', d.todo.length ? el('ol', { class: 'todo' }, d.todo.map(x => el('li', {}, el('a', { href: '#' + x.go }, el('b', {}, x.t), el('span', {}, x.why), icon('go'))))) : empty(Object.keys(d.fail).length ? 'Chưa kết luận được vì có nguồn chưa đọc được' : 'Không có gì chờ bạn', null)),
          card(days > 0 ? `Mở bán 1/1/2027: còn ${days} ngày` : 'Sau ngày mở bán', 'Tự kiểm những gì trang này đọc được', el('ul', { class: 'chk' }, rows.map(([t, ok, s]) => el('li', { class: ok == null ? 'q' : ok ? 'y' : 'n' }, el('i', { 'aria-hidden': 'true' }, ok == null ? '?' : ok ? '✓' : '!'), el('div', {}, el('b', {}, t), el('span', {}, (ok == null ? 'Chưa rõ, ' : '') + s))))))),
        card('Tài khoản mới, 14 ngày', null, d.fail.overview ? none(d, 'overview') : bars((o.signups_14d || []).map(x => ({ t: day(x.day), s: x.day.slice(8), v: x.n })), nf, 'Tài khoản mới mỗi ngày'))];
    },
    revenue(d) {
      const cur = Object.entries(d.rev), months = C.byMonth(d.payments, 'VND', Date.now(), 6), soon = C.ending(d.payments, Date.now(), 60);
      return [bad(d, 'learners', 'Danh sách học viên'), bad(d, 'users', 'Một số tài khoản đã mua'), bad(d, 'reports', 'Phiếu chuyển khoản'), d.cut ? el('div', { class: 'note' }, `Còn ${d.cut} tài khoản đã mua chưa được cộng vào vì vượt mức đọc của bản thử.`) : null,
        el('div', { class: 'kpis' }, ...(cur.length ? cur.flatMap(([c, r]) => [kpi(`Đã nhận (${c})`, cash(r.gross, c), `${r.n} giao dịch, đã trừ thử nghiệm`), c === 'VND' ? kpi('Trước VAT', cash(r.net, c), `VAT ${d.vat}%: ${cash(r.gross - r.net, c)}`) : null]) : [kpi('Đã nhận', na(d, 'learners', '0 đ'), 'chưa có giao dịch')]),
          kpi('Khách tự báo, chưa đối chiếu', na(d, 'reports', cash(d.wait.reduce((s, c) => s + (c.v || 0), 0))), `${d.wait.length} phiếu, chưa tính là doanh thu`), kpi('Hết hạn trong 60 ngày', String(soon.length), 'gói cần gia hạn')),
        card('Phiếu báo đã chuyển khoản', 'Khách bấm “Tôi đã chuyển khoản” nhưng chưa có giao dịch khớp', d.claims.length ? table(['Ngày báo', 'Khoá', 'Gói', 'Số tiền', 'Đã chờ', 'Phân loại'], d.claims.map(c => [day(c.at), c.stages.map(course).join(', ') || '–', c.year ? '1 năm' : '6 tháng', c.v ? cash(c.v, c.cur) : '–', el('span', { class: c.days > 1 ? 'late' : '' }, c.days + ' ngày'), mark({ learner: c.learner, name: 'phiếu ' + c.id, mark: C.markOf(c.learner, false, S.marks) })])) : none(d, 'reports', 'Không có phiếu nào đang mở'), el('div', { class: 'act' }, adminLink('Đối chiếu và mở khoá trong Admin'))),
        card('Giao dịch đã mở khoá', 'Mỗi dòng là một lần trả tiền, dù mở 1 hay 3 khoá', d.payments.length ? table(['Ngày', 'Học viên', 'Khoá', 'Gói', 'Số tiền', 'Hết hạn', 'Phân loại'], d.payments.map(p => [day(p.at), p.name, p.stages.map(course).join(', '), p.term === '12m' ? '1 năm' : '6 tháng', cash(p.v, p.cur), day(p.ends), mark(p)])) : none(d, 'learners', 'Chưa có giao dịch nào')),
        card('Doanh thu theo tháng', 'VND, gồm VAT, đã trừ thử nghiệm', d.fail.learners ? none(d, 'learners') : bars(months.map(m => ({ t: 'Tháng ' + m.k.slice(5) + '/' + m.k.slice(0, 4), s: 'T' + Number(m.k.slice(5)), v: m.v })), v => cash(v), 'Doanh thu theo tháng')),
        el('div', { class: 'note' }, 'Khi khách gia hạn, số tiền cũ bị ghi đè trong bảng khoá học, nên tổng này sẽ thiếu từ lần gia hạn đầu tiên. Cách sửa nằm ở mục Nguồn dữ liệu.')];
    },
    customers(d) {
      const o = d.overview || {}, L = d.learners || [], tried = L.filter(l => (l.progress || []).some(p => p.unit !== 'placement')).length, paid = new Set(d.payments.filter(p => p.mark !== 'test').map(p => p.learner)).size, steps = [['Học viên đăng ký', L.length], ['Đã bắt đầu học', tried], ['Đã trả tiền', paid]], mx = Math.max(1, L.length), st = {};
      L.forEach(l => { st[l.stage || 0] = (st[l.stage || 0] || 0) + 1; });
      return [bad(d, 'learners', 'Danh sách học viên'), bad(d, 'overview', 'Số tổng quan'),
        el('div', { class: 'kpis' }, kpi('Tài khoản', na(d, 'overview', nf(o.accounts)), `${nf((o.by_role || {}).parent)} phụ huynh, ${nf((o.by_role || {}).student)} học sinh`), kpi('Học trong 7 ngày', na(d, 'overview', nf(o.active_7d)), `${nf(o.active_30d)} trong 30 ngày`), kpi('Đã trả tiền', na(d, 'learners', nf(paid)), L.length ? Math.round(paid / L.length * 100) + '% học viên' : 'chưa có học viên')),
        el('div', { class: 'g2' }, card('Từ đăng ký tới trả tiền', d.fail.learners ? null : L.length < 30 ? `Mới ${L.length} học viên, chưa đủ để kết luận về tỉ lệ` : null, d.fail.learners ? none(d, 'learners') : el('div', { class: 'fun' }, steps.map(([t, n]) => el('div', { 'data-tip': `${t}: ${nf(n)}`, tabindex: '0' }, el('span', {}, t), el('i', {}, el('u', { style: `width:${n / mx * 100}%` })), el('b', {}, nf(n)))))),
          card('Học viên theo Stage', null, d.fail.learners ? none(d, 'learners') : bars([1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => ({ t: 'Stage ' + n, s: String(n), v: st[n] || 0 })), nf, 'Số học viên theo Stage'))),
        card('Khách đến từ đâu', null, empty('Chưa đo lượt xem trang và nguồn khách', 'Đề xuất đếm ngay trong database sẵn có, không cookie, không thêm phí. Xem mục Nguồn dữ liệu.'))];
    },
    learning(d) {
      const o = d.overview || {}, U = o.units || [], n = U.reduce((s, u) => s + u.attempts, 0), p = U.reduce((s, u) => s + u.passed, 0), hard = U.filter(u => u.attempts >= 5).sort((a, b) => a.passed / a.attempts - b.passed / b.attempts).slice(0, 10);
      return [bad(d, 'overview', 'Kết quả học tập'), el('div', { class: 'kpis' }, kpi('Bài đã chấm', na(d, 'overview', nf(n)), `${nf(o.attempts_7d)} bài nộp trong 7 ngày`), kpi('Tỉ lệ đạt', d.fail.overview ? UNREAD : n ? Math.round(p / n * 100) + '%' : '–', n ? `${nf(p)} trên ${nf(n)} bài` : 'chưa có bài nào'), kpi('Chờ chấm tay', na(d, 'overview', nf(o.pending_marking)), 'câu giải thích máy chưa chấm được'), kpi('Chứng chỉ', na(d, 'overview', nf(o.certificates)), 'đã cấp')),
        card('Unit khó nhất', 'Chỉ tính Unit có ít nhất 5 bài, tỉ lệ đạt thấp đứng trước', hard.length ? table(['Bài', 'Số bài', 'Đạt', 'Điểm trung bình'], hard.map(u => [u.unit.replace(/^stage(\d+)-/, (_, g) => course(Number(g)) + ' · ').replace(/unit0?/, 'Unit '), nf(u.attempts), Math.round(u.passed / u.attempts * 100) + '%', Number(u.avg_pct).toLocaleString('vi-VN') + '%'])) : none(d, 'overview', 'Chưa Unit nào có đủ 5 bài', 'Bảng này tự hiện khi học sinh làm bài.')),
        el('div', { class: 'act' }, adminLink('Xem từng học viên trong Admin'))];
    },
    content() {
      const K = [['lessons', 'Bài học'], ['questions', 'Câu hỏi'], ['tests', 'Unit Test']], c = S.content; if (!c) return [empty('Chưa đọc được thống kê nội dung', 'Nguồn là file content/stats.json của bản này.')];
      const all = [0, 10, 20].flatMap(b => [1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => (c.courses[b + n] || {})[S.metric] || 0)), mx = Math.max(...all, 1), pc = Array.isArray(S.pc) ? S.pc : null, sub = x => (/^sci/i.test(x) ? 'Khoa học' : 'Toán');
      const head = ['Môn', ...[1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => 'Stage ' + n)];
      return [el('div', { class: 'kpis' }, kpi('Khoá học', nf(c.total.courses), '3 môn, Stage 1 tới 9'), kpi('Bài học', nf(c.total.lessons), 'theo bản đang xem'), kpi('Câu hỏi', nf(c.total.questions), 'luyện tập'), kpi('Unit Test', nf(c.total.tests), 'mỗi Unit một bài')),
        CFG.env !== 'production' ? el('div', { class: 'note' }, 'Số nội dung đếm trên bản staging đang dựng. Khách ở camday.academy có thể đang thấy bản cũ hơn.') : null,
        card('Độ phủ nội dung', 'Ô càng đậm càng nhiều nội dung', el('div', { class: 'seg', role: 'group', 'aria-label': 'Chọn số đo' }, K.map(([k, t]) => el('button', { type: 'button', 'aria-pressed': String(S.metric === k), onclick: () => { S.metric = k; render(); } }, t))),
          el('div', { class: 'tw keep' }, el('table', { class: 'heat' }, el('thead', {}, el('tr', {}, head.map(h => el('th', { scope: 'col' }, h)))), el('tbody', {}, [['Khoa học', 0], ['Toán', 10], ['Tiếng Anh', 20]].map(([t, b]) => el('tr', {}, el('th', { scope: 'row' }, t), [1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => { const v = (c.courses[b + n] || {})[S.metric] || 0; return el('td', { class: 'h' + (v ? 1 + Math.min(4, Math.floor(v / mx * 5)) : 0), 'data-tip': `${t} Stage ${n}: ${nf(v)}`, tabindex: '0' }, nf(v)); }))))))),
        card('Đề Check Progress đã mở', SRC[S.src].t + ', đếm trực tiếp từ database', pc ? el('div', { class: 'tw keep' }, el('table', {}, el('thead', {}, el('tr', {}, head.map(h => el('th', { scope: 'col' }, h)))), el('tbody', {}, ['Khoa học', 'Toán'].map(s => el('tr', {}, el('th', { scope: 'row' }, s), [1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => el('td', {}, nf(pc.filter(p => p.stage === n && sub(p.subject) === s).length)))))))) : S.pc ? empty('Chưa đọc được danh sách đề', S.pc.err) : el('p', { class: 'mut' }, 'Đang đọc…')),
        S.d ? el('div', { class: 'kpis' }, kpi('Unit đang ẩn', na(S.d, 'overview', nf((S.d.overview || {}).hidden_units)), 'học sinh không thấy'), kpi('Câu hỏi đã sửa tay', na(S.d, 'overview', nf((S.d.overview || {}).overrides)), 'sửa trong Admin console')) : null];
    },
    schools(d) {
      const O = d.orgs || [], R = d.orgRequests || [], live = O.filter(o => o.status === 'active'), seats = live.reduce((s, o) => s + o.seats, 0), used = live.reduce((s, o) => s + o.used, 0), open = R.filter(r => r.status === 'open');
      return [bad(d, 'orgs', 'Danh sách trường'), bad(d, 'orgRequests', 'Yêu cầu báo giá'), el('div', { class: 'kpis' }, kpi('Trường đang dùng', na(d, 'orgs', nf(live.length)), 'giấy phép còn hạn'), kpi('Chỗ đã cấp', na(d, 'orgs', nf(used)), seats ? `trên ${nf(seats)} chỗ (${Math.round(used / seats * 100)}%)` : 'chưa bán chỗ nào'), kpi('Yêu cầu báo giá', na(d, 'orgRequests', nf(open.length)), 'đang mở')),
        card('Yêu cầu báo giá đang mở', 'Tên và liên hệ người gửi chỉ hiện trong Admin console', open.length ? table(['Ngày', 'Đơn vị', 'Loại', 'Số chỗ'], open.map(r => [day(r.created_at), r.org_name, ORG[r.kind] || r.kind, nf(r.seats)])) : none(d, 'orgRequests', 'Không có yêu cầu nào đang mở')),
        card('Trường và trung tâm', null, O.length ? table(['Đơn vị', 'Gói', 'Chỗ', 'Hết hạn', 'Trạng thái'], O.map(o => [o.name, o.term === '12m' ? '1 năm' : '6 tháng', `${nf(o.used)} / ${nf(o.seats)}`, day(o.expires_at), ORG[o.status] || o.status])) : none(d, 'orgs', 'Chưa có trường nào', 'Sau khi nhận tiền, bạn mở trường trong Admin console.')), el('div', { class: 'act' }, adminLink())];
    },
    ops(d) {
      const real = d.errors.filter(e => !e.noise), H = S.health;
      const run = async () => { S.health = { t: 'Đang kiểm tra…' }; render(); const t0 = performance.now(); try { const r = await fetch(SRC[S.src].url + '/functions/v1/api/health'), j = await r.json(), P = Object.values(j.papers || {}), short = P.filter(p => p.auto < p.expectedAuto).length; S.health = { n: P.length, short, t: `${P.length} đề, ${short} đề chấm thiếu điểm, ${Math.round(performance.now() - t0)} ms` }; } catch (e) { S.health = { t: 'Không kiểm được từ địa chỉ này' }; } render(); };
      const jobs = [['Khoá gói hết hạn', 'mỗi giờ'], ['Email nhắc gia hạn', '9:17 mỗi ngày'], ['Email nhắc học', '17:43 mỗi ngày'], ['Thông báo nhắc học', '18:03 mỗi ngày'], ['Báo cáo phụ huynh', '18:07 Chủ nhật'], ['Khớp chuyển khoản SePay', 'khi có tiền về']];
      return [bad(d, 'errors', 'Nhật ký lỗi'), el('div', { class: 'kpis' }, kpi('Lỗi của Camday, 7 ngày', na(d, 'errors', nf(real.reduce((s, e) => s + e.week, 0))), `${real.length} loại lỗi trong nhật ký`), kpi('Nhiễu đã lọc', na(d, 'errors', nf(d.errors.filter(e => e.noise).reduce((s, e) => s + e.n, 0))), 'do trình duyệt hoặc Zalo'), kpi('Thời gian đọc', d.ms + ' ms', 'từ máy bạn tới database'), kpi('Tài khoản bị khoá', na(d, 'overview', nf((d.overview || {}).disabled)), 'tắt bằng tay')),
        card('Lỗi trang', 'Gộp theo nội dung lỗi, lỗi thật đứng trước', d.errors.length ? table(['Lỗi', 'Số lần', '7 ngày', 'Lần cuối', 'Đánh giá'], d.errors.slice(0, 20).map(e => [el('code', {}, e.msg), nf(e.n), nf(e.week), hm(e.last), e.noise ? e.noise : badge('wait', 'Cần xem')])) : empty(d.fail.errors ? 'Chưa đọc được' : 'Chưa có lỗi nào', null)),
        el('div', { class: 'g2' }, card('Bộ chấm điểm', 'Cho máy tự làm mọi đề bằng đáp án của chính nó', el('p', { class: 'big' }, H ? H.t : 'Chưa kiểm trong lần mở này'), el('div', { class: 'act' }, el('button', { class: 'btn', type: 'button', onclick: run }, 'Kiểm tra'))),
          card('Việc máy tự làm', 'Lịch trong code, giờ Việt Nam. Trạng thái từng lần chạy chưa đọc được từ đây', el('ul', { class: 'jobs' }, jobs.map(([t, w]) => el('li', {}, el('b', {}, t), el('span', {}, w)))))),
        card('Thao tác quản trị gần đây', null, (d.audit || []).length ? table(['Lúc', 'Việc', 'Đối tượng'], d.audit.map(a => [hm(a.at), a.action, String(a.target || '–').slice(0, 24)])) : empty(d.fail.audit ? 'Chưa đọc được' : 'Chưa có thao tác nào', null))];
    },
    ai() {
      const L = C.ledger(S.ledger, Date.now()), f = {}, put = rows => { S.ledger = C.cleanLedger(rows).slice(0, 1000); store('ledger', S.ledger); render(); }, inp = (k, a) => (f[k] = el(a.o ? 'select' : 'input', { ...a, o: null, id: 'l-' + k, name: k }, (a.o || []).map(([v, t]) => el('option', { value: v }, t))));
      const field = (t, n) => el('label', { for: n.id }, el('span', {}, t), n);
      const form = el('form', { class: 'lform', onsubmit: e => { e.preventDefault(); const r = { id: String(Date.now()), date: f.date.value, name: f.name.value, amount: f.amount.value, cur: f.cur.value, per: f.per.value, tokens: f.tokens.value, note: '' }; if (!C.cleanLedger([r]).length) { f.amount.setCustomValidity('Nhập số tiền hoặc số token'); f.amount.reportValidity(); return; } put([r, ...S.ledger]); }, oninput: () => f.amount.setCustomValidity('') },
        field('Khoản', inp('name', { required: true, maxlength: 120, placeholder: 'Ví dụ: máy chủ dữ liệu' })), field('Ngày', inp('date', { type: 'date', required: true, value: new Date(Date.now() + 7 * 36e5).toISOString().slice(0, 10) })), field('Số tiền', inp('amount', { type: 'number', min: 0, step: 'any', inputmode: 'decimal' })), field('Loại tiền', inp('cur', { o: [['VND', 'VND'], ['USD', 'USD']] })), field('Kiểu chi', inp('per', { o: [['once', 'Một lần'], ['month', 'Hằng tháng']] })), field('Token AI', inp('tokens', { type: 'number', min: 0, step: 1, inputmode: 'numeric' })), el('button', { class: 'btn pri', type: 'submit' }, 'Thêm'));
      const file = el('input', { type: 'file', accept: 'application/json,.json', hidden: true, onchange: async () => { try { const rows = C.cleanLedger(JSON.parse(await file.files[0].text())); if (!rows.length) throw 0; const has = new Set(S.ledger.map(r => r.id)); put([...rows.filter(r => !r.id || !has.has(r.id)), ...S.ledger]); } catch (e) { alert('File này không đúng định dạng sổ chi phí.'); } } });
      const save = () => { const a = el('a', { href: URL.createObjectURL(new Blob([JSON.stringify(S.ledger, null, 1)], { type: 'application/json' })), download: 'camday-so-chi-phi.json' }); a.click(); URL.revokeObjectURL(a.href); };
      const team = [['Nội dung và kiểm định', 'Đang có', 'Viết bài, đề, đáp án rồi rà độc lập', 'Chỉ chạy khi bạn giao đợt mới'], ['Vận hành và chăm sóc khách', 'Đề xuất', 'Mỗi sáng đọc số tổng hợp, soạn sẵn việc cần bạn quyết', 'Một lượt mỗi ngày, bỏ qua khi không có gì mới'], ['Tutor Camday', 'Tạm hoãn', 'Trả lời học sinh gói 1 năm', 'Bật sau khi xong nội dung, có hạn mức mỗi ngày']];
      return [el('div', { class: 'kpis' }, kpi('Chi hằng tháng', sums(L.month), 'theo sổ bạn nhập'), kpi('Chi một lần, 30 ngày', sums(L.once), 'theo sổ bạn nhập'), kpi('Token AI, 30 ngày', L.runs ? nf(L.tokens) : 'Chưa nhập', L.runs ? `${nf(L.runs)} lượt có ghi` : 'chưa có lượt nào được ghi')),
        card('Sổ chi phí', 'Lưu trong trình duyệt này, chưa gửi lên máy chủ', form, S.ledger.length ? table(['Ngày', 'Khoản', 'Số tiền', 'Token', ''], S.ledger.slice(0, 100).map(r => [day(r.date), el('div', {}, r.name, r.note ? el('small', {}, r.note) : null), r.amount ? cash(r.amount, r.cur) + (r.per === 'month' ? ' / tháng' : '') : '–', r.tokens ? nf(r.tokens) : '–', el('button', { class: 'lnk', type: 'button', 'aria-label': 'Xoá ' + r.name, onclick: () => put(S.ledger.filter(x => x !== r)) }, 'Xoá')])) : empty('Chưa có dòng nào', 'Nhập hoá đơn máy chủ, tên miền, công cụ AI. Hoặc nhập file sổ chi phí.'), el('div', { class: 'act' }, file, el('button', { class: 'btn', type: 'button', onclick: () => file.click() }, 'Nhập file'), S.ledger.length ? el('button', { class: 'btn', type: 'button', onclick: save }, 'Tải sổ về') : null)),
        card('Đội AI tối thiểu', 'Việc đếm, nhắc, khoá, khớp tiền do database làm, không tốn token', table(['Vai trò', 'Trạng thái', 'Làm gì', 'Khi nào chạy'], team))];
    },
    data() {
      const R = [['Doanh thu, giao dịch', 'live', 'Khoá đã mở kèm số tiền', 'Tự đọc'], ['Phiếu báo đã chuyển khoản', 'live', 'Phiếu billing', 'Tự đọc'], ['Học viên, hoạt động, kết quả học', 'live', 'Các hàm quản trị sẵn có', 'Tự đọc'], ['Trường và yêu cầu báo giá', 'live', 'Các hàm quản trị sẵn có', 'Tự đọc'], ['Lỗi trang, nhật ký quản trị', 'live', 'Các hàm quản trị sẵn có', 'Tự đọc'], ['Số bài học, câu hỏi, đề', 'live', 'File thống kê và database', 'Tự đọc'],
        ['Chi phí máy chủ và công cụ', 'manual', 'Hoá đơn của bạn', 'Nhập ở mục AI và chi phí, sau này lưu ở database'], ['Token AI làm nội dung', 'manual', 'Báo cáo của từng lượt AI', 'Mỗi lượt AI ghi một dòng khi xong việc'], ['Khách thật hay thử nghiệm', 'manual', 'Bạn phân loại', 'Chọn một lần ở mục Doanh thu'],
        ['Lịch sử gia hạn và hoàn tiền', 'none', 'Số cũ đang bị ghi đè', 'Thêm bảng giao dịch, mỗi lần trả tiền một dòng'], ['Tiền về ngân hàng chưa khớp', 'none', 'Đã lưu nhưng admin chưa có quyền đọc', 'Thêm một hàm đọc cho admin'], ['Email gửi được hay lỗi', 'none', 'Đã lưu nhưng admin chưa có quyền đọc', 'Cùng hàm đọc ở trên'], ['Lịch chạy tự động có lỗi không', 'none', 'Database có nhật ký', 'Cùng hàm đọc ở trên'],
        ['Lượt xem trang, nguồn khách', 'none', 'Chưa đo', 'Đếm lượt xem và nguồn trong database, không cookie'], ['Chi phí có được một khách', 'none', 'Chưa có chi quảng cáo và nguồn khách', 'Có sau khi đo nguồn khách và nhập chi quảng cáo'], ['Tỉ lệ gia hạn, khách bỏ', 'none', 'Chưa đủ một kỳ 6 tháng', 'Tự tính sau kỳ hết hạn đầu tiên'], ['Hỗ trợ khách hàng', 'none', 'Thư support@ nằm ngoài hệ thống', 'Kết nối hộp thư, chỉ đếm số thư chờ và thời gian trả lời'], ['Sao lưu đã thử khôi phục chưa', 'none', 'Chưa có ngày thử', 'Mỗi quý thử khôi phục một lần rồi ghi ngày']];
      const n = k => R.filter(r => r[1] === k).length;
      return [el('div', { class: 'kpis' }, kpi('Đọc tự động', String(n('live')), 'nhóm số liệu'), kpi('Bạn nhập tay', String(n('manual')), 'nhóm số liệu'), kpi('Chưa có', String(n('none')), 'nhóm, kèm cách thu thập')),
        card('Từng nhóm số liệu', 'Trang này không điền số ước đoán vào chỗ còn thiếu', table(['Nhóm', 'Trạng thái', 'Nguồn hoặc lý do', 'Cách có số liệu'], R.map(([a, k, c, h]) => [a, badge(k), c, h])))];
    }
  };
  // [mã, tên, nhóm, cần đăng nhập, câu dẫn]
  const MODULES = [['today', 'Hôm nay', 'Điều hành', 1, 'Việc cần bạn và sức khoẻ của doanh nghiệp'], ['revenue', 'Doanh thu', 'Điều hành', 1, 'Tiền đã nhận, tiền khách báo và gói sắp hết hạn'], ['customers', 'Khách hàng', 'Điều hành', 1, 'Ai đăng ký, ai học, ai trả tiền'], ['schools', 'Trường học', 'Điều hành', 1, 'Giấy phép, số chỗ và yêu cầu báo giá'],
    ['learning', 'Học tập', 'Sản phẩm', 1, 'Kết quả làm bài và Unit khó'], ['content', 'Nội dung', 'Sản phẩm', 0, 'Độ phủ bài học, câu hỏi và đề'], ['ops', 'Vận hành', 'Hệ thống', 1, 'Lỗi, bộ chấm và việc tự động'], ['ai', 'AI và chi phí', 'Hệ thống', 0, 'Chi phí, token và đội AI'], ['data', 'Nguồn dữ liệu', 'Hệ thống', 0, 'Số nào thật, số nào còn thiếu']];

  function login() {
    const u = el('input', { type: 'email', id: 'u', autocomplete: 'username', required: true }), p = el('input', { type: 'password', id: 'p', autocomplete: 'current-password', required: true }), b = el('button', { class: 'btn pri', type: 'submit' }, 'Đăng nhập');
    return el('section', { class: 'card login' }, icon('lock'), el('h2', {}, 'Đăng nhập quản trị'), el('p', {}, `Dùng tài khoản admin của ${SRC[S.src].t.toLowerCase()} (${SRC[S.src].sub}). Trang này chỉ đọc số liệu.`), S.err ? el('div', { class: 'note bad', role: 'alert' }, S.err) : null,
      el('form', { onsubmit: async e => { e.preventDefault(); b.disabled = true; b.textContent = 'Đang vào…'; try { await auth('password', { email: u.value.trim().toLowerCase(), password: p.value }); S.err = ''; await load(); } catch (x) { S.err = x instanceof TypeError ? 'Không kết nối được máy chủ.' : x.message; render(); } } }, el('label', { for: 'u' }, el('span', {}, 'Email'), u), el('label', { for: 'p' }, el('span', {}, 'Mật khẩu'), p), b),
      el('p', { class: 'mut' }, 'Chưa cần đăng nhập để xem Nội dung, AI và chi phí, Nguồn dữ liệu.'));
  }
  function render() {
    const id = MODULES.some(m => m[0] === location.hash.slice(1)) ? location.hash.slice(1) : 'today', M = MODULES.find(m => m[0] === id), d = calc(), root = document.getElementById('hq'), on = !!sess(), open = root.querySelector('.menu-on'), y = scrollY;
    const groups = [...new Set(MODULES.map(m => m[2]))], side = el('aside', { id: 'side' }, el('a', { class: 'logo', href: '#today' }, el('img', { src: '../camday_icon.svg', alt: '', width: 32, height: 32 }), el('b', {}, 'Camday'), el('span', {}, 'Điều hành')),
      el('nav', { 'aria-label': 'Các mục' }, groups.map(g => el('div', {}, el('h3', {}, g), MODULES.filter(m => m[2] === g).map(m => el('a', { href: '#' + m[0], 'aria-current': m[0] === id ? 'page' : null }, icon(m[0]), m[1], m[0] === 'today' && d && d.todo.length ? el('em', {}, String(d.todo.length)) : null))))),
      el('div', { class: 'foot' }, el('button', { class: 'lnk', type: 'button', onclick: () => { const t = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'; document.documentElement.dataset.theme = t; store('theme', t); } }, 'Đổi nền'), on ? el('button', { class: 'lnk', type: 'button', onclick: () => { sess(null); S.d = null; render(); } }, 'Đăng xuất') : null));
    const src = el('select', { 'aria-label': 'Nguồn số liệu', onchange: () => { S.src = src.value; store('src', S.src); S.d = null; S.err = ''; S.health = null; loadPc(); render(); load(); } }, Object.entries(SRC).map(([k, v]) => el('option', { value: k }, v.t))); src.value = S.src;
    const top = el('div', { class: 'top' }, el('button', { class: 'ib burger', type: 'button', 'aria-label': 'Mở menu', 'aria-controls': 'side', onclick: () => shell.classList.toggle('menu-on') }, icon('menu')), el('div', { class: 'tt' }, el('h1', {}, M[1]), el('p', {}, M[4])),
      el('div', { class: 'tools' }, src, on ? el('button', { class: 'ib', type: 'button', 'aria-label': 'Tải lại số liệu', disabled: S.busy, onclick: load }, icon('refresh')) : null));
    let body; try { body = M[3] && !on ? [login()] : M[3] && !d ? [S.err ? el('div', { class: 'note bad', role: 'alert' }, S.err, ' ', el('button', { class: 'lnk', type: 'button', onclick: load }, 'Thử lại')) : el('div', { class: 'card load', role: 'status' }, 'Đang đọc số liệu…')] : VIEW[id](d); } catch (e) { console.error(e); body = [el('div', { class: 'note bad', role: 'alert' }, 'Mục này chưa hiện được: ' + e.message)]; }
    const shell = el('div', { class: 'shell' + (open ? ' menu-on' : '') }, side, el('div', { class: 'veil', onclick: () => shell.classList.remove('menu-on') }), el('main', {}, top, S.src === 'stage' ? el('div', { class: 'note' }, badge('test'), ' Đây là số liệu thử trên staging, không phản ánh tình hình kinh doanh.') : null, el('div', { class: 'body', 'data-view': id }, body), d && M[3] ? el('p', { class: 'stamp' }, badge(S.src === 'prod' ? 'live' : 'test'), ` Đọc lúc ${hm(d.at)} từ ${SRC[S.src].sub}`) : null));
    root.replaceChildren(shell); document.title = `${M[1]} – Camday`; scrollTo(0, y);
  }
  const tip = document.getElementById('tip'), show = e => { const n = e.target.closest && e.target.closest('[data-tip]'); if (!n) { tip.hidden = true; return; } tip.textContent = n.dataset.tip; tip.hidden = false; const r = n.getBoundingClientRect(), w = tip.offsetWidth; tip.style.left = Math.max(8, Math.min(innerWidth - w - 8, r.left + r.width / 2 - w / 2)) + 'px'; tip.style.top = Math.max(8, r.top - tip.offsetHeight - 6) + 'px'; };
  ['pointerover', 'focusin'].forEach(t => document.addEventListener(t, show)); addEventListener('scroll', () => { tip.hidden = true; }, { passive: true });
  addEventListener('keydown', e => { if (e.key === 'Escape') { tip.hidden = true; const s = document.querySelector('.menu-on'); if (s) s.classList.remove('menu-on'); } });
  addEventListener('hashchange', () => { const s = document.querySelector('.menu-on'); if (s) s.classList.remove('menu-on'); render(); scrollTo(0, 0); });
  document.documentElement.dataset.theme = store('theme') || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  render(); loadContent(); load();
})();
