"""Streak freezes and study friends on the dashboard. Server on :8765."""
import os, sys
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
SIGNUP = """(async(e,n)=>{ await Backend.signUp({email:e,password:'password123',name:n,birthYear:2013,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); })"""
# 7 days in a row ending the day before yesterday, and one freeze in hand
SEVEN = """(() => { const st = Core.cur(), d = new Date(); st.days = []; for (let i = 8; i >= 2; i--) { const x = new Date(d); x.setDate(d.getDate() - i); st.days.push(`${x.getFullYear()}-${String(x.getMonth()+1).padStart(2,'0')}-${String(x.getDate()).padStart(2,'0')}`); }
  Core.S.states.streak = { have: 1, used: [], e: '2026-01-01' }; Core.persist(); })()"""
def home(pg): pg.evaluate("location.hash='x';location.hash='home'"); pg.wait_for_selector('#weekCard'); pg.wait_for_timeout(900)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core && window.StudyCore')
    pg.evaluate(SIGNUP + "('ana@example.com','Ana')"); pg.wait_for_timeout(1500)
    pg.evaluate(SEVEN); home(pg)
    ok(pg.evaluate("Core.S.states.streak.have") == 0 and len(pg.evaluate("Core.S.states.streak.used")) == 1, 'F1 A missed day is covered by the freeze')
    ok(pg.evaluate("Core.streak(Core.cur())") >= 8, f"F2 The streak lives on ({pg.evaluate('Core.streak(Core.cur())')} days)")
    ok('0 streak freezes' in pg.inner_text('#freezeRow'), 'F3 The freeze row shows none left')
    pg.click('#friendOpen'); pg.wait_for_function("/^[A-Z0-9]{6}$/.test(document.querySelector('#myFriendCode').textContent)")
    code = pg.inner_text('#myFriendCode'); ok(len(code) == 6, f'F4 Ana has a friend code {code}')
    pg.fill('#friendCodeIn', code); pg.click('#friendAddBtn'); pg.wait_for_timeout(500); ok('own code' in pg.inner_text('#friendsBox'), 'F5 Her own code is refused')
    pg.evaluate("(async()=>{ await Backend.signOut(); })()"); pg.wait_for_timeout(800)
    pg.evaluate(SIGNUP + "('ben@example.com','Ben')"); pg.wait_for_timeout(1500)
    pg.evaluate("Core.cur().days = [Core.today()]; Core.persist()"); home(pg)
    pg.click('#friendOpen'); pg.fill('#friendCodeIn', code.lower()); pg.click('#friendAddBtn'); pg.wait_for_selector('#friendsBox .frrow', timeout=8000)
    t = pg.inner_text('#friendsBox'); ok('Ana' in t, f'F6 Ben adds Ana by code ({t[:80]!r})')
    pg.fill('#friendCodeIn', 'ZZZZZZ') if pg.is_visible('#friendCodeIn') else None
    pg.once('dialog', lambda d: d.accept()); pg.click('.frx'); pg.wait_for_timeout(600); ok(pg.query_selector('#friendsBox .frrow') is None, 'F7 Removing the friend clears the row')
    ok(not errs, f'F8 No page errors {errs[:2]}')
    b.close()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed"); sys.exit(0 if all(l.startswith('PASS') for l in LOG) else 1)
