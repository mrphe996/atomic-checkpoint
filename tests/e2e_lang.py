"""One language on a screen (ONE-LANG-01): the English page shows no Vietnamese, the Vietnamese page shows no English of the interface. Questions, lessons, names of units and experiments are taught in English and are left out
(whatever stands in the loaded course is not counted). python3 tests/e2e_lang.py [en|vi]  (needs `node tools/dev-server.mjs`)"""
import os, re, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from family_help import account, permissions, child_yes
from _nostory import testkeys
B = os.environ.get('BASE', 'http://localhost:8765/'); n = 0; bad = []; Y = datetime.date.today().year
def ok(c, t):
    global n; n += 1; print(('ok   ' if c else 'FAIL ') + t, flush=True); c or bad.append(t)
LEFT = r"""L => {
  const VI = /[ăâđêôơưàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]/i, norm = s => String(s).replace(/\*\*|[_~]/g, '').replace(/\s+/g, ' ').toLowerCase();
  if (L === 'vi' && window.__k !== Core.UNIT) { const S = [], seen = new Set(), go = o => { if (o == null) return; if (typeof o === 'string') { S.push(o); return; } if (typeof o !== 'object' || seen.has(o)) return; seen.add(o); for (const k in o) go(o[k]); }; go(Core.C); go(Core.INDEX); window.__big = norm(S.join(' | ')); window.__k = Core.UNIT; }
  const out = [], vis = e => { const r = e.getClientRects(); return r.length && r[0].width > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  // the language picker, the legal name and address of the company, the contract and the order it is made from (the version that applies is Vietnamese), what the learner typed
  const skip = L === 'vi' ? 'script, style, option, svg, code, .demobar, .langpill, .fco, .fcopy, .dmca, .a4, .opt, .qp, .katex, .trans, .cap, .reader, .notes, .pctext, .pcprompt, .pctable, .cloze, .spb, .legaltab, .wpract, .lp-head, .lpw-txt, .tp-words, .lp-unit, .lp-ut, .lp-bar, .u4objs, .u4topic .d, .xp-head h2, .xp-head .muted, .xp-brief p, .xp-brief li, #legalLang' : 'script, style, .demobar, .langpill, option[lang], .fco, #contract, #reportView, #legalLang, .legal li';
  const bare = t => norm(t).replace(/^(unit \d+|\d+(\.\d+)?)( ·)? /, '').replace(/^[^a-z0-9]+|[^a-z0-9]+$/g, '');
  const wrong = t => (L === 'vi' ? /[A-Za-z]{3,}/.test(t) && !VI.test(t) && bare(t) && !window.__big.includes(bare(t)) : VI.test(t.replace(/(\d)đ/g, '$1').replace(/CÔNG TY TNHH CÔNG NGHỆ VÀ ĐÀO TẠO GIÁO DỤC ATOMIC/g, '')));   // the sign of the đồng and the registered name
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const x = w.currentNode, p = x.parentElement, t = x.nodeValue.replace(/\s+/g, ' ').trim(); if (t && p && !p.closest(skip) && vis(p) && wrong(t)) out.push(t.slice(0, 120)); }
  document.querySelectorAll('[placeholder], [title]').forEach(e => { if (!e.closest(skip) && vis(e)) for (const a of ['placeholder', 'title']) { const t = e.getAttribute(a); if (t && wrong(t)) out.push(a + ': ' + t.slice(0, 120)); } });
  if (wrong(document.title) && L !== 'vi') out.push('title: ' + document.title);
  return [...new Set(out)]; }"""
# words that are the same in both languages, and plain Vietnamese words without a mark
SAME = re.compile(r"(?i)^(placeholder: |title: )?[\W\d]*((Unit|Units|Stage|ESL|Camday|Tutor|Progress Check|Checkpoint|Unit Test|End of Unit Test|PDF|XP|Cambridge|THCS|VietQR|payOS|VISA|Mastercard|Apple Pay|Google Pay|Micro|Menu|Email|Video|Junior|Senior|Set|Paper|An|Mai|Tran|Thi|AI|Zalo|Facebook|DMCA\S*|PROTECTED|Protection Status|Atomic Education|Xem|Nghe|Trang|sao|sau|sai|xong|thg|do|academy|Made-up reason|Maths Challenge|Kangaroo|AE-S7-2026-XXXXXXXX|\S+@\S+)[\W\d]*)+$")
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
def walk(b, L):
    pg = fresh(b, L); look(pg, L, 'home of a visitor')
    for r in 'v-1-1 ex-1-1 u-1 bank tests pc courses pricing help contact schools verify login forgot leaderboard terms privacy refund checkpoint'.split(): go(pg, L, r, 'visitor ' + r)
    # a parent signs up a child, step by step, and pays by bank transfer
    go(pg, L, 'signup', 'sign-up 1'); pg.click('#whoChild'); pg.wait_for_selector('#askParent'); look(pg, L, 'a child alone'); pg.evaluate("location.hash = 'home'"); pg.wait_for_timeout(500); go(pg, L, 'signup', 'sign-up 1 again')
    pg.click('#whoParent'); look(pg, L, 'sign-up 2'); pg.click('#suNext1'); look(pg, L, 'sign-up 2, nothing filled in')
    pg.fill('#suName', 'Mai Tran'); pg.fill('#suEmail', 'mai@example.com'); pg.fill('#suPw', 'password123'); pg.click('#suNext1'); pg.wait_for_selector('#suCode'); look(pg, L, 'the code')
    pg.fill('#suCode', '111111'); pg.click('#suCodeOk'); pg.wait_for_timeout(500); look(pg, L, 'a wrong code'); pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); pg.wait_for_selector('#suYear')
    pg.fill('#suChild', 'An'); pg.select_option('#suYear', str(Y - 16)); look(pg, L, 'about the child'); pg.select_option('#suYear', str(Y - 9)); pg.select_option('#suGrade', index=4); pg.click('#suNext2'); pg.wait_for_selector('.su-stage'); look(pg, L, 'the Stage')
    pg.click('.su-stage[data-stage="7"]'); pg.click('#suNext3'); pg.wait_for_selector('#plSkip'); look(pg, L, 'the quiz offer'); pg.click('#plSkip'); pg.wait_for_selector('#suTerms'); pg.click('#suNext4'); look(pg, L, 'what is agreed')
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
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    for L in sys.argv[1:] or ('en', 'vi'): seen.clear(); walk(b, L)
    b.close()
print(f'{n - len(bad)} of {n} passed'); sys.exit(1 if bad else 0)
