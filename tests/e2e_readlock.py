"""Unit notes and PDF need the whole unit open: a free account reads its free unit, other units show the plans card. Server on :8765.
A visitor's open lesson has its film, its reading and its practice; the book of the unit opens with an account (TRY-RIGHT-01)."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
SIGNUP = """(async()=>{ await Backend.signUp({email:'free7@example.com',password:'password123',name:'Free Kid',birthYear:2013,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); location.hash='home'; })()"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core')
    pg.evaluate(SIGNUP); pg.wait_for_timeout(2500)
    fu, other = pg.evaluate('Core.PREVIEW')[-1], 2
    pg.evaluate(f"location.hash='u-{fu}'"); pg.wait_for_selector('#readFirst', timeout=15000)
    ok(pg.query_selector('#readPdf') is not None and pg.query_selector('#readLocked') is None, f'K1 Free account: Unit {fu} (a free unit) has Download PDF')
    pg.evaluate(f"location.hash='u-{other}'"); pg.wait_for_selector('#readLocked', timeout=15000)
    ok(pg.query_selector('#readPdf') is None and 'See plans' in pg.inner_text('#readFirst'), f'K2 Free account: Unit {other} shows the plans card, no PDF')
    doc = "() => [...document.querySelectorAll('details > summary')].some(x => x.textContent.includes('Lesson document'))"
    pg.evaluate(f"location.hash='v-{fu}-1'"); pg.wait_for_selector('#sciRead', timeout=15000); ok(pg.evaluate(doc), f'K4 Free account: lesson {fu}.1 has its document')
    # Mathematics 6 Unit 3 has one lesson, and it is open to everybody: that opens the lesson, not the book
    pg.goto('about:blank'); pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Core && Core.C'); pg.evaluate("(async()=>{ Core.startGuest(); await Core.switchStage(16); await Core.switchUnit(3); Core.startGuest(); location.hash='u-3'; })()"); pg.wait_for_selector('#readFirst', timeout=15000)
    ok(pg.query_selector('#readPdf') is None and 'Sign up free' in pg.inner_text('#readFirst') and pg.evaluate('Core.C.sections.length') == 1, 'K5 Visitor: the PDF of a unit with one lesson asks for an account too')
    pg.evaluate("location.hash='v-3-1'"); pg.wait_for_selector('#sciRead', timeout=15000); ok(not pg.evaluate(doc) and pg.query_selector('.lockcard') is None, 'K6 Visitor: lesson 3.1 is open with its reading, without an empty document')
    ok(not errs, f'K3 No page errors {errs[:2]}')
    b.close()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed"); sys.exit(0 if all(l.startswith('PASS') for l in LOG) else 1)
