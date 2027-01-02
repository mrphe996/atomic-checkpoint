"""The unit page, the lesson page and the column beside them in Stages 7–9 (UNIT-79-01, 1 Jan 2027): yellow marks the one thing to do next and nothing else, a step says its fact once, the column shows the steps of the
lesson on the screen only, no link is lost; Stages 1–6 keep their page. Usage: python3 tests/e2e_unit79.py"""
import os, sys
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(bool(c)); print(('PASS  ' if c else 'FAIL  ') + m, flush=True)
UNIT = r"""() => { const t = e => e.innerText.replace(/\s+/g, ' ').trim(), $ = q => [...document.querySelectorAll(q)], yellow = e => getComputedStyle(e).backgroundColor === 'rgb(255, 229, 85)';
  return { s79: !!document.querySelector('.wrap.s79'), next: t(document.querySelector('#unitNext')), gold: $('#main .btn').filter(yellow).map(e => e.id || t(e)), step: $('.u4tile').filter(yellow).map(e => e.getAttribute('href')), cur: $('.u4topic.cur').map(e => e.id), cards: $('.u4topic').map(e => t(e.querySelector('.u4tiles') || e)),
    ticks: $('.u4tile i').map(e => e.parentElement.getAttribute('href')), head: t(document.querySelector('#unitBand')), caps: $('.toc *').filter(e => e.children.length === 0 && e.checkVisibility() && /[A-Z]{4}/.test(e.innerText)).map(t), open: $('.secnav details[open]').length, side: $('.secnav a').map(e => e.getAttribute('href')), links: $('#main a[href]').map(e => e.getAttribute('href')), exam: document.querySelector('.u4exam').className, boxes: $('.dstat').length }; }"""
DONE = """(k) => { const st = Core.cur(), L = k === 'all' ? Core.C.sections : [Core.C.sections[0]]; L.forEach(s => { const v = Core.vstate(st, s.id); v.completed = true; s.stops.forEach(x => { v.stops[x.id] = { done: true, ok: true, tries: 1 }; }); s.req.slice(0, k === 'all' ? 99 : 5).forEach(q => { st.items[q.id] = { done: true, ok: true, tries: 1 }; }); }); if (k === 'all') (st.exp = st.exp || {}).done = true; Core.persist(); AtomicApp.render(); }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = fakevideo(nostory(b.new_context(viewport={'width': 1440, 'height': 900}, reduced_motion='reduce').new_page())); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
    pg.evaluate("(async () => { await Backend.signUp({ email: 'u79@example.com', password: 'password123', name: 'Una', birthYear: new Date().getFullYear() - 12, grade: 'Year 7', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); })()"); pg.wait_for_timeout(1000)
    def unit(g, n=1):
        pg.evaluate(f"(async () => {{ await Core.switchStage({g}); await Core.switchUnit({n}); location.hash = '#x'; location.hash = '#u-{n}'; }})()"); pg.wait_for_timeout(1500); pg.wait_for_selector('.u4topic'); return pg.evaluate(UNIT)
    for g, steps in ((7, 3), (19, 3), (27, 5)):
        u = unit(g); ids = pg.evaluate("Core.C.sections.map(s => s.id.replace('.', '-'))"); first = ids[0]
        ok(u['s79'] and u['next'] == f"Watch {first.replace('-', '.')}" and u['gold'] == ['unitNext'] and u['step'] == [f'#v-{first}'] and u['cur'] == [f'topic-{first}'], f"course {g}, new: one yellow button, {u['next']!r}, and the same step is the only yellow one in the list {u['gold']} {u['step']}")
        ok(len(u['cards']) == len(ids) and all(len([h for h in u['links'] if h in (f'#v-{i}', f'#ex-{i}', f'#ws-{i}', f'#gr-{i}', f'#sp-{i}')]) == steps for i in ids), f'course {g}: every lesson has its {steps} steps, each a link')
        ok(all(f'#{k}-{i}' in u['side'] for i in ids for k in ('v', 'ex', 'ws')) and {'#test', '#map'} <= set(u['side']) and not u['open'] and not u['caps'], f"course {g}: the column has every step of every lesson, all closed on the unit page, no capitals {u['caps']}")
        pg.evaluate(DONE, 'some'); pg.wait_for_timeout(700); u = pg.evaluate(UNIT); need = pg.evaluate('Core.C.sections[0].req.length')
        ok(u['next'] == f"Practise {first.replace('-', '.')}" and u['step'] == [f'#ex-{first}'] and u['ticks'] == [f'#v-{first}'] and f'Practice 5 of {need}' in u['cards'][0] and u['gold'] == ['unitNext'], f"course {g}, film done, 5 questions done: {u['next']!r}, {u['cards'][0]!r}")
        pg.evaluate(f"location.hash = '#v-{first}'"); pg.wait_for_selector('.stoppanel .done', timeout=15000); pg.wait_for_timeout(300)
        t = ' '.join(pg.inner_text('.stoppanel .done').split()); word = 'Core' if g > 20 else 'required'
        ok(f"Lesson {first.replace('-', '.')} complete {need - 5} {word} questions to go Practise {first.replace('-', '.')}" in t and pg.locator('.gchip').count() == 0, f'course {g}, the lesson: one line and the way on, the streak stands in the header only {t!r}')
        ok(pg.evaluate("[...document.querySelectorAll('.secnav details[open]')].map(d => [...d.querySelectorAll('a')].map(a => a.getAttribute('href')))[0]")[0] == f'#v-{first}' and pg.locator('.secnav details[open]').count() == 1, f'course {g}: the column shows the steps of this lesson only')
        pg.click('.stoppanel .done .btn.gold'); pg.wait_for_timeout(400); ok(pg.evaluate('location.hash') == f'#ex-{first}', f'course {g}: the button opens the practice'); pg.evaluate("location.hash = '#u-1'"); pg.wait_for_timeout(300); pg.locator('#leaveAnyway').count() and pg.click('#leaveAnyway'); pg.wait_for_timeout(500)
    u = unit(7); pg.evaluate(DONE, 'all'); pg.wait_for_timeout(800); u = pg.evaluate(UNIT)
    ok('cur' in u['exam'].split() and not u['cur'] and not u['step'] and len(u['gold']) == 2 and u['gold'][0] == 'unitNext', f"every lesson done: the Unit Test is the card that matters {u['next']!r} {u['gold']}")
    for g in (5, 13, 22):
        u = unit(g); ok(not u['s79'] and u['boxes'] == 3 and u['caps'] and pg.locator('.secnav .sh').count() == pg.evaluate('Core.C.sections.length'), f"course {g} (Stages 1–6) keeps its page: {u['next']!r}")
    ok(not errs, f'no page error {errs[:2]}'); b.close()
print(f'{sum(LOG)}/{len(LOG)} passed'); sys.exit(0 if all(LOG) else 1)
