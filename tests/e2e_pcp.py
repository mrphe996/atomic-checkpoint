"""Progress Check papers to print for Stages 1-2 (owner 22 Dec): every paper in web/content/pcp (or PCP_IDS=mat2-p1,...). #pc-<course> lists them, #pcd-<id> prints the paper, #pcms-<id> the
separate answer key. Writes /tmp/pcp/<id>.pdf and <id>-key.pdf. Run: cd web && python3 -m http.server 8765"""
import json, os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; OUT = '/tmp/pcp'; os.makedirs(OUT, exist_ok=True)
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
W = os.path.join(os.path.dirname(__file__), '..', 'web/content/pcp')
def pdf(pg, f): pg.emulate_media(media='print'); pg.evaluate("document.body.classList.add('pc-print')"); pg.pdf(path=f'{OUT}/{f}.pdf', format='A4', print_background=True); pg.evaluate("document.body.classList.remove('pc-print')"); pg.emulate_media(media='screen')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1280, 'height': 900}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    idx = json.load(open(f'{W}/index.json')); ids = os.environ.get('PCP_IDS', '').split(',') if os.environ.get('PCP_IDS') else [x['id'] for x in idx]
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("(async()=>{ await Backend.signUp({email:'pcp@example.com',password:'password123',name:'Eli Paper',birthYear:2019,grade:'Year 2',stage:12,country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(); location.hash='map'; })()"); pg.wait_for_timeout(2500)
    pg.evaluate("location.hash='tests'"); pg.wait_for_timeout(1500); ok(pg.locator('#pcCard #openPc').count() == 1, 'P0 Tests & exams links to the papers')
    for c in sorted({x['course'] for x in idx}):
        pg.evaluate(f"location.hash='pc-{c}'"); pg.wait_for_selector('#pcList', timeout=15000); n = sum(x['course'] == c for x in idx)
        ok(pg.locator('#pcList .pcc').count() == n and pg.locator('#pcList a[href^="#pcx-"]').count() == 0, f'P1 course {c}: {n} papers to print, no exam room')
        pg.screenshot(path=f'{OUT}/list-{c}.png')
    for i in ids:
        P = json.load(open(f'{W}/{i}.json')); K = json.load(open(f'{W}/{i}.key.json'))['answers']; qs = P['sections'][0]['qs']; parts = [x for q in qs for x in q['parts']]
        pg.evaluate(f"location.hash='pcd-{i}'"); pg.wait_for_selector('#pcPrintGo', timeout=15000); pg.wait_for_timeout(700); txt = pg.inner_text('.pcprint')
        ok(pg.locator('.pcprint .pcq').count() == len(qs) and sum(x['m'] for x in parts) == P['max'], f'P2 {i}: {len(qs)} questions, {P["max"]} marks')
        ok('PROGRESS CHECK' in txt and 'END OF UNIT' not in txt.upper() and '☐' not in txt and not any(k['a'] in txt for d in K.values() for k in d.values() if len(k['a']) > 8), f'P3 {i}: front page, big boxes, no answer printed')
        ok(pg.evaluate("[...document.querySelectorAll('.pcprint .pcq img')].every(x => x.complete && x.naturalWidth > 0)"), f'P4 {i}: every picture loads')
        pdf(pg, i); pg.click('#eouSwap'); pg.wait_for_selector('.pcms', timeout=15000); pg.wait_for_timeout(400)
        ok(pg.locator('.pcms tbody tr').count() == len(parts) and 'ANSWER KEY' in pg.inner_text('.pcprint') and 'End of Unit' not in pg.inner_text('.pcprint'), f'P5 {i}: the key has a row for each of the {len(parts)} parts'); pdf(pg, i + '-key')
    ok(not errs, f'P6 no page errors {errs[:3]}'); b.close()
fails = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); raise SystemExit(1 if fails else 0)
