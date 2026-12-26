"""Class tests (preview build): a teacher picks practice questions of a unit as a class test, the student does it from Today,
the class page shows who finished and their scores. Server on :8765."""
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
    pg.select_option('#hwCourse', '7'); pg.wait_for_timeout(300); pg.select_option('#hwUnit', '3'); pg.wait_for_timeout(200)
    pg.click('#ctOpen'); pg.wait_for_selector('#ctBuilder .ctq')
    n = len(pg.query_selector_all('#ctBuilder .ctq')); ok(n >= 10 and 'Unit 3 class test' == pg.input_value('#ctTitle'), f'C1 The builder lists the unit\'s practice questions ({n}) with a title ready')
    pg.click('#ctSet'); pg.wait_for_timeout(300); ok('Tick at least one' in pg.inner_text('#ctBuilder'), 'C2 A test with no questions is refused')
    boxes = pg.query_selector_all('#ctBuilder .ctq input')
    for bx in boxes[:4]: bx.check()
    ok(pg.inner_text('.ctsel b') == '4', 'C3 The count follows the ticks')
    pg.fill('#ctTitle', 'Cells quiz'); pg.click('#ctSet'); pg.wait_for_selector('#orgHomework .ctrow')
    t = pg.inner_text('#orgHomework .ctrow'); ok('Class test' in t and 'Cells quiz' in t and '4 questions' in t and '0 of 2 finished' in t, f'C4 The class test is set ({t[:100]!r})')
    # the student
    signin(pg, login, spw); pg.evaluate("location.hash='x';location.hash='home'"); pg.wait_for_selector('#todayCard .todo', timeout=15000)
    ok('Class test: Cells quiz' in pg.inner_text('#todayCard') and pg.get_attribute('#todayCard li.hw a', 'href').startswith('#ctest-'), 'C5 The student sees the class test on Today')
    pg.click('#todayCard li.hw a'); pg.wait_for_selector('.tgq .qcard', timeout=15000)
    ok(len(pg.query_selector_all('.tgq')) == 4 and 'Cells quiz' in pg.inner_text('#main'), 'C6 The class test page shows its 4 questions')
    # a question already right in the Question Bank: the class test promises no points for it, and two wrong tries take none back (POINTS-FALL-01)
    bank = pg.evaluate("""async () => { const st = Core.cur(), id = (await Backend.myHomework(st.id)).find(x => x.qids).qids[0], xp = () => Core.levelInfo().xp; delete st.items[id]; (st.drill = st.drill || {})['bank:' + id] = { tries: 1, done: true, ok: true, score: 1 }; Core.persist(); const x0 = xp();
      const h = location.hash; location.hash = 'x'; await new Promise(r => setTimeout(r, 300)); document.querySelector('.tgq') && document.querySelector('.tgq').remove(); location.hash = h; while (!document.querySelector('.tgq .qcard')) await new Promise(r => setTimeout(r, 100));
      const chips = [...document.querySelectorAll('.tgq .qcard')].map(c => c.querySelectorAll('.qxp').length); Object.assign(st.items[id], { tries: 2, done: true, ok: false, score: 0 }); Core.persist(); return [x0, xp(), chips]; }""")
    ok(bank[0] == bank[1] and bank[2] == [0, 1, 1, 1], f'C6b Right in the Question Bank, then wrong twice in the class test: the points stay (XP {bank[0]}, then {bank[1]}; points promised on the four cards {bank[2]})')
    # answer them through the page's own records (two right first time, two wrong)
    pg.evaluate("""(async()=>{ const h = (await Backend.myHomework(Core.cur().id)).find(x => x.qids); const st = Core.cur(); h.qids.forEach((id, i) => st.items[id] = { done: true, ok: i < 2, tries: 1 }); Core.persist(); Core.flush(); })()"""); pg.wait_for_timeout(800)
    pg.evaluate("location.hash='x';location.hash='home'"); pg.wait_for_selector('#todayCard .todo', timeout=15000)
    ok('Finished' in pg.inner_text('#todayCard li.hw'), 'C7 Today shows the class test as finished')
    signin(pg, 'hoa@abc.edu.vn', mpw); pg.wait_for_selector('.orgclass, #orgHomework')
    if pg.query_selector('.orgclass'): pg.click('.orgclass')
    pg.wait_for_selector('#orgHomework .ctrow', timeout=15000)
    t = pg.inner_text('#orgHomework .ctrow'); ok('1 of 2 finished' in t and '50% right first time' in t, f'C8 The teacher sees 1 of 2 finished, 50% right first time ({t[:120]!r})')
    pg.click('#orgHomework .ctrow summary'); ok(': 2/4' in pg.inner_text('#orgHomework .ctrow'), 'C9 Scores list the student with 2/4')
    ok(not errs, f'C10 No page errors {errs[:2]}')
    b.close()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed"); sys.exit(0 if all(l.startswith('PASS') for l in LOG) else 1)
