"""Progress Check and Checkpoint say the same of every subject (TOPIC-BARS-01, 2 Jan 2027: the owner saw the coloured topics in Science and not in Mathematics and English).
Every course that has papers to sit: the topics named above the list, a bar of them in every paper, how many papers and how long; for a visitor and for a learner. python3 tests/e2e_paper_topics.py  (needs `node tools/dev-server.mjs`)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from playwright.sync_api import sync_playwright
from _nostory import nostory
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
# the lists of papers as the server gives them, made from the public lists: every course has papers here, whatever the preview holds
F = {k: json.load(open(os.path.join(HERE, '..', 'web', 'content', k + '-papers.json'), encoding='utf-8')) for k in ('pc', 'cp')}; SUB = {'sci': 'Science', 'mat': 'Mathematics', 'esl': 'English as a Second Language'}
def card(p, cp):
    a = p['id'].split('-'); k, lv = (a[1], int(a[0][2:])) if cp else (a[0][:3], int(a[0][3:])); s = a[-2].upper(); return {'id': p['id'], 'subject': SUB[k], 'stage': lv + (10 if cp else 0), 'level': 'normal' if s < 'F' else 'hard', 'number': p['number'], 'title': p['id'], 'minutes': p['minutes'], 'max': p['max'], 'set_code': s}
LIST = [card(p, False) for p in F['pc']] + [card(p, True) for p in F['cp']]
SEE = """() => { const q = s => [...document.querySelectorAll(s)], t = e => e.innerText.replace(/\\s+/g, ' ').trim(), legend = q('.pclegend .pct0, .pclegend .pct1, .pclegend .pct2, .pclegend .pct3, .pclegend .pct4').map(t), cards = q('#pcList .pcc');
  return { legend, head: q('.pctops li > b').map(t), cards: cards.length, bars: cards.filter(c => c.querySelector('.pcseg i') && c.querySelector('.pcseg').getAttribute('aria-label')).length, line: q('.pctoolbar small.muted').map(t).join(' '), wide: document.documentElement.scrollWidth - innerWidth, time: /\\bmin(utes)?\\b/.test(t(document.querySelector('#main'))) }; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    for who, w, h in (('visitor', 390, 844), ('learner', 390, 844), ('learner', 1280, 900)):
        ctx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=w < 700, has_touch=w < 700, reduced_motion='reduce'); pg = nostory(ctx.new_page()); pg.on('pageerror', lambda e: errs.append(str(e)[:160])); pg.route('**/content/demo/papers/index.json', lambda r: r.fulfill(json=LIST))
        pg.goto(BASE); pg.wait_for_function('window.Core && Core.C && window.AtomicApp'); pg.wait_for_timeout(500)
        if who == 'learner': pg.evaluate("(async () => { await Backend.signUp({ email: 't@example.com', password: 'password123', name: 'Tam', birthYear: 2013, grade: 'Year 7', country: 'VN', schoolOther: 'Camday', tester: true }); await Core.boot(Core.C); })()"); pg.wait_for_timeout(1200)
        for page, courses in (('pc', [*range(3, 10), *range(13, 20), *range(21, 30)]), ('checkpoint', [6, 9, 16, 19, 26, 29])):
            wrong = []
            for c in courses:
                pg.evaluate(f"location.hash='{page}-{c}'"); pg.wait_for_function(f"location.hash === '#{page}-{c}' && document.querySelectorAll('#pcList .pcc').length && document.querySelector('#pcHead')", timeout=8000); pg.wait_for_timeout(150); x = pg.evaluate(SEE)
                if not (len(x['legend']) > 1 and x['legend'] == x['head'] and x['cards'] == x['bars'] > 3 and (x['line'] or (who, page) == ('learner', 'pc')) and x['time'] and x['wide'] <= 0): wrong.append((c, x))
            ok(not wrong, f'{who}, {w} px, {page}: {len(courses) - len(wrong)} of {len(courses)} courses name the topics and show them in every paper, say how many papers and how long {wrong[:2]}')
        ctx.close()
    ok(not errs, f'no page errors {errs[:2]}'); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)}/{len(LOG)} passed'); sys.exit(bool(bad))
