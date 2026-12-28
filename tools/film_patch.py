"""Repair a few seconds inside a published film: new burned subtitle and small picture repairs in a window, every other picture stays the original one.
  python3 tools/film_patch.py <film.mp4> <patch> <out.mp4>             silent draft: 10 s of the film, the window, 10 s of the film
  python3 tools/film_patch.py <film.mp4> <patch> <out.mp4> <clips>     the whole film with the new sentences <clips>/<patch>-1.wav … at the seconds in `say`; only the pictures of the window are encoded again
  python3 tools/film_patch.py publish <patch> <new film.mp4> [again]   the lesson, its words and media/mv/index.json point to the new file; the old file stays (again: the lesson has the repaired film and its words already, only pictures were drawn again: the next number, because the store never overwrites a film)
Nothing is recorded here. Orders of 24 Dec 2026: S04, S05, S17a-c, and E00-E02, S35a-b, whose scenes are drawn again by the film engine; S6 = Science 6 lesson 2.2, S20 = S20 and S21.
The names of content/authoring/film_swaps.py (other words in 42 more films) work the same way, without a draft: their scenes are drawn with the code of the day the film was made, once with the old and once with the new words, and only the blocks that differ replace the film's."""
import json, os, subprocess, sys
import numpy as np

W, H, PAD = 1920, 1080, 10
HERE = os.path.dirname(os.path.abspath(__file__))


def crossing(m):   # ESL 1 lesson 8.2: the green man, the cars have stopped, a grown-up comes along; every line is said twice, as before
    big = lambda t: m.T(f"<b style='font-size:46px'>{t}</b>", x=80, y=220, w=790)
    a, b = "The green man is on. We check the cars have stopped. We cross with a grown-up.", "Well done! You checked with a grown-up."
    return [("story", "The traffic light game", 339.88, 357.95, [(340.13, 7.6, m.S(a, big(a.replace(". ", ".<br>")), m.PICT("safecross", 880, 110, 350, on="green man"))), (348.09, 9.0, m.S("Say it with me. " + a))]),
            ("story", "The traffic light game", 359.54, 370.8, [(359.79, 4.0, m.S(b, big(b.replace("! ", "!<br>")), m.PICT("safecross", 880, 110, 350))), (364.1, 6.4, m.S("Say it with me. " + b))])]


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
        (48.05, 5.5, m.S("The fluorescent lamp converts 21 percent and the white LED 31 percent.", m.SHOW("le", "l2", on="fluorescent"), m.SHOW("le", "v2", on="21"), m.SHOW("le", "l3", on="LED"), m.SHOW("le", "v3", on="31"))),
        (53.89, 4.6, m.S("The LED is the most efficient: it wastes the least electricity.", m.NOTE("LED: <b>most efficient</b>", 720, 200, 440, color=m.GREEN, on="efficient"))),
        (58.64, 1.0, m.ASK("s7u11v3k3", "", "Match each lamp to the percentage of its energy that becomes light."))])]


# scenes: (module, function, course key, number of the lesson): the window is drawn again by the film engine from the new words · mute: the seconds whose voice is new, if not the whole window (an old subtitle fades one picture longer than its voice)
# film: folder, course key of the unit file, unit, lesson · say: where the new sentences start · keep: sounds of the film that move [from, to, new start]
# win: seconds that change · tail: the old subtitle stays on a little longer than its scene: up to here only the subtitle changes · caps: [start, words] · guide: the talking animal stands beside the subtitle · tag: label beside the scene title [left in px of 1280, words]
# still: in this box (x0, y0, x1, y1) show the clean picture of second `at`; `late` = (box, second): that part comes in later
PATCHES = {
    "S04": dict(film=("sc4", 4, 2, "2.3"), say=[107.76], win=(107.72, 110.64), mute=[(107.6, 110.75)], guide=True, caps=[[107.72, "Never touch a hot bulb."]],
                still=dict(box=(980, 270, 1350, 540), at=113.2, late=((1190, 290, 1350, 480), 109.0))),   # the pointing hand leaves the bulb, the flame comes with "hot"
    "S05": dict(film=("sc4", 4, 6, "6.3"), say=[58.24], win=(58.29, 59.80), mute=[(58.15, 60.15)], guide=True, caps=[[58.29, "Look at the diagram."]]),
    "S20": dict(film=("sc7", 7, 11, "11.3"), say=[38.11, 48.1], win=(38.07, 62.32), tail=62.47, guide=None, scenes=("sc7_u11", lamps), mute=[(38.07, 46.81), (47.9, 53.8)],
                caps=[[38.07, "In this example, a tungsten bulb turns eight percent of its electrical energy into visible light."], [48.05, "The fluorescent lamp converts 21 percent and the white LED 31 percent."], [53.89, "The LED is the most efficient: it wastes the least electricity."]]),
    "S6": dict(film=("sc6", 6, 2, "2.2"), say=[41.0], win=(40.98, 44.20), mute=[(40.86, 44.5)], guide=True, caps=[[40.98, "One end of this metal rod is in a flame."]]),   # Science 6 lesson 2.2: the picture says so already
    # words of the order; each sentence is placed so that its word meets the drawing already in the film: pop 146.8, milky 155.7, relights 167.0
    "S17": dict(film=("sc7", 7, 9, "9.4"), say=[138.72, 146.05, 148.97, 156.0, 160.14, 165.5], win=(138.67, 168.45), mute=[(138.67, 168.41)], guide=False, tag=(500, "Watch only"),
                caps=[[138.67, "Watch only. These tests are for trained teachers."], [146.0, "A squeaky pop indicates hydrogen."],
                      [148.92, "In the next animation, limewater turns milky."], [156.0, "That indicates carbon dioxide."],
                      [160.09, "Watch the third animation."], [165.5, "The glowing splint relights."]]),
    "E0": dict(film=("e1", 21, 8, "8.2"), say=[340.15, 342.66, 345.6, 349.92, 352.45, 355.4, 361.41, 367.95], keep=[(363.45, 365.35, 364.1), (365.5, 367.1, 366.25)], win=(339.87, 371.6), tail=371.94, guide=21, scenes=("prim", crossing), mute=[(340.0, 347.95), (349.6, 358.3), (361.3, 371.7)],
               caps=[[340.13, "The green man is on."], [342.62, "We check the cars have stopped."], [345.55, "We cross with a grown-up."], [348.09, "Say it with me."], [349.89, "The green man is on."], [352.4, "We check the cars have stopped."], [355.35, "We cross with a grown-up."],
                     [359.79, "Well done!"], [361.36, "You checked with a grown-up."], [364.1, "Say it with me."], [366.3, "Well done!"], [367.9, "You checked with a grown-up."]]),
    "S35": dict(film=("sc8", 8, 2, "2.3"), say=[172.02, 176.2, 184.0], win=(171.98, 191.0), tail=191.04, guide=None, scenes=("sc8_u02", blood),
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


def redraw(c, fps, i0, i1, talk=()):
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
    spec = dict(stageLabel="", lessonId="", lessonTitle="", introEnd=0.2, outroStart=9e3, total=9.1e3, scenes=out, guide=c["guide"], pointer=bool(c["guide"]), talk=list(talk), hello=None, caps=c["caps"] + [[c.get("tail", c["win"][1]), ""]], goal=None, goalAt=None, tocAt=None, toc=None, bye=None, logo="", icon="")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5); f = "/tmp/film_patch_scene.html"; open(f, "w").write(B.page(spec)); pg.goto("file://" + f); pg.wait_for_timeout(900)
        stage, shot = pg.query_selector("#stage"), None
        for i in range(i0, i1):
            if shot is None or i % 12 == 0 or pg.evaluate(f"busy({i / fps})"): pg.evaluate(f"seek({i / fps})"); shot = np.asarray(Image.open(io.BytesIO(stage.screenshot())).convert("RGB"))
            yield shot
        b.close()


def frames(film, t0, n, fmt="rgb24"):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, t0 - .01):.3f}", "-i", film, "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", fmt, "-"], stdout=subprocess.PIPE); size = W * H * 3 if fmt == "rgb24" else W * H * 3 // 2
    for _ in range(n):
        b = p.stdout.read(size)
        assert len(b) == size, "the film ends before the passage"
        x = np.frombuffer(b, np.uint8).copy(); yield x.reshape(H, W, 3) if fmt == "rgb24" else x
    p.wait()


def rate(film):
    n, d = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", film], capture_output=True, text=True).stdout.strip().strip(",").split("/"); return int(n) // int(d)   # 15 for Stage 1, else 25


def passage(film, c, FPS, a, n, draft=False, talk=()):
    """pictures a … a+n-1 of the film with the window changed"""
    w0, w1 = c["win"]; i0, i1 = round(w0 * FPS), round(w1 * FPS); i2 = round(c.get("tail", w1) * FPS)
    new = redraw(c, FPS, i0, i2, talk) if c.get("scenes") else None; bars = [] if new else [(t, *bar(text, c["guide"])) for t, text in c["caps"]]; tag = c.get("tag"); st = c.get("still")
    if draft: mark = overlay("<div style='position:absolute;left:0;right:150px;top:15px;text-align:center;font:700 17px Inter,Arial;color:#C2261B'>DRAFT: these seconds are new, voice not recorded yet</div>")
    if tag: tag = overlay(f"<div class=shead style='left:{tag[0]}px;height:44px'><span class=chip style='background:#FDE2E2'>{tag[1]}</span></div>")
    if st:
        clean = next(frames(film, st["at"], 1)); x0, y0, x1, y1 = st["box"]; paper = clean[y0 + 2, x0 + 2].copy(); full = clean[y0:y1, x0:x1].copy(); early = full.copy()
        (u0, v0, u1, v1), late = st["late"]; early[v0 - y0:v1 - y0, u0 - x0:u1 - x0] = paper
    ramp = lambda t, s, d: float(np.clip((t - s) / d, 0, 1)); left, right = 36, 1470 if c["guide"] else 1884
    for k, f in enumerate(frames(film, a / FPS, n)):
        t = (a + k) / FPS
        if i0 <= a + k < i1:
            if new: f[84:1068] = next(new)[84:1068]   # all but the head line and the progress bar
            else: f[885:1041, left:right] = f[880, left + 20]   # the paper behind the old subtitle (one or two lines: 1041 - 147 px)
            for j, (s, box, img) in enumerate(bars):
                e = bars[j + 1][0] if j + 1 < len(bars) else w1
                if s <= t < e: put(f, box, img, min(ramp(t, s - .04, .15), 1 - ramp(t, e - .05, .1)))
            if st:
                mix = full if t >= late + .25 else np.rint(early + (full.astype(np.float32) - early) * ramp(t, late, .25)).astype(np.uint8)
                g = min(ramp(t, w0 - .04, .2), 1 - ramp(t, w1 - .16, .16)); r = f[y0:y1, x0:x1]; r[:] = np.rint(r * (1 - g) + mix * g).astype(np.uint8)
            if tag: put(f, *tag, min(ramp(t, w0, .3), 1 - ramp(t, w1 - .3, .3)))
            if draft: put(f, *mark, 1)
        elif i1 <= a + k < i2: f[885:1041, left:right] = next(new)[885:1041, left:right]
        yield f


def draft(film, name, out):
    c = PATCHES[name]; FPS = rate(film); i0, i1, i2 = (round(x * FPS) for x in (*c["win"], c.get("tail", c["win"][1]))); a = max(0, i0 - PAD * FPS); n = i1 + PAD * FPS - a
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-ss", f"{a / FPS:.3f}", "-t", f"{n / FPS:.3f}", "-i", film,
                            "-map", "0:v", "-map", "1:a", "-af", ",".join(f"volume=0:enable='between(t,{x - a / FPS + .07:.3f},{y - a / FPS:.3f})'" for x, y in c.get("mute") or [c["win"]]),
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in passage(film, c, FPS, a, n, draft=True): enc.stdin.write(f.tobytes())
    enc.stdin.close(); assert enc.wait() == 0
    print(f"{name}: {i2 - i0} pictures = {(i2 - i0) / FPS:.2f} s changed, draft {n / FPS:.1f} s → {out}")


ff = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
probe = lambda f, *a, of="csv=p=0": subprocess.run(["ffprobe", "-v", "error", *a, "-of", of, f], capture_output=True, text=True, check=True).stdout
RATE = 24000


def pcm(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-f", "s16le", "-ac", "1", "-ar", str(RATE), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32)


def level(x):
    """loudness of the speech in x (dB): the 100 ms pieces within 20 dB of the loudest"""
    e = np.sqrt((x[:len(x) // 2400 * 2400].reshape(-1, 2400) ** 2).mean(1) + 1e-9); e = e[e > np.quantile(e, .95) / 10]; return 20 * np.log10(np.sqrt((e ** 2).mean()))


def sound(film, c, name, clips):
    """the film's sound with the new sentences as loud as the old ones; under Stages 1-6 the soft music goes on"""
    sys.path.insert(0, os.path.join(HERE, "maths_video")); import build as B
    old = pcm(film); n = len(old); new = np.zeros(n, np.float32); stage = c["film"][1] % 10; mute = c.get("mute") or [c["win"]]; talk = []
    a, b = (int(x * RATE) for x in (max(0, mute[0][0] - 25), mute[-1][1] + 25)); rest = np.concatenate([old[a:int(mute[0][0] * RATE)], old[int(mute[-1][1] * RATE):b]]); want = level(rest)
    for i, t in enumerate(c["say"]):
        x = pcm(os.path.join(clips, f"{name}-{i + 1}.wav")); gain = np.clip(want - level(x), -9, 12); x = x * 10 ** (gain / 20); o = int(t * RATE); new[o:o + len(x)] += x; talk.append([t, B.loudness(x.astype(np.int16).tobytes())])
        print(f"   {t:.2f}–{t + len(x) / RATE:.2f} s, {gain:+.1f} dB")
        assert t + len(x) / RATE < (c["say"] + [9e9])[i + 1] and any(p <= t and t + len(x) / RATE <= q + .02 for p, q in mute), "the sentence is longer than its place"
    for p, q, t in c.get("keep", []): x = old[int(p * RATE):int(q * RATE)].copy(); k = 480; x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); new[int(t * RATE):int(t * RATE) + len(x)] += x; talk.append([t, B.loudness(x.astype(np.int16).tobytes())])
    if stage <= 6: new = np.frombuffer(B.mix_music(new.clip(-32767, 32767).astype(np.int16).tobytes(), stage), np.int16).astype(np.float32)
    w = np.zeros(n, np.float32)
    for p, q in mute: w[int(p * RATE):int(q * RATE)] = 1
    w = np.convolve(w, np.ones(720) / 720, "same"); return (old * (1 - w) + new * w).clip(-32767, 32767).astype(np.int16).tobytes(), talk


def final(film, name, out, clips):
    """whole film: the groups of pictures without a change are copied as they are"""
    import shutil, tempfile
    d = tempfile.mkdtemp(prefix="film_patch"); p = lambda x: os.path.join(d, x); FPS = rate(film); c = PATCHES.get(name); swap = None if c else swaps()[name]
    count = lambda f: int(probe(f, "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets").strip().strip(",")); total = count(film)
    if swap:   # the recordings at the speed of the order
        for i, (x, t, k) in enumerate(swap["say"]): ff("-i", os.path.join(clips, x + ".wav"), *(["-af", f"atempo={k}"] if k != 1 else []), "-ar", str(RATE), p(f"{name}-{i + 1}.wav"))
        wav = sound(film, dict(swap, say=[t for _, t, _ in swap["say"]], mute=swap["mute"]), name, d)[0] if swap["say"] else pcm(film).astype(np.int16).tobytes(); open(p("s.pcm"), "wb").write(wav); new = swapped(film, name, swap, FPS, total, d)
        runs = []   # changed pictures, together when less than 10 s apart
        for i in sorted(new):
            if runs and i - runs[-1][1] < 10 * FPS: runs[-1][1] = i + 1
            else: runs.append([i, i + 1])
        parts = [(a, b, lambda k0, n: mixed(film, FPS, k0, n, new, swap["film"][1] % 10 <= 6), "yuv420p") for a, b in runs]
    else:
        wav, talk = sound(film, c, name, clips); open(p("s.pcm"), "wb").write(wav)
        parts = [(round(c["win"][0] * FPS), round(c.get("tail", c["win"][1]) * FPS), lambda k0, n: (f.tobytes() for f in passage(film, c, FPS, k0, n, talk=talk)), "rgb24")]
    keys = [round(float(x.strip(",")) * FPS) for x in probe(film, "-select_streams", "v", "-skip_frame", "nokey", "-show_entries", "frame=pts_time").split()] + [total]
    tags = json.loads(probe(film, "-select_streams", "v", "-show_entries", "stream=pix_fmt,color_range,color_space,chroma_location", of="json"))["streams"][0]
    ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", tags["pix_fmt"], "-color_range", tags["color_range"], "-colorspace", tags["color_space"], "-chroma_sample_location", tags["chroma_location"], "-x264-params", f"stitchable={int(b' stitchable=1' in open(film, 'rb').read())}", "-vf", "setsar=1"]   # the same headers as tools/maths_video/build.py gives; the encoder wrote its settings into the film
    head = lambda f: [x for x in subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:v", "-c", "copy", "-bsf:v", "h264_mp4toannexb", "-frames:v", "1", "-f", "h264", "-"], capture_output=True, check=True).stdout.split(b"\0\0\1") if x and x[0] & 31 in (7, 8)]
    files, at = [], 0
    def copy(a, b):   # no picture looks past a key frame, so the packets a … b-1 are the pictures a … b-1
        if a < b: ff(*(["-ss", f"{-(-a * 10 ** 6 // FPS) / 1e6:.6f}"] if a else []), "-i", film, "-frames:v", str(b - a), "-an", "-c:v", "copy", p(f"c{a}.mp4")); files.append((p(f"c{a}.mp4"), b - a))
    for i0, i2, make, fmt in parts:
        k0, k1 = max(k for k in keys if k <= i0), min(k for k in keys if k >= i2); assert k0 >= at, "two passages in one group of pictures"; copy(at, k0); f = p(f"b{k0}.mp4")
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", fmt, "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *ENC, f], stdin=subprocess.PIPE)
        for x in make(k0, k1 - k0): enc.stdin.write(x)
        enc.stdin.close(); assert enc.wait() == 0
        assert [x.rstrip(b"\0") for x in head(film)] == [x.rstrip(b"\0") for x in head(f)], "the new part has other encoder headers than the film: it cannot be joined"
        files.append((f, k1 - k0)); at = k1; print(f"{name}: changed {i0 / FPS:.2f}–{i2 / FPS:.2f} s, pictures {k0}–{k1} encoded again ({(k1 - k0) / FPS:.1f} s)")
    copy(at, total); open(p("l.txt"), "w").write("".join(f"file '{f}'\nduration {k / FPS:.6f}\n" for f, k in files))
    voice = [["-i", film], ["copy"]] if swap and not swap["say"] else [["-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", p("s.pcm")], ["aac", "-b:a", "96k"]]   # no new sentence: the sound is copied too
    ff("-f", "concat", "-safe", "0", "-i", p("l.txt"), *voice[0], "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", *voice[1], "-movflags", "+faststart", out)
    times = lambda f: sorted(round(float(x.strip(",")) * FPS) for x in probe(f, "-select_streams", "v", "-show_entries", "packet=pts_time").split()); assert times(out) == list(range(total)), "a picture is missing or stands at another time than in the film"
    print(f"{name}: all other pictures copied; {total} pictures, {os.path.getsize(out)} bytes → {out}")
    shutil.rmtree(d)


# ---- other words in a film: content/authoring/film_swaps.py ----
SWAPS = os.path.abspath(os.environ.get("FILM_SWAPS") or os.path.join(HERE, "..", "content", "authoring", "film_swaps.py")); BEFORE = "b9990256"   # the lessons as they were before the first of these films


def swaps():
    sys.path.insert(0, os.path.dirname(SWAPS)); import film_swaps; return film_swaps.FILMS


def old_code(c):
    """folder with the project as it was on the day the film was made"""
    root = os.path.dirname(HERE); git = lambda *a: subprocess.run(["git", "-C", root, *a], capture_output=True, check=True).stdout; unit = f"web/content/stage{c['film'][1]}-unit{c['film'][2]:02d}.json"; d = f"/tmp/film_code/{c['code']}-{c['film'][1]}-{c['film'][2]}"
    if not os.path.exists(d + "/.ok"):
        os.makedirs(d, exist_ok=True); names = [x for f in ("web/", "web/content/", "web/library/") for x in git("ls-tree", "--name-only", c["code"], f).decode().split() if x.endswith((".js", ".json", ".svg", "/fam"))]
        subprocess.run(["tar", "-x", "-C", d], input=git("archive", c["code"], "tools/maths_video", "content/authoring", "web/vendor/katex", *names), check=True); os.symlink("../web/content", d + "/content/src")
        if c.get("data"): open(f"{d}/{unit}", "wb").write(git("show", f"{c['data']}:{unit}"))
        for f in [c["fix"]] if isinstance(c.get("fix"), tuple) else c.get("fix", []): x = open(f"{d}/{unit}").read(); open(f"{d}/{unit}", "w").write(x.replace(*f))
        open(d + "/.ok", "w").close()
    return d


def shots(html, fps, numbers):
    """pictures of a page of the film engine, taken as tools/maths_video/build.py takes them; small drawings that move by themselves run by the clock of the film, one step in twelve pictures, so that the old and the new page show them alike whenever they are photographed (E26, E33, E42: a child put together from two moments)"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5); pg.goto("file://" + html); pg.wait_for_timeout(900); stage, out = pg.query_selector("#stage"), []
        for k, i in enumerate(numbers):   # as there: a still picture is taken twice a second
            t = i / fps
            if not k or i % 12 == 0 or numbers[k - 1] != i - 1 or pg.evaluate(f"!window.busy || busy({t}) || !!(window.gbusy && gbusy({t}))"): pg.evaluate(f"seek({t}); (window.own ??= document.getAnimations().filter(a => a.playState == 'running')).forEach(a => {{ a.pause(); a.currentTime = {i // 12 * 12 / fps * 1000} }})"); shot = stage.screenshot(type="jpeg", quality=97)
            out.append(shot)
        b.close(); return out


def yuv(jpegs, d):
    import tempfile
    with tempfile.NamedTemporaryFile(dir=d, suffix=".mjpeg") as f:
        for x in jpegs: f.write(x)
        f.flush(); p = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-i", f.name, "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE)
        for _ in jpegs: yield np.frombuffer(p.stdout.read(W * H * 3 // 2), np.uint8)
        p.wait()


def planes(b): return [b[:W * H].reshape(H, W), b[W * H:W * H * 5 // 4].reshape(H // 2, W // 2), b[W * H * 5 // 4:].reshape(H // 2, W // 2)]


def differ(o, n):
    """blocks of 8 x 8 points where the pictures differ, with two more around them; the head line and the progress bar never count"""
    m = np.zeros((H // 8, W // 8), bool)
    for a, b, k in zip(planes(o), planes(n), (8, 4, 4)): m |= (a != b).reshape(H // 8, k, W // 8, k).any((1, 3))
    m[:11] = m[132:] = False   # 132: the photograph smears the tip of the progress bar one row up; the whole subtitle line jumped with it (Science 2 lesson 6.3, 42 times)
    if not m.any(): return None
    for _ in range(2): p = np.pad(m, 1); m = p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    m[:11] = m[133:] = False; return m


def one(m, t, moves, guide):
    """while a pause card opens or closes, all between the head line and the subtitle comes from the new page: the card of the film is some hundredths of a second further on, and its edge broke where blocks of both met (Science 8 lesson 4.1, 304 s); the guide's corner stays the film's"""
    if any(a <= t < b for a, b in moves): m = m.copy(); m[11:110] = True; m[97:, 185:] &= not guide
    return m


def tails(old, caps, c):
    """speech that goes although its sentence is not replaced (the window of M62 first began inside "0.25" and took "two five" away)"""
    e = np.sqrt((old[:len(old) // 240 * 240].reshape(-1, 240) ** 2).mean(1)); out = []
    for p, q in c["mute"]:
        first = next((t for t, _ in caps if t >= p - .3), p); loud = np.quantile(e[int(max(0, p - 6) * 100):int((q + 6) * 100)], .85) * .2
        s = (e[int(p * 100):max(int(p * 100), int(first * 100) - 8)] > loud).sum() / 100 - sum(max(0, min(first, b) - max(p, a)) for a, b, _ in c.get("keep", []))
        if s > .12: out.append(f"{s:.2f} s of speech between {p} s and the first replaced sentence ({first} s) go too: is that wanted?")
    return out


def swapped(film, name, c, FPS, total, d):
    """{number: (blocks, new picture)} for the pictures of the film that change"""
    from concurrent.futures import ProcessPoolExecutor
    tag, course, unit, sec = c["film"]; root = os.path.dirname(HERE); lv = next(s for s in json.loads(subprocess.run(["git", "-C", root, "show", f"{BEFORE}:web/content/stage{course}-unit{unit:02d}.json"], capture_output=True, check=True).stdout)["sections"] if s["id"] == sec)["lv"]
    old = pcm(film); [print(f"{name}: {x}") for x in tails(old, lv["captions"], c)]; open(d + "/old.pcm", "wb").write(old.astype(np.int16).tobytes()); json.dump(dict(stage=course + (100, -10, 180)[course // 10], **dict(zip(("unit", "sec"), c.get("script", (unit, sec)))), caps=lv["captions"], times=lv["times"], dur=lv["dur"], old=d + "/old.pcm", new=d + "/s.pcm", swaps=os.path.abspath(SWAPS), name=name, out=d), open(d + "/job.json", "w"))
    subprocess.run([sys.executable, os.path.join(HERE, "film_scene.py"), old_code(c), d + "/job.json"], check=True); res = json.load(open(d + "/res.json")); spans = res["spans"]; new, off, odd = {}, [], []
    with ProcessPoolExecutor(2) as pool:
        def both(numbers): a, b = [pool.submit(shots, f"{d}/{x}.html", FPS, numbers) for x in "ON"]; return a.result(), b.result()
        look = sorted({i for a, b in spans for i in range(max(0, round(a * FPS)), min(total, round(b * FPS)), 5)}); o, n = both(look); hit = {i for i, x, y in zip(look, o, n) if x != y}
        a, b = c.get("win", (0, 9e9)); o, n = both(todo := sorted({j for i in hit for j in range(max(0, i - 5), min(total, i + 6)) if a <= j / FPS < b}))
    for i, x, y, p, q in zip(todo, o, n, yuv(o, d), yuv(n, d)):
        m = differ(p, q) if x != y else None
        if m is None: continue
        if m[110:131].any(): m[110:131, 4:184 if course % 10 <= 6 else 236] = True   # the subtitle band changes as a whole: it comes and goes within three pictures, and pieces of it from both would show
        if c.get("own"): x0, y0, x1, y1 = (v // 8 for v in c["own"]); m[y0:y1, x0:x1] = False
        if any(p0 <= i / FPS < p1 for p0, p1 in c.get("whole", [])): m[11:133, :185 if course % 10 <= 6 else 240] = True
        new[i] = one(m, i / FPS, res["moves"], course % 10 <= 6), y
        if len(new) % 20 == 1: e = (planes(next(frames(film, i / FPS, 1, "yuv420p")))[0].astype(int) - planes(p)[0])[88:1064]; e = np.abs(e - np.median(e)); off.append(e.mean()); e[660:, 1530:] = 0; q = np.pad(m, 5); odd.append((e > 45)[np.repeat(np.repeat(np.any([np.roll(q, (a, b), (0, 1)) for a in range(-5, 6) for b in range(-5, 6)], 0)[5:-5, 5:-5], 8, 0), 8, 1)[88:1064]].sum())   # a film repaired by `passage` went through RGB: one level darker as a whole; in the corner the guide moves by itself; odd = points of the film round the new blocks that the old page does not show
    assert np.median(off) < 1 and sum(x > 1000 for x in odd) <= max(2, len(odd) / 5), ("the old pictures are not the film's: another day's code?", off, odd)   # OLD-PAGE-01
    return new


def near(m, n):
    """the blocks of m and those up to n beside them"""
    for x in (0, 1): m = np.any([np.roll(np.pad(m, n), a, x) for a in range(-n, n + 1)], 0)[n:-n, n:-n]
    return m


def whole(f, y, m):
    """the blocks m, and what stands within 200 points of them, step by step, in the film's picture f otherwise than in the new picture y: the film's pointing hand is up to 150 points further on its way than that of the old page, so a piece of it, or a second hand, stayed beside the new one. Only solid patches count (all letters differ a little), never the guide's corner"""
    q = np.zeros_like(m); no = q.copy(); no[:11] = no[133:] = no[97:, 185:] = True; new = m
    for a, b, k in zip(planes(f), planes(y), (8, 4, 4)):
        e = a.astype(np.int16) - b; e = np.abs(e - np.median(e)) > 45
        for x in (0, 1): e = np.all([np.roll(e, i, x) for i in range(k // 2)], 0)
        q |= e.reshape(H // 8, k, W // 8, k).any((1, 3))
    while (more := q & near(new, 25) & ~new & ~no).any(): new = new | more
    return m | near(new & ~m, 2) & ~no


def mixed(film, FPS, k0, n, new, hand=False):
    """pictures k0 … k0+n-1 of the film; where the words change, the blocks that differ come from the new picture (hand: Stages 1-6, a hand points at things)"""
    import tempfile
    mine = [i for i in range(k0, k0 + n) if i in new]; pics = yuv([new[i][1] for i in mine], tempfile.gettempdir())
    for i, f in enumerate(frames(film, k0 / FPS, n, "yuv420p"), k0):
        if i in new:
            y = next(pics); w = whole(f, y, new[i][0]) if hand else new[i][0]
            for a, b, k in zip(planes(f), planes(y), (8, 4, 4)): m = np.repeat(np.repeat(w, k, 0), k, 1); a[m] = b[m]
        yield f.tobytes()


def publish(name, new, again=""):
    import re, shutil
    c = PATCHES.get(name) or swaps()[name]; tag, course, unit, sec = c["film"]; WEB = os.path.join(HERE, "..", "web"); ip = os.path.join(WEB, "media/mv/index.json"); up = os.path.join(WEB, f"content/stage{course}-unit{unit:02d}.json")
    I = json.load(open(ip)); raw = open(up, encoding="utf8").read(); d = json.loads(raw); lv = next(s for s in d["sections"] if s["id"] == sec)["lv"]; e = I[tag][sec]; assert e["src"] == lv["src"], "the lesson and the index show different films"
    was = e["src"].split("?")[0]; m = re.fullmatch(r"(.*/b?\d+-\d+)(?:-(\d+))?\.mp4", was); src = was if c.get("base") and not again else f"{m[1]}-{int(m[2] or 1) + 1}.mp4"   # base: that version has not been shown to anybody yet
    if again:   # the same words: only the name and the size
        for f in (up, ip): s = open(f, encoding="utf8").read(); assert s.count(e["src"]) == 1; open(f, "w", encoding="utf8").write(s.replace(e["src"], f"{src}?v={os.path.getsize(new)}"))
        shutil.copy(new, os.path.join(WEB, src)); return print(f"{course} {sec}: {e['src']} → {src}?v={os.path.getsize(new)}")
    cut = c["caps"] if name not in PATCHES else [(c["caps"][0][0] - .3, c.get("tail", c["win"][1]) - .06, c["caps"])]; old, title = c.get("title", ("", ""))
    caps = sorted([x for x in e["captions"] if not any(a <= x[0] < b for a, b, _ in cut)] + [[round(t, 2), x] for _, _, q in cut for t, x in q]); srt = src[:-4] + ".srt"; stamp = lambda t: f"{int(t // 3600):02d}:{int(t // 60 % 60):02d}:{int(t % 60):02d},{round(t % 1 * 1000) % 1000:03d}"
    ends = [min(b[0] - .05, a[0] + 9) for a, b in zip(caps, caps[1:])] + [e["dur"]]
    open(os.path.join(WEB, srt), "w", encoding="utf8").write("\n".join(f"{i + 1}\n{stamp(t)} --> {stamp(z)}\n{x}\n" for i, ((t, x), z) in enumerate(zip(caps, ends))))
    for o in (e, lv):
        o.update(src=f"{src}?v={os.path.getsize(new)}", srt=srt, captions=caps)
        if old: assert [x[1] for x in o["chapters"]].count(old) == 1; o["chapters"] = [[t, title if x == old else x] for t, x in o["chapters"]]
    out = json.dumps(d, ensure_ascii=False, separators=(",", ":")) + ("\n" if raw.endswith("\n") else ""); tidy = lambda x: re.sub(r"(?<=\de-)0(?=\d[,}\]])", "", x); open(up, "w", encoding="utf8").write(tidy(out) if tidy(raw) == raw else out)
    json.dump(I, open(ip, "w", encoding="utf8"), ensure_ascii=False, indent=1); shutil.copy(new, os.path.join(WEB, src)); print(f"{course} {sec}: {was} → {src}, {len(caps)} lines")


if __name__ == "__main__":
    if sys.argv[1] == "publish": publish(*sys.argv[2:5])
    elif len(sys.argv) > 4: final(*sys.argv[1:5])
    else: draft(*sys.argv[1:4])
