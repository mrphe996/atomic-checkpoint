"""Camday for schools (preview build): contact form, admin opens a school, manager runs classes, teachers and student logins,
students learn with the school's courses, the seat limit, a teacher's view, and an ended licence."""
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
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
    ok(pg.query_selector('footer a[href="#schools"]') is not None, 'F1 The footer links to Camday for schools')
    pg.evaluate("location.hash='schools'"); pg.wait_for_selector('#orgReqForm')
    pg.fill('#orgReqSeats', '3'); pg.fill('#orgReqPhone', 'abc'); pg.click('#orgReqSend'); errors = pg.eval_on_selector_all('#orgReqForm .err:not([hidden])', "els => els.map(e => e.id)")
    ok({'orgReqOrgErr', 'orgReqNameErr', 'orgReqEmailErr', 'orgReqPhoneErr', 'orgReqSeatsErr'} <= set(errors) and pg.evaluate("document.activeElement.id === 'orgReqOrg' && document.querySelector('#orgReqEmail').getAttribute('aria-invalid') === 'true'"), f'F2 Each mistake is named at its field, the first one has the focus {errors}')
    pg.evaluate("(() => { window.sent = 0; const f = Backend.org.request; Backend.org.request = async x => { window.sent++; await new Promise(r => setTimeout(r, 400)); return f(x); }; })()")
    pg.fill('#orgReqOrg', 'ABC International School'); pg.fill('#orgReqName', 'Le Hoa'); pg.fill('#orgReqEmail', 'hoa@abc.edu.vn'); pg.fill('#orgReqPhone', ''); pg.fill('#orgReqSeats', '120'); pg.evaluate("{ const b = document.querySelector('#orgReqSend'); b.click(); b.click(); }"); pg.press('#orgReqOrg', 'Enter')
    pg.wait_for_selector('#orgReqDone:not([hidden])'); ok(pg.evaluate("(() => { const d = document.querySelector('#orgReqDone'), r = d.getBoundingClientRect(); return document.activeElement === d && r.top >= 0 && r.bottom <= innerHeight; })()"), 'S1 A school sends the contact form; the thank-you is in view and has the focus (THANKS-SEEN-01)')
    ok(pg.evaluate('window.sent') == 1, f"S1 Pressed twice, sent once: {pg.evaluate('window.sent')}")

    # Camday admin opens the school
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'boss@camday.test',password:'password123',name:'Camday Admin',birthYear:2010,grade:'Adult',country:'VN',schoolOther:'Camday'});
      Backend.demo.setRole('admin'); await Core.boot(Core.C); location.hash='admin'; })()"""); pg.wait_for_selector('#adTab-schools'); pg.click('#adTab-schools'); pg.wait_for_selector('#adOrgCreate')
    ok('ABC International School' in pg.inner_text('#adOrgReqs') and '120' in pg.inner_text('#adOrgReqs'), 'S1 The request shows in Admin › Schools')
    pg.fill('#adOrgName', 'ABC International School'); pg.fill('#adOrgSlug', 'abc'); pg.fill('#adOrgMail', 'hoa@abc.edu.vn'); pg.fill('#adOrgSeats', '40'); pg.click('#adOrgCreate'); pg.wait_for_timeout(300)
    ok(pg.query_selector('#adOrgPw') is None, 'S2 Fewer than 50 seats is refused')
    pg.fill('#adOrgSeats', '50'); pg.click('#adOrgCreate'); pg.wait_for_selector('#adOrgPw'); mpw = pg.inner_text('#adOrgPw')
    ok(len(mpw) == 8, 'S2 Admin opens the school (50 seats) and sees the manager password once')

    # the manager
    signin(pg, 'hoa@abc.edu.vn', mpw); pg.wait_for_selector('#orgHead')
    ok('ABC International School' in pg.inner_text('#orgHead') and '0 / 50' in pg.inner_text('#orgHead') and pg.query_selector('nav a[href="#school"]') is not None, 'S3 The manager lands on My school (0 / 50 seats)')
    pg.click('#orgTab-teachers'); pg.wait_for_selector('#orgTeacherEmail'); pg.fill('#orgTeacherEmail', 'lan@abc.edu.vn'); pg.click('#orgTeacherAdd'); pg.wait_for_selector('#orgTeacherMade b.mono')
    tpw = pg.inner_text('#orgTeacherMade b.mono'); pg.wait_for_function("document.querySelector('#orgTeachers').innerText.includes('lan@abc.edu.vn')"); ok(len(tpw) == 8, 'S3 The manager adds a teacher, gets her password and sees her in the list')
    pg.click('#orgTab-classes'); pg.wait_for_selector('#orgClassName'); pg.fill('#orgClassName', '7A'); pg.select_option('#orgClassStage', '7')
    pg.select_option('#orgClassTeacher', label='lan@abc.edu.vn'); pg.click('#orgClassSave'); pg.wait_for_selector('.orgclass')
    ok('7A' in pg.inner_text('#orgClasses') and 'lan@abc.edu.vn' in pg.inner_text('#orgClasses'), 'S3 The manager makes class 7A (Stage 7) for the teacher')
    pg.click('.orgclass'); pg.wait_for_selector('#orgAddNames'); pg.fill('#orgAddNames', 'Nguyễn Minh An\nNguyen Minh An\nTrần Thu Hà'); pg.click('#orgAddBtn'); pg.wait_for_timeout(300); ok(pg.query_selector('#orgMade') is None, 'S3b No student logins before the school says the parents agreed'); pg.check('#orgConsent'); pg.click('#orgAddBtn'); pg.wait_for_selector('#orgMade')
    made = pg.inner_text('#orgMade'); rows = pg.query_selector_all('#orgMade tr')
    ok('an.nguyen@abc' in made and 'an.nguyen2@abc' in made and 'ha.tran@abc' in made and len(rows) == 4, 'S4 Three logins made from the names, the duplicate numbered, accents removed')
    ok(pg.query_selector('#orgSlips') is not None and pg.query_selector('#orgCsv') is not None, 'S4 Print login slips and Download the list are offered')
    spw = pg.inner_text('#orgMade tr:nth-child(2) td:nth-child(3)')
    pg.fill('#orgAddNames', '\n'.join(f'Học Sinh {i}' for i in range(48))); pg.check('#orgConsent'); pg.click('#orgAddBtn'); pg.wait_for_timeout(500)
    ok('not enough free seats' in pg.inner_text('#main') and pg.evaluate("Backend.org.me().then(x=>x.org.used)") == 3, 'S6 A batch that passes the 50 seats is refused whole (still 3 used)')

    # a student logs in with the slip
    login = pg.inner_text('#orgMade tr:nth-child(2) td:nth-child(2)')
    signin(pg, login, spw); pg.wait_for_timeout(800)
    en = pg.evaluate("(Core.S.enrolments||[]).filter(e=>e.status==='active').map(e=>e.stage).sort((a,b)=>a-b)")
    ok(en == [7, 17, 27] and pg.evaluate("Core.orgStudent()"), f'S5 The student logs in with {login} and has the school courses Science, Maths, English Stage 7 ({en})')
    pg.evaluate("location.hash='plans'"); pg.wait_for_selector('#orgManaged')
    ok(pg.query_selector('header a[href="#pricing"]') is None, 'S5 The student sees "Your school manages your course" instead of plans, and no Prices link')
    pg.evaluate("location.hash='stage-13'"); pg.wait_for_function("location.hash === '#stage-13' && document.querySelector('#orgManaged')", timeout=15000)
    ok(pg.query_selector('#addCourse') is None and pg.query_selector('#main a[href^="#checkout"]') is None, 'S5b A course that the school has not given: "Your school manages your course", nothing to buy')

    # the teacher
    signin(pg, 'lan@abc.edu.vn', tpw); pg.wait_for_selector('#orgHead')
    ok('Passwords are shown only now' not in pg.inner_text('#main'), 'S7 The manager\'s new passwords are not shown to the next person who logs in on the same tab')
    ok('TEACHER' in pg.inner_text('#orgHead') and pg.query_selector('#orgTab-teachers') is None and len(pg.query_selector_all('.orgclass')) == 1, 'S7 The teacher sees only her class, no Teachers tab')
    pg.click('.orgclass'); pg.wait_for_selector('#orgStudents')
    ok(len(pg.query_selector_all('#orgStudents tr')) == 4 and pg.query_selector('#orgAddNames') is None and 'Remove' not in pg.inner_text('#orgStudents'), 'S7 She sees the 3 students; she cannot add or remove students')

    # licence ends
    signin(pg, 'boss@camday.test', 'password123')
    pg.evaluate("(async()=>{ const o=(await Backend.admin.orgs())[0]; await Backend.admin.orgSave({...o, status:'expired'}); })()"); pg.wait_for_timeout(300)
    signin(pg, login, spw); pg.wait_for_timeout(800)
    ok(not pg.evaluate("(Core.S.enrolments||[]).some(e=>e.status==='active')"), 'S8 Licence ended: the student\'s courses are closed')
    signin(pg, 'hoa@abc.edu.vn', mpw); pg.wait_for_selector('#orgEnded')
    ok('Licence ended' in pg.inner_text('#orgEnded'), 'S8 The manager sees "Licence ended"')
    ok(not errs, 'E1 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
