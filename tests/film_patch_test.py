"""python3 tests/film_patch_test.py   tools/film_patch.py, without a browser: nothing of the film's flying hand stays beside the new one; the tip of the progress bar does not change the subtitle line; while a pause card moves the whole picture has one source"""
import json, os, sys, tempfile, types
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools')); import film_patch as P


def pic(*boxes):
    """paper (yuv420p) with yellow boxes x0, y0, x1, y1"""
    y, u = np.full((P.H, P.W), 250, np.uint8), np.full((P.H // 2, P.W // 2), 128, np.uint8); v = u.copy()
    for a, b, c, d in boxes: y[b:d, a:c] = 180; u[b // 2:d // 2, a // 2:c // 2] = 30
    return np.concatenate([x.ravel() for x in (y, u, v)])


old, new, film = pic((900, 500, 980, 590)), pic((920, 520, 1000, 610), (1200, 300, 1300, 400)), pic((1040, 500, 1120, 590))   # the film's hand is further on its way than that of the old page
P.frames, P.yuv = lambda *a: iter([film.copy()]), lambda *a: iter([new])
made = np.frombuffer(next(P.mixed('', 25, 0, 1, {0: (P.differ(old, new), b'')}, True)), np.uint8); assert (made == new).all(), 'a piece of the old hand is left'
assert P.differ(pic(), pic((640, 1056, 660, 1080))) is None, 'the tip of the progress bar counts'
assert P.differ(pic(), pic((640, 960, 660, 980)))[110:131].any(), 'the subtitle line does not count'


def shots(html, fps, numbers): return [html[-6:-5].encode()] * len(numbers)


def run(cmd, **k):   # git: the lesson; film_scene: scenes that change from 10 to 12 s, a pause card that opens at 10.3 s
    if cmd[0] == 'git': return types.SimpleNamespace(stdout=json.dumps({'sections': [{'id': '1.1', 'lv': {'captions': [[0, 'Hello.']], 'times': {}, 'dur': 20}}]}).encode())
    json.dump({'spans': [[10, 12]], 'moves': [[10.2, 11]]}, open(os.path.join(os.path.dirname(cmd[-1]), 'res.json'), 'w'))


P.shots, P.subprocess.run, P.old_code, P.pcm = shots, run, lambda c: '', lambda f: np.zeros(20 * P.RATE, np.float32); P.yuv = lambda j, d: iter([{b'O': pic(), b'N': pic((600, 300, 700, 400))}[x] for x in j]); P.frames = lambda *a: iter([pic()])
for stage in (6, 8):
    with tempfile.TemporaryDirectory() as d: got = P.swapped('', 'x', dict(film=('sc%d' % stage, stage, 1, '1.1'), code='', mute=[]), 25, 500, d)
    card, rest = got[265][0], got[290][0]; assert card[11:97].all() and card[97:110, :185].all() and card[97:110, 185:].all() == (stage == 8) and not card[:11].any(), 'a picture with a moving card has two sources'; assert 0 < rest.sum() < 400, 'more than the change is new although nothing moves'
print('film_patch: ok')
