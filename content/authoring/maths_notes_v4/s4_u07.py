# -*- coding: utf-8 -*-
"""Stage 4 · Unit 7 Fractions – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, explain
from maths_notes_v4.s9_common import fr

NOTES = {}

# =====================================================================================================
# 7.1 Understanding fractions
# =====================================================================================================
NOTES[(7, "7.1")] = L(
    H("Sharing pizza",
      "**3 pizzas** are shared equally by **4 friends**.",
      "How much pizza does each friend get? Is it more or less than one whole pizza? Think before you read on."),
    R("Halves and quarters",
      "A whole cut into 4 equal parts gives quarters.",
      qq=num("m4u07s1t01", "How many quarters make a whole?", 4, "", "4.")),
    I("Parts of a whole",
      "A **fraction** shows equal parts of a whole. In ¾ the **denominator** (4) says how many equal parts; the **numerator** (3) says how many we have.",
      table=[["Fraction", "Meaning"], ["1/2", "1 of 2 equal parts"], ["3/4", "3 of 4 equal parts"], ["2/5", "2 of 5 equal parts"], ["5/8", "5 of 8 equal parts"]],
      then=["The parts must be **equal** – otherwise it is not a fraction."]),
    I("Fractions as division",
      "A fraction is also a **division**: 3 ÷ 4 = **¾**. Each friend gets ¾ of a pizza – less than one whole.",
      "In the same way 1 ÷ 2 = ½, 2 ÷ 5 = ⅖."),
    Y("Division",
      fr("m4u07s1t02", "2 cakes shared by 3 people. Each gets?", 2, 3, "", "2/3.")),
    M("How do I name a fraction?",
      "Check the parts are equal.",
      "Count all the parts → denominator.",
      "Count the parts you want → numerator.",
      "Sharing: things ÷ people = fraction each."),
    W("Shaded",
      "A bar has 5 equal parts; 2 are shaded.",
      [("2 of 5", "")],
      "2/5"),
    W("Not shaded",
      "8 equal parts; 3 shaded. Fraction not shaded?",
      [("8 − 3 = 5", "")],
      "5/8"),
    W("Sharing",
      "1 chocolate bar shared by 6 children.",
      [("1 ÷ 6", "")],
      "1/6 each"),
    W("Whole",
      "4/4 of a cake.",
      [("all 4 parts", "")],
      "1 whole"),
    Y("Name",
      fr("m4u07s1t03", "10 equal parts, 7 shaded. Fraction shaded?", 7, 10, "", "7/10.")),
    ER("Unequal parts",
       "A circle is cut into 4 pieces of different sizes. One piece is shaded.",
       ["One of 4 pieces is shaded, so ¼."],
       0,
       "The pieces are not equal, so it is not ¼.",
       [("not ¼ – parts are not equal", "")],
       "Find the first wrong line.", id="m4u07s1t04"),
    X("Forgetting the parts must be equal",
      "Fractions only work with equal parts."),
    T("Real life",
      "Sharing pizza, cutting cake and reading recipes (½ cup) all use fractions."),
    K("What to remember",
      "Denominator: equal parts in the whole.",
      "Numerator: parts we have.",
      "a ÷ b = a/b."),
    stops=[
        (0, mcq("m4u07s1k01", "4 friends share 3 pizzas equally. How much does each friend get?", [("¾ of a pizza", True, ""), ("more than 1 pizza", False, "There are only 3 pizzas for 4 friends. That is not even one pizza each.")], "Are there enough pizzas for one each?", "Cut every pizza into 4 quarters. Each friend gets 1 quarter of each of the 3 pizzas: ¾.")),
        (4, num("m4u07s1k02", "The denominator of 5/8?", 8, "", "")),
        (9, fr("m4u07s1k03", "8 parts, 3 shaded. Not shaded?", 5, 8, "", "")),
        (14, fr("m4u07s1k04", "Quick check: 1 ÷ 6?", 1, 6, "", "")),
    ],
    practice={
        "req": [
            fr("m4u07s1r01", "4 equal parts, 1 shaded?", 1, 4, "", "", obj="O1"),
            fr("m4u07s1r02", "3 equal parts, 2 shaded?", 2, 3, "", "", obj="O1"),
            fr("m4u07s1r03", "6 equal parts, 5 shaded?", 5, 6, "", "", obj="O1"),
            num("m4u07s1r04", "Numerator of 3/7?", 3, "", "", obj="O1"),
            fr("m4u07s1r05", "1 ÷ 3?", 1, 3, "", "", obj="O1"),
            fr("m4u07s1r06", "3 ÷ 5?", 3, 5, "", "", obj="O1"),
            fr("m4u07s1r07", "5 equal parts, 1 not shaded. Shaded?", 4, 5, "", "", obj="O1"),
            num("m4u07s1r08", "How many fifths make a whole?", 5, "", "", obj="O1"),
        ],
        "prac": [
            fr("m4u07s1p01", "3 pies shared by 5 people. Each?", 3, 5, "", "", obj="O1"),
            fr("m4u07s1p02", "A week. What fraction are weekend days?", 2, 7, "", "", obj="O1"),
            mcq("m4u07s1p03", "Which is bigger: ⅓ or ⅕ of the same pizza?", [("⅓", True, "Fewer, bigger pieces."), ("⅕", False, "")], "", "", obj="O1"),
            explain("m4u07s1p04", "Explain what ⅝ means.", [("8 equal parts", ["8|eight"]), ("5 of them", ["5|five"])], 2, "The whole is split into 8 equal parts and we have 5 of them.", "", obj="O1"),
            fr("m4u07s1p05", "12 eggs; 5 are brown. Fraction brown?", 5, 12, "", "", obj="O1"),
            fr("m4u07s1p06", "Fraction of an hour is 15 minutes?", 1, 4, "", "", obj="O1"),
            mcq("m4u07s1p07", "Is 3 ÷ 4 more or less than 1?", [("less", True, ""), ("more", False, "")], "", "", obj="O1"),
            fr("m4u07s1p08", "4 friends share 1 melon. Each?", 1, 4, "", "", obj="O1"),
        ],
        "adv": [
            mcq("m4u07s1a01", "* Advanced. 5 pizzas shared by 4 friends. Each gets…", [("more than 1 pizza (5/4)", True, ""), ("less than 1", False, "")], "", "", diff="H", obj="O1"),
            explain("m4u07s1a02", "* Advanced. Is ½ of a small cake the same amount as ½ of a big cake? Explain.", [("no", ["\\bno\\b|not|different"]), ("whole differs", ["whole|size|bigger|smaller"])], 2, "No – a fraction depends on the size of the whole.", "", diff="H", obj="O1"),
            fr("m4u07s1a03", "* Advanced. 30 children; 12 walk to school. Fraction who do NOT walk?", 3, 5, "18/30.", "", diff="VH", obj="O1"),
        ],
        "more": [
            fr("m4u07s1m01", "2 equal parts, 1 shaded?", 1, 2, "", "", obj="O1"),
            fr("m4u07s1m02", "4 equal parts, 3 shaded?", 3, 4, "", "", obj="O1"),
            num("m4u07s1m03", "Denominator of 2/9?", 9, "", "", obj="O1"),
            fr("m4u07s1m04", "1 ÷ 5?", 1, 5, "", "", obj="O1"),
            num("m4u07s1m05", "How many thirds make a whole?", 3, "", "", obj="O1"),
            fr("m4u07s1m06", "10 equal parts, 1 shaded?", 1, 10, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 7.2 Fractions as operators
# =====================================================================================================
NOTES[(7, "7.2")] = L(
    H("Class trip",
      "There are **24 children** in a class. **⅓** go on the museum trip; **¾** have packed lunch.",
      "How many go on the trip? How many have packed lunch? Try it before you read on."),
    R("Dividing",
      "24 ÷ 3 = 8.",
      qq=num("m4u07s2t01", "24 ÷ 4?", 6, "", "6.")),
    I("Unit fractions of amounts",
      "To find a **unit fraction** (numerator 1) of an amount, **divide** by the denominator: ⅓ of 24 = 24 ÷ 3 = **8** children on the trip."),
    I("Non-unit fractions of amounts",
      "For ¾, find ¼ first, then **multiply** by 3: ¼ of 24 = 6, so ¾ of 24 = 6 × 3 = **18** children.",
      table=[["Fraction", "Divide by denominator", "Multiply by numerator", "Answer"], ["⅖ of 20", "20 ÷ 5 = 4", "4 × 2", "8"], ["⅚ of 30", "30 ÷ 6 = 5", "5 × 5", "25"], ["⅜ of 40", "40 ÷ 8 = 5", "5 × 3", "15"]]),
    Y("Unit",
      num("m4u07s2t02", "⅕ of 35?", 7, "35 ÷ 5.", "7.")),
    M("How do I find a fraction of an amount?",
      "Divide the amount by the denominator.",
      "Multiply by the numerator.",
      "Check: the answer should be less than the amount (for fractions under 1).",
      "Include units."),
    W("Unit fraction",
      "¼ of 48 m.",
      [("48 ÷ 4", "")],
      "12 m"),
    W("Non-unit",
      "⅔ of 27.",
      [("27 ÷ 3 = 9", ""), ("9 × 2", "")],
      "18"),
    W("Money",
      "¾ of $60.",
      [("60 ÷ 4 = 15", ""), ("15 × 3", "")],
      "$45"),
    W("Time",
      "½ of an hour.",
      [("60 ÷ 2", "")],
      "30 minutes"),
    Y("Non-unit",
      num("m4u07s2t03", "⅗ of 25?", 15, "25 ÷ 5 × 3.", "15.")),
    ER("Dividing by the numerator",
       "¾ of 24",
       ["24 ÷ 3 = 8"],
       0,
       "Divide by the denominator (4) first: 6, then × 3 = 18.",
       [("18", "")],
       "Find the first wrong line.", id="m4u07s2t04"),
    X("Dividing by the numerator",
      "Divide by the bottom, multiply by the top."),
    T("Real life",
      "Sales ('⅓ off'), recipes and sharing prizes use fractions of amounts."),
    K("What to remember",
      "Unit fraction: ÷ denominator.",
      "Non-unit: ÷ denominator, × numerator.",
      "Check the answer makes sense."),
    stops=[
        (0, num("m4u07s2k01", "There are 24 children in a class. 1/3 of them go on a trip. How many children go on the trip?", 8, "Share 24 into 3 equal groups.", "24 ÷ 3 = 8.", errs=[(16, "That is how many children stay at school."), (72, "That is 24 × 3. One third is smaller than the whole class.")])),
        (4, num("m4u07s2k02", "¾ of 24?", 18, "", "")),
        (9, num("m4u07s2k03", "⅔ of 27?", 18, "", "")),
        (14, num("m4u07s2k04", "Quick check: ¾ of $60?", 45, "", "")),
    ],
    practice={
        "req": [
            num("m4u07s2r01", "½ of 18?", 9, "", "", obj="O2"),
            num("m4u07s2r02", "⅓ of 21?", 7, "", "", obj="O2"),
            num("m4u07s2r03", "¼ of 32?", 8, "", "", obj="O2"),
            num("m4u07s2r04", "⅒ of 70?", 7, "", "", obj="O2"),
            num("m4u07s2r05", "⅔ of 15?", 10, "", "", obj="O2"),
            num("m4u07s2r06", "¾ of 20?", 15, "", "", obj="O2"),
            num("m4u07s2r07", "⅖ of 10?", 4, "", "", obj="O2"),
            num("m4u07s2r08", "¼ of 100?", 25, "", "", obj="O2"),
        ],
        "prac": [
            num("m4u07s2p01", "⅚ of 36?", 30, "", "", obj="O2"),
            num("m4u07s2p02", "⅞ of 40?", 35, "", "", obj="O2"),
            num("m4u07s2p03", "A $80 coat has ¼ off. How much off ($)?", 20, "", "", obj="O2"),
            explain("m4u07s2p04", "Explain how to find ⅗ of 45.", [("÷ 5 = 9", ["9|divide|÷ ?5"]), ("× 3 = 27", ["27"])], 2, "45 ÷ 5 = 9, then 9 × 3 = 27.", "", obj="O2"),
            num("m4u07s2p05", "Minutes in ¾ of an hour?", 45, "", "", obj="O2"),
            num("m4u07s2p06", "A 32-page book; Sam read ⅝. Pages read?", 20, "", "", obj="O2"),
            mcq("m4u07s2p07", "Bigger: ⅓ of 30 or ¼ of 36?", [("⅓ of 30 (10)", True, ""), ("¼ of 36 (9)", False, "")], "", "", obj="O2"),
            num("m4u07s2p08", "Cm in ½ of a metre?", 50, "", "", obj="O2"),
        ],
        "adv": [
            num("m4u07s2a01", "* Advanced. ¼ of a number is 9. The number?", 36, "", "", diff="H", obj="O2"),
            num("m4u07s2a02", "* Advanced. ⅔ of a number is 14. The number?", 21, "⅓ is 7.", "", diff="VH", obj="O2"),
            explain("m4u07s2a03", "* Advanced. Which is more: ⅗ of 50 or ¾ of 40? Show working.", [("30 both / equal", ["30|same|equal"])], 1, "⅗ of 50 = 30 and ¾ of 40 = 30 – they are equal.", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m4u07s2m01", "½ of 10?", 5, "", "", obj="O2"),
            num("m4u07s2m02", "⅓ of 12?", 4, "", "", obj="O2"),
            num("m4u07s2m03", "¼ of 20?", 5, "", "", obj="O2"),
            num("m4u07s2m04", "⅕ of 50?", 10, "", "", obj="O2"),
            num("m4u07s2m05", "¾ of 8?", 6, "", "", obj="O2"),
            num("m4u07s2m06", "⅔ of 9?", 6, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026): bar models for fractions of amounts ----
from maths_notes_v4.pic_primary import hand, BARS, S
from maths_notes_v4.kit4 import frac_of
hand(NOTES, {
    "s2p01": frac_of(5, 6, 36), "s2p03": frac_of(1, 4, "$80"), "s2p05": frac_of(3, 4, "60 minutes"), "s2p06": frac_of(5, 8, "32 pages"),
    "s2p08": frac_of(1, 2, "100 cm"),
    "s2a01": BARS([{"label": "", "segs": [S("9", 1, 1), S("", 1), S("", 1), S("", 1)], "total": "?"}]),
    "s2a02": BARS([{"label": "", "segs": [S("", 1, 1), S("", 1, 1), S("", 1)], "total": "?"}], note="2 parts = 14"),
    "s1a03": BARS([{"label": "", "segs": [S("walk 12", 12, 1), S("?", 18)], "total": "30 children"}]),
    "s1p08": {"kind": "pie", "labels": ["", "", "", ""], "values": [1, 1, 1, 1]},
})


# ---- show your working (Dec 2026): a multi-step practice question asks for the working ----
from maths_notes_v4.kit4 import add_figs, steps
_fig = lambda i: next(q.get("fig") for les in NOTES.values() for l in les["practice"].values() for q in l if q["id"] == i)
add_figs(NOTES, {"m4u07s2p06": steps("m4u07s2p06", "A book has 32 pages. Sam has read ⅝ of it. How many pages has he read? Show your working.", 20, [[4, 20]],
    ["32 ÷ 8 = 4", "4 × 5 = 20"], "Divide by the denominator, then multiply by the numerator.", "⅛ of 32 is 4, so ⅝ is 5 × 4 = 20 pages.",
    traps=[(4, "4 pages is ⅛. Sam read 5 eighths."), (12, "12 is what is left to read (⅜).")], unit="", diff="M", obj="O2", fig=_fig("m4u07s2p06"))})
