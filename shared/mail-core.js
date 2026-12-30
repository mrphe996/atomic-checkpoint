/* Camday — every letter to a family (browser + Node + Deno): one frame and one set of blocks, each made twice, as HTML for the mailbox and as plain text.
   Letters: welcome, code, the day's result, a finished unit, the weekly report, the placement quiz, a payment, a plan that ends, a pause in learning; any other letter gets the frame around its own words.
   Used by: supabase/functions/mailer (sends them), web/family.js (the report page), tests/mail-core.test.mjs.
   Gmail reads tables, widths and inline styles: no flex, no SVG, no web fonts, no position; every colour stands beside its background, because its dark mode changes both. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./report-core.js'));
  else root.MailCore = factory(root.ReportCore);
})(typeof globalThis !== 'undefined' ? globalThis : this, function (R) {
  const INK = '#222222', SOFT = '#575757', LINE = '#D6D6D2', GOOD = '#287C34', LOW = '#C2410C';
  const BAND = { good: '#C9F4C6', info: '#E1E7FC', act: '#FFF0A3', care: '#FBE4EF' };   // the pastel fields of the site: done, to know, to do, a kind word
  const FONT = "font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif";
  const ART = ['family', 'calculator', 'microscope', 'book', 'books', 'trophy', 'notebook', 'magnifier', 'gradcap', 'hourglass', 'clock', 'lock', 'envelope'];   // drawings of the site as PNG: tools/mail_icons.py
  const FREE = ['1', '3'];   // the units open without a plan (TestRules.FREE_UNITS; tests/mail-core.test.mjs compares)
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const rich = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>'), bare = s => String(s).replace(/\*\*(.+?)\*\*/g, '$1');

  /* ---------- blocks: { h: HTML, t: text } ---------- */
  const table = (rows, style = '', at = '') => `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"${at} style="border-collapse:collapse;${style}">${rows}</table>`;
  const para = (s, style = '') => ({ h: `<p style="margin:0 0 12px;font-size:16px;line-height:24px;${style}">${rich(s)}</p>`, t: bare(s) + '\n' });
  const small = s => ({ h: `<p style="margin:0 0 12px;font-size:14px;line-height:20px;color:${SOFT}">${rich(s)}</p>`, t: bare(s) + '\n' });
  const head = s => ({ h: `<h2 style="margin:20px 0 8px;font-size:18px;line-height:24px;font-weight:700;color:${INK}">${esc(s)}</h2>`, t: `\n${s}\n` });
  // two or three numbers side by side, ruled like a page of a contact book
  const stats = rows => ({ h: table(`<tr>${rows.map(([big, what], i) => `<td width="${Math.floor(100 / rows.length)}%" align="center" valign="top" style="padding:9px 4px;${i ? `border-left:1px solid ${LINE};` : ''}"><div style="font-size:28px;line-height:32px;font-weight:800;color:${INK}">${esc(big)}</div><div style="font-size:13px;line-height:18px;color:${SOFT}">${esc(what)}</div></td>`).join('')}</tr>`, `margin:4px 0 14px;border-top:2px solid ${INK};border-bottom:2px solid ${INK}`), t: rows.map(r => r.join(' ')).join(' · ') + '\n' });
  // a labelled bar; the number is always written beside it
  const bar = (label, pct, low) => { const w = Math.max(2, Math.min(100, Math.round(pct))), cell = (n, c) => (n ? `<td width="${n}%" bgcolor="${c}" style="background:${c};height:10px;line-height:10px;font-size:0">&nbsp;</td>` : '');
    return { h: table(`<tr><td style="padding:2px 0;font-size:15px;line-height:21px;color:${INK}">${esc(label)}</td><td width="56" align="right" valign="top" style="padding:2px 0;font-size:15px;line-height:21px;font-weight:700;color:${INK}">${Math.round(pct)}%</td></tr>`) + table(`<tr>${cell(w, low ? LOW : GOOD)}${cell(100 - w, '#E4E4E4')}</tr>`, 'margin:0 0 10px'), t: `- ${label}: ${Math.round(pct)}%\n` }; };
  // what was done: a tick, a title, a line about it
  const ticks = rows => ({ h: table(rows.map(r => (r.over ? `<tr><td colspan="2" style="padding:0 0 6px;font-size:14px;line-height:20px;color:${SOFT}">${esc(r.over)}</td></tr>` : '') + `<tr><td width="28" valign="top" style="font-size:18px;line-height:24px;font-weight:800;color:${r.ok ? GOOD : SOFT}">${r.ok ? '&#10003;' : '&#8226;'}</td><td valign="top" style="padding:0 0 8px;font-size:16px;line-height:23px;color:${INK}">${r.note || r.b ? `<b>${esc(r.title)}</b>` : esc(r.title)}${r.note ? `<br><span style="font-size:14px;line-height:20px;color:${SOFT}">${esc(r.note)}</span>` : ''}</td></tr>`).join('')), t: rows.map(r => (r.over ? r.over + '\n' : '') + `${r.ok ? '✓' : '-'} ${r.title}${r.note ? ` (${r.note})` : ''}\n`).join('') });
  // what needs work: how many went wrong, in which lesson, an example, the way back to it
  const fixes = rows => ({ h: table(rows.map((r, i) => `<tr><td width="54" valign="top" align="center" style="padding:9px 10px 9px 0;${i ? `border-top:1px solid ${LINE};` : ''}"><div style="font-size:26px;line-height:30px;font-weight:800;color:${LOW}">${esc(r.count)}</div><div style="font-size:12px;line-height:15px;color:${SOFT}">${esc(r.unit)}</div></td><td valign="top" style="padding:9px 0;${i ? `border-top:1px solid ${LINE};` : ''}font-size:16px;line-height:23px;color:${INK}"><b>${esc(r.title)}</b>${r.note ? `<br><span style="font-size:15px;line-height:22px">${esc(r.note)}</span>` : ''}${r.eg.map(x => `<br><span style="font-size:14px;line-height:21px;color:${SOFT}">${esc(x)}</span>`).join('')}</td></tr>`).join(''), 'margin:0 0 6px'), t: rows.map(r => `- ${r.title}: ${r.count} ${r.unit}${r.note ? `. ${r.note}` : ''}\n${r.eg.map(x => `  ${x}\n`).join('')}`).join('') });
  const facts = rows => ({ h: table(rows.filter(Boolean).map(([k, v]) => `<tr><td width="38%" valign="top" style="padding:7px 12px 7px 0;border-bottom:1px solid ${LINE};font-size:14px;line-height:21px;color:${SOFT}">${esc(k)}</td><td valign="top" style="padding:7px 0;border-bottom:1px solid ${LINE};font-size:16px;line-height:23px;color:${INK}">${rich(v)}</td></tr>`).join(''), `margin:4px 0 14px;border-top:2px solid ${INK}`), t: rows.filter(Boolean).map(([k, v]) => `${k}: ${bare(v)}\n`).join('') });
  const steps = rows => ({ h: table(rows.map((s, i) => `<tr><td width="40" valign="top" style="padding:0 0 9px"><div style="width:28px;height:28px;border-radius:14px;background:${INK};color:#FFFFFF;font-size:15px;line-height:28px;font-weight:700;text-align:center">${i + 1}</div></td><td valign="top" style="padding:2px 0 9px;font-size:16px;line-height:23px;color:${INK}">${rich(s)}</td></tr>`).join('')), t: rows.map((s, i) => `${i + 1}. ${bare(s)}\n`).join('') });
  const digits = c => ({ h: table(`<tr><td align="center" bgcolor="#F4F4F1" style="background:#F4F4F1;border:2px solid ${INK};border-radius:8px;padding:18px 8px;font-size:38px;line-height:44px;font-weight:800;letter-spacing:8px;color:${INK}">${esc(c)}</td></tr>`, 'margin:4px 0 18px;border-collapse:separate'), t: `\n${c}\n\n` });
  const button = (href, s) => ({ h: `<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:16px 0 4px"><tr><td align="center" bgcolor="#FFE555" style="background:#FFE555;border:2px solid ${INK};border-radius:8px"><a href="${esc(href)}" style="display:inline-block;padding:13px 24px;font-size:16px;line-height:20px;font-weight:700;color:${INK};text-decoration:none">${esc(s)}</a></td></tr></table>`, t: `\n${s}: ${href}\n` });

  /* ---------- the frame ---------- */
  const COMPANY = { vi: ['CÔNG TY TNHH CÔNG NGHỆ VÀ ĐÀO TẠO GIÁO DỤC ATOMIC', 'Tầng 14, Tòa nhà Việt Á, Số 9, Phố Duy Tân, Phường Cầu Giấy, Thành phố Hà Nội, Việt Nam', 'Đường dây nóng 0333 373 106 · support@camday.academy'],
    en: ['Atomic Education Training and Technology Company Limited', 'Tầng 14, Tòa nhà Việt Á, Số 9, Phố Duy Tân, Phường Cầu Giấy, Thành phố Hà Nội, Việt Nam', 'Hotline +84 333 373 106 · support@camday.academy'] };
  // d: the facts of the letter; o: { band, art (one of ART), title, sub, side (right of the logo), pre (the line a mailbox shows after the subject), parts, sign, why, stop: [[words, href]] }
  function letter(d, o) {
    const lang = d.lang === 'vi' ? 'vi' : 'en', site = siteOf(d), c = BAND[o.band] || BAND.info, parts = o.parts.filter(Boolean), sign = o.sign === false ? null : lang === 'vi' ? ['Trân trọng,', 'Đội ngũ Camday'] : ['Kind regards,', 'The Camday team'], stop = o.stop || [];
    const pad = 'padding-left:24px;padding-right:24px;', foot = (o.why ? [o.why] : []).concat(COMPANY[lang]);
    const html = `<!doctype html><html lang="${lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>${esc(o.title)}</title></head>
<body style="margin:0;padding:0;background:#EFEFEB;color:${INK};${FONT}">${o.pre && !d.live ? `<div style="display:none;max-height:0;overflow:hidden;font-size:1px;line-height:1px;color:#EFEFEB">${esc(o.pre)}${'&#847;&zwnj;&nbsp;'.repeat(60)}</div>` : ''}
${table(`<tr><td align="center" style="padding:${d.live ? '0' : '20px 8px'}">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background:#FFFFFF;border:2px solid ${INK};border-radius:10px;border-collapse:separate;overflow:hidden;text-align:left;${FONT}">
${d.live ? '' : `<tr><td bgcolor="#FFFFFF" style="${pad}padding-top:9px;padding-bottom:9px;background:#FFFFFF;border-bottom:2px solid ${INK}">${table(`<tr><td width="44" valign="middle"><img src="${esc(site)}/camday_icon.png" width="34" height="34" alt="" style="display:block;border:0"></td><td valign="middle" style="font-size:20px;line-height:26px;font-weight:800;color:${INK}">Camday</td><td align="right" valign="middle" style="font-size:13px;line-height:18px;color:${SOFT}">${esc(o.side || '')}</td></tr>`)}</td></tr>`}
<tr><td bgcolor="${c}" style="${pad}padding-top:16px;padding-bottom:16px;background:${c}">${table(`<tr><td valign="middle"><h1 style="margin:0;font-size:24px;line-height:30px;font-weight:800;color:${INK}">${esc(o.title)}</h1>${o.sub ? `<div style="margin:5px 0 0;font-size:15px;line-height:21px;color:${INK}">${esc(o.sub)}</div>` : ''}</td><td width="84" align="right" valign="middle"><img src="${d.live ? '' : esc(site)}/mail/${o.art}.png" width="72" height="72" alt="" style="display:block;border:0"></td></tr>`)}</td></tr>
<tr><td bgcolor="#FFFFFF" style="${pad}padding-top:18px;padding-bottom:20px;background:#FFFFFF;color:${INK}">${parts.map(p => p.h).join('\n')}${sign && !d.live ? `<p style="margin:16px 0 0;font-size:16px;line-height:24px">${sign[0]}<br><b>${sign[1]}</b></p>` : ''}</td></tr>
<tr><td bgcolor="#F4F4F1" style="${pad}padding-top:12px;padding-bottom:14px;background:#F4F4F1;border-top:1px solid ${LINE};font-size:12px;line-height:18px;color:${SOFT}">${d.live ? '' : (o.why ? esc(o.why) + '<br>' : '') + COMPANY[lang].map(esc).join(' · ')}${stop.length ? `${d.live ? '' : '<br>'}${stop.map(([s, h]) => `<a href="${esc(h)}" style="color:${SOFT};text-decoration:underline">${esc(s)}</a>`).join(' &nbsp;·&nbsp; ')}` : ''}</td></tr>
</table></td></tr>`, d.live ? '' : 'background:#EFEFEB', d.live ? '' : ' bgcolor="#EFEFEB"')}</body></html>`;
    const text = `${o.title}\n${o.sub ? o.sub + '\n' : ''}\n${parts.map(p => p.t).join('')}${sign ? `\n${sign.join('\n')}\n` : ''}\n--\n${foot.concat(stop.map(([s, h]) => `${s}: ${h}`)).join('\n')}\n`;
    return { subject: o.subject || o.title, html, text };
  }

  /* ---------- words ---------- */
  const siteOf = d => String(d.site || 'https://camday.academy').replace(/\/$/, '');
  const list = (xs, vi) => (xs.length < 2 ? xs.join('') : `${xs.slice(0, -1).join(', ')} ${vi ? 'và' : 'and'} ${xs[xs.length - 1]}`);
  const span = (m, vi) => { const h = Math.floor(m / 60), r = m % 60, p = (n, a) => `${n} ${a}${n === 1 ? '' : 's'}`; return vi ? [h ? `${h} giờ` : '', r || !h ? `${r} phút` : ''].filter(Boolean).join(' ') : [h ? p(h, 'hour') : '', r || !h ? p(r, 'minute') : ''].filter(Boolean).join(' '); };
  const day = (x, vi, more) => { const s = new Date(/^\d{4}-\d\d-\d\d$/.test(x) ? x + 'T05:00:00Z' : x).toLocaleDateString(vi ? 'vi-VN' : 'en-GB', { day: 'numeric', month: vi ? 'numeric' : 'long', year: 'numeric', timeZone: 'Asia/Ho_Chi_Minh', ...more }); return s[0].toUpperCase() + s.slice(1); };
  const course = (code, vi) => R.courseName(Number(code), vi ? 'vi' : 'en'), codeOf = unit => Number((/stage(\d+)/.exec(String(unit)) || [])[1]);
  const unitName = (u, vi) => `${course(codeOf(u.unit), vi)} · Unit ${u.n}${u.t ? ': ' + u.t : ''}`;
  // who reads it: the parent by name, a learner of 16 or over by first name
  const hello = (d, vi) => para(d.self ? (vi ? `Chào ${d.name},` : `Hello ${d.name},`) : vi ? `Kính gửi Quý phụ huynh${d.to ? ' ' + d.to : ''},` : d.to ? `Dear ${d.to},` : 'Dear parent,');
  // the two ends of every report: why it came, and how to stop it
  const report = (d, vi, both) => ({ why: vi ? `Quý phụ huynh nhận thư này vì báo cáo học tập của ${d.name} trên Camday đang bật.` : `You get this letter because study reports are switched on for ${d.name} on Camday.`,
    stop: (both ? [[vi ? 'Không nhận thư mỗi ngày nữa' : 'Stop the daily letters', `${siteOf(d)}/#unsubday-${d.unsub}`]] : []).concat([[vi ? 'Ngừng mọi báo cáo' : 'Stop all reports', `${siteOf(d)}/#unsub-${d.unsub}`]]) });
  const see = (d, vi) => button(`${siteOf(d)}/#report-${d.unsub}`, vi ? `Xem báo cáo của ${d.name}` : `See ${d.name}’s report`);

  /* ---------- the letters ---------- */
  // { lang, name, to, self, stage, email, reports (switched on), site }
  function welcome(d) {
    const V = d.lang === 'vi', n = d.name, s = siteOf(d), free = FREE.join(V ? ' và Unit ' : ' and ');
    return letter(d, { band: 'info', art: 'family', side: V ? 'Thư chào mừng' : 'Welcome', subject: d.self ? (V ? 'Chào mừng bạn đến với Camday' : 'Welcome to Camday') : V ? `Chúc mừng! ${n} đã có chỗ học trên Camday` : `Congratulations! ${n} has a place on Camday`,
      title: d.self ? (V ? `Chào mừng ${n} đến với Camday` : `Welcome to Camday, ${n}`) : V ? `Chúc mừng gia đình đã có ${n} học cùng Camday` : `Congratulations, ${n} is learning with Camday`,
      pre: V ? `Tài khoản đã sẵn sàng. Unit ${free} đang mở để học ngay hôm nay.` : `The account is ready. Units ${free} are open today.`,
      parts: [hello(d, V), para(d.self ? (V ? 'Cảm ơn bạn đã chọn Camday. Tài khoản đã sẵn sàng và bạn có thể học ngay hôm nay.' : 'Thank you for choosing Camday. Your account is ready, and you can start today.') : V ? `Cảm ơn gia đình đã chọn Camday cho ${n}. Tài khoản đã sẵn sàng và con có thể học ngay hôm nay.` : `Thank you for choosing Camday for ${n}. The account is ready, and ${n} can start today.`),
        facts([[V ? 'Học sinh' : 'Learner', `**${n}**`], d.stage && ['Stage', `Cambridge Stage ${d.stage}`], [V ? 'Đang mở' : 'Open now', V ? `Unit ${free} của Khoa học, Toán và Tiếng Anh` : `Units ${free} of Science, Mathematics and English`], d.email && [V ? 'Email đăng nhập' : 'Log in with', d.email]]),
        head(V ? 'Ba việc cho buổi học đầu tiên' : 'Three things for the first lesson'),
        steps(V ? ['**Mở bài 1.1 và xem video.** Video dừng lại để hỏi, trả lời xong mới đi tiếp.', '**Làm các câu bắt buộc.** Sai lần đầu thì có gợi ý và được làm lại.', d.self ? '**Tự kể lại một điều vừa học.** Kể được bằng lời của mình là đã hiểu.' : '**Nhờ con kể lại một điều vừa học.** Con kể được bằng lời của mình là đã hiểu.']
          : ['**Open lesson 1.1 and watch the film.** It stops to ask a question and goes on after the answer.', '**Do the required questions.** A first wrong answer gets a hint and a second try.', d.self ? '**Tell yourself one thing from the lesson.** In your own words means you have understood it.' : `**Ask ${n} to tell you one thing from the lesson.** In the child’s own words means it is understood.`]),
        ...(d.self ? [] : [head(V ? 'Gia đình theo dõi con học thế nào' : 'How you follow the learning'), para(d.reports ? (V ? 'Sau mỗi ngày con có học, Camday gửi một thư ngắn: bài đã xong, số câu đã làm, thời gian học và chỗ cần ôn lại.' : `After each day of study Camday sends a short letter: lessons finished, questions done, time spent and what needs work.`)
          : V ? 'Muốn nhận kết quả sau mỗi ngày con học, gia đình bật mục “Gửi báo cáo học tập cho cha mẹ” ở Cài đặt, phần Quyền dữ liệu của con.' : 'To get the result of each day of study, switch on “Study reports for the parent” in Settings, under Your child’s data choices.')]),
        button(s, d.self ? (V ? 'Bắt đầu học' : 'Start learning') : V ? `Vào học cùng ${n}` : `Start with ${n}`),
        small(V ? `Quên mật khẩu thì lấy mã mới ở ${s}/#forgot. Cần giúp đỡ, hãy trả lời thư này hoặc gọi 0333 373 106.` : `Forgotten the password? Get a code at ${s}/#forgot. For help, answer this letter or call +84 333 373 106.`)] });
  }
  // { code, use: 'reset' | 'any' } — before an account exists nobody knows the language: both stand in it
  function code(d) {
    const re = d.use === 'reset';
    return letter({ ...d, lang: 'vi' }, { band: 'act', art: 'lock', side: re ? 'Đặt lại mật khẩu' : 'Xác nhận email', subject: re ? `${d.code} là mã đặt lại mật khẩu Camday / is your Camday password code` : `${d.code} là mã xác nhận Camday / is your Camday code`,
      title: re ? 'Mã đặt lại mật khẩu Camday' : 'Mã xác nhận Camday', sub: re ? 'Your Camday password code' : 'Your Camday code', pre: 'Mã dùng được trong 10 phút. / It works for 10 minutes.', sign: false,
      parts: [para(re ? 'Xin chào, có người vừa yêu cầu đặt lại mật khẩu cho tài khoản dùng email này. Hãy nhập mã dưới đây trên trang Camday, rồi chọn mật khẩu mới.' : 'Xin chào, hãy nhập mã dưới đây trên trang Camday để xác nhận email này là của bạn.'), digits(d.code),
        para(`Mã dùng được trong **10 phút**. Camday không bao giờ gọi điện hỏi mã này. ${re ? 'Nếu bạn không yêu cầu, hãy bỏ qua thư: mật khẩu cũ vẫn giữ nguyên.' : 'Nếu bạn không yêu cầu, hãy bỏ qua thư này.'}`),
        small(re ? 'Hello, somebody asked for a new password for the account with this address. Type the code on the Camday page, then choose a new password. It works for 10 minutes. Camday never calls to ask for it. If it was not you, ignore this letter: your password stays as it is.'
          : 'Hello, type this code on the Camday page to confirm that this address is yours. It works for 10 minutes. Camday never calls to ask for it. If you did not ask for a code, ignore this letter.')] });
  }
  /* { …, day: '2026-12-29', mins (missing: nobody counted), answered, first (right at the first try), later (put right after a hint), courses: [codes],
       lessons: [{ code, n, ut, id, t, film, read, done, left, q }], tests: [{ code, n, t, pct, passed }] for a Unit Test, [{ t, pct }] for another paper, fixes: [{ code, id, t, goal, wrong, eg: [prompts] }], next: { id, t } or { test: n }, trial } */
  function daily(d) {
    const V = d.lang === 'vi', n = d.name, L = d.lessons || [], T = d.tests || [], F = d.fixes || [], done = L.filter(l => l.done), film = L.find(l => l.film), films = L.filter(l => l.film).length, subj = list((d.courses || []).map(c => course(c, V)), V), share = Math.round(d.first / d.answered * 100), bad = d.answered - d.first;
    const lesson = (l, more = '') => `${V ? 'Bài' : 'Lesson'} ${l.id}${l.t ? ': ' + l.t : ''}${more}`, nq = `${d.answered} ${V ? 'câu' : d.answered === 1 ? 'question' : 'questions'}`, np = V ? `${T.length} đề` : `${T.length} paper${T.length === 1 ? '' : 's'}`;
    const what = done.length === 1 ? (V ? `bài ${done[0].id}` : `lesson ${done[0].id}`) : V ? `${done.length} bài học` : `${done.length} lessons`;
    const title = done.length ? (V ? `${n} đã hoàn thành ${what}` : `${n} finished ${what}`) : film ? (V ? `${n} đã xem hết video bài ${film.id}` : `${n} watched the whole film of lesson ${film.id}`) : d.answered ? (V ? `${n} đã làm ${nq} hôm nay` : `${n} did ${nq} today`) : V ? `${n} đã làm xong ${np} hôm nay` : `${n} finished ${np} today`;
    const sum = [done.length ? (V ? `xong ${what}` : `${what} done`) : '', d.answered ? nq : T.length ? `${V ? `làm xong ${np}` : `${np} done`}${T.length === 1 ? `, ${Math.round(T[0].pct)}%` : ''}` : '', d.mins ? span(d.mins, V) : ''].filter(Boolean).join(', ') || (V ? `đã xem ${films} video` : `${films} film${films === 1 ? '' : 's'} watched`);
    let was = ''; const over = (code, k, t) => { const o = `${course(code, V)} · Unit ${k}${t ? ': ' + t : ''}`, x = o === was ? '' : o; was = o; return x; };   // course and unit once above their lessons
    const rows = L.map(l => ({ ok: l.done, title: lesson(l), over: over(l.code, l.n, l.ut),
      b: 1, note: l.done ? '' : l.left ? (V ? `Còn ${l.left} câu bắt buộc` : `${l.left} required question${l.left === 1 ? '' : 's'} still to do`) : l.film ? (V ? 'Đã xem hết video' : 'Film watched') : l.read ? (V ? 'Đã học hết bài giảng' : 'Lesson finished') : l.q ? (V ? `Làm ${l.q} câu` : `${l.q} question${l.q === 1 ? '' : 's'} done`) : '' }));
    T.forEach(t => rows.push({ over: t.n && t.code != null ? over(t.code, t.n, t.t) : '', ok: t.n ? t.passed : true, title: `${t.n ? (V ? `Bài kiểm tra Unit ${t.n}` : `Unit Test ${t.n}`) : t.t}: ${Math.round(t.pct)}%`, note: !t.n ? '' : t.passed ? (V ? 'Đạt' : 'Passed') : V ? 'Chưa đạt. Con ôn lại các câu sai rồi làm đề thứ hai' : 'Not passed yet. Review the wrong answers, then sit the second paper' }));
    const ask = F.length ? (F[0].eg.length ? (F[0].code >= 20 ? (V ? `Nhờ ${n} làm lại câu “${F[0].eg[0]}” rồi đọc to cho cả nhà nghe. Nói được thành câu là con đã nhớ.` : `Ask ${n} to do “${F[0].eg[0]}” again and to read it aloud. Saying it in a sentence means it is remembered.`) : V ? `Nhờ ${n} làm lại câu “${F[0].eg[0]}” và nói rõ vì sao. Con giải thích được là con đã hiểu.` : `Ask ${n} to do “${F[0].eg[0]}” again and to say why. A clear reason means it is understood.`) : V ? `Nhờ ${n} giảng lại bài ${F[0].id} cho cả nhà trong hai phút. Con giảng được là con đã hiểu.` : `Ask ${n} to teach you lesson ${F[0].id} in two minutes. Being able to teach it means it is understood.`)
      : V ? `Nhờ ${n} kể lại một điều mới học được hôm nay. Một lời khen đúng lúc giúp con giữ nhịp học.` : `Ask ${n} to tell you one new thing from today. A word of praise helps to keep the rhythm.`;
    const clean = V ? 'Hôm nay con không sai câu nào ở lần đầu.' : `${n} got every question right at the first try today.`, X = d.next;
    return letter(d, { band: 'good', art: (d.courses || []).length === 1 ? ['microscope', 'calculator', 'book'][Math.floor(d.courses[0] / 10)] : 'books', side: `${V ? 'Sổ liên lạc · ' : 'Today’s report · '}${day(d.day, V)}`, subject: V ? `${n} hôm nay: ${sum}` : `${n} today: ${sum}`, title, sub: done.length === 1 && done[0].t ? `${done[0].t} · ${course(done[0].code, V)}` : subj,
      pre: F.length ? (V ? `${F.length} chỗ cần cải thiện, và cách gia đình giúp con.` : `${F.length} thing${F.length === 1 ? '' : 's'} to work on, and how you can help.`) : d.answered && !bad ? clean : title + '.',
      parts: [hello(d, V), para(V ? `Hôm nay ${n} học **${subj}**.${d.later ? ` Có ${d.later} câu con sai lần đầu, xem gợi ý rồi tự sửa đúng.` : ''}` : `Today ${n} studied **${subj}**.${d.later ? ` ${d.later} question${d.later === 1 ? '' : 's'} went wrong at first and came right with a hint.` : ''}`),
        stats([d.mins && [String(d.mins), V ? 'phút học' : 'minutes'], d.answered && [String(d.answered), V ? 'câu đã làm' : 'questions done'], d.answered && [`${share}%`, V ? 'đúng ngay lần đầu' : 'right first time'], !d.answered && films && [String(films), V ? 'video đã xem hết' : 'films watched'], T.length && (T.length === 1 ? [`${Math.round(T[0].pct)}%`, V ? 'kết quả' : 'result'] : [String(T.length), V ? 'đề đã làm' : 'papers done'])].filter(Boolean).slice(0, 3)),
        rows.length ? head(V ? 'Con đã học hôm nay' : `What ${n} worked on`) : null, rows.length ? ticks(rows) : null,
        d.answered ? head(V ? 'Chỗ cần cải thiện' : 'What needs work') : null, F.length ? fixes(F.map(f => ({ count: String(f.wrong), unit: V ? 'câu sai' : 'wrong', title: lesson(f, d.courses.length > 1 ? ` · ${course(f.code, V)}` : ''), note: f.eg.length ? '' : f.goal, eg: f.eg.slice(0, 1).map(x => (V ? `Ví dụ: “${x}”` : `Example: “${x}”`)) }))) : d.answered ? para(bad ? (V ? `Con sai ${bad} câu ở lần đầu${d.later ? `, sau đó tự sửa đúng ${d.later} câu` : ''}.` : `${bad} went wrong at the first try${d.later ? `; ${d.later} came right with a hint` : ''}.`) : clean) : null,
        head(V ? 'Gia đình có thể giúp con' : 'How you can help'), para(ask + (!X ? '' : V ? ` Lần học tới: ${X.test ? `bài kiểm tra Unit ${X.test}` : `bài ${X.id}`}.` : ` Next time: ${X.test ? `the Unit Test of Unit ${X.test}` : `lesson ${X.id}`}.`)), see(d, V)], ...report(d, V, !d.trial) });
  }
  // { …, unit, n, t, pct, secs, done, weak: [goals] (missing: nobody knows their names), trial }
  function unitDone(d) {
    const V = d.lang === 'vi', n = d.name, pct = Math.round(d.pct), mins = d.secs ? Math.round(d.secs / 60) : 0, W = d.weak, s = siteOf(d);
    return letter(d, { band: 'good', art: 'trophy', side: V ? 'Sổ liên lạc' : 'Unit finished', subject: V ? `Chúc mừng! ${n} đã hoàn thành Unit ${d.n} với ${pct}%` : `Congratulations! ${n} finished Unit ${d.n} with ${pct}%`, title: V ? `Chúc mừng, ${n} đã hoàn thành Unit ${d.n}` : `Congratulations, ${n} finished Unit ${d.n}`, sub: `${d.t ? d.t + ' · ' : ''}${course(codeOf(d.unit), V)}`, pre: V ? `Bài kiểm tra cuối unit: ${pct}%.` : `Unit Test: ${pct}%.`,
      parts: [hello(d, V), para(V ? `${n} vừa đạt bài kiểm tra Unit ${d.n} với **${pct}%**. Mức đạt là trên 70%. Đây là kết quả của cả một unit học đều đặn, rất đáng để cả nhà khen con.` : `${n} has just passed Unit Test ${d.n} with **${pct}%**. The pass mark is above 70%. It takes a whole unit of steady work, and it deserves praise at home.`),
        stats([[`${pct}%`, V ? 'bài kiểm tra' : 'Unit Test'], mins ? [String(mins), V ? 'phút học unit này' : 'minutes in this unit'] : null, d.done ? [String(d.done), V ? 'câu luyện tập' : 'practice questions'] : null].filter(Boolean)),
        W && head(V ? 'Chỗ nên ôn thêm' : 'Worth another look'), W && (W.length ? ticks(W.map(w => ({ title: w }))) : para(V ? 'Con làm tốt ở mọi mục tiêu của unit.' : 'Every goal of the unit went well.')),
        head(V ? 'Tiếp theo' : 'What comes next'), para(d.trial ? (V ? `Unit ${FREE.join(' và Unit ')} đang mở để học thử. Muốn con học tiếp các unit khác, gia đình chọn gói học của môn này.` : `Units ${FREE.join(' and ')} are open to try. To go on with the other units, choose a plan for this subject.`) : V ? 'Con có thể bắt đầu unit tiếp theo ngay khi sẵn sàng.' : `${n} can start the next unit at any time.`),
        d.trial ? button(`${s}/#plans`, V ? 'Xem các gói học' : 'See the plans') : see(d, V)], ...report(d, V) });
  }
  /* { …, first (nothing to compare with yet), mins, mins_prev, lessons, questions, tests: [{ unit, n, t, pct, passed }], current: { unit, n, t }, courses: [{ code, units: [{ unit, n, t, best }] }], exam, homework: [{ unit, n, t, due, passed, started }], live }
     live: the same report on the page #report-… of the site, with no letter around it */
  function weekly(d, now = new Date()) {
    const V = d.lang === 'vi', n = d.name, weak = (d.courses || []).flatMap(c => c.units).filter(u => u.best != null && u.best < 70), T = d.tests || [], older = weak.filter(u => !T.some(t => t.unit === u.unit)), H = d.homework || [], due = x => new Date(x + 'T00:00:00Z').toLocaleDateString(V ? 'vi-VN' : 'en-GB', { day: 'numeric', month: 'short', timeZone: 'UTC' });
    const exam = d.exam || R.sessions(now, 1)[0].key, left = R.weeksLeft(exam, now), when = R.sessionLabel(exam, V ? 'vi' : 'en'), next = [];
    if (d.current) next.push(V ? `Học tiếp ${unitName(d.current, V)}.` : `Carry on with ${unitName(d.current, V)}.`);
    weak.slice(0, 2).forEach(u => next.push(V ? `Ôn lại ${unitName(u, V)}, rồi làm lại bài kiểm tra Unit.` : `Practise ${unitName(u, V)} again, then sit its Unit Test once more.`));
    if (!next.length) next.push(V ? 'Mở Camday và chọn một bài con thích. Mỗi ngày 20 phút là đủ.' : 'Open Camday and choose a lesson. 20 minutes a day is enough.');
    return letter(d, { band: 'info', art: 'notebook', side: V ? `Sổ liên lạc · ${day(now, V)}` : `Weekly report · ${day(now, V)}`, subject: V ? `Báo cáo tuần của ${n}: ${span(d.mins, V)}, ${d.questions} câu` : `${n}’s week: ${span(d.mins, V)}, ${d.questions} questions`, title: V ? `Tuần học của ${n}` : `${n}’s week on Camday`, sub: d.first ? (V ? 'Tổng từ khi bắt đầu' : 'Totals since starting') : '',
      pre: V ? `${d.lessons} bài học đã xong, ${T.length} bài kiểm tra.` : `${d.lessons} lessons finished, ${T.length} Unit Tests.`,
      parts: [d.live ? null : hello(d, V), para(d.mins > 0 || d.questions > 0 ? (V ? `${d.first ? 'Từ khi bắt đầu' : 'Trong 7 ngày qua'}, ${n} học **${span(d.mins, V)}**.${d.mins_prev != null && !d.first ? ` Tuần trước con học ${span(d.mins_prev, V)}.` : ''}` : `${d.first ? 'Since starting' : 'In the last 7 days'} ${n} studied for **${span(d.mins, V)}**.${d.mins_prev != null && !d.first ? ` The week before it was ${span(d.mins_prev, V)}.` : ''}`)
        : V ? `Tuần này ${n} chưa học trên Camday. Mỗi ngày 20 phút là đủ để giữ nhịp.` : `${n} did not study on Camday this week. 20 minutes a day is enough to keep the rhythm.`),
        stats([[String(d.mins), V ? 'phút học' : 'minutes'], [String(d.lessons), V ? 'bài đã xong' : 'lessons finished'], [String(d.questions), V ? 'câu đã làm' : 'questions done']]),
        ...(H.length ? [head(V ? 'Bài về nhà của trường' : 'Homework from school'), ticks(H.map(h => ({ ok: h.passed, title: unitName(h, V), note: `${V ? 'hạn' : 'due'} ${due(h.due)}: ${h.passed ? (V ? 'đã xong' : 'done') : h.started ? (V ? 'đang làm, chưa đạt' : 'started, not passed yet') : V ? 'chưa bắt đầu' : 'not started'}` })))] : []),
        head(V ? 'Bài kiểm tra trong tuần' : 'Unit Tests this week'), ...(T.length ? T.map(t => bar(`${unitName(t, V)} (${t.passed ? (V ? 'đạt' : 'passed') : V ? 'chưa đạt' : 'not passed yet'})`, t.pct, !t.passed)) : [para(V ? 'Tuần này con chưa làm bài kiểm tra nào.' : 'No Unit Test this week.')]),
        ...(older.length || !weak.length ? [head(V ? 'Chỗ cần cải thiện' : 'What needs work'), ...(older.length ? older.map(u => bar(unitName(u, V), u.best, true)) : [para(V ? 'Hiện chưa có unit nào dưới 70%.' : 'No unit is below 70% at the moment.')])] : []),
        ...(d.courses || []).flatMap(c => { const e = R.estimate(c.units, Object.fromEntries(c.units.map(u => [u.unit, u.best]))), cp = R.isCheckpoint(c.code);
          return [head(`${V ? (cp ? 'Dự đoán điểm Checkpoint' : 'Dự đoán bài cuối Stage') : cp ? 'Checkpoint estimate' : 'End-of-stage estimate'}: ${course(c.code, V)}`), para(V ? `Nếu thi hôm nay: khoảng **${e.scale} / 6.0** (từ ${e.low} đến ${e.high}), dựa trên ${e.tested}/${e.total} bài kiểm tra Unit. Còn ${left} tuần đến kỳ thi ${when}.` : `If sat today: about **${e.scale} / 6.0** (range ${e.low} to ${e.high}), from ${e.tested} of ${e.total} Unit Tests. ${left} weeks to the ${when} sitting.`)]; }),
        head(V ? 'Tuần tới' : 'Next week'), ticks(next.map(x => ({ title: x }))), d.live ? null : see(d, V)], ...report(d, V) });
  }
  // { …, chose_stage, quiz_stage, results: { code: { pct, units: [{ n, t, pct }] } } }
  function placement(d) {
    const V = d.lang === 'vi', n = d.name, S = Object.entries(d.results || {}).map(([c, r]) => ({ c: Number(c), r, gaps: (r.units || []).filter(u => u.pct < 60) })), any = S.some(x => x.gaps.length);
    return letter(d, { band: 'info', art: 'magnifier', side: V ? 'Kiểm tra đầu vào' : 'Placement quiz', subject: V ? `Kết quả kiểm tra đầu vào của ${n}` : `${n}’s placement quiz result`, title: V ? `Kết quả kiểm tra đầu vào của ${n}` : `${n}’s placement quiz`, sub: V ? `Kiến thức Stage ${d.quiz_stage}, trước khi vào Stage ${d.chose_stage}` : `What is secure from Stage ${d.quiz_stage}, before Stage ${d.chose_stage}`,
      pre: S.map(x => `${course(x.c, V)}: ${x.r.pct}%`).join(', '),
      parts: [hello(d, V), para(V ? `${n} vừa làm bài kiểm tra ngắn về Stage ${d.quiz_stage}. Thanh xanh là unit con đã vững, thanh cam là unit dưới 60%, nên ôn trước.` : `${n} has taken a short quiz on Stage ${d.quiz_stage}. A green bar is a unit that is secure; an orange one is below 60% and worth revising first.`),
        ...S.flatMap(x => [head(`${course(x.c, V)}: ${x.r.pct}%`), para(!(x.r.units || []).length ? (V ? 'Chưa đủ câu để đánh giá unit nào, nên chưa có lời khuyên.' : 'Too few questions could be checked to judge a unit, so there is no advice yet.') : x.r.pct < 50 ? (V ? `Camday khuyên con học lại Stage ${d.quiz_stage} trước.` : `We suggest studying Stage ${d.quiz_stage} first.`) : V ? `Con đã sẵn sàng học Stage ${d.chose_stage}.` : `Ready to start Stage ${d.chose_stage}.`), ...(x.r.units || []).map(u => bar(`Unit ${u.n}: ${u.t}`, u.pct, u.pct < 60)),
          (x.r.unsure || []).length ? para(`${V ? 'Lần này chưa kiểm tra được' : 'Not checked this time'}: ${x.r.unsure.map(u => `Unit ${u.n}`).join(', ')}.`) : null]),
        any ? para(V ? 'Khi có gói học, con có bộ bài tập vá lỗ hổng cho từng unit màu cam, rồi học trọn khoá.' : 'With a plan there is a gap-repair practice set for each orange unit, then the full course.') : null, button(`${siteOf(d)}/#plans`, V ? 'Xem các gói học' : 'See the plans')] });
  }
  // { …, stages: [codes], term: '6m' | '12m', ends, amount }
  function paid(d) {
    const V = d.lang === 'vi', n = d.name, who = d.self ? (V ? 'bạn' : 'you') : n, C = list((d.stages || []).map(c => course(c, V)), V), title = V ? `Khoá học của ${who} đã mở` : d.self ? 'Your course is open' : `${n}’s course is open`;
    return letter(d, { band: 'good', art: 'gradcap', side: V ? 'Xác nhận thanh toán' : 'Payment received', title, sub: C, pre: V ? `Camday đã nhận được ${d.amount}. Cảm ơn gia đình.` : `We have received ${d.amount}. Thank you.`,
      parts: [hello(d, V), para(V ? `Camday đã nhận được **${d.amount}**. Cảm ơn ${d.self ? 'bạn' : 'gia đình'} đã tin tưởng. Mọi unit, bài kiểm tra và đề thi của khoá học đã mở cho ${who}.` : `We have received **${d.amount}**. Thank you for your trust. Every unit, Unit Test and exam paper of the course is open for ${who}.`),
        facts([[V ? 'Khoá học' : 'Course', C], [V ? 'Gói học' : 'Plan', d.term === '12m' ? (V ? '1 năm, có Tutor Camday' : '1 year, with Tutor Camday') : V ? '6 tháng' : '6 months'], [V ? 'Số tiền' : 'Amount', d.amount], d.ends && [V ? 'Mở đến ngày' : 'Open until', `**${day(d.ends, V)}**`]]),
        para(V ? 'Gói không tự gia hạn. Camday gửi thư nhắc trước khi hết hạn 21 ngày và 3 ngày. Đơn hàng và hợp đồng nằm trong Cài đặt, phần Đơn hàng và hợp đồng.' : 'The plan does not renew by itself. We write 21 days and 3 days before it ends. Orders and contracts are in Settings, under Orders and contracts.'), button(siteOf(d), V ? 'Vào học' : 'Start learning')] });
  }
  // { …, stages, ends: '2027-01-12', left: days still open }
  function ending(d) {
    const V = d.lang === 'vi', n = d.name, C = list((d.stages || []).map(c => course(c, V)), V), date = day(d.ends, V), free = FREE.join(V ? ' và Unit ' : ' and ');
    return letter(d, { band: 'act', art: 'hourglass', side: V ? 'Nhắc gia hạn' : 'Plan reminder', title: d.self ? (V ? `Gói học của bạn hết hạn ngày ${date}` : `Your plan ends on ${date}`) : V ? `Gói học của ${n} hết hạn ngày ${date}` : `${n}’s plan ends on ${date}`, sub: C, pre: V ? 'Tiến độ, kết quả và chứng nhận vẫn được giữ.' : 'Progress, results and certificates are kept.',
      parts: [hello(d, V), para(V ? `Gói học ${C} còn **${d.left} ngày**. Gói không tự gia hạn, nên sẽ không có khoản tiền nào bị trừ thêm.` : `The plan for ${C} has **${d.left} day${d.left === 1 ? '' : 's'}** left. It does not renew by itself, so nothing more is charged.`), head(V ? 'Khi gói hết hạn' : 'When the plan ends'),
        ticks([{ ok: true, title: V ? 'Được giữ nguyên' : 'Kept', note: V ? 'Tiến độ, kết quả và chứng nhận' : 'Progress, results and certificates' }, { ok: true, title: V ? 'Vẫn mở' : 'Still open', note: V ? `Unit ${free}` : `Units ${free}` }, { title: V ? 'Đóng lại đến khi có gói mới' : 'Closed until there is a new plan', note: V ? 'Các unit khác, và các đề thi ngoài hai bộ đầu tiên' : 'The other units, and the exam papers after the first two sets' }]),
        button(`${siteOf(d)}/#plans`, V ? 'Gia hạn gói học' : 'Renew the plan')] });
  }
  // { …, last, days, current: { unit, n, t } }
  function nudge(d) {
    const V = d.lang === 'vi', n = d.name;
    return letter(d, { band: 'care', art: 'clock', side: V ? 'Sổ liên lạc' : 'A gentle reminder', subject: V ? `${n} chưa học ${d.days} ngày nay` : `${n} has not studied for ${d.days} days`, title: V ? `${n} nghỉ học ${d.days} ngày rồi` : `${n} has had a ${d.days}-day break`, pre: V ? 'Mỗi ngày 20 phút là đủ để giữ nhịp.' : '20 minutes a day is enough to keep the rhythm.',
      parts: [hello(d, V), para(V ? `Lần gần nhất ${n} học trên Camday là ngày ${day(d.last, V)}. Nghỉ vài ngày là chuyện bình thường. Quay lại sớm thì con nhớ bài lâu hơn.` : `${n} last studied on Camday on ${day(d.last, V)}. A few days off are quite normal. Coming back soon helps to remember more.`),
        d.current ? para(V ? `Con đang dở **${unitName(d.current, V)}**.` : `${n} is in the middle of **${unitName(d.current, V)}**.`) : null, head(V ? 'Gợi ý cho hôm nay' : 'For today'), steps(V ? ['Chọn một khung giờ 20 phút, ví dụ sau bữa tối.', 'Mở Camday: trang chủ cho biết hôm nay ôn gì và học tiếp bài nào.', 'Học xong, nhờ con kể lại một điều đã học.'] : ['Choose 20 minutes, for example after dinner.', 'Open Camday: the dashboard shows what to review and which lesson comes next.', `Afterwards ask ${n} to tell you one thing from it.`]),
        button(siteOf(d), V ? 'Học tiếp hôm nay' : 'Carry on today')], ...report(d, V) });
  }
  // any other letter: its own words in the frame. An empty line parts the paragraphs, a web address becomes a link
  function plain(subject, body, d = {}) {
    const P = String(body || '').trim().split(/\n\s*\n/).map(p => p.trim()).filter(Boolean), link = s => esc(s).replace(/https?:\/\/[^\s<]+[^\s<.,)]/g, u => `<a href="${u}" style="color:${INK}">${u}</a>`).replace(/\n/g, '<br>');
    return letter({ ...d, lang: d.lang || (/[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]/i.test(subject + body) ? 'vi' : 'en') }, { band: 'info', art: 'envelope', subject, title: subject, sign: false, parts: P.map(p => ({ h: `<p style="margin:0 0 14px;font-size:16px;line-height:25px">${link(p)}</p>`, t: p + '\n\n' })) });
  }

  const KINDS = { welcome, code, daily_report: daily, unit_complete: unitDone, weekly_report: weekly, placement_result: placement, payment_confirmed: paid, plan_ending: ending, study_nudge: nudge };
  // what a letter of this kind cannot do without; a row written before the design has none of it and keeps its own words
  const NEEDS = { welcome: 'name', code: 'code', daily_report: 'answered', unit_complete: 'pct', weekly_report: 'mins', placement_result: 'results', payment_confirmed: 'stages', plan_ending: 'stages', study_nudge: 'days' };
  function render(kind, d, now, row) {
    if (KINDS[kind] && d && d[NEEDS[kind]] != null) return KINDS[kind](d, now);
    return row && row.subject && row.body ? plain(row.subject, row.body, d || {}) : null;
  }
  return { render, plain, span, FREE, COMPANY, KINDS: Object.keys(KINDS) };
});
