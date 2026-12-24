"""Repair a few seconds inside a published film: new burned subtitle and small picture repairs in a window, every other picture stays the original one.
  python3 tools/film_patch.py <film.mp4> <patch> <out.mp4>    silent draft: 10 s of the film, the window, 10 s of the film
Nothing is recorded or published here. Order of 24 Dec 2026, item 6 (S04, S05, S17a-c)."""
import os, subprocess, sys
import numpy as np

W, H, FPS, PAD = 1920, 1080, 25, 10
HERE = os.path.dirname(os.path.abspath(__file__))
# win: seconds that change · caps: [start, words] · guide: the talking animal stands beside the subtitle · tag: label beside the scene title [left in px of 1280, words]
# still: in this box (x0, y0, x1, y1) show the clean picture of second `at`; `late` = (box, second): that part comes in later
PATCHES = {
    "S04": dict(win=(107.72, 110.60), guide=True, caps=[[107.72, "Never touch a hot bulb."]],
                still=dict(box=(980, 270, 1350, 540), at=113.2, late=((1190, 290, 1350, 480), 109.0))),   # the pointing hand leaves the bulb, the flame comes with "hot"
    "S05": dict(win=(58.29, 59.76), guide=True, caps=[[58.29, "Look at the diagram."]]),
    # words of the order; each sentence is placed so that its word meets the drawing already in the film: pop 146.8, milky 155.7, relights 167.0
    "S17": dict(win=(138.67, 168.41), guide=False, tag=(500, "Watch only"),
                caps=[[138.67, "Watch only. These tests are for trained teachers."], [146.0, "A squeaky pop indicates hydrogen."],
                      [148.92, "In the next animation, limewater turns milky."], [156.0, "That indicates carbon dioxide."],
                      [160.09, "Watch the third animation."], [165.5, "The glowing splint relights."]]),
}


def overlay(html, css=""):
    """the piece of the film's own style as a full RGBA picture"""
    from playwright.sync_api import sync_playwright
    from PIL import Image
    import io
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5)
        f = os.path.join("/tmp", "film_patch.html")
        open(f, "w").write(f"<meta charset=utf-8><link rel=stylesheet href='file://{HERE}/maths_video/engine.css'><style>body,#stage{{background:transparent!important}}{css}</style><div id=stage>{html}</div>")
        pg.goto("file://" + f); pg.wait_for_timeout(300); a = np.asarray(Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA")); b.close()
    ys, xs = np.where(a[..., 3] > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return (x0, y0, x1, y1), a[y0:y1, x0:x1].astype(np.float32)


def bar(text, guide): return overlay(f"<div class=capbar style='opacity:1;{'' if guide else 'right:24px'}'>{text}</div>")


def put(frame, box, rgba, k):
    x0, y0, x1, y1 = box; a = rgba[..., 3:] / 255 * k; r = frame[y0:y1, x0:x1]; r[:] = np.rint(r * (1 - a) + rgba[..., :3] * a).astype(np.uint8)


def frames(film, t0, n):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, t0 - .01):.3f}", "-i", film, "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    for _ in range(n):
        b = p.stdout.read(W * H * 3)
        assert len(b) == W * H * 3, "the film ends before the passage"
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
    p.wait()


def draft(film, name, out):
    c = PATCHES[name]; w0, w1 = c["win"]; i0, i1 = round(w0 * FPS), round(w1 * FPS); a = max(0, i0 - PAD * FPS); n = i1 + PAD * FPS - a
    bars = [(t, *bar(text, c["guide"])) for t, text in c["caps"]]; tag = c.get("tag"); st = c.get("still")
    mark = overlay("<div style='position:absolute;left:0;right:0;top:15px;text-align:center;font:700 17px Inter,Arial;color:#C2261B'>DRAFT: these seconds are new, voice not recorded yet</div>")
    if tag: tag = overlay(f"<div class=shead style='left:{tag[0]}px;height:44px'><span class=chip style='background:#FDE2E2'>{tag[1]}</span></div>")
    if st:
        clean = next(frames(film, st["at"], 1)); x0, y0, x1, y1 = st["box"]; paper = clean[y0 + 2, x0 + 2].copy(); full = clean[y0:y1, x0:x1].copy(); early = full.copy()
        (u0, v0, u1, v1), late = st["late"]; early[v0 - y0:v1 - y0, u0 - x0:u1 - x0] = paper
    ramp = lambda t, s, d: float(np.clip((t - s) / d, 0, 1))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-ss", f"{a / FPS:.3f}", "-t", f"{n / FPS:.3f}", "-i", film,
                            "-map", "0:v", "-map", "1:a", "-af", f"volume=0:enable='between(t,{(i0 - a) / FPS + .07:.3f},{(i1 - a) / FPS:.3f})'",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for k, f in enumerate(frames(film, a / FPS, n)):
        t = (a + k) / FPS
        if i0 <= a + k < i1:
            left, right = 36, 1470 if c["guide"] else 1884
            f[885:1041, left:right] = f[880, left + 20]   # the paper behind the old subtitle (one or two lines: 1041 - 147 px)
            for j, (s, box, img) in enumerate(bars):
                e = bars[j + 1][0] if j + 1 < len(bars) else w1
                if s <= t < e: put(f, box, img, min(ramp(t, s - .04, .15), 1 - ramp(t, e - .05, .1)))
            if st:
                mix = full if t >= late + .25 else np.rint(early + (full.astype(np.float32) - early) * ramp(t, late, .25)).astype(np.uint8)
                g = min(ramp(t, w0 - .04, .2), 1 - ramp(t, w1 - .16, .16)); r = f[y0:y1, x0:x1]; r[:] = np.rint(r * (1 - g) + mix * g).astype(np.uint8)
            if tag: put(f, *tag, min(ramp(t, w0, .3), 1 - ramp(t, w1 - .3, .3)))
            put(f, *mark, 1)
        enc.stdin.write(f.tobytes())
    enc.stdin.close(); assert enc.wait() == 0
    print(f"{name}: {i1 - i0} pictures = {(i1 - i0) / FPS:.2f} s changed, draft {n / FPS:.1f} s → {out}")


if __name__ == "__main__": draft(sys.argv[1], sys.argv[2], sys.argv[3])
