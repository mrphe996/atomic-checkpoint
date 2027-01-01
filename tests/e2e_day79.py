"""The dashboard, the bar with the subjects and the list of units in Stages 7–9 (DAY-79-01, 1 Jan 2027): yellow is the one thing to do next, the main button names its step and goes there, the open subject is the tab of the
page under it, nothing is lost, nothing is cut, 44 px for a finger; Stages 1–6 keep their page. Usage: python3 tests/e2e_day79.py"""
import os, re, sys
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tests'); sys.path.insert(0, T)
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
LOOK = re.search(r'LOOK = r"""(.*?)"""', open(os.path.join(T, 'e2e_look.py'), encoding='utf-8').read(), re.S).group(1)   # the finger and the eye of the look test
UP = "async ([mail, paid]) => { await Backend.signUp({ email: mail, password: 'password123', name: 'Dana', birthYear: new Date().getFullYear() - 12, grade: 'Year 7', stage: 7, country: 'VN', schoolOther: 'Camday' }); await Core.boot(Core.C); for (const k of paid) await Core.enrol(k, '0'); await Core.switchStage(7); }"
# new: nothing done; mid: the first lesson done, the film of the second seen, six days in a row; test: every lesson done. Every unit before this one is passed, in "all" every unit
FILL = """async ([kind, g, n]) => { await Core.switchStage(g); await Core.switchUnit(n); const st = Core.cur(), C = Core.C, two = k => String(k).padStart(2, '0'); ['video', 'items', 'rem', 'exp', 'log'].forEach(k => { st[k] = {}; }); st.days = []; st.last = null; st.results = {}; st.time = 0; Core.S.states.streak = { have: 1, used: [], e: '' };
  const film = s => { const v = Core.vstate(st, s.id); v.completed = true; s.stops.forEach(x => { v.stops[x.id] = { done: true, ok: true, tries: 1 }; }); }, ask = s => s.req.forEach(q => { st.items[q.id] = { done: true, ok: true, tries: 1 }; }), last = C.sections.length - 1;
  if (kind !== 'new') { C.sections.forEach((s, i) => { if (kind === 'test' || i < Math.min(1, last)) { film(s); ask(s); } else if (i === Math.min(1, last)) film(s); }); if (kind === 'test') st.exp = { done: true };
    for (let i = 0; i < 6; i++) { const d = new Date(); d.setDate(d.getDate() - i); const k = `${d.getFullYear()}-${two(d.getMonth() + 1)}-${two(d.getDate())}`; st.days.push(k); st.log[k] = [5, 60 * (8 + i)]; st.time += 60 * (8 + i); }
    Core.INDEX.units.forEach(u => { if (u.n < n) st.results[u.id || Core.unitId(u.n)] = { pct: 81, at: new Date().toISOString() }; }); }
  Core.persist(); return C.sections.map(s => s.id); }"""
SEE = r"""() => { const $ = q => [...document.querySelectorAll(q)], cs = e => getComputedStyle(e), t = e => (e.innerText || e.textContent || '').replace(/\s+/g, ' ').trim(), vis = e => e.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true }) && e.getBoundingClientRect().width > 1;
  const hue = c => { const m = String(c).match(/[\d.]+/g); return !!m && !(m[3] !== undefined && +m[3] < .2) && +m[0] > 235 && +m[1] > 195 && +m[2] < 215 && m[0] - m[2] > 40 && m[1] - m[2] > 30; };
  const yellow = $('#wrap *').filter(e => vis(e) && !e.closest('.ic,.artinl,.dthumb,.tr-pic,.lb-i,.dt-i,.bd-pic,svg[aria-hidden]') && (e.ownerSVGElement ? e.matches('rect,circle,path') && hue(cs(e).fill) : hue(cs(e).backgroundColor))).map(e => '#' + e.id + '.' + (e.getAttribute('class') || ''));
  const box = (e, k) => { const r = document.createRange(); r.selectNodeContents(e); const a = r.getBoundingClientRect(), b = k.getBoundingClientRect(); return a.right > b.right + .5 || a.left < b.left - .5 || a.bottom > b.bottom + 1; }, out = $('.stamps small,.stamps b,.utile b,.utile small,.ut-s,.sw b,.sw small,.drow b,.drow small,.dcont-act>*,.dtest li,.dweek i').filter(e => vis(e) && box(e, e.closest('.stamps a,.utile,.sw,.drow,.dcont,.dtest,.wk-m'))).map(t);
  $('.trail .tr-stop').forEach(a => { const b = a.querySelector('.tr-box').getBoundingClientRect(); a.querySelectorAll('text').forEach(x => { if (x.closest('.tr-pic')) return; const r = x.getBoundingClientRect(); if (r.right > b.right + .5 || r.left < b.left - .5) out.push(t(x)); }); });
  const main = document.querySelector('#resumeBtn,#stageNext'), tab = document.querySelector('.stsw.compact .sw.on'), page = document.querySelector('.stsw.compact+*'), bar = document.querySelector('.demobar');
  return { s79: !!document.querySelector('.wrap.s79'), yellow, out, wide: document.documentElement.scrollWidth - innerWidth, main: main && t(main), low: main && main.getBoundingClientRect().bottom + scrollY - (bar ? bar.offsetHeight : 0), card: t(document.querySelector('.dcont-txt') || document.body).slice(0, 60), exam: document.querySelector('.dtest.cur') != null, caps: $('#wrap *').filter(e => !e.children.length && vis(e) && (/[A-Z]{4}/.test(t(e)) && !e.closest('svg') || cs(e).textTransform === 'uppercase')).map(t),
    links: $('#wrap a[href]').map(e => e.getAttribute('href')), ids: ['resumeBtn', 'dashTest', 'weekStrip', 'freezeRow', 'todayCard', 'passCard', 'badgeCard', 'examCard', 'friendOpen', 'tileWrong', 'swAll', 'homeBand'].filter(i => !document.getElementById(i)), tabs: $('#stageSwitch .sw').length, tab: tab && [t(tab), Math.round(page.getBoundingClientRect().top - tab.getBoundingClientRect().bottom), page.className] }; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    def page(w, h):
        pg = fakevideo(nostory(b.new_context(viewport={'width': w, 'height': h}, is_mobile=w < 700, has_touch=w < 1200, reduced_motion='reduce').new_page())); pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel'); return pg
    def go(pg, r, sel):
        for h in ('x1', r):
            pg.evaluate(f"location.hash = '{h}'"); pg.wait_for_timeout(150)
            if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(200)   # the practice room asks before it lets go
        pg.wait_for_selector(sel, timeout=20000); pg.wait_for_timeout(500); return pg.evaluate(SEE)
    lap = page(1440, 900); lap.evaluate(UP, ['day79@example.com', [7, 17, 27]])
    # ---------- the next step: one yellow button that says what it opens ----------
    for g, n in ((7, 3), (17, 3), (27, 2)):
        ids = lap.evaluate(FILL, ['new', g, n]); u = go(lap, 'home', '.dcont'); a = ids[0]; units = lap.evaluate('Core.INDEX.units.length')
        ok(u['s79'] and u['yellow'] == ['#resumeBtn.btn gold'] and u['main'] == f'Watch {a}' and f'#ex-{a.replace(".", "-")}' in u['links'], f"D1 course {g}, new: the only yellow thing is {u['main']!r}, its practice stands beside it {u['yellow'][:4]}")
        again = go(lap, 'home', '.dcont'); ok(again['card'].startswith('Start with'), f"D2 course {g}: a second look at the page is no start of learning {again['card']!r}")
        ok(not u['ids'] and u['tabs'] == lap.evaluate('Core.STAGES.length') and all(u['links'].count(h) >= 1 for h in [f'#u-{k}' for k in range(1, units + 1)] + [f'#stage-{g}', '#profile', '#tests']) and not u['caps'], f"D3 course {g}: every card, every unit and all {u['tabs']} courses are there, no capitals {u['ids']} {u['caps'][:3]}")
        lap.evaluate(FILL, ['mid', g, n]); u = go(lap, 'home', '.dcont'); c = ids[min(1, len(ids) - 1)].replace('.', '-')
        ok(u['yellow'] == ['#resumeBtn.btn gold'] and u['main'] == f"Practise {c.replace('-', '.')}" and u['links'].count(f'#ex-{c}') >= 2 and not u['out'], f"D4 course {g}, film seen: {u['main']!r}, nothing runs out of its box {u['yellow'][:4]} {u['out'][:4]}")
        lap.click('#resumeBtn'); lap.wait_for_timeout(500); ok(lap.evaluate('location.hash') == f'#ex-{c}', f"D5 course {g}: it opens that practice {lap.evaluate('location.hash')}")
    lap.evaluate(FILL, ['mid', 7, 2]); ok('1 day to go' in ' '.join(go(lap, 'home', '#badgeCard') and lap.inner_text('#badgeCard').split()), 'D6 six days in a row: "1 day to go"')
    lap.evaluate(FILL, ['test', 7, 2]); u = go(lap, 'home', '.dcont')
    ok(sorted(u['yellow']) == ['#dashTest.btn gold', '#resumeBtn.btn gold'] and u['exam'] and u['main'] == 'Take Unit Test 2', f"D7 every lesson done: the ticket has the ink line and the yellow button too {u['yellow']} {u['main']!r}")
    # ---------- the subjects are the tabs of the page under them ----------
    for r, sel in (('home', '#homeBand'), ('stage-7', '#stageBand'), ('tests', '.band'), ('bank', '.band'), ('profile', '.profhead')):
        u = go(lap, r, sel); ok(u['tab'] and u['tab'][0] == 'Science 7% done' and -3 <= u['tab'][1] <= -1, f"D8 #{r}: the open tab lies on the page under it {u['tab']}")
    u = go(lap, 'stage-7', '#unitPicker'); t = ' '.join(lap.inner_text('#unitPicker').split())
    ok(u['yellow'] == ['#stageNext.btn gold'] and 'Unit 1' in t and '81%' in t and 'In progress' in t and '4 lessons' in t and not u['out'] and not u['caps'], f"D9 the list of units: one yellow button, one state a unit {u['yellow']} {t[:90]!r} {u['out'][:3]}")
    lap.click('#swAll'); lap.wait_for_timeout(200); n = lap.locator('#stageSwitch .sw:visible').count(); lap.click('#swAll'); ok(n == lap.evaluate('Core.STAGES.length') and lap.locator('#stageSwitch .sw:visible').count() == 3, f'D10 "All stages" shows all {n} courses and closes again')
    # ---------- the windows of the header ----------
    yel = "[...document.querySelectorAll('.modal .btn')].filter(b => getComputedStyle(b).backgroundColor === 'rgb(255, 229, 85)').map(b => b.innerText)"
    lap.click('#bellBtn'); lap.wait_for_selector('.modal .notes'); a = lap.evaluate(yel); lap.keyboard.press('Escape'); lap.click('#levelPill'); lap.wait_for_selector('#xpGuide'); c = lap.evaluate(yel); k = lap.evaluate("document.querySelector('.modal').scrollHeight - document.querySelector('.modal').clientHeight"); lap.keyboard.press('Escape')
    ok(a == [] and c == ['Got it'] and k <= 1 and lap.locator('.modal').count() == 0, f'D11 notifications and levels: yellow only where there is a choice, the whole guide on a laptop, Escape closes {a} {c} {k}')
    lap.close(); lap = page(1440, 900); lap.evaluate("(async () => { await Backend.signUp({ email: 'day794@example.com', password: 'password123', name: 'Kim', birthYear: new Date().getFullYear() - 12, grade: 'Year 7', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); })()"); lap.wait_for_timeout(800)
    lap.evaluate(FILL, ['mid', 4, 1]); u = go(lap, 'home', '.dcont'); ok(not u['s79'] and (u['tab'] or [''])[0].startswith('Science Studying now') and u['main'] == 'Continue learning' and len(u['yellow']) > 2, f"D12 Stage 4 keeps its page {u['tab']} {u['main']!r}"); lap.close()
    # ---------- a finger, an eye, a narrow screen ----------
    for w, h in ((390, 844), (820, 1180), (320, 640)):
        pg = page(w, h); pg.evaluate(UP, [f'day{w}@example.com', [7, 27]])
        for g, n, kind in ((7, 3, 'mid'), (27, 2, 'test')):
            pg.evaluate(FILL, [kind, g, n])
            for r, sel in (('home', '.dcont'), (f'stage-{g}', '#unitPicker')):
                u = go(pg, r, sel); bad = pg.evaluate(LOOK, [True, True, '#wrap'])
                ok(not bad and not u['out'] and u['wide'] <= 0 and u['low'] <= h - 20 and -3 <= u['tab'][1] <= -1, f"D13 {w} px, course {g} #{r}: the main button ends at {round(u['low'])} px, {bad[:3]} {u['out'][:3]}")
        pg.close()
    free = page(390, 844); free.evaluate(UP, ['day79free@example.com', []]); u = go(free, 'home', '#freeBanner'); ok(u['yellow'] == ['#resumeBtn.btn gold'] and {'#u-1', '#u-3', '#plans'} <= set(u['links']) and not u['out'], f"D14 a free account: {u['main']!r} is yellow, \"Pay now\" is white {u['yellow'][:3]} {u['out'][:3]}")
    ok(not errs, f'D15 no page error {errs[:2]}'); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
