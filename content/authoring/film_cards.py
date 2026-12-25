#!/usr/bin/env python3
"""Extra cards beside a lesson film (`cards` of a section): a picture and one to four short questions about something the film leaves out or says about an older lesson list
(Codex check of 24 Dec 2026: L08-L62, M74, M82). The film itself is not touched: at second `t` it waits, the learner tries the card and goes on, or skips it.
A card gives no points and never counts for finishing a lesson; a card without `t` stands on the Grammar page (English Stage 2). `clip` plays a few seconds of another lesson's film.
Codex, 25 Dec 2026: the learner tries first (`alone`: says it aloud or writes it on paper, then sees the words), and what a lesson is about is asked in the lesson itself:
  stop()  a pause question the lesson needs (L21, L26, L30, L37, L39); it counts like every other pause question
  spare() a pause question about something else becomes a card at the same second: it may be skipped, and a learner who answered it before does not see it again (`was`)
  note()  one line on the picture: a line of the reading for a pause question that needs it (E103), the key point of the lesson at the end of a film about something else (L37, L39), or the safe thing while the voice says another (said=)
Codex, second check of 25 Dec 2026: a question about something the film never shows comes after a look (stop(look=)): a picture, a short text and model words or sentences to hear and say; letters in
[ ] are coloured. "Look again" opens it again. chapters() gives the parts of an older film their name in this lesson.
  read_first()  English 6-9: a question about the reading, which the film does not show, comes after its paragraph ("9.5-k1:0" = lesson 9.5, question 1, rd.paras[0]; "+" = two, only where the answer needs both)
  renew()  a question of the film's own script (QS in maths_video/sc*.py) whose right answer changed: the script holds its words, here it gets a code of its own, so an answer to the old question is not read as one to the new
The second of a card is the start of the pause before a sentence, measured in the sound of the film (so the film never stops inside a word); so are the ends of a clip.
Run it again after a rebuild of these units (tests/film-cards.test.mjs says so).   python3 content/authoring/film_cards.py   (--check: writes nothing, says which files it would change)"""
import datetime, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CARDS, STOPS, SPARE, NOTES, NAMES, READS, LOOKS = [], [], [], [], {}, [], []


def ask(prompt, right, *wrong, why, fig=None):
    """one question: the right answer, then (wrong answer, what to say about it) pairs. The site mixes the answers; answers that name a letter of the picture keep the order of the letters"""
    o = [{"t": right, "ok": True, "fb": "Correct."}] + [{"t": t, "ok": False, "fb": fb} for t, fb in wrong]; q = {"type": "mcq", "prompt": prompt, "reason": why, "options": o}
    if re.search(r" [A-S]$", right): o.sort(key=lambda x: x["t"]); q["fixed"] = True
    return {**q, "fig": fig} if fig else q


def alone(prompt, done, fig=None, model=None): return {"do": done, "prompt": prompt, **({"fig": fig} if fig else {}), **({"model": model} if model else {})}
def card(stage, lesson, at, *qs, clip=None, say=None, see=None): CARDS.append((stage, lesson, at, qs, clip, say, see))   # see: a look() before the questions
def stop(stage, lesson, n, at, q, clip=None, look=None): STOPS.append((stage, lesson, n, at, q, clip, look))
def look(text, fig, *say, done=None, first=True): return {"t": text, "fig": fig, **({"say": list(say)} if say else {}), **({"do": done} if done else {}), **({"first": True} if first else {})}   # first: it opens by itself before the question
def chapters(stage, lesson, **names): NAMES[stage, lesson] = names["to"]
def spare(stage, lesson, sid): SPARE.append((stage, lesson, sid))
def note(stage, lesson, a, b, text, line=None, y=75, said=None): NOTES.append((stage, lesson, a, b, text, line, y, said))
def before(stage, lesson, k, see): LOOKS.append((stage, lesson, k, see))   # a look before a question of the film's own script
def read_first(stage, which): READS.extend((stage, *w.split(":")) for w in which.split())
def wrong(x, fb):   # what the wrong answers of a pause question say
    for o in x["q"]["options"]:
        if not o["ok"]: o["fb"] = fb
def unread(x):   # a pause question without its paragraph: written again below; tools/build_books.py does not print it
    if "look" in x and "fig" not in x["look"]: del x["look"]; wrong(x, "Not quite – work through the method again.")
    return x


FRESH = []
def renew(stage, which): FRESH.extend((stage, *w.split("-k")) for w in which.split())
NUMBERS = "zero one two three four five six seven eight nine ten eleven twelve".split()
DENY = r"\b(?:not|never|without|cannot|(?:is|are|was|were|do|does|did|wo|ca|has|have|could|would|should)n['’]?t)\b"
SAID = rf"(?:(?:(?!{DENY})[a-z'’]+\s+){{0,4}}(?:is|are|was|were|be|looks?|gets?|turns?|becomes?|stays?|makes?|forms?|gives?(?:\s+off)?|reads?|goes|stored|call(?:ed)?(?:\s+(?:it|them))?|(?:it|that|they).(?:s|re))\s+(?:called\s+)?)?"   # "it looks", "it makes", "it is", "they're", "the answer is", "London time is", but not "I don't think it is"
AROUND = SAID + r"(?:(?:about|around|roughly|approximately|still|now|also|only|just)\s+)*"   # not "almost": energy does not stay "almost the same"
LEAD = rf"(?:(?:(?!{DENY}|\b(?:no|non|or|between|than|half|third|quarter|fifth|sixth|tenth|twice|double|minus|under|over|below|above|zero|(?:twen|thir|for|fif|six|seven|eigh|nine)ty|hundred|thousand)\b)[a-z'’]+[,:]?\s+){{0,8}})"   # before a number: "He improved by 6 s", "the acid with pH 3", but not "a sixth of 70 kg", "twenty six"
TAIL = r"(?:,?\s+(?:left|away|ago|long|high|thick|each|altogether|in\s+total|the\s+same|(?:faster|quicker|bigger|larger|greater|denser|more)(?:\s+than(?:\s+[a-z]+){1,3})?|(?:of|as|is|are|in|on|from)(?:\s+(?!(?:or|not|no)\b)[a-z]+){1,5}))?"   # behind it: "60 g left", "1.6 g of oxygen", "85 J are wasted"
UNITS = {"s": r"s(?:ec(?:ond)?s?)?", "g": r"g(?:r(?:am(?:me)?s?)?)?", "kg": r"kg|kilos?|kilogram(?:me)?s?", "mm": r"mm|millimet(?:re|er)s?", "cm": r"cm|centimet(?:re|er)s?", "m": r"m|met(?:re|er)s?", "N": r"n(?:ewtons?)?", "J": r"j(?:oules?)?", "A": r"a(?:mp(?:ere)?s?)?",
    **{f"cm{x}": rf"cm\s*(?:{x}|\^?\s*{n}|{w})|{pre}\.?\s*(?:cm|centimet(?:re|er)s?)|centimet(?:re|er)s?\s*{w}{more}" for x, n, w, pre, more in (("²", 2, "sq(?:uared)?", "sq(?:uare)?", "|squares"), ("³", 3, "cubed", "cu(?:bic)?", "|ml|millilit(?:re|er)s?"))},
    "°C": r"(?:[°º˚o]|deg(?:ree)?s?)?\s*c(?:elsius|entigrade)?|℃|[°º˚]|deg(?:ree)?s?", "°": r"[°º˚o]|deg(?:ree)?s?", "%": r"%|per\s*cent"}   # every way to write a unit
def bare(accept): return [re.sub(r"^/\^\(\?!.*?\(\?:\)", "/^", re.sub(r"^/\^.*\[\\s\\S\]\)\*\?\(\?:(.*)\)(/\w*)$", r"/\1\2", a)) for a in accept if not a.startswith(r"/^\s*(?:(?:(?")]   # the accepted answers as the script has them, without what sure() and freer() added on an earlier run (freer(): three brackets at the start)
def sure(a, no):   # DENIED-RIGHT-01: a pattern that looks for a word anywhere passes over what is denied: "not steel", "aluminium, not steel"; "steel, not aluminium" and "not aluminium but steel" stay right. no: the known wrong answers, so "steel and aluminium" and "iron because gold is soft" are not right either
    k = a.rfind("/")
    if a[0] != "/" or a[k - 1] == "$" and a[1] == "^": return a
    rest, no = a[2:k] if a[1] == "^" else a[1:k], "|".join(map(re.escape, no)); the = r"\s*(?:an?\s+|the\s+)?"; inner = re.sub(r"(?<!\\)\((?!\?)", "(?:", rest)   # no brackets that count: \1 is the denial
    both = rf"(?!.*(?:,|\band|\bor|&|\/){the}(?:{no})\W*$)(?!(?:.*\s)?(?:{no})\s*(?:and\b|or\b|&|\/){the}(?:{inner}))(?!{the}(?:it\s+is\s+)?(?:{no})\s+(?:because|since)\b)" if no else ""
    if a[1] == "^": return rf"/^{both}(?:){rest}{a[k:]}" if no else a
    return rf"/^{both}(?:(?=(\bno\b(?:\s+[\w'’-]+)?|{DENY}(?:\s+(?!but\b)[\w'’-]+){{0,4}}))\1|(?!\bno\b|{DENY})[\s\S])*?(?:{rest}){a[k:]}"
SIGNS = {"-": "[-−]", "−": "[-−]", "(": r"\(?", ")": r"\)?", ",": "[,;]", ".": "[.,]", ":": "(?::|to)", "×": "[×x*·]", "°": "(?:°|degrees?)"}
def body(a): return a[5:a.rindex(r"\s*$")].replace("[,; ]", r"(?:[,; ]|,?\s*and\b)") if a[0] == "/" else r"\s*".join(SIGNS.get(s, re.escape(s)) for s in re.findall(r"\d+|[a-z]+|\S", a, re.I))
def freer(q, exact=False):   # RIGHT-REFUSED-01: a typed answer in the learner's own words: "about 8 hours", "eight", "1,700 m", "2,5 meters", "it is still 70 kg", "in the mantle", and with the word before the gap: "chemical bonds" for "atoms form chemical ______"
    no = [w for m in q.get("mis") or [] for w in m[0] if w[0] != "/"]; A = [sure(a, no) for a in bare(q["accept"])]
    if exact:   # Mathematics, one exact value: "It is 9:25", "B(4, 4)", "3 to 2", "270 degrees", "21 and 28", but never "about"
        rx = [re.compile(a[1:a.rindex("/")], re.I) for a in A if a[0] == "/"]; own = dict.fromkeys(body(a) for a in A if a[0] == "/" or not any(x.match(a) for x in rx))
        q["accept"] = A + [rf"/^\s*{SAID}(?:(?:now|at)\s+)?(?:an?\s+|[a-z]['’]?\s*(?=\())?(?:" + "|".join(own) + ")" + (r"\s*(?:\$|dollars?)?" if A[0][0] == "$" else "") + r"\s*$/i"]; return
    num = [m for a in A if (m := re.fullmatch(r"/\^\\s\*([\d\\.]+)(?:\\s\*(\(.*\))\?)?\\s\*\\\.\?\\s\*\$/i?", a))]   # the numbers with a unit that value() in maths_video/sci.py writes
    side = r"(?:(?:(?!.*\bleft\b)))" if num and re.search(r"\bright\b", q["prompt"]) else ""   # the question speaks of right and left: "18 N left" is another answer
    for m in num:
        n = m[1].replace("\\.", "[.,]"); unit = re.sub(r"(?<=[a-z]{2})s\b", "s?", re.sub("(met|lit)re(s?)", lambda w: w[1] + "(?:re|er)" + w[2] + "?" * len(w[2]), m[2] or "")); more = next((UNITS[x] for x in (m[2] or "").strip("()").split("|") if x in UNITS), None)   # "8 hour"
        if more: unit = f"(?:{more}|{unit[1:]}"
        before, after = (rf"(?:{unit}\s*)?", rf"\s*(?:{unit}(?![a-z²³/]))?") if unit else ("", "")   # "x400", "pH3"
        n = re.sub("^0(?=.)", "0?", n) + "0*" if "," in n else (n[:-3] + "[ ,]?" + n[-3:] if len(n) > 3 else f"(?:{n}|{NUMBERS[int(n)]})" if int(n) < 13 else n) + r"(?:[.,]0+)?"
        A.append(rf"/^\s*{side}{LEAD}{before}{n}{after}{TAIL}\s*\.?\s*$/i")
    if not num:   # and the words round the gap: "Sun's gravity", "straight lines", "the centre of the Earth"
        gap = re.search(r"([A-Za-z]+(?:['’][a-z]+)?)(?: _{3,}|…$)", q["prompt"]); rest = ""
        for w in reversed((re.search(r"_{3,}((?: [A-Za-z]+)*)", q["prompt"]) or ["", ""])[1].split()[:4]): rest = rf"(?:\s+{re.sub('s$', 's?', w)}{rest})?"
        bad = "|".join(map(re.escape, no)); nay = rf"(?:,?\s+(?:but\s+)?not\s+(?:an?\s+|the\s+)?(?:{bad}))?" if no else ""   # "acidic, not alkaline"
        first = rf"(?:(?:(?!(?:{bad})\s+(?:because|since)\b)))" if no else ""   # not "strong because it is hard"
        A.append(rf"/^\s*{first}{AROUND}(?:(?:in|into|by|from|at|as|to)\s+)?(?:(?:the|an?|my|your)\s+)?" + (rf"(?:{gap[1]}\s+)?" if gap else "") + "(?:" + "|".join(re.escape(a) for a in A if a[0] != "/") + rf"){rest}(?:\s+gas)?{nay}\s*\.?\s*$/i")
    q["accept"] = A
INK = "#1F2A37"
scene = lambda h, **k: {"kind": "scene", "h": h, **k}
row = lambda *items, caps=None, h=None: {"kind": "row", "items": list(items), **({"caps": list(caps)} if caps else {}), **({"h": h} if h else {})}
clock = lambda h, m=0: {"kind": "clock", "h": h, "m": m, "vb": "110 30 260 260"}
line = lambda a, b, hop, n, step=1: row({"kind": "numline", "min": a, "max": b, "step": step, "hops": [{"from": hop[0], "by": hop[1], "n": n}], "vb": "16 62 448 150"}, h=161)
dots = lambda rows, cols: scene(30 + 56 * rows, ovals=[[128 + 56 * c, 42 + 56 * r, 19, 19, "#D64545"] for r in range(rows) for c in range(cols)])

# ---------- Mathematics Stage 1 (11) and Stage 2 (12)
card(11, "8.1", 80.1, ask("Can you show eight o’clock? Which clock is right?", "Clock B", ("Clock A", "Here the long hand points to 8. At eight o’clock it points to 12."), ("Clock C", "The short hand points to 9. That is nine o’clock."),
     why="The long hand points to 12 and the short hand points to 8. It is eight o’clock.", fig=row(clock(12, 40), clock(8), clock(9), caps="ABC", h=215)), clip=("15.1", 19.19, 31.83))
SCATTER = scene(230, ovals=[[x, y, 15, 15, "#3B7DD8"] for x, y in ((60, 50), (130, 92), (92, 152), (182, 42), (212, 122), (160, 186), (262, 70), (288, 164), (332, 42), (346, 116), (396, 178), (420, 76), (236, 200))])
card(11, "9.2", 91.01, {**ask("Look fast, then guess. Do not count. Is it closer to 5 or to 15?", "15", ("5", "Five is one hand. There are many more dots than that."), why="There are a lot of dots. It is closer to 15.", fig=SCATTER), "flash": 3},
     ask("Now count to check. How many dots are there?", "13", ("12", "Touch each dot once. One dot is missing."), ("15", "Touch each dot only once."), why="There are 13 dots. 13 is close to 15, so 15 was a good guess.", fig=SCATTER))
card(11, "12.1", 48.45, ask("Jar A holds 2 cups of water. Jar B holds 4 cups of water. Both jars are empty now. Which jar holds more?", "Jar B", ("Jar A", "Jar A holds only 2 cups."), ("They hold the same.", "They are both empty now, but how much fits in each jar?"),
     why="Jar B holds 4 cups and jar A holds 2 cups. What a jar can hold does not change when it is empty.",
     fig=scene(236, boxes=[[70, 60, 80, 90, "#EAF4FB", INK], [290, 30, 120, 120, "#EAF4FB", INK]], art=[["@cup", x, 196, 54] for x in (80, 140, 260, 320, 380, 440)], tags=[["A", 38, 105], ["B", 258, 90]])))
card(11, "13.1", 39.26, ask("Try 3 + 12. Start at the bigger number. Which number is that?", "12", ("3", "You could start at 3, but then you have to count on 12. Start at the bigger number."), why="12 is bigger than 3, so start at 12."),
     ask("Start at 12 and count on 3. What is 3 + 12?", "15", ("14", "Do not count 12 again. The first jump goes to 13."), ("16", "That is one jump too many."), why="12, then 13, 14, 15. So 3 + 12 = 15.", fig=line(10, 17, (12, 1), 3)), clip=("5.1", 40.45, 52.65))
card(11, "13.2", 45.63, ask("Try 14 − 3. Start at 14 and count back 3. Where do you land?", "11", ("12", "Do not count 14 as a jump. The first jump goes to 13."), ("17", "That is counting on. Count back."), why="14, then 13, 12, 11. So 14 − 3 = 11.", fig=line(9, 16, (14, -1), 3)), clip=("5.2", 45.32, 56.14))
RED = scene(320, ovals=[[240, 160, 95, 95, "#D64545"]]) | {"vb": "90 60 300 200"}
card(11, "14.1", 109.6, ask("Look at the red circle. Where does it go in the Venn diagram?", "at B", ("at A", "A is for things that are red but not round."), ("at C", "C is for things that are round but not red."),
     why="The circle is red and it is round, so it goes where the two rings meet.", fig=row(RED, {"kind": "venn", "sets": ["Red", "Round"], "a": ["A"], "ab": ["B"], "b": ["C"], "vb": "14 14 452 282"}, h=165)),
     ask("Now put the red circle in the Carroll diagram. Which box?", "box P", ("box Q", "Box Q is for red things that are not round."), ("box R", "Box R is for round things that are not red."), ("box S", "Box S is for things that are not red and not round."),
     why="Red row, round column: box P.", fig={"kind": "ctable", "side": True, "cols": ["", "round", "not round"], "rows": [["red", "P", "Q"], ["not red", "R", "S"]]}))
STEPS5 = {"kind": "ctable", "rows": [["5", "10", "15", "20", "25"]]}
card(12, "1.3", 110.63, ask("Point to the third number. Which number is it?", "15", ("3", "Third tells you the place: first, second, third."), ("20", "20 is the fourth number."), why="First 5, second 10, third 15.", fig=STEPS5),
     ask("Now point to the fifth number. Which number is it?", "25", ("5", "5 is the first number. Fifth is a place."), ("20", "20 is the fourth number."), why="First 5, second 10, third 15, fourth 20, fifth 25.", fig=STEPS5))
def cube(corners):   # every edge can be seen: 4 at the top, 4 at the bottom, 4 that stand up; or the 8 corners in two groups of 4
    b = [(130, 250), (290, 250), (360, 190), (200, 190)]; t = [(x, y - 150) for x, y in b]; ring = lambda p, c, w: [[*p[i], *p[(i + 1) % 4], c, w] for i in range(4)]
    c, w = (["#8A94A6"] * 3, 3) if corners else (["#1F4FA0", "#C0661B", "#2E7D4F"], 7)
    return scene(290, **({"ovals": [[x, y, 12, 12, k] for p, k in ((t, "#1F4FA0"), (b, "#C0661B")) for x, y in p]} if corners else {}), lines=ring(t, c[0], w) + ring(b, c[1], w) + [[*b[i], *t[i], c[2], w] for i in range(4)])
card(12, "2.1", 95.39, ask("A cube has 6 faces. Now count its edges: 4 at the top, 4 at the bottom and 4 that stand up. How many edges?", "12", ("8", "That is only the top and the bottom. Add the 4 that stand up."), ("6", "6 is the number of faces."), why="4 + 4 + 4 = 12 edges.", fig=cube(False)),
     ask("Count the vertices: 4 at the top and 4 at the bottom. How many vertices?", "8", ("4", "That is only the top. Add the 4 at the bottom."), ("12", "12 is the number of edges."), why="4 + 4 = 8 vertices.", fig=cube(True)))
card(12, "2.2", 87.65, ask("Which line is the line of symmetry of the butterfly?", "Line B", ("Line A", "Fold here: the top and the bottom do not match."), ("Line C", "Fold here: the two parts do not match."), why="Fold along the body of the butterfly. The two wings match.",
     fig=scene(224, art=[["@butterfly", x, 96, 124] for x in (90, 240, 390)], lines=[[20, 96, 160, 96, "#D64545", 5], [240, 22, 240, 170, "#D64545", 5], [338, 44, 442, 148, "#D64545", 5]], tags=[["A", 90, 200], ["B", 240, 200], ["C", 390, 200]])), clip=("2.1", 52.37, 74.16))
card(12, "3.1", 88.49, ask("One pencil is 15 cm long. The other is 9 cm long. How much longer is the first pencil?", "6 cm", ("24 cm", "That is both pencils together. Find the difference."), ("9 cm", "9 cm is the length of the short pencil."), why="15 − 9 = 6. The first pencil is 6 cm longer.",
     fig=scene(190, boxes=[[40, 40, 375, 30, "#F5B83D", INK], [40, 116, 225, 30, "#8CC5E8", INK]], lines=[[40, 22, 40, 166, "#8A94A6", 3]], text=[["15 cm", 228, 56, 20], ["9 cm", 152, 132, 20]])))
CARROLL = {"kind": "ctable", "cols": ["even", "not even"], "rows": [["8", "5"], ["12", ""]]}
BALLS = scene(156, art=[["@ball", 90 + 100 * i, 58, 104] for i in range(4)], text=[["Key: 1 ball = 2 children", 240, 132, 20]])
stop(12, "4.1", 3, 85.6, ask("Where does 14 go in this Carroll diagram?", "even", ("not even", "14 ends in 4. It shares into 2 equal groups."), why="14 ends in 4, so it is even: 7 and 7.", fig=CARROLL), clip=("9.2", 41.8, 52.31))
stop(12, "4.1", 4, 85.9, ask("Where does 7 go?", "not even", ("even", "Share 7 into 2 equal groups: one is left over."), why="7 has one left over, so it is not even.", fig=CARROLL))
spare(12, "4.1", "8.1-k2")   # the pictogram
card(12, "5.3", 106.74, ask("This array has 3 rows of 5. How many dots are there in all?", "15", ("8", "That is 3 + 5. Count in fives: 5, 10, 15."), ("10", "That is only 2 rows. Count the last row too."), why="3 rows of 5: 5, 10, 15. So 3 × 5 = 15.", fig=dots(3, 5)),
     ask("What if there is only one row of 5?", "5 dots", ("1 dot", "There is 1 row, but how many dots are in it?"), ("6 dots", "That is 1 + 5. One row of 5 is just 5."), why="1 row of 5 is 5. So 1 × 5 = 5.", fig=dots(1, 5)))
card(12, "5.4", 42.74, ask("Make groups of 5. Start at 20 and take away 5 each time: 15, 10, 5, 0. How many groups of 5 did you take away?", "4", ("5", "5 is the size of each group. Count the jumps."), ("3", "Keep going until you reach 0."), why="Four jumps of 5 go from 20 to 0. So 20 ÷ 5 = 4.", fig=line(0, 20, (20, -5), 4, 5)))
MON = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]; first = datetime.date(2027, 4, 1).weekday(); days = [""] * first + [str(d) for d in range(1, 31)]; days += [""] * (-len(days) % 7)
APRIL = {"kind": "ctable", "rh": 36, "cols": MON, "rows": [days[i:i + 7] for i in range(0, len(days), 7)]}; DAY = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
card(12, "7.1", 81.04, ask("This is the month of April. Find the fifth of April. Which day is it?", DAY[datetime.date(2027, 4, 5).weekday()], ("Friday", "Look for the number 5 and read the day at the top of its column."), ("Thursday", "April starts on Thursday. Find the number 5."), why="The number 5 is in the Monday column.", fig=APRIL),
     alone("Now take some paper. Look at the fifth of April again. Write its date: the number, then the month.", "I wrote it", fig=APRIL),
     ask("Look at your paper. How do we write this date?", "5 April", ("5 May", "This is the month of April."), ("April", "Write the day too."), why="First the number of the day, then the month: 5 April."))
card(12, "8.2", 97.47, ask("One quarter and one more quarter make two quarters. What is another name for two quarters?", "one half", ("one quarter", "One quarter is only one of the four parts."), ("three quarters", "Only two of the four parts have a colour."), why="Two of the four equal parts cover half of the shape. Two quarters are the same as one half.",
     fig={"kind": "pie", "values": [1, 1, 1, 1], "shade": [0, 1], "labels": ["", "", "", ""]}))
stop(12, "9.2", 3, 76.92, ask("One ball stands for 2 children. How many children do 4 balls show?", "8", ("4", "Read the key: each ball is 2 children."), ("6", "That is 3 balls. Count in twos four times."), why="Count in twos: 2, 4, 6, 8.", fig=BALLS), clip=("4.1", 42.62, 56.24))
spare(12, "9.2", "8.2-k2")   # the Carroll diagram
card(12, "10.1", 116.05, ask("We found 34 + 25 = 59. Now try 59 − 25. First take away the tens: what is 59 − 20?", "39", ("57", "That takes away 2 ones. Take away 2 tens."), ("49", "That takes away only 1 ten."), why="5 tens take away 2 tens is 3 tens. The 9 ones stay: 39."),
     ask("Now take away the ones: what is 39 − 5?", "34", ("44", "That is adding 5. Take away 5."), ("35", "9 ones take away 5 ones is 4 ones."), why="39 − 5 = 34. So 59 − 25 = 34."), clip=("10.2", 16.71, 32.01))
card(12, "10.2", 104.01, ask("57 is close to 60. 23 is close to 20. About how many are left when we take 23 away from 57?", "about 40", ("about 80", "That is adding. How many are left?"), ("about 60", "60 is about how many there were at the start."), why="60 − 20 = 40, so about 40 are left. The exact answer is 34."),
     alone("Now take some paper. Use only the numbers 57, 23 and 34. Write four calculations: two add and two take away.", "I wrote four", model=["Look at your paper. Have you got all four?", "34 + 23 = 57", "23 + 34 = 57", "57 − 23 = 34", "57 − 34 = 23"]),
     ask("Kiko wrote one more. Which one is wrong?", "23 − 57 = 34", ("57 − 23 = 34", "57 take away 23 is 34. This one is right."), ("23 + 34 = 57", "23 and 34 make 57. This one is right."), why="57 is the biggest number, so both take aways start with 57."))
card(12, "12.1", 84.6, ask("Count in fives round to the 4: 5, 10, 15, 20. The long hand shows 20 minutes. Which digital clock matches?", "04:20", ("04:04", "The long hand on 4 means 20 minutes, not 4."), ("05:20", "The short hand is just past 4, so the hour is 4."), why="The hour is 4 and the long hand shows 20 minutes: 04:20.", fig=clock(4, 20)),
     ask("Now the long hand is on 5. Which digital clock matches?", "04:25", ("04:05", "The long hand on 5 means 25 minutes, not 5."), ("04:20", "Count one more five: 20, 25."), why="5, 10, 15, 20, 25 minutes: 04:25.", fig=clock(4, 25)))
card(12, "13.1", 42.64, ask("Read the scale. It shows grams, and each mark is 100 g more. What is the mass?", "300 g", ("3 g", "Each mark is 100 g, not 1 g."), ("200 g", "Look at the pointer again: it is on the next mark."), why="The pointer is on 300. The mass is 300 g.", fig={"kind": "meter", "max": 500, "value": 300, "unit": "g", "minor": 100, "major": 100}))
card(12, "13.1", 98.25, ask("What do we measure in degrees Celsius?", "temperature", ("mass", "We measure mass in grams and kilograms."), ("capacity", "We measure capacity in millilitres and litres."), why="Temperature is measured in degrees Celsius (°C)."))
WARM = lambda v: {"kind": "thermometer", "min": 10, "max": 30, "value": v, "minor": 5, "major": 10}
stop(12, "13.1", 3, 94.02, ask("Read the thermometer. Each mark is 5 degrees more. What is the temperature?", "25 °C", ("21 °C", "One mark is 5 degrees more, not 1."), ("20 °C", "The red line is one mark above 20."), why="One mark above 20 is 25. The temperature is 25 °C.", fig=WARM(25)),
     look=look("Look at the top of the red line. It is at 20, so the temperature is 20 °C. When it gets warmer, the line goes up. One mark up is 5 degrees more.", WARM(20)))
spare(12, "13.1", "6.2-k2")   # the litre

# ---------- Mathematics Stage 6 (16) and Stage 7 (17)
card(16, "7.2", 194.95, {"type": "short", "prompt": "A train leaves at 11:48 p.m. and arrives at 00:13 the next day. Write the time it leaves in 24-hour time.", "accept": ["23:48", "23.48", "2348"], "hint": "It is after midday. Add 12 to the hours.", "reason": "11 + 12 = 23, so 11:48 p.m. is 23:48."},
     ask("The train leaves at 23:48 and arrives at 00:13 the next day. How long is the journey?", "25 minutes", ("35 minutes", "An hour has 60 minutes, not 100. From 23:48 to midnight is 12 minutes."), ("23 hours 35 minutes", "Midnight comes 12 minutes after 23:48. Count on from there."), why="Count 12 minutes to midnight and 13 more minutes: 12 + 13 = 25 minutes."))
card(17, "1.5", 112.64, ask("1316 = 1300 + 16. Why can we ignore the 1300 when we test 1316 for 4?", "Every hundred is 25 groups of 4, so 1300 is a multiple of 4.", ("1300 ends in 0.", "10 also ends in 0, but 10 is not a multiple of 4."), ("1300 is much bigger than 16.", "Size is not the reason: 1302 is big and it is not a multiple of 4."),
     why="100 = 25 × 4, so any number of hundreds is a multiple of 4. Only 16 is left to check, and 16 = 4 × 4."),
     ask("Is 6314 divisible by 4?", "No: 14 is not a multiple of 4.", ("Yes: 6314 is even.", "Even only means that 2 divides it."), ("Yes: the last digit is 4.", "Check the last two digits, not only the last one."), why="6300 is a multiple of 4, so only 14 is left to check. 14 is not a multiple of 4."))

# ---------- English Stage 4 (24) and Stage 5 (25): just before the chapter "Together", the pattern in a sentence of this lesson
pics = lambda *n, h=130, z=108: scene(h, art=[["@" + x, 240 + (i - (len(n) - 1) / 2) * 150, h / 2, z] for i, x in enumerate(n)])
card(24, "2.2", 142.85, ask("No planet is bigger than Jupiter. Which sentence is right?", "Jupiter is the biggest planet.", ("Jupiter is the most big planet.", "Big is a short adjective: big → the biggest."), ("Jupiter is the bigger planet.", "Bigger compares two things. Jupiter is number one of all the planets."), why="Big is short, so add -est and use the: the biggest.", fig=scene(170, ovals=[[190, 72, 64, 64, "#E3B07A"], [366, 72, 6, 6, "#3B7DD8"]], lines=[[132, 56, 248, 56, "#C98A4B", 7], [127, 82, 253, 82, "#B97A3F", 6], [139, 104, 241, 104, "#C98A4B", 5]], text=[["Jupiter", 190, 152, 18], ["Earth", 366, 100, 18]])))
card(24, "4.3", 131.13, ask("You want to grow a plant. This is step 1. Which sentence is right?", "First, fill the pot with soil.", ("Finally, fill the pot with soil.", "Finally is for the last step."), ("First, you filling the pot with soil.", "For instructions, start with the verb: fill."), why="First shows step 1. Then comes the verb: fill.", fig=scene(160, boxes=[[266, 68, 92, 70, "#D07A45", INK], [254, 48, 116, 24, "#D07A45", INK]], art=[["@soil", 120, 82, 104]], arrows=[[178, 52, 246, 40]])))
named = lambda *n: scene(190, art=[["@" + x, 66 + 116 * i, 74, 104] for i, x in enumerate(n)], text=[[x, 66 + 116 * i, 158, 22] for i, x in enumerate(n)])
FRUIT = scene(140, boxes=[[356, 26, 58, 90, "#FFFFFF", INK], [359, 90, 52, 23, "#F5A623"]], art=[["@strawberry", x, 72, 84] for x in (70, 150, 230)])   # three strawberries, a little juice in the glass
card(24, "4.4", 126.69, ask("You can count strawberries. You have three of them. What do you say?", "a few strawberries", ("a little strawberries", "A little is for things you cannot count."), ("a few strawberry", "More than one: strawberries."), why="Strawberries can be counted: a few strawberries.", fig=FRUIT),
     ask("You cannot count juice. There is not much in the glass. What do you say?", "a little juice", ("a few juice", "A few is for things you can count."), ("many juice", "Many is for things you can count."), why="Juice cannot be counted: a little juice. A lot of works for both: a lot of fruit.", fig=FRUIT))
card(24, "4.5", 124.78, ask("She did not hurry. How did she open the door?", "She opened the door slowly.", ("She opened the door slow.", "Tell how she did it: slow → slowly."), ("She slowly the door opened.", "First the verb and the door, then how: opened the door slowly."), why="An adverb tells how: slow + ly = slowly.", fig=pics("door")))
card(24, "5.4", 126.1, ask("Tom asks a question. Which line is right?", "‘Where is the cave?’ asked Tom.", ("‘Where is the cave’? asked Tom.", "The question mark goes inside the speech marks."), ("Where is the cave? ‘asked Tom.’", "Put the speech marks round the words Tom says."), why="The speech marks go round Tom’s words, with the question mark inside."))
card(24, "6.4", 121.38, ask("The lake was still and shiny. Which sentence is right?", "The lake looked like a mirror.", ("The lake looked a mirror.", "Use like before the thing: looked like a mirror."), ("The lake like looked a mirror.", "First the verb, then like: looked like."), why="looked + like + a noun: looked like a mirror.", fig=pics("lake", "mirror")),
     ask("You hear a loud train. Which sentence is right?", "The train sounded like a dragon.", ("The train sounded like loud.", "After like comes a noun: a dragon."), ("The train sounded a dragon.", "Use like before the thing: sounded like a dragon."), why="sounded + like + a noun: sounded like a dragon.", fig=pics("train", "dragon")),
     alone("Your turn. Look at the new pictures. Make two sentences and say them aloud: one with looked like, one with sounded like.", "🗣 I said them aloud", fig=named("cloud", "sheep", "thunder", "drum"), model=["Did you use like and a noun? You can say:", "The cloud looked like a sheep.", "The thunder sounded like a drum."]))
card(24, "6.5", 144.88, ask("Rina looked for water for a long time. Then a bell rang. Which sentence is right?", "Rina was looking for water when she heard a bell.", ("Rina looked for water when she was hearing a bell.", "The long action is was + -ing: was looking. The short one is heard."), ("Rina was look for water when she heard a bell.", "was + look + -ing: was looking."), why="The long action: was looking. The short action that stops it: heard."))
card(24, "8.4", 130.96, alone("Yesterday a class cleaned the park. Look at the three pictures. Tell the story aloud first: First … Then … In the end …", "🗣 I told the story", fig=scene(190, art=[["@throwaway", 90, 78, 120], ["@recycle", 240, 78, 120], ["@park", 390, 78, 120]], tags=[["1", 90, 166], ["2", 240, 166], ["3", 390, 166]])),
     ask("Now read three stories. Which one is in the right order, like the pictures?", "First, we picked up litter. Then we sorted it. In the end, the park was clean.", ("In the end, we picked up litter. First, we sorted it. Then the park was clean.", "In the end is for the last thing that happened."), ("First, the park was clean. Then we sorted the litter. In the end, we picked it up.", "Was the park clean before they picked up the litter?"), why="First they picked up litter, then they sorted it, and in the end the park was clean."),
     ask("Which sentence tells about yesterday?", "We picked up litter.", ("We pick up litter.", "That is about every day. Yesterday: picked."), ("We picking up litter.", "Yesterday: pick + ed."), why="The past simple tells what happened yesterday: picked, sorted, was."))
stop(24, "8.4", 2, 172.95, ask("Now tell the same news as a story, in the order it happened. Which story is right?", "First, a boy was in danger in the river. Then Bruno jumped into the water. In the end, the boy was safe.",
     ("First, the boy was safe. Then Bruno jumped into the water. In the end, the boy was in danger.", "Was the boy safe before Bruno helped him?"), ("First, a boy is in danger in the river. Then Bruno jumps into the water. In the end, the boy is safe.", "The order is right, but it happened last Sunday: was, jumped."),
     why="First the danger, then the jump, and in the end the boy was safe. The verbs tell the past: was, jumped. The news report started with the rescue, because that is the most important fact."))
spare(24, "8.4", "4.1-k2")   # the hero of the report
card(24, "8.5", 134.11, ask("In the city of 2080 this is a rule for every house. Which sentence is right?", "Every house must have a solar panel.", ("Every house must has a solar panel.", "Must never changes the verb: must have."), ("Every house must to have a solar panel.", "No to after must."), why="must + verb: must have.", fig=pics("house", "solarpanel")))
card(24, "9.2", 133.13, ask("This is your plan for the summer camp. Which sentence is right?", "I’m going to learn to code.", ("I going to learn to code.", "Do not forget am: I’m going to."), ("I’m going to learning to code.", "going to + verb: learn."), why="am + going to + verb: I’m going to learn to code."))
card(25, "1.4", 117.46, ask("‘She is a good swimmer.’ Which word is stronger and more exact than good?", "brilliant", ("nice", "Nice is as plain as good."), ("slow", "Slow has a different meaning."), why="Brilliant means very, very good: She is a brilliant swimmer."))
card(25, "1.5", 116.0, ask("An owl is wise, and my grandpa is just as wise. Which sentence is right?", "My grandpa is as wise as an owl.", ("My grandpa is as wise than an owl.", "as + adjective + as."), ("My grandpa is wiser as an owl.", "The adjective does not change: as wise as."), why="as + wise + as: the two are the same.", fig=pics("grandpa", "owl")))
card(25, "2.4", 108.37, ask("Drink more water. The result: more energy. Which sentence is right?", "If you drink more water, you will have more energy.", ("If you will drink more water, you have more energy.", "No will after if. Will goes in the result."), ("If you drink more water, you had more energy.", "The result is in the future: you will have."), why="If + present simple, will + verb.", fig=pics("bottle")))
DOOR = scene(300, art=[["@painteddoor", 240, 150, 292]])
bricks = lambda w, h, dx=48, dy=24: [[0, y, w, y, "#C98F6B", 2] for y in range(dy, h, dy)] + [[x, y, x, y + dy, "#C98F6B", 2] for j, y in enumerate(range(0, h, dy)) for x in range(dx // 2 * (j % 2) + dx, w, dx)]
STEPS = scene(300, boxes=[[0, 0, 480, 240, "#E0AF8C"], [0, 240, 480, 60, "#C5CAD3"], [160, 222, 160, 26, "#8A94A6", INK], [196, 252, 88, 18, "#8A5A34", INK]], lines=bricks(480, 240), art=[["@door", 240, 124, 206]])   # a real door: a step under it, a mat in front of it
card(25, "3.2", 111.59, alone("Look at the wall. Is it a real door, or is it a painting? Say your guess and one clue that you can see. Start with: It could be … because …", "🗣 I said my guess and my clue", fig=DOOR),
     {"type": "multi", "prompt": "Look closely at the bottom of the door and at the wall. Which two clues show that somebody painted this door? Choose two.", "fig": DOOR,
      "options": [{"t": "The paint has run down over the bricks.", "ok": True}, {"t": "The door stops above the ground: there are bricks under it and no step.", "ok": True}, {"t": "There is a path behind the door.", "ok": False, "fb": "A painter can paint a path too."}, {"t": "The door is open.", "ok": False, "fb": "A painter can paint an open door too."}],
      "reason": "Paint runs down, a real door does not. A real door reaches the ground or a step, but here the wall goes on under it. You can also see bricks in the sky."},
     ask("Before you looked closely, you were not sure. Which sentence gives a guess and a reason?", "It could be a painting because the paint has run down.", ("It is a painting.", "You are not sure, so use could or might."), ("It could be a painting.", "Good guess. Now give a reason with because."), why="Could shows a guess, and because gives the reason. ‘It might be a real door because it is open’ is a good guess too."),
     alone("Here is a door in another wall. Is it real or painted? Say your guess and two clues. Start with: It might be … because …", "🗣 I said my guess and two clues", fig=STEPS, model=["Did you use might or could, and because? You can say:", "It might be a real door because it stands on a step.", "It could be real because there is a mat in front of it and no paint has run down."]))
card(25, "4.2", 115.27, ask("Say which person a pilot is. Which sentence is right?", "A pilot is a person who flies planes.", ("A pilot is a person which flies planes.", "Which is for things. For people, use who."), ("A pilot is a person where flies planes.", "Where is for places. For people, use who."), why="A pilot is a person, so use who.", fig=pics("pilot")))
card(25, "4.4", 108.66, ask("Somebody makes the cakes. We do not say who. Which sentence is right?", "The cakes are made from sticky rice.", ("The cakes make from sticky rice.", "The cakes do not make anything. Use are made."), ("The cakes is made from sticky rice.", "More than one cake: are."), why="are + past participle: are made."))
card(25, "6.1", 116.19, {"type": "match", "prompt": "‘First, we found a clue. We also found a map, but it was wet, so we dried it.’ Match each word with its job in these sentences.", "pairs": [{"l": "first", "r": "shows the order"}, {"l": "also", "r": "adds one more thing"}, {"l": "but", "r": "shows a contrast"}, {"l": "so", "r": "shows a result"}],
     "hint": "What came at the start? What did they find too? A map helps you, a wet map does not: which word joins these two? What did they do then?", "reason": "First shows the order and also adds the map. But shows a contrast: a map is useful, a wet one is not. So shows the result: they dried it.", "fig": pics("clue", "map")},
     ask("‘The cave was small, but it was warm.’ Nothing went wrong here. What does but show?", "a contrast", ("a problem", "Small and warm: nothing is wrong. The two ideas are different."), ("a result", "The cave is not warm because it is small. For a result, use so."), why="But joins two different ideas: small, but warm. Sometimes the second idea is a problem, sometimes it is good news."),
     see=look("Small words show how ideas go together. ‘I like cats. I also like dogs.’ – also adds one more thing. ‘I was tired, but I was happy.’ – but shows a contrast: the two ideas are different. ‘It was cold, so we went in.’ – so shows a result.", pics("cat", "dog")))
card(25, "6.5", 131.69, ask("‘I am thirsty,’ said Amina. How do you report this?", "Amina said that she was thirsty.", ("Amina said that I am thirsty.", "Change I to she and am to was."), ("Amina said that she is thirsty before.", "The verb goes one step back: is → was."), why="I → she, am → was: Amina said that she was thirsty."))
card(25, "7.1", 114.48, ask("Which sentence is a fact that you can check?", "I know that the Romans built roads.", ("I think that their roads were impressive.", "Impressive is what somebody thinks: an opinion."), ("I believe that maps make history easier.", "This is what somebody believes: an opinion."), why="You can check in a history book that the Romans built roads."),
     ask("Which words can come after ‘I think that …’?", "Roman roads were useful", ("useful Roman roads", "After that, you need a subject and a verb."), ("the roads useful", "The verb is missing: were."), why="that + subject + verb: I think that Roman roads were useful. Now say your own opinion with I think that."))
card(25, "7.5", 119.25, ask("First the watchman fell asleep. Later Ani reached the tower. Which sentence is right?", "When Ani reached the tower, the watchman had fallen asleep.", ("When Ani had reached the tower, the watchman fell asleep.", "That says Ani came first."), ("When Ani reached the tower, the watchman has fallen asleep.", "Both things are in the past: had fallen."), why="The earlier action takes had + past participle: had fallen asleep."))
card(25, "8.2", 123.25, ask("Ten years is a length of time. They have lived here … ten years.", "for", ("since", "Since needs the starting point, for example since 2010."), why="for + how long: for ten years."),
     ask("‘She was a child’ is when it started. She has lived here … she was a child.", "since", ("for", "For needs how long, for example for ten years."), why="since + when it started: since she was a child."))
card(25, "8.5", 100.15, ask("Which line gives the rain something that only a person can do?", "The rain taps on the leaves with a thousand fingers.", ("The rain falls on the leaves.", "True, but rain always falls. Give it a human action."), ("The rain is cold and wet.", "This tells what rain is like, not what it does as a person."), why="Tapping with fingers is something people do.", fig=pics("rainy", "leaf")))

# ---------- English Stage 2 (22): on the Grammar page, before the game
ROOM = scene(170, art=[["@book", 80, 85, 104], ["@book", 190, 85, 104], ["@clock", 375, 85, 118]])
card(22, "1.1", None, ask("How many books are there?", "There are two books.", ("There is two books.", "Two books: say there are."), why="Two books: there are.", fig=ROOM), ask("And the clock?", "There is one clock.", ("There are one clock.", "One clock: say there is."), why="One clock: there is.", fig=ROOM),
     say=["How many books are there?", "There are two books.", "There is one clock."])
TOPS = scene(180, art=[["@jumper", x, 74, 110] for x in (90, 240, 390)], text=[["Lucy", 90, 156, 22], ["me", 240, 156, 22], ["you", 390, 156, 22]])
card(22, "1.4", None, ask("Lucy has this one. This is … jumper.", "Lucy’s", ("Lucy", "Lucy has it: add ’s."), ("mine", "Mine is for me."), why="Lucy has it: Lucy’s jumper.", fig=TOPS), ask("I have this one. This one is …", "mine", ("my", "My jumper. This one is mine."), ("yours", "Yours is for you."), why="I have it: it is mine.", fig=TOPS),
     ask("You have that one. Is that one …?", "yours", ("your", "Your jumper. That one is yours."), ("mine", "Mine is for me."), why="You have it: it is yours.", fig=TOPS), say=["This is Lucy's jumper.", "This one is mine.", "Is that one yours?"])
card(22, "1.6", None, ask("One boy talks. What does he say?", "I go to school.", ("We go to school.", "One boy says I."), why="One child: I.", fig=pics("boy", "school", h=170, z=140)),
     ask("The boy talks for all his friends. What does he say?", "We play outside.", ("I play outside.", "He talks for everyone: we."), why="Me and my friends: we.", fig=scene(170, art=[["@girl", 90, 85, 130], ["@boy", 200, 85, 130], ["@girl", 310, 85, 130], ["@ball", 410, 128, 54]])), say=["I go to school.", "We play outside."])
card(22, "2.2", None, ask("Where does she work?", "She works at a fire station.", ("She work at a fire station.", "She works: add -s."), why="She works: the verb ends in -s.", fig=pics("firefighter", "firestation", h=170, z=140)), ask("What does she use?", "She uses a hose.", ("She use a hose.", "She uses: add -s."), why="She uses: the verb ends in -s.", fig=pics("firefighter", "hose", h=170, z=140)),
     say=["She is a firefighter.", "She works at a fire station.", "She uses a hose."])
YES = scene(180, art=[["@dance", 120, 78, 124], ["@run", 360, 78, 124], ["@symtick", 120, 158, 34], ["@symcross", 360, 158, 34]])
card(22, "3.2", None, ask("I like both. I like apples … milk.", "and", ("but", "I like both: say and."), why="Two things I like: and.", fig=pics("apple", "milk", h=150, z=120)), ask("I like dancing, … I don’t like running.", "but", ("and", "One yes and one no: say but."), why="One yes, one no: but.", fig=YES),
     say=["I like apples and milk.", "I like dancing, but I don't like running."])
KICK = scene(180, ovals=[[212, 62, 28, 33, "#3B2A1E"]], art=[["@kick", 240, 90, 165]])   # long hair behind the head: a girl
card(22, "3.4", None, ask("Look at the boy. What is he doing?", "He is jumping.", ("She is jumping.", "A boy: he."), ("He is jump.", "Say is, then jumping."), why="He + is + jumping.", fig=pics("benjump", h=180, z=165)), ask("Look at the girl. What is she doing?", "She is kicking the ball.", ("He is kicking the ball.", "A girl: she."), ("She is kick the ball.", "Say is, then kicking."), why="She + is + kicking.", fig=KICK),
     say=["He is jumping.", "She is kicking the ball."])
I3 = scene(190, art=[["@kite", 90, 78, 120], ["@night", 240, 78, 120], ["@fly", 390, 78, 120]], text=[["kite", 90, 168, 24], ["night", 240, 168, 24], ["fly", 390, 168, 24]])
one = lambda w, h=176: scene(h, art=[["@" + w, 240, 74, 128]], text=[[w, 240, 160, 28]])
IGH = lambda first: look("One sound, three spellings. Look, listen and say each word.", scene(150, art=[["@kite", 90, 75, 128], ["@night", 240, 75, 128], ["@fly", 390, 75, 128]]), "k[i]t[e]", "n[igh]t", "fl[y]", done="🗣 I said the three words", first=first)
stop(22, "4.5", 1, 47.31, ask("Kite has a long i sound. Which letters make this sound in kite?", "i_e", ("igh", "Igh is in night."), ("y", "Y is in fly."), why="kite: i, then e at the end. We write i_e.", fig=one("kite")), look=IGH(True))
stop(22, "4.5", 2, 78.78, ask("Sky and fly have a long i sound too. Which letter makes this sound in fly?", "y", ("i_e", "I and e are in kite."), ("igh", "Igh is in night."), why="fly, sky: the letter y at the end.", fig=one("fly")), look=IGH(False))
stop(22, "4.5", 3, 144.84, ask("Here is a new word: light. Look at its letters. Which word spells the long i sound the same way as light?", "night", ("kite", "Kite has i_e. Look for i_e in light."), ("fly", "Fly has y. Look for y in light."), why="light and night both have igh. Kite has i_e and fly has y.", fig=scene(176, art=[["@lamp", 240, 74, 128]], text=[["light", 240, 160, 28]])), look=IGH(False))
chapters(22, "4.5", to={"The weather this week": "Review: the weather this week", "New words": "Review: weather words", "More new words": "Review: more weather words", "Read along: The weather this week": "Review: read about the weather", "It is… / It isn't…": "Review: It is… / It isn't…"})
note(22, "4.5", 145.5, 154.7, "Long i: kite (i_e), night (igh), fly (y)", y=70)
spare(22, "4.5", "5.1-k1"); spare(22, "4.5", "5.1-k2")   # the weather
card(22, "4.5", None, ask("Which word spells the long i sound the same way as night?", "high", ("my", "My is like fly: y."), ("like", "Like is like kite: i_e."), why="high and night both have igh.", fig=I3), ask("Which word spells the long i sound the same way as kite?", "like", ("high", "High is like night: igh."), ("my", "My is like fly: y."), why="like and kite both have i_e.", fig=I3),
     ask("Which word spells the long i sound the same way as fly?", "my", ("like", "Like is like kite: i_e."), ("high", "High is like night: igh."), why="my and fly both have y.", fig=I3), say=["Kite.", "Night.", "Fly.", "My kite can fly high."])
ZOO = scene(180, art=[["@zoo", 90, 78, 120], ["@lion", 240, 78, 120], ["@lunch", 390, 78, 120]], tags=[["1", 90, 158], ["2", 240, 158], ["3", 390, 158]])
card(22, "5.4", None, ask("Picture 1. Yesterday we … to the zoo.", "went", ("go", "Today we go. Yesterday we went."), ("goed", "Go changes to went."), why="go → went", fig=ZOO), ask("Picture 2. We … a lion.", "saw", ("see", "Today we see. Yesterday we saw."), ("seed", "See changes to saw."), why="see → saw", fig=ZOO),
     ask("Picture 3. We … lunch.", "ate", ("eat", "Today we eat. Yesterday we ate."), ("eated", "Eat changes to ate."), why="eat → ate", fig=ZOO), say=["Yesterday we went to the zoo.", "We saw a lion.", "We ate lunch."])
legs = lambda x, y, z: [[x + a * z / 200, y + b * z / 200, x + c * z / 200, y + d * z / 200, "#7A8794", 6 * z / 200] for a, b, c, d in ((-5, 18, -13, 52), (20, 18, 27, 52), (38, -22, 57, -58), (57, -58, 66, 46))]   # the drawing is a side view with 3 legs: the other 3 stand behind them
CRICKET = scene(196, art=[["@cricket", 240, 100, 200]], lines=legs(240, 100, 200))
COUNT = scene(238, art=[["@cricket", 240, 104, 262]], lines=legs(240, 104, 262), text=[[str(i + 1), round(240 + a * 1.31), 196 + 24 * (i % 2), 23] for i, a in enumerate((-27, -11, 9, 28, 62, 82))])   # one number under each leg
stop(22, "6.2", 1, 55.68, ask("A hamster has four legs. A cricket is an insect. Count its legs. How many legs has it got?", "six", ("four", "Count again: 3 legs in front and 3 legs behind them."), ("eight", "Count again. A spider has eight legs."), why="Three legs on each side: six legs. An insect has six legs.", fig=CRICKET), look=look("Look at the cricket. Listen, then say the sentence.", CRICKET, "A cricket is an insect.", done="🗣 I said the sentence"))
stop(22, "6.2", 2, 149.21, ask("Here are three new animals. Count their legs. Which animal is an insect too?", "the beetle", ("the rabbit", "A rabbit has four legs. An insect has six."), ("the parrot", "A parrot has two legs. An insect has six."), why="A beetle has six legs, so it is an insect, like the cricket.",
     fig=scene(176, art=[["@rabbit", 90, 76, 128], ["@parrot", 240, 76, 128], ["@beetle", 390, 76, 128]], text=[["rabbit", 90, 160, 22], ["parrot", 240, 160, 22], ["beetle", 390, 160, 22]])),
     look=look("Count the cricket’s legs with your finger: 1, 2, 3, 4, 5, 6. Listen, then say the sentence.", COUNT, "An insect has six legs.", done="🗣 I said the sentence"))
chapters(22, "6.2", to={"Kim's pets": "Review: Kim's pets", "New words": "Review: pet words", "More new words": "Review: more pet words", "Read along: Kim's pets": "Review: read about Kim's pets", "can / can't": "Review: can / can't"})
note(22, "6.2", 149.9, 158.45, "A cricket is an insect. An insect has six legs.", y=70)
spare(22, "6.2", "3.1-k1"); spare(22, "6.2", "3.1-k2")   # Kim's pets
card(22, "6.2", None, ask("A cricket … an insect.", "is", ("are", "One cricket: say is."), ("has", "A cricket is an insect. It has six legs."), why="One cricket: it is.", fig=CRICKET), ask("Which sentence is right?", "An insect has six legs.", ("An insect have six legs.", "One insect: it has."), why="One insect: it has.", fig=CRICKET),
     say=["A cricket is an insect.", "An insect has six legs."])
FAR = scene(300, boxes=[[8, 8, 464, 100, "#EAF4FB"], [8, 116, 464, 176, "#FFF6DF"]], art=[["@pear", 130, 58, 44], ["@pear", 300, 58, 44], ["@pear", 344, 58, 44], ["@pear", 388, 58, 44], ["@girl", 60, 214, 130], ["@mango", 160, 222, 78], ["@mango", 288, 222, 78], ["@mango", 354, 222, 78], ["@mango", 420, 222, 78]],
            text=[["over there", 240, 24, 15], ["here", 240, 134, 15]], tags=[["A", 160, 164], ["B", 354, 164], ["C", 92, 58], ["D", 262, 58]])
W = {"This": "Use this for one thing here.", "These": "Use these for more than one thing here.", "That": "Use that for one thing over there.", "Those": "Use those for more than one thing over there."}
which = lambda t, right, why: ask(t, right, *[(w, W[w]) for w in W if w != right], why=why, fig=FAR)
card(22, "7.4", None, which("Look at A. … mango is here.", "This", "One, here: this."), which("Look at B. … mangoes are here.", "These", "Many, here: these."), which("Look at C. … pear is over there.", "That", "One, over there: that."), which("Look at D. … pears are over there.", "Those", "Many, over there: those."),
     say=["This mango is here.", "These mangoes are here.", "That pear is over there.", "Those pears are over there."])
STALL = scene(300, boxes=[[8, 8, 464, 110, "#EAF4FB"], [8, 126, 464, 166, "#FFF6DF"]], art=[["@market", 80, 62, 96], ["@apple", 230, 66, 50], ["@apple", 300, 66, 50], ["@apple", 370, 66, 50], ["@girl", 70, 212, 136], ["@tomato", 200, 222, 74], ["@tomato", 296, 222, 74], ["@tomato", 392, 222, 74]], text=[["over there", 300, 24, 15], ["here", 300, 146, 15]])
stop(22, "7.4", 2, 137.9, ask("The girl is at the market. Look at the tomatoes and the apples. Which sentences are right?", "These tomatoes are here. Those apples are over there.", ("Those tomatoes are here. These apples are over there.", "Near the girl: these. Far away: those."), ("This tomatoes are here. That apples are over there.", "More than one: these and those."),
     why="Many things here: these. Many things over there: those.", fig=STALL), look=look("One thing: this or that. Many things: these or those. Look, listen and say.", FAR, "This mango is here.", "These mangoes are here.", "That pear is over there.", "Those pears are over there.", done="🗣 I said the four sentences"))
spare(22, "7.4", "4.2-k2")   # what Mum buys first

# ---------- English Stage 8: the film starts with the second sentence of Lan's account; the first pause question asks about the first one
note(28, "6.7", 24.75, 51.3, "The account begins: “My name is Lan and I live in Bac Kan.”", "My name is Lan and I live in Bac Kan.")

# ---------- English Stages 6-9: questions about the reading, which the film does not show (READ-FIRST-01). First the 102 first questions, then 34 near the end of a film
read_first(26, "4.5-k1:0 5.3-k1:1 6.4-k1:1 6.5-k1:9+10")
read_first(27, "5.9-k1:0 9.1-k1:1 9.2-k1:0 9.5-k1:0 9.7-k1:1 9.9-k1:0")
read_first(28, "1.2-k1:0 1.5-k1:1 1.6-k1:0+1 1.7-k1:1 2.5-k1:0 2.6-k1:0 2.9-k1:1 3.2-k1:0 3.4-k1:1 3.7-k1:2 4.1-k1:3 4.2-k1:1 4.6-k1:0 4.7-k1:0 4.9-k1:1 5.1-k1:1 5.2-k1:2 5.3-k1:2+4 5.4-k1:1 5.6-k1:1 5.9-k1:0"
               " 6.3-k1:2 6.5-k1:0 6.6-k1:1 7.1-k1:1 7.3-k1:0+2 7.4-k1:0 7.6-k1:2 8.1-k1:1 8.2-k1:1 8.3-k1:0 8.4-k1:2 8.6-k1:0 8.9-k1:0 9.2-k1:0 9.3-k1:0 9.4-k1:2 9.5-k1:1 9.6-k1:3 9.7-k1:0 9.9-k1:3")
read_first(28, "3.5-k7:2 4.5-k6:2 4.5-k7:3 4.9-k7:2 5.9-k7:4 6.2-k7:3 7.2-k7:2 7.9-k7:4 9.7-k6:2 9.9-k7:3")
read_first(29, "1.1-k1:1 1.2-k1:1 1.4-k1:1 1.7-k1:0 2.2-k1:0 2.3-k1:3 2.5-k1:2 2.9-k1:0 3.2-k1:0+4 3.4-k1:3 3.6-k1:0 3.9-k1:1 4.1-k1:1 4.4-k1:2 4.6-k1:3 5.1-k1:3 5.2-k1:2 5.3-k1:0 5.4-k1:3 5.5-k1:0 6.1-k1:3 6.2-k1:2 6.3-k1:2 6.4-k1:2 6.6-k1:0"
               " 6.7-k1:1 6.9-k1:0+3 7.1-k1:0 7.2-k1:2 7.3-k1:2 7.4-k1:2 7.5-k1:4 7.6-k1:3 7.7-k1:2 7.9-k1:3 8.1-k1:2 8.2-k1:4 8.3-k1:1 8.4-k1:2 8.5-k1:3 8.6-k1:2 8.7-k1:2 8.9-k1:2 9.1-k1:1 9.2-k1:3 9.3-k1:3 9.4-k1:3 9.5-k1:3 9.6-k1:1 9.7-k1:1 9.9-k1:3")
read_first(29, "1.2-k6:3 1.5-k7:2+4 1.9-k6:2 1.9-k7:4 2.9-k6:2 2.9-k7:4 3.2-k7:4 3.9-k6:2 3.9-k7:3 4.9-k6:3+4 5.5-k7:4 5.9-k6:2 5.9-k7:4 6.2-k7:4 6.6-k7:4 6.9-k6:2 6.9-k7:4 7.5-k7:4 8.2-k7:1 8.4-k7:4 8.5-k7:2 8.9-k7:4 9.5-k7:4 9.9-k7:3")
note(29, "1.9", 98.0, 107.2, "First person: I, me, my.")   # question 3 asks for "first person"; this film says it only afterwards, English 7 7.9 with these words before

# ---------- Science: the guide's voice tells the learner to do something that is only to watch, or never to do. Until the film has its new sentence the picture says the safe thing (said: gone when the film no longer says it; Codex, 25 Dec 2026)
note(4, "2.3", 107.72, 113.9, "Never touch a hot bulb!", y=68, said="Touch an old bulb")
note(4, "6.3", 58.29, 63.0, "Look at the drawing. Never cut a wire.", y=68, said="Cut a wire open")
note(6, "2.2", 40.98, 47.7, "Only watch. Never hold metal in a flame.", y=68, said="Hold one end of a metal rod")
note(7, "9.4", 122.65, 133.0, "Do not try this. The drawing still shows the nail, not the two solutions.", said="Now mix two clear solutions")   # the picture of the two solutions comes before question 4
note(7, "9.4", 138.67, 148.9, "Watch the gas tests. Do not try them yourself.", said="Hold a lighted splint")
note(7, "11.3", 22.46, 27.0, "Do not touch a lamp that is on. It can be hot.", said="Hold your hand near a lamp")

# ---------- 25 rows of the outside check that waited for proof, and the same statements elsewhere (25 Dec 2026, evening): the voice stays, the picture gives a rule its condition (RULE-LIMIT-01), says the safe thing (SPOKEN-TASTE-01) or the right number.
# each line: from, to, words, y, and a piece of the old sentence: the line goes by itself when the film says it better
TIMES, OVER = "Positive number × number between 0 and 1 → smaller", "Positive number ÷ number between 0 and 1 → bigger"; SAME, TASTE = "Multiply or divide both by the same number. Never add.", "Never taste things in a science lesson."
LESS, LAMPS = "Multiplying by a number less than 1 makes the answer smaller", "Example numbers: real lamps turn less of the energy into light."
WARM = "Better numbers: about 15 °C on average in warm periods like today, about 5 °C colder in cold periods."
for st, sid, *lines in (
    (11, "7.2", (86.9, 95, "The duck goes away.", 77, "How many are in the circle Lives in water")),   # the question after it is about the picture without the duck (its own words: young/maths_book.py)
    (13, "6.2", (191.7, 202, SAME, 80, "do the same to the top and the bottom"), (235.1, 241, SAME, 76, "do the same to the top and the bottom")),
    (14, "4.2", (32.2, 36.6, "This fits a fair dice.", 81.5, "So the numbers are equally likely"), (57.1, 60.6, "This fits a fair coin.", 77, "So heads and tails are equally likely"), (80.2, 82.3, "The red part is probably bigger.", 81.5, "The red part must be bigger"), (97.4, 99.9, "Yes: this fits a fair coin.", 81.5, "26 and 24 are both close to 25")),
    (15, "7.1", (171.8, 177.4, SAME, 76, "do the same to the top and the bottom")),
    (16, "1.1", (175.1, 185.2, "Positive number: × 10 → bigger, ÷ 10 → smaller", 77, "Divide makes a number smaller")),
    (17, "3.1", (140.8, 145.3, "Positive number: × 10, 100 or 1000 → bigger, ÷ → smaller", 79, "Multiplying makes the number bigger"), (281.9, 286.3, "Positive number: × 10, 100 or 1000 → bigger, ÷ → smaller", 76, "multiplying makes it bigger")),
    (17, "4.3", (105.7, 110.9, TIMES, 83, LESS), (237.4, 244.2, TIMES, 50, LESS), (253.9, 262, TIMES, 70, "Multiplying by a number between 0 and 1 makes the answer smaller")),
    (17, "7.3", (245.2, 253, TIMES, 70, "Multiplying by a fraction smaller than 1"), (265.7, 270, "Positive number × proper fraction → smaller", 77, "multiplying by a proper fraction")),
    (17, "7.4", (248, 251.6, "Positive number ÷ proper fraction → bigger", 77, "Dividing by a proper fraction")),
    (18, "1.4", (130.6, 137.2, "Any number except 0: we cannot work out 0 ÷ 0.", 84, "any number divided by itself is 1"), (261.7, 267, "True for every y except 0.", 62, "anything divided by itself is 1")),
    (18, "3.1", (112.4, 117.2, OVER, 84, "Dividing by a number between 0 and 1"), (137.5, 144.8, "Positive number: × between 0 and 1 → smaller, ÷ → bigger", 84, "Multiplying by a number less than 1 gives"), (270.8, 280.2, "Positive number: × between 0 and 1 → smaller, ÷ → bigger", 80, LESS)),
    (18, "4.2", (265.4, 274.1, TIMES, 70, "Multiplying by a number between 0 and 1")),
    (18, "4.3", (76.5, 86, OVER, 80, "Dividing by a number between 0 and 1"), (241.6, 249, OVER, 73, "Dividing by a number between 0 and 1")),
    (18, "7.5", (73.8, 78.8, OVER, 74, "Dividing by a fraction less than 1"), (95.5, 99.7, "Positive number ÷ proper fraction → bigger", 82, "Dividing by a proper fraction")),
    (18, "9.1", (213.7, 222, "True for ordinary paper. A huge, thin sheet can be folded more often.", 68, "too thick to fold again")),
    (19, "1.2", (65.7, 69.7, "Positive numbers between 0 and 1 → negative power", 86, "Small numbers, less than 1"), (108.6, 112.2, "Positive numbers between 0 and 1 → negative power", 72, "A number less than 1 gets a negative power")),
    (19, "3.2", (201.9, 206.8, OVER, 78, "Dividing by a number less than 1")),
    (19, "8.4", (171.6, 176.2, OVER, 78, "Dividing by a fraction less than 1")),
    (3, "2.3", (94.9, 100.4, TASTE, 77, "Taste it.")),
    (3, "2.5", (100.9, 106.1, "Iron and steel stick to a magnet.", 77, "Only iron does")),
    (5, "2.4", (10.2, 18, "When you tap: more water → lower note", 62, "taps them"), (127, 133.9, "Tap: more water → lower note. Blow: more water → higher note.", 62, "Jay's bottles")),   # over the words in the drawing: they are right for blowing only
    (5, "3.4", (118.8, 124, TASTE, 77, "You can taste it")),
    (7, "4.3", (27, 36, "Estimates differ. One careful estimate is about 8.7 million species.", 52, "30 to 50 million on Earth")),
    (7, "6.2", (194.3, 207, "Only in the school lab, with your teacher.", 75, "Heat crushed ice")),
    (7, "8.1", (173.6, 179.1, "Watch only. Do not try this test yourself.", 73, "hold a lighted splint")),
    (7, "8.2", (43.9, 52.6, "Never taste or touch a chemical to test it.", 71, "Alkalis taste bitter")),
    (7, "8.3", (37.9, 57, "Ask an adult to help. Do not use bleach or cleaning products.", 76, "different household liquids"), (215.1, 222.4, "The results were published in 2017.", 69, "In 2013, a team")),
    (7, "9.4", (48.6, 57.9, "Never try this. Concentrated sulfuric acid burns skin and eyes.", 76, "sulfuric acid with white sugar"), (109.9, 113.8, "Only with your teacher: copper sulfate is harmful.", 75.5, "Place an iron nail"), (113.9, 122, "The drawing stays blue. In real life the solution turns pale green.", 75.5, "The solution turns pale green"), (160.1, 168.3, "Watch only. Do not try this test yourself.", 75, "light a wooden splint")),
    (7, "10.4", (126, 131.7, "True when air resistance is too small to matter.", 60, "hit the ground together"), (169.4, 179.1, "True when air resistance is too small to matter.", 68, "fall at the same rate, whatever their weight")),
    (7, "11.3", (48.3, 57, LAMPS, 72, "an LED gives 90 percent")),
    (7, "12.1", (169.9, 179.7, "Safe only if the plastic is not broken and your hands are dry.", 77, "touch them safely")),
    (7, "12.4", (102.9, 108.6, "Gravity still pulls them. They float because they fall around Earth with the station.", 68, "Without gravity"), (108.7, 121, "Only trained people do this. Never put electricity on your body.", 70, "electrical muscle stimulation")),
    (7, "13.4", (103.2, 108, "The water in the cup is not salty. Never taste an experiment.", 77, "does not taste salty")),
    (7, "14.4", (27.8, 33.9, "His book with this model is from about 150 CE.", 45, "Around 100 CE, Ptolemy")),
    (8, "1.1", (117.9, 122.5, "The colour shows it: orange-brown means no starch was found.", 84, "so it has no starch"), (202.3, 207, "Not every plant fat: coconut oil is mostly saturated fat.", 79, "healthier than animal fats")),
    (8, "2.3", (95, 107, "Usually about 44% is red blood cells: 55 + 44 + 1 = 100.", 71, "41 percent is red blood cells")),
    (8, "7.2", (91, 98.4, "Sherbet is a sweet. Never taste things in a science lesson.", 72, "Add water, and they react"), (109.2, 117.5, "Only in the school lab, with your teacher.", 72, "heat green copper carbonate")),
    (8, "9.2", (65.9, 79.4, "Every scuba diver must come up slowly, from any depth, to avoid decompression sickness. Submarines need strong hulls.", 29, "deeper than about 40 metres")),   # over the card of the film, which names a depth too
    (8, "13.2", (26.5, 42.4, WARM, 26, "between about 4.5 and 12 degrees"), (42.7, 60.4, WARM, 26, "between about 4.5 and 12 degrees")),   # over the card of the film with the same numbers, until it goes
    (9, "1.1", (219.1, 228.3, "Only with your teacher. Keep ethanol away from every flame.", 42, "then in ethanol")),
    (9, "6.2", (72.5, 89.7, "Only with your teacher: this can harm skin and eyes.", 74, "Drop copper into silver nitrate"), (89.9, 99.5, "Only with your teacher: copper sulfate is harmful.", 74, "Hang a clean iron nail")),
    (9, "7.2", (108.2, 113, "Only in the school lab, with your teacher. Wear goggles.", 45, "warm dilute sulfuric acid")),
    (9, "10.2", (58.7, 65.4, "Example numbers: real lamps give less light.", 79, "An LED lamp gives 75 joules"))):
    for a, b, text, y, old in lines: note(st, sid, a, b, text, y=y, said=old)
# the last film of a unit in Science 7-9 ends with questions about the whole unit; its picture only says "Your turn to shine"
for st, u in [(st, u) for st in (7, 8, 9) for u in range(1, 15)]:
    for s in json.load(open(os.path.join(ROOT, f"web/content/stage{st}-unit{u:02d}.json"), encoding="utf-8"))["sections"]:
        c = (s.get("lv") or {}).get("captions") or []; i = next((i for i, x in enumerate(c) if x[1] == "Now it is your turn to shine!"), None)
        if i is not None: note(st, s["id"], c[i][0], next(x[0] for x in c[i:] if x[1].startswith("Question 1")) - .1, f"Unit {u} review: these questions are about the whole unit.")
# ---------- Science 7-9, the 20 repaired films (S09-S43): what two viewers found from the first second to the last (night of 25 Dec 2026). The seconds of the old and the new film are the same; the piece of the sentence says for which of them a line is
for st, sid, *lines in (
    (7, "1.1", (216.7, 223.8, "What we know: a friend asked her for an instrument to measure density.", 55, "Hypatia of Alexandria invented a way")),
    (7, "1.4", (243, 250.6, "But not every cancer can be cured yet.", 50, "Some cancers can be cured"), (296.5, 310.3, "2. “Plants are happier under blue light”: is this a testable hypothesis? Why, or why not?", 28.7, "plants are happier under blue light")),   # over the card: it shows the code of its quotation marks
    (7, "2.1", (114.1, 119.8, "SI units: metre, kilogram, second, kelvin …", 74, "already given in an SI unit"),
     (176.15, 180.1, "Convention = agreement: many countries agreed to use the same units.", 75.5, "The Metre Convention was signed"), (180.35, 188, "Prototype metre = a metal bar that showed exactly how long one metre is.", 75.5, "The international prototype metre")),
    (7, "6.5", *[(48.9, 53.6, "Vinegar: water and ethanoic acid mixed together, not chemically combined.", 66, x) for x in ("vinegar, aspirin and baking soda are all compounds", "Vinegar is a mixture")]),
    (7, "13.1", (110.4, 118, "Plate = crust + the stiff top of the mantle: together about 100 km thick.", 55, "The plates are about 100 kilometres thick")),
    (7, "14.2", (48.1, 51.6, "Earth turns: coasts pass through both bulges.", 73, "two high tides and two low tides in a lunar day")),
    (8, "1.1", (226, 230.8, "1, 2, 3 are energy sources, not a fixed order.", 75, "So we need a balance of all nutrients")),
    (8, "1.3", (234.5, 242.4, "Think about the second question: why do we need fibre?", 62, "Question 3: Is fibre a nutrient?"), (242.7, 247.7, "Some books call fibre a nutrient, too.", 66, "No, it isn't digested")),
    (8, "5.3", (85.8, 92.2, "Only a model: the real difference is much smaller.", 71.6, "one sugar cube might saturate the water"), (100.5, 103.3, "The graph comes in a few seconds.", 50, "Here's a graph of solubility"),
     (103.5, 115.4, "True for most solids. Gases dissolve less in hot water.", 60, "they all rise as the water gets hotter"), (196.1, 199, "“Pure” here: only one dye.", 62, "The ink is a pure substance")),
    (8, "10.1", (159.6, 165.7, "Tinted = coloured. The light goes straight through, so you see clearly.", 68, "can be tinted and still give a clear view"), (165.95, 172.8, "Scatter = send in many directions. Some light gets through, but you cannot see clearly.", 68, "such as frosted glass, scatter light")),
    (9, "5.1", (24.9, 33, "Coal is mostly carbon, with other substances mixed in.", 60, "Diamond and coal are both made of carbon")),
    (9, "13.1", (116.5, 122, "But this drawing shows plates moving apart.", 76, "Where plates push together"))):
    for a, b, text, y, old in lines: note(st, sid, a, b, text, y=y, said=old)
note(8, "14.3", 74.5, 80.8, "In fact sunlight pushes a solar sail. The push of the solar wind is far too weak.", y=70.4, said="pushed by the solar wind")   # thousands of times weaker; the line lies over the card "Solar sails ride the solar wind."
# the dots of the current run on although the circuit is broken (two films outside those 20): these lines go when the picture is drawn again
note(8, "11.2", 55.7, 65.9, "No current flows now: the dots should stop.", y=76.5, said="Open the switch: the current stops")
note(9, "12.2", 59.1, 65.9, "The path is broken: the dots should stop.", y=69, said="the only path is broken")
before(7, "9.4", "s7u09v4k4", look("Here are the two clear solutions. When they are mixed, a white solid appears.", {"kind": "tubes", "items": [{"label": "1", "solution": "silver nitrate"}, {"label": "2", "solution": "sodium chloride"}, {"label": "1 + 2", "solution": "after mixing", "solid": "#FFFFFF"}]}))
before(8, "5.3", "s8u05v3k5", look("Here is the graph. Each line is one solid. Follow a line from left to right: the water gets hotter. What happens to the mass that dissolves?",
    {"kind": "linegraph", "x": {"min": 0, "max": 60, "step": 20, "label": "temperature (°C)"}, "y": {"min": 0, "max": 300, "step": 50, "label": "mass that dissolves in 100 g of water (g)"},
     "series": [{"label": "sugar", "pts": [[0, 179], [20, 204], [40, 238], [60, 287]]}, {"label": "potassium nitrate", "pts": [[0, 13], [20, 32], [40, 64], [60, 110]]}]}))
card(7, "7.1", 207.86, ask("PREDICT: a steel spoon, a wooden spoon and a plastic spoon stand in the same hot water. A small bead of butter is stuck near the top of each handle. Which bead will melt and fall first?", "the bead on the steel spoon",
    ("the bead on the wooden spoon", "Heat travels only slowly through wood."), ("the bead on the plastic spoon", "Heat travels only slowly through plastic."), ("all three at the same time", "The water is equally hot, but heat does not travel equally fast through steel, wood and plastic."),
    why="Heat travels quickly through a metal such as steel, so the butter on the steel spoon gets warm first. Now watch."))
renew(7, "7.1-k4 13.1-k4 14.2-k4"); renew(8, "6.2-k2 6.2-k7 10.1-k1 14.2-k2 14.2-k3")   # the right answer changed: other pairs, another number, a second part
# the voice asks one thing and the question that opens asked another (VOICE-ASKS-01, 26 Dec 2026): the question now asks what the voice asks; only where the voice goes on with "Pause and decide." is there room for a card. The second of the card: .21 s before that sentence, quiet in four films with the same voice
card(9, "8.3", 37.32, ask("PREDICT: two identical tablets go into water at 20 °C. One is whole, the other is crushed into powder. Which one will stop fizzing first?", "the crushed one", ("the whole one", "The water reaches only the outside of a whole tablet. It reaches much more of the powder at once."),
    ("both at the same time", "The mass is the same, but the water reaches many more particles of the powder at once."), ("neither: they never stop", "The fizzing stops when the tablet is used up."),
    why="The powder has a much larger surface area, so it reacts faster and is used up first."))
renew(7, "6.6-k1 7.1-k7 7.3-k6 7.4-k5 8.2-k7"); renew(8, "2.2-k5 6.3-k7 9.2-k4"); renew(9, "2.1-k5 4.2-k7 8.2-k2 8.2-k3 8.2-k5 9.1-k5 9.2-k6 11.1-k7")
renew(7, "5.1-k7 6.6-k5 7.2-k6 7.3-k3 7.4-k2 9.1-k5 10.3-k4")   # an independent reader (26 Dec 2026): what the voice asks (5.1), and questions that had the answer of the next one or asked the same thing twice
# asked before it is said (ASK-BEFORE-TOLD-01): pairs that the film has said by then; once a line says it before the question
renew(7, "3.3-k2 9.1-k2 9.2-k3 11.4-k5 13.2-k4"); renew(8, "9.4-k3"); renew(9, "3.1-k5 3.3-k6 11.1-k2")
# an independent reader, 26 Dec 2026: another number, two things instead of one, and the voice's question why instead of which way
renew(8, "8.1-k3 9.4-k5 14.3-k6")
note(7, "13.3", 98.1, 101.6, "Extra carbon dioxide traps more heat: global warming.", y=77, said="It also increases the carbon dioxide in the air")
# why two decimal places: hundredths to count (the film only counts places)
def hundred(c, r):   # a big square of 100 small ones: c columns are blue, r rows are yellow, green where they cross
    x, y, k = 118, 40, 26; return scene(312, boxes=[[x, y, 10 * k, 10 * k, "#FFFFFF"], [x, y, c * k, 10 * k, "#9EC1F2"], [x, y, 10 * k, r * k, "#FFE08A"], [x, y, c * k, r * k, "#7FC58B"]],
        lines=[[x + i * k, y, x + i * k, y + 10 * k, INK, 1.2] for i in range(11)] + [[x, y + i * k, x + 10 * k, y + i * k, INK, 1.2] for i in range(11)], text=[[f"0.{c}", x + c * k / 2, 22, 20], [f"0.{r}", 92, y + r * k / 2, 20]])
card(17, "4.3", 105.3, ask("Why are there 2 decimal places? The big square is 1. It has 100 small squares, so each one is a hundredth. 0.3 is blue and 0.2 is yellow. In how many small squares do they cross?", "6", ("5", "That is 3 + 2. Count the green squares."), ("50", "That is 30 blue and 20 yellow squares. Count only the green ones, where they cross."),
     why="6 small squares are 6 hundredths: 0.3 × 0.2 = 6/100 = 0.06. Tenths × tenths make hundredths, so there are 2 decimal places.", fig=hundred(3, 2)),
     ask("Now 0.4 is blue and 0.3 is yellow. What is 0.4 × 0.3?", "0.12", ("1.2", "The 12 green squares are hundredths, not tenths."), ("0.7", "That is 0.4 + 0.3. Count the green squares: 3 rows of 4."), why="3 rows of 4 make 12 green squares: 12 hundredths. 0.4 × 0.3 = 0.12.", fig=hundred(4, 3)))


# ---------- English Stages 1-9 (21-29), round of 25 Dec 2026 (EN; rows E22-E102 of the outside check and the same kind elsewhere): the voice says a fact or a rule that is wrong or too wide,
# something that the reading says in another way, or an answer without its question. The right thing stands on the picture in those seconds (said=: gone with the new sentence); the explanation and the practice say it too.
note(21, "3.2", 227.7, 241.7, "Can you fly?", y=71, said="No, I can't fly.")   # an answer to say, and nobody has asked
note(21, "5.4", 229.3, 241.1, "Are the potatoes in the ground?", y=71, said="Yes, they are.")   # the picture is a potato, the question before it was about carrots
note(21, "6.2", 243.5, 255.9, "Are you playing the piano?", y=71, said="Yes, I am.")   # the picture is a piano, the question before it was about a guitar
note(21, "9.4", 228.2, 240.4, "Does the paper clip float?", y=71, said="No, it doesn't.")
note(22, "6.4", 185.4, 195.5, "Do butterflies taste with their feet?", y=71, said="Yes, they do.")   # E22
note(22, "8.3", 50.6, 54.8, "Building: a house, a shop or a school.", y=62, said="A very tall house with many homes.")   # E25
note(22, "8.4", 170.5, 190.8, "Will the ball slide down the slide?", y=71, said="Will it slide?")
note(22, "8.4", 191.1, 201.1, "Will the ball stay at the top?", y=71, said="No, it won't.")
note(23, "3.2", 86.5, 94.4, "This is about the past.", said="They see a tent")   # good English on its own: without the time nobody can find a mistake
note(23, "5.3", 113.5, 117.4, "The missing word is “of”: a lot of straws.", said="We need Some.")   # E28
note(23, "5.6", 97.2, 105.5, "Linh is the writer.", said="written with Linh.")   # with Linh = together with her
note(24, "1.1", 94.0, 97.6, "Twelve! Leo has twelve cousins.", said="Leo has ten")   # E29
note(24, "3.6", 131.3, 135.1, "You may also hear: made from wood.", said="We need of.")
note(24, "7.5", 129.8, 139.2, "The story happened long ago.", said="Why does the emu cut its wings?")
note(25, "6.5", 170.8, 175.8, "Still true? “She will go” is right, too.", said="We need would.")
note(25, "6.6", 92.1, 94.5, "… written by Kim and Diego.", said="written by Kim.")
note(26, "1.6", 250.7, 257.2, "You may also hear: Also, it is my …", said="also does not start the sentence")
note(26, "2.4", 297.0, 300.7, "I, he, she: was born. You, we, they: were born.", said="We always say was born.")
note(26, "2.4", 544.9, 548.6, "I, he, she: was born. You, we, they: were born.", said="We always say was born.")
note(26, "4.4", 97.4, 101.1, "Furthermore = also. It adds one more reason.", said="also; and more importantly")   # E79
note(26, "4.4", 223.4, 227.1, "Furthermore = also. It adds one more reason.", said="also, and more importantly")   # E80
note(26, "4.4", 273.7, 277.6, "One more reason: it doesn't have to be more important.", said="another, more important reason")   # E81
note(26, "6.1", 397.8, 402.7, "Also right: I'm interested to hear more.", said="Interested always goes with in.")
note(26, "6.3", 109.3, 113.1, "Astronauts feel no gravity, but it is there.", said="almost no gravity")
note(26, "6.3", 162.6, 166.1, "Astronauts feel no gravity, but it is there.", said="There is no gravity")
note(26, "7.5", 348.3, 363.6, "You are glad that it rained. Which line says so?", said="Thank you for the rain.")   # the poem thanks the sun, so both lines are English
note(26, "7.5", 364.2, 368.1, "B is right English, too: here you thank the rain.", said="not thank you to")
note(26, "9.6", 428.0, 432.3, "If you are back, say: I have been to the Art Quarter.", said="Go becomes gone.")   # ESL 7 1.6 teaches it: gone = still there
note(27, "1.2", 171.4, 179.6, "The word must end like this: stop, plan. Not play.", said="double the consonant")
note(27, "3.2", 376.1, 381.3, "You may also hear: made from gold.", said="so made of.")
note(27, "4.6", 133.2, 136.9, "Fact check: wood does not get harder in water.", said="Surprisingly, for something")   # E87-E89
note(27, "4.6", 185.7, 200.6, "Fact check: the wood does not get harder. The mud keeps out the air, so it lasts.", said="wood becomes harder")
note(27, "4.6", 293.7, 296.0, "Wood does not get harder.", y=80, said="Pause the video and answer.")   # the card of the film still shows the old sentence of 4.6-k6: take this line out with the new film
note(27, "4.6", 324.4, 344.2, "Look at the words, not at the fact: wood does not get harder under water.", said="Wood gets harder")
note(27, "5.1", 113.8, 119.0, "For verbs. A noun is fine: good at maths.", said="we always use the i n g form")
note(27, "5.5", 129.9, 133.0, "But long → the longest, new → the newest.", said="Double the last letter")
note(27, "7.1", 331.5, 336.6, "“In a big company” is right, too.", said="An before a vowel sound")
note(27, "7.2", 283.1, 287.2, "Also right: I'm interested to hear more.", said="Interested always takes in.")
note(27, "7.3", 125.7, 129.2, "People say both. Here we practise hard + to + verb.", said="It's hard reading is wrong")   # E90
note(27, "7.3", 270.6, 283.9, "Both are English. Which one has to + verb?", said="Which is correct?")   # E91
note(27, "7.3", 305.8, 320.9, "Use to + verb in both parts.", said="It's hard reading the menu and")   # E92
note(27, "7.4", 282.9, 286.1, "A noun is fine, too: I enjoy music.", said="Enjoy is always followed")
NEITHER = "“Neither of them like” is informal. In writing: likes."
note(27, "8.4", 217.1, 221.1, NEITHER, said="Neither of them like is a common mistake"); note(27, "8.4", 325.8, 331.4, NEITHER, said="Neither of them plus a singular verb")
note(27, "9.1", 343.8, 348.2, "Also right if it is still true: I live in Hue.", said="Live moves back to lived.")
note(28, "3.5", 325.5, 333.9, "Finland really has about 5.6 million people.", said="Five million, no s.")
note(28, "6.1", 183.7, 187.3, "True in winter, but not always in summer.", said="Ha Noi isn't as hot")
note(28, "7.3", 276.1, 293.4, "The writer means: she wanted to help.", said="She insisted on help.")   # insist on help = ask firmly for help
BOTH = "Both can be right. Which one moves the tense back?"   # she said she is training: right while it is still true (ESL 6 6.3 says so at 280.8 s)
note(28, "7.6", 294.0, 304.3, BOTH, said="Which is correct?")
note(28, "7.6", 304.5, 309.1, "One step back: has seen → had seen, is → was.", said="After said, use the past perfect.")
note(28, "7.6", 344.9, 348.7, "Still busy? “I have been busy” is right, too.", said="I had been busy.")
note(28, "8.1", 306.9, 311.4, "Also right: He hasn't yet started it.", said="He hasn't started it yet.")
note(28, "9.7", 174.0, 177.3, "You may also hear: special for me.", y=78, said="Special for is wrong."); note(28, "9.7", 304.6, 308.6, "You may also hear: special for me.", y=78, said="Special to me.")
note(29, "2.9", 112.1, 116.9, "Before the verb is right, too: The judge wisely decided.", said="After the verb.")   # E100
note(29, "2.9", 273.0, 275.7, "The mistake: wise → wisely", said="We need the adverb after the verb.")
note(29, "2.9", 342.3, 345.7, "After it or before it: He angrily shouted.", said="Put them after the verb.")
card(29, "2.9", 275.45, ask("Look at this sentence: “The judge wisely decided.” Is it right, too?", "Yes. The adverb can also stand before the verb.", ("No. The adverb always comes after the verb.", "In the story the student “happily ate his rice”. Where does “happily” stand?"),
     ("No. Before the verb we need “wise”.", "“Wise” tells us about a person: a wise judge. How he decided needs -ly."), why="The mistake in A was “wise”, not its place. “The judge wisely decided” and “The judge decided wisely” are both right."))
note(29, "3.7", 318.9, 325.8, "Also right: “while we cycled” and “we were soaking”.", said="While we were cycling.")
note(29, "6.3", 314.8, 327.4, BOTH, said="Which is correct?")
note(29, "7.4", 304.5, 318.2, BOTH, said="Which is correct?")
note(29, "8.1", 329.5, 334.3, "“It rains often” is right, too. More usual: it often rains.", said="It often rains.")
note(29, "8.4", 98.7, 105.6, "Careful: “stop to buy” means something else.", y=80, said="Not to plus infinitive.")   # E102
note(29, "8.4", 303.6, 319.9, "The student means: no more bottled water.", said="we stopped to buy bottled water")
note(29, "8.4", 322.3, 325.9, "Stopped to buy = made a stop in order to buy.", said="Stopped buying.")
note(29, "9.4", 309.9, 322.3, BOTH, said="Which is correct?")
note(29, "9.4", 359.2, 363.5, "Also right if it is still true: he is very happy.", said="He was very happy.")


# ---------- what two viewers found in the repaired films of Science 3-6, Maths and English, and time lines whose "now" stands in the past (FX-B, 26 Dec 2026). The seconds of the old and the new film are the same;
# most lines are right for both. Each line: from, to, words, y, a piece of the sentence that is said then (the line goes with a film that says it better) or the file of the film (it goes with the next film of this lesson).
# A line that speaks of the drawing has to go by hand when its scene is drawn again: 4 6.3, 5 3.1, 14 4.2, 15 2.2, 16 1.1, 17 1.2, 17 5.3, 17 11.1, 18 3.1, 21 9.6, 24 5.5, 27 2.4 (121 s)
CARS, KIND, MASS = "Check the cars. Go with a grown-up.", "But: good at = skilled, good to = kind.", "A glass of salt water weighs more."
SPOT, TWO = "“Now” is at the red line, not at the dot.", "Not for every conversion: 0\u00a0°C\u00a0=\u00a032\u00a0°F."
for st, sid, *lines in (
    (3, "6.2", (10.9, 16, "Each night it is in a new place.", 77, "It travels across the sky"), (106.1, 111.2, "Each night it moves a little further.", 77, "Nadia watched the Moon orbiting")),   # the way across the sky in one night comes from the turning Earth
    (4, "2.3", (84.6, 86.8, "And a little heat, too.", 60, "Light and sound!")),
    (4, "6.1", (80.2, 83, "The rubber band stops the electricity.", 77, "sc4/6-1.mp4?v=7303413")),   # the dots of the current run on
    (4, "6.3", (123.2, 128.7, "Special rubber gloves and boots, not wool or leather.", 70, "Electricians wear rubber gloves")),   # the picture: knitted gloves and a leather boot
    (5, "3.1", (80.3, 91, "Think of dry soil in this jar. Water goes in. Bubbles come up.", 70, "Pour water onto dry soil"), (99.7, 103.4, "This is a fizzy drink.", 50, "the bubbles in fizzy drinks")),   # over the wrong label "vinegar"
    (6, "2.2", (82.7, 86.9, "Heat goes through plastic very slowly.", 76, "The heat can't get through it")),
    (14, "4.2", (82.4, 97.2, "New question: 50 coin flips, heads 26, tails 24. Are heads and tails equally likely?", 31, "50 coin flips: heads 26")),   # over the answer of the question before ("no")
    (15, "2.2", (115.2, 132.3, "6 was for the hexagon. Now the triangle!", 76, "does an equilateral triangle have")),   # the answer of the question before ("6") stays on the picture
    (16, "1.1", (44.6, 49.3, "52 is 5 tens and 2 ones.", 62, "Each place is worth 10 times"), (131, 132.9, "4.05: four point zero five", 62, "4.05!"), (146.1, 159.5, "What is the 8 worth in 6.184?", 65, "Pause here if you need more time")),
    (17, "1.2", (219.7, 225.6, "Start at −7. Move 2 to the right: −5.", 58, "start at negative 7"), (256.8, 261.3, "5 × (−4) = −20", 79, None)),   # the subtitle covers the numbers
    (17, "5.3", (56.8, 66.8, "The yellow triangle is a set square. A protractor is a half circle.", 74, "Remember how to use a protractor"), (161, 171.8, "A and B are the bottom corners. D is above A, C is above B.", 77, "draw the side A B")),
    (17, "11.1", (260.4, 265.9, "x = 1: 3 × 1 + 4 = 7. So y = 3x + 4.", 64, "When x is 1, 3 x is 3")),   # the picture: "3x · 3 + 4 = 7"
    (17, "11.4", (56.6, 61.3, TWO, 82, "It is a straight line through 0, 0"), (244.8, 249.3, TWO, 60, "a conversion graph is a straight line"), (244.6, 249.9, "Directly proportional: double the dollars, and the euros double, too.", 60, "directly proportional")),
    (18, "3.1", (250.5, 254.6, "5 ÷ 0.01 = 500 is the biggest. Then 50, then 0.05.", 55, "The biggest is 5 divided by 0.01")),   # the marks lie on the numbers
    (21, "8.2", (217.6, 230.4, CARS, 77, "Green means go"), (342.5, 359.3, CARS, 77, "We walk across the road")),
    (21, "9.6", (113.1, 135.9, "1 bee, 2 bees, 3 bees", 77, "Bees.")),   # the picture of "bees" is one bee
    (23, "4.4", (61.6, 65.1, MASS, 78, "Because salt water is heavier than fresh water"), (116.1, 119.8, MASS, 78, "Because salt water is heavier than fresh water")),
    (24, "1.2", (122.3, 126.8, "“Loves to swim” is right, too. Here we practise -ing.", 72, "We need swimming"), (138.3, 144.9, "Also right: She loves to swim. But only: She enjoys swimming.", 72, "After enjoy, love and like")),
    (24, "5.5", (35, 38, "A volcano is one kind of mountain.", 77, "Mountain: a very high hill")),
    (26, "6.1", (161.2, 165.8, KIND, 70, "Some adjectives are always followed by the same preposition"), (448.9, 453.4, KIND, 70, "Some adjectives always take the same preposition")),
    (26, "7.4", (164.7, 173.4, "Most take one, but some take two: covered in snow, covered with snow.", 72, "the same preposition every time")),
    (26, "7.5", (151.3, 157.2, "Rhyme: the same end sound (say, day). Rhythm: the beat you can clap.", 70, "rhyming words to give the poem rhythm")),
    (27, "2.4", (121, 133.1, "Ages: baby 0–1 → toddler 1–2 → teenager 13–19 → adult → middle-aged 40–60 → elderly 80+", 43, "Here is a life line"),   # over the drawing: elderly before NOW, inside middle-aged
        (136.9, 142, "Early teens: 13 or 14. Twelve is not a teen.", 72, "Early teens means 12 to 14"), (278.4, 280.9, "Early teens: 13 or 14, not 12.", 77, "12 to 14 is early teens")),
    (27, "3.2", (127.8, 131.5, "Ancient Egypt ended long before NOW.", 27, "e7/3-2.mp4?v=17065507"), (131.7, 135.9, "“Today” is at the red line, not at the dot.", 27, "e7/3-2.mp4?v=17065507")),
    (27, "4.2", (118.8, 131.3, "“Today” is at the red line, not at the dot.", 27, "e7/4-2.mp4?v=16793341")),
    (27, "5.2", (125.6, 130.7, SPOT, 27, "e7/5-2.mp4?v=16469572")),
    (27, "5.6", (131.8, 137.8, SPOT, 27, "e7/5-6.mp4?v=16671530"), (138, 142.2, "21 December comes after the red line.", 27, "e7/5-6.mp4?v=16671530")),
    (27, "7.2", (98.8, 102.8, KIND, 70, "Some adjectives are always followed by the same preposition")),
    (27, "8.1", (123.1, 125.3, "“Now” is the red line.", 27, "e7/8-1.mp4?v=15756216")),
    (28, "1.4", (107.2, 114.2, SPOT, 27, "e8/1-4.mp4?v=14421247")), (28, "3.6", (103.1, 108.5, SPOT, 27, "e8/3-6.mp4?v=14688146")), (28, "7.4", (106.7, 111.5, SPOT, 27, "e8/7-4.mp4?v=15018866")), (28, "8.3", (111.1, 113.1, "“Now” is the red line.", 27, "e8/8-3.mp4?v=14565042")),
    (29, "1.3", (111.8, 114.4, "“Arranged” comes after the red line.", 27, "e9/1-3.mp4?v=14864977"), (114.6, 117.3, "“Now” is the red line.", 27, "e9/1-3.mp4?v=14864977"))):
    for a, b, text, y, part in lines: note(st, sid, a, b, text, y=y, said=part)
NIGHT = scene(196, boxes=[[10, 8, 460, 150, "#1B2740"]], ovals=[[356, 83, 54, 54, "#E3E6EB"], [372, 83, 38, 50, "#5A6272"]], lines=[[158, y, 292, 83 + (y - 83) * 1.6, "#FFE08A", 3] for y in (62, 83, 104)], art=[["@torch", 96, 83, 116]], text=[["torch", 96, 182, 20], ["ball", 356, 182, 20]])   # the side towards the torch is bright
box = lambda x, dx, y, h, *d: [[x, y, x + 150, y], [x + 150, y, x + 150 + dx, y - h], [x + 150 + dx, y - h, x + dx, y - h], [x + dx, y - h, x, y], [x, y, x + 150 + dx, y - h, "#D64545", 4], [x + 150, y, x + dx, y - h, "#3B7DD8", 4]]   # four sides (6 m = 150) and both diagonals
BEDS = scene(226, lines=box(36, 44, 152, 76) + box(284, 0, 152, 88), text=[["6 m", 111, 174, 16], ["3.5 m", 26, 106, 16], ["6 m", 359, 174, 16], ["3.5 m", 459, 110, 16], ["diagonals: 8.3 m, 5.2 m", 128, 206, 16], ["diagonals: 6.9 m, 6.9 m", 359, 206, 16]], tags=[["A", 133, 32], ["B", 359, 32]])
before(3, "6.2", "v62b", look("The room is dark. A ball makes no light of its own. We shine a torch on it, and now we can see one side: the ball reflects the light.", NIGHT))
before(21, "8.2", "8.2-k2", look("Look at the three pictures. Listen, then point.", scene(190, art=[["@trafficlight", 90, 74, 124], ["@shop", 240, 74, 124], ["@sky", 390, 74, 124]], text=[["traffic light", 90, 166, 22], ["shop", 240, 166, 22], ["sky", 390, 166, 22]]), "Find the traffic light.", "Find the shop.", "Find the sky.", done="👉 I found them"))   # the story shows no traffic light before the green man
before(17, "11.4", "11.4-k2", look("How to change $40 with the graph: start at 40 dollars, go up to the line, then across to the euros. You read €36.", {"kind": "linegraph", "x": {"min": 0, "max": 60, "step": 10, "label": "Dollars ($)"}, "y": {"min": 0, "max": 54, "step": 2, "label": "Euros (€)"},
     "series": [{"pts": [[0, 0], [60, 54]], "dots": False}, {"pts": [[40, 0], [40, 36], [0, 36]], "dash": True, "dots": False}]}))
card(17, "5.3", 56.48, ask("The four sides of a flower bed are right: 6 m and 3.5 m. The gardener measures the diagonals: 7.2 m and 6.7 m. Is the bed a rectangle?", "No: the two diagonals are not equal.", ("Yes: all four sides are right.", "A leaning shape can have the same four sides. Look at shape A."), ("You can only tell with a protractor.", "The diagonals are enough. Compare the two numbers."),
     why="In a rectangle the two diagonals are equal. 7.2 m and 6.7 m are different, so this bed leans a little.", fig=BEDS), see=look("The coloured lines are the diagonals: they join opposite corners. Both shapes have the same sides. In shape A one diagonal is longer than the other. In shape B, the rectangle, they are equal.", BEDS))   # the film speaks of the diagonals and draws none


def main():
    files, was, late = {}, {}, []
    def load(st, sid):
        p = os.path.join(ROOT, f"web/content/stage{st}-unit{int(sid.split('.')[0]):02d}.json")
        if p not in files:
            raw = open(p, encoding="utf-8").read(); files[p] = (raw, json.loads(raw))
            for s in files[p][1]["sections"]:
                for c in s.pop("cards", []): was[st, s["id"], c.get("was")] = c   # a question that was moved on an earlier run
                s.pop("fnotes", None)
                for x in s["stops"]: unread(x).pop("look", None)
        return next(s for s in files[p][1]["sections"] if s["id"] == sid)
    code = lambda st, sid: ("m" if st in (16, 17) else "k" if st < 20 else "e") + f"{st % 10}u{int(sid.split('.')[0]):02d}s{sid.split('.')[1]}"
    def pause(lv, at, tag): after = min(x[0] - at for x in lv["captions"] if x[0] > at); assert .2 < after < 1.3, (tag, at, after)   # a sentence starts soon after it
    film = lambda st, clip: {"src": load(st, clip[0])["lv"]["src"], "poster": load(st, clip[0])["lv"]["poster"], "from": clip[1], "to": clip[2]}
    for st, sid, n in FRESH:   # nothing to do when it was renamed on an earlier run
        s = load(st, sid); lv = s["lv"]; x = next((x for x in s["stops"] if re.fullmatch(rf"s\d+u\d+v\d+k{n}", x["id"])), None); k = f"{sid}-k{n}"; assert x or any(y["id"] == k for y in s["stops"]), (st, k)
        if x:
            for d in ("times", "rev"): lv[d] = {k if a == x["id"] else a: b for a, b in lv[d].items()}
            x["id"] = k; x["q"]["id"] = f"{code(st, sid)}k{int(n):02d}"
    for st, sid, k in SPARE:
        s = load(st, sid); lv = s["lv"]; x = next((x for x in s["stops"] if x["id"] == k), None)
        s.setdefault("cards", []).append({"t": lv["times"].pop(k), "was": k, "qs": [x["q"]]} if x else was[st, sid, k]); s["stops"] = [y for y in s["stops"] if y["id"] != k]
    for st, sid, n, at, q, clip, see in STOPS:
        s = load(st, sid); lv = s["lv"]; k = f"{sid}-k{n}"; pause(lv, at, (st, sid)); lv["times"][k] = at
        x = {"id": k, "t": n, "review": [0, 0], "note": "Pause question", "q": {"id": f"{code(st, sid)}k{n:02d}" + ("v2" if st > 20 else ""), "diff": "M", "obj": s["objs"][0], "skill": "Reasoning", **q}}   # v2: the plain codes went to the films' own lessons
        if clip: x["clip"] = film(st, clip)
        if see: x["look"] = see
        s["stops"] = sorted([y for y in s["stops"] if y["id"] != k] + [x], key=lambda y: lv["times"][y["id"]])
    for st, k, ps in READS:   # the text as the lesson has it now
        s = load(st, k.split("-")[0]); x = next(x for x in s["stops"] if x["id"] == k); x["look"] = {"t": "\n".join(s["rd"]["paras"][int(p)] for p in ps.split("+")), "do": "I have read it ▶", "first": True}
        wrong(x, "The text gives another answer. Look again.")   # "Look again" is also the name of the button
    for st, sid, k, see in LOOKS: next(x for x in load(st, sid)["stops"] if x["id"] == k)["look"] = see
    for st, sid, a, b, text, line, y, said in NOTES:
        s = load(st, sid)
        at = [c[0] for c in s["lv"]["captions"] if said and said in c[1]]   # the sentence starts in the line's seconds or shortly before
        if said and said not in s["lv"]["src"] and not any(a - 17 < t < b for t in at): assert not at, (st, sid, a, text, "left out, but the film says the sentence at", at); continue
        assert not line or s["rd"]["paras"][0].startswith(line), sid; s.setdefault("fnotes", []).append({"from": a, "to": round(b, 2), "t": text, "y": y}); s["fnotes"].sort(key=lambda n: n["from"])   # y: under the lines of the film, above its subtitle
    for (st, sid), names in NAMES.items():
        lv = load(st, sid)["lv"]; lv["chapters"] = [[a, names.get(b, b)] for a, b in lv["chapters"]]; assert set(names.values()) <= {b for _, b in lv["chapters"]}, (st, sid)
    for st, sid, at, qs, clip, say, see in CARDS:
        s = load(st, sid); lv = s.get("lv"); c = {}
        if at is not None: pause(lv, at, (st, sid)); c["t"] = at
        if clip: c["clip"] = film(st, clip)
        if say: c["say"] = say
        if see: c["look"] = see
        n = sum(len(x["qs"]) for x in s.get("cards", []) if "was" not in x)
        c["qs"] = [{"id": f"{code(st, sid)}c{n + k + 1:02d}", **q} for k, q in enumerate(qs)]
        s.setdefault("cards", []).append(c)
    for st, u in [(int(m[1]), int(m[2])) for f in sorted(os.listdir(os.path.join(ROOT, "web/content"))) if (m := re.fullmatch(r"stage([789]|1[3-9])-unit(\d+)\.json", f))]:   # Science 7-9, Mathematics 3-9
        load(st, f"{u}.1")
        for x in [x for s in files[os.path.join(ROOT, f"web/content/stage{st}-unit{u:02d}.json")][1]["sections"] for x in s["stops"] if x["q"]["type"] == "short" and not x["q"].get("says")]: freer(x["q"], st > 9)
    tidy = lambda x: re.sub(r"(?<=\de-)0(?=\d[,}\]])", "", x)   # 1e-05 and 1e-5 are the same number
    for p, (raw, d) in files.items():
        sep, how = next((x, h) for h in (str, tidy) for x in ((",", ":"), (", ", ": ")) if raw.rstrip("\n") == h(json.dumps(json.loads(raw), ensure_ascii=False, separators=x)))   # each file keeps the way it is written, its small numbers too
        out = how(json.dumps(d, ensure_ascii=False, separators=sep)) + ("\n" if raw.endswith("\n") else "")
        if out != raw: late.append(os.path.basename(p)); "--check" in sys.argv or open(p, "w", encoding="utf-8").write(out)
    print(len(CARDS), "cards,", sum(len(c[3]) for c in CARDS), "steps,", len(STOPS), "pause questions,", len(SPARE), "that may be skipped,", len(READS), "after a paragraph of the reading,", sum(len(x.get("fnotes", [])) for _, d in files.values() for x in d["sections"]), "lines on a picture,", len(files), "unit files")
    if late and "--check" in sys.argv: sys.exit("not up to date, run film_cards.py again: " + " ".join(late))


if __name__ == "__main__": main()
