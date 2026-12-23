"""ESL Stage 3 (Global English 3, 9 units) on a phone and a tablet: every unit has 6 lessons with 8 Core questions and two papers
(40 marks with Listening: book tracks in Units 1–2, Hop's Camday recordings in Units 3–9); a typed practice question takes an answer and marks it; the book
recordings play; no page errors. Usage: python3 tests/e2e_esl_s3.py (needs npm run dev)."""
import os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); HAVE = os.path.isdir(os.path.join(ROOT, 'web/media/esl/cup'))
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for dev, vp in (('phone', {'width': 390, 'height': 844}), ('tablet', {'width': 820, 'height': 1180})):
        pg = b.new_context(viewport=vp, has_touch=True).new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        if not HAVE: pg.route('**/media/esl/cup/**', lambda r: r.fulfill(path=os.path.join(ROOT, 'web/media/practice/s23/listen-u03-a.mp3')))   # no book recordings on this machine: another recording plays in their place
        pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
        pg.evaluate(f"""(async()=>{{ await Backend.signUp({{email:'s3{dev}@example.com',password:'password123',name:'Linh Test',birthYear:2018,grade:'Year 3',country:'VN',schoolOther:'Camday',tester:true}});
                    await Backend.enrol && Backend.enrol(23).catch(()=>{{}}); await Core.boot(Core.C); }})()""")
        pg.goto(BASE + '?u=1&s=23#home'); pg.wait_for_timeout(2500)
        pg.evaluate("(async()=>{ await Core.switchStage(23); })()"); pg.wait_for_timeout(2500)
        for u in range(1, 10):
            r = pg.evaluate(f"""(async () => {{ await Core.switchUnit({u}); const C = Core.C, T = C.tests;
              const qs = C.sections.flatMap(s => ['req','prac','adv','more'].flatMap(k => s[k] || [])).concat(T.A, T.B);
              const srcs = [...new Set(qs.map(q => q.listen && q.listen.audio).filter(Boolean))];
              const st = await Promise.all(srcs.map(async s => (await fetch(s.startsWith('cup:') ? await Backend.audioUrl(s.slice(4)) : s)).status));
              return {{ stage: C.unit.stage, n: C.sections.length, core: C.sections.every(s => s.req.length === 8),
                        papers: ['A','B'].map(f => T[f].reduce((a, q) => a + q.pts, 0)), tracks: srcs.length, play: st.every(x => x === 200) }}; }})()""")
            want = 40
            ok(r['stage'] == 23 and r['n'] == 6 and r['core'] and r['papers'] == [want, want] and r['play'] and r['tracks'] >= 2,
               f"{dev} U{u}: {r['n']} lessons, Core 8, papers {r['papers']}, {r['tracks']} recordings play")
        pg.evaluate("(async()=>{ await Core.switchUnit(1); })()"); pg.wait_for_timeout(1200)
        pg.evaluate("location.hash = 'ex-1-1'"); pg.wait_for_timeout(1500); pg.click('#lv-req'); pg.wait_for_timeout(400)
        li = pg.evaluate("Core.sec('1.1').req.findIndex(q => q.listen)"); pg.locator('.fqs .fq').nth(li).click(); pg.wait_for_timeout(600)
        ok(pg.query_selector('.qcard .audiobar') is not None, f'{dev}: the first listening question of 1.1 shows the recording')
        i = pg.evaluate("Core.sec('1.1').req.findIndex(q => q.type === 'short')")
        pg.locator('.fqs .fq').nth(i).click(); pg.wait_for_timeout(500)
        inp = pg.query_selector('.qcard input[type=text], .qcard input:not([type]), .qcard textarea')
        ok(inp is not None, f'{dev}: typed grammar question has an answer box')
        if inp:
            ans = pg.evaluate(f"Core.sec('1.1').req[{i}].accept[0]"); inp.fill(ans); pg.click('.qcard button.primary'); pg.wait_for_timeout(900)
            ok(pg.query_selector('.qcard .fbi.ok') is not None, f'{dev}: the right answer “{ans}” is marked correct')
        w = pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
        ok(w, f'{dev}: no sideways scrolling')
        ok(not errs, f'{dev}: no page errors {errs[:1]}')
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed'); raise SystemExit(1 if fails else 0)
