"""Maths Stage 1 (course 11) rebuilt on the Learner's Book: 16 units in the book's order, practice in the tap room (one tap, CamDay drawings,
no emoji), tap-only Unit Test, and the island journey after a finished lesson. Usage: python3 tests/e2e_maths_s1_book.py (needs npm run dev)."""
import glob, json, os, re
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
files = sorted(glob.glob(os.path.join(ROOT, 'web', 'content', 'stage11-unit*.json'))); units = [json.load(open(f)) for f in files]
ok(len(units) == 16 and sum(len(u['sections']) for u in units) == 31, f"M1 16 units and 31 lessons, as in the book ({len(units)}, {sum(len(u['sections']) for u in units)})")
ok([u['sections'][0]['id'] for u in units] == [f'{n}.1' for n in range(1, 17)] and units[12]['sections'][3]['title'] == 'Money', 'M2 lesson numbers and titles follow the book (13.4 Money)')
text = ''.join(open(f).read() for f in files)
ok(not re.search('[\U0001F000-\U0001FAFF☀-➿]', text), 'M3 no emoji anywhere in the Stage 1 Maths content')
qs = [q for u in units for s in u['sections'] for q in s['req'] + s['prac']] + [q for u in units for f in 'AB' for q in u['tests'][f]]
ok(all(q['type'] == 'mcq' and q.get('tap', {}).get('part') == 'look' for q in qs), f'M4 every practice and test question is one tap ({len(qs)} questions)')
ok(all(len(u['tests'][f]) == 15 and sum(q['pts'] for q in u['tests'][f]) == 30 for u in units for f in 'AB'), 'M5 every unit has two Unit Test papers of 15 questions, 30 marks')
with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); pg = b.new_page(viewport={'width': 1024, 'height': 720}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'m1@example.com',password:'password123',name:'Kit Kid',birthYear:2020,grade:'Year 1',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(11); })()""")
    pg.wait_for_timeout(3000)
    ok(pg.evaluate("Core.STAGE === 11 && Core.TAP && Core.unitCount() === 16"), 'A1 Stage 1 Maths: 16 units and the tap room is on')
    for sec in ('1-1', '6-1', '14-1'):
        sid = sec.replace('-', '.')
        pg.evaluate(f"(async()=>{{ await Core.switchUnit({sec.split('-')[0]}); const us = Core.cur(), s = Core.sec('{sid}'); s.req.forEach(q => delete us.items[q.id]); "
                    + (f"us.video[s.id] = {{ pos: 0, completed: true, stops: Object.fromEntries(s.stops.map(x => [x.id, {{ done: true }}])) }}; " if sec == '14-1' else "") +   # the last lesson is read first: then the journey is due
                    f"location.hash='ex-{sec}'; }})()"); pg.wait_for_timeout(2500)
        ok(pg.query_selector('.tp-room .tp-play') is not None and pg.query_selector('.froom') is None, f'A2 {sid} Practice opens the tap room')
        pg.click('.tp-play'); pg.wait_for_timeout(700)
        n = pg.evaluate(f"Core.sec('{sid}').req.length"); figs = 0
        for i in range(n):
            q = pg.evaluate(f"(q => ({{k: q.options.findIndex(o => o.ok), fig: !!q.fig}}))(Core.sec('{sid}').req[{i}])")
            if q['fig'] and pg.query_selector('.tp-fig svg'): figs += 1
            if i == 0:   # a wrong tap first: the card stays, then the right one
                pg.click(f'.opt[data-i="{(q["k"] + 1) % 2}"]'); pg.wait_for_timeout(500)
                ok(pg.query_selector('.opt.no') is not None, f'A3 {sid} a wrong tap is marked and the question stays')
            pg.click(f'.opt[data-i="{q["k"]}"]'); pg.wait_for_timeout(900)
        pg.wait_for_timeout(1200)
        ok(pg.evaluate(f"Core.reqLeft(Core.cur(), Core.sec('{sid}')).length") == 0 and figs >= 2, f'A4 {sid} all {n} Core questions done by tapping; figures are drawn ({figs})')
        ok(not pg.evaluate("[...document.querySelectorAll('.tp-room *')].some(e => /@[a-z]{3,}/.test([...e.childNodes].filter(n => n.nodeType === 3).map(n => n.nodeValue).join('')))"), f'A5 {sid} no “@name” text is left on screen (drawings shown)')
    pg.wait_for_timeout(4500)
    ok(pg.evaluate("location.hash").startswith('#stage-11'), f"A6 after a read and practised lesson the island map opens: the guide walks on towards the chest ({pg.evaluate('location.hash')})")
    pg.wait_for_timeout(2500); pg.screenshot(path='/tmp/s11_map.png')
    ok(pg.evaluate("!!document.body.innerText.match(/Unit 14 expedition/)"), 'A6b the map shows the Unit 14 expedition (the chest of the unit) ahead of the guide')
    pg.evaluate("[...document.querySelectorAll('button')].filter(b => b.textContent.trim() === 'Skip').forEach(b => b.click())"); pg.wait_for_timeout(600)
    pg.evaluate("(async()=>{ await Core.switchUnit(6); location.hash='test'; })()"); pg.wait_for_timeout(2500)
    pg.evaluate("(b => b && b.click())([...document.querySelectorAll('button, a.btn')].find(b => /start/i.test(b.textContent) && b.offsetParent))"); pg.wait_for_timeout(1800)
    ok(pg.query_selector('.tp-test .opt') is not None, 'A7 the Unit Test shows tap cards')
    ok(not errs, f'A8 no page errors {errs[:3]}')
    b.close()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed")
