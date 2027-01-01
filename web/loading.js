/* Loading feedback: a thin progress bar while anything is fetched, an overlay for big switches (another stage),
   skeleton placeholders for slow pages and a spinner inside busy buttons. Respects "reduce motion". */
(function () {
  'use strict';
  // what an iPad that stays on iOS 12 or 13 does not have, and the rest of the site uses as if it were there (OLD-IPAD-02)
  if (!Element.prototype.replaceChildren) [Element, Document, DocumentFragment].forEach(C => { C.prototype.replaceChildren = function (...n) { while (this.lastChild) this.removeChild(this.lastChild); this.append(...n); }; });
  if (!String.prototype.replaceAll) String.prototype.replaceAll = function (a, b) { return a instanceof RegExp ? this.replace(a, b) : this.split(a).join(b); };
  if (!String.prototype.matchAll) String.prototype.matchAll = function* (r) { const x = new RegExp(r.source, r.flags); let m; while ((m = x.exec(this))) { if (!m[0]) x.lastIndex++; yield m; } };
  if (!window.ResizeObserver) window.ResizeObserver = class { constructor(f) { this.f = f; } observe(e) { requestAnimationFrame(() => this.f([{ target: e, contentRect: e.getBoundingClientRect() }])); } unobserve() { } disconnect() { } };   // measured once
  const doc = document;
  let active = 0, shown = false, showT = null, doneT = null, w = 0, creep = null;
  const bar = () => {
    let b = doc.getElementById('routebar');
    if (!b) { b = doc.createElement('div'); b.id = 'routebar'; b.setAttribute('aria-hidden', 'true'); b.innerHTML = '<i></i>'; doc.body.appendChild(b); }
    return b;
  };
  function setW(v) { w = v; const i = bar().firstChild; if (i) i.style.width = v + '%'; }
  function start() {
    active++;
    if (active > 1 || shown) return;
    clearTimeout(doneT); clearTimeout(showT);
    showT = setTimeout(() => {   // only show for waits a person would notice
      if (!active) return; shown = true; const b = bar(); b.className = 'on'; setW(8);
      clearInterval(creep); creep = setInterval(() => { if (w < 90) setW(w + (90 - w) * 0.08); }, 160);
    }, 90);
  }
  function stop() {
    active = Math.max(0, active - 1);
    if (active) return;
    clearTimeout(showT); clearInterval(creep);
    if (!shown) return;
    setW(100); doneT = setTimeout(() => { const b = bar(); b.className = 'off'; shown = false; doneT = setTimeout(() => { if (!shown) setW(0); }, 260); }, 220);
  }
  function track(p) { start(); return Promise.resolve(p).finally(stop); }

  // every request the app makes moves the bar (course content, the account, marking)
  const realFetch = window.fetch && window.fetch.bind(window);
  if (realFetch) window.fetch = function () { return track(realFetch.apply(null, arguments)); };

  // a full-page panel for switches that replace the whole course on screen
  function overlay(text, p) {
    const o = doc.createElement('div'); o.className = 'loadover'; o.setAttribute('role', 'status'); o.setAttribute('aria-label', text || 'Loading');   // only the Camday logo shows; the words are for screen readers
    o.innerHTML = MARK || '<img class="lo-logo" src="camday_logo.svg" alt="" width="196" height="46">';
    const t = setTimeout(() => { doc.body.appendChild(o); requestAnimationFrame(() => o.classList.add('in')); }, 120);
    return Promise.resolve(p).finally(() => { clearTimeout(t); o.classList.remove('in'); setTimeout(() => o.remove(), 220); });
  }
  // the Camday atom: three orbits and an electron on each
  function atom(size) {
    return `<svg class="atomspin" width="${size}" height="${size}" viewBox="0 0 64 64" aria-hidden="true">
      <circle cx="32" cy="32" r="5" fill="#F3BF69"/>
      <g class="orb o1"><ellipse cx="32" cy="32" rx="27" ry="10" fill="none" stroke="#0149AF" stroke-width="2.4"/><circle cx="59" cy="32" r="3.4" fill="#0149AF"/></g>
      <g class="orb o2"><ellipse cx="32" cy="32" rx="27" ry="10" fill="none" stroke="#2F6FD6" stroke-width="2.4" transform="rotate(60 32 32)"/><circle cx="45.5" cy="55.4" r="3.4" fill="#2F6FD6"/></g>
      <g class="orb o3"><ellipse cx="32" cy="32" rx="27" ry="10" fill="none" stroke="#A9C6F2" stroke-width="2.4" transform="rotate(120 32 32)"/><circle cx="18.5" cy="55.4" r="3.4" fill="#C48A2C"/></g></svg>`;
  }
  // grey placeholder blocks in the shape of the page that is coming
  function skeleton(kind) {
    const s = doc.createElement('div'); s.className = 'skel'; s.setAttribute('aria-busy', 'true'); s.setAttribute('aria-label', 'Loading');
    const line = (wd, h) => `<i class="sk" style="width:${wd};height:${h || 14}px"></i>`;
    const card = inner => `<div class="skcard">${inner}</div>`;
    const lines = (...ws) => ws.map(x => line(x)).join('');
    const rowList = n => card(Array.from({ length: n }, () => `<div class="skrow"><i class="sk sq"></i><span>${line('62%', 15)}${line('38%', 11)}</span>${line('80px', 22)}</div>`).join(''));
    const question = () => card(`<div class="skq"><i class="sk sq"></i><span>${lines('92%', '84%', '48%')}<i class="sk skans"></i></span></div>`);
    const SHAPES = {
      rows: () => rowList(6),
      lines: () => `<div class="skinline">${lines('70%', '92%', '54%')}</div>`,
      // an exam or practice page: the title bar with the clock, then questions with an answer box each
      exam: () => card(`<div class="skhead">${line('46%', 22)}<i class="sk skpill"></i></div>`) + question() + question() + question(),
      // a result: the score first, then every question
      result: () => card(`<div class="skscore"><i class="sk skring"></i><span>${line('50%', 22)}${line('70%')}${line('36%')}</span></div>`) + rowList(5),
      // a printed paper or mark scheme: one A4 page
      print: () => `<div class="skpaper">${line('40%', 24)}${line('60%')}<i class="sk skrule"></i>${lines('94%', '88%', '72%')}<i class="sk skans"></i>${lines('90%', '64%')}<i class="sk skans"></i></div>`,
      video: () => `<i class="sk skvideo"></i>` + card(line('44%', 22) + lines('94%', '80%')),
      reading: () => card(line('50%', 26) + lines('96%', '92%', '88%', '94%', '60%')) + question(),
      profile: () => card(`<div class="skscore"><i class="sk skavatar"></i><span>${line('40%', 22)}${line('28%')}</span></div>`) + `<div class="skgrid sktiles">${Array.from({ length: 3 }, () => card(line('40%', 26) + line('70%'))).join('')}</div>` + rowList(4),
      form: () => `<div class="skform">${card(line('60%', 26) + line('80%') + '<i class="sk skfield"></i><i class="sk skfield"></i><i class="sk skfield"></i><i class="sk skbtn"></i>')}</div>`,
      article: () => card(line('54%', 28) + line('30%', 12) + lines('96%', '92%', '94%', '70%') + line('40%', 20) + lines('95%', '90%', '62%')),
      // staff, admin and school consoles: the title, a row of tabs and a table
      console: () => line('24%', 28) + `<div class="sktabs">${['84px', '96px', '72px', '90px'].map(w => `<i class="sk skchip" style="width:${w}"></i>`).join('')}</div>` + card(`<div class="sktr skth">${line('70%', 12).repeat(4)}</div>` + Array.from({ length: 7 }, () => `<div class="sktr">${line('80%').repeat(4)}</div>`).join('')),
      // the welcome and schools pages: a big headline with two buttons, then cards
      landing: () => `<div class="skhero">${line('88%', 40)}${line('64%', 40)}${line('78%')}${line('56%')}<span><i class="sk skbtn"></i><i class="sk skbtn"></i></span></div>` + `<div class="skgrid">${Array.from({ length: 3 }, () => card(`<i class="sk sq"></i>${line('70%', 18)}${line('92%')}`)).join('')}</div>`,
      // prices and plans: three tall cards side by side
      plans: () => line('40%', 28) + `<div class="skgrid">${Array.from({ length: 3 }, () => card(line('50%', 18) + line('60%', 34) + lines('90%', '84%', '76%', '88%') + '<i class="sk skbtn"></i>')).join('')}</div>`,
      // one unit: its header, then the list of activities
      unit: () => `<div class="skhero">${line('30%', 12)}${line('70%', 34)}${line('86%')}${line('40%', 10)}</div>` + rowList(6),
      // the concept map: zoom buttons and the map
      map: () => `<div class="sktabs">${['96px', '96px', '80px'].map(w => `<i class="sk skchip" style="width:${w}"></i>`).join('')}</div><i class="sk skmap"></i>`,
      cards: () => `<div class="skgrid">${Array.from({ length: 3 }, () => card(`<i class="sk sq"></i>${line('70%', 18)}${line('92%')}${line('60%')}`)).join('')}</div>` + card(`${line('30%', 18)}${line('96%')}${line('88%')}${line('72%')}`),
    };
    s.innerHTML = (SHAPES[kind] || SHAPES.cards)();
    return s;
  }
  // the placeholder shape for each page (route), the same for the first load and for a slow page
  const kindFor = r =>
    /^(pcx|chx|chp|fx|ctest|ex)-|^(test|drill|review)$/.test(r) ? 'exam'
      : /^(pcr|cpr|chr|fres|ppm)-|^(result|remedial)$/.test(r) ? 'result'
      : /^(pcd|pcms|pp)-/.test(r) ? 'print'
      : /^(v|vw)-/.test(r) || r === 'xp' ? 'video'
      : /^(rd|gr|ws|sp|lab|gm)-/.test(r) ? 'reading'
      : /^(profile|cert)$/.test(r) ? 'profile'
      : /^(signin|signup|forgot|verify|contact|settings)$|^(checkout|unsub|report)-/.test(r) ? 'form'
      : /^(admin|staff|teacher|school)$/.test(r) ? 'console'
      : /^(welcome|schools)$/.test(r) ? 'landing'
      : /^(pricing|plans)$/.test(r) ? 'plans'
      : /^(unit|u-\d+)$/.test(r) ? 'unit'
      : r === 'map' ? 'map'
      : /^(terms|privacy|privacy-kids|cookies|refund|help|news)$/.test(r) ? 'article'
      : /^stage-|^(pc|checkpoint)(-\d+)?$|^chl-|^gaps-|^(bank|board|tests|final|topic|words|strengths|target)$/.test(r) ? 'rows' : 'cards';
  // a spinner inside a button until the work behind it ends
  function busy(btn, p) {
    if (!btn) return Promise.resolve(p);
    btn.classList.add('busy'); btn.setAttribute('aria-busy', 'true'); const was = btn.disabled; btn.disabled = true;
    return Promise.resolve(p).finally(() => { btn.classList.remove('busy'); btn.removeAttribute('aria-busy'); btn.disabled = was; });
  }
  // the animated logo from the splash, kept for the stage-switch screen once the splash is gone
  const MARK = (doc.querySelector('#splash .sp-logo') || {}).outerHTML || '';
  // the first load: a placeholder in the shape of the page (top bar and cards) instead of the splash
  function bootSkeleton(kind) {
    const app = doc.getElementById('app'); if (!app) return;
    const bar = doc.createElement('header'); bar.className = 'bootbar'; bar.setAttribute('aria-hidden', 'true');
    bar.innerHTML = '<span><i class="sk" style="width:44px;height:44px"></i><img src="camday_icon.svg" alt="" width="34" height="34"></span><span><i class="sk" style="width:64px;height:40px"></i><i class="sk" style="width:96px;height:40px"></i></span>';
    const wrap = doc.createElement('div'); wrap.className = 'wrap'; wrap.append(skeleton(kind || 'cards'));
    app.replaceChildren(bar, wrap);
  }
  // words under the splash logo: only for waits a person notices, then a new line every 1.8 s
  const SAY = {
    en: ['Getting your lessons ready…', 'Finding where you left off…', "Choosing today's practice…"],
    vi: ['Đang chuẩn bị bài học…', 'Đang tìm chỗ bạn học dở…', 'Đang chọn bài luyện hôm nay…'],
  };
  let sayT = null;
  (function splashWords() {
    const p = doc.querySelector('#splash .sp-say'); if (!p) return;
    let lang = 'en'; try { if (localStorage.getItem('camday.lang') === 'vi') lang = 'vi'; } catch (e) { }
    const lines = SAY[lang]; let i = 0;
    const show = () => { p.textContent = lines[i++ % lines.length]; p.classList.add('on'); };
    sayT = setTimeout(function next() {
      if (!p.classList.contains('on')) show();
      else { p.classList.remove('on'); setTimeout(show, 350); }
      sayT = setTimeout(next, 1800);
    }, 700);
  })();
  function hideSplash() {
    clearTimeout(sayT);
    const s = doc.getElementById('splash'); if (!s) return;
    s.classList.add('out'); setTimeout(() => s.remove(), 450);
  }
  window.Loading = { track, start, stop, overlay, skeleton, busy, atom, hideSplash, bootSkeleton, kindFor };
})();
