"""The family rules in the browser (preview): who may sign up, a child who fills it in alone, a second child with the same address, the code, permissions, the child's own yes, orders and contracts, taking permissions back.
python3 tests/e2e_family.py  (needs `node tools/dev-server.mjs`; PHONE=1 for a phone screen, SHOT=<folder> for pictures)"""
import sys, os, json, datetime
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from family_help import AGE, Y, learner as about, account, permissions, child_yes
B = os.environ.get('BASE', 'http://localhost:8765/'); SHOT = os.environ.get('SHOT'); bad = []; n = 0
def err(pg, words):   # the message is put into Vietnamese a moment after it stands on the page
    try: pg.wait_for_function("w => { const e = document.querySelector('.err'); return e && e.innerText.includes(w); }", arg=words, timeout=5000); return True
    except Exception: return False
def ok(c, t):
    global n; n += 1; print(('ok   ' if c else 'FAIL ') + t); c or bad.append(t)
def shot(pg, name, full=True):
    w = pg.evaluate('document.documentElement.scrollWidth - innerWidth'); w > 0 and ok(False, f'{name}: {w}px wider than the screen')
    if SHOT: pg.screenshot(path=f'{SHOT}/{name}.png', full_page=full)
def data(pg): return pg.evaluate("Core.S.choices.slice().reverse().reduce((o, c) => Object.assign(o, { [c.kind]: c.given }), {})")
def learner(pg): return pg.evaluate("(({consent_status, nickname, certificate_name, leaderboard_opt_in, report_weekly, parent_email}) => ({consent_status, nickname, certificate_name, leaderboard_opt_in, report_weekly, parent_email}))(AtomicApp.st.learner)")
def go(pg, r): pg.evaluate(f"location.hash = '{r}'"); pg.wait_for_timeout(450)
def fresh(b, payos=False, **kw):
    ctx = b.new_context(viewport={'width': 390, 'height': 844} if os.environ.get('PHONE') else {'width': 1180, 'height': 900}, reduced_motion='reduce', **kw); pg = ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    if payos: ctx.route('**/config.js', lambda r: r.fulfill(content_type='text/javascript', body=r.fetch().text() + "\nATOMIC_CONFIG.payos = true; ATOMIC_CONFIG.vietqr = Object.assign(ATOMIC_CONFIG.vietqr || {}, { course: 1250000, bundle: 2990000, vat: 10, off12: 30 });"))
    pg.add_init_script("try { localStorage.setItem('camday.lang', 'vi') } catch (e) { }")   # the English page: tests/e2e_lang.py
    pg.goto(B + '?reset=1#signup'); return pg
def signup(pg, email, *opts, who='parent', stage=7, age=None):
    about(pg, 'Nguyễn Minh An' if who == 'parent' else 'Lê Minh Cam', age or AGE(stage), who); account(pg, email); plans(pg, stage, *opts)
def plans(pg, stage, *opts):
    pg.click(f'.su-stage[data-stage="{stage}"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip,#suNext4'); pg.query_selector('#plSkip') and pg.click('#plSkip'); permissions(pg, *opts)
def finish(pg, plan='7'):
    pg.click(f'.su-plan[data-plan="{plan}"]'); pg.click('#suBtn'); pg.wait_for_function("Core.S.me && !location.hash.startsWith('#signup')"); pg.wait_for_timeout(700)

with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    # a child who fills it in alone: the learner's name and age first, then a parent, who agrees with the code (CHILD-SIGNUP-01)
    names = "s => [...document.querySelectorAll(s + ' option')].map(o => o.textContent)"
    pg = fresh(b); pg.wait_for_selector('#whoSelf'); ok('email của cha mẹ' in pg.inner_text('#whoSelf') and not pg.query_selector('#suChild'), 'who fills it in is asked first'); shot(pg, 'who'); pg.click('#whoSelf')
    ages = pg.evaluate(names, '#suYear')[1:]; ok(ages == [f'{Y - a} ({a} tuổi)' for a in range(4, 19)], f'the years of birth are those of 4 to 18 years, each with its age {ages[:1]} {ages[-1:]}'); ok(pg.query_selector('#suGrade').is_disabled(), 'the school year waits for the year of birth')
    pg.click('#suNext2'); ok(err(pg, 'họ tên'), 'the full name of the learner is needed'); pg.fill('#suChild', 'Nguyễn Minh An'); pg.click('#suNext2'); ok(err(pg, 'năm sinh'), 'and the year of birth')
    fits = lambda n: (pg.select_option('#suYear', str(Y - AGE(n))), pg.wait_for_timeout(250), pg.input_value('#suGrade'), [x[:7].strip() for x in pg.evaluate(names, '#suGrade')[1:]])[2:]   # new words are translated a moment later
    ok(fits(2) == ('Year 2 / Grade 1', ['Year 1', 'Year 2', 'Year 3', 'Khác']), f'a child of Stage 2: Year 2 is chosen, a year more or less is offered, no others {fits(2)}'); ok(fits(7)[0] == 'Year 7 / Grade 6', 'another year of birth, another school year'); shot(pg, 'learner')
    pg.click('#suNext2'); pg.wait_for_selector('#suEmail'); ok('cha mẹ' in pg.inner_text('h1') and 'cha mẹ' in pg.inner_text('.form').lower() and not pg.query_selector('#suParent'), 'under 16: name and address of a parent are asked for'); shot(pg, 'parent')
    pg.fill('#suEmail', 'lan@gmail.com'); pg.fill('#suPw', 'password123'); pg.click('#suNext1'); pg.wait_for_function("document.querySelector('.err').textContent.trim()"); ok(err(pg, 'họ tên cha mẹ'), 'no way on without the name of the parent'); pg.fill('#suName', 'Phạm Lan'); pg.fill('#suEmail', 'lan'); pg.click('#suNext1'); ok(pg.inner_text('.err') != '' and not pg.query_selector('#suCode'), 'nor without an address')
    pg.fill('#suEmail', 'lan@gmail.com'); pg.click('#suNext1'); pg.wait_for_selector('#suCode'); ok('Hỏi cha mẹ' in pg.inner_text('h1') and 'đồng ý' in pg.inner_text('#suAskP'), 'the child asks the parent for the code'); shot(pg, 'ask')
    pg.fill('#suCode', '111111'); pg.click('#suCodeOk'); pg.wait_for_function("/chưa đúng/.test(document.querySelector('.codebox .err').textContent)"); ok(not pg.query_selector('.su-stage'), 'a wrong code goes no further')
    pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); pg.wait_for_selector('.su-stage'); shot(pg, 'stages'); pg.click('#suNext3'); pg.click('#plSkip'); pg.wait_for_selector('#suNext4')
    ok(not pg.query_selector('.agbox') and 'muốn học' in pg.inner_text('.signup'), 'then the child is asked too: no boxes, no choices'); shot(pg, 'question'); pg.click('#suNext4'); pg.wait_for_selector('.su-plan'); finish(pg)
    ok(learner(pg) == {'consent_status': 'approved', 'nickname': 'An', 'certificate_name': 'Nguyễn Minh An', 'leaderboard_opt_in': False, 'report_weekly': None, 'parent_email': None} and pg.query_selector('#childGate') is None, f'the account is open at once {learner(pg)}')
    d = data(pg); ok({k for k in d if d[k]} == {'terms', 'privacy', 'parental_consent', 'child_yes'} and pg.evaluate("Core.S.choices.find(c => c.kind === 'parental_consent').actor") == 'parent', f'the parent agreed to the account, the child to learning, and nothing else is on {d}')
    # the same address again: another child of the family, with a login name (FAMILY-LOGIN-01)
    go(pg, 'settings'); pg.click('#moreKids button') if pg.is_visible('#moreKids') else pg.evaluate("document.querySelector('#moreKids button').click()"); pg.wait_for_selector('#suChild'); ok(pg.get_attribute('#whoParent', 'aria-pressed') == 'true', 'Settings: another child, filled in by the parent')
    pg.fill('#suChild', 'Nguyễn Gia Bảo'); pg.select_option('#suYear', str(Y - AGE(1))); pg.click('#suNext2'); pg.wait_for_selector('#suEmail'); ok(pg.input_value('#suEmail') == 'lan@gmail.com' and pg.input_value('#suName') == 'Phạm Lan', 'the parent is not asked twice'); account(pg, 'lan@gmail.com', 'Phạm Lan')
    ok('An đang học với lan@gmail.com' in pg.inner_text('#suTaken') and 'Bảo' in pg.inner_text('.signup'), 'the address is in use: whose account it is, and what Bảo gets'); shot(pg, 'taken'); pg.click('#suMore'); pg.wait_for_selector('.su-stage'); plans(pg, 1); finish(pg, '1'); pg.wait_for_selector('#suLogin'); name = pg.inner_text('#suLogin')
    ok(name.startswith('bao') and '@' not in name and pg.evaluate("Core.S.me.user.login") == name, f'the login name of the second child: {name}'); shot(pg, 'login-name', False); pg.click('.modal .btn.primary')
    ok(learner(pg)['nickname'] == 'Bảo' and pg.evaluate("Core.S.learners.length") == 1, 'an account of its own, with one learner'); go(pg, 'settings'); ok(name in pg.inner_text('#main'), 'Settings show the login name')
    into = lambda who: (pg.evaluate("Backend.signOut()"), pg.goto('about:blank'), pg.goto(B + '#signin'), pg.wait_for_selector('#siEmail'), pg.fill('#siEmail', who), pg.fill('#siPw', 'password123'), pg.click('#siBtn'), pg.wait_for_function("location.hash === '#home' && AtomicApp.st"), pg.wait_for_timeout(400), learner(pg)['nickname'])[-1]
    ok((into(name.upper()), into('lan@gmail.com')) == ('Bảo', 'An'), 'each child logs in: one with the login name, one with the address'); ok(not pg.errs, 'no page errors ' + str(pg.errs[:2])); pg.context.close()

    # the parent fills it in: the parent of a 16-year-old is sent the other way
    pg = fresh(b); pg.click('#whoParent'); ok(pg.query_selector('#suSchool') and not pg.query_selector('#suTown') and not pg.query_selector('#suParent'), 'the school is optional, the town is not asked')
    pg.fill('#suChild', 'Nguyễn Minh An'); pg.select_option('#suYear', str(Y - 16)); pg.click('#suNext2'); ok(err(pg, '16 tuổi chưa'), 'year of 16: asks whether the birthday has passed')
    pg.select_option('#su16', 'yes'); pg.click('#suNext2'); ok(err(pg, 'tự đăng ký'), 'already 16: the learner registers alone'); shot(pg, 'child')
    pg.select_option('#suYear', str(Y - AGE(7))); pg.click('#suNext2'); account(pg, 'mai@example.com'); pg.click('.su-stage[data-stage="7"]'); pg.click('#suNext3'); pg.click('#plSkip'); pg.wait_for_selector('#suTerms')
    NONE = "n => { const l = [...document.querySelectorAll('.agbox input')]; return l.length === n && l.every(x => !x.checked); }"; ok(pg.evaluate(NONE, 3), 'three boxes, none ticked in advance'); shot(pg, 'permissions')
    pg.click('#suNext4'); ok('cần để học' in pg.inner_text('.signup > .err'), 'the three needed ones are asked for')
    for i in ('#suGuardian', '#suTerms', '#suData'): pg.check(i)
    pg.click('#suNext4'); pg.wait_for_selector('#suNext5'); ok(pg.evaluate(NONE, 5), 'then five choices, none switched on in advance'); shot(pg, 'choices')
    WHY = "k => getComputedStyle(document.querySelector('#suOpt-' + k).closest('.agrow').querySelector('.why2')).display !== 'none'"; ok(not pg.evaluate(WHY, 'ai_text'), 'one line each'); pg.check('#suOpt-ai_text'); ok(pg.evaluate(WHY, 'ai_text') and 'Cloudflare' in pg.inner_text('.agrow:has(#suOpt-ai_text)'), 'what it means, and who gets it, opens with the switch')
    pg.click('.agrow:has(#suOpt-voice) .agmore'); ok(pg.evaluate(WHY, 'voice') and not pg.is_checked('#suOpt-voice'), 'and with the ? without switching it on')
    pg.click('.gback'); pg.wait_for_selector('#suTerms'); ok(pg.is_checked('#suGuardian') and pg.is_checked('#suData'), 'back: the ticks are kept'); pg.click('#suNext4'); pg.wait_for_selector('#suNext5'); ok(pg.is_checked('#suOpt-ai_text') and not pg.is_checked('#suOpt-voice'), 'forward: the choices too')
    pg.check('#suOpt-weekly_report'); pg.click('#suNext5'); pg.wait_for_selector('.su-plan'); finish(pg)
    # waiting for the child
    ok(learner(pg) == {'consent_status': 'pending', 'nickname': 'An', 'certificate_name': 'Nguyễn Minh An', 'leaderboard_opt_in': False, 'report_weekly': True, 'parent_email': 'mai@example.com'}, 'the profile waits for the child')
    ok(pg.query_selector('#childGate') is not None, '12 years old: the child is asked first'); shot(pg, 'gate')
    for r in ('v-3-1', 'ex-3-1', 'test', 'pc', 'words'): go(pg, r); ok(pg.query_selector('#childGate') is not None, f'closed before the yes: #{r}')
    ok(pg.evaluate("Object.values((JSON.parse(localStorage.getItem('atomic.v2')).progress || {})[AtomicApp.st.id] || {}).every(u => !Object.keys(u.items || {}).length && !Object.keys(u.video || {}).length)"), 'no learning is stored before the yes')
    for r in ('plans', 'settings', 'terms', 'privacy-kids'): go(pg, r); ok(pg.query_selector('#childGate') is None, f'open for the parent: #{r}')
    go(pg, 'home'); pg.click('#childNo'); pg.wait_for_selector('#childAsk'); ok(learner(pg)['consent_status'] == 'pending' and pg.evaluate("Backend.choices(AtomicApp.st.id).then(r => r[0].kind === 'child_yes' && r[0].given === false)"), 'the child may ask first, and that is logged')
    child_yes(pg); ok(learner(pg)['consent_status'] == 'approved', 'the child says yes'); go(pg, 'v-3-1'); ok(pg.query_selector('#childGate') is None, 'and the lessons open')
    d = data(pg); ok(d['ai_text'] and d['weekly_report'] and not d['voice'] and not d['ai_photo'] and not d['leaderboard'], 'only what the parent ticked is on')
    ok(pg.evaluate("(async()=>{ try { await navigator.mediaDevices.getUserMedia({audio:true}); return 'on' } catch (e) { return e.name } })()") == 'NotAllowedError', 'the microphone stays off')
    # the parent reads the report on another device: no login, so nothing happens to the child's session
    go(pg, 'settings'); pg.wait_for_selector('#reportLink'); href = pg.get_attribute('#reportLink', 'href'); store = pg.evaluate("localStorage['atomic.v2']")
    p2 = b.new_context(viewport={'width': 390, 'height': 844}).new_page(); p2.goto(B); p2.evaluate("s => localStorage['atomic.v2'] = JSON.stringify({ ...JSON.parse(s), session: null, me: null })", store); p2.goto(B + '?p=1' + href); p2.wait_for_selector('#reportView')
    ok('An’s week on Camday' in p2.inner_text('#reportView') and p2.evaluate("!Core.S.me") and 'mai@example.com' not in p2.inner_text('body'), 'the report opens by its link without signing in'); shot(p2, 'report')
    p2.evaluate("localStorage['camday.lang'] = 'vi'"); p2.reload(); p2.wait_for_selector('#reportView'); ok('Tuần học của An' in p2.inner_text('#reportView'), 'and speaks the language of the page, also when the letters are in English (MAIL-EN-01)')
    ok(pg.evaluate("Backend.me().then(m => !!m)") , 'the child stays signed in')
    # Settings: on needs the parent's code, off does not
    go(pg, 'settings'); pg.wait_for_selector('#choicesCard'); shot(pg, 'settings')
    pg.click('#ch-voice'); pg.wait_for_selector('.modal #suCode'); ok('m***@example.com' in pg.inner_text('.modal'), 'the code goes to the parent, the address half hidden'); shot(pg, 'switch', False)
    pg.fill('.modal #suCode', '000000'); pg.click('.modal #suCodeOk'); pg.wait_for_timeout(300); ok(not pg.evaluate("Core.may('voice')"), 'a guess does not switch it on')
    pg.fill('.modal #suCode', '123456'); pg.click('.modal #suCodeOk'); pg.wait_for_function("Core.may('voice')"); ok(pg.evaluate("(async()=>{ const s = await navigator.mediaDevices.getUserMedia({audio:true}); s.getTracks().forEach(t => t.stop()); return true })()"), 'with the code the microphone works')
    pg.wait_for_selector('#ch-ai_text:checked'); pg.click('#ch-ai_text'); pg.wait_for_function("!Core.may('ai_text')"); ok(not pg.query_selector('.modal'), 'off at once, no code')
    pg.wait_for_selector('#ch-weekly_report:checked'); pg.click('#ch-weekly_report'); pg.wait_for_function("!Core.may('weekly_report')"); pg.wait_for_timeout(200); ok(learner(pg)['parent_email'] is None and not learner(pg)['report_weekly'], 'no reports: no address kept for them'); ok(pg.query_selector('#reportLink') is None and pg.evaluate("h => Backend.reportView(h.slice(8))", href) is None, 'and the link is dead'); p2.context.close()
    ok(pg.query_selector('#setBoard').is_disabled(), 'the child cannot show the nickname without the parent')
    pg.click('#choiceLog summary'); log = pg.inner_text('#choiceLog'); ok('Học sinh · Con đồng ý: đồng ý' in log and 'Cha mẹ · ' in log and 'yes' not in log, 'the log says who chose what'); ok(pg.evaluate('ATOMIC_CONFIG.legalVersion') in log, 'and for which version')
    ok(not pg.errs, 'no page errors ' + str(pg.errs[:2])); pg.context.close()

    # 6: the parent decides alone
    pg = fresh(b); signup(pg, 'six@example.com', stage=1, age=6); finish(pg, '1'); ok(learner(pg)['consent_status'] == 'approved' and pg.query_selector('#childGate') is None, '6 years old: no question to the child'); pg.context.close()
    # just 16: alone, decides alone, reports need an address
    pg = fresh(b); about(pg, 'Lê Minh Cam', 16); ok(not pg.query_selector('#suName') and pg.query_selector('#suParent'), '16: only the own address is needed'); account(pg, 'teen@example.com'); ok([x.get_attribute('data-stage') for x in pg.query_selector_all('.su-stage:not([aria-disabled])')] == ['9'] and 'IGCSE' in pg.inner_text('#suFit'), '16: Stage 9 is the highest stage, and the page says why'); plans(pg, 9, 'leaderboard'); finish(pg, '9'); l = learner(pg)
    ok(l['consent_status'] == 'not_required' and l['nickname'] == 'Cam' and l['leaderboard_opt_in'], '16: own account, own choice')
    go(pg, 'settings'); pg.click('#ch-voice'); pg.wait_for_function("Core.may('voice')"); ok(not pg.query_selector('.modal'), '16: no code needed'); pg.context.close()

    # an account a child made before the rules: a reminder, the parent confirms, results are kept, then the child is asked
    pg = fresh(b); pg.evaluate("(async()=>{ await Backend.signUp({email:'old@example.com',password:'password123',name:'Bo Old',birthYear:new Date().getFullYear()-12,grade:'Year 7',stage:7}); Core.S; const k=Object.keys(localStorage).find(k=>/accounts/.test(localStorage[k])); const D=JSON.parse(localStorage[k]); D.accounts['old@example.com'].consents=[]; localStorage[k]=JSON.stringify(D); })()"); pg.goto(B + '#home'); pg.wait_for_selector('#familyBanner'); shot(pg, 'banner', False)
    pg.evaluate("Backend.saveProgress(AtomicApp.st.id, 'stage7-unit03', { items: { q1: { done: true } }, days: [] })"); pg.click('#familyBanner a'); pg.wait_for_selector('#cfName'); shot(pg, 'confirm')
    pg.fill('#cfName', 'Phạm Bố'); pg.fill('#cfEmail', 'bo@example.com'); [pg.check(i) for i in ('#suGuardian', '#suTerms', '#suData')]; pg.click('#cfNext'); pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); child_yes(pg)
    ok(learner(pg)['consent_status'] == 'approved' and pg.query_selector('#familyBanner') is None and pg.evaluate("Backend.loadProgress(AtomicApp.st.id, 'stage7-unit03').then(p => !!p.items.q1)"), 'an older account: confirmed, nothing lost'); pg.context.close()

    # the order, the contract, asking for a refund
    pg = fresh(b, payos=True); signup(pg, 'buy@example.com'); pg.click('.su-plan[data-plan="17"]'); pg.click('#suBtn'); pg.wait_for_selector('#orderBox'); t = pg.inner_text('#orderBox')
    for x in ('Toán Stage 7', 'Ngày bắt đầu', 'Ngày hết hạn', '1.250.000đ', '125.000đ', '1.375.000đ', 'không tự gia hạn'): ok(x in t, 'the order shows ' + x)
    shot(pg, 'order'); pg.click('#payosPay'); ok('tích ô đồng ý' in pg.inner_text('#payos .err') and not pg.evaluate("Backend.orders(AtomicApp.st.id).then(o => o.length)"), 'no order without the tick')
    pg.click('#orderEdit'); pg.wait_for_selector('#termPick'); ok(pg.url.endswith('#plans-1') and pg.input_value('#wizStage') == '7', 'the order can be changed')
    pg.select_option('#wizStage', '8'); pg.wait_for_timeout(300); go(pg, 'plans-4'); pg.wait_for_selector('#orderAgree'); ok('Toán Stage 8' in pg.inner_text('#orderBox'), 'also the Stage, before anything is paid'); go(pg, 'plans-1'); pg.select_option('#wizStage', '7'); pg.wait_for_timeout(300); go(pg, 'plans-4'); pg.wait_for_selector('#orderAgree')
    pg.check('#orderAgree'); pg.click('#payosPay'); pg.wait_for_selector('#paidWelcome', timeout=20000); ok(learner(pg)['consent_status'] == 'pending', 'paid while the child has not been asked yet')
    pg.evaluate("document.querySelectorAll('.modal-bg').forEach(x => x.remove())"); go(pg, 'settings'); pg.wait_for_selector('#ordersCard a'); pg.click('#ordersCard a'); pg.wait_for_selector('#contract'); c = pg.inner_text('#contract'); shot(pg, 'contract')
    for x in ('Hợp đồng cung cấp dịch vụ học trực tuyến', '0110603466', 'Trần Thị Mai', 'buy@example.com', '1.375.000đ', 'Đổi gói, dừng gói', 'Bảo vệ dữ liệu cá nhân', pg.evaluate('ATOMIC_CONFIG.legalVersion'), 'Lưu Quang Nghĩa', datetime.date.today().strftime('%-d/%-m/%Y')): ok(x.lower() in c.lower(), 'the contract has ' + x)
    with pg.expect_download() as dl: pg.click('#contractSave')
    f = open(dl.value.path(), encoding='utf-8').read(); ok(dl.value.suggested_filename.startswith('Hop-dong-Camday-') and 'Trần Thị Mai' in f and '15. Ngôn ngữ' in f, 'and can be downloaded whole')
    pg.click('#contractAsk'); pg.fill('#askWhy', 'Chọn nhầm Stage'); pg.click('.modal .btn.primary'); pg.wait_for_selector('#requestReceipt'); ok('Mã yêu cầu' in pg.inner_text('#requestReceipt') and pg.evaluate("Backend.reports().then(r => r[0].kind + r[0].message)").startswith('refundĐơn '), 'a request gets a number and carries the sums'); shot(pg, 'receipt', False)
    U = lambda *a: pg.evaluate("a => AtomicApp.family.unused(a[0], a[1], a[2], new Date(a[3]))", list(a))
    ok(U(1375000, '2027-01-01T10:00', '2027-07-02T10:00', '2027-03-02T23:59') == {'all': 182, 'left': 122, 'back': 922000}, 'unused part: the example of the policy'); ok(U(1375000, '2027-01-01', '2027-07-02', '2027-01-01T08:00')['back'] == 1375000 and U(1375000, '2027-01-01', '2027-07-02', '2027-09-01')['back'] == 0, 'first day: all of it; after the end: nothing')
    ok(not pg.errs, 'no page errors ' + str(pg.errs[:2])); pg.context.close()

    # policy pages: on a Vietnamese page Vietnamese first, English one press away; every inner link leads somewhere
    pg = fresh(b)
    for r in ('terms', 'payment', 'refund', 'privacy', 'privacy-kids', 'cookies', 'contact'):
        go(pg, r); pg.wait_for_selector('#legalLang'); vi = pg.inner_text('h1'); shot(pg, 'legal-' + r); pg.click('#legalLang'); pg.wait_for_timeout(350); en = pg.inner_text('h1'); ok(vi != en and 'In force from' in pg.inner_text('#legalVer'), f'#{r}: {vi} / {en}'); pg.click('#legalLang'); pg.wait_for_timeout(250)
        for h in set(pg.evaluate("[...document.querySelectorAll('#main a[href^=\"#\"]')].map(a => a.getAttribute('href').slice(1))")): ok(h in ('terms', 'payment', 'refund', 'privacy', 'privacy-kids', 'contact', 'pricing', 'help', 'cookies'), f'link #{h}')
    # a version to come: announced on the Terms page with what is new; the text in force stays until its day
    nxt = pg.evaluate('ATOMIC_CONFIG.legalNext')
    if nxt:
        go(pg, 'terms'); box = pg.inner_text('#legalNext'); now = pg.inner_text('#legalVer'); ok('trò chơi ngữ pháp' in box and '/'.join(reversed(nxt.split('-'))) in box and box.split('. ')[1] not in now, 'the coming version is announced: ' + box[:80])
        shot(pg, 'legal-next'); pg.click('#legalNext button'); pg.wait_for_timeout(350); ok('/'.join(reversed(nxt.split('-'))) in pg.inner_text('#legalVer') and pg.inner_text('.legal').count('trò chơi ngữ pháp') == 2, 'the whole new version can be read')
        pg.click('#legalNext button'); pg.wait_for_timeout(350); ok(pg.inner_text('#legalVer') == now, 'and back to the one in force')
    ok(not pg.errs, 'no page errors ' + str(pg.errs[:2])); b.close()
print(f'{n - len(bad)} of {n} passed'); sys.exit(1 if bad else 0)
