# -*- coding: utf-8 -*-
"""Stage 9 · Unit 2 Expressions and formulae – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex
from maths_notes_v4.s9_common import fr, ex, NB

NOTES = {}

# =====================================================================================================
# 2.1 Substituting into expressions
# =====================================================================================================
NOTES[(2, "2.1")] = L(
    H("Stopping distance",
      "A driving app estimates a car's braking distance in metres with the expression **v²/20 + v/3**, where v is the speed in km/h… almost. Engineers check it with negative and decimal values too.",
      "What do you get when v = 30? What if someone types v = −30 by mistake? Try it before you read on."),
    R("Order of operations",
      "Brackets → indices → × ÷ → + −.",
      qq=num("m9u02s1t01", "Work out 4 + 3 × 2².", 16, "", "4 + 12.")),
    I("Substituting with negatives and powers",
      "Replace each letter by its value **in brackets**, then follow the order of operations.",
      "When a = −3: a² = (−3)² = 9, but −a² = −(3²) = −9, and a³ = (−3)³ = −27.",
      "For v = 30: 30²/20 + 30/3 = 45 + 10 = 55. For v = −30, v² is still 900 but v/3 = −10, giving 35 – a sign the expression only makes sense for positive speeds."),
    I("Counter-examples",
      "A **counter-example** is one case that shows a statement is false.",
      "Statement: 'n² is always bigger than n.' Counter-example: n = 0.5 gives 0.25 < 0.5.",
      table=[["Expression", "x = −2", "x = 0.5"], ["x²", "4", "0.25"], ["x³", "−8", "0.125"], ["2x² − x", "10", "0"]]),
    Y("Negative",
      num("m9u02s1t02", "Find 5a − 2b when a = −2 and b = −4.", -2, "−10 + 8.", "−2.")),
    M("How do I substitute safely?",
      "Write the expression, replacing each letter with its value in brackets.",
      "Work out powers first – take care with negative signs.",
      "Then multiply and divide, then add and subtract.",
      "Ask: is the answer sensible?"),
    W("Powers",
      "Find 3x² − 2y³ when x = −4, y = 2.",
      [("3(−4)² = 3 × 16 = 48", ""), ("2(2)³ = 16", ""), ("48 − 16 = 32", "")],
      "32"),
    W("Fractions",
      "Find (p + q)/(p − q) when p = 7, q = −3.",
      [("top: 7 + (−3) = 4", ""), ("bottom: 7 − (−3) = 10", ""), ("4/10 = 0.4", "")],
      "0.4"),
    W("Brackets and roots",
      "Find √(a² + b²) when a = 6, b = −8.",
      [("36 + 64 = 100", ""), ("√100 = 10", "")],
      "10"),
    W("Counter-example",
      "Is 'x³ > x² for all x' true?",
      [("try x = −1: −1 < 1", "")],
      "false; x = −1"),
    Y("Cube",
      num("m9u02s1t03", "Find −2c³ when c = −3.", 54, "(−3)³ = −27.", "54.")),
    ER("Squared the sign wrongly",
       "Find 2x² when x = −5.",
       ["2 × −5 = −10", "(−10)² = 100"],
       0,
       "Indices come before multiplying: (−5)² = 25, then 2 × 25 = 50.",
       [("(−5)² = 25", ""), ("2 × 25 = 50", "")],
       "Find the first wrong line.", id="m9u02s1t04"),
    X("2x² ≠ (2x)²",
      "Only x is squared in 2x²."),
    T("Real life",
      "Spreadsheets substitute values into formulae millions of times; engineers test negative and extreme inputs."),
    K("What to remember",
      "Substitute in brackets.",
      "(−a)² is positive; (−a)³ is negative.",
      "Indices before × ÷, before + −.",
      "One counter-example disproves a statement."),
    stops=[
        (0, num("m9u02s1k01", "An app estimates the braking distance of a car, in metres, with v²/20 + v/3. Here v is the speed in km/h. What is the braking distance when v = 30?", 55, "Square 30 first.", "900/20 + 30/3 = 45 + 10 = 55.", errs=[(13, "v² means 30 × 30, not 30 × 2.")])),
        (4, num("m9u02s1k02", "(−3)² = ?", 9, "", "(−3) × (−3) = 9.")),
        (9, num("m9u02s1k03", "x³ at x = −2?", -8, "", "(−2) × (−2) × (−2) = −8.")),
        (14, num("m9u02s1k04", "Quick check: −x² at x = 4?", -16, "", "Square first: 4² = 16. Then the minus: −16.")),
    ],
    practice={
        "req": [
            num("m9u02s1r01", "4a + 3 when a = −2?", -5, "", "", obj="O1"),
            num("m9u02s1r02", "x² + 1 when x = −6?", 37, "", "", obj="O1"),
            num("m9u02s1r03", "3m − n when m = 2, n = −5?", 11, "", "", obj="O1"),
            num("m9u02s1r04", "y³ when y = −1?", -1, "", "", obj="O1"),
            num("m9u02s1r05", "ab/2 when a = −4, b = 7?", -14, "", "", obj="O1"),
            num("m9u02s1r06", "5 − t² when t = 3?", -4, "", "", obj="O1"),
            num("m9u02s1r07", "2(p − q) when p = 1, q = 6?", -10, "", "", obj="O1"),
            num("m9u02s1r08", "k² − k when k = 0.5?", -0.25, "", "", obj="O1"),
        ],
        "prac": [
            num("m9u02s1p01", "4x² − 3x when x = −2?", 22, "", "", obj="O1"),
            num("m9u02s1p02", "(a − b)² when a = 3, b = −2?", 25, "", "", obj="O1"),
            num("m9u02s1p03", "(2d + 1)/(d − 3) when d = −1?", 0.25, "", "", obj="O1"),
            explain("m9u02s1p04", "Find a counter-example to: 'n² − n is always even and positive'.", [("n = 0 or n = 1 gives 0", ["n ?= ?[01]|0"])], 1, "n = 1 gives 0, which is not positive (so is n = 0).", "", obj="O1"),
            num("m9u02s1p05", "√(4x² + 9) when x = −2?", 5, "", "", obj="O1"),
            num("m9u02s1p06", "x³ − x² when x = −2?", -12, "", "", obj="O1"),
            num("m9u02s1p07", "E = ½mv² when m = 4, v = −3?", 18, "", "", obj="O1"),
            mcq("m9u02s1p08", "Which gives a different value when x = −3?", [("−x²", True, "−9; the others give 9."), ("x²", False, ""), ("(−x)²", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            num("m9u02s1a01", "* Advanced. a = −2, b = 3, c = −1. Find (a²b − c³)/(a + b).", 13, "(12 + 1)/1.", "", diff="H", obj="O1"),
            num("m9u02s1a02", "* Advanced. For which value of x is 3x² + 2 = 29 with x negative?", -3, "", "", diff="H", obj="O1"),
            explain("m9u02s1a03", "* Advanced. Is (x + y)² = x² + y² always true? Use a counter-example.", [("no", ["\\bno\\b|not|false"]), ("example", ["\\d"])], 2, "No: x = 1, y = 2 gives 9 on the left and 5 on the right.", "", diff="H", obj="O1"),
        ],
        "more": [
            num("m9u02s1m01", "2x when x = −7?", -14, "", "", obj="O1"),
            num("m9u02s1m02", "x² when x = −0.5?", 0.25, "", "", obj="O1"),
            num("m9u02s1m03", "a − b when a = −2, b = −9?", 7, "", "", obj="O1"),
            num("m9u02s1m04", "3y² when y = 2?", 12, "", "", obj="O1"),
            num("m9u02s1m05", "(−2)³ = ?", -8, "", "", obj="O1"),
            num("m9u02s1m06", "10 − 2n when n = −3?", 16, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 2.2 Constructing expressions
# =====================================================================================================
NOTES[(2, "2.2")] = L(
    H("Concert tickets",
      "Adult tickets cost **$a** and child tickets **$c**. A family buys 2 adult and 3 child tickets and pays with a $100 note. The organisers also offer a 10% discount online.",
      "How would you write the change? The online price? Try it before you read on."),
    R("Simplifying",
      "Collect like terms: 3x + 2y − x = 2x + 2y.",
      qq=ex("m9u02s2t01", "Simplify 5p − 2q + 3p.", "8p - 2q", "", "8p − 2q.", v="pq")),
    I("From words to algebra",
      "Turn each phrase into an operation, using brackets when a whole quantity is multiplied, divided or squared.",
      table=[["Words", "Expression"], ["cost of 2 adults and 3 children", "2a + 3c"], ["change from $100", "100 − (2a + 3c)"], ["10% off that cost", "0.9(2a + 3c)"], ["mean of x, y and z", "(x + y + z)/3"], ["the square of n more than m", "(m + n)²"]]),
    I("Expressions for shapes and situations",
      "A rectangle with sides (x + 4) and 2x has perimeter 2(x + 4) + 2(2x) = **6x + 8** and area **2x(x + 4)**.",
      "Always say what the letters stand for and check with a number: x = 1 gives perimeter 14 ✓ (sides 5 and 2)."),
    Y("Change",
      ex("m9u02s2t02", "Pens cost p cents each. Write the change from 500 cents for 6 pens.", "500 - 6p", "", "500 − 6p.", v="p")),
    M("How do I construct an expression?",
      "Choose letters for the unknowns and say what they mean.",
      "Translate each phrase into an operation.",
      "Use brackets for 'the total', 'the sum' and so on.",
      "Simplify, then test with a simple number."),
    W("Ages",
      "Ali is x years old. His sister is 3 years younger, his father 4 times Ali's age. Total of their ages?",
      [("x + (x − 3) + 4x", ""), ("6x − 3", "")],
      "6x − 3"),
    W("Mean",
      "The mean of three numbers n, n + 2 and n + 7.",
      [("(n + n + 2 + n + 7)/3", ""), ("(3n + 9)/3 = n + 3", "")],
      "n + 3"),
    W("Perimeter",
      "A triangle has sides 2k, k + 5 and 3k − 1. Perimeter?",
      [("2k + k + 5 + 3k − 1", ""), ("6k + 4", "")],
      "6k + 4"),
    W("Percentage",
      "A price $P increases by 15%.",
      [("multiplier 1.15", "")],
      "1.15P"),
    Y("Area",
      ex("m9u02s2t03", "A square has side (y + 3). Write its perimeter, simplified.", "4y + 12", "", "4y + 12.", v="y")),
    ER("Missing brackets",
       "Write 'the total of a and b, divided by 4'.",
       ["a + b/4"],
       0,
       "Only b would be divided. Use brackets: (a + b)/4.",
       [("(a + b)/4", "")],
       "Find the first wrong line.", id="m9u02s2t04"),
    X("Missing brackets",
      "When the whole total is operated on, bracket it."),
    T("Real life",
      "Online shops build expressions like 0.9(2a + 3c) + delivery to price your basket."),
    K("What to remember",
      "Define your letters.",
      "Brackets for whole quantities.",
      "Simplify by collecting like terms.",
      "Test with a number."),
    stops=[
        (0, mcq("m9u02s2k01", "Adult tickets cost $a and child tickets cost $c. A family buys 2 adult tickets and 3 child tickets and pays with a $100 note. Which expression gives the change, in dollars?", [("100 − (2a + 3c)", True, ""), ("100 − 2a + 3c", False, "Here 3c is added again. The child tickets must be taken away, too.")], "What do all the tickets cost together? All of it is taken away from 100.", "The tickets cost 2a + 3c. All of this is taken away from 100, so it needs a bracket: 100 − (2a + 3c).")),
        (4, ex("m9u02s2k02", "Mean of a and b?", "(a + b)/2", "Add them. Then divide by how many there are.", "The total is a + b, and there are 2 numbers: (a + b)/2.", v="ab")),
        (9, ex("m9u02s2k03", "Perimeter of a rectangle with sides x + 4 and 2x?", "6x + 8", "A rectangle has two of each side.", "2(x + 4) + 2 × 2x = 2x + 8 + 4x = 6x + 8.")),
        (14, ex("m9u02s2k04", "Quick check: 20% off price P?", "0.8P", "What percentage of the price do you still pay?", "100% − 20% = 80%, so 0.8P.", v="p")),
    ],
    practice={
        "req": [
            ex("m9u02s2r01", "5 more than twice n.", "2n + 5", "", "", v="n", obj="O2"),
            ex("m9u02s2r02", "The square of (x − 1).", "(x - 1)^2", "", "", obj="O2"),
            ex("m9u02s2r03", "Cost of 4 apples at a cents and 2 pears at b cents.", "4a + 2b", "", "", v="ab", obj="O2"),
            ex("m9u02s2r04", "Mean of x, y.", "(x + y)/2", "", "", v="xy", obj="O2"),
            ex("m9u02s2r05", "Perimeter of a square with side 3m.", "12m", "", "", v="m", obj="O2"),
            ex("m9u02s2r06", "Area of a rectangle t by (t + 2), as a product.", "t(t + 2)", "", "", v="t", obj="O2"),
            ex("m9u02s2r07", "Price P after a 30% increase.", "1.3P", "", "", v="p", obj="O2"),
            ex("m9u02s2r08", "Half of the sum of k and 9.", "(k + 9)/2", "", "", v="k", obj="O2"),
        ],
        "prac": [
            ex("m9u02s2p01", "A taxi charges $3 plus $1.50 per km. Cost for d km?", "3 + 1.5d", "", "", v="d", obj="O2"),
            ex("m9u02s2p02", "Total age: Mia m, her brother twice as old minus 1, her mother 30 more than Mia.", "4m + 29", "m + 2m − 1 + m + 30.", "", v="m", obj="O2"),
            ex("m9u02s2p03", "Mean of 2n, 3n + 1 and n + 5.", "2n + 2", "", "", v="n", obj="O2"),
            explain("m9u02s2p04", "Explain the difference between 3x² and (3x)².", [("3x² only x squared", ["only x|x is squared|3 times"]), ("(3x)² = 9x²", ["9x"])], 2, "In 3x² only x is squared, then multiplied by 3; (3x)² squares everything: 9x².", "", obj="O2"),
            ex("m9u02s2p05", "An L-shape: rectangle 2x by 5 joined to a square of side x. Total area.", "10x + x^2", "", "", obj="O2"),
            ex("m9u02s2p06", "A bus has s seats; 12 are empty. Fraction of seats full.", "(s - 12)/s", "", "", v="s", obj="O2"),
            ex("m9u02s2p07", "After 3 years, an amount A increases by 2% each year.", "A*1.02^3", "", "", v="a", obj="O2"),
            ex("m9u02s2p08", "The perimeter of an equilateral triangle is 6w + 9. One side?", "2w + 3", "", "", v="w", obj="O2"),
        ],
        "adv": [
            ex("m9u02s2a01", "* Advanced. Three consecutive odd numbers start at 2n + 1. Their sum.", "6n + 9", "", "", v="n", diff="H", obj="O2"),
            explain("m9u02s2a02", "* Advanced. Use algebra to show the sum of three consecutive integers is a multiple of 3.", [("n + n+1 + n+2 = 3n + 3", ["3n ?\\+ ?3"]), ("= 3(n + 1)", ["3\\(n ?\\+ ?1\\)|factor|multiple"])], 2, "n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1), which is a multiple of 3.", "", diff="H", obj="O2"),
            ex("m9u02s2a03", "* Advanced. A box: length 2x, width x, height x + 1. Volume, as a product.", "2x*x*(x + 1)", "", "", diff="VH", obj="O2"),
        ],
        "more": [
            ex("m9u02s2m01", "7 less than y.", "y - 7", "", "", v="y", obj="O2"),
            ex("m9u02s2m02", "Triple z.", "3z", "", "", v="z", obj="O2"),
            ex("m9u02s2m03", "Sum of a, b, c divided by 3.", "(a + b + c)/3", "", "", v="abc", obj="O2"),
            ex("m9u02s2m04", "n squared plus 4.", "n^2 + 4", "", "", v="n", obj="O2"),
            ex("m9u02s2m05", "Perimeter of a rectangle x by 7.", "2x + 14", "", "", obj="O2"),
            ex("m9u02s2m06", "Price Q after 5% off.", "0.95Q", "", "", v="q", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 2.3 Expressions and indices
# =====================================================================================================
NOTES[(2, "2.3")] = L(
    H("Growing cubes",
      "A cube has edges of length **x²** cm. Its volume is (x²)³.",
      "Is (x²)³ the same as x⁵ or x⁶? Try x = 2 to find out before you read on."),
    R("Index laws for numbers",
      "3⁴ × 3² = 3⁶; 5⁷ ÷ 5³ = 5⁴.",
      qq=num("m9u02s3t01", "2³ × 2⁴ = 2^? Index?", 7, "", "7.")),
    I("Index laws in algebra",
      table=[["Law", "Example"], ["xᵃ × xᵇ = xᵃ⁺ᵇ", "x² × x⁵ = x⁷"], ["xᵃ ÷ xᵇ = xᵃ⁻ᵇ", "y⁹ ÷ y⁴ = y⁵"], ["(xᵃ)ᵇ = xᵃᵇ", "(z³)⁴ = z¹²"], ["x⁰ = 1, x⁻ⁿ = 1/xⁿ", "w⁻² = 1/w²"]],
      then=["When you divide, or when the index is 0 or negative, the base x must not be 0, because you cannot divide by 0.",
            "The cube: (x²)³ = x² × x² × x² = **x⁶**. Check: x = 2 → (4)³ = 64 = 2⁶ ✓."]),
    I("With coefficients",
      "Deal with numbers and letters separately: **3a⁴ × 5a²** = 15a⁶; **12b⁷ ÷ 4b³** = 3b⁴; **(2c³)²** = 4c⁶ (square the 2 too!).",
      "Only add terms with exactly the same letter and power: 6w³ + 2w³ = 8w³, but 6w³ + 2w² cannot be simplified."),
    Y("Power of a power",
      ex("m9u02s3t02", "Simplify (m⁴)³.", "m^12", "", "m¹².", v="m")),
    M("How do I simplify with indices?",
      "Multiply or divide the numbers first.",
      "Same letter: × → add indices, ÷ → subtract, power of a power → multiply.",
      "Brackets raised to a power: apply it to every factor inside.",
      "Check by substituting a small number."),
    W("Multiply",
      "Simplify 4p³q × 2pq⁵.",
      [("4 × 2 = 8", ""), ("p³ × p = p⁴", ""), ("q × q⁵ = q⁶", "")],
      "8p⁴q⁶"),
    W("Divide",
      "Simplify 18x⁶y² ÷ 6x²y².",
      [("18 ÷ 6 = 3", ""), ("x⁴", ""), ("y⁰ = 1", "")],
      "3x⁴"),
    W("Bracket power",
      "Simplify (3k²)³.",
      [("3³ = 27", ""), ("(k²)³ = k⁶", "")],
      "27k⁶"),
    W("Negative indices",
      "Simplify a⁻² × a⁵ ÷ a⁶.",
      [("−2 + 5 − 6 = −3", "")],
      "a⁻³"),
    Y("Coefficients",
      ex("m9u02s3t03", "Simplify 5n⁴ × 3n⁻¹.", "15n^3", "", "15n³.", v="n")),
    ER("Forgot the number",
       "Simplify (2y⁴)³.",
       ["(2y⁴)³ = 2y¹²"],
       0,
       "The 2 is cubed too: 2³ = 8, so 8y¹².",
       [("2³ y¹² = 8y¹²", "")],
       "Find the first wrong line.", id="m9u02s3t04"),
    X("Not powering the coefficient",
      "Everything inside the bracket is raised to the power."),
    T("Real life",
      "Physics formulae like area ∝ r² and volume ∝ r³ are simplified with index laws."),
    K("What to remember",
      "× add, ÷ subtract, power of power multiply.",
      "Numbers and letters separately.",
      "(ab)ⁿ = aⁿbⁿ.",
      "Only like terms can be added."),
    stops=[
        (0, mcq("m9u02s3k01", "Before you go on: (x²)³ = ?", [("x⁶", True, ""), ("x⁵", False, "")], "", "")),
        (4, ex("m9u02s3k02", "y⁹ ÷ y⁴?", "y^5", "", "", v="y")),
        (9, ex("m9u02s3k03", "(2c³)²?", "4c^6", "", "", v="c")),
        (14, mcq("m9u02s3k04", "Quick check: 6w³ + 2w² …", [("cannot be simplified", True, ""), ("= 8w⁵", False, "")], "", "")),
    ],
    practice={
        "req": [
            ex("m9u02s3r01", "x³ × x⁴", "x^7", "", "", obj="O3"),
            ex("m9u02s3r02", "y⁸ ÷ y²", "y^6", "", "", v="y", obj="O3"),
            ex("m9u02s3r03", "(a²)⁵", "a^10", "", "", v="a", obj="O3"),
            ex("m9u02s3r04", "3b² × 4b", "12b^3", "", "", v="b", obj="O3"),
            ex("m9u02s3r05", "20c⁵ ÷ 5c²", "4c^3", "", "", v="c", obj="O3"),
            ex("m9u02s3r06", "(5d)²", "25d^2", "", "", v="d", obj="O3"),
            ex("m9u02s3r07", "7e³ + 2e³", "9e^3", "", "", v="e", obj="O3"),
            ex("m9u02s3r08", "f⁻¹ × f⁴", "f^3", "", "", v="f", obj="O3"),
        ],
        "prac": [
            ex("m9u02s3p01", "(4x³y)²", "16x^6y^2", "", "", v="xy", obj="O3"),
            ex("m9u02s3p02", "6a⁴b³ × 2a²b", "12a^6b^4", "", "", v="ab", obj="O3"),
            ex("m9u02s3p03", "24m⁷n⁵ ÷ 8m³n⁴", "3m^4n", "", "", v="mn", obj="O3"),
            explain("m9u02s3p04", "Explain why (x³)² = x⁶ and not x⁵.", [("x³ × x³", ["x³ ?× ?x³|x\\^3 ?\\* ?x\\^3|two lots|twice"]), ("3 + 3 = 6", ["3 ?\\+ ?3|multiply|3 ?× ?2"])], 2, "(x³)² = x³ × x³ = x³⁺³ = x⁶: you multiply the indices.", "", obj="O3"),
            ex("m9u02s3p05", "(2p²)³ × p", "8p^7", "", "", v="p", obj="O3"),
            ex("m9u02s3p06", "k⁵ ÷ k⁸", "k^-3", "", "", v="k", obj="O3"),
            ex("m9u02s3p07", "(3q⁻²)²", "9q^-4", "", "", v="q", obj="O3"),
            ex("m9u02s3p08", "(10r⁶ × 3r²) ÷ 6r⁴", "5r^4", "", "", v="r", obj="O3"),
        ],
        "adv": [
            num("m9u02s3a01", "* Advanced. (xⁿ)³ × x² = x¹⁴. Find n.", 4, "3n + 2 = 14.", "", diff="H", obj="O3"),
            ex("m9u02s3a02", "* Advanced. Simplify (2a³b)⁴ ÷ (4a⁵b²).", "4a^7b^2", "16a¹²b⁴ ÷ 4a⁵b².", "", v="ab", diff="VH", obj="O3"),
            explain("m9u02s3a03", "* Advanced. Is (a + b)² = a² + b² an index law? Explain.", [("no", ["\\bno\\b|not"]), ("laws are for products not sums", ["product|multipl|sum|add|2ab"])], 2, "No – index laws work for products like (ab)². (a + b)² = a² + 2ab + b².", "", diff="H", obj="O3"),
        ],
        "more": [
            ex("m9u02s3m01", "x² × x²", "x^4", "", "", obj="O3"),
            ex("m9u02s3m02", "y⁶ ÷ y", "y^5", "", "", v="y", obj="O3"),
            ex("m9u02s3m03", "(z²)²", "z^4", "", "", v="z", obj="O3"),
            ex("m9u02s3m04", "2a × 3a", "6a^2", "", "", v="a", obj="O3"),
            ex("m9u02s3m05", "(3b)²", "9b^2", "", "", v="b", obj="O3"),
            ex("m9u02s3m06", "c⁴ ÷ c⁴", "1", "", "", v="c", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 2.4 Expanding the product of two expressions
# =====================================================================================================
NOTES[(2, "2.4")] = L(
    H("Bigger garden",
      "A square garden has side x metres. The owner makes it **3 m longer** and **2 m wider**.",
      "What is the new area? Is it just x² + 6? Try it with x = 10 before you read on."),
    R("Single brackets",
      "4(x + 3) = 4x + 12; x(x − 5) = x² − 5x.",
      qq=ex("m9u02s4t01", "Expand 2x(x + 7).", "2x^2 + 14x", "", "2x² + 14x.", must=NB)),
    I("Two brackets",
      "Multiply **every term** in the first bracket by **every term** in the second. A grid helps:",
      table=[["×", "x", "+3"], ["x", "x²", "3x"], ["+2", "2x", "6"]],
      then=["(x + 3)(x + 2) = x² + 3x + 2x + 6 = **x² + 5x + 6**. With x = 10: 13 × 12 = 156 ✓ (not 106)."]),
    I("Special products",
      "**Perfect square**: (x + a)² = (x + a)(x + a) = x² + 2ax + a². For example (x + 4)² = x² + 8x + 16.",
      "**Difference of two squares**: (x + a)(x − a) = x² − a² – the middle terms cancel. For example (y + 5)(y − 5) = y² − 25.",
      "Watch the signs: (x − 3)(x + 7) = x² + 7x − 3x − 21 = x² + 4x − 21."),
    Y("Expand",
      ex("m9u02s4t02", "Expand (x + 4)(x + 5).", "x^2 + 9x + 20", "", "", must=NB)),
    M("How do I expand two brackets?",
      "Draw a grid (or multiply First, Outer, Inner, Last).",
      "Multiply each pair of terms, keeping signs.",
      "Collect the like terms (usually the two middle terms).",
      "Check by substituting a number."),
    W("Negative",
      "Expand (x − 6)(x − 2).",
      [("x² − 2x − 6x + 12", "(−6)(−2) = +12"), ("x² − 8x + 12", "")],
      "x² − 8x + 12"),
    W("Coefficients",
      "Expand (2x + 1)(3x − 4).",
      [("6x² − 8x + 3x − 4", ""), ("6x² − 5x − 4", "")],
      "6x² − 5x − 4"),
    W("Perfect square",
      "Expand (a − 5)².",
      [("(a − 5)(a − 5)", ""), ("a² − 10a + 25", "")],
      "a² − 10a + 25"),
    W("Difference of two squares",
      "Use it to work out 41 × 39.",
      [("(40 + 1)(40 − 1) = 40² − 1²", ""), ("1600 − 1 = 1599", "")],
      "1599"),
    Y("Square",
      ex("m9u02s4t03", "Expand (x + 6)².", "x^2 + 12x + 36", "", "", must=NB)),
    ER("Squaring each term",
       "Expand (x + 3)².",
       ["(x + 3)² = x² + 9"],
       0,
       "(x + 3)² means (x + 3)(x + 3): x² + 3x + 3x + 9 = x² + 6x + 9.",
       [("(x + 3)(x + 3)", ""), ("x² + 6x + 9", "")],
       "Find the first wrong line.", id="m9u02s4t04"),
    X("(a + b)² = a² + b²",
      "Don't forget the middle term 2ab."),
    T("Real life",
      "Mental tricks like 51 × 49 = 2500 − 1 use the difference of two squares."),
    K("What to remember",
      "Every term × every term.",
      "(x + a)² = x² + 2ax + a².",
      "(x + a)(x − a) = x² − a².",
      "Collect like terms; check with a number."),
    stops=[
        (0, num("m9u02s4k01", "A square garden has sides of x metres. The owner makes it 3 metres longer and 2 metres wider. What is the new area when x = 10, in m²?", 156, "How long and how wide is the new garden?", "(10 + 3) × (10 + 2) = 13 × 12 = 156 m².", errs=[(106, "That is 10² + 6. Multiply the new length by the new width.")])),
        (4, ex("m9u02s4k02", "(x + 3)(x + 2)?", "x^2 + 5x + 6", "", "", must=NB)),
        (9, ex("m9u02s4k03", "(y + 5)(y − 5)?", "y^2 - 25", "", "", v="y", must=NB)),
        (14, num("m9u02s4k04", "Quick check: 31 × 29 using difference of two squares?", 899, "", "899.")),
    ],
    practice={
        "req": [
            ex("m9u02s4r01", "(x + 1)(x + 8)", "x^2 + 9x + 8", "", "", must=NB, obj="O4"),
            ex("m9u02s4r02", "(x + 2)(x − 5)", "x^2 - 3x - 10", "", "", must=NB, obj="O4"),
            ex("m9u02s4r03", "(x − 4)(x − 3)", "x^2 - 7x + 12", "", "", must=NB, obj="O4"),
            ex("m9u02s4r04", "(x + 7)²", "x^2 + 14x + 49", "", "", must=NB, obj="O4"),
            ex("m9u02s4r05", "(x − 1)²", "x^2 - 2x + 1", "", "", must=NB, obj="O4"),
            ex("m9u02s4r06", "(x + 9)(x − 9)", "x^2 - 81", "", "", must=NB, obj="O4"),
            ex("m9u02s4r07", "(2x + 3)(x + 1)", "2x^2 + 5x + 3", "", "", must=NB, obj="O4"),
            num("m9u02s4r08", "Use (50 + 2)(50 − 2) to find 52 × 48.", 2496, "", "", obj="O4"),
        ],
        "prac": [
            ex("m9u02s4p01", "(3x − 2)(2x + 5)", "6x^2 + 11x - 10", "", "", must=NB, obj="O4"),
            ex("m9u02s4p02", "(2y − 3)²", "4y^2 - 12y + 9", "", "", v="y", must=NB, obj="O4"),
            ex("m9u02s4p03", "(5a + 1)(5a − 1)", "25a^2 - 1", "", "", v="a", must=NB, obj="O4"),
            explain("m9u02s4p04", "Explain why (x + 4)(x − 4) has no x term.", [("+4x and −4x cancel", ["cancel|−4x|-4x|zero|opposite"])], 1, "The middle terms are +4x and −4x, which add to zero.", "", obj="O4"),
            ex("m9u02s4p05", "Area of a rectangle (x + 5) by (x − 2), expanded.", "x^2 + 3x - 10", "", "", must=NB, obj="O4"),
            ex("m9u02s4p06", "(x + 3)² − (x − 3)²", "12x", "", "", must=NB, obj="O4"),
            num("m9u02s4p07", "Use a difference of two squares: 103 × 97?", 9991, "", "", obj="O4"),
            ex("m9u02s4p08", "(x − 2)(x² + 1)", "x^3 - 2x^2 + x - 2", "", "", must=NB, obj="O4"),
        ],
        "adv": [
            num("m9u02s4a01", "* Advanced. (x + a)(x + 3) = x² + 8x + 15. Find a.", 5, "", "", diff="H", obj="O4"),
            num("m9u02s4a02", "* Advanced. (x + k)² = x² + 10x + c. Find c.", 25, "2k = 10.", "", diff="H", obj="O4"),
            explain("m9u02s4a03", "* Advanced. Show that (n + 1)² − n² is always odd.", [("2n + 1", ["2n ?\\+ ?1"]), ("odd", ["odd"])], 2, "(n + 1)² − n² = n² + 2n + 1 − n² = 2n + 1, which is always odd.", "", diff="VH", obj="O4"),
        ],
        "more": [
            ex("m9u02s4m01", "(x + 2)(x + 3)", "x^2 + 5x + 6", "", "", must=NB, obj="O4"),
            ex("m9u02s4m02", "(x − 5)(x + 1)", "x^2 - 4x - 5", "", "", must=NB, obj="O4"),
            ex("m9u02s4m03", "(x + 2)²", "x^2 + 4x + 4", "", "", must=NB, obj="O4"),
            ex("m9u02s4m04", "(x − 3)(x + 3)", "x^2 - 9", "", "", must=NB, obj="O4"),
            ex("m9u02s4m05", "(x − 6)(x − 1)", "x^2 - 7x + 6", "", "", must=NB, obj="O4"),
            ex("m9u02s4m06", "(x + 10)(x − 2)", "x^2 + 8x - 20", "", "", must=NB, obj="O4"),
        ],
    },
)

# =====================================================================================================
# 2.5 Simplifying algebraic fractions
# =====================================================================================================
NOTES[(2, "2.5")] = L(
    H("Sharing the bill",
      "A group shares a pizza bill of $x. Ana pays **x/3** dollars and Ben pays **x/4** dollars.",
      "What fraction of x have they paid together? Try it with x = 12 before you read on."),
    R("Number fractions",
      "1/3 + 1/4 = 4/12 + 3/12 = 7/12.",
      qq=fr("m9u02s5t01", "Work out 2/5 + 1/3.", 11, 15, "", "11/15.")),
    I("Adding and subtracting",
      "**Algebraic fractions** have letters in them. Add and subtract them just like number fractions: use a **common denominator**.",
      "x/3 + x/4 = 4x/12 + 3x/12 = **7x/12**. With x = 12: 4 + 3 = 7 ✓.",
      "Different letters in the denominator: 2/a + 3/b = 2b/(ab) + 3a/(ab) = (2b + 3a)/(ab)."),
    I("Multiplying, dividing and cancelling",
      "Multiply tops and bottoms: (2x/5) × (3/y) = 6x/(5y).",
      "Divide by multiplying by the reciprocal: (a/4) ÷ (a/6) = (a/4) × (6/a) = 6/4 = **3/2**.",
      "Cancel common factors: 6x²/(9x) = 2x/3 (÷ 3x)."),
    Y("Add",
      ex("m9u02s5t02", "Simplify x/2 + x/5.", "7x/10", "", "7x/10.")),
    M("How do I simplify algebraic fractions?",
      "Add / subtract: find a common denominator, convert, then combine the numerators.",
      "Multiply: numerator × numerator, denominator × denominator.",
      "Divide: flip the second fraction and multiply.",
      "Cancel any common factors at the end.",
      note="You cannot divide by 0, so a denominator must never be 0: in 3/(2a), a ≠ 0."),
    W("Subtract",
      "Simplify 5y/6 − y/4.",
      [("common denominator 12", ""), ("10y/12 − 3y/12 = 7y/12", "")],
      "7y/12"),
    W("Numerators with brackets",
      "Simplify (x + 1)/3 + (x − 2)/2.",
      [("2(x + 1)/6 + 3(x − 2)/6", ""), ("(2x + 2 + 3x − 6)/6", ""), ("(5x − 4)/6", "")],
      "(5x − 4)/6"),
    W("Multiply and cancel",
      "Simplify (4a/9) × (3/(2a)).",
      [("12a/(18a)", ""), ("= 2/3", "a cancels")],
      "2/3"),
    W("Divide",
      "Simplify (3m/8) ÷ (9m/4).",
      [("(3m/8) × (4/(9m))", ""), ("12m/(72m) = 1/6", "")],
      "1/6"),
    Y("Divide",
      fr("m9u02s5t03", "Simplify (p/5) ÷ (p/10). (A number.)", 2, 1, "", "2.")),
    ER("Adding denominators",
       "Simplify x/3 + x/5.",
       ["= 2x/8 = x/4"],
       0,
       "Never add the denominators: x/3 + x/5 = 5x/15 + 3x/15 = 8x/15.",
       [("5x/15 + 3x/15 = 8x/15", "")],
       "Find the first wrong line.", id="m9u02s5t04"),
    X("Adding tops AND bottoms",
      "Use a common denominator; only the numerators are added."),
    T("Real life",
      "Physics formulae such as 1/f = 1/u + 1/v combine algebraic fractions."),
    K("What to remember",
      "Same rules as number fractions.",
      "Common denominator to add or subtract.",
      "Flip and multiply to divide.",
      "Cancel common factors."),
    stops=[
        (0, ex("m9u02s5k01", "Before you go on: x/3 + x/4 = ?", "7x/12", "Write both fractions with the denominator 12.", "4x/12 + 3x/12 = 7x/12.")),
        (4, mcq("m9u02s5k02", "2/a + 3/b = ?", [("(2b + 3a)/(ab)", True, ""), ("5/(a + b)", False, "")], "", "")),
        (9, ex("k9u02s5k03", "Simplify 5x²/(10x).", "x/2", "Divide the top and the bottom by the same term.", "Divide the top and the bottom by 5x: x/2.", must=["^[^/]*$|/\\(?2(?![\\d.])"], mustNot=["²|\\^"], formFb="The value is right, but the fraction is not fully simplified: divide the top and bottom by their highest common factor.")),
        (14, ex("m9u02s5k04", "Quick check: y/2 − y/6?", "y/3", "Write y/2 with the denominator 6.", "3y/6 − y/6 = 2y/6 = y/3.", v="y")),
    ],
    practice={
        "req": [
            ex("m9u02s5r01", "x/4 + x/4", "x/2", "", "", obj="O5"),
            ex("m9u02s5r02", "a/2 + a/3", "5a/6", "", "", v="a", obj="O5"),
            ex("m9u02s5r03", "3b/4 − b/2", "b/4", "", "", v="b", obj="O5"),
            ex("m9u02s5r04", "(2c/3) × (c/5)", "2c^2/15", "", "", v="c", obj="O5"),
            ex("m9u02s5r05", "(d/2) ÷ (d/8)", "4", "", "", v="d", obj="O5"),
            ex("m9u02s5r06", "10e²/5e", "2e", "", "", v="e", obj="O5"),
            mcq("m9u02s5r07", "1/x + 1/y = ?", [("(x + y)/(xy)", True, ""), ("2/(x + y)", False, "")], "", "", obj="O5"),
            ex("m9u02s5r08", "4m/7 − m/7", "3m/7", "", "", v="m", obj="O5"),
        ],
        "prac": [
            ex("m9u02s5p01", "(x + 3)/4 + (x − 1)/2", "(3x + 1)/4", "", "", obj="O5"),
            ex("m9u02s5p02", "(2y − 1)/3 − (y + 2)/6", "(3y - 4)/6", "", "", v="y", obj="O5"),
            ex("m9u02s5p03", "(6a/5) ÷ (3a/10)", "4", "", "", v="a", obj="O5"),
            explain("m9u02s5p04", "Why can you cancel x in 5x/(10x) but not in (x + 5)/(x + 10)?", [("x is a common factor", ["factor|multipl"]), ("not in a sum", ["sum|add|plus|term|not a factor"])], 2, "In 5x/10x, x is a factor of the top and bottom; in (x + 5)/(x + 10) x is a term being added, not a factor.", "", obj="O5"),
            mcq("m9u02s5p05", "3/(2x) + 1/x = ?", [("5/(2x)", True, ""), ("4/(3x)", False, ""), ("4/(2x)", False, "")], "", "", obj="O5"),
            ex("m9u02s5p06", "(4p²/9) × (3/(2p))", "2p/3", "", "", v="p", obj="O5"),
            mcq("m9u02s5p07", "2/a − 1/(3a) = ?", [("5/(3a)", True, ""), ("1/(2a)", False, "")], "", "", obj="O5"),
            ex("m9u02s5p08", "(k/4)²", "k^2/16", "", "", v="k", obj="O5"),
        ],
        "adv": [
            mcq("m9u02s5a01", "* Advanced. 1/x + 1/(x + 1) = ?", [("(2x + 1)/(x(x + 1))", True, ""), ("2/(2x + 1)", False, "")], "", "", diff="VH", obj="O5"),
            ex("m9u02s5a02", "* Advanced. (x² − 9)/(x + 3)", "x - 3", "Difference of two squares.", "", diff="VH", obj="O5"),
            num("m9u02s5a03", "* Advanced. x/3 + x/6 = 5. Find x.", 10, "x/2 = 5.", "", diff="H", obj="O5"),
        ],
        "more": [
            ex("m9u02s5m01", "x/5 + x/5", "2x/5", "", "", obj="O5"),
            ex("m9u02s5m02", "y/2 − y/4", "y/4", "", "", v="y", obj="O5"),
            ex("m9u02s5m03", "(a/3) × (a/2)", "a^2/6", "", "", v="a", obj="O5"),
            ex("m9u02s5m04", "6b/3", "2b", "", "", v="b", obj="O5"),
            ex("m9u02s5m05", "(c/3) ÷ (c/9)", "3", "", "", v="c", obj="O5"),
            ex("m9u02s5m06", "2d/3 + d/6", "5d/6", "", "", v="d", obj="O5"),
        ],
    },
)

# =====================================================================================================
# 2.6 Deriving and using formulae
# =====================================================================================================
NOTES[(2, "2.6")] = L(
    H("Speeding up",
      "A cyclist starts at speed u m/s and speeds up by a m/s every second. After t seconds her speed is **v = u + at**.",
      "If you know v, u and t, how could you find a? Try it with v = 14, u = 2, t = 4 before you read on."),
    R("Solving equations",
      "Do the same to both sides to undo operations.",
      qq=num("m9u02s6t01", "Solve 2 + 4a = 14.", 3, "", "3.")),
    I("Formulae and the subject",
      "A **formula** is a rule linking variables. The variable on its own is the **subject**: in v = u + at, the subject is v.",
      "**Changing the subject** means rearranging so a different variable is on its own – using inverse operations, as in solving an equation.",
      table=[["Step", "v = u + at"], ["subtract u", "v − u = at"], ["divide by t", "a = (v − u)/t"]],
      then=["With v = 14, u = 2, t = 4: a = 12/4 = 3 m/s²."]),
    I("Deriving a formula",
      "Write a formula from a situation: a plumber charges $40 call-out plus $25 per hour. Cost C for h hours: **C = 40 + 25h**.",
      "Then rearrange to answer other questions: h = (C − 40)/25."),
    Y("Rearrange",
      ex("m9u02s6t02", "Make x the subject of y = 3x − 5.", "(y + 5)/3", "", "x = (y + 5)/3.", v="y", lhs="x")),
    M("How do I change the subject?",
      "Circle the new subject.",
      "Undo the operations around it in reverse order, doing the same to both sides.",
      "Keep fractions and brackets clear.",
      "Check by substituting numbers.",
      note="You cannot divide by 0, so a letter you divide by must not be 0: in a = (v − u)/t, t ≠ 0."),
    W("Area of a triangle",
      "Make h the subject of A = ½bh.",
      [("2A = bh", "× 2"), ("h = 2A/b", "÷ b")],
      "h = 2A/b"),
    W("Squares",
      "Make r the subject of A = πr² (r > 0).",
      [("r² = A/π", ""), ("r = √(A/π)", "")],
      "r = √(A/π)"),
    W("Bracket",
      "Make x the subject of P = 2(x + y).",
      [("P/2 = x + y", ""), ("x = P/2 − y", "")],
      "x = P/2 − y"),
    W("Derive",
      "A phone plan: $12 per month plus $0.05 per text. Write a formula for the cost C of n texts in a month, and find n when C = $15.",
      [("C = 12 + 0.05n", ""), ("n = (C − 12)/0.05 = 60", "")],
      "C = 12 + 0.05n; 60 texts"),
    Y("Use",
      num("m9u02s6t03", "Using h = 2A/b, find h when A = 30, b = 12.", 5, "", "5.")),
    ER("Wrong order",
       "Make a the subject of v = u + at.",
       ["v/t = u + a", "a = v/t − u"],
       0,
       "Undo + u FIRST (it was done last): v − u = at, then a = (v − u)/t.",
       [("v − u = at", ""), ("a = (v − u)/t", "")],
       "Find the first wrong line.", id="m9u02s6t04"),
    X("Undoing in the wrong order",
      "Undo the last operation first."),
    T("Real life",
      "Doctors rearrange dosage formulae; engineers rearrange v = u + at to design braking systems."),
    K("What to remember",
      "The subject is the variable on its own.",
      "Use inverse operations in reverse order.",
      "Square ↔ square root.",
      "Check with numbers."),
    stops=[
        (0, num("m9u02s6k01", "A cyclist's speed is v = u + at. Her final speed v is 14 m/s, her starting speed u is 2 m/s and the time t is 4 s. What is her acceleration a, in m/s²?", 3, "Put in the numbers: 14 = 2 + 4a.", "14 − 2 = 12, and 12 ÷ 4 = 3.", errs=[(4, "Take 2 away first. Do not add it."), (1.5, "Take 2 away before you divide by 4.")])),
        (4, ex("m9u02s6k02", "Make t the subject of v = u + at.", "(v - u)/a", "Undo + u first. Then undo × a.", "v − u = at, so t = (v − u)/a.", v="vua", lhs="t")),
        (9, ex("m9u02s6k03", "Make b the subject of A = ½bh.", "2A/h", "Multiply both sides by 2 first.", "2A = bh, so b = 2A/h.", v="ah", lhs="b")),
        (14, ex("m9u02s6k04", "Quick check: make x the subject of y = x/4.", "4y", "Which operation undoes ÷ 4?", "Multiply both sides by 4: x = 4y.", v="y", lhs="x")),
    ],
    practice={
        "req": [
            ex("m9u02s6r01", "Make x the subject: y = x + 7.", "y - 7", "", "", v="y", obj="O6", lhs="x"),
            ex("m9u02s6r02", "Make x the subject: y = 5x.", "y/5", "", "", v="y", obj="O6", lhs="x"),
            ex("m9u02s6r03", "Make x the subject: y = 2x + 9.", "(y - 9)/2", "", "", v="y", obj="O6", lhs="x"),
            ex("m9u02s6r04", "Make l the subject: P = 2l + 2w.", "(P - 2w)/2", "", "", v="pw", obj="O6", lhs="l"),
            ex("m9u02s6r05", "Make d the subject: s = d/t.", "st", "", "", v="st", obj="O6", lhs="d"),
            ex("m9u02s6r06", "Make m the subject: F = ma.", "F/a", "", "", v="fa", obj="O6", lhs="m"),
            num("m9u02s6r07", "C = 40 + 25h. Find h when C = 115.", 3, "", "", obj="O6"),
            ex("m9u02s6r08", "Make x the subject: y = x/3 − 1.", "3(y + 1)", "", "", v="y", obj="O6", lhs="x"),
        ],
        "prac": [
            mcq("m9u02s6p01", "Make r the subject of C = 2πr.", [("r = C/(2π)", True, ""), ("r = 2πC", False, ""), ("r = C − 2π", False, "")], "", "", obj="O6"),
            ex("m9u02s6p02", "Make x the subject: y = (x + 4)/5.", "5y - 4", "", "", v="y", obj="O6", lhs="x"),
            ex("m9u02s6p03", "Make a the subject: s = ½at² (t ≠ 0).", "2s/t^2", "", "", v="st", obj="O6", lhs="a"),
            explain("m9u02s6p04", "A hire company charges $30 plus $8 per day. Write a formula for the cost C for d days and explain how to find d when C is known.", [("C = 30 + 8d", ["30 ?\\+ ?8d|8d ?\\+ ?30"]), ("d = (C − 30)/8", ["\\(c ?[-−] ?30\\) ?/ ?8|subtract 30|minus 30"])], 2, "C = 30 + 8d; subtract 30 and divide by 8: d = (C − 30)/8.", "", obj="O6"),
            ex("m9u02s6p05", "Make x the subject: y = √x (x ≥ 0).", "y^2", "", "", v="y", obj="O6", lhs="x"),
            ex("m9u02s6p06", "Make x the subject: y = 3(x − 2).", "y/3 + 2", "", "", v="y", obj="O6", lhs="x"),
            num("m9u02s6p07", "Using r = √(A/π), find r when A = 50 (1 d.p.).", 4.0, "", "≈ 3.99.", tol=0.05, obj="O6"),
            ex("m9u02s6p08", "Temperature F = 1.8C + 32. Make C the subject.", "(F - 32)/1.8", "", "", v="f", obj="O6", lhs="C"),
        ],
        "adv": [
            ex("m9u02s6a01", "* Advanced. Make x the subject: ax + b = cx (a ≠ c).", "b/(c - a)", "Collect x on one side.", "", v="abc", diff="VH", obj="O6", lhs="x"),
            ex("m9u02s6a02", "* Advanced. Make u the subject: v² = u² + 2as (u > 0).", "√(v^2 - 2a*s)", "", "", v="vas", diff="VH", obj="O6", lhs="u"),
            num("m9u02s6a03", "* Advanced. v = u + at. When u = 5, a = 2, find t for v = 21.", 8, "", "", diff="H", obj="O6"),
        ],
        "more": [
            ex("m9u02s6m01", "Make x the subject: y = x − 3.", "y + 3", "", "", v="y", obj="O6", lhs="x"),
            ex("m9u02s6m02", "Make x the subject: y = 4x.", "y/4", "", "", v="y", obj="O6", lhs="x"),
            ex("m9u02s6m03", "Make x the subject: y = x + a.", "y - a", "", "", v="ya", obj="O6", lhs="x"),
            ex("m9u02s6m04", "Make w the subject: A = lw.", "A/l", "", "", v="al", obj="O6", lhs="w"),
            num("m9u02s6m05", "v = u + at; u = 0, a = 3, t = 4. v?", 12, "", "", obj="O6"),
            ex("m9u02s6m06", "Make x the subject: y = 2x − 1.", "(y + 1)/2", "", "", v="y", obj="O6", lhs="x"),
        ],
    },
)

# ---- question pictures (Dec 2026): substitution written out with the numbers in brackets (not worked out), bar models for
# writing expressions, repeated factors for index laws, area grids for expanding brackets, fraction strips for algebraic
# fractions and function machines for changing the subject (the machine is run forwards; the learner reverses it) ----
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, hop_line, frac_rows
from maths_notes_v4.s8_u01 import POW
from maths_notes_v4.s8_u02 import _terms, AREA, MACH
_SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
_I = r"([⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)"
idx = lambda t: int(t.translate(_SUP)) if t else 1
BAR = lambda *rows, note=None: dict({"kind": "bars", "rows": [{"label": l, "segs": [dict({"t": t, "w": w}, **({"c": c} if c is not None else {})) for t, w, c in s]} for l, s in rows]}, **({"note": note} if note else {}))
RECT = lambda a, b, note=None: dict({"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": [a, b, "", ""], "right": [0, 1, 2, 3]}, **({"note": note} if note else {}))


def SUB(expr, vals):
    """the expression with each letter replaced by its value in brackets; the arithmetic is left to the learner"""
    e = expr.replace("½", "½ × ")
    for v, x in vals.items():
        e = _re.sub(rf"(?<=[\d)a-z²³]){v}", f" × ({x})", e)
        e = _re.sub(rf"\b{v}\b|(?<=[(√−+ ]){v}|^{v}", f"({x})", e)
    e = _re.sub(r"(?<=[\d)])\(", " × (", e).replace("  ", " ")
    return {"kind": "bars", "rows": [{"label": ", ".join(f"{v} = {x}" for v, x in vals.items()), "segs": [{"t": e.strip(), "w": 8}]}]}


def SUBJ(x, y, rhs):
    """a function machine that builds y from x, read from the formula y = rhs"""
    r = rhs.replace(" ", "")
    for rx, ops in [(rf"^{x}([+−])(\w+)$", lambda m: [f"{m[1]} {m[2]}"]), (rf"^([\d.]*π?\w?){x}$", lambda m: [f"× {m[1]}"]), (rf"^{x}(\w)$", lambda m: [f"× {m[1]}"]),
                    (rf"^([\d.]+){x}([+−])(\w+)$", lambda m: [f"× {m[1]}", f"{m[2]} {m[3]}"]), (rf"^{x}/(\w+)$", lambda m: [f"÷ {m[1]}"]),
                    (rf"^{x}/(\d+)([+−])(\d+)$", lambda m: [f"÷ {m[1]}", f"{m[2]} {m[3]}"]), (rf"^\({x}([+−])(\d+)\)/(\d+)$", lambda m: [f"{m[1]} {m[2]}", f"÷ {m[3]}"]),
                    (rf"^(\d+)\({x}([+−])(\d+)\)$", lambda m: [f"{m[2]} {m[3]}", f"× {m[1]}"]), (rf"^√{x}$", lambda m: ["√"]),
                    (rf"^(\d+){x}\+(\d+\w)$", lambda m: [f"× {m[1]}", f"+ {m[2]}"]), (rf"^½{x}(\w²)$", lambda m: [f"× ½{m[1]}"])]:
        m = _re.match(rx, r)
        if m: return MACH(x, ops(m), y)
    return None


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^(.+?) when ([a-z] = [^?]+)\?$", p)
    if m:
        vals = dict(_re.findall(r"([a-z]) = (−?[\d.]+)", m[2]))
        expr = m[1].split(" = ")[-1]
        if vals and not _re.search(r"[A-Za-z]{2,}", expr): return SUB(expr, vals)
    m = _re.match(r"^Make ([a-zA-Z]) the subject(?: of|:) ([A-Za-z]) = ([^(.]+(?:\([^)]*\)[^.(]*)?)(?:\.| \()", p)
    if m:
        f = SUBJ(m[1], m[2], m[3].strip())
        if f: return f
    m = _re.match(r"^([a-z])" + _I + r" ([×÷]) \1" + _I + r"?$", p)
    if m:
        a, b = idx(m[2]), idx(m[4])
        if m[3] == "×" and a > 0 and b > 0 and a + b <= 12: return POW((m[1], a, f"{m[1]}{m[2]}"), (m[1], b, f"{m[1]}{m[4] or ''}"))
        by = b if m[3] == "×" else -b
        return hop_line(a, by, f"index {a}, then {'add' if by >= 0 else 'take away'} {abs(by)}".replace("-", "−"))
    m = _re.match(r"^\(([^()]+)\)" + _I + r"(?: × ([a-z]))?$", p)
    if m and idx(m[2]) <= 5: return POW((m[1], idx(m[2]), f"({m[1]}){m[2]}"))
    m = _re.match(r"^(\d*)([a-z]) × (\d*)\2$", p)
    if m: return AREA(f"{m[1]}{m[2]}", [f"{m[3]}{m[2]}"])
    m = _re.match(r"^(\d+)([a-z]³) \+ (\d+)\2$", p)
    if m: return BAR((f"{m[1]}{m[2]} + {m[3]}{m[2]}", [(m[2], 1, None)] * int(m[1]) + [(m[2], 1, 1)] * int(m[3])))
    m = _re.match(r"^(?:Area of a rectangle )?\(([^()]+)\)(?: by |\()([^()]+)\)?(?:, expanded\.)?$", p) or _re.match(r"^\(([^()]+)\)²$", p)
    if m:
        a = _terms(m[1]); b = _terms(m[2] if m.lastindex > 1 else m[1])
        return {"kind": "areamodel", "side": a, "top": b, "cells": [[""] * len(b) for _ in a]}
    m = _re.match(r"^\((x [+−] \d)\)² − \((x [+−] \d)\)²$", p)
    if m: return {"kind": "row", "items": [{"kind": "areamodel", "side": _terms(t), "top": _terms(t), "cells": [["", ""], ["", ""]]} for t in (m[1], m[2])]}
    m = _re.search(r"\((\d+) \+ (\d+)\)\((\1) − (\d+)\)", p)
    if m: return {"kind": "areamodel", "side": [m[1], f"+ {m[2]}"], "top": [m[1], f"− {m[4]}"], "cells": [["", ""], ["", ""]]}
    m = _re.search(r"squares: (\d+) × (\d+)\?", p)
    if m:
        a, b = int(m[1]), int(m[2]); c = (a + b) // 2; d = a - c
        return {"kind": "areamodel", "side": [str(c), f"+ {d}"], "top": [str(c), f"− {d}"], "cells": [["", ""], ["", ""]]}
    m = _re.match(r"^\(x \+ ([a-z\d])\)(\(x \+ \d\)|²) = ", p)
    if m:
        top = ["x", f"+ {m[1]}"] if m[2] == "²" else _terms(m[2][1:-1])
        return {"kind": "areamodel", "side": ["x", f"+ {m[1]}"], "top": top, "cells": [["", ""], ["", ""]]}
    m = _re.match(r"^(\d*)([a-z])/(\d+) ([+−]) (\d*)\2/(\d+)(?: = .*)?$", p)
    if m:
        k1, d1, k2, d2 = int(m[1] or 1), int(m[3]), int(m[5] or 1), int(m[6])
        if d1 <= 12 and d2 <= 12: return {"kind": "bars", "rows": frac_rows(k1, d1, f"{m[1]}{m[2]}/{d1}") + frac_rows(k2, d2, f"{m[5]}{m[2]}/{d2}")}
    return None


S = lambda t, w=1.5: (t, w, None)
add_figs(NOTES, {
    "m9u02s2r01": BAR(("", [S("n"), S("n"), ("5", 1.2, 1)])), "m9u02s2r03": BAR(("4 apples", [S("a", 1)] * 4), ("2 pears", [("b", 1.2, 1)] * 2)),
    "m9u02s2r04": BAR(("", [S("x", 2.5), ("y", 3, 1)]), note="shared into 2 equal parts"), "m9u02s2r05": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["3m", "", "", ""], "right": [0, 1, 2, 3]},
    "m9u02s2r06": RECT("t + 2", "t"), "m9u02s2r07": BAR(("P", [S("100%", 5)]), ("new price", [S("100%", 5), ("30%", 1.5, 1)])),
    "m9u02s2r08": BAR(("", [S("k", 3), ("9", 2, 1)]), note="halved"), "m9u02s2p01": BAR(("taxi fare", [("$3", 1.5, 1), S("$1.50 for each of d km", 5)])),
    "m9u02s2p02": BAR(("Mia", [S("m")]), ("brother", [S("m"), S("m"), ("− 1", 0.8, 3)]), ("mother", [S("m"), ("30", 2.5, 1)])),
    "m9u02s2p03": BAR(("three numbers", [S("2n", 2), S("3n + 1", 3), S("n + 5", 2)]), note="mean = total ÷ 3"),
    "m9u02s2p05": {"kind": "shape", "pts": [[0, 0], [7, 0], [7, 3], [5, 3], [5, 5], [3, 5], [3, 3], [0, 3]], "s": ["2x", "5", "", "x", "", "", "", ""]},
    "m9u02s2p06": BAR(("s seats", [S("full", 5), ("12 empty", 2, 3)])), "m9u02s2p08": {"kind": "shape", "pts": [[0, 0], [6, 0], [3, 5.2]], "s": ["?", "?", "?"], "note": "perimeter 6w + 9"},
    "m9u02s2a01": BAR(("three odd numbers", [S("2n + 1", 2.5), S("2n + 3", 2.5), S("2n + 5", 2.5)])), "m9u02s2a03": {"kind": "solid", "solid": "cuboid", "labels": {"a": "2x", "b": "x", "c": "x + 1"}},
    "m9u02s2m01": BAR(("y", [S("?", 4), ("7", 2, 3)])), "m9u02s2m02": BAR(("", [S("z")] * 3)), "m9u02s2m03": BAR(("", [S("a", 2), S("b", 2), S("c", 2)]), note="shared into 3 equal parts"),
    "m9u02s2m05": RECT("x", "7"), "m9u02s2m06": BAR(("Q", [S("100%", 5)]), ("sale price", [S("95%", 4.75), ("5% off", 0.75, 3)])),
    "m9u02s6r07": MACH("h", ["× 25", "+ 40"], "115"), "m9u02s6a03": MACH("t", ["× 2", "+ 5"], "21"), "m9u02s6p07": MACH("A = 50", ["÷ π", "√"], "r"),
    "m9u02s6p08": MACH("C", ["× 1.8", "+ 32"], "F"), "m9u02s6p01": MACH("r", ["× 2π"], "C"), "m9u02s6m05": MACH("t = 4", ["× 3", "+ 0"], "v"),
})
auto_figs(NOTES, _pic)


def _tpic(q):
    """Unit Test wording: 'Find the value of … when a = 1 and b = 2.', 'Expand and simplify (…)(…). Type …', 'Simplify fully …'"""
    p = _re.sub(r"\. (?:Type|Write|Give) .*$", ".", q["prompt"].replace("* Advanced. ", ""))
    m = _re.match(r"^Find the value of (.+) when (.+)\.$", p)
    if m: p = f"{m[1]} when {m[2].replace(' and ', ', ')}?"
    m = _re.search(r"V = LWh to find the volume V when L = (\d+) cm, W = (\d+) cm and h = (\d+) cm", p)
    if m: return {"kind": "solid", "solid": "cuboid", "labels": {"a": f"L = {m[1]} cm", "b": f"W = {m[2]} cm", "c": f"h = {m[3]} cm"}}
    if _re.search(r"subject of A = \(a \+ b\)h/2", p): return {"kind": "shape", "pts": [[0, 0], [8, 0], [6, 3.5], [2, 3.5]], "s": ["b", "", "a", ""], "alt": {"v": 3, "t": "h"}}
    p = _re.sub(r"^(?:Expand and simplify|Complete the grid to expand|Expand|Simplify fully|Simplify) (.+?)\.$", r"\1", p)
    return _pic(dict(q, prompt=p))


test_pic = _tpic
