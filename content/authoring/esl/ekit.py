# -*- coding: utf-8 -*-
"""Authoring kit for the Camday ESL courses, Stages 2–9 (course keys 22–29).
A lesson is written in a compact text format (see parse) and becomes: a lesson video script, two pause questions,
Core / Practice / Advanced / More practice pools, a word bank (word games, Stages 2–5) and Unit Test templates.
Every text, word list and question is an Camday original. Written by the Camday teaching team."""
import os, sys, re, json, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "young"))
import ykit
from ykit import *          # noqa: F401,F403  (kit, PIC, MC, MS, OD, MT, S, finish, ykey, YSection, YUnit, EXQ, pick, others)
ykit.TAP.add("short")       # from Stage 6 learners also type single missing words
ykit.TAP.update({"cloze", "repeat"})   # typed gap fills and listen-and-repeat (bankN.py)
ykit.TAP.add("para")        # the writing task of a lesson: the learner writes their own sentences

NAMES = ["Ali", "Mia", "Sam", "Zara", "Leo", "Ana", "Kim", "Ben", "Noor", "Tom", "Lina", "Omar"]
TF = {"True": "@symtick", "False": "@symcross"}   # library pictures, not emoji


# ------------------------------------------------------------------ lesson format
def parse(src):
    """One lesson per block.  Lines:
    L id | title | objective
    W word | meaning | emoji          (six or more)
    G rule name | rule | example 1 / example 2
    g sentence with ___ | right | wrong, wrong | why
    T text title | kind
    > text line (as many as needed; a blank '>' starts a new paragraph)
    q question | right | wrong, wrong | why
    t statement | T or F | why
    o a sentence whose words are put in order
    s right spelling | wrong, wrong"""
    out, cur = [], None
    for raw in src.strip().splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"): continue
        tag, _, rest = line.strip().partition(" ")
        f = [x.strip() for x in rest.split("|")]
        if tag == "L":
            cur = {"id": f[0], "title": f[1], "obj": f[2], "W": [], "g": [], "q": [], "t": [], "o": [], "s": [], "text": [], "G": None, "T": None, "A": None, "l": [], "P": None, "tap": [], "B": None}; out.append(cur)
        # listening (optional):  A title | setting   then   a Speaker: words   and   l question | right | wrong, wrong | why
        elif tag == "A": cur["A"] = {"title": f[0], "set": f[1] if len(f) > 1 else "", "lines": []}
        elif tag == "a": who, _, said = rest.partition(":"); cur["A"]["lines"].append([who.strip(), said.strip()])
        elif tag == "l": cur["l"].append((f[0], f[1], [w.strip() for w in f[2].split(",")], f[3] if len(f) > 3 else ""))
        # writing (optional):  P task | reader | purpose | min-max sentences | min words   then   p mark-scheme point | key words; key words   and   M model answer
        elif tag == "P": lo, _, hi = f[3].partition("-"); cur["P"] = {"task": f[0], "reader": f[1], "purpose": f[2], "sent": [int(lo), int(hi or lo)], "words": int(f[4]), "pts": [], "model": ""}
        elif tag == "p": pt, _, kws = rest.partition(" | "); cur["P"]["pts"].append((pt.strip(), "|".join(k.strip() for k in kws.split(";"))))
        elif tag == "M": cur["P"]["model"] = rest.strip()
        # Stage 1 tap practice:  B book-track | what it is   then   b spoken prompt | right pic | wrong, wrong | praise
        #                        r word shown | right pic | wrong, wrong      k phrase to say | pic   (listen, say, hear yourself)
        elif tag == "B": cur["B"] = {"track": f[0], "about": f[1] if len(f) > 1 else "", "scene": [x.strip() for x in f[2].split(",")] if len(f) > 2 else []}   # scene: library pictures that set the scene of the recording
        elif tag == "b": cur["tap"].append({"part": "listen", "audio": "cup:" + (cur["B"]["track"] if "/" in cur["B"]["track"] else "ge1/" + cur["B"]["track"]), "say": f[0], "a": f[1], "w": [w.strip() for w in f[2].split(",")], "yes": f[3] if len(f) > 3 else "", "scene": cur["B"]["scene"]})
        elif tag == "r": cur["tap"].append({"part": "read", "show": f[0], "a": f[1], "w": [w.strip() for w in f[2].split(",")]})
        elif tag == "k": cur["tap"].append({"part": "speak", "show": f[0], "a": f[1]})
        elif tag == "e": cur["tap"].append({"part": "spell", "show": f[0], "a": f[1] if len(f) > 1 else f[0]})   # Stage 2: tap the letters to spell the word
        elif tag == "x": pass   # a weak example for the author's own check; not shown
        elif tag == "W": cur["W"].append((f[0], f[1], f[2] if len(f) > 2 else "📘"))
        elif tag == "G": cur["G"] = {"name": f[0], "rule": f[1], "ex": [e.strip() for e in f[2].split(" · " if " · " in f[2] else " / ")]}   # with " · " between the examples, a slash stands inside one
        elif tag == "g": cur["g"].append((f[0], f[1], [w.strip() for w in f[2].split(",")], f[3] if len(f) > 3 else ""))
        elif tag == "T": cur["T"] = {"title": f[0], "kind": f[1] if len(f) > 1 else "story"}
        elif tag == ">": cur["text"].append(rest.strip())
        elif tag == "q": cur["q"].append((f[0], f[1], [w.strip() for w in f[2].split(",")], f[3] if len(f) > 3 else ""))
        elif tag == "t": cur["t"].append((f[0], f[1].upper().startswith("T"), f[2] if len(f) > 2 else ""))
        elif tag == "o": cur["o"].append(rest.strip())
        elif tag == "s": cur["s"].append((f[0], [w.strip() for w in f[1].split(",")]))
        else: raise ValueError(f"unknown line: {line}")
    for L in out:
        L["paras"] = [t for t in L["text"] if t]     # every '>' line is one paragraph (or one line of a poem / dialogue)
        need = {"W": 6, "g": 7, "q": 5, "t": 3, "o": 3, "s": 4}
        for k, n in need.items(): assert len(L[k]) >= n, f"{L['id']}: needs {n} '{k}' lines (has {len(L[k])})"
        assert L["G"] and L["T"] and L["paras"], f"{L['id']}: grammar rule, text title and text are required"
        for s_, r, w, _ in L["g"]: assert "___" in s_ and r not in w, f"{L['id']}: bad grammar item {s_}"
        if L["A"]: assert len(L["A"]["lines"]) >= 4 and len(L["l"]) >= 4, f"{L['id']}: a listening needs 4+ lines and 4+ questions"
        if L["P"]: assert len(L["P"]["pts"]) >= 3 and L["P"]["model"], f"{L['id']}: a writing task needs 3+ mark-scheme points and a model"
    return out


# Stage 1 words said with no 'the' ("Find red.", "Find hello.")
BARE_S1 = {"hello", "goodbye", "red", "blue", "yellow", "green", "black", "white", "pink", "orange", "head", "shoulders", "knees", "toes", "read", "write",
           "sing", "happy", "surprised", "curious", "grass", "eyes", "ears", "hands", "feet", "big", "small", "hot", "cold", "loud", "quiet", "bread", "milk", "rice", "in", "on", "under", "run", "jump", "swim", "fly", "eat", "sleep", "blocks", "shoes", "socks", "eat", "dance", "games", "tv", "TV", "noodles", "soup", "chicken", "music", "milk", "throw", "catch", "roll", "hit", "kick", "bounce", "jump", "run", "swim", "fly", "water", "win", "next to", "paper", "scissors", "feed", "pick", "big", "see", "hear", "smell", "taste", "touch", "soft", "hard", "round", "long", "climb", "slide", "float", "drive", "fold", "stop", "go", "cry", "carry", "happy", "sunny", "rainy", "cloudy", "windy", "wake up", "people", "drink", "play", "paint", "rain", "water", "bees", "stay", "day", "morning", "night"}

# Stage 2 words said with no 'the' in the Unit Test (actions, places-words, numbers, describing words)
BARE_S1 |= {"next to", "between", "opposite", "behind", "in front of", "wave", "hop", "nod", "clap", "ride a bike", "balance", "cheer", "sad", "race", "clever",
            "fast", "dark", "bright", "travel", "walk", "one", "two", "three", "four", "five", "six", "eight", "ten", "count", "tall", "short", "won", "ate",
            "brave", "strong", "recycle", "today", "tomorrow", "cook", "Earth", "wings", "nuts", "roots", "women"}


def ctx_of(L):
    return f"{L['T']['title']}\n" + "\n".join(L["paras"])


# ------------------------------------------------------------------ question templates (from one lesson)
def tpl_mean(L, o, pics, young=False):
    W = L["W"]
    def t(r):
        w = pick(r, W); ws = r.sample([x for x in W if x[0] != w[0]], 2)
        return PIC(f"Tap the picture: “{w[0]}”." if young else f"Which word means “{w[1]}”?", w[0], [(x[0], f"“{x[0]}” means {x[1]}.") for x in ws], pics={x[0]: x[2] for x in [w] + ws} if pics else None, o=o, reason=f"“{w[0]}” means {w[1]}.")
    return t


def tpl_match(L, o):
    def t(r):
        ch = r.sample(L["W"], 3)
        return MT("Match each word to its meaning.", [(w, d) for w, d, _ in ch], o=o, reason="; ".join(f"{w} – {d}" for w, d, _ in ch) + ".")
    return t


def tpl_gram(items, o, d="M"):
    def t(r):
        s_, right, wr, why = pick(r, items)
        return MC(f"Choose the word that fits.  {s_}", right, [(w, why or "Check the rule again.") for w in wr], o=o, d=d, reason=why or f"The answer is “{right}”.")
    return t


def tpl_type(items, o):
    """typed gap fill (Stages 6–9): only single-word answers"""
    ok = [x for x in items if re.fullmatch(r"[A-Za-z'’-]+", x[1])]
    if not ok: return None
    def t(r):
        s_, right, wr, why = pick(r, ok)
        return S(f"Type the missing word.  {s_}", [right, right.lower()], o=o, d="H", reason=why or f"The answer is “{right}”.")
    return t


def tpl_read(L, items, o, d="M"):
    ctx = ctx_of(L)
    def t(r):
        q, right, wr, why = pick(r, items)
        return MC(f"Read “{L['T']['title']}”. {q}", right, [(w, why or "Look back at the text.") for w in wr], o=o, d=d, ctx=ctx, reason=why or f"The text tells us: {right}.")
    return t


def tpl_listen(L, items, o, d="M"):
    """a question answered by listening: the words are spoken by the browser and stay hidden until the learner has tried"""
    A = L["A"]; pay = {"title": A["title"], "set": A["set"], "lines": A["lines"]}
    def t(r):
        q, right, wr, why = pick(r, items)
        return MC(f"Listen to “{A['title']}”. {q}", right, [(w, why or "Listen again.") for w in wr], o=o, d=d, listen=pay, skill="Listening", reason=why or f"The speakers say: {right}.")
    return t


def writing(L, o):
    """the lesson's writing task (type 'para'): reader, purpose and a mark scheme; many different answers can be right"""
    P = L["P"]
    return Q.base("para", f"{P['task']}  Reader: {P['reader']}. Purpose: {P['purpose']}.", "VH", o, "Writing", sentences=P["sent"], minWords=P["words"], frame="",
                  rubric=[{"pt": p, "kw": [k]} for p, k in P["pts"]], need=max(2, len(P["pts"]) - 1), model=P["model"], partial=[], hint="Plan with key words first. Then check: who will read it, and have you done every part of the task?", ws=1)


def tpl_tf(L, items, o, d="H"):
    ctx = ctx_of(L)
    def t(r):
        st, ok, why = pick(r, items)
        return PIC(f"Read “{L['T']['title']}”. True or false?  “{st}”", "True" if ok else "False", [("False" if ok else "True", why or "Look back at the text.")], pics=TF, o=o, d=d, ctx=ctx, reason=why)
    return t


def tpl_order(items, o, d="H"):
    items = [x for x in items if 3 <= len(x.split()) <= 12]
    def t(r):
        s_ = pick(r, items); words = s_.split()
        return OD("Put the words in order to make a sentence.", words, o=o, d=d, reason=f"“{s_}”")
    return t


def tpl_spell(items, o):
    def t(r):
        right, wr = pick(r, items)
        return MC("Which word is spelt correctly?", right, [(w, f"The correct spelling is “{right}”.") for w in wr], o=o, reason=f"The correct spelling is “{right}”.")
    return t


def tpl_who(L, o):
    """a learner uses a word in a sentence – is it used correctly? (meaning in context)"""
    W = L["W"]
    def t(r):
        w = pick(r, W); other = pick(r, [x for x in W if x[0] != w[0]]); nm = pick(r, NAMES); ok = r.random() < 0.5
        meaning = w[1] if ok else other[1]
        return PIC(f"{nm} says: “‘{w[0].capitalize()}’ means {meaning}.” Is {nm} right?", "True" if ok else "False", [("False" if ok else "True", f"“{w[0]}” means {w[1]}.")], pics=TF, o=o, d="H", reason=f"“{w[0]}” means {w[1]}.")
    return t


# ------------------------------------------------------------------ sections and units
class ESection(YSection):
    def export(self, dur):
        x = super().export(dur)
        if getattr(self, "grq", None): x["grq"] = self.grq   # Stages 1–2: the grammar round (the Grammar page and its game in Practice)
        return x


def extend(st, L):
    """examplesN.py: EX = an example sentence, question and picture scene for each new word; GX = one more line of grammar help
    added to the lesson's rule (once). Returns the lesson's EX entries."""
    try: m = __import__(f"examples{st}")
    except ImportError: return {}
    gx = getattr(m, "GX", {}).get(L["id"])
    if gx and gx not in L["G"]["rule"]: L["G"]["rule"] += " " + gx
    return m.EX.get(L["id"], {})


def bank(st):
    """bankN.py: hand-written typed practice rounds and four-section Unit Tests (see bank6.py), or None"""
    try: return __import__(f"bank{st}")
    except ImportError: return None


class EUnit(YUnit):
    def __init__(self, n, title, strand, blurb, objectives, stage):
        super().__init__(n, title, strand, blurb, objectives, stage, "esl")
        self.pre = f"e{stage}u{n:02d}"; self.lessons = []
    def section(self, sid, title, objs):
        s = ESection(self, sid, title, objs); s.rng = random.Random(f"esl{self.stage}-{sid}"); self.sections.append(s); return s

    def add(self, L):
        st = self.stage; o = "O" + L["id"].split(".")[1]
        s = self.section(L["id"], L["title"], [o]); s.L = L
        s.words(*L["W"])
        ex = extend(st, L)
        for v in s.vocab:
            if v["w"] in ex: v["ex"], v["ask"], v["scene"] = ex[v["w"]]
        g_pool, g_res = L["g"][:-2], L["g"][-2:]
        q_pool, q_res = L["q"][:-1], L["q"][-1:]
        t_pool, t_res = L["t"][:-1], L["t"][-1:]
        s_pool, s_res = L["s"][:-1], L["s"][-1:]
        pics = st <= 5
        # two pause questions for the video (never reused anywhere else)
        own = getattr(bank(st), "STOPS", {}).get(L["id"]) if bank(st) else None   # Stage 7+: seven pause questions written for the video
        for q in own or []: s.check(dict(q))
        w0 = L["W"][0]; ws = L["W"][1:3]
        if not own: s.check(PIC(f"Tap the picture: “{w0[0]}”." if st <= 2 else f"Which word means “{w0[1]}”?", w0[0], [(x[0], f"“{x[0]}” means {x[1]}.") for x in ws], pics={x[0]: x[2] for x in [w0] + ws} if pics else None, o=o, reason=f"“{w0[0]}” means {w0[1]}."))
        q, right, wr, why = q_pool[0]
        if not own: s.check(MC(f"{q}", right, [(w, why or "Listen to the text again.") for w in wr], o=o, reason=why))
        q_pool = q_pool[1:]
        T = [tpl_mean(L, o, pics, young=st <= 2), tpl_match(L, o), tpl_gram(g_pool, o), tpl_read(L, q_pool, o), tpl_spell(s_pool, o)]
        deep = [tpl_tf(L, t_pool, o), tpl_order(L["o"], o)] + [tpl_mean(L, o, pics, young=True) if st <= 2 else tpl_who(L, o)] + [tpl_gram(g_pool, o, d="H")]   # Stage 1: no 'is X right about this meaning?' items
        if st >= 6:
            tt = tpl_type(g_pool, o)
            if tt: deep.append(tt)
        if L["A"]:   # listening lessons: listening comes first in Core and Practice; the last question is kept for the Unit Test
            T[0:0] = [tpl_listen(L, L["l"][:-1], o) for _ in range(3)]; deep.insert(0, tpl_listen(L, L["l"][:-1], o, d="H"))
        s.young(T, EXQ(tpl_gram(g_pool[:1], o)), deep)
        if L["A"]: self.ttpl(L["id"], tpl_listen(L, L["l"][-1:], o))
        if L["P"]: s.pools["p"].insert(0, finish(writing(L, o), f"{self.pre}s{s.n}w01"))   # the learner's own writing opens Practice
        bk = bank(st)
        if bk and self.n in getattr(bk, "TESTS", {}):   # rebuilt units listen to the licensed recordings only: drop browser-voice listening items
            for k in s.pools: s.pools[k] = [q for q in s.pools[k] if not (q.get("listen") and not q["listen"].get("audio"))]
            while len(s.pools["r"]) < 8 and any(q["type"] != "para" for q in s.pools["p"]):   # Core keeps 8 questions
                q = next(q for q in s.pools["p"] if q["type"] != "para"); s.pools["p"].remove(q); s.add("r", {**q, "id": None})
        if bk and L["id"] in bk.BANK:   # typed practice in rounds (bankN.py) replaces the template pools it names
            keep = next((q for q in s.pools["r"] + s.pools["p"] if q.get("ctx")), None)   # one question on the lesson text stays in Core
            for k, qs in bk.BANK[L["id"]].items():
                s.pools[k] = []
                if k == "r" and keep: s.add(k, {**keep, "id": None})
                for q in qs: s.add(k, q)
            kw = bk.BANK_KEEP_WRITING.get(L["id"])
            if kw and L["P"]: s.add(kw, writing(L, o))
        if st in (1, 2):   # Stages 1–2: Practice is one listen-and-tap round (book audio, read a word, say it; Stage 2 also spells by tapping letters); no typing
            pics_of = {w: "@" + w for w in {x for t in L["tap"] for x in [t["a"]] + t.get("w", [])}}
            def tq(t):
                if t["part"] == "speak": q = MC(f"Say: “{t['show']}”", t["show"], [], o=o, skill="Speaking")
                elif t["part"] == "spell": t = {**t, "say": t["show"][:1].upper() + t["show"][1:] + "."}; q = MC(f"Spell: “{t['show']}”", t["show"], [], o=o, skill="Writing")
                else: q = PIC(t["say"] if t["part"] == "listen" else f"Read and tap: “{t['show']}”", t["a"], t["w"], pics=pics_of, o=o, skill={"listen": "Listening", "read": "Reading"}[t["part"]], reason=t.get("yes", ""))
                q["tap"] = {k: t[k] for k in ("part", "say", "show", "yes", "scene") if t.get(k)}; q["tap"].setdefault("pic", {x[0]: x[2] for x in L["W"]}.get(t["a"], "@" + t["a"]) if t["part"] == "spell" else "@" + t["a"])
                if t.get("audio"): q["audio"] = t["audio"]
                return q
            def gq(g):   # grammar (the book's Use of English): read the sentence, tap the word that fits the gap; the rule sits above it
                q = MC(f"Read and tap the word: {g[0]}", g[1], [(w, g[3] or "Check the rule again.") for w in g[2][:2]], o=o, skill="Use of English", reason=g[3] or f"The answer is “{g[1]}”.")
                q["tap"] = {"part": "gram", "show": g[0], "pic": "@detective", "rule": L["G"]["name"], "ex": L["G"]["ex"][0] if L["G"]["ex"] else "", "why": L["G"]["rule"], "full": g[0].replace("___", g[1])}; return q
            taps = L["tap"]; test =[next(t for t in reversed(taps) if t["part"] == p) for p in ("listen", "read") if sum(t["part"] == p for t in taps) > 1]   # keep one for Practice
            words = [PIC(f"Tap the picture: “{w[0]}”." if w[0] in BARE_S1 else f"Find the {w[0]}.", w[0], [x[0] for x in L["W"] if x[0] != w[0]][:2], pics={x[0]: x[2] for x in L["W"]}, o=o, reason=f"“{w[0]}” means {w[1]}.") for w in L["W"]]
            for q in words: q["tap"] = {"part": "listen", "say": q["prompt"] if q["prompt"].startswith("Find") else q["_mc"][0][:1].upper() + q["_mc"][0][1:] + ".", "pic": {x[0]: x[2] for x in L["W"]}[q["_mc"][0]]}
            s.pools = {"r": [], "p": [], "a": [], "m": []}
            order = ["listen", "read", "spell", "speak"]
            core = [tq(t) for t in sorted((t for t in taps if t not in test), key=lambda t: order.index(t["part"]))] or words[:4]
            k = next((i for i, q in enumerate(core) if q.get("tap", {}).get("part") in ("spell", "speak")), len(core))
            core[k:k] = [gq(g) for g in g_pool[:2]]   # two grammar taps after listening and reading
            for q in core: s.add("r", q)
            s.grq = [finish(gq(g), f"{self.pre}s{s.n}g{i + 1:02d}") for i, g in enumerate(g_pool)]   # the grammar round: every practice grammar line of the lesson
            for q in words if taps else words[4:]: s.add("p", q)
            self.tpl = [x for x in self.tpl if x[0] != L["id"]]   # the Unit Test keeps to tap-the-picture too
            for t in test: self.ttpl(L["id"], (lambda q: lambda r: dict(q))(tq(t)))
            W = {w[0]: w[2] for w in L["W"]}; say1 = lambda w: f"Find the {w}." if w not in BARE_S1 else w[:1].upper() + w[1:] + "."
            def hear(r):   # Puddle says a word, tap its picture
                w, *x = r.sample(list(W), 3); q = PIC("Listen and tap.", w, x, pics=W, o=o, skill="Listening")
                q["tap"] = {"part": "hear", "say": say1(w)}; return q
            def look(r):   # look at a picture, tap its word (reading)
                w, *x = r.sample(list(W), 3); q = MC("Look. Tap the word.", w, x, o=o, skill="Reading")
                q["pic"] = W[w]; q["tap"] = {"part": "look"}; return q
            def sent(r):   # read a sentence, tap its picture
                k = r.choice([t for t in taps if t["part"] == "speak"]); x = r.sample([w for w in W if w != k["a"]], 2)
                q = PIC(f"Read and tap: “{k['show']}”", k["a"], x, pics={**W, k["a"]: "@" + k["a"]}, o=o, skill="Reading")
                q["tap"] = {"part": "read", "show": k["show"]}; return q
            sp = [x for x in L["s"] if x[0] in W] if st == 2 else []
            def spellT(r):   # look at a picture, tap the right spelling
                w, wrong = r.choice(sp)[:2]; q = MC("Look. Tap the right spelling.", w, list(wrong)[:2], o=o, skill="Writing")
                q["pic"] = W[w]; q["tap"] = {"part": "look"}; return q
            gt = lambda r: gq(pick(r, g_res))   # grammar is weighted twice: every paper tests Use of English
            self.ttpl(L["id"], gt, hear, gt, look, *([sent] if any(t["part"] == "speak" for t in taps) else []), *([spellT] if sp else []))
            self.lessons.append(L)
            return s
        # test-only items
        self.ttpl(L["id"], tpl_gram(g_res, o), tpl_read(L, q_res, o), tpl_tf(L, t_res, o), tpl_spell(s_res, o))
        if st >= 6:
            tt = tpl_type(g_res, o)
            if tt: self.ttpl(L["id"], tt)
        self.lessons.append(L)
        return s

    def eexport(self, titles, timing):
        """timing: {sid: {dur, src, poster, stops:[t, t], review:[[a,b],[a,b]], captions, chapters}} from the video render (or None)"""
        bk = bank(self.stage); own = bk and getattr(bk, "TESTS", {}).get(self.n)
        tests = [[finish(q, f"{self.pre}t{P}q{i + 1:02d}") for i, q in enumerate(paper)] for P, paper in zip("AB", own)] if own else self.tests()
        st = self.stage; prim = st <= 6
        secs = []
        for s in self.sections:
            x = s.export(180); tm = (timing or {}).get(s.sid)
            if tm:
                x["video"] = {"src": tm["src"], "poster": tm["poster"], "offset": 0, "dur": tm["dur"], "range": ""}
                x["captions"] = tm["captions"]; x["chapters"] = tm["chapters"]
                for i, stp in enumerate(x["stops"]):
                    stp["t"] = tm["stops"][i]; stp["review"] = tm["review"][i]; stp["note"] = "Pause question"; stp.pop("after", None)
            else:
                x["video"] = {"src": None, "offset": 0, "dur": 180, "range": ""}
                for i, stp in enumerate(x["stops"]): stp["t"] = 60 + 60 * i; stp["review"] = [0, 0]; stp.pop("after", None)
            x.pop("lesson", None)
            if not tm and getattr(self, "read", False):   # rebuilt lessons with no video yet: a reading lesson (words, grammar, text) with the two check questions
                L = s.L
                x["lesson"] = [{"k": "idea", "t": "New words", "p": [f"**{w}** – {d}" for w, d, _ in L["W"]]},
                               {"k": "method", "t": L["G"]["name"], "p": [L["G"]["rule"]] + [f"Example: {e}" for e in L["G"]["ex"]]},
                               {"k": "idea", "t": L["T"]["title"], "p": L["paras"]}]
                if L["A"]: x["lesson"].append({"k": "tip", "t": "Listening", "p": [f"In Practice you will listen to “{L['A']['title']}”. {L['A']['set']} Listen first: the words appear after you answer."]})
                if L["P"]: x["lesson"].append({"k": "tip", "t": "Your writing", "p": [L["P"]["task"], f"Reader: {L['P']['reader']}. Purpose: {L['P']['purpose']}."]})
                for i, stp in enumerate(x["stops"]): stp["t"] = i + 1; stp["after"] = (0, 2)[min(i, 1)]
            rd = bk and getattr(bk, "READ", {}).get(s.L["id"])
            if rd:   # Read: before → first reading → close reading with evidence → language in the text → read to write (bankN.READ)
                n = iter(range(1, 99)); fq = lambda q: finish(dict(q), f"{self.pre}s{s.n}e{next(n):02d}")
                x["rd"] = {**{k: rd[k] for k in ("genre", "purpose", "source", "before")}, "title": s.L["T"]["title"], "paras": s.L["paras"],
                             "first": fq(rd["first"]), "close": [fq(q) for q in rd["close"]], "lang": [fq(q) for q in rd["lang"]], "write": fq(rd["write"])}
            secs.append(x)
        segs = {}
        for s in secs:
            for o in s["objs"]: segs.setdefault(o, [s["id"], 0.0, s["video"]["dur"], s["title"]])
        lvl = "Primary" if prim else "Lower Secondary"
        fw = f"Cambridge {lvl} English as a Second Language ({'0057' if prim else '0876'}), Stage {st}"
        return {"course": {"id": f"s{20 + st}", "title": f"Camday – Cambridge {lvl} English as a Second Language — Stage {st}", "units": [{"n": i + 1, "t": t} for i, t in enumerate(titles)]},
                "unit": {"n": self.n, "stage": 20 + st, "title": self.title, "strandShort": self.strand, "blurb": self.blurb, "strand": self.strand,
                         "framework": fw, "subject": "esl", "esl": True, "young": st <= 4, **({"tiny": True} if st <= 2 else {})},   # Stage 1: big cards, questions read aloud
                "objectives": self.objectives, "sections": secs, "segments": segs, "sources": [],
                "tests": {"A": tests[0], "B": tests[1], "pass": 0.7},
                "mindmap": {"id": "root", "t": self.title, "sec": None, "kids": [{"id": f"k{i}", "t": L["title"], "d": L["obj"], "obj": "O" + L["id"].split(".")[1], "sec": L["id"]} for i, L in enumerate(self.lessons)]}}


def make_unit(stage, n, title, strand, blurb, lessons, read=False):
    objs = {f"O{L['id'].split('.')[1]}": {"code": f"Stage {stage} · {strand}", "sec": L["id"], "codeNote": "", "t": L["obj"]} for L in lessons}
    u = EUnit(n, title, strand, blurb, objs, stage); u.read = read
    for L in lessons: u.add(L)
    return u


# ------------------------------------------------------------------ video script
def _sp(x):
    """a heading made speakable: no slashes, no trailing '…' or doubled stops"""
    x = x.replace(" / ", " and ").replace("…", "").strip()
    return x.rstrip(".")


def _say(x):
    """written text made speakable: slashes become pauses or 'or', arrows become 'becomes'"""
    x = x.replace(" → ", " becomes ").replace(" / ", ", ")
    x = re.sub(r"\b(\w+) ?/ ?(\w+)\b", r"\1 or \2", x)
    return x


def _lc(x):
    return x if (x[:2] in ("I ", "I'") or x[1:2].isupper()) else x[:1].lower() + x[1:]


def _end(x):
    return x if x[-1:] in ".!?" else x + "."


def script(L, stage, unit_title):
    """scenes: [{k, say:[sentences], ...display}] – the narration of one lesson video"""
    W = L["W"]; G = L["G"]; T = L["T"]
    sc = [{"k": "title", "head": L["title"], "sub": f"Stage {stage} English · {unit_title}", "obj": L["obj"], "words": [[w, e] for w, _, e in W],
           "say": [f"Hello, and welcome to Camday English, Stage {stage}.", f"In this lesson: {_end(L['title'])}", _end(L['obj'])]}]
    for i in range(0, len(W), 3):
        grp = W[i:i + 3]
        say = ["Here are some new words." if i == 0 else "And some more words."]
        for w, d, e in grp: say += [f"{w.capitalize()}.", f"{d[0].upper() + d[1:]}."]
        if stage <= 5: say.append("Listen and say them. " + ' <break time="1.2s" /> '.join(w for w, _, _ in grp) + ".")
        sc.append({"k": "words", "items": grp, "say": say})
    sc.append({"k": "pause", "n": 1, "say": ["Time for a question. The video will stop.", "Which word means: " + W[0][1] + "?"]})
    sc.append({"k": "grammar", "head": G["name"], "rule": G["rule"], "ex": G["ex"],
               "say": [f"Now some grammar: {_end(_sp(G['name']))}", _say(G["rule"])] + [_end(f"For example: {e}".replace(" → ", " becomes ")) for e in G["ex"]]})
    paras = L["paras"]
    # the text: one scene per paragraph (or two short paragraphs together)
    chunks, cur = [], []
    for p in paras:
        cur.append(p)
        if sum(len(x) for x in cur) > (260 if stage <= 4 else 420): chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    for j, ch in enumerate(chunks):
        say = ([f"Now listen, and read along. {_end(T['title'])}"] if j == 0 else []) + [_say(p) for p in ch]
        sc.append({"k": "text", "head": T["title"], "kind": T["kind"], "paras": ch, "part": j, "say": say})
    q0 = L["q"][0]
    sc.append({"k": "pause", "n": 2, "say": ["Another question. The video will stop.", q0[0]]})
    sc.append({"k": "recap", "head": "What we learned", "items": [f"New words: " + ", ".join(w for w, _, _ in W[:6]), f"{G['name']}: {G['ex'][0]}", f"We read: {T['title']}"],
               "say": ["Well done!", "Today you learned new words, like " + ", ".join(w for w, _, _ in W[:3]) + ".", f"You practiced {_lc(_sp(G['name']))}.", f"And you read {_end(T['title'])}", "Now try the practice questions. See you next time!"]})
    return sc
