#!/usr/bin/env python3
"""Old Science 7–9 lesson video → the new video frame, keeping its picture, voice and timing.

  python3 tools/maths_video/reframe.py text 108 1 1.1          → the new spoken introduction (paste it into VoiceZuno, Alice)
  python3 tools/maths_video/reframe.py build 108 1 1.1 AUDIO_URL (stage = 100 + Science stage)

- intro: the engine's new opening card (logo, stage, title, "In this lesson you will…", chapter list) with a new spoken
  introduction; the old Camday welcome is cut (only the first lesson of a unit has one: welcome_end)
- body: the old video in its own colours; only the old header and the old caption pill + footer are replaced by the new
  header, a chapter line (chip + title) and the full-width caption bar, drawn by the engine's own CSS
- closing: the engine's closing card ("Great work!", chapters ticked), silent
Captions, chapters and pause times move by (new intro − old welcome); the closing adds length.
Writes web/media/mv/sc<N>/<u>-<s>.mp4 (+ poster, srt) and its index entry ("up": false until it is in the video storage)."""
import fcntl, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

OLD_BG, CREAM, FPS = "0xECF4FB", "0xFFFDF6", 30
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS)]


def kind(i, title):
    t = title.lower()
    if i == 0: return "hook"
    if t.startswith(("predict", "investigat", "experiment")): return "example"
    if t.startswith(("real data", "real life", "in real life", "data")): return "life"
    if "mistake" in t or "misconception" in t: return "mistake"
    if t.startswith(("summary", "key points", "remember")): return "summary"
    return "idea"


def html_page(body, css_extra=""):
    here = os.path.dirname(os.path.abspath(__file__))
    return (f"<!DOCTYPE html><html><head><meta charset='utf-8'><link rel='stylesheet' href='file://{here}/engine.css'>"
            f"<style>body{{background:transparent}} #stage{{background:transparent}} {css_extra}</style></head><body><div id='stage'>{body}</div></body></html>")


def esc(x): return x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def intro_text(stage, unit, sec, title):
    g = B.goal(stage, unit, sec)
    t = f"Welcome to Camday. Stage {B.LV(stage)} Science. Lesson {sec}: {title}{'' if title[-1] in '?!.' else '.'}"
    return t + (f" In this lesson, you will {B.goal_say(g)} {B.ROAD['Science']}" if g else "")


def main(stage, unit, sec, url):
    meta = json.load(open(os.path.join(B.WEB, "content", f"stage{B.CKEY(stage)}-unit{unit:02d}.json")))
    s = next(x for x in meta["sections"] if x["id"] == sec)
    src = os.path.join(B.WEB, s["video"]["src"]); caps = s["captions"]; chaps = s["chapters"]
    t0 = welcome_end(chaps)
    old_dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    body = [[t - t0, title] for t, title in chaps if t >= t0]
    d = B.work(stage, sec); os.makedirs(d, exist_ok=True)
    g = B.goal(stage, unit, sec); OUT = 4.2
    ia = os.path.join(d, "rf_intro.wav"); im = ia + ".mp3"
    subprocess.run(["curl", "-sS", "-f", "--retry", "5", "-o", im, url], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", im, "-ac", "1", "-ar", str(B.RATE), ia], check=True)
    idur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", ia], capture_output=True, text=True).stdout)
    itext = intro_text(stage, unit, sec, s["title"]); icaps = B.split_caption(itext, 0.6, idur)
    L = round(max(7.5, 0.6 + idur + 1.0), 3); shift = L - t0   # new intro length; everything after it moves by shift
    base = dict(stageLabel=f"Stage {B.LV(stage)} Science", lessonId=sec, lessonTitle=s["title"], scenes=[], guide=None, pointer=False, talk=[],
                hello=None, bye=None, goal=g and B.goal_phrase(g), goalAt=None, tocAt=None, toc=[t for _, t in body],
                logo="file://" + os.path.join(B.WEB, "camday_logo.svg"), icon="file://" + os.path.join(B.WEB, "camday_icon.svg"))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5)
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))

        def film(spec, n, out):   # engine frames → video (no sound)
            hp = os.path.join(d, "rf.html"); open(hp, "w").write(B.page(spec)); pg.goto("file://" + hp); pg.wait_for_timeout(600)
            assert not errs, errs
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(B.FPS), "-i", "-", *ENC, out], stdin=subprocess.PIPE)
            B.shoot(pg, pg.query_selector("#stage"), 0, n, ff.stdin); ff.stdin.close(); ff.wait()

        film(dict(base, introEnd=L, outroStart=L + 999, total=L, caps=icaps, goalAt=next((c[0] for c in icaps if c[1].startswith("In this lesson")), None),
                  tocAt=next((c[0] for c in icaps if c[1].startswith("We will start")), None)), int(round(L * B.FPS)), os.path.join(d, "rf_intro.mp4"))
        film(dict(base, introEnd=-1, outroStart=0, total=OUT, caps=[]), int(OUT * B.FPS), os.path.join(d, "rf_outro.mp4"))

        # the layer over the body: one transparent picture per change of chapter or caption
        events = sorted({0.0} | {round(t, 3) for t, _ in body} | {round(c[0] - t0, 3) for c in caps if c[0] >= t0 - 0.05})
        hdr = f"<div class='hdr'><img src='file://{os.path.join(B.WEB, 'camday_icon.svg')}'><span>Stage {B.LV(stage)} Science</span><b>Lesson {sec} · {esc(s['title'])}</b></div>"
        lst = os.path.join(d, "rf_layer.txt"); lines = []
        for i, t in enumerate(events):
            ci = max(j for j, (bt, _) in enumerate(body) if bt <= t + 0.01); ct = body[ci][1]; k = kind(ci, ct); lab, col = CHIPS[k]
            cap = next((c[1] for c in reversed(caps) if c[0] - t0 <= t + 0.01), "") if t >= -0.01 else ""
            row = (f"<div style='position:absolute;left:40px;top:66px;display:flex;align-items:center;gap:14px'><span class='chip' style='background:{col};font-size:13px;padding:4px 12px'>{lab}</span>"
                   f"<span style='font-size:22px;font-weight:800'>{esc(ct)}</span></div>")
            bar = f"<div class='capbar' style='opacity:1;right:24px'>{esc(cap)}</div>" if cap else ""
            hp = os.path.join(d, "rf_layer.html"); open(hp, "w").write(html_page(hdr + row + bar)); pg.goto("file://" + hp); pg.wait_for_timeout(60)
            png = os.path.join(d, f"rf_{i:04d}.png"); pg.query_selector("#stage").screenshot(path=png, omit_background=True)
            nxt = events[i + 1] if i + 1 < len(events) else old_dur - t0
            lines += [f"file '{png}'", f"duration {max(0.04, nxt - t):.3f}"]
        lines.append(f"file '{png}'"); open(lst, "w").write("\n".join(lines) + "\n")
        pg.goto("about:blank"); br.close()
        assert not errs, errs

    bd = old_dur - t0; body_mp4 = os.path.join(d, "rf_body.mp4")
    fc = (f"[0:v]fps={FPS},scale=1920:1080:flags=lanczos,drawbox=x=0:y=0:w=iw:h=106:color={OLD_BG}:t=fill,drawbox=x=0:y=900:w=iw:h=180:color={OLD_BG}:t=fill[c];"
          f"[1:v]fps={FPS},scale=1920:1080,format=rgba[l];[c][l]overlay=0:0:shortest=1,"
          f"drawbox=x=0:y=ih-12:w='iw*(t+{L:.3f})/{L + old_dur - t0 + OUT:.3f}':h=12:color=0xFFD84D:t=fill,format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.3f}", "-i", src, "-f", "concat", "-safe", "0", "-i", lst,
                    "-filter_complex", fc, "-map", "[v]", "-t", f"{bd:.3f}", *ENC, body_mp4], check=True)
    # join the three parts; the old sound runs under the intro and the body, silence under the closing card
    out_dir = os.path.join(B.WEB, "media", "mv", B.TAG(stage)); os.makedirs(out_dir, exist_ok=True)
    b = sec.replace(".", "-"); mp4 = os.path.join(out_dir, b + ".mp4"); tmp = os.path.join(d, "rf_join.mp4")
    lj = os.path.join(d, "rf_join.txt"); open(lj, "w").write("".join(f"file '{os.path.join(d, x)}'\n" for x in ("rf_intro.mp4", "rf_body.mp4", "rf_outro.mp4")))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lj, "-c", "copy", tmp], check=True)
    total = L + bd + OUT
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", ia, "-ss", f"{t0:.3f}", "-i", src, "-filter_complex",
                    f"[1:a]adelay=600,apad=whole_dur={L:.3f},atrim=0:{L:.3f}[i];[2:a]aresample={B.RATE},aformat=channel_layouts=mono[b];[i][b]concat=n=2:v=0:a=1,apad=whole_dur={total:.3f}[a]", "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-t", f"{total:.3f}", "-movflags", "+faststart", mp4 + ".tmp.mp4"], check=True)
    os.replace(mp4 + ".tmp.mp4", mp4)
    real = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout)
    poster = os.path.join(out_dir, b + "_poster.jpg")
    caps = icaps + [[round(c[0] + shift, 2), c[1]] for c in caps if c[0] >= t0 - 0.05]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{L + 6:.2f}", "-i", mp4, "-frames:v", "1", "-q:v", "3", poster], check=True)
    srt = os.path.join(out_dir, b + ".srt"); fmt = lambda x: "%02d:%02d:%02d,%03d" % (x // 3600, x % 3600 // 60, x % 60, round(x % 1 * 1000) % 1000)
    open(srt, "w").write("\n".join(f"{i + 1}\n{fmt(c[0])} --> {fmt((caps[i + 1][0] if i + 1 < len(caps) else L + bd) - 0.05)}\n{c[1]}\n" for i, c in enumerate(caps)))
    times = pauses(stage, unit, sec, s, shift)
    idx_p = os.path.join(B.WEB, "media", "mv", "index.json")
    with open("/tmp/mv/index.lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX); idx = json.load(open(idx_p))
        idx.setdefault(B.TAG(stage), {})[sec] = {"src": f"media/mv/{B.TAG(stage)}/{b}.mp4?v={os.path.getsize(mp4)}", "poster": f"media/mv/{B.TAG(stage)}/{b}_poster.jpg",
                                                 "srt": f"media/mv/{B.TAG(stage)}/{b}.srt", "dur": round(real, 2), "captions": caps, "times": times,
                                                 "chapters": [[round(t + L, 2), title] for t, title in body], "rev": {k: max([t + L for t, _ in body if t + L <= v] or [L]) for k, v in times.items()},
                                                 "up": False, "burned": True, "reframed": True}
        json.dump(idx, open(idx_p, "w"), ensure_ascii=False, indent=1)
    for f in os.listdir(d):
        if f.startswith("rf_") and f.endswith(".png"): os.remove(os.path.join(d, f))
    print(f"{mp4}: {real:.1f}s (intro {L}s + old {bd:.1f}s + closing {OUT}s), {len(caps)} captions, pauses {times}")


def welcome_end(chaps):
    """where the old Camday welcome ends: only the first lesson of a unit starts with it (chapter 1, its own title)"""
    return chaps[1][0] if len(chaps) > 1 and chaps[0][1] == "Cambridge Lower Secondary Science" else 0


def pauses(stage, unit, sec, s, shift):
    """the new questions' pause times (AT in content/authoring/maths_video/sc<N>_uNN.py), else the old stops, moved by shift"""
    sys.path.insert(0, os.path.join(B.WEB, "..", "content", "authoring"))
    try: at = getattr(__import__(f"maths_video.sc{B.LV(stage)}_u{unit:02d}", fromlist=["AT"]), "AT", {}).get(sec)
    except ModuleNotFoundError: at = None
    return {k: round(t + shift, 2) for k, t in (at.items() if at else ((x["id"], x["t"]) for x in s["stops"]))}


def restop(stage, unit, sec):
    """new pause times into an already built video's index entry, without building it again"""
    meta = json.load(open(os.path.join(B.WEB, "content", f"stage{B.CKEY(stage)}-unit{unit:02d}.json")))
    s = next(x for x in meta["sections"] if x["id"] == sec)
    idx_p = os.path.join(B.WEB, "media", "mv", "index.json")
    with open("/tmp/mv/index.lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX); idx = json.load(open(idx_p)); e = idx[B.TAG(stage)][sec]
        L = e["chapters"][0][0]; times = pauses(stage, unit, sec, s, L - welcome_end(s["chapters"]))
        e["times"] = times; e["rev"] = {k: max([t for t, _ in e["chapters"] if t <= v] or [L]) for k, v in times.items()}
        json.dump(idx, open(idx_p, "w"), ensure_ascii=False, indent=1)
    print(sec, times)


CHIPS = {"hook": ("Start here", "#DDEEFF"), "idea": ("Key idea", "#FFF1B8"), "example": ("Experiment", "#FFF1B8"),
         "life": ("Real life", "#E4F6E4"), "mistake": ("Common mistake", "#FDE2E2"), "summary": ("Key points", "#FFD84D")}

if __name__ == "__main__":
    st, un, sec = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    if sys.argv[1] == "text":
        meta = json.load(open(os.path.join(B.WEB, "content", f"stage{B.CKEY(st)}-unit{un:02d}.json")))
        print(intro_text(st, un, sec, next(x for x in meta["sections"] if x["id"] == sec)["title"]))
    elif sys.argv[1] == "stops": restop(st, un, sec)
    else: main(st, un, sec, sys.argv[5])
