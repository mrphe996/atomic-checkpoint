"""The screens of a learner on a phone, an iPad (upright and on its side) and a laptop, light and dark (UX-LOOK-01, 1 Jan 2027). e2e_mobile.py measures the widths of phones; here a finger and an eye go over every screen:
no page wider than the screen, nothing on top of a control (each one is scrolled to the middle and touched), words that can be read (contrast, also inside drawings), no name cut with dots, 44 px for a finger,
the menu and the contents right under the header, and one short message at a time, clear of the answers. Two kinds of targets stay small on purpose: the marks on the line of a film (the chapters below it do the same) and
the boxes of the concept map (it has a zoom). The visitor's home page is measured without the 44 px: the owner chooses its new look first; the lower end of its island map lies under a fade with a button on purpose. Usage: python3 tests/e2e_look.py [size …]"""
import os, sys
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
SIZES = {'phone dark': (390, 844, 'dark'), 'iPad': (820, 1180, 'light'), 'iPad on its side, dark': (1180, 820, 'dark'), 'laptop': (1440, 900, 'light')}
LOOK = r"""([finger, full, root]) => {
  const de = document.documentElement, vw = de.clientWidth, vh = innerHeight, bad = [], cs = e => getComputedStyle(e), say = (k, t) => bad.push(k + ': ' + t);
  const vis = e => { if (!e.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true })) return false; const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1; };
  const cls = e => e.id ? '#' + e.id : e.tagName.toLowerCase() + ((e.getAttribute('class') || '').trim() ? '.' + e.getAttribute('class').trim().split(/\s+/).slice(0, 2).join('.') : ''), name = e => cls(e) + ' «' + (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 26) + '»';
  if (de.scrollWidth > vw + 1) say('wide', de.scrollWidth + ' px');
  // a finger on every control
  const pinned = e => { for (let n = e; n && n !== document.body; n = n.parentElement) { if (n !== e && /auto|scroll/.test(cs(n).overflowY) && n.scrollHeight > n.clientHeight + 1) return false; if (cs(n).position === 'fixed') return true; } return false; };   // a room that fills the screen is fixed, and what stands in it scrolls
  const hit = (e, x, y) => { const t = document.elementFromPoint(x, y), lb = t && t.closest('label'); return !t ? null : e === t || e.contains(t) || (!!lb && (lb.contains(e) || [...(e.labels || [])].includes(lb))); };
  for (const e of document.querySelector(root || 'body').querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,[role=button],summary')) {
    if (!vis(e) || e.disabled || e.closest('.toast,.xptoast,.lvtoast,.confetti,.a4,.geye,[aria-hidden="true"]')) continue;
    if (!pinned(e)) e.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' });
    const r = e.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2, t = document.elementFromPoint(x, y);
    if (hit(e, x, y) === false && !t.contains(e) && !e.matches('.mk,#lpWorld *')) say('covered', name(e) + ' under ' + name(t));
    if (!finger || cs(e).display === 'inline' || e.matches('.mk,.cmn')) continue;
    const q = /checkbox|radio/.test(e.type || '') && e.closest('label') ? e.closest('label').getBoundingClientRect() : r;
    if (!(q.height >= 43.5 || (hit(e, x, y - 21) && hit(e, x, y + 21))) || !(q.width >= 43.5 || (hit(e, x - 21, y) && hit(e, x + 21, y)))) say('small', name(e) + ` ${Math.round(q.width)} × ${Math.round(q.height)}`);
  }
  scrollTo({ top: 0, behavior: 'instant' });
  if (!full) return [...new Set(bad)];
  // names that end in dots: only a line that opens the whole text when it is pressed may do that
  for (const e of document.querySelectorAll('body *')) { const s = cs(e), cl = !/none|^$/.test(s.webkitLineClamp || ''), el = s.textOverflow === 'ellipsis' && s.overflowX !== 'visible';
    if ((cl ? e.scrollHeight > e.clientHeight + 2 : el && e.scrollWidth > e.clientWidth + 1) && vis(e) && !e.matches('input,select,.qbq,.demobar,.u4topic p.d')) say('cut', name(e)); }
  for (const t of document.querySelectorAll('.isle-name,.tr-t')) if (/…$/.test(t.textContent) && !/ever…$/.test(t.textContent)) say('cut', t.textContent);
  // words that can be read
  const rgb = c => { const m = String(c).match(/[\d.]+/g); return m ? [+m[0], +m[1], +m[2], m[3] === undefined ? 1 : +m[3]] : [0, 0, 0, 0]; }, lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); };
  const mix = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3])).concat(1), ratio = (a, b) => { a = lum(a); b = lum(b); return (Math.max(a, b) + .05) / (Math.min(a, b) + .05); };
  const ground = e => { const st = []; for (let n = e; n && n.nodeType === 1; n = n.parentElement) { const s = cs(n); if (s.backgroundImage !== 'none') return null; const c = rgb(s.backgroundColor); if (c[3] > 0) { st.push(c); if (c[3] === 1) break; } } return st.reverse().reduce((b, c) => mix(c, b), [255, 255, 255, 1]); };
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n; (n = w.nextNode());) { const t = n.nodeValue.trim(), p = n.parentElement; if (t.length < 2 || p.closest('svg,script,style,.a4,.sr-only,.visually-hidden,[disabled],[aria-disabled=true],.chero') || !vis(p)) continue;
    let op = 1; for (let m = p; m; m = m.parentElement) op *= +cs(m).opacity; const g = op > .6 && ground(p); if (!g) continue;
    const s = cs(p), k = ratio(mix(rgb(s.color), g), g), fs = parseFloat(s.fontSize); if (k < (fs >= 24 || (fs >= 18.66 && +s.fontWeight >= 700) ? 3 : 4.5)) say('faint', `${cls(p)} ${k.toFixed(2)} «${t.slice(0, 24)}»`); }
  for (const t of document.querySelectorAll('svg text')) { if (t.textContent.trim().length < 2 || !vis(t) || t.closest('.a4,.artstill')) continue; t.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' }); const svg = t.ownerSVGElement, r = t.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
    if (r.height < 6) continue;   // the word on a tiny picture beside a title
    const under = [...svg.querySelectorAll('rect,path,circle,ellipse,polygon')].reverse().find(k => { if (!(k.compareDocumentPosition(t) & 4) || k.closest('defs,clipPath,mask,marker,pattern')) return false; const s = cs(k), f = rgb(s.fill); if (s.fill === 'none' || /url/.test(s.fill) || f[3] < .5 || +s.opacity < .5) return false; const m = k.getScreenCTM(), pt = svg.createSVGPoint(); pt.x = x; pt.y = y; return m && k.isPointInFill(pt.matrixTransform(m.inverse())); });
    const g = under ? rgb(cs(under).fill) : ground(svg), k = g && ratio(mix(rgb(cs(t).fill), g), g); if (g && k < 2.2) say('faint', `${cls(t)} ${k.toFixed(2)} «${t.textContent.trim().slice(0, 24)}» in a drawing`); }
  scrollTo({ top: 0, behavior: 'instant' }); return [...new Set(bad)];
}"""
GUEST = ['signin', 'signup', 'forgot', 'courses', 'pricing', 'schools', 'help', 'contact', 'stage-7', 'stage-4', 'u-3', 'v-3-1']
ROOMS = [(7, 1, ['home', 'u-1', 'v-1-1', 'ex-1-1', 'ws-1-1', 'map', 'bank', 'tests', 'test', 'profile', 'strengths', 'target', 'review', 'cert', 'settings', 'words', 'challenge', 'games', 'exp', 'final', 'checkpoint', 'plans', 'news']),
         (5, 1, ['home', 'stage-5']), (4, 5, ['stage-4', 'u-5', 'isle-5-2', 'v-5-1', 'ex-5-1']), (17, 1, ['home', 'u-1', 'v-1-1', 'ex-1-1']), (13, 1, ['stage-13']), (22, 1, ['stage-22', 'u-1', 'ex-1-1', 'sp-1-1', 'gm-1-1', 'gr-1-1']), (27, 1, ['home', 'v-1-1', 'ex-1-1', 'gr-1-1'])]
PANE = "k => { const t = document.querySelector('.top').getBoundingClientRect(), p = document.getElementById(k); return [getComputedStyle(p).display !== 'none', Math.abs(p.getBoundingClientRect().top - t.bottom) <= 1, [...document.querySelectorAll(`[aria-controls=\"${k}\"]`)].map(b => b.getAttribute('aria-expanded')).join()]; }"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    for size in (sys.argv[1:] or SIZES):
        w, h, theme = SIZES[size]; finger = w < 1400; ctx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=w < 700, has_touch=finger, reduced_motion='reduce'); pg = fakevideo(nostory(ctx.new_page())); pg.on('pageerror', lambda e: errs.append(str(e)))
        def go(r):
            pg.evaluate(f"location.hash='{r}'"); pg.wait_for_timeout(600)
            if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(300); pg.evaluate(f"location.hash='{r}'"); pg.wait_for_timeout(600)
            if pg.evaluate('location.hash').startswith('#stage-') and not r.startswith('stage-'): pg.evaluate(f"location.hash='{r}'"); pg.wait_for_timeout(600)
        def look(who, r, touch=True, full=True): go(r); bad = pg.evaluate(LOOK, [finger and touch, full, '']); ok(not bad, f'L1 {size}: {who} #{r}' + (': ' + '; '.join(bad[:6]) + (f' … {len(bad)} in all' if len(bad) > 6 else '') if bad else ''))
        pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel'); pg.evaluate(f"AtomicTheme.setMode('{theme}')"); look('guest', 'welcome', touch=False, full=False)
        for r in GUEST: look('guest', r)
        pg.evaluate("(async () => { await Backend.signUp({ email: 'look@example.com', password: 'password123', name: 'Sam Look', birthYear: new Date().getFullYear() - 12, grade: 'Year 7', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); })()"); pg.wait_for_timeout(1500); pg.evaluate(f"AtomicTheme.setMode('{theme}')")
        for stage, unit, routes in ROOMS:
            pg.evaluate(f"(async () => {{ await Core.switchStage({stage}); await Core.switchUnit({unit}); const st = Core.cur(); Core.C.sections.forEach(s => {{ const v = Core.vstate(st, s.id); v.completed = true; s.stops.forEach(x => {{ v.stops[x.id] = {{ done: true, ok: true, tries: 1 }}; }}); }}); Core.persist(); }})()"); pg.wait_for_timeout(1500)
            for r in routes: look(f'course {stage}', r)
        if finger and w < 1000:
            go('u-1'); pg.click('.menu-btn'); ok(pg.evaluate(PANE, 'mainnav') == [True, True, 'true'], f'L2 {size}: the menu opens right under the header and its button says so'); bad = pg.evaluate(LOOK, [True, False, '#mainnav']); ok(not bad, f'L2 {size}: a finger reaches every line of the menu {bad[:4]}')
            pg.keyboard.press('Escape'); ok(pg.evaluate(PANE, 'mainnav')[::2] == [False, 'false'] and pg.evaluate("document.activeElement.className") == 'menu-btn', f'L2 {size}: Escape closes it and goes back to the button')
            pg.locator('.tocbtn:visible').first.click(); x = pg.evaluate(PANE, 'toc'); bad = pg.evaluate(LOOK, [True, False, '#toc']); ok(x[:2] == [True, True] and set(x[2].split(',')) == {'true'} and not bad, f'L2 {size}: the contents open right under the header, every line for a finger {x} {bad[:4]}'); pg.keyboard.press('Escape')
        pg.evaluate('Core.switchStage(7)'); pg.wait_for_timeout(1500); go('tests');   # English 7-9 has no levels
        pg.evaluate("[['first', 0], ['second', 1]].forEach(() => window.dispatchEvent(new CustomEvent('atomic:xp', { detail: { gain: 60, level: 5, levelUp: true } })))"); pg.wait_for_selector('.lvtoast')
        t = pg.evaluate("[...document.querySelectorAll('.toast,.xptoast,.lvtoast')].map(t => { const r = t.getBoundingClientRect(); return [t.innerText.replace(/\\s+/g, ' ').trim(), r.bottom < innerHeight / 3, r.left >= 0 && r.right <= innerWidth]; })"); ok(t == [['Level 5! +120 XP', True, True]], f'L3 {size}: a new level and its points are one message in the upper third of the screen {t}')
        ctx.close()
    ok(not errs, f'L9 No page error {errs[:3]}'); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)} passed, {len(bad)} failed'); sys.exit(bool(bad))
