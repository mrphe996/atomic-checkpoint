"""Listening on a bad connection and on a device without a voice (ESL Stage 3 Unit 3, a public CamDay recording).
Practice: the listening panel is there without a system voice. Exam room: a recording that does not start uses up no play; one that starts uses one of two.
Usage: python3 tests/e2e_listen_play.py (needs a server on web/)."""
import os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
    pg = b.new_context(viewport={'width': 820, 'height': 1180}).new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.add_init_script("delete window.speechSynthesis; delete Window.prototype.speechSynthesis;")
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'listen@example.com',password:'password123',name:'Linh Test',birthYear:2018,grade:'Year 3',country:'VN',schoolOther:'Camday',tester:true});
                    await Backend.enrol && Backend.enrol(23).catch(()=>{}); await Core.boot(Core.C); })()""")
    pg.goto(BASE + '?u=3&s=23#home'); pg.wait_for_timeout(2000); pg.evaluate("(async()=>{ await Core.switchStage(23); await Core.switchUnit(3); })()"); pg.wait_for_timeout(1500)
    ok(pg.evaluate("!('speechSynthesis' in window)"), 'the device has no system voice')
    sec = pg.evaluate("Core.C.sections.find(s => s.req.concat(s.prac).some(q => q.listen)).id"); lv = pg.evaluate(f"Core.sec('{sec}').req.some(q => q.listen) ? 'req' : 'prac'")
    d = pg.evaluate(f"""(() => {{ const q = Core.sec('{sec}').{lv}.find(q => q.listen), h = document.createElement('div'); h.id = 'T'; document.body.append(h); QE.practice(q, h, {{ rec: {{}}, save() {{}}, onDone() {{}} }}); return !!h.querySelector('.lstn .lstn-play'); }})()""")
    ok(d, f'practice question of {sec}: the listening panel is there without a system voice'); pg.evaluate("document.getElementById('T').remove()")
    pg.evaluate("location.hash = 'test'"); pg.wait_for_selector('#startTest', timeout=15000); pg.click('#startTest'); pg.wait_for_timeout(1500)
    for s in ('text=Start now', 'text=I am ready', '#beginTest'):
        if pg.locator(s).count() and pg.locator(s).first.is_visible(): pg.locator(s).first.click(); pg.wait_for_timeout(800)
    pb = pg.locator('.lstn-play').first; pb.wait_for(timeout=15000); info = lambda: pg.locator('.lstn-deck small').first.inner_text()
    pg.route('**/listen-u03-*.mp3*', lambda r: r.abort()); pb.click(); pg.wait_for_timeout(1500)
    ok('no play was used' in info(), f'no connection: “{info()}”')
    left = pg.evaluate("document.querySelector('.lstn-play').disabled"); ok(not left, 'the button still works')
    pg.unroute('**/listen-u03-*.mp3*'); pg.wait_for_timeout(300)
    if pg.evaluate("document.querySelector('.lstn').classList.contains('on')"): pg.wait_for_timeout(6500)
    pb.click(); pg.wait_for_timeout(2500); ok('1 of 2' in info(), f'the recording plays: “{info()}”')
    ok(not errs, f'no page errors {errs[:1]}'); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); raise SystemExit(0 if all(LOG) else 1)
