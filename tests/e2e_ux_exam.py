"""The exam room under a finger, with the keyboard of the device open, and when something goes wrong (UX-EXAM-01, 1 Jan 2027). One browser. What was broken and must stay repaired:
K  a press on the middle of a key of the maths keypad went to the key below it: ")" wrote a square root
F  a field reached with Shift+Tab stood behind the bar of the clock
T  the calculator had no way out with Escape, and in a low window its Close stood above the screen; an open tool lay on the clock of an iPad held upright; the focus got lost; parts of the list were 28 px small
H  a hand-in that failed stopped the clock: it showed a wrong time and the paper was never handed in at 0:00
A  a number or a table that was typed and taken away again still counted as answered
L  the button of an exam recording said Pause, but it ends the recording and the next press costs the second play
C  the names of two competitions could not be read
X  Escape closed the calculator and left the full screen as well, and that counted as leaving the exam
The papers are fixtures (tests/fixtures): no real paper and no private file is needed. Usage: BASE=http://localhost:8765/ python3 tests/e2e_ux_exam.py"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, 'tests'))
from playwright.sync_api import sync_playwright
from _nostory import nostory, at
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
def paper(pid): return json.loads(subprocess.run(['node', '-e', f"process.stdout.write(JSON.stringify(require('./shared/paper-core.js').parse(require('fs').readFileSync('tests/fixtures/{pid}.paper.txt', 'utf8'))))"], cwd=ROOT, check=True, capture_output=True, text=True).stdout)
P = {x: paper(x) for x in ('mat8-zz-p1', 'sci7-zz-p1')}
CARDS = [{**{k: x[k] for k in ('id', 'subject', 'level', 'stage', 'number', 'title', 'minutes', 'max')}, 'set_code': x['set']} for x in P.values()]
SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 200"><rect width="300" height="200" fill="#8CC5A0"/></svg>'
BOX = "s => { const e = document.querySelector(s); if (!e || !e.checkVisibility()) return null; const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom].map(Math.round); }"
SHUT = "() => { const c = document.querySelector('#calcClose'); if (c) c.click(); document.querySelector('#pcDrawer').hidden = true; }"
FOCUS = "() => { const a = document.activeElement; return a === document.body ? '' : '#' + a.id; }"
# what a finger meets: each control of a box in the middle of the screen, its middle and 21 px around it
SMALL = """([root, sel]) => [...document.querySelectorAll(root + ' :is(' + sel + ')')].filter(e => e.checkVisibility() && !e.disabled).flatMap(e => { e.scrollIntoView({ block: 'center', behavior: 'instant' }); const r = e.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
  const on = (a, b) => { const t = document.elementFromPoint(a, b); return !!t && (t === e || e.contains(t)); }, good = on(x, y) && (r.height >= 43.5 || on(x, y - 21) && on(x, y + 21)) && (r.width >= 43.5 || on(x - 21, y) && on(x + 21, y)); return good ? [] : [`${e.getAttribute('aria-label') || e.innerText} ${Math.round(r.width)} × ${Math.round(r.height)}`]; })"""
def open_page(b, w, h, stage):
    pg = nostory(b.new_context(viewport={'width': w, 'height': h}, is_mobile=w < 700, has_touch=w < 1200, reduced_motion='reduce').new_page()); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.add_init_script("window.__esc = []; Object.defineProperty(navigator, 'keyboard', { value: { lock: k => { __esc.push(String(k)); return Promise.resolve(); }, unlock: () => __esc.push('off') } });")
    pg.route('**/content/demo/papers/index.json', lambda r: r.fulfill(json=CARDS)); pg.route('**/content/demo/papers/*-zz-p1.json', lambda r: r.fulfill(json=P[r.request.url.split('/')[-1][:-5]])); pg.route('**/media/papers/*-zz-p1/*', lambda r: r.fulfill(content_type='image/svg+xml', body=SVG))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core')
    pg.evaluate("(async () => { await Backend.signUp({ email: 'uxe@example.com', password: 'password123', name: 'Una Exam', birthYear: 2014, grade: 'Year 7', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); })()"); pg.wait_for_timeout(900); course(pg, stage)
    pg.evaluate("() => { const f = Backend.paper; Backend.paper = async (a, o) => { const x = await f.call(Backend, a, o); if (a === 'get') x.paper.calculator = true; return x; }; }"); return pg   # so that the paper has every tool
def course(pg, stage): pg.evaluate(f"(async () => {{ await Core.switchStage({stage}); await Core.switchUnit(1); }})()"); pg.wait_for_timeout(700)
def start(pg, route, room): pg.evaluate(f"location.hash='x';location.hash='{route}'"); pg.wait_for_selector('#startTest', timeout=15000); pg.click('#startTest'); pg.wait_for_selector(room, timeout=15000); pg.wait_for_timeout(400)
def size(pg, w, h): pg.set_viewport_size({'width': w, 'height': h}); pg.wait_for_timeout(250)
def tool(pg, t): pg.click('#pcTools'); pg.click('#' + t); pg.wait_for_timeout(150)
def left(pg): m = re.search(r'(\d+):(\d\d)', pg.inner_text('#examClock')); return int(m[1]) * 60 + int(m[2])
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w, h in ((390, 844), (820, 1180), (1280, 800)):
        pg = open_page(b, w, h, 18); tag = f'{w} px'; start(pg, 'pcx-mat8-zz-p1', '#pcSheet'); pad = at(pg, '.mkpad')
        wrong = pg.evaluate("""() => [...document.querySelectorAll('.mkey')].filter(k => k.checkVisibility()).flatMap(k => { k.scrollIntoView({ block: 'center', behavior: 'instant' }); const r = k.getBoundingClientRect(), t = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2), g = t && t.closest('button'); return g === k ? [] : [k.getAttribute('aria-label') + ' → ' + (g && g.getAttribute('aria-label'))]; })""")
        k = pad.locator('[aria-label=")"]'); k.scroll_into_view_if_needed(); r = k.bounding_box(); pg.mouse.click(r['x'] + r['width'] / 2, r['y'] + r['height'] / 2); pg.wait_for_timeout(150); said = pad.evaluate("e => e.parentElement.querySelector('.mqf').innerText")
        ok(not wrong and ')' in said and 'root' not in said, f'[{tag}] K1 Every key of the maths keypad gets the press on its middle, and ")" writes a bracket, not a root {wrong[:4]}')
        pg.evaluate("document.querySelectorAll('#pcSheet .mkey[aria-label=clear]').forEach(k => k.click())"); cell = at(pg, '#pcSheet .cellin'); n = lambda: pg.inner_text('.exprog').split()[0]; cell.fill('5'); one = n(); cell.fill(''); tool(pg, 'pcNav')
        ok([one, n(), pg.inner_text('.pcnavsum b'), pg.locator('.pcnavq .ans').count()] == ['1', '0', '0', 0], f'[{tag}] A1 A box of a table that was filled and emptied is not answered, in the bar and in the list of questions'); pg.keyboard.press('Escape')
        if w < 1200:
            bad = []
            for n in range(max(1, pg.locator('nav.fqs .fq').count())):
                if pg.locator('nav.fqs .fq').count(): pg.locator('nav.fqs .fq').nth(n).click(); pg.wait_for_timeout(80)
                bad += pg.evaluate(SMALL, ['#pcSheet', '.pcsave,.mv,.mkey'])
            ok(not bad, f'[{tag}] K2 "Save for later", the arrows of an order and the keys have 44 px for a finger {bad[:4]}')
        # back with Shift+Tab from the end of the paper: no step ends behind the bar
        pg.evaluate("() => { const l = [...document.querySelectorAll('#pcSheet button')].filter(x => x.checkVisibility()); l[l.length - 1].focus(); }"); bad = []
        for n in range(60):
            pg.keyboard.press('Shift+Tab'); x = pg.evaluate("() => { const a = document.activeElement, r = a.getBoundingClientRect(), b = document.querySelector('#sub').getBoundingClientRect(); return !a.closest('#pcSheet') ? 'out' : r.top < b.bottom - 1 && r.height < innerHeight / 2 ? `${a.getAttribute('aria-label') || a.innerText || a.className} at ${Math.round(r.top)}` : ''; }")
            if x == 'out': break
            if x: bad.append(x)
        ok(n > 20 and not bad, f'[{tag}] F1 {n} steps back with Shift+Tab: the focused field is never behind the bar {bad[:4]}')
        # the tools, also in the window that the keyboard of the device leaves
        for x, y in {390: ((390, 844), (390, 430), (844, 390)), 820: ((820, 1180), (1180, 420)), 1280: ((1280, 800), (1093, 500))}[w]:
            size(pg, x, y); bad = []
            for t, sel, shut in (('pcCalcBtn', '#pcCalc', '#calcClose'), ('pcNav', '#pcDrawer', '.pcdhead button'), ('pcNotes', '#pcDrawer', '.pcdhead button')):
                low = y < 500 and x != 844; pg.evaluate(f'scrollTo(0, {200 if low else 0})'); tool(pg, t); q, bar = pg.evaluate(BOX, sel), pg.evaluate(BOX, '#sub')   # in a low window the page is scrolled to the field
                if q[0] < 0 or q[1] < bar[3] or q[2] > x or q[3] > y: bad.append(f'{t} at {q}, the bar ends at {bar[3]}')
                if w < 1200 and not (low or x == 844): bad += pg.evaluate(SMALL, [sel, 'button'])
                try: pg.click(f'{sel} {shut}' if t != 'pcCalcBtn' else shut, timeout=3000)
                except Exception: bad.append(t + ': Close cannot be pressed'); pg.evaluate(SHUT)
                pg.evaluate(FOCUS) == '#pcTools' or bad.append(f'{t}: Close loses the focus'); tool(pg, t); pg.wait_for_timeout(100); pg.evaluate(FOCUS) or bad.append(t + ' opens without the focus')
                if t == 'pcCalcBtn': pg.keyboard.press('7'); pg.keyboard.press('Escape'); pg.inner_text('.calcexpr').strip() and bad.append('Escape does not clear the calculation'); pg.evaluate(BOX, sel) or bad.append('Escape closed the calculator with a calculation in it')
                pg.keyboard.press('Escape'); pg.evaluate(BOX, sel) and bad.append(t + ': Escape does not close it'); pg.evaluate(FOCUS) == '#pcTools' or bad.append(f'{t}: Escape loses the focus'); pg.evaluate(SHUT)
            ok(not bad, f'[{tag}] T1 {x} × {y}: every tool is whole on the screen and under the bar of the clock, Close and Escape shut it, the focus goes back to Tools {bad[:4]}')
        size(pg, w, h)
        if w == 390:   # the drawer is scrolled: its head covers what passes under it
            tool(pg, 'pcNotes'); size(pg, 390, 430); top = pg.evaluate("() => { const d = document.querySelector('#pcDrawer'), r = d.getBoundingClientRect(); d.scrollTop = 40; const t = document.elementFromPoint(r.left + 60, r.top + 6); return [d.scrollTop > 0, !!t && !!t.closest('.pcdhead')]; }"); ok(top == [True, True], f'[{tag}] T2 A drawer that is scrolled shows nothing above its head {top}'); pg.keyboard.press('Escape'); size(pg, w, h)
            tool(pg, 'pcWords'); pg.fill('#pcWordIn', 'mean'); pg.press('#pcWordIn', 'Enter'); f = pg.evaluate(FOCUS); pg.keyboard.type('range'); pg.keyboard.press('Enter'); ok(f == '#pcWordIn' and pg.locator('#pcDrawer .pcwords li').count() == 2, f'[{tag}] T3 Two words to learn can be typed one after the other ({f})'); pg.keyboard.press('Escape')
        if w == 1280:   # leaving the full screen counts only where the browser lets the room keep Escape for its own windows: in Safari and Firefox one press too many ends the full screen (ESC-LEAVE-02)
            def gone(): pg.wait_for_timeout(2100); pg.evaluate('document.exitFullscreen()'); pg.wait_for_timeout(250); n = pg.locator('.leavewarn').count(); n and pg.click('#backToExam'); return n
            a = gone(); pg.evaluate('delete navigator.keyboard.lock'); x = [a, gone()]; ok(x == [1, 0], f'[{tag}] X2 The end of the full screen counts as leaving the exam only where Escape can be kept {x}')
        pg.context.close()
    # a hand-in that does not arrive, in both exam rooms; then the time runs out
    pg = open_page(b, 390, 844, 7); pg.evaluate("() => { window.DOWN = true; const f = Backend.paper, g = Backend.submitTest; const no = () => { throw Object.assign(new Error('network'), { code: 'network' }); };\n      Backend.paper = async (a, o) => { if (a === 'submit' && DOWN) no(); const r = await f.call(Backend, a, o); if (a === 'start' && window.SHORT) r.deadline = Date.parse(r.now) + 9000; return r; }; Backend.submitTest = async o => { if (DOWN) no(); return g.call(Backend, o); }; }")
    def fails(btn):
        pg.click('#submitTest'); pg.click('.modal .btn.primary'); pg.wait_for_selector('.modal :text("try again")', timeout=15000); pg.wait_for_timeout(450); pg.click('.modal .btn.primary'); a = left(pg); pg.wait_for_timeout(2600); return a - left(pg)
    start(pg, 'pcx-sci7-zz-p1', '#pcSheet'); at(pg, '#pcSheet input').fill('flower'); d = fails('Hand in'); kept = at(pg, '#pcSheet input').input_value()
    ok(2 <= d <= 4 and kept == 'flower' and pg.locator('#pcPick').count() == 1, f'H1 Progress Check: after a hand-in that failed the clock goes on ({d} s in 2.6 s), the answer and "Save word" are there ({kept!r})')
    pg.evaluate('DOWN = false'); pg.click('#submitTest'); pg.click('.modal .btn.primary'); pg.wait_for_selector('#pcScore', timeout=15000); ok(pg.locator('#pcPick').count() == 0, 'H2 The second try is marked'); k = pg.evaluate('__esc'); ok((k[0] == 'Escape' or not pg.evaluate('!!document.documentElement.requestFullscreen')) and k[-1] == 'off', f'X1 In full screen Escape belongs to the windows of the exam room, from the start to the hand-in (ESC-LEAVE-01) {k}')
    pg.evaluate('DOWN = true; SHORT = true'); start(pg, 'pcx-sci7-zz-p1', '#pcSheet'); pg.click('#submitTest'); pg.click('.modal .btn.primary'); pg.wait_for_selector('.modal :text("try again")', timeout=9000); pg.evaluate('DOWN = false')
    try: pg.wait_for_selector('#pcScore', timeout=20000); own = True
    except Exception: own = False
    ok(own, 'H3 After a hand-in that failed the paper is still handed in by itself when the time is over')
    pg.evaluate('DOWN = true'); course(pg, 14); start(pg, 'test', '.exroom'); d = fails('Submit'); ok(2 <= d <= 4, f'H4 Unit Test with one question at a time: the clock goes on as well ({d} s in 2.6 s)')
    f = pg.locator('.exq .numin').first; f.fill('3'); one = pg.inner_text('.exprog'); f.fill(''); pg.click('#submitTest'); t = pg.inner_text('.modal'); ok(one.startswith('1 of 25') and pg.inner_text('.exprog').startswith('0 of 25') and '25 unanswered' in t and pg.locator('.navgrid .ans').count() == 0, f'A2 A number that was typed and deleted is unanswered in the bar, in the list and in the window before the hand-in'); pg.context.close()
    pg = open_page(b, 390, 844, 7); say = pg.evaluate("() => [() => true, null].map(allow => { const d = QE.listenDeck({ title: 'T', allow, play: () => Promise.resolve(true) }); document.body.append(d); d.setPlaying(true); return d.querySelector('.lstn-play').innerText.trim(); })"); ok(say == ['Stop', 'Pause'], f'L1 A recording in an exam says Stop, one in practice says Pause {say}'); pg.context.close()
    for theme in ('light', 'dark'):
        pg = open_page(b, 390, 844, 7); pg.evaluate(f"AtomicTheme.setMode('{theme}')"); pg.evaluate("location.hash='challenge'"); pg.wait_for_selector('.chfolder'); pg.wait_for_timeout(400)
        low = pg.evaluate("""() => { const rgb = c => c.match(/[\\d.]+/g).map(Number), L = c => [.2126, .7152, .0722].reduce((s, k, i) => s + k * (v => v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4)(c[i] / 255), 0);
          return [...document.querySelectorAll('.chfolder')].map(f => { const a = L(rgb(getComputedStyle(f.querySelector('.chft b')).color)), g = L(rgb(getComputedStyle(f).backgroundColor)); return Math.round((Math.max(a, g) + .05) / (Math.min(a, g) + .05) * 10) / 10; }); }"""); ok(len(low) == 5 and min(low) >= 4.5, f'C1 {theme}: the names of the five competitions can be read, contrast {low}'); pg.context.close()
    ok(not errs, f'E No page errors {errs[:3]}'); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)}/{len(LOG)} passed'); sys.exit(bool(bad))
