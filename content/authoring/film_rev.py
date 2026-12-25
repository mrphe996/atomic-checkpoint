#!/usr/bin/env python3
"""Where "Watch this part again" starts and ends when the part just before a question is not the one that answers it (REWATCH-ZERO-01).
Without a mark the page takes everything since the question before (StudyCore.filmPart). Here a pair [from, to] is written into lv.rev for these kinds of question:
  - "Which word means …?" of English 2-9: the chapter where the film gives the meaning of that word ("Admire: to think very well of someone.")
  - a question about the reading: the chapter where the reading is told (English 2, 4 and 5: the last question of a film; TEXT names the ones of English 6-9)
  - "Tap the picture" of English 1 and 2: the part of that word
  - any other question of English whose part has not one word of the right answer, while the film said it earlier: the chapter of the sentence nearest to the question (found)
  - TOLD: the chapter around a second read off the words of the film; the last question of English 3: the text that opens the film
  - PART: Maths films without chapters where more than 100 s lie between two questions, Science and Maths questions whose part does not say the answer, two English films; the seconds were read off the words of the film
A mark that is a single number was chosen earlier; it goes only where its part does not hold the answer (independent check of 25 Dec 2026: 363 of 543 questions of English 1-5).   python3 content/authoring/film_rev.py [--list]"""
import json, os, re, sys
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../web/content/")
PART = {(17, "14.1", "k4"): (177.9, 201.6), (17, "14.2", "k4"): (163.7, 181.9), (17, "14.3", "k4"): (202.4, 226.1), (17, "14.4", "k3"): (169.0, 186.7), (17, "14.5", "k4"): (214.6, 234.1), (17, "14.6", "k4"): (167.2, 191.5),
        (17, "15.1", "k4"): (177.5, 195.9), (17, "15.2", "k4"): (166.2, 187.5), (17, "15.3", "k3"): (158.0, 175.7), (17, "15.4", "k4"): (141.0, 155.8), (17, "15.5", "k4"): (207.2, 225.6),
        (17, "16.1", "k4"): (136.3, 155.9), (17, "16.2", "k4"): (124.4, 133.4), (17, "16.3", "k4"): (130.5, 145.7), (17, "16.4", "k4"): (174.5, 197.1), (17, "16.6", "k4"): (175.5, 196.4),
        (18, "1.1", "k3"): (217.7, 237.4), (18, "1.2", "k3"): (158.4, 176.1), (18, "2.1", "k3"): (106.1, 126.9), (18, "2.2", "k3"): (165.7, 181.0), (18, "5.3", "k3"): (182.8, 198.2), (18, "13.2", "k3"): (92.5, 113.7), (18, "16.1", "k4"): (115.0, 125.1),
        (19, "1.1", "k3"): (181.2, 199.2), (19, "13.1", "k4"): (176.2, 195.1), (19, "15.4", "k4"): (161.6, 169.8),
        (22, "5.4", "k2"): (9.5, 14.5), (24, "4.4", "k2"): (87.2, 93.7),
        (21, "1.3", "k2"): (223.2, 235.4), (21, "1.5", "k2"): (220.4, 230.4), (21, "9.5", "k2"): (305.1, 323.0), (22, "2.3", "k2"): (252.3, 265.6), (22, "5.6", "k2"): (248.1, 265.8), (22, "8.4", "k2"): (246.3, 258.8), (22, "9.2", "k2"): (261.9, 272.8),
        (21, "2.1", "k2"): (254.0, 264.1), (21, "2.3", "k2"): (235.3, 244.0), (21, "5.5", "k2"): (291.7, 304.0), (21, "8.5", "k2"): (303.1, 317.2), (22, "4.2", "k2"): (236.4, 249.3),
        (22, "9.7", "k2"): (264.5, 276.3),
        (1, "1.3", "k2"): (46.6, 56.7), (11, "6.1", "k2"): (57.2, 73.8), (11, "10.1", "k2"): (57.6, 65.3), (11, "14.2", "k2"): (50.9, 63.6), (12, "2.2", "k2"): (18.8, 33.4), (12, "14.1", "k2"): (57.3, 77.2),
        (15, "2.1", "k4"): (89.5, 104.0), (15, "8.1", "k3"): (36.6, 59.2), (18, "8.1", "k4"): (74.6, 98.0), (18, "16.5", "k4"): (66.3, 77.1), (18, "16.2", "k4"): (59.3, 81.3), (19, "10.1", "k4"): (58.5, 76.3), (5, "5.1", "v51b"): (31.6, 41.9), (5, "5.6", "v56b"): (69.3, 77.8), (5, "6.2", "v62b"): (50.4, 63.3),
        (7, "1.1", "s7u01v1k5"): (117.5, 144.1), (7, "1.4", "s7u01v4k7"): (34.8, 49.6), (7, "6.2", "s7u06v2k5"): (160.6, 188.8), (7, "6.6", "k5"): (144.2, 165.0), (7, "7.2", "k6"): (36.1, 61.9), (7, "8.1", "s7u08v1k6"): (160.2, 169.3), (7, "12.1", "s7u12v1k5"): (85.9, 112.1),
        (7, "12.2", "s7u12v2k4"): (22.6, 49.5), (7, "13.3", "s7u13v3k6"): (83.6, 105.2), (7, "14.4", "s7u14v4k6"): (88.6, 94.6), (8, "1.3", "s8u01v3k7"): (109.5, 125.9), (8, "7.2", "s8u07v2k7"): (129.2, 159.2), (8, "10.5", "s8u10v5k4"): (72.0, 95.8),
        (8, "12.1", "s8u12v1k1"): (27.8, 39.0), (9, "5.4", "s9u05v4k7"): (73.1, 92.5), (9, "7.2", "s9u07v2k6"): (72.9, 84.5), (9, "7.2", "s9u07v2k7"): (79.9, 97.0), (9, "14.3", "s9u14v3k6"): (21.5, 55.1)}
CARDS = {(22, "4.5"), (22, "6.2"), (22, "7.4")}   # their last question comes from film_cards.py, with a look of its own: the film does not answer it
TEXT = {26: "1.3-k6 2.6-k7 5.5-k5 5.5-k6 6.5-k7 6.6-k3 6.6-k7 7.5-k6 8.5-k7", 27: "1.9-k4 2.7-k4 2.9-k7 3.7-k5 4.6-k6 5.9-k7 8.9-k7 9.2-k7",
        28: "1.7-k2 2.3-k7 2.7-k7 4.3-k3 4.7-k6 4.7-k7 5.9-k6 7.5-k7 8.9-k6 9.2-k7 9.5-k6 9.5-k7", 29: "4.5-k5 4.5-k7 4.7-k7 4.9-k4 4.9-k7 5.7-k7 8.2-k3 8.5-k3"}
OPEN = re.compile(r"(pause question|today.s lesson|why do we learn)", re.I)
STEM = lambda t: {re.sub(r"(ing|ed|es|s)$", "", w) for w in re.findall(r"[a-z']{2,}|\d+", t.lower().replace("’", "'")) if w not in {"the", "an", "and", "of", "to", "in", "on", "at", "is", "are", "was", "it", "for", "with"}}

SMALL = set("the a an and of to in on at is are was were it its for with that this these those he she they we you i my your his her our their been be do does did not no yes or as by from than then so because very can will would there here what which who when where why how has have had one two but if about into out up down all some more most".split())
KEY = lambda t: {re.sub(r"(ing|ed|es|s|ly)$", "", w) for w in re.findall(r"[a-z]{3,}|\d+(?:\.\d+)?", t.lower().replace("’", "'").replace("'", "")) if w not in SMALL}


def now(V, k):
    """the part the page shows today: StudyCore.filmPart"""
    t, own = V["times"][k], (V.get("rev") or {}).get(k)
    if own is not None: return tuple(own) if isinstance(own, list) else (own, t)
    before = max([0] + [y for y in V["times"].values() if y < t - 12]); return next((c[0] for c in V.get("chapters") or [] if before < c[0] < t - 12 and not OPEN.match(c[1])), before), t


def found(V, x):
    """the chapter that says the answer, when today's part has not one word of it"""
    q, t = x["q"], V["times"][x["id"]]; right = " ".join(o["t"] for o in q.get("options") or [] if o.get("ok")); ask = KEY(q["prompt"]); need = KEY(right) - ask; a, b = now(V, x["id"]); cap = [c for c in V["captions"] if c[0] < t]
    if not need or re.match(r"\d", right) or any(need & KEY(c[1]) for c in cap if a - .35 <= c[0] <= b): return None
    best = max(((round(2 * len(ask & two) / max(1, len(ask)) + (need <= KEY(c[1])), 2), i) for i, c in enumerate(cap) if c[0] < a - .35 and not re.match(r"lesson \d|in this lesson|hello|welcome", c[1], re.I)
                 for two in [KEY(c[1] + " " + (cap[i + 1][1] if i + 1 < len(cap) else ""))] if need <= two and need & KEY(c[1])), default=None)   # the sentence nearest to the question; of equal ones the later
    if not best or best[0] < 1.3 and not re.match(r"which (sentence|phrase|question|word|one)", q["prompt"], re.I): return None
    ch = [c for c in V["chapters"] if c[0] < t]; c = [k for k in ch if k[0] <= cap[best[1]][0] + .35][-1]; return c[0], next((k[0] for k in ch if k[0] > c[0]), t)
# the second at which the film tells the answer: the part is the chapter around it (second look of 25 Dec 2026, read one by one; the rules above had met a word of the answer by chance)
TOLD = {1: "2.2-k2@51.48 3.2-k2@44.91 4.1-k2@50.22 4.3-k2@29.62 4.4-k2@47.72 5.3-k2@69.84 6.1-k2@58.57 6.4-k2@53.63",
        2: "1.2-k2@53.93 1.3-k2@62.81 2.1-k2@60.65 3.1-k2@55.57 3.2-k2@54.94 4.3-k2@59 5.2-k2@55.94 6.1-k2@61.25",
        3: "1.3-v13b@33.91",
        7: "6.6-s7u06v6k6@38.94 7.2-s7u07v2k5@89.77 7.4-k5@38.24 7.4-s7u07v4k6@34.65",
        8: "2.2-k5@122.98",
        9: "8.1-s9u08v1k6@65.76 11.1-k7@75.75",
        12: "8.1-k2@62.02",
        17: "8.2-k4@121.12 11.4-k4@103.68",
        21: "3.2-k2@310.81 3.6-k2@308.34 4.2-k2@313.62 4.6-k2@309.4 5.2-k2@302.5 5.3-k2@307.09 6.6-k2@314.91 7.6-k2@324.69 8.3-k2@314.18 8.4-k2@316.36 9.1-k2@317.91 9.6-k2@324.19",
        22: "3.7-k2@263.15 5.1-k2@255.86 6.5-k2@244.89 9.3-k2@252.1 9.6-k2@260.16",
        26: "2.1-k6@263.73 6.1-k4@165.93 8.4-k6@234.62",
        27: "1.3-k4@139.36 1.7-k6@226.4 7.2-k7@181.85 8.3-k7@202.21 9.4-k7@205.33",
        28: "4.5-k7@243.86 6.2-k7@23.43 6.9-k7@20.09 7.2-k7@24.21 7.7-k7@103.26 7.9-k7@21.1 8.5-k7@21.31 9.4-k3@83.07 9.4-k5@101.22 9.7-k6@21.33 9.9-k7@21.52",
        29: "1.2-k6@22.04 1.2-k7@22.04 1.9-k6@22.69 2.4-k7@239.4 2.9-k6@20.35 2.9-k7@20.35 3.9-k6@21.48 4.9-k6@20.32 6.1-k3@91.44 6.2-k7@22.71 6.5-k7@27.86 6.6-k7@23.86 6.9-k7@24 7.2-k3@58.79 7.5-k7@22.69 8.2-k7@24.48 8.4-k7@23.01 8.9-k7@22.49 9.9-k7@21.09"}


def part(g, s, x):
    V, q = s["lv"], x["q"]; t = V["times"][x["id"]]; ch = V.get("chapters") or []; k = x["id"].split("-")[-1]
    if (g, s["id"], k) in PART: a, b = PART[g, s["id"], k]; return a - .3, b   # a breath before the first word
    right = " ".join(o["t"] for o in q.get("options") or [] if o.get("ok")); last = x is s["stops"][-1]; told = dict(z.split("@") for z in TOLD.get(g, "").split()).get(f"{s['id']}-{k}")
    end = lambda c: next((n[0] for n in ch if n[0] > c[0]), t); said = lambda c: " ".join(l[1] for l in V["captions"] if c[0] <= l[0] < end(c)); body = [c for c in ch if not OPEN.match(c[1])]
    if told: c = [c for c in ch if c[0] <= float(told) + .35][-1]; return c[0], end(c)
    if g == 23 and last and KEY(right) & KEY(said(body[0])): c = body[0]; return c[0], end(c)   # English 3: the second question is about the text that opens the film
    if g > 21 and re.match(r"which (word|phrase) means", q["prompt"], re.I):
        d = next((l[0] for l in V["captions"] if l[0] < t and re.match(re.escape(right) + r"\b[^:]{0,14}:", l[1], re.I)), None)
        c = d and [c for c in ch if c[0] <= d][-1]; return c and (c[0], end(c))
    if q["prompt"].startswith("Tap the picture"): c = next((c for c in ch if c[1].lower() == right.lower()), None); return c and (c[0], end(c))   # English 1 and 2: the little part of that word
    aloud = [c for c in ch if c[1].startswith("Read along")]
    if g in (22, 24, 25) and aloud and last and (g, s["id"]) not in CARDS: c = max(body[:1] + aloud, key=lambda c: (len(STEM(right) & STEM(said(c))) * 3 + len(STEM(q["prompt"]) & STEM(said(c)))))
    elif x["id"] in TEXT.get(g, "").split(): c = body[0]
    else: return found(V, x) if g > 20 and ch and (g, s["id"]) not in CARDS else None
    return c[0], end(c)


if __name__ == "__main__":
    n = 0
    for f in sorted(os.listdir(W), key=lambda f: [int(z) for z in re.findall(r"\d+", f)] or [0]):
        m = re.match(r"stage(\d+)-unit\d+\.json$", f)
        if not m: continue
        p = os.path.join(W, f); old = open(p, encoding="utf8").read(); d = json.loads(old)
        for s in d["sections"]:
            for x in s["stops"] if s.get("lv") else []:
                V = s["lv"]; own = (V.get("rev") or {}).get(x["id"]); [V["rev"].pop(k) for k in [k for k, r in (V.get("rev") or {}).items() if isinstance(r, list) and k not in V["times"]]]   # its question has become a card
                if x.get("look") or x.get("clip"): continue
                r = part(int(m[1]), s, x)
                if r and isinstance(own, (int, float)) and own <= r[0] + .4: continue   # the old mark shows it too
                if r and r[0] < r[1] < V["times"][x["id"]] + .01:
                    V.setdefault("rev", {})[x["id"]] = [round(z, 2) for z in r]; n += 1
                    if "--list" in sys.argv and not (int(m[1]) > 25 and x["id"] not in TEXT.get(int(m[1]), "").split()): print(f[5:-5], s["id"], x["id"], "|", x["q"]["prompt"][:80], "|", " ".join(o["t"] for o in x["q"].get("options") or [] if o.get("ok"))[:50], "|", r, "|", " ".join(l[1] for l in V["captions"] if r[0] <= l[0] < r[1])[:260])
        if d == json.loads(old) or "--list" in sys.argv: continue
        tidy = lambda z: re.sub(r"(?<=\de-)0(?=\d[,}\]])", "", z); sep = next(z for z in ((",", ":"), (", ", ": ")) if tidy(old.rstrip("\n")) == tidy(json.dumps(json.loads(old), ensure_ascii=False, separators=z)))   # each file keeps the way it is written
        open(p, "w", encoding="utf8").write(tidy(json.dumps(d, ensure_ascii=False, separators=sep)) + ("\n" if old.endswith("\n") else ""))
    print(n, "parts")
