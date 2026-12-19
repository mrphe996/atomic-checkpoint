"""Progress Check, Maths: the maths in a Maths paper is typeset (KaTeX) on the paper, even when the learner's open course is
Science, and the picture captions are not shown (they hold the data the question asks for). Server on :8765 (npm run dev)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from _nostory import nostory
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
SIGNUP = """(async()=>{ await Backend.signUp({email:'pcm@example.com',password:'password123',name:'Pc Maths',birthYear:2017,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); })()"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg = b.new_page(viewport={'width': 1280, 'height': 900}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core'); nostory(pg)
    pg.evaluate(SIGNUP); pg.wait_for_timeout(2000); pg.evaluate("Core.enrol(17, '0')"); pg.wait_for_timeout(800); pg.evaluate("Core.enrol(7, '0')"); pg.wait_for_timeout(1200)
    ok(not pg.evaluate('Core.IS_MATHS'), 'M0 the open course is Science')
    pg.evaluate("location.hash='x';location.hash='pcx-mat7-a-p1'"); pg.wait_for_selector('#startTest', timeout=15000); pg.click('#startTest')
    pg.wait_for_selector('#pcSheet', timeout=15000); pg.wait_for_timeout(800)
    n = pg.locator('#pcSheet .mt .katex').count()
    ok(pg.get_attribute('#pcSheet', 'data-maths') == '1' and n >= 5, f'M1 the Maths paper is typeset on a Science course ({n} maths runs)')
    ok(pg.locator('#pcSheet .pcfig figcaption').count() == 0 and pg.locator('#pcSheet .pcfig img').count() >= 3, 'M2 pictures show no caption (alt text only)')
    ok(pg.locator('#pcSheet input .katex, #pcSheet textarea .katex').count() == 0, 'M3 answer boxes are never typeset')
    ok(not errs, 'M4 no page errors ' + '; '.join(errs[:2]))
    b.close()
print(f"\n{sum(1 for l in LOG if l.startswith('PASS'))}/{len(LOG)} passed"); sys.exit(0 if all(l.startswith('PASS') for l in LOG) else 1)
