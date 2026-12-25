# -*- coding: utf-8 -*-
"""Stage 9 · Unit 9 Sequences and functions – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex, machine, tiles
from maths_notes_v4.s9_common import ex

NOTES = {}


def seq(id, prompt, terms, hint, reason, **kw):
    s = ", ".join(str(t) for t in terms)
    rx = r"/^\s*" + r"\s*[,; ]\s*".join(str(t).replace("-", "[-−]").replace(".", r"\.") for t in terms) + r"\s*$/"
    return short(id, prompt + " Separate them with commas.", [s, rx], hint, reason, skill="Application", **kw)


# =====================================================================================================
# 9.1 Generating sequences
# =====================================================================================================
NOTES[(9, "9.1")] = L(
    H("Stacking cans",
      "A shop stacks cans in rows: the top row has 1 can, and each row below has one more can than the row above. The running totals are 1, 3, 6, 10, 15, …",
      "How are the totals growing? Is it the same amount each time? Try to find the next two totals before you read on."),
    R("Term-to-term rules",
      "5, 9, 13, 17 … : add 4 each time.",
      qq=num("m9u09s1t01", "Next term of 40, 33, 26, 19, …?", 12, "Subtract 7.", "12.")),
    I("Linear and non-linear sequences",
      "In a **linear** sequence the terms change by the **same amount** each time: 1½, 4, 6½, 9, … (add 2½).",
      "In a **non-linear** sequence the change is different each time. Look at the **differences** between terms:",
      table=[["Sequence", "1", "3", "6", "10", "15"], ["1st differences", "", "2", "3", "4", "5"], ["2nd differences", "", "", "1", "1", "1"]],
      then=["The cans' differences go up by 1 each time, so the next totals are 15 + 6 = **21** and 21 + 7 = **28**. When the second differences are constant, the sequence is **quadratic**."]),
    I("Rules with operations",
      "Term-to-term rules can multiply or use powers too: 'multiply by 3' gives 2, 6, 18, 54, …; 'square the term then subtract 1' from 2 gives 2, 3, 8, 63, …",
      "Always use the **previous** term each time."),
    Y("Non-linear",
      num("m9u09s1t02", "Next term of 2, 5, 10, 17, 26, …?", 37, "Differences 3, 5, 7, 9, …", "37.")),
    M("How do I continue or describe a sequence?",
      "Find the differences between consecutive terms.",
      "Same difference → linear; changing differences → non-linear.",
      "For non-linear, look at second differences or a multiplying rule.",
      "Use the pattern to find the next terms; check one more step."),
    W("Fractional step",
      "First term 3, rule 'add ¾'. First four terms.",
      [("3, 3¾, 4½, 5¼", "")],
      "3, 3¾, 4½, 5¼"),
    W("Decreasing differences",
      "Next term: 50, 41, 33, 26, 20, …",
      [("differences −9, −8, −7, −6", ""), ("next −5: 15", "")],
      "15"),
    W("Multiplying rule",
      "First term 80, rule 'multiply by 0.5'.",
      [("80, 40, 20, 10, 5", "")],
      "80, 40, 20, 10, 5"),
    W("Two-step rule",
      "First term 1, rule 'double then add 3'.",
      [("1 → 5 → 13 → 29", "")],
      "1, 5, 13, 29"),
    Y("Rule",
      seq("m9u09s1t03", "First term 4, rule 'multiply by 2 then subtract 3'. First four terms?", [4, 5, 7, 11], "", "4, 5, 7, 11.")),
    ER("Used the first term every time",
       "First term 2, rule 'square the term'.",
       ["2, 4, 4, 4"],
       0,
       "Each term comes from the PREVIOUS term: 2, 4, 16, 256.",
       [("2, 4, 16, 256", "")],
       "Find the first wrong line.", id="m9u09s1t04"),
    X("Applying the rule to the first term only",
      "Term-to-term rules use the previous term each time."),
    T("Real life",
      "Savings with interest, cell division and stacking patterns form non-linear sequences."),
    K("What to remember",
      "Linear: constant difference.",
      "Non-linear: changing differences or multiplying.",
      "Constant second differences → quadratic.",
      "Rules act on the previous term."),
    stops=[
        (0, seq("m9u09s1k01", "Bowling pins stand in a triangle: 1 pin in the first row, then 2, then 3, and so on. The running totals are 1, 3, 6, 10, 15. What are the next two totals?", [21, 28], "Look at the steps: + 2, + 3, + 4, + 5.", "15 + 6 = 21 and 21 + 7 = 28.", mis=[[["20, 25"], "The step grows by 1 each time."]])),
        (4, mcq("m9u09s1k02", "1½, 4, 6½, 9 is …", [("linear", True, ""), ("non-linear", False, "")], "", "")),
        (9, num("m9u09s1k03", "Next term of 50, 41, 33, 26, 20?", 15, "", "")),
        (14, mcq("m9u09s1k04", "Quick check: 3, 6, 12, 24 is …", [("non-linear (× 2)", True, ""), ("linear", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m9u09s1r01", "Next: 7, 11, 15, 19?", 23, "", "", obj="O1"),
            num("m9u09s1r02", "Next: 2.5, 3.1, 3.7, 4.3?", 4.9, "", "", obj="O1"),
            num("m9u09s1r03", "Next: 1, 4, 9, 16, 25?", 36, "", "", obj="O1"),
            num("m9u09s1r04", "Next: 3, 4, 7, 12, 19?", 28, "", "", obj="O1"),
            num("m9u09s1r05", "Next: 5, 15, 45, 135?", 405, "", "", obj="O1"),
            mcq("m9u09s1r06", "Linear?", [("−4, −1, 2, 5", True, ""), ("1, 2, 4, 8", False, "")], "", "", obj="O1"),
            seq("m9u09s1r07", "First term 10, 'subtract 1.5'. First four terms?", [10, 8.5, 7, 5.5], "", "", obj="O1"),
            num("m9u09s1r08", "Next: 100, 90, 81, 73, 66?", 60, "", "", obj="O1"),
        ],
        "prac": [
            seq("m9u09s1p01", "First term 2, 'multiply by 3 then subtract 1'. First four terms?", [2, 5, 14, 41], "", "", obj="O1"),
            num("m9u09s1p02", "Next: 0, 3, 8, 15, 24?", 35, "", "", obj="O1"),
            num("m9u09s1p03", "Next: 64, 32, 16, 8?", 4, "", "", obj="O1"),
            explain("m9u09s1p04", "Explain how to tell whether 4, 7, 12, 19, 28 is linear.", [("differences 3, 5, 7, 9", ["3, ?5|differences"]), ("not constant → non-linear", ["not.*same|non-linear|change"])], 2, "The differences are 3, 5, 7, 9 – not constant – so it is non-linear (second differences 2: quadratic).", "", obj="O1"),
            num("m9u09s1p05", "A sequence has first term a and rule 'add 6'. Fourth term is 31. a?", 13, "", "", obj="O1"),
            num("m9u09s1p06", "Second differences of 2, 6, 12, 20, 30?", 2, "", "", obj="O1"),
            num("m9u09s1p07", "Next: 1, 1, 2, 3, 5, 8 (add the two before)?", 13, "", "", obj="O1"),
            seq("m9u09s1p08", "First term 1, 'square it then add 1'. First four terms?", [1, 2, 5, 26], "", "", obj="O1"),
        ],
        "adv": [
            num("m9u09s1a01", "* Advanced. The 10th total in the cans pattern (1, 3, 6, 10, …)?", 55, "", "", diff="H", obj="O1"),
            num("m9u09s1a02", "* Advanced. 'Multiply by r' gives 6, 9, 13.5, … Find r.", 1.5, "", "", diff="H", obj="O1"),
            explain("m9u09s1a03", "* Advanced. Can a term-to-term rule 'multiply by 2' give a linear sequence? Explain.", [("only if first term 0", ["0|zero"]), ("otherwise no", ["\\bno\\b|not|differences double"])], 2, "Only if the first term is 0 (0, 0, 0 …); otherwise the differences double, so it is not linear.", "", diff="VH", obj="O1"),
        ],
        "more": [
            num("m9u09s1m01", "Next: 2, 4, 6, 8?", 10, "", "", obj="O1"),
            num("m9u09s1m02", "Next: 1, 3, 9, 27?", 81, "", "", obj="O1"),
            num("m9u09s1m03", "Next: 20, 17, 14?", 11, "", "", obj="O1"),
            num("m9u09s1m04", "Next: 1, 2, 4, 7, 11?", 16, "", "", obj="O1"),
            mcq("m9u09s1m05", "Linear?", [("0.5, 1, 1.5, 2", True, ""), ("1, 4, 9, 16", False, "")], "", "", obj="O1"),
            num("m9u09s1m06", "Next: 3, 6, 11, 18?", 27, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 9.2 Using the nth term
# =====================================================================================================
NOTES[(9, "9.2")] = L(
    H("Seats in a theatre",
      "Row 1 of a theatre has 18 seats, row 2 has 22, row 3 has 26, and so on.",
      "How many seats in row 40? You don't want to list 40 rows! Think about it before you read on."),
    R("Position-to-term rules",
      "nth term 3n − 1 → 2, 5, 8, …",
      qq=num("m9u09s2t01", "10th term of 5n + 2?", 52, "", "52.")),
    I("Finding the nth term of a linear sequence",
      "The difference d tells you the multiple of n: **dn**. Then adjust: compare dn with the first term.",
      "Seats: 18, 22, 26 … difference 4 → 4n gives 4, 8, 12 – each is 14 less, so **nth term = 4n + 14**.",
      "Row 40: 4 × 40 + 14 = **174** seats."),
    I("Simple quadratic sequences",
      "Sequences based on **n²**: n² → 1, 4, 9, 16, 25, …",
      table=[["nth term", "Terms"], ["n² + 3", "4, 7, 12, 19, …"], ["n² − 1", "0, 3, 8, 15, …"], ["2n²", "2, 8, 18, 32, …"]],
      then=["To spot one, compare the sequence with 1, 4, 9, 16, … and see what has been added or multiplied."]),
    Y("Linear",
      ex("m9u09s2t02", "nth term of 7, 10, 13, 16, …?", "3n + 4", "", "3n + 4.", v="n")),
    M("How do I find and use the nth term?",
      "Find the common difference d → start with dn.",
      "Compare dn with the sequence and add or subtract the difference.",
      "For quadratic-looking sequences, compare with n².",
      "Check with a term; substitute n to find any term."),
    W("Decreasing",
      "nth term of 40, 37, 34, 31, …",
      [("d = −3 → −3n: −3, −6, −9", ""), ("add 43", "")],
      "43 − 3n"),
    W("Is it in the sequence?",
      "Is 100 in the sequence 4n + 14?",
      [("4n + 14 = 100 → 4n = 86", ""), ("n = 21.5 – not whole", "")],
      "no"),
    W("Quadratic",
      "nth term of 3, 6, 11, 18, 27, …",
      [("compare with n²: 1, 4, 9, 16, 25", ""), ("each is 2 more", "")],
      "n² + 2"),
    W("Which term?",
      "Which term of 5n − 3 is 97?",
      [("5n − 3 = 97", ""), ("n = 20", "")],
      "20th"),
    Y("Quadratic",
      ex("m9u09s2t03", "nth term of 0, 3, 8, 15, 24, …?", "n^2 - 1", "Compare with n².", "n² − 1.", v="n")),
    ER("Used the difference as the constant",
       "nth term of 5, 8, 11, 14.",
       ["difference 3", "nth term n + 3"],
       1,
       "The difference is the multiple of n: 3n, then +2 → 3n + 2.",
       [("3n gives 3, 6, 9", ""), ("nth term 3n + 2", "")],
       "Find the first wrong line.", id="m9u09s2t04"),
    X("Writing n + d",
      "The difference multiplies n."),
    T("Real life",
      "Planners use nth terms to find seats in row n, tiles in pattern n or payments in month n."),
    K("What to remember",
      "Linear: dn + adjustment.",
      "Check with the first term.",
      "Quadratic: compare with n².",
      "Solve nth term = value to test membership."),
    stops=[
        (0, num("m9u09s2k01", "In a cinema, row 1 has 18 seats, row 2 has 22 and row 3 has 26. The pattern goes on in the same way. How many seats are in row 40?", 174, "How many steps are there from row 1 to row 40?", "18 + 39 × 4 = 174.", errs=[(178, "That is 18 + 40 × 4. From row 1 to row 40 there are 39 steps.")])),
        (4, ex("m9u09s2k02", "nth term of 18, 22, 26?", "4n + 14", "How much do you add each time? Compare with that times table.", "Add 4 each time. 4, 8, 12 are all 14 too small: 4n + 14.", v="n")),
        (9, seq("m9u09s2k03", "First four terms of n² + 3?", [4, 7, 12, 19], "Put in n = 1, 2, 3 and 4.", "1 + 3, 4 + 3, 9 + 3 and 16 + 3: 4, 7, 12, 19.")),
        (14, num("m9u09s2k04", "Quick check: which term of 2n + 1 is 41?", 20, "", "")),
    ],
    practice={
        "req": [
            ex("m9u09s2r01", "nth term: 6, 11, 16, 21?", "5n + 1", "", "", v="n", obj="O2"),
            ex("m9u09s2r02", "nth term: 2, 9, 16, 23?", "7n - 5", "", "", v="n", obj="O2"),
            ex("m9u09s2r03", "nth term: 20, 18, 16, 14?", "22 - 2n", "", "", v="n", obj="O2"),
            num("m9u09s2r04", "50th term of 3n − 7?", 143, "", "", obj="O2"),
            seq("m9u09s2r05", "First three terms of n² + 5?", [6, 9, 14], "", "", obj="O2"),
            ex("m9u09s2r06", "nth term: 2, 5, 10, 17?", "n^2 + 1", "", "", v="n", obj="O2"),
            num("m9u09s2r07", "Which term of 6n − 4 is 122?", 21, "", "", obj="O2"),
            mcq("m9u09s2r08", "Is 50 in 4n + 2?", [("Yes (n = 12)", True, ""), ("No", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            ex("m9u09s2p01", "nth term: 1.5, 2, 2.5, 3?", "0.5n + 1", "", "", v="n", obj="O2"),
            ex("m9u09s2p02", "nth term: 3, 12, 27, 48?", "3n^2", "", "", v="n", obj="O2"),
            ex("m9u09s2p03", "nth term: −1, 2, 7, 14?", "n^2 - 2", "", "", v="n", obj="O2"),
            explain("m9u09s2p04", "Is 200 a term of 7n + 3? Explain.", [("7n = 197", ["197"]), ("not whole / no", ["not|\\bno\\b|28\\."])], 2, "7n + 3 = 200 → n = 197/7 ≈ 28.1, not a whole number, so no.", "", obj="O2"),
            num("m9u09s2p05", "First term of 7n + 3 greater than 100?", 101, "n = 14.", "", obj="O2"),
            ex("m9u09s2p06", "Tiles: pattern n uses 5, 9, 13, 17 tiles. nth term?", "4n + 1", "", "", v="n", obj="O2"),
            num("m9u09s2p07", "Sequences 3n + 1 and 5n − 7 share which term value (same n)?", 13, "3n + 1 = 5n − 7 → n = 4.", "", obj="O2"),
            ex("m9u09s2p08", "nth term: 5, 8, 13, 20, 29?", "n^2 + 4", "", "", v="n", obj="O2"),
        ],
        "adv": [
            ex("m9u09s2a01", "* Advanced. nth term: 2, 6, 12, 20, 30?", "n^2 + n", "Compare with n²: extra 1, 2, 3, 4, 5.", "", v="n", diff="VH", obj="O2"),
            num("m9u09s2a02", "* Advanced. How many terms of 4n + 14 are less than 200?", 46, "4n + 14 < 200 → n < 46.5.", "", diff="H", obj="O2"),
            explain("m9u09s2a03", "* Advanced. Explain why every term of 6n + 3 is a multiple of 3.", [("3(2n + 1)", ["3\\(2n ?\\+ ?1\\)|factor|divisible"])], 1, "6n + 3 = 3(2n + 1), which is 3 times a whole number.", "", diff="H", obj="O2"),
        ],
        "more": [
            ex("m9u09s2m01", "nth term: 3, 6, 9?", "3n", "", "", v="n", obj="O2"),
            ex("m9u09s2m02", "nth term: 4, 6, 8?", "2n + 2", "", "", v="n", obj="O2"),
            num("m9u09s2m03", "10th term of n²?", 100, "", "", obj="O2"),
            num("m9u09s2m04", "5th term of 10 − n?", 5, "", "", obj="O2"),
            ex("m9u09s2m05", "nth term: 2, 5, 8?", "3n - 1", "", "", v="n", obj="O2"),
            ex("m9u09s2m06", "nth term: 1, 4, 9?", "n^2", "", "", v="n", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 9.3 Representing functions
# =====================================================================================================
NOTES[(9, "9.3")] = L(
    H("Area machine",
      "A tiling app takes the side of a square tile x cm, **squares it** and then **adds 4** cm² for the grout.",
      "If the output is 85, what was the input? Think about it before you read on."),
    R("Function machines",
      "x → × 3 → + 1 → y means y = 3x + 1.",
      qq=num("m9u09s3t01", "Input 5 into × 3 → + 1. Output?", 16, "", "16.")),
    I("Machines with indices",
      "A function machine can include powers: x → **square** → **+ 4** → y.",
      table=[["x", "0", "1", "2", "3", "−3"], ["y = x² + 4", "4", "5", "8", "13", "13"]],
      then=["As an equation: **y = x² + 4**. Notice 3 and −3 give the same output."],
      fig=machine("square", "+ 4", inp="x", out="y")),
    I("Working backwards",
      "Use the **inverse** operations in reverse order: − 4, then square root.",
      "Output 85: 85 − 4 = 81, √81 = 9 (or −9 if negative inputs are allowed).",
      "Order matters: 'square then × 2' gives y = 2x²; '× 2 then square' gives y = (2x)² = 4x²."),
    Y("Equation",
      ex("m9u09s3t02", "Write the function x → × 2 → cube → y as an equation (y = …).", "(2x)^3", "", "y = (2x)³ = 8x³.", lhs="y")),
    M("How do I represent functions?",
      "Follow the machine's steps in order to make a table of values.",
      "Write the equation, using brackets to keep the order.",
      "Draw a mapping diagram if needed (inputs → outputs).",
      "Reverse with inverse operations to find an input."),
    W("Table",
      "y = 3x² − 1 for x = −2, 0, 2.",
      [("x = −2: 3 × 4 − 1 = 11", ""), ("x = 0: −1", ""), ("x = 2: 11", "")],
      "11, −1, 11"),
    W("Equation from machine",
      "x → + 1 → square → y.",
      [("y = (x + 1)²", "brackets: add first")],
      "y = (x + 1)²"),
    W("Input from output",
      "y = x³ − 5. Output 59. Input?",
      [("59 + 5 = 64", ""), ("∛64 = 4", "")],
      "4"),
    W("Words",
      "A function 'halve x then square'.",
      [("y = (x/2)² = x²/4", "")],
      "y = x²/4"),
    Y("Backwards",
      num("m9u09s3t03", "x → square → × 3 → y. Output 48 (x positive). Input?", 4, "48 ÷ 3 = 16, √16.", "4.")),
    ER("Lost the brackets",
       "Write x → + 3 → square as an equation.",
       ["y = x + 3²"],
       0,
       "Squaring applies to the whole x + 3: y = (x + 3)².",
       [("y = (x + 3)²", "")],
       "Find the first wrong line.", id="m9u09s3t04"),
    X("Missing brackets in the equation",
      "Brackets keep the machine's order."),
    T("Real life",
      "Spreadsheets and calculators are function machines; area and volume formulae use powers."),
    K("What to remember",
      "Follow the steps in order.",
      "Brackets show order in equations.",
      "Inverse operations in reverse order.",
      "Squares: two inputs can give the same output."),
    stops=[
        (0, num("m9u09s3k01", "An app squares the side x of a tile, in centimetres, then adds 4. The output is 85. What was the input x? Give the positive answer.", 9, "Work backwards: which step do you undo first?", "85 − 4 = 81, and √81 = 9.", errs=[(40.5, "That is 81 ÷ 2. Undo “squared” with a square root.")])),
        (4, num("m9u09s3k02", "y = x² + 4 at x = −3?", 13, "", "")),
        (9, mcq("m9u09s3k03", "'× 2 then square' is …", [("y = 4x²", True, ""), ("y = 2x²", False, "")], "", "")),
        (14, num("m9u09s3k04", "Quick check: y = x³ at x = −2?", -8, "", "")),
    ],
    practice={
        "req": [
            num("m9u09s3r01", "y = x² − 3 at x = 5?", 22, "", "", obj="O3"),
            num("m9u09s3r02", "y = 2x² at x = −3?", 18, "", "", obj="O3"),
            num("m9u09s3r03", "y = (x − 1)² at x = 4?", 9, "", "", obj="O3"),
            num("m9u09s3r04", "y = x³ + 1 at x = 2?", 9, "", "", obj="O3"),
            ex("m9u09s3r05", "x → square → + 7. Equation y = ?", "x^2 + 7", "", "", obj="O3", lhs="y"),
            ex("m9u09s3r06", "x → − 2 → square. Equation y = ?", "(x - 2)^2", "", "", obj="O3", lhs="y"),
            num("m9u09s3r07", "y = x² + 4. Output 29, x positive?", 5, "", "", obj="O3"),
            num("m9u09s3r08", "y = x³. Output 125?", 5, "", "", obj="O3"),
        ],
        "prac": [
            num("m9u09s3p01", "y = 5x² − 2 at x = 0.4?", -1.2, "", "", obj="O3"),
            ex("m9u09s3p02", "x → × 3 → square → − 1. Equation y = ?", "(3x)^2 - 1", "", "", obj="O3", lhs="y"),
            num("m9u09s3p03", "y = (x + 2)². Output 49, x positive?", 5, "", "", obj="O3"),
            explain("m9u09s3p04", "Explain why y = x² can't be reversed to give one single input for output 16.", [("4 and −4", ["4.*[-−]4|[-−]4|negative|two"])], 1, "Both 4 and −4 square to 16, so there are two possible inputs.", "", obj="O3"),
            num("m9u09s3p05", "y = 2x³ − 6. Output 48. x?", 3, "", "", obj="O3"),
            mcq("m9u09s3p06", "Which machine gives y = 3x² + 1?", [("square → × 3 → + 1", True, ""), ("× 3 → square → + 1", False, "")], "", "", obj="O3"),
            num("m9u09s3p07", "y = x²/4 at x = 10?", 25, "", "", obj="O3"),
            num("m9u09s3p08", "How many inputs give output 0 for y = x² − 9?", 2, "±3.", "", obj="O3"),
        ],
        "adv": [
            num("m9u09s3a01", "* Advanced. y = x² + 4 and y = 5x have the same output for which positive integer x other than 1?", 4, "x² − 5x + 4 = 0.", "", diff="VH", obj="O3"),
            ex("m9u09s3a02", "* Advanced. Write the inverse of y = x³ + 2 (x = …) in terms of y.", "∛(y - 2)", "", "", v="y", diff="VH", obj="O3"),
            num("m9u09s3a03", "* Advanced. y = (x − 3)² has its smallest output when x = ?", 3, "", "", diff="H", obj="O3"),
        ],
        "more": [
            num("m9u09s3m01", "y = x² at x = 6?", 36, "", "", obj="O3"),
            num("m9u09s3m02", "y = x² + 1 at x = −2?", 5, "", "", obj="O3"),
            num("m9u09s3m03", "y = x³ at x = 3?", 27, "", "", obj="O3"),
            ex("m9u09s3m04", "x → square → − 1. y = ?", "x^2 - 1", "", "", obj="O3", lhs="y"),
            num("m9u09s3m05", "y = x². Output 81, x positive?", 9, "", "", obj="O3"),
            num("m9u09s3m06", "y = 2x² at x = 1?", 2, "", "", obj="O3"),
        ],
    },
)
NOTES[(9, "9.3")]["practice"]["adv"][1] = mcq("m9u09s3a02", "* Advanced. The inverse of y = x³ + 2 is …", [("x = ∛(y − 2)", True, ""), ("x = ∛y − 2", False, ""), ("x = (y − 2)³", False, "")], "", "", diff="VH", obj="O3")

# ---- question pictures (Dec 2026): the terms in a row with empty boxes for the differences (the learner finds them), n above
# the terms for nth-term questions, and function machines for formulas (run forwards; reversed by the learner) ----
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
from maths_notes_v4.s8_u02 import MACH


def DIFFS(terms, nrow=False, ask=True):
    t = [x.strip() for x in terms]
    rows = ([{"label": "n", "segs": [{"t": str(i + 1), "w": 1, "c": 2} for i in range(len(t))]}] if nrow else []) + [{"label": "term", "segs": [{"t": x, "w": 1} for x in t] + ([{"t": "?", "w": 1, "c": 1}] if ask else [])}]
    rows.append({"label": "difference", "segs": [{"t": "", "w": 0.5, "fill": "#fff"}] + [{"t": "?", "w": 1, "fill": "#fff"} for _ in range(len(t) - 1)]})
    return {"kind": "bars", "rows": rows}


def OPS(e):
    e = e.replace(" ", "")
    m = _re.fullmatch(r"(\d*)x([²³])(?:([+−])(\d+))?", e)
    if m: return ["square" if m[2] == "²" else "cube"] + ([f"× {m[1]}"] if m[1] else []) + ([f"{m[3]} {m[4]}"] if m[3] else [])
    m = _re.fullmatch(r"\(x([+−])(\d+)\)([²³])", e)
    if m: return [f"{m[1]} {m[2]}", "square" if m[3] == "²" else "cube"]
    m = _re.fullmatch(r"x²/(\d+)", e)
    if m: return ["square", f"÷ {m[1]}"]
    m = _re.fullmatch(r"(\d+)n([+−])(\d+)", e)
    if m: return [f"× {m[1]}", f"{m[2]} {m[3]}"]
    return None


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^Next: ([−\d., ]+?)(?: \(add the two before\))?\?$", p)
    if m: return DIFFS(m[1].split(", "))
    m = _re.match(r"^nth term: ([−\d., ]+)\?$", p)
    if m: return DIFFS(m[1].split(", "), nrow=True, ask=False)
    m = _re.match(r"^Second differences of ([\d, ]+)\?$", p)
    if m: return DIFFS(m[1].split(", "), ask=False)
    m = _re.match(r"^y = (.+) at x = (−?[\d.]+)\?$", p)
    if m and OPS(m[1]): return MACH(m[2], OPS(m[1]), "y")
    m = _re.match(r"^y = (.+)\. Output (\d+)(?:, x positive)?\?$", p) or _re.match(r"^y = (.+)\. Output (\d+)\. x\?$", p)
    if m and OPS(m[1]): return MACH("x", OPS(m[1]), m[2])
    m = _re.match(r"^x → (.+?)\. (?:Equation )?y = \?$", p)
    if m:
        ops = [o.strip().replace("square", "square") for o in m[1].split("→")]
        return MACH("x", ops, "y")
    m = _re.match(r"^(\d+)(?:th)? term of (.+?)\?$", p) or _re.match(r"^(\d+)th term of (.+)\?$", p)
    if m:
        e = m[2].replace(" ", ""); ops = OPS(e) or ({"n²": ["square"], "10−n": ["× −1", "+ 10"]}.get(e))
        if ops: return MACH(m[1], ops, "?")
    m = _re.match(r"^Which term of (.+) is (\d+)\?$", p)
    if m and OPS(m[1]): return MACH("n", OPS(m[1]), m[2])
    m = _re.match(r"^First three terms of (n² \+ \d+)\?", p)
    if m: return MACH("n = 1, 2, 3", ["square", "+ " + m[1].split("+ ")[1]], "?")
    m = _re.match(r"^First term (\d+), '(.+)'\. First four terms\?", p)
    if m:
        ops = {"subtract 1.5": ["− 1.5"], "multiply by 3 then subtract 1": ["× 3", "− 1"], "square it then add 1": ["square", "+ 1"]}.get(m[2])
        if ops: return MACH(m[1], ops, "next term")
    return None


add_figs(NOTES, {
    "m9u09s2p06": {"kind": "bars", "rows": [{"label": f"pattern {i}", "segs": [{"t": "", "w": 0.5}] * k} for i, k in ((1, 5), (2, 9), (3, 13))]},
    "m9u09s1a01": DIFFS(["1", "3", "6", "10"]), "m9u09s1p05": {"kind": "bars", "rows": [{"label": "", "segs": [{"t": "a", "w": 1.5}, {"t": "+ 6", "w": 1, "c": 1}, {"t": "+ 6", "w": 1, "c": 1}, {"t": "+ 6", "w": 1, "c": 1}], "total": "31"}]},
    "m9u09s2p05": MACH("n", ["× 7", "+ 3"], "> 100"), "m9u09s2a02": MACH("n", ["× 4", "+ 14"], "< 200"), "m9u09s2p04": MACH("n", ["× 7", "+ 3"], "200?"),
})
auto_figs(NOTES, _pic)


def _xops(e):
    """'5x + 10' / '3(x − 8) + 1' → machine steps"""
    e = e.replace(" ", "")
    m = _re.fullmatch(r"(\d+)x([+−])(\d+)", e)
    if m: return [f"× {m[1]}", f"{m[2]} {m[3]}"]
    m = _re.fullmatch(r"(\d+)\(x([+−])(\d+)\)([+−])(\d+)", e)
    if m: return [f"{m[2]} {m[3]}", f"× {m[1]}", f"{m[4]} {m[5]}"]
    return None


def _tpic(q):
    p = q["prompt"]
    m = _re.search(r"function is x → (.+?)\. Find the input that gives the output (\d+)", p)
    if m and _xops(m[1]): return MACH("?", _xops(m[1]), m[2])
    m = _re.search(r"function is x → (.+?)\. Find the output when the input is (\d+)", p)
    if m and _xops(m[1]): return MACH(m[2], _xops(m[1]), "?")
    m = _re.search(r"inverse of (?:the function )?x → (.+?)\.$", p) or _re.search(r"inverse of x → (.+?) in order", p)
    if m and _xops(m[1]): return MACH("x", _xops(m[1]), "y")
    m = _re.search(r"(?:nth term of|sequence starts|sequence) ([−\d]+(?:, [−\d]+){3,}), …", p)
    if m: return DIFFS(m[1].split(", "), nrow="nth" in p, ask="next" in p.lower() or "Find the next" in p)
    m = _re.search(r"machine does '(.+?)' then '(.+?)'", p)
    if m: return MACH("x", [m[1], m[2]], "?")
    m = _re.search(r"input of the function y = (.+?) when the output is (\d+)", p)
    if m and _xops(m[1]): return MACH("x", _xops(m[1]), m[2])
    m = _re.search(r"pattern n has n² \+ (\d+) squares\. How many squares are in pattern (\d+)", p)
    if m: return MACH(m[2], ["square", f"+ {m[1]}"], "?")
    m = _re.search(r"Is (\d+) a term of the sequence (\d+)n \+ (\d+)", p)
    if m: return MACH("n", [f"× {m[2]}", f"+ {m[3]}"], f"{m[1]}?")
    return _pic(q)


test_pic = _tpic
