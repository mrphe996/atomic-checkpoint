/* Camday – trang điều hành: phép tính thuần (không DOM, không mạng), kiểm bằng tests/hq-core.test.mjs. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(); else root.HQCore = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  const DAY = 864e5;
  // "1.375.000đ" → { cur: 'VND', v: 1375000 } · "US$49" → { cur: 'USD', v: 49 }
  function money(s) {
    s = String(s || ''); const usd = /\$|USD/i.test(s), raw = (s.match(/\d[\d.,]*/) || [''])[0];
    if (!raw) return null;
    return usd ? { cur: 'USD', v: parseFloat(raw.replace(/,/g, '')) } : /đ|₫|VND/i.test(s) ? { cur: 'VND', v: parseInt(raw.replace(/[.,]/g, ''), 10) } : null;
  }
  const PAID = ['bank', 'card'];   // 'test' = mua thử không thu tiền, 'admin' = mở tay, 'org' = trường trả
  /* Một lần chuyển tiền mở 1–3 khoá, và mỗi dòng enrolments đều ghi TỔNG tiền: gộp theo học viên + số tiền + thời điểm để không cộng trùng. */
  function payments(users, marks) {
    const out = new Map();
    for (const u of users || []) for (const x of (u && u.learners) || []) for (const e of x.enrolments || []) {
      const m = money(e.amount); if (!PAID.includes(e.method) || !m || !m.v || e.status === 'refunded') continue;   // đã hoàn tiền thì không còn là doanh thu
      const k = [x.learner.id, e.method, e.amount, e.term, String(e.created_at).slice(0, 19)].join('|');
      const p = out.get(k) || { learner: x.learner.id, name: x.learner.nickname, stages: [], ...m, method: e.method, term: e.term || '6m', at: e.created_at, ends: e.expires_at, status: e.status, mark: markOf(x.learner.id, x.tester, marks) };
      p.stages.push(e.stage); out.set(k, p);
    }
    return [...out.values()].sort((a, b) => String(b.at).localeCompare(String(a.at)));
  }
  const markOf = (id, tester, marks) => (tester ? 'test' : (marks || {})[id] || 'unknown');
  // tổng theo loại tiền: thật, chưa phân loại, thử nghiệm (không bao giờ cộng hai loại tiền với nhau)
  function revenue(list, vat) {
    const r = {};
    for (const p of list) { const c = r[p.cur] = r[p.cur] || { real: 0, unknown: 0, test: 0, n: 0 }; c[p.mark] += p.v; if (p.mark !== 'test') c.n++; }
    for (const [cur, c] of Object.entries(r)) { c.gross = c.real + c.unknown; c.net = cur === 'VND' ? Math.round(c.gross / (1 + (vat || 0) / 100)) : c.gross; }
    return r;
  }
  function byMonth(list, cur, now, n) {
    const d = new Date(now), out = [];
    for (let i = n - 1; i >= 0; i--) { const m = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() - i, 1)).toISOString().slice(0, 7); out.push({ k: m, v: 0 }); }
    for (const p of list) if (p.cur === cur && p.mark !== 'test') { const m = new Date(Date.parse(p.at) + 7 * 36e5).toISOString().slice(0, 7), o = out.find(x => x.k === m); if (o) o.v += p.v; }   // tháng theo giờ Việt Nam
    return out;
  }
  // phiếu "Tôi đã chuyển khoản": khách TỰ BÁO, chưa phải doanh thu
  function claims(reports, now) {
    return (reports || []).filter(r => r.kind === 'billing' && r.status === 'open' && /^VietQR: /.test(r.message || '')).map(r => {
      const part = r.message.split(' · '), m = money(part[1]);
      return { id: r.id, learner: r.learner_id, v: m ? m.v : null, cur: m ? m.cur : 'VND', year: /12M\b/.test(part[0]), stages: ((part[0].match(/CAMDAY \w+((?: \d{1,2}(?![\dM]))*)/) || [])[1] || '').trim().split(' ').filter(Boolean).map(Number), at: r.created_at, days: Math.floor((now - Date.parse(r.created_at)) / DAY) };
    }).sort((a, b) => b.days - a.days);
  }
  // lỗi do trình duyệt hoặc ứng dụng chèn vào, không phải lỗi của Camday
  const NOISE = [[/ResizeObserver loop/, 'Cảnh báo vô hại của trình duyệt'], [/zaloJSV2/, 'Trình duyệt trong Zalo tự chèn mã']];
  function errors(rows, now) {
    const g = new Map();
    for (const e of rows || []) { const k = String(e.msg || '').slice(0, 140), x = g.get(k) || { msg: k, n: 0, week: 0, last: '', route: e.route || '', release: e.release || '', noise: (NOISE.find(([re]) => re.test(k)) || [])[1] || null };
      x.n++; if (now - Date.parse(e.at) < 7 * DAY) x.week++; if (e.at > x.last) { x.last = e.at; x.route = e.route || ''; x.release = e.release || ''; } g.set(k, x); }
    return [...g.values()].sort((a, b) => !!a.noise - !!b.noise || b.week - a.week || b.n - a.n);
  }
  const ending = (list, now, days) => list.filter(p => p.mark !== 'test' && p.status === 'active' && p.ends && Date.parse(p.ends) - now < days * DAY && Date.parse(p.ends) > now);
  /* Danh sách "cần bạn": chỉ việc người quyết được, việc chạm tiền của khách đứng trước. */
  function decisions(d, now) {
    const o = d.overview || {}, out = [], add = (rank, id, t, why, go, act) => out.push({ rank, id, t, why, go, act });
    const wait = (d.claims || []).filter(c => markOf(c.learner, false, d.marks) !== 'test');
    if (wait.length) add(1, 'claims', `Đối chiếu ${wait.length} phiếu khách báo đã chuyển khoản`, `Phiếu cũ nhất đã ${wait[0].days} ngày. Mở sao kê ngân hàng: có tiền thì mở khoá, không có thì đóng phiếu.`, 'revenue', 'Xem phiếu');
    const rq = (d.orgRequests || []).filter(r => r.status === 'open'); if (rq.length) add(2, 'orgs', `Báo giá cho ${rq.length} trường hoặc trung tâm`, 'Mỗi yêu cầu tối thiểu 50 tài khoản.', 'schools', 'Xem yêu cầu');
    const end = ending(d.payments || [], now, 14); if (end.length) add(3, 'renew', `${end.length} gói sắp hết hạn trong 14 ngày`, 'Email nhắc tự gửi trước 14 và 3 ngày. Bạn chỉ cần gọi khi khách không trả lời.', 'revenue', 'Xem gói');
    const bad = (d.errors || []).filter(e => !e.noise && e.week); if (bad.length) add(4, 'errors', `Trang web có ${bad.length} lỗi trong 7 ngày qua`, 'Khách có thể đã gặp trục trặc. Chi tiết nằm ở mục Vận hành để chuyển cho người sửa.', 'ops', 'Xem lỗi');
    if (o.pending_marking) add(5, 'mark', `Chấm ${o.pending_marking} bài đang chờ`, 'Học sinh chưa có điểm cho tới khi chấm xong.', 'learning', 'Xem bài');
    if (o.open_reports - (d.claims || []).length > 0) add(6, 'qrep', `Kiểm ${o.open_reports - d.claims.length} câu hỏi bị báo lỗi`, 'Học sinh báo câu hỏi có vấn đề. Sửa trong trang Admin.', 'content', 'Xem mục Nội dung');
    const un = new Set((d.payments || []).filter(p => p.mark === 'unknown').map(p => p.learner)).size; if (un) add(7, 'class', `Cho biết ${un} người đã trả tiền là khách thật hay thử nghiệm`, 'Chỉ cần chọn một lần, để doanh thu không lẫn giao dịch thử.', 'revenue', 'Chọn');
    const fresh = (d.people || []).filter(p => p.fresh && p.waiting).length; if (fresh) add(8, 'access', `${fresh} học viên mới chưa có khoá học nào`, 'Nếu muốn cho học, bạn bấm Chọn khoá ở tên của em.', 'customers', 'Cấp quyền');
    return out.sort((a, b) => a.rank - b.rank);
  }
  /* Người đăng ký, mới nhất trước. Mỗi học viên một dòng; tài khoản chưa có hồ sơ học viên vẫn hiện để không bị bỏ sót. */
  function people(learners, accounts, users, now) {
    const acc = new Map((accounts || []).map(a => [a.id, a])), en = new Map();
    for (const u of users || []) for (const x of (u && u.learners) || []) for (const e of x.enrolments || []) en.set(x.learner.id + '|' + e.stage, e);
    const row = (id, a, at, o) => ({ id, email: a.email || '', role: a.role || '', off: !!a.disabled, at, fresh: now - Date.parse(at) < 30 * DAY, ...o });
    const out = (learners || []).map(l => { const a = acc.get(l.account_id) || {}, has = (l.enrolments || []).map(s => { const e = en.get(l.id + '|' + s); return { stage: s, method: e ? e.method : '', live: e ? e.status === 'active' && (!e.expires_at || Date.parse(e.expires_at) > now) : null }; });
      return row(l.id, { ...a, email: l.email }, l.created_at, { learner: true, account: l.account_id, name: l.nickname, stage: l.stage, tester: !!l.tester, has, waiting: !has.length && !l.tester && !a.disabled && a.role !== 'admin' }); });
    for (const a of accounts || []) if (!Number(a.learners)) out.push(row(a.id, a, a.created_at, { learner: false, account: a.id, name: a.display_name || a.email, has: [], waiting: false }));
    return out.sort((x, y) => String(y.at).localeCompare(String(x.at)));
  }
  /* Một ô môn + Stage của một học viên. Trang này chỉ mở ô trống và thu lại ô mở tay: hàm của máy chủ xoá cả dòng khi thu, và không gia hạn được khoá đã hết hạn. */
  function cell(e, now) {
    if (!e) return { k: 'free', can: true, held: false };
    const live = e.status === 'active' && (!e.expires_at || Date.parse(e.expires_at) > now);
    if (e.method === 'admin') return { k: 'hand', can: true, held: true };
    return { k: !live ? (e.status === 'refunded' ? 'refunded' : 'ended') : e.method === 'org' ? 'org' : e.method === 'test' ? 'trial' : 'paid', can: false, held: live, ends: e.expires_at || null };
  }
  /* Sẽ mở những khoá nào. subs: 0 Khoa học, 10 Toán, 20 Tiếng Anh; levels: các Stage, 0 = đúng Stage của từng em. Khoá đã có hoặc từng có thì bỏ qua, để không đụng tới khoá khách đã trả tiền. */
  function grantPlan(rows, subs, levels) {
    const items = [], noStage = []; let had = 0;
    for (const p of rows) { if (!p.learner || p.off) continue; const L = [...new Set(levels.map(v => v || Number(p.stage)))].filter(n => n >= 1 && n <= 9).sort((a, b) => a - b); if (!L.length) { if (levels.length) noStage.push(p.name); continue; }
      for (const b of subs) for (const n of L) if (p.has.some(h => h.stage === b + n)) had++; else items.push({ id: p.id, account: p.account, name: p.name, stage: b + n, on: true }); }
    return { items, had, noStage };
  }
  // sổ chi phí: chi hằng tháng và chi một lần trong 30 ngày, tách theo loại tiền; token AI 30 ngày
  function ledger(rows, now) {
    const month = {}, once = {}; let tokens = 0, runs = 0;
    for (const r of rows || []) { const recent = now - Date.parse(r.date) < 30 * DAY;
      if (r.amount) { const t = r.per === 'month' ? month : recent ? once : null; if (t) t[r.cur] = (t[r.cur] || 0) + r.amount; }
      if (r.tokens && recent) { tokens += r.tokens; runs++; } }
    return { month, once, tokens, runs };
  }
  // nhập file JSON: chỉ nhận đúng các trường đã biết, bỏ dòng hỏng
  function cleanLedger(x) {
    return (Array.isArray(x) ? x : []).map(r => ({ id: String((r || {}).id || '').slice(0, 40), date: String((r || {}).date || '').slice(0, 10), name: String((r || {}).name || '').slice(0, 120), cur: (r || {}).cur === 'USD' ? 'USD' : 'VND', amount: Math.max(0, Number((r || {}).amount) || 0), per: (r || {}).per === 'month' ? 'month' : 'once', tokens: Math.max(0, Math.round(Number((r || {}).tokens) || 0)), note: String((r || {}).note || '').slice(0, 200) }))
      .filter(r => r.name && /^\d{4}-\d\d-\d\d$/.test(r.date) && (r.amount || r.tokens));
  }
  return { people, grantPlan, cell, money, payments, revenue, byMonth, claims, errors, ending, decisions, ledger, cleanLedger, markOf };
});
