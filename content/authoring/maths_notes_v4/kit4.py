# -*- coding: utf-8 -*-
"""Maths lesson notes v4 (27/11/2026): each lesson is a complete self-study lesson, the way a teacher would teach it.
Order: Start here (a situation to try) → Remember (the prior knowledge it needs, with a quick try) → Key ideas (from examples
to the general rule, terms and symbols, why the method works) → Method → Worked examples (what we know / need / plan,
every step with its reason, a check) → Your turn (live questions, hints, worked solution) → Spot the mistake → Key points.
Then Read the PDF (course book pages) and Practice. British English, no Vietnamese text (content checker).
Helpers return the lesson blocks the site knows; v3 helpers (Q, M, X, T) are reused."""
from maths_notes_v3.kit import Q, M, X, T  # noqa: F401


def H(t, *p, table=None, fig=None):
    """Start here: a situation, picture or question to try straight away"""
    b = {"k": "hook", "t": t, "p": list(p)}
    if table: b["table"] = {"head": table[0], "rows": table[1:]}
    if fig: b["fig"] = fig
    return b


def R(t, *p, qq=None, table=None):
    """Remember: the prior knowledge the lesson uses, optionally with a quick live question"""
    b = {"k": "recall", "t": t, "p": list(p)}
    if table: b["table"] = {"head": table[0], "rows": table[1:]}
    if qq: b["qq"] = qq
    return b


def I(t, *p, table=None, fig=None, then=()):
    """Key idea (same as v3 Q); then = paragraphs shown after the table or diagram"""
    b = Q(t, *p, table=table, fig=fig)
    if then: b["p2"] = list(then)
    return b


def W(t, q, steps, a, given=None, find=None, plan=None, check=None, p=(), table=None, fig=None):
    """Worked example. steps = [(working, reason)] or [(working, reason, fig)]"""
    b = {"k": "example", "t": t, "p": list(p), "q": q, "steps": [list(s) if isinstance(s, (list, tuple)) else [s, ""] for s in steps], "a": a}
    for k, v in (("given", given), ("find", find), ("plan", plan), ("check", check)):
        if v: b[k] = v
    if table: b["table"] = {"head": table[0], "rows": table[1:]}
    if fig: b["fig"] = fig
    return b


def Y(t, qq, *p):
    """Your turn: a live question with a hint, error feedback and a worked solution"""
    return {"k": "try", "t": t, "p": list(p), "qq": qq}


def ER(t, q, lines, bad, why, fix, *p, id=None, hint=None):
    """Spot the mistake: a wrong solution; bad = index of the first wrong line; why; fix = corrected steps [(working, reason)]"""
    b = {"k": "error", "t": t, "p": list(p), "q": q, "lines": list(lines), "bad": bad, "why": why, "fix": [list(s) for s in fix], "id": id}
    if hint: b["hint"] = hint
    return b


def K(t, *points):
    """Key points (summary)"""
    return {"k": "summary", "t": t, "p": list(points)}


# ---- question helpers (the site's question engine; every question has a hint and a worked solution) ----
def num(id, prompt, answer, hint, reason, errs=(), diff="M", obj="O1", skill="Application", **kw):
    q = {"id": id, "type": "num", "prompt": prompt, "diff": diff, "obj": obj, "skill": skill, "answer": answer, "unit": "×", "units": ["×"], "tol": 0,
         "errs": [{"v": v, "fb": f} for v, f in errs], "bare": True, "hint": hint, "reason": reason}
    q.update(kw); return q


def mcq(id, prompt, options, hint, reason, diff="M", obj="O1", skill="Reasoning", fixed=False, **kw):
    """options = [(text, ok, feedback)]"""
    q = {"id": id, "type": "mcq", "prompt": prompt, "diff": diff, "obj": obj, "skill": skill, "hint": hint, "reason": reason,
         "options": [{"t": t, "ok": ok, "fb": f} for t, ok, f in options]}
    if fixed: q["fixed"] = True
    q.update(kw); return q


def table(id, prompt, head, rows, hint, reason, diff="M", obj="O1", skill="Data", **kw):
    """rows: cells; a number in a list [n] is an answer cell"""
    rr = [[{"ans": c[0]} if isinstance(c, list) else c for c in r] for r in rows]
    q = {"id": id, "type": "table", "prompt": prompt, "diff": diff, "obj": obj, "skill": skill, "head": head, "rows": rr, "hint": hint, "reason": reason}
    q.update(kw); return q


def short(id, prompt, accept, hint, reason, diff="M", obj="O1", skill="Knowledge", **kw):
    q = {"id": id, "type": "short", "prompt": prompt, "diff": diff, "obj": obj, "skill": skill, "accept": list(accept), "hint": hint, "reason": reason}
    q.update(kw); return q


def explain(id, prompt, rubric, need, model, hint, diff="H", obj="O1", skill="Reasoning", **kw):
    """rubric = [(point, [regex keywords])]"""
    q = {"id": id, "type": "explain", "prompt": prompt, "diff": diff, "obj": obj, "skill": skill, "rubric": [{"pt": p, "kw": k} for p, k in rubric],
         "need": need, "model": model, "hint": hint, "reason": model}
    q.update(kw); return q


def L(*blocks, stops=None, at=None, pdf=None, practice=None, book=None):
    """one v4 lesson. stops = new check questions [(after_block_index, question)] (replace the old ones);
    at = placement of the old check questions (if stops is None); pdf = [{book, p0, p1, label, note, look}];
    practice = {"req": [...], "prac": [...], "adv": [...], "more": [...]} replaces those lists (keeps any list not given)"""
    return {"blocks": list(blocks), "stops": stops, "at": list(at) if at else None, "pdf": pdf, "practice": practice, "book": book, "v": 4}


def grid(id, prompt, cols, rows, hint, reason, diff="M", obj="O1", skill="Data", **kw):
    """sort each row into one column. rows = [(label, column)]"""
    q = {"id": id, "type": "grid", "prompt": prompt, "diff": diff, "obj": obj, "skill": skill, "cols": list(cols),
         "rows": [{"l": l, "a": [c]} for l, c in rows], "mode": "classify", "hint": hint, "reason": reason}
    q.update(kw); return q


def expr(id, prompt, answer, hint, reason, vars="xy", lhs="y", errs_fb=None, diff="M", obj="O1", skill="Application", **kw):
    """an expression or formula to type; any equivalent form is accepted (the site compares values)"""
    q = {"id": id, "type": "expr", "prompt": prompt, "diff": diff, "obj": obj, "skill": skill, "expr": answer, "vars": vars, "show": answer, "hint": hint, "reason": reason}
    if lhs: q["lhs"] = lhs
    q.update(kw); return q


def tiles(*patterns, rows=None, gap=1):
    """a 'cells' diagram of growing patterns drawn side by side. patterns = lists of (col, row) cells, each from 0"""
    cells, x = [], 0
    R = rows or (max(r for p in patterns for _, r in p) + 1)
    for p in patterns:
        w = max(c for c, _ in p) + 1
        cells += [[x + c, r] for c, r in p]; x += w + gap
    return {"kind": "cells", "cells": cells, "cols": x - gap, "rows": R}


def machine(*ops, inp="input", out="output", back=False):
    """a function machine diagram: input → op → op → output (back=True draws it right to left, for the inverse)"""
    labels = [inp] + list(ops) + [out]
    n = len(labels); xs = [50 + i * (380 / (n - 1)) for i in range(n)]
    nodes = [{"x": round(x), "y": 40, "t": t, **({"c": "#FFF6D6"} if 0 < i < n - 1 else {})} for i, (x, t) in enumerate(zip(xs, labels))]
    edges = [[i + 1, i] if back else [i, i + 1] for i in range(n - 1)]
    return {"kind": "flow", "nodes": nodes, "edges": edges, "w": 84, "vb": "0 0 480 80"}


# ---- Camday book pages (the 'Read the PDF' step): Camday's own textbook-style pages for a lesson ----
def Ex(q, *parts, tip=None, fig=None, think=False, ans=None):
    """one exercise question. parts = (text, answer) pairs, or plain strings for a one-part question (answer in ans)"""
    pp = [{"t": p[0], "a": p[1]} if isinstance(p, (list, tuple)) else {"t": p, "a": ""} for p in parts]
    e = {"q": q, "parts": pp}
    if ans: e["a"] = ans
    if tip: e["tip"] = tip
    if fig: e["fig"] = fig
    if think: e["think"] = True
    return e


def BK(keys, intro, examples, exercise, check, look=(), note=None):
    """keys = [(word, meaning)]; intro = paragraphs (may contain {"table": …} or {"fig": …} dicts);
    examples = worked examples [(title, question, [(answer line, explanation)])]; exercise = [Ex(...)];
    check = 'I can …' lines; look = what to notice when reading (shown in the lesson); note = one line for the lesson"""
    return {"keys": [list(k) for k in keys], "intro": list(intro), "examples": [{"t": t, "q": q, "rows": [list(r) for r in rows]} for t, q, rows in examples],
            "exercise": list(exercise), "check": list(check), "look": list(look), "note": note}


def steps(id, prompt, answer, methods, model, hint, reason, unit="°", traps=(), why=None, lines=3, diff="H", obj="O1", skill="Problem solving", **kw):
    """Show your working: the learner writes one step per line, then the answer (and a reason, if why is given).
    methods = the values a correct line of working reaches, one list per accepted method (any order);
    traps = [(wrong answer, feedback, optional fig shown instead)] – e.g. the interior angle found instead of the exterior one;
    why = (prompt, [reasons], index of the right one); model = the worked solution lines."""
    q = {"id": id, "type": "steps", "prompt": prompt, "diff": diff, "obj": obj, "skill": skill, "answer": answer, "unit": unit, "tol": kw.pop("tol", 0),
         "methods": [list(m) for m in methods], "model": list(model), "lines": lines, "hint": hint, "reason": reason, "pts": kw.pop("pts", 3)}
    if traps: q["traps"] = [dict({"v": t[0], "fb": t[1]}, **({"fig": t[2]} if len(t) > 2 else {})) for t in traps]
    if why: q["why"] = {"prompt": why[0], "options": list(why[1]), "ok": why[2]}
    q.update(kw); return q


def add_figs(notes, tab):
    """Give questions a figure (and, if a pair is given, a prompt that sends the learner to it): tab = {id: fig | (fig, prompt) | question}.
    A full question dict replaces the question with that id (used to turn a one-box question into a show-your-working one)."""
    left = set(tab)
    def fix(lst):
        for i, q in enumerate(lst):
            t = tab.get(q["id"])
            if t is None: continue
            left.discard(q["id"])
            if isinstance(t, dict) and "type" in t: lst[i] = t
            elif isinstance(t, tuple): q["fig"], q["prompt"] = t
            else: q["fig"] = t
    for les in notes.values():
        for lst in (les.get("practice") or {}).values(): fix(lst)
        for st in les.get("stops") or []: fix([st[1]])
    assert not left, f"no such questions: {sorted(left)}"


# ---- accurate angle figures (the drawing matches the numbers, so learners can check by eye) ----
def tri_pts(A, B, base=8):
    """triangle A(0,0), B(base,0), C above with the interior angles A and B (degrees)"""
    from math import radians, sin, cos
    C = 180 - A - B; b = base * sin(radians(B)) / sin(radians(C))
    return [[0, 0], [base, 0], [round(b * cos(radians(A)), 3), round(b * sin(radians(A)), 3)]]


def quad_pts(a, b, c, d):
    """convex quadrilateral V0..V3 with interior angles a, b, c, d (sum 360), walked anticlockwise from V0 = (0, 0)"""
    from math import radians, sin, cos
    assert abs(a + b + c + d - 360) < 1e-6, (a, b, c, d)
    h = [0, 180 - b, 360 - b - c, 540 - b - c - d]; u = [(cos(radians(t)), sin(radians(t))) for t in h]
    for k in (1, 0.8, 1.2, 0.6, 1.5, 0.5, 2):   # side V1V2 = k; solve the last two sides so the shape closes
        rx, ry = -(u[0][0] + k * u[1][0]), -(u[0][1] + k * u[1][1]); det = u[2][0] * u[3][1] - u[2][1] * u[3][0]
        if abs(det) < 1e-9: continue
        l2 = (rx * u[3][1] - ry * u[3][0]) / det; l3 = (u[2][0] * ry - u[2][1] * rx) / det
        if l2 > 0.2 and l3 > 0.2:
            L = [1, k, l2]; P = [[0, 0]]
            for i in range(3): P.append([round(P[-1][0] + L[i] * u[i][0], 3), round(P[-1][1] + L[i] * u[i][1], 3)])
            return P
    raise ValueError((a, b, c, d))


def auto_figs(notes, rule, only=None):
    """Give every question without a figure the picture rule(q) returns: fig | (fig, prompt) | None. Returns how many got one."""
    n = 0
    for (u, sid), les in notes.items():
        if only and sid not in only: continue
        for lst in (les.get("practice") or {}).values():
            for q in lst:
                if q.get("fig"): continue
                r = rule(q)
                if r is None: continue
                if isinstance(r, tuple): q["fig"], q["prompt"] = r
                else: q["fig"] = r
                n += 1
    return n


# ---- number pictures ----
def num_of(t):
    """'−8' → -8 (the site prints a real minus sign)"""
    return int(str(t).replace("−", "-").replace("(", "").replace(")", "").strip())


def hop_line(start, by, label, n=1, pad=2):
    """a number line with n jumps of size by from start (the landing point is left for the learner)"""
    lo, hi = min(start, start + by * n, 0) - pad, max(start, start + by * n, 0) + pad
    span = hi - lo; step = 1 if span <= 24 else 5 if span <= 120 else 10 if span <= 240 else 50
    if step > 1: lo, hi = (lo // step) * step, -(-hi // step) * step
    return {"kind": "numline", "min": lo, "max": hi, "step": step, "hops": [dict({"from": start, "by": by, "label": label}, **({"n": n} if n > 1 else {}))]}


def primes_of(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0: out.append(p); n //= p
        p += 1
    return out


def pf_venn(a, b):
    """prime factors of a and b in a Venn diagram: shared factors in the middle (HCF = their product; LCM = product of everything)"""
    A, B, both = primes_of(a), primes_of(b), []
    for p in list(A):
        if p in B: both.append(p); A.remove(p); B.remove(p)
    return {"kind": "venn", "sets": [f"Prime factors of {a}", f"Prime factors of {b}"], "a": [str(x) for x in A], "ab": [str(x) for x in both], "b": [str(x) for x in B]}


# ---- place value and rounding pictures ----
_PV = {4: "TTh", 3: "Th", 2: "H", 1: "T", 0: "O", -1: "t", -2: "h", -3: "th", -4: "tth", -5: "hth", -6: "mth"}


def pv_fig(x, result, move_text, dir="left"):
    """place-value chart: the start number's digits, an empty row for the answer, and the move (digits do not reappear)"""
    from decimal import Decimal
    def digs(v):
        t = format(Decimal(str(v)).normalize(), "f"); ip, _, fp = t.partition(".")
        return {len(ip) - 1 - i: d for i, d in enumerate(ip) if not (d == "0" and i == 0 and len(ip) == 1 and fp)} | {-1 - i: d for i, d in enumerate(fp)}
    a, b = digs(x), digs(result)
    hi, lo = min(4, max([0] + list(a) + list(b))), max(-6, min([0] + list(a) + list(b)))
    cols = [_PV[k] for k in range(hi, -1, -1)] + ["."] + [_PV[k] for k in range(-1, lo - 1, -1)]
    keys = list(range(hi, -1, -1)) + [None] + list(range(-1, lo - 1, -1))
    row = ["." if k is None else a.get(k, "") for k in keys]
    return {"kind": "pvchart", "cols": cols, "rows": [row, ["." if k is None else "" for k in keys]], "labels": [str(x), "answer"], "move": {"text": move_text, "dir": dir}}


def round_line(x, step):
    """number line from the multiple of step below x to the one above, with the halfway point and x marked"""
    from decimal import Decimal
    X, S = Decimal(str(x)), Decimal(str(step)); lo = (X // S) * S; hi = lo + S; mid = lo + S / 2
    k = Decimal(10) ** max(0, -min(X.as_tuple().exponent, S.as_tuple().exponent, mid.as_tuple().exponent)); sc = lambda v: int(v * k)
    f = lambda v: format(v.normalize(), "f")
    t = [[sc(lo), f(lo)], [sc(mid), f(mid)], [sc(hi), f(hi)]]
    if X not in (lo, mid, hi): t.append([sc(X), f(X)])
    if X != mid and abs(X - mid) < S * Decimal('0.12'): t[1][1] = ''   # keep the halfway tick, drop its label when it would overlap x
    return {"kind": "numline", "min": sc(lo), "max": sc(hi), "bare": True, "ticks": t, "marks": [sc(X)]}


# ---- fraction pictures ----
def frac_rows(n, d, label=None, total=None):
    """fraction strips: whole bars cut into d parts, n parts shaded (more than one bar for improper fractions)"""
    rows, left = [], n
    for k in range(max(1, -(-n // d))):
        segs = [dict({"t": "", "w": 1 / d}, **({"c": 0} if i < left else {"fill": "#fff"})) for i in range(d)]   # every whole has length 1, so strips compare
        rows.append(dict({"segs": segs}, **({"label": label} if label and k == 0 else {})))
        left -= d
    if total: rows[-1]["total"] = total
    return rows


def frac_of(a, b, N):
    """a/b of N: N in b equal parts, a of them shaded; the ? is the number asked for, so several parts together have one ? below them (BAR-ASK-01)"""
    whole = {"segs": [dict({"t": "?" if i < a == 1 else "", "w": 1}, **({"c": 0} if i < a else {"fill": "#fff"})) for i in range(b)], "total": str(N)}
    return {"kind": "bars", "rows": [whole] + ([{"label": f"{a}/{b} of {N}", "segs": [{"t": "", "w": 1, "c": 0}] * a, "total": "?"}] if a > 1 else [])}


def reg_pts(n, r=3, rot=90):
    """regular n-gon corners (first corner at the top)"""
    from math import cos, sin, radians
    return [[round(r * cos(radians(rot + 360 * i / n)), 3), round(r * sin(radians(rot + 360 * i / n)), 3)] for i in range(n)]


def tri_sides(ab, bc, ca):
    """triangle A(0,0), B(ab,0), C with BC = bc and CA = ca"""
    x = (ab * ab + ca * ca - bc * bc) / (2 * ab); y = max(0.0, ca * ca - x * x) ** 0.5
    return [[0, 0], [ab, 0], [round(x, 3), round(y, 3)]]
