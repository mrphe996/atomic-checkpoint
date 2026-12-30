"""15 Dec evening fixes: a practice answer is kept before it is checked; a Unit Test opened long ago and never handed in
starts a fresh sitting (it used to be handed in at 0% within seconds); lesson video speed goes down to 0.75x. Server on :8765."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
def go(pg, h, sel): pg.evaluate(f"location.hash='x';location.hash='{h}'"); pg.wait_for_selector(sel, timeout=15000)
SIGNUP = """(async()=>{ await Backend.signUp({email:'fix1215@example.com',password:'password123',name:'Fix Kid',birthYear:2013,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); })()"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); fakevideo(pg)
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core'); nostory(pg)
    pg.evaluate(SIGNUP); pg.wait_for_timeout(2000); pg.evaluate("Core.enrol(7, '0').then(() => Core.switchUnit(3))"); pg.wait_for_timeout(1500)   # Unit 3: open without its lessons done

    # 1. practice: an answer picked but not checked survives leaving the page
    sid, i, qid = pg.evaluate("(()=>{for(const s of Core.C.sections){const i=s.req.findIndex(q=>q.type==='mcq'); if(i>=0) return [s.id,i,s.req[i].id];} })()")
    go(pg, 'ex-' + sid.replace('.', '-'), '.qcard'); pg.click(f'.fq:nth-child({i + 1})'); pg.wait_for_timeout(300)
    pg.locator('.fcard .opt').first.click(); pg.wait_for_timeout(1300)
    pg.goto(BASE); pg.wait_for_function('window.Core && Core.cur && Core.cur()'); pg.wait_for_timeout(1500)
    kept = pg.evaluate("Object.entries(Core.cur().items).filter(([, x]) => x.resp != null && !x.done).map(([k]) => k)")   # Stages 7–9 show Practice in level order: the card opened is not always s.req[i]
    ok(len(kept) == 1, f'F1 An unchecked practice answer is saved {kept}')
    go(pg, 'ex-' + sid.replace('.', '-'), '.qcard'); pg.click(f'.fq:nth-child({i + 1})'); pg.wait_for_timeout(400)
    ok(pg.query_selector('.fcard .opt.sel') is not None, 'F2 Coming back shows the answer that was picked')

    # 3. lesson video: the speed button slows to 0.75x first
    pg.goto(BASE); pg.wait_for_function('window.Core && Core.cur && Core.cur()'); pg.wait_for_timeout(800)
    go(pg, 'v-' + sid.replace('.', '-'), 'button[aria-label="Playback speed"]')
    pg.click('button[aria-label="Playback speed"]'); pg.wait_for_timeout(200)
    ok(pg.inner_text('button[aria-label="Playback speed"]') == '0.75×' and abs(pg.evaluate("document.querySelector('video').playbackRate") - 0.75) < 1e-6, 'F6 Speed button: 1× → 0.75×')
    # 2. Unit Test opened 3 days ago and abandoned: Start gives a fresh 45 minutes, the paper is not handed in
    pg.evaluate("(()=>{ const st = Core.cur(); Core.C.sections.forEach(s => { const vs = Core.vstate(st, s.id); s.stops.forEach(x => vs.stops[x.id] = { done: true, ok: true, tries: 1 }); vs.completed = true; s.req.forEach(q => st.items[q.id] = { done: true, ok: true, tries: 1, score: 1 }); }); Core.persist(); Core.flush(); })()"); pg.wait_for_timeout(600)
    lid = pg.evaluate('Core.cur().id'); unit = pg.evaluate('Core.UNIT')
    pg.evaluate(f"""(()=>{{ const D = JSON.parse(localStorage.getItem('atomic.v2')); D.starts = D.starts || {{}}; D.starts['{lid}|{unit}|A'] = new Date(Date.now() - 3*864e5).toISOString(); localStorage.setItem('atomic.v2', JSON.stringify(D));
      const d = Core.cur().test.drafts.A = {{ answers: {{}}, ts: Date.now() - 3*864e5, deadline: Date.now() - 3*864e5 + 45*60000, inRoom: true, leaves: 2 }}; Core.persist(); }})()""")
    pg.goto(BASE); pg.wait_for_function('window.Core && Core.cur && Core.cur()'); pg.wait_for_timeout(1500)
    go(pg, 'test', '#startTest')
    ok(pg.query_selector('#draftNote') is None, 'F3 An expired sitting is not shown as "already running"')
    pg.click('#startTest'); pg.wait_for_selector('#examClock'); pg.wait_for_timeout(4000)
    clock = pg.inner_text('#examClock')
    ok(pg.evaluate("location.hash") == '#test' and pg.query_selector('#examClock') is not None and (re.search(r'4[45]:\d\d left', clock)), f'F4 Still in the exam room after 4 s with a full clock ({clock})')
    ok(pg.evaluate("(Core.S.attempts || []).length") == 0 and pg.query_selector('.leavewarn') is None, 'F5 Nothing handed in, no leave warning carried over')

    ok(not errs, f'F7 No page errors {errs[:2]}')
    b.close()
fails = [x for x in LOG if x.startswith('FAIL')]; print(f'\n{len(LOG) - len(fails)}/{len(LOG)} passed'); sys.exit(1 if fails else 0)
