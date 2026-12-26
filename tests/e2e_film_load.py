"""The lesson player while the film is on its way, when it does not come, and after "Try again" (PLAYER-STUCK-01, Codex 25 Dec 2026: the button said Pause at 0:00 for ever).
Second check of 25 Dec (PLAYER-SLOW-01): after 12 s (4 s here: with 1.2 s the first check came too late on a busy machine) it offers another try or the way back and goes on waiting; it says "playing" only when a picture moves; the
internet is named only when there was no answer; a late answer to an earlier request is not used, and leaving the lesson ends the request.
The gate is faked here (tests/test_media.mjs has its rules). Start the preview first, then: python3 tests/e2e_film_load.py"""
import json, os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; asked = []; mode = {'gate': 'slow'}
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
FILM = BASE + 'media/xpv/s4u06-guide.mp4'
def gate(route):
    asked.append(json.loads(route.request.post_data or '{}').get('f')); m = mode['gate']
    if m == 'slow': mode['held'] = route; return
    if m == 'down': return route.abort()
    if isinstance(m, int): return route.fulfill(status=m, content_type='application/json', headers={'Access-Control-Allow-Origin': '*'}, body='{"error":"no"}')
    if m == 'old': mode['gate'] = 'give'; return route.fulfill(status=200, content_type='application/json', headers={'Access-Control-Allow-Origin': '*'}, body=json.dumps({'url': 'https://bucket.test/old.mp4'}))
    if m == 'nofilm': return route.fulfill(status=200, content_type='application/json', headers={'Access-Control-Allow-Origin': '*'}, body=json.dumps({'url': 'https://bucket.test/slow.mp4'}))
    mode['n'] = mode.get('n', 0) + 1; route.fulfill(status=200, content_type='application/json', headers={'Access-Control-Allow-Origin': '*'}, body=json.dumps({'url': f"{FILM}?token=SECRET{mode['n']}"}))
UI = """(() => { const q = s => document.querySelector(s), v = q('.player video'); return { btn: q('.ctrl .pp').getAttribute('aria-label'), note: q('.vnote').hidden ? '' : q('.vnote').innerText.replace(/\\s+/g, ' '), big: !q('.bigplay').hidden, off: q('.track').classList.contains('off'), t: v.currentTime, dur: v.duration || 0, paused: v.paused }; })()"""
OPEN = """async g => { await Core.switchStage(g); Core.setGuestSec('1.1'); await Core.switchUnit(1); Core.startGuest(); location.hash = '#x'; location.hash = '#v-1-1'; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required']); pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('**/config.js*', lambda r: r.fulfill(status=200, content_type='text/javascript', body=r.fetch().text() + "\nwindow.ATOMIC_CONFIG.videoGate = 'https://gate.test/media'; window.ATOMIC_CONFIG.videoBase = 'https://bucket.test/';"))
    pg.route('https://gate.test/**', gate); pg.route('https://bucket.test/**', lambda r: None)   # the store never answers
    pg.add_init_script("{ const f = window.setTimeout; window.setTimeout = (g, ms, ...a) => f(g, ms === 12000 ? 4000 : ms, ...a); }")
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore'); pg.wait_for_timeout(500); pg.evaluate("Core.startGuest()")
    # on its way
    pg.evaluate(OPEN, 23); pg.wait_for_selector('.player video', state='attached'); pg.wait_for_timeout(400); u = pg.evaluate(UI)
    ok(asked[-1:] == ['e3/b1-1.mp4'] and u['btn'] == 'Play' and u['big'] and u['off'], f'before the film is there: Play, and the bar cannot be moved {u}')
    pg.click('.bigplay'); pg.wait_for_timeout(300); u = pg.evaluate(UI); ok(u['btn'] == 'Loading the film' and u['note'].startswith('Loading') and not u['big'], f'Play pressed too early: it says it is loading, not Pause {u}')
    pg.evaluate("Core.vstate(Core.cur(), '1.1').pos = 7"); pg.click('.track', force=True); pg.evaluate("document.querySelector('.track').focus()"); pg.keyboard.press('ArrowRight'); ok(pg.evaluate(UI)['t'] == 0, 'no jump before the length is known')
    # refused
    mode['gate'] = 400; gate(mode['held']); pg.wait_for_selector('#filmAgain'); u = pg.evaluate(UI); ok(u['btn'] == 'Play' and u['paused'] and 'did not load' in u['note'], f'a refused film says so {u}')
    ok(pg.evaluate("Core.vstate(Core.cur(), '1.1').pos") == 7, 'the saved place stays')
    n = len(asked); pg.click('#filmAgain'); pg.wait_for_timeout(400); ok(len(asked) == n + 1 and pg.locator('#filmAgain').count() == 1, 'Try again asks the gate again, and says so when it is refused again')
    ok('internet' in u['note'] and 'our side' in u['note'], 'a refusal is our fault, not the internet: ' + u['note'])
    def said(m, sel='#filmAgain'):
        mode['gate'] = m; pg.evaluate("location.hash = '#x'"); pg.wait_for_timeout(150); pg.evaluate("location.hash = '#v-1-1'"); pg.wait_for_selector('.vnote ' + sel); return pg.evaluate(UI)['note']
    r = {m: said(m) for m in (401, 500, 'down')}; ok('our side' in r[401] and 'our side' in r[500] and 'Check the internet' in r['down'] and 'our side' not in r['down'], f'a visitor on an open topic: no login asked for, and the internet only when there is no answer {r}')
    ok(pg.locator('#filmBack').get_attribute('href') == '#u-1' and pg.locator('#filmBack').is_visible(), 'the way back to the lessons stands beside it')
    pg.set_viewport_size({'width': 390, 'height': 844}); pg.wait_for_timeout(200); r = pg.evaluate("(() => { const a = document.querySelector('.vnote').getBoundingClientRect(), b = document.querySelector('.player').getBoundingClientRect(); return [a.left >= b.left, a.right <= b.right, a.top >= b.top, a.bottom <= b.bottom]; })()"); ok(all(r), f'on a phone the message and its buttons fit on the picture {r}'); pg.set_viewport_size({'width': 1280, 'height': 720})
    # slow: the gate does not answer, then the film does not come
    mode['gate'] = 'slow'; pg.evaluate("location.hash = '#x'"); pg.wait_for_timeout(150); pg.evaluate("location.hash = '#v-1-1'"); pg.wait_for_timeout(500); a = pg.evaluate(UI)['note']; pg.wait_for_selector('.vnote #filmAgain'); u = pg.evaluate(UI)
    ok(not a and u['note'].startswith('The film is slow') and not u['big'], f'no answer from the gate for 12 s: wait, try again or go back {u}')
    old = mode['held']; mode['gate'] = 'nofilm'; pg.click('#filmAgain'); pg.wait_for_timeout(300); src = pg.evaluate("document.querySelector('.player video').src"); mode['gate'] = 'give'
    try: gate(old)
    except Exception: pass   # the page has given this request up
    pg.wait_for_timeout(400); ok(src.endswith('slow.mp4') and pg.evaluate("document.querySelector('.player video').src") == src, 'the late answer to the first request is not used')
    u = pg.evaluate(UI); ok(u['btn'] == 'Loading the film' and u['note'].startswith('Loading'), f'the link is there and no picture yet: Loading, not Pause {u}')
    pg.wait_for_function("document.querySelector('.vnote').innerText.startsWith('The film is slow')", timeout=20000); u = pg.evaluate(UI); ok(u['note'].startswith('The film is slow') and u['btn'] == 'Loading the film', f'no picture for 12 s: it says so and goes on waiting {u}')
    mode['gate'] = 'slow'; pg.click('#filmAgain'); pg.wait_for_timeout(200); fails = []; pg.on('requestfailed', lambda q: fails.append(q.url)); pg.click('#filmBack'); pg.wait_for_function("location.hash === '#u-1'"); pg.wait_for_timeout(400)
    ok(any('gate.test' in x for x in fails), f'leaving the lesson ends the request {fails}'); mode['gate'] = 400; pg.evaluate("location.hash = '#v-1-1'"); pg.wait_for_selector('#filmAgain')
    # there
    mode['gate'] = 'give'; pg.click('#filmAgain'); pg.wait_for_function("document.querySelector('.ctrl .pp').getAttribute('aria-label') === 'Pause'", timeout=15000); u = pg.evaluate(UI); ok(u['btn'] == 'Pause' and not u['note'] and not u['off'] and u['dur'] > 1, f'then it plays {u}')
    # the link runs out while the film plays: Chrome has already stopped it when it says "error", and says "pause" after that; with the new link it goes on by itself from the same place. A film that was stopped stays stopped
    def ends(plays=False):
        dead = mode['n']; pg.route(f'{FILM}?token=SECRET{dead}', lambda r: r.fulfill(status=400, headers={'Access-Control-Allow-Origin': '*'}, body='{"error":"jwt expired"}')); pg.evaluate("(() => { const v = document.querySelector('.player video'); v.pause(); v.dispatchEvent(new Event('error')); })()"); pg.wait_for_function(f"document.querySelector('.player video').src.endsWith('SECRET{dead + 1}') && document.querySelector('.player video').duration > 1", timeout=20000); pg.wait_for_timeout(700)
        if plays:
            try: pg.wait_for_function("document.querySelector('.ctrl .pp').getAttribute('aria-label') === 'Pause'", timeout=15000)   # beside another browser the first picture can take longer than 0.7 s
            except Exception: pass   # the check says what stands there instead
        return pg.evaluate(UI)
    t = u['t']; u = ends(True); ok(u['btn'] == 'Pause' and u['t'] >= t and not u['note'], f'the link runs out at {t:.1f} s while the film plays: it goes on by itself {u}'); pg.click('.ctrl .pp'); pg.wait_for_timeout(200); u = ends(); ok(u['paused'] and u['btn'] == 'Play', f'a film that was stopped stays stopped {u}')
    pg.click('.ctrl .pp'); pg.wait_for_function("document.querySelector('.ctrl .pp').getAttribute('aria-label') === 'Pause'", timeout=8000); pg.click('.ctrl .pp'); pg.wait_for_timeout(300); pg.evaluate("document.querySelector('.player video').currentTime = 21"); u = ends(); ok(abs(u['t'] - 21) < .6 and u['paused'], f'stopped, the link has run out, another place is chosen: the film goes there {u}'); pg.click('.ctrl .pp'); pg.wait_for_timeout(300)
    # the log: file and reason, never the link
    log = pg.evaluate("JSON.stringify((JSON.parse(Object.values(localStorage).find(x => x.includes('\"errors\"')) || '{}').errors || []))"); ok('film e3/b1-1.mp4: gate 400' in log and 'SECRET' not in log and 'token' not in log, 'the error log names the file and the reason, never the link ' + log[:160])
    # a link that has run out: a new one is asked for, without a word
    pg.route('https://bucket.test/old.mp4', lambda r: r.fulfill(status=400, headers={'Access-Control-Allow-Origin': '*'}, body='{"error":"jwt expired"}')); n = len(asked); mode['gate'] = 'old'
    pg.evaluate("location.hash = '#x'"); pg.wait_for_timeout(150); pg.evaluate("location.reload()"); pg.wait_for_function('window.Core && Core.C && Core.cur()'); pg.evaluate("location.hash = '#v-1-1'")
    pg.wait_for_function("(document.querySelector('.player video') || {}).duration > 1", timeout=15000); u = pg.evaluate(UI); ok(mode['gate'] == 'give' and u['paused'] and not u['note'], f'a link the store refuses is asked for again once, and the film does not start by itself {u}')
    # the lesson is left in the moment its film has come and still stands at 0: the learner's place stays (PLACE-LOST-01)
    mode['gate'] = 'give'; pg.evaluate("location.hash = '#x'"); pg.wait_for_timeout(200); pg.evaluate("() => { Core.vstate(Core.cur(), '1.1').pos = 5; addEventListener('loadedmetadata', e => { window.was = e.target.currentTime; history.replaceState(null, '', '#x'); AtomicApp.render(); }, { capture: true, once: true }); location.hash = '#v-1-1'; }")
    pg.wait_for_function('window.was === 0', timeout=15000); pg.wait_for_timeout(300); u = pg.evaluate("Core.vstate(Core.cur(), '1.1').pos"); ok(u == 5, f'left as the film came: the place stays at 5 s ({u})')
    # with an account: a login that has ended, a course that is not in the account
    mode['gate'] = 'give'; pg.evaluate("(async () => { await Backend.signUp({email:'film@example.com',password:'password123',name:'Ana',birthYear:2008,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); await Core.switchStage(7); await Core.switchUnit(3); })()"); pg.wait_for_timeout(1500)
    mode['gate'] = 403; pg.evaluate("location.hash = '#v-3-1'"); pg.wait_for_selector('.vnote #filmFix'); u = pg.evaluate(UI)['note']; ok('not open in your account' in u and 'See plans' in u and 'internet' not in u, 'a course the account does not have: ' + u)
    # a film on another page (the grammar part of an English lesson) says it too
    mode['gate'] = 500; pg.evaluate("(async () => { await Core.switchStage(27); await Core.switchUnit(3); location.hash = '#gr-3-1'; })()"); pg.wait_for_selector('.grvid .pgerr', timeout=15000); a = pg.inner_text('.grvid .pgerr'); h = pg.locator('.grvid video').is_visible(); mode['gate'] = 'give'; pg.click('.grvid .pgerr .btn'); pg.wait_for_function("(document.querySelector('.grvid video') || {}).duration > 1", timeout=15000)
    ok(a.startswith('This film did not load') and not h and pg.locator('.grvid video').is_visible() and not pg.locator('.grvid .pgerr').is_visible(), 'the grammar film: it says it did not load, and Try again brings it'); pg.evaluate("(async () => { await Core.switchStage(7); await Core.switchUnit(3); })()"); pg.wait_for_timeout(600)
    mode['gate'] = 401; pg.evaluate("location.hash = '#x'"); pg.wait_for_timeout(200); pg.evaluate("location.hash = '#v-3-1'"); pg.wait_for_selector('.vnote #filmFix'); u = pg.evaluate(UI)['note']; pg.click('#filmFix'); pg.wait_for_function("location.hash === '#signin'")
    ok('log in again' in u and 'saved' in u and pg.locator('#deviceKick').count() == 0, 'a login that has ended: the button leads to the login page ' + u)
    # the login ended because the account was opened on another device, and the button is pressed before the page has noticed: the login page says so
    pg.evaluate("(async () => { await Backend.signIn({email:'film@example.com',password:'password123'}); await Core.boot(Core.C); await Core.switchStage(7); await Core.switchUnit(3); })()"); pg.wait_for_timeout(1500); pg.evaluate("location.hash = '#x'"); pg.wait_for_timeout(200); pg.evaluate("location.hash = '#v-3-1'"); pg.wait_for_selector('.vnote #filmFix')
    pg.evaluate("(() => { const D = JSON.parse(localStorage['atomic.v2']); D.dev['film@example.com'] = 'another'; localStorage['atomic.v2'] = JSON.stringify(D); document.querySelector('.vnote #filmFix').click(); })()"); pg.wait_for_function("location.hash === '#signin'"); pg.wait_for_timeout(500)
    ok(pg.locator('#deviceKick').count() == 1 and 'another device' in pg.inner_text('#deviceKick'), 'the account opened on another device: the login page says why')
    ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
