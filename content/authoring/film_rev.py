#!/usr/bin/env python3
"""Where "Watch this part again" starts and ends when the part just before a question is not the one that answers it (REWATCH-ZERO-01).
Without a mark the page takes everything since the question before (StudyCore.filmPart). Here a pair [from, to] is written into lv.rev for three kinds of question:
  - "Which word means …?" of English 6-9: the chapter where the film gives the meaning of that word ("Admire: to think very well of someone.")
  - a question about the reading: the chapter where the reading is told (English 2, 4 and 5: the last question of a film; TEXT names the ones of English 6-9)
  - PART: Maths films without chapters where more than 100 s lie between two questions, and two English films; the seconds were read off the words of the film
A mark that is a single number was chosen earlier and is never changed.   python3 content/authoring/film_rev.py [--list]"""
import json, os, re, sys
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../web/content/")
PART = {(17, "14.1", "k4"): (177.9, 201.6), (17, "14.2", "k4"): (163.7, 181.9), (17, "14.3", "k4"): (202.4, 226.1), (17, "14.4", "k3"): (169.0, 186.7), (17, "14.5", "k4"): (214.6, 234.1), (17, "14.6", "k4"): (167.2, 191.5),
        (17, "15.1", "k4"): (177.5, 195.9), (17, "15.2", "k4"): (166.2, 187.5), (17, "15.3", "k3"): (158.0, 175.7), (17, "15.4", "k4"): (141.0, 155.8), (17, "15.5", "k4"): (207.2, 225.6),
        (17, "16.1", "k4"): (136.3, 155.9), (17, "16.2", "k4"): (124.4, 133.4), (17, "16.3", "k4"): (130.5, 145.7), (17, "16.4", "k4"): (174.5, 197.1), (17, "16.6", "k4"): (175.5, 196.4),
        (18, "1.1", "k3"): (217.7, 237.4), (18, "1.2", "k3"): (158.4, 176.1), (18, "2.1", "k3"): (106.1, 126.9), (18, "2.2", "k3"): (165.7, 181.0), (18, "5.3", "k3"): (182.8, 198.2), (18, "13.2", "k3"): (92.5, 113.7), (18, "16.1", "k4"): (115.0, 125.1),
        (19, "1.1", "k3"): (181.2, 199.2), (19, "13.1", "k4"): (176.2, 195.1), (19, "15.4", "k4"): (161.6, 169.8),
        (22, "5.4", "k2"): (9.5, 14.5), (24, "4.4", "k2"): (87.2, 93.7)}
CARDS = {(22, "4.5"), (22, "6.2"), (22, "7.4")}   # their last question comes from film_cards.py, with a look of its own: the film does not answer it
TEXT = {26: "1.3-k6 2.6-k7 5.5-k5 5.5-k6 6.5-k7 6.6-k3 6.6-k7 7.5-k6 8.5-k7", 27: "1.9-k4 2.7-k4 2.9-k7 3.7-k5 5.9-k7 8.9-k7 9.2-k7",
        28: "1.7-k2 2.3-k7 2.7-k7 4.3-k3 4.7-k6 4.7-k7 5.9-k6 7.5-k7 8.9-k6 9.2-k7 9.5-k6 9.5-k7", 29: "4.5-k5 4.5-k7 4.7-k7 4.9-k4 4.9-k7 5.7-k7 8.2-k3 8.5-k3"}
OPEN = re.compile(r"(pause question|today.s lesson|why do we learn)", re.I)
STEM = lambda t: {re.sub(r"(ing|ed|es|s)$", "", w) for w in re.findall(r"[a-z']{2,}|\d+", t.lower().replace("’", "'")) if w not in {"the", "an", "and", "of", "to", "in", "on", "at", "is", "are", "was", "it", "for", "with"}}


def part(g, s, x):
    V, q = s["lv"], x["q"]; t = V["times"][x["id"]]; ch = V.get("chapters") or []; k = x["id"].split("-")[-1]
    if (g, s["id"], k) in PART: a, b = PART[g, s["id"], k]; return a - .3, b   # a breath before the first word
    right = " ".join(o["t"] for o in q.get("options") or [] if o.get("ok")); last = x is s["stops"][-1]
    end = lambda c: next((n[0] for n in ch if n[0] > c[0]), t); said = lambda c: " ".join(l[1] for l in V["captions"] if c[0] <= l[0] < end(c)); body = [c for c in ch if not OPEN.match(c[1])]
    if g > 25 and re.match(r"which (word|phrase) means", q["prompt"], re.I):
        d = next((l[0] for l in V["captions"] if l[0] < t and re.match(re.escape(right) + r"\b[^:]{0,14}:", l[1], re.I)), None)
        c = d and [c for c in ch if c[0] <= d][-1]; return c and (c[0], end(c))
    aloud = [c for c in ch if c[1].startswith("Read along")]
    if g in (22, 24, 25) and aloud and last and (g, s["id"]) not in CARDS: c = max(body[:1] + aloud, key=lambda c: (len(STEM(right) & STEM(said(c))) * 3 + len(STEM(q["prompt"]) & STEM(said(c)))))
    elif x["id"] in TEXT.get(g, "").split(): c = body[0]
    else: return None
    return c[0], end(c)


if __name__ == "__main__":
    n = 0
    for f in sorted(os.listdir(W), key=lambda f: [int(z) for z in re.findall(r"\d+", f)] or [0]):
        m = re.match(r"stage(\d+)-unit\d+\.json$", f)
        if not m or int(m[1]) < 17: continue
        p = os.path.join(W, f); old = open(p, encoding="utf8").read(); d = json.loads(old)
        for s in d["sections"]:
            for x in s["stops"] if s.get("lv") else []:
                V = s["lv"]; own = (V.get("rev") or {}).get(x["id"]); [V["rev"].pop(k) for k in [k for k, r in (V.get("rev") or {}).items() if isinstance(r, list) and k not in V["times"]]]   # its question has become a card
                if isinstance(own, (int, float)): continue
                r = part(int(m[1]), s, x)
                if r and r[0] < r[1] < V["times"][x["id"]] + .01:
                    V.setdefault("rev", {})[x["id"]] = [round(z, 2) for z in r]; n += 1
                    if "--list" in sys.argv and not (int(m[1]) > 25 and x["id"] not in TEXT.get(int(m[1]), "").split()): print(f[5:-5], s["id"], x["id"], "|", x["q"]["prompt"][:80], "|", " ".join(o["t"] for o in x["q"].get("options") or [] if o.get("ok"))[:50], "|", r, "|", " ".join(l[1] for l in V["captions"] if r[0] <= l[0] < r[1])[:260])
        if d == json.loads(old) or "--list" in sys.argv: continue
        tidy = lambda z: re.sub(r"(?<=\de-)0(?=\d[,}\]])", "", z); sep = next(z for z in ((",", ":"), (", ", ": ")) if tidy(old.rstrip("\n")) == tidy(json.dumps(json.loads(old), ensure_ascii=False, separators=z)))   # each file keeps the way it is written
        open(p, "w", encoding="utf8").write(tidy(json.dumps(d, ensure_ascii=False, separators=sep)) + ("\n" if old.endswith("\n") else ""))
    print(n, "parts")
