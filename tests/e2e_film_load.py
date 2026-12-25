"""The lesson player while the film is on its way, when it does not come, and after "Try again" (PLAYER-STUCK-01, Codex 25 Dec 2026: the button said Pause at 0:00 for ever).
The gate is faked here (tests/test_media.mjs has its rules). Start the preview first, then: python3 tests/e2e_film_load.py"""
import json, os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; asked = []; mode = {'gate': 'slow'}
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
FILM = BASE + 'media/xpv/s4u06-guide.mp4'
def gate(route):
    asked.append(json.loads(route.request.post_data or '{}').get('f')); m = mode['gate']
    if m == 'slow': mode['held'] = route; return
    if m == 'refuse': return route.fulfill(status=400, content_type='application/json', headers={'Access-Control-Allow-Origin': '*'}, body='{"error":"bad_file"}')
    route.fulfill(status=200, content_type='application/json', headers={'Access-Control-Allow-Origin': '*'}, body=json.dumps({'url': FILM + '?token=SECRET'}))
UI = """(() => { const q = s => document.querySelector(s), v = q('.player video'); return { btn: q('.ctrl .pp').getAttribute('aria-label'), note: q('.vnote').hidden ? '' : q('.vnote').innerText.replace(/\\s+/g, ' '), big: !q('.bigplay').hidden, off: q('.track').classList.contains('off'), t: v.currentTime, dur: v.duration || 0, paused: v.paused }; })()"""
OPEN = """async g => { await Core.switchStage(g); Core.setGuestSec('1.1'); await Core.switchUnit(1); Core.startGuest(); location.hash = '#x'; location.hash = '#v-1-1'; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required']); pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('**/config.js*', lambda r: r.fulfill(status=200, content_type='text/javascript', body=r.fetch().text() + "\nwindow.ATOMIC_CONFIG.videoGate = 'https://gate.test/media'; window.ATOMIC_CONFIG.videoBase = 'https://bucket.test/';"))
    pg.route('https://gate.test/**', gate); pg.route('https://bucket.test/**', lambda r: r.abort())
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore'); pg.wait_for_timeout(500); pg.evaluate("Core.startGuest()")
    # on its way
    pg.evaluate(OPEN, 23); pg.wait_for_selector('.player video', state='attached'); pg.wait_for_timeout(400); u = pg.evaluate(UI)
    ok(asked[-1:] == ['e3/b1-1.mp4'] and u['btn'] == 'Play' and u['big'] and u['off'], f'before the film is there: Play, and the bar cannot be moved {u}')
    pg.click('.bigplay'); pg.wait_for_timeout(300); u = pg.evaluate(UI); ok(u['btn'] == 'Loading the film' and u['note'].startswith('Loading') and not u['big'], f'Play pressed too early: it says it is loading, not Pause {u}')
    pg.evaluate("Core.vstate(Core.cur(), '1.1').pos = 7"); pg.click('.track', force=True); pg.evaluate("document.querySelector('.track').focus()"); pg.keyboard.press('ArrowRight'); ok(pg.evaluate(UI)['t'] == 0, 'no jump before the length is known')
    # refused
    mode['gate'] = 'refuse'; gate(mode['held']); pg.wait_for_selector('#filmAgain'); u = pg.evaluate(UI); ok(u['btn'] == 'Play' and u['paused'] and 'did not load' in u['note'], f'a refused film says so {u}')
    ok(pg.evaluate("Core.vstate(Core.cur(), '1.1').pos") == 7, 'the saved place stays')
    n = len(asked); pg.click('#filmAgain'); pg.wait_for_timeout(400); ok(len(asked) == n + 1 and pg.locator('#filmAgain').count() == 1, 'Try again asks the gate again, and says so when it is refused again')
    # there
    mode['gate'] = 'give'; pg.click('#filmAgain'); pg.wait_for_function("document.querySelector('.player video').currentTime > 1", timeout=15000); u = pg.evaluate(UI); ok(u['btn'] == 'Pause' and not u['note'] and not u['off'] and u['dur'] > 1, f'then it plays {u}')
    # the log: file and reason, never the link
    log = pg.evaluate("JSON.stringify((JSON.parse(Object.values(localStorage).find(x => x.includes('\"errors\"')) || '{}').errors || []))"); ok('film e3/b1-1.mp4: gate 400' in log and 'SECRET' not in log and 'token' not in log, 'the error log names the file and the reason, never the link ' + log[:160])
    ok(not errs, 'no page errors ' + str(errs[:2])); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
