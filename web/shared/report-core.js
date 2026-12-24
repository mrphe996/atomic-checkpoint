/* Camday — parent reports (browser + Node + Deno). One source of truth for:
   the exam estimate and revision plan (dashboard card, weekly e-mail) and the e-mail templates
   (weekly report, placement result) that the mailer sends.
   Used by: web/app.js (dashboard), supabase/functions/mailer (e-mails), tests/report-core.test.mjs. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.ReportCore = factory();
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  const PRIOR = 35;   // shortcut: a unit with no Unit Test yet counts as 35% – "if you sat it today" you have not covered it; upgrade to practice-based priors when practice accuracy is stored per unit
  const SUBJ = { 0: ['Science', 'Khoa học'], 1: ['Mathematics', 'Toán'], 2: ['English', 'Tiếng Anh'] };
  const courseName = (code, lang = 'en') => `${SUBJ[Math.floor(code / 10)][lang === 'vi' ? 1 : 0]} Stage ${code % 10}`;
  const isCheckpoint = code => code % 10 === 6 || code % 10 === 9;   // Cambridge Primary (6) and Lower Secondary (9) Checkpoint

  // units: [{ unit, n, t }]; best: { unit: best Unit Test % }. Checkpoint reports on a 0–6.0 scale; ours is a straight line from % (an estimate, not Cambridge's conversion).
  function estimate(units, best) {
    const rows = units.map(u => ({ ...u, best: best[u.unit] == null ? null : Math.round(Number(best[u.unit])) }));
    const tested = rows.filter(r => r.best != null), total = rows.length || 1;
    const pct = Math.round(rows.reduce((s, r) => s + (r.best == null ? PRIOR : r.best), 0) / total);
    const spread = Math.round(6 + 14 * (1 - tested.length / total));   // fewer tests, wider range
    const scale = p => Math.round(Math.max(0, Math.min(6, p / 100 * 6)) * 10) / 10;
    return { pct, scale: scale(pct), low: scale(pct - spread), high: scale(pct + spread), tested: tested.length, total: rows.length, rows };
  }
  // Checkpoint sittings are in April and October; returns the next few as { key: 'YYYY-MM', date }.
  function sessions(now = new Date(), n = 3) {
    const out = []; let y = now.getFullYear();
    while (out.length < n) { for (const [m, d] of [[4, 20], [10, 15]]) { const date = new Date(y, m - 1, d); if (date > now && out.length < n) out.push({ key: `${y}-${String(m).padStart(2, '0')}`, date }); } y++; }
    return out;
  }
  const sessionDate = key => { const [y, m] = key.split('-').map(Number); return new Date(y, m - 1, m === 4 ? 20 : 15); };
  const sessionLabel = (key, lang = 'en') => { const [y, m] = key.split('-').map(Number); return lang === 'vi' ? `tháng ${m}/${y}` : `${m === 4 ? 'April' : 'October'} ${y}`; };
  const weeksLeft = (key, now = new Date()) => Math.ceil((sessionDate(key) - now) / 6048e5);
  // Revision plan: weakest and untested units first, the last weeks kept for mock papers.
  function plan(est, weeks) {
    const todo = est.rows.filter(r => r.best == null || r.best < 80).sort((a, b) => (a.best == null ? -1 : a.best) - (b.best == null ? -1 : b.best) || a.n - b.n);
    if (weeks <= 0) return { weeks: [], todo, mock: 0 };
    const mock = weeks >= 6 ? 2 : weeks >= 3 ? 1 : 0, study = Math.max(1, weeks - mock), per = Math.max(1, Math.ceil(todo.length / study));
    const out = []; for (let w = 0; w < study && w * per < todo.length; w++) out.push({ week: w + 1, units: todo.slice(w * per, (w + 1) * per) });
    for (let k = 0; k < mock && out.length < weeks; k++) out.push({ week: out.length + 1, mock: true });
    return { weeks: out, todo, mock };
  }

  // ---------- e-mails ----------
  const T = {
    en: { hi: n => `Hello,`, wk: n => `${n}'s week on Camday`, mins: 'minutes of study', lessons: 'lessons finished', qs: 'practice questions done', prev: m => `last week: ${m} min`, first: 'Totals since starting',
      tests: 'Unit Tests this week', none: 'No Unit Test this week.', passed: 'passed', notyet: 'not passed yet', weak: 'Needs more work', allGood: 'No weak units at the moment – well done.',
      next: 'Next week', cont: (u) => `Carry on with ${u}.`, redo: u => `Practise ${u} again, then retake its Unit Test.`, idle: n => `${n} did not study this week. 20 minutes a day keeps the streak going.`,
      est: c => isCheckpoint(c) ? 'Checkpoint estimate (if sat today)' : 'End-of-stage estimate (if sat today)', estLine: e => `about ${e.scale} / 6.0 (range ${e.low}–${e.high}), from ${e.tested} of ${e.total} Unit Tests`, estRange: e => `range ${e.low}–${e.high}, from ${e.tested} of ${e.total} Unit Tests`,
      weeks: (w, k) => `${w} weeks to the ${k} sitting`, open: 'See the latest report (no login)', unsub: 'Stop these weekly e-mails', why: n => `You get this because study reports are switched on for ${n} on Camday.`,
      plSub: n => `${n}'s placement quiz result – Camday`, plTitle: n => `${n}'s placement quiz`, plLvl: (s, p) => `Stage ${s} quiz: ${p}%`, plReady: s => `Ready to start Stage ${s}.`, plBack: s => `We suggest studying Stage ${s} first.`,
      plGaps: 'Units that are not secure yet (below 60%)', plNoGaps: 'Every unit is secure.', plPlan: 'With a Camday plan, your child gets a gap-repair practice set for each of these units, then the full course.', plCta: 'See the plans', est0: 'Estimate',
      hw: 'Homework from school', hwDue: d => `due ${d}`, hwDone: 'done', hwStarted: 'started, not passed yet', hwTodo: 'not started' },
    vi: { hi: n => `Kính gửi Quý phụ huynh,`, wk: n => `Tuần học của ${n} trên Camday`, mins: 'phút học', lessons: 'bài học đã xong', qs: 'câu luyện tập đã làm', prev: m => `tuần trước: ${m} phút`, first: 'Tổng từ khi bắt đầu',
      tests: 'Unit Test trong tuần', none: 'Tuần này con chưa làm Unit Test nào.', passed: 'đạt', notyet: 'chưa đạt', weak: 'Cần ôn thêm', allGood: 'Hiện chưa có unit nào yếu – rất tốt.',
      next: 'Tuần tới', cont: u => `Học tiếp ${u}.`, redo: u => `Ôn lại ${u}, rồi làm lại Unit Test.`, idle: n => `Tuần này ${n} chưa học. Mỗi ngày 20 phút là đủ giữ nhịp học.`,
      est: c => isCheckpoint(c) ? 'Dự đoán điểm Checkpoint (nếu thi hôm nay)' : 'Dự đoán bài kiểm tra cuối Stage (nếu thi hôm nay)', estLine: e => `khoảng ${e.scale} / 6.0 (từ ${e.low} đến ${e.high}), dựa trên ${e.tested}/${e.total} Unit Test`, estRange: e => `từ ${e.low} đến ${e.high}, dựa trên ${e.tested}/${e.total} Unit Test`,
      weeks: (w, k) => `còn ${w} tuần đến kỳ thi ${k}`, open: 'Xem báo cáo mới nhất (không cần đăng nhập)', unsub: 'Ngừng nhận email hằng tuần', why: n => `Quý phụ huynh nhận email này vì báo cáo học tập của ${n} trên Camday đang bật.`,
      plSub: n => `Kết quả kiểm tra đầu vào của ${n} – Camday`, plTitle: n => `Kết quả kiểm tra đầu vào của ${n}`, plLvl: (s, p) => `Bài kiểm tra Stage ${s}: ${p}%`, plReady: s => `Con đã sẵn sàng học Stage ${s}.`, plBack: s => `Camday khuyên con nên học Stage ${s} trước.`,
      plGaps: 'Các unit con chưa vững (dưới 60%)', plNoGaps: 'Con đã vững tất cả các unit.', plPlan: 'Khi đăng ký gói Camday, con có bộ bài tập vá lỗ hổng cho từng unit trên, sau đó học toàn bộ khoá học.', plCta: 'Xem các gói học', est0: 'Dự đoán',
      hw: 'Bài về nhà của trường', hwDue: d => `hạn ${d}`, hwDone: 'đã xong', hwStarted: 'đang làm, chưa đạt', hwTodo: 'chưa bắt đầu' }
  };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const unitName = (u, lang) => `${courseName(Math.floor(Number(String(u.unit).match(/stage(\d+)/)[1])), lang)} · Unit ${u.n}${u.t ? ': ' + u.t : ''}`;
  const pageHtml = (title, parts, foot) => `<!doctype html><html><body style="margin:0;background:#F4F1EA;font-family:Arial,Helvetica,sans-serif;color:#1D2433">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:24px 12px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:#fff;border-radius:16px;overflow:hidden">
<tr><td style="background:#1D2433;padding:18px 24px;color:#fff;font-size:20px;font-weight:bold">Camday<span style="color:#F3BF69">*</span></td></tr>
<tr><td style="padding:24px"><h1 style="margin:0 0 16px;font-size:22px">${esc(title)}</h1>${parts.join('')}</td></tr>
<tr><td style="padding:16px 24px;background:#FAF8F3;color:#6B7280;font-size:12px;line-height:1.5">${foot}</td></tr></table></td></tr></table></body></html>`;
  const h2 = t => `<h2 style="margin:22px 0 8px;font-size:16px">${esc(t)}</h2>`;
  const p = (t, extra = '') => `<p style="margin:0 0 8px;font-size:15px;line-height:1.5;${extra}">${t}</p>`;
  const bar = (label, pct, low) => `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 6px"><tr><td style="font-size:14px;padding:2px 0">${esc(label)}</td><td width="60" align="right" style="font-size:14px;font-weight:bold">${pct}%</td></tr>
<tr><td colspan="2"><div style="background:#EEF1F5;border-radius:6px;height:10px"><div style="width:${Math.max(2, Math.min(100, pct))}%;background:${low ? '#E8590C' : '#2F9E44'};height:10px;border-radius:6px"></div></div></td></tr></table>`;
  const btn = (href, t) => `<p style="margin:20px 0 4px"><a href="${esc(href)}" style="display:inline-block;background:#F3BF69;color:#1D2433;text-decoration:none;font-weight:bold;padding:12px 20px;border-radius:10px">${esc(t)}</a></p>`;
  const stat = (big, small) => `<td width="33%" align="center" style="padding:12px 6px;background:#F4F8FD;border-radius:12px"><div style="font-size:26px;font-weight:bold">${big}</div><div style="font-size:12px;color:#6B7280">${esc(small)}</div></td>`;

  // d: { lang, name, first, mins, homework?:[{unit,n,t,due,passed,started}], mins_prev, lessons, questions, tests:[{unit,n,t,pct,passed}], current:{unit,n,t}, courses:[{code, units:[{unit,n,t,best}]}], exam, unsub, site }
  // d.live: the same report on the page #report-… of the site (no letter around it)
  function weeklyEmail(d, now = new Date()) {
    const L = T[d.lang === 'vi' ? 'vi' : 'en'], lang = d.lang === 'vi' ? 'vi' : 'en', site = d.site || 'https://camday.academy';
    const weak = []; (d.courses || []).forEach(c => c.units.forEach(u => { if (u.best != null && u.best < 70) weak.push(u); }));
    const next = d.mins <= 0 ? [L.idle(d.name)] : [];
    if (d.current) next.push(L.cont(unitName(d.current, lang)));
    weak.slice(0, 2).forEach(u => next.push(L.redo(unitName(u, lang))));
    const ests = (d.courses || []).map(c => ({ c, e: estimate(c.units, Object.fromEntries(c.units.map(u => [u.unit, u.best]))) }));
    const exam = d.exam || sessions(now, 1)[0].key, wl = weeksLeft(exam, now);
    const tline = t => `${unitName(t, lang)} – ${t.pct}% (${t.passed ? L.passed : L.notyet})`;
    // school homework (only for students of a class): unit, due date, done = its Unit Test passed
    const hw = d.homework || [], due = x => new Date(x + 'T00:00:00Z').toLocaleDateString(lang === 'vi' ? 'vi-VN' : 'en-GB', { day: 'numeric', month: 'short', timeZone: 'UTC' });
    const hline = h => `${unitName(h, lang)} – ${L.hwDue(due(h.due))}: ${h.passed ? L.hwDone : h.started ? L.hwStarted : L.hwTodo}`;
    const text = [L.hi(d.name), '', L.wk(d.name) + (d.first ? ` (${L.first})` : ''),
      `${d.mins} ${L.mins}${d.mins_prev != null && !d.first ? ` (${L.prev(d.mins_prev)})` : ''} · ${d.lessons} ${L.lessons} · ${d.questions} ${L.qs}`, '',
      ...(hw.length ? [L.hw + ':', ...hw.map(h => '- ' + hline(h)), ''] : []),
      L.tests + ':', ...(d.tests.length ? d.tests.map(t => '- ' + tline(t)) : [L.none]), '',
      L.weak + ':', ...(weak.length ? weak.map(u => `- ${unitName(u, lang)} (${u.best}%)`) : [L.allGood]), '',
      ...ests.flatMap(({ c, e }) => [`${L.est(c.code)} – ${courseName(c.code, lang)}: ${L.estLine(e)}; ${L.weeks(wl, sessionLabel(exam, lang))}`]), '',
      L.next + ':', ...next.map(x => '- ' + x), '', `${L.open}: ${site}/#report-${d.unsub}`, '', L.why(d.name), `${L.unsub}: ${site}/#unsub-${d.unsub}`].join('\n');
    const html = pageHtml(L.wk(d.name), [
      p(esc(L.hi(d.name))), d.first ? p(esc(L.first), 'color:#6B7280;font-size:13px') : '',
      `<table role="presentation" width="100%" cellpadding="0" cellspacing="6"><tr>${stat(d.mins, L.mins)}${stat(d.lessons, L.lessons)}${stat(d.questions, L.qs)}</tr></table>`,
      d.mins_prev != null && !d.first ? p(esc(L.prev(d.mins_prev)), 'color:#6B7280;font-size:13px') : '',
      hw.length ? h2(L.hw) + `<ul style="margin:0;padding-left:20px;font-size:15px;line-height:1.6">${hw.map(h => `<li${h.passed ? '' : ' style="color:#B54708"'}>${esc(hline(h))}</li>`).join('')}</ul>` : '',
      h2(L.tests), d.tests.length ? d.tests.map(t => bar(`${unitName(t, lang)} – ${t.passed ? L.passed : L.notyet}`, Math.round(t.pct), !t.passed)).join('') : p(esc(L.none)),
      h2(L.weak), weak.length ? weak.map(u => bar(unitName(u, lang), u.best, true)).join('') : p(esc(L.allGood)),
      ...ests.map(({ c, e }) => h2(`${L.est(c.code)} – ${courseName(c.code, lang)}`) + p(`<b style="font-size:20px">${e.scale} / 6.0</b> &nbsp;${esc(L.estRange(e))}`) + p(esc(L.weeks(wl, sessionLabel(exam, lang))), 'color:#6B7280;font-size:13px')),
      h2(L.next), `<ul style="margin:0;padding-left:20px;font-size:15px;line-height:1.6">${next.map(x => `<li>${esc(x)}</li>`).join('')}</ul>`, d.live ? '' : btn(`${site}/#report-${d.unsub}`, L.open)
    ], `${d.live ? '' : esc(L.why(d.name)) + '<br>'}<a href="${esc(site)}/#unsub-${esc(d.unsub)}" style="color:#6B7280">${esc(L.unsub)}</a>`);
    return { text, html };
  }
  // d: { lang, name, chose_stage, quiz_stage, results: { code: { pct, units:[{n,t,pct}] } }, site }
  function placementEmail(d) {
    const L = T[d.lang === 'vi' ? 'vi' : 'en'], lang = d.lang === 'vi' ? 'vi' : 'en', site = d.site || 'https://camday.academy';
    const subj = Object.entries(d.results || {}).map(([code, r]) => ({ code: Number(code), r, gaps: (r.units || []).filter(u => u.pct < 60) }));
    const anyGap = subj.some(s => s.gaps.length);
    const text = [L.hi(d.name), '', L.plTitle(d.name), '', ...subj.flatMap(s => [`${courseName(s.code, lang)} – ${L.plLvl(d.quiz_stage, s.r.pct)}`, s.r.pct < 50 ? L.plBack(d.quiz_stage) : L.plReady(d.chose_stage),
      `${L.plGaps}:`, ...(s.gaps.length ? s.gaps.map(u => `- Unit ${u.n}: ${u.t} (${u.pct}%)`) : [L.plNoGaps]), '']), anyGap ? L.plPlan : '', `${L.plCta}: ${site}/#plans`].join('\n');
    const html = pageHtml(L.plTitle(d.name), [p(esc(L.hi(d.name))), ...subj.map(s => h2(`${courseName(s.code, lang)} – ${L.plLvl(d.quiz_stage, s.r.pct)}`)
      + p(`<b>${esc(s.r.pct < 50 ? L.plBack(d.quiz_stage) : L.plReady(d.chose_stage))}</b>`) + (s.r.units || []).map(u => bar(`Unit ${u.n}: ${u.t}`, u.pct, u.pct < 60)).join('')
      + p(esc(s.gaps.length ? `${L.plGaps}: ${s.gaps.map(u => 'Unit ' + u.n).join(', ')}` : L.plNoGaps), 'margin-top:8px')),
      anyGap ? p(esc(L.plPlan), 'margin-top:16px') : '', btn(site + '/#plans', L.plCta)], 'Camday · support@camday.academy');
    return { subject: L.plSub(d.name), text, html };
  }
  function render(kind, d, now) { if (kind === 'weekly_report') return weeklyEmail(d, now); if (kind === 'placement_result') return placementEmail(d); return null; }
  return { sessionLabel, estimate, sessions, sessionDate, weeksLeft, plan, courseName, isCheckpoint, weeklyEmail, placementEmail, render, PRIOR };
});
