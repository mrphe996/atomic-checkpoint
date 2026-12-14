"""Profile header (preview): Camday-drawn avatar and cover, achievement frames; locked until a course is bought. Server on :8765."""
import os, sys, datetime
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
SIGNUP = """(async()=>{ await Backend.signUp({email:'pro@example.com',password:'password123',name:'Minh Anh',birthYear:2014,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); location.hash='home'; })()"""
def days(end, n):   # n consecutive study days ending on `end`
    return [(end - datetime.timedelta(days=i)).isoformat() for i in range(n)]
def profile(pg):
    pg.evaluate("location.hash='home'"); pg.wait_for_timeout(300); pg.evaluate("location.hash='profile'"); pg.wait_for_selector('#badgeCert', timeout=8000)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx = b.new_context(viewport={'width': 1200, 'height': 900}); errs = []
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#heroStart'); pg.evaluate(SIGNUP); pg.wait_for_timeout(1500)
    # not bought yet: everything shown locked
    profile(pg)
    ok(pg.query_selector('#profileLock') is not None and pg.query_selector('#pickCover') is None, 'P1 No course: the header says "Enrol to unlock" and the cover cannot be changed')
    ok(pg.eval_on_selector_all('.bframe', 'n => n.length') >= 6 and pg.eval_on_selector_all('.bframe.locked', 'n => n.length') == pg.eval_on_selector_all('.bframe', 'n => n.length'), 'P2 No course: every achievement frame is shown locked')
    pg.click('#pickAvatar'); pg.wait_for_timeout(500)
    ok(pg.query_selector('.pickgrid') is None and pg.evaluate("location.hash").startswith('#plans'), 'P3 No course: tapping the avatar goes to the plans, no picker')
    # buy Stage 7 Science
    pg.evaluate("Core.enrol(7, '0')"); pg.wait_for_timeout(1200); profile(pg)
    ok(pg.query_selector('#profileLock') is None and pg.query_selector('#pickCover') is not None and pg.query_selector('.bframe.locked') is None, 'P4 With a course: unlocked, the cover can be changed')
    ok(all(pg.query_selector(s) for s in ['#badgeCourse7', '#badgeStreak7', '#badgeStreak30', '#badgeStreak100', '#badgeLevel', '#badgeCert']), 'P5 Frames: course journey, 7/30/100-day streak, level, certificates')
    # choose an avatar and a cover
    pg.click('#pickAvatar'); pg.wait_for_selector('.pickgrid.pk-avatar'); n = pg.eval_on_selector_all('.pickgrid.pk-avatar .pickitem', 'n => n.length')
    pg.click('.pickitem[data-pick="fox"]'); pg.wait_for_timeout(800)
    ok(n == 12 and pg.query_selector('#whoBtn svg[aria-label="Fox"]') is not None and pg.query_selector('#pickAvatar svg[aria-label="Fox"]') is not None, f'P6 12 avatars to choose from; the fox shows in the top bar and on the profile ({n})')
    pg.click('#pickCover'); pg.wait_for_selector('.pickgrid.pk-cover'); n = pg.eval_on_selector_all('.pickgrid.pk-cover .pickitem', 'n => n.length')
    pg.click('.pickitem[data-pick="space"]'); pg.wait_for_timeout(800)
    saved = pg.evaluate("Backend.learners().then(L => L.find(l => l.id === Core.cur().id)).then(l => [l.avatar, l.cover])")
    ok(n == 6 and saved == ['fox', 'space'], f'P7 6 covers; the choice is saved on the learner {saved}')
    pg.goto(BASE + '?again=1#profile'); pg.wait_for_selector('#badgeCert', timeout=10000)
    ok(pg.query_selector('#pickAvatar svg[aria-label="Fox"]') is not None and 'rgb(27,31,75)' in pg.inner_html('.profcover').replace(' ', ''), 'P8 After a reload the fox and the space cover are still there')
    # streaks: the longest run counts, so a won frame stays won
    today = datetime.date.today()
    pg.evaluate(f"Core.cur().days = {days(today - datetime.timedelta(days=60), 31) + [today.isoformat()]}"); profile(pg)
    won = lambda i: pg.get_attribute(i, 'data-won') == '1'
    ok(won('#badgeStreak7') and won('#badgeStreak30') and not won('#badgeStreak100') and 'Best streak: 31 days' in pg.inner_text('#badgeStreak30'), 'P9 A 31-day run two months ago still wins the 7- and 30-day frames; 100 is not won')
    ok('69 days to go' in pg.inner_text('#badgeStreak100'), 'P10 The 100-day frame says how many days are left (69)')
    # phone width: nothing wider than the screen
    pg.set_viewport_size({'width': 375, 'height': 812}); pg.wait_for_timeout(400)
    ok(pg.evaluate("document.documentElement.scrollWidth") <= 376, 'P11 Phone width: the profile fits the screen')
    pg.set_viewport_size({'width': 1200, 'height': 900})
    # Vietnamese
    pg.evaluate("localStorage.setItem('camday.lang','vi')"); pg.goto(BASE + '?again=2#profile'); pg.wait_for_selector('#badgeCert', timeout=10000); pg.wait_for_timeout(1200)
    t = pg.inner_text('#profileHead')
    ok('Đổi ảnh bìa' in t and 'Chứng chỉ' in t and 'chuỗi' in t.lower(), 'P12 In Vietnamese the header and frames are translated')
    pg.evaluate("localStorage.setItem('camday.lang','en')")
    ok(not errs, 'P13 No page errors ' + ' | '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG)-len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
