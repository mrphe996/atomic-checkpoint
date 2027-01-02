"""Stage 6 Units 1-9 (STAGE=5 UNITS=1,2 … for another stage): every unit has 8 Core questions per lesson, two 29-item / 40-mark papers with four sections, recordings
from the course book (cup:, not in git) or our own (media/practice/, which must load), and a listening practice question that renders with its recording, its pictures if it has any, and no page errors."""
import os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
ST = int(os.environ.get('STAGE', '6')); UNITS = [int(x) for x in os.environ.get('UNITS', '1,2,3,4,5,6,7,8,9').split(',')]
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_context(viewport={'width': 1280, 'height': 900}).new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'s6all@example.com',password:'password123',name:'Al All',birthYear:2014,grade:'Year 6',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.buy([KK], 0).catch(() => {}); await Core.switchStage(KK); })()""".replace('KK', str(20 + ST)))
    pg.wait_for_timeout(2500)
    for u in UNITS:
        r = pg.evaluate(f"""(async () => {{ await Core.switchUnit({u}); const C = Core.C, T = C.tests, me = Core.cur();
          C.sections.forEach(s => {{ const vs = Core.vstate(me, s.id); vs.completed = true; s.stops.forEach(x => vs.stops[x.id] = {{ done: true, ok: true, tries: 1 }}); }}); Core.persist();
          const papers = ['A', 'B'].map(f => [T[f].length, T[f].reduce((s, q) => s + q.pts, 0), new Set(T[f].map(q => q.sec)).size]);
          const qs = C.sections.flatMap(s => ['req','prac','adv','more'].flatMap(k => s[k] || [])).concat(T.A, T.B);
          const srcs = [...new Set(qs.flatMap(q => [q.listen && q.listen.audio].concat((q.segs || []).map(g => g.audio))).filter(Boolean))];
          const st = await Promise.all(srcs.filter(s => !s.startsWith('cup:')).map(async s => (await fetch(s)).status));
          return {{ papers, core: C.sections.every(s => s.req.length === 8), speech: qs.filter(q => q.listen && !q.listen.audio).length, n: srcs.length, cup: srcs.every(s => /^(cup:|media\\/practice\\/)/.test(s)), play: st.every(x => x === 200),
                   lsec: (C.sections.find(s => s.req.some(q => q.listen)) || {{}}).id }}; }})()""")
        ok(all(x == [29, 40, 4] for x in r['papers']) and r['core'] and r['speech'] == 0 and r['n'] >= 3 and r['cup'] and r['play'], f'U{u}: papers {r["papers"]}, Core 8 everywhere, {r["n"]} recordings (our own all load), no browser-voice listening')
        sid = r['lsec']; i, pics = pg.evaluate(f"(() => {{ const L = Core.sec('{sid}').req, i = L.findIndex(q => q.listen); return [i, !!(L[i].listen.pics || []).length]; }})()")
        pg.evaluate(f"location.hash = 'ex-{sid.replace('.', '-')}'"); pg.wait_for_timeout(1500); pg.click('#lv-req'); pg.wait_for_timeout(300); pg.locator('.fqs .fq').nth(i).click(); pg.wait_for_timeout(500)
        ok(pg.query_selector('.qcard .audiobar .listen') is not None and (not pics or pg.query_selector('.qcard .lpics .lpic') is not None), f'U{u}: lesson {sid} listening question shows its recording{" and pictures" if pics else ""}')
        pg.goto(BASE + f'?u={u}#home'); pg.wait_for_timeout(2000)
    ok(not errs, f'no page errors {errs[:1]}')
    b.close()
fails = [l for l in LOG if l.startswith('FAIL')]
print(f'{len(LOG) - len(fails)}/{len(LOG)} passed')
raise SystemExit(any(l.startswith('FAIL') for l in LOG))
