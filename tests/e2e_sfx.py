"""CamDay sound library: the files, the player's rules and the real flows (preview build, range server on :8765).
Headless Chrome cannot be listened to, so each check reads Sfx.log: what was asked for and what became of it (played/off/dropped/busy/repeat)."""
import os, json
from playwright.sync_api import sync_playwright
from _nostory import testkeys
BASE = os.environ.get('BASE', 'http://localhost:8765/'); LOG = []
def ok(c, m): LOG.append(('PASS' if c else 'FAIL') + '  ' + m); print(LOG[-1], flush=True)
SFX = os.path.join(os.path.dirname(__file__), '..', 'web', 'media', 'sfx')
INIT = """window.__media = []; const _p = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { window.__media.push({ src: String(this.currentSrc || this.src || '').split('/').pop(), at: Date.now() }); return _p.apply(this, arguments); };
window.SpeechRecognition = class { start() { setTimeout(() => { if (window.__heard) this.onresult && this.onresult({ results: [[{ transcript: window.__heard }]] }); this.onend && this.onend(); }, 250); } stop() {} abort() {} };"""
LOGJS = "Sfx.log.map(x => x.k + ':' + x.out)"

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
    pg = testkeys(b.new_page(viewport={'width': 1024, 'height': 760}), 'stage8-unit01'); errs = []
    pg.add_init_script(INIT); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '?reset=1#home'); pg.wait_for_timeout(800)

    # 1. the files: every sound in the list exists, is small, and decodes
    idx = json.load(open(os.path.join(SFX, 'index.json')))
    names = pg.evaluate("Sfx.LIST.map(x => x.k)")
    ok(set(names) == set(idx) and all(idx[k]['kb'] < 30 for k in idx), f'S1 {len(names)} sounds, each one file under 30 KB ({round(sum(v["kb"] for v in idx.values()))} KB in all)')
    dec = pg.evaluate("(async () => { const a = new AudioContext(); let n = 0; for (const x of Sfx.LIST) { const r = await fetch('media/sfx/' + x.k + '.mp3'); await a.decodeAudioData(await r.arrayBuffer()); n++; } return n; })()")
    ok(dec == len(names), 'S2 Every file loads and decodes in the browser')

    # 2. the player's rules
    r = pg.evaluate("""(async () => { const out = {};
      out.played = await Sfx.play('dung', { level: 5 });
      out.nho = Sfx.pick('dung', 2); out.lon = Sfx.pick('sai', 8); out.mid = Sfx.pick('sua-dung', 5); out.none = Sfx.pick('buoc-giai', 2);
      Sfx.set(false); out.off = await Sfx.play('dung'); Sfx.set(true);
      const pending = Sfx.play('sai', { level: 5 }); Sfx.cancel(); out.dropped = await pending;   // a question change before it could play
      await Sfx.play('xong-hanh-trinh'); out.busy = await Sfx.play('dung');                         // a big moment is not cut by a small one
      Sfx.stop(); await new Promise(r => setTimeout(r, 50));
      out.once1 = await Sfx.once('da-nop', 'test-key'); out.once2 = await Sfx.once('da-nop', 'test-key');
      return out; })()""")
    ok(r['played'] == 'played', 'S3 A sound plays')
    ok((r['nho'], r['lon'], r['mid'], r['none']) == ('dung-nho', 'sai-lon', 'sua-dung', 'buoc-giai'), f'S4 Stages 1–3 get the warm set, 7–9 the quiet set ({r["nho"]}, {r["lon"]})')
    ok(r['off'] == 'off', 'S5 Switched off: nothing plays')
    ok(r['dropped'] == 'dropped', 'S6 A sound still waiting when the question changes is dropped (never late on the next one)')
    ok(r['busy'] == 'busy', 'S7 The journey cheer is not cut by a right-answer sound')
    ok(r['once1'] == 'played' and r['once2'] == 'repeat', 'S8 "Once" sounds play once per key')
    pg.reload(); pg.wait_for_timeout(800)
    ok(pg.evaluate("Sfx.once('da-nop', 'test-key')") == 'repeat', 'S9 …also after reloading the page')
    # learning audio first: while a lesson sound plays, an effect waits for it to end
    w = pg.evaluate("""(async () => { const ctx = new AudioContext(), n = 22050, buf = new ArrayBuffer(44 + n * 2), v = new DataView(buf);
        const s = (o, t) => [...t].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0))); s(0, 'RIFF'); v.setUint32(4, 36 + n * 2, true); s(8, 'WAVEfmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, 22050, true); v.setUint32(28, 44100, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); s(36, 'data'); v.setUint32(40, n * 2, true);
        for (let i = 0; i < n; i++) v.setInt16(44 + i * 2, Math.sin(i / 8) * 8000, true);
        const a = new Audio(URL.createObjectURL(new Blob([buf], { type: 'audio/wav' }))); await a.play(); const t0 = Date.now();
        await new Promise(r => setTimeout(r, 100)); const busy = Sfx.busy(); const out = await Sfx.play('dung'); return { busy, out, waited: Date.now() - t0, ended: a.ended }; })()""")
    ok(w['busy'] and w['out'] == 'played' and w['ended'] and w['waited'] >= 900, f'S10 An effect waits until the learning audio has ended ({w["waited"]} ms)')

    # 3. Flow 1 – ESL Stage 2: hear a word, tap a wrong picture, soft knock, the word again, tap the right one, the "put it right" sound
    pg.evaluate("""(async()=>{ await Backend.signUp({email:'sfx@example.com',password:'password123',name:'Kit Kid',birthYear:2019,grade:'Year 2',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(22); })()""")
    pg.wait_for_timeout(3000)
    pg.evaluate("(async()=>{ await Core.loadUnit && Core.loadUnit(3); location.hash='ex-3-5'; })()"); pg.wait_for_timeout(3000)
    req = pg.evaluate("Core.sec('3.5').req.map(q => ({part: q.tap.part, ok: (q.options||[]).findIndex(o => o.ok), n: (q.options||[]).length}))")
    first = next(i for i, x in enumerate(req) if x['part'] == 'listen')
    pg.click('.tp-play'); pg.wait_for_timeout(500)
    for i in range(first):   # get to the first listening question
        pg.evaluate(f"document.querySelectorAll('.tp-nav .qn')[{first}] && document.querySelectorAll('.tp-nav .qn')[{first}].click()"); break
    pg.wait_for_timeout(2500)
    q = req[first]; wrong = (q['ok'] + 1) % q['n']
    pg.evaluate("Sfx.log.length = 0; window.__media.length = 0")
    pg.click(f'.opt[data-i="{wrong}"]'); pg.wait_for_timeout(3500)
    mid = pg.evaluate("window.__media.length")
    pg.click(f'.opt[data-i="{q["ok"]}"]'); pg.wait_for_timeout(2500)
    seq = [x for x in pg.evaluate(LOGJS) if x.split(':')[1] == 'played']
    ok(seq[:2] == ['sai-nho:played', 'sua-dung-nho:played'] and mid >= 1, f'S11 Stage 2 ESL: wrong picture → soft knock, the word plays again, right picture → the "put it right" sound ({seq}, word replays: {mid})')
    tl = pg.evaluate("Sfx.log.filter(x => x.out === 'played').map(x => ({ k: x.k, at: x.at, end: x.at + (x.dur || 0) * 1000 }))")
    media = pg.evaluate("window.__media")
    clash = [m for m in media for s in tl if s['at'] - 50 < m['at'] < s['end'] - 50]
    ok(not clash, f'S12 No English word starts while an effect is still sounding ({len(media)} word plays checked)')

    # 4. Flow 2 – Maths: a right working step gives a tick (only when leaving the line), never in tests
    pg.goto(BASE + '#home'); pg.wait_for_timeout(2500)   # leave the room (an unfinished room keeps the learner in it)
    pg.evaluate("(async()=>{ await Core.switchStage(16); })()"); pg.wait_for_timeout(2500)
    s = pg.evaluate("""(async () => { Sfx.log.length = 0; const q = { id: 'sfx-steps', type: 'steps', prompt: 'A bag has 48 sweets. 13 are eaten and 9 more are given away. How many are left?', answer: 26, methods: [[35, 26]], model: ['48 − 13 = 35', '35 − 9 = 26'] };
      const host = document.createElement('div'); host.id = 'sfxQ'; host.style.cssText = 'position:fixed;top:0;left:0;right:0;z-index:99999;background:#fff;padding:20px'; document.body.append(host); QE.practice(q, host, { rec: {}, seed: 's', save: () => {} });
      const box = host.querySelector('.stepl li input, .stepl li .mqf'); return !!box; })()""")
    inp = pg.query_selector('#sfxQ .stepl li input') or pg.query_selector('#sfxQ .stepl li .mqf')
    if inp:
        inp.scroll_into_view_if_needed(); inp.click(); pg.keyboard.type('48-13=35'); pg.wait_for_timeout(400); typing = pg.evaluate(LOGJS)
        pg.click('#sfxQ .stepfin'); pg.wait_for_timeout(600)
        after = pg.evaluate(LOGJS); tick = pg.evaluate("!!document.querySelector('#sfxQ .stepl li.stepok')"); pg.evaluate("document.querySelector('#sfxQ').remove()")
        ok(typing == [] and after == ['buoc-giai:played'] and tick, f'S13 Maths working: silent while typing, a tick sound and ✓ when the right step is left (typing {typing}, after {after}, tick {tick})')
    else:
        ok(False, 'S13 steps question has a plain input to type in (maths field shown instead)')
    t = pg.evaluate("""(() => { const q = { id: 'sfx-steps-t', type: 'steps', prompt: 'x', answer: 26, methods: [[35, 26]] }; const host = document.createElement('div'); document.body.append(host);
      QE.renderBody(q, host, { seed: 't', resp: { w: ['48 - 13 = 35'], v: '' } }); return !!host.querySelector('.stepok'); })()""")
    ok(not t, 'S14 The same question in a test shows no right-step tick')
    # matching in practice: a click for each right pair, a longer sound for the last
    mt = pg.evaluate("""(async () => { Sfx.log.length = 0; const q = { id: 'sfx-m', type: 'match', prompt: 'Match', pairs: [{ l: 'cat', r: 'kitten' }, { l: 'dog', r: 'puppy' }] };
      const host = document.createElement('div'); document.querySelector('#main').prepend(host); QE.practice(q, host, { rec: {}, seed: 's', save: () => {} });
      const sel = host.querySelectorAll('.match select'); const set = (s, v) => { s.value = v; s.dispatchEvent(new Event('change')); };
      set(sel[0], 'puppy'); await new Promise(r => setTimeout(r, 300)); set(sel[0], 'kitten'); await new Promise(r => setTimeout(r, 400)); set(sel[1], 'puppy'); await new Promise(r => setTimeout(r, 400));
      return Sfx.log.map(x => x.k); })()""")
    ok(mt == ['ghep', 'ghep-xong'], f'S15 Matching: silent on a wrong pair, a click on a right pair, the "all matched" sound on the last ({mt})')
    # stars on the island map: one clip with a note per star; the journey cheer and the mixed finale
    pg.evaluate("(async()=>{ await Core.switchStage(22); await Core.switchUnit(1); location.hash='v-1-1'; })()"); pg.wait_for_timeout(2500); pg.evaluate("location.hash='home'"); pg.wait_for_timeout(1200)
    pg.evaluate("Sfx.log.length = 0")
    pg.evaluate("""(()=>{ const st=Core.cur(); localStorage.setItem('camday.isleStory.22.'+st.id,'1'); const hk='camday.isleHop.22.'+st.id, H=JSON.parse(localStorage.getItem(hk)); H.l['1.2']=0; localStorage.setItem(hk, JSON.stringify(H)); const s=Core.sec('1.2'); Core.vstate(st,'1.2').completed=true; s.stops=[]; s.req.forEach(q=>{ st.items[q.id]={done:true,ok:true,tries:1,score:1}; }); Core.persist(); location.hash='u-1'; })()""")
    pg.wait_for_timeout(5500)
    stars = [x for x in pg.evaluate(LOGJS) if x.startswith('sao-')]
    dbg = pg.evaluate("[location.hash, !!document.querySelector('#isle-1-2 .starpop'), !!document.querySelector('.storyov'), Sfx.log.map(x=>x.k+':'+x.out)]")
    ok(len(stars) == 1 and stars[0].endswith(':played'), f'S16 New stars on the map: one star clip, in step with the stars ({stars} {dbg})')

    # the end of the whole journey (every Unit Test passed): the cheer, then the guide speaks; with new stars on the same visit, the mixed clip
    def finale(new_star):
        pg.goto(BASE + '#home'); pg.reload(); pg.wait_for_timeout(2500)
        pg.evaluate(f"""(async()=>{{ await Core.switchStage(22); await Core.switchUnit(1); const st=Core.cur(); st.results = st.results || {{}};
          if ({'true' if new_star else 'false'}) {{ const s=Core.sec('1.2'); Core.vstate(st,'1.2').completed=true; s.stops=[]; s.req.forEach(q=>{{ st.items[q.id]={{done:true,ok:true,tries:1,score:1}}; }}); Core.persist(); }}
          Core.C.course.units.forEach(u => {{ st.results['stage22-unit' + String(u.n).padStart(2, '0')] = {{ pct: 90, at: new Date().toISOString() }}; }});
          localStorage.removeItem('camday.isleWin.22.'+st.id); localStorage.setItem('camday.isleStory.22.'+st.id,'1');
          const hk='camday.isleHop.22.'+st.id, H=JSON.parse(localStorage.getItem(hk) || 'null'); if (H) {{ H.t = H.t || {{}}; Core.C.course.units.forEach(u => H.t[u.n] = 1); if ({'true' if new_star else 'false'}) H.l['1.2'] = 0; window.__H = JSON.stringify(H.l); localStorage.setItem(hk, JSON.stringify(H)); }}
          Sfx.log.length = 0; window.__media.length = 0; location.hash='stage-22'; }})()""")
        pg.wait_for_timeout(6000)
        return pg.evaluate("Sfx.log.filter(x => /hanh-trinh|^sao-|^xong-dao/.test(x.k)).map(x => x.k + ':' + x.out)"), pg.evaluate("window.__media.map(m => m.at)"), pg.evaluate("Sfx.log.filter(x => /hanh-trinh/.test(x.k)).map(x => x.at + (x.dur||0)*1000)")
    j, med, end = finale(False)
    ok(j == ['xong-hanh-trinh:played'] and (not med or not end or min(med) >= end[0] - 80), f'S23 Journey finished: applause and music once, then the guide speaks ({j})')
    j2, _, _ = finale(True)
    ok(j2 == ['sao-hanh-trinh:played'], f'S24 New stars on the visit that finishes the journey: one mixed clip, no stacked sounds ({j2})')

    pg.goto(BASE + '#home'); pg.reload(); pg.wait_for_timeout(2000)
    # 5. Flow 3 – Science Stage 8 Unit Test: silent while answering, one "saved" sound, no repeat on reload
    pg.evaluate("(async()=>{ await Core.switchStage(8); await Core.enrol(8); await Core.switchUnit(1); location.hash='profile'; })()"); pg.wait_for_timeout(2500)
    pg.click('#simAll'); pg.wait_for_timeout(900); pg.evaluate("location.hash='test'"); pg.wait_for_timeout(2000)
    pg.evaluate("Sfx.log.length = 0"); pg.click('#startTest'); pg.wait_for_timeout(800)
    for k in range(3):
        o = pg.query_selector_all('.qcard .opt')
        if len(o) > 1: o[k % len(o)].click(); pg.wait_for_timeout(150)
    quiet = pg.evaluate(LOGJS)
    pg.click('#submitTest'); pg.wait_for_timeout(300); pg.click('.modal .btn.primary'); pg.wait_for_function("location.hash==='#result'", timeout=15000); pg.wait_for_timeout(1500)
    got = pg.evaluate(LOGJS)
    ok(quiet == [] and [x for x in got if x.startswith('da-nop')] == ['da-nop:played'], f'S17 Stage 8 Unit Test: silent while answering, exactly one "saved" sound ({got})')
    pg.reload(); pg.wait_for_timeout(2500)
    ok(not [x for x in pg.evaluate(LOGJS) if x.startswith('da-nop:played')], 'S18 Reloading the result page does not play it again')

    # 6. the switch in Settings, and the admin library
    pg.evaluate("location.hash='settings'"); pg.wait_for_selector('#setSfx', timeout=8000); pg.click('#setSfx'); pg.wait_for_timeout(200)
    ok(pg.evaluate("Sfx.enabled()") is False, 'S19 Settings: the Sound effects switch turns effects off')
    pg.reload(); pg.wait_for_timeout(2000)
    ok(pg.evaluate("Sfx.enabled()") is False, 'S20 …and is remembered')
    pg.evaluate("Sfx.set(true)")
    pg.evaluate("location.hash='admin'"); pg.wait_for_timeout(1200)
    if pg.query_selector('#becomeAdmin'): pg.click('#becomeAdmin'); pg.wait_for_timeout(1200)
    pg.click('#adTab-sounds'); pg.wait_for_timeout(1200)
    rows = len(pg.query_selector_all('#adBody tr')) - 1
    pg.click('#adBody button.chip:has-text("Stars")'); pg.wait_for_timeout(800)
    srows = len(pg.query_selector_all('#adBody tr')) - 1
    pg.evaluate("Sfx.set(false)"); pg.click('#adBody [data-snd="sao-3"]'); pg.wait_for_timeout(800)
    ok(rows == len(names) and srows == 3 and pg.evaluate("Sfx.log[Sfx.log.length-1].out") == 'played', f'S21 Admin › Sounds lists every sound, filters by group and plays even when effects are off ({rows}, stars {srows})')
    pg.evaluate("Sfx.set(true)")
    # 7. phone, slow network: sound files arrive late; moving on drops the late sound; the room's own switch works mid-lesson
    ph = b.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True, device_scale_factor=2).new_page(); ph.add_init_script(INIT); ph.on('pageerror', lambda e: errs.append(str(e)))
    ph.add_init_script("const _f = window.fetch; window.fetch = (u, o) => String(u).includes('media/sfx/') ? new Promise(r => setTimeout(r, 6000)).then(() => _f(u, o)) : _f(u, o);")   # every sound file takes 6 s
    ph.goto(BASE + '?reset=1#home'); ph.wait_for_timeout(800)
    ph.evaluate("""(async()=>{ await Backend.signUp({email:'ph@example.com',password:'password123',name:'Kit Kid',birthYear:2019,grade:'Year 2',country:'VN',schoolOther:'Camday',tester:true}); await Core.boot(Core.C); await Core.switchStage(22); location.hash='ex-3-5'; })()""")
    ph.wait_for_timeout(2500); ph.tap('.tp-play'); ph.wait_for_timeout(400)
    ph.evaluate(f"document.querySelectorAll('.tp-nav .qn')[{first}].click()"); ph.wait_for_timeout(600)
    ph.evaluate("Sfx.log.length = 0")
    ph.tap(f'.opt[data-i="{wrong}"]'); ph.wait_for_timeout(300); ph.evaluate(f"document.querySelectorAll('.tp-nav .qn')[{first + 1}].click()")
    usable = ph.evaluate("!!document.querySelector('.tp-room .opts, .tp-room .tp-q')"); ph.wait_for_timeout(7000)
    late = ph.evaluate(LOGJS)
    ok(usable and late and all(x.endswith(':dropped') for x in late), f'S25 Phone, slow network: the room goes on at once; the late sound of the last question is dropped ({late})')
    sel = '.tp-sfx' if ph.query_selector('.tp-sfx') else '.tp-music'
    if ph.evaluate("Sfx.enabled()") is False or (sel == '.tp-music' and ph.evaluate("document.querySelector('.tp-music').getAttribute('aria-pressed')") == 'false'): ph.tap(sel); ph.wait_for_timeout(200)   # start from on
    ph.tap(sel); ph.wait_for_timeout(200); off = ph.evaluate("Sfx.enabled()")
    fits = ph.evaluate("[...document.querySelectorAll('.tp-tools > *')].every(x => { const r = x.getBoundingClientRect(); return r.right <= innerWidth + 1; })")
    ok(off is False and ph.evaluate(f"document.querySelector('{sel}').getAttribute('aria-pressed')") == 'false' and fits, f'S26 The room\'s own switch turns effects off mid-lesson, and the top row fits a phone ({fits})')
    ph.close()
    ok(not errs, 'S22 No page errors ' + ' | '.join(errs[:3]))
    b.close()
print(f"{sum(l.startswith('PASS') for l in LOG)}/{len(LOG)} passed")
raise SystemExit(any(l.startswith('FAIL') for l in LOG))
