"""Question Bank: a visitor must log in; a learner without the course must buy it; another stage stays locked until 70 % of the practice and Unit Tests are done."""
import glob, json, os, re, sys
from playwright.sync_api import sync_playwright
from family_help import account, permissions
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#stage-5'); pg.wait_for_timeout(2500); pg.evaluate("location.hash='bank'"); pg.wait_for_timeout(800)
    ok(pg.query_selector('#guestWall') is not None and pg.query_selector('.qbacts') is None and 'Log in' in pg.inner_text('#guestWall'), 'B1 A visitor sees no questions and is asked to log in')
    pg.evaluate("location.hash='topic'"); pg.wait_for_timeout(500); ok(pg.query_selector('#guestWall') is not None, 'B2 Revise by topic asks a visitor to log in too')
    pg = b.new_context(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce').new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#signup'); pg.wait_for_selector('#whoParent')
    account(pg, 'Bea Bank', 'bea@example.com'); pg.wait_for_selector('#suYear')
    pg.select_option('#suYear', index=3); pg.select_option('#suGrade', 'Year 7 / Grade 6'); pg.fill('#suSchool', 'Test School'); pg.click('#suNext2'); pg.wait_for_selector('.su-stage')
    pg.click('.su-stage[data-stage="7"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip,#suTerms'); (pg.click('#plSkip') if pg.query_selector('#plSkip') else None, permissions(pg))
    pg.wait_for_selector('.su-plan'); pg.click('.su-plan[data-plan="7"]'); pg.click('#suBtn'); pg.wait_for_function("location.hash==='#home'"); pg.wait_for_timeout(1200)
    pg.evaluate("location.hash='bank'"); pg.wait_for_selector('.qbacts', timeout=15000); ok(pg.query_selector('#guestWall,#stageLocked,#addCourse') is None, 'B3 A learner with the course sees the Question Bank')
    pg.evaluate("Core.enrolled = () => false"); pg.evaluate("location.hash='x';location.hash='bank'"); pg.wait_for_selector('#addCourse', timeout=15000)   # e.g. a course that has ended
    ok(pg.query_selector('.qbacts') is None, 'B4 Without the course: no questions, a button to buy it')
    pg.evaluate("Core.learnerStage = () => 9"); pg.evaluate("location.hash='x';location.hash='bank'"); pg.wait_for_selector('#stageLocked', timeout=15000)
    t = pg.inner_text('#stageLocked'); ok('You must finish 70% of the practice and 70% of the Unit Tests' in t and pg.query_selector('.qbacts') is None, 'B5 A learner of another stage: locked with the 70 % practice and Unit Test rule')
    ok(not errs, 'B6 No page errors ' + '; '.join(errs[:3]))
    # what counts for the next Stage (MOVE-ON-02): Science 9 and English 9 bought; Reading and Extra of English are optional and stand for nothing else
    C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web', 'content'); opt, cnt = {}, {}
    for f in sorted(glob.glob(C + '/stage29-unit*.json')):
        u = os.path.basename(f)[:-5]; S = json.load(open(f, encoding='utf-8'))['sections']; cnt[u] = [q['id'] for s in S for k in ('req', 'prac', 'adv', 'ext') for q in s.get(k) or []]
        opt[u] = [q['id'] for s in S for q in (s.get('more') or []) + ([s['rd']['first'], *s['rd']['close'], *s['rd']['lang'], s['rd']['write']] if s.get('rd') else [])]
    n, m = sum(map(len, cnt.values())), sum(u['qs'] for u in json.load(open(C + '/stage9.json', encoding='utf-8'))['units'])
    pg = b.new_context(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce').new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && Core.C')
    pg.evaluate("(async () => { await Backend.signUp({ email: 'mo@example.com', password: 'password123', name: 'Mo', birthYear: 2012, grade: 'Year 9', stage: 9, country: 'VN', schoolOther: 'Test School' }); await Core.boot(Core.C); await Core.enrol(9, '0'); })()"); pg.wait_for_timeout(800)
    lock = lambda: (pg.evaluate("location.hash='x';location.hash='stage-8'"), pg.wait_for_selector('#stageLocked', timeout=15000), pg.wait_for_timeout(300), pg.inner_text('#stageLocked'))[-1]
    ok('optional' not in lock(), 'B7 Science only: nothing about the optional parts of English')
    pg.evaluate("Core.enrol(29, '0')"); pg.wait_for_timeout(800)
    done = lambda ids: pg.evaluate("ids => { for (const [u, l] of Object.entries(ids)) Core.S.states[u] = { items: Object.fromEntries(l.map(i => [i, { done: true, ok: true, tries: 1 }])) }; }", ids)
    done(opt); t = lock(); ok(re.search(r'Practice done\s+0% / 70%', t) and 'Reading and Extra are optional' in t, f'B8 All {sum(map(len, opt.values()))} optional questions of English 9 done: 0% of the practice, and the card says why')
    done({u: cnt[u] + opt[u] for u in cnt}); t = lock(); left = -(-(n + m) * 7 // 10) - n
    ok(re.search(rf'Practice done\s+{n * 100 // (n + m)}% / 70%', t) and f'{left} practice questions' in t, f'B9 All of English and no Science: {n * 100 // (n + m)}%, {left} questions still to do')
    pg.evaluate("Core.switchStage(29)"); pg.wait_for_timeout(1500); done(opt); core = cnt['stage29-unit01'][:len(json.load(open(C + '/stage29-unit01.json', encoding='utf-8'))['sections'][0]['req'])]
    pg.evaluate("ids => { Core.cur().items = Object.fromEntries(ids.map(i => [i, { done: true, ok: true, tries: 1 }])); }", core + opt['stage29-unit01'])
    pg.evaluate("location.hash='u-1'"); pg.wait_for_selector('.u4topic'); t = pg.locator('.u4topic').first.inner_text(); ok(re.search(rf'\b0/\d+ · {len(core)}/{len(core)} Core', t), 'B10 The lesson card counts its Medium questions, not every question done')
    pg.evaluate("location.hash='ex-1-1'"); pg.wait_for_selector('.flevels'); t = ' '.join(pg.inner_text('.flevels').split()); ok(re.search(r'Reading Optional · \d+/\d+', t) and re.search(r'Extra Optional · \d+/\d+', t) and 'Medium Practice' in t, 'B11 The practice room says which levels are optional')
    pg.goto(BASE + '#bank'); pg.wait_for_selector('#bankUnits'); pg.evaluate("ids => { for (const [u, l] of Object.entries(ids)) Core.S.states[u] = { items: Object.fromEntries(l.map(i => [i, { done: true }])) }; location.hash='x'; location.hash='bank'; }", opt); pg.wait_for_timeout(1200)
    ok(pg.locator('#bankUnits .bunit').nth(1).inner_text().split()[-1].startswith('0/') and re.search(r'\d+ questions, \d+ of them optional', pg.inner_text('#bankSummary')), 'B12 The Question Bank counts the same questions and names the optional ones')
    ok(not errs, 'B13 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
