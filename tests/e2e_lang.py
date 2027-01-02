"""One language on a screen (ONE-LANG-01): the English page shows no Vietnamese, the Vietnamese page shows no English of the interface. Questions, lessons, names of units and experiments are taught in English and are left out
(whatever stands in the loaded course is not counted). The other way round (COURSE-EN-01): a lesson, a question and a paper whose words are also words of the interface stay English on a translated page, and a page nobody touches is not
translated again and again (TR-LOOP-01). python3 tests/e2e_lang.py [en|vi|ar]  (needs `node tools/dev-server.mjs`; ar: only these last two)"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from family_help import AGE, Y, learner, account, permissions, child_yes, LOAD
from _nostory import testkeys
B = os.environ.get('BASE', 'http://localhost:8765/'); n = 0; bad = []
def ok(c, t):
    global n; n += 1; print(('ok   ' if c else 'FAIL ') + t, flush=True); c or bad.append(t)
LEFT = r"""L => {
  const VI = /[ăâđêôơưàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]/i, norm = s => String(s).replace(/\*\*|[_~]/g, '').replace(/\s+/g, ' ').toLowerCase();
  if (L === 'vi' && window.__k !== Core.UNIT) { const S = [], seen = new Set(), go = o => { if (o == null) return; if (typeof o === 'string') { S.push(o); return; } if (typeof o !== 'object' || seen.has(o)) return; seen.add(o); for (const k in o) go(o[k]); }; go(Core.C); go(Core.INDEX); window.__big = norm(S.join(' | ')); window.__k = Core.UNIT; }
  const out = [], vis = e => { const r = e.getClientRects(); return r.length && r[0].width > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  // the language picker, the legal name and address of the company, the contract and the order it is made from (the version that applies is Vietnamese), what the learner typed
  const skip = L === 'vi' ? 'script, style, option, svg, code, .pl-u span, .demobar, .langpill, .fco, .fcopy, .dmca, .a4, .opt, .qp, .katex, .trans, .cap, .reader, .notes, .pctext, .pcprompt, .pctable, .cloze, .spb, .legaltab, .wpract, .h2-name, .h2-units, #h2Unit h2, #h2Unit [data-notr], .tp-words, .u4objs, .u4topic .d, #unitExp p, .xp-head h2, .xp-head .muted, .xp-brief p, .xp-brief li, #legalLang' : 'script, style, .demobar, .langpill, option[lang], .fco, #contract, #reportView, #legalLang, .legal li';
  const bare = t => norm(t).replace(/^(unit \d+|\d+(\.\d+)?)( ·)? /, '').replace(/^[^a-z0-9]+|[^a-z0-9]+$/g, '');
  const wrong = t => (L === 'vi' ? /[A-Za-z]{3,}/.test(t) && !VI.test(t) && bare(t) && !window.__big.includes(bare(t)) : VI.test(t.replace(/(\d)đ/g, '$1').replace(/CÔNG TY TNHH CÔNG NGHỆ VÀ ĐÀO TẠO GIÁO DỤC ATOMIC/g, '')));   // the sign of the đồng and the registered name
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const x = w.currentNode, p = x.parentElement, t = x.nodeValue.replace(/\s+/g, ' ').trim(); if (t && p && !p.closest(skip) && vis(p) && wrong(t)) out.push(t.slice(0, 120)); }
  document.querySelectorAll('[placeholder], [title]').forEach(e => { if (!e.closest(skip) && vis(e)) for (const a of ['placeholder', 'title']) { const t = e.getAttribute(a); if (t && wrong(t)) out.push(a + ': ' + t.slice(0, 120)); } });
  if (wrong(document.title) && L !== 'vi') out.push('title: ' + document.title);
  return [...new Set(out)]; }"""
# words that are the same in both languages, and plain Vietnamese words without a mark
SAME = re.compile(r"(?i)^(placeholder: |title: )?[\W\d]*((Unit|Units|Stage|ESL|Camday|Tutor|Progress Check|Checkpoint|Unit Test|End of Unit Test|PDF|XP|Cambridge|THCS|VietQR|payOS|VISA|Mastercard|Apple Pay|Google Pay|Micro|Menu|Email|Video|Junior|Senior|Set(?: [A-J])?|Paper|An|Mai|Tran|Thi|AI|Zalo|Facebook|DMCA\S*|PROTECTED|Protection Status|Atomic Education|Xem|Nghe|Trang|sao|sau|sai|xong|thg|do|academy|Made-up reason|Maths Challenge|Kangaroo|AE-S7-2026-XXXXXXXX|\S+@\S+)[\W\d]*)+$")
seen = {}
def look(pg, L, name):
    pg.evaluate("document.querySelectorAll('#main details:not([open])').forEach(d => d.open = true)"); pg.wait_for_timeout(200)
    r = [x for x in pg.evaluate(LEFT, L) if x not in seen and not (L == 'vi' and SAME.match(x))]; seen.update((x, name) for x in r); ok(not r, f'{L} {name}' + (f': {r[:6]}' if r else ''))
def go(pg, L, r, name=None):
    pg.evaluate(f"location.hash = '{r}'"); pg.wait_for_timeout(900)
    if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(500); pg.evaluate(f"location.hash = '{r}'"); pg.wait_for_timeout(900)
    look(pg, L, name or r)
def fresh(b, L):
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, reduced_motion='reduce'); pg = ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    ctx.route('**/config.js', lambda r: r.fulfill(content_type='text/javascript', body=r.fetch().text() + "\nATOMIC_CONFIG.payos = true; ATOMIC_CONFIG.vietqr = Object.assign(ATOMIC_CONFIG.vietqr || {}, { course: 1250000, bundle: 2990000, vat: 10, off12: 30 });"))
    if L != 'en': pg.add_init_script(f"try {{ localStorage.setItem('camday.lang', '{L}') }} catch (e) {{ }}")
    pg.goto(B + '?reset=1#home'); pg.wait_for_selector('#lpSel'); return pg
def quizzes(pg, L):   # what the placement quiz says: a skill that was not checked, some units open, most units open, a second try left open, subjects that disagree
    def answers(right): n = pg.evaluate("document.querySelector('.plbox-n').textContent.split('/').pop() | 0"); [(right(i) is not None and pg.evaluate('r => __ans(r)', right(i)), pg.click('#plNext')) for i in range(n)]; pg.wait_for_selector('#plScore,#plFew')
    pg.evaluate(LOAD, 26); pg.route('**/media/practice/s26/*.mp3', lambda r: r.fulfill(status=404) if r.request.method == 'HEAD' else r.continue_()); pg.click('[data-pl="26"]'); pg.wait_for_selector('#plNext', timeout=30000); answers(lambda i: i > 3); look(pg, L, 'a result without listening'); pg.unroute('**/media/practice/s26/*.mp3')
    for name, f in (('listening is weak', lambda i: i % 3 > 0 or i < 3), ('most units are open', lambda i: i % 2 == 0), ('left open', lambda i: None)): pg.click('#plAgain'); pg.wait_for_selector('#plNext', timeout=30000); answers(f); look(pg, L, 'a result: ' + name)
    pg.click('#plClose'); pg.wait_for_selector('#plSkip'); pg.evaluate(LOAD, 6); pg.click('[data-pl="6"]'); pg.wait_for_selector('#plNext', timeout=30000); answers(lambda i: i < 4); pg.click('#plGo'); pg.wait_for_selector('#plSplit'); look(pg, L, 'subjects that disagree')
def walk(b, L):
    pg = fresh(b, L); look(pg, L, 'home of a visitor')
    for r in 'v-1-1 ex-1-1 u-1 bank tests pc courses pricing help contact schools verify login forgot leaderboard terms privacy refund checkpoint'.split(): go(pg, L, r, 'visitor ' + r)
    # a parent signs up a child, step by step, and pays by bank transfer
    go(pg, L, 'signup', 'sign-up 1'); learner(pg, 'An', AGE(6)); look(pg, L, 'a child alone'); pg.click('#suNext1'); look(pg, L, 'a child alone, nothing filled in'); account(pg, 'lan@example.com'); pg.click('#suNext3'); pg.click('#plSkip'); pg.wait_for_selector('#suNext4'); look(pg, L, 'the question to a child alone')
    # a second child with the same address: whose account it is, the login name, and whose password was forgotten
    pg.click('#suNext4'); pg.click('.su-plan[data-plan="6"]'); pg.click('#suFree'); pg.wait_for_function("Core.S.me && location.hash.startsWith('#stage-')"); go(pg, L, 'settings', 'settings of a child alone'); pg.evaluate("document.querySelector('#moreKids button').click()")
    learner(pg, 'Bo', AGE(1), 'parent'); account(pg, 'lan@example.com'); look(pg, L, 'a second child'); pg.click('#suMore'); pg.click('#suNext3'); permissions(pg); pg.click('.su-plan[data-plan="1"]'); pg.click('#suFree'); pg.wait_for_selector('#suLogin'); pg.evaluate("document.querySelectorAll('#main > *, .modal-bg:not(:has(#suLogin))').forEach(x => x.remove())"); look(pg, L, 'the login name')   # the window alone: behind it stand the map and the story, whose names stay English
    pg.evaluate('Backend.signOut()'); pg.goto('about:blank'); pg.goto(B + '#forgot'); pg.fill('#fpEmail', 'lan@example.com'); pg.click('#fpSend'); pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); pg.wait_for_selector('#fpWhich'); look(pg, L, 'for which child')
    again = lambda: (pg.goto('about:blank'), pg.goto(B + '?reset=1#signup'))
    again(); pg.click('#whoParent'); pg.click('#suNext2'); look(pg, L, 'sign-up 1, nothing filled in'); pg.fill('#suChild', 'An'); pg.select_option('#suYear', str(Y - 16)); look(pg, L, 'about the child'); pg.click('#suNext2'); look(pg, L, '16 or not'); pg.select_option('#su16', 'yes'); pg.click('#suNext2'); look(pg, L, 'already 16')
    pg.click('#whoSelf'); pg.fill('#suChild', 'An'); pg.select_option('#suYear', str(Y - 17)); pg.click('#suNext2'); pg.wait_for_selector('#suEmail'); look(pg, L, 'a learner of 17'); account(pg, 'an17@example.com'); look(pg, L, 'the Stages of 17'); pg.click('.su-stage[data-stage="3"]', force=True); look(pg, L, 'a Stage that does not fit')
    again(); learner(pg, 'An', AGE(6), 'parent'); look(pg, L, 'sign-up 2'); pg.click('#suNext1'); look(pg, L, 'sign-up 2, nothing filled in')
    pg.fill('#suName', 'Mai Tran'); pg.fill('#suEmail', 'mai@example.com'); pg.fill('#suPw', 'password123'); pg.click('#suNext1'); pg.wait_for_selector('#suCode'); look(pg, L, 'the code')
    pg.fill('#suCode', '111111'); pg.click('#suCodeOk'); pg.wait_for_timeout(500); look(pg, L, 'a wrong code'); pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); pg.wait_for_selector('.su-stage'); look(pg, L, 'the Stage')
    pg.click('.su-stage[data-stage="7"]'); look(pg, L, 'another Stage than the usual one'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); look(pg, L, 'the quiz offer'); quizzes(pg, L); pg.click('#plSkip'); pg.wait_for_selector('#suTerms'); pg.click('#suNext4'); look(pg, L, 'what is agreed')
    permissions(pg); look(pg, L, 'free or pay now'); pg.click('.su-plan[data-plan="17"]'); pg.click('#suBtn'); pg.wait_for_selector('#orderBox'); look(pg, L, 'the order')
    pg.click('#payosPay'); look(pg, L, 'the order without the tick'); pg.check('#orderAgree'); pg.click('#payosPay'); pg.wait_for_selector('#paidWelcome', timeout=20000); look(pg, L, 'paid')
    pg.evaluate("document.querySelectorAll('.modal-bg').forEach(x => x.remove())"); go(pg, L, 'home', 'the question to the child'); child_yes(pg); pg.wait_for_timeout(600); look(pg, L, 'home')
    for r in ('settings', 'plans', 'profile', 'cert', 'help', 'sixteen'): go(pg, L, r, 'paid ' + r)
    go(pg, L, 'settings', 'settings, every part open'); pg.click('#ch-voice'); pg.wait_for_selector('.modal'); look(pg, L, 'a permission asks the parent'); pg.evaluate("document.querySelectorAll('.modal-bg').forEach(x => x.remove())")
    pg.evaluate("location.hash = document.querySelector('#ordersCard a').getAttribute('href')"); pg.wait_for_selector('#contract'); look(pg, L, 'the buttons over the contract'); pg.click('#contractAsk'); look(pg, L, 'change or refund'); pg.fill('#askWhy', 'wrong Stage'); pg.click('.modal .btn.primary'); pg.wait_for_selector('#requestReceipt'); look(pg, L, 'the number of the request')
    ok(not pg.errs, f'{L} no page errors {pg.errs[:2]}'); pg.context.close()
    # the older way to pay (a VietQR code of our own) and a paper after it was marked
    pg = fresh(b, L); testkeys(pg, 'stage7-unit03')
    pg.evaluate("Backend.signUp({ name: 'An', email: 'an@example.com', password: 'password123', birthYear: 2010, stage: 7, tester: true })"); pg.goto(B + '#home'); pg.reload(); pg.wait_for_timeout(1500); pg.evaluate('Core.switchUnit(3)'); pg.wait_for_timeout(600)
    for r in 'u-3 v-3-1 ex-3-1 test pcx-sci7-a-p1 xp target gm-3-1 words chl eou'.split(): go(pg, L, r, 'learner ' + r)
    pg.evaluate("(() => { const st = Core.cur(), s = Core.C.sections[0]; Core.vstate(st, s.id).stops[s.stops[0].id] = { done: true, ok: true, tries: 1 }; s.req.slice(0, 3).forEach((q, i) => { st.items[q.id] = { done: true, ok: i > 0, tries: i ? 1 : 2, score: i ? 1 : 0 }; }); st.time = 900; st.log = { [Core.today()]: [40, 900] }; Core.persist(); })()")
    for r in ('home', 'profile'): go(pg, L, r, 'half-way ' + r)
    pg.evaluate("(() => { const st = Core.cur(); Core.C.sections.forEach(s => { const v = Core.vstate(st, s.id); v.completed = true; s.stops.forEach(x => { v.stops[x.id] = { done: true, ok: true, tries: 1 }; }); s.req.forEach(q => { st.items[q.id] = { done: true, ok: true, tries: 1, score: 1 }; }); }); st.exp = { done: true }; Core.persist(); })()")
    pg.evaluate("(async () => { await Core.startClock(Core.UNIT, 'A'); await Core.submitTest(Core.cur(), 'A', {}, 'try1'); })()"); pg.wait_for_timeout(600)
    for r in ('result', 'remedial', 'home', 'tests', 'notice'): go(pg, L, r, 'after a test ' + r)
    ok(not pg.errs, f'{L} no page errors {pg.errs[:2]}'); pg.context.close()
    # a free account of a younger Stage
    pg = fresh(b, L); pg.evaluate("Backend.signUp({ name: 'An', email: 'an@example.com', password: 'password123', birthYear: new Date().getFullYear() - 9, stage: 4 })"); pg.goto(B + '#home'); pg.reload(); pg.wait_for_timeout(1500); go(pg, L, 'home', 'free home'); pg.context.close()
# words of the interface (each has a row in every dictionary) put into a unit of the course: a table, menus, matching, sorting, gaps, hints, explanations, notes, word cards, names
WORD = ['Time', 'Total', 'Yes', 'Score', 'Question', 'Science', 'Practice', 'Level']
def planted(n=3, stage=7):
    W = lambda p: json.load(open(os.path.join(os.path.dirname(__file__), '..', 'web', 'content', p), encoding='utf-8')); d, x = W(f'stage{stage}-unit{n:02d}.json'), W(f'stage{stage}.json'); s = d['sections'][0]
    data = {'caption': 'Total', 'head': ['Time', 'Score'], 'rows': [['Yes', 'Level'], ['Question', '5 minutes']]}
    base = lambda i, **k: {'id': f'plant{i}', 'obj': s['objs'][0], 'diff': 'M', 'lvl': 'E', 'hint': 'Practice', 'reason': 'Total.', 'prompt': 'Time', **k}
    s['req'] = [base(1, type='mcq', data=data, options=[{'t': 'Time', 'ok': True}, {'t': 'Total', 'fb': 'Science'}, {'t': 'Score', 'fb': 'Level'}], fixed=True), base(2, type='num', answer=5, tol=0, unit='Level', units=['Level', 'Score']),
                base(3, type='match', pairs=[{'l': 'Time', 'r': 'Total'}, {'l': 'Score', 'r': 'Level'}]), base(4, type='grid', cols=['Time', 'Total'], mode='classify', rows=[{'l': 'Science', 'a': ['Time']}, {'l': 'Yes', 'a': ['Total']}]),
                base(5, type='order', items=['Time', 'Total', 'Score', 'Level']), base(6, type='table', head=['Time', 'Total'], rows=[['Score', {'ans': 5}]]), base(7, type='cloze', text='Time {0} Total', blanks=[['x']])]
    for q in d['tests']['A'][:9] + d['tests']['B'][:9]: q.pop('fig', None); q['ctx'] = 'Science'; q['data'] = data
    s['read'] = [{'k': 'idea', 't': 'Time', 'p': ['Total', '**Score** 5'], 'table': data}, {'k': 'summary', 't': 'Practice', 'p': ['Level']}]; s['vocab'] = [{'w': 'Time', 'def': 'Total', 'emoji': '⏱'}]
    d['unit']['title'] = x['units'][n - 1]['t'] = 'Science'; d['unit']['blurb'] = 'Level'; s['title'] = x['units'][n - 1]['sections'][0]['t'] = 'Time'; d['objectives'][s['objs'][0]]['t'] = 'Practice'; return d, x
# what stands on the page under these selectors, letters only
SAY = "q => [...document.querySelectorAll(q)].filter(e => e.offsetParent || e.tagName === 'OPTION').map(e => (e.textContent || e.getAttribute('aria-label') || '').trim()).filter(t => /\\p{L}/u.test(t))"
def course(b, L):
    d, x = planted(); pg = b.new_context(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce').new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e))); testkeys(pg, 'stage7-unit03')
    pg.route('**/content/stage7-unit03.json*', lambda r: r.fulfill(json=d)); pg.route('**/content/stage7.json*', lambda r: r.fulfill(json=x)); pg.add_init_script(f"localStorage.setItem('camday.lang', '{L}'); const raf = requestAnimationFrame; window.rounds = 0; window.requestAnimationFrame = f => {{ if (f.name === 'trDom') window.rounds++; return raf.call(window, f); }}")
    D = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'web', 'i18n', L + '.json'), encoding='utf-8'))['t']; bad_ = {D[w] for w in WORD}   # the words in the other language: none may stand where the course is drawn
    pg.goto(B + '?reset=1#home'); pg.wait_for_selector('#main'); pg.evaluate("Backend.signUp({ name: 'An', email: 'an@example.com', password: 'password123', birthYear: 2010, stage: 7, tester: true })"); pg.goto(B + '#home'); pg.reload(); pg.wait_for_timeout(1500); pg.evaluate('Core.switchUnit(3)'); pg.wait_for_timeout(600)
    def rest(name): pg.wait_for_timeout(1500); pg.evaluate('window.rounds = 0'); pg.wait_for_timeout(2000); n = pg.evaluate('window.rounds'); ok(n <= 2, f'{L} nobody touches {name}: it is not translated again (rounds in 2 s: {n})')
    def english(sel, name): t = pg.evaluate(SAY, sel); hit = [a for a in t if any(z in a for z in bad_)]; ok(t and not hit, f'{L} {name} stays English: {(hit or t)[:5]}')
    def open_(r, sel): pg.evaluate(f"location.hash = '{r}'"); pg.wait_for_selector(sel); pg.wait_for_timeout(700)
    open_('v-3-1', '#sciRead'); english('#sciRead h2:not(.lex), #sciRead .lp, #sciRead table, .side .fold li', 'a lesson to read, with its table and its objectives'); head = pg.inner_text('.subbar .ttl'); ok('Time' in head and 'Lesson' not in head, f'{L} the bar over the lesson: the words are translated, the name of the lesson is not: {head}'); rest('a lesson')
    open_('ex-3-1', '.fcard'); check = pg.inner_text('.fcard .qacts .btn.primary'); ok(check == D['Check answer'], f'{L} the button of a question is translated: {check}')
    english('.fcard .qctx table caption, .fcard .qctx th, .fcard .qctx td', 'Practice: a table whose headings are words of the interface'); rest('a Practice question')
    pg.click('.fcard .hintbtn'); pg.click('.fcard .opt:nth-child(2)'); pg.click('.fcard .qacts .btn.primary'); pg.wait_for_timeout(400); english('.fcard .hintbox p, .fcard .fb p', 'the hint and what is said of a wrong answer'); pg.click('.fcard .opt:nth-child(3)'); pg.click('.fcard .qacts .btn.primary'); pg.wait_for_timeout(400); english('.fcard .ansline span, .fcard .reason, .fcard .steps', 'the right answer and its explanation')
    for i, sel in ((1, 'select option:not([value=""])'), (2, '.mleft, .mchip, .mrow option:not([value=""])'), (3, 'table.grid th[scope=row], table.grid option:not([value=""])'), (4, '.order li > span:first-child'), (5, 'table.grid th, table.grid td'), (6, '.cloze')):
        pg.locator('.fstrip .fq').nth(i).click(); pg.wait_for_timeout(500); english(f'.fcard :is({sel})', f'question {i + 1}')
    label = pg.evaluate("(() => { document.querySelectorAll('.fstrip .fq')[2].click(); return new Promise(r => setTimeout(() => r([document.querySelector('.fcard .mrow select').getAttribute('aria-label'), document.querySelector('.fcard .mrow option').textContent]), 500)); })()"); ok(label[0] in WORD and label[1] == D['— choose —'], f'{L} a menu: its name is a word of the question, "choose" is translated: {label}')
    pg.evaluate("(() => { const st = Core.cur(); Core.C.sections.forEach(s => { const v = Core.vstate(st, s.id); v.completed = true; s.stops.forEach(x => { v.stops[x.id] = { done: true, ok: true, tries: 1 }; }); s.req.forEach(q => { st.items[q.id] = { done: true, ok: true, tries: 1, score: 1 }; }); }); st.exp = { done: true }; Core.persist(); })()")
    open_('home', '#leaveAnyway, #homeBand'); pg.query_selector('#leaveAnyway') and pg.click('#leaveAnyway'); pg.wait_for_selector('#homeBand'); english('.dr-t > b, .stamps .here small', 'the name of a lesson and of a unit on the home page'); rest('the home page')
    open_('test', '#startTest'); pg.click('#startTest'); pg.wait_for_selector('#pcSheet'); pg.wait_for_timeout(700); english('#pcSheet .qctx p, #pcSheet table.data caption, #pcSheet table.data th, #pcSheet table.data td', 'Unit Test: a table whose headings are words of the interface')
    pg.evaluate('window.rounds = 0'); pg.wait_for_timeout(3000); n = pg.evaluate('window.rounds'); ok(n <= 6, f'{L} in the exam room only the clock moves: {n} rounds in 3 s')
    over = pg.evaluate("""t => { const w = document.createElement('div'); w.className = 'modal-bg'; w.innerHTML = '<div class="modal"><button type="button" class="mclose">x</button><h3></h3><p>.</p></div>'; const h = w.querySelector('h3'); h.textContent = t; document.body.append(w); const x = w.querySelector('.mclose').getBoundingClientRect(), r = document.createRange(), n = h.firstChild; r.setStart(n, 0); r.setEnd(n, 6); const c = r.getClientRects()[0]; w.remove(); return c.left < x.right && c.right > x.left && c.top < x.bottom; }""", 'أنشئ حسابًا لتقرأ الدرس كاملًا مع كل الأمثلة' if L == 'ar' else 'Tạo tài khoản để đọc cả bài học này')
    ok(not over, f'{L} the close button of a window covers no letter of its title (RTL-CLOSE-01)')
    ok(not pg.errs, f'{L} no page errors {pg.errs[:2]}'); pg.context.close()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    for L in sys.argv[1:] or ('en', 'vi', 'ar'):
        seen.clear()
        if L != 'ar': walk(b, L)
        if L != 'en': course(b, L)
    b.close()
print(f'{n - len(bad)} of {n} passed'); sys.exit(1 if bad else 0)
