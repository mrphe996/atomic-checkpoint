# -*- coding: utf-8 -*-
"""Turn most typed-answer Maths questions (num / short) into multiple choice for young learners.
Usage: python3 tools/to_mcq.py 13 14      (course keys; edits web/content/stage{key}-unit*.json in place)
About 1 in 4 typed questions stays typed (picked by id, so re-runs change nothing).
Unit Tests are untouched: their keys are sealed server-side."""
import json, glob, re, sys, hashlib, random
from fractions import Fraction

KEEP = 4   # keep 1 in KEEP typed
STRIP = re.compile(r"\s*(Write it (like|as) [^?!]*?|Separate them with commas|Use the 24-hour clock, like [\d:]+|Use commas)\.\s*$", re.I)


def keep(q): return int(hashlib.md5(q["id"].encode()).hexdigest(), 16) % KEEP == 0


def fmt(x, dp): return f"{x:.{dp}f}" if dp else str(int(round(x)))


def pick(q, a, pool):
    out = []
    for t in pool:
        if t != a and t not in out: out.append(t)
    return random.Random(q.get("id", "")).sample(out, min(3, len(out)))   # seeded: same options every build, no fixed pattern


def frac(x): f = Fraction(x).limit_denominator(12); return f"{f.numerator}/{f.denominator}" if f.denominator > 1 else str(f.numerator)


def num_opts(q):
    a = q["answer"]; tol = q.get("tol") or 0
    if isinstance(a, float) and "fraction" in q.get("prompt", "").lower():
        f = Fraction(a).limit_denominator(12); n, d = f.numerator, f.denominator
        pool = [(n + 1, d), (n - 1, d), (d - n, d), (n, 2 * d), (d, n)]   # unsimplified pairs, written as-is
        pool = [f"{x}/{y}" if y > 1 else str(x) for x, y in pool if x > 0 and y > 0 and Fraction(x, y) != f and y <= 12]
        if "simplest" in q["prompt"].lower() and d <= 6: pool.insert(0, f"{2 * n}/{2 * d}")   # unsimplified: the classic slip
        return frac(a), pick(q, frac(a), pool)
    dp = len(repr(a).split(".")[1]) if isinstance(a, float) and not a.is_integer() else 0
    if dp: steps = [10 ** -dp, -10 ** -dp, 1, -1]; extra = [a * 10, a / 10]
    elif re.search(r"nearest (\d+)", q.get("prompt", "")): N = int(re.search(r"nearest (\d+)", q["prompt"]).group(1)); steps = [N, -N, 2 * N, -2 * N]; extra = []
    else: steps = [1, -1, 2, -2, 10, -10] + ([100, -100] if a >= 100 else []); extra = [a * 10] + ([a // 10] if a % 10 == 0 and a else [])
    rev = [int(str(int(a))[::-1])] if not dp and a >= 10 and str(int(a))[::-1][0] != "0" else []
    s = tol * 2 + 1 if tol and not dp else 1
    pool = []
    for c in [a + st * s for st in steps] + rev + extra:
        t = fmt(c, dp)
        if (a >= 0 and c < 0) or abs(c - a) <= tol: continue
        pool.append(t)
    return fmt(a, dp), pick(q, fmt(a, dp), pool)


def matches(t, accept):
    for p in accept:
        m = re.fullmatch(r"/(.*)/([a-z]*)", p)
        if m:
            if re.search(m.group(1), t, re.I if "i" in m.group(2) else 0): return True
        elif t.strip().lower() == p.strip().lower(): return True
    return False


def short_opts(q):
    acc = q.get("accept") or []
    if not acc or acc[0].startswith("/"): return None, []
    a = acc[0]; toks = list(re.finditer(r"\d+", a))
    if not toks: return a, []
    cand = []
    items = [x.strip() for x in a.split(",")]
    order = len(items) >= 3 and re.search(r"order|smallest|largest|greatest|biggest", q["prompt"], re.I)
    if order:
        for i in range(len(items) - 1):   # ordering: swap neighbours
            s = items[:]; s[i], s[i + 1] = s[i + 1], s[i]; cand.append(", ".join(s))
        cand.append(", ".join(items[::-1]))
    pt = re.fullmatch(r"\((\d+), (\d+)\)", a)
    if pt and pt.group(1) != pt.group(2): cand.append(f"({pt.group(2)}, {pt.group(1)})")   # x and y swapped
    for m in ([] if order else toks):
        v = int(m.group()); w = len(m.group()); clock = a[max(0, m.start() - 1):m.start()] == ":"
        for d in ([5, -5, 15, 10] if clock else [1, -1, 2, 10]):
            n = v + d
            if n < 0 or (clock and n > 59): continue
            s = str(n).zfill(w) if m.group().startswith("0") or clock else str(n)
            cand.append(a[:m.start()] + s + a[m.end():])
    fr = re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", a)
    if fr: cand.insert(0, f"{fr.group(2)}/{fr.group(1)}"); cand.insert(0, f"{2 * int(fr.group(1))}/{2 * int(fr.group(2))}")
    out = []
    for c in cand:
        if c == a or c in out or matches(c, acc): continue
        if fr and "simplest" not in q["prompt"].lower():
            f2 = re.fullmatch(r"(\d+)/(\d+)", c)
            if f2 and int(f2.group(2)) and Fraction(int(f2.group(1)), int(f2.group(2))) == Fraction(int(fr.group(1)), int(fr.group(2))): continue
        out.append(c)
    return a, pick(q, a, out)


def convert(q):
    if q.get("type") not in ("num", "short") or keep(q): return q
    if q["type"] == "num":
        if not isinstance(q.get("answer"), (int, float)) or q.get("unit", "×") != "×": return q
        a, ds = num_opts(q)
    else:
        a, ds = short_opts(q)
    if len(ds) < 3: return q   # no good wrong answers: leave it typed
    p = STRIP.sub("", q["prompt"]) or q["prompt"]
    out = {k: q[k] for k in ("id", "fig", "ctx", "data", "pic") if k in q}
    out.update(type="mcq", prompt=p, **{k: q[k] for k in ("diff", "obj", "skill", "hint", "reason") if k in q})
    out["options"] = [{"t": a, "ok": True, "fb": ""}] + [{"t": d, "ok": False, "fb": ""} for d in ds]
    return out


def run(key):
    tot = [0, 0]
    for f in sorted(glob.glob(f"web/content/stage{key}-unit*.json")):
        d = json.load(open(f, encoding="utf-8"))
        def cv(q):
            r = convert(q); tot[0] += q.get("type") in ("num", "short"); tot[1] += r is not q; return r
        for s in d["sections"]:
            for k in ("req", "prac", "more", "adv"): s[k] = [cv(q) for q in s.get(k, [])]
            for x in s.get("stops", []):
                if "q" in x: x["q"] = cv(x["q"])
            for l in s.get("lesson", []):
                if "qq" in l: l["qq"] = cv(l["qq"])
        json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False)
    print(key, "typed", tot[0], "→ mcq", tot[1])


if __name__ == "__main__":
    # self-check
    q = {"id": "x1", "type": "short", "prompt": "1/2 of 6 out of 8? Give your answer as a fraction in its simplest form.", "accept": ["3/4", "/^\\s*3\\s*\\/\\s*4\\s*$/"]}
    a, ds = short_opts(q); assert a == "3/4" and "6/8" in ds and "3/4" not in ds, ds
    a, ds = num_opts({"answer": 59, "tol": 0}); assert a == "59" and "59" not in ds and len(ds) == 3, ds
    a, ds = num_opts({"id": "x3", "answer": 0.625, "tol": 0, "prompt": "7/8 - 2/8? Give your answer as a fraction in its simplest form."}); assert a == "5/8" and len(ds) == 3 and "5/8" not in ds, ds
    a, ds = num_opts({"answer": 2.5, "tol": 0}); assert a == "2.5" and len(ds) == 3 and "2.5" not in ds, ds
    a, ds = short_opts({"prompt": "When?", "accept": ["7:05"]}); assert all(re.fullmatch(r"\d+:\d\d", x) for x in ds), ds
    for k in sys.argv[1:]: run(k)
