# -*- coding: utf-8 -*-
"""English (ESL) lesson videos made from the lesson's own data (content/authoring/esl/stageN.py) and its two check questions
(web/content/stage2N-unitNN.json stops), so the video always teaches the same words, grammar and text as the lesson.
Shape: hook (the story setting) → new words → check 1 → read along (the part of the text check 2 is about) → grammar rule and
examples → together (two gap sentences) → spot the mistake → check 2 → remember."""
import importlib, json, math, os, re, sys
import regex   # shortcut: pip package for emoji graphemes (\X); vendor a splitter if the render machine lacks it
from maths_video.prim import *

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "content", "authoring", "esl"))
# The voice of each stage = its English island guide (user rule, 1 Dec); younger learners hear it slower.
VOICE = {2: ("minimax", "sd9c06~209533299589203", 0.9, 4), 3: ("elevenlabs", "tapn1QwocNXk3viVSowa", 1.0, 0), 4: ("elevenlabs", "H8BjWxFjrzNszTO74noq", 1.05, 0),
         5: ("minimax", "sd9c06~253001138888768", 1.0, 1), 6: ("elevenlabs", "CqSwFbfWKBt9DQkSW9UV", 1.2, 0)}   # (provider, voice id, speed, MiniMax pitch): each stage's English island guide (closest timbre to web/media/isles/s2N among voices of similar pitch), slower for younger learners
X, W = 100, 880          # text column: clear of the guide (x > 1000, y > 540) and the caption bar (y > 600)
TOP, BOTTOM = 190, 560
FRIEND = ["Noor", "Leo"]


def lines(s, size=30):
    return max(1, math.ceil(len(re.sub(r"\*\*", "", s)) / (W / (size * 0.5))))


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


def stop(stage, unit, sec, k):
    d = json.load(open(os.path.join(ROOT, "web", "content", f"stage{20 + stage}-unit{unit:02d}.json")))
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
            y = TOP + 200 * i; pics = regex.findall(r"\X", scene)[:3]; ids = [f"a{j}{i}{k}" for k in range(len(pics))]
            do = [EMO(e, 1300, y - 8, 88, id=ids[k]) for k, e in enumerate(pics)] + [MOVE(ids[k], -1300 + X + 100 * k, 0, dur=0.9, at=0.15 + 0.3 * k) for k in range(len(pics))]
            do += [T(bold(sent, w), x=X + 300, y=y + 10, w=W - 300)]
            steps.append(S(sent, *do))
        out.append(SC("idea", "Words in action", *steps))
    if ws:
        w, (sent, ask, scene) = ws[len(ws) // 2]
        pics = regex.findall(r"\X", scene)[:3]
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
        grp, steps = words[j:j + 4], []
        for k in range(0, len(grp), 2):
            pair, do = grp[k:k + 2], []
            for i, (w, mean, emo) in enumerate(pair):
                n = k + i; x, y = (X, 560)[n % 2], TOP + 170 * (n // 2)
                do += [EMO(emo, x, y, 80), T(f"**{w}**", x=x + 110, y=y + 4, w=330), T(mean, x=x + 110, y=y + 50, w=330, color=GREY)]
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
    steps = []
    y = TOP
    for i, g in enumerate(gs[:2]):
        say, show, full, fullb, _ = gap(g); y += 0 if i == 0 else 190
        hb = lines(fullb, 46) * 62
        steps += [S(("Let's try together. " if i == 0 else "And this one. ") + say, T(show, x=X, y=y, w=W, id=f"g{i}"), wait=3),
                  S(f"{g[1][0].upper() + g[1][1:]}! {full}", B(fullb, x=X, y=y + 52, color=GREEN, w=W), T(g[3], x=X, y=y + 56 + hb, w=W, color=GREY))]
        y += hb - 62
    if steps: V.append(SC("wedo", "Together", *steps))
    # spot the mistake: a wrong option in a full sentence
    g = next((g for g in gs[2:] if gap(g)[4]), None)
    if g:
        say, show, full, fullb, wrong = gap(g)
        V.append(SC("error", "Spot the mistake",
                    S(f"{who} writes: {wrong[0]} Can you spot the mistake?", EMO("🧒" if who == "Noor" else "👦", X, TOP, 80), T(wrong[0], x=X + 110, y=TOP + 14, w=W - 110, id="bad"), wait=3),
                    S(f"We need {g[1]}. {full}", CROSS("bad"), B(fullb, x=X, y=TOP + 130, color=GREEN, w=W), T(g[3], x=X, y=TOP + 136 + lines(fullb, 46) * 62, w=W, color=GREY))))
    V.append(SC("youtry", "Your turn",
                S(f"Now think about {L['T']['title'].rstrip('?!.')}. Pause the video and choose.", pause=f"{sec}-k2", do=[PAUSE(p2)]),
                S(f"{a2[0].upper() + a2[1:].rstrip('.!')}! " + (q[3] if q else ""), B(f"✔ {a2}", x=X, y=TOP + 40, color=GREEN, w=W), *([T(f"“{q[3]}”", x=X, y=TOP + 140, w=W, color=GREY)] if q else []))))
    r0 = sentences(G["rule"])[0]
    V.append(SC("summary", "Remember",
                S(f"Let's remember. {r0}", T(f"**{G['name']}**", x=X, y=TOP, w=W), T(r0, x=X, y=TOP + 60, w=W)),
                *([S(f"For example: {exs[0]}", T(f"• {exs[0]}", x=X, y=TOP + 80 + 41 * lines(r0), w=W, color=BLUE))] if exs else [])))
    return V


def speak(t):
    """what the voice reads (the picture keeps / and +): whole sentences, no symbols"""
    t = re.sub(r"\s*\+\s*", " plus ", t.replace("• ", "").replace(" → ", " becomes ").replace(" = ", " means ").replace(" / ", " or ").replace(" – ", ", ").replace(" - ", ", ")).strip()
    t = re.sub(r"(^|[.!?] )([a-z])", lambda m: m.group(1) + m.group(2).upper(), t)
    t = t.rstrip(",;")
    return t if t[-1] in ".!?" or t[-2:-1] in ".!?" else t + "."


def videos(stage, unit, skip=()):
    import ekit
    mod = importlib.import_module(f"stage{stage}")
    ls = [L for x in mod.UNITS[unit - 1][3:] for L in (ekit.parse(x) if isinstance(x, str) else x)]   # Stages 2-5 keep lesson text unparsed
    for L in ls: ekit.extend(stage, L)
    V = {L["id"]: lesson_video(stage, unit, L) for L in ls if L["id"] not in skip}
    for st in (st for v in V.values() for sc in v for st in sc["steps"]): st["say"] = speak(st["say"])
    return V
