# -*- coding: utf-8 -*-
"""Stage 9 · Unit 1 Number and calculation – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex
from maths_notes_v4.s9_common import sf, fr, ex

NOTES = {}

# =====================================================================================================
# 1.1 Irrational numbers
# =====================================================================================================
NOTES[(1, "1.1")] = L(
    H("A square garden",
      "A square patio must have an area of exactly **20 m²**. The builder types √20 into a calculator and gets 4.472135955… – and the digits keep going.",
      "Can the side length be written exactly as a fraction? Roughly how long is it? Think about it before you read on."),
    R("Squares and cubes",
      "Square numbers: 1, 4, 9, 16, 25, 36, 49, 64, 81, 100 … Cube numbers: 1, 8, 27, 64, 125, 216 …",
      qq=num("m9u01s1t01", "What is ∛125?", 5, "", "5³ = 125.")),
    I("Rational and irrational numbers",
      "A **rational** number can be written as a fraction a/b of two integers (b ≠ 0). Integers, fractions, terminating decimals (0.45 = 9/20) and recurring decimals (0.4545… = 5/11) are all rational.",
      "An **irrational** number cannot be written as a fraction: its decimal goes on for ever **without repeating**. Examples: √20, √3, ∛10, π.",
      "The square root of a whole number is either a whole number (√36 = 6) or irrational (√20). The same is true for cube roots. A root that is irrational is called a **surd**."),
    I("Estimating roots",
      "Find the square (or cube) numbers either side.",
      table=[["Root", "Between", "Estimate"], ["√20", "√16 = 4 and √25 = 5", "nearer 4: about 4.5"], ["√70", "√64 = 8 and √81 = 9", "about 8.4"], ["∛40", "∛27 = 3 and ∛64 = 4", "about 3.4"]],
      then=["√20 ≈ 4.47 m. The patio side is a surd – you can only write it exactly as √20."]),
    Y("Rational?",
      mcq("m9u01s1t02", "Which number is irrational?", [("√50", True, "50 is not a square number."), ("√49", False, "= 7."), ("0.125", False, "= 1/8.")], "", "")),
    M("How do I decide and estimate?",
      "Ask: can it be written as a fraction of integers? Terminating or recurring decimals → rational.",
      "For √n or ∛n: is n a square (cube) number? If not, the root is irrational.",
      "Find the square or cube numbers just below and above n.",
      "Estimate between the two roots, nearer the closer one."),
    W("Classify",
      "Sort: 0.7, √81, √12, 2/9, ∛9, −5.",
      [("rational: 0.7, √81 = 9, 2/9, −5", "fractions or integers"), ("irrational: √12, ∛9", "12 and 9 are not square / cube numbers")],
      "irrational: √12 and ∛9"),
    W("Two whole numbers",
      "Between which two whole numbers is √110?",
      [("10² = 100, 11² = 121", ""), ("100 < 110 < 121", "")],
      "10 and 11"),
    W("Cube root estimate",
      "Estimate ∛100 to 1 d.p.",
      [("4³ = 64, 5³ = 125", ""), ("100 is a bit nearer 125", ""), ("try 4.6³ = 97.3, 4.7³ = 103.8", ""), ("≈ 4.6", "")],
      "4.6"),
    W("Surds can make rationals",
      "Is √2 × √8 rational?",
      [("√2 × √8 = √16 = 4", "")],
      "yes, it equals 4"),
    Y("Between",
      mcq("m9u01s1t03", "∛50 lies between …", [("3 and 4", True, "27 < 50 < 64."), ("7 and 8", False, "That is √50.")], "", "")),
    ER("Recurring means irrational?",
       "Is 0.272727… rational?",
       ["the decimal never ends", "so it is irrational"],
       1,
       "It never ends but it REPEATS, so it is rational: 0.2727… = 27/99 = 3/11.",
       [("it repeats → rational", ""), ("0.2727… = 3/11", "")],
       "Find the first wrong line.", id="m9u01s1t04"),
    X("Never-ending = irrational",
      "Irrational decimals never end AND never repeat."),
    T("Real life",
      "The diagonal of a 1 m square tile is √2 m – irrational – so builders round it (1.414 m)."),
    K("What to remember",
      "Rational = a fraction of integers; irrational = not.",
      "Roots of non-square (non-cube) whole numbers are irrational surds.",
      "Estimate roots between known squares or cubes.",
      "Recurring decimals are rational."),
    stops=[
        (0, mcq("m9u01s1k01", "Before you read on: is √20 a fraction?", [("No – it is irrational", True, ""), ("Yes", False, "")], "", "")),
        (4, mcq("m9u01s1k02", "π is …", [("irrational", True, ""), ("rational", False, "")], "", "")),
        (9, mcq("m9u01s1k03", "√70 is closest to …", [("8.4", True, ""), ("8.9", False, "")], "", "")),
        (14, mcq("m9u01s1k04", "Quick check: 0.333… is …", [("rational (1/3)", True, ""), ("irrational", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m9u01s1r01", "Irrational?", [("√7", True, ""), ("√64", False, "")], "", "", obj="O1"),
            mcq("m9u01s1r02", "Rational?", [("∛27", True, "= 3."), ("∛20", False, "")], "", "", obj="O1"),
            mcq("m9u01s1r03", "−8 is …", [("rational", True, ""), ("irrational", False, "")], "", "", obj="O1"),
            num("m9u01s1r04", "√40 lies between 6 and which whole number?", 7, "", "7.", obj="O2"),
            num("m9u01s1r05", "∛90 lies between 4 and which whole number?", 5, "", "5.", obj="O2"),
            num("m9u01s1r06", "Estimate √30 to 1 d.p.", 5.5, "", "≈ 5.5.", tol=0.05, obj="O2"),
            mcq("m9u01s1r07", "0.625 is …", [("rational (5/8)", True, ""), ("irrational", False, "")], "", "", obj="O1"),
            num("m9u01s1r08", "Largest whole number less than √200?", 14, "14² = 196.", "14.", obj="O2"),
        ],
        "prac": [
            num("m9u01s1p01", "How many whole numbers n make √n lie between 6 and 7?", 12, "37 to 48.", "12.", obj="O2"),
            mcq("m9u01s1p02", "Which product is rational?", [("√3 × √12", True, "= 6."), ("√3 × √5", False, "√15.")], "", "", obj="O1"),
            num("m9u01s1p03", "Estimate ∛30 to 1 d.p.", 3.1, "3.1³ = 29.8.", "≈ 3.1.", tol=0.05, obj="O2"),
            explain("m9u01s1p04", "Explain why √45 is irrational but √49 is not.", [("49 is a square number", ["49.*square|7"]), ("45 not square", ["45.*not|isn't|is not"])], 2, "49 = 7², so √49 = 7; 45 is not a square number, so √45 is not a whole number and cannot be a fraction.", "", obj="O1"),
            mcq("m9u01s1p05", "Order: √10, 3.1, π", [("3.1, π, √10", True, "√10 ≈ 3.16."), ("π, 3.1, √10", False, "")], "", "", obj="O2"),
            num("m9u01s1p06", "A square has area 55 cm². Side to 1 d.p.?", 7.4, "", "7.4.", tol=0.05, obj="O2"),
            mcq("m9u01s1p07", "π + 1 is …", [("irrational", True, ""), ("rational", False, "")], "", "", obj="O1"),
            num("m9u01s1p08", "Smallest whole number with a cube root greater than 6?", 217, "6³ = 216.", "217.", obj="O2"),
        ],
        "adv": [
            explain("m9u01s1a01", "* Advanced. Give an example of two irrational numbers whose sum is rational.", [("example with sum rational", ["√|pi|π|-|−"])], 1, "For example √2 and −√2 (sum 0), or (1 + √3) and (1 − √3) (sum 2).", "", diff="VH", obj="O1"),
            num("m9u01s1a02", "* Advanced. A cube has volume 200 cm³. Edge to 1 d.p.?", 5.8, "5.8³ ≈ 195.1, 5.9³ ≈ 205.4.", "≈ 5.8.", tol=0.05, diff="H", obj="O2"),
            mcq("m9u01s1a03", "* Advanced. √(a²) where a = 1.5 is …", [("rational", True, "= 1.5."), ("irrational", False, "")], "", "", diff="H", obj="O1"),
        ],
        "more": [
            mcq("m9u01s1m01", "Irrational?", [("√11", True, ""), ("√100", False, "")], "", "", obj="O1"),
            mcq("m9u01s1m02", "2/3 is …", [("rational", True, ""), ("irrational", False, "")], "", "", obj="O1"),
            num("m9u01s1m03", "√90 lies between 9 and …", 10, "", "10.", obj="O2"),
            num("m9u01s1m04", "∛8?", 2, "", "2.", obj="O2"),
            num("m9u01s1m05", "∛20 lies between 2 and …", 3, "", "3.", obj="O2"),
            mcq("m9u01s1m06", "A surd is …", [("an irrational root", True, ""), ("any fraction", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 1.2 Standard form
# =====================================================================================================
NOTES[(1, "1.2")] = L(
    H("Too many zeros",
      "Light travels about **300 000 000 m** every second. A red blood cell is about **0.000 008 m** across.",
      "Writing all those zeros is slow and easy to get wrong. Is there a shorter way? Think about it before you read on."),
    R("Powers of 10",
      "10³ = 1000; 10⁻² = 1/100 = 0.01.",
      qq=num("m9u01s2t01", "What is 4.5 × 10³?", 4500, "", "4500.")),
    I("Standard form",
      "A number in **standard form** is written **a × 10ⁿ**, where **1 ≤ a < 10** and n is an integer.",
      "Large numbers have positive n: 300 000 000 = 3 × 10⁸. Small numbers have negative n: 0.000 008 = 8 × 10⁻⁶.",
      table=[["Ordinary", "Standard form"], ["52 000", "5.2 × 10⁴"], ["7 600 000", "7.6 × 10⁶"], ["0.034", "3.4 × 10⁻²"], ["0.000 905", "9.05 × 10⁻⁴"]]),
    I("Converting",
      "To standard form: put the decimal point after the first non-zero digit (that gives a), then count how many places the point moved: left → positive n, right → negative n.",
      "Back to ordinary: move the point n places right (n positive) or left (n negative).",
      "To compare numbers in standard form, compare the powers first, then the values of a."),
    Y("Large",
      sf("m9u01s2t02", "Write 64 000 in standard form.", "6.4", 4, "Point after the 6; it moves 4 places.", "6.4 × 10⁴.")),
    M("How do I write a number in standard form?",
      "Place the point after the first non-zero digit to get a (1 ≤ a < 10).",
      "Count how many places the point has moved.",
      "Big number → positive power; number less than 1 → negative power.",
      "Check: a × 10ⁿ should give back the original number."),
    W("Small",
      "Write 0.000 52 in standard form.",
      [("a = 5.2", ""), ("point moves 4 places right", ""), ("n = −4", "")],
      "5.2 × 10⁻⁴"),
    W("Back to ordinary",
      "Write 3.08 × 10⁵ as an ordinary number.",
      [("move the point 5 places right", ""), ("308 000", "")],
      "308 000"),
    W("Not standard form",
      "Write 45 × 10³ in standard form.",
      [("45 = 4.5 × 10¹", "a must be less than 10"), ("4.5 × 10¹ × 10³ = 4.5 × 10⁴", "")],
      "4.5 × 10⁴"),
    W("Ordering",
      "Order 6 × 10⁻³, 2.1 × 10⁻², 9.9 × 10⁻⁴ from smallest.",
      [("smallest power first: 10⁻⁴, 10⁻³, 10⁻²", "")],
      "9.9 × 10⁻⁴, 6 × 10⁻³, 2.1 × 10⁻²"),
    Y("Small",
      sf("m9u01s2t03", "Write 0.0071 in standard form.", "7.1", -3, "", "7.1 × 10⁻³.")),
    ER("Sign of the power",
       "Write 0.006 in standard form.",
       ["a = 6", "the point moved 3 places", "6 × 10³"],
       2,
       "0.006 is less than 1, so the power is negative: 6 × 10⁻³.",
       [("6 × 10⁻³", "")],
       "Find the first wrong line.", id="m9u01s2t04"),
    X("Positive power for small numbers",
      "Numbers between 0 and 1 have negative powers."),
    T("Real life",
      "Scientists measure galaxies (10²¹ m) and atoms (10⁻¹⁰ m) in standard form; calculators show it as 3E8."),
    K("What to remember",
      "a × 10ⁿ with 1 ≤ a < 10.",
      "Large → positive n; small → negative n.",
      "Compare powers first, then a.",
      "Check by converting back."),
    stops=[
        (0, mcq("m9u01s2k01", "Before you read on: 300 000 000 = ?", [("3 × 10⁸", True, ""), ("3 × 10⁹", False, "")], "", "")),
        (4, num("m9u01s2k02", "8 × 10⁻⁶ as an ordinary number?", 0.000008, "", "0.000 008.")),
        (9, mcq("m9u01s2k03", "Which is in standard form?", [("1.2 × 10⁵", True, ""), ("12 × 10⁴", False, "")], "", "")),
        (14, mcq("m9u01s2k04", "Quick check: bigger?", [("2 × 10⁵", True, ""), ("9 × 10⁴", False, "")], "", "")),
    ],
    practice={
        "req": [
            sf("m9u01s2r01", "Write 7000 in standard form.", "7", 3, "", "", obj="O3"),
            sf("m9u01s2r02", "Write 830 000 in standard form.", "8.3", 5, "", "", obj="O3"),
            sf("m9u01s2r03", "Write 0.09 in standard form.", "9", -2, "", "", obj="O3"),
            sf("m9u01s2r04", "Write 0.000 46 in standard form.", "4.6", -4, "", "", obj="O3"),
            num("m9u01s2r05", "2.5 × 10⁴ as an ordinary number?", 25000, "", "", obj="O3"),
            num("m9u01s2r06", "1.7 × 10⁻³ as an ordinary number?", 0.0017, "", "", obj="O3"),
            mcq("m9u01s2r07", "Which is NOT standard form?", [("0.5 × 10³", True, "a < 1."), ("5 × 10²", False, "")], "", "", obj="O3"),
            mcq("m9u01s2r08", "Smaller?", [("3 × 10⁻⁵", True, ""), ("3 × 10⁻⁴", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            sf("m9u01s2p01", "Write 23 × 10⁶ in standard form.", "2.3", 7, "", "", obj="O3"),
            sf("m9u01s2p02", "Write 0.4 × 10⁻² in standard form.", "4", -3, "", "", obj="O3"),
            sf("m9u01s2p03", "Earth to Moon ≈ 384 000 km. Standard form?", "3.84", 5, "", "", obj="O3"),
            explain("m9u01s2p04", "Explain why 15 × 10³ is not in standard form and correct it.", [("15 is not between 1 and 10", ["15|less than 10|between 1 and 10|1 ≤"]), ("1.5 × 10^4", ["1\\.5"])], 2, "The first number must be at least 1 and less than 10; 15 × 10³ = 1.5 × 10⁴.", "", obj="O3"),
            mcq("m9u01s2p05", "Order smallest first: 4 × 10², 3.9 × 10³, 5 × 10⁻¹", [("5 × 10⁻¹, 4 × 10², 3.9 × 10³", True, ""), ("4 × 10², 5 × 10⁻¹, 3.9 × 10³", False, "")], "", "", obj="O3"),
            sf("m9u01s2p06", "A virus is 0.000 000 12 m wide. Standard form?", "1.2", -7, "", "", obj="O3"),
            num("m9u01s2p07", "How many times bigger is 6 × 10⁵ than 6 × 10²?", 1000, "", "", obj="O3"),
            mcq("m9u01s2p08", "A calculator shows 5.2E-3. This means …", [("5.2 × 10⁻³", True, ""), ("5.2 − 3", False, "")], "", "", obj="O3"),
        ],
        "adv": [
            sf("m9u01s2a01", "* Advanced. Work out (3 × 10⁴) × (2 × 10³) in standard form.", "6", 7, "Multiply 3 × 2, add powers.", "", diff="H", obj="O3"),
            sf("m9u01s2a02", "* Advanced. Work out (8 × 10⁵) ÷ (4 × 10⁻²) in standard form.", "2", 7, "", "", diff="VH", obj="O3"),
            sf("m9u01s2a03", "* Advanced. Work out (5 × 10³) × (4 × 10²) in standard form.", "2", 6, "20 × 10⁵.", "", diff="VH", obj="O3"),
        ],
        "more": [
            sf("m9u01s2m01", "Write 900 in standard form.", "9", 2, "", "", obj="O3"),
            sf("m9u01s2m02", "Write 0.5 in standard form.", "5", -1, "", "", obj="O3"),
            num("m9u01s2m03", "3 × 10⁴?", 30000, "", "", obj="O3"),
            num("m9u01s2m04", "6 × 10⁻²?", 0.06, "", "", obj="O3"),
            sf("m9u01s2m05", "Write 41 000 in standard form.", "4.1", 4, "", "", obj="O3"),
            mcq("m9u01s2m06", "Bigger?", [("1 × 10³", True, ""), ("9 × 10²", False, "")], "", "", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 1.3 Indices
# =====================================================================================================
NOTES[(1, "1.3")] = L(
    H("Halving a sheet",
      "Fold a sheet of paper in half again and again. After each fold the thickness doubles; going backwards, each unfold halves it.",
      "If 2⁵ = 32 and each step back divides by 2, what should 2⁰ and 2⁻¹ be? Try it before you read on."),
    R("Powers",
      "2⁵ = 2 × 2 × 2 × 2 × 2 = 32.",
      qq=num("m9u01s3t01", "3⁴ = ?", 81, "", "81.")),
    I("Zero and negative indices",
      "Moving down a power divides by the base each time:",
      table=[["2⁻³", "2⁻²", "2⁻¹", "2⁰", "2¹", "2²", "2³"], ["1/8", "1/4", "1/2", "1", "2", "4", "8"]],
      then=["So **a⁰ = 1** (any non-zero a) and **a⁻ⁿ = 1/aⁿ**. For example 5⁻² = 1/25 and 10⁻³ = 1/1000."]),
    I("Index laws",
      "Same base: **multiply → add the indices**: 3⁴ × 3² = 3⁶. **Divide → subtract**: 7⁵ ÷ 7² = 7³.",
      "These laws work with negative and zero indices too: 4³ × 4⁻⁵ = 4⁻², and 9² ÷ 9² = 9⁰ = 1.",
      "They only work when the **bases are the same**."),
    Y("Negative index",
      fr("m9u01s3t02", "Write 3⁻² as a fraction.", 1, 9, "", "1/9.")),
    M("How do I use the index laws?",
      "Check the bases are the same.",
      "Multiplying: add the indices; dividing: subtract them.",
      "Watch signs with negative indices.",
      "Use a⁰ = 1 and a⁻ⁿ = 1/aⁿ to get a value."),
    W("Multiply",
      "Simplify 5³ × 5⁻⁷.",
      [("3 + (−7) = −4", "")],
      "5⁻⁴"),
    W("Divide",
      "Simplify 6⁻² ÷ 6⁻⁵.",
      [("−2 − (−5) = 3", "")],
      "6³"),
    W("Value",
      "Work out 2⁻⁵.",
      [("1/2⁵ = 1/32", "")],
      "1/32"),
    W("Missing index",
      "8⁴ × 8^? = 8⁻¹. Find ?",
      [("4 + ? = −1", ""), ("? = −5", "")],
      "−5"),
    Y("Divide",
      num("m9u01s3t03", "10⁻² ÷ 10³ = 10^? Find the index.", -5, "", "−5.")),
    ER("Negative index means negative number",
       "Work out 4⁻².",
       ["4⁻² = −16"],
       0,
       "A negative index means a reciprocal, not a negative number: 4⁻² = 1/16.",
       [("4⁻² = 1/4² = 1/16", "")],
       "Find the first wrong line.", id="m9u01s3t04"),
    X("Negative index → negative answer",
      "a⁻ⁿ = 1/aⁿ, which is positive when a is positive."),
    T("Real life",
      "Computer memory doubles (2¹⁰ bytes = 1 KiB), and medicine halves in the body – both use indices."),
    K("What to remember",
      "a⁰ = 1; a⁻ⁿ = 1/aⁿ.",
      "aᵐ × aⁿ = aᵐ⁺ⁿ; aᵐ ÷ aⁿ = aᵐ⁻ⁿ.",
      "Laws need the same base.",
      "Negative index ≠ negative number."),
    stops=[
        (0, num("m9u01s3k01", "Before you read on: 2⁰ = ?", 1, "", "1.")),
        (4, num("m9u01s3k02", "2⁻¹ as a decimal?", 0.5, "", "0.5.")),
        (9, num("m9u01s3k03", "3⁴ × 3⁻² = 3^? Index?", 2, "", "2.")),
        (14, num("m9u01s3k04", "Quick check: 7⁰ = ?", 1, "", "1.")),
    ],
    practice={
        "req": [
            num("m9u01s3r01", "5⁰ = ?", 1, "", "", obj="O4"),
            fr("m9u01s3r02", "2⁻³ = ?", 1, 8, "", "", obj="O4"),
            fr("m9u01s3r03", "10⁻² = ?", 1, 100, "", "", obj="O4"),
            num("m9u01s3r04", "4² × 4³ = 4^? Index?", 5, "", "", obj="O4"),
            num("m9u01s3r05", "9⁶ ÷ 9² = 9^? Index?", 4, "", "", obj="O4"),
            num("m9u01s3r06", "3² × 3⁻⁵ = 3^? Index?", -3, "", "", obj="O4"),
            num("m9u01s3r07", "2⁻¹ ÷ 2³ = 2^? Index?", -4, "", "", obj="O4"),
            fr("m9u01s3r08", "6⁻¹ = ?", 1, 6, "", "", obj="O4"),
        ],
        "prac": [
            num("m9u01s3p01", "5⁻³ ÷ 5⁻⁷ = 5^? Index?", 4, "", "", obj="O4"),
            num("m9u01s3p02", "(2⁴ × 2⁻¹) ÷ 2⁵ = 2^? Index?", -2, "", "", obj="O4"),
            fr("m9u01s3p03", "Work out 4⁻³.", 1, 64, "", "", obj="O4"),
            explain("m9u01s3p04", "Use the index law for division to explain why 8⁰ = 1.", [("8^n ÷ 8^n", ["÷|divide|same"]), ("= 1", ["= ?1|equals 1|is 1|one"])], 2, "8ⁿ ÷ 8ⁿ = 8ⁿ⁻ⁿ = 8⁰, but any number divided by itself is 1, so 8⁰ = 1.", "", obj="O4"),
            num("m9u01s3p05", "7^? × 7² = 7⁻³. Find ?", -5, "", "", obj="O4"),
            num("m9u01s3p06", "Work out 2⁻² × 2⁵.", 8, "2³.", "", obj="O4"),
            num("m9u01s3p07", "Work out 10³ × 10⁻⁵ as a decimal.", 0.01, "", "", obj="O4"),
            mcq("m9u01s3p08", "Can 2³ × 3² be simplified with the index laws?", [("No – different bases", True, ""), ("Yes, 6⁵", False, "")], "", "", obj="O4"),
        ],
        "adv": [
            fr("m9u01s3a01", "* Advanced. Work out (1/2)⁻³ … careful: write 2⁻³ ÷ 2⁻¹ as a fraction.", 1, 4, "2⁻².", "", diff="H", obj="O4"),
            num("m9u01s3a02", "* Advanced. 3ⁿ = 1/81. n?", -4, "", "", diff="H", obj="O4"),
            num("m9u01s3a03", "* Advanced. 2ˣ × 2ˣ = 2⁻⁶. x?", -3, "", "", diff="VH", obj="O4"),
        ],
        "more": [
            num("m9u01s3m01", "100⁰?", 1, "", "", obj="O4"),
            fr("m9u01s3m02", "3⁻¹?", 1, 3, "", "", obj="O4"),
            num("m9u01s3m03", "6² × 6⁴ = 6^?", 6, "", "", obj="O4"),
            num("m9u01s3m04", "8⁵ ÷ 8⁴ = 8^?", 1, "", "", obj="O4"),
            num("m9u01s3m05", "2⁻³ × 2³ = 2^?", 0, "", "", obj="O4"),
            fr("m9u01s3m06", "5⁻²?", 1, 25, "", "", obj="O4"),
        ],
    },
)
NOTES[(1, "1.3")]["practice"]["adv"][0] = fr("m9u01s3a01", "* Advanced. Work out 2⁻³ ÷ 2⁻¹.", 1, 4, "Subtract the indices: 2⁻².", "1/4.", diff="H", obj="O4")

# ---- question pictures (Dec 2026): roots on a number line between neighbouring powers (the root is not written), squares and
# cubes from their area/volume, standard-form numbers in a place-value chart, and index laws as jumps along an index line ----
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, hop_line, pv_fig
from maths_notes_v4.s8_u01 import SQ, CUBE, POW
_SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
_I = r"([⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)"
idx = lambda t: int(t.translate(_SUP))


def ROOTS(n, r):
    """n marked between the powers either side of it (as plain numbers, so the root still has to be found)"""
    k = int(round(n ** (1 / r)))
    while k ** r > n: k -= 1
    while (k + 1) ** r <= n: k += 1
    lo, hi = k ** r, (k + 1) ** r
    return {"kind": "numline", "min": lo, "max": hi, "bare": True, "ticks": [[lo, str(lo)], [hi, str(hi)]] + ([[n, str(n)]] if n not in (lo, hi) else []), "marks": [n]}


def LADDER(b, e):
    """powers of b from b² down to the asked index; each step down divides by b ('?' from b⁰ on)"""
    sup = lambda k: str(k).translate(str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻"))
    rows = [{"label": f"{b}{sup(k)}", "segs": [{"t": str(b ** k) if k > 0 else "?", "w": 3, **({"c": 1} if k <= 0 else {})}]} for k in range(2, min(e, 0) - 1, -1)]
    return {"kind": "bars", "rows": rows, "note": f"each step down: ÷ {b}"}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.search(r"([√∛])(\d+) lies", p) or _re.search(r"Estimate ([√∛])(\d+)", p) or _re.search(r"less than ([√∛])(\d+)", p)
    if m: return ROOTS(int(m[2]), 2 if m[1] == "√" else 3)
    if "√n lie between 6 and 7" in p: return {"kind": "numline", "min": 36, "max": 49, "ticks": [[36, "36"], [49, "49"]], "marks": [36, 49]}
    m = _re.search(r"square has area (\d+) cm²", p)
    if m: return SQ(f"{m[1]} cm²")
    m = _re.search(r"cube has volume (\d+) cm³", p) or _re.match(r"^(?:Work out )?∛(\d+)[?.]$", p)
    if m: return CUBE(f"{m[1]} cm³")
    m = _re.match(r"^(\d+(?:\.\d+)?) × 10" + _I + r"(?: as an ordinary number)?\?$", p) or _re.match(r"^Write (\d+(?:\.\d+)?) × 10" + _I + r" as an ordinary number", p)
    if m:
        e = idx(m[2]); x = float(m[1]); res = x * 10 ** e
        return pv_fig(m[1], f"{res:.10f}".rstrip("0").rstrip("."), f"× 10{m[2]}: digits move {abs(e)} place{'s' if abs(e) > 1 else ''} to the {'left' if e > 0 else 'right'}", "left" if e > 0 else "right")
    m = _re.search(r"(?:Write |≈ )([\d ]+(?:\.[\d ]+)?)(?: km)?(?: in standard form|\. Standard form)", p)
    if m and float(m[1].replace(" ", "")) < 100000 and len(m[1].replace(" ", "").partition(".")[2]) <= 6:   # pv_fig's chart runs from ten-thousands to millionths
        x = m[1].replace(" ", ""); f = pv_fig(x, x, ""); f["rows"] = f["rows"][:1]; f["labels"] = [m[1].strip()]; f.pop("move"); return f
    m = _re.match(r"^(?:Work out |Simplify )?(\d+|[a-z])" + _I + r" ([×÷]) \1" + _I + r"(?:[ ,.=?].*)?$", p) or _re.match(r"^(\d+)" + _I + r" ([×÷]) \1" + _I + r" = \1\^\?", p)
    if m:
        a, b = idx(m[2]), idx(m[4])
        if m[3] == "×" and a > 0 and b > 0 and a + b <= 12: return POW((m[1], a, f"{m[1]}{m[2]}"), (m[1], b, f"{m[1]}{m[4]}"))
        by = b if m[3] == "×" else -b
        return hop_line(a, by, f"index {a}, then {'add' if by >= 0 else 'take away'} {abs(by)}".replace("-", "−"))
    m = _re.match(r"^(?:Work out )?(\d+)" + _I + r"(?: = \?|\?|\.| as a fraction)", p)
    if m and idx(m[2]) <= 0 and int(m[1]) <= 100: return LADDER(int(m[1]), idx(m[2]))
    m = _re.search(r"(\d)ⁿ = 1/(\d+)", p)
    if m:
        b, d, e = int(m[1]), int(m[2]), 0
        while b ** -e < d: e -= 1
        return LADDER(b, e)
    m = _re.search(r"why (\d+)⁰ = 1", p)
    if m: return LADDER(int(m[1]), 0)
    m = _re.search(r"√(0\.\d+)", p) or _re.search(r"(\d+)\^\(1/2\)", p)
    if m: return SQ(f"{m[1]} cm²")
    m = _re.search(r"mass of (\d+) × 10" + _I + r" g\. Find the total mass of (\d+) × 10" + _I, p)
    if m: return hop_line(idx(m[2]), idx(m[4]), "powers of 10: add the indices")
    m = _re.search(r"How many times bigger is \d+ × 10" + _I + r" than \d+ × 10" + _I, p)
    if m: return hop_line(idx(m[2]), idx(m[1]) - idx(m[2]), f"from 10{m[2]} to 10{m[1]}")
    m = _re.match(r"^(?:Work out|Calculate) \((\d+) × 10" + _I + r"\) ([×÷]) \((\d+) × 10" + _I + r"\)", p)
    if m:
        a, b = idx(m[2]), idx(m[5]); by = b if m[3] == "×" else -b
        return hop_line(a, by, f"powers of 10: index {a}, then {'add' if by >= 0 else 'take away'} {abs(by)}".replace("-", "−"))
    return None


auto_figs(NOTES, _pic)
test_pic = _pic
