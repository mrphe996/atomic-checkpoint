"""16 Dec: a guest choosing subjects sees Science too (the free Science 7 try-out used to hide it), and no stray
"null" text under the subject cards. Server on :8765."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from _nostory import nostory
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core'); nostory(pg)
    pg.evaluate("location.hash='v-1-1'"); pg.wait_for_timeout(2500); pg.evaluate("location.hash='plans-2'"); pg.wait_for_selector('.wizsub', timeout=15000); pg.wait_for_timeout(500)
    picks = pg.eval_on_selector_all('.wizsub', "els => els.map(e => e.dataset.pick)")
    ok(pg.evaluate('Core.S.guest') and '7' in picks and '7 17 27' in picks, f'P1 Guest sees Science 7 and the whole stage of three: {picks}')
    txt = pg.inner_text('#plans')
    ok('null' not in txt, 'P2 No "null" text on the subject step')
    pg.click('.wizsub[data-pick="7"]'); pg.wait_for_selector('#wizTotal')
    ok('Science' in pg.inner_text('#wizTotal'), 'P3 Picking Science shows it in the total')
    ok(not errs, f'P4 No page errors {errs}')
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); sys.exit(1 if fails else 0)
