# -*- coding: utf-8 -*-
"""English (ESL) lesson videos made from the lesson's own data (content/authoring/esl/stageN.py) and its two check questions
(web/content/stage2N-unitNN.json stops), so the video always teaches the same words, grammar and text as the lesson.
Shape: hook (the story setting) → new words → check 1 → read along (the part of the text check 2 is about) → grammar rule and
examples → together (two gap sentences) → spot the mistake → check 2 → remember."""
import html, importlib, json, math, os, re, sys
import regex   # shortcut: pip package for emoji graphemes (\X); vendor a splitter if the render machine lacks it
from maths_video.prim import *

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "content", "authoring", "esl"))
# The voice of each stage = its English island guide (user rule, 1 Dec); younger learners hear it slower.
VOICE = {1: ("elevenlabs", "XjGYkUkzth8BPs29fmcV", 0.72, 0), 2: ("minimax", "sd9c06~209533299589203", 0.9, 4), 3: ("elevenlabs", "tapn1QwocNXk3viVSowa", 1.0, 0), 4: ("elevenlabs", "H8BjWxFjrzNszTO74noq", 1.05, 0),
         5: ("minimax", "s757bb~minimax_253001138888768", 1.0, 1), 6: ("elevenlabs", "CqSwFbfWKBt9DQkSW9UV", 1.2, 0)}   # (provider, voice id, speed, MiniMax pitch): each stage's English island guide (closest timbre to web/media/isles/s2N among voices of similar pitch), slower for younger learners
X, W = 100, 880          # text column: clear of the guide (x > 1000, y > 540) and the caption bar (y > 600)
TOP, BOTTOM = 190, 560
FRIEND = ["Noor", "Leo"]


def pics_of(scene):
    """the pictures of an example: CamDay drawings written as '@name @name', or (not yet replaced) emoji graphemes"""
    return scene.split()[:3] if "@" in scene else regex.findall(r"\X", scene)[:3]


_FONT = {}


def width(t, size=30):
    """pixels the video engine needs for t on one line: measured with the engine's own font (Inter; the heavy cut for big text)"""
    try:
        from PIL import ImageFont
        f = _FONT.get(size) or _FONT.setdefault(size, ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{'ExtraBold' if size >= 40 else 'Regular'}.otf", size))
        return f.getlength(t) * 1.03   # 3% spare: a bold word inside a normal line is a little wider
    except OSError: return len(t) * size * 0.6   # shortcut: no Inter font on this machine, so a wide average letter; install fonts-inter for exact wrapping


def lines(s, size=30, w=W):
    """lines the video engine gives s at this font size in a column w pixels wide, so whatever is placed below is clear of it.
    Check the result with tools/maths_video/layout_check.py."""
    n, cur = 1, ""
    for word in html.unescape(re.sub(r"<[^>]+>|\*\*", "", s)).split():
        if cur and width(cur + " " + word, size) > w: n, cur = n + 1, word
        else: cur = (cur + " " + word).strip()
    return n


def sentences(s):
    return [p for p in re.split(r"(?<=[.!?])\s+(?=[A-Z'‘“\"])", s.strip()) if p]


def flow(kind, title, items):
    """items: (say, html, colour) – one step each, stacked down the column; a new scene when the column is full"""
    out, steps, y = [], [], TOP
    for say, html, col in items:
        h = lines(html) * 41 + 18
        if y + h > BOTTOM and steps:
            out.append(SC(kind, title, *steps)); steps, y = [], TOP
        steps.append(S(say, T(html, x=X, y=y, w=W, **({"color": col} if col else {})))); y += h
    if steps: out.append(SC(kind, title, *steps))
    return out


def lesson_file(stage, unit):
    """the lesson's own questions; web/content may hold a reused video's, but it is all there is on a machine without the private folder"""
    return json.load(open(next(f for f in (os.path.join(ROOT, d, f"stage{20 + stage}-unit{unit:02d}.json") for d in ("content/src", "web/content")) if os.path.exists(f))))


def stop(stage, unit, sec, k):
    d = lesson_file(stage, unit)
    s = next(x for x in d["sections"] if x["id"] == sec)
    q = next(x for x in s["stops"] if x["id"] == f"{sec}-k{k}")["q"]
    return q["prompt"], next(o["t"] for o in q["options"] if o["ok"])


def gap(g):
    sent, ans, wrong = g[0], g[1], g[2]
    return sent.replace("___", "blank"), sent.replace("___", "&#95;&#95;&#95;&#95;"), sent.replace("___", ans), sent.replace("___", f"**{ans}**"), [sent.replace("___", w) for w in wrong if w.strip() not in ("-", "")]


def words_in_action(stage, L):
    """every new word in an example sentence with a small picture story (examplesN.py), then the learner writes their own"""
    try: ex = importlib.import_module(f"examples{stage}").EX.get(L["id"], {})
    except ImportError: return []
    ws = [(w, ex[w]) for w, _, _ in L["W"] if w in ex]
    def bold(sent, w):
        st = re.escape(w.lower()[:max(3, len(w) - 2)])
        return re.sub(r"\b(" + st + r"[\w'-]*" + (r"(?:\s+\w+){%d}" % (len(w.split()) - 1) if " " in w else "") + r")", r"**\1**", sent, count=1, flags=re.I)
    out = []
    for j in range(0, len(ws), 2):
        steps = []
        for i, (w, (sent, ask, scene)) in enumerate(ws[j:j + 2]):
            y = TOP + 200 * i; pics = pics_of(scene); ids = [f"a{j}{i}{k}" for k in range(len(pics))]
            do = [EMO(e, 1300, y - 8, 88, id=ids[k]) for k, e in enumerate(pics)] + [MOVE(ids[k], -1300 + X + 100 * k, 0, dur=0.9, at=0.15 + 0.3 * k) for k in range(len(pics))]
            do += [T(bold(sent, w), x=X + 300, y=y + 10, w=W - 300)]
            steps.append(S(sent, *do))
        out.append(SC("idea", "Words in action", *steps))
    if ws:
        w, (sent, ask, scene) = ws[len(ws) // 2]
        pics = pics_of(scene)
        out.append(SC("youtry", "Your turn to write",
                      S(f"Your turn. Pause the video and write your own sentence with {w}.", *[EMO(e, X + 90 * k, TOP, 64) for k, e in enumerate(pics)],
                        T(f"✍️ Write a sentence with **{w}**.", x=X + 300, y=TOP + 10, w=W - 300), wait=4),
                      S(f"Here is one example. {sent}", T(bold(sent, w), x=X, y=TOP + 110, w=W, color=GREEN)),
                      S(f"Now write a question with {w}. Pause the video.", T(f"❓ Write a question with **{w}**.", x=X, y=TOP + 210, w=W), wait=4),
                      S(f"For example: {ask}", T(bold(ask, w), x=X, y=TOP + 290, w=W, color=GREEN))))
    return out


def lesson_video(stage, unit, L):
    sec, who = L["id"], FRIEND[unit % 2]
    p1, a1 = stop(stage, unit, sec, 1); p2, a2 = stop(stage, unit, sec, 2)
    words, G, text = L["W"], L["G"], L["text"]
    V = []
    # hook: the setting of the lesson's text, with its first words flying in
    V.append(SC("hook", L["T"]["title"],
                S(text[0], *[EMO(w[2], 1300, 170, 90, id=f"h{i}") for i, w in enumerate(words[:3])],
                  *[MOVE(f"h{i}", -1300 + X + 220 * i, 0, dur=1.2 + 0.2 * i) for i in range(3)],
                  T(text[0], x=X, y=330, w=W))))
    # new words, four to a scene
    for j in range(0, len(words), 4):
        grp, steps, y = words[j:j + 4], [], TOP
        for k in range(0, len(grp), 2):
            pair, do = grp[k:k + 2], []
            if k: y += max(170, 70 + 41 * max(lines(w, w=330) + lines(mean, w=330) for w, mean, _ in grp[k - 2:k]))   # the row above is as tall as its longest word + meaning
            for i, (w, mean, emo) in enumerate(pair):
                x = (X, 560)[i]
                do += [EMO(emo, x, y, 80), T(f"**{w}**", x=x + 110, y=y + 4, w=330), T(mean, x=x + 110, y=y + 9 + 41 * lines(w, w=330), w=330, color=GREY)]
            steps.append(S(" ".join(f"{w}: {mean}." for w, mean, _ in pair).replace("..", "."), *do))
        V.append(SC("idea", "New words" if j == 0 else "More new words", *steps))
    w1 = next((w for w in words if w[0] == a1), None)
    V.append(SC("pause", "Quick check",
                S("Quick check. Pause the video and choose.", pause=f"{sec}-k1", do=[PAUSE(p1)]),
                S(f"{a1}! {a1[0].upper() + a1[1:]} means {w1[1]}." if w1 else f"{a1}!", *([EMO(w1[2], X, 230, 110)] if w1 else []), B(f"✔ {a1}", x=X + 150, y=250, color=GREEN))))
    V += words_in_action(stage, L)
    # read along: the paragraph check 2 is about
    q = next((q for q in L["q"] if q[0].strip() == p2.strip()), None)
    ev = set(re.findall(r"[a-z']{3,}", (q[3] if q else p2).lower()))
    best = max(range(len(text)), key=lambda i: len(ev & set(re.findall(r"[a-z']{3,}", text[i].lower()))))
    para = text[best or 1] if len(text) > 1 else text[0]   # the hook already reads the first paragraph
    V += flow("story", f"Read along: {L['T']['title']}", [(s, f"“{s}”" if i == 0 else s, None) for i, s in enumerate(sentences(para))])
    # grammar: the rule, then its examples
    exs = list(G.get("ex") or [])
    V += flow("idea", G["name"], [(s, s, None) for s in sentences(G["rule"])] + [(f"For example: {e}" if i == 0 else e, f"• {e}", BLUE) for i, e in enumerate(exs[:3])])
    # together: two gap sentences, the learner thinks before the answer
    gs = [g for g in L["g"] if g[0].count("___") == 1 and re.search("[A-Za-z]", g[1])]   # punctuation gaps cannot be read aloud
    steps, y = [], TOP
    for i, g in enumerate(gs[:2]):
        say, show, full, fullb, _ = gap(g)
        hq, hb = (lines(show) - 1) * 41, lines(fullb, 46) * 62   # a long question wraps onto a second line
        if steps and y + 56 + hq + hb + 36 > 600:   # no room above the caption bar: the second sentence gets its own screen
            V.append(SC("wedo", "Together", *steps)); steps, y = [], TOP
        steps += [S(("Let's try together. " if i == 0 else "And this one. ") + say, T(show, x=X, y=y, w=W, id=f"g{i}"), wait=3),
                  S(f"{g[1][0].upper() + g[1][1:]}! {full}", B(fullb, x=X, y=y + 52 + hq, color=GREEN, w=W), T(g[3], x=X, y=y + 56 + hq + hb, w=W, color=GREY))]
        y += 128 + hq + hb
    if steps: V.append(SC("wedo", "Together", *steps))
    # spot the mistake: a wrong option in a full sentence
    g = next((g for g in gs[2:] if gap(g)[4]), None)
    if g:
        say, show, full, fullb, wrong = gap(g)
        V.append(SC("error", "Spot the mistake",
                    S(f"{who} writes: {wrong[0]} Can you spot the mistake?", EMO("@girl" if who == "Noor" else "@boy", X, TOP, 80), T(wrong[0], x=X + 110, y=TOP + 14, w=W - 110, id="bad"), wait=3),
                    S(f"We need {g[1]}. {full}", CROSS("bad"), B(fullb, x=X, y=TOP + 89 + 41 * lines(wrong[0], w=W - 110), color=GREEN, w=W), T(g[3], x=X, y=TOP + 95 + 41 * lines(wrong[0], w=W - 110) + lines(fullb, 46) * 62, w=W, color=GREY))))
    V.append(SC("youtry", "Your turn",
                S(f"Now think about {L['T']['title'].rstrip('?!.')}. Pause the video and choose.", pause=f"{sec}-k2", do=[PAUSE(p2)]),
                S(f"{a2[0].upper() + a2[1:].rstrip('.!')}! " + (q[3] if q else ""), B(f"✔ {a2}", x=X, y=TOP + 40, color=GREEN, w=W), *([T(f"“{q[3]}”", x=X, y=TOP + 78 + 62 * lines(f"✔ {a2}", 46), w=W, color=GREY)] if q else []))))
    r0 = sentences(G["rule"])[0]
    V.append(SC("summary", "Remember",
                S(f"Let's remember. {r0}", T(f"**{G['name']}**", x=X, y=TOP, w=W), T(r0, x=X, y=TOP + 60, w=W)),
                *([S(f"For example: {exs[0]}", T(f"• {exs[0]}", x=X, y=TOP + 80 + 41 * lines(r0), w=W, color=BLUE))] if exs else [])))
    return V


cap1 = lambda s: s[:1].upper() + s[1:]   # "TV" stays "TV"


def young_video(stage, unit, L):
    """Stage 1–2 (ages 5–7): one big moving drawing at a time, every word said three times to listen and twice together, a review
    after every three words, then the lesson pattern said with three pictures, listen-and-point, the text line by line with repeating, two
    pause questions, and all the words once more at the end."""
    sec = L["id"]; p1, a1 = stop(stage, unit, sec, 1); p2, a2 = stop(stage, unit, sec, 2)
    words = [(w, m, e[1:]) for w, m, e in L["W"]]; G = L["G"]; V = []
    big = lambda w, y=250: T(f"<span style='font-size:{min(110, int(110 * 470 / (width(w, 110) + 2 * len(w))))}px;font-weight:800;letter-spacing:2px'>{w}</span>", x=560, y=y, w=480)   # a long word or two words: smaller letters, still one line
    bare = getattr(importlib.import_module(f"stage{stage}"), "BARE", set())
    an = lambda w: "an" if w[0] in "aeiou" and not w.startswith(("uni", "use", "eu")) else "a"   # a uniform, a useful …
    only = {"sun", "sky", "moon", "world", "Earth", "morning", "night", "sea", "ground"}   # one of a kind: "Look! The sun."
    look = lambda w: f"Look! {cap1(w)}." if w in bare else f"Look! The {w}." if w in only else f"Look! {cap1(an(w))} {w}."
    the = lambda w: w if w in bare else f"the {w}"
    V.append(SC("hook", L["title"],
                S(f"Hello! Today we learn: {L['title'].rstrip('!.')}" + ("" if L["title"].endswith("?") else "."), *[PICT(a, 70 + 300 * i, 190, 260, nopoint=True) for i, (_, _, a) in enumerate(words[:3])]),
                S("Listen, look, and say the words with me.")))
    # every new word many times: three times to listen, twice to say together, then a short review after every three words
    six = lambda ws: [PICT(a, 70 + 310 * (i % 3), 130 + 230 * (i // 3), 210, nopoint=True) for i, (_, _, a) in enumerate(ws)]
    for i, (w, mean, a) in enumerate(words):
        V.append(SC("idea", cap1(w),
                    S(look(w), PICT(a, 80, 140, 420, nopoint=True), big(w)),
                    S(f"{cap1(w)}. {cap1(w)}. {cap1(w)}.", wait=0.6),
                    S(f"Say it with me. {cap1(w)}!", wait=2.2),
                    S(f"Again! {cap1(w)}!", wait=2.2),
                    S(f"Great! {mean[0].upper() + mean[1:]}. {cap1(w)}!", T(mean, x=560, y=400, w=480, color=GREY), wait=0.6)))
        if i % 3 == 2 or i == len(words) - 1:
            grp = words[i - i % 3:i + 1]
            V.append(SC("wedo", "Say them again",
                        S("Let's say them again.", *six(grp)),
                        *[S(f"{cap1(x)}!", RING(x=70 + 310 * k, y=130, w=210, h=210, color=GREEN), wait=1.6) for k, (x, _, _) in enumerate(grp)]))
    V.append(SC("pause", "Quick check",
                S("Quick check. Pause the video and choose.", pause=f"{sec}-k1", do=[PAUSE(p1)]),
                S(f"{cap1(a1)}! Well done.", *([PICT(next(x[2] for x in words if x[0] == a1), 80, 160, 360)] if any(x[0] == a1 for x in words) else []), PICT("greentick", 560, 250, 110, nopoint=True), B(a1, x=690, y=300, color=GREEN))))
    # the lesson pattern with three pictures (stage1.PATTERN): model, learner says it, model again
    ex = G["ex"][0]; patt = importlib.import_module(f"stage{stage}").PATTERN[sec]
    V.append(SC("idea", G["name"], S(f"Now let's make a sentence. {ex}", T(f"<b style='font-size:54px'>{ex}</b>", x=80, y=200, w=900), wait=0.8), S(ex, wait=2.2)))
    for a, sent in patt:
        V.append(SC("wedo", "Say it with me",
                    S(sent, PICT(a, 80, 150, 360, nopoint=True), T(f"<b style='font-size:46px'>{sent}</b>", x=480, y=240, w=580)),
                    S(f"Your turn. {sent}", wait=2.8),
                    S(f"Yes! {sent}", wait=0.4)))
    # listen and point: all the pictures, each word said twice
    gx = lambda i: (70 + 310 * (i % 3), 130 + 230 * (i // 3))
    grid = [PICT(a, *gx(i), 210, id=f"g{i}", nopoint=True) for i, (_, _, a) in enumerate(words[:6])]
    pts = [S("Listen and point. Where is the picture?", *grid)]
    for i, (w, _, a) in enumerate(words[:6]):
        pts += [S(f"Point to {the(w)}. {the(w)[0].upper() + the(w)[1:]}.", wait=1.4), S(f"Here it is! {the(w)[0].upper() + the(w)[1:]}.", RING(x=gx(i)[0], y=gx(i)[1], w=210, h=210, color=GREEN))]
    V.append(SC("youtry", "Listen and point", *pts))
    # the text, line by line: listen, then say it
    for i, line in enumerate(L["paras"][:6]):
        who, _, said = line.partition(": ") if re.match(r"^[A-Z][a-z]+(?: (?:and )?[A-Z][a-z]+)*(?: \([^)]*\))?: ", line) else ("", "", line)   # a dialogue line: the speaker is named, not read as part of it
        who = re.sub(r" \(.*\)$", "", who)   # "Callie (City Mouse)" is spoken as "Callie"
        V.append(SC("story", L["T"]["title"],
                    S(("Now listen to a little story. " if i == 0 else "") + (f"{who} {'say' if ' and ' in who or (who.endswith('s') and not who.endswith('ss')) else 'says'}: {said}" if who else said), T(f"<b style='font-size:52px'>{line}</b>", x=80, y=220, w=900)),
                    S(f"Say it with me. {said}", wait=2.4)))
    V.append(SC("youtry", "Your turn",
                S("One more question. Pause the video and choose.", pause=f"{sec}-k2", do=[PAUSE(p2)]),
                S(f"{a2[0].upper() + a2[1:].rstrip('.!')}! Well done.", PICT("greentick", 80, 220, 110, nopoint=True), B(a2, x=210, y=260, color=GREEN, w=800))))
    V.append(SC("summary", "All our words",
                S("Let's say all our words again.", *six(words[:6])),
                *[S(f"{cap1(w)}!", wait=1.4) for w, _, _ in words[:6]],
                S("One more time!"),
                *[S(f"{cap1(w)}!", wait=1.2) for w, _, _ in words[:6]]))
    # what we learned today, then goodbye
    V.append(SC("summary", "Today we learned",
                S("What did we learn today?", T("<b style='font-size:46px'>Today we learned</b>", x=80, y=150, w=900)),
                S("New words: " + ", ".join(w for w, _, _ in words[:6]) + ".", PICT("abcblocks", 80, 222, 80, nopoint=True), T(", ".join(w for w, _, _ in words[:6]), x=180, y=240, w=820)),
                S(f"We said: {ex}", PICT("talkbubble", 80, 312, 80, nopoint=True), T(ex, x=180, y=330, w=820, color=BLUE)),
                S(f"And we read: {L['T']['title'].rstrip('!?.')}.", PICT("book", 80, 402, 80, nopoint=True), T(L['T']['title'], x=180, y=420, w=820)),
                S("You did a great job! Goodbye! See you next time!", PICT(words[0][2], 760, 360, 200, nopoint=True), wait=0.6)))
    return V


def young_grammar(stage, unit, L):
    """Stage 1–2 grammar video (about 1½ minutes): hear it with a picture → the rule in small steps → say it three times with pictures →
    two 'which word?' choices (think, then the answer and why) → remember it, then the grammar game in Practice. No pause questions."""
    sec, G = L["id"], L["G"]; V = []
    patt = importlib.import_module(f"stage{stage}").PATTERN[sec]
    big = lambda s, size=50, y=230, x=480, w=600, col=None: T(f"<b style='font-size:{size}px'>{s}</b>", x=x, y=y, w=w, **({"color": col} if col else {}))
    a0, s0 = patt[0]
    V.append(SC("hook", "Grammar time", S("Now it's grammar time! Let's learn how to say it.", PICT("talkbubble", 80, 170, 300, nopoint=True), big(G["name"], 56, 240))))
    V.append(SC("hook", "Grammar time", S(f"Look and listen. {s0}", PICT(a0, 80, 150, 360, nopoint=True), big(s0, 52, 240)), S(f"Listen again. {s0}", wait=0.6)))   # its own screen: the sentence and its picture take the place of the name and the bubble
    steps, y = [], 160
    rs = [r for r in sentences(G["rule"]) if not r.rstrip(".").endswith("…")] or sentences(G["rule"])[:1]   # 'His name… Her name…' is shown by the examples, not read as a sentence
    for r in rs:
        steps.append(S(r, T(f"<span style='font-size:38px'>{r}</span>", x=80, y=y, w=1000))); y += 64 * max(1, math.ceil(len(r) / 42)) + 20
    for e in (G.get("ex") or [])[:2]:
        if y > 480: break
        steps.append(S(e, T(f"<b style='font-size:40px'>{e}</b>", x=80, y=y, w=1000, color=BLUE))); y += 74
    V.append(SC("idea", "How it works", *steps))
    for a, sent in patt:
        V.append(SC("wedo", "Say it with me",
                    S(sent, PICT(a, 80, 150, 360, nopoint=True), big(sent, 46)),
                    S(f"Your turn. {sent}", wait=2.6),
                    S(f"Yes! {sent}", wait=0.3)))
    snd = lambda w: re.sub(r"(.)\1+", r"\1", re.sub(r"y\b", "i", re.sub(r"[^a-z ]", "", w.lower()).replace("ea", "ee")))
    same = {frozenset(x) for x in (("son", "sun"), ("to", "two"), ("two", "too"), ("for", "four"), ("there", "their"), ("hear", "here"), ("see", "sea"), ("right", "write"), ("one", "won"), ("eight", "ate"), ("by", "buy"), ("no", "know"))}
    heard = lambda w, a: snd(w) != snd(a) and frozenset((w.lower(), a.lower())) not in same   # a misspelling ('hapy', 'happi') sounds like the answer: not a spoken choice
    gs = [g for g in L["g"] if g[0].count("___") == 1 and re.search("[A-Za-z]", g[1]) and [w for w in g[2] if w.strip() not in ("-", "") and heard(w, g[1])]]
    for i, g in enumerate((gs[2:4] if len(gs) >= 4 else gs[:2])):
        sent, ans, wrong = g[0], g[1], next(w for w in g[2] if w.strip() not in ("-", "") and heard(w, g[1]))
        pair = [ans, wrong] if i % 2 else [wrong, ans]
        show = sent.replace("___", "<span style='display:inline-block;min-width:120px;padding:0 18px;border:5px dashed #E08A00;border-radius:16px;color:#E08A00;text-align:center'>?</span>")
        full = sent.replace("___", ans); fullb = sent.replace("___", f"<span style='color:#2EAD6B'>{ans}</span>")
        why = g[3] or ""; why = "" if why.endswith("…") or snd(why) in snd(full) else why   # no half rule ('I am…') and no second copy of the sentence
        chip = lambda w, c: f"<span style='display:block;box-sizing:border-box;width:300px;text-align:center;padding:12px 10px;border:6px solid {c};border-radius:999px;background:#fff;font-size:50px;font-weight:800'>{w}</span>"
        chips = [T(chip(w, ("#E5484D", "#3E7BD6")[k]), x=150 + 430 * k, y=360, w=300, id=f"c{i}{k}") for k, w in enumerate(pair)]
        V.append(SC("youtry", "Which word?",
                    S(f"Which word goes here? {sent.replace('___', 'hmm')}", big(show, 50, 180, 80, 1000), *chips, wait=0.4),
                    S(f"{cap1(pair[0])}, or {pair[1]}? You choose!", wait=3),
                    S(f"{cap1(ans)}! {full} {why}".strip(), RING(x=134 + 430 * pair.index(ans), y=344, w=332, h=128, color=GREEN), CROSS(f"c{i}{pair.index(wrong)}"), big(fullb, min(46, int(46 * 880 / width(full, 46))), 520, 80, 900))))   # a long sentence: smaller letters, still one line clear of the guide and the caption bar
    r0 = sentences(G["rule"])[0]
    more = 73 * (lines(G["name"], 54, 1000) - 1)   # a name on two lines pushes the rest down
    V.append(SC("summary", "Remember",
                S(f"Remember! {r0}", big(G["name"], 54, 170, 80, 1000), T(f"<span style='font-size:36px'>{r0}</span>", x=80, y=270 + more, w=1000)),
                S(s0, PICT(a0, 80, 360 + more, 200, nopoint=True), big(s0, 44, 410 + more, 320, 760, BLUE)),
                S("Now let's play the grammar game!", PICT("star", 900, 150, 140, nopoint=True), wait=0.4)))
    return V


def gvideos(stage, unit, only=None):
    """Stage 1–2 grammar videos of a unit (young_grammar), keyed by lesson id"""
    import ekit
    mod = importlib.import_module(f"stage{stage}")
    ls = [L for x in mod.UNITS[unit - 1][3:] for L in (ekit.parse(x) if isinstance(x, str) else x)]
    V = {L["id"]: young_grammar(stage, unit, L) for L in ls if only is None or L["id"] in only}
    for st in (st for v in V.values() for sc in v for st in sc["steps"]): st["say"] = speak(st["say"])
    return V


def speak(t):
    """what the voice reads (the picture keeps / and +): whole sentences, no symbols"""
    t = re.sub(r"\s*\+\s*", " plus ", t.replace("• ", "").replace(" → ", " becomes ").replace(" = ", " means ").replace(" / ", " or ").replace(" – ", ", ").replace(" - ", ", ")).strip()
    t = re.sub(r"(^|(?<![ap]\.m)[.!?] )([a-z])", lambda m: m.group(1) + m.group(2).upper(), t)   # not after a.m. / p.m.
    t = t.rstrip(",;")
    return t if t[-1] in ".!?" or t[-2:-1] in ".!?" else t + "."


assert speak("at 2 p.m. in the hall. come!") == "At 2 p.m. in the hall. Come!"


def videos(stage, unit, skip=()):
    import ekit
    mod = importlib.import_module(f"stage{stage}")
    ls = [L for x in mod.UNITS[unit - 1][3:] for L in (ekit.parse(x) if isinstance(x, str) else x)]   # Stages 2-5 keep lesson text unparsed
    for L in ls: ekit.extend(stage, L)
    V = {L["id"]: (young_video if stage <= 2 else lesson_video)(stage, unit, L) for L in ls if L["id"] not in skip}
    for st in (st for v in V.values() for sc in v for st in sc["steps"]): st["say"] = speak(st["say"])
    return V


# ------------------------------------------------------------------ Lower Secondary grammar videos (Stage 7–9), hand-written per grammar point
def timeline(marks):
    """a past → now → future line; marks = [(position, label, colour, kind)] 0 = long ago, 1 = the line NOW, up to 1.35 = future; kind 'dot' (one moment) or 'span' (from a point up to now)"""
    assert all(pos >= 1 for pos, label, *_ in marks if label in ("now", "today")), ("now stands on the line NOW", marks)   # the films of ESL 7 3.2, 4.2, 5.2, 5.6, 8.1, ESL 8 1.4, 3.6, 7.4, 8.3 and ESL 9 1.3 still show it in the past
    out = ['<svg viewBox="0 0 860 170" xmlns="http://www.w3.org/2000/svg" font-family="Lexend,Arial,sans-serif" font-size="22">',
           '<line x1="20" y1="90" x2="830" y2="90" stroke="#0E1B3D" stroke-width="4"/><path d="M830 78l22 12-22 12z" fill="#0E1B3D"/>',
           '<line x1="600" y1="60" x2="600" y2="120" stroke="#E0483E" stroke-width="5"/><text x="600" y="150" text-anchor="middle" fill="#E0483E" font-weight="700">NOW</text>',
           '<text x="30" y="150" fill="#8A94A6">past</text><text x="800" y="150" text-anchor="end" fill="#8A94A6">future</text>']
    for i, (pos, label, col, kind) in enumerate(marks):
        x = 20 + pos * 580; lx = x + 40 * (kind == "span" and any(k == "dot" and p == pos for p, _, _, k in marks))   # "1990" and "since then" begin at the same point: not one word over the other
        out.append(f'<g data-p="m{i}">' + (f'<circle cx="{x}" cy="90" r="13" fill="{col}"/>' if kind == "dot" else
                   f'<rect x="{x}" y="78" width="{600 - x}" height="24" rx="12" fill="{col}" opacity=".85"/>') +
                   f'<text x="{lx}" y="50" text-anchor="{"middle" if kind == "dot" else "start"}" fill="{col}" font-weight="700">{label}</text></g>')
    return "".join(out) + "</svg>"


def stopq(stage, unit, sec, k):
    """pause question k of a lesson: prompt, right answer, reason (web/content)"""
    d = lesson_file(stage, unit)
    q = next(x for x in next(x for x in d["sections"] if x["id"] == sec)["stops"] if x["id"] == f"{sec}-k{k}")["q"]
    return q["prompt"], next(o["t"] for o in q["options"] if o["ok"]), q.get("reason", "")


def grammar_video(stage, unit, L, G):
    """the 7-step lesson: context → new words → meaning and cues → form (changing part highlighted, timeline for tenses) →
    worked examples with why (and what another choice would mean) → compare near-identical sentences → fix a common
    error (pause and fix first) → a passage that uses it, then Practice; seven pause questions (k1–k7) along the way.
    G = the hand-written plan in e{N}_uNN.py."""
    sec = L["id"]; V = []
    def pause(k):
        p, a, why = stopq(stage, unit, sec, k); a = a.rstrip(".!,")
        said = re.sub(r"[−-]s\b", "s", re.sub(r"\s*→\s*", ", so ", why)).replace(" …", "").replace("…", "")   # read aloud: no arrows, no −s
        V.append(SC("pause", "Pause question", S("Pause the video and answer.", pause=f"{sec}-k{k}", do=[PAUSE(p)]),
                    S(f"The answer is: {a}{'' if a[-1] in '?' else '.'} {said}", B(f"✔ {a}", x=X, y=TOP + 40, w=W, color=GREEN), *([T(why, x=X, y=TOP + 78 + 62 * lines(f"✔ {a}", 46), w=W, color=GREY)] if why else []))))
    # 0 · today's lesson: what we will learn and why it matters
    if G.get("today"):
        V.append(SC("hook", "Today's lesson",
                    S(f"In this lesson, you will learn to {G['today'][0]}.", T("🎯 Today you will:", x=X, y=TOP, w=W), T("1 · " + G["today"][0], x=X, y=TOP + 60, w=W)),
                    *[S(f"You will also {t}." if i == 0 else f"And you will {t}.", T(f"{i + 2} · " + t, x=X, y=TOP + 60 + sum(29 + 41 * lines(f"{k + 1} · " + u) for k, u in enumerate(G["today"][:i + 1])), w=W)) for i, t in enumerate(G["today"][1:])]))
        V.append(SC("idea", "Why do we learn this?", S(G["why"], T("💡 " + G["why"], x=X, y=TOP, w=W))))
    # 1 · meet it in context
    V += flow("hook", G["context"]["title"], [(re.sub(r"\*\*", "", s), s, None) for s in G["context"]["lines"]])
    V.append(SC("hook", "What do you notice?", S(G["notice"][0], T(G["notice"][1], x=X, y=TOP, w=W), wait=3), S(G["notice"][2], B(G["notice"][3], x=X, y=TOP + 120, w=W, color=BLUE))))
    pause(1)
    # new words of the lesson, four to a scene
    words = L["W"]
    for j in range(0, len(words), 4):
        grp, steps, y = words[j:j + 4], [], TOP
        for k in range(0, len(grp), 2):
            pair, do = grp[k:k + 2], []
            if k: y += max(170, 70 + 41 * max(lines(w, w=330) + lines(mean, w=330) for w, mean, _ in grp[k - 2:k]))   # the row above is as tall as its longest word + meaning
            for i, (w, mean, emo) in enumerate(pair):
                x = (X, 560)[i]
                do += [EMO(emo, x, y, 80), T(f"**{w}**", x=x + 110, y=y + 4, w=330), T(mean, x=x + 110, y=y + 9 + 41 * lines(w, w=330), w=330, color=GREY)]
            steps.append(S(" ".join(f"{w}: {mean}." for w, mean, _ in pair).replace("..", "."), *do))
        V.append(SC("idea", "New words" if j == 0 else "More new words", *steps))
    pause(2)
    # 2 · meaning and the words that signal it
    steps = [S(G["meaning"], T(f"**{G['name']}**", x=X, y=TOP, w=W), T(G["meaning"], x=X, y=TOP + 56, w=W))]
    y = TOP + 70 + 41 * lines(G["meaning"])
    for say, cue in G["cues"]:
        steps.append(S(say, T("🔎 " + cue, x=X, y=y, w=W, color=BLUE))); y += 41 * lines(cue) + 14
    V.append(SC("idea", "What it means", *steps))
    if G.get("timeline"):
        tl = G["timeline"]
        V.append(SC("idea", "On a timeline", *[S(say, *([ART("tl", timeline(tl["marks"]), X, TOP + 40, W)] if i == 0 else []), SHOW("tl", f"m{i}", at=0.2), T(tx, x=X, y=TOP + 250 + 60 * i, w=W))
                                                for i, (say, tx) in enumerate(tl["say"])]))
    pause(3)
    # 3 · form: the part that changes is highlighted
    V += flow("method", "How to make it", [(say, html, None) for say, html in G["form"]])
    pause(4)
    # 4 · worked examples: think first, then the answer, why, and what another choice would mean
    for j, (gs, ans, why, alt) in enumerate(G["examples"]):
        show = gs.replace("___", "&#95;&#95;&#95;&#95;"); bare = re.sub(r"\s*\(([^)]+)\)", "", gs)   # the verb in brackets is a hint on screen, not read in the answer
        full = bare.replace("___", ans); fullb = bare.replace("___", f"**{ans}**"); hb = lines(fullb, 46) * 62 + 41 * (lines(show) - 1)   # the answer, and a question that wraps
        hint = re.findall(r"\(([^)]+)\)", gs); ask = bare.replace("___", "blank"); ask += ("" if ask[-1] in ".?!”" else ".") + (f" Use: {hint[0]}." if hint else "")
        V.append(SC("example", f"Worked example {j + 1}",
                    S(f"Example {j + 1}. {ask} Think first.", T(show, x=X, y=TOP, w=W), wait=4),
                    S(f"{full}{'' if full[-1] in '.?!”' else '.'} {why}", B(fullb, x=X, y=TOP + 70 + 41 * (lines(show) - 1), w=W, color=GREEN), T(why, x=X, y=TOP + 80 + hb, w=W, color=GREY)),
                    *([S(alt[0], T("↔ " + alt[1], x=X, y=TOP + 110 + hb + 41 * lines(why), w=W, color=BLUE))] if alt else [])))
        if j == len(G["examples"]) // 2 - 1: pause(5)
    pause(6)
    # 5 · two sentences that differ in one detail: explain the difference
    for j, (s1, s2, ask, why) in enumerate(G["pairs"]):
        V.append(SC("wedo", "Spot the difference",
                    S(f"Look at these two sentences. {re.sub(r'[*]', '', s1)} And: {re.sub(r'[*]', '', s2)}", T("A  " + s1, x=X, y=TOP, w=W), T("B  " + s2, x=X, y=TOP + 41 * lines(s1) + 30, w=W)),
                    S(ask + " Pause and explain it in your own words.", T("❓ " + ask, x=X, y=TOP + 41 * (lines(s1) + lines(s2)) + 70, w=W, color=BLUE), wait=6),
                    S(why, T(why, x=X, y=TOP + 41 * (lines(s1) + lines(s2) + lines(ask)) + 100, w=W, color=GREEN))))
    # 6 · fix a common error: the learner fixes it first, then step by step
    E = G["error"]
    steps = [S(f"A student wrote: {E['wrong']} Pause the video and fix it.", T("✗ " + E["wrong"], x=X, y=TOP, w=W, id="bad", color=RED), wait=8)]
    y = TOP + 41 * lines(E["wrong"]) + 30
    for k, st in enumerate(E["steps"]):
        steps.append(S(st, T(f"{k + 1}. {st}", x=X, y=y, w=W, color=GREY))); y += 41 * lines(st) + 10
    steps.append(S(f"So the correct sentence is: {re.sub(r'[*]', '', E['right'])}", CROSS("bad"), B("✓ " + E["right"], x=X, y=y + 10, w=W, color=GREEN)))
    V.append(SC("mistake", "Fix the mistake", *steps))
    pause(7)
    # 7 · use it: a short passage, then straight to Practice
    V += flow("life", G["finale"]["title"], [(re.sub(r"\*\*", "", s), s, None) for s in G["finale"]["lines"]])
    # what we learned today: the goals ticked off, then the key rules, then Practice
    if G.get("today"):
        V.append(SC("summary", "What we learned today",
                    S("Let's look back at today's lesson.", T("✅ Today you learned to:", x=X, y=TOP, w=W)),
                    *[S(f"You can now {t}.", T("✓ " + t, x=X, y=TOP + 60 + 70 * i, w=W, color=GREEN)) for i, t in enumerate(G["today"])]))
    V.append(SC("summary", "Key points", *[S(say, T("• " + tx, x=X, y=TOP + 70 * i, w=W)) for i, (say, tx) in enumerate(G["recap"])]))
    for st in (st for sc in V for st in sc["steps"]): st["say"] = speak(st["say"])
    return V
