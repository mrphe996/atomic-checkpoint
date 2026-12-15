"""Phone and iPad layout sweep (preview build, server on :8765): every main page of a guest and of a learner on
Science 7, Primary Science 4 (island map), ESL 2 (tap room) and Maths 7, at phone and iPad sizes.
Per page it reports: page wider than the screen, controls off the screen, cut-off button text, controls on top of
each other, tap targets under 32 px, text under 11 px, and controls hidden under a fixed bar.
Writes /tmp/sweep/report.json and a screenshot per page. Usage: python3 tests/ui_sweep.py [phone|ipad ...]"""
import os, sys, json
from playwright.sync_api import sync_playwright
from _nostory import nostory, fakevideo
BASE = os.environ.get('BASE', 'http://localhost:8765/'); OUT = '/tmp/sweep'; os.makedirs(OUT, exist_ok=True)
SIZES = {'se': (375, 667, True), 'phone': (390, 844, True), 'ipad': (820, 1180, True), 'ipadmini': (768, 1024, True), 'ipadland': (1180, 820, True)}
CHECK = r"""
(() => {
  const vw = document.documentElement.clientWidth, vh = innerHeight, bad = [];
  if (document.documentElement.scrollWidth > vw + 1) bad.push('wide: page is ' + document.documentElement.scrollWidth + 'px wide');
  const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 1 && r.height > 1 && s.visibility !== 'hidden' && +s.opacity > 0.2 && !e.closest('[hidden],[aria-hidden="true"]'); };
  const name = e => (e.id ? '#' + e.id : e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/).slice(0, 2).join('.') : '')) + ' «' + (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 26) + '»';
  const scroller = e => { for (let n = e.parentElement; n && n !== document.body; n = n.parentElement) if (/(auto|scroll)/.test(getComputedStyle(n).overflowX)) return true; return false; };
  // video markers get a finger-sized hit area from ::after, which the box check cannot see
  const skip = e => e.closest('.track .mk,.confetti,.toast,.xptoast,.lvtoast,.fig,.player video,.a4,.sr-only,.visually-hidden,svg');
  const ctl = [...document.querySelectorAll('a.btn,button,.btn,input:not([type=hidden]),select,textarea,header a,nav a,.chip,.opt')].filter(e => vis(e) && !skip(e));
  const fixedOf = e => { for (let n = e; n && n !== document.body; n = n.parentElement) if (/fixed|sticky/.test(getComputedStyle(n).position)) return n; return null; };
  for (const e of ctl) {
    const r = e.getBoundingClientRect();
    if (r.right > vw + 1 && !scroller(e)) bad.push('off: ' + name(e) + ' runs off the screen');
    if (r.left < -1 && !scroller(e)) bad.push('off: ' + name(e) + ' starts left of the screen');
    if (/^(A|BUTTON)$/.test(e.tagName) && (e.innerText || '').trim() && e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflowX !== 'visible') bad.push('cut: ' + name(e) + ' text is cut off');
    const inlineLink = e.tagName === 'A' && !e.classList.contains('btn') && getComputedStyle(e).display === 'inline';
    if (!inlineLink && (r.height < 32 || r.width < 32) && !/^(INPUT)$/.test(e.tagName) || (e.tagName === 'INPUT' && /checkbox|radio/.test(e.type) && Math.max(r.height, r.width) < 18))
      bad.push('small: ' + name(e) + ` is ${Math.round(r.width)}x${Math.round(r.height)}`);
    // covered by a fixed bar (only controls fully inside the window, not themselves inside that bar)
    if (r.top >= 0 && r.bottom <= vh && r.left >= 0 && r.right <= vw) {
      const top = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
      if (top && !e.contains(top) && !top.contains(e)) { const f = fixedOf(top); if (f && !f.contains(e)) bad.push('covered: ' + name(e) + ' is under ' + name(f)); }
    }
  }
  const solid = ctl.filter(e => /^(A|BUTTON|INPUT|SELECT)$/.test(e.tagName) && !fixedOf(e) && getComputedStyle(e).display !== 'inline').map(e => [e, e.getBoundingClientRect()]);
  for (let i = 0; i < solid.length; i++) for (let j = i + 1; j < solid.length; j++) {
    const [a, ra] = solid[i], [b, rb] = solid[j]; if (a.contains(b) || b.contains(a)) continue;
    const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left), oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
    if (ox > 4 && oy > 4) bad.push('overlap: ' + name(a) + ' overlaps ' + name(b));
  }
  // tiny text (visible text nodes only)
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n, tiny = 0, ex = '';
  while ((n = w.nextNode())) { const t = n.nodeValue.trim(); if (t.length < 2) continue; const p = n.parentElement; if (!p || !vis(p) || p.closest('svg,.fig,.a4,.qfig')) continue; const fs = parseFloat(getComputedStyle(p).fontSize); if (fs < 11) { tiny++; if (!ex) ex = `${fs}px «${t.slice(0, 24)}» in ${name(p)}`; } }
  if (tiny) bad.push(`tiny: ${tiny} text(s) under 11px, e.g. ${ex}`);
  return [...new Set(bad)];
})()
"""
GUEST = ['home', 'signin', 'signup', 'plans', 'schools', 'help', 'courses', 'stage-7', 'u-3', 'v-3-1']
S7 = ['home', 'strengths', 'target', 'review', 'stage-7', 'u-1', 'v-1-1', 'ex-1-1', 'ws-1-1', 'tests', 'test', 'map', 'profile', 'bank', 'board', 'cert', 'settings', 'words', 'plans']
S4 = ['stage-4', 'u-5', 'isle-5-2', 'v-5-1', 'ex-5-1']
E2 = ['u-1', 'v-1-1', 'ex-1-1', 'sp-1-1', 'gm-1-1', 'gr-1-1']
M7 = ['u-1', 'v-1-1', 'ex-1-1']
def go(pg, r):
    pg.evaluate(f"location.hash='{r}'"); pg.wait_for_timeout(900)
    if pg.query_selector('#leaveAnyway'): pg.click('#leaveAnyway'); pg.wait_for_timeout(500); pg.evaluate(f"location.hash='{r}'"); pg.wait_for_timeout(900)
    if pg.evaluate("location.hash").startswith('#stage-') and not r.startswith('stage-'): pg.evaluate(f"location.hash='{r}'"); pg.wait_for_timeout(900)   # the journey map shows first
def done_all(pg):
    pg.evaluate("(()=>{const st=Core.cur(); Core.C.sections.forEach(s=>{const vs=Core.vstate(st,s.id); vs.completed=true; s.stops.forEach(x=>vs.stops[x.id]={done:true,ok:true,tries:1});}); Core.persist();})()")
report = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for size in (sys.argv[1:] or list(SIZES)):
        w, h, touch = SIZES[size]
        ctx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=w < 700, has_touch=touch, reduced_motion='reduce', device_scale_factor=1)
        pg = fakevideo(nostory(ctx.new_page())); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        def snap(tag, r):
            key = f'{size} {tag} #{r}'; report[key] = pg.evaluate(CHECK)
            pg.screenshot(path=f"{OUT}/{size}_{tag}_{r}.jpg", type='jpeg', quality=70, full_page=False)
            print(key, len(report[key]), flush=True)
        pg.goto(BASE + '?reset=1'); pg.wait_for_selector('#heroStart')
        for r in GUEST: go(pg, r); snap('guest', r)
        pg.evaluate("(async()=>{ await Backend.signUp({email:'sw@example.com',password:'password123',name:'Sam Sweep',birthYear:2013,grade:'Year 7',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(7); await Core.switchUnit(1); })()"); pg.wait_for_timeout(3000)
        for r in S7: go(pg, r); snap('s7', r)
        go(pg, 'home')
        if pg.query_selector('#friendOpen'): pg.click('#friendOpen'); pg.wait_for_timeout(600); snap('s7', 'home-friends')
        for g, routes, tag in ((4, S4, 's4'), (22, E2, 'e2'), (17, M7, 'm7')):
            pg.evaluate(f"(async()=>{{ await Core.switchStage({g}); await Core.switchUnit({5 if g == 4 else 1}); }})()"); pg.wait_for_timeout(2500); done_all(pg)
            for r in routes: go(pg, r); snap(tag, r)
        report[f'{size} page errors'] = errs[:5]
        ctx.close()
    b.close()
json.dump(report, open(f'{OUT}/report.json', 'w'), indent=1, ensure_ascii=False)
print('pages', len(report), 'with problems', sum(1 for v in report.values() if v))
