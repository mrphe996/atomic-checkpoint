"""Shared test helpers for a local server.
nostory: the island map opens its story on the first visit to each world; tests that are not about the story mark it
seen so the overlay does not cover the page.
fakevideo: lesson videos live in the media bucket, not in git; when a lesson video file is missing on this machine the
browser gets a silent 20-minute stand-in, so the player, pause questions and completion can still be tested.
at: a set of questions, a marked paper, and on a phone every paper show one question at a time; turns to the one that holds this element.
config: the page (or context) gets the config.js that tools/write-config.mjs writes with these settings; web/config.js is not touched.
testkeys: the answers of a Unit Test are private; when they are not on this machine the preview gets made-up ones (tests/_standin_keys.mjs)."""
import os, subprocess, tempfile
WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web')
JS = "(()=>{ const g = Storage.prototype.getItem; Storage.prototype.getItem = function (k) { return String(k).startsWith('camday.isleStory.') ? '1' : g.call(this, k); }; })()"
FAKE = '/tmp/camday-fake-lesson.mp4'
def nostory(pg): pg.add_init_script(JS); return pg
def at(pg, sel):
    what = (pg.locator(sel) if isinstance(sel, str) else sel).first
    for k in range(pg.locator('nav.fqs .fq').count()):
        if what.is_visible(): break
        pg.locator('nav.fqs .fq').nth(k).click()
    return what
def config(pg, **env):
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, 'config.js'); subprocess.run(['node', os.path.join(WEB, '..', 'tools', 'write-config.mjs')], env={**os.environ, 'CONFIG_OUT': out, **env}, check=True, capture_output=True); body = open(out, encoding='utf-8').read()
    pg.route('**/config.js', lambda r: r.fulfill(content_type='text/javascript; charset=utf-8', body=body)); return pg
def _fake():
    if not os.path.exists(FAKE):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=white:s=64x36:r=2:d=1200', '-f', 'lavfi', '-i', 'anullsrc=r=8000:cl=mono',
                        '-t', '1200', '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '8k', '-movflags', '+faststart', FAKE + '.tmp.mp4'], check=True)
        os.replace(FAKE + '.tmp.mp4', FAKE)
    return FAKE
def testkeys(pg, unit):
    if os.path.exists(os.path.join(WEB, 'content', 'demo', unit + '.tests.json')): return pg
    keys = subprocess.run(['node', '-e', "import('./_standin_keys.mjs').then(m => process.stdout.write(JSON.stringify(m.standIn(process.argv[1]))))", unit], cwd=os.path.dirname(os.path.abspath(__file__)), check=True, capture_output=True, text=True).stdout
    pg.route(f'**/content/demo/{unit}.tests.json', lambda r: r.fulfill(content_type='application/json', body=keys)); return pg
def fakevideo(pg):
    body = open(_fake(), 'rb').read()
    def h(route):
        path = route.request.url.split('://', 1)[-1].split('/', 1)[-1].split('?')[0]
        if os.path.exists(os.path.join(WEB, path)): return route.continue_()
        rg = route.request.headers.get('range', '')   # answer byte ranges so the player can seek
        if rg.startswith('bytes='):
            a, _, e = rg[6:].partition('-'); a = int(a or 0); e = min(int(e) if e else len(body) - 1, len(body) - 1)
            return route.fulfill(status=206, body=body[a:e + 1], headers={'Content-Type': 'video/mp4', 'Accept-Ranges': 'bytes', 'Content-Range': f'bytes {a}-{e}/{len(body)}'})
        route.fulfill(status=200, body=body, headers={'Content-Type': 'video/mp4', 'Accept-Ranges': 'bytes'})
    pg.route('**/media/mv/**/*.mp4*', h); return pg
