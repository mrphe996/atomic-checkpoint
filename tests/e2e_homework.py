"""School homework (preview build): a teacher sets a unit with a due date, the student sees it on Today, the class page shows
who passed and the class's weakest units. Server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def signin(pg, email, pw):
    pg.evaluate("(async()=>{ await Backend.signOut(); await Core.boot(Core.C); location.hash='signin'; })()"); pg.wait_for_selector('#siEmail')
    pg.fill('#siEmail', email); pg.fill('#siPw', pw); pg.click('#siBtn'); pg.wait_for_timeout(1500)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(reduced_motion='reduce', viewport={'width': 1280, 'height': 900}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core')
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'boss@camday.test',password:'password123',name:'Camday Admin',birthYear:2010,grade:'Adult',country:'VN',schoolOther:'Camday'});
      Backend.demo.setRole('admin'); await Core.boot(Core.C); location.hash='admin'; })()"""); pg.wait_for_selector('#adTab-schools'); pg.click('#adTab-schools'); pg.wait_for_selector('#adOrgCreate')
    pg.fill('#adOrgName', 'ABC School'); pg.fill('#adOrgSlug', 'abc'); pg.fill('#adOrgMail', 'hoa@abc.edu.vn'); pg.fill('#adOrgSeats', '50'); pg.click('#adOrgCreate'); pg.wait_for_selector('#adOrgPw'); mpw = pg.inner_text('#adOrgPw')
    signin(pg, 'hoa@abc.edu.vn', mpw); pg.wait_for_selector('#orgClassName')
    pg.fill('#orgClassName', '7A'); pg.select_option('#orgClassStage', '7'); pg.click('#orgClassSave'); pg.wait_for_selector('.orgclass')
    pg.click('.orgclass'); pg.wait_for_selector('#orgAddNames'); pg.fill('#orgAddNames', 'Nguyễn Minh An\nTrần Thu Hà'); pg.check('#orgConsent'); pg.click('#orgAddBtn'); pg.wait_for_selector('#orgMade')
    login = pg.inner_text('#orgMade tr:nth-child(2) td:nth-child(2)'); spw = pg.inner_text('#orgMade tr:nth-child(2) td:nth-child(3)')
    pg.click('#orgMade button.ghost'); pg.wait_for_selector('#hwForm')
    ok(pg.query_selector('#orgGaps') is not None and 'Nothing yet' in pg.inner_text('#orgGaps'), 'H1 The class page has Homework and Where the class needs help')
    pg.select_option('#hwCourse', '7'); pg.wait_for_timeout(300); pg.select_option('#hwUnit', '3'); pg.fill('#hwNote', 'Start with 3.1'); pg.click('#hwSet'); pg.wait_for_selector('#orgHomework .hwrow')
    t = pg.inner_text('#orgHomework'); ok('Unit 3' in t and '0 of 2 passed' in t and 'Start with 3.1' in t, f'H2 The teacher sets Unit 3; 0 of 2 passed ({t[:90]!r})')
    pg.fill('#hwDue', '2020-01-01'); pg.click('#hwSet'); pg.wait_for_timeout(400); ok('due date' in pg.inner_text('#hwForm'), 'H3 A due date in the past is refused')
    # the student
    signin(pg, login, spw); pg.evaluate("location.hash='x';location.hash='home'"); pg.wait_for_selector('#todayCard .todo', timeout=15000)
    t = pg.inner_text('#todayCard'); ok('Homework: Unit 3' in t and 'Pass the Unit Test by' in t and 'Start with 3.1' in t, f'H4 The student sees the homework first on Today ({t[:120]!r})')
    ok(pg.get_attribute('#todayCard li.hw a', 'href') == '#u-3', 'H5 It opens Unit 3')
    # practice recorded for Unit 3 → the class gaps show it
    pg.evaluate("""(async()=>{ const p = await (await fetch('content/stage7-unit03.json')).json(); const ids = p.sections.flatMap(s => s.req).map(q => q.id).slice(0, 6);
      if (Core.UNO !== 3) await Core.switchUnit(3); const st = Core.cur(); ids.forEach((id, i) => st.items[id] = { done: true, ok: i < 3, tries: 1 }); Core.persist(); await Core.flush(); })()"""); pg.wait_for_timeout(800)
    signin(pg, 'hoa@abc.edu.vn', mpw); pg.wait_for_selector('.orgclass, #orgGaps')
    if pg.query_selector('.orgclass'): pg.click('.orgclass')   # the page may reopen the last class
    pg.wait_for_selector('#orgGaps .gaprow', timeout=15000)
    g = pg.inner_text('#orgGaps'); h = pg.inner_text('#orgHomework')
    ok('Unit 3' in g and '50%' in g, f'H6 Where the class needs help: Unit 3 at 50% first time ({g[:100]!r})')
    ok('1 started' in h and 'Who still needs to do it (2)' in h, f'H7 Homework shows 1 started and who still needs to do it ({h[:120]!r})')
    pg.click('#orgHomework .hwhead .frx'); pg.wait_for_selector('.modal-bg'); pg.click('.modal-bg button.danger'); pg.wait_for_timeout(600)
    ok(pg.query_selector('#orgHomework .hwrow') is None, 'H8 The teacher deletes the homework')
    ok(not errs, f'H9 No page errors {errs[:2]}')
    b.close()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed"); sys.exit(0 if all(l.startswith('PASS') for l in LOG) else 1)
