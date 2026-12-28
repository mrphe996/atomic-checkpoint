# -*- coding: utf-8 -*-
"""Primary Maths (Stages 3–6) – one shared picture rule (Dec 2026). Every picture shows the question's own numbers as a model
(bar model, place-value chart, number line with the jump, fraction strips, array, area model, clock, grid) and leaves the
answer for the learner: the result box is '?', jumps show where to go but not where they land, rounding lines label the two
round numbers and leave the halfway tick bare. Units call it with auto_figs(NOTES, pic) and use it as test_pic."""
import re as _re
from decimal import Decimal as _D
from maths_notes_v4.kit4 import hop_line, round_line, frac_rows, frac_of, pv_fig, num_of

_U = {"½": (1, 2), "⅓": (1, 3), "⅔": (2, 3), "¼": (1, 4), "¾": (3, 4), "⅕": (1, 5), "⅖": (2, 5), "⅗": (3, 5), "⅘": (4, 5), "⅙": (1, 6), "⅛": (1, 8), "⅜": (3, 8), "⅝": (5, 8), "⅞": (7, 8), "⅒": (1, 10)}
N = r"(\d[\d ,]*(?:\.\d+)?)"
n_ = lambda t: _D(str(t).replace(",", "").replace(" ", ""))
f_ = lambda d: format(d.normalize(), "f") if d != d.to_integral() else str(int(d))
S = lambda t, w=1, c=None: dict({"t": str(t), "w": w}, **({"c": c} if c is not None else {}))
BARS = lambda rows, note=None: dict({"kind": "bars", "rows": rows}, **({"note": note} if note else {}))


def PART(a, b, op):
    """bar model: whole = a + b; for subtraction the whole is a and the parts are b and ?"""
    A, B = float(n_(a)), float(n_(b))
    if op == "+": return BARS([{"label": "", "segs": [S(a, max(A, 1)), S(b, max(B, 1), 1)], "total": "?"}])
    if B >= A or B <= 0: return None
    return BARS([{"label": "", "segs": [S(b, B, 1), S("?", A - B)], "total": a}])


def GROUPS(k, size, total="?"):
    """k equal groups of size (k ≤ 12)"""
    return BARS([{"label": f"{k} groups of {size}", "segs": [S(size, 1)] * k, "total": total}])


def SHARE(total, k):
    rest = str(total).isdigit() and int(total) % k   # 17 ÷ 2 = 8 r 1: the one that is left has its own box (BAR-ASK-01)
    return BARS([{"label": f"{total} shared into {k} equal parts", "segs": [S("?", 1)] * k + ([S("left?", 1, 1)] if rest else []), "total": total}])


def SOME(size, total, n=3):
    """n boxes of size, then … : never as many boxes as there really are, or the … would be one box too many"""
    k = float(n_(total)) / float(n_(size)); return [S(size, 1)] * max(1, min(n, -int(-k // 1) - 1))


def FR(t):
    t = t.strip()
    if t and t[-1] in _U: return (int(t[:-1] or 0),) + _U[t[-1]]
    m = _re.fullmatch(r"(?:(\d+) )?(\d+)/(\d+)", t)
    return (int(m[1] or 0), int(m[2]), int(m[3])) if m else None


def STRIPS(*fs):
    rows = []
    for t in fs:
        f = FR(t)
        if not f or f[2] > 12 or f[0] > 3: return None
        rows += frac_rows(f[0] * f[2] + f[1], f[2], t)
    return BARS(rows)


def RECT(a, b, unit=""):
    return {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3.5], [0, 3.5]], "s": [f"{a}{unit}", f"{b}{unit}", "", ""], "right": [0, 1, 2, 3]}


def VALUES(vals, label="the data"):
    vs = [v.strip() for v in vals if v.strip()]
    return BARS([{"label": label, "segs": [S(v, 1, 2) for v in vs]}]) if 1 < len(vs) <= 14 else None


def _pic0(q):
    p = _re.sub(r" (?:Give your answer|Write it like|Separate them|Type it like).*$", "", q["prompt"].replace("* Advanced. ", "")).strip()
    # ---- rounding ----
    m = _re.match(r"^(?:Round )?" + N + r" to the nearest (10|100|1000|tenth|whole number|whole)\b", p)
    if m:
        step = {"tenth": "0.1", "whole number": "1", "whole": "1"}.get(m[2], m[2])
        x = n_(m[1])
        if x % n_(step) != 0: return round_line(f_(x), step)
    # ---- place value ----
    m = _re.match(r"^(?:How many (hundreds|tens|ones) in|Value of the \d in) (\d{2,5})\?$", p)
    if m: f = pv_fig(m[2], m[2], ""); f["rows"] = f["rows"][:1]; f["labels"] = [m[2]]; f.pop("move"); return f
    m = _re.match(r"^" + N + r" ([×÷]) (10|100|1000)\?$", p) or _re.match(r"^(?:\?|□) ([×÷]) (10|100|1000) = " + N + r"$", p)
    if m and len(m.groups()) == 3 and m[1][0].isdigit():
        x = n_(m[1]); k = len(m[3]) - 1; res = x * 10 ** k if m[2] == "×" else x / 10 ** k
        if res < 100000 and -res.normalize().as_tuple().exponent <= 6:
            return pv_fig(f_(x), f_(res), f"{m[2]} {m[3]}: digits move {k} place{'s' if k > 1 else ''} to the {'left' if m[2] == '×' else 'right'}", "left" if m[2] == "×" else "right")
    # ---- the four operations with whole numbers or decimals ----
    m = _re.match(r"^" + N + r" ([+−]) " + N + r"(?:\?| is…| = \?)$", p)
    if m: return PART(m[1], m[3], "+" if m[2] == "+" else "−")
    m = _re.match(r"^" + N + r" ([+−]) \? = " + N + r"$", p)
    if m:
        a, c = m[1], m[3]
        return BARS([{"label": "", "segs": [S(a, float(n_(a)), 1), S("?", max(1, float(n_(c)) - float(n_(a))))], "total": c}]) if m[2] == "+" else BARS([{"label": "", "segs": [S("?", 3, 1), S(c, 4)], "total": a}])
    m = _re.match(r"^\? ([+−]) " + N + r" = " + N + r"$", p)
    if m:
        return BARS([{"label": "", "segs": [S("?", 3), S(m[2], 3, 1)], "total": m[3]}]) if m[1] == "+" else BARS([{"label": "", "segs": [S(m[2], 3, 1), S(m[3], 3)], "total": "?"}])
    m = _re.match(r"^(\d+) × (\d+)(?:\?| = \?)$", p)
    if m:
        a, b = int(m[1]), int(m[2])
        if b <= 12 and a <= 12: return GROUPS(b, a)
        if a <= 12 and b <= 12: return GROUPS(a, b)
        big, small = (a, b) if a > b else (b, a)
        if small <= 12 and big >= 13:
            parts = [str(int(d) * 10 ** i) for i, d in enumerate(reversed(str(big))) if d != "0"][::-1]
            return {"kind": "areamodel", "side": [str(small)], "top": parts, "cells": [["?"] * len(parts)]}
        if 10 <= a < 100 and 10 <= b < 100:
            ta, tb = [str(a // 10 * 10), str(a % 10)], [str(b // 10 * 10), str(b % 10)]
            ta, tb = [x for x in ta if x != "0"], [x for x in tb if x != "0"]
            return {"kind": "areamodel", "side": ta, "top": tb, "cells": [[""] * len(tb) for _ in ta]}
        if 100 <= big < 10000 and 10 <= small < 100:   # long multiplication: split both numbers by place value
            pv = lambda n: [str(int(d) * 10 ** i) for i, d in enumerate(reversed(str(n))) if d != "0"][::-1]
            return {"kind": "areamodel", "side": pv(small), "top": pv(big), "cells": [[""] * len(pv(big)) for _ in pv(small)]}
    m = _re.match(r"^(\d{3,4}) ÷ (\d{2})\?$", p)
    if m and int(m[2]) * 2 < int(m[1]): return BARS([{"label": f"groups of {m[2]}", "segs": [S(m[2], 1), S(m[2], 1), S("…", 3, 1)], "total": m[1]}], note="how many groups?")
    m = _re.match(r"^\? × (\d+) = (\d+)$", p) or _re.match(r"^(\d+) × \? = (\d+)$", p)
    if m and int(m[2]) // int(m[1]) <= 12: return BARS([{"label": f"groups of {m[1]}", "segs": SOME(m[1], m[2]) + [S("…", 1, 3)], "total": m[2]}], note="how many groups?")
    m = _re.match(r"^(\d+) ÷ (\d+)(?:\?| = \?)$", p)
    if m and int(m[2]) <= 12 and int(m[2]) > 1: return SHARE(m[1], int(m[2]))
    m = _re.match(r"^(\d+(?:\.\d+)?) ([×÷]) (\d+(?:\.\d+)?)\?$", p)
    if m and ("." in m[1] or "." in m[3]):
        if m[2] == "×" and "." not in m[3] and int(m[3]) <= 10: return GROUPS(int(m[3]), m[1])
        if m[2] == "÷" and "." not in m[3] and 1 < int(m[3]) <= 10: return SHARE(m[1], int(m[3]))
    # ---- fractions ----
    m = _re.match(r"^(\d+)/(\d+) of (\d+)(?: [a-z]+)?\?$", p) or _re.match(r"^(\d+)/(\d+) of \$?(\d+)", p)
    if m and int(m[2]) <= 12 and int(m[3]) % int(m[2]) == 0: return frac_of(int(m[1]), int(m[2]), int(m[3]))
    m = _re.match(r"^(\d+) equal parts, (\d+) shaded", p)
    if m and int(m[1]) <= 12: return BARS(frac_rows(int(m[2]), int(m[1])))
    m = _re.match(r"^Bigger: (\S+) or (\S+)\?$", p)
    if m and FR(m[1]) and FR(m[2]): return STRIPS(m[1], m[2])
    m = _re.match(r"^(\d+/\d+|\d*[½⅓⅔¼¾⅕⅖⅗⅘⅙⅛⅜⅝⅞⅒]) ([+−]) (\d+/\d+|\d*[½⅓⅔¼¾⅕⅖⅗⅘⅙⅛⅜⅝⅞⅒])\?$", p)
    if m: return STRIPS(m[1], m[3])
    m = _re.match(r"^(?:Simplify )?(\d+)/(\d+)(?: = (\d+)/\?|\.)?$", p) or _re.match(r"^Same as (\d+)/(\d+)\?$", p) or _re.match(r"^Explain why (\d+)/(\d+) = ", p)
    if m and int(m[2]) <= 12: return BARS(frac_rows(int(m[1]), int(m[2]), f"{m[1]}/{m[2]}"))
    # ---- percentages ----
    m = _re.match(r"^(\d+)% of (\d+)\?$", p)
    if m and 100 % int(m[1]) == 0 and 100 // int(m[1]) <= 10:
        k = 100 // int(m[1]); return BARS([{"label": "100%", "segs": [S(f"{m[1]}%", 1, 1)] + [S("", 1)] * (k - 1), "total": m[2]}])
    m = _re.match(r"^Waffle:? (\d+) squares shaded", p)
    if m: return {"kind": "waffle", "n": int(m[1])}
    # ---- measures ----
    m = _re.match(r"^(?:Area of a |Area )?(?:rectangle )?(\d+(?:\.\d+)?) (cm|m|mm) by (\d+(?:\.\d+)?) (?:cm|m|mm)\??", p) or _re.match(r"^Rectangle (\d+) (cm|m) by (\d+) (?:cm|m)\?$", p)
    if m: return RECT(m[1], m[3], f" {m[2]}")
    m = _re.match(r"^Cuboid (\d+) × (\d+) × (\d+)\.", p)
    if m: return {"kind": "solid", "solid": "cuboid", "labels": {"a": m[1], "b": m[2], "c": m[3]}}
    m = _re.match(r"^Minute hand on (\d+)\. Minutes past\?$", p)
    if m: return {"kind": "clock", "h": 3, "m": int(m[1]) * 5 % 60}
    m = _re.match(r"^(?:\* Advanced\. )?(?:Minutes )?[Ff]rom (\d{1,2}):(\d\d) to (\d{1,2}):(\d\d)", p)
    if m:
        a, b = int(m[1]) * 60 + int(m[2]), int(m[3]) * 60 + int(m[4])
        if b > a and b - a <= 240: return {"kind": "numline", "min": a - a % 15, "max": b + (-b) % 15, "bare": True, "ticks": [[a, f"{m[1]}:{m[2]}"], [b, f"{m[3]}:{m[4]}"]] + [[t, f"{t // 60}:{t % 60:02d}"] for t in range(a - a % 60 + 60, b, 60) if a < t < b], "marks": [a, b]}
    # ---- data and number facts ----
    m = _re.match(r"^(?:Mode|Median|Mean|Range) of ([\d., ]+)\?$", p)
    if m: return VALUES(m[1].split(","))
    m = _re.match(r"^Next: ([−\d., ]+)\?$", p)
    if m: return BARS([{"label": "sequence", "segs": [S(t.strip(), 1, 2) for t in m[1].split(",") if t.strip()] + [S("?", 1, 1)]}])
    m = _re.match(r"^(?:Highest common factor|Lowest common multiple|First common multiple) of (\d+) and (\d+)\?$", p)
    if m: return {"kind": "sciCards", "cards": [{"icon": "", "t": m[1]}, {"icon": "", "t": m[2]}]}
    m = _re.match(r"^From \((\d+), (\d+)\)", p) or _re.match(r"^\((\d+), (\d+)\) → ", p)
    if m: x, y = int(m[1]), int(m[2]); return {"kind": "coord", "x": [0, max(6, x + 3)], "y": [0, max(6, y + 4)], "points": [{"x": x, "y": y, "l": f"({x}, {y})"}]}
    m = _re.match(r"^Angles (\d+)°, (\d+)°, x\. x\?$", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [8, 0], [4, 3]], "ang": [f"{m[1]}°", f"{m[2]}°", "x"]}
    return pic2(p)


def _pv_rows(*xs):
    """two or more whole numbers in one place-value chart (no move, no answer row)"""
    f = pv_fig(xs[0], xs[0], ""); f.pop("move")
    keys = f["cols"]; out = []
    for x in xs:
        g = pv_fig(x, x, ""); row = dict(zip(g["cols"], g["rows"][0]))
        out.append([row.get(c, "") for c in keys])
    if any(len(x) > len(xs[0]) for x in xs): return None
    f["rows"], f["labels"] = out, list(xs); return f


_FR = r"(\d+/\d+|\d*[½⅓⅔¼¾⅕⅖⅗⅘⅙⅛⅜⅝⅞⅒])"


def pic2(p):
    r = words(p)
    if r: return r
    return pic3(p)


def words(p):
    """word problems: groups, sharing, giving away, change, totals"""
    m = _re.search(r"(\d+) (?:groups|rows|boxes|packs|bags|teams|tables) of (\d+)", p)
    if m and int(m[1]) <= 12: return GROUPS(int(m[1]), m[2])
    m = _re.search(r"(\d+) [a-z]+(?: [a-z]+)?, (\d+) [a-z]+ each", p) or _re.search(r"[A-Z][a-z]+ (?:have|has) (\d+) [a-z]+\. (\d+) [a-z]+\?", p)
    if m:
        k, size = (int(m[1]), m[2]) if "each" in m[0] else (int(m[2]), m[1])
        if k <= 12: return GROUPS(k, size)
    m = _re.search(r"[a-z]+ (?:have|has) (\d+) [a-z]+\. (?:[A-Za-z ]+ on )?(\d+) [a-z]+\?", p)
    if m and int(m[2]) <= 12: return GROUPS(int(m[2]), m[1])
    m = _re.search(r"(\d+) [a-z ]*(?:shared|split) (?:between|by|among|into) (\d+)", p)
    if m and int(m[2]) <= 12: return SHARE(m[1], int(m[2]))
    m = _re.search(r"(\d+) [a-z]+ in (?:packs|boxes|bags|groups|rows|teams) of (\d+)", p) or _re.search(r"How many (\d+)s in (\d+)", p)
    if m:
        size, total = (m[2], m[1]) if "packs" in m[0] or "boxes" in m[0] or "bags" in m[0] or "groups" in m[0] or "rows" in m[0] or "teams" in m[0] else (m[1], m[2])
        return BARS([{"label": f"groups of {size}", "segs": SOME(size, total) + [S("…", 1, 3)], "total": total}], note="how many groups?")
    m = _re.search(r"had (\d+) [a-z ]*?and (?:gave away|lost|used|ate|spent|sold) (\d+)", p) or _re.search(r"(?:is|was) (\d+) (?:cm|m|g|kg|ml|l)\.? You (?:cut off|use|pour out) (\d+)", p) or _re.search(r"(\d+) (?:cm|m|g|kg|ml) [a-z]+; (\d+) (?:cm|m|g|kg|ml) used", p)
    if m: return PART(m[1], m[2], "−")
    m = _re.search(r"[Cc]hange from \$(\d+(?:\.\d+)?) (?:for|when you spend) \$(\d+(?:\.\d+)?)", p)
    if m: return BARS([{"label": "", "segs": [S(f"${m[2]}", 3, 1), S("change ?", 2)], "total": f"${m[1]}"}])
    m = _re.search(r"How many (\d+)c coins make \$(\d+)", p)
    if m: return BARS([{"label": f"${m[2]}", "segs": [S(f"{m[1]}c", 1)] * 2 + [S("…", 1, 3)], "total": f"{int(m[2]) * 100}c"}], note="how many coins?")
    m = _re.search(r"(?:sells|has|have|made|saw|scored|collected|read) (\d+) [a-z]+ and (\d+) [a-z]+\. [A-Za-z ]+\?", p)
    if m: return PART(m[1], m[2], "+")
    m = _re.search(r"(\d+) cm tall; another (\d+) cm\. Difference", p) or _re.search(r"How many more is (\d+) than (\d+)", p)
    if m: return BARS([{"label": "", "segs": [S(m[1], 4)]}, {"label": "", "segs": [S(m[2], 3, 1), S("?", 1, 3)]}])
    m = _re.search(r"(\d+) [a-z]+ at \$(\d+(?:\.\d+)?) each", p)
    if m and int(m[1]) <= 12: return GROUPS(int(m[1]), f"${m[2]}")
    m = _re.search(r"[Mm]issing: (\d+) \+ \? = (\d+)|Check: (\d+) \+ \? = (\d+)", p)
    if m:
        a, c = (m[1], m[2]) if m[1] else (m[3], m[4])
        return BARS([{"label": "", "segs": [S(a, 3), S("?", 2, 1)], "total": c}])
    return None


def DNL(a, b, c, top_unit, bot_unit, d="?"):
    """double number line: a (bottom) ↔ b (top); c (bottom) ↔ d"""
    A, C = float(n_(a)), float(n_(c)); mx = max(A, C) * 1.15
    return {"kind": "dnl", "max": mx, "top": [[0, "0"], [A, f"{b}"], [C, d]], "bot": [[0, "0"], [A, f"{a} {bot_unit}".strip()], [C, f"{c} {bot_unit}".strip()]], "names": [top_unit, ""]}


def RATIO(parts, names=None, note=None):
    names = names or ["first", "second", "third"]
    if sum(parts) > 30: return None
    return BARS([{"label": f"{names[i]}", "segs": [S("", 1, i)] * k} for i, k in enumerate(parts)], note=note)


_POLY = {"square": 4, "regular hexagon": 6, "regular octagon": 8, "regular pentagon": 5, "equilateral triangle": 3, "regular 12-sided shape": 12, "regular polygon": 6}


def shapes(p):
    from maths_notes_v4.kit4 import quad_pts, reg_pts, tri_pts
    m = _re.match(r"^Quadrilateral angles (\d+)°, (\d+)°, (\d+)°, x\. x\?$", p)
    if m:
        a, b, c = int(m[1]), int(m[2]), int(m[3])
        try: return {"kind": "shape", "pts": quad_pts(a, b, c, 360 - a - b - c), "ang": [f"{a}°", f"{b}°", f"{c}°", "x"]}
        except Exception: return None
    m = _re.match(r"^Parallelogram angles (\d+)° and x", p)
    if m: a = int(m[1]); return {"kind": "shape", "pts": quad_pts(a, 180 - a, a, 180 - a), "ang": [f"{a}°", "x", "", ""]}
    m = _re.match(r"^A kite has angles x, x, (\d+)°, (\d+)°", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [3, -2.2], [6, 0], [3, 4]], "ang": ["x", f"{m[2]}°", "x", f"{m[1]}°"]}
    m = _re.match(r"^(Rhombus|Square) side (\d+(?:\.\d+)?)(?: cm)?\. Perimeter\?$", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]] if m[1] == "Square" else [[0, 0], [4, 0], [5.5, 3], [1.5, 3]], "s": [f"{m[2]}{' cm' if 'cm' in p else ''}", "", "", ""], **({"right": [0, 1, 2, 3]} if m[1] == "Square" else {})}
    m = _re.match(r"^Rectangle (\d+(?:\.\d+)?) (?:cm )?× (\d+(?:\.\d+)?)(?: cm)?(?:\.|\?)", p)
    if m: return RECT(m[1], m[2], " cm" if "cm" in p else "")
    m = _re.match(r"^([rd]) = (\d+(?:\.\d+)?) ?(cm|m)?\. ([rd])\?$", p)
    if m: return {"kind": "circle", m[1]: f"{m[2]}{' ' + m[3] if m[3] else ''}"}
    m = _re.match(r"^(Square|Rectangle|Kite|Equilateral triangle|Regular hexagon|Regular octagon|Regular pentagon|Isosceles triangle \(not equilateral\)|Rhombus|Parallelogram) order\?$", p) or _re.match(r"^Order of a (regular 12-sided shape)\?$", p)
    if m:
        k = m[1].lower()
        if k in _POLY: return {"kind": "shape", "pts": reg_pts(_POLY[k]), "ang": [""] * _POLY[k]}
        return {"kind": "shape", "pts": {"rectangle": [[0, 0], [6, 0], [6, 3], [0, 3]], "kite": [[0, 0], [3, -2.2], [6, 0], [3, 4]], "rhombus": [[0, 0], [4, 0], [5.5, 3], [1.5, 3]], "parallelogram": [[0, 0], [5, 0], [6.5, 3], [1.5, 3]]}.get(k, tri_pts(70, 70))}
    m = _re.match(r"^Area (\d+(?:\.\d+)?), (base|height) (\d+(?:\.\d+)?)\. (Height|Base)\?$", p)
    if m: b, h = (m[3], "?") if m[2] == "base" else ("?", m[3]); return {"kind": "shape", "pts": [[0, 0], [8, 0], [3, 5]], "s": [b, "", ""], "alt": {"v": 2, "t": h}, "note": f"area {m[1]}"}
    m = _re.search(r"(?:triangle|sail|garden)[^:]*: base (\d+(?:\.\d+)?) ?(m|cm)?, height (\d+(?:\.\d+)?)", p) or _re.search(r"triangles? \(base (\d+)(), height (\d+)\)", p)
    if m: u = f" {m[2]}" if m[2] else ""; return {"kind": "shape", "pts": [[0, 0], [8, 0], [3, 5]], "s": [f"{m[1]}{u}", "", ""], "alt": {"v": 2, "t": f"{m[3]}{u}"}}
    return None


def times(p):
    m = _re.match(r"^(\d+(?:\.\d+)?) h in minutes\?$", p) or _re.match(r"^(\d+(?:\.\d+)?) h\?$", p) or _re.search(r"takes (\d+\.\d+) h\?", p)
    if m: return DNL("1", "60 min", m[1], "minutes", "h")
    m = _re.match(r"^(\d+) min (?:in hours|as a decimal of an hour)\?$", p)
    if m: return {"kind": "dnl", "max": 66, "top": [[0, "0"], [int(m[1]), f"{m[1]} min"], [60, "60 min"]], "bot": [[0, "0"], [int(m[1]), "?"], [60, "1 h"]], "names": ["minutes", "hours"]}
    m = _re.match(r"^(\d+) h (\d+) min as decimal hours\?$", p)
    if m: return {"kind": "dnl", "max": 66, "top": [[0, "0"], [int(m[2]), f"{m[2]} min"], [60, "60 min"]], "bot": [[0, "0"], [int(m[2]), "?"], [60, "1 h"]], "names": ["minutes", "hours"]}
    m = _re.match(r"^(\d+(?:\.\d+)?) min in seconds\?$", p)
    if m: return DNL("1", "60 s", m[1], "seconds", "min")
    return None


def ratios(p):
    m = _re.match(r"^(\d+) : (\d+) = (\d+|\?) : (\d+|\?)$", p)
    if m: return BARS([{"label": f"{m[1]} : {m[2]}", "segs": [S("", 1)] * int(m[1]) + [S("", 1, 1)] * int(m[2])}], note=f"the same ratio: {m[3]} : {m[4]}") if int(m[1]) + int(m[2]) <= 14 else None
    m = _re.match(r"^(\d+) ([a-z]+), (\d+) ([a-z]+)\. [A-Za-z]+ : [a-z]+\?$", p)
    if m: return RATIO([int(m[1]), int(m[3])], [m[2], m[4]])
    m = _re.match(r"^Simplify (\d+) : (\d+)(?: : (\d+))?\.?$", p)
    if m:
        v = [int(x) for x in m.groups() if x]
        if sum(v) <= 30: return RATIO(v)
    m = _re.search(r"([a-z]+) : ([a-z]+) = (\d+) : (\d+)\. (\d+) (?:g |tins of )?([a-z]+)", p) or _re.search(r"([A-Z][a-z]+) : ([a-z]+) = (\d+) : (\d+)\. (\d+) ([a-z]+)", p)
    if m: return RATIO([int(m[3]), int(m[4])], [m[1].lower(), m[2]], note=f"{m[5]} {m[6]}")
    m = _re.match(r"^Ratio (\d+) : (\d+), total (\d+)", p) or _re.match(r"^Share (\d+) in the ratio ([\d : ]+)\.", p)
    if m:
        if p.startswith("Share"): return RATIO([int(x) for x in m[2].split(":")], note=f"total {m[1]}")
        return RATIO([int(m[1]), int(m[2])], note=f"total {m[3]}")
    m = _re.match(r"^(\d+) ([a-z]+) cost \$(\d+(?:\.\d+)?)\. (\d+)(?: [a-z]+)?(?: \(\$\))?\?$", p) or _re.match(r"^(\d+) (kg|m|L) (?:of [a-z]+ )?costs? \$(\d+(?:\.\d+)?)\. (\d+)", p)
    if m: return DNL(m[1], f"${m[3]}", m[4], "cost", m[2])
    m = _re.match(r"^1 cm = (\d+) (k?m)\. (\d+) cm", p) or _re.match(r"^Map: (\d+) cm = (\d+) km", p)
    if m: return DNL("1", f"{m[1]} {m[2]}", m[3], "real", "cm") if p.startswith("1 cm") else None
    m = _re.search(r"[Rr]ecipe for (\d+) uses (\d+) g ([a-z]+)\. For (\d+)", p) or _re.search(r"[Rr]ecipe for (\d+) uses (\d+) g ([a-z]+)\. [A-Za-z]+ for (\d+)", p)
    if m: return DNL(m[1], f"{m[2]} g", m[4], m[3], "people")
    m = _re.search(r"uses (\d+) L per (\d+) km\. Litres for (\d+) km", p)
    if m: return DNL(m[2], f"{m[1]} L", m[3], "fuel", "km")
    m = _re.search(r"earns \$(\d+) for (\d+) hours\. For (\d+) hours", p) or _re.search(r"fills (\d+) L in (\d+) min\. Litres in (\d+) min", p)
    if m: return DNL(m[2], f"${m[1]}" if "earns" in p else f"{m[1]} L", m[3], "pay" if "earns" in p else "water", "h" if "earns" in p else "min")
    m = _re.match(r"^(\d+) (pencils|tickets|cakes need|kg cost) \$?(\d+)(?: eggs)?\. 1 [a-z]+(?: \(\$\))?\?$", p)
    if m: return DNL(m[1], m[3] if "eggs" in p else f"${m[3]}", "1", "amount", "")
    return None


def more(p):
    from maths_notes_v4.kit4 import tri_sides, tri_pts, reg_pts
    m = _re.match(r"^(\d+(?:\.\d+)?) cm, (\d+(?:\.\d+)?) cm, (\d+(?:\.\d+)?) cm\?$", p)
    if m:
        a, b, c = (float(x) for x in m.groups())
        if a + b > c and a + c > b and b + c > a: return {"kind": "shape", "pts": tri_sides(a, b, c), "s": [f"{m[1]} cm", f"{m[2]} cm", f"{m[3]} cm"]}
    m = _re.match(r"^Angles (\d+)°, (\d+)°, (\d+)°\?$", p)
    if m and int(m[1]) + int(m[2]) + int(m[3]) == 180: return {"kind": "shape", "pts": tri_pts(int(m[1]), int(m[2])), "ang": [f"{m[1]}°", f"{m[2]}°", f"{m[3]}°"]}
    m = _re.search(r"(?:equilateral triangle with side|Equilateral side) (\d+)(?: cm)?", p)
    if m: return {"kind": "shape", "pts": tri_pts(60, 60), "s": [f"{m[1]}{' cm' if 'cm' in p else ''}"] * 3}
    m = _re.search(r"Isosceles(?: triangle)?: sides (\d+), (\d+) and (\d+) cm", p)
    if m: return {"kind": "shape", "pts": tri_sides(int(m[3]), int(m[2]), int(m[1])), "s": [f"{m[3]} cm", f"{m[2]} cm", f"{m[1]} cm"]}
    m = _re.search(r"Isosceles: two sides (\d+) cm, perimeter (\d+) cm|Isosceles triangle: base (\d+) cm, perimeter (\d+) cm", p)
    if m: return {"kind": "shape", "pts": tri_pts(65, 65), "s": ["?" if m[1] else f"{m[3]} cm", f"{m[1]} cm" if m[1] else "?", f"{m[1]} cm" if m[1] else "?"], "note": f"perimeter {m[2] or m[4]} cm"}
    m = _re.match(r"^(?:Lines of symmetry of an? |)(square|regular pentagon|regular octagon|regular hexagon|kite|rhombus \(not a square\)|equilateral triangle|rectangle)(?: lines)?\?$", p, _re.I)
    if m:
        k = m[1].lower(); n = {"square": 4, "regular pentagon": 5, "regular octagon": 8, "regular hexagon": 6, "equilateral triangle": 3}.get(k)
        if n: return {"kind": "shape", "pts": reg_pts(n), "ang": [""] * n}
        return {"kind": "shape", "pts": {"kite": [[0, 0], [3, -2.2], [6, 0], [3, 4]], "rhombus (not a square)": [[0, 0], [4, 0], [5.5, 3], [1.5, 3]], "rectangle": [[0, 0], [6, 0], [6, 3], [0, 3]]}[k]}
    m = _re.match(r"^(Faces|Edges|Vertices) of an? (triangular|square|pentagonal|hexagonal) (prism|pyramid)\?$", p)
    if m: return {"kind": "solid3", "shape": m[3], "n": {"triangular": 3, "square": 4, "pentagonal": 5, "hexagonal": 6}[m[2]]}
    if _re.match(r"^(?:On a dice|Opposite \d on a dice|A dice net)", p): return {"kind": "dice", "faces": [1, 2, 3, 4, 5, 6]}
    m = _re.match(r"^Bag: (\d+) (\w+), (\d+) (\w+)\.", p) or _re.search(r"Bag: (\d+) (\w+), (\d+) (\w+) \(replaced", p)
    if m: return {"kind": "bag", "counts": {m[2]: int(m[1]), m[4]: int(m[3])}}
    m = _re.match(r"^Spinner: (\d+) (\w+) and (\d+) (\w+) equal parts", p)
    if m and int(m[1]) + int(m[3]) <= 10: return {"kind": "spinner", "labels": [m[2]] * int(m[1]) + [m[4]] * int(m[3])}
    m = _re.match(r"^Spinner with (\d+) equal parts", p)
    if m and int(m[1]) <= 10: return {"kind": "spinner", "labels": [str(i + 1) for i in range(int(m[1]))]}
    m = _re.search(r"letters of ([A-Z]{2,10})\b", p)
    if m: return BARS([{"label": "letter cards", "segs": [S(c, 1, 2) for c in m[1]]}])
    if _re.search(r"on a (?:fair )?1–6 dice|fair (?:1–6 )?dice, \d+ rolls|with a 1–6 dice", p): return {"kind": "dice", "faces": [1, 2, 3, 4, 5, 6]}
    m = _re.match(r"^Results: (\w+) (\d+), (\w+) (\d+), (\w+) (\d+)\.", p)
    if m: v = [int(m[2]), int(m[4]), int(m[6])]; return {"kind": "barchart", "labels": [m[1], m[3], m[5]], "values": v, "ymax": max(v) + 2, "step": 2 if max(v) <= 20 else 5}
    m = _re.match(r"^Results ([\d, ]+)\. Total\?$", p)
    if m: return VALUES(m[1].split(","))
    m = _re.match(r"^(\d+)°, (\d+)°, \?$", p) or _re.match(r"^(\d+)°, (\d+)°, (\d+)°, \?$", p)
    if m:
        v = [int(x) for x in m.groups()]
        if sum(v) < 180: return {"kind": "anglept", "angles": v + [180 - sum(v)], "labels": [f"{x}°" for x in v] + ["?"]}
    m = _re.match(r"^Minute hand from 12 to (\d+)\. Degrees\?$", p)
    if m: return {"kind": "clock", "h": 12, "m": int(m[1]) * 5 % 60}
    m = _re.search(r"[Cc]lock hands at (\d+) o'clock", p)
    if m: return {"kind": "clock", "h": int(m[1]), "m": 0}
    return None


_SH = {"triangle": 3, "equilateral triangle": 3, "square": 4, "pentagon": 5, "hexagon": 6, "octagon": 8, "regular pentagon": 5, "regular hexagon": 6, "regular octagon": 8, "quadrilateral": 4}
_ODD = {"rectangle": [[0, 0], [6, 0], [6, 3], [0, 3]], "kite": [[0, 0], [3, -2.2], [6, 0], [3, 4]], "parallelogram (not a rectangle)": [[0, 0], [5, 0], [6.5, 3], [1.5, 3]],
        "isosceles triangle": [[0, 0], [6, 0], [3, 5]], "quadrilateral": [[0, 0], [6, 0], [5, 4], [1, 3]]}


def more2(p):
    from maths_notes_v4.kit4 import reg_pts
    m = _re.match(r"^(?:Sides|Vertices|Corners|Lines(?: of symmetry)?|Right angles) (?:of|in|on) an? (regular |stop sign )?([a-z ()]+?)\?$", p)
    if m:
        k = m[2].strip()
        if k in _ODD and not m[1]: return {"kind": "shape", "pts": _ODD[k], **({"right": [0, 1, 2, 3]} if k == "rectangle" else {})}
        n = _SH.get(k) or _SH.get(("regular " + k) if m[1] else k)
        if n: return {"kind": "shape", "pts": reg_pts(n), "ang": [""] * n}
    m = _re.match(r"^Bag of (\d+) (\w+) and (\d+) (\w+)\.", p) or _re.match(r"^Bag of (\d+) (\w+) and (\d+) (\w+)", p)
    if m: return {"kind": "bag", "counts": {m[2]: int(m[1]), m[4]: int(m[3])}}
    m = _re.search(r"spinner has (\d+) equal parts: (\d+) (\w+), (\d+) (\w+)", p)
    if m: return {"kind": "spinner", "labels": [m[3]] * int(m[2]) + [m[5]] * int(m[4])}
    m = _re.match(r"^Spinner (half|¾) (\w+), (?:half|¼) (\w+)", p)
    if m: return {"kind": "spinner", "labels": [m[2], m[3]] if m[1] == "half" else [m[2]] * 3 + [m[3]]}
    m = _re.match(r"^(?:Most popular|Most|Least popular): ([a-z]+) (\d+), ([a-z]+) (\d+)(?:, ([a-z]+) (\d+))?\?$", p) or _re.match(r"^([A-Z][a-z]+) (\d+), ([a-z]+) (\d+)\. Difference\?$", p)
    if m:
        g = [x for x in m.groups() if x]; lab, val = g[0::2], [int(v) for v in g[1::2]]
        return {"kind": "barchart", "labels": [l.lower() for l in lab], "values": val, "ymax": max(val) + 2, "step": 2}
    m = _re.match(r"^(\d+) pupils: (\w+) (\d+), (\w+) (\d+), rest (\w+)\.", p) or _re.match(r"^Total (\d+); three choices are (\d+), (\d+), (\d+)\.", p)
    if m:
        if p.startswith("Total"): return BARS([{"label": "", "segs": [S(m[2], int(m[2])), S(m[3], int(m[3]), 1), S(m[4], int(m[4]), 2), S("?", 5, 3)], "total": m[1]}])
        return BARS([{"label": "", "segs": [S(f"{m[2]} {m[3]}", int(m[3])), S(f"{m[4]} {m[5]}", int(m[5]), 1), S(f"{m[6]} ?", 9, 2)], "total": m[1]}])
    m = _re.search(r"class of (\d+), (\d+) have a (\w+), (\d+) have a (\w+), (\d+) have both", p)
    if m: return {"kind": "venn", "sets": [m[3], m[5]], "ab": [m[6]]}
    m = _re.search(r"Tally totals ([\d, ]+)\.|Totals (\d+) and (\d+)\.", p)
    if m: return VALUES((m[1] or f"{m[2]}, {m[3]}").split(","))
    m = _re.search(r"[Cc]lock hands at (\d{1,2}):(\d\d)", p)
    if m: return {"kind": "clock", "h": int(m[1]) % 12, "m": int(m[2])}
    m = _re.match(r"^(\d+) (?:coin flips|dice rolls)\.|^A fair (?:1–6 )?dice rolled|^Heads (\d+) in (\d+) flips", p)
    if m and "dice" in p: return {"kind": "dice", "faces": [1, 2, 3, 4, 5, 6]}
    return None


_UN = r"(mm|cm|m|km|g|kg|ml|l|L|mL|cents|minutes|hours|seconds|days|weeks)"


def convert(p):
    m = _re.match(r"^(?:Cents|Grams|Minutes|Hours|Days|Seconds|Weeks|" + _UN + r") in (\d+|1|half an?|a) ([a-z$]+|\$\d+)\?$", p, _re.I)
    if m:
        small = (m[1] or p.split(" in ")[0]).lower(); k, big = m[2], m[3]
        if big.startswith("$"): k, big = big[1:], "dollar"
        if k.startswith("half"): return BARS([{"label": f"1 {big.rstrip('s')}", "segs": [S("half", 1, 1), S("half", 1)], "total": f"? {small}"}])
        if k.isdigit() and 1 <= int(k) <= 10: return BARS([{"label": f"{k} {big}", "segs": [S(f"1 {big.rstrip('s')}", 1)] * int(k), "total": f"? {small}"}])
    m = _re.match(r"^(\d+) " + _UN + r" (\d+) " + _UN + r" in " + _UN + r"\?$", p)
    if m: return BARS([{"label": "", "segs": [S(f"{m[1]} {m[2]}", 3), S(f"{m[3]} {m[4]}", 2, 1)], "total": f"? {m[5]}"}])
    m = _re.match(r"^(\d+) " + _UN + r" in " + _UN + r"\?$", p) or _re.match(r"^(\d+) (cents) in (dollars)\?", p)
    if m: return BARS([{"label": f"{m[1]} {m[2]}", "segs": [S(f"1 {m[3].rstrip('s')}", 1)] * 2 + [S("…", 1, 3)], "total": f"{m[1]} {m[2]}"}], note=f"how many {m[3]}?")
    m = _re.match(r"^(\d+) cm = (\d+) m and \? cm$", p)
    if m: return BARS([{"label": "", "segs": [S(f"{m[2]} m", 3), S("? cm", 1, 1)], "total": f"{m[1]} cm"}])
    return None


def more3(p):
    m = _re.match(r"^(?:Value of \d in|How many (?:tenths|hundredths) (?:are )?in) (\d+\.\d+)\?$", p)
    if m and len(m[1].split(".")[1]) <= 3: f = pv_fig(m[1], m[1], ""); f["rows"] = f["rows"][:1]; f["labels"] = [m[1]]; f.pop("move"); return f
    m = _re.match(r"^Round \$?(\d+\.\d)0?(?: to the nearest dollar)?\.$", p) or _re.search(r"is (\d+\.\d) m\. To the nearest metre", p)
    if m and not m[1].endswith(".0"): return round_line(m[1], "1")
    m = _re.match(r"^Estimate (\d+\.\d) [+−] (\d+\.\d)\.$", p)
    if m: return {"kind": "row", "items": [round_line(m[1], "1"), round_line(m[2], "1")]}
    m = _re.match(r"^Estimate (\d+) × (\d+) \(round both", p) or _re.match(r"^Estimate (\d+) × (\d+) \(nearest 10\)", p)
    if m and int(m[1]) % 10 and int(m[2]) % 10: return {"kind": "row", "items": [round_line(m[1], "10"), round_line(m[2], "10")]}
    m = _re.match(r"^Start at (\d+(?:\.\d+)?), (add|subtract) (\d+(?:\.\d+)?)\. First four terms", p)
    if m: return BARS([{"label": f"{'+' if m[2] == 'add' else '−'} {m[3]} each time", "segs": [S(m[1], 1, 2), S("?", 1, 1), S("?", 1, 1), S("?", 1, 1)]}])
    m = _re.match(r"^(\d+)(?:st|nd|rd|th) term of ([\d, ]+) \(count on\)\?$", p)
    if m: return BARS([{"label": "sequence", "segs": [S(t.strip(), 1, 2) for t in m[2].split(",")] + [S("…", 1, 3), S(f"{m[1]}th ?", 1.5, 1)]}])
    m = _re.match(r"^(−?\d+) − (\d+)\?$", p)
    if m and int(m[2]) > num_of(m[1]) and int(m[2]) <= 20: return hop_line(num_of(m[1]), -int(m[2]), f"− {m[2]}")
    m = _re.search(r"(?:Rise from|from floor|Difference between|Halfway between) (−?\d+)(?: °C)? (?:to|and) (?:floor )?(−?\d+)", p)
    if m:
        a, b = num_of(m[1]), num_of(m[2]); lo, hi = min(a, b, 0) - 2, max(a, b, 0) + 2
        return {"kind": "numline", "min": lo, "max": hi, "step": 1 if hi - lo <= 24 else 2, "marks": [a, b]}
    m = _re.search(r"diver at (−\d+) m goes up (\d+) m", p)
    if m: return hop_line(num_of(m[1]), int(m[2]), f"up {m[2]} m")
    m = _re.match(r"^([½¼¾⅓⅔]|\d[½¼¾⅓⅔]) as (?:a decimal|an improper fraction)\?$", p) or _re.match(r"^How many (?:quarters|halves|thirds) in (\d[½¼¾⅓⅔])\?$", p)
    if m: return STRIPS(m[1])
    m = _re.search(r"(\d+) out of (\d+)\. Percentage", p)
    if m and int(m[2]) <= 25: return BARS([{"label": f"{m[2]} marks", "segs": [S("", 1, 1)] * int(m[1]) + [S("", 1, 3)] * (int(m[2]) - int(m[1]))}])
    m = _re.match(r"^100% − (\d+)%\?$", p)
    if m: return BARS([{"label": "", "segs": [S(f"{m[1]}%", int(m[1]) / 10, 1), S("?", (100 - int(m[1])) / 10)], "total": "100%"}])
    m = _re.search(r"(\d+) rows of (\d+) [a-z]+\. [A-Z][a-z]+\?", p) or _re.search(r"cost \$(\d+)\. (\d+) tickets", p)
    if m:
        a, b = m[1], m[2]
        ta = [x for x in (str(int(a) // 10 * 10), str(int(a) % 10)) if x != "0"]; tb = [x for x in (str(int(b) // 10 * 10), str(int(b) % 10)) if x != "0"]
        return {"kind": "areamodel", "side": ta, "top": tb, "cells": [[""] * len(tb) for _ in ta]}
    m = _re.match(r"^(\d+) ÷ (\d+) with a remainder", p) or _re.search(r"(\d+) [a-z]+, (\d+) per (?:table|bench|team|car|box|bag|shelf)", p) or _re.search(r"(\d+) [a-z]+, (?:bags|boxes|teams) of (\d+)", p) or _re.search(r"(?:Bags|Boxes) of (\d+): (\d+) [a-z]+", p)
    if m:
        total, size = (m[2], m[1]) if p.startswith(("Bags", "Boxes")) else (m[1], m[2])
        return BARS([{"label": f"groups of {size}", "segs": [S(size, 1)] * 3 + [S("…", 1, 3), S("left?", 1, 1)], "total": total}])
    m = _re.search(r"[Aa] (\d+(?:\.\d+)?) m and a (\d+(?:\.\d+)?) m [a-z]+ joined", p) or _re.search(r"Two numbers add to (\d+) and one is (\d+\.\d+)", p)
    if m: return PART(m[1], m[2], "+") if "joined" in p else BARS([{"label": "", "segs": [S(m[2], 3), S("?", 2, 1)], "total": m[1]}])
    m = _re.search(r"Jumps (\d+\.\d+) m and (\d+\.\d+) m\. Difference", p)
    if m: return BARS([{"label": "", "segs": [S(f"{m[2]} m", 5)]}, {"label": "", "segs": [S(f"{m[1]} m", 4.5, 1), S("?", 0.5, 3)]}])
    m = _re.search(r"items: (\$[\d.]+), (\$[\d.]+), (\$[\d.]+)\. Total", p)
    if m: return BARS([{"label": "", "segs": [S(m[1], 2), S(m[2], 3, 1), S(m[3], 1.5, 2)], "total": "?"}])
    m = _re.search(r"(\d+) bags of [a-z]+ weigh (\d+(?:\.\d+)?) kg\. One bag", p)
    if m and int(m[1]) <= 12: return SHARE(f"{m[2]} kg", int(m[1]))
    return None


def more4(p):
    from maths_notes_v4.s9_u04 import SIDES
    m = _re.match(r"^(\d*[a-z](?: [+−÷×] [a-z\d.]+)*(?: [+−] \d+(?:\.\d+)?)?|\d+ − [a-z]|\? − \d+) = (−?\d+(?:\.\d+)?)(?:\. [a-z]\?|\?|)$", p)
    if m and _re.search(r"[a-z?]", m[1]): return SIDES(("left side", m[1], None), ("right side", m[2], None))
    m = _re.match(r"^Rule: position ([×+]) (\d+)\. (\d+)(?:st|nd|rd|th) term\?$", p) or _re.match(r"^Rule position ([×+]) (\d+)\. (\d+)(?:st|nd|rd|th) term\?$", p)
    if m: return {"kind": "machine", "inp": m[3], "ops": [f"{m[1]} {m[2]}"], "out": "?"}
    m = _re.match(r"^Terms ([\d, ]+?),? …(?: \(rule [^)]*\))?\.? (\d+)(?:st|nd|rd|th) term\?$", p) or _re.match(r"^Terms ([\d, ]+?)(?: \(rule [^)]*\))?\. (\d+)(?:st|nd|rd|th) term\?$", p)
    if m: return BARS([{"label": "position", "segs": [S(i + 1, 1, 2) for i in range(len(m[1].split(",")))] + [S(m[2], 1, 1)]}, {"label": "term", "segs": [S(t.strip(), 1) for t in m[1].split(",")] + [S("?", 1, 1)]}])
    m = _re.match(r"^Bag (\d+) (\w+), (\d+) (\w+):", p) or _re.search(r"Bag of (\d+) counters", p)
    if m and m.lastindex == 4: return {"kind": "bag", "counts": {m[2]: int(m[1]), m[4]: int(m[3])}}
    if _re.match(r"^Dice(?: rolled \d+ times)?:|^Dice rolled \d+ times", p): return {"kind": "dice", "faces": [1, 2, 3, 4, 5, 6]}
    m = _re.match(r"^Spinner: (\w+) (\d+)%, (\w+) (\d+)%, the rest (\w+)", p)
    if m: return BARS([{"label": "spinner", "segs": [S(f"{m[1]} {m[2]}%", int(m[2]) / 10), S(f"{m[3]} {m[4]}%", int(m[4]) / 10, 1), S(f"{m[5]} ?", 2.5, 2)], "total": "100%"}])
    m = _re.search(r"Chance of (\w+) (\d+)%\. Chance of no", p)
    if m: return BARS([{"label": "", "segs": [S(f"{m[1]} {m[2]}%", int(m[2]) / 10, 1), S("?", 4)], "total": "100%"}])
    m = _re.search(r"(?:\$(\d+) [a-z]+ has (\d+)% off|class of (\d+): (\d+)% [a-z]+|is (\d+)% of (\d+))", p)
    if m:
        g = [x for x in m.groups() if x]; whole, pct = (g[0], g[1]) if "$" in m[0] or "class" in m[0] else (g[1], g[0])
        return BARS([{"label": "", "segs": [S(f"{pct}%", int(pct) / 10, 1), S("", (100 - int(pct)) / 10)], "total": f"{'$' if '$' in m[0] else ''}{whole}"}])
    m = _re.search(r"grid of (\d+) squares has (\d+) shaded|out of (\d+)\. (\d+) correct", p)
    if m:
        n, k = (int(m[1]), int(m[2])) if m[1] else (int(m[3]), int(m[4]))
        if n <= 40: return BARS([{"label": f"{n}", "segs": [S("", 1, 1)] * k + [S("", 1, 3)] * (n - k)}])
    m = _re.search(r"10 × 10 grid has (\d+) squares shaded", p)
    if m: return {"kind": "waffle", "n": int(m[1])}
    m = _re.search(r"(?:Two parcels|parcels) (\d+\.\d+) kg and (\d+\.\d+) kg", p)
    if m: return PART(m[1], m[2], "+")
    m = _re.search(r"A (\d+) m plank; (\d+\.\d+) m and (\d+\.\d+) m are cut off", p)
    if m: return BARS([{"label": "", "segs": [S(f"{m[2]} m", 2.5, 1), S(f"{m[3]} m", 2, 2), S("?", 1.5)], "total": f"{m[1]} m"}])
    m = _re.match(r"^(\w+) numbers have mean (\d+)\. Total\?$", p)
    if m:
        k = {"Three": 3, "Four": 4, "Five": 5, "Six": 6}.get(m[1])
        if k: return BARS([{"label": f"{k} numbers", "segs": [S(m[2], 1)] * k, "total": "?"}], note="each one is the mean")
    m = _re.match(r"^Mean (\d+) for ([\d, x]+)\.", p)
    if m: return BARS([{"label": "values", "segs": [S(t.strip(), 1, 1 if t.strip() == "x" else 2) for t in m[2].split(",")]}], note=f"mean {m[1]}")
    m = _re.match(r"^Temperatures ([−\d, ]+) °C\.", p)
    if m:
        v = [num_of(t) for t in m[1].split(",")]; return {"kind": "numline", "min": min(v) - 2, "max": max(v) + 2, "step": 1, "marks": v}
    m = _re.search(r"spokes (\d+) cm long|radius (\d+(?:\.\d+)?) m\. Will it fit|rope is (\d+) m\. Distance across", p)
    if m: r = next(x for x in m.groups() if x); return {"kind": "circle", "r": f"{r} {'cm' if 'cm' in m[0] else 'm'}"}
    m = _re.search(r"(Three|Four|Two) (?:circles|coins) of (radius|diameter) (\d+) cm in a row", p)
    if m:
        k = {"Two": 2, "Three": 3, "Four": 4}[m[1]]; return {"kind": "row", "items": [{"kind": "circle", m[2][0]: f"{m[3]} cm"}] + [{"kind": "circle"}] * (k - 1)}
    m = _re.search(r"square (?:garden|patio|field) has area (\d+) (m²|cm²)", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["?", "", "", ""], "right": [0, 1, 2, 3], "note": f"area {m[1]} {m[2]}"}
    return None


def more5(p):
    from maths_notes_v4.kit4 import tri_pts
    m = _re.match(r"^(?:Rectangle|Perimeter) (\d+(?:\.\d+)?) ?(cm|m)? by (\d+(?:\.\d+)?) ?(?:cm|m)?(?:\. Perimeter)?\?$", p)
    if m: return RECT(m[1], m[3], f" {m[2]}" if m[2] else "")
    m = _re.match(r"^Square perimeter (\d+) (cm|m)\. Side\?$", p) or _re.match(r"^Area square side (\d+)()\?$", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["?" if "perimeter" in p else m[1], "", "", ""], "right": [0, 1, 2, 3], **({"note": f"perimeter {m[1]} {m[2]}"} if "perimeter" in p else {})}
    m = _re.match(r"^Area (\d+) (cm²|m²), (width|length) (\d+) (?:cm|m)\. (?:Length|Width)\?$", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": ["?", f"{m[4]} {m[2][:-1]}", "", ""], "right": [0, 1, 2, 3], "note": f"area {m[1]} {m[2]}"}
    m = _re.match(r"^Cube edge (\d+)\. Volume\?$", p) or _re.search(r"(?:pool|box|tank) (\d+) (?:m|cm) × (\d+) (?:m|cm) × (\d+) (?:m|cm)", p)
    if m: a = m[1]; b = m[2] if m.lastindex > 1 else a; c = m[3] if m.lastindex > 2 else a; return {"kind": "solid", "solid": "cuboid", "labels": {"a": a, "b": b, "c": c}}
    m = _re.match(r"^Angles (\d+)°, (\d+)°, x\??$", p)
    if m and int(m[1]) + int(m[2]) < 180: return {"kind": "shape", "pts": tri_pts(int(m[1]), int(m[2])), "ang": [f"{m[1]}°", f"{m[2]}°", "x"]}
    m = _re.match(r"^Point: ([\d°, ]+), x\. x\?$", p)
    if m:
        v = [int(t.strip().rstrip("°")) for t in m[1].split(",")]
        if sum(v) < 360: return {"kind": "anglept", "angles": v + [360 - sum(v)], "labels": [f"{x}°" for x in v] + ["x"]}
    m = _re.match(r"^(Three|Four) equal angles (?:around a point|on a straight line)", p)
    if m: k = 3 if m[1] == "Three" else 4; t = 360 if "point" in p else 180; return {"kind": "anglept", "angles": [t / k] * k, "labels": ["?"] * k}
    m = _re.search(r"(\d+) adults? at \$(\d+) and (\d+) children at \$(\d+)", p)
    if m: return BARS([{"label": "adults", "segs": [S(f"${m[2]}", 1)] * int(m[1])}, {"label": "children", "segs": [S(f"${m[4]}", 1, 1)] * int(m[3])}], note="total ?")
    m = _re.search(r"A (\d+)-(?:page|piece) [a-z]+; (\d+) (?:pages|pieces) (?:read|done)", p)
    if m: return PART(m[1], m[2], "−")
    m = _re.search(r"floor is (\d+) tiles long and (\d+) tiles wide", p)
    if m and int(m[1]) <= 12 and int(m[2]) <= 12: return {"kind": "fracgrid", "c": int(m[1]), "r": int(m[2]), "a": 0, "b": 0}
    m = _re.search(r"(?:Morning|At night) (−?\d+) ?°C, (?:afternoon|midday|day) (−?\d+) ?°C", p)
    if m: a, b = num_of(m[1]), num_of(m[2]); return {"kind": "numline", "min": min(a, b, 0) - 2, "max": max(a, b, 0) + 2, "step": 1, "marks": [a, b]}
    m = _re.match(r"^Estimate (\d+\.\d) × (\d+) \(round", p)
    if m: return round_line(m[1], "1")
    m = _re.search(r"(\d+) [a-z]+ cost \$(\d+(?:\.\d+)?)\. One [a-z]+", p)
    if m and int(m[1]) <= 12: return SHARE(f"${m[2]}", int(m[1]))
    m = _re.match(r"^(\d+) ÷ \? = (\d+)$", p)
    if m: return BARS([{"label": f"{m[1]} in equal groups", "segs": [S(m[2], 1)] * 3 + [S("…", 1, 3)], "total": m[1]}], note="how many groups?")
    m = _re.match(r"^\? × (\d+) = (\d+(?:\.\d+)?)$", p) or _re.search(r"A number × (\d+) = (\d+)\.", p)
    if m: return BARS([{"label": f"{m[1]} equal parts", "segs": [S("?", 1)] * min(int(m[1]), 12), "total": m[2]}]) if int(m[1]) <= 12 else {"kind": "machine", "inp": "?", "ops": [f"× {m[1]}"], "out": m[2]}
    m = _re.search(r"A number (?:÷|divided by) (\d+) (?:=|gives) (\d+) r (\d+)", p)
    if m: return {"kind": "machine", "inp": "?", "ops": [f"÷ {m[1]}"], "out": f"{m[2]} r {m[3]}"}
    m = _re.match(r"^(\d+) (?:out of|in every) (\d+)\??", p)
    if m and int(m[2]) <= 20: return BARS([{"label": "", "segs": [S("", 1, 1)] * int(m[1]) + [S("", 1, 3)] * (int(m[2]) - int(m[1]))}])
    m = _re.search(r"Goals in matches: ([\d, ]+)\.|values?: ([\d, ]+)\.|Average of ([\d., ]+) \(", p)
    if m: return VALUES((m[1] or m[2] or m[3]).split(","))
    return None


DATA_HEAD = r"\b(?:tally|frequency|votes|number of|count|total|height|scores?|marks?|pupils|children|people|sales|temperature|rainfall|time|days?|months?|results?|start|end|activity|timetable|price|cost)\b"


def lesson_data(notes):
    """a practice question about the lesson's own chart or table (it names a bar, a label or the topic) gets that chart"""
    import json as _j
    n = 0
    for les in notes.values():
        txt = _j.dumps({k: v for k, v in les.items() if k != "practice"}, ensure_ascii=False)
        figs = []
        def walk(o):
            if isinstance(o, dict):
                t = o.get("table")
                if isinstance(t, dict) and t.get("head") and t.get("rows"): t = [t["head"]] + t["rows"]
                if isinstance(t, list) and t and not _re.search(DATA_HEAD, " ".join(map(str, t[0])), _re.I): t = None   # reference tables (facts, rules) could show an answer: only data tables
                if isinstance(t, list) and 2 <= len(t) <= 9 and all(isinstance(r, list) and len(r) == len(t[0]) for r in t) and len(t[0]) <= 6 and not _re.search(r"[\U0001F300-\U0001FAFF]", _j.dumps(t, ensure_ascii=False)):
                    figs.append({"kind": "ctable", "cols": [str(c) for c in t[0]], "rows": [[str(c) for c in r] for r in t[1:]], "labels": [str(r[0]) for r in t[1:]]})
                ref = o.get("kind") == "ctable" and not _re.search(DATA_HEAD, " ".join(map(str, o.get("cols") or [])), _re.I)   # a fact table (e.g. angle benchmarks) would answer the question
                if o.get("kind") in ("barchart", "linegraph", "pie", "stemleaf", "dotplot", "ctable", "venn", "tiles", "waffle") and len(_j.dumps(o)) > 40 and not ref: figs.append(o)
                for v in o.values(): walk(v)
            elif isinstance(o, (list, tuple)):
                for v in o: walk(v)
        walk({k: v for k, v in les.items() if k != "practice"})
        if not figs: continue
        for lst in (les.get("practice") or {}).values():
            for q in lst:
                if q.get("fig") or len(_re.findall(r"\d+", q["prompt"])) >= 2 or _re.search(r"\babout\b|\bexpect", q["prompt"], _re.I): continue   # the question brings its own data: the lesson's chart would not match it
                words = set(_re.findall(r"[a-z]{3,}", q["prompt"].lower())) - {"how", "many", "the", "and", "more", "than", "what", "which", "most", "least", "total", "difference", "together", "between", "with", "votes", "children", "people", "week"}
                for f in figs:
                    raw = _j.dumps([f.get("labels"), f.get("sets")] if f.get("labels") or f.get("sets") else [f.get("x"), f.get("cols")], ensure_ascii=False).lower()
                    labs = set(_re.findall(r"[a-z]{3,}", raw))
                    hit = words & labs or any(w.startswith(l) for w in words for l in labs)   # "Wednesday" finds the label "Wed"
                    nums = set(_re.findall(r"\"(\d+)\"", raw))
                    num_hit = len(figs) == 1 and nums and _re.search(r"\b(?:size|scored?|got|with) (\d+)\b", q["prompt"]) and _re.search(r"\b(?:size|scored?|got|with) (\d+)\b", q["prompt"])[1] in nums
                    generic = len(figs) == 1 and "Advanced" not in q["prompt"] and _re.search(r"\bvotes\b|\bpopular\b|\bthe (?:bar )?chart\b|\bthe graph\b|\bthe dot plot\b|\bthe pictogram\b", q["prompt"], _re.I) and _re.search(r"\b(?:how many|total|difference|mode|most|least|fewer|more than)\b", q["prompt"], _re.I)
                    if hit or num_hit or generic:
                        q["fig"] = f; n += 1; break
    return n


_SOL = {"square-based pyramid": ("pyramid", 4), "triangular-based pyramid": ("pyramid", 3), "triangular prism": ("prism", 3), "pentagonal prism": ("prism", 5),
        "hexagonal prism": ("prism", 6), "sphere": ("sphere", None), "cylinder": ("cylinder", None), "cone": ("cone", None), "pyramid (square-based)": ("pyramid", 4)}
_HOURS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12}


def more6(p):
    m = _re.search(r"(?:Edges|Vertices|[Ff]aces|Straws|Clay balls|corners)(?: [a-z]+)? (?:on|for|of|in) an? (square-based pyramid|triangular-based pyramid|triangular prism|pentagonal prism|hexagonal prism|sphere|cylinder|cone|cube|cuboid)(?: model)?\?", p) or _re.search(r"Total faces on a cube and a (pyramid \(square-based\))", p)
    if m:
        k = m[1]
        if k in ("cube", "cuboid"): return {"kind": "solid", "solid": "cuboid", "labels": {"a": "", "b": "", "c": ""}}
        sh, n = _SOL[k]; return dict({"kind": "solid3", "shape": sh}, **({"n": n} if n else {}))
    m = _re.match(r"^(Quarter past|Half past|Quarter to|(?:Five|Ten|Twenty|Twenty-five) (?:past|to)) (\d+)\?", p)
    if m:
        h = int(m[2]); w = m[1].lower()
        mm = {"quarter past": 15, "half past": 30, "quarter to": 45, "five past": 5, "ten past": 10, "twenty past": 20, "twenty-five past": 25, "five to": 55, "ten to": 50, "twenty to": 40, "twenty-five to": 35}[w]
        return {"kind": "clock", "h": (h - 1) % 12 if " to" in w else h % 12, "m": mm}
    m = _re.match(r"^Start (\d{1,2}):(\d\d), (\d+) hours?\.", p) or _re.match(r"^Start (\d{1,2}):(\d\d), lasts", p) or _re.search(r"starts at (\d{1,2}):(\d\d) and lasts", p)
    if m: return {"kind": "clock", "h": int(m[1]) % 12, "m": int(m[2])}
    m = _re.match(r"^(?:Hours|Minutes) from (\d{1,2}):(\d\d) to (\d{1,2}):(\d\d)\?$", p) or _re.search(r"trip (\d{1,2}):(\d\d) to (\d{1,2}):(\d\d)", p)
    if m:
        a, b = int(m[1]) * 60 + int(m[2]), int(m[3]) * 60 + int(m[4])
        if b < a: b += 12 * 60
        if b - a <= 300: return {"kind": "numline", "min": a - a % 15, "max": b + (-b) % 15, "bare": True, "ticks": [[a, f"{m[1]}:{m[2]}"], [b, f"{m[3]}:{m[4]}"]], "marks": [a, b]}
    return None


_P = r"\((\d+), (\d+)\)"


def GRIDPTS(pts, lines=None):
    xs = [a for a, b, _ in pts]; ys = [b for a, b, _ in pts]
    return dict({"kind": "coord", "x": [min(xs) - 2 if min(xs) < 0 else 0, max(6, max(xs) + 3)], "y": [min(ys) - 2 if min(ys) < 0 else 0, max(6, max(ys) + 3)], "points": [{"x": a, "y": b, **({"l": l} if l else {})} for a, b, l in pts]}, **({"lines": lines} if lines else {}))


def more7(p):
    from maths_notes_v4.kit4 import quad_pts
    m = _re.match(r"^(\d{1,2}):(\d\d) (a\.m\.|p\.m\.)\? Use the 24-hour", p)
    if m: return {"kind": "clock", "h": int(m[1]) % 12, "m": int(m[2])}
    m = _re.match(r"^Minutes in (\d+)(½)? hours?\?$", p) or _re.match(r"^Minutes in 1 hour (\d+) minutes\?$", p)
    if m and "½" in p: return BARS([{"label": "", "segs": [S("1 h", 2)] * int(m[1]) + [S("½ h", 1, 1)], "total": "? minutes"}])
    m = _re.match(r"^(?:Area|Perimeter) of a square (?:of )?side (\d+)(?: cm)?\?$", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [f"{m[1]}{' cm' if 'cm' in p else ''}", "", "", ""], "right": [0, 1, 2, 3]}
    m = _re.match(r"^Perimeter of a square with area (\d+) (cm²|m²)\?$", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["?", "", "", ""], "right": [0, 1, 2, 3], "note": f"area {m[1]} {m[2]}"}
    m = _re.match(r"^Perimeter (\d+) cm, (length|width) (\d+) cm\. (?:Width|Length)\?$", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": [f"{m[3]} cm", "?", "", ""], "right": [0, 1, 2, 3], "note": f"perimeter {m[1]} cm"}
    m = _re.search(r"A (?:garden|wall|field|room|lawn|playground) (\d+) m by (\d+) m", p) or _re.search(r"A (\d+) m by (\d+) m (?:lawn|garden|field)", p)
    if m: r = RECT(m[1], m[2], " m"); bed = _re.search(r"(\d+) m by (\d+) m (?:flower bed|shed|pond)", p); return dict(r, note=f"a {bed[1]} m by {bed[2]} m bed inside") if bed else r
    m = _re.match(r"^Bigger area: (\d+) × (\d+) or (\d+) × (\d+)\?$", p)
    if m: return {"kind": "row", "items": [RECT(m[1], m[2]), RECT(m[3], m[4])]}
    m = _re.search(r"A (\d+) × (\d+) rectangle with 1 corner square removed", p)
    if m: a, b = int(m[1]), int(m[2]); return {"kind": "shape", "pts": [[0, 0], [a, 0], [a, b - 1], [a - 1, b - 1], [a - 1, b], [0, b]], "s": [str(a), "", "", "", "", str(b)]}
    m = _re.match(r"^" + _P + r" moves", p)
    if m: return GRIDPTS([(int(m[1]), int(m[2]), f"({m[1]}, {m[2]})")])
    m = _re.search(r"corners " + _P + r", " + _P + r", " + _P + r"\. Fourth", p) or _re.search(r"Triangle " + _P + r", " + _P + r", " + _P + r" moves", p)
    if m: return GRIDPTS([(int(m[1]), int(m[2]), ""), (int(m[3]), int(m[4]), ""), (int(m[5]), int(m[6]), "")])
    m = _re.match(r"^Mirror line ([xy]) = (\d+)(?: \((?:vertical|horizontal)\))?\. Reflect " + _P + r"\.$", p)
    if m: return GRIDPTS([(int(m[3]), int(m[4]), f"({m[3]}, {m[4]})")], [{m[1]: int(m[2]), "label": f"{m[1]} = {m[2]}"}])
    return None


_UF = {"½": (1, 2), "⅓": (1, 3), "¼": (1, 4), "⅕": (1, 5), "⅛": (1, 8), "⅜": (3, 8), "¾": (3, 4), "⅔": (2, 3)}


def more8(p):
    m = _re.match(r"^(?:Mode of|Votes|Bar chart|Favourite \w+|Pets|Sports?|Colours?)\s*:\s*((?:[A-Za-z][a-z]* \d+, )+(?:and )?[A-Za-z][a-z]* \d+)[.?]", p)
    if m:
        pr = _re.findall(r"([A-Za-z][a-z]*) (\d+)", m[1]); v = [int(b) for _, b in pr]; st = 1 if max(v) <= 12 else 2 if max(v) <= 24 else 5
        return {"kind": "barchart", "labels": [a for a, _ in pr], "values": v, "ymax": -(-max(v) // st) * st, "step": st}
    m = _re.match(r"^Total votes \(((?:\d+, )+\d+)\)\?$", p)
    if m: v = [int(x) for x in m[1].split(", ")]; return {"kind": "barchart", "labels": list("ABCDEF"[:len(v)]), "values": v, "ymax": max(v) + 1, "step": 1}
    m = _re.match(r"^(\d{1,2}):(\d\d) (a\.m\.|p\.m\.) in 24-hour", p)
    if m: return {"kind": "clock", "h": int(m[1]) % 12, "m": int(m[2])}
    m = _re.match(r"^From (\d{1,2}):(\d\d) (?:a\.m\.|p\.m\.) to (\d{1,2}):(\d\d) (?:a\.m\.|p\.m\.)\?", p)
    if m: return {"kind": "row", "items": [{"kind": "clock", "h": int(m[1]) % 12, "m": int(m[2])}, {"kind": "clock", "h": int(m[3]) % 12, "m": int(m[4])}]}
    m = _re.search(r"(?:leaves|starts at|begins at) (\d\d):(\d\d)", p)
    if m: return {"kind": "clock", "h": int(m[1]) % 12, "m": int(m[2])}
    m = _re.search(r"(?:cube|cube box) with (?:an )?edge (\d+) ?cm", p)
    if m and "net" not in p: return {"kind": "solid", "solid": "cuboid", "labels": {"a": f"{m[1]} cm", "b": f"{m[1]} cm", "c": f"{m[1]} cm"}}
    m = _re.search(r"open box \(no lid\) (\d+) × (\d+) × (\d+)", p)
    if m: return {"kind": "solid", "solid": "cuboid", "labels": {"a": m[1], "b": m[2], "c": m[3]}}
    m = _re.match(r"^Line: (\d+)° and x\. x\?$", p)
    if m: a = int(m[1]); return {"kind": "anglept", "angles": [a, 180 - a], "labels": [f"{a}°", "x"]}
    m = _re.match(r"^Line: x, x and (\d+)°\. x\?$", p)
    if m: a = int(m[1]); h = (180 - a) / 2; return {"kind": "anglept", "angles": [h, h, a], "labels": ["x", "x", f"{a}°"]}
    m = _re.match(r"^Point: (\d+)°, (\d)x, x\. x\?$", p)
    if m: a, k = int(m[1]), int(m[2]); x = (360 - a) / (k + 1); return {"kind": "anglept", "angles": [a, k * x, x], "labels": [f"{a}°", f"{k}x", "x"]}
    m = _re.search(r"(?:Pie(?: chart)? of (\d+) \w+: '?\w+'? is|a pie chart slice is|Pie: a?) ?([½⅓¼⅕⅛⅜¾⅔]|quarter|half|third)", p)
    if m:
        w = {"quarter": "¼", "half": "½", "third": "⅓"}.get(m[2], m[2]); a, b = _UF[w]
        return {"kind": "pie", "labels": [w, ""], "values": [a, b - a]}
    m = _re.match(r"^A waffle has (\d+) squares shaded", p) or _re.match(r"^Waffle: (\d+)% shaded", p)
    if m: return {"kind": "waffle", "n": int(m[1])}
    m = _re.match(r"^(?:Coin|Two coins): chance", p)
    if m: return {"kind": "sciCards", "cards": [{"icon": "coin", "t": "heads"}, {"icon": "coin", "t": "tails"}]}
    m = _re.search(r"(?:one |a |fair )?dice", p, _re.I)
    if m and _re.search(r"chance|probab|roll", p, _re.I) and "spinner" not in p: return {"kind": "dice", "faces": [1, 2, 3, 4, 5, 6]}
    return None


def pic3(p):
    for f in (shapes, times, ratios, more, more2, convert, more3, more4, more5, more6, more7, more8):
        r = f(p)
        if r: return r
    m = _re.match(r"^(?:Is )?(\d+) divisible by (\d+)\?$", p) or _re.match(r"^Remainder of (\d+) ÷ (\d+)\?$", p)
    if m and int(m[2]) <= 12: return BARS([{"label": f"groups of {m[2]}", "segs": [S(m[2], 1)] * 3 + [S("…", 1, 3), S("left?", 1, 1)], "total": m[1]}])
    m = _re.match(r"^(\d+)/(\d+) = \?/(\d+)$", p)
    if m and int(m[2]) <= 12 and int(m[3]) <= 24: return BARS(frac_rows(int(m[1]), int(m[2]), f"{m[1]}/{m[2]}") + [{"label": f"?/{m[3]}", "segs": [dict(S("", 1 / int(m[3])), fill="#fff")] * int(m[3])}])   # the parts to find are not shaded
    m = _re.match(r"^" + N + r" \+ " + N + r" \+ " + N + r"(?: \+ " + N + r")?\?$", p)
    if m:
        parts = [x for x in m.groups() if x]
        return BARS([{"label": "", "segs": [S(x, max(1.0, float(n_(x))), i % 4) for i, x in enumerate(parts)], "total": "?"}])
    m = _re.match(r"^\$(\d+(?:\.\d+)?) ([+−]) \$(\d+(?:\.\d+)?)\?", p)
    if m: return PART(f"${m[1]}".replace("$", ""), m[3], "+" if m[2] == "+" else "−") and BARS([{"label": "", "segs": [S(f"${m[1]}", 2), S(f"${m[3]}", 2, 1)], "total": "?"}] if m[2] == "+" else [{"label": "", "segs": [S(f"${m[3]}", 2, 1), S("?", 2)], "total": f"${m[1]}"}])
    m = _re.match(r"^(\d+) (more|less) than (\d+)\?$", p)
    if m: return PART(m[3], m[1], "+" if m[2] == "more" else "−")
    m = _re.match(r"^(−?\d+) ([+−]) (\d+)\?$", p)
    if m and m[1].startswith("−"):
        a = num_of(m[1]); b = int(m[3]) * (1 if m[2] == "+" else -1)
        if abs(b) <= 20: return hop_line(a, b, f"{m[2]} {m[3]}")
    m = _re.match(r"^(\d+) ([<>=☐]) (\d+)$", p) or _re.match(r"^(?:Bigger|Smaller): (\d+) or (\d+)\?$", p)
    if m:
        a, b = (m[1], m[3]) if m.lastindex == 3 else (m[1], m[2])
        if len(a) == len(b) and len(a) <= 5: return _pv_rows(a, b)
    m = _re.match(r"^(?:Bigger|Smaller): " + _FR + r" or " + _FR + r"\?$", p) or _re.match(r"^" + _FR + r" ☐ " + _FR + r"$", p)
    if m: return STRIPS(m[1], m[2])
    m = _re.match(r"^Venn \(([^/]+) / ([^)]+)\)", p)
    if m: return {"kind": "venn", "sets": [m[1].strip(), m[2].strip()]}
    m = _re.match(r"^(\d+) across, (\d+) up\?$", p)
    if m: return {"kind": "coord", "x": [0, max(6, int(m[1]) + 2)], "y": [0, max(6, int(m[2]) + 2)], "points": [{"x": int(m[1]), "y": int(m[2])}]}
    m = _re.match(r"^Centre \((\d+), (\d+)\): \((\d+), (\d+)\)", p)
    if m: return {"kind": "coord", "x": [0, 8], "y": [0, 8], "points": [{"x": int(m[1]), "y": int(m[2]), "l": "centre"}, {"x": int(m[3]), "y": int(m[4]), "l": "P"}]}
    m = _re.match(r"^Base (\d+(?:\.\d+)?)(?: cm)?, height (\d+(?:\.\d+)?)", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [8, 0], [3, 5]], "s": [m[1], "", ""], "alt": {"v": 2, "t": m[2]}}
    m = _re.match(r"^Simplify (\d+) : (\d+)\.?$", p)
    if m and int(m[1]) + int(m[2]) <= 40: return BARS([{"label": "first", "segs": [S("", 1)] * int(m[1])}, {"label": "second", "segs": [S("", 1, 1)] * int(m[2])}])
    m = _re.match(r"^(\d+)% of \$?(\d+)(?: [a-z]+)?\?$", p)
    if m: return BARS([{"label": m[2], "segs": [S(f"{m[1]}%", max(0.6, int(m[1]) / 20), 1), S("", max(0.6, (100 - int(m[1])) / 20))], "total": "100%"}])
    m = _re.match(r"^(?:Frequencies|Heights|Scores|Marks) ([\d, ]+)\.", p)
    if m: return VALUES(m[1].split(","))
    m = _re.match(r"^Area:? (\d+(?:\.\d+)?) (?:cm |m )?by (\d+(?:\.\d+)?)", p) or _re.match(r"^Rectangle (\d+) by (\d+)\?", p)
    if m: return RECT(m[1], m[2])
    m = _re.match(r"^Area: (\d+) rows of (\d+) squares", p)
    if m and int(m[1]) <= 12 and int(m[2]) <= 12: return {"kind": "fracgrid", "c": int(m[2]), "r": int(m[1]), "a": 0, "b": 0}
    m = _re.match(r"^(−?\d+) ?°C (falls|rises) (\d+) degrees", p)
    if m:
        v = num_of(m[1]); return {"kind": "thermometer", "min": min(v, 0) - 10 - (int(m[3]) if m[2] == "falls" else 0), "max": max(v, 0) + 10 + (int(m[3]) if m[2] == "rises" else 0), "value": v, "major": 5, "minor": 1}
    m = _re.match(r"^Rolling an? (\d+) on a 1–6 dice|^Two dice", p)
    if m: return {"kind": "dice", "faces": [1, 2, 3, 4, 5, 6]}
    m = _re.match(r"^Picking (\w+) from (\d+) (\w+) and (\d+) (\w+)", p) or _re.match(r"^Which is more likely from (\d+) (\w+) and (\d+) (\w+)", p)
    if m:
        g = m.groups()[-4:]; return {"kind": "bag", "counts": {g[1]: int(g[0]), g[3]: int(g[2])}}
    m = _re.match(r"^" + _FR + r" of \$?(\d+)(?: [a-z]+)?\?$", p)
    if m:
        f = FR(m[1])
        if f and not f[0] and f[2] <= 12 and int(m[2]) % f[2] == 0: return frac_of(f[1], f[2], int(m[2]))
    m = _re.match(r"^(\d+) × " + _FR + r"\?$", p) or _re.match(r"^" + _FR + r" × (\d+)\?$", p)
    if m:
        a, t = (m[1], m[2]) if m[1].isdigit() else (m[2], m[1]); f = FR(t)
        if f and not f[0] and f[2] <= 12 and int(a) % f[2] == 0: return frac_of(f[1], f[2], int(a))
        if f and int(a) <= 6: return GROUPS(int(a), t)
    m = _re.match(r"^" + _FR + r" ([+−]) " + _FR + r"(?: ([+−]) " + _FR + r")?\?$", p) or _re.match(r"^(\d+) − " + _FR + r"\?$", p)
    if m:
        fs = [x for x in m.groups() if x and x not in "+−" and FR(x)]
        if fs: return STRIPS(*fs)
    m = _re.match(r"^Estimate (\d+) [×+−] (\d+) \(round (\d+)\)\.?$", p) or _re.match(r"^Estimate (\d+) \+ (\d+) \(nearest (10|100)\)", p)
    if m:
        x = m[3] if m.lastindex == 3 and m[3] not in ("10", "100") else m[1]
        step = "10" if int(x) < 100 else "100"
        if int(x) % int(step): return round_line(x, step)
    m = _re.match(r"^Start (\d{1,2}):(\d\d), (\d+) minutes\.", p) or _re.match(r"^(\d+) minutes after (\d{1,2}):(\d\d)", p)
    if m:
        h, mm = (m[1], m[2]) if p.startswith("Start") else (m[2], m[3])
        return {"kind": "clock", "h": int(h) % 12, "m": int(mm)}
    m = _re.match(r"^Clock hands at (\d+) o'clock", p)
    if m: return {"kind": "clock", "h": int(m[1]), "m": 0}
    m = _re.match(r"^Missing: ([\d?, ]+)$", p)
    if m: return BARS([{"label": "sequence", "segs": [S(t.strip(), 1, 1 if t.strip() == "?" else 2) for t in m[1].split(",")]}])
    m = _re.match(r"^(?:☐|□) ([+−]) (\d+) = (\d+)$", p) or _re.match(r"^(\d+) ([+−]) (?:☐|□) = (\d+)$", p)
    if m:
        g = m.groups()
        if g[0] == "−": return BARS([{"label": "", "segs": [S(g[1], 3, 1), S(g[2], 3, 1)], "total": "☐"}])   # ☐ − 8 = 12: 8 and 12 make ☐
        if g[1] == "−": return BARS([{"label": "", "segs": [S("☐", 3), S(g[2], 3, 1)], "total": g[0]}])       # 50 − ☐ = 21: ☐ and 21 make 50
        return BARS([{"label": "", "segs": [S("☐", 3), S(g[1], 3, 1)] if g[0] == "+" else [S(g[0], 3, 1), S("☐", 3)], "total": g[2]}])
    m = _re.match(r"^(Faces|Edges|Vertices) (?:of|on) an? (cube|cuboid|triangular prism|square-based pyramid|pyramid|cylinder|cone)\?", p)
    if m:
        sh = m[2]
        return {"kind": "solid", "solid": "cuboid", "labels": {"a": "", "b": "", "c": ""}} if sh in ("cube", "cuboid") else {"kind": "solid3", "shape": {"triangular prism": "prism", "square-based pyramid": "pyramid"}.get(sh, sh), **({"n": 3} if "triangular" in sh else {"n": 4} if "pyramid" in sh else {})}
    m = _re.match(r"^(\d+)% as a decimal\?$", p) or _re.match(r"^Waffle (\d+) squares shaded", p)
    if m: return {"kind": "waffle", "n": int(m[1])}
    m = _re.match(r"^(\d+)([²³])\?$", p)
    if m and int(m[1]) <= 12:
        return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [m[1], m[1], "", ""], "right": [0, 1, 2, 3]} if m[2] == "²" else {"kind": "solid", "solid": "cuboid", "labels": {"a": m[1], "b": m[1], "c": m[1]}}
    m = _re.match(r"^(\d+)/(\d+) as a %\?$", p) or _re.match(r"^(\d+) parts?, (\d+) shaded", p)
    if m and int(m[2] if "%" in p else m[1]) <= 12:
        a, b = (int(m[1]), int(m[2])) if "%" in p else (int(m[2]), int(m[1])); return BARS(frac_rows(a, b))
    return None


# ---- Unit Test wording (Dec 2026): tests say "Work out 34 × 6." where practice says "34 × 6?" ----
_TF = r"(\d+/\d+)"
_TEST = [
    (r"^(?:Work out|What is|Calculate|Complete the grid to work out) (.+?)[.?]$", r"\1?"),
    (r"^Find the missing number: (.+)$", r"\1"),
    (r"^Find (\d+/\d+|\d+%) of (\d+(?:\.\d+)?)(?: \w+)?\.$", r"\1 of \2?"),
    (r"^Which is (bigger|smaller|greater), " + _TF + r" or " + _TF + r"\?$", r"Bigger: \2 or \3?"),
    (r"^Which sign goes between \S+ and \S+\?\s+(.+)$", r"\1"),
    (r"^Write (\d{1,2}:\d\d [ap]\.m\.) in 24-hour time\.$", r"\1 in 24-hour"),
    (r"^Change (\d+) (ml|g|cm|m|mm) into (litres|kg|m|km|cm)\.$", r"\1 \2 in \3?"),
]


def _test_pic(p):
    m = _re.match(r"^It is (\d{1,2}):(\d\d)\b", p) or _re.search(r"(?:leaves|starts|begins|sets off)(?: \w+)? at (\d{1,2}):(\d\d)\b(?!.* ends at)", p) or _re.match(r"^What time is \d+ minutes (?:before|after) (\d{1,2}):(\d\d)\?", p)
    if m: return {"kind": "clock", "h": int(m[1]) % 12, "m": int(m[2])}
    m = _re.search(r"starts at (\d{1,2}):(\d\d) and (?:ends|finishes) at (\d{1,2}):(\d\d)", p)
    if m: return {"kind": "row", "items": [{"kind": "clock", "h": int(m[1]) % 12, "m": int(m[2])}, {"kind": "clock", "h": int(m[3]) % 12, "m": int(m[4])}]}
    m = _re.search(r"A (?:rug|carpet|garden|room|field|lawn|wall|tile|mat|patio|playground|table top|poster|pool) (?:is|measures) (\d+(?:\.\d+)?) (cm|m) by (\d+(?:\.\d+)?) (?:cm|m)\. What is its (area|perimeter)", p)
    if m: return RECT(m[1], m[3], " " + m[2])
    m = _re.search(r"A rectangle has a perimeter of (\d+) cm and a (width|length) of (\d+) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": ["?" if m[2] == "width" else f"{m[3]} cm", f"{m[3]} cm" if m[2] == "width" else "?", "", ""], "right": [0, 1, 2, 3], "note": f"perimeter {m[1]} cm"}
    m = _re.search(r"A (?:square|rectangle) has corners at " + _P + r", " + _P + r" and " + _P, p)
    if m: return GRIDPTS([(int(m[1]), int(m[2]), ""), (int(m[3]), int(m[4]), ""), (int(m[5]), int(m[6]), "")])
    m = _re.match(r"^(\d+)/(\d+) of a number is (\d+)\.", p)
    if m and int(m[2]) <= 12:
        a, b = int(m[1]), int(m[2]); return BARS([{"label": "", "segs": [S(m[3] if i == 0 else "", 1, 1 if i < a else 0) for i in range(b)], "total": "?"}]) if a == 1 else BARS([{"label": "", "segs": [S("", 1, 1 if i < a else 0) for i in range(b)], "total": "?", }], ) | {"note": f"{a} parts = {m[3]}"}
    from maths_notes_v4.kit4 import frac_of, frac_rows, reg_pts, tri_sides, hop_line, tri_pts
    m = _re.search(r"(?:has|There are) (\d+) \w+\. (\d+)/(\d+) (?:are|of them) .*How many (?:are|do) NOT", p)
    if m and int(m[3]) <= 12: return frac_of(int(m[2]), int(m[3]), int(m[1]))
    m = _re.search(r"A coin was flipped (\d+) times\. It landed on (heads|tails) (\d+) times", p)
    if m: return BARS([{"label": "", "segs": [S(f"{m[2]} {m[3]}", int(m[3]), 1), S("?", int(m[1]) - int(m[3]))], "total": f"{m[1]} flips"}])
    m = _re.match(r"^A (?:cake|pizza|pie) is cut into (\d+) equal pieces", p)
    if m and 2 <= int(m[1]) <= 12: return {"kind": "pie", "labels": [""] * int(m[1]), "values": [1] * int(m[1])}
    m = _re.match(r"^How many hours are there in (\d+) days\?", p)
    if m and int(m[1]) <= 8: return BARS([{"label": "", "segs": [S("24 h", 1) for _ in range(int(m[1]))], "total": "?"}])
    m = _re.match(r"^A square has a perimeter of (\d+) (cm|m)\. How long", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["?", "", "", ""], "right": [0, 1, 2, 3], "note": f"perimeter {m[1]} {m[2]}"}
    m = _re.match(r"^A shape has (\d+) sides, each (\d+) (cm|m) long", p)
    if m and 3 <= int(m[1]) <= 10: return {"kind": "shape", "pts": reg_pts(int(m[1])), "s": [f"{m[2]} {m[3]}"] * int(m[1])}
    m = _re.match(r"^An isosceles triangle has two sides of (\d+) cm and one side of (\d+) cm", p)
    if m and 2 * int(m[1]) > int(m[2]): a, b = int(m[1]), int(m[2]); return {"kind": "shape", "pts": tri_sides(b, a, a), "s": [f"{b} cm", f"{a} cm", f"{a} cm"]}
    m = _re.match(r"^A triangle has sides (\d+) cm, (\d+) cm and (\d+) cm\. What is its perimeter", p)
    if m:
        a, b, c = sorted(int(x) for x in m.groups())[::-1]
        if a < b + c: return {"kind": "shape", "pts": tri_sides(a, b, c), "s": [f"{a} cm", f"{b} cm", f"{c} cm"]}
    m = _re.search(r"How many (?:faces|edges|vertices) does an? (cuboid|cube|" + "|".join(map(_re.escape, _SOL)) + r") have", p) or _re.search(r"sells \d+ (?:wooden )?(cuboid|cube|" + "|".join(map(_re.escape, _SOL)) + r")s", p)
    if m:
        k = m[1]
        if k in ("cube", "cuboid"): return {"kind": "solid", "solid": "cuboid", "labels": {"a": "", "b": "", "c": ""}}
        sh, n = _SOL[k]; return dict({"kind": "solid3", "shape": sh}, **({"n": n} if n else {}))
    m = _re.match(r"^Find the value of n: n ([+−]) (\d+) = (\d+)$", p)
    if m: a, b = int(m[2]), int(m[3]); return BARS([{"label": "", "segs": [S("n", 3), S(m[2], 2, 1)], "total": m[3]}]) if m[1] == "+" else BARS([{"label": "", "segs": [S(m[3], 3), S(m[2], 2, 1)], "total": "n"}])
    m = _re.match(r"^Work out (\d+) × (\d+) × (\d+)\.$", p)
    if m: return {"kind": "solid", "solid": "cuboid", "labels": {"a": m[1], "b": m[2], "c": m[3]}}
    m = _re.match(r"^Find the missing number: (\d+) × ☐ = (\d+)$", p)
    if m: return {"kind": "areamodel", "side": [m[1]], "top": ["☐"], "cells": [[m[2]]]}
    m = _re.match(r"^(?:How many degrees bigger|How much bigger) is an angle of (\d+)° than an angle of (\d+)°", p)
    if m and int(m[2]) < int(m[1]) <= 180: a, b = int(m[1]), int(m[2]); return {"kind": "anglept", "angles": [b, a - b], "labels": [f"{b}°", "?"]}
    m = _re.match(r"^Work out (\d+) × (\d+) \+ \1 × (\d+)\.$", p)
    if m: return {"kind": "areamodel", "side": [m[1]], "top": [m[2], m[3]], "cells": [["?", "?"]]}
    m = _re.match(r"^(?:Use the distributive law to work out|Explain how to work out) (\d+) × (\d+)\.?$", p)
    if m: return _pic0({"prompt": f"{m[1]} × {m[2]}?", "id": "t", "type": "num"})
    m = _re.search(r"(\d+)/(\d+) (?:of a bar )?and \w+ eats (\d+)/(\d+)", p) or _re.match(r"^(?:Work out|Which is equal to) (\d+)/(\d+) \+ (\d+)/(\d+)[.?]", p)
    if m and int(m[2]) <= 12 and int(m[4]) <= 12 and int(m[1]) <= int(m[2]) and int(m[3]) <= int(m[4]):
        return {"kind": "bars", "rows": frac_rows(int(m[1]), int(m[2])) + frac_rows(int(m[3]), int(m[4]))}
    m = _re.match(r"^(?:What is the value of the digit (\d) in (\d+)|In (\d+), what is the value of the digit (\d))\?$", p)
    if m: d, n = (m[1], m[2]) if m[1] else (m[4], m[3]); return _pic0({"prompt": f"Value of the {d} in {n}?", "id": "t", "type": "num"})
    I = r"(−?\d+)"; n = lambda t: int(t.replace("−", "-"))
    m = _re.match(r"^Work out " + I + r" − (\d+)\.$", p)
    if m and n(m[1]) < int(m[2]) and int(m[2]) <= 30: return hop_line(n(m[1]), -int(m[2]), f"−{m[2]}")
    m = _re.match(r"^Work out " + I + r" \+ (\d+) − (\d+)\.$", p)
    if m and max(abs(n(m[1])), int(m[2]), int(m[3])) <= 20: a = n(m[1]); f = hop_line(a, int(m[2]), f"+{m[2]}"); f2 = hop_line(a + int(m[2]), -int(m[3]), f"−{m[3]}"); lo = min(f["min"], f2["min"]); hi = max(f["max"], f2["max"]); return dict(f, min=lo, max=hi, step=1 if hi - lo <= 24 else 5, hops=f["hops"] + f2["hops"])
    m = _re.match(r"^What (?:do|must) you add to " + I + r" to (?:make|get) " + I + r"\?$", p)
    if m and n(m[1]) < n(m[2]):
        a, b = n(m[1]), n(m[2])
        if a >= 0 and b > 30: return BARS([{"label": "", "segs": [S(m[1], max(a, 1)), S("?", b - a, 1)], "total": m[2]}])
        if b - a <= 40: f = hop_line(a, b - a, "?"); return dict(f, marks=[{"v": b, "label": m[2].replace("-", "−")}]) if False else f
    m = _re.match(r"^What is the difference between " + I + r" and " + I + r"\?$", p)
    if m and abs(n(m[1]) - n(m[2])) <= 40:
        a, b = sorted([n(m[1]), n(m[2])]); return hop_line(a, b - a, "?")
    m = _re.match(r"^It is " + I + r" ?°C\. It (?:gets|falls|drops) (\d+) degrees? colder", p) or _re.match(r"^It is " + I + r" ?°C\. It (?:gets|rises) (\d+) degrees? warmer", p)
    if m and -20 <= n(m[1]) <= 40: return {"kind": "thermometer", "min": -20 if n(m[1]) - int(m[2]) >= -20 else -40, "max": 40, "value": n(m[1]), "major": 10, "minor": 2}
    m = _re.match(r"^(?:Work out|What is the next number in the sequence|Continue the sequence:|Write the term-to-term rule for) ((?:\d+, ){3}\d+), …", p) or _re.match(r"^(?:What is the next number in the sequence|Continue the sequence:|Write the term-to-term rule for) ((?:\d+, ){3}\d+)", p)
    if m:
        v = [int(x) for x in m[1].split(", ")]; d = v[1] - v[0]
        if d and all(v[i + 1] - v[i] == d for i in range(3)) and max(v) <= 200:
            lo, hi = min(v) - abs(d), max(v) + abs(d); st = 1 if hi - lo <= 24 else 5 if hi - lo <= 120 else 10
            lo, hi = lo // st * st, -(-hi // st) * st
            return {"kind": "numline", "min": lo, "max": hi, "step": st, "hops": [{"from": v[i], "by": d, "label": ""} for i in range(3)]}
    m = _re.match(r"^Write (\d+)/(\d+) in its simplest form\.$", p)
    if m and int(m[2]) <= 24 and int(m[1]) < int(m[2]): return {"kind": "bars", "rows": frac_rows(int(m[1]), int(m[2]))}
    m = _re.match(r"^Work out (\d+)/(\d+) [+−] (\d+)/(\d+)(?: [+−] (\d+)/(\d+))?\.", p)
    if m:
        fr = [(int(m[i]), int(m[i + 1])) for i in (1, 3, 5) if m[i]]
        if all(a < b <= 12 for a, b in fr): return {"kind": "bars", "rows": sum((frac_rows(a, b) for a, b in fr), [])}
    m = _re.match(r"^(\d+)/(\d+) of a shape is red and (\d+)/(\d+) is blue", p)
    if m:
        from math import lcm
        a, b, c, d = map(int, m.groups()); L = lcm(b, d); ra, rb = a * L // b, c * L // d
        if L <= 24 and ra + rb <= L: return BARS([{"label": "", "segs": [S("", 1, 1)] * ra + [S("", 1, 2)] * rb + [{"t": "", "w": 1, "fill": "#fff"}] * (L - ra - rb), "total": "1 shape"}])
    m = _re.match(r"^A cake is cut into (\d+) equal slices\. (\w+) eats (\d+) slices? and (\w+) eats (\d+)", p)
    if m and int(m[3]) + int(m[5]) < int(m[1]) <= 16: a, b, c = int(m[3]), int(m[5]), int(m[1]); return BARS([{"label": "", "segs": [S(m[2] if i == 0 else "", 1, 1) for i in range(a)] + [S(m[4] if i == 0 else "", 1, 2) for i in range(b)] + [{"t": "", "w": 1, "fill": "#fff"}] * (c - a - b), "total": "1 cake"}])
    m = _re.match(r"^A (?:rope|plank|ribbon|piece of wood|pole|string) is (\d+(?:\.\d+)?) (m|cm)(?: long)?\. (?:Two pieces of (\d+(?:\.\d+)?) m and (\d+(?:\.\d+)?) m are|(\d+(?:\.\d+)?) (?:m|cm) is) cut off", p)
    if m:
        T = float(m[1]); cuts = [x for x in (m[3], m[4], m[5]) if x]; left = T - sum(map(float, cuts))
        if left > 0: return BARS([{"label": "", "segs": [S(f"{c} {m[2]}", float(c), 1) for c in cuts] + [S("?", left)], "total": f"{m[1]} {m[2]}"}])
    m = _re.match(r"^A square has sides of (\d+(?:\.\d+)?) (cm|m)\. What is its perimeter", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [f"{m[1]} {m[2]}"] * 4, "right": [0, 1, 2, 3]}
    m = _re.match(r"^A rectangle has an area of (\d+) (cm|m)² and a (width|length) of (\d+) (?:cm|m)\.", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": ["?", f"{m[4]} {m[2]}", "", ""], "right": [0, 1, 2, 3], "note": f"area {m[1]} {m[2]}²"}
    m = _re.match(r"^A floor is (\d+) m by (\d+) m\.", p)
    if m: return RECT(m[1], m[2], " m")
    m = _re.match(r"^(?:Work out |Point )?\(" + I + r", " + I + r"\) is translated (\d+) (left|right) and (\d+) (up|down)", p)
    if m: return GRIDPTS([(n(m[1]), n(m[2]), f"({m[1]}, {m[2]})")])
    m = _re.match(r"^Point P moves from \(" + I + r", " + I + r"\) to \(" + I + r", " + I + r"\)", p)
    if m: return GRIDPTS([(n(m[1]), n(m[2]), "P"), (n(m[3]), n(m[4]), "P′")])
    m = _re.match(r"^How far is it from \(" + I + r", " + I + r"\) to \(" + I + r", " + I + r"\)\?", p)
    if m: return GRIDPTS([(n(m[1]), n(m[2]), f"({m[1]}, {m[2]})"), (n(m[3]), n(m[4]), f"({m[3]}, {m[4]})")])
    m = _re.match(r"^A square has corners \(" + I + r", " + I + r"\), \(" + I + r", " + I + r"\) and \(" + I + r", " + I + r"\)", p)
    if m: return GRIDPTS([(n(m[1]), n(m[2]), ""), (n(m[3]), n(m[4]), ""), (n(m[5]), n(m[6]), "")])
    m = _re.match(r"^Find ▲: (\d+) \+ ▲ = (\d+) \+ (\d+)$", p)
    if m:
        a, b, c = map(int, m.groups())
        if b + c > a: return BARS([{"label": "", "segs": [S(m[1], a), S("▲", b + c - a, 1)], "total": ""}, {"label": "", "segs": [S(m[2], b), S(m[3], c, 2)], "total": ""}])
    m = _re.match(r"^Find the value of n: (\d+)n \+ (\d+) = (\d+)$", p)
    if m and 2 <= int(m[1]) <= 8 and int(m[3]) > int(m[2]): return BARS([{"label": "", "segs": [S("n", 2)] * int(m[1]) + [S(m[2], 2, 1)], "total": m[3]}])
    m = _re.match(r"^(\d+) bags of \w+ weigh (\d+) (g|kg)\. What do (\d+) bags weigh", p)
    if m and int(m[1]) <= 12 and int(m[4]) <= 12: return BARS([{"label": f"{m[1]} bags", "segs": [S("", 1)] * int(m[1]), "total": f"{m[2]} {m[3]}"}, {"label": f"{m[4]} bags", "segs": [S("", 1, 1)] * int(m[4]), "total": "?"}])
    m = _re.match(r"^(?:Lea|\w+) pours (\d+) ml of \w+ and then (\d+) ml more", p)
    if m: return PART(m[1], m[2], "+")
    m = _re.match(r"^A class sorts (\d+) shapes\. (\d+) are (\w+)\. How many are not", p)
    if m and int(m[2]) < int(m[1]): return BARS([{"label": "", "segs": [S(f"{m[2]} {m[3]}", int(m[2]), 1), S("?", int(m[1]) - int(m[2]))], "total": f"{m[1]} shapes"}])
    m = _re.match(r"^(?:Red|\w+) and (\w+) counters are in the ratio (\d+) : (\d+)\. There are (\d+) counters", p)
    if m and int(m[2]) + int(m[3]) <= 20: return BARS([{"label": "red", "segs": [S("", 1, 0)] * int(m[2]), "total": ""}, {"label": m[1], "segs": [S("", 1, 1)] * int(m[3]), "total": ""}], note=f"{m[4]} counters in total")
    m = _re.match(r"^(\w+) and (\w+) are mixed in the ratio (\d+) : (\d+)\. \w+ uses (\d+) kg of \1", p, _re.I)
    if m and int(m[3]) + int(m[4]) <= 20: return BARS([{"label": m[1].lower(), "segs": [S("", 1, 0)] * int(m[3]), "total": f"{m[5]} kg"}, {"label": m[2], "segs": [S("", 1, 1)] * int(m[4]), "total": "?"}])
    PG = {"triangle": 3, "square": 4, "rectangle": 4, "pentagon": 5, "hexagon": 6, "heptagon": 7, "octagon": 8, "decagon": 10}
    def poly(k, lab=None):
        if k == "rectangle": return {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3.5], [0, 3.5]], "right": [0, 1, 2, 3]}
        f = {"kind": "shape", "pts": reg_pts(PG[k])}
        if lab: f["s"] = [lab] * PG[k]
        return f
    m = _re.match(r"^A pattern starts at (\d+) and (adds|takes away) (\d+) each time\. What is the (\d)(?:st|nd|rd|th) number", p)
    if m and 2 <= int(m[4]) <= 6:
        a, d = int(m[1]), int(m[3]) * (1 if m[2] == "adds" else -1); k = int(m[4]) - 1
        if a + d * k >= 0: return hop_line(a, d, f"{'+' if d > 0 else '−'}{abs(d)}", k)
    m = _re.search(r"(?:One wing has|Half of a symmetrical (?:shape|picture|pattern) has) (\d+) (\w+)", p)
    if m: return BARS([{"label": "", "segs": [S(m[1], 1, 1), S(m[1], 1, 1)], "total": f"? {m[2]}"}])
    m = _re.match(r"^How many (sides|lines of symmetry) do (?:(\d) (?:regular )?(triangle|square|rectangle|pentagon|hexagon|octagon)s|an? (?:regular )?(triangle|square|rectangle|pentagon|hexagon|octagon|equilateral triangle) and an? (?:regular )?(triangle|square|rectangle|pentagon|hexagon|octagon|equilateral triangle)) have altogether", p)
    if m:
        ks = [m[3]] * int(m[2]) if m[2] else [m[4].replace("equilateral ", ""), m[5].replace("equilateral ", "")]
        if len(ks) <= 4: return {"kind": "row", "items": [poly(k) for k in ks]}
    m = _re.match(r"^A regular (pentagon|hexagon|octagon|polygon with (\d+) sides) has sides of (\d+(?:\.\d+)?) cm", p)
    if m:
        n_s = int(m[2]) if m[2] else PG[m[1]]
        if n_s <= 12: return {"kind": "shape", "pts": reg_pts(n_s), "s": [f"{m[3]} cm"] * n_s}
    m = _re.match(r"^A regular (pentagon|hexagon|octagon) has a perimeter of (\d+) cm", p)
    if m: f = poly(m[1], ""); f["s"] = ["?"] + [""] * (PG[m[1]] - 1); f["note"] = f"perimeter {m[2]} cm"; return f
    m = _re.match(r"^How many lines of symmetry does an? (?:regular )?(pentagon|hexagon|octagon|square|rectangle)", p)
    if m: return poly(m[1])
    m = _re.match(r"^A (?:counter|robot) (?:is )?at \((\d+), (\d+)\)\.? (?:It )?moves", p)
    if m: return GRIDPTS([(int(m[1]), int(m[2]), f"({m[1]}, {m[2]})")])
    m = _re.match(r"^The minute hand points to (\d+)\. It turns", p)
    if m: return {"kind": "clock", "h": 12, "m": int(m[1]) % 12 * 5}
    m = _re.match(r"^Find the (mean|median|range) of ((?:\d+, )+\d+)\.$", p)
    if m:
        v = [int(x) for x in m[2].split(", ")]
        if len(v) <= 8 and max(v) <= 100:
            st = 1 if max(v) <= 12 else 2 if max(v) <= 24 else 5 if max(v) <= 60 else 10
            return {"kind": "barchart", "labels": [str(i + 1) for i in range(len(v))], "values": v, "ymax": -(-max(v) // st) * st, "step": st}
    m = _re.match(r"^The mean of (\d+|five|four|three|six) numbers is (\d+)\. (?:What is their total|Four of them are ((?:\d+, )+\d+)\. What is the fifth)", p)
    if m:
        k = {"three": 3, "four": 4, "five": 5, "six": 6}.get(m[1]) or int(m[1])
        if k <= 10:
            segs = [S(m[2], 1)] * k if not m[3] else [S(x, 1) for x in m[3].split(", ")] + [S("?", 1, 1)]
            return BARS([{"label": "", "segs": segs, "total": "?" if not m[3] else f"{k} × {m[2]}"}], note=f"mean {m[2]}")
    m = _re.match(r"^Find the missing number: (\d+) × (\d+) = \1 × (\d+) \+ \1 × ☐$", p)
    if m: return {"kind": "areamodel", "side": [m[1]], "top": [m[3], "☐"], "cells": [["", ""]]}
    m = _re.match(r"^Work out (\d+) × (\d+) by splitting \1\.$", p)
    if m and int(m[1]) >= 10: t = int(m[1]) // 10 * 10; return {"kind": "areamodel", "side": [m[2]], "top": [str(t), str(int(m[1]) - t)], "cells": [["?", "?"]]}
    m = _re.match(r"^Work out (\d+) × (\d+) \+ (\d+) × (\d+)\.$", p)
    if m:
        a, b, c, d = m.groups(); share = [(a, b, d) if a == c else (a, b, c) if a == d else (b, a, d) if b == c else (b, a, c) if b == d else None][0]
        if share: return {"kind": "areamodel", "side": [share[0]], "top": [share[1], share[2]], "cells": [["?", "?"]]}
    m = _re.match(r"^(?:Round|Which is) (\d+\.\d+) (?:rounded )?to one decimal place", p) or _re.match(r"^A \w+ is (\d+\.\d+) m tall\. Round", p)
    if m: return _pic0({"prompt": f"{m[1]} to the nearest tenth?", "id": "t", "type": "num"})
    m = _re.match(r"^(?:What is the value of the digit (\d) in (\d+\.\d+)|In (\d+\.\d+), what is the value of the digit (\d))\?$", p)
    if m:
        d, x = (m[1], m[2]) if m[1] else (m[4], m[3])
        if len(x.replace(".", "")) <= 7 and x.count(d) == 1:
            f = pv_fig(x, x, ""); f["rows"] = f["rows"][:1]; f["labels"] = [x]; f.pop("move", None); return f
    m = _re.match(r"^Find [■▲]: (.+)$", p)
    if m and ("■" in p or "▲" in p): return _test_pic("Find the missing number: " + m[1].replace("■", "☐").replace("▲", "☐"))
    SOLW = {"cylinder": ("solid3", "cylinder"), "cone": ("solid3", "cone"), "cube": ("cube", None), "cuboid": ("cube", None), "die": ("cube", None), "dice": ("cube", None), "triangular prism": ("solid3", "prism"), "sphere": ("solid3", "sphere")}
    def sol(k):
        a, b = SOLW[k]
        if a == "cube": return {"kind": "solid", "solid": "cuboid", "labels": {"a": "", "b": "", "c": ""}}
        return dict({"kind": "solid3", "shape": b}, **({"n": 3} if b == "prism" else {}))
    m = _re.search(r"(?:^|holds |are |of |There are )(\d) (wooden )?(cylinder|cone|cube|cuboid|triangular prism|dice)s?\b.*How many (?:flat (?:circle )?|square )?(?:faces|vertices|edges)", p)
    if m and 2 <= int(m[1]) <= 5: return {"kind": "row", "items": [sol(m[3])] * int(m[1])}
    m = _re.match(r"^An? (cone|cylinder|cube|cuboid|sphere|triangular prism) has how many", p)
    if m: return sol(m[1])
    m = _re.match(r"^In a Venn diagram, (\d+) (?:children )?are only in '([^']+)',? (\d+) (?:are )?only in '([^']+)' and (\d+) (?:are )?in the overlap", p)
    if m: return {"kind": "venn", "sets": [m[2], m[4]], "a": [m[1]], "ab": [m[5]], "b": [m[3]]}
    m = _re.match(r"^A bag has (\d+) (red|blue|green|yellow) and (\d+) (red|blue|green|yellow) counters", p)
    if m and int(m[1]) + int(m[3]) <= 20: return {"kind": "bag", "counts": {m[2]: int(m[1]), m[4]: int(m[3])}}
    m = _re.match(r"^A spinner has (\d+) equal sections and (\d+) of them are (\w+)", p)
    if m and int(m[2]) < int(m[1]) <= 12: return {"kind": "spinner", "labels": [m[3][0].upper()] * int(m[2]) + [""] * (int(m[1]) - int(m[2]))}
    m = _re.search(r"(\d+) (?:children )?chose (\w+) and (\d+) chose (\w+)", p) or _re.search(r"recorded (\d+) (\w+) days and (\d+) (\w+) days", p)
    if m: v = [int(m[1]), int(m[3])]; st = 1 if max(v) <= 12 else 2 if max(v) <= 24 else 5; return {"kind": "barchart", "labels": [m[2], m[4]], "values": v, "ymax": -(-max(v) // st) * st, "step": st}
    m = _re.match(r"^The frequency for (\w+) is (\d+)\. The frequency for (\w+) is (\d+) (less|more)", p)
    if m: a, d = int(m[2]), int(m[4]); b = a - d if m[5] == "less" else a + d; return BARS([{"label": m[1], "segs": [S(m[2], a)], "total": ""}, {"label": m[3], "segs": [S("?", b, 1)], "total": ""}], note=f"{d} {m[5]}")
    m = _re.match(r"^A net has a rectangle (\d+) cm by (\d+) cm", p)
    if m: return RECT(m[1], m[2], " cm")
    m = _re.match(r"^Three straws, each (\d+) cm long, make a triangle", p)
    if m: return {"kind": "shape", "pts": tri_sides(1, 1, 1), "s": [f"{m[1]} cm"] * 3}
    m = _re.match(r"^A rhombus has a side of (\d+) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [5.5, 3.7], [1.5, 3.7]], "s": [f"{m[1]} cm", "", "", ""]}
    m = _re.match(r"^An isosceles triangle has two equal angles of (\d+)°\. Find the third", p) or _re.match(r"^A triangle has angles of (\d+)° and (\d+)°\. Find the third", p) or _re.match(r"^In a triangle two angles are (\d+)° and (\d+)°\. Find the third", p)
    if m:
        a = int(m[1]); b = int(m[2]) if m.lastindex and m.lastindex > 1 else a
        if a + b < 170: return {"kind": "shape", "pts": tri_pts(a, b), "ang": [f"{a}°", f"{b}°", "?"]}
    m = _re.match(r"^Two angles make a right angle\. One is (\d+)°", p)
    if m and int(m[1]) < 90: return {"kind": "anglept", "angles": [int(m[1]), 90 - int(m[1])], "labels": [f"{m[1]}°", "?"]}
    m = _re.match(r"^A reflex angle is (\d+)°\. What is the angle that makes it up to a full turn", p)
    if m and 180 < int(m[1]) < 360: return {"kind": "anglept", "angles": [int(m[1]), 360 - int(m[1])], "labels": [f"{m[1]}°", "?"]}
    m = _re.match(r"^A pen costs \$(\d+) and a pencil costs \$(\d+)\. \w+ buys (\d+) pens and \3 pencils", p)
    if m: return {"kind": "areamodel", "side": [m[3]], "top": [f"${m[1]}", f"${m[2]}"], "cells": [["?", "?"]]}
    m = _re.match(r"^Work out \((\d+) \+ (\d+)\) × (\d+)\.$", p)
    if m: return {"kind": "areamodel", "side": [m[3]], "top": [m[1], m[2]], "cells": [["?", "?"]]}
    m = _re.match(r"^A pencil is (\d+\.\d) cm long\. How long is it to the nearest centimetre", p)
    if m: return _pic0({"prompt": f"{m[1]} to the nearest whole number?", "id": "t", "type": "num"})
    m = _re.match(r"^(?:Put the data in order to find the median|Find the range of|Find the mean of): ?((?:\d+, )+\d+)\.?$", p)
    if m: return _test_pic(f"Find the mean of {m[1]}.")
    m = _re.match(r"^(?:Continue the sequence|What is the next number in the sequence):? ((?:−?\d+, ){3}−?\d+)", p)
    if m:
        v = [int(x.replace("−", "-")) for x in m[1].split(", ")]; d = v[1] - v[0]
        if d and all(v[i + 1] - v[i] == d for i in range(3)) and max(map(abs, v)) <= 60:
            lo, hi = min(v) - abs(d), max(v) + abs(d); st = 1 if hi - lo <= 24 else 5
            return {"kind": "numline", "min": lo // st * st, "max": -(-hi // st) * st, "step": st, "hops": [{"from": v[i], "by": d, "label": ""} for i in range(3)]}
    m = _re.match(r"^Triangle (\d+), (\d+), (\d+)(?: cm)?\?$", p)
    if m:
        a, b, c = sorted(map(int, m.groups()))[::-1]; u = " cm" if "cm" in p else ""
        if a < b + c: return {"kind": "shape", "pts": tri_sides(a, b, c), "s": [f"{a}{u}", f"{b}{u}", f"{c}{u}"]}
    m = _re.match(r"^Square side (\d+)( cm)?\?$", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [f"{m[1]}{m[2] or ''}", "", "", ""], "right": [0, 1, 2, 3]}
    m = _re.match(r"^Rectangle (\d+) cm by \? cm, perimeter (\d+) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": [f"{m[1]} cm", "?", "", ""], "right": [0, 1, 2, 3], "note": f"perimeter {m[2]} cm"}
    m = _re.match(r"^A rectangle is twice as long as it is wide; width (\d+) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": ["?", f"{m[1]} cm", "", ""], "right": [0, 1, 2, 3], "note": "length = 2 × width"}
    m = _re.match(r"^Two (\d+) cm squares side by side make a rectangle", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [3, 0], [6, 0], [6, 3], [3, 3], [0, 3]], "s": [f"{m[1]} cm", f"{m[1]} cm", f"{m[1]} cm", "", "", ""], "note": "two squares"}
    m = _re.match(r"^A (\d+) by \1 square with 1 corner square cut off", p)
    if m: a = int(m[1]); return {"kind": "shape", "pts": [[0, 0], [a, 0], [a, a - 1], [a - 1, a - 1], [a - 1, a], [0, a]]}
    m = _re.match(r"^A robot at \((\d+), (\d+)\):", p) or _re.match(r"^(?:Describe the route|Give two different routes) from \((\d+), (\d+)\) to \((\d+), (\d+)\)", p)
    if m: return GRIDPTS([(int(m[1]), int(m[2]), f"({m[1]}, {m[2]})")] + ([(int(m[3]), int(m[4]), f"({m[3]}, {m[4]})")] if m.lastindex and m.lastindex > 2 else []))
    m = _re.match(r"^Total sides: (\d) (triangle|square|pentagon|hexagon)s? and (\d) (triangle|square|pentagon|hexagon)s?\?$", p) or _re.match(r"^Total sides: an? (triangle|square|pentagon|hexagon), an? (triangle|square|pentagon|hexagon) and an? (triangle|square|pentagon|hexagon)\?$", p)
    if m:
        g = m.groups(); ks = [g[1]] * int(g[0]) + [g[3]] * int(g[2]) if g[0].isdigit() else list(g)
        if len(ks) <= 4: return {"kind": "row", "items": [poly(k) for k in ks]}
    m = _re.match(r"^Straws for (\d) separate cube models\?$", p)
    if m and int(m[1]) <= 4: return {"kind": "row", "items": [sol("cube")] * int(m[1])}
    m = _re.match(r"^(Quarter to|Quarter past|Half past) (\w+)(?: at night| in the (?:morning|evening|afternoon))?\?", p)
    if m and m[2].lower() in _HOURS: h = _HOURS[m[2].lower()]; return {"kind": "clock", "h": (h - 1) % 12 or 12 if m[1] == "Quarter to" else h, "m": {"Quarter to": 45, "Quarter past": 15, "Half past": 30}[m[1]]}
    m = _re.search(r"(?:starts|leaves|ends at) (\d\d):(\d\d)\b", p)
    if m: return {"kind": "clock", "h": int(m[1]) % 12, "m": int(m[2])}
    m = _re.match(r"^A (\d+) kg bag; (\d+) g used", p)
    if m: return BARS([{"label": "", "segs": [S(f"{m[2]} g", int(m[2]), 1), S("?", int(m[1]) * 1000 - int(m[2]))], "total": f"{m[1]} kg"}])
    m = _re.search(r"A spinner (?:has 4 equal colours|is half red, half blue)", p)
    if m: return {"kind": "spinner", "labels": ["red", "blue", "green", "yellow"] if "4" in p else ["red", "blue"]}
    m = _re.match(r"^Explain how to (?:work out|add|check|estimate|use the distributive law to work out) (.+?)\.$", p)
    if m and not _re.search(r"[a-z]{4,}", m[1]): return _test_pic(f"Work out {m[1].split(' = ')[0]}.")
    m = _re.match(r"^Explain how to find (\d+/\d+ of \d+|what to add to .+)\.$", p)
    if m: return _test_pic(f"Find {m[1]}." if "/" in m[1] else f"What do you add to {m[1][15:].replace(' to make ', ' to make ')}?")
    m = _re.match(r"^Explain how to round (\d+(?:\.\d+)?) to the nearest (\w+)\.$", p)
    if m: return _pic0({"prompt": f"Round {m[1]} to the nearest {m[2]}", "id": "t", "type": "num"})
    m = _re.match(r"^Explain how to find the (area|perimeter) of a (rectangle (\d+) cm by (\d+) cm|square with sides (\d+) cm)\.$", p)
    if m: return RECT(m[3], m[4], " cm") if m[3] else _test_pic(f"A square has sides of {m[5]} cm. What is its perimeter?")
    m = _re.match(r"^Explain why (\d+/\d+) is (?:bigger|smaller) than (\d+/\d+)\.$", p)
    if m: return _test_pic(f"Which is bigger, {m[1]} or {m[2]}?")
    m = _re.match(r"^Explain (?:how to describe the translation from|why) \((−?\d+), (−?\d+)\) (?:to|and) \((−?\d+), (−?\d+)\)", p)
    if m: n2 = lambda t: int(t.replace("−", "-")); return GRIDPTS([(n2(m[1]), n2(m[2]), f"({m[1]}, {m[2]})"), (n2(m[3]), n2(m[4]), f"({m[3]}, {m[4]})")])
    m = _re.match(r"^Explain how many (?:edges|faces|vertices) an? (cube|cuboid|cylinder|cone|triangular prism) has", p)
    if m: return sol(m[1])
    m = _re.match(r"^Explain how to write (\d{1,2}:\d\d [ap]\.m\.) in 24-hour time", p)
    if m: return _test_pic(f"Write {m[1]} in 24-hour time.")
    m = _re.match(r"^Explain why the film from (\d{1,2}):(\d\d) to (\d{1,2}):(\d\d) lasts", p)
    if m: return _test_pic(f"A film starts at {m[1]}:{m[2]} and ends at {m[3]}:{m[4]}.")
    def GROUPED(total, size, unit=""):
        t, k = int(total), int(size)
        if k * 2 >= t: return None
        return BARS([{"label": f"groups of {k}", "segs": [S(str(k), k), S(str(k), k), S("…", t - 2 * k, 1)], "total": f"{t}{unit}"}])
    m = _re.match(r"^(\d+) (?:sweets|apples|stickers|cards|pencils|biscuits|marbles|books|cakes|eggs)(?: are)? shared equally between (\d+) (?:children|friends|people|boxes|bags)", p)
    if m and int(m[2]) <= 12: return SHARE(m[1], int(m[2]))
    m = _re.match(r"^(\d+) (?:children|people|pupils|players) (?:get into|make) teams of (\d+)", p) or _re.match(r"^(\d+) \w+ (?:are put|are packed) into (?:pots|boxes|bags|packs) of (\d+)", p) or _re.match(r"^(\d+) people need tables\. Each table seats (\d+)", p)
    if m: return GROUPED(m[1], m[2])
    m = _re.match(r"^(?:Eggs|Muffins|Cakes|Pencils|Biscuits) are packed in (?:boxes|packs) of (\d+)\. How many full (?:boxes|packs) can be made from (\d+)", p)
    if m: return GROUPED(m[2], m[1])
    m = _re.match(r"^There are (\d+) (\w+) with (\d+) (\w+) (?:on|in) each", p)
    if m and int(m[1]) <= 12: return GROUPS(int(m[1]), m[3])
    m = _re.match(r"^A (?:shop|school|library|farm|baker) (?:had|has) (\d+) (\w+)\. (?:It|They) (?:sold|gave away|used|lent out) (\d+)", p)
    if m: return PART(m[1], m[3], "−")
    m = _re.match(r"^(\w+) takes (\d+) minutes and (\w+) takes (\d+) minutes\. How long", p)
    if m: return BARS([{"label": "", "segs": [S(f"{m[1].lower()} {m[2]}", int(m[2])), S(f"{m[3]} {m[4]}", int(m[4]), 1)], "total": "? minutes"}])
    m = _re.match(r"^A school buys (\d+) boxes of \w+\. Each box has (\d+)", p)
    if m: return _pic0({"prompt": f"{m[1]} × {m[2]}?", "id": "t", "type": "num"})
    m = _re.match(r"^(\d+) (\w+) cost (\d+) cents\. How much do (\d+) \2 cost", p)
    if m and int(m[1]) <= 12 and int(m[4]) <= 12: return BARS([{"label": f"{m[1]} {m[2]}", "segs": [S("", 1)] * int(m[1]), "total": f"{m[3]} cents"}, {"label": f"{m[4]} {m[2]}", "segs": [S("", 1, 1)] * int(m[4]), "total": "?"}])
    m = _re.match(r"^(\d+) children chose (\w+)\. (\d+) times as many chose (\w+)", p)
    if m and int(m[3]) <= 6: return BARS([{"label": m[2], "segs": [S(m[1], 1)], "total": ""}, {"label": m[4], "segs": [S(m[1], 1, 1)] * int(m[3]), "total": "?"}])
    m = _re.match(r"^An? (?:playground|garden|field|room|yard|pool|park) is (\d+) m by (\d+) m\.", p)
    if m: return RECT(m[1], m[2], " m")
    m = _re.match(r"^(\d) rectangles, each (\d+) cm by (\d+) cm", p)
    if m and int(m[1]) <= 4: return {"kind": "row", "items": [RECT(m[2], m[3], " cm")] * int(m[1])}
    m = _re.match(r"^(\d) circles, each of diameter (\d+) cm, are placed in a row", p)
    if m and int(m[1]) <= 4: return {"kind": "row", "items": [{"kind": "circle", "d": m[2] + " cm"}] + [{"kind": "circle"}] * (int(m[1]) - 1)}
    m = _re.match(r"^A round (?:table top|plate|clock|mat|pond) measures (\d+) (\w+) straight across", p)
    if m: return {"kind": "circle", "d": f"{m[1]} {m[2]}"}
    m = _re.match(r"^A door opens through (\d+)° and then another (\d+)°", p)
    if m and int(m[1]) + int(m[2]) <= 180: return {"kind": "anglept", "angles": [int(m[1]), int(m[2])], "labels": [f"{m[1]}°", f"{m[2]}°"]}
    m = _re.match(r"^A jug holds (\d+) ml\. How much is (\d)/(\d+) of the jug", p)
    if m: return frac_of(int(m[2]), int(m[3]), m[1] + " ml")
    m = _re.match(r"^A cube net is cut from card\. Each square has sides of (\d+) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [f"{m[1]} cm", "", "", ""], "right": [0, 1, 2, 3]}
    m = _re.match(r"^A pyramid has a base with (\d) sides", p)
    if m and 3 <= int(m[1]) <= 6: return {"kind": "solid3", "shape": "pyramid", "n": int(m[1])}
    m = _re.match(r"^A (?:bag|box|jar) has (\d+) (red|blue|green|yellow) and (\d+) (red|blue|green|yellow) (?:counters|balls|cubes|pens|sweets|marbles)", p)
    if m and int(m[1]) + int(m[3]) <= 20: return {"kind": "bag", "counts": {m[2]: int(m[1]), m[4]: int(m[3])}}
    D = r"(\d+(?:\.\d+)?)"
    m = _re.match(r"^Work out " + D + r" × " + D + r" × " + D + r"\.$", p)
    if m: return {"kind": "solid", "solid": "cuboid", "labels": {"a": m[1], "b": m[2], "c": m[3]}}
    m = _re.match(r"^Find the missing number: " + D + r" × ☐ = " + D + r"$", p)
    if m: return {"kind": "areamodel", "side": [m[1]], "top": ["☐"], "cells": [[m[2]]]}
    m = _re.match(r"^Find the missing number: (\d+)/(\d+) \+ ☐/\2 = 1$", p)
    if m and int(m[1]) < int(m[2]) <= 12: return {"kind": "bars", "rows": frac_rows(int(m[1]), int(m[2]))}
    m = _re.match(r"^A recipe uses (\d+) eggs? for every (\d+) g of flour\. How many grams of flour go with (\d+) eggs", p)
    if m and int(m[3]) <= 10 and m[1] == "1": return BARS([{"label": "eggs", "segs": [S("1 egg", 1)] * int(m[3]), "total": ""}, {"label": "flour", "segs": [S(f"{m[2]} g", 1, 1)] + [S("", 1, 1)] * (int(m[3]) - 1), "total": "?"}])
    m = _re.match(r"^(\d+) (\w+) cost \$(\d+(?:\.\d+)?)\. How (?:much do (\d+) \2 cost|many \2 can you buy with \$(\d+))", p)
    if m and int(m[1]) <= 12:
        if m[4] and int(m[4]) <= 12: return BARS([{"label": f"{m[1]} {m[2]}", "segs": [S("", 1)] * int(m[1]), "total": f"${m[3]}"}, {"label": f"{m[4]} {m[2]}", "segs": [S("", 1, 1)] * int(m[4]), "total": "?"}])
        if m[5]: return BARS([{"label": f"{m[1]} {m[2]}", "segs": [S("", 1)] * int(m[1]), "total": f"${m[3]}"}], note=f"you have ${m[5]}")
    m = _re.match(r"^Is (\d+)/(\d+) \+ (\d+)/(\d+) more or less than 1\?", p)
    if m and int(m[2]) <= 12 and int(m[4]) <= 12: return {"kind": "bars", "rows": frac_rows(int(m[1]), int(m[2])) + frac_rows(int(m[3]), int(m[4]))}
    m = _re.match(r"^After a translation of (\d+) (?:right|left|up|down), a point is at \((\d+), (\d+)\)", p)
    if m: return GRIDPTS([(int(m[2]), int(m[3]), f"({m[2]}, {m[3]})")])
    m = _re.match(r"^A jug holds (\d+) ml\. How many (\d+) ml glasses", p)
    if m: return GROUPED(m[1], m[2], " ml")
    m = _re.match(r"^A glass holds (\d+) ml\. How much do (\d+) glasses hold", p)
    if m and int(m[2]) <= 12: return GROUPS(int(m[2]), m[1] + " ml")
    m = _re.match(r"^A square has sides of (\d+(?:\.\d+)?) (cm|m)\. What is its area", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [f"{m[1]} {m[2]}", f"{m[1]} {m[2]}", "", ""], "right": [0, 1, 2, 3]}
    m = _re.match(r"^A pattern has (\d+) (\w+) for every (\d+) (\w+)\. How many \4 are there when there are (\d+) \2", p)
    if m and int(m[1]) + int(m[3]) <= 12: return BARS([{"label": m[2], "segs": [S("", 1, 0)] * int(m[1]), "total": ""}, {"label": m[4], "segs": [S("", 1, 1)] * int(m[3]), "total": ""}], note=f"{m[5]} {m[2]}")
    m = _re.match(r"^Count in (\d+)s: (\d+), (\d+), (\d+), … What is the (\d+)(?:st|nd|rd|th) number", p)
    if m and int(m[5]) <= 12: f = hop_line(int(m[2]), int(m[1]), f"+{m[1]}", 2); return f
    m = _re.match(r"^(?:Garden|Field|Room|Rug|Playground|Lawn|Wall|Pool|Patio|Floor) (\d+(?:\.\d+)?) (m|cm) by (\d+(?:\.\d+)?)(?: m| cm)?\b", p)
    if m: return RECT(m[1], m[3], " " + m[2])
    m = _re.match(r"^Isosceles(?: triangle)?:? base angles (\d+)°", p)
    if m and int(m[1]) < 90: a = int(m[1]); return {"kind": "shape", "pts": tri_pts(a, a), "ang": [f"{a}°", f"{a}°", "?"]}
    m = _re.match(r"^Square \((−?\d+), (−?\d+)\), \((−?\d+), (−?\d+)\), \((−?\d+), (−?\d+)\)\. Fourth", p)
    if m: v = [n(x) for x in m.groups()]; return GRIDPTS([(v[0], v[1], ""), (v[2], v[3], ""), (v[4], v[5], "")])
    m = _re.match(r"^(?:Temperatures: |The number halfway between )(−?\d+)(?: °C)? and (−?\d+)", p)
    if m and abs(n(m[2]) - n(m[1])) <= 40: a, b = sorted([n(m[1]), n(m[2])]); f = hop_line(a, b - a, ""); return f
    m = _re.match(r"^Temperature (−?\d+) °C (falls|rises) (\d+) degrees", p)
    if m: return {"kind": "thermometer", "min": -20, "max": 40, "value": n(m[1]), "major": 10, "minor": 2}
    m = _re.match(r"^(\d+) (?:less|more) than (−\d+)\?$", p)
    if m: return hop_line(n(m[2]), -int(m[1]) if "less" in p else int(m[1]), ("−" if "less" in p else "+") + m[1])
    m = _re.search(r"(?:cubes fit in a box|A tank) (\d+) × (\d+) × (\d+)", p)
    if m: return {"kind": "solid", "solid": "cuboid", "labels": {"a": m[1], "b": m[2], "c": m[3]}}
    m = _re.match(r"^Two (\d+) (cm|m) planks end to end", p)
    if m: return BARS([{"label": "", "segs": [S(f"{m[1]} {m[2]}", 1), S(f"{m[1]} {m[2]}", 1, 1)], "total": "?"}])
    m = _re.match(r"^(\d+) (ml|g|kg|cm|m|l) \+ (\d+) \2(?: \(\w+\))?\?$", p)
    if m: return BARS([{"label": "", "segs": [S(f"{m[1]} {m[2]}", int(m[1])), S(f"{m[3]} {m[2]}", int(m[3]), 1)], "total": "?"}])
    m = _re.match(r"^A toy is \$(\d+(?:\.\d\d)?)\. \w+ has \$(\d+(?:\.\d\d)?)\. How much more", p)
    if m and float(m[2]) < float(m[1]): return BARS([{"label": "", "segs": [S(f"${m[2]}", float(m[2]), 1), S("?", float(m[1]) - float(m[2]))], "total": f"${m[1]}"}])
    m = _re.match(r"^(\d+) (\w+) : (\d+) (\w+), (\d+) \w+\.", p) or _re.match(r"^(\d+) (\w+) for every (\d+) (\w+)\.", p)
    if m and int(m[1]) + int(m[3]) <= 12:
        return BARS([{"label": m[2], "segs": [S("", 1, 0)] * int(m[1]), "total": ""}, {"label": m[4], "segs": [S("", 1, 1)] * int(m[3]), "total": ""}], note=(f"{m[5]} in total" if m.lastindex >= 5 and m[5] else None))
    m = _re.search(r"(\d)/(\d) (?:km|litre|l|kg|m) then (\d)/(\d) (?:km|litre|l|kg|m)", p) or _re.search(r"holds (\d)/(\d) litre\. (\d)/(\d) litre is poured", p)
    if m: return {"kind": "bars", "rows": frac_rows(int(m[1]), int(m[2])) + frac_rows(int(m[3]), int(m[4]))}
    m = _re.match(r"^(Three|Four|Two|Five) equal angles (?:on a (?:straight )?line|around a point)\. Each\?", p)
    if m:
        k = {"Two": 2, "Three": 3, "Four": 4, "Five": 5}[m[1]]; tot = 180 if "line" in p else 360
        return {"kind": "anglept", "angles": [tot / k] * k, "labels": ["?"] * k}
    m = _re.match(r"^A battery is (\d+)% full", p)
    if m: a = int(m[1]); return BARS([{"label": "", "segs": [S(f"{a}%", a, 1), S("?", 100 - a)], "total": "100%"}])
    r = coord_moves(p)
    if r: return r
    for pat, rep in _TEST:
        if _re.match(pat, p):
            q2 = _re.sub(pat, rep, p).replace("  ", " ")
            for q3 in (q2, q2.replace("☐", "?")):
                r = _pic0({"prompt": q3, "id": "t", "type": "num"})
                if r: return r
            m = _re.match(r"^☐ ÷ (\d+) = (\d+)$", q2)
            if m and int(m[1]) <= 12: return BARS([{"label": f"{m[1]} equal parts", "segs": [S(m[2], 1) for _ in range(int(m[1]))], "total": "☐"}])
            return None
    return None


def pic(q):
    p = q["prompt"].replace("* Advanced. ", "").strip()
    r = _pic0(q) or _test_pic(p)
    if not r and _re.match(r"^[\d−(][\d−+×÷ ().]*\?$", p): r = _test_pic("Work out " + p[:-1] + ".")   # practice "2 − 5?" = test "Work out 2 − 5."
    return r


# ---- coordinates and transformations by hand (Dec 2026): the starting point, the mirror line or the centre — never the image ----
_PT = r"\((−?\d+(?:\.\d+)?), (−?\d+(?:\.\d+)?)\)"
_num = lambda t: float(t.replace("−", "-")) if "." in t else int(t.replace("−", "-"))


def GRID4(pts, lines=None, centre=None):
    """four-quadrant grid around the given points"""
    k = max([5] + [int(abs(v)) + 2 for x, y, _ in pts for v in (x, y)])
    f = {"kind": "coord", "x": [-k, k], "y": [-k, k], "points": [dict({"x": x, "y": y}, **({"l": l} if l else {})) for x, y, l in pts]}
    if lines: f["lines"] = lines
    return f


def coord_moves(p):
    pts = [(_num(a), _num(b)) for a, b in _re.findall(_PT, p)]
    lab = lambda x, y: f"({str(x).replace('-', '−')}, {str(y).replace('-', '−')})"
    m = _re.search(r"in the (x|y)-axis|in the line ([xy]) = (−?\d+)|in the line y = x", p)
    if m and len(pts) == 1 and not _re.search(r"[Ii]mage of", p):
        if m[1]: ln = {"y" if m[1] == "x" else "x": 0, "label": f"{m[1]}-axis"}
        elif m[2]: ln = {m[2]: _num(m[3]), "label": f"{m[2]} = {m[3]}"}
        else: ln = {"m": 1, "c": 0, "label": "y = x"}
        lines = [ln]
        if _re.search(r"then in the (x|y)-axis", p): o = _re.search(r"then in the (x|y)-axis", p)[1]; lines.append({"y" if o == "x" else "x": 0, "label": f"{o}-axis"})
        return GRID4([(pts[0][0], pts[0][1], lab(*pts[0]))], lines)
    m = _re.match(r"^Image of P in the (x|y)-axis is " + _PT, p)
    if m: x, y = _num(m[2]), _num(m[3]); return GRID4([(x, y, "P′")], [{"y" if m[1] == "x" else "x": 0, "label": f"{m[1]}-axis"}])
    m = _re.match(r"^Centre " + _PT + r": " + _PT + r" rotated", p)
    if m: return GRID4([(_num(m[1]), _num(m[2]), "centre"), (_num(m[3]), _num(m[4]), lab(_num(m[3]), _num(m[4])))])
    if _re.match(r"^(?:Start at the origin|\d+ (?:left|right), \d+ (?:up|down) from (?:the )?origin|Origin\?)", p): return GRID4([(0, 0, "O")])
    if _re.match(r"^(?:Move|Midpoint of|Distance from|Rectangle|Square|Triangle|A rhombus has vertices|\* Advanced\. A rhombus|Area of the rectangle|A point moved .* is now at)", p) or _re.match(r"^" + _PT + r" → " + _PT, p):
        if 1 <= len(pts) <= 4 and not _re.search(r"Points .* lie on", p):
            if _re.match(r"^Area of the rectangle", p): return None   # counting squares on the grid would give the area
            return GRID4([(x, y, lab(x, y) if len(pts) <= 2 else "") for x, y in pts])
    return None


def lesson_fig(notes, sec, kind, nth=0):
    """the nth figure of this kind drawn in lesson section sec (1-based) — for questions about the lesson's own chart"""
    found = []
    def walk(o):
        if isinstance(o, dict):
            if o.get("kind") == kind: found.append(o)
            for k, v in o.items():
                if k not in ("practice", "book", "pdf"): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(list(notes.values())[sec - 1])
    return found[nth]


def hand(notes, tab):
    """hand-drawn pictures by short id ('s2r01'); a tuple (sec, kind[, nth]) reuses the lesson's own figure"""
    from maths_notes_v4.kit4 import add_figs
    pre = next(q["id"][:-5] for les in notes.values() for l in les["practice"].values() for q in l)
    add_figs(notes, {pre + k: (lesson_fig(notes, *v) if isinstance(v, tuple) and isinstance(v[0], int) else v) for k, v in tab.items()})
