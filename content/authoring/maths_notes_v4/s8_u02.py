# -*- coding: utf-8 -*-
"""Stage 8 · Unit 2 Expressions, formulae and equations – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
INEQ = lambda **k: dict({"kind": "ineq", "min": -5, "max": 5}, **k)
NB = ["^[^()]*$"]  # expanded: no brackets left


def ex(id, prompt, ans, hint, reason, v="x", **kw):
    return expr(id, prompt, ans, hint, reason, vars=v, lhs=None, **kw)


# =====================================================================================================
# 2.1 Constructing expressions
# =====================================================================================================
NOTES[(2, "2.1")] = L(
    H("Phone contract",
      "A phone contract costs **$15 a month** plus **$2 for every GB** of data over your allowance.",
      "If you go over by g GB in one month, what is the bill? And over a whole year, if you go over by g GB every month? Try it before you read on."),
    R("Order of operations",
      "Brackets, indices, × ÷, + −: 2 + 3 × 4² = 2 + 48 = 50.",
      qq=num("m8u02s1t01", "Work out (2 + 3) × 4².", 80, "Brackets, then the power.", "5 × 16 = 80.")),
    I("Writing expressions",
      "Use a letter for each unknown. The bill for one month: **15 + 2g**. For a year: **12(15 + 2g)** – the bracket shows the whole monthly bill is multiplied by 12.",
      table=[["Words", "Expression"], ["square n, then add 4", "n² + 4"], ["add 4, then square", "(n + 4)²"], ["half of the sum of a and b", "(a + b)/2"], ["3 less than the product of x and y", "xy − 3"], ["the cube of twice m", "(2m)³"]],
      then=["The **order** of the words decides the order of the operations; brackets show what is done first."]),
    I("Vocabulary",
      "In 5x² − 3x + 7: the **terms** are 5x², −3x and 7; the **coefficient** of x² is 5 and of x is −3; 7 is the **constant**.",
      "Two expressions are **equivalent** if they are equal for every value: 2(x + 3) and 2x + 6. A **linear** expression has no powers higher than 1 (3x + 2 is linear; x² + 2 is not)."),
    Y("Write it",
      mcq("m8u02s1t02", "Which expression means 'subtract 5 from x, then square the result'?", [("(x − 5)²", True, ""), ("x² − 5", False, "That squares first."), ("x − 5²", False, "That squares the 5.")], "", "")),
    M("How do I write an expression for a situation?",
      "Choose letters and say what they stand for (with units).",
      "Find the fixed amounts and the amounts per unit.",
      "Build the expression in the right order; use brackets for 'the result of'.",
      "Test it with a simple number."),
    W("A situation",
      "Pencils cost p cents and pens cost 3 cents more than pencils. Write an expression for the cost of 4 pencils and 2 pens.",
      [("pen = p + 3", ""), ("4p + 2(p + 3)", ""), ("= 4p + 2p + 6 = 6p + 6", "simplify")],
      "6p + 6", check="p = 10: 40 + 26 = 66 and 60 + 6 = 66. ✓"),
    W("Perimeter",
      "A rectangle's length is 3 more than twice its width w. Write an expression for its perimeter.",
      [("length = 2w + 3", ""), ("perimeter = 2(2w + 3) + 2w", ""), ("= 4w + 6 + 2w = 6w + 6", "")],
      "6w + 6"),
    W("Area",
      "Write an expression for the area of a square with side (k − 1).",
      [("area = side × side", ""), ("(k − 1)²", "")],
      "(k − 1)²"),
    W("Equivalent or not?",
      "Are 3(n + 2) − n and 2n + 6 equivalent?",
      [("3n + 6 − n = 2n + 6", "expand and simplify"), ("same expression", "")],
      "Yes"),
    Y("Situation",
      ex("m8u02s1t03", "Tickets cost $t for adults and $5 less for children. Write the cost of 2 adult and 3 child tickets, simplified.", "5t-15", "child = t − 5.", "2t + 3(t − 5) = 5t − 15.", v="t", must=NB)),
    ER("Squaring the wrong thing",
       "Write 'double n, then square the result'.",
       ["double n is 2n", "square it: 2n²"],
       1,
       "2n² squares only n. The whole of 2n must be squared: (2n)² = 4n².",
       [("square it: (2n)²", ""), ("= 4n²", "")],
       "Find the first wrong line.", id="m8u02s1t04"),
    X("Missing brackets",
      "'Add 4 then square' is (n + 4)², not n + 4²."),
    T("Test with a number",
      "Choose n = 10, follow the words, and check your expression gives the same result."),
    K("What to remember",
      "Letters stand for unknown numbers; say what each one means.",
      "Word order gives operation order; brackets show 'the result of'.",
      "Terms, coefficients, constants; linear = no power above 1.",
      "Equivalent expressions are equal for every value."),
    stops=[
        (0, ex("m8u02s1k01", "Before you go on: one month's bill, $15 plus $2 per GB over (g GB).", "15+2g", "", "15 + 2g.", v="g")),
        (4, ex("m8u02s1k02", "Write: 'add 3 to n, then multiply by 7'.", "7(n+3)", "", "7(n + 3).", v="n")),
        (9, num("m8u02s1k03", "In 4y² − 9y + 2, what is the coefficient of y?", -9, "Include the sign.", "−9.")),
        (14, mcq("m8u02s1k04", "Quick check: is 5 − 2x linear?", [("Yes", True, ""), ("No", False, "")], "", "")),
    ],
    practice={
        "req": [
            ex("m8u02s1r01", "Write: 'square x, then subtract 6'.", "x^2-6", "", "x² − 6."),
            ex("m8u02s1r02", "Write: 'subtract 6 from x, then square'.", "(x-6)^2", "", "(x − 6)²."),
            ex("m8u02s1r03", "Write: 'the product of a and b, add 9'.", "ab+9", "", "ab + 9.", v="ab"),
            ex("m8u02s1r04", "A box holds n eggs. Write the number of eggs in 7 boxes with 3 eggs broken.", "7n-3", "", "7n − 3.", v="n"),
            num("m8u02s1r05", "In 3x² + x − 8, what is the constant?", -8, "", "−8."),
            mcq("m8u02s1r06", "Which is equivalent to 4(a + 1)?", [("4a + 4", True, ""), ("4a + 1", False, ""), ("a + 4", False, "")], "", ""),
            ex("m8u02s1r07", "A square has side 2y. Write its area.", "4y^2", "", "(2y)² = 4y².", v="y"),
            ex("m8u02s1r08", "Write: 'one third of the sum of p and q'.", "(p+q)/3", "", "(p + q)/3.", v="pq"),
        ],
        "prac": [
            ex("m8u02s1p01", "A taxi charges $3 plus $1.50 per km. Write the cost for d km.", "3+1.5d", "", "3 + 1.5d.", v="d"),
            ex("m8u02s1p02", "Sara is x years old. Her mother is 4 times as old minus 2 years. Write their total age, simplified.", "5x-2", "", "x + 4x − 2 = 5x − 2."),
            ex("m8u02s1p03", "A rectangle is (x + 4) long and 3 wide. Write its perimeter, simplified.", "2x+14", "", "2x + 14.", must=NB),
            mcq("m8u02s1p04", "Which expression is NOT linear?", [("x² + x", True, ""), ("3 − x", False, ""), ("x/2 + 1", False, "")], "", ""),
            explain("m8u02s1p05", "Explain why 2n² and (2n)² are different, using n = 3.", [("2n² = 18", ["18"]), ("(2n)² = 36", ["36"])], 2, "n = 3: 2n² = 2 × 9 = 18 but (2n)² = 6² = 36. Only n is squared in 2n².", ""),
            ex("m8u02s1p06", "Cinema: adult tickets cost $a and child tickets cost half as much. Write the cost for 2 adults and 4 children, simplified.", "4a", "child = a/2.", "2a + 2a = 4a.", v="a"),
            mcq("m8u02s1p07", "Which pair is equivalent?", [("2(3x − 1) and 6x − 2", True, ""), ("x² + x and x³", False, "")], "", ""),
            ex("m8u02s1p08", "Write: 'the cube of (m minus 1)'.", "(m-1)^3", "", "(m − 1)³.", v="m"),
        ],
        "adv": [
            ex("m8u02s1a01", "* Advanced. Three consecutive integers start at n. Write their sum, simplified.", "3n+3", "", "3n + 3.", v="n", diff="H"),
            explain("m8u02s1a02", "* Advanced. Use your answer above to show that the sum of three consecutive integers is always a multiple of 3.", [("3n + 3 = 3(n + 1)", ["3 ?\\(n ?\\+ ?1\\)|factor|3 times"])], 1, "3n + 3 = 3(n + 1), which is 3 times a whole number, so always a multiple of 3.", "", diff="VH"),
            ex("m8u02s1a03", "* Advanced. A cuboid has length 2x, width x and height 3. Write its volume, simplified.", "6x^2", "", "6x².", diff="H"),
        ],
        "more": [
            ex("m8u02s1m01", "Write: 'x multiplied by itself, then add 1'.", "x^2+1", "", "x² + 1."),
            ex("m8u02s1m02", "Write: '5 less than half of y'.", "y/2-5", "", "y/2 − 5.", v="y"),
            ex("m8u02s1m03", "Write: 'add 2 to t, then cube'.", "(t+2)^3", "", "(t + 2)³.", v="t"),
            num("m8u02s1m04", "Coefficient of x² in 7 − x²?", -1, "", "−1."),
            ex("m8u02s1m05", "n bags of 6 apples and 4 loose apples:", "6n+4", "", "6n + 4.", v="n"),
            ex("m8u02s1m06", "Write: 'the product of 3 and (a + b)'.", "3(a+b)", "", "3(a + b).", v="ab"),
        ],
    },
)

# =====================================================================================================
# 2.2 Using expressions and formulae
# =====================================================================================================
NOTES[(2, "2.2")] = L(
    H("How far does a ball fall?",
      "Scientists use the formula **d = 5t²** for the distance d metres that a dropped ball falls in t seconds (ignoring air).",
      "How far does it fall in 3 seconds? If it falls 80 m, how long did it take? Try it before you read on."),
    R("Substituting",
      "If a = −2, then 3a = −6 and a² = 4.",
      qq=num("m8u02s2t01", "Find 4b − 7 when b = −3.", -19, "", "−12 − 7 = −19.")),
    I("Formulae",
      "A **formula** is a rule linking variables, with an equals sign: d = 5t². The variable on its own (d) is the **subject**.",
      "Substitute t = 3: d = 5 × 3² = 5 × 9 = **45 m** (square first, then multiply).",
      "With negatives, use brackets when you substitute: if x = −4, then x² = (−4)² = 16 and 3 − x = 3 − (−4) = 7."),
    I("Changing the subject",
      "To find t when d is known, rearrange the formula to make **t** the subject, using inverse operations in reverse order – the same steps as solving an equation.",
      table=[["Step", "Working"], ["start", "d = 5t²"], ["÷ 5 both sides", "d/5 = t²"], ["square root", "t = √(d/5)"]],
      then=["d = 80: t = √(80 ÷ 5) = √16 = **4 seconds**.",
            "Another example: v = u + at → v − u = at → **a = (v − u)/t**."]),
    Y("Substitute",
      num("m8u02s2t02", "A = ½bh. Find A when b = 12 and h = 7.", 42, "", "42.")),
    M("How do I use and rearrange a formula?",
      "Substituting: replace each letter with its value in brackets, then follow the order of operations.",
      "Rearranging: decide what has been done to the new subject, and in what order.",
      "Undo each step in reverse order, doing the same to both sides.",
      "Check by substituting numbers into both versions."),
    W("Negative values",
      "P = 2a² − 3b. Find P when a = −3 and b = −4.",
      [("a² = (−3)² = 9", ""), ("2 × 9 = 18", ""), ("3b = 3 × (−4) = −12", ""), ("P = 18 − (−12) = 30", "")],
      "30"),
    W("Deriving a formula",
      "Write a formula for the cost C dollars of hiring a bike for h hours at $8 per hour plus a $5 deposit.",
      [("cost per hour × hours = 8h", ""), ("add the deposit", "")],
      "C = 8h + 5"),
    W("Two-step rearrangement",
      "Make x the subject of y = 3x − 4.",
      [("y + 4 = 3x", "add 4 to both sides"), ("x = (y + 4)/3", "divide both sides by 3")],
      "x = (y + 4)/3", check="x = 2: y = 2; (2 + 4)/3 = 2. ✓"),
    W("Using the rearranged formula",
      "Temperature: F = 1.8C + 32. Make C the subject and convert 77 °F.",
      [("F − 32 = 1.8C", ""), ("C = (F − 32)/1.8", ""), ("C = 45/1.8 = 25", "")],
      "25 °C"),
    Y("Rearrange",
      mcq("m8u02s2t03", "Make w the subject of P = 2l + 2w.", [("w = (P − 2l)/2", True, ""), ("w = P/2 − 2l", False, "Divide the whole of P − 2l by 2."), ("w = P − l", False, "")], "", "")),
    ER("Rearranging in the wrong order",
       "Make x the subject of y = 2x + 6.",
       ["y ÷ 2 = x + 6", "x = y/2 − 6"],
       0,
       "Dividing only y by 2 breaks the balance. Undo + 6 first: y − 6 = 2x, then x = (y − 6)/2.",
       [("y − 6 = 2x", ""), ("x = (y − 6)/2", "")],
       "Find the first wrong line.", id="m8u02s2t04"),
    X("Substituting negatives without brackets",
      "x = −4: write (−4)², not −4² (which is −16)."),
    T("Check by substituting",
      "Pick numbers that fit the original formula and see if your rearranged version agrees."),
    K("What to remember",
      "A formula links variables; the subject is on its own.",
      "Substitute with brackets around negatives.",
      "Change the subject by undoing operations in reverse order.",
      "Check with numbers."),
    stops=[
        (0, num("m8u02s2k01", "Before you go on: a dropped ball falls d metres in t seconds, and d = 5t². How many metres does it fall in 3 seconds?", 45, "Square first.", "3² = 9, and 5 × 9 = 45 metres.", errs=[(225, "Square t, not 5t.")])),
        (4, num("m8u02s2k02", "y = x² − 2x. Find y when x = −1.", 3, "", "1 + 2 = 3.")),
        (9, mcq("m8u02s2k03", "Make a the subject of b = a − 9.", [("a = b + 9", True, ""), ("a = b − 9", False, "")], "", "")),
        (14, num("m8u02s2k04", "Quick check: d = 5t². How long to fall 20 m (s)?", 2, "", "20 = 5t², so t² = 4 and t = 2 seconds.")),
    ],
    practice={
        "req": [
            num("m8u02s2r01", "v = u + at. u = 4, a = 3, t = 5. Find v.", 19, "", "19."),
            num("m8u02s2r02", "A = l × w. A = 48, w = 6. Find l.", 8, "", "8."),
            num("m8u02s2r03", "y = 3x² − 1. Find y when x = −2.", 11, "", "11."),
            num("m8u02s2r04", "T = 4p − 2q. p = −1, q = −5. Find T.", 6, "", "−4 + 10 = 6."),
            mcq("m8u02s2r05", "Make x the subject of y = x + 7.", [("x = y − 7", True, ""), ("x = 7 − y", False, "")], "", ""),
            mcq("m8u02s2r06", "Make r the subject of C = 2πr.", [("r = C/(2π)", True, ""), ("r = 2πC", False, "")], "", ""),
            num("m8u02s2r07", "F = 1.8C + 32. Find F when C = 20.", 68, "", "68."),
            mcq("m8u02s2r08", "Which is a formula?", [("s = d/t", True, ""), ("3x + 2", False, "An expression.")], "", ""),
        ],
        "prac": [
            mcq("m8u02s2p01", "Make t the subject of v = u + at.", [("t = (v − u)/a", True, ""), ("t = v − u − a", False, ""), ("t = v/a − u", False, "")], "", ""),
            num("m8u02s2p02", "E = mv²/2. m = 4, v = −3. Find E.", 18, "", "18."),
            mcq("m8u02s2p03", "Make x the subject of y = 5x + 2.", [("x = (y − 2)/5", True, ""), ("x = y/5 − 2", False, "")], "", ""),
            num("m8u02s2p04", "A plumber charges C = 35 + 20h dollars. A bill was $135. Find h.", 5, "", "5."),
            ex("m8u02s2p05", "A gym: $25 joining fee plus $12 per month. Write the cost C for m months as C = …", "25+12m", "", "C = 25 + 12m.", v="m"),
            num("m8u02s2p06", "k = (a + b)/2. k = 7, a = 10. Find b.", 4, "", "4."),
            explain("m8u02s2p07", "Explain how to make h the subject of A = ½bh.", [("× 2: 2A = bh", ["2A|multiply by 2|× ?2"]), ("÷ b: h = 2A/b", ["2A/b|divide by b|÷ ?b"])], 2, "Multiply both sides by 2: 2A = bh. Divide both sides by b: h = 2A/b.", ""),
            num("m8u02s2p08", "d = 5t². How long does a ball take to fall 125 m (s)?", 5, "", "5."),
        ],
        "adv": [
            mcq("m8u02s2a01", "* Advanced. Make x the subject of y = (x − 3)/4.", [("x = 4y + 3", True, ""), ("x = 4(y − 3)", False, ""), ("x = y/4 + 3", False, "")], "", "", diff="H"),
            mcq("m8u02s2a02", "* Advanced. Make r the subject of A = πr².", [("r = √(A/π)", True, ""), ("r = A/π²", False, "")], "", "", diff="H"),
            num("m8u02s2a03", "* Advanced. s = ut + ½at². u = −2, a = 6, t = 3. Find s.", 21, "", "−6 + 27 = 21.", diff="VH"),
        ],
        "more": [
            num("m8u02s2m01", "y = 2x + 5. x = −4. y?", -3, "", "−3."),
            num("m8u02s2m02", "P = 4s. P = 30. s?", 7.5, "", "7.5."),
            num("m8u02s2m03", "y = x² + x. x = −3. y?", 6, "", "6."),
            mcq("m8u02s2m04", "Make b the subject of a = b − 4.", [("b = a + 4", True, ""), ("b = a − 4", False, "")], "", ""),
            mcq("m8u02s2m05", "Make m the subject of F = ma.", [("m = F/a", True, ""), ("m = Fa", False, "")], "", ""),
            num("m8u02s2m06", "C = 8h + 5. C = 45. h?", 5, "", "5."),
        ],
    },
)

# =====================================================================================================
# 2.3 Expanding brackets
# =====================================================================================================
NOTES[(2, "2.3")] = L(
    H("Two gardens",
      "A garden is **x m wide**. Its length is **(x + 5) m**. Next door is a garden **3 m wide** and **(2x − 1) m** long.",
      "Write the area of each garden without brackets. Which expression is the difference in area? Try it before you read on."),
    R("A single bracket",
      "4(n + 3) = 4n + 12: multiply every term inside by the term outside.",
      qq=ex("m8u02s3t01", "Expand 5(2y − 3).", "10y-15", "", "10y − 15.", v="y", must=NB)),
    I("Letters and negatives outside",
      "The term outside can be a letter or negative – multiply each term inside, using the sign rules:",
      table=[["Expression", "Working", "Result"], ["x(x + 5)", "x × x + x × 5", "x² + 5x"], ["−3(2x − 1)", "−3 × 2x + (−3) × (−1)", "−6x + 3"], ["2a(3a + b)", "2a × 3a + 2a × b", "6a² + 2ab"]],
      then=["Gardens: x(x + 5) = **x² + 5x** m² and 3(2x − 1) = **6x − 3** m²."]),
    I("Expanding and simplifying",
      "Expand each bracket, then collect like terms. Watch the sign in front of a bracket.",
      "x(x + 5) − 3(2x − 1) = x² + 5x − 6x + 3 = **x² − x + 3**.",
      "A minus in front of a bracket changes the sign of EVERY term inside: −(4 − y) = −4 + y."),
    Y("Letter outside",
      ex("m8u02s3t02", "Expand m(m − 7).", "m^2-7m", "", "m² − 7m.", v="m", must=NB)),
    M("How do I expand and simplify?",
      "Multiply the term outside by every term inside, using the sign rules.",
      "Watch for x × x = x² and negative × negative = positive.",
      "Collect like terms (x² terms, x terms, numbers separately).",
      "Check with a number, e.g. x = 2."),
    W("A negative outside",
      "Expand −4(3p − 5).",
      [("−4 × 3p = −12p", ""), ("−4 × (−5) = +20", "negative × negative"), ("−12p + 20", "")],
      "−12p + 20", check="p = 1: −4 × (−2) = 8 and −12 + 20 = 8. ✓"),
    W("Two brackets subtracted",
      "Expand and simplify 5(x + 2) − 2(x − 3).",
      [("5x + 10", ""), ("−2(x − 3) = −2x + 6", "careful with the sign"), ("5x + 10 − 2x + 6 = 3x + 16", "")],
      "3x + 16", check="x = 0: 10 + 6 = 16. ✓"),
    W("Squared terms",
      "Expand and simplify 4(2x + 3x²) − x(6 + x).",
      [("8x + 12x²", ""), ("−6x − x²", ""), ("12x² − x² + 8x − 6x = 11x² + 2x", "")],
      "11x² + 2x"),
    W("Two letters",
      "Expand 3a(2b − a).",
      [("3a × 2b = 6ab", ""), ("3a × (−a) = −3a²", ""), ("6ab − 3a²", "")],
      "6ab − 3a²"),
    Y("Expand and simplify",
      ex("m8u02s3t03", "Expand and simplify 3(2y + 1) − (y − 4).", "5y+7", "−(y − 4) = −y + 4.", "6y + 3 − y + 4 = 5y + 7.", v="y", must=NB)),
    ER("Sign after a minus",
       "Expand and simplify 7 − 2(x − 5).",
       ["−2(x − 5) = −2x − 10", "7 − 2x − 10 = −2x − 3"],
       0,
       "−2 × (−5) = +10, not −10.",
       [("−2(x − 5) = −2x + 10", ""), ("7 − 2x + 10 = 17 − 2x", "")],
       "Find the first wrong line.", id="m8u02s3t04"),
    X("Missing the second sign change",
      "A negative outside multiplies EVERY term: −3(x − 4) = −3x + 12."),
    T("Grid method",
      "Draw a grid: outside term down the side, inside terms along the top – multiply into each box."),
    K("What to remember",
      "Multiply every term inside by the term outside.",
      "x × x = x²; follow the sign rules.",
      "A minus in front changes every sign inside.",
      "Collect like terms; check with a number."),
    stops=[
        (0, ex("m8u02s3k01", "Before you go on: area of the first garden, x(x + 5), without brackets.", "x^2+5x", "", "x² + 5x.", must=NB)),
        (4, ex("m8u02s3k02", "Expand −2(a + 6).", "-2a-12", "", "−2a − 12.", v="a", must=NB)),
        (9, ex("m8u02s3k03", "Expand and simplify 2(x + 4) + 3(x − 1).", "5x+5", "", "5x + 5.", must=NB)),
        (14, ex("m8u02s3k04", "Quick check: expand y(3 − y).", "3y-y^2", "", "3y − y².", v="y", must=NB)),
    ],
    practice={
        "req": [
            ex("m8u02s3r01", "Expand 6(x − 2).", "6x-12", "", "6x − 12.", must=NB),
            ex("m8u02s3r02", "Expand x(x + 9).", "x^2+9x", "", "x² + 9x.", must=NB),
            ex("m8u02s3r03", "Expand −5(y + 3).", "-5y-15", "", "−5y − 15.", v="y", must=NB),
            ex("m8u02s3r04", "Expand −(4 − t).", "t-4", "", "−4 + t.", v="t", must=NB),
            ex("m8u02s3r05", "Expand 2p(p − 5).", "2p^2-10p", "", "2p² − 10p.", v="p", must=NB),
            ex("m8u02s3r06", "Expand and simplify 4(a + 3) + 2(a − 1).", "6a+10", "", "6a + 10.", v="a", must=NB),
            ex("m8u02s3r07", "Expand and simplify 3(x + 5) − 2x.", "x+15", "", "x + 15.", must=NB),
            ex("m8u02s3r08", "Expand 3a(a + 2b).", "3a^2+6ab", "", "3a² + 6ab.", v="ab", must=NB),
        ],
        "prac": [
            ex("m8u02s3p01", "Expand and simplify 6(x − 1) − 4(x − 3).", "2x+6", "", "2x + 6.", must=NB),
            ex("m8u02s3p02", "Expand and simplify x(x + 4) − 2(x − 1).", "x^2+2x+2", "", "x² + 2x + 2.", must=NB),
            ex("m8u02s3p03", "Expand and simplify 5y(2 + y) − y(3 + 2y).", "3y^2+7y", "", "3y² + 7y.", v="y", must=NB),
            ex("m8u02s3p04", "The gardens: write x(x + 5) − 3(2x − 1) in its simplest form.", "x^2-x+3", "", "x² − x + 3.", must=NB),
            explain("m8u02s3p05", "Ali says −3(x − 2) = −3x − 6. Explain his mistake.", [("−3 × −2 = +6", ["\\+ ?6|positive|negative × negative|two negatives"])], 1, "−3 × (−2) = +6, so −3(x − 2) = −3x + 6.", ""),
            ex("m8u02s3p06", "Expand and simplify 2(3m − 4) − (m − 8).", "5m", "", "6m − 8 − m + 8 = 5m.", v="m", must=NB),
            mcq("m8u02s3p07", "Which expands to 12x − 8?", [("4(3x − 2)", True, ""), ("4(3x − 8)", False, ""), ("−4(2 − 3x)", True, "")], "", "Both 4(3x − 2) and −4(2 − 3x) work; the first is listed.", fixed=True),
            ex("m8u02s3p08", "Expand 4x(2x − 3y + 1).", "8x^2-12xy+4x", "", "8x² − 12xy + 4x.", v="xy", must=NB),
        ],
        "adv": [
            ex("m8u02s3a01", "* Advanced. Expand and simplify a(b + c) − b(a − c) − c(a + b).", "0", "", "ab + ac − ab + bc − ac − bc = 0.", v="abc", must=NB, diff="VH"),
            explain("m8u02s3a02", "* Advanced. Show that 3(n + 4) − 3(n − 2) is always 18.", [("3n + 12 − 3n + 6", ["12|6"]), ("n cancels → 18", ["18"])], 2, "3n + 12 − 3n + 6 = 18: the n terms cancel, so it is 18 for every n.", "", diff="H"),
            ex("m8u02s3a03", "* Advanced. Expand and simplify x²(x + 1) − x(x² − x).", "2x^2", "", "x³ + x² − x³ + x² = 2x².", must=NB, diff="H"),
        ],
        "more": [
            ex("m8u02s3m01", "Expand 3(4x + 1).", "12x+3", "", "12x + 3.", must=NB),
            ex("m8u02s3m02", "Expand x(5 − x).", "5x-x^2", "", "5x − x².", must=NB),
            ex("m8u02s3m03", "Expand −2(3 − y).", "2y-6", "", "−6 + 2y.", v="y", must=NB),
            ex("m8u02s3m04", "Expand and simplify 2(a + 1) + a.", "3a+2", "", "3a + 2.", v="a", must=NB),
            ex("m8u02s3m05", "Expand 4b(b − 1).", "4b^2-4b", "", "4b² − 4b.", v="b", must=NB),
            ex("m8u02s3m06", "Expand and simplify 5(x − 2) − 3(x − 4).", "2x+2", "", "2x + 2.", must=NB),
        ],
    },
)
# make the 'which expands to' question single-answer
NOTES[(2, "2.3")]["practice"]["prac"][6] = mcq("m8u02s3p07", "Which expands to 12x − 8?", [("4(3x − 2)", True, ""), ("4(3x − 8)", False, "4 × 8 = 32."), ("3(4x − 2)", False, "3 × 2 = 6.")], "", "4(3x − 2).")

# =====================================================================================================
# 2.4 Factorising
# =====================================================================================================
NOTES[(2, "2.4")] = L(
    H("Packing it back",
      "Expanding unpacks a bracket: 4(x + 3) = 4x + 12. **Factorising** packs it back up: 4x + 12 = 4(x + 3).",
      "Can you write 6y + 15 with a bracket? Try it before you read on."),
    R("HCF of numbers",
      "The highest common factor of 12 and 18 is 6.",
      qq=num("m8u02s4t01", "HCF of 20 and 35?", 5, "", "5.")),
    I("Taking out the HCF",
      "To **factorise**, find the **highest common factor** of all the terms and write it outside the bracket. Inside goes what each term is divided by.",
      table=[["Expression", "HCF", "Factorised"], ["6y + 15", "3", "3(2y + 5)"], ["x² + 7x", "x", "x(x + 7)"], ["12a − 8ab", "4a", "4a(3 − 2b)"], ["10p² + 15p", "5p", "5p(2p + 3)"]],
      then=["Check by expanding: 4a(3 − 2b) = 12a − 8ab. ✓"]),
    I("Fully factorised",
      "Use the **highest** common factor. 12x + 18 = 2(6x + 9) is factorised, but not **fully** – 6x and 9 still share 3. Fully: **6(2x + 3)**.",
      "If one term IS the HCF, a 1 is left inside: 5x + 5 = 5(x + 1); a² − a = a(a − 1)."),
    Y("Factorise",
      ex("m8u02s4t02", "Factorise 8x + 20 fully.", "4(2x+5)", "HCF of 8 and 20 is 4.", "4(2x + 5).", must=["\\("], formFb="Write it as a number times a bracket.")),
    M("How do I factorise fully?",
      "Find the HCF of the numbers.",
      "Find the letters (and lowest powers) that are in every term.",
      "Write the HCF outside; divide each term by it to fill the bracket.",
      "Check: expand to get back the original, and check nothing more is common inside."),
    W("Numbers only",
      "Factorise 18m − 24.",
      [("HCF of 18 and 24 = 6", ""), ("18m ÷ 6 = 3m; 24 ÷ 6 = 4", ""), ("6(3m − 4)", "")],
      "6(3m − 4)", check="6 × 3m − 6 × 4 = 18m − 24. ✓"),
    W("A letter in common",
      "Factorise y² − 9y.",
      [("both terms contain y", ""), ("y² ÷ y = y; 9y ÷ y = 9", ""), ("y(y − 9)", "")],
      "y(y − 9)"),
    W("Number and letter",
      "Factorise 14ab + 21a².",
      [("HCF of 14 and 21 = 7; both contain a", ""), ("HCF = 7a", ""), ("14ab ÷ 7a = 2b; 21a² ÷ 7a = 3a", ""), ("7a(2b + 3a)", "")],
      "7a(2b + 3a)"),
    W("Three terms",
      "Factorise 6x² + 9x − 3.",
      [("HCF = 3 (not x – the 3 has no x)", ""), ("3(2x² + 3x − 1)", "")],
      "3(2x² + 3x − 1)"),
    Y("Letters",
      ex("m8u02s4t03", "Factorise 5n² + 15n fully.", "5n(n+3)", "HCF 5n.", "5n(n + 3).", v="n", must=["\\("], formFb="Take out the HCF, including the letter.")),
    ER("Not fully factorised",
       "Factorise 16x − 24 fully.",
       ["HCF of 16 and 24 is 4", "16x − 24 = 4(4x − 6)"],
       0,
       "4 is a common factor but not the HIGHEST: 4x and 6 still share 2. The HCF of 16 and 24 is 8.",
       [("HCF is 8", ""), ("16x − 24 = 8(2x − 3)", "")],
       "Find the first wrong line.", id="m8u02s4t04"),
    X("Forgetting the 1",
      "a² + a = a(a + 1), not a(a): a ÷ a = 1."),
    T("Expand to check",
      "Factorising and expanding are inverses – always expand your answer to check."),
    K("What to remember",
      "Factorising is the reverse of expanding.",
      "Take out the HIGHEST common factor (numbers and letters).",
      "Divide each term by the HCF to fill the bracket.",
      "Check by expanding; check nothing else is common."),
    stops=[
        (0, ex("m8u02s4k01", "Before you go on: write 6y + 15 with a bracket.", "3(2y+5)", "Common factor of 6 and 15.", "3(2y + 5).", v="y", must=["\\("])),
        (4, ex("m8u02s4k02", "Factorise x² + 4x.", "x(x+4)", "", "x(x + 4).", must=["\\("])),
        (9, ex("m8u02s4k03", "Factorise 9a − 9.", "9(a-1)", "", "9(a − 1).", v="a", must=["\\("])),
        (14, ex("m8u02s4k04", "Quick check: factorise 12pq + 8p fully.", "4p(3q+2)", "", "4p(3q + 2).", v="pq", must=["\\("])),
    ],
    practice={
        "req": [
            ex("m8u02s4r01", "Factorise 5x + 10.", "5(x+2)", "", "5(x + 2).", must=["\\("]),
            ex("m8u02s4r02", "Factorise 12y − 18.", "6(2y-3)", "", "6(2y − 3).", v="y", must=["\\("]),
            ex("m8u02s4r03", "Factorise m² − 3m.", "m(m-3)", "", "m(m − 3).", v="m", must=["\\("]),
            ex("m8u02s4r04", "Factorise 7a + 7.", "7(a+1)", "", "7(a + 1).", v="a", must=["\\("]),
            ex("m8u02s4r05", "Factorise 20 − 15t.", "5(4-3t)", "", "5(4 − 3t).", v="t", must=["\\("]),
            ex("m8u02s4r06", "Factorise 6x² + 2x.", "2x(3x+1)", "", "2x(3x + 1).", must=["\\("]),
            mcq("m8u02s4r07", "Which is fully factorised?", [("9(2x + 3)", True, ""), ("3(6x + 9)", False, "6x and 9 share 3."), ("9(2x + 6)", False, "")], "", ""),
            ex("m8u02s4r08", "Factorise ab + ac.", "a(b+c)", "", "a(b + c).", v="abc", must=["\\("]),
        ],
        "prac": [
            ex("m8u02s4p01", "Factorise 24x − 36 fully.", "12(2x-3)", "", "12(2x − 3).", must=["\\("]),
            ex("m8u02s4p02", "Factorise 15p² − 10pq fully.", "5p(3p-2q)", "", "5p(3p − 2q).", v="pq", must=["\\("]),
            ex("m8u02s4p03", "Factorise 4x² + 8x − 12 fully.", "4(x^2+2x-3)", "", "4(x² + 2x − 3).", must=["\\("]),
            ex("m8u02s4p04", "Factorise y³ + y² fully.", "y^2(y+1)", "HCF y².", "y²(y + 1).", v="y", must=["\\("]),
            explain("m8u02s4p05", "Explain why 6(4n + 2) is not fully factorised, and finish it.", [("4n and 2 share 2", ["share|common|2"]), ("12(2n + 1)", ["12 ?\\(2n ?\\+ ?1\\)"])], 2, "4n and 2 still have a common factor 2. Fully factorised: 12(2n + 1).", ""),
            ex("m8u02s4p06", "A rectangle has area 6x + 9. Its width is 3. Write its length.", "2x+3", "", "2x + 3."),
            ex("m8u02s4p07", "Factorise 18ab² − 27a²b fully.", "9ab(2b-3a)", "", "9ab(2b − 3a).", v="ab", must=["\\("], diff="H"),
            num("m8u02s4p08", "Use factorising: 37 × 23 + 37 × 77 = ?", 3700, "37(23 + 77).", "37 × 100 = 3700."),
        ],
        "adv": [
            explain("m8u02s4a01", "* Advanced. Show that the sum of any 5 consecutive integers is a multiple of 5.", [("n + (n+1) + … = 5n + 10", ["5n ?\\+ ?10"]), ("= 5(n + 2)", ["5 ?\\(n ?\\+ ?2\\)"])], 2, "n + (n + 1) + (n + 2) + (n + 3) + (n + 4) = 5n + 10 = 5(n + 2), a multiple of 5.", "", diff="VH"),
            ex("m8u02s4a02", "* Advanced. Factorise 2πr² + 2πrh fully (use p for π).", "2pr(r+h)", "", "2πr(r + h).", v="prh", must=["\\("], diff="H"),
            num("m8u02s4a03", "* Advanced. Use factorising to work out 8.5 × 47 + 8.5 × 53.", 850, "", "8.5 × 100 = 850.", diff="H"),
        ],
        "more": [
            ex("m8u02s4m01", "Factorise 3x + 12.", "3(x+4)", "", "3(x + 4).", must=["\\("]),
            ex("m8u02s4m02", "Factorise 10y − 5.", "5(2y-1)", "", "5(2y − 1).", v="y", must=["\\("]),
            ex("m8u02s4m03", "Factorise a² + 6a.", "a(a+6)", "", "a(a + 6).", v="a", must=["\\("]),
            ex("m8u02s4m04", "Factorise 8b − 12b².", "4b(2-3b)", "", "4b(2 − 3b).", v="b", must=["\\("]),
            ex("m8u02s4m05", "Factorise 14 + 21x.", "7(2+3x)", "", "7(2 + 3x).", must=["\\("]),
            ex("m8u02s4m06", "Factorise xy − x.", "x(y-1)", "", "x(y − 1).", v="xy", must=["\\("]),
        ],
    },
)

# =====================================================================================================
# 2.5 Constructing and solving equations
# =====================================================================================================
NOTES[(2, "2.5")] = L(
    H("Two phone plans",
      "Plan A costs **$20 a month plus $3 per GB**. Plan B costs **$8 a month plus $5 per GB**.",
      "For how many GB do the plans cost the same? Try it before you read on."),
    R("Two-step equations",
      "3x + 5 = 26 → 3x = 21 → x = 7.",
      qq=num("m8u02s5t01", "Solve 4y − 9 = 23.", 8, "", "4y = 32, y = 8.")),
    I("Unknowns on both sides",
      "Plans: 20 + 3g = 8 + 5g. The unknown is on both sides. Remove it from one side first – usually the side with the **smaller** coefficient:",
      table=[["Step", "Working", "Why"], ["1", "20 + 3g − 3g = 8 + 5g − 3g", "subtract 3g from both sides"], ["2", "20 = 8 + 2g", ""], ["3", "12 = 2g", "subtract 8"], ["4", "g = 6", "divide by 2"]],
      then=["At 6 GB both plans cost $38. Check: 20 + 18 = 38 and 8 + 30 = 38. ✓"]),
    I("Equations with brackets",
      "Expand the brackets first, then solve: 4(x − 3) = 2(x + 5) → 4x − 12 = 2x + 10 → 2x = 22 → **x = 11**.",
      "Negative solutions and fractions are fine: 5x + 9 = 2x → 3x = −9 → x = −3."),
    Y("Both sides",
      num("m8u02s5t02", "Solve 7x − 4 = 3x + 16.", 5, "Subtract 3x from both sides.", "4x = 20, x = 5.", errs=[(3, "7x − 3x = 4x, and 16 + 4 = 20.")])),
    M("How do I solve harder equations?",
      "Expand any brackets.",
      "Collect the unknowns on one side (subtract the smaller x-term from both sides).",
      "Collect the numbers on the other side.",
      "Divide to find x; check in the ORIGINAL equation."),
    W("Brackets on both sides",
      "Solve 3(2x + 1) = 4(x + 5).",
      [("6x + 3 = 4x + 20", "expand"), ("2x + 3 = 20", "subtract 4x"), ("2x = 17", "subtract 3"), ("x = 8.5", "")],
      "x = 8.5", check="3(18) = 54 and 4(13.5) = 54. ✓"),
    W("A negative answer",
      "Solve 2x + 11 = 5x + 26.",
      [("11 = 3x + 26", "subtract 2x"), ("−15 = 3x", "subtract 26"), ("x = −5", "")],
      "x = −5", check="−10 + 11 = 1 and −25 + 26 = 1. ✓"),
    W("Constructing from a shape",
      "The angles of a triangle are x, 2x + 10 and 3x − 10 degrees. Find x.",
      [("x + 2x + 10 + 3x − 10 = 180", "angle sum"), ("6x = 180", ""), ("x = 30", "")],
      "x = 30 (angles 30°, 70°, 80°)"),
    W("Think of a number",
      "I think of a number, multiply by 4 and subtract 7. I get the same as when I double it and add 9. What is it?",
      [("4n − 7 = 2n + 9", ""), ("2n = 16", ""), ("n = 8", "")],
      "8"),
    Y("Brackets",
      num("m8u02s5t03", "Solve 5(x − 2) = 3(x + 4).", 11, "Expand both sides first.", "5x − 10 = 3x + 12 → 2x = 22 → x = 11.")),
    ER("Moving a term without changing its sign",
       "Solve 6x − 5 = 2x + 15.",
       ["6x + 2x = 15 − 5", "8x = 10", "x = 1.25"],
       0,
       "Subtracting 2x from both sides gives 6x − 2x; adding 5 gives 15 + 5. Do the SAME to both sides.",
       [("6x − 2x = 15 + 5", ""), ("4x = 20", ""), ("x = 5", "")],
       "Find the first wrong line.", id="m8u02s5t04"),
    X("'Moving' terms",
      "Think 'do the same to both sides' instead of 'move it across' – it stops sign mistakes."),
    T("Check in the original",
      "Substitute into the ORIGINAL equation: both sides should give the same number."),
    K("What to remember",
      "Expand brackets first.",
      "Get the unknown on one side by subtracting the smaller term.",
      "Do the same to both sides at every step.",
      "Check the answer in the original equation."),
    stops=[
        (0, num("m8u02s5k01", "Before you go on: for g gigabytes, two phone plans cost the same when 20 + 3g = 8 + 5g. Find g.", 6, "Subtract 3g, then 8.", "Take away 3g: 20 = 8 + 2g. So 2g = 12 and g = 6.")),
        (4, num("m8u02s5k02", "Solve 9x = 4x + 35.", 7, "", "Take away 4x: 5x = 35, so x = 7.")),
        (9, num("m8u02s5k03", "Solve 2(x + 6) = 30.", 9, "", "Divide by 2: x + 6 = 15, so x = 9.")),
        (14, num("m8u02s5k04", "Quick check: solve x + 13 = 4x + 1.", 4, "", "Take away x and 1: 12 = 3x, so x = 4.")),
    ],
    practice={
        "req": [
            num("m8u02s5r01", "Solve 5x + 3 = 2x + 18.", 5, "", "5."),
            num("m8u02s5r02", "Solve 8y − 7 = 3y + 13.", 4, "", "4."),
            num("m8u02s5r03", "Solve 3(a + 4) = 27.", 5, "", "5."),
            num("m8u02s5r04", "Solve 2(x − 1) = x + 5.", 7, "", "7."),
            num("m8u02s5r05", "Solve 4x + 9 = x.", -3, "", "−3."),
            num("m8u02s5r06", "Solve 6(b − 2) = 4(b + 1).", 8, "", "8."),
            num("m8u02s5r07", "Solve 10 − 2x = 3x − 15.", 5, "", "5."),
            num("m8u02s5r08", "Solve 7m − 3 = 5m + 2.", 2.5, "", "2.5."),
        ],
        "prac": [
            num("m8u02s5p01", "A rectangle has length 3x − 1 and width x + 3. It is a square. Find x.", 2, "Sides equal.", "2."),
            num("m8u02s5p02", "Solve 4(2x − 3) − 3(x − 1) = 11.", 4, "", "5x − 9 = 11 → x = 4."),
            num("m8u02s5p03", "Gym A: $30 + $4 per visit. Gym B: $6 per visit. After how many visits do they cost the same?", 15, "30 + 4v = 6v.", "15."),
            num("m8u02s5p04", "The perimeter of a triangle with sides x, x + 4 and 2x − 1 is 35. Find x.", 8, "4x + 3 = 35.", "8."),
            num("m8u02s5p05", "Solve (x + 7)/2 = x − 1.", 9, "× 2 first.", "x + 7 = 2x − 2 → x = 9."),
            explain("m8u02s5p06", "Explain why it is usually easier to subtract the smaller x-term in 3x + 8 = 7x − 4.", [("keeps x positive / avoids negatives", ["positive|negative|avoid"])], 1, "Subtracting 3x gives 8 = 4x − 4 with a positive x-term, so there are fewer negatives to deal with.", ""),
            num("m8u02s5p07", "Ages: Mia is 3 times as old as Leo. In 8 years she will be twice as old. How old is Leo now?", 8, "3L + 8 = 2(L + 8).", "8."),
            num("m8u02s5p08", "Solve 0.5x + 3 = 2x − 6.", 6, "", "6."),
        ],
        "adv": [
            num("m8u02s5a01", "* Advanced. Solve 3(x + 2) − 2(x − 5) = 4(x − 1).", 6.666666666666667, "x + 16 = 4x − 4.", "3x = 20, x = 20/3 ≈ 6.67.", tol=0.01, diff="VH"),
            num("m8u02s5a02", "* Advanced. The mean of x, 2x + 3 and 4x − 6 is 13. Find x.", 6, "Sum = 39.", "7x − 3 = 39 → x = 6.", diff="H"),
            explain("m8u02s5a03", "* Advanced. Show that 2(x + 3) = 2x + 5 has no solution.", [("2x + 6 = 2x + 5", ["2x ?\\+ ?6"]), ("6 = 5 impossible", ["6 ?= ?5|impossible|never|no solution|false"])], 2, "Expanding gives 2x + 6 = 2x + 5; subtracting 2x gives 6 = 5, which is never true.", "", diff="VH"),
        ],
        "more": [
            num("m8u02s5m01", "Solve 3x + 1 = x + 9.", 4, "", "4."),
            num("m8u02s5m02", "Solve 6y = 2y + 28.", 7, "", "7."),
            num("m8u02s5m03", "Solve 4(x − 3) = 8.", 5, "", "5."),
            num("m8u02s5m04", "Solve 5x − 2 = 3x − 10.", -4, "", "−4."),
            num("m8u02s5m05", "Solve 2(x + 5) = 3(x + 1).", 7, "", "7."),
            num("m8u02s5m06", "Solve 9 − x = x + 1.", 4, "", "4."),
        ],
    },
)

# =====================================================================================================
# 2.6 Inequalities
# =====================================================================================================
NOTES[(2, "2.6")] = L(
    H("Lift limit",
      "A lift says: **maximum 8 people**. A ride at a fair says: **riders must be at least 140 cm and under 195 cm**.",
      "Can exactly 8 people use the lift? Can someone of exactly 140 cm ride? Exactly 195 cm? How would you write the rules in maths? Try it before you read on."),
    R("< and >",
      "x > 3: x is greater than 3 (3 not included) – open circle.",
      qq=mcq("m8u02s6t01", "Which number satisfies x < −1?", [("−4", True, ""), ("−1", False, "Not included."), ("0", False, "")], "", "")),
    I("≤ and ≥",
      "**≤** means 'less than or equal to'; **≥** means 'greater than or equal to'. The boundary IS included – shown with a **closed (filled) circle**.",
      table=[["Words", "Inequality", "Circle"], ["at most 8", "p ≤ 8", "closed at 8"], ["at least 140", "h ≥ 140", "closed at 140"], ["under 195", "h < 195", "open at 195"], ["more than 3", "x > 3", "open at 3"]],
      fig=INEQ(min=-3, max=6, a=2, ca=True, dir="right"),
      then=["The number line shows x ≥ 2."]),
    I("Intervals",
      "Two conditions together make an interval: the ride rule is **140 ≤ h < 195** – closed circle at 140, open circle at 195.",
      fig=INEQ(min=-4, max=5, a=-2, b=3, ca=True),
      then=["This line shows −2 ≤ x < 3. Its integer values are −2, −1, 0, 1, 2.",
            "You can also **solve** inequalities like equations: 3x + 2 ≤ 17 → 3x ≤ 15 → x ≤ 5."]),
    Y("Integers",
      num("m8u02s6t02", "How many integers satisfy −3 < x ≤ 2?", 5, "−3 is excluded, 2 is included.", "−2, −1, 0, 1, 2.", errs=[(6, "−3 is not included (<)."), (4, "2 is included (≤).")])),
    M("How do I write, show and solve inequalities?",
      "Decide whether each boundary is included (≤, ≥, closed circle) or not (<, >, open circle).",
      "For an interval write a ≤ x < b in order, smallest on the left.",
      "Solve like an equation: do the same to both sides (adding, subtracting, dividing by a positive number).",
      "Test a value from your answer in the original inequality."),
    W("Words to symbols",
      "A parcel must weigh at least 0.5 kg and at most 20 kg. Write an inequality for its mass m.",
      [("at least 0.5 → m ≥ 0.5", "included"), ("at most 20 → m ≤ 20", "included"), ("0.5 ≤ m ≤ 20", "")],
      "0.5 ≤ m ≤ 20"),
    W("Reading a number line",
      "A number line shows an open circle at −1, a closed circle at 4, joined. Write the inequality.",
      [("open at −1 → −1 < x", ""), ("closed at 4 → x ≤ 4", "")],
      "−1 < x ≤ 4",
      fig=INEQ(min=-3, max=6, a=-1, b=4, cb=True)),
    W("Solving",
      "Solve 5x − 3 > 2x + 9.",
      [("3x − 3 > 9", "subtract 2x"), ("3x > 12", "add 3"), ("x > 4", "divide by 3")],
      "x > 4", check="x = 5: 22 > 19 ✓; x = 4: 17 > 17 ✗. ✓"),
    W("Integer solutions",
      "Find the integers n with 7 ≤ 2n + 1 < 15.",
      [("6 ≤ 2n < 14", "subtract 1 from every part"), ("3 ≤ n < 7", "divide every part by 2"), ("n = 3, 4, 5, 6", "")],
      "3, 4, 5, 6"),
    Y("Solve",
      mcq("m8u02s6t03", "Solve 4x + 7 ≤ 31.", [("x ≤ 6", True, ""), ("x ≥ 6", False, "Keep the sign the same."), ("x ≤ 9.5", False, "")], "", "")),
    ER("Wrong circle",
       "Show 'x is at least −2' on a number line.",
       ["at least −2 means x > −2", "open circle at −2, arrow right"],
       0,
       "'At least' includes −2: x ≥ −2, so the circle at −2 is closed (filled).",
       [("x ≥ −2", ""), ("closed circle at −2, arrow right", "")],
       "Find the first wrong line.", id="m8u02s6t04"),
    X("Open vs closed",
      "≤ and ≥ → closed circle (included); < and > → open circle (not included)."),
    T("Real life",
      "Age limits, speed limits, weight limits and temperature ranges are all inequalities."),
    K("What to remember",
      "≤, ≥ include the boundary (closed circle); <, > don't (open circle).",
      "Intervals: a ≤ x < b, smallest on the left.",
      "Solve like an equation (with positive multipliers).",
      "List integers carefully at each boundary."),
    stops=[
        (0, mcq("m8u02s6k01", "Before you go on: 'maximum 8 people' means …", [("p ≤ 8 – exactly 8 is allowed", True, ""), ("p < 8 – 8 is not allowed", False, "")], "", "")),
        (4, mcq("m8u02s6k02", "x ≥ 3 is shown with …", [("a closed circle at 3", True, ""), ("an open circle at 3", False, "")], "", "")),
        (9, num("m8u02s6k03", "Largest integer with x < 4.5?", 4, "", "4.")),
        (14, mcq("m8u02s6k04", "Quick check: solve 2x − 1 ≥ 9.", [("x ≥ 5", True, ""), ("x ≥ 4", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m8u02s6r01", "'At most 30' as an inequality:", [("x ≤ 30", True, ""), ("x < 30", False, ""), ("x ≥ 30", False, "")], "", ""),
            mcq("m8u02s6r02", "'More than 12' as an inequality:", [("x > 12", True, ""), ("x ≥ 12", False, "")], "", ""),
            num("m8u02s6r03", "How many integers satisfy 1 ≤ x ≤ 6?", 6, "", "6."),
            num("m8u02s6r04", "How many integers satisfy −2 < x < 3?", 4, "", "4."),
            mcq("m8u02s6r05", "Solve x + 5 > 12.", [("x > 7", True, ""), ("x > 17", False, "")], "", ""),
            mcq("m8u02s6r06", "Solve 3x ≤ 21.", [("x ≤ 7", True, ""), ("x ≥ 7", False, "")], "", ""),
            num("m8u02s6r07", "Smallest integer with x ≥ −4?", -4, "", "−4."),
            mcq("m8u02s6r08", "Closed circle at 0, open at 5, joined:", [("0 ≤ x < 5", True, ""), ("0 < x ≤ 5", False, "")], "", "", fig=INEQ(min=-2, max=7, a=0, b=5, ca=True)),
        ],
        "prac": [
            mcq("m8u02s6p01", "Solve 6x − 4 < 2x + 12.", [("x < 4", True, ""), ("x < 2", False, ""), ("x > 4", False, "")], "", ""),
            num("m8u02s6p02", "Largest integer with 3(x + 2) ≤ 25?", 6, "x ≤ 19/3 ≈ 6.33.", "6."),
            short("m8u02s6p03", "List the integers with 5 < 2n + 1 ≤ 11.", ["3, 4, 5", "3,4,5", "/^\\s*3\\s*,\\s*4\\s*,\\s*5\\s*$/"], "4 < 2n ≤ 10.", "3, 4, 5."),
            mcq("m8u02s6p04", "A child pays half price if aged at least 4 and under 16. Which is right?", [("4 ≤ a < 16", True, ""), ("4 < a ≤ 16", False, ""), ("4 ≤ a ≤ 16", False, "")], "", ""),
            explain("m8u02s6p05", "Explain the difference between x < 3 and x ≤ 3, with an example.", [("≤ includes 3", ["includ|equal"]), ("example 3", ["\\b3\\b"])], 2, "x ≤ 3 includes 3 itself; x < 3 doesn't. For example, 3 satisfies x ≤ 3 but not x < 3.", ""),
            num("m8u02s6p06", "x is an integer with 2x > 7 and x ≤ 6. How many values?", 3, "x > 3.5.", "4, 5, 6.", diff="H"),
            mcq("m8u02s6p07", "Solve (x − 1)/2 ≥ 3.", [("x ≥ 7", True, ""), ("x ≥ 5", False, ""), ("x ≥ 2.5", False, "")], "", ""),
            num("m8u02s6p08", "Smallest integer that satisfies 4x + 3 > 22?", 5, "x > 4.75.", "5."),
        ],
        "adv": [
            num("m8u02s6a01", "* Advanced. How many integers satisfy both x > −3 and 2x − 1 ≤ 7?", 7, "x ≤ 4.", "−2 … 4: 7 values.", diff="H"),
            explain("m8u02s6a02", "* Advanced. Solve −2x > 6, explaining what happens to the inequality sign.", [("divide by −2", ["−2|-2|negative"]), ("sign reverses → x < −3", ["x ?< ?−3|x ?< ?-3|revers|flip"])], 2, "Dividing by a negative reverses the inequality: −2x > 6 → x < −3 (test x = −4: 8 > 6 ✓).", "", diff="VH"),
            short("m8u02s6a03", "* Advanced. Write the inequality for the integers −1, 0, 1, 2 using ≤ and <.", ["-1≤x<3", "−1≤x<3", "-1 ≤ x < 3", "−1 ≤ x < 3"], "", "−1 ≤ x < 3.", diff="H"),
        ],
        "more": [
            mcq("m8u02s6m01", "'At least 5':", [("x ≥ 5", True, ""), ("x > 5", False, "")], "", ""),
            num("m8u02s6m02", "Integers with 0 < x ≤ 4?", 4, "", "4."),
            mcq("m8u02s6m03", "Solve x − 3 ≤ 8.", [("x ≤ 11", True, ""), ("x ≤ 5", False, "")], "", ""),
            num("m8u02s6m04", "Largest integer with x ≤ −2.5?", -3, "", "−3."),
            mcq("m8u02s6m05", "≥ uses a …", [("closed circle", True, ""), ("open circle", False, "")], "", ""),
            mcq("m8u02s6m06", "Solve 5x > 35.", [("x > 7", True, ""), ("x < 7", False, "")], "", ""),
        ],
    },
)

# objectives: tag every question in a lesson with its objective
for (_u, _s), _L in NOTES.items():
    _o = {"2.1": "O1", "2.2": "O2", "2.3": "O3", "2.4": "O4", "2.5": "O5", "2.6": "O6"}[_s]
    for _k in ("req", "prac", "adv", "more"):
        for _q in (_L.get("practice") or {}).get(_k, []):
            _q["obj"] = _o


# =====================================================================================================
# Pictures (Dec 2026 review): area models for expanding (empty cells) and factorising (sides '?'); bar models for equations;
# function machines for 'make x the subject', substitution and written expressions; shapes with algebraic sides.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs


def _terms(t):
    """'x + 9' -> ['x', '+ 9'];  '3m − 4' -> ['3m', '− 4']"""
    parts = _re.findall(r"([+−]?)\s*([^+−]+)", t.strip())
    return [(f"{s} " if s and i else ("−" if s == "−" else "")) + v.strip() for i, (s, v) in enumerate(parts)]


def AREA(side, top, cells=None):
    return {"kind": "areamodel", "side": [side], "top": top, "cells": [cells or [""] * len(top)]}


def MACH(inp, ops, out="?"):
    return {"kind": "machine", "inp": inp, "ops": ops, "out": out}


def _lin(t, v):
    """bar segments for 'ax ± b' or 'k(ax ± b)' with positive numbers only; None otherwise"""
    t = t.strip()
    m = _re.fullmatch(rf"(\d*){v}(?: \+ (\d+))?", t)
    if m:
        a = int(m[1] or 1); b = int(m[2] or 0)
        if a <= 8: return [{"t": v, "w": 1.4}] * a + ([{"t": str(b), "w": 1.2, "c": 1}] if b else [])
    m = _re.fullmatch(rf"(\d+)\({v} \+ (\d+)\)", t)
    if m and int(m[1]) <= 4: return [{"t": v, "w": 1.2}, {"t": m[2], "w": 1, "c": 1}] * int(m[1])
    m = _re.fullmatch(rf"(\d*){v} − (\d+)", t)
    if m and int(m[1] or 1) <= 8: return [{"t": v, "w": 1.4}] * int(m[1] or 1) + [{"t": f"− {m[2]}", "w": 1.2, "c": 3}]
    m = _re.fullmatch(rf"(\d+)\({v} − (\d+)\)", t)
    if m and int(m[1]) <= 4: return [{"t": v, "w": 1.2}, {"t": f"− {m[2]}", "w": 1, "c": 3}] * int(m[1])
    m = _re.fullmatch(r"(\d+)", t)
    if m: return [{"t": t, "w": 4, "c": 2}]
    return None


_OPS = [(r"^square(?: [a-z])?$|^multiplied by itself$", "square"), (r"^cube$", "cube"), (r"^subtract (\d+)(?: from \w+)?$", "− {0}"), (r"^add (\d+)(?: to \w+)?$", "+ {0}"),
        (r"^multiply by (−?\d+)$", "× {0}"), (r"^divide (?:the result )?by (\d+)$", "÷ {0}"), (r"^take (\d+) from \w+$", "− {0}"), (r"^(\d+) less than half of \w$", "÷ 2|− {0}")]


def _say(text):
    ops = []
    for part in _re.split(r",? then ", text):
        part = _re.sub(r"^[a-z] ", "", part.strip()) if _re.match(r"^[a-z] (multiplied|squared)", part.strip()) else part.strip()
        for rx, fmt in _OPS:
            m = _re.match(rx, part)
            if m: ops += fmt.format(*m.groups()).split("|"); break
        else: return None
    return ops


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^Expand (?:and simplify )?(.+?)\.$", p)
    if m:
        br = _re.findall(r"([+−]?\s*[\dA-Za-z²]*)\(([^)]+)\)", m[1])
        items = []
        for k, inside in br[:2]:
            k = k.replace(" ", "") or "1"
            k = {"−": "−1", "+": "1"}.get(k, k.lstrip("+"))
            items.append(AREA(k, _terms(inside)))
        if len(items) == 1 and len(br) == 1: return items[0]
        if len(items) == 2 and len(br) == 2: return {"kind": "row", "items": items}
    m = _re.match(r"^Factorise (.+?)(?: fully)?\.$", p)
    if m and "(" not in m[1]:
        cells = [t.replace("− ", "−").replace("+ ", "") for t in _terms(m[1])]
        if len(cells) <= 3: return AREA("?", ["?"] * len(cells), cells)
    m = _re.match(r"^Solve ([^=]+) = ([^.=]+)\.$", p)
    if m:
        v = (_re.findall(r"[a-z]", m[0][6:]) or ["x"])[0]
        L, R = _lin(m[1], v), _lin(m[2], v)
        if L and R:
            L, R = [dict(x) for x in L], [dict(x) for x in R]
            tl, tr = sum(x["w"] for x in L), sum(x["w"] for x in R)
            short = R if tr < tl else L; gap = abs(tl - tr); last = [x for x in short if x.get("c")]
            if last and gap: last[-1]["w"] = round(last[-1]["w"] + gap, 2)   # the two sides are equal, so the bars are the same length
            return {"kind": "bars", "rows": [{"label": m[1].strip(), "segs": L}, {"label": m[2].strip(), "segs": R}]}
    m = _re.match(r"^Make ([a-z]) the subject of ([A-Za-z]) = (.+?)\.?$", p)
    if m:
        x, y, rhs = m[1], m[2], m[3].replace(" ", "")
        f = {f"{x}+7": ["+ 7"], f"5{x}+2": ["× 5", "+ 2"], f"({x}−3)/4": ["− 3", "÷ 4"], f"{x}−4": ["− 4"], f"2π{x}": ["× 2π"], f"{x}a": ["× a"], f"m{x}": ["× m"],
             f"π{x}²": ["square", "× π"], f"u+a{x}": ["× a", "+ u"]}.get(rhs)
        if f: return MACH(x, f, y)
    m = _re.match(r"^y = (\d*)x(²?) ([+−]) (\d+)\. (?:x = (−?\d+)\. y\?|Find y when x = (−?\d+)\.)$", p)
    if m:
        ops = (["square"] if m[2] else []) + ([f"× {m[1]}"] if m[1] else []) + [f"{m[3]} {m[4]}"]
        return MACH(m[5] or m[6], ops)
    m = _re.match(r"^F = 1\.8C \+ 32\. Find F when C = (\d+)\.$", p) or _re.search(r"Work out F when C = (\d+)", p)
    if m: return MACH(m[1], ["× 1.8", "+ 32"], "F")
    m = _re.match(r"^Write: '(.+)'\.?$", p)
    if m:
        ops = _say(m[1]); v = (_re.findall(r"\b([a-z])\b", m[1]) or ["x"])[0]
        if ops: return MACH(v, ops)
    return None


add_figs(NOTES, {
    "m8u02s1r07": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["2y", "2y", "", ""], "right": [0, 1, 2, 3]},
    "m8u02s1p03": {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": ["x + 4", "3", "", ""], "right": [0, 1, 2, 3]},
    "m8u02s1a03": {"kind": "solid", "solid": "cuboid", "labels": {"a": "2x", "b": "x", "c": "3"}},
    "m8u02s1a01": {"kind": "bars", "rows": [{"label": "three consecutive integers", "segs": [{"t": "n", "w": 2}, {"t": "n + 1", "w": 2}, {"t": "n + 2", "w": 2}]}]},
    "m8u02s1m05": {"kind": "bars", "rows": [{"label": "", "segs": [{"t": "6", "w": 1}] * 3 + [{"t": "… n bags", "w": 2}, {"t": "4 loose", "w": 1.5, "c": 1}]}]},
    "m8u02s1r04": {"kind": "bars", "rows": [{"label": "7 boxes", "segs": [{"t": "n", "w": 1}] * 7}, {"label": "broken", "segs": [{"t": "3", "w": 1, "c": 1}]}]},
    "m8u02s2r02": {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": ["l", "6", "", ""], "right": [0, 1, 2, 3], "note": "area 48"},
    "m8u02s2m02": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["s", "", "", ""], "right": [0, 1, 2, 3], "note": "perimeter 30"},
    "m8u02s2p04": MACH("h", ["× 20", "+ 35"], "135"), "m8u02s2m06": MACH("h", ["× 8", "+ 5"], "45"),
    "m8u02s4p06": AREA("3", ["?"], ["6x + 9"]), "m8u02s4p08": AREA("37", ["23", "77"]), "m8u02s4a03": AREA("8.5", ["47", "53"]),
    "m8u02s5p01": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["3x − 1", "x + 3", "", ""], "right": [0, 1, 2, 3]},
    "m8u02s5p04": {"kind": "shape", "pts": [[0, 0], [6, 0], [2, 4]], "s": ["2x − 1", "x + 4", "x"], "note": "perimeter 35"},
    "m8u02s5p03": {"kind": "bars", "rows": [{"label": "Gym A", "segs": [{"t": "$30", "w": 3, "c": 1}, {"t": "$4 a visit", "w": 3}]}, {"label": "Gym B", "segs": [{"t": "$6 a visit", "w": 4}]}]},
    "m8u02s5p05": MACH("x", ["+ 7", "÷ 2"], "x − 1"),
    "m8u02s1p08": MACH("m", ["− 1", "cube"]), "m8u02s2p08": MACH("t", ["square", "× 5"], "125"), "m8u02s2p07": MACH("h", ["× b", "÷ 2"], "A"),
    "m8u02s2p06": MACH("b", ["+ 10", "÷ 2"], "7"), "m8u02s3p04": {"kind": "row", "items": [AREA("x", ["x", "+ 5"]), AREA("−3", ["2x", "− 1"])]},
    "m8u02s3a02": {"kind": "row", "items": [AREA("3", ["n", "+ 4"]), AREA("−3", ["n", "− 2"])]}, "m8u02s5a03": AREA("2", ["x", "+ 3"]),
    "m8u02s3p05": AREA("−3", ["x", "− 2"]), "m8u02s4p05": AREA("6", ["4n", "+ 2"]), "m8u02s4a02": AREA("?", ["?", "?"], ["2πr²", "2πrh"]),
    "m8u02s1p01": {"kind": "bars", "rows": [{"label": "taxi fare", "segs": [{"t": "$3", "w": 1.5, "c": 1}, {"t": "$1.50 for each of d km", "w": 5}]}]},
    "m8u02s2p05": {"kind": "bars", "rows": [{"label": "cost C", "segs": [{"t": "$25 joining", "w": 2.5, "c": 1}, {"t": "$12 for each of m months", "w": 5}]}]},
    "m8u02s5p07": {"kind": "bars", "rows": [{"label": "Leo now", "segs": [{"t": "x", "w": 1.5}]}, {"label": "Mia now", "segs": [{"t": "x", "w": 1.5}] * 3}]},
    "m8u02s5a02": {"kind": "bars", "rows": [{"label": "three numbers", "segs": [{"t": "x", "w": 1.5}, {"t": "2x + 3", "w": 2.5}, {"t": "4x − 6", "w": 3}]}], "note": "mean 13"},
    "m8u02s6r07": {"kind": "numline", "min": -8, "max": 2, "step": 1}, "m8u02s6m04": {"kind": "numline", "min": -6, "max": 1, "step": 1, "marks": [-2.5]},
    "m8u02s6p06": {"kind": "numline", "min": 0, "max": 8, "step": 1}, "m8u02s6a01": {"kind": "numline", "min": -5, "max": 6, "step": 1},
    "m8u02s6p03": {"kind": "numline", "min": 0, "max": 8, "step": 1}, "m8u02s6p02": {"kind": "numline", "min": 0, "max": 10, "step": 1},
})
for _lo, _hi, _id in ((1, 6, "m8u02s6r03"), (-2, 3, "m8u02s6r04"), (0, 4, "m8u02s6m02")):
    add_figs(NOTES, {_id: {"kind": "numline", "min": _lo - 2, "max": _hi + 2, "step": 1}})
auto_figs(NOTES, _pic)


num_ = lambda t: int(t.replace('−', '-'))


def _tpic(q):
    p = q["prompt"]
    r = _pic(q)
    if r is not None: return r
    m = _re.search(r"Solve \((\w) \+ (\d+)\) ÷ (\d+) = (\d+)", p)
    if m: return MACH(m[1], [f"+ {m[2]}", f"÷ {m[3]}"], m[4])
    m = _re.search(r"(\d+)(\w) \+ (\d+) = \1\(\2 \+ ☐\)", p)
    if m: return AREA(m[1], [m[2], "?"], [f"{m[1]}{m[2]}", m[3]])
    m = _re.search(r"Write an expression: (.+)\.$", p)
    if m:
        ops = _say(m[1]); v = (_re.findall(r"\b([a-z])\b", m[1]) or ["x"])[0]
        if ops: return MACH(v, ops)
    m = _re.search(r"sides of a square are \(([^)]+)\) cm and \(([^)]+)\) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [f"{m[1]} cm", f"{m[2]} cm", "", ""], "right": [0, 1, 2, 3]}
    m = _re.search(r"Explain why (\d)\((\w) \+ (\d)\) = ", p) or _re.search(r"correct expansion of (\d+)\((\w) \+ (\d+)\)", p)
    if m: return AREA(m[1], [m[2], f"+ {m[3]}"])
    m = _re.search(r"why (\d+x) \+ (\d+) = \d\(", p)
    if m: return AREA("?", ["?", "?"], [m[1], m[2]])
    m = _re.search(r"highest common factor of (\d+\w) and (\d+)", p)
    if m: return AREA("?", ["?", "?"], [m[1], m[2]])
    m = _re.search(r"shortest side of a triangle is \(([^)]+)\) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [6, 0], [1.5, 3.5]], "s": ["longest", "middle", f"{m[1]} cm"]}
    m = _re.search(r"isosceles triangle has two equal sides of length \(([^)]+)\) cm and a third side of length \(([^)]+)\) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [2, 4]], "s": [f"{m[2]} cm", f"{m[1]} cm", f"{m[1]} cm"]}
    m = _re.search(r"integer and (−?\d+) ≤ x < (\d+)", p)
    if m: return {"kind": "numline", "min": num_(m[1]) - 2, "max": int(m[2]) + 2, "step": 1}
    m = _re.search(r"Her mother is (\d+) times as old as Sara, plus (\d+) years", p)
    if m: return {"kind": "bars", "rows": [{"label": "Sara", "segs": [{"t": "n", "w": 1.5}]}, {"label": "mother", "segs": [{"t": "n", "w": 1.5}] * int(m[1]) + [{"t": m[2], "w": 1, "c": 1}]}]}
    m = _re.search(r"Rearrange v = u \+ (\d+)a to make u", p)
    if m: return MACH("u", [f"+ {m[1]}a"], "v")
    m = _re.search(r"Explain how to solve (.+ = .+)\.$", p)
    if m: return _pic(dict(q, prompt=f"Solve {m[1]}."))
    m = _re.search(r"table of values for y = (\d+)x \+ (\d+)", p)
    if m: return MACH("x", [f"× {m[1]}", f"+ {m[2]}"], "y")
    m = _re.search(r"(Factorise(?: fully)? .+?|Expand(?: and simplify)? .+?)\.?$", p)
    if m: return _pic(dict(q, prompt=m[1].replace("Factorise fully", "Factorise") + "."))
    return None


test_pic = _tpic
