"""Maths and Science Stages 1 and 2 (courses 11, 12, 1, 2) rebuilt on the Learner's Books: the units in the book's order, practice in the tap room (one tap, CamDay drawings,
no emoji), tap-only Unit Test, and the island journey after a finished lesson. Usage: python3 tests/e2e_maths_book.py (needs npm run dev)."""
import glob, json, os, re
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
for K, NU, NLES, (TU, TS, TT), SECS in ((11, 16, 31, (12, 3, 'Money'), ('1-1', '6-1', '14-1')), (12, 15, 30, (9, 1, 'Connecting addition and subtraction'), ('1-1', '11-2', '14-1')),
                                           (1, 6, 24, (4, 1, 'Our amazing senses'), ('1-1', '3-2', '6-5')), (2, 6, 25, (3, 3, 'Keeping healthy'), ('1-1', '3-4', '6-3'))):   # Science 1 and 2 are built the same way
    files = sorted(glob.glob(os.path.join(ROOT, 'web', 'content', f'stage{K}-unit*.json'))); units = [json.load(open(f)) for f in files]
    ok(len(units) == NU and sum(len(u['sections']) for u in units) == NLES, f"M1 course {K}: {NU} units and {NLES} lessons, as in the book ({len(units)}, {sum(len(u['sections']) for u in units)})")
    ok([u['sections'][0]['id'] for u in units] == [f'{n}.1' for n in range(1, NU + 1)] and units[TU]['sections'][TS]['title'] == TT, f'M2 lesson numbers and titles follow the book ({TT})')
    text = ''.join(open(f).read() for f in files)
    ok(not re.search('[\U0001F000-\U0001FAFF☀-➿]', text), 'M3 no emoji anywhere in the content')
    qs = [q for u in units for s in u['sections'] for q in s['req'] + s['prac']] + [q for u in units for f in 'AB' for q in u['tests'][f]]
    ok(all(q['type'] == 'mcq' and q.get('tap', {}).get('part') == 'look' for q in qs), f'M4 every practice and test question is one tap ({len(qs)} questions)')
    ok(all(len(u['tests'][f]) == 15 and sum(q['pts'] for q in u['tests'][f]) == 30 for u in units for f in 'AB'), 'M5 every unit has two Unit Test papers of 15 questions, 30 marks')
    ok(all(x.get('lv', {}).get('src') for u in units for x in u['sections']) and not re.search(r'[\U0001F000-\U0001FAFF]', json.dumps([x['stops'] for u in units for x in u['sections']], ensure_ascii=False)), 'M6 every lesson has its video, and no pause question has an emoji')
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); pg = fakevideo(nostory(b.new_page(viewport={'width': 1024, 'height': 720}))); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
        pg.evaluate("""(async()=>{ await Backend.signUp({email:'mKK@example.com',password:'password123',name:'Kit Kid',birthYear:2020,grade:'Year 1',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(KK); })()""".replace('KK', str(K)))
        pg.wait_for_timeout(3000)
        ok(pg.evaluate(f"Core.STAGE === {K} && Core.TAP && Core.unitCount() === {NU}"), 'A1 the units of the book are there and the tap room is on')
        for sec in SECS:
            sid = sec.replace('-', '.')
            pg.evaluate(f"(async()=>{{ await Core.switchUnit({sec.split('-')[0]}); const us = Core.cur(), s = Core.sec('{sid}'); s.req.forEach(q => delete us.items[q.id]); "
                        + (f"us.video[s.id] = {{ pos: 0, completed: true, stops: Object.fromEntries(s.stops.map(x => [x.id, {{ done: true }}])) }}; " if sec == SECS[-1] else "") +   # the last lesson is read first: then the journey is due
                        f"location.hash='ex-{sec}'; }})()"); pg.wait_for_timeout(2500)
            ok(pg.query_selector('.tp-room .tp-play') is not None and pg.query_selector('.froom') is None, f'A2 {sid} Practice opens the tap room')
            pg.click('.tp-play'); pg.wait_for_timeout(700)
            n = pg.evaluate(f"Core.sec('{sid}').req.length"); figs = 0
            for i in range(n):
                q = pg.evaluate(f"(q => ({{k: q.options.findIndex(o => o.ok), fig: !!(q.fig || q.pic || q.options.every(o => o.e))}}))(Core.sec('{sid}').req[{i}])")
                if q['fig'] and pg.query_selector('.tp-fig svg, .tp-q .opt svg'): figs += 1
                if i == 0:   # a wrong tap first: the card stays, then the right one
                    pg.click(f'.opt[data-i="{(q["k"] + 1) % 2}"]'); pg.wait_for_timeout(500)
                    ok(pg.query_selector('.opt.no') is not None, f'A3 {sid} a wrong tap is marked and the question stays')
                cur = pg.evaluate("(document.querySelector('.qn.on') || {}).textContent || ''")
                pg.click(f'.opt[data-i="{q["k"]}"]')
                if i < n - 1: pg.wait_for_function("t => ((document.querySelector('.qn.on') || {}).textContent || '') !== t", arg=cur, timeout=8000)   # the praise plays before the next card
                pg.wait_for_timeout(300)
            pg.wait_for_timeout(1200)
            ok(pg.evaluate(f"Core.reqLeft(Core.cur(), Core.sec('{sid}')).length") == 0 and figs >= 2, f'A4 {sid} all {n} Core questions done by tapping; figures are drawn ({figs})')
            ok(not pg.evaluate("[...document.querySelectorAll('.tp-room *')].some(e => /@[a-z]{3,}/.test([...e.childNodes].filter(n => n.nodeType === 3).map(n => n.nodeValue).join('')))"), f'A5 {sid} no “@name” text is left on screen (drawings shown)')
        pg.wait_for_timeout(4500)
        ok(pg.evaluate("location.hash").startswith(f'#stage-{K}'), f"A6 after a read and practised lesson the island map opens: the guide walks on towards the chest ({pg.evaluate('location.hash')})")
        pg.wait_for_timeout(2500); pg.screenshot(path=f'/tmp/s{K}_map.png')
        ok(pg.evaluate("!!document.body.innerText.match(/Unit " + SECS[-1].split('-')[0] + " expedition/)"), 'A6b the map shows the unit expedition (the chest of the unit) ahead of the guide')
        pg.evaluate("[...document.querySelectorAll('button')].filter(b => b.textContent.trim() === 'Skip').forEach(b => b.click())"); pg.wait_for_timeout(600)
        # Core and Practice done: the room goes on with the lesson's thinking questions (without the word "Advanced"); Science answers carry their words under the picture
        pg.evaluate("(async()=>{ await Core.switchUnit(1); const us = Core.cur(), s = Core.C.sections[0]; s.req.concat(s.prac).forEach(q => { us.items[q.id] = { tries: 1, done: true, ok: true, score: 1 }; }); s.adv.forEach(q => delete us.items[q.id]); location.hash='ex-1-1'; })()"); pg.wait_for_timeout(2500)
        pg.click('.tp-play'); pg.wait_for_timeout(700)
        ok(pg.evaluate("document.querySelector('.tp-words').textContent.trim() === Core.C.sections[0].adv[0].tap.show.replace(/^\\* Advanced\\.\\s*/, '').trim() && !/Advanced/.test(document.querySelector('.tp-words').textContent)"), 'A9 after Core and Practice the tap room opens the Advanced questions of the lesson')
        if K < 10: ok(pg.evaluate("[...document.querySelectorAll('.tp-q .opt svg')].length === document.querySelectorAll('.tp-q .opt .optw').length"), 'A10 every picture answer in Science has its words under it')
        pg.evaluate("(async()=>{ await Core.switchUnit(6); location.hash='test'; })()"); pg.wait_for_timeout(2500)
        pg.evaluate("(b => b && b.click())([...document.querySelectorAll('button, a.btn')].find(b => /start/i.test(b.textContent) && b.offsetParent))"); pg.wait_for_timeout(1800)
        ok(pg.query_selector('.tp-test .opt') is not None, 'A7 the Unit Test shows tap cards')
        ok(not errs, f'A8 no page errors {errs[:3]}')
        b.close()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed")
raise SystemExit(any(l.startswith('FAIL') for l in LOG))
