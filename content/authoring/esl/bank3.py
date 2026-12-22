# -*- coding: utf-8 -*-
"""Camday ESL Stage 3: typed practice in rounds and four-section Unit Tests, built from each lesson's own lines (stage3_uNN.py)
so the practice always matches the lesson. Grammar items g[0..4] go to practice; g[5..6] are kept for the Unit Test.
Per lesson: 10 typed grammar tasks (fill the gap, fix the mistake), 6 typed words, 3 typed sentences, 5 reading + 3 true/false choices.
Listening: the licensed Global English 3 recordings for Units 1–2; Camday recordings read by Hop for Units 3–9 (the book's tracks are empty in every copy found)."""
import importlib, random
from ekit import MC, parse
from bank6 import F, W, A, P, LIS, REA, USE, WRI
from bank3_tests import R

GR, VO, RD, WR, SP = "Use of English", "Vocabulary", "Reading", "Writing", "Spelling"
UNITS = [importlib.import_module(f"stage3_u{n:02d}").UNIT for n in range(1, 10)]
LESSONS = {n: parse(u[3]) for n, u in enumerate(UNITS, 1)}
CLEAN = lambda s: not any(c in s for c in "‘’“”()0123456789?") and len(s.split()) <= 10   # sentences a child can retype


def full(s_, w): return s_.replace("___", w)


def gap(g, o, d="M"):
    s_, r, w, why = g
    return F(f"Type the missing word: {s_}", r, "Read the rule above the practice again.", why or f"The answer is “{r}”.", tuple((x, why or "Check the rule again.") for x in w), sk=GR, o=o, d=d)


def fix(g, o, d="H"):
    s_, r, w, why = g
    return F(f"Find the mistake and type the whole sentence correctly: “{full(s_, w[0])}”", full(s_, r).rstrip(".!"), f"One word is wrong. {why}", full(s_, r), sk=GR, o=o, d=d)


def whole(g, o):
    s_, r, w, why = g
    return F(f"Write the whole sentence with the right word ({' / '.join([r] + w)}): {s_}", full(s_, r).rstrip(".!"), why or "Read the rule again.", full(s_, r), sk=GR, o=o, d="H")


def word(x, o):
    w, meaning, pic = x
    q = F(f"Type the word. It means: {meaning}. It starts with “{w[0]}”.", w, f"It has {len(w)} letters." if " " not in w else "It is two words.", f"“{w}” means {meaning}.", sk=VO, o=o, d="M")
    q["pic"] = pic; return q


def order(s, o, rng):
    ws = s.rstrip(".!").split(); m = ws[:]
    while m == ws and len(ws) > 1: rng.shuffle(m)
    return F(f"Put the words in order and type the sentence: {' / '.join(m)}", s.rstrip(".!"), "Start with the word that has a capital letter.", s, sk=WR, o=o, d="M")


def read(L, q, o): return MC(q[0], q[1], q[2], o=o, skill=RD, reason=q[3], ctx="\n".join(L["paras"]))


def tf(L, t, o): return MC(t[0], "True" if t[1] else "False", ["False" if t[1] else "True"], o=o, skill=RD, reason=t[2], ctx="\n".join(L["paras"]))   # t[1] is True or False (ekit.parse), never the letter T


# ------------------------------------------------------------------ the licensed recordings (cup:ge3/trackNN; sealed, served to signed-in learners only)
def T(n, title, set_, pics): return {"title": f"Track {n:02d} · {title}", "set": set_, "audio": f"cup:ge3/track{n:02d}", "lines": [], "pics": [{"e": e, "t": t} for e, t in pics]}
T03 = T(3, "The Dragon Dance", "Listen to a text about a dance for the Lunar New Year.", [("@lantern", "New Year"), ("@drum", "drums")])
T04 = T(4, "Team fun", "Two children talk about a team at sports day.", [("@carry", "carrying")])
T05 = T(5, "A skipping rhyme", "Listen to a poem about jumping with a rope.", [("@rope", "a rope"), ("@jump", "jump")])
T12 = T(12, "Nice to meet you", "Two children introduce family adults to a friend.", [("@grandma", "a grandmother"), ("@greeting", "meeting")])
T14 = T(14, "Birthdays in October", "Listen to four children's birthdays.", [("@calendar", "October"), ("@cake", "birthdays")])
LQ = lambda p, a, h, why, L, o, mis=(): F(p, a, h, why, mis, sk="Listening", o=o, listen=L)
LISTEN = {
    "1.1": [LQ("Listen. Which celebration is the Dragon Dance part of? The Lunar New ___.", "Year", "Listen to the first sentence.", "part of the Lunar New Year celebration", T03, "O1"),
            LQ("Listen again. What does a long dragon bring? Good ___.", "luck", "It is something everyone wants at New Year.", "A long dragon brings good luck.", T03, "O1"),
            LQ("Listen again. What do the dancers hold the dragon up with? Type one word.", "poles|pole", "They are long sticks.", "Dancers hold up the dragon with poles.", T03, "O1"),
            LQ("Listen again. When the drums beat quickly, the dancers move ___.", "quickly", "slowly or quickly?", "When the drums beat quickly, the dancers move quickly.", T03, "O1")],
    "1.3": [LQ("Listen to Track 04. What are the two boys carrying? Type one word.", "mats|the mats", "They are soft and flat.", "They are carrying mats.", T04, "O3"),
            LQ("Listen again. How many mats are they carrying? Type a word or a number.", "five|5", "Count with the children.", "One, two, three, four, five. Five mats.", T04, "O3"),
            LQ("Listen to Track 05. What hits the ground? The ___.", "rope", "You jump over it.", "Listen to the rope when it hits the ground.", T05, "O3"),
            LQ("Listen again. Count to a hundred, count by ___. Type a word or a number.", "ten|10", "ten, twenty, thirty …", "Count to a hundred, count by ten.", T05, "O3")],
    "2.3": [LQ("Listen. Who is the first adult? The girl's ___.", "grandmother|grandma", "an older woman in the family", "This is my grandmother.", T12, "O3"),
            LQ("Listen again. Who is the second adult? The boy's ___.", "uncle", "a man in the family", "I'd like you to meet my uncle.", T12, "O3"),
            MC("Listen again. What does the uncle say first?", "How do you do?", ["Happy birthday!", "Good night!"], o="O3", skill="Listening", listen=T12, reason="How do you do? My name is …"),
            LQ("Listen again. Complete: It's very nice to ___ you.", "meet", "a greeting for a new person", "It's very nice to meet you.", T12, "O3")],
    "2.4": [LQ("Listen. When is Magda's birthday? The ___ of October.", "first|1st", "Magda is first.", "Magda's birthday is on the first of October.", T14, "O4"),
            LQ("Listen again. When is Kevin's birthday? The ___ of October.", "second|2nd", "after the first", "Kevin's birthday is on the second of October.", T14, "O4"),
            MC("Listen again. Whose birthday is on the fifth of October?", "Sander's", ["Magda's", "Kevin's"], o="O4", skill="Listening", listen=T14, reason="Sander's birthday is on the fifth of October."),
            LQ("Listen again. Which month are all the birthdays in? Type the month.", "October", "Look at the calendar.", "All four birthdays are in October.", T14, "O4")]}


# Units 3–9: Camday recordings read by Hop (bank3_listen.py) – the book's tracks for these units are not available.
# Track A: practice in lesson x.2 and the Listening part of paper A; track B: lesson x.5 and paper B (different questions).
from bank3_listen import L as HOP
HOPT = {}
for _n, _v in HOP.items():
    for _k, (_t, _set, _pics, _txt, _prac, _test) in _v.items():
        HOPT[(_n, _k)] = {"title": f"Hop · {_t}", "set": _set, "audio": f"media/practice/s23/listen-u{_n:02d}-{_k.lower()}.mp3", "lines": [], "pics": [{"e": e, "t": t} for e, t in _pics]}
        LISTEN[f"{_n}.{2 if _k == 'A' else 5}"] = [LQ(("Listen. " if i == 0 else "Listen again. ") + p, a, "Listen to the recording again.", w, HOPT[(_n, _k)], f"O{2 if _k == 'A' else 5}") for i, (p, a, w) in enumerate(_prac)]

BANK, BANK_KEEP_WRITING = {}, {}
for n, Ls in LESSONS.items():
    for L in Ls:
        lid, o = L["id"], "O" + L["id"].split(".")[1]; rng = random.Random("s3" + lid)
        g = L["g"][:5]
        gaps = [gap(x, o) for x in g]; fixes = [fix(x, o) for x in g if CLEAN(x[0])] or [fix(g[0], o)]
        words = [word(x, o) for x in L["W"]]; orders = [order(s, o, rng) for s in L["o"][:3]]
        reads = [read(L, q, o) for q in L["q"]]; tfs = [tf(L, t, o) for t in L["t"][:3]]
        core = (LISTEN[lid] + words[:1] + gaps[:2]) if lid in LISTEN else (words[:2] + gaps[:3] + reads[:1] + tfs[:1])   # with the kept text question: 8 in Core
        rest = [q for q in words[:2] + gaps[:3] + reads[:1] + tfs[:1] if q not in core]
        BANK[lid] = {"r": core,
                     "p": rest + words[2:4] + gaps[3:] + fixes[:2] + orders[:2] + reads[1:4] + tfs[1:2],
                     "a": fixes[2:] + orders[2:] + reads[4:] + tfs[2:],
                     "m": words[4:] + [whole(x, o) for x in g[:4]]}
        if L["P"]: BANK_KEEP_WRITING[lid] = "a"


# ------------------------------------------------------------------ Unit Tests: A Listening (Units 1–2 only) · B Reading · C Use of English · D Writing
TLIS = {1: ((T04, T05), [("How many mats are the boys carrying? Type a word or a number.", "five|5", T04), ("Where are they taking the mats? To the ___.", "table", T04),
                         ("What hits the ground in the poem? The ___.", "rope", T05), ("Count to a hundred, count by ___.", "ten|10", T05)],
                        [("What are the boys carrying? Type one word.", "mats", T04), ("Do they know what they will do with the mats? Type yes or no.", "no", T04),
                         ("In the poem, you count to a ___. Type one word.", "hundred|100", T05), ("What sound does the rope make? A clappedy-___ sound.", "slappedy", T05)]),
        2: ((T12, T14), [("Who does the girl introduce? Her ___.", "grandmother|grandma", T12), ("What is the boy's name? Type it.", "Fahad", T12),
                         ("When is Magda's birthday? The ___ of October.", "first|1st", T14), ("When is Sander's birthday? The ___ of October.", "fifth|5th", T14)],
                        [("Who does the boy introduce? His ___.", "uncle", T12), ("Complete: I'm pleased to ___ you.", "meet", T12),
                         ("When is Kevin's birthday? The ___ of October.", "second|2nd", T14), ("Whose birthday is on the first of October? Type the name.", "Magda", T14)])}

for _n in HOP: TLIS[_n] = ((HOPT[(_n, "A")], HOPT[(_n, "B")]), [(p, a, HOPT[(_n, "A")]) for p, a, _ in HOP[_n]["A"][5]], [(p, a, HOPT[(_n, "B")]) for p, a, _ in HOP[_n]["B"][5]])


def rq(x, text):
    if x[0] == "mc": q = MC(x[1], x[2], [x[3], x[4]], skill=RD, reason="")
    else: q = F(x[1], x[2], "", x[3], sk=RD); q.pop("strict", None)   # reading answers forgive a small spelling slip
    q["ctx"] = text; return q


def paper3(n, which):
    out = []
    if n in TLIS:
        for p, a, L in TLIS[n][1 if which == "A" else 2]:
            q = F(p, a, "", a.split("|")[0], sk="Listening"); q.pop("strict", None); q["listen"] = L; out.append(P(q, LIS, 2))
    text, qs = R[n][which]
    out += [P(rq(x, text), REA, 2) for x in qs]
    Ls = LESSONS[n]; k = 5 if which == "A" else 6
    gs = [L["g"][k] for L in Ls]
    out += [P(gap(x, "O" + L["id"].split(".")[1]), USE, 1) for x, L in zip(gs, Ls)]
    other = [L["g"][11 - k] for L in Ls]   # the other reserved item, as a fix-the-mistake task
    fx = [(x, L) for x, L in zip(other, Ls) if CLEAN(x[0])][:2]
    out += [P(fix(x, "O" + L["id"].split(".")[1]), USE, 1) for x, L in fx]
    (t1, p1, m1), (t2, p2, m2) = R[n]["W"]
    w1, w2 = (4, 8) if n in TLIS else (2, 8)   # papers with Listening are worth 40, the others 30
    p1 = p1 + [("starts with a capital letter and ends with . or ?", "^\\s*[A-Z].*[.?!]\\s*$")]
    out += [P(W(f"({w1} marks) {t1}", p1, m1, words=4, sent=(1, 1), hint="One sentence. Check the capital letter and the full stop."), WRI, w1, teacher=True),
            P(W(f"({w2} marks) {t2}", p2, m2, words=15, sent=(3, 5), hint="Plan your sentences first. Then check capital letters, full stops and verbs."), WRI, w2, teacher=True)]
    assert sum(q["pts"] for q in out) == (40 if n in TLIS else 30), (n, which, sum(q["pts"] for q in out))
    assert sum(q["sec"] == USE for q in out) >= 7, (n, which)
    return out


TESTS = {n: (paper3(n, "A"), paper3(n, "B")) for n in LESSONS}
