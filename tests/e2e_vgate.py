"""Lesson videos through the gate (VIDEO_GATE set): the player asks the gate for each video and plays only the signed link it returns;
a refused video gets no public link. The gate is faked here (tests/test_media.mjs covers its rules); the test gives the page a config with it. Server on :8765."""
import os, sys, json
from playwright.sync_api import sync_playwright
from _nostory import config
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
asked = []; fetched = []
def gate(route):
    f = json.loads(route.request.post_data or '{}').get('f', ''); asked.append(f)
    if f.startswith('sc7/5-'): return route.fulfill(status=403, content_type='application/json', body='{"error":"not_in_your_courses"}')
    route.fulfill(status=200, content_type='application/json', headers={'Access-Control-Allow-Origin': '*'}, body=json.dumps({'url': 'https://signed.test/' + f + '?token=t'}))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx = config(b.new_context(viewport={'width': 1280, 'height': 900}), VIDEO_BASE='https://bucket.test/', VIDEO_GATE='https://gate.test/media'); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    ctx.route('https://gate.test/**', gate); ctx.route('https://signed.test/**', lambda r: (fetched.append(r.request.url), r.fulfill(status=200, content_type='application/pdf', body=b'%PDF-1.4'))); ctx.route('https://bucket.test/**', lambda r: r.fulfill(status=404))
    pg.goto(BASE + '?reset=1#welcome'); pg.wait_for_selector('#lpSel')
    ok(pg.evaluate('ATOMIC_CONFIG.videoGate') == 'https://gate.test/media', 'G0 Built with the gate')
    pg.click('#lpSel [data-n="7"]'); pg.wait_for_selector('#homePanel video[src]', timeout=20000, state='attached')
    src = pg.get_attribute('#homePanel video', 'src') or ''
    ok(src.startswith('https://signed.test/sc7/3-1') and 'bucket.test' not in src and any(a.startswith('sc7/3-1') for a in asked), f'G1 The home page plays the signed link from the gate ({src[:60]})')
    pg.click('#cdOpen'); pg.wait_for_function("/^#v-\\d+-1$/.test(location.hash)", timeout=20000); pg.wait_for_selector('video', state='attached', timeout=20000); pg.wait_for_timeout(1000)
    srcs = pg.eval_on_selector_all('video', 'vs => vs.map(v => v.getAttribute("src") || v.currentSrc || "")')
    ok(any(srcs) and all(s.startswith(('https://signed.test/', 'blob:')) for s in srcs if s) and any('/sc7/3-1' in u for u in fetched[1:] or fetched),
       f'G2 The preview lesson video comes through the gate (signed link, or the player\'s blob copy of it: {[s[:40] for s in srcs]}, fetched {[u[:45] for u in fetched]})')
    ok(all('bucket.test' not in s for s in srcs) and 'bucket.test' not in pg.content(), 'G3 No public bucket link anywhere on the page')
    # documents: a free account on its free unit (3) opens the reading pack through the gate; book pages too
    pg.goto(BASE + '?reset=1'); pg.wait_for_function('window.Backend && window.Core')
    pg.evaluate("(async()=>{ await Backend.signUp({email:'gate7@example.com',password:'password123',name:'Gate Kid',birthYear:2013,grade:'Year 7',stage:7,country:'VN',schoolOther:'Camday'}); await Core.boot(Core.C); location.hash='u-3'; })()")
    pg.wait_for_selector('#readPdf', timeout=20000)
    with pg.expect_popup() as pop: pg.click('#readPdf')
    tab = pop.value; tab.wait_for_load_state('domcontentloaded', timeout=10000) if tab.url == 'about:blank' else None; pg.wait_for_timeout(800)
    ok(tab.url.startswith('https://signed.test/books/s7u03.pdf') or tab.url.startswith('https://signed.test/read/'), f'G5 Download PDF opens the signed copy ({tab.url[:60]})')
    pg.bring_to_front()
    u = pg.evaluate("CamGate('media/books/s7u03/p0001.webp?v=3')")
    ok(u == 'https://signed.test/books/s7u03/p0001.webp?token=t', f'G6 Book pages come through the gate ({u})')
    ok(pg.evaluate("CamGate('media/books/index.json')") == 'media/books/index.json', 'G7 Index files stay plain (not secret)')
    ok(not errs, f'G4 No page errors {errs[:2]}')
    b.close()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed"); sys.exit(0 if all(l.startswith('PASS') for l in LOG) else 1)
