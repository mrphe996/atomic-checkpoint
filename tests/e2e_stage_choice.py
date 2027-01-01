"""Which stage a family signs up for, and whose quiz result goes with it (PLACE-STAGE-01): the suggested stage follows the learner's age and school year until the family chooses
one itself, and a stage that does not fit the age cannot be chosen (AGE-STAGE-01); a result belongs to the stage that was asked; an unfinished second try says which result counts; results that disagree are shown side by side first."""
import json, os, sys
from playwright.sync_api import sync_playwright
from family_help import AGE, Y, learner, account, permissions, child_yes, ask, leave, start_quiz, run_quiz, percent
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def about(pg, email, who, n=9):   # a learner of the usual age for Stage n, as far as the stages
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel'); pg.evaluate("location.hash='signup'"); learner(pg, 'An', AGE(n), who); account(pg, email)
def back(pg, sel):
    while not pg.query_selector(sel): pg.click('.signup .gback')
def on(pg): pg.click('#suNext2'); pg.click('#suNext1'); pg.wait_for_selector('.su-stage')   # from the learner to the stages: the address has been confirmed already
def year(pg, n, name=None):   # back to the learner: another year of birth, perhaps another school year, and on to the stages
    back(pg, '#suYear'); pg.select_option('#suYear', str(Y - AGE(n))); name and pg.select_option('#suGrade', name); on(pg)
chosen = lambda pg: [x.get_attribute('data-stage') for x in pg.query_selector_all('.su-stage.on')]
usual = lambda pg: [x.get_attribute('data-stage') for x in pg.query_selector_all('.su-stage:has(.su-tag)')]
def stage(pg, n): pg.click(f'.su-stage[data-stage="{n}"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip')
def home(pg, plan):   # the account is made with one subject; the first page
    pg.click(f'.su-plan[data-plan="{plan}"]'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(900)
    return pg.evaluate("JSON.parse(JSON.stringify((Core.S.states || {}).placement || null))"), pg.evaluate("Object.values(JSON.parse(localStorage.getItem('camday.placement') || '{}'))[0] || null")   # the results that wait on the device for a child's yes
free = lambda pg: [x.get_attribute('data-stage') for x in pg.query_selector_all('.su-stage:not([aria-disabled])')]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(reduced_motion='reduce', viewport={'width': 390, 'height': 844}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    for who in ('parent', 'self'):
        about(pg, f'st-{who}@example.com', who); a = chosen(pg), usual(pg)
        year(pg, 5); c = chosen(pg), usual(pg); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); keys = [x.get_attribute('data-pl') for x in pg.query_selector_all('[data-pl]')]
        ok(a == (['9'], ['9']) and c == (['5'], ['5']) and keys == ['4', '14', '24'], f'T1 {who}: the year of birth is corrected, so the stage goes from 9 to 5 and the quiz asks Stage 4 {a} {c} {keys}')
        year(pg, 5, 'Other'); d = chosen(pg), usual(pg); ok(d == (['5'], ['5']), f'T2 {who}: "Other" as the school year: the stage follows the age {d}')
        ok(free(pg) == ['4', '5', '6'], f'T2b {who}: one stage below and one above can be chosen, the others cannot {free(pg)}')
        pg.click('.su-stage[data-stage="9"]', force=True); ok(chosen(pg) == ['5'] and 'does not fit the age' in pg.inner_text('#suOwn'), f'T2c {who}: a stage that does not fit says so when it is tapped')
        pg.click('.su-stage[data-stage="6"]'); year(pg, 5, 'Year 4 / Grade 3'); t = pg.inner_text('.signup')
        ok(chosen(pg) == ['6'] and usual(pg) == ['4'] and 'You chose Stage 6' in t and 'Stage 4' in t.split('You chose Stage 6')[1][:90], f'T3 {who}: a stage the family tapped stays, and the page says that another one is usual {chosen(pg)} {usual(pg)}')
        pg.click('.su-stage[data-stage="4"]'); ok('You chose' not in pg.inner_text('.signup'), f'T4 {who}: the usual stage chosen, the note goes')
        year(pg, 8); ok(chosen(pg) == ['8'] and free(pg) == ['7', '8', '9'], f'T4b {who}: a stage tapped for another age does not stay {chosen(pg)} {free(pg)}')

    # a result belongs to the stage that was asked
    for who in ('self', 'parent'):
        about(pg, f'st2-{who}@example.com', who, 8); stage(pg, 9); run_quiz(pg, 28); pg.click('#plGo'); pg.wait_for_selector('#suNext4')
        pg.click('.gback'); stage(pg, 7); pct = '%' in pg.inner_text('.pl-subj'); pg.click('#plSkip'); permissions(pg); got, wait = home(pg, 27)
        ok(not pct and got is None and wait is None and pg.query_selector('#gapCard') is None, f'T5 {who}: a Stage 8 quiz, then Stage 7 without a quiz: no result of Stage 8 goes with the account ({got and got["quiz_stage"]}, {wait and wait["quiz_stage"]})')
    about(pg, 'st3@example.com', 'self', 8); stage(pg, 9); run_quiz(pg, 28); pg.click('#plGo'); pg.wait_for_selector('#suNext4')
    pg.click('.gback'); stage(pg, 7); pg.click('.gback'); stage(pg, 9); t = pg.inner_text('[data-pl="28"]'); pg.click('#plSkip'); permissions(pg); got, _ = home(pg, 29)
    ok('0%' in t and got and got['quiz_stage'] == 8 and got['chose_stage'] == 9 and list(got['results']) == ['28'], f'T6 Back at Stage 9 the result is there again and goes with the account ({t.split()})')
    about(pg, 'st6@example.com', 'parent'); stage(pg, 9); run_quiz(pg, 28); pg.click('#plGo'); permissions(pg); got, wait = home(pg, 29); child_yes(pg); pg.wait_for_timeout(600); then = pg.evaluate("Core.S.states.placement")
    ok(got is None and wait and wait.get('quiz_stage') == 8 and then and then['chose_stage'] == 9 and list(then['results']) == ['28'], 'T6 parent: the result waits on the device until the child agrees, then it is kept')
    about(pg, 'st4@example.com', 'self'); stage(pg, 9); run_quiz(pg, 28); pg.click('#plRedo'); pg.click('#plYes'); permissions(pg); got, _ = home(pg, 28)
    ok(got and got['quiz_stage'] == 8 and got['chose_stage'] == 8 and pg.query_selector('#gapCard') is not None, 'T7 "Study Stage 8 again" keeps the result of Stage 8')
    pg.evaluate("Object.assign(Core.S.states.placement, { chose_stage: 4 }); location.hash='map'"); pg.wait_for_timeout(400); pg.evaluate("location.hash='home'"); pg.wait_for_timeout(900)
    ok(pg.query_selector('#gapCard') is None, 'T8 An account that got the result of another stage before the repair does not see its units')

    # three quizzes in one sign-up: of the two results that fit the stage, the later one goes with the account, whatever was asked after it (PLACE-STAGE-02; Codex, 31 Dec 2026)
    for first, second, odd, final, want in ((8, 9, 7, 8, 8), (9, 8, 7, 8, 7), (7, 8, 9, 7, 7)):   # stages chosen, each with the quiz of the stage before; then the quiz of a stage that does not fit, and back to the last stage
        about(pg, f'st7{first}{second}@example.com', 'self', 8)
        for n in (first, second, odd): stage(pg, n); run_quiz(pg, 20 + n - 1); pg.click('#plGo'); pg.wait_for_selector('#suNext4'); pg.click('.gback'); pg.wait_for_selector('.su-stage')
        stage(pg, final); pg.click('#plSkip'); permissions(pg); got, _ = home(pg, 20 + final)
        ok(got and got['quiz_stage'] == want and got['chose_stage'] == final, f'T8b Quizzes of Stage {first - 1}, {second - 1} and {odd - 1}, then Stage {final}: the result of Stage {want} counts ({got and got["quiz_stage"]})')

    # a second try left open, and results that disagree
    about(pg, 'st5@example.com', 'self'); stage(pg, 9); run_quiz(pg, 28, lambda i: True); was = percent(pg)
    pg.click('#plAgain'); pg.wait_for_selector('#plNext', timeout=30000); [pg.click('#plNext') for _ in range(int(pg.inner_text('.plbox h1').split(' of ')[1]))]; pg.wait_for_selector('#plFew'); t = pg.inner_text('.plbox-body')
    ok(was == 100 and 'earlier result' in t and '100%' in t, 'T9 A second try left open says that the earlier result counts'); pg.click('#plClose'); pg.wait_for_selector('#plSkip')
    ok('100%' in pg.inner_text('[data-pl="28"]'), 'T10 The list shows the same result')
    run_quiz(pg, 18); one = pg.inner_text('#plGo'); pg.click('#plGo'); pg.wait_for_timeout(300); s = pg.inner_text('.signup')
    ok('Stage 9 plan' not in one and pg.query_selector('#plSkip') is not None and pg.query_selector('.plbox') is None, f'T11 Mathematics weak, English strong: the way on leads to both results first ("{one.strip()}")')
    ok(all(x in s for x in ('Mathematics', 'English', 'Stage 8 again first', 'You can start Stage 9')) or 'ready for Stage 9' in s, 'T12 Each subject has its own advice there')
    ok('one stage' in s and 'Study Stage 8 again' in s and 'Continue to Stage 9' in s and pg.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'), 'T13 It says why the two stages differ, both ways are open, and it fits a phone')
    pg.screenshot(path='/tmp/pl_two.png', full_page=True); pg.click('#plSkip'); permissions(pg); ok(pg.query_selector('.su-plan[data-plan="29"]') is not None, 'T14 The family decides: Stage 9')

    # subjects whose advice differs are compared first, whichever way the family leaves a result (PLACE-BOTH-01)
    def most_open(pg, k):   # the first question of every unit wrong, the others right: possible, but most units are open
        n, was = start_quiz(pg, k), None
        for _ in range(n): u = pg.inner_text('.pl-un'); pg.evaluate('r => __ans(r)', u == was); was = u; pg.click('#plNext')
        pg.wait_for_selector('#plScore')
    for name, one, two in (('weak and strong', lambda: run_quiz(pg, 18), 'Stage 8 again first'), ('most units open and strong', lambda: most_open(pg, 18), 'most Stage 8 units are not secure')):
        about(pg, f'st8{len(name)}@example.com', 'self'); stage(pg, 9); one(); said = pg.inner_text('#plAdvice'); pg.click('#plMore'); run_quiz(pg, 28, lambda i: True); ways = []
        for b1 in ('#plGo', '#plRedo'):
            if not pg.query_selector(b1): continue
            pg.click(b1); pg.wait_for_timeout(200)
            if pg.query_selector('#plNo'): pg.click('#plNo'); pg.wait_for_timeout(200)
            t = pg.inner_text('#plSum') if pg.query_selector('#plSum') and not pg.query_selector('.plbox') else ''; ways.append((b1, two in t and 'ready for Stage 9' in t))
            if not ways[-1][1]: break
            pg.click('[data-pl="28"]'); pg.wait_for_selector('#plScore')
        ok(two in said and all(x for _, x in ways), f'T25 Mathematics and English, {name}: both advices stand side by side before the next step, on every way {ways}')

    # two children of one computer, each with a quiz of their own: whoever says yes first, each gets the results of the quiz they took (PLACE-CHILD-01)
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel'); pg.evaluate("history.replaceState(null, '', '/')"); mine = lambda: pg.evaluate("Object.entries(((Core.S.states || {}).placement || {}).results || {}).map(([k, r]) => k + ': ' + r.pct).join()")
    def child(mail, name, k, right):
        pg.evaluate("location.hash = 'signup'"); learner(pg, name, AGE(k % 10 + 1), 'parent'); account(pg, mail); stage(pg, k % 10 + 1); run_quiz(pg, k, right); pct = percent(pg)
        pg.click('#plGo'); permissions(pg); pg.click(f'.su-plan[data-plan="{k + 1}"]'); pg.click('#suBtn'); pg.wait_for_selector('#childYes'); return f'{k}: {pct}'
    def out(): pg.evaluate('Backend.signOut()'); pg.wait_for_timeout(300); pg.goto(BASE + '#welcome'); pg.reload(); pg.wait_for_timeout(1200)
    def again(mail): pg.evaluate("location.hash = 'signin'"); pg.wait_for_selector('#siEmail'); pg.fill('#siEmail', mail); pg.fill('#siPw', 'password123'); pg.click('#siBtn'); pg.wait_for_function("location.hash === '#home'"); pg.wait_for_timeout(1000)
    a = child('mum1@example.com', 'An', 28, lambda i: i % 2 == 0); out(); c = child('mum2@example.com', 'Binh', 4, lambda i: i % 4 > 0); child_yes(pg); pg.wait_for_timeout(900); c2 = mine(); out(); again('mum1@example.com'); child_yes(pg); pg.wait_for_timeout(900); a2 = mine()
    ok((a, c) == (a2, c2), f'T16 An had a quiz, then Binh; Binh says yes first: each account has its own results {(a, a2)} {(c, c2)}'); out()
    d = child('mum3@example.com', 'Chi', 4, lambda i: i % 4 > 0); pg.evaluate('Backend.childSays(Core.cur().id, true)'); pg.reload(); pg.wait_for_function("location.hash === '#home' && !document.querySelector('#childGate')"); pg.wait_for_timeout(1000); d2 = mine(); pg.reload(); pg.wait_for_timeout(1500)
    ok(d == d2 == mine() and pg.evaluate("localStorage.getItem('camday.placement')") is None, f'T17 The yes was given on another device: the results arrive when the dashboard opens where they wait, and nothing stays behind {(d, d2, mine())}')

    # the sign-up after a reload and in another language: what was typed and the quizzes are still there, never the password or the code (PLACE-KEEP-01)
    ctx = b.new_context(reduced_motion='reduce', viewport={'width': 1100, 'height': 844}); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.add_init_script("{ const s = sessionStorage.getItem('camday.signup'); if (s) localStorage.setItem('seen', (localStorage.getItem('seen') || '') + s + '\\n'); }")   # what one page leaves for the next
    def opened(): pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel'); pg.evaluate("localStorage.removeItem('seen'); history.replaceState(null, '', '/#signup'); dispatchEvent(new HashChangeEvent('hashchange'))"); pg.wait_for_selector('#whoParent')   # without ?reset, which clears the demo at every load
    def lang(l): pg.locator('.langpill select:visible').first.select_option(l); pg.wait_for_function(f"document.documentElement.lang.startsWith('{l}') && document.querySelector('.signup h1')", timeout=15000)
    has = lambda *ids: [pg.input_value(i) if pg.query_selector(i) else None for i in ids]; seen = lambda: pg.evaluate("localStorage.getItem('seen') || ''")
    KID, MUM = ('#suChild', '#suYear', '#suGrade', '#suSchool'), ('#suName', '#suEmail', '#suPw'); y = str(Y - AGE(9))
    opened(); pg.click('#whoParent'); pg.fill('#suChild', 'An'); pg.select_option('#suYear', y); pg.fill('#suSchool', 'Test School'); lang('vi'); one = has(*KID)
    ok(one == ['An', y, 'Year 9 / Grade 8', 'Test School'], f'T18 Another language on the first page: what was typed about the learner is still there {one}')
    pg.click('#suNext2'); pg.wait_for_selector('#suPw'); pg.fill('#suName', 'Linh Pham'); pg.fill('#suEmail', 'keep@example.com'); pg.fill('#suPw', 'password123'); lang('en'); two = has(*MUM)
    ok(two == ['Linh Pham', 'keep@example.com', ''], f'T19 The page about the parent, not sent yet: the same after a change of language, but without the password {two}')
    account(pg, 'keep@example.com', 'Linh Pham'); opened_it = pg.evaluate("AtomicApp.UI.su.ticket")
    if two[0]:
        stage(pg, 9); run_quiz(pg, 28, lambda i: i % 3 > 0); pct = percent(pg); pg.click('#plMore'); start_quiz(pg, 18)
        for _ in range(3): pg.evaluate('__ans(true)'); pg.click('#plNext')
        q = pg.get_attribute('.pl-q', 'data-qid'); pg.reload(); pg.wait_for_selector('#plNext', timeout=20000); at = pg.inner_text('.plbox-n').split(' / ')[0], pg.get_attribute('.pl-q', 'data-qid') == q; leave(pg); shown = pg.inner_text('[data-pl="28"]')
        ok(at == ('4', True) and f'{pct}%' in shown, f'T20 A reload in the fourth question of the second quiz: it goes on there, and the result of the first one stands {at} {shown.split()}')
        pg.click('#plSkip'); permissions(pg); pg.reload(); pg.wait_for_selector('.su-plan'); pg.click('.su-plan[data-plan="29"]'); pg.click('#suBtn'); pg.wait_for_selector('#suPw'); e = pg.inner_text('.signup .err'), has(*MUM)
        pg.fill('#suPw', 'password123'); pg.click('#suNext1'); pg.wait_for_selector('#suCode'); pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); pg.wait_for_selector('.su-plan'); pg.click('#suBtn'); pg.wait_for_selector('#childYes'); w = pg.evaluate("Object.values(JSON.parse(localStorage.getItem('camday.placement')))[0].results['28'].pct"); left = pg.evaluate("sessionStorage.getItem('camday.signup')")
        ok('confirm your email' in e[0] and e[1] == ['Linh Pham', 'keep@example.com', ''] and w == pct and left is None, f'T21 At the end the password is asked for again, with a new code; then the account is made at once, with the result ({e[0]!r}, {w}%)')
        kept = [json.loads(x) for x in seen().split('\n') if x]   # one for every page that went. A question may speak of a ticket, so the fields and the very values are looked for
        ok(opened_it and len(kept) > 3 and all(x['child'] == 'An' and not {'password', 'ticket', 'ticketFor'} & set(x) for x in kept) and not [x for x in ('password123', '123456', opened_it) if x in seen()], f'T22 Neither the password nor the code, nor the pass that the code gave, was ever left in the browser ({len(kept)} pages)')
    opened(); pg.click('#whoParent'); pg.fill('#suChild', 'An'); pg.evaluate("location.hash = 'home'"); pg.wait_for_selector('#lpSel'); pg.reload(); pg.wait_for_selector('#lpSel'); pg.evaluate("location.hash = 'signup'"); pg.wait_for_selector('#whoParent'); gone = pg.query_selector('#suChild') is None and seen() == ''
    opened(); learner(pg, 'An', AGE(7)); pg.fill('#suEmail', 'keep5@example.com'); pg.reload(); pg.wait_for_selector('#whoSelf'); alone = pg.query_selector('.whocard.on') is None and seen() == ''
    ok(gone and alone, f'T23 Nothing is kept when the sign-up was left, or of a child under 16 who fills it in alone {(gone, alone)}')
    learner(pg, 'An', AGE(7)); account(pg, 'keep5@example.com'); pg.reload(); pg.wait_for_selector('.su-stage'); ok(chosen(pg) == ['7'], f'T23b Once a parent has given the code, a reload keeps it {chosen(pg)}')
    # only a reload gives back what was typed. After another site in the same tab, by Back or with the address typed again, the next user of the computer finds an empty sign-up (PLACE-KEEP-02)
    opened(); learner(pg, 'An', AGE(9), 'parent'); account(pg, 'keep3@example.com'); ways = []
    for way in (pg.go_back, lambda: pg.goto(BASE + '#signup')): pg.goto(BASE + 'preview/unit03.html'); way(); pg.wait_for_selector('#whoParent,.su-stage'); ways.append(has('#suChild', '#suName', '#suEmail'))
    ok(ways == [[None] * 3] * 2, f'T26 Another site, then Back or the address again: nothing of the family stands there {ways}')
    # inside the site the password goes as soon as the sign-up is left; the rest stays, and typed again it is enough (PLACE-KEEP-03)
    opened(); learner(pg, 'An', AGE(9), 'parent'); account(pg, 'keep4@example.com'); pg.evaluate("location.hash = 'help'"); pg.wait_for_timeout(500); pg.evaluate("location.hash = 'signup'"); pg.wait_for_selector('.su-stage'); back(pg, '#suEmail'); one = has(*MUM); pg.fill('#suPw', 'password123'); pg.click('#suNext1'); pg.wait_for_selector('.su-stage')
    ok(one == ['Trần Thị Mai', 'keep4@example.com', ''], f'T27 Left for another page and opened again: name and address are there, the password is not {one}')
    # a sign-up begun for one child that goes on for another: with another name and another year of birth the quiz of the first one stays behind; a corrected name keeps it (PLACE-CHILD-02)
    def child2(name, n): back(pg, '#suChild'); pg.fill('#suChild', name); pg.select_option('#suYear', str(Y - AGE(n))); on(pg); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); return pg.inner_text('.signup h1')
    stage(pg, 9); run_quiz(pg, 28, lambda i: i % 3 > 0); pg.click('#plGo'); pg.wait_for_selector('#suTerms'); one, two = child2('Anh', 9), child2('Binh', 8)
    ok(one == 'Your quiz results' and two == 'Check your Stage 7 first?' and not pg.evaluate("(AtomicApp.UI.su.quizAt || []).length"), f'T28 An has a quiz: called Anh the result stays, with the name and the year of Binh it does not {(one, two)}')
    opened(); learner(pg, 'An', AGE(2), 'parent'); account(pg, 'keep2@example.com'); stage(pg, 2); ask(pg, "q => (q.tap || {}).part === 'listen' && q.id"); start_quiz(pg, 21); heard = []; pg.on('request', lambda r: heard.append(r.url) if '/media/practice/' in r.url else None)
    pg.reload(); pg.wait_for_timeout(4000); ok(any('/practice/s21/' in x for x in heard), f'T24 A quiz of English 1 loaded again still has the voice of its guide {heard[:2]}')
    ok(not errs, 'T15 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
