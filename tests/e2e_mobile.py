"""Phone layout: every main page at 320, 360 and 390 px wide (touch phone, light and dark).
Checks that nothing widens the page past the screen, that no button or link is cut off,
that the header fits, and that buttons and links do not sit on top of each other.
Run with the default config: `node tools/write-config.mjs`."""
import os
from playwright.sync_api import sync_playwright
from family_help import sign_up, permissions
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])

CHECK = r"""
(() => {
  const vw = document.documentElement.clientWidth, bad = [];
  if (innerWidth > vw + 1 || document.documentElement.scrollWidth > vw + 1) bad.push('page is ' + document.documentElement.scrollWidth + 'px wide');
  const vis = e => { if (!e.checkVisibility()) return false; const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 1 && r.height > 1 && s.visibility !== 'hidden' && +s.opacity > 0.2; };
  const name = e => (e.id ? '#' + e.id : e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/)[0] : '')) + ' «' + (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 24) + '»';
  const scroller = e => { for (let n = e.parentElement; n && n !== document.body; n = n.parentElement) if (/(auto|scroll)/.test(getComputedStyle(n).overflowX)) return n; return null; };
  const px = (c, k) => parseFloat(c[k]) || 0;
  const spill = e => { const g = document.createRange(); g.selectNodeContents(e); const r = g.getBoundingClientRect(), q = e.getBoundingClientRect(); return r.width ? Math.max(r.right - q.right, q.left - r.left) : 0; };   // how far the words stick out; scrollWidth also counts the larger touch area (::after) of a small button
  const ctl = [...document.querySelectorAll('a.btn,button,.btn,input,select,header a,header button')].filter(e => vis(e) && !e.closest('.confetti,.toast,.xptoast,.lvtoast,.fig,.player,.a4,.geye'));   // .geye: the eye stands inside the field of the password
  for (const e of ctl) {
    const r = e.getBoundingClientRect();
    if (r.right > vw + 1 && !scroller(e)) bad.push(name(e) + ' runs off the screen');
    const sc = scroller(e); if (sc && !sc.scrollLeft && r.left < sc.getBoundingClientRect().left - 1) bad.push(name(e) + ' starts before its scrolling box: nobody can reach it');   // the Periodic Table began at column 7 (PT-CUT-01)
    if (/^(A|BUTTON)$/.test(e.tagName) && (e.innerText || '').trim() && spill(e) > 1 && getComputedStyle(e).overflowX !== 'visible') bad.push(name(e) + ' text is cut off');
  }
  const looks = e => px(getComputedStyle(e), 'borderTopWidth') || getComputedStyle(e).backgroundColor !== 'rgba(0, 0, 0, 0)';   // a link with a line under it may stand lower than the button beside it
  const fixed = e => { for (let n = e; n && n !== document.body; n = n.parentElement) if (/fixed|sticky/.test(getComputedStyle(n).position)) return true; return false; };
  const seen = e => { const q = e.getBoundingClientRect(), b = { left: q.left, right: q.right, top: q.top, bottom: q.bottom }; for (let n = e.parentElement; n && n !== document.body; n = n.parentElement) if (getComputedStyle(n).overflowY !== 'visible') { const c = n.getBoundingClientRect(); b.top = Math.max(b.top, c.top); b.bottom = Math.min(b.bottom, c.bottom); b.left = Math.max(b.left, c.left); b.right = Math.min(b.right, c.right); } return b; };   // a list with its own scrolling hides the rows above and below its window, a row of chips the ones beside it
  const solid = ctl.filter(e => /^(A|BUTTON|INPUT|SELECT)$/.test(e.tagName) && !fixed(e) && getComputedStyle(e).display !== 'inline').map(e => [e, seen(e)]);
  for (let i = 0; i < solid.length; i++) for (let j = i + 1; j < solid.length; j++) {
    const [a, ra] = solid[i], [b, rb] = solid[j]; if (a.contains(b) || b.contains(a)) continue;
    const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left), oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
    if (ox > 4 && oy > 4) bad.push(name(a) + ' overlaps ' + name(b));
  }
  // small things that make a page look unfinished (NEAT-01): a button on the border of its box, uneven buttons side by side, a squeezed tick box
  const boxed = e => { for (let n = e.parentElement; n && n.id !== 'main' && n !== document.body; n = n.parentElement) { const c = getComputedStyle(n); if (['Top', 'Right', 'Bottom', 'Left'].every(k => px(c, `border${k}Width`) >= 1)) return n; } return null; };
  for (const [e, r] of solid.filter(([e]) => e.matches('#main .btn') && looks(e))) {
    const n = boxed(e), c = n && getComputedStyle(n), q = n && n.getBoundingClientRect();
    if (n && Math.min(r.left - q.left - px(c, 'borderLeftWidth'), q.right - r.right - px(c, 'borderRightWidth'), r.top - q.top - px(c, 'borderTopWidth'), q.bottom - r.bottom - px(c, 'borderBottomWidth')) < 3) bad.push(name(e) + ' touches the border of its box');
    const next = e.nextElementSibling, t = next && next.matches('.btn') && vis(next) && looks(next) && next.getBoundingClientRect();
    if (t && Math.min(r.bottom, t.bottom) - Math.max(r.top, t.top) > 10 && Math.abs(r.bottom - r.top - t.height) > 3) bad.push(name(e) + ' and ' + name(next) + ' stand side by side with different heights');
  }
  for (const e of document.querySelectorAll('#main input[type=checkbox], #main input[type=radio]')) { const r = e.getBoundingClientRect(); if (vis(e) && Math.abs(r.width - r.height) > 2 && !(getComputedStyle(e).appearance === 'none' && Math.abs(r.width - 44) + Math.abs(r.height - 26) < 2)) bad.push(name(e) + ` is a squeezed tick box: ${Math.round(r.width)} × ${Math.round(r.height)}`); }
  return [...new Set(bad)].slice(0, 6);
})()
"""
def signup(pg):
    pg.evaluate("location.hash='signup'"); pg.wait_for_timeout(300)
    sign_up(pg, 'Mo Bile', 'mobile@example.com', school='Test School')
    pg.click('.su-stage[data-stage="7"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip,#suTerms'); (pg.click('#plSkip') if pg.query_selector('#plSkip') else None, permissions(pg)); pg.wait_for_selector('.su-plan'); pg.click('.su-plan[data-plan="7"]');
    ok(not pg.evaluate(CHECK), 'M0 The last sign-up step fits the phone screen')
    pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(500)
def unlock(pg):
    pg.evaluate("(()=>{const st=Core.cur();for(const s of Core.C.sections){st.video[s.id]={completed:true,stops:Object.fromEntries(s.stops.map(x=>[x.id,{done:true,ok:true,tries:1}]))}}Core.persist()})()")

GUEST = ['home', 'signin', 'signup', 'pricing', 'help', 'courses', 'stage-7', 'u-1', 'v-1-1', 'tests', 'bank', 'board']
LEARN = ['home', 'u-1', 'v-1-1', 'ex-1-1', 'ws-1-1', 'tests', 'test', 'final', 'checkpoint', 'map', 'profile', 'bank', 'board', 'cert', 'settings', 'words']
SCREENS = {'home': 4.5, 'u-1': 3, 'ws-1-1': 3, 'tests': 3, 'test': 2, 'final': 3, 'checkpoint': 3, 'bank': 3, 'settings': 2, 'cert': 2.5, 'profile': 5}   # how long a page may be on a phone; the owner had to scroll 9 to 41 screens (29 Dec 2026)
PRIM = ['home', 'u-1', 'v-1-1', 'ex-1-1', 'words', 'tests']
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    for w, dark in [(320, False), (360, True), (390, False)]:
        ctx = b.new_context(viewport={'width': w, 'height': 760}, is_mobile=True, has_touch=True, reduced_motion='reduce')
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
        if dark: pg.evaluate("AtomicTheme.setMode('dark')")
        def run(tag, routes):
            for r in routes:
                pg.evaluate(f"location.hash='{r}'"); pg.wait_for_timeout(700)
                if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(500); pg.evaluate(f"location.hash='{r}'"); pg.wait_for_timeout(700)
                bad = pg.evaluate(CHECK); LONG = pg.evaluate("document.querySelector('.foot').getBoundingClientRect().top + scrollY")
                if r == 'settings': pg.evaluate("document.querySelectorAll('#main details').forEach(d => { d.open = true; })"); bad += pg.evaluate(CHECK)   # what the closed parts hold
                ok(not bad, f'M {w}px {"dark" if dark else "light"} {tag} #{r} fits the phone' + (': ' + '; '.join(bad) if bad else ''))
                if w == 390 and (tag, r) != ('guest', 'home'): n = round(LONG / 760, 1); ok(n <= SCREENS.get(r, 4), f'M {tag} #{r} is {n} screens long, at most {SCREENS.get(r, 4)} (ONE-SCREEN-01)')
        run('guest', GUEST)
        ok(pg.is_visible('#signUpLink') and pg.evaluate("document.querySelector('#signUpLink').getBoundingClientRect().right <= document.documentElement.clientWidth"), f'M {w}px Guest header shows Log in and Sign up in full')
        if dark: pg.evaluate("AtomicTheme.setMode('dark')")
        ok(pg.evaluate("getComputedStyle(document.querySelector('.menu-btn svg path')).stroke === getComputedStyle(document.querySelector('.menu-btn')).color"), f'M {w}px {"dark" if dark else "light"} The menu sign has the colour of its button text')
        pg.click('.menu-btn'); pg.wait_for_timeout(200)
        ok(pg.is_visible('.mainnav .navmode'), f'M {w}px The light/dark switch is in the phone menu')
        pg.click('.menu-btn')
        signup(pg); unlock(pg)
        if dark: pg.evaluate("AtomicTheme.setMode('dark')")
        run('learner', LEARN)
        # the practice room: what a check says stands above the bar with Back and Next (WORDS-HIDDEN-01)
        pg.evaluate("(async()=>{ Backend.devTester(Core.cur().id); await Core.boot(Core.C); location.hash='ex-1-1'; })()"); pg.wait_for_selector('.froom .fcard .opt'); pg.wait_for_timeout(500)
        r = pg.evaluate("""async () => { const c = document.querySelector('.froom .fcard'), y = q => c.querySelector(q) ? c.querySelector(q).getBoundingClientRect() : document.querySelector(q).getBoundingClientRect(); c.querySelectorAll('.opt')[1].click();
          [...c.querySelectorAll('button')].find(x => /^Check/.test(x.textContent.trim())).click(); await new Promise(r => setTimeout(r, 700)); return ['height', 'bottom', 'top'].map(k => Math.round(y('.fb')[k])).concat(Math.round(y('.ffoot').top)); }""")
        ok(r[0] > 30 and (r[1] <= r[3] + 1 or r[0] > r[3] - 40 and -20 <= r[2] <= 60), f'M {w}px The words after a check stand above the bar of the practice room, or begin at the top when they are longer than the screen {r}')
        pg.evaluate("Backend.devMultiStage(Core.cur().id); Core.S.multiStage = true")   # one stage per learner: this test also checks Stage 3 screens, as a tester
        pg.evaluate("location.hash='checkout-3'"); pg.wait_for_timeout(700)
        if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(700)   # the practice room asks before letting a learner leave
        pg.click('#payBtn'); pg.wait_for_function("Core.STAGE===3", timeout=8000); pg.wait_for_timeout(700); unlock(pg)
        run('stage 3', PRIM)
        # a number box: the keypad of a phone has no minus, no fraction bar and no space (PHONE-MINUS-01); a cell of a test may want a word
        pg.evaluate("""() => { document.querySelectorAll('.storyov').forEach(x => x.remove()); const m = document.querySelector('#main'); m.innerHTML = '<section class="card"><div id="kq" class="qcard"></div></section>';
          for (const q of [{ id: 'k1', type: 'num', prompt: '1 − 2 1/2 = ?', unit: 'cm', units: ['cm', 'm'] }, { id: 'k2', type: 'table', prompt: 'Fill in.', head: ['n', 'value'], rows: [['1', { blank: true }], ['2', { ans: -4 }]] }]) {
            const d = document.createElement('div'); d.id = q.id; document.querySelector('#kq').append(d); QE.renderBody(q, d, { seed: 'x', onChange() { } }); } }""")
        pg.tap('#k1 .numin')
        for key, then in (('minus', '1'), ('space', '1'), ('fraction bar', '2')): pg.tap(f'#k1 .signs [aria-label="{key}"]'); pg.keyboard.type(then)
        pg.tap('#k2 tr:last-child input'); pg.tap('#k2 .signs [aria-label="minus"]'); pg.keyboard.type('4')
        got = [pg.input_value('#k1 .numin'), pg.input_value('#k2 tr:last-child input'), *pg.eval_on_selector_all('#k2 input', 'l => l.map(i => i.inputMode)')]; bad = pg.evaluate(CHECK)
        ok(got == ['-1 1/2', '-4', 'text', 'decimal'] and not bad, f'M {w}px Minus, fraction bar and space can be typed beside a number keypad; a cell of a test takes words ({got} {bad})')
        ctx.close()
    # tablets and laptops: the header has the longest menu for a guest who opened a lesson, and other languages are longer still
    for lang in ('en', 'vi', 'ar'):
        ctx = b.new_context(viewport={'width': 1366, 'height': 768}); pg = ctx.new_page(); pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
        pg.evaluate(f"localStorage.setItem('camday.lang', '{lang}')"); pg.goto(BASE + '#u-1'); pg.reload(); pg.wait_for_selector('#signUpLink'); pg.wait_for_timeout(900)
        for w in (1024, 1080, 1180, 1280, 1366, 1440, 1536):
            pg.set_viewport_size({'width': 400, 'height': 768}); pg.wait_for_timeout(120); pg.set_viewport_size({'width': w, 'height': 768}); pg.wait_for_timeout(400)   # from the width of a phone: the long logo comes a moment after the window has grown (LOGO-LATE-01)
            r = pg.evaluate("[document.querySelector('#signUpLink').getBoundingClientRect().right, document.documentElement.scrollWidth, ['.mainnav', '.menu-btn'].filter(q => document.querySelector(q).offsetWidth).length]")
            ok(r[0] <= w and r[1] <= w and r[2] == 1, f'T {w}px {lang}: Sign up is in full and the menu or its button shows ({r})')
        ctx.close()
    ok(not errs, 'M9 No page errors' + (': ' + errs[0][:120] if errs else ''))
    b.close()
print(f"{sum(1 for l in LOG if l.startswith('PASS'))}/{len(LOG)} passed")
raise SystemExit(any(l.startswith('FAIL') for l in LOG))
