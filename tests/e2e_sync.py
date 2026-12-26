"""Progress sync (owner brief 19 Dec 2026, section 1): every screen that counts Practice uses PracticeLevels.progress
(38 questions in 4 levels; the 8 Core questions are the required ones that finish a lesson). Maths 7 Unit 2 and Science 8 Unit 1.
Run: cd web && python3 -m http.server 8765, then python3 tests/e2e_sync.py"""
import os, json
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; SHOTS = os.environ.get('SHOTS', '/tmp/align-shots'); os.makedirs(SHOTS, exist_ok=True)
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
SEED = """(() => { const st = AtomicApp.st, s = Core.sec('%s'), L = PracticeLevels.practiceList(s);
  s.req.slice(0, 1).forEach(q => st.items[q.id] = { done: true, ok: true, tries: 1, score: 1 });
  L.filter(x => !s.req.includes(x.q)).slice(0, 2).forEach((x, i) => st.items[x.q.id] = { done: true, ok: i === 0, tries: 2, score: i ? 0 : .5 });
  const vs = Core.vstate(st, s.id); s.stops.forEach(x => vs.stops[x.id] = { done: true, ok: true, tries: 1 }); vs.completed = true; Core.persist(); return JSON.stringify(st.items); })()"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_context(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce').new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'sy@example.com',password:'password123',name:'Sam Sync',birthYear:2013,grade:'Year 7',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); })()""")
    pg.wait_for_timeout(2500)
    for stage, unit, sid in [(17, 2, '2.1'), (8, 1, '1.1')]:
        tag = f'S{stage} U{unit}'
        pg.evaluate("location.hash='home'"); pg.wait_for_timeout(1500)
        pg.evaluate(f"(async()=>{{ await Core.switchStage({stage}); await Core.switchUnit({unit}); location.hash='u-{unit}'; }})()"); pg.wait_for_timeout(3000)
        before = pg.evaluate(SEED % sid); pg.evaluate("AtomicApp.render()"); pg.wait_for_timeout(1500)
        P = pg.evaluate(f"PracticeLevels.progress(Core.sec('{sid}'), AtomicApp.st.items)")
        ok(P['total'] == 38 and P['required'] == 8 and P['requiredDone'] == 1 and P['done'] == 3 and P['correct'] == 2, f"{tag} shared counts: {P['done']}/{P['total']} done, {P['requiredDone']}/{P['required']} required, {P['correct']} correct")
        tile = pg.inner_text(f"#topic-{sid.replace('.', '-')} .u4tiles")
        ok('3/38 in 4 levels · 1/8 required' in tile and 'Core' not in tile, f'{tag} unit page tile shows the 38 and the required 8 ({tile.splitlines()[3:5]})')
        rule = pg.inner_text(f"#topic-{sid.replace('.', '-')} .u4rule")
        ok(rule == 'Complete the 8 required questions to finish this lesson · 38 practice questions in 4 levels', f'{tag} the completion rule is stated on the unit page')
        pg.screenshot(path=f'{SHOTS}/sync-unit-s{stage}.png', full_page=True); pg.evaluate("location.hash='home'"); pg.wait_for_timeout(2000)
        hdr = pg.evaluate("[...document.querySelectorAll('.drows .drow.h span')].map(x => x.textContent)"); row = pg.inner_text('.drows .drow:nth-child(2)')
        ok(hdr[2:5] == ['Required', 'Practice', 'Correct'] and '1/8' in row and '3/38' in row and '2/38' in row, f'{tag} dashboard table: Required 1/8, Practice 3/38, Correct 2/38')
        stat = pg.evaluate("[...document.querySelectorAll('.dstat')].map(x => x.innerText).join(' | ')"); allq = pg.evaluate('Core.C.sections.reduce((a, s) => a + PracticeLevels.practiceList(s).length, 0)')
        ok(f'3 / {allq}\nUnit {unit} questions done' in stat, f'{tag} dashboard total counts every Practice question (3 / {allq})')
        pg.evaluate("location.hash='profile'"); pg.wait_for_timeout(2000)
        r1 = pg.inner_text('#unitProgress .pt-row:not(.h)')
        ok('1/8' in r1 and '3/38' in r1 and '2/38' in r1 and pg.query_selector('#ptRule') is not None, f'{tag} progress tracker: required, practice, correct and the rule')
        pg.evaluate(f"location.hash='ex-{sid.replace('.', '-')}'"); pg.wait_for_timeout(2500)
        ok('Complete the 8 required questions' in pg.inner_text('.ftitle'), f'{tag} practice room states the rule')
        pg.click('#leaveRoom'); pg.wait_for_timeout(500)
        left = pg.evaluate("[...document.querySelectorAll('#leftQs li')].map(x => x.textContent)"); txt = pg.inner_text('.leaveask')
        ok(len(left) == 7 and '7 of the 8 required' in txt and 'other 30 questions are optional' in txt and all(x.split(' · ')[0] in ('Easy', 'Medium', 'Hard', 'Challenge') for x in left), f'{tag} exit confirmation lists the 7 required questions left ({left[:3]}…)')
        pg.screenshot(path=f'{SHOTS}/sync-exit-s{stage}.png'); pg.click('#keepGoing'); pg.wait_for_timeout(300)
        ok(pg.evaluate("location.hash") == f"#ex-{sid.replace('.', '-')}", f'{tag} Keep going stays in the room')
        pg.click('#leaveRoom'); pg.wait_for_timeout(300); pg.click('#leaveAnyway'); pg.wait_for_timeout(1500)
        miss = pg.evaluate(f"Core.firstMissingIn(AtomicApp.st, Core.sec('{sid}')).what")   # the lock reason and the Unit Test 'still to do' list use the same name
        ok('required question · Easy Q2' in miss, f'{tag} a missing required question is named by its level and number in the room ({miss})')
        aft = json.loads(pg.evaluate("JSON.stringify(AtomicApp.st.items)")); bef = json.loads(before)
        ok(all(aft.get(k) == v for k, v in bef.items()), f'{tag} no progress lost: every saved answer unchanged after visiting every screen {[k for k, v in bef.items() if aft.get(k) != v][:3]} (+{len(aft) - len(bef)} new)')
    # extension blocks (k "ext"): their own quiet style and label, optional, and the lesson still completes on its check questions alone
    pg.evaluate("location.hash='home'"); pg.wait_for_timeout(1200)
    pg.evaluate("(async()=>{ await Core.switchStage(9); await Core.switchUnit(8); location.hash='v-8-2'; })()"); pg.wait_for_timeout(3500)
    ext = pg.evaluate("[...document.querySelectorAll('.lb-ext')].map(x => x.querySelector('.lbkind').textContent + ' | ' + x.querySelector('h2').textContent)")
    pg.locator('.lb-ext').first.scroll_into_view_if_needed(); pg.locator('.lb-ext').first.screenshot(path=f'{SHOTS}/ext-block.png')
    ok(len(ext) >= 1 and ext[0].startswith('Preparing for IGCSE · optional | Preparing for IGCSE'), f'X1 extension block rendered with its label and style ({ext})')
    done = pg.evaluate("""(() => { const st = AtomicApp.st, s = Core.sec('8.2'), v = Core.vstate(st, '8.2'); s.stops.forEach(x => v.stops[x.id] = { done: true, ok: true, tries: 1 }); v.completed = true; return Core.videoDone(st, s); })()""")
    ok(done, 'X2 the lesson is finished by its check questions; extension blocks add nothing to do')
    ok(not errs, f'no page errors {errs[:2]}')
    b.close()
print(f"{sum(1 for x in LOG if x.startswith('PASS'))}/{len(LOG)} passed"); raise SystemExit(0 if all(x.startswith('PASS') for x in LOG) else 1)
