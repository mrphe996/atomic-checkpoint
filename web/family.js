/* The family side of an account: who may open it, each permission with its own switch, the child's own yes, orders with their contract, the policy pages.
   Server rules: api/signup.js and supabase/migrations/20261224000200_family.sql. One language on a screen: Vietnamese on a Vietnamese page, English on every other (ONE-LANG-01). The Vietnamese policies and the contract are the version that applies; the policy pages have a switch.
   Policy texts: web/legal/<version>.vi.json and .en.json. A published version is never edited: a contract shows the version its buyer agreed to. */
(function () {
  const { el } = QE;
  const CFG = window.ATOMIC_CONFIG || {}, VERSION = CFG.legalVersion, YEAR = new Date().getFullYear(), age = by => (by ? YEAR - by : null);   // reached during this year: only the year of birth is known
  // [kind, title, what is sent and to whom] × Vietnamese, English
  const PURPOSES = [
    ['weekly_report', 'Gửi báo cáo học tập cho cha mẹ', 'Email sau mỗi ngày con có học và khi con xong một unit. Khi có gói học, thêm báo cáo mỗi tuần và lời nhắc khi con nghỉ học vài ngày.',
      'Study reports for the parent', 'An email after each day of study and when the child finishes a unit. With a plan, also a weekly report and a reminder when the child has not studied for some days.'],
    ['ai_text', 'Trợ lý AI đọc chữ con viết', 'Câu hỏi con gửi Tutor, lời luyện nói đã thành chữ và một số câu trả lời viết được gửi tới máy chủ AI của Cloudflare (Hoa Kỳ) để trả lời và chấm; Cloudflare không lưu và không dùng để huấn luyện AI. Tên, email và số điện thoại được bỏ trước khi gửi.',
      'The AI assistant reads what the child writes', 'Questions to the Tutor, speaking practice turned into text and some written answers go to the AI servers of Cloudflare (USA) to be answered and marked; Cloudflare does not keep them or train AI on them. Names, email addresses and phone numbers are taken out first.'],
    ['ai_photo', 'Trợ lý AI xem ảnh bài làm', 'Ảnh chụp lời giải viết tay được gửi tới máy chủ AI của Cloudflare (Hoa Kỳ) để chỉ chỗ sai. Camday không lưu ảnh. Chỉ chụp vở, không chụp mặt.',
      'The AI assistant looks at photos of working', 'A photo of handwritten working goes to the AI servers of Cloudflare (USA) to point out a mistake. Camday does not keep it. Photograph the book, not a face.'],
    ['voice', 'Dùng micro để luyện nói', 'Trình duyệt đổi giọng nói thành chữ, nên Google, Apple hoặc Microsoft có thể nhận âm thanh. Camday không ghi âm. Không bật thì con gõ chữ.',
      'Microphone for speaking practice', 'The browser turns the voice into text, so Google, Apple or Microsoft may receive the sound. Camday records nothing. Without it the child types.'],
    ['leaderboard', 'Cho bạn học khác thấy biệt danh của con', 'Trên bảng xếp hạng và trong nhóm bạn cùng học. Con còn phải tự bật. Không ai thấy họ tên, trường hay bài làm.',
      'Other learners may see the nickname', 'On leaderboards and among study friends. The child also has to switch it on. Nobody sees the full name, the school or the work.']];
  const WHO = { parent: ['Cha mẹ', 'Parent'], learner: ['Học sinh', 'Learner'], school: ['Nhà trường', 'School'], account: ['Trong Cài đặt', 'In Settings'] };
  const KIND = { terms: ['Điều khoản', 'Terms'], privacy: ['Dữ liệu học của con', 'Learning data'], parental_consent: ['Cha mẹ đứng tên và đồng ý', 'Parent registers and agrees'], child_yes: ['Con đồng ý', 'The child says yes'], child_board: ['Con tự hiện biệt danh', 'The child shows the nickname'], age16: ['Đã đủ 16 tuổi', '16 or over'],
    ...Object.fromEntries(PURPOSES.map(p => [p[0], [p[1], p[3]]])) };

  // the microphone: every recorder and speech reader of the app goes through these two. For an account the family decides (Settings), and nothing else opens it.
  // A visitor without an account says yes on the speaking card (web/say.js) or in the window that any other microphone opens (ask), until the page is closed or loaded again: the yes is written down nowhere, and an account clears it (MIC-ASK-01)
  let said = false, micTold = 0;
  const micOk = () => { if (!window.Core) return false; if (Core.S.me) { said = false; return Core.may('voice'); } return said; };
  const micNote = () => { if (Date.now() - micTold > 20000 && window.AtomicApp && AtomicApp.family) { micTold = Date.now(); AtomicApp.family.micOff(); } };
  const ask = async () => { if (micOk()) return true; if (!window.AtomicApp || !AtomicApp.family) return false; if (Core.S.me) { micNote(); return false; } if (await AtomicApp.family.micAsk()) said = true; return micOk(); };
  window.CamMic = { ok: micOk, yes: () => { said = true; }, ask };
  addEventListener('hashchange', micOk);   // an account that is opened takes the visitor's yes away on its first page, also when nobody speaks in it (MIC-YES-01)
  try { const md = navigator.mediaDevices, gum = md && md.getUserMedia && md.getUserMedia.bind(md);
    if (gum) md.getUserMedia = c => (!c || !c.audio || micOk() ? gum(c) : ask().then(yes => { if (yes) return gum(c); throw Object.assign(new Error('switched off by the family'), { name: 'NotAllowedError' }); })); } catch (e) { }
  for (const k of ['SpeechRecognition', 'webkitSpeechRecognition']) { const P = window[k] && window[k].prototype; if (!P || !P.start || P.camday) continue; const start = P.start; P.camday = true;
    P.start = function () { if (micOk()) return start.apply(this, arguments); const no = error => { if (this.onerror) this.onerror({ error }); if (this.onend) this.onend({}); };
      ask().then(yes => { if (!yes) return no('not-allowed'); try { start.call(this); } catch (e) { no('start'); } }); }; }

  window.AtomicFamily = function ({ gateShell, LANG, modal, toast, errText, field, errBox, wrong, $main, render, go, vnd, courseNames, deleteFlow }) {
    const VI = LANG === 'vi', S = {};
    const bi = (vi, en) => [VI ? vi : en];
    const t2 = (vi, en) => (VI ? vi : en), LOC = VI ? 'vi-VN' : 'en-GB';
    const nt = (tag, at, ...kids) => el(tag, { 'data-notr': '1', ...at, class: `${at.class || ''} notex`.trim() }, ...kids);   // left alone by the page translator and by the maths typesetter (24/12/2026 is not a fraction)
    const date = d => new Date(d).toLocaleDateString(LOC), dateTime = d => new Date(d).toLocaleString(LOC);
    const learner = () => { const st = AtomicApp.st; return (st && st.learner) || {}; };
    const last = kind => (Core.S.choices || []).find(x => x.kind === kind);

    /* ---------- policy texts ---------- */
    const DOC = {};
    const doc = (lang, v = VERSION) => DOC[v + lang] = DOC[v + lang] || fetch(`legal/${v}.${lang}.json`).then(r => { if (!r.ok) throw new Error('legal'); return r.json(); }).catch(e => { delete DOC[v + lang]; throw e; });
    // **bold** and [text](#page | mailto:)
    const rich = s => { const out = []; let at = 0; for (const m of s.matchAll(/\*\*([^*]+)\*\*|\[([^\]]+)\]\((#[\w-]+|mailto:[^)]+)\)/g)) { out.push(s.slice(at, m.index), m[1] ? el('b', {}, m[1]) : el('a', { href: m[3] }, m[2])); at = m.index + m[0].length; } return out.concat(s.slice(at)).filter(Boolean); };
    const block = p => (Array.isArray(p) ? el('ul', {}, ...p.map(x => el('li', {}, ...rich(x))))
      : p.table ? el('div', { class: 'tablewrap' }, el('table', { class: 'legaltab' }, el('tr', {}, ...p.table[0].map(h => el('th', { scope: 'col' }, h))), ...p.table.slice(1).map(r => el('tr', {}, ...r.map(c => el('td', {}, ...rich(c).flatMap(x => (typeof x === 'string' ? x.split(/(?=@|\.academy)/).flatMap((t, i) => (i ? [el('wbr'), t] : t)) : x))))))))
        : el('p', {}, ...rich(p)));
    const sections = page => page[1].flatMap(([h, ...ps]) => [el('h2', {}, h), ...ps.map(block)]);
    async function legalPage(key) {
      const m = $main(), other = l => (l === 'vi' ? 'en' : 'vi'), lang = S.legalLang || (VI ? 'vi' : 'en');
      let D; try { D = await doc(lang); } catch (e) { m.append(el('p', { class: 'err', role: 'alert' }, t2('Chưa tải được trang này. Hãy thử lại.', 'This page could not load. Please try again.'))); return; }
      const N = key === 'terms' && CFG.legalNext ? await doc(lang, CFG.legalNext).catch(() => null) : null, read = S.legalNew && N;   // the version to come: what is new, and the whole text on request
      if (read) D = N;
      const news = N && el('div', { class: 'card', id: 'legalNext' }, el('b', {}, lang === 'vi' ? 'Điều khoản sắp có bản mới. ' : 'A new version is coming. ', N.note), ...N.changes.map(([h, t]) => el('p', {}, el('b', {}, h + ': '), ...rich(t))),
        el('button', { class: 'btn small ghost', type: 'button', onclick: () => { S.legalNew = !S.legalNew; render(); } }, lang === 'vi' ? (read ? 'Đọc bản đang áp dụng' : 'Đọc cả bản mới') : read ? 'Read the version in force' : 'Read the whole new version'));
      const P = D.pages[key], top = [el('p', { class: 'muted', id: 'legalVer' }, D.note), el('button', { class: 'btn small ghost', type: 'button', id: 'legalLang', onclick: () => { S.legalLang = other(lang); render(); } }, D.other)];
      if (key === 'kids') m.append(nt('div', { class: 'kidslegal', lang }, el('div', { class: 'btnrow between' }, ...top), el('h1', {}, P[0]), ...P[1].map(([i, t, d]) => el('div', { class: 'card kidrow' }, el('span', { 'aria-hidden': 'true' }, i), el('div', {}, el('b', { class: 'lex' }, t), el('p', {}, d))))));
      else m.append(nt('article', { class: 'card legal', lang, id: key === 'contact' ? 'contactPage' : null }, el('div', { class: 'btnrow between' }, ...top), el('h1', {}, P[0]), news, ...(key === 'contact' ? company(lang) : []), ...sections(P)));
    }
    const company = lang => { const c = CFG.company || {}, vi = lang === 'vi', row = (k, v) => el('li', {}, el('b', {}, k + ' '), v);
      return [el('ul', {}, el('li', { class: 'fco' }, el('b', {}, c.name || '')), row(vi ? 'Mã số doanh nghiệp, mã số thuế:' : 'Business and tax code:', c.taxId || ''), row(vi ? 'Trụ sở:' : 'Address:', c.address || ''),
        row(vi ? 'Người đại diện theo pháp luật:' : 'Legal representative:', c.rep || (vi ? 'đang bổ sung' : 'to be added')), row(vi ? 'Đường dây nóng:' : 'Hotline:', el('a', { href: 'tel:' + String(c.phone || '').replace(/\s/g, '') }, c.phone || '')))]; };

    /* ---------- permissions: two (three) needed to learn, five that are not. Nothing is ticked in advance ---------- */
    const tick = (id, on, vi, en, ...more) => { const c = el('input', { type: 'checkbox', id }); c.checked = !!on; return [c, el('label', { class: 'check' }, c, el('span', {}, ...bi(vi, en), ' ', ...more))]; };
    const link = (r, vi, en) => el('a', { href: '#' + r, target: '_blank' }, t2(vi, en));
    function agreeForm({ self, was = {} }) {
      const box = {}, need = [];
      const add = (k, id, vi, en, ...more) => { const [c, l] = tick(id, was[k], vi, en, ...more); box[k] = c; need.push(l); };
      if (!self) add('parent', 'suGuardian', 'Tôi đủ 18 tuổi và là cha, mẹ hoặc người giám hộ của học sinh này.', 'I am 18 or over and the parent or guardian of this learner.');
      add('terms', 'suTerms', 'Tôi đồng ý với Điều khoản sử dụng.', 'I agree to the Terms of use.', el('span', { class: 'doclinks' }, link('terms', 'Điều khoản', 'Terms'), link('refund', 'Đổi gói và hoàn tiền', 'Changes and refunds')));
      add('data', 'suData', self ? 'Tôi đồng ý để Camday dùng họ tên, năm sinh, lớp và kết quả học của tôi để dạy, chấm bài và báo tiến độ.' : 'Tôi đồng ý để Camday dùng họ tên, năm sinh, lớp và kết quả học của con để dạy, chấm bài và báo tiến độ.',
        self ? 'I agree that Camday uses my name, year of birth, school year and results to teach, mark and show progress.' : 'I agree that Camday uses the child’s name, year of birth, school year and results to teach, mark and show progress.',
        el('span', { class: 'doclinks' }, link('privacy', 'Bảo vệ dữ liệu cá nhân', 'Personal data'), link('privacy-kids', 'Bản cho con', 'For learners')));
      // each choice is one line with a switch. What it means opens when it is switched on, or with the ? beside it, so nobody says yes without having read it
      const opts = PURPOSES.map(([k, vi, vd, en, ed]) => { const [c, l] = tick('suOpt-' + k, was[k], vi, en, el('small', { class: 'why2' }, ...bi(vd, ed))), row = el('div', { class: 'agrow' + (c.checked ? ' on' : '') }, l); box[k] = c; c.onchange = () => row.classList.toggle('on', c.checked);
        row.append(el('button', { type: 'button', class: 'agmore', 'aria-expanded': 'false', 'aria-label': t2('Xem giải thích: ', 'What this means: ') + t2(vi, en), onclick: ev => ev.currentTarget.setAttribute('aria-expanded', String(row.classList.toggle('open'))) }, '?')); return row; });
      const needs = nt('div', { class: 'agree agbox' }, ...need), free = nt('div', { class: 'agree agbox' }, ...opts);   // the sign-up shows them on two screens, the page for an account from before on one
      const node = nt('div', { class: 'agree', id: 'agreeForm' }, el('h2', {}, ...bi('Cần để học', 'Needed to learn')), needs,
        el('h2', {}, ...bi('Tuỳ bạn: bật mục nào cũng được, không bật vẫn học đủ', 'Your choice: learning works fully without them')), free,
        el('p', { class: 'muted' }, ...bi('Bạn đổi ý lúc nào cũng được ở Cài đặt → Quyền dữ liệu của con.', 'You can change your mind at any time in Settings → Your child’s data choices.')));
      return { node, need: needs, opts: free, read: () => Object.fromEntries(Object.keys(box).map(k => [k, box[k].checked])), missing: () => { const open = [box.parent, box.terms, box.data].find(c => c && !c.checked); if (!open) return ''; open.focus(); return t2('Hãy tích đủ các ô cần để học.', 'Please tick every box that is needed to learn.'); } };
    }

    /* ---------- six digits by e-mail ---------- */
    const MSG = { bad_code: ['Mã chưa đúng hoặc đã hết hạn. Kiểm tra lại, hoặc gửi mã mới.', 'That code is wrong or has expired. Check it or send a new one.'], code_wait: ['Vừa gửi mã xong. Đợi một phút rồi gửi lại.', 'A code was just sent. Wait a minute, then send again.'],
      code_limit: ['Đã gửi quá nhiều mã cho địa chỉ này. Hãy thử lại sau 24 giờ hoặc gọi 0333 373 106.', 'Too many codes were sent to this address. Try again in 24 hours or call 0333 373 106.'], code_first: ['Email cần được xác nhận lại. Hãy quay lại bước đầu.', 'Please confirm your email address again in the first step.'],
      parent_first: ['Mục này cần cha mẹ cho phép.', 'A parent has to allow this.'], self_first: ['Từ đủ 16 tuổi, học sinh tự đăng ký bằng email của mình. Hãy chọn “Tôi là học sinh” ở trên.', 'From 16 the learner registers with an email of their own. Choose “I am the learner” above.'],
      bad_birth_year: ['Camday dành cho học sinh từ 4 đến 18 tuổi. Hãy kiểm tra năm sinh.', 'Camday is for learners from 4 to 18. Please check the year of birth.'], bad_stage: ['Stage này không hợp với tuổi. Hãy chọn lại.', 'That Stage does not fit the age. Please choose again.'], bad_nickname: ['Hãy nhập họ tên của học sinh.', 'Please enter the learner’s full name.'],
      agree_first: ['Hãy tích các ô ở phần “Cần để học”.', 'Please tick the boxes under “Needed to learn”.'], confirm_first: ['Cha mẹ cần xác nhận tài khoản này trước.', 'A parent has to confirm this account first.'], bad_parent_email: ['Địa chỉ email chưa đúng.', 'That email address does not look right.'], bad_name: ['Hãy nhập họ tên.', 'Please enter your name.'] };
    const say = e => (MSG[e && e.code] ? t2(...MSG[e.code]) : errText(e));
    // send() → { to?, echo? }; check(code) resolves when it was right. Used at sign-up, by a parent of an older account, and to switch a permission on
    function codeBox({ to, send, check, back }) {
      const e = errBox(), inp = el('input', { type: 'text', id: 'suCode', inputmode: 'numeric', autocomplete: 'one-time-code', maxlength: 6, placeholder: '000000', 'aria-label': t2('Mã 6 số', 'Six-digit code') }), sent = el('p', { class: 'muted', id: 'codeSent' }), test = el('p', { class: 'banner info', id: 'codeEcho', hidden: true });
      const busy = (b, f) => async () => { e.textContent = ''; b.disabled = true; try { await f(); } catch (x) { e.textContent = say(x); if (x && x.code === 'bad_code') inp.focus(); } b.disabled = false; };
      const fire = async () => { const r = await send(); sent.replaceChildren(...bi(`Camday đã gửi mã 6 số tới ${r.to || to}. Mã dùng được trong 10 phút. Không thấy thư thì xem mục thư rác.`, `Camday sent a six-digit code to ${r.to || to}. It works for 10 minutes. If you cannot see it, look in spam.`));
        if (r.echo || r.trial) { test.hidden = false; test.textContent = r.echo ? t2(`Bản thử, không gửi thư thật. Mã là ${r.echo}.`, `Test site, no real letter. The code is ${r.echo}.`)
          : t2('Bản thử, không gửi thư thật. Mã chỉ hiện ở đây với tài khoản mới mở trong 24 giờ.', 'Test site, no real letter. The code shows here only for an account made in the last 24 hours.'); } inp.focus({ preventScroll: true }); };
      const again = el('button', { class: 'btn small ghost', type: 'button', id: 'suCodeAgain' }, ...bi('Gửi lại mã', 'Send again')), ok = el('button', { class: 'btn primary', type: 'button', id: 'suCodeOk' }, ...bi('Xác nhận', 'Confirm'));
      again.onclick = busy(again, fire); ok.onclick = busy(ok, async () => { if (!/^\d{6}$/.test(inp.value.trim())) throw { code: 'bad_code' }; await check(inp.value.trim()); });
      inp.onkeydown = ev => { if (ev.key === 'Enter') ok.click(); };
      const node = el('div', { class: 'form codebox notex', 'data-tr': '1' }, sent, test, inp, e, ok, el('div', { class: 'btnrow between' }, back ? el('button', { class: 'btn small ghost', type: 'button', onclick: back }, ...bi('← Quay lại', 'Back')) : el('span'), again));
      busy(ok, fire)(); return node;
    }

    /* ---------- a quiz taken while signing up, for a child who has not said yes yet: its results wait on this device, not on the server ---------- */
    // { learner: results }, so that no other child's yes takes or deletes them (PLACE-CHILD-01); before 31 December 2026 it was one result with its learner (lid)
    const waits = () => { try { const w = JSON.parse(localStorage.getItem('camday.placement')) || {}; return w.lid ? { [w.lid]: w.pl } : w; } catch (x) { return {}; } };
    function quizWaits(id, pl) { const w = waits(); if (pl) w[id] = pl; else delete w[id]; try { if (Object.keys(w).length) localStorage.setItem('camday.placement', JSON.stringify(w)); else localStorage.removeItem('camday.placement'); } catch (x) { } }
    // the dashboard is open, so the yes is there, also when it was given on another device
    function quizKept() { const id = learner().id, pl = waits()[id]; if (!pl) return; Core.keep('placement', Core.S.states.placement || pl).then(ok => ok && quizWaits(id)); }

    /* ---------- the child's own screen (7 to 15, first visit), and the learner's own at 16 ---------- */
    // what a child says yes to: here, and in the sign-up of a child who fills it in alone
    const childPoints = () => { const point = (ic, vi, en) => el('li', {}, el('span', { 'aria-hidden': 'true' }, ic), el('span', {}, ...bi(vi, en)));
      return nt('div', {}, el('ul', { class: 'gatelist' }, point('📒', 'Camday giữ tên, câu trả lời và điểm của con để chấm bài và giúp con.', 'Camday keeps your name, your answers and your marks, to check your work and help you.'),
        point('🔒', 'Bạn khác không thấy con, trừ khi cha mẹ cho phép và con muốn.', 'Other learners do not see you, unless your parent allows it and you want it.'),
        point('💬', 'Con đổi ý lúc nào cũng được. Con chỉ cần nói với cha mẹ.', 'You can change your mind at any time. Just tell your parent.')), el('p', { class: 'authalt' }, el('a', { href: '#privacy-kids', target: '_blank' }, ...bi('Đọc thêm, bằng lời dễ hiểu', 'Read more, in simple words')))); };
    function childGate() {
      const l = learner(), e = errBox(), asked = S.asked === l.id;
      const answer = yes => async ev => { const b = ev.currentTarget; b.disabled = true; e.textContent = '';
        try { await Backend.childSays(l.id, yes); if (!yes) { S.asked = l.id; render(); return; }
          await Core.boot(); toast(t2(`Chào mừng ${l.nickname}!`, `Welcome, ${l.nickname}!`)); if (!/^#stage-/.test(location.hash)) go('home'); render(); } catch (x) { b.disabled = false; e.textContent = say(x); } };
      show(nt('section', { class: 'card authcard childgate', id: 'childGate' }, el('h1', {}, ...bi(`Chào ${l.nickname}!`, `Hello ${l.nickname}!`)),
        asked ? el('p', { class: 'banner info', id: 'childAsk' }, ...bi('Không sao cả. Con cứ hỏi cha mẹ điều con muốn biết. Khi nào sẵn sàng, con bấm “Con đồng ý”.', 'That is fine. Ask your parents whatever you want to know. When you are ready, press “Yes, I agree”.'))
          : el('p', { class: 'muted' }, ...bi('Cha mẹ đã mở tài khoản này để con học. Trước khi bắt đầu, Camday muốn hỏi con.', 'Your parent opened this account for you to learn. Before you start, Camday wants to ask you.')),
        childPoints(),
        el('p', { class: 'muted small' }, ...bi('Con chưa đồng ý thì Camday chưa lưu việc học nào.', 'Until you say yes, Camday saves no learning.'), ' ', t2('Dành cho cha mẹ', 'For the parent'), ': ', el('a', { href: '#plans' }, t2('gói học', 'plans')), ' · ', el('a', { href: '#settings' }, t2('Cài đặt', 'Settings'))),
        el('div', { class: 'btnrow gatebar gask' }, el('p', { class: 'lex' }, ...bi('Con có muốn học trên Camday không?', 'Do you want to learn on Camday?')), e,
          el('button', { class: 'btn primary', type: 'button', id: 'childYes', onclick: answer(true) }, ...bi('Con đồng ý', 'Yes, I agree')), el('button', { class: 'btn ghost', type: 'button', id: 'childNo', onclick: answer(false) }, ...bi('Con muốn hỏi thêm', 'I want to ask first')))));
    }
    // these pages stand in the world of the learner's own stage, its three guides in the picture
    const show = card => { const G = gateShell(card, 'family'), lv = Core.levelOf(Core.STAGE) || 4; $main().append(G.node); G.set({ lv, stage: lv, at: 0 }); };
    function sixteenPage() {
      const l = learner(), e = errBox(), rows = PURPOSES.map(([k, vi, vd, en, ed]) => [k, ...tick('own-' + k, false, vi.replace('của con', 'của em').replace('con', 'em'), en, el('small', { class: 'why2' }, ...bi(vd, ed)), Core.may(k) ? el('small', { class: 'tag' }, t2('đang bật', 'on now')) : null)]);
      const save = el('button', { class: 'btn primary', type: 'button', id: 'ownSave', onclick: async () => { save.disabled = true; e.textContent = ''; try { await Backend.turned16(l.id, rows.filter(r => r[1].checked).map(r => r[0])); await Core.boot(); toast(t2('Đã lưu lựa chọn của em.', 'Your choices are saved.')); go('home'); render(); } catch (x) { save.disabled = false; e.textContent = say(x); } } }, ...bi('Em đã đủ 16 tuổi. Lưu lựa chọn của em', 'I am 16 or over. Save my choices'));
      show(nt('section', { class: 'card authcard', id: 'sixteen' }, el('h1', {}, ...bi('Từ 16 tuổi, em tự quyết định về dữ liệu của mình', 'From 16 you decide about your own data')),
        el('p', {}, ...bi('Trước đây cha mẹ chọn thay em. Bây giờ em chọn lại từng mục. Mục nào không tích sẽ tắt. Camday báo cho cha mẹ biết em đã nhận quyền này.', 'Until now a parent chose for you. Now you choose each point again. What you do not tick is switched off. Camday tells your parent that you have taken this over.')),
        el('div', { class: 'agbox' }, ...rows.map(r => r[2])), el('p', {}, link('privacy', 'Bảo vệ dữ liệu cá nhân', 'Personal data'), ' · ', link('terms', 'Điều khoản', 'Terms')), e, el('div', { class: 'btnrow gatebar' }, save)));
    }

    /* ---------- an account a child made before these rules: a parent stands behind it ---------- */
    const needsParent = l => !!(l && l.id && !l.org_id && l.consent_status === 'not_required' && (age(l.birth_year) == null || age(l.birth_year) <= 16) && !(last('age16') || {}).given);
    const staff = () => { const p = (Core.S.me || {}).profile || {}; return ['admin', 'marker'].includes(p.role) || !!Core.S.org; };
    const overdue = () => !!(CFG.familyBy && new Date() >= new Date(CFG.familyBy));
    function confirmPage() {
      const l = learner(); if (!needsParent(l)) return go('settings');
      const F = S.conf = S.conf || {}, e = errBox(), card = nt('section', { class: 'card authcard', id: 'familyConfirm' }); show(card);
      const form = () => { const name = el('input', { type: 'text', id: 'cfName', autocomplete: 'name', maxlength: 80, value: F.name || '' }), email = el('input', { type: 'email', id: 'cfEmail', autocomplete: 'email', value: F.email || l.parent_email || '' }), A = agreeForm({ was: F.agree });
        card.replaceChildren(el('h1', {}, ...bi('Cha mẹ xác nhận tài khoản của con', 'A parent confirms this account')),
          el('p', {}, ...bi(`Tài khoản của ${l.nickname} được mở trước khi có quy định mới. Học sinh dưới 16 tuổi cần cha, mẹ hoặc người giám hộ đứng tên và đồng ý. Kết quả học của con được giữ nguyên.`, `The account of ${l.nickname} was opened before the new rules. For a learner under 16 a parent or guardian has to stand behind it and agree. All results are kept.`)),
          el('div', { class: 'form' }, field(t2('Họ tên cha, mẹ hoặc người giám hộ', 'Name of the parent or guardian'), name), field(t2('Email của người đó', 'Their email address'), email), A.node, e,
            el('button', { class: 'btn primary', type: 'button', id: 'cfNext', onclick: () => { Object.assign(F, { name: name.value.trim(), email: email.value.trim(), agree: A.read() });
              e.textContent = ''; if (F.name.length < 2) { wrong(name, say({ code: 'bad_name' })); return; } if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(F.email)) { wrong(email, say({ code: 'bad_parent_email' })); return; } if (A.missing()) { e.textContent = A.missing(); return; }
              card.replaceChildren(el('h1', {}, ...bi('Xác nhận email', 'Confirm the email address')), codeBox({ to: F.email, back: form, send: () => Backend.signupCode(F.email),
                check: async code => { const t = await Backend.signupCheck(F.email, code); await Backend.familyConfirm({ learner: l.id, name: F.name, email: F.email, agree: F.agree, ticket: t.ticket }); S.conf = null; await Core.boot(); toast(t2('Cảm ơn bạn. Tài khoản đã được xác nhận.', 'Thank you. The account is confirmed.')); go('home'); render(); } })); } }, ...bi('Tiếp', 'Next')),
            el('p', { class: 'muted' }, ...bi('Con đã đủ 16 tuổi? ', 'Already 16? '), age(l.birth_year) === 16 ? el('a', { href: '#sixteen' }, t2('Tự xác nhận ở đây', 'Confirm it here')) : t2('Viết cho privacy@camday.academy để sửa năm sinh.', 'Write to privacy@camday.academy to correct the year of birth.')))); };
      form();
    }
    // what stands between this account and the lessons: '' = nothing. Plans, Settings, contracts and the policy pages stay open for the parent
    function gateFor() { const l = learner(); if (!l.id || Core.S.guest || staff()) return ''; if (l.consent_status === 'pending') return 'child'; if (l.consent_status === 'approved' && age(l.birth_year) > 16) return 'sixteen'; return needsParent(l) && overdue() ? 'confirm' : ''; }
    const gate = () => ({ child: childGate, sixteen: sixteenPage, confirm: confirmPage })[gateFor()]();
    const banner = () => { const l = learner(); if (Core.S.guest || staff() || !needsParent(l) || overdue()) return null;
      return nt('div', { class: 'banner adv', id: 'familyBanner' }, ...bi('Tài khoản này cần cha mẹ xác nhận. Kết quả học được giữ nguyên.', 'A parent has to confirm this account. All results are kept.'), ' ', el('a', { class: 'btn small', href: '#family' }, ...bi('Cha mẹ xác nhận', 'Parent confirms'))); };

    /* ---------- Settings: the choices, who made them, and a way back for each ---------- */
    function onOff(l, k, title, box) {
      const back = () => { box.checked = Core.may(k); };
      const save = async (on, f) => { try { await f(); await Core.refreshChoices(); await Core.refreshAccount(); toast(on ? t2('Đã bật.', 'Switched on.') : t2('Đã tắt.', 'Switched off.')); render(); } catch (x) { back(); toast(say(x)); } };
      if (!box.checked) return save(false, () => Backend.setChoice(l.id, k, false));
      if (l.consent_status === 'not_required') {   // 16 or over: decides alone
        if (k !== 'weekly_report') return save(true, () => Backend.setChoice(l.id, k, true));
        const inp = el('input', { type: 'email', id: 'chMail', value: l.parent_email || '' }), e = errBox();
        modal(title, nt('div', { class: 'form' }, field(t2('Gửi báo cáo tới địa chỉ', 'Send the reports to'), inp), e), [{ t: t2('Thôi', 'Cancel'), cls: 'ghost' }, { t: t2('Bật', 'Switch on'), cls: 'primary', on: async () => { try { await Backend.setChoice(l.id, k, true, inp.value.trim()); } catch (x) { e.textContent = say(x); return true; } save(true, async () => { }); } }], back); return; }   // back: also after Escape or the X, or the switch stood at "on" and nothing was on (SWITCH-TRUE-01)
      const close = modal(title, nt('div', {}, el('p', {}, ...bi('Để bật mục này, cha mẹ nhập mã gửi tới email của mình.', 'To switch this on, the parent types the code sent to their email.')),
        codeBox({ send: () => Backend.askChoice(l.id, k), check: async code => { await Backend.askChoice(l.id, k, code); close(); await save(true, async () => { }); } })), [{ t: t2('Thôi', 'Cancel'), cls: 'ghost' }], back);
    }
    function choicesCard() {
      const l = learner(), org = !!l.org_id, wait = needsParent(l), log = Core.S.choices || [], self = l.consent_status === 'not_required' && !org && !wait;
      const rows = PURPOSES.map(([k, vi, vd, en, ed]) => { const c = el('input', { type: 'checkbox', id: 'ch-' + k, disabled: org || wait || null }); c.checked = Core.may(k); c.onchange = () => onOff(l, k, t2(vi, en), c); const row = el('label', { class: 'switch' }, c, el('span', {}, el('b', {}, ...bi(vi, en)), el('small', { class: 'why2' }, ...bi(vd, ed))));
        return k !== 'weekly_report' || !c.checked ? row : el('div', {}, row, el('p', { class: 'reportlink' }, el('a', { id: 'reportLink', href: '#report-' + (l.report_token || l.id), target: '_blank' }, ...bi('Mở báo cáo bây giờ', 'Open the report now')),
          el('small', { class: 'why2' }, ...bi('Cha mẹ mở trên máy của mình, không cần đăng nhập, nên con vẫn học bình thường. Ai có đường dẫn này đều xem được báo cáo: chỉ gửi cho người nhà.', 'Parents open it on their own device without logging in, so the child’s lesson goes on. Anyone with this link can see the report: share it only within the family.')))); });
      const who = r => (WHO[r.actor] || WHO.account)[VI ? 0 : 1];
      return nt('section', { class: 'card agree', id: 'choicesCard' }, el('h2', {}, ...bi(self ? 'Quyền dữ liệu của em' : 'Quyền dữ liệu của con', self ? 'Your data choices' : 'Your child’s data choices')),
        el('p', { class: 'muted' }, ...(org ? bi('Tài khoản này do nhà trường cấp. Nhà trường quyết định các mục dưới đây theo sự đồng ý của cha mẹ.', 'This account belongs to a school. The school decides the points below with the parents’ agreement.')
          : wait ? bi('Cha mẹ cần xác nhận tài khoản trước khi bật các mục này.', 'A parent has to confirm the account before these can be switched on.') : self ? bi('Tắt hoặc bật lúc nào cũng được. Lựa chọn có hiệu lực ngay.', 'Switch them on or off at any time. It works at once.')
            : bi('Tắt lúc nào cũng được và có hiệu lực ngay. Khi bật lại, cha mẹ nhập mã gửi qua email.', 'Switch off at any time, at once. To switch on, the parent types a code sent by email.'))),
        wait ? el('p', {}, el('a', { class: 'btn primary small', href: '#family' }, ...bi('Cha mẹ xác nhận tài khoản', 'Parent confirms the account'))) : null, ...rows,
        el('details', { id: 'choiceLog' }, el('summary', {}, ...bi('Ai đã chọn gì, lúc nào', 'Who chose what, and when')), log.length ? el('ul', { class: 'choicelog' }, ...log.slice(0, 60).map(r => el('li', {}, `${dateTime(r.at)} · ${who(r)} · ${(KIND[r.kind] || [r.kind, r.kind])[VI ? 0 : 1]}: ${r.given ? t2('đồng ý', 'yes') : t2('không', 'no')} `, el('small', { class: 'muted' }, `(${r.version})`)))) : el('p', { class: 'muted' }, ...bi('Chưa có lựa chọn nào.', 'Nothing yet.'))),
        l.consent_status === 'approved' && age(l.birth_year) === 16 ? el('p', {}, el('a', { href: '#sixteen' }, ...bi('Con đã đủ 16 tuổi: chuyển quyền quyết định cho con', 'Already 16: let the learner decide'))) : null,
        org ? null : el('p', { class: 'muted' }, ...bi('Muốn rút đồng ý với dữ liệu học thì Camday không dạy tiếp được: tài khoản sẽ được xoá.', 'If you take back permission for learning data, Camday cannot teach: the account is deleted.'), ' ', el('button', { class: 'btn small ghost', type: 'button', id: 'withdrawAll', onclick: () => deleteFlow() }, ...bi('Rút đồng ý và xoá tài khoản', 'Withdraw and delete the account'))));
    }
    // the words and the look of the letters (shared/mail-core.js, 40 KB): only the report page needs them here
    const letters = () => (window.MailCore ? Promise.resolve(window.MailCore) : new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'shared/mail-core.js?v=' + (window.CAMDAY_BUILD || ''); s.onload = () => ok(window.MailCore); s.onerror = no; document.head.append(s); }));
    // the report by its link (public.report_view): no login, so a child who is learning or sitting a test is not signed out
    async function reportPage(token) {
      const m = $main(), d = await Backend.reportView(token), h = d && (await letters()).render('weekly_report', { ...d, lang: LANG, live: true }).html;   // no answer is not "switched off": the page then says that it could not load (REPORT-NET-01)
      m.append(h ? nt('div', { id: 'reportView', html: new DOMParser().parseFromString(h, 'text/html').body.innerHTML })
        : nt('section', { class: 'card narrow' }, el('h1', {}, ...bi('Đường dẫn này không còn dùng được', 'This link no longer works')), el('p', {}, ...bi('Báo cáo đã tắt hoặc đường dẫn đã đổi. Cha mẹ lấy đường dẫn mới ở Cài đặt → Quyền dữ liệu của con.', 'The reports are off or the link has changed. A parent finds the new link in Settings → Your child’s data choices.'))));
    }
    const micOff = () => toast(t2('Micro đang tắt. Bật ở Cài đặt → Quyền dữ liệu của con.', 'The microphone is off. Switch it on in Settings → Your child’s data choices.'));
    // a visitor's yes or no, in the words of the speaking card. Nothing is chosen in advance; a window closed without a choice is a no
    const micAsk = () => new Promise(res => modal('Before the microphone opens', el('div', {}, el('p', {}, 'Your browser turns the voice into text, so Google, Apple or Microsoft may receive the sound. Camday does not record or keep it. Under 16, ask a parent first.'), el('p', {}, 'Where you can hear yourself again, the sound stays on this device.')),
      [{ t: 'Without the microphone', on: () => res(false) }, { t: 'A parent says yes, or I am 16 or over', on: () => res(true) }], () => res(false)));

    /* ---------- orders and contracts ---------- */
    const DAY = 864e5, day0 = d => { const x = new Date(d); x.setHours(0, 0, 0, 0); return x; }, TERMS = { '6m': ['6 tháng', '6 months'], '12m': ['1 năm, có Tutor Camday', '1 year, with Tutor Camday'] };
    // what is left of a paid plan if it stopped today: paid × days left ÷ days of the plan, up to the next thousand (policy "refund", section 4)
    function unused(paid, from, to, now = new Date()) { const all = Math.round((day0(to) - day0(from)) / DAY), left = Math.max(0, Math.min(all, Math.round((day0(to) - day0(now)) / DAY))); return { all, left, back: all > 0 ? Math.min(paid, Math.ceil(paid * left / all / 1000) * 1000) : 0 }; }
    // the order as the buyer sees it before paying (E-commerce Law art. 12): every line, a way back, one box to tick
    function orderBox({ keys, term, base, vat, vatPct, offer, back }) {
      const l = learner(), end = new Date(); end.setMonth(end.getMonth() + (term === '12m' ? 12 : 6)); const [c, lab] = tick('orderAgree', false, 'Tôi đồng ý với đơn hàng này, với Điều khoản, Giá và thanh toán, Đổi gói và hoàn tiền, và đồng ý trả trước học phí của cả thời hạn.', 'I agree to this order, to the Terms, Prices and payment, and Changes and refunds, and to paying for the whole length in advance.',
        el('span', { class: 'doclinks' }, link('terms', 'Điều khoản', 'Terms'), link('payment', 'Giá và thanh toán', 'Prices and payment'), link('refund', 'Đổi gói và hoàn tiền', 'Changes and refunds')));
      const node = nt('div', { class: 'orderbox', id: 'orderBox' }, el('h3', {}, ...bi('Đơn hàng của bạn', 'Your order')), orderTable([
        [['Dịch vụ', 'Service'], `Camday: ${courseNames(keys)}`], [['Học sinh', 'Learner'], l.nickname || ''], [['Thời hạn', 'Length'], TERMS[term][VI ? 0 : 1]], [['Ngày bắt đầu', 'First day'], t2(`khi tiền về (hôm nay là ${date(new Date())})`, `when the money arrives (today is ${date(new Date())})`)], [['Ngày hết hạn', 'Last day'], t2(`dự kiến ${date(end)}`, `about ${date(end)}`)],
        [['Cách cung cấp', 'Delivered'], t2('học trực tuyến tại camday.academy, mở ngay khi tiền về', 'online, open as soon as the money arrives')], [['Ưu đãi', 'Offer'], offer || t2('không có', 'none')], [['Giá trước thuế', 'Price before tax'], vnd(base)], [[`Thuế GTGT ${vatPct}%`, `VAT ${vatPct}%`], vnd(vat)], [['Tổng phải trả', 'Total'], el('b', { id: 'orderTotal' }, vnd(base + vat))], [['Thanh toán', 'Payment'], t2('chuyển khoản VietQR qua payOS, một lần, không tự gia hạn', 'bank transfer by VietQR through payOS, once, no renewal')]]),
        back ? el('div', { class: 'btnrow' }, el('button', { class: 'btn small ghost', type: 'button', id: 'orderEdit', onclick: back }, ...bi('Sửa Stage, môn hoặc thời hạn', 'Change Stage, subjects or length'))) : null, lab);
      return { node, ok: () => c.checked, box: c, order: { version: VERSION, base, vat, total: base + vat } };
    }
    const orderTable = rows => el('table', { class: 'legaltab ordertab' }, ...rows.map(([[vi, en], v]) => el('tr', {}, el('th', { scope: 'row' }, ...bi(vi, en)), el('td', {}, v))));
    async function ordersCard() {
      const l = learner(), box = nt('section', { class: 'card', id: 'ordersCard' }, el('h2', {}, ...bi('Đơn hàng và hợp đồng', 'Orders and contracts'))); let rows = null; try { rows = await Backend.orders(l.id) || []; } catch (e) { }
      box.append(!rows ? el('p', { class: 'err', role: 'alert' }, t2('Chưa tải được danh sách này. Hãy tải lại trang.', 'This list could not load. Please load the page again.')) : rows.length ? el('ul', { class: 'orderlist' }, ...rows.map(o => el('li', {}, el('span', {}, el('b', {}, courseNames(o.stages)), ` · ${(TERMS[o.term] || TERMS['6m'])[VI ? 0 : 1]} · ${vnd(Number(o.amount))}`, el('br'), el('small', { class: 'muted' }, `${t2('Mã đơn', 'Order')} ${o.ord} · ${date(o.at)} · `, o.paid_at ? t2(`đã trả, học đến ${date(o.ends)}`, `paid, open until ${date(o.ends)}`) : t2('chưa trả tiền', 'not paid'))), el('a', { class: 'btn small', href: '#contract-' + o.ord }, ...(o.paid_at ? bi('Xem hợp đồng', 'Contract') : bi('Xem đơn hàng', 'Order'))))))
        : el('p', { class: 'muted' }, ...bi('Chưa có đơn hàng nào.', 'No orders yet.')));
      return box;
    }
    async function contractPage(ord) {
      const m = $main(), l = learner(); let o = null, D = null; try { o = (await Backend.orders(l.id)).find(x => String(x.ord) === ord); D = o && await doc('vi', (o.detail || {}).version || VERSION); } catch (e) { }
      if (!o || !D) { m.append(nt('section', { class: 'card narrow' }, el('h1', {}, ...bi('Không mở được đơn hàng này', 'This order cannot be opened')), el('p', {}, el('a', { href: '#settings' }, t2('Về Cài đặt', 'Back to Settings'))))); return; }
      const d = o.detail || {}, buyer = d.buyer || {}, c = CFG.company || {}, u = o.paid_at ? unused(Number(o.amount), o.paid_at, o.ends) : null;
      const paper = el('article', { class: 'card legal contract', id: 'contract', lang: 'vi' }, el('h1', {}, o.paid_at ? 'Hợp đồng cung cấp dịch vụ học trực tuyến' : 'Đơn hàng chưa thanh toán'), el('p', {}, `Số ${o.ord}. ` + (o.paid_at ? `Giao kết lúc ${dateTime(o.paid_at)}, khi Camday nhận đủ tiền.` : `Đặt lúc ${dateTime(o.at)}. Hợp đồng chỉ được giao kết khi Camday nhận đủ tiền.`)),
        el('h2', {}, 'Bên cung cấp dịch vụ'), el('p', {}, `${c.name || ''}. Mã số thuế ${c.taxId || ''}. Trụ sở: ${c.address || ''}. Điện thoại ${c.phone || ''}, email ${c.email || ''}.${c.rep ? ` Người đại diện theo pháp luật: ${c.rep}.` : ''}`),
        el('h2', {}, 'Người mua'), el('p', {}, `${buyer.name || ''}, email ${buyer.email || ''}. Học sinh: ${l.nickname}.`),
        el('h2', {}, 'Nội dung đơn hàng'), el('table', { class: 'legaltab ordertab' }, ...[['Dịch vụ', `Camday: ${courseNames(o.stages, true)}`], ['Thời hạn', (TERMS[o.term] || TERMS['6m'])[0]], ['Ngày bắt đầu', o.paid_at ? date(o.paid_at) : 'khi tiền về'], ['Ngày hết hạn', o.ends ? date(o.ends) : 'tính từ ngày tiền về'], ['Giá trước thuế', d.base != null ? vnd(d.base) : ''], ['Thuế GTGT', d.vat != null ? vnd(d.vat) : ''], ['Tổng tiền', vnd(Number(o.amount))], ['Thanh toán', 'chuyển khoản qua payOS, trả trước, không tự gia hạn'], ['Người mua đồng ý lúc', d.agreed_at ? dateTime(d.agreed_at) : ''], ['Bản điều khoản', `${d.version || ''}`]].filter(r => r[1]).map(r => el('tr', {}, el('th', { scope: 'row' }, r[0]), el('td', {}, r[1])))),
        ...['terms', 'payment', 'refund', 'privacy'].flatMap(k => [el('h1', { class: 'part' }, D.pages[k][0]), ...sections(D.pages[k])]));
      const save = async () => { const html = `<!doctype html><html lang="vi"><meta charset="utf-8"><title>Hợp đồng Camday ${o.ord}</title><style>body{font:16px/1.55 system-ui,Arial,sans-serif;max-width:780px;margin:32px auto;padding:0 16px;color:#111}h1{font-size:24px}h2{font-size:18px;margin:18px 0 4px}h1.part{margin-top:40px;border-top:1px solid #999;padding-top:20px}table{border-collapse:collapse;width:100%}th,td{border:1px solid #999;padding:6px 9px;text-align:left;vertical-align:top}</style>${paper.innerHTML}</html>`;
        await Core.saveFile(`Hop-dong-Camday-${o.ord}.html`, new Blob([html], { type: 'text/html;charset=utf-8' })); };
      m.append(nt('div', { class: 'btnrow noprint', id: 'contractBar' }, el('a', { class: 'btn ghost', href: '#settings' }, ...bi('← Cài đặt', 'Settings')), el('button', { class: 'btn primary', type: 'button', id: 'contractSave', onclick: save }, ...bi('Tải về', 'Download')), el('button', { class: 'btn', type: 'button', id: 'contractPrint', onclick: () => window.print() }, ...bi('In hoặc lưu PDF', 'Print or save as PDF')),
        o.paid_at ? el('button', { class: 'btn', type: 'button', id: 'contractAsk', onclick: () => ask(o, u) }, ...bi('Đổi gói hoặc hoàn tiền', 'Change plan or refund')) : null), VI ? '' : nt('p', { class: 'muted noprint' }, 'The contract is in Vietnamese: that version applies.'),
        u ? nt('p', { class: 'banner info noprint', id: 'contractLeft' }, ...bi(`Gói dài ${u.all} ngày, còn ${u.left} ngày. Nếu dừng hôm nay trong trường hợp được hoàn, phần chưa dùng tạm tính là ${vnd(u.back)}.`, `The plan lasts ${u.all} days, ${u.left} are left. If it stopped today in a case that is refunded, the unused part is about ${vnd(u.back)}.`)) : '', nt('div', {}, paper)); if (m.isConnected) document.body.classList.add('ct-print');   // as PRINT-IOS-01 in app.js
    }
    // n working days ahead, weekends left out. shortcut: public holidays are not known here, so the text says so
    const workday = n => { const d = new Date(); while (n > 0) { d.setDate(d.getDate() + 1); if (d.getDay() % 6) n--; } return date(d); };
    function ask(o, u) {
      const kind = el('select', { id: 'askKind' }, ...[['đổi gói', 'Change the plan'], ['hoàn tiền', 'Refund'], ['dừng gói', 'Stop the plan']].map(([vi, en]) => el('option', { value: vi }, t2(vi, en)))), why = el('textarea', { rows: 4, id: 'askWhy', maxlength: 1500 }), e = errBox(), early = (new Date() - new Date(o.paid_at)) / DAY <= 7;
      modal(t2('Đổi gói hoặc hoàn tiền', 'Change plan or refund'), nt('div', { class: 'form' }, el('p', { class: 'muted' }, ...(early ? bi('Khoá học mở chưa quá 7 ngày: bạn được đổi một lần sang Stage, môn hoặc thời hạn khác.', 'The course opened less than 7 days ago: you may change once to another Stage, subject or length.') : bi('Đã quá 7 ngày đổi gói. Camday vẫn xem các trường hợp hoàn tiền trong chính sách.', 'The 7 days for changing are over. Camday still looks at the cases in the refund policy.'))),
        field(t2('Bạn muốn', 'You want to'), kind), field(t2('Lý do, hoặc gói bạn muốn đổi sang', 'The reason, or the plan you want'), why), e), [{ t: t2('Thôi', 'Cancel'), cls: 'ghost' }, { t: t2('Gửi yêu cầu', 'Send'), cls: 'primary', on: async () => {
        if (why.value.trim().length < 3) { e.textContent = t2('Hãy viết một câu ngắn.', 'Please write a short sentence.'); return true; }
        try { const r = await Backend.report({ learnerId: learner().id, kind: 'refund', message: `Đơn ${o.ord} · ${kind.value} · ${courseNames(o.stages, true)} · ${o.term} · ${vnd(Number(o.amount))} · còn ${u.left}/${u.all} ngày, tạm tính ${vnd(u.back)} · ${why.value.trim()}`.slice(0, 2000) }); receipt(r, 'refund'); } catch (x) { e.textContent = say(x); return true; } } }]);
    }
    // the number of a request and the day it is answered by (contact page: how long it takes)
    const DUE = { refund: [2, 5], complaint: [2, 7], privacy: [2, 0], billing: [1, 1] };
    function receipt(r, kind) { const [a, b] = DUE[kind] || [1, 0];
      modal(t2('Đã nhận yêu cầu', 'Request received'), nt('div', { id: 'requestReceipt' }, el('p', {}, ...bi(`Mã yêu cầu: ${String(r && r.id || '').slice(0, 8)}`, `Request number: ${String(r && r.id || '').slice(0, 8)}`)), el('p', {}, ...bi(`Camday trả lời qua email của tài khoản, chậm nhất ngày ${workday(a)}${b > a ? `, và có kết quả chậm nhất ngày ${workday(b)}` : ''} (chưa tính ngày lễ).`, `Camday answers to the email of the account by ${workday(a)}${b > a ? ` and gives the result by ${workday(b)}` : ''} (public holidays not counted).`))), [{ t: t2('Đóng', 'Close'), cls: 'primary' }]); }

    return { reportPage, legalPage, agreeForm, childPoints, codeBox, say, bi, t2, nt, gate, gateFor, quizWaits, quizKept, banner, confirmPage, sixteenPage, choicesCard, ordersCard, contractPage, orderBox, receipt, micOff, micAsk, unused, needsParent: () => needsParent(learner()), age };
  };
})();
