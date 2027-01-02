/* Camday — Science Stage 7. Views and routing (v3: student accounts, guest mode, server marking).
   Visual language: Camday Cambridge Science Design System v3. */
(function () {
  const { el, en, esc } = QE;   // en: words of the course, which stay English on a translated page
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
    docUrl(h).then(u => { if (u && w) w.location = u; else { if (w) w.close(); toast(Core.S.guest ? `Units ${FREE_TWO} open with a free account, the other units with a plan.` : 'This is part of a course you have not opened yet.'); } });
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
  // the Tab key goes round inside a window that lies over the page, never to what stands behind it (PLACE-KEYS-01); the focus can also be on the words of the window, with no button after them
  const tabRing = (w, ev) => { if (ev.key !== 'Tab') return; const l = [...w.querySelectorAll('a[href],button,input,select,textarea,summary,[tabindex]')].filter(x => !x.disabled && x.tabIndex >= 0 && x.getClientRects().length), me = document.activeElement, at = l.indexOf(me);
    if (l.length && (ev.shiftKey ? at < 1 : !l.some(x => me.compareDocumentPosition(x) & 4))) { ev.preventDefault(); l[ev.shiftKey ? l.length - 1 : 0].focus(); } };
  function modal(title, body, buttons, gone) {   // gone: told when the window closes, whatever closed it
    const was = document.activeElement, bg = el('div', { class: 'modal-bg' + (calm() ? ' s79' : ''), role: 'dialog', tabindex: '-1', 'aria-modal': 'true', 'aria-label': title });   // tabindex: a click on its words keeps the keys in the window, or Escape was dead (WINDOW-KEYS-01)
    const close = () => { bg.remove(); if (gone) gone(); if (document.activeElement === document.body && was && was.isConnected) was.focus({ preventScroll: true }); };   // back to what opened it, unless the answer has moved the focus
    const box = el('div', { class: 'modal' }, el('button', { type: 'button', class: 'mclose', 'aria-label': 'Close', onclick: close }, AtomicIcons.ic('x', { plain: true, size: 18 })), el('h3', {}, title), typeof body === 'string' ? el('p', {}, body) : body,
      el('div', { class: 'btnrow end' }, ...buttons.map(b => el('button', { class: 'btn small ' + (b.cls || ''), type: 'button', onclick: async ev => { const btn = ev.currentTarget; btn.disabled = true; let keep; try { keep = b.on && await b.on(); } finally { btn.disabled = false; } if (keep !== true) close(); } }, b.t))));
    bg.append(box); document.body.append(bg); const f = box.querySelector('button.primary') || box.querySelector('button'); f && f.focus({ preventScroll: true });   // a long window opens at its start, not at its last button
    bg.addEventListener('keydown', e => { if (e.key === 'Escape') close(); else if (e.repeat && e.key === 'Enter' && e.target.matches('button')) e.preventDefault(); else tabRing(bg, e); }); bg.addEventListener('click', e => { if (e.target === bg && !box.style.pointerEvents) close(); });
    box.style.pointerEvents = 'none'; setTimeout(() => { box.style.pointerEvents = ''; }, 400);   // the second tap of a hurried finger is no answer to the window that opens under it; the keyboard may answer at once, but not with a key that is still held (MIC-TAP-01)
    return close;
  }
  // a window that has a look of its own (the notes, the book, the story): the keyboard goes into it, stays in it and comes back to what opened it. Gives the way out of the page (WINDOW-KEYS-02)
  function layer(ov, close, at = ov) {   // at: where the keys go first; a long text is scrolled by them
    const was = document.activeElement; ov.tabIndex = at.tabIndex = -1; document.body.append(ov); at.focus({ preventScroll: true });
    ov.addEventListener('keydown', e => { if (e.key === 'Escape') { e.stopPropagation(); close(); } else tabRing(ov, e); });
    return () => { ov.remove(); if (document.activeElement === document.body && was && was.isConnected) was.focus({ preventScroll: true }); };
  }
  // ---- interface languages (Vietnamese, Arabic, Hindi, Chinese): web/i18n/<lang>.json, made by tools/i18n_public.py from tools/i18n/*.py
  // { t: { English text: translation }, p: [[English with {} for a number and {t} for a name or title, translation], …] }
  // shortcut: the page is translated after it is drawn, by exact text; lesson content (questions, notes, titles) and the staff pages stay English; move to keyed strings if a string is missed often
  const LANGS = { en: 'English', vi: 'Tiếng Việt', ar: 'العربية', hi: 'हिन्दी', zh: '中文' };
  const FLAG_EMOJI = { en: '🇬🇧', vi: '🇻🇳', ar: '🇸🇦', hi: '🇮🇳', zh: '🇨🇳' }, flag = k => (/Win/.test(navigator.platform) ? '' : FLAG_EMOJI[k] + ' ');   // Windows shows emoji flags as letters ("GB EN"): none there
  const LANG = (() => { let l = ''; try { l = localStorage.getItem('camday.lang') || ''; } catch (e) { } return LANGS[l] ? l : 'en'; })();   // English unless the visitor picked another language (the browser language is not used)
  const T2 = (vi, en) => (LANG === 'vi' ? vi : en), LOC = LANG === 'vi' ? 'vi-VN' : 'en-GB', DLOC = LANG === 'en' ? 'en-GB' : LANG === 'vi' ? 'vi-VN' : LANG;   // one language on a screen: Vietnamese where the page is Vietnamese, English everywhere else (ONE-LANG-01)
  let DICT = null, PATS = [], trBusy = false; const TRC = new Map();
  const SKIP = 'script, style, svg, textarea, input, code, .katex';
  // the words of the course stay English: what QE.en draws (data-notr) and these older classes; data-tr is a word of the interface inside such a box. The nearest mark counts (COURSE-EN-01)
  const OWN = '.a4, .qp, .opt, .opts, .why > :not(b), .lsteps .why, .stepwhy, .notes, .reader, .tmsg, .cap span, .trans, [data-notr]';
  const own = e => { const x = e.closest('[data-tr], ' + OWN); return x && !x.matches('[data-tr]'); };
  const named = t => ((Core.INDEX || {}).units || []).some(u => u.t === t || (u.sections || []).some(x => x.t === t));   // the name of a unit or lesson, inside a sentence of the interface too: "Lesson 2.6 · Time"
  // Arabic runs from right to left: an English name inside a sentence stands alone (U+2068 … U+2069), or its question mark jumps to its front, and an arrow points the other way (RTL-NAME-01)
  const RTL = LANG === 'ar', alone = x => (RTL && /[A-Za-z]/.test(x) && !/[\u0600-\u06FF\u2068]/.test(x) ? `\u2068${x}\u2069` : x), turned = s => (RTL && s ? s.replace(/[→←]/g, a => (a === '→' ? '←' : '→')) : s || '');
  const byPart = s => { if (!/ [·›] /.test(s)) return s; const l = s.split(/( [·›] )/), t = l.map((x, i) => (i % 2 || named(x) ? x : trText(x) || x)); return t.every((x, i) => x === l[i]) ? s : t.map(alone).join(''); };   // "Section 3.1 · Video", "Unit 3 › 3.1 › Practice": each part has a row of its own
  function trText(raw) {
    if (TRC.has(raw)) return TRC.get(raw);
    let v = DICT.t[raw] || null;
    if (!v) for (const [re, tr] of PATS) { const m = re.exec(raw); if (m) { let i = 0; v = tr.replace(/\{(\d?)\}/g, (_, k) => { const x = m[(k === '' ? i++ : +k) + 1] || ''; return named(x) ? alone(x) : DICT.t[x] || (/^(Cambridge |Science |Mathematics |English )*(\(ESL\) |as a Second Language )?Stage \d|^Unit \d+$/.test(x) && trText(x)) || alone(byPart(x)); }); break; } }   // a name inside a sentence is translated too when it has a row
    if (!v && byPart(raw) !== raw) v = byPart(raw);
    if (!v) { const m = /^([^\p{L}\p{N}“"(]+ )?(.+?)( [^\p{L}\p{N}”")]+)?$/u.exec(raw), x = m && (m[1] || m[3]) && trText(m[2]); if (x) v = turned(m[1]) + x + turned(m[3]); }   // "▶ Watch", "Try it at home →": a sign in front or behind is not part of the row
    TRC.set(raw, v); if (v) TRC.set(v, v); return v;   // a translation is not translated again
  }
  const TR = t => (DICT && trText(t)) || t;
  function trDom() {
    trBusy = false; if (!DICT || /^(admin|staff|teacher)/.test(location.hash.slice(1))) return;
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) { const p = n.parentElement; const raw = n.nodeValue.trim(); if (!raw || raw.length < 2 || !/[A-Za-z]/.test(raw) || !p || p.closest(SKIP) || own(p)) continue;
      const v = trText(raw.replace(/\s+/g, ' ')); if (v && v !== raw) { n.nodeValue = n.nodeValue.replace(raw, v); p.dir = RTL ? 'rtl' : 'auto'; } }
    document.querySelectorAll('[placeholder], [aria-label], [title]').forEach(e => ['placeholder', 'aria-label', 'title'].forEach(at => { const o = e.getAttribute(at); const v = o && /[A-Za-z]/.test(o) && trText(o); if (v && v !== o && !own(e)) e.setAttribute(at, v); }));   // the same value written again wakes the observer again, without end (TR-LOOP-01)
  }
  async function loadLang() {
    if (LANG === 'en') return;
    try { DICT = await (await fetch(`i18n/${LANG}.json`)).json(); document.documentElement.lang = LANG;
      PATS = (DICT.p || []).map(([k, v]) => [new RegExp('^' + k.split(/(\{t?\})/).map(x => x === '{}' ? '(\\d[\\d.,–-]*)' : x === '{t}' ? '(.+?)' : x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('') + '$'), v]);
      new MutationObserver(() => { if (!trBusy) { trBusy = true; requestAnimationFrame(trDom); } }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['placeholder', 'aria-label', 'title'] }); } catch (e) { DICT = null; }
  }
  // small: a flag and two letters, for a visitor in the header, in the phone menu and on the home page; the list it opens has the full names. The one with the id stands in the footer
  const langPick = small => { const sel = el('select', { id: small ? null : 'langPick', 'aria-label': TR('Language'), onchange: () => { try { localStorage.setItem('camday.lang', sel.value); } catch (e) { } location.reload(); } },
    ...Object.entries(LANGS).map(([k, v]) => el('option', { value: k, lang: k }, flag(k) + v))); sel.value = LANG;
    return el('label', { class: 'langpill' + (small ? ' small' : ''), 'data-notr': '' }, small ? el('b', { 'aria-hidden': 'true' }, flag(LANG) + LANG.toUpperCase()) : null, sel); };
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
    const ladder = [li.level + 1, li.level + 2, li.level + 3].filter(L => L <= Math.max(FL, li.level + 1)).map(L => el('span', { class: 'xpg-step' + (L === FL ? ' goal' : '') }, el('b', {}, 'Level ' + L), el('small', {}, TestRules.xpForLevel(L).toLocaleString(DLOC) + ' XP')));
    modal('How XP and levels work', el('div', { class: 'xpg', id: 'xpGuide' },
      el('div', { class: 'xpg-now' }, el('span', { class: 'lvx-badge big', 'aria-hidden': 'true' }, el('i', {}, String(li.level))),
        el('span', { class: 'xpg-nowtxt' }, el('b', {}, `Level ${li.level} · ${li.xp.toLocaleString(DLOC)} XP`),
          el('span', { class: 'lvbar wide' }, el('i', { style: `width:${li.pct}%` })),
          el('small', {}, `${li.pct}% of the way to level ${li.level + 1} · ${left.toLocaleString(DLOC)} XP to go`))),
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
  // one short message under the header, never over the answers or the microphone (TOAST-COVER-01); the next one stands clear of those before it, also when they take two lines on a phone
  function toast(t, kind = 'toast', ms = 2700) { const n = [...document.querySelectorAll('.toast,.xptoast,.lvtoast')].reduce((s, x) => s + x.offsetHeight + 12, 0);
    const x = el('div', { class: kind, role: 'status', style: `--n:${n}px` }, t); document.body.append(x); setTimeout(() => x.remove(), ms); }
  function xpTick() { }
  const levelSay = li => `Level ${li.level}, ${li.pct}% of the way to level ${li.level + 1}. How XP works`;
  let xpAcc = 0, xpT = null, newLevel = 0;
  window.addEventListener('atomic:xp', e => {
    const d = e.detail; xpAcc += d.gain; if (d.levelUp) newLevel = d.level; clearTimeout(xpT);
    xpT = setTimeout(() => { if (newLevel) { confetti(); toast([el('b', {}, `⭐ Level ${newLevel}!`), el('span', {}, `+${xpAcc} XP`)], 'lvtoast', 4200); } else if (xpAcc > 0) toast(`+${xpAcc} XP`, 'xptoast', 1600); xpAcc = newLevel = 0;
      const p = document.getElementById('levelPill'); if (p) { const li = Core.levelInfo(); p.querySelector('b').textContent = 'Level ' + li.level; p.querySelector('.lvx-badge i').textContent = li.level; p.querySelector('.lvx-pct').textContent = li.pct + '%'; p.querySelector('.lvbar i').style.width = li.pct + '%'; p.setAttribute('aria-label', levelSay(li)); fitTop(); } }, 500);   // "9%" becomes "16%": the line may be too long now
  });
  function initialChip(size) { const a = myAvatar(); if (a) return el('span', { class: 'ini avimg', style: `width:${size}px;height:${size}px`, html: a }); return el('span', { class: 'ini', style: `width:${size}px;height:${size}px;font-size:${Math.round(size * .42)}px` }, ((st && st.alias) || '?').slice(0, 1).toUpperCase()); }
  const isGuest = () => !!Core.S.guest;
  const GUEST_UNIT = TestRules.GUEST_UNITS.join(' and ');   // the unit a visitor may open, whole: "3"
  const FREE_TWO = Core.PREVIEW.join(' and ');   // the units a free account opens, whole: "1 and 3"
  function startGuest(n, room = 'v') { const id = typeof n === 'string' ? n : n + '.1'; if (!Core.S.me && !Core.cur()) toast('Welcome! You are previewing as a guest.'); go(room === 'xp' ? room : room + '-' + R(id)); }   // n: a unit (its first lesson) or a lesson; room: 'v' its film, 'ex' its practice, 'xp' the experiment of its unit
  function guestWall(title) {   // a visitor can sign up; a free account can choose a plan
    const g = isGuest();
    return lockCard('guestWall', title, el('p', {}, g ? `Without an account Unit ${GUEST_UNIT} of every course is open. A free account opens Units ${FREE_TWO} and the first two sets of exam papers. A plan opens every unit and all the papers.` : `Your free account opens Units ${FREE_TWO} of your stage. A plan opens every unit and the study tools.`),
      el('div', { class: 'btnrow' }, ...(g ? [el('a', { class: 'btn gold', href: '#signup' }, 'Sign up free'), el('a', { class: 'btn ghost', href: '#signin' }, 'I already have an account')] : [el('a', { class: 'btn gold', href: '#plans' }, 'See plans')])));
  }
  function burst(host) {
    const b = el('div', { class: 'burst', 'aria-hidden': 'true' }); const cols = ['#F3BF69', '#0149AF', '#1E8E4E', '#2F6FD6', '#8DB3EC'];
    for (let i = 0; i < 16; i++) { const w = el('span', { style: `transform:rotate(${i * 22.5}deg)` }); w.append(el('i', { style: `background:${cols[i % 5]};left:${(i % 3) * 14}px;animation-delay:${(i % 4) * .04}s` })); b.append(w); }
    host.append(b); setTimeout(() => b.remove(), 1100);
  }
  function confetti() { const c = el('div', { class: 'confetti', 'aria-hidden': 'true' }); const cols = ['#F3BF69', '#0149AF', '#1E8E4E', '#F08A4B', '#8E6CC9']; for (let i = 0; i < 60; i++) c.append(el('i', { style: `left:${Math.random() * 100}%;background:${cols[i % 5]};animation-delay:${Math.random() * .8}s` })); document.body.append(c); setTimeout(() => c.remove(), 3800); }
  const onCheck = (card, q, rec) => (g) => { if (g.ok) burst(card); else { card.classList.remove('shake'); void card.offsetWidth; card.classList.add('shake'); } setTimeout(xpTick, 50);
    setTimeout(() => { const f = card.querySelector('.lrseg ~ .fb') || card.querySelector('.fb'); if (f) f.scrollIntoView({ block: 'nearest' }); }, 80);   // on a phone the words after a check lay under the bar with Back and Next (WORDS-HIDDEN-01); of "Listen and repeat" those at the end, not those of its first part (REPEAT-END-01)
    if (!g.ok && q && rec && rec.tries >= 2) tutorNudge(q);
    if (q && st) Backend.track('answer', { learner: st.id, unit: Core.UNIT, q: q.id, ok: !!g.ok, try: g.try || (rec && rec.tries) || 1, ...(rec === st.items[q.id] ? {} : { apart: 1 }) }); };   // apart: a review with a record of its own, not the one of the lesson; the letter of the day tells them apart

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
    for (const k of ['', 'top-1', 'top-2']) { c.remove('top-1', 'top-2'); if (k) c.add(k); if (end.getBoundingClientRect().right <= document.documentElement.clientWidth - 8) break; }
  }
  addEventListener('resize', fitTop); if (document.fonts) document.fonts.addEventListener('loadingdone', fitTop);
  // what the two ☰ buttons open starts where the header ends now (there may be a bar above it), one at a time; Escape closes it; every button of a pane says whether it is open (MENU-PLACE-01)
  const PANES = { 'menu-open': 'mainnav', 'toc-open': 'toc' }, paneBtns = k => [...document.querySelectorAll(`[aria-controls="${PANES[k]}"]`)];
  function pane(open) { const top = document.querySelector('.top'); if (top) document.documentElement.style.setProperty('--head', `${Math.round(top.getBoundingClientRect().bottom)}px`);
    for (const k in PANES) { document.body.classList.toggle(k, k === open); paneBtns(k).forEach(b => b.setAttribute('aria-expanded', String(k === open))); } }
  const opener = k => () => pane(document.body.classList.contains(k) ? '' : k);
  const MENUS = '.usermenu:not([hidden]),.stmenu:not([hidden])', menuBtn = m => m.parentElement.querySelector('[aria-expanded]'), shutMenu = m => { m.hidden = true; menuBtn(m).setAttribute('aria-expanded', 'false'); };
  addEventListener('keydown', e => { if (e.key !== 'Escape') return; const k = Object.keys(PANES).find(x => document.body.classList.contains(x)), m = !k && document.querySelector(MENUS); if (k) { pane(''); const b = paneBtns(k).find(x => x.offsetParent); if (b) b.focus(); } else if (m) { shutMenu(m); menuBtn(m).focus(); } });
  function navLink(href, label, on) { return el('a', { href: '#' + href, class: on ? 'on' : '', 'aria-current': on ? 'page' : null }, label); }
  function shell(opts) {
    const me = Core.S.me, r = location.hash.slice(1) || (me ? 'home' : 'welcome'); const app = document.getElementById('app'); app.innerHTML = '';
    document.body.classList.remove('gate', 'g-signin', 'g-signup');
    const area = r.startsWith('v-') || r.startsWith('rd-') || r.startsWith('vw-') || r.startsWith('sp-') || r.startsWith('ex-') || r.startsWith('gr-') || r.startsWith('ws-') || r.startsWith('lab-') || /^u-\d+$/.test(r) || /^stage-\d+$/.test(r) || /^checkout-\d+$/.test(r) || r === 'map' || r === 'xp' || r === 'level' ? 'course' : r === 'bank' || r === 'topic' || r === 'drill' ? 'bank' : r === 'test' || r === 'tests' || r === 'result' || r === 'remedial' || r === 'final' || /^f(x|res)-\d+$/.test(r) ? 'test' : r === 'profile' || r === 'cert' ? 'profile' : r === 'board' ? 'board' : r === 'home' ? 'home' : r === 'challenge' || /^ch[lxpr]-/.test(r) ? 'challenge' : r === 'games' || /^game-/.test(r) ? 'games' : r;
    const right = el('span', { class: 'topright' });
    let nav;
    if (st) {
      const sk = Core.streak(st);
      const s = el('a', { class: 'pill streak', href: isGuest() ? '#home' : '#profile', title: `${sk}-day streak`, 'aria-label': `${sk}-day streak` }); s.innerHTML = FLAME; s.append(String(sk));
      document.body.classList.toggle('plain', Core.STAGE >= 27 && Core.STAGE <= 29);   // ESL 7–9: a plain Secondary course, no XP, levels or rewards
      const li = Core.levelInfo();
      const lv = el('button', { class: 'lvx', type: 'button', id: 'levelPill', title: 'How XP and levels work', 'aria-label': levelSay(li), onclick: xpGuide },
        el('span', { class: 'lvx-badge', 'aria-hidden': 'true' }, el('i', {}, String(li.level))),
        el('span', { class: 'lvx-mid' }, el('b', {}, 'Level ' + li.level), el('span', { class: 'lvbar' }, el('i', { style: `width:${li.pct}%` }))),
        el('span', { class: 'lvx-pct' }, li.pct + '%'));
      right.append(modeBtn());
      if (!me) right.append(s, lv);
      else {
        const menu = el('div', { class: 'usermenu', hidden: true, id: 'userMenu' }, el('b', {}, st.name), el('a', { href: '#profile' }, 'My progress'), el('a', { href: '#settings', id: 'settingsLink' }, 'Settings'),
          ['marker', 'admin'].includes(me.profile.role) ? el('a', { href: '#staff' }, 'Staff') : null,
          me.profile.role === 'admin' ? el('a', { href: '#admin', id: 'adminLink' }, 'Admin console') : null,
          Core.S.org ? el('a', { href: '#school', id: 'schoolLink' }, 'My school') : null,
          el('button', { type: 'button', id: 'signOut', onclick: async () => { await Core.signOut(); await Core.boot(C); st = null; go('welcome'); } }, 'Sign out'));
        const av = el('button', { class: 'namechip', type: 'button', id: 'whoBtn', 'aria-label': 'Account menu', 'aria-haspopup': 'true', 'aria-expanded': 'false', onclick: ev => { ev.stopPropagation(); menu.hidden = !menu.hidden; av.setAttribute('aria-expanded', String(!menu.hidden)); } }, initialChip(34), el('span', {}, st.alias));
        right.append(s, lv, bell(), el('span', { class: 'userwrap' }, av, menu));
      }
      nav = [navLink('home', 'Dashboard', area === 'home'), navLink(window.Islands && Islands.world(Core.STAGE) ? 'stage-' + Core.STAGE : 'u-' + Core.UNO, 'Course', area === 'course'), navLink('bank', 'Question Bank', area === 'bank'), navLink('tests', 'Tests & exams', area === 'test'), navLink('pc-' + Core.STAGE, 'Progress Check', /^pc(-\d+)?$|^pc(x|r|d|ms)-(?!cp\d)/.test(r)), navLink('checkpoint', 'Checkpoint', /^checkpoint(-\d+)?$|^pc(x|r|d|ms)-cp\d/.test(r)), LEADERBOARD ? navLink('board', 'Leaderboard', area === 'board') : null].filter(Boolean);
      if (Core.IS_PRIMARY) { nav.splice(2, 0, navLink('words', '📒 My words', area === 'words')); nav[3].textContent = DICT ? 'Question Bank' : 'Questions'; nav[4].textContent = 'Tests'; }   // the row of "Questions" says "frequent questions", the heading of faq()
    } else if (me) {
      right.append(modeBtn(), bell(), el('button', { class: 'btn small', type: 'button', id: 'signOut', onclick: async () => { await Backend.signOut(); await Core.boot(C); go('welcome'); } }, 'Sign out'));
      nav = [navLink('home', 'Home', area === 'home'), navLink('help', 'Help', area === 'help')];
      if (Core.S.org) nav.unshift(navLink('school', 'My school', area === 'school'));
      if (['marker', 'admin'].includes(me.profile.role)) nav.push(navLink('staff', 'Staff', area === 'staff'));
      if (me.profile.role === 'admin') nav.push(navLink('admin', 'Admin', area === 'admin'));
    }
    if (!me) {   // a visitor: the same menu before and after a first free lesson, when prices and schools used to give way to the learner's menu (VISITOR-MENU-01)
      right.prepend(langPick(true)); if (!st) right.append(modeBtn()); right.append(el('a', { class: 'btn small ghost', href: '#signin', id: 'signInLink' }, 'Log in'), el('a', { class: 'btn small gold', href: '#signup', id: 'signUpLink' }, 'Sign up free'));
      nav = [st ? navLink('welcome', 'Home', r === 'welcome') : navLink('home', 'Home', r === 'home' || r === 'welcome'), st ? navLink('home', 'My free lessons', area === 'home' || area === 'course') : null, navLink('checkpoint', 'Checkpoint', /^checkpoint(-\d+)?$/.test(r)), navLink('pricing', Core.BILLING_OFF && !BANK() ? 'Free test' : 'Prices', area === 'pricing'), navLink('schools', 'For schools', area === 'schools'), navLink('help', 'Help', area === 'help'),
        el('a', { class: 'navlogin', href: '#signin' }, 'Log in'), el('div', { class: 'navlang' }, 'Language', langPick(true))];
    }
    if (st || !me) nav.splice(1, 0, stagesMenu());
    nav.push(navMode()); if (me) nav.push(el('div', { class: 'navlang' }, 'Language', langPick(true)));   // phones: the header has no room for it
    const header = el('header', { class: 'top' + (me ? '' : ' guest') }, el('div', { class: 'top-in' },
      el('button', { class: 'menu-btn', type: 'button', 'aria-label': 'Menu', 'aria-expanded': 'false', 'aria-controls': 'mainnav', onclick: opener('menu-open') }, '☰'),
      el('a', { href: me && !isGuest() ? '#home' : '#welcome', class: 'brand' }, el('picture', {}, el('source', { media: '(max-width: 480px)', srcset: 'camday_icon.svg' }), el('img', { src: 'camday_logo.svg', width: 162, height: 38, alt: 'Camday — home', onload: fitTop }))),   // phones: the square icon (Safari squashes a cropped logo); a window made wider gets the long logo a moment later, and the line is measured again   // signed out: the logo opens the introduction, not the dashboard
      el('nav', { class: 'mainnav', id: 'mainnav', 'aria-label': 'Main' }, ...nav), right));
    const ENV = (window.ATOMIC_CONFIG || {}).env;
    const demoBar = Backend.mode === 'demo' ? el('div', { class: 'demobar', role: 'note' }, 'Preview mode: accounts, payments and marking are simulated and stored only in this browser.')
      : ENV === 'test' ? el('div', { class: 'demobar test', role: 'note', id: 'envBar' }, 'TEST environment – for trying the course only. Data may be reset at any time.') : null;
    const sub = el('div', { id: 'sub' });
    const side = el('aside', { class: 'toc', id: 'toc', 'aria-label': 'Course contents' }); if (st && opts.toc) side.append(tocBtn('✕ Close'), toc());   // on a phone the list covers the page and its own button
    const main = el('div', { class: 'content', id: 'main', tabindex: '-1' });
    const pub = PUB_PAGE.test(r), wrap = el('div', { class: 'wrap' + (st ? ' mine' : '') + (calm() ? ' s79' : '') + (pub ? ' pub' : '') + (/^(plans|checkout)/.test(r) ? ' paying' : '') + (opts.toc && st ? '' : ' nosidebar'), id: 'wrap' }, el('div', { class: 'layout' }, side, main));
    // the legal company line, from the site settings (only the parts that are set)
    // DMCA.com protection badge: the link to our certificate is what DMCA.com checks (refurl = this page); drawn here because the site CSP blocks DMCA's script and CSS
    const dmcaBadge = () => el('a', { class: 'dmca', id: 'DMCA-badge', href: `https://www.dmca.com/Protection/Status.aspx?ID=cd6210fe-d3a0-428c-867e-281a0a6e3569&refurl=${encodeURIComponent(location.origin + location.pathname)}`, title: 'DMCA.com Protection Status', target: '_blank', rel: 'noopener' }, el('b', {}, 'DMCA'), el('span', {}, 'PROTECTED'));
    const companyLine = () => { const c = (window.ATOMIC_CONFIG || {}).company || {}; return [c.name && el('span', { class: 'fco' }, el('b', {}, c.name)), c.taxId && el('span', { class: 'fco' }, 'Tax code: ', c.taxId), c.address && el('span', { class: 'fco' }, 'Address: ', c.address), c.phone && el('span', { class: 'fco' }, 'Hotline: ', el('a', { href: 'tel:' + c.phone.replace(/\s/g, '') }, c.phone)), c.email && el('span', { class: 'fco' }, 'Email: ', el('a', { href: 'mailto:' + c.email }, c.email))].filter(Boolean); };
    const fcol = (h, links) => el('nav', { class: 'fcol', 'aria-label': h }, el('h3', {}, h), el('ul', {}, ...links.map(([l, href]) => el('li', {}, el('a', { href }, l)))));
    const foot = el('footer', { class: 'foot' + (st && !calm() && !pub ? '' : ' index') }, el('div', { class: 'in' },   // index: four groups, one line each; the pages of Stages 1–6 keep the footer they have
      el('div', { class: 'fcols footnav' },
        fcol('Learners', [['All courses', '#courses'], [Core.BILLING_OFF && !BANK() ? 'Free test' : 'Prices', '#pricing'], ['Verify a certificate', '#verify'], [me ? 'My progress' : 'Log in', me ? '#profile' : '#signin']]),
        fcol('Products', [['Camday learning platform', '#courses'], ['Tutor Camday (AI)', me ? '#plans' : '#pricing'], ['Camday for schools', '#schools'], ['Simulations (in Vietnamese)', 'sim/']]),
        fcol('Camday', [['Home', me ? '#home' : '#welcome'], ['News & roadmap', '#news'], ['Help & contact', '#help'], ['Contact', '#contact']]),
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
    modal('Notifications', list.length ? el('ul', { class: 'notes' }, ...list.map(x => el('li', { class: x.read_at ? '' : 'unread' }, el('b', {}, x.title), x.body ? el('span', {}, x.body) : null, el('small', { class: 'muted' }, new Date(x.created_at).toLocaleString(DLOC))))) : el('p', { class: 'muted' }, 'Nothing new.'),
      [{ t: 'Close', cls: 'primary', on: async () => { await Backend.markNotificationsRead(); Core.S.notes.forEach(x => x.read_at = x.read_at || 1); const d = document.querySelector('#bellBtn .dot'); if (d) d.remove(); } }]);
  }
  // a tap beside an open menu closes it; pointerdown, because an iPhone sends no click from an empty place (IOS-MENU-01)
  document.addEventListener('pointerdown', e => document.querySelectorAll(MENUS).forEach(m => { if (!m.parentElement.contains(e.target)) shutMenu(m); }));
  const PUB_PAGE = /^(courses?\b|level$|pricing|plans|checkout|schools|help|contact|news|verify|terms|privacy|payment|refund|cookies)/;   // the pages for visitors and parents belong to no stage: .pub on the page, whoever looks at them (log in and sign up get it from gateShell)
  const calm = () => !!st && Core.levelOf(Core.STAGE) >= 7;   // Stages 7–9: the quiet look of the unit page, the lesson page and the column beside them; its styles stand under .s79
  function tocBtn(label = '☰ Course contents') { return el('button', { class: 'btn small ghost tocbtn', type: 'button', 'aria-label': 'Course contents', 'aria-expanded': 'false', 'aria-controls': 'toc', onclick: opener('toc-open') }, label); }
  // sidebar: every unit can be opened in place to show all its sections (no need to go back to the course page)
  const hrs = sec => { const m = Math.ceil(sec / 60); return m < 60 ? `${m} min` : `${Math.floor(m / 60)} h${m % 60 ? ' ' + (m % 60) + ' min' : ''}`; };
  const estH = min => `${Math.ceil(min / 60)} h`;   // estimates are always rounded up to whole hours
  function unitSecNav(n, content, state, route) {
    const here = n === Core.UNO; const ss = here ? st : Object.assign({ video: {}, items: {}, ws: [] }, JSON.parse(JSON.stringify(state || {})));
    const sn = el('div', { class: 'secnav' }), sign = (ok, pic) => (ok ? '✓' : calm() ? '' : pic);
    content.sections.forEach(s => {
      const lock = here ? Core.secLock(st, s) : Core.seqLock(content, ss, s, Core.unitId(n)), done = Core.secDone(ss, s), vd = Core.videoDone(ss, s), rl = Core.reqLeft(ss, s).length;
      const name = `${s.id} ${s.title}`, box = calm() ? el('details', { open: route.endsWith('-' + R(s.id)) }, el('summary', {}, el('span', { class: 'st' + (done ? ' ok' : lock ? ' no' : '') }, done ? '✓' : lock ? '🔒' : ''), name)) : sn;   // Stages 7–9: one line a lesson, only the lesson on the screen shows its steps
      sn.append(calm() ? box : el('div', { class: 'sh' + (lock ? ' locked' : '') }, lock ? '🔒 ' : done ? '✓ ' : '', name));
      const link = (r, label, ok) => el('a', { href: '#' + r, class: route === r ? 'on' : '' }, el('span', { class: 'st' + (ok ? ' ok' : '') }, ok ? '✓' : ''), ...[].concat(label));
      if (lock && lock.paywall) box.append(el('div', { class: 'why' }, lock.reason));
      else if (lock) box.append(el('div', { class: 'why' }, lock.reason), Core.TAP ? '' : link('ws-' + R(s.id), 'Worksheet', (ss.ws || []).includes(s.id)));
      else box.append(...[link('v-' + R(s.id), Core.isRead(s) ? 'Read' : 'Watch', vd), link('ex-' + R(s.id), 'Practice', rl === 0), (g => g ? link('gr-' + R(s.id), calm() ? el('span', {}, 'Grammar · ', en('span', {}, g.name)) : ['Grammar · ', en('span', {}, g.name)], g.qs.every(q => ((ss.items || {})[q.id] || {}).done)) : null)(gramOf(s)), s.lab ? link('lab-' + R(s.id), '🧪 Experiment', !!((ss.labs || {})[s.id] || {}).v && !!(((ss.labs || {})[s.id] || {}).v || {}).done) : null, secGameWords(s).length ? link('gm-' + R(s.id), '🎮 Word games', !!((ss.games || {})[s.id])) : null, Core.TAP ? null : link('ws-' + R(s.id), 'Worksheet', (ss.ws || []).includes(s.id))].filter(Boolean));   // no worksheets in ESL Stage 1
    });
    const passed = !!(st.results || {})[Core.unitId(n)], xp = window.CamExp && CamExp.get(Core.unitId(n));
    if (xp) sn.append(el('a', { href: here ? '#xp' : '#u-' + n, class: route === 'xp' && here ? 'on' : '', onclick: here ? null : e => { e.preventDefault(); Core.switchUnit(n).then(() => go('xp')); } }, el('span', { class: 'st' + ((ss.exp || {}).done ? ' ok' : '') }, sign((ss.exp || {}).done, '🧪')), 'Unit experiment'));
    sn.append(el('a', { href: here ? '#test' : '#u-' + n, class: route === 'test' && here ? 'on' : '', onclick: here ? null : e => { e.preventDefault(); Core.switchUnit(n).then(() => go('test')); } }, el('span', { class: 'st' + (passed ? ' ok' : '') }, sign(passed, '★')), `Unit Test ${n} · 45 min`));
    if (content.unit && content.unit.eou) sn.append(el('a', { href: here ? '#eou' : '#u-' + n, class: (route === 'eou' || route === 'eouk') && here ? 'on' : '', onclick: here ? null : e => { e.preventDefault(); Core.switchUnit(n).then(() => go('eou')); } }, el('span', { class: 'st no' }, sign(0, '🖨')), `End of Unit Test ${n} · paper`));
    if (hasMap(content)) sn.append(el('a', { href: here ? '#map' : '#u-' + n, onclick: here ? null : e => { e.preventDefault(); Core.switchUnit(n).then(() => go('map')); } }, el('span', { class: 'st no' }, sign(0, '◎')), 'Concept map'));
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
    const open = it => { inp.value = ''; out.innerHTML = ''; pane('');
      if (it.n === Core.UNO) go(it.to); else Core.switchUnit(it.n).then(() => go(it.to)).catch(() => toast('Could not open that unit.')); };
    inp.addEventListener('input', () => {
      out.innerHTML = ''; const q = norm(inp.value.trim()); if (q.length < 2) return;
      const hits = items().filter(it => norm(it.t + ' ' + it.sub).includes(q)).slice(0, 8);
      if (!hits.length) { out.append(el('p', { class: 'muted tsnone' }, 'Nothing found. Try another word.')); return; }
      hits.forEach(it => out.append(el('button', { type: 'button', class: 'tsit', role: 'option', onclick: () => open(it) }, el('span', { class: 'tsk' }, { unit: '📘', lesson: '▶', word: '🔤' }[it.k]), el('span', {}, en('b', {}, it.t), el('small', {}, it.sub)))));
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
    const uname = el('div', { class: 'tuname' }, el('small', {}, `UNIT ${u.n} OF ${Core.INDEX.units.length}`), el('b', { 'data-notr': '' }, u.t)), uover = el('a', { href: '#u-' + u.n }, 'Unit overview'),
      uchange = el('button', { type: 'button', class: 'btn small', id: 'changeUnit', onclick: () => { umenu.hidden = !umenu.hidden; } }, 'Change unit ▾');
    const ubox = el('div', { class: 'card tunit' }, ...(calm() ? [/^u-/.test(route) ? null : uname, el('div', { class: 'unitmeta' }, uover, uchange), umenu]   // the head of the unit page has said the name, the time and the progress
      : [el('div', { class: 'tuhead' }, unitIcon(u.n), uname, uchange), umenu, el('div', { class: 'unitmeta' }, uover, el('small', { class: 'muted' }, `≈ ${estH(u.est || 0)} · you ${hrs(Core.unitSeconds(u.n))}`))]));
    if (C) ubox.append(unitSecNav(u.n, C, Core.S.states[Core.unitId(u.n)], route));
    wrap.append(ubox, el('div', { class: 'card tocfoot' }, el('a', { href: '#tests' }, '📝 Tests & exams'), el('a', { href: '#pc-' + Core.STAGE }, '🏁 End-of-year exams'), [6, 9].includes(Core.levelOf(Core.STAGE)) ? el('a', { href: '#checkpoint-' + Core.STAGE }, '🏛 Checkpoint') : null, el('a', { href: '#bank' }, '🗂 Question Bank'), el('a', { href: '#words' }, '📒 My word book'), el('a', { href: '#cert' }, '🎓 Certificate')));
    return wrap;
  }
  function refreshToc() { const t = document.querySelector('.toc'); if (t && st && t.childElementCount) { t.innerHTML = ''; t.append(toc()); } }
  function goNext(nx) { go(nx.route, nx.tab ? { tab: { ...UI.tab, [nx.route]: nx.tab }, idx: { ...UI.idx, [nx.route + nx.tab]: nx.idx } } : null); }
  /* where am I / what remains / next button (shown on every learning screen) */
  // dotted page header shared by every student page (the "Home 01" look)
  /* ---------- course switcher: Science Stages 7–9 and Mathematics Stage 9 ---------- */
  const STAGE_N = { 11: 16, 12: 15, 13: 17, 14: 18, 15: 18, 16: 17, 17: 16, 18: 16, 19: 15 }, unitsOf = g => STAGE_N[g] || (g > 20 ? 9 : g <= 6 ? 6 : 14);   // tests/stats.test.mjs compares them with the courses
  const stagePct = g => Math.round(Object.keys((st && st.results) || {}).filter(k => k.startsWith(`stage${g}-unit`)).length / unitsOf(g) * 100);
  const stageShort = g => (g >= 10 ? `Stage ${Core.stageNo(g)}` : `Stage ${g}`);
  function stageSoon(g) {
    const m = $main();
    pageHero(`Cambridge ${Core.stageLabel(g)}`, 'This course is being reviewed by the Camday teaching team and is not open yet.');
    m.append(crumbs(`Cambridge ${Core.stageName(g)}`), lockCard('stageSoon', `🔒 Cambridge ${Core.stageLabel(g)} – coming soon`,
      el('p', {}, 'Lessons, practice, Unit Tests and Checkpoint papers for this course open here once the review is finished. Your Science courses stay open as usual.'),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn primary small', href: `#stage-${Core.STAGE}` }, `Back to Cambridge ${Core.stageLabel()}`, el('span', { class: 'arr' }, ' →')))));
  }
  async function pickStage(g, btn) {
    const r = location.hash.slice(1);
    if (g === Core.STAGE) { if (!/^stage-\d+$/.test(r)) go('stage-' + g); return; }
    if (Core.stageLocked(g)) { if (btn) { btn.classList.remove('shake'); void btn.offsetWidth; btn.classList.add('shake'); } toast(`Cambridge ${Core.stageLabel(g)} is coming soon.`); return; }
    if (!Core.enrolled(g)) { if (Core.mayTry(g)) return tryCourse(g); go('stage-' + g); return; }   // a subject to try opens at once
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
    const label = n => `Stage ${n}${n === 6 || n === 9 ? '*' : ''}`;
    const side = el('div', { class: 'stm-side', role: 'tablist', 'aria-label': 'Stage' }), pills = el('div', { class: 'stm-pills' }), head = el('div', { class: 'stm-head' });
    const pill = (n, [off, name, cls, svg]) => { const g = off + n;
      if (!Core.STAGES.includes(g)) return el('span', { class: 'stm-it stm-pill soon ' + cls, 'aria-disabled': 'true' }, el('i', { html: svg }), el('span', {}, el('b', {}, name), el('small', {}, 'Coming soon')));
      const lk = g !== Core.STAGE && Core.stageLocked(g), cur = st && g === Core.STAGE, mine = st && !isGuest() && Core.enrolled(g);
      return el('a', { class: 'stm-it stm-pill ' + cls + (cur ? ' on' : '') + (lk ? ' soon' : ''), href: '#stage-' + g, role: 'menuitem', 'data-stage': g,
        onclick: ev => { panel.hidden = true; if (mine && !lk) { ev.preventDefault(); pickStage(g); } } },
        el('i', { html: svg }), el('span', {}, el('b', {}, name), el('small', {}, lk ? 'Coming soon' : cur ? 'Studying now' : mine ? 'In your plan' : label(n)))); };
    const draw = () => {
      side.querySelectorAll('.stm-tab').forEach(b => { const on = Number(b.dataset.n) === sel; b.classList.toggle('on', on); b.setAttribute('aria-selected', String(on)); });
      head.textContent = ''; head.append(el('span', { class: 'hl' }, sel <= 6 ? 'Cambridge Primary' : 'Cambridge Lower Secondary'), el('b', {}, label(sel)));
      pills.textContent = ''; pills.append(...SUB.map(s => pill(sel, s))); };
    const tab = n => el('button', { type: 'button', class: 'stm-tab', role: 'tab', 'data-n': n, onclick: () => { sel = n; draw(); }, onmouseenter: () => { if (window.matchMedia('(hover:hover) and (min-width:901px)').matches) { sel = n; draw(); } } }, label(n), el('span', { 'aria-hidden': 'true' }, '›'));
    side.append(el('span', { class: 'stm-h' }, 'Primary'), ...[1, 2, 3, 4, 5, 6].map(tab), el('span', { class: 'stm-h' }, 'Lower Secondary'), ...[7, 8, 9].map(tab), el('small', { class: 'stm-note muted' }, '* Checkpoint year'));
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
        title: lk ? 'Coming soon' : mine ? 'You are studying this course' : en ? 'Switch to this course' : Core.orgStudent() ? 'Ask your school' : 'Enrol to open', 'aria-label': `${SUBJ[subj][1]} ${stageShort(g)}`,
        onclick: () => pickStage(g, b) },
        el('span', { class: 'swn', 'aria-hidden': 'true' }, SUBJ[subj][0]), el('span', { class: 'swt' }, el('b', {}, SUBJ[subj][1]), el('small', {}, lk ? 'Coming soon' : !mine && !en ? (Core.mayTry(g) ? `Units ${FREE_TWO} free` : Core.orgStudent() ? 'Ask your school' : 'Enrol to open') : mine && !calm() ? 'Studying now' : `${p}% done`)),
        lk ? el('span', { class: 'swtag' }, '🔒') : en ? el('span', { class: 'swp', style: `--p:${p}`, 'data-p': p + '%', 'aria-hidden': 'true' }) : Core.orgStudent() ? null : el('span', { class: 'swtag' }, 'Enrol'));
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
  /* ---------- the head of every page of a learner: the guide of the course at home in its world (Stages 7–9: on squared paper), the title, one line, the numbers, the main step ---------- */
  const rgbOf = c => c.replace(/#(..)(..)(..)/, (m, r, g, b) => `rgb(${parseInt(r, 16)},${parseInt(g, 16)},${parseInt(b, 16)})`);   // el() maps the hex colours of the site; a world keeps its own
  // the guide of the course that is open (a visitor meets the one of Stage 4), at home in its world or, in Stages 7–9, on squared paper
  const hostPic = (cls, who) => { const k = who ? 7 : st ? Core.STAGE : 4, W = Islands.world(k); return el('span', { class: cls + (W ? '' : ' sq'), 'aria-hidden': 'true', html: Islands.scene(k, W ? '' : who ? Art.svg(who, 96, '') : castOf(Core.levelOf(k))[k >= 20 ? 2 : k >= 10 ? 1 : 0]) }); };
  function band({ id, small, title, sub, mid = [], act, more, who }) {   // who: a page that belongs to no stage has a character of its own, on squared paper
    const W = !who && Islands.world(st ? Core.STAGE : 4), T = W && Islands.theme(W);
    return el('section', { class: 'band' + (!T ? ' sq' : T.pat === 'stars' ? ' night' : ''), id: id || null, style: T ? `--sea:${rgbOf(T.bg)}` : null }, hostPic('bd-pic', who),
      el('div', { class: 'bd-txt' }, small ? el('small', {}, small) : null, el('h1', {}, title), sub ? el('p', {}, sub) : null),
      mid.length ? el('div', { class: 'bd-mid' }, ...mid) : null, act ? el('div', { class: 'bd-act' }, act) : null, more ? el('div', { class: 'bd-more' }, more) : null);
  }
  const lockCard = (id, title, ...kids) => el('section', { class: 'card lockcard', id }, hostPic('lk-pic'), el('div', {}, el('h2', {}, title), ...kids));   // a closed door: the guide says what opens it
  const nums = list => el('div', { class: 'bd-nums' }, ...list.filter(Boolean));
  function pageHero(title, sub, side, who) { document.getElementById('wrap').classList.add('landing'); $main().prepend(band({ title, sub, who, mid: side ? [nums([].concat(side))] : [] })); }
  // a part that most visits do not need: one line until it is opened
  // the same for a card that has a heading of its own: closed on a phone, open on a wide screen
  const foldCard = (card, icon) => { const h = card && card.querySelector('h2'); return h ? el('details', { class: 'card fold', open: innerWidth > 900 ? '' : null }, el('summary', {}, icon ? el('span', { class: 'fd-i', 'aria-hidden': 'true' }, icon) : null, el('b', {}, ...[...h.childNodes].map(n => n.cloneNode(true)))), card) : card || ''; };
  const fold = (title, note, ...kids) => el('details', { class: 'card fold' }, el('summary', {}, el('b', {}, title), note ? el('small', {}, note) : null), ...kids);
  const statCard = (icon, big, small, href) => el(href ? 'a' : 'div', { class: 'dstat', href: href || null }, el('span', { class: 'ds-i', 'aria-hidden': 'true' }, icon), el('span', {}, el('b', {}, big), ' ', el('small', {}, small)));
  function bar(where) {
    const left = []; let vids = 0, reqs = 0;
    C.sections.forEach(s => { if (!Core.videoDone(st, s)) vids++; reqs += Core.reqLeft(st, s).length; });
    if (vids) left.push(`${vids} ${C.sections[0] && C.sections[0].lesson ? 'lesson' : 'video'}${vids > 1 ? 's' : ''}`); if (reqs) left.push(`${reqs} ${REQW()} question${reqs > 1 ? 's' : ''}`); if (!Core.passed(st)) left.push('Unit Test');
    const nx = Core.nextActivity(st);
    return el('div', { class: 'where' }, el('div', {}, el('small', {}, 'You are here'), el('b', {}, where)),
      el('div', { class: 'wh-left' }, el('small', {}, `Still to do in Unit ${Core.UNO}`), el('b', {}, left.length ? left.join(' · ') : 'All done 🎉')),
      el('button', { class: 'btn gold small', type: 'button', id: 'nextBtn', onclick: () => goNext(nx) }, 'Next: ', nx.label));
  }
  // what is still to do before a door opens: one line a lesson, not one a question (LOCK-LONG-01: 32 questions were ten phone screens)
  function lockScreen(title, reason, items) {
    const rows = []; items.forEach(m => { const [, k, sec] = /^(v|ex)-(.+)$/.exec(m.route) || [], r = sec && rows.find(x => x.sec === sec); if (r) { r.all++; r.n += m.idx != null; } else rows.push({ m, sec, all: 1, film: k === 'v', n: +(m.idx != null) }); });
    return lockCard(null, '🔒 ' + title, el('p', {}, reason),
      el('ul', { class: 'misslist' }, ...rows.map(({ m, sec, all, film, n }) => { const buy = ['plans', 'signup'].includes(m.route), s = all > 1 && Core.sec(sec.replace('-', '.'));   // a plan is not a task to do
        return el('li', { class: s ? 'sec' : null }, s ? el('span', {}, el('b', { 'data-notr': '' }, `${s.id} ${s.title}`), el('small', {}, [film && (s.lesson ? 'Lesson' : 'Video'), n && `${n} ${REQW()} question${n > 1 ? 's' : ''}`].filter(Boolean).join(' · '))) : el('span', {}, buy ? 'You need ' : 'You still need to do ', el('b', {}, m.what)),
          el('button', { class: 'btn small primary', type: 'button', onclick: () => goNext(m) }, !buy ? 'Go there' : m.route === 'plans' ? 'See the plans' : 'Sign up free', el('span', { class: 'arr' }, ' →'))); })));
  }
  function subbar(cls, ...kids) { const s = document.getElementById('sub'); s.className = 'subbar ' + (cls || ''); s.append(el('div', { class: 'subbar-in' }, ...kids)); }
  const roomBar = (title, ...more) => subbar('', el('a', { class: 'back', href: '#u-' + Core.UNO, title: C.unit.title, 'data-notr': '' }, '←', el('span', { 'data-tr': '' }, `Unit ${Core.UNO}`)), el('span', { class: 'ttl' }, title), ...more);
  const secPct = s => { const n = s.req.length || 1; return ((Core.videoDone(st, s) ? 1 : 0) * 0.3 + (n - Math.min(n, Core.reqLeft(st, s).length)) / n * 0.7) * 100; };   // Core has 8–15 questions by stage
  const unitPct = () => { const p = C.sections.reduce((a, s) => a + secPct(s), 0) / C.sections.length; return Math.round(Core.passed(st) ? 100 : p * 0.9); };
  // Practice counts on every screen: PracticeLevels.progress (required = Core, the completion and unlock rule; the rest optional)
  const hasMap = pack => ((pack && pack.cmap && pack.cmap.nodes) || []).length > 1;   // the units of Stages 1–2 in Maths and Science have one box, the title: nothing to connect (MAP-ONE-01)
  const nOf = (done, all) => all ? `${done}/${all}` : '—';   // a free account has no Practice and Extension questions: no "0/0" (ZERO-OF-ZERO-01)
  const lp = s => PracticeLevels.progress(s, st.items), FOUR = () => PracticeLevels.applies(Core.STAGE), REQW = () => FOUR() ? 'required' : 'Core';
  const objT = o => ((C.objectives || {})[o] || {}).t || o;   // an objective in words: O1 … are codes for authors
  const objSecure = o => { const qs = C.sections.flatMap(s => s.req).filter(q => q.obj === o); return qs.length && qs.every(q => (st.items[q.id] || {}).ok); };

  /* ---------- home (dashboard) ---------- */
  function viewHome() {
    const m = $main();
    if (!st && Core.S.me && Core.S.org) { location.replace('#school'); return; }
    if (!st) { if (Core.S.me) { m.append(narrow(el('h1', {}, 'Welcome'), el('p', {}, 'This account has no learner profile.'), ['marker', 'admin'].includes(Core.S.me.profile.role) ? el('a', { class: 'btn primary', href: '#staff' }, 'Open Staff') : el('a', { class: 'btn', href: '#help' }, 'Contact us'))); return; } Home.view(); return; }
    document.getElementById('wrap').classList.add('landing');
    if (!isGuest()) { applyFreeze(); Family.quizKept(); }   // before the streak and the units of the quiz are shown anywhere on the page
    Backend.announcements().then(list => { const mm = $main(); if (!mm) return; (list || []).filter(x => x.audience === 'all' || Number(x.audience) === Core.STAGE).slice(0, 3).reverse()
      .forEach(x => mm.prepend(el('div', { class: 'banner ' + (x.level === 'warn' ? 'adv' : 'info') + ' announce', role: 'status' }, el('b', {}, x.title + (x.body ? ' ' : '')), x.body || ''))); }).catch(() => { });
    // a bank transfer reported and not yet confirmed: tell the family it is being checked
    // and once it is confirmed, open the courses on this screen without signing in again (checked again every minute while waiting)
    const payCheck = () => { if (isGuest() || !st) return; const me = st.id; Backend.reports().then(async rs => { const mine = (rs || []).filter(x => x.kind === 'billing' && /^VietQR: /.test(x.message || '') && (x.learner_id || x.learnerId) === me);
      const keys = x => ((String(x.message).match(/^VietQR: CAMDAY \w+((?: \d{1,2})+)/) || [])[1] || '').trim().split(' ').map(Number).filter(Boolean);
      if (mine.some(x => x.status === 'fixed' && keys(x).some(g => !Core.enrolled(g)))) { await Core.refreshEnrolments(); toast(T2('Khoá học đã được mở!', 'Your course is open.')); confetti(); return; }
      const r = mine.find(x => x.status === 'open' && keys(x).some(g => !Core.enrolled(g))), mm = $main();   // a report whose courses SePay already opened is not waiting
      if (!r || !mm || location.hash !== '#home') return;
      const age = Date.now() - Date.parse(r.created_at), sup = (window.ATOMIC_CONFIG || {}).supportEmail || 'support@camday.academy';
      if (age > 7 * 864e5) return;   // an old report with no money: say nothing any more
      if (!mm.querySelector('#payWait')) mm.prepend(age < 30 * 60e3
        ? el('div', { class: 'banner info', id: 'payWait', role: 'status' }, el('b', {}, T2('Đang kiểm tra chuyển khoản. ', 'We are checking your bank transfer. ')), T2('Bạn đã báo chuyển khoản lúc ', 'You told us about it at '), new Date(r.created_at).toLocaleString(LOC), T2('. Khoá học sẽ tự mở khi tiền về (thường 1–2 phút).', '. The course opens by itself when the money arrives (usually 1–2 minutes).'))
        : el('div', { class: 'banner adv', id: 'payWait', 'data-missing': '', role: 'status' }, el('b', {}, T2('Camday chưa nhận được thanh toán của bạn. ', 'Camday has not received your payment yet. ')), T2('Bạn đã báo chuyển khoản lúc ', 'You told us about a transfer at '), new Date(r.created_at).toLocaleString(LOC),
            T2(', nhưng tiền chưa về. Nếu chưa chuyển, hãy thanh toán lại; nếu đã chuyển, gửi ảnh biên lai cho ', ', but the money is not here. If you have not paid, please pay again; if you have, send a photo of the receipt to '),
            el('a', { href: `mailto:${sup}` }, sup), '. ', el('a', { class: 'btn small primary', href: '#plans' }, T2('Thanh toán lại', 'Pay again'))));
      setTimeout(() => { if (document.getElementById('payWait')) payCheck(); }, 60000); }).catch(() => { }); };
    payCheck();
    // a plan about to end, or ended: say so on the home page (plans do not renew by themselves)
    const planEnd = (() => { if (isGuest()) return; const now = Date.now(), en = Core.S.enrolments || [];
      const soon = en.filter(e => TestRules.running(e) && e.expires_at && Date.parse(e.expires_at) - now < 14 * 864e5).sort((a, b) => Date.parse(a.expires_at) - Date.parse(b.expires_at))[0];
      const ended = Core.expiredCourses().length;
      if (!(soon || ended) || Core.orgStudent()) return;   // a school renews for its students
      return el('div', { class: 'banner info', id: 'planEnd', role: 'status' }, el('b', {}, soon ? T2('Gói học kết thúc ngày ', 'Your plan ends on ') + new Date(soon.expires_at).toLocaleDateString(LOC) + '. ' : T2('Gói học đã kết thúc. ', 'Your plan has ended. ')),
        soon ? T2('Gói không tự gia hạn. Tiến độ được giữ nguyên và bạn chọn gói mới sau ngày đó. ', 'It does not renew by itself; your progress is kept, and you can choose a new plan then. ') : T2('Tiến độ của bạn được giữ nguyên. ', 'Your progress is kept. '), el('a', { href: '#plans' }, T2('Xem các gói', 'See the plans'))); })();
    const started = Core.begun(st);
    const nx = Core.nextActivity(st);
    const target = (() => {   // where the main button goes: to the place that was left unfinished, else to the next step
      const l = st.last;
      if (l && l.route) {
        const s = l.route.startsWith('v-') || l.route.startsWith('ex-') ? Core.sec(secFromRoute(l.route)) : null;
        const unfinished = s ? (l.route.startsWith('v-') ? !Core.videoDone(st, s) : Core.reqLeft(st, s).length > 0) : (l.route === 'test' && Core.testState(st).state === 'ready') || (l.route === 'remedial' && Core.testState(st).state === 'remediate');
        if (unfinished && !(s && Core.secLock(st, s))) return { label: l.route === nx.route ? nx.label : l.route === 'test' ? `Take Unit Test ${Core.UNO}` : 'Do your review questions', route: l.route, tab: l.tab, idx: l.idx };
      }
      return nx;
    })(), resume = () => goNext(target);
    // the topic in progress: first section not finished (or the last one)
    const cur = (isGuest() && Core.sec(Core.guestSec())) || C.sections.find(s => !Core.secDone(st, s) && !Core.secLock(st, s)) || C.sections.find(s => !Core.secDone(st, s)) || C.sections[C.sections.length - 1];
    const vs = Core.vstate(st, cur.id), curLock = Core.secLock(st, cur), togo = C.sections.filter(s => !Core.secDone(st, s)).length, after = togo ? '' : nx.label, ts = Core.testState(st), U = Core.UNO;   // after: every lesson is done, the card names what comes next (the unit experiment, the test, …)
    const hr = new Date().getHours(), greet = hr < 12 ? 'Good morning' : hr < 18 ? 'Good afternoon' : 'Good evening', W = window.Islands && Islands.world(Core.STAGE), T = W ? Islands.theme(W) : null, sea = rgbOf(T ? T.bg : '#EAF0FF');
    const status = s => Core.secLock(st, s) ? ['todo', 'Locked'] : Core.secDone(st, s) ? ['done', 'Completed'] : (Core.videoDone(st, s) || Core.reqDone(st, s) > 0 || Object.keys(Core.vstate(st, s.id).stops).length) ? ['cur', 'In progress'] : ['todo', 'Not started'];
    const frame = document.getElementById('wrap').style; frame.setProperty('--sea', sea); frame.setProperty('--tint', T ? sea.replace('rgb(', 'rgba(').replace(')', T.pat === 'stars' ? ',.16)' : ',.34)') : 'rgba(150,178,240,.26)');
    /* the head: who, what now, and the way through the unit */
    const line = isGuest() ? 'Watch a lesson, then try its questions. No account needed.' : ts.state === 'passed' ? `Unit ${U} is finished. Well done!` : after ? `Every lesson of Unit ${U} is done.` : togo === 1 ? `One more lesson before Unit Test ${U}.` : `${togo} more lessons before Unit Test ${U}.`;
    const left = Core.reqLeft(st, cur).length, steps = [[Core.videoDone(st, cur), Core.isRead(cur) ? 'Read the lesson' : 'Watch the lesson'], [!left, left && left < cur.req.length ? (left === 1 ? `1 ${REQW()} question to go` : `${left} ${REQW()} questions to go`) : `${cur.req.length} ${REQW()} questions`]];
    // each lesson has a picture: its island, or for Stages 7–9 one of its own questions (the films begin with words). Its place in the course gives it its island
    const before = Core.INDEX.units.filter(u => u.n < U).reduce((a, u) => a + (u.sections || []).length, 0), R0 = (st.results || {})[Core.UNIT] || {}, isle = C.sections.map((s, i) => ({ id: s.id, title: s.title, unit: U, idx: before + i, vocab: s.vocab || [] }));
    const cover = s => { const fs = [...s.req, ...(s.prac || []), ...(s.adv || [])].map(q => q.fig).filter(f => f && f.kind && f.kind !== 'vfig'), f = fs.find(f => f.kind === 'scene') || fs[0]; try { return f ? AtomicFig.get(f.kind, f).svg : ''; } catch (e) { return ''; } };
    const quiet = calm(), to = started ? target.route : 'v-' + R(cur.id), exam = quiet && after && nx.route === 'test', goes = !quiet || after && !exam ? '' : stepName({ ...target, route: to });   // Stages 7–9: the one yellow button names its step
    const pics = C.sections.map((s, i) => W ? Islands.thumb(W, isle[i]) : cover(s)), pic = after ? Art.svg(ts.state === 'passed' ? 'trophy' : 'ticket', 120) : pics[C.sections.indexOf(cur)];
    const next = el('section', { class: 'dcont', 'aria-label': 'Continue learning', onclick: e => { if (e.target.closest('a,button')) return; resume(); } },
      dpic('dthumb', pic || (cur.lv ? `<img src="${cur.lv.poster}" alt="">` : '')),
      el('div', { class: 'dcont-txt' }, el('small', {}, after ? `Unit ${U}` : started ? 'Carry on with' : 'Start with'), el('h2', {}, exam ? `Unit Test ${U}` : after ? after : [el('b', {}, cur.id), ' ', en('span', {}, cur.title)]),
        exam ? el('p', {}, `${TestRules.UNIT_MINUTES} minutes · pass above 70%`) : after ? null : el('ol', { class: 'dsteps' }, ...steps.map(([d, t]) => el('li', { class: d ? 'ok' : null }, t))), curLock && nx.route !== 'test' ? el('p', { class: 'dc-lock' }, '🔒 ' + curLock.reason) : null),
      el('div', { class: 'dcont-act' }, el('button', { class: 'btn gold', type: 'button', id: 'resumeBtn', onclick: started ? resume : () => go('v-' + R(cur.id)) }, quiet ? null : svgI(I.play, 16, '#222', 2.6), started ? (vs.pos > 1 && !cur.lesson && !Core.videoDone(st, cur) && (!quiet || to === 'v-' + R(cur.id)) ? `Resume at ${fmt(vs.pos)}` : goes || 'Continue learning') : goes || 'Start learning'),
        quiet && to === 'ex-' + R(cur.id) ? null : el('a', { class: 'btn', href: '#ex-' + R(cur.id) }, `Practice ${cur.id}`)));
    const stops = C.sections.map((s, i) => { const lk = Core.secLock(st, s), dn = Core.secDone(st, s); return { id: s.id, name: s.title, say: `${s.id} ${s.title}: ${TR(status(s)[1])}`, pic: pics[i], img: (s.lv || {}).poster, state: lk ? 'shut' : dn ? 'done' : s === cur ? 'here' : 'open',
      href: '#' + (lk ? 'u-' + U : (Core.videoDone(st, s) ? 'ex-' : 'v-') + R(s.id)), L: isle[i] }; })
      .concat({ test: true, name: TR(`Unit Test ${U}`), sub: ts.state === 'passed' ? Math.round(R0.pct || 100) + '%' : TR(`${TestRules.UNIT_MINUTES} minutes`), say: TR(`Unit Test ${U}`), href: isGuest() ? '#signup' : ts.state === 'passed' ? '#result' : '#tests', state: ts.state === 'passed' ? 'done' : after ? 'here' : ts.state === 'guest' || ts.state === 'paywall' ? 'shut' : 'open' });
    const way = en('div', { class: 'dh-way' }), lv = Core.levelOf(Core.STAGE), draw = () => { const w = way.clientWidth; if (!w || w === draw.w) return; draw.w = w; way.innerHTML = Islands.trail(Core.STAGE, stops, { W: w, cast: W ? '' : castOf(lv)[Core.STAGE >= 20 ? 2 : Core.STAGE >= 10 ? 1 : 0], ticket: Art.svg('ticket', 96) }); hero.classList.toggle('tall', way.offsetHeight > 270); };
    const hero = el('section', { class: 'dhero' + (!T ? ' sq' : T.pat === 'stars' ? ' night' : ''), id: 'homeBand' }); if (T) hero.innerHTML = Islands.sea(Core.STAGE, 1240, 380); m.append(hero);
    hero.append(el('div', { class: 'dh-l' }, el('small', {}, isGuest() ? 'Learning as a guest' : new Date().toLocaleDateString(DLOC, { weekday: 'long', day: 'numeric', month: 'long' })), el('h1', {}, isGuest() ? 'Welcome to Camday' : `${greet}, ${st.alias}`), el('p', {}, line), next),
      el('div', { class: 'dh-r' }, el('div', { class: 'dh-h' }, el('h2', {}, `Unit ${U} · ${C.unit.title}`), el('a', { href: '#stage-' + Core.STAGE }, 'View all units')), way));
    if (window.ResizeObserver) new ResizeObserver(draw).observe(way); draw();
    /* what the learner has to know today */
    if (planEnd) m.append(planEnd);
    if (UI.arrived) { m.append(el('div', { class: 'banner info', id: 'arrivedBanner', role: 'status' }, el('b', {}, `🎉 Congratulations – you have reached the Stage ${UI.arrived} islands! `), 'Your journey starts here. Follow your learning path one step at a time.')); UI.arrived = null; }
    if (isGuest()) m.append(el('div', { class: 'banner info', id: 'guestBanner' }, el('b', {}, 'You are learning as a guest. '), `Unit ${GUEST_UNIT} of every course is open, and your progress is kept on this device only. Sign up free to save it and open Units ${FREE_TWO}.`, el('a', { class: 'btn small gold', href: '#signup' }, 'Sign up free')));
    else if (Core.freeMode()) m.append(Core.expiredCourses().length ? el('div', { class: 'banner info', id: 'freeBanner' }, el('b', {}, 'Your course has expired. '), `The plan has ended, or nobody studied for a year. Renew it to carry on: your progress is kept, and Units ${FREE_TWO} stay open.`, payAll('btn small gold')) : tryNow('freeBanner'));
    if (Backend.mode === 'demo' && !isGuest()) m.append(el('div', { class: 'banner ' + (quiet ? 'info' : 'adv'), id: 'testerNote' }, el('b', {}, 'Trying the preview? '), 'Use the tester tools on the Progress page to unlock sections instantly.', el('a', { class: 'btn small', href: '#profile' }, 'Open tester tools')));
    const phone = innerWidth < 641, plain = document.body.classList.contains('plain'), more = el('div', { class: 'dmore' }), row = (...kids) => el('div', { class: 'drow3' + (kids[0] && kids[0].className === 'dcol' ? ' wide' : '') }, ...kids.filter(Boolean));
    /* the week: minutes of each day, the streak, the friends */
    const wk = Core.week(st), sk = Core.streak(st), most = Math.max(600, ...wk.map(d => d.s)), all = wk.reduce((a, d) => a + d.s, 0);
    const week = el('section', { class: 'card dbx', id: 'weekCard' }, dhead('🔥', 'This week', all >= 60 ? el('span', { class: 'tcount' }, hrs(all)) : null),
      el('div', { class: 'wk-top' }, el('b', {}, String(sk)), el('span', {}, sk === 1 ? 'day in a row' : 'days in a row')),
      el('div', { class: 'dweek', id: 'weekStrip' }, ...wk.map(d => { const min = Math.round(d.s / 60), sign = min ? String(min) : !quiet ? '' : d.frozen ? '❄' : d.met ? '✓' : '', day = LANG === 'en' ? d.label : new Date(d.d + 'T12:00').toLocaleDateString(LANG, { weekday: 'narrow' });
        return el('div', { class: (d.met ? 'met' : '') + (d.frozen ? ' frozen' : '') + (d.today ? ' today' : ''), title: d.frozen ? 'Covered by a streak freeze' : min ? hrs(d.s) : null }, el('span', { class: 'wk-m' }, sign ? el('i', {}, sign) : null, el('span', { style: `height:${d.met ? Math.max(8, Math.round(d.s / most * 100)) : 0}%` })), el('small', {}, d.frozen && !quiet ? '❄' : day)); })),
      el('small', { class: 'muted' }, all >= 60 ? 'Minutes of study each day. ' : '', sk ? 'Learn something every day to keep the streak.' : 'Learn something today to start a streak.'), isGuest() ? null : freezeRow());
    /* the Unit Test: a ticket that says what is still missing */
    const reqAll = C.sections.reduce((a, s) => a + s.req.length, 0), reqN = C.sections.reduce((a, s) => a + Core.reqDone(st, s), 0), seen = C.sections.filter(s => Core.videoDone(st, s)).length, nS = C.sections.length, rp = Math.round(C.sections.reduce((a, s) => a + secPct(s), 0) / nS);
    const test = el('section', { class: 'dtest' + (nx.route === 'test' ? ' cur' : '') }, el('div', { class: 'dtest-h' }, dpic('dt-i', Art.svg('ticket', 44)), el('div', {}, el('h2', {}, `Unit Test ${U}`), el('small', {}, `${TestRules.UNIT_MINUTES} minutes · pass above 70%`))),
      el('div', { class: 'dt-mid' }, dring(ts.state === 'passed' ? Math.round(R0.pct || 100) : rp, ts.state === 'passed' ? 'score' : 'ready'),
        ts.state === 'passed' ? el('p', {}, LEADERBOARD ? 'Passed — well done! Your first-pass score counts towards the leaderboard.' : 'Passed — well done!')
          : el('ul', {}, el('li', { class: seen === nS ? 'ok' : null }, `Lessons: ${seen} of ${nS}`), el('li', { class: reqN === reqAll ? 'ok' : null }, `${FOUR() ? 'Required' : 'Core'} questions: ${reqN} of ${reqAll}`),
            el('li', { class: 'say' }, ts.state === 'guest' && Core.freeUnit(U) ? 'This Unit Test opens with a free account.' : ts.state === 'guest' || ts.state === 'paywall' ? 'Unit Tests open with a plan.' : testWait(ts) || (ts.state === 'ready' || Core.unitOpen(Core.UNIT) ? 'The exam room is open.' : 'Finish these two and the exam room opens.')))),
      el('a', { class: quiet && nx.route !== 'test' ? 'btn' : 'btn gold', href: isGuest() ? '#signup' : ts.state === 'passed' ? '#result' : '#tests', id: 'dashTest' }, isGuest() ? 'Sign up to take the test' : ts.state === 'passed' ? 'See my result' : ts.state === 'ready' ? 'Start the test' : 'Preview the test', el('span', { class: 'arr' }, ' →')));
    /* the lessons of the unit: one bar each, and in words what is left */
    const todo = s => { const n = Core.reqLeft(st, s).length, p = lp(s), v = Core.vstate(st, s.id), np = Object.values(v.stops).filter(x => x.done).length, out = [];
      if (!Core.videoDone(st, s)) out.push(np && s.stops.length ? `Lesson: ${np} of ${s.stops.length} questions` : Core.isRead(s) ? 'Read the lesson' : 'Watch the lesson');
      if (n) out.push(n === 1 ? '1 question to go' : `${n} questions to go`);
      return out.length ? out : p.done < p.total ? [`Extra practice: ${p.done} of ${p.total}`] : ['Everything done']; };
    const lessons = el('section', { class: 'card dbx dtable' }, dhead('📘', `Lessons of Unit ${U}`, el('a', { href: '#u-' + U, class: 'ul' }, `Open Unit ${U}`)),
      el('div', { class: 'drows' }, ...C.sections.map(s => { const [c, t] = status(s), p = Math.round(secPct(s));
        return el('a', { class: 'drow ' + c, href: Core.secLock(st, s) ? '#u-' + U : (Core.videoDone(st, s) ? '#ex-' : '#v-') + R(s.id) }, el('b', { class: 'dr-n' }, s.id, quiet && (c === 'done' || t === 'Locked') ? el('i', { 'aria-hidden': 'true' }, c === 'done' ? '✓' : '🔒') : null), el('span', { class: 'dr-t' }, en('b', {}, s.title), el('small', {}, ...todo(s).flatMap((x, i) => [i ? ' · ' : '', x]))),
          el('span', { class: 'dr-p' }, el('span', { class: 'pbar', 'aria-hidden': 'true' }, el('i', { style: `width:${p}%` })), el('small', {}, p + '%')), el('span', { class: 'status ' + c + (quiet ? ' sr-only' : '') }, t)); })));
    /* the whole course: a passport with a stamp for each unit passed */
    const US = Core.INDEX.units.filter(u => u.ready), res = u => (st.results || {})[u.id || Core.unitId(u.n)], got = US.filter(res).length, shut = u => isGuest() ? !openUnit(u.n) : Core.freeMode() && !Core.canOpen(`${u.n}.1`);
    const pass = el('section', { class: 'card dbx dpass', id: 'passCard' }, dhead('🧭', Core.stageLabel(), el('span', { class: 'tcount' }, `${got} of ${US.length} units passed`)),
      el('ol', { class: 'stamps', style: `--c:${Math.ceil(US.length / Math.ceil(US.length / (quiet ? 7 : 9)))}` }, ...US.map(u => { const r = res(u), here = u.n === U, x = (Core.S.states || {})[u.id || Core.unitId(u.n)], go1 = !r && !here && x && Object.keys(x.items || {}).length, lk = !r && shut(u);
        return el('li', { class: r ? 'won' : here ? 'here' : lk ? 'shut' : '' }, el('a', { href: '#u-' + u.n }, el('span', { class: 'st-i' }, unitIcon(u.n), lk ? el('i', { 'aria-hidden': 'true' }, '🔒') : null), r ? el('strong', {}, `${quiet ? '✓ ' : ''}${Math.round(r.pct)}%`) : null, el('b', {}, `Unit ${u.n}`), en('small', { title: u.t }, u.t), el('em', { class: quiet ? 'sr-only' : null }, r ? 'Passed' : here ? 'You are here' : lk ? opensWith(u.n) : go1 ? 'In progress' : 'Not started'))); })));
    /* level, badges, right first time */
    const li = Core.levelInfo(), best = bestStreak(st.days), goal = [7, 30, 100].find(n => best < n) || 100, ans = Object.entries(statesNow()).filter(([k]) => k.startsWith(`stage${Core.STAGE}-`)).flatMap(([, x]) => Object.values((x && x.items) || {})).filter(r => r && r.done), first = ans.filter(r => r.ok && (r.tries || 1) === 1).length;
    const mini = (pic, title, sub, pct) => el('div', { class: 'lb-row' }, dpic('lb-i', pic), el('span', {}, el('b', {}, title), el('span', { class: 'pbar', 'aria-hidden': 'true' }, el('i', { style: `width:${pct}%` })), el('small', {}, sub)));
    const level = el('section', { class: 'card dbx', id: 'badgeCard' }, dhead('⭐', plain ? 'My results' : 'Level and badges', el('a', { class: 'ul', href: '#profile' }, 'My progress')),
      plain ? null : el('div', { class: 'lb-now' }, el('span', { class: 'lvx-badge big', 'aria-hidden': 'true' }, el('i', {}, String(li.level))), el('span', {}, el('b', {}, `Level ${li.level}`), el('span', { class: 'pbar', 'aria-hidden': 'true' }, el('i', { style: `width:${li.pct}%` })), el('small', {}, `${li.to - li.xp} XP to level ${li.level + 1}`))),
      ans.length ? mini(Art.svg('target', 40), `Right first time: ${Math.round(first / ans.length * 100)}%`, `${first} of ${ans.length} questions`, Math.round(first / ans.length * 100)) : null,
      plain ? null : mini(Art.svg('fire', 40), `${goal}-day streak`, best >= goal ? `Best streak: ${best} days` : goal - best === 1 ? '1 day to go' : `${goal - best} days to go`, Math.min(100, Math.round(best / goal * 100))),
      mini(W && !plain ? Islands.journeyBadge(W, got === US.length) : Art.svg('certificate', 40), W && !plain ? 'Stage badge' : 'Certificate', `${got} of ${US.length} Unit Tests passed`, Math.round(got / US.length * 100)));
    /* what to practise again */
    const wl = wrongList();
    const objs = Object.entries(C.objectives).map(([k, o]) => { const qs = C.sections.flatMap(s => PracticeLevels.practiceList(s).map(x => x.q)).filter(q => q.obj === k); const tried = qs.filter(q => (st.items[q.id] || {}).done); const first = tried.filter(q => st.items[q.id].ok && (st.items[q.id].tries || 1) === 1).length;
      return { k, t: o.t, n: tried.length, pct: tried.length ? Math.round(first / tried.length * 100) : null }; }).filter(o => o.n >= 2 && o.pct < 80).sort((a, b) => a.pct - b.pct).slice(0, 3);
    const revise = el('section', { class: 'card dbx' }, dhead('🎯', 'Worth revising'),
      ...(objs.length ? objs.map(o => el('div', { class: 'wrev' }, el('span', { class: 'wt' }, en('span', {}, o.t), el('b', {}, o.pct + '%')), el('div', { class: 'pbar warn' }, el('i', { style: `width:${o.pct}%` })))) : [el('p', { class: 'muted' }, wl.length ? 'No weak topic in this unit. A few answers are still wrong: redo them here.' : ans.length ? 'Nothing to repair in this unit so far. Keep going!' : 'Answer a few questions and we will show the ideas worth revising here.')]),
      el('button', { class: 'btn small', type: 'button', id: 'tileWrong', onclick: () => wl.length ? startDrill('Redo wrong answers', wl, 'wrong') : go('topic') }, wl.length ? `Redo ${wl.length} question${wl.length === 1 ? '' : 's'} you got wrong` : 'Revise by learning objective'),
      el('a', { class: 'ul', href: '#profile' }, 'See full report →'));
    // the leaderboard, while it is switched on
    const board = !LEADERBOARD ? null : (() => { const body = el('div', { class: 'dlb' }, Loading.skeleton('lines')), box = el('section', { class: 'card dbx' }, dhead('🏆', 'Leaderboard'), body, el('a', { class: 'ul', href: '#board' }, 'Full leaderboard →'));
      if (isGuest()) body.replaceChildren(el('p', { class: 'muted' }, 'Sign up free to join the leaderboard.'));
      else Backend.leaderboard(Core.STAGE).then(rows => { rows = (rows || []).filter(r => r.score != null).map(r => ({ alias: r.nickname, score: Number(r.score), me: !!r.is_mine })); Core.competitionRank(rows); body.innerHTML = '';
        if (!rows.length) body.append(el('p', { class: 'muted' }, 'No ranked learners yet – pass a Unit Test to appear here.'));
        rows.slice(0, 4).forEach((r, i) => body.append(el('div', { class: 'lbmini' + (r.me ? ' me' : '') }, el('b', { class: 'rk' }, String(r.rank)), el('span', { class: 'a', style: `background:${['#0149AF', '#F08A4B', '#3FA34D', '#0B2545'][i % 4]}` }, r.alias.slice(0, 1).toUpperCase()), el('span', { class: 'n' }, r.me ? 'You' : r.alias), el('b', { class: 'sc' }, r.score.toFixed(1) + '%')))); }).catch(() => { body.innerHTML = ''; });
      return box; })();
    const day = isGuest() ? null : todayCard(), friends = isGuest() ? null : friendsBox(), free = Core.freeMode();
    if (phone) { m.append(...[free ? null : day, lessons, test, pass, more].filter(Boolean)); more.append(...[week, level, revise].filter(Boolean)); }
    else { const few = nS < 4, col = (...kids) => el('div', { class: 'dcol' }, ...kids.filter(Boolean)); m.append(row(free ? null : day, week, test), row(col(lessons, few && revise), col(level, nS > 5 && friends)), pass, more); if (!few) more.append(revise); }   // two columns of about the same height, for a unit of two lessons and for one of nine
    more.append(...[isGuest() ? null : examCard(), isGuest() ? null : gapCard(), friends && !friends.parentNode ? friends : null, free ? day : null, board].filter(Boolean));
    if (quiet) m.querySelectorAll('.btn.gold').forEach(b => { if (!b.closest('.dcont,.dtest.cur')) b.classList.remove('gold'); });   // yellow is the one thing to do next
    const here = pass.querySelector('.here'), strip = here && here.parentNode; if (strip) requestAnimationFrame(() => { strip.scrollLeft = here.offsetLeft - strip.clientWidth / 2 + here.offsetWidth / 2; });
  }
  // the head of a box on the home page, a drawing in its own colours, and a ring with a number
  const dpic = (cls, svg) => Object.assign(en('span', { class: cls, 'aria-hidden': 'true' }), { innerHTML: svg });
  const dhead = (icon, title, side) => el('div', { class: 'db-h' }, el('span', { class: 'db-i', 'aria-hidden': 'true' }, icon), el('h2', {}, title), side || null);
  const dring = (pct, word) => el('div', { class: 'dring', style: `--p:${pct}` }, el('span', {}, el('b', {}, pct + '%'), el('small', {}, word)));
  // ---- exam estimate (Checkpoint at Stages 6 and 9, end-of-stage test otherwise) and a revision plan to the chosen sitting ----
  function examCard() {
    const code = Core.STAGE, RC = window.ReportCore, box = el('section', { class: 'card dbx', id: 'examCard' }, dhead('📅', RC.isCheckpoint(code) ? 'Checkpoint estimate' : 'End-of-stage estimate'));
    const body = el('div', {}, Loading.skeleton('lines')); box.append(body);
    Backend.bestScores(st.id).then(best => {
      body.innerHTML = '';
      const units = Core.INDEX.units.filter(u => u.ready).map(u => ({ unit: u.id || Core.unitId(u.n), n: u.n, t: u.t })), e = RC.estimate(units, best);
      const ses = RC.sessions(new Date(), 3), saved = ((Core.S.states || {}).plan || {}).exam, key = ses.some(x => x.key === saved) ? saved : ses[0].key;
      const pick = el('select', { id: 'examSession', 'aria-label': 'Exam sitting' }, ...ses.map(x => el('option', { value: x.key }, RC.sessionLabel(x.key)))); pick.value = key;
      const planBox = el('div', { id: 'examPlan' });
      const drawPlan = k => { planBox.innerHTML = ''; const w = RC.weeksLeft(k), pl = RC.plan(e, w);
        planBox.append(el('small', { class: 'muted' }, `${w} week${w === 1 ? '' : 's'} to go`));
        if (Core.freeMode()) { planBox.append(el('p', { class: 'muted', style: 'margin:6px 0' }, 'Your week-by-week revision plan comes with the full course.'), el('a', { class: 'btn small' + (calm() ? '' : ' gold'), href: '#plans' }, 'See plans')); return; }
        if (!pl.todo.length) { planBox.append(el('p', { style: 'margin:6px 0' }, 'Every unit is at 80% or more – keep it fresh with mock papers.')); return; }
        planBox.append(el('ol', { class: 'xplan' }, ...pl.weeks.slice(0, 4).map(x => el('li', {}, x.mock ? el('span', {}, `Week ${x.week}: mock papers and your weakest topics`)
          : el('span', {}, `Week ${x.week}: `, ...x.units.flatMap((u, i) => [i ? ', ' : '', el('a', { href: '#u-' + u.n }, `Unit ${u.n}`)]))))),
          pl.weeks.length > 4 ? el('small', { class: 'muted' }, `…and ${pl.weeks.length - 4} more week${pl.weeks.length - 4 === 1 ? '' : 's'}`) : ''); };   // '' and not null: the browser's own append writes null as a word (HINT-NULL-01)
      pick.onchange = () => { Core.keep('plan', { exam: pick.value }); drawPlan(pick.value); };
      body.append(...(e.tested ? [el('div', { class: 'xest' }, el('b', { id: 'examScale', style: 'font-size:30px' }, `${e.scale}`), el('span', { class: 'muted' }, ' / 6.0')),
        el('small', { class: 'muted' }, `Range ${e.low}–${e.high} · from ${e.tested} of ${e.total} Unit Tests. An estimate, not an official Cambridge score.`)] : [el('p', { class: 'muted', id: 'examNone', style: 'margin:6px 0' }, 'Your estimate appears after your first Unit Test.')]),
        el('div', { style: 'display:flex;gap:8px;align-items:center;margin:10px 0 4px' }, el('b', {}, 'Exam:'), pick), planBox);
      drawPlan(key);
    }).catch(() => { body.innerHTML = ''; body.append(el('p', { class: 'muted' }, 'The estimate could not load.')); });
    return box;
  }
  // ---- the placement quiz's weak units, each with a short practice set (part of a paid course). English quizzes from before 31 December 2026 (no v) had other questions and are not used (PLACE-ASK-01) ----
  const oldQuiz = (P, code) => +code > 20 && !(P.v > 1), openQuiz = (P, code) => oldQuiz(P, code) || ReportCore.quizSays(P.results[code] || {}).off.length > 0;   // open: taken once more from here, because it is old or a skill could not be checked (PLACE-SKILL-02)
  function gapCard() {
    const P = (Core.S.states || {}).placement; if (!P || !P.results || P.chose_stage && ![0, 1].includes(P.chose_stage - P.quiz_stage)) return null;   // before 31 December 2026 a quiz of another stage could come along (PLACE-STAGE-01)
    const rows = Object.entries(P.results).filter(([code]) => !oldQuiz(P, code)).flatMap(([code, r]) => ReportCore.quizSays(r).weak.map(u => ({ code: +code, ...u }))), open = Object.keys(P.results).find(code => openQuiz(P, code));
    if (!rows.length && !open) return null;
    const rep = P.repaired || {}, paid = !Core.freeMode();
    return el('section', { class: 'card dbx', id: 'gapCard' }, dhead('🔧', 'Fix the gaps'),
      open ? el('p', { id: 'gapAgain' }, oldQuiz(P, open) ? 'Your English quiz result is from an older version and is not used. The new quiz takes about 30 minutes. ' : 'Your English quiz could not check every skill. Take it again when the sound works. ', el('a', { class: 'btn small', href: `#quiz-${open}` }, oldQuiz(P, open) ? 'Take the new quiz' : 'Take the quiz again')) : null,
      rows.length ? el('small', { class: 'muted' }, `From your Stage ${P.quiz_stage} placement quiz – units below 60%.`) : null,
      ...rows.map(u => { const k = `${u.code}-${u.n}`, done = (rep[k] || 0) >= 75;
        return el('div', { class: 'wrev', style: 'display:flex;gap:8px;align-items:center;justify-content:space-between' },
          el('span', {}, el('b', {}, `${window.ReportCore.courseName(u.code)} · Unit ${u.n}`), el('br'), el('small', {}, `${u.t} – quiz ${u.pct}%${rep[k] != null ? ` · practice ${rep[k]}%` : ''}`)),
          done ? el('span', { class: 'status done' }, '✓ Fixed') : paid ? el('a', { class: 'btn small', href: `#gaps-${k}` }, 'Practise') : el('span', { class: 'muted' }, '🔒')); }),
      paid || !rows.length ? null : el('a', { class: 'btn small gold', href: '#plans', style: 'margin-top:8px' }, 'Unlock the gap practice'));
  }
  // an English quiz taken again: the new result counts, the one before stays on record
  function keepQuiz(got) {
    const S0 = Core.S.states, was = S0.placement, next = Object.assign({}, was, got, { results: Object.assign({}, was.results, got.results), repaired: Object.fromEntries(Object.entries(was.repaired || {}).filter(([k]) => !got.results[k.split('-')[0]])), before: was });
    Core.keep('placement', next);
  }
  async function viewGaps(code, n) {
    const m = $main(); if (Core.freeMode()) { m.append(guestWall('The gap practice comes with the full course')); return; }
    const P = (Core.S.states || {}).placement || {}, idx = await (await fetch(`content/stage${code}.json`)).json(), u = idx.units.find(x => x.n === n);
    if (!u) return go('home');
    const pack = await (await fetch(`content/${u.id}.json`)).json(), qs = QE.shuffle(gapPool(pack), st.id + ':gap:' + code + '-' + n).slice(0, 8), recs = qs.map(() => ({ tries: 0 }));
    const result = el('div', { 'aria-live': 'polite' });
    m.append(band({ id: 'gapHead', small: 'Fix the gaps', title: `${ReportCore.courseName(code)} · Unit ${n}: ${u.t}`, sub: `${qs.length} questions from this unit. Get 75% right first time to mark the gap as fixed.` }), result);
    const finish = () => { if (!recs.every(r => r.done)) return; const pct = Math.round(recs.filter(r => r.first).length / recs.length * 100);
      const rep = Object.assign({}, P.repaired, { [`${code}-${n}`]: Math.max(pct, (P.repaired || {})[`${code}-${n}`] || 0) }), next = Object.assign({}, P, { repaired: rep });
      Core.keep('placement', next);
      setEnd(result, el('div', { class: 'banner ' + (pct >= 75 ? 'info' : 'adv'), id: 'gapResult' }, el('b', {}, `${pct}% right first time. `), pct >= 75 ? 'Gap fixed – well done!' : 'Not yet – look back at the questions you missed, then try again tomorrow.'),
        el('a', { class: 'btn primary', href: '#home' }, 'Back to the dashboard')); if (pct >= 75) confetti(); };
    oneByOne(m, qs, (q, card, i, seen) => QE.practice(q, card, { rec: recs[i], free: true, seed: st.id + 'gap', onCheck: onCheck(card, q, recs[i]), save: () => { }, onDone: () => { const r = recs[i]; if (r.first == null) r.first = !!r.ok && r.tries === 1; seen(); finish(); } }),   // the question engine marks rec.done itself
      i => (recs[i].first == null ? '' : recs[i].first ? 'ok' : 'half'));
  }
  // ---- streak freezes and friend streaks (every signed-in learner; rules in shared/study-core.js) ----
  // shortcut: a freeze is earned when the dashboard opens on the 7th day in a row; move to Core.persist if learners skip the dashboard
  function applyFreeze() {
    const S0 = Core.S.states = Core.S.states || {}, before = JSON.stringify(S0.streak || {}), used0 = ((S0.streak || {}).used || []).length;
    const fz = window.StudyCore.freeze(st.days, S0.streak, Core.today());
    if (JSON.stringify(fz) === before) return;
    Core.keep('streak', fz);
    if (fz.used.length > used0) setTimeout(() => toast('A streak freeze kept your streak going.'), 600);
    else if (fz.e === Core.today()) setTimeout(() => toast('7 days in a row – you earned a streak freeze.'), 600);
  }
  function freezeRow() {
    const have = ((Core.S.states || {}).streak || {}).have || 0;
    return el('div', { class: 'fzrow', id: 'freezeRow' }, el('span', { class: 'fzice', 'aria-hidden': 'true' }, ...[0, 1].map(i => el('i', { class: i < have ? 'on' : '' }, '❄'))),
      el('span', {}, el('b', {}, have === 1 ? '1 streak freeze' : `${have} streak freezes`), el('small', {}, 'One for every 7 days in a row. It covers a day you miss.')));
  }
  function friendsBox() {
    const box = el('section', { class: 'card dbx', id: 'friendsBox' }, dhead('🤝', 'Study friends')), list = el('div', { class: 'frlist' }), form = el('div', { class: 'frform', hidden: true });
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
    box.append(list, addB, form); draw(); return box;
  }
  // ---- study tools (paid course): strengths and weaknesses, Target practice, review cards and the Today list; the rules are in shared/study-core.js ----
  const SC = window.StudyCore;
  let bestMemo = null;   // one Unit Test lookup serves the dashboard cards for a minute
  const bestP = () => (bestMemo && bestMemo.id === st.id && Date.now() - bestMemo.at < 6e4 ? bestMemo : (bestMemo = { id: st.id, at: Date.now(), p: Backend.bestScores(st.id) })).p;
  const readyUnits = () => Core.INDEX.units.filter(u => u.ready).map(u => ({ unit: u.id || Core.unitId(u.n), n: u.n, t: u.t }));
  const statesNow = () => Object.assign({}, Core.S.states, { [Core.UNIT]: st });   // the open unit's answers may not be saved yet
  const revNow = () => Object.assign({}, (Core.S.states || {}).review);
  const saveRev = more => Core.keep('review', Object.assign(Core.S.states.review || {}, more));   // more: the cards that changed
  const myCards = rev => SC.cards(statesNow(), Core.STAGE, window.Words ? Words.list() : [], rev);
  const markable = q => !['say', 'explain', 'para'].includes(q.type) && !q.audio && !q.teacher && !SC.oneAnswer(q);   // marked in the browser, no recording of the learner
  const gapPool = pack => pack.sections.flatMap(s => (s.req || []).concat(s.prac || [], (s.reserve || []).filter(q => q.pool === 'prac' && q.reason))).filter(markable);   // from the reserve only questions that say why an answer is wrong (GAP-WHY-01)
  const packOf = (() => { const P = {}; return u => P[u] = P[u] || fetch(`content/${u}.json`).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }); })();
  const qIn = (pack, id) => pack.sections.flatMap(s => (s.req || []).concat(s.prac || [], s.adv || [], s.more || [], s.ext || [], s.reserve || [])).find(q => q.id === id);
  const countUp = (b, n) => { const t0 = performance.now(), D = matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 700; const f = t => { const k = D ? Math.min(1, (t - t0) / D) : 1; b.textContent = String(Math.round(n * (1 - Math.pow(1 - k, 3)))); if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); return b; };
  const icTile = (name, c) => { const sp = el('span', { class: 'ic tic c' + c, 'aria-hidden': 'true' }); sp.append(AtomicIcons.ic(name)); return sp; };
  const unitOf = key => readyUnits().find(u => u.unit === key);
  // where a card stands on the 1-3-7-16-35 day ladder; the step it lands on is lit
  const ladder = (b, label) => el('div', { class: 'boxladder', role: 'img', 'aria-label': label },
    ...SC.GAP.slice(1).map((d, i) => el('span', { class: i + 1 < b ? 'past' : i + 1 === b ? 'on' : '' }, el('i'), el('small', {}, `${d}d`))));
  function todayCard() {
    const box = el('section', { class: 'card dbx today', id: 'todayCard' }), head = dhead('✅', 'Today');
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
      const td = new Date().toISOString().slice(0, 10), fmt = d => new Date(d + 'T00:00:00').toLocaleDateString(DLOC, { weekday: 'short', day: 'numeric', month: 'short' });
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
          : t.k === 'unit' ? ['#u-' + t.u.n, null, 0, `Study Unit ${t.u.n}`, en('span', {}, t.u.t)]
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
    pageHero('Strengths and weaknesses', 'A unit’s score is your best Unit Test, or your first-try practice score once you have done 5 questions.');
    // the whole course at a glance: one square per unit, in course order
    m.append(el('section', { class: 'card swmap', 'aria-label': 'All units' },
      el('div', { class: 'swgrid' }, ...rows.slice().sort((a, b) => a.n - b.n).map((r, j) => el('a', { href: '#u-' + r.n, class: 'swsq ' + r.band, style: `--d:${j}`, title: `Unit ${r.n}: ${r.t}` }, el('b', {}, String(r.n)), el('small', {}, r.score == null ? '–' : `${r.score}%`)))),
      el('div', { class: 'swkey' }, ...BANDS.concat([['none', 'Not started', '']]).map(([k, t]) => el('span', {}, el('i', { class: k }), t)))));
    if (tg.length) m.append(el('section', { class: (calm() ? 'card' : 'dtest') + ' swtarget', id: 'swTarget' }, calm() ? null : el('div', { class: 'blob drift', 'aria-hidden': 'true' }),
      el('div', { class: 'dtest-h' }, el('span', { class: 'wobble' }, icTile('target-arrow', 1)), el('b', {}, 'Target practice')),
      el('p', {}, `10 questions from ${tg.map(u => `Unit ${u.n}`).join(', ')}, starting with the ones you got wrong before.`),
      el('div', { class: 'swchips' }, ...tg.map(u => el('span', {}, unitIcon(u.n), `Unit ${u.n}`, ' ', el('small', {}, `${u.score}%`)))),
      el('a', { class: 'btn gold shine', href: '#target', id: 'targetBtn' }, 'Start Target practice')));
    const list = el('div', { id: 'swList' }); m.append(list);
    for (const [k, t, rng] of BANDS) { const g = rows.filter(r => r.band === k); if (!g.length) continue;
      list.append(el('section', { class: 'card swgroup ' + k }, el('div', { class: 'swgh' }, el('h2', {}, t), el('small', { class: 'muted' }, rng)),
        ...g.map((r, j) => el('a', { href: '#u-' + r.n, class: 'swrow ' + r.band, style: `--d:${j}` }, unitIcon(r.n),
          el('span', { class: 'swname' }, el('span', {}, el('b', {}, `Unit ${r.n}`), ' ', en('span', {}, r.t)),
            el('small', { class: 'muted' }, r.test != null ? `Unit Test ${r.test}%` : '', r.test != null && r.done ? ' · ' : '', r.done ? `${r.done} practice questions` : '')),
          el('span', { class: 'swbar', 'aria-hidden': 'true' }, el('i', { style: `width:${r.score}%` })),
          el('b', { class: 'swpct' }, `${r.score}%`))))); }
    const none = rows.filter(r => r.band === 'none');
    if (none.length) list.append(fold('Not started yet', 'Practise 5 questions or take the Unit Test to get a score',
      el('div', { class: 'swnone' }, ...none.map(r => el('a', { href: '#u-' + r.n }, unitIcon(r.n), el('span', {}, el('b', {}, `Unit ${r.n}`), ' ', en('span', {}, r.t)))))));
  }
  async function viewTarget() {
    const m = $main(); if (Core.freeMode()) { m.append(guestWall('Target practice comes with the full course')); return; }
    const tg = SC.targets(SC.strengths(readyUnits(), statesNow(), await bestP())), T = SC.day();
    if (!tg.length) { m.append(el('section', { class: 'card swempty' }, icTile('target-arrow', 1), el('h2', {}, 'Nothing to target yet'), el('p', {}, 'Do some practice or a Unit Test first, so we know which units to target.'), el('a', { class: 'btn primary', href: '#home' }, 'Back to the dashboard'))); return; }
    const per = Math.ceil(10 / tg.length), S0 = statesNow(), qs = [];
    for (const u of tg) { const pack = await packOf(u.unit), items = (S0[u.unit] || {}).items || {}, all = QE.shuffle(gapPool(pack), `${st.id}:tg:${T}:${u.unit}`);
      qs.push(...all.filter(q => SC.missed(items[q.id])).concat(all.filter(q => !SC.missed(items[q.id]))).slice(0, per).map(q => ({ q, u: u.unit }))); }
    const recs = qs.map(() => ({ tries: 0 })), rev = revNow(), result = el('div', { 'aria-live': 'polite' });
    m.append(band({ id: 'targetHead', title: 'Target practice', sub: `${qs.length} questions from your weakest units. The ones you miss come back as review cards.` }), result);
    const finish = () => { if (!recs.every(r => r.done)) return; const right = recs.filter(r => r.first).length, pct = Math.round(right / recs.length * 100);
      rev._t = T; saveRev({ _t: T });
      setEnd(result, el('section', { class: 'card endcard ' + (pct >= 75 ? 'good' : ''), id: 'targetResult' }, el('div', { class: 'endbig' }, countUp(el('b', {}, '0'), right), el('span', {}, `/ ${recs.length}`)),
        el('h2', {}, `${pct}% right first time.`), el('p', {}, pct >= 75 ? 'Well done!' : 'Your review cards will bring the missed questions back.'),
        el('div', { class: 'btnrow' }, el('a', { class: 'btn primary', href: '#strengths' }, 'See strengths and weaknesses'), el('a', { class: 'btn ghost', href: '#home' }, 'Back to the dashboard'))));
      if (pct >= 75) confetti(); };
    oneByOne(m, qs.map(x => x.q), (q, card, i, seen) => { const { u } = qs[i], U = unitOf(u) || {}; card.append(el('p', { class: 'muted' }, el('span', {}, `Unit ${U.n || ''}`), ' · ', el('span', { 'data-notr': '' }, U.t || '')));
      QE.practice(q, card, { rec: recs[i], free: true, seed: st.id + 'tg', onCheck: onCheck(card, q, recs[i]), save: () => { }, onDone: () => { const r = recs[i]; if (r.first != null) return; r.first = !!r.ok && r.tries === 1; seen();
        const k = `q|${u}|${q.id}`; if (!r.first || rev[k]) rev[k] = SC.grade(rev[k], r.first, T); finish(); } }); }, i => (recs[i].first == null ? '' : recs[i].first ? 'ok' : 'half'));
  }
  // a class test set by the teacher: the chosen practice questions of one unit, answered and kept like practice
  async function viewClassTest(id) {
    const m = $main(); const hw = await (Backend.myHomework ? Backend.myHomework(st.id) : Promise.resolve([])).catch(() => []), h = hw.find(x => String(x.id) === String(id) && x.qids);
    if (!h) { m.append(el('section', { class: 'card swempty' }, icTile('school', 4), el('h2', {}, 'This class test is not open'), el('p', {}, 'It may have been removed by your teacher, or its date has passed.'), el('a', { class: 'btn primary', href: '#home' }, 'Back to the dashboard'))); return; }
    try { if (Core.STAGE !== h.course) await Core.switchStage(h.course); if (Core.UNO !== h.unit) await Core.switchUnit(h.unit); } catch (e) { m.append(el('section', { class: 'card' }, el('p', {}, errText(e)))); return; }
    C = Core.C; st = Core.cur(); if (location.hash !== '#ctest-' + id) return;
    const all = C.sections.flatMap(s => ['req', 'prac', 'adv'].flatMap(k => s[k] || [])), qs = h.qids.map(x => all.find(q => q.id === x)).filter(Boolean);
    const recs = qs.map(q => (st.items[q.id] = st.items[q.id] || { tries: 0 })), result = el('div', { 'aria-live': 'polite' });
    const right = r => !!r.ok && (r.tries || 1) <= 1;
    m.append(band({ id: 'ctestHead', small: el('span', { 'data-notr': '' }, `Unit ${h.unit}: ${C.unit.title}`), title: el('span', { 'data-notr': '' }, h.title), sub: `${qs.length} questions · by ${new Date(h.due + 'T00:00:00').toLocaleDateString(DLOC, { day: 'numeric', month: 'short' })}. Your teacher sees how many you get right first time.` }), result);
    const finish = () => { if (!recs.every(r => r.done)) return; const n = recs.filter(right).length, pct = Math.round(n / recs.length * 100);
      setEnd(result, el('section', { class: 'card endcard ' + (pct >= 75 ? 'good' : ''), id: 'ctestResult' }, el('div', { class: 'endbig' }, countUp(el('b', {}, '0'), n), el('span', {}, `/ ${recs.length}`)),
        el('h2', {}, `${pct}% right first time.`), el('p', {}, 'Your teacher can see your score. Well done for finishing!'), el('div', { class: 'btnrow' }, el('a', { class: 'btn primary', href: '#home' }, 'Back to the dashboard'))));
      if (pct >= 75) confetti(); };
    oneByOne(m, qs, (q, card, i, seen) => QE.practice(q, card, { rec: recs[i], free: Core.banked(st, q.id, recs[i]), seed: st.id, onCheck: onCheck(card, q, recs[i]), save: () => Core.persist(), onDone: () => { recs[i].done = true; Core.persist(); seen(); finish(); } }),
      i => (recs[i].done ? (right(recs[i]) ? 'ok' : 'half') : '')); finish();
  }
  async function viewReview() {
    const m = $main(); if (Core.freeMode()) { m.append(guestWall('Review cards come with the full course')); return; }
    const rev = revNow(), T = SC.day(), keys = SC.dueToday(rev, myCards(rev), T);
    const prog = el('div', { class: 'tgprog', 'aria-hidden': 'true' }, ...keys.map(() => el('span'))), count = el('b', { id: 'revCount' });
    const quiet = calm(), rule = 'Questions you found hard and words you are still learning come back after 1, 3, 7, 16 and 35 days. Get one right and it waits longer; miss it and it comes back tomorrow.';
    m.append(band({ id: 'revHead', title: 'Review cards', sub: quiet ? '' : rule, mid: quiet && keys.length ? [el('div', { class: 'revcount' }, count, prog)] : [] }), el('div', { class: 'revwrap' }, ...(quiet ? [] : [count, keys.length ? prog : null])));
    const host = el('div', { id: 'revHost', class: quiet ? 'calm' : null }); m.querySelector('.revwrap').append(host); if (quiet) m.append(el('p', { class: 'muted revrule' }, rule));   // the card first, the rule behind it after
    let i = 0, right = 0;
    const save = (k, ok) => { if (ok) right++; rev[k] = SC.grade(rev[k], ok, T); rev._r = T; saveRev({ [k]: rev[k], _r: T }); const L = host.querySelector('.revstep'); if (L) L.replaceWith(stepEl(rev[k].b)); prog.children[i - 1] && (prog.children[i - 1].className = ok ? 'ok' : 'no'); return rev[k]; };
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
      if (!q || !markable(q)) { rev[k] = { b: 6, d: 0 }; saveRev({ [k]: rev[k] }); return next(); }   // the question was changed or cannot be marked here: the card retires
      const u = unitOf(a) || {}, rec = { tries: 0 }, qhost = el('div', { class: 'qcard revq' });
      const sh = shell(el('span', { class: 'revsrc' }, u.n ? unitIcon(u.n) : null, u.n ? `Unit ${u.n}` : '', ' ', en('small', {}, u.t || '')), box0, qhost); host.append(sh);
      QE.practice(q, qhost, { rec, free: true, seed: st.id + 'rev', onCheck: onCheck(sh.firstChild, q, rec), save: () => { }, onDone: () => { if (rec.graded) return; rec.graded = true; const c = save(k, !!rec.ok && rec.tries === 1);
        sh.firstChild.append(el('div', { class: 'revfoot' }, after(c), el('button', { type: 'button', class: 'btn primary', id: 'revNext', onclick: leave }, i >= keys.length ? 'Finish' : 'Next card'))); } });
    };
    next();
  }
  // the two links at the foot of the reports, one for the daily letters only: one click switches them off (a click, so mail scanners that open links do not)
  function viewUnsub(token, daily) {
    const { bi, nt } = Family, out = el('p', { 'aria-live': 'polite' });
    $main().append(narrow(nt('div', {}, el('h1', {}, ...(daily ? bi('Thư mỗi ngày', 'Daily letters') : bi('Báo cáo học tập', 'Study reports'))),
      el('p', {}, ...(daily ? bi('Ngừng gửi thư sau mỗi ngày con học? Các báo cáo khác vẫn gửi như cũ.', 'Stop the letter after each day of study? The other reports stay on.') : bi('Ngừng gửi mọi báo cáo học tập của học sinh này?', 'Stop all study reports for this learner?'))),
      el('button', { class: 'btn primary', type: 'button', id: 'unsubBtn', onclick: async ev => { const b = ev.currentTarget; b.disabled = true;
        try { const ok = await Backend.reportUnsubscribe(token, daily); out.replaceChildren(...(ok ? bi('Đã ngừng gửi. Muốn nhận lại, cha mẹ bật báo cáo ở Cài đặt → Quyền dữ liệu của con.', 'Done, no more of these letters. To get them again, switch the reports on in Settings → Your child’s data choices.') : bi('Đường dẫn này không còn dùng được.', 'This link no longer works.'))); }
        catch (x) { b.disabled = false; out.replaceChildren(...bi('Chưa làm được. Hãy thử lại.', 'Something went wrong. Please try again.')); } } }, ...(daily ? bi('Ngừng thư mỗi ngày', 'Stop the daily letters') : bi('Ngừng mọi báo cáo', 'Stop all reports'))), out)));
  }
  /* ---------- course page: learning path ---------- */
  // ---- unit page (Design v4) ----
  const filmSec = s => s.lv ? (s.lv.cover || {}).to || s.lv.dur : s.video.dur;   // the film that plays, as long as the player shows it; s.video is an older film of the lesson (FILM-LEN-01)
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
    const cap = en('p', { class: 'cap', style: 'margin:6px 0 0', hidden: !!V.burned }); let last = 0;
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
    return el('details', { class: 'card rdbox grbox', id: 'grPanel', open: open ? '' : null }, el('summary', {}, el('b', {}, 'Grammar · ', en('span', {}, g.name))),
      g.from != null ? gramVideo(s, g) : null,
      g.rule ? en('p', { style: 'font-size:17px;margin:10px 0 6px' }, g.rule) : null,
      g.ex.length ? en('ul', { style: 'margin:0 0 6px;padding-left:20px' }, ...g.ex.map(x => el('li', {}, x))) : null);
  }
  const verb = (v, id) => el('span', {}, el('span', {}, v), ` ${id}`);   // in two pieces: "Practise {}" in one piece is translated as a number of questions
  // the main button of a page. Stages 7–9: it names the step, "Practise 1.1"; what is no lesson keeps its own words
  const stepName = nx => { const [, k, u, n] = calm() && /^(v|ex)-(\d+)-(\d+)$/.exec(nx.route) || []; return k ? verb(k === 'ex' ? 'Practise' : Core.isRead(Core.sec(`${u}.${n}`)) ? 'Read' : 'Watch', `${u}.${n}`) : nx.route === 'xp' ? 'Open the experiment' : nx.label; };
  // Stages 7–9: the steps of a lesson in one row, each with its one fact; a finished step has a tick and only the step to do next is yellow
  function steps79(s, to) {
    const r = R(s.id), acc = () => (isGuest() ? el('span', { role: 'img', 'aria-label': 'With a free account', title: 'With a free account' }, '🔒') : ''), g = gramOf(s), got = Core.reqDone(st, s), gd = g ? g.qs.filter(q => (st.items[q.id] || {}).done).length : 0;
    const step = (name, fact, ok, href, shut) => el('a', { class: 'u4tile' + (ok ? ' ok' : '') + (href === to ? ' next' : ''), href: shut ? null : href, 'aria-disabled': shut ? 'true' : null }, ok ? el('i', { role: 'img', 'aria-label': 'Completed' }, '✓') : null, el('span', {}, el('b', {}, name), fact ? [' ', el('small', {}, fact)] : null));
    return el('div', { class: 'u4tiles' }, Core.isRead(s) ? step('Read', `${Math.max(5, Math.round(s.video.dur / 60))} min`, Core.videoDone(st, s), '#v-' + r) : step('Watch', fmt(filmSec(s)), Core.videoDone(st, s), '#v-' + r),
      step('Practice', `${got} of ${s.req.length}`, got === s.req.length, '#ex-' + r, !Core.practiceOpen(st, s)), g ? step('Grammar', `${gd} of ${g.qs.length}`, gd === g.qs.length, '#gr-' + r) : null,
      step('Worksheet', acc(), st.ws.includes(s.id), '#ws-' + r), Core.IS_ESL ? step('Speaking', acc(), !!(st.speak || {})[s.id], '#sp-' + r) : null);
  }
  function learningPath() {
    const box = el('div', { class: 'path4' }), quiet = calm(), to = '#' + Core.nextActivity(st).route, next = to[1] === 'u' ? null : C.sections.find(s => !Core.secLock(st, s) && !Core.secDone(st, s));   // #u-3: a visitor is sent on to the open unit
    C.sections.forEach(s => {
      const lock = Core.secLock(st, s), done = Core.secDone(st, s), vd = Core.videoDone(st, s), vs = Core.vstate(st, s.id);
      const reqDone = Core.reqDone(st, s);
      const P4 = lp(s), pracDone = P4.done;
      const ansStops = s.stops.filter(x => Core.stopDone(st, s.id, x)).length;
      const started = vd || ansStops || reqDone || pracDone;
      const state = lock ? 'lock' : done ? 'done' : started ? 'go' : 'new';
      const tile = (cls, ic, name, sub, href, locked, extra) => el('a', { class: 'u4tile ' + cls, href: locked ? null : href, 'aria-disabled': locked ? 'true' : null, style: locked ? 'opacity:.55;pointer-events:none' : null }, el('i', {}, ...AtomicIcons.swap(ic, / go\b/.test(' ' + cls))), el('span', {}, el('b', {}, name), el('small', {}, sub), extra || null));
      const vlen = Core.isRead(s) ? `about ${Math.max(5, Math.round(s.video.dur / 60))} min · ${s.stops.length} check questions` : `${fmt(filmSec(s))} · ${s.stops.length} pause questions`;
      const tiles = quiet ? steps79(s, to) : el('div', { class: 'u4tiles' },
        tile(vd ? 'ok' : ansStops ? 'go' : '', Core.isRead(s) ? '📖' : '▶', Core.isRead(s) ? 'Read the lesson' : 'Watch', vd ? vlen + ' ✓' : ansStops ? `${ansStops} of ${s.stops.length} pauses · ${fmt(vs.pos || 0)}` : vlen, '#v-' + R(s.id), !!lock),
        tile(reqDone === s.req.length ? 'ok' : reqDone || pracDone ? 'go' : '', reqDone === s.req.length ? '✓' : s.vocab ? (C.unit.young ? '🎧' : '🎤') : '✎', s.vocab ? (C.unit.young ? 'Listen & practise' : 'Listen, say & practise') : 'Practice', C.freeTaster ? `${reqDone}/${s.req.length} ${REQW()}` : FOUR() ? `${pracDone}/${P4.total} in 4 levels · ${reqDone}/${s.req.length} required` : `${s.prac.filter(q => (st.items[q.id] || {}).done).length}/${s.prac.length} · ${reqDone}/${s.req.length} Core`, '#ex-' + R(s.id), !!lock || !Core.practiceOpen(st, s), reqDone && reqDone < s.req.length ? el('span', { class: 'u4mini' }, el('i', { style: `width:${reqDone / s.req.length * 100}%` })) : null),
        (() => { const g = gramOf(s); if (!g) return null; const d = g.qs.filter(q => (st.items[q.id] || {}).done).length; return tile(d === g.qs.length ? 'ok' : d ? 'go' : '', '🔤', 'Grammar', [en('span', {}, g.name), ` · ${d}/${g.qs.length}${PracticeLevels.counts(g.qs[0].id) ? '' : ' · optional'}`], '#gr-' + R(s.id), !!lock); })(),
        s.lab ? (() => { const L = (st.labs || {})[s.id] || {}; const vdn = !!(L.v || {}).done, hdn = !!(L.h || {}).done; return tile(vdn && hdn ? 'ok' : vdn || hdn ? 'go' : '', '🧪', 'Experiment', vdn && hdn ? 'Lab + home ✓' : vdn ? 'Lab ✓ · try it at home' : 'Virtual lab + at home', '#lab-' + R(s.id), !!lock); })()
          : Core.TAP ? null : tile(st.ws.includes(s.id) ? 'ok' : '', '🖨', 'Worksheet', isGuest() ? 'With a free account' : st.ws.includes(s.id) ? 'Printed' : 'Print only', '#ws-' + R(s.id), !!lock),
        Core.IS_ESL ? (() => { const sp = (st.speak || {})[s.id]; return tile(sp ? 'ok' : '', '🎤', 'Speaking', sp ? `${sp.n} talk${sp.n === 1 ? '' : 's'} · best ${'★'.repeat(sp.best)}` : isGuest() ? 'With a free account' : 'Talk with the tutor', '#sp-' + R(s.id), !!lock); })() : null,
        secGameWords(s).length ? (() => { const gg = (st.games || {})[s.id]; return tile(gg ? 'ok' : '', '🎮', 'Word games', gg ? `${gg.n} played · best ${gg.best}` : `5 games · ${secGameWords(s).length} words`, '#gm-' + R(s.id), !!lock); })() : null);
      const pill = { lock: ['lock', '🔒 Locked'], done: ['ok', 'Completed'], go: ['go', 'In progress'], new: ['no', 'Not started'] }[state];
      box.append(el('article', { class: 'u4topic' + (state === 'done' ? ' done' : (quiet ? s === next : state === 'go') ? ' cur' : '') + (quiet && tiles.childElementCount > 3 ? ' many' : ''), id: 'topic-' + R(s.id) },
        el('div', { class: 'u4num', 'aria-hidden': 'true' }, quiet || !done ? s.id : '✓', quiet && done ? el('i', {}, '✓') : null),
        el('div', { class: 'u4tt' }, el('h3', { 'data-notr': '' }, el('span', { class: 'sr-only' }, s.id + ' '), s.title), el('span', { class: 'u4st ' + pill[0] + (quiet && !(lock && lock.paywall) ? ' sr-only' : '') }, pill[1])),
        lock && !lock.paywall ? el('p', { class: 'd' }, '🔒 ' + lock.reason) : s === next ? en('p', { class: 'd' }, s.objs.map(o => C.objectives[o].t).join(' ')) : null,
        lock ? lock.paywall && s === C.sections.find(x => (Core.secLock(st, x) || {}).paywall) ? el('div', { class: 'u4foot' }, el('span', {}, lock.reason), el('a', { class: 'btn small gold', href: '#' + lock.route }, lock.guest ? 'Sign up free' : 'See plans')) : null : tiles));
    });
    return box;
  }
  const testWall = what => (isGuest() && Core.freeUnit(Core.UNO) ? `This ${what} opens with a free account` : `${what}s open with a plan`);
  // a paper that is with the markers, or whose wrong answers come first: neither "open now" nor "finish the lessons" (TEST-READY-01)
  const testWait = ts => (ts.state === 'pending' ? 'Your last paper is waiting to be marked.' : ts.state === 'remediate' ? 'Answer the review questions of your last paper first.' : '');
  function examBlock() {
    const ts = Core.testState(st), totalReq = C.sections.reduce((a, s) => a + Core.reqDone(st, s), 0);
    const res = (st.results || {})[Core.UNIT], pct = res ? Math.round(res.first_pass_pct || res.pct || 0) : null;
    const fact = (b, t) => el('div', {}, el('b', {}, b), el('span', {}, t));
    const btn = ts.state === 'guest' ? el('a', { class: 'btn gold', href: '#signup' }, Core.freeUnit(Core.UNO) ? 'Sign up free' : 'Sign up and choose a plan')
      : ts.state === 'paywall' ? el('a', { class: 'btn gold', href: '#plans' }, `Buy Cambridge ${Core.stageName(Core.STAGE)} to take the test`)
        : el('a', { class: 'btn gold', href: ts.state === 'passed' ? '#result' : '#test' }, ts.state === 'locked' ? 'See what\'s missing' : ts.state === 'passed' ? 'See results' : 'Enter the exam room');
    const passed = ts.state === 'passed', noPlan = ts.state === 'guest' || ts.state === 'paywall';
    return el('section', { class: 'u4exam' + (Core.nextActivity(st).route === 'test' ? ' cur' : ''), id: 'unitTestCard' },
      el('div', {}, el('h3', {}, passed ? '✓ ' : '', `Unit Test ${Core.UNO}` + (calm() ? '' : ` — ${C.unit.title}`)),
        el('p', { style: 'margin:0' }, passed ? 'You passed this Unit Test. You can sit it again to practise – your first pass is what counts.'
          : noPlan ? testWall('Unit Test') + '.' : testWait(ts) ? testWait(ts) : ts.state === 'ready' || Core.unitOpen(Core.UNIT) ? 'Open now. A timed paper in the exam room: the clock keeps running if you leave the page.'
            : `Opens when you finish every lesson and its ${REQW()} questions: ${totalReq} of ${C.sections.reduce((a, s) => a + s.req.length, 0)} done.`),
        el('div', { class: 'u4facts' }, passed && pct != null ? fact(pct + '%', 'your score') : null, fact(TestRules.UNIT_MINUTES + ' min', 'time allowed'), fact('> 70%', 'to pass'), (document.body.classList.contains('plain') ? null : fact('+100 XP', passed ? 'earned' : 'when you pass')))),
      btn);
  }
  // the unit experiment of Science: between the lessons and the Unit Test
  const expCard = now => { const x = window.CamExp && CamExp.get(Core.UNIT), d = (st.exp || {}).done; return x && !readLock() ? el('section', { class: 'card slim', id: 'unitExp' }, el('div', {}, el('h2', {}, d ? '✓ ' : '', 'Unit experiment'), en('p', { class: 'muted' }, x.title)), el('a', { class: now ? 'btn gold' : 'btn', href: '#xp' }, d ? 'Do it again' : 'Open the experiment')) : null; };
  function viewUnit() {
    const m = $main(); const nx = Core.nextActivity(st);
    const nobj = Object.keys(C.objectives).length, sec = Object.keys(C.objectives).filter(objSecure).length, pct = unitPct();
    const studied = Core.unitSeconds(Core.UNO);
    const UW = window.Islands && Islands.world(Core.STAGE), step = (href, id, t) => el('a', { href, id }, t);
    const quiet = calm(), est = Math.ceil((C.est || Core.estMinutes(Core.UNO)) / 60);
    m.append(band({ id: 'unitBand', small: `Cambridge ${Core.stageName(Core.STAGE)}, Unit ${Core.UNO} of ${Core.unitCount()}`, title: el('span', { 'data-notr': '' }, C.unit.title), sub: C.unit.blurb && !quiet ? en('span', {}, C.unit.blurb) : '',
      mid: [quiet ? el('div', {}, C.unit.blurb ? en('p', {}, C.unit.blurb) : null, el('p', { class: 'bd-facts' }, el('span', {}, `About ${est} hour${est > 1 ? 's' : ''}.`), ' ', studied ? el('span', {}, `You have studied ${hrs(studied)}.`) : null, ' ', el('span', {}, `${sec} of ${nobj} goals secure.`))) : nums([statCard('📚', `≈ ${estH(C.est || Core.estMinutes(Core.UNO))}`, 'estimated time'), statCard('⏱', hrs(studied), Core.passed(st) ? 'completed in' : 'studied so far'), statCard('🎯', `${sec} / ${nobj}`, 'objectives secure')]),
        el('div', { class: 'bd-prog' }, el('div', { class: 'pbar' + (pct === 100 ? ' ok' : ''), role: 'img', 'aria-label': `Unit progress ${pct}%` }, el('i', { style: `width:${pct}%` })), el('b', {}, pct + '%'))],
      act: el('button', { class: 'btn gold', type: 'button', id: 'unitNext', onclick: () => goNext(nx) }, stepName(nx)),
      more: el('nav', { class: 'bd-links', 'aria-label': 'Units' }, Core.UNO > 1 ? step('#u-' + (Core.UNO - 1), 'prevUnit', '← Previous unit') : null, Core.UNO < Core.unitCount() ? step('#u-' + (Core.UNO + 1), 'nextUnit', 'Next unit →') : null,
        step('#stage-' + Core.STAGE, 'allUnits', UW ? 'Open the map' : 'View all units'), hasMap(C) ? step('#map', 'unitMap', 'Concept map') : null, tocBtn('☰')) }));
    m.append(...[Core.freeMode() && !Core.freeUnit(Core.UNO) ? tryNow() : null, learningPath(), expCard(nx.route === 'xp'), examBlock(),
      C.unit.read ? el('section', { class: 'card readfirst', id: 'readFirst' }, el('div', { class: 'rfico', 'aria-hidden': 'true' }, '📘'),
        el('div', {}, el('h3', {}, Core.STAGE >= 3 && Core.STAGE <= 9 ? `Unit ${Core.UNO} lesson book (PDF)` : `Unit ${Core.UNO} pre-reading pack (PDF)`), el('p', { class: 'muted' }, Core.IS_MATHS ? 'The key ideas, methods and worked examples of every section.' : Core.STAGE >= 3 && Core.STAGE <= 9 ? 'The lesson notes, words to know and practice on paper.' : 'The key ideas of each video, the key words and “Think first” questions.')),
        readLock() ? el('div', { class: 'btnrow', style: 'margin:0', id: 'readLocked' }, el('span', { class: 'muted' }, '🔒 ' + (!readLock().guest ? readLock().reason : Core.freeUnit(Core.UNO) ? 'Create a free account to read the notes and download the PDF.' : 'The notes and the PDF of this unit open with a plan.')), el('a', { class: 'btn small gold', href: '#' + readLock().route }, readLock().guest ? 'Sign up free' : 'See plans'))
          : el('div', { class: 'btnrow', style: 'margin:0' }, hasNotes() ? el('button', { class: 'btn primary small', type: 'button', id: 'readSite', onclick: () => openReader(C.sections[0].id) }, '📖 Read on screen') : null,
          el('a', { class: 'btn small', id: 'readPdf', href: C.unit.read, target: '_blank', rel: 'noopener', download: '', onclick: () => Backend.track('read_pdf', { learner: st.id, unit: Core.UNIT }) }, '⬇ Download PDF'))) : null,
      Core.IS_MATHS ? challengeCard() : null].filter(Boolean));
    m.append(fold('What you will learn', quiet ? null : `${sec} of ${nobj} secure`, el('ul', { class: 'u4objs objs' }, ...Object.entries(C.objectives).map(([k, o]) => en('li', { class: objSecure(k) ? 'ok' : '' }, o.t)))));
    if (quiet) m.querySelectorAll('#unitBand~* .btn').forEach(b => { if (!b.closest('.cur')) b.classList.remove('gold', 'primary'); });   // yellow is the one thing to do next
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
    roomBar(`Lesson ${s.id} · ${s.title}`, tocBtn('☰'));
    if (lock) { m.append(lockScreen(`Section ${s.id} is locked`, lock.reason, [lock])); return; }
    if (readLock()) s = Object.assign({}, s, { pdf: null });   // the lesson's document is a part of the unit's book: a visitor's lesson is its film, its reading and its practice (TRY-RIGHT-01)
    const xp0 = Core.xp(st); const gchip = el('span', { class: 'gchip', html: FLAME + ` ${Core.streak(st)}-day streak` });
    if (!calm()) document.querySelector('#sub .subbar-in').append(gchip);   // the line above it has the streak
    const bumpXp = () => { const e = document.getElementById('lessonXp'); if (e) e.textContent = Core.xp(st) - xp0; xpTick(); };
    st.last = { route: 'v-' + R(sid) }; Core.persist();
    const vs = Core.vstate(st, sid); const review = () => Core.videoDone(st, s);
    const v = el('video', { playsinline: true, preload: 'auto', poster: s.video.poster || null, 'aria-label': `Lesson ${s.id} video` }); activeVideo = v;
    v.addEventListener('play', () => { if (!v._started) { v._started = true; Backend.track('video_start', { learner: st.id, unit: Core.UNIT, sec: sid }); } });
    const player = el('div', { class: 'player' }, v); coverFilm(v, player, s, true);
    const putSign = (b, name, size, c) => { b.append(calm() ? AtomicIcons.ic(name, { size, filled: true, plain: true }) : svgI(name, size, c)); if (!calm()) fillTi(b, c); };   // Stages 7–9: a plain black triangle; the green sign of the library was too small to see on its disc
    // the pause question is answered on the video itself (also in full screen), so young learners never have to leave the picture
    const qlayer = el('div', { class: 'qlayer', hidden: true, role: 'dialog', 'aria-modal': 'false', 'aria-label': 'Pause question' });
    const big = el('button', { class: 'bigplay', type: 'button', 'aria-label': 'Play lesson' }); putSign(big, I.play, 34, '#1C2A3A'); player.append(big);
    const panel = el('div', { class: 'stoppanel', 'aria-live': 'polite' });
    const ppBtn = el('button', { class: 'btn small pp' + (calm() ? '' : ' primary'), type: 'button', 'aria-label': 'Play' }); putSign(ppBtn, I.play, 16, '#fff');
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
    const fnotes = s.fnotes || [], fnote = en('div', { class: 'fnote', role: 'status', hidden: true }); player.append(fnote);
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
    const wrap = el('div', { class: 'pwrap' }, cut ? el('p', { class: 'curles' }, el('b', {}, `Current lesson ${s.id}`), ' · ', en('span', {}, s.title), cut.of ? el('small', {}, cut.gram ? `This film is about “${cut.of}”. Its grammar belongs to this lesson too: ${cut.gram}. The new words of lesson ${s.id} are on the card before the film; its reading is under the film.` : `This film is about “${cut.of}”: more English for Stage ${Core.STAGE % 10}. The new words of lesson ${s.id} are on the card before the film; its reading and grammar are under the film.`) : null) : null, player, ctrl);
    const lessonMain = el('section', { class: 'main' }, wrap, panel, capP);
    // on a normal page the player grows so the whole question fits without scrolling inside the video
    let qro = null; const fitQ = () => { const b = qlayer.firstChild; player.style.minHeight = ''; if (!b || isFs()) return; const need = b.scrollHeight + (calm() ? 4 : 46); if (need > player.clientHeight) player.style.minHeight = need + 'px'; };
    let cardOn = null; const seen = new Set();   // the extra cards of the film: each opens once per visit, when the film plays past its second. cardOn: the one on the screen
    const closeQ = () => { if (cardOn) { cardOn = null; drawSide(); } qlayer.innerHTML = ''; qlayer.hidden = true; player.classList.remove('qopen'); player.style.minHeight = ''; if (qro) { qro.disconnect(); qro = null; } toFilm(); };
    // the film stands right under the header (styles.css, .pwrap), also with a question that is longer than the screen; and it is in sight again when the question closes or the full screen ends (FILM-SIGHT-01)
    const toFilm = behavior => { if (!isFs()) wrap.scrollIntoView({ block: wrap.offsetHeight > innerHeight - 76 ? 'start' : 'nearest', behavior }); };
    const near = n => { if (n) { fitQ(); n.scrollIntoView({ block: 'nearest' }); } };   // what an answer brings (its words, the way on) may lie below the edge of the screen (WAY-ON-01)
    const watchQ = () => { if (qro) qro.disconnect(); if (window.ResizeObserver && qlayer.firstChild) { qro = new ResizeObserver(() => fitQ()); qro.observe(qlayer.firstChild); } fitQ(); };
    const isFs = () => !!(document.fullscreenElement || document.webkitFullscreenElement) || wrap.classList.contains('fakefs');
    const fsIcon = () => { wrap.classList.toggle('infs', isFs()); fs.innerHTML = ''; fs.append(isFs() ? el('span', { style: 'font-weight:800;font-size:15px' }, '✕ Exit full screen') : svgI(I.full, 16)); fs.setAttribute('aria-label', isFs() ? 'Exit full screen' : 'Full screen'); };
    const readAloud = q => { try { const ss = window.speechSynthesis; if (!ss) return; ss.cancel(); const txt = [q.prompt].concat((q.options || []).map(o => o.t)).join('. ').replace(/<[^>]+>/g, ' '); const vv = ss.getVoices().find(x => /en-GB/i.test(x.lang));
      txt.replace(/([.!?]['"’”]?)\s+/g, '$1\n').split('\n').forEach(z => { const u = new SpeechSynthesisUtterance(z); u.lang = 'en-GB'; u.rate = 0.85; if (vv) u.voice = vv; ss.speak(u); }); } catch (e) { } };   // one sentence at a time: a paragraph in one piece breaks off after about 15 seconds with the online voices of Chrome
    const hush = () => { try { window.speechSynthesis && speechSynthesis.cancel(); } catch (e) { } };
    // side panel: chapters / transcript / notes
    const tabsBox = el('div', { class: 'tabs', role: 'tablist', 'aria-label': 'Lesson panel' });
    const sideBody = el('div', { class: 'card vside' });
    const side = el('aside', { class: 'side' }, tabsBox, sideBody,
      fold('This lesson\'s objectives', null, el('ul', { style: 'padding-left:18px;font-size:15px' }, ...s.objs.map(o => en('li', {}, C.objectives[o].t)))),
      el('div', { class: 'btnrow' }, hasMap(C) ? el('a', { class: 'btn small', href: '#map' }, '🧠 Mind map') : null, Core.TAP ? null : el('a', { class: 'btn small', href: '#ws-' + R(sid) }, '📄 Worksheet'), s.read && hasNotes() && !Core.sec(sid).read ? el('button', { class: 'btn small', type: 'button', id: 'readNotes', onclick: () => openReader(sid) }, '📖 Unit notes') : null));
    m.append(el('div', { class: 'lesson' }, lessonMain, side));
    if (Core.IS_ESL && !Core.TAP && (s.vocab || []).length) { const w = fold('Practise the new words', `${s.vocab.length} words`, wordPractice(s, st)); w.open = innerWidth > 900; m.append(w); }   // English (not Stage 1, which practices in the tap room): write, use and ask with the lesson's new words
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
            el('span', { class: 'dt' }, done ? '✓' : c.kind === 'stop' ? '?' : String(s.chapters.findIndex(h => h[0] === c.t) + 1)), (c.kind === 'ch' && c.label !== 'Pause question' ? en : el)('b', {}, c.label), el('small', {}, fmt(c.t)))); });
      } else if (UI.side === 'transcript') {
        // the first time through, the words stop at the next pause question, or at a question that may be skipped (c.was) until it is answered or passed: the line after it is often its answer
        const nx = review() ? null : next(), card = !review() && (s.cards || []).find(c => c.was && !(vs.stops[c.was] || {}).done && t <= c.t + 1 && (!seen.has(c) || c === cardOn)), end = Math.min(nx ? nx.t : Infinity, card ? card.t : Infinity);
        const lines = (s.fnotes || []).map(n => [n.from, 'On the screen: ' + n.t]).concat(s.captions).sort((a, b) => a[0] - b[0]);
        const box = el('div', { class: 'trans' }); lines.forEach((c, i) => { if (c[0] > end) return; const nt = (lines[i + 1] || [s.video.dur])[0]; const at = () => seekTo(c[0]); box.append(el('p', { class: t >= c[0] && t < nt ? 'cur' : '', role: 'button', tabindex: '0', onclick: at, onkeydown: e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); at(); } } }, el('code', {}, fmt(c[0])), ' ' + c[1])); }); sideBody.append(box, end < Infinity ? el('p', { class: 'muted', style: 'margin:8px 0 0;font-size:14px' }, 'More words open after the next ' + (card && end === card.t ? 'question: answer it or skip it.' : 'pause question.')) : '');
      } else if (UI.side === 'words') {
        if ((s.vocab || []).length) sideBody.append(el('p', { class: 'muted', style: 'margin:0 0 8px;font-size:14px' }, 'Tap ☆ to keep a word in My word book, so you can practise it later.'));   // lessons of Science and Mathematics 7-9 have no list of words, only the learner's own
        const lw = el('div', { class: 'wside' }); (s.vocab || []).forEach(vv => lw.append(el('div', { class: 'wsrow' }, el('button', { type: 'button', class: 'wsplay', 'aria-label': 'Listen: ' + vv.w, onclick: () => Words.say(vv) }, el('span', { class: 'we' }, vv.emoji || '🔤'), en('b', {}, vv.w)), Words.star(vv, sid))));
        Words.list().filter(x => x.custom && x.sec === sid).forEach(x => lw.append(el('div', { class: 'wsrow' }, el('span', { class: 'wsplay' }, el('span', { class: 'we' }, x.emoji || '📝'), en('b', {}, x.w)), el('span', { class: 'muted' }, 'my word'))));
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
      const wait = !v.paused && !live && !lost, playing = !v.paused && !wait; ppBtn.innerHTML = ''; putSign(ppBtn, playing ? I.pause : I.play, 22, '#fff'); ppBtn.setAttribute('aria-label', wait ? 'Loading the film' : playing ? 'Pause' : 'Play');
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
      let asks = x.q; const intro = x.look ? () => { asks = { prompt: x.look.t }; qh.className = ''; lookFirst(x.look, qh, begin); } : x.clip ? () => { qh.className = ''; clipFirst(x.clip, qh, begin); } : null;
      const quiet = calm(), box = el('section', { class: 'card stop' + (Core.IS_PRIMARY ? ' kid' : quiet ? ' qcard calm' : '') }, el('div', { class: 'stopbar' }, el('span', { class: 'eyebrow' }, quiet ? `Question ${i + 1} of ${s.stops.length}` : `${Core.IS_PRIMARY ? '🤔' : '⏸'} QUESTION ${i + 1} OF ${s.stops.length}`),
        el('span', { class: 'sbtns' }, ('speechSynthesis' in window) ? el('button', { class: 'btn small ghost readme', type: 'button', onclick: () => readAloud(asks) }, '🔊 Read to me') : null,
          intro ? el('button', { class: 'btn small ghost', type: 'button', id: 'lookAgain', onclick: intro }, x.look ? '↺ Look again' : '↺ Watch the clip again') : el('button', { class: 'btn small ghost', type: 'button', onclick: () => watchFrom(x.review[0], { to: x.review[1], x }) }, '↺ Watch this part again'),
          !intro && x.review[0] > 1 ? el('button', { class: 'btn small ghost', type: 'button', onclick: () => watchFrom(0, null) }, '⏮ From the start') : null)));
      const qh = el('div'); box.append(qh); qlayer.innerHTML = ''; qlayer.append(box); qlayer.hidden = false; player.classList.add('qopen'); setTimeout(() => { watchQ(); if (qro) qro.observe(qh); }, 0);   // the player grows with what comes: the question after a look, the words after an answer
      function begin() { asks = x.q; hush(); if (again && rec.done) tryAgain(); else start(); }   // a text that is still being read aloud holds the answer
      const tryAgain = () => { if (!redo[x.id] || redo[x.id].done) redo[x.id] = {}; QE.practice(x.q, qh, { rec: redo[x.id], film: !intro, free: true, seed: st.id, save: () => { }, onDone: () => { } }); if (quiet) sides(qh); };
      if (again && rec.done) {
        tryAgain(); if (rec.why) qh.before(QE.chose(rec));
        box.append(el('button', { class: 'btn primary big', type: 'button', onclick: () => { closeQ(); v.play().catch(() => { }); } }, 'Close & keep watching ▶'));
        return;
      }
      function start() { QE.practice(x.q, qh, { rec, film: !intro, free: !!rec.extra, xp: [10, 5], seed: st.id, save: () => { Core.persist(); }, onCheck: g => { onCheck(box, x.q, rec)(g); setTimeout(() => near(qh.querySelector('.fb')), 80); },
        onDone: () => {
          rec.done = true; if (rec.everWrong) st.stopsWrong[x.q.id] = true; Core.persist(); openStop = null; drawMarks(); drawSide(); bumpXp(); syncUi();
          const cont = el('button', { class: 'btn primary big shine', type: 'button', id: 'continueVideo', onclick: () => { closeQ(); hush(); v.currentTime = x.t; v.play().catch(() => { }); } }, '▶ Keep watching');
          (qh.querySelector('.qans') || box).append(el('div', { class: 'controw' }, cont)); setTimeout(() => { cont.focus({ preventScroll: true }); near(cont); }, 100);
        } }); if (quiet) sides(qh); }
      if (!rec.tries && (x.clip || (x.look && x.look.first))) intro(); else start();
      v.pause(); syncUi(); drawSide();
      setTimeout(() => toFilm('smooth'), 50);
    }
    function showCard(c) {
      seen.add(cardOn = c); v.pause(); v.currentTime = c.t; const box = c.words ? wordsCard(s) : extraCard(c, vs, near);
      box.append(el('div', { class: 'controw' }, el('button', { class: 'btn primary big', type: 'button', id: 'cardGo', onclick: () => { closeQ(); v.play().catch(() => { }); } }, c.words ? '▶ Now watch the film' : '▶ Keep watching')));
      qlayer.innerHTML = ''; qlayer.append(box); qlayer.hidden = false; player.classList.add('qopen'); setTimeout(() => { watchQ(); const step = box.querySelector('.exstep'); if (qro && step) qro.observe(step); }, 0);   // the player grows with each step
      setTimeout(() => toFilm('smooth'), 50);
    }
    const due = c => c.t != null && !seen.has(c) && !(vs.stops[c.was] || {}).done;   // c.was: once a pause question of this lesson
    const cardAt = t => { const c = qlayer.hidden && (s.cards || []).find(c => due(c) && t >= c.t - 0.04 && t < c.t + 1); if (c) showCard(c); };
    function complete(opened) {   // opened: the page was opened on a finished video (no countdown then)
      if (!opened && next()) return; if (!vs.completed) { vs.completed = true; Core.persist(); bumpXp(); Backend.track('video_complete', { learner: st.id, unit: Core.UNIT, sec: sid }); }
      const left = Core.reqLeft(st, s).length; player.classList.add('seen');
      panel.innerHTML = ''; panel.append(el('section', { class: 'card done' }, el('h3', {}, `✓ Lesson ${s.id} complete`),
        calm() ? left ? el('p', {}, left === 1 ? `1 ${REQW()} question to go` : `${left} ${REQW()} questions to go`) : null : el('p', { style: 'margin:0 0 10px' }, `Next: ${FOUR() ? `${lp(s).total} practice questions in 4 levels (${s.req.length} required to finish the lesson)` : `${lp(s).total} practice questions (${s.req.length} Core)`} for section ${s.id}. You can now skip freely through the video to revise.`),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn gold big shine', type: 'button', onclick: () => go('ex-' + R(sid)) }, calm() ? verb('Practise', s.id) : `Practice ${s.id}`, el('span', { class: 'arr' }, '→')), s.lab ? el('a', { class: 'btn big', href: '#lab-' + R(sid) }, '🧪 Experiment room') : null)));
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
            el('div', { class: 'btnrow' }, el('button', { class: 'btn gold big shine', type: 'button', onclick: () => { clearInterval(t); fs.click(); closeQ(); go('ex-' + R(sid)); } }, `Practise now →`),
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
      if (isFs()) { if (wrap.classList.contains('fakefs')) { wrap.classList.remove('fakefs'); document.body.classList.remove('nofscroll'); toFilm(); } else (document.exitFullscreen || document.webkitExitFullscreen).call(document); fsIcon(); return; }
      const req = wrap.requestFullscreen || wrap.webkitRequestFullscreen;
      if (req) { try { const r = req.call(wrap); if (r && r.catch) r.catch(() => { wrap.classList.add('fakefs'); document.body.classList.add('nofscroll'); fsIcon(); }); } catch (e) { wrap.classList.add('fakefs'); document.body.classList.add('nofscroll'); } }
      else { wrap.classList.add('fakefs'); document.body.classList.add('nofscroll'); }
      fsIcon(); };
    ['fullscreenchange', 'webkitfullscreenchange'].forEach(ev => document.addEventListener(ev, () => { if (document.body.contains(wrap)) { fsIcon(); fitQ(); toFilm(); } }));
    // a review clip or the lesson's grammar part (Grammar page): the banner shows at once, the video jumps there when it has loaded
    const seek0 = UI.seek && UI.seek.sec === sid ? UI.seek : null; UI.seek = null;
    if (seek0) lessonMain.insertBefore(el('div', { class: 'banner info', id: 'segBanner' }, seek0.gram ? `▶ Grammar · ${seek0.gram}: ${fmt(seek0.from)}–${fmt(seek0.to)} – press play to watch. ` : `▶ Review clip ${fmt(seek0.from)}–${fmt(seek0.to)} – press play to watch.`,
      seek0.gram ? el('button', { class: 'btn small primary', type: 'button', id: 'practiceGrammar', onclick: () => { UI.grTab = sid; go('ex-' + R(sid)); } }, 'Practise this grammar', el('span', { class: 'arr' }, ' →')) : null), panel);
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
  // the unit's notes and PDF cover every topic: they open only when the whole unit is open
  const readLock = () => (C ? Core.bookLock() : null);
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
  const rich = t => [en('span', {}, ...String(t).split(/(\*\*[^*]+\*\*)/).map(part => /^\*\*.*\*\*$/.test(part) ? el('b', {}, part.slice(2, -2)) : part))];
  const figEl = f => { const g = f && window.AtomicFig && window.AtomicFig.get ? window.AtomicFig.get(f.kind, f) : null; return !g ? null : f.kind === 'scene' ? Object.assign(el('div', { class: 'qfig' }), { innerHTML: g.svg }) : el('div', { class: 'qfig', html: g.svg }); };   // html takes the colours of the theme; in a scene the colour is the meaning (blue water, a brown stick) (SCENE-COLOUR-01)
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
      else card.append(tryIt(b.qq, el('details', {}, el('summary', {}, 'Answer'), en('p', {}, QE.answerText ? QE.answerText(b.qq) : ''), b.qq.reason ? en('p', { class: 'muted' }, QE.sentences(b.qq.reason).join(' ')) : null)));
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
    const quiet = calm(), ov = el('div', { class: 'rdover bkover' + (quiet ? ' s79' : ''), role: 'dialog', 'aria-modal': 'true', 'aria-label': bk.title, id: 'book' });
    const pg = el('input', { type: 'number', min: 1, max: bk.pages, class: 'bkpg', id: 'bookPage', 'aria-label': 'Page of the book file', onchange: () => show(+pg.value) });
    const inLesson = n => n >= ref.p0 && n <= ref.p1;
    const where = el('span', { class: 'bkwhere', id: 'bookWhere' });
    const close = () => { try { if (document.fullscreenElement) document.exitFullscreen(); } catch (e) { } off(); document.removeEventListener('keydown', keys); };
    const keys = e => { if (e.key === 'ArrowRight') show(page + 1); else if (e.key === 'ArrowLeft') show(page - 1); };
    const setZoom = z => { zoom = Math.max(1, Math.min(3, z)); img.style.width = `min(${zoom * 100}%, ${Math.round(980 * zoom)}px)`; save(); };   // never wider than the page was drawn for, so it stays sharp
    function save() { try { localStorage.setItem(key, JSON.stringify({ page, zoom })); } catch (e) { } }
    function show(n) { page = Math.max(1, Math.min(bk.pages, n || 1)); gsrc(img, bookPage(bk, page)); img.alt = `${bk.title}, page ${page} of the file`; pg.value = page;
      where.textContent = inLesson(page) ? `Lesson pages (${ref.label})` : 'Outside this lesson\'s pages'; where.className = 'bkwhere' + (inLesson(page) ? ' on' : ''); wrap.scrollTop = 0; save();
      if (page < bk.pages) { const pre = new Image(); gsrc(pre, bookPage(bk, page + 1)); } }
    const bar = el('div', { class: 'rdbar' + (quiet ? ' fband' : '') }, el('b', { class: 'rdttl' }, '📄 ' + bk.title),
      el('button', { type: 'button', class: 'btn small ghost', id: 'bookPrev', 'aria-label': 'Previous page', onclick: () => show(page - 1) }, '←'), pg, el('span', { class: 'muted' }, `/ ${bk.pages}`),
      el('button', { type: 'button', class: 'btn small ghost', id: 'bookNext', 'aria-label': 'Next page', onclick: () => show(page + 1) }, '→'),
      el('button', { type: 'button', class: 'btn small ghost', id: 'bookLesson', onclick: () => show(ref.p0) }, 'Lesson pages'), where,
      el('span', { class: 'rdz' }, el('button', { type: 'button', class: 'btn small ghost', 'aria-label': 'Zoom out', id: 'bookSmall', onclick: () => setZoom(zoom - 0.25) }, '−'), el('button', { type: 'button', class: 'btn small ghost', 'aria-label': 'Zoom in', id: 'bookBig', onclick: () => setZoom(zoom + 0.25) }, '+')),
      ov.requestFullscreen && el('button', { type: 'button', class: 'btn small ghost', id: 'bookFull', onclick: () => { try { document.fullscreenElement ? document.exitFullscreen() : ov.requestFullscreen(); } catch (e) { } } }, '⛶ Full screen'),
      el('button', { type: 'button', class: 'btn small primary', id: 'bookClose', onclick: close }, '✕ Close'));
    const guide = el('div', { class: 'bkguide' }, el('b', {}, `Read ${ref.label}. `), ref.note ? rich(ref.note) : null, ...(ref.look || []).map(t => el('p', { class: 'bklook' }, '👀 ', ...rich(t))));
    ov.append(bar, guide, wrap); const off = layer(ov, close, wrap); document.addEventListener('keydown', keys); setZoom(zoom); show(ref.p0);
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
      el('h2', {}, 'Read the document, then practise'),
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
  let listTurn = 0;   // a list that is read aloud ends with its page, and with the next tap on any "Listen" (END-LEFT-01)
  function extraCard(c, vs, near) {   // near: in a film, brings the words after an answer into sight
    vs.tries = vs.tries || {}; const live = liveTry(vs, near), step = el('div', { class: 'exstep' });
    const next = i => { if (c.qs[i + 1] && !step.children[1]) step.append(el('div', { class: 'controw' }, el('button', { class: 'btn gold big', type: 'button', onclick: () => ask(i + 1) }, 'Next question ▶'))); };
    // q.do: the learner says or writes it alone; only then come the words of q.model, or the next question with its answers
    const alone = (q, h, i) => h.append(el('p', { class: 'qp' }, q.prompt), ...(document.body.classList.contains('tiny') && ('speechSynthesis' in window) ? [el('button', { class: 'btn small ghost readq', type: 'button', onclick: () => QE.speak([q.prompt]) }, '🔊 Read to me')] : []), ...(q.fig ? [figEl(q.fig)] : []),
      el('div', { class: 'btnrow' }, el('button', { class: 'btn primary big', type: 'button', onclick: e => { if (!q.model) return ask(i + 1); const words = en('div', { class: 'fb ok model' }, ...q.model.map((t, k) => el('p', {}, k ? t : el('b', {}, t)))); e.currentTarget.parentNode.replaceWith(words); landOn(words); next(i); } }, q.do)));
    // q.flash: the picture shows for so many seconds only, so the learner guesses and does not count
    const peek = (h, sec) => { const f = h.querySelector('.fig'); f.classList.add('hid'); f.before(el('div', { class: 'btnrow' }, el('button', { class: 'btn gold', type: 'button', onclick: e => { const b = e.currentTarget; f.classList.remove('hid'); b.disabled = true; setTimeout(() => { f.classList.add('hid'); b.disabled = false; b.textContent = 'Look again'; }, sec * 1000); } }, 'Show the picture'))); };
    const ask = i => { const q = c.qs[i], h = el('div'), more = step.children.length; step.replaceChildren(h); if (q.do) alone(q, h, i); else live(q, h, () => next(i)); if (q.flash) peek(h, q.flash);
      const p = more && h.querySelector('.qp'); if (p) { p.scrollIntoView({ block: 'center' }); landOn(p); } };
    if (c.clip) clipFirst(c.clip, step, () => ask(0)); else if (c.look) lookFirst(c.look, step, () => ask(0)); else ask(0);
    return el('section', { class: 'card stop excard' + (Core.IS_PRIMARY ? ' kid' : calm() ? ' calm' : '') }, el('div', { class: 'stopbar' }, el('span', { class: 'eyebrow' }, c.clip ? 'WATCH AND TRY · NO POINTS' : 'TRY IT · NO POINTS'),
      c.say ? el('button', { class: 'btn small ghost', type: 'button', onclick: async () => { const my = ++listTurn, at = location.hash; for (const t of c.say) if (my === listTurn && location.hash === at) await CamTap.say(t); } }, '🔊 Listen') : null), step);
  }
  // the words of the lesson before a film that was made for another one: a tap says the word
  const wordsCard = s => el('section', { class: 'card stop' + (Core.IS_PRIMARY ? ' kid' : ''), id: 'wordsFirst' }, el('div', { class: 'stopbar' }, el('span', { class: 'eyebrow' }, `LESSON ${s.id} · NEW WORDS`)), el('p', { class: 'qp' }, 'Learn these words first. Tap a word to hear it.'),
    el('div', { class: 'wtiles' }, ...(s.vocab || []).map(w => en('button', { type: 'button', class: 'wtile', onclick: () => Words.say(w) }, el('span', { class: 'we', 'aria-hidden': 'true' }, w.emoji || '🔤'), el('b', {}, w.w), el('small', {}, w.def)))));
  // a look before a question: a picture, a short text, and model words or sentences to hear and say; the letters in [ ] are coloured (LOOK-FIRST-01)
  // or, without a picture, one or two paragraphs of the lesson's reading (READ-FIRST-01)
  function lookFirst(c, host, then) {
    const say = t => en('button', { class: 'btn look', type: 'button', onclick: () => CamTap.say(t.replace(/[[\]]/g, '')) }, el('span', { 'aria-hidden': 'true' }, '🔊 '), el('span', {}, ...t.split(/\[(\w+)\]/).map((p, i) => (i % 2 ? el('b', { class: 'snd' }, p) : p))));
    host.replaceChildren(...(c.fig ? [el('p', { class: 'qp' }, c.t), figEl(c.fig), el('div', { class: 'looks' + ((c.say || []).every(t => t.length < 12) ? ' words' : '') }, ...(c.say || []).map(say))] : [el('div', { class: 'readit' }, el('h3', {}, 'Read this first'), ...c.t.split('\n').map(t => en('p', {}, t)))]),
      el('div', { class: 'controw' }, el('button', { class: 'btn gold big', type: 'button', id: 'lookGo', onclick: () => { then(); landOn(host.querySelector('.qp')); } }, c.do || 'Now try it ▶')));
  }
  // a few seconds of another lesson's film, then the question; when that film does not come, straight to the question
  function clipFirst(c, host, then) {
    const { from, to, poster } = c, v = el('video', { controls: true, playsinline: true, preload: 'metadata', poster, 'aria-label': 'Watch this part first' });
    v.addEventListener('timeupdate', () => { if (v.currentTime >= to) { v.pause(); v.currentTime = from; } });
    const none = () => { if (v.isConnected) then(); }; v.addEventListener('error', none);
    host.replaceChildren(v, el('div', { class: 'controw' }, el('button', { class: 'btn gold big', type: 'button', onclick: () => { then(); landOn(host.querySelector('.qp')); } }, 'Now try it ▶'))); setVideo(v, c, `#t=${from},${to}`).then(u => { if (!u) none(); });
  }
  const liveTry = (vs, near) => (q, host, after) => { if (calm()) host.classList.add('qcard', 'calm'); const rec = (vs.tries[q.id] = vs.tries[q.id] || { tries: 0 });
    QE.practice(q, host, { rec, seed: st.id, nested: true, free: true, save: () => Core.persist(), onCheck: () => near && setTimeout(() => near(host.querySelector('.fb')), 80), onDone: () => { Core.persist(); after && after(); } }); if (near && calm()) sides(host);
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
    const box = el('section', { class: 'card wpract', id: 'wordPractice' });
    const mark = (ok, t) => el('li', { class: ok ? 'ok' : 'no', style: 'color:' + (ok ? '#1F9D61' : '#B4532A') }, (ok ? '✓ ' : '✗ ') + t);
    const field = (ph, label) => { const inp = el('input', { type: 'text', placeholder: ph, 'aria-label': label, autocomplete: 'off', spellcheck: 'false', style: 'width:100%;font-size:17px;padding:10px 12px;border-radius:10px;border:2px solid #D7DEE8' }); return inp; };
    const draw = () => {
      const v = words[i]; box.innerHTML = '';
      box.append(el('div', { style: 'display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap' },
        el('span', { class: 'muted' }, `Word ${i + 1} of ${words.length} · ${done.size} done`)));
      // 1. write the word from its meaning
      const w1 = field('Type the word', 'Type the word'), f1 = el('ul', { style: 'margin:6px 0 0;padding-left:18px' }); let tries = 0;
      const s1 = el('div', { style: 'margin-top:14px' }, el('b', {}, '1. Which word means this? Listen, then write it.'),
        el('p', { style: 'margin:6px 0;font-size:18px' }, el('span', { style: 'font-size:30px;margin-right:8px' }, v.emoji || '📝'), en('span', {}, '“' + v.def + '”'),
          el('button', { type: 'button', class: 'btn small ghost', style: 'margin-left:8px', onclick: () => Words.say(v) }, '🔊 Listen')), w1,
        el('button', { type: 'button', class: 'btn small primary', style: 'margin-top:8px', onclick: () => { tries++; f1.innerHTML = '';
          const ok = low(w1.value) === low(v.w); f1.append(mark(ok, ok ? 'Correct spelling!' : tries < 2 ? 'Not yet – listen again and check each letter.' : `It starts with “${v.w[0]}” and has ${v.w.length} letters.`));
          if (!ok && tries >= 3) f1.append(el('li', {}, 'The word is: ', en('b', {}, v.w), '. Type it once more to remember it.')); } }, 'Check'), f1);
      box.append(s1);
      // 2. the word in a sentence from the lesson
      const ex = v.ex || inText(v.w), own = inText(v.w), gs = [own, v.ask].find(x => x && x !== v.ex && rx(v.w).test(x)) || (v.ex ? null : ex);   // the gap sentence is never the example just shown
      if (v.ex && v.scene) box.append(wordScene(v));   // the example as a small animated picture story
      if (gs) { const form = gs.match(rx(v.w))[0], gap = gs.replace(form, '_____');
        const w2 = field('Missing word', 'Missing word'), f2 = el('ul', { style: 'margin:6px 0 0;padding-left:18px' });
        box.append(el('div', { style: 'margin-top:16px' }, el('b', {}, '2. Write the missing word.'), en('p', { style: 'margin:6px 0;font-size:17px' }, gap), w2,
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
          if (ex) f3.append(el('li', { style: 'list-style:none;margin-left:-18px;margin-top:6px' }, el('span', { class: 'muted' }, 'Examples: '), en('span', {}, ex, v.ask ? el('br') : null, v.ask || '')));
        } }, 'Check my sentences'), f3));
      box.append(el('div', { class: 'btnrow', style: 'margin-top:14px' },
        i > 0 ? el('button', { type: 'button', class: 'btn small', onclick: () => { i--; draw(); } }, '← Previous word') : null,
        i < words.length - 1 ? el('button', { type: 'button', class: `btn small${calm() ? '' : ' gold'}`, onclick: () => { i++; draw(); } }, 'Next word →') : el('span', { class: 'muted' }, 'That was the last word.')));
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
      box.innerHTML = ''; const pics = el('div', { class: 'pics', 'aria-hidden': 'true' }); const sent = en('p', { class: 'sent' });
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
    return el('div', { class: 'lessonbody v4 sciread', id: 'sciRead' }, el('h2', { class: 'lex' }, '📘 Read the lesson'),
      ...inParts(s.read.map((b, bi) => { const kind = b.k || 'idea';
        return fillBlock(el('section', { class: 'card lblock lb-' + kind, id: 'lb-' + bi }, el('div', { class: 'lbtop' }, el('span', { class: 'lbkind' }, lbLabel(b)), el('span', { class: 'lbcount' }, `Part ${bi + 1} of ${s.read.length}`)), en('h2', {}, b.t)), b, live); })),
      s.pdf && s.pdf.length ? fold('Lesson document (PDF)', s.pdf[0].label, docPanel(s)) : null);
  }
  // a long text one part at a time, with the way to the next part under it (READ-LONG-01: the reading under a film was eight phone screens).
  // marks: the parts are questions, each with a number and a colour above them (ONE-BY-ONE-01: the result of a test was 35 phone screens, a set of 15 questions 11)
  function inParts(parts, marks, at = 0, seen) {   // seen(part): told each time a part is shown
    if (parts.length < 2) return parts;
    const way = (d, t) => el('button', { type: 'button', class: 'btn' + (d > 0 ? ' primary' : ''), id: d > 0 ? 'nextPart' : 'prevPart', onclick: () => show(at + d, true) }, t), back = way(-1, marks ? '← Previous question' : '← Previous part'), next = way(1, marks ? 'Next question →' : 'Next part →');
    const strip = marks ? el('nav', { class: 'fqs', 'aria-label': 'List of questions' }, ...marks.map(([t, c], k) => el('button', { type: 'button', class: 'fq ' + c, onclick: () => show(k, true) }, ...[].concat(t)))) : null;
    const first = k => [].concat(parts[k])[0];   // a part can be several elements
    const show = (n, moved) => { at = n; parts.forEach((p, k) => [].concat(p).forEach(x => { x.hidden = k !== n; })); if (seen) seen(first(n)); back.disabled = !n; next.disabled = n === parts.length - 1;
      if (strip) { [...strip.children].forEach((b, k) => { b.classList.toggle('cur', k === n); b.setAttribute('aria-current', String(k === n)); }); const b = strip.children[n]; strip.scrollLeft = b.offsetLeft - strip.offsetLeft - strip.clientWidth / 2 + 24; }
      if (moved) { first(n).tabIndex = -1; first(n).focus({ preventScroll: true }); (strip || first(n)).scrollIntoView({ block: 'start' }); } };
    show(at); if (strip) requestAnimationFrame(() => show(at));   // once more when it is on the page: the strip moves to its number
    const out = [strip, ...parts.flat(), el('div', { class: 'btnrow rdparts' }, back, next)].filter(Boolean); out.show = show; out.mark = (k, c) => { strip.children[k].className = 'fq ' + c + (k === at ? ' cur' : ''); }; return out;
  }
  // a set of questions, one on the screen: make(q, card, i, seen) draws a question and calls seen() when it is answered, tone(i) is its colour now ('' = still open)
  function oneByOne(m, qs, make, tone) {
    const quiet = calm(); let P = []; P = inParts(qs.map((q, i) => { const card = el('section', { class: 'card qcard' + (quiet ? ' fcard' : '') }); make(q, card, i, () => { if (P.mark) P.mark(i, tone(i)); }); return card; }), qs.map((q, i) => [String(i + 1), tone(i)]), Math.max(0, qs.findIndex((q, i) => !tone(i))), quiet ? sides : null);
    m.append(...(quiet ? [el('div', { class: 'calm qset' }, ...P)] : P));   // Stages 7–9: the question card of the practice room
    if (quiet && qs.length === 1) sides(P[0]);   // one question has no numbers and no way to the next: nothing shows it a second time
  }
  const setEnd = (box, ...kids) => { box.replaceChildren(...kids); box.scrollIntoView({ block: 'center' }); };   // the end of a set stands above its questions: a learner on the last one must see it
  function noteBlock(b) {
    const kind = b.k || 'idea';
    const card = el('div', { class: 'lblock lb-' + kind }, el('h3', {}, el('span', { class: 'lbi', 'aria-hidden': 'true' }, LB_ICON[kind] || '💡'), ' ', (['example', 'mistake', 'method', 'tip', 'hook', 'recall', 'try', 'error', 'summary'].includes(kind) ? LB_KIND[kind] + ': ' : ''), en('span', {}, b.t)));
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
    const quiet = calm(), ov = el('div', { class: 'rdover' + (quiet ? ' s79' : ''), role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Lesson notes', id: 'reader' });
    const close = () => { save(); try { if (document.fullscreenElement) document.exitFullscreen(); } catch (e) { } off(); };
    const setZoom = z => { zoom = Math.max(0.85, Math.min(1.8, z)); body.style.setProperty('--rz', zoom); save(); };
    const pdfLink = s0 => C.unit.read ? C.unit.read + (pages[s0] ? '#page=' + pages[s0][0] : '') : null;
    const sel = el('select', { class: 'rdsel', 'aria-label': 'Go to section', id: 'readerSec', onchange: () => jump(sel.value) }, ...C.sections.map(s => el('option', { value: s.id }, `${s.id} ${s.title}${pages[s.id] ? ` · pages ${pages[s.id][0]}–${pages[s.id][1]}` : ''}`)));
    const dl = el('a', { class: 'btn small ghost', id: 'readerPdf', target: '_blank', rel: 'noopener', href: pdfLink(sid) || '#' }, '⬇ PDF');
    const bar = el('div', { class: 'rdbar' + (quiet ? ' fband' : '') }, el('b', { class: 'rdttl' }, `📖 Unit ${Core.UNO} notes`), sel,
      el('span', { class: 'rdz' }, el('button', { type: 'button', class: 'btn small ghost', 'aria-label': 'Smaller', id: 'readerSmall', onclick: () => setZoom(zoom - 0.15) }, 'A−'), el('button', { type: 'button', class: 'btn small ghost', 'aria-label': 'Bigger', id: 'readerBig', onclick: () => setZoom(zoom + 0.15) }, 'A+')),
      ov.requestFullscreen && el('button', { type: 'button', class: 'btn small ghost', id: 'readerFull', onclick: () => { try { document.fullscreenElement ? document.exitFullscreen() : ov.requestFullscreen(); } catch (e) { } } }, '⛶ Full screen'),
      C.unit.read ? dl : null, el('button', { type: 'button', class: 'btn small primary', id: 'readerClose', onclick: close }, '✕ Close'));
    body.append(el('header', { class: 'rdhead' }, el('p', { class: 'eyebrow' }, `${Core.stageLabel()} · Unit ${Core.UNO}`), el('h1', { 'data-notr': '' }, C.unit.title), C.unit.blurb ? en('p', { class: 'muted' }, C.unit.blurb) : null));
    C.sections.forEach(s => {
      const sec = el('section', { class: 'rdsec', id: 'rd-' + R(s.id), 'data-sid': s.id }, el('h2', {}, `${s.id} ${s.title}`, pages[s.id] ? el('small', { class: 'rdpg' }, `PDF pages ${pages[s.id][0]}–${pages[s.id][1]}`) : null));
      (s.stops || []).filter(x => x.after === -1).forEach(x => sec.append(tryIt(x.q)));
      (s.lesson || []).forEach((b, bi) => { sec.append(noteBlock(b)); (s.stops || []).filter(x => x.after === bi).forEach(x => sec.append(tryIt(x.q))); });
      body.append(sec);
    });
    ov.append(bar, body); const off = layer(ov, close, body); setZoom(zoom);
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
    roomBar(`Lesson ${s.id} · ${s.title}`);
    if (lock) { m.append(lockScreen(`Section ${s.id} is locked`, lock.reason, [lock])); return; }
    st.last = { route: 'v-' + R(sid) }; Core.persist();
    const vs = Core.vstate(st, sid); const xp0 = Core.xp(st);
    const mins = Math.max(5, Math.round(s.video.dur / 60)), nIdeas = s.lesson.length;
    const lprog = el('div', { class: 'lprog', id: 'lessonProg' });
    const drawProg = () => { const left = Core.stopsLeft(st, s).length, got = s.stops.length - left, fin = Core.videoDone(st, s); lprog.innerHTML = '';
      const step = (n, label, state) => el('span', { class: 'lpstep ' + state }, el('i', {}, state === 'done' ? '✓' : String(n)), label);
      lprog.append(el('div', { class: 'lsteprow' }, step(1, 'Read the lesson', fin || got ? 'done' : 'cur'), step(2, fin && left ? `${left} new check question${left > 1 ? 's' : ''}` : `Check questions ${got}/${s.stops.length}`, !left ? 'done' : got && !fin ? 'cur' : ''), s.pdf && s.pdf.length ? step(3, 'Read the PDF', vs.pdf ? 'done' : !left ? 'cur' : '') : null, step(s.pdf && s.pdf.length ? 4 : 3, `Practice ${s.id}`, fin ? 'cur' : '')),
        el('div', { class: 'pbar' + (fin || !left ? ' ok' : '') }, el('i', { style: `width:${s.stops.length && !fin ? Math.round(got / s.stops.length * 100) : 100}%` }))); };
    const head = el('section', { class: 'card lessonhead' }, el('p', { class: 'eyebrow', style: 'margin:0' }, `${Core.stageLabel()} · Unit ${Core.UNO} · Lesson ${s.id}`), el('h1', { style: 'margin:4px 0 10px', 'data-notr': '' }, s.title),
      el('div', { class: 'lmeta' }, el('span', {}, `About ${mins} minutes`), el('span', {}, `${nIdeas} part${nIdeas === 1 ? '' : 's'}`), el('span', {}, `${s.stops.length} check question${s.stops.length === 1 ? '' : 's'}`)),
      el('div', { class: 'lgoalbox' }, el('span', { class: 'hl' }, 'In this lesson you will learn to'), el('ul', { class: 'lgoals' }, ...s.objs.map(o => en('li', {}, (C.objectives[o] || {}).t || o)))), lprog);
    m.append(head);
    const v4 = s.notes === 'v4';
    if (s.lv) m.append(el('a', { class: 'card lvideo', href: '#vw-' + R(sid), id: 'lessonVideo' }, el('span', { class: 'lvthumb', style: `background-image:url(${s.lv.poster})` }, el('span', { class: 'lp-play pulse', 'aria-hidden': 'true' }, svgI(I.play, 28, '#1C2A3A', 2.6))),
      el('span', {}, el('b', {}, 'Watch the video lesson'), el('small', {}, `${fmt(filmSec(s))} · animated, with ${s.stops.length} pause questions and captions`))));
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
      const card = el('section', { class: 'card lblock lb-' + kind, id: 'lb-' + bi }, el('div', { class: 'lbtop' }, el('span', { class: 'lbkind' }, lbLabel(b)), el('span', { class: 'lbcount' }, `Part ${bi + 1} of ${s.lesson.length}`)), en('h2', {}, b.t));
      if (C.unit.tiny && ('speechSynthesis' in window)) card.append(el('button', { type: 'button', class: 'btn small ghost readq', onclick: () => QE.speak([b.t].concat(b.p || [], b.q ? [b.q] : [], b.a ? [b.a] : []).join('. ')) }, '🔊 Read to me'));
      fillBlock(card, b, live);
      body.append(card);
      (stopFor[bi] || []).forEach(addStop);
    });
    if (s.pdf && s.pdf.length) body.append(pdfCard(s));   // at the end: back to the document, then Start practice
    drawStatus();
    // an older film kept beside a lesson that no longer uses it: plays without pause questions and does not count
    if (s.xv) m.append(el('section', { class: 'card', id: 'extraFilm' }, el('p', { class: 'eyebrow', style: 'margin:0' }, 'Extra film'), en('h2', { style: 'margin:4px 0 6px' }, s.xv.title), el('p', { class: 'muted', style: 'margin:0 0 12px' }, 'You do not need this film to finish the lesson.'), gramVideo(s, { name: s.xv.title, v: s.xv, from: 0, to: s.xv.dur, kid: true, label: 'Extra film: ' + s.xv.title })));
  }

  /* ---------- Speaking room (ESL): a spoken conversation about the lesson topic ----------
     The browser turns speech into text (Web Speech API) and reads the tutor's reply aloud; typing always works too.
     Replies come from the AI tutor (api/speak.js) when the learner is signed in; otherwise a scripted partner built from the lesson's words answers.
     The scripted one is called "Practice partner", never Tutor (that is what a 1-year plan sells), and it praises nothing it cannot judge: it says which lesson word was used (PARTNER-PRAISE-01). */
  const SPEAK_TURNS = 6;
  function viewSpeak(sid) {
    const s = Core.sec(sid), m = $main(); if (!s || !Core.IS_ESL) return go('u-' + Core.UNO);
    const lock = Core.secLock(st, s);
    const quiet = calm(); roomBar(`Speaking ${s.id}` + (quiet ? '' : ` · ${s.title}`));
    if (lock) { m.append(lockScreen(`Section ${s.id} is locked`, lock.reason, [lock])); return; }
    st.last = { route: 'sp-' + R(sid) }; st.speak = st.speak || {}; Core.persist();
    const lv = Core.stageNo(Core.STAGE), goal = s.objs.map(o => (C.objectives[o] || {}).t || '').filter(Boolean).join(' '), words = (s.vocab || []).map(v => v.w).slice(0, 10);
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    const T = { hist: [], used: {}, fresh: [], fixes: [], n: 0, busy: false, over: false, ai: false, lens: [] };
    const norm = x => String(x).toLowerCase().replace(/[^a-z' ]+/g, ' ');
    const markUsed = text => { const a = ' ' + norm(text) + ' '; T.fresh = words.filter(w => { const k = norm(w).trim(); return k && !T.used[w] && (a.includes(' ' + k + ' ') || a.includes(' ' + k + 's ')); }); T.fresh.forEach(w => { T.used[w] = true; }); };
    // the scripted partner: asks about the topic, then asks for the lesson's words one by one
    const left = () => words.filter(w => !T.used[w]);
    const script = last => {
      if (!T.hist.length) return { reply: `Hello! Today we talk about this: ${s.title}${/[.!?]$/.test(s.title) ? '' : '.'} Tell me one thing about it.` };
      const short = last.trim().split(/\s+/).length < (lv <= 3 ? 2 : 4), w = left()[0], used = T.fresh[0];
      const praise = used ? `You used the word “${used}”. Good.` : short ? 'Try a longer answer next time.' : 'Thank you.';
      const ask = T.n === SPEAK_TURNS - 1 ? 'Last one: what is the best thing you learned in this lesson?' : w ? `Can you say a sentence with the word “${w}”?` : T.n % 2 ? `Tell me more about ${s.title.toLowerCase()}.` : 'Now ask me a question about it.';
      return { reply: praise + ' ' + ask };
    };
    const ask = async end => { let r = null;
      if (Backend.speak && Core.S.me && !isGuest() && Core.hasTutor()) r = await Backend.speak({ learnerId: st.id, stage: lv, topic: `${C.unit.title}: ${s.title}`, goal, words, history: T.hist, end: !!end });
      if (r && r.via === 'ai') { T.ai = true; return r; }
      return null; };

    const wordsBox = el('div', { class: 'spwords' }), turnsBox = el('span', { class: 'spturn', id: 'spTurn' });
    const drawHead = () => { wordsBox.textContent = ''; words.forEach(w => wordsBox.append(el('span', { class: 'spw' + (T.used[w] ? ' on' : '') }, T.used[w] ? '✓ ' : '', en('span', {}, w)))); turnsBox.textContent = T.over ? 'Finished' : `Turn ${Math.min(T.n + 1, SPEAK_TURNS)} of ${SPEAK_TURNS}`; };
    const title = `Talk about: ${s.title}`, aim = [el('span', { class: 'hl' }, 'Try to use these words'), words.length ? wordsBox : el('p', { class: 'muted', style: 'margin:4px 0 0', 'data-notr': '' }, goal)];
    if (!quiet) m.append(el('section', { class: 'card sphead' }, el('p', { class: 'eyebrow', style: 'margin:0' }, `${Core.stageLabel()} · Unit ${Core.UNO} · Speaking ${s.id}`), el('h1', { style: 'margin:4px 0 10px' }, title),
      el('div', { class: 'lmeta' }, el('span', {}, `${SPEAK_TURNS} turns`), el('span', {}, 'About 5 minutes'), turnsBox), el('div', { class: 'lgoalbox' }, ...aim)));
    const chat = el('div', { class: 'spchat', id: 'spChat', 'aria-live': 'polite' }), partner = () => (T.ai ? 'Tutor Camday' : 'Practice partner');
    const input = el('input', { type: 'text', id: 'spInput', maxlength: 300, autocomplete: 'off', placeholder: 'Type your answer here', 'aria-label': 'Your answer' });
    const send = el('button', { class: 'btn' + (quiet && SR ? '' : ' primary'), type: 'button', id: 'spSend' }, 'Send', el('span', { class: 'arr' }, ' →'));   // Stages 7–9: the microphone is the one yellow thing
    const mic = SR ? el('button', { class: 'spmic', type: 'button', id: 'spMic', 'aria-label': 'Speak your answer', 'aria-pressed': 'false', html: (window.CamEmoji && CamEmoji.el('microphone', 30) || { outerHTML: '' }).outerHTML }) : null;
    const status = el('p', { class: 'spstatus muted', id: 'spStatus' }, SR ? 'Tap the microphone, speak, then stop. You can also type.' : 'This browser cannot listen. Type your answers, or open Camday in Chrome to speak.');
    const row = el('div', { class: 'sprow' }, mic, input, send);
    const room = el('section', { class: 'card sproom' }, quiet ? el('div', { class: 'sptop' }, el('h1', {}, title), turnsBox, '·', el('span', {}, 'About 5 minutes')) : null, chat, quiet ? el('div', { class: 'spaim' }, ...aim) : null, row, status,
      el('p', { class: 'muted small', style: 'margin:6px 0 0' }, 'Your browser turns your voice into text. Camday does not record or keep your voice. Do not share your full name, address or school.'));
    m.append(room);
    const bubble = (who, text, fix) => { const b = el('div', { class: 'spb ' + who }, el('small', {}, who === 'a' ? partner() : st.alias || 'You'), el('p', { 'data-notr': '' }, text),
      who === 'a' ? el('button', { type: 'button', class: 'sphear', 'aria-label': 'Hear it again', onclick: () => { drop(); QE.speak(text); } }, 'Hear again') : null);
      chat.append(b); if (fix) chat.append(el('div', { class: 'spfix' }, el('b', {}, 'A better way to say it: '), en('span', {}, fix.better))); chat.scrollTop = chat.scrollHeight; return b; };
    const typing = () => { const t = el('div', { class: 'spb a wait' }, el('small', {}, partner()), el('p', {}, '…')); chat.append(t); chat.scrollTop = chat.scrollHeight; return t; };
    const setBusy = on => { T.busy = on; send.disabled = on; input.disabled = on; if (mic) mic.disabled = on; };
    const tutorSay = (r) => { if (T.over) return; T.hist.push({ r: 'a', t: r.reply }); bubble('a', r.reply); try { QE.speak(r.reply); } catch (e) { } };
    async function finish() {
      T.over = true; drawHead(); row.hidden = true; status.hidden = true; const w = typing();
      const r = await ask(true); w.remove();
      const usedN = Object.keys(T.used).length, avg = T.lens.length ? T.lens.reduce((a, b) => a + b, 0) / T.lens.length : 0;
      const stars = r ? r.stars : (usedN >= Math.min(3, words.length) && avg >= (lv <= 3 ? 3 : 5) ? 3 : usedN >= 1 || avg >= 3 ? 2 : 1);
      const fixes = (r && r.fixes && r.fixes.length ? r.fixes : T.fixes).slice(0, 3);
      const prev = st.speak[s.id] || { n: 0, best: 0 }; st.speak[s.id] = { n: prev.n + 1, best: Math.max(prev.best, stars), at: Date.now() }; Core.persist();
      Backend.track('speak_done', { learner: st.id, unit: Core.UNIT, sec: sid, stars, ai: T.ai });
      room.append(el('div', { class: 'spsum', id: 'spSummary' }, el('span', { class: 'hl' }, 'Conversation finished'), el('h2', {}, el('span', { role: 'img', 'aria-label': `${stars} of 3 stars` }, '★'.repeat(stars) + '☆'.repeat(3 - stars)), ' ', el('span', {}, stars === 3 ? 'Excellent speaking' : stars === 2 ? 'Good speaking' : 'A good start')),
        el('p', {}, r && r.summary ? r.summary : `You answered ${T.lens.length} times and used ${usedN} of the ${words.length} lesson words.`),
        (r && r.good && r.good.length) ? el('ul', { class: 'spgood' }, ...r.good.map(x => el('li', {}, x))) : null,
        fixes.length ? el('div', { class: 'spfixes' }, el('b', {}, 'Say it better next time'), ...fixes.map(x => en('p', {}, el('s', {}, x.said), ' → ', el('b', {}, x.better)))) : null,
        left().length ? el('p', { class: 'muted' }, 'Words to try next time: ' + left().join(', ')) : null,
        el('div', { class: 'btnrow' }, el('button', { class: 'btn primary', type: 'button', id: 'spAgain', onclick: () => render() }, 'Talk again'), el('a', { class: 'btn', href: '#u-' + Core.UNO }, 'Back to the unit'))));
      if (quiet) { room.classList.add('over'); chat.scrollTop = chat.scrollHeight; landOn(room.querySelector('#spSummary h2')); }   // the words and the note make room for the result; the field that had the keyboard is gone
      confetti && stars === 3 && confetti();
    }
    async function say(text) {
      text = String(text || '').trim().slice(0, 300); if (!text || T.busy || T.over) return;
      input.value = ''; setBusy(true); markUsed(text); T.lens.push(text.split(/\s+/).length); T.n++;
      const mine = bubble('u', text); T.hist.push({ r: 'u', t: text }); drawHead();
      if (T.n >= SPEAK_TURNS) { setBusy(false); return finish(); }
      const w = typing(); const r = (await ask(false)) || script(text); w.remove();
      if (r.fix) { T.fixes.push(r.fix); mine.after(el('div', { class: 'spfix' }, el('b', {}, 'A better way to say it: '), en('span', {}, r.fix.better))); }
      tutorSay(r); setBusy(false); input.focus();
    }
    send.addEventListener('click', () => say(input.value)); input.addEventListener('keydown', e => { if (e.key === 'Enter') say(input.value); });
    // whoever has left the room is not heard any more, and no answer sounds on the next page; a hidden tab ends the listening, half a sentence is not sent (SPEAK-LEAVE-01)
    let drop = () => { }; const hide = () => { if (document.hidden) drop(); };
    document.addEventListener('visibilitychange', hide); window.addEventListener('hashchange', () => { document.removeEventListener('visibilitychange', hide); T.over = true; drop(); }, { once: true });
    if (mic) { let rec = null, on = false, since = 0; const ready = status.textContent;
      const stop = () => { if (on) status.textContent = ready; on = false; mic.classList.remove('on'); mic.setAttribute('aria-pressed', 'false'); try { rec && rec.stop(); } catch (e) { } };   // nobody listens any more, so the line does not say it either (SPEAK-LEAVE-02)
      mic.addEventListener('click', () => { if (on) { if (Date.now() - since > 400) stop(); return; }   // two quick taps are one, as at the other microphones (MIC-TAP-02)
        try { window.speechSynthesis && window.speechSynthesis.cancel(); rec = new SR(); rec.lang = 'en-GB'; rec.interimResults = true; rec.maxAlternatives = 1;
          let fin = '';
          rec.onresult = ev => { let txt = ''; for (let i = 0; i < ev.results.length; i++) { txt += ev.results[i][0].transcript; if (ev.results[i].isFinal) fin = txt; } input.value = txt; };
          rec.onerror = ev => { stop(); status.textContent = ev.error === 'not-allowed' ? 'The microphone is blocked. Allow it in your browser, or type your answer.' : 'I could not hear you. Try again, or type your answer.'; };
          rec.onend = () => { const v = (fin || input.value).trim(); stop(); if (v) say(v); };
          rec.start(); on = true; since = Date.now(); mic.classList.add('on'); mic.setAttribute('aria-pressed', 'true'); status.textContent = 'Listening… speak now, then tap the microphone to stop.';
        } catch (e) { status.textContent = 'The microphone did not start. Type your answer instead.'; } });
      drop = () => { if (!on) return; rec.onend = rec.onerror = rec.onresult = null; stop(); input.value = ''; }; }   // what was begun goes with the turn, or the next try would send it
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
  function focusOn(route, left, what, detail) { Focus.on = true; Focus.route = route; Focus.left = isGuest() ? () => 0 : left;   // a visitor only looks round, and finishing opens no next lesson: no reminder on the way out
    Focus.what = what; Focus.detail = detail || null; document.body.classList.add('focus-mode'); }
  // what is still to do, in words a young learner understands
  function leftText(what, n) { return what === 'lab' ? 'You have not finished the virtual lab yet.' : `You still have ${n} Easy question${n > 1 ? 's' : ''} to do.`; }
  // Leaving before the round is finished: a reminder, then the learner decides. Answers are already saved.
  let leaveAsk = null;
  function confirmLeave(to, done) {
    if (window.Primary) Primary.stop();   // nobody listens while the question stands (MIC-LEAVE-01)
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
    const quit = () => { T.stop(); if (Focus.route !== route) removeEventListener('hashchange', quit); }; addEventListener('hashchange', quit);   // Back only asks at first, and "Keep going" stays in the room: every Back closes it, not only the first one (BACK-TWICE-01)
    // background music (the app's own generated music), kept quiet under Puddle and the book recordings; it stops when the room is left
    const M = window.Islands && Islands.music, music = M && { get on() { return M.on; },
      toggle() { if (M.on) M.stop(); else if (M.start()) M.duck(true); setMusicPref(M.on); }, auto() { if (musicPref() && !M.on && M.start()) M.duck(true); } };
    T = CamTap.run(inner, items, { rec: q => { const r = st.items[q.id] = st.items[q.id] || { tries: 0 }; Core.banked(st, q.id, r); return r; }, seen: q => st.items[q.id], save: () => Core.persist(), answered: (q, n) => Backend.track('answer', { learner: st.id, unit: Core.UNIT, q: q.id, ok: true, try: n }), back: leave, music, finished: () => { if (!gram && journeyDue('unit')) leave(); },
      gram: gram && g ? { video: g.from != null ? () => gramVideo(s, g) : null, rule: g.name, ex: g.ex[0] || '', cards: (s.cards || []).filter(c => c.t == null).map(c => () => extraCard(c, Core.vstate(st, s.id))) } : null,
      toGram: !gram && g ? () => { T.stop(); focusOff(); document.querySelector('.tp-room') && document.querySelector('.tp-room').remove(); viewTapRoom(s, true); } : null });
  }
  // the question with its picture on one side, the answer and what is said about it on the other; a text or results of their own fill the first side, the question then stands with its answer. Side by side on a wide screen, unless a table needs the whole line
  function sides(card) {   // again when a card of a set is shown: only then its table can be measured
    const qb = card.querySelector(':scope > div > .qbody'), head = card.querySelector(':scope > .qhead2');
    if (qb && head) {
      const all = [...card.children].filter(x => x !== head), b = all.indexOf(qb.parentNode), cx = all.findIndex(x => x.matches('.qctx')), at = cx < 0 ? b : cx + 1, pic = [...qb.children].filter(x => x.matches('.fig,.qpic,.scalewrap,table'));
      card.append(el('div', { class: 'qask qbody' }, ...all.slice(0, at), ...pic), el('div', { class: 'qans' }, ...all.slice(at, b), head, ...all.slice(b))); card.classList.add('qsides'); if (pic.some(x => x.matches('.scene'))) card.classList.add('qscene');
    }
    if ([...card.querySelectorAll('.tablewrap')].some(t => t.scrollWidth > t.clientWidth + 1)) card.classList.remove('qsides', 'qscene');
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
      : [['req', 'Easy', '🟢', 'Core'], ['prac', 'Medium', '🟡', 'Practice'], ['rdq', 'Reading', '📖', 'Optional'], ['grq', 'Grammar', '🔤', 'Use of English'], ['adv', 'Hard', '🔴', 'Challenge'], ['ext', 'Extreme', '⚫', 'Extreme'], ['more', 'Extra', '🔵', Core.IS_ESL ? 'Optional' : 'More practice']]).filter(([k]) => L[k] && L[k].length);   // optional: does not count towards the next Stage (PracticeLevels.counts)
    const calm = Core.stageNo(Core.STAGE) > 6;   // Stages 7–9 of every subject (IS_PRIMARY knows Science only): squared-paper head, one yellow button, question and answer side by side (styles.css, .calm)
    const notDone = q => !(st.items[q.id] || {}).done, isCore = q => (four || calm && P.tab === 'req') && s.req.includes(q);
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
    const F = focusFrame('🎯', `${s.id} ${s.title}`, calm ? '' : 'Practice room · pick a level and any question');
    const leaveBtn = exitBtn('u-' + Core.UNO, () => { if (!coreLeft()) UI.fl[key] = null; });
    if (s.vocab && s.vocab.length && window.Primary) {   // the lesson's words, in a drawer inside the room
      const wb = Primary.wordBank(s); const fresh = !s.req.some(q => (st.items[q.id] || {}).tries);
      const drawer = el('div', { class: 'fwords' }, wb);
      const wbtn = el('button', { type: 'button', class: 'btn small fwbtn' + (fresh ? ' glow' : ''), id: 'wordsBtn', 'aria-expanded': 'false', onclick: () => { const o = drawer.classList.toggle('open'); wbtn.classList.remove('glow'); wbtn.setAttribute('aria-expanded', String(o)); QE.setTxt(wbtn, o ? '✕ Close words' : '📒 Words'); } }, '📒 Words');
      F.head.append(wbtn); F.head.after(drawer);
    }
    if (hasNotes()) F.head.append(el('button', { type: 'button', class: 'btn small fwbtn', id: 'reviewNotes', onclick: () => openReader(s.id) }, '📖 Notes'));
    if (s.pdf && s.pdf.length) F.head.append(el('button', { type: 'button', class: 'btn small fwbtn', id: 'reviewPdf', onclick: () => openBook(s) }, '📄 ', el('span', { class: 'flong' }, s.pdf[0].kind === 'revision' ? 'Revision note' : 'Review the PDF'), el('span', { class: 'fshort' }, 'PDF')));   // phones show the short label
    const repBtn = el('button', { type: 'button', class: 'btn small ghost fexit', id: 'reportQ', title: 'Report a problem with this question', 'aria-label': 'Report a problem with this question' }, '⚑');
    F.head.append(repBtn, leaveBtn);
    const levels = el('div', { class: 'flevels' + (LV.length > 4 ? ' lvmany' : ''), role: 'tablist' }); const strip = el('div', { class: 'fstrip' });
    F.prog.append(levels, strip);
    if (calm) { F.room.classList.add('calm'); F.room.prepend(el('div', { class: 'fband' }, F.head, levels)); }
    const list = () => L[P.tab];
    const drawTop = () => {
      levels.innerHTML = ''; strip.innerHTML = '';
      if (calm) { const p = lp(s); QE.setTxt(F.head.querySelector('.ftitle small'), `${p.requiredLeft.length ? '' : '✓ '}${p.requiredDone} of ${p.required} required questions done`); }
      LV.forEach(([k, name, dot, what]) => { const qs = L[k], d = qs.filter(q => !notDone(q)).length, need = four ? qs.some(q => isCore(q) && notDone(q)) : k === 'req' && d < qs.length;
        levels.append(el('button', { type: 'button', role: 'tab', class: 'flv lv-' + (four ? PK[k] : k) + (P.tab === k ? ' on' : ''), 'aria-selected': String(P.tab === k), id: 'lv-' + k, onclick: () => { P.tab = k; P.i = Math.max(0, qs.findIndex(notDone)); show(); } },
          el('span', { class: 'fdot', 'aria-hidden': 'true' }, dot), el('b', {}, name), el('small', {}, el('span', { class: 'flong' }, `${what} · `), `${d}/${qs.length}`), need ? el('i', { class: 'fneed', title: four ? 'Has required questions: they finish the lesson' : null }, calm ? 'required' : 'needed') : null)); });
      const qs = list(); const d = qs.filter(q => !notDone(q)).length;
      strip.append(el('div', { class: 'fpct' }, el('span', { style: `width:${Math.round(d / qs.length * 100)}%` })), el('small', { class: 'fpctn' }, `${Math.round(d / qs.length * 100)}%`),
        el('div', { class: 'fqs' }, ...qs.map((q, i) => { const r = st.items[q.id] || {};
          return el('button', { type: 'button', class: 'fq' + (i === P.i ? ' cur' : '') + (r.done ? (r.ok ? ' ok' : ' half') : r.tries ? ' bad' : '') + (isCore(q) && !r.done ? ' core' : ''), 'aria-label': `Question ${i + 1}${r.done ? ', done' : isCore(q) ? ', required to finish the lesson' : ''}`, onclick: () => { P.i = i; show(); } }, calm ? String(i + 1) : TR('Q' + (i + 1))); })));   // in its language at once: the row is measured below
      requestAnimationFrame(() => [strip.querySelector('.fq.cur'), levels.querySelector('.on')].forEach(c => { const w = c && c.parentElement; if (w) w.scrollLeft = c.offsetLeft - w.offsetLeft - (w.clientWidth - c.offsetWidth) / 2; }));   // the rows are drawn anew each time: bring the question and the level you are on back into view
      leaveBtn.title = coreLeft() ? `Leave the room (${coreLeft()} ${four ? 'required' : 'Easy'} questions still to do)` : 'Leave the practice room';
    };
    const levelDone = () => {
      const qs = list(); const k = P.tab; const right = qs.filter(q => (st.items[q.id] || {}).ok && (st.items[q.id] || {}).tries === 1).length;
      const i = C.sections.indexOf(s), nxt = C.sections[i + 1]; const exit = to => () => { focusOff(); UI.fl[key] = null; go(to); };
      const on = nxt && Core.secDone(st, s), best = !calm ? 'prac' : !on && (LV.find(([k2]) => k2 !== k && L[k2].some(q => notDone(q) && (s.req.includes(q) || !coreLeft()))) || [])[0];   // one yellow button: the level where required questions wait, or the next lesson
      const btns = []; LV.forEach(([k2, name]) => { if (k2 !== k && L[k2].some(notDone)) btns.push({ t: `Try ${name} ▶`, cls: k2 === best ? 'gold' : '', id: 'go-' + k2, on: () => { P.tab = k2; P.i = Math.max(0, L[k2].findIndex(notDone)); show(); } }); });
      if (s.lab) btns.push({ t: '🧪 Experiment room', id: 'toLab', on: exit('lab-' + R(s.id)) });
      if (on) btns.push({ t: `Next lesson ${nxt.id} →`, cls: calm ? 'gold' : 'primary', on: exit('v-' + R(nxt.id)) });
      if (!coreLeft()) btns.push({ t: 'Exit task', id: 'finishRoom', on: exit('u-' + Core.UNO) });
      const name = (LV.find(x => x[0] === k) || [])[1];
      focusDone(F, `${name} questions finished!`, `⭐ ${right} of ${qs.length} right first time. ${(four ? !coreLeft() : k === 'req') && nxt ? `Lesson ${nxt.id} is now open.` : ''}`, btns);
      if (window.Sfx) Sfx.play('xong-practice');
      drawTop(); xpTick(); refreshToc(); settle();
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
    const settle = () => { if (calm && !F.room.contains(document.activeElement)) landOn(F.body.querySelector('.qp,h2')); };   // Next and the numbers are drawn anew: the keyboard goes on at the question, not at the top of the page
    function show() {
      st.last = { route, tab: P.tab, idx: P.i }; Core.persist();
      drawTop(); F.body.innerHTML = ''; F.foot.innerHTML = '';
      const qs = list(); P.i = Math.min(Math.max(0, P.i), qs.length - 1); const q = qs[P.i]; const rec = st.items[q.id] = st.items[q.id] || { tries: 0 };
      let mark = () => {};
      if (P.tab === 'grq') { const g = gramOf(s); if (g) F.body.append(gramPanel(s, g, P.i === 0)); }
      if (P.tab === 'rdq') {   // the text stays above every reading question; the evidence paragraph lights up after an answer
        const X = s.rd, paras = en('ol', { class: 'rdtext' }, ...X.paras.map((p, i) => el('li', { 'data-n': i + 1 }, p)));
        mark = n => paras.querySelectorAll('li').forEach(li => li.classList.toggle('ev', +li.dataset.n === n));
        const nx = s.rdq.find(x => notDone(x) && x.ev);
        F.body.append(el('details', { class: 'card rdbox', id: 'rdText', open: '' }, el('summary', {}, en('b', {}, `📖 ${X.title}`), en('span', { class: 'muted' }, ` · ${X.genre}`)),
          P.i === 0 ? en('div', { class: 'rdbefore' }, el('p', {}, X.before.intro), el('ul', { class: 'rdwords' }, ...X.before.words.map(([w, d]) => el('li', {}, el('b', {}, w), ' – ' + d))), el('p', { class: 'rdq' }, '❓ ' + X.before.question)) : null,
          paras, en('p', { class: 'muted small' }, X.source),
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
      QE.practice(q, card, { num: P.i + 1, of: qs.length, level: lvI[1], levelKey: 'lv-' + (four ? PK[P.tab] : P.tab), rec, free: Core.banked(st, q.id, rec), seed: st.id, save: () => Core.persist(), onCheck: onCheck(card, q, rec), onDone: () => { rec.done = true; if (q.ev) mark(q.ev); P.sinceGame = (P.sinceGame || 0) + 1; Core.persist(); next.disabled = false; F.room.classList.remove('qtodo'); drawTop(); xpTick(); refreshToc(); setTimeout(() => next.scrollIntoView({ block: 'nearest', behavior: 'smooth' }), 150); } });
      F.room.classList.toggle('qtodo', !rec.done); if (calm) sides(card); settle();   // qtodo: on a phone the bar with Check stays in sight, later the one with Next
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
    roomBar(`${s.id} ${s.title} · Experiment room`, tocBtn('☰'));
    if (lock) { m.append(lockScreen(`The experiments for ${s.id} are locked`, lock.reason, [lock])); return; }
    st.last = { route: 'lab-' + R(sid) }; Core.persist();
    UI.labTab = UI.labTab || {};
    m.append(el('section', { class: 'card lessonhead' }, el('p', { class: 'eyebrow', style: 'margin:0' }, `${Core.stageLabel()} · Unit ${Core.UNO} · ${s.id}`), el('h1', { style: 'margin:4px 0 6px' }, `🧪 ${s.lab.title}`),
      el('p', { class: 'muted', style: 'margin:0' }, 'Work like a scientist: predict, change one thing, measure, record and conclude. Do the virtual lab here, then try the real experiment at home with an adult.')),
      Primary.labRoom(s, st, { tab: UI.labTab[sid] || 'v', setTab: k => { UI.labTab[sid] = k; render(); }, persist: () => { Core.persist(); xpTick(); refreshToc(); }, toast, onLeave: f => { labStop = f; } }));
  }
  async function viewExperiment() {   // the unit's one hands-on experiment (web/exp.js, its code in web/exp/); passing it opens the Unit Test
    const m = $main(), id = Core.unitId(Core.UNO);
    if (!(window.CamExp && CamExp.get(id))) return go('u-' + Core.UNO);
    let def; try { def = await CamExp.load(id); } catch (e) { m.append(el('div', { class: 'card' }, 'The experiment could not load. Check your connection and try again.')); return; }
    if (!def) return go('u-' + Core.UNO);
    if (location.hash !== '#xp' || !m.isConnected) return;   // moved on, or came back, while it loaded
    if (isGuest() && !Core.guestUnit(Core.UNO)) { m.append(guestWall('The experiment opens with an account')); return; }
    if (labStop) { try { labStop(); } catch (e) { } labStop = null; }
    roomBar('Unit experiment', tocBtn('☰'));
    if (readLock()) { m.append(guestWall('Opens with a plan')); return; }   // its guide film is closed at the gate too (TRY-RIGHT-01)
    st.last = { route: 'xp' }; Core.persist();
    const r = CamExp.room(Object.assign({ next: '#test' }, def), st.exp, rec => { st.exp = rec; Core.persist(); refreshToc(); });
    labStop = r.stop;
    m.append(el('section', { class: 'card xp-room' }, r));
    const bk = (await bookIndex())[id.replace(/^stage(\d+)-unit/, 's$1u')], xs = bk && bk.secs && bk.secs.experiment;   // the same experiment as a worksheet in the unit's lesson PDF
    if (xs && bk.pdf) r.querySelector('.xp-head').append(el('a', { class: 'btn small', id: 'xpSheet', href: `${bk.pdf}#page=${xs[0]}`, target: '_blank', rel: 'noopener' }, '🖨 Worksheet to print (PDF)'));
  }
  function viewGrammar(sid) {   // ESL: the lesson's grammar – its video part (from the lesson video), rule and examples, then its practice
    const s = Core.sec(sid), m = $main(), g = gramOf(s); if (!g) return go(s ? 'v-' + R(sid) : 'home');
    const lock = Core.secLock(st, s);
    if (g.kid && !lock && window.CamTap) return viewTapRoom(s, true);   // Stages 1–2: the grammar room – the video, then the grammar game
    roomBar(`Lesson ${s.id} · Grammar`, tocBtn('☰'));
    if (lock) { m.append(lockScreen(`Section ${s.id} is locked`, lock.reason, [lock])); return; }
    st.last = { route: 'gr-' + R(sid) }; Core.persist();
    const d = g.qs.filter(q => (st.items[q.id] || {}).done).length;
    m.append(el('section', { class: 'card', id: 'grammarCard' },
      calm() ? null : el('p', { class: 'eyebrow' }, `Grammar · Lesson ${s.id}`), en('h2', {}, g.name),
      g.from != null ? gramVideo(s, g) : el('p', { class: 'muted' }, 'The video for this lesson is being made. Read the rule and try the questions.'),
      g.rule ? en('p', { class: 'grrule' }, g.rule) : null,
      g.ex.length ? en('ul', {}, ...g.ex.map(x => el('li', {}, x))) : null,
      el('div', { class: 'btnrow' }, el('button', { class: 'btn big primary shine', type: 'button', id: 'practiceGrammar', onclick: () => { UI.grTab = sid; go('ex-' + R(sid)); } },
        d ? `Continue practice · ${d}/${g.qs.length}` : `Practise this grammar · ${g.qs.length} questions`, el('span', { class: 'arr' }, ' →')))));
  }
  function viewExercises(sid) {
    const s = Core.sec(sid), m = $main(); if (!s) return go('home'); const route = 'ex-' + R(sid);
    const lock = Core.secLock(st, s);
    if (lock || !Core.practiceOpen(st, s)) {
      roomBar(`${s.id} ${s.title} · Practice`);
      m.append(lock ? lockScreen(`Practice for section ${s.id} is locked`, lock.reason, [lock]) : lockScreen(`Practice for section ${s.id} is locked`, Core.isRead(s) ? 'Read the lesson and answer its check questions before you start the practice.' : 'Watch the whole video and answer its pause questions before you start the practice.', [Core.firstMissingIn(st, s)])); return;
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
        else solBody.append(el('b', { class: 'lex', style: 'font-size:18px' }, 'Worked solution'), ...(q.reason ? [el('p', { class: 'reason' }, QE.sentences(q.reason).join(' '))] : []), el('div', { class: 'banner ok', style: 'margin-top:8px;white-space:pre-line' }, el('b', {}, 'Answer: '), QE.answerText(q)));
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
      case 'mcq': case 'multi': if (q.fig && q.fig.kind && !q.ctx && !q.data) box.append(figHtml(q.fig.kind, q.fig)); box.append(el('ol', { class: 'abc' }, ...GradeCore.optOrder(q, 'p' + q.id).map(i => el('li', {}, '☐ ' + q.options[i].t)))); break;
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
    ft.replaceWith(foot(true)); out.dataset.pages = pno;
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
    ft.replaceWith(foot(true)); out.dataset.pages = out.children.length; return out;
  }
  async function viewWorksheet(sid) {
    const s = Core.sec(sid), m = $main(); if (!s) return go('home');   // m before the wait: a sheet that is ready after the learner has left must not land on the next page (LATE-PAPER-01)
    await Promise.all(wsQs(s).map(x => x.q.fig).filter(f => f && f.kind === 'vfig').map(f => AtomicFig.F.vfig.load(f.f)));   // video stills load first, so pages are measured with them in
    if (newDocs()) await CamDocs.ready();   // and the print fonts
    if (!m.isConnected) return;
    const lock = Core.secLock(st, s); if (lock && lock.paywall) { m.append(lockScreen(`Worksheet ${s.id} is locked`, lock.reason, [lock])); return; }
    const msg = el('span', { class: 'muted' }); const holder = el('div'); const ansBox = el('div', { class: 'ansbox' });
    const L = wsLearner(); const doc = `S${Core.STAGE}-U${Core.UNO}-W${s.id}`;
    UI.wsLv = UI.wsLv || {}; const lvl = UI.wsLv[sid] || '', four = PracticeLevels.applies(Core.STAGE);   // Full worksheet, or one level (Science and Maths 7–9)
    const draw = serial => { holder.innerHTML = ''; worksheetPages(s, Paper.copyInfo(doc + lvl, L, serial), holder, lvl); };
    const doPrint = () => { document.body.classList.remove('print-ans');
      st.prints = (st.prints || 0) + 1; if (!st.ws.includes(sid)) st.ws.push(sid); Core.persist();
      draw(st.prints); Backend.track('worksheet_print', { learner: st.id, unit: Core.UNIT, sec: sid, copy: st.prints });
      setTimeout(() => { try { window.print(); } catch (e) { msg.textContent = 'This browser blocked printing.'; } }, 80);
    };
    roomBar(`${s.id} ${s.title} · Worksheet`);
    const quiet = calm();
    m.append(
      el('section', { class: 'card noprint wsbar' + (quiet ? ' fband' : '') }, el('div', {}, el('h2', {}, `Worksheet ${s.id}`), el('p', { class: 'muted' }, 'Print it, or choose “Save as PDF” in the print window. Each copy carries your name, learner ID, the date and a copy number.'),
        four ? el('div', { class: quiet ? 'xtabs' : 'btnrow', role: 'tablist', id: 'wsLevels' }, ...[['', 'Full worksheet'], ...PracticeLevels.LEVELS.map(k => [k, PracticeLevels.NAME[k]])].map(([k, t]) => { const n = wsQs(s, k).length;
          return n ? el('button', { type: 'button', role: 'tab', class: 'chip' + (k === lvl ? ' on' : ''), 'aria-selected': String(k === lvl), id: 'wsLv-' + (k || 'all'), onclick: () => { UI.wsLv[sid] = k; render(); } }, quiet ? [el('b', {}, t), ' ', el('small', {}, n)] : `${t} · ${n}`) : null; })) : null),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn gold', type: 'button', id: 'printWs' }, '🖨 Print worksheet'), el('button', { class: 'btn', type: 'button', id: 'showAns' }, four ? '🔑 Answer key' : '🔑 Get the answers'),
          four ? el('button', { class: 'btn', type: 'button', id: 'showMs' }, '📘 Worked solutions & mark scheme') : null, msg)),
      holder, ansBox);
    m.querySelector('#printWs').onclick = doPrint;
    const showAns = full => {
      ansBox.innerHTML = ''; st.wsAns = st.wsAns || []; if (!st.wsAns.includes(sid)) st.wsAns.push(sid); Core.persist();
      Backend.track('worksheet_answers', { learner: st.id, unit: Core.UNIT, sec: sid });
      ansBox.append(el('section', { class: 'card noprint wsbar', id: 'ansBar' }, el('div', {}, el('h2', {}, `${full ? 'Worked solutions & mark scheme' : 'Answer key'} – Worksheet ${s.id}${lvl ? ' · ' + PracticeLevels.NAME[lvl] : ''}`), el('p', { class: 'muted' }, 'Mark your printed worksheet with a different coloured pen, then read the reasons for anything you got wrong.')),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn', type: 'button', id: 'printAns', onclick: () => { const c = document.body.classList; c.add('print-ans'); setTimeout(() => { try { window.print(); } catch (e) { } addEventListener('pointerdown', () => c.remove('print-ans'), { once: true, capture: true }); }, 60); } }, '🖨 Print / save as PDF'), el('button', { class: 'btn ghost', type: 'button', onclick: () => { ansBox.innerHTML = ''; } }, 'Hide answers'))));
      Paper.guard(ansBox, () => { }); wsAnswers(s, Paper.copyInfo(doc + lvl + (full ? '-M' : '-A'), L, st.prints || 0), ansBox, lvl, full);
      ansBox.querySelector('#ansBar').scrollIntoView({ behavior: 'smooth', block: 'start' });
    };
    const ask = full => () => modal('Get the answers?', el('p', {}, 'Answers are for checking your own work. Finish the worksheet first – looking at the answers before you try will not help you learn.'),
      [{ t: 'Not yet', cls: 'ghost' }, { t: 'I have finished – show the answers', cls: 'primary', on: () => showAns(full) }]);
    m.querySelector('#showAns').onclick = ask(!four); if (four) m.querySelector('#showMs').onclick = ask(true);   // other courses: one answers page, with its reasons
    draw(st.prints || 0); Paper.guard(holder, doPrint);
  }

  /* ---------- unit test ---------- */
  function viewRemedial() {
    const m = $main(); const a = Core.lastAttempt(st);
    if (Core.unitLock()) { m.append(testLock()); return; }   // the questions are not on this page then: none may be written down as gone (PLAN-MARKS-01)
    if (!a || !a.remed) { m.append(band({ small: `Unit ${Core.UNO} · ${C.unit.title}`, title: 'Review questions' }), el('section', { class: 'card' }, el('p', { style: 'margin:0' }, 'No review questions have been set yet.'))); return; }
    a.remed.forEach(id => { if (!findQ(id)) { const k = Core.remKey(a, id); st.rem[k] = Object.assign(st.rem[k] || { tries: 0 }, { done: true, gone: true }); } });   // a question no longer in the course never blocks the retake
    st.last = { route: 'remedial' }; Core.persist(); const ts = Core.testState(st);
    const n = a.remed.length, fill = el('i'), count = el('b', { id: 'remCount' }), tally = () => { const k = n - Core.remLeft(st, a).length; count.textContent = `${k}/${n}`; fill.style.width = k / n * 100 + '%'; }; tally();
    m.append(band({ id: 'remHead', small: `Unit ${Core.UNO} · ${C.unit.title}`, title: 'Review questions', sub: 'Chosen from the goals where you lost marks. Finish them all to open the next paper.',
      mid: [el('div', { class: 'bd-prog' }, el('div', { class: 'pbar' }, fill), count)],
      act: ts.state === 'ready' ? el('a', { class: 'btn gold', href: '#test', id: 'goRetake' }, `Take the equivalent paper (Paper ${ts.form})`) : null }));
    const ids = a.remed.filter(findQ), rec = id => { const k = Core.remKey(a, id); return st.rem[k] = st.rem[k] || { tries: 0 }; };
    oneByOne(m, ids.map(findQ), (q, card, i, seen) => { const r = rec(ids[i]); card.append(el('p', { class: 'muted' }, objT(q.obj)));
      QE.practice(q, card, { rec: r, free: true, onCheck: onCheck(card, q, r), seed: st.id + 'r' + a.n, save: () => Core.persist(), onDone: () => { r.done = true; Core.persist(); if (!Core.remLeft(st, a).length) return render(); tally(); seen(); } }); },
      i => (rec(ids[i]).done ? (rec(ids[i]).ok ? 'ok' : 'half') : ''));
  }
  // retired = questions replaced in a content revision, kept only so review lists made before the revision still open
  // reserve = questions taken out of Practice (never shown there), kept so past answers and review lists still find their question
  function findQ(id) { for (const s of C.sections) for (const q of s.req.concat(s.prac, s.adv, s.more || [], s.ext || [], s.reserve || [], s.stops.map(x => (x.look && !x.look.fig ? Object.assign({ ctx: x.look.t }, x.q) : x.q)), s.retired || [])) if (q.id === id) return q; return null; }   // away from the film a question about the reading brings its paragraph
  const allQs = past => C.sections.flatMap(s => s.req.concat(s.prac, s.adv, s.more || [], s.ext || [], past ? s.reserve || [] : [])).filter(q => !SC.oneAnswer(q));   // past: with reserve, for a learner's history and counts; "say it" and "spell it" only stand in the tap room

  /* ---------- drills: wrong answers / by topic ---------- */
  function startDrill(title, qs, ns) { UI.drill = { title, ids: qs.map(q => q.id), ns }; go('drill'); }
  function viewDrill() {
    const m = $main(); const d = UI.drill; if (!d) return go('profile');
    const ids = d.ids.filter(findQ); m.append(band({ id: 'drillHead', title: d.title, sub: 'Extra practice: it never changes the marks you already have.' })); if (!ids.length) { m.append(el('p', {}, 'No questions here.')); return; }
    const goes = Core.openDrill(st, d.ns, ids);
    oneByOne(m, ids.map(findQ), (q, card, i, seen) => { const { rec, free } = goes[i];
      QE.practice(q, card, { rec, free, onCheck: onCheck(card, q, rec), seed: st.id + d.ns, save: () => Core.persist(), onDone: () => { if (rec.ok && rec.tries === 1) { (st.mastered = st.mastered || {})[ids[i]] = true; } Core.persist(); seen(); } }); },
      i => { const r = goes[i].rec; return !r.done ? '' : r.ok && r.tries === 1 ? 'ok' : 'half'; });
    m.append(el('p', { class: 'muted drillnote' }, `${document.body.classList.contains('plain') ? '' : 'XP comes only the first time you answer a question. '}A question that is right first time leaves your “wrong answers” list; any other opens again for a new try.`));
  }
  // a pause question goes by its own record (lesson and pause), not by its code: until 24 Dec 2026 two lessons could share a code, and a mistake in one named both
  // with no record of its own, the shared mark counts only if no other lesson of the unit was the one that went wrong at a pause of that name
  const wrongList = () => { const own = (s, x) => ((st.video[s.id] || {}).stops || {})[x.id], bad = (q, rec) => (rec ? rec.done && rec.everWrong : (st.items[q.id] || {}).everWrong || st.stopsWrong[q.id]) && !(st.mastered || {})[q.id];
    return allQs(true).filter(q => bad(q)).concat(C.sections.flatMap(s => s.stops.filter(x => bad(x.q, own(s, x) || (C.sections.some(o => (own(o, x) || {}).everWrong) ? {} : null))).map(x => x.q))); };

  /* ---------- profile ---------- */
  function viewTopic() {
    const m = $main(); if (bankLocked(m)) return; pageHero('Revise by topic', 'Choose a learning objective and practise it.');
    const next = calm() && Object.keys(C.objectives).find(o => allQs().some(q => q.obj === o && !(st.items[q.id] || {}).done));   // Stages 7–9: the first topic with open questions has the yellow button
    Object.keys(C.objectives).forEach(o => {
      const qs = allQs(true).filter(q => q.obj === o); const tried = qs.filter(q => st.items[q.id] && st.items[q.id].done); const okc = tried.filter(q => st.items[q.id].ok).length;
      const sg = C.segments[o], s = Core.sec(sg[0]);
      m.append(el('section', { class: 'card topic' }, el('span', { class: 'u4num' }, s.id), el('div', {}, en('b', {}, C.objectives[o].t), el('small', {}, `${qs.length} questions · ${tried.length} done · ${okc} correct`)),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn small', type: 'button', onclick: () => go('v-' + R(s.id), { seek: { sec: s.id, from: sg[1], to: sg[2] } }) }, `▶ Video ${fullT(s, sg[1])}–${fullT(s, sg[2])}`), el('button', { class: 'btn small ' + (o === next ? 'gold' : 'primary'), type: 'button', onclick: () => startDrill(`Revise topic ${o}`, qs.filter(q => !q.adv).slice(0, 10), 'topic' + o) }, 'Practise 10 questions'))));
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
        g.fillStyle = '#FFFFFF'; g.textAlign = 'center'; g.font = '700 26px Outfit, Figtree, Arial'; g.fillText('CAMDAY', sx, sy - 8); g.font = '600 20px Figtree, Arial'; g.fillText(`STAGE ${Core.stageNo(Core.STAGE)}`, sx, sy + 22); g.font = '22px Figtree'; g.fillText('★ ★ ★', sx, sy + 50);
        // signature + date + code
        g.strokeStyle = NAVY; g.lineWidth = 2; g.beginPath(); g.moveTo(W - 560, 1010); g.lineTo(W - 190, 1010); g.stroke();
        g.textAlign = 'center'; g.fillStyle = NAVY; g.font = 'italic 40px Georgia, serif'; g.fillText('The Camday teaching team', W - 375, 995);
        g.font = '24px Figtree, Arial'; g.fillStyle = '#52627A'; g.fillText('Camday', W - 375, 1045);
        g.textAlign = 'center'; g.fillStyle = NAVY; g.font = '600 24px Figtree, Arial'; g.fillText(`Awarded ${c.date}`, W / 2 - 60, 985); g.fillText(`Code ${c.code}`, W / 2 - 60, 1022);
        g.font = '20px Figtree, Arial'; g.fillStyle = '#6B7A90'; g.fillText('Check it at Camday → “Verify a certificate”.', W / 2 - 60, 1060);
        g.fillText(`Camday courses follow the Cambridge ${Core.levelName(Core.STAGE)} ${Core.IS_ESL ? 'English as a Second Language' : Core.IS_MATHS ? 'Mathematics' : 'Science'} framework. This is a Camday certificate, not a Cambridge qualification.`, W / 2, 1142);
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
  const eoyText = E => !Core.IS_ESL && Core.levelOf(Core.STAGE) < 3 ? 'End of Year (Progress Check): papers to print, each with an answer key. They are not part of the certificate.' : Core.IS_ESL ? (E.paper ? `End of Year (Progress Check): your best paper is ${E.paper.pct}%. You have sat ${E.sat} paper${E.sat > 1 ? 's' : ''}.` : 'End of Year: sit a Progress Check paper when you are ready. Your best one is shown on your certificate.')
    : E.set ? `End of Year (Progress Check): best complete set ${E.set.pct}% (${E.set.tier}). ${E.complete} complete set${E.complete > 1 ? 's' : ''} and ${E.sat} paper${E.sat > 1 ? 's' : ''} sat; best single paper ${E.paper.pct}% (${E.paper.tier}).`
    : E.paper ? `End of Year (Progress Check): best single paper ${E.paper.pct}% (${E.paper.tier}). Sit Paper 1 and Paper 2 of one set for a complete-set result.` : 'End of Year: sit Progress Check papers when you are ready. They are shown on your certificate; you do not need all of them.';
  async function viewCert() {
    const m = $main();
    await Core.refreshFinal().catch(() => { });
    let cert = null; try { cert = await Core.certificate(st); } catch (e) { cert = null; }
    const E = PaperCore.eoy(await pcList(), await pcMine()), eoyP = el('p', { class: 'muted', id: 'certEoy' }, eoyText(E));
    const passedU = Object.keys(st.results || {}).filter(k => k.startsWith(`stage${Core.STAGE}-unit`)).length;
    if (!cert) {
      const items = [], needU = Core.unitCount();
      if (calm()) m.append(band({ id: 'certHead', title: `Your Cambridge ${Core.stageLabel()} certificate`, sub: 'Pass every Unit Test to earn this certificate', act: el('a', { class: 'btn gold', href: '#tests' }, 'See the Unit Tests'),
        mid: [el('p', { class: 'bd-facts' }, `Unit Tests passed: ${passedU} of ${needU}`), el('div', { class: 'pbar' }, el('i', { style: `width:${Math.round(passedU / needU * 100)}%` }))] }), eoyP);
      else if (passedU < needU) items.push({ what: `pass every Unit Test (${needU}) – ${passedU} so far`, route: 'tests' });
      if (!calm()) m.append(lockScreen(`Your Cambridge ${Core.stageLabel()} certificate`, `Each subject has its own certificate for each stage. It is awarded when you have passed every Unit Test of Cambridge ${Core.stageLabel()}. Here is what is left:`, items), eoyP);
      const img = el('img', { class: 'certimg', alt: `Preview of the Cambridge ${Core.stageName(Core.STAGE)} certificate` }); m.append(el('section', { class: 'card certwrap' }, img));
      drawCert({ name: st.name, code: `AE-${Core.IS_ESL ? 'E' + Core.stageNo(Core.STAGE) : Core.IS_MATHS ? 'M' + Core.stageNo(Core.STAGE) : 'S' + Core.STAGE}-XXXX-XXXXXXXX`, date: '—', ...certStats(E) }, true).then(cv => { img.src = cv.toDataURL('image/png'); });
      return;
    }
    const c = { name: cert.name, code: cert.code, date: new Date(cert.date).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' }), ...certStats(E) };
    const img = el('img', { class: 'certimg', alt: `Certificate for ${c.name}, code ${c.code}` }); const msg = el('span', { class: 'muted' });
    const dl = el('button', { class: 'btn primary', type: 'button', id: 'dlCert', onclick: async () => { const cv = await drawCert(c); const j = cv.toDataURL('image/jpeg', 0.92); const bytes = Uint8Array.from(atob(j.split(',')[1]), x => x.charCodeAt(0)); const pdf = Core.jpegPdf(bytes, cv.width, cv.height, 842, 595); const r = await Core.saveFile(`Atomic_Certificate_${c.code}.pdf`, new Blob([pdf], { type: 'application/pdf' })); msg.textContent = r === 'saved' ? 'Downloaded.' : r === 'declined' ? 'Download cancelled.' : 'Could not download.'; } }, '⬇ Download PDF'), code = [el('p', {}, 'Certificate code: ', el('b', { id: 'certCode' }, c.code), ' · Awarded: ' + c.date), el('p', { class: 'muted' }, 'Anyone can check this certificate at ', el('a', { href: '#verify' }, 'Verify a certificate'), ' using the code.')];
    if (calm()) m.append(band({ id: 'certHead', title: `Your Cambridge ${Core.stageLabel()} certificate`, mid: [el('div', {}, ...code)], act: el('div', {}, dl, msg) }), eoyP, el('section', { class: 'card certwrap' }, img));
    else m.append(el('section', { class: 'card certwrap' }, el('h2', {}, `🎓 Your Cambridge ${Core.stageName(Core.STAGE)} certificate`), ...code, eoyP, img, el('div', { class: 'btnrow' }, dl, msg)));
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
  const ageOf = n => `Ages ${n === 1 ? 4 : n + 4}–${n + 5}`;   // Cambridge Stage n is the school year for ages n+4 to n+5; Stage 1 is for children of 4, too (owner, 1 Jan 2027)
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
    const see = el('a', { class: 'btn small' + (now ? ' gold' : ''), href: '#stage-' + c.stage }, state === 'soon' ? 'See details' : state === 'locked' ? 'See the stage' : state === 'enrol' ? 'Open the course' : now ? 'Continue' : 'Open');
    // on a phone and an iPad held upright a stage is one line until it is pressed (.cclv lies over that line); on a wide screen everything stands beside it
    const press = el('button', { type: 'button', class: 'cclv', 'aria-expanded': String(!!now), onclick: () => press.setAttribute('aria-expanded', String(card.classList.toggle('open'))) }, el('span', { class: 'sr-only' }, 'Stage ', el('b', {}, String(n))));
    const card = el('article', { class: 'ccard ' + state + (now ? ' now open' : ''), id: 'stageCard' + c.stage },
      dpic('ccpic' + (n > 6 ? ' sq' : ''), Islands.scene(c.stage, n > 6 ? castOf(n)[Math.floor(c.stage / 10)] : '')),
      el('div', { class: 'ccname' }, el('h3', {}, `Stage ${n}`), el('span', { class: 'ccage' }, ageOf(n)), tag ? el('span', { class: 'cctag' }, tag) : null), press,
      el('p', { class: 'ccabout' }, now ? `${Core.unitCount()} units, about ${estH(Core.INDEX.est || 0)} of learning, Unit Tests, Progress Check papers${[6, 9].includes(Core.levelOf(Core.STAGE)) ? ', Checkpoint papers' : ''} and a certificate.` : c.about || ''),
      el('div', { class: 'ccfoot' }, isStage && !Core.S.me ? el('button', { type: 'button', class: 'cclink', 'data-free': c.stage, onclick: () => openPreview(c.stage, '3.1') }, 'Unit 3 free') : null,
        state === 'enrol' ? el('a', { class: 'cclink', href: '#checkout-' + c.stage }, `Enrol for ${cardPrice()}`) : null, see));
    return card;
  }
  async function viewCourses(subject) {
    const m = $main(); const K = await loadCatalog(); if (!K) { m.append(el('p', {}, 'Could not load the courses.')); return; }
    subject = subject || 'science'; const S0 = K.subjects.find(x => x.id === subject) || K.subjects[0];
    const LV = K.levels.filter(L => L.id === 'primary' || L.id === 'lsec');   // for now Camday teaches Stages 1–9 only (no IGCSE or A Level)
    const list = K.courses.filter(c => c.subject === S0.id && c.stage && LV.some(L => L.id === c.level)), num = c => c.badge || c.stage;
    const lo = Math.min(...list.map(num)), hi = Math.max(...list.map(num)), name = S0.id === 'esl' ? 'English as a Second Language' : S0.name, h = (CAST[S0.id] || {}).host;
    const w = document.getElementById('wrap'); w.classList.add('landing');
    const codes = LV.map(L => { const cs = list.filter(c => c.level === L.id); return cs.length ? `${L.name} (${[...new Set(cs.map(c => c.code))].join(', ')})` : null; }).filter(Boolean);
    // the head is the squared paper of this subject; the open tab belongs to the white page under it
    w.before(el('section', { class: 'chero', style: `--sc:${S0.color}` }, el('div', { class: 'chero-in' },
      el('div', { class: 'chero-txt' }, el('h1', {}, `Cambridge ${name}`),
        el('p', { class: 'chero-sub' }, `Stages ${lo} to ${hi}, for ages ${lo === 1 ? 4 : lo + 4} to ${hi + 5}. Each stage is one school year. You choose a 6-month or 1-year plan and study one stage at a time.`)),
      el('nav', { class: 'subjtabs', role: 'tablist', 'aria-label': 'Subjects' }, ...K.subjects.map(x => el('a', { role: 'tab', class: 'subjtab' + (x.id === S0.id ? ' on' : ''), 'aria-selected': String(x.id === S0.id), href: '#courses-' + x.id, style: `--sc:${x.color}` }, el('i', { 'aria-hidden': 'true' }), x.name))),
      h && window.Art && Art.has(h) ? el('div', { class: 'chost' }, el('p', { class: 'chost-bub' }, { science: 'Hello, explorer! Pick your stage and let’s find out how the world works.', maths: 'Hi! Every stage builds on the one before. Where shall we start?', esl: 'Hello! Read, listen, speak and write — one stage at a time.' }[S0.id]), dpic('chost-who', Art.svg(h, 96, ''))) : null)));
    LV.forEach(L => {
      const cs = list.filter(c => c.level === L.id); if (!cs.length) return;
      m.append(el('section', { class: 'lvlgroup' }, el('header', { class: 'lvlhead' }, el('h2', {}, L.name), el('p', {}, `${L.ages.replace(/^a/, 'A')}, Cambridge syllabus ${[...new Set(cs.map(c => c.code))].join(', ')}`)), el('div', { class: 'ccgrid' }, ...cs.map(c => courseCard(c, S0)))));
    });
    // what every unit of a stage has, in the order the learner meets it: once, under the list
    const STEPS = [['learn', 'Learn', 'A short lesson with pictures that stops to ask you questions.'], ['practice', 'Practice', 'Questions for every topic, marked straight away with hints.'],
      ['worksheet', 'Print a worksheet', 'Practice on paper from Stage 3, the way school tests are written.'], ['test', 'Take the Unit Test', 'A timed test in the exam room, then a certificate for the stage.']];
    m.append(el('section', { class: 'card csteps', style: `--sc:${S0.color}` }, el('h2', {}, 'How each unit works'),
      el('p', { class: 'cfit' }, el('b', {}, 'Supports the Cambridge curriculum your school teaches. '), `Every unit follows the ${codes.join(` ${TR('and')} `)} curriculum framework, stage by stage, so it fits alongside lessons at school.`),
      el('ol', {}, ...STEPS.map(([k, t, d]) => el('li', {}, el('div', { class: 'cstep-art', html: CourseArt.step(k) }), el('b', {}, t), el('span', {}, d))))));
  }
  function viewLevel() { return viewCourses('science'); }
  async function viewCourse(id) {
    const m = $main(); const K = await loadCatalog(); const c = K && K.courses.find(x => x.id === id); if (!c) return go('courses');
    if (c.status !== 'soon' && c.stage) return go('stage-' + c.stage);
    const S0 = K.subjects.find(x => x.id === c.subject), L = K.levels.find(x => x.id === c.level);
    pageHero(c.title, c.about || `${L.name} ${S0.name}.`, null, (CAST[S0.id] || {}).host);
    m.append(el('nav', { class: 'crumb2' }, el('a', { href: '#courses-' + S0.id }, S0.name), ' › ', L.short, ' › ', c.title));
    const box = el('section', { class: 'card', style: 'display:flex;flex-direction:column;gap:14px' }, el('div', { class: 'cphead' }, subjTag(S0), el('span', { class: 'status todo' }, 'Coming soon')),
      el('p', { style: 'margin:0' }, `This course is being written by the Camday teaching team. It will work like Cambridge ${Core.stageLabel()}: short lesson videos with pause questions, practice for every topic, print-only worksheets, timed Unit Tests in the exam room and a certificate.`));
    if (c.strands) box.append(el('div', {}, el('b', {}, 'Curriculum strands'), el('div', { class: 'chips' }, ...c.strands.map(x => el('span', { class: 'chip' }, x)))));
    if (c.exams) box.append(el('div', {}, el('b', {}, 'Checkpoint: the test at the end of Stage 9'), el('ul', { style: 'margin:6px 0 0' }, ...c.exams.map(e => el('li', {}, el('b', {}, `${S0.name} ${e.code}`), ` · ${e.name} · ${e.minutes} minutes · ${e.marks} marks · ${e.note}`)))));
    const msg = el('span', { class: 'muted' });
    box.append(el('div', { class: 'btnrow' }, st && !isGuest() ? el('button', { class: 'btn gold', type: 'button', id: 'notifyMe', onclick: () => { Backend.track('course_interest', { learner: st.id, course: c.id }); QE.setTxt(msg, '✓ Thank you – we will tell you when it opens.'); } }, '🔔 Tell me when it opens') : null, el('a', { class: 'btn', href: '#courses-' + S0.id }, 'All ' + S0.name + ' courses'), msg));
    m.append(box);
  }
  // what a visitor may open on a course page: the whole of Unit 3 (GUEST-UNIT-01); in its table each unit says what opens it
  const freeNow = () => el('section', { class: 'card freenow', id: 'freeNow' }, el('div', {}, el('h2', {}, 'Free now, no account'), el('p', {}, `The whole of Unit ${GUEST_UNIT} is open. A free account opens the whole of Units ${FREE_TWO}, a plan opens every unit.`)),
    el('div', { class: 'btnrow' }, ...Core.INDEX.units.filter(u => u.ready && Core.guestUnit(u.n)).map(u => el('a', { class: 'btn', href: '#u-' + u.n }, `Unit ${u.n} · ${u.t}`))));
  const openUnit = n => (isGuest() ? Core.guestUnit : Core.freeUnit)(n), opensWith = n => (isGuest() && Core.freeUnit(n) ? 'With a free account' : 'With a plan');   // for a visitor and for the free plan
  const freeUnit = n => !isGuest() && !Core.freeMode() ? null : openUnit(n) ? el('span', { class: 'status done' }, 'Free') : el('span', { class: 'status todo' }, opensWith(n));
  // an account without a plan: what is open now, and the way to pay for the rest, with this course already chosen
  const payAll = (cls = 'btn gold') => el('a', { class: cls, href: '#plans', onclick: () => { if (!Core.enrolled(Core.STAGE)) UI.wiz = Object.assign(UI.wiz || {}, { keys: [Core.STAGE] }); } }, 'Pay now');
  const tryNow = (id = 'tryNow') => el('section', { class: 'card freenow', id }, el('div', {}, el('h2', {}, `Units ${FREE_TWO} are open`), el('p', {}, 'A plan opens every unit.')),
    el('div', { class: 'btnrow' }, ...Core.PREVIEW.filter(Core.unitReady).map(n => el('a', { class: 'btn', href: '#u-' + n }, `Unit ${n}`)), payAll()));
  const openNow = () => (isGuest() ? freeNow() : Core.freeMode() ? tryNow() : '');
  const unitStatus = (n, res, sec) => isGuest() && freeUnit(n) || (res ? el('span', { class: 'status done' }, `✓ ${res.pct.toFixed(0)}%`) : sec ? el('span', { class: 'status cur' }, 'In progress') : freeUnit(n) || el('span', { class: 'status todo' }, 'Not started'));
  async function viewStage(g) {
    const m = $main();
    if (g !== Core.STAGE && Core.stageLocked(g)) { stageSoon(g); return; }
    if (g !== Core.STAGE && isGuest()) {   // a visitor browses any course freely: its Unit 3 stands first, the rest shows locked
      await Loading.overlay(`Opening Cambridge ${Core.stageLabel(g)}`, Core.switchStage(g)); C = Core.C; st = Core.cur(); Core.setGuestSec(TestRules.GUEST_UNITS[0] + '.1'); return render();   // it does not come: render() says so, with "Try again"
    }
    if (g !== Core.STAGE && (Core.enrolled(g) || Core.S.tester)) {   // an enrolled stage (or any stage for a tester account): open it
      const r = await fetch(`content/stage${g}.json`); if (!r.ok) throw new Error('content');
      if ((await r.json()).units.some(u => u.ready)) { await Loading.overlay(`Opening Cambridge ${Core.stageLabel(g)}`, Core.switchStage(g)); C = Core.C; st = Core.cur(); return render(); }
    }
    if (g !== Core.STAGE) {
      pageHero(`Cambridge ${Core.stageName(g)}`, Core.enrolled(g) ? `You are enrolled in Cambridge ${Core.stageName(g)}.` : `Cambridge ${Core.stageName(g)} is a separate course.`);
      m.append(crumbs(`Cambridge ${Core.stageName(g)}`));
      if (!Core.enrolled(g)) { m.append(await buyOrLockCard(g)); return; }
      m.append(el('section', { class: 'card done' }, el('h2', {}, `✓ Enrolled in Cambridge ${Core.stageName(g)}`), el('p', {}, `The Cambridge ${Core.stageName(g)} units open here as soon as they have been reviewed. You will get a notification.`), el('a', { class: 'btn small', href: `#stage-${Core.STAGE}` }, `Back to Cambridge ${Core.stageName(Core.STAGE)}`)));
      return;
    }
    if (window.Islands && Islands.world(Core.STAGE)) return viewIslands(m);   // the world map of Science 1–6, Maths 1–6 and English 2–6
    if (window.Islands && Islands.music.on) Islands.music.stop();   // no world here: the map music must not follow the learner
    const passedN = Object.keys(st.results || {}).filter(k => k.startsWith(`stage${Core.STAGE}-unit`)).length, nx = Core.nextActivity(st);
    const est = Math.ceil((Core.INDEX.est || 0) / 60), mins = Core.totalSeconds();
    m.append(band({ id: 'stageBand', title: `Cambridge ${Core.stageLabel()}`, sub: el('span', { class: 'bd-facts' }, el('span', {}, `About ${est} hours.`), ' ', mins >= 60 ? el('span', {}, `You have studied ${hrs(mins)}.`) : null, ' ', el('span', {}, isGuest() ? `${Core.unitCount()} units` : `${passedN} of ${Core.unitCount()} units passed.`)),
      act: el('button', { type: 'button', class: 'btn gold', id: 'stageNext', onclick: () => goNext(nx) }, stepName(nx)) }), openNow(), unitTiles(), fold('Course details: every unit, time and Unit Test result', null, await stageTable()));
    m.querySelectorAll('.freenow .btn').forEach(b => b.classList.remove('gold'));   // yellow is the one thing to do next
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
          free: isGuest() ? (openUnit(u.n) ? TR('Free') : '') : Core.freeMode() && Core.canOpen(s.id) ? ' ' : '', home: !!((us.video || {})[s.id] || {}).home, q: (((s.stops || [])[0] || {}).q || {}).prompt || '', obj: objs[0] || '', objs, vocab: s.vocab || [] };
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
    const per = innerWidth < 700 ? 2 : innerWidth < 1100 ? 4 : 6;   // islands to a row
    const sea = el('section', { class: 'isle-sea' + (T.pat === 'stars' ? ' night' : ''), id: 'isleMap', 'aria-label': `Map of ${W.title}, one unit at a time` }); sea.innerHTML = Islands.map(W, units, per === 2, treasure, TR, per);
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches, svg = sea.querySelector('svg'), win = JSON.parse(svg.dataset.win); let on = null, trip = 0;
    // the page looks at one group of the map and sails from group to group (the whole map was fourteen phone screens long, MAP-LONG-01)
    function show(n) {
      n = String(n); if (on === n) return; const [, y0, w, h0] = svg.getAttribute('viewBox').split(' ').map(Number), [y1, h1] = win[n], my = ++trip, first = on === null; on = n;
      const seen = all => sea.querySelectorAll('.isle').forEach(g => { g.style.visibility = all || String(g.id === 'treasure' ? 'end' : g.dataset.test || g.id.split('-')[1]) === n ? '' : 'hidden'; });   // the keyboard stays in the group on the screen
      const put = k => { svg.setAttribute('viewBox', `0 ${y0 + (y1 - y0) * k} ${w} ${h0 + (h1 - h0) * k}`); if (k === 1) seen(); }, t0 = performance.now(), sailOn = t => { if (my !== trip) return; const k = Math.min(1, Math.max(0, t - t0) / 600); put(k * (2 - k)); if (k < 1) requestAnimationFrame(sailOn); };
      if (first || still) put(1); else { seen(true); requestAnimationFrame(sailOn); }
      chips.querySelectorAll('.chip').forEach(b => { const me = b.dataset.group === n; b.classList.toggle('on', me); b.setAttribute('aria-pressed', String(me)); });
    }
    // brings a place of the map on the screen: first its group, then the place itself
    const centre = (sel, how) => { const g = sea.querySelector(sel); if (!g) return; const y = +(/translate\([-\d.]+[ ,]+([-\d.]+)\)/.exec(g.getAttribute('transform')) || [])[1], n = Object.keys(win).find(k => y >= win[k][0] && y <= win[k][0] + win[k][1]); if (n) show(n); g.scrollIntoView({ block: 'center', behavior: how || (still ? 'auto' : 'smooth') }); };
    const notes = all.filter(l => l.mission ? l.g && l.g.note : l.stars >= 1), won = all.filter(l => l.stars >= 3), homes = all.filter(l => l.home), hasHome = all.some(l => I(l).home);
    const musicBtn = el('button', { type: 'button', class: 'btn small', id: 'isleMusic', onclick: () => { if (Islands.music.on) Islands.music.stop(); else Islands.music.start(); setMusicPref(Islands.music.on); drawMusic(); } });
    const drawMusic = () => { musicBtn.textContent = Islands.music.on ? '🔊 Music on' : '🔈 Music off'; musicBtn.setAttribute('aria-pressed', String(Islands.music.on)); }; drawMusic();
    const [series, place] = W.title.split(': '), speech = el('div', { class: 'ih-say', 'aria-live': 'polite' });
    const head = band({ small: series, title: place, sub: [el('b', {}, `★ ${got}`), ` of ${all.length * 3} stars`], mid: [speech],
      act: here && !treasure.claimed ? el('button', { class: 'btn gold', type: 'button', id: 'isleContinue', onclick: () => sail(here) }, `${here.stars ? 'Continue' : 'Start'}: ${here.id} ${I(here).label}`) : null });
    const tools = el('nav', { class: 'isle-tools', 'aria-label': 'Your explorer’s kit' },
        el('button', { type: 'button', class: 'btn small', id: 'isleNotebook', onclick: openNotebook }, `📓 Notebook · ${notes.length}/${all.length}`),
        el('button', { type: 'button', class: 'btn small', id: 'isleCabinet', onclick: openCabinet }, `🗄 Specimens · ${won.length}/${all.length}`),
        hasHome ? el('button', { type: 'button', class: 'btn small', id: 'isleHome', onclick: openHome }, `🏠 Home challenges · ${homes.length}/${all.length}`) : null,
        el('button', { type: 'button', class: 'btn small', id: 'isleBadges', onclick: openBadges }, '🏅 Stage badges'),
        el('button', { type: 'button', class: 'btn small', id: 'isleStory', onclick: () => playStory() }, '▶ The story'), musicBtn);
    // Captain Shelly: praise for new stars since the last visit, otherwise a suggestion for where to sail next
    const skey = `camday.isleStars.${Core.STAGE}.${st.id}`; let before = null; try { before = JSON.parse(localStorage.getItem(skey) || 'null'); localStorage.setItem(skey, String(got)); } catch (e) { }
    const tip = here ? `${here.id} ${I(here).label}: ${I(here).q}` : '';
    const say = before != null && got > before ? `Brilliant, explorer! You won ${got - before} new star${got - before > 1 ? 's' : ''}. ${here ? 'Next, why not try ' + tip : 'Head for the treasure!'}`
      : !got ? `${T.hi} Tap a picture to start, or a name to peek inside.` : here ? `Where to next? I suggest ${tip}` : `You explored every ${T.place}. Go and open the treasure!`;
    const closed = u => (isGuest() || Core.freeMode()) && !u.lessons.some(l => l.free), now = treasure.claimed ? last : units.find(u => u.n === (here || units[0].lessons[0]).unit);
    // the guide speaks in two lines, so nothing under them jumps; the loudspeaker opens the introduction of the group and reads it aloud
    const speak = (u, ...words) => speech.replaceChildren(el('p', {}, ...words), el('button', { type: 'button', class: 'gsay', 'aria-label': 'Tap to listen', onclick: () => report(u) }, '🔊'));
    const tell = u => speak(u, el('b', { 'data-notr': '' }, `Unit ${u.n} · ${u.title}. `), closed(u) ? el('span', { class: 'ih-shut' }, '🔒 ' + opensWith(u.n)) : '', ' ', el('span', { 'data-notr': '' }, Islands.talk(W, u)));
    speak(now, el('b', {}, T.guide + ': '), say);
    const chips = el('nav', { class: 'isle-chips' + (units.length > 9 ? ' many' : ''), 'aria-label': 'Unit groups', style: `--n:${units.length + 1};--m:${units.length > 6 && units.length < 10 ? Math.ceil((units.length + 1) / 2) : units.length + 1}` }, ...units.map(u => el('button', { type: 'button', class: 'chip', 'data-group': u.n, 'aria-label': `Unit ${u.n}: ${u.title}`, onclick: () => { show(u.n); tell(u); } },
        el('span', { class: 'cu-n' }, u.testDone ? '✓' : String(u.n)), el('span', { class: 'cu-t', 'data-notr': '' }, u.title), closed(u) ? el('span', { class: 'cu-l', 'aria-hidden': 'true' }, '🔒') : null)),
      el('button', { type: 'button', class: 'chip', 'data-group': 'end', 'aria-label': 'Treasure', onclick: () => show('end') }, el('span', { class: 'cu-n' }, '★'), el('span', { class: 'cu-t' }, 'Treasure')));
    m.append(head, openNow(), chips, sea, tools); show(treasure.claimed ? 'end' : now.n);
    const fitNames = () => sea.querySelectorAll('.isle-peek .isle-name, .exp .isle-name').forEach(t => { const w = t.closest('.exp') ? 200 : 148; t.removeAttribute('textLength'); if (t.getComputedTextLength() > w) { t.setAttribute('textLength', w); t.setAttribute('lengthAdjust', 'spacingAndGlyphs'); } });   // a long name stays clear of the (i) beside it (ISLE-NAME-01)
    fitNames(); if (document.fonts) document.fonts.ready.then(fitNames);
    const onKey = (g, fn) => { g.addEventListener('click', fn); g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fn(); } }); };
    sea.querySelectorAll('.isle-pic').forEach(g => onKey(g, () => sail(all.find(l => l.id === g.dataset.sid))));
    sea.querySelectorAll('.isle-peek').forEach(g => onKey(g, () => peek(all.find(l => l.id === g.dataset.peek))));
    sea.querySelectorAll('[data-test]').forEach(g => onKey(g, () => { const n = +g.dataset.test; if (n === last.n && !treasure.claimed) finale(); else Core.switchUnit(n).then(() => go('test')); }));
    sea.querySelectorAll('[data-treasure]').forEach(g => onKey(g, () => treasure.claimed ? celebrate() : openTreasure()));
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
    m.append(fold('Course details: every unit, time and Unit Test result', null, await stageTable()));
    pcList().then(L => { if (L.length && $main() === m) m.append(progressCard(L)); });
    // tap a picture = start learning: a mission island opens its mission, any other island opens the lesson (or its practice once the lesson is done)
    function sail(L) { const k = L.id.split('.')[1]; goLesson(L.unit, L.mission ? `isle-${L.unit}-${k}` : !L.v[0] ? `v-${L.unit}-${k}` : `ex-${L.unit}-${k}`); }
    // tap a name = peek inside: what the lesson is about, its words, its stars; then start from there
    function peek(L) {
      const f = I(L), body = el('div', { class: 'isle-card' }, el('div', { class: 'pkhead' }, el('span', { class: 'pkpic', html: Islands.thumb(W, L, 120) }), el('div', {}, el('p', { class: 'isle-name2' }, `${T.placeEm} ${f.name}${L.mission ? ' · Mission ' + T.place : ''}`), el('p', { class: 'isle-q' }, f.q))),
        el('section', {}, el('h4', { class: 'pkh' }, '📖 In this lesson'), el('ul', { class: 'pklist' }, ...(L.objs.length ? L.objs : [f.rule]).map(t => el('li', {}, t)))),
        L.vocab.length ? el('section', {}, el('h4', { class: 'pkh' }, '🔤 Words to learn'), el('div', { class: 'pkwords' }, ...L.vocab.slice(0, 8).map(v => el('button', { type: 'button', class: 'pkword', title: v.def,
          onclick: () => Words.say(v) },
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
      const close = () => { audio.pause(); Islands.music.duck(false); off(); };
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
      ov.addEventListener('click', e => { if (e.target === ov) close(); });
      addEventListener('hashchange', close, { once: true });   // Back leaves the window behind, too
      const off = layer(ov, close), f = ov.querySelector('.btn.gold') || ov.querySelector('.btn'); f && f.focus();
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
      function close() { voice.pause(); Islands.music.duck(false); off(); if (Islands.music.on) Islands.music.start(); try { localStorage.setItem(`camday.isleStory.${Core.STAGE}.${st.id}`, '1'); } catch (e) { } }
      addEventListener('hashchange', () => { voice.pause(); Islands.music.duck(false); ov.remove(); }, { once: true });   // the page behind it is gone; the story comes again next time
      const off = layer(ov, close); draw();
    }
    const page = location.hash; let seen = '1'; try { seen = localStorage.getItem(`camday.isleStory.${Core.STAGE}.${st.id}`); } catch (e) { }
    if (!seen) setTimeout(() => { if (location.hash === page) playStory(); }, 300);   // the first visit to each world opens with its story
    let cheered = null; try { cheered = localStorage.getItem(`camday.isleWin.${Core.STAGE}.${st.id}`); } catch (e) { }
    if (seen && treasure.claimed && !cheered) setTimeout(() => { if (location.hash === page) celebrate(); }, 500);   // the moment the last Unit Test is passed
    function openTreasure() {
      const done = units.filter(u => u.testDone).length;
      const body = el('div', { class: 'isle-card' }, el('p', { class: 'isle-q' }, treasure.claimed ? `You went through every group and finished the Unit ${last.n} expedition. ${Islands.prof(W)}'s treasure is yours!` : `The treasure is waiting at the end of the journey. Pass every Unit Test (all ${units.length} expeditions) to open the chest and earn your certificate.`),
        el('ul', { class: 'isle-tasks' }, ...units.map(u => el('li', { class: u.testDone ? 'ok' : '' }, el('span', { class: 'isle-st', 'aria-hidden': 'true' }, u.testDone ? '★' : '☆'), el('span', {}, el('b', {}, `Unit ${u.n} expedition`), el('br'), el('small', {}, u.testDone ? `Done – ${Math.round(u.testPct)}%` : 'Not done yet'))))),
        el('p', { class: 'muted', style: 'margin:0' }, `${done} of ${units.length} expeditions done.`));
      modal(treasure.claimed ? '💰 Treasure found!' : `💰 ${Islands.prof(W)}'s treasure`, body, !treasure.claimed ? [{ t: 'Close' }, { t: `${T.vehEm} The last expedition`, cls: 'gold', on: () => { finale(); } }] : [{ t: 'Close' }]);
    }
  }
  // the units of a course, each with its picture and its state: open any of them at any time
  const unitTiles = () => el('nav', { class: 'utiles', id: 'unitPicker', 'aria-label': `Cambridge ${Core.stageName(Core.STAGE)} units` }, ...Core.INDEX.units.map(u => { const res = (st.results || {})[u.id], off = !u.ready, shut = !res && (isGuest() || Core.freeMode()) && !openUnit(u.n), n = (u.sections || []).length;
    return el(off ? 'span' : 'a', { class: 'utile' + (u.n === Core.UNO ? ' cur' : '') + (off ? ' off' : ''), href: off ? null : '#u-' + u.n, 'data-unit': off ? null : u.n, 'aria-current': u.n === Core.UNO ? 'true' : null }, unitIcon(u.n),
      el('span', {}, el('small', {}, `Unit ${u.n}`), el('b', { 'data-notr': '' }, u.t)), res ? el('span', { class: 'ut-s ok' }, `✓ ${res.pct.toFixed(0)}%`) : off ? el('span', { class: 'ut-s' }, 'Soon') : shut ? el('span', { class: 'ut-s', role: 'img', 'aria-label': opensWith(u.n) }, '🔒') : el('span', { class: 'ut-s' }, Object.keys((statesNow()[u.id] || {}).items || {}).length ? 'In progress' : n === 1 ? '1 lesson' : `${n} lessons`)); }));
  async function stageTable() {
    const tot = Core.totalSeconds();
    const rows = Core.INDEX.units.map(u => { const res = (st.results || {})[u.id], sec = Core.unitSeconds(u.n);
      return el('a', { class: 'lbrow srow2', href: '#u-' + u.n, 'data-unit': u.n }, el('span', {}, unitIcon(u.n)), el('span', {}, el('b', {}, `Unit ${u.n} · ${u.t}`), el('br'), el('small', { class: 'muted' }, `${(u.sections || []).length} lessons`)),
        el('span', {}, el('small', { class: 'muted' }, 'Estimated'), el('br'), el('b', {}, estH(u.est || 0))), el('span', {}, el('small', { class: 'muted' }, 'Studied'), el('br'), el('b', {}, hrs(sec))),
        el('span', {}, unitStatus(u.n, res, sec))); });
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
  // a subject of the learner's stage that is not in the plan: the course opens on the free plan (Core.freeMode), Units 1 and 3
  async function tryCourse(g) { try { await Loading.overlay(`Opening Cambridge ${Core.stageLabel(g)}`, Core.switchStage(g)); C = Core.C; st = Core.cur(); go('stage-' + g); } catch (x) { toast(errText(x)); } }
  const orgManaged = () => el('section', { class: 'card narrow', id: 'orgManaged' }, el('h1', {}, 'Your school manages your course'), el('p', {}, 'Your courses are given by your school. Ask your teacher if a course is missing.'), el('a', { class: 'btn primary', href: '#home' }, 'Back to my course'));
  async function buyOrLockCard(g) {
    if (Core.orgStudent()) return orgManaged();   // a subject outside the school's licence
    const lv = Core.learnerStage(), same = Core.levelOf(g) === lv || !Core.myCourses().length;
    if (isGuest()) return guestWall('Create a free account first');
    if (same) return lockCard('addCourse', `Add ${Core.subjectOf(g)} to your Stage ${Core.levelOf(g)}`,
      el('p', {}, `You study Stage ${lv}. You can add ${Core.subjectOf(g)} Stage ${Core.levelOf(g)} to your plan at any time.`),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn gold', href: '#checkout-' + g }, `Add · ${cardPrice()}`, el('span', { class: 'arr' }, ' →')), Core.mayTry(g) ? el('button', { class: 'btn', type: 'button', id: 'tryFree', onclick: () => tryCourse(g) }, `Open Units ${FREE_TWO} free`) : null));
    const p = await Core.levelProgress(lv);
    if (p.ready) return el('section', { class: 'card done', id: 'moveOn' }, el('h2', {}, `🎉 You can move on to Cambridge ${Core.stageName(g)}`),
      el('p', {}, `You have done ${p.practice}% of the practice and passed ${p.tests}% of the Unit Tests of Stage ${lv}.`), el('a', { class: 'btn gold', href: '#checkout-' + g }, `Enrol · ${cardPrice()}`, el('span', { class: 'arr' }, ' →')));
    const optional = p.keys.some(k => k > 20) ? (lv <= 2 ? 'In English, the grammar game is optional: it does not count here.' : lv >= 6 ? 'In English, Reading and Extra are optional: they do not count here.' : null) : null;   // PracticeLevels.counts
    const bar = (label, v) => el('div', { class: 'mvbar' }, el('span', {}, label), el('span', { class: 'pbar' }, el('i', { style: `width:${Math.min(100, v)}%` })), el('b', {}, `${v}% / ${Core.MOVE_ON}%`));
    return lockCard('stageLocked', `🔒 Cambridge ${Core.stageName(g)} is locked`,
      el('p', {}, `You are studying Stage ${lv}. You must finish ${Core.MOVE_ON}% of the practice and ${Core.MOVE_ON}% of the Unit Tests of Stage ${lv} before you can open a new stage.`),
      bar('Practice done', p.practice), bar('Unit Tests passed', p.tests), optional ? el('p', { class: 'muted', id: 'moveOnOptional' }, optional) : null,
      el('p', { id: 'moveOnLeft' }, el('b', {}, 'Still to do: '), [p.left.practice ? `${p.left.practice} practice question${p.left.practice === 1 ? '' : 's'}` : '', p.left.tests ? `${p.left.tests} Unit Test${p.left.tests === 1 ? '' : 's'}` : ''].filter(Boolean).join(' and ') + '.'),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn primary small', href: '#stage-' + Core.STAGE }, `Back to my Stage ${lv}`, el('span', { class: 'arr' }, ' →'))));
  }
  // choose (or complete) a plan for the learner's stage: one subject, or every subject of the stage
  async function viewPlans() {
    const m = $main(); if (Core.orgStudent()) { m.append(orgManaged()); return; }
    const first = !Core.myCourses().length, lv = (first && UI.wiz && UI.wiz.lv) || Core.learnerStage(); const e = errBox();   // nothing bought yet: a wrong Stage can still be changed here
    const avail = Core.subjectKeys(lv).filter(k => !Core.stageLocked(k)), todo = isGuest() ? avail : avail.filter(k => !Core.enrolled(k));   // a guest "has" Science 7 only as the free try-out
    pageHero(`Cambridge Stage ${lv}`, Core.myCourses().length ? 'Add another subject of your stage.' : 'Choose what you want to study in your stage.');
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
    if (step > 1 && first && W.keys && Core.mayTry(W.keys[0])) m.append(el('div', { class: 'card freenow', id: 'wizTry' }, el('div', {}, el('b', {}, 'Not paid yet?'), el('p', {}, `Units ${FREE_TWO} open at once, with everything in them. You can pay later.`)), el('button', { class: 'btn', type: 'button', onclick: () => tryCourse(W.keys[0]) }, 'I have not paid yet and want to try more')));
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
  const IN_PLAN = ['**Lesson videos** for every unit that stop to ask questions', '**“Read the lesson” notes**, and a printable **lesson book (PDF)** from Stage 3 (English: from Stage 6)',
    '**Practice** for every topic with instant feedback, hints and * Advanced questions', '**Unit experiments** (Science), with a worksheet to print from Stage 3', '**Unit Tests** marked by Camday, and end-of-stage / **Checkpoint-style papers**',
    'Word games (Stages 1 to 5), daily streak, **progress report** and a **certificate**'];
  const IN_YEAR = ['**Tutor Camday**: ask the AI tutor about any lesson, once the family allows the AI – it gives hints first, never just the answer', '**Speaking with the Tutor**: a spoken conversation about each English lesson, with feedback', `**${OFF12}% off** compared with two 6-month plans`];
  // the two plans side by side; onPick(term) after a choice. n = number of subjects priced (1 when nothing is chosen yet)
  function termPicker(n, onPick) {
    const box = el('div', { class: 'termpick', role: 'radiogroup', 'aria-label': 'Plan length', id: 'termPick' });
    const card = (t, tag, pts) => el('button', { type: 'button', class: 'termcard' + (TERM() === t ? ' on' : ''), role: 'radio', 'aria-checked': String(TERM() === t), 'data-term': t,
        onclick: () => { UI.term = t; onPick(t); } },
      tag ? el('span', { class: 'tag adv' }, tag) : null, el('b', { class: 'termname' }, TERM_NAME[t]), el('span', { class: 'termprice' }, planPrice(Math.max(1, n), t), el('small', {}, BANK() ? ' + VAT' : '')),
      el('ul', {}, ...pts.map(x => el('li', {}, bold(x)))));
    box.append(card('6m', '', ['Everything in the course for **6 months**', 'No Tutor chat, no speaking with the Tutor']),
      card('12m', `Save ${OFF12}%`, ['Everything in the course for **12 months**', '**Tutor Camday** chat', '**Speaking** with the Tutor in English lessons']));
    return box;
  }
  // everything a family gets, listed before they pay
  const planSummary = (keys, t) => el('div', { class: 'plansum', id: 'planSum' },
    PAYOS ? null : el('p', { class: 'paylead' }, 'Your plan: ', el('b', { id: 'sumTerm' }, TERM_NAME[t]), '. Subjects: ', el('b', {}, ...keys.flatMap((k, i) => [i ? ', ' : '', `${SUBJ_NAME(k)} Stage ${Core.levelOf(k)}`])),
      '. Open until ', el('b', { id: 'sumEnd' }, planEnd(t).toLocaleDateString(LOC)), '. One payment, no automatic renewal.'),
    el('details', { class: 'planmore', open: innerWidth > 900 ? '' : null }, el('summary', {}, 'What is included'), el('ul', { class: 'sumlist' }, ...IN_PLAN.map(x => el('li', {}, bold(x))),
      ...IN_YEAR.slice(0, 2).map(x => el('li', { class: t === '12m' ? 'yr' : 'no' }, bold(x + (t === '12m' ? '' : ' – not in this plan (1-year plan only)')))))));
  const noPayNote = () => el('div', { class: 'banner info', id: 'noPay' }, BANK() ? T2('Thanh toán bằng chuyển khoản ngân hàng bên dưới.', 'Pay by bank transfer below.')
    : el('span', {}, 'Online payment opens soon. To enrol now, write to ', el('a', { href: 'mailto:' + ((window.ATOMIC_CONFIG || {}).supportEmail || '') }, (window.ATOMIC_CONFIG || {}).supportEmail || 'us'), '.'));
  function vietqrCard(keys, t = TERM()) {
    if (!BANK() || isGuest() || !keys.length) return el('div', {});
    const base = vndTerm(keys.length, t), vat = Number.isFinite(VQR.vat) ? VQR.vat : 10, tax = Math.round(base * vat / 100), amount = base + tax, note = `CAMDAY ${String(st.id).replace(/-/g, '').slice(0, 8).toUpperCase()} ${keys.join(' ')}${t === '12m' ? ' 12M' : ''}`, ok = el('p', { class: 'muted', role: 'status' }), e = errBox();
    const sum = [el('div', { class: 'paytotal' }, el('small', {}, T2('Tổng cộng', 'Total')), el('b', { id: 'vqrTotal' }, vnd(amount))),
      el('p', { class: 'paysub' }, t === '12m' ? T2(`Học phí 1 năm (đã giảm ${OFF12}%) `, `1-year plan (${OFF12}% off) `) : T2('Học phí 6 tháng ', '6-month plan '), el('b', { id: 'vqrBase' }, vnd(base)), ...(tax ? [` + VAT ${vat}% `, el('b', { id: 'vqrTax' }, vnd(tax))] : []))];
    if (PAYOS) {
      const O = Family.orderBox({ keys, term: t, base, vat: tax, vatPct: vat, back: () => { UI.wiz = Object.assign(UI.wiz || {}, { keys }); location.hash = 'plans-1'; },
        offer: [t === '12m' && OFF12 ? T2(`gói 1 năm: giảm ${OFF12}% so với hai gói 6 tháng`, `1-year plan: ${OFF12}% less than two 6-month plans`) : '', keys.length >= 3 && vndFor(3) < 3 * vndFor(1) ? T2('giá trọn bộ ba môn', 'price for all three subjects') : ''].filter(Boolean).join('; ') });
      const pay = el('button', { class: 'btn gold big', type: 'button', id: 'payosPay', onclick: async () => { e.textContent = ''; if (!O.ok()) { e.textContent = T2('Hãy đọc đơn hàng và tích ô đồng ý trước khi thanh toán.', 'Please read the order and tick the box to agree before you pay.'); O.box.focus(); return; } pay.disabled = true; pay.classList.add('busy');
        try { await Core.buy(keys, vnd(amount), t, 'payos', O.order); } catch (x) { pay.disabled = false; pay.classList.remove('busy'); e.textContent = buyErr(x); } } }, T2('Thanh toán ', 'Pay ') + vnd(amount));
      return el('section', { class: 'card paycard', id: 'payos' }, el('h2', {}, T2('Thanh toán chuyển khoản', 'Pay by bank transfer')), el('div', { class: 'payinfo' }, O.node, planSummary(keys, t)),
        el('div', { class: 'paybox' }, ...sum, el('p', { class: 'paysub' }, T2('Bấm nút bên dưới để mở trang thanh toán payOS, rồi quét mã VietQR bằng ứng dụng ngân hàng – số tiền đã điền sẵn. Người nhận: ', 'Press the button below to open the payOS payment page, then scan the VietQR code with your banking app. The amount is filled in. Paid to: '),
            el('b', {}, ((window.ATOMIC_CONFIG.company || {}).name || 'Camday').split(' (')[0]), '.'),
          el('p', { class: 'paysub' }, T2('Khoá học ', 'The course '), el('b', {}, T2('tự mở khi tiền về', 'opens by itself when the money arrives')), T2(' (thường 1–2 phút), rồi bạn được đưa về Camday. Quá 30 phút chưa mở, hãy gọi 0333 373 106.', ' (usually 1–2 minutes), and you come back to Camday. If it is not open after 30 minutes, call 0333 373 106.')), e, pay));
    }
    const src = `https://img.vietqr.io/image/${encodeURIComponent(VQR.bank)}-${encodeURIComponent(VQR.account)}-compact2.png?amount=${amount}&addInfo=${encodeURIComponent(note)}&accountName=${encodeURIComponent(VQR.name || '')}`;
    // after "Tôi đã chuyển khoản": waiting, then after MISS_MS without the course opening, what to check (the watcher below keeps looking)
    const stateBox = el('div', { id: 'payState' }), MISS_MS = () => window.__payMissMs || 180000, sup = (window.ATOMIC_CONFIG || {}).supportEmail || 'support@camday.academy';
    const showWait = since => { stateBox.replaceChildren(el('div', { class: 'paystate wait', id: 'payWaiting', role: 'status' },
        el('div', { class: 'psic' }, artIcon('hourglass', 52)),
        el('div', { class: 'psbody' }, el('b', { class: 'pstitle' }, T2('Đang chờ tiền về', 'Waiting for the money')), el('p', {}, T2('Thường mất 1–2 phút. Giữ trang này mở – khoá học sẽ tự mở và Camday đưa bạn vào học.', 'This usually takes 1–2 minutes. Keep this page open: the course opens by itself and Camday takes you there.')),
          el('div', { class: 'psdots', 'aria-hidden': 'true' }, el('i'), el('i'), el('i')))));
      clearTimeout(card._miss); card._miss = setTimeout(showMissing, Math.max(0, MISS_MS() - (Date.now() - since))); };
    const showMissing = () => { if (!card.isConnected) return;
      const row = (ic, h, v) => el('li', {}, el('span', { class: 'psrowic' }, artIcon(ic, 30)), el('span', {}, el('small', {}, h), el('b', {}, v)));
      stateBox.replaceChildren(el('div', { class: 'paystate miss', id: 'payMissing', role: 'alert' },
        el('div', { class: 'pshead' }, el('div', { class: 'psic' }, artIcon('warning', 44)), el('div', {}, el('b', { class: 'pstitle' }, T2('Camday chưa nhận được thanh toán của bạn', 'Camday has not received your payment yet')),
          el('p', {}, T2('Mở ứng dụng ngân hàng và kiểm tra ba điều này:', 'Open your banking app and check these three things:')))),
        el('ul', { class: 'pschecks' }, row('museum', T2('Tài khoản nhận', 'Account'), `${VQR.bank} ${VQR.account}${VQR.name ? ' · ' + VQR.name : ''}`), row('coin', T2('Số tiền', 'Amount'), vnd(amount)), row('receipt', T2('Nội dung chuyển khoản', 'Transfer note'), note)),
        el('p', { class: 'psnote' }, T2('Chuyển liên ngân hàng đôi khi chậm vài phút – Camday vẫn tiếp tục kiểm tra. Đã chuyển đúng mà khoá học chưa mở? Gửi cho chúng tôi ảnh biên lai.', 'A transfer between banks can take a few minutes longer; Camday keeps checking. All correct and the course is still closed? Send us a photo of the receipt.')),
        el('div', { class: 'psbtns' }, el('button', { class: 'btn primary', type: 'button', id: 'payRecheck', onclick: () => showWait(Date.now()) }, artIcon('hourglass', 22), T2('Kiểm tra lại', 'Check again')),
          el('a', { class: 'btn ghost', href: `mailto:${sup}?subject=${encodeURIComponent('Thanh toán ' + note)}` }, artIcon('envelope', 22), T2('Liên hệ hỗ trợ', 'Contact support'))))); };
    const card = el('section', { class: 'card paycard', id: 'vietqr' }, el('h2', {}, T2('Thanh toán chuyển khoản', 'Pay by bank transfer')),
      el('div', { class: 'payinfo' }, planSummary(keys, t)),
      el('div', { class: 'paybox' }, ...sum,
      el('img', { src, alt: T2(`Mã VietQR chuyển ${vnd(amount)} đến ${VQR.name || VQR.account}, nội dung ${note}`, `VietQR code: ${vnd(amount)} to ${VQR.name || VQR.account}, note ${note}`), width: 260 }),
      el('p', { class: 'paysub' }, T2('Quét mã bằng ứng dụng ngân hàng – số tiền và nội dung đã điền sẵn. Hoặc chuyển đến ', 'Scan the code with your banking app: the amount and the note are filled in. Or transfer to '), el('b', {}, `${VQR.bank} ${VQR.account}`), VQR.name ? ' (' : '', VQR.name ? el('b', {}, VQR.name) : '', VQR.name ? ')' : '',
        T2(' với nội dung ', ' with the note '), el('b', { id: 'vqrNote' }, note), '.'),
      el('p', { class: 'paysub' }, T2('Khoá học ', 'The course '), el('b', {}, T2('tự mở khi tiền về', 'opens by itself when the money arrives')), T2(' (thường 1–2 phút) – giữ trang này mở, Camday sẽ đưa bạn vào khoá học.', ' (usually 1–2 minutes). Keep this page open and Camday takes you to the course.')), e,
      stateBox, el('button', { class: 'btn primary', type: 'button', id: 'vqrPaid', onclick: async ev => { const b = ev.currentTarget; b.disabled = true; e.textContent = '';
        // SePay may have opened the course already: greet instead of filing a report nobody needs to check
        const now = before && await Backend.enrolments(st.id).catch(() => null); if (now && paidNow(before, now)) return welcomePaid(keys, t, now);
        try { await Backend.report({ learnerId: st.id, kind: 'billing', message: `VietQR: ${note} · ${vnd(amount)} · ${tax ? `gồm VAT ${vat}% ${vnd(tax)} · ` : ''}${keys.map(k => Core.stageName(k)).join(', ')} · ${t === '12m' ? 'gói 1 năm (có Tutor)' : 'gói 6 tháng'} · ${st.name}` }); showWait(Date.now()); }
        catch (x) { b.disabled = false; e.textContent = errText(x); } } }, T2('Tôi đã chuyển khoản', 'I have paid')), ok));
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
      const b = card.querySelector('#vqrPaid'); if (b) b.disabled = true; ok.textContent = T2('Đã báo chuyển khoản lúc ', 'You told us about the transfer at ') + new Date(r.created_at).toLocaleString(LOC) + T2('. Camday đang kiểm tra và sẽ mở khoá học.', '. Camday is checking it and will open the course.'); showWait(Date.parse(r.created_at) || Date.now()); }).catch(() => { });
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
      el('div', { class: 'wbfacts' }, fact(t === '12m' ? 'robot' : 'books', 'Plan', t === '12m' ? '1 year · with Camday Bot AI help' : '6 months'), fact('calendar', 'Valid until', end.toLocaleDateString(DLOC, { day: 'numeric', month: 'short', year: 'numeric' }))),
      el('p', { class: 'wbsub' }, 'How to start'),
      el('ol', { class: 'wbsteps' }, step(1, 'play', 'Watch the first video lesson', 'The video stops now and then to ask you a question.'), step(2, 'pencil', 'Practise topic by topic', 'Hints when you are stuck, * Challenge questions when you are ready.'),
        step(3, 'check', 'Take the Unit Test', 'Score above 70% and you are ready for the next unit.')),
      el('p', { class: 'wbmail' }, artIcon('envelope', 20), 'A confirmation e-mail has been sent to you.')),
      [{ t: 'Later', cls: 'ghost' }, { t: 'Go to the course →', cls: 'primary', on: () => { go('stage-' + keys[0]); } }]);
    const box = document.querySelector('#paidWelcome'); if (box) { const m = box.closest('.modal'); m.classList.add('welcomebox'); m.insertBefore(box.querySelector('.wbhero'), m.querySelector('h3')); }
  }
  async function viewCheckout(g) {
    const m = $main(); if (Core.orgStudent()) { m.append(orgManaged()); return; }
    if (Core.stageLocked(g)) return go('stage-' + g);
    if (Core.enrolled(g)) return go('stage-' + g);
    if (!isGuest() && !(await Core.canBuy(g))) { pageHero(`Cambridge ${Core.stageName(g)} course`, ''); m.append(await buyOrLockCard(g)); return; }
    pageHero(`Cambridge ${Core.stageName(g)} course`, 'Each stage is a course of its own, with its Unit Tests, Progress Check papers and certificate.');
    if (isGuest()) { m.append(guestWall('Create a free account first')); return; }
    const msg = errBox();
    const cp = planPrice(1, TERM());
    m.append(el('section', { class: 'card narrow', id: 'checkout' }, termPicker(1, () => render()),
      el('div', { class: 'cosum' }, el('span', {}, el('b', {}, `Cambridge ${Core.stageName(g)}`), el('small', { 'data-notr': '' }, st.name)), el('span', {}, el('b', { id: 'coPrice' }, cp), BANK() ? el('small', {}, '+ VAT') : null)),
      BANK() ? null : planSummary([g], TERM()),
      BANK() ? el('p', { class: 'muted' }, 'One payment for 6 months or 1 year – no automatic renewal.') : null,
      CARD ? el('div', {}) : NOPAY ? noPayNote() : el('div', { class: 'banner info' }, el('b', {}, 'Test checkout. '), 'This is the test server: pressing Pay enrols you straight away and no money is taken.'),
      msg, NOPAY ? null : el('button', { class: 'btn gold big', type: 'button', id: 'payBtn', onclick: async ev => { const pb = ev.currentTarget; pb.disabled = true; pb.classList.add('busy'); msg.textContent = '';
        try { await Core.buy([g], `${cp} · ${TERM_NAME[TERM()]}`, TERM()); pb.classList.remove('busy'); confetti(); toast(`You are enrolled in Cambridge ${Core.stageName(g)}.`); go('stage-' + g); } catch (x) { pb.disabled = false; pb.classList.remove('busy'); msg.textContent = buyErr(x); } } }, CARD ? `Pay ${cp}` : `Pay ${cp} (test)`)), vietqrCard([g]));
  }

  /* ---------- question bank ---------- */
  // the Question Bank and revise-by-topic need an account and this stage's course
  function bankLocked(m) {
    if (isGuest()) { m.append(lockCard('guestWall', '🔒 Log in to see the Question Bank', el('p', {}, 'The Question Bank opens with an account and a plan for the course.'),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn gold', href: '#signin' }, 'Log in'), el('a', { class: 'btn ghost', href: '#signup' }, 'Create an account')))); return true; }
    if (Core.enrolled(Core.STAGE) || Core.S.tester) return false;
    buyOrLockCard(Core.STAGE).then(c => m.append(c)); return true;
  }
  function viewBank() {
    const m = $main(), quiet = calm(); if (bankLocked(m)) return;   // quiet: Stages 7–9, the unit and the levels (index tabs, as in the practice room) in the head, one line for topic, search and filters, then the list
    const PAGE = innerWidth > 900 ? 15 : 8;   // about a screen of questions; "Show more" brings the next ones
    const DEF = { sec: 'all', tier: 'all', diff: 'all', type: 'all', status: 'all', obj: 'all' };
    UI.bank = Object.assign({}, DEF, { q: '', sort: 'id', n: PAGE, sel: {} }, UI.bank || {}); const F = UI.bank;
    if (F.unit !== Core.UNIT) { F.sel = {}; F.n = PAGE; F.unit = Core.UNIT; if (F.sec !== 'all' && !C.sections.some(s => s.id === F.sec)) F.sec = 'all'; }
    const strip = el('nav', { class: 'bankunits', id: quiet ? null : 'bankUnits', 'aria-label': 'Choose a unit' }, ...Core.INDEX.units.filter(u => u.ready).map(u => { const d = PracticeLevels.countDone((Core.S.states[Core.unitId(u.n)] || {}).items, u.qs || 0);
      const b = el('button', { type: 'button', class: 'bunit' + (u.n === Core.UNO ? ' on' : ''), 'aria-pressed': String(u.n === Core.UNO), 'data-unit': u.n, onclick: () => { if (u.n === Core.UNO) return; F.sec = 'all'; F.obj = 'all'; b.classList.add('busy'); Loading.busy(b, Core.switchUnit(u.n)).then(() => render()); } },
        unitIcon(u.n), el('span', {}, el('b', {}, `Unit ${u.n}`), el('small', { 'data-notr': '' }, u.t)), el('span', { class: 'bpct' }, `${d}/${u.qs}`)); return b; }));
    requestAnimationFrame(() => { const on = strip.querySelector('.bunit.on'); if (on) strip.scrollLeft = Math.max(0, on.offsetLeft - strip.offsetLeft - 12); });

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
    const nDone = ALL.filter(STATUS.done).length, nWrong = ALL.filter(STATUS.wrong).length, nMark = ALL.filter(STATUS.mark).length, nOpt = ALL.filter(q => !PracticeLevels.counts(q.id)).length, pctU = ALL.length ? Math.round(nDone / ALL.length * 100) : 0;
    const quick = (id, icon, n, label, v) => el('button', { type: 'button', class: 'dstat', id, 'data-v': v, onclick: () => { F.status = F.status === v ? 'all' : v; F.n = PAGE; update(); } }, el('span', { class: 'ds-i', 'aria-hidden': 'true' }, icon), el('span', {}, el('b', {}, String(n)), ' ', el('small', {}, label)));
    const tabRow = (k, label) => { const d = DIMS.find(x => x.k === k), lv = quiet && k === 'tier'; return el('div', { class: 'qbtabs' + (lv ? ' xtabs' : ''), 'data-k': k, role: 'group', 'aria-label': label }, lv ? null : el('span', { class: 'qbtabl' }, label),
      ...d.opts.map(([v, tx]) => el('button', { type: 'button', class: 'chip', 'data-v': v, title: quiet && k === 'sec' ? tx : null, onclick: () => { F[k] = v; F.n = PAGE; update(); } }, quiet && k === 'sec' && v === 'all' ? 'All' : k === 'sec' && v !== 'all' ? v : lv ? [el('b', {}, tx.replace('* ', '')), ' ', el('small', {})] : tx.replace('* ', '')))); };
    const secRow = tabRow('sec', 'Topic'), tierRow = tabRow('tier', four ? 'Level' : 'Set');   // section and set as tabs (the same filters as the menus below)
    const sumBox = band({ id: 'bankSummary', small: quiet ? null : `Unit ${Core.UNO} · ${C.unit.title}`, more: quiet ? tierRow : null, title: 'Question Bank', sub: `${ALL.length} questions${nOpt ? `, ${nOpt} of them optional` : ''}. Practising here never changes your progress or test marks.`,
      mid: [nums([quick('qkTodo', '📝', ALL.length - nDone, 'Not done yet', 'todo'), quick('qkWrong', '🔁', nWrong, 'Got wrong before', 'wrong'), quick('qkMark', '⭐', nMark, 'Bookmarked', 'mark')]),
        el('div', { class: 'bd-prog' }, el('div', { class: 'pbar' + (pctU === 100 ? ' ok' : ''), role: 'img', 'aria-label': `${nDone} of ${ALL.length} done` }, el('i', { style: `width:${pctU}%` })), el('b', {}, `${nDone}/${ALL.length}`))] });
    m.append(sumBox); if (!quiet) m.append(strip); else sumBox.querySelector('h1').after(el('details', { class: 'bunits', id: 'bankUnits' }, el('summary', { class: 'btn small' }, el('small', {}, `Unit ${Core.UNO} · ${C.unit.title}`)), strip));

    // ---- the filter panel ----
    const selects = {};
    const grid = el('div', { class: 'qbgrid' }, ...DIMS.map(d => { const id = 'bf-' + d.k;
      const sel = el('select', { id, onchange: () => { F[d.k] = sel.value; F.n = PAGE; update(); } }); selects[d.k] = sel;
      return el('div', { class: 'qbsel', 'data-k': d.k }, el('label', { for: id }, d.label), sel); }));
    const sIn = el('input', { type: 'search', id: 'bankSearch', placeholder: 'Search words in the question', value: F.q || '', 'aria-label': 'Search the questions', autocomplete: 'off' });
    const sX = el('button', { type: 'button', class: 'qbx', 'aria-label': 'Clear the search', hidden: !F.q, onclick: () => { sIn.value = ''; F.q = ''; sX.hidden = true; update(); sIn.focus(); } }, '×');
    let sT = null; const runSearch = () => { clearTimeout(sT); const v = sIn.value.trim(); sX.hidden = !v; if (v === (F.q || '')) return; F.q = v; F.n = PAGE; update(); };
    sIn.addEventListener('input', () => { clearTimeout(sT); sT = setTimeout(runSearch, 180); }); sIn.addEventListener('keydown', e => { if (e.key === 'Enter') runSearch(); }); sIn.addEventListener('search', runSearch);
    const search = el('div', { class: 'qbsearch', role: 'search' }, el('span', { html: AtomicIcons.html('search', { size: 18, color: '#575757' }) }), sIn, sX);
    const active = el('div', { class: 'qbactive', 'aria-live': 'polite' });
    const shut = UI.bankFold == null ? quiet || innerWidth <= 900 : UI.bankFold;
    const panel = el('section', { class: 'card qbf' + (shut ? ' closed' : ''), id: 'bankFilters', 'aria-label': 'Filters' },
      el('div', { class: 'qbf-top' }, quiet ? secRow : null, search, el('button', { type: 'button', class: 'btn small qbfold', 'aria-expanded': String(!shut), onclick: e => { UI.bankFold = panel.classList.toggle('closed'); e.currentTarget.setAttribute('aria-expanded', String(!UI.bankFold)); } }, 'Filters')),
      quiet ? null : el('div', { class: 'qbtabwrap', id: 'bankTabs' }, secRow, tierRow), grid, active);
    m.append(panel);

    // ---- results bar: count, sort, selection, practice ----
    const count = el('span', { class: 'qbcount', id: 'bankCount' });
    const sortSel = el('select', { id: 'bankSort', 'aria-label': 'Sort the questions', onchange: () => { F.sort = sortSel.value; update(); } },
      ...[['id', 'Course order'], ['easy', 'Easiest first'], ['hard', 'Hardest first'], ['todo', 'Not done first'], ['wrong', 'Got wrong first']].map(([v, t]) => el('option', { value: v, selected: F.sort === v }, t)));
    const allBox = el('input', { type: 'checkbox', id: 'bankAll', 'aria-label': 'Tick every question in the list' });
    const pickBtn = el('button', { class: 'btn small' + (quiet ? '' : ' navy'), type: 'button', id: 'bankPick' });
    const pracBtn = el('button', { class: quiet ? 'btn small' : 'btn primary small shine', type: 'button', id: 'bankPractise' });
    const selIds = () => Object.keys(F.sel).filter(k => F.sel[k]);
    grid.append(el('div', { class: 'qbsel' }, el('label', { for: 'bankSort' }, 'Sort'), sortSel));
    const topic = el('a', { class: 'btn small qbtopic', href: '#topic' }, 'Revise by topic'), tbl = el('div', { class: 'card lbtable qbt', id: 'bankTable' });
    m.append(...(quiet ? [el('div', { class: 'qblist' }, el('div', { class: 'qbbar' }, el('label', { class: 'qbtick' }, allBox), count, el('span', { class: 'grow' }), topic, pickBtn, pracBtn), tbl)] : [el('div', { class: 'qbbar' }, count, el('span', { class: 'grow' }), pickBtn, pracBtn, topic), tbl]));

    const dots = d => el('span', { class: 'dd ' + d, title: QE.DIFF[d] || d, 'aria-label': QE.DIFF[d] || d }, ...[1, 2, 3].map(i => el('i', { class: i <= (DORD[d] || 1) ? 'f' : '' })));
    let list = [];
    function row(q) {
      const r = st.items[q.id] || {}, t = TIER[q.id];
      const cb = el('input', { type: 'checkbox', 'aria-label': 'Choose question ' + q.id, checked: !!F.sel[q.id] });
      const line = el('div', { class: 'lbrow' + (F.sel[q.id] ? ' picked' : ''), 'data-q': q.id });
      cb.addEventListener('change', () => { F.sel[q.id] = cb.checked; line.classList.toggle('picked', cb.checked); bar(); });
      const mk = el('button', { type: 'button', class: 'chip' + (st.marks[q.id] ? ' on' : ''), 'aria-pressed': String(!!st.marks[q.id]), 'aria-label': 'Bookmark question ' + q.id, onclick: e => { e.stopPropagation(); st.marks[q.id] = !st.marks[q.id]; Core.persist(); mk.classList.toggle('on'); mk.setAttribute('aria-pressed', String(!!st.marks[q.id])); } },AtomicIcons.ic('star'));
      line.append(el('label', { class: 'qbtick' }, cb), el('span', { class: 'c-id qbnum', title: q.id }, String(ALL.indexOf(q) + 1)),
        el('span', { style: 'min-width:0' }, en('span', { class: 'qbq' }, q.prompt.replace(/^\* Advanced\.\s*/, '')), el('small', { class: 'qbmeta' }, el('span', {}, `Topic ${SEC[q.id]}`), el('span', { class: 'qblv' }, r.done ? '✓ ' : '', four ? PracticeLevels.NAME[LVL[q.id]] : QE.DIFF[q.diff] || ''), el('span', {}, quiet && QE.KIND[q.type] ? QE.KIND[q.type].replace(/^\S+ /, '') : QE.TYPE_VI[q.type]), four && t === 'req' ? el('span', {}, 'required') : null, four ? null : el('span', { class: 'qbdots' }, dots(q.diff), ` ${QE.DIFF[q.diff] || ''}`))),
        el('span', { class: 'c-set' }, four ? el('span', { class: 'tag ' + ({ E: 'okt', M: 'd-M', H: 'd-H', C: 'adv' })[LVL[q.id]], title: t === 'req' ? 'Required for the lesson' : '' }, PracticeLevels.NAME[LVL[q.id]])
          : el('span', { class: 'tag ' + (t === 'adv' ? 'adv' : t === 'req' ? 'd-M' : '') }, t === 'req' ? 'Core' : t === 'adv' ? '* Advanced' : t === 'ext' ? 'Extreme' : 'Practice')),
        el('span', { class: 'c-st' }, r.done ? el('span', { class: 'status done' }, quiet ? '✓ ' : '', r.ok ? (r.tries === 1 ? 'Right 1st try' : 'Correct') : 'Completed') : r.tries ? el('span', { class: 'tag d-VH' }, 'In progress') : el('span', { class: 'status todo' }, 'Not done')),
        el('span', { class: 'qbacts' }, mk, el('button', { type: 'button', class: 'btn small' + (r.done ? '' : ' primary'), onclick: () => startDrill(`Question ${ALL.indexOf(q) + 1}`, [q], 'bank') }, r.done ? 'Redo' : 'Practise')));
      return line;
    }
    function bar() {
      const shown = list.slice(0, F.n), picked = selIds();
      count.textContent = ''; count.append(`${list.length} question${list.length === 1 ? '' : 's'}`, el('small', {}, list.length === ALL.length ? 'all of this unit' : `of ${ALL.length}`));
      pickBtn.textContent = `Practise ticked (${picked.length})`; pickBtn.disabled = !picked.length; pickBtn.hidden = !picked.length;
      if (quiet) { pickBtn.classList.toggle('gold', !!picked.length); pracBtn.classList.toggle('gold', !picked.length); }   // one yellow button
      pickBtn.onclick = () => { const qs = ALL.filter(q => F.sel[q.id]).slice(0, 30); startDrill(`Question Bank · ${qs.length} chosen question${qs.length === 1 ? '' : 's'}`, qs, 'bank'); };
      pracBtn.textContent = ''; pracBtn.append(`Practise ${Math.min(15, list.length)}`, el('span', { class: 'arr' }, '→')); pracBtn.disabled = !list.length;
      pracBtn.onclick = () => startDrill(`Question Bank · ${list.length > 15 ? 'first 15 of ' + list.length : list.length} questions`, list.slice(0, 15), 'bank');
      allBox.checked = shown.length > 0 && shown.every(q => F.sel[q.id]); allBox.indeterminate = !allBox.checked && shown.some(q => F.sel[q.id]);
    }
    allBox.addEventListener('change', () => { list.slice(0, F.n).forEach(q => { F.sel[q.id] = allBox.checked; }); tbl.querySelectorAll('.lbrow[data-q]').forEach(x => { x.classList.toggle('picked', allBox.checked); const c = x.querySelector('input'); if (c) c.checked = allBox.checked; }); bar(); });
    function update() {
      // each option shows how many questions it would leave, given the other filters
      DIMS.forEach(d => { const sel = selects[d.k], base = ALL.filter(q => okExcept(q, d.k)); sel.textContent = '';
        d.opts.forEach(([v, t]) => { const n = v === 'all' ? base.length : base.filter(q => d.test(q, v)).length, c = quiet && d.k === 'tier' && tierRow.querySelector(`[data-v="${v}"] small`); if (c) c.textContent = n; sel.append((d.k === 'obj' && v !== 'all' ? en : el)('option', { value: v, selected: F[d.k] === v, disabled: !n && F[d.k] !== v && v !== 'all' }, `${t} (${n})`)); });
        sel.value = F[d.k]; sel.closest('.qbsel').classList.toggle('set', F[d.k] !== 'all'); });
      [secRow, tierRow].forEach(g => g.querySelectorAll('.chip').forEach(c => { const onn = F[g.dataset.k] === c.dataset.v; c.classList.toggle('on', onn); c.setAttribute('aria-pressed', String(onn)); }));
      sumBox.querySelectorAll('.dstat').forEach(b => { const onn = F.status === b.dataset.v; b.classList.toggle('on', onn); b.setAttribute('aria-pressed', String(onn)); });
      active.textContent = '';
      const on = DIMS.filter(d => F[d.k] !== 'all' && !(quiet && d.k === 'tier'));   // the open tab says the level
      on.forEach(d => { const o = d.opts.find(x => x[0] === F[d.k]); active.append(el('span', { class: 'qbpill' }, quiet && d.k === 'sec' && o ? o[1] : `${d.label}: ${o ? o[1] : F[d.k]}`, el('button', { type: 'button', 'aria-label': `Remove the ${d.label} filter`, onclick: () => { F[d.k] = 'all'; F.n = PAGE; update(); } }, '×'))); });
      if (F.q) active.append(el('span', { class: 'qbpill' }, `Search: “${F.q}”`, el('button', { type: 'button', 'aria-label': 'Clear the search', onclick: () => { F.q = ''; sIn.value = ''; sX.hidden = true; update(); } }, '×')));
      if (on.length || F.q) active.append(el('button', { type: 'button', class: 'qbclear', id: 'bankClear', onclick: () => { Object.assign(F, DEF, { q: '', n: PAGE }); sIn.value = ''; sX.hidden = true; update(); } }, 'Clear all'));
      list = ALL.filter(q => okExcept(q, null)); if (SORT[F.sort]) list = list.slice().sort(SORT[F.sort]);
      tbl.textContent = '';
      if (!quiet) tbl.append(el('div', { class: 'lbrow h' }, el('label', { class: 'qbtick' }, allBox), el('span', { class: 'c-id' }, 'NO.'), el('span', {}, 'QUESTION'), el('span', { class: 'c-set' }, four ? 'LEVEL' : 'SET'), el('span', { class: 'c-st' }, 'STATUS'), el('span', {}, '')));
      list.slice(0, F.n).forEach(q => tbl.append(row(q)));
      if (!list.length) tbl.append(el('div', { class: 'qbempty' }, el('b', { class: 'lex', style: 'font-size:18px' }, 'No questions match these filters'), el('span', { class: 'muted' }, 'Remove a filter or clear them all to see more.'),
        el('button', { type: 'button', class: 'btn small', onclick: () => { Object.assign(F, DEF, { q: '', n: PAGE }); sIn.value = ''; sX.hidden = true; update(); } }, 'Clear all filters')));
      if (list.length > F.n) tbl.append(el('div', { class: 'qbmore' }, el('button', { type: 'button', class: 'btn small', id: 'bankMore', onclick: () => { F.n += PAGE; update(); } }, `Show ${Math.min(PAGE, list.length - F.n)} more (${list.length - F.n} left)`)));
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
          for (const s of u.sections || []) s0.video[s.id] = Object.assign({ pos: 0, stops: {} }, s0.video[s.id], { completed: true }); if (key !== Core.UNIT) await Core.keep(key, s0); }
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
  // a new sitting (first open, or an earlier one whose time ran out unsubmitted): nothing carries over from the old one. Its start on the server's clock says which sitting it is, also when the new one began on another device (SIT-BIND-01). The page loaded again a few seconds after the start is the same sitting: same answers (SIT-FRESH-01).
  // A draft from before 31 December 2026 has no start: with a key it was handed in; an end later than the new one comes from a device clock that was wrong (SIT-KEY-01)
  function sitting(draft, c) { if (draft.at ? Math.abs(draft.at - c.at) > 6e4 : c.fresh && draft.deadline && (draft.key || Math.abs(c.deadline - draft.deadline) > 6e4)) { draft.answers = {}; ['leaves', 'leaveLog', 'inRoom', 'plays', 'key'].forEach(k => delete draft[k]); } draft.deadline = c.deadline; draft.at = c.at; }
  // the server says that the sitting of this page is over (TestRules.sittingOpen): the room closes, and the paper can be opened again
  function sittingOver(x) { if (x.code !== 'old_sitting') return false; UI.testOn = false; UI.testIdx = 0; UI.flags = {}; render(); modal('This sitting is over', errText(x), [{ t: 'OK', cls: 'primary' }]); return true; }
  // An iPad leaves the full screen by itself (a swipe down, its own warning while the learner types), and every time counted as leaving the exam room: there only another tab or app counts (EXAM-IPAD-01). An iPad says it is a Mac, but a Mac has no touch screen.
  const IPAD = navigator.maxTouchPoints > 1 && /^(Mac|iPad|iPhone)/.test(navigator.platform);
  function fsOn() { const d = document.documentElement; Guard.last = Date.now(); try { if (!IPAD && !document.fullscreenElement && d.requestFullscreen) d.requestFullscreen({ navigationUI: 'hide' }).then(() => navigator.keyboard && navigator.keyboard.lock && navigator.keyboard.lock(['Escape'])).catch(() => { }); } catch (e) { } }   // the lock (Chrome, Edge): Escape closes the calculator or a window; held for two seconds it still leaves the full screen (ESC-LEAVE-01)
  function guardOn(route, draft, save) { Guard.on = true; Guard.route = route; Guard.draft = draft; Guard.save = save; document.body.classList.add('exam-mode'); }
  function guardOff() {
    Guard.on = false; Guard.draft = null; Guard.submit = null; document.body.classList.remove('exam-mode'); if (navigator.keyboard && navigator.keyboard.unlock) navigator.keyboard.unlock(); document.querySelectorAll('.leavewarn').forEach(x => x.remove());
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
  document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement && !Guard.exiting && navigator.keyboard && navigator.keyboard.lock) leave('fullscreen'); });   // Safari and Firefox end the full screen with the Escape that should close the calculator: there only another tab or app counts (ESC-LEAVE-02)
  window.addEventListener('beforeunload', e => { if (Guard.on) { e.preventDefault(); e.returnValue = ''; } });
  // Safari goes to a field that is reached with Tab without its scroll-margin: the field came to lie behind the bar of the clock (TAB-BAR-01). Only for the keyboard: a page that moves under a finger loses the press
  document.addEventListener('keyup', e => { const a = document.activeElement, b = document.getElementById('sub'); if (e.code === 'Tab' && Guard.on && b && !b.contains(a) && a.getBoundingClientRect().top < b.getBoundingClientRect().bottom) a.scrollIntoView({ block: 'nearest' }); });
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
  // an answer that was typed and taken away again is none: the bar, the list of questions and the window before the hand-in count alike (the value of a number or of a working is its v)
  const given = r => (r == null ? false : typeof r !== 'object' ? String(r).trim() !== '' : 'v' in r ? given(r.v) : Object.values(r).some(given));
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
    const answered = x => given(draft.answers[x.id]);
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
      card.append(examDeck(L, L.audio, draft, X.save, [L.set && en('span', {}, L.set + ' '), `Read questions ${grp[0]}–${grp[grp.length - 1]} before you play it.`]));
    }
    const onAns = r => { draft.answers[q.id] = r; draft.ts = Date.now(); X.save(); saved.textContent = 'Saved at ' + new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }); drawNav(); };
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
      try { clearInterval(timer); const meta = { leaves: draft.leaves || 0, auto: reason !== 'student', reason, at: draft.at }; guardOff(); await X.onSubmit(draft.answers, draft.key, meta); if (window.Sfx) Sfx.once('da-nop', 'sub:' + draft.key, { keep: true }); UI.testOn = false; UI.testIdx = 0; UI.flags = {}; wait(); }
      catch (x) { wait(); if (sittingOver(x)) return; guardOn(route, draft, X.save); Guard.submit = r => send(r); timer = setInterval(tick, 1000); tick(); modal('Could not submit', errText(x) + ' Your answers are saved as a draft – try again.', [{ t: 'OK', cls: 'primary' }]); }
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
    m.append(prog, el('div', { class: 'exroom' + (calm() ? ' calm qset qroom' : ''), style: 'display:flex;flex-wrap:wrap;gap:26px;align-items:flex-start' }, card,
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
    const quiet = calm();   // Stages 7–9: the name and the facts on squared paper, the rules in words, no clip art
    const ic = (n, c) => (quiet ? null : el('span', { class: 'exi', html: AtomicIcons.html(n, { size: 26, color: c }) }));
    const stat = (icon, c, v, l) => el('div', { class: 'exstat' }, ic(icon, c), el('b', {}, v), ' ', el('small', {}, l));
    const rule = (icon, c, h, d) => el('li', { class: 'exrule' }, ic(icon, c), quiet ? el('b', {}, h) : null, el('span', {}, ...(quiet ? [] : [el('b', {}, h), el('br')]), ...[].concat(d)));
    const facts = el('div', { class: 'exstats' }, stat('list-numbers', '#3E7BD6', String(t.n), 'questions'), stat('star', '#E0A800', String(t.max), 'marks'), stat('clock', '#2EAD6B', t.minutes + ' min', 'time allowed'), stat('target-arrow', '#E5484D', t.passTxt, t.passFor || 'to pass'));
    return el('section', { class: 'card exintro' },
      el('div', { class: 'exhero' }, el('div', {}, quiet && t.small ? el('small', {}, t.small) : null, el('h1', {}, t.title), quiet ? facts : el('p', {}, 'Read the rules, take a breath, then start when you are ready.')), el('span', { class: 'exhero-art', html: window.Art && Art.has('clock') ? Art.svg('clock', 84) : AtomicIcons.html('clock', { size: 56, color: '#222' }) })),
      quiet ? null : facts,
      t.secs && t.secs.length ? el('div', { class: 'exsecs', id: 'examSecs' }, ...t.secs.map(x => el('span', { class: 'exsec' }, el('b', {}, x.name), ` · Q${x.from === x.to ? x.from : `${x.from}–${x.to}`} · ${x.marks} marks`))) : null,
      el('ul', { class: 'exrules' }, rule('clock', '#2EAD6B', 'The clock keeps running', 'It starts when you press Start, even if you leave the page. At 0:00 your answers are handed in.'),
        rule('flag', '#E0A800', t.flag ? 'Flag and come back' : 'Save for later', 'Mark a question and come back to it. No hints or videos during the paper. Answers are saved as you go.'),   // as the button in the room is called
        rule('help-circle', '#E5484D', 'Exam conditions', `The paper opens full screen and the rest of the site is closed. After ${EXAM_MAX_LEAVES - 1} warnings for leaving, the ${EXAM_MAX_LEAVES === 3 ? 'third' : EXAM_MAX_LEAVES + 'th'} time hands your paper in.`),
        ...(quiet ? [rule('trophy', '', 'Marking', (t.extra || []).map(x => el('p', {}, ...[].concat(x))))] : (t.extra || []).map(x => rule('trophy', '#9B5DE5', 'Marking', x)))),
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
    if (ts.state === 'guest') { m.append(guestWall(testWall('End of Unit Test'))); return; }
    if (Core.unitLock()) { m.append(lockScreen(`End of Unit Test ${Core.UNO} needs the Cambridge ${Core.stageName(Core.STAGE)} course`, 'End of Unit Tests are part of the full course. Choose a plan for 6 months or 1 year.', [{ what: `the Cambridge ${Core.stageName(Core.STAGE)} course`, route: 'plans' }])); return; }
    let P, K; try { P = JSON.parse((await (await fetch(`content/eou/${Core.UNIT}.json`)).text()).replaceAll('"img": "', `"img": "media/papers/${Core.UNIT}/`)); if (key) K = await (await fetch(`content/eou/${Core.UNIT}.key.json`)).json(); } catch (e) { return go('test'); }
    await viewPcPrint(null, !!key, { ...P, id: Core.UNIT, subject: Core.IS_MATHS ? 'Mathematics' : 'Science', stage: Core.STAGE, number: 'EOU', kind: 'eou', key: K && K.answers, calculator: !!P.calculator,
      line: `Unit ${Core.UNO} · ${C.unit.title}`, max: CamDocs.eouMax(P), items: [] }, m);
  }
  async function viewTestPrint() {   // public items only, no keys
    const form = utPrintForm(); if (!form) return go('test');
    await viewPcPrint(null, false, utPaper(form, C.tests[form]));
  }
  const testLock = () => lockScreen(`Unit Test ${Core.UNO} needs the Cambridge ${Core.stageName(Core.STAGE)} course`, 'Unit Tests, marking and the certificate are part of the full course. Choose a plan for 6 months or 1 year.', [{ what: `the Cambridge ${Core.stageName(Core.STAGE)} course`, route: 'plans' }]);
  function viewTest() {
    const m = $main(); const ts = Core.testState(st);
    const form = ts.form || (ts.last && ts.last.form) || 'A';
    const where = `Unit ${Core.UNO} › Unit Test`;
    const totalCore = C.sections.reduce((a, s) => a + s.req.length, 0);
    if (ts.state === 'guest') { m.append(guestWall(testWall('Unit Test'))); return; }
    if (ts.state === 'paywall') { m.append(testLock(), ts.last ? el('div', { class: 'btnrow' }, el('a', { class: 'btn', href: '#result' }, 'Results & history')) : ''); return; }
    if (ts.state === 'locked') { m.append(lockScreen(`Unit Test ${Core.UNO} is locked`, `The Unit Test opens when you have ${C.sections[0] && C.sections[0].lesson ? 'read every lesson' : 'watched every video'} and finished all ${totalCore} ${REQW()} questions in this unit.`, ts.miss)); return; }
    if (ts.state === 'pending') { m.append(lockCard(null, '⏳ Awaiting marking', el('p', {}, `Attempt ${ts.last.n} (Paper ${ts.last.form}) has a written answer for a Camday marker to mark. We will notify you when it is done.`), el('div', { class: 'btnrow' }, el('a', { class: 'btn primary', href: '#result' }, 'Results & history'), utPrintLink()))); return; }
    if (ts.state === 'remediate') { const pl = utPrintLink(); m.append(lockScreen('You can\'t retake yet', 'Finish the review questions set for your weaker objectives before you take the equivalent paper.', [{ what: `${ts.left.length} review questions`, route: 'remedial' }]), pl ? el('div', { class: 'btnrow' }, pl) : ''); return; }
    if (ts.state === 'passed') { m.append(lockCard(null, `✓ You have passed Unit Test ${Core.UNO}`, el('div', { class: 'btnrow' }, el('a', { class: 'btn primary', href: '#result' }, 'See results'), el('a', { class: 'btn', href: '#tests' }, 'All tests & exams'), utPrintLink()))); return; }
    const qs = C.tests[form];
    st.last = { route: 'test' };
    const draft = st.test.drafts[form] = st.test.drafts[form] || { answers: {}, ts: Date.now() };
    const running = draft.deadline > Date.now();   // a sitting whose time ran out unsubmitted starts again
    if (!UI.testOn) {
      m.append(examIntro({ title: `Unit Test ${Core.UNO} · Paper ${form}${ts.retake ? ' (equivalent paper)' : ''}`, n: utGroup(qs).pop().qn, max: TestRules.paperMax(qs), secs: paperSecs(utGroup(qs)), minutes: TestRules.UNIT_MINUTES, passTxt: '> 70%', resume: running, print: utPrintLink(), flag: !utRoom(qs), small: C.unit.title,
        extra: [`Pass to complete Unit ${Core.UNO}${document.body.classList.contains('plain') ? '' : ' and earn +100 XP'}. ${qs.some(q => q.teacher) ? 'Chosen and typed answers are marked the moment you hand the paper in; written answers are checked against the mark scheme, and a teacher marks them if needed.' : 'Every answer – chosen or typed – is marked automatically the moment you hand the paper in.'}`],
        start: async ev => { const btn = ev.currentTarget; btn.disabled = true; try { const c = await Core.startClock(Core.UNIT, form); sitting(draft, c); Core.persist(); UI.testOn = true; render(); } catch (x) { btn.disabled = false; modal('Could not open the paper', errText(x), [{ t: 'OK', cls: 'primary' }]); } } }));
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
    const quiet = calm(), noPlan = n => isGuest() || Core.freeMode() && !Core.freeUnit(n), li = Core.levelInfo(), papers = isGuest() ? [] : await Backend.allAttempts(st.id).catch(() => null);   // null: not known, so no paper is called ready
    pageHero('Tests & exams', `Every Unit Test is timed (${TestRules.UNIT_MINUTES} minutes, pass above 70%). ` + (isGuest() ? `Units ${FREE_TWO} open with a free account, the other units with a plan.` : Core.freeMode() ? `Those of Units ${FREE_TWO} are open, the others open with a plan.` : quiet ? 'A test opens when the work of its unit is done.' : "Open any unit's test whenever you are ready."),
      [statCard('📝', `${Object.keys(st.results || {}).filter(k => k.startsWith(`stage${Core.STAGE}-unit`)).length} / ${Core.unitCount()}`, 'Unit Tests passed'), quiet ? null : statCard('⭐', `Level ${li.level}`, `${li.xp} XP`)]);
    const runs = u => Object.values(((Core.S.states[u.id] || {}).test || {}).drafts || {}).some(d => d && d.deadline > Date.now()); let lead = quiet && !Core.INDEX.units.some(runs);   // lead: the one yellow button still has to find its row: the paper whose clock runs, else the first that can be sat or reviewed
    const rows = Core.INDEX.units.map(u => {
      const res = (st.results || {})[u.id]; const state = Core.S.states[u.id] || {}; const core = u.sections ? u.sections.reduce((a, x) => a + (x.r || 8), 0) : 32;
      const coreDone = Object.entries(state.items || {}).filter(([k, v]) => v && v.done && /r\d+$/.test(k)).length;
      // lessons and the unit experiment by the rule of the test itself; the index has no codes of the Core questions, so those are counted
      const sat = (papers || []).filter(a => a.unit === u.id), left = TestRules.missingForTest({ sections: (u.sections || []).map(x => ({ id: x.id, req: [] })) }, state, u.id, sat.length || !papers), films = left.filter(x => x.kind === 'video').length;
      const todo = [films ? `${films} lesson${films === 1 ? '' : 's'}` : '', left.length > films ? 'the unit experiment' : ''].filter(Boolean).join(', ');
      const done = Core.unitOpen(u.id) || Core.S.tester || (coreDone >= core && !left.length), ts = Core.testState(Object.assign({ rem: {} }, state, { test: { attempts: sat, drafts: (state.test || {}).drafts } }), done ? [] : [u], u.n);   // the same words as the unit's own page
      const ready = !!papers && ts.state === 'ready', old = ts.state === 'paywall' && ts.last, waits = ts.state === 'pending' || !!old && old.status === 'pending', again = ts.state === 'remediate';   // old: a paper sat while the plan ran, its marks stay in reach
      const pctCore = Math.round(Math.min(coreDone, core) / core * 100), run = quiet && runs(u), now = run || lead && !res && (ready || again); if (now) lead = false;
      const status = res ? el('span', { class: 'status done' }, `✓ Passed · ${res.pct.toFixed(1)}%`) : ready ? el('span', { class: 'status cur' + (quiet && !run ? ' sr-only' : '') }, run ? 'The clock is running' : 'Ready to take') : waits ? el('span', { class: 'status cur' }, '⏳ Awaiting marking') : again ? el('span', { class: 'status cur' }, `Review first · ${ts.left.length} question${ts.left.length === 1 ? '' : 's'}`)
        : old ? el('span', { class: 'status todo' }, 'Not passed')
        : noPlan(u.n) ? el('span', { class: 'status todo' }, opensWith(u.n))   // no word of readiness for a test that a plan opens (TESTS-LOCK-01)
        : el('span', { class: 'tready' }, quiet ? null : el('span', { class: 'pbar mini' }, el('i', { style: `width:${pctCore}%` })), el('small', {}, `${Math.min(coreDone, core)}/${core} ${REQW()} questions${done ? (papers ? ' · needs the full course' : ' · open it to see if it is ready') : coreDone >= core ? ` · still to do: ${todo}` : ''}`));
      return el('div', { class: 'trow' + (res ? ' passed' : '') + (now ? ' cur' : '') }, unitIcon(u.n), el('span', { class: 'tr-t' }, quiet ? null : el('small', {}, `Unit ${u.n}`), el('b', { 'data-notr': '' }, quiet ? `${u.n} ${u.t}` : u.t), status),
        el('button', { class: 'btn small ' + (now ? 'gold' : quiet ? (ready || again ? '' : 'lnk') : res ? '' : ready ? 'primary' : ''), type: 'button', 'data-unit': u.n, onclick: () => Core.switchUnit(u.n).then(() => go(res || waits || old ? 'result' : again ? 'remedial' : 'test')) }, res || waits || old ? 'Results' : again ? 'Review' : ready ? 'Start' : 'How to open it'));
    });
    const passedN = Object.keys(st.results || {}).filter(k => k.startsWith(`stage${Core.STAGE}-unit`)).length, need = Core.unitCount();
    if (!papers) m.append(el('div', { class: 'banner adv', role: 'status' }, 'We could not load your papers. Check the internet, then open this page again.'));
    m.append(el('section', { class: 'tlist', id: 'testsTable' }, ...rows));
    const how = fold('How Unit Tests work', quiet ? null : `${TestRules.UNIT_MINUTES} minutes, pass above 70%`,
      el('ol', { class: 'tsteps' }, el('li', {}, el('b', {}, 'Get ready'), el('span', {}, FOUR() ? 'Finish every lesson and its required questions (the other Practice questions are optional).' : 'Finish every lesson and Core question of the unit.')), el('li', {}, el('b', {}, 'Sit the test'), el('span', {}, `${TestRules.UNIT_MINUTES} minutes in the exam room. The clock keeps running.`)), el('li', {}, el('b', {}, 'Pass above 70%'), el('span', {}, `Pass all ${need} tests for your ${Core.stageLabel()} certificate – you have ${passedN}.`)))); how.id = 'testsSummary'; m.append(how);
    if ([6, 9].includes(Core.levelOf(Core.STAGE))) m.append(checkpointCard());
    const PCs = await pcList(); if (PCs.length) m.append(progressCard(PCs));
    if (Core.IS_MATHS) m.append(challengeCard());
  }
  const slimCard = (id, title, text, href, label, bid) => el('section', { class: 'card slim', id }, el('div', {}, el('h2', {}, title), el('p', {}, text)), el('a', { class: calm() ? 'btn' : 'btn gold', href, id: bid || null }, label));   // Stages 7–9: these cards are never the next step of a page
  // Maths Challenge sits inside the Maths course (Tests & exams, unit pages), not in the top menu
  function challengeCard() {
    return slimCard('challengeCard', 'Maths Challenge', 'Competition-style papers for able mathematicians, with full solutions.', '#challenge', 'Open Maths Challenge', 'openChallenge');
  }
  /* ---------- Checkpoint (owner, 28 Dec 2026): ten sets in the format of the Cambridge Primary (Stage 6) and Lower Secondary (Stage 9) Checkpoint, three subjects on one page. The papers are rows of
     pc_papers like those of Progress Check (exam room, marking, results, print), but with ids cp6-… and cp9-… and the shelf numbers 16 and 19 in the column stage, so that no list of Progress Check shows them ---------- */
  const isCp = id => /^cp\d-/.test(id), pcKind = P => isCp(P.id) ? 'Checkpoint' : 'Progress Check', pcHome = P => (isCp(P.id) ? '#checkpoint-' : '#pc-') + pcKey(P);
  const CP_NAME = { 6: 'Cambridge Primary Checkpoint', 9: 'Cambridge Lower Secondary Checkpoint' };
  const checkpointCard = () => { const lv = Core.levelOf(Core.STAGE);
    return slimCard('cpCard', 'Checkpoint papers', `Five sets for ${Core.subjectOf(Core.STAGE)} Stage ${lv} in the format of the Checkpoint test. Marked the moment you hand in.`, '#checkpoint-' + Core.STAGE, 'Open Checkpoint'); };

  /* ---------- Progress Check: end-of-year papers read from the Atomic Paper Format (public.pc_papers), laid out like a Cambridge paper ---------- */
  const PC_AREA = { GEN: 'General', LIS: 'Listening', REA: 'Reading', USE: 'Use of English', WRI: 'Writing', NUM: 'Number', ALG: 'Algebra', GEO: 'Geometry and measure', STA: 'Statistics and probability', BIO: 'Biology', CHE: 'Chemistry', PHY: 'Physics', ESS: 'Earth and space', TWS: 'Thinking and working scientifically' };
  const PC_PIC = { BIO: 'seedling', CHE: 'testtube', PHY: 'magnet', ESS: 'earth', TWS: 'magnifier', NUM: 'abacus', ALG: 'mathunknown', GEO: 'setsquare', STA: 'data', REA: 'book', USE: 'pencil', LIS: 'headphones', WRI: 'pen' };   // the topics in the order of the framework, each with its drawing
  const PC_LIST = {}, pcFacts = f => PC_LIST[f] = PC_LIST[f] || fetch(`content/${f}-papers.json`).then(r => r.json()).then(l => Object.fromEntries(l.map(p => [p.id, p]))).catch(() => { delete PC_LIST[f]; return {}; });   // what every paper asks for (PaperCore.facts): its questions, the marks of each topic, with or without a calculator
  const pcEng = p => /^English/.test(p.subject);   // one paper with every skill, five a stage (owner 23 Dec 2026): Set A is Paper 1, Set B Paper 2…
  const pcName = p => { const s = String(p.set_code || p.set || 'A'); return pcEng(p) && !isCp(p.id) ? `Paper ${s.charCodeAt(0) - 64}` : `Set ${s} · Paper ${p.number}`; };
  const cpWhat = p => pcEng(p) ? ['', 'Reading and Usage', 'Listening', 'Writing'][p.number] : /^Math/.test(p.subject) ? (p.number === 1 ? 'No calculator' : 'Calculator') : '';   // what a Checkpoint paper is
  const pcHeard = P => isCp(P.id) && cpWhat(P) === 'Listening' ? P.items : P.items.filter(q => P.items.some(x => x.listen && x.qn === q.qn));   // the questions with a recording: never on paper; in a Checkpoint paper one recording serves several questions
  const pcMaths = P => /^Math/.test(P.subject) ? '1' : null;   // typeset the maths of a Maths paper (web/mathtype.js)
  const pcKey = p => Core.levelOf(p.stage) + ({ Mathematics: 10, Maths: 10, 'English as a Second Language': 20 }[p.subject] || 0);   // papers store the level; course keys are 1–9 Science, 11–19 Maths, 21–29 ESL
  const pcToPrint = g => Core.levelOf(g) <= 2 && /^(Science|Mathematics)$/.test(Core.subjectOf(g));   // English has a listening part, so its papers are done here at every stage
  async function pcList(g, cp) { g = g || Core.STAGE; if (pcToPrint(g)) return pcpList(g); try { return ((await Backend.paper('list', { stage: Core.levelOf(g) + (cp ? 10 : 0) })).papers || []).filter(p => pcKey(p) === g); } catch (e) { return []; } }
  async function pcMine(cp) { if (!st || isGuest()) return []; try { return ((await Backend.paper('mine', { learnerId: st.id })).attempts || []).filter(a => isCp(a.paper) === !!cp); } catch (e) { return []; } }
  function progressCard(list) {
    return slimCard('pcCard', `${list.length} end-of-year papers`, list[0].course ? 'To print and do with a pencil, with an answer key for the adult.' : 'Laid out like the Cambridge test, marked the moment you hand in.', '#pc-' + Core.STAGE, 'Open Progress Check', 'openPc');
  }
  // every paper handed in: when, score, time taken; each opens its own results and mark scheme
  function pcHistory(att, papers) {
    const title = pid => (papers.find(p => p.id === pid) || {}).title || pid, fmt = t => { try { return new Date(t).toLocaleString(DLOC, { day: 'numeric', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' }); } catch (e) { return ''; } };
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
  const seePrices = () => el('a', { class: 'pccgo buy', href: '#pricing' }, svgI('lock', 16), 'See prices');   // a paid paper, for a visitor: an account alone does not open it (PAID-SAID-FREE-01)
  const pcpCard = (p, guest) => { const hard = p.level === 'hard', open = pcpOpen(p), free = p.number <= 2;
    return el('article', { class: 'pcc' + (open ? '' : ' locked'), 'data-level': hard ? 'hard' : 'normal' },
      el('div', { class: 'pcchead' }, el('span', { class: 'pccno', 'aria-hidden': 'true' }, String(p.number).padStart(2, '0')), el('div', {}, el('h3', {}, `Paper ${p.number}`)),
        el('span', { class: 'pccprice ' + (free ? 'free' : 'paid') }, free ? 'Free' : 'Paid')),
      el('div', { class: 'pcctags' }, el('span', { class: 'pcctag ' + (hard ? 'hard' : 'normal') }, hard ? 'Hard' : 'Normal'), el('span', { class: 'pcctag' }, svgI('clock', 14), `${p.minutes} min`), el('span', { class: 'pcctag' }, svgI('star', 14), `${p.max} marks`)),
      guest ? free ? el('a', { class: 'pccgo', href: '#signup' }, 'Sign up to print') : seePrices() : !open ? el('a', { class: 'pccgo buy', href: '#checkout-' + p.course }, svgI('lock', 16), 'Unlock with the course') : el('a', { class: 'pccgo', href: '#pcd-' + p.id }, svgI('download', 16, '#fff'), 'Print the paper'),
      guest || !open ? null : el('div', { class: 'pccmore' }, el('a', { class: 'pccdl ms', href: '#pcms-' + p.id }, svgI('download', 16), 'Answer key'))); };
  async function viewPcPaper(id, key) {
    const m = $main(); let P, K; try { P = JSON.parse((await (await fetch(`content/pcp/${id}.json`)).text()).replaceAll('"img": "', `"img": "media/papers/${id}/`)); if (key) K = await (await fetch(`content/pcp/${id}.key.json`)).json(); } catch (e) { return go('pc'); }
    if (isGuest() || !pcpOpen(P)) return go('pc-' + P.course);
    await viewPcPrint(null, !!key, { ...P, stage: P.course, kind: 'pcp', key: K && K.answers, line: `Paper ${P.number}`, items: [] }, m);
  }
  const pcBand = pct => pct >= 80 ? 'Excellent' : pct >= 60 ? 'Good work' : pct >= 40 ? 'Getting there' : 'Keep practising';
  // the head of the page of the papers, built like the learner's home page: the words and the paper that comes next on the left, what the marks are for on the right (or the guide of the course)
  function pcHead(name, course, text, next, side) {
    const wrap = document.getElementById('wrap'), W = Islands.world(st ? Core.STAGE : 4), T = W && Islands.theme(W); wrap.classList.add('landing'); wrap.style.setProperty('--sea', rgbOf(T ? T.bg : '#EAF0FF'));
    const box = el('section', { class: 'dhero pchead' + (!T ? ' sq' : T.pat === 'stars' ? ' night' : ''), id: 'pcHead' }); if (T) box.innerHTML = Islands.sea(st ? Core.STAGE : 4, 1240, 380);
    box.append(el('div', { class: 'dh-l' }, el('h1', {}, name + ' ', el('span', {}, course)), el('p', {}, text), next || null), el('div', { class: 'dh-r' }, side || hostPic('pch-pic'))); return box;
  }
  const pcNext = ({ small, title, facts = [], act: [t, href, more = {}], other }) => el('section', { class: 'dcont', 'aria-label': small, onclick: e => { if (!e.target.closest('a')) go(href.slice(1)); } }, dpic('dthumb', Art.svg('clipboard', 120)),
    el('div', { class: 'dcont-txt' }, el('small', {}, small), el('h2', {}, title), facts.length ? el('p', { class: 'pcfacts' }, ...facts.map(f => el('span', {}, f))) : null),
    el('div', { class: 'dcont-act' }, el('a', { class: 'btn gold', href, id: 'pcNext', ...more }, t), other ? el('a', { class: 'btn', href: other[1] }, other[0]) : null));
  async function viewPc(stage, cp) {   // cp: the Checkpoint page
    if (cp && ![6, 9].includes(Core.levelOf(stage || Core.STAGE))) stage = Core.STAGE - Core.levelOf(Core.STAGE) + (Core.levelOf(Core.STAGE) < 7 ? 6 : 9);   // the next Checkpoint of the learner's course
    const S = stage || Core.STAGE, base = cp ? '#checkpoint-' : '#pc-', guest = isGuest(), tok = UI.pcTok = (UI.pcTok || 0) + 1, m = $main();
    const [list, all, F] = await Promise.all([pcList(S, cp), guest ? [] : pcMine(cp), pcToPrint(S) ? {} : pcFacts(cp ? 'cp' : 'pc')]); if (tok !== UI.pcTok || $main() !== m) return;   // a newer render owns the page
    const mine = all.filter(a => list.some(p => p.id === a.paper));
    const head = (...x) => m.prepend(pcHead(cp ? 'Checkpoint' : 'Progress Check', `${Core.subjectOf(S).replace(' as a Second Language', '')} Stage ${Core.levelOf(S)}`, cp ? `Practice papers in the format of the Checkpoint test at the end of Stage ${Core.levelOf(S)}, a little harder than the test. Every part is marked when you hand in; then you see the answers step by step.`
      : pcToPrint(S) ? 'Ten questions in every paper, in large print, with an answer key for an adult.' : 'Whole papers laid out like the real end-of-year test. Every part is marked when you hand in; then you see the mark scheme and how your score compares.', ...x));
    // subject filter: only the stage being studied (the level of this course), one tab per subject the learner has at that stage
    const lv = Core.levelOf(S), subs = Core.subjectKeys(lv).filter(g => cp || g === S || !guest && !Core.stageLocked(g) && (Core.enrolled(g) || Core.S.tester)), short = g => ({ Science: 'Science', Mathematics: 'Mathematics' }[Core.subjectOf(g)] || 'English');
    // stage picker: only the stages the learner studies (most learners have one); switching keeps the subject when they have it there
    const mineK = guest ? [S] : [S, ...Core.myCourses().filter(g => !Core.stageLocked(g))], lvs = [...new Set(mineK.map(g => Core.levelOf(g)))].sort((a, b) => a - b);
    const toLv = L => { const ks = mineK.filter(g => Core.levelOf(g) === L); return ks.find(g => Core.subjectOf(g) === Core.subjectOf(S)) || ks.sort((a, b) => a - b)[0]; };
    const stagePick = cp ? el('nav', { class: 'pctabs', 'aria-label': 'Stage' }, ...[6, 9].map(L => el('a', { href: base + (S - lv + L), class: L === lv ? 'on' : '', 'aria-current': L === lv ? 'page' : null }, `Stage ${L}`))) : lvs.length > 1 ? el('label', { class: 'pcflabel pcfsel' }, el('span', { class: 'sr' }, 'Stage'), el('select', { 'aria-label': 'Stage', onchange: ev => go('pc-' + toLv(Number(ev.target.value))) }, ...lvs.map(L => el('option', { value: String(L), selected: L === lv ? '' : null }, `Stage ${L}`)))) : el('span', { class: 'pcflabel' }, `Stage ${lv}`);
    m.append(el('div', { class: 'pcfilter' }, stagePick, el('nav', { class: 'pctabs', 'aria-label': 'Subject' },
      ...subs.map(g => el('a', { href: base + g, class: g === S ? 'on' : '', 'aria-current': g === S ? 'page' : null }, short(g))))));
    const pcp = pcToPrint(S) ? list : [];
    const join = () => pcNext({ small: 'Free with an account', title: cp || !(pcp.length || pcEng(list[0])) ? 'Sets A and B' : 'Papers 1 and 2', act: ['Sign up free', '#signup'] });
    if (pcp.length) { const p = pcp[0]; head(guest ? join() : pcNext({ small: 'Start with', title: `Paper ${p.number}`, facts: [p.minutes + ' minutes', p.max + ' marks'], act: ['Print the paper', '#pcd-' + p.id] }), el('div', { class: 'pctops' }, el('div', { class: 'dh-h' }, el('h2', {}, 'How to do it')), el('ol', {}, ...[['print', 'Print the paper', 'The answer key is a sheet of its own.'], ['pencil', 'Do it with a pencil', `It takes about ${p.minutes} minutes.`], ['symtick', 'Check it together', 'The answer key gives every answer and its marks.']].map(([n, t, x]) => el('li', {}, CamEmoji.el(n, 24), el('b', {}, t), el('p', {}, x)))))); m.append(el('div', { class: 'pcgrid', id: 'pcList' }, ...pcp.map(p => pcpCard(p, guest)))); return; }
    if (!list.length) { head(); const box = el('section', { class: 'card', id: 'pcNone' }, el('p', {}, `${cp ? 'Checkpoint' : 'Progress Check'} papers for ${Core.subjectOf(S)} Stage ${Core.levelOf(S)} are being written. They will appear here as soon as they are ready.`)); m.append(box);
      return; }
    const fdate = t => { try { return new Date(t).toLocaleDateString(DLOC, { day: 'numeric', month: 'short', year: 'numeric' }); } catch (e) { return ''; } };
    // Sets A and B are free; the other sets come with the course (the paper function checks the same rule)
    const PC_FREE = ['A', 'B'], owns = !guest && (Core.enrolled(S) || Core.S.tester || ((Core.S.me || {}).profile || {}).role === 'admin');
    const order = list.slice().sort((x, y) => String(x.set_code).localeCompare(String(y.set_code)) || x.number - y.number), isFree = p => PC_FREE.includes(String(p.set_code || 'A')), may = p => isFree(p) || owns;
    // what the page knows of a paper: its questions, the marks of each topic, and with or without a calculator; nothing when the public list speaks of another edition of the paper
    const f = p => ((F[p.id] || {}).max === p.max ? F[p.id] : {}), calc = p => (cp ? cpWhat(p) : f(p).calc == null ? '' : f(p).calc ? 'Calculator' : 'No calculator'), ways = list.every(p => f(p).calc === p.number - 1), facts = p => [`${p.minutes} minutes`, `${p.max} marks`, f(p).questions && `${f(p).questions} questions`, calc(p)].filter(Boolean);
    // what comes next: the paper whose clock runs, else the first that has not been sat, else the one with the lowest mark
    const lastOf = p => mine.find(a => a.paper === p.id), sit = (small, p, t) => pcNext({ small, title: pcName(p), facts: facts(p), act: [t, '#pcx-' + p.id, { 'data-pc': p.id }] }), runs = order.find(p => { const d = fdLoad('pc' + p.id); return may(p) && d && d.deadline > Date.now(); }), todo = order.find(p => may(p) && !lastOf(p));
    const next = guest ? join() : runs ? sit('The clock is running', runs, 'Continue') : todo ? sit(mine.length ? 'Next paper' : 'Start with', todo, 'Start test') : owns ? sit('Every paper is done. This was your lowest mark', order.slice().sort((x, y) => lastOf(x).pct - lastOf(y).pct)[0], 'Sit again')
      : pcNext({ small: 'The free papers are done', title: 'The other papers open with the course', act: ['Unlock with the course', '#checkout-' + S] });
    // what the marks are for: on average in a paper (in the Checkpoint of English a paper is one skill, so there in a set), and how much of it the learner has got right
    const sets1 = new Set(list.map(p => p.set_code)).size, whole = cp && pcEng(list[0]), per = whole ? sets1 : list.length, sum = whole ? order.filter(p => p.set_code === order[0].set_code).reduce((a, p) => a + p.max, 0) : list[0].max;
    const tops = Object.keys(PC_PIC).map(k => ({ k, n: list.reduce((a, p) => a + ((f(p).topics || {})[k] || 0), 0) / per })).filter(t => t.n); let over = sum - tops.reduce((a, t) => a + (t.m = Math.floor(t.n)), 0);
    tops.slice().sort((x, y) => (y.n - y.m) - (x.n - x.m)).forEach(t => { if (over-- > 0) t.m++; });   // whole marks that add up to the marks of the paper
    tops.forEach(t => { const b = mine.flatMap(a => Object.entries(a.by || {})).filter(([o]) => (PaperCore.AREA[o] || o) === t.k).map(x => x[1]), max = b.reduce((a, x) => a + x.max, 0); t.pct = max ? Math.round(b.reduce((a, x) => a + x.got, 0) / max * 100) : null; });
    const most = Math.max(...tops.map(t => t.n)), seen = tops.some(t => t.pct != null), named = tops.length > 1, vary = !whole && named && new Set(list.map(p => JSON.stringify(f(p).topics))).size > 1;   // named: every course shows its topics, also where all papers share their marks out alike (TOPIC-BARS-01)
    const side = !named ? null : el('div', { class: 'pctops' + (seen ? ' seen' : '') }, el('div', { class: 'dh-h' }, el('h2', {}, whole ? `What the ${sum} marks of a set are for` : `What the ${sum} marks are for`)),
      el('ul', {}, ...tops.map((t, i) => el('li', { class: 'pct' + i }, CamEmoji.el(PC_PIC[t.k], 24), el('b', {}, PC_AREA[t.k]), el('span', {}, `${t.m} marks`), t.pct == null ? null : el('small', {}, `${t.pct}% right`), el('span', { class: 'pctbar', 'aria-hidden': 'true' }, el('i', { style: `width:${t.n / most * 100}%` }, el('i', { style: `width:${t.pct || 0}%` })))))),
      el('p', {}, ...[vary && 'On average in one paper.', seen && 'The dark part of a bar is what you have got right so far.', ways && 'Paper 1 is done without a calculator, Paper 2 with one.'].filter(Boolean).map(x => el('span', {}, x + ' '))));
    head(next, side);
    const seg = p => { const T = f(p).topics, say = T && tops.filter(t => T[t.k]).map(t => `${TR(PC_AREA[t.k])} ${T[t.k]}`).join(', '); return named && T ? el('span', { class: 'pcseg', role: 'img', 'aria-label': say, title: say }, ...tops.map((t, i) => (T[t.k] ? el('i', { class: 'pct' + i, style: `flex-grow:${T[t.k]}` }) : null)).filter(Boolean)) : null; };
    // Stages 7–9: one list by sets. What every paper has in common (same) is said once above it, one: a set is one paper (Progress Check in English), then the two levels are the groups
    const quiet = calm(), same = new Set(list.map(p => p.minutes + '/' + p.max)).size < 2, one = pcEng(list[0]) && !cp;
    const kinds = cp && !same && list.every(p => { const k = list.find(x => x.number === p.number); return k.minutes === p.minutes && k.max === p.max; }) ? [...new Set(order.map(p => p.number))].map(n => order.find(p => p.number === n)) : [];   // the papers of a set in the Checkpoint of English: what each of them is stands once above the sets
    const card = (p, i) => { const a = mine.filter(x => x.paper === p.id), last = a[0], best = a.reduce((b, x) => Math.max(b, x.pct), 0), d = fdLoad('pc' + p.id), going = d && d.deadline > Date.now(), hard = p.level === 'hard';
      const free = isFree(p), open = may(p);
      if (quiet) {   // a tile with the paper and what comes next, or its mark; what belongs to it stands below
        const done = last && !going, mark = last && `${+Number(last.score).toFixed(1)}/${p.max}`, link = (t, href, cls, title) => el('a', { class: 'pccdl' + cls, href, title }, t), sub = [cp && !kinds.length && !ways && cpWhat(p), !same && !kinds.length && `${p.minutes} min · ${p.max} marks`, !done && f(p).questions && `${f(p).questions} questions`, one && free && !owns && 'Free', going && 'The clock is running', !open && last && mark, a.length > 1 && `best ${Math.round(best)}%`].filter(Boolean);
        const tile = guest ? free ? el('a', { class: 'pccgo', href: '#signup' }, 'Sign up to start') : seePrices() : !open ? el('a', { class: 'pccgo buy', href: '#checkout-' + S, title: 'Unlock with the course' }, 'With a plan')
          : done ? el('a', { class: 'pccgo', href: '#pcr-' + p.id, title: 'Results' }, mark) : el('a', { class: 'pccgo', href: '#pcx-' + p.id, 'data-pc': p.id }, going ? 'Continue' : 'Start test'); tile.prepend(el('b', {}, one ? pcName(p) : `Paper ${p.number}`), ' '); { const s = seg(p); if (s) tile.append(s); }
        const more = guest || !open ? [] : [done && el('a', { class: 'pccdl', href: '#pcx-' + p.id, 'data-pc': p.id }, 'Sit again'), cp && cpWhat(p) === 'Listening' ? null : link('PDF', '#pcd-' + p.id, ' pdf', 'Download the question paper (PDF)'), last && !(cp && cpWhat(p) === 'Listening') ? link('Mark scheme', '#pcms-' + p.id, ' ms', 'Download the mark scheme (PDF)') : null, last && going ? link('Results', '#pcr-' + p.id, ' res') : null].filter(Boolean);
        return el('article', { class: 'pcc' + (going ? ' going' : last ? ' sat' : open && !guest ? ' todo' : '') + (open ? '' : ' locked'), 'data-level': hard ? 'hard' : 'normal' }, tile, sub.length ? el('small', {}, ...sub.map(x => el('span', {}, x))) : null, more.length ? el('div', { class: 'pccmore' }, ...more) : null);
      }
      const stat = (l, v, sub) => el('div', { class: 'pccstat' }, el('small', {}, l), el('b', {}, v), sub ? el('span', {}, sub) : null);
      return el('article', { class: 'pcc' + (going ? ' going' : '') + (last ? ' sat' : '') + (open ? '' : ' locked'), 'data-level': hard ? 'hard' : 'normal' },
        el('div', { class: 'pcchead' }, el('span', { class: 'pccno', 'aria-label': `Paper number ${i + 1}` }, String(i + 1).padStart(2, '0')),
          el('div', {}, el('h3', {}, pcName(p)), cp && cpWhat(p) ? el('small', {}, cpWhat(p)) : null),
          el('span', { class: 'pccprice ' + (free ? 'free' : 'paid'), title: free ? 'Free for every learner' : 'Included when you buy this course' }, free ? 'Free' : 'Paid')),
        el('div', { class: 'pcctags' }, cp ? null : el('span', { class: 'pcctag ' + (hard ? 'hard' : 'normal') }, hard ? 'Hard' : 'Normal'), ...(same ? [] : [el('span', { class: 'pcctag' }, svgI('clock', 14), `${p.minutes} min`), el('span', { class: 'pcctag' }, svgI('star', 14), `${p.max} marks`)]), f(p).questions ? el('span', { class: 'pcctag' }, `${f(p).questions} questions`) : null), seg(p),
        going ? stat('Your last score', 'In progress', 'The clock is running') : last ? stat('Your last score', `${+Number(last.score).toFixed(1)}/${p.max}`, `${fdate(last.at)} · best ${Math.round(best)}%`) : null,
        guest ? free ? el('a', { class: 'pccgo', href: '#signup' }, 'Sign up to start') : seePrices()
          : !open ? el('a', { class: 'pccgo buy', href: '#checkout-' + S }, svgI('lock', 16), 'Unlock with the course')
          : el('a', { class: 'pccgo', href: '#pcx-' + p.id, 'data-pc': p.id }, svgI('player-play', 16, '#fff'), going ? 'Continue' : last ? 'Sit again' : 'Start test'),
        guest || !open ? null : el('div', { class: 'pccmore' },
          cp && cpWhat(p) === 'Listening' ? null : el('a', { class: 'pccdl pdf', href: '#pcd-' + p.id, 'data-dl': 'paper', title: 'Download the question paper (PDF)' }, svgI('download', 16), 'Paper PDF'),
          cp && cpWhat(p) === 'Listening' ? null : last ? el('a', { class: 'pccdl ms', href: '#pcms-' + p.id, 'data-dl': 'ms', title: 'Download the mark scheme (PDF)' }, svgI('download', 16), 'Mark scheme')
            : el('span', { class: 'pccdl off', title: 'The mark scheme opens after you have sat this paper once' }, svgI('lock', 16), 'Mark scheme'),
          last ? el('a', { class: 'pccdl res', href: '#pcr-' + p.id }, svgI('chart-bar', 16), 'Results') : null)); };
    // filter: all, Normal (Sets A–E) or Hard (Sets F–J); papers in set order, Paper 1 before Paper 2
    const group = p => (one ? p.level === 'hard' : p.set_code);
    const sets = () => [...new Set(order.map(group))].map(c => { const ps = order.filter(p => group(p) === c), hard = ps[0].level === 'hard', level = hard ? 'Hard' : 'Normal';
      return el('section', { class: 'pcset' + (one ? ' one' : ''), 'data-level': hard ? 'hard' : 'normal' }, el('h3', {}, one ? level : `Set ${c}`, cp || one ? null : el('small', {}, level), !one && !owns && PC_FREE.includes(String(c)) ? el('small', {}, 'Free') : null), ...ps.map(card)); });
    // the yellow button stands at the paper whose clock runs, else at the first that has not been sat, among those the filter shows
    const grid = el('div', { class: quiet ? 'pcsets' : 'pcgrid', id: 'pcList' }, ...(quiet ? sets() : order.map(card)));
    const point = () => { const l = [...grid.querySelectorAll('.pcc:not([hidden])')], x = l.find(c => c.matches('.going')) || l.find(c => c.matches('.todo')); grid.querySelectorAll('.cur').forEach(c => c.classList.remove('cur')); if (x) { x.classList.add('cur'); x.parentElement.classList.add('cur'); } }; if (quiet) point();
    const tabs = el('div', { class: 'pctabs', role: 'tablist', 'aria-label': 'Paper level' }, ...[['all', 'All papers'], ['normal', 'Normal'], ['hard', 'Hard']].map(([k, t], i) => el('button', { type: 'button', role: 'tab', 'aria-selected': String(i === 0), class: i === 0 ? 'on' : '', onclick: ev => {
      tabs.querySelectorAll('button').forEach(b => { b.classList.toggle('on', b === ev.currentTarget); b.setAttribute('aria-selected', String(b === ev.currentTarget)); });
      grid.querySelectorAll('[data-level]').forEach(c => { c.hidden = k !== 'all' && c.dataset.level !== k; }); if (quiet) point(); } }, t, el('small', {}, String(k === 'all' ? list.length : list.filter(p => (p.level === 'hard' ? 'hard' : 'normal') === k).length)))));
    const each = same && (guest || !(runs || todo || owns));   // in the quiet look the head says it of the next paper, where there is one
    const said = (quiet ? [cp && `${list.length} papers`, each && `${list[0].minutes} minutes each`, each && `${list[0].max} marks each`] : cp ? [`${list.length} papers`, same && `${list[0].minutes} minutes each`, 'Sets A and B are free']
      : [`${list.length} papers`, `${[...new Set(list.map(p => p.minutes))].join(' or ')} minutes each`, 'written answers']).filter(Boolean).join(' · ');
    m.append(el('div', { class: 'pctoolbar' }, cp ? null : tabs, said ? el('small', { class: 'muted' }, said) : null, quiet && kinds.length ? el('p', { class: 'pclegend' }, ...kinds.map(p => el('span', {}, el('b', {}, `Paper ${p.number}`), ` ${cpWhat(p)} · ${p.minutes} min · ${p.max} marks`))) : null,
      named ? el('p', { class: 'pclegend' }, ...tops.map((t, i) => el('span', { class: 'pct' + i }, el('i', { 'aria-hidden': 'true' }), PC_AREA[t.k]))) : null), grid);
    if (mine.length && quiet) { const P = mine.map(a => a.pct), H = fold('History', mine.length === 1 ? '1 paper' : `${mine.length} papers · best ${Math.round(Math.max(...P))}% · average ${Math.round(P.reduce((x, y) => x + y, 0) / P.length)}%`, pcHistory(mine, list)); H.id = 'pcHistory'; m.append(H); }   // the last mark of each paper stands in its line
    else if (mine.length) m.append(el('section', { class: 'card pchistcard', id: 'pcHistory' }, el('h2', { style: 'margin:0 0 10px' }, 'History'), pcHistory(mine, list)));
  }

  // lead-in text: plain lines; lines starting with | are a table (first row = heading), lines starting with > a framed reading text ("> # …" its heading, a bare ">" a new paragraph)
  function pcLead(txt) {
    const box = en('div', { class: 'pclead' }); let rows = null, fr = null, para = null;
    const framed = l => { if (!fr) box.append(fr = el('div', { class: 'pctext' })); const t = l.replace(/^>\s?/, ''); if (!t) para = null; else if (/^# /.test(t)) { para = null; fr.append(el('h4', {}, t.slice(2))); } else if (para) para.append(el('br'), ...rich(t)); else fr.append(para = el('p', {}, ...rich(t))); };
    const flush = () => { if (!rows) return; const [h, ...b] = rows; box.append(el('table', { class: 'pctable' }, el('thead', {}, el('tr', {}, ...h.map(c => el('th', {}, c)))), el('tbody', {}, ...b.map(r => el('tr', {}, ...r.map(c => el('td', {}, ...rich(c)))))))); rows = null; };
    String(txt || '').split('\n').forEach(l => { if (/^\|/.test(l)) (rows = rows || []).push(l.replace(/^\||\|$/g, '').split('|').map(c => c.trim())); else if (/^>/.test(l)) { flush(); framed(l); } else { flush(); fr = para = null; if (l.trim()) box.append(el('p', {}, l)); } });
    flush(); return box;
  }
  // a picture that did not come on a weak connection is asked for again: after 5 s, later once a minute, at once when the network is back, and only while it is on the page (FIG-RETRY-03)
  const comesBack = img => { let ms = 5000; img.addEventListener('error', () => { const go = () => { clearTimeout(w); removeEventListener('online', go); if (img.isConnected) img.src = img.src; }, w = setTimeout(go, ms); ms = Math.min(ms * 2, 60000); addEventListener('online', go); }); return img; };
  const pcImg = (P, q) => q.img ? el('figure', { class: 'pcfig' }, comesBack(el('img', { src: `media/papers/${P.id}/${q.img}`, alt: q.cap || 'diagram', loading: 'lazy' }))) : null;   // the caption is only alt text: it often holds the data the question asks the learner to read
  // a paper one page at a time: a question with no text, recording or picture of its own stays with the one whose text it asks about; the heading of a section stands on each of its pages
  const pcPages = P => pcGroups(P.items).reduce((a, g) => { const f = g.parts[0], p = a[a.length - 1], h = p && p[0].parts[0]; if (h && f.sec && f.sec === h.sec && (h.lead || h.listen) && !(f.lead || f.listen || f.share || f.pics)) p.push(g); else a.push([g]); return a; }, []);
  const pageNo = pg => pg.length > 1 ? `${pg[0].qn}–${pg[pg.length - 1].qn}` : String(pg[0].qn);
  function sheetParts(sheet, pages, marks, at) {
    if (pages.length < 2) return []; sheet.classList.add('paged'); sheet.querySelectorAll('.pcsecname').forEach(x => x.remove());
    return inParts(pages.map(pg => { const qs = pg.map(g => sheet.querySelector('#pcq' + g.qn)), sec = pg[0].parts[0].sec; if (!sec) return qs; const h = el('h3', { class: 'pcsecname' }, 'Section ' + sec); qs[0].before(h); return [h, ...qs]; }), marks, at);
  }
  const pcGroups = items => { const g = []; items.forEach(q => { const l = g[g.length - 1]; if (l && l.qn === q.qn) l.parts.push(q); else g.push({ qn: q.qn, parts: [q] }); }); return g; };
  const pcSol = s => s.svg ? el('figure', { class: 'pcfig pcsol' }, el('img', { src: 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(s.svg), alt: 'The answer as a drawing' })) : null;   // comes with the marks, never before
  const pcAudio = (P, L) => /[:/]/.test(L.audio) ? L.audio : `media/papers/${P.id}/${L.audio}`;
  function pcSheet(P, partBody, deck) {   // the paper: cover line, then each question with its parts and marks; deck(first part): what stands for its recording
    const sheet = el('article', { class: 'pcsheet' + (pcEng(P) ? ' eng' : '') + (isCp(P.id) ? ' cp' : ''), id: 'pcSheet', 'data-maths': pcMaths(P) }, el('header', { class: 'pccover' }, el('div', {}, el('span', { class: 'pctag ' + String(P.subject).toLowerCase().slice(0, 3) }, P.tag || pcKind(P).toUpperCase()), el('b', {}, P.subject), el('span', {}, P.line || [`Stage ${Core.stageNo(P.stage)}`, pcName(P), isCp(P.id) && cpWhat(P)].filter(Boolean).join(' · '))), el('div', { class: 'pccover-r' }, P.tag || isCp(P.id) ? null : pcLevel(P.level), el('span', { class: 'pcchip' }, svgI('clock', 16), `${P.minutes} minutes`), el('span', { class: 'pcchip' }, svgI('star', 16), `${P.max} marks`))));
    let sec = ''; pcGroups(P.items).forEach(g => { const first = g.parts[0]; if (first.sec && first.sec !== sec) sheet.append(el('h3', { class: 'pcsecname' }, 'Section ' + (sec = first.sec)));
      const qe = el('section', { class: 'pcq', id: 'pcq' + g.qn }, el('span', { class: 'pcqn' }, String(g.qn)), el('div', { class: 'pcqbody' }, first.say ? el('button', { type: 'button', class: 'btn small ghost pcsay noprint', title: first.say.t, 'data-notr': '', onclick: () => Primary.play(pcAudio(P, first.say), 1, first.say.t) }, el('span', { 'data-tr': '' }, '🔊 Read it to me')) : null, first.lead ? pcLead(first.lead) : null, first.share ? QE.contextBox(first.share) : null, first.pics ? QE.picStrip(first.pics) : null, pcImg(P, first), first.listen && deck ? deck(first) : null));
      g.parts.forEach((q, k) => { const solo = g.parts.length === 1;
        const pe = el('div', { class: 'pcpart', id: 'pcp-' + q.id }, solo ? null : el('span', { class: 'pcpl' }, `(${q.part})`), el('div', { class: 'pcpbody' }, k > 0 ? pcImg(P, q) : null, en('p', { class: 'pcprompt' }, String(q.prompt || '').replace(/ _(?= |$)/g, '\u00a0_'))), el('span', { class: 'pcmk', title: `${q.pts} mark${q.pts > 1 ? 's' : ''}` }, `[${q.pts}]`));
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
  function pcNotesSave(n) { try { localStorage.setItem(pcNotesKey(), JSON.stringify(n)); } catch (e) { } if (st && !isGuest()) Core.keep('pcnotes', n); }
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
    const head = el('div', { class: 'calchead' }, el('b', {}, 'Scientific calculator'), el('span', { class: 'muted' }, 'degrees'),
      el('button', { type: 'button', class: 'btn small ghost', id: 'calcMin', 'aria-label': 'Make the calculator small', onclick: () => { S.min = !S.min; box.classList.toggle('min', S.min); } }, '–'),
      el('button', { type: 'button', class: 'btn small ghost', id: 'calcClose', 'aria-label': 'Close the calculator', onclick: () => { S.open = false; box.remove(); const t = document.getElementById('pcTools'); if (t && document.activeElement === document.body) t.focus({ preventScroll: true }); } }, '✕'));
    const box = el('div', { class: 'calc' + (S.min ? ' min' : ''), id: 'pcCalc', role: 'dialog', 'aria-label': 'Scientific calculator', tabindex: '-1' }, head, el('div', { class: 'calcbody' }, scr, res, keys));
    const place = () => Object.assign(box.style, { left: `min(${S.x}px, 100vw - 300px)`, top: `min(${S.y}px, 100vh - 60px)`, right: 'auto', bottom: 'auto' }); if (S.x != null) place();   // min: still in reach when the screen has been turned
    head.addEventListener('pointerdown', ev => { if (ev.target.closest('button')) return; const r = box.getBoundingClientRect(), dx = ev.clientX - r.left, dy = ev.clientY - r.top; head.setPointerCapture(ev.pointerId);
      const mv = e => { S.x = Math.max(0, Math.min(innerWidth - r.width, e.clientX - dx)); S.y = Math.max(0, Math.min(innerHeight - 40, e.clientY - dy)); place(); };
      const up = () => { head.removeEventListener('pointermove', mv); head.removeEventListener('pointerup', up); }; head.addEventListener('pointermove', mv); head.addEventListener('pointerup', up); });
    box.addEventListener('keydown', e => { if (e.key === 'Escape' && !S.expr) return;   // nothing to clear: the exam room closes it
      const m = { Enter: '=', '=': '=', Backspace: 'DEL', Escape: 'AC', '*': '×', '/': '÷', '^': '^' }[e.key] || (/^[\d.+\-()%]$/.test(e.key) ? e.key : null); if (!m || e.target.closest('input,textarea')) return; e.preventDefault(); put(m); });
    S.open = true; draw(); return box;
  }
  async function viewPcExam(id) {
    const m = $main(); if (isGuest()) { m.append(guestWall(`Sign up free to sit a ${pcKind({ id })} paper`)); return; }
    let P; try { P = (await Backend.paper('get', { id, learnerId: st.id })).paper; } catch (x) { m.append(el('section', { class: 'card' }, el('h2', {}, 'This paper is not open for you'), el('p', {}, x && x.code === 'not_enrolled' ? 'This paper is part of the course for this stage.' : errText(x)), el('a', { class: 'btn small', href: isCp(id) ? '#checkpoint' : '#pc' }, isCp(id) ? '← Checkpoint' : '← Progress Check'))); return; }
    const dk = 'pc' + id, draft = fdLoad(dk) || { answers: {}, ts: Date.now() }, save = () => fdSave(dk, draft);
    const title = calm() ? `${pcName(P)} · ${pcKind(P)}` : isCp(id) ? P.title : `${P.title} · Progress Check`, nQ = pcGroups(P.items).length;   // Stages 7–9: what tells this paper from the others comes first, a phone cuts the end of the line
    if (!UI.testOn || UI.examKey !== 'P' + id) {
      UI.testOn = false;
      m.append(examIntro({ title, small: [`${Core.subjectOf(pcKey(P))} Stage ${Core.levelOf(P.stage)}`, isCp(id) && cpWhat(P)].filter(Boolean).join(' · '), n: nQ, max: P.max, minutes: P.minutes, secs: paperSecs(P.items), passTxt: '50%', resume: draft.deadline > Date.now(),
        extra: [[...((P.note || '').match(/[^.!?]+[.!?]+/g) || []).map(t => t.trim()).filter(t => !/Camday/.test(t)), 'Every part is marked when you hand in, and you then see the mark scheme.'].map(t => el('span', {}, t + ' ')),
          ...(P.items.some(q => q.listen) ? ['Turn your sound on first. You can play each recording twice; its words are shown after you hand in.'] : []), ...(P.items.some(q => q.type === 'para') ? ['Your writing gets one mark for each point of the task. A teacher or parent can check the English with the model answer.'] : [])],
        start: async ev => { const btn = ev.currentTarget; btn.disabled = true; try { const c = await Backend.paper('start', { id, learnerId: st.id }); Object.assign(draft, fdLoad(dk)); sitting(draft, { at: Date.parse(c.startedAt), fresh: c.fresh, deadline: Number(c.deadline) - Date.parse(c.now) + Date.now() }); save(); UI.testOn = true; UI.examKey = 'P' + id; render(); }
          catch (x) { btn.disabled = false; modal('Could not open the paper', errText(x), [{ t: 'OK', cls: 'primary' }]); } } }));
      return;
    }
    paperRoom({ key: id, P, title, badge: pcKind(P).toUpperCase(), draft, save, seed: st.id + 'P' + id,
      submit: async (answers, clientKey, meta) => { await Backend.paper('submit', { id, learnerId: st.id, answers, clientKey, meta }); try { localStorage.removeItem(fdKey(dk)); } catch (e) { } },
      done: () => go('pcr-' + id),
      quit: async () => { try { await Backend.paper('quit', { id, learnerId: st.id }); } catch (e) { } try { localStorage.removeItem(fdKey(dk)); } catch (e) { } go(pcHome(P).slice(1)); } });   // back to this paper's stage, not the learner's current one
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
    const answered = q => given(draft.answers[q.id]);
    const prog = el('div', { class: 'exprog', role: 'progressbar', 'aria-label': 'Parts answered', 'aria-valuemin': '0', 'aria-valuemax': String(P.items.length) }, el('i'), el('span'));
    const drawProg = () => { const n = P.items.filter(answered).length; prog.firstChild.style.width = (n / P.items.length * 100) + '%'; prog.lastChild.textContent = `${n} of ${P.items.length} parts answered`; prog.setAttribute('aria-valuenow', String(n)); };
    const N = pcNotes(), drawer = el('aside', { class: 'pcdrawer', id: 'pcDrawer', hidden: true, tabindex: '-1', 'aria-live': 'polite' });
    const shut = () => { if (drawer.contains(document.activeElement)) document.getElementById('pcTools').focus({ preventScroll: true }); drawer.hidden = true; };   // the focus goes back to the button Tools, unless the learner has gone on
    const openDrawer = (title, body, cls) => { drawer.className = 'pcdrawer' + (cls ? ' ' + cls : ''); drawer.innerHTML = ''; drawer.append(el('div', { class: 'pcdhead' }, el('b', {}, title), el('button', { class: 'btn small ghost', type: 'button', 'aria-label': 'Close', onclick: shut }, 'Close')), body); drawer.hidden = false; drawer.focus({ preventScroll: true }); };
    const wordsList = () => { const mine = N.words.filter(w => w.paper === id); return mine.length ? el('ul', { class: 'pcwords' }, ...mine.map(w => el('li', {}, en('b', {}, w.w), w.ctx ? en('small', {}, w.ctx) : null,
      el('button', { class: 'btn small ghost', type: 'button', 'aria-label': 'Remove ' + w.w, onclick: () => { N.words.splice(N.words.indexOf(w), 1); pcNotesSave(N); drawTools(); showWords(); } }, 'Remove')))) : el('p', { class: 'muted' }, 'No words yet. Select a word in the paper and press "Save word", or type it here.'); };
    const addWord = (w, ctx) => { w = String(w || '').trim().replace(/^[^\w]+|[^\w]+$/g, '').slice(0, 40); if (!w || N.words.some(x => x.paper === id && x.w.toLowerCase() === w.toLowerCase())) return false;
      N.words.push({ w, ctx: String(ctx || '').trim().slice(0, 160), paper: id, at: Date.now() }); pcNotesSave(N); drawTools(); return true; };
    const showWords = () => { const inp = el('input', { type: 'text', id: 'pcWordIn', placeholder: 'Type a word to learn', maxlength: '40' });
      openDrawer('My words', el('div', {}, el('form', { class: 'pcwordadd', onsubmit: ev => { ev.preventDefault(); if (addWord(inp.value)) { showWords(); document.getElementById('pcWordIn').focus(); } } }, inp, el('button', { class: 'btn small primary', type: 'submit' }, 'Save')), wordsList())); };
    const savedN = () => Object.values(N.qs).filter(x => x.paper === id).length;
    // the dock: always on screen (beside the paper on a wide screen, else in the bar of the clock), so no tool needs scrolling to
    const dock = el('nav', { class: 'pcdock', id: 'pcDock', 'aria-label': 'Exam tools' });
    const jump = q => { if (Q.show) Q.show(pageOf(q)); const t = document.getElementById('pcp-' + q.id); if (t) { t.scrollIntoView({ behavior: 'smooth', block: 'center' }); t.tabIndex = -1; setTimeout(() => (t.querySelector('input:not([type=hidden]),textarea') || t).focus({ preventScroll: true }), 400); } if (window.innerWidth < 700) drawer.hidden = true; };
    // compact picker: one small tile per part, two questions to a row; a single-part question shows its number, not a tick
    const showNav = () => { const n = P.items.filter(answered).length;
      openDrawer('List of questions', el('div', {}, el('p', { class: 'pcnavsum' }, el('b', {}, String(n)), ` of ${P.items.length} parts answered`, el('span', { class: 'pcnavbar' }, el('i', { style: `width:${n / P.items.length * 100}%` }))),
        el('div', { class: 'pcnav' }, ...pcGroups(P.items).map(g => el('div', { class: 'pcnavq' + (g.parts.every(answered) ? ' done' : '') }, el('b', {}, String(g.qn)),
          ...g.parts.map(q => el('button', { type: 'button', class: (answered(q) ? 'ans' : '') + (N.qs[q.id] ? ' saved' : ''), 'aria-label': `Question ${q.qn}${g.parts.length > 1 ? '(' + q.part + ')' : ''}${answered(q) ? ', answered' : ''}${N.qs[q.id] ? ', saved for later' : ''}`, onclick: () => jump(q) }, g.parts.length > 1 ? q.part : '•'))))),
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
    const dockBtn = (idn, ic, label, on, extra, cls, hint) => el('button', { type: 'button', id: idn, class: 'pcdbtn t-' + ic + (cls || ''), role: 'menuitem', onclick: () => { setTools(false); document.getElementById('pcTools').focus({ preventScroll: true }); on(); } }, pcSvg(ic), el('span', { class: 'pcdl' }, label, hint ? el('small', {}, hint) : null), extra || null);
    // Escape closes what lies on top: the list of tools, the drawer, the calculator (one with a calculation in it is cleared first)
    const esc = e => { if (!dock.isConnected) return document.removeEventListener('keydown', esc); if (e.key !== 'Escape' || e.defaultPrevented || e.target.closest('.modal-bg')) return; const c = document.getElementById('calcClose');
      if (toolsOpen) { setTools(false); document.getElementById('pcTools').focus({ preventScroll: true }); } else if (!drawer.hidden && !e.target.closest('#pcCalc')) shut(); else if (c) c.click(); };
    document.addEventListener('keydown', esc);
    document.addEventListener('click', e => { if (toolsOpen && !dock.contains(e.target)) setTools(false); });
    const calcHost = el('div', { class: 'calchost' }); if ((ExamTools.calcAllowed(P) || P.calculator) && UI.calc && UI.calc.id === id && UI.calc.open) calcHost.append(calcPanel(id));   // reopened after a re-render with its working kept
    const drawTools = () => { const had = dock.contains(document.activeElement); dock.innerHTML = ''; const nW = N.words.filter(w => w.paper === id).length, menu = el('div', { class: 'pcmenu', role: 'menu', 'aria-label': 'Exam tools' });
      menu.append(dockBtn('pcNav', 'nav', 'List of questions', showNav, savedN() ? el('em', { id: 'pcSavedN' }, String(savedN())) : null, ''));
      if (P.subject === 'Science') menu.append(dockBtn('pcPeriodic', 'pt', 'Periodic table', () => openDrawer('Periodic Table', periodicTable(drawer), 'pcdpt'), null, '', '118 elements'));
      if (/^Math/.test(P.subject) || P.calculator) { const ok = ExamTools.calcAllowed(P) || !!P.calculator, cb = dockBtn('pcCalcBtn', 'calc', 'Open the calculator', () => { if (!document.getElementById('pcCalc')) calcHost.append(calcPanel(id)); document.getElementById('pcCalc').focus(); }, null, '', ok ? 'Allowed in this paper' : `Not allowed in Paper ${P.number || 1}`);
        cb.disabled = !ok; menu.append(cb); }
      menu.append(dockBtn('pcWords', 'words', 'My words', showWords, nW ? el('em', {}, String(nW)) : null, ''), dockBtn('pcNotes', 'notes', 'Rough notes', showNotes, null, ''),
        Object.assign(dockBtn('pcBig', 'big', big ? 'Normal text' : 'Bigger text', () => { big = !big; try { localStorage.setItem('atomic.pcbig', big ? '1' : '0'); } catch (e) { } sheet.classList.toggle('pcbig', big); drawTools(); }, null, big ? ' on' : ''), { ariaPressed: String(big) }),
        X.quit ? dockBtn('pcQuitTop', 'leave', 'Leave the paper', () => quit(), null, '') : '');
      const fab = el('button', { type: 'button', id: 'pcTools', class: 'pcfab', 'aria-haspopup': 'menu', 'aria-expanded': String(toolsOpen), onclick: e => { e.stopPropagation(); setTools(!toolsOpen); if (toolsOpen) menu.firstChild.focus({ preventScroll: true }); } }, pcSvg('tools'), el('span', {}, 'Tools'), savedN() + nW ? el('em', {}, String(savedN() + nW)) : null);
      dock.append(menu, fab); dock.classList.toggle('open', toolsOpen); if (had) fab.focus({ preventScroll: true }); };
    drawTools();
    // on a phone one question at a time under its numbers; a laptop keeps the whole paper on one page, like the printed test (ONE-BY-ONE-01)
    const pages = pcPages(P), pageOf = q => pages.findIndex(p => p.some(g => g.parts.includes(q))), tone = p => p.every(g => g.parts.every(answered)) ? 'has' : ''; let Q = [];
    const sheet = pcSheet(P, (q, host) => { if (q.teacher) host.append(el('p', { class: 'muted pcteach' }, q.type === 'para' ? 'Written paragraph: checked against the mark scheme, a teacher marks it if needed.' : 'Marked by a Camday marker.'));   // Unit Test written answers (Check Progress has none)
      QE.renderBody(q, host, { seed: X.seed, resp: draft.answers[q.id], onChange: r => { draft.answers[q.id] = r; draft.ts = Date.now(); save(); saved.textContent = 'Saved at ' + new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }); drawProg(); if (Q.mark) { const k = pageOf(q); Q.mark(k, tone(pages[k])); } } });
      host.querySelectorAll('textarea:not(.para)').forEach(x => { x.placeholder = 'Write your answer here'; }); host.querySelectorAll('input[type=text]:not([placeholder])').forEach(x => { x.placeholder = ' '; });   // lets CSS tell empty boxes from written ones
      const on = () => !!N.qs[q.id], b = el('button', { class: 'pcsave' + (on() ? ' on' : ''), type: 'button', 'data-save': q.id, 'aria-pressed': String(on()) });
      const draw = () => { b.className = 'pcsave' + (on() ? ' on' : ''); b.setAttribute('aria-pressed', String(on())); b.textContent = on() ? '★ Saved for later' : '☆ Save for later'; }; draw();
      b.onclick = () => { if (on()) delete N.qs[q.id]; else N.qs[q.id] = { paper: id, at: Date.now() }; pcNotesSave(N); draw(); drawTools(); }; host.append(b); },
      q => examDeck(q.listen, pcAudio(P, q.listen), draft, save, [q.listen.set && en('span', {}, q.listen.set + ' '), 'Read the questions before you play the recording.']));
    // select a word in the paper → "Save word"
    const pick = el('button', { class: 'btn small primary pcpick', id: 'pcPick', type: 'button', hidden: true }, 'Save word');
    const onSel = () => setTimeout(() => { const sel = window.getSelection(), w = sel ? String(sel).trim() : '';
      if (!w || w.length > 40 || /\s{2,}|\n/.test(w) || (sel.anchorNode && sel.anchorNode.parentElement && sel.anchorNode.parentElement.closest('input,textarea'))) { pick.hidden = true; return; }
      const r = sel.getRangeAt(0).getBoundingClientRect(); pick.style.left = Math.max(8, r.left + window.scrollX) + 'px'; pick.style.top = (r.bottom + window.scrollY + 6) + 'px'; pick.hidden = false;
      pick.onclick = () => { const ctx = sel.anchorNode && sel.anchorNode.parentElement ? sel.anchorNode.parentElement.textContent : ''; if (addWord(w, ctx)) toast(`“${w}” saved to My words`); pick.hidden = true; sel.removeAllRanges(); }; }, 0);
    sheet.addEventListener('mouseup', onSel); sheet.addEventListener('touchend', () => setTimeout(onSel, 350));   // phones: the selection settles after the long press
    if (window.ResizeObserver) new ResizeObserver(() => { if (!pick.hidden) onSel(); }).observe(sheet);   // the phone is turned: the button follows its word
    async function send(reason) {
      if (UI.submitting) return; UI.submitting = true; reason = typeof reason === 'string' ? reason : 'student';
      draft.key = draft.key || (crypto.randomUUID ? crypto.randomUUID() : String(Date.now()) + Math.random()); save();
      const wait = modal('Marking…', 'Please keep this page open.', []);
      try { clearInterval(timer); guardOff(); pick.hidden = true; if (window.Primary) Primary.stop(); await X.submit(draft.answers, draft.key, { leaves: draft.leaves || 0, auto: reason !== 'student', reason, at: draft.at });
        pick.remove(); UI.testOn = false; UI.examKey = null; wait(); X.done(); }
      catch (x) { wait(); if (sittingOver(x)) return; guardOn(route, draft, save); Guard.submit = r => send(r); timer = setInterval(tick, 1000); tick(); modal('Could not hand in', errText(x) + ' Your answers are saved on this device – try again.', [{ t: 'OK', cls: 'primary' }]); }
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
    document.querySelectorAll('.pcpick').forEach(x => x.remove()); document.body.append(pick); sheet.classList.toggle('pcbig', big); if (matchMedia('(max-width:640px),(max-width:960px) and (max-height:500px)').matches) Q = sheetParts(sheet, pages, pages.map(p => [pageNo(p), tone(p)]), Math.max(0, pages.findIndex(p => !tone(p))));
    document.querySelector('#sub .subbar-in').append(dock);   // the tools belong to the bar of the clock: a round button over the page covered marks and answer boxes (TOOLS-COVER-01). Only the stylesheet makes it a round button, where the paper leaves a margin, so nothing has to follow when the screen is turned (TURN-COVER-01)
    m.append(prog, drawer, calcHost, Q[0] || '', sheet, Q[Q.length - 1] || '', el('div', { class: 'pcend' }, el('p', { class: 'muted' }, Q.show ? '' : el('span', {}, 'End of paper.'), ' ', saved), el('span', { class: 'btnrow', style: 'margin:0' }, X.quit ? el('button', { class: 'btn ghost', type: 'button', id: 'pcQuit', onclick: quit }, 'Leave the paper') : null, el('button', { class: 'btn primary big', type: 'button', id: 'submitTest', onclick: () => finish(false) }, 'Finish and hand in'))));
  }
  // printed graph part: an empty square grid with the axes and their numbers, to plot on by hand
  function pcGrid(q) {
    const X = q.x, Y = q.y, nx = Math.round((X.max - X.min) / X.step), ny = Math.round((Y.max - Y.min) / Y.step), c = Math.min(28, 420 / Math.max(nx, ny));
    const yv = j => +(Y.min + j * Y.step).toFixed(3), L = Math.max(40, Math.max(...[0, ny].map(j => String(yv(j)).length)) * 6.6 + 12), T = 24;   // room for the widest y number and the y-axis title
    const kx = GradeCore.tickEvery(c, [X.min, X.max]), ky = GradeCore.tickEvery(c, [], 11, true), W = nx * c + L + 20, H = ny * c + T + 40;
    const px = v => L + (v - X.min) / X.step * c, py = v => T + (Y.max - v) / Y.step * c; let g = '';
    for (let i = 0; i <= nx; i++) { const v = +(X.min + i * X.step).toFixed(3), x = px(v); g += `<line x1="${x}" y1="${T}" x2="${x}" y2="${py(Y.min)}" stroke="${i === 0 || v === 0 ? '#222222' : '#CACACA'}"/>` + (i % kx ? '' : `<text x="${x}" y="${py(Y.min) + 16}" text-anchor="middle" font-size="11">${v}</text>`); }
    for (let j = 0; j <= ny; j++) { const v = yv(j), y = py(v); g += `<line x1="${L}" y1="${y}" x2="${px(X.max)}" y2="${y}" stroke="${j === 0 || v === 0 ? '#222222' : '#CACACA'}"/>` + (j % ky ? '' : `<text x="${L - 6}" y="${y + 4}" text-anchor="end" font-size="11">${v}</text>`); }
    const box = el('div', { class: 'pcgrid' }); box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" width="${W}" style="max-width:100%;height:auto" role="img" aria-label="Grid to plot on">${g}<text x="${px(X.max)}" y="${py(Y.min) + 34}" text-anchor="end" font-size="12">${X.label || 'x'}</text><text x="${L}" y="${T - 10}" font-size="12">${Y.label || 'y'}</text></svg>`; return box;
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
      case 'table': return GradeCore.tableText(q, (c, i, j) => c && c.blank ? ((r || {})[i] || {})[j] || '…' : null);
      case 'graph': return (r.pts || []).map(p => `(${p[0]}, ${p[1]})`).join(' ') || '—';
      case 'steps': return [].concat(r.w || []).filter(x => String(x).trim()).concat(r.v != null && String(r.v).trim() ? ['Answer: ' + r.v] : []).join('  →  ') || '—';
      case 'grid': return (q.rows || []).map((row, i) => `${row.l}: ${[].concat((r || [])[i] || []).filter(Boolean).join(' ') || '…'}`).join('; ');   // Unit Test grids (Check Progress has none)
      default: return String(r);
    }
  }
  // Download: the question paper (anyone who may sit it) or the mark scheme (only after one hand-in: the keys come from the
  // server's `result`, never sooner). Printed through the browser's "Save as PDF", with a copy line on every page.
  async function viewPcPrint(id, ms, P0, m = $main()) {   // P0: a paper already in hand (the Unit Test), printed the same way
    let P = P0, R, ut = !!P0; if (ut) id = P0.id + '-' + P0.number;
    const pcp = ut && P0.kind === 'pcp', eou = ut && (P0.kind === 'eou' || pcp), eouName = pcp ? 'Progress Check' : 'End of Unit Test', young = pcp || ut && P0.young;   // both: a paper in sections with a separate answer key (CamDocs.eouSheet); young: large print for Stages 1–2
    try { if (ut) { } else if (ms) { R = await Backend.paper('result', { id, learnerId: st.id }); P = R.paper; } else P = (await Backend.paper('get', { id, learnerId: st.id })).paper; }
    catch (x) { m.append(el('section', { class: 'card', id: 'pcPrintNo' }, el('h2', {}, ms ? 'The mark scheme is not open yet' : 'This paper is not open for you'),
      el('p', {}, ms ? 'The mark scheme opens after you have sat this paper once. Sit it first, then download the mark scheme.' : 'This paper is part of your course plan.'),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn small primary', href: '#pcx-' + id }, 'Sit the paper'), el('a', { class: 'btn small', href: isCp(id) ? '#checkpoint' : '#pc' }, 'All papers')))); return; }
    // Listening is sat on the platform only, never on paper (owner 23 Dec 2026): the printed paper and mark scheme leave its questions out
    const heard = ut ? [] : pcHeard(P), hmk = heard.reduce((t, q) => t + q.pts, 0);
    if (hmk && hmk === P.max) { m.append(el('section', { class: 'card', id: 'pcPrintNo' }, el('h2', {}, 'This is a listening paper'), el('p', {}, 'Do it here on Camday with the sound on. It has no printed copy.'),
      el('div', { class: 'btnrow' }, el('a', { class: 'btn small primary', href: '#pcx-' + id }, 'Sit the paper'), el('a', { class: 'btn small', href: pcHome(P) }, 'All papers')))); return; }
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
      else if (q.type === 'mcq') host.append(el('ul', { class: 'pcopts' }, ...q.options.map((o, i) => el('li', {}, el('b', {}, 'ABCDEFGH'[i]), ' ', o.t === 'ABCDEFGH'[i] ? null : o.t))));   // Checkpoint English
      else if (q.type === 'order') host.append(q.items.some(t => t.length > 24) ? el('ul', { class: 'pcopts' }, ...q.items.map(t => el('li', {}, t))) : el('p', {}, q.items.join(',   ')), el('div', { class: 'pclines' }, el('i')));   // sentences: one line each
      else host.append(el('div', { class: 'pclines' }, ...Array.from({ length: q.type === 'para' ? Math.max(6, Math.ceil((q.minWords || 40) / 7) + 2) : q.type === 'explain' || q.type === 'steps' ? Math.max(2, q.pts + 1) : 1 }, () => el('i'))));
    });
    else { const res = R.result; body = el('article', { class: 'pcsheet pcms', id: 'pcSheet', 'data-maths': pcMaths(P) }, el('header', { class: 'pccover' }, el('div', {}, el('span', { class: 'pctag sci' }, 'MARK SCHEME'), el('b', {}, P.subject),
        el('span', {}, `Stage ${Core.stageNo(P.stage)} · ${pcName(P)}`)), el('div', { class: 'pccover-r' }, pcLevel(P.level), el('span', { class: 'pcchip' }, `${P.max} marks`))),
      el('table', { class: 'pcmstab' }, el('thead', {}, el('tr', {}, el('th', {}, 'Question'), el('th', {}, 'Answer'), el('th', {}, 'Marks'), el('th', {}, 'Guidance'))),
        el('tbody', {}, ...P.items.map(q => { const s = res.scheme[q.id] || {};   // a pattern-only answer shows its model answer
          return el('tr', {}, el('td', {}, `${q.qn}${q.part ? '(' + q.part + ')' : ''}`), el('td', { class: 'pcwrote' }, q.type === 'para' ? s.model : s.answer || s.model || '', pcSol(s)), el('td', {}, String(q.pts)), el('td', {}, q.type === 'para' ? ['One mark for each point: ' + (s.hits || []).map(h => h[0]).join('; ') + '.', s.reason || ''].filter(Boolean).join(' ') : [s.answer && s.model && s.model !== s.answer ? s.model : '', s.reason || ''].filter(Boolean).join(' · '))); }))),
 ); }
    if (!m.isConnected) return;   // the learner has left meanwhile
    body.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
    // printed like an exam paper: a front page with name lines, instructions and information, then [Total: n] after each question
    const tag = eou ? `${P.subject} · Stage ${Core.stageNo(P.stage)} · ${P.line} · ${eouName}` : ut ? `${P.subject} · Stage ${Core.stageNo(P.stage)} · ${P.line}` : `${P.subject} · Stage ${Core.stageNo(P.stage)} · ${pcName(P)}${isCp(P.id) ? '' : P.level === 'hard' ? ' (Hard)' : ' (Normal)'}`, doc = eou ? 'Camday ' + eouName : ut ? 'Camday Unit Test' : 'Camday ' + pcKind(P);
    if (!ms && !ut) pcGroups(P.items).forEach(g => { const qe = body.querySelector('#pcq' + g.qn); if (qe) qe.querySelector('.pcqbody').append(el('p', { class: 'pctotal' }, `[Total: ${g.parts.reduce((t, q) => t + q.pts, 0)}]`)); });
    // the front page and the document foot come from CamDocs (web/docs.js): one builder for Check Progress papers and the lesson worksheets
    const front = CamDocs.paperFront({ kind: ms ? (eou ? 'ANSWER KEY' : 'MARK SCHEME') : eou ? eouName.toUpperCase() : ut ? 'UNIT TEST' : pcKind(P).toUpperCase(), code: info.code, title: P.subject, sub: eou ? `Stage ${Core.stageNo(P.stage)} · ${P.line}${pcp ? (P.level === 'hard' ? ' · Hard' : ' · Normal') : ' · End of Unit Test'}${ms ? ' · Answer key' : ''}` : ut ? `Stage ${Core.stageNo(P.stage)} · ${P.line}` : `Stage ${Core.stageNo(P.stage)} · ${pcName(P)}${isCp(P.id) ? (cpWhat(P) ? ' · ' + cpWhat(P) : '') : P.level === 'hard' ? ' · Hard' : ' · Normal'}${ms ? ' · Mark scheme' : ''}`,
      time: ms ? `Maximum mark: ${P.max}` : `${hmk ? Math.round(P.minutes * P.max / (P.max + hmk)) : P.minutes} minutes`, names: !ms, copy,
      box: ms ? [['HOW TO USE THIS MARK SCHEME', ['Award one mark for each marking point, up to the marks shown for the part.', 'Accept answers that mean the same as the answer given, and small spelling mistakes.', 'Answers separated by / are different ways to earn the same mark.']]]
        : young ? [['FOR THE LEARNER', ['Answer all the questions.', 'Write or draw your answers on this paper.', 'You need a pencil, a rubber and coloured pencils.', ...(pcp ? [] : ['A star ★ means: think a little more.'])]], ['FOR THE ADULT', ['You may read the questions aloud. Please do not explain the answers.', `The total mark is ${P.max}. The marks are in brackets [ ]. The answer key is a separate file.`]]]
        : !ut && pcEng(P) ? [['INSTRUCTIONS', ['Answer all the questions.', 'Write your answers in the spaces on the paper.', 'You may not use a dictionary.', 'Check your spelling, capital letters and full stops at the end.']], ['INFORMATION', [...(hmk ? [`The Listening section (${hmk} marks) is not on this paper. Do it on camday.academy: open this paper in the exam room.`] : []), `The total mark for the sections on this paper is ${P.max}.`, 'The number of marks for each question or part question is shown in brackets [ ].']]]
        : [['INSTRUCTIONS', ['Answer all the questions.', 'Write your answers in the spaces on the paper.', eou ? 'Questions are grouped by skill (A, B, C…). The last question in each part, marked ★, is a harder thinking question. Show all your working.' : 'Show your working for any calculation.', (ut ? !P.calculator : /^Math/.test(P.subject) && P.number === 1) ? 'You may use a ruler. Do not use a calculator.' : 'You may use a calculator and a ruler.']], ['INFORMATION', [`The total mark for this paper is ${P.max}.`, 'The number of marks for each question or part question is shown in brackets [ ].']]] });
    const foot = CamDocs.paperFoot({ line: `${doc} · ${tag}${ms ? ' · Mark scheme' : ''}`, codeLine: `Code ${info.code} · ${copy}`, code: info.code });
    // the faint brand mark and the two side lines on every printed sheet (fixed elements repeat on each sheet only straight under <body>)
    document.querySelectorAll('body > .pcsec').forEach(x => x.remove()); document.body.append(el('div', { class: 'pcsec', html: Paper.watermark() + Paper.edges(info.code) }));
    if (young && !ms) front.append(foot);   // the front page has room; alone after the last question it would cost a sheet
    body = en('div', { class: 'pcprint' + (ms ? ' ms' : '') + (!ut && pcEng(P) ? ' eng' : '') + (young ? ' young' + (Core.levelOf(pcp ? P.course : P.stage) === 1 ? ' s1' : '') : '') }, front, body, young && !ms ? null : foot);
    Paper.guard(body, () => document.getElementById('pcPrintGo').click());
    // every printed page: the document line and the code at the foot, page x of y (CSS page margin boxes, set for this copy)
    const q = t => '"' + String(t).replace(/["\\]/g, '') + '"', pageCss = el('style', { id: 'pcPageCss' });
    pageCss.textContent = `@page pcpaper{@bottom-left{content:${q(`${doc} · ${eou ? `${P.subject} · Stage ${Core.stageNo(P.stage)} · ${P.line.split(' · ')[0]}` : tag}${ms ? ' · MS' : ''} · ${info.code} · Copy #${info.serial}`)};font:7.5pt Arial,sans-serif;color:#333;margin-left:14mm;width:160mm;white-space:nowrap}` +
      `@bottom-right{content:"Page " counter(page) " of " counter(pages);font:7.5pt Arial,sans-serif;color:#333;margin-right:14mm}}`;
    const old = document.getElementById('pcPageCss'); if (old) old.remove(); document.head.append(pageCss);
    m.append(el('div', { class: 'pcprintbar noprint' }, el('a', { class: 'btn small', href: ut && !pcp ? '#test' : pcp ? '#pc-' + P.course : pcHome(P) }, ut && !pcp ? '← Unit Test' : '← All papers'), eou ? el('a', { class: 'btn small', id: 'eouSwap', href: pcp ? (ms ? '#pcd-' : '#pcms-') + P.id : ms ? '#eou' : '#eouk' }, ms ? 'The paper' : 'Answer key') : null,
      el('button', { class: 'btn small primary', type: 'button', id: 'pcPrintGo', onclick: () => { try { window.print(); } catch (e) { } } }, svgI('download', 16), ms ? (eou ? 'Download answer key (PDF)' : 'Download mark scheme (PDF)') : 'Download paper (PDF)'),
      el('small', { class: 'muted' }, 'Choose "Save as PDF" in the print window.')),
      body);
    document.body.classList.add('pc-print');   // until the next page: on an iPhone print() comes back before the sheets are drawn, and its own Print button knows no class (PRINT-IOS-01)
    if (eou && !ms) CamDocs.fitFigs(body);   // picture labels print at 9 pt or more, as on the worksheets (young learners read these papers)
  }
  async function viewPcResult(id, n) {
    document.querySelectorAll('.pcpick').forEach(x => x.remove()); const tok = UI.pcTok = (UI.pcTok || 0) + 1, m = $main(); let R; try { R = await Backend.paper('result', { id, learnerId: st.id, n: n || undefined }); } catch (x) { return go('pcx-' + id); }
    if (tok !== UI.pcTok || $main() !== m) return;
    const P = R.paper, res = R.result, a = R.attempt;
    const crumb = el(calm() ? 'span' : 'nav', { class: 'crumb2' }, el('a', { href: '#tests' }, 'Tests & exams'), ' › ', el('a', { href: pcHome(P) }, pcKind(P)), ' › ', `${isCp(P.id) ? P.title.replace(/^Checkpoint /, '') : P.title}`); if (!calm()) m.append(crumb);
    const heard = pcHeard(P).length === P.items.length, areas = Object.entries(res.byObj), pages = pcPages(P); let Q = [];
    m.append(resCard(res, res.pct >= 50, { small: crumb, id: 'pcResult', head: pcBand(res.pct), scoreId: 'pcScore', score: `${+res.score.toFixed(2)}/${res.max} (${res.pct.toFixed(1)}%)`,
      facts: [a.duration != null ? `Time: ${Math.floor(a.duration / 60)}:${String(a.duration % 60).padStart(2, '0')} of ${P.minutes} min` : null, `Attempt ${a.n}`, `${P.items.filter(q => (res.per[q.id] || {}).pts >= q.pts).length} of ${P.items.length} parts with full marks`], more: [leavesNote(a)],
      acts: [el('a', { class: 'btn primary', href: '#pcx-' + id }, 'Sit this paper again'), ...(heard ? [] : [el('a', { class: 'btn', href: '#pcd-' + id }, 'Download paper'), el('a', { class: 'btn', href: '#pcms-' + id }, 'Download MS')]), el('a', { class: 'btn', href: pcHome(P) }, 'All papers')] }));
    if (areas.length > 1) m.append(marksCard('Marks by area', areas.map(([o, b]) => markRow(b.got, b.max, b.got * 2 >= b.max, PC_AREA[o] || o)), 'pcAreas'));
    const boardBox = el('section', { class: 'card', id: 'pcBoard', 'aria-live': 'polite' }, el('h2', {}, 'How you compare'), Loading.skeleton('lines')), board = foldCard(boardBox);
    Backend.paper('board', { id, learnerId: st.id }).then(x => pcBoard(boardBox, x.board, P, st)).catch(() => board.remove());
    const mine = (await pcMine()).filter(x => x.paper === id);
    const N = pcNotes(), savedQs = P.items.filter(q => N.qs[q.id]), words = N.words.filter(w => w.paper === id);
    if (savedQs.length || words.length) m.append(el('section', { class: 'card', id: 'pcNotes' },
      savedQs.length ? el('div', {}, el('h2', { style: 'margin:0 0 6px' }, 'Questions you saved for later'), el('div', { class: 'btnrow', style: 'flex-wrap:wrap' }, ...savedQs.map(q => { const p = res.per[q.id] || {};
        return el('a', { class: 'chip', href: '#pcr-' + id, onclick: ev => { ev.preventDefault(); if (Q.show) Q.show(pages.findIndex(p => p.some(g => g.qn === q.qn))); const t = document.getElementById('pcp-' + q.id); if (t) t.scrollIntoView({ behavior: 'smooth', block: 'center' }); } }, `Question ${q.qn}${q.part ? '(' + q.part + ')' : ''} · ${+(p.pts || 0).toFixed(1)}/${q.pts}`); }))) : null,
      words.length ? el('div', {}, el('h2', { style: 'margin:12px 0 6px' }, 'My words from this paper'), el('ul', { class: 'pcwords' }, ...words.map(w => en('li', {}, el('b', {}, w.w), w.ctx ? el('small', {}, w.ctx) : null)))) : null));
    const sheet = pcSheet(P, (q, host) => { const p = res.per[q.id] || { pts: 0, max: q.pts }, s = res.scheme[q.id] || {}, full = p.pts >= p.max, none = !p.pts;
      const typed = q.type === 'cloze' && s.hits ? GradeCore.gapsTyped(q, R.answers[q.id]) : null;   // each gap with its own tick
      host.append(el('div', { class: 'pcmark ' + (full ? 'ok' : none ? 'no' : 'part') }, el('div', {}, el('small', {}, 'Your answer'), typed ? en('p', { class: 'pcgaps' }, ...s.hits.map((h, i) => el('span', { class: h ? 'ok' : 'no' }, `${i + 1}. ${typed[i] || '…'} ${h ? '✓' : '✗'}`))) : en('p', { class: q.type === 'para' ? 'pcwrote' : null }, pcSaid(q, R.answers[q.id]))),
        el('b', { class: 'pcgot' }, `${+(p.pts || 0).toFixed(2)}/${p.max}`)),
        N.qs[q.id] ? el('span', { class: 'pcsave on' }, '★ Saved for later') : '',
        q.type === 'para' && s.hits ? el('div', { class: 'pcms' }, el('small', {}, s.off ? 'This writing is not about the task, so it gets no marks. Read the task again: what must you write about?' : 'One mark for each point'), en('ul', { class: 'pcpoints' }, ...s.hits.map(([t, h]) => el('li', { class: h ? 'ok' : 'no' }, `${h ? '✓' : '✗'} ${t}`))),
          el('small', {}, 'A model answer'), en('p', { class: 'pcwrote' }, s.model), s.reason ? en('p', { class: 'muted pcguide' }, s.reason) : null)
        : el('div', { class: 'pcms' }, el('small', {}, 'Mark scheme'), en('p', {}, s.answer || s.model || ''), pcSol(s), s.answer && s.model && s.model !== s.answer ? en('p', { class: 'muted' }, s.model) : null, s.reason ? en('p', { class: 'muted pcguide' }, s.reason) : null)); },
      q => QE.listenDeck({ key: pcAudio(P, q.listen), title: q.listen.title, noSlow: true, lines: (res.scheme[q.id] || {}).lines, canShow: () => true, play: () => Primary.play(pcAudio(P, q.listen)), set: 'Listen again and read the words.' }));
    const part = pg => pg.reduce((t, g) => g.parts.reduce(([a, b], q) => [a + ((res.per[q.id] || {}).pts || 0), b + q.pts], t), [0, 0]), got = pages.map(part);
    sheet.classList.add('marked'); Q = sheetParts(sheet, pages, pages.map((pg, k) => [[el('b', {}, 'Q' + pageNo(pg)), el('small', {}, `${+got[k][0].toFixed(1)}/${got[k][1]}`)], got[k][0] >= got[k][1] ? 'ok' : got[k][0] > 0 ? 'half' : 'bad']), Math.max(0, got.findIndex(([a, b]) => a < b)));
    m.append(el('h2', { class: 'pcwith' }, 'Your paper with the mark scheme'), Q[0] || '', sheet, Q[Q.length - 1] || '');
    m.append(mine.length > 1 ? foldCard(el('section', { class: 'card', id: 'pcHistory' }, el('h2', {}, `Your attempts at this paper (showing attempt ${a.n})`), pcHistory(mine, [P]))) : '', board);
  }

  /* ---------- word games (Stages 1–6, every subject): one player level, saved with the learner ---------- */
  function gameCtx() {
    const signed0 = () => !!(st && !isGuest()), lkey = () => 'atomic.games.v1' + (st ? '.' + st.id : '');
    const dflt = () => { const s = st ? Core.STAGE : 3; return { xp: 0, stage: s >= 1 && s <= 5 ? s : (s >= 11 && s <= 15) || (s >= 21 && s <= 25) ? Core.stageNo(s) : s >= 6 ? 5 : 3, subj: 'all', best: {}, words: {}, played: 0 }; };
    return { get signedIn() { return signed0(); }, get name() { return st ? st.alias || st.name : ''; }, go,
      load: () => { const signed = signed0(), lk = lkey(); let s = null; if (signed) s = (Core.S.states || {}).games; if (!s) { try { s = JSON.parse(localStorage.getItem(lk) || 'null'); } catch (e) { } } s = s || {}; return Object.assign(s, { ...dflt(), ...s }); },   // the record itself, not a copy: what another tab brings comes in here too
      save: S => { const signed = signed0(), lk = lkey(); try { localStorage.setItem(lk, JSON.stringify(S)); } catch (e) { } if (signed) Core.keep('games', S); } };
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
    roomBar(`${s.id} ${s.title} · Word games`, tocBtn('☰'));
    if (lock) { m.append(lockScreen(`Word games for section ${s.id} are locked`, lock.reason, [lock])); return; }
    st.last = { route: 'gm-' + R(sid) }; Core.persist();
    const host = el('div', { style: 'padding-bottom:30px' });
    m.append(host);
    st.games = st.games || {}; const rec = st.games[s.id] || { n: 0, best: 0, by: {} };
    const ctx = Object.assign(gameCtx(), { pool: words, title: `${s.id} ${s.title} · word games`, back: '#gm-' + R(sid), best: rec.by,
      onFinish: r => { rec.n++; rec.best = Math.max(rec.best, r.score); rec.by[r.id] = Math.max(rec.by[r.id] || 0, r.score); st.games[s.id] = rec; Core.persist(); refreshToc(); } });
    await Games.picker(host, ctx);
  }
  async function viewGames() {
    const m = $main();
    pageHero('Word games', 'Five games for Science, Maths and English words. Every game you finish earns XP – there is no top level, and every level is a little faster and trickier.');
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
    pageHero('Maths Challenge', 'Competition-style papers that stretch strong mathematicians: clever problems, not routine exercises. Sit a paper against the clock and win an award, or practise it question by question with full worked solutions.');
    const grid = el('div', { class: 'chgrid', id: 'chGrid' }), quiet = calm();   // quiet: an ink line round the competition for the learner's stage, nothing says "Not started"
    const packs = await Promise.all(CH.map(c => chPack(c.id).catch(() => null)));
    const tries = await Promise.all(CH.map(c => chAttempts(c.id)));
    CH.forEach((c, i) => { const P = packs[i]; if (!P) return; const at = tries[i].filter(a => a.status === 'final'); const best = at.reduce((b, a) => (!b || a.pct > b.pct ? a : b), null);
      grid.append(el('a', { class: 'chfolder' + (quiet && c.id === (Core.levelOf(Core.STAGE) > 8 ? 'inter' : 'junior') ? ' cur' : ''), href: '#chl-' + c.id, id: 'chFolder-' + c.id, style: `--c:${c.color}` },
        el('span', { class: 'chico', 'aria-hidden': 'true' }, c.icon),
        el('span', { class: 'chft' }, el('b', {}, P.unit.title), el('small', {}, `${Object.keys(P.papers).length} papers · ${P.unit.ages}`)),
        el('span', { class: 'chfa' }, P.unit.about),
        el('span', { class: 'chfp' }, at.length ? [`${at.length} sat`, best ? ' · best ' + best.pct.toFixed(0) + '%' : ''].join('') : quiet ? null : 'Not started', best ? chAwardChip(c.id, best) : null))); });
    m.append(grid);
    const how = foldCard(el('section', { class: 'card chhow' }, el('h2', {}, 'How it works'),
      el('div', { class: 'chhow3' },
        el('div', {}, el('b', {}, '⏱ Sit the paper'), el('p', {}, 'Full screen, against the clock, like the real competition. Your score and award appear straight away, with a worked solution to every question.')),
        el('div', {}, el('b', {}, '🧩 Practise question by question'), el('p', {}, 'No clock. Answer one question, check it at once and read the full solution. A paper you practise cannot then be sat as a timed paper – so try the timed paper first if you want an award.')),
        el('div', {}, el('b', {}, '📈 Which level?'), el('p', {}, 'Primary for Stages 5–6, Junior for Stages 7–8, Intermediate for Stage 9 and IGCSE. The Kangaroo and Olympiad rounds are the next step for anyone who scores Gold.'))),
      el('p', { class: 'muted', style: 'margin:16px 0 0;font-size:14px' }, 'Every problem is an original written by the Camday teaching team in the style of national maths challenges. These are not UKMT papers.')), '💡'); m.append(how);
    if (!chSigned()) m.append(el('div', { class: 'banner info' }, el('span', {}, 'This is the list of papers. ', el('a', { href: '#signup' }, 'Sign up free'), ' to sit them and keep your awards.')));
  }
  async function viewChList(id) {
    const m = $main(); const c = CH.find(x => x.id === id); if (!c) return go('challenge');
    const P = await chPack(id); const [tries, S] = await Promise.all([chAttempts(id), chState(id)]); const quiet = calm(); let lead = quiet;   // lead: the one yellow button still has to find the first paper that can be sat
    const best = tries.filter(a => a.status === 'final').reduce((b, a) => Math.max(b, a.pct), 0);
    m.append(band({ id: 'chHead', small: el('a', { href: '#challenge' }, '← Maths Challenge'), title: P.unit.title, sub: `${P.unit.ages} · ${P.unit.about}`,
      mid: [nums([statCard('📄', String(Object.keys(P.papers).length), 'papers'), quiet ? statCard('', String(P.papers['01'].length), 'questions') : null, quiet ? statCard('', String(P.max), 'marks') : null, statCard('⏱', `${P.minutes} min`, 'time allowed'), quiet && !best ? null : statCard('🏆', best ? best.toFixed(0) + '%' : '—', 'your best')])] }),
      fold('Rules and awards', null, el('ul', { class: 'chrules' }, ...chRules(P, id).map(t => el('li', {}, t)))));
    const list = el('div', { class: 'chpapers', id: 'chPapers' });
    Object.keys(P.papers).sort().forEach(k => {
      const a = tries.find(x => x.form === k); const pr = S.done.filter(x => x.form === k); const n = P.papers[k].length; const d = chSigned() ? fdLoad('ch' + id + k) : null;
      const status = a ? (a.status === 'final' ? el('span', { class: 'status done' }, `${+a.score.toFixed(0)}/${P.max} · ${a.pct.toFixed(0)}%`) : el('span', { class: 'status cur' }, '⏳ Marking'))
        : pr.length ? el('span', { class: 'status cur' }, `Practicing · ${pr.filter(x => x.ok).length}/${pr.length} right · ${n - pr.length} left`) : d && d.deadline ? el('span', { class: 'status cur' }, 'Timed paper running') : quiet ? null : el('span', { class: 'status todo' }, 'Not tried');
      const now = lead && !a && !pr.length && chSigned(); if (now) lead = false;
      const btns = !chSigned() ? [el('a', { class: 'btn small primary', href: '#signup' }, 'Sign up to start')]
        : a ? [el('a', { class: 'btn small primary', href: `#chr-${id}-${k}`, id: `chRes-${id}-${k}` }, 'Results & solutions'), el('a', { class: 'btn small', href: `#chp-${id}-${k}` }, 'Practise again')]
        : pr.length ? [el('a', { class: 'btn small primary', href: `#chp-${id}-${k}`, id: `chPrac-${id}-${k}` }, pr.length < n ? 'Carry on practising' : 'Review')]
        : [el('a', { class: 'btn small' + (now || !quiet ? ' gold' : ''), href: `#chx-${id}-${k}`, id: `chSit-${id}-${k}` }, d && d.deadline ? 'Back to the paper' : quiet ? 'Sit the paper' : '⏱ Sit the paper'), d && d.deadline ? null : el('a', { class: 'btn small', href: `#chp-${id}-${k}`, id: `chPrac-${id}-${k}` }, quiet ? 'Practice' : '🧩 Practice')];
      list.append(el('div', { class: 'chpaper' + (now ? ' cur' : '') },
        el('span', { class: 'chpt' }, el('b', {}, `Paper ${Number(k)}`), quiet ? null : el('small', { class: 'muted' }, `${n} questions · ${P.max} marks`)),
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
    if (!draft.deadline) { const S = await chState(id); if (S.done.some(x => x.form === k)) { m.append(el('section', { class: 'card' }, el('h2', {}, 'You have practised this paper'), el('p', {}, 'You have already seen solutions to some of its questions, so it can no longer be sat as a timed paper. Choose another paper for an award.'), el('div', { class: 'btnrow' }, el('a', { class: 'btn primary small', href: `#chp-${id}-${k}` }, 'Carry on practising'), el('a', { class: 'btn small', href: '#chl-' + id }, 'All papers')))); return; } }
    const title = chPaperName(P, k);
    if (!UI.testOn || UI.examKey !== 'H' + id + k) {
      UI.testOn = false;
      m.append(examIntro({ title, n: qs.length, max: P.max, minutes: P.minutes, passTxt: (CH_AWARDS[id] || CH_AWARDS._).slice(-1)[0][0] + '%', passFor: 'for an award', flag: true, resume: draft.deadline > Date.now(),
        extra: chRules(P, id).concat('One timed attempt per paper. Afterwards you can review every question with its worked solution.'),
        start: async ev => { const btn = ev.currentTarget; btn.disabled = true; try { const c = await Core.startClock(unit, k, P.papers); Object.assign(draft, fdLoad(dk)); sitting(draft, c); save(); UI.testOn = true; UI.examKey = 'H' + id + k; UI.testIdx = 0; render(); } catch (x) { btn.disabled = false; modal('Could not open the paper', errText(x), [{ t: 'OK', cls: 'primary' }]); } } }));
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
  // replaced since the paper was taken: today's words are not the ones that were answered (AB-HISTORY-REV-01)
  const replaced = (q, p) => !!(p && p.v) && p.v !== TestRules.oneRev(q), REPLACED = 'This question has been changed since you took this paper. Your mark stays as it was.';
  function chReview(q, i, your, sol, ok, pts, other) {
    const card = el('div', { class: 'chrev ' + (ok ? 'ok' : your == null || your === '' ? 'blank' : 'no'), id: 'chRev-' + q.id });
    card.append(el('div', { class: 'chrevh' }, el('b', {}, `Question ${i + 1}`), el('span', { class: 'chmark' }, ok ? `✓ ${pts != null ? pts + ' marks' : 'Right'}` : your == null || your === '' ? 'Not answered' : '✗ Not right')),
      el('p', { class: other ? 'muted' : 'qp' }, other ? REPLACED : q.prompt)); if (other) return card;
    const body = el('div', { class: calm() ? 'qcard' : null }); card.append(body);
    const qq = q.type === 'mcq' && sol ? { ...q, options: q.options.map(o => ({ ...o, ok: o.t === sol.answer })) } : q;
    const api = QE.renderBody(qq, body, { seed: 'rev', resp: your }); api.lock(); if (api.markOpts && sol) api.markOpts();
    if (sol) card.append(el('div', { class: 'chsol' }, el('p', { style: 'margin:0 0 4px' }, el('b', {}, 'Answer: '), q.type === 'mcq' ? `${String.fromCharCode(65 + q.options.findIndex(o => o.t === sol.answer))}  ${sol.answer}` : sol.answer, q.type !== 'mcq' && your != null ? el('span', { class: 'muted' }, ` · you wrote ${chYour(q, your)}`) : null),
      el('p', { style: 'margin:0' }, el('b', {}, 'Solution: '), en('span', {}, sol.reason || '—'))));
    return card;
  }
  async function viewChResult(id, k) {
    const m = $main(); const P = await chPack(id); const tries = await chAttempts(id); const a = tries.find(x => x.form === k); if (!a) return go(`chx-${id}-${k}`);
    const crumb = el(calm() ? 'span' : 'nav', { class: 'crumb2' }, el('a', { href: '#challenge' }, 'Maths Challenge'), ' › ', el('a', { href: '#chl-' + id }, P.unit.title), ' › ', `Paper ${Number(k)}`), quiet = calm() && a.status === 'final'; if (!quiet) m.append(crumb);
    if (a.status !== 'final') { m.append(el('section', { class: 'card' }, el('h2', {}, '⏳ Being marked'), el('p', {}, 'Your paper is being marked. Check back in a moment.'))); return; }
    const b = chAward(id, a.pct); const right = P.papers[k].filter(q => (a.per[q.id] || {}).pts > 0).length;
    m.append(resCard(a, !!b, { small: crumb, cls: 'chresult' + (b ? ' ' + b[3] : ''), head: b ? `${b[2]} ${b[1]} award` : 'Certificate of participation – keep going!', score: `${+a.score.toFixed(0)}/${P.max} marks`, more: [leavesNote(a)],
      facts: [`${right} of ${P.papers[k].length} right`, a.duration != null ? `Time taken: ${Math.floor(a.duration / 60)} min ${a.duration % 60} s of ${P.minutes} min${a.overtime ? ' (after the time limit)' : ''}` : null],
      acts: [el('a', { class: 'btn primary', href: '#chl-' + id }, 'All papers'), el('a', { class: 'btn', href: '#challenge' }, 'Maths Challenge')] }));
    const byO = Object.entries(a.byObj || {});
    m.append(marksCard('Marks by area', byO.map(([o, x]) => markRow(x.got, x.max, x.got * 2 >= x.max, (P.objectives[o] || {}).t || o))));
    let sols = UI.chSol || {}; if (!P.papers[k].every(q => sols[q.id])) { try { sols = Object.assign({}, sols, (await Backend.challenge({ action: 'solutions', learnerId: st.id, unit: 'ch-' + id, form: k })).solutions); UI.chSol = sols; } catch (e) { } }
    const won = q => (a.per[q.id] || {}).pts > 0;
    m.append(el('section', { class: 'card chsols' + (quiet ? ' calm qset' : '') }, el('h2', {}, 'Every question, with its solution'), ...inParts(P.papers[k].map((q, i) => chReview(q, i, (a.answers || {})[q.id], sols[q.id], won(q), (a.per[q.id] || {}).pts, replaced(q, a.per[q.id]))), P.papers[k].map((q, i) => [String(i + 1), won(q) ? 'ok' : 'bad']), Math.max(0, P.papers[k].findIndex(q => !won(q))))));
  }
  async function viewChPractice(id, k) {
    const m = $main(); const P = await chPack(id); if (!P.papers[k]) return go('chl-' + id);
    if (isGuest()) { m.append(guestWall('Sign up to practise Maths Challenge papers')); return; }
    if (!Core.BILLING_OFF && Core.freeMode() && !Core.myCourses().length) { m.append(guestWall('Practice question by question opens with a plan')); return; }   // the rule of api/challenge.js: the timed papers are free, this needs one open course
    const qs = P.papers[k]; const [S, tries] = await Promise.all([chState(id), chAttempts(id)]);
    const sat = tries.some(a => a.form === k); const done = Object.fromEntries(S.done.filter(x => x.form === k).map(x => [x.qid, x]));
    const sols = S.solutions || {};
    if (!sat && !Object.keys(done).length && UI.chOk !== id + k) {
      m.append(band({ small: el('a', { href: '#chl-' + id }, `← ${P.unit.title}`), title: `Paper ${Number(k)}`, sub: 'Practise question by question' }), el('section', { class: 'card narrow', id: 'chPracGate' }, el('p', { style: 'margin-top:0' }, 'You will see whether each answer is right, and its full worked solution, straight away. Because you will have seen the solutions, ', el('b', {}, 'this paper can then no longer be sat as a timed paper for an award.')),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn primary', type: 'button', id: 'chPracGo', onclick: () => { UI.chOk = id + k; UI.chIdx = 0; render(); } }, 'Start practising', el('span', { class: 'arr' }, ' →')), el('a', { class: 'btn' + (calm() ? '' : ' gold'), href: `#chx-${id}-${k}` }, '⏱ Sit it timed instead'))));
      return;
    }
    const i = Math.min(UI.chIdx || 0, qs.length - 1), q = qs[i]; const got = done[q.id];
    const nOk = Object.values(done).filter(x => x.ok).length;
    m.append(el('nav', { class: 'crumb2' }, el('a', { href: '#challenge' }, 'Maths Challenge'), ' › ', el('a', { href: '#chl-' + id }, P.unit.title), ' › ', `Paper ${Number(k)} · practice`));
    const card = el('section', { class: 'card qcard', style: 'flex:999 1 600px;min-width:0', id: 'chPracCard' },
      el('div', { class: 'btnrow between', style: 'margin:0' }, el('span', { class: 'lex', style: 'font-weight:700;color:#556377' }, `Question ${i + 1} of ${qs.length} · ${q.pts} marks`), el('span', { class: 'tag d-' + q.diff }, { M: 'Warm-up', H: 'Harder', VH: 'Hardest' }[q.diff] || '')),
      el('h2', { class: 'qp', style: 'font-size:22px' }, q.prompt));
    const fbBox = el('div', { 'aria-live': 'polite' }); let resp = got ? got.answer : null;
    const show = (ok, sol, your) => {
      fbBox.innerHTML = '';
      fbBox.append(el('div', { class: 'chfb ' + (ok ? 'ok' : 'no'), id: 'chFb' }, el('b', {}, ok ? '✓ Right!' : '✗ Not quite.'),
        el('p', { style: 'margin:6px 0 0' }, el('b', {}, 'Answer: '), q.type === 'mcq' ? `${String.fromCharCode(65 + q.options.findIndex(o => o.t === sol.answer))}  ${sol.answer}` : sol.answer, !ok && your != null ? el('span', { class: 'muted' }, ` · you answered ${chYour(q, your)}`) : null),
        el('p', { style: 'margin:6px 0 0' }, el('b', {}, 'Solution: '), en('span', {}, sol.reason))));
    };
    const qq = got && sols[q.id] && q.type === 'mcq' ? { ...q, options: q.options.map(o => ({ ...o, ok: o.t === sols[q.id].answer })) } : q;
    const api = QE.renderBody(qq, card, { seed: st.id + 'P' + id + k, resp, onChange: r => { resp = r; } });
    if (got && sols[q.id]) { api.lock(); if (api.markOpts) api.markOpts(); show(got.ok, sols[q.id], got.answer); }
    const check = el('button', { class: 'btn primary', type: 'button', id: 'chCheck', hidden: !!got, onclick: async () => {
      if (resp == null || resp === '' || (typeof resp === 'object' && resp.v != null && !String(resp.v).trim())) { toast('Answer the question first.'); return; }
      check.disabled = true;
      try { const r = await Backend.challenge({ action: 'check', learnerId: st.id, unit: 'ch-' + id, form: k, qid: q.id, answer: resp });
        done[q.id] = { qid: q.id, form: k, ok: r.ok, answer: r.first != null ? r.first : resp }; sols[q.id] = { answer: r.answer, reason: r.reason };
        api.lock(); if (q.type === 'mcq' && api.markOpts) { q.options.forEach(o => { o.ok = o.t === r.answer; }); api.markOpts(); q.options.forEach(o => { delete o.ok; }); }
        show(r.ok, sols[q.id], done[q.id].answer); check.hidden = true; drawNav(); if (r.ok) toast('✓ Right!');
      } catch (x) { check.disabled = false; modal('Could not check', errText(x), [{ t: 'OK', cls: 'primary' }]); } } }, 'Check answer');
    card.append(fbBox, el('div', { class: 'btnrow between', style: 'padding-top:16px;border-top:1px solid #E6EEF8' },
      el('button', { class: 'btn small', type: 'button', disabled: i === 0, onclick: () => { UI.chIdx = i - 1; render(); } }, '← Previous'), check,
      i < qs.length - 1 ? el('button', { class: 'btn small', type: 'button', id: 'chNext', onclick: () => { UI.chIdx = i + 1; render(); } }, 'Next', el('span', { class: 'arr' }, ' →')) : el('a', { class: 'btn small navy', href: '#chl-' + id }, 'Finish')));
    const nav = el('div', { class: 'navgrid' });
    const drawNav = () => { nav.innerHTML = ''; qs.forEach((x, j) => nav.append(el('button', { type: 'button', class: (done[x.id] ? (done[x.id].ok ? 'okq' : 'noq') : '') + (j === i ? ' on' : ''), 'aria-label': `Question ${j + 1}${done[x.id] ? (done[x.id].ok ? ', right' : ', not right') : ''}`, onclick: () => { UI.chIdx = j; render(); } }, String(j + 1)))); };
    drawNav();
    m.append(el('div', { class: calm() ? 'calm qset qroom' : null, style: 'display:flex;flex-wrap:wrap;gap:26px;align-items:flex-start' }, card,
      el('aside', { class: 'card', style: 'flex:1 1 260px;min-width:0;display:flex;flex-direction:column;gap:14px' }, el('b', { class: 'lex' }, DICT ? 'List of questions' : 'Questions'), nav,
        el('div', { class: 'legend' }, el('span', {}, el('i', { style: 'background:#1E8E4E' }), 'Right'), el('span', {}, el('i', { style: 'background:#C93A3A' }), 'Not right'), el('span', {}, el('i', { style: 'border:2px solid #D3E0F4' }), 'Not tried')),
        el('p', { class: 'muted', style: 'margin:0', id: 'chTally' }, `${Object.keys(done).length} of ${qs.length} tried · ${nOk} right`),
        sat ? el('p', { class: 'muted', style: 'margin:0;font-size:13px' }, 'You have sat this paper; practice here does not change your award.') : el('p', { class: 'muted', style: 'margin:0;font-size:13px' }, 'Your first answer to each question is the one that counts. Rough paper helps!'))));
  }

  /* ---------- end-of-year exams ---------- */
  const fdKey = f => `atomic.fdraft.${st.id}.${f}`;
  // asked again when a paper starts: another tab may have written answers since this page was drawn (TAB-OLD-02)
  const fdLoad = f => { try { return JSON.parse(localStorage.getItem(fdKey(f))) || null; } catch (e) { return null; } };
  const fdSave = (f, d) => { try { localStorage.setItem(fdKey(f), JSON.stringify(d)); } catch (e) { } };
  // End of Year is Progress Check (owner, 21 Dec): the old end-of-year pages open it; earlier attempts and their results pages stay
  function viewFinal() { location.replace('#pc-' + Core.STAGE); }
  const viewFinalExam = viewFinal;
  async function viewFinalResult(k) {
    const m = $main(); const F = await Core.loadFinal(); await Core.refreshFinal().catch(() => { });
    const a = (Core.S.finalAttempts || []).find(x => x.form === k); if (!a) return go('fx-' + k);
    m.append(el('nav', { class: 'crumb2' }, el('a', { href: '#tests' }, 'Tests & exams'), ' › ', el('a', { href: '#pc-' + Core.STAGE }, 'Progress Check'), ' › ', `Paper ${k}`));
    if (a.status === 'pending') { m.append(el('section', { class: 'card' }, el('h2', {}, '⏳ Awaiting marking'), el('p', {}, 'A written answer is waiting for a Camday marker.'))); return; }
    const all = a.passed && Core.stageComplete(st);
    m.append(resCard(a, a.passed, { head: a.passed ? 'Passed' : `Not passed yet: you need above ${Math.round(F.pass * 100)}%`, score: `${+a.score.toFixed(2)}/${F.max} (${a.pct.toFixed(1)}%)`, facts: [a.duration != null ? `Time taken: ${Math.floor(a.duration / 60)} min ${a.duration % 60} s${a.overtime ? ' (after the time limit)' : ''}` : null],
      more: [leavesNote(a), el('p', {}, a.passed ? (all ? 'You have passed every Unit Test too – collect your certificate!' : `Pass every Unit Test as well to earn your Cambridge ${Core.stageName(Core.STAGE)} certificate.`) : 'Revise the units below and try another paper.')],
      acts: [el('a', { class: 'btn primary', href: all ? '#cert' : '#pc-' + Core.STAGE }, all ? '🎓 Certificate' : 'All papers')] }));
    m.append(marksCard('Marks by unit', Object.entries(a.byObj || {}).sort((x, y) => Number(x[0].slice(1)) - Number(y[0].slice(1))).map(([u, b]) => { const n = Number(u.slice(1)), ok = b.got * 2 >= b.max;
      return markRow(b.got, b.max, ok, `Unit ${n} · ${(Core.INDEX.units.find(x => x.n === n) || {}).t || ''}`, ok ? null : el('a', { class: 'btn small', href: '#u-' + n }, `Revise Unit ${n}`)); })));
    const det = el('details', { class: 'card' }, el('summary', {}, `Solutions – Paper ${k}`));
    F.papers[k].forEach((q, i) => { const p = a.per[q.id] || {}; det.append(el('div', { class: 'sol' }, el('p', {}, el('b', {}, `Question ${i + 1} (${q.obj.replace('U', 'Unit ')}, ${q.pts} mark${q.pts > 1 ? 's' : ''}): `), q.prompt), el('p', {}, 'Mark: ', el('b', {}, p.pts == null ? 'awaiting marking' : `${p.pts}/${p.max}`)), el('p', { class: 'muted' }, 'Answer: ' + (((st.solutions || {})[q.id] || {}).answer || 'shown on the device that submitted this paper')))); });
    m.append(det);
  }

  function attemptRow(a) { return el('tr', {}, el('td', {}, a.n), el('td', {}, a.form), el('td', {}, new Date(a.ts).toLocaleString(DLOC)), el('td', {}, a.status === 'final' ? `${+a.score.toFixed(2)}/${a.max || 30}` : `${a.auto} + ?`), el('td', {}, a.status === 'final' ? a.pct.toFixed(1) + '%' : '—'), el('td', {}, a.status === 'pending' ? el('span', { class: 'status cur' }, '⏳ Awaiting marking') : a.passed ? el('span', { class: 'status done' }, '✓ Passed') : el('span', { class: 'tag d-VH' }, '✗ Not passed'))); }
  // the head of every result (a test, a paper, a challenge): the ring, the words, the mark, the facts and what to do now; markRow: one line of marks under it
  const resCard = (a, ok, r) => calm() ? resBand(a, ok, r) : el('section', { class: `card rescard ${ok ? 'done' : 'bad'} ${r.cls || ''}`, id: r.id || null }, ring(a.pct, ok),
    el('div', {}, el('b', { class: 'rc-k' }, r.head), el('h2', { id: r.scoreId || null }, r.score), r.facts && r.facts.some(Boolean) ? el('p', { class: 'rc-f' }, ...r.facts.filter(Boolean).map(f => el('span', {}, f))) : null, ...(r.more || []).filter(Boolean)), el('div', { class: 'btnrow noprint', id: r.actsId || null }, ...r.acts.filter(Boolean)));
  // Stages 7–9: the result is the head of its page: where it belongs (r.small), the mark, one sentence, the facts, one yellow button
  const resBand = (a, ok, r) => { const [, mark, rest] = /^(\S+)(.*)$/.exec(r.score);
    const b = band({ id: r.id, small: r.small, title: el('span', { id: r.scoreId || null }, mark, el('small', {}, rest)), sub: el('b', { class: 'rc-k' }, ok && r.head === 'Passed' ? '✓ ' : '', r.head), mid: [el('p', { class: 'rc-f' }, ...(r.facts || []).filter(Boolean).map(f => el('span', {}, f))), ...(r.more || [])].filter(Boolean), act: el('div', { class: 'btnrow noprint', id: r.actsId || null }, ...r.acts.filter(Boolean)) });
    b.classList.add('rescard', ok ? 'done' : 'bad'); return b; };
  const markRow = (got, max, ok, text, act) => el('div', { class: 'wk' }, el('b', { class: ok ? 'ok' : null }, `${+got.toFixed(2)}/${max}`), el('span', {}, text), act || null);
  const marksCard = (title, rows, id) => el('section', { class: 'card weakcard', id: id || null }, el('h2', {}, title), el('div', { class: 'weak' }, ...rows));
  function ring(pct, ok) { const r = 46, c = 2 * Math.PI * r; const s = document.createElement('span'); s.className = 'ring'; s.innerHTML = `<svg viewBox="0 0 110 110" width="110" height="110"><circle cx="55" cy="55" r="${r}" fill="none" stroke="#DCE8FA" stroke-width="12"/><circle cx="55" cy="55" r="${r}" fill="none" stroke="${ok ? '#1E8E4E' : '#C93A3A'}" stroke-width="12" stroke-linecap="round" stroke-dasharray="${c * pct / 100} ${c}" transform="rotate(-90 55 55)"/><text x="55" y="62" text-anchor="middle" font-family="Outfit" font-weight="800" font-size="22" fill="currentColor">${Math.round(pct)}%</text></svg>`; return s; }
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
  const paperOf = a => TestRules.paperOf(C.tests, a.form, a.per);
  function secScores(a) {
    const b = TestRules.bySection(paperOf(a), a.per || {}); if (!b) return null;
    return el('div', { class: 'secscores' }, ...Object.entries(b).map(([k, v]) => el('span', { class: 'tag' + (v.wait ? '' : v.got / v.max > 0.7 ? ' d-E' : ' d-VH') }, `${k.split(' · ')[1] || k}: ${+v.got.toFixed(1)}/${v.max}${v.wait ? ' + writing being marked' : ''}`)));
  }
  /* practice by skill: done on my own / right after a hint or second try / needs more practice; "Practise again" opens the practice room
     at the first question of that skill that was not right first time */
  function skillCard() {
    const by = {}, LV = ['req', 'prac', 'adv', 'more', 'reserve'];
    C.sections.forEach(s => LV.forEach(k => (s[k] || []).forEach((q, i) => { if (q.type === 'para' && !q.skill) return; const r = st.items[q.id] || {}; if (!r.done) return;
      const b = by[q.skill] = by[q.skill] || { own: 0, hint: 0, redo: 0, at: null };
      if (r.ok && r.tries === 1 && !r.hinted) b.own++; else if (r.ok) b.hint++; else b.redo++;
      if (!(r.ok && r.tries === 1 && !r.hinted) && !b.at && k !== 'reserve') b.at = { sid: s.id, tab: k, i }; })));   // a reserve question counts but is not in the room
    const rows = Object.entries(by).filter(([, b]) => b.own + b.hint + b.redo >= 2); if (!rows.length) return null;
    const again = at => { const key = `${Core.STAGE}:${Core.UNO}:ex-${R(at.sid)}`; UI.fl = UI.fl || {}; UI.fl[key] = { tab: at.tab, i: at.i }; go('ex-' + R(at.sid)); };
    return el('section', { class: 'card', id: 'skills' }, el('h2', {}, 'Your practice by skill'), el('p', { class: 'muted', style: 'margin-top:-6px' }, 'On my own = right first time with no hint · After help = right after a hint or a second try · Practise again = not right yet.'),
      el('div', { class: 'skillsum' }, ...rows.map(([k, b]) => el('div', { class: 'skillrow' }, el('b', {}, k), el('span', { class: 'tag d-E' }, `✓ On my own ${b.own}`), el('span', { class: 'tag d-H' }, `💡 After help ${b.hint}`), el('span', { class: 'tag d-VH' }, `↻ Needs practice ${b.redo}`),
        b.at ? el('button', { type: 'button', class: 'btn small', 'data-skill': k, onclick: () => again(b.at) }, 'Practise again →') : el('span', { class: 'muted' }, 'All right first time')))));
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
    const qs = paperOf(a), rows = {};
    for (const q of qs) { if (!isGramQ(q) && !(q.skill && C.sections.some(s => (gramOf(s) || {}).name === q.skill))) continue; const p = (a.per || {})[q.id]; if (!p || p.pts == null) continue;
      const s = C.sections.find(x => (gramOf(x) || {}).name === q.skill) || Core.sec((C.segments[q.obj] || [])[0]); const g = s && gramOf(s); if (!g) continue;
      const r = rows[s.id] = rows[s.id] || { s, g, got: 0, max: 0 }; r.got += p.pts; r.max += q.pts; }
    const list = Object.values(rows); if (!list.length) return null;
    return marksCard('Grammar in this Unit Test', list.map(r => markRow(r.got, r.max, r.got >= r.max, en('span', {}, r.g.name), r.got < r.max ? el('a', { class: 'btn small', href: '#gr-' + R(r.s.id), title: `Practise this grammar (lesson ${r.s.id})` }, 'Practise') : el('span', { class: 'tag d-E' }, '✓ All right'))), 'grammarResult');
  }
  /* for reflection questions: the most recent typed answer this learner got wrong in this unit (grammar first) */
  QE.lastWrong = () => { let out = null; C.sections.forEach(s => ['req', 'prac', 'adv', 'more'].forEach(k => (s[k] || []).forEach(q => { const r = st.items[q.id];
    if (r && r.firstWrong != null && (q.type === 'short' || q.type === 'cloze') && q.strict && !q.listen) out = { q, said: r.firstWrong }; }))); return out; };
  function viewResult() {
    const m = $main(), la = Core.lastAttempt(st), quiet = calm() && !!la && la.status !== 'pending';   // Stages 7–9: the mark itself is the head of the page
    if (!quiet) m.append(band({ small: `Unit ${Core.UNO} · ${C.unit.title}`, title: 'Results & history' }));
    const sk = Core.IS_ESL ? skillCard() : null;
    const before = JSON.stringify(Core.attempts(st).map(a => a.status));
    Core.refreshAttempts(st).then(() => { if (JSON.stringify(Core.attempts(st).map(a => a.status)) !== before && location.hash === '#result') render(); }).catch(() => { });
    const at = Core.attempts(st);
    if (!at.length) { m.append(el('section', { class: 'card slim' }, el('h2', {}, 'No tests taken yet'), el('a', { class: 'btn gold', href: '#test' }, 'Go to the Unit Test'))); if (sk) m.append(sk); return; }
    const a = at[at.length - 1], lostIn = x => q => { const p = x.per[q.id] || {}; return p.pts != null && p.pts < p.max; };
    if (a.leaves && !quiet) m.append(el('div', { class: 'banner info' }, leavesNote(a)));
    if (a.status === 'pending') m.append(el('section', { class: 'card' }, el('h2', {}, '⏳ Awaiting marking'), el('p', {}, 'Your written answer is waiting for a Camday marker. Pass/not passed is decided only when the final mark is in – you will get a notification.'), secScores(a), utPrintLink()));
    else {   // one card: the mark, and what to do now
      const wrong = Core.IS_ESL ? 0 : paperOf(a).filter(lostIn(a)).length, open = a.passed && !Core.IS_ESL ? C.sections.filter(s => !Core.secDone(st, s)) : [], left = a.passed ? [] : Core.remLeft(st, a);   // the first thing to do after a paper: look at what went wrong, then finish the lessons still open (REVIEW-FIRST-01)
      m.append(resCard(a, a.passed, { small: `Unit Test ${Core.UNO} · ${C.unit.title} · Paper ${a.form}`, head: a.passed ? 'Passed' : 'Not passed yet: you need above 70%', score: `${+a.score.toFixed(2)}/${a.max || 30} (${a.pct.toFixed(1)}%)`, facts: [a.duration != null ? `Time in the exam room: ${Math.floor(a.duration / 60)} min` : null],
        more: [secScores(a), quiet ? leavesNote(a) : null, a.passed ? el('p', {}, `Unit ${Core.UNO} ${C.sections.every(s => Core.secDone(st, s)) ? 'complete in' : 'Unit Test passed after'} ${hrs(Core.unitSeconds(Core.UNO))} of study.`) : null], actsId: 'afterTest', acts: [
          a.passed ? null : Core.testState(st).state === 'paywall' ? el('a', { class: 'btn gold', href: '#plans' }, 'See plans') : left.length ? el('a', { class: 'btn gold', href: '#remedial', id: 'goRemedial' }, `Do the review questions (${a.remed.length - left.length}/${a.remed.length})`) : el('a', { class: 'btn gold', href: '#test', id: 'goRetake' }, `Take the equivalent paper (Paper ${Core.nextForm(st)})`),
          wrong ? el('button', { type: 'button', class: 'btn' + (a.passed ? ' primary' : ''), id: 'reviewWrong', onclick: () => { UI.reviewing = true; const d = m.querySelector(`details[data-attempt="${a.n}"]`); if (d) { d.open = true; d.scrollIntoView({ behavior: 'smooth', block: 'start' }); } } }, `Review ${wrong} mistake${wrong > 1 ? 's' : ''}`) : null,
          open.length ? el('a', { class: 'btn', id: 'lessonsLeft', href: '#v-' + R(open[0].id) }, `${open.length} lesson${open.length > 1 ? 's' : ''} still to finish: go to ${open[0].id}`) : null,
          a.passed && LEADERBOARD ? el('a', { class: 'btn', href: '#board' }, '🏆 Leaderboard') : null, a.passed ? el('a', { class: 'btn', href: '#cert' }, '🎓 Certificate') : null, utPrintLink()] }));
    }
    UI.reviewing = false;
    if (a.passed && a.status !== 'pending') journeyResult(m);
    else if (a.status !== 'pending' && a.weak.length) {   // a paper waiting for a marker has no weak objectives yet
      const rows = a.weak.map((o, i) => { const sg = C.segments[o], s = Core.sec(sg[0]), b = a.byObj[o], t = `Rewatch lesson ${s.id}: ${sg[3]} (${fullT(s, sg[1])}–${fullT(s, sg[2])})`;
        const row = markRow(b.got, b.max, false, en('span', {}, objT(o)), el('button', { class: 'btn small', type: 'button', title: t, 'aria-label': t, onclick: () => go('v-' + R(s.id), { seek: { sec: s.id, from: sg[1], to: sg[2] } }) }, ...(quiet ? [el('span', {}, el('span', {}, 'Watch'), ' ' + s.id)] : [svgI(I.play, 15), s.id]))); row.hidden = i > 3; return row; });
      const all = rows.length > 4 ? el('button', { type: 'button', class: 'btn small', id: 'weakAll', onclick: () => { rows.forEach(x => { x.hidden = false; }); all.remove(); } }, `Show all ${rows.length}`) : null;
      const box = marksCard('Where you lost marks', rows); if (all) box.append(all); m.append(box);
    }
    m.append(...[Core.IS_ESL ? grammarResult(a) : null, sk].filter(Boolean).map(c => foldCard(c)));   // ESL: the mark comes first, then grammar and skills
    const hist = fold('Attempt history', String(at.length), el('div', { class: 'tablewrap notex' }, el('table', { class: 'grid', id: 'history' }, el('tr', {}, ...['Attempt', 'Paper', 'Date', 'Score', '%', 'Result'].map(h => el('th', {}, h))), ...at.map(attemptRow))));
    at.slice().reverse().forEach(x => {
      const qs = paperOf(x), no = utGroup(qs).map(q => q.qn + (q.part ? `(${q.part})` : '')); const lost = lostIn(x), miss = qs.filter(lost).length, det = fold(`Solutions – attempt ${x.n} (Paper ${x.form})`, miss ? `${miss} question${miss > 1 ? 's' : ''} to look at again` : null); det.dataset.attempt = String(x.n);
      // every question as it was in the exam room (picture, table, text), with the learner's answer in it; drawn when the card is opened
      const draw = () => { if (det.dataset.on) return; det.dataset.on = '1';
        const P = inParts(qs.map((q, i) => { const p = x.per[q.id] || {}, sol = (st.solutions || {})[q.id] || {}, said = x.answers ? x.answers[q.id] : undefined, other = replaced(q, p);
          const card = el('div', { class: 'sol chrev ' + (p.pts == null ? '' : lost(q) ? 'no' : 'ok'), 'data-id': q.id }, el('div', { class: 'chrevh' }, el('b', {}, `Question ${no[i]}`), el('span', { class: 'chmark' }, p.pts == null ? 'awaiting marking' : `${lost(q) ? '✗' : '✓'} ${+p.pts.toFixed(2)}/${p.max} mark${p.max > 1 ? 's' : ''}`)), el('p', { class: other ? 'muted' : 'qp' }, other ? REPLACED : q.prompt)); if (other) return card;
          const body = el('div', { class: quiet ? 'qcard' : null }), qq = q.type === 'mcq' && sol.answer ? { ...q, options: q.options.map(o => ({ ...o, ok: o.t === sol.answer })) } : q; card.append(body);
          try { const api = QE.renderBody(qq, body, { seed: 'rev' + x.n, resp: said }); api.lock(); if (api.markOpts && q.type === 'mcq' && sol.answer) api.markOpts(); } catch (e) { body.textContent = ''; }   // a question that cannot be drawn still shows its answers
          card.append(...[x.answers ? el('p', { class: 'pcsaid' }, 'Your answer: ', en('b', {}, pcSaid(q, said))) : null, el('p', {}, el('b', {}, 'Answer: '), sol.answer ? en('span', {}, sol.answer) : 'shown on the device that submitted this attempt'),
            sol.reason ? el('p', { class: 'pcwhy' }, el('b', {}, 'Worked solution: '), en('span', {}, QE.sentences(sol.reason).join(' '))) : null].filter(Boolean)); return card; }),
          qs.map((q, i) => [no[i], (x.per[q.id] || {}).pts == null ? '' : lost(q) ? 'bad' : 'ok']), Math.max(0, qs.findIndex(lost))); det.append(...(quiet ? [el('div', { class: 'calm qset' }, ...P)] : P)); };
      det.addEventListener('toggle', () => { if (det.open) draw(); }); if (x === a && miss) { det.open = true; draw(); }
      m.append(det);
    });
    m.append(hist);
  }

  /* ---------- concept map (Camday's own maps for every unit): tap a concept → its video and questions ---------- */
  const inHand = () => C.sections.find(s => !Core.secLock(st, s) && !Core.secDone(st, s)) || {};   // the lesson the learner is at, {} when none is left
  function cmapLayout(cm) {
    const big = calm(), COLW = 220, X0 = 110, W = { root: 210, key: 196, node: 184, info: 196 }, CH = big ? { root: 20, key: 22, node: 20, info: 22 } : { root: 22, key: 26, node: 27, info: 29 }, TL = big ? 20 : 19, DL = big ? 19 : 17;   // big: Stages 7–9, letters that can be read
    const wrap = (t, n) => { const out = []; let line = ''; String(t).split(' ').forEach(w => { if ((line + ' ' + w).trim().length > n) { if (line) out.push(line); line = w; } else line = (line + ' ' + w).trim(); }); if (line) out.push(line); return out; };
    const nodes = cm.nodes.map(n => { const w = W[n.k] || 184, title = wrap(n.t, big ? 16 : n.k === 'root' ? 18 : 22), det = (n.d || []).flatMap(x => wrap(x, CH[n.k] || 26).map((l, i) => (i ? '  ' : '• ') + l));
      const h = 18 + title.length * (n.k === 'root' ? 24 : TL) + (det.length ? 8 + det.length * DL : 0) + 10; return { ...n, w, h, title, det }; });
    const rows = {}; nodes.forEach(n => { rows[n.r] = Math.max(rows[n.r] || 0, n.h); });
    const ys = {}; let y = 30; Object.keys(rows).map(Number).sort((a, b) => a - b).forEach(r => { ys[r] = y; y += rows[r] + (big ? 56 : 74); });
    nodes.forEach(n => { n.x = X0 + n.c * COLW; n.y = ys[n.r] + (rows[n.r] - n.h) / 2; });
    return { nodes, TL, DL, W: X0 * 2 + 4 * COLW, H: y - (big ? 32 : 30), by: Object.fromEntries(nodes.map(n => [n.id, n])) };
  }
  function cmapSvg(cm, interactive) {
    const L = cmapLayout(cm), quiet = calm(), hand = quiet && inHand().id, done = quiet ? C.sections.filter(s => Core.secDone(st, s)).map(s => s.id) : []; let svg = `<svg viewBox="0 0 ${L.W} ${L.H}" xmlns="http://www.w3.org/2000/svg" class="cmsvg" ${interactive ? 'id="mmsvg"' : ''} role="img" aria-label="${esc(C.unit.title)} concept map"><defs><marker id="cmarr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8DA6CC"/></marker></defs>`;
    cm.links.forEach(([a, b, lab], i) => { const p = L.by[a], q = L.by[b]; let x1, y1, x2, y2, d;
      if (q.r > p.r) { x1 = p.x; y1 = p.y + p.h; x2 = q.x; y2 = q.y; const my = (y1 + y2) / 2; d = `M${x1} ${y1} C${x1} ${my} ${x2} ${my} ${x2} ${y2 - 2}`; }
      else if (q.r < p.r) { x1 = p.x; y1 = p.y; x2 = q.x; y2 = q.y + q.h; const my = (y1 + y2) / 2; d = `M${x1} ${y1} C${x1} ${my} ${x2} ${my} ${x2} ${y2 + 2}`; }
      else { const dir = q.x > p.x ? 1 : -1; x1 = p.x + dir * p.w / 2; y1 = p.y + p.h / 2; x2 = q.x - dir * q.w / 2; y2 = q.y + q.h / 2; d = `M${x1} ${y1} C${(x1 + x2) / 2} ${y1} ${(x1 + x2) / 2} ${y2} ${x2 - dir * 2} ${y2}`; }
      svg += `<path d="${d}" class="cml" marker-end="url(#cmarr)" style="animation-delay:${i * .05}s"/>`;
      if (lab) { const lx = (x1 + x2) / 2, ly = (y1 + y2) / 2; const tw = lab.length * (quiet ? 8 : 6.4) + 12; svg += `<g class="cmlab"><rect x="${lx - tw / 2}" y="${ly - 10}" width="${tw}" height="19" rx="9"/><text x="${lx}" y="${ly + 4}" text-anchor="middle">${esc(lab)}</text></g>`; } });
    L.nodes.forEach(n => { const x = n.x - n.w / 2; const ok = done.includes(n.s), tab = String(n.s).length * 9 + 10; let t = `<g class="cmn k-${n.k}${hand === n.s ? ' now' : ''}" data-id="${n.id}" ${interactive ? 'tabindex="0" role="button"' : ''} aria-label="${esc(n.t)} – topic ${n.s}${ok ? ', completed' : ''}"><rect x="${x}" y="${n.y}" width="${n.w}" height="${n.h}" rx="${n.k === 'root' ? 26 : 14}"/>`;
      let yy = n.y + (n.k === 'root' ? 30 : 24); n.title.forEach(l => { t += `<text x="${n.x}" y="${yy}" text-anchor="middle" class="tt">${esc(l)}</text>`; yy += n.k === 'root' ? 24 : L.TL; });
      if (n.det.length) { yy += 4; n.det.forEach(l => { t += `<text x="${x + 12}" y="${yy}" class="dd">${esc(l)}</text>`; yy += L.DL; }); }
      t += quiet ? `<g transform="translate(${x + n.w - 6} ${n.y})" class="cmt"><rect x="${ok ? -tab - 16 : -tab}" y="-11" width="${ok ? tab + 16 : tab}" height="22" rx="4"/><text x="${ok ? -tab / 2 - 14 : -tab / 2}" y="5" text-anchor="middle" class="sec">${n.s}</text>${ok ? '<path d="M-14 0l4 4 7-8"/>' : ''}</g></g>` : `<text x="${x + n.w - 10}" y="${n.y + 14}" text-anchor="end" class="sec">${n.s}</text></g>`; svg += t; });
    const box = en('div', { class: 'mmbox cmbox', html: svg + '</svg>' }); box._L = L; return box;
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
    const filt = UI.wf || 'all', quiet = calm(), some = all().length > 0, taught = (C.sections || []).filter(s => (s.vocab || []).length);
    const gameHost = el('div'), more = quiet ? el('div', { class: 'wmore' }) : m;
    const playBtn = el('button', { type: 'button', class: 'btn gold', id: 'wordsPlay', disabled: all().length < 1 ? true : null, onclick: () => {
      const learning = all().filter(x => !x.known); const words = learning.length ? learning : all();
      const pool = all().concat((C.sections || []).flatMap(s => s.vocab || []).map(v => Object.assign({}, v))).filter((x, i, a) => a.findIndex(y => y.w.toLowerCase() === x.w.toLowerCase()) === i);
      const away = on => { list.hidden = tools.hidden = on; if (quiet) more.hidden = playBtn.parentNode.hidden = on; };   // Stages 7–9: while the words are practised nothing else stands on the page
      away(true); gameHost.hidden = false; Words.game(gameHost, words, pool, () => { gameHost.hidden = true; away(false); draw(); if (quiet) playBtn.focus(); });
      if (quiet) { gameHost.tabIndex = -1; gameHost.focus({ preventScroll: true }); } } }, quiet ? 'Practise my words' : '🎮 Practise my words'), n = f => String(all().filter(f).length);
    m.append(band({ title: 'My word book', sub: quiet ? 'Words you want to remember, with your own notes.' : 'Keep the words you want to remember. Listen to them, write a note, and play the word game. Tap “I know it” when a word is easy for you.', act: playBtn,
      mid: quiet ? [] : [nums([statCard('📒', String(all().length), 'words saved'), statCard('✏', n(x => !x.known), 'still learning'), statCard('⭐', n(x => x.known), 'I know it ✓')])] }));
    const tabs = el('div', { class: 'tabs', role: 'tablist' }, ...[['all', 'All'], ['learn', 'Still learning'], ['known', 'I know it ✓']].map(([k, t]) => el('button', { type: 'button', role: 'tab', 'aria-selected': String(filt === k), class: filt === k ? 'on' : '', onclick: () => { UI.wf = k; render(); } }, t, quiet ? [' ', el('small', {}, n(x => k === 'all' || (k === 'known') === !!x.known))] : null)));
    const tools = el('div', { class: 'wtools', hidden: quiet && !some ? true : null }, tabs);
    const list = el('div', { class: 'wlist' });
    m.append(tools, gameHost, list, ...(quiet ? [more] : []));
    if (tricky.length) more.append(el('section', { class: 'card wtricky' }, el('b', { class: 'lex' }, `💡 Words you found tricky in Unit ${Core.UNO}`), el('p', { class: 'muted', style: 'margin:4px 0 10px' }, 'Save them so you can practise them again.'),
      el('div', { class: 'wbgrid' }, ...tricky.map(t => el('div', { class: 'wcard' }, el('button', { type: 'button', class: 'wplay', onclick: () => Words.say(t.v) }, el('span', { class: 'we' }, t.v.emoji || '🔤'), en('b', {}, t.v.w), en('small', {}, t.v.def)), Words.star(t.v, t.sec, () => setTimeout(render, 400)))))));
    const form = Words.addForm(null, () => { UI.addOpen = true; render(); });
    if (quiet) { const box = fold('Add my own word', null, form); box.open = !!UI.addOpen || !some && !taught.length; UI.addOpen = false; form.querySelector('.btn').classList.toggle('primary', !some); more.append(box); } else more.append(form);   // one yellow button: to practise, and in an empty book to write the first word
    more.append(...taught.map(s => fold(el('span', { 'data-notr': '' }, `${s.id} ${s.title}`), `${s.vocab.length} words`, el('div', { class: 'wbgrid' }, ...s.vocab.map(v => el('div', { class: 'wcard' }, el('button', { type: 'button', class: 'wplay', onclick: () => Words.say(v) }, el('span', { class: 'we' }, v.emoji || '🔤'), en('b', {}, v.w), en('small', {}, v.def)), Words.star(v, s.id, () => draw())))))));
    if (quiet && !some && taught.length) more.querySelector('.wbgrid').parentNode.open = true;   // an empty book shows where its words come from
    function draw() {
      list.innerHTML = ''; const ws = all().filter(x => filt === 'all' || (filt === 'learn' ? !x.known : x.known));
      if (!ws.length) { list.append(el('div', { class: 'card wempty' }, el('div', { class: 'big' }, quiet ? '📒' : '⭐'), el('p', {}, all().length ? 'No words here yet.' : quiet && !taught.length ? 'Your word book is empty. Write your first word below.' : 'Your word book is empty. Tap ☆ Save on a word in a lesson, or add your own word below.'))); return; }
      let lastU = null;
      ws.forEach(x => {
        if (x.unit !== lastU) { lastU = x.unit; list.append(el('h3', { class: 'wuh' }, x.unit ? `Unit ${x.unit}` : 'My own words')); }
        const note = el('textarea', { rows: 2, maxlength: 300, placeholder: 'My note…', 'aria-label': 'My note for ' + x.w }); note.value = x.note || ''; let tm = null; note.oninput = () => { clearTimeout(tm); tm = setTimeout(() => Words.update(x.w, { note: note.value }), 400); };
        list.append(el('div', { class: 'card wentry' + (x.known ? ' known' : '') },
          el('button', { type: 'button', class: 'wbig', 'aria-label': 'Listen: ' + x.w, onclick: () => Words.say(x) }, el('span', { class: 'we' }, x.emoji || '🔤'), el('span', { class: 'wp' }, '🔊')),
          el('div', { class: 'wtext' }, en('b', {}, x.w), x.def ? en('p', {}, x.def) : null, x.sec ? el('small', { class: 'muted' }, 'Lesson ' + x.sec) : null, quiet ? null : note), quiet ? note : null,
          el('div', { class: 'wacts' }, el('button', { type: 'button', class: 'btn small' + (x.known ? ' ok' : ''), 'aria-pressed': String(!!x.known), onclick: () => { Words.update(x.w, { known: !x.known }); render(); } }, x.known ? '✓ I know it' : 'I know it'),
            el('button', { type: 'button', class: 'btn small ghost', 'aria-label': 'Remove ' + x.w, onclick: () => { Words.remove(x.w); render(); } }, '🗑'))));
      });
    }
    draw();
  }

  function viewMap() {
    if (C.cmap && !hasMap(C)) return go('u-' + Core.UNO);
    const m = $main();
    m.append(band({ small: el('a', { href: '#u-' + Core.UNO }, `Unit ${Core.UNO} · ${C.unit.title}`), title: 'Concept map', sub: `How the big ideas of Unit ${Core.UNO} connect. Tap any box to ${C.sections[0] && C.sections[0].lesson ? 'read' : 'watch'} that part of the lesson and answer its questions.` }));
    if (!C.cmap) { m.append(el('p', { class: 'muted' }, 'Concept map coming soon.')); return; }
    const box = cmapSvg(C.cmap, true), L = box._L, svgEl = box.querySelector('svg');
    // a zoomed map is wider than its box and is moved there by a finger, the wheel or the Tab key; before, the boxes at its edges were out of reach. x, y: what stands in the middle, as parts of the drawing
    let z = 1; const show = (k, x, y) => { z = Math.min(4.5, Math.max(1, k)); svgEl.style.width = z * 100 + '%'; box.scrollLeft = x * box.scrollWidth - box.clientWidth / 2; box.scrollTop = y * box.scrollHeight - box.clientHeight / 2; };
    const zoom = f => show(z * f, (box.scrollLeft + box.clientWidth / 2) / box.scrollWidth, (box.scrollTop + box.clientHeight / 2) / box.scrollHeight);
    const detail = el('section', { class: 'card mmdetail' + (calm() ? ' calm' : ''), id: 'cmDetail', 'aria-live': 'polite' });
    const shut = () => { const g = box.querySelector('.cmn.on'); drawer.hidden = true; drawer.querySelectorAll('video').forEach(v => v.pause()); box.querySelectorAll('.cmn').forEach(x => x.classList.remove('on')); if (g) g.focus({ preventScroll: true }); };
    const drawer = el('aside', { class: 'cmdrawer', hidden: true, role: 'dialog', tabindex: '-1', 'aria-label': 'Concept details', onkeydown: e => { if (e.key === 'Escape') shut(); } }, el('button', { class: 'btn small ghost cmclose', type: 'button', onclick: shut }, '✕ Close'), detail);
    m.append(el('div', { class: 'btnrow cmzoom' }, el('button', { class: 'chip', type: 'button', onclick: () => zoom(1.33) }, '＋ Zoom in'), el('button', { class: 'chip', type: 'button', onclick: () => zoom(0.75) }, '－ Zoom out'),
      el('button', { class: 'chip', type: 'button', onclick: () => { show(1, 0, 0); box.querySelectorAll('.cmn').forEach(n => n.classList.remove('on')); } }, 'Show all')), box, drawer);
    const pick = id => {
      const n = L.by[id]; if (!n) return; const g = box.querySelector(`.cmn[data-id="${id}"]`); box.querySelectorAll('.cmn').forEach(x => x.classList.toggle('on', x === g));
      const s = Core.sec(n.s); const lock = st ? Core.secLock(st, s) : null; drawer.hidden = false; drawer.scrollTop = 0; drawer.focus({ preventScroll: true });
      detail.innerHTML = ''; detail.append(el('span', { class: 'eyebrow' }, calm() ? `Lesson ${s.id}: ${s.title}` : `TOPIC ${s.id} · ${s.title.toUpperCase()}`), en('h3', { style: 'margin:2px 0 6px;font-size:24px' }, n.t), ...(n.d || []).map(x => en('p', { style: 'margin:0 0 4px' }, '• ' + x)));
      if (lock && lock.paywall) { detail.append(el('p', { class: 'muted' }, '🔒 ' + lock.reason), el('a', { class: 'btn small gold', href: '#' + lock.route }, lock.guest ? 'Sign up free' : 'See plans')); return; }
      if (s.lesson) { const idea = (s.lesson || []).find(b => b.k === 'idea'); detail.append(...(idea ? [en('div', { class: 'lblock lb-idea', style: 'margin:8px 0' }, el('b', {}, idea.t), ...idea.p.slice(0, 2).map(t => el('p', { style: 'margin:4px 0' }, ...String(t).split(/(\*\*[^*]+\*\*)/).map(part => /^\*\*.*\*\*$/.test(part) ? el('b', {}, part.slice(2, -2)) : part))))] : []),
        el('div', { class: 'btnrow' }, el('a', { class: 'btn primary small', href: '#v-' + R(s.id) }, `📖 Lesson ${s.id} with check questions`), el('a', { class: 'btn small', href: '#ex-' + R(s.id) }, `All questions for ${s.id}`))); }
      else { const vid = el('video', { class: 'cmvideo', controls: true, preload: 'metadata', playsinline: true, src: null, poster: (s.lv || {}).poster || null }), load = () => { if (s.lv) setVideo(vid, s.lv); }, gone = pageRetry(vid, load, 'film'); load();
      detail.append(el('div', { class: 'cmvid' }, vid, gone), el('div', { class: 'btnrow' }, el('a', { class: 'btn primary small', href: '#v-' + R(s.id) }, svgI(I.play, 14, '#fff', 2.6), `Full lesson ${s.id} with pause questions`), el('a', { class: 'btn small', href: '#ex-' + R(s.id) }, `All questions for ${s.id}`))); }
      if (!st) return;
      if (lock) { detail.append(el('p', { class: 'muted' }, '🔒 Questions for this topic open after: ' + lock.reason)); return; }
      const pool = s.req.concat(s.prac).filter(q => !(st.items[q.id] || {}).done); const qs = (pool.length ? pool : s.req).slice(0, 3);
      detail.append(el('h4', { style: 'margin:14px 0 4px' }, `Try ${qs.length} question${qs.length === 1 ? '' : 's'} on this idea`));
      qs.forEach(q => { const card = el('div', { class: 'card qcard cmq' }); detail.append(card); const rec = st.items[q.id] = st.items[q.id] || { tries: 0 };
        QE.practice(q, card, { rec, free: Core.banked(st, q.id, rec), seed: st.id, save: () => Core.persist(), onCheck: onCheck(card, q, rec), onDone: () => { rec.done = true; Core.persist(); refreshToc(); } }); });
    };
    box.querySelectorAll('.cmn').forEach(g => { const act = () => pick(g.dataset.id); g.addEventListener('click', act); g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); act(); } }); });
    if (UI.mmPick != null) { pick(UI.mmPick); UI.mmPick = null; }
    if (calm()) { const now = inHand().id, at = L.nodes.find(n => n.s === now) || L.nodes.find(n => n.k === 'root') || L.nodes[0]; show(.86 * L.W / box.clientWidth, at.x / L.W, (at.y + at.h / 2) / L.H); }   // its small letters are 14 units high: 12 px and more on every screen, and the lesson in hand stands in the middle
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
  function profileHead(top) {   // top: in Stages 7–9 this is the head of the page, with its numbers and the next step
    const paid = profilePaid(), l = st.learner || {};
    const cover = el('div', { class: 'profcover', html: Avatars.cover((paid && l.cover) || Avatars.DEFAULT_COVER) });
    if (paid) cover.append(el('button', { class: 'btn small profedit', type: 'button', id: 'pickCover', onclick: () => picker('cover') }, 'Change cover'));
    const av = el('button', { class: 'profav', type: 'button', id: 'pickAvatar', 'aria-label': paid ? 'Change avatar' : 'Enrol in a course to choose an avatar', onclick: () => paid ? picker('avatar') : go('plans') }, initialChip(96));
    const row = el('div', { class: 'badgerow', id: 'badgeRow' });
    const box = el('section', { class: 'card profhead' + (paid ? '' : ' unpaid'), id: 'profileHead' }, cover,
      el('div', { class: 'profrow' }, av, el('div', { class: 'profname' }, el('h2', { 'aria-level': top ? '1' : null }, top ? `${st.alias}'s progress` : st.alias), el('small', { class: 'muted' }, `Cambridge ${Core.stageLabel()}`)), ...(top || [])),
      paid ? null : el('div', { class: 'proflock', id: 'profileLock' }, el('span', { html: AtomicIcons.html('lock', { size: 20 }) }), el('span', {}, 'Enrol in a course to choose an avatar and a cover, and to collect achievement frames.'), el('a', { class: 'btn small primary', href: '#plans' }, 'Enrol to unlock')),
      row);
    const frame = (id, pic, title, sub, pct, won) => el('div', { class: 'bframe' + (won ? ' won' : ' todo') + (paid ? '' : ' locked'), id, 'data-won': won ? '1' : '0' },
      el('span', { class: 'bpic', html: pic }), el('b', {}, title), el('span', { class: 'trbar', role: 'progressbar', 'aria-valuemin': '0', 'aria-valuemax': '100', 'aria-valuenow': String(pct), 'aria-label': title }, el('i', { style: `width:${pct}%` })), el('small', {}, sub));
    (async () => {
      const keys = Core.myCourses().length ? Core.myCourses() : [Core.STAGE];
      const prog = await Promise.all(keys.map(k => Core.courseProgress(k).then(p => [k, p]).catch(() => [k, { lessons: 0, tests: 0, passed: 0, units: 0 }])));
      prog.forEach(([k, p]) => { const W = window.Islands && Islands.world(k), won = p.units > 0 && p.passed >= p.units, pct = W ? Math.round((p.lessons + p.tests) / 2) : Math.round(p.passed / (p.units || 1) * 100);
        row.append(frame('badgeCourse' + k, W ? Islands.journeyBadge(W, won) : Art.svg('palm', 48), W ? W.title.replace(/^\w+ Explorers: /, '') : Core.stageLabel(k), W ? `${Core.stageLabel(k)} · ${pct}%` : `${p.passed} of ${p.units} units passed`, pct, won)); });
      const best = bestStreak(st.days);
      [7, 30, 100].forEach(n => row.append(frame('badgeStreak' + n, AtomicIcons.html('flame', { filled: best >= n, size: 48, color: '#E8590C' }), `${n}-day streak`, best >= n ? `Best streak: ${best} days` : n - best === 1 ? '1 day to go' : `${n - best} days to go`, Math.min(100, Math.round(best / n * 100)), best >= n)));
      const li = Core.levelInfo();
      row.append(frame('badgeLevel', `<span class="blevel">${li.level}</span>`, `Level ${li.level}`, `${li.to - li.xp} XP to level ${li.level + 1}`, li.pct, li.level > 1));
      const got = prog.filter(([, p]) => p.units > 0 && p.passed >= p.units).length;
      row.append(frame('badgeCert', AtomicIcons.html('trophy', { size: 48 }), 'Certificates', `${got} of ${prog.length} courses complete`, prog.length ? Math.round(got / prog.length * 100) : 0, got > 0));
      const far = x => +x.querySelector('.trbar').getAttribute('aria-valuenow'), next = top && [...row.querySelectorAll('.todo')].sort((a, b) => far(b) - far(a))[0]; if (next) { next.classList.add('next'); row.prepend(next); }   // the one to reach next comes first
    })();
    return box;
  }
  function viewProfile() {
    const m = $main(); const wl = wrongList(); const nx = Core.nextActivity(st);
    const rs = Core.rankScore(st);
    const sk = Core.streak(st), quiet = calm(), own = quiet && !isGuest() && window.Avatars;
    const facts = [statCard('🔥', `${sk} day${sk === 1 ? '' : 's'}`, 'learning streak'), statCard('⭐', `Level ${Core.levelInfo().level}`, `${Core.levelInfo().xp} XP`), statCard('⏱', hrs(Core.totalSeconds()), 'you have studied')];
    const resume = () => { location.hash = 'home'; setTimeout(() => document.getElementById('resumeBtn') && document.getElementById('resumeBtn').click(), 0); };
    if (own) document.getElementById('wrap').classList.add('landing'); else pageHero(isGuest() ? 'Your progress' : `${st.alias}'s progress`, isGuest() ? 'Sign up free to keep your progress on any device.' : `Everything you have done in Unit ${Core.UNO}, what is next, and what is worth revising.`, facts);
    if (!isGuest() && window.Avatars) m.append(profileHead(own && [nums(facts), el('div', { class: 'profact' }, el('button', { class: 'btn gold', type: 'button', id: 'tileResume', onclick: resume }, 'Continue learning'), el('small', {}, nx.label))]));
    const tile = (icon, t, sub, on, id) => el('button', { class: 'tile lift', type: 'button', onclick: on, id }, el('span', { class: 'ti' }, icon), el('b', {}, t), el('small', {}, sub));
    m.append(el('div', { class: 'tiles' },
      own ? null : tile('▶', 'Continue learning', nx.label, resume, 'tileResume'),
      tile('↺', 'Redo wrong answers', `${wl.length} question${wl.length === 1 ? '' : 's'}`, () => startDrill('Redo wrong answers', wl, 'wrong'), 'tileWrong'),
      tile('🧩', 'Revise by topic', `${Object.keys(C.objectives).length} learning objectives`, () => go('topic'), 'tileTopic'),
      quiet && st.ws.length ? el('div', { class: 'tile lift', id: 'tileWs' }, el('span', { class: 'ti' }, '📄'), el('b', {}, 'Worksheets opened'), el('small', {}, ...st.ws.map(x => el('a', { href: '#ws-' + R(x), 'aria-label': 'Worksheet ' + x }, x)))) : tile('📄', 'Worksheets opened', st.ws.length ? st.ws.map(x => 'Section ' + x).join(', ') : 'none opened yet', () => go(st.ws.length ? 'ws-' + R(st.ws[st.ws.length - 1]) : 'ws-3-1'), 'tileWs')));
    if (st.ws.length && !quiet) m.append(el('div', { class: 'btnrow' }, ...st.ws.map(x => el('a', { class: 'chip', href: '#ws-' + R(x) }, '📄 Worksheet ' + x))));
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
    const cell = (done, total, name) => el('span', { class: 'pt-cell' }, el('small', {}, name), el('b', {}, nOf(done, total)), el('span', { class: 'pbar mini' + (total && done >= total ? ' ok' : '') }, el('i', { style: `width:${total ? Math.round(done / total * 100) : 0}%` })));
    const read = C.sections[0] && C.sections[0].lesson, hand = quiet && inHand().id;
    const rowsP = C.sections.map(s => { const p = lp(s), vd = Core.videoDone(st, s), core = p.requiredDone, pr = s.prac.filter(q => (st.items[q.id] || {}).done).length, ad = s.adv.filter(q => (st.items[q.id] || {}).done).length, done = Core.secDone(st, s), started = vd || core || p.done;
      return el('a', { class: 'pt-row' + (quiet && done ? ' done' : s.id === hand ? ' cur' : ''), href: '#v-' + R(s.id), title: FOUR() ? PracticeLevels.rule(p) : null }, el('span', { class: 'pt-topic' }, el('span', { class: 'pt-num' }, s.id, quiet && done ? el('i', {}, '✓') : null), el('b', { 'data-notr': '' }, s.title)),
        quiet ? el('span', { class: 'pt-cell' }, el('small', {}, read ? 'Lesson' : 'Video'), el('b', { role: 'img', 'aria-label': vd ? 'Completed' : 'Not yet' }, vd ? '✓' : '–')) : el('span', { class: 'pt-cell' }, vd ? el('span', { class: 'status done' }, '✓ Done') : el('span', { class: 'status todo' }, 'Not yet')), cell(core, p.required, FOUR() ? 'Required' : 'Core'), ...(FOUR() ? [cell(p.done, p.total, 'Practice'), cell(p.correct, p.total, 'Correct')] : [cell(pr, s.prac.length, 'Practice'), cell(ad, s.adv.length, 'Extension')]),
        el('span', { class: quiet ? 'sr-only' : null }, done ? el('span', { class: 'status done' }, '✓ Complete') : started ? el('span', { class: 'status cur' }, 'In progress') : el('span', { class: 'status todo' }, 'Not started'))); });
    const att = Core.attempts(st).length;
    m.append(el('section', { class: 'card ptable', id: 'unitProgress' }, el('div', { class: 'pc-head' }, el('div', {}, el('span', { class: 'hl' }, `Unit ${Core.UNO}`), el('h2', { 'data-notr': '' }, C.unit.title)), el('a', { class: 'btn small', href: '#u-' + Core.UNO }, 'Open the unit', el('span', { class: 'arr' }, ' →'))),
      el('div', { class: 'pt-row h' }, el('span', {}, 'TOPIC'), el('span', {}, read ? 'LESSON' : 'VIDEO'), ...(FOUR() ? ['REQUIRED', 'PRACTICE', 'CORRECT'] : ['CORE', 'PRACTICE', 'ADVANCED']).map(t => el('span', {}, t)), el('span', {}, 'STATUS')), ...rowsP,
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
  const ERR = { other_device: 'Your account was signed in on another device.', practised: 'You have practised this paper, so it can no longer be sat as a timed paper.', not_taken: 'Sit this paper first to see all its solutions.', wrong_question: 'That question is not on this paper.', locked: 'This course is not open yet.', bad_email: 'Please enter a valid email address.', weak_password: 'Use at least 8 characters for your password.', pwned_password: 'This password has appeared in a data leak on another website. Please choose a different one.', email_taken: 'An account with this email already exists – sign in instead.', no_account: 'There is no Camday account with this address.',
    bad_credentials: 'That email and password do not match.', account_disabled: 'This account has been switched off by Camday. Please contact us via Help & contact.', user_banned: 'This account has been switched off by Camday. Please contact us via Help & contact.', admin_only: 'Only administrators can do this.', own_admin: 'You cannot remove your own administrator role.', own_account: 'You cannot switch off your own account.', sign_in: 'Please sign in again.', parental_consent: 'Please tick the parental consent box.', bad_nickname: 'Use a nickname of 2–24 characters.',
    subscription_required: 'This needs a Camday course plan.', locked: 'Finish every lesson or video and every Core question first.', awaiting_marking: 'Your last test is still being marked.', review_first: 'Finish your review questions first.',
    already_passed: 'You have already passed this test.', old_sitting: 'This paper was opened again later, or it was started more than a day ago. These answers can no longer be handed in. Please open the paper again.', wrong_paper: 'Please reload the page and try again.', paper_changed: 'Please reload the page and try again.', confirm: 'Type the confirmation exactly as shown.', staff_only: 'Staff only.', message: 'Please write a short message.' };
  const errText = e => ERR[e && e.code] || (e && e.detail) || 'Something went wrong. Please try again.';
  const COUNTRIES = [['GB', 'United Kingdom'], ['SG', 'Singapore'], ['MY', 'Malaysia'], ['TH', 'Thailand'], ['VN', 'Vietnam'], ['ID', 'Indonesia'], ['PH', 'Philippines'], ['XX', 'Another country']];
  const field = (label, input, hint) => el('label', { class: 'field' }, el('span', {}, label), input, hint ? el('small', { class: 'muted' }, hint) : null);
  const errBox = () => el('p', { class: 'err', role: 'alert' });
  // a mistake stands at its own field, which gets the focus; the next letter takes it away (FIELD-ERR-01)
  function wrong(inp, t) {
    const id = inp.id + 'Err', old = document.getElementById(id), note = el('small', { class: 'err', role: 'alert', id }, t); if (old) old.remove();
    (inp.closest('.geyebox') || inp).after(note); inp.setAttribute('aria-invalid', 'true'); inp.setAttribute('aria-describedby', id); inp.focus({ preventScroll: true }); inp.scrollIntoView({ block: 'center' });   // clear of the header and of the bar with the buttons
    inp.addEventListener('input', () => { note.remove(); inp.removeAttribute('aria-invalid'); inp.removeAttribute('aria-describedby'); }, { once: true });
  }
  const narrow = (...kids) => el('section', { class: 'card narrow' }, ...kids);
  /* ---------- log in, sign up, forgotten password: the way into Camday. The picture is a world of the courses; the five steps of the sign-up are five places in it, and the guide stands at the one on the screen ---------- */
  const castOf = lv => (lv < 7 ? null : ['science', 'maths', 'esl'].map(x => Art.svg(CAST[x][lv], 96, '').replace(CAST[x][lv] === 'astronaut' ? /<rect[^>]*>/ : /$^/, '')));   // the astronaut comes with a night sky of his own
  // the guide of a course on the colour of its world
  function worldPic(k) {
    const w = Islands.world(k), c = stageChar(k >= 20 ? 'esl' : k >= 10 ? 'maths' : 'science', k, Core.levelOf(k));
    return el('span', { class: 'gworld' + (w ? '' : ' paper'), 'aria-hidden': 'true', style: w ? `background:${rgbOf(Islands.theme(w).bg)}` : null, html: w ? c.svg : castOf(Core.levelOf(k))[k >= 20 ? 2 : k >= 10 ? 1 : 0] });
  }
  function gateShell(card, kind = 'signin') {
    const pic = el('div', { class: 'gpic' }), cap = el('div', { class: 'gcap' }), art = el('aside', { class: 'gart', 'aria-hidden': 'true' }, pic, cap), now = { lv: 1 + new Date().getDate() % 6, at: 0 };   // log in: another world every day
    const paint = () => { const W = art.clientWidth, H = art.clientHeight; if (W && H) pic.innerHTML = Islands.way({ ...now, W, H, cast: castOf(now.lv), names: (now.names || []).map(TR) }); };
    document.getElementById('wrap').classList.add('authpage', 'pub'); document.body.classList.add('gate', 'g-' + kind); new ResizeObserver(paint).observe(art);
    return { node: el('div', { class: 'gatebox' }, art, card), set(o) {
      Object.assign(now, o); if (!now.lv) now.lv = 4; requestAnimationFrame(paint); const T = now.stage && Islands.world(now.stage) && [0, 10, 20].map(x => Islands.theme(Islands.world(now.stage + x)));   // the picture waits for the step beside it to be drawn: only then its size is right
      cap.replaceChildren(...(T ? [el('b', { 'data-notr': '1' }, Islands.placeName(Islands.world(now.stage))), ...T.map((t, i) => el('span', {}, el('b', {}, t.guide), ' ', ['Science', 'Mathematics', 'English'][i]))]
        : now.at ? [el('b', {}, 'Learn a little every day'), el('span', {}, `Start free: Units ${FREE_TWO} of your stage are open in all three subjects.`)] : [el('b', {}, 'Welcome back!'), el('span', {}, 'Your lessons, questions and progress in every subject are waiting for you.')]));
    } };
  }
  const gateTab = (n, name) => el('p', { class: 'gtab' }, el('span', { class: 'sr-only' }, n), el('b', { 'aria-hidden': 'true' }, n.replace(/\D+/g, ' ').trim().replace(' ', '/')), ' ', name);
  const gateBar = (back, ...kids) => el('div', { class: 'btnrow between gatebar' }, back ? el('button', { class: 'btn ghost gback', type: 'button', 'aria-label': 'Back', onclick: back }, '←') : null, ...kids);
  // a password can be looked at while it is typed
  function eyeField(label, input, hint) {
    const b = el('button', { type: 'button', class: 'geye', 'aria-label': 'Show the password', 'aria-pressed': 'false', onclick: () => { const on = input.type === 'password'; input.type = on ? 'text' : 'password'; b.setAttribute('aria-pressed', String(on)); input.focus(); },
      html: '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12c2.6-4.7 6-7 10-7s7.400 2.300 10 7c-2.600 4.700-6 7-10 7s-7.400-2.300-10-7z"/><circle cx="12" cy="12" r="3"/></svg>' });
    return el('div', { class: 'geyebox' }, field(label, input, hint), b);
  }

  /* ---------- the introduction page for visitors: web/home.js ---------- */
  // a visitor opens the chosen course at one lesson: its film or its practice; the menu shows what is locked
  async function openPreview(g, n, room) {
    try { if (g !== Core.STAGE) await Loading.overlay(`Opening Cambridge ${Core.stageLabel(g)}`, Core.switchStage(g)); if (room === 'xp') await Core.switchUnit(parseInt(n)); C = Core.C; } catch (x) { toast(errText(x)); return; }
    startGuest(n, room);
  }
  const lpMd = t => String(t || '').replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
  const Home = window.AtomicHome({ UI, go, $main, openPreview, unitIcon, faq, langPick, castOf });
  function faq() {
    const qa = [['Who is Camday for?', 'Learners aged about 4–14 following Cambridge Primary or Lower Secondary Science, Mathematics or English (Stages 1 to 9), at an international or bilingual school or studying at home.'],
      ['Do I need an account?', 'Not to look around: from the home page you can open the whole of Unit 3 of any course, with its practice. A free account opens the whole of Units 1 and 3 of your stage in all three subjects, with their tests, and Sets A and B of the Progress Check and Checkpoint papers (or Papers 1 and 2). A plan opens every unit and all the papers of your subjects.'],
      ['Which stage should I choose?', 'The stage your school year is studying. When you sign up you can take a short quiz on the stage before, per subject, and see which units are not secure yet.'],
      ['Can I study more than one stage?', 'One learner account studies one stage at a time, in one, two or all three subjects. When 70% of its practice is done and 70% of its Unit Tests are passed, you can move on to another stage. Every practice question counts, except the optional ones in English: Reading and Extra in Stages 6 to 9, and the grammar game in Stages 1 and 2.'],
      ['Is it a subscription?', 'No. You pay once for 6 months or for 1 year, for one, two or all three subjects of your stage. Nothing renews by itself. When the plan ends the course closes; your progress is kept, and you can renew at any time.'],
      ['What is the difference between the two plans?', `Both open everything in the course: lessons, notes, practice, Unit Tests and exam papers, and the experiments and lesson books where a course has them. The 1-year plan costs ${OFF12}% less than two 6-month plans and adds Tutor Camday – an AI tutor you can ask about any lesson – and, in English, speaking practice with the Tutor.`],
      ['What is Tutor Camday?', 'An AI tutor inside the course, in the 1-year plan. It knows the lesson you are on, gives a hint first and helps you reach the answer yourself. It is closed during tests. In English lessons you can also speak with the Tutor: a short conversation, with feedback. A parent allows the AI first; from 16 the learner decides.'],
      ['Will my parents know how I am doing?', 'The parent who opened the account can switch on study reports: an email after each day of study and when a unit is finished, and with a plan also one every week. They can be switched off at any time in Settings.'],
      ['How are Unit Tests marked?', 'Multiple-choice, diagram and data questions are marked automatically. If the family allows the AI, it marks longer written answers first. The Camday teaching team marks the rest, and you get a notification when it is done.'],
      ['Can I delete my data?', 'Yes. In Settings you can download everything we hold about you or delete your account, which removes all your learning records.']];
    return el('section', { class: 'card' }, el('h2', {}, 'Questions'), ...qa.map(([q, a]) => el('details', { class: 'faq' }, el('summary', {}, q), el('p', {}, a))));
  }

  /* ---------- sign up (3 steps, Mathspace style) / sign in ---------- */
  // ---- News: announcements + the roadmap of coming features (admins edit both in Admin → News & roadmap) ----
  async function viewNews() {
    const m = $main();
    pageHero('What’s new and what’s coming', 'Announcements from the Camday team and the features we are building next. Dates are our current plan and may move.', null, 'reporter');
    const [ann, road] = await Promise.all([Backend.announcements().catch(() => []), (Backend.roadmap ? Backend.roadmap() : Promise.resolve([])).catch(() => [])]);
    const when = d => { try { return new Date(d).toLocaleDateString(DLOC, { day: 'numeric', month: 'long', year: 'numeric' }); } catch (e) { return ''; } };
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
  // [name, Stage, age when it begins]: the sign-up offers those within a year of the learner's age (shared/signup-core.js)
  const SCHOOL_YEARS = [['Reception / Kindergarten', 1, 4], ['Year 1 / Kindergarten', 1, 5], ['Year 2 / Grade 1', 2, 6], ['Year 3 / Grade 2', 3, 7], ['Year 4 / Grade 3', 4, 8], ['Year 5 / Grade 4', 5, 9], ['Year 6 / Grade 5', 6, 10], ['Year 7 / Grade 6', 7, 11], ['Year 8 / Grade 7', 8, 12], ['Year 9 / Grade 8', 9, 13], ['Year 10 / Grade 9', 9, 14], ['Year 11 / Grade 10', 9, 15], ['Year 12 / Grade 11', 9, 16], ['Year 13 / Grade 12', 9, 17], ['Other', 0, 0]];
  const SUBJ_NAME = k => (k >= 20 ? 'English (ESL)' : k >= 10 ? 'Mathematics' : 'Science'), SHORT_NAME = k => (k >= 20 ? 'English' : SUBJ_NAME(k)), SUBJ_ICON = k => (k >= 20 ? '🗣' : k >= 10 ? '📐' : '🔬');
  const priceNum = s => Number(String(s).replace(/[^\d.]/g, '')) || 0;
  const money = (n, like) => { const m = String(like).match(/^(\D*)[\d.,]+(.*)$/) || ['', '', '']; return m[1] + n.toLocaleString('en-GB') + m[2]; };
  const BUNDLE = () => (window.ATOMIC_CONFIG || {}).bundlePrice || 'US$119';
  const PAIR = () => (window.ATOMIC_CONFIG || {}).pairPrice || 'US$95';
  const priceFor = n => (n <= 0 ? '–' : n === 1 ? PRICE : n === 2 ? PAIR() : BUNDLE());   // 1 subject, 2 subjects, 3 subjects (whole stage)
  const lvName = lv => (lv <= 6 ? 'Cambridge Primary' : 'Cambridge Lower Secondary');
  // A sign-up lives through a reload and a change of language in its tab: what was typed, the stage, the quizzes. It is written down when the page goes and taken out again by the next one (PLACE-KEEP-01).
  // Never the password, the code or what the code opened; and nothing at all of a child who came alone, until a parent has said yes with the code
  const TYPED = { suName: 'name', suEmail: 'email', suChild: 'child', suYear: 'birthYear', suGrade: 'grade', suSchool: 'school', suParent: 'parentEmail' };
  // Only a reload takes it: whoever comes back to the tab from another site, or types the address again, may be somebody else (PLACE-KEEP-02)
  try { const was = JSON.parse(sessionStorage.getItem('camday.signup')); if (was && was.step && location.hash === '#signup' && (performance.getEntriesByType('navigation')[0] || {}).type === 'reload') UI.su = was; } catch (x) { }
  addEventListener('pageshow', () => { try { sessionStorage.removeItem('camday.signup'); } catch (x) { } });
  const typed = F => { for (const id of Object.keys(TYPED)) { const x = document.getElementById(id); if (x) F[TYPED[id]] = x.value; } };
  addEventListener('pagehide', () => { const F = UI.su; if (!F || !F.who || location.hash !== '#signup') return; typed(F);
    if (F.who === 'self' && F.ticketUse !== 'child' && !(F.birthYear && !SignupCore.under16(Number(F.birthYear), F.turned16))) return;
    try { sessionStorage.setItem('camday.signup', JSON.stringify({ ...F, password: undefined, ticket: undefined, ticketFor: undefined, asking: false })); } catch (x) { } });
  addEventListener('hashchange', () => { if (UI.su && location.hash !== '#signup') { typed(UI.su); UI.su.password = ''; } });   // left for another page: the next one who opens the sign-up does not find the password in it (PLACE-KEEP-03)
  // again: the course of an older English quiz that a learner takes once more from the dashboard (#quiz-28). Only the quiz's own box stands there then, and the stage stays as it is
  function viewSignup(again, only) {   // only: the reading aloud of an English quiz without its questions, on the trial site
    const m = $main(); const e = errBox(); const F = again ? { step: 3, again, stage: again % 10 + 1, pl: { from: again % 10 + 1, phase: 'offer', only } } : UI.su = UI.su || { step: 1 };
    const card = el('section', { class: 'card signup authcard' }), G = again ? { set() { } } : gateShell(card, 'signup'); if (!again) m.append(G.node);
    const { bi, t2, nt } = Family;
    const PLACES = () => ['Learner', 'Account', 'Stage', 'Permissions', 'Subjects'];
    // the account is the learner's, whoever fills it in. young: under 16, a parent stands behind it; alone: such a child fills it in, and the parent's yes comes with the code (CHILD-SIGNUP-01)
    const young = () => !F.birthYear || SignupCore.under16(Number(F.birthYear), F.turned16), alone = () => F.who === 'self' && young(), kid = () => SignupCore.given(F.child || ' ');
    const dots = () => gateTab(`Step ${F.step} of 5`, PLACES()[F.step - 1]), go1 = (id, on, text = 'Next') => el('button', { class: 'btn primary', type: 'button', id, onclick: on }, text, el('span', { class: 'arr' }, ' →'));
    const next = () => { e.textContent = ''; F.step = F.back || F.step + 1; F.back = 0; draw(); }, back = () => { const pw = document.getElementById('suPw'); typed(F); if (pw) F.password = pw.value; e.textContent = ''; F.step--; draw(); };   // what was typed waits for the way forward (BACK-KEEP-01). F.back: the step from which the family was sent to the first one, only to confirm the address again
    let at = null, mine = 0;   // the step on the screen; the run of the quiz that this view has begun or taken over
    const open = lv => Core.subjectKeys(lv).filter(k => !Core.stageLocked(k));
    // the results that go with an account of this stage: of the stage before, or of this one (chosen after its own quiz); of both, the last quiz taken. F.quizAt: the stages asked, the last one at the end (PLACE-STAGE-02)
    const quizOf = n => ({ v: 2, quiz_stage: n, at: new Date().toISOString(), results: F.quiz[n] }), quizFor = lv => { const n = (F.quizAt || []).filter(x => x === lv - 1 || x === lv).pop(); return n ? { chose_stage: lv, ...quizOf(n) } : null; };
    // placement quiz after choosing a stage (2–9): questions from the previous stage's units, marked in the browser. What it may ask and how it counts: quizPick and quizResult in shared/study-core.js.
    // shortcut: uses each unit's practice questions (their answers are already public), not the Unit Test papers – those keys stay on the server, and there is no account yet to mark them for
    function placement() {
      const P = F.pl, lv = P.from, pv = lv - 1;
      // the questions of earlier quizzes on this device: a quiz taken again, or by a brother or sister, asks others (PLACE-AGAIN-01)
      const OLD = 'camday.quizold', olds = () => { try { return UI.quizOld || JSON.parse(localStorage.getItem(OLD)) || {}; } catch (x) { return {}; } }, oldOf = k => [].concat(olds()[k] || []);
      const keepOld = (k, id) => { const o = Object.assign({}, olds(), { [k]: oldOf(k).filter(x => x !== id).concat(id).slice(-800) }); try { localStorage.setItem(OLD, JSON.stringify(o)); } catch (x) { UI.quizOld = o; } };   // the browser keeps nothing: at least as long as the page is open (PLACE-OLD-01)
      const said = r => r != null && (typeof r === 'object' ? Object.values(r).some(said) : String(r).trim() !== '');
      const visit = k => window.CamTap && CamTap.visit(k);   // the cards of Stages 1–2 speak with the voice of the Stage that is asked
      // results stay with the stage that was asked: another stage chosen later does not take them over (PLACE-STAGE-01)
      const D = (F.quiz = F.quiz || {})[pv] = F.quiz[pv] || {}, any = Object.keys(D).length > 0, left = open(pv).filter(k => !D[k]), says = r => ReportCore.quizSays(r).kind, kinds = new Set(Object.values(D).map(says)), differ = kinds.size > 1, split = differ && kinds.has('back');   // split: the subjects point to different stages
      const done = g => { visit(0); if (again) { if (any && (Core.S.states || {}).placement) keepQuiz(quizOf(pv)); return go('home'); }
        F.pl = null; if (g !== F.stage) { F.stage = g; F.own = true; F.plan = null; F.pick = null; } next(); };
      // the quiz runs in its own box over the page (X closes it at any time); the card behind keeps the subject list
      const inBox = P.phase !== 'offer';
      // on to the plan; subjects whose advice differs are shown side by side first, and both stages can be chosen there (PLACE-BOTH-01)
      const onward = () => { if (differ && !again) { P.phase = 'offer'; draw(); } else done(lv); }, onwardName = again ? 'Back to the dashboard' : differ ? 'Compare my results' : `Choose my Stage ${lv} plan`;
      const quit = () => { P.run++; if (again) return done(lv); visit(0); P.phase = 'offer'; P.qs = null; draw(); };
      if (again && P.phase === 'offer') return start(again);   // the box opens at once
      // Back and Forward of the browser, or a reload: questions that were on their way to the view before are asked for again, and a quiz goes on with the voice of its Stage (PLACE-LOAD-01)
      if (P.phase === 'load' && mine !== P.run) return start(P.k);
      if (P.phase === 'test' && mine !== P.run) { mine = P.run; visit(P.k); }
      let T = card, closeQuiz = quit, rest;
      if (inBox) {
        const total = P.qs ? P.qs.length : 0, prog = P.phase === 'test' ? Math.round(P.i / total * 100) : P.phase === 'load' ? 0 : 100;
        // answers that have no result yet: it asks first, and the way back into the quiz has the focus
        closeQuiz = () => { if (/^(test|few|read)$/.test(P.phase) && Object.values(P.ans).some(said)) modal('Leave the quiz?', 'Your answers so far will not be kept. You can take this quiz again later, or skip it.', [{ t: 'Keep going', cls: 'primary' }, { t: 'Leave the quiz', cls: 'ghost', on: quit }]); else quit(); };
        const close = el('button', { class: 'plbox-x', type: 'button', id: 'plClose', 'aria-label': 'Close the quiz', title: 'Close the quiz', onclick: closeQuiz }, AtomicIcons.ic('x', { plain: true, size: 18 }));
        T = el('div', { class: 'plbox-body' });
        const box = el('div', { class: 'plbox', role: 'dialog', tabindex: '-1', 'aria-modal': 'true', 'aria-label': `${SUBJ_NAME(P.k)} quiz` },
          el('div', { class: 'plbox-in' },
            el('div', { class: 'plbox-top' }, el('span', { class: 'plbox-ic', 'aria-hidden': 'true' }, SUBJ_ICON(P.k)), el('b', {}, `${SUBJ_NAME(P.k)} · Stage ${pv} quiz`),
              P.phase === 'test' ? el('span', { class: 'plbox-n' }, `${P.i + 1} / ${total}`) : P.phase === 'read' && P.say[P.j] ? el('span', { class: 'plbox-n' }, `${P.j + 1} / ${P.say.length}`) : null, close),
            el('div', { class: 'plbox-bar', 'aria-hidden': 'true' }, el('i', { style: `width:${prog}%` })), T));
        box.addEventListener('keydown', ev => { if (ev.key === 'Escape') closeQuiz(); else tabRing(box, ev); });
        // the second tap of a double tap finds nothing under it: it chose an answer of the next question, or passed it unseen (PLACE-TAP-01)
        rest = () => { box.classList.add('fresh'); requestAnimationFrame(() => setTimeout(() => box.classList.remove('fresh'), 400)); };
        m.append(box); rest(); setTimeout(() => { const f = T.querySelector('.pl-q input,.pl-q textarea') || T.querySelector('h1'); if (f.tagName === 'H1') f.tabIndex = -1; f.focus({ preventScroll: true }); }, 0);
      }
      if (P.phase === 'offer' || inBox) {
        card.append(dots(), el('h1', {}, any ? 'Your quiz results' : `Check your Stage ${pv} first?`),
          el('p', { class: 'muted' }, any ? 'Tap a subject to see its result, or take another quiz.' : `A short quiz for each subject, about ${pv < 3 ? '10–15' : '20–30'} minutes each. It shows which Stage ${pv} units you know well. Take one, two or all three, or skip them.${pv < 3 ? '' : ' Have paper and a pencil ready for Mathematics.'}`),
          el('div', { class: 'su-plans pl-subj', role: 'group', 'aria-label': 'Quiz subject' }, ...open(pv).map(k => el('button', { type: 'button', class: 'su-plan subj' + (D[k] ? ' on' : ''), 'data-pl': k, onclick: () => { if (D[k]) { P.k = k; P.res = D[k]; P.phase = 'result'; draw(); } else start(k); } },
            worldPic(k), el('b', {}, SHORT_NAME(k)), D[k] ? el('small', { class: 'su-pp' + (says(D[k]) === 'back' ? ' pl-lowp' : '') }, `${D[k].pct}%`) : el('small', {}, 'Start the quiz')))),
          any ? el('ul', { class: 'pl-sum', id: 'plSum' }, ...open(pv).filter(k => D[k]).map(k => el('li', { class: says(D[k]) === 'back' ? 'low' : '' }, el('b', {}, `${SHORT_NAME(k)}: ${D[k].pct}%`), el('span', {}, ...advice(D[k], true))))) : '',
          split ? el('p', { class: 'banner info', id: 'plSplit' }, el('b', {}, 'Your subjects point to different stages. '), `A learner studies one stage in every subject. Stage ${lv} goes on with the school year, and the Stage ${pv} units can be revised beside it. Stage ${pv} gives the weaker subject a firm base and repeats what is already secure elsewhere. The choice is yours.`) : '',
          any ? el('p', {}, el('button', { class: 'btn small ghost', type: 'button', id: 'plRedo2', onclick: () => { P.phase = 'confirm'; draw(); } }, `Study Stage ${pv} again`)) : '', e,
          gateBar(() => { F.pl = null; draw(); }, go1('plSkip', () => done(lv), any ? `Continue to Stage ${lv}` : `Skip – go to Stage ${lv}`)));
      }
      if (P.phase === 'load') {
        T.append(el('h1', {}, `${SUBJ_NAME(P.k)} quiz`), ...(!P.err ? [el('p', { class: 'muted', role: 'status' }, 'Getting your questions ready…')] : [el('p', { class: 'banner adv', role: 'alert' }, 'The quiz could not load. Check your connection and try again, or skip it.'),
          el('div', { class: 'btnrow between' }, el('button', { class: 'btn ghost', type: 'button', onclick: closeQuiz }, '← Back'), el('button', { class: 'btn primary', type: 'button', id: 'plTry', onclick: () => start(P.k) }, 'Try again'))]));
      } else if (P.phase === 'test') {
        const i = P.i, { q, n, t } = P.qs[i], L = q.listen, host = el('div', { class: 'qcard pl-q', 'data-qid': q.id }), kid = q.tap && window.CamTap, onAns = r => { P.ans[q.id] = r; }; keepOld(P.k, q.id);
        const heard = v => { if (P.heard[q.id] !== true) P.heard[q.id] = v; };   // 'wait': asked for and nothing heard yet; false: it did not come; true: heard once. Not there: nobody has asked for it
        T.append(el('h1', { class: 'pl-qn' }, `Question ${i + 1} of ${P.qs.length}`),
          el('p', { class: 'muted pl-un' }, `Unit ${n}: `, en('span', {}, t)), el('p', { class: 'qp' }, kid && CamTap.ask(q) || SC.quizAsk(q)), host);
        if (L) host.append(QE.listenDeck({ key: L.audio, title: L.title, set: L.set && en('span', {}, L.set), pics: L.pics,
          play: rate => { heard('wait'); return Primary.play(L.audio, rate > 0.9 ? 1 : 0.8).then(ok => { if (ok != null) heard(ok); return ok; }); } }));
        const tap = kid && CamTap.testCard(q, P.ans[q.id], onAns, heard); if (tap) { T.classList.add('kidq'); host.append(tap); } else QE.renderBody(q, host, { seed: 'pl' + i, resp: P.ans[q.id], onChange: onAns, marks: true });
        // what did not come (a recording that never started or was still on its way, a picture on its way) is no answer of the learner
        const half = () => { const r = P.ans[q.id]; try { return said(r) ? QE.unfinished(q, r) : ''; } catch (x) { return ''; } };   // a number without its unit, two pairs of six: said once, then it may stay open (PLACE-HALF-01)
        const go = f => () => { P.told = null; P.lost[q.id] = P.heard[q.id] === false || P.heard[q.id] === 'wait' || !!T.querySelector('.vfig:empty'); visit(P.k); f(); draw(); }, last = i === P.qs.length - 1, aloud = (P.say || []).length > 0;
        T.append(el('div', { class: 'btnrow between' },
          el('button', { class: 'btn ghost', type: 'button', id: 'plBack', onclick: i ? go(() => P.i--) : closeQuiz }, '← Back'),
          el('button', { class: 'btn primary', type: 'button', id: 'plNext', onclick: async ev => { const w = half(), now = q.id + JSON.stringify(P.ans[q.id]);
            if (w && P.told !== now) { P.told = now; const old = T.querySelector('#plHalf'); if (old) old.remove(); host.after(el('p', { class: 'banner adv', id: 'plHalf', role: 'alert' }, el('b', {}, w), ' ', el('span', {}, 'Or tap the button again to leave this question open.'))); rest(); return; }
            if (tap && P.heard[q.id] === 'wait') { ev.currentTarget.disabled = true; await tap.word(); if (!host.isConnected) return; }   // faster than the guide: the word is said first, then the answer counts (PLACE-WORD-01)
            go(() => { if (!last) P.i++; else if (aloud) { P.phase = 'read'; P.j = 0; } else mark(); })(); } }, last ? (aloud ? 'Go on to reading aloud' : 'See my results') : 'Next question', el('span', { class: 'arr' }, ' →'))));
      } else if (P.phase === 'read' && P.say[P.j]) {
        // an English quiz ends with three sentences to read aloud. They are not part of the score: a browser may mishear a child, and not everybody has a microphone (READ-CHECK-01)
        const x = P.say[P.j], last = P.j === P.say.length - 1, host = el('div', { class: 'qcard pl-q ra' }), nextB = el('b', {}), label = () => { const done = !!P.said[x.id]; nextB.textContent = !done ? 'Skip' : !last ? 'Next sentence' : P.only ? 'See how you read' : 'See my results'; onB.classList.toggle('primary', done); onB.classList.toggle('ghost', !done); }; keepOld(P.k, x.id);
        T.append(el('h1', { class: 'pl-qn' }, `Read aloud: sentence ${P.j + 1} of ${P.say.length}`), host);
        const R = CamSay.reading(host, x, P.said[x.id], got => { P.said[x.id] = got; label(); });
        const go = f => () => { R.stop(); visit(P.k); f(); draw(); }, first = P.j === 0;
        const onB = el('button', { class: 'btn', type: 'button', id: 'plNext', onclick: go(() => { if (!last && CamSay.canHear()) P.j++; else if (P.only) P.j = P.say.length; else mark(); }) }, nextB, el('span', { class: 'arr' }, ' →')); label();
        T.append(el('div', { class: 'btnrow between ra-row' }, el('button', { class: 'btn ghost', type: 'button', id: 'plBack', onclick: !first ? go(() => P.j--) : P.only ? closeQuiz : go(() => { P.phase = 'test'; }) }, '← Back'), onB));
      } else if (P.phase === 'read') {   // only the reading was asked for (the trial site)
        T.append(el('h1', { id: 'plRead1' }, 'Reading aloud'), aloudRows() || el('p', {}, 'No sentence was read.'), el('div', { class: 'btnrow between' }, el('button', { class: 'btn ghost', type: 'button', onclick: quit }, 'Close'), el('button', { class: 'btn primary', type: 'button', id: 'plAgain', onclick: () => start(P.k) }, 'Read other sentences')));
      } else if (P.phase === 'few') {
        const R = P.res, open1 = P.qs.findIndex(x => x.s === 'blank'), n = P.qs.length + P.gone.length, said = n - R.blank - R.lost;
        T.append(el('h1', { id: 'plFew' }, `${SUBJ_NAME(P.k)}: no result yet`), el('p', {}, said * 2 < n ? `You answered ${said} of ${n} questions. Half of them are needed for a result.` : `Only ${R.units.length} of ${R.units.length + R.unsure.length} units could be checked. Half of them are needed for a result.`), ...plNotes(R), D[P.k] ? el('p', { id: 'plKept' }, `Your earlier result still counts: ${D[P.k].pct}%.`) : '',
          el('div', { class: 'btnrow between' }, el('button', { class: 'btn ghost', type: 'button', id: 'plGo', onclick: onward }, onwardName),
            open1 >= 0 ? el('button', { class: 'btn primary', type: 'button', id: 'plOn', onclick: () => { P.i = open1; P.phase = 'test'; draw(); } }, 'Go on with the open questions') : el('button', { class: 'btn primary', type: 'button', id: 'plAgain', onclick: () => start(P.k) }, 'Take the quiz again')));
      } else if (P.phase === 'result') {
        const R = P.res, back = says(R) === 'back';
        const row = (u, ...name) => el('div', { class: 'pl-row' + (u.off ? ' off' : u.pct < 60 ? ' low' : ''), role: 'listitem' }, el('span', { class: 'pl-u' }, ...name), el('span', { class: 'pl-bar', 'aria-hidden': 'true' }, u.off ? null : el('i', { style: `width:${Math.max(u.pct, 2)}%` })),
          el('b', {}, u.off ? 'not checked' : `${u.right}/${u.total}`), u.off ? null : el('span', { class: 'sr-only' }, u.pct < 60 ? ' – not secure yet' : ' – secure'));
        const chart = el('div', {}, R.skills.length ? el('div', { class: 'pl-chart', id: 'plSkills', role: 'list', 'aria-label': 'Your results by skill' }, ...R.skills.map(x => row(x, { L: 'Listening', R: 'Reading', G: 'Grammar and words' }[x.k]))) : null,
          el('div', { class: 'pl-chart', role: 'list', 'aria-label': `Your Stage ${pv} results by unit` }, ...R.units.map(u => row(u, `Unit ${u.n}: `, en('span', {}, u.t)))));
        T.append(el('h1', { id: 'plScore' }, `${SUBJ_NAME(P.k)}: you scored ${R.pct}%`), chart,
          el('p', { class: 'pl-key muted' }, el('span', { class: 'pl-dot' }), 'Green: secure · ', el('span', { class: 'pl-dot low' }), `Orange: below 60%, not secure yet`), ...plNotes(R), P.sayOf === P.k && aloudRows(true) || '',
          el('div', { class: 'banner ' + (back ? 'adv' : 'info'), id: 'plAdvice' }, ...advice(R)),
          el('div', { class: 'btnrow' }, left.length && !again ? el('button', { class: 'btn', type: 'button', id: 'plMore', onclick: () => { P.phase = 'offer'; draw(); } }, 'Take another quiz') : '', el('button', { class: 'btn ghost', type: 'button', id: 'plAgain', onclick: () => start(P.k) }, 'Take this quiz again')),
          el('div', { class: 'btnrow between' },
            again || differ ? '' : el('button', { class: 'btn ' + (back ? 'primary' : 'ghost'), type: 'button', id: 'plRedo', onclick: () => { P.phase = 'confirm'; draw(); } }, `Study Stage ${pv} again`),
            el('button', { class: 'btn ' + (back && !again && !differ ? 'ghost' : 'primary'), type: 'button', id: 'plGo', onclick: onward }, onwardName, el('span', { class: 'arr' }, ' →'))));
      } else if (P.phase === 'confirm') {
        T.append(el('h1', {}, `Sign up for Stage ${pv}?`), el('p', {}, `Are you sure you want to study Stage ${pv} instead of Stage ${lv}? All your subjects will be Stage ${pv}. When you finish it, you can move on to Stage ${lv}.`),
          el('div', { class: 'btnrow between' }, el('button', { class: 'btn ghost', type: 'button', id: 'plNo', onclick: () => done(lv) }, `No, keep Stage ${lv}`),
            el('button', { class: 'btn primary', type: 'button', id: 'plYes', onclick: () => done(pv) }, `Yes, Stage ${pv}`)));
      }
      // what a result says about the next stage (quizSays in shared/report-core.js): the bold words first
      function advice(R, list) {
        const { kind, weak, low, off } = ReportCore.quizSays(R), units = weak.map(u => 'Unit ' + u.n).join(', '), more = low.map(x => ' ' + { L: 'Practise listening a little more.', R: 'Practise reading a little more.', G: 'Practise grammar and words a little more.' }[x.k]), back = again ? '' : ` You can also choose to study Stage ${pv} again.`;
        return kind === 'back' ? [el('b', {}, `We suggest studying Stage ${pv} again first. `), `${R.pct < 50 ? 'Your score is below 50%' : 'Your right answers are mostly easy questions'}, so Stage ${lv} may feel hard. Stage ${pv} will build what you need.`, list && weak.length < R.units.length ? ` Not secure yet: ${units}.` : '']
          : kind === 'part' ? [el('b', {}, off.map(x => ({ L: 'Listening was not checked. ', R: 'Reading was not checked. ', G: 'Grammar and words were not checked. ' })[x.k]).join('')), `This result does not say yet whether you are ready for Stage ${lv}. Take the quiz again, now or later from your dashboard.`, weak.length ? ` Not secure yet: ${units}.` : '']
            : kind === 'gaps' ? [el('b', {}, `Stage ${lv} is possible, but most Stage ${pv} units are not secure yet. `), `Practise these first: ${units}.${back}`]
              : kind === 'more' ? [el('b', {}, `You can start Stage ${lv}. `), weak.length ? `Practise these Stage ${pv} units a little more: ${units}.${back}` : '', ...more]
                : kind === 'rest' ? [el('b', {}, `You can start Stage ${lv}. `), 'Every unit that was checked is secure. Take this quiz again to check the others.']
                  : [el('b', {}, `Well done – you are ready for Stage ${lv}! `), `Every Stage ${pv} unit is secure.`];
      }
      // what stands under a result: questions left open, questions that did not work, units with too few questions
      function plNotes(R) {
        return [R.blank && R.enough ? (R.blank === 1 ? '1 question was left open. It counts as not known yet.' : `${R.blank} questions were left open. They count as not known yet.`) : null,
          R.lost ? (R.lost === 1 ? '1 question could not be shown or played. It does not count.' : `${R.lost} questions could not be shown or played. They do not count.`) : null,
          R.enough && R.unsure.length ? `Not checked this time: ${R.unsure.map(u => 'Unit ' + u.n).join(', ')}.` : null].filter(Boolean).map(x => el('p', { class: 'muted plnote' }, x));
      }
      // the sentences that were read, each word with its tick or its cross
      function aloudRows(head) {
        const rows = P.say.filter(x => P.said[x.id]).map(x => ({ text: x.text, ...P.said[x.id] })), sum = k => rows.reduce((a, r) => a + r[k], 0); if (!rows.length) return null;
        return el('section', { id: 'plRead' }, head ? el('h2', {}, 'Reading aloud') : '', el('p', {}, el('b', {}, `${sum('ok')} of ${sum('all')} words right`), '. ', head ? 'This part does not change your score.' : ''), CamSay.report(rows));
      }
      async function start(k) {
        P.k = k; P.phase = 'load'; P.err = false; const run = mine = P.run = (P.run || 0) + 1; visit(k); draw();
        // twelve seconds without anything from the host: the quiz goes without its recordings, or the box says that it could not load (PLACE-LOAD-01)
        const stop = new AbortController(), wait = () => setTimeout(() => stop.abort(), 12000); let late = wait(); const came = x => { clearTimeout(late); late = wait(); return x; };
        const get = (f, o) => fetch(f, { signal: stop.signal, ...o }).then(came), file = async n => { const r = await get(`content/${n}.json`); if (!r.ok) throw new Error('content');
          // on a slow line all answers begin at once and their data take long: every piece of them starts the twelve seconds again (PLACE-LOAD-02)
          const data = r.body.getReader(), text = new TextDecoder(); let s = ''; for (;;) { const { done, value } = came(await data.read()); if (done) return JSON.parse(s + text.decode()); s += text.decode(value, { stream: true }); } };
        try {
          const units = (await file('stage' + k)).units.filter(u => u.ready), mix = l => QE.shuffle(l, String(Math.random())), packs = await Promise.all(units.map(u => file(u.id)));
          const there = q => !q.listen || get(q.listen.audio, { method: 'HEAD' }).then(r => r.ok, () => false);   // a recording that is gone: the next question of its kind is asked instead
          const rows = (await SC.quizDraw(packs, k > 20, mix, there, oldOf(k))).map(r => Object.assign(r, { n: units[r.u].n, t: units[r.u].t }));
          if (run !== P.run) return;   // closed while it loaded
          P.qs = rows.filter(r => r.q); P.gone = rows.filter(r => !r.q).map(r => Object.assign(r, { s: 'lost' })); if (!P.qs.length) throw new Error('empty');
          P.say = k > 20 && (window.ATOMIC_CONFIG || {}).env !== 'production' ? SC.quizRead(packs, mix, oldOf(k)) : []; if (P.say.length) P.sayOf = k;   // the owner tries the reading aloud on the trial site first (31 Dec 2026): with his word this condition goes
          Object.assign(P, { ans: {}, heard: {}, lost: {}, said: {}, i: 0, j: 0, phase: P.only ? 'read' : 'test' });
        } catch (x) { if (run !== P.run) return; P.err = true; } finally { clearTimeout(late); }
        draw();
      }
      function mark() {
        const state = q => { const r = P.ans[q.id]; if (P.lost[q.id]) return 'lost'; if (!said(r)) return 'blank'; try { return QE.unfinished(q, r) ? 'blank' : QE.grade(q, QE.whole(q, r)).ok ? 'right' : 'wrong'; } catch (x) { console.error(x); return 'lost'; } };
        P.qs.forEach(x => { x.s = state(x.q); }); const R = P.res = SC.quizResult(P.qs.concat(P.gone)); P.phase = R.enough ? 'result' : 'few'; if (R.enough) { D[P.k] = R; F.quizAt = (F.quizAt || []).filter(x => x !== pv).concat(pv); }
        if (window.Sfx) Sfx.play('da-nop', { keep: true });
      }
    }
    function draw() {
      card.innerHTML = ''; card.classList.remove('su-form4'); m.querySelectorAll('.plbox').forEach(b => b.remove()); G.set({ at: F.step, lv: F.stage, stage: F.stage, names: PLACES(), who: [0] });
      if (F.step === 3 && F.pl) placement();
      else if (F.step === 1) {
        const parent = F.who === 'parent', now = new Date().getFullYear();
        const who = (v, id, ic, name, what, short) => el('button', { type: 'button', class: 'whocard w-' + v + (F.who === v ? ' on' : ''), id, 'aria-pressed': String(F.who === v), onclick: () => { if (F.who !== v) Object.assign(F, { who: v, asking: false, agree: null, kids: null, back: 0 }); draw(); } }, el('span', { class: 'whopic', 'aria-hidden': 'true' }, artIcon(ic, 56)),
          F.who ? el('b', {}, short) : el('span', {}, el('b', {}, name), el('small', {}, what)));   // once one is chosen the two become a small switch over the fields
        card.append(dots(), el('h1', {}, 'Create a learner’s account'), F.who ? '' : el('p', { class: 'muted' }, 'Who is filling this in?'), el('div', { class: 'whogrid' + (F.who ? ' mini' : ''), role: 'group', 'aria-label': 'Who is filling this in?' },
          who('self', 'whoSelf', 'backpack', 'I am the learner', 'Under 16: have a parent’s email ready', 'I am the learner'), who('parent', 'whoParent', 'family', 'I am a parent or guardian', 'For my child', 'I am a parent')));
        if (!F.who) card.append(el('p', { class: 'authswap' }, 'Already have an account? ', el('a', { href: '#signin', class: 'btn small ghost' }, 'Log in')));
        else {
          const child = el('input', { type: 'text', id: 'suChild', maxlength: 80, value: F.child || '', autocomplete: parent ? 'off' : 'name' }), school = el('input', { type: 'text', id: 'suSchool', maxlength: 120, value: F.school || '', autocomplete: 'organization' });
          const by = el('select', { id: 'suYear' }, el('option', { value: '' }, 'Choose…'), ...SignupCore.years().map(y => el('option', { value: y }, t2(`${y} (${now - y} tuổi)`, `${y} (age ${now - y})`)))), gr = el('select', { id: 'suGrade' });
          // only the year is asked; in the year of the 16th birthday one more question settles who decides
          const s16 = el('select', { id: 'su16' }, el('option', { value: '' }, t2('Chọn…', 'Choose…')), el('option', { value: 'no' }, t2('Chưa', 'Not yet')), el('option', { value: 'yes' }, t2('Rồi, đã đủ 16', 'Yes, already 16'))), box16 = el('div', {}, field(t2('Đã qua sinh nhật 16 tuổi chưa?', 'Has the 16th birthday passed?'), s16));
          by.value = F.birthYear || ''; s16.value = F.turned16 === true ? 'yes' : F.turned16 === false ? 'no' : '';
          // the school years that fit the age, the usual one chosen; another year of birth chooses again (AGE-STAGE-01)
          const fit = () => { const y = Number(by.value), a = y && Math.max(4, SignupCore.atSchool(y)), L = y ? SCHOOL_YEARS.filter(([, , at]) => !at || Math.abs(at - a) <= 1) : [], was = y === Number(F.birthYear) && L.some(([n]) => n === F.grade) ? F.grade : (L.find(([, , at]) => at === a) || [''])[0];
            gr.replaceChildren(el('option', { value: '' }, y ? 'Choose…' : 'Year of birth first'), ...L.map(([n]) => el('option', { value: n }, n))); gr.disabled = !y; gr.value = was; box16.hidden = y !== now - 16; };
          by.onchange = fit; fit();
          card.append(el('div', { class: 'form gtwo' }, field('Learner’s full name', child, 'for the certificate'), field('Year of birth', by), field('School year', gr), box16, field('School', school, 'optional'), e),
            gateBar(null, go1('suNext2', () => {
              const name = child.value.trim().replace(/\s+/g, ' '), y = Number(by.value);
              e.textContent = '';
              if (name.length < 2) { wrong(child, 'Please enter the learner’s full name.'); return; }
              if (!y) { wrong(by, t2('Hãy chọn năm sinh.', 'Please choose the year of birth.')); return; }
              if (!box16.hidden && !s16.value) { wrong(s16, t2('Hãy cho biết đã đủ 16 tuổi chưa.', 'Please say whether the 16th birthday has passed.')); return; }
              const turned = box16.hidden ? null : s16.value === 'yes';
              if (parent && !SignupCore.under16(y, turned)) { wrong(box16.hidden ? by : s16, Family.say({ code: 'self_first' })); return; }
              if (!gr.value) { wrong(gr, 'Please choose the school year.'); return; }
              if (F.child && F.child !== name && Number(F.birthYear) !== y) Object.assign(F, { quiz: null, quizAt: null, own: false, agree: null });   // the sign-up goes on for another child: the results, the stage and the permissions of the first one stay behind; a corrected name keeps them (PLACE-CHILD-02)
              Object.assign(F, { child: name, birthYear: y, turned16: turned, grade: gr.value, school: school.value.trim() });
              const [low, high] = SignupCore.stages(y), sug = (SCHOOL_YEARS.find(([n]) => n === gr.value) || [0, 0])[1] || SignupCore.usual(y);
              if (F.stage && (F.stage < low - 1 || F.stage > high)) Object.assign(F, { stage: null, own: false });   // the year was corrected
              if (!F.own) F.stage = open(sug).length ? Math.min(high, Math.max(low, sug)) : null; next(); })));   // it follows the year until the family taps a stage itself (PLACE-STAGE-01)
        }
      } else if (F.step === 2 && F.asking) {
        const mine = alone(), use = mine ? 'child' : undefined;
        card.append(dots(), el('h1', {}, mine ? 'Ask your parent for the code' : 'Confirm your email address'), mine ? el('p', { class: 'muted', id: 'suAskP' }, 'The letter tells your parent that you want to learn on Camday. If they agree, they read the code to you.') : '',
          Family.codeBox({ to: F.email, back: () => { F.asking = false; draw(); }, send: () => Backend.signupCode(F.email, mine ? { use, child: F.child, name: F.name } : undefined),
            check: async code => { const r = await Backend.signupCheck(F.email, code, use); F.asking = false;
              if (r.taken && !young()) { draw(); const t = el('p', { class: 'banner adv', id: 'suTaken' }, ...bi('Email này đã có tài khoản Camday. ', 'This address already has a Camday account. '), el('a', { href: '#signin' }, t2('Đăng nhập', 'Log in')), ' · ', el('a', { href: '#forgot' }, t2('Quên mật khẩu', 'Forgotten password'))); card.append(t); t.scrollIntoView({ block: 'nearest' }); return; }
              Object.assign(F, { ticket: r.ticket, ticketFor: F.email, ticketUse: use, kids: r.taken ? r.kids || [] : null, more: false }); if (r.taken) draw(); else next(); } }));
      } else if (F.step === 2 && F.kids && !F.more) {   // the parent's address opens the account of a brother or sister: this child gets a login name (FAMILY-LOGIN-01)
        const L = F.kids, one = L.length < 2;
        card.append(dots(), el('h1', {}, 'This email is in use already'), el('p', { id: 'suTaken' }, L.length ? `${L.join(', ')} already ${one ? 'learns' : 'learn'} with ${F.email}.` : 'A learner uses this email already.'),
          el('p', {}, `${kid()} gets an account of their own: own results, own password and a login name. Camday shows the login name at the end of the sign-up and in the letter to this address.`),
          gateBar(() => { F.kids = null; F.ticket = null; draw(); }, go1('suMore', () => { F.more = true; next(); }, 'Register another child')),
          el('p', { class: 'authalt' }, 'Not another child? ', el('a', { href: '#signin' }, 'Log in'), ' · ', el('a', { href: '#forgot' }, 'Forgotten password')));
      } else if (F.step === 2) {
        const y = young(), mine = alone(), name = el('input', { type: 'text', id: 'suName', autocomplete: mine ? 'off' : 'name', value: F.name || '', maxlength: 80 }), email = el('input', { type: 'email', id: 'suEmail', autocomplete: mine ? 'off' : 'email', value: F.email || '' });
        const pw = el('input', { type: 'password', id: 'suPw', autocomplete: 'new-password', value: F.password || '' }), mum = el('input', { type: 'email', id: 'suParent', autocomplete: 'off', value: F.parentEmail || '' });
        card.append(dots(), el('h1', {}, mine ? 'Your parent’s details' : y ? 'Your details as the parent' : 'Your login'),
          el('p', { class: 'muted' }, mine ? 'Under 16, a parent has to agree. Camday sends them a letter with six digits. Ask them for the digits.' : y ? 'The account is the learner’s. You agree to it, and the letters come to you.' : 'Camday sends a code to your email.'),
          el('div', { class: 'form' }, y ? field(mine ? 'Full name of your mother, father or guardian' : 'Your full name', name) : null, field(mine ? 'Email of your parent' : 'Your email', email, 'for example name@gmail.com'), eyeField(mine || !y ? 'Choose a password' : 'Password for the learner', pw, 'At least 8 characters.'),
            y ? null : field('A parent’s email', mum, 'optional, if you want reports sent'), e),
          gateBar(back, go1('suNext1', () => {
            const n = name.value.trim(), m = email.value.trim(), pe = y ? '' : mum.value.trim(), OK = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            e.textContent = '';
            if (y && n.length < 2) { wrong(name, mine ? 'Please enter the name of your parent.' : 'Please enter your name.'); return; }
            if (!OK.test(m)) { wrong(email, ERR.bad_email); return; }
            if (pw.value.length < 8) { wrong(pw, ERR.weak_password); return; }
            if (pe && !OK.test(pe)) { wrong(mum, 'That parent email does not look right – check it or leave it empty.'); return; }
            if (pe && pe.toLowerCase() === m.toLowerCase()) { wrong(mum, 'The parent email must be different from your own.'); return; }
            Object.assign(F, { name: n, email: m, password: pw.value, parentEmail: pe });
            if (F.ticket && F.ticketFor === m && F.ticketUse === (mine ? 'child' : undefined)) { if (F.kids && !F.more) draw(); else next(); return; }
            Object.assign(F, { ticket: null, kids: null, more: false, asking: true }); draw(); })));
      } else if (F.step === 3) {
        const [low, high] = SignupCore.stages(F.birthYear), last = SignupCore.atSchool(F.birthYear) > 13, sug = Math.min(high, Math.max(low, (SCHOOL_YEARS.find(([y]) => y === F.grade) || [0, 0])[1] || SignupCore.usual(F.birthYear)));
        const grid = el('div', { class: 'su-stages', role: 'radiogroup', 'aria-label': 'Stage' });
        const own = el('p', { class: 'muted', id: 'suOwn', role: 'status' }), note = () => { own.textContent = F.stage && F.stage !== sug ? `You chose Stage ${F.stage}. Stage ${sug} is usual for ${F.grade}.` : ''; }; note();
        const pick = lv => { F.stage = lv; F.own = true; F.plan = null; note(); G.set({ lv, stage: lv }); grid.querySelectorAll('.su-stage').forEach(b => { const on = Number(b.dataset.stage) === lv; b.classList.toggle('on', on); b.setAttribute('aria-checked', String(on)); }); };
        for (let lv = 1; lv <= 9; lv++) {
          const there = open(lv).length > 0, ok = there && (lv >= low && lv <= high || lv === F.stage);   // F.stage: the entry quiz may have led one Stage lower
          grid.append(el('button', { type: 'button', class: 'su-stage' + (F.stage === lv ? ' on' : '') + (ok ? '' : ' off'), role: 'radio', 'aria-checked': String(F.stage === lv), 'data-stage': lv, disabled: !there, 'aria-disabled': ok ? null : 'true', onclick: () => { if (ok) pick(lv); else own.textContent = `Stage ${lv} does not fit the age. For another stage, write to support@camday.academy.`; } },
            worldPic(lv), el('b', {}, `Stage ${lv}`), el('small', {}, there ? ageOf(lv) : 'coming soon'),
            lv === sug ? el('span', { class: 'su-tag' }, 'Suggested') : null));
        }
        card.append(dots(), el('h1', {}, 'Choose your stage'), el('p', { class: 'muted', id: 'suFit' }, last ? 'IGCSE and A Level are not open yet. Stage 9 is the highest stage open now.' : 'One stage at a time. The next one opens when 70% of its practice and Unit Tests are done.'), grid, own, e,
          gateBar(back, go1('suNext3', () => { if (!F.stage) { e.textContent = 'Please choose your stage.'; return; }
            if (F.stage > 1 && open(F.stage - 1).length) { F.pl = { phase: 'offer', from: F.stage }; draw(); } else next(); })));
      } else if (F.step === 4 && alone()) {   // the parent has agreed with the code; now the learner is asked, in the words of the first visit (Family.childGate)
        card.append(dots(), el('h1', {}, 'One question for you'), Family.childPoints(), el('p', { class: 'lex' }, ...bi('Con có muốn học trên Camday không?', 'Do you want to learn on Camday?')), e, gateBar(back, go1('suNext4', () => { F.agree = { child: true }; next(); }, t2('Con đồng ý', 'Yes, I agree'))));
      } else if (F.step === 4) {
        const A = Family.agreeForm({ self: F.who === 'self', was: F.agree || {} }), self = F.who === 'self';   // two screens: what is needed to learn, then the choices
        if (!F.opt) card.append(dots(), nt('h1', {}, ...(self ? bi('Bạn đồng ý với điều gì', 'What you agree to') : bi(`Dữ liệu của ${kid()}`, `${kid()}’s data`))), nt('p', { class: 'muted' }, ...bi('Ba điều này cần có để mở tài khoản.', 'These are needed to open the account.')), A.need, e,
          gateBar(back, go1('suNext4', () => { F.agree = { ...F.agree, ...A.read() }; if (A.missing()) { e.textContent = A.missing(); return; } F.opt = true; e.textContent = ''; draw(); })));
        else card.append(dots(), nt('h1', {}, ...(self ? bi('Phần bạn tự chọn', 'Your choices') : bi(`Phần bạn chọn cho ${kid()}`, `Your choices for ${kid()}`))), nt('p', { class: 'muted' }, ...bi('Không bật vẫn học đủ. Bạn đổi lúc nào cũng được trong Cài đặt.', 'Learning works fully without them. You can change them at any time in Settings.')), A.opts,
          gateBar(() => { F.agree = A.read(); F.opt = false; draw(); }, go1('suNext5', () => { F.agree = A.read(); next(); })));
      } else {
        // the guides of the chosen subjects gather in the picture. One tap chooses a subject, a second one takes it out; on a computer a subject can be dragged into the picture too
        const lv = F.stage, keys = Core.subjectKeys(lv), avail = open(lv);
        if (!Array.isArray(F.pick) || F.pickStage !== lv) { F.pick = []; F.pickStage = lv; }
        const chosen = () => avail.filter(k => F.pick.includes(k)), isAll = () => avail.length > 1 && chosen().length === avail.length;
        const total = el('b', { id: 'suTotal' }), totalNote = el('small', { class: 'muted', id: 'suTotalNote' }), until = el('small', { class: 'muted', id: 'suUntil' }), terms = el('div', {}), sum = el('div', { id: 'suSum' });
        const tile = (id, ...kids) => el('button', { type: 'button', 'data-plan': id, 'aria-pressed': 'false', onclick: () => { F.pick = id === 'bundle' ? (isAll() ? [] : avail.slice()) : F.pick.includes(id) ? F.pick.filter(x => x !== id) : F.pick.concat(id); refresh(); }, class: 'su-plan ' + (id === 'bundle' ? 'bundle' : 'subj'),
          disabled: id !== 'bundle' && !avail.includes(id), draggable: 'true', ondragstart: ev => ev.dataTransfer.setData('text/plain', String(id)) }, ...kids, el('span', { class: 'su-tick', 'aria-hidden': 'true' }, '✓'));
        const opts = el('div', { class: 'su-plans', role: 'group', 'aria-label': 'Subjects' }, ...keys.map(k => tile(k, worldPic(k), el('b', {}, SHORT_NAME(k)), el('small', { 'data-price': '1' }))),
          avail.length > 1 ? tile('bundle', el('b', {}, `All ${avail.length} subjects`), el('small', {}, 'cheaper together'), el('b', { class: 'su-pp', 'data-price': avail.length })) : null);
        const drop = G.node.querySelector('.gart'); drop.ondragover = ev => ev.preventDefault(); drop.ondrop = ev => { ev.preventDefault(); const b = opts.querySelector(`[data-plan="${ev.dataTransfer.getData('text/plain')}"]`); if (b && !b.classList.contains('on')) b.click(); };
        const refresh = () => { const ch = chosen(), n = ch.length; if (n) e.textContent = '';
          opts.querySelectorAll('.su-plan').forEach(b => { const on = b.dataset.plan === 'bundle' ? isAll() : F.pick.includes(Number(b.dataset.plan)); b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); });
          opts.querySelectorAll('[data-price]').forEach(x => { x.textContent = x.closest('button').disabled ? 'Soon' : planPrice(Number(x.dataset.price), TERM()); });
          terms.replaceChildren(termPicker(n, () => { refresh(); terms.querySelector('.termcard.on').focus(); })); total.textContent = planPrice(n, TERM());
          totalNote.textContent = !n ? 'Choose at least one subject.' : `${n} subject${n > 1 ? 's' : ''}${isAll() && n > 2 ? ' · whole stage' : ''} · ${TERM_NAME[TERM()]}${BANK() ? ' · + VAT' : ''}`;
          until.textContent = n ? `Open until ${planEnd(TERM()).toLocaleDateString(LOC)}, no automatic renewal` : '';
          sum.replaceChildren(n ? el('details', { class: 'gmore', open: F.more, ontoggle: ev => { F.more = ev.currentTarget.open; } }, el('summary', {}, 'What is in the plan?'), planSummary(ch, TERM())) : '');
          G.set({ who: n ? ch.map(k => (k >= 20 ? 2 : k >= 10 ? 1 : 0)) : [0] });
        };
        const later = NOPAY || PAYOS;   // the account first, then the bank transfer for the subjects just chosen (Back leads to the card, where it is open)
        const create = async (b, free) => {   // free: not paid yet. The account is made and the first chosen subject opens at once, Units 1 and 3 with everything in them
          e.textContent = '';
          if (!chosen().length) { e.textContent = 'Please choose at least one subject.'; e.scrollIntoView({ block: 'center' }); return; }
          b.disabled = true; b.classList.add('busy'); setTimeout(() => b.classList.remove('busy'), 20000);
          const first = chosen()[0], courses = free ? [] : chosen(), all = !free && isAll(), amount = `${courses.length > 1 ? `Stage ${lv} · ${courses.length} subjects ` : ''}${planPrice(courses.length, TERM())} · ${TERM_NAME[TERM()]}`;
          try {
            if (!F.password) throw { code: 'code_first' };   // the page was loaded again meanwhile
            const { login } = await Backend.signUp({ who: alone() ? 'child' : F.who, ticket: F.ticket, agree: F.agree, name: young() ? F.name : F.child, email: F.email, password: F.password, child: F.child, more: F.more === true, birthYear: Number(F.birthYear), turned16: F.turned16 === true, grade: F.grade, stage: lv, schoolOther: F.school || null, parentEmail: F.parentEmail || null, country: LANG === 'vi' ? 'VN' : 'XX' });
            const hadGuest = isGuest(); UI.su = null; await Core.boot(C); st = Core.cur();
            let paid = !later && !free; if (paid) { try { await Core.buy(courses, amount, TERM()); } catch (x) { paid = false; } }
            if (paid) { try { await Core.ensureOwnStage(); } catch (x) { } C = Core.C; st = Core.cur(); }
            if (!paid) { try { await Core.ensureOwnStage(true); if (free) await Core.switchStage(first); } catch (x) { } C = Core.C; st = Core.cur(); }
            const pl = quizFor(lv); if (pl && st && st.id) { if (st.learner && st.learner.consent_status === 'pending') Family.quizWaits(st.id, pl); else Core.keep('placement', pl); }   // placement quiz results, shown to staff in Admin › Users
            toast(paid ? `Welcome to Camday! You are enrolled in ${all ? 'the whole of Stage ' + lv : courses.map(SUBJ_NAME).join(' and ') + ' Stage ' + lv}.` : (hadGuest ? 'Account created – your guest progress is saved! ' : 'Account created! ') + `Units ${FREE_TWO} are open, with everything in them.`);
            const tell = () => { if (login) modal(`The login name of ${kid()}`, el('div', {}, el('p', { class: 'loginname', id: 'suLogin', 'data-notr': '1' }, el('b', {}, login)), el('p', {}, 'Log in with this name and the password you have just chosen.'), el('p', { class: 'muted' }, `Write it down. It is also in the letter to ${F.email}.`)), [{ t: 'I have written it down', cls: 'primary' }]); };
            if (later && !free) { UI.vqrKeys = courses; go('plans'); setTimeout(tell, 400); return; }
            confetti(); setTimeout(tell, 400); if (free) { go('stage-' + Core.STAGE); return; } UI.arrived = F.stage; go('home');
          } catch (x) { b.disabled = false; const c = x && x.code; if (['email_taken', 'code_first'].includes(c)) { F.back = c === 'code_first' ? F.step : 0; F.step = 2; F.ticket = null; draw(); } else if (['self_first', 'parent_first', 'bad_birth_year', 'bad_stage', 'bad_nickname'].includes(c)) { F.back = 0; F.step = 1; draw(); } e.textContent = Family.say(x); e.scrollIntoView({ block: 'nearest' }); }
        };
        const b = el('button', { class: 'btn gold', type: 'button', id: 'suBtn', onclick: () => create(b) }, 'Pay now'), bf = el('button', { class: 'btn', type: 'button', id: 'suFree', onclick: () => create(bf, true) }, 'I have not paid yet and want to try more');
        card.classList.add('su-form4'); card.append(dots(), el('h1', {}, `Choose your Stage ${lv} subjects`), el('p', { class: 'muted', id: 'suLead' }, `Try Units ${FREE_TWO} free first, or pay now.`), opts, terms,
          later ? el('p', { class: 'muted', id: 'suBank' }, t2('Bạn thanh toán bằng chuyển khoản, quét mã VietQR ở bước sau.', 'You pay by bank transfer in the next step.')) : CARD ? null : el('p', { class: 'muted' }, 'This is the test server: no money is taken.'), sum, e,
          el('div', { class: 'btnrow between gatebar su-end' }, el('div', { class: 'su-total' }, el('span', {}, totalNote, until), total), el('button', { class: 'btn ghost gback', type: 'button', 'aria-label': 'Back', onclick: back }, '←'),
            b, bf));
        refresh();
      }
      // a new step starts at its top, with the focus on its heading: the last one stood at its price list, the free account out of sight above it (STEP-TOP-01). A change inside a step keeps its place
      const now = [F.step, !!F.asking, F.pl && F.pl.phase === 'offer', !!F.pl, !!F.opt].join(), h = card.querySelector('h1'), same = now === at; at = now;
      if (!same) { h.tabIndex = -1; h.focus({ preventScroll: true }); window.scrollTo(0, 0); return; }
      const f = card.querySelector('input,select') || card.querySelector('.termcard.on,.whocard.on'); if (f) f.focus();
    }
    draw();
  }
  function viewSignin() {
    const m = $main(); const e = errBox(); setTimeout(() => { UI.kicked = false; }, 0); /* the notice shows once */
    const email = el('input', { type: 'text', inputmode: 'email', id: 'siEmail', autocomplete: 'username', autocapitalize: 'none', spellcheck: 'false' }), pw = el('input', { type: 'password', id: 'siPw', autocomplete: 'current-password' });
    const b = el('button', { class: 'btn primary', type: 'button', id: 'siBtn', onclick: async () => { e.textContent = ''; if (!email.value.trim()) return wrong(email, 'Please type your email or login name.'); if (!pw.value) return wrong(pw, 'Please type your password.'); b.disabled = true; b.classList.add('busy');
      try { await Backend.signIn({ email: email.value, password: pw.value }); await Core.boot(C); st = Core.cur(); go('home'); } catch (x) { e.textContent = errText(x); b.disabled = false; b.classList.remove('busy'); } } }, 'Log in');
    pw.addEventListener('keydown', ev => { if (ev.key === 'Enter') b.click(); });
    const G = gateShell(el('section', { class: 'card authcard', id: 'loginCard' }, el('h1', {}, 'Log in'),
      UI.kicked ? el('div', { class: 'banner adv', id: 'deviceKick', role: 'alert' }, el('b', {}, 'Signed in on another device. '), 'Your account was just signed in on another device. Each account can be used on one device at a time. Your saved work is kept – log in again here to carry on, and the other device will be signed out.') : null,
      el('div', { class: 'form' }, field('Email or login name', email), el('div', { class: 'gforgot' }, eyeField('Password', pw), el('a', { href: '#forgot' }, 'Forgotten your password?')), e, b),
      el('p', { class: 'muted authlead', id: 'siSchoolHint' }, 'A student of a school: use the login on your slip, for example ', el('b', {}, 'an.nguyen@school'), '. A second child of a family: use the login name in the welcome letter.'),
      el('p', { class: 'authswap' }, 'New to Camday? ', el('a', { href: '#signup', class: 'btn small ghost' }, 'Sign up free')))); m.append(G.node); G.set({});
  }
  // forgotten password: the address, the six digits sent there, a new password, and straight on to the lessons
  function viewForgot() {
    const m = $main(), F = { }, card = el('section', { class: 'card authcard', id: 'forgotCard' }), G = gateShell(card); m.append(G.node); G.set({});
    const step = (h, lead, ...kids) => { const t = el('h1', { tabindex: '-1' }, h); card.replaceChildren(t, lead ? el('p', { class: 'muted authlead' }, lead) : '', ...kids.filter(Boolean)); t.focus({ preventScroll: true }); window.scrollTo(0, 0); };
    const press = (b, e, f) => async () => { e.textContent = ''; b.disabled = true; b.classList.add('busy'); try { await f(); } catch (x) { e.textContent = Family.say(x); } b.disabled = false; b.classList.remove('busy'); };
    const enter = (inp, b) => inp.addEventListener('keydown', ev => { if (ev.key === 'Enter') b.click(); });
    function address(note) {
      const e = errBox(), inp = el('input', { type: 'text', inputmode: 'email', id: 'fpEmail', autocomplete: 'username', autocapitalize: 'none', spellcheck: 'false', value: F.email || '' }), b = el('button', { class: 'btn primary', type: 'button', id: 'fpSend' }, 'Send me a code');
      b.onclick = () => { const v = inp.value.trim().toLowerCase(); if (!/^([^\s@]+@[^\s@]+\.[^\s@]{2,}|[a-z0-9.]{3,24})$/.test(v)) { wrong(inp, /^[a-z0-9._-]+@[a-z0-9]{3,20}$/i.test(v) ? 'This is a school login. Ask your teacher for a new password.' : ERR.bad_email); return; } F.email = v; F.login = null; digits(); }; enter(inp, b);
      step('Forgotten your password?', 'Type the email address or the login name of your account. We send six digits by email, and you choose a new password.', note, el('div', { class: 'form' }, field('Email or login name', inp), e, b),
        el('p', { class: 'muted authlead' }, 'A student of a school: ask your teacher for a new password.'), el('p', { class: 'authalt' }, el('a', { href: '#signin' }, 'Back to log in')));
    }
    function digits() {
      step('Type the code', null, Family.codeBox({ to: F.email.includes('@') ? F.email : Family.t2('email của cha mẹ', 'the parent’s email'), back: () => address(), send: () => Backend.resetCode(F.email),
        check: async code => { const r = await Backend.signupCheck(F.email, code, 'reset'); if (!r.taken) return address(el('p', { class: 'banner adv', id: 'fpNone' }, 'There is no Camday account with this address. ', el('a', { href: '#signup' }, 'Sign up free'))); F.ticket = r.ticket; if (r.logins) which(r.logins); else fresh(); } }),
        el('p', { class: 'muted authlead' }, 'No letter? Your account may use another address, for example the one of your parent.'));
    }
    function which(L) {   // several children learn with this address
      step('For which child?', 'Choose whose password you want to change.', el('div', { class: 'btncol', id: 'fpWhich' }, ...L.map(x => el('button', { class: 'btn', type: 'button', 'data-login': x.login, onclick: () => { F.login = x.login; fresh(); } }, el('b', { 'data-notr': '1' }, x.name || x.login), x.name ? el('small', { 'data-notr': '1' }, ' ' + x.login) : ''))));
    }
    function fresh() {
      const e = errBox(), inp = el('input', { type: 'password', id: 'fpPw', autocomplete: 'new-password' }), b = el('button', { class: 'btn primary', type: 'button', id: 'fpSave' }, 'Save and log in');
      const save = press(b, e, async () => { if (F.saved !== inp.value) { await Backend.resetSave({ email: F.email, ticket: F.ticket, password: inp.value, login: F.login || undefined }); F.saved = inp.value; } await Backend.signIn({ email: F.login || F.email, password: inp.value }); await Core.boot(C); st = Core.cur(); toast('Your new password is saved.'); go('home'); }); b.onclick = () => (inp.value.length < 8 ? wrong(inp, ERR.weak_password) : save()); enter(inp, b);
      step('Choose a new password', 'Every device that was logged in with the old password is logged out.', el('div', { class: 'form' }, el('input', { type: 'text', autocomplete: 'username', value: F.email, hidden: true }), eyeField('New password', inp, 'At least 8 characters.'), e, b));
      inp.focus({ preventScroll: true });
    }
    address();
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
      if (nick.value.trim().length < 2) { wrong(nick, ERR.bad_nickname); return; }
      save.disabled = true;
      try { await Backend.updateLearner(l.id, { nickname: nick.value.trim(), certificate_name: full.value.trim() || null, grade: gr.value || null, school_id: null, school_other: school.value.trim() || null });
        await Core.refreshAccount(); const nl = Core.S.learners.find(x => x.id === l.id); if (nl) { st.learner = nl; st.alias = nl.nickname; st.name = nl.certificate_name || nl.nickname; } QE.setTxt(msg, 'Saved ✓'); } catch (x) { e.textContent = errText(x); }
      save.disabled = false;
    } }, 'Save changes');
    const lb = el('input', { type: 'checkbox', id: 'setBoard' }); lb.checked = !!l.leaderboard_opt_in;
    // a child's own switch: it works once the parent has allowed the nickname to be seen (Family.choicesCard)
    const board = async on => { try { await Backend.setChoice(l.id, l.consent_status === 'not_required' && !Family.needsParent() ? 'leaderboard' : 'child_board', on); await Core.refreshChoices(); await Core.refreshAccount(); st.learner = Core.S.learners.find(x => x.id === l.id); } catch (x) { lb.checked = !on; toast(Family.say(x)); } };
    lb.disabled = !lb.checked && !Core.may('leaderboard') && !(l.consent_status === 'not_required' && !Family.needsParent() && !l.org_id);
    lb.onchange = () => { if (lb.checked) modal('Show me on the leaderboard?', 'Your nickname and ranking score will be visible to other Camday learners. Nothing else is shown. You can switch this off at any time.', [{ t: 'Keep me hidden', cls: 'ghost' }, { t: 'Show my nickname', cls: 'primary', on: () => board(true) }], () => { lb.checked = !!(Core.S.learners.find(x => x.id === l.id) || {}).leaderboard_opt_in; }); else board(false); };
    pageHero('Settings', `Signed in as ${Core.S.me.user.login}`);
    const cards = [
      el('section', { class: 'card' }, el('h2', {}, 'Profile'), el('div', { class: 'form two' }, field('Nickname', nick, LEADERBOARD ? 'Shown in the app and, if you switch it on, on the leaderboard.' : 'Shown in the app.'), field('Full name for the certificate', full), field('School year', gr), field('Your school', school)), el('div', { class: 'btnrow' }, save, msg), e,
        // a parent stands behind this account: the next child begins with the parent's name and address filled in (FAMILY-LOGIN-01)
        !l.org_id && l.consent_status !== 'not_required' ? el('p', { id: 'moreKids' }, 'Another child in the family gets an account of their own. ', el('button', { class: 'btn small ghost', type: 'button', onclick: async () => { const { profile, user } = Core.S.me; await Core.signOut(); await Core.boot(C); st = null; UI.su = { step: 1, who: 'parent', name: profile.display_name, email: user.mailbox }; go('signup'); } }, 'Register another child')) : null),
      window.Sfx ? (() => { const c = el('input', { type: 'checkbox', id: 'setSfx' }); c.checked = Sfx.enabled(); c.onchange = () => { Sfx.set(c.checked); if (c.checked) Sfx.play('dung', { wait: 0 }); };
        return el('section', { class: 'card' }, el('h2', {}, 'Sound'), el('label', { class: 'switch' }, c, el('span', {}, el('b', {}, 'Sound effects'), el('br'), el('small', { class: 'muted' }, 'Short sounds for right and wrong answers, stars and finished lessons. Listening tracks, videos, words read aloud and your recordings always play.')))); })() : '',
      el('section', { class: 'card' }, el('h2', {}, 'Leaderboards'), el('label', { class: 'switch' }, lb, el('span', {}, el('b', {}, 'Show my nickname on leaderboards'), el('br'), el('small', { class: 'muted' }, 'Off by default: others see you as “Camday learner”. When it is on, only your nickname and score are shown (Progress Check papers).'))), lb.disabled ? el('p', { class: 'muted', 'data-notr': '1' }, ...Family.bi('Cha mẹ cần cho phép ở mục “Quyền dữ liệu của con” trước.', 'A parent has to allow this first, under “Your child’s data choices”.')) : null),
      Family.choicesCard(), await Family.ordersCard(), appCard(),
      el('section', { class: 'card' }, el('h2', {}, 'Your data'), el('p', {}, 'Download a copy of everything we hold about you, or delete your account and all learning records.'),
        el('div', { class: 'btnrow' }, el('button', { class: 'btn small', type: 'button', id: 'exportBtn', onclick: async () => { const d = await Backend.exportData(); const r = await Core.saveFile('atomic-data-export.json', new Blob([JSON.stringify(d, null, 2)], { type: 'application/json' })); msg3.textContent = r === 'saved' ? 'Downloaded.' : 'Could not download.'; } }, '⬇ Download my data (JSON)'),
          el('button', { class: 'btn small ghost', type: 'button', id: 'deleteBtn', onclick: () => deleteAccountFlow() }, 'Delete account…')), el('p', { class: 'muted', id: 'msg3', 'aria-live': 'polite' }))].map((c, i) => foldCard(c, ['🙂', '🔊', '🏆', '🔒', '📄', '📱', '💾'][i]));
    if (calm()) cards.push(...cards.splice(3, 2));   // the choices of the family are long: they have a column of their own
    m.append(el('div', { class: 'setgrid' }, ...cards));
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
    const plan = (id, name, price, sub, pts, cta, hl, ics = []) => el('div', { class: 'card plan' + (hl ? ' cur' : ''), id },
      el('div', { class: 'planhead' }, el('div', {}, el('h3', {}, name), hl ? el('span', { class: 'tag' }, `Best value · save ${OFF12}%`) : null), art(ics[0], 48)),
      el('div', { class: 'price' }, price), sub ? el('small', { class: 'muted' }, sub) : null, cta,
      el('details', { class: 'planmore', open: innerWidth > 900 ? '' : null }, el('summary', {}, 'What is included'), el('ul', { class: 'planpts' }, ...pts.map((p, i) => el('li', {}, art(ics[i + 1], 24) || el('span', { class: 'planart dot' }), bold(p))))));
    const cta = (t, cls, term) => el('a', { class: 'btn ' + cls, href: me ? '#plans' : '#signup', onclick: () => { if (term) UI.term = term; } }, t);
    const per = t => `One subject ${planPrice(1, t)} · two ${planPrice(2, t)} · all three ${planPrice(3, t)}`, more = faq(); more.classList.add('faqs');
    pageHero('Two plans. One payment.', el('span', { id: 'oneTimeNote' }, 'Choose 6 months or 1 year. You pay once for the plan – there is no automatic renewal. When a plan ends the course closes and your progress is kept for when you renew.'), null, 'accountant');
    m.append(el('div', { class: 'plans' },
        plan('planFree', 'Free', BANK() ? '0đ' : '$0', '', [`Units ${FREE_TWO} of your stage, in all three subjects`, 'Everything in these units: films, notes, practice, games and tests', 'Progress Check and Checkpoint papers: Sets A and B (or Papers 1 and 2)', 'Learning streak and progress'], me ? el('a', { class: 'btn', href: '#home' }, 'Keep learning free') : el('a', { class: 'btn', href: '#signup' }, 'Start free'), false, ['gift', 'book', 'play', 'check', 'fire']),
        plan('plan6', '6 months · Basic', planPrice(1, '6m'), per('6m'), ['One, two or all three subjects of your stage', ...IN_PLAN, 'Move on to the next stage at 70 %'], cta('Choose 6 months', '', '6m'), false, ['books', 'books', 'play', 'book', 'pencil', 'testtube', 'check', 'certificate', 'trophy']),
        plan('plan12', '1 year · with Tutor', planPrice(1, '12m'), per('12m'), ['Everything in the 6-month plan, for 12 months', ...IN_YEAR], cta('Choose 1 year', 'gold', '12m'), true, ['robot', 'calendar', 'bulb', 'microphone', 'gift'])),
      el('p', { class: 'muted plannote' }, BANK() ? `Prices before ${Number.isFinite(VQR.vat) ? VQR.vat : 10}% VAT. Pay by bank transfer (VietQR).`
        : 'Prices in US dollars. At checkout Dodo Payments, our reseller, shows the price in your currency and adds VAT/GST where it applies.'), more);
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
    pageHero('How can we help?', null, null, 'instructor');
    m.append(el('div', { class: 'helpgrid' }, faq(), el('section', { class: 'card' }, el('h2', {}, 'Contact us'),
        Core.S.me ? el('div', { class: 'form' }, field('Topic', kind), field('Message', msg), e, el('button', { class: 'btn primary', type: 'button', id: 'helpSend', onclick: async ev => { const b = ev.currentTarget; e.textContent = ok.textContent = ''; if (msg.value.trim().length < 3) return wrong(msg, ERR.message); b.disabled = true;
          try { const r = await Backend.report({ kind: kind.value, message: msg.value.trim() }); msg.value = ''; ok.textContent = 'Thanks – we have your message and will reply by email.'; Family.receipt(r, kind.value); } catch (x) { e.textContent = errText(x); } b.disabled = false; } }, 'Send'), ok)
          : el('p', {}, 'Email ', el('b', {}, ((window.ATOMIC_CONFIG || {}).supportEmail) || 'support@example.com'), ' or ', el('a', { href: '#signin' }, 'sign in'), ' to send a message from here.'),
        el('p', { class: 'muted' }, 'Hotline: ', el('a', { href: 'tel:0333373106' }, '0333 373 106'), ' · ', el('a', { href: '#contact' }, 'All contact details'), ' · ', el('a', { href: '#refund' }, 'Refund and after-sales policy')))));
  }
  function reportQuestion(q) {
    const kind = el('select', {}, ...[['wrong_answer', 'The marked answer looks wrong'], ['unclear', 'The question is unclear'], ['typo', 'Spelling or typing mistake'], ['video', 'Problem with the video'], ['other', 'Something else']].map(([v, t]) => el('option', { value: v }, t)));
    const msg = el('textarea', { rows: 4, placeholder: 'What did you notice?' }); const e = errBox();
    modal('Report a problem with this question', el('div', { class: 'form' }, el('p', { class: 'muted' }, `Question ${q.id}. Our teaching team reads every report.`), field('What kind of problem?', kind), field('Details', msg), e),
      [{ t: 'Cancel', cls: 'ghost' }, { t: 'Send report', cls: 'primary', on: async () => { try { await Backend.report({ learnerId: st && st.id, unit: Core.UNIT, questionId: q.id, kind: kind.value, message: msg.value.trim() }); toast('Thanks – report sent'); } catch (x) { e.textContent = errText(x); return true; } } }]);
  }

  /* ---------- certificate verification (public) ---------- */
  function viewVerify() {
    const m = $main(); const code = el('input', { type: 'text', id: 'vfCode', placeholder: 'AE-S7-2026-XXXXXXXX', 'aria-describedby': 'vfErr' }); const out = el('div', { 'aria-live': 'polite' }), miss = el('small', { class: 'err', id: 'vfErr', role: 'alert' });
    const check = async ev => { ev.preventDefault(); const c = code.value.trim(); out.innerHTML = ''; miss.textContent = c ? '' : 'Enter the code printed on a Camday certificate.'; code.setAttribute('aria-invalid', String(!c)); if (!c) { code.focus(); return; }
      let r; try { r = await Backend.verifyCertificate(c); } catch (e) { miss.textContent = 'Check the internet, then try again.'; return; }
      out.append(r ? el('div', { class: 'banner ok' }, `✓ Genuine: ${r.name_on_certificate} completed the Camday course for Cambridge ${Core.stageLabel(r.stage)} on ${String(r.issued_at).slice(0, 10)}.`) : el('div', { class: 'banner adv' }, 'No certificate has this code.')); };
    m.append(band({ id: 'verifyHead', title: 'Verify a certificate', sub: 'Enter the code printed on a Camday certificate.', who: 'detective', mid: [el('form', { class: 'vform', novalidate: true, onsubmit: check }, field('Certificate code', code), el('button', { class: 'btn primary', type: 'submit', id: 'vfBtn' }, 'Check'), miss, out)] }));
  }

  /* ---------- the family: permissions, codes, contracts and the policy pages (web/family.js, texts in web/legal) ---------- */
  const Family = window.AtomicFamily({ gateShell, LANG, modal, toast, errText: e => errText(e), field, errBox, wrong, $main, render: () => render(), go, vnd: n => vnd(n),
    courseNames: (ks, vi = LANG === 'vi') => `${ks.map(k => (vi ? ['Khoa học', 'Toán', 'Tiếng Anh'] : ['Science', 'Mathematics', 'English'])[Math.floor(k / 10)]).join(', ')} Stage ${Core.levelOf(ks[0])}`, deleteFlow: () => deleteAccountFlow() });
  const legalView = k => () => Family.legalPage(k);

  /* ---------- staff: marking, reports, item statistics ---------- */
  async function viewStaff() {
    const m = $main(); const role = Core.S.me && Core.S.me.profile.role;
    if (!['marker', 'admin'].includes(role)) { m.append(narrow(el('h1', {}, 'Staff area'), el('p', {}, 'This area is for Camday markers and administrators.'), Backend.demo ? el('button', { class: 'btn small', type: 'button', id: 'becomeStaff', onclick: () => { Backend.demo.setRole('admin'); Core.refreshAccount().then(render); } }, 'Preview: make this account an administrator') : null)); return; }
    const tab = UI.staffTab === 'papers' && !PP ? 'marking' : UI.staffTab || 'marking';
    m.append(el('h1', { style: 'margin:0' }, 'Staff'), el('div', { class: 'btnrow', role: 'tablist' }, ...[['marking', 'Marking queue'], ...(PP ? [['papers', 'Past papers']] : []), ['reports', 'Question reports'], ['items', 'Question statistics']].map(([k, t]) => el('button', { class: 'chip' + (tab === k ? ' on' : ''), type: 'button', role: 'tab', 'aria-selected': String(tab === k), onclick: () => { UI.staffTab = k; render(); } }, t))));
    if (tab === 'papers' && PP) { await PP.staffTab(m); return; }
    if (tab === 'marking') {
      const q = await Backend.markingQueue(), by = Core.S.me.user.id, M = UI.marks = UI.marks && UI.marks.by === by ? UI.marks : { by };   // marks that are typed and not saved stay when the tab, the page or another paper comes between, for this marker only (MARK-DRAFT-01)
      if (!q.length) { m.append(el('p', { class: 'muted', id: 'noPending' }, 'Nothing is waiting to be marked.')); return; }
      q.forEach(a => { const inputs = [], D = M[a.attemptId] = M[a.attemptId] || {}, e = errBox();
        const box = el('section', { class: 'card' }, el('h3', {}, `${a.learner} · Paper ${a.form} · attempt ${a.n}`), el('small', { class: 'muted' }, 'Submitted ' + new Date(a.submitted).toLocaleString('en-GB')));
        a.items.forEach(it => { const inp = el('input', { type: 'number', id: `mark-${a.attemptId}-${it.id}`, min: 0, max: it.max, step: 0.5, class: 'numin s', placeholder: '–', value: it.id in D ? D[it.id] : it.suggest, oninput: () => { D[it.id] = inp.value; } }); inputs.push([it, inp]);
          box.append(el('div', { class: 'sol' }, el('p', {}, el('b', {}, it.prompt)), el('blockquote', {}, it.answer || '(left blank)'), el('ul', {}, ...it.rubric.map(r => el('li', {}, r))), el('p', { class: 'muted' }, 'Model: ' + it.model), it.ai ? el('p', { class: 'muted' }, `AI check (${Math.round((it.ai.confidence || 0) * 100)}% sure): points ${it.ai.points.map((x, i) => (x ? '✓' : '✗') + (i + 1)).join(' ')}${it.ai.feedback ? ' — ' + it.ai.feedback : ''}`) : '', el('label', {}, `Mark (0–${it.max}${it.suggest == null ? '' : it.ai ? '; suggested by the AI check' : '; suggested from key words'}): `, inp))); });
        box.append(e, el('button', { class: 'btn primary small', type: 'button', 'data-mark': a.attemptId, onclick: async ev => { const b = ev.currentTarget, open = inputs.find(x => !x[1].value || !x[1].validity.valid); e.textContent = '';
          if (open) return wrong(open[1], `Give a mark from 0 to ${open[0].max}, in whole or half marks.`);   // an empty box was saved as 0 (MARK-EMPTY-01)
          b.disabled = true; try { await Backend.markAttempt(a.attemptId, Object.fromEntries(inputs.map(([it, i]) => [it.id, Number(i.value)]))); delete M[a.attemptId]; toast('Mark saved'); render(); } catch (x) { b.disabled = false; e.textContent = errText(x); } } }, 'Save the final marks and tell the learner'));
        m.append(box); });
    } else if (tab === 'reports') {
      const r = await Backend.reports();
      m.append(el('div', { class: 'card lbtable' }, ...(r.length ? r.map(x => el('div', { class: 'lbrow strep' }, el('code', {}, x.question_id || x.kind), el('span', { class: 'tag' }, x.kind.replace('_', ' ')), el('span', {}, x.message), el('span', {}, x.status === 'open' ? el('button', { class: 'btn small', type: 'button', onclick: async ev => { ev.currentTarget.disabled = true; try { await Backend.setReportStatus(x.id, 'fixed'); } catch (e) { toast(errText(e)); } stay(); } }, 'Mark fixed') : el('span', { class: 'status done' }, x.status)))) : [el('p', { class: 'muted', style: 'padding:16px 24px' }, 'No reports.')])));
    } else {
      const s = await Backend.itemStats(Core.UNIT);
      m.append(el('p', { class: 'muted' }, 'First-try correct rate from learners’ answers. Below 30% may be too hard or wrongly keyed; above 95% may be too easy.'),
        el('div', { class: 'tablewrap' }, el('table', { class: 'grid' }, el('tr', {}, el('th', {}, 'Question'), el('th', {}, 'Answers'), el('th', {}, 'Right first time'), el('th', {}, 'Flag')),
          ...(s.length ? s.map(x => el('tr', {}, el('td', {}, el('code', {}, x.question_id)), el('td', {}, String(x.attempts)), el('td', {}, x.first_try_correct + '%'), el('td', {}, Number(x.first_try_correct) < 30 ? el('span', { class: 'tag d-VH' }, 'check: hard') : Number(x.first_try_correct) > 95 ? el('span', { class: 'tag' }, 'check: easy') : ''))) : [el('tr', {}, el('td', { colspan: 4 }, 'No answers yet.'))]))));
    }
  }

  /* ---------- router ---------- */
  const TOC_ROUTES = r => r.startsWith('v-') || r.startsWith('gr-') || r.startsWith('rd-') || r.startsWith('sp-') || r.startsWith('ex-') || r.startsWith('ws-') || r.startsWith('lab-') || /^u-\d+$/.test(r) || ['map', 'xp', 'result', 'remedial', 'topic', 'drill', 'cert', 'unit', 'words'].includes(r);
  const PUBLIC = { schools: () => School && School.forSchools(), news: viewNews, home: () => viewHome(), welcome: () => Home.view(), signin: viewSignin, signup: viewSignup, forgot: viewForgot, pricing: viewPricing, help: viewHelp, privacy: legalView('privacy'), 'privacy-kids': legalView('kids'), terms: legalView('terms'), payment: legalView('payment'), refund: legalView('refund'), contact: legalView('contact'), cookies: legalView('cookies'), verify: viewVerify, challenge: viewChallenge, games: viewGames };
  const PUBLIC_ALWAYS = Object.fromEntries(['schools', 'news', 'welcome', 'pricing', 'help', 'privacy', 'privacy-kids', 'terms', 'payment', 'refund', 'contact', 'cookies', 'verify'].map(k => [k, 1]));
  // drawn again after one of its rows has changed: the same place, and the focus back in that row (ROW-STAY-01)
  const stay = async sel => { const y = scrollY; await render(); scrollTo(0, y); const b = sel && !document.querySelector('.modal-bg') && document.querySelector(sel); if (b) b.focus({ preventScroll: true }); };
  const viewAdmin = window.AtomicAdmin ? window.AtomicAdmin({ modal, toast, errText: e => errText(e), wrong, $main, render: () => render(), stay }) : null;
  const School = window.AtomicSchool ? window.AtomicSchool({ modal, toast, errText: e => errText(e), wrong, $main, render: () => render(), stay, band, fold, printQ }) : null;   // web/school.js
  window.CamdaySchool = School;   // the admin console's Schools tab
  const PAPERS_ON = false;   // past papers paused (10 Dec 2026): tab and #pp-/#ppm- pages hidden; code, tables and files kept
  const PP = PAPERS_ON && window.AtomicPapers ? window.AtomicPapers({ modal, toast, errText: e => errText(e), $main, render: () => render(), go }) : null;
  const ACCOUNT = { staff: viewStaff, teacher: viewStaff, admin: () => viewAdmin && viewAdmin(), school: () => School && School.view() };
  const LEARNER = { strengths: viewStrengths, target: viewTarget, review: viewReview, words: viewWords, home: viewHome, unit: viewUnit, test: viewTest, utprint: viewTestPrint, eou: () => viewEou(false), eouk: () => viewEou(true), tests: viewTests, final: viewFinal, checkpoint: () => viewPc(0, true), level: viewLevel, result: viewResult, remedial: viewRemedial, map: viewMap, xp: viewExperiment, profile: viewProfile, topic: viewTopic, bank: viewBank, drill: viewDrill, board: viewBoard, cert: viewCert, settings: viewSettings, plans: viewPlans, family: () => Family.confirmPage(), sixteen: () => Family.sixteenPage() };
  const GUEST_WALL = { board: 'Sign up free to join the leaderboard', cert: 'Certificates come with a plan', result: 'Unit Tests open with a plan', remedial: 'Unit Tests open with a plan', settings: 'Sign up free to get your own account' };
  // an address that leads nowhere says so; it used to show the home page under the wrong address
  function viewNowhere() {
    document.getElementById('wrap').classList.add('pub');
    $main().append(band({ id: 'nowhere', title: 'This page does not exist', sub: 'The address may be old, or a letter is wrong.', who: 'explorer', act: el('a', { class: 'btn gold', href: st ? '#home' : '#welcome' }, st ? 'Go to my dashboard' : 'Go to the home page'),
      more: el('nav', { class: 'bd-links', 'aria-label': 'Other pages' }, ...[['All courses', 'courses'], ['Prices', 'pricing'], ['Help', 'help']].map(([t, r]) => el('a', { href: '#' + r }, t))) }));
  }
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
  // a page that stood open while a new version of the site came takes it at the next change of page; the name of the script file says which version it is. Asked at most every ten minutes (NEW-VERSION-01)
  const SCRIPT = (document.querySelector('script[src^="b/app."]') || { getAttribute() { } }).getAttribute('src'); let asked = Date.now(), newer = false;
  async function askVersion() {
    if (!SCRIPT || newer || Date.now() - asked < 600000) return; asked = Date.now();
    try { const t = await (await fetch('./', { cache: 'no-store' })).text(); newer = t.includes('src="b/app.') && !t.includes(SCRIPT); } catch (e) { }
  }
  document.addEventListener('visibilitychange', () => { if (!document.hidden) askVersion(); });
  async function render() {
    if (labStop) { try { labStop(); } catch (e) { } labStop = null; }
    if (activeVideo) { try { activeVideo.pause(); activeVideo._off(); } catch (e) { } activeVideo = null; }
    if (window.Games) Games.stop();
    clearInterval(timer); const seq = ++renderSeq;
    let r = location.hash.slice(1) || (Core.S.me ? 'home' : 'welcome');   // a visitor who is not signed in starts on the introduction
    if (window.Primary && !(Guard.on && r === Guard.route)) { Primary.stop(); if (window.CamTap && r !== 'signup') CamTap.visit(0); }   // leaving a page silences its recording (the exam room decides per question), and the guide has the voice of the learner's own course again, also when the quiz was left by a link (PLACE-VOICE-01)
    if (Guard.on && r !== Guard.route) { if (Core.cur()) { location.replace('#' + Guard.route); leave('navigate'); return; } guardOff(); }   // Back / links are closed during an exam; a learner who has been signed out is let go, here and in the practice room (KICK-ROOM-01)
    if (Focus.on && r !== Focus.route) {   // leaving an unfinished room (Back button, a link): stay, and ask first
      if (Core.cur() && Focus.left() > 0 && r !== 'signup') { history.replaceState(null, '', '#' + Focus.route); confirmLeave(r); return; }   // a visitor who wants an account goes straight there: the answers come along
      focusOff();
    }
    if (newer && !UI.su) { location.reload(); return; } askVersion();   // not while somebody fills in the sign-up: what is typed there is only on this page
    remindUnfinished(r);
    if (r === 'unit3') { location.replace('#u-3'); return; }
    if (/^cp[xr]-/.test(r)) { location.replace('#checkpoint'); return; }   // links into the Checkpoint exam room of before 28 Dec 2026
    { const pm = r.match(/^plans(?:-([1-4]))?$/); if (pm) { UI.wizStep = Number(pm[1] || 1); r = 'plans'; } }   // the plans page in steps
    if (Core.moving) { await Core.settled(); if (seq !== renderSeq) return; }
    // the unit is part of the address: u-4, v-4-1, ex-4-2, ws-4-3
    const um = r.match(/^u-(\d+)$/) || r.match(/^(?:v|ex|ws|lab|gm|isle)-(\d+)-\d+$/);
    if (um && Number(um[1]) !== Core.UNO) { if (!Core.unitReady(Number(um[1]))) { location.replace('#home'); return; } try { await Core.switchUnit(Number(um[1])); } catch (e) { if (seq === renderSeq && e.name !== 'AbortError') { toast('Could not open that unit.'); location.replace('#home'); } return; } if (seq !== renderSeq) return; }   // AbortError: given up, because another unit was asked for; that one draws itself
    C = Core.C; st = Core.cur(); if (/^u-\d+$/.test(r)) r = 'unit';
    if (journeyDue(r)) { location.replace('#stage-' + Core.STAGE); return; }   // a finished lesson or Unit Test: the map shows it first
    document.body.classList.toggle('young', !!(C && C.unit && C.unit.young));
    document.body.classList.toggle('tiny', !!(C && C.unit && C.unit.tiny));   // Stages 1–2: picture lessons, questions read aloud   // Stages 3–4: bigger, simpler question cards
    if (r !== 'test' && !/^(fx|chx|pcx)-/.test(r)) UI.testOn = false;
    document.body.classList.remove('menu-open', 'toc-open', 'pc-print', 'ct-print', 'print-ans');
    const me = Core.S.me; if (window.QE) QE.showIds = !!(me && me.profile && ['marker', 'admin'].includes(me.profile.role));
    if (me && me.profile && me.profile.disabled) { try { Core.flush && Core.flush(); } catch (e) { } await Backend.signOut(); await Core.boot(C); st = null; location.replace('#signin'); setTimeout(() => toast(ERR.account_disabled), 300); return; }
    const needsLearner = !!LEARNER[r] && r !== 'home' || /^(v|vw|rd|gr|sp|ex|ws|lab|gm)-/.test(r) || /^(stage|checkout|fx|fres)-\d+$/.test(r) || /^(pcx|pcr|pcd|pcms)-[a-z0-9-]{3,40}(~\d+)?$/.test(r) || /^(pc(-\d+)?|checkpoint-\d+)$/.test(r) || /^ch[xpr]-[a-z]+-\d{2}$/.test(r) || /^contract-\d+$/.test(r);
    const freeTopic = /^(v|ex|ws|lab)-(\d+-1|1-0)$/.test(location.hash.slice(1)) || /^\w+-\d+-\d+$/.test(r) && Core.FREE_SECTIONS.includes(secFromRoute(r)) || r === 'xp' && Core.guestUnit(Core.UNO) || r === 'unit' || /^stage-\d+$/.test(r) || /^u-\d+$/.test(r) || /^(pc|checkpoint)(-\d+)?$/.test(r);   // course pages and the lists of Progress Check and Checkpoint are open to visitors (as a guest)
    if (['learners', 'add-learner', 'parent'].includes(r)) { location.replace('#home'); return; }
    if (r === 'board' && !LEADERBOARD) { location.replace('#home'); return; }   // old parent-area links
    if (!me && !st && (ACCOUNT[r] || needsLearner)) { if (freeTopic) { Core.startGuest(); st = Core.cur(); } else { location.replace('#signin'); return; } }  // a link into an open lesson starts a guest session
    if (!me && ACCOUNT[r]) { location.replace('#signin'); return; }
    if (me && !st && needsLearner) { location.replace('#home'); return; }
    if (me && (r === 'signin' || r === 'signup')) { location.replace('#home'); return; }
    // one stage per learner: a student studies only the courses they bought
    const plainStudent = me && st && !isGuest() && !['marker', 'admin'].includes(me.profile.role) && !Core.S.tester;
    if (plainStudent && !Core.myCourses().length && Core.levelOf(Core.STAGE) !== Core.learnerStage()) { await Core.ensureOwnStage(); C = Core.C; st = Core.cur(); }   // free plan: the learner's own stage
    if (plainStudent && Core.myCourses().length && !Core.enrolled(Core.STAGE) && !Core.mayTry(Core.STAGE)) { await Core.ensureOwnStage(); C = Core.C; st = Core.cur(); }
    if (plainStudent && r === 'home' || st && isGuest() && /^(home|stage-\d+)$/.test(r)) { await Core.freeStart(); C = Core.C; st = Core.cur(); }   // the first page of a visitor or of a learner without a plan never starts at a closed unit
    if (isGuest() && /^(v|ex)-/.test(r) && Core.canOpen(secFromRoute(r))) Core.setGuestSec(secFromRoute(r));   // the lesson a visitor is at: the course page and the next step start there
    if (seq !== renderSeq) return;   // another page was asked for while this one waited (STAGE-RACE-01)
    document.querySelectorAll('.modal-bg').forEach(x => x.remove());   // a dialog never outlives its page
    shell({ toc: TOC_ROUTES(r) }); const m = $main();
    // a placeholder in the shape of the page if it takes a moment (removed as soon as real content arrives)
    let skel = null; const skT = setTimeout(() => { if (seq !== renderSeq || m.children.length) return; skel = Loading.skeleton(Loading.kindFor(r)); m.append(skel); }, 140);
    const mo = new MutationObserver(recs => { if (skel && recs.some(x => [...x.addedNodes].some(n => n !== skel))) { skel.remove(); skel = null; mo.disconnect(); } }); mo.observe(m, { childList: true });
    try {
      const pm = r.match(/^(stage|checkout|fx|fres)-(\d+)$/); const pcm = r.match(/^(pcx|pcr|pcd|pcms)-([a-z0-9-]{3,40})(?:~(\d+))?$/); const chm = r.match(/^chl-([a-z]+)$/) ? ['', 'chl', r.slice(4)] : r.match(/^(chx|chp|chr)-([a-z]+)-(\d{2})$/);
      if (st && isGuest() && /^(rd|gr|ws|sp|lab|gm|vw)-/.test(r) && (/^(ws|sp)-/.test(r) || !Core.canOpen(secFromRoute(r)))) m.append(guestWall('This opens with an account'));   // a visitor sees everything of an open lesson but its worksheet to print and the speaking room
      else if (me && st && needsLearnerPage(r) && Family.gateFor()) Family.gate();
      else if (st && !isGuest() && /^contract-\d+$/.test(r)) await Family.contractPage(r.slice(9));
      else if (r.startsWith('ctest-')) await viewClassTest(r.slice(6));
      else if (r.startsWith('gm-')) await viewSecGames(secFromRoute(r)); else if (r.startsWith('v-')) viewVideo(secFromRoute(r)); else if (r.startsWith('vw-')) viewVideo(secFromRoute(r), true); else if (r.startsWith('sp-')) viewSpeak(secFromRoute(r)); else if (r.startsWith('ex-')) viewExercises(secFromRoute(r)); else if (r.startsWith('gr-')) viewGrammar(secFromRoute(r)); else if (r.startsWith('rd-')) { const x = secFromRoute(r); UI.rdTab = x; go('ex-' + r.slice(3)); }   /* old Read links open the Reading round of Practice */ else if (r.startsWith('ws-')) { if (Core.TAP) return go('v-' + r.slice(3)); await viewWorksheet(secFromRoute(r)); } else if (r.startsWith('lab-')) viewLab(secFromRoute(r)); else if (r.startsWith('isle-')) await viewIsle(secFromRoute(r));
      else if (PP && /^ppm?-[0-9a-f-]{36}$/.test(r)) { if (!me) go('signin'); else if (r.startsWith('ppm-')) await PP.markView(r.slice(4)); else await PP.view(r.slice(3)); }
      else if (/^unsub(day)?-[0-9a-f-]{36}$/.test(r)) viewUnsub(r.slice(-36), r[5] === 'd');
      else if (/^report-[0-9a-f-]{36}$/.test(r)) await Family.reportPage(r.slice(7));
      else if (/^gaps-\d+-\d+$/.test(r)) { if (!st || isGuest()) go('signin'); else await viewGaps(...r.slice(5).split('-').map(Number)); }
      else if (/^quiz-2[1-8](-read)?$/.test(r)) { const P = st && !isGuest() && (Core.S.states || {}).placement, code = r.slice(5, 7), trial = (window.ATOMIC_CONFIG || {}).env === 'test';   // the trial site cannot send the code of a sign-up, so there the quiz opens from its address: #quiz-24, or #quiz-24-read for the reading aloud alone
        if (trial || P && (P.results || {})[code] && openQuiz(P, code)) viewSignup(+code, trial && r.length > 7); else go('home'); }
      else if (/^courses(-\w+)?$/.test(r)) await viewCourses(r.split('-')[1]);
      else if (/^course-[a-z0-9-]+$/.test(r)) await viewCourse(r.slice(7));
      else if (pcm && st) { if (pcm[1] === 'pcx') await viewPcExam(pcm[2]); else if (PCP_ID.test(pcm[2])) await viewPcPaper(pcm[2], pcm[1] === 'pcms'); else if (pcm[1] === 'pcd' || pcm[1] === 'pcms') await viewPcPrint(pcm[2], pcm[1] === 'pcms'); else await viewPcResult(pcm[2], Number(pcm[3]) || 0); }
      else if (/^pc(-\d+)?$/.test(r) && st) await viewPc(Number(r.slice(3)) || 0);
      else if (/^checkpoint-\d+$/.test(r) && st) await viewPc(Number(r.slice(11)), true);
      else if (/^game-[a-z]+$/.test(r)) await viewGame(r.slice(5));
      else if (chm) { if (chm[1] === 'chl') await viewChList(chm[2]); else if (!st) go('signin'); else if (chm[1] === 'chx') await viewChExam(chm[2], chm[3]); else if (chm[1] === 'chp') await viewChPractice(chm[2], chm[3]); else await viewChResult(chm[2], chm[3]); }
      else if (pm && st) { if (isGuest() && pm[1] !== 'stage') m.append(guestWall('Sign up free to continue')); else if (pm[1] === 'stage') await viewStage(+pm[2]); else if (pm[1] === 'checkout') await viewCheckout(+pm[2]); else if (pm[1] === 'fx') await viewFinalExam(pm[2]); else await viewFinalResult(pm[2]); }
      else if (st && isGuest() && GUEST_WALL[r]) m.append(guestWall(GUEST_WALL[r]));
      else if (st && LEARNER[r]) await LEARNER[r](); else if (ACCOUNT[r]) await ACCOUNT[r](); else if (PUBLIC[r]) await PUBLIC[r](); else viewNowhere();
    } catch (e) { if (e.name !== 'AbortError') console.error(e); if (seq === renderSeq) m.append(el('div', { class: 'banner adv', role: 'alert' }, 'Something went wrong loading this page. ', el('button', { class: 'btn small', type: 'button', onclick: () => render() }, 'Try again'))); }
    clearTimeout(skT); mo.disconnect(); if (skel) { skel.remove(); skel = null; }
    if (seq !== renderSeq) return;
    if (st && !isGuest() && (/^stage-\d+$/.test(r) || ['home', 'bank', 'tests', 'final', 'profile', 'board'].includes(r)) && !document.getElementById('stageSwitch') && !m.querySelector('.lockcard#stageSoon,#childGate,#sixteen,#familyConfirm')) m.prepend(stageSwitcher());
    if (st && !isGuest() && ['home', 'profile', 'settings'].includes(r)) { const fb = Family.banner(); if (fb) m.prepend(fb); }
    document.title = pageTitle(location.hash.slice(1) || r);
    if (st && Family.gateFor()) { const d = document.getElementById('tutorDock'); if (d) d.remove(); } else tutorDock(location.hash.slice(1) || r);
    // the keyboard and the screen reader go on where the new page starts: the bar or the heading that many pages put before #wrap, else #main. It was always #main, so Tab skipped the first part (TAB-SKIP-01).
    // The first page of a visit is left alone: its first Tab is the first link of the page
    if (seq > 1) { let top = m; for (let x = document.getElementById('wrap').previousElementSibling; x && x.tagName !== 'HEADER'; x = x.previousElementSibling) if (x.childElementCount) top = x; top.tabIndex = -1; top.focus({ preventScroll: true }); }
    window.scrollTo(0, 0);
  }
  // the browser tab names the page itself, in the words of the menu and the footer; course pages name their own course, not the one last opened
  const PAGE_TITLES = { pricing: 'Prices', help: 'Help', schools: 'For schools', school: 'My school', signin: 'Log in', signup: 'Sign up', forgot: 'Reset your password', courses: 'All courses', games: 'Word games', settings: 'Settings', plans: 'Prices', terms: 'Terms & conditions', payment: 'Prices & payment',
    refund: 'Refund & after-sales policy', privacy: 'Privacy policy', 'privacy-kids': 'Privacy for learners', cookies: 'Cookie policy', contact: 'Contact', news: 'News & roadmap', verify: 'Verify a certificate', family: 'A parent confirms', sixteen: 'My own choices', admin: 'Admin', staff: 'Staff' };
  function pageTitle(r) {
    if (/^welcome/.test(r) || r === 'home' && !st) return TR('Camday – Science, Mathematics and English for Cambridge Stages 1 to 9');
    if (document.getElementById('nowhere')) return 'Camday – ' + TR('This page does not exist');
    const page = PAGE_TITLES[r.replace(/^(courses|plans)-.*/, '$1').replace(/^game-.*/, 'games')]; if (page) return 'Camday – ' + TR(page);
    const g = (r.match(/^(?:stage|checkout)-(\d+)$/) || [])[1];
    if (g && Core.STAGES.includes(+g)) return TR(`Camday – Cambridge ${Core.stageLabel(+g)}`);
    const pcs = (r.match(/^pc(?:-(\d+))?$/) || [])[0] ? Number(r.slice(3)) || Core.STAGE : 0; if (pcs) return TR(`End-of-year Progress Check, Cambridge ${Core.subjectOf(pcs)} Stage ${Core.levelOf(pcs)} – Camday`);
    const cps = r.match(/^checkpoint(?:-(\d+))?$/); if (cps) return TR(cps[1] ? `Checkpoint papers, Cambridge ${Core.subjectOf(+cps[1])} Stage ${Core.levelOf(+cps[1])} – Camday` : 'Checkpoint papers, Stage 6 and Stage 9 – Camday');
    return TR(`Camday – Cambridge ${Core.stageLabel()}`);
  }
  // Tutor Camday: a hint-first helper for the course being studied (server: supabase/functions/tutor). Enrolled learners only,
  // never during a test or exam; the conversation lives in this tab only and restarts when the lesson changes.
  function tutorDock(r) {
    const me = Core.S.me, role = me && me.profile && me.profile.role;
    const ok = me && st && !isGuest() && Backend.tutor && !Guard.on && !document.body.classList.contains('exam-mode')
      && ((Core.enrolled(Core.STAGE) && Core.hasTutor()) || Core.S.tester || role === 'admin')   // Tutor Camday: 1-year plan
      && !/^(test|tests|result|remedial|final|welcome|signin|signup|admin|staff|plans)$|^(fx|fres|chx|checkout)-/.test(r);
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
        Core.keep(k, state); } });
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
      if (rows && p.stages.every(k => rows.some(r => String(r.stage) === String(k) && TestRules.running(r)))) { Backend.cardPending(null); return welcomePaid(p.stages, p.term, rows); }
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
