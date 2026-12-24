"""Repair a few seconds inside a published film: new burned subtitle and small picture repairs in a window, every other picture stays the original one.
  python3 tools/film_patch.py <film.mp4> <patch> <out.mp4>    silent draft: 10 s of the film, the window, 10 s of the film
Nothing is recorded or published here. Orders of 24 Dec 2026: S04, S05, S17a-c, and E00-E02, S35a-b, whose scenes are drawn again by the film engine; S6 = Science 6 lesson 2.2, S20 = S20 and S21."""
import os, subprocess, sys
import numpy as np

W, H, PAD = 1920, 1080, 10
HERE = os.path.dirname(os.path.abspath(__file__))


def crossing(m):   # ESL 1 lesson 8.2: the green man, the cars have stopped, a grown-up comes along; every line is said twice, as before
    big = lambda t: m.T(f"<b style='font-size:46px'>{t}</b>", x=80, y=220, w=790)
    a, b = "The green man is on. We check the cars have stopped. We cross with a grown-up.", "Well done! You checked with a grown-up."
    return [("story", "The traffic light game", 339.88, 357.42, [(340.13, 7.4, m.S(a, big(a.replace(". ", ".<br>")), m.PICT("safecross", 880, 110, 350, on="green man"))), (348.09, 9.0, m.S("Say it with me. " + a))]),
            ("story", "The traffic light game", 359.54, 369.55, [(359.79, 3.3, m.S(b, big(b.replace("! ", "!<br>")), m.PICT("safecross", 880, 110, 350))), (363.49, 5.4, m.S("Say it with me. " + b))])]


def blood(m):   # Science 8 lesson 2.3: red cells, the ABO and Rh groups, and the check that is always made
    return [("life", "Donating blood", 160.32, 191.0, [
        (160.57, 11.0, m.S(m.L3(27, 28), m.ART("bg", m.blood_groups(), 40, 150, 620), m.HIDE("bg", "arrows"), m.HIDE("bg", "tag"), m.NOTE("Groups <b>A, B, AB and O</b>, positive or negative.", m.R, 170, 540, on="groups"))),
        (171.98, 6.6, m.S("Doctors may use O negative red cells in emergencies. Compatibility checks still matter.", m.SHOW("bg", "arrows", on="O negative", dur=0.1), m.DRAW("bg", "arrows", 1.6, on="O negative"), m.SHOW("bg", "tag", on="emergencies"))),
        (180.97, 1.0, m.ASK("s8u02v3k7", "", "Which ABO/Rh type is called the universal red cell donor?")),
        (183.95, 5.6, m.S("AB positive patients can receive red cells from all eight common ABO and Rh types.", m.NOTE("<b>AB positive</b>: universal recipient of red cells.", m.R, 330, 540, color=m.RED, on="receive")))])]


def lamps(m):   # Science 7 lesson 11.3: the figures of the Read page, as examples; what is not visible light is not called heat; 92 is not shown before the question about it
    return [("idea", "Comparing lamps", 37.82, 62.44, [
        (38.07, 6.6, m.S("In this example, a tungsten bulb turns eight percent of its electrical energy into visible light.", m.ART("le", m.lamp_eff((8, 21, 31), ("visible light", "not visible light")), 40, 140, 640), *[m.HIDE("le", x) for x in ("l2", "l3", "v2", "v3")])),
        (45.33, 1.0, m.ASK("s7u11v3k2", "", "What percentage does not become visible light?")),
        (48.31, 5.0, m.S("The fluorescent lamp converts 21 percent and the white LED 31 percent.", m.SHOW("le", "l2", on="fluorescent"), m.SHOW("le", "v2", on="21"), m.SHOW("le", "l3", on="LED"), m.SHOW("le", "v3", on="31"))),
        (53.89, 4.6, m.S("The LED is the most efficient: it wastes the least electricity.", m.NOTE("LED: <b>most efficient</b>", 720, 200, 440, color=m.GREEN, on="efficient"))),
        (58.64, 1.0, m.ASK("s7u11v3k3", "", "Match each lamp to the percentage of its energy that becomes light."))])]


# scenes: (module, function, course key, number of the lesson): the window is drawn again by the film engine from the new words · mute: the seconds whose voice is new, if not the whole window (an old subtitle fades one picture longer than its voice)
# win: seconds that change · tail: the old subtitle stays on a little longer than its scene: up to here only the subtitle changes · caps: [start, words] · guide: the talking animal stands beside the subtitle · tag: label beside the scene title [left in px of 1280, words]
# still: in this box (x0, y0, x1, y1) show the clean picture of second `at`; `late` = (box, second): that part comes in later
PATCHES = {
    "S04": dict(win=(107.72, 110.64), mute=[(107.72, 110.60)], guide=True, caps=[[107.72, "Never touch a hot bulb."]],
                still=dict(box=(980, 270, 1350, 540), at=113.2, late=((1190, 290, 1350, 480), 109.0))),   # the pointing hand leaves the bulb, the flame comes with "hot"
    "S05": dict(win=(58.29, 59.80), mute=[(58.29, 59.76)], guide=True, caps=[[58.29, "Look at the diagram."]]),
    "S20": dict(win=(38.07, 62.32), tail=62.47, guide=None, scenes=("sc7_u11", lamps), mute=[(38.07, 46.81), (48.31, 53.89)],
                caps=[[38.07, "In this example, a tungsten bulb turns eight percent of its electrical energy into visible light."], [48.31, "The fluorescent lamp converts 21 percent and the white LED 31 percent."], [53.89, "The LED is the most efficient: it wastes the least electricity."]]),
    "S6": dict(win=(40.98, 44.20), mute=[(40.98, 44.18)], guide=True, caps=[[40.98, "One end of this metal rod is in a flame."]]),   # Science 6 lesson 2.2: the picture says so already
    # words of the order; each sentence is placed so that its word meets the drawing already in the film: pop 146.8, milky 155.7, relights 167.0
    "S17": dict(win=(138.67, 168.45), mute=[(138.67, 168.41)], guide=False, tag=(500, "Watch only"),
                caps=[[138.67, "Watch only. These tests are for trained teachers."], [146.0, "A squeaky pop indicates hydrogen."],
                      [148.92, "In the next animation, limewater turns milky."], [156.0, "That indicates carbon dioxide."],
                      [160.09, "Watch the third animation."], [165.5, "The glowing splint relights."]]),
    "E0": dict(win=(339.87, 371.6), tail=371.94, guide=21, scenes=("prim", crossing), mute=[(340.13, 348.09), (349.89, 359.79), (361.16, 363.49), (367.09, 371.91)],
               caps=[[340.13, "The green man is on."], [342.3, "We check the cars have stopped."], [345.2, "We cross with a grown-up."], [348.09, "Say it with me."], [349.89, "The green man is on."], [352.3, "We check the cars have stopped."], [355.4, "We cross with a grown-up."],
                     [359.79, "Well done!"], [361.16, "You checked with a grown-up."], [363.49, "Say it with me."], [365.65, "Well done!"], [367.09, "You checked with a grown-up."]]),
    "S35": dict(win=(171.98, 191.0), tail=191.04, guide=None, scenes=("sc8_u02", blood),
                caps=[[171.98, "Doctors may use O negative red cells in emergencies."], [176.2, "Compatibility checks still matter."], [183.95, "AB positive patients can receive red cells from all eight common ABO and Rh types."]]),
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


def redraw(c, fps, i0, i1):
    """the pictures of the window from the film engine (tools/maths_video), one by one; a still picture is taken once"""
    import importlib, io, itertools
    from playwright.sync_api import sync_playwright
    from PIL import Image
    sys.path.insert(0, os.path.join(HERE, "maths_video")); import build as B
    m = importlib.import_module("maths_video." + c["scenes"][0]); out = []
    for kind, title, start, end, steps in c["scenes"][1](m):
        done = []
        for t, dur, st in steps:
            for a in st.get("do", []): B.sync(a, st["say"], dur)
            done.append(dict(st, start=t, dur=dur))
        for a, b in zip(done, done[1:]): a["next"] = b["start"]
        out.append(dict(kind=kind, title=title, start=start, end=end, steps=done))
    spec = dict(stageLabel="", lessonId="", lessonTitle="", introEnd=0.2, outroStart=9e3, total=9.1e3, scenes=out, guide=c["guide"], pointer=bool(c["guide"]), talk=[], hello=None, caps=c["caps"] + [[c.get("tail", c["win"][1]), ""]], goal=None, goalAt=None, tocAt=None, toc=None, bye=None, logo="", icon="")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5); f = "/tmp/film_patch_scene.html"; open(f, "w").write(B.page(spec)); pg.goto("file://" + f); pg.wait_for_timeout(900)
        stage, shot = pg.query_selector("#stage"), None
        for i in range(i0, i1):
            if shot is None or i % 12 == 0 or pg.evaluate(f"busy({i / fps})"): pg.evaluate(f"seek({i / fps})"); shot = np.asarray(Image.open(io.BytesIO(stage.screenshot())).convert("RGB"))
            yield shot
        b.close()


def frames(film, t0, n):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, t0 - .01):.3f}", "-i", film, "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    for _ in range(n):
        b = p.stdout.read(W * H * 3)
        assert len(b) == W * H * 3, "the film ends before the passage"
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
    p.wait()


def draft(film, name, out):
    c = PATCHES[name]; w0, w1 = c["win"]
    n, d = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", film], capture_output=True, text=True).stdout.strip().strip(",").split("/"); FPS = int(n) // int(d)   # 15 for Stage 1, else 25
    i0, i1 = round(w0 * FPS), round(w1 * FPS); i2 = round(c.get("tail", w1) * FPS); a = max(0, i0 - PAD * FPS); n = i1 + PAD * FPS - a
    new = redraw(c, FPS, i0, i2) if c.get("scenes") else None; bars = [] if new else [(t, *bar(text, c["guide"])) for t, text in c["caps"]]; tag = c.get("tag"); st = c.get("still")
    mark = overlay("<div style='position:absolute;left:0;right:150px;top:15px;text-align:center;font:700 17px Inter,Arial;color:#C2261B'>DRAFT: these seconds are new, voice not recorded yet</div>")
    if tag: tag = overlay(f"<div class=shead style='left:{tag[0]}px;height:44px'><span class=chip style='background:#FDE2E2'>{tag[1]}</span></div>")
    if st:
        clean = next(frames(film, st["at"], 1)); x0, y0, x1, y1 = st["box"]; paper = clean[y0 + 2, x0 + 2].copy(); full = clean[y0:y1, x0:x1].copy(); early = full.copy()
        (u0, v0, u1, v1), late = st["late"]; early[v0 - y0:v1 - y0, u0 - x0:u1 - x0] = paper
    ramp = lambda t, s, d: float(np.clip((t - s) / d, 0, 1))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-ss", f"{a / FPS:.3f}", "-t", f"{n / FPS:.3f}", "-i", film,
                            "-map", "0:v", "-map", "1:a", "-af", ",".join(f"volume=0:enable='between(t,{x - a / FPS + .07:.3f},{y - a / FPS:.3f})'" for x, y in c.get("mute") or [c["win"]]),
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for k, f in enumerate(frames(film, a / FPS, n)):
        t = (a + k) / FPS
        if i0 <= a + k < i1:
            left, right = 36, 1470 if c["guide"] else 1884
            if new: f[84:1068] = next(new)[84:1068]   # all but the head line and the progress bar
            else: f[885:1041, left:right] = f[880, left + 20]   # the paper behind the old subtitle (one or two lines: 1041 - 147 px)
            for j, (s, box, img) in enumerate(bars):
                e = bars[j + 1][0] if j + 1 < len(bars) else w1
                if s <= t < e: put(f, box, img, min(ramp(t, s - .04, .15), 1 - ramp(t, e - .05, .1)))
            if st:
                mix = full if t >= late + .25 else np.rint(early + (full.astype(np.float32) - early) * ramp(t, late, .25)).astype(np.uint8)
                g = min(ramp(t, w0 - .04, .2), 1 - ramp(t, w1 - .16, .16)); r = f[y0:y1, x0:x1]; r[:] = np.rint(r * (1 - g) + mix * g).astype(np.uint8)
            if tag: put(f, *tag, min(ramp(t, w0, .3), 1 - ramp(t, w1 - .3, .3)))
            put(f, *mark, 1)
        elif i1 <= a + k < i2: f[885:1041, 36:1470 if c["guide"] else 1884] = next(new)[885:1041, 36:1470 if c["guide"] else 1884]
        enc.stdin.write(f.tobytes())
    enc.stdin.close(); assert enc.wait() == 0
    print(f"{name}: {i2 - i0} pictures = {(i2 - i0) / FPS:.2f} s changed, draft {n / FPS:.1f} s → {out}")


if __name__ == "__main__": draft(sys.argv[1], sys.argv[2], sys.argv[3])
