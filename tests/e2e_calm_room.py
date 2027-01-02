"""The practice room of Stages 7-9 (CALM-ROOM-01, 1 Jan 2027): a head with the number of required questions done, one yellow button at a time, the question beside its answer on a laptop and one under the other on a phone,
where Check stays in sight until the answer is done. Stages 1-6 keep their room. Usage: python3 tests/e2e_calm_room.py"""
import os, sys
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
YELLOW = "[...document.querySelectorAll('.froom button')].filter(b => b.checkVisibility() && !b.disabled && getComputedStyle(b).backgroundColor === 'rgb(255, 229, 85)').map(b => b.textContent.trim())"
BOX = "s => { const r = document.querySelector(s).getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)]; }"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    for tag, w, h in (('laptop', 1440, 900), ('iPad', 820, 1180), ('phone', 390, 844)):
        ctx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=w < 700, has_touch=w < 1200, reduced_motion='reduce'); pg = fakevideo(nostory(ctx.new_page())); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
        pg.evaluate("(async () => { await Backend.signUp({ email: 'calm@example.com', password: 'password123', name: 'Cal Room', birthYear: 2014, grade: 'Year 7', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); await Core.switchStage(7); await Core.switchUnit(1); location.hash = 'ex-1-1'; })()"); pg.wait_for_selector('.froom .fcard .opt'); pg.wait_for_timeout(500)
        say = lambda: pg.evaluate("document.querySelector('.ftitle small').textContent"); opt = lambda good: pg.click('.fcard .opt[data-oi="%d"]' % pg.evaluate("g => Core.sec('1.1').req[0].options.findIndex(o => !!o.ok === g)", good)); check = lambda: (pg.click('.fcard .qacts .primary'), pg.wait_for_timeout(400))
        n = pg.evaluate("Core.sec('1.1').req.length"); ok(say() == f'0 of {n} required questions done', f'C1 {tag}: the head counts the required questions ({say()})')
        ok(pg.evaluate(YELLOW) == ['Check answer'], f'C2 {tag}: Check is the one yellow button {pg.evaluate(YELLOW)}')
        ask, ans, chk = pg.evaluate(BOX, '.qask'), pg.evaluate(BOX, '.qans'), pg.evaluate(BOX, '.qacts .primary')
        ok((ans[0] > ask[2] and abs(ans[1] - ask[1]) < 2) if w > 1099 else ans[1] >= ask[3], f'C3 {tag}: the answer stands {"beside" if w > 1099 else "under"} the question {ask} {ans}')
        ok(chk[1] > 0 and chk[3] <= h, f'C4 {tag}: Check is on the first screen {chk}')
        opt(False); check(); x = pg.evaluate(BOX, '.fb'), pg.evaluate(BOX, '.qacts .primary'); ok(pg.evaluate(YELLOW) == ['Check again'] and x[0][1] >= x[1][3], f'C5 {tag}: after a wrong answer Check again is yellow and covers nothing of what is said {x}')
        opt(True); check(); ok(pg.evaluate(YELLOW) == ['Next'] and say() == f'1 of {n} required questions done', f'C6 {tag}: after the right one it is Next, and the head counts on {pg.evaluate(YELLOW)} {say()}')
        nx = pg.evaluate(BOX, '#nextQ'); ok(nx[3] <= h, f'C7 {tag}: Next is on the screen {nx}')
        i = pg.evaluate("Object.values(PracticeLevels.byLevel(Core.sec('1.1')))[0].findIndex(q => q.hint && q.type === 'mcq')"); pg.locator('.fqs .fq').nth(i).click(); pg.wait_for_timeout(300); pg.click('.fcard .hintbtn'); pg.wait_for_timeout(300)
        hint, bar = pg.evaluate(BOX, '.hintbox'), pg.evaluate(BOX, '.qacts'); ok(hint[1] >= 0 and hint[3] <= bar[1] + 1 and hint[3] <= h, f'C8 {tag}: a hint that is opened can be read, not under the bar {hint} {bar}')
        pg.evaluate("Backend.devMultiStage(Core.cur().id); Core.S.multiStage = true")
        for g in (5, 15, 26):   # Science, Mathematics, English: each subject has its own numbers for Stages 1-6
            pg.evaluate("location.hash = 'home'"); pg.wait_for_timeout(300)
            if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(400)
            pg.evaluate(f"(async () => {{ await Core.switchStage({g}); await Core.switchUnit(1); location.hash = 'ex-1-1'; }})()"); pg.wait_for_selector('.froom .fq'); pg.wait_for_timeout(500)
            ok(pg.evaluate("Core.STAGE") == g and pg.evaluate("!document.querySelector('.calm, .qask, .fband') && document.querySelector('.fq').textContent") == 'Q1', f'C9 {tag}: course {g} keeps its room')
        ctx.close()
    ok(not errs, f'C10 No page error {errs[:3]}'); b.close()
print(f'{sum(LOG)} passed, {len(LOG) - sum(LOG)} failed'); sys.exit(0 if all(LOG) else 1)
