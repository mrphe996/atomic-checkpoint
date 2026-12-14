"""One device at a time (preview): two tabs of one browser are two "devices" (sessionStorage), the store is shared. Server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
SIGNUP = """(async()=>{ await Backend.signUp({email:'one@example.com',password:'password123',name:'Minh Anh',birthYear:2014,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); location.hash='home'; })()"""
SIGNIN = """(async()=>{ await Backend.signIn({email:'one@example.com',password:'password123'}); await Core.boot(Core.C); location.hash='home'; })()"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx = b.new_context(viewport={'width': 1200, 'height': 900}); errs = []
    a = ctx.new_page(); a.on('pageerror', lambda e: errs.append(str(e)))
    a.goto(BASE + '?reset=1'); a.wait_for_selector('#heroStart'); a.evaluate(SIGNUP); a.wait_for_timeout(1500)
    ok(a.evaluate("!!Core.S.me") and a.evaluate("Backend.deviceOk()"), 'D1 Device A signed in')
    a.evaluate("dispatchEvent(new Event('focus'))"); a.wait_for_timeout(500)
    ok(a.query_selector('#deviceKick') is None, 'D2 Alone on one device: nothing happens')
    bp = ctx.new_page(); bp.on('pageerror', lambda e: errs.append(str(e)))
    bp.goto(BASE + '#welcome'); bp.wait_for_timeout(1500); bp.evaluate(SIGNIN); bp.wait_for_timeout(1500)
    ok(bp.evaluate("!!Core.S.me") and bp.evaluate("Backend.deviceOk()"), 'D3 Device B logs in to the same account')
    # A tries to start a Unit Test: refused and signed out
    r = a.evaluate("Backend.startTest({ learnerId: Core.cur().id, unit: 'stage7-u03', form: 'A' }).then(() => 'started', e => e.code)")
    a.wait_for_selector('#deviceKick', timeout=8000)
    ok(r == 'other_device' and 'another device' in a.inner_text('#deviceKick'), f'D4 Device A: a Unit Test is refused ({r}) and the message says another device signed in')
    ok(a.evaluate("location.hash") == '#signin' and not a.evaluate("!!Core.S.me"), 'D5 Device A is signed out and on the log-in page')
    # A logs in again: now B is the one signed out (newest wins), noticed when B comes back to its tab
    a.evaluate(SIGNIN); a.wait_for_timeout(1500); bp.bring_to_front(); bp.evaluate("dispatchEvent(new Event('focus'))")
    bp.wait_for_selector('#deviceKick', timeout=8000)
    ok(a.evaluate("!!Core.S.me") and bp.evaluate("location.hash") == '#signin', 'D6 Logging in again on A signs B out (the newest log-in wins)')
    # Admin › Learners shows the last device
    a.evaluate("Backend.demo.setRole('admin'); Core.S.me.profile.role = 'admin'; location.hash='admin'"); a.wait_for_timeout(1200)
    tab = a.query_selector('[data-tab="learners"]') or a.query_selector('button:has-text("Learners")')
    if tab: tab.click(); a.wait_for_timeout(1200)
    txt = a.inner_text('#main')
    ok('Last device' in txt and 'Linux · Chrome' in txt, 'D8 Admin › Learners has a "Last device" column (Linux · Chrome here)')
    ok(not errs, 'D7 No page errors ' + ' | '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
