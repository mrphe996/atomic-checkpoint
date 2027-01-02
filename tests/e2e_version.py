"""A page that stood open while a new version of the site came takes it at the next change of page (NEW-VERSION-01, 2 Jan 2027: the owner looked for two new screens on a page opened before the release).
Never in an exam or practice room, never while somebody fills in the sign-up, and no answer gets lost. python3 tests/e2e_version.py  (needs `node tools/dev-server.mjs`)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from _nostory import nostory
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx = b.new_context(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); pg = nostory(ctx.new_page()); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:160])); on = {'v': 'aaaa1111'}
    # as on the live site: the name of the one script file says which version the page is
    ctx.route('**/b/app.*.js', lambda r: r.fulfill(content_type='text/javascript', body=''))
    ctx.route(lambda u: u.split('?')[0].split('#')[0] == BASE, lambda r: r.fulfill(content_type='text/html', body=r.fetch().text().replace('<body>', f'<body><script src="b/app.{on["v"]}.js"></script>', 1)) if on['v'] else r.abort())
    def go(r, wait=900): pg.evaluate(f"location.hash='{r}'"); pg.wait_for_timeout(wait)
    def version(): return pg.evaluate("document.querySelector('script[src^=\"b/app.\"]').getAttribute('src').split('.')[1]")
    def later(): pg.evaluate("(() => { const n = Date.now; Date.now = () => n.call(Date) + 660000; document.dispatchEvent(new Event('visibilitychange')); })()"); pg.wait_for_timeout(600)   # eleven minutes on, somebody comes back to the tab
    pg.goto(BASE); pg.wait_for_function('window.Core && Core.C && window.AtomicApp'); pg.wait_for_timeout(600)
    pg.evaluate("(async () => { await Backend.signUp({ email: 'v@example.com', password: 'password123', name: 'Vy', birthYear: 2013, grade: 'Year 7', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); location.hash = 'home'; })()"); pg.wait_for_timeout(1500)
    later(); go('pc-7'); ok(version() == 'aaaa1111' and pg.evaluate('!!window.Core'), 'V1 nothing new: the page stays as it is')
    on['v'] = 'bbbb2222'; go('home'); ok(version() == 'aaaa1111', 'V2 the next ten minutes it does not ask again')
    later(); go('ex-1-1', 1500); pg.evaluate("(() => { const st = Core.cur(), q = Core.sec('1.1').req[0].id; st.items[q] = { done: true, ok: true, tries: 1, score: 1 }; Core.persist(); window.q1 = q; })()"); q = pg.evaluate('q1')
    first = version(); pg.evaluate("history.replaceState(null, '', '#ex-1-1')"); ok(first == 'bbbb2222' and pg.evaluate('location.hash') == '#ex-1-1' and pg.evaluate("document.body.innerText.includes('required')"), f'V3 a new version is there: the next page comes with it, and it is the page that was asked for ({first})')
    on['v'] = 'cccc3333'; later(); pg.evaluate("history.pushState(null, '', '#home'); dispatchEvent(new HashChangeEvent('hashchange'))"); pg.wait_for_timeout(700); ok(version() == 'bbbb2222' and pg.locator('#leaveAnyway').is_visible(), 'V4 in the practice room it asks first, as always, and loads nothing'); pg.click('#leaveAnyway'); pg.wait_for_timeout(1800)
    got = pg.evaluate("q => { const D = JSON.parse(localStorage['atomic.v2']), x = D.progress[Core.cur().id]['stage7-unit01']; return [!!(Core.cur().items[q] || {}).done, !!((x.items || {})[q] || {}).done]; }", q); ok(version() == 'cccc3333' and got == [True, True], f'V5 after the room the new version comes, the answer given a moment before is there {got}')
    on['v'] = None; later(); go('pc-7'); ok(version() == 'cccc3333' and pg.evaluate('location.hash') == '#pc-7' and pg.evaluate('!!window.Core && !!document.querySelector("#main").children.length'), 'V6 without a net the page goes on')
    on['v'] = 'cccc3333'; pg.evaluate("(async () => { await Backend.signOut(); await Core.boot(); location.hash = 'signup'; })()"); pg.wait_for_timeout(1500); on['v'] = 'dddd4444'; later(); go('terms'); go('signup'); ok(version() == 'cccc3333', 'V7 somebody is filling in the sign-up: nothing is loaded anew')
    ok(not errs, f'no page errors {errs[:2]}'); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)}/{len(LOG)} passed'); sys.exit(bool(bad))
