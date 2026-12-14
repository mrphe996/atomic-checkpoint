#!/usr/bin/env python3
"""Camday maths lesson videos (Phase 2): an animated, narrated video per lesson with pause questions and captions.

Each lesson's video is authored in content/authoring/maths_video/s{stage}_u{NN}.py as VIDEOS = {"1.1": [scene, ...]},
where a scene is {"kind", "title", "steps": [{"say": narration, "do": [actions], "pause": stop id (optional)}]}.
The narration is voiced with VoiceZuno (one text_to_speech call per lesson, split by paragraph), so the build has 3 steps:
  python3 tools/maths_video/build.py text   7 1 1.1   → /tmp/mv/7_1.1/narration.txt  (paste into text_to_speech, split=paragraph)
  python3 tools/maths_video/build.py audio  7 1 1.1 URL1 URL2 …   (the audio_url of each paragraph, in order)
  python3 tools/maths_video/build.py render 7 1 1.1   → web/media/mv/s7/1-1.mp4 (+ poster) and web/media/mv/index.json
Then tools/maths_video/apply.py 7 copies the index entry into each lesson's `lv` (rebuild_maths_v4.sh runs it)."""
import fcntl, importlib, json, os, re, shutil, subprocess, sys, wave
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
WEB = os.path.join(ROOT, "web")
sys.path.insert(0, os.path.join(ROOT, "content", "authoring"))
REST = (0.45, 1.3)   # Science 7–9: extra breath after each sentence, and a longer one before the next scene (user, 11 Dec: scenes changed too fast)
RATE, FPS, GAP, PAUSE_GAP = 24000, int(os.environ.get("VID_FPS", 25)), 0.55, 1.4   # VID_FPS=15 for Stage 1: its drawings move in every frame, so fewer frames = a faster render
FIGS = ["figures.js", "figures2.js", "figures3.js", "figures4.js", "figures5.js", "figures6.js", "art1.js", "art2.js", "art3.js", "art-terms1.js", "art-terms2.js", "art-terms3.js", "art-terms4.js", "art-terms5.js", "art-terms6.js", "art-terms7.js", "art-terms8.js", "art-terms9.js", "art-terms10.js", "art-terms11.js", "art-terms12.js", "art-terms13.js", "art-s1.js", "art-kho1.js", "art-s1b.js", "art-s1c.js", "art-s1d.js", "art-s2a.js", "art-s4a.js", "art-y1.js", "art-icons.js"]


ESL = lambda stage: stage > 200   # English (ESL) stage N is passed as 200 + N (scripts e{N}_uNN.py, content stage2N, videos media/mv/e{N})
SCI = lambda stage: 100 < stage < 200   # Science primary stage N is passed as 100 + N (scripts sc{N}_uNN.py, content stageN, videos media/mv/sc{N})
LV = lambda stage: stage % 100
GR = os.environ.get("GR") == "1"   # ESL Stage 1–2 grammar videos (esl.py young_grammar): scripts e{N}g_uNN.py, videos media/mv/e{N}g, index key e{N}g, no pause questions
TAG = lambda stage: f"e{LV(stage)}{'g' if GR else ''}" if ESL(stage) else f"sc{LV(stage)}" if SCI(stage) else f"s{stage}"
SUBJ = lambda stage: "English" if ESL(stage) else "Science" if SCI(stage) else "Maths"
CKEY = lambda stage: 20 + LV(stage) if ESL(stage) else LV(stage) if SCI(stage) else 10 + stage   # content file stage number = islands world key


def work(stage, sec):
    d = f"/tmp/mv/{stage}{'g' if GR else ''}_{sec}"; os.makedirs(d, exist_ok=True); return d


def old_voice(stage, unit, sec):
    """Science 7–9 redesigned on the old narration: (old mp4 path, old captions) when the unit file lists the lesson in OLD, else None"""
    m = importlib.import_module(f"maths_video.{TAG(stage)}_u{unit:02d}")
    src = getattr(m, "OLD", {}).get(sec)
    if not src: return None
    if isinstance(src, tuple):   # (old voice file, its .srt): the original recording, read from OLD_TTS (default /tmp/old_tts)
        d = os.environ.get("OLD_TTS", "/tmp/old_tts"); blocks = open(os.path.join(d, src[1])).read().strip().split("\n\n")
        sec_of = lambda x: int(x[:2]) * 3600 + int(x[3:5]) * 60 + float(x[6:].replace(",", "."))
        return os.path.join(d, src[0]), [[sec_of(b.split("\n")[1][:12]), " ".join(b.split("\n")[2:]), sec_of(b.split("\n")[1][17:29])] for b in blocks]   # [start, text, end]
    meta = json.load(open(os.path.join(WEB, "content", f"stage{CKEY(stage)}-unit{unit:02d}.json")))
    return src, next(x for x in meta["sections"] if x["id"] == sec)["captions"]


def lesson(stage, unit, sec):
    m = importlib.import_module(f"maths_video.{TAG(stage)}_u{unit:02d}")
    meta = json.load(open(os.path.join(WEB, "content", f"stage{CKEY(stage)}-unit{unit:02d}.json")))
    s = next(x for x in meta["sections"] if x["id"] == sec)
    if sec in getattr(m, "QS", {}): s = dict(s, stops=[{"id": k} for k in m.QS[sec]])   # Science 7–9: the pause questions are written with the video (sci_apply.py puts them in the lesson)
    return m.VIDEOS[sec], s


GUIDE = {1: "Spike", 2: "Clawdia", 3: "Waddles", 4: "Polly", 5: "Zib", 6: "Turbo"}   # the Maths guide of each primary stage (web/islands.js GUIDE_FOR, world key 10 + stage)
EGUIDE = {1: "Puddle", 2: "Wally", 3: "Hop", 4: "Mango", 5: "Comet", 6: "Bao"}   # the English guide of each stage (web/islands.js GUIDE_FOR 22–26)
SGUIDE = {1: "Ranger Hoot", 2: "Captain Pearl", 3: "Kiko", 4: "Captain Shelly", 5: "Astro", 6: "Pip"}   # the Science guide of each primary world (web/islands.js THEMES)
# the guide's voice = the voice of its island clips (web/media/isles/s<key>), key = Science stage or 10 + Maths stage;
# speed: VoiceZuno speed that gives ~105 wpm (S1–2), ~115 (S3–4), ~125 (S5–6) over the whole recording, pauses included
VOICE = {1: ("XjGYkUkzth8BPs29fmcV", "elevenlabs"), 2: ("s757bb~minimax_209533299589186", "minimax"), 3: ("mdzEgLpu0FjTwYs5oot0", "elevenlabs"),
         4: ("ocZQ262SsZb9RIxcQBOj", "elevenlabs"), 5: ("2PcKQDwPdAJsnWVOpEhO", "elevenlabs"), 6: ("s757bb~minimax_299389034430530", "minimax"),
         11: ("s757bb~minimax_273587280617673", "minimax"), 12: ("s757bb~minimax_253001138888768", "minimax"), 13: ("loY1uopAz31XyhAEhNSa", "elevenlabs"),
         14: ("Nggzl2QAXh3OijoXD116", "elevenlabs"), 15: ("s757bb~minimax_209533299589203", "minimax"), 16: ("Ke48uAiVVsH3M4p3eph9", "elevenlabs"),
         21: ("XjGYkUkzth8BPs29fmcV", "elevenlabs"), 22: ("K0bIiKPgMpdKDTcUCgjq", "elevenlabs"), 23: ("tapn1QwocNXk3viVSowa", "elevenlabs"), 24: ("H8BjWxFjrzNszTO74noq", "elevenlabs"),
         25: ("s757bb~minimax_253001138888768", "minimax"), 26: ("CqSwFbfWKBt9DQkSW9UV", "elevenlabs"),
         7: ("Xb7hH8MSUJpSbSDYk0k2", "elevenlabs"), 8: ("Xb7hH8MSUJpSbSDYk0k2", "elevenlabs"), 9: ("Xb7hH8MSUJpSbSDYk0k2", "elevenlabs"),   # Lower Secondary Science: Alice too (user choice, 5 Dec)
         17: ("Xb7hH8MSUJpSbSDYk0k2", "elevenlabs"), 18: ("Xb7hH8MSUJpSbSDYk0k2", "elevenlabs"), 19: ("Xb7hH8MSUJpSbSDYk0k2", "elevenlabs"),   # Maths 7–9: Alice, the voice of their first videos (27–28 Nov)
         27: ("Xb7hH8MSUJpSbSDYk0k2", "elevenlabs"), 28: ("Xb7hH8MSUJpSbSDYk0k2", "elevenlabs"), 29: ("Xb7hH8MSUJpSbSDYk0k2", "elevenlabs")}   # Lower Secondary English: Alice (user choice, 2 Dec)   # English guides matched to web/media/isles/s22-s26 by pitch and timbre (/tmp/q/vmatch.py): closest timbre among voices of similar pitch (real speech samples): Wally Teen Boy pitch +4, Hop Sparkles for Kids, Mango Myriam, Comet Sweet Girl pitch +1, Bao Belle B
# (VoiceZuno speed, extra slow-down after download): talking pace ~145 wpm S1–2, ~155 S3–4, ~165 S5–6 (pauses not counted)
SPEED = {21: (0.72, 1), 22: (0.85, 1), 1: (0.75, 1), 2: (0.73, 1), 3: (0.7, 0.88), 4: (0.8, 1), 5: (1.2, 1), 6: (0.8, 1), 7: (0.95, 1), 8: (0.95, 1), 9: (0.95, 1), 17: (0.95, 1), 18: (0.95, 1), 19: (0.95, 1)}
KEY = lambda stage: CKEY(stage) if ESL(stage) else LV(stage) if SCI(stage) else 10 + stage
MINIMAX = lambda stage: VOICE[KEY(stage)][1] == "minimax"   # MiniMax pause tag <#s#>, ElevenLabs <break>
assert len(VOICE) == 27 and not MINIMAX(101) and MINIMAX(102) and MINIMAX(1)   # Science S1 ElevenLabs, S2 MiniMax, Maths S1 MiniMax


SAY_SYM = [("10⁻", "10 to the power minus "), ("²", " squared"), ("³", " cubed"), ("×", " times "), ("÷", " divided by "), ("≈", " is about "), ("≠", " is not equal to "), ("≤", " is at most "), ("≥", " is at least "),
           ("<", " less than "), (">", " greater than "), ("=", " equals "), ("−", " minus "), ("–", " to "), ("+", " plus "), ("%", " percent"), ("½", " a half"), ("°", " degrees"), ("π", " pi"), ("/", " or ")]
ROAD = {"Maths": "We will start with a puzzle, learn the method step by step, try some questions together, and finish with the key points to remember.",
        "Science": "We will start with something you can see happen, use a model to explain it, test the idea in a new situation, and finish with the key points to remember."}


def goal(stage, unit, sec):
    """7–9 Maths and Science: the lesson's learning objective from its unit file, for the spoken introduction (None for ESL and primary)"""
    if LV(stage) <= 6 or ESL(stage): return None
    f = os.path.join(WEB, "content", f"stage{LV(stage) if SCI(stage) else 10 + LV(stage)}-unit{unit:02d}.json")
    o = next((o["t"].strip() for o in json.load(open(f)).get("objectives", {}).values() if o.get("sec") == sec), None) if os.path.exists(f) else None
    return o and (o if o[-1] in ".!?" else o + ".")


def goal_phrase(g):
    """'Add and subtract …' → 'learn to add and subtract …'; 'Know squares …' → 'learn squares …'"""
    w = g.split(" ", 1); v = w[0].lower() if w[0][1:2].islower() else w[0]; rest = " " + w[1] if len(w) > 1 else ""
    return ("learn" + rest) if v in ("know", "learn") else "learn to " + v + rest


def goal_say(g):
    g = goal_phrase(g)
    for k, v in SAY_SYM: g = g.replace(k, v)
    return re.sub(r"\s+", " ", g).replace(" .", ".").replace(" ,", ",").strip()


def paragraphs(stage, unit, sec):
    scenes, s = lesson(stage, unit, sec)
    if LV(stage) <= 6:   # primary: every video opens with the same praise line, spoken by the stage's guide
        intro = f"You are a shining star! I'm {(EGUIDE if ESL(stage) else SGUIDE if SCI(stage) else GUIDE)[LV(stage)]}. Stage {LV(stage)} {SUBJ(stage)}. {"Starter" if sec.endswith(".0") else "Lesson " + sec}: {s['title'].replace('×', ' times')}{'' if s['title'][-1] in '?!.' else '.'}"
        outro = f"Well done, shining star! Now practice {"the Starter" if sec.endswith(".0") else "lesson " + sec} on Camday."
    else:
        intro = f"Welcome to Camday. Stage {LV(stage)} {SUBJ(stage)}. Lesson {sec}: {s['title']}{'' if s['title'][-1] in '?!.' else '.'}"
        g = goal(stage, unit, sec)
        if g: intro += f" In this lesson, you will {goal_say(g)} {ROAD['Science' if SCI(stage) else 'Maths']}"   # a short spoken introduction: the goal, then the plan
        outro = f"Great work! Now practice lesson {sec} on Camday."
    says = [st["say"] for sc in scenes for st in sc["steps"]]
    old = old_voice(stage, unit, sec)
    if old:   # the old recording: its opening words are the spoken introduction; no new voice is added, so the closing card is silent
        full, first = " ".join(c[1] for c in old[1]), next(x for x in says if x)
        if not os.path.exists(intro_file(stage, sec)): intro = full[:_norm_find(full, first)].strip()   # else: the Alice introduction the lesson had before (user, 11 Dec: the opening had no sound)
        outro = ""
    return [intro] + says + [outro]


def intro_file(stage, sec):
    """the spoken introduction (Alice) of an old-voice lesson, if one was made: OLD_TTS/intro/<tag>_<sec>.mp3"""
    return os.path.join(os.environ.get("OLD_TTS", "/tmp/old_tts"), "intro", f"{TAG(stage)}_{sec}.mp3")


def _norm(x): return re.sub(r"[^a-z0-9]", "", x.lower())


def _norm_find(full, part):
    """character index in full where part starts, ignoring case, spaces and punctuation"""
    n, k = _norm(part), 0
    idx = [i for i, ch in enumerate(full) if re.match(r"[A-Za-z0-9]", ch)]
    j = _norm(full).find(n); assert j >= 0, part[:80]
    return idx[j]


def cmd_text(stage, unit, sec):
    p = paragraphs(stage, unit, sec); d = work(stage, sec)
    open(os.path.join(d, "narration.txt"), "w").write("\n\n".join(p))
    open(os.path.join(d, "narration1.txt"), "w").write(("\n\n<#1.5#>\n\n" if MINIMAX(stage) else BREAK).join(p))   # one recording: `audio1` cuts it at the breaks
    print(f"{len(p)} paragraphs, {sum(map(len, p))} characters → {d}/narration.txt · voice {VOICE[KEY(stage)]}")


BREAK = '\n\n<break time="1.5s" />\n\n'


def cmd_audio1(stage, unit, sec, url):
    """One recording of narration1.txt, cut into one clip per paragraph at the long silences (the breaks)."""
    p = paragraphs(stage, unit, sec); d = work(stage, sec); whole = os.path.join(d, "whole.mp3")
    subprocess.run(["curl", "-sS", "-f", "--retry", "5", "--retry-all-errors", "-o", whole, url], check=True)
    tempo = SPEED.get(KEY(stage), (1, 1))[1]
    if tempo != 1 and url.startswith("http"):   # the voice is still too quick at VoiceZuno's slowest speed: stretch it, pitch kept (a local whole.mp3 is already stretched)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", whole, "-af", f"rubberband=tempo={tempo}", whole + ".mp3"], check=True); os.replace(whole + ".mp3", whole)
    total = len(pcm(whole)) / 2 / RATE
    for d_min in (1.0, 0.6):   # the voice sometimes shortens a break: then look at shorter silences too
        log = subprocess.run(["ffmpeg", "-i", whole, "-af", f"silencedetect=noise=-40dB:d={d_min}", "-f", "null", "-"], capture_output=True, text=True).stderr
        gaps = list(zip(map(float, re.findall(r"silence_start: ([\d.]+)", log)), map(float, re.findall(r"silence_end: ([\d.]+)", log))))
        gaps = [g for g in gaps if g[0] > 0.2 and g[1] < total - 0.2]
        if len(gaps) >= len(p) - 1: break
    assert len(gaps) >= len(p) - 1, f"{len(p)} paragraphs but {len(gaps)} long silences: use split=paragraph + `audio` for this lesson"
    gaps = sorted(sorted(gaps, key=lambda g: g[0] - g[1])[:len(p) - 1])   # the breaks are the longest silences; a slow pause inside a sentence is shorter
    cuts = [0] + [x for g in gaps for x in g] + [total]
    rates = sorted(len(t) / (cuts[2 * i + 1] - cuts[2 * i]) for i, t in enumerate(p) if len(t) >= 40); mid = rates[len(rates) // 2]
    for i, text in enumerate(p):
        a, b = max(0, cuts[2 * i] - 0.08), cuts[2 * i + 1] + 0.12
        assert len(text) < 8 or 2 < len(text) / (b - a) < 30, f"paragraph {i} is {b - a:.1f}s for {len(text)} characters – a cut is in the wrong place"
        assert os.environ.get('PACE_OK') or len(text) < 40 or i in (0, len(p) - 1) or 0.6 < len(text) / (cuts[2 * i + 1] - cuts[2 * i]) / mid < 1.6, f"paragraph {i} reads at an odd pace – a cut is in the wrong place"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", whole, "-ss", str(a), "-to", str(b), "-ac", "1", "-ar", str(RATE), os.path.join(d, f"p{i:03d}.wav")], check=True)
    print("cut into", len(p), "clips")


def pcm(path):
    """decode any audio file to mono 16-bit PCM at RATE"""
    return subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(RATE), "-"], capture_output=True, check=True).stdout


def cmd_audio(stage, unit, sec, urls):
    p = paragraphs(stage, unit, sec); d = work(stage, sec)
    assert len(urls) == len(p), f"need {len(p)} audio links, got {len(urls)}"
    for i, u in enumerate(urls):
        subprocess.run(["curl", "-sS", "-f", "--retry", "5", "--retry-all-errors", "-o", os.path.join(d, f"p{i:03d}.mp3"), u], check=True)
    print("downloaded", len(urls), "files")


def cmd_oldaudio(stage, unit, sec):
    """cut the old recording into one clip per paragraph at its caption times; every caption is used once, in order.
    A paragraph with no words (a new pause question that is not spoken) gets a short silence; so does the silent closing card."""
    src, caps = old_voice(stage, unit, sec); p = paragraphs(stage, unit, sec); d = work(stage, sec)
    whole = os.path.join(d, "old.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(WEB, src), "-vn", "-ac", "1", "-ar", str(RATE), whole], check=True)
    pc = pcm(whole); total = len(pc) / 2 / RATE; cn = [_norm(c[1]) for c in caps]; k = 0
    # an old .srt drifts from its recording (S8 1.1: 1.5 s by the end). The recording has a long pause (~1.2 s) wherever the .srt has a gap
    # between lines: those pauses pin the .srt to the sound, times in between are stretched to fit, and each cut then goes to the
    # nearest real pause. A cut inside speech leaves a silence in the middle of a step (user, 11 Dec: "the sound drops").
    log = subprocess.run(["ffmpeg", "-i", whole, "-af", "silencedetect=noise=-40dB:d=0.15", "-f", "null", "-"], capture_output=True, text=True).stderr
    gaps = list(zip(map(float, re.findall(r"silence_start: ([\d.]+)", log)), map(float, re.findall(r"silence_end: ([\d.]+)", log))))
    ends = [c[2] if len(c) > 2 else None for c in caps]; pins, drift = [(0.0, 0.0)], 0.0
    for q in range(1, len(caps)):
        if ends[q - 1] is None or caps[q][0] - ends[q - 1] < 0.5: continue   # the .srt has no gap here
        near = [g for g in gaps if g[1] - g[0] > 0.8 and abs(g[1] - (caps[q][0] + drift)) < 3]
        if near: g = min(near, key=lambda g: abs(g[1] - (caps[q][0] + drift))); drift = g[1] - caps[q][0]; pins.append((caps[q][0], g[1]))
    def warp(t):
        for (a0, b0), (a1, b1) in zip(pins, pins[1:]):
            if a0 <= t <= a1: return b0 + (t - a0) * (b1 - b0) / (a1 - a0)
        return t + pins[-1][1] - pins[-1][0]
    def snap(t):
        w = warp(t); near = [g for g in gaps if g[0] - 0.6 < w < g[1] + 0.6]
        return min(near, key=lambda g: abs(g[1] - w))[1] - 0.05 if near else w
    for i, text in enumerate(p):
        f = os.path.join(d, f"p{i:03d}.wav")
        for e in (".mp3",):
            if os.path.exists(f[:-4] + e): os.remove(f[:-4] + e)
        if not _norm(text):
            _wav(f, bytes(int(1.2 * RATE) * 2)); continue
        if i == 0 and os.path.exists(intro_file(stage, sec)):   # the Alice introduction replaces the old opening words: skip their captions
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", intro_file(stage, sec), "-ac", "1", "-ar", str(RATE), f], check=True)
            full = " ".join(c[1] for c in caps); n, acc = _norm(full[:_norm_find(full, p[1] if _norm(p[1]) else next(x for x in p[1:] if _norm(x)))]), ""
            while len(acc) < len(n): acc += cn[k]; k += 1
            assert acc == n, f"the old opening words end inside a caption: {n!r} vs {acc!r}"
            continue
        n, acc, j = _norm(text), "", k
        while j < len(caps) and len(acc) < len(n): acc += cn[j]; j += 1
        assert acc == n, f"paragraph {i} does not match captions {k}–{j - 1}: {text[:70]!r} vs {' '.join(c[1] for c in caps[k:j])[:70]!r}"
        a, b = (max(0, snap(caps[k][0])) if k else max(0, caps[0][0] - 0.05)), (snap(caps[j][0]) if j < len(caps) else total)
        clip = pc[int(a * RATE) * 2:int(b * RATE) * 2]
        v = [abs(int.from_bytes(clip[q:q + 2], "little", signed=True)) for q in range(0, len(clip), 2)]
        end = next((q for q in range(len(v) - 1, -1, -1) if v[q] > 600), len(v) - 1)   # trim the silence after the words
        _wav(f, clip[:min(len(clip), (end + int(0.12 * RATE)) * 2)]); k = j
    assert k == len(caps), f"{len(caps) - k} captions at the end are not used by any paragraph"
    print("cut into", len(p), "clips from", src)


def _wav(f, data):
    with wave.open(f, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(data)


REPIC_AT = {}


def repic_clips(stage, unit, sec, scenes, d):
    """REPIC=<published mp4>: the narration clips cut back out of the published video, at the times its captions give.
    Each paragraph's length is the gap to the next one minus the pause the build put after it; the result is checked by
    rebuilding the captions (timeline) against the published ones (cmd_render). audio.wav becomes the published sound."""
    src = os.environ["REPIC"]; full = os.path.join(d, "audio.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-ac", "1", "-ar", str(RATE), "-c:a", "pcm_s16le", full], check=True)
    raw = pcm(full); total = len(raw) / 2 / RATE
    caps = json.load(open(os.path.join(WEB, "media", "mv", "index.json")))[TAG(stage) if ESL(stage) or SCI(stage) else str(stage)][sec]["captions"]
    paras = paragraphs(stage, unit, sec); steps = [st for sc in scenes for st in sc["steps"]]
    n = lambda text: max(1, len([p for p in re.split(r"(?<![ap]\.m\.)(?<=[.!?])\s+", text.strip()) if p]))
    starts, i = [], 0
    for k, p in enumerate(paras[:-1]): starts.append(caps[i][0]); i += n(p if k == 0 else steps[k - 1]["say"])
    outro = caps[-1][0] if paras[-1] else None
    gap = lambda k: (PAUSE_GAP if steps[k - 1].get("pause") else GAP) + steps[k - 1].get("wait", 0)
    dur = [0.0] * len(paras)
    for k in range(1, len(paras) - 1): dur[k] = (starts[k + 1] if k + 1 < len(starts) else outro) - starts[k] - gap(k)
    floor = 4.2 if LV(stage) <= 6 else 7.5
    p0 = [p for p in re.split(r"(?<![ap]\.m\.)(?<=[.!?])\s+", paras[0].strip()) if p]
    # the intro's own length from how its sentences were spread; where the next paragraph starts is taken as published (older builds spaced the intro differently)
    dur[0] = (caps[1][0] - caps[0][0]) * sum(map(len, p0)) / len(p0[0]) if len(p0) > 1 else starts[1] - 1.9
    REPIC_AT["intro_end"] = starts[1] - 0.3
    dur[-1] = total - (1.2 if LV(stage) <= 6 else 2.5) - 0.4 - outro
    assert min(dur) > 0, ("narration lengths from the captions do not add up", dur)
    at = [0.6] + starts[1:] + [outro]
    return [raw[int(t * RATE) * 2: int(t * RATE) * 2 + int(x * RATE) * 2] for t, x in zip(at, dur)]


def timeline(stage, unit, sec):
    """seconds for every step from the real audio lengths; returns spec + the audio pieces in order"""
    scenes, s = lesson(stage, unit, sec); d = work(stage, sec)
    if os.environ.get("REPIC"): clips = repic_clips(stage, unit, sec, scenes, d)   # new pictures on the published narration (Visual Library)
    else: clips = [pcm(next(f for f in (os.path.join(d, f"p{i:03d}{e}") for e in (".wav", ".mp3")) if os.path.exists(f))) for i in range(len(paragraphs(stage, unit, sec)))]
    dur = [len(c) / 2 / RATE for c in clips]
    pieces, t = [], 0.6
    def put(i, gap):
        nonlocal t
        pieces.append((t, clips[i])); start = t; t += dur[i] + gap; return start
    put(0, 0.2); caps = split_caption(paragraphs(stage, unit, sec)[0], 0.6, dur[0]); intro_end = REPIC_AT.get("intro_end") or max(4.2 if LV(stage) <= 6 else 7.5, t + 0.8); t = intro_end + 0.3   # 7–9: time to read the chapter list
    k, stops, out = 1, {}, []
    for sc in scenes:
        steps = []
        for st in sc["steps"]:
            last = st is sc["steps"][-1]; rest = (REST[1] if last else REST[0]) if SCI(stage) and LV(stage) >= 7 else 0
            start = put(k, (PAUSE_GAP if st.get("pause") else GAP) + st.get("wait", 0) + rest)   # wait: thinking time after a question
            caps += split_caption(st["say"], start, dur[k])
            if st.get("pause"): stops[st["pause"]] = round(start + dur[k] + 0.35, 2)
            vis = [a for a in st.get("do", []) if a.get("a") in ("text", "big", "math", "emoji", "fig", "table", "tf", "clk", "pie", "poly", "bal")]
            for a in st.get("do", []):
                if LV(stage) <= 6 and len(vis) > 1 and a in vis and "at" not in a and "on" not in a and a.get("html"):   # several things on one line: each comes in with its words
                    w = next((w for w in re.findall(r"[A-Za-z']{4,}|\d+", re.sub(r"<[^>]+>|\*\*", "", a["html"])) if re.search(r"\b" + re.escape(w.lower()) + r"\b", st["say"].lower())), None)
                    if w: a["on"] = w
                sync(a, st["say"], dur[k])
                if "span" in a: a["dur"] = round(max(0.5, dur[k] * a.pop("span") - a.get("at", 0.15)), 2)   # span=1: lasts as long as the sentence
            steps.append(dict(st, start=round(start, 3), dur=dur[k])); k += 1
        for a, b in zip(steps, steps[1:]): a["next"] = b["start"]
        out.append(dict(sc, steps=steps, start=steps[0]["start"] - 0.25, end=steps[-1]["start"] + steps[-1]["dur"] + (PAUSE_GAP if steps[-1].get("pause") else GAP) + (REST[1] if SCI(stage) and LV(stage) >= 7 else 0)))   # a closing pause card stays until the video stops on it
    for sc in out:   # thermometer moves are written as [step number in the scene, value]: turn them into seconds
        for st in sc["steps"]:
            for a in st.get("do", []):
                if a.get("a") == "therm":
                    t0 = st["start"] + a.get("at", 0.15)
                    a["seq"] = [[round(sc["steps"][j]["start"] + 0.2 - t0, 3) if j else 0, v] for j, v in a["seq"]]
    outro_start = t; put(k, 0.4); total = round(t + (1.2 if LV(stage) <= 6 else 2.5), 2)
    if paragraphs(stage, unit, sec)[-1]: caps.append([round(outro_start, 2), paragraphs(stage, unit, sec)[-1]])
    spec = dict(stageLabel=f"Stage {LV(stage)} {'Mathematics' if SUBJ(stage) == 'Maths' else SUBJ(stage)}", lessonId=sec, lessonTitle=s["title"], introEnd=intro_end, outroStart=outro_start - 0.3,
                total=total, scenes=out, guide=CKEY(stage) if LV(stage) <= 6 else None, pointer=LV(stage) <= 6, talk=[[round(t0, 3), loudness(c)] for t0, c in pieces] if LV(stage) <= 6 else [],
                hello="You are a shining star! ⭐" if LV(stage) <= 6 else None, caps=caps, goal=goal(stage, unit, sec) and goal_phrase(goal(stage, unit, sec)), goalAt=next((c[0] for c in caps if c[1].startswith("In this lesson")), None), tocAt=next((c[0] for c in caps if c[1].startswith("We will start")), None), toc=[sc["title"] for sc in out] if LV(stage) > 6 else None, bye="Well done, shining star!" if LV(stage) <= 6 else None, logo="file://" + os.path.join(WEB, "camday_logo.svg"), icon="file://" + os.path.join(WEB, "camday_icon.svg"))
    return spec, pieces, caps, stops, s


def sync(a, say, dur):
    """on="word": the action starts when that word is said; each=[words]: one item per word (counting); times are
    estimated from the word's place in the sentence (the voice reads at an even pace)"""
    low, frac = say.lower(), lambda i: round(dur * i / len(say), 2)
    def find(w, i=0):
        m = re.compile(r"(?<![\w])" + re.escape(w.lower()) + r"(?![\w])").search(low, i)
        assert m, (w, say); return m.start()
    if "on" in a: a["at"] = max(0.15, frac(find(a["on"])) - 0.1)
    if "each" in a:
        i, seq = find(a["on"]) if "on" in a else 0, []
        for w in a["each"]:
            i = find(w, i); seq.append(max(0, round(frac(i) - a.get("at", 0.15), 2))); i += len(w)
        a["seq"] = seq


def music(level, secs):
    """the world's background music (web/islands.js Music, the same tune the learner hears on the map), rendered offline as PCM at RATE"""
    from playwright.sync_api import sync_playwright
    import base64
    f = f"/tmp/mv/music_{level}_{int(secs)}.pcm"
    if os.path.exists(f): return open(f, "rb").read()
    hp = f"/tmp/mv/music_{os.getpid()}.html"   # one page per process: parallel renders must not swap lengths
    open(hp, "w").write(f"<script>window.__t=0;window.setInterval=(f,ms)=>{{window.__ms=ms;return 0}};class Fake extends OfflineAudioContext{{constructor(){{super(1,{RATE}*{int(secs)},{RATE});window.__oac=this}}resume(){{}}suspend(){{}}get currentTime(){{return window.__t}}}};window.AudioContext=Fake;window.Core={{IS_MATHS:true}};</script><script src='file://{os.path.join(WEB, 'islands.js')}'></script>")
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(); pg.goto("file://" + hp)
        b64 = pg.evaluate(f"""(async () => {{ const M = Islands.music; M.use({level}); M.start(); const step = window.__ms / 1000;
            for (let t = step; t < {secs}; t += step) {{ window.__t = t; M.start(); }}
            const d = (await window.__oac.startRendering()).getChannelData(0), o = new Int16Array(d.length);
            for (let i = 0; i < d.length; i++) o[i] = Math.max(-1, Math.min(1, d[i])) * 32767;
            let s = ''; const u = new Uint8Array(o.buffer); for (let i = 0; i < u.length; i += 8192) s += String.fromCharCode.apply(null, u.subarray(i, i + 8192)); return btoa(s); }})()""")
        br.close()
    raw = base64.b64decode(b64); open(f + f".{os.getpid()}", "wb").write(raw); os.replace(f + f".{os.getpid()}", f)   # atomic: parallel renders read this cache
    return raw


def mix_music(voice, level):
    """music under the voice: about −42 dB, barely heard, ducked to a fifth while the guide speaks, faded in and out"""
    import numpy as np
    v = np.frombuffer(bytes(voice), np.int16).astype(np.float32); n = len(v)
    m = np.frombuffer(music(level, n / RATE + 1), np.int16).astype(np.float32)[:n]
    m *= 0.008 * 32767 / max(1, np.sqrt(np.mean(m ** 2)))
    hop = RATE // 10; talk = np.array([np.abs(v[i:i + hop]).max() > 800 for i in range(0, n, hop)], np.float32)
    talk = np.convolve(talk, np.ones(8) / 8, "same").clip(0, 1)   # hold the duck a little before and after each sentence
    g = 1 - 0.8 * np.repeat(talk, hop)[:n]; fade = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (2 * RATE))
    return np.clip(v + m * g * fade, -32767, 32767).astype(np.int16).tobytes()


def loudness(c):
    """mouth opening per video frame (0–1) from the voice's loudness"""
    import array, math
    a = array.array("h", c); n = RATE // FPS
    v = [math.sqrt(sum(x * x for x in a[i:i + n]) / n) for i in range(0, len(a) - n + 1, n)] or [0]
    top = sorted(v)[int(len(v) * 0.95)] or 1
    return [round(min(1, max(0, (x / top - 0.08) / 0.92)) ** 0.6, 2) for x in v]


def split_caption(text, start, dur):
    """one caption per sentence, timed by its share of the characters"""
    parts = [p for p in re.split(r"(?<![ap]\.m\.)(?<=[.!?])\s+", text.strip()) if p]   # "a.m." and "p.m." do not end a sentence
    if not parts: return []
    tot, out, t = sum(map(len, parts)), [], start
    for p in parts:
        out.append([round(t, 2), p]); t += dur * len(p) / tot
    return out


def page(spec):
    kx = os.path.join(WEB, "vendor", "katex"); here = os.path.dirname(os.path.abspath(__file__))
    return (f"<!DOCTYPE html><html><head><meta charset='utf-8'><link rel='stylesheet' href='file://{kx}/katex.min.css'>"
            f"<link rel='stylesheet' href='file://{here}/engine.css'></head><body><div id='stage'></div>"
            f"<script>window.AtomicTheme=null;window.Core={{IS_MATHS:true}};</script>"
            + "".join(f"<script src='file://{os.path.join(WEB, f)}'></script>" for f in FIGS)
            + (f"<script src='file://{os.path.join(WEB, 'islands.js')}'></script>" if spec.get("guide") else "")
            + f"<script src='file://{kx}/katex.min.js'></script><script src='file://{here}/engine.js'></script>"
            f"<script>window.N=buildVideo({json.dumps(spec)});</script></body></html>")


def write_audio(stage, spec, pieces, d):
    """audio.wav: every clip at its exact start, silence between, music under it for stages 1–6"""
    n = int(spec["total"] * RATE); buf = bytearray(n * 2)
    for t, c in pieces:
        o = int(t * RATE) * 2; buf[o:o + len(c)] = c[:len(buf) - o]
    if LV(stage) <= 6: buf = mix_music(buf, LV(stage))
    with wave.open(os.path.join(d, "audio.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(bytes(buf))


def cmd_remix(stage, unit, sec):
    """new sound on a rendered mp4 (the picture is copied, not re-rendered); refuses if the script's timing no longer matches the video"""
    spec, pieces, *_ = timeline(stage, unit, sec); d = work(stage, sec)
    mp4 = os.path.join(WEB, "media", "mv", TAG(stage), sec.replace(".", "-") + ".mp4")
    real = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout)
    assert abs(real - spec["total"]) < 0.3, f"{mp4} is {real:.2f}s but the script now gives {spec['total']:.2f}s: render it again"
    write_audio(stage, spec, pieces, d); tmp = mp4 + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-i", os.path.join(d, "audio.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, mp4); print("remixed", mp4)


def shoot(pg, stage_el, i0, i1, out):
    """photograph frames i0 … i1-1 into the ffmpeg pipe `out`; returns how many were really photographed"""
    shot = None; fresh = 0; gb = pg.evaluate("(g => g && (r => [r.x, r.y, r.width, r.height])(g.getBoundingClientRect()))(document.querySelector('.guide'))")
    for i in range(i0, i1):   # a still picture is photographed twice a second, not 25 times: ~3× faster renders
        if shot is None or i % 12 == 0 or os.environ.get("EVERY_FRAME") or pg.evaluate(f"busy({i / FPS})"):
            pg.evaluate(f"seek({i / FPS})"); shot = stage_el.screenshot(type="jpeg", quality=97); fresh += 1; full = None
        elif gb and pg.evaluate(f"gbusy({i / FPS})"):   # only the talking guide moves: photograph its corner and paste it on the last frame
            from PIL import Image; import io
            pg.evaluate(f"seek({i / FPS})"); full = full or Image.open(io.BytesIO(shot)).convert("RGB")
            part = Image.open(io.BytesIO(pg.screenshot(type="png", clip=dict(x=gb[0], y=gb[1], width=gb[2], height=gb[3]))))
            frame = full.copy(); frame.paste(part.convert("RGB"), (round(gb[0] * 1.5), round(gb[1] * 1.5))); b = io.BytesIO(); frame.save(b, "JPEG", quality=95)
            out.write(b.getvalue()); continue
        out.write(shot)
    return fresh


ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p"]
scene_cuts = lambda spec: [round(sc["start"] * FPS) for sc in spec["scenes"]]   # frame where each scene starts: a key frame, so one scene can be rendered again and spliced in


def review(spec):
    """for each pause, where "Watch again" starts: the start of its scene (of the scene before, if the pause opens its scene)"""
    sc, out = spec["scenes"], {}
    for i, c in enumerate(sc):
        for j, st in enumerate(c["steps"]):
            if st.get("pause"): out[st["pause"]] = round(max(0, sc[i - 1 if j == 0 and i else i]["start"]), 2)
    return out


def cmd_scene(stage, unit, sec, n):
    """render scene n (0 = the first) again and put it into the finished mp4 in place of the old one: for changes to pictures only
    (same narration, same timing); only that scene is photographed again, the rest is copied frame for frame"""
    from playwright.sync_api import sync_playwright
    spec, *_ = timeline(stage, unit, sec); d = work(stage, sec)
    mp4 = os.path.join(WEB, "media", "mv", TAG(stage), sec.replace(".", "-") + ".mp4")
    probe = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    real = probe(mp4); assert abs(real - spec["total"]) < 0.3, f"{mp4} is {real:.2f}s but the script now gives {spec['total']:.2f}s: render the whole video again"
    cuts = scene_cuts(spec) + [int(real * FPS)]; f0, f1 = cuts[n], cuts[n + 1]
    hp = os.path.join(d, "page.html"); open(hp, "w").write(page(spec)); part = os.path.join(d, "part.mp4")
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5)
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.goto("file://" + hp); pg.wait_for_timeout(800)
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-", *ENC, part], stdin=subprocess.PIPE)
        shoot(pg, pg.query_selector("#stage"), f0, f1, ff.stdin); ff.stdin.close(); ff.wait(); br.close(); assert not errs, errs
    run = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
    pieces = []   # exact frames: the old video before and after the scene (re-encoded one at a time, so nothing waits in memory), the new scene between
    if f0: run("-i", mp4, "-an", "-vf", f"trim=end_frame={f0},setpts=PTS-STARTPTS", *ENC, os.path.join(d, "a.mp4")); pieces.append("a.mp4")
    pieces.append("part.mp4")
    if f1 < cuts[-1]: run("-ss", f"{max(0, f1 / FPS - 2):.3f}", "-i", mp4, "-an", "-vf", f"trim=start={min(2, f1 / FPS):.3f},setpts=PTS-STARTPTS", *ENC, os.path.join(d, "c.mp4")); pieces.append("c.mp4")
    open(os.path.join(d, "cat.txt"), "w").write("".join(f"file '{x}'\n" for x in pieces))
    tmp = mp4 + ".tmp.mp4"
    run("-f", "concat", "-safe", "0", "-i", os.path.join(d, "cat.txt"), "-i", mp4, "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", tmp)
    nf = lambda f: int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    assert nf(tmp) == nf(mp4), f"the new video has {nf(tmp)} frames, the old one {nf(mp4)}"
    os.replace(tmp, mp4); idx_p = os.path.join(WEB, "media", "mv", "index.json")
    with open("/tmp/mv/index.lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX); idx = json.load(open(idx_p)); e = idx[TAG(stage)][sec]
        e["src"] = e["src"].split("?")[0] + f"?v={os.path.getsize(mp4)}"; e["up"] = False; json.dump(idx, open(idx_p, "w"), ensure_ascii=False, indent=1)
    print(f"scene {n} ({spec['scenes'][n]['title']}) rendered again: frames {f0}–{f1}")


def cmd_reintro(stage, unit, sec):
    """a new spoken introduction on a finished video: only the opening card is photographed again; the lesson after it is copied
    frame for frame from the published mp4, later by the change in the introduction's length (minutes, not a full render); only the
    progress bar (engine.css .prog: 8 px yellow at the bottom) is drawn again, longer, as the lesson is now longer"""
    from playwright.sync_api import sync_playwright
    spec, pieces, caps, stops, s = timeline(stage, unit, sec); d = work(stage, sec)
    e = json.load(open(os.path.join(WEB, "media", "mv", "index.json")))[TAG(stage)][sec]; old = os.path.join(WEB, e["src"].split("?")[0])
    keys = [float(x.strip(",")) for x in subprocess.run(["ffprobe", "-v", "error", "-skip_frame", "nokey", "-select_streams", "v", "-show_entries", "frame=pts_time",
                                             "-of", "csv=p=0", old], capture_output=True, text=True).stdout.split()]
    f_old = round(min(keys, key=lambda k: abs(k - e["chapters"][0][0])) * FPS); f_new = scene_cuts(spec)[0]; shift = (f_new - f_old) / FPS
    new = [[round(sc["start"], 2), sc["title"]] for sc in spec["scenes"]]
    assert [c[1] for c in new] == [c[1] for c in e["chapters"]] and all(abs(n[0] - o[0] - shift) < 0.05 for n, o in zip(new, e["chapters"])), ("the lesson after the introduction changed: render it in full", shift, new[:3], e["chapters"][:3])
    run = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
    hp = os.path.join(d, "page.html"); open(hp, "w").write(page(spec))
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5)
        errs = []; pg.on("pageerror", lambda x: errs.append(str(x))); pg.goto("file://" + hp); pg.wait_for_timeout(800)
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-", *ENC, os.path.join(d, "a.mp4")], stdin=subprocess.PIPE)
        shoot(pg, pg.query_selector("#stage"), 0, f_new, ff.stdin); ff.stdin.close(); ff.wait(); br.close(); assert not errs, errs
    run("-i", old, "-filter_complex", f"[0:v]trim=start_frame={f_old},setpts=PTS-STARTPTS[v];color=c=0xFFD84D:s=1920x12:r={FPS}[b];"
        f"[v][b]overlay=x='-w+W*(t+{f_new / FPS})/{spec['total']}':y=H-12:eval=frame:shortest=1", "-an", *ENC, *(["-force_key_frames", ",".join(f"{(f - f_new) / FPS:.3f}" for f in scene_cuts(spec)[1:])] if len(spec["scenes"]) > 1 else []), os.path.join(d, "c.mp4"))
    open(os.path.join(d, "cat.txt"), "w").write("file 'a.mp4'\nfile 'c.mp4'\n"); write_audio(stage, spec, pieces, d)
    mp4 = os.path.join(WEB, "media", "mv", TAG(stage), sec.replace(".", "-") + ".mp4"); tmp = mp4 + ".tmp.mp4"
    run("-f", "concat", "-safe", "0", "-i", os.path.join(d, "cat.txt"), "-i", os.path.join(d, "audio.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart", tmp)
    real = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", tmp], capture_output=True, text=True).stdout)
    assert abs(real - spec["total"]) < 0.3, (real, spec["total"]); os.replace(tmp, mp4)
    if os.path.abspath(os.path.join(WEB, e["poster"])) != os.path.abspath(mp4[:-4] + "_poster.jpg"): shutil.copy(os.path.join(WEB, e["poster"]), mp4[:-4] + "_poster.jpg")   # the poster is a frame of the lesson, which has not changed
    publish(stage, unit, sec, spec, caps, stops, mp4); print(f"new introduction: {shift:+.2f}s")


def cmd_render(stage, unit, sec, preview=None):
    from playwright.sync_api import sync_playwright
    spec, pieces, caps, stops, s = timeline(stage, unit, sec); d = work(stage, sec)
    missing = [x["id"] for x in s["stops"] if x["id"] not in stops]
    assert GR or not missing, f"every check question needs a pause step: {missing}"
    if os.environ.get("REPIC"):   # same narration as the published video: its captions must come out the same, to the frame
        old = json.load(open(os.path.join(WEB, "media", "mv", "index.json")))[TAG(stage) if ESL(stage) or SCI(stage) else str(stage)][sec]["captions"]
        bad = [(a, b) for a, b in zip(old, caps) if a[1] != b[1] or abs(a[0] - b[0]) > 0.05]
        assert len(old) == len(caps) and not bad, ("timing does not match the published video", len(old), len(caps), bad[:3])
    else: write_audio(stage, spec, pieces, d)
    hp = os.path.join(d, "page.html"); open(hp, "w").write(page(spec))
    out_dir = os.path.join(WEB, "media", "mv", TAG(stage)); os.makedirs(out_dir, exist_ok=True)
    base = sec.replace(".", "-"); mp4 = os.path.join(out_dir, base + ".mp4") if not preview else os.path.join(d, "preview.mp4")
    frames = int(spec["total"] * FPS) if not preview else int(preview * FPS)
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5)   # 1920×1080 frames
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file://" + hp); pg.wait_for_timeout(800)
        assert not errs, errs
        miss = pg.evaluate("window.CamSym ? CamSym.missing() : []")   # a picture CamDay has not drawn yet: say what to draw, do not let an emoji font fill it
        if miss and os.environ.get("CAMDAY_STRICT"): raise SystemExit("CamDay drawing needed for: " + " ".join(miss))
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-", "-i", os.path.join(d, "audio.wav"),
                               *ENC, "-force_key_frames", ",".join(f"{f / FPS:.3f}" for f in scene_cuts(spec)), "-c:a", "aac", "-b:a", "96k",
                               "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
        stage_el = pg.query_selector("#stage")
        fresh = shoot(pg, stage_el, 0, frames, ff.stdin)
        print(f"{fresh} of {frames} frames photographed")
        pg.evaluate(f"seek({spec['introEnd'] + 6})"); poster = os.path.join(out_dir, base + "_poster.jpg")
        stage_el.screenshot(path=poster, type="jpeg", quality=85)
        ff.stdin.close(); ff.wait(); br.close()
        assert not errs, errs
    if preview: print("preview", mp4); return
    publish(stage, unit, sec, spec, caps, stops, mp4)


def publish(stage, unit, sec, spec, caps, stops, mp4):
    """the .srt next to a finished mp4, and its entry in index.json"""
    out_dir, base = os.path.dirname(mp4), sec.replace(".", "-")
    real = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout)
    srt = os.path.join(out_dir, base + ".srt"); fmt = lambda x: "%02d:%02d:%02d,%03d" % (x // 3600, x % 3600 // 60, x % 60, round(x % 1 * 1000) % 1000)
    open(srt, "w").write("\n".join(f"{i + 1}\n{fmt(c[0])} --> {fmt((caps[i + 1][0] if i + 1 < len(caps) else real) - 0.05)}\n{c[1]}\n" for i, c in enumerate(caps)))
    idx_p = os.path.join(WEB, "media", "mv", "index.json")
    with open("/tmp/mv/index.lock", "w") as lk:   # two renders may finish at the same moment
        fcntl.flock(lk, fcntl.LOCK_EX); idx = json.load(open(idx_p)) if os.path.exists(idx_p) else {}
        idx.setdefault(TAG(stage) if stage > 100 else str(stage), {})[sec] = {"src": f"media/mv/{TAG(stage)}/{base}.mp4?v={os.path.getsize(mp4)}",   # a new render gets a new address, so no browser keeps playing a cached old one
                                             "poster": f"media/mv/{TAG(stage)}/{base}_poster.jpg", "srt": f"media/mv/{TAG(stage)}/{base}.srt",
                                             "dur": round(real, 2), "captions": caps, "times": stops, "chapters": [[round(sc["start"], 2), sc["title"]] for sc in spec["scenes"]], "rev": review(spec), "up": False, "burned": True, **({"oldvoice": True} if old_voice(stage, unit, sec) else {})}   # set "up": true once the mp4 is in the video storage
        json.dump(idx, open(idx_p, "w"), ensure_ascii=False, indent=1)
    print(f"{mp4}: {real:.1f}s, {len(caps)} captions, pauses {stops}")


if __name__ == "__main__":
    c, st, un, sec = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    if c == "text": cmd_text(st, un, sec)
    elif c == "audio": cmd_audio(st, un, sec, sys.argv[5:])
    elif c == "audio1": cmd_audio1(st, un, sec, sys.argv[5])
    elif c == "oldaudio": cmd_oldaudio(st, un, sec)
    elif c == "remix": cmd_remix(st, un, sec)
    elif c == "scene": cmd_scene(st, un, sec, int(sys.argv[5]))
    elif c == "reintro": cmd_reintro(st, un, sec)
    elif c == "render": cmd_render(st, un, sec, float(sys.argv[5]) if len(sys.argv) > 5 else None)
