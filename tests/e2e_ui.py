"""Loading feedback, the course switcher, the Mathematics Stage 9 lock and the Question Bank filters.
Mathematics Stage 9 is locked by the test itself (config.js is patched with lockedStages = [19])."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE if os.path.exists(os.path.join(HERE, 'family_help.py')) else os.path.join(HERE, '..', 'tests')]
from playwright.sync_api import sync_playwright
from family_help import sign_up, permissions
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def signup(pg):
    pg.evaluate("location.hash='signup'"); pg.wait_for_timeout(300)
    sign_up(pg, 'Uma Interface', 'ui@example.com', school='Test School')
    pg.click('.su-stage[data-stage="7"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip,#suTerms'); (pg.click('#plSkip') if pg.query_selector('#plSkip') else None, permissions(pg)); pg.wait_for_selector('.su-plan'); pg.click('.su-plan[data-plan="7"]'); pg.click('.su-plan[data-plan="17"]')
    ok(pg.inner_text('#suTotal').strip() == 'US$95' and len(pg.query_selector_all('.su-plan.subj.on')) == 2, 'U27 Two subjects (Science + Mathematics, no ESL) cost US$95')
    pg.click('.su-plan[data-plan="27"]'); ok(pg.inner_text('#suTotal').strip() == 'US$119', 'U28 Ticking all three subjects gives the whole-stage price')
    pg.click('.su-plan[data-plan="27"]'); ok(pg.inner_text('#suTotal').strip() == 'US$95', 'U30 A second tap takes a subject out and the price follows')
    pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'")
    ok(pg.evaluate("Core.enrolled(7) && Core.enrolled(17) && !Core.enrolled(27)"), 'U29 Sign-up enrols in exactly the ticked subjects')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(reduced_motion='reduce', viewport={'width': 1300, 'height': 900}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    # these checks need Mathematics Stage 9 locked (LOCKED_STAGES=19); the default config opens every course since 26/11/2026
    def lock19(route):
        r = route.fetch(); route.fulfill(response=r, body=r.text() + '\nwindow.ATOMIC_CONFIG.lockedStages = [19];\n')
    pg.route('**/config.js', lock19)
    # a returning visitor who last studied Mathematics Stage 9 lands on Science while it is locked
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
    pg.evaluate("localStorage.setItem('atomic.stage','19')"); pg.reload(); pg.wait_for_selector('#lpSel')
    ok(pg.evaluate("Core.STAGE") == 7 and pg.evaluate("Core.stageLocked(19)"), 'U1 Mathematics Stage 9 is locked; a saved stage 19 opens Stage 7')
    pg.wait_for_timeout(600); ok(pg.query_selector('#splash') is None, 'U2 The loading screen goes away once the page is drawn')
    ok(pg.evaluate("typeof Loading.overlay === 'function' && typeof Loading.skeleton === 'function'"), 'U3 Loading helpers are in place')
    signup(pg)
    sw = pg.query_selector('#stageSwitch')
    ok(sw is not None and len(pg.query_selector_all('#stageSwitch .sw')) == pg.evaluate('Core.STAGES.length') and pg.query_selector('#stageSwitch .sw.on[data-stage="7"]') is not None, 'U4 Dashboard shows the course switcher with Stage 7 current')
    ok(pg.query_selector('#stageSwitch .sw.locked[data-stage="19"]') is not None, 'U5 Mathematics Stage 9 shows as locked in the switcher')
    pg.evaluate("document.querySelector('#stageSwitch .sw[data-stage=\"19\"]').click()"); pg.wait_for_timeout(500)
    ok(pg.evaluate("Core.STAGE") == 7, 'U6 Clicking the locked course does not switch')
    pg.evaluate("location.hash='stage-19'"); pg.wait_for_timeout(700)
    ok(pg.query_selector('#stageSoon') is not None and pg.evaluate("Core.STAGE") == 7, 'U7 The Mathematics Stage 9 page says coming soon')
    pg.evaluate("location.hash='checkout-19'"); pg.wait_for_timeout(700)
    ok(pg.query_selector('#payBtn') is None, 'U8 Mathematics Stage 9 cannot be bought while locked')
    ok(pg.evaluate("Core.switchStage(19).then(()=>'open',e=>e.message)") == 'locked', 'U9 Switching to stage 19 in code is refused')
    pg.evaluate("location.hash='courses-maths'"); pg.wait_for_timeout(700)
    ok(pg.evaluate("[...document.querySelectorAll('.ccard')].some(c => /Coming soon/.test(c.innerText) && (c.querySelector('.cclv b') || {}).innerText === '9')"), 'U10 The course list shows Mathematics Stage 9 as coming soon')
    # enrol Stage 8 and switch through the switcher
    pg.evaluate("location.hash='checkout-8'"); pg.wait_for_timeout(900)
    ok(pg.query_selector('#stageLocked') is not None and pg.query_selector('#payBtn') is None and '70% of the practice' in pg.inner_text('#stageLocked'), 'U25 One stage per learner: Stage 8 is locked for a Stage 7 learner until 70% of the practice and Unit Tests are done')
    pg.evaluate("location.hash='stage-9'"); pg.wait_for_timeout(900); ok(pg.query_selector('#stageLocked') is not None, 'U26 Another stage page shows the lock and the 80% progress')
    pg.evaluate("Backend.devMultiStage(Core.cur().id); Core.S.multiStage = true")   # the rest of this test studies several stages as a tester
    pg.evaluate("location.hash='checkout-8'"); pg.wait_for_timeout(600); pg.click('#payBtn'); pg.wait_for_function("Core.STAGE===8", timeout=8000)
    pg.evaluate("location.hash='bank'"); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('#stageSwitch .sw[data-stage=\"7\"]').click()"); pg.wait_for_function("Core.STAGE===7", timeout=8000); pg.wait_for_timeout(500)
    ok(pg.evaluate("location.hash") == '#bank' and pg.query_selector('#bankFilters') is not None, 'U11 Switching course keeps you on the Question Bank')
    # Question Bank filters
    n0 = int(pg.inner_text('#bankCount').split()[0])
    # four-level course: the bank is exactly the 38 Practice questions of each lesson, filtered by Level (no old sets or difficulty)
    ok(n0 == 38 * pg.evaluate("Core.C.sections.length") and pg.query_selector('#bf-diff') is None, f'U12a The bank lists only the 38 Practice questions of each lesson ({n0})')
    pg.click('.qbtabs[data-k="tier"] .chip[data-v="H"]'); pg.wait_for_timeout(250); lab = pg.inner_text('#bankCount'); n1 = int(lab.split()[0])
    ok(n1 == 10 * pg.evaluate("Core.C.sections.length") and f'of {n0}' in lab and pg.get_attribute('.qbtabs[data-k="tier"] .chip[data-v="H"]', 'aria-pressed') == 'true', f'U12 Level filter narrows the list and shows its count ({n0} → {n1}, {lab!r})')
    pg.click('.qbtabs[data-k="sec"] .chip >> nth=1'); pg.wait_for_timeout(250); n2 = int(pg.inner_text('#bankCount').split()[0])
    ok(n2 == 10 and [x.inner_text().split()[0] for x in pg.query_selector_all('.qbpill')] == ['1.1'] and pg.get_attribute('.qbtabs[data-k="tier"] .chip[data-v="H"]', 'aria-pressed') == 'true', 'U13 Filters combine: the open tab says the level, a pill the name of the topic')   # Stages 7-9 since 1 Jan 2027; two pills before
    pg.click('.qbpill button'); pg.wait_for_timeout(250)
    ok(len(pg.query_selector_all('.qbpill')) == 0 and pg.get_attribute('.qbtabs[data-k="sec"] .chip[data-v="all"]', 'aria-pressed') == 'true', 'U14 Removing a pill clears that filter')
    pg.fill('#bankSearch', 'zzzz-no-such-words'); pg.wait_for_timeout(500)
    ok(pg.inner_text('#bankCount').startswith('0') and pg.query_selector('.qbempty') is not None, 'U15 Live search with no match explains what to do')
    pg.click('#bankClear'); pg.wait_for_timeout(300)
    ok(int(pg.inner_text('#bankCount').split()[0]) == n0 and pg.eval_on_selector('#bankSearch', 'e=>e.value') == '', 'U16 Clear all restores every question')
    pg.click('.qbfold'); pg.select_option('#bankSort', 'hard'); pg.wait_for_timeout(250)   # Stages 7-9: the other filters are folded until they are wanted
    first = pg.eval_on_selector('#bankTable .lbrow[data-q]', 'e=>e.dataset.q'); fd = pg.evaluate(f"Core.C.sections.flatMap(s=>PracticeLevels.practiceList(s)).find(x=>x.q.id==='{first}').lvl")
    ok(fd == 'C', 'U17 Sorting hardest first puts a Challenge question at the top')
    rows = len(pg.query_selector_all('#bankTable .lbrow[data-q]'))
    if pg.query_selector('#bankMore'): pg.click('#bankMore'); pg.wait_for_timeout(300)
    ok(rows <= 40 and len(pg.query_selector_all('#bankTable .lbrow[data-q]')) > rows or n0 <= 40, 'U18 Long lists load 40 at a time with Show more')
    pg.check('#bankTable .lbrow[data-q] input >> nth=0'); pg.check('#bankTable .lbrow[data-q] input >> nth=1'); pg.wait_for_timeout(150)
    ok('(2)' in pg.inner_text('#bankPick') and not pg.eval_on_selector('#bankPick', 'e=>e.disabled'), 'U19 Ticking questions enables “Practice ticked (2)”')
    pg.click('#bankPick'); pg.wait_for_timeout(800)
    ok(pg.evaluate("location.hash") == '#drill', 'U20 Practice ticked opens a drill with the chosen questions')
    # mobile: the switcher scrolls and the filters can be folded
    pg.set_viewport_size({'width': 390, 'height': 800}); pg.evaluate("location.hash='bank'"); pg.wait_for_timeout(800)
    fold = pg.query_selector('.qbfold'); ok(fold is not None and fold.is_visible(), 'U21 On a phone the filters can be hidden')
    # Stage 7 practice opens in the full-screen practice room: leaving with Core questions left asks first, then lets the learner go
    pg.evaluate("(()=>{const st=Core.cur(); const s=Core.C.sections[0]; const vs=Core.vstate(st,s.id); vs.completed=true; s.stops.forEach(x=>vs.stops[x.id]={done:true,tries:1}); Core.persist();})()")
    pg.evaluate("location.hash='ex-1-1'"); pg.wait_for_timeout(900)
    room = pg.query_selector('.froom') is not None and pg.query_selector('#lv-E') is not None and pg.query_selector('#reportQ') is not None
    pg.evaluate("location.hash='home'"); pg.wait_for_timeout(500)
    asked = pg.query_selector('#leaveAnyway') is not None and 'Not finished yet' in pg.inner_text('.modal')
    pg.click('#leaveAnyway'); pg.wait_for_timeout(500)
    ok(room and asked and pg.evaluate("location.hash") == '#home', 'U23 Stage 7 practice opens in the practice room; leaving with Core left asks first, then is allowed')
    # the sidebar course menu lists only the learner's own courses (3 at a time) and suggests the next stage only after finishing
    pg.set_viewport_size({'width': 1300, 'height': 900}); pg.evaluate("location.hash='u-1'"); pg.wait_for_selector('#tocCourse'); pg.click('#tocCourse'); pg.wait_for_timeout(300)
    one = pg.eval_on_selector_all('.tcoursebox .tmenu .it:not(.tadd)', "els=>els.filter(e=>e.offsetParent).length")
    pg.evaluate("Core.S.enrolments=[7,8,9,3,4,5].map(s=>({stage:s,status:'active'}))"); pg.evaluate("location.hash='home'"); pg.wait_for_timeout(500)
    pg.evaluate("location.hash='u-1'"); pg.wait_for_selector('#tocCourse'); pg.wait_for_timeout(400); pg.click('#tocCourse'); pg.wait_for_timeout(300)
    shown = pg.eval_on_selector_all('.tcoursebox .tmenu > a.it:not(.tadd)', "els=>els.filter(e=>e.offsetParent).map(e=>e.getAttribute('href'))")
    ok(one <= 3 and len(shown) == 4 and shown[0] == '#stage-8' and shown[-1] == '#courses' and pg.query_selector('.tshowall') is not None and pg.query_selector('.tnext') is None,
       'U24 The sidebar course menu shows only the learner\'s own courses (3 + "Show all"), no suggestion before finishing')
    pg.evaluate("Core.S.enrolments=[]")
    shut = lambda b, m: (pg.click(b), pg.wait_for_timeout(100), pg.is_visible(m), pg.mouse.click(700, 890), pg.wait_for_timeout(100), not pg.is_visible(m))[2::3] == (True, True)
    ok(all([shut('#whoBtn', '#userMenu'), shut('#whoBtn', '#userMenu'), shut('#stagesBtn', '#stagesMenu')]), 'U30 A press beside the account menu or the stages menu closes it, every time (IOS-MENU-01)')
    pg.set_viewport_size({'width': 390, 'height': 800}); pg.locator('.tocbtn:visible').first.click(); up = pg.is_visible('.toc'); pg.click('.toc .tocbtn'); ok(up and not pg.is_visible('.toc'), 'U31 On a phone the list of the course has a button that closes it')
    got = pg.evaluate("""()=>{ const out = []; for (const seed of ['a', 'b', 'c', 'd', 'e', 'f']) { let v = null; const d=document.createElement('div'); document.body.append(d); QE.renderBody({id:'l'+seed,type:'mcq',prompt:'Which letter?',options:[{t:'R'},{t:'P'},{t:'Q'}],pts:1}, d, {seed,onChange(x){ v = x; }}); const b=[...d.querySelectorAll('.opt')]; b[0].click(); out.push(b.map(x => x.textContent.match(/[PQR]/)[0]).join('') + v); d.remove(); } return out; }""")
    ok(got == ['PQR1'] * 6, f'answers that are letters of the picture stand in its order P, Q, R; the answer sent is still the place in the question (LETTER-ORDER-02) {got}')
    line = pg.evaluate("""()=>{ const d=document.createElement('div'); document.body.append(d); QE.renderBody({id:'o',type:'order',prompt:'Order',items:['a','b','c','d'],pts:1}, d, {seed:3,resp:['b','a','d','c'],onChange(){}});
      const L=()=>[...d.querySelectorAll('.order li')]; L()[2].querySelector('.mv').click(); const k=L().findIndex(x=>x.contains(document.activeElement)); d.remove(); return k; }"""); ok(line == 1, 'U32 "Put in order" by keys: the keys stay on the line that moved')
    at = """()=>{ const h=document.createElement('div'); h.style.cssText='position:absolute;left:0;top:0;width:min(806px,100vw)'; document.body.append(h);
      QE.renderBody({id:'pic1',type:'mcq',prompt:'Which?',options:['one','two','three','four'].map((t,i)=>({t,ok:!i})),fig:{kind:'scene',bg:'lab',of:['@testtube']}}, h, {seed:1});
      const f=h.querySelector('.fig').getBoundingClientRect(), o=h.querySelector('.opt').getBoundingClientRect(); h.remove(); return [o.right <= f.left, o.top < f.bottom, Math.round(f.height), document.body.classList.contains('tiny')]; }"""
    small = pg.evaluate(at); pg.set_viewport_size({'width': 1300, 'height': 900}); wide = pg.evaluate(at)
    read = pg.evaluate(at.replace("bg:'lab',of:['@testtube']", "h:200,art:[['@testtube',240,90,130]],text:[['a test tube',240,180,18]]"))
    ok(wide[:2] == [True, True] and wide[2] <= 160 and small[:2] == [False, False] and small[2] <= 200 and not wide[3] and read[0] is False, f'U33 A scene stands beside the answers on a wide screen and is low on a phone; a picture with words in it keeps its size (PIC-SIDE-01) {wide} {small} {read}')
    ok(not errs, 'U22 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
