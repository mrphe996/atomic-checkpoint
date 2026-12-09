# -*- coding: utf-8 -*-
"""Maths and Science Stages 1–2 rebuilt on the Cambridge Primary Learner's Books (2nd edition): helpers shared by maths_book.py.
Every unit and lesson has the book's number and title; every text, picture, question and explanation is a Camday original.
Practice is played in the tap room (one tap, big pictures), so every question here is multiple choice (PIC / NUMS).
Pictures are CamDay drawings only, written '@name' (web/art*.js); no emoji."""
import json, os, re, subprocess
import maths as M
from maths import *   # the Stage 1–2 question templates (t_…), NUMS, PIC, EXQ, pick, near

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..", "..")
# things to count, compare and sort: all in the picture library
M.THINGS = THINGS = [("apple", "@apple"), ("star", "@star"), ("ball", "@ball"), ("book", "@book"), ("duck", "@duck"), ("car", "@car"), ("flower", "@flower"), ("cake", "@cake"), ("kite", "@kite"), ("hat", "@hat")]   # regular plurals only
M.YN = YN = {"Yes": "@symtick", "No": "@symcross"}
M.TALL = TALL = [("mouse", "@mouse", 1), ("cat", "@cat", 2), ("dog", "@dog", 3), ("boy", "@boy", 4), ("horse", "@horse", 5), ("elephant", "@elephant", 6), ("tree", "@tree", 7)]
M.HEAVY = HEAVY = [("leaf", "@leaf", 1), ("apple", "@apple", 2), ("book", "@book", 3), ("cat", "@cat", 4), ("boy", "@boy", 5), ("cow", "@cow", 6), ("elephant", "@elephant", 7)]
M.FRUITS = FRUITS = [("apples", "@apple"), ("bananas", "@banana"), ("lemons", "@lemon"), ("pears", "@pear"), ("oranges", "@orange")]
M.PETS = PETS = [("dogs", "@dog"), ("cats", "@cat"), ("fish", "@fish"), ("rabbits", "@rabbit"), ("birds", "@bird")]
# emoji written inside the older templates → the CamDay drawing that takes its place
EMO = {"🐦": "@bird", "🎈": "@balloon", "🐸": "@frog", "🦋": "@butterfly", "🍪": "@cookie", "🐞": "@ladybird", "✏️": "@pencil", "🪱": "@worm", "🐍": "@snake", "🎀": "@ribbon", "🟦": "@sqblue", "📅": "@calendar",
       "🔴": "@dotred", "🔵": "@dotblue", "⭐": "@star", "🌙": "@moon", "🍎": "@apple", "🍌": "@banana", "🐶": "@dog", "🐱": "@cat", "🐭": "@mouse", "🔺": "@trired", "🟢": "@dotgreen", "🟡": "@dotyellow", "🌸": "@flower",
       "🍃": "@leaf", "🟣": "@dotpurple", "🟠": "@dotorange", "⚫": "@dotblack", "🔟": "@tenrod", "🧦": "@socks", "🖐️": "@hands", "👜": "@bag", "👍": "@symtick", "👎": "@symcross",
       "🛏️": "@bed", "🛏": "@bed", "🪶": "@feather", "🍝": "@noodles", "🐰": "@rabbit", "🍒": "@cherry", "🟥": "@sqred", "⚽": "@ball", "🐟": "@fish", "⏰": "@clock", "🎲": "@dice", "🍅": "@tomato", "🍓": "@strawberry", "🐘": "@elephant", "📦": "@box", "🍇": "@grapes",
       "🏊": "@swim", "🐕": "@dog", "👉": "@sympoint", "👟": "@shoes", "🚌": "@bus", "🥄": "@spoon", "🪥": "@teeth", "🫗": "@jug",
       # the older Science videos' pause questions
       "🧤⚽": "@catch", "🗄️": "@desk", "🗄": "@desk", "☀️": "@sun", "☀": "@sun", "☁️": "@cloud", "☁": "@cloud", "⛈️": "@thunder", "⛈": "@thunder", "✋": "@hands", "➰": "@rubberband", "🌈": "@rainbow", "🌊": "@sea", "🌑": "@night",
       "🌳": "@tree", "🌿": "@plant", "🍖": "@chicken", "🏜️": "@desert", "🏜": "@desert", "🐈": "@cat", "🐒": "@monkey", "🐔": "@hen", "🐧": "@penguin", "🐫": "@camel", "👀": "@eyes", "👂": "@ears", "👃": "@nose", "👅": "@tongue",
       "👕": "@tshirt", "💡": "@bulb", "💧": "@water", "📄": "@paper", "📕": "@book", "📺": "@tv", "🔋": "@battery", "🔑": "@key", "🔔": "@bell", "🔦": "@torch", "🖼️": "@catdrawing", "🖼": "@catdrawing", "🗿": "@rock", "🙂": "@head",
       "🚗": "@car", "🚲": "@bike", "🟫": "@soil", "🤫": "@quiet", "🥕": "@carrot", "🥛": "@milk", "🥤": "@cup", "🦜": "@bird", "🦵": "@leg", "🦶": "@feet", "🧥": "@coat", "🧱": "@brick", "🧶": "@wool", "🧸": "@teddy",
       "🧽": "@sponge", "🪞": "@mirror", "🪟": "@window", "🪨": "@rock", "🪵": "@log", "🫷": "@rope", "🫸": "@trolley"}
PICTO = re.compile("[\U0001F000-\U0001FAFF☀-➿⬅-⭕⌚⌛⏩-⏺️]")


def art_names():
    return set(subprocess.run(["node", os.path.join(ROOT, "tools", "art-names.mjs")], capture_output=True, text=True, check=True).stdout.split())


def book_export(x, names):
    """the unit as the app needs it: no emoji, every '@name' a real drawing, every question one tap (mcq) with its tap-room card"""
    s = json.dumps(x, ensure_ascii=False)
    for e, a in sorted(EMO.items(), key=lambda p: -len(p[0])): s = s.replace(e, a)
    left = sorted(set(PICTO.findall(s))); assert not left, f"emoji left in {x['unit']['title']}: {left}"
    miss = sorted({m for m in re.findall(r"@([a-z][a-z0-9]*)", s)} - names); assert not miss, f"no such drawing: {miss}"
    x = json.loads(s); x["unit"]["tap"] = True
    for sec in x["sections"]:
        for q in sec["req"] + sec["prac"] + sec["adv"] + sec["more"] + [st["q"] for st in sec["stops"]]:
            assert q["type"] == "mcq", (q["id"], q["type"]); q["tap"] = {"part": "look", "show": q["prompt"]}
    for f in "AB":
        for q in x["tests"][f]: assert q["type"] == "mcq", (q["id"], q["type"]); q["tap"] = {"part": "look", "show": q["prompt"]}
    return x


class BUnit:
    """a unit of the book: lesson(sid, title, objective, blocks, words, T, deep) adds one lesson with its own objective"""
    def __init__(self, n, title, strand, blurb, stage, subj="maths"):
        self.u = YUnit(n, title, strand, blurb, {}, stage, subj); self.stage = stage; self.strand = strand
    def lesson(self, sid, title, objective, blocks, words, T, deep, ex=None):
        o = f"O{len(self.u.objectives) + 1}"
        self.u.objectives[o] = {"code": f"Stage {self.stage} · {self.strand}", "sec": sid, "codeNote": "", "t": objective}
        build_sec(self.u, sid, title, o, [b if b[0] != "check" else ("check", b[1](o)) for b in blocks], words, [t(o) for t in T], [t(o) for t in deep], EXQ((ex or T[0])(o)))
        return self


# ------------------------------------------------------------------ question makers: each takes the objective and returns a template
def say(nm, c, ok, why, fig=None):   # a child says something: right or not?
    return lambda o, r: PIC(f"{nm} says: “{c}” Is {nm} right?", "Yes" if ok else "No", [("No" if ok else "Yes", why)], pics=YN, o=o, d="H", reason=why, fig=fig)


def claim(maker):
    """maker(r) -> (statement, true?, why, fig or None)"""
    return lambda o: (lambda r: (lambda c, ok, why, fig: say(pick(r, NAMES), c, ok, why, fig)(o, r))(*maker(r)))


def W(fn, *a, **k):   # an older template with its settings, objective filled in later
    return lambda o: fn(o, *a, **k)


def q_numword(lo=0, hi=10):
    def mk(o):
        def t(r):
            n = r.randint(lo, hi); ws = [x for x in near(r, n, lo, hi, far=hi > 12) if x != n][:2] or [n + 1]
            if r.random() < 0.5: return PIC(f"Which word says {n}?", WORDS[n], [(WORDS[w], f"{WORDS[w].capitalize()} is {w}.") for w in ws], o=o, reason=f"{n} is {WORDS[n]}.")
            return NUMS(f"Which number is {WORDS[n]}?", n, ws, o=o, reason=f"{WORDS[n].capitalize()} is {n}.")
        return t
    return mk


def q_next(lo=0, hi=10):
    def mk(o):
        def t(r):
            n = r.randint(lo + 1, hi - 1); after = r.random() < 0.5; a = n + 1 if after else n - 1
            return NUMS(f"Which number comes just {'after' if after else 'before'} {n}?", a, [n + 2 if after else n - 2, n - 1 if after else n + 1], o=o,
                        fig={"kind": "numline", "min": max(0, n - 5), "max": max(0, n - 5) + 10, "mark": n}, reason=f"Count: {n - 1}, {n}, {n + 1}. Just {'after' if after else 'before'} {n} is {a}.")
        return t
    return mk


def q_oddeven(hi=10):
    def mk(o):
        def t(r):
            n = r.randint(1, hi); even = n % 2 == 0; nm, e = pick(r, THINGS)
            fig = {"kind": "emojis", "groups": [[e, n]], "per": 2, "size": 30}
            if r.random() < 0.6: return PIC(f"The {nm}s are in twos. Is {n} odd or even?", "even" if even else "odd", [("odd" if even else "even", "")], o=o, fig=fig,
                                            reason=f"{n} makes pairs with {'none left over, so it is even' if even else 'one left over, so it is odd'}.", hint="Is there one left without a partner?")
            ns = r.sample(range(1, hi + 1), 3); want = r.random() < 0.5
            if sum(x % 2 == 0 for x in ns) not in (1, 2): return None
            pool = [x for x in ns if (x % 2 == 0) == want]
            if len(pool) != 1: return None
            return NUMS(f"Which number is {'even' if want else 'odd'}?", pool[0], [x for x in ns if x != pool[0]], o=o, reason=f"{pool[0]} is {'even: it makes pairs with none left over' if want else 'odd: one is left over when you make pairs'}.")
        return t
    return mk


def q_estimate():
    def mk(o):
        def t(r):
            right = pick(r, [5, 10, 20]); n = right + r.choice([-1, 0, 1, 2 if right > 5 else 0]); nm, e = pick(r, THINGS)
            return NUMS(f"Do not count. About how many {nm}s are there?", right, [x for x in (5, 10, 20) if x != right], o=o, fig={"kind": "emojis", "groups": [[e, n]], "per": 7, "size": 26},
                        reason=f"There are {n} {nm}s. That is close to {right}. An estimate is a good guess.", hint="Look quickly. Is it a few, about ten, or about twenty?")
        return t
    return mk


def q_jump(hi=20, back=False, both=False):
    def mk(o):
        def t(r):
            dn = back or (both and r.random() < 0.5); b = r.randint(1, 5); a = r.randint(b, hi) if dn else r.randint(0, hi - b); ans = a - b if dn else a + b
            who = pick(r, ["frog", "rabbit", "bee"])
            return NUMS(f"The {who} starts at {a}. It jumps {'back' if dn else 'on'} {b}. Where does it land?", ans, [x for x in near(r, ans, 0, hi) if x != a][:2] or [ans + 2], o=o,
                        fig={"kind": "numline", "min": 0, "max": hi, "mark": a}, reason=f"Start at {a} and count {'back' if dn else 'on'} {b}: {a} {'−' if dn else '+'} {b} = {ans}.", hint=f"Put your finger on {a}. Make {b} jumps.")
        return t
    return mk


COINS = [1, 2, 5, 10]
COINFIG = lambda cs: {"kind": "ctable", "rows": [[["@coin%d" % c] for c in cs]], "rh": 84}   # each coin shows its own value
def q_money(hi=20):
    def mk(o):
        def t(r):
            k = r.randint(0, 3)
            if k == 0:
                cs = [pick(r, COINS) for _ in range(r.choice([2, 2, 3]))]; s = sum(cs)
                if s > hi: return None
                return NUMS(f"{pick(r, NAMES)} has these coins: {' and '.join(f'{c}c' for c in cs)}. How much money is that?", s, near(r, s, 1, hi + 2), o=o, fig=COINFIG(cs),
                            reason=f"{' + '.join(map(str, cs))} = {s}. That is {s}c.", hint="Start with the biggest coin and count on.")
            if k == 1:
                a, b = r.sample(COINS, 2)
                return PIC("Which coin is worth more?", f"{max(a, b)}c", [(f"{min(a, b)}c", f"{max(a, b)} is more than {min(a, b)}.")], o=o, reason=f"{max(a, b)}c is worth more than {min(a, b)}c. Look at the number, not the size of the coin.")
            if k == 2:
                (n1, e1), (n2, e2) = r.sample(THINGS[:8], 2); a, b = r.sample(range(2, hi), 2)
                return PIC(f"The {n1} costs {a}c. The {n2} costs {b}c. Which costs more?", n1 if a > b else n2, [(n2 if a > b else n1, "")], pics={n1: e1, n2: e2}, o=o, reason=f"{max(a, b)}c is more than {min(a, b)}c.")
            price = r.randint(3, hi - 1); have = price + r.choice([-2, -1, 0, 1, 2]); nm, e = pick(r, THINGS[:8]); ok = have >= price
            return PIC(f"The {nm} costs {price}c. {pick(r, NAMES)} has {have}c. Is that enough money?", "Yes" if ok else "No", [("No" if ok else "Yes", "")], pics=YN, o=o, d="H",
                       reason=f"{have}c is {'the same as' if have == price else 'more than' if ok else 'less than'} {price}c, so it is {'enough' if ok else 'not enough'}.")
        return t
    return mk


ROW = [("dog", "@dog"), ("cat", "@cat"), ("rabbit", "@rabbit"), ("frog", "@frog"), ("duck", "@duck"), ("pig", "@pig"), ("monkey", "@monkey"), ("mouse", "@mouse")]
def q_row(kinds=("first", "last", "between", "next", "left", "right")):
    """a row of animals: first / last / between / next to / on the left of / on the right of"""
    def mk(o):
        def t(r):
            row = r.sample(ROW, 4); k = pick(r, list(kinds))
            fig = {"kind": "ctable", "rows": [[[e] for _, e in row]], "rh": 84}; P = {n: e for n, e in row}; i = r.randint(1, 2)
            others = lambda right: [(n, "") for n, _ in row if n != right][:2]
            if k == "first": return PIC("The animals stand in a line. The line starts on the left. Which animal is first?", row[0][0], others(row[0][0]), pics=P, o=o, fig=fig, reason=f"The {row[0][0]} is at the start of the line, so it is first.")
            if k == "last": return PIC("The animals stand in a line. The line starts on the left. Which animal is last?", row[3][0], others(row[3][0]), pics=P, o=o, fig=fig, reason=f"The {row[3][0]} is at the end of the line, so it is last.")
            if k == "between": return PIC(f"Which animal is between the {row[i - 1][0]} and the {row[i + 1][0]}?", row[i][0], [(n, "") for n, _ in row if n not in (row[i][0], row[i - 1][0], row[i + 1][0])], pics=P, o=o, fig=fig,
                                          reason=f"The {row[i][0]} has the {row[i - 1][0]} on one side and the {row[i + 1][0]} on the other. It is between them.")
            if k == "left": return PIC(f"Which animal is on the left of the {row[i][0]}?", row[i - 1][0], [(row[i + 1][0], f"The {row[i + 1][0]} is on the right."), (row[(i + 2) % 4][0], "")][:2], pics=P, o=o, fig=fig, reason=f"The {row[i - 1][0]} is next to the {row[i][0]}, on its left.")
            if k == "right": return PIC(f"Which animal is on the right of the {row[i][0]}?", row[i + 1][0], [(row[i - 1][0], f"The {row[i - 1][0]} is on the left.")], pics=P, o=o, fig=fig, reason=f"The {row[i + 1][0]} is next to the {row[i][0]}, on its right.")
            far = row[3][0] if i == 1 else row[0][0]
            return PIC(f"Which animal is NOT next to the {row[i][0]}?", far, [(row[i - 1][0], f"The {row[i - 1][0]} is next to it."), (row[i + 1][0], f"The {row[i + 1][0]} is next to it.")], pics=P, o=o, d="H", fig=fig,
                       reason=f"The {row[i - 1][0]} and the {row[i + 1][0]} are next to the {row[i][0]}. The {far} is not.")
        return t
    return mk


STACK = [("book", "@book"), ("box", "@box"), ("cup", "@cup"), ("hat", "@hat"), ("ball", "@ball"), ("teddy", "@teddy"), ("apple", "@apple"), ("clock", "@clock")]
def q_stack():
    """three things one above the other: top / bottom / above / below / between"""
    def mk(o):
        def t(r):
            a, b, c = r.sample(STACK, 3); fig = {"kind": "ctable", "rows": [[[a[1]]], [[b[1]]], [[c[1]]]], "rh": 70}; P = {x[0]: x[1] for x in (a, b, c)}; k = r.randint(0, 4)
            ask, right, why = [("Which thing is at the top?", a, f"The {a[0]} is the highest, so it is at the top."), ("Which thing is at the bottom?", c, f"The {c[0]} is the lowest, so it is at the bottom."),
                               (f"Which thing is above the {b[0]}?", a, f"The {a[0]} is higher than the {b[0]}: it is above it."), (f"Which thing is below the {b[0]}?", c, f"The {c[0]} is lower than the {b[0]}: it is below it."),
                               (f"Which thing is between the {a[0]} and the {c[0]}?", b, f"The {b[0]} is in the middle, between the other two.")][k]
            return PIC(ask, right[0], [(x[0], "") for x in (a, b, c) if x is not right], pics=P, o=o, fig=fig, reason=why)
        return t
    return mk


def q_track(hi=10):
    """moving forwards and backwards along a numbered path"""
    def mk(o):
        def t(r):
            a = r.randint(2, hi - 3); n = r.randint(1, 3); fw = r.random() < 0.5; ans = a + n if fw else a - n
            if ans < 0 or ans > hi: return None
            return NUMS(f"The robot is on square {a}. It moves {n} square{'s' if n > 1 else ''} {'forwards' if fw else 'backwards'}. Which square is it on now?", ans, [a + n if not fw else a - n, a], o=o,
                        fig={"kind": "numline", "min": 0, "max": hi, "mark": a}, reason=f"{'Forwards means the numbers get bigger' if fw else 'Backwards means the numbers get smaller'}: {a} {'+' if fw else '−'} {n} = {ans}.")
        return t
    return mk


def q_turn():
    def mk(o):
        def t(r):
            front, back, left, right = r.sample(["door", "window", "tree", "table", "clock", "bed", "chair", "lamp"], 4); nm = pick(r, NAMES); k = r.randint(0, 3)
            setup = f"{nm} faces the {front}. The {back} is behind {nm}. The {left} is on the left and the {right} is on the right. "
            ask, ans, why = [("makes a whole turn", front, "A whole turn goes all the way round, back to the start."), ("makes a half turn", back, "A half turn makes you face the opposite way."),
                             ("turns to the left", left, "Turning left makes you face what was on your left."), ("turns to the right", right, "Turning right makes you face what was on your right.")][k]
            return PIC(setup + f"{nm} {ask}. What is {nm} facing now?", ans, [(x, "") for x in (front, back, left, right) if x != ans][:2], pics={x: "@" + x for x in (front, back, left, right)}, o=o, d="H", reason=why)
        return t
    return mk


GROUPS = {"animals": [("dog", "@dog"), ("cat", "@cat"), ("fish", "@fish"), ("frog", "@frog"), ("bird", "@bird"), ("horse", "@horse")], "fruit": [("apple", "@apple"), ("banana", "@banana"), ("pear", "@pear"), ("orange", "@orange"), ("lemon", "@lemon"), ("strawberry", "@strawberry")],
          "things to ride in": [("car", "@car"), ("bus", "@bus"), ("train", "@train"), ("boat", "@boat"), ("plane", "@plane"), ("bike", "@bike")], "clothes": [("hat", "@hat"), ("coat", "@coat"), ("dress", "@dress"), ("socks", "@socks"), ("shoes", "@shoes"), ("glove", "@glove")],
          "toys": [("ball", "@ball"), ("teddy", "@teddy"), ("doll", "@doll"), ("kite", "@kite"), ("robot", "@robot"), ("drum", "@drum")]}
def q_set():
    """sets: which one belongs, which one does not belong, what is the set called"""
    def mk(o):
        def t(r):
            g1, g2 = r.sample(list(GROUPS), 2); k = r.randint(0, 2)
            if k == 0:
                a = pick(r, GROUPS[g1]); ws = r.sample(GROUPS[g2], 2)
                return PIC(f"Which one belongs in the set of {g1}?", a[0], [(w[0], f"A {w[0]} belongs with the {g2}.") for w in ws], pics={x[0]: x[1] for x in [a] + ws}, o=o, reason=f"A {a[0]} is one of the {g1}.")
            if k == 1:
                same = r.sample(GROUPS[g1], 3); odd = pick(r, GROUPS[g2])
                return PIC("Three of these are a set. Which one does NOT belong?", odd[0], [(x[0], f"It belongs with the {g1}.") for x in same], pics={x[0]: x[1] for x in same + [odd]}, o=o, d="H",
                           reason=f"{', '.join(x[0] for x in same)} are all {g1}. The {odd[0]} is not.", hint="What is the same about three of them?")
            same = r.sample(GROUPS[g1], 3)
            return PIC("What is this set?", g1, [(g2, ""), (pick(r, [g for g in GROUPS if g not in (g1, g2)]), "")], o=o, fig={"kind": "ctable", "rows": [[[e] for _, e in same]], "rh": 84}, reason=f"They are all {g1}.")
        return t
    return mk


def q_venn(overlap=False):
    """a Venn diagram of names: who is in a circle, how many, where does a new one go"""
    VS = [("Has wings", ["bird", "bee", "duck", "butterfly", "hen"], "Lives in water", ["fish", "frog", "whale", "turtle"], ["duck"]),
          ("Has four legs", ["dog", "cat", "horse", "cow", "sheep"], "Can fly", ["bird", "bee", "butterfly", "plane"], []),
          ("Fruit", ["apple", "banana", "pear", "orange", "lemon"], "Red", ["tomato", "balloon", "strawberry", "apple"], ["apple", "strawberry"]),
          ("Has wheels", ["car", "bus", "bike", "train"], "Toys", ["doll", "teddy", "kite", "ball"], [])]
    def mk(o):
        def t(r):
            la, A, lb, B, both = pick(r, [v for v in VS if bool(v[4]) == overlap] or VS)
            both = [x for x in both]; a = r.sample([x for x in A if x not in both and x not in B], min(3, len([x for x in A if x not in both and x not in B])))
            b = r.sample([x for x in B if x not in both and x not in A], min(3, len([x for x in B if x not in both and x not in A]))); ab = [x for x in both if x in A or x in B][:2] if overlap else []
            fig = {"kind": "venn", "sets": [la, lb], "a": a, "b": b, "ab": ab}; k = r.randint(0, 3 if overlap else 2)
            if k == 0: return NUMS(f"How many are in the circle “{la}”?" + (" Count the middle part too." if ab else ""), len(a) + len(ab), near(r, len(a) + len(ab), 0, 8), o=o, fig=fig, reason=f"In “{la}”: {', '.join(a + ab)}. That is {len(a) + len(ab)}.")
            if k == 1:
                x = pick(r, a); return PIC(f"Look at the Venn diagram. Which circle is the {x} in?", la, [(lb, f"The {x} is not in “{lb}”.")], o=o, fig=fig, reason=f"The {x} is inside the circle “{la}”.")
            if k == 2:
                x = pick(r, b); return PIC(f"Which one is in the circle “{lb}”?", x, [(y, f"The {y} is in “{la}”.") for y in a[:2]], o=o, fig=fig, reason=f"The {x} is inside the circle “{lb}”.")
            x = pick(r, ab); return PIC(f"The {x} is in the middle, where the circles cross. What does that tell us?", f"It is in both sets", [(f"It is only in “{la}”", ""), ("It is in no set", "")], o=o, d="H", fig=fig,
                                        reason=f"The middle part belongs to both circles: the {x} fits “{la}” and “{lb}”.")
        return t
    return mk


def q_carroll():
    """a Carroll diagram: two boxes, 'is' and 'is not'"""
    CS = [("an animal", "animals", "fruit"), ("a toy", "toys", "clothes"), ("fruit", "fruit", "things to ride in"), ("something to ride in", "things to ride in", "animals")]
    def mk(o):
        def t(r):
            lab, g1, g2 = pick(r, CS); yes = r.sample(GROUPS[g1], r.randint(2, 4)); no = r.sample(GROUPS[g2], r.randint(1, 3))
            head = lab[0].upper() + lab[1:]; fig = {"kind": "ctable", "cols": [head, "Not " + lab], "rows": [[[e for _, e in yes], [e for _, e in no]]], "rh": 84}; k = r.randint(0, 2)
            if k == 0: return NUMS(f"Look at the Carroll diagram. How many are in the box “{head}”?", len(yes), near(r, len(yes), 0, 6), o=o, fig=fig, reason=f"Count the pictures in the box “{head}”: {len(yes)}.")
            if k == 1: return NUMS(f"Look at the Carroll diagram. How many are in the box “Not {lab}”?", len(no), near(r, len(no), 0, 6), o=o, fig=fig, reason=f"Count the pictures in the box “Not {lab}”: {len(no)}.")
            new = pick(r, [x for x in GROUPS[g1] if x not in yes] or yes); other = pick(r, GROUPS[g2])
            x, box = (new, head) if r.random() < 0.5 else (other, "Not " + lab)
            return PIC(f"Which box does the {x[0]} go in?", box, [(head if box != head else "Not " + lab, "")], o=o, d="H", fig=fig, reason=f"A {x[0]} is {'' if box == head else 'not '}{lab}, so it goes in “{box}”.")
        return t
    return mk


def q_table(what="list"):
    """a list or a table of numbers: read one row, most, fewest, how many altogether"""
    def mk(o):
        def t(r):
            cats = r.sample(FRUITS if r.random() < 0.5 else PETS, 3); vals = r.sample(range(1, 9), 3); k = r.randint(0, 3)
            fig = {"kind": "ctable", "cols": ["", "How many"], "rows": [[c.capitalize(), str(v)] for (c, _), v in zip(cats, vals)], "rh": 46}; P = {c: e for c, e in cats}
            if k == 0:
                i = r.randrange(3); return NUMS(f"Look at the table. How many {cats[i][0]}?", vals[i], near(r, vals[i], 0, 10), o=o, fig=fig, reason=f"Find the row “{cats[i][0].capitalize()}” and read the number: {vals[i]}.")
            if k in (1, 2):
                j = max(range(3), key=lambda x: vals[x]) if k == 1 else min(range(3), key=lambda x: vals[x])
                return PIC(f"Look at the table. Which has the {'most' if k == 1 else 'fewest'}?", cats[j][0], [(c, "") for c, _ in cats if c != cats[j][0]], pics=P, o=o, fig=fig, reason=f"{vals[j]} is the {'largest' if k == 1 else 'smallest'} number in the table.")
            i, j = r.sample(range(3), 2)
            return NUMS(f"Look at the table. How many {cats[i][0]} and {cats[j][0]} altogether?", vals[i] + vals[j], near(r, vals[i] + vals[j], 0, 18), o=o, d="H", fig=fig, reason=f"{vals[i]} + {vals[j]} = {vals[i] + vals[j]}.")
        return t
    return mk


S3D = [("ball", "@ball", "sphere"), ("orange", "@orange", "sphere"), ("globe", "@globe", "sphere"), ("gift box", "@gift", "cube"), ("box", "@box", "cube"), ("drum", "@drum", "cylinder"), ("ice-cream cone", "@icecream", "cone"), ("book", "@book", "cuboid")]
PROP = {"sphere": ("rolls", "cannot be stacked", 0), "cube": ("slides", "stacks well", 6), "cuboid": ("slides", "stacks well", 6), "cylinder": ("rolls and slides", "stacks on its flat faces", 2), "cone": ("rolls in a circle", "has a point at the top", 1), "pyramid": ("slides", "has a point at the top", 5)}
def q_3d(names=("sphere", "cube", "cylinder", "cone"), faces=False):
    def mk(o):
        def t(r):
            k = r.randint(0, 3 if faces else 2); pool = [x for x in S3D if x[2] in names]
            if k == 0:
                a = pick(r, pool); ws = [n for n in names if n != a[2]]; r.shuffle(ws)
                return PIC(f"What shape is the {a[0]}?", a[2], [(w, "") for w in ws[:2]], pics={n: "@" + n for n in names if n in ("sphere", "cube", "cylinder", "cone", "pyramid")} if all(n in ("sphere", "cube", "cylinder", "cone", "pyramid") for n in [a[2]] + ws[:2]) else None, o=o, pic=a[1], reason=f"The {a[0]} is a {a[2]}.")
            if k == 1:
                n = pick(r, list(names)); a = pick(r, [x for x in pool if x[2] == n] or pool); ws = [x for x in pool if x[2] != a[2]]
                if len(ws) < 2: return None
                ws = r.sample(ws, 2)
                return PIC(f"Which one is a {a[2]}?", a[0], [(w[0], f"The {w[0]} is a {w[2]}.") for w in ws], pics={x[0]: x[1] for x in [a] + ws}, o=o, reason=f"The {a[0]} is a {a[2]}.")
            if k == 2:
                roll = r.random() < 0.5; yes = [n for n in names if ("roll" in PROP[n][0]) == roll]; no = [n for n in names if ("roll" in PROP[n][0]) != roll]
                if not yes or not no: return None
                a = pick(r, yes)
                return PIC(f"Which shape {'can roll' if roll else 'cannot roll'}?", a, [(w, f"A {w} {PROP[w][0]}.") for w in no[:2]], pics={n: "@" + n for n in [a] + no[:2]} if all(n != "cuboid" for n in [a] + no[:2]) else None, o=o, d="H",
                           reason=f"A {a} {PROP[a][0]}. " + ("A curved surface lets a shape roll." if roll else "It has only flat faces, so it slides."))
            n = pick(r, [x for x in names if x != "sphere"])
            return NUMS(f"How many flat faces does a {n} have?", PROP[n][2], [x for x in (0, 1, 2, 5, 6, 4) if x != PROP[n][2]][:2], o=o, d="H", pic="@" + n if n != "cuboid" else None, reason=f"A {n} has {PROP[n][2]} flat face{'s' if PROP[n][2] != 1 else ''}.")
        return t
    return mk


def q_2d(names=("circle", "triangle", "square", "rectangle"), corners=True):
    def mk(o):
        def t(r):
            k = r.randint(0, 3); poly = [n for n in names if n != "circle"]
            if k == 0 and "circle" in names and r.random() < 0.3: return PIC("Which shape has a curved side and no corners?", "circle", [(w, f"A {w} has {SIDES[w]} straight sides.") for w in r.sample(poly, 2)], pics={n: "@" + n for n in names} if all(n in ("circle", "triangle", "square", "rectangle") for n in names) else None, o=o, reason="A circle is one curved line. It has no corners.")
            n = pick(r, poly)
            if k <= 1: return M.t_shape_name(o, poly)(r)
            if k == 2: return M.t_sides(o, poly, "corners" if corners and r.random() < 0.5 else "sides")(r)
            ws = [w for w in poly if SIDES[w] != SIDES[n]]
            if not ws: return None
            return PIC(f"Which shape has {SIDES[n]} sides?", n, [(w, f"A {w} has {SIDES[w]} sides.") for w in ws[:2]] + ([("circle", "A circle has no straight sides.")] if "circle" in names and len(ws) < 2 else []), o=o, d="H", reason=f"A {n} has {SIDES[n]} sides.")
        return t
    return mk


def q_half(amount=False, hi=10):
    def mk(o):
        def t(r):
            if not amount: return M.t_half_shape(o)(r)
            n = 2 * r.randint(1, hi // 2); nm, e = pick(r, THINGS); k = r.randint(0, 1)
            if k == 0: return NUMS(f"What is half of {n} {nm}s?", n // 2, near(r, n // 2, 0, hi), o=o, fig={"kind": "emojis", "groups": [[e, n // 2], [e, n // 2]], "per": max(1, n // 2), "size": 30},
                                   reason=f"Share {n} into 2 equal groups: {n // 2} and {n // 2}. Half of {n} is {n // 2}.")
            a = r.randint(1, hi // 2); b = a + r.choice([0, 0, 1, -1])
            if b < 1: return None
            return PIC(f"{pick(r, NAMES)} shares some {nm}s: {a} in one group and {b} in the other. Is that a half each?", "Yes" if a == b else "No", [("No" if a == b else "Yes", "")], pics=YN, o=o, d="H",
                       fig={"kind": "emojis", "groups": [[e, a], [e, b]], "per": 6, "size": 30}, reason="Two halves must be equal." + (f" {a} and {b} are equal." if a == b else f" {a} and {b} are not equal."))
        return t
    return mk


LONG = [("pencil", "@pencil"), ("worm", "@worm"), ("snake", "@snake"), ("ribbon", "@ribbon"), ("ruler", "@ruler"), ("spoon", "@spoon")]
def q_length():
    def mk(o):
        def t(r):
            (n1, e1), (n2, e2) = r.sample(LONG, 2); a, b = r.sample(range(2, 10), 2); k = r.randint(0, 2)
            fig = {"kind": "ctable", "side": True, "rows": [[n1.capitalize(), ["@sqblue"] * a], [n2.capitalize(), ["@sqblue"] * b]], "rh": 50}
            if k == 0: return NUMS(f"Each cube is one unit. How many cubes long is the {n1}?", a, near(r, a, 1, 11), o=o, fig=fig, reason=f"Count the cubes next to “{n1.capitalize()}”: {a}.")
            if k == 1:
                lg = r.random() < 0.5; right = n1 if (a > b) == lg else n2
                return PIC(f"Which is {'longer' if lg else 'shorter'}?", right, [(n2 if right == n1 else n1, "")], pics={n1: e1, n2: e2}, o=o, fig=fig, reason=f"The {n1} is {a} cubes long and the {n2} is {b} cubes long, so the {right} is {'longer' if lg else 'shorter'}.")
            return NUMS(f"How many cubes longer is the {n1 if a > b else n2} than the {n2 if a > b else n1}?", abs(a - b), near(r, abs(a - b), 0, 9), o=o, d="H", fig=fig, reason=f"{max(a, b)} − {min(a, b)} = {abs(a - b)} cubes.")
        return t
    return mk


def q_tool():
    TOOLS = [("how long a table is", "ruler", "@ruler"), ("how heavy an apple is", "scales", "@scales"), ("how much water a cup holds", "cup", "@cup"), ("what time it is", "clock", "@clock"), ("what day it is", "calendar", "@calendar")]
    def mk(o):
        def t(r):
            what, tool, e = pick(r, TOOLS); ws = r.sample([x for x in TOOLS if x[1] != tool], 2)
            return PIC(f"What do we use to find out {what}?", tool, [(w[1], f"We use a {w[1]} to find out {w[0]}.") for w in ws], pics={x[1]: x[2] for x in [(what, tool, e)] + ws}, o=o, reason=f"We use a {tool} to find out {what}.")
        return t
    return mk


def q_mass():
    def mk(o):
        def t(r):
            k = r.randint(0, 2)
            if k == 0: return M.t_compare_size(o, HEAVY, "heaviest", "lightest")(r)
            a, b = r.sample(HEAVY, 2); hv = max(a, b, key=lambda x: x[2]); lt = min(a, b, key=lambda x: x[2])
            if k == 1: return PIC(f"A {a[0]} is on one side of the balance and a {b[0]} is on the other. Which side goes down?", f"the {hv[0]}", [(f"the {lt[0]}", f"The {lt[0]} is lighter, so its side goes up.")], pics={f"the {a[0]}": a[1], f"the {b[0]}": b[1]}, o=o, pic="@balance",
                                  reason=f"The {hv[0]} is heavier. The heavier side goes down.")
            n = r.randint(2, 9); m = n + r.choice([-1, 1, 2]); x = pick(r, THINGS[:6]); y = pick(r, [t_ for t_ in THINGS[:6] if t_ != x])
            return PIC(f"A {x[0]} balances {n} cubes. A {y[0]} balances {m} cubes. Which is heavier?", x[0] if n > m else y[0], [(y[0] if n > m else x[0], "")], pics={x[0]: x[1], y[0]: y[1]}, o=o, d="H", reason=f"{max(n, m)} cubes is more than {min(n, m)} cubes, so the {x[0] if n > m else y[0]} is heavier.")
        return t
    return mk


def q_capacity():
    def mk(o):
        def t(r):
            k = r.randint(0, 2); (n1, c1), (n2, c2) = r.sample([("cup", 2), ("spoon", 1), ("plastic bottle", 4), ("box", 6), ("bag", 5)], 2); P = {"cup": "@cup", "spoon": "@spoon", "plastic bottle": "@plasticbottle", "box": "@box", "bag": "@bag"}
            if k == 0:
                more = r.random() < 0.5; right = n1 if (c1 > c2) == more else n2
                return PIC(f"Which holds {'more' if more else 'less'}?", right, [(n2 if right == n1 else n1, "")], pics={n1: P[n1], n2: P[n2]}, o=o, reason=f"A {n1 if c1 > c2 else n2} is bigger inside, so it holds more than a {n2 if c1 > c2 else n1}.")
            if k == 1:
                a, b = r.sample(range(2, 9), 2); nm = pick(r, NAMES)
                return PIC(f"{nm} fills a red pot with {a} cups of water and a blue pot with {b} cups. Which pot holds more?", "the red pot" if a > b else "the blue pot", [("the blue pot" if a > b else "the red pot", "")], o=o, d="H", reason=f"{max(a, b)} cups is more than {min(a, b)} cups.")
            st = pick(r, [("full", "There is no room for any more."), ("empty", "There is nothing in it."), ("half full", "The water comes half way up.")])
            return PIC(f"A cup is {st[0]}. Which sentence is true?", st[1], [(x[1], "") for x in [("full", "There is no room for any more."), ("empty", "There is nothing in it."), ("half full", "The water comes half way up.")] if x[0] != st[0]], o=o, reason=f"{st[0].capitalize()}: {st[1].lower()}")
        return t
    return mk


def q_days():
    def mk(o):
        def t(r):
            k = r.randint(0, 3); i = r.randint(0, 6)
            if k <= 1: return M.t_day_after(o)(r)
            if k == 2:
                a = DAYS[(i + 2) % 7]; return PIC(f"Today is {DAYS[i]}. What day is it tomorrow?", DAYS[(i + 1) % 7], [(a, ""), (DAYS[(i - 1) % 7], "That was yesterday.")], o=o, reason=f"Tomorrow is the day after today: {DAYS[(i + 1) % 7]}.")
            return PIC(f"Today is {DAYS[i]}. What day was it yesterday?", DAYS[(i - 1) % 7], [(DAYS[(i + 1) % 7], "That is tomorrow."), (DAYS[(i - 2) % 7], "")], o=o, d="H", reason=f"Yesterday is the day before today: {DAYS[(i - 1) % 7]}.")
        return t
    return mk


def q_daytime():
    EV = [("wake up", "morning"), ("eat breakfast", "morning"), ("eat lunch", "afternoon"), ("come home from school", "afternoon"), ("eat dinner", "evening"), ("go to bed", "night"), ("see the moon and stars", "night"), ("see the sun come up", "morning")]
    def mk(o):
        def t(r):
            a, b = r.sample(EV, 2); order = ["morning", "afternoon", "evening", "night"]
            if r.random() < 0.5 or a[1] == b[1]:
                return PIC(f"When do most children {a[0]}?", "in the " + a[1] if a[1] != "night" else "at night", [("in the " + x if x != "night" else "at night", "") for x in order if x != a[1]][:2], o=o, reason=f"Most children {a[0]} {'in the ' + a[1] if a[1] != 'night' else 'at night'}.")
            first = a if order.index(a[1]) < order.index(b[1]) else b
            return PIC(f"Which comes first in the day?", first[0], [((b if first is a else a)[0], "")], o=o, d="H", reason=f"We {first[0]} in the {first[1]}; that comes before the {(b if first is a else a)[1]}.")
        return t
    return mk


def q_seq(step=2, hi=20):
    """number patterns: count in twos / tens, what comes next"""
    def mk(o):
        def t(r):
            a = r.choice(range(0, max(1, hi - 4 * step) + 1, 1 if step == 1 else step if r.random() < 0.7 else 1)); seq = [a + i * step for i in range(4)]
            if seq[-1] + step > hi + step: return None
            return NUMS(f"What comes next? {', '.join(map(str, seq))}, …", seq[-1] + step, [seq[-1] + 1 if step > 1 else seq[-1] + 2, seq[-1] + step + 1], o=o, reason=f"The numbers go up in {step}s: after {seq[-1]} comes {seq[-1] + step}.", hint=f"How many more each time?")
        return t
    return mk


# ------------------------------------------------------------------ kinds of exercise the Workbooks practise (our own numbers, stories and pictures)
ORD = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th", "10th"]
def q_ordinal(n=5):
    """ordinal numbers in a line that starts on the left"""
    def mk(o):
        def t(r):
            row = r.sample(ROW, min(n, 5)); i = r.randrange(len(row)); fig = {"kind": "ctable", "rows": [[[e] for _, e in row]], "rh": 80}; P = {x: e for x, e in row}
            if r.random() < 0.5: return PIC(f"The line starts on the left. Which animal is {ORD[i]}?", row[i][0], [(x, "") for x, _ in row if x != row[i][0]][:2], pics=P, o=o, fig=fig, reason=f"Count from the left: the {row[i][0]} is {ORD[i]}.")
            ws = [ORD[j] for j in range(len(row)) if j != i]; r.shuffle(ws)
            return PIC(f"The line starts on the left. Where is the {row[i][0]}?", ORD[i], [(w, "") for w in ws[:2]], o=o, fig=fig, reason=f"Count from the left: 1st, 2nd, 3rd… The {row[i][0]} is {ORD[i]}.")
        return t
    return mk


def q_partwhole(hi=10):
    """part–whole: the whole and one part are known, or both parts are known"""
    def mk(o):
        def t(r):
            w = r.randint(3, hi); a = r.randint(1, w - 1); c = w - a; k = r.randint(0, 2)
            fig = {"kind": "ctable", "cols": ["Whole", "Part", "Part"], "rows": [[str(w) if k else "?", str(a), str(c) if k != 1 else "?"]], "rh": 54}
            if k == 0: return NUMS(f"The parts are {a} and {c}. What is the whole?", w, near(r, w, 0, hi + 2), o=o, fig=fig, reason=f"Put the parts together: {a} + {c} = {w}.")
            if k == 1: return NUMS(f"The whole is {w}. One part is {a}. What is the other part?", c, near(r, c, 0, hi), o=o, fig=fig, reason=f"{a} and {c} make {w}, so the other part is {c}.")
            right = f"{a} + {c} = {w}"; ws = [f"{w} + {a} = {c}", f"{a} + {w} = {c}"]
            return PIC("Which number sentence matches the part–whole diagram?", right, [(x, "The whole is the total: it comes after the equals sign.") for x in ws], o=o, d="H", fig=fig, reason=f"Part + part = whole: {right}.")
        return t
    return mk


def q_story(hi=10):
    """a short number story: add or take away, and choose the number sentence"""
    PL = [("books on a shelf", "puts", "more on the shelf", "takes", "off the shelf"), ("birds in a tree", "sees", "more fly in", "sees", "fly away"), ("cars in a car park", "sees", "more drive in", "sees", "drive away"), ("apples in a bowl", "puts", "more in the bowl", "eats", "of them")]
    def mk(o):
        def t(r):
            what, v1, more, v2, less = pick(r, PL); nm = pick(r, NAMES); add = r.random() < 0.5; a = r.randint(3, hi - 2); b_ = r.randint(1, min(6, hi - a)) if add else r.randint(1, a - 1); ans = a + b_ if add else a - b_
            story = f"There are {a} {what}. {nm} {v1 if add else v2} {b_} {more if add else less}."
            if r.random() < 0.6: return NUMS(story + f" How many {what.split()[0]} are there now?", ans, [x for x in (a - b_ if add else a + b_, ans + 1, ans - 1) if x >= 0 and x != ans][:2], o=o, reason=f"{a} {'+' if add else '−'} {b_} = {ans}.", hint="Is the number getting bigger or smaller?")
            right = f"{a} {'+' if add else '−'} {b_} = {ans}"
            return PIC(story + " Which number sentence tells the story?", right, [(f"{a} {'−' if add else '+'} {b_} = {a - b_ if add else a + b_}", "Read again: does the number of things go up or down?")], o=o, d="H", reason=f"{'More come, so we add' if add else 'Some go, so we subtract'}: {right}.")
        return t
    return mk


def q_bridge():
    """adding through ten: 8 + 5 = 8 + 2 + 3"""
    def mk(o):
        def t(r):
            a = r.randint(6, 9); b_ = r.randint(11 - a, 9 - (a - 6)) if 11 - a <= 9 - (a - 6) else 11 - a; to10 = 10 - a; rest = b_ - to10
            if rest < 1 or a + b_ > 20: return None
            if r.random() < 0.5: return NUMS(f"{a} + {b_}: first make ten. {a} + ? = 10", to10, [rest, to10 + 1] if rest != to10 else [to10 + 1, to10 - 1], o=o, fig=TFIG(a), reason=f"{a} + {to10} = 10. Then add the other {rest}: 10 + {rest} = {a + b_}.")
            return NUMS(f"{a} + {b_} = {a} + {to10} + {rest} = ?", a + b_, near(r, a + b_, 10, 20), o=o, d="H", reason=f"{a} + {to10} = 10, and 10 + {rest} = {a + b_}.")
        return t
    return mk
TFIG = lambda n: {"kind": "tenframe", "n": n, "of": 10}


def q_groups2(k=2, hi=10):
    """counting in twos (or fives, tens) in a story"""
    TH = {2: [("pair of socks", "socks", "@socks"), ("bike", "wheels", "@bike"), ("bird", "wings", "@bird")], 5: [("hand", "fingers", "@hands")], 10: [("box of ten pencils", "pencils", "@pencil")]}
    def mk(o):
        def t(r):
            nm, part, e = pick(r, TH[k]); n = r.randint(2, hi)
            return NUMS(f"One {nm} has {k} {part}. How many {part} do {n} {nm.replace('pair', 'pairs').replace('box', 'boxes') if nm.startswith(('pair', 'box')) else nm + 's'} have?", k * n, [k * n + k, k * n - 1 if k > 1 else k * n + 2], o=o,
                        fig={"kind": "emojis", "groups": [[e, n]], "per": 5, "size": 34}, reason=f"Count in {k}s, {n} times: {', '.join(str(k * i) for i in range(1, n + 1))}.", hint=f"Count in {k}s.")
        return t
    return mk


def q_hotcold():
    HC = [("ice cream", "@icecream", "cold"), ("the sun", "@sun", "hot"), ("a cup of tea", "@cup", "hot"), ("a snowy night", "@night", "cold"), ("a lamp that is on", "@lamp", "hot"), ("water from the fridge", "@water", "cold")]
    def mk(o):
        def t(r):
            a = pick(r, HC); want = pick(r, ["hot", "cold"]); yes = [x for x in HC if x[2] == want]; no = [x for x in HC if x[2] != want]
            if r.random() < 0.5: return PIC(f"Is {a[0]} hot or cold?", a[2], [("cold" if a[2] == "hot" else "hot", "")], o=o, pic=a[1], reason=f"{a[0].capitalize()} is {a[2]}. Temperature tells us how hot or cold something is.")
            x = pick(r, yes); ws = r.sample(no, 2)
            return PIC(f"Which one is {want}?", x[0], [(w[0], f"{w[0].capitalize()} is {w[2]}.") for w in ws], pics={y[0]: y[1] for y in [x] + ws}, o=o, reason=f"{x[0].capitalize()} is {want}.")
        return t
    return mk


def q_months():
    def mk(o):
        def t(r):
            i = r.randrange(12); k = r.randint(0, 2); n = 1 if k < 2 else 2; fw = k != 1; a = MONTHS[(i + n) % 12] if fw else MONTHS[(i - n) % 12]
            ask = f"This month is {MONTHS[i]}. What month {'will it be next month' if k == 0 else 'was it last month' if k == 1 else 'will it be in 2 months’ time'}?"
            return PIC(ask, a, [(x, "") for x in (MONTHS[(i - n) % 12] if fw else MONTHS[(i + n) % 12], MONTHS[(i + 3) % 12]) if x != a], o=o, d="H" if k == 2 else "M", pic="@calendar",
                       reason=f"The months go … {MONTHS[(i - 1) % 12]}, {MONTHS[i]}, {MONTHS[(i + 1) % 12]}, {MONTHS[(i + 2) % 12]} …")
        return t
    return mk


def q_days2():
    def mk(o):
        def t(r):
            i = r.randrange(7); fw = r.random() < 0.5; a = DAYS[(i + 2) % 7] if fw else DAYS[(i - 2) % 7]
            return PIC(f"Today is {DAYS[i]}. What day {'will it be in 2 days’ time' if fw else 'was it 2 days ago'}?", a, [(x, "") for x in (DAYS[(i + 1) % 7] if fw else DAYS[(i - 1) % 7], DAYS[(i - 2) % 7] if fw else DAYS[(i + 2) % 7])], o=o, d="H", pic="@calendar",
                       reason=f"Count {'on' if fw else 'back'} two days from {DAYS[i]}: {a}.")
        return t
    return mk


def q_equal(hi=8):
    """do two sets have the same number?"""
    def mk(o):
        def t(r):
            a = r.randint(2, hi); b_ = a if r.random() < 0.45 else max(1, a + r.choice([-1, 1, 2])); (n1, e1), (n2, e2) = r.sample(THINGS, 2)
            return PIC(f"Do the two sets have the same number?", "Yes" if a == b_ else "No", [("No" if a == b_ else "Yes", "")], pics=YN, o=o, fig={"kind": "emojis", "groups": [[e1, a], [e2, b_]], "per": 10, "size": 32},
                       reason=f"There are {a} {n1}s and {b_} {n2}s. " + ("They are equal." if a == b_ else f"{max(a, b_)} is more than {min(a, b_)}, so they are not equal."), hint="Match them one to one.")
        return t
    return mk


def q_property():
    """sort by a property and count (Workbook: how many have …?)"""
    PR = [("have 4 legs", "do not have 4 legs", ["dog", "cat", "horse", "cow", "pig", "mouse"], ["bird", "duck", "fish", "snake", "bee"]), ("can fly", "cannot fly", ["bird", "bee", "butterfly", "duck", "plane", "kite"], ["dog", "fish", "car", "frog", "horse"]),
          ("have wheels", "do not have wheels", ["car", "bus", "bike", "train", "plane"], ["boat", "horse", "kite", "ball", "doll"])]
    def mk(o):
        def t(r):
            yes_, no_, yes, no = pick(r, PR); a = r.sample(yes, r.randint(2, 4)); b_ = r.sample(no, r.randint(1, 3)); allx = a + b_; r.shuffle(allx); fig = {"kind": "ctable", "rows": [[["@" + x] for x in allx]], "rh": 70}
            if r.random() < 0.5: return NUMS(f"How many of these {yes_}?", len(a), near(r, len(a), 0, 7), o=o, fig=fig, reason=f"{', '.join(a)}: that is {len(a)}.")
            return NUMS(f"How many of these {no_}?", len(b_), near(r, len(b_), 0, 7), o=o, d="H", fig=fig, reason=f"{', '.join(b_)}: that is {len(b_)}.")
        return t
    return mk
