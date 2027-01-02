"""The browser worksheet drawn by web/docs.js in the Check Progress paper design (live since 19 Dec; ?docs=2 kept for old links): same questions as Practice, a faint brand
mark and the copy code on every page, 'Page X of Y', marks on every question, worksheet = mark scheme, nothing overfull.
Run: npm run dev, then python3 tests/e2e_docs.py"""
import os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1280, 'height': 900}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'docs@example.com',password:'password123',name:'Dee Docs',birthYear:2013,grade:'Year 7',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(17); await Core.switchUnit(2); })()""")
    pg.wait_for_timeout(2500); pg.goto(BASE + '#ws-2-4'); pg.wait_for_timeout(4000)
    ids = pg.evaluate("[...document.querySelectorAll('#wsPages [data-qid]')].map(x => x.dataset.qid)")
    ok(ids == pg.evaluate("PracticeLevels.practiceList(Core.sec('2.4')).map(x => x.q.id)") and len(ids) == 38, f'D1 Worksheet = the Practice list ({len(ids)} questions)')
    n = pg.evaluate("document.querySelectorAll('#wsPages .cd-page').length")
    ok(n > 1 and pg.evaluate("[...document.querySelectorAll('#wsPages .cd-page')].every(p => p.querySelector('.pwm') && p.querySelectorAll('.pmicro.l, .pmicro.r').length === 2 && !p.querySelector('.pwm pattern') && /Copy #/.test(p.querySelector('.cd-foot').textContent))"), f'D2 One faint brand mark (no tiled watermark), the two side lines and the copy code on all {n} pages')
    ok(pg.evaluate(f"[...document.querySelectorAll('#wsPages .cd-foot .cd-pg')].map(x => x.textContent).join('|')") == '|'.join(f'Page {i} of {n}' for i in range(1, n + 1)), 'D3 Page X of Y in every footer')
    ok(pg.evaluate("[...document.querySelectorAll('#wsPages .pcq')].every(q => /^\\[\\d+\\]$/.test(q.querySelector('.pcmk').textContent) && /^\\[Total: \\d+\\]$/.test(q.querySelector('.pctotal').textContent))"), 'D4 Check Progress layout: [marks] on the part and [Total: n] on every question')
    ok(pg.evaluate("!!document.querySelector('#wsPages .pcfront .pcfverify .pseal') && /PRACTICE WORKSHEET/.test(document.querySelector('#wsPages .pcfhr b').textContent) && document.querySelectorAll('#wsPages .pcfname i').length === 3"), 'D4b Front page as on the Check Progress paper: logo + PRACTICE WORKSHEET + code, Name/Class/Date, verification seal')
    ok(pg.evaluate("[...document.querySelectorAll('#wsPages .cd-body')].filter(b => b.scrollHeight > b.clientHeight + 1).length") == 0, 'D5 No page is overfull')
    ok(pg.evaluate("[...document.querySelectorAll('#wsPages .cd-lvl')].map(x => x.dataset.level).join('')") == 'EMHC', 'D6 Sections A-D: Easy, Medium, Hard, Challenge')
    pg.click('#showMs'); pg.wait_for_timeout(300); pg.click('.modal .btn.primary'); pg.wait_for_timeout(2500)
    ok(pg.evaluate("[...document.querySelectorAll('#wsAns [data-qid]')].map(x => x.dataset.qid)") == ids, 'D7 Worked solutions & mark scheme follow the same list')
    ok(pg.evaluate("[...document.querySelectorAll('#wsAns .cd-body')].filter(b => b.scrollHeight > b.clientHeight + 1).length") == 0, 'D7b No page of the mark scheme is overfull')
    n, gone = pg.evaluate("""(async () => { let n = 0; const gone = []; for (const st of [7, 8, 9, 17, 18, 19]) for (let u = 1; u < 20; u++) { const r = await fetch(`content/stage${st}-unit${String(u).padStart(2, '0')}.json`); if (!r.ok) continue;
      for (const s of (await r.json()).sections) for (const k of ['req', 'prac', 'adv', 'ext']) for (const q of s[k] || []) { if (/^(steps|explain|para)$/.test(q.type) || GradeCore.answerText(q).length <= 60) continue; n++;
        const a = CamDocs.solution(q, 1, 'E', { full: true, maths: st > 10 }).querySelector('.cd-ansv'); if (!a || !a.textContent.trim()) gone.push(q.id); } } return [n, gone]; })()""")
    ok(n > 1000 and not gone, f'D9 A long option, list or table answer is printed in the mark scheme too: {n} questions of Stages 7-9, {len(gone)} without one {gone[:4]} (KEY-GONE-01)')
    ok(not errs, f'D8 No page errors {errs[:3]}')
    b.close()
print(sum(x.startswith('PASS') for x in LOG), '/', len(LOG), 'passed')
raise SystemExit(any(l.startswith('FAIL') for l in LOG))
