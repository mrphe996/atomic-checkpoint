"""End of Unit Test (paper only, owner 21 Dec): every paper in web/content/eou (or EOU_UNITS=stage17-unit01,...). The sidebar lists it under the Unit Test; #eou prints the
school-style paper (sections A, B…, parts with answer lines and marks), #eouk the separate answer key. Run: cd web && python3 -m http.server 8765"""
import os, json, re
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; PDF = os.environ.get('EOU_PDF')   # EOU_PDF=<folder>: save every paper and key there
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
def pdf(pg, f): pg.emulate_media(media='print'); pg.evaluate("document.body.classList.add('pc-print')"); pg.pdf(path=f, format='A4', print_background=True); pg.evaluate("document.body.classList.remove('pc-print')"); pg.emulate_media(media='screen')
W = os.path.join(os.path.dirname(__file__), '..', 'web/content/eou')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1280, 'height': 900}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'eou@example.com',password:'password123',name:'Eli Paper',birthYear:2013,grade:'Year 8',stage:18,country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.enrol(18, '0'); await Core.switchStage(18); await Core.switchUnit(1); location.hash='test'; })()""")
    pg.wait_for_selector('#startTest', timeout=15000); pg.evaluate("location.hash='map'"); pg.wait_for_timeout(1500)
    links = pg.evaluate("[...document.querySelectorAll('.secnav a')].map(a => a.getAttribute('href'))")
    ok('#eou' in links and links.index('#eou') == links.index('#test') + 1, 'E1 the unit menu lists "End of Unit Test" under the Unit Test')
    units = os.environ.get('EOU_UNITS', '').split(',') if os.environ.get('EOU_UNITS') else sorted(f[:-5] for f in os.listdir(W) if f.endswith('.json') and not f.endswith('.key.json'))
    for u in units:
        P = json.load(open(f'{W}/{u}.json')); K = json.load(open(f'{W}/{u}.key.json'))['answers']; g, n = int(re.match(r'stage(\d+)-', u)[1]), int(u[-2:])
        pg.evaluate(f"(async()=>{{ await Core.enrol({g}, '0').catch(()=>{{}}); await Core.switchStage({g}); await Core.switchUnit({n}); location.hash='u-{n}'; setTimeout(()=>location.hash='eou', 400); }})()")
        pg.wait_for_selector('#pcPrintGo', timeout=15000); pg.wait_for_timeout(600)
        nq = sum(len(s['qs']) for s in P['sections']); parts = sum(len(q['parts']) for s in P['sections'] for q in s['qs'])
        txt = pg.inner_text('.pcprint')
        own = {str(q['n']): json.dumps(q, ensure_ascii=False) for s in P['sections'] for q in s['qs']}   # a word the question itself offers ("Write melts or solidifies") is not a leak
        ok(pg.locator('.pcprint .pcq').count() == nq and pg.locator('.pcprint .cd-lvl').count() == len(P['sections']), f'E2 {u}: {nq} questions in {len(P["sections"])} sections')
        ok('END OF UNIT TEST' in txt and 'END OF TEST' in txt and not any(k.get('a', '#') in txt and k['a'] not in own[n_] for n_, d in K.items() for k in d.values() if len(k.get('a', '')) > 6), f'E3 {u} front page says END OF UNIT TEST; no answers printed on the paper')
        ok(pg.locator('.pcprint .cd-fig[data-missing]').count() == 0 and pg.evaluate("[...document.querySelectorAll('.pcprint .pcq img')].every(x => x.complete && x.naturalWidth > 0)") and ('☐' not in txt or 10 < g and not P.get('young')), f'E4 {u} every figure is drawn')
        wide = pg.evaluate("[...document.querySelectorAll('.pcprint .cd-inl')].filter(d => d.scrollWidth > d.clientWidth + 1 || [...d.children].some(c => c.getBoundingClientRect().right > d.getBoundingClientRect().right + 1)).length")
        small = pg.evaluate("(()=>{ const z = document.querySelector('.pcprint').getBoundingClientRect().width / document.querySelector('.pcprint').offsetWidth || 1; return [...document.querySelectorAll('.pcprint .cd-fig svg text')].filter(t => t.textContent.trim() && t.getScreenCTM() && parseFloat(getComputedStyle(t).fontSize) * Math.hypot(t.getScreenCTM().a, t.getScreenCTM().b) / z < 11.9).length; })()")
        spaced = sum(1 for s in P['sections'] for q in s['qs'] for t in [q.get('q', '')] + [x.get('q', '') for x in q['parts']] if re.search(r'\S {2,}\S', t or ''))
        if spaced: ok(pg.inner_html('.pcprint').count('\u2003') >= spaced, f'E8 {u} the {spaced} lists set apart with spaces keep their gaps')
        ok(wide == 0 and small == 0, f'E7 {u} side-by-side parts fit their half line ({wide} too wide) and picture labels are 9 pt or more ({small} smaller)')
        if PDF or u == units[0]: d = PDF or '/tmp/align-shots'; os.makedirs(d, exist_ok=True); pdf(pg, f'{d}/{u}.pdf')
        pg.click('#eouSwap'); pg.wait_for_selector('.pcms', timeout=15000); pg.wait_for_timeout(400)
        ok(pg.locator('.pcms tbody tr').count() == parts and 'ANSWER KEY' in pg.inner_text('.pcprint'), f'E5 {u} the answer key has a row for each of the {parts} parts')
        if PDF or u == units[0]: pdf(pg, f'{d}/{u}-key.pdf')
    pg.evaluate("location.hash='eou'"); pg.wait_for_selector('.pcprint:not(.ms)', timeout=15000); on = pg.evaluate("document.body.classList.contains('pc-print')")
    pg.evaluate("location.hash='eouk'; setTimeout(() => { location.hash = 'map'; }, 0)"); pg.wait_for_timeout(2500)
    ok(on and not pg.evaluate("document.body.classList.contains('pc-print')"), 'E9 the print layout is on for as long as the paper is open, and off on the next page (PRINT-IOS-01)')
    ok(pg.locator('#main > *').count() > 0 and pg.locator('.pcprint').count() == 0, 'E10 a paper that is ready after the learner has left does not land on the next page (LATE-PAPER-01)')
    ok(not errs, f'E6 no page errors {errs[:3]}')
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); raise SystemExit(1 if fails else 0)
