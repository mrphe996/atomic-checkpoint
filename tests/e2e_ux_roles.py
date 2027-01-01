"""Families, schools, teachers, admin and staff (1 Jan 2027, UX-b3). What is typed, ticked or marked stays; a mistake stands at its field; a second press sends nothing twice; "not loaded" is not "nothing there";
a table that slides still says whose row it is. Invented people only. BASE=http://localhost:8765/ python3 tests/e2e_ux_roles.py"""
import json, os, sys
for d in ('.', '../tests'): sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), d))
from playwright.sync_api import sync_playwright
from _nostory import nostory, testkeys
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; TEACHER, BOSS, MANAGER, FAMILY = 'co.giao.nguyen.thi.phuong.thao@nguyenbinhkhiem-international.edu.vn', 'boss@camday.test', 'ban.giam.hieu@nguyenbinhkhiem-international.edu.vn', 'giadinh.cua.mot.hoc.sinh.ten.dai.1@example-family-mail.com'
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
BUILD = """async mails => { const [teacher, boss, manager, family] = mails, up = (email, name, more) => Backend.signUp(Object.assign({ email, password: 'password123', name, birthYear: 2009, grade: 'Year 7', stage: 7, country: 'VN', schoolOther: 'Camday' }, more)), ids = [];
  for (let i = 0; i < 14; i++) { await up(i ? `hocsinh.ten.rat.dai.${i}@example-family-mail.com` : family, 'Công Tằng Tôn Nữ Phương Trâm ' + i); ids.push((await Backend.learners())[0].id); await Backend.report({ learnerId: ids[i], kind: i % 3 ? 'wrong_answer' : 'billing', unit: 'stage7-unit01', questionId: 's7u01v3Aq01', message: 'The picture shows something else than the words under it, and the unit of the answer is missing. ' + i }); }
  await up(boss, 'Camday Admin', { birthYear: 2008 }); Backend.demo.setRole('admin'); const org = await Backend.admin.orgCreate({ name: 'Trường Quốc tế Song ngữ Nguyễn Bỉnh Khiêm', kind: 'school', slug: 'nguyenbinhkhiem', manager_email: manager, seats: 60, term: '12m', subjects: ['sci', 'maths'] });
  await Backend.admin.announce('Maintenance on Saturday night', 'Lessons are closed for two hours.', 'all', 'warn'); Backend.logError({ msg: "Cannot read 'aVeryLongNameWithoutAnySpaceInItAtAllForThePhone'", src: '/app.js', line: 1, route: '#home' });
  await Backend.signIn({ email: manager, password: org.manager.password }); await Backend.org.addTeacher(teacher); const tid = (await Backend.org.me()).teachers.find(x => x.role === 'teacher').user_id, c = await Backend.org.saveClass({ name: '7A Chất lượng cao', stage: 7, teacherId: tid }); await Backend.org.saveClass({ name: '7B', stage: 7, teacherId: tid });
  await Backend.org.addStudents(c, [...Array(20)].map((_, i) => 'Nguyễn Hoàng Thiên Trâm ' + 'ABCDEFGHIJKLMNOPQRST'[i]), true, true); await Backend.org.setHomework(c, 7, 1, new Date(Date.now() + 3 * 864e5).toISOString().slice(0, 10), 'Watch film 1.1 twice.');
  const D = JSON.parse(localStorage.getItem('atomic.v2')), T = (await (await fetch('content/stage7-unit01.json')).json()).tests.A, ex = T.filter(q => q.type === 'explain').map(q => q.id);
  ids.slice(0, 6).forEach((id, n) => { D.attempts[id] = { 'stage7-unit01': [{ id: 'att' + n, n: 1, form: 'A', ts: Date.now() - n * 36e5, status: n < 3 ? 'pending' : 'final', score: 20, pct: 66.7, passed: false, answers: Object.fromEntries(ex.map(x => [x, 'The particles move faster.'])), per: Object.fromEntries(T.map(q => [q.id, { pts: n < 3 && ex.includes(q.id) ? null : 1, max: q.pts || 1, suggest: 1 }])), auto: 20, pending: n < 3 ? ex : [], byObj: {}, weak: [], remed: [] }] }; D.progress[id] = { 'stage7-unit01': { items: { a: { done: true } } } }; });
  Object.values(D.accounts).filter(a => a.learners.some(l => l.class_id === c)).forEach(a => { D.progress[a.learners[0].id] = { 'stage7-unit01': { items: Object.fromEntries([...Array(8)].map((_, k) => ['q' + k, { done: true, ok: k % 3 > 0, tries: 1 }])) } }; });
  const gone = D.accounts[mails[3]].learners[0]; gone.stage = null; gone.grade = null; D.session = null; return JSON.stringify(D); }"""
TABLE = """() => [...document.querySelectorAll('#main .tablewrap')].filter(w => w.getClientRects().length).map(w => { const t = w.querySelector('table'), last = [...t.querySelectorAll('button,select')].pop(); if ([...t.rows[0].children].some(h => h.textContent.trim() && h.clientWidth < 44)) return (t.id || t.className) + ': a column of single letters'; if (!last) return true; last.scrollIntoView({ block: 'center', behavior: 'instant' }); w.scrollLeft = 1e6;
  const q = last.getBoundingClientRect(), r = w.getBoundingClientRect(), row = [...last.closest('tr').children], who = row[t.matches('.who2,#adOrgReqs') ? 1 : 0].getBoundingClientRect(), yes = q.right <= innerWidth + 1 && q.left >= 0 && (t.matches('.who0') || (who.left >= r.left - 1 && who.right <= q.left + 1)); w.scrollLeft = 0; return yes || (t.id || t.className); }).filter(x => x !== true)"""
SMALL = """() => { const out = [], hit = (e, x, y) => { const t = document.elementFromPoint(x, y), l = t && t.closest('label'); return !!t && (e === t || e.contains(t) || (!!l && (l.contains(e)))); };
  for (const e of document.querySelectorAll('#main button,#main input,#main select,#main textarea,#main summary')) { if (e.disabled || !e.checkVisibility() || !e.getClientRects().length || e.closest('.tabmove')) continue; e.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' }); const r = e.getBoundingClientRect(), b = /checkbox|radio/.test(e.type) && e.closest('label') ? e.closest('label').getBoundingClientRect() : r, x = r.left + r.width / 2, y = r.top + r.height / 2;
    if (!(b.height >= 43.5 || (hit(e, x, y - 21) && hit(e, x, y + 21))) || !(b.width >= 43.5 || (hit(e, x - 21, y) && hit(e, x + 21, y)))) out.push((e.id || e.className || e.tagName) + ' ' + Math.round(b.width) + ' × ' + Math.round(b.height)); } scrollTo(0, 0); return [...new Set(out)].slice(0, 6); }"""
WORDS = r"""() => (document.querySelector('#main').innerText.match(/\b(null|undefined|NaN)\b|\[object/g) || [])"""
AT = """([field, btn]) => { const f = document.querySelector(field), e = document.querySelector(field + 'Err'), b = btn && document.querySelector(btn), seen = x => { if (!x) return false; const r = x.getBoundingClientRect(), t = document.elementFromPoint(r.left + Math.min(r.width / 2, 30), r.top + r.height / 2); return r.top >= 0 && r.bottom <= innerHeight && !!t && (x === t || x.contains(t) || t.contains(x)); };
  return [document.activeElement === f, f.getAttribute('aria-invalid') === 'true' && f.getAttribute('aria-describedby') === (e && e.id), seen(f), seen(e), !b || seen(b)]; }"""
CONTRAST = r"""() => { const rgb = c => (String(c).match(/[\d.]+/g) || [0, 0, 0, 0]).map(Number), lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); }, k = (a, b) => { a = lum(rgb(a)); b = lum(rgb(b)); return (Math.max(a, b) + .05) / (Math.min(a, b) + .05); };
  return [...document.querySelectorAll('#main input:not([type=checkbox]):not([type=radio]),#main select,#main textarea')].filter(e => e.getClientRects().length).map(e => { const s = getComputedStyle(e), p = e.placeholder ? k(getComputedStyle(e, '::placeholder').color, s.backgroundColor) : 9; return [e.id || e.className || e.type, +k(s.color, s.backgroundColor).toFixed(1), +p.toFixed(1), Math.round(e.getBoundingClientRect().height)]; }).filter(x => x[1] < 4.5 || x[2] < 4.5 || x[3] < 44); }"""
SLOW = "path => { const ks = path.split('.'), k = ks.pop(), o = ks.reduce((x, y) => x[y], window), f = o[k]; window.calls = 0; o[k] = async function (...a) { window.calls++; await new Promise(r => setTimeout(r, 200)); return f.apply(o, a); }; }"
FAIL = "path => { const ks = path.split('.'), k = ks.pop(), o = ks.reduce((x, y) => x[y], window); o[k] = async () => { throw Object.assign(new Error('network'), { code: 'network' }); }; }"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
    def page(w, h, **kw):
        ctx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=w < 700, has_touch=w < 1200, reduced_motion='reduce'); pg = testkeys(nostory(ctx.new_page()), 'stage7-unit01'); pg.on('pageerror', lambda e: errs.append(str(e))); pg.route('**/accounts.google.com/**', lambda r: r.abort()); return pg
    pg = page(1280, 900); pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel'); WORLD = json.loads(pg.evaluate(BUILD, [TEACHER, BOSS, MANAGER, FAMILY])); pg.context.close()
    def enter(pg, who, r):
        pg.goto(BASE + 'camday_icon.png'); pg.evaluate("s => localStorage.setItem('atomic.v2', s)", json.dumps({**WORLD, 'session': who})); pg.goto(BASE + '#' + r); pg.wait_for_function('window.Core && window.AtomicApp && Core.S.me'); pg.wait_for_timeout(700)
    def go(pg, r, ms=500): pg.evaluate("r => { if (location.hash === '#' + r) AtomicApp.render(); else location.hash = r; }", r); pg.wait_for_timeout(ms)
    def klass(pg): pg.locator('.orgclass', has_text='7A').click(); pg.wait_for_selector('#orgStudents'); pg.wait_for_timeout(300)
    def twice(pg, sel): pg.evaluate("s => { const b = document.querySelector(s); b.click(); b.click(); }", sel); pg.wait_for_timeout(700); return pg.evaluate('calls')
    wide = lambda pg: pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")

    # marking: an empty box is not a 0, what is typed stays, one press is one mark, a failure is told
    pg = page(390, 844); enter(pg, BOSS, 'staff'); pg.wait_for_selector('.numin'); BTN = pg.locator('button[data-mark]'); BOX = pg.locator('.numin'); N = BOX.count() // 3
    pg.evaluate("window.sent = []; window.real = Backend.markAttempt; Backend.markAttempt = async (id, g) => { sent.push(JSON.stringify(g)); await new Promise(r => setTimeout(r, 200)); return real.call(Backend, id, g); }; 0")
    BOX.nth(1).fill(''); BOX.nth(N).fill('0.5'); BTN.nth(0).click(); pg.wait_for_timeout(200); first = '#' + BOX.nth(1).get_attribute('id')
    ok(pg.evaluate('sent.length') == 0 and pg.evaluate(AT, [first, None]) == [True] * 5, f'M1 An empty mark is not sent as 0: the box says so and has the focus (MARK-EMPTY-01) {pg.evaluate("sent")} {pg.evaluate(AT, [first, None])}')
    BOX.nth(1).fill('0'); pg.evaluate("{ const b = document.querySelector('button[data-mark]'); b.click(); b.click(); }"); pg.wait_for_timeout(900)
    ok(pg.evaluate('sent.length') == 1 and ':0' in pg.evaluate('sent[0]') and BTN.count() == 2, f'M2 A 0 that is typed is a 0, and two presses save once {pg.evaluate("sent")}')
    kept = [BOX.nth(0).input_value()]; BOX.nth(1).fill('')
    for r in ('tab', 'page'):
        if r == 'tab': pg.locator('#main [role=tab]').nth(1).click(); pg.wait_for_timeout(400); pg.locator('#main [role=tab]').nth(0).click()
        else: go(pg, 'help'); go(pg, 'staff')
        pg.wait_for_selector('.numin'); kept += [BOX.nth(0).input_value(), BOX.nth(1).input_value()]
    ok(kept == ['0.5', '0.5', '', '0.5', ''], f'M3 Marks that are typed stay after another paper, another tab and another page (MARK-DRAFT-01) {kept}'); BOX.nth(1).fill('1'); pg.evaluate(FAIL, 'Backend.markAttempt'); BTN.nth(0).click(); pg.wait_for_timeout(300)
    ok('went wrong' in pg.inner_text('#main section.card >> nth=0') and BTN.nth(0).is_enabled(), 'M4 A mark that could not be saved says so, and can be sent again'); ok('tell the learner' in BTN.nth(0).inner_text(), 'M5 The button says that the marks are final and that the learner is told')

    # a teacher makes a paper: whole questions, and what is picked stays
    pg.set_viewport_size({'width': 820, 'height': 1180}); enter(pg, TEACHER, 'school'); klass(pg); pg.select_option('#hwUnit', '3'); pg.fill('#hwNote', 'Bring a pencil'); pg.click('#ctOpen'); pg.wait_for_selector('.ctq .pq svg'); picked = lambda: [pg.inner_text('.ctsel b'), pg.input_value('#hwUnit'), pg.input_value('#hwNote'), pg.input_value('#ctTitle')]
    whole = pg.evaluate("""async () => { const u = await (await fetch('content/stage7-unit03.json')).json(), by = Object.fromEntries(u.sections.flatMap(s => ['req', 'prac', 'adv'].flatMap(k => s[k] || [])).map(q => [q.id, q])), L = document.querySelector('.ctlist'), bad = [], n = x => x.replace(/[^a-z0-9]/gi, ''); let seen = 0, t;   // signs like ✓ are drawings on the page
      for (const x of document.querySelectorAll('.ctq')) { const q = by[x.querySelector('input').value]; x.scrollIntoView({ block: 'nearest', behavior: 'instant' }); for (let i = 0; i < 40 && !x.querySelector('.pq'); i++) await new Promise(r => setTimeout(r, 10)); t = n(x.textContent); seen++;
        if (!t.includes(n(q.prompt.replace(/^\\* Advanced\\.\\s*/, '').replace(/ Choose a label, then tap.*$/, '').replace(/\\(tap the grid;.*?\\)/, '')).slice(-30)) || (q.fig && !x.querySelector('svg')) || (q.type === 'mcq' && !q.options.every(o => t.includes(n(o.t))))) bad.push(q.id); } L.scrollTop = 0; return [seen, bad.length, bad.slice(0, 4)]; }""")
    ok(whole[0] > 50 and whole[1] == 0, f'P1 Every question stands there whole, with its picture and its answers {whole}')
    for i in range(3): pg.locator('.ctq input').nth(i).check()
    a = picked(); pg.select_option('#hwUnit', '4'); pg.wait_for_function("document.querySelector('.ctsel b').textContent === '0'"); rest = pg.inner_text('#ctRest'); pg.locator('.ctq input').nth(0).check(); pg.select_option('#hwUnit', '3'); pg.wait_for_function("document.querySelector('.ctsel b').textContent === '3'"); c = picked()
    pg.locator('#main button', has_text='All classes').click(); pg.wait_for_timeout(300); go(pg, 'help'); go(pg, 'school'); klass(pg); pg.wait_for_function("document.querySelector('.ctsel b').textContent === '3'"); ok(a == c == picked() == ['3', '3', 'Bring a pencil', 'Unit 3 class test'] and rest.startswith('3 more'), f'P2 Another unit, another page and back: what is picked and typed is still there (PICK-KEEP-01) {c} «{rest}»')
    asks = []; pg.once('dialog', lambda d: (asks.append(d.type), d.dismiss())); pg.evaluate("setTimeout(() => location.reload(), 0)"); pg.wait_for_timeout(700); ok(asks == ['beforeunload'] and pg.inner_text('.ctsel b') == '3', f'P3 Loading the page again would lose them: the browser asks first {asks}')
    ids = pg.eval_on_selector_all('.ctq input:checked', 'l => l.map(x => x.value)'); pg.locator('#orgGaps .gaprow button').first.click(); pg.wait_for_timeout(800); one = pg.evaluate("fetch('content/stage7-unit01.json').then(r => r.json()).then(u => u.sections[0].req[0].id)"); ok(pg.input_value('#hwUnit') == '1' and pg.input_value('.ctq input') == one and pg.inner_text('.ctsel b') == '0', 'P4 “Set as homework” of another unit shows the questions of that unit, not the ones from before')
    pg.select_option('#hwUnit', '3'); pg.wait_for_function("document.querySelector('.ctsel b').textContent === '3'"); pg.fill('#ctTitle', ''); pg.click('#ctSet'); pg.wait_for_timeout(300); bad = pg.evaluate(AT, ['#ctTitle', None]); pg.fill('#ctTitle', 'Cells'); pg.click('#ctSet'); pg.wait_for_selector('#orgHomework .ctrow'); ok(bad[:2] == [True, True] and pg.evaluate("JSON.parse(localStorage.getItem('atomic.v2')).org.homework.pop().qids") == ids, f'P5 A test without a title says so at the title; then it is set with the three questions {bad}')

    # the class on a phone and an iPad; the admin pages down to 320 px
    for w, h in ((390, 844), (820, 1180)):
        pg.set_viewport_size({'width': w, 'height': h}); enter(pg, MANAGER, 'school'); x = [wide(pg)]; klass(pg); x += [wide(pg), pg.evaluate(TABLE), pg.evaluate(SMALL), pg.evaluate(WORDS)]; ok(x == [0, 0, [], [], []], f'T1 {w} px: classes and class fit, a row keeps its name beside its last button, 44 px for a finger {x}')
    for w, h in ((320, 640), (820, 1180)):
        pg.set_viewport_size({'width': w, 'height': h}); enter(pg, BOSS, 'admin'); bad = []
        for t in ('overview', 'learners', 'users', 'content', 'exams', 'reports', 'schools', 'news', 'settings', 'errors', 'sounds', 'audit', 'one account'):
            if t == 'one account': pg.click('#adTab-users'); pg.fill('#adUserQ', FAMILY); pg.click('#adUserGo'); pg.wait_for_timeout(300); pg.click('[data-user]'); pg.wait_for_selector('.adlearner')
            else: pg.click('#adTab-' + t)
            pg.wait_for_timeout(500); x = [wide(pg), pg.evaluate(TABLE), pg.evaluate(SMALL), [] if t == 'errors' else pg.evaluate(WORDS)]; x != [0, [], [], []] and bad.append([t, x])
        ok(not bad, f'T2 {w} px: every admin page fits, a row keeps its name beside its last button, 44 px for a finger, no “null” {bad}')

    # the account under the list, the place in a long list, the editor
    pg.set_viewport_size({'width': 1280, 'height': 900}); enter(pg, BOSS, 'admin'); pg.click('#adTab-users'); pg.wait_for_selector('#adUserQ'); pg.fill('#adUserQ', 'hocsinh'); pg.click('#adUserGo'); pg.wait_for_timeout(300); row = pg.locator('[data-user]').nth(5); who = row.get_attribute('data-user'); row.click(); pg.wait_for_selector('.adlearner'); pg.wait_for_timeout(300); pg.keyboard.press('Escape')
    ok(pg.evaluate("[!document.querySelector('.aduser'), document.activeElement.dataset.user]") == [True, who] and pg.input_value('#adUserQ') == 'hocsinh', 'A1 Escape closes the account, the focus is back in its row, the search is still there')
    pg.click('#adTab-content'); pg.select_option('#adCourse', '7'); pg.wait_for_timeout(700); pg.locator('#adBody tr:nth-child(2) button').click(); pg.wait_for_selector('#adMore'); pg.click('#adMore'); row = pg.locator('#adBody tr[data-q]').nth(70); qid = row.get_attribute('data-q'); row.locator('button', has_text='Edit').click(); pg.fill('.modal [data-k=prompt]', 'Typed and not saved'); pg.keyboard.press('Escape'); pg.wait_for_timeout(200); row.locator('button', has_text='Edit').click(); again = pg.input_value('.modal [data-k=prompt]'); pg.locator('.modal button', has_text='Cancel').click(); pg.wait_for_timeout(200)
    row.locator('button', has_text='Edit').click(); clean = pg.input_value('.modal [data-k=prompt]'); pg.locator('.modal button', has_text='Cancel').click(); y = pg.evaluate('scrollY'); row.locator('button', has_text='Hide').click(); pg.wait_for_function("id => (document.querySelector(`tr[data-q=\"${id}\"]`) || { textContent: '' }).textContent.includes('hidden')", arg=qid); pg.wait_for_timeout(500)
    ok(again == 'Typed and not saved' and clean not in ('', again), 'A2 The editor closed by Escape keeps the words that were typed, Cancel lets them go (EDIT-KEEP-01)'); ok(abs(pg.evaluate('scrollY') - y) < 80 and pg.evaluate("document.activeElement.closest('tr').dataset.q") == qid, f'A3 A question is hidden: the list stays at its place, the focus in its row (ROW-STAY-01) {y} {pg.evaluate("scrollY")}')

    # one press, one letter
    n = {}
    for who, r, tab, path, fill, btn in ((FAMILY, 'help', '', 'Backend.report', {'#helpMsg': 'A question'}, '#helpSend'), (MANAGER, 'school', '', 'Backend.org.saveClass', {'#orgClassName': '9Z'}, '#orgClassSave'), (MANAGER, 'school', '#orgTab-teachers', 'Backend.org.addTeacher', {'#orgTeacherEmail': 'new@example.edu.vn'}, '#orgTeacherAdd'),
        (BOSS, 'admin', '#adTab-news', 'Backend.admin.announce', {'#adNewsTitle': 'Once'}, '#adNewsGo'), (BOSS, 'admin', '#adTab-schools', 'Backend.admin.orgCreate', {'#adOrgName': 'Hoa Mai', '#adOrgSlug': 'hoamai', '#adOrgMail': 'ql@hoamai.example.vn'}, '#adOrgCreate')):
        enter(pg, who, r); tab and pg.click(tab); pg.wait_for_selector(btn); empty = next(iter(fill)); pg.click(btn); pg.wait_for_timeout(250); at = pg.evaluate(AT, [empty, None]); pg.evaluate(SLOW, path); [pg.fill(k, v) for k, v in fill.items()]; n[btn] = [at[:2] == [True, True], twice(pg, btn)]
    ok(all(v == [True, 1] for v in n.values()), f'D1 Empty: the mistake at its field. Filled in and pressed twice: sent once {n}')

    # not loaded is not "nothing there"
    words = {}
    for who, r, path, sel in ((MANAGER, 'school', 'Backend.org.me', '#main'), (FAMILY, 'settings', 'Backend.orders', '#ordersCard'), (FAMILY, 'report-11111111-2222-3333-4444-555555555555', 'Backend.reportView', '#main')): enter(pg, who, 'help'); pg.evaluate(FAIL, path); go(pg, r, 800); words[path] = pg.inner_text(sel)
    enter(pg, TEACHER, 'school'); pg.evaluate(FAIL, 'Backend.org.work'); klass(pg); words['work'] = pg.inner_text('#orgHomework')
    enter(pg, BOSS, 'admin'); pg.click('#adTab-learners'); pg.wait_for_selector('#adLearnQ'); pg.fill('#adLearnQ', 'nobody-at-all'); pg.press('#adLearnQ', 'Enter'); pg.wait_for_timeout(300); none = pg.inner_text('#adBody'); pg.evaluate(FAIL, 'Backend.admin.learners'); pg.press('#adLearnQ', 'Enter'); pg.wait_for_timeout(200); words['learners'] = pg.inner_text('#adBody')
    ok(all('went wrong' in v or 'could not load' in v for v in words.values()) and 'No learner matches' in none, f'E1 What could not load says so, and is never “no orders”, “no school” or “link switched off” { {k: v[-60:] for k, v in words.items()} }')

    # the forms of a family with the keyboard open (390 × 430)
    pg = page(390, 430); pg.goto(BASE + '?reset=1#signup'); pg.click('#whoParent'); pg.wait_for_selector('#suChild'); r = {}; pg.click('#suNext2'); pg.wait_for_timeout(200); r['name'] = pg.evaluate(AT, ['#suChild', '#suNext2']); pg.fill('#suChild', 'Lê Hoàng Thiên Trâm'); gone = pg.query_selector('#suChildErr') is None; pg.click('#suNext2'); pg.wait_for_timeout(200); r['year'] = pg.evaluate(AT, ['#suYear', '#suNext2'])
    pg.select_option('#suYear', str(__import__('datetime').date.today().year - 12)); pg.click('#suNext2'); pg.fill('#suName', 'Nguyễn Thị Hoa'); pg.fill('#suEmail', 'hoa@'); pg.click('#suNext1'); pg.wait_for_timeout(200); r['email'] = pg.evaluate(AT, ['#suEmail', '#suNext1']); pg.fill('#suEmail', 'hoa@example.com'); pg.fill('#suPw', 'short'); pg.click('#suNext1'); pg.wait_for_timeout(200); r['password'] = pg.evaluate(AT, ['#suPw', '#suNext1'])
    pg.click('.gback'); pg.wait_for_selector('#suChild'); pg.click('#suNext2'); pg.wait_for_selector('#suEmail'); back = [pg.input_value(x) for x in ('#suName', '#suEmail', '#suPw')]; go(pg, 'signin'); pg.click('#siBtn'); pg.wait_for_timeout(200); r['log in'] = pg.evaluate(AT, ['#siEmail', '#siBtn']); pg.fill('#siEmail', 'hoa@example.com'); pg.click('#siBtn'); pg.wait_for_timeout(200); r['log in, password'] = pg.evaluate(AT, ['#siPw', '#siBtn']); go(pg, 'forgot'); pg.click('#fpSend'); pg.wait_for_timeout(200); r['forgotten'] = pg.evaluate(AT, ['#fpEmail', '#fpSend'])
    ok(all(v == [True] * 5 for v in r.values()) and gone, f'F1 The mistake stands at its field, the field has the focus, field, words and button are in sight [focus, named, field, words, button] {r}'); ok(back == ['Nguyễn Thị Hoa', 'hoa@example.com', 'short'], f'F2 Back and forward again: what was typed is still there (BACK-KEEP-01) {back}')

    # the head of the profile: a long nickname stands under the cover, never on it
    low = {}
    for w in (390, 820, 1280):
        pg.set_viewport_size({'width': w, 'height': 900}); enter(pg, FAMILY, 'profile'); low[w] = pg.evaluate("(() => { document.querySelector('.profname h2').textContent = 'Công Tằng Tôn Nữ Phương T'; return Math.round(document.querySelector('.profname h2').getBoundingClientRect().top - document.querySelector('.profcover').getBoundingClientRect().bottom); })()")
    ok(all(v >= 0 for v in low.values()), f'H1 The nickname on the profile stands under the cover {low}')

    # a switch says what is true, also when its window is closed by Escape
    pg.set_viewport_size({'width': 1280, 'height': 900}); enter(pg, FAMILY, 'settings'); sw = []
    for box in ('#ch-weekly_report', '#setBoard'):
        pg.click(box); pg.wait_for_selector('.modal'); pg.keyboard.press('Escape'); pg.wait_for_timeout(150); sw.append([pg.query_selector('.modal') is None, pg.is_checked(box)])
    pg.click('#setBoard'); pg.wait_for_timeout(500); pg.locator('.modal button', has_text='Show my nickname').click(); pg.wait_for_timeout(400); sw.append(pg.is_checked('#setBoard'))
    ok(sw == [[True, False], [True, False], True], f'S1 Escape in the window of a switch leaves it off; a yes switches it on (SWITCH-TRUE-01) {sw}')

    # dark fields and placeholders
    pg.set_viewport_size({'width': 390, 'height': 844}); pale = {}
    for mode in ('dark', 'light'):
        pg.evaluate("m => AtomicTheme.setMode(m)", mode)
        for who, r, tabs in ((MANAGER, 'school', ['#orgTab-classes', '#orgTab-teachers']), (BOSS, 'admin', ['#adTab-learners', '#adTab-news', '#adTab-schools']), (BOSS, 'staff', [])):
            enter(pg, who, r)
            for t in tabs or ['']: t and pg.click(t); pg.wait_for_timeout(500); x = pg.evaluate(CONTRAST); x and pale.update({f'{mode} {r} {t}': x})
        enter(pg, TEACHER, 'school'); klass(pg); x = pg.evaluate(CONTRAST); x and pale.update({mode + ' class': x})
    ok(not pale, f'C1 Words and placeholders in every field can be read, dark and light, and a finger hits the field {pale}'); pg.context.close()

    # the real server names its mistakes inside its answer: the teacher reads a sentence, not that answer
    pg = page(1280, 900); ANS = {'profiles': [{'id': 'u1', 'role': 'parent', 'display_name': 'Cô Thảo'}], 'device_ok': True, 'org_class': {'class': {'id': 1, 'name': '7A', 'stage': 7}, 'students': []}, 'org_class_work': {'homework': [], 'units': []},
        'org_me': {'org': {'id': 1, 'name': 'Hoa Mai', 'kind': 'school', 'seats': 50, 'term': '12m', 'subjects': ['sci'], 'expires_at': '2099-01-01', 'status': 'active', 'slug': 'hoamai', 'used': 0}, 'role': 'teacher', 'classes': [{'id': 1, 'name': '7A', 'stage': 7, 'count': 0}], 'teachers': []}}
    def db(r):
        t = r.request.url.split('?')[0].split('/')[-1]
        if t == 'org_set_homework': return r.fulfill(status=400, content_type='application/json', body='{"code":"P0001","details":null,"hint":null,"message":"too_many"}')
        r.fulfill(content_type='application/json', body=json.dumps(ANS.get(t, [])))
    pg.route('**/db/**', db); pg.route('**/config.js', lambda r: r.fulfill(content_type='text/javascript', body=r.fetch().text() + f"\nATOMIC_CONFIG.mode = 'live'; ATOMIC_CONFIG.supabaseUrl = '{BASE}db'; ATOMIC_CONFIG.supabaseAnonKey = 'a';"))
    pg.goto(BASE + 'camday_icon.png'); pg.evaluate("localStorage.setItem('atomic.session', JSON.stringify({ access_token: 'a', refresh_token: 'r', expires_at: Date.now() + 9e6, user: { id: 'u1', email: 'thao@example.edu.vn' } }))"); pg.goto(BASE + '#school'); pg.click('.orgclass'); pg.wait_for_selector('#hwUnit option', state='attached'); pg.click('#hwSet'); pg.wait_for_selector('#hwForm > .err:not([hidden])')
    ok(pg.inner_text('#hwForm > .err') == 'This class already has 20 open homework tasks.', f'L1 The word of the database becomes the sentence of the page (DB-WORD-01) «{pg.inner_text("#hwForm > .err")[:80]}»')
    ok(not errs, 'Z1 No page errors ' + '; '.join(errs[:3])); b.close()
f = [l for l in LOG if l.startswith('FAIL')]; print(f'{len(LOG) - len(f)}/{len(LOG)} passed'); sys.exit(1 if f else 0)
