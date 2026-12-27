/* Camday — Science Stage 7. Views and routing (v3: student accounts, guest mode, server marking).
   Visual language: Camday Cambridge Science Design System v3. */
(function () {
  const { el, esc } = QE;
  let C, st;
  // The leaderboard is switched off (the user asked to remove it). Set to true to bring back the page, nav link, dashboard card and settings switch.
  const LEADERBOARD = false;
  const UI = { tab: {}, idx: {}, seek: null, drill: null, staffTab: 'marking', side: 'chapters', testIdx: 0, flags: {}, testOn: false, cc: true, speed: null };
  const $main = () => document.getElementById('main');
  const R = s => s.replace('.', '-');
  const secFromRoute = r => r.split('-').slice(1).join('.');
  const CFG_VIDEO = (window.ATOMIC_CONFIG || {}).videoBase;
  const fmt = t => { t = Math.max(0, Math.round(t)); return `${Math.floor(t / 60)}:${String(t % 60).padStart(2, '0')}`; };
  const lvSrc = V => CFG_VIDEO ? CFG_VIDEO + V.src.replace('media/mv/', '') : V.src;
  // lesson videos, books, reading packs and experiment media sit in private buckets: the gate (edge function `media`) checks the account and
  // course and returns a link for a few hours; without a gate (local preview) the plain file is used
  const VGATE = (window.ATOMIC_CONFIG || {}).videoGate, vlinks = {}, vwhy = {};
  async function signed(f, signal) {
    const c = vlinks[f]; if (c && c.until > Date.now()) return c.url;
    const tok = await Backend.accessToken().catch(() => null);
    const j = await fetch(VGATE, { method: 'POST', signal, headers: { 'Content-Type': 'application/json', ...(tok ? { Authorization: 'Bearer ' + tok } : {}) }, body: JSON.stringify({ f }) }).then(r => (r.ok ? r.json() : { why: 'gate ' + r.status })).catch(() => ({ why: 'no answer' }));
    vwhy[f] = j.why; if (j.url) vlinks[f] = { url: j.url, until: Date.now() + 3 * 3600e3 };
    return j.url || '';
  }
  async function videoUrl(V, signal) {
    const raw = String((V && V.src) || ''); if (!VGATE || !raw) return raw && !/^(https?:|blob:)/.test(raw) ? lvSrc(V) : raw;
    const f = raw.replace(CFG_VIDEO || '\u0000', '').replace(/^media\/mv\//, '').split('?')[0]; if (/^(https?:|blob:)/.test(f)) return raw;
    return signed(f, signal);
  }
  const DOCF = /^media\/((?:books|read|xp)\/[^?#]+\.(?:pdf|webp|jpg|mp4))(?:\?[^#]*)?(#.*)?$/;
  const docUrl = p => { const m = DOCF.exec(String(p || '')); return VGATE && m ? signed(m[1]).then(u => (u ? u + (m[2] || '') : '')) : Promise.resolve(String(p || '')); };
  const gsrc = (el, p) => { el._page = p; return docUrl(p).then(u => { if (u && el._page === p) el.src = u; return u; }); };   // a page that arrives late never covers the page now open
  // a book page that does not load says so and can be tried again (PAGE-RETRY-01)
  const pageRetry = (img, again, what = 'page') => { const box = el('p', { class: 'muted pgerr', hidden: true }, `This ${what} did not load. `, el('button', { type: 'button', class: 'btn small', onclick: () => { for (const k in vlinks) delete vlinks[k]; again(); } }, 'Try again'));
    img.addEventListener('error', () => { img.hidden = true; box.hidden = false; }); ['load', 'loadedmetadata'].forEach(ev => img.addEventListener(ev, () => { img.hidden = false; box.hidden = true; })); return box; };
  window.CamGate = docUrl;   // for web/exp.js (the experiment room)
  // any link to a book, reading pack or experiment file opens its signed copy in a new tab (the tab opens first so it is not blocked)
  if (VGATE) document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('a[href]'), h = a && a.getAttribute('href'); if (!h || !DOCF.test(h)) return;
    e.preventDefault(); const w = window.open('', '_blank');
    docUrl(h).then(u => { if (u && w) w.location = u; else { if (w) w.close(); toast(Core.S.guest ? 'Create a free account to open this.' : 'This is part of a course you have not opened yet.'); } });
  }, true);
  const setVideo = (v, V, frag, signal) => videoUrl(V, signal).then(u => { if (u && !(signal && signal.aborted)) v.src = u + (frag || ''); else if (!u && !signal) v.dispatchEvent(new Event('error')); return u; });   // signal: the lesson player, which has its own words for a film that does not come
  const fullT = (s, t) => fmt(s.video.offset + t);
  const go = (r, opts) => { if (opts) Object.assign(UI, opts); if (location.hash.slice(1) === r) render(); else location.hash = r; };
  const svgI = (name, size = 16, color) => AtomicIcons.ic(name, { size, filled: /^player-/.test(name), color: color && color !== 'currentColor' && color !== '#1C2A3A' ? color : null });
  const I = { play: 'player-play', pause: 'player-pause', check: 'check', sheet: 'file-text', lock: 'lock', flag: 'flag', bulb: 'bulb', full: 'maximize' };
  const fillTi = (box, c) => { const p = box.querySelector('svg.ti-i:not(.ti-art) path'); if (p) p.setAttribute('fill', c); };   // a Tabler play icon is drawn filled; a library drawing keeps its colours
  const FLAME = AtomicIcons.html('flame', { filled: true, size: 18, color: '#E8590C', plain: true });
  const STAR = AtomicIcons.html('star', { filled: true, size: 16, color: '#E0A800' });
  const unitIcon = (n, g) => { const name = AtomicIcons.unit(g || Core.STAGE, n); if (!name) return el('span', { class: 'ic mic', 'aria-hidden': 'true' }, String(n)); const sp = el('span', { class: 'ic tic c' + (n % 5), 'aria-hidden': 'true' }); sp.append(AtomicIcons.ic(name)); return sp; };
  const STRAND = { 1: 'Enquiry', 2: 'Enquiry', 3: 'Biology', 4: 'Biology', 5: 'Biology', 6: 'Chemistry', 7: 'Chemistry', 8: 'Chemistry', 9: 'Chemistry', 10: 'Physics', 11: 'Physics', 12: 'Physics', 13: 'Earth and Space', 14: 'Earth and Space' };

  /* ---------- small UI helpers ---------- */
  function modal(title, body, buttons) {
    const bg = el('div', { class: 'modal-bg', role: 'dialog', 'aria-modal': 'true', 'aria-label': title });
    const close = () => bg.remove();
    const box = el('div', { class: 'modal' }, el('button', { type: 'button', class: 'mclose', 'aria-label': 'Close', onclick: close }, AtomicIcons.ic('x', { plain: true, size: 18 })), el('h3', {}, title), typeof body === 'string' ? el('p', {}, body) : body,
      el('div', { class: 'btnrow end' }, ...buttons.map(b => el('button', { class: 'btn small ' + (b.cls || ''), type: 'button', onclick: async ev => { const btn = ev.currentTarget; btn.disabled = true; let keep; try { keep = b.on && await b.on(); } finally { btn.disabled = false; } if (keep !== true) close(); } }, b.t))));
    bg.append(box); document.body.append(bg); const f = box.querySelector('button.primary') || box.querySelector('button'); f && f.focus();
    bg.addEventListener('keydown', e => { if (e.key === 'Escape') close(); }); bg.addEventListener('click', e => { if (e.target === bg) close(); });
    return close;
  }
  // ---- interface languages (Vietnamese, Arabic, Hindi, Chinese): web/i18n/<lang>.json, made by tools/i18n_public.py from tools/i18n/*.py
  // { t: { English text: translation }, p: [[English with {} for a number and {t} for a name or title, translation], …] }
  // shortcut: the page is translated after it is drawn, by exact text; lesson content (questions, notes, titles) and the staff pages stay English; move to keyed strings if a string is missed often
  const LANGS = { en: 'English', vi: 'Tiếng Việt', ar: 'العربية', hi: 'हिन्दी', zh: '中文' };
  const FLAG_EMOJI = { en: '🇬🇧', vi: '🇻🇳', ar: '🇸🇦', hi: '🇮🇳', zh: '🇨🇳' };   // shortcut: Windows shows emoji flags as letters (GB, VN); draw SVG flags in a custom menu if that matters
  const LANG = (() => { let l = ''; try { l = localStorage.getItem('camday.lang') || ''; } catch (e) { } return LANGS[l] ? l : 'en'; })();   // English unless the visitor picked another language (the browser language is not used)
  let DICT = null, PATS = [], trBusy = false; const TRC = new Map();
  const SKIP = '.qp, .opt, .opts, .why, .stepwhy, .notes, .reader, .tmsg, [data-notr], script, style, svg, textarea, input, code, .katex';
  function trText(raw) {
    if (TRC.has(raw)) return TRC.get(raw);
    let v = DICT.t[raw] || null;
    if (!v) for (const [re, tr] of PATS) { const m = re.exec(raw); if (m) { let i = 0; v = tr.replace(/\{(\d?)\}/g, (_, k) => m[(k === '' ? i++ : +k) + 1] || ''); break; } }
    TRC.set(raw, v); return v;
  }
  const TR = t => (DICT && trText(t)) || t;
  function trDom() {
    trBusy = false; if (!DICT || /^(admin|staff|teacher)/.test(location.hash.slice(1))) return;
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) { const p = n.parentElement; const raw = n.nodeValue.trim(); if (!raw || raw.length < 2 || !/[A-Za-z]/.test(raw) || !p || p.closest(SKIP)) continue;
      const v = trText(raw.replace(/\s+/g, ' ')); if (v) { n.nodeValue = n.nodeValue.replace(raw, v); p.dir = 'auto'; } }
    document.querySelectorAll('[placeholder], [aria-label], [title]').forEach(e => ['placeholder', 'aria-label', 'title'].forEach(at => { const o = e.getAttribute(at); const v = o && /[A-Za-z]/.test(o) && trText(o); if (v) e.setAttribute(at, v); }));
  }
  async function loadLang() {
    if (LANG === 'en') return;
    try { DICT = await (await fetch(`i18n/${LANG}.json`)).json(); document.documentElement.lang = LANG;
      PATS = (DICT.p || []).map(([k, v]) => [new RegExp('^' + k.split(/(\{t?\})/).map(x => x === '{}' ? '(\\d[\\d.,–-]*)' : x === '{t}' ? '(.+?)' : x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('') + '$'), v]);
      new MutationObserver(() => { if (!trBusy) { trBusy = true; requestAnimationFrame(trDom); } }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['placeholder', 'aria-label', 'title'] }); } catch (e) { DICT = null; }
  }
  const langPick = () => { const sel = el('select', { id: 'langPick', 'aria-label': 'Language', onchange: () => { try { localStorage.setItem('camday.lang', sel.value); } catch (e) { } location.reload(); } },
    ...Object.entries(LANGS).map(([k, v]) => el('option', { value: k, lang: k }, `${FLAG_EMOJI[k]} ${v}`))); sel.value = LANG;
    return el('label', { class: 'langpill' }, sel); };
  /* light / dark switch (new design only): the choice is remembered on this device */
  function modeBtn() {
    const T = window.AtomicTheme; if (!T || T.name !== 'oak') return '';
    const b = el('button', { class: 'modebtn', type: 'button', id: 'modeBtn' });
    const draw = () => { const d = T.mode === 'dark'; b.replaceChildren(AtomicIcons.ic(d ? 'sun' : 'moon', { plain: true, size: 20 })); b.title = d ? 'Switch to light mode' : 'Switch to dark mode'; b.setAttribute('aria-label', b.title); b.setAttribute('aria-pressed', String(d)); };
    b.onclick = () => { T.setMode(T.mode === 'dark' ? 'light' : 'dark'); draw(); };
    draw(); return b;
  }
  // the same switch as a row in the phone menu (the header has no room for it there)
  function navMode() {
    const T = window.AtomicTheme; if (!T || T.name !== 'oak') return null;
    const b = el('button', { class: 'navmode', type: 'button' });
    const draw = () => { const d = T.mode === 'dark'; b.replaceChildren(AtomicIcons.ic(d ? 'sun' : 'moon'), d ? 'Light mode' : 'Dark mode'); };
    b.onclick = () => { T.setMode(T.mode === 'dark' ? 'light' : 'dark'); draw(); };
    draw(); return b;
  }
  // A4 worksheets and certificates shrink to fit a phone screen (printing still uses the real size)
  const fitA4 = () => document.documentElement.style.setProperty('--a4z', String(Math.min(1, (document.documentElement.clientWidth - 24) / 794).toFixed(3)));
  fitA4(); addEventListener('resize', fitA4);
  /* XP guide: where the learner is, how XP is earned and what levels are for */
  function xpGuide() {
    const li = Core.levelInfo(), left = li.to - li.xp, FL = TestRules.FINAL_LEVEL;
    const row = (xp, what, note) => el('div', { class: 'xpg-row' }, el('b', {}, xp), el('span', {}, what, note ? el('small', {}, note) : null));
    const ladder = [li.level + 1, li.level + 2, li.level + 3].filter(L => L <= Math.max(FL, li.level + 1)).map(L => el('span', { class: 'xpg-step' + (L === FL ? ' goal' : '') }, el('b', {}, 'Level ' + L), el('small', {}, TestRules.xpForLevel(L).toLocaleString('en-GB') + ' XP')));
    modal('How XP and levels work', el('div', { class: 'xpg', id: 'xpGuide' },
      el('div', { class: 'xpg-now' }, el('span', { class: 'lvx-badge big', 'aria-hidden': 'true' }, el('i', {}, String(li.level))),
        el('span', { class: 'xpg-nowtxt' }, el('b', {}, `Level ${li.level} · ${li.xp.toLocaleString('en-GB')} XP`),
          el('span', { class: 'lvbar wide' }, el('i', { style: `width:${li.pct}%` })),
          el('small', {}, `${li.pct}% of the way to level ${li.level + 1} · ${left.toLocaleString('en-GB')} XP to go`))),
      el('h4', {}, 'How to earn XP'),
      row('+20', 'Watch a lesson video to the end'),
      row('+10', 'Answer a pause question right first time', '+5 if you need another try'),
      row('+12', 'Get a practice question right first time', '+7 on the second try, +2 for finishing it after that'),
      row('+5', 'Print a worksheet'),
      row('+100', 'Pass a Unit Test'),
      el('p', { class: 'muted', style: 'margin:6px 0 0' }, 'Each question earns XP once. Question Bank practice counts too, unless you have already done that question. Review gives no XP: a question done again, or a new one in a lesson you have finished.'),
      el('h4', {}, 'What levels are for'),
      el('p', { style: 'margin:0' }, 'Levels show how much you have practised. Each one needs a little more XP than the one before. They lock nothing: Progress Check papers are open from the first day.'),
      el('div', { class: 'xpg-ladder' }, ...ladder)),
      [{ t: 'See my progress', on: () => { go('profile'); } }, { t: 'Got it', cls: 'primary' }]);
  }
  let lastXp = null; // kept for older callers
  function toast(t) { const n = document.querySelectorAll('.toast').length; const x = el('div', { class: 'toast', role: 'status', style: `--n:${n}` }, t); document.body.append(x); setTimeout(() => x.remove(), 2700); }
  function xpTick() { }
  let xpAcc = 0, xpT = null;
  window.addEventListener('atomic:xp', e => {
    const d = e.detail; xpAcc += d.gain; clearTimeout(xpT);
    xpT = setTimeout(() => { if (xpAcc > 0) { const t = el('div', { class: 'xptoast', role: 'status' }, `+${xpAcc} XP`); document.body.append(t); setTimeout(() => t.remove(), 1600); } xpAcc = 0;
      const p = document.getElementById('levelPill'); if (p) { const li = Core.levelInfo(); p.querySelector('b').textContent = 'Level ' + li.level; p.querySelector('.lvx-badge i').textContent = li.level; p.querySelector('.lvx-pct').textContent = li.pct + '%'; p.querySelector('.lvbar i').style.width = li.pct + '%'; } }, 500);
    if (d.levelUp) setTimeout(() => { confetti(); const t = el('div', { class: 'lvtoast', role: 'status' }, el('b', {}, `⭐ Level ${d.level}!`), el('span', {}, 'Keep going!')); document.body.append(t); setTimeout(() => t.remove(), 4200); }, 600);
  });
  function initialChip(size) { const a = myAvatar(); if (a) return el('span', { class: 'ini avimg', style: `width:${size}px;height:${size}px`, html: a }); return el('span', { class: 'ini', style: `width:${size}px;height:${size}px;font-size:${Math.round(size * .42)}px` }, ((st && st.alias) || '?').slice(0, 1).toUpperCase()); }
  const isGuest = () => !!Core.S.guest;
  function startGuest(n) { n = typeof n === 'number' ? n : 3; Core.setGuestSec(n + '.1'); if (!Core.S.me && !Core.cur()) toast('Welcome! You are previewing as a guest.'); go(`v-${n}-1`); }
  function guestWall(title) {
    return el('section', { class: 'card lockcard', id: 'guestWall' }, el('h2', {}, '✨ ' + title), el('p', {}, 'This preview opens one lesson and its practice. Create an account and choose a plan to open every lesson, the Unit Tests and the exam papers.'),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn gold', href: '#signup' }, 'Sign up free'), el('a', { class: 'btn ghost', href: '#signin' }, 'I already have an account')));
  }
  function burst(host) {
    const b = el('div', { class: 'burst', 'aria-hidden': 'true' }); const cols = ['#F3BF69', '#0149AF', '#1E8E4E', '#2F6FD6', '#8DB3EC'];
    for (let i = 0; i < 16; i++) { const w = el('span', { style: `transform:rotate(${i * 22.5}deg)` }); w.append(el('i', { style: `background:${cols[i % 5]};left:${(i % 3) * 14}px;animation-delay:${(i % 4) * .04}s` })); b.append(w); }
    host.append(b); setTimeout(() => b.remove(), 1100);
  }
  function confetti() { const c = el('div', { class: 'confetti', 'aria-hidden': 'true' }); const cols = ['#F3BF69', '#0149AF', '#1E8E4E', '#F08A4B', '#8E6CC9']; for (let i = 0; i < 60; i++) c.append(el('i', { style: `left:${Math.random() * 100}%;background:${cols[i % 5]};animation-delay:${Math.random() * .8}s` })); document.body.append(c); setTimeout(() => c.remove(), 3800); }
  const onCheck = (card, q, rec) => (g) => { if (g.ok) burst(card); else { card.classList.remove('shake'); void card.offsetWidth; card.classList.add('shake'); } setTimeout(xpTick, 50);
    setTimeout(() => { const f = card.querySelector('.fb'); if (f) f.scrollIntoView({ block: 'nearest' }); }, 80);   // on a phone the words after a check lay under the bar with Back and Next (WORDS-HIDDEN-01)
    if (!g.ok && q && rec && rec.tries >= 2) tutorNudge(q);
    if (q && st) Backend.track('answer', { learner: st.id, unit: Core.UNIT, q: q.id, ok: !!g.ok, try: (rec && rec.tries) || 1 }); };

  // wrong twice on a practice question: Tutor Camday offers a hint (only where the Tutor is open to this learner), once per question
  function tutorNudge(q) {
    const dock = document.getElementById('tutorDock'), seen = UI.nudged = UI.nudged || {};
    if (!dock || !UI.tutorAsk || seen[q.id] || document.getElementById('tutorPanel') && !document.getElementById('tutorPanel').hidden) return;
    seen[q.id] = 1; dock.querySelectorAll('.tdnudge').forEach(x => x.remove());
    const txt = String(q.prompt || '').replace(/\s+/g, ' ').trim().slice(0, 220);
    const n = el('div', { class: 'tdnudge', role: 'status' }, el('b', {}, 'Stuck on this one?'), el('span', {}, 'Tutor Camday can give you a hint – not the answer.'),
      el('div', { class: 'btnrow' }, el('button', { type: 'button', class: 'btn small primary', id: 'nudgeAsk', onclick: () => UI.tutorAsk(`I'm stuck on this question: "${txt}". What I tried: `) }, 'Ask for a hint'),
        el('button', { type: 'button', class: 'btn small ghost', onclick: () => n.remove() }, 'No thanks')));
    dock.insertBefore(n, dock.lastChild); setTimeout(() => n.remove(), 15000);
  }

  /* ---------- shell ---------- */
  // The menu, the level and the buttons share one line, and its length changes with the language, the font and the login. When it is too long, the level goes first; if that is not enough, the menu moves behind the ☰ button
  function fitTop() {
    const end = document.querySelector('.topright'), c = document.body.classList; if (!end) return;
    for (const k of ['', 'top-1', 'top-2']) { c.remove('top-1', 'top-2'); if (k) c.add(k); if (end.getBoundingClientRect().right <= document.documentElement.clientWidth) break; }
  }
  addEventListener('resize', fitTop); if (document.fonts) document.fonts.addEventListener('loadingdone', fitTop);
  function navLink(href, label, on) { return el('a', { href: '#' + href, class: on ? 'on' : '', 'aria-current': on ? 'page' : null }, label); }
  function shell(opts) {
    const r = location.hash.slice(1) || 'home'; const app = document.getElementById('app'); app.innerHTML = '';
    const me = Core.S.me;
    const area = r.startsWith('v-') || r.startsWith('rd-') || r.startsWith('vw-') || r.startsWith('sp-') || r.startsWith('ex-') || r.startsWith('gr-') || r.startsWith('ws-') || r.startsWith('lab-') || /^u-\d+$/.test(r) || /^stage-\d+$/.test(r) || /^checkout-\d+$/.test(r) || r === 'map' || r === 'xp' || r === 'level' ? 'course' : r === 'bank' || r === 'topic' || r === 'drill' ? 'bank' : r === 'test' || r === 'tests' || r === 'result' || r === 'remedial' || r === 'final' || /^f(x|res)-\d+$/.test(r) ? 'test' : r === 'profile' || r === 'cert' ? 'profile' : r === 'board' ? 'board' : r === 'home' ? 'home' : r === 'challenge' || /^ch[lxpr]-/.test(r) ? 'challenge' : r === 'games' || /^game-/.test(r) ? 'games' : r;
    const right = el('span', { class: 'topright' });
    let nav;
    if (st) {
      const sk = Core.streak(st);
      const s = el('a', { class: 'pill streak', href: isGuest() ? '#home' : '#profile', title: `${sk}-day streak`, 'aria-label': `${sk}-day streak` }); s.innerHTML = FLAME; s.append(String(sk));
      document.body.classList.toggle('plain', Core.STAGE >= 27 && Core.STAGE <= 29);   // ESL 7–9: a plain Secondary course, no XP, levels or rewards
      const li = Core.levelInfo();
      const lv = el('button', { class: 'lvx', type: 'button', id: 'levelPill', title: 'How XP and levels work', 'aria-label': `Level ${li.level}, ${li.pct}% of the way to level ${li.level + 1}. How XP works`, onclick: xpGuide },
        el('span', { class: 'lvx-badge', 'aria-hidden': 'true' }, el('i', {}, String(li.level))),
        el('span', { class: 'lvx-mid' }, el('b', {}, 'Level ' + li.level), el('span', { class: 'lvbar' }, el('i', { style: `width:${li.pct}%` }))),
        el('span', { class: 'lvx-pct' }, li.pct + '%'));
      right.append(modeBtn());
      if (isGuest()) right.append(s, lv, el('a', { class: 'btn small ghost', href: '#signin', id: 'signInLink' }, 'Log in'), el('a', { class: 'btn small gold', href: '#signup', id: 'signUpLink' }, 'Sign up free'));
      else {
        const menu = el('div', { class: 'usermenu', hidden: true, id: 'userMenu' }, el('b', {}, st.name), el('a', { href: '#profile' }, 'My progress'), el('a', { href: '#settings', id: 'settingsLink' }, 'Settings'),
          ['marker', 'admin'].includes(me.profile.role) ? el('a', { href: '#staff' }, 'Staff') : null,
          me.profile.role === 'admin' ? el('a', { href: '#admin', id: 'adminLink' }, 'Admin console') : null,
          Core.S.org ? el('a', { href: '#school', id: 'schoolLink' }, 'My school') : null,
          el('button', { type: 'button', id: 'signOut', onclick: async () => { Core.flush(); await Backend.signOut(); await Core.boot(C); st = null; go('welcome'); } }, 'Sign out'));
        const av = el('button', { class: 'namechip', type: 'button', id: 'whoBtn', 'aria-label': 'Account menu', 'aria-haspopup': 'true', onclick: ev => { ev.stopPropagation(); menu.hidden = !menu.hidden; } }, initialChip(34), el('span', {}, st.alias));
        right.append(s, lv, bell(), el('span', { class: 'userwrap' }, av, menu));
      }
      nav = [navLink('home', 'Dashboard', area === 'home'), navLink(window.Islands && Islands.world(Core.STAGE) ? 'stage-' + Core.STAGE : 'u-' + Core.UNO, 'Course', area === 'course'), navLink('bank', 'Question Bank', area === 'bank'), navLink('tests', 'Tests & exams', area === 'test'), navLink('pc-' + Core.STAGE, 'Progress Check', /^pc(-\d+)?$|^pc(x|r|d|ms)-/.test(r)), LEADERBOARD ? navLink('board', 'Leaderboard', area === 'board') : null].filter(Boolean);
      if (Core.IS_PRIMARY) { nav.splice(2, 0, navLink('words', '📒 My words', area === 'words')); nav[3].textContent = 'Questions'; nav[4].textContent = 'Tests'; }
    } else if (me) {
      right.append(modeBtn(), bell(), el('button', { class: 'btn small', type: 'button', id: 'signOut', onclick: async () => { await Backend.signOut(); await Core.boot(C); go('welcome'); } }, 'Sign out'));
      nav = [navLink('home', 'Home', area === 'home'), navLink('help', 'Help', area === 'help')];
      if (Core.S.org) nav.unshift(navLink('school', 'My school', area === 'school'));
      if (['marker', 'admin'].includes(me.profile.role)) nav.push(navLink('staff', 'Staff', area === 'staff'));
      if (me.profile.role === 'admin') nav.push(navLink('admin', 'Admin', area === 'admin'));
    } else {
      right.append(modeBtn(), el('a', { class: 'btn small ghost', href: '#signin', id: 'signInLink' }, 'Log in'), el('a', { class: 'btn small gold', href: '#signup', id: 'signUpLink' }, 'Sign up free'));
      nav = [navLink('home', 'Home', area === 'home'), navLink('pricing', Core.BILLING_OFF && !BANK() ? 'Free test' : 'Prices', area === 'pricing'), navLink('help', 'Help', area === 'help'), navLink('verify', 'Verify a certificate', area === 'verify')];
    }
    if (st || !me) nav.splice(1, 0, stagesMenu());
    if (!st && !me || st && isGuest()) nav.push(el('a', { class: 'navlogin', href: '#signin' }, 'Log in'));
    nav.push(navMode());
    const header = el('header', { class: 'top' + (st && isGuest() || !st && !me ? ' guest' : '') }, el('div', { class: 'top-in' },
      el('button', { class: 'menu-btn', type: 'button', 'aria-label': 'Menu', onclick: () => document.body.classList.toggle('menu-open') }, '☰'),
      el('a', { href: me && !isGuest() ? '#home' : '#welcome', class: 'brand' }, el('picture', {}, el('source', { media: '(max-width: 480px)', srcset: 'camday_icon.svg' }), el('img', { src: 'camday_logo.svg', width: 162, height: 38, alt: 'Camday — home' }))),   // phones: the square icon (Safari squashes a cropped logo)   // signed out: the logo opens the introduction, not the dashboard
      el('nav', { class: 'mainnav', 'aria-label': 'Main' }, ...nav), right));
    const ENV = (window.ATOMIC_CONFIG || {}).env;
    const demoBar = Backend.mode === 'demo' ? el('div', { class: 'demobar', role: 'note' }, 'Preview mode: accounts, payments and marking are simulated and stored only in this browser.')
      : ENV === 'test' ? el('div', { class: 'demobar test', role: 'note', id: 'envBar' }, 'TEST environment – for trying the course only. Data may be reset at any time.') : null;
    const sub = el('div', { id: 'sub' });
    const side = el('aside', { class: 'toc', 'aria-label': 'Course contents' }); if (st && opts.toc) side.append(tocBtn('✕ Close'), toc());   // on a phone the list covers the page and its own button
    const main = el('div', { class: 'content', id: 'main', tabindex: '-1' });
    const wrap = el('div', { class: 'wrap' + (opts.toc && st ? '' : ' nosidebar'), id: 'wrap' }, el('div', { class: 'layout' }, side, main));
    // the legal company line, from the site settings (only the parts that are set)
    // DMCA.com protection badge: the link to our certificate is what DMCA.com checks (refurl = this page); drawn here because the site CSP blocks DMCA's script and CSS
    const dmcaBadge = () => el('a', { class: 'dmca', id: 'DMCA-badge', href: `https://www.dmca.com/Protection/Status.aspx?ID=cd6210fe-d3a0-428c-867e-281a0a6e3569&refurl=${encodeURIComponent(location.origin + location.pathname)}`, title: 'DMCA.com Protection Status', target: '_blank', rel: 'noopener' }, el('b', {}, 'DMCA'), el('span', {}, 'PROTECTED'));
    const companyLine = () => { const c = (window.ATOMIC_CONFIG || {}).company || {}; return [c.name && el('span', { class: 'fco' }, el('b', {}, c.name)), c.taxId && el('span', { class: 'fco' }, 'Tax code: ', c.taxId), c.address && el('span', { class: 'fco' }, 'Address: ', c.address), c.phone && el('span', { class: 'fco' }, 'Hotline: ', el('a', { href: 'tel:' + c.phone.replace(/\s/g, '') }, c.phone)), c.email && el('span', { class: 'fco' }, 'Email: ', el('a', { href: 'mailto:' + c.email }, c.email))].filter(Boolean); };
    const fcol = (h, links) => el('nav', { class: 'fcol', 'aria-label': h }, el('h3', {}, h), el('ul', {}, ...links.map(([l, href]) => el('li', {}, el('a', { href }, l)))));
    const foot = el('footer', { class: 'foot' }, el('div', { class: 'in' },
      el('div', { class: 'fcols footnav' },
        fcol('Learners', [['All courses', '#courses'], [Core.BILLING_OFF && !BANK() ? 'Free test' : 'Prices', '#pricing'], ['Verify a certificate', '#verify'], [me ? 'My progress' : 'Log in', me ? '#profile' : '#signin']]),
        fcol('Products', [['Camday learning platform', '#courses'], ['Tutor Camday (AI)', '#plans'], ['Camday for schools', '#schools'], ['Experiments & simulations', 'sim/']]),
        fcol('Camday', [['Home', '#home'], ['News & roadmap', '#news'], ['Help & contact', '#help'], ['Contact', '#contact']]),
        fcol('Legal', [['Terms & conditions', '#terms'], ['Prices & payment', '#payment'], ['Refund & after-sales policy', '#refund'], ['Privacy policy', '#privacy'], ['Privacy for learners', '#privacy-kids'], ['Cookie policy', '#cookies']]),
        el('div', { class: 'fbrand' }, el('img', { src: 'camday_logo.svg', alt: 'Camday — Daily practice for Cambridge learners' }), el('span', { class: 'tag2' }, 'Daily practice for Cambridge learners'), langPick(), dmcaBadge())),
      el('div', { class: 'fbase' },
        el('p', { class: 'fcopy' }, el('b', {}, `© Atomic Education ${new Date().getFullYear()}`), el('br'), 'Written by the Camday teaching team · Camday is made by Atomic Education', ...companyLine()))));
    app.append(...[demoBar, header, sub, wrap, foot].filter(Boolean));
    requestAnimationFrame(() => requestAnimationFrame(fitTop));   // after the translation, which runs on the first frame
    lastXp = null;
  }
  function bell() {
    const n = (Core.S.notes || []).filter(x => !x.read_at).length;
    const b = el('button', { class: 'bell', type: 'button', id: 'bellBtn', 'aria-label': `Notifications${n ? `, ${n} unread` : ''}`, onclick: () => openNotes() }, '🔔', n ? el('span', { class: 'dot' }, String(n)) : null);
    return b;
  }
  async function openNotes() {
    const list = await Backend.notifications(); Core.S.notes = list;
    modal('Notifications', list.length ? el('ul', { class: 'notes' }, ...list.map(x => el('li', { class: x.read_at ? '' : 'unread' }, el('b', {}, x.title), x.body ? el('span', {}, x.body) : null, el('small', { class: 'muted' }, new Date(x.created_at).toLocaleString('en-GB'))))) : el('p', { class: 'muted' }, 'Nothing new.'),
      [{ t: 'Close', cls: 'primary', on: async () => { await Backend.markNotificationsRead(); Core.S.notes.forEach(x => x.read_at = x.read_at || 1); const d = document.querySelector('#bellBtn .dot'); if (d) d.remove(); } }]);
  }
  // a tap beside an open menu closes it; pointerdown, because an iPhone sends no click from an empty place (IOS-MENU-01)
  document.addEventListener('pointerdown', e => document.querySelectorAll('.usermenu:not([hidden]),.stmenu:not([hidden])').forEach(m => { if (m.parentElement.contains(e.target)) return; m.hidden = true; const b = m.parentElement.querySelector('[aria-expanded]'); if (b) b.setAttribute('aria-expanded', 'false'); }));
  function tocBtn(label = '☰ Course contents') { return el('button', { class: 'btn small ghost tocbtn', type: 'button', onclick: () => document.body.classList.toggle('toc-open') }, label); }
  // sidebar: every unit can be opened in place to show all its sections (no need to go back to the course page)
  const hrs = sec => { const m = Math.ceil(sec / 60); return m < 60 ? `${m} min` : `${Math.floor(m / 60)} h${m % 60 ? ' ' + (m % 60) + ' min' : ''}`; };
  const estH = min => `${Math.ceil(min / 60)} h`;   // estimates are always rounded up to whole hours
  function unitSecNav(n, content, state, route) {
    const here = n === Core.UNO; const ss = here ? st : Object.assign({ video: {}, items: {}, ws: [] }, JSON.parse(JSON.stringify(state || {})));
    const sn = el('div', { class: 'secnav' });
    content.sections.forEach(s => {
      const lock = here ? Core.secLock(st, s) : Core.seqLock(content, ss, s, Core.unitId(n)), done = Core.secDone(ss, s), vd = Core.videoDone(ss, s), rl = Core.reqLeft(ss, s).length;
      sn.append(el('div', { class: 'sh' + (lock ? ' locked' : '') }, lock ? '🔒 ' : done ? '✓ ' : '', `${s.id} ${s.title}`));
      const link = (r, label, ok) => el('a', { href: '#' + r, class: route === r ? 'on' : '' }, el('span', { class: 'st' + (ok ? ' ok' : '') }, ok ? '✓' : ''), label);
      if (lock && lock.paywall) sn.append(el('div', { class: 'why' }, lock.reason));
      else if (lock) sn.append(el('div', { class: 'why' }, lock.reason), Core.TAP ? '' : link('ws-' + R(s.id), 'Worksheet', (ss.ws || []).includes(s.id)));
      else sn.append(...[link('v-' + R(s.id), Core.isRead(s) ? 'Read' : 'Watch', vd), link('ex-' + R(s.id), 'Practice', rl === 0), (g => g ? link('gr-' + R(s.id), `Grammar · ${g.name}`, g.qs.every(q => ((ss.items || {})[q.id] || {}).done)) : null)(gramOf(s)), s.lab ? link('lab-' + R(s.id), '🧪 Experiment', !!((ss.labs || {})[s.id] || {}).v && !!(((ss.labs || {})[s.id] || {}).v || {}).done) : null, secGameWords(s).length ? link('gm-' + R(s.id), '🎮 Word games', !!((ss.games || {})[s.id])) : null, Core.TAP ? null : link('ws-' + R(s.id), 'Worksheet', (ss.ws || []).includes(s.id))].filter(Boolean));   // no worksheets in ESL Stage 1
    });
    const passed = !!(st.results || {})[Core.unitId(n)], xp = window.CamExp && CamExp.get(Core.unitId(n));
    if (xp) sn.append(el('a', { href: here ? '#xp' : '#u-' + n, class: route === 'xp' && here ? 'on' : '', onclick: here ? null : e => { e.preventDefault(); Core.switchUnit(n).then(() => go('xp')); } }, el('span', { class: 'st' + ((ss.exp || {}).done ? ' ok' : '') }, (ss.exp || {}).done ? '✓' : '🧪'), 'Unit experiment'));
    sn.append(el('a', { href: here ? '#test' : '#u-' + n, class: route === 'test' && here ? 'on' : '', onclick: here ? null : e => { e.preventDefault(); Core.switchUnit(n).then(() => go('test')); } }, el('span', { class: 'st' + (passed ? ' ok' : '') }, passed ? '✓' : '★'), `Unit Test ${n} · 45 min`));
    if (content.unit && content.unit.eou) sn.append(el('a', { href: here ? '#eou' : '#u-' + n, class: (route === 'eou' || route === 'eouk') && here ? 'on' : '', onclick: here ? null : e => { e.preventDefault(); Core.switchUnit(n).then(() => go('eou')); } }, el('span', { class: 'st' }, '🖨'), `End of Unit Test ${n} · paper`));
    sn.append(el('a', { href: here ? '#map' : '#u-' + n, onclick: here ? null : e => { e.preventDefault(); Core.switchUnit(n).then(() => go('map')); } }, el('span', { class: 'st' }, '◎'), 'Concept map'));
    return sn;
  }
  // sidebar: a search box, the current course, and only the unit being studied (other units are picked from "Change unit")
  function tocSearch() {
    const box = el('div', { class: 'card tsearch' });
    const inp = el('input', { type: 'search', id: 'tocSearch', placeholder: 'Search lessons, units, words…', autocomplete: 'off', 'aria-label': 'Search this course' });
    const out = el('div', { class: 'tsres', role: 'listbox' });
    const norm = t => String(t || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
    const items = () => {
      const L = [];
      Core.INDEX.units.forEach(u => { if (Core.unitStatus(st, u.n) === 'soon') return;
        L.push({ k: 'unit', t: `${u.n}. ${u.t}`, sub: 'Unit', n: u.n, to: 'u-' + u.n });
        (u.sections || []).forEach(x => L.push({ k: 'lesson', t: `${x.id} ${x.t}`, sub: `Unit ${u.n} · ${u.t}`, n: u.n, to: 'v-' + R(x.id) })); });
      if (C) C.sections.forEach(x => (x.vocab || []).forEach(v => L.push({ k: 'word', t: `${v.emoji || '🔤'} ${v.w}`, sub: `Word · ${x.id} ${x.title}`, n: Core.UNO, to: 'v-' + R(x.id) })));
      return L;
    };
    const open = it => { inp.value = ''; out.innerHTML = ''; document.body.classList.remove('toc-open');
      if (it.n === Core.UNO) go(it.to); else Core.switchUnit(it.n).then(() => go(it.to)).catch(() => toast('Could not open that unit.')); };
    inp.addEventListener('input', () => {
      out.innerHTML = ''; const q = norm(inp.value.trim()); if (q.length < 2) return;
      const hits = items().filter(it => norm(it.t + ' ' + it.sub).includes(q)).slice(0, 8);
      if (!hits.length) { out.append(el('p', { class: 'muted tsnone' }, 'Nothing found. Try another word.')); return; }
      hits.forEach(it => out.append(el('button', { type: 'button', class: 'tsit', role: 'option', onclick: () => open(it) }, el('span', { class: 'tsk' }, { unit: '📘', lesson: '▶', word: '🔤' }[it.k]), el('span', {}, el('b', {}, it.t), el('small', {}, it.sub)))));
    });
    inp.addEventListener('keydown', e => { if (e.key === 'Enter') { const b = out.querySelector('.tsit'); if (b) b.click(); } if (e.key === 'Escape') { inp.value = ''; out.innerHTML = ''; } });
    box.append(inp, out); return box;
  }
  function toc() {
    const route = location.hash.slice(1); const wrap = el('div', { style: 'display:flex;flex-direction:column;gap:12px' });
    wrap.append(tocSearch());
    // the current course, with a small menu to change it
    const g0 = Core.STAGE; const cmenu = el('div', { class: 'tmenu', hidden: true });
    // Only the learner's own courses: same subject first, at most 3 shown until "Show all".
    // The next stage is suggested only when the current course is finished.
    const subj = g => (g >= 20 ? 2 : g >= 10 ? 1 : 0);
    const cname = g => el('span', {}, el('b', { class: 'cam' }, 'Cambridge'), ' ' + (g >= 20 ? '🗣 ESL Stage ' + (g - 20) : g >= 10 ? '📐 Maths Stage ' + (g - 10) : 'Stage ' + g));
    const mine = Core.STAGES.filter(g => g !== g0 && !Core.stageLocked(g) && Core.enrolled(g))
      .sort((a, b) => (subj(a) !== subj(g0)) - (subj(b) !== subj(g0)) || Math.abs(a - g0) - Math.abs(b - g0));
    const myItem = g => el('a', { class: 'it', href: '#stage-' + g, onclick: ev => { ev.preventDefault(); pickStage(g, ev.currentTarget); } }, cname(g), el('small', { class: 'sl' }, stagePct(g) + '%'));
    // the next stage: suggested only when 70 % of this stage's practice and Unit Tests are done (one stage per learner)
    const upnext = el('div', { class: 'tupnext' }); cmenu.append(upnext);
    if (st && !isGuest() && Core.myCourses().length) {
      const lv = Core.learnerStage(), nxt = Core.levelOf(g0) + 1 + (g0 - Core.levelOf(g0));
      Core.levelProgress(lv).then(p => { if (!p.ready || !Core.STAGES.includes(nxt) || Core.stageLocked(nxt) || Core.enrolled(nxt)) return;
        upnext.append(el('span', { class: 'h' }, `🎉 STAGE ${lv} ${p.practice}% DONE – UP NEXT`), el('a', { class: 'it tnext', href: '#checkout-' + nxt }, cname(nxt), el('small', { class: 'sl' }, 'Enrol →'))); }).catch(() => { });
      const add = Core.subjectKeys(lv).filter(k => !Core.enrolled(k) && !Core.stageLocked(k));
      if (add.length) cmenu.append(el('span', { class: 'h' }, `ADD A SUBJECT TO STAGE ${lv}`), ...add.map(k => el('a', { class: 'it tadd', href: '#checkout-' + k }, cname(k), el('small', { class: 'sl' }, 'Add →'))));
    }
    if (mine.length) {
      cmenu.append(el('span', { class: 'h' }, 'YOUR OTHER COURSES'));
      mine.slice(0, 3).forEach(g => cmenu.append(myItem(g)));
      if (mine.length > 3) {
        const more = el('div', { class: 'tmore', hidden: true }, ...mine.slice(3).map(myItem));
        const tog = el('button', { type: 'button', class: 'it tshowall', 'aria-expanded': 'false', onclick: () => { more.hidden = !more.hidden; tog.setAttribute('aria-expanded', String(!more.hidden)); tog.firstChild.textContent = more.hidden ? `Show all my courses (${mine.length})` : 'Show fewer'; } },
          el('span', {}, `Show all my courses (${mine.length})`));
        cmenu.append(tog, more);
      }
    }
    cmenu.append(el('a', { class: 'it tbrowse', href: '#courses' }, 'Browse all courses →'));
    const cbtn = el('button', { type: 'button', class: 'tcourse', id: 'tocCourse', 'aria-expanded': 'false', onclick: () => { cmenu.hidden = !cmenu.hidden; cbtn.setAttribute('aria-expanded', String(!cmenu.hidden)); } },
      el('span', {}, el('small', {}, 'YOUR COURSE'), el('b', {}, el('span', { class: 'cam' }, 'Cambridge'), ' ' + Core.stageLabel())), el('span', { class: 'tpct' }, stagePct(g0) + '%'), el('span', { class: 'chev', 'aria-hidden': 'true' }, '▾'));
    wrap.append(el('div', { class: 'card lvl tcoursebox' }, cbtn, cmenu));
    const JW = window.Islands && Islands.world(g0);   // the whole journey is always the first item of the course
    if (JW) wrap.append(el('a', { class: 'card tjourney', href: '#stage-' + g0, id: 'tocJourney' }, el('span', { class: 'tjic', html: `<svg viewBox="-50 -45 100 70" width="44" aria-hidden="true">${Islands.turtle(1, JW)}</svg>` }),
      el('span', {}, el('small', {}, 'THE WHOLE JOURNEY'), el('b', {}, JW.title.replace(/^\w+ Explorers: /, ''))), el('span', { class: 'arr' }, '→')));
    // the unit being studied
    const u = Core.INDEX.units.find(x => x.n === Core.UNO) || Core.INDEX.units[0];
    const umenu = el('div', { class: 'tmenu tunits', hidden: true }, el('span', { class: 'h' }, 'CHOOSE A UNIT'),
      ...Core.INDEX.units.map(x => { const us = Core.unitStatus(st, x.n);
        if (us === 'soon') return el('span', { class: 'it lockedit' }, unitIcon(x.n), el('span', {}, `${x.n}. ${x.t}`), el('small', { class: 'lkd' }, '🔒'));
        return el('button', { type: 'button', class: 'it' + (x.n === Core.UNO ? ' on' : ''), onclick: () => { umenu.hidden = true; if (x.n === Core.UNO) return; Core.switchUnit(x.n).then(() => go('u-' + x.n)).catch(() => toast('Could not open that unit.')); } },
          unitIcon(x.n), el('span', {}, `${x.n}. ${x.t}`), us === 'passed' ? el('small', { style: 'color:#1E8E4E;font-weight:800' }, '✓') : null); }));
    const ubox = el('div', { class: 'card tunit' },
      el('div', { class: 'tuhead' }, unitIcon(u.n), el('div', {}, el('small', {}, `UNIT ${u.n} OF ${Core.INDEX.units.length}`), el('b', {}, u.t)),
        el('button', { type: 'button', class: 'btn small', id: 'changeUnit', onclick: () => { umenu.hidden = !umenu.hidden; } }, 'Change unit ▾')),
      umenu, el('div', { class: 'unitmeta' }, el('a', { href: '#u-' + u.n }, 'Unit overview'), el('small', { class: 'muted' }, `≈ ${estH(u.est || 0)} · you ${hrs(Core.unitSeconds(u.n))}`)));
    if (C) ubox.append(unitSecNav(u.n, C, Core.S.states[Core.unitId(u.n)], route));
    wrap.append(ubox, el('div', { class: 'card tocfoot' }, el('a', { href: '#tests' }, '📝 Tests & exams'), el('a', { href: '#pc-' + Core.STAGE }, '🏁 End-of-year exams'), el('a', { href: '#checkpoint' }, '🏛 Checkpoint exam room'), el('a', { href: '#bank' }, '🗂 Question Bank'), el('a', { href: '#words' }, '📒 My word book'), el('a', { href: '#cert' }, '🎓 Certificate')));
    return wrap;
  }
  function refreshToc() { const t = document.querySelector('.toc'); if (t && st && t.childElementCount) { t.innerHTML = ''; t.append(toc()); } }
  function goNext(nx) { go(nx.route, nx.tab ? { tab: { ...UI.tab, [nx.route]: nx.tab }, idx: { ...UI.idx, [nx.route + nx.tab]: nx.idx } } : null); }
  /* where am I / what remains / next button (shown on every learning screen) */
  // dotted page header shared by every student page (the "Home 01" look)
  /* ---------- course switcher: Science Stages 7–9 and Mathematics Stage 9 ---------- */
  const STAGE_N = { 1: 6, 2: 6, 11: 8, 12: 8, 13: 17, 14: 18, 15: 18, 16: 17, 17: 16, 18: 16, 19: 15 };
  const stagePct = g => Math.round(Object.keys((st && st.results) || {}).filter(k => k.startsWith(`stage${g}-unit`)).length / (STAGE_N[g] || (g >= 20 ? 6 : g >= 10 ? 15 : g <= 6 ? 6 : 14)) * 100);
  const stageShort = g => (g >= 10 ? `Stage ${Core.stageNo(g)}` : `Stage ${g}`);
  function stageSoon(g) {
    const m = $main();
    pageHero(g >= 20 ? (g <= 26 ? 'CAMBRIDGE PRIMARY ESL' : 'CAMBRIDGE LOWER SECONDARY ESL') : g >= 10 ? (g <= 16 ? 'CAMBRIDGE PRIMARY MATHEMATICS' : 'CAMBRIDGE LOWER SECONDARY MATHEMATICS') : g <= 6 ? 'PRIMARY' : 'LOWER SECONDARY', `Cambridge ${Core.stageLabel(g)}`, 'This course is being reviewed by the Camday teaching team and is not open yet.');
    m.append(crumbs(`Cambridge ${Core.stageName(g)}`), el('section', { class: 'card lockcard', id: 'stageSoon' }, el('h2', {}, `🔒 Cambridge ${Core.stageLabel(g)} – coming soon`),
      el('p', {}, 'Lessons, practice, Unit Tests and Checkpoint papers for this course open here once the review is finished. Your Science courses stay open as usual.'),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn primary small', href: `#stage-${Core.STAGE}` }, `Back to Cambridge ${Core.stageLabel()}`, el('span', { class: 'arr' }, ' →')))));
  }
  async function pickStage(g, btn) {
    const r = location.hash.slice(1);
    if (g === Core.STAGE) { if (!/^stage-\d+$/.test(r)) go('stage-' + g); return; }
    if (Core.stageLocked(g)) { if (btn) { btn.classList.remove('shake'); void btn.offsetWidth; btn.classList.add('shake'); } toast(`Cambridge ${Core.stageLabel(g)} is coming soon.`); return; }
    if (!Core.enrolled(g)) { go('stage-' + g); return; }
    if (btn) btn.classList.add('busy');
    try { await Loading.overlay(`Opening Cambridge ${Core.stageLabel(g)}`, Core.switchStage(g)); C = Core.C; st = Core.cur(); toast(`Now studying Cambridge ${Core.stageLabel(g)}`); }
    catch (e) { if (btn) btn.classList.remove('busy'); toast(errText(e)); return; }
    if (/^stage-\d+$/.test(r)) go('stage-' + g); else if (TOC_ROUTES(r) && r !== 'map') go('u-' + Core.UNO); else render();
  }
  // top menu: every stage, with Science, Mathematics and ESL listed separately under it
  function stagesMenu() {
    const panel = el('div', { class: 'stmenu', id: 'stagesMenu', hidden: true, role: 'menu' });
    const ic = n => (window.CamEmoji && CamEmoji.el(n, 30) || { outerHTML: '' }).outerHTML;   // the subject's CamDay library drawing
    const SUB = [[0, 'Science', 'sci', ic('testtube')], [10, 'Mathematics', 'math', ic('calculator')], [20, 'English (ESL)', 'esl', ic('talkbubble')]];
    let sel = Core.levelOf ? Core.levelOf(Core.STAGE) : 7; if (!(sel >= 1 && sel <= 9)) sel = 7;
    const side = el('div', { class: 'stm-side', role: 'tablist', 'aria-label': 'Stage' }), pills = el('div', { class: 'stm-pills' }), head = el('div', { class: 'stm-head' });
    const pill = (n, [off, name, cls, svg]) => { const g = off + n;
      if (!Core.STAGES.includes(g)) return el('span', { class: 'stm-it stm-pill soon ' + cls, 'aria-disabled': 'true' }, el('i', { html: svg }), el('span', {}, el('b', {}, name), el('small', {}, 'Coming soon')));
      const lk = g !== Core.STAGE && Core.stageLocked(g), cur = st && g === Core.STAGE, mine = st && !isGuest() && Core.enrolled(g);
      return el('a', { class: 'stm-it stm-pill ' + cls + (cur ? ' on' : '') + (lk ? ' soon' : ''), href: '#stage-' + g, role: 'menuitem', 'data-stage': g,
        onclick: ev => { panel.hidden = true; if (mine && !lk) { ev.preventDefault(); pickStage(g); } } },
        el('i', { html: svg }), el('span', {}, el('b', {}, name), el('small', {}, lk ? 'Coming soon' : cur ? 'Studying now' : mine ? 'In your plan' : `Stage ${n}`))); };
    const draw = () => {
      side.querySelectorAll('.stm-tab').forEach(b => { const on = Number(b.dataset.n) === sel; b.classList.toggle('on', on); b.setAttribute('aria-selected', String(on)); });
      head.textContent = ''; head.append(el('span', { class: 'hl' }, sel <= 6 ? 'Cambridge Primary' : 'Cambridge Lower Secondary'), el('b', {}, `Stage ${sel}`));
      pills.textContent = ''; pills.append(...SUB.map(s => pill(sel, s))); };
    const tab = n => el('button', { type: 'button', class: 'stm-tab', role: 'tab', 'data-n': n, onclick: () => { sel = n; draw(); }, onmouseenter: () => { if (window.matchMedia('(hover:hover) and (min-width:901px)').matches) { sel = n; draw(); } } }, `Stage ${n}`, el('span', { 'aria-hidden': 'true' }, '›'));
    side.append(el('span', { class: 'stm-h' }, 'Primary'), ...[1, 2, 3, 4, 5, 6].map(tab), el('span', { class: 'stm-h' }, 'Lower Secondary'), ...[7, 8, 9].map(tab));
    panel.append(side, el('div', { class: 'stm-main' }, head, pills, el('a', { class: 'stm-all', href: '#courses', onclick: () => { panel.hidden = true; } }, 'See all courses  →')));
    draw();
    const b = el('button', { type: 'button', class: 'stm-btn', id: 'stagesBtn', 'aria-haspopup': 'true', 'aria-expanded': 'false',
      onclick: ev => { ev.stopPropagation(); panel.hidden = !panel.hidden; b.setAttribute('aria-expanded', String(!panel.hidden)); } }, 'Stages ▾');
    return el('span', { class: 'stm-wrap' }, b, panel);
  }
  // course switcher, one block per stage with each subject kept separate: Science, Mathematics (course key 10 + stage) and ESL
  const SUBJ = { sci: ['🔬', 'Science'], math: ['📐', 'Mathematics'], esl: ['🗣', 'ESL'] };
  function stageSwitcher() {
    const btn = (g, subj) => {
      const mine = g === Core.STAGE, lk = !mine && Core.stageLocked(g), en = mine || Core.enrolled(g), p = en ? stagePct(g) : 0, math = g >= 10 && g < 20, esl = g >= 20;
      const b = el('button', { type: 'button', class: 'sw' + (mine ? ' on' : '') + (lk ? ' locked' : en ? '' : ' enrol') + (math ? ' math' : '') + (esl ? ' esl' : ''), 'data-stage': g, 'aria-pressed': String(mine), 'aria-disabled': lk ? 'true' : null,
        title: lk ? 'Coming soon' : mine ? 'You are studying this course' : en ? 'Switch to this course' : 'Enrol to open', 'aria-label': `${SUBJ[subj][1]} ${stageShort(g)}`,
        onclick: () => pickStage(g, b) },
        el('span', { class: 'swn', 'aria-hidden': 'true' }, SUBJ[subj][0]), el('span', { class: 'swt' }, el('b', {}, SUBJ[subj][1]), el('small', {}, lk ? 'Coming soon' : !mine && !en ? 'Enrol to open' : mine ? 'Studying now' : `${p}% done`)),
        lk ? el('span', { class: 'swtag' }, '🔒') : en ? el('span', { class: 'swp', style: `--p:${p}`, 'data-p': p + '%', 'aria-hidden': 'true' }) : el('span', { class: 'swtag' }, 'Enrol'));
      return b;
    };
    // a subject that has no course for this stage yet: shown, but not a button
    const soon = subj => el('span', { class: 'swx', title: 'Not open yet' }, el('span', { class: 'swn', 'aria-hidden': 'true' }, SUBJ[subj][0]), el('span', { class: 'swt' }, el('b', {}, SUBJ[subj][1]), el('small', {}, 'Coming soon')));
    const block = n => el('div', { class: 'sg', 'data-stage-block': n }, el('small', {}, `Stage ${n}`), el('div', { class: 'sgrow' },
      Core.STAGES.includes(n) ? btn(n, 'sci') : soon('sci'), Core.STAGES.includes(10 + n) ? btn(10 + n, 'math') : soon('math'), Core.STAGES.includes(20 + n) ? btn(20 + n, 'esl') : soon('esl')));
    const level = (name, ns) => el('div', { class: 'swlevel' }, el('b', { class: 'swlh' }, name), el('div', { class: 'swlrow' }, ...ns.map(block)));
    // compact by default: only the stage being studied (its three subjects); "All stages" opens the full grid
    const cur = Core.stageNo(Core.STAGE);
    const nav = el('nav', { class: 'stsw bystage' + (UI.swOpen ? '' : ' compact'), id: 'stageSwitch', 'aria-label': 'Switch course' }, level('Lower Secondary', [7, 8, 9]), level('Primary', [1, 2, 3, 4, 5, 6]));
    nav.querySelectorAll('[data-stage-block]').forEach(b => { if (+b.getAttribute('data-stage-block') === cur) { b.classList.add('cur'); b.parentElement.parentElement.classList.add('cur'); } });
    const all = el('button', { type: 'button', class: 'btn small swall', id: 'swAll', 'aria-expanded': String(!!UI.swOpen), onclick: () => { UI.swOpen = !UI.swOpen; nav.classList.toggle('compact', !UI.swOpen); all.setAttribute('aria-expanded', String(UI.swOpen)); all.textContent = UI.swOpen ? 'Show less ▴' : 'All stages ▾'; } }, UI.swOpen ? 'Show less ▴' : 'All stages ▾');
    nav.append(all);
    return nav;
  }
  function pageHero(eyebrow, title, sub, side) {
    const w = document.getElementById('wrap'); w.classList.add('landing');
    w.before(el('section', { class: 'phero dots' }, el('div', { class: 'phero-in' }, el('div', { class: 'phero-txt' }, el('span', { class: 'eyebrow' }, eyebrow), el('h1', {}, title), sub ? el('p', {}, sub) : null), side ? el('div', { class: 'phero-side' }, ...[].concat(side)) : null)));
  }
  const statCard = (icon, big, small, href) => el(href ? 'a' : 'div', { class: 'card dstat', href: href || null }, icon, el('span', {}, el('b', {}, big), el('br'), el('small', {}, small)));
  const ringIcon = pct => el('span', { class: 'dring', style: `background:conic-gradient(var(--blue) 0 ${pct}%, #E3EBF5 0)` }, el('i', {}, pct + '%'));
  const flameIcon = () => el('span', { class: 'bob', html: AtomicIcons.html('flame', { filled: true, size: 34, color: '#E8590C' }) });
  function bar(where) {
    const left = []; let vids = 0, reqs = 0;
    C.sections.forEach(s => { if (!Core.videoDone(st, s)) vids++; reqs += Core.reqLeft(st, s).length; });
    if (vids) left.push(`${vids} ${C.sections[0] && C.sections[0].lesson ? 'lesson' : 'video'}${C.sections[0] && C.sections[0].lesson && vids > 1 ? 's' : ''}`); if (reqs) left.push(`${reqs} ${REQW()} question${reqs > 1 ? 's' : ''}`); if (!Core.passed(st)) left.push('Unit Test');
    const nx = Core.nextActivity(st);
    return el('div', { class: 'where' }, el('div', {}, el('small', {}, 'You are here'), el('b', {}, where)),
      el('div', {}, el('small', {}, `Still to do in Unit ${Core.UNO}`), el('b', {}, left.length ? left.join(' · ') : 'All done 🎉')),
      el('button', { class: 'btn gold small', type: 'button', id: 'nextBtn', onclick: () => goNext(nx) }, 'Next: ' + nx.label, el('span', { class: 'arr' }, ' →')));
  }
  function lockScreen(title, reason, items) {
    return el('section', { class: 'card lockcard' }, el('h2', {}, el('span', { class: 'lockicon' }, '🔒'), ' ' + title), el('p', {}, reason),
      el('ul', { class: 'misslist' }, ...items.map(m => { const buy = ['plans', 'signup'].includes(m.route);   // a plan is not a task to do
        return el('li', {}, el('span', {}, buy ? 'You need ' : 'You still need to do ', el('b', {}, m.what)), el('button', { class: 'btn small primary', type: 'button', onclick: () => goNext(m) }, !buy ? 'Go there' : m.route === 'plans' ? 'See the plans' : 'Sign up free', el('span', { class: 'arr' }, ' →'))); })));
  }
  function subbar(cls, ...kids) { const s = document.getElementById('sub'); s.className = 'subbar ' + (cls || ''); s.append(el('div', { class: 'subbar-in' }, ...kids)); }
  const secPct = s => { const n = s.req.length || 1; return ((Core.videoDone(st, s) ? 1 : 0) * 0.3 + (n - Math.min(n, Core.reqLeft(st, s).length)) / n * 0.7) * 100; };   // Core has 8–15 questions by stage
  const unitPct = () => { const p = C.sections.reduce((a, s) => a + secPct(s), 0) / C.sections.length; return Math.round(Core.passed(st) ? 100 : p * 0.9); };
  // Practice counts on every screen: PracticeLevels.progress (required = Core, the completion and unlock rule; the rest optional)
  const lp = s => PracticeLevels.progress(s, st.items), FOUR = () => PracticeLevels.applies(Core.STAGE), REQW = () => FOUR() ? 'required' : 'Core';
  const objT = o => ((C.objectives || {})[o] || {}).t || o;   // an objective in words: O1 … are codes for authors
  const objSecure = o => { const qs = C.sections.flatMap(s => s.req).filter(q => q.obj === o); return qs.length && qs.every(q => (st.items[q.id] || {}).ok); };

  /* ---------- home (dashboard) ---------- */
  function viewHome() {
    const m = $main();
    if (!st && Core.S.me && Core.S.org) { location.replace('#school'); return; }
    if (!st) { if (Core.S.me) { m.append(narrow(el('h1', {}, 'Welcome'), el('p', {}, 'This account has no learner profile.'), ['marker', 'admin'].includes(Core.S.me.profile.role) ? el('a', { class: 'btn primary', href: '#staff' }, 'Open Staff') : el('a', { class: 'btn', href: '#help' }, 'Contact us'))); return; } viewLanding(); return; }
    document.getElementById('wrap').classList.add('landing');
    if (!isGuest()) applyFreeze();   // before the streak is shown anywhere on the page
    Backend.announcements().then(list => { const mm = $main(); if (!mm) return; (list || []).filter(x => x.audience === 'all' || Number(x.audience) === Core.STAGE).slice(0, 3).reverse()
      .forEach(x => mm.prepend(el('div', { class: 'banner ' + (x.level === 'warn' ? 'adv' : 'info') + ' announce', role: 'status' }, el('b', {}, x.title + (x.body ? ' ' : '')), x.body || ''))); }).catch(() => { });
    // a bank transfer reported and not yet confirmed: tell the family it is being checked
    // and once it is confirmed, open the courses on this screen without signing in again (checked again every minute while waiting)
    const payCheck = () => { if (isGuest() || !st) return; const me = st.id; Backend.reports().then(async rs => { const mine = (rs || []).filter(x => x.kind === 'billing' && /^VietQR: /.test(x.message || '') && (x.learner_id || x.learnerId) === me);
      const keys = x => ((String(x.message).match(/^VietQR: CAMDAY \w+((?: \d{1,2})+)/) || [])[1] || '').trim().split(' ').map(Number).filter(Boolean);
      if (mine.some(x => x.status === 'fixed' && keys(x).some(g => !Core.enrolled(g)))) { await Core.refreshEnrolments(); toast('Khoá học đã được mở! / Your course is open.'); confetti(); return; }
      const r = mine.find(x => x.status === 'open' && keys(x).some(g => !Core.enrolled(g))), mm = $main();   // a report whose courses SePay already opened is not waiting if (!r || !mm || location.hash !== '#home') return;
      const age = Date.now() - Date.parse(r.created_at), sup = (window.ATOMIC_CONFIG || {}).supportEmail || 'support@camday.academy';
      if (age > 7 * 864e5) return;   // an old report with no money: say nothing any more
      if (!mm.querySelector('#payWait')) mm.prepend(age < 30 * 60e3
        ? el('div', { class: 'banner info', id: 'payWait', role: 'status' }, el('b', {}, 'Đang kiểm tra chuyển khoản. '), `Bạn đã báo chuyển khoản lúc ${new Date(r.created_at).toLocaleString('vi-VN')}. Khoá học sẽ tự mở khi tiền về (thường 1–2 phút). / We are checking your bank transfer.`)
        : el('div', { class: 'banner adv', id: 'payWait', 'data-missing': '', role: 'status' }, el('b', {}, 'Camday chưa nhận được thanh toán của bạn. '), `Bạn đã báo chuyển khoản lúc ${new Date(r.created_at).toLocaleString('vi-VN')}, nhưng tiền chưa về. Nếu chưa chuyển, hãy thanh toán lại; nếu đã chuyển, gửi ảnh biên lai cho `,
            el('a', { href: `mailto:${sup}` }, sup), '. ', el('a', { class: 'btn small primary', href: '#plans' }, 'Thanh toán lại')));
      setTimeout(() => { if (document.getElementById('payWait')) payCheck(); }, 60000); }).catch(() => { }); };
    payCheck();
    // a plan about to end, or ended: say so on the home page (plans do not renew by themselves)
    (() => { if (isGuest() || !st || location.hash !== '#home') return; const mm = $main(), now = Date.now(), en = Core.S.enrolments || [];
      const soon = en.filter(e => (e.status || 'active') === 'active' && e.expires_at && Date.parse(e.expires_at) - now < 14 * 864e5).sort((a, b) => Date.parse(a.expires_at) - Date.parse(b.expires_at))[0];
      const ended = en.some(e => e.status === 'expired');
      if (!mm || mm.querySelector('#planEnd') || !(soon || ended) || Core.orgStudent()) return;   // a school renews for its students
      mm.prepend(el('div', { class: 'banner info', id: 'planEnd', role: 'status' }, el('b', {}, soon ? `Gói học kết thúc ngày ${new Date(soon.expires_at).toLocaleDateString('vi-VN')}. ` : 'Gói học đã kết thúc. '),
        soon ? 'Your plan ends on that day. It does not renew by itself; your progress is kept, and you can choose a new plan then. ' : 'Your plan has ended. Your progress is kept. ', el('a', { href: '#plans' }, 'Xem các gói / See the plans'))); })();
    const started = Object.keys(st.video).length || Object.keys(st.items).length;
    const nx = Core.nextActivity(st);
    const resume = () => {
      const l = st.last; let target = nx;
      if (l && l.route) {
        const s = l.route.startsWith('v-') || l.route.startsWith('ex-') ? Core.sec(secFromRoute(l.route)) : null;
        const unfinished = s ? (l.route.startsWith('v-') ? !Core.videoDone(st, s) : Core.reqLeft(st, s).length > 0) : (l.route === 'test' && Core.testState(st).state === 'ready') || (l.route === 'remedial' && Core.testState(st).state === 'remediate');
        if (unfinished && !(s && Core.secLock(st, s))) target = { route: l.route, tab: l.tab, idx: l.idx };
      }
      goNext(target);
    };
    // the topic in progress: first section not finished (or the last one)
    const cur = (isGuest() && Core.sec(Core.guestSec())) || C.sections.find(s => !Core.secDone(st, s) && !Core.secLock(st, s)) || C.sections.find(s => !Core.secDone(st, s)) || C.sections[C.sections.length - 1];
    const vs = Core.vstate(st, cur.id), pausesDone = cur.stops.filter(t => (vs.stops[t.id] || {}).done).length, curLock = Core.secLock(st, cur), after = C.sections.every(s => Core.secDone(st, s)) ? nx.label : '';   // every lesson done: the card names what comes next (the unit experiment, the test, …)
    const allQ = C.sections.reduce((a, s) => a + lp(s).total, 0), doneQ = C.sections.reduce((a, s) => a + lp(s).done, 0);
    const pct = allQ ? Math.round(doneQ / allQ * 100) : 0, sk = Core.streak(st), hr = new Date().getHours();
    const greet = hr < 12 ? 'Good morning' : hr < 18 ? 'Good afternoon' : 'Good evening';
    const dateTxt = new Date().toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' }).toUpperCase();
    // ---- dotted hero (Design 02) ----
    document.getElementById('wrap').before(el('section', { class: 'dhero dots' }, el('div', { class: 'dhero-in' },
      el('div', { class: 'dhero-txt' }, el('span', { class: 'eyebrow' }, isGuest() ? 'GUEST · TOPIC ' + Core.guestSec() + ' IS OPEN' : dateTxt),
        el('h1', {}, isGuest() ? 'Welcome to Camday ' : `${greet}, ${st.alias} `, el('span', { class: 'wobble', style: 'display:inline-block;color:var(--gold)' }, '✦')),
        el('p', {}, started ? `You are on ${cur.id} ${cur.title} — next: ${nx.label.charAt(0).toLowerCase() + nx.label.slice(1)}.` : `Start with Unit ${Core.UNO}: ${C.unit.title} – topic ${cur.id}. ${Core.isRead(cur) ? 'Read the lesson' : 'Watch the lesson'}, then practice.`)),
      el('div', { class: 'dstats' },
        el('a', { class: 'card dstat', href: '#profile', id: 'streakCard' }, el('span', { class: 'bob', html: AtomicIcons.html('flame', { filled: true, size: 34, color: '#E8590C' }) }),
          el('span', {}, el('b', {}, `${sk} day${sk === 1 ? '' : 's'}`), el('br'), el('small', {}, 'learning streak'))),
        el('div', { class: 'card dstat' }, el('span', { class: 'dring', style: `background:conic-gradient(var(--blue) 0 ${pct}%, #E3EBF5 0)` }, el('i', {}, pct + '%')),
          el('span', {}, el('b', {}, `${doneQ} / ${allQ}`), el('br'), el('small', {}, `Unit ${Core.UNO} questions done`))),
        el('a', { class: 'card dstat', href: '#profile', id: 'levelCard' }, el('span', { class: 'dring', style: `background:conic-gradient(var(--gold) 0 ${Core.levelInfo().pct}%, #E3EBF5 0)` }, el('i', {}, 'Lv' + Core.levelInfo().level)),
          el('span', {}, el('b', {}, `${Core.levelInfo().xp} XP`), el('br'), el('small', {}, `${Core.levelInfo().pct}% · ${TestRules.xpForLevel(Core.levelInfo().level + 1) - Core.levelInfo().xp} XP to level ${Core.levelInfo().level + 1}`))),
        el('a', { class: 'card dstat', href: `#stage-${Core.STAGE}`, id: 'hoursCard' }, el('span', { class: 'bob', style: 'font-size:30px' }, '⏱'),
          el('span', {}, el('b', {}, hrs(Core.totalSeconds())), el('br'), el('small', {}, `studied of ≈ ${estH(Core.INDEX.est || 0)} course`)))))));
    if (UI.arrived) { m.append(el('div', { class: 'banner info', id: 'arrivedBanner', role: 'status' }, el('b', {}, `🎉 Congratulations – you have reached the Stage ${UI.arrived} islands! `), 'Your journey starts here. Follow your learning path one step at a time.')); UI.arrived = null; }
    if (isGuest()) m.append(el('div', { class: 'banner info', id: 'guestBanner' }, el('b', {}, 'You are learning as a guest. '), `Your progress is kept on this device only and topic ${Core.guestSec()} is open. Sign up free to save it and unlock every topic.`, el('a', { class: 'btn small gold', href: '#signup' }, 'Sign up free')));
    else if (Core.freeMode()) m.append(el('div', { class: 'banner info', id: 'freeBanner' }, el('b', {}, Core.expiredCourses().length ? 'Your course has expired. ' : 'Free plan: '),
      Core.expiredCourses().length ? 'You did not study for a year, so the course closed. Buy it again to carry on – your free Unit 3 lessons stay open.'
        : `every lesson video of Unit ${Core.FREE_UNIT} and its ${FOUR() ? 'required questions' : 'Core questions (8 per section)'} are open. A plan for Cambridge ${Core.stageName(Core.STAGE)} (6 months or 1 year) opens every unit, all practice and the Unit Tests.`,
      el('a', { class: 'btn small gold', href: '#plans' }, 'See plans')));
    if (Backend.mode === 'demo' && !isGuest()) m.append(el('div', { class: 'banner adv' }, el('b', {}, 'Trying the preview? '), 'Use the tester tools on the Progress page to unlock sections instantly.', el('a', { class: 'btn small', href: '#profile' }, 'Open tester tools')));
    const left = el('div', { class: 'dmain' }), aside = el('aside', { class: 'daside' });
    m.append(el('div', { class: 'dgrid' }, left, aside));
    // continue card
    const thumb = cur.lesson && !cur.lv ? el('div', { class: 'dthumb lessonthumb', 'aria-hidden': 'true' }, el('span', { class: 'lp-play pulse' }, '📖')) : el('div', { class: 'dthumb', style: `background-image:url(${(cur.lv || {}).poster || ''})` }, el('span', { class: 'lp-play pulse', 'aria-hidden': 'true' }, svgI(I.play, 28, '#1C2A3A', 2.6)));
    left.append(el('section', { class: 'card lift dcont', 'aria-label': 'Continue learning', onclick: e => { if (e.target.closest('a,button')) return; resume(); } }, thumb,
      el('div', { class: 'dcont-txt' }, el('span', { class: 'eyebrow' }, `${started ? 'CONTINUE' : 'START'} · UNIT ${Core.UNO}${after ? '' : ' › ' + cur.id}`), el('h2', {}, after || cur.title),
        el('p', { class: 'muted', style: 'font-size:16px;margin:0' }, after ? 'Every lesson of this unit is done.' : cur.objs.slice(0, 2).map(o => C.objectives[o].t).join(' ')),
        after ? null : el('div', { class: 'dprog' }, el('div', { class: 'pbar' }, el('i', { style: `width:${cur.stops.length ? pausesDone / cur.stops.length * 100 : 0}%` })), el('small', {}, `${pausesDone} of ${cur.stops.length} ${cur.lesson ? 'check' : 'pause'} questions`)),
        curLock ? el('p', { class: 'muted', style: 'margin:0' }, '🔒 ' + curLock.reason) : null,
        el('div', { class: 'btnrow' }, el('button', { class: 'btn primary shine', type: 'button', id: 'resumeBtn', onclick: started ? resume : () => go('v-' + R(cur.id)) }, svgI(I.play, 16, '#fff', 2.6), started ? (vs.pos > 1 && !cur.lesson && !Core.videoDone(st, cur) ? `Resume at ${fmt(vs.pos)}` : 'Continue learning') : 'Start learning'),
          el('a', { class: 'btn', href: '#ex-' + R(cur.id) }, `Practice ${cur.id}`)))));
    // unit table
    const stCls = s => Core.secLock(st, s) ? ['todo', 'Locked'] : Core.secDone(st, s) ? ['done', 'Completed'] : (Core.videoDone(st, s) || Core.reqDone(st, s) > 0 || Object.keys(Core.vstate(st, s.id).stops).length) ? ['cur', 'In progress'] : ['todo', 'Not started'];
    left.append(el('section', { class: 'card dtable' }, el('div', { class: 'dth' }, el('h2', {}, `Unit ${Core.UNO} · ${C.unit.title}`), el('a', { href: '#u-' + Core.UNO, class: 'ul' }, 'Open the course →')),
      el('div', { class: 'tablewrap' }, el('div', { class: 'drows notex' }, el('div', { class: 'drow h' }, ...(FOUR() ? ['Topic', 'Lesson', 'Required', 'Practice', 'Correct', 'Status'] : ['Topic', 'Lesson', 'Core', 'Practice', 'Extension', 'Status']).map(t => el('span', {}, t))),
        ...C.sections.map(s => { const v = Core.vstate(st, s.id), core = Core.reqDone(st, s), [c, t] = stCls(s), np = Object.values(v.stops).filter(x => x.done).length;
          return el('a', { class: 'drow', href: Core.secLock(st, s) ? '#u-' + Core.UNO : (Core.videoDone(st, s) ? '#ex-' : '#v-') + R(s.id) }, el('span', {}, el('b', { style: 'color:var(--blue)' }, s.id), ' ' + s.title),
            el('span', {}, Core.videoDone(st, s) ? (Core.isRead(s) ? 'Read' : 'Watched') : np ? `${np} of ${s.stops.length} ${Core.isRead(s) ? 'checks' : 'pauses'}` : '—'),
            el('span', { class: 'dcore' }, el('span', { class: 'pbar' }, el('i', { style: `width:${core / s.req.length * 100}%` })), `${core}/${s.req.length}`),
            ...(FOUR() ? (p => [el('span', { title: PracticeLevels.rule(p) }, `${p.done}/${p.total}`), el('span', {}, `${p.correct}/${p.total}`)])(lp(s))
              : [el('span', {}, `${s.prac.filter(q => (st.items[q.id] || {}).done).length}/${s.prac.length}`), el('span', {}, `${s.adv.filter(q => (st.items[q.id] || {}).done).length}/${s.adv.length}`)]),
            el('span', {}, el('span', { class: 'status ' + c }, t))); })))));
    // every unit of the stage: open any of them at any time
    left.append(el('section', { class: 'card dtable', id: 'unitPicker' }, el('div', { class: 'dth' }, el('h2', {}, `Cambridge ${Core.stageName(Core.STAGE)} units`), el('small', { class: 'muted' }, 'Open any unit – you do not have to finish one first')),
      el('div', { class: 'lp-ugrid', style: 'padding:8px 32px 24px' }, ...Core.INDEX.units.map(u => { const us = Core.unitStatus(st, u.n);
        return el(us === 'soon' ? 'div' : 'a', us === 'soon' ? { class: 'card lp-unit off', title: 'Coming soon' } : { class: 'card lift lp-unit' + (u.n === Core.UNO ? ' cur' : ''), href: '#u-' + u.n, 'data-unit': u.n },
          unitIcon(u.n), el('span', { class: 'lp-ut' }, el('small', {}, 'UNIT ' + u.n), el('br'), el('b', {}, u.t)), us === 'passed' ? el('span', { class: 'lp-free', style: 'background:#1E8E4E' }, '✓') : u.n === Core.UNO ? el('span', { class: 'lp-free' }, 'Now') : us === 'soon' ? el('span', { class: 'lp-tag' }, 'Soon') : null); }))));
    // suggested next
    const wl = wrongList(), wsSec = st.ws.length ? null : cur;
    const sug = el('section', { class: 'card dsug' }, el('h2', {}, 'Suggested next'));
    const sRow = (cls, icon, t, d, btn) => el('div', { class: 'srow' }, el('span', { class: 'sic ' + cls, html: icon }), el('span', { class: 'st' }, el('b', {}, t), el('br'), el('small', { class: 'muted' }, d)), btn);
    if (!Core.TAP) sug.append(sRow('o wobble', AtomicIcons.html('file-text', { size: 26, color: '#9A4A00' }),
      `Worksheet ${cur.id} · ${cur.title}`, 'Printable A4 worksheet with Core and practice questions', el('a', { class: 'btn small', href: '#ws-' + R(cur.id) }, 'Open')));
    sug.append(sRow('b pulse', AtomicIcons.html('clock', { size: 26, color: '#0149AF' }),
      wl.length ? 'Redo the questions you found tricky' : 'Revise by learning objective', wl.length ? `${wl.length} question${wl.length === 1 ? '' : 's'} you got wrong before` : 'Pick an objective and practice it',
      el('button', { class: 'btn primary small', type: 'button', id: 'tileWrong', onclick: () => wl.length ? startDrill('Redo wrong answers', wl, 'wrong') : go('topic') }, 'Start', el('span', { class: 'arr' }, ' →'))));
    left.append(sug);
    // aside: unit test card
    const ts = Core.testState(st), totalReq = C.sections.reduce((a, s) => a + Core.reqDone(st, s), 0);
    aside.append(el('section', { class: 'dtest' }, el('div', { class: 'blob drift', 'aria-hidden': 'true' }),
      el('div', { class: 'dtest-h' }, el('span', { class: 'wobble', html: AtomicIcons.html(ts.state === 'passed' ? 'check' : Core.unitOpen(Core.UNIT) ? 'clock' : 'lock', { size: 26, color: '#E0A800' }) }), el('b', {}, `Unit Test ${Core.UNO}`)),
      el('p', {}, ts.state === 'passed' ? (LEADERBOARD ? 'Passed — well done! Your first-pass score counts towards the leaderboard.' : 'Passed — well done!') : Core.unitOpen(Core.UNIT) ? `Open now · ${TestRules.UNIT_MINUTES} minutes in the exam room · pass above 70%.` : `Unlocks when you finish every ${C.sections[0] && C.sections[0].lesson ? 'lesson' : 'video'} and ${REQW()} question in this unit · ${TestRules.UNIT_MINUTES} minutes · pass above 70%.`),
      el('div', { class: 'dsegs' }, ...C.sections.map(s => el('span', { class: Core.secDone(st, s) ? 'on' : (Core.reqDone(st, s)) ? 'half' : '' }))),
      el('small', {}, `${FOUR() ? 'Required' : 'Core'} questions: ${totalReq} of ${C.sections.reduce((a, s) => a + s.req.length, 0)}`),
      el('a', { class: 'btn gold', href: isGuest() ? '#signup' : ts.state === 'passed' ? '#result' : '#tests', id: 'dashTest' }, isGuest() ? 'Sign up to take the test' : ts.state === 'passed' ? 'See my result' : ts.state === 'ready' ? 'Start the test' : 'Preview the test', el('span', { class: 'arr' }, ' →'))));
    if (!isGuest()) { aside.append(todayCard(), examCard()); const gc = gapCard(); if (gc) aside.append(gc); }
    // aside: leaderboard
    const lb = el('section', { class: 'card dside' }, el('div', { class: 'dth' }, el('b', { class: 'lex' }, 'Leaderboard'), el('span', { class: 'bob', html: AtomicIcons.html('trophy', { size: 24, color: '#935A00' }) })));
    const lbBody = el('div', { class: 'dlb' }, Loading.skeleton('lines')); lb.append(lbBody, el('a', { class: 'ul', href: '#board' }, 'Full leaderboard →'));
    if (LEADERBOARD) aside.append(lb);
    if (!LEADERBOARD) { } else if (!isGuest()) Backend.leaderboard(Core.STAGE).then(rows => { rows = (rows || []).filter(r => r.score != null).map(r => ({ alias: r.nickname, score: Number(r.score), me: !!r.is_mine })); Core.competitionRank(rows); lbBody.innerHTML = '';
      if (!rows.length) lbBody.append(el('p', { class: 'muted', style: 'margin:0' }, 'No ranked learners yet – pass a Unit Test to appear here.'));
      rows.slice(0, 4).forEach((r, i) => lbBody.append(el('div', { class: 'lbmini' + (r.me ? ' me' : '') }, el('b', { class: 'rk' }, String(r.rank)), el('span', { class: 'a', style: `background:${['#0149AF', '#F08A4B', '#3FA34D', '#0B2545'][i % 4]}` }, r.alias.slice(0, 1).toUpperCase()), el('span', { class: 'n' }, r.me ? 'You' : r.alias), el('b', { class: 'sc' }, r.score.toFixed(1) + '%')))); }).catch(() => { lbBody.innerHTML = ''; });
    else { lbBody.innerHTML = ''; lbBody.append(el('p', { class: 'muted', style: 'margin:0' }, 'Sign up free to join the leaderboard.')); }
    // aside: this week
    aside.append(el('section', { class: 'card dside', id: 'weekCard' }, el('b', { class: 'lex' }, 'This week'), el('div', { class: 'dweek', id: 'weekStrip' }, ...Core.week(st).map((d, i) => el('div', { class: 'rise', style: `animation-delay:${i * .06}s` }, el('span', { class: 'wd' + (d.met ? ' met' : '') + (d.frozen ? ' frozen' : '') + (d.today ? ' today' : ''), title: d.frozen ? 'Covered by a streak freeze' : null }, d.met ? '✓' : d.frozen ? '❄' : ''), el('small', {}, d.label)))),
      el('small', { class: 'muted' }, Core.streak(st) ? `${Core.streak(st)}-day streak – learn something every day to keep it going.` : 'Learn something today to start a streak.'),
      isGuest() ? null : freezeRow(), isGuest() ? null : friendsBox()));
    // aside: worth revising
    const objs = Object.entries(C.objectives).map(([k, o]) => { const qs = C.sections.flatMap(s => PracticeLevels.practiceList(s).map(x => x.q)).filter(q => q.obj === k); const tried = qs.filter(q => (st.items[q.id] || {}).done); const first = tried.filter(q => st.items[q.id].ok && (st.items[q.id].tries || 1) === 1).length;
      return { k, t: o.t, n: tried.length, pct: tried.length ? Math.round(first / tried.length * 100) : null }; }).filter(o => o.n >= 2 && o.pct < 80).sort((a, b) => a.pct - b.pct).slice(0, 3);
    aside.append(el('section', { class: 'card dside' }, el('b', { class: 'lex' }, 'Worth revising'),
      ...(objs.length ? objs.map(o => el('div', { class: 'wrev' }, el('span', { class: 'wt' }, el('span', {}, o.t), el('b', {}, o.pct + '%')), el('div', { class: 'pbar warn' }, el('i', { style: `width:${o.pct}%` })))) : [el('p', { class: 'muted', style: 'margin:0' }, 'Answer a few more questions and we will show the ideas worth revising here.')]),
      el('a', { class: 'ul', href: '#profile' }, 'See full report →')));
    aside.append(el('section', { class: 'dknow' }, el('span', { class: 'pulse', html: AtomicIcons.html('bulb', { size: 18 }) }),
      el('span', {}, el('b', {}, 'Did you know? '), Core.IS_MATHS ? '√2 cannot be written as a fraction – its decimal digits never end and never repeat.' : 'Some nerve cells are only about 0.1 mm wide but can be up to 1 metre long.')));
  }
  // ---- exam estimate (Checkpoint at Stages 6 and 9, end-of-stage test otherwise) and a revision plan to the chosen sitting ----
  function examCard() {
    const code = Core.STAGE, RC = window.ReportCore, box = el('section', { class: 'card dside', id: 'examCard' },
      el('div', { class: 'dth' }, el('b', { class: 'lex' }, RC.isCheckpoint(code) ? 'Checkpoint estimate' : 'End-of-stage estimate'), el('span', { class: 'bob', html: AtomicIcons.html('target', { size: 24, color: '#0149AF' }) })));
    const body = el('div', {}, Loading.skeleton('lines')); box.append(body);
    Backend.bestScores(st.id).then(best => {
      body.innerHTML = '';
      const units = Core.INDEX.units.filter(u => u.ready).map(u => ({ unit: u.id || Core.unitId(u.n), n: u.n, t: u.t })), e = RC.estimate(units, best);
      const ses = RC.sessions(new Date(), 3), saved = ((Core.S.states || {}).plan || {}).exam, key = ses.some(x => x.key === saved) ? saved : ses[0].key;
      const pick = el('select', { id: 'examSession', 'aria-label': 'Exam sitting' }, ...ses.map(x => el('option', { value: x.key }, RC.sessionLabel(x.key)))); pick.value = key;
      const planBox = el('div', { id: 'examPlan' });
      const drawPlan = k => { planBox.innerHTML = ''; const w = RC.weeksLeft(k), pl = RC.plan(e, w);
        planBox.append(el('small', { class: 'muted' }, `${w} week${w === 1 ? '' : 's'} to go`));
        if (Core.freeMode()) { planBox.append(el('p', { class: 'muted', style: 'margin:6px 0' }, 'Your week-by-week revision plan comes with the full course.'), el('a', { class: 'btn small gold', href: '#plans' }, 'See plans')); return; }
        if (!pl.todo.length) { planBox.append(el('p', { style: 'margin:6px 0' }, 'Every unit is at 80% or more – keep it fresh with mock papers.')); return; }
        planBox.append(el('ol', { class: 'xplan', style: 'margin:6px 0 0;padding-left:20px' }, ...pl.weeks.slice(0, 4).map(x => el('li', {}, x.mock ? el('span', {}, `Week ${x.week}: mock papers and your weakest topics`)
          : el('span', {}, `Week ${x.week}: `, ...x.units.flatMap((u, i) => [i ? ', ' : '', el('a', { href: '#u-' + u.n }, `Unit ${u.n}`)]))))),
          pl.weeks.length > 4 ? el('small', { class: 'muted' }, `…and ${pl.weeks.length - 4} more week${pl.weeks.length - 4 === 1 ? '' : 's'}`) : ''); };   // '' and not null: the browser's own append writes null as a word (HINT-NULL-01)
      pick.onchange = () => { (Core.S.states = Core.S.states || {}).plan = { exam: pick.value }; Backend.saveProgress(st.id, 'plan', { exam: pick.value }).catch(() => { }); drawPlan(pick.value); };
      body.append(...(e.tested ? [el('div', { class: 'xest' }, el('b', { id: 'examScale', style: 'font-size:30px' }, `${e.scale}`), el('span', { class: 'muted' }, ' / 6.0')),
        el('small', { class: 'muted' }, `Range ${e.low}–${e.high} · from ${e.tested} of ${e.total} Unit Tests. An estimate, not an official Cambridge score.`)] : [el('p', { class: 'muted', id: 'examNone', style: 'margin:6px 0' }, 'Your estimate appears after your first Unit Test.')]),
        el('div', { style: 'display:flex;gap:8px;align-items:center;margin:10px 0 4px' }, el('b', {}, 'Exam:'), pick), planBox);
      drawPlan(key);
    }).catch(() => { body.innerHTML = ''; body.append(el('p', { class: 'muted' }, 'The estimate could not load.')); });
    return box;
  }
  // ---- the placement quiz's weak units, each with a short practice set (part of a paid course) ----
  function gapCard() {
    const P = (Core.S.states || {}).placement; if (!P || !P.results) return null;
    const rows = Object.entries(P.results).flatMap(([code, r]) => (r.units || []).filter(u => u.pct < 60).map(u => ({ code: +code, ...u })));
    if (!rows.length) return null;
    const rep = P.repaired || {}, paid = !Core.freeMode();
    return el('section', { class: 'card dside', id: 'gapCard' }, el('b', { class: 'lex' }, 'Fix the gaps'),
      el('small', { class: 'muted' }, `From your Stage ${P.quiz_stage} placement quiz – units below 60%.`),
      ...rows.map(u => { const k = `${u.code}-${u.n}`, done = (rep[k] || 0) >= 75;
        return el('div', { class: 'wrev', style: 'display:flex;gap:8px;align-items:center;justify-content:space-between' },
          el('span', {}, el('b', {}, `${window.ReportCore.courseName(u.code)} · Unit ${u.n}`), el('br'), el('small', {}, `${u.t} – quiz ${u.pct}%${rep[k] != null ? ` · practice ${rep[k]}%` : ''}`)),
          done ? el('span', { class: 'status done' }, '✓ Fixed') : paid ? el('a', { class: 'btn small', href: `#gaps-${k}` }, 'Practise') : el('span', { class: 'muted' }, '🔒')); }),
      paid ? null : el('a', { class: 'btn small gold', href: '#plans', style: 'margin-top:8px' }, 'Unlock the gap practice'));
  }
  async function viewGaps(code, n) {
    const m = $main(); if (Core.freeMode()) { m.append(guestWall('The gap practice comes with the full course')); return; }
    const P = (Core.S.states || {}).placement || {}, idx = await (await fetch(`content/stage${code}.json`)).json(), u = idx.units.find(x => x.n === n);
    if (!u) return go('home');
    const pack = await (await fetch(`content/${u.id}.json`)).json(), ok = q => !['say', 'explain', 'para'].includes(q.type) && !q.audio && !q.teacher;   // markable in the browser, no recording
    const qs = QE.shuffle(pack.sections.flatMap(s => (s.req || []).concat(s.prac || [], (s.reserve || []).filter(q => q.pool === 'prac')).filter(ok)), st.id + ':gap:' + code + '-' + n).slice(0, 8), recs = qs.map(() => ({ tries: 0 }));
    const result = el('div', { 'aria-live': 'polite' });
    m.append(bar(`Fix the gaps › ${ReportCore.courseName(code)} · Unit ${n}`), el('h2', {}, `${ReportCore.courseName(code)} · Unit ${n}: ${u.t}`),
      el('p', { class: 'muted' }, `${qs.length} questions from this unit. Get 75% right first time to mark the gap as fixed.`));
    const finish = () => { if (!recs.every(r => r.done)) return; const pct = Math.round(recs.filter(r => r.first).length / recs.length * 100);
      const rep = Object.assign({}, P.repaired, { [`${code}-${n}`]: Math.max(pct, (P.repaired || {})[`${code}-${n}`] || 0) }), next = Object.assign({}, P, { repaired: rep });
      Core.S.states.placement = next; Backend.saveProgress(st.id, 'placement', next).catch(() => { });
      result.innerHTML = ''; result.append(el('div', { class: 'banner ' + (pct >= 75 ? 'info' : 'adv'), id: 'gapResult' }, el('b', {}, `${pct}% right first time. `), pct >= 75 ? 'Gap fixed – well done!' : 'Not yet – look back at the questions you missed, then try again tomorrow.'),
        el('a', { class: 'btn primary', href: '#home' }, 'Back to the dashboard')); if (pct >= 75) confetti(); };
    qs.forEach((q, i) => { const card = el('section', { class: 'card qcard' }, el('p', { class: 'muted' }, `${i + 1}/${qs.length}`)); m.append(card);
      QE.practice(q, card, { rec: recs[i], free: true, seed: st.id + 'gap', onCheck: onCheck(card, q, recs[i]), save: () => { }, onDone: () => { const r = recs[i]; if (r.first == null) r.first = !!r.ok && r.tries === 1; finish(); } }); });   // the question engine marks rec.done itself
    m.append(result);
  }
  // ---- streak freezes and friend streaks (every signed-in learner; rules in shared/study-core.js) ----
  // shortcut: a freeze is earned when the dashboard opens on the 7th day in a row; move to Core.persist if learners skip the dashboard
  function applyFreeze() {
    const S0 = Core.S.states = Core.S.states || {}, before = JSON.stringify(S0.streak || {}), used0 = ((S0.streak || {}).used || []).length;
    const fz = window.StudyCore.freeze(st.days, S0.streak, Core.today());
    if (JSON.stringify(fz) === before) return;
    S0.streak = fz; Backend.saveProgress(st.id, 'streak', fz).catch(() => { });
    if (fz.used.length > used0) setTimeout(() => toast('A streak freeze kept your streak going.'), 600);
    else if (fz.e === Core.today()) setTimeout(() => toast('7 days in a row – you earned a streak freeze.'), 600);
  }
  function freezeRow() {
    const have = ((Core.S.states || {}).streak || {}).have || 0;
    return el('div', { class: 'fzrow', id: 'freezeRow' }, el('span', { class: 'fzice', 'aria-hidden': 'true' }, ...[0, 1].map(i => el('i', { class: i < have ? 'on' : '' }, '❄'))),
      el('span', {}, el('b', {}, have === 1 ? '1 streak freeze' : `${have} streak freezes`), el('small', {}, 'One for every 7 days in a row. It covers a day you miss.')));
  }
  function friendsBox() {
    const box = el('div', { class: 'frbox', id: 'friendsBox' }), list = el('div', { class: 'frlist' }), form = el('div', { class: 'frform', hidden: true });
    const T = Core.today(), mine = [...(st.days || []), ...(((Core.S.states || {}).streak || {}).used || [])];
    const draw = () => Backend.friendList(st.id).then(fs => { list.innerHTML = '';
      (fs || []).forEach((f, i) => { const n = window.StudyCore.together(mine, f.days || [], T);
        list.append(el('div', { class: 'frrow', style: `--d:${i}` }, el('span', { class: 'fra', 'aria-hidden': 'true' }, String(f.nickname || '?').slice(0, 1).toUpperCase()),
          el('span', { class: 'frn' }, el('b', {}, f.nickname), el('small', {}, !n ? 'Study today to start your streak together' : n === 1 ? '1 day together' : `${n} days together`)),
          el('span', { class: 'frs' + (n ? ' on' : ''), html: FLAME + ` ${n}` }),
          el('button', { type: 'button', class: 'frx', 'aria-label': `Remove ${f.nickname}`, onclick: async () => { if (!confirm(`Remove ${f.nickname} from your study friends?`)) return; await Backend.friendRemove(st.id, f.id).catch(() => { }); draw(); } }, '×'))); });
      if (!(fs || []).length) list.append(el('p', { class: 'muted frempty' }, 'Study with a friend: swap codes, and keep a streak going together.')); }).catch(() => { });
    const codeB = el('b', { class: 'frcode', id: 'myFriendCode' }, '······'), inp = el('input', { type: 'text', maxlength: 6, id: 'friendCodeIn', placeholder: 'ABC234', 'aria-label': 'Your friend’s code', autocomplete: 'off', style: 'text-transform:uppercase' });
    const msg = el('small', { class: 'frmsg', role: 'status' });
    const MSG = { not_found: 'No learner has that code. Check it and try again.', self: 'That is your own code.', already: 'You are already study friends.', full: 'One of you has 5 study friends already.' };
    form.append(el('div', {}, el('small', {}, 'Your code – show it to a friend'), codeB),
      el('div', { class: 'frin' }, inp, el('button', { type: 'button', class: 'btn small primary', id: 'friendAddBtn', onclick: async () => { const c = inp.value.trim(); if (c.length < 6) { msg.textContent = 'A code has 6 letters and numbers.'; return; }
        const r = await Backend.friendAdd(st.id, c).catch(() => 'error'); if (r === 'ok') { msg.textContent = 'Added!'; inp.value = ''; form.hidden = true; addB.hidden = false; draw(); } else msg.textContent = MSG[r] || 'Something went wrong. Please try again.'; } }, 'Add')), msg,
      el('small', { class: 'muted' }, 'Only your nickname and your days in a row are shared.'));
    const addB = el('button', { type: 'button', class: 'btn small ghost', id: 'friendOpen', onclick: () => { if (!Core.may('leaderboard')) { addB.replaceWith(el('p', { class: 'muted', id: 'friendAsk', 'data-notr': '1' }, ...Family.bi('Cha mẹ cần cho phép bạn khác thấy biệt danh trước: Cài đặt → Quyền dữ liệu của con.', 'A parent has to allow others to see the nickname first: Settings → Your child’s data choices.'))); return; } form.hidden = false; addB.hidden = true; Backend.friendCode(st.id).then(c => { codeB.textContent = c; }).catch(() => { }); inp.focus(); } }, 'Add a study friend');
    box.append(el('b', { class: 'frh' }, 'Study friends'), list, addB, form); draw(); return box;
  }
  // ---- study tools (paid course): strengths and weaknesses, Target practice, review cards and the Today list; the rules are in shared/study-core.js ----
  const SC = window.StudyCore;
  let bestMemo = null;   // one Unit Test lookup serves the dashboard cards for a minute
  const bestP = () => (bestMemo && bestMemo.id === st.id && Date.now() - bestMemo.at < 6e4 ? bestMemo : (bestMemo = { id: st.id, at: Date.now(), p: Backend.bestScores(st.id) })).p;
  const readyUnits = () => Core.INDEX.units.filter(u => u.ready).map(u => ({ unit: u.id || Core.unitId(u.n), n: u.n, t: u.t }));
  const statesNow = () => Object.assign({}, Core.S.states, { [Core.UNIT]: st });   // the open unit's answers may not be saved yet
  const revNow = () => Object.assign({}, (Core.S.states || {}).review);
  const saveRev = r => { (Core.S.states = Core.S.states || {}).review = r; Backend.saveProgress(st.id, 'review', r).catch(() => { }); };
  const myCards = rev => SC.cards(statesNow(), Core.STAGE, window.Words ? Words.list() : [], rev);
  const markable = q => !['say', 'explain', 'para'].includes(q.type) && !q.audio && !q.teacher;   // marked in the browser, no recording
  const packOf = (() => { const P = {}; return u => P[u] = P[u] || fetch(`content/${u}.json`).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }); })();
  const qIn = (pack, id) => pack.sections.flatMap(s => (s.req || []).concat(s.prac || [], s.adv || [], s.more || [], s.ext || [], s.reserve || [])).find(q => q.id === id);
  const countUp = (b, n) => { const t0 = performance.now(), D = matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 700; const f = t => { const k = D ? Math.min(1, (t - t0) / D) : 1; b.textContent = String(Math.round(n * (1 - Math.pow(1 - k, 3)))); if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); return b; };
  const icTile = (name, c) => { const sp = el('span', { class: 'ic tic c' + c, 'aria-hidden': 'true' }); sp.append(AtomicIcons.ic(name)); return sp; };
  const unitOf = key => readyUnits().find(u => u.unit === key);
  // where a card stands on the 1-3-7-16-35 day ladder; the step it lands on is lit
  const ladder = (b, label) => el('div', { class: 'boxladder', role: 'img', 'aria-label': label },
    ...SC.GAP.slice(1).map((d, i) => el('span', { class: i + 1 < b ? 'past' : i + 1 === b ? 'on' : '' }, el('i'), el('small', {}, `${d}d`))));
  function todayCard() {
    const box = el('section', { class: 'card dside today', id: 'todayCard' });
    const head = el('div', { class: 'dth' }, el('b', { class: 'lex' }, 'Today'));
    box.append(head);
    if (Core.freeMode()) { box.append(el('p', { class: 'muted', style: 'margin:0' }, 'A short list of what to do each day comes with the full course.'), el('a', { class: 'btn small gold', href: '#plans' }, 'See plans')); return box; }
    const body = el('div', {}, Loading.skeleton('lines')); box.append(body);
    const hwP = Core.orgStudent() && Backend.myHomework ? Backend.myHomework(st.id).catch(() => []) : Promise.resolve([]);   // a school student's homework comes first
    Promise.all([bestP(), hwP]).then(([best, hw]) => {
      const RC = window.ReportCore, rev = revNow(), T = SC.day(), due = SC.dueToday(rev, myCards(rev), T).length, units = readyUnits();
      const exam = ((Core.S.states || {}).plan || {}).exam || RC.sessions(new Date(), 1)[0].key, pl = RC.plan(RC.estimate(units, best), RC.weeksLeft(exam));
      const tg = SC.targets(SC.strengths(units, statesNow(), best));
      const tasks = SC.today({ due, reviewed: rev._r === T, planUnit: ((pl.weeks[0] || {}).units || [])[0], target: tg.length > 0, targetDone: rev._t === T });
      body.innerHTML = '';
      const td = new Date().toISOString().slice(0, 10), fmt = d => new Date(d + 'T00:00:00').toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' });
      // a class test is done when every one of its questions is answered (kept with the unit's practice)
      const ctDone = h => { const it = (statesNow()[`stage${h.course}-unit${String(h.unit).padStart(2, '0')}`] || {}).items || {}; return h.qids.every(x => it[x] && it[x].done); };
      const hwRows = (hw || []).map(h => ({ k: 'hw', done: h.qids ? ctDone(h) : !!h.passed, h })).filter(t => !t.done || t.h.due >= td);
      tasks.unshift(...hwRows);
      if (!tasks.length) { body.append(el('p', { class: 'muted', style: 'margin:0' }, 'Start a lesson – your daily list fills up as you practise.')); return; }
      const done = tasks.filter(t => t.done).length;
      head.append(el('span', { class: 'tcount', 'aria-label': `${done} of ${tasks.length} done` }, `${done}/${tasks.length}`));
      body.append(el('ul', { class: 'todo' }, ...tasks.map((t, ti) => {
        if (t.k === 'hw' && t.h.qids) { const h = t.h, late = !t.done && h.due < td;
          return el('li', { class: 'hw' + (t.done ? ' done' : ''), style: `--d:${ti}` }, el('a', { href: '#ctest-' + h.id, class: 'trow' }, icTile('school', 4),
            el('span', { class: 'tt' }, el('b', {}, `Class test: ${h.title}`),
              el('small', {}, t.done ? 'Finished' : late ? el('b', {}, `Was due ${fmt(h.due)}`) : `${h.qids.length} questions · by ${fmt(h.due)}`)),
            el('span', { class: 'tgo', 'aria-hidden': 'true' }, t.done ? '✓' : '›'))); }
        if (t.k === 'hw') { const h = t.h, late = !t.done && h.due < td, here = h.course === Core.STAGE;
          return el('li', { class: 'hw' + (t.done ? ' done' : ''), style: `--d:${ti}` }, el('a', { href: here ? '#u-' + h.unit : '#stage-' + h.course, class: 'trow' }, icTile('school', 4),
            el('span', { class: 'tt' }, el('b', {}, `Homework: ${here ? '' : RC.courseName(h.course) + ' · '}Unit ${h.unit}`),
              el('small', {}, t.done ? 'Unit Test passed' : late ? el('b', {}, `Was due ${fmt(h.due)}`) : `Pass the Unit Test by ${fmt(h.due)}`, h.note ? ` · ${h.note}` : '')),
            el('span', { class: 'tgo', 'aria-hidden': 'true' }, t.done ? '✓' : '›'))); }
        const [href, icon, c, title, sub] = t.k === 'review' ? ['#review', 'repeat', 3, 'Review cards', t.done ? 'Done for today' : t.n === 1 ? '1 card' : `${t.n} cards`]
          : t.k === 'unit' ? ['#u-' + t.u.n, null, 0, `Study Unit ${t.u.n}`, t.u.t]
          : ['#target', 'target-arrow', 1, 'Target practice', t.done ? 'Done for today' : `10 questions · ${tg.map(u => `Unit ${u.n}`).join(', ')}`];
        return el('li', { class: t.done ? 'done' : '', style: `--d:${ti}` }, el('a', { href, class: 'trow' }, icon ? icTile(icon, c) : unitIcon(t.u.n),
          el('span', { class: 'tt' }, el('b', {}, title), el('small', {}, sub)),
          el('span', { class: 'tgo', 'aria-hidden': 'true' }, t.done ? '✓' : '›'))); })),
        el('a', { class: 'ul', href: '#strengths' }, 'Strengths and weaknesses →'));
    }).catch(() => { body.innerHTML = ''; body.append(el('p', { class: 'muted' }, 'Today’s list could not load.')); });
    return box;
  }
  async function viewStrengths() {
    const m = $main(); if (Core.freeMode()) { m.append(guestWall('Strengths and weaknesses come with the full course')); return; }
    const rows = SC.strengths(readyUnits(), statesNow(), await bestP()), tg = SC.targets(rows);
    const BANDS = [['weak', 'Needs work', 'Below 60%'], ['ok', 'Getting there', '60–79%'], ['strong', 'Strong', '80% and above']];
    m.append(bar('Strengths and weaknesses'), el('header', { class: 'swhead' }, el('h1', {}, 'Strengths and weaknesses'),
      el('p', { class: 'muted' }, 'A unit’s score is your best Unit Test, or your first-try practice score once you have done 5 questions.')));
    // the whole course at a glance: one square per unit, in course order
    m.append(el('section', { class: 'card swmap', 'aria-label': 'All units' },
      el('div', { class: 'swgrid' }, ...rows.slice().sort((a, b) => a.n - b.n).map((r, j) => el('a', { href: '#u-' + r.n, class: 'swsq ' + r.band, style: `--d:${j}`, title: `Unit ${r.n}: ${r.t}` }, el('b', {}, String(r.n)), el('small', {}, r.score == null ? '–' : `${r.score}%`)))),
      el('div', { class: 'swkey' }, ...BANDS.concat([['none', 'Not started', '']]).map(([k, t]) => el('span', {}, el('i', { class: k }), t)))));
    if (tg.length) m.append(el('section', { class: 'dtest swtarget', id: 'swTarget' }, el('div', { class: 'blob drift', 'aria-hidden': 'true' }),
      el('div', { class: 'dtest-h' }, el('span', { class: 'wobble' }, icTile('target-arrow', 1)), el('b', {}, 'Target practice')),
      el('p', {}, `10 questions from ${tg.map(u => `Unit ${u.n}`).join(', ')}, starting with the ones you got wrong before.`),
      el('div', { class: 'swchips' }, ...tg.map(u => el('span', {}, unitIcon(u.n), `Unit ${u.n}`, ' ', el('small', {}, `${u.score}%`)))),
      el('a', { class: 'btn gold shine', href: '#target', id: 'targetBtn' }, 'Start Target practice')));
    const list = el('div', { id: 'swList' }); m.append(list);
    for (const [k, t, rng] of BANDS) { const g = rows.filter(r => r.band === k); if (!g.length) continue;
      list.append(el('section', { class: 'card swgroup ' + k }, el('div', { class: 'swgh' }, el('h2', {}, t), el('small', { class: 'muted' }, rng)),
        ...g.map((r, j) => el('a', { href: '#u-' + r.n, class: 'swrow ' + r.band, style: `--d:${j}` }, unitIcon(r.n),
          el('span', { class: 'swname' }, el('span', {}, el('b', {}, `Unit ${r.n}`), ' ', r.t),
            el('small', { class: 'muted' }, r.test != null ? `Unit Test ${r.test}%` : '', r.test != null && r.done ? ' · ' : '', r.done ? `${r.done} practice questions` : '')),
          el('span', { class: 'swbar', 'aria-hidden': 'true' }, el('i', { style: `width:${r.score}%` })),
          el('b', { class: 'swpct' }, `${r.score}%`))))); }
    const none = rows.filter(r => r.band === 'none');
    if (none.length) list.append(el('section', { class: 'card swgroup none' }, el('div', { class: 'swgh' }, el('h2', {}, 'Not started yet'), el('small', { class: 'muted' }, 'Practise 5 questions or take the Unit Test to get a score')),
      el('div', { class: 'swnone' }, ...none.map(r => el('a', { href: '#u-' + r.n }, unitIcon(r.n), el('span', {}, el('b', {}, `Unit ${r.n}`), ' ', r.t))))));
  }
  async function viewTarget() {
    const m = $main(); if (Core.freeMode()) { m.append(guestWall('Target practice comes with the full course')); return; }
    const tg = SC.targets(SC.strengths(readyUnits(), statesNow(), await bestP())), T = SC.day();
    if (!tg.length) { m.append(bar('Target practice'), el('section', { class: 'card swempty' }, icTile('target-arrow', 1), el('h2', {}, 'Nothing to target yet'), el('p', {}, 'Do some practice or a Unit Test first, so we know which units to target.'), el('a', { class: 'btn primary', href: '#home' }, 'Back to the dashboard'))); return; }
    const per = Math.ceil(10 / tg.length), S0 = statesNow(), qs = [];
    for (const u of tg) { const pack = await packOf(u.unit), items = (S0[u.unit] || {}).items || {}, all = QE.shuffle(pack.sections.flatMap(s => (s.req || []).concat(s.prac || [], (s.reserve || []).filter(q => q.pool === 'prac'))).filter(markable), `${st.id}:tg:${T}:${u.unit}`);
      qs.push(...all.filter(q => SC.missed(items[q.id])).concat(all.filter(q => !SC.missed(items[q.id]))).slice(0, per).map(q => ({ q, u: u.unit }))); }
    const recs = qs.map(() => ({ tries: 0 })), rev = revNow(), result = el('div', { 'aria-live': 'polite' });
    const prog = el('div', { class: 'tgprog', 'aria-hidden': 'true' }, ...qs.map(() => el('span')));
    m.append(bar('Target practice'), el('section', { class: 'dtest tghead' }, el('div', { class: 'blob drift', 'aria-hidden': 'true' }), el('div', { class: 'dtest-h' }, el('span', { class: 'wobble' }, icTile('target-arrow', 1)), el('b', {}, 'Target practice')),
      el('div', { class: 'swchips' }, ...tg.map(u => el('span', {}, unitIcon(u.n), `Unit ${u.n}`, ' ', el('small', {}, u.t)))),
      el('p', {}, `${qs.length} questions from your weakest units. The ones you miss come back as review cards.`), prog));
    const finish = () => { if (!recs.every(r => r.done)) return; const right = recs.filter(r => r.first).length, pct = Math.round(right / recs.length * 100);
      rev._t = T; saveRev(rev); result.innerHTML = '';
      result.append(el('section', { class: 'card endcard ' + (pct >= 75 ? 'good' : ''), id: 'targetResult' }, el('div', { class: 'endbig' }, countUp(el('b', {}, '0'), right), el('span', {}, `/ ${recs.length}`)),
        el('h2', {}, `${pct}% right first time.`), el('p', {}, pct >= 75 ? 'Well done!' : 'Your review cards will bring the missed questions back.'),
        el('div', { class: 'btnrow' }, el('a', { class: 'btn primary', href: '#strengths' }, 'See strengths and weaknesses'), el('a', { class: 'btn ghost', href: '#home' }, 'Back to the dashboard'))));
      if (pct >= 75) confetti(); };
    qs.forEach(({ q, u }, i) => { const card = el('div', { class: 'qcard revq' }); m.append(el('section', { class: 'card tgq', style: `--d:${Math.min(i, 3)}` }, el('p', { class: 'tgsrc' }, el('b', {}, `${i + 1}/${qs.length}`), ` · Unit ${(unitOf(u) || {}).n || ''}`), card));
      QE.practice(q, card, { rec: recs[i], free: true, seed: st.id + 'tg', onCheck: onCheck(card, q, recs[i]), save: () => { }, onDone: () => { const r = recs[i]; if (r.first != null) return; r.first = !!r.ok && r.tries === 1;
        prog.children[i].className = r.first ? 'ok' : 'no';
        const k = `q|${u}|${q.id}`; if (!r.first || rev[k]) rev[k] = SC.grade(rev[k], r.first, T); finish(); } }); });
    m.append(result);
  }
  // a class test set by the teacher: the chosen practice questions of one unit, answered and kept like practice
  async function viewClassTest(id) {
    const m = $main(); const hw = await (Backend.myHomework ? Backend.myHomework(st.id) : Promise.resolve([])).catch(() => []), h = hw.find(x => String(x.id) === String(id) && x.qids);
    if (!h) { m.append(bar('Class test'), el('section', { class: 'card swempty' }, icTile('school', 4), el('h2', {}, 'This class test is not open'), el('p', {}, 'It may have been removed by your teacher, or its date has passed.'), el('a', { class: 'btn primary', href: '#home' }, 'Back to the dashboard'))); return; }
    try { if (Core.STAGE !== h.course) await Core.switchStage(h.course); if (Core.UNO !== h.unit) await Core.switchUnit(h.unit); } catch (e) { m.append(el('section', { class: 'card' }, el('p', {}, errText(e)))); return; }
    C = Core.C; st = Core.cur(); if (location.hash !== '#ctest-' + id) return;
    const all = C.sections.flatMap(s => ['req', 'prac', 'adv'].flatMap(k => s[k] || [])), qs = h.qids.map(x => all.find(q => q.id === x)).filter(Boolean);
    const recs = qs.map(q => (st.items[q.id] = st.items[q.id] || { tries: 0 })), result = el('div', { 'aria-live': 'polite' });
    const right = r => !!r.ok && (r.tries || 1) <= 1;
    const prog = el('div', { class: 'tgprog', 'aria-hidden': 'true' }, ...recs.map(r => el('span', { class: r.done ? (right(r) ? 'ok' : 'no') : '' })));
    m.append(bar('Class test'), el('section', { class: 'dtest tghead' }, el('div', { class: 'blob drift', 'aria-hidden': 'true' }), el('div', { class: 'dtest-h' }, el('span', { class: 'wobble' }, icTile('school', 4)), el('b', {}, h.title)),
      el('p', {}, `Unit ${h.unit}: ${C.unit.title} · ${qs.length} questions · by ${new Date(h.due + 'T00:00:00').toLocaleDateString('en-GB', { day: 'numeric', month: 'short' })}. Your teacher sees how many you get right first time.`), prog));
    const finish = () => { if (!recs.every(r => r.done)) return; const n = recs.filter(right).length, pct = Math.round(n / recs.length * 100); result.innerHTML = '';
      result.append(el('section', { class: 'card endcard ' + (pct >= 75 ? 'good' : ''), id: 'ctestResult' }, el('div', { class: 'endbig' }, countUp(el('b', {}, '0'), n), el('span', {}, `/ ${recs.length}`)),
        el('h2', {}, `${pct}% right first time.`), el('p', {}, 'Your teacher can see your score. Well done for finishing!'), el('div', { class: 'btnrow' }, el('a', { class: 'btn primary', href: '#home' }, 'Back to the dashboard'))));
      if (pct >= 75) confetti(); };
    qs.forEach((q, i) => { const card = el('div', { class: 'qcard revq' }); m.append(el('section', { class: 'card tgq', style: `--d:${Math.min(i, 3)}` }, el('p', { class: 'tgsrc' }, el('b', {}, `${i + 1}/${qs.length}`)), card));
      QE.practice(q, card, { rec: recs[i], free: Core.banked(st, q.id, recs[i]), seed: st.id, onCheck: onCheck(card, q, recs[i]), save: () => Core.persist(), onDone: () => { recs[i].done = true; prog.children[i].className = right(recs[i]) ? 'ok' : 'no'; Core.persist(); finish(); } }); });
    m.append(result); finish();
  }
  async function viewReview() {
    const m = $main(); if (Core.freeMode()) { m.append(guestWall('Review cards come with the full course')); return; }
    const rev = revNow(), T = SC.day(), keys = SC.dueToday(rev, myCards(rev), T);
    const prog = el('div', { class: 'tgprog', 'aria-hidden': 'true' }, ...keys.map(() => el('span'))), count = el('b', { id: 'revCount' });
    m.append(bar('Review cards'), el('div', { class: 'revwrap' },
      el('header', { class: 'revhead' }, el('h1', {}, 'Review cards'), count),
      keys.length ? prog : null,
      el('p', { class: 'muted revintro' }, 'Questions you found hard and words you are still learning come back after 1, 3, 7, 16 and 35 days. Get one right and it waits longer; miss it and it comes back tomorrow.')));
    const host = el('div', { id: 'revHost' }); m.querySelector('.revwrap').append(host);
    let i = 0, right = 0;
    const save = (k, ok) => { if (ok) right++; rev[k] = SC.grade(rev[k], ok, T); rev._r = T; saveRev(rev); const L = host.querySelector('.revstep'); if (L) L.replaceWith(stepEl(rev[k].b)); prog.children[i - 1] && (prog.children[i - 1].className = ok ? 'ok' : 'no'); return rev[k]; };
    const stepEl = b => el('span', { class: 'revstep' }, el('small', {}, !b ? 'New card' : b > 5 ? 'Learnt' : `Step ${b} of 5`), ladder(b || 0, !b ? 'New card' : `Step ${Math.min(b, 5)} of 5`));
    const after = c => el('p', { class: 'revnext' }, c.b > 5 ? 'Learnt – this card is finished.' : c.b === 1 && c.d === T + 1 ? 'Back tomorrow.' : `Back in ${SC.GAP[c.b]} days.`);
    const shell = (src, b, ...kids) => el('div', { class: 'revstack' + (keys.length - i > 0 ? ' more' : '') },
      el('section', { class: 'card revcard' }, el('div', { class: 'revtop' }, src, stepEl(b)), ...kids));
    const leave = () => { const c = host.firstChild; if (!c || matchMedia('(prefers-reduced-motion: reduce)').matches) return next(); c.classList.add('out'); setTimeout(next, 320); };   // the card slides off the pile
    const next = async () => {
      host.innerHTML = '';
      if (i >= keys.length) { count.textContent = '';
        const soon = Object.entries(rev).filter(([k, c]) => !k.startsWith('_') && c.b <= 5 && c.d === T + 1).length;
        host.append(el('section', { class: 'card endcard' + (keys.length && right === keys.length ? ' good' : ''), id: 'revDone' },
          keys.length ? el('div', { class: 'endbig' }, countUp(el('b', {}, '0'), right), el('span', {}, `/ ${keys.length}`)) : icTile('circle-check', 0),
          el('h2', {}, keys.length ? `${right} of ${keys.length} right.` : 'All caught up.'), el('p', {}, 'No more cards today – come back tomorrow.'),
          soon ? el('p', { class: 'muted' }, soon === 1 ? '1 card is waiting for tomorrow.' : `${soon} cards are waiting for tomorrow.`) : null,
          el('a', { class: 'btn primary', href: '#home' }, 'Back to the dashboard')));
        if (keys.length && right === keys.length) confetti(); return; }
      const k = keys[i++], [kind, a, b] = k.split('|'), box0 = (rev[k] || {}).b || 0; count.textContent = `Card ${i} of ${keys.length}`;
      if (kind === 'w') {
        const w = Words.list().find(x => x.w.toLowerCase() === b); if (!w) return next();
        const flip = el('div', { class: 'flip' }), front = el('div', { class: 'face front' }, el('span', { class: 'emo', 'aria-hidden': 'true' }, w.emoji || '🔤'), el('b', { class: 'revword' }, w.w),
          (() => { const sb = el('button', { type: 'button', class: 'revsay', 'aria-label': 'Listen', onclick: () => { sb.classList.remove('on'); void sb.offsetWidth; sb.classList.add('on'); Words.say(w); } }); sb.append(AtomicIcons.ic('volume')); return sb; })());
        const choose = ok => { const c = save(k, ok); back.querySelector('.btnrow').replaceWith(after(c)); setTimeout(leave, 900); };
        const back = el('div', { class: 'face back', hidden: true }, el('b', { class: 'revword sm' }, w.w), el('p', { class: 'revdef' }, w.def || ''), w.note ? el('p', { class: 'muted' }, w.note) : null,
          el('div', { class: 'btnrow' }, el('button', { type: 'button', class: 'btn ghost', id: 'revNot', onclick: () => choose(false) }, 'Not yet'), el('button', { type: 'button', class: 'btn gold', id: 'revKnew', onclick: () => choose(true) }, 'I knew it')));
        const show = el('button', { type: 'button', class: 'btn primary', id: 'revShow', onclick: () => { flip.classList.add('on'); back.hidden = false; show.remove(); setTimeout(() => { front.hidden = true; back.querySelector('#revKnew').focus(); }, 260); } }, 'Show the meaning');   // the card turns over
        flip.append(front, back);
        host.append(shell(el('span', { class: 'revsrc' }, icTile('notebook', 1), 'My word book'), box0, flip, show));
        return;
      }
      let q = null; try { q = qIn(await packOf(a), b); } catch (e) { }
      if (!q || !markable(q)) { rev[k] = { b: 6, d: 0 }; saveRev(rev); return next(); }   // the question was changed or cannot be marked here: the card retires
      const u = unitOf(a) || {}, rec = { tries: 0 }, qhost = el('div', { class: 'qcard revq' });
      const sh = shell(el('span', { class: 'revsrc' }, u.n ? unitIcon(u.n) : null, u.n ? `Unit ${u.n}` : '', ' ', el('small', {}, u.t || '')), box0, qhost); host.append(sh);
      QE.practice(q, qhost, { rec, free: true, seed: st.id + 'rev', onCheck: onCheck(sh.firstChild, q, rec), save: () => { }, onDone: () => { if (rec.graded) return; rec.graded = true; const c = save(k, !!rec.ok && rec.tries === 1);
        sh.firstChild.append(el('div', { class: 'revfoot' }, after(c), el('button', { type: 'button', class: 'btn primary', id: 'revNext', onclick: leave }, i >= keys.length ? 'Finish' : 'Next card'))); } });
    };
    next();
  }
  // the link in every weekly e-mail: switches reports off after one click (a click, so mail scanners that open links do not)
  function viewUnsub(token) {
    const out = el('p', { 'aria-live': 'polite' });
    $main().append(narrow(el('h1', {}, 'Weekly report e-mails'), el('p', {}, 'Stop the weekly progress e-mails for this learner? / Ngừng nhận email báo cáo hằng tuần?'),
      el('button', { class: 'btn primary', type: 'button', id: 'unsubBtn', onclick: async ev => { ev.target.disabled = true;
        try { const ok = await Backend.reportUnsubscribe(token); out.textContent = ok ? 'Done – no more weekly reports. You can switch them on again in Settings. / Đã ngừng gửi. Bật lại được trong Cài đặt.' : 'This link is not valid any more.'; }
        catch (x) { ev.target.disabled = false; out.textContent = 'Something went wrong. Please try again.'; } } }, 'Stop the weekly e-mails'), out));
  }
  const statTile = (ic, big, small) => el('div', { class: 'tile', style: 'cursor:default' }, el('span', { class: 'ti' }, ic), el('b', {}, big), el('small', {}, small));
  function levelCards() {
    return el('div', { class: 'levelcards' }, el('div', { class: 'card lift' }, el('span', { class: 'lv' }, '7–9'), el('span', {}, el('b', { class: 'lex' }, 'Lower Secondary'), el('br'), el('small', { class: 'muted' }, `Checkpoint · Cambridge ${Core.stageName(Core.STAGE)} open now`))),
      el('div', { class: 'card off' }, el('span', { class: 'lv' }, 'IG'), el('span', {}, el('b', { class: 'lex' }, 'Cambridge IGCSE'), el('br'), el('small', { class: 'muted' }, 'Coming soon')), el('span', { class: 'lockicon' }, svgI(I.lock, 20, '#8B98AB', 2))),
      el('div', { class: 'card off' }, el('span', { class: 'lv' }, 'A'), el('span', {}, el('b', { class: 'lex' }, 'AS & A Level'), el('br'), el('small', { class: 'muted' }, 'Coming soon')), el('span', { class: 'lockicon' }, svgI(I.lock, 20, '#8B98AB', 2))));
  }
  function cellLens() {
    const on = el('div', { class: 'onion' }); for (let i = 0; i < 42; i++) on.append(el('span', { style: Math.floor(i / 6) % 2 ? 'margin-left:-12px' : '' }));
    return el('div', { class: 'cellview', 'aria-hidden': 'true' }, el('div', { class: 'ring' }), el('div', { class: 'lens' }, on), el('span', { class: 'mag' }, '×400'));
  }

  /* ---------- course page: learning path ---------- */
  // ---- unit page (Design v4) ----
  const ceil5 = m => Math.max(5, Math.ceil(m / 5) * 5);
  function secEst(s) {   // share of the unit estimate, weighted by video length; rounded up to 5 min
    const K = 600, tot = C.sections.reduce((a, x) => a + x.video.dur + K, 0), est = C.est || Core.estMinutes(Core.UNO);
    return ceil5(est * (s.video.dur + K) / tot);
  }
  const minTxt = m => m >= 60 ? `${Math.floor(m / 60)} h${m % 60 ? ' ' + (m % 60) + ' min' : ''}` : `${m} min`;
  // ESL: a lesson's grammar target – its rule (the method box of the lesson), the explanation already inside the lesson video (played as a segment, no new video) and its practice questions
  const GEN_SK = new Set(['Knowledge', 'Listening', 'Reasoning', 'Speaking', 'Vocabulary', 'Writing', 'Reading', 'Spelling']);
  const isGramQ = q => !(q.listen || q.segs) && ((q.tap && q.tap.part === 'gram') || q.skill === 'Use of English' || (typeof q.skill === 'string' && !GEN_SK.has(q.skill)) || /^Choose the word that fits/.test(q.prompt || ''));   // a listening question is counted as listening, whatever its topic
  const GR_END = /^(What we learned today|Key points|Remember|Your turn|Listen and point|All our words|Today we learned)/;
  function gramOf(s) {
    if (!Core.IS_ESL || !s) return null;
    if (Core.TAP && (s.grq || []).length) {   // Stages 1–2: the grammar round of the lesson, its own grammar video (gv), else the lesson video's grammar part
      const t = s.grq[0].tap || {}, mb2 = (Array.isArray(s.lesson) ? s.lesson : []).find(b => b.k === 'method'), ch2 = (s.lv && s.lv.chapters) || [];
      const i2 = s.gv ? -1 : mb2 ? ch2.findIndex(c => c[1] === mb2.t) : -1, j2 = i2 >= 0 ? ch2.findIndex((c, k) => k > i2 && GR_END.test(c[1])) : -1;
      return { name: t.rule, rule: t.why || '', ex: t.ex ? [t.ex] : [], v: s.gv || s.lv, from: s.gv ? 0 : i2 >= 0 ? ch2[i2][0] : null, to: s.gv ? s.gv.dur : i2 >= 0 ? (j2 >= 0 ? ch2[j2][0] : s.lv.dur) : null, qs: s.grq, kid: true };
    }
    const mb = (Array.isArray(s.lesson) ? s.lesson : []).find(b => b.k === 'method'), ch = (s.lv && s.lv.chapters) || [];
    let i = ch.findIndex(c => c[1] === 'What it means');   // Stages 6–9
    if (i < 0 && mb) i = ch.findIndex(c => c[1] === mb.t);   // Stage 2: the chapter named after the pattern
    if (i < 0) { const r = ch.findIndex(c => /^Read along/.test(c[1])); i = r >= 0 && r + 1 < ch.length ? r + 1 : -1; }   // Stages 3–5: the chapter after the read-along
    const j = i >= 0 ? ch.findIndex((c, k) => k > i && GR_END.test(c[1])) : -1;
    const qs = [...new Set(['req', 'prac', 'adv', 'more'].flatMap(k => s[k] || []))].filter(isGramQ);
    const name = mb ? mb.t : i >= 0 ? ch[i][1] : null;
    if (!name || !qs.length) return null;
    return { name, rule: mb ? mb.p[0] : '', ex: mb ? mb.p.slice(1).map(x => x.replace(/^Example:\s*/, '')) : [], from: i >= 0 ? ch[i][0] : null, to: i >= 0 ? (j >= 0 ? ch[j][0] : s.lv.dur) : null, qs };
  }
  // 81 films were made for an older lesson list and name another lesson (s.lv.cover, written by tools/film_cover.py; the film itself is not changed): the name of this lesson stands over
  // the one in the picture. whole: the whole film plays here, so its greeting and its last sentence, which say the other number, are left out. box: the element round the film (FILM-END-01)
  function coverFilm(v, box, s, whole) {
    const c = s.lv && s.lv.cover; if (!c) return;
    const head = el('div', { class: 'filmhead' + (c.old ? ' old' : ''), 'aria-hidden': 'true' }, el('span', {}, `Lesson ${s.id} · ${s.title}`)); box.classList.add('filmbox'); box.append(head);
    const place = () => { const r = v.getBoundingClientRect(), b = box.getBoundingClientRect(), W = v.clientWidth, H = v.clientHeight, w = Math.min(W, H * 16 / 9), h = w * 9 / 16;   // the picture is smaller than its box in full screen, and by the frame
      Object.assign(head.style, { left: r.left + v.clientLeft - b.left - box.clientLeft + (W - w) / 2 + w * 0.4 + 'px', top: r.top + v.clientTop - b.top - box.clientTop + (H - h) / 2 + 'px', width: w * 0.6 + 'px', height: h * (c.old ? 0.105 : 0.072) + 'px', fontSize: h * 0.0255 + 'px' }); };
    if (window.ResizeObserver) new ResizeObserver(place).observe(v); ['loadedmetadata', 'play'].forEach(e => v.addEventListener(e, place)); place();
    if (!whole) return;
    const start = () => { if (v.currentTime < c.from - 0.05) v.currentTime = c.from; };
    v.addEventListener('loadedmetadata', start); v.addEventListener('seeking', start);
    v.addEventListener('play', () => { if (v.currentTime >= c.to - 0.1) v.currentTime = c.from; }); v.addEventListener('timeupdate', () => { if (!v.paused && v.currentTime >= c.to) { v.pause(); v.currentTime = c.to - 0.05; } });   // back, for its last line has begun to show
  }
  // the grammar part of the lesson video, played on the page from its start to its end; the place is remembered per lesson
  function gramVideo(s, g) {
    const V = g.v || s.lv; st.grpos = st.grpos || {};
    const v = el('video', { controls: true, playsinline: true, preload: 'metadata', poster: V.poster || null, 'aria-label': g.label || `Grammar video: ${g.name}`, style: 'width:100%;border-radius:12px;background:#000' });
    const cap = el('p', { class: 'cap', style: 'margin:6px 0 0', hidden: !!V.burned }); let last = 0;
    const load = () => setVideo(v, V, `#t=${g.from},${g.to}`), gone = pageRetry(v, load, 'film'); load();
    v.addEventListener('loadedmetadata', () => { const p = st.grpos[s.id]; v.currentTime = p > g.from && p < g.to - 1 ? p : g.from; });
    v.addEventListener('timeupdate', () => { const t = v.currentTime;
      if (t >= g.to) { v.pause(); v.currentTime = g.from; st.grpos[s.id] = g.from; Core.persist(); return; }
      if (Math.abs(t - last) > 3) { last = t; st.grpos[s.id] = t; Core.persist(); }
      const c = (V.captions || []).filter(x => x[0] <= t + 0.05).pop(); cap.textContent = V.burned || !c || c[0] < g.from ? '' : c[1]; });
    const box = el('div', {}, v); if (V === s.lv) coverFilm(v, box, s);
    return el('div', { class: 'grvid' }, box, gone, cap, g.kid ? null : el('small', { class: 'muted' }, `From the lesson ${s.id} video · ${fmt(g.from)}–${fmt(g.to)}`));
  }
  function gramPanel(s, g, open) {
    return el('details', { class: 'card rdbox grbox', id: 'grPanel', open: open ? '' : null }, el('summary', {}, el('b', {}, `Grammar · ${g.name}`)),
      g.from != null ? gramVideo(s, g) : null,
      g.rule ? el('p', { style: 'font-size:17px;margin:10px 0 6px' }, g.rule) : null,
      g.ex.length ? el('ul', { style: 'margin:0 0 6px;padding-left:20px' }, ...g.ex.map(x => el('li', {}, x))) : null);
  }
  function learningPath() {
    const box = el('div', { class: 'path4', style: 'display:flex;flex-direction:column;gap:16px' }); box.append(el('span', { class: 'pathtab' }, el('b', {}, String(C.sections.length)), ` topic${C.sections.length === 1 ? '' : 's'} in unit`));
    C.sections.forEach(s => {
      const lock = Core.secLock(st, s), done = Core.secDone(st, s), vd = Core.videoDone(st, s), vs = Core.vstate(st, s.id);
      const reqDone = Core.reqDone(st, s);
      const P4 = lp(s), pracDone = P4.done;
      const ansStops = s.stops.filter(x => Core.stopDone(st, s.id, x)).length;
      const started = vd || ansStops || reqDone || pracDone;
      const state = lock ? 'lock' : done ? 'done' : started ? 'go' : 'new';
      const tile = (cls, ic, name, sub, href, locked, extra) => el('a', { class: 'u4tile ' + cls, href: locked ? null : href, 'aria-disabled': locked ? 'true' : null, style: locked ? 'opacity:.55;pointer-events:none' : null }, el('i', {}, ...AtomicIcons.swap(ic, / go\b/.test(' ' + cls))), el('span', {}, el('b', {}, name), el('small', {}, sub), extra || null));
      const vlen = Core.isRead(s) ? `about ${Math.max(5, Math.round(s.video.dur / 60))} min · ${s.stops.length} check questions` : `${fmt(s.video.dur)} · ${s.stops.length} pause questions`;
      const tiles = el('div', { class: 'u4tiles' },
        tile(vd ? 'ok' : ansStops ? 'go' : '', Core.isRead(s) ? '📖' : '▶', Core.isRead(s) ? 'Read the lesson' : 'Watch', vd ? vlen + ' ✓' : ansStops ? `${ansStops} of ${s.stops.length} pauses · ${fmt(vs.pos || 0)}` : vlen, '#v-' + R(s.id), !!lock),
        tile(reqDone === s.req.length ? 'ok' : reqDone || pracDone ? 'go' : '', reqDone === s.req.length ? '✓' : s.vocab ? (C.unit.young ? '🎧' : '🎤') : '✎', s.vocab ? (C.unit.young ? 'Listen & practice' : 'Listen, say & practice') : 'Practice', FOUR() ? `${pracDone}/${P4.total} in 4 levels · ${reqDone}/${s.req.length} required` : `${pracDone}/${s.prac.length} · ${reqDone}/${s.req.length} Core`, '#ex-' + R(s.id), !!lock || !vd, reqDone && reqDone < s.req.length ? el('span', { class: 'u4mini' }, el('i', { style: `width:${reqDone / s.req.length * 100}%` })) : null),
        (() => { const g = gramOf(s); if (!g) return null; const d = g.qs.filter(q => (st.items[q.id] || {}).done).length; return tile(d === g.qs.length ? 'ok' : d ? 'go' : '', '🔤', 'Grammar', `${g.name} · ${d}/${g.qs.length}`, '#gr-' + R(s.id), !!lock); })(),
        s.lab ? (() => { const L = (st.labs || {})[s.id] || {}; const vdn = !!(L.v || {}).done, hdn = !!(L.h || {}).done; return tile(vdn && hdn ? 'ok' : vdn || hdn ? 'go' : '', '🧪', 'Experiment', vdn && hdn ? 'Lab + home ✓' : vdn ? 'Lab ✓ · try it at home' : 'Virtual lab + at home', '#lab-' + R(s.id), !!lock); })()
          : Core.TAP ? null : tile(st.ws.includes(s.id) ? 'ok' : '', '🖨', 'Worksheet', st.ws.includes(s.id) ? 'Printed' : 'Print only', '#ws-' + R(s.id), !!lock),
        Core.IS_ESL ? (() => { const sp = (st.speak || {})[s.id]; return tile(sp ? 'ok' : '', '🎤', 'Speaking', sp ? `${sp.n} talk${sp.n === 1 ? '' : 's'} · best ${'★'.repeat(sp.best)}` : 'Talk with the tutor', '#sp-' + R(s.id), !!lock); })() : null,
        secGameWords(s).length ? (() => { const gg = (st.games || {})[s.id]; return tile(gg ? 'ok' : '', '🎮', 'Word games', gg ? `${gg.n} played · best ${gg.best}` : `5 games · ${secGameWords(s).length} words`, '#gm-' + R(s.id), !!lock); })() : null);
      const pill = { lock: ['lock', '🔒 Locked'], done: ['ok', 'Completed'], go: ['go', 'In progress'], new: ['no', 'Not started'] }[state];
      const btn = lock ? (lock.paywall ? el('a', { class: 'btn small gold', href: '#' + lock.route }, lock.guest ? 'Sign up free' : 'See plans') : null)
        : done ? el('a', { class: 'btn small ghost', href: '#v-' + R(s.id) }, `Review ${s.id}`)
          : el('a', { class: 'btn small ' + (state === 'go' ? 'primary' : ''), href: vd ? '#ex-' + R(s.id) : '#v-' + R(s.id) }, vd ? `Continue practice ${s.id}` : vs.pos > 1 ? `Resume at ${fmt(vs.pos)}` : `Start ${s.id}`, el('span', { class: 'arr' }, ' →'));
      box.append(el('article', { class: 'u4topic' + (state === 'done' ? ' done' : state === 'go' ? ' cur' : ''), id: 'topic-' + R(s.id) },
        el('div', { class: 'u4num' }, done ? '✓' : s.id),
        el('div', {}, el('div', { class: 'u4tt' }, el('div', {}, el('p', { class: 'eyebrow', style: 'margin:0' }, 'Topic ' + s.id), el('h3', {}, s.title)), el('span', { class: 'u4st ' + pill[0] }, pill[1])),
          el('p', { class: 'd' }, lock ? '🔒 ' + lock.reason : s.objs.map(o => C.objectives[o].t).join(' ')),
          FOUR() && !lock ? el('p', { class: 'u4rule muted' }, PracticeLevels.rule(P4)) : null, tiles, el('div', { class: 'u4foot' }, el('span', {}, `≈ ${minTxt(secEst(s))}`), btn))));
    });
    return box;
  }
  function examBlock() {
    const ts = Core.testState(st), totalReq = C.sections.reduce((a, s) => a + Core.reqDone(st, s), 0);
    const res = (st.results || {})[Core.UNIT], pct = res ? Math.round(res.first_pass_pct || res.pct || 0) : null;
    const fact = (b, t) => el('div', {}, el('b', {}, b), el('span', {}, t));
    const btn = ts.state === 'guest' ? el('a', { class: 'btn gold', href: '#signup' }, 'Sign up free to take the test')
      : ts.state === 'paywall' ? el('a', { class: 'btn gold', href: '#plans' }, `Buy Cambridge ${Core.stageName(Core.STAGE)} to take the test`)
        : el('a', { class: 'btn gold', href: ts.state === 'passed' ? '#result' : '#test' }, ts.state === 'locked' ? 'See what\'s missing' : ts.state === 'passed' ? 'See results' : 'Enter the exam room');
    const passed = ts.state === 'passed';
    return el('section', { class: 'u4exam', id: 'unitTestCard' },
      el('div', {}, el('p', { class: 'eyebrow', style: 'margin:0' }, passed ? 'Final step · passed' : 'Final step · exam room'), el('h3', {}, `Unit Test ${Core.UNO} — ${C.unit.title}`),
        el('p', { style: 'margin:0' }, passed ? 'You passed this Unit Test. You can sit it again to practice – your first pass is what counts.'
          : Core.unitOpen(Core.UNIT) ? (document.body.classList.contains('plain') ? 'Open now.' : 'Open now (test phase).') + ' A timed paper in the exam room – the clock keeps running if you leave the page, and the paper is handed in automatically at 0:00.'
            : `Opens when every ${C.sections[0] && C.sections[0].lesson ? 'lesson' : 'video'} and ${REQW()} question is done (${totalReq} of ${C.sections.reduce((a, s) => a + s.req.length, 0)} ${REQW()} done). The clock keeps running if you leave the page.`),
        el('div', { class: 'u4facts' }, passed && pct != null ? fact(pct + '%', 'your score') : null, fact(TestRules.UNIT_MINUTES + ' min', 'time allowed'), fact('> 70%', 'to pass'), (document.body.classList.contains('plain') ? null : fact('+100 XP', passed ? 'earned' : 'when you pass')))),
      el('div', { class: 'u4clk' }, el('div', { style: passed ? 'color:#7FD3A1' : '' }, passed ? '✓ Passed' : `${TestRules.UNIT_MINUTES}:00`), el('span', {}, passed ? '' : ts.state === 'locked' ? 'Not open yet' : 'Ready when you are'), btn));
  }
  function viewUnit() {
    const m = $main(); const nx = Core.nextActivity(st);
    const meta = Core.INDEX.units.find(u => u.n === Core.UNO) || {}; const art = window.UnitArt ? UnitArt(Core.STAGE === 7 ? Core.UNO : 0, Core.STAGE >= 20 ? 'ESL:' : Core.IS_MATHS ? 'Maths:' + (meta.strand || '') : meta.strand) : { svg: '', tag: '' };
    const nobj = Object.keys(C.objectives).length, sec = Object.keys(C.objectives).filter(objSecure).length, pct = unitPct();
    const studied = Core.unitSeconds(Core.UNO);
    const crumbs4 = el('nav', { class: 'u4crumbs', 'aria-label': 'Breadcrumb' }, el('a', { href: '#home' }, 'Dashboard'), el('span', {}, '›'), el('a', { href: '#level' }, 'Cambridge ' + Core.levelName(Core.STAGE)), el('span', {}, '›'),
      el('a', { href: `#stage-${Core.STAGE}` }, el('b', { class: 'cam' }, 'Cambridge'), ` ${Core.stageName(Core.STAGE)}`), el('span', {}, '›'), el('a', { href: '#u-' + Core.UNO, 'aria-current': 'page' }, el('b', {}, `Unit ${Core.UNO} · ${C.unit.title}`)));
    const heroS = el('section', { class: 'u4hero' }, el('div', { class: 'u4hero-in' },
      el('div', {}, crumbs4,
        el('div', { class: 'u4kick' }, el('span', { class: 'stagetag' }, el('span', {}, 'Cambridge'), el('span', {}, `${Core.stageName(Core.STAGE)}`)), el('span', { class: 't' }, `Unit ${Core.UNO} of ${Core.unitCount()} · ${C.unit.strandShort || ''}`)),
        el('h1', {}, C.unit.title), el('p', { class: 'lead' }, C.unit.blurb || ''),
        el('div', { class: 'u4facts', id: 'unitHours' }, el('div', {}, el('b', {}, `≈ ${estH(C.est || Core.estMinutes(Core.UNO))}`), el('span', {}, 'estimated time')),
          el('div', {}, el('b', {}, hrs(studied)), el('span', {}, Core.passed(st) ? 'completed in' : 'studied so far')),
          el('div', {}, el('b', {}, `${sec} / ${nobj}`), el('span', {}, 'objectives secure'))),
        el('div', { class: 'u4prog' }, el('div', { class: 'top2' }, el('span', {}, 'Unit progress'), el('span', {}, pct + '%')), el('div', { class: 'pbar' + (pct === 100 ? ' ok' : '') }, el('i', { style: `width:${pct}%` }))),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn navy', type: 'button', onclick: () => goNext(nx) }, '▶ ' + nx.label), el('a', { class: 'btn', href: '#map' }, 'Open the concept map')),
        el('nav', { class: 'unav', 'aria-label': 'Units' },
          Core.UNO > 1 ? el('a', { class: 'btn small', href: '#u-' + (Core.UNO - 1), id: 'prevUnit' }, '← Previous unit') : null,
          Core.UNO < Core.unitCount() ? el('a', { class: 'btn small', href: '#u-' + (Core.UNO + 1), id: 'nextUnit' }, 'Next unit →') : null,
          el('a', { class: 'btn small', href: '#stage-' + Core.STAGE, id: 'allUnits' }, 'View all units')),
        Core.unitOpen(Core.UNIT) ? el('span', { class: 'opentag', style: 'margin-top:10px;display:inline-block' }, document.body.classList.contains('plain') ? 'All lessons open · work in any order' : 'All topics open (test phase)') : null),
      el('div', { class: 'u4art', 'aria-hidden': 'true' }, el('div', { class: 'lens2', html: `<svg viewBox="0 0 380 380">${art.svg}</svg>` }), el('span', { class: 'tag' }, art.tag),
        el('div', { class: 'float' }, el('i', {}, Core.passed(st) ? '🏆' : '▶'), el('div', {}, el('b', {}, Core.passed(st) ? 'Unit passed' : 'Next up'), nx.label)))));
    document.getElementById('wrap').before(heroS);
    const UW = window.Islands && Islands.world(Core.STAGE);
    if (UW) m.append(el('a', { class: 'card ujourney', href: '#stage-' + Core.STAGE, id: 'unitJourney' }, el('span', { class: 'tjic', html: `<svg viewBox="-50 -45 100 70" width="64" aria-hidden="true">${Islands.turtle(1, UW)}</svg>` }),
      el('span', {}, el('small', { class: 'eyebrow' }, 'Your journey'), el('b', {}, UW.title), el('span', { class: 'muted' }, ` · Unit ${Core.UNO} is one stop on the map`)), el('span', { class: 'btn small gold' }, '🗺 Open the map')));
    m.append(...[tocBtn(), el('div', { class: 'u4head' }, el('div', {}, el('p', { class: 'eyebrow', style: 'margin:0' }, `Cambridge ${Core.stageName(Core.STAGE)} · Unit ${Core.UNO}`), el('h2', {}, 'Your learning path')),
      el('div', { class: 'u4steps' }, ...(Core.TAP ? ['1 Watch', '2 Practice', '3 Word games', '4 Unit Test'] : C.unit.tiny && !C.unit.esl ? ['1 Read the lesson', '2 Practice', '3 Word games', '4 Unit Test'] : Core.IS_PRIMARY ? (Core.stageNo(Core.STAGE) <= 5 ? ['1 Watch', C.unit.young ? '2 Listen & practice' : '2 Listen & say', '3 Experiment', '4 Word games', '5 Unit Test'] : ['1 Watch', '2 Listen & say', '3 Experiment', '4 Unit Test']) : [C.unit.read ? '0 Read first' : null, Core.isRead(C.sections[0] || {}) ? '1 Read the lesson' : '1 Watch', '2 Practice', '3 Worksheet', '4 Unit Test'].filter(Boolean)).map(t => el('span', {}, t)))),
      C.unit.read ? el('section', { class: 'card readfirst', id: 'readFirst' }, el('div', { class: 'rfico', 'aria-hidden': 'true' }, '📘'),
        el('div', {}, el('p', { class: 'eyebrow', style: 'margin:0' }, Core.IS_MATHS ? 'Read before the lesson' : Core.STAGE >= 3 && Core.STAGE <= 9 ? 'Notes, practice and experiment' : 'Read before you watch'), el('h3', { style: 'margin:2px 0 4px' }, Core.STAGE >= 3 && Core.STAGE <= 9 ? `Unit ${Core.UNO} lesson book (PDF)` : `Unit ${Core.UNO} pre-reading pack (PDF)`),
          el('p', { class: 'muted', style: 'margin:0' }, Core.IS_MATHS ? 'The key ideas, methods and worked examples of every section, with “Try it” questions. Print it or read it before you start the unit.' : Core.STAGE >= 3 && Core.STAGE <= 9 ? 'The same lesson notes as “Read the lesson”, with words to know, practice on paper (answers at the back) and the unit experiment worksheet. Print it or keep it for revision.' : 'The key ideas of each video, the key words and “Think first” questions. Read a section before you watch its video.')),
        readLock() ? el('div', { class: 'btnrow', style: 'margin:0', id: 'readLocked' }, el('span', { class: 'muted' }, '🔒 ' + (readLock().guest ? 'Create a free account to read the notes and download the PDF.' : readLock().reason)), el('a', { class: 'btn small gold', href: '#' + readLock().route }, readLock().guest ? 'Sign up free' : 'See plans'))
          : el('div', { class: 'btnrow', style: 'margin:0' }, hasNotes() ? el('button', { class: 'btn primary small', type: 'button', id: 'readSite', onclick: () => openReader(C.sections[0].id) }, '📖 Read on screen') : null,
          el('a', { class: 'btn small', id: 'readPdf', href: C.unit.read, target: '_blank', rel: 'noopener', download: '', onclick: () => Backend.track('read_pdf', { learner: st.id, unit: Core.UNIT }) }, '⬇ Download PDF'))) : null,
      learningPath(), examBlock(), Core.IS_MATHS ? challengeCard() : null].filter(Boolean));
    m.append(el('div', { class: 'u4two' },
      el('section', { class: 'card' }, el('h2', { style: 'margin:0;font-size:22px' }, 'What you will learn'), el('span', { class: 'muted' }, `${sec} of ${nobj} secure`),
        el('ul', { class: 'u4objs objs' }, ...Object.entries(C.objectives).map(([k, o]) => el('li', { class: objSecure(k) ? 'ok' : '' }, o.t)))),
      el('section', { class: 'card' }, el('h2', { style: 'margin:0;font-size:22px' }, 'Concept map'), el('span', { class: 'muted' }, Core.isRead(C.sections[0] || {}) ? 'Tap a box to see its lesson and questions' : 'Tap a box to see its video and questions'),
        el('div', { class: 'u4map' }, mindmapSvg(false)), el('a', { class: 'btn small', href: '#map' }, 'Open the interactive map', el('span', { class: 'arr' }, ' →')))));
  }
  /* ---------- lesson: video with pause questions ---------- */
  let activeVideo = null;
  function viewVideo(sid, watch) {
    let s = Core.sec(sid); const m = $main(); if (!s) return go('home');
    if (s.lesson && !s.lv) return viewLesson(sid);   // a Maths lesson with a video opens on the video, the lesson to read under it (like Science)
    // a Maths lesson's video: the same check questions, asked as pause questions at the video's own times
    if (s.lv) s = Object.assign({}, s, { lesson: null, read: s.read || s.lesson, video: Object.assign({}, s.lv, { src: lvSrc(s.lv) }), captions: s.lv.captions, chapters: s.lv.chapters || [[0, s.title]], stops: s.stops.map(x => Object.assign({}, x, { t: s.lv.times[x.id], review: StudyCore.filmPart(s.lv, x.id) })) });   // Science lessons with a new video use it too
    const cut = s.lv && s.lv.cover;   // a film that names another lesson: without its greeting and last sentence. cut.of: its topic is another one too, so the words of this lesson come before it
    if (cut) s = Object.assign({}, s, { captions: s.captions.filter(c => c[0] >= cut.from - 0.05 && c[0] < cut.to), chapters: s.chapters.filter((c, i, l) => c[0] < cut.to && !(l[i + 1] && l[i + 1][0] < cut.from + 1)).map(c => [Math.max(c[0], cut.from), c[1]]),
      video: Object.assign({}, s.video, { dur: cut.to }), stops: s.stops.map(x => Object.assign({}, x, { review: [Math.max(x.review[0], cut.from), x.review[1]] })), cards: (cut.of ? [{ t: cut.from, words: true }] : []).concat(s.cards || []) });
    const lock = Core.secLock(st, s);
    subbar('', el('a', { class: 'back', href: '#u-' + Core.UNO }, `← Unit ${Core.UNO}: ${C.unit.title}`), el('span', { class: 'sep' }), el('span', { class: 'ttl' }, `Lesson ${s.id} · ${s.title}`));
    if (lock) { m.append(bar(`Section ${s.id} · Video`), lockScreen(`Section ${s.id} is locked`, lock.reason, [lock])); return; }
    const xp0 = Core.xp(st); const gchip = el('span', { class: 'gchip', html: FLAME + ` ${Core.streak(st)}-day streak` });
    document.querySelector('#sub .subbar-in').append(gchip);
    const bumpXp = () => { const e = document.getElementById('lessonXp'); if (e) e.textContent = Core.xp(st) - xp0; xpTick(); };
    st.last = { route: 'v-' + R(sid) }; Core.persist();
    const vs = Core.vstate(st, sid); const review = () => Core.videoDone(st, s);
    const v = el('video', { playsinline: true, preload: 'auto', poster: s.video.poster || null, 'aria-label': `Lesson ${s.id} video` }); activeVideo = v;
    v.addEventListener('play', () => { if (!v._started) { v._started = true; Backend.track('video_start', { learner: st.id, unit: Core.UNIT, sec: sid }); } });
    const player = el('div', { class: 'player' }, v); coverFilm(v, player, s, true);
    // the pause question is answered on the video itself (also in full screen), so young learners never have to leave the picture
    const qlayer = el('div', { class: 'qlayer', hidden: true, role: 'dialog', 'aria-modal': 'false', 'aria-label': 'Pause question' });
    const big = el('button', { class: 'bigplay', type: 'button', 'aria-label': 'Play lesson' }, svgI(I.play, 34, '#1C2A3A', 0)); fillTi(big, '#1C2A3A'); player.append(big);
    const panel = el('div', { class: 'stoppanel', 'aria-live': 'polite' });
    const ppBtn = el('button', { class: 'btn primary small pp', type: 'button', 'aria-label': 'Play' }, svgI(I.play, 16, '#fff', 0)); fillTi(ppBtn, '#fff');
    const fill = el('div', { class: 'fill' }); const track = el('div', { class: 'track', role: 'slider', tabindex: '0', 'aria-label': 'Video position', 'aria-valuemin': 0, 'aria-valuemax': Math.round(s.video.dur) }, fill);
    const time = el('span', { class: 'time' }, `0:00 / ${fmt(s.video.dur)}`);
    const pace = () => UI.speed || (Core.STAGE === 14 ? 0.8 : 1);   // Maths 4: its films speak 174 words a minute (Maths 3: 123, Maths 5: 104), so they start slower; the button still changes it
    const spd = el('button', { class: 'chip', type: 'button', 'aria-label': 'Playback speed' }, pace() + '×');
    const cc = el('button', { class: 'chip' + (UI.cc ? ' on' : ''), type: 'button', 'aria-pressed': String(UI.cc) }, 'CC');
    if (s.video.burned) cc.hidden = true;   // primary maths videos show their subtitles in the picture
    const fs = el('button', { class: 'chip', type: 'button', 'aria-label': 'Full screen' }, svgI(I.full, 16));
    const ctrl = el('div', { class: 'card ctrl' }, ppBtn, track, time, spd, cc, fs);
    const capP = el('p', { class: 'cap', hidden: !UI.cc || !!s.video.burned }); const capT = el('span'); capP.append(el('b', {}, 'Narrator: '), capT);
    // the film's link comes from the gate, its length with the first bytes. Until a picture moves the player says "Loading"; a film that does not come says why (PLAYER-STUCK-01).
    // After 12 s it offers another try or the way back, and goes on waiting (PLAYER-SLOW-01). ask: the request on its way · live: the picture moves
    let lost = null, slow = false, live = false, ask = null, clock = 0, put = false; const has = () => put && v.duration > 0, vnote = el('div', { class: 'vnote', role: 'status', hidden: true }); player.append(vnote);
    const mind = () => { clearTimeout(clock); slow = false; if (!lost && (ask || (!v.paused && !live))) clock = setTimeout(() => { slow = true; syncUi(); }, 12000); };
    const seekTo = (t, step) => { if (!has()) return; if (!step) seg = null; v.currentTime = t; };   // another place ends the part that is being watched again; five seconds with an arrow key do not
    // words on the picture for a few seconds: a line of the reading that a pause question needs
    const fnotes = s.fnotes || [], fnote = el('div', { class: 'fnote', role: 'status', hidden: true }); player.append(fnote);
    const vfile = () => String(s.lv ? s.lv.src : s.video.src).split('?')[0].replace('media/mv/', '');
    // what the learner reads: only a missing answer is about the internet; a visitor cannot be asked to log in for a lesson that is open to visitors
    const faultOf = why => why === 'no answer' ? ['The film did not load.', 'Check the internet, then try again.'] : why === 'gate 401' && !isGuest() ? ['Please log in again.', 'Your login has ended. Your place in the lesson is saved.', 'Log in', async () => { if (await deviceCheck()) toLogin(); }]
      : why === 'gate 403' ? ['This film is not open in your account.', 'It belongs to a course that your account does not have.', 'See plans', () => go('plans')] : ['The film did not load.', 'The problem is on our side, not your internet. Please try again in a few minutes.'];
    function drawNote(wait) {
      const k = lost || (slow ? 'slow' : wait ? 'wait' : ''); vnote.hidden = !k; if (vnote.dataset.k === k) return; vnote.dataset.k = k; vnote.classList.toggle('soon', k === 'wait');
      if (k === 'wait') { vnote.textContent = 'Loading the film…'; return; }
      const [head, text, act, on] = slow && !lost ? ['The film is slow to load.', 'You can wait, or try again.'] : faultOf(k);
      vnote.replaceChildren(el('b', {}, head), el('span', {}, text), el('div', { class: 'btnrow' }, act ? el('button', { class: 'btn small gold', type: 'button', id: 'filmFix', onclick: on }, act) : el('button', { class: 'btn small gold', type: 'button', id: 'filmAgain', onclick: () => loadFilm(true, true) }, 'Try again'),
        el('a', { class: 'btn small', id: 'filmBack', href: '#u-' + Core.UNO }, 'Back to the lessons')));
    }
    function noFilm(why) {
      if (lost) return; lost = why; v.pause(); mind(); syncUi();
      if (Backend.logError) Backend.logError({ msg: `film ${vfile()}: ${why}`, route: location.hash.slice(1) });   // the file and the reason only: the link and the login never go into the log
    }
    function loadFilm(fresh, play) {   // fresh: ask for a new link. An answer to an earlier request is not used any more
      if (ask) ask.abort(); const me = ask = new AbortController(); lost = null; live = false; triedBlob = false; if (fresh) { delete vlinks[vfile()]; s.video.src = src0; }
      setVideo(v, s.video, '', me.signal).then(u => { if (me !== ask) return; ask = null; mind(); if (!u) return noFilm(vwhy[vfile()] || 'no link'); s.video.src = u; if (play) v.play().catch(() => { }); syncUi(); }); mind(); syncUi();
    }
    v._off = () => { if (has()) { vs.pos = v.currentTime; Core.persist(); } lost = 'left'; hush(); clearTimeout(clock); if (ask) ask.abort(); ask = null; v.removeAttribute('src'); v.load(); document.body.classList.remove('nofscroll'); };   // leaving the lesson stops the request, the download and the voice, and ends the page's own full screen (iPhone, FS-BACK-01)
    const src0 = s.video.src;
    let openStop = null, lastSave = 0, seg = null, triedBlob = false, renewed = false, on = false;   // seg: the part being watched again, { to, x } – x: the question to come back to. on: play was pressed; the browser itself stops a film whose link has run out
    player.append(qlayer);
    const wrap = el('div', { class: 'pwrap' }, cut ? el('p', { class: 'curles' }, el('b', {}, `Current lesson ${s.id}`), ` · ${s.title}`, cut.of ? el('small', {}, cut.gram ? `This film is about “${cut.of}”. Its grammar belongs to this lesson too: ${cut.gram}. The new words of lesson ${s.id} are on the card before the film; its reading is under the film.` : `This film is about “${cut.of}”: more English for Stage ${Core.STAGE % 10}. The new words of lesson ${s.id} are on the card before the film; its reading and grammar are under the film.`) : null) : null, player, ctrl);
    const lessonMain = el('section', { class: 'main' }, wrap, panel, capP);
    // on a normal page the player grows so the whole question fits without scrolling inside the video
    let qro = null; const fitQ = () => { const b = qlayer.firstChild; player.style.minHeight = ''; if (!b || isFs()) return; const need = b.scrollHeight + 46; if (need > player.clientHeight) player.style.minHeight = need + 'px'; };
    let cardOn = null; const seen = new Set();   // the extra cards of the film: each opens once per visit, when the film plays past its second. cardOn: the one on the screen
    const closeQ = () => { if (cardOn) { cardOn = null; drawSide(); } qlayer.innerHTML = ''; qlayer.hidden = true; player.classList.remove('qopen'); player.style.minHeight = ''; if (qro) { qro.disconnect(); qro = null; } };
    const near = n => { if (n) { fitQ(); n.scrollIntoView({ block: 'nearest' }); } };   // what an answer brings (its words, the way on) may lie below the edge of the screen (WAY-ON-01)
    const watchQ = () => { if (qro) qro.disconnect(); if (window.ResizeObserver && qlayer.firstChild) { qro = new ResizeObserver(() => fitQ()); qro.observe(qlayer.firstChild); } fitQ(); };
    const isFs = () => !!(document.fullscreenElement || document.webkitFullscreenElement) || wrap.classList.contains('fakefs');
    const fsIcon = () => { wrap.classList.toggle('infs', isFs()); fs.innerHTML = ''; fs.append(isFs() ? el('span', { style: 'font-weight:800;font-size:15px' }, '✕ Exit full screen') : svgI(I.full, 16)); fs.setAttribute('aria-label', isFs() ? 'Exit full screen' : 'Full screen'); };
    const readAloud = q => { try { const ss = window.speechSynthesis; if (!ss) return; ss.cancel(); const txt = [q.prompt].concat((q.options || []).map((o, i) => String.fromCharCode(65 + i) + '. ' + o.t)).join('. ').replace(/<[^>]+>/g, ' '); const vv = ss.getVoices().find(x => /en-GB/i.test(x.lang));
      txt.replace(/([.!?]['"’”]?)\s+/g, '$1\n').split('\n').forEach(z => { const u = new SpeechSynthesisUtterance(z); u.lang = 'en-GB'; u.rate = 0.85; if (vv) u.voice = vv; ss.speak(u); }); } catch (e) { } };   // one sentence at a time: a paragraph in one piece breaks off after about 15 seconds with the online voices of Chrome
    const hush = () => { try { window.speechSynthesis && speechSynthesis.cancel(); } catch (e) { } };
    // side panel: chapters / transcript / notes
    const tabsBox = el('div', { class: 'tabs', role: 'tablist', 'aria-label': 'Lesson panel' });
    const sideBody = el('div', { class: 'card', style: 'padding:14px' });
    const side = el('aside', { class: 'side' }, tabsBox, sideBody,
      el('div', { class: 'card', style: 'padding:18px 20px' }, el('b', { class: 'lex' }, 'This lesson\'s objectives'), el('ul', { style: 'margin:6px 0 0;padding-left:18px;font-size:15px' }, ...s.objs.map(o => el('li', {}, C.objectives[o].t)))),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn small', href: '#map' }, '🧠 Mind map'), Core.TAP ? null : el('a', { class: 'btn small', href: '#ws-' + R(sid) }, '📄 Worksheet'), s.read && hasNotes() && !Core.sec(sid).read ? el('button', { class: 'btn small', type: 'button', id: 'readNotes', onclick: () => openReader(sid) }, '📖 Unit notes') : null),
      el('div', { class: 'goal' }, el('span', { class: 'gi' }, svgI(I.bulb, 16, '#1C2A3A', 2)), el('span', {}, el('b', {}, 'Daily goal: '), `this video lasts ${fmt(s.video.dur)} with ${s.stops.length} pause questions – finish it to keep your streak going.`)));
    m.append(bar(`Unit ${Core.UNO} › ${s.id} › Video`), tocBtn(), el('div', { class: 'lesson' }, lessonMain, side));
    if (Core.IS_ESL && !Core.TAP && (s.vocab || []).length) m.append(wordPractice(s, st));   // English (not Stage 1, which practices in the tap room): write, use and ask with the lesson's new words
    if (s.read) m.append(sciRead(s, vs)); else if (s.pdf && s.pdf.length && s.pdf[0].kind === 'revision') m.append(docPanel(s));   // ESL 7–9: the Revision Note under the video   // under the video and its chapters, transcript, words and notes
    const drawSide = () => {   // drawn again every second and a half while the film plays: the place in the words and the keyboard's place stay
      const KEYS = 'button,[tabindex]', old = sideBody.querySelector('.trans'), top = old ? old.scrollTop : 0, here = document.activeElement, inTabs = tabsBox.contains(here), nth = sideBody.contains(here) ? [...sideBody.querySelectorAll(KEYS)].indexOf(here) : -1;
      tabsBox.innerHTML = ''; [['chapters', 'Chapters'], ['transcript', 'Transcript'], ['words', '⭐ Words'], ['notes', 'My notes']].forEach(([k, t]) => tabsBox.append(el('button', { type: 'button', role: 'tab', 'aria-selected': String(UI.side === k), class: UI.side === k ? 'on' : '', onclick: () => { UI.side = k; drawSide(); } }, t)));
      if (inTabs) tabsBox.querySelector('.on').focus({ preventScroll: true });
      sideBody.innerHTML = ''; const t = v.currentTime || 0;
      if (UI.side === 'chapters') {
        const items = s.chapters.map(c => ({ t: c[0], label: c[1], kind: 'ch' })).concat(s.stops.map((x, i) => ({ t: x.t, label: x.kind === 'say' ? `🎤 Say “${x.q.word}”` : `Pause question ${i + 1}`, kind: 'stop', x }))).sort((a, b) => a.t - b.t);
        items.forEach((c, i) => { const nextT = (items[i + 1] || { t: s.video.dur }).t; const done = c.kind === 'stop' ? Core.stopDone(st, sid, c.x) : t >= nextT - 0.2 || review(); const cur = !done && t >= c.t - 0.2;
          sideBody.append(el('button', { type: 'button', class: 'chap' + (done ? ' done' : '') + (cur ? ' cur' : '') + (c.kind === 'stop' ? ' stopq' : ''), onclick: () => seekTo(c.t + (c.kind === 'stop' ? 0 : 0.01)) },
            el('span', { class: 'dt' }, done ? '✓' : c.kind === 'stop' ? '?' : String(s.chapters.findIndex(h => h[0] === c.t) + 1)), el('span', { style: 'flex:1' }, el('b', { style: 'font-size:15px' }, c.label), el('br'), el('small', { class: 'muted' }, fmt(c.t))))); });
      } else if (UI.side === 'transcript') {
        // the first time through, the words stop at the next pause question, or at a question that may be skipped (c.was) until it is answered or passed: the line after it is often its answer
        const nx = review() ? null : next(), card = !review() && (s.cards || []).find(c => c.was && !(vs.stops[c.was] || {}).done && t <= c.t + 1 && (!seen.has(c) || c === cardOn)), end = Math.min(nx ? nx.t : Infinity, card ? card.t : Infinity);
        const lines = (s.fnotes || []).map(n => [n.from, 'On the screen: ' + n.t]).concat(s.captions).sort((a, b) => a[0] - b[0]);
        const box = el('div', { class: 'trans' }); lines.forEach((c, i) => { if (c[0] > end) return; const nt = (lines[i + 1] || [s.video.dur])[0]; const at = () => seekTo(c[0]); box.append(el('p', { class: t >= c[0] && t < nt ? 'cur' : '', role: 'button', tabindex: '0', onclick: at, onkeydown: e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); at(); } } }, el('code', {}, fmt(c[0])), ' ' + c[1])); }); sideBody.append(box, end < Infinity ? el('p', { class: 'muted', style: 'margin:8px 0 0;font-size:14px' }, 'More words open after the next ' + (card && end === card.t ? 'question: answer it or skip it.' : 'pause question.')) : '');
      } else if (UI.side === 'words') {
        sideBody.append(el('p', { class: 'muted', style: 'margin:0 0 8px;font-size:14px' }, 'Tap ☆ to keep a word in My word book, so you can practice it later.'));
        const lw = el('div', { class: 'wside' }); (s.vocab || []).forEach(vv => lw.append(el('div', { class: 'wsrow' }, el('button', { type: 'button', class: 'wsplay', 'aria-label': 'Listen: ' + vv.w, onclick: () => Words.say(vv) }, el('span', { class: 'we' }, vv.emoji || '🔤'), el('b', {}, vv.w)), Words.star(vv, sid))));
        Words.list().filter(x => x.custom && x.sec === sid).forEach(x => lw.append(el('div', { class: 'wsrow' }, el('span', { class: 'wsplay' }, el('span', { class: 'we' }, x.emoji || '📝'), el('b', {}, x.w)), el('span', { class: 'muted' }, 'my word'))));
        sideBody.append(lw, Words.addForm(sid, () => drawSide()), el('a', { class: 'btn small', href: '#words', style: 'margin-top:8px' }, `📒 Open My word book (${Words.count()})`));
      } else {
        st.notes = st.notes || {}; const ta = el('textarea', { rows: 8, 'aria-label': 'My notes', placeholder: 'e.g. Root hair cell – long extension → bigger surface area → absorbs water faster.' }); ta.value = st.notes[sid] || '';
        const ok = el('span', { class: 'muted' }); ta.oninput = () => { st.notes[sid] = ta.value; Core.persist(); ok.textContent = 'Saved'; };
        sideBody.append(el('label', { style: 'display:flex;flex-direction:column;gap:6px;font-weight:700;font-size:14px' }, `My notes for ${s.id}`, ta), ok);
      }
      const now = sideBody.querySelector('.trans'), k = sideBody.querySelectorAll(KEYS)[nth]; if (now) now.scrollTop = top; if (k) k.focus({ preventScroll: true });
    };
    const drawMarks = () => { track.querySelectorAll('.mk').forEach(x => x.remove()); s.stops.forEach((x, i) => { const d = Core.stopDone(st, sid, x); track.append(el('button', { class: 'mk' + (x.kind === 'say' ? ' say' : '') + (d ? ' done' : ''), type: 'button', style: `left:${x.t / s.video.dur * 100}%`, title: `${x.kind === 'say' ? 'Say the word' : 'Pause question'} ${i + 1} · ${fmt(x.t)}`, 'aria-label': `${x.kind === 'say' ? 'Say the word' : 'Pause question'} ${i + 1} at ${fmt(x.t)}${d ? ' (answered)' : ''}`, onclick: e => { e.stopPropagation(); if (d || review()) { v.pause(); v.currentTime = x.t; showStop(x, true); } else seekTo(x.t); } }, String(i + 1))); }); };
    const next = () => s.stops.find(x => !Core.stopDone(st, sid, x));
    const placeNote = n => { const r = v.getBoundingClientRect(), h = Math.min(r.height, r.width * 9 / 16);   // height and size go with the film, which may be smaller than its box (full screen) or small itself (phone)
      if (fnote.textContent !== n.t) fnote.textContent = n.t; fnote.style.fontSize = Math.max(11, Math.min(32, h / 24.6)) + 'px'; fnote.style.top = r.top - player.getBoundingClientRect().top - player.clientTop + (r.height - h) / 2 + h * (n.y || 65) / 100 + 'px'; };
    const syncUi = () => { const t = v.currentTime || 0; fill.style.width = (t / s.video.dur * 100) + '%'; time.textContent = `${fmt(t)} / ${fmt(s.video.dur)}`; track.setAttribute('aria-valuenow', Math.round(t));
      const wait = !v.paused && !live && !lost, playing = !v.paused && !wait; ppBtn.innerHTML = ''; const ic = svgI(playing ? I.pause : I.play, 22, '#fff', 0); ppBtn.append(ic); fillTi(ppBtn, '#fff'); ppBtn.setAttribute('aria-label', wait ? 'Loading the film' : playing ? 'Pause' : 'Play');
      drawNote(wait); track.classList.toggle('off', !has()); track.setAttribute('aria-disabled', String(!has()));
      big.hidden = playing || wait || slow || !!lost || !!openStop; player.classList.toggle('paused-q', !!openStop);
      const n = has() && fnotes.find(x => t >= x.from - 0.05 && t < x.to); fnote.hidden = !n; if (n) placeNote(n);
      const c = s.captions.filter(x => x[0] <= t + 0.05).pop(); capT.textContent = c ? c[1] : ''; };
    if (window.ResizeObserver) new ResizeObserver(() => syncUi()).observe(v);   // full screen, a phone that is turned: the line on the picture goes with the film
    const watchFrom = (t, part) => { closeQ(); openStop = null; seg = part; v.currentTime = t; v.play().catch(() => { }); }, redo = {};   // redo: what is typed in a finished question that is tried again, for this visit
    function showStop(x, again) {
      openStop = again ? null : x; seg = null; panel.innerHTML = ''; const i = s.stops.indexOf(x);
      if (!again) { vs.pos = x.t; Core.persist(); }
      const rec = Core.stopRec(vs, x.id);
      // what the question needs and this film does not show (x.look, or a part of another film: x.clip) stands before it and can be opened again; then nothing in the film is to be watched again
      let asks = x.q; const intro = x.look ? () => { asks = { prompt: x.look.t }; lookFirst(x.look, qh, begin); } : x.clip ? () => clipFirst(x.clip, qh, begin) : null;
      const box = el('section', { class: 'card stop' + (Core.IS_PRIMARY ? ' kid' : '') }, el('div', { class: 'stopbar' }, el('span', { class: 'eyebrow' }, `${Core.IS_PRIMARY ? '🤔' : '⏸'} QUESTION ${i + 1} OF ${s.stops.length}`),
        el('span', { class: 'sbtns' }, ('speechSynthesis' in window) ? el('button', { class: 'btn small ghost readme', type: 'button', onclick: () => readAloud(asks) }, '🔊 Read to me') : null,
          intro ? el('button', { class: 'btn small ghost', type: 'button', id: 'lookAgain', onclick: intro }, x.look ? '↺ Look again' : '↺ Watch the clip again') : el('button', { class: 'btn small ghost', type: 'button', onclick: () => watchFrom(x.review[0], { to: x.review[1], x }) }, '↺ Watch this part again'),
          !intro && x.review[0] > 1 ? el('button', { class: 'btn small ghost', type: 'button', onclick: () => watchFrom(0, null) }, '⏮ From the start') : null)));
      const qh = el('div'); box.append(qh); qlayer.innerHTML = ''; qlayer.append(box); qlayer.hidden = false; player.classList.add('qopen'); setTimeout(() => { watchQ(); if (qro) qro.observe(qh); }, 0);   // the player grows with what comes: the question after a look, the words after an answer
      function begin() { asks = x.q; hush(); if (again && rec.done) tryAgain(); else start(); }   // a text that is still being read aloud holds the answer
      const tryAgain = () => { if (!redo[x.id] || redo[x.id].done) redo[x.id] = {}; QE.practice(x.q, qh, { rec: redo[x.id], free: true, seed: st.id, save: () => { }, onDone: () => { } }); };
      if (again && rec.done) {
        tryAgain(); if (rec.why) qh.before(QE.chose(rec));
        box.append(el('button', { class: 'btn primary big', type: 'button', onclick: () => { closeQ(); v.play().catch(() => { }); } }, 'Close & keep watching ▶'));
        return;
      }
      function start() { QE.practice(x.q, qh, { rec, free: !!rec.extra, xp: [10, 5], seed: st.id, save: () => { Core.persist(); }, onCheck: g => { onCheck(box, x.q, rec)(g); setTimeout(() => near(qh.querySelector('.fb')), 80); },
        onDone: () => {
          rec.done = true; if (rec.everWrong) st.stopsWrong[x.q.id] = true; Core.persist(); openStop = null; drawMarks(); drawSide(); bumpXp(); syncUi();
          const cont = el('button', { class: 'btn primary big shine', type: 'button', id: 'continueVideo', onclick: () => { closeQ(); hush(); v.currentTime = x.t; v.play().catch(() => { }); } }, '▶ Keep watching');
          box.append(el('div', { class: 'controw' }, cont)); setTimeout(() => { cont.focus({ preventScroll: true }); near(cont); }, 100);
        } }); }
      if (!rec.tries && (x.clip || (x.look && x.look.first))) intro(); else start();
      v.pause(); syncUi(); drawSide();
      if (!isFs()) setTimeout(() => wrap.scrollIntoView({ block: 'nearest', behavior: 'smooth' }), 50);
    }
    function showCard(c) {
      seen.add(cardOn = c); v.pause(); v.currentTime = c.t; const box = c.words ? wordsCard(s) : extraCard(c, vs, near);
      box.append(el('div', { class: 'controw' }, el('button', { class: 'btn primary big', type: 'button', id: 'cardGo', onclick: () => { closeQ(); v.play().catch(() => { }); } }, c.words ? '▶ Now watch the film' : '▶ Keep watching')));
      qlayer.innerHTML = ''; qlayer.append(box); qlayer.hidden = false; player.classList.add('qopen'); setTimeout(() => { watchQ(); const step = box.querySelector('.exstep'); if (qro && step) qro.observe(step); }, 0);   // the player grows with each step
      if (!isFs()) setTimeout(() => wrap.scrollIntoView({ block: 'nearest', behavior: 'smooth' }), 50);
    }
    const due = c => c.t != null && !seen.has(c) && !(vs.stops[c.was] || {}).done;   // c.was: once a pause question of this lesson
    const cardAt = t => { const c = qlayer.hidden && (s.cards || []).find(c => due(c) && t >= c.t - 0.04 && t < c.t + 1); if (c) showCard(c); };
    function complete(opened) {   // opened: the page was opened on a finished video (no countdown then)
      if (!opened && next()) return; if (!vs.completed) { vs.completed = true; Core.persist(); bumpXp(); Backend.track('video_complete', { learner: st.id, unit: Core.UNIT, sec: sid }); }
      panel.innerHTML = ''; panel.append(el('section', { class: 'card done' }, el('h3', {}, `✓ Lesson ${s.id} complete`),
        el('p', { style: 'margin:0 0 10px' }, `Next: ${FOUR() ? `${lp(s).total} practice questions in 4 levels (${s.req.length} required to finish the lesson)` : `${lp(s).total} practice questions (${s.req.length} Core)`} for section ${s.id}. You can now skip freely through the video to revise.`),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn gold big shine', type: 'button', onclick: () => go('ex-' + R(sid)) }, `Practice ${s.id}`, el('span', { class: 'arr' }, '→')), s.lab ? el('a', { class: 'btn big', href: '#lab-' + R(sid) }, '🧪 Experiment room') : null)));
      refreshToc(); drawSide();
      // straight on to the practice: a short countdown, then the practice opens by itself (while the Core questions still need doing)
      if (!opened && Core.reqLeft(st, s).length && !s.lesson) {
        const route = location.hash; let n = 5; const lbl = el('b', {}, String(n));
        const cd = el('div', { class: 'banner info autogo', id: 'autoPractice' }, '▶ Practice starts in ', lbl, ' …', el('button', { type: 'button', class: 'btn small', onclick: () => { clearInterval(t); cd.remove(); } }, 'Stay here'));
        panel.querySelector('.card.done').append(cd);
        const t = setInterval(() => { if (location.hash !== route) { clearInterval(t); return; } n--; lbl.textContent = String(n); qlayer.querySelectorAll('.autogo b').forEach(x => x.textContent = String(n));
          if (n <= 0) { clearInterval(t); if (isFs()) fs.click(); closeQ(); go('ex-' + R(sid)); } }, 1000);
        if (isFs()) { qlayer.innerHTML = ''; qlayer.hidden = false; player.classList.add('qopen');
          qlayer.append(el('section', { class: 'card stop done kid' }, el('h3', { style: 'font-size:28px;margin:0 0 8px' }, '🎉 Well done! Lesson complete'),
            el('p', { class: 'autogo', style: 'font-size:20px' }, 'Practice starts in ', el('b', {}, String(n)), ' …'),
            el('div', { class: 'btnrow' }, el('button', { class: 'btn gold big shine', type: 'button', onclick: () => { clearInterval(t); fs.click(); closeQ(); go('ex-' + R(sid)); } }, `Practice now →`),
              el('button', { class: 'btn big', type: 'button', onclick: () => { clearInterval(t); cd.remove(); fs.click(); closeQ(); } }, 'Stay here')))); }
        return;
      }
      if (isFs()) { qlayer.innerHTML = ''; qlayer.hidden = false; player.classList.add('qopen');
        qlayer.append(el('section', { class: 'card stop done kid' }, el('h3', { style: 'font-size:28px;margin:0 0 8px' }, '🎉 Well done! Lesson complete'),
          el('div', { class: 'btnrow' }, el('button', { class: 'btn gold big shine', type: 'button', onclick: () => { fs.click(); closeQ(); go('ex-' + R(sid)); } }, `Practice ${s.id} →`),
            el('button', { class: 'btn big', type: 'button', onclick: () => { fs.click(); closeQ(); } }, 'Exit full screen')))); }
    }
    const nudge = () => { const b = qlayer.querySelector('.stop'); if (b) { b.classList.remove('pulse'); void b.offsetWidth; b.classList.add('pulse'); } };
    const togglePlay = () => { if (openStop) { nudge(); return; } if (lost) return loadFilm(true, true); if (v.paused) v.play().catch(() => { }); else v.pause(); };
    ppBtn.onclick = togglePlay; big.onclick = togglePlay;
    track.addEventListener('click', e => { const r = track.getBoundingClientRect(); seekTo(Math.max(0, Math.min(1, (e.clientX - r.left) / r.width)) * s.video.dur); });
    track.addEventListener('keydown', e => { if (e.key === 'ArrowRight') seekTo(Math.min(s.video.dur, v.currentTime + 5), true); if (e.key === 'ArrowLeft') seekTo(Math.max(0, v.currentTime - 5), true); if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); togglePlay(); } });
    spd.onclick = () => { const S = [1, 0.75, 1.25, 1.5, 2]; /* the first press slows the lesson down */ UI.speed = S[(S.indexOf(pace()) + 1) % S.length]; v.playbackRate = UI.speed; spd.textContent = UI.speed + '×'; spd.classList.toggle('on', UI.speed < 1); };
    cc.onclick = () => { UI.cc = !UI.cc; capP.hidden = !UI.cc; cc.classList.toggle('on', UI.cc); cc.setAttribute('aria-pressed', String(UI.cc)); };
    // full screen covers the video, its controls and the question layer; where the browser cannot (iPhone), the page fakes it
    fs.onclick = () => {
      if (isFs()) { if (wrap.classList.contains('fakefs')) { wrap.classList.remove('fakefs'); document.body.classList.remove('nofscroll'); } else (document.exitFullscreen || document.webkitExitFullscreen).call(document); fsIcon(); return; }
      const req = wrap.requestFullscreen || wrap.webkitRequestFullscreen;
      if (req) { try { const r = req.call(wrap); if (r && r.catch) r.catch(() => { wrap.classList.add('fakefs'); document.body.classList.add('nofscroll'); fsIcon(); }); } catch (e) { wrap.classList.add('fakefs'); document.body.classList.add('nofscroll'); } }
      else { wrap.classList.add('fakefs'); document.body.classList.add('nofscroll'); }
      fsIcon(); };
    ['fullscreenchange', 'webkitfullscreenchange'].forEach(ev => document.addEventListener(ev, () => { if (document.body.contains(wrap)) { fsIcon(); fitQ(); } }));
    // a review clip or the lesson's grammar part (Grammar page): the banner shows at once, the video jumps there when it has loaded
    const seek0 = UI.seek && UI.seek.sec === sid ? UI.seek : null; UI.seek = null;
    if (seek0) lessonMain.insertBefore(el('div', { class: 'banner info', id: 'segBanner' }, seek0.gram ? `▶ Grammar · ${seek0.gram}: ${fmt(seek0.from)}–${fmt(seek0.to)} – press play to watch. ` : `▶ Review clip ${fmt(seek0.from)}–${fmt(seek0.to)} – press play to watch.`,
      seek0.gram ? el('button', { class: 'btn small primary', type: 'button', id: 'practiceGrammar', onclick: () => { UI.grTab = sid; go('ex-' + R(sid)); } }, 'Practice this grammar', el('span', { class: 'arr' }, ' →')) : null), panel);
    v.addEventListener('emptied', () => { put = false; });   // put: the film stands at the learner's place. One that has just come stands at 0, and leaving the lesson then set the place back to 0 (PLACE-LOST-01)
    v.addEventListener('loadedmetadata', () => {
      put = true; v.playbackRate = pace(); let t0 = Math.max(vs.pos || 0, cut ? cut.from : 0);
      if (seek0) { t0 = seek0.from; seg = { to: seek0.to }; }
      const nx = next();
      if (!review() && nx && t0 >= nx.t - 0.3) { v.currentTime = nx.t; showStop(nx); } else v.currentTime = Math.min(t0, s.video.dur - 0.5);
      if (review()) complete(true);
      cardAt(v.currentTime); syncUi();   // the words before a film can be read while its first picture still loads
    });
    let lastSide = 0;
    v.addEventListener('timeupdate', () => {
      if (!has()) return;   // pause() also fires this event, with no film and time 0
      const t = v.currentTime;
      if (seg && t >= seg.to - 0.04) { const x = seg.x; seg = null; v.pause(); if (x) { v.currentTime = x.t; return showStop(x, review() || Core.stopDone(st, sid, x)); } }   // the part watched again is over: back to its question
      if (!review()) { const nx = next(); if (nx && t >= nx.t - 0.04 && openStop !== nx) { v.pause(); v.currentTime = nx.t; showStop(nx); } }
      cardAt(t);
      if (Date.now() - lastSave > 2000) { vs.pos = t; lastSave = Date.now(); Core.persist(); }
      if (Date.now() - lastSide > 1500 && UI.side !== 'notes' && UI.side !== 'words') { lastSide = Date.now(); drawSide(); }
      if (!next() && t >= s.video.dur - 0.6 && !vs.completed && qlayer.hidden && !(s.cards || []).some(c => due(c) && c.t > t)) complete();   // a card in the last second comes first: the way to Practice opens by itself
      syncUi();
    });
    v.addEventListener('seeking', () => {
      if (review()) return; const nx = next();
      if (nx && v.currentTime > nx.t + 0.05) { v.currentTime = nx.t; if (openStop !== nx) showStop(nx); }
    });
    v.addEventListener('play', () => { on = true; live = false; mind(); if (openStop) { v.pause(); nudge(); } else if (!qlayer.hidden && !v.paused) closeQ(); syncUi(); });   // the word that it plays can come after it was stopped again and a finished question was opened: that question stays (LATE-PLAY-01)
    v.addEventListener('pause', () => { on = false; live = false; mind(); if (has()) { vs.pos = v.currentTime; Core.persist(); } syncUi(); });   // a film that never came must not set the place back to 0
    v.addEventListener('ended', () => complete());
    v.addEventListener('click', togglePlay);
    ['playing', 'waiting'].forEach(ev => v.addEventListener(ev, () => { live = ev === 'playing'; if (live) renewed = false; mind(); syncUi(); }));
    // a link lasts four hours: when the store refuses it, a new one is asked for once
    v.addEventListener('error', async () => { if (lost) return; const again = on; if (has()) vs.pos = v.currentTime; if (triedBlob) return noFilm('cannot be played'); triedBlob = true; try { const r = await fetch(s.video.src); if (!r.ok) { if (!VGATE || renewed) return noFilm('file ' + r.status); renewed = true; return loadFilm(true, again); } v.src = URL.createObjectURL(await r.blob()); if (again) v.play().catch(() => { }); } catch (e) { noFilm('no answer'); } });
    loadFilm(); drawMarks(); drawSide(); syncUi();
  }

  /* ---------- lesson notes reader: the whole unit's notes on the site (the same content as the PDF reading pack).
     Opens at a section, zoom, full screen, remembers where each learner stopped; an overlay, so Practice answers stay as typed. ---------- */
  let READIDX = null;
  async function readIndex() { if (!READIDX) { try { READIDX = await (await fetch('media/read/index.json')).json(); } catch (e) { READIDX = {}; } } return READIDX; }
  const hasNotes = () => !!(C && C.sections && C.sections.some(s => (s.lesson || []).length));
  // the unit's notes and PDF cover every topic: they open only when the whole unit is open (not for a visitor's preview or a locked unit)
  const readLock = () => { for (const x of (C && C.sections) || []) { const l = Core.secLock(st, x); if (l && l.paywall) return l; } return null; };
  const readGate = () => { const l = readLock(); if (!l) return false;
    modal(l.guest ? 'Create an account to read' : 'Part of the full course', el('p', {}, l.guest ? 'The lesson notes and the PDF are for Camday learners. Create a free account to keep going, and choose a plan to open every unit.' : l.reason),
      [{ t: 'Not now', cls: 'ghost' }, { t: l.guest ? 'Sign up free' : 'See plans', cls: 'primary', on: () => go(l.route) }]); return true; };
  /* lesson blocks (Maths notes v3 + v4). v4 adds: hook (Start here), recall (Remember), try (Your turn, a live question),
     error (Spot the mistake: a wrong solution, find the first wrong line), summary (Key points); worked examples can say
     what we know / what we need / the plan, put a diagram next to a step, and end with a check. */
  const LB_KIND = { idea: 'Key idea', example: 'Worked example', tip: 'Exam tip', mistake: 'Common mistake', method: 'Method', hook: 'Start here', recall: 'Remember', try: 'Your turn', error: 'Spot the mistake', summary: 'Key points', ext: 'Beyond the Curriculum' };
  const LB_ICON = { idea: '💡', example: '✏️', tip: '✅', mistake: '⚠️', method: '🧭', hook: '🚀', recall: '🔁', try: '🖊️', error: '🔍', summary: '📌', ext: '🎓' };
  // a block's label; extension blocks (k "ext", beyond the stage: owner brief §2) are optional and never count for completion (only check questions do)
  const lbLabel = b => b.k === 'ext' ? `${/^\s*preparing for igcse/i.test(b.t || '') ? 'Preparing for IGCSE' : LB_KIND.ext} · optional` : LB_KIND[b.k || 'idea'] || 'Key idea';
  const rich = t => String(t).split(/(\*\*[^*]+\*\*)/).map(part => /^\*\*.*\*\*$/.test(part) ? el('b', {}, part.slice(2, -2)) : part);
  const figEl = f => { const g = f && window.AtomicFig && window.AtomicFig.get ? window.AtomicFig.get(f.kind, f) : null; return g ? el('div', { class: 'qfig', html: g.svg }) : null; };
  // the "Spot the mistake" question: which line is the first wrong one?
  const errQ = (b, id) => ({ id, type: 'mcq', fixed: true, prompt: 'Which line is the first one that is wrong?', hint: b.hint || 'Check each line in turn. Does it follow from the line before it?',
    options: b.lines.map((_, i) => ({ t: 'Line ' + (i + 1), ok: i === b.bad, fb: i < b.bad ? `Line ${i + 1} is correct. Read on.` : i > b.bad ? 'This line is wrong, but the mistake starts earlier.' : '' })), reason: b.why });
  const tryIt = (q, ...more) => { const cx = QE.contextBox(q); return el('div', { class: 'rdtry' }, el('b', {}, 'Try it: '), ...rich(q.prompt), cx.firstChild ? cx : null, ...more); };   // in the notes, too, a question brings its table or picture along
  // fill a lesson card. live(q, host, after) shows a question the learner can answer (lesson page); without it the answer is printed (notes reader).
  function fillBlock(card, b, live) {
    if (b.k === 'summary') card.append(el('ul', { class: 'lsum' }, ...(b.p || []).map(t => el('li', {}, ...rich(t)))));
    else (b.p || []).forEach(t => card.append(el('p', { class: 'lp' }, ...rich(t))));
    if (b.fig) { const f = figEl(b.fig); if (f) card.append(f); }
    if (b.table) card.append(QE.dataTable ? QE.dataTable(b.table) : el('div'));
    (b.p2 || []).forEach(t => card.append(el('p', { class: 'lp' }, ...rich(t))));   // text that comes after the table or diagram
    if (b.q) card.append(el('p', { class: 'lq' }, el('b', {}, b.k === 'error' ? 'Problem: ' : 'Question: '), ...rich(b.q)));
    if (b.given || b.find || b.plan) card.append(el('dl', { class: 'lgf' }, ...[['What we know', b.given], ['What we need', b.find], ['Plan', b.plan]].filter(x => x[1]).flatMap(([k, v]) => [el('dt', {}, k), el('dd', {}, ...rich(v))])));
    if (b.steps) { const ol = el('ol', { class: 'lsteps' }); b.steps.forEach(([work, why, fig]) => ol.append(el('li', {}, el('code', { class: 'mwork' }, work), why ? el('span', { class: 'why' }, ' ', ...rich(why)) : null, fig ? figEl(fig) : null))); card.append(ol); }
    if (b.a) card.append(el('p', { class: 'lans' }, el('b', {}, 'Answer: '), ...rich(b.a)));
    if (b.check) card.append(el('p', { class: 'lchk' }, el('b', {}, '✓ Check: '), ...rich(b.check)));
    if (b.k === 'error' && b.lines) {
      card.append(el('ol', { class: 'lerrlines' }, ...b.lines.map((t, i) => el('li', {}, el('span', { class: 'ln' }, 'Line ' + (i + 1)), el('code', { class: 'mwork' }, t)))));
      const fix = el('div', { class: 'lfix' }, el('b', {}, 'Why it is wrong: '), ...rich(b.why || ''),
        b.fix ? el('ol', { class: 'lsteps' }, ...b.fix.map(([w, y]) => el('li', {}, el('code', { class: 'mwork' }, w), y ? el('span', { class: 'why' }, ' ', ...rich(y)) : null))) : null);
      if (live) { const host = el('div', { class: 'ltry' }); card.append(host); fix.hidden = true; card.append(fix); live(errQ(b, b.id), host, () => { fix.hidden = false; }); }
      else card.append(el('p', { class: 'lp' }, el('b', {}, 'The first wrong line: '), 'Line ' + (b.bad + 1)), fix);
    }
    if (b.qq) {
      if (live) { const host = el('div', { class: 'ltry' }); card.append(host); live(b.qq, host); }
      else card.append(tryIt(b.qq, el('details', {}, el('summary', {}, 'Answer'), el('p', {}, QE.answerText ? QE.answerText(b.qq) : ''), b.qq.reason ? el('p', { class: 'muted' }, b.qq.reason) : null)));
    }
    return card;
  }
  /* ---------- Read the PDF: the course book pages for a lesson, shown on Camday (page images, so they are sharp on phones).
     s.pdf = [{book, p0, p1, label, note, look:[…]}]; p0–p1 are pages of the book file (the printed page numbers are in the label).
     The viewer opens at the lesson's pages; the whole book can be read; zoom and full screen; an overlay, so Practice answers stay. ---------- */
  let BOOKS = null;
  async function bookIndex() { if (!BOOKS) { try { BOOKS = await (await fetch('media/books/index.json', { cache: 'no-cache' })).json(); } catch (e) { BOOKS = {}; } } return BOOKS; }
  const bookPage = (bk, n) => `${bk.dir}p${String(n).padStart(4, '0')}.${bk.ext || 'webp'}${bk.v ? '?v=' + bk.v : ''}`;   // v changes with every rebuild, so browsers never show old pages
  async function openBook(s, ref) {
    if (readGate()) return;
    ref = ref || s.pdf[0]; const idx = await bookIndex(), bk = idx[ref.book];
    if (!bk) { toast('This book is not available yet.'); return; }
    const vs = Core.vstate(st, s.id); vs.pdf = true; Core.persist();
    const key = `atomic.book.${st ? st.id : 'guest'}.${ref.book}`; let saved = null; try { saved = JSON.parse(localStorage.getItem(key) || 'null'); } catch (e) { }
    let page = ref.p0, zoom = (saved && saved.zoom) || (window.innerWidth < 600 ? 1.6 : 1);   // phones open zoomed in, so the text is readable
    const img = el('img', { class: 'bkimg', alt: '', id: 'bookImg' }), wrap = el('div', { class: 'bkbody', id: 'bookBody' }, img, pageRetry(img, () => show(page)));
    const ov = el('div', { class: 'rdover bkover', role: 'dialog', 'aria-modal': 'true', 'aria-label': bk.title, id: 'book' });
    const pg = el('input', { type: 'number', min: 1, max: bk.pages, class: 'bkpg', id: 'bookPage', 'aria-label': 'Page of the book file', onchange: () => show(+pg.value) });
    const inLesson = n => n >= ref.p0 && n <= ref.p1;
    const where = el('span', { class: 'bkwhere', id: 'bookWhere' });
    const close = () => { try { if (document.fullscreenElement) document.exitFullscreen(); } catch (e) { } ov.remove(); document.removeEventListener('keydown', keys); };
    const keys = e => { if (e.key === 'Escape') close(); else if (e.key === 'ArrowRight') show(page + 1); else if (e.key === 'ArrowLeft') show(page - 1); };
    const setZoom = z => { zoom = Math.max(1, Math.min(3, z)); img.style.width = `min(${zoom * 100}%, ${Math.round(980 * zoom)}px)`; save(); };   // never wider than the page was drawn for, so it stays sharp
    function save() { try { localStorage.setItem(key, JSON.stringify({ page, zoom })); } catch (e) { } }
    function show(n) { page = Math.max(1, Math.min(bk.pages, n || 1)); gsrc(img, bookPage(bk, page)); img.alt = `${bk.title}, page ${page} of the file`; pg.value = page;
      where.textContent = inLesson(page) ? `Lesson pages (${ref.label})` : 'Outside this lesson\'s pages'; where.className = 'bkwhere' + (inLesson(page) ? ' on' : ''); wrap.scrollTop = 0; save();
      if (page < bk.pages) { const pre = new Image(); gsrc(pre, bookPage(bk, page + 1)); } }
    const bar = el('div', { class: 'rdbar' }, el('b', { class: 'rdttl' }, '📄 ' + bk.title),
      el('button', { type: 'button', class: 'btn small ghost', id: 'bookPrev', 'aria-label': 'Previous page', onclick: () => show(page - 1) }, '←'), pg, el('span', { class: 'muted' }, `/ ${bk.pages}`),
      el('button', { type: 'button', class: 'btn small ghost', id: 'bookNext', 'aria-label': 'Next page', onclick: () => show(page + 1) }, '→'),
      el('button', { type: 'button', class: 'btn small ghost', id: 'bookLesson', onclick: () => show(ref.p0) }, 'Lesson pages'), where,
      el('span', { class: 'rdz' }, el('button', { type: 'button', class: 'btn small ghost', 'aria-label': 'Zoom out', id: 'bookSmall', onclick: () => setZoom(zoom - 0.25) }, '−'), el('button', { type: 'button', class: 'btn small ghost', 'aria-label': 'Zoom in', id: 'bookBig', onclick: () => setZoom(zoom + 0.25) }, '+')),
      ov.requestFullscreen && el('button', { type: 'button', class: 'btn small ghost', id: 'bookFull', onclick: () => { try { document.fullscreenElement ? document.exitFullscreen() : ov.requestFullscreen(); } catch (e) { } } }, '⛶ Full screen'),
      el('button', { type: 'button', class: 'btn small primary', id: 'bookClose', onclick: close }, '✕ Close'));
    const guide = el('div', { class: 'bkguide' }, el('b', {}, `Read ${ref.label}. `), ref.note ? rich(ref.note) : null, ...(ref.look || []).map(t => el('p', { class: 'bklook' }, '👀 ', ...rich(t))));
    ov.append(bar, guide, wrap); document.body.append(ov); document.addEventListener('keydown', keys); setZoom(zoom); show(ref.p0);
  }
  // the lesson document at the top of the lesson: its pages one at a time, sharp on every screen; full screen opens the whole book
  function docPanel(s) {
    const ref = s.pdf[0], vs = Core.vstate(st, s.id); let page = ref.p0, bk = null;
    const n = ref.p1 - ref.p0 + 1, img = el('img', { class: 'docimg', id: 'docImg', alt: '' }), cnt = el('span', { class: 'docpg', id: 'docPg' });
    const prev = el('button', { type: 'button', class: 'btn small ghost', id: 'docPrev', 'aria-label': 'Previous page', onclick: () => show(page - 1) }, '← Previous');
    const next = el('button', { type: 'button', class: 'btn small ghost', id: 'docNext', 'aria-label': 'Next page', onclick: () => show(page + 1) }, 'Next →');
    const view = el('div', { class: 'docview' }, img, pageRetry(img, () => show(page)));
    const tog = el('button', { type: 'button', class: 'btn small ghost', id: 'docToggle', 'aria-expanded': 'true' }, 'Hide');
    const nav = el('div', { class: 'docnav' }, prev, cnt, next);
    const box = el('section', { class: 'card docpanel', id: 'docPanel' },
      el('div', { class: 'dochead' }, el('div', {}, el('span', { class: 'eyebrow' }, ref.kind === 'revision' ? 'REVISION NOTE' : 'LESSON DOCUMENT'), el('h2', {}, `${ref.title || 'Camday Maths'}, ${ref.label}`)),
        el('div', { class: 'btnrow' }, el('button', { type: 'button', class: 'btn small', id: 'docFull', onclick: () => openBook(s, Object.assign({}, ref, { p0: page })) }, '⛶ Full screen · whole book'), tog)),
      ref.note ? el('p', { class: 'docnote' }, ...rich(ref.note)) : null,
      ...(ref.look || []).map(t => el('p', { class: 'bklook' }, '👀 ', ...rich(t))), nav, view);
    const setOpen = o => { view.hidden = !o; nav.hidden = !o; tog.textContent = o ? 'Hide' : 'Show the document'; tog.setAttribute('aria-expanded', String(o)); vs.docShut = !o; Core.persist(); };
    tog.onclick = () => setOpen(view.hidden);
    function show(k) { if (!bk) return; page = Math.max(ref.p0, Math.min(ref.p1, k)); gsrc(img, bookPage(bk, page)).then(u => { if (!u) box.remove(); }); img.alt = `${ref.title}, page ${page}`;
      cnt.textContent = `Page ${page - ref.p0 + 1} of ${n}`; prev.disabled = page === ref.p0; next.disabled = page === ref.p1;
      if (page !== ref.p0 && !vs.pdf) { vs.pdf = true; Core.persist(); } }
    bookIndex().then(idx => { bk = idx[ref.book]; if (!bk) { box.remove(); return; } show(ref.p0); if (vs.docShut) setOpen(false);
      if (bk.pdf) box.querySelector('.dochead .btnrow').prepend(el('a', { class: 'btn small', id: 'docPdf', href: bk.pdf + '#page=' + ref.p0, target: '_blank', rel: 'noopener' }, '⬇ PDF (print quality)')); });
    return box;
  }
  // "On this page": the parts of a v4 lesson in groups, to jump to
  function lessonToc(s) {
    const G = [['hook', 'Start'], ['recall', 'Remember'], ['idea', 'Ideas'], ['method', 'Method'], ['example', 'Examples'], ['try', 'Your turn'], ['error', 'Spot the mistake'], ['mistake', 'Tips'], ['tip', 'Tips'], ['summary', 'Key points']];
    const seen = {}, items = [];
    s.lesson.forEach((b, i) => { const g = (G.find(x => x[0] === b.k) || [b.k, 'Ideas'])[1]; if (seen[g] == null) { seen[g] = items.length; items.push({ g, i, n: 0 }); } items[seen[g]].n++; });
    return el('nav', { class: 'ltoc', 'aria-label': 'Parts of this lesson' }, el('span', { class: 'eyebrow' }, 'ON THIS PAGE'),
      ...items.map(x => el('button', { type: 'button', class: 'chip', onclick: () => { const t = document.getElementById('lb-' + x.i); if (t) t.scrollIntoView({ behavior: 'smooth', block: 'start' }); } }, x.g + (x.n > 1 ? ` · ${x.n}` : ''))));
  }
  function pdfCard(s) {
    const vs = Core.vstate(st, s.id), r = s.pdf[0];
    return el('section', { class: 'card lblock lb-pdf', id: 'readPdf' }, el('div', { class: 'lbtop' }, el('span', { class: 'lbkind' }, 'Next steps'), vs.pdf ? el('span', { class: 'lbcount' }, '✓ document read') : null),
      el('h2', {}, 'Read the document, then practice'),
      el('p', { class: 'lp' }, 'Read ', el('b', {}, r.label), ' of the lesson document at the top of this page (or full screen), and try its practice on paper.'),
      el('div', { class: 'btnrow', style: 'margin-top:8px' },
        el('button', { class: 'btn', type: 'button', id: 'openPdf0', onclick: () => openBook(s, r) }, '📄 Open the document'),
        el('button', { class: 'btn gold shine', type: 'button', id: 'startPractice', onclick: () => {
          if (!Core.videoDone(st, s) && Core.stopsLeft(st, s).length) { toast('Answer the check questions in the lesson first.'); return; }
          if (!vs.completed) { vs.completed = true; vs.pos = s.video.dur; Core.persist(); Backend.track('lesson_done', { learner: st.id, unit: Core.UNIT, sec: s.id }); }
          go('ex-' + R(s.id)); } }, 'Start practice', el('span', { class: 'arr' }, ' →'))),
      el('p', { class: 'muted', style: 'margin:8px 0 0' }, 'In Practice, “Review the PDF” opens the document again and keeps your answers.'));
  }

  // an extra card (s.cards, written by content/authoring/film_cards.py): one to four short questions, one at a time, after a few seconds of another film if it has a clip.
  // No points, and never needed to finish a lesson
  const landOn = e => { if (e) { e.tabIndex = -1; e.focus({ preventScroll: true }); } };   // the pressed button is gone: the keyboard and the screen reader go on at what has come instead
  function extraCard(c, vs, near) {   // near: in a film, brings the words after an answer into sight
    vs.tries = vs.tries || {}; const live = liveTry(vs, near), step = el('div', { class: 'exstep' });
    const next = i => { if (c.qs[i + 1] && !step.children[1]) step.append(el('div', { class: 'controw' }, el('button', { class: 'btn gold big', type: 'button', onclick: () => ask(i + 1) }, 'Next question ▶'))); };
    // q.do: the learner says or writes it alone; only then come the words of q.model, or the next question with its answers
    const alone = (q, h, i) => h.append(el('p', { class: 'qp' }, q.prompt), ...(document.body.classList.contains('tiny') && ('speechSynthesis' in window) ? [el('button', { class: 'btn small ghost readq', type: 'button', onclick: () => QE.speak([q.prompt]) }, '🔊 Read to me')] : []), ...(q.fig ? [figEl(q.fig)] : []),
      el('div', { class: 'btnrow' }, el('button', { class: 'btn primary big', type: 'button', onclick: e => { if (!q.model) return ask(i + 1); const words = el('div', { class: 'fb ok model' }, ...q.model.map((t, k) => el('p', {}, k ? t : el('b', {}, t)))); e.currentTarget.parentNode.replaceWith(words); landOn(words); next(i); } }, q.do)));
    // q.flash: the picture shows for so many seconds only, so the learner guesses and does not count
    const peek = (h, sec) => { const f = h.querySelector('.fig'); f.classList.add('hid'); f.before(el('div', { class: 'btnrow' }, el('button', { class: 'btn gold', type: 'button', onclick: e => { const b = e.currentTarget; f.classList.remove('hid'); b.disabled = true; setTimeout(() => { f.classList.add('hid'); b.disabled = false; b.textContent = 'Look again'; }, sec * 1000); } }, 'Show the picture'))); };
    const ask = i => { const q = c.qs[i], h = el('div'), more = step.children.length; step.replaceChildren(h); if (q.do) alone(q, h, i); else live(q, h, () => next(i)); if (q.flash) peek(h, q.flash);
      const p = more && h.querySelector('.qp'); if (p) { p.scrollIntoView({ block: 'center' }); landOn(p); } };
    if (c.clip) clipFirst(c.clip, step, () => ask(0)); else if (c.look) lookFirst(c.look, step, () => ask(0)); else ask(0);
    return el('section', { class: 'card stop excard' + (Core.IS_PRIMARY ? ' kid' : '') }, el('div', { class: 'stopbar' }, el('span', { class: 'eyebrow' }, c.clip ? 'WATCH AND TRY · NO POINTS' : 'TRY IT · NO POINTS'),
      c.say ? el('button', { class: 'btn small ghost', type: 'button', onclick: async () => { for (const t of c.say) await CamTap.say(t); } }, '🔊 Listen') : null), step);
  }
  // the words of the lesson before a film that was made for another one: a tap says the word
  const wordsCard = s => el('section', { class: 'card stop' + (Core.IS_PRIMARY ? ' kid' : ''), id: 'wordsFirst' }, el('div', { class: 'stopbar' }, el('span', { class: 'eyebrow' }, `LESSON ${s.id} · NEW WORDS`)), el('p', { class: 'qp' }, 'Learn these words first. Tap a word to hear it.'),
    el('div', { class: 'wtiles' }, ...(s.vocab || []).map(w => el('button', { type: 'button', class: 'wtile', onclick: () => Words.say(w) }, el('span', { class: 'we', 'aria-hidden': 'true' }, w.emoji || '🔤'), el('b', {}, w.w), el('small', {}, w.def)))));
  // a look before a question: a picture, a short text, and model words or sentences to hear and say; the letters in [ ] are coloured (LOOK-FIRST-01)
  // or, without a picture, one or two paragraphs of the lesson's reading (READ-FIRST-01)
  function lookFirst(c, host, then) {
    const say = t => el('button', { class: 'btn look', type: 'button', onclick: () => CamTap.say(t.replace(/[[\]]/g, '')) }, el('span', { 'aria-hidden': 'true' }, '🔊 '), el('span', {}, ...t.split(/\[(\w+)\]/).map((p, i) => (i % 2 ? el('b', { class: 'snd' }, p) : p))));
    host.replaceChildren(...(c.fig ? [el('p', { class: 'qp' }, c.t), figEl(c.fig), el('div', { class: 'looks' + ((c.say || []).every(t => t.length < 12) ? ' words' : '') }, ...(c.say || []).map(say))] : [el('div', { class: 'readit' }, el('h3', {}, 'Read this first'), ...c.t.split('\n').map(t => el('p', {}, t)))]),
      el('div', { class: 'controw' }, el('button', { class: 'btn gold big', type: 'button', id: 'lookGo', onclick: () => { then(); landOn(host.querySelector('.qp')); } }, c.do || 'Now try it ▶')));
  }
  // a few seconds of another lesson's film, then the question; when that film does not come, straight to the question
  function clipFirst(c, host, then) {
    const { from, to, poster } = c, v = el('video', { controls: true, playsinline: true, preload: 'metadata', poster, 'aria-label': 'Watch this part first' });
    v.addEventListener('timeupdate', () => { if (v.currentTime >= to) { v.pause(); v.currentTime = from; } });
    const none = () => { if (v.isConnected) then(); }; v.addEventListener('error', none);
    host.replaceChildren(v, el('div', { class: 'controw' }, el('button', { class: 'btn gold big', type: 'button', onclick: () => { then(); landOn(host.querySelector('.qp')); } }, 'Now try it ▶'))); setVideo(v, c, `#t=${from},${to}`).then(u => { if (!u) none(); });
  }
  const liveTry = (vs, near) => (q, host, after) => { const rec = (vs.tries[q.id] = vs.tries[q.id] || { tries: 0 });
    QE.practice(q, host, { rec, seed: st.id, nested: true, free: true, save: () => Core.persist(), onCheck: () => near && setTimeout(() => near(host.querySelector('.fb')), 80), onDone: () => { Core.persist(); after && after(); } });
    if (rec.done && after) after(); };
  // Science and Maths: the lesson to read under its video (s.read, or a Maths lesson, v4 blocks with live "Your turn" questions), then the lesson document (PDF)
  // English lessons: practice each new word under the video – write it from its meaning, complete a sentence from the lesson's text,
  // then write your own sentence and your own question with it (content, grammar and punctuation are checked separately)
  function wordPractice(s, st) {
    const words = s.vocab, low = x => String(x).toLowerCase().trim(), stem = w => low(w).slice(0, Math.max(3, low(w).length - 2));
    const text = []; (s.read || []).filter(b => !/new words/i.test(b.t || '')).forEach(b => (b.p || []).forEach(x => { if (typeof x === 'string' && !/ – /.test(x)) text.push(...x.replace(/\*\*/g, '').replace(/([.!?])\s+/g, '$1\u0001').split('\u0001')); }));   // the lesson's own text, not its word list
    const rx = w => new RegExp('\\b' + low(w).split(' ').map(p => stem(p).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + "[a-z']*").join('\\s+') + '\\b', 'i');   // the word in any form: hibernate, hibernates, hibernating
    const inText = w => text.find(x => rx(w).test(x) && x.split(' ').length > 3);
    const has = (x, w) => low(w).split(' ').every(p => low(x).split(/[^a-z']+/).some(t => t.startsWith(stem(p))));
    st.wp = st.wp || {}; const done = new Set(st.wp[s.id] || []); let i = 0;
    const box = el('section', { class: 'card wpract', id: 'wordPractice', style: 'padding:18px 20px;margin-top:16px' });
    const mark = (ok, t) => el('li', { class: ok ? 'ok' : 'no', style: 'color:' + (ok ? '#1F9D61' : '#B4532A') }, (ok ? '✓ ' : '✗ ') + t);
    const field = (ph, label) => { const inp = el('input', { type: 'text', placeholder: ph, 'aria-label': label, autocomplete: 'off', spellcheck: 'false', style: 'width:100%;font-size:17px;padding:10px 12px;border-radius:10px;border:2px solid #D7DEE8' }); return inp; };
    const draw = () => {
      const v = words[i]; box.innerHTML = '';
      box.append(el('div', { style: 'display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap' },
        el('h3', { style: 'margin:0' }, '✍️ Practice the new words'), el('span', { class: 'muted' }, `Word ${i + 1} of ${words.length} · ${done.size} done`)));
      // 1. write the word from its meaning
      const w1 = field('Type the word', 'Type the word'), f1 = el('ul', { style: 'margin:6px 0 0;padding-left:18px' }); let tries = 0;
      const s1 = el('div', { style: 'margin-top:14px' }, el('b', {}, '1. Which word means this? Listen, then write it.'),
        el('p', { style: 'margin:6px 0;font-size:18px' }, el('span', { style: 'font-size:30px;margin-right:8px' }, v.emoji || '📝'), '“' + v.def + '”',
          el('button', { type: 'button', class: 'btn small ghost', style: 'margin-left:8px', onclick: () => Words.say(v) }, '🔊 Listen')), w1,
        el('button', { type: 'button', class: 'btn small primary', style: 'margin-top:8px', onclick: () => { tries++; f1.innerHTML = '';
          const ok = low(w1.value) === low(v.w); f1.append(mark(ok, ok ? 'Correct spelling!' : tries < 2 ? 'Not yet – listen again and check each letter.' : `It starts with “${v.w[0]}” and has ${v.w.length} letters.`));
          if (!ok && tries >= 3) f1.append(el('li', {}, 'The word is: ', el('b', {}, v.w), '. Type it once more to remember it.')); } }, 'Check'), f1);
      box.append(s1);
      // 2. the word in a sentence from the lesson
      const ex = v.ex || inText(v.w), own = inText(v.w), gs = [own, v.ask].find(x => x && x !== v.ex && rx(v.w).test(x)) || (v.ex ? null : ex);   // the gap sentence is never the example just shown
      if (v.ex && v.scene) box.append(wordScene(v));   // the example as a small animated picture story
      if (gs) { const form = gs.match(rx(v.w))[0], gap = gs.replace(form, '_____');
        const w2 = field('Missing word', 'Missing word'), f2 = el('ul', { style: 'margin:6px 0 0;padding-left:18px' });
        box.append(el('div', { style: 'margin-top:16px' }, el('b', {}, '2. Write the missing word.'), el('p', { style: 'margin:6px 0;font-size:17px' }, gap), w2,
          el('button', { type: 'button', class: 'btn small primary', style: 'margin-top:8px', onclick: () => { f2.innerHTML = ''; const ok = low(w2.value) === low(form); f2.append(mark(ok, ok ? 'Yes! ' + gs : low(w2.value).startsWith(stem(v.w)) ? `Right word – now check its ending: the sentence needs “${form.slice(0, stem(v.w).length)}…”.` : 'Read the sentence again. Which new word fits?')); } }, 'Check'), f2)); }
      // 3. your own sentence and your own question
      const w3 = field(`Write a sentence with “${v.w}”`, 'My sentence'), w4 = field(`Write a question with “${v.w}”`, 'My question'), f3 = el('ul', { style: 'margin:6px 0 0;padding-left:18px' });
      const QW = /^(what|where|when|why|who|whose|which|how|do|does|did|is|are|was|were|can|could|will|would|should|have|has|had)\b/i;
      box.append(el('div', { style: 'margin-top:16px' }, el('b', {}, `3. Use “${v.w}” yourself.`), el('p', { class: 'muted', style: 'margin:4px 0 8px' }, 'Write one sentence and one question about your own life or the lesson.'),
        w3, el('div', { style: 'height:8px' }), w4,
        el('button', { type: 'button', class: 'btn small primary', style: 'margin-top:8px', onclick: () => {
          f3.innerHTML = ''; const a = w3.value.trim(), q = w4.value.trim();
          const okA = [has(a, v.w), a.split(/\s+/).length >= 4, /^[A-Z]/.test(a) && /[.!]$/.test(a)];
          const okQ = [has(q, v.w), q.split(/\s+/).length >= 4, /^[A-Z]/.test(q) && /\?$/.test(q), QW.test(q)];
          f3.append(el('li', { style: 'list-style:none;margin-left:-18px;font-weight:700' }, 'Your sentence'),
            mark(okA[0], okA[0] ? `Content: you used “${v.w}”.` : `Content: use the word “${v.w}”.`), mark(okA[1], okA[1] ? 'Length: a full sentence.' : 'Length: write at least 4 words.'),
            mark(okA[2], okA[2] ? 'Punctuation: capital letter and full stop.' : 'Punctuation: start with a capital letter and end with a full stop.'),
            el('li', { style: 'list-style:none;margin-left:-18px;font-weight:700;margin-top:6px' }, 'Your question'),
            mark(okQ[0], okQ[0] ? `Content: you used “${v.w}”.` : `Content: use the word “${v.w}”.`), mark(okQ[3], okQ[3] ? 'Grammar: it starts like a question.' : 'Grammar: start with a question word (What, Where, How …) or a helping verb (Do, Is, Can …).'),
            mark(okQ[2], okQ[2] ? 'Punctuation: capital letter and question mark.' : 'Punctuation: start with a capital letter and end with “?”.'));
          if (okA.every(Boolean) && okQ.every(Boolean)) { done.add(v.w); st.wp[s.id] = [...done]; Core.persist(); f3.append(el('li', { style: 'list-style:none;margin-left:-18px;color:#1F9D61;font-weight:800;margin-top:6px' }, '⭐ Great work! This word is done.')); }
          if (ex) f3.append(el('li', { style: 'list-style:none;margin-left:-18px;margin-top:6px' }, el('span', { class: 'muted' }, 'Examples: '), ex, v.ask ? el('br') : null, v.ask || ''));
        } }, 'Check my sentences'), f3));
      box.append(el('div', { class: 'btnrow', style: 'margin-top:14px' },
        i > 0 ? el('button', { type: 'button', class: 'btn small', onclick: () => { i--; draw(); } }, '← Previous word') : null,
        i < words.length - 1 ? el('button', { type: 'button', class: 'btn small gold', onclick: () => { i++; draw(); } }, 'Next word →') : el('span', { class: 'muted' }, 'That was the last word.')));
    };
    draw(); return box;
  }
  // the new word in a sentence, as a small animation: the picture pieces fly in and bounce, the sentence appears word by word, the new word lights up
  function wordScene(v) {
    if (!document.getElementById('wsceneCss')) document.head.append(el('style', { id: 'wsceneCss' }, `
      .wscene{margin-top:16px;padding:14px 16px;border-radius:16px;background:linear-gradient(135deg,#FFF6D8,#E8F4FF);overflow:hidden}
      .wscene .pics{display:flex;gap:18px;justify-content:center;font-size:54px;min-height:72px}
      .wscene .pics span{display:inline-block;opacity:0;animation:wsIn .7s cubic-bezier(.3,1.6,.5,1) forwards, wsBob 2.4s ease-in-out infinite}
      .wscene .sent{font-size:20px;line-height:1.5;text-align:center;margin:10px 0 4px}
      .wscene .sent span{opacity:0;animation:wsWord .35s ease-out forwards}
      .wscene .sent .nw{background:#FFE555;border-radius:6px;padding:0 4px;font-weight:800;animation:wsWord .35s ease-out forwards, wsPop .6s ease-in-out 2}
      @keyframes wsIn{from{opacity:0;transform:translateY(40px) scale(.4) rotate(-20deg)}to{opacity:1;transform:none}}
      @keyframes wsBob{0%,100%{translate:0 0}50%{translate:0 -6px}}
      @keyframes wsWord{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
      @keyframes wsPop{50%{transform:scale(1.18)}}
      @media (prefers-reduced-motion: reduce){.wscene *{animation:none!important;opacity:1!important}}`));
    const low = x => String(x).toLowerCase(), stem = low(v.w).slice(0, Math.max(3, v.w.length - 2));
    const box = el('div', { class: 'wscene' });
    const play = () => {
      box.innerHTML = ''; const pics = el('div', { class: 'pics', 'aria-hidden': 'true' }); const sent = el('p', { class: 'sent' });
      [...new Intl.Segmenter(undefined, { granularity: 'grapheme' }).segment(v.scene)].map(x => x.segment).filter(x => x.trim()).forEach((e, i) => pics.append(el('span', { style: `animation-delay:${i * 0.35}s, ${i * 0.35 + 0.7}s` }, e)));
      const words = v.ex.split(' '), first = words.findIndex(w => low(w).startsWith(stem)), n = low(v.w).split(' ').length;
      words.forEach((w, i) => sent.append(el('span', { class: i >= first && i < first + n && first >= 0 ? 'nw' : '', style: `animation-delay:${1 + i * 0.18}s${i >= first && i < first + n && first >= 0 ? `, ${1.4 + i * 0.18}s` : ''}` }, w), ' '));
      box.append(el('b', {}, `See “${v.w}” in a sentence`), pics, sent, el('div', { style: 'text-align:center' },
        el('button', { type: 'button', class: 'btn small ghost', onclick: () => { try { const u = new SpeechSynthesisUtterance(v.ex); u.lang = 'en-GB'; u.rate = 0.9; speechSynthesis.cancel(); speechSynthesis.speak(u); } catch (e) { } } }, '🔊 Listen'),
        el('button', { type: 'button', class: 'btn small ghost', style: 'margin-left:8px', onclick: play }, '↺ Play again')));
    };
    play(); return box;
  }
  function sciRead(s, vs) {
    vs.tries = vs.tries || {}; const live = liveTry(vs);
    return el('div', { class: 'lessonbody v4 sciread', id: 'sciRead' }, el('h2', { class: 'lex', style: 'margin:18px 0 0' }, '📘 Read the lesson'),
      ...s.read.map((b, bi) => { const kind = b.k || 'idea';
        return fillBlock(el('section', { class: 'card lblock lb-' + kind, id: 'lb-' + bi }, el('div', { class: 'lbtop' }, el('span', { class: 'lbkind' }, lbLabel(b)), el('span', { class: 'lbcount' }, `Part ${bi + 1} of ${s.read.length}`)), el('h2', {}, b.t)), b, live); }),
      s.pdf && s.pdf.length ? docPanel(s) : null);
  }
  function noteBlock(b) {
    const kind = b.k || 'idea';
    const card = el('div', { class: 'lblock lb-' + kind }, el('h3', {}, el('span', { class: 'lbi', 'aria-hidden': 'true' }, LB_ICON[kind] || '💡'), ' ', (['example', 'mistake', 'method', 'tip', 'hook', 'recall', 'try', 'error', 'summary'].includes(kind) ? LB_KIND[kind] + ': ' : '') + b.t));
    return fillBlock(card, b);
  }
  async function openReader(sid) {
    if (readGate()) return;
    const rv = Core.sec(sid); if (rv && rv.pdf && rv.pdf[0] && rv.pdf[0].kind === 'revision') return openBook(rv);   // English 6–9: one reading – the Revision note (the PDF), not the older short notes
    if (!hasNotes()) return;
    const key = `atomic.read.${st ? st.id : 'guest'}.${Core.UNIT}`; let saved = null; try { saved = JSON.parse(localStorage.getItem(key) || 'null'); } catch (e) { }
    const idx = (await readIndex()); const pk = C.unit.read ? String(C.unit.read).split('/').pop().replace(/\.pdf$/, '') : ''; const pages = (idx[pk] || {}).secs || {};
    let zoom = (saved && saved.zoom) || 1;
    const body = el('div', { class: 'rdbody', id: 'readerBody' });
    const ov = el('div', { class: 'rdover', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Lesson notes', id: 'reader' });
    const close = () => { save(); try { if (document.fullscreenElement) document.exitFullscreen(); } catch (e) { } ov.remove(); document.removeEventListener('keydown', esc); };
    const esc = e => { if (e.key === 'Escape') close(); };
    const setZoom = z => { zoom = Math.max(0.85, Math.min(1.8, z)); body.style.setProperty('--rz', zoom); save(); };
    const pdfLink = s0 => C.unit.read ? C.unit.read + (pages[s0] ? '#page=' + pages[s0][0] : '') : null;
    const sel = el('select', { class: 'rdsel', 'aria-label': 'Go to section', id: 'readerSec', onchange: () => jump(sel.value) }, ...C.sections.map(s => el('option', { value: s.id }, `${s.id} ${s.title}${pages[s.id] ? ` · pages ${pages[s.id][0]}–${pages[s.id][1]}` : ''}`)));
    const dl = el('a', { class: 'btn small ghost', id: 'readerPdf', target: '_blank', rel: 'noopener', href: pdfLink(sid) || '#' }, '⬇ PDF');
    const bar = el('div', { class: 'rdbar' }, el('b', { class: 'rdttl' }, `📖 Unit ${Core.UNO} notes`), sel,
      el('span', { class: 'rdz' }, el('button', { type: 'button', class: 'btn small ghost', 'aria-label': 'Smaller', id: 'readerSmall', onclick: () => setZoom(zoom - 0.15) }, 'A−'), el('button', { type: 'button', class: 'btn small ghost', 'aria-label': 'Bigger', id: 'readerBig', onclick: () => setZoom(zoom + 0.15) }, 'A+')),
      ov.requestFullscreen && el('button', { type: 'button', class: 'btn small ghost', id: 'readerFull', onclick: () => { try { document.fullscreenElement ? document.exitFullscreen() : ov.requestFullscreen(); } catch (e) { } } }, '⛶ Full screen'),
      C.unit.read ? dl : null, el('button', { type: 'button', class: 'btn small primary', id: 'readerClose', onclick: close }, '✕ Close'));
    body.append(el('header', { class: 'rdhead' }, el('p', { class: 'eyebrow' }, `${Core.stageLabel()} · Unit ${Core.UNO}`), el('h1', {}, C.unit.title), C.unit.blurb ? el('p', { class: 'muted' }, C.unit.blurb) : null));
    C.sections.forEach(s => {
      const sec = el('section', { class: 'rdsec', id: 'rd-' + R(s.id), 'data-sid': s.id }, el('h2', {}, `${s.id} ${s.title}`, pages[s.id] ? el('small', { class: 'rdpg' }, `PDF pages ${pages[s.id][0]}–${pages[s.id][1]}`) : null));
      (s.stops || []).filter(x => x.after === -1).forEach(x => sec.append(tryIt(x.q)));
      (s.lesson || []).forEach((b, bi) => { sec.append(noteBlock(b)); (s.stops || []).filter(x => x.after === bi).forEach(x => sec.append(tryIt(x.q))); });
      body.append(sec);
    });
    ov.append(bar, body); document.body.append(ov); document.addEventListener('keydown', esc); setZoom(zoom);
    function cur() { const top = body.scrollTop + 80; let c = C.sections[0].id; body.querySelectorAll('.rdsec').forEach(x => { if (x.offsetTop <= top) c = x.dataset.sid; }); return c; }
    function save() { try { localStorage.setItem(key, JSON.stringify({ top: body.scrollTop, sid: cur(), zoom, at: Date.now() })); } catch (e) { } }
    function jump(s0) { const t = body.querySelector('#rd-' + R(s0)); if (t) body.scrollTop = t.offsetTop - 10; sel.value = s0; dl.href = pdfLink(s0) || '#'; }
    let tm = null; body.addEventListener('scroll', () => { clearTimeout(tm); tm = setTimeout(() => { const c = cur(); sel.value = c; dl.href = pdfLink(c) || '#'; save(); }, 200); });
    // first time for this section: open at its start; otherwise where the learner stopped (if that was in this section)
    requestAnimationFrame(() => { if (saved && saved.sid === sid && saved.top != null) { body.scrollTop = saved.top; sel.value = sid; } else jump(sid || C.sections[0].id); });
    Backend.track && Backend.track('notes_open', { learner: st && st.id, unit: Core.UNIT, sec: sid });
  }

  /* ---------- reading lesson (Mathematics): key ideas, worked examples and check questions, no video ---------- */
  function viewLesson(sid) {
    const s = Core.sec(sid), m = $main();
    const lock = Core.secLock(st, s);
    subbar('', el('a', { class: 'back', href: '#u-' + Core.UNO }, `← Unit ${Core.UNO}: ${C.unit.title}`), el('span', { class: 'sep' }), el('span', { class: 'ttl' }, `Lesson ${s.id} · ${s.title}`));
    if (lock) { m.append(bar(`Section ${s.id} · Lesson`), lockScreen(`Section ${s.id} is locked`, lock.reason, [lock])); return; }
    st.last = { route: 'v-' + R(sid) }; Core.persist();
    const vs = Core.vstate(st, sid); const xp0 = Core.xp(st);
    const mins = Math.max(5, Math.round(s.video.dur / 60)), nIdeas = s.lesson.length;
    const lprog = el('div', { class: 'lprog', id: 'lessonProg' });
    const drawProg = () => { const left = Core.stopsLeft(st, s).length, got = s.stops.length - left, fin = Core.videoDone(st, s); lprog.innerHTML = '';
      const step = (n, label, state) => el('span', { class: 'lstep ' + state }, el('i', {}, state === 'done' ? '✓' : String(n)), label);
      lprog.append(el('div', { class: 'lsteprow' }, step(1, 'Read the lesson', fin || got ? 'done' : 'cur'), step(2, fin && left ? `${left} new check question${left > 1 ? 's' : ''}` : `Check questions ${got}/${s.stops.length}`, !left ? 'done' : got && !fin ? 'cur' : ''), s.pdf && s.pdf.length ? step(3, 'Read the PDF', vs.pdf ? 'done' : !left ? 'cur' : '') : null, step(s.pdf && s.pdf.length ? 4 : 3, `Practice ${s.id}`, fin ? 'cur' : '')),
        el('div', { class: 'pbar' + (fin || !left ? ' ok' : '') }, el('i', { style: `width:${s.stops.length && !fin ? Math.round(got / s.stops.length * 100) : 100}%` }))); };
    const head = el('section', { class: 'card lessonhead' }, el('p', { class: 'eyebrow', style: 'margin:0' }, `${Core.stageLabel()} · Unit ${Core.UNO} · Lesson ${s.id}`), el('h1', { style: 'margin:4px 0 10px' }, s.title),
      el('div', { class: 'lmeta' }, el('span', {}, `About ${mins} minutes`), el('span', {}, `${nIdeas} part${nIdeas === 1 ? '' : 's'}`), el('span', {}, `${s.stops.length} check question${s.stops.length === 1 ? '' : 's'}`)),
      el('div', { class: 'lgoalbox' }, el('span', { class: 'hl' }, 'In this lesson you will learn to'), el('ul', { class: 'lgoals' }, ...s.objs.map(o => el('li', {}, (C.objectives[o] || {}).t || o)))), lprog);
    m.append(head);
    const v4 = s.notes === 'v4';
    if (s.lv) m.append(el('a', { class: 'card lvideo', href: '#vw-' + R(sid), id: 'lessonVideo' }, el('span', { class: 'lvthumb', style: `background-image:url(${s.lv.poster})` }, el('span', { class: 'lp-play pulse', 'aria-hidden': 'true' }, svgI(I.play, 28, '#1C2A3A', 2.6))),
      el('span', {}, el('b', {}, 'Watch the video lesson'), el('small', {}, `${fmt(s.lv.dur)} · animated, with ${s.stops.length} pause questions and captions`))));
    if (s.pdf && s.pdf.length) m.append(docPanel(s));   // the lesson document comes first: easy to find and read
    if (v4) m.append(lessonToc(s));
    const body = el('div', { class: 'lessonbody' + (v4 ? ' v4' : '') }); m.append(body);
    const status = el('div'); m.append(status);
    const drawStatus = () => { drawProg(); status.innerHTML = ''; const left = Core.stopsLeft(st, s).length;
      if (Core.videoDone(st, s)) {
        status.append(el('section', { class: 'card lchoose', id: 'lessonChoose' }, el('b', {}, `✓ Lesson ${s.id} finished. What next? You choose the order.`),
          left ? el('p', { style: 'margin:6px 0 0' }, `You finished this lesson before it had ${left > 1 ? 'these check questions' : 'this check question'}. Try ${left > 1 ? 'them' : 'it'} if you like: the lesson stays finished.`) : null,
          el('div', { class: 'lchoices' },
            el('button', { class: 'lch', type: 'button', id: 'readNotes', onclick: () => openReader(s.id) }, el('span', { 'aria-hidden': 'true' }, '📖'), el('b', {}, 'Read the lesson notes'), el('small', {}, 'The whole unit, on screen – opens at this lesson')),
            el('button', { class: 'lch go', type: 'button', id: 'toPractice', onclick: () => go('ex-' + R(s.id)) }, el('span', { 'aria-hidden': 'true' }, '✏️'), el('b', {}, `Practice ${s.id}`), el('small', {}, FOUR() ? `The ${s.req.length} required questions unlock the next lesson · ${lp(s).total} in 4 levels` : 'The Core questions unlock the next lesson')))));
        return; }
      status.append(el('section', { class: 'card', style: 'display:flex;gap:12px;align-items:center;flex-wrap:wrap' },
        el('span', {}, left ? `${left} check question${left > 1 ? 's' : ''} left in this lesson.` : 'You have answered every check question.'),
        el('button', { class: 'btn primary', type: 'button', id: 'lessonDone', disabled: !!left, onclick: () => { vs.completed = true; vs.pos = s.video.dur; Core.persist(); Backend.track('lesson_done', { learner: st.id, unit: Core.UNIT, sec: sid }); xpTick(); toast('Lesson finished – well done!'); drawStatus(); } }, 'I have finished this lesson ✓'))); };
    const stopFor = {}; s.stops.forEach(x => { (stopFor[x.after] = stopFor[x.after] || []).push(x); });
    const para = t => el('p', { class: 'lp' }, ...String(t).split(/(\*\*[^*]+\*\*)/).map(part => /^\*\*.*\*\*$/.test(part) ? el('b', {}, part.slice(2, -2)) : part));
    const addStop = x => {
        const i = s.stops.indexOf(x); const rec = Core.stopRec(vs, x.id);
        const box = el('section', { class: 'card stop lcheck' }, el('div', { class: 'stopbar' }, el('span', { class: 'eyebrow' }, `CHECK QUESTION ${i + 1} OF ${s.stops.length}`), rec.done ? el('span', { class: 'chip on' }, '✓ done') : null));
        const qh = el('div'); box.append(qh); body.append(box);
        QE.practice(x.q, qh, { rec, free: !!rec.extra, xp: [10, 5], seed: st.id, save: () => { Core.persist(); }, onCheck: onCheck(box, x.q, rec),
          onDone: () => { rec.done = true; if (rec.everWrong) st.stopsWrong[x.q.id] = true; Core.persist(); xpTick(); drawStatus(); } });
      };
    (stopFor[-1] || []).forEach(addStop);   // "before you read on" questions that come before the first part
    // "Your turn" and "Spot the mistake" questions inside the notes: answers and tries are kept, they do not give XP or count as check questions
    vs.tries = vs.tries || {};
    const live = liveTry(vs);
    s.lesson.forEach((b, bi) => {
      const kind = b.k || 'idea';
      const card = el('section', { class: 'card lblock lb-' + kind, id: 'lb-' + bi }, el('div', { class: 'lbtop' }, el('span', { class: 'lbkind' }, lbLabel(b)), el('span', { class: 'lbcount' }, `Part ${bi + 1} of ${s.lesson.length}`)), el('h2', {}, b.t));
      if (C.unit.tiny && ('speechSynthesis' in window)) card.append(el('button', { type: 'button', class: 'btn small ghost readq', onclick: () => QE.speak([b.t].concat(b.p || [], b.q ? [b.q] : [], b.a ? [b.a] : []).join('. ')) }, '🔊 Read to me'));
      fillBlock(card, b, live);
      body.append(card);
      (stopFor[bi] || []).forEach(addStop);
    });
    if (s.pdf && s.pdf.length) body.append(pdfCard(s));   // at the end: back to the document, then Start practice
    drawStatus();
    // an older film kept beside a lesson that no longer uses it: plays without pause questions and does not count
    if (s.xv) m.append(el('section', { class: 'card', id: 'extraFilm' }, el('p', { class: 'eyebrow', style: 'margin:0' }, 'Extra film'), el('h2', { style: 'margin:4px 0 6px' }, s.xv.title), el('p', { class: 'muted', style: 'margin:0 0 12px' }, 'You do not need this film to finish the lesson.'), gramVideo(s, { name: s.xv.title, v: s.xv, from: 0, to: s.xv.dur, kid: true, label: 'Extra film: ' + s.xv.title })));
  }

  /* ---------- Speaking room (ESL): a spoken conversation with the Camday tutor about the lesson topic ----------
     The browser turns speech into text (Web Speech API) and reads the tutor's reply aloud; typing always works too.
     Replies come from the AI tutor (api/speak.js) when the learner is signed in; otherwise a scripted partner built from the lesson's words answers. */
  const SPEAK_TURNS = 6;
  function viewSpeak(sid) {
    const s = Core.sec(sid), m = $main(); if (!s || !Core.IS_ESL) return go('u-' + Core.UNO);
    const lock = Core.secLock(st, s);
    subbar('', el('a', { class: 'back', href: '#u-' + Core.UNO }, `← Unit ${Core.UNO}: ${C.unit.title}`), el('span', { class: 'sep' }), el('span', { class: 'ttl' }, `Speaking ${s.id} · ${s.title}`));
    if (lock) { m.append(bar(`Section ${s.id} · Speaking`), lockScreen(`Section ${s.id} is locked`, lock.reason, [lock])); return; }
    st.last = { route: 'sp-' + R(sid) }; st.speak = st.speak || {}; Core.persist();
    const lv = Core.stageNo(Core.STAGE), goal = s.objs.map(o => (C.objectives[o] || {}).t || '').filter(Boolean).join(' '), words = (s.vocab || []).map(v => v.w).slice(0, 10);
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    const T = { hist: [], used: {}, fixes: [], n: 0, busy: false, over: false, ai: false, lens: [] };
    const norm = x => String(x).toLowerCase().replace(/[^a-z' ]+/g, ' ');
    const markUsed = text => { const a = ' ' + norm(text) + ' '; words.forEach(w => { const k = norm(w).trim(); if (k && (a.includes(' ' + k + ' ') || a.includes(' ' + k + 's '))) T.used[w] = true; }); };
    // the scripted partner: asks about the topic, then asks for the lesson's words one by one
    const left = () => words.filter(w => !T.used[w]);
    const script = last => {
      if (!T.hist.length) return { reply: `Hello! Today we talk about this: ${s.title}${/[.!?]$/.test(s.title) ? '' : '.'} Tell me one thing about it.` };
      const short = last.trim().split(/\s+/).length < (lv <= 3 ? 2 : 4), w = left()[0];
      const praise = short ? 'Good start. Try a longer answer next time.' : ['Well done.', 'Good answer.', 'Nice sentence.', 'Great.'][T.n % 4];
      const ask = T.n === SPEAK_TURNS - 1 ? 'Last one: what is the best thing you learned in this lesson?' : w ? `Can you say a sentence with the word “${w}”?` : T.n % 2 ? `Tell me more about ${s.title.toLowerCase()}.` : 'Now ask me a question about it.';
      return { reply: praise + ' ' + ask };
    };
    const ask = async end => { let r = null;
      if (Backend.speak && Core.S.me && !isGuest() && Core.hasTutor()) r = await Backend.speak({ learnerId: st.id, stage: lv, topic: `${C.unit.title}: ${s.title}`, goal, words, history: T.hist, end: !!end });
      if (r && r.via === 'ai') { T.ai = true; return r; }
      return null; };

    const wordsBox = el('div', { class: 'spwords' }), turnsBox = el('span', { class: 'spturn', id: 'spTurn' });
    const drawHead = () => { wordsBox.textContent = ''; words.forEach(w => wordsBox.append(el('span', { class: 'spw' + (T.used[w] ? ' on' : '') }, T.used[w] ? '✓ ' : '', w))); turnsBox.textContent = T.over ? 'Finished' : `Turn ${Math.min(T.n + 1, SPEAK_TURNS)} of ${SPEAK_TURNS}`; };
    m.append(el('section', { class: 'card sphead' }, el('p', { class: 'eyebrow', style: 'margin:0' }, `${Core.stageLabel()} · Unit ${Core.UNO} · Speaking ${s.id}`), el('h1', { style: 'margin:4px 0 10px' }, `Talk about: ${s.title}`),
      el('div', { class: 'lmeta' }, el('span', {}, `${SPEAK_TURNS} turns`), el('span', {}, 'About 5 minutes'), turnsBox),
      el('div', { class: 'lgoalbox' }, el('span', { class: 'hl' }, 'Try to use these words'), words.length ? wordsBox : el('p', { class: 'muted', style: 'margin:4px 0 0' }, goal))));
    const chat = el('div', { class: 'spchat', id: 'spChat', 'aria-live': 'polite' });
    const input = el('input', { type: 'text', id: 'spInput', maxlength: 300, autocomplete: 'off', placeholder: SR ? 'Tap the microphone and speak, or type here' : 'Type your answer here', 'aria-label': 'Your answer' });
    const send = el('button', { class: 'btn primary', type: 'button', id: 'spSend' }, 'Send', el('span', { class: 'arr' }, ' →'));
    const mic = SR ? el('button', { class: 'spmic', type: 'button', id: 'spMic', 'aria-label': 'Speak your answer', 'aria-pressed': 'false', html: (window.CamEmoji && CamEmoji.el('microphone', 30) || { outerHTML: '' }).outerHTML }) : null;
    const status = el('p', { class: 'spstatus muted', id: 'spStatus' }, SR ? 'Tap the microphone, speak, then stop. You can also type.' : 'This browser cannot listen. Type your answers, or open Camday in Chrome to speak.');
    const row = el('div', { class: 'sprow' }, mic, input, send);
    const room = el('section', { class: 'card sproom' }, chat, row, status,
      el('p', { class: 'muted small', style: 'margin:6px 0 0' }, 'Your browser turns your voice into text. Camday does not record or keep your voice. Do not share your full name, address or school.'));
    m.append(room);
    const bubble = (who, text, fix) => { const b = el('div', { class: 'spb ' + who }, el('small', {}, who === 'a' ? 'Camday tutor' : st.alias || 'You'), el('p', {}, text),
      who === 'a' ? el('button', { type: 'button', class: 'sphear', 'aria-label': 'Hear it again', onclick: () => QE.speak(text) }, 'Hear again') : null);
      chat.append(b); if (fix) chat.append(el('div', { class: 'spfix' }, el('b', {}, 'A better way to say it: '), fix.better)); chat.scrollTop = chat.scrollHeight; return b; };
    const typing = () => { const t = el('div', { class: 'spb a wait' }, el('small', {}, 'Camday tutor'), el('p', {}, '…')); chat.append(t); chat.scrollTop = chat.scrollHeight; return t; };
    const setBusy = on => { T.busy = on; send.disabled = on; input.disabled = on; if (mic) mic.disabled = on; };
    const tutorSay = (r) => { T.hist.push({ r: 'a', t: r.reply }); bubble('a', r.reply); try { QE.speak(r.reply); } catch (e) { } };
    async function finish() {
      T.over = true; drawHead(); row.hidden = true; status.hidden = true; const w = typing();
      const r = await ask(true); w.remove();
      const usedN = Object.keys(T.used).length, avg = T.lens.length ? T.lens.reduce((a, b) => a + b, 0) / T.lens.length : 0;
      const stars = r ? r.stars : (usedN >= Math.min(3, words.length) && avg >= (lv <= 3 ? 3 : 5) ? 3 : usedN >= 1 || avg >= 3 ? 2 : 1);
      const fixes = (r && r.fixes && r.fixes.length ? r.fixes : T.fixes).slice(0, 3);
      const prev = st.speak[s.id] || { n: 0, best: 0 }; st.speak[s.id] = { n: prev.n + 1, best: Math.max(prev.best, stars), at: Date.now() }; Core.persist();
      Backend.track('speak_done', { learner: st.id, unit: Core.UNIT, sec: sid, stars, ai: T.ai });
      room.append(el('div', { class: 'spsum', id: 'spSummary' }, el('span', { class: 'hl' }, 'Conversation finished'), el('h2', {}, '★'.repeat(stars) + '☆'.repeat(3 - stars) + (stars === 3 ? '  Excellent speaking' : stars === 2 ? '  Good speaking' : '  A good start')),
        el('p', {}, r && r.summary ? r.summary : `You answered ${T.lens.length} times and used ${usedN} of the ${words.length} lesson words.`),
        (r && r.good && r.good.length) ? el('ul', { class: 'spgood' }, ...r.good.map(x => el('li', {}, x))) : null,
        fixes.length ? el('div', { class: 'spfixes' }, el('b', {}, 'Say it better next time'), ...fixes.map(x => el('p', {}, el('s', {}, x.said), ' → ', el('b', {}, x.better)))) : null,
        left().length ? el('p', { class: 'muted' }, 'Words to try next time: ' + left().join(', ')) : null,
        el('div', { class: 'btnrow' }, el('button', { class: 'btn primary', type: 'button', id: 'spAgain', onclick: () => render() }, 'Talk again'), el('a', { class: 'btn', href: '#u-' + Core.UNO }, 'Back to the unit'))));
      confetti && stars === 3 && confetti();
    }
    async function say(text) {
      text = String(text || '').trim().slice(0, 300); if (!text || T.busy || T.over) return;
      input.value = ''; setBusy(true); markUsed(text); T.lens.push(text.split(/\s+/).length); T.n++;
      const mine = bubble('u', text); T.hist.push({ r: 'u', t: text }); drawHead();
      if (T.n >= SPEAK_TURNS) { setBusy(false); return finish(); }
      const w = typing(); const r = (await ask(false)) || script(text); w.remove();
      if (r.fix) { T.fixes.push(r.fix); mine.after(el('div', { class: 'spfix' }, el('b', {}, 'A better way to say it: '), r.fix.better)); }
      tutorSay(r); setBusy(false); input.focus();
    }
    send.addEventListener('click', () => say(input.value)); input.addEventListener('keydown', e => { if (e.key === 'Enter') say(input.value); });
    if (mic) { let rec = null, on = false;
      const stop = () => { on = false; mic.classList.remove('on'); mic.setAttribute('aria-pressed', 'false'); try { rec && rec.stop(); } catch (e) { } };
      mic.addEventListener('click', () => { if (on) return stop();
        try { window.speechSynthesis && window.speechSynthesis.cancel(); rec = new SR(); rec.lang = 'en-GB'; rec.interimResults = true; rec.maxAlternatives = 1;
          let fin = '';
          rec.onresult = ev => { let txt = ''; for (let i = 0; i < ev.results.length; i++) { txt += ev.results[i][0].transcript; if (ev.results[i].isFinal) fin = txt; } input.value = txt; };
          rec.onerror = ev => { status.textContent = ev.error === 'not-allowed' ? 'The microphone is blocked. Allow it in your browser, or type your answer.' : 'I could not hear you. Try again, or type your answer.'; stop(); };
          rec.onend = () => { const v = (fin || input.value).trim(); stop(); if (v) say(v); };
          rec.start(); on = true; mic.classList.add('on'); mic.setAttribute('aria-pressed', 'true'); status.textContent = 'Listening… speak now, then tap the microphone to stop.';
        } catch (e) { status.textContent = 'The microphone did not start. Type your answer instead.'; } });
      window.addEventListener('hashchange', stop, { once: true }); }
    drawHead(); setBusy(true); const w0 = typing();
    ask(false).then(r => { w0.remove(); tutorSay(r || script('')); setBusy(false); });
  }

  /* ---------- exercises (question card + solution panel) ---------- */
  /* ---------- experiment room (Primary): a virtual lab and an experiment to try at home ---------- */
  let labStop = null;
  /* ---------- Primary focus room: practice and experiments open full screen, one thing at a time.
     Learners can leave whenever they like; if the round is not finished, a reminder asks them to finish it first. ---------- */
  const Focus = { on: false, route: '', left: () => 0, what: '' };
  const ROUND = 8;
  function focusOff() { Focus.on = false; Focus.route = ''; document.body.classList.remove('focus-mode'); }
  function focusOn(route, left, what, detail) { Focus.on = true; Focus.route = route; Focus.left = left; Focus.what = what; Focus.detail = detail || null; document.body.classList.add('focus-mode'); }
  // what is still to do, in words a young learner understands
  function leftText(what, n) { return what === 'lab' ? 'You have not finished the virtual lab yet.' : `You still have ${n} Easy question${n > 1 ? 's' : ''} to do.`; }
  // Leaving before the round is finished: a reminder, then the learner decides. Answers are already saved.
  let leaveAsk = null;
  function confirmLeave(to, done) {
    if (leaveAsk) leaveAsk(); const n = Focus.left(), what = Focus.what;
    const body = el('div', { class: 'leaveask' }, ...(Focus.detail ? Focus.detail() : [el('p', { class: 'big' }, leftText(what, n)),
      el('p', {}, what === 'lab' ? 'Finish the experiment to complete this topic.' : 'Finish them to open the next lesson.')]),
      el('p', { class: 'muted' }, 'Your work is saved, so you can come back and finish any time.'));
    leaveAsk = modal('Not finished yet!', body, [
      { t: 'Leave for now', cls: 'ghost', on: () => { leaveAsk = null; if (done) done(); focusOff(); go(to); } },
      { t: 'Keep going', cls: 'primary', on: () => { leaveAsk = null; } }]);
    const kg = [...document.querySelectorAll('.modal .btn')].pop(); if (kg) { kg.id = 'keepGoing'; kg.previousElementSibling && (kg.previousElementSibling.id = 'leaveAnyway'); kg.focus(); }
  }
  // the room's own exit button: leaves straight away when the round is done, otherwise reminds first
  function exitBtn(to, done) {
    return el('button', { type: 'button', class: 'btn small fexit', id: 'leaveRoom', title: 'Leave the room', onclick: () => { if (Focus.left() > 0) confirmLeave(to, done); else { if (done) done(); focusOff(); go(to); } } }, '✕ Exit');
  }
  function focusFrame(icon, title, sub) {
    const room = el('div', { class: 'froom', role: 'dialog', 'aria-modal': 'true', 'aria-label': title });
    const head = el('div', { class: 'fhead' }, el('span', { class: 'fico', 'aria-hidden': 'true' }, icon), el('div', { class: 'ftitle' }, el('b', {}, title), el('small', {}, sub)));
    const prog = el('div', { class: 'fprog' }); const body = el('div', { class: 'fbody' }); const foot = el('div', { class: 'ffoot' });
    room.append(head, prog, body, foot); $main().append(room); return { room, head, prog, body, foot };
  }
  function focusDone(F, title, text, btns) {
    F.body.innerHTML = ''; F.foot.innerHTML = ''; burst(F.body);
    F.body.append(el('section', { class: 'card fdone' }, el('div', { class: 'fbig', 'aria-hidden': 'true' }, '🎉'), el('h2', {}, title), el('p', {}, text),
      el('div', { class: 'fchoices' }, ...btns.map(b => el('button', { type: 'button', class: 'btn big ' + (b.cls || ''), id: b.id || null, onclick: b.on }, b.t)))));
  }
  function viewTapRoom(s, gram) {
    const route = (gram ? 'gr-' : 'ex-') + R(s.id), left = () => Core.reqLeft(st, s).length, g = gramOf(s);
    const open = k => (s[k] || []).some(q => q.tap && !(st.items[q.id] || {}).done);
    const items = gram ? s.grq : left() ? s.req : open('adv') && !open('prac') ? s.adv : s.prac.length ? s.prac : s.req;   // Core first, then Practice, then the thinking questions (the lesson's third star); the grammar room plays the grammar round
    st.last = { route }; Core.persist(); focusOn(route, gram ? () => 0 : left, 'practice');
    const inner = el('div', { class: 'tp-in' });
    $main().append(el('div', { class: 'tp-room', role: 'dialog', 'aria-modal': 'true', 'aria-label': `${s.id} ${s.title}` }, inner));
    let T = null; const leave = () => { T.stop(); focusOff(); go('u-' + Core.UNO); };   // answers are saved as they are given
    addEventListener('hashchange', () => T.stop(), { once: true });
    // background music (the app's own generated music), kept quiet under Puddle and the book recordings; it stops when the room is left
    const M = window.Islands && Islands.music, music = M && { get on() { return M.on; },
      toggle() { if (M.on) M.stop(); else if (M.start()) M.duck(true); setMusicPref(M.on); }, auto() { if (musicPref() && !M.on && M.start()) M.duck(true); } };
    T = CamTap.run(inner, items, { rec: q => { const r = st.items[q.id] = st.items[q.id] || { tries: 0 }; Core.banked(st, q.id, r); return r; }, seen: q => st.items[q.id], save: () => Core.persist(), back: leave, music, finished: () => { if (!gram && journeyDue('unit')) leave(); },
      gram: gram && g ? { video: g.from != null ? () => gramVideo(s, g) : null, rule: g.name, ex: g.ex[0] || '', cards: (s.cards || []).filter(c => c.t == null).map(c => () => extraCard(c, Core.vstate(st, s.id))) } : null,
      toGram: !gram && g ? () => { T.stop(); focusOff(); document.querySelector('.tp-room') && document.querySelector('.tp-room').remove(); viewTapRoom(s, true); } : null });
  }
  function viewFocusPractice(s) {
    if (Core.TAP && window.CamTap) return viewTapRoom(s);   // ESL Stage 1: one listen-and-tap room (book audio, read, say)
    // full-screen practice room: choose Easy (Core), Medium (Practice) or Hard (Challenge) and any question, like a worksheet task.
    // The room closes only when the Core questions are done (then "Exit task" opens).
    const route = 'ex-' + R(s.id); UI.fl = UI.fl || {}; const key = `${Core.STAGE}:${Core.UNO}:${route}`;
    if (s.rd && !s.rdq) s.rdq = [s.rd.first, ...s.rd.close, ...s.rd.lang, s.rd.write];   // ESL 7–9: the lesson's text is read inside Practice
    if (!s.grq) { const g = gramOf(s); s.grq = g ? g.qs : []; }   // ESL: the lesson's grammar questions, as their own level
    // Science and Maths 7–9: four levels Easy → Medium → Hard → Challenge across every pool (shared/practice-levels.js); lesson completion still counts Core (req)
    const four = PracticeLevels.applies(Core.STAGE), L = four ? PracticeLevels.byLevel(s) : s, PK = { E: 'req', M: 'prac', H: 'adv', C: 'ext' };
    const LV = (four ? [['E', 'Easy', '🟢', 'One step'], ['M', 'Medium', '🟡', 'Apply'], ['H', 'Hard', '🔴', 'Multi-step'], ['C', 'Challenge', '⚫', 'Open problem']]
      : [['req', 'Easy', '🟢', 'Core'], ['prac', 'Medium', '🟡', 'Practice'], ['rdq', 'Reading', '📖', 'The text'], ['grq', 'Grammar', '🔤', 'Use of English'], ['adv', 'Hard', '🔴', 'Challenge'], ['ext', 'Extreme', '⚫', 'Extreme'], ['more', 'Extra', '🔵', 'More practice']]).filter(([k]) => L[k] && L[k].length);
    const notDone = q => !(st.items[q.id] || {}).done, isCore = q => four && s.req.includes(q);
    const at = q => { for (const [k] of LV) { const i = L[k].indexOf(q); if (i >= 0) return { tab: k, i }; } return null; };   // a question's place in the four levels
    let P = UI.fl[key]; if (four && P && !LV.some(x => x[0] === P.tab)) P = UI.fl[key] = at((s[P.tab] || [])[P.i]);   // a position saved with an old tab id (req/prac/adv/more/ext)
    if (UI.rdTab === s.id && s.rdq) { UI.rdTab = null; P = UI.fl[key] = { tab: 'rdq', i: Math.max(0, s.rdq.findIndex(notDone)) }; }
    if (UI.grTab === s.id && s.grq.length) { UI.grTab = null; P = UI.fl[key] = { tab: 'grq', i: Math.max(0, s.grq.findIndex(notDone)) }; }
    if (!P && four) P = UI.fl[key] = at(Core.reqLeft(st, s)[0] || LV.flatMap(([k]) => L[k]).find(notDone)) || { tab: LV[0][0], i: 0 };
    if (!P) { const k0 = Core.reqLeft(st, s).length ? 'req' : (s.prac.some(notDone) ? 'prac' : 'req'); P = UI.fl[key] = { tab: k0, i: Math.max(0, s[k0].findIndex(notDone)) }; }
    const coreLeft = () => Core.reqLeft(st, s).length;
    // exit confirmation (four levels): which required questions are left, by level and number as the room shows them
    const leftList = () => { const p = lp(s); return [el('p', { class: 'big' }, `You still have ${p.requiredLeft.length} of the ${p.required} required questions to do:`),
      el('ul', { class: 'leftqs', id: 'leftQs' }, ...p.requiredLeft.map(q => { const a = at(q) || { tab: 'E', i: 0 }; return el('li', {}, `${PracticeLevels.NAME[a.tab]} · Q${a.i + 1}`); })),
      el('p', {}, `Finish them to complete lesson ${s.id} and open the next lesson. The other ${p.optional} questions are optional.`)]; };
    focusOn(route, coreLeft, 'practice', four ? leftList : null);
    const F = focusFrame('🎯', `${s.id} ${s.title}`, four ? PracticeLevels.rule(lp(s)) : 'Practice room · pick a level and any question');
    const leaveBtn = exitBtn('u-' + Core.UNO, () => { if (!coreLeft()) UI.fl[key] = null; });
    if (s.vocab && s.vocab.length && window.Primary) {   // the lesson's words, in a drawer inside the room
      const wb = Primary.wordBank(s); const fresh = !s.req.some(q => (st.items[q.id] || {}).tries);
      const drawer = el('div', { class: 'fwords' }, wb);
      const wbtn = el('button', { type: 'button', class: 'btn small fwbtn' + (fresh ? ' glow' : ''), id: 'wordsBtn', 'aria-expanded': 'false', onclick: () => { const o = drawer.classList.toggle('open'); wbtn.classList.remove('glow'); wbtn.setAttribute('aria-expanded', String(o)); QE.setTxt(wbtn, o ? '✕ Close words' : '📒 Words'); } }, '📒 Words');
      F.head.append(wbtn); F.head.after(drawer);
    }
    if (hasNotes()) F.head.append(el('button', { type: 'button', class: 'btn small fwbtn', id: 'reviewNotes', onclick: () => openReader(s.id) }, '📖 Notes'));
    if (s.pdf && s.pdf.length) F.head.append(el('button', { type: 'button', class: 'btn small fwbtn', id: 'reviewPdf', onclick: () => openBook(s) }, ...(s.pdf[0].kind === 'revision' ? ['📄 ', el('span', { class: 'flong' }, 'Revision '), 'Note'] : ['📄 ', el('span', { class: 'flong' }, 'Review the '), 'PDF'])));   // phones show the short label
    const repBtn = el('button', { type: 'button', class: 'btn small ghost fexit', id: 'reportQ', title: 'Report a problem with this question', 'aria-label': 'Report a problem with this question' }, '⚑');
    F.head.append(repBtn, leaveBtn);
    const levels = el('div', { class: 'flevels', role: 'tablist' }); const strip = el('div', { class: 'fstrip' });
    F.prog.append(levels, strip);
    const list = () => L[P.tab];
    const drawTop = () => {
      levels.innerHTML = ''; strip.innerHTML = '';
      LV.forEach(([k, name, dot, what]) => { const qs = L[k], d = qs.filter(q => !notDone(q)).length, need = four ? qs.some(q => isCore(q) && notDone(q)) : k === 'req' && d < qs.length;
        levels.append(el('button', { type: 'button', role: 'tab', class: 'flv lv-' + (four ? PK[k] : k) + (P.tab === k ? ' on' : ''), 'aria-selected': String(P.tab === k), id: 'lv-' + k, onclick: () => { P.tab = k; P.i = Math.max(0, qs.findIndex(notDone)); show(); } },
          el('span', { class: 'fdot', 'aria-hidden': 'true' }, dot), el('b', {}, name), el('small', {}, `${what} · ${d}/${qs.length}`), need ? el('i', { class: 'fneed', title: four ? 'Has required questions: they finish the lesson' : null }, four ? 'required' : 'needed') : null)); });
      const qs = list(); const d = qs.filter(q => !notDone(q)).length;
      strip.append(el('div', { class: 'fpct' }, el('span', { style: `width:${Math.round(d / qs.length * 100)}%` })), el('small', { class: 'fpctn' }, `${Math.round(d / qs.length * 100)}%`),
        el('div', { class: 'fqs' }, ...qs.map((q, i) => { const r = st.items[q.id] || {};
          return el('button', { type: 'button', class: 'fq' + (i === P.i ? ' cur' : '') + (r.done ? (r.ok ? ' ok' : ' half') : r.tries ? ' bad' : '') + (isCore(q) && !r.done ? ' core' : ''), 'aria-label': `Question ${i + 1}${r.done ? ', done' : isCore(q) ? ', required to finish the lesson' : ''}`, onclick: () => { P.i = i; show(); } }, 'Q' + (i + 1)); })));
      leaveBtn.title = coreLeft() ? `Leave the room (${coreLeft()} ${four ? 'required' : 'Easy'} questions still to do)` : 'Leave the practice room';
    };
    const levelDone = () => {
      const qs = list(); const k = P.tab; const right = qs.filter(q => (st.items[q.id] || {}).ok && (st.items[q.id] || {}).tries === 1).length;
      const i = C.sections.indexOf(s), nxt = C.sections[i + 1]; const exit = to => () => { focusOff(); UI.fl[key] = null; go(to); };
      const btns = []; LV.forEach(([k2, name]) => { if (k2 !== k && L[k2].some(notDone)) btns.push({ t: `Try ${name} ▶`, cls: k2 === (four ? 'M' : 'prac') ? 'gold' : '', id: 'go-' + k2, on: () => { P.tab = k2; P.i = Math.max(0, L[k2].findIndex(notDone)); show(); } }); });
      if (s.lab) btns.push({ t: '🧪 Experiment room', id: 'toLab', on: exit('lab-' + R(s.id)) });
      if (nxt && Core.secDone(st, s)) btns.push({ t: `Next lesson ${nxt.id} →`, cls: 'primary', on: exit('v-' + R(nxt.id)) });
      if (!coreLeft()) btns.push({ t: 'Exit task', id: 'finishRoom', on: exit('u-' + Core.UNO) });
      const name = (LV.find(x => x[0] === k) || [])[1];
      focusDone(F, `${name} questions finished!`, `⭐ ${right} of ${qs.length} right first time. ${(four ? !coreLeft() : k === 'req') && nxt ? `Lesson ${nxt.id} is now open.` : ''}`, btns);
      if (window.Sfx) Sfx.play('xong-practice');
      drawTop(); xpTick(); refreshToc();
    };
    function gameBreak(after) {
      const words = secGameWords(s); P.games = (P.games || 0) + 1; const G = Games.GAMES[(P.games - 1) % Games.GAMES.length];
      F.body.innerHTML = ''; F.foot.innerHTML = '';
      const back = () => { P.sinceGame = 0; after(); };
      F.body.append(el('section', { class: 'card gbreak', id: 'gameBreak', style: 'text-align:center;padding:30px' }, el('div', { style: 'font-size:56px', 'aria-hidden': 'true' }, G.icon),
        el('h2', { style: 'margin:6px 0' }, `Game time: ${G.name}!`), el('p', { class: 'muted' }, `A quick round with the words from ${s.id} – ${words.slice(0, 5).map(w => w.w).join(', ')}${words.length > 5 ? '…' : ''}. Then back to your questions.`),
        el('div', { class: 'btnrow', style: 'justify-content:center' }, el('button', { type: 'button', class: 'btn big gold shine', id: 'gbPlay', onclick: () => {
          F.body.innerHTML = ''; const host = el('div'); F.body.append(host); st.games = st.games || {}; const rec0 = st.games[s.id] || { n: 0, best: 0, by: {} };
          Games.play(host, Object.assign(gameCtx(), { pool: words, short: true, cont: { label: 'Back to practice ▶', fn: back },
            onFinish: r => { rec0.n++; rec0.best = Math.max(rec0.best, r.score); rec0.by[r.id] = Math.max(rec0.by[r.id] || 0, r.score); st.games[s.id] = rec0; Core.persist(); refreshToc(); } }), G.id); } }, '▶ Play'),
          el('button', { type: 'button', class: 'btn big ghost', id: 'gbSkip', onclick: back }, 'Skip for now'))));
    }
    function show() {
      st.last = { route, tab: P.tab, idx: P.i }; Core.persist();
      drawTop(); F.body.innerHTML = ''; F.foot.innerHTML = '';
      const qs = list(); P.i = Math.min(Math.max(0, P.i), qs.length - 1); const q = qs[P.i]; const rec = st.items[q.id] = st.items[q.id] || { tries: 0 };
      let mark = () => {};
      if (P.tab === 'grq') { const g = gramOf(s); if (g) F.body.append(gramPanel(s, g, P.i === 0)); }
      if (P.tab === 'rdq') {   // the text stays above every reading question; the evidence paragraph lights up after an answer
        const X = s.rd, paras = el('ol', { class: 'rdtext' }, ...X.paras.map((p, i) => el('li', { 'data-n': i + 1 }, p)));
        mark = n => paras.querySelectorAll('li').forEach(li => li.classList.toggle('ev', +li.dataset.n === n));
        const nx = s.rdq.find(x => notDone(x) && x.ev);
        F.body.append(el('details', { class: 'card rdbox', id: 'rdText', open: '' }, el('summary', {}, el('b', {}, `📖 ${X.title}`), el('span', { class: 'muted' }, ` · ${X.genre}`)),
          P.i === 0 ? el('div', { class: 'rdbefore' }, el('p', {}, X.before.intro), el('ul', { class: 'rdwords' }, ...X.before.words.map(([w, d]) => el('li', {}, el('b', {}, w), ' – ' + d))), el('p', { class: 'rdq' }, '❓ ' + X.before.question)) : null,
          paras, el('p', { class: 'muted small' }, X.source),
          el('p', { class: 'rdstat', role: 'status' }, `Done ${s.rdq.length - s.rdq.filter(notDone).length}/${s.rdq.length} reading tasks` + (nx ? ` · continue from paragraph ${nx.ev}` : ''))));
        if (q.ev && rec.done) mark(q.ev);
      }
      const card = el('section', { class: 'card qcard fcard' }); F.body.append(card);
      const prev = el('button', { type: 'button', class: 'btn big ghost', disabled: P.i === 0, onclick: () => { P.i--; show(); } }, '◀ Back');
      const last = P.i === qs.length - 1;
      const next = el('button', { type: 'button', class: 'btn big gold shine', id: 'nextQ', disabled: !rec.done }, last ? 'Finish ✓' : 'Next ▶');
      const advance = () => { if (!qs.some(notDone)) { levelDone(); return; } const j = qs.findIndex((x, k) => k > P.i && notDone(x)); P.i = j >= 0 ? j : qs.findIndex(notDone); show(); F.room.scrollTop = 0; };
      // Stages 1–5: every 4 questions, a short word game with this lesson's words, then back to the practice
      next.onclick = () => { if (!rec.done) return; if ((P.sinceGame || 0) >= 4 && secGameWords(s).length && qs.some(notDone)) { gameBreak(advance); return; } advance(); };
      F.foot.append(prev, next); repBtn.onclick = () => reportQuestion(q);
      const lvI = LV.find(x => x[0] === P.tab) || [];
      QE.practice(q, card, { num: P.i + 1, of: qs.length, level: lvI[1], levelKey: 'lv-' + (four ? PK[P.tab] : P.tab), rec, free: Core.banked(st, q.id, rec), seed: st.id, save: () => Core.persist(), onCheck: onCheck(card, q, rec), onDone: () => { rec.done = true; if (q.ev) mark(q.ev); P.sinceGame = (P.sinceGame || 0) + 1; Core.persist(); next.disabled = false; drawTop(); xpTick(); refreshToc(); setTimeout(() => next.scrollIntoView({ block: 'nearest', behavior: 'smooth' }), 150); } });
    }
    show();
  }
  function viewLab(sid) {
    const s = Core.sec(sid), m = $main(); if (!s || !s.lab) return go('u-' + Core.UNO);
    if (Core.IS_PRIMARY && !Core.secLock(st, s)) {   // the experiment room opens full screen until the virtual lab is finished
      if (labStop) { try { labStop(); } catch (e) { } labStop = null; }
      st.last = { route: 'lab-' + R(sid) }; Core.persist(); UI.labTab = UI.labTab || {};
      const LS = () => ((st.labs || {})[s.id] || {}); const route = 'lab-' + R(sid);
      focusOn(route, () => (LS().v || {}).done ? 0 : 1, 'lab');
      const F = focusFrame('🧪', `${s.id} ${s.lab.title}`, 'Experiment room · do the virtual lab, then try it at home');
      F.head.append(exitBtn('u-' + Core.UNO));
      const leaveRow = () => { F.foot.innerHTML = ''; if (!(LS().v || {}).done) { F.foot.append(el('span', { class: 'muted' }, 'Finish the virtual lab to complete this topic.')); return; }
        const i = C.sections.indexOf(s), nxt = C.sections[i + 1];
        F.foot.append(el('button', { type: 'button', class: 'btn big', id: 'finishLab', onclick: () => { focusOff(); go('u-' + Core.UNO); } }, 'Finish'),
          nxt && Core.secDone(st, s) ? el('button', { type: 'button', class: 'btn big primary', onclick: () => { focusOff(); go('v-' + R(nxt.id)); } }, `Next lesson ${nxt.id} →`) : ''); };
      F.body.append(Primary.labRoom(s, st, { tab: UI.labTab[sid] || 'v', setTab: k => { UI.labTab[sid] = k; render(); }, persist: () => { Core.persist(); xpTick(); refreshToc(); leaveRow(); }, toast, onLeave: f => { labStop = f; } }));
      leaveRow(); return;
    }
    if (labStop) { try { labStop(); } catch (e) { } labStop = null; }
    const lock = Core.secLock(st, s);
    subbar('blue', el('a', { class: 'back', href: '#u-' + Core.UNO }, `← Unit ${Core.UNO}: ${C.unit.title}`), el('span', { class: 'ttl' }, `${s.id} ${s.title} · Experiment room`));
    if (lock) { m.append(bar(`Section ${s.id} · Experiments`), lockScreen(`The experiments for ${s.id} are locked`, lock.reason, [lock])); return; }
    st.last = { route: 'lab-' + R(sid) }; Core.persist();
    UI.labTab = UI.labTab || {};
    m.append(bar(`Unit ${Core.UNO} › ${s.id} › Experiment room`), tocBtn(), el('section', { class: 'card lessonhead' }, el('p', { class: 'eyebrow', style: 'margin:0' }, `${Core.stageLabel()} · Unit ${Core.UNO} · ${s.id}`), el('h1', { style: 'margin:4px 0 6px' }, `🧪 ${s.lab.title}`),
      el('p', { class: 'muted', style: 'margin:0' }, 'Work like a scientist: predict, change one thing, measure, record and conclude. Do the virtual lab here, then try the real experiment at home with an adult.')),
      Primary.labRoom(s, st, { tab: UI.labTab[sid] || 'v', setTab: k => { UI.labTab[sid] = k; render(); }, persist: () => { Core.persist(); xpTick(); refreshToc(); }, toast, onLeave: f => { labStop = f; } }));
  }
  async function viewExperiment() {   // the unit's one hands-on experiment (web/exp.js, its code in web/exp/); passing it opens the Unit Test
    const m = $main(), id = Core.unitId(Core.UNO);
    if (!(window.CamExp && CamExp.get(id))) return go('u-' + Core.UNO);
    let def; try { def = await CamExp.load(id); } catch (e) { m.append(el('div', { class: 'card' }, 'The experiment could not load. Check your connection and try again.')); return; }
    if (!def) return go('u-' + Core.UNO);
    if (location.hash !== '#xp') return;   // moved on while it loaded
    if (isGuest()) { m.append(guestWall('Create an account and choose a plan to open the experiment')); return; }
    if (labStop) { try { labStop(); } catch (e) { } labStop = null; }
    subbar('blue', el('a', { class: 'back', href: '#u-' + Core.UNO }, `← Unit ${Core.UNO}: ${C.unit.title}`), el('span', { class: 'ttl' }, 'Unit experiment'));
    st.last = { route: 'xp' }; Core.persist();
    const r = CamExp.room(Object.assign({ next: '#test' }, def), st.exp, rec => { st.exp = rec; Core.persist(); refreshToc(); });
    labStop = r.stop;
    m.append(bar(`Unit ${Core.UNO} › Unit experiment`), tocBtn(), el('section', { class: 'card xp-room' }, r));
    const bk = (await bookIndex())[id.replace(/^stage(\d+)-unit/, 's$1u')], xs = bk && bk.secs && bk.secs.experiment;   // the same experiment as a worksheet in the unit's lesson PDF
    if (xs && bk.pdf) r.querySelector('.xp-head').append(el('a', { class: 'btn small', id: 'xpSheet', href: `${bk.pdf}#page=${xs[0]}`, target: '_blank', rel: 'noopener' }, '🖨 Worksheet to print (PDF)'));
  }
  function viewGrammar(sid) {   // ESL: the lesson's grammar – its video part (from the lesson video), rule and examples, then its practice
    const s = Core.sec(sid), m = $main(), g = gramOf(s); if (!g) return go(s ? 'v-' + R(sid) : 'home');
    const lock = Core.secLock(st, s);
    if (g.kid && !lock && window.CamTap) return viewTapRoom(s, true);   // Stages 1–2: the grammar room – the video, then the grammar game
    subbar('', el('a', { class: 'back', href: '#u-' + Core.UNO }, `← Unit ${Core.UNO}: ${C.unit.title}`), el('span', { class: 'sep' }), el('span', { class: 'ttl' }, `Lesson ${s.id} · Grammar`));
    if (lock) { m.append(bar(`Section ${s.id} · Grammar`), lockScreen(`Section ${s.id} is locked`, lock.reason, [lock])); return; }
    st.last = { route: 'gr-' + R(sid) }; Core.persist();
    const d = g.qs.filter(q => (st.items[q.id] || {}).done).length;
    m.append(bar(`Unit ${Core.UNO} › ${s.id} › Grammar`), tocBtn(), el('section', { class: 'card', id: 'grammarCard', style: 'padding:22px 24px;max-width:860px;margin:0 auto' },
      el('p', { class: 'eyebrow', style: 'margin:0' }, `Grammar · Lesson ${s.id}`), el('h2', { style: 'margin:4px 0 12px' }, g.name),
      g.from != null ? gramVideo(s, g) : el('p', { class: 'muted' }, 'The video for this lesson is being made. Read the rule and try the questions.'),
      g.rule ? el('p', { style: 'font-size:17px;margin:14px 0 10px' }, g.rule) : null,
      g.ex.length ? el('ul', { style: 'margin:0 0 14px;padding-left:20px;font-size:16px' }, ...g.ex.map(x => el('li', {}, x))) : null,
      el('div', { class: 'btnrow' }, el('button', { class: 'btn big primary shine', type: 'button', id: 'practiceGrammar', onclick: () => { UI.grTab = sid; go('ex-' + R(sid)); } },
        d ? `Continue practice · ${d}/${g.qs.length}` : `Practice this grammar · ${g.qs.length} questions`, el('span', { class: 'arr' }, ' →')))));
  }
  function viewExercises(sid) {
    const s = Core.sec(sid), m = $main(); if (!s) return go('home'); const route = 'ex-' + R(sid);
    const lock = Core.secLock(st, s);
    if (lock || (!Core.videoDone(st, s) && !Core.unitOpen(Core.UNIT))) {
      subbar('blue', el('a', { class: 'back', href: '#u-' + Core.UNO }, `← Unit ${Core.UNO}: ${C.unit.title}`), el('span', { class: 'ttl' }, `${s.id} ${s.title} · Practice`));
      m.append(bar(`Section ${s.id} · Practice`), lock ? lockScreen(`Practice for section ${s.id} is locked`, lock.reason, [lock]) : lockScreen(`Practice for section ${s.id} is locked`, Core.isRead(s) ? 'Read the lesson and answer its check questions before you start the practice.' : 'Watch the whole video and answer its pause questions before you start the practice.', [Core.firstMissingIn(st, s)])); return;
    }
    return viewFocusPractice(s);   // every course practices inside the full-screen practice room (Maths too, from 27/11/2026)
    let tab = UI.tab[route] || 'req'; if (!(s[tab] || []).length) tab = 'req'; const list = s[tab]; let idx = Math.min(UI.idx[route + tab] || 0, list.length - 1);
    st.last = { route, tab, idx }; Core.persist();
    const q = list[idx]; const go2 = i => { UI.idx[route + tab] = i; render(); };
    const pips = el('div', { class: 'pips', 'aria-hidden': 'true' }, ...list.map((x, i) => { const r = st.items[x.id] || {}; return el('span', { class: i === idx ? 'cur' : r.done ? (r.ok ? (r.tries === 1 ? 'ok' : 'half') : 'bad') : r.tries ? 'bad' : '' }); }));
    const tabName = { req: 'Core', prac: 'Practice', adv: '* Advanced', ext: 'Extreme', more: 'More practice' }[tab];
    subbar('blue', el('a', { class: 'back', href: '#u-' + Core.UNO }, `← Unit ${Core.UNO}`), el('span', { style: 'font-size:15px;color:#DCE8FA' }, `${s.id} ${s.title} · ${tabName} · `, el('b', { style: 'color:#fff' }, `Question ${idx + 1} of ${list.length}`)), pips,
      el('button', { class: 'btn small onblue', type: 'button', disabled: idx === 0, onclick: () => go2(idx - 1) }, '← Previous'),
      el('button', { class: 'btn small gold', type: 'button', id: 'nextQ', disabled: idx === list.length - 1, onclick: () => go2(idx + 1) }, 'Next', el('span', { class: 'arr' }, '→')));
    const tabs = el('div', { class: 'btnrow', role: 'tablist' }, ...[['req', `Core · ${Core.reqDone(st, s)}/${s.req.length}`], ['prac', `Practice · ${s.prac.filter(x => (st.items[x.id] || {}).done).length}/${s.prac.length}`], ['adv', `* Advanced · ${s.adv.filter(x => (st.items[x.id] || {}).done).length}/${s.adv.length}`]].concat((s.more || []).length ? [['more', `More practice · ${s.more.filter(x => (st.items[x.id] || {}).done).length}/${s.more.length}`]] : [], (s.ext || []).length ? [['ext', `⚫ Extreme · ${s.ext.filter(x => (st.items[x.id] || {}).done).length}/${s.ext.length}`]] : [])
      .map(([k, t]) => el('button', { class: 'chip' + (k === tab ? ' on' : ''), role: 'tab', type: 'button', 'aria-selected': String(k === tab), onclick: () => { UI.tab[route] = k; render(); } }, t)));
    st.marks = st.marks || {};
    const mk = el('button', { type: 'button', class: 'chip' + (st.marks[q.id] ? ' on' : ''), 'aria-pressed': String(!!st.marks[q.id]), style: 'margin-left:auto', onclick: () => { st.marks[q.id] = !st.marks[q.id]; Core.persist(); mk.classList.toggle('on'); mk.setAttribute('aria-pressed', String(!!st.marks[q.id])); } }, '★ Bookmark');
    tabs.append(mk); if (hasNotes()) tabs.append(el('button', { type: 'button', class: 'chip', id: 'reviewNotes', onclick: () => openReader(s.id) }, '📖 Review the notes'));
    if (s.pdf && s.pdf.length) tabs.append(el('button', { type: 'button', class: 'chip', id: 'reviewPdf', onclick: () => openBook(s) }, '📄 Review the PDF'));
    const chips = el('div', { class: 'qnav' }, ...list.map((x, i) => { const r = st.items[x.id] || {}; return el('button', { class: 'qc' + (i === idx ? ' on' : '') + (r.done ? (r.ok ? ' ok' : ' half') : r.tries ? ' bad' : ''), type: 'button', 'aria-label': `Question ${i + 1}${r.done ? ', done' : ''}`, onclick: () => go2(i) }, String(i + 1)); }));
    const card = el('section', { class: 'card qcard' });
    const doneBanner = el('div');
    const showBanner = () => {
      doneBanner.innerHTML = ''; if (!Core.secDone(st, s)) return;
      const i = C.sections.indexOf(s), nxt = C.sections[i + 1];
      doneBanner.append(el('div', { class: 'banner ok' }, el('b', {}, `✓ You have finished the Core questions for section ${s.id}. `), nxt ? `Section ${nxt.id} is now unlocked. ` : 'The Unit Test opens once every section is done. ', 'Practice and * Advanced questions stay open and are optional.',
        el('button', { class: 'btn primary small', type: 'button', onclick: () => go(nxt ? 'v-' + R(nxt.id) : 'test') }, nxt ? `Go to section ${nxt.id}` : 'Take the Unit Test', el('span', { class: 'arr' }, '→'))));
    };
    // aside: solution / video tabs + objective
    const solBody = el('div', { class: 'card solx', style: 'padding:22px' }); let solTab = 'sol';
    const solTabs = el('div', { class: 'tabs', role: 'tablist' });
    const rec = st.items[q.id] = st.items[q.id] || { tries: 0 };
    const sg = C.segments[q.obj]; const segS = Core.sec(sg[0]);
    const drawSol = () => {
      solTabs.innerHTML = ''; [['sol', 'Worked solution'], ['video', segS && segS.lesson ? 'Lesson notes' : 'Video solution']].forEach(([k, t]) => solTabs.append(el('button', { type: 'button', class: solTab === k ? 'on' : '', role: 'tab', 'aria-selected': String(solTab === k), onclick: () => { solTab = k; drawSol(); } }, t)));
      solBody.innerHTML = '';
      if (solTab === 'sol') {
        if (!rec.done) solBody.append(el('b', { class: 'lex' }, 'Solution'), el('p', { class: 'muted' }, 'The worked solution appears once you have finished this question. Stuck? Press “Check answer” for a step-by-step hint.'));
        else solBody.append(el('b', { class: 'lex', style: 'font-size:18px' }, 'Worked solution'), ...(q.reason ? [el('p', { class: 'reason' }, q.reason)] : []), el('div', { class: 'banner ok', style: 'margin-top:8px' }, el('b', {}, 'Answer: '), QE.answerText(q)));
      } else if (segS && segS.lesson) solBody.append(el('b', { class: 'lex' }, `Lesson ${segS.id}: ${segS.title}`), el('p', { class: 'muted' }, 'Re-read the key ideas and worked examples for this objective.'), el('button', { class: 'btn primary small', type: 'button', onclick: () => go('v-' + R(segS.id)) }, '📖 Open the lesson'));
      else solBody.append(el('b', { class: 'lex' }, `Video clip: ${sg[3]}`), el('p', { class: 'muted' }, `Lesson ${segS.id} · ${fullT(segS, sg[1])}–${fullT(segS, sg[2])} in the full video`), el('button', { class: 'btn primary small', type: 'button', onclick: () => go('v-' + R(segS.id), { seek: { sec: segS.id, from: sg[1], to: sg[2] } }) }, svgI(I.play, 16, '#fff', 2.6), 'Watch this clip'));
    };
    const aside = el('aside', { class: 'aside' }, solTabs, solBody,
      el('div', { class: 'card', style: 'padding:18px 20px' }, el('b', { class: 'lex' }, 'Learning objective'), el('p', { style: 'margin:4px 0 0;font-size:15px' }, C.objectives[q.obj].t)),
      el('div', { class: 'goal' }, el('span', { class: 'gi' }, svgI(I.bulb, 16, '#1C2A3A', 2)), el('span', {}, tab === 'req' ? 'Right first time: 1 mark · second try: ½ mark. Two wrong tries: the answer is explained step by step' + (q.twin ? ', and a similar question comes.' : '.') : tab === 'adv' ? '* Advanced – optional. Written by Camday from the real source named on each question.' : tab === 'ext' ? 'Extreme – optional and very hard: new situations, several steps and written paragraphs. Each one you finish earns a badge.' : 'Practice – optional for unlocking, but it makes you stronger before the Unit Test.')));
    m.append(...[bar(`Unit ${Core.UNO} › ${s.id} › ${tabName} › question ${idx + 1}`), tocBtn(), doneBanner, tab === 'req' && window.Primary ? Primary.wordBank(s) : null, tabs, chips, el('div', { class: 'exgrid' }, el('div', { class: 'q' }, card), aside)].filter(Boolean));
    if (s.lab) tabs.append(el('a', { class: 'chip', href: '#lab-' + R(sid), id: 'labLink' }, '🧪 Experiment'));
    showBanner(); drawSol();
    QE.practice(q, card, { num: idx + 1, of: list.length, level: { req: 'Core', prac: 'Practice', adv: 'Advanced', ext: 'Extreme', more: 'More practice' }[tab], levelKey: 'lv-' + tab, rec, free: Core.banked(st, q.id, rec), seed: st.id, save: () => Core.persist(), onCheck: onCheck(card, q, rec), onDone: () => { rec.done = true; Core.persist(); showBanner(); refreshToc(); drawSol(); xpTick();
      const c = chips.children[idx]; if (c) c.className = 'qc on ' + (rec.ok ? 'ok' : 'half'); } });
    card.append(el('div', { class: 'btnrow between objline' }, el('span', {}, el('b', { style: 'color:#1C2A3A' }, 'Learning objective: '), C.objectives[q.obj].t, el('small', { class: 'muted' }, ` · ${C.objectives[q.obj].code || ''}`)),
      el('button', { class: 'btn small ghost', type: 'button', id: 'reportQ', onclick: () => reportQuestion(q) }, '⚑ Report a problem')));
  }

  // a practice question's marks: its own pts, else the rubric points it needs, else 1
  const qMarks = q => typeof q.pts === 'number' ? q.pts : typeof q.need === 'number' ? q.need : 1;
  // the worksheet's questions: Science and Maths 7–9 = the lesson's Practice list in level order (all, or one level); other courses keep their set
  function wsQs(s, lvl) {
    if (PracticeLevels.applies(Core.STAGE)) return PracticeLevels.practiceList(s).filter(x => !lvl || x.lvl === lvl);
    const paper = q => !['say', 'repeat', 'speak'].includes(q.type) && !q.audio && !q.listen, own = s.vocab ? s.prac.filter(paper) : [];   // no recording on paper; a short Practice list (ESL 6–9) starts with the Core questions
    return (s.vocab ? (own.length < 8 ? s.req.filter(paper).concat(own) : own).filter((q, i) => i < 14 || (Core.STAGE >= 3 && Core.STAGE <= 6 && q.ws)) : s.req.concat(s.prac.slice(0, 6), s.prac.slice(6).filter(q => q.ws).slice(0, 20))).map(q => ({ q }));
  }
  function printQ(q, n, seen) {   // seen: long texts already printed on this worksheet -> the number of their first question
    const mk = qMarks(q), box = el('div', { class: 'pq', 'data-id': q.id }, el('p', {}, el('b', {}, n + '. '), q.prompt.replace(/^\* Advanced\.\s*/, '* ').replace(/ Choose a label, then tap.*$/, '').replace(/\(tap the grid;.*?\)/, ''), ' ', el('i', { class: 'pts' }, `[${q.obj}]`), el('b', { class: 'pmk' }, `[${mk} mark${mk > 1 ? 's' : ''}]`)));
    const figHtml = (name, o) => { const d = el('div', { class: 'pfig' }); d.innerHTML = AtomicFig.get(name, o).svg; return d; };
    const lines = k => el('div', { class: 'lines' }, ...Array.from({ length: k }, () => el('div', { class: 'ln' })));
    const again = seen && String(q.ctx || '').length > 300 && seen.get(q.ctx); if (seen && q.ctx && !again) seen.set(q.ctx, n);
    if (again && !q.data) box.prepend(el('p', { class: 'muted' }, `Use the text above question ${again}.`));
    else if (q.ctx || q.data) { const cx = el('div', { class: 'qctx' }); if (q.ctx) String(q.ctx).split('\n').forEach(t => cx.append(el('p', {}, t)));
      if (q.fig && q.fig.kind && q.type !== 'scale') cx.append(figHtml(q.fig.kind, q.fig)); if (q.data) cx.append(QE.dataTable(q.data)); box.prepend(cx); }
    else if (q.fig && q.fig.kind && !['mcq', 'multi', 'scale', 'label'].includes(q.type)) box.append(figHtml(q.fig.kind, q.fig));
    switch (q.type) {
      case 'short': case 'expr': if (Core.IS_MATHS) box.append(el('p', { class: 'muted' }, 'Working:'), lines(2)); box.append(el('p', {}, (q.lhs ? q.lhs + ' = ' : 'Answer: ') + '________________________________')); break;
      case 'cloze': box.append(el('p', { class: 'cloze' }, String(q.text).replace(/\{\d+\}/g, ' ______________ '))); break;
      case 'mcq': case 'multi': if (q.fig && q.fig.kind && !q.ctx && !q.data) box.append(figHtml(q.fig.kind, q.fig)); box.append(el('ol', { class: 'abc' }, ...q.options.map(o => el('li', {}, '☐ ' + o.t)))); break;
      case 'label': { const f = AtomicFig.get(q.fig); const d = el('div', { class: 'pfig' }); d.innerHTML = f.svg; const svg = d.querySelector('svg'); Object.keys(q.spots).forEach((k, i) => { const [x, y] = f.a[k]; svg.insertAdjacentHTML('beforeend', `<circle cx="${x}" cy="${y}" r="11" fill="#fff" stroke="#0B2545" stroke-width="2"/><text x="${x}" y="${y + 5}" text-anchor="middle" font-size="13" font-weight="700">${i + 1}</text>`); });
        box.append(d, el('p', {}, 'Labels: ' + QE.shuffle(Object.values(q.spots), 'p' + q.id).join(' · ')), el('div', { class: 'cols2' }, ...Object.keys(q.spots).map((k, i) => el('div', {}, `${i + 1}. ____________________`)))); break; }
      case 'scale': box.append(figHtml(q.fig.kind, q.fig), el('p', {}, 'Reading: __________  Unit: ______')); break;
      case 'steps':
        box.append(el('p', { class: 'muted' }, 'Working:'), lines(q.lines || 3), el('p', {}, 'Answer: __________ ' + (q.unit || '')));
        if (q.why) box.append(el('p', {}, q.why.prompt), el('ol', { class: 'abc' }, ...q.why.options.map(t => el('li', {}, '☐ ' + t))));
        break;
      case 'num': box.append(el('p', { class: 'muted' }, 'Working:'), lines(3), el('p', {}, `Answer: __________ ${q.unit === '×' ? '' : '(unit: ____)'}`)); break;
      case 'order': box.append(el('p', {}, 'Number the boxes 1–' + q.items.length + ':'), el('ul', { class: 'abc' }, ...QE.shuffle(q.items, 'p' + q.id).map(t => el('li', {}, '☐ ' + t)))); break;
      case 'match': { const rs = QE.shuffle(q.pairs.map(p => p.r), 'p' + q.id); box.append(el('table', { class: 'grid' }, ...q.pairs.map((p, i) => el('tr', {}, el('td', {}, p.l + '  •'), el('td', {}, '•  ' + String.fromCharCode(65 + i) + '. ' + rs[i]))))); break; }
      case 'explain': box.append(lines(5)); break;
      case 'para': box.append(...(q.frame ? [el('p', { class: 'muted' }, 'Writing frame: ' + q.frame)] : []), lines(Math.max(8, (q.sentences || [4])[0] * 2))); break;
      case 'grid': box.append(el('table', { class: 'grid' }, el('tr', {}, el('th', {}, ''), ...(QE.isTick(q) ? q.cols : ['Answer (' + q.cols.join(' / ') + ')']).map(c => el('th', {}, c))), ...q.rows.map(r => el('tr', {}, el('th', {}, r.l), ...(QE.isTick(q) ? q.cols : ['']).map(() => el('td', {}, '')))))); break;
      case 'table': box.append(el('table', { class: 'grid' }, el('tr', {}, ...q.head.map(h => el('th', {}, h))), ...q.rows.map(r => el('tr', {}, ...r.map(c => el('td', {}, c && typeof c === 'object' ? '' : c)))))); break;
      case 'graph': { if (q.table_rows) box.append(el('table', { class: 'grid' }, el('tr', {}, el('th', {}, q.x.label), el('th', {}, q.y.label)), ...q.table_rows.map(r => el('tr', {}, el('td', {}, r[0]), el('td', {}, r[1]))))); const d = el('div', { class: 'pgraph' }); box.append(d); if (q.follow) box.append(el('p', {}, q.follow.prompt), lines(2)); break; }
      case 'sim': box.append(el('p', {}, 'Use the virtual microscope on the website, then record:'), el('table', { class: 'grid' }, el('tr', {}, el('th', {}, 'Trial'), el('th', {}, 'Total magnification'), el('th', {}, 'Cells across the line')), ...[1, 2, 3].map(i => el('tr', {}, el('td', {}, i), el('td', {}, ''), el('td', {}, '')))), el('p', {}, 'Prediction:'), lines(1), el('p', {}, 'Conclusion:'), lines(2)); break;
    }
    return box;
  }
  // print-only worksheet (Design v4 paper): a faint brand mark and the copy code on every page — no PDF download
  function wsLearner() { return { name: st.name || st.alias || 'Learner', lid: 'L-' + String(st.id || 'guest').replace(/-/g, '').slice(0, 7).toUpperCase() }; }
  // Science and Maths 7–9: the shared document renderer (web/docs.js, the same pages as tools/build_docs.py's PDFs) with a faint brand mark
  // and this copy's code on every page. Off until the owner approves the pilot (CamDocs.LIVE); ?docs=2 previews it.
  const newDocs = () => window.CamDocs && CamDocs.enabled() && PracticeLevels.applies(Core.STAGE);
  function docsCtx(s, lvl, mount, info, doc, what) {
    return { sec: s, items: wsQs(s, lvl), level: lvl, mount, maths: Core.IS_MATHS, subject: Core.IS_MATHS ? 'Mathematics' : 'Science', stage: Core.STAGE > 10 ? Core.STAGE - 10 : Core.STAGE,
      unit: { n: Core.UNO, title: C.unit.title }, code: info.code, copy: `${what === 'Copy #' + info.serial ? 'Printed for' : 'Opened by'} ${info.name} (${info.lid}) · ${info.when} · Copy #${info.serial}`,
      note: `${doc} · ${what} · ${info.code} · ${what === 'Copy #' + info.serial ? 'Printed for' : 'Opened by'} ${info.name} (${info.lid}) on ${info.when}. Not for sharing or resale.`,
      decorate: pg => { pg.classList.add('a4', 'paper4'); pg.insertAdjacentHTML('afterbegin', Paper.watermark() + Paper.edges(info.code)); } };
  }
  function worksheetPages(s, info, mount, lvl) {
    const items = wsQs(s, lvl), qs = items.map(x => x.q), tot = qs.reduce((a, q) => a + qMarks(q), 0), doc = `S${Core.STAGE}-U${String(Core.UNO).padStart(2, '0')}-W${s.id.replace('.', '')}${lvl || ''}`;
    if (newDocs()) { const d = CamDocs.worksheet(docsCtx(s, lvl, mount, info, doc, 'Copy #' + info.serial)); d.id = 'wsPages'; d.classList.add('ws'); return d; }
    const mins = Math.max(15, Math.ceil(qs.length * 2.5 / 5) * 5);
    const out = el('div', { class: 'ws', id: 'wsPages' }); let pno = 0; const pages = [];
    const foot = last => el('div', { class: 'pfoot' }, el('div', {}, `© Camday ${info.date.getFullYear()} · ${doc} · Copy #${info.serial} · ${info.code}`, el('br'), `Printed for ${info.name} (${info.lid}) on ${info.when}. Not for sharing or resale.`), el('b', {}, last ? 'End of worksheet' : '[Turn over'));
    const page = (...kids) => { pno++; const pg = el('div', { class: 'a4 paper4', html: Paper.watermark() + Paper.edges(info.code) }); pg.append(el('div', { class: 'pbody' }, ...kids)); pages.push(pg); return pg; };
    const runHead = () => el('div', { class: 'prun' }, el('span', {}, el('b', {}, 'Cambridge'), ` ${Core.stageLabel()} · Unit ${Core.UNO} · ${s.id} ${s.title}`), el('b', {}, String(pno + 1)));
    const boxes = (txt, n) => el('span', { class: 'pboxes' }, ...Array.from({ length: n }, (_, i) => el('i', {}, txt[i] || '')));
    const d = info.date, dd = String(d.getDate()).padStart(2, '0') + String(d.getMonth() + 1).padStart(2, '0') + d.getFullYear();
    // cover
    const cover = page(
      el('div', { class: 'pcv-h' }, el('img', { src: 'camday_logo.png', alt: '' }), el('div', {}, el('div', { class: 'nm' }, 'CAMDAY'), el('div', { class: 'tg' }, el('b', {}, 'Cambridge'), ` ${Core.levelName(Core.STAGE)} ${Core.subjectOf(Core.STAGE)}` + (Core.IS_PRIMARY ? '' : ' · Checkpoint preparation')))),
      el('div', { class: 'pcv-meta' }, 'Written by the Camday teaching team · Videos, practice and Unit Tests online at Camday'),
      el('div', { class: 'pcv-ttl' }, el('span', {}, 'PRACTICE WORKSHEET' + (lvl ? ' · ' + PracticeLevels.NAME[lvl].toUpperCase() : '')), el('span', {}, `SCORE: ______ / ${tot}`)),
      el('table', { class: 'pgrid' }, el('tbody', {}, el('tr', {}, el('td', { class: 'k' }, 'LEARNER NAME'), el('td', { colspan: '3', class: 'pre' }, info.name)),
        el('tr', {}, el('td', { class: 'k' }, 'LEARNER ID'), el('td', {}, boxes(info.lid.replace(/-/g, ''), 8)), el('td', { class: 'k', style: 'width:22mm' }, 'DATE'), el('td', {}, boxes(dd, 8))))),
      el('div', { class: 'psubj' }, el('div', { class: 'ico', html: '<svg width="52" height="52" viewBox="0 0 56 56"><rect x="6" y="10" width="44" height="36" rx="10" fill="none" stroke="#0E1B3D" stroke-width="3"/><ellipse cx="28" cy="28" rx="13" ry="9" fill="#DCE8FA" stroke="#0149AF" stroke-width="2"/><circle cx="33" cy="27" r="4" fill="#0E1B3D"/></svg>' }),
        el('div', {}, el('div', { class: 'camline' }, el('b', {}, 'CAMBRIDGE'), ` ${Core.stageLabel(Core.STAGE).toUpperCase()}`), el('div', {}, `Unit ${Core.UNO} · ${C.unit.title}`, el('br'), `${s.id} ${s.title}`)),
        el('div', { style: 'text-align:right' }, el('div', { class: 'code' }, doc), el('div', {}, `${mins} minutes`), el('small', {}, `${qs.length} questions`))),
      el('p', { style: 'margin:5mm 0 0' }, 'You must answer on this worksheet.'),
      el('div', { class: 'psec' }, 'INSTRUCTIONS'), el('ul', {}, el('li', {}, 'Answer ', el('b', {}, 'all'), ' questions. ', items[0] && items[0].lvl ? 'They go from Easy to Medium, Hard and Challenge.' : s.vocab ? 'These are practice questions for this topic.' : 'The first ' + s.req.length + ' questions are Core. The rest are extra practice.'), el('li', {}, 'Use a black or dark blue pen. You may use an HB pencil for diagrams.'), el('li', {}, 'Write your answer to each question in the space provided. Show your working.'), el('li', {}, `When you finish, open topic ${s.id} on Camday and check your answers with the worked solutions.`)),
      el('div', { class: 'psec' }, 'INFORMATION'), el('ul', {}, el('li', {}, `This worksheet has ${qs.length} questions and ${tot} marks. The marks for each question are shown in brackets.`), el('li', {}, 'Every printed copy carries the learner’s name, ID, date and a copy number.')),
      el('div', { class: 'pverify' }, el('span', { html: Paper.seal(info.code) }), el('div', {}, 'Verification code', el('br'), el('b', {}, info.code), el('br'), `Tied to this learner, this worksheet and copy #${info.serial}. Camday keeps a record of every printed copy.`)));
    cover.querySelector('.pbody').append(foot(false)); out.append(cover); if (mount) mount.append(out);
    // question pages: filled by measuring, so nothing is ever cut off at the bottom of a page
    let p = page(runHead()); let pb = p.querySelector('.pbody'); let ft = foot(false); pb.append(ft); out.append(p); let onPage = 0; const seen = new Map();
    qs.forEach((q, i) => {
      const node = printQ(q, i + 1, seen); pb.insertBefore(node, ft);
      if (items[i].lvl && (!i || items[i - 1].lvl !== items[i].lvl)) node.prepend(el('div', { class: 'psec' }, PracticeLevels.NAME[items[i].lvl].toUpperCase()));   // the level heading moves with its first question
      if (pb.scrollHeight > pb.clientHeight + 1 && onPage > 0) { node.remove(); p = page(runHead()); pb = p.querySelector('.pbody'); ft = foot(false); pb.append(ft); out.append(p); pb.insertBefore(node, ft); onPage = 0; }
      onPage++;
    });
    const endq = el('div', { class: 'pend' }, `— End of questions · ${qs.length} questions —`); pb.insertBefore(endq, ft); if (pb.scrollHeight > pb.clientHeight + 1) endq.remove();
    ft.replaceWith(foot(true));
    return out;
  }
  // full = Worked solutions & mark scheme (marks, mark points, accepted answers, common mistakes); else the Answer key
  function wsAnswers(s, info, mount, lvl, full) {
    const items = wsQs(s, lvl), qs = items.map(x => x.q), doc = `S${Core.STAGE}-U${String(Core.UNO).padStart(2, '0')}-W${s.id.replace('.', '')}${lvl || ''}`, what = full ? 'MARK SCHEME' : 'ANSWERS';
    if (newDocs()) { const d = CamDocs.solutions(Object.assign(docsCtx(s, lvl, mount, info, doc, what), { full })); d.id = 'wsAns'; d.classList.add('ws'); return d; }
    const out = el('div', { class: 'ws', id: 'wsAns' }); mount.append(out);
    const foot = last => el('div', { class: 'pfoot' }, el('div', {}, `© Camday ${info.date.getFullYear()} · ${doc} · ${what} · ${info.code}`, el('br'), `Opened by ${info.name} (${info.lid}) on ${info.when}. For self-marking only.`), el('b', {}, last ? 'End of answers' : '[Turn over'));
    const page = () => { const pg = el('div', { class: 'a4 paper4', html: Paper.watermark() + Paper.edges(info.code) }); const pb = el('div', { class: 'pbody' }, el('div', { class: 'prun' }, el('span', {}, el('b', {}, what), ` · Cambridge ${Core.stageLabel()} · Unit ${Core.UNO} · ${s.id} ${s.title}`), el('b', {}, full ? 'Worked solutions' : 'Answer key'))); pg.append(pb); out.append(pg); return pb; };
    let pb = page(); let ft = foot(false); pb.append(ft); let list = el('ol', { class: 'ans' }); pb.insertBefore(list, ft);
    qs.forEach((q, i) => {
      const mk = qMarks(q), alt = (q.accept || []).filter(a => !/^\/[\s\S]*\/[a-z]*$/.test(String(a))), errs = (q.errs || []).filter(e => e.fb);
      const li = el('li', { value: String(i + 1), 'data-id': q.id }, items[i].lvl ? el('i', { class: 'pts' }, PracticeLevels.NAME[items[i].lvl] + ' · ') : null, QE.answerText(q), el('b', { class: 'pmk' }, `[${mk} mark${mk > 1 ? 's' : ''}]`),
        ...(full ? [q.rubric ? el('div', {}, `Mark points (${q.need || q.rubric.length} needed): ` + q.rubric.map(r => r.pt).join(' · ')) : null, q.model ? el('div', {}, 'Working: ' + [].concat(q.model).join('  →  ')) : null,
          alt.length ? el('div', {}, 'Also accept: ' + alt.join(' · ')) : null, q.reason ? el('div', { class: 'muted' }, q.reason) : null, errs.length ? el('div', {}, 'Common mistakes: ' + errs.map(e => `${e.v} – ${e.fb}`).join(' · ')) : null] : []).filter(Boolean)); list.append(li);
      if (pb.scrollHeight > pb.clientHeight + 1 && list.children.length > 1) { li.remove(); pb = page(); ft = foot(false); pb.append(ft); list = el('ol', { class: 'ans' }); pb.insertBefore(list, ft); list.append(li); }
    });
    ft.replaceWith(foot(true)); return out;
  }
  async function viewWorksheet(sid) {
    const s = Core.sec(sid); if (!s) return go('home');
    await Promise.all(wsQs(s).map(x => x.q.fig).filter(f => f && f.kind === 'vfig').map(f => AtomicFig.F.vfig.load(f.f)));   // video stills load first, so pages are measured with them in
    if (newDocs()) await CamDocs.ready();   // and the print fonts
    const m = $main();
    const lock = Core.secLock(st, s); if (lock && lock.paywall) { m.append(bar(`Unit ${Core.UNO} › ${s.id} › Worksheet`), lockScreen(`Worksheet ${s.id} is locked`, lock.reason, [lock])); return; }
    const msg = el('span', { class: 'muted' }); const holder = el('div'); const ansBox = el('div', { class: 'ansbox' });
    const L = wsLearner(); const doc = `S${Core.STAGE}-U${Core.UNO}-W${s.id}`;
    UI.wsLv = UI.wsLv || {}; const lvl = UI.wsLv[sid] || '', four = PracticeLevels.applies(Core.STAGE);   // Full worksheet, or one level (Science and Maths 7–9)
    const draw = serial => { holder.innerHTML = ''; worksheetPages(s, Paper.copyInfo(doc + lvl, L, serial), holder, lvl); };
    const doPrint = () => {
      st.prints = (st.prints || 0) + 1; if (!st.ws.includes(sid)) st.ws.push(sid); Core.persist();
      draw(st.prints); Backend.track('worksheet_print', { learner: st.id, unit: Core.UNIT, sec: sid, copy: st.prints });
      setTimeout(() => { try { window.print(); } catch (e) { msg.textContent = 'This browser blocked printing.'; } }, 80);
    };
    m.append(bar(`Unit ${Core.UNO} › ${s.id} › Worksheet`),
      el('section', { class: 'card noprint wsbar' }, el('div', {}, el('p', { class: 'eyebrow', style: 'margin:0' }, 'Worksheet · print only'), el('h2', { style: 'margin:2px 0 4px' }, el('span', { class: 'cam' }, 'Cambridge'), ` ${Core.stageName(Core.STAGE)} · ${s.id} ${s.title}`),
        el('p', { class: 'muted', style: 'margin:0' }, 'Print it, or choose “Save as PDF” in the print window. Each copy carries your name, learner ID, the date and a copy number.'),
        four ? el('div', { class: 'btnrow', role: 'tablist', id: 'wsLevels', style: 'margin-top:8px' }, ...[['', 'Full worksheet'], ...PracticeLevels.LEVELS.map(k => [k, PracticeLevels.NAME[k]])].map(([k, t]) => { const n = wsQs(s, k).length;
          return n ? el('button', { type: 'button', role: 'tab', class: 'chip' + (k === lvl ? ' on' : ''), 'aria-selected': String(k === lvl), id: 'wsLv-' + (k || 'all'), onclick: () => { UI.wsLv[sid] = k; render(); } }, `${t} · ${n}`) : null; })) : null),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn gold', type: 'button', id: 'printWs' }, '🖨 Print worksheet'), el('button', { class: 'btn', type: 'button', id: 'showAns' }, four ? '🔑 Answer key' : '🔑 Get the answers'),
          four ? el('button', { class: 'btn', type: 'button', id: 'showMs' }, '📘 Worked solutions & mark scheme') : null, msg)),
      holder, ansBox);
    m.querySelector('#printWs').onclick = doPrint;
    const showAns = full => {
      ansBox.innerHTML = ''; st.wsAns = st.wsAns || []; if (!st.wsAns.includes(sid)) st.wsAns.push(sid); Core.persist();
      Backend.track('worksheet_answers', { learner: st.id, unit: Core.UNIT, sec: sid });
      ansBox.append(el('section', { class: 'card noprint wsbar', id: 'ansBar' }, el('div', {}, el('p', { class: 'eyebrow', style: 'margin:0' }, 'Answers · self-marking'), el('h2', { style: 'margin:2px 0 4px' }, `${full ? 'Worked solutions & mark scheme' : 'Answer key'} – Worksheet ${s.id}${lvl ? ' · ' + PracticeLevels.NAME[lvl] : ''}`), el('p', { class: 'muted', style: 'margin:0' }, 'Mark your printed worksheet with a different coloured pen, then read the reasons for anything you got wrong.')),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn', type: 'button', id: 'printAns', onclick: () => { document.body.classList.add('print-ans'); setTimeout(() => { try { window.print(); } catch (e) { } }, 60); } }, '🖨 Print / save as PDF'), el('button', { class: 'btn ghost', type: 'button', onclick: () => { ansBox.innerHTML = ''; } }, 'Hide answers'))));
      Paper.guard(ansBox, () => { }); wsAnswers(s, Paper.copyInfo(doc + lvl + (full ? '-M' : '-A'), L, st.prints || 0), ansBox, lvl, full);
      ansBox.querySelector('#ansBar').scrollIntoView({ behavior: 'smooth', block: 'start' });
    };
    const ask = full => () => modal('Get the answers?', el('p', {}, 'Answers are for checking your own work. Finish the worksheet first – looking at the answers before you try will not help you learn.'),
      [{ t: 'Not yet', cls: 'ghost' }, { t: 'I have finished – show the answers', cls: 'primary', on: () => showAns(full) }]);
    m.querySelector('#showAns').onclick = ask(!four); if (four) m.querySelector('#showMs').onclick = ask(true);   // other courses: one answers page, with its reasons
    window.addEventListener('afterprint', () => document.body.classList.remove('print-ans'), { once: false });
    draw(st.prints || 0); Paper.guard(holder, doPrint);
  }

  /* ---------- unit test ---------- */
  function viewRemedial() {
    const m = $main(); const a = Core.lastAttempt(st);
    m.append(bar(`Unit ${Core.UNO} › Review questions`));
    if (!a || !a.remed) { m.append(el('section', { class: 'card' }, el('p', {}, 'No review questions have been set yet.'))); return; }
    a.remed.forEach(id => { if (!findQ(id)) { const k = Core.remKey(a, id); st.rem[k] = Object.assign(st.rem[k] || { tries: 0 }, { done: true, gone: true }); } });   // a question no longer in the course never blocks the retake
    st.last = { route: 'remedial' }; Core.persist(); const ts = Core.testState(st);
    const left = Core.remLeft(st, a);
    m.append(el('section', { class: 'card' }, el('h2', {}, `Review after attempt ${a.n}: ${a.remed.length - left.length}/${a.remed.length} done`), el('p', {}, 'Chosen from your weaker objectives: ' + a.weak.map(objT).join(', ') + '. Finish them all to unlock the equivalent paper.'),
      ts.state === 'ready' ? el('a', { class: 'btn primary', href: '#test', id: 'goRetake' }, `Take the equivalent paper (Paper ${ts.form}) →`) : null));
    a.remed.forEach((id, i) => {
      const q = findQ(id); const k = Core.remKey(a, id); const rec = st.rem[k] = st.rem[k] || { tries: 0 };
      if (!q) return;
      const card = el('section', { class: 'card qcard' }, el('p', { class: 'muted' }, `Review ${i + 1} of ${a.remed.length} · ${objT(q.obj)}`)); m.append(card);
      QE.practice(q, card, { rec, free: true, onCheck: onCheck(card, q, rec), seed: st.id + 'r' + a.n, save: () => Core.persist(), onDone: () => { rec.done = true; Core.persist(); if (!Core.remLeft(st, a).length) render(); } });
    });
  }
  // retired = questions replaced in a content revision, kept only so review lists made before the revision still open
  // reserve = questions taken out of Practice (never shown there), kept so past answers and review lists still find their question
  function findQ(id) { for (const s of C.sections) for (const q of s.req.concat(s.prac, s.adv, s.more || [], s.ext || [], s.reserve || [], s.stops.map(x => (x.look && !x.look.fig ? Object.assign({ ctx: x.look.t }, x.q) : x.q)), s.retired || [])) if (q.id === id) return q; return null; }   // away from the film a question about the reading brings its paragraph
  const allQs = past => C.sections.flatMap(s => s.req.concat(s.prac, s.adv, s.more || [], s.ext || [], past ? s.reserve || [] : []));   // past: with reserve, for a learner's history and counts

  /* ---------- drills: wrong answers / by topic ---------- */
  function startDrill(title, qs, ns) { UI.drill = { title, ids: qs.map(q => q.id), ns }; go('drill'); }
  function viewDrill() {
    const m = $main(); const d = UI.drill; if (!d) return go('profile');
    m.append(bar('Progress › ' + d.title), el('h2', {}, d.title), el('p', { class: 'muted' }, `Extra practice – it doesn't change scores you already have. ${document.body.classList.contains('plain') ? '' : 'You get XP the first time you answer a question; doing it again is review and gives no XP. '}Getting a question right first time removes it from your “wrong answers” list; any other opens again for a new try.`));
    const ids = d.ids.filter(findQ); if (!ids.length) { m.append(el('p', {}, 'No questions here.')); return; }
    Core.openDrill(st, d.ns, ids).forEach(({ rec, free }, i) => { const id = ids[i], q = findQ(id), card = el('section', { class: 'card qcard' }, el('p', { class: 'muted' }, `${i + 1}/${ids.length}`)); m.append(card);
      QE.practice(q, card, { rec, free, onCheck: onCheck(card, q, rec), seed: st.id + d.ns, save: () => Core.persist(), onDone: () => { if (rec.ok && rec.tries === 1) { (st.mastered = st.mastered || {})[id] = true; } Core.persist(); } }); });
  }
  // a pause question goes by its own record (lesson and pause), not by its code: until 24 Dec 2026 two lessons could share a code, and a mistake in one named both
  // with no record of its own, the shared mark counts only if no other lesson of the unit was the one that went wrong at a pause of that name
  const wrongList = () => { const own = (s, x) => ((st.video[s.id] || {}).stops || {})[x.id], bad = (q, rec) => (rec ? rec.done && rec.everWrong : (st.items[q.id] || {}).everWrong || st.stopsWrong[q.id]) && !(st.mastered || {})[q.id];
    return allQs(true).filter(q => bad(q)).concat(C.sections.flatMap(s => s.stops.filter(x => bad(x.q, own(s, x) || (C.sections.some(o => (own(o, x) || {}).everWrong) ? {} : null))).map(x => x.q))); };

  /* ---------- profile ---------- */
  function viewTopic() {
    const m = $main(); if (bankLocked(m)) return; m.append(bar('Question Bank › Revise by topic'), el('h2', {}, 'Revise by topic (objective)'));
    Object.keys(C.objectives).forEach(o => {
      const qs = allQs(true).filter(q => q.obj === o); const tried = qs.filter(q => st.items[q.id] && st.items[q.id].done); const okc = tried.filter(q => st.items[q.id].ok).length;
      const sg = C.segments[o], s = Core.sec(sg[0]);
      m.append(el('section', { class: 'card topic' }, el('b', {}, `${o} (${s.id}) – ${C.objectives[o].t}`),
        el('p', { class: 'muted' }, `${qs.length} questions · ${tried.length} done · ${okc} correct`),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn small', type: 'button', onclick: () => go('v-' + R(s.id), { seek: { sec: s.id, from: sg[1], to: sg[2] } }) }, `▶ Video ${fullT(s, sg[1])}–${fullT(s, sg[2])}`), el('button', { class: 'btn small primary', type: 'button', onclick: () => startDrill(`Revise topic ${o}`, qs.filter(q => !q.adv).slice(0, 10), 'topic' + o) }, 'Practice 10 questions'))));
    });
  }

  /* ---------- leaderboard ---------- */
  // Stage certificate (A4 landscape). Camday design: navy frame, gold rule, seal and the learner's achievements.
  function drawCert(c, preview) {
    const W = 1754, H = 1240, cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d');
    const NAVY = '#0B2545', BLUE = '#0149AF', GOLD = '#C9962E', GOLD2 = '#F3BF69';
    g.fillStyle = '#FBF8F1'; g.fillRect(0, 0, W, H);
    // soft dotted pattern
    g.fillStyle = 'rgba(1,73,175,0.05)'; for (let y = 60; y < H; y += 34) for (let x = 60; x < W; x += 34) { g.beginPath(); g.arc(x, y, 2, 0, 7); g.fill(); }
    g.strokeStyle = NAVY; g.lineWidth = 22; g.strokeRect(36, 36, W - 72, H - 72);
    g.strokeStyle = GOLD; g.lineWidth = 3; g.strokeRect(70, 70, W - 140, H - 140); g.lineWidth = 1.5; g.strokeRect(80, 80, W - 160, H - 160);
    // corner ornaments
    [[80, 80, 0], [W - 80, 80, 1], [W - 80, H - 80, 2], [80, H - 80, 3]].forEach(([x, y, k]) => { g.save(); g.translate(x, y); g.rotate(k * Math.PI / 2); g.strokeStyle = GOLD; g.lineWidth = 3;
      g.beginPath(); g.arc(0, 0, 70, 0, Math.PI / 2); g.stroke(); g.beginPath(); g.arc(0, 0, 52, 0, Math.PI / 2); g.stroke(); g.fillStyle = GOLD2; g.beginPath(); g.arc(24, 24, 7, 0, 7); g.fill(); g.restore(); });
    const center = (t, y, font, color, spacing) => { g.font = font; g.fillStyle = color; g.textAlign = 'center'; if (spacing) { g.letterSpacing = spacing + 'px'; } g.fillText(t, W / 2, y); g.letterSpacing = '0px'; };
    return new Promise(res => { const img = new Image(); img.onload = done; img.onerror = done; img.src = 'camday_logo.png';
      function done() {
        if (img.width) { const h = 120, w = img.width / img.height * h; g.drawImage(img, W / 2 - w / 2, 120, w, h); }
        center('CERTIFICATE OF ACHIEVEMENT', 320, '600 34px Outfit, Figtree, Arial', GOLD, 8);
        center(`Cambridge ${Core.stageLabel()}`, 410, '700 76px Outfit, Figtree, Arial', NAVY);
        center(Core.IS_ESL ? (Core.STAGE <= 26 ? 'Cambridge Primary English as a Second Language (curriculum framework 0057)' : 'Cambridge Lower Secondary English as a Second Language (curriculum framework 0876)') : Core.IS_MATHS ? (Core.STAGE <= 16 ? 'Cambridge Primary Mathematics (curriculum framework 0096)' : 'Cambridge Lower Secondary Mathematics (curriculum framework 0862)') : Core.IS_PRIMARY ? 'Cambridge Primary Science (curriculum framework 0097)' : 'Cambridge Lower Secondary Science (curriculum framework 0893)', 462, '28px Figtree, Arial', '#52627A');
        center('This is to certify that', 545, 'italic 32px Georgia, serif', '#3A4B63');
        center(c.name, 640, 'italic 700 96px Georgia, serif', BLUE);
        g.strokeStyle = GOLD; g.lineWidth = 2; g.beginPath(); g.moveTo(W / 2 - 420, 668); g.lineTo(W / 2 + 420, 668); g.stroke();
        center(`has completed the Camday course for Cambridge ${Core.stageLabel()}:`, 718, '30px Figtree, Arial', NAVY); center(`all ${Core.unitCount()} units and every Unit Test.`, 756, '30px Figtree, Arial', NAVY);
        // achievements row
        const stats = [[c.units || `${Core.unitCount()} / ${Core.unitCount()}`, 'units passed'], [c.avg || '—', 'Unit Test average'], [c.final || '—', c.finalLbl || 'end-of-year exam'], [c.hours || '—', 'hours of study'], [c.level || '—', 'level reached']];
        const bw = 250, gap = 22, x0 = W / 2 - (stats.length * bw + (stats.length - 1) * gap) / 2;
        stats.forEach(([b, t], i) => { const x = x0 + i * (bw + gap); g.fillStyle = '#FFFFFF'; g.strokeStyle = '#D9C59A'; g.lineWidth = 2; g.beginPath(); if (g.roundRect) g.roundRect(x, 800, bw, 100, 18); else g.rect(x, 800, bw, 100); g.fill(); g.stroke();
          g.textAlign = 'center'; g.fillStyle = BLUE; g.font = '700 40px Outfit, Figtree, Arial'; g.fillText(b, x + bw / 2, 852); g.fillStyle = '#52627A'; g.font = '22px Figtree, Arial'; g.fillText(t, x + bw / 2, 884); });
        // seal
        const sx = 300, sy = 1010; g.fillStyle = GOLD2; g.beginPath(); for (let i = 0; i < 48; i++) { const r = i % 2 ? 92 : 104, a = i / 48 * Math.PI * 2; g.lineTo(sx + r * Math.cos(a), sy + r * Math.sin(a)); } g.closePath(); g.fill();
        g.fillStyle = GOLD; g.beginPath(); g.arc(sx, sy, 80, 0, 7); g.fill(); g.strokeStyle = '#FFF4D6'; g.lineWidth = 3; g.beginPath(); g.arc(sx, sy, 68, 0, 7); g.stroke();
        g.fillStyle = '#FFFFFF'; g.textAlign = 'center'; g.font = '700 26px Outfit, Figtree, Arial'; g.fillText('CAMDAY', sx, sy - 8); g.font = '600 20px Figtree, Arial'; g.fillText(`CAMBRIDGE ${Core.stageName(Core.STAGE).toUpperCase()}`, sx, sy + 22); g.font = '22px Figtree'; g.fillText('★ ★ ★', sx, sy + 50);
        // signature + date + code
        g.strokeStyle = NAVY; g.lineWidth = 2; g.beginPath(); g.moveTo(W - 560, 1010); g.lineTo(W - 190, 1010); g.stroke();
        g.textAlign = 'center'; g.fillStyle = NAVY; g.font = 'italic 40px Georgia, serif'; g.fillText('The Camday teaching team', W - 375, 995);
        g.font = '24px Figtree, Arial'; g.fillStyle = '#52627A'; g.fillText('Camday', W - 375, 1045);
        g.textAlign = 'center'; g.fillStyle = NAVY; g.font = '600 24px Figtree, Arial'; g.fillText(`Awarded ${c.date}`, W / 2 - 60, 985); g.fillText(`Code ${c.code}`, W / 2 - 60, 1022);
        g.font = '20px Figtree, Arial'; g.fillStyle = '#6B7A90'; g.fillText('Check it at Camday → “Verify a certificate”.', W / 2 - 60, 1060);
        g.fillText(`Camday courses follow the Cambridge ${Core.levelName(Core.STAGE)} ${Core.IS_ESL ? 'English as a Second Language' : Core.IS_MATHS ? 'Mathematics' : 'Science'} framework. This is an Camday certificate, not a Cambridge qualification.`, W / 2, 1120);
        if (preview) { g.save(); g.translate(W / 2, H / 2); g.rotate(-0.35); g.font = '800 190px Outfit, Figtree, Arial'; g.fillStyle = 'rgba(201,58,58,0.13)'; g.textAlign = 'center'; g.fillText('PREVIEW', 0, 60); g.restore(); }
        res(cv);
      } });
  }
  // End of Year on the certificate = Check Progress (E = PaperCore.eoy): a complete set before a single paper, Standard or Advanced;
  // an old end-of-year exam that was passed still counts when there is no Check Progress result. Not a requirement: the certificate needs every Unit Test.
  function certStats(E) {
    const rs = Core.rankScore(st); const best = (Core.S.finalAttempts || []).filter(a => a.status === 'final' && a.passed).reduce((a, x) => Math.max(a, x.pct), 0);
    const pc = E && (Core.IS_ESL ? E.paper && [E.paper.pct, 'Progress Check'] : E.set ? [E.set.pct, `${E.set.tier} set`] : E.paper ? [E.paper.pct, `${E.paper.tier} paper`] : null);   // English: every paper is a whole test, so there are no sets
    return { units: `${Math.min(Core.unitCount(), Object.keys(st.results || {}).filter(k => k.startsWith(`stage${Core.STAGE}-unit`)).length)} / ${Core.unitCount()}`, avg: rs ? rs.score.toFixed(0) + '%' : '—',
      final: pc ? Math.round(pc[0]) + '%' : best ? best.toFixed(0) + '%' : '—', finalLbl: pc ? pc[1] : null, hours: (Core.totalSeconds() / 3600).toFixed(1), level: String(Core.levelInfo().level) };
  }
  // the End of Year line in words: paper score and complete set kept apart
  const eoyText = E => Core.IS_ESL ? (E.paper ? `End of Year (Progress Check): your best paper is ${E.paper.pct}%. You have sat ${E.sat} paper${E.sat > 1 ? 's' : ''}.` : 'End of Year: sit a Progress Check paper when you are ready. Your best one is shown on your certificate.')
    : E.set ? `End of Year (Progress Check): best complete set ${E.set.pct}% (${E.set.tier}). ${E.complete} complete set${E.complete > 1 ? 's' : ''} and ${E.sat} paper${E.sat > 1 ? 's' : ''} sat; best single paper ${E.paper.pct}% (${E.paper.tier}).`
    : E.paper ? `End of Year (Progress Check): best single paper ${E.paper.pct}% (${E.paper.tier}). Sit Paper 1 and Paper 2 of one set for a complete-set result.` : 'End of Year: sit Progress Check papers when you are ready. They are shown on your certificate; you do not need all 20 papers.';
  async function viewCert() {
    const m = $main(); m.append(bar(`Cambridge ${Core.stageName(Core.STAGE)} certificate`));
    await Core.refreshFinal().catch(() => { });
    let cert = null; try { cert = await Core.certificate(st); } catch (e) { cert = null; }
    const E = PaperCore.eoy(await pcList(), await pcMine()), eoyP = el('p', { class: 'muted', id: 'certEoy' }, eoyText(E));
    const passedU = Object.keys(st.results || {}).filter(k => k.startsWith(`stage${Core.STAGE}-unit`)).length;
    if (!cert) {
      const items = [], needU = Core.unitCount();
      if (passedU < needU) items.push({ what: `pass every Unit Test (${needU}) – ${passedU} so far`, route: 'tests' });
      m.append(lockScreen(`Your Cambridge ${Core.stageLabel()} certificate`, `Each subject has its own certificate for each stage. It is awarded when you have passed every Unit Test of Cambridge ${Core.stageLabel()}. Here is what is left:`, items), eoyP);
      const img = el('img', { class: 'certimg', alt: `Preview of the Cambridge ${Core.stageName(Core.STAGE)} certificate` }); m.append(el('section', { class: 'card certwrap' }, img));
      drawCert({ name: st.name, code: `AE-${Core.IS_ESL ? 'E' + Core.stageNo(Core.STAGE) : Core.IS_MATHS ? 'M' + Core.stageNo(Core.STAGE) : 'S' + Core.STAGE}-XXXX-XXXXXXXX`, date: '—', ...certStats(E) }, true).then(cv => { img.src = cv.toDataURL('image/png'); });
      return;
    }
    const c = { name: cert.name, code: cert.code, date: new Date(cert.date).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' }), ...certStats(E) };
    const img = el('img', { class: 'certimg', alt: `Certificate for ${c.name}, code ${c.code}` }); const msg = el('span', { class: 'muted' });
    m.append(el('section', { class: 'card certwrap' }, el('h2', {}, `🎓 Your Cambridge ${Core.stageName(Core.STAGE)} certificate`), el('p', {}, 'Certificate code: ', el('b', { id: 'certCode' }, c.code), ' · Awarded: ' + c.date),
      el('p', { class: 'muted' }, 'Anyone can check this certificate at ', el('a', { href: '#verify' }, 'Verify a certificate'), ' using the code.'), eoyP, img,
      el('div', { class: 'btnrow' }, el('button', { class: 'btn primary', type: 'button', id: 'dlCert', onclick: async () => { const cv = await drawCert(c); const j = cv.toDataURL('image/jpeg', 0.92); const bytes = Uint8Array.from(atob(j.split(',')[1]), x => x.charCodeAt(0)); const pdf = Core.jpegPdf(bytes, cv.width, cv.height, 842, 595); const r = await Core.saveFile(`Atomic_Certificate_${c.code}.pdf`, new Blob([pdf], { type: 'application/pdf' })); msg.textContent = r === 'saved' ? 'Downloaded.' : r === 'declined' ? 'Download cancelled.' : 'Could not download.'; } }, '⬇ Download PDF'), msg)));
    drawCert(c).then(cv => { img.src = cv.toDataURL('image/png'); });
  }

  /* ---------- Lower Secondary → Stage → Unit (every level of the breadcrumb is a page) ---------- */
  const PRICE = (window.ATOMIC_CONFIG || {}).stagePrice || 'US$49';
  const cardPrice = () => planPrice(1, '6m') + (BANK() ? ' + VAT' : '');   // one subject, 6 months: the same figure as on the Prices page and in the order
  // no card checkout and real families (production): there is no test checkout (the server refuses it); families pay by bank transfer
  const CARD = (window.ATOMIC_CONFIG || {}).cardPay === 'dodo';   // international card through Dodo Payments (hosted checkout, every plan)
  const NOPAY = !CARD && (window.ATOMIC_CONFIG || {}).env === 'production';
  const buyErr = x => ({ payments_closed: 'Payments are not open yet.', checkout_closed: 'The payment window was closed – nothing was charged.', payment_pending: 'Payment received – your course opens in a minute. Reload the page if it does not.',
    stage_locked: 'You must finish 70% of the practice and Unit Tests of your current stage before you can open a new stage.', already_enrolled: 'You already have this course.', payments_unavailable: 'The payment page could not load. Check your connection and try again.', price_changed: 'The price has changed. Reload the page to see it – nothing was charged.' }[x && x.code] || errText(x));
  const crumbs = (...tail) => el('nav', { class: 'crumb', 'aria-label': 'Breadcrumb' }, el('a', { href: '#home' }, 'Dashboard'), ' › ', el('a', { href: '#level' }, Core.levelName(Core.STAGE)), ...tail.flatMap(t => [' › ', t]));
  // ---- course catalogue: subjects × levels (the page shows Stages 1–9; IGCSE and A Level entries stay in the catalogue for later) ----
  let CATALOG = null;
  async function loadCatalog() { if (!CATALOG) { try { const r = await fetch('content/catalog.json'); CATALOG = r.ok ? await r.json() : null; } catch (e) { CATALOG = null; } } return CATALOG; }
  const subjTag = (S0) => el('span', { class: 'subjtag', style: `--sc:${S0.color}` }, S0.icon + ' ' + S0.name);
  const ageOf = n => `Ages ${n + 4}–${n + 5}`;   // Cambridge Stage n is the school year for ages n+4 to n+5
  // the characters of the course pages: each stage's island guide (Stages 1–6), a library character for Stages 7–9 and a host for the page;
  // no character appears twice, on one page or across the three subjects
  const CAST = { science: { host: 'explorer', 7: 'inventor', 8: 'detective', 9: 'astronaut' }, maths: { host: 'instructor', 7: 'architect', 8: 'engineer', 9: 'accountant' },
    esl: { host: 'teacher', 7: 'reporter', 8: 'author', 9: 'storyteller' } };
  const CAST_NAME = { explorer: 'the explorer', inventor: 'the inventor', detective: 'the detective', astronaut: 'the astronaut', instructor: 'the maths teacher', architect: 'the architect',
    engineer: 'the engineer', accountant: 'the accountant', teacher: 'the English teacher', reporter: 'the reporter', author: 'the author', storyteller: 'the storyteller' };
  function stageChar(subject, key, n) {   // {svg, name}
    const W = window.Islands && Islands.world(key);
    if (W && n <= 6) { const T = Islands.theme(W); return { svg: `<svg viewBox="-50 -48 100 76" role="img" aria-label="${T.guide}">${Islands.turtle(1, W)}</svg>`, name: `${T.guide} the ${T.kind}` }; }
    const a = (CAST[subject] || {})[n]; return a && window.Art && Art.has(a) ? { svg: Art.svg(a, 96, CAST_NAME[a] || a), name: CAST_NAME[a] || a } : null;
  }
  function courseCard(c, S0) {
    const isStage = !!c.stage && c.status !== 'soon' && !Core.stageLocked(c.stage); const en = isStage && st && !isGuest() && Core.enrolled(c.stage), mine = en;
    const other = isStage && st && !isGuest() && !en && Core.myCourses().length && Core.levelOf(c.stage) !== Core.learnerStage();   // one stage per learner
    const state = c.status === 'soon' || (c.stage && Core.stageLocked(c.stage)) ? 'soon' : mine ? 'mine' : other ? 'locked' : c.status === 'enrol' || isStage ? 'enrol' : 'open';
    const now = mine && c.stage === Core.STAGE, n = c.badge || c.stage;
    const tag = { soon: 'Coming soon', mine: now ? 'Studying now' : 'In your plan', enrol: '', open: 'Open', locked: `Opens after Stage ${Core.learnerStage()}` }[state];
    const btn = state === 'soon' ? el('a', { class: 'btn small', href: '#stage-' + c.stage }, 'See details')
      : state === 'locked' ? el('a', { class: 'btn small', href: '#stage-' + c.stage }, 'See the stage')
      : state === 'mine' || state === 'open' ? el('a', { class: 'btn small primary', href: '#stage-' + c.stage }, now ? 'Continue' : 'Open')
        : el('a', { class: 'btn small gold', href: '#checkout-' + c.stage }, `Enrol for ${cardPrice()}`);
    const who = stageChar(S0.id, c.stage, n);
    return el('article', { class: 'ccard ' + state + (now ? ' now' : ''), id: 'stageCard' + c.stage, style: `--sc:${S0.color}` },
      el('span', { class: 'cclv' }, el('b', { 'aria-hidden': 'true' }, String(n)), who ? el('span', { class: 'ccchar', html: who.svg }) : null),
      el('div', { class: 'ccbody' },
        el('h3', {}, `Stage ${n}`, el('span', { class: 'ccage' }, ageOf(n))),
        who ? el('span', { class: 'ccguide' }, 'Your guide: ', el('b', {}, who.name)) : null,
        el('p', { class: 'ccabout' }, now ? `${Core.unitCount()} units, about ${estH(Core.INDEX.est || 0)} of learning, Unit Tests, the Checkpoint exam room, end-of-year exams and a certificate.` : c.about || ''),
        el('div', { class: 'ccfoot' }, tag ? el('span', { class: 'cctag' }, tag) : null, btn)));
  }
  async function viewCourses(subject) {
    const m = $main(); const K = await loadCatalog(); if (!K) { m.append(el('p', {}, 'Could not load the courses.')); return; }
    subject = subject || 'science'; const S0 = K.subjects.find(x => x.id === subject) || K.subjects[0];
    const LV = K.levels.filter(L => L.id === 'primary' || L.id === 'lsec');   // for now Camday teaches Stages 1–9 only (no IGCSE or A Level)
    const list = K.courses.filter(c => c.subject === S0.id && c.stage && LV.some(L => L.id === c.level)), num = c => c.badge || c.stage;
    const lo = Math.min(...list.map(num)), hi = Math.max(...list.map(num)), byN = {}; list.forEach(c => { byN[num(c)] = c; });
    const name = S0.id === 'esl' ? 'English as a Second Language' : S0.name;
    const step = g => { const c = byN[g]; if (!c) return el('li', { class: 'lstep none' }, el('span', {}, g));
      const mine = st && !isGuest() && Core.enrolled(c.stage), now = mine && c.stage === Core.STAGE;
      return el('li', { class: 'lstep' + (mine ? ' mine' : '') + (now ? ' now' : '') }, el('button', { type: 'button', 'aria-label': `Stage ${g}${now ? ', studying now' : mine ? ', in your plan' : ''}`,
        onclick: () => { const t = document.getElementById('stageCard' + c.stage); if (t) { t.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center' }); t.classList.remove('flash'); void t.offsetWidth; t.classList.add('flash'); } } }, g), now ? el('small', {}, 'You') : null); };
    const w = document.getElementById('wrap'); w.classList.add('landing');
    const art = (cls, html) => el('div', { class: cls, html });
    const codes = LV.map(L => { const cs = list.filter(c => c.level === L.id); return cs.length ? `${L.name} (${[...new Set(cs.map(c => c.code))].join(', ')})` : null; }).filter(Boolean);
    w.before(el('section', { class: 'chero', style: `--sc:${S0.color}` }, el('div', { class: 'chero-in' },
      el('div', { class: 'chero-txt' },
        el('nav', { class: 'subjtabs', role: 'tablist', 'aria-label': 'Subjects' }, ...K.subjects.map(x => el('a', { role: 'tab', class: 'subjtab' + (x.id === S0.id ? ' on' : ''), 'aria-selected': String(x.id === S0.id), href: '#courses-' + x.id, style: `--sc:${x.color}` }, el('i', { 'aria-hidden': 'true' }), x.name))),
        el('h1', {}, `Cambridge ${name}`),
        el('p', { class: 'cfit' }, el('span', { class: 'cfit-ic', 'aria-hidden': 'true' }, '✓'), el('span', {}, el('b', {}, 'Supports the Cambridge curriculum your school teaches. '), `Every unit follows the ${codes.join(' and ')} curriculum framework, stage by stage, so it fits alongside lessons at school.`)),
        el('p', { class: 'chero-sub' }, `Stages ${lo} to ${hi}, for ages ${lo + 4} to ${hi + 5}. Each stage is one school year. You choose a 6-month or 1-year plan and study one stage at a time.`)),
      (() => { const h = (CAST[S0.id] || {}).host;   // the page's host greets the visitor, next to the subject's picture
        if (!h || !window.Art || !Art.has(h)) return art('chero-art', CourseArt.hero(S0.id));
        const hi = { science: 'Hello, explorer! Pick your stage and let’s find out how the world works.', maths: 'Hi! Every stage builds on the one before. Where shall we start?', esl: 'Hello! Read, listen, speak and write — one stage at a time.' }[S0.id] || 'Hello! Pick your stage.';
        return el('div', { class: 'chero-art chost' }, el('div', { class: 'chost-bg', html: CourseArt.hero(S0.id) }), el('div', { class: 'chost-who', html: Art.svg(h, 96, CAST_NAME[h] || h) }), el('p', { class: 'chost-bub' }, hi)); })(),
      el('div', { class: 'ladder' },
        el('div', { class: 'lgrp' }, el('ol', {}, ...[1, 2, 3, 4, 5, 6].map(step)), el('span', { class: 'lname' }, 'Cambridge Primary')),
        el('div', { class: 'lgrp' }, el('ol', {}, ...[7, 8, 9].map(step)), el('span', { class: 'lname' }, 'Lower Secondary')),
        el('span', { class: 'lflag' }, 'Checkpoint tests')))));
    // what every unit of a stage has, in the order the learner meets it
    const STEPS = [['learn', 'Learn', 'A short lesson with pictures that stops to ask you questions.'], ['practice', 'Practice', 'Questions for every topic, marked straight away with hints.'],
      ['worksheet', 'Print a worksheet', 'Practice on paper, the way school tests are written.'], ['test', 'Take the Unit Test', 'A timed test in the exam room, then a certificate for the stage.']];
    m.append(el('section', { class: 'csteps', style: `--sc:${S0.color}` }, el('h2', {}, 'How each unit works'),
      el('ol', {}, ...STEPS.map(([k, t, d]) => el('li', {}, art('cstep-art', CourseArt.step(k)), el('b', {}, t), el('span', {}, d))))));
    LV.forEach(L => {
      const cs = list.filter(c => c.level === L.id); if (!cs.length) return;
      const lc = [...new Set(cs.map(c => c.code))].join(', ');
      m.append(el('section', { class: 'lvlgroup', style: `--sc:${S0.color}` }, el('header', { class: 'lvlhead' }, art('lvl-art', CourseArt.level(S0.id, L.id)),
        el('div', {}, el('h2', {}, L.name), el('p', {}, `${L.ages.replace(/^a/, 'A')}, Cambridge syllabus ${lc}`))),
        el('div', { class: 'ccgrid' }, ...cs.map(c => courseCard(c, S0)))));
    });
  }
  function viewLevel() { return viewCourses('science'); }
  async function viewCourse(id) {
    const m = $main(); const K = await loadCatalog(); const c = K && K.courses.find(x => x.id === id); if (!c) return go('courses');
    if (c.status !== 'soon' && c.stage) return go('stage-' + c.stage);
    const S0 = K.subjects.find(x => x.id === c.subject), L = K.levels.find(x => x.id === c.level);
    pageHero(`${S0.name.toUpperCase()} · ${L.short.toUpperCase()} · SYLLABUS ${c.code}`, c.title, c.about || `${L.name} ${S0.name}.`);
    m.append(el('nav', { class: 'crumb2' }, el('a', { href: '#courses-' + S0.id }, S0.name), ' › ', L.short, ' › ', c.title));
    const box = el('section', { class: 'card', style: 'display:flex;flex-direction:column;gap:14px' }, el('div', { class: 'cphead' }, subjTag(S0), el('span', { class: 'status todo' }, 'Coming soon')),
      el('p', { style: 'margin:0' }, `This course is being written by the Camday teaching team. It will work like Cambridge ${Core.stageLabel()}: short lesson videos with pause questions, practice for every topic, print-only worksheets, timed Unit Tests in the exam room and a certificate.`));
    if (c.strands) box.append(el('div', {}, el('b', {}, 'Curriculum strands'), el('div', { class: 'chips' }, ...c.strands.map(x => el('span', { class: 'chip' }, x)))));
    if (c.exams) box.append(el('div', {}, el('b', {}, 'Checkpoint exam room (practice papers in this format)'), el('ul', { style: 'margin:6px 0 0' }, ...c.exams.map(e => el('li', {}, el('b', {}, `${S0.name} ${e.code}`), ` · ${e.name} · ${e.minutes} minutes · ${e.marks} marks · ${e.note}`)))));
    const msg = el('span', { class: 'muted' });
    box.append(el('div', { class: 'btnrow' }, st && !isGuest() ? el('button', { class: 'btn gold', type: 'button', id: 'notifyMe', onclick: () => { Backend.track('course_interest', { learner: st.id, course: c.id }); QE.setTxt(msg, '✓ Thank you – we will tell you when it opens.'); } }, '🔔 Tell me when it opens') : null, el('a', { class: 'btn', href: '#courses-' + S0.id }, 'All ' + S0.name + ' courses'), msg));
    m.append(box);
  }
  async function viewStage(g) {
    const m = $main();
    if (g !== Core.STAGE && Core.stageLocked(g)) { stageSoon(g); return; }
    if (g !== Core.STAGE && isGuest()) {   // a visitor browses any course freely: open it as a guest; one topic previews, the rest shows locked
      try { await Loading.overlay(`Opening Cambridge ${Core.stageLabel(g)}`, Core.switchStage(g)); C = Core.C; st = Core.cur(); Core.setGuestSec(((Core.INDEX.units.find(u => u.ready) || { n: 1 }).n) + '.1'); return render(); } catch (e) { }
    }
    if (g !== Core.STAGE && (Core.enrolled(g) || Core.S.tester)) {   // an enrolled stage (or any stage for a tester account): open it
      try { const r = await fetch(`content/stage${g}.json`); if (r.ok && (await r.json()).units.some(u => u.ready)) { await Loading.overlay(`Opening Cambridge ${Core.stageLabel(g)}`, Core.switchStage(g)); C = Core.C; st = Core.cur(); return render(); } } catch (e) { }
    }
    if (g !== Core.STAGE) {
      pageHero(Core.levelName(g).toUpperCase(), `Cambridge ${Core.stageName(g)}`, Core.enrolled(g) ? `You are enrolled in Cambridge ${Core.stageName(g)}.` : `Cambridge ${Core.stageName(g)} is a separate course.`);
      m.append(crumbs(`Cambridge ${Core.stageName(g)}`));
      if (!Core.enrolled(g)) { m.append(await buyOrLockCard(g)); return; }
      m.append(el('section', { class: 'card done' }, el('h2', {}, `✓ Enrolled in Cambridge ${Core.stageName(g)}`), el('p', {}, `The Cambridge ${Core.stageName(g)} units open here as soon as they have been reviewed. You will get a notification.`), el('a', { class: 'btn small', href: `#stage-${Core.STAGE}` }, `Back to Cambridge ${Core.stageName(Core.STAGE)}`)));
      return;
    }
    if (window.Islands && Islands.world(Core.STAGE)) return viewIslands(m);   // the world map of Science 1–6, Maths 1–6 and English 2–6
    if (window.Islands && Islands.music.on) Islands.music.stop();   // no world here: the map music must not follow the learner
    const tot = Core.totalSeconds(), passedN = Object.keys(st.results || {}).filter(k => k.startsWith(`stage${Core.STAGE}-unit`)).length;
    pageHero(Core.IS_ESL ? (Core.STAGE <= 26 ? 'CAMBRIDGE PRIMARY ESL' : 'CAMBRIDGE LOWER SECONDARY ESL') : Core.IS_MATHS ? (Core.STAGE <= 16 ? 'CAMBRIDGE PRIMARY MATHEMATICS' : 'CAMBRIDGE LOWER SECONDARY MATHEMATICS') : Core.IS_PRIMARY ? 'CAMBRIDGE PRIMARY SCIENCE' : 'CAMBRIDGE LOWER SECONDARY SCIENCE', `Cambridge ${Core.stageLabel()}`, 'Open any unit at any time – you do not have to finish one before starting another.',
      [statCard(el('span', { class: 'ti big' }, '⏱'), `≈ ${estH(Core.INDEX.est || 0)}`, 'whole course'), statCard(el('span', { class: 'ti big' }, '📚'), hrs(tot), 'you have studied'), statCard(ringIcon(Math.round(passedN / Core.unitCount() * 100)), `${passedN} / ${Core.unitCount()}`, 'units completed')]);
    m.append(crumbs(`Cambridge ${Core.stageName(Core.STAGE)}`));
    const rows = Core.INDEX.units.map(u => { const res = (st.results || {})[u.id], sec = Core.unitSeconds(u.n);
      return el('a', { class: 'lbrow srow2', href: '#u-' + u.n, 'data-unit': u.n }, el('span', {}, unitIcon(u.n)), el('span', {}, el('b', {}, `Unit ${u.n} · ${u.t}`), el('br'), el('small', { class: 'muted' }, `${u.strand} · ${(u.sections || []).length} topics · ${u.qs || 0} questions`)),
        el('span', {}, el('small', { class: 'muted' }, 'Estimated'), el('br'), el('b', {}, estH(u.est || 0))), el('span', {}, el('small', { class: 'muted' }, res ? 'Completed in' : 'Studied'), el('br'), el('b', {}, hrs(sec))),
        el('span', {}, res ? el('span', { class: 'status done' }, `✓ ${res.pct.toFixed(0)}%`) : sec ? el('span', { class: 'status cur' }, 'In progress') : el('span', { class: 'status todo' }, 'Not started'))); });
    m.append(el('section', { class: 'card lbtable', id: 'stageUnits' }, el('div', { class: 'lbrow h srow2' }, el('span', {}, ''), el('span', {}, 'UNIT'), el('span', {}, 'ESTIMATED'), el('span', {}, 'YOUR TIME'), el('span', {}, 'STATUS')), ...rows,
      el('div', { class: 'lbrow srow2 tot' }, el('span', {}, ''), el('b', {}, 'Whole course'), el('b', {}, estH(Core.INDEX.est || 0)), el('b', {}, hrs(tot)), el('span', {}))));
    pcList().then(L => { if (L.length && $main() === m) m.append(progressCard(L)); });
  }
  /* ---------- Science Explorers: the island game map (experiment, Science Stage 4) ----------
     Lesson = island with up to 3 stars; the learner may sail to any island; the Unit Test is the expedition after each cluster.
     Mission islands keep their stars in the lesson's own saved state (video[sid].game), so they follow the learner like any other progress. */
  const isleKey = n => Core.unitId(n);
  const unitState = n => n === Core.UNO ? st : Object.assign({ video: {}, items: {}, stopsWrong: {} }, (Core.S.states || {})[isleKey(n)] || {});
  // The journey moment (world-map stages 1–6): once a lesson's video and practice are done (2 stars; games do not count) or a Unit Test is passed,
  // the map opens by itself and the guide hops to the island and pins its stars. hopStore = what the map has already shown.
  const hopKey = () => `camday.isleHop.${Core.STAGE}.${st && st.id}`;
  const hopStore = () => { try { return JSON.parse(localStorage.getItem(hopKey()) || 'null'); } catch (e) { return null; } };
  const saveHop = S => { try { localStorage.setItem(hopKey(), JSON.stringify(S)); } catch (e) { } };
  const hopSnap = units => ({ l: Object.fromEntries(units.flatMap(u => u.lessons).map(l => [l.id, l.stars])), t: Object.fromEntries(units.filter(u => u.testDone).map(u => [u.n, 1])) });
  function journeyDue(r) {
    const W = window.Islands && st && !isGuest() && Islands.world(Core.STAGE); if (!W || !C || !C.sections) return false;
    const S = hopStore(), us = unitState(Core.UNO);
    const stars = s => lessonStars(W, s, us).v.filter(Boolean).length;
    if (!S) { if (/^(v|ex)-/.test(r)) saveHop({ l: Object.fromEntries(C.sections.map(s => [s.id, stars(s)])), t: (st.results || {})[isleKey(Core.UNO)] ? { [Core.UNO]: 1 } : {} }); return false; }   // first lesson visit: start counting from here
    if (!['unit', 'home', 'result'].includes(r) && !/^v-/.test(r)) return false;
    if ((st.results || {})[isleKey(Core.UNO)] && !S.t[Core.UNO]) return true;
    return C.sections.some(s => !W.missions.includes(s.id) && stars(s) >= 2 && (S.l[s.id] || 0) < 2);
  }
  function lessonStars(W, s, us) {
    if (W.missions.includes(s.id)) { const g = ((us.video || {})[s.id] || {}).game || {}; const v = (g.s || [0, 0, 0]).map(Boolean); return { v, mission: true, g }; }
    const v = [Core.videoDone(us, s), !Core.reqLeft(us, s).length, (s.adv || []).length ? s.adv.every(q => ((us.items || {})[q.id] || {}).done) : !(s.prac || []).some(q => !((us.items || {})[q.id] || {}).done)];
    return { v: [v[0], v[0] && v[1], v[0] && v[1] && v[2]], mission: false };
  }
  async function islandData(W) {
    const packs = await Promise.all(Core.INDEX.units.filter(u => u.ready).map(async u => ({ u, pack: u.n === Core.UNO ? C : await Core.peekUnit(u.n) })));
    const units = []; let here = null, idx = 0;
    packs.forEach(({ u, pack }) => { const us = unitState(u.n), lessons = [];
      (pack.sections || []).forEach(s => { const r = lessonStars(W, s, us), stars = r.v.filter(Boolean).length;
        const objs = (s.objs || []).map(o => ((pack.objectives || {})[o] || {}).t).filter(Boolean);
        const L = { id: s.id, title: s.title, unit: u.n, idx: idx++, stars, v: r.v, open: true, mission: r.mission, done: r.mission && stars >= 3, g: r.g,
          home: !!((us.video || {})[s.id] || {}).home, q: (((s.stops || [])[0] || {}).q || {}).prompt || '', obj: objs[0] || '', objs, vocab: s.vocab || [] };
        if (stars < 2 && !here && u.n === Core.UNO) here = L;   // the boat waits in the unit being studied
        lessons.push(L); });
      const res = (st.results || {})[isleKey(u.n)];
      units.push({ n: u.n, title: u.t, blurb: (pack.unit || {}).blurb || '', lessons, testDone: !!res, testPct: res ? res.pct : null }); });
    if (isGuest()) here = units.flatMap(u => u.lessons).find(l => l.id === Core.guestSec()) || here;   // ESL 1 and 2 start with lesson 1.0, which is closed to guests
    if (!here) { const all = units.flatMap(u => u.lessons); here = all.find(l => l.stars < 2) || all.find(l => l.stars < 3) || all[all.length - 1]; }
    if (here) here.here = true;
    return { units, here };
  }
  const goLesson = (n, route) => { if (n === Core.UNO) return go(route); Core.switchUnit(n).then(() => go(route)); };
  // the sea music keeps playing across the story, the map and the missions; browsers need one tap before sound can start
  const musicPref = () => { try { return localStorage.getItem('camday.seaMusic') === '1'; } catch (e) { return false; } };
  const setMusicPref = on => { try { localStorage.setItem('camday.seaMusic', on ? '1' : '0'); } catch (e) { } };
  function musicOnTap() { if (!musicPref() || Islands.music.on) return; const go1 = () => { if (musicPref() && !Islands.music.on) Islands.music.start(); }; document.addEventListener('pointerdown', go1, { once: true }); document.addEventListener('keydown', go1, { once: true }); }
  async function viewIslands(m) {
    const W = Islands.world(Core.STAGE), T = Islands.theme(W); const { units, here } = await islandData(W); document.documentElement.style.setProperty('--isle-bg', T.bg);
    const all = units.flatMap(u => u.lessons), got = all.reduce((a, l) => a + l.stars, 0), last = units[units.length - 1], treasure = { claimed: units.every(u => u.testDone) };   // the treasure (and the certificate) need every Unit Test
    const I = L => Islands.info(W, L);
    st.last = { route: 'stage-' + Core.STAGE }; Core.persist(); musicOnTap();
    const narrow = window.innerWidth < 700;   // two-column zigzag on phones, wider wave on tablets and computers
    const sea = el('section', { class: 'isle-sea', id: 'isleMap', 'aria-label': `Map of ${W.title}. Scroll down to ${T.go} through the ${T.places}.` }); sea.innerHTML = Islands.map(W, units, narrow, treasure);
    const smooth = () => matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
    const centre = (sel, how) => { const g = sea.querySelector(sel); if (g) g.scrollIntoView({ block: 'center', behavior: how || smooth() }); };
    const notes = all.filter(l => l.mission ? l.g && l.g.note : l.stars >= 1), won = all.filter(l => l.stars >= 3), homes = all.filter(l => l.home), hasHome = all.some(l => I(l).home);
    const musicBtn = el('button', { type: 'button', class: 'btn small', id: 'isleMusic', onclick: () => { if (Islands.music.on) Islands.music.stop(); else Islands.music.start(); setMusicPref(Islands.music.on); drawMusic(); } });
    const drawMusic = () => { musicBtn.textContent = Islands.music.on ? '🔊 Music on' : '🔈 Music off'; musicBtn.setAttribute('aria-pressed', String(Islands.music.on)); }; drawMusic();
    const head = el('section', { class: 'isle-head' }, el('div', {},
        el('p', { class: 'isle-crumb' }, el('a', { href: '#courses-' + (W.subject || 'science') }, W.subject === 'maths' ? 'Mathematics' : W.subject === 'esl' ? 'English (ESL)' : 'Science'), ' › ', `Cambridge Primary Stage ${Core.stageNo(Core.STAGE)}`),
        el('h1', {}, W.title), el('p', { class: 'muted', style: 'margin:0;font-size:15px' }, `${T.go[0].toUpperCase() + T.go.slice(1)} through ${units.length} ${T.groups}. Tap ${T.a} ${T.place}'s name to peek inside, or its picture to start learning. Finish the Unit ${last.n} expedition to claim the treasure.`)),
      el('div', { class: 'isle-stats' }, el('span', { class: 'isle-tot' }, el('b', {}, `★ ${got}`), ` of ${all.length * 3} stars`),
        here && !treasure.claimed ? el('button', { class: 'btn gold', type: 'button', id: 'isleContinue', onclick: () => sail(here) }, `${here.stars ? 'Continue' : 'Start'}: ${here.id} ${I(here).label}`) : null,
        el('button', { type: 'button', class: 'btn small', id: 'isleNotebook', onclick: openNotebook }, `📓 Notebook · ${notes.length}/${all.length}`),
        el('button', { type: 'button', class: 'btn small', id: 'isleCabinet', onclick: openCabinet }, `🗄 Specimens · ${won.length}/${all.length}`),
        hasHome ? el('button', { type: 'button', class: 'btn small', id: 'isleHome', onclick: openHome }, `🏠 Home challenges · ${homes.length}/${all.length}`) : null,
        el('button', { type: 'button', class: 'btn small', id: 'isleBadges', onclick: openBadges }, '🏅 Stage badges'),
        el('button', { type: 'button', class: 'btn small', id: 'isleStory', onclick: () => playStory() }, '▶ The story'), musicBtn));
    // Captain Shelly: praise for new stars since the last visit, otherwise a suggestion for where to sail next
    const skey = `camday.isleStars.${Core.STAGE}.${st.id}`; let before = null; try { before = JSON.parse(localStorage.getItem(skey) || 'null'); localStorage.setItem(skey, String(got)); } catch (e) { }
    const tip = here ? `${here.id} ${I(here).label}: ${I(here).q}` : '';
    const say = before != null && got > before ? `Brilliant, explorer! You won ${got - before} new star${got - before > 1 ? 's' : ''}. ${here ? 'Next, why not try ' + tip : 'Head for the treasure!'}`
      : !got ? `${T.hi} Pick any ${T.place} you like. Tap its name to peek inside, or its picture to start. Not sure? Try the one with my little ${T.vehEm}!` : here ? `Where to next? I suggest ${tip}` : `You explored every ${T.place}. Go and open the treasure!`;
    const guide = el('section', { class: 'isle-guide', 'aria-live': 'polite' }, el('span', { class: 'gturtle', html: `<svg viewBox="-50 -45 100 70" width="86" aria-hidden="true">${Islands.turtle(1, W)}</svg>` }), el('p', {}, el('b', {}, T.guide + ': '), say));
    const chips = el('nav', { class: 'isle-chips', 'aria-label': 'Unit groups' }, ...units.map(u => el('button', { type: 'button', class: 'chip' + (here && here.unit === u.n ? ' on' : ''), 'aria-label': `Unit ${u.n}: ${u.title}. Hear about it`, onclick: () => { centre('#clu-' + u.n); report(u); } }, el('span', { class: 'cu-n' }, String(u.n)), el('span', { class: 'cu-t' }, u.title))),
      el('button', { type: 'button', class: 'chip', onclick: () => centre('#treasure') }, el('span', { class: 'cu-n' }, '★'), el('span', { class: 'cu-t' }, 'Treasure')));
    m.append(head, guide, chips, sea);
    const onKey = (g, fn) => { g.addEventListener('click', fn); g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fn(); } }); };
    sea.querySelectorAll('.isle-pic').forEach(g => onKey(g, () => sail(all.find(l => l.id === g.dataset.sid))));
    sea.querySelectorAll('.isle-peek').forEach(g => onKey(g, () => peek(all.find(l => l.id === g.dataset.peek))));
    sea.querySelectorAll('[data-test]').forEach(g => onKey(g, () => { const n = +g.dataset.test; if (n === last.n && !treasure.claimed) finale(); else Core.switchUnit(n).then(() => go('test')); }));
    sea.querySelectorAll('[data-treasure]').forEach(g => onKey(g, () => treasure.claimed ? celebrate() : openTreasure()));
    sea.querySelectorAll('.clu').forEach(g => onKey(g, () => report(units.find(u => u.n === +g.dataset.unit))));
    requestAnimationFrame(() => { if (treasure.claimed) centre('#treasure', 'auto'); else if (here && got) centre('#isle-' + here.id.replace('.', '-'), 'auto'); });
    // the journey moment: the guide hops to each island finished since the map last showed it and pins the new stars; a passed Unit Test sails on to the next unit's introduction
    let finaleMix = false, mixPlayed = false;
    { const S = hopStore(); saveHop(hopSnap(units));
      const ev = []; if (S) units.forEach((u, ui) => { u.lessons.forEach(l => { if (!l.mission && l.stars > (S.l[l.id] || 0)) ev.push({ L: l, from: S.l[l.id] || 0 }); }); if (u.testDone && !S.t[u.n]) ev.push({ u, next: units[ui + 1] }); });
      // new stars on the visit that finishes the journey: one mixed clip (stars + applause) plays with the finale instead of separate sounds
      try { finaleMix = !!(ev.length && treasure.claimed && !localStorage.getItem(`camday.isleWin.${Core.STAGE}.${st.id}`)); } catch (e) { }
      if (ev.length) setTimeout(() => hopAlong(ev), 500); }
    async function hopAlong(ev) {
      while (document.querySelector('.storyov')) await new Promise(r => setTimeout(r, 400));   // after the world's story or a dialog
      if (!sea.isConnected) return;
      const svg = sea.querySelector('svg'), quick = matchMedia('(prefers-reduced-motion: reduce)').matches, wait = ms => new Promise(r => setTimeout(r, quick ? 0 : ms));
      const at = sel => { const g = sea.querySelector(sel), m0 = g && /translate\(([-\d.]+)[ ,]+([-\d.]+)\)/.exec(g.getAttribute('transform')); return m0 ? [+m0[1], +m0[2] - 40] : null; };
      const isl = l => '#isle-' + l.id.replace('.', '-');
      ev.forEach(e => { if (e.L) for (let k = e.from; k < e.L.stars; k++) { const p = sea.querySelector(`${isl(e.L)} .isle-pic path[transform="translate(${[-26, 0, 26][k]} 58)"]`); if (p) { p.setAttribute('fill', '#FFFFFF'); p.classList.add('hopstar'); } } });   // new stars wait to be pinned
      const first = ev[0].L ? all[all.indexOf(ev[0].L) - 1] : null;
      let pos = (first && at(isl(first))) || (ev[0].L ? at(isl(ev[0].L)) : at('#exp-' + ev[0].u.n));
      const hop = document.createElementNS('http://www.w3.org/2000/svg', 'g'); hop.setAttribute('class', 'hopper'); hop.innerHTML = `<g class="hopbody">${Islands.turtle(1.25, W)}</g>`;
      const put = p => hop.setAttribute('transform', `translate(${p[0]} ${p[1]})`); put(pos); svg.append(hop);
      const stay = sea.querySelector('.herechar'); if (stay) stay.style.visibility = 'hidden';   // the guide waiting on the next lesson is the one that hops
      const jump = async to => { if (!to) return; centre(`.hopper`); await wait(350);
        const [x0, y0] = pos, [x1, y1] = to, top = Math.min(y0, y1) - 110, n = 24, ms = quick ? 0 : 900;
        if (ms) await new Promise(res => { const t0 = performance.now(); const f = t => { const k = Math.min(1, (t - t0) / ms), x = x0 + (x1 - x0) * k, y = (1 - k) * (1 - k) * y0 + 2 * (1 - k) * k * top + k * k * y1; put([x, y]); if (k < 1) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); });
        pos = to; put(pos); hop.classList.remove('land'); void hop.getBBox(); hop.classList.add('land'); };
      for (const e of ev) {
        if (e.L) { centre(isl(e.L)); await wait(500); await jump(at(isl(e.L)));
          const pops = [...sea.querySelectorAll(`${isl(e.L)} .hopstar`)]; if (pops.length && window.Sfx && !finaleMix) Sfx.play('sao-' + Math.min(3, pops.length), { wait: 0 });   // one clip, a note per star, in step with the stars
          for (const p of pops) { p.setAttribute('fill', '#FFE555'); p.classList.remove('hopstar'); p.classList.add('starpop'); await wait(350); }
          await wait(400); }
        else { centre('#exp-' + e.u.n); await wait(500); await jump(at('#exp-' + e.u.n)); sea.querySelector('#exp-' + e.u.n).classList.add('starpop'); if (window.Sfx && !finaleMix) Sfx.play('xong-dao-' + Math.min(6, Math.max(1, Core.levelOf(Core.STAGE))), { wait: 0 }); await wait(900);
          if (e.next) { const L0 = e.next.lessons[0]; centre(isl(L0)); await wait(500); await jump(at(isl(L0))); await wait(500); report(e.next); } }
      }
      // then on to the next lesson, and the guide stays there (the map always shows it on the lesson to do next)
      const nx = here && !treasure.claimed ? here : null;
      if (nx && at(isl(nx)) && String(at(isl(nx))) !== String(pos)) { centre(isl(nx)); await wait(500); await jump(at(isl(nx))); }
      await wait(450); hop.remove(); if (stay) stay.style.visibility = '';
    }
    m.append(el('details', { class: 'card isle-list' }, el('summary', {}, 'Course details: every unit, time and Unit Test result'), await stageTable()));
    pcList().then(L => { if (L.length && $main() === m) m.append(progressCard(L)); });
    // tap a picture = start learning: a mission island opens its mission, any other island opens the lesson (or its practice once the lesson is done)
    function sail(L) { const k = L.id.split('.')[1]; goLesson(L.unit, L.mission ? `isle-${L.unit}-${k}` : !L.v[0] ? `v-${L.unit}-${k}` : `ex-${L.unit}-${k}`); }
    // tap a name = peek inside: what the lesson is about, its words, its stars; then start from there
    function peek(L) {
      const f = I(L), body = el('div', { class: 'isle-card' }, el('div', { class: 'pkhead' }, el('span', { class: 'pkpic', html: Islands.thumb(W, L, 120) }), el('div', {}, el('p', { class: 'isle-name2' }, `${T.placeEm} ${f.name}${L.mission ? ' · Mission ' + T.place : ''}`), el('p', { class: 'isle-q' }, f.q))),
        el('section', {}, el('h4', { class: 'pkh' }, '📖 In this lesson'), el('ul', { class: 'pklist' }, ...(L.objs.length ? L.objs : [f.rule]).map(t => el('li', {}, t)))),
        L.vocab.length ? el('section', {}, el('h4', { class: 'pkh' }, '🔤 Words to learn'), el('div', { class: 'pkwords' }, ...L.vocab.slice(0, 8).map(v => el('button', { type: 'button', class: 'pkword', title: v.def,
          onclick: () => { try { if (v.audio) { new Audio(v.audio).play(); } else { const u = new SpeechSynthesisUtterance(v.w); u.lang = 'en-GB'; speechSynthesis.speak(u); } } catch (e) { } } },
          el('span', { 'aria-hidden': 'true' }, v.emoji || '🔤'), el('b', {}, v.w), el('small', {}, v.def))))) : null,
        el('p', { class: 'pkstars' }, ...Islands.STAR_NAMES.map((n, i) => el('span', { class: L.v[i] ? 'ok' : '' }, (L.v[i] ? '★ ' : '☆ ') + n))));
      // the guide reviews the lesson aloud; the summary, words and stars stay underneath
      announce(`${T.guide} reviews · ${L.id} ${L.title}`, Islands.review(W, L, f.rule), Islands.voice(W, 'review', L.id.replace('.', '-')),
        [{ t: L.stars >= 3 ? 'Revisit ' + T.place : L.stars || (L.g && L.g.step) ? 'Continue exploring' : `Let's ${T.go}`, on: () => sail(L) }], body);
    }
    // Captain Shelly the reporter: a big turtle with a microphone reads the unit's introduction aloud (child's voice), words light up as she speaks
    // Captain Shelly the reporter: a big turtle with a microphone reads aloud (child's voice), words light up as she speaks
    function announce(title, text, src, buttons, extra, fx) {
      const words = text.split(/\s+/), audio = new Audio(src);
      const line = el('p', { class: 'rptext' }, ...words.map(w => el('span', {}, w + ' ')));
      const close = () => { audio.pause(); Islands.music.duck(false); ov.remove(); };
      const replay = () => { audio.currentTime = 0; audio.play().catch(() => { }); };
      const ov = el('div', { class: 'storyov rpov', role: 'dialog', 'aria-modal': 'true', 'aria-label': title },
        el('div', { class: 'rpbox' }, el('button', { type: 'button', class: 'mclose', 'aria-label': 'Close', onclick: () => close() }, AtomicIcons.ic('x', { plain: true, size: 18 })), el('div', { class: 'rpstage', html: Islands.reporter(W) }),
          el('div', { class: 'rpnews' }, el('span', { class: 'rplive' }, '● LIVE'), el('b', {}, title)), line, extra || null,
          el('div', { class: 'mrow', style: 'justify-content:space-between' }, el('button', { type: 'button', class: 'btn small', onclick: close }, 'Close'),
            el('button', { type: 'button', class: 'btn small', onclick: replay }, '↺ Listen again'),
            ...buttons.map(b => el('button', { type: 'button', class: 'btn ' + (b.cls || 'gold'), onclick: () => { close(); b.on(); } }, b.t)))));
      const spans = [...line.children];
      audio.addEventListener('timeupdate', () => { const k = audio.duration ? Math.floor(audio.currentTime / audio.duration * spans.length) : 0; spans.forEach((sp, i) => sp.classList.toggle('on', i <= k)); });
      audio.addEventListener('play', () => { Islands.music.duck(true); ov.classList.add('talking'); });
      audio.addEventListener('ended', () => { Islands.music.duck(false); ov.classList.remove('talking'); spans.forEach(sp => sp.classList.add('on')); });
      ov.addEventListener('keydown', e => { if (e.key === 'Escape') close(); }); ov.addEventListener('click', e => { if (e.target === ov) close(); });
      document.body.append(ov); const f = ov.querySelector('.btn.gold') || ov.querySelector('.btn'); f && f.focus();
      if (fx && window.Sfx) Sfx.cue(fx, { keep: true, wait: 2500 }).then(() => { if (ov.isConnected) replay(); }); else replay();   // the cheer first, then the guide speaks
    }
    function report(u) {
      announce(`${T.guide} reports · Unit ${u.n}: ${u.title}`, Islands.talk(W, u), Islands.voice(W, 'talk', units.indexOf(u) + 1),
        [{ t: `Start Unit ${u.n}`, on: () => sail(u.lessons.find(l => (isGuest() ? l.id === Core.guestSec() : l.stars < 3)) || u.lessons[0]) }]);
    }
    // the last expedition: Captain Shelly sends the learner off to bring the treasure home (every Unit Test is needed)
    function finale() {
      const left = units.filter(u => !u.testDone);
      announce(`${T.guide} reports · The last expedition`, Islands.finaleText(W), Islands.voice(W, 'finale', 1),
        [{ t: last.testDone ? 'See the Unit Tests' : `Start the Unit ${last.n} expedition`, on: () => last.testDone ? go('tests') : Core.switchUnit(last.n).then(() => go('test')) }],
        el('div', { class: 'rpleft' }, el('b', {}, left.length ? `Unit Tests still to pass (${left.length} of ${units.length}):` : 'Every Unit Test is passed!'),
          ...left.map(u => el('button', { type: 'button', class: 'chip', onclick: () => { document.querySelector('.rpov').remove(); Islands.music.duck(false); Core.switchUnit(u.n).then(() => go('test')); } }, `Unit ${u.n} · ${u.title}`))));
    }
    // the treasure is found: it goes into the profile with the certificate, and the next stage is the next voyage
    function openBadges() {
      const lv = Core.stageNo(Core.STAGE), keys = [lv, 10 + lv, 20 + lv].filter(k => Islands.world(k) && Core.STAGES.includes(k));
      const grid = el('div', { class: 'bdgrid bd3' });
      keys.forEach(async k => { const fig = el('figure', {}); grid.append(fig);   // Science, Maths, English in this order
        const Wk = Islands.world(k), mine = k === Core.STAGE, p = mine ? { passed: units.filter(u => u.testDone).length, units: units.length } : await Core.courseProgress(k).catch(() => ({ passed: 0, units: 0 })), won = p.units > 0 && p.passed >= p.units;
        fig.className = (won ? 'won' : '') + (mine ? ' mine' : '');
        fig.append(el('span', { html: Islands.journeyBadge(Wk, won) }), el('figcaption', {}, el('b', {}, `${Islands.subjName(Wk)} · Stage ${lv}`), el('br'), won ? 'Earned!' : `${p.passed} of ${p.units} Unit Tests`)); });
      modal(`🏅 Stage ${lv} badges`, el('div', { class: 'isle-card nb' }, el('p', { class: 'muted', style: 'margin:0' }, `One badge for each subject of Stage ${lv}. Pass every Unit Test of a subject to win its badge.`), grid), [{ t: 'Close' }]);
    }
    function celebrate() {
      const k = Core.stageNo(Core.STAGE), next = k < 9 ? Core.STAGE + 1 : null;
      try { localStorage.setItem(`camday.isleWin.${Core.STAGE}.${st.id}`, '1'); } catch (e) { }
      announce(`Treasure found · ${W.title.replace('Science Explorers: ', '')}`, Islands.winText(W), Islands.voice(W, 'win', 1),
        [{ t: '🎓 My certificate', cls: 'primary', on: () => go('cert') }, { t: '🗺 My treasures', cls: '', on: () => go('profile') }].concat(next ? [{ t: `${T.vehEm} Go to Stage ${k + 1}`, on: () => go('stage-' + next) }] : []),
        el('div', { class: 'rpleft rpwin' }, el('span', { html: `<svg viewBox="-160 -120 320 220" width="200" aria-hidden="true">${Islands.treasure(true, Core.STAGE)}</svg>` }), el('span', { class: 'jbadge', html: Islands.journeyBadge(W, true) })),
        finaleMix && !mixPlayed ? 'sao-hanh-trinh' : 'xong-hanh-trinh');
      mixPlayed = true;   // tapping the treasure later replays the plain cheer; the map stays quiet for the rest of this visit
    }
    function openNotebook() {
      const body = el('div', { class: 'isle-card nb' }, el('p', { class: 'muted', style: 'margin:0' }, `Every ${T.place} you explore adds the rule you discovered. Read them before a Unit Test!`),
        ...units.map(u => el('section', {}, el('h4', { style: 'margin:8px 0 4px' }, `Unit ${u.n} · ${u.title}`), el('ul', { class: 'nblist' }, ...u.lessons.map(l => { const ok = l.mission ? l.g && l.g.note : l.stars >= 1;
          return el('li', { class: ok ? 'ok' : '' }, el('b', {}, l.id + ' '), ok ? I(l).rule : el('span', { class: 'muted' }, l.mission ? 'Win all 3 stars and write your rule here.' : `Explore this ${T.place} to find the rule.`)); })))));
      modal(`📓 Explorer's notebook · ${notes.length} of ${all.length} rules`, body, [{ t: 'Close' }]);
    }
    function openCabinet() {
      const body = el('div', { class: 'isle-card nb' }, el('p', { class: 'muted', style: 'margin:0' }, `Win all 3 stars on ${T.a} ${T.place} to bring its specimen home.`),
        el('div', { class: 'cab' }, ...all.map(l => { const sp = I(l).specimen, ok = l.stars >= 3;
          return el('div', { class: 'cabslot' + (ok ? ' ok' : ''), title: ok ? sp[1] : `${l.id}: win 3 stars` }, el('span', { class: 'cabic', 'aria-hidden': 'true' }, ok ? sp[0] : '?'), el('small', {}, ok ? sp[1] : l.id)); })));
      modal(`🗄 Specimen cabinet · ${won.length} of ${all.length}`, body, [{ t: 'Close' }]);
    }
    function openHome() {
      const body = el('div', { class: 'isle-card nb' }, el('p', { class: 'muted', style: 'margin:0' }, 'Five-minute experiments with things at home. Tick the ones you have tried.'),
        ...units.map(u => el('section', {}, el('h4', { style: 'margin:8px 0 4px' }, `Unit ${u.n} · ${u.title}`), el('ul', { class: 'nblist' }, ...u.lessons.filter(l => I(l).home).map(l => el('li', { class: l.home ? 'ok' : '' },
          el('label', { class: 'homechk' }, el('input', { type: 'checkbox', checked: l.home, onchange: ev => markHome(l, ev.target.checked) }), el('span', {}, el('b', {}, l.id + ' '), I(l).home))))))));
      modal(`🏠 Home challenges · ${homes.length} of ${all.length}`, body, [{ t: 'Close' }]);
    }
    async function markHome(L, on) { if (L.unit !== Core.UNO) { await Core.switchUnit(L.unit); C = Core.C; st = Core.cur(); } const vs = Core.vstate(st, L.id); vs.home = on || undefined; Core.persist(); L.home = on; if (on) toast('🏅 Home scientist! Great experimenting.'); }
    // the story: a tap starts it (so the music can play), the music carries on into the map afterwards
    function playStory() {
      const S = Islands.story(W, units); let i = -1, speak = true;
      const pic = el('div', { class: 'stpic' }), txt = el('p', { class: 'sttxt', 'aria-live': 'polite' }), dots = el('div', { class: 'stdots', 'aria-hidden': 'true' });
      speak = true; const voice = new Audio(); voice.addEventListener('play', () => { Islands.music.duck(true); ov.classList.add('talking'); }); voice.addEventListener('ended', () => { Islands.music.duck(false); ov.classList.remove('talking'); }); voice.addEventListener('pause', () => { Islands.music.duck(false); ov.classList.remove('talking'); });
      const say = () => { voice.pause(); if (!speak || i < 0) return; voice.src = Islands.voice(W, 'story', i + 1); voice.play().catch(() => { }); };
      voice.addEventListener('ended', () => { const at = i; setTimeout(() => { if (ov.isConnected && i === at && i < S.length - 1) { i++; draw(); } }, 1200); });   // plays on like a short film; Next still skips ahead
      const next = el('button', { type: 'button', class: 'btn gold', id: 'storyNext', onclick: () => { if (i < 0) { Islands.music.start('happy'); setMusicPref(true); drawMusic(); } if (i < S.length - 1) { i++; draw(); } else close(); } });
      const read = el('button', { type: 'button', class: 'btn small', 'aria-pressed': 'true', onclick: () => { speak = !speak; read.setAttribute('aria-pressed', String(speak)); read.textContent = speak ? '🔊 Voice on' : '🔇 Voice off'; say(); } }, '🔊 Voice on');
      const ov = el('div', { class: 'storyov', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'The story of ' + W.title },
        el('div', { class: 'storybox' }, el('button', { type: 'button', class: 'mclose', 'aria-label': 'Close the story', onclick: () => close() }, AtomicIcons.ic('x', { plain: true, size: 18 })), pic, txt, dots, el('div', { class: 'mrow', style: 'justify-content:space-between' }, el('button', { type: 'button', class: 'btn small', id: 'storySkip', onclick: () => close() }, 'Skip'), read, next)));
      function draw() {
        if (i < 0) { pic.innerHTML = Islands.storyScene('sea', W, units); txt.textContent = `${W.title}. Tap “Start the adventure” – turn your sound on!`; dots.innerHTML = ''; next.textContent = '▶ Start the adventure'; next.focus(); return; }
        pic.innerHTML = Islands.storyScene(S[i][0], W, units); txt.textContent = S[i][1]; dots.innerHTML = S.map((_, k) => `<i class="${k === i ? 'on' : ''}"></i>`).join(''); next.textContent = i < S.length - 1 ? 'Next ›' : `Let's ${T.letsGo}!`; say(); next.focus(); }
      function close() { voice.pause(); Islands.music.duck(false); ov.remove(); if (Islands.music.on) Islands.music.start(); try { localStorage.setItem(`camday.isleStory.${Core.STAGE}.${st.id}`, '1'); } catch (e) { } }
      ov.addEventListener('keydown', e => { if (e.key === 'Escape') close(); }); document.body.append(ov); draw();
    }
    let seen = '1'; try { seen = localStorage.getItem(`camday.isleStory.${Core.STAGE}.${st.id}`); } catch (e) { }
    if (!seen) setTimeout(playStory, 300);   // the first visit to each world opens with its story
    let cheered = null; try { cheered = localStorage.getItem(`camday.isleWin.${Core.STAGE}.${st.id}`); } catch (e) { }
    if (seen && treasure.claimed && !cheered) setTimeout(celebrate, 500);   // the moment the last Unit Test is passed
    function openTreasure() {
      const done = units.filter(u => u.testDone).length;
      const body = el('div', { class: 'isle-card' }, el('p', { class: 'isle-q' }, treasure.claimed ? `You went through every group and finished the Unit ${last.n} expedition. ${Islands.prof(W)}'s treasure is yours!` : `The treasure is waiting at the end of the journey. Pass every Unit Test (all ${units.length} expeditions) to open the chest and earn your certificate.`),
        el('ul', { class: 'isle-tasks' }, ...units.map(u => el('li', { class: u.testDone ? 'ok' : '' }, el('span', { class: 'isle-st', 'aria-hidden': 'true' }, u.testDone ? '★' : '☆'), el('span', {}, el('b', {}, `Unit ${u.n} expedition`), el('br'), el('small', {}, u.testDone ? `Done – ${Math.round(u.testPct)}%` : 'Not done yet'))))),
        el('p', { class: 'muted', style: 'margin:0' }, `${done} of ${units.length} expeditions done.`));
      modal(treasure.claimed ? '💰 Treasure found!' : `💰 ${Islands.prof(W)}'s treasure`, body, !treasure.claimed ? [{ t: 'Close' }, { t: `${T.vehEm} The last expedition`, cls: 'gold', on: () => { finale(); } }] : [{ t: 'Close' }]);
    }
  }
  async function stageTable() {
    const tot = Core.totalSeconds();
    const rows = Core.INDEX.units.map(u => { const res = (st.results || {})[u.id], sec = Core.unitSeconds(u.n);
      return el('a', { class: 'lbrow srow2', href: '#u-' + u.n, 'data-unit': u.n }, el('span', {}, unitIcon(u.n)), el('span', {}, el('b', {}, `Unit ${u.n} · ${u.t}`), el('br'), el('small', { class: 'muted' }, `${(u.sections || []).length} lessons`)),
        el('span', {}, el('small', { class: 'muted' }, 'Estimated'), el('br'), el('b', {}, estH(u.est || 0))), el('span', {}, el('small', { class: 'muted' }, 'Studied'), el('br'), el('b', {}, hrs(sec))),
        el('span', {}, res ? el('span', { class: 'status done' }, `✓ ${res.pct.toFixed(0)}%`) : sec ? el('span', { class: 'status cur' }, 'In progress') : el('span', { class: 'status todo' }, 'Not started'))); });
    return el('div', { class: 'lbtable', id: 'stageUnits' }, ...rows, el('div', { class: 'lbrow srow2 tot' }, el('span', {}, ''), el('b', {}, 'Whole course'), el('b', {}, estH(Core.INDEX.est || 0)), el('b', {}, hrs(tot)), el('span', {})));
  }
  async function viewIsle(sid) {
    const W = window.Islands && Islands.world(Core.STAGE), s = Core.sec(sid), m = $main();
    if (!W || !s || !W.missions.includes(sid)) return go('stage-' + Core.STAGE);
    const { units } = await islandData(W); const L = units.flatMap(u => u.lessons).find(l => l.id === sid);
    if (!L || !L.open) return go('stage-' + Core.STAGE);
    const f = Islands.info(W, L), meta = [f.label, f.name, f.q], vs = Core.vstate(st, sid); musicOnTap(); vs.game = vs.game || {}; st.last = { route: 'isle-' + R(sid) }; Core.persist();
    subbar('', el('a', { class: 'back', href: '#stage-' + Core.STAGE }, '← Back to the map'), el('span', { class: 'sep' }), el('span', { class: 'ttl' }, `${meta[1]} · ${sid} ${s.title}`));
    const host = el('section', { class: 'card mission', id: 'mission' });
    m.append(el('div', { class: 'isle-page' }, el('div', { class: 'isle-main' }, el('header', { class: 'mhead' }, el('p', { class: 'eyebrow', style: 'margin:0' }, `Lesson ${sid} · ${s.title}`), el('h1', {}, meta[1]), el('p', { class: 'isle-q' }, meta[2])), host),
      el('aside', { class: 'isle-side' }, el('section', { class: 'card' }, el('h2', { style: 'margin:0 0 8px;font-size:18px' }, 'Island library'), el('p', { class: 'muted', style: 'margin:0 0 10px' }, 'Your mission waits here while you look.'),
        el('div', { class: 'isle-lib' }, el('a', { class: 'btn small', href: '#v-' + R(sid) }, '▶ Watch the lesson'), s.lab ? el('a', { class: 'btn small', href: '#lab-' + R(sid) }, '🧪 Lab') : null,
          el('a', { class: 'btn small', href: '#ex-' + R(sid) }, '✏️ Practice questions'), (s.pdf || []).length ? el('a', { class: 'btn small', href: '#v-' + R(sid) }, '📄 Lesson document') : null, el('a', { class: 'btn small', href: '#ws-' + R(sid) }, '📄 Worksheet'))),
      el('section', { class: 'card', style: 'margin-top:14px' }, el('h2', { style: 'margin:0 0 6px;font-size:18px' }, '🏠 Try it at home'), el('p', { style: 'margin:0 0 10px' }, f.home),
        el('label', { class: 'homechk' }, el('input', { type: 'checkbox', checked: !!vs.home, onchange: ev => { vs.home = ev.target.checked || undefined; Core.persist(); if (ev.target.checked) toast('🏅 Home scientist! Great experimenting.'); } }), el('span', {}, 'We did it!'))))));
    Islands.mission(sid, host, vs.game, () => { Core.persist(); xpTick && xpTick(); }, () => go('stage-' + Core.STAGE));
  }
  // one stage per learner: a course of the learner's own stage can be added; another stage opens after 70 % of the current one's practice and Unit Tests
  async function buyOrLockCard(g) {
    const lv = Core.learnerStage(), same = Core.levelOf(g) === lv || !Core.myCourses().length;
    if (isGuest()) return guestWall('Create a free account first');
    if (same) return el('section', { class: 'card lockcard', id: 'addCourse' }, el('h2', {}, `➕ Add ${Core.subjectOf(g)} to your Stage ${Core.levelOf(g)}`),
      el('p', {}, `You study Stage ${lv}. You can add ${Core.subjectOf(g)} Stage ${Core.levelOf(g)} to your plan at any time.`), el('a', { class: 'btn gold', href: '#checkout-' + g }, `Add · ${cardPrice()}`, el('span', { class: 'arr' }, ' →')));
    const p = await Core.levelProgress(lv);
    if (p.ready) return el('section', { class: 'card done', id: 'moveOn' }, el('h2', {}, `🎉 You can move on to Cambridge ${Core.stageName(g)}`),
      el('p', {}, `You have done ${p.practice}% of the practice and passed ${p.tests}% of the Unit Tests of Stage ${lv}.`), el('a', { class: 'btn gold', href: '#checkout-' + g }, `Enrol · ${cardPrice()}`, el('span', { class: 'arr' }, ' →')));
    const bar = (label, v) => el('div', { class: 'mvbar' }, el('span', {}, label), el('span', { class: 'pbar' }, el('i', { style: `width:${Math.min(100, v)}%` })), el('b', {}, `${v}% / ${Core.MOVE_ON}%`));
    return el('section', { class: 'card lockcard', id: 'stageLocked' }, el('h2', {}, `🔒 Cambridge ${Core.stageName(g)} is locked`),
      el('p', {}, `You are studying Stage ${lv}. You must finish ${Core.MOVE_ON}% of the practice and ${Core.MOVE_ON}% of the Unit Tests of Stage ${lv} before you can open a new stage.`),
      bar('Practice done', p.practice), bar('Unit Tests passed', p.tests),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn primary small', href: '#stage-' + Core.STAGE }, `Back to my Stage ${lv}`, el('span', { class: 'arr' }, ' →'))));
  }
  // choose (or complete) a plan for the learner's stage: one subject, or every subject of the stage
  async function viewPlans() {
    const m = $main(); if (Core.orgStudent()) { m.append(el('section', { class: 'card narrow', id: 'orgManaged' }, el('h1', {}, 'Your school manages your course'), el('p', {}, 'Your courses are given by your school. Ask your teacher if a course is missing.'), el('a', { class: 'btn primary', href: '#home' }, 'Back to my course'))); return; }
    const first = !Core.myCourses().length, lv = (first && UI.wiz && UI.wiz.lv) || Core.learnerStage(); const e = errBox();   // nothing bought yet: a wrong Stage can still be changed here
    const avail = Core.subjectKeys(lv).filter(k => !Core.stageLocked(k)), todo = isGuest() ? avail : avail.filter(k => !Core.enrolled(k));   // a guest "has" Science 7 only as the free try-out
    pageHero('YOUR PLAN', `Cambridge Stage ${lv}`, Core.myCourses().length ? 'Add another subject of your stage.' : 'Choose what you want to study in your stage.');
    if (!todo.length) { m.append(el('section', { class: 'card done' }, el('h2', {}, `✓ You have every subject of Stage ${lv}`), el('a', { class: 'btn primary small', href: '#home' }, 'Go to my dashboard'))); return; }
    // one screen per step: ① plan → ② subjects → ③ payment method → ④ payment; the step is in the address (#plans-2 …) so Back works
    const W = UI.wiz = UI.wiz || { keys: null, pay: null };
    if (UI.vqrKeys) { W.keys = UI.vqrKeys.filter(k => todo.includes(k)); W.pay = 'vn'; UI.vqrKeys = null; if (W.keys.length) { location.replace('#plans-4'); return; } }   // straight from sign-up: pay for what was just chosen
    if (W.keys && !W.keys.every(k => todo.includes(k))) W.keys = null;
    const TESTPAY = !CARD && !NOPAY;   // test server without a card checkout: "card" is the test checkout
    const intlOk = () => TESTPAY || CARD;
    let step = UI.wizStep || 1; if (step > 1 && !W.keys) step = 2; if (step > 3 && !(W.pay === 'vn' ? BANK() : W.pay === 'intl' && intlOk())) step = 3;
    if (step !== (UI.wizStep || 1)) { location.replace('#plans-' + step); return; }
    const to = n => { location.hash = 'plans-' + n; };
    const bar = el('ol', { class: 'wizbar', id: 'planSteps' }, ...['Plan', 'Subjects', 'Payment method', 'Payment'].map((t, n) => el('li', { class: n + 1 === step ? 'on' : n + 1 < step ? 'done' : '' }, el('span', {}, n + 1 < step ? '✓' : String(n + 1)), el('b', {}, t))));
    const nav = (canNext, next) => el('div', { class: 'wiznav' }, step > 1 ? el('button', { class: 'btn ghost', type: 'button', id: 'wizBack', onclick: () => to(step - 1) }, '← Back') : el('span'),
      next ? el('button', { class: 'btn primary', type: 'button', id: 'wizNext', disabled: !canNext, onclick: next }, 'Next →') : null);
    const sec = el('section', { class: 'card narrow wiz', id: 'plans' }, bar); m.append(sec);
    const pickCard = (cls, data, on, ic, title, price, note, off) => el('button', { type: 'button', class: `wizcard ${cls}` + (on ? ' on' : '') + (off ? ' off' : ''), ...data, 'aria-pressed': String(!!on), disabled: !!off },
      artIcon(ic, 44), el('span', { class: 'wctext' }, el('b', {}, title), note ? el('small', {}, note) : null), price ? el('span', { class: 'wcprice' }, price) : null);
    if (step === 1) {
      sec.append(el('h2', {}, 'Choose your plan'), first ? field('Your Stage', el('select', { id: 'wizStage', onchange: ev => { W.lv = Number(ev.target.value); W.keys = W.keys && W.keys.map(k => k - lv + W.lv); render(); } },
        ...[1, 2, 3, 4, 5, 6, 7, 8, 9].filter(n => !Core.stageLocked(n)).map(n => el('option', { value: n, selected: n === lv }, `Cambridge Stage ${n}`)))) : '', termPicker(Math.max(1, (W.keys || []).length), () => render()), nav(true, () => to(2)));
    } else if (step === 2) {
      const opts = (todo.length >= 2 ? [[todo, 'trophy', `Whole Stage ${lv}`, todo.map(SUBJ_NAME).join(', ')]] : [])
        .concat(todo.map(k => [[k], k >= 20 ? 'speech' : k >= 10 ? 'calculator' : 'microscope', `${SUBJ_NAME(k)} · Stage ${lv}`, '']));
      // one subject, two (tap each) or the whole stage; the whole stage card is on when every subject is picked
      const all = todo.length >= 2 && W.keys && W.keys.length === todo.length, has = k => !!(W.keys && W.keys.includes(k));
      const tap = keys => { if (keys.length > 1) W.keys = all ? null : todo.slice(); else { const k = keys[0], cur = (W.keys || []).filter(x => x !== k); W.keys = has(k) ? cur : todo.filter(x => cur.includes(x) || x === k); }
        if (W.keys && !W.keys.length) W.keys = null; render(); };
      const n = W.keys ? W.keys.length : 0;
      sec.append(el('h2', {}, 'Choose your subjects'), el('p', { class: 'muted' }, el('b', {}, TERM_NAME[TERM()]), ' ', el('span', {}, '– one payment, no automatic renewal.')),
        el('p', { class: 'muted' }, 'Tap one subject, two subjects, or the whole stage.'),
        el('div', { class: 'wizgrid' }, ...opts.map(([keys, ic, t, note]) => pickCard('wizsub', { 'data-pick': keys.join(' '), onclick: () => tap(keys) }, keys.length > 1 ? all : has(keys[0]), ic, t,
          planPrice(keys.length > 1 ? keys.length : 1, TERM()) + (BANK() ? ' + VAT' : ''), note))),
        n ? el('div', { class: 'ordrow wiztotal', id: 'wizTotal' }, el('span', {}, el('b', {}, n === todo.length && n > 1 ? `Whole Stage ${lv}` : W.keys.map(SUBJ_NAME).join(' + '))), el('b', {}, planPrice(n, TERM()) + (BANK() ? ' + VAT' : ''))) : '',   // native append writes null as text
        nav(!!W.keys, () => to(3)));
    } else if (step === 3) {
      const usd = TERM() === '12m' ? money(Math.round(priceNum(priceFor(W.keys.length)) * termMul('12m')), PRICE) : priceFor(W.keys.length);
      sec.append(el('h2', {}, 'How would you like to pay?'),
        el('div', { class: 'wizgrid' },
          pickCard('wizpay', { 'data-pay': 'vn', onclick: () => { W.pay = 'vn'; render(); } }, W.pay === 'vn', 'museum', 'Vietnamese bank transfer', BANK() ? vnd(vndTerm(W.keys.length, TERM())) + ' + VAT' : '', 'VND · scan the VietQR code · your course opens by itself', !BANK()),
          pickCard('wizpay', { 'data-pay': 'intl', onclick: () => { W.pay = 'intl'; render(); } }, W.pay === 'intl', 'card', TESTPAY ? 'Card (test)' : 'International card', intlOk() ? usd : 'Coming soon',
            TESTPAY ? 'Test server – no money is taken' : CARD ? 'USD · Visa, Mastercard and more · your course opens by itself' : 'USD · Visa, Mastercard – opening soon', !intlOk())),
        nav((W.pay === 'vn' && BANK()) || (W.pay === 'intl' && intlOk()), () => to(4)));
    } else if (W.pay === 'vn') {
      sec.append(nav(false, null)); m.append(vietqrCard(W.keys, TERM()));
    } else {
      const price = TERM() === '12m' ? money(Math.round(priceNum(priceFor(W.keys.length)) * termMul('12m')), PRICE) : priceFor(W.keys.length);
      const btn = el('button', { class: 'btn gold big', type: 'button', id: 'wizPay', onclick: async () => { e.textContent = ''; btn.disabled = true; btn.classList.add('busy');
        try { await Core.buy(W.keys, `${price} · ${TERM_NAME[TERM()]}`, TERM()); await Core.ensureOwnStage(); C = Core.C; st = Core.cur(); UI.wiz = null; confetti(); toast(`You are enrolled in Stage ${lv}.`); go('home'); }
        catch (x) { btn.disabled = false; btn.classList.remove('busy'); e.textContent = buyErr(x); } } }, TESTPAY ? `Pay ${price} (test)` : `Pay ${price}`);
      sec.append(el('h2', {}, 'Payment'), planSummary(W.keys, TERM()), CARD ? el('p', { class: 'muted', id: 'cardNote' }, 'You pay on the secure page of Dodo Payments, then come back here. Your course opens as soon as the payment goes through.') :'', TESTPAY ? el('div', { class: 'banner info' }, el('b', {}, 'Test checkout. '), 'No money is taken on the test server.') :'', e, btn, nav(false, null));
    }
  }
  // VietQR bank transfer: the QR carries the amount and a transfer note naming the learner and courses; "I have paid" files a billing report, and an admin enrols the learner (Admin › Learners)
  // PAYOS: the same transfer, but on payOS's page and into the company's account; the VietQR card with its own account is then not shown anywhere
  const VQR = (window.ATOMIC_CONFIG || {}).vietqr || {}, PAYOS = !!(window.ATOMIC_CONFIG || {}).payos;
  const vnd = n => n.toLocaleString('vi-VN') + 'đ';
  const vndFor = n => (n >= 3 ? VQR.bundle : n * VQR.course);   // shortcut: 2 subjects = 2 × one subject (no pair discount), add VND_PAIR if a pair price is wanted
  // ---- plans from 1 Jan 2027: 6 months (Basic) or 1 year = two half-years less 30%, plus Tutor Camday chat and speaking with the Tutor ----
  const OFF12 = Number.isFinite(VQR.off12) ? VQR.off12 : 30;
  const TERM = () => (UI.term === '12m' ? '12m' : '6m');
  const termMul = t => (t === '12m' ? 2 * (100 - OFF12) / 100 : 1);
  const vndTerm = (n, t) => Math.round(vndFor(n) * termMul(t) / 1000) * 1000;
  const BANK = () => PAYOS || !!(VQR.bank && VQR.account);
  const planPrice = (n, t) => (n <= 0 ? '–' : BANK() ? vnd(vndTerm(n, t)) : t === '12m' ? money(Math.round(priceNum(priceFor(n)) * termMul(t)), PRICE) : priceFor(n));
  const TERM_NAME = { '6m': '6 months · Basic', '12m': '1 year · with Tutor' };
  const planEnd = t => { const d = new Date(); d.setMonth(d.getMonth() + (t === '12m' ? 12 : 6)); return d; };
  const bold = t => el('span', { dir: 'auto', html: lpMd(TR(t)) });   // **important words** in bold
  const artIcon = (n, z) => window.Art && Art.has(n) ? el('span', { class: 'planart', 'aria-hidden': 'true', html: Art.svg(n, z) }) : null;
  const IN_PLAN = ['**Lesson videos** for every unit that stop to ask questions', '**“Read the lesson” notes** and a printable **lesson book (PDF)** for every unit',
    '**Practice** for every topic with instant feedback, hints and * Advanced questions', '**Unit experiments** (Science) with a worksheet to print', '**Unit Tests** marked by Camday, and end-of-stage / **Checkpoint-style papers**',
    'Games, daily streak, **progress report** and a **certificate**'];
  const IN_YEAR = ['**Tutor Camday**: ask the AI tutor about any lesson – it gives hints first, never just the answer', '**Speaking with the Tutor**: a real conversation about each lesson, with feedback', `**${OFF12}% off** compared with two 6-month plans`];
  // the two plans side by side; onPick(term) after a choice. n = number of subjects priced (1 when nothing is chosen yet)
  function termPicker(n, onPick) {
    const box = el('div', { class: 'termpick', role: 'radiogroup', 'aria-label': 'Plan length', id: 'termPick' });
    const card = (t, tag, pts) => el('button', { type: 'button', class: 'termcard' + (TERM() === t ? ' on' : ''), role: 'radio', 'aria-checked': String(TERM() === t), 'data-term': t,
        onclick: () => { UI.term = t; onPick(t); } },
      tag ? el('span', { class: 'tag adv' }, tag) : null, el('b', { class: 'termname' }, TERM_NAME[t]), el('span', { class: 'termprice' }, planPrice(Math.max(1, n), t), el('small', {}, BANK() ? ' + VAT' : '')),
      el('ul', {}, ...pts.map(x => el('li', {}, bold(x)))));
    box.append(card('6m', '', ['Everything in the course for **6 months**', 'No Tutor chat, no speaking with the Tutor']),
      card('12m', `Save ${OFF12}%`, ['Everything in the course for **12 months**', '**Tutor Camday** chat', '**Speaking** with the Tutor']));
    return box;
  }
  // everything a family gets, listed before they pay
  const planSummary = (keys, t) => el('div', { class: 'plansum', id: 'planSum' },
    PAYOS ? null : el('p', { class: 'paylead' }, 'The ', el('b', { id: 'sumTerm' }, TERM_NAME[t]), ' plan for ', el('b', {}, keys.map(k => `${SUBJ_NAME(k)} Stage ${Core.levelOf(k)}`).join(', ')),
      ' – open until ', el('b', { id: 'sumEnd' }, planEnd(t).toLocaleDateString('vi-VN')), '. One payment, no automatic renewal.'),
    el('small', { class: 'eyebrow' }, 'INCLUDED'), el('ul', { class: 'sumlist' }, ...IN_PLAN.map(x => el('li', {}, bold(x))),
      ...IN_YEAR.slice(0, 2).map(x => el('li', { class: t === '12m' ? 'yr' : 'no' }, bold(x + (t === '12m' ? '' : ' – not in this plan (1-year plan only)'))))));
  const noPayNote = () => el('div', { class: 'banner info', id: 'noPay' }, BANK() ? 'Thanh toán bằng chuyển khoản ngân hàng bên dưới. / Pay by bank transfer below.'
    : el('span', {}, 'Online payment opens soon. To enrol now, write to ', el('a', { href: 'mailto:' + ((window.ATOMIC_CONFIG || {}).supportEmail || '') }, (window.ATOMIC_CONFIG || {}).supportEmail || 'us'), '.'));
  function vietqrCard(keys, t = TERM()) {
    if (!BANK() || isGuest() || !keys.length) return el('div', {});
    const base = vndTerm(keys.length, t), vat = Number.isFinite(VQR.vat) ? VQR.vat : 10, tax = Math.round(base * vat / 100), amount = base + tax, note = `CAMDAY ${String(st.id).replace(/-/g, '').slice(0, 8).toUpperCase()} ${keys.join(' ')}${t === '12m' ? ' 12M' : ''}`, ok = el('p', { class: 'muted', role: 'status' }), e = errBox();
    const sum = [el('div', { class: 'paytotal' }, el('small', {}, 'Tổng cộng'), el('b', { id: 'vqrTotal' }, vnd(amount))),
      el('p', { class: 'paysub' }, `Học phí ${t === '12m' ? '1 năm (đã giảm ' + OFF12 + '%)' : '6 tháng'} `, el('b', { id: 'vqrBase' }, vnd(base)), ...(tax ? [` + VAT ${vat}% `, el('b', { id: 'vqrTax' }, vnd(tax))] : []))];
    if (PAYOS) {
      const O = Family.orderBox({ keys, term: t, base, vat: tax, vatPct: vat, back: () => { UI.wiz = Object.assign(UI.wiz || {}, { keys }); location.hash = 'plans-1'; },
        offer: [t === '12m' && OFF12 ? `gói 1 năm: giảm ${OFF12}% so với hai gói 6 tháng` : '', keys.length >= 3 && vndFor(3) < 3 * vndFor(1) ? 'giá trọn bộ ba môn' : ''].filter(Boolean).join('; ') });
      const pay = el('button', { class: 'btn gold big', type: 'button', id: 'payosPay', onclick: async () => { e.textContent = ''; if (!O.ok()) { e.textContent = 'Hãy đọc đơn hàng và tích ô đồng ý trước khi thanh toán.'; O.box.focus(); return; } pay.disabled = true; pay.classList.add('busy');
        try { await Core.buy(keys, vnd(amount), t, 'payos', O.order); } catch (x) { pay.disabled = false; pay.classList.remove('busy'); e.textContent = buyErr(x); } } }, `Thanh toán ${vnd(amount)}`);
      return el('section', { class: 'card paycard', id: 'payos' }, el('h2', {}, 'Thanh toán chuyển khoản'), el('div', { class: 'payinfo' }, O.node, planSummary(keys, t)),
        el('div', { class: 'paybox' }, ...sum, el('p', { class: 'paysub' }, 'Bấm nút bên dưới để mở trang thanh toán payOS, rồi quét mã VietQR bằng ứng dụng ngân hàng – số tiền đã điền sẵn. Người nhận: ',
            el('b', {}, ((window.ATOMIC_CONFIG.company || {}).name || 'Camday').split(' (')[0]), '.'),
          el('p', { class: 'paysub' }, 'Khoá học ', el('b', {}, 'tự mở khi tiền về'), ' (thường 1–2 phút), rồi bạn được đưa về Camday. Quá 30 phút chưa mở, hãy gọi 0333 373 106.'), e, pay));
    }
    const src = `https://img.vietqr.io/image/${encodeURIComponent(VQR.bank)}-${encodeURIComponent(VQR.account)}-compact2.png?amount=${amount}&addInfo=${encodeURIComponent(note)}&accountName=${encodeURIComponent(VQR.name || '')}`;
    // after "Tôi đã chuyển khoản": waiting, then after MISS_MS without the course opening, what to check (the watcher below keeps looking)
    const stateBox = el('div', { id: 'payState' }), MISS_MS = () => window.__payMissMs || 180000, sup = (window.ATOMIC_CONFIG || {}).supportEmail || 'support@camday.academy';
    const showWait = since => { stateBox.replaceChildren(el('div', { class: 'paystate wait', id: 'payWaiting', role: 'status' },
        el('div', { class: 'psic' }, artIcon('hourglass', 52)),
        el('div', { class: 'psbody' }, el('b', { class: 'pstitle' }, 'Đang chờ tiền về'), el('p', {}, 'Thường mất 1–2 phút. Giữ trang này mở – khoá học sẽ tự mở và Camday đưa bạn vào học.'),
          el('div', { class: 'psdots', 'aria-hidden': 'true' }, el('i'), el('i'), el('i')))));
      clearTimeout(card._miss); card._miss = setTimeout(showMissing, Math.max(0, MISS_MS() - (Date.now() - since))); };
    const showMissing = () => { if (!card.isConnected) return;
      const row = (ic, h, v) => el('li', {}, el('span', { class: 'psrowic' }, artIcon(ic, 30)), el('span', {}, el('small', {}, h), el('b', {}, v)));
      stateBox.replaceChildren(el('div', { class: 'paystate miss', id: 'payMissing', role: 'alert' },
        el('div', { class: 'pshead' }, el('div', { class: 'psic' }, artIcon('warning', 44)), el('div', {}, el('b', { class: 'pstitle' }, 'Camday chưa nhận được thanh toán của bạn'),
          el('p', {}, 'Mở ứng dụng ngân hàng và kiểm tra ba điều này:'))),
        el('ul', { class: 'pschecks' }, row('museum', 'Tài khoản nhận', `${VQR.bank} ${VQR.account}${VQR.name ? ' · ' + VQR.name : ''}`), row('coin', 'Số tiền', vnd(amount)), row('receipt', 'Nội dung chuyển khoản', note)),
        el('p', { class: 'psnote' }, 'Chuyển liên ngân hàng đôi khi chậm vài phút – Camday vẫn tiếp tục kiểm tra. Đã chuyển đúng mà khoá học chưa mở? Gửi cho chúng tôi ảnh biên lai.'),
        el('div', { class: 'psbtns' }, el('button', { class: 'btn primary', type: 'button', id: 'payRecheck', onclick: () => showWait(Date.now()) }, artIcon('hourglass', 22), 'Kiểm tra lại'),
          el('a', { class: 'btn ghost', href: `mailto:${sup}?subject=${encodeURIComponent('Thanh toán ' + note)}` }, artIcon('envelope', 22), 'Liên hệ hỗ trợ')))); };
    const card = el('section', { class: 'card paycard', id: 'vietqr' }, el('h2', {}, 'Thanh toán chuyển khoản'),
      el('div', { class: 'payinfo' }, planSummary(keys, t)),
      el('div', { class: 'paybox' }, ...sum,
      el('img', { src, alt: `Mã VietQR chuyển ${vnd(amount)} đến ${VQR.name || VQR.account}, nội dung ${note}`, width: 260 }),
      el('p', { class: 'paysub' }, 'Quét mã bằng ứng dụng ngân hàng – số tiền và nội dung đã điền sẵn. Hoặc chuyển đến ', el('b', {}, `${VQR.bank} ${VQR.account}`), VQR.name ? ' (' : '', VQR.name ? el('b', {}, VQR.name) : '', VQR.name ? ')' : '',
        ' với nội dung ', el('b', { id: 'vqrNote' }, note), '.'),
      el('p', { class: 'paysub' }, 'Khoá học ', el('b', {}, 'tự mở khi tiền về'), ' (thường 1–2 phút) – giữ trang này mở, Camday sẽ đưa bạn vào khoá học.'), e,
      stateBox, el('button', { class: 'btn primary', type: 'button', id: 'vqrPaid', onclick: async ev => { const b = ev.currentTarget; b.disabled = true; e.textContent = '';
        // SePay may have opened the course already: greet instead of filing a report nobody needs to check
        const now = before && await Backend.enrolments(st.id).catch(() => null); if (now && paidNow(before, now)) return welcomePaid(keys, t, now);
        try { await Backend.report({ learnerId: st.id, kind: 'billing', message: `VietQR: ${note} · ${vnd(amount)} · ${tax ? `gồm VAT ${vat}% ${vnd(tax)} · ` : ''}${keys.map(k => Core.stageName(k)).join(', ')} · ${t === '12m' ? 'gói 1 năm (có Tutor)' : 'gói 6 tháng'} · ${st.name}` }); showWait(Date.now()); }
        catch (x) { b.disabled = false; e.textContent = errText(x); } } }, 'Tôi đã chuyển khoản'), ok));
    // SePay confirms the transfer on the server: watch this learner's courses while the card is on screen, then celebrate and open the course
    const sig = rows => keys.map(k => { const r = (rows || []).find(x => String(x.stage) === String(k)); return r ? `${r.status}|${r.expires_at || ''}` : '-'; });
    const paidNow = (before, rows) => { const now = sig(rows); return keys.every((k, i) => now[i] !== before[i] && now[i].startsWith('active')); };
    let before = null;
    (async () => { const lid = st.id;
      for (let i = 0; i < 360 && (i === 0 || card.isConnected) && st && st.id === lid; i++) {   // 5 s × 360 = 30 min
        const rows = await Backend.enrolments(lid).catch(() => null);
        if (rows) { if (!before) before = sig(rows); else if (paidNow(before, rows)) return welcomePaid(keys, t, rows); }
        await new Promise(r => setTimeout(r, 5000)); } })();
    // already reported and waiting for the admin: say so instead of asking again
    Backend.reports().then(rs => { const r = (rs || []).find(x => x.kind === 'billing' && x.status === 'open' && String(x.message || '').includes(note)); if (!r) return;
      const b = card.querySelector('#vqrPaid'); if (b) b.disabled = true; ok.textContent = `Đã báo chuyển khoản lúc ${new Date(r.created_at).toLocaleString('vi-VN')}. Camday đang kiểm tra và sẽ mở khoá học.`; showWait(Date.parse(r.created_at) || Date.now()); }).catch(() => { });
    return card;
  }
  // shown once the payment has opened the courses (bank transfer or card); English, translated like the rest of the app
  async function welcomePaid(keys, t, rows) {
    await Core.refreshEnrolments().catch(() => { }); confetti();
    const name = k => (k >= 20 ? 'English (ESL)' : k >= 10 ? 'Mathematics' : 'Science') + ' · Stage ' + Core.levelOf(k), subjArt = k => (k >= 20 ? 'speech' : k >= 10 ? 'calculator' : 'microscope');
    const r = (rows || []).find(x => String(x.stage) === String(keys[0])), end = r && r.expires_at ? new Date(r.expires_at) : planEnd(t);
    const step = (n, ic, h, p) => el('li', {}, el('span', { class: 'wbnum' }, String(n)), el('span', { class: 'wbic' }, artIcon(ic, 30)), el('span', {}, el('b', {}, h), el('small', {}, p)));
    const fact = (ic, h, v) => el('div', { class: 'wbfact' }, artIcon(ic, 26), el('span', {}, el('small', {}, h), el('b', {}, v)));
    modal(`Congratulations, ${st.name}!`, el('div', { id: 'paidWelcome' },
      el('div', { class: 'wbhero' }, el('div', { class: 'wbglow' }, artIcon('celebrate', 120)), el('span', { class: 'wbbadge' }, artIcon('unlock', 22), keys.length > 1 ? 'Courses unlocked' : 'Course unlocked')),
      el('p', { class: 'wbkick' }, 'Your payment has been received. Welcome to the class!'),
      el('div', { class: 'wbcourses' }, ...keys.map(k => el('span', { class: 'wbchip' }, artIcon(subjArt(k), 24), name(k)))),
      el('div', { class: 'wbfacts' }, fact(t === '12m' ? 'robot' : 'books', 'Plan', t === '12m' ? '1 year · with Camday Bot AI help' : '6 months'), fact('calendar', 'Valid until', end.toLocaleDateString(LANG === 'en' ? 'en-GB' : LANG, { day: 'numeric', month: 'short', year: 'numeric' }))),
      el('p', { class: 'wbsub' }, 'How to start'),
      el('ol', { class: 'wbsteps' }, step(1, 'play', 'Watch the first video lesson', 'The video stops now and then to ask you a question.'), step(2, 'pencil', 'Practise topic by topic', 'Hints when you are stuck, * Challenge questions when you are ready.'),
        step(3, 'check', 'Take the Unit Test', 'Score 70% and you are ready for the next unit.')),
      el('p', { class: 'wbmail' }, artIcon('envelope', 20), 'A confirmation e-mail has been sent to you.')),
      [{ t: 'Later', cls: 'ghost' }, { t: 'Go to the course →', cls: 'primary', on: () => { go('stage-' + keys[0]); } }]);
    const box = document.querySelector('#paidWelcome'); if (box) { const m = box.closest('.modal'); m.classList.add('welcomebox'); m.insertBefore(box.querySelector('.wbhero'), m.querySelector('h3')); }
  }
  async function viewCheckout(g) {
    const m = $main(); if (Core.orgStudent()) { m.append(el('section', { class: 'card narrow', id: 'orgManaged' }, el('h1', {}, 'Your school manages your course'), el('p', {}, 'Your courses are given by your school. Ask your teacher if a course is missing.'), el('a', { class: 'btn primary', href: '#home' }, 'Back to my course'))); return; }
    if (Core.stageLocked(g)) return go('stage-' + g);
    if (Core.enrolled(g)) return go('stage-' + g);
    if (!isGuest() && !(await Core.canBuy(g))) { pageHero('ENROL', `Cambridge ${Core.stageName(g)} course`, ''); m.append(await buyOrLockCard(g)); return; }
    pageHero('ENROL', `Cambridge ${Core.stageName(g)} course`, 'Each stage is a separate course with its own Unit Tests, end-of-year exams and certificate.');
    m.append(crumbs(el('a', { href: '#stage-' + g }, `Cambridge ${Core.stageName(g)}`), 'Checkout'));
    if (isGuest()) { m.append(guestWall('Create a free account first')); return; }
    const msg = errBox();
    const cp = planPrice(1, TERM());
    m.append(el('section', { class: 'card narrow', id: 'checkout' }, el('h2', {}, 'Order summary'), termPicker(1, () => render()),
      el('p', { class: 'paylead' }, el('b', {}, `Cambridge ${Core.stageName(g)}`), ' for ', el('b', {}, st.name), ' – ', el('b', { id: 'coPrice' }, cp), BANK() ? ' + VAT' : '', '.'),
      BANK() ? null : planSummary([g], TERM()),
      el('p', { class: 'muted' }, 'One payment for 6 months or 1 year – no automatic renewal.'),
      CARD ? el('div', {}) : NOPAY ? noPayNote() : el('div', { class: 'banner info' }, el('b', {}, 'Test checkout. '), 'This is the test server: pressing Pay enrols you straight away and no money is taken.'),
      msg, NOPAY ? null : el('button', { class: 'btn gold big', type: 'button', id: 'payBtn', onclick: async ev => { const pb = ev.currentTarget; pb.disabled = true; pb.classList.add('busy'); msg.textContent = '';
        try { await Core.buy([g], `${cp} · ${TERM_NAME[TERM()]}`, TERM()); pb.classList.remove('busy'); confetti(); toast(`You are enrolled in Cambridge ${Core.stageName(g)}.`); go('stage-' + g); } catch (x) { pb.disabled = false; pb.classList.remove('busy'); msg.textContent = buyErr(x); } } }, CARD ? `Pay ${cp}` : `Pay ${cp} (test)`)), vietqrCard([g]));
  }

  /* ---------- question bank ---------- */
  // the Question Bank and revise-by-topic need an account and this stage's course
  function bankLocked(m) {
    if (isGuest()) { m.append(el('section', { class: 'card lockcard', id: 'guestWall' }, el('h2', {}, '🔒 Log in to see the Question Bank'), el('p', {}, 'The Question Bank opens with an account and a plan for the course.'),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn gold', href: '#signin' }, 'Log in'), el('a', { class: 'btn ghost', href: '#signup' }, 'Create an account')))); return true; }
    if (Core.enrolled(Core.STAGE) || Core.S.tester) return false;
    buyOrLockCard(Core.STAGE).then(c => m.append(c)); return true;
  }
  function viewBank() {
    const m = $main(); if (bankLocked(m)) return;
    const DEF = { sec: 'all', tier: 'all', diff: 'all', type: 'all', status: 'all', obj: 'all' };
    UI.bank = Object.assign({}, DEF, { q: '', sort: 'id', n: 40, sel: {} }, UI.bank || {}); const F = UI.bank;
    if (F.unit !== Core.UNIT) { F.sel = {}; F.n = 40; F.unit = Core.UNIT; if (F.sec !== 'all' && !C.sections.some(s => s.id === F.sec)) F.sec = 'all'; }
    pageHero(`CAMBRIDGE ${Core.stageName(Core.STAGE).toUpperCase()} · ALL ${Core.unitCount()} UNITS`, 'Question Bank', `Every practice question of Cambridge ${Core.stageName(Core.STAGE)}, unit by unit. Choose a unit, then narrow the list with the filters. Tick questions to practice exactly the ones you want.`);
    const doneIn = n => Object.values((Core.S.states[Core.unitId(n)] || {}).items || {}).filter(x => x && x.done).length;
    const strip = el('div', { class: 'bankunits' });
    const nudge = d => strip.scrollBy({ left: d * Math.max(220, strip.clientWidth * 0.8), behavior: 'smooth' });
    m.append(el('section', { class: 'card bkpick', id: 'bankUnits' }, el('div', { class: 'bkhead' }, el('b', { class: 'lex' }, 'Choose a unit'), el('span', { class: 'muted' }, `${Core.INDEX.units.filter(u => u.ready).length} units`), el('span', { class: 'grow' }),
      el('button', { type: 'button', class: 'bkarrow', 'aria-label': 'Earlier units', onclick: () => nudge(-1) }, '‹'), el('button', { type: 'button', class: 'bkarrow', 'aria-label': 'Later units', onclick: () => nudge(1) }, '›')), strip));
    strip.append(...Core.INDEX.units.filter(u => u.ready).map(u => { const d = Math.min(doneIn(u.n), u.qs || 0), pct = u.qs ? Math.round(d / u.qs * 100) : 0;
        const b = el('button', { type: 'button', class: 'bunit' + (u.n === Core.UNO ? ' on' : ''), 'aria-pressed': String(u.n === Core.UNO), 'data-unit': u.n, onclick: () => { if (u.n === Core.UNO) return; F.sec = 'all'; F.obj = 'all'; b.classList.add('busy'); Loading.busy(b, Core.switchUnit(u.n)).then(() => render()); } },
          unitIcon(u.n), el('span', {}, el('b', {}, `Unit ${u.n}`), el('br'), el('small', {}, u.t)), el('span', { class: 'bpct' }, el('span', { class: 'pbar' }, el('i', { style: `width:${pct}%` })), el('small', {}, `${d}/${u.qs}`)));
        return b; }));
    requestAnimationFrame(() => { const on = strip.querySelector('.bunit.on'); if (on) strip.scrollLeft = Math.max(0, on.offsetLeft - strip.offsetLeft - 12); });
    const s0 = C.sections[0];
    const sumBox = el('section', { class: 'card qbsum', id: 'bankSummary' }); m.append(sumBox);

    // ---- what each filter means ----
    st.marks = st.marks || {};
    // four-level courses (Maths and Science 7–9): the bank is exactly the 38 Practice questions of each lesson, filtered by level;
    // the old sets (Core / Practice / Advanced / Extreme) and the old difficulty labels belong to the other courses only
    const four = FOUR(), LVL = {};
    if (four) { if (!['all', ...PracticeLevels.LEVELS].includes(F.tier)) F.tier = 'all'; F.diff = 'all'; }
    const ALL = four ? C.sections.flatMap(s => PracticeLevels.practiceList(s).map(x => { LVL[x.q.id] = x.lvl; return x.q; })) : allQs();
    const SEC = {}, TIER = {}; C.sections.forEach(s => { s.req.forEach(q => { SEC[q.id] = s.id; TIER[q.id] = 'req'; }); s.prac.forEach(q => { SEC[q.id] = s.id; TIER[q.id] = q.adv ? 'adv' : 'prac'; }); s.adv.forEach(q => { SEC[q.id] = s.id; TIER[q.id] = 'adv'; }); (s.more || []).forEach(q => { SEC[q.id] = s.id; TIER[q.id] = 'prac'; }); (s.ext || []).forEach(q => { SEC[q.id] = s.id; TIER[q.id] = 'ext'; }); });
    const isFig = q => ['label', 'scale', 'graph', 'table', 'grid', 'sim'].includes(q.type) || !!q.fig;
    const TYPE = { fig: isFig, calc: q => ['num', 'scale', 'table', 'expr'].includes(q.type), explain: q => q.type === 'explain' || q.type === 'para', mcq: q => ['mcq', 'multi'].includes(q.type), other: q => !['mcq', 'multi', 'num', 'scale', 'table', 'expr', 'explain', 'para'].includes(q.type) && !isFig(q) };
    const STATUS = { todo: q => !(st.items[q.id] || {}).done, done: q => !!(st.items[q.id] || {}).done, wrong: q => !!(st.items[q.id] || {}).everWrong, first: q => { const r = st.items[q.id] || {}; return !!(r.done && r.ok && r.tries === 1); }, mark: q => !!st.marks[q.id] };
    const objs = Array.from(new Set(ALL.map(q => q.obj).filter(Boolean))).sort((x, y) => x.localeCompare(y, 'en', { numeric: true }));
    const DIMS = [
      { k: 'sec', label: 'Section', opts: [['all', 'All sections']].concat(C.sections.map(s => [s.id, `${s.id} ${s.title}`])), test: (q, v) => SEC[q.id] === v },
      four ? { k: 'tier', label: 'Level', opts: [['all', 'All levels']].concat(PracticeLevels.LEVELS.map(l => [l, PracticeLevels.NAME[l]])), test: (q, v) => LVL[q.id] === v }
        : { k: 'tier', label: 'Set', opts: [['all', 'All sets'], ['req', 'Core'], ['prac', 'Practice'], ['adv', '* Advanced'], ['ext', 'Extreme']], test: (q, v) => TIER[q.id] === v },
      four ? null : { k: 'diff', label: 'Difficulty', opts: [['all', 'Any difficulty'], ['M', 'Medium'], ['H', 'Hard'], ['VH', 'Very hard']], test: (q, v) => q.diff === v },
      { k: 'type', label: 'Question type', opts: [['all', 'Any type'], ['mcq', 'Multiple choice'], ['calc', 'Calculations'], ['fig', 'Diagrams & data'], ['explain', 'Written'], ['other', 'Other (match, order…)']], test: (q, v) => TYPE[v](q) },
      { k: 'status', label: 'My progress', opts: [['all', 'Everything'], ['todo', 'Not done yet'], ['done', 'Done'], ['wrong', 'Got wrong before'], ['first', 'Right first try'], ['mark', '★ Bookmarked']], test: (q, v) => STATUS[v](q) },
      { k: 'obj', label: 'Learning objective', opts: [['all', 'All objectives']].concat(objs.map(o => [o, objT(o)])), test: (q, v) => q.obj === v }].filter(Boolean);
    const text = q => (q.id + ' ' + q.prompt + ' ' + (q.ctx || '') + ' ' + ((q.options || []).map(o => o.t).join(' '))).toLowerCase();
    const TXT = {}; ALL.forEach(q => { TXT[q.id] = text(q); });
    const okExcept = (q, skip) => DIMS.every(d => d.k === skip || F[d.k] === 'all' || d.test(q, F[d.k])) && (!F.q || TXT[q.id].includes(F.q.toLowerCase()));
    const DORD = { M: 1, H: 2, VH: 3 }, LORD = { E: 1, M: 2, H: 3, C: 4 }, rank = q => four ? LORD[LVL[q.id]] || 0 : DORD[q.diff] || 0;
    const SORT = { id: null, easy: (a, b) => rank(a) - rank(b), hard: (a, b) => rank(b) - rank(a), todo: (a, b) => (STATUS.done(a) ? 1 : 0) - (STATUS.done(b) ? 1 : 0), wrong: (a, b) => (STATUS.wrong(b) ? 1 : 0) - (STATUS.wrong(a) ? 1 : 0) };

    // ---- unit summary: how much is done, and one-tap sets ----
    const nDone = ALL.filter(STATUS.done).length, nWrong = ALL.filter(STATUS.wrong).length, nMark = ALL.filter(STATUS.mark).length, pctU = ALL.length ? Math.round(nDone / ALL.length * 100) : 0;
    const quick = (id, n, label, sub, v) => el('button', { type: 'button', class: 'qbquick', id, 'data-v': v, onclick: () => { F.status = F.status === v ? 'all' : v; F.n = 40; update(); } }, el('b', {}, String(n)), el('span', {}, label), el('small', {}, sub));
    sumBox.append(el('div', { class: 'qbsum-l' }, el('span', { class: 'hl' }, `Unit ${Core.UNO}`), el('h2', {}, C.unit.title),
        el('p', {}, `${ALL.length} questions. Practicing here never changes your Core progress or test scores.`),
        el('div', { class: 'qbsum-bar' }, el('div', { class: 'pbar' + (pctU === 100 ? ' ok' : '') }, el('i', { style: `width:${pctU}%` })), el('b', {}, `${nDone} of ${ALL.length} done`))),
      el('div', { class: 'qbquicks' }, quick('qkTodo', ALL.length - nDone, 'Not done yet', 'Start with these', 'todo'), quick('qkWrong', nWrong, 'Got wrong before', 'Worth another try', 'wrong'), quick('qkMark', nMark, 'Bookmarked', 'Saved by you', 'mark')));
    // section and set as tabs (the same filters as the menus below)
    const tabRow = (k, label) => { const d = DIMS.find(x => x.k === k); return el('div', { class: 'qbtabs', 'data-k': k, role: 'group', 'aria-label': label }, el('span', { class: 'qbtabl' }, label),
      ...d.opts.map(([v, tx]) => el('button', { type: 'button', class: 'chip', 'data-v': v, onclick: () => { F[k] = v; F.n = 40; update(); } }, k === 'sec' && v !== 'all' ? v : tx.replace('* ', '')))); };
    const tabs = el('div', { class: 'qbtabwrap', id: 'bankTabs' }, tabRow('sec', 'Topic'), tabRow('tier', four ? 'Level' : 'Set'));

    // ---- the filter panel ----
    const selects = {};
    const grid = el('div', { class: 'qbgrid' }, ...DIMS.map(d => { const id = 'bf-' + d.k;
      const sel = el('select', { id, onchange: () => { F[d.k] = sel.value; F.n = 40; update(); } }); selects[d.k] = sel;
      return el('div', { class: 'qbsel', 'data-k': d.k }, el('label', { for: id }, d.label), sel); }));
    const sIn = el('input', { type: 'search', id: 'bankSearch', placeholder: 'Search words in the question', value: F.q || '', 'aria-label': 'Search the questions', autocomplete: 'off' });
    const sX = el('button', { type: 'button', class: 'qbx', 'aria-label': 'Clear the search', hidden: !F.q, onclick: () => { sIn.value = ''; F.q = ''; sX.hidden = true; update(); sIn.focus(); } }, '×');
    let sT = null; const runSearch = () => { clearTimeout(sT); const v = sIn.value.trim(); sX.hidden = !v; if (v === (F.q || '')) return; F.q = v; F.n = 40; update(); };
    sIn.addEventListener('input', () => { clearTimeout(sT); sT = setTimeout(runSearch, 180); }); sIn.addEventListener('keydown', e => { if (e.key === 'Enter') runSearch(); }); sIn.addEventListener('search', runSearch);
    const search = el('div', { class: 'qbsearch', role: 'search' }, el('span', { html: AtomicIcons.html('search', { size: 18, color: '#575757' }) }), sIn, sX);
    const active = el('div', { class: 'qbactive', 'aria-live': 'polite' });
    const panel = el('section', { class: 'card qbf' + (UI.bankFold ? ' closed' : ''), id: 'bankFilters', 'aria-label': 'Filters' },
      el('div', { class: 'qbf-top' }, el('b', { class: 'lex', style: 'font-size:18px' }, 'Filters'), search,
        el('button', { type: 'button', class: 'btn small ghost qbfold', 'aria-expanded': String(!UI.bankFold), onclick: e => { UI.bankFold = !UI.bankFold; panel.classList.toggle('closed', UI.bankFold); e.currentTarget.setAttribute('aria-expanded', String(!UI.bankFold)); e.currentTarget.textContent = UI.bankFold ? 'Show filters' : 'Hide filters'; } }, UI.bankFold ? 'Show filters' : 'Hide filters')),
      tabs, grid, active);
    m.append(panel);

    // ---- results bar: count, sort, selection, practice ----
    const count = el('span', { class: 'qbcount', id: 'bankCount' });
    const sortSel = el('select', { id: 'bankSort', 'aria-label': 'Sort the questions', onchange: () => { F.sort = sortSel.value; update(); } },
      ...[['id', 'Course order'], ['easy', 'Easiest first'], ['hard', 'Hardest first'], ['todo', 'Not done first'], ['wrong', 'Got wrong first']].map(([v, t]) => el('option', { value: v, selected: F.sort === v }, t)));
    const allBox = el('input', { type: 'checkbox', id: 'bankAll', 'aria-label': 'Tick every question in the list' });
    const pickBtn = el('button', { class: 'btn small navy', type: 'button', id: 'bankPick' });
    const pracBtn = el('button', { class: 'btn primary small shine', type: 'button', id: 'bankPractise' });
    const selIds = () => Object.keys(F.sel).filter(k => F.sel[k]);
    m.append(el('div', { class: 'qbbar' }, count, el('span', { class: 'grow' }),
      el('div', { class: 'qbsel' }, el('label', { for: 'bankSort', style: 'margin:0' }, 'Sort'), sortSel), pickBtn, pracBtn,
      el('a', { class: 'btn small', href: '#topic' }, 'Revise by topic')));
    const tbl = el('div', { class: 'card lbtable qbt', id: 'bankTable' });
    m.append(tbl);

    const dots = d => el('span', { class: 'dd ' + d, title: QE.DIFF[d] || d, 'aria-label': QE.DIFF[d] || d }, ...[1, 2, 3].map(i => el('i', { class: i <= (DORD[d] || 1) ? 'f' : '' })));
    let list = [];
    function row(q) {
      const r = st.items[q.id] || {}, t = TIER[q.id];
      const cb = el('input', { type: 'checkbox', 'aria-label': 'Choose ' + q.id, checked: !!F.sel[q.id] });
      const line = el('div', { class: 'lbrow' + (F.sel[q.id] ? ' picked' : ''), 'data-q': q.id });
      cb.addEventListener('change', () => { F.sel[q.id] = cb.checked; line.classList.toggle('picked', cb.checked); bar(); });
      const mk = el('button', { type: 'button', class: 'chip' + (st.marks[q.id] ? ' on' : ''), 'aria-pressed': String(!!st.marks[q.id]), 'aria-label': 'Bookmark ' + q.id, style: 'min-height:44px;min-width:44px;padding:0 10px', onclick: e => { e.stopPropagation(); st.marks[q.id] = !st.marks[q.id]; Core.persist(); mk.classList.toggle('on'); mk.setAttribute('aria-pressed', String(!!st.marks[q.id])); } },AtomicIcons.ic('star'));
      line.append(el('span', {}, cb), el('span', { class: 'c-id qbnum', title: q.id }, String(ALL.indexOf(q) + 1)),
        el('span', { style: 'min-width:0' }, el('span', { class: 'qbq' }, q.prompt.replace(/^\* Advanced\.\s*/, '')), el('small', { class: 'qbmeta' }, el('span', { class: 'qbm' }, `Topic ${SEC[q.id]}`), el('span', { class: 'qbm' }, QE.TYPE_VI[q.type]), four ? null : el('span', { class: 'qbm' }, dots(q.diff), ` ${QE.DIFF[q.diff] || ''}`))),
        el('span', { class: 'c-set' }, four ? el('span', { class: 'tag ' + ({ E: 'okt', M: 'd-M', H: 'd-H', C: 'adv' })[LVL[q.id]], title: t === 'req' ? 'Required for the lesson' : '' }, PracticeLevels.NAME[LVL[q.id]] + (t === 'req' ? ' ·' : ''))
          : el('span', { class: 'tag ' + (t === 'adv' ? 'adv' : t === 'req' ? 'd-M' : '') }, t === 'req' ? 'Core' : t === 'adv' ? '* Advanced' : t === 'ext' ? 'Extreme' : 'Practice')),
        el('span', { class: 'c-st' }, r.done ? el('span', { class: 'status done' }, r.ok ? (r.tries === 1 ? 'Right 1st try' : 'Correct') : 'Completed') : r.tries ? el('span', { class: 'tag d-VH' }, 'In progress') : el('span', { class: 'status todo' }, 'Not done')),
        el('span', { class: 'qbacts' }, mk, el('button', { type: 'button', class: 'btn small' + (r.done ? '' : ' primary'), style: 'padding:0 14px', onclick: () => startDrill(`Question ${ALL.indexOf(q) + 1}`, [q], 'bank') }, r.done ? 'Redo' : 'Answer')));
      return line;
    }
    function bar() {
      const shown = list.slice(0, F.n), picked = selIds();
      count.textContent = ''; count.append(`${list.length} question${list.length === 1 ? '' : 's'}`, el('small', {}, list.length === ALL.length ? 'all of this unit' : `of ${ALL.length}`));
      pickBtn.textContent = picked.length ? `Practice ticked (${picked.length})` : 'Tick questions to choose'; pickBtn.disabled = !picked.length;
      pickBtn.onclick = () => { const qs = ALL.filter(q => F.sel[q.id]).slice(0, 30); startDrill(`Question Bank · ${qs.length} chosen question${qs.length === 1 ? '' : 's'}`, qs, 'bank'); };
      pracBtn.textContent = ''; pracBtn.append(`Practice ${Math.min(15, list.length)}`, el('span', { class: 'arr' }, '→')); pracBtn.disabled = !list.length;
      pracBtn.onclick = () => startDrill(`Question Bank · ${list.length > 15 ? 'first 15 of ' + list.length : list.length} questions`, list.slice(0, 15), 'bank');
      allBox.checked = shown.length > 0 && shown.every(q => F.sel[q.id]); allBox.indeterminate = !allBox.checked && shown.some(q => F.sel[q.id]);
    }
    allBox.addEventListener('change', () => { list.slice(0, F.n).forEach(q => { F.sel[q.id] = allBox.checked; }); tbl.querySelectorAll('.lbrow[data-q]').forEach(x => { x.classList.toggle('picked', allBox.checked); const c = x.querySelector('input'); if (c) c.checked = allBox.checked; }); bar(); });
    function update() {
      // each option shows how many questions it would leave, given the other filters
      DIMS.forEach(d => { const sel = selects[d.k], base = ALL.filter(q => okExcept(q, d.k)); sel.textContent = '';
        d.opts.forEach(([v, t]) => { const n = v === 'all' ? base.length : base.filter(q => d.test(q, v)).length; sel.append(el('option', { value: v, selected: F[d.k] === v, disabled: !n && F[d.k] !== v && v !== 'all' }, `${t} (${n})`)); });
        sel.value = F[d.k]; sel.closest('.qbsel').classList.toggle('set', F[d.k] !== 'all'); });
      tabs.querySelectorAll('.qbtabs').forEach(g => g.querySelectorAll('.chip').forEach(c => { const onn = F[g.dataset.k] === c.dataset.v; c.classList.toggle('on', onn); c.setAttribute('aria-pressed', String(onn)); }));
      sumBox.querySelectorAll('.qbquick').forEach(b => { const onn = F.status === b.dataset.v; b.classList.toggle('on', onn); b.setAttribute('aria-pressed', String(onn)); });
      active.textContent = '';
      const on = DIMS.filter(d => F[d.k] !== 'all');
      on.forEach(d => { const o = d.opts.find(x => x[0] === F[d.k]); active.append(el('span', { class: 'qbpill' }, `${d.label}: ${o ? o[1] : F[d.k]}`, el('button', { type: 'button', 'aria-label': `Remove the ${d.label} filter`, onclick: () => { F[d.k] = 'all'; F.n = 40; update(); } }, '×'))); });
      if (F.q) active.append(el('span', { class: 'qbpill' }, `Search: “${F.q}”`, el('button', { type: 'button', 'aria-label': 'Clear the search', onclick: () => { F.q = ''; sIn.value = ''; sX.hidden = true; update(); } }, '×')));
      if (on.length || F.q) active.append(el('button', { type: 'button', class: 'qbclear', id: 'bankClear', onclick: () => { Object.assign(F, DEF, { q: '', n: 40 }); sIn.value = ''; sX.hidden = true; update(); } }, 'Clear all'));
      else active.append(el('span', { class: 'qbhint' }, 'Tip: each choice shows how many questions it leaves. Combine filters to find exactly what you need.'));
      list = ALL.filter(q => okExcept(q, null)); if (SORT[F.sort]) list = list.slice().sort(SORT[F.sort]);
      tbl.textContent = '';
      tbl.append(el('div', { class: 'lbrow h' }, el('span', {}, allBox), el('span', { class: 'c-id' }, 'NO.'), el('span', {}, 'QUESTION'), el('span', { class: 'c-set' }, four ? 'LEVEL' : 'SET'), el('span', { class: 'c-st' }, 'STATUS'), el('span', {}, '')));
      list.slice(0, F.n).forEach(q => tbl.append(row(q)));
      if (!list.length) tbl.append(el('div', { class: 'qbempty' }, el('b', { class: 'lex', style: 'font-size:18px' }, 'No questions match these filters'), el('span', { class: 'muted' }, 'Remove a filter or clear them all to see more.'),
        el('button', { type: 'button', class: 'btn small', onclick: () => { Object.assign(F, DEF, { q: '', n: 40 }); sIn.value = ''; sX.hidden = true; update(); } }, 'Clear all filters')));
      if (list.length > F.n) tbl.append(el('div', { class: 'qbmore' }, el('button', { type: 'button', class: 'btn small', id: 'bankMore', onclick: () => { F.n += 40; update(); } }, `Show ${Math.min(40, list.length - F.n)} more (${list.length - F.n} left)`)));
      bar();
    }
    update();
  }

  /* ---------- tester tools (preview only) ---------- */
  function testerTools() {
    if (!Backend.demo) return null;
    const msg = el('span', { class: 'muted', 'aria-live': 'polite' });
    const fill = (sids, opts) => { sids.forEach(sid => { const s = Core.sec(sid), vs = Core.vstate(st, sid); s.stops.forEach(x => vs.stops[x.id] = vs.stops[x.id] && vs.stops[x.id].done ? vs.stops[x.id] : { done: true, ok: true, tries: 1, sim: true }); vs.completed = true; vs.pos = 0;
      s.req.forEach(q => { if (!(st.items[q.id] || {}).done) st.items[q.id] = { done: true, ok: true, tries: 1, score: 1, sim: true }; }); }); Core.persist(); };
    const btn = (t, f, id) => el('button', { class: 'btn small', type: 'button', id, onclick: () => { f(); msg.textContent = 'Done – ' + t + '.'; setTimeout(render, 500); } }, t);
    return el('section', { class: 'card', style: 'border:2px dashed #F3BF69' }, el('span', { class: 'eyebrow' }, 'PREVIEW ONLY'), el('h3', { style: 'margin:2px 0 6px' }, 'Tester tools'),
      el('p', { class: 'muted', style: 'margin:0 0 8px' }, `Jump ahead to try every feature without answering all ${C.sections.reduce((a, s) => a + s.req.length + s.prac.length + s.adv.length, 0)} questions.` + ' Simulated items count as done with full marks and are flagged “sim” in the data.'),
      el('div', { class: 'btnrow' }, ...C.sections.map(s => btn(`Complete ${s.id}`, () => fill([s.id]), 'sim' + R(s.id))),
        btn('Complete all sections → Unit Test', () => { fill(C.sections.map(s => s.id)); }, 'simAll'),
        el('button', { class: 'btn small', type: 'button', id: 'simOthers', onclick: async () => { await Backend.demo.simulateOtherUnits(st.id, 82); await Core.refreshResults(st); msg.textContent = `Done – the other ${Core.unitCount() - 1} units are marked as passed at 82%.`; setTimeout(render, 500); } }, 'Pass the other 13 units (82%)'),
        el('button', { class: 'btn small', type: 'button', id: 'simLessons', onclick: async () => { for (const u of Core.INDEX.units) { const key = Core.unitId(u.n), s0 = key === Core.UNIT ? st : (Core.S.states[key] || {}); s0.video = s0.video || {};
          for (const s of u.sections || []) s0.video[s.id] = Object.assign({ pos: 0, stops: {} }, s0.video[s.id], { completed: true }); if (key !== Core.UNIT) { Core.S.states[key] = s0; await Backend.saveProgress(st.id, key, s0); } }
          Core.persist(); msg.textContent = 'Done – every lesson of this stage is marked as finished.'; setTimeout(render, 500); } }, 'Finish every lesson'),
        el('button', { class: 'btn small', type: 'button', id: 'simFinal', onclick: async () => { Backend.demo.simulateFinal(st.id, 80); await Core.refreshFinal(); msg.textContent = 'Done – an end-of-year exam is marked as passed at 80%.'; setTimeout(render, 500); } }, 'Pass an end-of-year exam (80%)'),
        el('button', { class: 'btn small', type: 'button', id: 'simXp', onclick: async () => { Backend.demo.simulateXp(st.id, 400); await Core.selectLearner(st.id); msg.textContent = 'Done – +4 800 XP (level 10).'; setTimeout(render, 500); } }, 'Add XP to reach level 10'),
        el('button', { class: 'btn small', type: 'button', id: 'simStaff', onclick: () => { Backend.demo.setRole('admin'); msg.textContent = 'This account is now an administrator – open Staff from the account menu.'; } }, 'Make this account staff'),
        el('button', { class: 'btn small ghost', type: 'button', id: 'resetUnit', onclick: () => modal(`Reset Unit ${Core.UNO}?`, `This clears all Unit ${Core.UNO} progress, tests, certificate and ranking score for this learner.`, [{ t: 'Cancel', cls: 'ghost' }, { t: 'Reset', cls: 'primary', on: async () => { await Backend.demo.resetLearner(st.id); await Core.selectLearner(st.id); go('home'); } }]) }, `Reset Unit ${Core.UNO} progress`)), msg);
  }

  /* ---------- router ---------- */

  /* ---------- exam room: shared by Unit Tests (45 min) and end-of-year exams (60 min) ---------- */
  let timer = null;
  const mmss = t => { t = Math.max(0, Math.ceil(t / 1000)); return `${Math.floor(t / 60)}:${String(t % 60).padStart(2, '0')}`; };
  /* ---------- strict exam room: full screen, the site is closed, leaving is recorded; the 3rd time away hands the paper in ---------- */
  const EXAM_MAX_LEAVES = 3;
  const Guard = { on: false, route: '', draft: null, save: null, submit: null, last: 0, exiting: false };
  // a new sitting (first open, or an earlier one whose time ran out unsubmitted): nothing carries over from the old one
  function sitting(draft, c) { if (c.fresh && draft.deadline) { draft.answers = {}; ['leaves', 'leaveLog', 'inRoom', 'plays', 'key'].forEach(k => delete draft[k]); } draft.deadline = c.deadline; }
  // An iPad leaves the full screen by itself (a swipe down, its own warning while the learner types), and every time counted as leaving the exam room: there only another tab or app counts (EXAM-IPAD-01). An iPad says it is a Mac, but a Mac has no touch screen.
  const IPAD = navigator.maxTouchPoints > 1 && /^(Mac|iPad|iPhone)/.test(navigator.platform);
  function fsOn() { const d = document.documentElement; Guard.last = Date.now(); try { if (!IPAD && !document.fullscreenElement && d.requestFullscreen) d.requestFullscreen({ navigationUI: 'hide' }).catch(() => { }); } catch (e) { } }
  function guardOn(route, draft, save) { Guard.on = true; Guard.route = route; Guard.draft = draft; Guard.save = save; document.body.classList.add('exam-mode'); }
  function guardOff() {
    Guard.on = false; Guard.draft = null; Guard.submit = null; document.body.classList.remove('exam-mode'); document.querySelectorAll('.leavewarn').forEach(x => x.remove());
    if (document.fullscreenElement && document.exitFullscreen) { Guard.exiting = true; document.exitFullscreen().catch(() => { }).finally(() => { setTimeout(() => { Guard.exiting = false; }, 300); }); }
  }
  function leaveWarn(d) {
    document.querySelectorAll('.leavewarn').forEach(x => x.remove());
    const left = EXAM_MAX_LEAVES - d.leaves;
    const box = el('div', { class: 'leavewarn', role: 'alertdialog', 'aria-modal': 'true', 'aria-label': 'You left the exam room' }, el('div', { class: 'lwbox' },
      el('span', { class: 'eyebrow', style: 'color:#B42318' }, `WARNING ${d.leaves} OF ${EXAM_MAX_LEAVES - 1}`), el('h2', {}, '⚠ You left the exam room'),
      el('p', {}, `The clock kept running. This has been recorded with your paper. If you leave ${left === 1 ? 'once more' : left + ' more times'}, your paper is handed in automatically.`),
      el('button', { class: 'btn primary big', type: 'button', id: 'backToExam', onclick: () => { fsOn(); box.remove(); } }, 'Return to the exam')));
    document.body.append(box); box.querySelector('button').focus();
  }
  function leave(kind) {
    if (!Guard.on || !Guard.draft || UI.submitting) return; const now = Date.now(); if (now - Guard.last < 2000) return; Guard.last = now;
    const d = Guard.draft; d.leaves = (d.leaves || 0) + 1; (d.leaveLog = d.leaveLog || []).push({ kind, at: new Date().toISOString() }); Guard.save();
    if (d.leaves >= EXAM_MAX_LEAVES) {
      document.querySelectorAll('.leavewarn').forEach(x => x.remove());
      modal('Paper handed in', `You left the exam room ${d.leaves} times, so your paper has been handed in automatically.`, []);
      setTimeout(() => { document.querySelectorAll('.modal-bg').forEach(b => b.remove()); if (Guard.submit) Guard.submit('leaves'); }, 1200); return;
    }
    leaveWarn(d);
  }
  document.addEventListener('visibilitychange', () => { if (document.hidden) leave('tab'); });
  document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement && !Guard.exiting) leave('fullscreen'); });
  window.addEventListener('beforeunload', e => { if (Guard.on) { e.preventDefault(); e.returnValue = ''; } });
  const leavesNote = a => a && a.leaves ? el('p', { class: 'muted', style: 'margin:4px 0' }, `Left the exam room ${a.leaves} time${a.leaves > 1 ? 's' : ''}${a.autoSubmitted ? ' – the paper was handed in automatically' : ''}.`) : null;
  // a recording in an exam: heard at most twice, counted in the draft; a play is used up when the recording really starts
  function examDeck(L, src, draft, save, set) {
    const plays = draft.plays = draft.plays || {}, left = () => 2 - (plays[src] || 0), info = el('small', { class: 'muted' });
    const deck = QE.listenDeck({ key: src, title: L.title, set, pics: L.pics, noSlow: true, label: 'Play the recording', extra: info,
      allow: () => left() > 0, play: () => Promise.resolve(window.Primary && Primary.play(src, 1)).then(ok => {
        if (ok) { plays[src] = (plays[src] || 0) + 1; save(); } upd(); if (!ok) info.textContent = 'The recording did not start. Check the internet and try again: no play was used.'; }) });
    const pb = deck.querySelector('.lstn-play');
    const upd = () => { pb.disabled = left() <= 0 && !deck.classList.contains('on'); info.textContent = left() > 0 ? `Plays left: ${left()} of 2.` : 'You have heard the recording twice.'; }; upd();
    return deck;
  }
  function examRoom(X) {   // X: { title, badge, qs, max, minutes, draft, save, seed, deadline, onSubmit(answers) }
    const m = $main(); const qs = X.qs, draft = X.draft; const route = location.hash.slice(1);
    if (!Guard.on || Guard.route !== route) {
      if (draft.inRoom) { draft.leaves = (draft.leaves || 0) + 1; (draft.leaveLog = draft.leaveLog || []).push({ kind: 'reopened', at: new Date().toISOString() }); }   // the page was closed or reloaded mid-paper
      draft.inRoom = true; X.save(); guardOn(route, draft, X.save);
      if ((draft.leaves || 0) > 0 && draft.leaves < EXAM_MAX_LEAVES) setTimeout(() => leaveWarn(draft), 50);
    }
    Guard.submit = reason => send(reason);
    if ((draft.leaves || 0) >= EXAM_MAX_LEAVES) setTimeout(() => send('leaves'), 50);
    const clock = el('span', { class: 'examclock', id: 'examClock', role: 'timer', 'aria-live': 'off' });
    subbar('', el('span', { class: 'ttl' }, X.title), el('span', { class: 'exam-badge' }, X.badge || 'EXAM ROOM'), clock);
    const i = Math.min(UI.testIdx || 0, qs.length - 1), q = qs[i];
    const answered = x => draft.answers[x.id] != null && draft.answers[x.id] !== '' && !(Array.isArray(draft.answers[x.id]) && !draft.answers[x.id].length);
    let warned = false, done = false;
    const tick = () => { const left = X.deadline - Date.now(); clock.textContent = '⏱ ' + mmss(left) + ' left'; clock.classList.toggle('warn', left < 5 * 60000); clock.classList.toggle('crit', left < 60000);
      if (left < 5 * 60000 && !warned) { warned = true; toast('5 minutes left – check your answers.'); }
      if (left <= 0 && !done) { done = true; clearInterval(timer); finish(true); } };
    clearInterval(timer); timer = setInterval(tick, 1000); tick();
    const saved = el('span', { class: 'muted', 'aria-live': 'polite' });
    const card = el('section', { class: 'card qcard exq', style: 'flex:999 1 600px;min-width:0' },
      el('div', { class: 'btnrow between exhead', style: 'margin:0' }, el('span', { class: 'lex exqn' }, el('b', {}, `${i + 1}`), ` / ${qs.length}`), el('span', { class: 'lex exmk' }, `${q.pts} mark${q.pts > 1 ? 's' : ''}${q.teacher ? (q.type === 'para' ? ' · written answer: checked against the mark scheme, a teacher marks it if needed' : ' · marked by an Camday marker') : ''}`),
        el('button', { class: 'chip' + (UI.flags[q.id] ? ' on' : ''), type: 'button', 'aria-pressed': String(!!UI.flags[q.id]), onclick: () => { UI.flags[q.id] = !UI.flags[q.id]; render(); } }, svgI(I.flag, 14), UI.flags[q.id] ? 'Flagged' : 'Flag')),
      el('h2', { class: 'qp', style: 'font-size:24px' }, q.prompt));
    if (q.sec) card.insertBefore(el('div', { class: 'examsec', id: 'examSec' }, el('b', {}, `Section ${q.sec.split(' · ')[0]}`), ' · ' + (q.sec.split(' · ')[1] || '')), card.firstChild);
    if (window.Primary && Primary.current() && Primary.current() !== (q.listen && q.listen.audio)) Primary.stop();   // another recording, or none, on this question
    if (q.listen && q.listen.audio) {   // exam listening: one recording shared by a group of questions, played at most twice (counted per recording)
      const L = q.listen, grp = qs.map((x, k) => [x, k]).filter(([x]) => x.listen && x.listen.audio === L.audio).map(([, k]) => k + 1);
      card.append(examDeck(L, L.audio, draft, X.save, `${L.set || ''} Read questions ${grp[0]}–${grp[grp.length - 1]} before you play it.`));
    }
    const onAns = r => { draft.answers[q.id] = r; draft.ts = Date.now(); X.save(); saved.textContent = 'Draft saved ' + new Date().toLocaleTimeString(); drawNav(); };
    if (Core.TAP && q.tap && window.CamTap) {   // ESL Stage 1: big pictures, the guide reads it, one tap; the next question follows by itself
      card.classList.add('kidq'); card.querySelector('.qp').textContent = q.prompt;
      card.append(CamTap.testCard(q, draft.answers[q.id], r => { onAns(r); if (i < qs.length - 1) setTimeout(() => { if ((UI.testIdx || 0) === i && location.hash === '#test') { UI.testIdx = i + 1; render(); } }, 900); }));
    } else QE.renderBody(q, card, { seed: X.seed, resp: draft.answers[q.id], onChange: onAns });
    card.append(el('div', { class: 'btnrow between', style: 'padding-top:16px;border-top:1px solid #E6EEF8' }, el('button', { class: 'btn small', type: 'button', disabled: i === 0, onclick: () => { UI.testIdx = i - 1; render(); } }, '← Previous'), saved,
      i < qs.length - 1 ? el('button', { class: 'btn primary', type: 'button', id: 'testNext', onclick: () => { UI.testIdx = i + 1; render(); } }, 'Next question', el('span', { class: 'arr' }, '→')) : el('button', { class: 'btn navy', type: 'button', onclick: () => finish(false) }, 'Finish')));
    const nav = el('div', { class: 'navgrid' });
    let drawNav = () => { nav.innerHTML = ''; qs.forEach((x, k) => (x.sec && (k === 0 || qs[k - 1].sec !== x.sec) ? nav.append(el('span', { class: 'navsec' }, 'Section ' + x.sec.split(' · ')[0])) : null, nav.append(el('button', { type: 'button', class: (UI.flags[x.id] ? 'flag' : answered(x) ? 'ans' : '') + (k === i ? ' on' : ''), 'aria-label': `Question ${k + 1}${answered(x) ? ', answered' : ''}${UI.flags[x.id] ? ', flagged' : ''}`, onclick: () => { UI.testIdx = k; render(); } }, String(k + 1))))); };
    drawNav();
    async function send(reason) {
      if (UI.submitting) return true; UI.submitting = true; reason = typeof reason === 'string' ? reason : 'student';
      draft.key = draft.key || (crypto.randomUUID ? crypto.randomUUID() : String(Date.now()) + Math.random()); X.save();
      const wait = modal('Marking…', 'Please keep this page open.', []);
      try { clearInterval(timer); const meta = { leaves: draft.leaves || 0, auto: reason !== 'student', reason }; guardOff(); await X.onSubmit(draft.answers, draft.key, meta); if (window.Sfx) Sfx.once('da-nop', 'sub:' + draft.key, { keep: true }); UI.testOn = false; UI.testIdx = 0; UI.flags = {}; wait(); }
      catch (x) { wait(); guardOn(route, draft, X.save); Guard.submit = r => send(r); modal('Could not submit', errText(x) + ' Your answers are saved as a draft – try again.', [{ t: 'OK', cls: 'primary' }]); }
      finally { UI.submitting = false; }
    }
    function finish(timeUp) {
      if (timeUp) { modal('Time is up', 'Your answers are being submitted now.', []); setTimeout(() => { document.querySelectorAll('.modal-bg').forEach(b => b.remove()); send('time'); }, 900); return; }
      const blank = qs.filter(x => !answered(x)).length, flags = qs.filter(x => UI.flags[x.id]).length;
      modal('Submit your paper?', flags ? `You still have ${flags} flagged question${flags > 1 ? 's' : ''}${blank ? ` and ${blank} unanswered` : ''}, with ${mmss(X.deadline - Date.now())} left. Submit now?` : blank ? `You have ${blank} unanswered question(s) and ${mmss(X.deadline - Date.now())} left. Submit now?` : 'After you submit you will see your score and the solutions.', [{ t: 'Go back', cls: 'ghost' }, { t: 'Submit', cls: 'primary', on: send }]);
    }
    const prog = el('div', { class: 'exprog', role: 'progressbar', 'aria-label': 'Questions answered', 'aria-valuemin': '0', 'aria-valuemax': String(qs.length) }, el('i'), el('span'));
    const drawProg = () => { const n = qs.filter(answered).length; prog.firstChild.style.width = (n / qs.length * 100) + '%'; prog.lastChild.textContent = `${n} of ${qs.length} answered`; prog.setAttribute('aria-valuenow', String(n)); };
    const drawNav0 = drawNav; drawNav = () => { drawNav0(); drawProg(); }; drawProg();
    m.append(prog, el('div', { class: 'exroom', style: 'display:flex;flex-wrap:wrap;gap:26px;align-items:flex-start' }, card,
      el('aside', { class: 'card exnav', style: 'flex:1 1 260px;min-width:0;display:flex;flex-direction:column;gap:14px' }, el('b', { class: 'lex' }, 'Your paper'), nav,
        el('div', { class: 'legend' }, el('span', {}, el('i', { class: 'lg-ans' }), 'Answered'), el('span', {}, el('i', { class: 'lg-flag' }), 'Flagged'), el('span', {}, el('i', { class: 'lg-no' }), 'Not answered')),
        el('p', { class: 'muted', style: 'margin:0;font-size:13px' }, `When the clock reaches 0:00 your paper is submitted automatically. ${X.max} marks in total.`),
        el('button', { class: 'btn primary exsubmit', type: 'button', id: 'submitTest', onclick: () => finish(false) }, 'Finish and hand in'))));
  }
  function paperSecs(qs) {   // sections of a paper: [{name, from, to, marks}] (question numbers are 1-based)
    const out = []; (qs || []).forEach((q, k) => { if (!q.sec) return; const l = out[out.length - 1], n = q.qn || k + 1;
      if (l && l.name === 'Section ' + q.sec) { l.to = n; l.marks += q.pts || 0; } else out.push({ name: 'Section ' + q.sec, from: n, to: n, marks: q.pts || 0 }); });
    return out;
  }
  function examIntro(t) {   // the "before you start" card (every stage): what the paper is, the rules, one big Start
    const ic = (n, c) => el('span', { class: 'exi', html: AtomicIcons.html(n, { size: 26, color: c }) });
    const stat = (icon, c, v, l) => el('div', { class: 'exstat' }, ic(icon, c), el('b', {}, v), el('small', {}, l));
    const rule = (icon, c, h, d) => el('li', { class: 'exrule' }, ic(icon, c), el('span', {}, el('b', {}, h), el('br'), d));
    return el('section', { class: 'card exintro' },
      el('div', { class: 'exhero' }, el('div', {}, el('span', { class: 'eyebrow' }, 'EXAM ROOM · BEFORE YOU START'), el('h1', {}, t.title),
        el('p', {}, 'Read the rules, take a breath, then start when you are ready.')), el('span', { class: 'exhero-art', html: window.Art && Art.has('clock') ? Art.svg('clock', 84) : AtomicIcons.html('clock', { size: 56, color: '#222' }) })),
      el('div', { class: 'exstats' }, stat('list-numbers', '#3E7BD6', String(t.n), 'questions'), stat('star', '#E0A800', String(t.max), 'marks'), stat('clock', '#2EAD6B', t.minutes + ' min', 'time allowed'), stat('target-arrow', '#E5484D', t.passTxt, 'to pass')),
      t.secs && t.secs.length ? el('div', { class: 'exsecs', id: 'examSecs' }, ...t.secs.map(x => el('span', { class: 'exsec' }, el('b', {}, x.name), ` · Q${x.from === x.to ? x.from : `${x.from}–${x.to}`} · ${x.marks} marks`))) : null,
      el('ul', { class: 'exrules' }, rule('clock', '#2EAD6B', 'The clock keeps running', 'It starts when you press Start, even if you leave the page. At 0:00 your answers are handed in.'),
        rule('flag', '#E0A800', 'Flag and come back', 'No hints or videos during the paper. Answers are saved as you go.'),
        rule('help-circle', '#E5484D', 'Exam conditions', `The paper opens full screen and the rest of the site is closed. After ${EXAM_MAX_LEAVES - 1} warnings for leaving, the ${EXAM_MAX_LEAVES === 3 ? 'third' : EXAM_MAX_LEAVES + 'th'} time hands your paper in.`),
        ...(t.extra || []).map(x => rule('trophy', '#9B5DE5', 'Marking', x))),
      t.resume ? el('div', { class: 'banner info', id: 'draftNote' }, 'This paper is already running – carry on where you stopped. The clock has not stopped.') : null,
      el('button', { class: 'btn primary big shine exstart', type: 'button', id: 'startTest', onclick: ev => { fsOn(); t.start(ev); } }, t.resume ? 'Back to the exam room' : 'Start – the clock begins', el('span', { class: 'arr' }, '→')),
      t.print || null);
  }

  /* ---------- Unit Test ---------- */
  const EUT_PAPER_ROOM = true;   // rollback switch (owner approval pending): false = End of Unit Tests use the old one-question-a-page examRoom again
  // questions about one recording or one text are the parts (a), (b), (c)… of one question (owner 23 Dec 2026): what they share (q.share) stands once above them
  function utGroup(qs) {
    const key = q => (q.listen && q.listen.audio) || (q.ctx ? q.ctx + JSON.stringify(q.data || '') : ''), out = []; let n = 0;
    for (let i = 0, j; i < qs.length; i = j) {
      for (j = i + 1; key(qs[i]) && j < qs.length && key(qs[j]) === key(qs[i]);) j++;
      const g = qs.slice(i, j), text = g.length > 1 && !g[0].listen, fig = text && g.every(q => JSON.stringify(q.fig) === JSON.stringify(g[0].fig)); n++;
      g.forEach((q, k) => { const x = { ...q, qn: n, part: g.length > 1 ? 'abcdefghijklmnopqrstuvwxyz'[k] : '' };   // qn, part and share live in memory only
        if (text) { if (!k) x.share = { ctx: q.ctx, data: q.data, ...(fig ? { fig: q.fig } : {}) }; delete x.ctx; delete x.data; if (fig) delete x.fig; } out.push(x); });
    }
    return out;
  }
  // the Unit Test as a Check Progress paper: the exam room and the print view use the same object
  const utPaper = (form, qs) => ({ id: Core.UNIT, subject: Core.IS_ESL ? 'English as a Second Language' : Core.IS_MATHS ? 'Mathematics' : 'Science', stage: Core.STAGE, number: form, calculator: !!C.tests.calc, tag: 'UNIT TEST', kind: 'unit',
    line: `Unit ${Core.UNO} · ${C.unit.title} · Paper ${form}`, minutes: TestRules.UNIT_MINUTES, max: TestRules.paperMax(qs), items: utGroup(qs) });
  const utRoom = qs => utPrintable(qs) || !qs.some(q => q.tap) && utGroup(qs).some(q => q.part);   // the whole paper on one page; Stages 1–2 and Maths 3–6 (no shared recording or text) keep one question a page
  const utPrintable = qs => EUT_PAPER_ROOM && PracticeLevels.applies(Core.STAGE) && !qs.some(q => q.listen || q.tap);
  // a learner prints a Unit Test paper only after sitting it (owner 21 Dec): the paper of their latest attempt, to redo on paper like a worksheet
  const utPrintForm = () => { const la = Core.lastAttempt(st); return la && C.tests[la.form] && utPrintable(C.tests[la.form]) ? la.form : null; };
  const utPrintLink = () => { const f = utPrintForm(); return f ? el('a', { class: 'btn small', id: 'utPrint', href: '#utprint' }, svgI('download', 16), `Download Paper ${f} (PDF) to do on paper`) : null; };
  // End of Unit Test (owner 21 Dec): a school-style paper to print, no exam room and no marking yet; any learner with the course may download it and its answer key
  async function viewEou(key) {
    const m = $main(), ts = Core.testState(st), where = `Unit ${Core.UNO} › End of Unit Test`;
    if (ts.state === 'guest') { m.append(bar(where), guestWall('Sign up free to see the End of Unit Test')); return; }
    if (ts.state === 'paywall') { m.append(bar(where), lockScreen(`End of Unit Test ${Core.UNO} needs the Cambridge ${Core.stageName(Core.STAGE)} course`, 'End of Unit Tests are part of the full course. Choose a plan for 6 months or 1 year.', [{ what: `the Cambridge ${Core.stageName(Core.STAGE)} course`, route: 'plans' }])); return; }
    let P, K; try { P = JSON.parse((await (await fetch(`content/eou/${Core.UNIT}.json`)).text()).replaceAll('"img": "', `"img": "media/papers/${Core.UNIT}/`)); if (key) K = await (await fetch(`content/eou/${Core.UNIT}.key.json`)).json(); } catch (e) { return go('test'); }
    await viewPcPrint(null, !!key, { ...P, id: Core.UNIT, subject: Core.IS_MATHS ? 'Mathematics' : 'Science', stage: Core.STAGE, number: 'EOU', kind: 'eou', key: K && K.answers, calculator: !!P.calculator,
      line: `Unit ${Core.UNO} · ${C.unit.title}`, max: CamDocs.eouMax(P), items: [] });
  }
  async function viewTestPrint() {   // public items only, no keys
    const form = utPrintForm(); if (!form) return go('test');
    await viewPcPrint(null, false, utPaper(form, C.tests[form]));
  }
  function viewTest() {
    const m = $main(); const ts = Core.testState(st);
    const form = ts.form || (ts.last && ts.last.form) || 'A';
    const where = `Unit ${Core.UNO} › Unit Test`;
    const totalCore = C.sections.reduce((a, s) => a + s.req.length, 0);
    if (ts.state === 'guest') { m.append(bar(where), guestWall('Sign up free to take the Unit Test')); return; }
    if (ts.state === 'paywall') { m.append(bar(where), lockScreen(`Unit Test ${Core.UNO} needs the Cambridge ${Core.stageName(Core.STAGE)} course`, 'Unit Tests, marking and the certificate are part of the full course. Choose a plan for 6 months or 1 year.', [{ what: `the Cambridge ${Core.stageName(Core.STAGE)} course`, route: 'plans' }])); return; }
    if (ts.state === 'locked') { m.append(bar(where), lockScreen(`Unit Test ${Core.UNO} is locked`, `The Unit Test opens when you have ${C.sections[0] && C.sections[0].lesson ? 'read every lesson' : 'watched every video'} and finished all ${totalCore} ${REQW()} questions in this unit.`, ts.miss)); return; }
    if (ts.state === 'pending') { m.append(bar(where), el('section', { class: 'card' }, el('h2', {}, '⏳ Awaiting marking'), el('p', {}, `Attempt ${ts.last.n} (Paper ${ts.last.form}) has a written answer for an Camday marker to mark. We will notify you when it is done.`), el('a', { class: 'btn primary small', href: '#result' }, 'Results & history'), utPrintLink())); return; }
    if (ts.state === 'remediate') { const pl = utPrintLink(); m.append(bar(where), lockScreen('You can\'t retake yet', 'Finish the review questions set for your weaker objectives before you take the equivalent paper.', [{ what: `${ts.left.length} review questions`, route: 'remedial' }]), pl ? el('div', { class: 'btnrow' }, pl) : ''); return; }
    if (ts.state === 'passed') { m.append(bar(where), el('section', { class: 'card done' }, el('h2', {}, `✓ You have passed Unit Test ${Core.UNO}`), el('a', { class: 'btn primary small', href: '#result' }, 'See results'), el('a', { class: 'btn small', href: '#tests' }, 'All tests & exams'), utPrintLink())); return; }
    const qs = C.tests[form];
    st.last = { route: 'test' };
    const draft = st.test.drafts[form] = st.test.drafts[form] || { answers: {}, ts: Date.now() };
    const running = draft.deadline > Date.now();   // a sitting whose time ran out unsubmitted starts again
    if (!UI.testOn) {
      m.append(bar(where), examIntro({ title: `Unit Test ${Core.UNO} · Paper ${form}${ts.retake ? ' (equivalent paper)' : ''}`, n: utGroup(qs).pop().qn, max: TestRules.paperMax(qs), secs: paperSecs(utGroup(qs)), minutes: TestRules.UNIT_MINUTES, passTxt: '> 70%', resume: running, print: utPrintLink(),
        extra: [`Pass to complete Unit ${Core.UNO}${document.body.classList.contains('plain') ? '' : ' and earn +100 XP'}. ${qs.some(q => q.teacher) ? 'Chosen and typed answers are marked the moment you hand the paper in; written answers are checked against the mark scheme, and a teacher marks them if needed.' : 'Every answer – chosen or typed – is marked automatically the moment you hand the paper in.'}`],
        start: async ev => { ev.currentTarget.disabled = true; try { const c = await Core.startClock(Core.UNIT, form); sitting(draft, c); Core.persist(); UI.testOn = true; render(); } catch (x) { ev.currentTarget.disabled = false; modal('Could not open the paper', errText(x), [{ t: 'OK', cls: 'primary' }]); } } }));
      return;
    }
    const onSubmit = async (answers, key, meta) => { const r = await Core.submitTest(st, form, answers, key, meta); delete st.test.drafts[form]; Core.persist(); Core.flush(); if (r.attempt.status === 'final' && r.attempt.passed) { confetti(); if (window.Sfx && Core.levelOf(Core.STAGE) >= 7) Sfx.once('xong-unit-lon', 'unit:' + st.id + ':' + Core.UNIT, { keep: true }); } };
    // the Check Progress exam room (paperRoom): same data, start/submit calls, attempts, remediation and results; the tap room and Maths 3–6 keep examRoom
    if (utRoom(qs)) return paperRoom({ key: 'U' + Core.UNIT + form, title: `Unit Test ${Core.UNO} · ${C.unit.title} · Paper ${form}`, badge: 'UNIT TEST',
      P: utPaper(form, qs),
      draft, save: () => Core.persist(), seed: st.id + form,
      submit: async (answers, key, meta) => { await onSubmit(answers, key, meta); if (window.Sfx) Sfx.once('da-nop', 'sub:' + key, { keep: true }); UI.testIdx = 0; UI.flags = {}; }, done: () => go('result') });
    examRoom({ title: `Unit Test ${Core.UNO} · ${C.unit.title} · Paper ${form}`, qs, max: TestRules.paperMax(qs), draft, save: () => Core.persist(), seed: st.id + form, deadline: draft.deadline,
      onSubmit: async (answers, key, meta) => { await onSubmit(answers, key, meta); go('result'); } });
  }

  /* ---------- Tests & exams hub: every Unit Test of the stage + Progress Check (the end-of-year papers) ---------- */
  async function viewTests() {
    const m = $main(); await Core.refreshFinal().catch(() => { });
    const li = Core.levelInfo(), papers = isGuest() ? [] : await Backend.allAttempts(st.id).catch(() => null);   // null: not known, so no paper is called ready
    pageHero(`CAMBRIDGE ${Core.stageName(Core.STAGE).toUpperCase()} · EXAM ROOM`, 'Tests & exams', `Every Unit Test is timed (${TestRules.UNIT_MINUTES} minutes, pass above 70%). Open any unit's test whenever you are ready.`,
      [statCard(el('span', { class: 'ti big' }, '📝'), `${Object.keys(st.results || {}).filter(k => k.startsWith(`stage${Core.STAGE}-unit`)).length} / ${Core.unitCount()}`, 'Unit Tests passed'), statCard(el('span', { class: 'ti big' }, '⭐'), `Level ${li.level}`, `${li.xp} XP`)]);
    const rows = Core.INDEX.units.map(u => {
      const res = (st.results || {})[u.id]; const state = Core.S.states[u.id] || {}; const core = u.sections ? u.sections.reduce((a, x) => a + (x.r || 8), 0) : 32;
      const coreDone = Object.entries(state.items || {}).filter(([k, v]) => v && v.done && /r\d+$/.test(k)).length;
      // lessons and the unit experiment by the rule of the test itself; the index has no codes of the Core questions, so those are counted
      const sat = (papers || []).filter(a => a.unit === u.id), left = TestRules.missingForTest({ sections: (u.sections || []).map(x => ({ id: x.id, req: [] })) }, state, u.id, sat.length || !papers), films = left.filter(x => x.kind === 'video').length;
      const todo = [films ? `${films} lesson${films === 1 ? '' : 's'}` : '', left.length > films ? 'the unit experiment' : ''].filter(Boolean).join(', ');
      const done = Core.unitOpen(u.id) || Core.S.tester || (coreDone >= core && !left.length), ts = Core.testState(Object.assign({ rem: {} }, state, { test: { attempts: sat } }), done ? [] : [u]);   // the same words as the unit's own page
      const ready = !!papers && ts.state === 'ready', waits = ts.state === 'pending', again = ts.state === 'remediate';
      const pctCore = Math.round(Math.min(coreDone, core) / core * 100);
      const status = res ? el('span', { class: 'status done' }, `✓ Passed · ${res.pct.toFixed(1)}%`) : ready ? el('span', { class: 'status cur' }, 'Ready to take') : waits ? el('span', { class: 'status cur' }, '⏳ Awaiting marking') : again ? el('span', { class: 'status cur' }, `Review first · ${ts.left.length} question${ts.left.length === 1 ? '' : 's'}`)
        : el('span', { class: 'tready' }, el('span', { class: 'pbar mini' }, el('i', { style: `width:${pctCore}%` })), el('small', {}, `${Math.min(coreDone, core)}/${core} ${REQW()} questions${done ? (papers ? ' · needs the full course' : ' · open it to see if it is ready') : coreDone >= core ? ` · still to do: ${todo}` : ''}`));
      return el('div', { class: 'lbrow trow' + (res ? ' passed' : '') }, el('span', {}, unitIcon(u.n)), el('span', {}, el('b', {}, `Unit Test ${u.n}`), el('br'), el('small', { class: 'muted' }, u.t)),
        el('span', { class: 'tmeta' }, el('b', {}, `${TestRules.UNIT_MINUTES} min`), el('small', { class: 'muted' }, 'pass above 70%')), el('span', {}, status),
        el('button', { class: 'btn small ' + (res ? '' : ready ? 'primary' : ''), type: 'button', 'data-unit': u.n, onclick: () => Core.switchUnit(u.n).then(() => go(res || waits ? 'result' : again ? 'remedial' : 'test')) }, res || waits ? 'Results' : again ? 'Review' : ready ? 'Start' : 'Preview', el('span', { class: 'arr' }, ' →')));
    });
    const passedN = Object.keys(st.results || {}).filter(k => k.startsWith(`stage${Core.STAGE}-unit`)).length, need = Core.unitCount();
    if (!papers) m.append(el('div', { class: 'banner adv', role: 'status' }, 'We could not load your papers. Check the internet, then open this page again.'));
    m.append(el('section', { class: 'card tsum', id: 'testsSummary' },
      el('div', {}, el('span', { class: 'hl' }, 'How Unit Tests work'), el('h2', {}, `Finish the ${REQW()} questions, then sit the test`)),
      el('ol', { class: 'tsteps' }, el('li', {}, el('b', {}, 'Get ready'), el('span', {}, FOUR() ? 'Finish every lesson and its required questions (the other Practice questions are optional).' : 'Finish every lesson and Core question of the unit.')), el('li', {}, el('b', {}, 'Sit the test'), el('span', {}, `${TestRules.UNIT_MINUTES} minutes in the exam room. The clock keeps running.`)), el('li', {}, el('b', {}, 'Pass above 70%'), el('span', {}, `Pass all ${need} tests for your ${Core.stageLabel()} certificate – you have ${passedN}.`)))));
    m.append(el('section', { class: 'card lbtable', id: 'testsTable' }, el('div', { class: 'lbrow h trow' }, el('span', {}, ''), el('span', {}, 'UNIT TEST'), el('span', {}, 'TIME'), el('span', {}, 'READINESS'), el('span', {}, '')), ...rows));
    const P = await Core.loadCp(); if (P) { await Core.refreshCp().catch(() => { }); m.append(checkpointCard(P)); }
    const PCs = await pcList(); if (PCs.length) m.append(progressCard(PCs));
    if (Core.IS_MATHS) m.append(challengeCard());
  }
  // Maths Challenge sits inside the Maths course (Tests & exams, unit pages), not in the top menu
  function challengeCard() {
    return el('section', { class: 'card finalcard', id: 'challengeCard' }, el('span', { class: 'eyebrow' }, 'PROBLEM SOLVING · FOR ABLE MATHEMATICIANS'), el('h2', { style: 'margin:2px 0' }, '🏆 Maths Challenge'),
      el('p', {}, 'Competition-style papers – Primary, Junior and Intermediate Challenge, Kangaroo and Olympiad rounds. Sit one against the clock for an award, or practice question by question with full solutions.'),
      el('a', { class: 'btn gold', href: '#challenge', id: 'openChallenge' }, 'Open Maths Challenge', el('span', { class: 'arr' }, ' →')));
  }
  // End of Year = Check Progress: where this stage and subject have Check Progress papers, the old end-of-year and Checkpoint pages point to them; their papers and results stay
  const eoyBanner = () => el('section', { class: 'card banner ok', id: 'eoyPc' }, el('b', {}, '🏁 End of Year is now Progress Check. '),
    `Sit the ${Core.subjectOf(Core.STAGE)} Stage ${Core.levelOf(Core.STAGE)} Progress Check papers for your end-of-year test. Your earlier papers and results stay here.`,
    el('a', { class: 'btn primary small', href: '#pc-' + Core.STAGE, id: 'eoyGo' }, 'Open Progress Check', el('span', { class: 'arr' }, ' →')));
  /* ---------- Checkpoint exam room: Camday papers in the format of Cambridge Lower Secondary Checkpoint ---------- */
  const CP_STRAND = { BIO: 'Biology', CHE: 'Chemistry', PHY: 'Physics', ESS: 'Earth and space', TWS: 'Thinking and working scientifically' };
  const cpTitle = (P, k) => { const mt = (P.meta || {})[k] || {}; return { subj: Core.IS_MATHS ? 'Mathematics' : 'Science', code: mt.format || (Core.IS_MATHS ? '0862' : '0893'), paper: mt.paper || 1, set: mt.set || k[0] }; };
  function checkpointCard(P) {
    const done = (Core.S.cpAttempts || []).filter(a => a.status === 'final').length;
    return el('section', { class: 'card finalcard cpcard', id: 'cpCard' }, el('span', { class: 'eyebrow' }, 'CAMBRIDGE LOWER SECONDARY CHECKPOINT · PRACTICE'), el('h2', { style: 'margin:2px 0' }, '🏛 Checkpoint exam room'),
      el('p', {}, `${Core.IS_MATHS ? 'Mathematics papers in the format of 0862/01 and 0862/02' : 'Science papers in the format of 0893/01 and 0893/02'} – ${P.minutes} minutes and ${P.max} marks each, under full exam conditions. ${Object.keys(P.papers).length} papers so far${done ? ` · you have taken ${done}` : ''}.`),
      el('a', { class: 'btn gold', href: '#checkpoint' }, 'Enter the Checkpoint exam room', el('span', { class: 'arr' }, ' →')));
  }
  async function viewCheckpoint() {
    const m = $main(); const P = await Core.loadCp(); await Core.refreshCp().catch(() => { });
    pageHero('CAMBRIDGE LOWER SECONDARY CHECKPOINT', 'Checkpoint exam room', 'Practice the real exam: the same paper format, timing and marks as the Cambridge Lower Secondary Checkpoint tests, under exam conditions – full screen, a countdown clock and no leaving the room.');
    if (!P) { m.append(el('section', { class: 'card' }, el('p', {}, 'Checkpoint papers are in the Stage 7 exam room (Stage 7 content) and the Stage 9 exam room (full Stages 7–9 papers). Switch stage in Your courses to open them.'))); return; }
    if (isGuest()) { m.append(guestWall('Sign up free to use the Checkpoint exam room')); return; }
    if ((await pcList(Core.STAGE)).length) m.append(eoyBanner());
    const isM = Core.IS_MATHS, subj = isM ? 'Mathematics' : 'Science';
    m.append(el('div', { class: 'banner info' }, el('b', {}, 'About these papers: '), P.unit.note + (isM ? ' They cover Stages 7–9 Mathematics, with most marks on Stage 9, like the real Checkpoint test.' : Core.STAGE === 9 ? ' These papers cover Cambridge Stages 7, 8 and 9, like the real Checkpoint test taken at the end of Stage 9.' : ` They cover Cambridge ${Core.stageName(Core.STAGE)} content. Full papers covering Stages 7–9 are in the Stage 9 exam room.`)));
    const sets = {}; Object.keys(P.papers).forEach(k => { const t = cpTitle(P, k); (sets[t.set] = sets[t.set] || []).push(k); });
    const head = (m_) => el('div', { class: 'cphead' }, el('span', { class: 'cpsubjtag ' + (m_ ? 'math' : 'sci') }, m_ ? 'MATHEMATICS' : 'SCIENCE'), el('div', {}, el('h2', { style: 'margin:0' }, m_ ? 'Mathematics · syllabus 0862' : 'Science · syllabus 0893'), el('p', { class: 'muted', style: 'margin:0' }, m_ ? 'Paper 1 (0862/01 format, no calculator) and Paper 2 (0862/02 format, calculator allowed) · 60 minutes · 50 marks each' : `Paper 1 (0893/01 format) and Paper 2 (0893/02 format) · ${isM ? 45 : P.minutes} minutes · 50 marks each`)));
    const mine = el('section', { class: 'card cpsubj' }, head(isM));
    Object.entries(sets).forEach(([set, ks]) => {
      mine.append(el('div', { class: 'cpset' }, el('b', { class: 'lex' }, 'Set ' + set), ...ks.map(k => { const t = cpTitle(P, k); const a = (Core.S.cpAttempts || []).find(x => x.form === k); const d = fdLoad('cp' + k); const mt = (P.meta || {})[k] || {};
        return el('div', { class: 'cprow' }, el('span', { class: 'cpcode' }, t.code), el('span', {}, el('b', {}, `${subj} · Paper ${t.paper}`), el('br'), el('small', { class: 'muted' }, `Camday paper · Set ${set}${isM ? (mt.calculator ? ' · calculator allowed' : ' · no calculator') : ''}${mt.level === 'harder' ? (isM ? ' · harder' : ' · harder, investigation-based') : ''} · ${P.minutes} min · ${P.max} marks`)),
          a ? el('span', { class: 'status ' + (a.status === 'pending' ? 'cur' : 'done') }, a.status === 'pending' ? '⏳ Awaiting marking' : `${+a.score.toFixed(1)}/${P.max} · ${a.pct.toFixed(0)}%`) : d && d.deadline ? el('span', { class: 'status cur' }, 'In progress') : el('span', { class: 'status todo' }, 'Not taken'),
          a ? el('a', { class: 'btn small', href: '#cpr-' + k }, 'Results') : el('a', { class: 'btn small primary', href: '#cpx-' + k, id: 'cpOpen-' + k }, d && d.deadline ? 'Continue' : 'Enter', el('span', { class: 'arr' }, ' →'))); })));
    });
    const other = el('section', { class: 'card cpsubj soon' }, head(!isM),
      el('div', { class: 'cpset' }, !isM && Core.stageLocked(19) ? el('span', { class: 'status todo' }, '🔒 Mathematics Stage 9 – coming soon') : el('a', { class: 'btn small', href: isM ? '#stage-9' : '#stage-19' }, isM ? 'Open the Science Stage 9 course for these papers →' : 'Open the Mathematics Stage 9 course for these papers →')));
    m.append(mine, other);
  }
  async function viewCpExam(k) {
    const m = $main(); const P = await Core.loadCp(); await Core.refreshCp().catch(() => { });
    if (!P || !P.papers[k]) return go('checkpoint');
    if (isGuest()) { m.append(guestWall('Sign up free to use the Checkpoint exam room')); return; }
    if ((Core.S.cpAttempts || []).some(a => a.form === k)) return go('cpr-' + k);
    const t = cpTitle(P, k); const dk = 'cp' + k;
    const draft = fdLoad(dk) || { answers: {}, ts: Date.now() }; const save = () => fdSave(dk, draft); const qs = P.papers[k];
    const title = `${t.subj} · Paper ${t.paper} (${t.code} format) · Set ${t.set}`;
    if (!UI.testOn || UI.examKey !== 'C' + k) {
      UI.testOn = false;
      m.append(examIntro({ title, n: qs.length, max: P.max, minutes: P.minutes, passTxt: 'Score', resume: draft.deadline > Date.now(),
        extra: [`An Camday practice paper in the format of the Cambridge Lower Secondary Checkpoint ${t.subj} test.${Core.IS_MATHS ? (((P.meta || {})[k] || {}).calculator ? ' A calculator is allowed.' : ' Do not use a calculator.') : ''} One attempt per paper.`, 'Every answer, chosen or typed, is marked automatically; your results show your marks for each part of science.'],
        start: async ev => { ev.currentTarget.disabled = true; try { const c = await Core.startClock(`stage${Core.STAGE}-cp`, k); sitting(draft, c); save(); UI.testOn = true; UI.examKey = 'C' + k; UI.testIdx = 0; render(); } catch (x) { ev.currentTarget.disabled = false; modal('Could not open the paper', errText(x), [{ t: 'OK', cls: 'primary' }]); } } }));
      return;
    }
    examRoom({ title, badge: 'CHECKPOINT · ' + Core.subjectOf(Core.STAGE).toUpperCase() + ' ' + t.code, qs, max: P.max, draft, save, seed: st.id + 'C' + k, deadline: draft.deadline,
      onSubmit: async (answers, key, meta) => { await Core.submitCp(k, answers, key, meta); try { localStorage.removeItem(fdKey(dk)); } catch (e) { } UI.examKey = null; go('cpr-' + k); } });
  }
  async function viewCpResult(k) {
    const m = $main(); const P = await Core.loadCp(); await Core.refreshCp().catch(() => { });
    const a = (Core.S.cpAttempts || []).find(x => x.form === k); if (!a) return go('cpx-' + k); const t = cpTitle(P, k);
    m.append(el('nav', { class: 'crumb2' }, el('a', { href: '#tests' }, 'Tests & exams'), ' › ', el('a', { href: '#checkpoint' }, 'Checkpoint exam room'), ` › ${t.subj} ${t.code} · Set ${t.set}`));
    if (a.status === 'pending') { m.append(el('section', { class: 'card' }, el('h2', {}, '⏳ Awaiting marking'), el('p', {}, 'A written answer is waiting for an Camday marker. You will get a notification.'), leavesNote(a))); return; }
    m.append(el('section', { class: 'card' }, el('div', { class: 'resultbig' }, ring(a.pct, a.pct >= 50), el('div', {}, el('span', { class: 'eyebrow' }, `SCIENCE · PAPER ${t.paper} (${t.code} FORMAT) · SET ${t.set}`), el('h2', { style: 'margin:0' }, `${+a.score.toFixed(2)}/${P.max} (${a.pct.toFixed(1)}%)`),
      el('p', { style: 'margin:4px 0' }, a.duration != null ? `Time taken: ${Math.floor(a.duration / 60)} min ${a.duration % 60} s of ${P.minutes} min${a.overtime ? ' (after the time limit)' : ''}` : ''), leavesNote(a)))));
    const byS = Object.entries(a.byObj || {});
    m.append(el('section', { class: 'card' }, el('h2', {}, 'Marks by area of science'), el('div', { class: 'weak' }, ...byS.map(([o, b]) => { const pct = b.max ? b.got / b.max * 100 : 0;
      return el('div', { class: 'wk' }, el('b', {}, CP_STRAND[o] || o), el('div', { class: 'pbar' + (pct < 50 ? ' red' : '') }, el('i', { style: `width:${Math.max(2, pct)}%` })), el('small', { class: 'muted' }, `${+b.got.toFixed(2)}/${b.max} marks`)); })),
      el('a', { class: 'btn small primary', href: '#checkpoint' }, 'Back to the Checkpoint exam room')));
  }

  /* ---------- Progress Check: end-of-year papers read from the Atomic Paper Format (public.pc_papers), laid out like a Cambridge paper ---------- */
  const PC_AREA = Object.assign({ GEN: 'General', LIS: 'Listening', REA: 'Reading', USE: 'Use of English', WRI: 'Writing', NUM: 'Number', ALG: 'Algebra', GEO: 'Geometry and measure', STA: 'Statistics and probability' }, CP_STRAND);
  const pcEng = p => /^English/.test(p.subject);   // one paper with every skill, five a stage (owner 23 Dec 2026): Set A is Paper 1, Set B Paper 2…
  const pcName = p => { const s = String(p.set_code || p.set || 'A'); return pcEng(p) ? `Paper ${s.charCodeAt(0) - 64}` : `Set ${s} · Paper ${p.number}`; };
  const pcMaths = P => /^Math/.test(P.subject) ? '1' : null;   // typeset the maths of a Maths paper (web/mathtype.js)
  const pcKey = p => Core.levelOf(p.stage) + ({ Mathematics: 10, Maths: 10, 'English as a Second Language': 20 }[p.subject] || 0);   // papers store the level; course keys are 1–9 Science, 11–19 Maths, 21–29 ESL
  const pcToPrint = g => Core.levelOf(g) <= 2 && /^(Science|Mathematics)$/.test(Core.subjectOf(g));   // English has a listening part, so its papers are done here at every stage
  async function pcList(g) { g = g || Core.STAGE; if (pcToPrint(g)) return pcpList(g); try { return ((await Backend.paper('list', { stage: Core.levelOf(g) })).papers || []).filter(p => pcKey(p) === g); } catch (e) { return []; } }
  async function pcMine() { if (!st || isGuest()) return []; try { return (await Backend.paper('mine', { learnerId: st.id })).attempts || []; } catch (e) { return []; } }
  function progressCard(list) {
    return el('section', { class: 'card finalcard', id: 'pcCard' }, el('span', { class: 'eyebrow' }, 'END OF YEAR · PROGRESS CHECK'), el('h2', { style: 'margin:2px 0' }, 'Progress Check papers'),
      el('p', {}, list[0].course ? `${list.length} papers with pictures to print and do with a pencil, each with an answer key for the adult.` : `Full papers laid out like the Cambridge end-of-year test: numbered questions, parts (a), (b), (c) and the marks for each part. ${list.length} paper${list.length > 1 ? 's' : ''} for this stage. Marked the moment you hand in.`),
      el('a', { class: 'btn gold', href: '#pc-' + Core.STAGE, id: 'openPc' }, 'Open Progress Check', el('span', { class: 'arr' }, ' →')));
  }
  // every paper handed in: when, score, time taken; each opens its own results and mark scheme
  function pcHistory(att, papers) {
    const title = pid => (papers.find(p => p.id === pid) || {}).title || pid, fmt = t => { try { return new Date(t).toLocaleString('en-GB', { day: 'numeric', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' }); } catch (e) { return ''; } };
    return el('div', { class: 'pchist' }, el('div', { class: 'pchrow h' }, el('span', {}, 'Paper'), el('span', {}, 'Date'), el('span', {}, 'Score'), el('span', {}, 'Time'), el('span', {})),
      ...att.map(a => el('div', { class: 'pchrow' }, el('span', {}, el('b', {}, title(a.paper)), el('small', { class: 'muted' }, ` · attempt ${a.n}`)), el('span', {}, fmt(a.at)),
        el('span', {}, `${+Number(a.score).toFixed(1)} (${Math.round(a.pct)}%)`), el('span', {}, a.duration != null ? `${Math.floor(a.duration / 60)} min` : '—'),
        el('a', { class: 'btn small', href: `#pcr-${a.paper}~${a.n}` }, 'Open'))));
  }
  const pcLevel = l => el('span', { class: 'pclevel ' + (l === 'hard' ? 'hard' : 'normal') }, l === 'hard' ? 'Hard' : 'Normal');   // Sets A–E Normal, F–J Hard
  const pcTime = s => s == null ? '–' : `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
  // the average of every learner's best and the top 10 (public.pc_board); nicknames only for learners who chose to show them
  function pcBoard(box, B, P, st) {
    box.textContent = ''; const me = B.me, n = B.n || 0, fx = v => +Number(v).toFixed(1);
    const stat = (v, l, cls) => el('div', { class: 'pcbstat' + (cls ? ' ' + cls : '') }, el('b', {}, v), el('small', {}, l));
    const beat = me && n > 1 && me.ranked ? Math.round(me.below / (n - 1) * 100) : me && !me.ranked && n ? Math.round(me.below / n * 100) : null;
    if (n < 5) { box.append(el('h2', {}, 'How you compare'), el('p', { class: 'muted' }, 'This opens once five learners have sat this paper.')); return; }   // an average of one learner and "#1 of 1" compare with nobody
    box.append(el('h2', {}, 'How you compare'),
      el('div', { class: 'pcbstats' }, stat(me ? `${fx(me.score)}/${P.max}` : '–', 'your best', 'you'), stat(B.avg != null ? `${fx(B.avg)}/${P.max}` : '–', n ? `average of ${n} learner${n > 1 ? 's' : ''}` : 'average: no one yet'),
        stat(me ? `#${me.rank}` : '–', n ? `rank out of ${me && !me.ranked ? n + 1 : n}` : 'rank'), stat(beat != null ? `${beat}%` : '–', 'of learners scored lower')),
      me && B.avg != null ? el('p', { class: 'pcbline' }, me.score > B.avg ? `Your best is ${fx(me.score - B.avg)} marks above the average.` : me.score < B.avg ? `Your best is ${fx(B.avg - me.score)} marks below the average. Look at the parts you missed, then sit the paper again.` : 'Your best is exactly the average.') : '',
      me && !me.ranked ? el('p', { class: 'muted small' }, 'Test and admin accounts are not counted in the average or the list. Your rank shows where your best would come.') : '');
    const rows = B.top || []; if (!rows.length) { box.append(el('p', { class: 'muted' }, 'No learners on the leaderboard yet. Be the first!')); return; }
    const row = r => el('div', { class: 'pcbrow' + (r.me ? ' me' : ''), role: 'row' }, el('span', { class: 'rk' + (r.rank <= 3 ? ' top' + r.rank : '') }, String(r.rank)),
      el('span', { class: 'who' }, r.me ? `You${r.name ? ' (' + r.name + ')' : ''}` : r.name || 'Camday learner'), el('span', { class: 'sc' }, `${fx(r.score)}/${P.max}`), el('span', { class: 'tm' }, pcTime(r.duration)));
    const inTop = rows.some(r => r.me);
    box.append(el('h3', {}, `Leaderboard · ${P.title}`), el('div', { class: 'pcbtable', role: 'table' }, el('div', { class: 'pcbrow h', role: 'row' }, el('span', {}, 'Rank'), el('span', {}, 'Learner'), el('span', {}, 'Best score'), el('span', {}, 'Time')),
      ...rows.map(row), me && !inTop ? el('div', { class: 'pcbgap' }, '···') : null, me && !inTop ? row({ rank: me.rank, me: true, name: st.alias, score: me.score, duration: me.duration }) : null),
      el('p', { class: 'muted small' }, 'Each learner counts once, with their best score; equal scores are split by the quicker time. ',
        st.learner && st.learner.leaderboard_opt_in ? 'Your nickname is shown to others. ' : 'Others see you as “Camday learner”. ', el('a', { href: '#settings' }, 'Change this in Settings'), '.'));
  }
  // Stages 1–2 (owner 22 Dec): Progress Check papers are only to print, each with a separate answer key; no exam room and no marking. Papers 1 and 2 are free.
  const PCP_ID = /^(mat|sci)[12]-p\d+$/, pcpOpen = p => p.number <= 2 || Core.enrolled(p.course) || Core.S.tester || ((Core.S.me || {}).profile || {}).role === 'admin';
  const pcpList = async g => { try { return (await (await fetch('content/pcp/index.json')).json()).filter(p => p.course === g); } catch (e) { return []; } };
  const pcpCard = (p, guest) => { const hard = p.level === 'hard', open = pcpOpen(p), free = p.number <= 2;
    return el('article', { class: 'pcc' + (open ? '' : ' locked'), 'data-level': hard ? 'hard' : 'normal' },
      el('div', { class: 'pcchead' }, el('span', { class: 'pccno', 'aria-hidden': 'true' }, String(p.number).padStart(2, '0')), el('div', {}, el('h3', {}, `Paper ${p.number}`), el('small', {}, `${p.subject} · Stage ${Core.levelOf(p.course)}`)),
        el('span', { class: 'pccprice ' + (free ? 'free' : 'paid') }, free ? 'Free' : 'Paid')),
      el('div', { class: 'pcctags' }, el('span', { class: 'pcctag ' + (hard ? 'hard' : 'normal') }, hard ? 'Hard' : 'Normal'), el('span', { class: 'pcctag' }, svgI('clock', 14), `${p.minutes} min`), el('span', { class: 'pcctag' }, svgI('star', 14), `${p.max} marks`)),
      guest ? el('a', { class: 'pccgo', href: '#signup' }, 'Sign up to print') : !open ? el('a', { class: 'pccgo buy', href: '#checkout-' + p.course }, svgI('lock', 16), 'Unlock with the course') : el('a', { class: 'pccgo', href: '#pcd-' + p.id }, svgI('download', 16, '#fff'), 'Print the paper'),
      guest || !open ? null : el('div', { class: 'pccmore' }, el('a', { class: 'pccdl ms', href: '#pcms-' + p.id }, svgI('download', 16), 'Answer key'))); };
  async function viewPcPaper(id, key) {
    let P, K; try { P = JSON.parse((await (await fetch(`content/pcp/${id}.json`)).text()).replaceAll('"img": "', `"img": "media/papers/${id}/`)); if (key) K = await (await fetch(`content/pcp/${id}.key.json`)).json(); } catch (e) { return go('pc'); }
    if (isGuest() || !pcpOpen(P)) return go('pc-' + P.course);
    await viewPcPrint(null, !!key, { ...P, stage: P.course, kind: 'pcp', key: K && K.answers, line: `Paper ${P.number}`, items: [] });
  }
  const pcBand = pct => pct >= 80 ? 'Excellent' : pct >= 60 ? 'Good work' : pct >= 40 ? 'Getting there' : 'Keep practising';
  async function viewPc(stage) {
    const S = stage || Core.STAGE, guest = isGuest(), tok = UI.pcTok = (UI.pcTok || 0) + 1, m = $main();
    const [list, mine] = await Promise.all([pcList(S), guest ? [] : pcMine()]); if (tok !== UI.pcTok || $main() !== m) return;   // a newer render owns the page
    pageHero(`CAMBRIDGE ${Core.stageName(S).toUpperCase()} · END OF YEAR`, `Progress Check · ${Core.subjectOf(S)} Stage ${Core.levelOf(S)}`, pcToPrint(S) ? 'Papers to print and do with a pencil. An adult checks them with the answer key.' : 'Whole papers laid out like the real end-of-year test. Every part is marked when you hand in; then you see the mark scheme and how your score compares.');
    // subject filter: only the stage being studied (the level of this course), one tab per subject the learner has at that stage
    const lv = Core.levelOf(S), subs = Core.subjectKeys(lv).filter(g => g === S || !guest && !Core.stageLocked(g) && (Core.enrolled(g) || Core.S.tester)), short = g => ({ Science: 'Science', Mathematics: 'Mathematics' }[Core.subjectOf(g)] || 'English');
    // stage picker: only the stages the learner studies (most learners have one); switching keeps the subject when they have it there
    const mineK = guest ? [S] : [S, ...Core.myCourses().filter(g => !Core.stageLocked(g))], lvs = [...new Set(mineK.map(g => Core.levelOf(g)))].sort((a, b) => a - b);
    const toLv = L => { const ks = mineK.filter(g => Core.levelOf(g) === L); return ks.find(g => Core.subjectOf(g) === Core.subjectOf(S)) || ks.sort((a, b) => a - b)[0]; };
    const stagePick = lvs.length > 1 ? el('label', { class: 'pcflabel pcfsel' }, el('span', { class: 'sr' }, 'Stage'), el('select', { 'aria-label': 'Stage', onchange: ev => go('pc-' + toLv(Number(ev.target.value))) }, ...lvs.map(L => el('option', { value: String(L), selected: L === lv ? '' : null }, `Stage ${L}`)))) : el('span', { class: 'pcflabel' }, `Stage ${lv}`);
    m.append(el('div', { class: 'pcfilter' }, stagePick, el('nav', { class: 'pctabs', 'aria-label': 'Subject' },
      ...subs.map(g => el('a', { href: '#pc-' + g, class: g === S ? 'on' : '', 'aria-current': g === S ? 'page' : null }, short(g))))));
    const pcp = pcToPrint(S) ? list : [];
    if (guest) m.append(guestWall('Sign up free to ' + (pcp.length ? 'print' : 'sit') + ' a Progress Check paper'));
    if (pcp.length) { m.append(el('div', { class: 'pcgrid', id: 'pcList' }, ...pcp.map(p => pcpCard(p, guest)))); return; }
    if (!list.length) { const box = el('section', { class: 'card', id: 'pcNone' }, el('p', {}, `Progress Check papers for ${Core.subjectOf(S)} Stage ${Core.levelOf(S)} are being written. They will appear here as soon as they are ready.`)); m.append(box);
      return; }
    const fdate = t => { try { return new Date(t).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }); } catch (e) { return ''; } };
    // Sets A and B are free; the other sets come with the course (the paper function checks the same rule)
    const PC_FREE = ['A', 'B'], owns = !guest && (Core.enrolled(S) || Core.S.tester || ((Core.S.me || {}).profile || {}).role === 'admin');
    const card = (p, i) => { const a = mine.filter(x => x.paper === p.id), last = a[0], best = a.reduce((b, x) => Math.max(b, x.pct), 0), d = fdLoad('pc' + p.id), going = d && d.deadline > Date.now(), hard = p.level === 'hard';
      const free = PC_FREE.includes(String(p.set_code || 'A')), open = free || owns;
      const stat = (l, v, sub) => el('div', { class: 'pccstat' }, el('small', {}, l), el('b', {}, v), sub ? el('span', {}, sub) : null);
      return el('article', { class: 'pcc' + (going ? ' going' : '') + (open ? '' : ' locked'), 'data-level': hard ? 'hard' : 'normal' },
        el('div', { class: 'pcchead' }, el('span', { class: 'pccno', 'aria-label': `Paper number ${i + 1}` }, String(i + 1).padStart(2, '0')),
          el('div', {}, el('h3', {}, pcName(p)), el('small', {}, `${p.subject} · Stage ${Core.levelOf(p.stage)}`)),
          el('span', { class: 'pccprice ' + (free ? 'free' : 'paid'), title: free ? 'Free for every learner' : 'Included when you buy this course' }, free ? 'Free' : 'Paid')),
        el('div', { class: 'pcctags' }, el('span', { class: 'pcctag ' + (hard ? 'hard' : 'normal') }, hard ? 'Hard' : 'Normal'), el('span', { class: 'pcctag' }, svgI('clock', 14), `${p.minutes} min`), el('span', { class: 'pcctag' }, svgI('star', 14), `${p.max} marks`)),
        el('div', { class: 'pccstats' }, stat('Learners took', p.takers != null ? String(p.takers) : '–'),
          guest ? stat('Your last score', '–', 'Free account needed') : going ? stat('Your last score', 'In progress', 'The clock is running') : last ? stat('Your last score', `${+Number(last.score).toFixed(1)}/${p.max}`, `${fdate(last.at)} · best ${Math.round(best)}%`) : stat('Your last score', 'Not taken')),
        guest ? el('a', { class: 'pccgo', href: '#signup' }, 'Sign up to start')
          : !open ? el('a', { class: 'pccgo buy', href: '#checkout-' + S }, svgI('lock', 16), 'Unlock with the course')
          : el('a', { class: 'pccgo', href: '#pcx-' + p.id, 'data-pc': p.id }, svgI('player-play', 16, '#fff'), going ? 'Continue' : last ? 'Sit again' : 'Start test'),
        guest || !open ? null : el('div', { class: 'pccmore' },
          el('a', { class: 'pccdl pdf', href: '#pcd-' + p.id, 'data-dl': 'paper', title: 'Download the question paper (PDF)' }, svgI('download', 16), 'Paper PDF'),
          last ? el('a', { class: 'pccdl ms', href: '#pcms-' + p.id, 'data-dl': 'ms', title: 'Download the mark scheme (PDF)' }, svgI('download', 16), 'Mark scheme')
            : el('span', { class: 'pccdl off', title: 'The mark scheme opens after you have sat this paper once' }, svgI('lock', 16), 'Mark scheme'),
          last ? el('a', { class: 'pccdl res', href: '#pcr-' + p.id }, svgI('chart-bar', 16), 'Results') : null)); };
    // filter: all, Normal (Sets A–E) or Hard (Sets F–J); papers in set order, Paper 1 before Paper 2
    const grid = el('div', { class: 'pcgrid', id: 'pcList' }, ...list.slice().sort((x, y) => String(x.set_code).localeCompare(String(y.set_code)) || x.number - y.number).map((p, i) => card(p, i)));
    const tabs = el('div', { class: 'pctabs', role: 'tablist', 'aria-label': 'Paper level' }, ...[['all', 'All papers'], ['normal', 'Normal'], ['hard', 'Hard']].map(([k, t], i) => el('button', { type: 'button', role: 'tab', 'aria-selected': String(i === 0), class: i === 0 ? 'on' : '', onclick: ev => {
      tabs.querySelectorAll('button').forEach(b => { b.classList.toggle('on', b === ev.currentTarget); b.setAttribute('aria-selected', String(b === ev.currentTarget)); });
      grid.querySelectorAll('.pcc').forEach(c => { c.hidden = k !== 'all' && c.dataset.level !== k; }); } }, t, el('small', {}, String(k === 'all' ? list.length : list.filter(p => (p.level === 'hard' ? 'hard' : 'normal') === k).length)))));
    m.append(el('div', { class: 'pctoolbar' }, tabs, el('small', { class: 'muted' }, `${list.length} papers · ${[...new Set(list.map(p => p.minutes))].join(' or ')} minutes each · written answers`)), grid);
    if (mine.length) m.append(el('section', { class: 'card pchistcard', id: 'pcHistory' }, el('h2', { style: 'margin:0 0 10px' }, 'History'), pcHistory(mine, list)));
  }

  // lead-in text: plain lines; lines starting with | are a table (first row = heading), lines starting with > a framed reading text ("> # …" its heading, a bare ">" a new paragraph)
  function pcLead(txt) {
    const box = el('div', { class: 'pclead' }); let rows = null, fr = null, para = null;
    const framed = l => { if (!fr) box.append(fr = el('div', { class: 'pctext' })); const t = l.replace(/^>\s?/, ''); if (!t) para = null; else if (/^# /.test(t)) { para = null; fr.append(el('h4', {}, t.slice(2))); } else if (para) para.append(el('br'), ...rich(t)); else fr.append(para = el('p', {}, ...rich(t))); };
    const flush = () => { if (!rows) return; const [h, ...b] = rows; box.append(el('table', { class: 'pctable' }, el('thead', {}, el('tr', {}, ...h.map(c => el('th', {}, c)))), el('tbody', {}, ...b.map(r => el('tr', {}, ...r.map(c => el('td', {}, ...rich(c)))))))); rows = null; };
    String(txt || '').split('\n').forEach(l => { if (/^\|/.test(l)) (rows = rows || []).push(l.replace(/^\||\|$/g, '').split('|').map(c => c.trim())); else if (/^>/.test(l)) { flush(); framed(l); } else { flush(); fr = para = null; if (l.trim()) box.append(el('p', {}, l)); } });
    flush(); return box;
  }
  const pcImg = (P, q) => q.img ? el('figure', { class: 'pcfig' }, el('img', { src: `media/papers/${P.id}/${q.img}`, alt: q.cap || 'diagram', loading: 'lazy' })) : null;   // the caption is only alt text: it often holds the data the question asks the learner to read
  const pcGroups = items => { const g = []; items.forEach(q => { const l = g[g.length - 1]; if (l && l.qn === q.qn) l.parts.push(q); else g.push({ qn: q.qn, parts: [q] }); }); return g; };
  const pcAudio = (P, L) => /[:/]/.test(L.audio) ? L.audio : `media/papers/${P.id}/${L.audio}`;
  function pcSheet(P, partBody, deck) {   // the paper: cover line, then each question with its parts and marks; deck(first part): what stands for its recording
    const sheet = el('article', { class: 'pcsheet' + (pcEng(P) ? ' eng' : ''), id: 'pcSheet', 'data-maths': pcMaths(P) }, el('header', { class: 'pccover' }, el('div', {}, el('span', { class: 'pctag ' + String(P.subject).toLowerCase().slice(0, 3) }, P.tag || 'PROGRESS CHECK'), el('b', {}, P.subject), el('span', {}, P.line || `Stage ${Core.stageNo(P.stage)} · ${pcName(P)}`)), el('div', { class: 'pccover-r' }, P.tag ? null : pcLevel(P.level), el('span', { class: 'pcchip' }, svgI('clock', 16), `${P.minutes} minutes`), el('span', { class: 'pcchip' }, svgI('star', 16), `${P.max} marks`))));
    let sec = ''; pcGroups(P.items).forEach(g => { const first = g.parts[0]; if (first.sec && first.sec !== sec) sheet.append(el('h3', { class: 'pcsecname' }, 'Section ' + (sec = first.sec)));
      const qe = el('section', { class: 'pcq', id: 'pcq' + g.qn }, el('span', { class: 'pcqn' }, String(g.qn)), el('div', { class: 'pcqbody' }, first.say ? el('button', { type: 'button', class: 'btn small ghost pcsay noprint', title: first.say.t, onclick: () => Primary.play(pcAudio(P, first.say)) }, '🔊 Read it to me') : null, first.lead ? pcLead(first.lead) : null, first.share ? QE.contextBox(first.share) : null, first.pics ? QE.picStrip(first.pics) : null, pcImg(P, first), first.listen && deck ? deck(first) : null));
      g.parts.forEach((q, k) => { const solo = g.parts.length === 1;
        const pe = el('div', { class: 'pcpart', id: 'pcp-' + q.id }, solo ? null : el('span', { class: 'pcpl' }, `(${q.part})`), el('div', { class: 'pcpbody' }, k > 0 ? pcImg(P, q) : null, el('p', { class: 'pcprompt' }, String(q.prompt || '').replace(/ _(?= |$)/g, '\u00a0_'))), el('span', { class: 'pcmk', title: `${q.pts} mark${q.pts > 1 ? 's' : ''}` }, `[${q.pts}]`));
        partBody(q, pe.querySelector('.pcpbody')); qe.querySelector('.pcqbody').append(pe); });
      if (deck && first.pics && g.parts.every(q => q.type === 'short' && !/ _/.test(q.prompt))) {   // the answer is the letter of a picture: a tap on the picture writes it (small children need no keyboard)
        let last = null; const boxes = () => [...qe.querySelectorAll('.pcpart input')]; qe.addEventListener('focusin', e => { if (boxes().includes(e.target)) last = e.target; });
        qe.querySelectorAll('.lpic').forEach((f, i) => { f.classList.add('tap'); f.addEventListener('click', () => { const t = last || boxes().find(x => !x.value.trim()); if (!t) return; t.value = first.pics[i].t; t.dispatchEvent(new Event('input', { bubbles: true })); last = null; }); }); }
      sheet.append(qe); });
    return sheet;
  }
  // exam-room tools: words to learn, questions to come back to (kept with the learner, like the games), and a Periodic Table
  const pcNotesKey = () => 'atomic.pcnotes.' + (st ? st.id : '');
  function pcNotes() { let n = (Core.S.states || {}).pcnotes; if (!n) { try { n = JSON.parse(localStorage.getItem(pcNotesKey()) || 'null'); } catch (e) { } } n = n || {}; n.words = n.words || []; n.qs = n.qs || {}; return n; }
  function pcNotesSave(n) { try { localStorage.setItem(pcNotesKey(), JSON.stringify(n)); } catch (e) { } if (st && !isGuest()) { Core.S.states = Core.S.states || {}; Core.S.states.pcnotes = n; Backend.saveProgress(st.id, 'pcnotes', n).catch(() => { }); } }
  // Periodic Table: all 118 elements (shared/exam-tools.js); tap one for its details; zoom and full screen. Opening it never touches the timer or the answers.
  function periodicTable(drawer) {
    const E = ExamTools.ELEMENTS, F = ExamTools.FAMILY; UI.ptZoom = UI.ptZoom || 1;
    const grid = el('div', { class: 'ptgrid', role: 'grid', 'aria-label': 'Periodic Table, elements 1 to 118' }), info = el('div', { class: 'ptinfo', 'aria-live': 'polite' }, el('span', { class: 'muted' }, 'Tap an element to see its details.'));
    const at = (r, c, node) => { node.style.gridRow = r; node.style.gridColumn = c; grid.append(node); };
    const show = e => { info.replaceChildren(el('b', { class: 'ptbig f-' + e.family }, e.s), el('span', {}, el('b', {}, e.name), ` · atomic number ${e.z} · relative atomic mass ${e.mass}`, el('br'),
      `${e.group ? 'Group ' + e.group : F[e.family] + ' row'} · Period ${e.period} · ${F[e.family]}`)); grid.querySelectorAll('.ptel.on').forEach(x => x.classList.remove('on')); grid.querySelector(`[data-z="${e.z}"]`).classList.add('on'); };
    for (let g = 1; g <= 18; g++) at(1, g, el('span', { class: 'ptgn', 'aria-hidden': 'true' }, String(g)));
    E.forEach(e => { const f = e.z >= 57 && e.z <= 71 ? e.z - 57 : e.z >= 89 && e.z <= 103 ? e.z - 89 : -1;
      at(f >= 0 ? (e.z < 89 ? 10 : 11) : e.period + 1, f >= 0 ? f + 4 : e.group, el('button', { type: 'button', class: 'ptel f-' + e.family, 'data-z': e.z, 'aria-label': `${e.name}, ${e.s}, atomic number ${e.z}, mass ${e.mass}`, onclick: () => show(e) },
        el('small', {}, String(e.z)), el('b', {}, e.s), el('i', {}, e.name), el('em', {}, e.mass))); });
    at(7, 3, el('span', { class: 'ptel ptref f-lanthanoid' }, '57–71')); at(8, 3, el('span', { class: 'ptel ptref f-actinoid' }, '89–103'));
    const wrap = el('div', { class: 'ptwrap', style: `--ptz:${UI.ptZoom}` }, grid);
    const zoom = d => { UI.ptZoom = Math.min(2, Math.max(0.8, +(UI.ptZoom + d).toFixed(1))); wrap.style.setProperty('--ptz', UI.ptZoom); };
    const full = el('button', { type: 'button', class: 'btn small', id: 'ptFull', 'aria-pressed': 'false', onclick: () => { const on = drawer.classList.toggle('ptfull'); full.setAttribute('aria-pressed', String(on)); QE.setTxt(full, on ? '⤡ Smaller' : '⤢ Full screen'); } }, '⤢ Full screen');
    return el('div', {}, el('div', { class: 'btnrow ptbar' }, el('button', { type: 'button', class: 'btn small', id: 'ptZoomOut', 'aria-label': 'Zoom out', onclick: () => zoom(-0.2) }, '−'), el('button', { type: 'button', class: 'btn small', id: 'ptZoomIn', 'aria-label': 'Zoom in', onclick: () => zoom(0.2) }, '+'), full),
      info, wrap, el('p', { class: 'ptkey' }, ...Object.entries(F).map(([k, t]) => el('span', {}, el('i', { class: 'ptel mini f-' + k }), t))));
  }
  // Calculator: floating, draggable, can be made small; one per paper, so its working stays while the learner moves around the paper (shared/exam-tools.js does the arithmetic)
  function calcPanel(id) {
    if (!UI.calc || UI.calc.id !== id) UI.calc = { id, expr: '', out: '0', ans: 0, last: null, frac: false, done: false, min: false, x: null, y: null };
    const S = UI.calc, scr = el('div', { class: 'calcexpr', 'aria-label': 'Calculation' }), res = el('div', { class: 'calcout', role: 'status', 'aria-live': 'polite' });
    const draw = () => { scr.textContent = S.expr.replace(/E/g, '×10^') || ' '; res.textContent = S.out; };
    const put = k => {
      if (k === 'AC') { S.expr = ''; S.out = '0'; S.done = false; }
      else if (k === 'DEL') { S.expr = S.expr.replace(/(sin\(|cos\(|tan\(|√\(|Ans|.)$/, ''); S.done = false; }
      else if (k === 'SD') { S.frac = !S.frac; if (S.last != null) S.out = ExamTools.show(S.last, S.frac); }
      else if (k === '=') { try { const v = ExamTools.calc(S.expr, S.ans); S.ans = S.last = v; S.out = ExamTools.show(v, S.frac); } catch (e) { S.out = e.message; } S.done = true; }
      else { if (S.done) S.expr = /^[+×÷^²%E-]/.test(k) && S.last != null ? 'Ans' : ''; S.done = false; S.expr = (S.expr + k).slice(0, 120); }
      draw();
    };
    const K = [['sin', 'sin('], ['cos', 'cos('], ['tan', 'tan('], ['(', '('], [')', ')'], ['√', '√('], ['x²', '²'], ['xʸ', '^'], ['%', '%'], ['×10ˣ', 'E'],
      ['7'], ['8'], ['9'], ['DEL'], ['AC'], ['4'], ['5'], ['6'], ['×'], ['÷'], ['1'], ['2'], ['3'], ['+'], ['−', '-'], ['0'], ['.'], ['(−)', '-'], ['Ans'], ['=']];
    const keys = el('div', { class: 'calckeys' }, ...K.map(([t, v]) => el('button', { type: 'button', class: 'ck' + (/^\d|\.$/.test(t) ? ' n' : t === '=' ? ' eq' : t === 'AC' || t === 'DEL' ? ' cl' : ''), 'data-k': v || t, onclick: () => put(v || t) }, t)),
      el('button', { type: 'button', class: 'ck sd', id: 'calcSD', 'aria-pressed': String(S.frac), onclick: ev => { put('SD'); ev.currentTarget.setAttribute('aria-pressed', String(S.frac)); } }, 'S⇔D  fraction / decimal'));
    const head = el('div', { class: 'calchead' }, el('b', {}, 'Calculator'), el('span', { class: 'muted' }, 'degrees'),
      el('button', { type: 'button', class: 'btn small ghost', id: 'calcMin', 'aria-label': 'Make the calculator small', onclick: () => { S.min = !S.min; box.classList.toggle('min', S.min); } }, '–'),
      el('button', { type: 'button', class: 'btn small ghost', id: 'calcClose', 'aria-label': 'Close the calculator', onclick: () => { S.open = false; box.remove(); } }, '✕'));
    const box = el('div', { class: 'calc' + (S.min ? ' min' : ''), id: 'pcCalc', role: 'dialog', 'aria-label': 'Calculator', tabindex: '-1' }, head, el('div', { class: 'calcbody' }, scr, res, keys));
    if (S.x != null) Object.assign(box.style, { left: S.x + 'px', top: S.y + 'px', right: 'auto', bottom: 'auto' });
    head.addEventListener('pointerdown', ev => { if (ev.target.closest('button')) return; const r = box.getBoundingClientRect(), dx = ev.clientX - r.left, dy = ev.clientY - r.top; head.setPointerCapture(ev.pointerId);
      const mv = e => { S.x = Math.max(0, Math.min(innerWidth - r.width, e.clientX - dx)); S.y = Math.max(0, Math.min(innerHeight - 40, e.clientY - dy)); Object.assign(box.style, { left: S.x + 'px', top: S.y + 'px', right: 'auto', bottom: 'auto' }); };
      const up = () => { head.removeEventListener('pointermove', mv); head.removeEventListener('pointerup', up); }; head.addEventListener('pointermove', mv); head.addEventListener('pointerup', up); });
    box.addEventListener('keydown', e => { const m = { Enter: '=', '=': '=', Backspace: 'DEL', Escape: 'AC', '*': '×', '/': '÷', '^': '^' }[e.key] || (/^[\d.+\-()%]$/.test(e.key) ? e.key : null); if (!m || e.target.closest('input,textarea')) return; e.preventDefault(); put(m); });
    S.open = true; draw(); return box;
  }
  async function viewPcExam(id) {
    const m = $main(); if (isGuest()) { m.append(guestWall('Sign up free to sit a Progress Check paper')); return; }
    let P; try { P = (await Backend.paper('get', { id, learnerId: st.id })).paper; } catch (x) { m.append(el('section', { class: 'card' }, el('h2', {}, 'This paper is not open for you'), el('p', {}, x && x.code === 'not_enrolled' ? 'Progress Check papers are part of the course for this stage.' : errText(x)), el('a', { class: 'btn small', href: '#pc' }, '← Progress Check'))); return; }
    const dk = 'pc' + id, draft = fdLoad(dk) || { answers: {}, ts: Date.now() }, save = () => fdSave(dk, draft);
    const title = `${P.title} · Progress Check`, nQ = pcGroups(P.items).length;
    if (!UI.testOn || UI.examKey !== 'P' + id) {
      UI.testOn = false;
      m.append(examIntro({ title, n: nQ, max: P.max, minutes: P.minutes, secs: paperSecs(P.items), passTxt: '50%', resume: draft.deadline > Date.now(),
        extra: [`${P.note || 'A Camday paper.'} The whole paper is on one page, like the printed test. Every part is marked when you hand in, and you then see the mark scheme.`,
          ...(P.items.some(q => q.listen) ? ['Turn your sound on first. You can play each recording twice; its words are shown after you hand in.'] : []), ...(P.items.some(q => q.type === 'para') ? ['Your writing gets one mark for each point of the task. A teacher or parent can check the English with the model answer.'] : [])],
        start: async ev => { ev.currentTarget.disabled = true; try { const c = await Backend.paper('start', { id, learnerId: st.id }); sitting(draft, { fresh: c.fresh, deadline: Number(c.deadline) - Date.parse(c.now) + Date.now() }); save(); UI.testOn = true; UI.examKey = 'P' + id; render(); }
          catch (x) { ev.currentTarget.disabled = false; modal('Could not open the paper', errText(x), [{ t: 'OK', cls: 'primary' }]); } } }));
      return;
    }
    paperRoom({ key: id, P, title, badge: 'PROGRESS CHECK', draft, save, seed: st.id + 'P' + id,
      submit: async (answers, clientKey, meta) => { await Backend.paper('submit', { id, learnerId: st.id, answers, clientKey, meta }); try { localStorage.removeItem(fdKey(dk)); } catch (e) { } },
      done: () => go('pcr-' + id),
      quit: async () => { try { await Backend.paper('quit', { id, learnerId: st.id }); } catch (e) { } try { localStorage.removeItem(fdKey(dk)); } catch (e) { } go('pc-' + pcKey(P)); } });   // back to this paper's stage, not the learner's current one
  }
  // The exam room shared by Check Progress and the End of Unit Test (content/private/align/eut-design.md): the whole paper on one page,
  // question numbers and [marks], Save for later (flag for review), the Questions drawer, Notes, Words, Bigger text, Periodic Table / Calculator,
  // the clock, autosave, the hand-in check. X: { key (notes, calculator), P: { id, subject, number, calculator?, tag?, line?, max, minutes, items }, title, badge,
  // draft, save, seed, submit(answers, clientKey, meta), done(), quit?() } – the caller keeps its own data, start/submit calls and result screens.
  function paperRoom(X) {
    const { P, draft, save, title } = X, id = X.key, m = $main();
    const route = location.hash.slice(1);
    if (!Guard.on || Guard.route !== route) { if (draft.inRoom) { draft.leaves = (draft.leaves || 0) + 1; (draft.leaveLog = draft.leaveLog || []).push({ kind: 'reopened', at: new Date().toISOString() }); }
      draft.inRoom = true; save(); guardOn(route, draft, save); if ((draft.leaves || 0) > 0 && draft.leaves < EXAM_MAX_LEAVES) setTimeout(() => leaveWarn(draft), 50); }
    const clock = el('span', { class: 'examclock', id: 'examClock', role: 'timer', 'aria-live': 'off' }), saved = el('span', { class: 'muted', 'aria-live': 'polite' });
    subbar('', el('span', { class: 'ttl' }, title), el('span', { class: 'exam-badge' }, X.badge), clock);
    let warned = false, done = false;
    const answered = q => { const r = draft.answers[q.id]; return r != null && r !== '' && !(Array.isArray(r) && !r.some(x => x != null && String(x).trim() !== '')) && !(r && typeof r === 'object' && !Array.isArray(r) && 'v' in r && !String(r.v).trim()); };
    const prog = el('div', { class: 'exprog', role: 'progressbar', 'aria-label': 'Parts answered', 'aria-valuemin': '0', 'aria-valuemax': String(P.items.length) }, el('i'), el('span'));
    const drawProg = () => { const n = P.items.filter(answered).length; prog.firstChild.style.width = (n / P.items.length * 100) + '%'; prog.lastChild.textContent = `${n} of ${P.items.length} parts answered`; prog.setAttribute('aria-valuenow', String(n)); };
    const N = pcNotes(), drawer = el('aside', { class: 'pcdrawer', id: 'pcDrawer', hidden: true, 'aria-live': 'polite' });
    const openDrawer = (title, body, cls) => { drawer.className = 'pcdrawer' + (cls ? ' ' + cls : ''); drawer.innerHTML = ''; drawer.append(el('div', { class: 'pcdhead' }, el('b', {}, title), el('button', { class: 'btn small ghost', type: 'button', 'aria-label': 'Close', onclick: () => { drawer.hidden = true; } }, 'Close')), body); drawer.hidden = false; };
    const wordsList = () => { const mine = N.words.filter(w => w.paper === id); return mine.length ? el('ul', { class: 'pcwords' }, ...mine.map(w => el('li', {}, el('b', {}, w.w), w.ctx ? el('small', {}, w.ctx) : null,
      el('button', { class: 'btn small ghost', type: 'button', 'aria-label': 'Remove ' + w.w, onclick: () => { N.words.splice(N.words.indexOf(w), 1); pcNotesSave(N); drawTools(); showWords(); } }, 'Remove')))) : el('p', { class: 'muted' }, 'No words yet. Select a word in the paper and press "Save word", or type it here.'); };
    const addWord = (w, ctx) => { w = String(w || '').trim().replace(/^[^\w]+|[^\w]+$/g, '').slice(0, 40); if (!w || N.words.some(x => x.paper === id && x.w.toLowerCase() === w.toLowerCase())) return false;
      N.words.push({ w, ctx: String(ctx || '').trim().slice(0, 160), paper: id, at: Date.now() }); pcNotesSave(N); drawTools(); return true; };
    const showWords = () => { const inp = el('input', { type: 'text', id: 'pcWordIn', placeholder: 'Type a word to learn', maxlength: '40' });
      openDrawer('My words', el('div', {}, el('form', { class: 'pcwordadd', onsubmit: ev => { ev.preventDefault(); if (addWord(inp.value)) { inp.value = ''; showWords(); } } }, inp, el('button', { class: 'btn small primary', type: 'submit' }, 'Save')), wordsList())); };
    const savedN = () => Object.values(N.qs).filter(x => x.paper === id).length;
    // the dock: always on screen (right edge on a computer, bottom bar on a phone), so no tool needs scrolling to
    const dock = el('nav', { class: 'pcdock', id: 'pcDock', 'aria-label': 'Exam tools' });
    const answeredPart = q => { const r = draft.answers[q.id]; return r != null && r !== '' && !(Array.isArray(r) && !r.some(x => x != null && String(x).trim() !== '')); };
    const jump = q => { const t = document.getElementById('pcp-' + q.id); if (t) { t.scrollIntoView({ behavior: 'smooth', block: 'center' }); const f = t.querySelector('input,textarea'); if (f) setTimeout(() => f.focus({ preventScroll: true }), 400); } if (window.innerWidth < 700) drawer.hidden = true; };
    // compact picker: one small tile per part, two questions to a row; a single-part question shows its number, not a tick
    const showNav = () => { const n = P.items.filter(answeredPart).length;
      openDrawer('Questions', el('div', {}, el('p', { class: 'pcnavsum' }, el('b', {}, String(n)), ` of ${P.items.length} parts answered`, el('span', { class: 'pcnavbar' }, el('i', { style: `width:${n / P.items.length * 100}%` }))),
        el('div', { class: 'pcnav' }, ...pcGroups(P.items).map(g => el('div', { class: 'pcnavq' + (g.parts.every(answeredPart) ? ' done' : '') }, el('b', {}, String(g.qn)),
          ...g.parts.map(q => el('button', { type: 'button', class: (answeredPart(q) ? 'ans' : '') + (N.qs[q.id] ? ' saved' : ''), 'aria-label': `Question ${q.qn}${g.parts.length > 1 ? '(' + q.part + ')' : ''}${answeredPart(q) ? ', answered' : ''}${N.qs[q.id] ? ', saved for later' : ''}`, onclick: () => jump(q) }, g.parts.length > 1 ? q.part : '•'))))),
        el('p', { class: 'pcnavkey' }, el('span', {}, el('i', { class: 'ans' }), 'answered'), el('span', {}, el('i', { class: 'saved' }), 'saved'), el('span', {}, el('i'), 'not yet'))), 'pcdnav'); };
    const showNotes = () => { const ta = el('textarea', { id: 'pcNotesPad', rows: 10, placeholder: 'Rough work and notes. This is not marked and is deleted when you hand in.' }); ta.value = draft.notes || '';
      ta.oninput = () => { draft.notes = ta.value; save(); }; openDrawer('Rough notes', ta); setTimeout(() => ta.focus(), 50); };
    let big = (() => { try { return localStorage.getItem('atomic.pcbig') === '1'; } catch (e) { return false; } })();
    const PCI = { nav: '<rect x="4" y="4" width="6" height="6" rx="1.5"/><rect x="14" y="4" width="6" height="6" rx="1.5"/><rect x="4" y="14" width="6" height="6" rx="1.5"/><rect x="14" y="14" width="6" height="6" rx="1.5"/>',
      pt: '<rect x="3" y="4" width="5" height="5" rx="1"/><rect x="16" y="4" width="5" height="5" rx="1"/><rect x="3" y="10" width="5" height="5" rx="1"/><rect x="9.5" y="10" width="5" height="5" rx="1"/><rect x="16" y="10" width="5" height="5" rx="1"/><path d="M5 18h14"/>',
      words: '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5z"/><path d="M20 5.5A1.5 1.5 0 0 0 18.5 4H13v16h5.5a1.5 1.5 0 0 0 1.5-1.5z"/>',
      notes: '<path d="M15 4l5 5L9 20H4v-5z"/><path d="M13 6l5 5"/>', big: '<path d="M3 19L8.5 5 14 19M5 14.5h7"/><path d="M15 19l3-8 3 8M16 16.5h4"/>', leave: '<path d="M10 6L4 12l6 6M4 12h11a5 5 0 0 1 5 5v1"/>' };
    PCI.calc = '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h1M12 12h1M16 12h0M8 16h1M12 16h1M16 16h0"/>'; PCI.tools = '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>'; PCI.pt = '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M9 10v9M15 10v9"/>';
    const pcSvg = ic => { const t = el('span', { class: 'pcdi' }); t.innerHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${PCI[ic]}</svg>`; return t; };
    // one Tools button; the list opens above it, and picking a tool closes the list
    let toolsOpen = false; const setTools = v => { toolsOpen = v; dock.classList.toggle('open', v); const f = document.getElementById('pcTools'); if (f) f.setAttribute('aria-expanded', String(v)); };
    const dockBtn = (idn, ic, label, on, extra, cls, hint) => el('button', { type: 'button', id: idn, class: 'pcdbtn t-' + ic + (cls || ''), role: 'menuitem', onclick: () => { setTools(false); on(); } }, pcSvg(ic), el('span', { class: 'pcdl' }, label, hint ? el('small', {}, hint) : null), extra || null);
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && toolsOpen) setTools(false); else if (e.key === 'Escape' && !drawer.hidden && !e.target.closest('#pcCalc')) drawer.hidden = true; });
    document.addEventListener('click', e => { if (toolsOpen && !dock.contains(e.target)) setTools(false); });
    const calcHost = el('div', { class: 'calchost' }); if ((ExamTools.calcAllowed(P) || P.calculator) && UI.calc && UI.calc.id === id && UI.calc.open) calcHost.append(calcPanel(id));   // reopened after a re-render with its working kept
    const drawTools = () => { dock.innerHTML = ''; const nW = N.words.filter(w => w.paper === id).length, menu = el('div', { class: 'pcmenu', role: 'menu', 'aria-label': 'Exam tools' });
      menu.append(dockBtn('pcNav', 'nav', 'Questions', showNav, savedN() ? el('em', { id: 'pcSavedN' }, String(savedN())) : null, ''));
      if (P.subject === 'Science') menu.append(dockBtn('pcPeriodic', 'pt', 'Periodic table', () => openDrawer('Periodic Table', periodicTable(drawer), 'pcdpt'), null, '', '118 elements'));
      if (P.subject === 'Mathematics' || P.calculator) { const ok = ExamTools.calcAllowed(P) || !!P.calculator, cb = dockBtn('pcCalcBtn', 'calc', 'Calculator', () => { if (!document.getElementById('pcCalc')) calcHost.append(calcPanel(id)); document.getElementById('pcCalc').focus(); }, null, '', ok ? 'Allowed in this paper' : `Not allowed in Paper ${P.number || 1}`);
        cb.disabled = !ok; menu.append(cb); }
      menu.append(dockBtn('pcWords', 'words', 'My words', showWords, nW ? el('em', {}, String(nW)) : null, ''), dockBtn('pcNotes', 'notes', 'Notes', showNotes, null, ''),
        Object.assign(dockBtn('pcBig', 'big', big ? 'Normal text' : 'Bigger text', () => { big = !big; try { localStorage.setItem('atomic.pcbig', big ? '1' : '0'); } catch (e) { } sheet.classList.toggle('pcbig', big); drawTools(); }, null, big ? ' on' : ''), { ariaPressed: String(big) }),
        X.quit ? dockBtn('pcQuitTop', 'leave', 'Leave the paper', () => quit(), null, '') : '');
      const fab = el('button', { type: 'button', id: 'pcTools', class: 'pcfab', 'aria-haspopup': 'menu', 'aria-expanded': String(toolsOpen), onclick: e => { e.stopPropagation(); setTools(!toolsOpen); } }, pcSvg('tools'), el('span', {}, 'Tools'), savedN() + nW ? el('em', {}, String(savedN() + nW)) : null);
      dock.append(menu, fab); dock.classList.toggle('open', toolsOpen); };
    drawTools();
    const sheet = pcSheet(P, (q, host) => { if (q.teacher) host.append(el('p', { class: 'muted pcteach' }, q.type === 'para' ? 'Written paragraph: checked against the mark scheme, a teacher marks it if needed.' : 'Marked by a Camday marker.'));   // Unit Test written answers (Check Progress has none)
      QE.renderBody(q, host, { seed: X.seed, resp: draft.answers[q.id], onChange: r => { draft.answers[q.id] = r; draft.ts = Date.now(); save(); saved.textContent = 'Saved ' + new Date().toLocaleTimeString(); drawProg(); } });
      host.querySelectorAll('textarea:not(.para)').forEach(x => { x.placeholder = 'Write your answer here'; }); host.querySelectorAll('input[type=text]:not([placeholder])').forEach(x => { x.placeholder = ' '; });   // lets CSS tell empty boxes from written ones
      const on = () => !!N.qs[q.id], b = el('button', { class: 'pcsave' + (on() ? ' on' : ''), type: 'button', 'data-save': q.id, 'aria-pressed': String(on()) });
      const draw = () => { b.className = 'pcsave' + (on() ? ' on' : ''); b.setAttribute('aria-pressed', String(on())); b.textContent = on() ? '★ Saved for later' : '☆ Save for later'; }; draw();
      b.onclick = () => { if (on()) delete N.qs[q.id]; else N.qs[q.id] = { paper: id, at: Date.now() }; pcNotesSave(N); draw(); drawTools(); }; host.append(b); },
      q => examDeck(q.listen, pcAudio(P, q.listen), draft, save, `${q.listen.set ? q.listen.set + ' ' : ''}Read the questions before you play the recording.`));
    // select a word in the paper → "Save word"
    const pick = el('button', { class: 'btn small primary pcpick', id: 'pcPick', type: 'button', hidden: true }, 'Save word');
    const onSel = () => setTimeout(() => { const sel = window.getSelection(), w = sel ? String(sel).trim() : '';
      if (!w || w.length > 40 || /\s{2,}|\n/.test(w) || (sel.anchorNode && sel.anchorNode.parentElement && sel.anchorNode.parentElement.closest('input,textarea'))) { pick.hidden = true; return; }
      const r = sel.getRangeAt(0).getBoundingClientRect(); pick.style.left = Math.max(8, r.left + window.scrollX) + 'px'; pick.style.top = (r.bottom + window.scrollY + 6) + 'px'; pick.hidden = false;
      pick.onclick = () => { const ctx = sel.anchorNode && sel.anchorNode.parentElement ? sel.anchorNode.parentElement.textContent : ''; if (addWord(w, ctx)) toast(`“${w}” saved to My words`); pick.hidden = true; sel.removeAllRanges(); }; }, 0);
    sheet.addEventListener('mouseup', onSel); sheet.addEventListener('touchend', () => setTimeout(onSel, 350));   // phones: the selection settles after the long press
    async function send(reason) {
      if (UI.submitting) return; UI.submitting = true; reason = typeof reason === 'string' ? reason : 'student';
      draft.key = draft.key || (crypto.randomUUID ? crypto.randomUUID() : String(Date.now()) + Math.random()); save();
      const wait = modal('Marking…', 'Please keep this page open.', []);
      try { clearInterval(timer); guardOff(); pick.remove(); if (window.Primary) Primary.stop(); await X.submit(draft.answers, draft.key, { leaves: draft.leaves || 0, auto: reason !== 'student', reason });
        UI.testOn = false; UI.examKey = null; wait(); X.done(); }
      catch (x) { wait(); guardOn(route, draft, save); Guard.submit = r => send(r); modal('Could not hand in', errText(x) + ' Your answers are saved on this device – try again.', [{ t: 'OK', cls: 'primary' }]); }
      finally { UI.submitting = false; }
    }
    Guard.submit = r => send(r); if ((draft.leaves || 0) >= EXAM_MAX_LEAVES) setTimeout(() => send('leaves'), 50);
    const quit = () => modal('Leave the paper?', 'Your answers will not be marked and will be deleted. Next time you start this paper again from the beginning, with the full time.', [{ t: 'Stay in the exam', cls: 'ghost' }, { t: 'Leave the paper', cls: 'danger', on: async () => {
      clearInterval(timer); guardOff(); pick.remove(); if (window.Primary) Primary.stop(); UI.testOn = false; UI.examKey = null; await X.quit(); } }]);
    const finish = timeUp => { if (timeUp) { modal('Time is up', 'Your paper is being handed in now.', []); setTimeout(() => { document.querySelectorAll('.modal-bg').forEach(b => b.remove()); send('time'); }, 900); return; }
      const blank = P.items.filter(q => !answered(q)).length;
      modal('Hand in your paper?', blank ? `${blank} part${blank > 1 ? 's are' : ' is'} not answered and ${mmss(draft.deadline - Date.now())} is left. Hand in now?` : 'After you hand in you will see your marks and the mark scheme.', [{ t: 'Go back', cls: 'ghost' }, { t: 'Hand in', cls: 'primary', on: send }]); };
    const tick = () => { const left = draft.deadline - Date.now(); clock.textContent = '⏱ ' + mmss(left) + ' left'; clock.classList.toggle('warn', left < 5 * 60000); clock.classList.toggle('crit', left < 60000);
      if (left < 5 * 60000 && !warned) { warned = true; toast('5 minutes left – check your answers.'); } if (left <= 0 && !done) { done = true; clearInterval(timer); finish(true); } };
    clearInterval(timer); timer = setInterval(tick, 1000); tick(); drawProg();
    document.querySelectorAll('.pcpick').forEach(x => x.remove()); document.body.append(pick); sheet.classList.toggle('pcbig', big); m.append(prog, dock, drawer, calcHost, sheet, el('div', { class: 'pcend' }, el('p', { class: 'muted' }, 'End of paper. ', saved), el('span', { class: 'btnrow', style: 'margin:0' }, X.quit ? el('button', { class: 'btn ghost', type: 'button', id: 'pcQuit', onclick: quit }, 'Leave the paper') : null, el('button', { class: 'btn primary big', type: 'button', id: 'submitTest', onclick: () => finish(false) }, 'Finish and hand in'))));
  }
  // printed graph part: an empty square grid with the axes and their numbers, to plot on by hand
  function pcGrid(q) {
    const X = q.x, Y = q.y, nx = Math.round((X.max - X.min) / X.step), ny = Math.round((Y.max - Y.min) / Y.step), c = Math.min(28, 420 / Math.max(nx, ny));
    const yv = j => +(Y.min + j * Y.step).toFixed(3), L = Math.max(40, Math.max(...[0, ny].map(j => String(yv(j)).length)) * 6.6 + 12), T = 24;   // room for the widest y number and the y-axis title
    const kx = GradeCore.tickEvery(c, [X.min, X.max]), ky = GradeCore.tickEvery(c, [], 11, true), W = nx * c + L + 20, H = ny * c + T + 40;
    const px = v => L + (v - X.min) / X.step * c, py = v => T + (Y.max - v) / Y.step * c; let g = '';
    for (let i = 0; i <= nx; i++) { const v = +(X.min + i * X.step).toFixed(3), x = px(v); g += `<line x1="${x}" y1="${T}" x2="${x}" y2="${py(Y.min)}" stroke="${i === 0 || v === 0 ? '#222222' : '#CACACA'}"/>` + (i % kx ? '' : `<text x="${x}" y="${py(Y.min) + 16}" text-anchor="middle" font-size="11">${v}</text>`); }
    for (let j = 0; j <= ny; j++) { const v = yv(j), y = py(v); g += `<line x1="${L}" y1="${y}" x2="${px(X.max)}" y2="${y}" stroke="${j === 0 || v === 0 ? '#222222' : '#CACACA'}"/>` + (j % ky ? '' : `<text x="${L - 6}" y="${y + 4}" text-anchor="end" font-size="11">${v}</text>`); }
    const box = el('div', { class: 'pcgrid' }); box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" width="${W}" role="img" aria-label="Grid to plot on">${g}<text x="${px(X.max)}" y="${py(Y.min) + 34}" text-anchor="end" font-size="12">${X.label || 'x'}</text><text x="${L}" y="${T - 10}" font-size="12">${Y.label || 'y'}</text></svg>`; return box;
  }
  // what the learner wrote, as text, for the mark scheme page
  function pcSaid(q, r) {
    if (r == null || r === '') return '—';
    switch (q.type) {
      case 'mcq': return (q.options[r] || {}).t || '—';
      case 'multi': return (r || []).map(i => (q.options[i] || {}).t).filter(Boolean).join(' • ') || '—';
      case 'cloze': { const a = GradeCore.gapsTyped(q, r); return Array.from({ length: q.n || (q.blanks || a).length }, (_, i) => a[i] || '…').join(' / '); }
      case 'num': return r && r.v != null && String(r.v).trim() ? `${r.v}${(u => u && u !== '×' ? ' ' + u : '')(r.u || q.unit)}` : '—';
      case 'match': return Object.entries(r || {}).map(([l, x]) => `${l} → ${x}`).join('; ') || '—';
      case 'order': return (r || []).join(' → ') || '—';
      case 'table': return GradeCore.tableText(q.rows || [], (c, i, j) => c && c.blank ? ((r || {})[i] || {})[j] || '…' : null);
      case 'graph': return (r.pts || []).map(p => `(${p[0]}, ${p[1]})`).join(' ') || '—';
      case 'steps': return [].concat(r.w || []).filter(x => String(x).trim()).concat(r.v != null && String(r.v).trim() ? ['Answer: ' + r.v] : []).join('  →  ') || '—';
      case 'grid': return (q.rows || []).map((row, i) => `${row.l}: ${[].concat((r || [])[i] || []).filter(Boolean).join(' ') || '…'}`).join('; ');   // Unit Test grids (Check Progress has none)
      default: return String(r);
    }
  }
  // Download: the question paper (anyone who may sit it) or the mark scheme (only after one hand-in: the keys come from the
  // server's `result`, never sooner). Printed through the browser's "Save as PDF", with a copy line on every page.
  async function viewPcPrint(id, ms, P0) {   // P0: a paper already in hand (the Unit Test), printed the same way
    const m = $main(); let P = P0, R, ut = !!P0; if (ut) id = P0.id + '-' + P0.number;
    const pcp = ut && P0.kind === 'pcp', eou = ut && (P0.kind === 'eou' || pcp), eouName = pcp ? 'Progress Check' : 'End of Unit Test', young = pcp || ut && P0.young;   // both: a paper in sections with a separate answer key (CamDocs.eouSheet); young: large print for Stages 1–2
    try { if (ut) { } else if (ms) { R = await Backend.paper('result', { id, learnerId: st.id }); P = R.paper; } else P = (await Backend.paper('get', { id, learnerId: st.id })).paper; }
    catch (x) { m.append(el('section', { class: 'card', id: 'pcPrintNo' }, el('h2', {}, ms ? 'The mark scheme is not open yet' : 'This paper is not open for you'),
      el('p', {}, ms ? 'The mark scheme opens after you have sat this paper once. Sit it first, then download the mark scheme.' : 'Progress Check papers are part of your course plan.'),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn small primary', href: '#pcx-' + id }, 'Sit the paper'), el('a', { class: 'btn small', href: '#pc' }, 'All papers')))); return; }
    // Listening is sat on the platform only, never on paper (owner 23 Dec 2026): the printed paper and mark scheme leave its questions out
    const heard = ut ? [] : P.items.filter(q => P.items.some(x => x.listen && x.qn === q.qn)), hmk = heard.reduce((t, q) => t + q.pts, 0);
    if (heard.length) P = { ...P, max: P.max - hmk, items: P.items.filter(q => !heard.includes(q)) };
    // anti-copy (same as the worksheets): the verification box on the front page, the code and copy line in every page footer, a faint brand mark
    const L = wsLearner(), ck = `atomic.pcdl.${st.id}.${id}${ms ? '.ms' : ''}`; let serial = 1; try { serial = Number(localStorage.getItem(ck) || 0) + 1; localStorage.setItem(ck, String(serial)); } catch (e) { }
    const info = Paper.copyInfo(`${ut && !pcp ? 'UT' : 'PC'}-${id}${ms ? '-MS' : ''}`, L, serial); Backend.track(ms ? 'pc_ms_download' : ut && !pcp ? 'ut_paper_download' : 'pc_paper_download', { learner: st.id, paper: id, code: info.code, copy: info.serial });
    const copy = `Issued to ${info.name} (${info.lid}) · ${info.when} · Copy #${info.serial}`;
    let body;
    if (eou) {
      await CamDocs.ready(); await CamDocs.preload(P.sections.flatMap(x => x.qs.flatMap(q => [q.fig, ...q.parts.map(p => p.fig)])));
      body = el('article', { class: 'pcsheet' + (ms ? ' pcms' : ''), id: 'pcSheet', 'data-maths': '1' }, ...(ms ? [CamDocs.eouKey(P, P.key || {})] : [...CamDocs.eouSheet(P), el('p', { class: 'pctotal', style: 'text-align:center;margin-top:8mm' }, 'END OF TEST')]));
      if (!ms && (young || !Core.IS_MATHS)) body.querySelectorAll('.pcprompt').forEach(x => { if (/[☐▭]/.test(x.textContent)) x.innerHTML = x.innerHTML.replace(/☐/g, '<i class="cd-wbox"></i>').replace(/▭/g, '<i class="cd-wbox long"></i>'); });   // a big box to write in
    } else if (ut) {   // Unit Test items carry drawn figures, options, grids and tables: the worksheet's paper renderer (web/docs.js) draws each one
      await CamDocs.ready(); await CamDocs.preload(P.items.map(q => q.fig));
      body = el('article', { class: 'pcsheet', id: 'pcSheet', 'data-maths': pcMaths(P) }, ...P.items.map(q => CamDocs.question({ ...q, ...q.share }, q.qn + (q.part ? ` (${q.part})` : ''), Core.IS_MATHS)));
    } else if (!ms) body = pcSheet(P, (q, host) => {   // write-on lines like the printed paper
      if (q.type === 'cloze') { let i = 0; host.append(el('p', { class: 'pcclozep' }, ...String(q.text).split(/(\{\d+\})/).map(t => /^\{\d+\}$/.test(t) ? el('span', { class: 'pcgap' }, '') : t))); i++; }
      else if (q.type === 'table') host.append(el('table', { class: 'pcmstab pcfill' }, el('thead', {}, el('tr', {}, ...q.head.map(h => el('th', {}, h)))), el('tbody', {}, ...q.rows.map(r => el('tr', {}, ...r.map(c => el('td', {}, c && c.blank ? '' : String(c))))))));
      else if (q.type === 'graph') host.append(pcGrid(q));
      else if (q.type === 'order') host.append(el('p', {}, q.items.join(',   ')), el('div', { class: 'pclines' }, el('i')));
      else host.append(el('div', { class: 'pclines' }, ...Array.from({ length: q.type === 'para' ? Math.max(6, Math.ceil((q.minWords || 40) / 7) + 2) : q.type === 'explain' || q.type === 'steps' ? Math.max(2, q.pts + 1) : 1 }, () => el('i'))));
    });
    else { const res = R.result; body = el('article', { class: 'pcsheet pcms', id: 'pcSheet', 'data-maths': pcMaths(P) }, el('header', { class: 'pccover' }, el('div', {}, el('span', { class: 'pctag sci' }, 'MARK SCHEME'), el('b', {}, P.subject),
        el('span', {}, `Stage ${Core.stageNo(P.stage)} · ${pcName(P)}`)), el('div', { class: 'pccover-r' }, pcLevel(P.level), el('span', { class: 'pcchip' }, `${P.max} marks`))),
      el('table', { class: 'pcmstab' }, el('thead', {}, el('tr', {}, el('th', {}, 'Question'), el('th', {}, 'Answer'), el('th', {}, 'Marks'), el('th', {}, 'Guidance'))),
        el('tbody', {}, ...P.items.map(q => { const s = res.scheme[q.id] || {};   // a pattern-only answer shows its model answer
          return el('tr', {}, el('td', {}, `${q.qn}${q.part ? '(' + q.part + ')' : ''}`), el('td', { class: 'pcwrote' }, q.type === 'para' ? s.model : s.answer || s.model || ''), el('td', {}, String(q.pts)), el('td', {}, q.type === 'para' ? ['One mark for each point: ' + (s.hits || []).map(h => h[0]).join('; ') + '.', s.reason || ''].filter(Boolean).join(' ') : [s.answer && s.model && s.model !== s.answer ? s.model : '', s.reason || ''].filter(Boolean).join(' · '))); }))),
 ); }
    body.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
    // printed like an exam paper: a front page with name lines, instructions and information, then [Total: n] after each question
    const tag = eou ? `${P.subject} · Stage ${Core.stageNo(P.stage)} · ${P.line} · ${eouName}` : ut ? `${P.subject} · Stage ${Core.stageNo(P.stage)} · ${P.line}` : `${P.subject} · Stage ${Core.stageNo(P.stage)} · ${pcName(P)} (${P.level === 'hard' ? 'Hard' : 'Normal'})`, doc = eou ? 'Camday ' + eouName : ut ? 'Camday Unit Test' : 'Camday Progress Check';
    if (!ms && !ut) pcGroups(P.items).forEach(g => { const qe = body.querySelector('#pcq' + g.qn); if (qe) qe.querySelector('.pcqbody').append(el('p', { class: 'pctotal' }, `[Total: ${g.parts.reduce((t, q) => t + q.pts, 0)}]`)); });
    // the front page and the document foot come from CamDocs (web/docs.js): one builder for Check Progress papers and the lesson worksheets
    const front = CamDocs.paperFront({ kind: ms ? (eou ? 'ANSWER KEY' : 'MARK SCHEME') : eou ? eouName.toUpperCase() : ut ? 'UNIT TEST' : 'PROGRESS CHECK', code: info.code, title: P.subject, sub: eou ? `Stage ${Core.stageNo(P.stage)} · ${P.line}${pcp ? (P.level === 'hard' ? ' · Hard' : ' · Normal') : ' · End of Unit Test'}${ms ? ' · Answer key' : ''}` : ut ? `Stage ${Core.stageNo(P.stage)} · ${P.line}` : `Stage ${Core.stageNo(P.stage)} · ${pcName(P)} · ${P.level === 'hard' ? 'Hard' : 'Normal'}${ms ? ' · Mark scheme' : ''}`,
      time: ms ? `Maximum mark: ${P.max}` : `${hmk ? Math.round(P.minutes * P.max / (P.max + hmk)) : P.minutes} minutes`, names: !ms, copy,
      box: ms ? [['HOW TO USE THIS MARK SCHEME', ['Award one mark for each marking point, up to the marks shown for the part.', 'Accept answers that mean the same as the answer given, and small spelling mistakes.', 'Answers separated by / are different ways to earn the same mark.']]]
        : young ? [['FOR THE LEARNER', ['Answer all the questions.', 'Write or draw your answers on this paper.', 'You need a pencil, a rubber and coloured pencils.', ...(pcp ? [] : ['A star ★ means: think a little more.'])]], ['FOR THE ADULT', ['You may read the questions aloud. Please do not explain the answers.', `The total mark is ${P.max}. The marks are in brackets [ ]. The answer key is a separate file.`]]]
        : !ut && pcEng(P) ? [['INSTRUCTIONS', ['Answer all the questions.', 'Write your answers in the spaces on the paper.', 'You may not use a dictionary.', 'Check your spelling, capital letters and full stops at the end.']], ['INFORMATION', [...(hmk ? [`The Listening section (${hmk} marks) is not on this paper. Do it on camday.academy: open this paper in the exam room.`] : []), `The total mark for the sections on this paper is ${P.max}.`, 'The number of marks for each question or part question is shown in brackets [ ].']]]
        : [['INSTRUCTIONS', ['Answer all the questions.', 'Write your answers in the spaces on the paper.', eou ? 'Questions are grouped by skill (A, B, C…). The last question in each part, marked ★, is a harder thinking question. Show all your working.' : 'Show your working for any calculation.', ut && !P.calculator ? 'You may use a ruler. Do not use a calculator.' : 'You may use a calculator and a ruler.']], ['INFORMATION', [`The total mark for this paper is ${P.max}.`, 'The number of marks for each question or part question is shown in brackets [ ].']]] });
    const foot = CamDocs.paperFoot({ line: `${doc} · ${tag}${ms ? ' · Mark scheme' : ''}`, codeLine: `Code ${info.code} · ${copy}`, code: info.code });
    // the faint brand mark and the two side lines on every printed sheet (fixed elements repeat on each sheet only straight under <body>)
    document.querySelectorAll('body > .pcsec').forEach(x => x.remove()); document.body.append(el('div', { class: 'pcsec', html: Paper.watermark() + Paper.edges(info.code) }));
    if (young && !ms) front.append(foot);   // the front page has room; alone after the last question it would cost a sheet
    body = el('div', { class: 'pcprint' + (ms ? ' ms' : '') + (!ut && pcEng(P) ? ' eng' : '') + (young ? ' young' + (Core.levelOf(pcp ? P.course : P.stage) === 1 ? ' s1' : '') : '') }, front, body, young && !ms ? null : foot);
    Paper.guard(body, () => document.getElementById('pcPrintGo').click());
    // every printed page: the document line and the code at the foot, page x of y (CSS page margin boxes, set for this copy)
    const q = t => '"' + String(t).replace(/["\\]/g, '') + '"', pageCss = el('style', { id: 'pcPageCss' });
    pageCss.textContent = `@page pcpaper{@bottom-left{content:${q(`${doc} · ${eou ? `${P.subject} · Stage ${Core.stageNo(P.stage)} · ${P.line.split(' · ')[0]}` : tag}${ms ? ' · MS' : ''} · ${info.code} · Copy #${info.serial}`)};font:7.5pt Arial,sans-serif;color:#333;margin-left:14mm;width:160mm;white-space:nowrap}` +
      `@bottom-right{content:"Page " counter(page) " of " counter(pages);font:7.5pt Arial,sans-serif;color:#333;margin-right:14mm}}`;
    document.getElementById('pcPageCss')?.remove(); document.head.append(pageCss);
    m.append(el('div', { class: 'pcprintbar noprint' }, el('a', { class: 'btn small', href: ut && !pcp ? '#test' : '#pc-' + (pcp ? P.course : pcKey(P)) }, ut && !pcp ? '← Unit Test' : '← All papers'), eou ? el('a', { class: 'btn small', id: 'eouSwap', href: pcp ? (ms ? '#pcd-' : '#pcms-') + P.id : ms ? '#eou' : '#eouk' }, ms ? 'The paper' : 'Answer key') : null,
      el('button', { class: 'btn small primary', type: 'button', id: 'pcPrintGo', onclick: () => { document.body.classList.add('pc-print'); setTimeout(() => { try { window.print(); } catch (e) { } document.body.classList.remove('pc-print'); }, 80); } }, svgI('download', 16), ms ? (eou ? 'Download answer key (PDF)' : 'Download mark scheme (PDF)') : 'Download paper (PDF)'),
      el('small', { class: 'muted' }, 'Choose "Save as PDF" in the print window.')),
      body);
    if (eou && !ms) CamDocs.fitFigs(body);   // picture labels print at 9 pt or more, as on the worksheets (young learners read these papers)
  }
  async function viewPcResult(id, n) {
    document.querySelectorAll('.pcpick').forEach(x => x.remove()); const tok = UI.pcTok = (UI.pcTok || 0) + 1, m = $main(); let R; try { R = await Backend.paper('result', { id, learnerId: st.id, n: n || undefined }); } catch (x) { return go('pcx-' + id); }
    if (tok !== UI.pcTok || $main() !== m) return;
    const P = R.paper, res = R.result, a = R.attempt;
    m.append(el('nav', { class: 'crumb2' }, el('a', { href: '#tests' }, 'Tests & exams'), ' › ', el('a', { href: '#pc-' + pcKey(P) }, 'Progress Check'), ` › ${P.title}`));
    const byQ = pcGroups(P.items).map(g => ({ qn: g.qn, first: g.parts[0], got: g.parts.reduce((t, q) => t + ((res.per[q.id] || {}).pts || 0), 0), max: g.parts.reduce((t, q) => t + q.pts, 0) }));
    const stat = (icon, v, l) => el('div', { class: 'pcstat' }, svgI(icon, 18), el('b', {}, v), el('small', {}, l));
    m.append(el('section', { class: 'pcresult', id: 'pcResult' },
      el('div', { class: 'pcrhero' }, ring(res.pct, res.pct >= 50), el('div', {}, el('span', { class: 'pctag ' + String(P.subject).toLowerCase().slice(0, 3) }, `${P.subject.toUpperCase()} · STAGE ${Core.stageNo(P.stage)} · ${pcEng(P) ? pcName(P).toUpperCase() : 'PAPER ' + P.number}`),
        el('h2', { id: 'pcScore' }, `${+res.score.toFixed(2)}/${res.max} (${res.pct.toFixed(1)}%)`), el('p', { class: 'pcband' }, pcBand(res.pct)), leavesNote(a)),
        el('div', { class: 'pcstats' }, stat('clock', a.duration != null ? `${Math.floor(a.duration / 60)}:${String(a.duration % 60).padStart(2, '0')}` : '—', `of ${P.minutes} min`), stat('list-numbers', String(a.n), 'attempt'),
          stat('check', `${P.items.filter(q => (res.per[q.id] || {}).pts >= q.pts).length}/${P.items.length}`, 'parts full marks'))),
      el('h3', {}, 'Marks by question'), el('div', { class: 'pcqstrip' }, ...byQ.map(x => el('a', { href: '#pcr-' + id, class: 'pcqchip ' + (x.got >= x.max ? 'ok' : x.got > 0 ? 'part' : 'no'), onclick: ev => { ev.preventDefault(); const t = document.getElementById('pcq' + x.qn); if (t) t.scrollIntoView({ behavior: 'smooth', block: 'start' }); } }, el('b', {}, `Q${x.qn}`), el('small', {}, `${+x.got.toFixed(1)}/${x.max}`)))),
      el('h3', {}, 'Marks by area'), el('div', { class: 'pcareas' }, ...Object.entries(res.byObj).map(([o, b]) => { const pct = b.max ? b.got / b.max * 100 : 0;
        return el('div', { class: 'pcarea' + (pct < 50 ? ' low' : '') }, el('div', { class: 'pcarea-h' }, el('b', {}, PC_AREA[o] || o), el('small', {}, `${+b.got.toFixed(2)}/${b.max}`)), el('div', { class: 'pcbar' }, el('i', { style: `width:${Math.max(3, pct)}%` }))); })),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn small primary', href: '#pcx-' + id }, 'Sit this paper again'), el('a', { class: 'btn small', href: '#pcd-' + id }, 'Download paper'), el('a', { class: 'btn small', href: '#pcms-' + id }, 'Download MS'), el('a', { class: 'btn small', href: '#pc-' + pcKey(P) }, 'All papers'))));
    const boardBox = el('section', { class: 'pcboard', id: 'pcBoard', 'aria-live': 'polite' }, el('h2', {}, 'How you compare'), Loading.skeleton('lines')); m.append(boardBox);
    Backend.paper('board', { id, learnerId: st.id }).then(x => pcBoard(boardBox, x.board, P, st)).catch(() => boardBox.remove());
    const mine = (await pcMine()).filter(x => x.paper === id); if (mine.length > 1) m.append(el('section', { class: 'card', id: 'pcHistory' }, el('h2', { style: 'margin:0 0 8px' }, `Your attempts at this paper (showing attempt ${a.n})`), pcHistory(mine, [P])));
    const N = pcNotes(), savedQs = P.items.filter(q => N.qs[q.id]), words = N.words.filter(w => w.paper === id);
    if (savedQs.length || words.length) m.append(el('section', { class: 'card', id: 'pcNotes' },
      savedQs.length ? el('div', {}, el('h2', { style: 'margin:0 0 6px' }, 'Questions you saved for later'), el('div', { class: 'btnrow', style: 'flex-wrap:wrap' }, ...savedQs.map(q => { const p = res.per[q.id] || {};
        return el('a', { class: 'chip', href: '#pcr-' + id, onclick: ev => { ev.preventDefault(); const t = document.getElementById('pcp-' + q.id); if (t) t.scrollIntoView({ behavior: 'smooth', block: 'center' }); } }, `Question ${q.qn}${q.part ? '(' + q.part + ')' : ''} · ${+(p.pts || 0).toFixed(1)}/${q.pts}`); }))) : null,
      words.length ? el('div', {}, el('h2', { style: 'margin:12px 0 6px' }, 'My words from this paper'), el('ul', { class: 'pcwords' }, ...words.map(w => el('li', {}, el('b', {}, w.w), w.ctx ? el('small', {}, w.ctx) : null)))) : null));
    m.append(el('h2', { style: 'margin:18px 0 8px' }, 'Your paper with the mark scheme'), pcSheet(P, (q, host) => { const p = res.per[q.id] || { pts: 0, max: q.pts }, s = res.scheme[q.id] || {}, full = p.pts >= p.max, none = !p.pts;
      const typed = q.type === 'cloze' && s.hits ? GradeCore.gapsTyped(q, R.answers[q.id]) : null;   // each gap with its own tick
      host.append(el('div', { class: 'pcmark ' + (full ? 'ok' : none ? 'no' : 'part') }, el('div', {}, el('small', {}, 'Your answer'), typed ? el('p', { class: 'pcgaps' }, ...s.hits.map((h, i) => el('span', { class: h ? 'ok' : 'no' }, `${i + 1}. ${typed[i] || '…'} ${h ? '✓' : '✗'}`))) : el('p', { class: q.type === 'para' ? 'pcwrote' : null }, pcSaid(q, R.answers[q.id]))),
        el('b', { class: 'pcgot' }, `${+(p.pts || 0).toFixed(2)}/${p.max}`)),
        N.qs[q.id] ? el('span', { class: 'pcsave on' }, '★ Saved for later') : '',
        q.type === 'para' && s.hits ? el('div', { class: 'pcms' }, el('small', {}, s.off ? 'This writing is not about the task, so it gets no marks. Read the task again: what must you write about?' : 'One mark for each point'), el('ul', { class: 'pcpoints' }, ...s.hits.map(([t, h]) => el('li', { class: h ? 'ok' : 'no' }, `${h ? '✓' : '✗'} ${t}`))),
          el('small', {}, 'A model answer'), el('p', { class: 'pcwrote' }, s.model), s.reason ? el('p', { class: 'muted pcguide' }, s.reason) : null)
        : el('div', { class: 'pcms' }, el('small', {}, 'Mark scheme'), el('p', {}, s.answer || s.model || ''), s.answer && s.model && s.model !== s.answer ? el('p', { class: 'muted' }, s.model) : null, s.reason ? el('p', { class: 'muted pcguide' }, s.reason) : null)); },
      q => QE.listenDeck({ key: pcAudio(P, q.listen), title: q.listen.title, noSlow: true, lines: (res.scheme[q.id] || {}).lines, canShow: () => true, play: () => Primary.play(pcAudio(P, q.listen)), set: 'Listen again and read the words.' })));
  }

  /* ---------- word games (Stages 1–6, every subject): one player level, saved with the learner ---------- */
  function gameCtx() {
    const signed0 = () => !!(st && !isGuest()), lkey = () => 'atomic.games.v1' + (st ? '.' + st.id : '');
    const dflt = () => { const s = st ? Core.STAGE : 3; return { xp: 0, stage: s >= 1 && s <= 5 ? s : (s >= 11 && s <= 15) || (s >= 21 && s <= 25) ? Core.stageNo(s) : s >= 6 ? 5 : 3, subj: 'all', best: {}, words: {}, played: 0 }; };
    return { get signedIn() { return signed0(); }, get name() { return st ? st.alias || st.name : ''; }, go,
      load: () => { const signed = signed0(), lk = lkey(); let s = null; if (signed) s = (Core.S.states || {}).games; if (!s) { try { s = JSON.parse(localStorage.getItem(lk) || 'null'); } catch (e) { } } return Object.assign(dflt(), s || {}); },
      save: S => { const signed = signed0(), lk = lkey(); try { localStorage.setItem(lk, JSON.stringify(S)); } catch (e) { } if (signed) { Core.S.states = Core.S.states || {}; Core.S.states.games = S; Backend.saveProgress(st.id, 'games', S).catch(() => { }); } } };
  }
  // a lesson's key words as game words (Stages 1–6: the lesson word bank)
  function secGameWords(s) {
    const stg = Core.stageNo(Core.STAGE);
    if (!s || !Array.isArray(s.vocab) || s.vocab.length < 3 || stg > 5) return [];   // word games: Stages 1–5 only
    const subj = Core.IS_ESL ? 'english' : Core.IS_MATHS ? 'maths' : 'science';
    return s.vocab.filter(v => v.w && v.def).map(v => ({ id: `${subj[0]}${stg}-${String(v.w).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')}`, w: v.w, def: v.def, emoji: v.emoji || '📘', audio: v.audio || '', subj, stage: stg, topic: s.title }));
  }
  async function viewSecGames(sid) {
    const s = Core.sec(sid), m = $main(); if (!s) return go('home');
    const words = secGameWords(s); if (!words.length) return go('ex-' + R(sid));
    const lock = Core.secLock(st, s);
    subbar('blue', el('a', { class: 'back', href: '#u-' + Core.UNO }, `← Unit ${Core.UNO}: ${C.unit.title}`), el('span', { class: 'ttl' }, `${s.id} ${s.title} · Word games`));
    if (lock) { m.append(bar(`Section ${s.id} · Word games`), lockScreen(`Word games for section ${s.id} are locked`, lock.reason, [lock])); return; }
    st.last = { route: 'gm-' + R(sid) }; Core.persist();
    const host = el('div', { style: 'padding-bottom:30px' });
    m.append(bar(`Section ${s.id} · Word games`), tocBtn(), host);
    st.games = st.games || {}; const rec = st.games[s.id] || { n: 0, best: 0, by: {} };
    const ctx = Object.assign(gameCtx(), { pool: words, title: `${s.id} ${s.title} · word games`, back: '#gm-' + R(sid), best: rec.by,
      onFinish: r => { rec.n++; rec.best = Math.max(rec.best, r.score); rec.by[r.id] = Math.max(rec.by[r.id] || 0, r.score); st.games[s.id] = rec; Core.persist(); refreshToc(); } });
    await Games.picker(host, ctx);
  }
  async function viewGames() {
    const m = $main();
    pageHero('LEARN WORDS BY PLAYING · STAGES 1–5', 'Word games', 'Five games for Science, Maths and English words. Every game you finish earns XP – there is no top level, and every level is a little faster and trickier.');
    const host = el('div'); m.append(host); await Games.hub(host, gameCtx());
  }
  async function viewGame(id) {
    const m = $main(); m.append(el('nav', { class: 'crumb2' }, el('a', { href: '#games' }, 'Word games'), ' › ' + ((Games.GAMES.find(g => g.id === id) || {}).name || '')));
    const host = el('div', { style: 'padding:8px 0 30px' }); m.append(host); await Games.play(host, gameCtx(), id);
  }

  /* ---------- Maths Challenge: problem-solving competition papers (Camday originals, keys on the server) ---------- */
  const CH = [
    { id: 'primary', icon: '🦉', color: '#1F9D5C' }, { id: 'junior', icon: '🦊', color: '#0149AF' }, { id: 'inter', icon: '🐺', color: '#7A4BD1' },
    { id: 'kangaroo', icon: '🦘', color: '#D9722A' }, { id: 'olympiad', icon: '🏆', color: '#B9842B' }];
  const CH_AWARDS = { olympiad: [[60, 'Distinction', '🏅', 'gold'], [40, 'Merit', '🎖', 'silver']], _: [[65, 'Gold', '🥇', 'gold'], [45, 'Silver', '🥈', 'silver'], [30, 'Bronze', '🥉', 'bronze']] };
  const chAward = (id, pct) => (CH_AWARDS[id] || CH_AWARDS._).find(b => pct >= b[0]) || null;
  const CHP = {};
  async function chPack(id) { if (!CHP[id]) { const r = await fetch(`content/ch-${id}.json`); if (!r.ok) throw new Error('missing'); CHP[id] = await Core.withOv('ch-' + id, await r.json()); } return CHP[id]; }
  const chSigned = () => !!(st && !isGuest());
  async function chAttempts(id) { if (!chSigned()) return []; try { return await Backend.attempts(st.id, 'ch-' + id); } catch (e) { return []; } }
  async function chState(id) { if (!chSigned()) return { done: [], solutions: {} }; try { return await Backend.challenge({ action: 'state', learnerId: st.id, unit: 'ch-' + id }); } catch (e) { return { done: [], solutions: {} }; } }
  const chPaperName = (P, k) => `${P.unit.title} · Paper ${Number(k)}`;
  function chAwardChip(id, a) { if (!a || a.status !== 'final') return null; const b = chAward(id, a.pct); return b ? el('span', { class: 'chaward ' + b[3] }, b[2] + ' ' + b[1]) : el('span', { class: 'chaward none' }, 'Certificate of participation'); }
  function chRules(P, id) {
    const olymp = id === 'olympiad', n = P.papers['01'].length;
    return [`${n} questions · ${P.minutes} minutes · ${P.max} marks. ` + (olymp ? 'Questions 1–4 are worth 5 marks and 5–12 are worth 10 marks.' : 'Questions 1–15 are worth 5 marks and 16–25 are worth 6 marks.') + ' A wrong answer simply scores 0.',
      P.unit.format === 'num' ? 'There are no options: type a whole number from 0 to 999 for each answer.' : 'Choose one answer, A to E, for each question.',
      'Calculators are not allowed. Have pencil and rough paper ready – these problems need thinking, not just calculating.',
      'Awards: ' + (CH_AWARDS[id] || CH_AWARDS._).map(b => `${b[2]} ${b[1]} from ${b[0]}%`).join(' · ') + '.'];
  }
  async function viewChallenge() {
    const m = $main();
    pageHero('PROBLEM SOLVING · FOR ABLE MATHEMATICIANS', 'Maths Challenge', 'Competition-style papers that stretch strong mathematicians: clever problems, not routine exercises. Sit a paper against the clock and win an award, or practice it question by question with full worked solutions.');
    const grid = el('div', { class: 'chgrid', id: 'chGrid' });
    const packs = await Promise.all(CH.map(c => chPack(c.id).catch(() => null)));
    const tries = await Promise.all(CH.map(c => chAttempts(c.id)));
    CH.forEach((c, i) => { const P = packs[i]; if (!P) return; const at = tries[i].filter(a => a.status === 'final'); const best = at.reduce((b, a) => (!b || a.pct > b.pct ? a : b), null);
      grid.append(el('a', { class: 'chfolder', href: '#chl-' + c.id, id: 'chFolder-' + c.id, style: `--c:${c.color}` },
        el('span', { class: 'chico', 'aria-hidden': 'true' }, c.icon),
        el('span', { class: 'chft' }, el('b', {}, P.unit.title), el('small', {}, `${Object.keys(P.papers).length} papers · ${P.unit.ages}`)),
        el('span', { class: 'chfa' }, P.unit.about),
        el('span', { class: 'chfp' }, at.length ? [`${at.length} sat`, best ? ' · best ' + best.pct.toFixed(0) + '%' : ''].join('') : 'Not started', best ? chAwardChip(c.id, best) : null))); });
    m.append(grid);
    m.append(el('section', { class: 'card chhow' }, el('h2', {}, 'How it works'),
      el('div', { class: 'chhow3' },
        el('div', {}, el('b', {}, '⏱ Sit the paper'), el('p', {}, 'Full screen, against the clock, like the real competition. Your score and award appear straight away, with a worked solution to every question.')),
        el('div', {}, el('b', {}, '🧩 Practice question by question'), el('p', {}, 'No clock. Answer one question, check it at once and read the full solution. A paper you practice cannot then be sat as a timed paper – so try the timed paper first if you want an award.')),
        el('div', {}, el('b', {}, '📈 Which level?'), el('p', {}, 'Primary for Stages 5–6, Junior for Stages 7–8, Intermediate for Stage 9 and IGCSE. The Kangaroo and Olympiad rounds are the next step for anyone who scores Gold.'))),
      el('p', { class: 'muted', style: 'margin:16px 0 0;font-size:14px' }, 'Every problem is an original written by the Camday teaching team in the style of national maths challenges. These are not UKMT papers.')));
    if (!chSigned()) m.append(el('div', { class: 'banner info' }, 'You can look at every paper. ', el('a', { href: '#signup' }, 'Sign up free'), ' to sit papers, practice and keep your awards.'));
  }
  async function viewChList(id) {
    const m = $main(); const c = CH.find(x => x.id === id); if (!c) return go('challenge');
    const P = await chPack(id); const [tries, S] = await Promise.all([chAttempts(id), chState(id)]);
    m.append(el('nav', { class: 'crumb2' }, el('a', { href: '#challenge' }, 'Maths Challenge'), ` › ${P.unit.title}`));
    m.append(el('section', { class: 'card chhead', style: `--c:${c.color}` }, el('span', { class: 'chico big', 'aria-hidden': 'true' }, c.icon),
      el('div', {}, el('h1', { style: 'margin:0' }, P.unit.title), el('p', { class: 'muted', style: 'margin:2px 0 8px' }, `${P.unit.ages} · ${P.unit.about}`), el('ul', { class: 'chrules' }, ...chRules(P, id).map(t => el('li', {}, t))))));
    const list = el('div', { class: 'chpapers', id: 'chPapers' });
    Object.keys(P.papers).sort().forEach(k => {
      const a = tries.find(x => x.form === k); const pr = S.done.filter(x => x.form === k); const n = P.papers[k].length; const d = chSigned() ? fdLoad('ch' + id + k) : null;
      const status = a ? (a.status === 'final' ? el('span', { class: 'status done' }, `${+a.score.toFixed(0)}/${P.max} · ${a.pct.toFixed(0)}%`) : el('span', { class: 'status cur' }, '⏳ Marking'))
        : pr.length ? el('span', { class: 'status cur' }, `Practicing · ${pr.filter(x => x.ok).length}/${pr.length} right · ${n - pr.length} left`) : d && d.deadline ? el('span', { class: 'status cur' }, 'Timed paper running') : el('span', { class: 'status todo' }, 'Not tried');
      const btns = !chSigned() ? [el('a', { class: 'btn small primary', href: '#signup' }, 'Sign up to start')]
        : a ? [el('a', { class: 'btn small primary', href: `#chr-${id}-${k}`, id: `chRes-${id}-${k}` }, 'Results & solutions'), el('a', { class: 'btn small', href: `#chp-${id}-${k}` }, 'Practice again')]
        : pr.length ? [el('a', { class: 'btn small primary', href: `#chp-${id}-${k}`, id: `chPrac-${id}-${k}` }, pr.length < n ? 'Carry on practicing' : 'Review')]
        : [el('a', { class: 'btn small gold', href: `#chx-${id}-${k}`, id: `chSit-${id}-${k}` }, d && d.deadline ? 'Back to the paper' : '⏱ Sit the paper'), d && d.deadline ? null : el('a', { class: 'btn small', href: `#chp-${id}-${k}`, id: `chPrac-${id}-${k}` }, '🧩 Practice')];
      list.append(el('div', { class: 'chpaper' }, el('span', { class: 'chdoc', 'aria-hidden': 'true' }, '📄'),
        el('span', { class: 'chpt' }, el('b', {}, chPaperName(P, k)), el('small', { class: 'muted' }, `${n} questions · ${P.minutes} min · ${P.max} marks`)),
        el('span', { class: 'chps' }, status, chAwardChip(id, a)), el('span', { class: 'btnrow', style: 'margin:0' }, ...btns)));
    });
    m.append(list);
  }
  async function viewChExam(id, k) {
    const m = $main(); const P = await chPack(id); if (!P.papers[k]) return go('chl-' + id);
    if (isGuest()) { m.append(guestWall('Sign up free to sit Maths Challenge papers')); return; }
    const tries = await chAttempts(id); if (tries.some(a => a.form === k)) return go(`chr-${id}-${k}`);
    const unit = 'ch-' + id, dk = 'ch' + id + k, qs = P.papers[k];
    const draft = fdLoad(dk) || { answers: {}, ts: Date.now() }; const save = () => fdSave(dk, draft);
    if (!draft.deadline) { const S = await chState(id); if (S.done.some(x => x.form === k)) { m.append(el('section', { class: 'card' }, el('h2', {}, 'You have practiced this paper'), el('p', {}, 'You have already seen solutions to some of its questions, so it can no longer be sat as a timed paper. Choose another paper for an award.'), el('div', { class: 'btnrow' }, el('a', { class: 'btn primary small', href: `#chp-${id}-${k}` }, 'Carry on practicing'), el('a', { class: 'btn small', href: '#chl-' + id }, 'All papers')))); return; } }
    const title = chPaperName(P, k);
    if (!UI.testOn || UI.examKey !== 'H' + id + k) {
      UI.testOn = false;
      m.append(examIntro({ title, n: qs.length, max: P.max, minutes: P.minutes, passTxt: (CH_AWARDS[id] || CH_AWARDS._).slice(-1)[0][0] + '%', resume: draft.deadline > Date.now(),
        extra: chRules(P, id).concat('One timed attempt per paper. Afterwards you can review every question with its worked solution.'),
        start: async ev => { ev.currentTarget.disabled = true; try { const c = await Core.startClock(unit, k); sitting(draft, c); save(); UI.testOn = true; UI.examKey = 'H' + id + k; UI.testIdx = 0; render(); } catch (x) { ev.currentTarget.disabled = false; modal('Could not open the paper', errText(x), [{ t: 'OK', cls: 'primary' }]); } } }));
      const pt = m.querySelector('.stats3 > div:last-child small'); if (pt) pt.textContent = 'for an award';
      return;
    }
    examRoom({ title, badge: 'MATHS CHALLENGE · ' + P.unit.title.toUpperCase(), qs, max: P.max, draft, save, seed: st.id + 'H' + id + k, deadline: draft.deadline,
      onSubmit: async (answers, key, meta) => { const r = await Backend.submitTest({ learnerId: st.id, unit, form: k, answers, clientKey: key, meta }); try { localStorage.removeItem(fdKey(dk)); } catch (e) { }
        UI.chSol = Object.assign(UI.chSol || {}, r.solutions || {}); UI.examKey = null; const b = r.attempt && r.attempt.status === 'final' && chAward(id, r.attempt.pct); if (b && b[3] === 'gold') confetti(); go(`chr-${id}-${k}`); } });
  }
  function chYour(q, v) {
    if (v == null || v === '') return '—';
    if (q.type === 'mcq') return q.options[v] ? `${String.fromCharCode(65 + v)}  ${q.options[v].t}` : '—';
    if (typeof v === 'object') return String(v.v || '').trim() || '—';
    return String(v);
  }
  function chReview(q, i, your, sol, ok, pts) {
    const card = el('div', { class: 'chrev ' + (ok ? 'ok' : your == null || your === '' ? 'blank' : 'no'), id: 'chRev-' + q.id });
    card.append(el('div', { class: 'chrevh' }, el('b', {}, `Question ${i + 1}`), el('span', { class: 'chmark' }, ok ? `✓ ${pts != null ? pts + ' marks' : 'Right'}` : your == null || your === '' ? 'Not answered' : '✗ Not right')),
      el('p', { class: 'qp' }, q.prompt));
    const body = el('div'); card.append(body);
    const qq = q.type === 'mcq' && sol ? { ...q, options: q.options.map(o => ({ ...o, ok: o.t === sol.answer })) } : q;
    const api = QE.renderBody(qq, body, { seed: 'rev', resp: your }); api.lock(); if (api.markOpts && sol) api.markOpts();
    if (sol) card.append(el('div', { class: 'chsol' }, el('p', { style: 'margin:0 0 4px' }, el('b', {}, 'Answer: '), q.type === 'mcq' ? `${String.fromCharCode(65 + q.options.findIndex(o => o.t === sol.answer))}  ${sol.answer}` : sol.answer, q.type !== 'mcq' && your != null ? el('span', { class: 'muted' }, ` · you wrote ${chYour(q, your)}`) : null),
      el('p', { style: 'margin:0' }, el('b', {}, 'Solution: '), sol.reason || '—')));
    return card;
  }
  async function viewChResult(id, k) {
    const m = $main(); const P = await chPack(id); const tries = await chAttempts(id); const a = tries.find(x => x.form === k); if (!a) return go(`chx-${id}-${k}`);
    m.append(el('nav', { class: 'crumb2' }, el('a', { href: '#challenge' }, 'Maths Challenge'), ' › ', el('a', { href: '#chl-' + id }, P.unit.title), ` › Paper ${Number(k)}`));
    if (a.status !== 'final') { m.append(el('section', { class: 'card' }, el('h2', {}, '⏳ Being marked'), el('p', {}, 'Your paper is being marked. Check back in a moment.'))); return; }
    const b = chAward(id, a.pct); const right = P.papers[k].filter(q => (a.per[q.id] || {}).pts > 0).length;
    m.append(el('section', { class: 'card chresult' + (b ? ' ' + b[3] : '') }, el('div', { class: 'resultbig' }, ring(a.pct, !!b),
      el('div', {}, el('span', { class: 'eyebrow' }, chPaperName(P, k).toUpperCase()), el('h2', { style: 'margin:0' }, `${+a.score.toFixed(0)}/${P.max} marks · ${right} of ${P.papers[k].length} right`),
        el('p', { class: 'chbig' }, b ? `${b[2]} ${b[1]} award` : 'Certificate of participation – keep going!'),
        el('p', { style: 'margin:4px 0' }, a.duration != null ? `Time taken: ${Math.floor(a.duration / 60)} min ${a.duration % 60} s of ${P.minutes} min${a.overtime ? ' (after the time limit)' : ''}` : ''), leavesNote(a),
        el('div', { class: 'btnrow' }, el('a', { class: 'btn primary small', href: '#chl-' + id }, 'All papers'), el('a', { class: 'btn small', href: '#challenge' }, 'Maths Challenge'))))));
    const byO = Object.entries(a.byObj || {});
    m.append(el('section', { class: 'card' }, el('h2', {}, 'Marks by area'), el('div', { class: 'weak' }, ...byO.map(([o, x]) => { const pct = x.max ? x.got / x.max * 100 : 0;
      return el('div', { class: 'wk' }, el('b', {}, (P.objectives[o] || {}).t || o), el('div', { class: 'pbar' + (pct < 50 ? ' red' : '') }, el('i', { style: `width:${Math.max(2, pct)}%` })), el('small', { class: 'muted' }, `${+x.got.toFixed(0)}/${x.max} marks`)); }))));
    let sols = UI.chSol || {}; if (!P.papers[k].every(q => sols[q.id])) { try { sols = Object.assign({}, sols, (await Backend.challenge({ action: 'solutions', learnerId: st.id, unit: 'ch-' + id, form: k })).solutions); UI.chSol = sols; } catch (e) { } }
    const sec = el('section', { class: 'card' }, el('h2', {}, 'Every question, with its solution'));
    P.papers[k].forEach((q, i) => { const p = a.per[q.id] || {}; sec.append(chReview(q, i, (a.answers || {})[q.id], sols[q.id], p.pts > 0, p.pts)); });
    m.append(sec);
  }
  async function viewChPractice(id, k) {
    const m = $main(); const P = await chPack(id); if (!P.papers[k]) return go('chl-' + id);
    if (isGuest()) { m.append(guestWall('Sign up free to practice Maths Challenge papers')); return; }
    const qs = P.papers[k]; const [S, tries] = await Promise.all([chState(id), chAttempts(id)]);
    const sat = tries.some(a => a.form === k); const done = Object.fromEntries(S.done.filter(x => x.form === k).map(x => [x.qid, x]));
    const sols = S.solutions || {};
    if (!sat && !Object.keys(done).length && UI.chOk !== id + k) {
      m.append(el('nav', { class: 'crumb2' }, el('a', { href: '#challenge' }, 'Maths Challenge'), ' › ', el('a', { href: '#chl-' + id }, P.unit.title), ` › Paper ${Number(k)}`));
      m.append(el('section', { class: 'card', style: 'max-width:720px;margin:0 auto', id: 'chPracGate' }, el('span', { class: 'eyebrow' }, 'PRACTICE QUESTION BY QUESTION'), el('h2', {}, chPaperName(P, k)),
        el('p', {}, 'You will see whether each answer is right, and its full worked solution, straight away. Because you will have seen the solutions, ', el('b', {}, 'this paper can then no longer be sat as a timed paper for an award.')),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn primary', type: 'button', id: 'chPracGo', onclick: () => { UI.chOk = id + k; UI.chIdx = 0; render(); } }, 'Start practicing', el('span', { class: 'arr' }, ' →')), el('a', { class: 'btn gold', href: `#chx-${id}-${k}` }, '⏱ Sit it timed instead'))));
      return;
    }
    const i = Math.min(UI.chIdx || 0, qs.length - 1), q = qs[i]; const got = done[q.id];
    const nOk = Object.values(done).filter(x => x.ok).length;
    m.append(el('nav', { class: 'crumb2' }, el('a', { href: '#challenge' }, 'Maths Challenge'), ' › ', el('a', { href: '#chl-' + id }, P.unit.title), ` › Paper ${Number(k)} · practice`));
    const card = el('section', { class: 'card qcard', style: 'flex:999 1 600px;min-width:0', id: 'chPracCard' },
      el('div', { class: 'btnrow between', style: 'margin:0' }, el('span', { class: 'lex', style: 'font-weight:700;color:#556377' }, `Question ${i + 1} of ${qs.length} · ${q.pts} marks`), el('span', { class: 'tag d-' + q.diff }, { M: 'Warm-up', H: 'Harder', VH: 'Hardest' }[q.diff] || '')),
      el('h2', { class: 'qp', style: 'font-size:22px' }, q.prompt));
    const fbBox = el('div', { 'aria-live': 'polite' }); let resp = got ? got.answer : null;
    const show = (ok, sol, your) => {
      fbBox.innerHTML = '';
      fbBox.append(el('div', { class: 'chfb ' + (ok ? 'ok' : 'no'), id: 'chFb' }, el('b', {}, ok ? '✓ Right!' : '✗ Not quite.'),
        el('p', { style: 'margin:6px 0 0' }, el('b', {}, 'Answer: '), q.type === 'mcq' ? `${String.fromCharCode(65 + q.options.findIndex(o => o.t === sol.answer))}  ${sol.answer}` : sol.answer, !ok && your != null ? el('span', { class: 'muted' }, ` · you answered ${chYour(q, your)}`) : null),
        el('p', { style: 'margin:6px 0 0' }, el('b', {}, 'Solution: '), sol.reason)));
    };
    const qq = got && sols[q.id] && q.type === 'mcq' ? { ...q, options: q.options.map(o => ({ ...o, ok: o.t === sols[q.id].answer })) } : q;
    const api = QE.renderBody(qq, card, { seed: st.id + 'P' + id + k, resp, onChange: r => { resp = r; } });
    if (got && sols[q.id]) { api.lock(); if (api.markOpts) api.markOpts(); show(got.ok, sols[q.id], got.answer); }
    const check = el('button', { class: 'btn primary', type: 'button', id: 'chCheck', hidden: !!got, onclick: async ev => {
      if (resp == null || resp === '' || (typeof resp === 'object' && resp.v != null && !String(resp.v).trim())) { toast('Answer the question first.'); return; }
      ev.currentTarget.disabled = true;
      try { const r = await Backend.challenge({ action: 'check', learnerId: st.id, unit: 'ch-' + id, form: k, qid: q.id, answer: resp });
        done[q.id] = { qid: q.id, form: k, ok: r.ok, answer: r.first != null ? r.first : resp }; sols[q.id] = { answer: r.answer, reason: r.reason };
        api.lock(); if (q.type === 'mcq' && api.markOpts) { q.options.forEach(o => { o.ok = o.t === r.answer; }); api.markOpts(); q.options.forEach(o => { delete o.ok; }); }
        show(r.ok, sols[q.id], done[q.id].answer); check.hidden = true; drawNav(); if (r.ok) toast('✓ Right!');
      } catch (x) { ev.currentTarget.disabled = false; modal('Could not check', errText(x), [{ t: 'OK', cls: 'primary' }]); } } }, 'Check answer');
    card.append(fbBox, el('div', { class: 'btnrow between', style: 'padding-top:16px;border-top:1px solid #E6EEF8' },
      el('button', { class: 'btn small', type: 'button', disabled: i === 0, onclick: () => { UI.chIdx = i - 1; render(); } }, '← Previous'), check,
      i < qs.length - 1 ? el('button', { class: 'btn small', type: 'button', id: 'chNext', onclick: () => { UI.chIdx = i + 1; render(); } }, 'Next', el('span', { class: 'arr' }, ' →')) : el('a', { class: 'btn small navy', href: '#chl-' + id }, 'Finish')));
    const nav = el('div', { class: 'navgrid' });
    const drawNav = () => { nav.innerHTML = ''; qs.forEach((x, j) => nav.append(el('button', { type: 'button', class: (done[x.id] ? (done[x.id].ok ? 'okq' : 'noq') : '') + (j === i ? ' on' : ''), 'aria-label': `Question ${j + 1}${done[x.id] ? (done[x.id].ok ? ', right' : ', not right') : ''}`, onclick: () => { UI.chIdx = j; render(); } }, String(j + 1)))); };
    drawNav();
    m.append(el('div', { style: 'display:flex;flex-wrap:wrap;gap:26px;align-items:flex-start' }, card,
      el('aside', { class: 'card', style: 'flex:1 1 260px;min-width:0;display:flex;flex-direction:column;gap:14px' }, el('b', { class: 'lex' }, 'Questions'), nav,
        el('div', { class: 'legend' }, el('span', {}, el('i', { style: 'background:#1E8E4E' }), 'Right'), el('span', {}, el('i', { style: 'background:#C93A3A' }), 'Not right'), el('span', {}, el('i', { style: 'border:2px solid #D3E0F4' }), 'Not tried')),
        el('p', { class: 'muted', style: 'margin:0', id: 'chTally' }, `${Object.keys(done).length} of ${qs.length} tried · ${nOk} right`),
        sat ? el('p', { class: 'muted', style: 'margin:0;font-size:13px' }, 'You have sat this paper; practice here does not change your award.') : el('p', { class: 'muted', style: 'margin:0;font-size:13px' }, 'Your first answer to each question is the one that counts. Rough paper helps!'))));
  }

  /* ---------- end-of-year exams ---------- */
  const fdKey = f => `atomic.fdraft.${st.id}.${f}`;
  const fdLoad = f => { try { return JSON.parse(localStorage.getItem(fdKey(f))) || null; } catch (e) { return null; } };
  const fdSave = (f, d) => { try { localStorage.setItem(fdKey(f), JSON.stringify(d)); } catch (e) { } };
  // End of Year is Progress Check (owner, 21 Dec): the old end-of-year pages open it; earlier attempts and their results pages stay
  function viewFinal() { location.replace('#pc-' + Core.STAGE); }
  const viewFinalExam = viewFinal;
  async function viewFinalResult(k) {
    const m = $main(); const F = await Core.loadFinal(); await Core.refreshFinal().catch(() => { });
    const a = (Core.S.finalAttempts || []).find(x => x.form === k); if (!a) return go('fx-' + k);
    m.append(el('nav', { class: 'crumb2' }, el('a', { href: '#tests' }, 'Tests & exams'), ' › ', el('a', { href: '#pc-' + Core.STAGE }, 'Progress Check'), ` › Paper ${k}`));
    if (a.status === 'pending') { m.append(el('section', { class: 'card' }, el('h2', {}, '⏳ Awaiting marking'), el('p', {}, 'A written answer is waiting for an Camday marker.'))); return; }
    m.append(el('section', { class: 'card ' + (a.passed ? 'done' : 'bad') }, el('div', { class: 'resultbig' }, ring(a.pct, a.passed), el('div', {}, el('span', { class: 'eyebrow' }, a.passed ? 'PASSED' : `NOT PASSED · YOU NEED ABOVE ${Math.round(F.pass * 100)}%`), el('h2', { style: 'margin:0' }, `${+a.score.toFixed(2)}/${F.max} (${a.pct.toFixed(1)}%)`),
      el('p', { style: 'margin:4px 0' }, a.duration != null ? `Time taken: ${Math.floor(a.duration / 60)} min ${a.duration % 60} s${a.overtime ? ' (after the time limit)' : ''}` : ''),
      leavesNote(a),
      el('p', { style: 'margin:4px 0' }, a.passed ? (Core.stageComplete(st) ? 'You have passed every Unit Test too – collect your certificate!' : `Pass every Unit Test as well to earn your Cambridge ${Core.stageName(Core.STAGE)} certificate.`) : 'Revise the units below and try another paper.'))),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn primary small', href: a.passed && Core.stageComplete(st) ? '#cert' : '#pc-' + Core.STAGE }, a.passed && Core.stageComplete(st) ? '🎓 Certificate' : 'All papers'))));
    const byU = Object.entries(a.byObj || {}).sort((x, y) => Number(x[0].slice(1)) - Number(y[0].slice(1)));
    m.append(el('section', { class: 'card' }, el('h2', {}, 'Marks by unit'), el('div', { class: 'weak' }, ...byU.map(([u, b]) => { const n = Number(u.slice(1)); const pct = b.max ? b.got / b.max * 100 : 0;
      return el('div', { class: 'wk' }, el('b', {}, `Unit ${n} · ${(Core.INDEX.units.find(x => x.n === n) || {}).t || ''}`), el('div', { class: 'pbar' + (pct < 50 ? ' red' : '') }, el('i', { style: `width:${Math.max(2, pct)}%` })), el('small', { class: 'muted' }, `${+b.got.toFixed(2)}/${b.max} marks`),
        pct < 50 ? el('a', { class: 'btn small', href: '#u-' + n, style: 'align-self:flex-start' }, `Revise Unit ${n}`) : null); }))));
    const det = el('details', { class: 'card' }, el('summary', {}, `Solutions – Paper ${k}`));
    F.papers[k].forEach((q, i) => { const p = a.per[q.id] || {}; det.append(el('div', { class: 'sol' }, el('p', {}, el('b', {}, `Question ${i + 1} (${q.obj.replace('U', 'Unit ')}, ${q.pts} mark${q.pts > 1 ? 's' : ''}): `), q.prompt), el('p', {}, 'Mark: ', el('b', {}, p.pts == null ? 'awaiting marking' : `${p.pts}/${p.max}`)), el('p', { class: 'muted' }, 'Answer: ' + (((st.solutions || {})[q.id] || {}).answer || 'shown on the device that submitted this paper')))); });
    m.append(det);
  }

  function attemptRow(a) { return el('tr', {}, el('td', {}, a.n), el('td', {}, a.form), el('td', {}, new Date(a.ts).toLocaleString('en-GB')), el('td', {}, a.status === 'final' ? `${+a.score.toFixed(2)}/${a.max || 30}` : `${a.auto} + ?`), el('td', {}, a.status === 'final' ? a.pct.toFixed(1) + '%' : '—'), el('td', {}, a.status === 'pending' ? el('span', { class: 'status cur' }, '⏳ Awaiting marking') : a.passed ? el('span', { class: 'status done' }, '✓ Passed') : el('span', { class: 'tag d-VH' }, '✗ Not passed'))); }
  function ring(pct, ok) { const r = 46, c = 2 * Math.PI * r; const s = document.createElement('span'); s.className = 'ring'; s.innerHTML = `<svg viewBox="0 0 110 110" width="110" height="110"><circle cx="55" cy="55" r="${r}" fill="none" stroke="#DCE8FA" stroke-width="12"/><circle cx="55" cy="55" r="${r}" fill="none" stroke="${ok ? '#1E8E4E' : '#C93A3A'}" stroke-width="12" stroke-linecap="round" stroke-dasharray="${c * pct / 100} ${c}" transform="rotate(-90 55 55)"/><text x="55" y="62" text-anchor="middle" font-family="Outfit" font-weight="800" font-size="22" fill="#1C2A3A">${Math.round(pct)}%</text></svg>`; return s; }
  // a passed Unit Test on a world map: the expedition badge; the last one ends the journey (the guide's celebration on the map)
  function journeyResult(m) {
    const W = window.Islands && Islands.world(Core.STAGE); if (!W) return;
    const us = Core.INDEX.units.filter(u => u.ready), i = us.findIndex(u => u.n === Core.UNO), all = us.every(u => (st.results || {})[Core.unitId(u.n)]);
    if (!all) { setTimeout(() => { if (!UI.reviewing && location.hash === '#result' && journeyDue('result')) go('stage-' + Core.STAGE); }, 4000); return; }   // the map: the guide sails on to the next unit
    let seen = false; try { seen = localStorage.getItem(`camday.isleWin.${Core.STAGE}.${st.id}`) === '1'; } catch (e) { }
    m.append(el('section', { class: 'card done bdnew', id: 'journeyEnd' }, el('span', { html: Islands.journeyBadge(W, true) }),
      el('div', {}, el('span', { class: 'eyebrow' }, `JOURNEY COMPLETE · ${Islands.subjName(W).toUpperCase()} STAGE ${Core.stageNo(Core.STAGE)} BADGE`), el('h2', { style: 'margin:2px 0 6px' }, W.title.replace(/^\w+ Explorers: /, '')), el('p', { style: 'margin:0 0 10px' }, seen ? 'You finished every expedition and found the treasure.' : 'You finished every expedition! Your guide is waiting at the treasure…'),
        el('a', { class: 'btn gold', href: '#stage-' + Core.STAGE, id: 'endJourney' }, '🏆 Finish the journey'))));
    if (!seen) setTimeout(() => { if (!UI.reviewing && location.hash === '#result') go('stage-' + Core.STAGE); }, 4000);   // the journey ends with the guide's celebration
  }
  /* marks per paper section (four-section ESL papers); a section with a written answer still to mark shows what is known so far */
  function secScores(a) {
    const b = TestRules.bySection(C.tests[a.form] || [], a.per || {}); if (!b) return null;
    return el('div', { class: 'secscores' }, ...Object.entries(b).map(([k, v]) => el('span', { class: 'tag' + (v.wait ? '' : v.got / v.max > 0.7 ? ' d-E' : ' d-VH') }, `${k.split(' · ')[1] || k}: ${+v.got.toFixed(1)}/${v.max}${v.wait ? ' + writing being marked' : ''}`)));
  }
  /* practice by skill: done on my own / right after a hint or second try / needs more practice; "Practice again" opens the practice room
     at the first question of that skill that was not right first time */
  function skillCard() {
    const by = {}, LV = ['req', 'prac', 'adv', 'more', 'reserve'];
    C.sections.forEach(s => LV.forEach(k => (s[k] || []).forEach((q, i) => { if (q.type === 'para' && !q.skill) return; const r = st.items[q.id] || {}; if (!r.done) return;
      const b = by[q.skill] = by[q.skill] || { own: 0, hint: 0, redo: 0, at: null };
      if (r.ok && r.tries === 1 && !r.hinted) b.own++; else if (r.ok) b.hint++; else b.redo++;
      if (!(r.ok && r.tries === 1 && !r.hinted) && !b.at && k !== 'reserve') b.at = { sid: s.id, tab: k, i }; })));   // a reserve question counts but is not in the room
    const rows = Object.entries(by).filter(([, b]) => b.own + b.hint + b.redo >= 2); if (!rows.length) return null;
    const again = at => { const key = `${Core.STAGE}:${Core.UNO}:ex-${R(at.sid)}`; UI.fl = UI.fl || {}; UI.fl[key] = { tab: at.tab, i: at.i }; go('ex-' + R(at.sid)); };
    return el('section', { class: 'card', id: 'skills' }, el('h2', {}, 'Your practice by skill'), el('p', { class: 'muted', style: 'margin-top:-6px' }, 'On my own = right first time with no hint · After help = right after a hint or a second try · Practice again = not right yet.'),
      el('div', { class: 'skillsum' }, ...rows.map(([k, b]) => el('div', { class: 'skillrow' }, el('b', {}, k), el('span', { class: 'tag d-E' }, `✓ On my own ${b.own}`), el('span', { class: 'tag d-H' }, `💡 After help ${b.hint}`), el('span', { class: 'tag d-VH' }, `↻ Needs practice ${b.redo}`),
        b.at ? el('button', { type: 'button', class: 'btn small', 'data-skill': k, onclick: () => again(b.at) }, 'Practice again →') : el('span', { class: 'muted' }, 'All right first time')))));
  }
  // ESL: Help on a grammar question opens the grammar part of its lesson video in a window (the question stays open behind it)
  const secOfQ = q => (C && C.sections || []).find(s => ['req', 'prac', 'adv', 'more', 'grq', 'reserve'].some(k => (s[k] || []).some(x => x === q || x.id === q.id)));
  QE.grammarHelp = q => { if (!Core.IS_ESL || Core.TAP || !q || !isGramQ(q)) return null; const s = secOfQ(q), g = s && gramOf(s); if (!g || g.from == null) return null;
    return { name: g.name, open: () => modal(`Grammar · ${g.name}`, el('div', {}, gramVideo(s, g), g.rule ? el('p', { style: 'font-size:17px;margin:10px 0 4px' }, g.rule) : null, ...g.ex.slice(0, 3).map(x => el('p', { class: 'muted', style: 'margin:2px 0' }, x))), [{ t: 'Back to the question', cls: 'primary' }]) }; };
  // Maths and Science: a question without a hint of its own gets the steps (Maths) or key points (Science) of its lesson; not for listening, speaking and word questions
  QE.lessonHelp = q => { if (!C || Core.IS_ESL || Core.TAP || !q || q.audio || q.listen || ['Listening', 'Speaking', 'Vocabulary'].includes(q.skill)) return null;
    const s = C.sections.find(s => ['req', 'prac', 'adv', 'more', 'ext'].some(k => (s[k] || []).some(x => x.id === q.id)) || (s.stops || []).some(x => x.q && x.q.id === q.id)), L = s && (s.read || s.lesson) || [];
    const b = L.find(x => x.k === 'method') || L.find(x => x.k === 'summary'); if (!b || !(b.p || []).length) return null;
    return { t: b.k === 'method' ? b.t : 'Key points of this lesson', steps: b.p.map(t => String(t).replace(/^Step \d+:\s*/, '').replace(/\*\*/g, '')) }; };
  // ESL Unit Test: the grammar questions grouped by the lesson that teaches them; a lesson with lost marks gets "Practise this grammar"
  function grammarResult(a) {
    const qs = C.tests[a.form] || [], rows = {};
    for (const q of qs) { if (!isGramQ(q) && !(q.skill && C.sections.some(s => (gramOf(s) || {}).name === q.skill))) continue; const p = (a.per || {})[q.id]; if (!p || p.pts == null) continue;
      const s = C.sections.find(x => (gramOf(x) || {}).name === q.skill) || Core.sec((C.segments[q.obj] || [])[0]); const g = s && gramOf(s); if (!g) continue;
      const r = rows[s.id] = rows[s.id] || { s, g, got: 0, max: 0 }; r.got += p.pts; r.max += q.pts; }
    const list = Object.values(rows); if (!list.length) return null;
    return el('section', { class: 'card', id: 'grammarResult' }, el('h2', {}, 'Grammar in this Unit Test'),
      el('div', { class: 'weak' }, ...list.map(r => el('div', { class: 'wk' }, el('b', {}, r.g.name), el('div', { class: 'pbar' + (r.got < r.max ? ' red' : '') }, el('i', { style: `width:${Math.max(2, r.got / r.max * 100)}%` })), el('small', { class: 'muted' }, `${+r.got.toFixed(2)}/${r.max} marks`),
        r.got < r.max ? el('a', { class: 'btn small', href: '#gr-' + R(r.s.id), style: 'align-self:flex-start' }, `Practise this grammar (lesson ${r.s.id})`, el('span', { class: 'arr' }, ' →')) : el('span', { class: 'tag d-E' }, '✓ All right')))));
  }
  /* for reflection questions: the most recent typed answer this learner got wrong in this unit (grammar first) */
  QE.lastWrong = () => { let out = null; C.sections.forEach(s => ['req', 'prac', 'adv', 'more'].forEach(k => (s[k] || []).forEach(q => { const r = st.items[q.id];
    if (r && r.firstWrong != null && (q.type === 'short' || q.type === 'cloze') && q.strict && !q.listen) out = { q, said: r.firstWrong }; }))); return out; };
  function viewResult() {
    const m = $main(); m.append(bar(`Unit ${Core.UNO} › Results & history`));
    const sk = Core.IS_ESL ? skillCard() : null;
    const before = JSON.stringify(Core.attempts(st).map(a => a.status));
    Core.refreshAttempts(st).then(() => { if (JSON.stringify(Core.attempts(st).map(a => a.status)) !== before && location.hash === '#result') render(); }).catch(() => { });
    const at = Core.attempts(st);
    if (!at.length) { m.append(el('section', { class: 'card' }, el('h2', {}, 'No tests taken yet'), el('a', { class: 'btn primary small', href: '#test' }, 'Go to the Unit Test'))); if (sk) m.append(sk); return; }
    const a = at[at.length - 1]; { const pl = utPrintLink(); if (pl) m.append(el('div', { class: 'btnrow noprint' }, pl)); }   // the paper just sat, to redo on paper
    if (a.leaves) m.append(el('div', { class: 'banner info' }, leavesNote(a)));
    if (a.status === 'pending') m.append(el('section', { class: 'card' }, el('h2', {}, '⏳ Awaiting marking'), el('p', {}, 'Your written answer is waiting for an Camday marker. Pass/not passed is decided only when the final mark is in – you will get a notification.'), secScores(a)));
    else if (a.passed) m.append(el('section', { class: 'card done' }, el('div', { class: 'resultbig' }, ring(a.pct, true), el('div', {}, el('span', { class: 'eyebrow' }, 'PASSED'), el('h2', { style: 'margin:0' }, `${+a.score.toFixed(2)}/${a.max || 30} (${a.pct.toFixed(1)}%)`), secScores(a), el('p', { style: 'margin:4px 0' }, `Unit ${Core.UNO} ${Core.C.sections.every(s => Core.secDone(st, s)) ? 'complete in' : 'Unit Test passed after'} ${hrs(Core.unitSeconds(Core.UNO))} of study. Your ranking score for this unit = your first-pass %: ` + ((st.results || {})[Core.UNIT] ? st.results[Core.UNIT].pct.toFixed(1) : a.pct.toFixed(1)) + '%.' + (a.duration != null ? ` Time in the exam room: ${Math.floor(a.duration / 60)} min.` : '')))),
      el('div', { class: 'btnrow' }, LEADERBOARD ? el('a', { class: 'btn primary small', href: '#board' }, '🏆 Leaderboard') : null, el('a', { class: 'btn small', href: '#cert' }, '🎓 Certificate'))));
    if (a.status !== 'pending' && !Core.IS_ESL) {   // the first thing to do after a paper: look at what went wrong, then finish the lessons still open (REVIEW-FIRST-01)
      const wrong = (C.tests[a.form] || []).filter(q => { const p = a.per[q.id] || {}; return p.pts != null && p.pts < p.max; }).length, open = a.passed ? C.sections.filter(s => !Core.secDone(st, s)) : [];
      if (wrong || open.length) m.append(el('div', { class: 'btnrow noprint', id: 'afterTest' },
        wrong ? el('button', { type: 'button', class: 'btn small primary', id: 'reviewWrong', onclick: () => { UI.reviewing = true; const d = [...document.querySelectorAll('#main details.card, details.card')].find(x => x.dataset.attempt === String(a.n)); if (d) { d.open = true; const f = d.querySelector('.sol.no') || d; f.scrollIntoView({ behavior: 'smooth', block: 'start' }); } } }, `Review ${wrong} mistake${wrong > 1 ? 's' : ''}`) : null,
        open.length ? el('a', { class: 'btn small', id: 'lessonsLeft', href: '#v-' + R(open[0].id) }, `${open.length} lesson${open.length > 1 ? 's' : ''} still to finish: go to ${open[0].id}`) : null));
    }
    UI.reviewing = false;
    if (a.passed && a.status !== 'pending') journeyResult(m);
    else if (a.status !== 'pending') {   // a paper waiting for a marker has no weak objectives yet
      const left = Core.remLeft(st, a);
      m.append(el('section', { class: 'card bad' }, el('div', { class: 'resultbig' }, ring(a.pct, false), el('div', {}, el('span', { class: 'eyebrow', style: 'color:#B42318' }, 'NOT PASSED · YOU NEED ABOVE 70%'), el('h2', { style: 'margin:0' }, `${+a.score.toFixed(2)}/${a.max || 30} (${a.pct.toFixed(1)}%)`), secScores(a), el('p', { style: 'margin:4px 0' }, 'Here is where you went wrong and what to do next:'))),
        el('div', { class: 'weak' }, ...a.weak.map(o => { const sg = C.segments[o]; const s = Core.sec(sg[0]); const b = a.byObj[o];
          return el('div', { class: 'wk' }, el('b', {}, objT(o)), el('div', { class: 'pbar red' }, el('i', { style: `width:${Math.max(2, b.got / b.max * 100)}%` })), el('small', { class: 'muted' }, `${+b.got.toFixed(2)}/${b.max} marks`),
            el('button', { class: 'btn small', type: 'button', style: 'align-self:flex-start', onclick: () => go('v-' + R(s.id), { seek: { sec: s.id, from: sg[1], to: sg[2] } }) }, svgI(I.play, 14, '#0149AF', 2.6), `Rewatch lesson ${s.id}: ${sg[3]} (${fullT(s, sg[1])}–${fullT(s, sg[2])})`)); })),
        el('p', {}, el('b', {}, `Review questions set: ${a.remed.length - left.length} of ${a.remed.length} done.`)),
        el('div', { class: 'btnrow' }, left.length ? el('a', { class: 'btn primary shine', href: '#remedial', id: 'goRemedial' }, 'Do the review questions', el('span', { class: 'arr' }, '→')) : el('a', { class: 'btn gold shine', href: '#test', id: 'goRetake' }, `Take the equivalent paper (Paper ${Core.nextForm(st)})`, el('span', { class: 'arr' }, '→')))));
    }
    m.append(...[Core.IS_ESL ? grammarResult(a) : null, sk].filter(Boolean));   // ESL: the mark comes first, then grammar and skills
    m.append(el('section', { class: 'card' }, el('h2', {}, 'Attempt history'), el('p', { class: 'muted', style: 'margin-top:-6px' }, 'Every attempt is kept.'), el('div', { class: 'tablewrap notex' }, el('table', { class: 'grid', id: 'history' }, el('tr', {}, ...['Attempt', 'Paper', 'Date', 'Score', '%', 'Result'].map(h => el('th', {}, h))), ...at.map(attemptRow)))));
    at.slice().reverse().forEach(x => {
      const qs = C.tests[x.form], no = utGroup(qs).map(q => q.qn + (q.part ? `(${q.part})` : '')); const det = el('details', { class: 'card', 'data-attempt': String(x.n) }, el('summary', {}, `Solutions – attempt ${x.n} (Paper ${x.form})`));
      const lost = q => { const p = x.per[q.id] || {}; return p.pts != null && p.pts < p.max; }, miss = qs.filter(lost).length;
      if (miss) det.append(el('p', { class: 'muted' }, `${miss} question${miss > 1 ? 's' : ''} to look at again: ${miss > 1 ? 'they come' : 'it comes'} first.`));
      // every question as it was in the exam room (picture, table, text), with the learner's answer in it; drawn when the card is opened
      const draw = () => { if (det.dataset.on) return; det.dataset.on = '1';
        qs.map((q, i) => ({ q, i, w: lost(q) ? 0 : 1 })).sort((a, b) => a.w - b.w || a.i - b.i).forEach(({ q, i }) => { const p = x.per[q.id] || {}, sol = (st.solutions || {})[q.id] || {}, said = x.answers ? x.answers[q.id] : undefined;
          const card = el('div', { class: 'sol chrev ' + (p.pts == null ? '' : lost(q) ? 'no' : 'ok'), 'data-id': q.id }, el('div', { class: 'chrevh' }, el('b', {}, `Question ${no[i]}`), el('span', { class: 'chmark' }, p.pts == null ? 'awaiting marking' : `${lost(q) ? '✗' : '✓'} ${+p.pts.toFixed(2)}/${p.max} mark${p.max > 1 ? 's' : ''}`)), el('p', { class: 'qp' }, q.prompt));
          const body = el('div'), qq = q.type === 'mcq' && sol.answer ? { ...q, options: q.options.map(o => ({ ...o, ok: o.t === sol.answer })) } : q; card.append(body);
          try { const api = QE.renderBody(qq, body, { seed: 'rev' + x.n, resp: said }); api.lock(); if (api.markOpts && q.type === 'mcq' && sol.answer) api.markOpts(); } catch (e) { body.textContent = ''; }   // a question that cannot be drawn still shows its answers
          card.append(...[x.answers ? el('p', { class: 'pcsaid' }, 'Your answer: ', el('b', {}, pcSaid(q, said))) : null, el('p', {}, el('b', {}, 'Answer: '), sol.answer || 'shown on the device that submitted this attempt'),
            sol.reason ? el('p', { class: 'pcwhy' }, el('b', {}, 'Worked solution: '), sol.reason) : null].filter(Boolean)); det.append(card); }); };
      det.addEventListener('toggle', () => { if (det.open) draw(); }); if (x === a && miss) { det.open = true; draw(); }
      m.append(det);
    });
  }

  /* ---------- concept map (Camday's own maps for every unit): tap a concept → its video and questions ---------- */
  function cmapLayout(cm) {
    const COLW = 220, X0 = 110, W = { root: 210, key: 196, node: 184, info: 196 }, CH = { root: 22, key: 26, node: 27, info: 29 };
    const wrap = (t, n) => { const out = []; let line = ''; String(t).split(' ').forEach(w => { if ((line + ' ' + w).trim().length > n) { if (line) out.push(line); line = w; } else line = (line + ' ' + w).trim(); }); if (line) out.push(line); return out; };
    const nodes = cm.nodes.map(n => { const w = W[n.k] || 184, title = wrap(n.t, n.k === 'root' ? 18 : 22), det = (n.d || []).flatMap(x => wrap(x, CH[n.k] || 26).map((l, i) => (i ? '  ' : '• ') + l));
      const h = 18 + title.length * (n.k === 'root' ? 24 : 19) + (det.length ? 8 + det.length * 17 : 0) + 10; return { ...n, w, h, title, det }; });
    const rows = {}; nodes.forEach(n => { rows[n.r] = Math.max(rows[n.r] || 0, n.h); });
    const ys = {}; let y = 30; Object.keys(rows).map(Number).sort((a, b) => a - b).forEach(r => { ys[r] = y; y += rows[r] + 74; });
    nodes.forEach(n => { n.x = X0 + n.c * COLW; n.y = ys[n.r] + (rows[n.r] - n.h) / 2; });
    return { nodes, W: X0 * 2 + 4 * COLW, H: y - 30, by: Object.fromEntries(nodes.map(n => [n.id, n])) };
  }
  function cmapSvg(cm, interactive) {
    const L = cmapLayout(cm); let svg = `<svg viewBox="0 0 ${L.W} ${L.H}" xmlns="http://www.w3.org/2000/svg" class="cmsvg" ${interactive ? 'id="mmsvg"' : ''} role="img" aria-label="${esc(C.unit.title)} concept map"><defs><marker id="cmarr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8DA6CC"/></marker></defs>`;
    cm.links.forEach(([a, b, lab], i) => { const p = L.by[a], q = L.by[b]; let x1, y1, x2, y2, d;
      if (q.r > p.r) { x1 = p.x; y1 = p.y + p.h; x2 = q.x; y2 = q.y; const my = (y1 + y2) / 2; d = `M${x1} ${y1} C${x1} ${my} ${x2} ${my} ${x2} ${y2 - 2}`; }
      else if (q.r < p.r) { x1 = p.x; y1 = p.y; x2 = q.x; y2 = q.y + q.h; const my = (y1 + y2) / 2; d = `M${x1} ${y1} C${x1} ${my} ${x2} ${my} ${x2} ${y2 + 2}`; }
      else { const dir = q.x > p.x ? 1 : -1; x1 = p.x + dir * p.w / 2; y1 = p.y + p.h / 2; x2 = q.x - dir * q.w / 2; y2 = q.y + q.h / 2; d = `M${x1} ${y1} C${(x1 + x2) / 2} ${y1} ${(x1 + x2) / 2} ${y2} ${x2 - dir * 2} ${y2}`; }
      svg += `<path d="${d}" class="cml" marker-end="url(#cmarr)" style="animation-delay:${i * .05}s"/>`;
      if (lab) { const lx = (x1 + x2) / 2, ly = (y1 + y2) / 2; const tw = lab.length * 6.4 + 12; svg += `<g class="cmlab"><rect x="${lx - tw / 2}" y="${ly - 10}" width="${tw}" height="19" rx="9"/><text x="${lx}" y="${ly + 4}" text-anchor="middle">${esc(lab)}</text></g>`; } });
    L.nodes.forEach(n => { const x = n.x - n.w / 2; let t = `<g class="cmn k-${n.k}" data-id="${n.id}" ${interactive ? 'tabindex="0" role="button"' : ''} aria-label="${esc(n.t)} – topic ${n.s}"><rect x="${x}" y="${n.y}" width="${n.w}" height="${n.h}" rx="${n.k === 'root' ? 26 : 14}"/>`;
      let yy = n.y + (n.k === 'root' ? 30 : 24); n.title.forEach(l => { t += `<text x="${n.x}" y="${yy}" text-anchor="middle" class="tt">${esc(l)}</text>`; yy += n.k === 'root' ? 24 : 19; });
      if (n.det.length) { yy += 4; n.det.forEach(l => { t += `<text x="${x + 12}" y="${yy}" class="dd">${esc(l)}</text>`; yy += 17; }); }
      t += `<text x="${x + n.w - 10}" y="${n.y + 14}" text-anchor="end" class="sec">${n.s}</text></g>`; svg += t; });
    const box = el('div', { class: 'mmbox cmbox', html: svg + '</svg>' }); box._L = L; return box;
  }
  function mindmapSvg(interactive) {   // used on the unit page (static preview → opens the full map)
    if (!C.cmap) return el('p', { class: 'muted' }, 'Concept map coming soon.');
    const box = cmapSvg(C.cmap, false);
    box.querySelectorAll('.cmn').forEach(g => g.addEventListener('click', () => { UI.mmPick = g.dataset.id; go('map'); }));
    return box;
  }
  /* ---------- My word book ---------- */
  function viewWords() {
    const m = $main(); const all = () => Words.list();
    const tricky = [];   // lesson words the learner found hard in the Core listening and speaking checks
    (C.sections || []).forEach(s => (s.req || []).forEach(q => { const r = st.items[q.id]; const v = q.word && (s.vocab || []).find(x => x.w === q.word); if (v && r && r.done && (!r.ok || r.assisted || r.tries > 1) && !Words.has(v.w) && !tricky.some(t => t.v.w === v.w)) tricky.push({ v, sec: s.id }); }));
    const filt = UI.wf || 'all';
    const head = el('section', { class: 'card whero' }, el('div', {}, el('h1', {}, '📒 My word book'),
      el('p', { class: 'lead' }, 'Keep the words you want to remember. Listen to them, write a note, and play the word game. Tap “I know it” when a word is easy for you.')),
      el('div', { class: 'wstats' }, el('div', {}, el('b', {}, String(all().length)), el('span', {}, 'words saved')), el('div', {}, el('b', {}, String(all().filter(x => !x.known).length)), el('span', {}, 'still learning')), el('div', {}, el('b', {}, String(all().filter(x => x.known).length)), el('span', {}, 'I know it ✓'))));
    m.append(bar('My word book'), head);
    const gameHost = el('div');
    const playBtn = el('button', { type: 'button', class: 'btn gold big shine', disabled: all().length < 1 ? true : null, onclick: () => {
      const learning = all().filter(x => !x.known); const words = learning.length ? learning : all();
      const pool = all().concat((C.sections || []).flatMap(s => s.vocab || []).map(v => Object.assign({}, v))).filter((x, i, a) => a.findIndex(y => y.w.toLowerCase() === x.w.toLowerCase()) === i);
      list.hidden = true; tools.hidden = true; gameHost.hidden = false; Words.game(gameHost, words, pool, () => { gameHost.hidden = true; list.hidden = false; tools.hidden = false; draw(); }); } }, '🎮 Practice my words');
    const tabs = el('div', { class: 'tabs', role: 'tablist' }, ...[['all', 'All'], ['learn', 'Still learning'], ['known', 'I know it ✓']].map(([k, t]) => el('button', { type: 'button', role: 'tab', 'aria-selected': String(filt === k), class: filt === k ? 'on' : '', onclick: () => { UI.wf = k; render(); } }, t)));
    const tools = el('div', { class: 'wtools' }, playBtn, tabs);
    const list = el('div', { class: 'wlist' });
    m.append(tools, gameHost, list);
    if (tricky.length) m.append(el('section', { class: 'card wtricky' }, el('b', { class: 'lex' }, `💡 Words you found tricky in Unit ${Core.UNO}`), el('p', { class: 'muted', style: 'margin:4px 0 10px' }, 'Save them so you can practice them again.'),
      el('div', { class: 'wbgrid' }, ...tricky.map(t => el('div', { class: 'wcard' }, el('button', { type: 'button', class: 'wplay', onclick: () => Words.say(t.v) }, el('span', { class: 'we' }, t.v.emoji || '🔤'), el('b', {}, t.v.w), el('small', {}, t.v.def)), Words.star(t.v, t.sec, () => setTimeout(render, 400)))))));
    m.append(Words.addForm(null, () => render()));
    if (C.sections && C.sections.some(s => (s.vocab || []).length)) m.append(el('section', { class: 'card' }, el('b', { class: 'lex' }, `📚 All the words of Unit ${Core.UNO}`), el('p', { class: 'muted', style: 'margin:4px 0 10px' }, 'Tap ☆ to save a word.'),
      ...C.sections.filter(s => (s.vocab || []).length).map(s => el('div', { class: 'wunit' }, el('h4', {}, `${s.id} ${s.title}`), el('div', { class: 'wbgrid' }, ...s.vocab.map(v => el('div', { class: 'wcard' }, el('button', { type: 'button', class: 'wplay', onclick: () => Words.say(v) }, el('span', { class: 'we' }, v.emoji || '🔤'), el('b', {}, v.w), el('small', {}, v.def)), Words.star(v, s.id, () => draw()))))))));
    function draw() {
      list.innerHTML = ''; const ws = all().filter(x => filt === 'all' || (filt === 'learn' ? !x.known : x.known));
      if (!ws.length) { list.append(el('div', { class: 'card wempty' }, el('div', { class: 'big' }, '⭐'), el('p', {}, all().length ? 'No words here yet.' : 'Your word book is empty. Tap ☆ Save on a word in a lesson, or add your own word below.'))); return; }
      let lastU = null;
      ws.forEach(x => {
        if (x.unit !== lastU) { lastU = x.unit; list.append(el('h3', { class: 'wuh' }, x.unit ? `Unit ${x.unit}` : 'My own words')); }
        const note = el('textarea', { rows: 2, maxlength: 300, placeholder: 'My note…', 'aria-label': 'My note for ' + x.w }); note.value = x.note || ''; let tm = null; note.oninput = () => { clearTimeout(tm); tm = setTimeout(() => Words.update(x.w, { note: note.value }), 400); };
        list.append(el('div', { class: 'card wentry' + (x.known ? ' known' : '') },
          el('button', { type: 'button', class: 'wbig', 'aria-label': 'Listen: ' + x.w, onclick: () => Words.say(x) }, el('span', { class: 'we' }, x.emoji || '🔤'), el('span', { class: 'wp' }, '🔊')),
          el('div', { class: 'wtext' }, el('b', {}, x.w), x.def ? el('p', {}, x.def) : null, x.sec ? el('small', { class: 'muted' }, 'Lesson ' + x.sec) : null, note),
          el('div', { class: 'wacts' }, el('button', { type: 'button', class: 'btn small' + (x.known ? ' ok' : ''), 'aria-pressed': String(!!x.known), onclick: () => { Words.update(x.w, { known: !x.known }); render(); } }, x.known ? '✓ I know it' : 'I know it'),
            el('button', { type: 'button', class: 'btn small ghost', 'aria-label': 'Remove ' + x.w, onclick: () => { Words.remove(x.w); render(); } }, '🗑'))));
      });
    }
    draw();
  }

  function viewMap() {
    const m = $main(); if (st) m.append(bar(`Unit ${Core.UNO} › Concept map`));
    m.append(el('div', {}, el('span', { class: 'eyebrow' }, `UNIT ${Core.UNO} · ${C.unit.title.toUpperCase()}`), el('h1', { style: 'margin:0;font-size:36px' }, 'Concept map'), el('p', { class: 'muted', style: 'margin:4px 0 0' }, `How the big ideas of Unit ${Core.UNO} connect. Tap any box to ${C.sections[0] && C.sections[0].lesson ? 'read' : 'watch'} that part of the lesson and answer its questions.`)));
    if (!C.cmap) { m.append(el('p', { class: 'muted' }, 'Concept map coming soon.')); return; }
    const box = cmapSvg(C.cmap, true), L = box._L, svgEl = box.querySelector('svg');
    let vb = [0, 0, L.W, L.H]; const setVB = () => svgEl.setAttribute('viewBox', vb.map(v => Math.round(v)).join(' '));
    const zoom = f => { const c = [vb[0] + vb[2] / 2, vb[1] + vb[3] / 2]; vb[2] = Math.min(L.W, Math.max(260, vb[2] * f)); vb[3] = vb[2] * L.H / L.W; vb[0] = c[0] - vb[2] / 2; vb[1] = c[1] - vb[3] / 2; setVB(); };
    const detail = el('section', { class: 'card mmdetail', id: 'cmDetail', 'aria-live': 'polite' });
    const drawer = el('aside', { class: 'cmdrawer', hidden: true, role: 'dialog', 'aria-label': 'Concept details' }, el('button', { class: 'btn small ghost cmclose', type: 'button', onclick: () => { drawer.hidden = true; drawer.querySelectorAll('video').forEach(v => v.pause()); box.querySelectorAll('.cmn').forEach(x => x.classList.remove('on')); } }, '✕ Close'), detail);
    m.append(el('div', { class: 'btnrow' }, el('button', { class: 'chip', type: 'button', onclick: () => zoom(0.75) }, '＋ Zoom in'), el('button', { class: 'chip', type: 'button', onclick: () => zoom(1.33) }, '－ Zoom out'),
      el('button', { class: 'chip', type: 'button', onclick: () => { vb = [0, 0, L.W, L.H]; setVB(); box.querySelectorAll('.cmn').forEach(n => n.classList.remove('on')); } }, 'Show all')), box, drawer);
    const pick = id => {
      const n = L.by[id]; if (!n) return; const g = box.querySelector(`.cmn[data-id="${id}"]`); box.querySelectorAll('.cmn').forEach(x => x.classList.toggle('on', x === g));
      const s = Core.sec(n.s); const lock = st ? Core.secLock(st, s) : null; drawer.hidden = false; drawer.scrollTop = 0;
      detail.innerHTML = ''; detail.append(el('span', { class: 'eyebrow' }, `TOPIC ${s.id} · ${s.title.toUpperCase()}`), el('h3', { style: 'margin:2px 0 6px;font-size:24px' }, n.t), ...(n.d || []).map(x => el('p', { style: 'margin:0 0 4px' }, '• ' + x)));
      if (lock && lock.paywall) { detail.append(el('p', { class: 'muted' }, '🔒 ' + lock.reason), el('a', { class: 'btn small gold', href: '#' + lock.route }, lock.guest ? 'Sign up free' : 'See plans')); return; }
      if (s.lesson) { const idea = (s.lesson || []).find(b => b.k === 'idea'); detail.append(...(idea ? [el('div', { class: 'lblock lb-idea', style: 'margin:8px 0' }, el('b', {}, idea.t), ...idea.p.slice(0, 2).map(t => el('p', { style: 'margin:4px 0' }, ...String(t).split(/(\*\*[^*]+\*\*)/).map(part => /^\*\*.*\*\*$/.test(part) ? el('b', {}, part.slice(2, -2)) : part))))] : []),
        el('div', { class: 'btnrow' }, el('a', { class: 'btn primary small', href: '#v-' + R(s.id) }, `📖 Lesson ${s.id} with check questions`), el('a', { class: 'btn small', href: '#ex-' + R(s.id) }, `All questions for ${s.id}`))); }
      else { const vid = el('video', { class: 'cmvideo', controls: true, preload: 'metadata', playsinline: true, src: null, poster: (s.lv || {}).poster || null }), load = () => { if (s.lv) setVideo(vid, s.lv); }, gone = pageRetry(vid, load, 'film'); load();
      const vbox = el('div', {}, vid); coverFilm(vid, vbox, s, true);
      detail.append(el('div', { class: 'cmvid' }, vbox, gone), el('div', { class: 'btnrow' }, el('a', { class: 'btn primary small', href: '#v-' + R(s.id) }, svgI(I.play, 14, '#fff', 2.6), `Full lesson ${s.id} with pause questions`), el('a', { class: 'btn small', href: '#ex-' + R(s.id) }, `All questions for ${s.id}`))); }
      if (!st) return;
      if (lock) { detail.append(el('p', { class: 'muted' }, '🔒 Questions for this topic open after: ' + lock.reason)); return; }
      const pool = s.req.concat(s.prac).filter(q => !(st.items[q.id] || {}).done); const qs = (pool.length ? pool : s.req).slice(0, 3);
      detail.append(el('h4', { style: 'margin:14px 0 4px' }, `Try ${qs.length} question${qs.length === 1 ? '' : 's'} on this idea`));
      qs.forEach(q => { const card = el('div', { class: 'card qcard cmq' }); detail.append(card); const rec = st.items[q.id] = st.items[q.id] || { tries: 0 };
        QE.practice(q, card, { rec, free: Core.banked(st, q.id, rec), seed: st.id, save: () => Core.persist(), onCheck: onCheck(card, q, rec), onDone: () => { rec.done = true; Core.persist(); refreshToc(); } }); });
    };
    box.querySelectorAll('.cmn').forEach(g => { const act = () => pick(g.dataset.id); g.addEventListener('click', act); g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); act(); } }); });
    if (UI.mmPick != null) { pick(UI.mmPick); UI.mmPick = null; }
  }

  /* ---------- progress / profile ---------- */
  /* ---------- profile header: a Camday-drawn avatar and cover, and achievement frames (learners with a bought course) ---------- */
  const profilePaid = () => !isGuest() && (Core.myCourses().length > 0 || !!Core.S.tester || ((Core.S.me || {}).profile || {}).role === 'admin');
  const myAvatar = () => window.Avatars && st && st.learner && profilePaid() ? Avatars.avatar(st.learner.avatar, 100) : null;
  function bestStreak(days) {   // longest run of consecutive study days ever, so a frame once won stays won
    let best = 0, run = 0, prev = null;
    for (const d of [...new Set(days || [])].sort()) { const t = Date.parse(d + 'T00:00:00Z'); run = prev !== null && t - prev === 864e5 ? run + 1 : 1; prev = t; best = Math.max(best, run); }
    return best;
  }
  function picker(kind) {
    const L = kind === 'avatar' ? Avatars.AVATARS : Avatars.COVERS, now = (st.learner || {})[kind]; let close;
    const grid = el('div', { class: 'pickgrid pk-' + kind, role: 'radiogroup', 'aria-label': kind === 'avatar' ? 'Avatars' : 'Covers' });
    L.forEach(x => grid.append(el('button', { type: 'button', class: 'pickitem' + (x.id === now ? ' on' : ''), role: 'radio', 'aria-checked': String(x.id === now), 'aria-label': x.name, title: x.name, 'data-pick': x.id,
      html: kind === 'avatar' ? Avatars.avatar(x.id, 80) : Avatars.cover(x.id),
      onclick: async () => { try { await Backend.updateLearner(st.id, { [kind]: x.id }); st.learner = Object.assign({}, st.learner, { [kind]: x.id }); close(); toast(kind === 'avatar' ? 'Avatar saved' : 'Cover saved'); render(); }
        catch (e) { toast('Could not save. Please try again.'); } } })));
    close = modal(kind === 'avatar' ? 'Choose your avatar' : 'Choose a cover', grid, [{ t: 'Close' }]);
  }
  function profileHead() {
    const paid = profilePaid(), l = st.learner || {};
    const cover = el('div', { class: 'profcover', html: Avatars.cover((paid && l.cover) || Avatars.DEFAULT_COVER) });
    if (paid) cover.append(el('button', { class: 'btn small profedit', type: 'button', id: 'pickCover', onclick: () => picker('cover') }, 'Change cover'));
    const av = el('button', { class: 'profav', type: 'button', id: 'pickAvatar', 'aria-label': paid ? 'Change avatar' : 'Enrol in a course to choose an avatar', onclick: () => paid ? picker('avatar') : go('plans') }, initialChip(96));
    const row = el('div', { class: 'badgerow', id: 'badgeRow' });
    const box = el('section', { class: 'card profhead' + (paid ? '' : ' unpaid'), id: 'profileHead' }, cover,
      el('div', { class: 'profrow' }, av, el('div', { class: 'profname' }, el('h2', {}, st.alias), el('small', { class: 'muted' }, `Cambridge ${Core.stageLabel()}`))),
      paid ? null : el('div', { class: 'proflock', id: 'profileLock' }, el('span', { html: AtomicIcons.html('lock', { size: 20 }) }), el('span', {}, 'Enrol in a course to choose an avatar and a cover, and to collect achievement frames.'), el('a', { class: 'btn small primary', href: '#plans' }, 'Enrol to unlock')),
      row);
    const frame = (id, pic, title, sub, pct, won) => el('div', { class: 'bframe' + (won ? ' won' : ' todo') + (paid ? '' : ' locked'), id, 'data-won': won ? '1' : '0' },
      el('span', { class: 'bpic', html: pic }), el('b', {}, title), el('span', { class: 'trbar', role: 'progressbar', 'aria-valuemin': '0', 'aria-valuemax': '100', 'aria-valuenow': String(pct), 'aria-label': title }, el('i', { style: `width:${pct}%` })), el('small', {}, sub));
    (async () => {
      const keys = Core.myCourses().length ? Core.myCourses() : [Core.STAGE];
      const prog = await Promise.all(keys.map(k => Core.courseProgress(k).then(p => [k, p]).catch(() => [k, { lessons: 0, tests: 0, passed: 0, units: 0 }])));
      prog.forEach(([k, p]) => { const W = window.Islands && Islands.world(k), won = p.units > 0 && p.passed >= p.units, pct = Math.round((p.lessons + p.tests) / 2);
        row.append(frame('badgeCourse' + k, W ? Islands.journeyBadge(W, won) : AtomicIcons.html('palm', { size: 48 }), W ? W.title.replace(/^\w+ Explorers: /, '') : Core.stageLabel(k), `${Core.stageLabel(k)} · ${pct}%`, pct, won)); });
      const best = bestStreak(st.days);
      [7, 30, 100].forEach(n => row.append(frame('badgeStreak' + n, AtomicIcons.html('flame', { filled: best >= n, size: 48, color: '#E8590C' }), `${n}-day streak`, best >= n ? `Best streak: ${best} days` : `${n - best} days to go`, Math.min(100, Math.round(best / n * 100)), best >= n)));
      const li = Core.levelInfo();
      row.append(frame('badgeLevel', `<span class="blevel">${li.level}</span>`, `Level ${li.level}`, `${li.to - li.xp} XP to level ${li.level + 1}`, li.pct, li.level > 1));
      const got = prog.filter(([, p]) => p.units > 0 && p.passed >= p.units).length;
      row.append(frame('badgeCert', AtomicIcons.html('trophy', { size: 48 }), 'Certificates', `${got} of ${prog.length} courses complete`, prog.length ? Math.round(got / prog.length * 100) : 0, got > 0));
    })();
    return box;
  }
  function viewProfile() {
    const m = $main(); const wl = wrongList(); const nx = Core.nextActivity(st);
    const rs = Core.rankScore(st);
    const coreDone = C.sections.reduce((a, s) => a + Core.reqDone(st, s), 0), sk = Core.streak(st);
    pageHero(isGuest() ? 'GUEST · THIS DEVICE ONLY' : 'PROGRESS', isGuest() ? 'Your progress' : `${st.alias}'s progress`, isGuest() ? 'Sign up free to keep your progress on any device.' : `Everything you have done in Unit ${Core.UNO}, what is next, and what is worth revising.`,
      [statCard(flameIcon(), `${sk} day${sk === 1 ? '' : 's'}`, 'learning streak'), statCard(ringIcon(Core.levelInfo().pct), `Level ${Core.levelInfo().level}`, `${Core.levelInfo().xp} XP`), statCard(el('span', { class: 'ti big' }, '⏱'), hrs(Core.totalSeconds()), `studied · ≈ ${estH(Core.INDEX.est || 0)} course`)]);
    if (!isGuest() && window.Avatars) m.append(profileHead());
    const tile = (icon, t, sub, on, id) => el('button', { class: 'tile lift', type: 'button', onclick: on, id }, el('span', { class: 'ti' }, icon), el('b', {}, t), el('small', {}, sub));
    m.append(el('div', { class: 'tiles' },
      tile('▶', 'Continue learning', nx.label, () => { location.hash = 'home'; setTimeout(() => document.getElementById('resumeBtn') && document.getElementById('resumeBtn').click(), 0); }, 'tileResume'),
      tile('↺', 'Redo wrong answers', `${wl.length} question${wl.length === 1 ? '' : 's'}`, () => startDrill('Redo wrong answers', wl, 'wrong'), 'tileWrong'),
      tile('🧩', 'Revise by topic', `${Object.keys(C.objectives).length} learning objectives`, () => go('topic'), 'tileTopic'),
      tile('📄', 'Worksheets opened', st.ws.length ? st.ws.map(x => 'Section ' + x).join(', ') : 'none opened yet', () => go(st.ws.length ? 'ws-' + R(st.ws[st.ws.length - 1]) : 'ws-3-1'), 'tileWs')));
    if (st.ws.length) m.append(el('div', { class: 'btnrow' }, ...st.ws.map(x => el('a', { class: 'chip', href: '#ws-' + R(x) }, '📄 Worksheet ' + x))));
    // the certificate of this subject and stage (every Unit Test), and the treasures won on the island maps – the same data as the game
    const certBox = el('section', { class: 'card pcert', id: 'certProgress' }); m.append(certBox);
    if (!isGuest()) Core.courseProgress(Core.STAGE).then(p => { const done = p.passed >= p.units && p.units > 0;
      certBox.append(el('div', { class: 'pc-head' }, el('div', {}, el('span', { class: 'hl' }, `Cambridge ${Core.stageLabel()} certificate`), el('h2', {}, done ? 'You have earned this certificate' : 'Pass every Unit Test to earn this certificate')),
          el('a', { class: 'btn small ' + (done ? 'gold' : ''), href: '#cert' }, done ? '🎓 Open my certificate' : 'See the certificate')),
        el('div', { class: 'pc-row' }, el('span', {}, `Unit Tests passed: ${p.passed} of ${p.units}`), el('div', { class: 'pbar' + (done ? ' ok' : '') }, el('i', { style: `width:${p.units ? Math.round(p.passed / p.units * 100) : 0}%` }))));  }).catch(() => certBox.remove()); else certBox.remove();
    if (!isGuest() && window.Islands) {
      const keys = [1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 21, 22, 23, 24, 25, 26].filter(k => Islands.world(k) && Core.STAGES.includes(k) && (k === Core.STAGE || Core.enrolled(k)));
      if (keys.length) { const box = el('section', { class: 'card ptreas', id: 'myTreasures' }, el('div', { class: 'pc-head' }, el('div', {}, el('span', { class: 'hl' }, 'Explorer\'s treasure chest'), el('h2', {}, 'My treasures and badges'))));
        const grid = el('div', { class: 'trgrid' }); box.append(grid); m.append(box);
        keys.forEach(async k => { const p = await Core.courseProgress(k).catch(() => ({ passed: 0, units: 6 })), won = p.units && p.passed >= p.units, W = Islands.world(k);
          const T = Islands.theme(W), pct = p.units ? Math.round(p.passed / p.units * 100) : 0;
          const cheer = won && window.Sfx ? el('button', { type: 'button', class: 'btn small trcheer', onclick: () => Sfx.play('xong-hanh-trinh', { wait: 0 }).then(o => { if (o === 'off') toast('Sound effects are off – switch them on in Settings'); }) }, '▶ Hear the cheer again') : null;
          grid.append(el('div', { class: 'trcell' }, el('a', { class: 'trcard' + (won ? ' won' : ''), href: '#stage-' + k, style: `--tbg:${T.bg}` },
            el('span', { class: 'trpic', html: `<svg class="trchest" viewBox="-160 -120 320 220" aria-hidden="true">${Islands.treasure(won, k)}</svg><svg class="trguide" viewBox="-50 -48 100 76" aria-hidden="true">${Islands.turtle(1, W)}</svg>` },
              el('span', { class: 'trbadge', html: Islands.journeyBadge(W, won) })),
            el('span', { class: 'trtxt' }, el('span', { class: 'trsub' }, `${W.subject === 'maths' ? 'Maths' : W.subject === 'esl' ? 'English' : 'Science'} · Stage ${k % 10}`),
              el('b', { class: 'trname' }, W.title.replace(/^\w+ Explorers: /, '')), el('small', { class: 'muted' }, `with ${T.guide}`),
              el('span', { class: 'trbar', role: 'progressbar', 'aria-valuemin': '0', 'aria-valuemax': String(p.units), 'aria-valuenow': String(p.passed), 'aria-label': 'Unit Tests passed' }, el('i', { style: `width:${pct}%` })),
              el('small', { class: won ? 'trok' : 'trnext' }, won ? 'Treasure, stage badge and certificate earned' : `${p.passed} of ${p.units} Unit Tests passed · pass them all for the treasure`))), cheer)); }); }
    }
    const cell = (done, total) => el('span', { class: 'pt-cell' }, el('b', {}, `${done}/${total}`), el('span', { class: 'pbar mini' + (total && done >= total ? ' ok' : '') }, el('i', { style: `width:${total ? Math.round(done / total * 100) : 0}%` })));
    const rowsP = C.sections.map(s => { const p = lp(s), vd = Core.videoDone(st, s), core = p.requiredDone, pr = s.prac.filter(q => (st.items[q.id] || {}).done).length, ad = s.adv.filter(q => (st.items[q.id] || {}).done).length, done = Core.secDone(st, s), started = vd || core || p.done;
      return el('a', { class: 'pt-row', href: '#v-' + R(s.id), title: FOUR() ? PracticeLevels.rule(p) : null }, el('span', { class: 'pt-topic' }, el('span', { class: 'pt-num' }, s.id), el('b', {}, s.title)),
        el('span', { class: 'pt-cell' }, vd ? el('span', { class: 'status done' }, '✓ Done') : el('span', { class: 'status todo' }, 'Not yet')), cell(core, p.required), ...(FOUR() ? [cell(p.done, p.total), cell(p.correct, p.total)] : [cell(pr, s.prac.length), cell(ad, s.adv.length)]),
        el('span', {}, done ? el('span', { class: 'status done' }, '✓ Complete') : started ? el('span', { class: 'status cur' }, 'In progress') : el('span', { class: 'status todo' }, 'Not started'))); });
    const att = Core.attempts(st).length;
    m.append(el('section', { class: 'card ptable', id: 'unitProgress' }, el('div', { class: 'pc-head' }, el('div', {}, el('span', { class: 'hl' }, `Unit ${Core.UNO}`), el('h2', {}, C.unit.title)), el('a', { class: 'btn small', href: '#u-' + Core.UNO }, 'Open the unit', el('span', { class: 'arr' }, ' →'))),
      el('div', { class: 'pt-row h' }, el('span', {}, 'TOPIC'), el('span', {}, C.sections[0] && C.sections[0].lesson ? 'LESSON' : 'VIDEO'), ...(FOUR() ? ['REQUIRED', 'PRACTICE', 'CORRECT'] : ['CORE', 'PRACTICE', 'ADVANCED']).map(t => el('span', {}, t)), el('span', {}, 'STATUS')), ...rowsP,
      FOUR() ? el('p', { class: 'muted pt-rule', id: 'ptRule' }, 'Required questions finish each lesson and open the next one. Practice counts every question in the 4 levels; Correct counts right answers (mastery).') : null,
      el('div', { class: 'pt-test' }, el('div', {}, el('b', {}, `Unit Test ${Core.UNO}`), el('span', { class: 'muted' }, Core.passed(st) ? 'Passed' : att ? 'Not passed yet' : 'Not taken yet')),
        el('div', {}, el('b', {}, String(att)), el('span', { class: 'muted' }, att === 1 ? 'attempt' : 'attempts')),
        el('div', {}, el('b', {}, rs ? rs.score.toFixed(1) + '%' : '–'), el('span', { class: 'muted' }, 'average first-pass score')),
        el('div', { class: 'btnrow', style: 'margin:0' }, el('a', { class: 'btn small', href: '#result' }, 'Results & history'), el('a', { class: 'btn small primary', href: '#test' }, 'Unit Test', el('span', { class: 'arr' }, ' →'))))));
    const tt = testerTools(); if (tt) m.append(tt);
    m.append(el('p', { class: 'muted' }, el('a', { href: '#privacy-kids' }, 'How Camday looks after your data'), ' – the short version for learners.'));
  }

  /* ---------- leaderboard ---------- */
  const SAMPLE = [{ alias: 'Sample · Nova', score: 91.5, units: 14 }, { alias: 'Sample · Quark', score: 86.0, units: 14 }, { alias: 'Sample · Ion', score: 86.0, units: 14 }, { alias: 'Sample · Proton', score: 78.25, units: 14 }];
  async function viewBoard() {
    const m = $main();
    const hero = el('section', { class: 'lbhero' }); const hin = el('div', { class: 'in' }); hero.append(hin); document.getElementById('wrap').before(hero);
    const holder = el('div'); m.append(holder);
    const live = await Backend.leaderboard(Core.STAGE).catch(() => []);
    const rows = live.filter(r => r.score != null).map(r => ({ alias: r.nickname, score: Number(r.score), units: r.units, me: !!r.is_mine && st && r.nickname === st.alias, src: r.opted_in ? 'Shown' : 'Only you can see this' }));
    if (Backend.mode === 'demo') SAMPLE.forEach(r => rows.push({ ...r, src: 'sample data' }));
    Core.competitionRank(rows);
    hin.append(el('span', { class: 'eyebrow', style: 'color:#F3BF69' }, `CAMBRIDGE ${Core.stageLabel().toUpperCase()}`), el('h1', {}, '🏆 Leaderboard'),
      el('div', { class: 'formula' }, el('b', { style: 'color:#fff' }, 'Ranking score = (Σ first-pass % of each unit) ÷ number of units'), ' — every unit counts equally. Your first-pass % is fixed the moment you first pass a unit; revising or retaking later never changes it. Equal scores share a rank.'));
    const top = rows.slice(0, 3); const order = [top[1], top[0], top[2]];
    hin.append(el('div', { class: 'podium' }, ...order.map((r, k) => r ? el('div', { class: 'p' }, k === 1 ? el('span', { style: 'font-size:30px;animation:floaty 2.2s ease-in-out infinite' }, '👑') : null, el('span', { class: 'av', style: r.me ? 'background:#F3BF69;color:#1C2A3A' : '' }, r.alias.replace('Sample · ', '').slice(0, 1).toUpperCase()), el('b', { class: 'lex' }, r.alias + (r.me ? ' (you)' : '')), el('small', { style: 'color:#C9D6EA' }, r.score.toFixed(2) + '%'),
      el('div', { class: 'blk', style: `height:${[130, 170, 100][k]}px;background:${['#2F6FD6', '#0149AF', '#5B8FDB'][k]}` }, el('b', {}, String(r.rank)))) : el('div', { class: 'p' }))));
    const hidden = st && !(st.learner && st.learner.leaderboard_opt_in);
    if (hidden) holder.append(el('div', { class: 'banner info', id: 'lbHidden' }, el('b', {}, 'You are hidden. '), 'Only you can see your own row. You can show your nickname in ', el('a', { href: '#settings' }, 'Settings'), '.'));
    holder.append(el('div', { class: 'card lbtable' }, el('div', { class: 'lbrow h' }, el('span', {}, 'RANK'), el('span', {}, 'LEARNER'), el('span', {}, 'RANKING SCORE'), el('span', {}, 'UNITS'), el('span', { class: 'xpcol' }, 'VISIBILITY')),
      el('div', { id: 'boardTable' }, ...(rows.length ? rows.map(r => el('div', { class: 'lbrow' + (r.me ? ' me' : ''), role: 'row' }, el('span', { class: 'rk' }, String(r.rank)), el('span', { class: 'who' }, el('span', { class: 'a' }, r.alias.replace('Sample · ', '').slice(0, 1).toUpperCase()), el('b', {}, r.alias + (r.me ? ' (you)' : ''))), el('span', { class: 'sc' }, r.score.toFixed(2) + '%'), el('span', {}, String(r.units)), el('span', { class: 'xpcol muted' }, r.src))) : [el('p', { class: 'muted', style: 'padding:16px 24px' }, 'No ranked learners yet – pass a Unit Test to appear here.')]))),
      el('p', { class: 'muted' }, 'Only nicknames are shown, and only for learners who have switched the leaderboard on.' + (Backend.mode === 'demo' ? ' Rows marked “sample data” are illustrations, not real learners.' : '')));
  }


  /* =====================================================================
     ACCOUNT, PLANS, HELP, LEGAL  (P0 / P1 screens)
     ===================================================================== */
  const ERR = { other_device: 'Your account was signed in on another device.', practised: 'You have practiced this paper, so it can no longer be sat as a timed paper.', not_taken: 'Sit this paper first to see all its solutions.', wrong_question: 'That question is not on this paper.', locked: 'This course is not open yet.', bad_email: 'Please enter a valid email address.', weak_password: 'Use at least 8 characters for your password.', pwned_password: 'This password has appeared in a data leak on another website. Please choose a different one.', email_taken: 'An account with this email already exists – sign in instead.',
    bad_credentials: 'That email and password do not match.', account_disabled: 'This account has been switched off by Camday. Please contact us via Help & contact.', user_banned: 'This account has been switched off by Camday. Please contact us via Help & contact.', admin_only: 'Only administrators can do this.', own_admin: 'You cannot remove your own administrator role.', own_account: 'You cannot switch off your own account.', sign_in: 'Please sign in again.', parental_consent: 'Please tick the parental consent box.', bad_nickname: 'Use a nickname of 2–24 characters.',
    subscription_required: 'This needs an Camday course plan.', locked: 'Finish every lesson or video and every Core question first.', awaiting_marking: 'Your last test is still being marked.', review_first: 'Finish your review questions first.',
    already_passed: 'You have already passed this test.', wrong_paper: 'Please reload the page and try again.', confirm: 'Type the confirmation exactly as shown.', staff_only: 'Staff only.', message: 'Please write a short message.' };
  const errText = e => ERR[e && e.code] || (e && e.detail) || 'Something went wrong. Please try again.';
  const COUNTRIES = [['GB', 'United Kingdom'], ['SG', 'Singapore'], ['MY', 'Malaysia'], ['TH', 'Thailand'], ['VN', 'Vietnam'], ['ID', 'Indonesia'], ['PH', 'Philippines'], ['XX', 'Another country']];
  const field = (label, input, hint) => el('label', { class: 'field' }, el('span', {}, label), input, hint ? el('small', { class: 'muted' }, hint) : null);
  const errBox = () => el('p', { class: 'err', role: 'alert' });
  const narrow = (...kids) => el('section', { class: 'card narrow' }, ...kids);
  /* ---------- log in / sign up: the form on the left, a panel of library drawings on the right ---------- */
  const artOf = (e, size) => (window.CamEmoji && CamEmoji.el(CamEmoji.name(e) || '', size)) || el('span', { class: 'artfb' }, e);
  const authMark = () => el('a', { href: '#welcome', class: 'authmark', 'aria-label': 'Camday – introduction' }, el('img', { src: 'camday_logo.svg', width: 130, height: 30, alt: 'Camday' }));
  const AUTH_ART = {
    signin: { t: 'Welcome back!', d: 'Your lessons, questions and progress in every subject are waiting for you.' },
    signup: { t: 'Learn a little every day', d: 'Start free: the first unit of each subject is open.' },
  };
  // three subjects take turns in the middle of the panel: each has its colour, a big drawing, three drawings on an orbit and a few floating words
  const AUTH_SUBJ = [
    { k: 'sci', name: 'Science', big: '🔬', orbit: ['🧪', '🌱', '🧲'], words: ['H₂O', 'cells', 'forces'] },
    { k: 'math', name: 'Mathematics', big: '📐', orbit: ['🧮', '📊', '📏'], words: ['a² + b²', '½ + ¼', 'π'] },
    { k: 'esl', name: 'English', big: '📖', orbit: ['💬', '🎧', '🔤'], words: ['Hello!', 'ABC', 'read'] },
  ];
  function authArt(kind) {
    const A = AUTH_ART[kind];
    return el('aside', { class: 'authart', 'aria-hidden': 'true' },
      el('div', { class: 'aa-pills' }, ...AUTH_SUBJ.map((S, i) => el('span', { class: 'aa-pill ' + S.k + ' p' + i }, S.name))),
      el('div', { class: 'aa-scene' }, el('span', { class: 'aa-blob b1' }), el('span', { class: 'aa-blob b2' }),
        ...AUTH_SUBJ.map((S, i) => el('div', { class: 'aa-subj ' + S.k + ' s' + i },
          el('div', { class: 'aa-ring' }, ...S.orbit.map((e, j) => el('span', { class: 'aa-orb o' + j }, el('span', { class: 'aa-orb-in' }, artOf(e, 40))))),
          el('div', { class: 'aa-big' }, artOf(S.big, 120)),
          ...S.words.map((w, j) => el('span', { class: 'aa-word w' + j }, w))))),
      el('h2', {}, A.t), el('p', {}, A.d));
  }
  const authShell = (kind, card) => el('div', { class: 'authwrap authsplit' }, card, authArt(kind));

  /* ---------- public landing (Design: "Main" – try the course in small boxes, no sign-up) ---------- */
  /* ---------- home page: choose any course, preview one real lesson (watch + practice), counts, the course's units ---------- */
  const LP_SUBJ = [[0, 'Science', '🔬'], [10, 'Mathematics', '📐'], [20, 'English', '📖']];
  const lpOpen = g => Core.STAGES.includes(g) && !Core.stageLocked(g);
  const lpSubj = g => (g >= 20 ? 'English' : g >= 10 ? 'Mathematics' : 'Science');
  function lpPick(p) {
    const S = UI.lpSel; Object.assign(S, p);
    if (!lpOpen(S.sub + S.n)) { const n = [S.n, ...[1, 2, 3, 4, 5, 6, 7, 8, 9].sort((a, b) => Math.abs(a - S.n) - Math.abs(b - S.n))].find(k => lpOpen(S.sub + k)); if (n) S.n = n; }
    render().then(() => { const t = document.getElementById('try'); if (t) t.scrollIntoView({ block: 'start' }); });
  }
  function coursePicker(S) {
    const ic = e => (window.CamEmoji && CamEmoji.el(CamEmoji.name(e) || '', 26)) || el('span', {}, e);
    return el('div', { class: 'lp-sel', id: 'lpSel' },
      el('div', { class: 'lp-seg', role: 'group', 'aria-label': 'Subject' }, ...LP_SUBJ.map(([k, t, e]) => el('button', { type: 'button', class: 'lp-segb' + (S.sub === k ? ' on' : ''), 'aria-pressed': String(S.sub === k), 'data-sub': k, onclick: () => lpPick({ sub: k }) }, ic(e), t))),
      el('div', { class: 'lp-stg', role: 'group', 'aria-label': 'Stage' }, el('span', { class: 'lp-stgl' }, 'Stage'), ...[1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => { const ok = lpOpen(S.sub + n);
        return el('button', { type: 'button', class: 'lp-stgb' + (S.n === n ? ' on' : ''), 'aria-pressed': String(S.n === n), 'data-n': n, disabled: !ok, title: ok ? `Stage ${n}` : 'Coming soon', onclick: () => lpPick({ n }) }, String(n)); })));
  }
  // a guest opens the chosen course at one topic: its lesson and practice; the menu shows everything else locked
  async function openPreview(g, n) {
    try { if (g !== Core.STAGE) await Loading.overlay(`Opening Cambridge ${Core.stageLabel(g)}`, Core.switchStage(g)); C = Core.C; } catch (x) { toast('This course is coming soon.'); return; }
    startGuest(n);
  }
  const lpMd = t => String(t || '').replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
  function courseDemo(g, host, sub) {
    const D2 = UI.cd = UI.cd && UI.cd.g === g ? UI.cd : { g, step: 'watch', ans: {}, chk: {} };
    const card = el('div', { class: 'card lp-demo', id: 'courseDemo' }, el('p', { class: 'muted', style: 'padding:28px', role: 'status' }, 'Loading the lesson…')); host.append(card);
    (async () => {
      const idx = await (await fetch(`content/stage${g}.json`)).json(), u = idx.units.find(x => x.ready); if (!u) throw new Error('none');
      const d = await (await fetch(`content/${u.id}.json`)).json(), s = d.sections.find(x => x.id === u.n + '.1') || d.sections[0], V = s.lv ? { src: await videoUrl(s.lv), poster: s.lv.poster } : {};
      const qs = (s.req || []).concat(s.prac || []).filter(q => !['say', 'explain', 'para', 'steps'].includes(q.type) && !q.teacher && !JSON.stringify(q).includes('"audio"')).slice(0, 3);
      sub.textContent = `A real lesson from Cambridge ${lpSubj(g)} Stage ${g % 10 || 10}, Unit ${u.n}: ${u.t}. Watch it and try the practice questions.`;
      const panel2 = el('div', { class: 'lp-panel' }), nav2 = el('nav', { class: 'lp-steps', 'aria-label': 'Preview steps' });
      card.innerHTML = '';
      card.append(el('div', { class: 'lp-bar' }, el('span', { class: 'lp-dots', 'aria-hidden': 'true' }, el('i'), el('i'), el('i')), el('span', {}, `Cambridge ${lpSubj(g)} Stage ${g % 10 || 10} · Unit ${u.n}: ${u.t} · ${s.id} ${s.title}`), el('span', { class: 'lp-count' }, 'Free preview')),
        el('div', { class: 'lp-body' }, nav2, panel2));
      const xps = g < 10 && window.CamExp ? idx.units.map(x => ({ n: x.n, m: CamExp.get(x.id) })).filter(x => x.m && x.m.file).slice(0, 1) : [];   // Science: the first unit experiment, its guide video free to watch
      const steps = [['watch', 'Watch', 'The lesson for this topic'], ['practice', 'Practice', 'Questions with instant feedback'], ...(xps.length ? [['xp', 'Experiment', 'A hands-on experiment in every unit']] : []), ['test', 'Test', 'Unit Tests – with an account', true], ['progress', 'Progress', 'Your progress – with an account', true]];
      if (D2.step === 'xp' && !xps.length) D2.step = 'watch';
      const draw2 = () => {
        nav2.innerHTML = ''; panel2.innerHTML = '';
        steps.forEach(([k, t, dsc, lock], i) => { const cur = D2.step === k; nav2.append(el('button', { type: 'button', class: 'lp-step' + (cur ? ' cur' : '') + (lock ? ' locked' : ''), 'aria-current': cur ? 'step' : null, 'data-step': k, onclick: () => { D2.step = k; draw2(); } },
          el('span', { class: 'lp-dot' + (cur ? ' cur' : '') }, lock ? '🔒' : String(i + 1)), el('span', {}, el('b', {}, t), el('br'), el('small', {}, dsc)))); });
        if (D2.step === 'watch') {
          const w = el('div', { class: 'lp-watch' });
          if (V.src) { const v = el('video', { src: V.src, poster: V.poster || null, controls: true, playsinline: true, preload: 'metadata', class: 'lp-video', 'aria-label': `Lesson video: ${s.title}` }), box = el('div', { class: 'lp-screen' }, v); coverFilm(v, box, s, true); w.append(box); }
          else if (s.lesson) w.append(el('div', { class: 'lp-lesson' }, ...s.lesson.filter(b => ['hook', 'idea', 'recall', 'method'].includes(b.k)).slice(0, 3).map(b => el('div', { class: 'lp-lb' }, el('b', {}, b.t), ...(b.p || []).slice(0, 3).map(t => el('p', { html: lpMd(t) }))))));
          else w.append(el('p', {}, s.title), s.lv ? el('p', { class: 'muted' }, 'The film did not load here. Open the lesson to try again.') : '');
          w.append(el('div', { class: 'btnrow between', style: 'margin:0' }, el('span', { class: 'muted' }, 'This is the first topic of the course.'),
            el('button', { type: 'button', class: 'btn gold', id: 'cdOpen', onclick: () => openPreview(g, u.n) }, 'Open this lesson ', el('span', { class: 'arr' }, '→'))));
          panel2.append(w);
        } else if (D2.step === 'practice') {
          const box = el('div', { class: 'lp-prac' }); panel2.append(box);
          if (!qs.length) box.append(el('p', { class: 'muted' }, 'Open the lesson to try its practice questions.'));
          qs.forEach((q, i) => { const host2 = el('div', { class: 'qcard' }), fb = el('div', { 'aria-live': 'polite' });
            QE.renderBody(q, host2, { seed: 'lp' + i, resp: D2.ans[q.id], onChange: r => { D2.ans[q.id] = r; } });
            const chk = () => { let ok = false; try { ok = D2.ans[q.id] != null && !!QE.grade(q, D2.ans[q.id]).ok; } catch (x) { } D2.chk[q.id] = ok; fb.innerHTML = ''; fb.append(el('div', { class: 'lp-fbbox ' + (ok ? 'ok' : 'bad') }, ok ? 'Correct! ' : 'Not quite. ', q.reason && ok ? q.reason : ok ? '' : 'Look again and try once more.')); };
            box.append(el('div', { class: 'card lp-q lp-qopen' }, el('b', { class: 'lp-qp' }, `${i + 1}. ${q.prompt}`), host2, el('div', { class: 'btnrow', style: 'margin:0' }, el('button', { type: 'button', class: 'btn small primary', onclick: chk }, 'Check')), fb)); });
          box.append(el('button', { type: 'button', class: 'btn gold', style: 'align-self:flex-end', onclick: () => openPreview(g, u.n) }, 'Practise more in the lesson ', el('span', { class: 'arr' }, '→')));
        } else if (D2.step === 'xp') {
          const cur = xps[0], f = x => `media/xp/${x.m.file}-guide`;
          panel2.append(el('div', { class: 'lp-watch', id: 'cdXp' },
            el('div', { class: 'lp-screen' }, (v => { gsrc(v, f(cur) + '.mp4'); docUrl(f(cur) + '.jpg').then(u => { if (u) v.poster = u; }); return v; })(el('video', { controls: true, playsinline: true, preload: 'none', class: 'lp-video', 'aria-label': `Experiment guide video: ${cur.m.title}` }))),
            el('p', { style: 'margin:0' }, el('b', {}, `Unit ${cur.n} experiment: ${cur.m.title}. `), 'Every Science unit ends with an experiment on screen: predict, set up a fair test, measure and write a conclusion – with a worksheet to print. Passing it opens the Unit Test.'),
            el('div', { class: 'btnrow between', style: 'margin:0' }, el('span', { class: 'muted' }, 'This guide video is free to watch. The experiments open with a plan.'), el('a', { class: 'btn gold', href: '#signup' }, 'Sign up to do the experiments'))));
        } else panel2.append(el('div', { class: 'lp-center lp-locked' }, el('span', { class: 'lp-lockic', 'aria-hidden': 'true' }, '🔒'), el('h3', {}, D2.step === 'test' ? 'Unit Tests open with an account' : 'Progress is saved in your account'),
          el('p', { class: 'muted' }, 'Create an account and choose a plan to open every lesson, the Unit Tests, the exam papers and your progress page.'),
          el('div', { class: 'btnrow', style: 'justify-content:center' }, el('a', { class: 'btn gold', href: '#signup' }, 'Sign up'), el('a', { class: 'btn ghost', href: '#signin' }, 'Log in'))));
      };
      draw2();
    })().catch(() => { card.innerHTML = ''; card.append(el('p', { style: 'padding:24px' }, 'This lesson could not load. Try another course.')); });
  }
  // counts from content/stats.json (tools/build_stats.py): the whole library, then the chosen course
  function lpStats(g) {
    const sec = el('section', { class: 'lp-stats', id: 'lpStats' }, el('div', { style: 'text-align:center' }, el('small', { class: 'lp-eyebrow gold' }, 'WHAT IS INSIDE'), el('h2', { style: 'margin:6px 0 0' }, 'A whole library for Cambridge Stages 1 to 9')));
    const grid = el('div', { class: 'lp-sgrid' }), line = el('p', { class: 'lp-sline' }); sec.append(grid, line);
    const tile = (n, t, e) => { const b = el('b', { 'data-to': n }, '0'); grid.append(el('div', { class: 'lp-stat' }, el('span', { class: 'lp-sic', 'aria-hidden': 'true' }, (window.CamEmoji && CamEmoji.el(CamEmoji.name(e) || '', 26)) || e), b, el('span', {}, t))); };
    fetch('content/stats.json').then(r => r.json()).then(S => {
      const T = S.total; tile(T.lessons, 'video and picture lessons', '🎬'); tile(T.questions, 'practice questions with feedback', '✏'); tile(T.tests, 'Unit Tests', '📝');
      tile(T.final_primary, 'Primary end-of-stage test papers', '📚'); tile(T.cp_secondary + T.final_secondary, 'Lower Secondary Checkpoint and end-of-stage papers', '🏆');
      const c = S.courses[g]; if (c) line.textContent = `Cambridge ${lpSubj(g)} Stage ${g % 10 || 10}: ${c.units} units · ${c.lessons} lessons · ${c.questions.toLocaleString('en-GB')} practice questions · ${c.tests} Unit Tests`;
      grid.querySelectorAll('[data-to]').forEach(b => { const to = +b.dataset.to, t0 = performance.now(); const step = t => { const k = Math.min(1, (t - t0) / 1200); b.textContent = Math.round(to * (1 - Math.pow(1 - k, 3))).toLocaleString('en-GB'); if (k < 1) requestAnimationFrame(step); }; requestAnimationFrame(step); });
    }).catch(() => sec.remove());
    return sec;
  }
  function lpUnits(g) {
    const grid = el('div', { class: 'lp-ugrid' }), sec = el('section', { class: 'lp-units', id: 'lpUnits' }, el('div', { class: 'btnrow between', style: 'margin:0 0 18px' }, el('h2', { style: 'margin:0' }, `Everything in Cambridge ${lpSubj(g)} Stage ${g % 10 || 10}`),
      el('button', { type: 'button', class: 'btn small', id: 'lpOpenCourse', onclick: () => openPreview(g, ((UI.lpIdx || {}).units || []).filter(u => u.ready).map(u => u.n)[0] || 1) }, 'Open the course ', el('span', { class: 'arr' }, '→'))), grid,
      el('p', { class: 'muted lp-unote' }, `Without an account: the first topic of Units ${Core.PREVIEW.join(' and ')}, its lesson and practice. With a free account: every lesson of Unit ${Core.FREE_UNIT}. With a plan: every unit, the Unit Tests and the exam papers.`));
    fetch(`content/stage${g}.json`).then(r => r.json()).then(idx => { UI.lpIdx = idx;
      // the invitation to try stands only where a visitor may watch (Core.PREVIEW, the same list as the film gate); every other unit shows its lessons and what opens them (PREVIEW-RIGHT-01)
      idx.units.forEach(({ n, t, ready, sections }) => { const head = tag => [unitIcon(n, g), el('span', { class: 'lp-ut' }, el('small', {}, 'UNIT ' + n), el('br'), el('b', {}, t)), tag];
        grid.append(!ready ? el('div', { class: 'card lp-unit off', title: 'Coming soon' }, ...head(el('span', { class: 'lp-tag' }, 'Soon')))
          : Core.PREVIEW.includes(n) ? el('button', { type: 'button', class: 'card lift lp-unit', onclick: () => openPreview(g, n) }, ...head(el('span', { class: 'lp-free' }, `Preview ${n}.1 →`)))
          : el('details', { class: 'card lp-unit lp-more' }, el('summary', {}, ...head(el('span', { class: 'lp-tag' }, 'See the lessons'))),
            el('ul', {}, ...(sections || []).map(x => el('li', {}, `${x.id} ${x.t}`))), el('p', {}, 'These lessons open with an account and a plan. ', el('a', { href: '#signup' }, 'Create an account')))); }); }).catch(() => { });
    return sec;
  }
  // the chosen course's journey: its world and story, what a learner collects, and the map of its units (read-only here; the full map opens on the course page)
  function lpWorld(g) {
    const W = Islands.world(g), sec = el('section', { class: 'lp-world', id: 'lpWorld' }); if (!W) return sec;
    const T = Islands.theme(W), open = () => go('stage-' + g);
    fetch(`content/stage${g}.json`).then(r => r.json()).then(idx => {
      let k = 0; const units = idx.units.filter(u => u.ready).map(u => ({ n: u.n, title: u.t, blurb: '', testDone: false, lessons: (u.sections || []).map(x => ({ id: x.id, title: x.t, unit: u.n, idx: k++, stars: 0, v: [], open: true })) })).filter(u => u.lessons.length);
      if (!units.length) return;
      const S = Islands.story(W, units), nLes = units.reduce((a, u) => a + u.lessons.length, 0), sub = W.subject || 'science';
      let i = 0; const voice = new Audio(), pic = el('div', { class: 'lpw-pic' }), txt = el('p', { class: 'lpw-txt', 'aria-live': 'polite' }), dots = el('div', { class: 'stdots', 'aria-hidden': 'true' });
      const back = el('button', { type: 'button', class: 'btn small', onclick: () => { if (i > 0) { i--; draw(); } } }, '←'), next = el('button', { type: 'button', class: 'btn small primary', id: 'lpwNext', onclick: () => { if (i < S.length - 1) { i++; draw(true); } } }, 'Next →');
      const draw = say => { pic.innerHTML = Islands.storyScene(S[i][0], W, units); txt.textContent = S[i][1]; dots.innerHTML = S.map((x, j) => `<i class="${j === i ? 'on' : ''}"></i>`).join(''); back.disabled = i === 0; next.disabled = i === S.length - 1;
        voice.pause(); if (say) { voice.src = Islands.voice(W, 'story', i + 1); voice.play().catch(() => { }); } };
      const listen = el('button', { type: 'button', class: 'btn small', onclick: () => draw(true) }, '🔊 Listen');   // worlds without recorded voices just stay quiet
      const prize = (art, t, d) => el('div', { class: 'lpw-prize' }, el('span', { class: 'lpw-pa', 'aria-hidden': 'true' }, art), el('b', {}, t), el('small', {}, d));
      const ic = n => AtomicIcons.ic(n, { size: 30 }), svg = h => el('span', { html: h });
      const gem = { science: 'specimen', maths: 'number gem', esl: 'word gem' }[sub];
      sec.append(el('div', { class: 'lp-head' }, el('small', { class: 'lp-eyebrow' }, 'THE JOURNEY'), el('h2', {}, W.title),
          el('p', {}, `${T.go[0].toUpperCase() + T.go.slice(1)} through ${units.length} ${T.groups} with ${T.guide}, the ${T.kind}. Every lesson is ${T.a} ${T.place} on the map.`)),
        el('div', { class: 'lpw-grid' },
          el('div', { class: 'card lpw-story' }, el('div', { class: 'lpw-sh' }, el('span', { class: 'lpw-guide', html: `<svg viewBox="-50 -45 100 70" width="64" aria-hidden="true">${Islands.turtle(1, W)}</svg>` }), el('b', {}, 'The story')), pic, txt,
            el('div', { class: 'btnrow between', style: 'margin:0' }, dots, el('div', { class: 'btnrow', style: 'margin:0' }, listen, back, next))),
          el('div', { class: 'lpw-prizes' },
            prize(ic('star'), `${nLes * 3} stars`, 'Up to 3 in every lesson: Discover, Investigate, Apply'),
            prize(ic('notebook'), 'Explorer’s notebook', 'A rule or trick from every lesson, kept for revision'),
            prize(ic('folders'), `${nLes} ${gem}s`, `One for the cabinet each time a lesson is finished`),
            prize(svg(Islands.journeyBadge(W, true)), `${Islands.subjName(W)} Stage ${W.level || W.key} badge`, `Pass all ${units.length} Unit Tests to win it`),
            prize(svg(`<svg viewBox="-160 -120 320 220" aria-hidden="true">${Islands.treasure(true, g)}</svg>`), 'The treasure and a certificate', `At the end of ${Islands.placeName(W)}`))),
        el('div', { class: 'lpw-map' }, el('div', { class: 'lpw-sea', style: `background:${T.bg}`, html: Islands.map(W, units, window.innerWidth < 700, {}) }),
          el('div', { class: 'lpw-fade' }, el('button', { type: 'button', class: 'btn gold', id: 'lpwOpen', onclick: open }, 'Open the whole map ', el('span', { class: 'arr' }, '→')))));
      draw();
    }).catch(e => console.error('lpWorld', e));
    return sec;
  }
  function viewLanding() {
    const m = $main(); document.getElementById('wrap').classList.add('landing');
    const level = (badge, t, d, tag, open, on) => el(open ? 'button' : 'div', { class: 'card lift lp-level' + (open ? '' : ' off'), type: open ? 'button' : null, onclick: on || null },
      el('span', { class: 'pop lp-badge' + (open ? ' on' : '') }, badge), el('span', { class: 'lp-lt' }, el('b', {}, t), el('br'), el('small', {}, d)), el('span', { class: 'lp-tag' + (open ? ' open' : '') }, tag));
    const scrollTry = () => document.getElementById('try').scrollIntoView({ behavior: 'smooth', block: 'start' });
    document.getElementById('wrap').before(el('div', { class: 'newsstrip' }, el('span', {}, 'New from 1 January 2027: 6-month and 1-year plans – the 1-year plan adds Tutor Camday'), el('a', { href: '#news' }, 'See what is new  ›')));
    document.getElementById('wrap').before(el('section', { class: 'lp-hero dots' }, el('div', { class: 'lp-hero-in' },
      el('div', { class: 'lp-hero-txt' },
        el('span', { class: 'lp-pill' }, el('span', { class: 'lp-ping' }, el('i'), el('i')), 'Science · Mathematics · English · Stages 1 to 9'),
        el('h1', {}, 'Try the whole course.', el('br'), el('span', {}, 'Right here, right now.')),
        el('p', {}, 'No sign-up. Choose any subject and stage, watch a real lesson and try its practice questions — all on this page.'),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn primary big shine', type: 'button', id: 'heroStart', onclick: scrollTry }, 'Start the tour ', el('span', { class: 'arr' }, '↓')),
          el('button', { class: 'btn big', type: 'button', id: 'heroGuest', onclick: startGuest }, 'Open a free lesson'))),
      (() => { // course picker: subject + stage → the course page
        const subj = el('select', { id: 'pickSubj', 'aria-label': 'Subject' }, el('option', { value: '0' }, 'Science'), el('option', { value: '10' }, 'Mathematics'), el('option', { value: '20' }, 'English (ESL)'));
        const stg = el('select', { id: 'pickStage', 'aria-label': 'Stage' }, ...[1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => el('option', { value: n, selected: n === 7 ? '' : null }, `Stage ${n}`)));
        const view = () => { const g = Number(subj.value) + Number(stg.value); go(Core.subjectKeys(Number(stg.value)).includes(g) && !Core.stageLocked(g) ? 'stage-' + g : 'courses'); };
        const feat = (svg, t) => el('span', { class: 'lp-feat' }, el('i', { 'aria-hidden': 'true', html: svg }), el('b', {}, t));
        const ic = n => (window.CamEmoji && CamEmoji.el(n, 30) || { outerHTML: '' }).outerHTML;
        return el('div', { class: 'lp-levels' },
          el('b', { class: 'lp-picklab' }, 'Explore the courses for Cambridge Stages 1 to 9'),
          el('div', { class: 'lp-pick', id: 'coursePick' }, el('span', { class: 'lp-picktag' }, 'Choose a course'),
            el('label', { class: 'lp-pf' }, el('span', {}, 'Subject'), subj), el('label', { class: 'lp-pf' }, el('span', {}, 'Stage'), stg),
            el('button', { class: 'btn primary', type: 'button', id: 'pickView', onclick: view }, 'View ', el('span', { class: 'arr' }, '→'))),
          el('div', { class: 'lp-feats' }, feat(ic('play'), 'Lessons that ask questions'), feat(ic('pencil'), 'Practice for every topic'), feat(ic('medal'), 'Unit Tests and a certificate')));
      })())));

    // ---- the four-box demo ----
    const SEL = UI.lpSel = UI.lpSel || { sub: 0, n: 7 }, G = SEL.sub + SEL.n;
    const sub0 = el('p', { id: 'lpSub' }, 'Loading a real lesson…');
    const demoHost = el('div', { id: 'lpDemo' });
    m.append(el('section', { id: 'try', class: 'lp-try' }, el('div', { class: 'lp-head' }, el('h2', {}, 'Learn it, practice it, prove it'), sub0), coursePicker(SEL), demoHost));
    courseDemo(G, demoHost, sub0);
    m.append(lpWorld(G));
    m.append(lpStats(G));
    m.append(lpInside());

    // ---- the units of the chosen course ----
    m.append(lpUnits(G));
    // ---- how it works ----
    const step = (n, cls, t, d) => el('div', { class: 'card lift lp-how' }, el('span', { class: 'lp-num ' + cls }, String(n)), el('b', {}, t), el('p', { class: 'muted', style: 'margin:0' }, d));
    m.append(el('section', { class: 'lp-hows' }, el('div', { style: 'text-align:center' }, el('small', { class: 'lp-eyebrow gold' }, 'HOW IT WORKS'), el('h2', { style: 'margin:6px 0 0' }, 'Three steps to start')),
      el('div', { class: 'lp-hgrid' }, step(1, 'b', 'Try it straight away', 'Choose a subject and stage above and open its first topic – no account needed. Watch and practice; your progress is kept on this device.'),
        step(2, 'g', 'Create an account and choose a plan', 'A parent signs up for a child under 16. Choose the stage and subjects; a short placement quiz helps you pick the right stage.'),
        step(3, 'gr', 'Learn, keep your streak, pass the test', 'Lessons, practice and a Unit Test for every topic. Learn a little every day to grow your streak.')),
      el('div', { style: 'text-align:center' }, el('a', { class: 'btn gold', href: '#signup' }, 'Create a free account'), el('a', { class: 'lp-prices', id: 'lpPrices', href: '#pricing' }, 'See prices ', el('span', { class: 'arr' }, '→')))));
    m.append(faq());
  }
  // what a family gets in every course – the detail parents ask for before paying
  function lpInside() {
    const ic = n => { const e = window.CamEmoji && CamEmoji.el(n, 34); return e || el('span', {}); };
    const box = (icon, t, d) => el('div', { class: 'card lift lp-in' }, el('span', { class: 'lp-ini', 'aria-hidden': 'true' }, ic(icon)), el('b', {}, t), el('p', { class: 'muted' }, d));
    return el('section', { class: 'lp-inside', id: 'inside' }, el('div', { style: 'text-align:center' }, el('small', { class: 'lp-eyebrow gold' }, 'INSIDE EVERY COURSE'), el('h2', { style: 'margin:6px 0 0' }, 'Everything a learner needs for the school year'),
        el('p', { class: 'muted' }, 'Each course follows the Cambridge stage unit by unit, so it fits what the class is doing at school.')),
      el('div', { class: 'lp-ingrid' },
        box('play', 'Lessons that ask questions', 'A short video for every lesson. It stops to ask a question, so the learner thinks instead of just watching. Subtitles and a transcript are included.'),
        box('book', 'Read the lesson + lesson book', 'The same lesson as illustrated notes, with “Your turn” questions and common mistakes – and a PDF book for every unit to print or revise from.'),
        box('pencil', 'Practice with instant feedback', 'Core questions for every topic, then * Advanced ones. A wrong answer gets a hint and a second try, then a step-by-step explanation.'),
        box('testtube', 'Unit experiments', 'Every Science unit ends with a hands-on experiment on screen: predict, plan a fair test, measure, conclude. A worksheet to print goes with it.'),
        box('medal', 'Unit Tests and a certificate', 'A test for every unit, marked by Camday – written answers too. Pass the stage to earn the certificate.'),
        box('clipboard', 'Exam papers', 'End-of-stage and Checkpoint-style papers with a timer, so exam day is not the first time.'),
        box('target', 'Placement quiz', 'A short quiz at sign-up shows which units of the stage before are not secure yet.'),
        box('speech', 'Tutor Camday and speaking', 'In the 1-year plan: an AI tutor that gives hints for any lesson, and a spoken conversation about each lesson.')));
  }
  function faq() {
    const qa = [['Who is Camday for?', 'Learners aged about 5–14 following Cambridge Primary or Lower Secondary Science, Mathematics or English (Stages 1 to 9), at an international or bilingual school or studying at home.'],
      ['Do I need an account?', 'Not to look around: on this page you can open the first topic of any course – its lesson and practice. Every other lesson, the Unit Tests and the exam papers open when you create an account and choose a plan.'],
      ['Which stage should I choose?', 'The stage your school year is studying. When you sign up you can take a short quiz on the stage before, per subject, and see which units are not secure yet.'],
      ['Can I study more than one stage?', 'One learner account studies one stage at a time, in one, two or all three subjects. When 70% of its practice is done and 70% of its Unit Tests are passed, you can move on to another stage.'],
      ['Is it a subscription?', 'No. You pay once for 6 months or for 1 year, for one, two or all three subjects of your stage. Nothing renews by itself. When the plan ends the course closes; your progress is kept, and you can renew at any time.'],
      ['What is the difference between the two plans?', `Both open everything in the course: lessons, reading notes and lesson books, practice, experiments, Unit Tests and exam papers. The 1-year plan costs ${OFF12}% less than two 6-month plans and adds Tutor Camday – an AI tutor you can ask about any lesson – and speaking practice with the Tutor.`],
      ['What is Tutor Camday?', 'An AI tutor inside the course. It knows the lesson you are on, gives a hint first and helps you reach the answer yourself. It is closed during tests. Speaking with the Tutor is a short spoken conversation about each lesson, with feedback.'],
      ['Will my parents know how I am doing?', 'The parent who opened the account can switch on study reports: an email every week and when a unit is finished. It can be switched off at any time in Settings.'],
      ['How are Unit Tests marked?', 'Multiple-choice, diagram and data questions are marked automatically. Written answers are marked by the Camday teaching team; you get a notification when it is done.'],
      ['Can I delete my data?', 'Yes. In Settings you can download everything we hold about you or delete your account, which removes all your learning records.']];
    return el('section', { class: 'card' }, el('h2', {}, 'Questions'), ...qa.map(([q, a]) => el('details', { class: 'faq' }, el('summary', {}, q), el('p', {}, a))));
  }

  /* ---------- sign up (3 steps, Mathspace style) / sign in ---------- */
  // ---- News: announcements + the roadmap of coming features (admins edit both in Admin → News & roadmap) ----
  async function viewNews() {
    const m = $main();
    pageHero('NEWS', 'What’s new and what’s coming', 'Announcements from the Camday team and the features we are building next. Dates are our current plan and may move.');
    const [ann, road] = await Promise.all([Backend.announcements().catch(() => []), (Backend.roadmap ? Backend.roadmap() : Promise.resolve([])).catch(() => [])]);
    const when = d => { try { return new Date(d).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' }); } catch (e) { return ''; } };
    m.append(el('section', { class: 'card', id: 'newsList' }, el('h2', {}, 'Latest news'),
      ann.length ? el('div', { class: 'newslist' }, ...ann.map(a => el('article', { class: 'newsit' + (a.level === 'warn' ? ' warn' : '') }, el('small', { class: 'muted' }, when(a.created_at)), el('h3', {}, a.title), a.body ? el('p', {}, a.body) : null)))
        : el('p', { class: 'muted' }, 'No news right now – check back soon.')));
    // a timeline: what is live, what we are building now, what comes next
    const COLS = [['released', 'Released', 'Already on Camday'], ['building', 'Being built', 'What we are working on now'], ['planned', 'Planned', 'What comes next']];
    const tl = el('div', { class: 'roadmap tline', id: 'roadmap' }, ...COLS.map(([k, h, sub]) => { const items = road.filter(x => x.status === k);
      return el('section', { class: 'rmcol rm-' + k }, el('span', { class: 'rmdot', 'aria-hidden': 'true' }), el('span', { class: 'rmlab' }, h), el('h3', {}, sub),
        ...(items.length ? items.map(x => el('article', { class: 'rmit' }, el('b', {}, x.title), el('div', { class: 'rmmeta' }, x.target ? el('span', { class: 'rmwhen' }, x.target) : null, x.tag ? el('span', { class: 'rmtag' }, x.tag) : null), x.body ? el('p', {}, x.body) : null))
          : [el('p', { class: 'muted' }, 'Nothing here yet.')])); }));
    m.append(el('section', { class: 'card rmcard' }, el('span', { class: 'rmlab big' }, 'Roadmap'), el('h2', {}, 'What is live, and what comes next'), tl));
  }
  // ---- sign-up (B2C): account → about you and your school → choose ONE stage → choose a plan (one subject or the whole stage) ----
  const SCHOOL_YEARS = [['Year 1 / Kindergarten', 1], ['Year 2 / Grade 1', 2], ['Year 3 / Grade 2', 3], ['Year 4 / Grade 3', 4], ['Year 5 / Grade 4', 5], ['Year 6 / Grade 5', 6], ['Year 7 / Grade 6', 7], ['Year 8 / Grade 7', 8], ['Year 9 / Grade 8', 9], ['Year 10 / Grade 9', 9], ['Other', 0]];
  const SUBJ_NAME = k => (k >= 20 ? 'English (ESL)' : k >= 10 ? 'Mathematics' : 'Science'), SUBJ_ICON = k => (k >= 20 ? '🗣' : k >= 10 ? '📐' : '🔬');
  const priceNum = s => Number(String(s).replace(/[^\d.]/g, '')) || 0;
  const money = (n, like) => { const m = String(like).match(/^(\D*)[\d.,]+(.*)$/) || ['', '', '']; return m[1] + n.toLocaleString('en-GB') + m[2]; };
  const BUNDLE = () => (window.ATOMIC_CONFIG || {}).bundlePrice || 'US$119';
  const PAIR = () => (window.ATOMIC_CONFIG || {}).pairPrice || 'US$95';
  const priceFor = n => (n <= 0 ? '–' : n === 1 ? PRICE : n === 2 ? PAIR() : BUNDLE());   // 1 subject, 2 subjects, 3 subjects (whole stage)
  const lvName = lv => (lv <= 6 ? 'Cambridge Primary' : 'Cambridge Lower Secondary');
  function viewSignup() {
    const m = $main(); const e = errBox(); const F = UI.su = UI.su || { step: 1 };
    const card = el('section', { class: 'card narrow signup authcard' }); m.append(authShell('signup', card)); document.getElementById('wrap').classList.add('authpage');
    const { bi, t2, nt } = Family;
    const dots = () => el('div', { class: 'steps', 'aria-label': `Step ${F.step} of 5` }, ...[1, 2, 3, 4, 5].map(i => el('span', { class: i < F.step ? 'done' : i === F.step ? 'on' : '' }, String(i))));
    const next = () => { e.textContent = ''; F.step++; draw(); }, back = () => { e.textContent = ''; F.step--; draw(); };
    const open = lv => Core.subjectKeys(lv).filter(k => !Core.stageLocked(k));
    // placement quiz after choosing a stage (2–9): questions from the previous stage's units, marked in the browser.
    // shortcut: uses each unit's practice questions (their answers are already public), not the Unit Test papers – those keys stay on the server, and there is no account yet to mark them for
    function placement() {
      const P = F.pl, lv = P.from, pv = lv - 1;
      window.scrollTo(0, 0);
      const done = g => { if (Object.keys(P.done || {}).length) F.plDone = { quiz_stage: pv, at: new Date().toISOString(), results: P.done };   // kept with the account once it exists
        F.pl = null; if (g !== F.stage) { F.stage = g; F.plan = null; F.pick = null; } next(); };
      const backBtn = () => el('button', { class: 'btn ghost', type: 'button', onclick: () => { F.pl = null; draw(); } }, '← Back');
      const D = P.done = P.done || {}, any = Object.keys(D).length > 0, left = open(pv).filter(k => !D[k]);
      // the quiz runs in its own box over the page (X closes it at any time); the card behind keeps the subject list
      const inBox = P.phase !== 'offer';
      const quit = () => { P.phase = 'offer'; P.qs = null; draw(); };
      let T = card, closeQuiz = quit;
      if (inBox) {
        const total = P.qs ? P.qs.length : 0, prog = P.phase === 'test' ? Math.round(P.i / total * 100) : P.phase === 'load' ? 0 : 100;
        const close = el('button', { class: 'plbox-x', type: 'button', id: 'plClose', 'aria-label': 'Close the quiz', title: 'Close the quiz',
          onclick: () => (P.phase === 'test' && Object.keys(P.ans || {}).length ? modal('Leave the quiz?', 'Your answers so far will not be kept. You can take this quiz again later, or skip it.', [{ t: 'Keep going', cls: 'ghost' }, { t: 'Leave the quiz', cls: 'primary', on: quit }]) : quit()) }, AtomicIcons.ic('x', { plain: true, size: 18 }));
        T = el('div', { class: 'plbox-body' }); closeQuiz = () => close.click();
        const box = el('div', { class: 'plbox', role: 'dialog', 'aria-modal': 'true', 'aria-label': `${SUBJ_NAME(P.k)} quiz` },
          el('div', { class: 'plbox-in' },
            el('div', { class: 'plbox-top' }, el('span', { class: 'plbox-ic', 'aria-hidden': 'true' }, SUBJ_ICON(P.k)), el('b', {}, `${SUBJ_NAME(P.k)} · Stage ${pv} quiz`),
              P.phase === 'test' ? el('span', { class: 'plbox-n' }, `${P.i + 1} / ${total}`) : null, close),
            el('div', { class: 'plbox-bar', 'aria-hidden': 'true' }, el('i', { style: `width:${prog}%` })), T));
        box.addEventListener('keydown', ev => { if (ev.key === 'Escape') close.click(); });
        m.append(box); setTimeout(() => { const f = box.querySelector('input,button.opt,[role=radio]') || close; try { f.focus({ preventScroll: true }); } catch (x) { } }, 0);
      }
      if (P.phase === 'offer' || inBox) {
        card.append(dots(), el('h1', {}, any ? 'Your quiz results' : `Check your Stage ${pv} first?`),
          el('p', { class: 'muted' }, `A short quiz (about 15–20 minutes) for each subject, with questions from every Stage ${pv} unit. It shows which units you know well before you start Stage ${lv}. Take one, two or all three quizzes – or skip them.`),
          el('div', { class: 'su-plans pl-subj', role: 'group', 'aria-label': 'Quiz subject' }, ...open(pv).map(k => el('button', { type: 'button', class: 'su-plan subj' + (D[k] ? ' on' : ''), 'data-pl': k, onclick: () => { if (D[k]) { P.k = k; P.res = D[k]; P.phase = 'result'; draw(); } else start(k); } },
            el('span', { class: 'su-pi', 'aria-hidden': 'true' }, SUBJ_ICON(k)), el('span', { class: 'su-pt' }, el('b', {}, `${SUBJ_NAME(k)} quiz`), el('small', {}, D[k] ? `Done · ${D[k].pct}% · see the result` : `Stage ${pv} units`)),
            D[k] ? el('b', { class: 'su-pp' + (D[k].pct < 50 ? ' pl-lowp' : '') }, D[k].pct + '%') : null))),
          e, el('div', { class: 'btnrow between' }, backBtn(),
            any ? el('button', { class: 'btn ghost', type: 'button', id: 'plRedo2', onclick: () => { P.phase = 'confirm'; draw(); } }, `Study Stage ${pv} again`) : null,
            el('button', { class: 'btn primary', type: 'button', id: 'plSkip', onclick: () => done(lv) }, any ? `Continue to Stage ${lv}` : `Skip – go to Stage ${lv}`, el('span', { class: 'arr' }, ' →'))));
      }
      if (P.phase === 'load') {
        T.append(el('h1', {}, `${SUBJ_NAME(P.k)} quiz`), el('p', { class: 'muted', role: 'status' }, 'Getting your questions ready…'));
      } else if (P.phase === 'test') {
        const i = P.i, it = P.qs[i], host = el('div', { class: 'qcard pl-q' });
        T.append(el('h1', {}, `Question ${i + 1} of ${P.qs.length}`),
          el('p', { class: 'muted' }, `Unit ${it.n}: ${it.t}`), el('p', { class: 'qp' }, it.q.prompt), host);
        QE.renderBody(it.q, host, { seed: 'pl' + i, resp: P.ans[it.q.id], onChange: r => { P.ans[it.q.id] = r; } });
        const last = i === P.qs.length - 1;
        T.append(el('div', { class: 'btnrow between' },
          el('button', { class: 'btn ghost', type: 'button', onclick: () => { if (i) { P.i--; draw(); } else closeQuiz(); } }, '← Back'),
          el('button', { class: 'btn primary', type: 'button', id: 'plNext', onclick: () => { if (last) mark(); else P.i++; draw(); } }, last ? 'See my results' : 'Next question', el('span', { class: 'arr' }, ' →'))));
      } else if (P.phase === 'result') {
        const R = P.res, back = R.pct < 50, weak = R.units.filter(u => u.pct < 60);
        const chart = el('div', { class: 'pl-chart', role: 'list', 'aria-label': `Your Stage ${pv} results by unit` }, ...R.units.map(u => el('div', { class: 'pl-row' + (u.pct < 60 ? ' low' : ''), role: 'listitem' },
          el('span', { class: 'pl-u' }, `Unit ${u.n}: ${u.t}`), el('span', { class: 'pl-bar', 'aria-hidden': 'true' }, el('i', { style: `width:${Math.max(u.pct, 2)}%` })),
          el('b', {}, `${u.right}/${u.total}`), el('span', { class: 'sr-only' }, u.pct < 60 ? ' – not secure yet' : ' – secure'))));
        T.append(el('h1', { id: 'plScore' }, `${SUBJ_NAME(P.k)}: you scored ${R.pct}%`), chart,
          el('p', { class: 'pl-key muted' }, el('span', { class: 'pl-dot' }), 'Green: secure · ', el('span', { class: 'pl-dot low' }), `Orange: below 60%, not secure yet`),
          el('div', { class: 'banner ' + (back ? 'adv' : 'info'), id: 'plAdvice' }, back
            ? [el('b', {}, `We suggest studying Stage ${pv} again first. `), `Your score is below 50%, so Stage ${lv} may feel hard. Stage ${pv} will build what you need.`]
            : weak.length ? [el('b', {}, `You can start Stage ${lv}. `), `Practise these Stage ${pv} units a little more: ${weak.map(u => 'Unit ' + u.n).join(', ')}. You can also choose to study Stage ${pv} again.`]
              : [el('b', {}, `Well done – you are ready for Stage ${lv}! `), `Every Stage ${pv} unit is secure.`]),
          left.length ? el('p', {}, el('button', { class: 'btn', type: 'button', id: 'plMore', onclick: () => { P.phase = 'offer'; draw(); } }, `Take another quiz (${left.map(SUBJ_NAME).join(' or ')})`)) : '',
          el('div', { class: 'btnrow between' },
            el('button', { class: 'btn ' + (back ? 'primary' : 'ghost'), type: 'button', id: 'plRedo', onclick: () => { P.phase = 'confirm'; draw(); } }, `Study Stage ${pv} again`),
            el('button', { class: 'btn ' + (back ? 'ghost' : 'primary'), type: 'button', id: 'plGo', onclick: () => done(lv) }, `Choose my Stage ${lv} plan`, el('span', { class: 'arr' }, ' →'))));
      } else if (P.phase === 'confirm') {
        T.append(el('h1', {}, `Sign up for Stage ${pv}?`), el('p', {}, `Are you sure you want to study Stage ${pv} instead of Stage ${lv}? All your subjects will be Stage ${pv}. When you finish it, you can move on to Stage ${lv}.`),
          el('div', { class: 'btnrow between' }, el('button', { class: 'btn ghost', type: 'button', id: 'plNo', onclick: () => done(lv) }, `No, keep Stage ${lv}`),
            el('button', { class: 'btn primary', type: 'button', id: 'plYes', onclick: () => done(pv) }, `Yes, Stage ${pv}`)));
      }
      async function start(k) {
        P.k = k; P.phase = 'load'; draw();
        try {
          const idx = await (await fetch(`content/stage${k}.json`)).json(), units = idx.units.filter(u => u.ready), per = units.length <= 9 ? 3 : 2;
          const packs = await Promise.all(units.map(u => fetch(`content/${u.id}.json`).then(r => { if (!r.ok) throw new Error('content'); return r.json(); })));
          const ok = q => !['say', 'explain', 'para'].includes(q.type) && !q.audio && !q.teacher;   // markable in the browser, no recording needed
          P.qs = []; units.forEach((u, j) => { const secs = packs[j].sections, seed = String(Math.random()), core = QE.shuffle(secs.flatMap(s => (s.req || []).filter(ok)), seed), more = QE.shuffle(secs.flatMap(s => (s.prac || []).filter(ok)), seed + 'p');
            core.concat(more).slice(0, per).forEach(q => P.qs.push({ q, n: u.n, t: u.t })); });
          if (!P.qs.length) throw new Error('empty');
          P.ans = {}; P.i = 0; P.phase = 'test';
        } catch (x) { P.phase = 'offer'; e.textContent = 'The quiz could not load. Check your connection and try again, or skip it.'; }
        draw();
      }
      function mark() {
        const by = {}; P.qs.forEach(({ q, n, t }) => { const u = by[n] = by[n] || { n, t, right: 0, total: 0 }; u.total++; let r = false; try { r = P.ans[q.id] != null && !!QE.grade(q, P.ans[q.id]).ok; } catch (x) { } if (r) u.right++; });
        const units = Object.values(by).sort((a, b) => a.n - b.n); units.forEach(u => { u.pct = Math.round(u.right / u.total * 100); });
        const right = units.reduce((s, u) => s + u.right, 0); P.res = P.done[P.k] = { units, pct: Math.round(right / P.qs.length * 100) }; P.phase = 'result'; if (window.Sfx) Sfx.play('da-nop', { keep: true });
      }
    }
    function draw() {
      card.innerHTML = ''; m.querySelectorAll('.plbox').forEach(b => b.remove());
      if (F.step === 3 && F.pl) placement();
      else if (F.step === 1) {
        // who is opening the account comes first: a child under 16 is told to fetch a parent and nothing at all is kept
        const who = (v, id, ic, vi, vd, en, ed) => el('button', { type: 'button', class: 'whocard' + (F.who === v ? ' on' : ''), id, 'aria-pressed': String(F.who === v), onclick: () => { if (F.who !== v) Object.assign(F, { who: v, asking: false, agree: null, birthYear: null }); draw(); } }, artIcon(ic, 40), el('span', {}, el('b', {}, ...bi(vi, en)), el('small', {}, ...bi(vd, ed))));
        card.append(dots(), el('h1', {}, 'Create your account'), nt('div', { class: 'whogrid', role: 'group', 'aria-label': t2('Ai đang đăng ký?', 'Who is signing up?') },
          who('parent', 'whoParent', 'family', 'Cha, mẹ hoặc người giám hộ', 'Đăng ký cho con dưới 16 tuổi', 'Parent or guardian', 'For a child under 16'), who('self', 'whoSelf', 'backpack', 'Học sinh từ 16 tuổi', 'Tự đăng ký cho mình', 'Learner of 16 or over', 'For myself'),
          who('child', 'whoChild', 'boy', 'Học sinh dưới 16 tuổi', 'Nhờ cha mẹ đăng ký', 'Learner under 16', 'Ask a parent')));
        if (F.who === 'child') {
          const link = location.origin + location.pathname + '#signup', ok = el('span', { class: 'muted', 'aria-live': 'polite' });
          card.append(nt('div', { class: 'form', id: 'askParent' }, el('p', {}, ...bi('Con dưới 16 tuổi thì cha, mẹ hoặc người giám hộ mở tài khoản cho con. Con đưa máy cho cha mẹ, hoặc gửi đường dẫn này. Camday không lưu gì về con ở bước này.', 'If you are under 16, a parent or guardian opens the account. Hand them this device, or send them this link. Camday keeps nothing about you here.')),
            el('div', { class: 'btnrow' }, el('button', { class: 'btn primary', type: 'button', id: 'askCopy', onclick: async () => { try { if (navigator.share) await navigator.share({ title: 'Camday', url: link }); else { await navigator.clipboard.writeText(link); ok.textContent = t2('Đã chép đường dẫn.', 'Link copied.'); } } catch (x) { ok.textContent = link; } } }, ...bi('Gửi đường dẫn cho cha mẹ', 'Send the link to a parent')), ok),
            el('p', {}, el('a', { href: '#home' }, ...bi('Trong lúc chờ, con xem thử một bài', 'While you wait, try one lesson')))));
        } else if (F.who && F.asking) {
          card.append(nt('h2', {}, ...bi('Xác nhận email', 'Confirm your email address')), Family.codeBox({ to: F.email, back: () => { F.asking = false; draw(); }, send: () => Backend.signupCode(F.email),
            check: async code => { const r = await Backend.signupCheck(F.email, code); if (r.taken) { F.asking = false; draw(); card.append(nt('p', { class: 'banner adv', id: 'suTaken' }, ...bi('Email này đã có tài khoản Camday. ', 'This address already has a Camday account. '), el('a', { href: '#signin' }, t2('Đăng nhập', 'Log in')), ' · ', el('a', { href: '#forgot' }, t2('Quên mật khẩu', 'Forgotten password')))); return; }
              Object.assign(F, { ticket: r.ticket, ticketFor: F.email, asking: false }); next(); } }));
        } else if (F.who) {
          const parent = F.who === 'parent', name = el('input', { type: 'text', id: 'suName', autocomplete: 'name', value: F.name || '', maxlength: 80 }), email = el('input', { type: 'email', id: 'suEmail', autocomplete: 'email', value: F.email || '' }), pw = el('input', { type: 'password', id: 'suPw', autocomplete: 'new-password', value: F.password || '' });
          card.append(el('div', { class: 'form' }, field('Your full name', name, parent ? t2('Họ tên của bạn, không phải của con.', 'Your own name, not the child’s.') : 'Printed on your certificate. Only your first name is shown in the app.'),
            field('Email', email, parent ? t2('Email của bạn. Camday gửi mã xác nhận tới đây.', 'Your own address. Camday sends a code there.') : t2('Camday gửi mã xác nhận tới đây.', 'Camday sends a code there.')), field('Password', pw, 'At least 8 characters.'), e,
            el('button', { class: 'btn primary', type: 'button', id: 'suNext1', onclick: () => {
              if (name.value.trim().length < 2) { e.textContent = 'Please enter your name.'; return; }
              if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim())) { e.textContent = ERR.bad_email; return; }
              if (pw.value.length < 8) { e.textContent = ERR.weak_password; return; }
              Object.assign(F, { name: name.value.trim(), email: email.value.trim(), password: pw.value });
              if (F.ticket && F.ticketFor === F.email) { next(); return; } F.asking = true; e.textContent = ''; draw(); } }, 'Next', el('span', { class: 'arr' }, ' →'))));
        }
        card.append(el('p', { class: 'muted' }, 'Already have an account? ', el('a', { href: '#signin' }, 'Log in')));
      } else if (F.step === 2) {
        const now = new Date().getFullYear(), parent = F.who === 'parent', years = parent ? Array.from({ length: 12 }, (_, i) => now - 5 - i) : Array.from({ length: now - 16 - 2004 }, (_, i) => now - 16 - i);
        const by = el('select', { id: 'suYear' }, el('option', { value: '' }, 'Choose…'), ...years.map(y => el('option', { value: y }, `${y} (about ${now - y} years old)`)));
        const gr = el('select', { id: 'suGrade' }, el('option', { value: '' }, 'Choose…'), ...SCHOOL_YEARS.map(([y]) => el('option', { value: y }, y)));
        const child = el('input', { type: 'text', id: 'suChild', maxlength: 24, value: F.child || '', autocomplete: 'off' });
        const school = el('input', { type: 'text', id: 'suSchool', maxlength: 120, value: F.school || '', placeholder: 'optional', autocomplete: 'organization' });
        const mum = el('input', { type: 'email', id: 'suParent', autocomplete: 'off', value: F.parentEmail || '', placeholder: 'optional' });
        by.value = F.birthYear || ''; gr.value = F.grade || '';
        // only the year is asked; in the year of the 16th birthday one more question settles who decides
        const s16 = el('select', { id: 'su16' }, el('option', { value: '' }, t2('Chọn…', 'Choose…')), el('option', { value: 'no' }, t2('Chưa', 'Not yet')), el('option', { value: 'yes' }, t2('Rồi, đã đủ 16', 'Yes, already 16'))), box16 = nt('div', {}, field(t2('Đã qua sinh nhật 16 tuổi chưa?', 'Has the 16th birthday passed?'), s16));
        const show16 = () => { box16.hidden = Number(by.value) !== now - 16; }; by.onchange = show16; show16();
        card.append(dots(), nt('h1', {}, ...(parent ? bi('Về con bạn', 'About your child') : bi('Về bạn', 'About you'))), nt('p', { class: 'muted' }, ...bi('Camday chỉ hỏi điều cần để chọn bài vừa sức. Không ai khác thấy các thông tin này.', 'Camday only asks what it needs to choose suitable work. Nobody else sees it.')),
          el('div', { class: 'form' }, parent ? field(t2('Tên gọi của con', 'What to call your child'), child, t2('Hiện trong ứng dụng, biệt danh cũng được. Họ tên đầy đủ để in chứng nhận thêm sau trong Cài đặt.', 'Shown in the app; a nickname is fine. Add the full name for certificates later in Settings.')) : null,
            field('Year of birth', by), box16, field('School year', gr), field(t2('Trường (không bắt buộc)', 'School (optional)'), school),
            parent ? null : field(t2('Email cha mẹ, nếu muốn gửi báo cáo (không bắt buộc)', 'A parent’s email, if you want reports sent (optional)'), mum), e,
            el('div', { class: 'btnrow between' }, el('button', { class: 'btn ghost', type: 'button', onclick: back }, '← Back'),
              el('button', { class: 'btn primary', type: 'button', id: 'suNext2', onclick: () => {
                if (parent && child.value.trim().length < 2) { e.textContent = ERR.bad_nickname; return; }
                if (!by.value) { e.textContent = t2('Hãy chọn năm sinh.', 'Please choose the year of birth.'); return; }
                if (!box16.hidden && !s16.value) { e.textContent = t2('Hãy cho biết đã đủ 16 tuổi chưa.', 'Please say whether the 16th birthday has passed.'); return; }
                if (!box16.hidden && parent === (s16.value === 'yes')) { e.textContent = Family.say({ code: parent ? 'self_first' : 'parent_first' }); return; }
                if (!gr.value) { e.textContent = 'Please choose your school year.'; return; }
                const pe = mum.value.trim();
                if (pe && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(pe)) { e.textContent = 'That parent email does not look right – check it or leave it empty.'; return; }
                if (pe && pe.toLowerCase() === F.email.toLowerCase()) { e.textContent = 'The parent email must be different from your own.'; return; }
                const sug = (SCHOOL_YEARS.find(([y]) => y === gr.value) || [0, 0])[1];
                Object.assign(F, { child: child.value.trim(), birthYear: Number(by.value), turned16: !parent, grade: gr.value, school: school.value.trim(), parentEmail: pe });
                if (!F.stage && sug && open(sug).length) F.stage = sug; next(); } }, 'Next', el('span', { class: 'arr' }, ' →')))));
      } else if (F.step === 3) {
        const sug = (SCHOOL_YEARS.find(([y]) => y === F.grade) || [0, 0])[1];
        const grid = el('div', { class: 'su-stages', role: 'radiogroup', 'aria-label': 'Stage' });
        const pick = lv => { F.stage = lv; F.plan = null; grid.querySelectorAll('.su-stage').forEach(b => { const on = Number(b.dataset.stage) === lv; b.classList.toggle('on', on); b.setAttribute('aria-checked', String(on)); }); };
        for (let lv = 1; lv <= 9; lv++) {
          const ks = open(lv), ok = ks.length > 0;
          grid.append(el('button', { type: 'button', class: 'su-stage' + (F.stage === lv ? ' on' : '') + (ok ? '' : ' off'), role: 'radio', 'aria-checked': String(F.stage === lv), 'data-stage': lv, disabled: !ok, onclick: () => pick(lv) },
            el('b', {}, `Stage ${lv}`), el('small', {}, lvName(lv).replace('Cambridge ', '')), el('small', { class: 'su-subj' }, ok ? ks.map(SUBJ_ICON).join(' ') : 'coming soon'),
            lv === sug ? el('span', { class: 'su-tag' }, 'Suggested') : null));
        }
        card.append(dots(), el('h1', {}, 'Choose your stage'), el('p', { class: 'muted' }, 'You study one stage at a time. When you have finished 70% of its practice and Unit Tests, you can move on to the next stage.'),
          el('div', { class: 'form' }, grid, e, el('div', { class: 'btnrow between' }, el('button', { class: 'btn ghost', type: 'button', onclick: back }, '← Back'),
            el('button', { class: 'btn primary', type: 'button', id: 'suNext3', onclick: () => { if (!F.stage) { e.textContent = 'Please choose your stage.'; return; }
              if (F.stage > 1 && open(F.stage - 1).length) { F.pl = { phase: 'offer', from: F.stage }; draw(); } else next(); } }, 'Next', el('span', { class: 'arr' }, ' →')))));
      } else if (F.step === 4) {
        const A = Family.agreeForm({ self: F.who === 'self', was: F.agree || {} });
        card.append(dots(), nt('h1', {}, ...(F.who === 'self' ? bi('Bạn đồng ý với điều gì', 'What you agree to') : bi(`Bạn cho phép gì với dữ liệu của ${F.child}`, `What you allow for ${F.child}`))), A.node, e,
          el('div', { class: 'btnrow between' }, el('button', { class: 'btn ghost', type: 'button', onclick: () => { F.agree = A.read(); back(); } }, '← Back'),
            el('button', { class: 'btn primary', type: 'button', id: 'suNext4', onclick: () => { F.agree = A.read(); if (A.missing()) { e.textContent = A.missing(); return; } next(); } }, 'Next', el('span', { class: 'arr' }, ' →'))));
      } else {
        const lv = F.stage, keys = Core.subjectKeys(lv), avail = open(lv), bundleOk = avail.length >= 2;
        // parents drag the subjects their child will study into the plan (or tap them): 1 subject, 2 subjects or the whole stage
        if (!Array.isArray(F.pick) || F.pickStage !== lv) { F.pick = []; F.pickStage = lv; }
        const isAll = () => avail.length > 1 && avail.every(k => F.pick.includes(k));
        const total = el('b', { id: 'suTotal' }), totalNote = el('small', { class: 'muted', id: 'suTotalNote' });
        const chosen = () => avail.filter(k => F.pick.includes(k));
        const opts = el('div', { class: 'su-plans', role: 'group', 'aria-label': 'Subjects' });
        const basket = el('div', { class: 'su-basket', id: 'suBasket', 'aria-live': 'polite' });
        const set = (k, on) => { F.pick = on ? (F.pick.includes(k) ? F.pick : F.pick.concat(k)) : F.pick.filter(x => x !== k); refresh(); };
        const refresh = () => {
          opts.querySelectorAll('.su-plan').forEach(b => { const id = b.dataset.plan, on = id === 'bundle' ? isAll() : F.pick.includes(Number(id)); b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); });
          const ch = chosen(), n = ch.length;
          basket.textContent = '';
          basket.append(el('b', { class: 'su-bh' }, `Your child’s Stage ${lv} plan`),
            n ? el('div', { class: 'su-chips' }, ...ch.map(k => el('span', { class: 'su-chip', draggable: 'true', 'data-k': k, ondragstart: ev => { ev.dataTransfer.setData('text/plain', 'out:' + k); } },
              SUBJ_ICON(k) + ' ' + SUBJ_NAME(k), el('button', { type: 'button', class: 'su-x', 'aria-label': `Remove ${SUBJ_NAME(k)}`, onclick: () => set(k, false) }, '×'))))
              : el('p', { class: 'muted su-empty' }, 'Drag subjects here, or tap them.'));
          total.textContent = planPrice(n, TERM());
          totalNote.textContent = !n ? 'Choose at least one subject.' : `${n} subject${n > 1 ? 's' : ''}${isAll() && n > 2 ? ' · whole stage' : ''} · ${TERM_NAME[TERM()]}${BANK() ? ' · + VAT' : ''}`;
          const sum = card.querySelector('#suSum'); if (sum) sum.replaceChildren(n ? planSummary(ch, TERM()) : '');
        };
        basket.addEventListener('dragover', ev => { ev.preventDefault(); basket.classList.add('over'); });
        basket.addEventListener('dragleave', () => basket.classList.remove('over'));
        basket.addEventListener('drop', ev => { ev.preventDefault(); basket.classList.remove('over'); const d = ev.dataTransfer.getData('text/plain');
          if (d === 'bundle') { F.pick = avail.slice(); refresh(); } else if (/^\d+$/.test(d) && avail.includes(Number(d))) set(Number(d), true); });
        opts.addEventListener('dragover', ev => ev.preventDefault());
        opts.addEventListener('drop', ev => { ev.preventDefault(); const d = ev.dataTransfer.getData('text/plain'); if (/^out:\d+$/.test(d)) set(Number(d.slice(4)), false); });
        const toggle = id => { if (id === 'bundle') F.pick = isAll() ? [] : avail.slice(); else { const k = Number(id); F.pick = F.pick.includes(k) ? F.pick.filter(x => x !== k) : F.pick.concat(k); } refresh(); };
        const plan = (id, icon, title, sub, price, ok) => el('button', { type: 'button', class: 'su-plan' + (ok ? '' : ' off') + (id === 'bundle' ? ' bundle' : ' subj'), 'aria-pressed': 'false', 'data-plan': id, disabled: !ok, draggable: ok ? 'true' : 'false',
            ondragstart: ev => { ev.dataTransfer.setData('text/plain', id); ev.dataTransfer.effectAllowed = 'copy'; }, onclick: () => toggle(id) },
          el('span', { class: 'su-grip', 'aria-hidden': 'true' }, '⠿'), el('span', { class: 'su-pi', 'aria-hidden': 'true' }, icon), el('span', { class: 'su-pt' }, el('b', {}, title), el('small', {}, sub)), el('b', { class: 'su-pp' }, ok ? price : 'Soon'), el('span', { class: 'su-tick', 'aria-hidden': 'true' }, '✓'));
        const T0 = TERM();
        keys.forEach(k => opts.append(plan(String(k), SUBJ_ICON(k), `${SUBJ_NAME(k)} · Stage ${lv}`, `${lvName(lv)} ${SUBJ_NAME(k)}`, planPrice(1, T0), avail.includes(k))));
        if (avail.length > 1) opts.append(plan('bundle', '⭐', `All ${avail.length} subjects`, avail.map(SUBJ_NAME).join(' + '), planPrice(avail.length, T0), true));
        const priceList = el('div', {}, el('b', {}, '1. Choose 6 months or 1 year'), termPicker(1, () => draw()),
          el('p', { class: 'muted su-prices' }, `2. Choose the subjects · 1 subject ${planPrice(1, T0)} · 2 subjects ${planPrice(2, T0)}` + (Core.subjectKeys(lv).length > 2 ? ` · all 3 subjects ${planPrice(3, T0)}` : '')));
        const later = NOPAY || PAYOS;   // the account first, then the bank transfer for the subjects just chosen (Back leads to the card, where it is open)
        const b = el('button', { class: 'btn gold', type: 'button', id: 'suBtn', onclick: async () => {
          e.textContent = '';
          if (!chosen().length) { e.textContent = 'Please choose at least one subject.'; return; }
          b.disabled = true; b.classList.add('busy'); setTimeout(() => b.classList.remove('busy'), 20000);
          const courses = chosen(), all = isAll(), amount = `${courses.length > 1 ? `Stage ${lv} · ${courses.length} subjects ` : ''}${planPrice(courses.length, TERM())} · ${TERM_NAME[TERM()]}`;
          try {
            await Backend.signUp({ who: F.who, ticket: F.ticket, agree: F.agree, name: F.name, email: F.email, password: F.password, child: F.child, birthYear: F.birthYear, turned16: F.turned16, grade: F.grade, stage: lv, schoolOther: F.school || null, parentEmail: F.parentEmail || null, country: LANG === 'vi' ? 'VN' : 'XX' });
            const hadGuest = isGuest(); UI.su = null; await Core.boot(C); st = Core.cur();
            let paid = !later; if (paid) { try { await Core.buy(courses, amount, TERM()); } catch (x) { paid = false; } }
            if (paid) { try { await Core.ensureOwnStage(); } catch (x) { } C = Core.C; st = Core.cur(); }
            if (!paid) { try { await Core.ensureOwnStage(true); } catch (x) { } C = Core.C; st = Core.cur(); }
            if (F.plDone && st && st.id) { const pl = Object.assign({ chose_stage: lv }, F.plDone); if (st.learner && st.learner.consent_status === 'pending') try { localStorage.setItem('camday.placement', JSON.stringify({ lid: st.id, pl })); } catch (x) { } else { (Core.S.states = Core.S.states || {}).placement = pl; Backend.saveProgress(st.id, 'placement', pl).catch(() => { }); } }   // placement quiz results, shown to staff in Admin › Users
            toast(paid ? `Welcome to Camday! You are enrolled in ${all ? 'the whole of Stage ' + lv : courses.map(SUBJ_NAME).join(' and ') + ' Stage ' + lv}.` : (hadGuest ? 'Account created – your guest progress is saved! ' : 'Account created! ') + `You are on the free plan: Unit ${Core.FREE_UNIT} is open.`);
            if (later) { UI.vqrKeys = courses; go('plans'); return; }
            UI.arrived = F.stage; confetti(); go('home');
          } catch (x) { b.disabled = false; if (x && ['email_taken', 'code_first', 'self_first', 'parent_first'].includes(x.code)) { F.step = 1; F.ticket = null; draw(); } e.textContent = Family.say(x); }
        } }, later ? 'Create my account and pay' : 'Create my account and enrol');
        card.append(dots(), el('h1', {}, `Stage ${lv}: choose your plan`), el('p', { class: 'muted' }, 'Drag the subjects your child will study into the plan, or tap them. The more subjects, the lower the price per subject. You can add another subject later.'),
          el('div', { class: 'form su-form4' }, priceList, el('div', { class: 'su-dnd' }, opts, basket), el('div', { class: 'ordrow su-total' }, el('span', {}, 'Total', el('br'), totalNote), total), el('div', { id: 'suSum' }),
            el('p', { class: 'muted' }, `One payment – no automatic renewal. Closing the payment window keeps you on the free plan (Unit ${Core.FREE_UNIT} lessons and Core questions).`),
            later ? el('div', { class: 'banner info', id: 'suBank' }, el('b', {}, 'Thanh toán bằng chuyển khoản. '), 'Sau khi tạo tài khoản, bạn quét mã VietQR để chuyển khoản; Camday mở khoá học khi tiền về. / After creating the account you pay by bank transfer.')
              : CARD ? el('div', {}) : el('div', { class: 'banner info' }, el('b', {}, 'Test checkout. '), 'This is the test server: no money is taken.'),
            e,
            el('div', { class: 'btnrow between' }, el('button', { class: 'btn ghost', type: 'button', onclick: back }, '← Back'), b)));
        refresh();
      }
      const f = card.querySelector('input,select'); if (f) f.focus();
    }
    draw();
  }
  function viewSignin() {
    const m = $main(); const e = errBox(); setTimeout(() => { UI.kicked = false; }, 0); /* the notice shows once */
    const email = el('input', { type: 'text', inputmode: 'email', id: 'siEmail', autocomplete: 'username', autocapitalize: 'none', spellcheck: 'false' }), pw = el('input', { type: 'password', id: 'siPw', autocomplete: 'current-password' });
    const b = el('button', { class: 'btn primary', type: 'button', id: 'siBtn', onclick: async () => { e.textContent = ''; b.disabled = true; b.classList.add('busy');
      try { await Backend.signIn({ email: email.value, password: pw.value }); await Core.boot(C); st = Core.cur(); go('home'); } catch (x) { e.textContent = errText(x); b.disabled = false; b.classList.remove('busy'); } } }, 'Log in');
    pw.addEventListener('keydown', ev => { if (ev.key === 'Enter') b.click(); });
    document.getElementById('wrap').classList.add('authpage');
    m.append(authShell('signin', el('section', { class: 'card authcard' }, authMark(), el('span', { class: 'eyebrow' }, 'WELCOME BACK'), el('h1', {}, 'Log in'),
      el('p', { class: 'muted authlead' }, 'Use the email and password of your Camday account.'),
      el('p', { class: 'muted authlead', id: 'siSchoolHint' }, 'A student of a school: use the login on your slip, for example ', el('b', {}, 'an.nguyen@school'), '.'),
      UI.kicked ? el('div', { class: 'banner adv', id: 'deviceKick', role: 'alert' }, el('b', {}, 'Signed in on another device. '), 'Your account was just signed in on another device. Each account can be used on one device at a time. Your saved work is kept – log in again here to carry on, and the other device will be signed out.') : null,
      el('div', { class: 'form' }, field('Email', email), field('Password', pw), e, b),
      el('p', { class: 'authalt' }, el('a', { href: '#forgot' }, 'Forgotten your password?')),
      el('p', { class: 'authswap' }, 'New to Camday? ', el('a', { href: '#signup', class: 'btn small ghost' }, 'Sign up free')))));
  }
  function viewForgot() {
    const m = $main(); const e = errBox(); const email = el('input', { type: 'email', id: 'fpEmail' });
    const b = el('button', { class: 'btn primary', type: 'button', onclick: async () => { try { await Backend.resetPassword(email.value); m.innerHTML = ''; m.append(narrow(el('h2', {}, 'Check your email'), el('p', {}, 'If an account exists for that address, we have sent a link to reset the password.'))); } catch (x) { e.textContent = errText(x); } } }, 'Send reset link');
    m.append(narrow(el('h1', {}, 'Reset your password'), el('div', { class: 'form' }, field('Email', email), e, b)));
  }

  /* ---------- student settings & privacy ---------- */
  async function viewSettings() {
    const m = $main(); await Core.refreshAccount(); const l = (Core.S.learners.find(x => x.id === st.id)) || st.learner || {};
    const msg = el('span', { class: 'muted', 'aria-live': 'polite' }); const e = errBox();
    const nick = el('input', { type: 'text', id: 'setNick', value: l.nickname || '', maxlength: 24 }), full = el('input', { type: 'text', id: 'setName', value: l.certificate_name || '', maxlength: 80 });
    const gr = el('select', { id: 'setGrade' }, el('option', { value: '' }, '—'), ...SCHOOL_YEARS.map(([y]) => el('option', { value: y }, y))); if (l.grade && !SCHOOL_YEARS.some(([y]) => y === l.grade)) gr.append(el('option', { value: l.grade }, l.grade)); gr.value = l.grade || '';
    const school = el('input', { type: 'text', id: 'setSchool', value: l.school_other || '', maxlength: 120, placeholder: 'Type the name of your school' });
    const save = el('button', { class: 'btn primary', type: 'button', id: 'setSave', onclick: async () => {
      e.textContent = ''; msg.textContent = '';
      if (nick.value.trim().length < 2) { e.textContent = ERR.bad_nickname; return; }
      try { await Backend.updateLearner(l.id, { nickname: nick.value.trim(), certificate_name: full.value.trim() || null, grade: gr.value || null, school_id: null, school_other: school.value.trim() || null });
        await Core.refreshAccount(); const nl = Core.S.learners.find(x => x.id === l.id); if (nl) { st.learner = nl; st.alias = nl.nickname; st.name = nl.certificate_name || nl.nickname; } QE.setTxt(msg, 'Saved ✓'); } catch (x) { e.textContent = errText(x); }
    } }, 'Save changes');
    const lb = el('input', { type: 'checkbox', id: 'setBoard' }); lb.checked = !!l.leaderboard_opt_in;
    // a child's own switch: it works once the parent has allowed the nickname to be seen (Family.choicesCard)
    const board = async on => { try { await Backend.setChoice(l.id, l.consent_status === 'not_required' && !Family.needsParent() ? 'leaderboard' : 'child_board', on); await Core.refreshChoices(); await Core.refreshAccount(); st.learner = Core.S.learners.find(x => x.id === l.id); } catch (x) { lb.checked = !on; toast(Family.say(x)); } };
    lb.disabled = !lb.checked && !Core.may('leaderboard') && !(l.consent_status === 'not_required' && !Family.needsParent() && !l.org_id);
    lb.onchange = () => { if (lb.checked) modal('Show me on the leaderboard?', 'Your nickname and ranking score will be visible to other Camday learners. Nothing else is shown. You can switch this off at any time.', [{ t: 'Keep me hidden', cls: 'ghost', on: () => { lb.checked = false; } }, { t: 'Show my nickname', cls: 'primary', on: () => board(true) }]); else board(false); };
    pageHero('ACCOUNT', 'Settings', `Signed in as ${Core.S.me.user.email}`, statCard(initialChip(44), st.alias, l.grade || `Cambridge ${Core.stageLabel()} learner`));
    m.append(
      el('section', { class: 'card' }, el('h2', {}, 'Profile'), el('div', { class: 'form' }, field('Nickname', nick, LEADERBOARD ? 'Shown in the app and, if you switch it on, on the leaderboard.' : 'Shown in the app.'), field('Full name for the certificate', full), field('School year', gr), field('Your school', school))),
      el('div', { class: 'btnrow' }, save, msg), e,
      window.Sfx ? (() => { const c = el('input', { type: 'checkbox', id: 'setSfx' }); c.checked = Sfx.enabled(); c.onchange = () => { Sfx.set(c.checked); if (c.checked) Sfx.play('dung', { wait: 0 }); };
        return el('section', { class: 'card' }, el('h2', {}, 'Sound'), el('label', { class: 'switch' }, c, el('span', {}, el('b', {}, 'Sound effects'), el('br'), el('small', { class: 'muted' }, 'Short sounds for right and wrong answers, stars and finished lessons. Listening tracks, videos, words read aloud and your recordings always play.')))); })() : '',
      el('section', { class: 'card' }, el('h2', {}, 'Leaderboards'), el('label', { class: 'switch' }, lb, el('span', {}, el('b', {}, 'Show my nickname on leaderboards'), el('br'), el('small', { class: 'muted' }, 'Off by default: others see you as “Camday learner”. When it is on, only your nickname and score are shown (Progress Check papers).'))), lb.disabled ? el('p', { class: 'muted', 'data-notr': '1' }, ...Family.bi('Cha mẹ cần cho phép ở mục “Quyền dữ liệu của con” trước.', 'A parent has to allow this first, under “Your child’s data choices”.')) : null),
      Family.choicesCard(), await Family.ordersCard(), appCard(),
      el('section', { class: 'card' }, el('h2', {}, 'Your data'), el('p', {}, 'Download a copy of everything we hold about you, or delete your account and all learning records.'),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn small', type: 'button', id: 'exportBtn', onclick: async () => { const d = await Backend.exportData(); const r = await Core.saveFile('atomic-data-export.json', new Blob([JSON.stringify(d, null, 2)], { type: 'application/json' })); msg3.textContent = r === 'saved' ? 'Downloaded.' : 'Could not download.'; } }, '⬇ Download my data (JSON)'),
          el('button', { class: 'btn small ghost', type: 'button', id: 'deleteBtn', onclick: () => deleteAccountFlow() }, 'Delete account…')), el('p', { class: 'muted', id: 'msg3', 'aria-live': 'polite' })));
    const msg3 = m.querySelector('#msg3');
  }
  // install as an app (Android/desktop prompt, iPhone/iPad instructions) and the daily reminder for this device
  let installEv = null; window.addEventListener('beforeinstallprompt', ev => { ev.preventDefault(); installEv = ev; const b = document.getElementById('installBtn'); if (b) b.hidden = false; });
  if ('serviceWorker' in navigator && location.protocol !== 'file:') window.addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => { }));
  const b64u = s => { const p = '='.repeat((4 - s.length % 4) % 4), b = atob((s + p).replace(/-/g, '+').replace(/_/g, '/')); return Uint8Array.from(b, c => c.charCodeAt(0)); };
  function appCard() {
    const standalone = matchMedia('(display-mode: standalone)').matches || navigator.standalone, ios = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    const inst = el('button', { class: 'btn small primary', type: 'button', id: 'installBtn', hidden: !installEv, onclick: async () => { if (!installEv) return; installEv.prompt(); await installEv.userChoice.catch(() => null); installEv = null; inst.hidden = true; } }, 'Install the app');
    const installRow = el('div', { id: 'installRow' }, el('p', { style: 'margin:0 0 8px' }, standalone ? '✓ Camday is installed on this device.' : 'Put Camday on the home screen and open it like an app.'),
      standalone ? null : ios ? el('p', { class: 'muted', style: 'margin:0' }, 'On iPhone or iPad: tap the Share button in Safari, then “Add to Home Screen”.') : inst);
    const key = (window.ATOMIC_CONFIG || {}).vapidPublicKey, can = key && 'serviceWorker' in navigator && 'PushManager' in window && 'Notification' in window && !isGuest();
    const remMsg = el('p', { class: 'muted', id: 'remMsg', 'aria-live': 'polite', style: 'margin:6px 0 0' }), remBtn = el('button', { class: 'btn small', type: 'button', id: 'remBtn' });
    const show = on => { remBtn.textContent = on ? 'Turn off reminders on this device' : 'Turn on daily reminders'; remBtn.dataset.on = on ? '1' : ''; };
    if (can) navigator.serviceWorker.ready.then(r => r.pushManager.getSubscription()).then(sub => show(!!sub)).catch(() => show(false)); else show(false);
    remBtn.onclick = async () => { remBtn.disabled = true; remMsg.textContent = '';
      try { const reg = await navigator.serviceWorker.ready, cur = await reg.pushManager.getSubscription();
        if (remBtn.dataset.on) { if (cur) { await Backend.pushRemove(cur.endpoint).catch(() => { }); await cur.unsubscribe(); } show(false); remMsg.textContent = 'Reminders are off on this device.'; }
        else { if ((await Notification.requestPermission()) !== 'granted') { remMsg.textContent = 'Notifications are blocked. Allow them for Camday in the browser or phone settings, then try again.'; return; }
          const sub = cur || await reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: b64u(key) }); const j = sub.toJSON();
          await Backend.pushSave(st.id, j.endpoint, j.keys.p256dh, j.keys.auth); show(true); remMsg.textContent = 'Done. On days you have not studied yet, Camday reminds you at 6 pm.'; } }
      catch (x) { remMsg.textContent = 'Reminders could not be turned on here. ' + (ios && !standalone ? 'On iPhone and iPad, add Camday to the home screen first.' : errText(x)); }
      finally { remBtn.disabled = false; } };
    return el('section', { class: 'card', id: 'appCard' }, el('h2', {}, 'App and reminders'), installRow,
      can ? el('div', { style: 'margin-top:14px' }, el('p', { style: 'margin:0 0 8px' }, el('b', {}, 'Daily reminder'), el('br'), el('small', { class: 'muted' }, 'One notification at 6 pm on days you have not studied yet. Nothing else.')), remBtn, remMsg) : null);
  }
  function deleteAccountFlow() {
    const inp = el('input', { type: 'text', id: 'delConfirm', placeholder: 'DELETE MY ACCOUNT' }); const e = errBox();
    modal('Delete your account?', el('div', { class: 'form' }, el('p', {}, 'This deletes your account, all progress, tests and certificates. This cannot be undone.'), el('p', { class: 'muted', 'data-notr': '1' }, ...Family.bi('Muốn được hoàn phần chưa dùng của gói thì gửi yêu cầu ở “Đơn hàng và hợp đồng” trước khi xoá. Hợp đồng đã trả tiền và nhật ký đồng ý được giữ riêng 3 năm theo luật.', 'If part of a plan should be refunded, ask under “Orders and contracts” before you delete. Paid contracts and the log of permissions are kept apart for 3 years, as the law asks.')), field('Type DELETE MY ACCOUNT to confirm', inp), e),
      [{ t: 'Cancel', cls: 'ghost' }, { t: 'Delete everything', cls: 'primary', on: async () => { try { await Backend.deleteAccount(inp.value.trim()); await Core.boot(C); st = null; go('home'); } catch (x) { e.textContent = errText(x); return true; } } }]);
  }

  /* ---------- plans & checkout ---------- */
  // plans: one payment for 6 months or 1 year, no automatic renewal (see the plan model next to the VietQR code)
  function viewPricing() {
    const m = $main(); const me = Core.S.me;
    // ics: one library drawing for the card, then one per point (missing drawings fall back to a plain bullet)
    const art = artIcon;
    const plan = (id, name, price, sub, pts, cta, hl, ics = []) => el('div', { class: 'card plan' + (hl ? ' cur' : ''), id }, hl ? el('span', { class: 'tag adv' }, `Best value · save ${OFF12}%`) : null,
      el('div', { class: 'planhead' }, art(ics[0], 56), el('h3', {}, name)),
      el('div', { class: 'price' }, price), sub ? el('small', { class: 'muted' }, sub) : null, el('ul', { class: 'planpts' }, ...pts.map((p, i) => el('li', {}, art(ics[i + 1], 30) || el('span', { class: 'planart dot' }), bold(p)))), cta);
    const cta = (t, cls, term) => el('a', { class: 'btn ' + cls, href: me ? '#plans' : '#signup', onclick: () => { if (term) UI.term = term; } }, t);
    const per = t => `One subject ${planPrice(1, t)} · two ${planPrice(2, t)} · all three ${planPrice(3, t)}`;
    m.append(el('div', { style: 'text-align:center' }, el('span', { class: 'eyebrow' }, 'PLANS'), el('h1', { style: 'margin:4px 0' }, 'Two plans. One payment.'),
      el('p', { class: 'muted', id: 'oneTimeNote' }, 'Choose 6 months or 1 year. You pay once for the plan – there is no automatic renewal. When a plan ends the course closes and your progress is kept for when you renew.')),
      el('div', { class: 'plans' },
        plan('planFree', 'Free', BANK() ? '0đ' : '$0', '', [`Unit ${Core.FREE_UNIT} of your stage`, 'Every lesson video of that unit, with pause questions', '8 Core questions in each section', 'Learning streak and progress'], me ? el('a', { class: 'btn', href: '#home' }, 'Keep learning free') : el('a', { class: 'btn', href: '#signup' }, 'Start free'), false, ['gift', 'book', 'play', 'pencil', 'fire']),
        plan('plan6', '6 months · Basic', planPrice(1, '6m'), per('6m'), ['One, two or all three subjects of your stage', ...IN_PLAN, 'Move on to the next stage at 70 %'], cta('Choose 6 months', 'primary', '6m'), false, ['books', 'books', 'play', 'book', 'pencil', 'testtube', 'check', 'certificate', 'trophy']),
        plan('plan12', '1 year · with Tutor', planPrice(1, '12m'), per('12m'), ['Everything in the 6-month plan, for 12 months', ...IN_YEAR], cta('Choose 1 year', 'gold', '12m'), true, ['robot', 'calendar', 'bulb', 'microphone', 'gift'])),
      el('p', { class: 'muted', style: 'text-align:center' }, BANK() ? `Prices before ${Number.isFinite(VQR.vat) ? VQR.vat : 10}% VAT. Pay by bank transfer (VietQR).`
        : 'Prices in US dollars. At checkout Dodo Payments, our reseller, shows the price in your currency and adds VAT/GST where it applies.'), faq());
  }

  function viewBeta() {
    const m = $main(); const me = Core.S.me;
    m.append(narrow(el('span', { class: 'eyebrow' }, 'TEST PHASE'), el('h1', {}, 'Free while we test'), el('p', {}, 'Camday is in a small private test. Every learner gets the whole Cambridge Stage 7 course – videos, practice, Unit Tests and the certificate – free of charge. No card is needed.'),
      el('p', { class: 'muted', id: 'betaNote' }, 'Paid plans will be introduced later. We will tell you by email before anything changes, and nothing will be charged without your agreement.'),
      el('div', { class: 'btnrow' }, me ? el('a', { class: 'btn primary', href: '#home' }, 'Go to learning') : el('a', { class: 'btn primary', href: '#signup' }, 'Sign up free'), el('a', { class: 'btn', href: '#help' }, 'Send feedback'))), faq());
  }

  /* ---------- help, reports ---------- */
  function viewHelp() {
    const m = $main(); const e = errBox(); const ok = el('p', { class: 'muted', 'aria-live': 'polite' });
    const kind = el('select', { id: 'helpKind' }, ...[['bug', 'Something is not working'], ['billing', 'Plans and payments'], ['refund', 'Change of plan or refund'], ['privacy', 'Personal data'], ['complaint', 'Complaint, or a mark to be checked again'], ['other', 'Something else']].map(([v, t]) => el('option', { value: v }, t)));
    const msg = el('textarea', { rows: 5, id: 'helpMsg' });
    m.append(el('div', {}, el('span', { class: 'eyebrow' }, 'HELP CENTRE'), el('h1', { style: 'margin:4px 0' }, 'How can we help?')), faq(),
      el('section', { class: 'card' }, el('h2', {}, 'Contact us'),
        Core.S.me ? el('div', { class: 'form' }, field('Topic', kind), field('Message', msg), e, el('button', { class: 'btn primary', type: 'button', id: 'helpSend', onclick: async () => { try { const r = await Backend.report({ kind: kind.value, message: msg.value.trim() }); msg.value = ''; ok.textContent = 'Thanks – we have your message and will reply by email.'; Family.receipt(r, kind.value); } catch (x) { e.textContent = errText(x); } } }, 'Send'), ok)
          : el('p', {}, 'Email ', el('b', {}, ((window.ATOMIC_CONFIG || {}).supportEmail) || 'support@example.com'), ' or ', el('a', { href: '#signin' }, 'sign in'), ' to send a message from here.'),
        el('p', { class: 'muted' }, 'Hotline 0333 373 106 · ', el('a', { href: '#contact' }, 'All contact details'), ' · ', el('a', { href: '#refund' }, 'Refund and after-sales policy'))));
  }
  function reportQuestion(q) {
    const kind = el('select', {}, ...[['wrong_answer', 'The marked answer looks wrong'], ['unclear', 'The question is unclear'], ['typo', 'Spelling or typing mistake'], ['video', 'Problem with the video'], ['other', 'Something else']].map(([v, t]) => el('option', { value: v }, t)));
    const msg = el('textarea', { rows: 4, placeholder: 'What did you notice?' }); const e = errBox();
    modal('Report a problem with this question', el('div', { class: 'form' }, el('p', { class: 'muted' }, `Question ${q.id}. Our teaching team reads every report.`), field('What kind of problem?', kind), field('Details', msg), e),
      [{ t: 'Cancel', cls: 'ghost' }, { t: 'Send report', cls: 'primary', on: async () => { try { await Backend.report({ learnerId: st && st.id, unit: Core.UNIT, questionId: q.id, kind: kind.value, message: msg.value.trim() }); toast('Thanks – report sent'); } catch (x) { e.textContent = errText(x); return true; } } }]);
  }

  /* ---------- certificate verification (public) ---------- */
  function viewVerify() {
    const m = $main(); const code = el('input', { type: 'text', id: 'vfCode', placeholder: 'AE-S7-2026-XXXXXXXX' }); const out = el('div', { 'aria-live': 'polite' });
    m.append(narrow(el('h1', {}, 'Verify a certificate'), el('p', { class: 'muted' }, 'Enter the code printed on an Camday certificate.'), el('div', { class: 'form' }, field('Certificate code', code),
      el('button', { class: 'btn primary', type: 'button', id: 'vfBtn', onclick: async () => { const r = await Backend.verifyCertificate(code.value); out.innerHTML = ''; out.append(r ? el('div', { class: 'banner ok' }, `✓ Genuine: ${r.name_on_certificate} completed the Camday course for Cambridge Stage ${r.stage} Science on ${String(r.issued_at).slice(0, 10)}.`) : el('div', { class: 'banner adv' }, 'No certificate has this code.')); } }, 'Check'), out)));
  }

  /* ---------- the family: permissions, codes, contracts and the policy pages (web/family.js, texts in web/legal) ---------- */
  const Family = window.AtomicFamily({ LANG, modal, toast, errText: e => errText(e), field, errBox, $main, render: () => render(), go, vnd: n => vnd(n),
    courseNames: ks => `${ks.map(k => (k >= 20 ? 'Tiếng Anh' : k >= 10 ? 'Toán' : 'Khoa học')).join(', ')} Stage ${Core.levelOf(ks[0])}`, deleteFlow: () => deleteAccountFlow() });
  const legalView = k => () => Family.legalPage(k);

  /* ---------- staff: marking, reports, item statistics ---------- */
  async function viewStaff() {
    const m = $main(); const role = Core.S.me && Core.S.me.profile.role;
    if (!['marker', 'admin'].includes(role)) { m.append(narrow(el('h1', {}, 'Staff area'), el('p', {}, 'This area is for Camday markers and administrators.'), Backend.demo ? el('button', { class: 'btn small', type: 'button', id: 'becomeStaff', onclick: () => { Backend.demo.setRole('admin'); Core.refreshAccount().then(render); } }, 'Preview: make this account an administrator') : null)); return; }
    const tab = UI.staffTab === 'papers' && !PP ? 'marking' : UI.staffTab || 'marking';
    m.append(el('h1', { style: 'margin:0' }, 'Staff'), el('div', { class: 'btnrow', role: 'tablist' }, ...[['marking', 'Marking queue'], ...(PP ? [['papers', 'Past papers']] : []), ['reports', 'Question reports'], ['items', 'Question statistics']].map(([k, t]) => el('button', { class: 'chip' + (tab === k ? ' on' : ''), type: 'button', role: 'tab', onclick: () => { UI.staffTab = k; render(); } }, t))));
    if (tab === 'papers' && PP) { await PP.staffTab(m); return; }
    if (tab === 'marking') {
      const q = await Backend.markingQueue();
      if (!q.length) { m.append(el('p', { class: 'muted', id: 'noPending' }, 'Nothing is waiting to be marked.')); return; }
      q.forEach(a => { const inputs = {};
        const box = el('section', { class: 'card' }, el('h3', {}, `${a.learner} · Paper ${a.form} · attempt ${a.n}`), el('small', { class: 'muted' }, 'Submitted ' + new Date(a.submitted).toLocaleString('en-GB')));
        a.items.forEach(it => { const inp = el('input', { type: 'number', min: 0, max: it.max, step: 0.5, class: 'numin s', value: it.suggest }); inputs[it.id] = inp;
          box.append(el('div', { class: 'sol' }, el('p', {}, el('b', {}, it.prompt)), el('blockquote', {}, it.answer || '(left blank)'), el('ul', {}, ...it.rubric.map(r => el('li', {}, r))), el('p', { class: 'muted' }, 'Model: ' + it.model), it.ai ? el('p', { class: 'muted' }, `AI check (${Math.round((it.ai.confidence || 0) * 100)}% sure): points ${it.ai.points.map((x, i) => (x ? '✓' : '✗') + (i + 1)).join(' ')}${it.ai.feedback ? ' — ' + it.ai.feedback : ''}`) : '', el('label', {}, `Mark (0–${it.max}; suggested${it.ai ? ' by the AI check' : ' from key words'}): `, inp))); });
        box.append(el('button', { class: 'btn primary small', type: 'button', onclick: async () => { const g = {}; for (const k in inputs) g[k] = Number(inputs[k].value); await Backend.markAttempt(a.attemptId, g); toast('Mark saved'); render(); } }, 'Save final mark'));
        m.append(box); });
    } else if (tab === 'reports') {
      const r = await Backend.reports();
      m.append(el('div', { class: 'card lbtable' }, ...(r.length ? r.map(x => el('div', { class: 'lbrow', style: 'grid-template-columns:110px 1fr 2.4fr 120px' }, el('code', {}, x.question_id || x.kind), el('span', { class: 'tag' }, x.kind.replace('_', ' ')), el('span', {}, x.message), el('span', {}, x.status === 'open' ? el('button', { class: 'btn small', type: 'button', onclick: async () => { await Backend.setReportStatus(x.id, 'fixed'); render(); } }, 'Mark fixed') : el('span', { class: 'status done' }, x.status)))) : [el('p', { class: 'muted', style: 'padding:16px 24px' }, 'No reports.')])));
    } else {
      const s = await Backend.itemStats(Core.UNIT);
      m.append(el('p', { class: 'muted' }, 'First-try correct rate from learners’ answers. Below 30% may be too hard or wrongly keyed; above 95% may be too easy.'),
        el('div', { class: 'tablewrap' }, el('table', { class: 'grid' }, el('tr', {}, el('th', {}, 'Question'), el('th', {}, 'Answers'), el('th', {}, 'Right first time'), el('th', {}, 'Flag')),
          ...(s.length ? s.map(x => el('tr', {}, el('td', {}, el('code', {}, x.question_id)), el('td', {}, String(x.attempts)), el('td', {}, x.first_try_correct + '%'), el('td', {}, Number(x.first_try_correct) < 30 ? el('span', { class: 'tag d-VH' }, 'check: hard') : Number(x.first_try_correct) > 95 ? el('span', { class: 'tag' }, 'check: easy') : ''))) : [el('tr', {}, el('td', { colspan: 4 }, 'No answers yet.'))]))));
    }
  }

  /* ---------- router ---------- */
  const TOC_ROUTES = r => r.startsWith('v-') || r.startsWith('gr-') || r.startsWith('rd-') || r.startsWith('sp-') || r.startsWith('ex-') || r.startsWith('ws-') || r.startsWith('lab-') || /^u-\d+$/.test(r) || ['map', 'xp', 'result', 'remedial', 'topic', 'drill', 'cert', 'unit', 'words'].includes(r);
  const PUBLIC = { schools: () => School && School.forSchools(), news: viewNews, home: () => viewHome(), welcome: () => viewLanding(), signin: viewSignin, signup: viewSignup, forgot: viewForgot, pricing: viewPricing, help: viewHelp, privacy: legalView('privacy'), 'privacy-kids': legalView('kids'), terms: legalView('terms'), payment: legalView('payment'), refund: legalView('refund'), contact: legalView('contact'), cookies: legalView('cookies'), verify: viewVerify, challenge: viewChallenge, games: viewGames };
  const PUBLIC_ALWAYS = Object.fromEntries(['schools', 'news', 'welcome', 'pricing', 'help', 'privacy', 'privacy-kids', 'terms', 'payment', 'refund', 'contact', 'cookies', 'verify'].map(k => [k, 1]));
  const viewAdmin = window.AtomicAdmin ? window.AtomicAdmin({ modal, toast, errText: e => errText(e), $main, render: () => render() }) : null;
  const School = window.AtomicSchool ? window.AtomicSchool({ modal, toast, errText: e => errText(e), $main, render: () => render() }) : null;   // web/school.js
  window.CamdaySchool = School;   // the admin console's Schools tab
  const PAPERS_ON = false;   // past papers paused (10 Dec 2026): tab and #pp-/#ppm- pages hidden; code, tables and files kept
  const PP = PAPERS_ON && window.AtomicPapers ? window.AtomicPapers({ modal, toast, errText: e => errText(e), $main, render: () => render(), go }) : null;
  const ACCOUNT = { staff: viewStaff, teacher: viewStaff, admin: () => viewAdmin && viewAdmin(), school: () => School && School.view() };
  const LEARNER = { strengths: viewStrengths, target: viewTarget, review: viewReview, words: viewWords, home: viewHome, unit: viewUnit, test: viewTest, utprint: viewTestPrint, eou: () => viewEou(false), eouk: () => viewEou(true), tests: viewTests, final: viewFinal, checkpoint: viewCheckpoint, level: viewLevel, result: viewResult, remedial: viewRemedial, map: viewMap, xp: viewExperiment, profile: viewProfile, topic: viewTopic, bank: viewBank, drill: viewDrill, board: viewBoard, cert: viewCert, settings: viewSettings, plans: viewPlans, family: () => Family.confirmPage(), sixteen: () => Family.sixteenPage() };
  const GUEST_WALL = { board: 'Sign up free to join the leaderboard', cert: 'Sign up free to earn a certificate', result: 'Sign up free to take the Unit Test', remedial: 'Sign up free to take the Unit Test', settings: 'Sign up free to get your own account' };
  let renderSeq = 0;
  // pages of the learner: closed until the child (or, for an old account, a parent) has said yes. What a parent needs stays open
  const needsLearnerPage = r => !['plans', 'settings', 'family', 'sixteen'].includes(r) && !/^(checkout|contract)-/.test(r) && !PUBLIC_ALWAYS[r];
  // Stages 7–9 practice on normal pages: leaving a practice or experiment page with work left shows a reminder.
  let lastWork = null;
  function remindUnfinished(r) {
    const prev = lastWork; lastWork = /^(ex|lab)-\d+-\d+$/.test(r) ? r : null;
    if (!prev || prev === r || !st || !C || Focus.on || Core.IS_PRIMARY) return;
    const m = prev.match(/^(ex|lab)-(\d+)-(\d+)$/); if (Number(m[2]) !== Core.UNO) return;
    const s = Core.sec(m[2] + '.' + m[3]); if (!s || Core.secLock(st, s)) return;
    if (m[1] === 'ex') { const n = Core.reqLeft(st, s).length; if (n && Core.videoDone(st, s)) toast(`Remember to finish ${s.id}: ${n} ${REQW()} question${n > 1 ? 's' : ''} left`); }
    else if (s.lab && !(((st.labs || {})[s.id] || {}).v || {}).done) toast(`Remember to finish the ${s.id} experiment`);
  }
  async function render() {
    if (labStop) { try { labStop(); } catch (e) { } labStop = null; }
    if (activeVideo) { try { activeVideo.pause(); activeVideo._off(); } catch (e) { } activeVideo = null; }
    if (window.Games) Games.stop();
    clearInterval(timer); const seq = ++renderSeq;
    let r = location.hash.slice(1) || (Core.S.me ? 'home' : 'welcome');   // a visitor who is not signed in starts on the introduction
    if (window.Primary && !(Guard.on && r === Guard.route)) Primary.stop();   // leaving a page silences its recording (the exam room decides per question)
    if (Guard.on && r !== Guard.route) { if (Core.cur()) { location.replace('#' + Guard.route); leave('navigate'); return; } guardOff(); }   // Back / links are closed during an exam; a learner who has been signed out is let go, here and in the practice room (KICK-ROOM-01)
    if (Focus.on && r !== Focus.route) {   // leaving an unfinished room (Back button, a link): stay, and ask first
      if (Core.cur() && Focus.left() > 0) { history.replaceState(null, '', '#' + Focus.route); confirmLeave(r); return; }
      focusOff();
    }
    remindUnfinished(r);
    if (r === 'unit3') { location.replace('#u-3'); return; }
    { const pm = r.match(/^plans(?:-([1-4]))?$/); if (pm) { UI.wizStep = Number(pm[1] || 1); r = 'plans'; } }   // the plans page in steps
    // the unit is part of the address: u-4, v-4-1, ex-4-2, ws-4-3
    const um = r.match(/^u-(\d+)$/) || r.match(/^(?:v|ex|ws|lab|gm|isle)-(\d+)-\d+$/);
    if (um && Number(um[1]) !== Core.UNO) { if (!Core.unitReady(Number(um[1]))) { location.replace('#home'); return; } try { await Core.switchUnit(Number(um[1])); } catch (e) { location.replace('#home'); return; } if (seq !== renderSeq) return; }
    C = Core.C; st = Core.cur(); if (/^u-\d+$/.test(r)) r = 'unit';
    if (journeyDue(r)) { location.replace('#stage-' + Core.STAGE); return; }   // a finished lesson or Unit Test: the map shows it first
    document.body.classList.toggle('young', !!(C && C.unit && C.unit.young));
    document.body.classList.toggle('tiny', !!(C && C.unit && C.unit.tiny));   // Stages 1–2: picture lessons, questions read aloud   // Stages 3–4: bigger, simpler question cards
    if (r !== 'test' && !/^(fx|cpx|chx|pcx)-/.test(r)) UI.testOn = false;
    document.body.classList.remove('menu-open', 'toc-open');
    const me = Core.S.me; if (window.QE) QE.showIds = !!(me && me.profile && ['marker', 'admin'].includes(me.profile.role));
    if (me && me.profile && me.profile.disabled) { try { Core.flush && Core.flush(); } catch (e) { } await Backend.signOut(); await Core.boot(C); st = null; location.replace('#signin'); setTimeout(() => toast(ERR.account_disabled), 300); return; }
    const needsLearner = !!LEARNER[r] && r !== 'home' || /^(v|rd|ex|ws|lab|gm)-/.test(r) || /^(stage|checkout|fx|fres)-\d+$/.test(r) || /^(cpx|cpr)-[A-Z]{1,2}\d$/.test(r) || /^(pcx|pcr|pcd|pcms)-[a-z0-9-]{3,40}(~\d+)?$/.test(r) || /^pc(-\d+)?$/.test(r) || /^ch[xpr]-[a-z]+-\d{2}$/.test(r) || /^contract-\d+$/.test(r);
    const freeTopic = /^(v|ex|ws|lab)-\d+-1$/.test(location.hash.slice(1)) || r === 'unit' || /^stage-\d+$/.test(r) || /^u-\d+$/.test(r) || /^pc(-\d+)?$/.test(r);   // course pages and the Progress Check list are open to visitors (as a guest)
    if (['learners', 'add-learner', 'parent'].includes(r)) { location.replace('#home'); return; }
    if (r === 'board' && !LEADERBOARD) { location.replace('#home'); return; }   // old parent-area links
    if (!me && !st && (ACCOUNT[r] || needsLearner)) { if (freeTopic) { Core.startGuest(); st = Core.cur(); } else { location.replace('#signin'); return; } }  // a link into topic 3.1 starts a guest session
    if (!me && ACCOUNT[r]) { location.replace('#signin'); return; }
    if (me && !st && needsLearner) { location.replace('#home'); return; }
    if (me && (r === 'signin' || r === 'signup')) { location.replace('#home'); return; }
    // one stage per learner: a student studies only the courses they bought
    const plainStudent = me && st && !isGuest() && !['marker', 'admin'].includes(me.profile.role) && !Core.S.tester;
    if (plainStudent && !Core.myCourses().length && Core.levelOf(Core.STAGE) !== Core.learnerStage()) { await Core.ensureOwnStage(); C = Core.C; st = Core.cur(); }   // free plan: the learner's own stage
    if (plainStudent && Core.myCourses().length && !Core.enrolled(Core.STAGE)) { await Core.ensureOwnStage(); C = Core.C; st = Core.cur(); }
    document.querySelectorAll('.modal-bg').forEach(x => x.remove());   // a dialog never outlives its page
    shell({ toc: TOC_ROUTES(r) }); const m = $main();
    // a placeholder in the shape of the page if it takes a moment (removed as soon as real content arrives)
    let skel = null; const skT = setTimeout(() => { if (seq !== renderSeq || m.children.length) return; skel = Loading.skeleton(Loading.kindFor(r)); m.append(skel); }, 140);
    const mo = new MutationObserver(recs => { if (skel && recs.some(x => [...x.addedNodes].some(n => n !== skel))) { skel.remove(); skel = null; mo.disconnect(); } }); mo.observe(m, { childList: true });
    try {
      const pm = r.match(/^(stage|checkout|fx|fres)-(\d+)$/); const cpm = r.match(/^(cpx|cpr)-([A-Z]{1,2}\d)$/); const pcm = r.match(/^(pcx|pcr|pcd|pcms)-([a-z0-9-]{3,40})(?:~(\d+))?$/); const chm = r.match(/^chl-([a-z]+)$/) ? ['', 'chl', r.slice(4)] : r.match(/^(chx|chp|chr)-([a-z]+)-(\d{2})$/);
      if (st && isGuest() && /^(rd|gr|ws|sp|lab|gm|vw)-/.test(r)) m.append(guestWall('Create an account and choose a plan to open this'));   // a guest preview is the lesson and its practice only
      else if (me && st && needsLearnerPage(r) && Family.gateFor()) Family.gate();
      else if (st && !isGuest() && /^contract-\d+$/.test(r)) await Family.contractPage(r.slice(9));
      else if (r.startsWith('ctest-')) await viewClassTest(r.slice(6));
      else if (r.startsWith('gm-')) await viewSecGames(secFromRoute(r)); else if (r.startsWith('v-')) viewVideo(secFromRoute(r)); else if (r.startsWith('vw-')) viewVideo(secFromRoute(r), true); else if (r.startsWith('sp-')) viewSpeak(secFromRoute(r)); else if (r.startsWith('ex-')) viewExercises(secFromRoute(r)); else if (r.startsWith('gr-')) viewGrammar(secFromRoute(r)); else if (r.startsWith('rd-')) { const x = secFromRoute(r); UI.rdTab = x; go('ex-' + r.slice(3)); }   /* old Read links open the Reading round of Practice */ else if (r.startsWith('ws-')) { if (Core.TAP) return go('v-' + r.slice(3)); await viewWorksheet(secFromRoute(r)); } else if (r.startsWith('lab-')) viewLab(secFromRoute(r)); else if (r.startsWith('isle-')) await viewIsle(secFromRoute(r));
      else if (PP && /^ppm?-[0-9a-f-]{36}$/.test(r)) { if (!me) go('signin'); else if (r.startsWith('ppm-')) await PP.markView(r.slice(4)); else await PP.view(r.slice(3)); }
      else if (/^unsub-[0-9a-f-]{36}$/.test(r)) viewUnsub(r.slice(6));
      else if (/^report-[0-9a-f-]{36}$/.test(r)) await Family.reportPage(r.slice(7));
      else if (/^gaps-\d+-\d+$/.test(r)) { if (!st || isGuest()) go('signin'); else await viewGaps(...r.slice(5).split('-').map(Number)); }
      else if (/^courses(-\w+)?$/.test(r)) await viewCourses(r.split('-')[1]);
      else if (/^course-[a-z0-9-]+$/.test(r)) await viewCourse(r.slice(7));
      else if (cpm && st) { if (cpm[1] === 'cpx') await viewCpExam(cpm[2]); else await viewCpResult(cpm[2]); }
      else if (pcm && st) { if (pcm[1] === 'pcx') await viewPcExam(pcm[2]); else if (PCP_ID.test(pcm[2])) await viewPcPaper(pcm[2], pcm[1] === 'pcms'); else if (pcm[1] === 'pcd' || pcm[1] === 'pcms') await viewPcPrint(pcm[2], pcm[1] === 'pcms'); else await viewPcResult(pcm[2], Number(pcm[3]) || 0); }
      else if (/^pc(-\d+)?$/.test(r) && st) await viewPc(Number(r.slice(3)) || 0);
      else if (/^game-[a-z]+$/.test(r)) await viewGame(r.slice(5));
      else if (chm) { if (chm[1] === 'chl') await viewChList(chm[2]); else if (!st) go('signin'); else if (chm[1] === 'chx') await viewChExam(chm[2], chm[3]); else if (chm[1] === 'chp') await viewChPractice(chm[2], chm[3]); else await viewChResult(chm[2], chm[3]); }
      else if (pm && st) { if (isGuest() && pm[1] !== 'stage') m.append(guestWall('Sign up free to continue')); else if (pm[1] === 'stage') await viewStage(+pm[2]); else if (pm[1] === 'checkout') await viewCheckout(+pm[2]); else if (pm[1] === 'fx') await viewFinalExam(pm[2]); else await viewFinalResult(pm[2]); }
      else if (st && isGuest() && GUEST_WALL[r]) m.append(guestWall(GUEST_WALL[r]));
      else if (st && LEARNER[r]) await LEARNER[r](); else if (ACCOUNT[r]) await ACCOUNT[r](); else if (PUBLIC[r]) await PUBLIC[r](); else viewHome();
    } catch (e) { console.error(e); if (seq === renderSeq) m.append(el('div', { class: 'banner adv', role: 'alert' }, 'Something went wrong loading this page. ', el('button', { class: 'btn small', type: 'button', onclick: () => render() }, 'Try again'))); }
    clearTimeout(skT); mo.disconnect(); if (skel) { skel.remove(); skel = null; }
    if (seq !== renderSeq) return;
    if (st && !isGuest() && (/^stage-\d+$/.test(r) || ['home', 'bank', 'tests', 'checkpoint', 'final', 'profile', 'board'].includes(r)) && !document.getElementById('stageSwitch') && !m.querySelector('.lockcard#stageSoon,#childGate,#sixteen,#familyConfirm')) m.prepend(stageSwitcher());
    if (st && !isGuest() && ['home', 'profile', 'settings'].includes(r)) { const fb = Family.banner(); if (fb) m.prepend(fb); }
    document.title = pageTitle(location.hash.slice(1) || r);
    if (st && Family.gateFor()) { const d = document.getElementById('tutorDock'); if (d) d.remove(); } else tutorDock(location.hash.slice(1) || r);
    m.focus({ preventScroll: true }); window.scrollTo(0, 0);
  }
  // the browser tab names the page itself; course pages name their own course, not the one last opened
  const PAGE_TITLES = { welcome: 'Camday – Science, Mathematics and English for Cambridge Stages 1 to 9', pricing: 'Camday – Prices', help: 'Camday – Help',
    signin: 'Camday – Log in', signup: 'Camday – Sign up', courses: 'Camday – Courses', terms: 'Camday – Terms', payment: 'Camday – Prices and payment', family: 'Camday – A parent confirms', sixteen: 'Camday – My own choices', privacy: 'Camday – Privacy', 'privacy-kids': 'Camday – Privacy for children',
    cookies: 'Camday – Cookies', refund: 'Camday – Refund and after-sales policy', contact: 'Camday – Contact', news: 'Camday – News', verify: 'Camday – Check a certificate', admin: 'Camday – Admin', staff: 'Camday – Staff' };
  function pageTitle(r) {
    if (PAGE_TITLES[r]) return PAGE_TITLES[r];
    const g = (r.match(/^(?:stage|checkout)-(\d+)$/) || [])[1];
    if (g && Core.STAGES.includes(+g)) return `Camday – Cambridge ${Core.stageLabel(+g)}`;
    if (/^courses-/.test(r)) return PAGE_TITLES.courses;
    const pcs = (r.match(/^pc(?:-(\d+))?$/) || [])[0] ? Number(r.slice(3)) || Core.STAGE : 0; if (pcs) return `End-of-year Progress Check, Cambridge ${Core.subjectOf(pcs)} Stage ${Core.levelOf(pcs)} – Camday`;
    return `Camday – Cambridge ${Core.stageLabel()}`;
  }
  // Tutor Camday: a hint-first helper for the course being studied (server: supabase/functions/tutor). Enrolled learners only,
  // never during a test or exam; the conversation lives in this tab only and restarts when the lesson changes.
  function tutorDock(r) {
    const me = Core.S.me, role = me && me.profile && me.profile.role;
    const ok = me && st && !isGuest() && Backend.tutor && !Guard.on && !document.body.classList.contains('exam-mode')
      && ((Core.enrolled(Core.STAGE) && Core.hasTutor()) || Core.S.tester || role === 'admin')   // Tutor Camday: 1-year plan
      && !/^(test|tests|result|remedial|final|welcome|signin|signup|admin|staff|plans)$|^(fx|fres|cpx|cpr|chx|checkout)-/.test(r);
    let dock = document.getElementById('tutorDock');
    if (!ok) { if (dock) dock.remove(); return; }
    const sid = /^(v|vw|ex|sp|gr|lab|ws)-\d+-\d+$/.test(r) ? secFromRoute(r) : null, s = sid && Core.sec(sid);
    const topic = C && C.unit ? (s ? `${C.unit.title}: ${s.title}` : C.unit.title) : '', goal = s ? s.objs.map(o => (C.objectives[o] || {}).t || '').filter(Boolean).join(' ') : '';
    const key = `${st.id}|${Core.STAGE}|${topic}`, T = UI.tutor = UI.tutor && UI.tutor.key === key ? UI.tutor : { key, hist: [], open: UI.tutor ? UI.tutor.open : false, busy: false };
    if (dock) dock.remove();
    const chat = el('div', { class: 'spchat tdchat', id: 'tdChat', 'aria-live': 'polite' });
    const say = (who, text) => { chat.append(el('div', { class: 'spb ' + who }, el('small', {}, who === 'a' ? 'Tutor Camday' : st.alias || 'You'), el('p', { style: 'white-space:pre-line' }, text))); chat.scrollTop = chat.scrollHeight; };
    const NONE = { plan: 'Tutor Camday is part of the 1-year plan.', test: 'Tutor Camday is closed while a test is open. Good luck!', limit: 'You have used today’s questions. Come back tomorrow, or ask your teacher.', not_enrolled: 'Tutor Camday is for learners on this course.', off: 'Tutor Camday is not switched on yet.', consent: Family.t2('Tutor đang tắt. Cha mẹ bật ở Cài đặt → Quyền dữ liệu của con.', 'The Tutor is off. A parent can switch it on in Settings → Your child’s data choices.') };
    const input = el('textarea', { id: 'tdInput', rows: 2, maxlength: 600, placeholder: 'Ask about this lesson…', 'aria-label': 'Your question' });
    const send = el('button', { class: 'btn primary', type: 'button', id: 'tdSend' }, 'Send');
    const ask = async () => { const q = input.value.trim(); if (!q || T.busy) return;
      T.busy = true; send.disabled = input.disabled = true; say('u', q); input.value = '';
      const wait = el('div', { class: 'spb a wait' }, el('small', {}, 'Tutor Camday'), el('p', {}, '…')); chat.append(wait); chat.scrollTop = chat.scrollHeight;
      const res = await Backend.tutor({ learnerId: st.id, stage: Core.STAGE, topic, goal, history: T.hist.slice(), question: q });
      wait.remove(); T.busy = false; send.disabled = input.disabled = false;
      if (res && res.via === 'ai') { T.hist.push({ r: 'u', t: q }, { r: 'a', t: res.reply }); say('a', res.reply); }
      else say('a', NONE[res && res.reason] || 'Tutor Camday cannot answer right now. Please try again in a minute.');
      input.focus(); };
    send.onclick = ask; input.onkeydown = e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); ask(); } };
    const panel = el('section', { class: 'card tdpanel', id: 'tutorPanel', role: 'dialog', 'aria-label': 'Tutor Camday', hidden: !T.open },
      el('div', { class: 'tdhead' }, el('b', {}, 'Tutor Camday'), el('span', { class: 'muted small' }, topic),
        el('button', { type: 'button', class: 'btn small ghost', onclick: () => { T.hist = []; chat.textContent = ''; hello(); } }, 'New chat'),
        el('button', { type: 'button', class: 'x', 'aria-label': 'Close', onclick: () => toggle(false) }, '×')),
      chat, el('div', { class: 'tdrow' }, input, send),
      el('p', { class: 'muted small', style: 'margin:6px 0 0' }, 'The tutor gives hints first, so you learn to solve it yourself. Do not share your full name, address or school.'));
    const fab = el('button', { type: 'button', class: 'btn primary tdfab', id: 'tutorFab', 'aria-expanded': String(T.open), 'aria-controls': 'tutorPanel' }, 'Ask Tutor');
    const toggle = on => { T.open = on; panel.hidden = !on; fab.setAttribute('aria-expanded', String(on)); if (on) input.focus(); };
    fab.onclick = () => toggle(!T.open);
    const hello = () => say('a', s ? `Hi! Stuck on “${s.title}”? Tell me the question and what you have tried.` : 'Hi! Tell me what you are stuck on and what you have tried.');
    if (T.hist.length) T.hist.forEach(h => say(h.r, h.t)); else hello();
    dock = el('div', { id: 'tutorDock', class: 'tddock' }, panel, fab); document.body.append(dock);
    UI.tutorAsk = text => { document.querySelectorAll('.tdnudge').forEach(x => x.remove()); toggle(true); input.value = text; input.focus(); input.setSelectionRange(text.length, text.length); };
  }
  window.addEventListener('hashchange', render);
  if (window.Words) {
    const wk = () => 'words-stage' + Core.STAGE;
    Words.init({ stage: () => Core.STAGE,
      book: () => { const S = Core.S; if (!S.states) S.states = {}; const k = wk();
        if (!S.states[k] && S.guest) { try { S.states[k] = JSON.parse(localStorage.getItem('atomic.words.v1.' + k) || 'null'); } catch (e) { } }
        S.states[k] = S.states[k] || {}; S.states[k].words = S.states[k].words || {}; return S.states[k].words; },
      save: () => { const s0 = Core.cur(); if (!s0) return; const k = wk(), state = { words: (Core.S.states[k] || {}).words || {} };
        if (Core.S.guest) { try { localStorage.setItem('atomic.words.v1.' + k, JSON.stringify(state)); } catch (e) { } return; }
        Backend.saveProgress(s0.id, k, state).catch(() => { }); } });
    window.addEventListener('pagehide', () => Words.flush());
    window.toastWord = t => toast(t);
  }
  async function boot() {
    await loadLang();
    // paragraph answers in practice are marked on the server (AI against the mark scheme) once signed in
    if (Backend.aiMark && window.QE) QE.aiMark = (q, text) => (q.type === 'explain' ? Backend.explainMark : Backend.aiMark).call(Backend, { unit: Core.UNIT, qid: q.id, text: String(text || '') });
    if (Backend.working && window.QE) QE.working = { can: () => !!(st && !isGuest() && Core.may('ai_photo') && (Core.hasTutor() || Core.S.tester)), send: (q, image) => Backend.working({ learnerId: st.id, unit: Core.UNIT, qid: q.id, image }) };
    // a slow first load: once the splash logo has been written once, show the page's shape instead
    const bootSk = setTimeout(() => { Loading.bootSkeleton(Loading.kindFor(location.hash.slice(1) || 'home')); Loading.hideSplash(); }, Math.max(250, 1100 - performance.now()));
    try {
      if (Backend.demo && location.search.includes('reset')) Backend.demo.reset();
      await Core.boot(); C = Core.C; clearTimeout(bootSk);
    } catch (e) { clearTimeout(bootSk); console.error(e); Loading.hideSplash(); document.getElementById('app').innerHTML = '<p style="padding:24px;font-family:sans-serif">Sorry – the course could not load. Please check your connection and reload the page.</p>'; return; }
    render().finally(() => { Loading.hideSplash(); cardReturn(); });
    // the browser's Back button on the payment page brings this page back as it was left, its pay button still waiting
    addEventListener('pageshow', ev => { if (ev.persisted && Backend.cardPending && Backend.cardPending()) render().finally(cardReturn); });
  }
  // back from the payment page of payOS or Dodo (?card=back): wait for the courses to open, then greet; a cancelled payment says so
  async function cardReturn() {
    const p = Backend.cardPending && Backend.cardPending(), q = new URLSearchParams(location.search), back = q.has('card'); let s = q.get('status');
    if (back || s) history.replaceState(null, '', location.pathname + location.hash);
    if (!p || !st || st.id !== p.lid) return;
    for (let i = 0; i < 120 && st && st.id === p.lid; i++) {   // 5 s × 120 = 10 min
      if (p.order && i % 3 === 0) s = await Backend.payCheck(p.order) || s;   // payOS: our server asks it and opens a paid order, so a late webhook does not matter
      if (s && !['succeeded', 'PAID', 'PROCESSING', 'PENDING', 'UNDERPAID'].includes(s)) { Backend.cardPending(null); if (back) toast('The payment was not completed – nothing was charged.'); return; }
      if (p.order && !back && s !== 'PAID') return;   // an order nobody has paid: looked at again on the next visit
      if (back && !i && (!p.order || s === 'PAID')) toast('Payment received – opening your course…');
      const rows = await Backend.enrolments(p.lid).catch(() => null);
      if (rows && p.stages.every(k => rows.some(r => String(r.stage) === String(k) && (r.status || 'active') === 'active'))) { Backend.cardPending(null); return welcomePaid(p.stages, p.term, rows); }
      await new Promise(r => setTimeout(r, 5000)); }
  }
  // one device at a time (learner accounts): a log-in elsewhere removes this device's session; notice it within ~20 s, on coming back to the tab,
  // and before a Unit Test starts or is sent, then sign out with a message. The server also refuses the old session (see claim_device).
  let kicking = false;
  async function toLogin(kicked) {
    if (kicking) return; kicking = true;
    try { Core.flush && Core.flush(); } catch (e) { }   // answers waiting to be saved go out first (the old token still writes for a while)
    await Backend.signOut().catch(() => { }); await Core.boot(C).catch(() => { }); st = null; UI.su = null; UI.kicked = kicked; go('signin');   // the log-in page shows why
    kicking = false;
  }
  const kickedOut = () => toLogin(true);
  async function deviceCheck() {
    const me = Core.S.me; if (!me || kicking || !st || st.id === 'guest' || ['admin', 'marker'].includes(me.profile && me.profile.role) || Core.S.org || !Backend.deviceOk) return true;
    if (await Backend.deviceOk()) return true; kickedOut(); return false;
  }
  setInterval(deviceCheck, 20000); addEventListener('focus', deviceCheck); document.addEventListener('visibilitychange', () => { if (!document.hidden) deviceCheck(); });
  for (const fn of ['startTest', 'submitTest']) { const orig = Backend[fn] && Backend[fn].bind(Backend); if (orig) Backend[fn] = async b => { if (!(await deviceCheck())) throw Object.assign(new Error('other_device'), { code: 'other_device' }); return orig(b); }; }
  window.AtomicApp = { render, go, family: Family, get st() { return st; }, UI, get C() { return C; } };
  boot();
})();
