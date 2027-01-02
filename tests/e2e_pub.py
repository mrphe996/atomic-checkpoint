"""The pages for visitors and parents in the refined look (UX-c5, 1 Jan 2027): courses, prices and the steps to the payment, schools, help, contact, policies, news, certificates, log in, sign up, a wrong address, the end of every page.
P1 yellow marks the one next step of a page and nothing else, also in the bar above it. P2 a finger and an eye go over every control (the rules of tests/e2e_look.py: 44 px, nothing covered, no name cut, contrast, no page wider than the screen), light and dark.
P3 nothing is lost: nine courses with their three ways, the plans, the form for schools, the eighteen links at the end of a page. P4 an address that leads nowhere says so, and every known address still opens. P5 four steps to the payment, nothing is paid.
P6 Stages 1-6 keep their look. Usage: BASE=http://localhost:8765/ python3 tests/e2e_pub.py"""
import os, re, sys
ROOT = next(p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tests'), os.path.dirname(os.path.abspath(__file__))) if os.path.exists(os.path.join(p, 'e2e_look.py'))); sys.path.insert(0, ROOT)
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; errs = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
LOOK = re.search(r'LOOK = r"""(.*?)"""', open(os.path.join(ROOT, 'e2e_look.py'), encoding='utf-8').read(), re.S)[1]
YELLOW = """() => [...document.querySelectorAll('#app *')].filter(e => !e.closest('svg,.demobar,.lvx,.avatar') && e.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true }) && getComputedStyle(e).backgroundColor === 'rgb(255, 229, 85)').map(e => e.id ? '#' + e.id : (e.closest('[id]') || { id: '' }).id + ' ' + e.innerText.trim().slice(0, 24))"""
PAGES = {'courses': '#signUpLink', 'courses-maths': '#signUpLink', 'courses-esl': '#signUpLink', 'pricing': 'plan12 Choose 1 year', 'schools': '#orgReqSend', 'help': '#signUpLink', 'contact': '#signUpLink', 'terms': '#signUpLink', 'privacy-kids': '#signUpLink', 'news': '#signUpLink',
         'verify': '#vfBtn', 'no-such-page': 'nowhere Go to the home page', 'stage-7': '#stageNext', 'signin': '#siBtn', 'forgot': '#fpSend', 'signup': None}
KNOWN = 'home welcome courses level pricing schools help contact news verify terms privacy privacy-kids payment refund cookies signin signup forgot challenge games'.split()
LEARNER = 'home strengths target review words unit test tests checkpoint result remedial map xp profile topic bank drill cert settings plans stage-7 pc-7 course-maths-9 game-quiz chl-junior'.split()
FOOT = {'#courses', '#pricing', '#verify', '#signin', '#schools', 'sim/', '#welcome', '#news', '#help', '#contact', '#terms', '#payment', '#refund', '#privacy', '#privacy-kids', '#cookies'}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    def page(w, h, dark=False):
        pg = fakevideo(nostory(b.new_context(viewport={'width': w, 'height': h}, is_mobile=w < 700, has_touch=w < 1400, reduced_motion='reduce').new_page())); pg.on('pageerror', lambda e: errs.append(str(e)[:160])); pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
        if dark: pg.evaluate("AtomicTheme.setMode('dark')")
        return pg
    def go(pg, r): pg.evaluate(f"location.hash='{r}'"); pg.wait_for_timeout(1300 if r.startswith('stage-') else 450); pg.evaluate("document.querySelectorAll('.toast').forEach(e => e.remove())")
    for w, h in ((390, 844), (820, 1180), (1440, 900)):
        pg = page(w, h); loud, bad = [], []
        for r, want in PAGES.items():
            go(pg, r); y = pg.evaluate(YELLOW); loud += [] if y == ([want] if want else []) else [(r, y)]; bad += [(r, x) for x in pg.evaluate(LOOK, [w < 1400, True, ''])[:4]]
        ok(not loud, f'P1 {w} px: one yellow button on a page, the right one {loud}'); ok(not bad, f'P2 {w} px: {len(PAGES)} pages, every control can be reached and read {bad[:6]}')
        go(pg, 'courses'); cards = pg.evaluate("[...document.querySelectorAll('.ccard')].map(c => { const k = c.id.slice(9); return !!c.querySelector(`a[href=\"#stage-${k}\"]`) && !!c.querySelector(`a[href=\"#checkout-${k}\"]`) && !!c.querySelector(`[data-free=\"${k}\"]`) && /units/.test(c.textContent); })"); ok(cards == [True] * 9, f'P3 {w} px: nine stages, each with its course, its free lesson and its price {cards}')
        if w < 981:
            shut = pg.evaluate("[...document.querySelectorAll('.ccfoot')].some(e => e.offsetParent)"); pg.click('#stageCard7 .cclv'); ok(not shut and pg.is_visible('#stageCard7 .ccfoot .btn') and pg.get_attribute('#stageCard7 .cclv', 'aria-expanded') == 'true', f'P3 {w} px: a stage is one line until it is pressed')
            bad = pg.evaluate(LOOK, [True, True, '#stageCard7']); ok(not bad, f'P2 {w} px: an open stage {bad[:4]}'); last = pg.evaluate("document.querySelector('#stageCard6').getBoundingClientRect().bottom"); ok(last < h, f'P3 {w} px: all stages of Primary on the first screen ({last:.0f} of {h})')
        else: ok(pg.evaluate("[...document.querySelectorAll('.ccfoot')].every(e => e.offsetParent)") and not pg.is_visible('.cclv'), f'P3 {w} px: everything stands beside the stage')
        links = pg.evaluate("[...document.querySelectorAll('.foot a')].map(a => a.getAttribute('href'))"); ok(FOOT <= set(links) and len([x for x in links if x.startswith('#') or x == 'sim/']) == 18 and any('dmca.com' in x for x in links) and any(x.startswith('tel:') for x in links) and any(x.startswith('mailto:') for x in links) and pg.is_visible('.foot #langPick'), f'P3 {w} px: the eighteen links, the language, the badge, telephone and e-mail at the end of a page')
        pg.click('#stageCard7 [data-free="7"]'); pg.wait_for_function("location.hash === '#v-3-1'", timeout=20000); ok(pg.evaluate('Core.STAGE') == 7, f'P3 {w} px: "Unit 3 free" opens lesson 3.1 of that course')
        pg.context.close()
    pg = page(390, 844, True); bad = [(r, x) for r in ('courses', 'pricing', 'schools', 'verify', 'signin', 'signup', 'help', 'no-such-page', 'stage-7') for x in (go(pg, r), pg.evaluate(LOOK, [True, True, '']))[1][:4]]; ok(not bad, f'P2 dark: words can be read, also on the white button in the bar {bad[:6]}')
    pg.context.close(); pg = page(1280, 800)
    lost = [r for r in KNOWN if (go(pg, r), pg.query_selector('#nowhere'))[1]]; ok(not lost, f'P4 every known address still opens for a visitor {lost}')
    go(pg, 'pricing'); ok([pg.inner_text(f'#{i} .price') for i in ('planFree', 'plan6', 'plan12')] == [pg.evaluate("'$0'"), pg.evaluate("ATOMIC_CONFIG.stagePrice"), 'US$69'] and len(pg.query_selector_all('.plan .planpts li')) == 16, 'P3 three plans with the prices of the site and all that they open'); pg.click('#plan12 .btn'); pg.wait_for_selector('#whoParent'); ok(pg.evaluate("location.hash") == '#signup', 'P3 a plan leads a visitor to the sign-up')
    go(pg, 'schools'); ok(len(pg.query_selector_all('#orgReqForm :is(input,select,textarea)')) == 7 and len(pg.query_selector_all('.schlist li')) == 4 and pg.query_selector('#orgNext') is not None, 'P3 schools: four reasons, seven fields, what happens next'); pg.click('#orgReqSend'); ok(pg.evaluate("document.activeElement.id") == 'orgReqOrg', 'P3 schools: an empty form is not sent, the first mistake has the focus')
    go(pg, 'verify'); pg.fill('#vfCode', 'AE-S7-2026-FAKE0000'); pg.click('#vfBtn'); pg.wait_for_selector('.vform .banner'); ok('No certificate has this code' in pg.inner_text('.vform'), 'P3 a certificate is checked in the head of its page')
    go(pg, 'no-such-page'); ok(pg.evaluate("location.hash") == '#no-such-page' and 'This page does not exist' in pg.title(), 'P4 a wrong address says so, in the page and in the tab'); pg.click('#nowhere .btn'); pg.wait_for_selector('#lpSel, .h2-stages'); ok(True, 'P4 and leads to the home page')
    # a learner of Stage 7 without a plan: the four steps, nothing is paid
    pg.evaluate("(async () => { await Backend.signUp({ email: 'pub@example.com', password: 'password123', name: 'Sam Look', birthYear: new Date().getFullYear() - 12, grade: 'Year 7 / Grade 6', country: 'VN', schoolOther: 'Camday' }); await Core.boot(Core.C); await Core.ensureOwnStage(true); location.hash = 'home'; })()"); pg.wait_for_function("Core.S.me && Core.cur()", timeout=20000); pg.wait_for_timeout(1200)
    lost = [r for r in LEARNER if (go(pg, r), pg.query_selector('#nowhere'))[1]]; ok(not lost, f'P4 every known address still opens for a learner {lost}')
    steps = []; go(pg, 'plans-1'); mark = lambda s: pg.evaluate("s => [...document.querySelectorAll(s)].map(e => getComputedStyle(e, '::after').borderRadius === '50%' && (e.getAttribute('aria-checked') || e.getAttribute('aria-pressed')))", s)
    pg.click('.termcard[data-term="6m"]'); pg.wait_for_timeout(150); pg.mouse.move(2, 2); steps.append((pg.evaluate(YELLOW), mark('.termcard'))); pg.click('#wizNext'); pg.wait_for_selector('.wizsub'); pg.click('.wizsub[data-pick="7"]'); pg.wait_for_timeout(150); pg.mouse.move(2, 2); steps.append((pg.evaluate(YELLOW), mark('.wizsub')))
    pg.click('#wizNext'); pg.wait_for_selector('.wizpay'); pg.click('.wizpay[data-pay="intl"]'); pg.wait_for_timeout(150); pg.mouse.move(2, 2); steps.append((pg.evaluate(YELLOW), mark('.wizpay'))); pg.click('#wizNext'); pg.wait_for_selector('#wizPay'); pg.mouse.move(2, 2); pg.wait_for_timeout(200); steps.append((pg.evaluate(YELLOW), []))
    ok(steps == [(['#wizNext'], ['true', 'false']), (['#wizNext'], ['false', 'true', 'false', 'false']), (['#wizNext'], ['false', 'true']), (['#wizPay'], [])], f'P5 four steps: one yellow button and a round mark at the chosen one {steps}'); go(pg, 'checkout-7'); ok(pg.evaluate(YELLOW) == ['#payBtn'] and 'paying' in pg.get_attribute('#wrap', 'class'), 'P5 the page that pays for one course has one yellow button'); ok(not pg.evaluate("Core.myCourses().length"), 'P5 nothing was bought on the way')
    # Stages 1-6 are as they were: the map, its head and the end of its page
    pg.context.close(); pg = page(1280, 800); go(pg, 'stage-4'); pg.wait_for_selector('#isleMap'); ok(pg.evaluate("[document.querySelector('#wrap').className.includes('pub'), document.querySelector('.foot').className, getComputedStyle(document.querySelector('.band')).borderTopWidth, !!document.querySelector('#isleMap')]") == [False, 'foot', '3px', True], 'P6 the map of Stage 4, its head and the end of its page are as before')
    ok(not errs, f'P9 no page error {errs[:3]}'); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)} passed, {len(bad)} failed'); sys.exit(bool(bad))
