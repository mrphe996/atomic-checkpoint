"""\"Watch this part again\" goes back to where the question is explained, plays up to the question and stops there, with the answer as it was typed (REWATCH-ZERO-01, Codex 25 Dec 2026).
"From the start" is a button of its own. tests/study-core.test.mjs has the parts of all 5,254 questions; here the page itself, with a stand-in film.
Also the words of the film: the line of the reading that stands on the picture (ESL 8 6.7), and the questions that may be skipped: the words that answer them open once the learner has answered, skipped or passed them.
Start the preview first: node tools/write-config.mjs && node tools/dev-server.mjs &   then: python3 tests/e2e_rewatch.py   (PHONE=1 for a phone)"""
import os, sys, json, re
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
SIGNUP = re.search(r'^SIGNUP = "(.*)"$', open(os.path.join(ROOT, 'tests/e2e_redo.py')).read(), re.M).group(1).replace('redo@', 'again@')
def sec(c, l): return next(s for s in json.load(open(f"{ROOT}/web/content/stage{c}-unit{int(l.split('.')[0]):02d}.json"))['sections'] if s['id'] == l)
DO = "(async ([s, u]) => { if (Core.STAGE !== s) await Core.switchStage(s); await Core.switchUnit(u); })"
done = {'done': True, 'ok': True, 'tries': 1}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required']); phone = os.environ.get('PHONE') == '1'
    x = b.new_context(viewport={'width': 390, 'height': 844} if phone else {'width': 1280, 'height': 900}, is_mobile=phone, has_touch=phone); pg = fakevideo(nostory(x.new_page())); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore'); pg.evaluate(SIGNUP); pg.wait_for_timeout(1500); pg.evaluate("Core.flush && Core.flush()"); pg.goto(BASE + '#home'); pg.wait_for_function('window.Core && Core.C && Core.cur()'); pg.wait_for_timeout(500)   # from here on the page may be loaded again
    def show(l): pg.evaluate("location.hash='#x'"); pg.wait_for_timeout(80); pg.evaluate(f"location.hash='#vw-{l.replace('.', '-')}'"); pg.wait_for_selector('.player video'); pg.wait_for_function("document.querySelector('.player video').readyState >= 1", timeout=20000); pg.wait_for_timeout(250)
    def opened(c, l, video=None):
        pg.evaluate(DO, [c, int(l.split('.')[0])]); pg.evaluate("([id, v]) => { const st = Core.cur(); if (v) st.video[id] = v; else delete st.video[id]; Core.persist(); }", [l, video]); show(l)
    at = lambda: pg.evaluate("document.querySelector('.player video').currentTime"); paused = lambda: pg.evaluate("document.querySelector('.player video').paused")
    def to(t): pg.evaluate("t => { const v = document.querySelector('.player video'); v.muted = true; v.currentTime = t; if (v.paused) v.play(); }", t)
    AGAIN, START, Q = '.qlayer button:has-text("Watch this part again")', '.qlayer button:has-text("From the start")', '.qlayer .stop:not(.excard)'
    def before(s, k): return {'pos': s['lv']['times'][s['stops'][k]['id']], 'stops': {z['id']: done for z in s['stops'][:k]}}
    # ESL 6 lesson 1.3, the question at 511.06 s: it used to start the film again from 0:00
    s = sec(26, '1.3'); T = s['lv']['times']['1.3-k7']; opened(26, '1.3', before(s, 6)); pg.wait_for_selector(Q); pg.click('.qlayer .opt >> nth=1'); chosen = pg.evaluate("Core.vstate(Core.cur(), '1.3').stops['1.3-k7'].resp")
    pg.click(AGAIN); pg.wait_for_timeout(300); a = at(); part = pg.evaluate("StudyCore.filmPart(Core.sec('1.3').lv, '1.3-k7')")
    ok(abs(a - part[0]) < 1.5 and 400 < a < T - 12 and not paused() and not pg.locator(Q).count(), f'ESL 6 1.3: from the question at {T} back to {a:.1f} s, where that part begins, and it plays')
    to(T - .8); pg.wait_for_selector(Q, timeout=8000); pg.wait_for_timeout(200)
    ok(abs(at() - T) < .2 and paused() and pg.evaluate("Core.vstate(Core.cur(), '1.3').stops['1.3-k7'].resp") == chosen and pg.locator('.qlayer .opt.sel').count() == 1, f'up to the question, where it stops; the answer chosen before is still chosen ({at():.2f} s)')
    pg.click(START); pg.wait_for_timeout(300); ok(at() < 2 and not paused(), f'"From the start" is a button of its own ({at():.1f} s)')
    # a number typed in Maths 8
    s = sec(18, '1.1'); k = next(i for i, z in enumerate(s['stops']) if i and z['q']['type'] == 'num'); q = s['stops'][k]; T = s['lv']['times'][q['id']]; opened(18, '1.1', before(s, k)); pg.wait_for_selector(Q); box = pg.locator('.qlayer input').first; box.fill('17'); pg.click(AGAIN); pg.wait_for_timeout(300); a = at(); part = pg.evaluate("id => StudyCore.filmPart(Core.sec('1.1').lv, id)", q['id'])
    to(part[1] - .7); pg.wait_for_selector(Q, timeout=8000); pg.wait_for_timeout(200); ok(abs(a - part[0]) < 1.5 and a > 0 and pg.locator('.qlayer input').first.input_value() == '17' and abs(at() - T) < .2, f'Maths 8 1.1: {T} → {a:.1f} s → {at():.1f} s, the number typed is still there')
    # a part with an end of its own: the ten seconds that say where the Sahara is, then straight to the question
    s = sec(24, '2.2'); q = s['stops'][1]; T = s['lv']['times'][q['id']]; opened(24, '2.2', before(s, 1)); pg.wait_for_selector(Q); pg.click(AGAIN); pg.wait_for_timeout(200); a = at(); fr, end = s['lv']['rev'][q['id']]; to(end - .6); pg.wait_for_selector(Q, timeout=8000); pg.wait_for_timeout(200)
    ok(abs(a - fr) < 1.5 and abs(at() - T) < .2 and paused(), f'ESL 4 2.2: only {fr}-{end} s is shown again, then the question at {T} ({at():.1f} s)')
    # a finished lesson: the same button, and the question comes back with what was typed; "Close & keep watching" goes on from there
    s = sec(18, '1.1'); T = s['lv']['times'][s['stops'][k]['id']]; opened(18, '1.1', {'pos': 5, 'completed': True, 'stops': {z['id']: done for z in s['stops']}}); pg.click(f'.track .mk >> nth={k}'); pg.wait_for_selector(Q); pg.locator('.qlayer input').first.fill('23'); pg.click(AGAIN); pg.wait_for_timeout(250); a = at(); part = pg.evaluate("id => StudyCore.filmPart(Core.sec('1.1').lv, id)", s['stops'][k]['id']); to(part[1] - .6); pg.wait_for_selector(Q, timeout=8000); pg.wait_for_timeout(200)
    v = pg.locator('.qlayer input').first.input_value(); t1 = at(); pg.click('.qlayer button:has-text("Close & keep watching")'); pg.wait_for_timeout(900); ok(abs(a - part[0]) < 1.5 and v == '23' and abs(t1 - T) < .2 and at() > T and not pg.locator(Q).count(), f'finished lesson: {a:.1f} s → the question at {t1:.1f} s with "{v}" in the box → on to {at():.1f} s')
    # while a part is shown again, another place is chosen: a later question mark, or a line of the words. The part is over; the film goes on from there and does not jump back (independent check, 25 Dec 2026)
    s = sec(26, '1.3'); T = s['lv']['times']; I = [z['id'] for z in s['stops']]; fin = {'pos': 5, 'completed': True, 'stops': {z: done for z in I}}; opened(26, '1.3', fin); pg.click('.track .mk >> nth=4'); pg.wait_for_selector(Q); pg.click(AGAIN); pg.wait_for_timeout(300)
    pg.click('.track .mk >> nth=6'); pg.wait_for_selector(Q); pg.click('.qlayer button:has-text("Close & keep watching")'); pg.wait_for_timeout(900); ok(at() > T[I[6]] - .1 and not paused() and not pg.locator(Q).count(), f'a part again, then the mark of question 7, closed: on from {T[I[6]]} s ({at():.1f} s)')
    opened(26, '1.3', fin); pg.click('.track .mk >> nth=1'); pg.wait_for_selector(Q); pg.click(AGAIN); pg.wait_for_timeout(300); pg.locator('.side .tabs button', has_text='Transcript').click(); pg.locator('.side .trans p').last.click(); pg.wait_for_timeout(500); t1 = at(); ok(t1 > T[I[1]] + 60 and not pg.locator(Q).count(), f'a part again, then the last line of the words: the film is there ({t1:.1f} s)'); pg.locator('.side .tabs button', has_text='Chapters').click()
    opened(26, '1.3', fin); pg.click('.track .mk >> nth=1'); pg.wait_for_selector(Q); pg.click(AGAIN); pg.wait_for_timeout(300); a = at(); pg.focus('.track'); pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(200); t1 = at(); to(T[I[1]] - .6); pg.wait_for_selector(Q, timeout=8000); ok(t1 > a + 4 and abs(at() - T[I[1]]) < .2, 'five seconds on with the arrow key stay inside the part: its question comes back')
    # a question mark further on the bar, not open yet: it leads to the next open question (it swallowed the click: Codex, seven films that needed a second click)
    s = sec(5, '3.1'); T = s['lv']['times']; opened(5, '3.1', {'pos': 0, 'stops': {}}); pg.locator('.track .mk').last.click(); pg.wait_for_selector(Q, timeout=5000); ok(abs(at() - T[s['stops'][0]['id']]) < .2, f'the last question mark pressed first: the film goes to question 1 at {at():.1f} s')
    # the first question of a film without chapters: its part is the start, one button is enough
    s = sec(18, '1.1'); opened(18, '1.1', before(s, 0)); pg.wait_for_selector(Q); ok(pg.locator(AGAIN).count() == 1 and pg.locator(START).count() == 0, 'first question of a film without chapters: one button')
    # the line of the reading that a question needs stands in the words too, before the question and without its answer
    words = lambda: (pg.locator('.side .tabs button', has_text='Transcript').click(), pg.locator('.side .trans p').all_inner_texts())[1]
    opened(28, '6.7', {'pos': 0, 'stops': {}}); w = words(); i = [n for n, z in enumerate(w) if 'On the screen' in z]; pg.locator('.side .tabs button', has_text='Chapters').click(); pg.locator('.chap.stopq').first.click(); pg.wait_for_selector(Q); pg.click(AGAIN); pg.wait_for_timeout(1200); a = at()
    ok(len(i) == 1 and 'I live in Bac Kan' in w[i[0]] and not any('answer is' in z for z in w) and 24 < a < 27 and pg.locator('.player .fnote').is_visible(), f'ESL 8 6.7: straight to question 1 from Chapters, then the part again: Lan\'s line is on the picture at {a:.1f} s and in the words ({w[i[0]] if i else "missing"})')
    # the questions that may be skipped
    n = 0; bad = []
    for c, l in ((12, '4.1'), (12, '9.2'), (12, '13.1'), (22, '4.5'), (22, '6.2'), (22, '7.4'), (24, '8.4')):
        s = sec(c, l); T = s['lv']['times']
        for cd in [z for z in s['cards'] if z.get('was')]:
            n += 1; t = cd['t']; st = {'pos': 0, 'stops': {z['id']: done for z in s['stops'] if T[z['id']] < t}}; tag = f'course {c} {l} at {t}'
            has = lambda: any(int(z.split(':')[0]) * 60 + int(z.split(':')[1][:2]) > t for z in words())   # a line after the question is on show
            opened(c, l, st); h0 = has(); to(max(0, t - .6)); pg.wait_for_selector('.qlayer .excard', timeout=8000); h1 = has(); pg.click('#cardGo'); pg.wait_for_timeout(250); h2 = has()   # skipped
            opened(c, l, st); pg.evaluate("document.querySelector('.player video').playbackRate = 2"); to(max(0, t - 1.2)); pg.wait_for_selector('.qlayer .excard', timeout=8000); pg.evaluate("Core.flush && Core.flush()"); pg.reload(); pg.wait_for_function('window.Core && Core.C && Core.cur()'); pg.wait_for_timeout(700); pg.evaluate(DO, [c, int(l.split('.')[0])]); show(l); h3 = has()   # at double speed, then the page loaded again while the card is open
            to(t + 1.6); pg.wait_for_timeout(500); h4 = has()   # moved past it
            if [h0, h1, h2, h3, h4] != [False, False, True, False, True]: bad.append((tag, h0, h1, h2, h3, h4))
    ok(n == 9 and not bad, f'{n} questions that may be skipped: the words that answer them wait until they are skipped or passed, and never for good {bad}')
    # a browser that has no full screen for a lesson (iPhone): the page does it itself, and the page after Back can be scrolled (FS-BACK-01)
    opened(12, '4.1', {'pos': 0, 'stops': {}}); pg.evaluate("Element.prototype.requestFullscreen = Element.prototype.webkitRequestFullscreen = undefined"); HOLD = "[!!document.querySelector('.pwrap.fakefs'), getComputedStyle(document.body).overflowY]"
    pg.click('.ctrl [aria-label="Full screen"]'); a = pg.evaluate(HOLD); pg.evaluate("location.hash='#home'"); pg.wait_for_timeout(700); z = pg.evaluate(HOLD); ok(a == [True, 'hidden'] and not z[0] and z[1] != 'hidden', f'left with Back in the page\'s own full screen: the next page scrolls {a} {z}')
    ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
