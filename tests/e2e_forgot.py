"""Forgotten password: the address, the six digits of the letter, a new password, and in. The old password stops working; nobody is told in advance whether an address has an account.
With several children at one address the family says whose password it is; a login name works like an address (FAMILY-LOGIN-01)."""
import os, sys
from playwright.sync_api import sync_playwright
from family_help import AGE, Y, learner
BASE = os.environ.get('BASE', 'http://localhost:8765/'); SHOTS = os.environ.get('SHOTS'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def go(pg, r): pg.evaluate("r=>location.hash=r", r)
def shot(pg, n):
    if SHOTS: pg.screenshot(path=f'{SHOTS}/{n}.png', full_page=True)
def login(pg, email, pw):
    go(pg, 'signin'); pg.wait_for_selector('#siEmail'); pg.fill('#siEmail', email); pg.fill('#siPw', pw); pg.click('#siBtn')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1200, 'height': 900}, reduced_motion='reduce'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#lpSel')
    pg.evaluate("Backend.signUp({ name: 'Linh Pham', email: 'linh@example.com', password: 'old-password', birthYear: 2010, stage: 6 }).then(() => Backend.signOut())"); pg.goto(BASE); pg.wait_for_selector('#lpSel')
    go(pg, 'signin'); pg.click('a[href="#forgot"]'); pg.wait_for_selector('#fpEmail'); shot(pg, 'forgot-1')
    pg.fill('#fpEmail', 'linh@'); pg.click('#fpSend'); ok('valid email' in pg.inner_text('#forgotCard .err'), 'F1 A half-typed address is refused')
    pg.fill('#fpEmail', 'an.nguyen@hanoi'); pg.click('#fpSend'); ok('teacher' in pg.inner_text('#forgotCard .err'), 'F2 A school login: the teacher gives a new password')
    pg.fill('#fpEmail', 'nobody@example.com'); pg.press('#fpEmail', 'Enter'); pg.wait_for_selector('#suCode'); ok('nobody@example.com' in pg.inner_text('#codeSent'), 'F3 An unknown address looks like any other until its code is typed')
    pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); pg.wait_for_selector('#fpNone'); ok('no Camday account' in pg.inner_text('#fpNone') and pg.input_value('#fpEmail') == 'nobody@example.com', 'F4 With the code: no account there, the address can be corrected'); shot(pg, 'forgot-none')
    pg.fill('#fpEmail', 'Linh@Example.com'); pg.click('#fpSend'); pg.wait_for_selector('#suCode'); shot(pg, 'forgot-2')
    pg.fill('#suCode', '111111'); pg.click('#suCodeOk'); pg.wait_for_function("document.querySelector('.codebox .err').textContent"); ok(pg.query_selector('#fpPw') is None, 'F5 A wrong code opens nothing')
    pg.fill('#suCode', '123456'); pg.press('#suCode', 'Enter'); pg.wait_for_selector('#fpPw'); shot(pg, 'forgot-3')
    pg.fill('#fpPw', 'short'); pg.click('#fpSave'); pg.wait_for_function("document.querySelector('#forgotCard .err').textContent"); ok('8 characters' in pg.inner_text('#forgotCard .err'), 'F6 A short password is refused, the code is not asked again')
    pg.click('.geye'); ok(pg.get_attribute('#fpPw', 'type') == 'text' and pg.get_attribute('.geye', 'aria-pressed') == 'true', 'F7 The password can be shown')
    pg.evaluate("window.nSave = 0; { const save = Backend.resetSave, into = Backend.signIn; let cut = true; Backend.resetSave = f => { nSave++; return save(f); }; Backend.signIn = f => { if (cut) { cut = false; return Promise.reject({ code: 'network' }); } return into.call(Backend, f); }; } 0")
    pg.fill('#fpPw', 'new-password'); pg.click('#fpSave'); pg.wait_for_function("nSave === 1 && document.querySelector('#forgotCard .err').textContent && !document.querySelector('#fpSave').disabled"); pg.click('#fpSave')
    pg.wait_for_function("location.hash==='#home'"); ok(pg.evaluate("Core.S.me.user.email") == 'linh@example.com' and pg.evaluate('nSave') == 1, 'F8 Saved, and logged in; when the line drops in between, the next press logs in and does not ask for a second change (the ticket is good once)')
    pg.evaluate("Backend.signOut()"); pg.reload(); pg.wait_for_selector('#lpSel')
    login(pg, 'linh@example.com', 'old-password'); pg.wait_for_function("document.querySelector('.err') && document.querySelector('.err').textContent"); ok('do not match' in pg.inner_text('.err'), 'F9 The old password no longer works')
    login(pg, 'linh@example.com', 'new-password'); pg.wait_for_function("location.hash==='#home'"); ok(True, 'F10 The new one does')
    pg.evaluate("Backend.signOut()"); pg.set_viewport_size({'width': 360, 'height': 740}); pg.evaluate("localStorage.setItem('camday.lang','vi')"); pg.goto(BASE + '#forgot'); pg.reload(); pg.wait_for_selector('#fpEmail'); pg.wait_for_timeout(600)
    txt = pg.inner_text('#forgotCard'); ok('mã 6 số' in txt and 'Gửi mã cho tôi' in txt and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), 'F11 Phone, in Vietnamese: all texts translated, nothing runs over'); shot(pg, 'forgot-vi-1')
    pg.fill('#fpEmail', 'linh@example.com'); pg.click('#fpSend'); pg.wait_for_selector('#suCode'); pg.wait_for_timeout(300); shot(pg, 'forgot-vi-2'); pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); pg.wait_for_selector('#fpPw'); pg.wait_for_timeout(300); shot(pg, 'forgot-vi-3')
    # the code step in every language, for a forgotten password and at sign-up: no English sentence is left, the address and the digits stay as they are (CODE-LANG-01)
    left = "s => (t => [document.querySelector(s).innerText, ...[...document.querySelectorAll(s + ' [aria-label]')].map(e => e.getAttribute('aria-label'))].join('\\n').match(t))(/(?!Camday|VietQR)\\b[A-Za-z]{3,}(?: [A-Za-z]{2,})+/g) || []"
    for L in ('ar', 'hi', 'zh', 'vi'):
        for r, card in (('forgot', '#forgotCard'), ('signup', '.gatecard, .suwizard, .authcard')):
            pg.evaluate("l => localStorage.setItem('camday.lang', l)", L); pg.goto(BASE + '#' + r); pg.reload()
            if r == 'forgot': pg.wait_for_selector('#fpEmail'); pg.fill('#fpEmail', 'linh@example.com'); pg.click('#fpSend')
            else: learner(pg, 'An', AGE(7), 'parent'); pg.fill('#suName', 'Linh'); pg.fill('#suEmail', 'new@example.com'); pg.fill('#suPw', 'new-password'); pg.click('#suNext1')
            pg.wait_for_selector('#suCode'); pg.fill('#suCode', '111111'); pg.click('#suCodeOk'); pg.wait_for_function("document.querySelector('.codebox .err').textContent"); pg.wait_for_timeout(500); shot(pg, f'code-{r}-{L}')
            got = pg.evaluate(left, '.codebox') if L != 'vi' else ([] if 'mã 6 số' in pg.inner_text('.codebox') else ['no Vietnamese']); ok(not got and 'example.com' in pg.inner_text('#codeSent'), f'F13 The code step at {r}, {L}: ' + '; '.join(got[:4]))
    # two children, one address
    pg.evaluate("localStorage.setItem('camday.lang', 'en')"); names = pg.evaluate("async y => { const g = { parent: true, terms: true, data: true }, f = { who: 'parent', ticket: 'demo', agree: g, name: 'Lan Pham', email: 'lan@gmail.com', password: 'old-password' }; await Backend.signUp({ ...f, child: 'Nguyễn Minh An', birthYear: y - 12, stage: 7 }); const r = await Backend.signUp({ ...f, more: true, child: 'Nguyễn Gia Bảo', birthYear: y - 8, stage: 3 }); await Backend.signOut(); return r.login; }", Y)
    def change(who, pick, pw):
        pg.goto('about:blank'); pg.goto(BASE + '#forgot'); pg.wait_for_selector('#fpEmail'); pg.fill('#fpEmail', who); pg.click('#fpSend'); pg.wait_for_selector('#suCode'); told = pg.inner_text('#codeSent'); pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); pg.wait_for_selector('#fpWhich,#fpPw'); kids = pg.eval_on_selector_all('#fpWhich button', 'l => l.map(x => x.dataset.login)')
        if pick: shot(pg, 'forgot-which'); pg.click(f'#fpWhich [data-login="{pick}"]')
        pg.fill('#fpPw', pw); pg.click('#fpSave'); pg.wait_for_function("location.hash==='#home'"); me = pg.evaluate("Core.S.learners[0].nickname"); pg.evaluate("Backend.signOut()"); return told, kids, me
    a = change('lan@gmail.com', names, 'pass-of-bao'); ok(a[1:] == (['lan@gmail.com', names], 'Bảo'), f'F14 The address of two children: the family chooses whose password it is {a[1:]}')
    c = change(names, None, 'other-of-bao'); ok(c[1:] == ([], 'Bảo') and 'lan@gmail.com' not in c[0], f'F15 With the login name nobody is asked, and the page does not show the address of the parent {c}')
    ok(pg.evaluate("n => Promise.all([['lan@gmail.com', 'old-password'], [n, 'other-of-bao'], [n, 'old-password']].map(([email, password]) => Backend.signIn({ email, password }).then(() => 1, () => 0)))", names) == [1, 1, 0], 'F16 The other child keeps the password')
    ok(not errs, 'F12 No page errors ' + '; '.join(errs[:3])); b.close()
bad = [x for x in LOG if x.startswith('FAIL')]; print(f'{len(LOG) - len(bad)}/{len(LOG)} passed'); sys.exit(1 if bad else 0)
