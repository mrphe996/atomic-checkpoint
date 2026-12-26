# -*- coding: utf-8 -*-
"""Stage 9 · Unit 11 Ratio and proportion – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}

# =====================================================================================================
# 11.1 Using ratios
# =====================================================================================================
NOTES[(11, "11.1")] = L(
    H("Prize money",
      "Three team members share prize money in the ratio **3 : 4 : 8**, based on hours worked. The smallest share is **$45**.",
      "How much was the total prize? How much more did the top earner get than the middle one? Try it before you read on."),
    R("Sharing in a ratio",
      "Share $120 in 4 : 5 : 6 → 15 parts, $8 each → $32, $40, $48.",
      qq=num("m9u11s1t01", "Share 90 in 2 : 7. Larger part?", 70, "", "70.")),
    I("Working backwards from one share",
      "The smallest share, $45, is **3 parts**, so 1 part = $15.",
      table=[["Person", "Parts", "Share"], ["A", "3", "$45"], ["B", "4", "$60"], ["C", "8", "$120"], ["Total", "15", "$225"]],
      then=["Top earner gets $120 − $60 = **$60** more than the middle one."]),
    I("Ratios in many contexts",
      "Ratios appear in recipes, maps (1 : 50 000), mixtures, gear teeth, exchange rates and similar shapes.",
      "When the ratio **changes** (people added, money spent), work with the actual amounts, then form the new ratio.",
      "Ratio and fractions: in 3 : 4 : 8, A gets 3/15 = 1/5 of the total."),
    Y("Total",
      num("m9u11s1t02", "Ratio 2 : 5. The larger share is $35. Total ($)?", 49, "5 parts = 35.", "49.")),
    M("How do I solve ratio problems?",
      "Write the ratio and the total number of parts.",
      "Use the given information (total, one share, or a difference) to find 1 part.",
      "Multiply to find the quantities needed.",
      "Check the shares match all the facts."),
    W("Difference",
      "Ratio 5 : 2. The difference between the shares is 27. Total?",
      [("3 parts = 27 → 1 part = 9", ""), ("7 parts = 63", "")],
      "63"),
    W("Changing ratio",
      "Boys : girls = 3 : 5 in a club of 40. 4 boys join. New ratio?",
      [("boys 15, girls 25", ""), ("19 : 25", "")],
      "19 : 25"),
    W("Fraction of a whole",
      "Cement : sand : gravel = 1 : 2 : 5. What fraction is sand?",
      [("2 of 8 parts", "")],
      "1/4"),
    W("Map ratio",
      "Map 1 : 25 000. 6.4 cm on the map is how many km?",
      [("6.4 × 25 000 = 160 000 cm", ""), ("= 1.6 km", "")],
      "1.6 km"),
    Y("Middle share",
      num("m9u11s1t03", "Ratio 2 : 3 : 7, largest share 84. Middle share?", 36, "1 part = 12.", "36.")),
    ER("Divided by the wrong number",
       "Ratio 3 : 4 : 8. A's share (3 parts) is $45. Total?",
       ["45 ÷ 15 = 3 per part", "total 3 × 15 = 45"],
       0,
       "$45 is 3 parts, not the total: 1 part = 45 ÷ 3 = $15, total 15 × 15 = $225.",
       [("1 part = $15", ""), ("total $225", "")],
       "Find the first wrong line.", id="m9u11s1t04"),
    X("Treating one share as the total",
      "Read carefully which quantity you are given."),
    T("Real life",
      "Business partners split profits in ratio of investment; maps and models use scale ratios."),
    K("What to remember",
      "Find the value of one part first.",
      "Use total, share or difference.",
      "Recalculate actual amounts when a ratio changes.",
      "Ratios ↔ fractions of the total."),
    stops=[
        (0, num("m9u11s1k01", "Three friends share prize money in the ratio 3 : 4 : 8. The smallest share is $45. How many dollars is the prize altogether?", 225, "The smallest share is 3 parts. How much is 1 part?", "45 ÷ 3 = 15, and 3 + 4 + 8 = 15 parts: 15 × 15 = 225.", errs=[(675, "$45 is 3 parts, not one part."), (135, "45 × 3 is not the total. Find 1 part first.")])),
        (4, num("m9u11s1k02", "Friends A, B and C share prize money in the ratio 3 : 4 : 8. One part is $15. How many dollars does B get?", 60, "Which number of the ratio belongs to B?", "4 × 15 = 60: $60.", errs=[(45, "That is A's share."), (120, "That is C's share.")])),
        (9, num("m9u11s1k03", "Ratio 5 : 2, difference 27. Total?", 63, "", "")),
        (14, mcq("m9u11s1k04", "Quick check: in 1 : 2 : 5, gravel's fraction is …", [("5/8", True, ""), ("5/7", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m9u11s1r01", "Ratio 3 : 5, smaller share 24. Total?", 64, "", "", obj="O1"),
            num("m9u11s1r02", "Ratio 1 : 4 : 5, total 200. Largest?", 100, "", "", obj="O1"),
            num("m9u11s1r03", "Ratio 7 : 3, difference 20. Larger?", 35, "", "", obj="O1"),
            num("m9u11s1r04", "Ratio 2 : 9, larger 54. Smaller?", 12, "", "", obj="O1"),
            mcq("m9u11s1r05", "Fraction of the whole for '3' in 3 : 7?", [("3/10", True, ""), ("3/7", False, "")], "", "", obj="O1"),
            num("m9u11s1r06", "Map 1 : 50 000. 4 cm = ? km", 2, "", "", obj="O1"),
            num("m9u11s1r07", "Ratio 4 : 5 : 6; middle share $40. Total ($)?", 120, "", "", obj="O1"),
            num("m9u11s1r08", "Squash : water = 1 : 6. Squash in 1.4 L of drink (L)?", 0.2, "", "", obj="O1"),
        ],
        "prac": [
            num("m9u11s1p01", "Ratio 3 : 8. The larger share is $65 more than the smaller. Total ($)?", 143, "5 parts = 65.", "", obj="O1"),
            mcq("m9u11s1p02", "Red : blue = 2 : 3 with 30 counters. 6 red are removed. New ratio?", [("1 : 3", True, "6 : 18."), ("2 : 3", False, "")], "", "", obj="O1"),
            num("m9u11s1p03", "Angles of a quadrilateral in the ratio 2 : 3 : 3 : 4. Largest?", 120, "", "", obj="O1"),
            explain("m9u11s1p04", "Explain how to find the total when you know the middle share of a 2 : 5 : 9 ratio is $75.", [("75 ÷ 5 = 15 per part", ["15|÷ ?5"]), ("× 16 parts = 240", ["16|240"])], 2, "The middle share is 5 parts, so 1 part = $15; there are 16 parts, so the total is $240.", "", obj="O1"),
            num("m9u11s1p05", "A model car is 1 : 43. Real car 4.3 m. Model length (cm)?", 10, "", "", obj="O1"),
            num("m9u11s1p06", "Ratio a : b = 3 : 5 and b : c = 2 : 3. Find c if a = 12.", 30, "a : b : c = 6 : 10 : 15.", "", obj="O1"),
            num("m9u11s1p07", "Profit shared 5 : 3. The larger share is $600. Profit ($)?", 960, "", "", obj="O1"),
            mcq("m9u11s1p08", "Gear A 36 teeth, gear B 12 teeth. Ratio of turns A : B?", [("1 : 3", True, ""), ("3 : 1", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            num("m9u11s1a01", "* Advanced. Boys : girls is 4 : 5. After 6 girls leave it is 1 : 1. Boys?", 24, "5x − 6 = 4x.", "", diff="VH", obj="O1"),
            num("m9u11s1a02", "* Advanced. $x is shared 3 : 7. If it were shared 1 : 1, the first person would get $24 more. x?", 120, "x/2 − 3x/10 = 24.", "", diff="VH", obj="O1"),
            explain("m9u11s1a03", "* Advanced. Is the ratio 3 : 5 the same as 6 : 8? Explain.", [("no", ["\\bno\\b|not"]), ("3:5 = 6:10 / different fractions", ["10|0\\.6|0\\.75|3/8|6/14|fraction"])], 2, "No: doubling 3 : 5 gives 6 : 10, not 6 : 8 (3/5 = 0.6 but 6/8 = 0.75).", "", diff="H", obj="O1"),
        ],
        "more": [
            num("m9u11s1m01", "Share 30 in 1 : 2. Larger?", 20, "", "", obj="O1"),
            num("m9u11s1m02", "Ratio 1 : 3, smaller 5. Total?", 20, "", "", obj="O1"),
            num("m9u11s1m03", "Ratio 2 : 1, difference 4. Total?", 12, "", "", obj="O1"),
            num("m9u11s1m04", "Ratio 1 : 1 : 2, total 40. Largest?", 20, "", "", obj="O1"),
            num("m9u11s1m05", "Map 1 : 1000. 5 cm = ? m", 50, "", "", obj="O1"),
            mcq("m9u11s1m06", "In 1 : 4, fraction of the first?", [("1/5", True, ""), ("1/4", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 11.2 Direct and inverse proportion
# =====================================================================================================
NOTES[(11, "11.2")] = L(
    H("Painting the hall",
      "**4 painters** take **6 days** to paint a school hall. The head teacher wants it done faster and hires more painters.",
      "With 8 painters, how long? Does 'more painters' mean 'more days' as in a recipe? Think about it before you read on."),
    R("Direct proportion",
      "3 kg cost $7.50 → 1 kg $2.50 → 5 kg $12.50.",
      qq=num("m9u11s2t01", "6 tickets cost $45. Cost of 10 ($)?", 75, "", "75.")),
    I("Inverse proportion",
      "Two quantities are in **inverse proportion** when one increases and the other decreases **in the same ratio**: double one → halve the other.",
      "Their **product is constant**: painters × days = 4 × 6 = **24 painter-days**.",
      table=[["Painters", "2", "4", "6", "8", "12"], ["Days", "12", "6", "4", "3", "2"]],
      then=["8 painters: 24 ÷ 8 = **3 days** (assuming they all work at the same rate)."]),
    I("Which kind?",
      "**Direct**: the ratio y : x stays the same (cost and number of items, distance and fuel). Divide to find the rate.",
      "**Inverse**: the product x × y stays the same (workers and time for a job, speed and time for a fixed journey). Multiply to find the total.",
      "Ask: 'if one doubles, does the other double or halve?'"),
    Y("Inverse",
      num("m9u11s2t02", "3 pumps empty a tank in 8 hours. How long for 6 pumps?", 4, "3 × 8 = 24 pump-hours.", "4 hours.")),
    M("How do I solve proportion problems?",
      "Decide: direct or inverse?",
      "Direct: find the amount for 1 unit (divide), then multiply.",
      "Inverse: find the constant product (multiply), then divide.",
      "Check the answer makes sense (more workers → less time)."),
    W("Speed and time",
      "At 60 km/h a trip takes 2 hours. At 80 km/h?",
      [("distance = 120 km (constant)", ""), ("120 ÷ 80 = 1.5", "")],
      "1.5 hours"),
    W("Food supplies",
      "Food for 30 campers lasts 12 days. How long for 40 campers?",
      [("30 × 12 = 360 camper-days", ""), ("360 ÷ 40 = 9", "")],
      "9 days"),
    W("Direct",
      "A printer prints 42 pages in 3 minutes. Pages in 8 minutes?",
      [("14 per minute", ""), ("112", "")],
      "112 pages"),
    W("Which?",
      "Number of people sharing a $600 rent and each person's share.",
      [("double people → half share", "")],
      "inverse proportion"),
    Y("Which?",
      mcq("m9u11s2t03", "Litres of petrol bought and total cost are …", [("directly proportional", True, ""), ("inversely proportional", False, "")], "", "")),
    ER("Treated inverse as direct",
       "4 painters take 6 days. How long for 8 painters?",
       ["twice as many painters", "so 12 days"],
       1,
       "More painters means LESS time: 24 painter-days ÷ 8 = 3 days.",
       [("4 × 6 = 24", ""), ("24 ÷ 8 = 3 days", "")],
       "Find the first wrong line.", id="m9u11s2t04"),
    X("Using the direct method for an inverse situation",
      "Ask whether the answer should go up or down."),
    T("Real life",
      "Project managers plan staff and time with inverse proportion; shops use direct proportion for prices."),
    K("What to remember",
      "Direct: ratio constant; double ↔ double.",
      "Inverse: product constant; double ↔ halve.",
      "Unit method for direct; total method for inverse.",
      "Check that the answer makes sense."),
    stops=[
        (0, num("m9u11s2k01", "4 painters take 6 days to paint a school hall. How many days do 8 painters take?", 3, "Do more painters need more time, or less?", "Twice as many painters need half the time: 6 ÷ 2 = 3 days.", errs=[(12, "More painters need less time, not more.")])),
        (4, num("m9u11s2k02", "4 painters take 6 days to paint a school hall. One painter working for one day is one painter-day. How many painter-days does the hall need? Type only the number.", 24, "How many painter-days is one day with 4 painters?", "4 × 6 = 24.", errs=[(10, "That is 4 + 6. Each of the 4 painters works for 6 days.")])),
        (9, num("m9u11s2k03", "Painting a school hall needs 24 painter-days. How many days do 12 painters take?", 2, "Share the painter-days between the painters.", "24 ÷ 12 = 2 days.", errs=[(288, "That is 24 × 12. More painters need fewer days.")])),
        (14, mcq("m9u11s2k04", "Quick check: speed and time for a fixed journey …", [("inverse", True, ""), ("direct", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m9u11s2r01", "5 pens cost $3.50. Cost of 8 ($)?", 5.6, "", "", obj="O2"),
            num("m9u11s2r02", "2 workers take 9 hours. 3 workers?", 6, "", "", obj="O2"),
            num("m9u11s2r03", "At 50 km/h a trip takes 3 h. At 75 km/h (h)?", 2, "", "", obj="O2"),
            num("m9u11s2r04", "A car uses 6 L per 100 km. Fuel for 250 km (L)?", 15, "", "", obj="O2"),
            mcq("m9u11s2r05", "Number of taps filling a pool and time taken:", [("inverse", True, ""), ("direct", False, "")], "", "", obj="O2"),
            num("m9u11s2r06", "Food for 20 people lasts 6 days. 15 people?", 8, "", "", obj="O2"),
            num("m9u11s2r07", "xy is constant; x = 4, y = 15. y when x = 10?", 6, "", "", obj="O2"),
            num("m9u11s2r08", "y ∝ x; y = 12 when x = 3. y when x = 7?", 28, "", "", obj="O2"),
        ],
        "prac": [
            num("m9u11s2p01", "6 machines make an order in 10 h. How many machines for 4 h?", 15, "60 machine-hours.", "", obj="O2"),
            num("m9u11s2p02", "A rent is shared by 4 people at $150 each. Share if 6 people?", 100, "", "", obj="O2"),
            mcq("m9u11s2p03", "x: 2, 4, 5; y: 30, 15, 12. Relationship?", [("inverse (xy = 60)", True, ""), ("direct", False, "")], "", "", obj="O2"),
            explain("m9u11s2p04", "Explain why 'number of workers and time to build a wall' might not be exactly inverse proportion in real life.", [("workers get in each other's way / different speeds", ["way|space|different|speed|crowd|not all|tired|realistic"])], 1, "Workers may get in each other's way or work at different rates, so doubling workers may not exactly halve the time.", "", obj="O2"),
            num("m9u11s2p05", "A journey takes 40 min at 90 km/h. Time at 60 km/h (min)?", 60, "", "", obj="O2"),
            num("m9u11s2p06", "8 taps fill a tank in 45 min. Time with 5 taps (min)?", 72, "", "", obj="O2"),
            num("m9u11s2p07", "y ∝ x; y = 4.5 when x = 1.5. y when x = 6?", 18, "", "", obj="O2"),
            mcq("m9u11s2p08", "Which is inverse proportion?", [("length and width of rectangles with area 24", True, ""), ("perimeter and side of a square", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m9u11s2a01", "* Advanced. 5 workers build a wall in 12 days. After 4 days, 3 more join. Total days?", 9, "40 left of 60 worker-days; 40 ÷ 8 = 5 more days.", "", diff="VH", obj="O2"),
            num("m9u11s2a02", "* Advanced. Speed is increased by 25%. By what percentage does the journey time decrease?", 20, "Time × 1/1.25 = 0.8.", "", diff="VH", obj="O2"),
            explain("m9u11s2a03", "* Advanced. On a graph, how do direct and inverse proportion look different?", [("direct straight line through origin", ["straight|origin|line"]), ("inverse curve", ["curve|hyperbola|bend"])], 2, "Direct proportion is a straight line through the origin; inverse proportion is a curve that falls as x increases.", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m9u11s2m01", "2 kg cost $5. 6 kg?", 15, "", "", obj="O2"),
            num("m9u11s2m02", "3 people take 4 days. 6 people?", 2, "", "", obj="O2"),
            num("m9u11s2m03", "xy = 40; x = 8. y?", 5, "", "", obj="O2"),
            mcq("m9u11s2m04", "Double x, half y →", [("inverse", True, ""), ("direct", False, "")], "", "", obj="O2"),
            num("m9u11s2m05", "1 h at 40 km/h. Time at 80 km/h (h)?", 0.5, "", "", obj="O2"),
            num("m9u11s2m06", "y ∝ x; y = 10 when x = 2. y when x = 5?", 25, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): ratio bar models (equal boxes for each part, the given amount noted, nothing filled in),
# double number lines for direct proportion, and equal shares of the same total for inverse proportion ----
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
_NAMES = ["first", "second", "third", "fourth"]


def RATIO(parts, note, names=None):
    names = names or _NAMES
    return {"kind": "bars", "rows": [{"label": f"{names[i]} ({k})", "segs": [{"t": "", "w": 1, **({"c": i} if i else {})}] * k} for i, k in enumerate(parts)], "note": note}


def DNL(a, b, c, names, d="?"):
    """a ↔ b, c ↔ d on a double number line"""
    mx = max(float(a), float(c)) * 1.15
    return {"kind": "dnl", "max": mx, "top": [[0, "0"], [float(a), str(b)], [float(c), d]], "bot": [[0, "0"], [float(a), f"{a} {names[1]}"], [float(c), f"{c} {names[1]}"]], "names": [names[0], ""]}


def INV(n1, t1, n2, who, unit):
    """n1 groups each doing t1 make the same total as n2 groups doing ?"""
    if n1 > 10 or n2 > 10: return None
    return {"kind": "bars", "rows": [{"label": f"{n1} {who}", "segs": [{"t": f"{t1} {unit}", "w": 1}] * n1}, {"label": f"{n2} {who}", "segs": [{"t": "?", "w": n1 / n2, "c": 1}] * n2}], "note": "the same total each time"}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^(?:Ratio|Share \d+ in) (\d+(?: : \d+)+)[,.]? ?(.*?)\. (\w+)(?: \(\$\))?\?$", p) or _re.match(r"^Share (\d+) in ([\d : ]+)\. (\w+)\?$", p)
    if m:
        if p.startswith("Share"):
            mm = _re.match(r"^Share (\d+) in ([\d : ]+)\.", p); parts = [int(x) for x in mm[2].split(":")]; return RATIO(parts, f"total {mm[1]}")
        parts = [int(x) for x in m[1].split(":")]
        if sum(parts) <= 20: return RATIO(parts, m[2])
    m = _re.match(r"^Ratio (\d+) : (\d+)\. The larger share is \$(\d+) more", p)
    if m: return RATIO([int(m[1]), int(m[2])], f"difference ${m[3]}")
    m = _re.match(r"^Angles of a quadrilateral in the ratio ([\d : ]+)\.", p)
    if m: return RATIO([int(x) for x in m[1].split(":")], "total 360°")
    m = _re.match(r"^Profit shared (\d+) : (\d+)\. The larger share is \$(\d+)", p)
    if m: return RATIO([int(m[1]), int(m[2])], f"larger share ${m[3]}")
    m = _re.match(r"^Squash : water = (\d+) : (\d+)\. Squash in ([\d.]+) L", p)
    if m: return RATIO([int(m[1]), int(m[2])], f"total {m[3]} L", ["squash", "water"])
    m = _re.match(r"^Map 1 : ([\d ]+)\. (\d+) cm = \? (k?m)$", p)
    if m: return DNL(1, f"{m[1]} cm", int(m[2]), ["real", "cm on the map"])
    m = _re.match(r"^(\d+) (pens|kg) cost \$([\d.]+)\. (?:Cost of )?(\d+)(?: kg)?(?: \(\$\))?\?$", p)
    if m: return DNL(m[1], f"${m[3]}", m[4], ["cost", m[2]])
    m = _re.match(r"^A car uses (\d+) L per (\d+) km\. Fuel for (\d+) km", p)
    if m: return DNL(m[2], f"{m[1]} L", m[3], ["fuel", "km"])
    m = _re.match(r"^y ∝ x; y = ([\d.]+) when x = ([\d.]+)\. y when x = ([\d.]+)\?$", p)
    if m: return DNL(m[2], m[1], m[3], ["y", ""])
    m = _re.match(r"^(\d+) (workers|people|machines|taps) (?:take|make an order in|fill a tank in) (\d+) (hours|days|h|min)\.(?: How many machines for \d+ h| Time with)? ?(\d+)?", p)
    if m and m[5]: return INV(int(m[1]), m[3], int(m[5]), m[2], m[4])
    m = _re.match(r"^(\d+) (workers|people) take (\d+) (hours|days)\. (\d+) \2\?$", p)
    if m: return INV(int(m[1]), m[3], int(m[5]), m[2], m[4])
    m = _re.match(r"^Food for (\d+) people lasts (\d+) days\. (\d+) people\?$", p)
    if m: return {"kind": "bars", "rows": [{"label": f"{m[1]} people", "segs": [{"t": f"{m[2]} days", "w": int(m[2])}]}, {"label": f"{m[3]} people", "segs": [{"t": "? days", "w": int(m[2]), "c": 1}]}], "note": "the same amount of food"}
    m = _re.match(r"^(?:At |A journey takes )?(\d+) (?:km/h a trip takes|min at|h at) (\d+) (h|km/h)\.? (?:At |Time at )?(\d+) km/h", p)
    if m:
        a, b = (m[1], m[2]) if "takes" in p and "At" in p else (m[2], m[1])
        return {"kind": "bars", "rows": [{"label": f"{a} km/h", "segs": [{"t": f"{b} {'h' if 'h' in m[3] and 'min' not in p else 'min'}", "w": 4}]}, {"label": f"{m[4]} km/h", "segs": [{"t": "?", "w": 4, "c": 1}]}], "note": "the same distance"}
    m = _re.match(r"^xy (?:is constant|= (\d+)); x = (\d+)(?:, y = (\d+))?\.", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": [f"x = {m[2]}", f"y = {m[3]}" if m[3] else "y = ?", "", ""], "right": [0, 1, 2, 3], "note": f"area xy = {m[1] or 'the same'}"}
    return None


add_figs(NOTES, {
    "m9u11s1p02": {"kind": "bars", "rows": [{"label": "red", "segs": [{"t": "", "w": 1}] * 2}, {"label": "blue", "segs": [{"t": "", "w": 1, "c": 1}] * 3}], "note": "30 counters; then 6 red are removed"},
    "m9u11s1p05": DNL(1, "43 cm", 4.3, ["real", "m"]), "m9u11s1p06": {"kind": "bars", "rows": [{"label": "a : b", "segs": [{"t": "3", "w": 3}, {"t": "5", "w": 5, "c": 1}]}, {"label": "b : c", "segs": [{"t": "2", "w": 2, "c": 1}, {"t": "3", "w": 3, "c": 2}]}], "note": "a = 12"},
    "m9u11s1p08": {"kind": "sciCards", "cards": [{"icon": "", "t": "gear A: 36 teeth"}, {"icon": "", "t": "gear B: 12 teeth"}]},
    "m9u11s1a01": RATIO([4, 5], "after 6 girls leave: 1 : 1", ["boys", "girls"]), "m9u11s1a02": RATIO([3, 7], "total $x"),
    "m9u11s1p04": RATIO([2, 5, 9], "middle share $75"), "m9u11s2p02": INV(4, "$150", 6, "people", ""), "m9u11s2r05": INV(2, "6 h", 3, "taps", ""),
    "m9u11s2a01": INV(5, 12, 8, "workers", "days"), "m9u11s2m02": INV(3, 4, 6, "people", "days"), "m9u11s2m01": DNL(2, "$5", 6, ["cost", "kg"]),
    "m9u11s2p03": {"kind": "coord", "x": [0, 6], "y": [0, 32], "points": [{"x": 2, "y": 30}, {"x": 4, "y": 15}, {"x": 5, "y": 12}]},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    m = _re.search(r"(\d+) (tickets|notebooks|pens) cost \$([\d.]+)\.? (?:Find the cost of|How much do) (\d+)", p)
    if m: return DNL(m[1], f"${m[3]}", m[4], ["cost", m[2]])
    m = _re.search(r"recipe for (\d+) people uses (\d+) g of (\w+)\. How much .* for (\d+) people", p)
    if m: return DNL(m[1], f"{m[2]} g", m[4], [m[3], "people"])
    m = _re.search(r"y is directly proportional to x\. When x = (\d+), y = (\d+)\. Find y when x = (\d+)", p)
    if m: return DNL(m[1], m[2], m[3], ["y", ""])
    m = _re.search(r"(\d+) (builders|workers|machines) take (\d+) (days|hours) to .*?(\d+) \2", p)
    if m: return INV(int(m[1]), m[3], int(m[5]), m[2], m[4])
    m = _re.search(r"journey takes (\d+) hours at (\d+) km/h\. How many minutes .* at (\d+) km/h", p)
    if m: return {"kind": "bars", "rows": [{"label": f"{m[2]} km/h", "segs": [{"t": f"{m[1]} h", "w": 4}]}, {"label": f"{m[3]} km/h", "segs": [{"t": "?", "w": 4, "c": 1}]}], "note": "the same distance"}
    m = _re.search(r"scale 1 : ([\d ]+)\. Two towns are (\d+) cm apart", p)
    if m: return DNL(1, f"{m[1]} cm", int(m[2]), ["real", "cm on the map"])
    m = _re.search(r"([a-z]+) : ([a-z]+) = (\d+) : (\d+)\. How much \2 .* with (\d+) litres of \1", p)
    if m: return RATIO([int(m[3]), int(m[4])], f"{m[1]}: {m[5]} litres", [m[1], m[2]])
    m = _re.search(r"ratio of (\w+) to (\w+) is (\d+) : (\d+)\. There are (\d+) \1", p)
    if m: return RATIO([int(m[3]), int(m[4])], f"{m[5]} {m[1]}", [m[1], m[2]])
    m = _re.search(r"Share (\d+) m in the ratio (\d+) : (\d+)", p)
    if m: return RATIO([int(m[2]), int(m[3])], f"total {m[1]} m")
    m = _re.search(r"\$(\d+) is shared between (\w+) and (\w+) in the ratio (\d+) : (\d+)", p)
    if m: return RATIO([int(m[4]), int(m[5])], f"total ${m[1]}", [m[2], m[3]])
    m = _re.search(r"ratio (\d+) : (\d+)\. There is (\d+) ml more", p)
    if m: return RATIO([int(m[1]), int(m[2])], f"difference {m[3]} ml", ["red", "white"])
    m = _re.search(r"share \$(\d+) in the ratio (\d+) : (\d+) : (\d+)", p)
    if m: return RATIO([int(m[2]), int(m[3]), int(m[4])], f"total ${m[1]}")
    m = _re.search(r"ratio of x : y is (\d+) : (\d+)\. If y = (\d+)", p)
    if m: return RATIO([int(m[1]), int(m[2])], f"y = {m[3]}", ["x", "y"])
    m = _re.search(r"Mix A is juice : water = (\d+) : (\d+)\. Mix B is juice : water = (\d+) : (\d+)", p)
    if m: return {"kind": "bars", "rows": [{"label": "mix A", "segs": [{"t": "juice", "w": int(m[1])}, {"t": "water", "w": int(m[2]), "c": 1}]}, {"label": "mix B", "segs": [{"t": "juice", "w": int(m[3])}, {"t": "water", "w": int(m[4]), "c": 1}]}]}
    m = _re.search(r"(\d+) workers paint a fence in (\d+) hours\. Explain why (\d+) workers", p)
    if m: return INV(int(m[1]), m[2], int(m[3]), "workers", "h")
    return _pic(q)


test_pic = _tpic
