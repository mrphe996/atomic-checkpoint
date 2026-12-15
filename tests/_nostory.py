"""Shared test helpers for a local server.
nostory: the island map opens its story on the first visit to each world; tests that are not about the story mark it
seen so the overlay does not cover the page.
fakevideo: lesson videos live in the media bucket, not in git; when a lesson video file is missing on this machine the
browser gets a silent 20-minute stand-in, so the player, pause questions and completion can still be tested."""
import os, subprocess
WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web')
JS = "(()=>{ const g = Storage.prototype.getItem; Storage.prototype.getItem = function (k) { return String(k).startsWith('camday.isleStory.') ? '1' : g.call(this, k); }; })()"
FAKE = '/tmp/camday-fake-lesson.mp4'
def nostory(pg): pg.add_init_script(JS); return pg
def _fake():
    if not os.path.exists(FAKE):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=white:s=64x36:r=2:d=1200', '-f', 'lavfi', '-i', 'anullsrc=r=8000:cl=mono',
                        '-t', '1200', '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '8k', '-movflags', '+faststart', FAKE + '.tmp.mp4'], check=True)
        os.replace(FAKE + '.tmp.mp4', FAKE)
    return FAKE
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
