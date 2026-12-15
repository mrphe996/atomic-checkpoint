"""Settings › App and reminders (preview build): the install row is shown; the daily reminder switch appears only when the site has a
VAPID public key (config). Run with the default config; the test writes config.js with a stand-in key and restores it. Server on :8765."""
import os, sys, subprocess
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
def cfg(**env): subprocess.run(['node', 'tools/write-config.mjs'], cwd=ROOT, env={**os.environ, **env}, check=True, capture_output=True)
SIGNUP = """(async()=>{ await Backend.signUp({email:'app@example.com',password:'password123',name:'Ana App',birthYear:2013,grade:'Year 7',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); location.hash='settings'; })()"""
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs = []
        for key in ('', 'BNbxGYNMhEIi9zrneh7mqV4oUanjLUK3m-mYZBc62frMKrEoMk88r3Lk596T0ck9xlT-ASF7ytQzpIvHj6EWkQ'):
            cfg(VAPID_PUBLIC_KEY=key) if key else cfg()
            pg = b.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core'); pg.evaluate(SIGNUP); pg.wait_for_selector('#appCard', timeout=15000)
            t = pg.inner_text('#appCard')
            if not key: ok('Put Camday on the home screen' in t and pg.query_selector('#remBtn') is None, 'P1 Without a key: the install row shows, no reminder switch')
            else:
                pg.wait_for_function("document.querySelector('#remBtn') && document.querySelector('#remBtn').textContent.length > 0")
                ok('Daily reminder' in t and pg.inner_text('#remBtn') == 'Turn on daily reminders', 'P2 With a key: the daily reminder switch shows')
            pg.close()
        pg = b.new_page(); pg.goto(BASE + '?reset=1'); mf = pg.evaluate("fetch('manifest.webmanifest').then(r => r.json())")
        ok(mf['short_name'] == 'Camday' and any(i['sizes'] == '512x512' for i in mf['icons']) and mf['display'] == 'standalone', 'P3 The web app manifest has the name, a 512 px icon and standalone display')
        pg.goto(BASE + '?reset=1'); pg.wait_for_function("navigator.serviceWorker && navigator.serviceWorker.getRegistration().then(r => !!r)", timeout=15000)
        ok(True, 'P4 The service worker registers')
        ok(not errs, f'P5 No page errors {errs[:2]}')
        b.close()
finally:
    cfg()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed"); sys.exit(0 if all(l.startswith('PASS') for l in LOG) else 1)
