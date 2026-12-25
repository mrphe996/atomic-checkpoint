# -*- coding: utf-8 -*-
"""Stage 8 · Unit 9 Sequences and functions – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex, machine

NOTES = {}


def ex(id, prompt, ans, hint, reason, v="n", lhs=None, **kw):
    return expr(id, prompt, ans, hint, reason, vars=v, lhs=lhs, **kw)


# =====================================================================================================
# 9.1 Generating sequences
# =====================================================================================================
NOTES[(9, "9.1")] = L(
    H("Growing savings",
      "Ana saves **$5 more each week** than the week before, starting with $5. Ben **doubles** his savings each week, starting with $1.",
      "Write the first five weeks for each. Who saves more in week 5? In week 10? Try it before you read on."),
    R("Term-to-term rules",
      "Start 3, rule 'add 4': 3, 7, 11, 15, …",
      qq=num("m8u09s1t01", "First term 50, rule 'subtract 6'. Fourth term?", 32, "", "50, 44, 38, 32.")),
    I("Linear and non-linear",
      "A **linear** sequence goes up (or down) by the **same amount** each time: Ana 5, 10, 15, 20, 25 (+5).",
      "A **non-linear** sequence does not: Ben 1, 2, 4, 8, 16 (× 2); square numbers 1, 4, 9, 16 (differences 3, 5, 7).",
      table=[["Rule", "Sequence", "Type"], ["+5", "5, 10, 15, 20", "linear"], ["× 2", "1, 2, 4, 8", "non-linear"], ["+ 1, + 2, + 3 …", "1, 2, 4, 7, 11", "non-linear"], ["× 3 − 1", "1, 2, 5, 14", "non-linear"]],
      then=["Week 10: Ana $50, Ben $512 – non-linear sequences can grow very fast."]),
    I("Position-to-term rules",
      "A **position-to-term** rule gives any term from its position n directly: term = 3 × position + 2 gives 5, 8, 11, … and the 50th term = 152.",
      "Two-step term-to-term rules also exist: start 2, rule '× 2 then + 1': 2, 5, 11, 23, …"),
    Y("Two-step rule",
      num("m8u09s1t02", "First term 3, rule '× 2 − 1'. Fourth term?", 17, "3, 5, 9, …", "17.", errs=[(9, "That is the third term.")])),
    M("How do I generate a sequence?",
      "Term-to-term: start with the first term and apply the rule repeatedly.",
      "Position-to-term: substitute n = 1, 2, 3, … into the rule.",
      "Check the differences: constant → linear; otherwise non-linear.",
      "For far-away terms use a position-to-term rule."),
    W("Two-step",
      "Start 4; rule 'halve and add 6'. First four terms.",
      [("4 → 2 + 6 = 8", ""), ("8 → 4 + 6 = 10", ""), ("10 → 5 + 6 = 11", "")],
      "4, 8, 10, 11"),
    W("Position-to-term",
      "Term = n² + 1. First four terms and the 10th.",
      [("n = 1, 2, 3, 4: 2, 5, 10, 17", ""), ("n = 10: 101", "")],
      "2, 5, 10, 17; 10th = 101"),
    W("Decreasing",
      "Start 200; rule '÷ 2'. When does the sequence first go below 10?",
      [("200, 100, 50, 25, 12.5, 6.25", ""), ("6th term", "")],
      "the 6th term (6.25)"),
    W("Linear or not?",
      "Is 2, 6, 12, 20, 30 linear?",
      [("differences: 4, 6, 8, 10", "not constant"), ("non-linear", "")],
      "non-linear"),
    Y("Position",
      num("m8u09s1t03", "Term = 4n − 3. Find the 25th term.", 97, "", "97.")),
    ER("Applying a rule to the position",
       "Start 5; term-to-term rule '× 3'. Third term?",
       ["third term = 3 × 3 = 9"],
       0,
       "A term-to-term rule is applied to the previous TERM, not the position: 5, 15, 45.",
       [("5 → 15 → 45", ""), ("third term = 45", "")],
       "Find the first wrong line.", id="m8u09s1t04"),
    X("Mixing the two rules",
      "Term-to-term uses the previous term; position-to-term uses n."),
    T("Real life",
      "Doubling (non-linear) describes bacteria, viral videos and compound interest; adding (linear) describes steady savings."),
    K("What to remember",
      "Term-to-term rules use the previous term; position-to-term rules use n.",
      "Linear: constant difference; non-linear: not.",
      "Two-step rules combine operations.",
      "Use position-to-term rules for far terms."),
    stops=[
        (0, num("m8u09s1k01", "Ben saves $1 in week 1. Each week he saves twice as much as the week before. How many dollars does he save in week 5?", 16, "Write down the amounts week by week.", "1, 2, 4, 8, 16: in week 5 he saves $16.", errs=[(31, "That is all five weeks together. How much is it in week 5 alone?"), (32, "That is week 6. Week 1 is $1.")])),
        (4, mcq("m8u09s1k02", "3, 6, 12, 24 is …", [("non-linear", True, ""), ("linear", False, "")], "", "")),
        (9, num("m8u09s1k03", "Term = 2n² . 3rd term?", 18, "", "18.")),
        (14, num("m8u09s1k04", "Quick check: start 1, rule '× 2 + 1'. 4th term?", 15, "1, 3, … Multiply by 2 and add 1 again for each new term.", "15.")),
    ],
    practice={
        "req": [
            num("m8u09s1r01", "Start 7, rule +9. 5th term?", 43, "", "43.", obj="O1"),
            num("m8u09s1r02", "Start 2, rule ×3. 4th term?", 54, "", "54.", obj="O1"),
            num("m8u09s1r03", "Term = 5n + 1. 10th term?", 51, "", "51.", obj="O1"),
            num("m8u09s1r04", "Term = n² − 2. 6th term?", 34, "", "34.", obj="O1"),
            mcq("m8u09s1r05", "Which is linear?", [("8, 5, 2, −1", True, ""), ("1, 3, 9, 27", False, "")], "", "", obj="O1"),
            num("m8u09s1r06", "Start 10, rule '× 2 − 5'. 3rd term?", 25, "10, 15, 25.", "25.", obj="O1"),
            num("m8u09s1r07", "Start 64, rule ÷ 4. 4th term?", 1, "", "1.", obj="O1"),
            mcq("m8u09s1r08", "Differences 2, 4, 6, 8 mean the sequence is …", [("non-linear", True, ""), ("linear", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            num("m8u09s1p01", "Term = 100 − 3n. First term below 0 is the ?th", 34, "100 − 3n < 0.", "34th (−2).", obj="O1"),
            num("m8u09s1p02", "Start 1, rule '+1, +2, +3, …'. 6th term?", 16, "1, 2, 4, 7, 11, 16.", "16.", obj="O1"),
            num("m8u09s1p03", "Term = n(n + 1). 7th term?", 56, "", "56.", obj="O1"),
            num("m8u09s1p04", "Start 3, rule '× 2'. First term over 1000 is the ?th", 10, "3, 6, …, 1536.", "10th.", obj="O1"),
            explain("m8u09s1p05", "Is 1, 4, 9, 16, 25 linear? Explain.", [("no", ["\\bno\\b|non"]), ("differences 3, 5, 7, 9 change", ["3, ?5|differen|change|not constant"])], 2, "No – the differences are 3, 5, 7, 9, which are not constant.", "", obj="O1"),
            num("m8u09s1p06", "Start −4, rule '× (−2)'. 4th term?", 32, "−4, 8, −16, 32.", "32.", obj="O1"),
            num("m8u09s1p07", "Term = 3n − 7. Which position gives 74?", 27, "", "27.", obj="O1"),
            mcq("m8u09s1p08", "Which term-to-term rule gives 2, 5, 11, 23?", [("× 2 + 1", True, ""), ("+ 3", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            num("m8u09s1a01", "* Advanced. Term = 2ⁿ. 10th term?", 1024, "", "1024.", diff="H", obj="O1"),
            num("m8u09s1a02", "* Advanced. Fibonacci-type: 1, 1, 2, 3, 5, … (add the two before). 10th term?", 55, "", "55.", diff="H", obj="O1"),
            explain("m8u09s1a03", "* Advanced. Ana +$5 per week (from $5), Ben × 2 (from $1). In which week does Ben first have more saved that week? Explain.", [("week 6", ["6|six"]), ("32 > 30", ["32|30"])], 2, "Week 6: Ana $30, Ben $32.", "", diff="VH", obj="O1"),
        ],
        "more": [
            num("m8u09s1m01", "Start 4, rule +6. 4th term?", 22, "", "22.", obj="O1"),
            num("m8u09s1m02", "Start 1, rule ×5. 3rd term?", 25, "", "25.", obj="O1"),
            num("m8u09s1m03", "Term = 7n. 8th term?", 56, "", "56.", obj="O1"),
            num("m8u09s1m04", "Term = n² + n. 3rd term?", 12, "", "12.", obj="O1"),
            mcq("m8u09s1m05", "Linear?", [("20, 17, 14, 11", True, ""), ("1, 2, 4, 8", False, "")], "", "", obj="O1"),
            num("m8u09s1m06", "Start 5, rule '× 2 − 3'. 3rd term?", 11, "5, 7, 11.", "11.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 9.2 Finding rules for sequences
# =====================================================================================================
NOTES[(9, "9.2")] = L(
    H("Fence panels",
      "A fence is built from posts and rails: 1 panel uses **4 posts' worth of wood**, 2 panels use **7**, 3 panels use **10**.",
      "How much wood for 10 panels? Can you write a rule? Try it before you read on."),
    R("Differences",
      "4, 7, 10, 13: differences +3.",
      qq=num("m8u09s2t01", "Next term of 6, 11, 16, 21?", 26, "", "26.")),
    I("From pattern to rule",
      "The differences tell you the multiplier: +3 each time → the rule contains **3 × position**. Then compare: 3 × 1 = 3, but the first term is 4, so add 1.",
      table=[["Position n", "1", "2", "3", "4"], ["3n", "3", "6", "9", "12"], ["term", "4", "7", "10", "13"]],
      then=["Rule: **term = 3n + 1**. 10 panels: 3 × 10 + 1 = **31**."]),
    I("Explaining with the diagram",
      "A good rule links to the pattern: each new panel adds 3 pieces, plus the 1 extra post at the start → 3n + 1.",
      "For non-linear patterns (like square arrangements) the rule may involve n²."),
    Y("Rule",
      ex("m8u09s2t02", "Find the position-to-term rule for 5, 9, 13, 17 (term = …).", "4n+1", "Difference 4.", "4n + 1.")),
    M("How do I find the rule from a pattern?",
      "Count the terms for patterns 1, 2, 3, 4.",
      "Find the difference d (if constant, the sequence is linear).",
      "Compare with d × n and add or subtract to fit.",
      "Check with another term; explain using the diagram."),
    W("Decreasing",
      "Rule for 20, 17, 14, 11.",
      [("difference −3 → −3n", ""), ("n = 1: −3; term 20 → add 23", ""), ("23 − 3n", "")],
      "term = 23 − 3n"),
    W("Matchstick squares",
      "1 square uses 4 matches, 2 squares in a row 7, 3 squares 10. Rule?",
      [("difference 3", "each new square adds 3 matches"), ("3n + 1", "")],
      "3n + 1"),
    W("Is a number in the sequence?",
      "Is 100 in 3n + 1?",
      [("3n + 1 = 100 → n = 33", "whole number"), ("yes – 33rd term", "")],
      "Yes"),
    W("Square pattern",
      "Dots in squares: 1, 4, 9, 16. Rule?",
      [("each pattern is n by n", ""), ("n²", "")],
      "n²"),
    Y("In the sequence?",
      mcq("m8u09s2t03", "Is 50 a term of 4n + 3?", [("No – n would be 11.75", True, ""), ("Yes", False, "")], "", "")),
    ER("Using the difference as the constant",
       "Rule for 7, 12, 17, 22.",
       ["the difference is 5", "rule: n + 5"],
       1,
       "The difference is the MULTIPLIER of n: 5n. Then 5 × 1 = 5, first term 7, so add 2: 5n + 2.",
       [("rule: 5n + 2", "")],
       "Find the first wrong line.", id="m8u09s2t04"),
    X("n + d instead of dn",
      "The difference multiplies n."),
    T("Explain with the picture",
      "Point to what stays the same (the constant) and what grows each time (the multiplier)."),
    K("What to remember",
      "Constant difference d → linear → term = dn + c.",
      "Find c by comparing with d × 1.",
      "Check with another term.",
      "Link the rule to the pattern."),
    stops=[
        (0, num("m8u09s2k01", "Before you go on: a fence with 1 panel needs 4 pieces of wood, one with 2 panels needs 7 and one with 3 panels needs 10. How many pieces do 10 panels need?", 31, "How many pieces does each new panel add?", "Each new panel adds 3 pieces. From 3 to 10 panels that is 7 × 3 = 21 more: 10 + 21 = 31 pieces.", errs=[(40, "That is 10 × 4. Only the first panel needs 4 pieces.")])),
        (4, ex("m8u09s2k02", "Rule for 2, 8, 14, 20.", "6n-4", "How much do you add each time? Compare with that times table.", "Add 6 each time. 6, 12, 18, 24 are all 4 too big: 6n − 4.")),
        (9, ex("m8u09s2k03", "Rule for 30, 26, 22, 18.", "34-4n", "The terms go down by 4. Which number would come before 30?", "Take away 4 each time. Before 30 comes 34: 34 − 4n.")),
        (14, mcq("m8u09s2k04", "Quick check: is 62 in 6n + 2?", [("Yes – n = 10", True, ""), ("No", False, "")], "", "")),
    ],
    practice={
        "req": [
            ex("m8u09s2r01", "Rule for 3, 5, 7, 9.", "2n+1", "", "2n + 1.", obj="O2"),
            ex("m8u09s2r02", "Rule for 4, 10, 16, 22.", "6n-2", "", "6n − 2.", obj="O2"),
            ex("m8u09s2r03", "Rule for 10, 20, 30, 40.", "10n", "", "10n.", obj="O2"),
            ex("m8u09s2r04", "Rule for 15, 13, 11, 9.", "17-2n", "", "17 − 2n.", obj="O2"),
            mcq("m8u09s2r05", "Is 40 in 3n + 1?", [("Yes – n = 13", True, ""), ("No", False, "")], "", "", obj="O2"),
            num("m8u09s2r06", "Rule 5n − 2. Which term is 98?", 20, "", "20.", obj="O2"),
            mcq("m8u09s2r07", "Which pattern has rule n²?", [("1, 4, 9, 16", True, ""), ("2, 4, 6, 8", False, "")], "", "", obj="O2"),
            ex("m8u09s2r08", "Triangles in a row: 3, 5, 7, 9 matches. Rule?", "2n+1", "", "2n + 1.", obj="O2"),
        ],
        "prac": [
            ex("m8u09s2p01", "Rule for −3, 1, 5, 9.", "4n-7", "", "4n − 7.", obj="O2"),
            ex("m8u09s2p02", "Rule for 0.5, 1, 1.5, 2.", "0.5n", "", "0.5n.", obj="O2"),
            num("m8u09s2p03", "Hexagons in a row: 6, 11, 16 matches. Matches for 20 hexagons?", 101, "5n + 1.", "101.", obj="O2"),
            explain("m8u09s2p04", "In the hexagon pattern, explain the 5 and the 1 in 5n + 1.", [("each new hexagon adds 5", ["5|five|each new"]), ("1 extra at the start", ["1|one|start|first"])], 2, "Each new hexagon shares a side, so adds 5 matches; the first hexagon needs 1 extra to close it.", "", obj="O2"),
            ex("m8u09s2p05", "Rule for 1, 4, 9, 16 plus 2 each: 3, 6, 11, 18.", "n^2+2", "", "n² + 2.", obj="O2"),
            mcq("m8u09s2p06", "Is 200 in 7n + 4?", [("Yes – n = 28", True, ""), ("No", False, "")], "", "", obj="O2"),
            num("m8u09s2p07", "Rule 50 − 3n. First negative term position?", 17, "", "17.", obj="O2"),
            ex("m8u09s2p08", "Rule for 2, 8, 18, 32.", "2n^2", "Halve each term.", "2n².", obj="O2", diff="H"),
        ],
        "adv": [
            ex("m8u09s2a01", "* Advanced. Rule for 2, 6, 12, 20, 30.", "n^2+n", "n × (n + 1).", "n² + n.", obj="O2", diff="VH"),
            num("m8u09s2a02", "* Advanced. Two sequences 3n + 2 and 5n − 6. At which position are they equal?", 4, "", "4.", diff="H", obj="O2"),
            explain("m8u09s2a03", "* Advanced. Explain why 100 can't be a term of 4n + 2.", [("4n + 2 is even but not a multiple of 4 / 98 ÷ 4 not whole", ["24\\.5|not whole|98|multiple of 4|remainder 2"])], 1, "4n + 2 = 100 gives n = 24.5, not a whole number (every term leaves remainder 2 when divided by 4).", "", diff="H", obj="O2"),
        ],
        "more": [
            ex("m8u09s2m01", "Rule for 5, 7, 9, 11.", "2n+3", "", "2n + 3.", obj="O2"),
            ex("m8u09s2m02", "Rule for 1, 4, 7, 10.", "3n-2", "", "3n − 2.", obj="O2"),
            ex("m8u09s2m03", "Rule for 8, 16, 24.", "8n", "", "8n.", obj="O2"),
            ex("m8u09s2m04", "Rule for 9, 7, 5, 3.", "11-2n", "", "11 − 2n.", obj="O2"),
            num("m8u09s2m05", "Rule 2n + 7. Which term is 47?", 20, "", "20.", obj="O2"),
            ex("m8u09s2m06", "Rule for 6, 11, 16, 21.", "5n+1", "", "5n + 1.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 9.3 Using the nth term
# =====================================================================================================
NOTES[(9, "9.3")] = L(
    H("Cinema seats",
      "Row 1 of a cinema has **12 seats** and each row has **3 more** than the row in front.",
      "How many seats in row 25? Which row has 90 seats? Try it before you read on."),
    R("Position-to-term",
      "Term = 3 × position + 9 gives 12, 15, 18 …",
      qq=num("m8u09s3t01", "Term = 3n + 9. Find term 25.", 84, "", "84.")),
    I("The nth term",
      "The **nth term** is the position-to-term rule written in algebra: for 12, 15, 18, 21: **3n + 9**.",
      "It lets you find any term (n = 25 → 84 seats) and find the position of a term (3n + 9 = 90 → n = 27).",
      table=[["Sequence", "Difference", "nth term"], ["12, 15, 18, 21", "3", "3n + 9"], ["−5, −1, 3, 7", "4", "4n − 9"], ["40, 35, 30, 25", "−5", "45 − 5n"]]),
    I("Solving with the nth term",
      "To check if a number is in a sequence, set the nth term equal to it and solve. A whole-number n means yes.",
      "To find the first term over (or under) a value, solve an inequality: 3n + 9 > 100 → n > 30.3 → row 31."),
    Y("nth term",
      ex("m8u09s3t02", "Find the nth term of 7, 13, 19, 25.", "6n+1", "", "6n + 1.")),
    M("How do I find and use the nth term?",
      "Find the common difference d.",
      "Write d × n, then add or subtract to match the first term.",
      "Substitute n to find terms; solve an equation to find a position.",
      "Check with known terms."),
    W("Negative terms",
      "Find the nth term of −8, −3, 2, 7.",
      [("d = 5 → 5n", ""), ("5 × 1 = 5; −8 − 5 = −13", ""), ("5n − 13", "")],
      "5n − 13"),
    W("Finding a position",
      "Which term of 5n − 13 is 132?",
      [("5n − 13 = 132", ""), ("5n = 145", ""), ("n = 29", "")],
      "29th"),
    W("First term above a value",
      "Cinema: which is the first row with more than 100 seats?",
      [("3n + 9 > 100", ""), ("n > 30.33…", ""), ("row 31 (102 seats)", "")],
      "row 31"),
    W("Decreasing sequence",
      "Find the nth term of 50, 46, 42, 38 and its 15th term.",
      [("d = −4 → −4n", ""), ("50 − (−4) = 54 → 54 − 4n", ""), ("15th: 54 − 60 = −6", "")],
      "54 − 4n; −6"),
    Y("Position",
      num("m8u09s3t03", "Which term of 4n + 7 is 87?", 20, "", "20.")),
    ER("Adding the first term",
       "Find the nth term of 9, 14, 19, 24.",
       ["d = 5", "nth term = 5n + 9"],
       1,
       "5n + 9 gives 14 when n = 1, not 9. Compare 5 × 1 = 5 with 9: add 4 → 5n + 4.",
       [("nth term = 5n + 4", "")],
       "Find the first wrong line.", id="m8u09s3t04"),
    X("Constant = first term",
      "The constant is first term − d."),
    T("Check n = 1 and n = 2",
      "Substitute n = 1 and 2 into your nth term to check it gives the first two terms."),
    K("What to remember",
      "nth term of a linear sequence: dn + c, where c = first term − d.",
      "Substitute to find terms.",
      "Solve nth term = value to find positions (whole n → in the sequence).",
      "Use inequalities for 'first term over …'."),
    stops=[
        (0, num("m8u09s3k01", "Before you go on: seats in row 25 (12, 15, 18, …)?", 84, "", "84.")),
        (4, ex("m8u09s3k02", "nth term of 2, 9, 16, 23?", "7n-5", "", "7n − 5.")),
        (9, num("m8u09s3k03", "Which term of 3n + 9 is 90?", 27, "", "27.")),
        (14, num("m8u09s3k04", "Quick check: 20th term of 100 − 3n?", 40, "", "40.")),
    ],
    practice={
        "req": [
            ex("m8u09s3r01", "nth term of 4, 8, 12, 16?", "4n", "", "4n.", obj="O3"),
            ex("m8u09s3r02", "nth term of 1, 6, 11, 16?", "5n-4", "", "5n − 4.", obj="O3"),
            ex("m8u09s3r03", "nth term of 13, 11, 9, 7?", "15-2n", "", "15 − 2n.", obj="O3"),
            num("m8u09s3r04", "50th term of 2n + 3?", 103, "", "103.", obj="O3"),
            num("m8u09s3r05", "Which term of 6n − 1 is 89?", 15, "", "15.", obj="O3"),
            ex("m8u09s3r06", "nth term of −2, 1, 4, 7?", "3n-5", "", "3n − 5.", obj="O3"),
            mcq("m8u09s3r07", "Is 70 in 3n + 2?", [("No – n = 22.67", True, ""), ("Yes", False, "")], "", "", obj="O3"),
            num("m8u09s3r08", "100th term of 7n − 50?", 650, "", "650.", obj="O3"),
        ],
        "prac": [
            num("m8u09s3p01", "First term of 5n + 3 greater than 200: position?", 40, "n > 39.4.", "40.", obj="O3"),
            num("m8u09s3p02", "First negative term of 85 − 4n: position?", 22, "n > 21.25.", "22.", obj="O3"),
            ex("m8u09s3p03", "nth term of 0.2, 0.5, 0.8, 1.1?", "0.3n-0.1", "", "0.3n − 0.1.", obj="O3"),
            num("m8u09s3p04", "Two sequences: 4n + 1 and 6n − 9. Term number where they are equal?", 5, "", "5.", obj="O3"),
            explain("m8u09s3p05", "Show that every term of 6n + 3 is a multiple of 3.", [("3(2n + 1)", ["3 ?\\(2n ?\\+ ?1\\)|factor"])], 1, "6n + 3 = 3(2n + 1), which is 3 × a whole number.", "", obj="O3"),
            num("m8u09s3p06", "A taxi: $4 plus $2 per km. nth term for n km gives the cost of 23 km ($)?", 50, "2n + 4.", "50.", obj="O3"),
            ex("m8u09s3p07", "nth term of 18, 13, 8, 3?", "23-5n", "", "23 − 5n.", obj="O3"),
            mcq("m8u09s3p08", "Which number is in both 3n + 1 and 4n + 2 sequences?", [("10", True, "n = 3 and n = 2."), ("12", False, "")], "", "", diff="H", obj="O3"),
        ],
        "adv": [
            num("m8u09s3a01", "* Advanced. The 5th term of a linear sequence is 23 and the 9th is 39. Find the 1st term.", 7, "d = 4.", "7.", diff="VH", obj="O3"),
            ex("m8u09s3a02", "* Advanced. The 3rd term is 10 and the 7th is 30. nth term?", "5n-5", "", "5n − 5.", obj="O3", diff="VH"),
            num("m8u09s3a03", "* Advanced. How many terms of 7n + 2 are between 100 and 200?", 14, "n = 15 … 28.", "14.", diff="VH", obj="O3"),
        ],
        "more": [
            ex("m8u09s3m01", "nth term of 3, 6, 9?", "3n", "", "3n.", obj="O3"),
            ex("m8u09s3m02", "nth term of 5, 8, 11?", "3n+2", "", "3n + 2.", obj="O3"),
            ex("m8u09s3m03", "nth term of 10, 8, 6?", "12-2n", "", "12 − 2n.", obj="O3"),
            num("m8u09s3m04", "30th term of 4n − 1?", 119, "", "119.", obj="O3"),
            num("m8u09s3m05", "Which term of 2n + 5 is 45?", 20, "", "20.", obj="O3"),
            ex("m8u09s3m06", "nth term of −1, 3, 7, 11?", "4n-5", "", "4n − 5.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 9.4 Representing simple functions
# =====================================================================================================
NOTES[(9, "9.4")] = L(
    H("Exchange rates",
      "A travel app converts money with the rule: **euros = dollars × 0.9**. Going back, it must undo that rule.",
      "What rule changes euros back to dollars? Try it before you read on.",
      fig=machine("× 0.9", inp="$", out="€")),
    R("Function machines",
      "Input 4 → × 3 → + 5 → output 17.",
      qq=num("m8u09s4t01", "Input 6 → × 4 → − 7 → output?", 17, "", "17.")),
    I("Functions in different forms",
      "A function can be shown as a machine, a table, a mapping diagram, or an equation:",
      fig=machine("× 2", "+ 3", inp="x", out="y"),
      table=[["x", "1", "2", "3", "4"], ["y = 2x + 3", "5", "7", "9", "11"]],
      then=["Written with function notation: x → 2x + 3."]),
    I("Inverse functions",
      "The **inverse** undoes the function: reverse the order and use the opposite operations.",
      fig=machine("− 3", "÷ 2", inp="y", out="x"),
      then=["Inverse of y = 2x + 3: x = (y − 3)/2. Check: 11 → (11 − 3) ÷ 2 = 4. ✓",
            "Euros to dollars: ÷ 0.9."]),
    Y("Inverse",
      num("m8u09s4t02", "Function: × 5 then − 2. The output is 33. Input?", 7, "Add 2, then divide by 5.", "7.", errs=[(6.2, "Undo in reverse order: + 2 first.")])),
    M("How do I work with functions and inverses?",
      "Apply the steps of the machine in order to get outputs.",
      "Write the function as an equation y = …",
      "For the inverse, reverse the order and use inverse operations.",
      "Check: input → function → inverse gives the input back."),
    W("Equation from a machine",
      "Machine: + 4 then × 3. Write y in terms of x.",
      [("add 4: x + 4", ""), ("× 3: 3(x + 4)", "brackets because + was first")],
      "y = 3(x + 4)"),
    W("Find the function from a table",
      "x: 1, 2, 3; y: 1, 4, 7.",
      [("y goes up 3 → 3x", ""), ("3 × 1 = 3, y = 1 → − 2", ""), ("y = 3x − 2", "")],
      "y = 3x − 2"),
    W("Inverse machine",
      "Find the inverse of y = x/4 + 1.",
      [("function: ÷ 4 then + 1", ""), ("inverse: − 1 then × 4", ""), ("x = 4(y − 1)", "")],
      "x = 4(y − 1)"),
    W("Mapping diagram",
      "Show x → 2x for x = 1, 2, 3 on a mapping diagram.",
      [("arrows 1 → 2, 2 → 4, 3 → 6", "")],
      "1 → 2, 2 → 4, 3 → 6",
      fig={"kind": "mapping", "min": 0, "max": 6, "pairs": [[1, 2], [2, 4], [3, 6]]}),
    Y("Equation",
      ex("m8u09s4t03", "Machine: − 1 then × 5. y = …", "5(x-1)", "", "y = 5(x − 1).", v="x")),
    ER("Inverse in the same order",
       "Inverse of: × 2 then + 6.",
       ["÷ 2 then − 6"],
       0,
       "Reverse the ORDER as well: − 6 first, then ÷ 2. Check with x = 1: 1 → 8; 8 − 6 = 2, ÷ 2 = 1 ✓.",
       [("− 6 then ÷ 2", "")],
       "Find the first wrong line.", id="m8u09s4t04"),
    X("Not reversing the order",
      "Like taking off socks and shoes: undo the last thing first."),
    T("Real life",
      "Unit converters and currency apps use a function and its inverse."),
    K("What to remember",
      "Functions: machine, table, mapping diagram, equation.",
      "Brackets show which step came first.",
      "Inverse: reverse order, inverse operations.",
      "Check by going there and back."),
    stops=[
        (0, mcq("m8u09s4k01", "Before you go on: euros back to dollars is …", [("÷ 0.9", True, ""), ("× 0.9", False, "")], "", "")),
        (4, num("m8u09s4k02", "y = 2x + 3. y when x = 10?", 23, "", "23.")),
        (9, num("m8u09s4k03", "Inverse of y = 2x + 3: x when y = 23?", 10, "", "10.")),
        (14, mcq("m8u09s4k04", "Quick check: inverse of 'add 7' is …", [("subtract 7", True, ""), ("divide by 7", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m8u09s4r01", "Machine × 3 + 4; input 5. Output?", 19, "", "19.", obj="O4"),
            num("m8u09s4r02", "Machine × 3 + 4; output 34. Input?", 10, "", "10.", obj="O4"),
            ex("m8u09s4r03", "Machine × 6 − 1. y = …", "6x-1", "", "y = 6x − 1.", v="x", obj="O4"),
            ex("m8u09s4r04", "Machine + 2 × 4. y = …", "4(x+2)", "", "y = 4(x + 2).", v="x", obj="O4"),
            mcq("m8u09s4r05", "Inverse of × 7?", [("÷ 7", True, ""), ("− 7", False, "")], "", "", obj="O4"),
            num("m8u09s4r06", "y = x/2 − 3. y when x = 18?", 6, "", "6.", obj="O4"),
            ex("m8u09s4r07", "x: 1, 2, 3; y: 7, 9, 11. y = …", "2x+5", "", "y = 2x + 5.", v="x", obj="O4"),
            mcq("m8u09s4r08", "Inverse of 'subtract 4 then multiply by 2'?", [("÷ 2 then + 4", True, ""), ("+ 4 then ÷ 2", False, "")], "", "", obj="O4"),
        ],
        "prac": [
            ex("m8u09s4p01", "Inverse of y = 3x − 5: x = …", "(y+5)/3", "", "x = (y + 5)/3.", v="y", obj="O4"),
            ex("m8u09s4p02", "Inverse of y = 2(x + 1): x = …", "y/2-1", "", "x = y/2 − 1.", v="y", obj="O4"),
            num("m8u09s4p03", "y = 5x − 8 and its inverse are applied to 4 one after the other. Result?", 4, "", "4.", obj="O4"),
            ex("m8u09s4p04", "x: 0, 1, 2, 3; y: −4, −1, 2, 5. y = …", "3x-4", "", "y = 3x − 4.", v="x", obj="O4"),
            explain("m8u09s4p05", "Explain how to find the inverse of y = x/3 + 2.", [("reverse order", ["reverse|undo|last"]), ("− 2 then × 3", ["− ?2|- ?2|subtract 2"]), ("x = 3(y − 2)", ["3 ?\\(y ?[−-] ?2\\)"])], 2, "The function is ÷ 3 then + 2; reverse: − 2 then × 3, so x = 3(y − 2).", "", obj="O4"),
            num("m8u09s4p06", "°F = 1.8 × °C + 32. Convert 212 °F to °C.", 100, "", "100.", obj="O4"),
            mcq("m8u09s4p07", "Which function is its own inverse?", [("y = 10 − x", True, "10 − (10 − x) = x."), ("y = x + 10", False, "")], "", "", diff="H", obj="O4"),
            num("m8u09s4p08", "Machine: square then − 1. Output 48. Positive input?", 7, "", "7.", obj="O4"),
        ],
        "adv": [
            ex("m8u09s4a01", "* Advanced. Inverse of y = (2x − 1)/5: x = …", "(5y+1)/2", "", "x = (5y + 1)/2.", v="y", diff="VH", obj="O4"),
            num("m8u09s4a02", "* Advanced. f: × 2 + 3, g: − 1 × 4. Apply f then g to 2. Result?", 24, "f(2) = 7; g(7) = 24.", "24.", diff="H", obj="O4"),
            explain("m8u09s4a03", "* Advanced. Why does 'square' not have a simple inverse for all numbers?", [("two inputs give same output", ["two|both|±|negative|−3 and 3"])], 1, "3 and −3 both square to 9, so from 9 you can't tell which input it came from.", "", diff="VH", obj="O4"),
        ],
        "more": [
            num("m8u09s4m01", "× 2 + 1; input 4. Output?", 9, "", "9.", obj="O4"),
            num("m8u09s4m02", "× 2 + 1; output 21. Input?", 10, "", "10.", obj="O4"),
            ex("m8u09s4m03", "Machine − 5 × 2. y = …", "2(x-5)", "", "y = 2(x − 5).", v="x", obj="O4"),
            mcq("m8u09s4m04", "Inverse of ÷ 3?", [("× 3", True, ""), ("+ 3", False, "")], "", "", obj="O4"),
            ex("m8u09s4m05", "x: 1, 2, 3; y: 3, 6, 9. y = …", "3x", "", "y = 3x.", v="x", obj="O4"),
            num("m8u09s4m06", "y = 4x − 2. y when x = 3?", 10, "", "10.", obj="O4"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): equal jumps on a number line for '+d' sequences; boxes with the rule for '×' sequences; the given
# terms marked on a number line with jumps '?' for finding a rule; function machines for position-to-term rules and functions.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, hop_line
_ns = lambda t: int(t.replace("−", "-"))


def MACH(inp, ops, out="?"):
    return {"kind": "machine", "inp": inp, "ops": ops, "out": out}


def TERMS(vals):
    lo, hi = min(vals + [0]), max(vals)
    span = hi - lo; step = 1 if span <= 24 else 5 if span <= 120 else 10
    lo, hi = (lo // step) * step - step, -(-hi // step) * step + step
    hops = [{"from": a, "by": b - a, "label": "?"} for a, b in zip(vals, vals[1:])]
    return {"kind": "numline", "min": lo, "max": hi, "step": step, "marks": vals, "hops": hops}


def _ops(rule):
    """'× 6 − 1' -> ['× 6', '− 1'];  '+ 2 × 4' -> ['+ 2', '× 4']"""
    return [m.strip() for m in _re.findall(r"[×÷+−] ?\d+", rule)]


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^Start (−?\d+), rule '?\+(\d+)'?\. (\d+)(?:st|nd|rd|th) term\?$", p)
    if m:
        a, d, k = _ns(m[1]), int(m[2]), int(m[3])
        if k <= 8: return hop_line(a, d, f"+{d}", n=k - 1)
    m = _re.match(r"^Start (−?\d+), rule '?(× \(?−?\d+\)?|÷ \d+|× \d+ − \d+)'?\. (\d+)(?:st|nd|rd|th) term\?$", p)
    if m and int(m[3]) <= 6:
        return {"kind": "bars", "rows": [{"label": f"rule: {m[2]}", "segs": [{"t": m[1], "w": 1.3}] + [{"t": "", "w": 1.3, "fill": "#fff"}] * (int(m[3]) - 2) + [{"t": "?", "w": 1.3, "c": 1}]}]}
    m = _re.match(r"^Term = (\d*)n ([+−]) (\d+)\. (\d+)(?:st|nd|rd|th) term\?$", p)
    if m: return MACH(m[4], ([f"× {m[1]}"] if m[1] else []) + [f"{m[2]} {m[3]}"])
    m = _re.match(r"^Term = n² ([+−]) (\d+)\. (\d+)(?:st|nd|rd|th) term\?$", p)
    if m: return MACH(m[3], ["square", f"{m[1]} {m[2]}"])
    m = _re.match(r"^(?:Rule for|nth term of) ([−\d., ]+?)\.?\??$", p)
    if m:
        try: vals = [_ns(v) for v in m[1].split(", ")]
        except ValueError: vals = []
        if len(vals) >= 3 and len({b - a for a, b in zip(vals, vals[1:])}) == 1: return TERMS(vals)
    m = _re.match(r"^(\d+)(?:st|nd|rd|th) term of (\d*)n ([+−]) (\d+)\?$", p)
    if m: return MACH(m[1], ([f"× {m[2]}"] if m[2] else []) + [f"{m[3]} {m[4]}"])
    m = _re.match(r"^(?:Rule|Which term of) (\d*)n ([+−]) (\d+)(?:\. Which term)? is (\d+)\?$", p) or _re.match(r"^Which term of (\d*)n ([+−]) (\d+) is (\d+)\?$", p)
    if m: return MACH("?", ([f"× {m[1]}"] if m[1] else []) + [f"{m[2]} {m[3]}"], m[4])
    m = _re.match(r"^(?:Machine )?([×÷+−] \d+ [×÷+−] \d+)[;.] (input|output) (\d+)\. (?:Output|Input)\?$", p)
    if m: return MACH(m[3], _ops(m[1])) if m[2] == "input" else MACH("?", _ops(m[1]), m[3])
    m = _re.match(r"^Machine ([×÷+−] \d+ [×÷+−] \d+)\. y = …$", p)
    if m: return MACH("x", _ops(m[1]), "y")
    m = _re.match(r"^y = (\d+)x ([+−]) (\d+)\. y when x = (\d+)\?$", p)
    if m: return MACH(m[4], [f"× {m[1]}", f"{m[2]} {m[3]}"])
    m = _re.match(r"^Term = (\d*)n\. (\d+)(?:st|nd|rd|th) term\?$", p)
    if m: return MACH(m[2], [f"× {m[1]}"])
    m = _re.match(r"^Term = n\(n \+ 1\)\. (\d+)(?:st|nd|rd|th) term\?$|^Term = n² \+ n\. (\d+)(?:st|nd|rd|th) term\?$", p)
    if m: return MACH(m[1] or m[2], ["× (n + 1)"])
    m = _re.match(r"^Term = (\d+)n ([+−]) (\d+)\. Which position gives (\d+)\?$", p)
    if m: return MACH("?", [f"× {m[1]}", f"{m[2]} {m[3]}"], m[4])
    m = _re.match(r"^Is (\d+) in (\d+)n ([+−]) (\d+)\?$", p)
    if m: return MACH("n", [f"× {m[2]}", f"{m[3]} {m[4]}"], f"{m[1]}?")
    m = _re.match(r"^x: [\d, ]+; y: ([−\d, ]+)\. y = …$", p)
    if m: return TERMS([_ns(v) for v in m[1].split(", ")])
    m = _re.match(r"^Inverse of y = (.+?): x = …$", p)
    if m:
        ops = {"3x − 5": ["× 3", "− 5"], "2(x + 1)": ["+ 1", "× 2"], "(2x − 1)/5": ["× 2", "− 1", "÷ 5"]}.get(m[1])
        if ops: return MACH("x", ops, "y")
    return None


add_figs(NOTES, {
    "m8u09s4r06": MACH("18", ["÷ 2", "− 3"]), "m8u09s4p05": MACH("x", ["÷ 3", "+ 2"], "y"), "m8u09s4p08": MACH("?", ["square", "− 1"], "48"),
    "m8u09s4p06": MACH("?", ["× 1.8", "+ 32"], "212"), "m8u09s4a02": {"kind": "row", "items": [MACH("2", ["× 2", "+ 3"], "…"), MACH("…", ["− 1", "× 4"])], "caps": ["f", "g"]},
    "m8u09s4r08": MACH("x", ["− 4", "× 2"], "y"), "m8u09s4p03": MACH("4", ["× 5", "− 8"], "…"),
    "m8u09s1p02": {"kind": "numline", "min": 0, "max": 18, "step": 1, "hops": [{"from": 1, "by": 1, "label": "+1"}, {"from": 2, "by": 2, "label": "+2"}, {"from": 4, "by": 3, "label": "+3"}]},
    "m8u09s1a02": {"kind": "bars", "rows": [{"label": "add the two before", "segs": [{"t": t, "w": 1} for t in ("1", "1", "2", "3", "5", "", "", "", "", "?")]}]},
    "m8u09s3p06": {"kind": "bars", "rows": [{"label": "taxi", "segs": [{"t": "$4", "w": 1.5, "c": 1}] + [{"t": "$2", "w": 1}] * 5 + [{"t": "… 23 km", "w": 2}]}]},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    r = _pic(q)
    if r is not None: return r
    m = _re.search(r"(\d+)(?:st|nd|rd|th) term of the sequence with nth term n² \+ (\d+)", p)
    if m: return MACH(m[1], ["square", f"+ {m[2]}"])
    m = _re.search(r"(\d+)(?:st|nd|rd|th) term of the sequence with nth term (\d+)n ([+−]) (\d+)", p)
    if m: return MACH(m[1], [f"× {m[2]}", f"{m[3]} {m[4]}"])
    m = _re.search(r"x → ([×÷+−] \d+) → ([×÷+−] \d+) → y|function x → ([×÷+−] \d+) → ([×÷+−] \d+)\?", p)
    if m: a, b = [x for x in m.groups() if x]; return MACH("x", [a, b], "y")
    m = _re.search(r"input → (× \d+|square) → ([×+−] \d+) → output\. (?:Find the output when the input is (\d+)|The output is (\d+))", p)
    if m: return MACH(m[3], [m[1], m[2]]) if m[3] else MACH("?", [m[1], m[2]], m[4])
    m = _re.search(r"A function is x → (\d+)x \+ (\d+)\. Which input gives the output (\d+)", p)
    if m: return MACH("?", [f"× {m[1]}", f"+ {m[2]}"], m[3])
    m = _re.search(r"inverse of (?:the function )?y = (\d+)x \+ (\d+)", p)
    if m: return MACH("x", [f"× {m[1]}", f"+ {m[2]}"], "y")
    m = _re.search(r"nth term of ([−\d, ]+), …|sequence ([−\d, ]+), …|missing term: ([−\d, ]+), ☐|Which sequence has nth term", p)
    if m and (m[1] or m[2] or m[3]):
        vals = [_ns(v) for v in (m[1] or m[2] or m[3]).split(", ") if v.strip() and v.strip() != "☐"]
        if len(vals) >= 3 and len({b - a for a, b in zip(vals, vals[1:])}) == 1: return TERMS(vals)
    m = _re.search(r"starts at (−?\d+)\. The term-to-term rule is '(add|subtract) (\d+)'\. What is term (\d+)", p)
    if m: d = int(m[3]) * (1 if m[2] == "add" else -1); return hop_line(_ns(m[1]), d, f"{'+' if d > 0 else '−'}{m[3]}", n=int(m[4]) - 1)
    m = _re.search(r"starts (\d+) and the rule is 'add (\d+)'", p)
    if m: return hop_line(int(m[1]), int(m[2]), f"+{m[2]}", n=3)
    m = _re.search(r"nth term (\d+)n \+ (\d+)\. Complete the table|100th term of the sequence with nth term (\d+)n \+ (\d+)|nth term (\d+)n \+ (\d+)\. What is the largest", p)
    if m: a, b = [x for x in m.groups() if x]; return MACH("n", [f"× {a}", f"+ {b}"])
    return None


test_pic = _tpic
