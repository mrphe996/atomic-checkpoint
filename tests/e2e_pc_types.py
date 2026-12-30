"""Progress Check, placed answers: a learner fills a table, plots points, orders numbers, writes working and an expression,
hands in, gets full marks, and the result and print pages show each answer type. Uses tests/fixtures/mat8-zz-p1.paper.txt
(imported into the git-ignored demo folder, removed at the end). Server on :8765 (npm run dev)."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from _nostory import nostory, at
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; PID = 'mat8-zz-p1'
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
# the demo copy holds the keys; the public list must not gain the test paper, so it is restored after the import
PUB = os.path.join(ROOT, 'web/content/pc-papers.json'); pub = open(PUB, 'rb').read()
subprocess.run(['node', 'tools/import-paper.mjs', 'tests/fixtures/mat8-zz-p1.paper.txt'], cwd=ROOT, check=True, capture_output=True)
open(PUB, 'wb').write(pub)
SIGNUP = """(async()=>{ await Backend.signUp({email:'pct@example.com',password:'password123',name:'Pc Types',birthYear:2013,grade:'Year 8',stage:8,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); })()"""
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = b.new_page(viewport={'width': 1280, 'height': 900}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core'); nostory(pg)
        pg.evaluate(SIGNUP); pg.wait_for_timeout(2000); pg.evaluate("Core.enrol(18, '0')"); pg.wait_for_timeout(1200)
        pg.evaluate(f"location.hash='x';location.hash='pcx-{PID}'"); pg.wait_for_selector('#startTest', timeout=15000); pg.click('#startTest')
        pg.wait_for_selector('#pcSheet', timeout=15000); pg.wait_for_timeout(800)
        S = '#pcSheet '
        cells = pg.locator(S + 'table input'); ok(cells.count() == 3, f'T1 the table shows 3 blank cells ({cells.count()})')
        for i, v in enumerate(['-1', '1', '3']): cells.nth(i).fill(v)
        for pt in ['0,-1', '1,1', '2,3']: pg.locator(f'{S}circle.hitc[data-p="{pt}"]').dispatch_event('click')
        ok(pg.locator(S + 'circle.pt').count() == 3, 'T2 three points plotted on the grid')
        # the same sheet on a phone (PHONE-GRID-01)
        ph = b.new_page(viewport={'width': 360, 'height': 740}); ph.goto(BASE + '?reset=1'); ph.wait_for_function('window.Backend && window.Core'); nostory(ph); ph.evaluate(SIGNUP.replace('pct@', 'pcp@')); ph.wait_for_timeout(2000); ph.evaluate("Core.enrol(18, '0')"); ph.wait_for_timeout(1200)
        ph.evaluate(f"location.hash='x';location.hash='pcx-{PID}'"); ph.wait_for_selector('#startTest', timeout=15000); ph.click('#startTest'); ph.wait_for_selector('#pcSheet .graph', timeout=15000); ph.wait_for_timeout(500)
        z = ph.evaluate("(() => { const g = document.querySelector('#pcSheet .graph'), b = e => e.getBoundingClientRect(); return [b(g).width, Math.min(...[...g.querySelectorAll('.tk')].map(e => b(e).height)), Math.min(...[...g.querySelectorAll('.hitc')].map(e => b(e).width)), document.documentElement.scrollWidth]; })()")
        ok(z[0] >= 280 and z[1] >= 10 and z[2] >= 10 and z[3] <= 361, f'T2b on a phone the grid has the width of the sheet and numbers that can be read ({z})')
        at(ph, S + '.keepord').click(); ph.wait_for_timeout(200); o = ph.evaluate("() => { const k = Object.keys(localStorage).find(k => k.includes('mat8-zz-p1')); return (JSON.parse(localStorage.getItem(k)).answers['mat8-zz-p1-q2a'] || []).length; }")
        ok(o == 4 and ph.locator(S + '.keepord').count() == 0, f'T2c the order on the page can be kept as it stands with one tap (ORDER-KEEP-01) ({o})'); ph.close()
        # order: move items until they match, using the up buttons
        want = ['−0.5', '−1/3', '0.2', '3/4']
        # a typeset fraction reads denominator first in the page text (−1/3 shows as "−31", the minus outside the fraction); map it back
        READ = "() => [...document.querySelectorAll('#pcSheet ol.order li > span:first-child')].map(s => s.textContent.replace(/\\u200b/g, ''))"
        SHOWN = {'−0.5': '−0.5', '−1/3': '−31', '0.2': '0.2', '3/4': '43'}
        for k, w in enumerate(want):
            items = pg.evaluate(READ); w = SHOWN[w]; i = items.index(w)
            for _ in range(i - k): pg.locator(S + 'ol.order li').nth(items.index(w)).locator('button[aria-label=Up]').click(); items = pg.evaluate(READ)
        if pg.locator(S + '.keepord').count(): pg.click(S + '.keepord')   # the first order was the right one already
        got = pg.evaluate("() => { const k = Object.keys(localStorage).find(k => k.includes('mat8-zz-p1')); return JSON.parse(localStorage.getItem(k)).answers['mat8-zz-p1-q2a']; }")
        ok(got == want, f'T3 the numbers can be put in order ({got})')
        sb = pg.locator(S + '.stepsbox'); ok(sb.count() == 1, 'T4 the working box shows')
        sb.locator('textarea.mqta').first.type('3x=15'); sb.locator('.stepadd').click(); sb.locator('textarea.mqta').nth(1).type('x=5'); sb.locator('input.stepfin').fill('5')
        pg.locator('#pcq2 textarea.mqta').last.type('2x+6'); pg.wait_for_timeout(400)
        got = pg.evaluate("() => { const k = Object.keys(localStorage).find(k => k.includes('mat8-zz-p1')); return JSON.parse(localStorage.getItem(k)).answers; }")
        ok(got.get('mat8-zz-p1-q2b', {}).get('v') == '5' and len([w for w in got['mat8-zz-p1-q2b']['w'] if w.strip()]) == 2 and got.get('mat8-zz-p1-q2c'), f"T5 working, answer and expression are saved ({got.get('mat8-zz-p1-q2b')}, {got.get('mat8-zz-p1-q2c')})")
        pg.click('#submitTest'); pg.click('.modal .btn.primary'); pg.wait_for_selector('#pcScore', timeout=15000); pg.wait_for_timeout(800)
        body = pg.inner_text('body')
        ok(pg.inner_text('#pcScore').startswith('9/9'), f"T6 full marks for a fully right paper ({pg.inner_text('#pcScore')})")
        said = pg.locator('.pcmark > div:first-child p').all_inner_texts()
        ok(len(said) == 5 and '(0, -1)' in said[1] and '0.2' in said[2] and '5' in said[3] and all(x.strip() not in ('', '—') for x in said), f'T7 the result page shows each placed answer ({len(said)})')
        ok('[object Object]' not in body, 'T8 no "[object Object]" on the result page')
        pg.evaluate(f"location.hash='pcd-{PID}'"); pg.wait_for_selector('#pcSheet', timeout=15000); pg.wait_for_timeout(800)
        ok(pg.locator('#pcSheet .pcfill td').count() == 6 and pg.locator('#pcSheet .pcgrid svg').count() == 1, 'T9 the printed paper has an empty table and a grid')
        lst = pg.locator('#pcq2 p', has_text='0.2').first   # the numbers to order, comma separated, fractions typeset
        ok(lst.count() == 1 and lst.locator('.mfrac').count() == 2 and '0.2,' in lst.inner_text(), 'T10 the printed paper lists the numbers to order')
        ok(not errs, 'T11 no page errors ' + '; '.join(errs[:2]))
        b.close()
finally:
    for f in [f'web/content/demo/papers/{PID}.json', f'content/private/papers/out/{PID}.sql']:
        try: os.remove(os.path.join(ROOT, f))
        except FileNotFoundError: pass
    ix = os.path.join(ROOT, 'web/content/demo/papers/index.json')
    json.dump([x for x in json.load(open(ix)) if x['id'] != PID], open(ix, 'w'))
print(f"\n{sum(1 for l in LOG if l.startswith('PASS'))}/{len(LOG)} passed"); sys.exit(0 if all(l.startswith('PASS') for l in LOG) else 1)
