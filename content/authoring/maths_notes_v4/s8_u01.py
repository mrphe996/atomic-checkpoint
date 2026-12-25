# -*- coding: utf-8 -*-
"""Stage 8 · Unit 1 Integers – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}

# =====================================================================================================
# 1.1 Factors, multiples and primes
# =====================================================================================================
NOTES[(1, "1.1")] = L(
    H("Secret codes",
      "Internet security relies on a simple fact: multiplying two big prime numbers is easy, but splitting the answer back into its primes is extremely hard. Banks use numbers hundreds of digits long.",
      "Try a small one: which two prime numbers multiply to make **91**? Try it before you read on."),
    R("Primes, HCF and LCM",
      "A **prime** has exactly two factors: 1 and itself (2, 3, 5, 7, 11, 13 …). 1 is not prime.",
      qq=mcq("m8u01s1t01", "Which of these is prime?", [("53", True, "Only 1 and 53 divide it."), ("51", False, "51 = 3 × 17."), ("57", False, "57 = 3 × 19."), ("49", False, "49 = 7 × 7.")],
             "Test 2, 3, 5, 7.", "53.")),
    I("Products of prime factors",
      "Every integer bigger than 1 is either prime or can be written as a **product of prime factors** – in exactly one way (apart from order).",
      "A **factor tree** splits a number into factor pairs until every branch ends in a prime:",
      table=[["Step", "360"], ["split", "360 = 36 × 10"], ["split again", "36 = 6 × 6 = 2 × 3 × 2 × 3; 10 = 2 × 5"], ["collect primes", "2 × 2 × 2 × 3 × 3 × 5"], ["index form", "2³ × 3² × 5"]],
      then=["Whichever factor pair you start with, you always reach the same primes. 91 = **7 × 13**."]),
    I("HCF and LCM from prime factors",
      "Write both numbers as products of primes. 84 = 2² × 3 × 7 and 90 = 2 × 3² × 5.",
      table=[["", "Rule", "84 and 90"], ["HCF", "primes in BOTH, lowest power", "2 × 3 = 6"], ["LCM", "every prime that appears, highest power", "2² × 3² × 5 × 7 = 1260"]],
      then=["A Venn diagram helps: shared primes go in the overlap. HCF = product of the overlap; LCM = product of everything in the diagram.",
            "Check: HCF × LCM = 6 × 1260 = 7560 = 84 × 90. ✓ (true for any two numbers)"]),
    Y("Prime factors",
      short("m8u01s1t02", "Write 72 as a product of prime factors in index form (e.g. 2^3 × 3^2).", ["2^3×3^2", "2^3 × 3^2", "2³ × 3²", "2³×3²", "/^\\s*2\\s*(\\^|\\*\\*)?\\s*3\\s*[×x*]\\s*3\\s*(\\^|\\*\\*)?\\s*2\\s*$|^2³\\s*[×x*]\\s*3²$/"],
            "72 = 8 × 9.", "72 = 2³ × 3².")),
    M("How do I find the HCF and LCM using primes?",
      "Write each number as a product of prime factors (factor tree or repeated division).",
      "HCF: multiply the primes they share, using the lower power of each.",
      "LCM: multiply every prime that appears, using the higher power of each.",
      "Check: HCF × LCM = the product of the two numbers."),
    W("A factor tree",
      "Write 252 as a product of prime factors.",
      [("252 = 4 × 63", "start with any pair"), ("4 = 2 × 2; 63 = 7 × 9 = 7 × 3 × 3", ""), ("252 = 2² × 3² × 7", "")],
      "2² × 3² × 7", check="4 × 9 × 7 = 252. ✓"),
    W("HCF and LCM",
      "Find the HCF and LCM of 60 and 126.",
      [("60 = 2² × 3 × 5; 126 = 2 × 3² × 7", ""), ("HCF = 2 × 3 = 6", "lower powers of shared primes"), ("LCM = 2² × 3² × 5 × 7 = 1260", "higher powers of all primes")],
      "HCF 6, LCM 1260", check="6 × 1260 = 7560 = 60 × 126. ✓"),
    W("Using index form directly",
      "A = 2³ × 5² × 7 and B = 2 × 5³ × 11. Find the HCF of A and B.",
      [("shared primes: 2 and 5", ""), ("lower powers: 2¹ and 5²", ""), ("HCF = 2 × 25 = 50", "")],
      "50"),
    W("A real problem",
      "Two lighthouses flash every 18 s and 24 s. They flash together at midnight. When do they next flash together?",
      [("LCM of 18 and 24", ""), ("18 = 2 × 3², 24 = 2³ × 3", ""), ("LCM = 2³ × 3² = 72", "")],
      "after 72 seconds"),
    Y("LCM",
      num("m8u01s1t03", "Find the LCM of 40 and 75.", 600, "40 = 2³ × 5, 75 = 3 × 5².", "2³ × 3 × 5² = 600.", errs=[(3000, "That is 40 × 75; use the highest power of each prime once."), (5, "That is the HCF.")])),
    ER("Mixing up the powers",
       "Find the HCF of 2³ × 3 × 5² and 2² × 3³.",
       ["Shared primes: 2 and 3", "Use the higher powers: 2³ × 3³", "HCF = 216"],
       1,
       "For the HCF use the LOWER power of each shared prime (the HIGHER powers are for the LCM).",
       [("Use the lower powers: 2² × 3", ""), ("HCF = 12", "")],
       "Find the first wrong line.", id="m8u01s1t04"),
    X("Swapping the rules",
      "HCF: shared primes, lowest powers. LCM: all primes, highest powers."),
    T("Real life",
      "Gear wheels and timetables use LCMs; cutting material into the biggest equal pieces uses HCFs."),
    K("What to remember",
      "Every integer > 1 has a unique product of prime factors.",
      "Use a factor tree; write the answer in index form.",
      "HCF: shared primes, lowest powers. LCM: all primes, highest powers.",
      "HCF × LCM = product of the two numbers."),
    stops=[
        (0, short("m8u01s1k01", "Before you go on: which two primes multiply to make 91? Write it like 3 × 31.", ["7×13", "7 × 13", "13×7", "13 × 7", "7x13", "13x7", "7 and 13", "13 and 7", "7×13=91", "13×7=91", "/^\\s*(?:7\\s*times\\s*13|13\\s*times\\s*7)\\s*$/i"], "Try the primes in order: 2, 3, 5, 7, …", "91 ÷ 7 = 13, and 7 and 13 are both prime: 7 × 13.")),
        (4, short("m8u01s1k02", "Write 100 as a product of primes in index form. (Type ^ before each power.)", ["2^2×5^2", "2^2 × 5^2", r"/^\s*(?:2\s*(?:\^\s*2|²)\s*[×xX*·]\s*5\s*(?:\^\s*2|²)|5\s*(?:\^\s*2|²)\s*[×xX*·]\s*2\s*(?:\^\s*2|²))\s*$/"], "100 = 10 × 10. Split each 10 into primes.", "100 = 2 × 2 × 5 × 5 = 2² × 5².", mis=[[["2 × 2 × 5 × 5", "2x2x5x5", "2 x 2 x 5 x 5"], "These are the right primes. Now write them in index form."]])),
        (9, num("m8u01s1k03", "HCF of 2² × 3 × 7 and 2 × 3² × 7?", 42, "", "2 × 3 × 7 = 42.")),
        (14, num("m8u01s1k04", "Quick check: HCF × LCM of 12 and 18 = ?", 216, "Same as 12 × 18.", "The HCF is 6 and the LCM is 36: 6 × 36 = 216, the same as 12 × 18.")),
    ],
    practice={
        "req": [
            short("m8u01s1r01", "Write 48 as a product of primes in index form.", ["2^4×3", "2^4 × 3", "2⁴×3", "2⁴ × 3"], "", "2⁴ × 3.", obj="O1"),
            short("m8u01s1r02", "Write 150 as a product of primes in index form.", ["2×3×5^2", "2 × 3 × 5^2", "2×3×5²", "2 × 3 × 5²"], "", "2 × 3 × 5².", obj="O1"),
            num("m8u01s1r03", "HCF of 36 and 54?", 18, "", "18.", obj="O1"),
            num("m8u01s1r04", "LCM of 12 and 20?", 60, "", "60.", obj="O1"),
            num("m8u01s1r05", "HCF of 2³ × 5 and 2 × 5²?", 10, "", "10.", obj="O1"),
            num("m8u01s1r06", "LCM of 2³ × 5 and 2 × 5²?", 200, "", "2³ × 5² = 200.", obj="O1"),
            mcq("m8u01s1r07", "Which is NOT a product of primes?", [("2 × 9", True, "9 is not prime."), ("2 × 3 × 3", False, ""), ("5 × 7", False, "")], "", "", obj="O1"),
            num("m8u01s1r08", "What number is 2² × 3 × 11?", 132, "", "132.", obj="O1"),
        ],
        "prac": [
            num("m8u01s1p01", "HCF of 84 and 210?", 42, "", "42.", obj="O1"),
            num("m8u01s1p02", "LCM of 28 and 42?", 84, "", "84.", obj="O1"),
            num("m8u01s1p03", "Buses leave every 14 min and 21 min. Both leave at 8:00. Minutes until they next leave together?", 42, "", "42.", obj="O1"),
            num("m8u01s1p04", "A floor 360 cm by 450 cm is covered with the largest possible equal square tiles. Side of each tile (cm)?", 90, "HCF.", "90 cm.", obj="O1"),
            explain("m8u01s1p05", "Explain why 2⁴ × 3 × 5 cannot be a square number.", [("powers must all be even", ["even|pair"]), ("3 and 5 have power 1 / odd", ["odd|power 1|once|3 and 5"])], 2, "A square has every prime to an even power; here 3 and 5 appear only once (odd powers).", "", obj="O1"),
            num("m8u01s1p06", "The HCF of two numbers is 6 and their LCM is 180. One number is 36. Find the other.", 30, "HCF × LCM = product.", "1080 ÷ 36 = 30.", obj="O1"),
            num("m8u01s1p07", "Smallest number you must multiply 2³ × 3 by to make a square number?", 6, "Make all powers even.", "× 2 × 3 = 6 → 2⁴ × 3².", diff="H", obj="O1"),
            mcq("m8u01s1p08", "Is 221 prime?", [("No – 13 × 17", True, ""), ("Yes", False, "")], "Try primes up to 15.", "", obj="O1"),
        ],
        "adv": [
            num("m8u01s1a01", "* Advanced. Find the smallest number that is divisible by every whole number from 1 to 10.", 2520, "LCM of 1–10.", "2³ × 3² × 5 × 7 = 2520.", diff="VH", obj="O1"),
            num("m8u01s1a02", "* Advanced. How many factors does 2³ × 3² have?", 12, "(3 + 1)(2 + 1).", "12.", diff="VH", obj="O1"),
            explain("m8u01s1a03", "* Advanced. Show that the HCF of any two consecutive integers is 1.", [("any common factor divides their difference", ["difference|divides 1|subtract"]), ("difference is 1", ["1\\b|one"])], 2, "A common factor of n and n + 1 must divide their difference, which is 1, so the HCF is 1.", "", diff="VH", obj="O1"),
        ],
        "more": [
            short("m8u01s1m01", "Write 30 as a product of primes.", ["2×3×5", "2 × 3 × 5"], "", "2 × 3 × 5.", obj="O1"),
            num("m8u01s1m02", "HCF of 24 and 40?", 8, "", "8.", obj="O1"),
            num("m8u01s1m03", "LCM of 9 and 15?", 45, "", "45.", obj="O1"),
            num("m8u01s1m04", "What number is 2³ × 7?", 56, "", "56.", obj="O1"),
            num("m8u01s1m05", "HCF of 45 and 75?", 15, "", "15.", obj="O1"),
            num("m8u01s1m06", "LCM of 16 and 24?", 48, "", "48.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 1.2 Multiplying and dividing integers
# =====================================================================================================
NOTES[(1, "1.2")] = L(
    H("Falling temperatures",
      "Overnight, the temperature on a mountain falls by **3 °C every hour** for 6 hours. A scientist writes this as **6 × (−3)**.",
      "What is the total change? And what does **(−3) × (−6)** mean – could a negative times a negative be positive? Think about it before you read on."),
    R("Negative × positive",
      "4 × (−5) = −20: four lots of −5.",
      qq=num("m8u01s2t01", "Work out (−7) × 6.", -42, "", "−42.")),
    I("Why negative × negative is positive",
      "Look at the pattern as the first number goes down by 1:",
      table=[["Calculation", "Answer"], ["3 × (−4)", "−12"], ["2 × (−4)", "−8"], ["1 × (−4)", "−4"], ["0 × (−4)", "0"], ["(−1) × (−4)", "4"], ["(−2) × (−4)", "8"]],
      then=["The answers go up by 4 each time, so the pattern continues into positive numbers: **negative × negative = positive**.",
            "Division follows the same sign rules, because it is the inverse of multiplication: (−24) ÷ (−6) = 4 since 4 × (−6) = −24."]),
    I("Sign rules and order of operations",
      table=[["Signs", "Answer"], ["+ × + or − × −", "positive"], ["+ × − or − × +", "negative"]],
      then=["Brackets first, then **indices** (powers), then × and ÷, then + and −.",
            "Careful: (−3)² = (−3) × (−3) = 9, but −3² = −(3²) = −9. The brackets matter."]),
    Y("Two negatives",
      num("m8u01s2t02", "Work out (−8) × (−5).", 40, "Same signs.", "40.", errs=[(-40, "Negative × negative is positive.")])),
    M("How do I multiply and divide integers?",
      "Work out the size, ignoring signs.",
      "Same signs → positive; different signs → negative.",
      "For longer calculations, follow brackets, indices, × ÷, + −.",
      "Count the negatives in a product: an even number of negatives gives a positive answer."),
    W("Division",
      "Work out (−56) ÷ (−8) and 56 ÷ (−8).",
      [("56 ÷ 8 = 7", "size"), ("(−56) ÷ (−8): same signs → 7", ""), ("56 ÷ (−8): different signs → −7", "")],
      "7 and −7"),
    W("Three numbers",
      "Work out (−2) × (−3) × (−5).",
      [("(−2) × (−3) = 6", ""), ("6 × (−5) = −30", ""), ("three negatives → negative", "odd number of negatives")],
      "−30"),
    W("Order of operations",
      "Work out 4 − 3 × (−2)².",
      [("index first: (−2)² = 4", ""), ("multiply: 3 × 4 = 12", ""), ("4 − 12 = −8", "")],
      "−8"),
    W("Substituting",
      "Find the value of 2a² − 3b when a = −4 and b = −5.",
      [("a² = (−4)² = 16", ""), ("2 × 16 = 32", ""), ("3b = 3 × (−5) = −15", ""), ("32 − (−15) = 47", "")],
      "47"),
    Y("Order",
      num("m8u01s2t03", "Work out (−12) ÷ 3 + (−2) × (−7).", 10, "Do ÷ and × first.", "−4 + 14 = 10.", errs=[(-18, "(−2) × (−7) = +14.")])),
    ER("Squaring a negative",
       "Work out −5² and (−5)².",
       ["−5² = (−5) × (−5) = 25", "(−5)² = 25"],
       0,
       "Without brackets only the 5 is squared: −5² = −(5 × 5) = −25.",
       [("−5² = −25", ""), ("(−5)² = 25", "")],
       "Find the first wrong line.", id="m8u01s2t04"),
    X("−3² vs (−3)²",
      "Brackets decide what is squared. Most calculators follow this rule too."),
    T("Count the negatives",
      "In a long product, count the negative numbers: even → positive answer, odd → negative."),
    K("What to remember",
      "Same signs → positive; different signs → negative (× and ÷).",
      "The pattern explains why − × − = +.",
      "Order: brackets, indices, × ÷, + −.",
      "(−a)² is positive; −a² is negative."),
    stops=[
        (0, num("m8u01s2k01", "Before you go on: 6 × (−3) = ?", -18, "", "−18.")),
        (4, num("m8u01s2k02", "(−9) × (−4) = ?", 36, "", "36.")),
        (9, num("m8u01s2k03", "(−2)³ = ?", -8, "(−2) × (−2) × (−2).", "−8.", errs=[(8, "Three negatives give a negative.")])),
        (14, num("m8u01s2k04", "Quick check: 20 ÷ (−4) − (−3) = ?", -2, "", "−5 + 3 = −2.")),
    ],
    practice={
        "req": [
            num("m8u01s2r01", "(−6) × 7 = ?", -42, "", "−42.", obj="O2"),
            num("m8u01s2r02", "(−11) × (−3) = ?", 33, "", "33.", obj="O2"),
            num("m8u01s2r03", "(−72) ÷ 9 = ?", -8, "", "−8.", obj="O2"),
            num("m8u01s2r04", "(−45) ÷ (−5) = ?", 9, "", "9.", obj="O2"),
            num("m8u01s2r05", "(−4)² = ?", 16, "", "16.", obj="O2"),
            num("m8u01s2r06", "−4² = ?", -16, "", "−16.", obj="O2"),
            num("m8u01s2r07", "3 × (−2) × (−5) = ?", 30, "", "30.", obj="O2"),
            num("m8u01s2r08", "(−3) × 4 − 5 = ?", -17, "", "−17.", obj="O2"),
        ],
        "prac": [
            num("m8u01s2p01", "(−2) × (−3) × (−4) × (−5) = ?", 120, "Four negatives.", "120.", obj="O2"),
            num("m8u01s2p02", "5 − 2 × (−3)² = ?", -13, "", "5 − 18 = −13.", obj="O2"),
            num("m8u01s2p03", "x = −3. Find 4x² − x.", 39, "", "36 + 3 = 39.", obj="O2"),
            num("m8u01s2p04", "(−48) ÷ (−6) ÷ (−2) = ?", -4, "", "8 ÷ (−2) = −4.", obj="O2"),
            num("m8u01s2p05", "☐ × (−7) = 63. Find ☐.", -9, "", "−9.", obj="O2"),
            explain("m8u01s2p06", "Use a pattern to explain why (−3) × (−2) = 6.", [("pattern 3 × −2 = −6, 2 × −2 = −4 … goes up by 2", ["pattern|goes up|increase|−6|−4|-6|-4"]), ("continues to 6", ["\\b6\\b"])], 2, "3 × (−2) = −6, 2 × (−2) = −4, 1 × (−2) = −2, 0 × (−2) = 0: up by 2 each time, so (−1) × (−2) = 2, (−2) × (−2) = 4, (−3) × (−2) = 6.", "", obj="O2"),
            num("m8u01s2p07", "a = −2, b = 5. Find (a − b)².", 49, "", "(−7)² = 49.", obj="O2"),
            mcq("m8u01s2p08", "The product of 7 negative numbers is …", [("negative", True, "Odd number of negatives."), ("positive", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m8u01s2a01", "* Advanced. Find the value of (−1)¹⁰⁰ + (−1)¹⁰¹.", 0, "", "1 + (−1) = 0.", diff="H", obj="O2"),
            num("m8u01s2a02", "* Advanced. x = −2, y = −3. Find x³ − y².", -17, "", "−8 − 9 = −17.", diff="H", obj="O2"),
            explain("m8u01s2a03", "* Advanced. Two integers multiply to −24 and add to 5. Find them and explain how you know one is negative.", [("8 and −3", ["8.*−3|8.*-3|−3.*8|-3.*8"]), ("product negative → different signs", ["different signs|one negative|negative product"])], 2, "The product is negative, so they have different signs. 8 × (−3) = −24 and 8 + (−3) = 5.", "", diff="VH", obj="O2"),
        ],
        "more": [
            num("m8u01s2m01", "(−5) × (−5) = ?", 25, "", "25.", obj="O2"),
            num("m8u01s2m02", "(−36) ÷ 4 = ?", -9, "", "−9.", obj="O2"),
            num("m8u01s2m03", "8 × (−9) = ?", -72, "", "−72.", obj="O2"),
            num("m8u01s2m04", "(−3)³ = ?", -27, "", "−27.", obj="O2"),
            num("m8u01s2m05", "(−100) ÷ (−25) = ?", 4, "", "4.", obj="O2"),
            num("m8u01s2m06", "2 − (−3) × 4 = ?", 14, "", "14.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 1.3 Square roots and cube roots
# =====================================================================================================
NOTES[(1, "1.3")] = L(
    H("A square garden",
      "A square vegetable patch has an area of **50 m²**. A gardener wants to put a fence along one side.",
      "Is one side 7 m, 8 m or somewhere in between? How could you estimate it without a calculator? Try it before you read on."),
    R("Squares and cubes",
      "5² = 25, 4³ = 64. A square root undoes squaring: √25 = 5.",
      qq=num("m8u01s3t01", "What is ∛64?", 4, "Which number cubed gives 64?", "4.")),
    I("Positive and negative square roots",
      "5² = 25 and (−5)² = 25. So 25 has **two** square roots: **5 and −5**, written **±5**.",
      "The symbol √ means the **positive** root: √25 = 5. In a real-life length only the positive root makes sense.",
      "A **cube root** has only one value: (−3)³ = −27, so ∛(−27) = **−3**. Negative numbers have no square root among the numbers you know, but they do have a cube root."),
    I("Estimating roots",
      "√50 lies between the square roots of the squares either side: 49 < 50 < 64, so 7 < √50 < 8.",
      "50 is very close to 49, so √50 is just over 7 (in fact 7.07…). The garden side is about **7.1 m**.",
      "Number sets: **natural numbers** 1, 2, 3 …; **integers** …, −2, −1, 0, 1, 2 …; **rational numbers** – any number that can be written as a fraction of integers (3/4, −5, 0.2)."),
    Y("Two roots",
      mcq("m8u01s3t02", "Solve x² = 81.", [("x = 9 or x = −9", True, ""), ("x = 9 only", False, "(−9)² = 81 too."), ("x = 40.5", False, "")], "", "")),
    M("How do I find or estimate a root?",
      "Know squares to 15² and cubes to 5³ (and 10³).",
      "For x² = n remember both roots ±√n; for x³ = n there is one root (with the same sign as n).",
      "To estimate √n, find the square numbers either side of n.",
      "Decide which is closer and refine (e.g. to 1 d.p.)."),
    W("A negative cube root",
      "Find ∛(−125).",
      [("5³ = 125", ""), ("(−5)³ = −125", "odd power keeps the sign")],
      "−5"),
    W("Estimating",
      "Estimate √90 to 1 decimal place.",
      [("81 < 90 < 100 → 9 < √90 < 10", ""), ("9.5² = 90.25 – just above 90", ""), ("9.4² = 88.36 – below", ""), ("√90 ≈ 9.5", "90 is closer to 90.25")],
      "about 9.5"),
    W("Solving",
      "Solve x² + 7 = 56.",
      [("x² = 49", ""), ("x = ±7", "")],
      "x = 7 or x = −7", check="(−7)² + 7 = 56. ✓"),
    W("Classifying numbers",
      "Classify −4, 0.25, 7 and 2/3.",
      [("7: natural, integer, rational", ""), ("−4: integer, rational", ""), ("0.25 = 1/4 and 2/3: rational", "")],
      "all are rational; 7 and −4 are integers; only 7 is natural"),
    Y("Estimate",
      mcq("m8u01s3t03", "Between which two integers is √30?", [("5 and 6", True, "25 < 30 < 36."), ("4 and 5", False, ""), ("15 and 16", False, "That is halving, not square-rooting.")], "", "")),
    ER("Forgetting the negative root",
       "Solve x² = 36.",
       ["x = √36", "x = 6"],
       1,
       "(−6)² = 36 as well, so there are two solutions.",
       [("x = 6 or x = −6", "")],
       "Find the first wrong line.", id="m8u01s3t04"),
    X("Only one answer to x² = n",
      "x² = n (n > 0) always has two solutions: ±√n."),
    T("Real life",
      "Engineers use square roots for side lengths from areas, and cube roots for side lengths from volumes."),
    K("What to remember",
      "Positive numbers have two square roots, ±√n; √ alone means the positive one.",
      "Every number has exactly one cube root; ∛ of a negative is negative.",
      "Estimate roots using the squares (or cubes) either side.",
      "Natural numbers ⊂ integers ⊂ rational numbers."),
    stops=[
        (0, mcq("m8u01s3k01", "Before you go on: the side of a 50 m² square is …", [("between 7 m and 8 m", True, "49 < 50 < 64."), ("exactly 25 m", False, "That is half, not the square root.")], "", "")),
        (4, short("m8u01s3k02", "Write the square roots of 144.", ["±12", "12 and -12", r"/^\s*(?:\+\s*\/?\s*[-−]\s*12|\+?\s*12\s*(?:,|;|and|or)\s*[-−]\s*12|[-−]\s*12\s*(?:,|;|and|or)\s*\+?\s*12)\s*$/i", "plus or minus 12"], "144 has two square roots: a positive one and a negative one.", "12² = 144 and (−12)² = 144: ±12.", mis=[[["12"], "That is only one of them. Which negative number squared is 144?"]])),
        (9, num("m8u01s3k03", "∛(−8) = ?", -2, "", "(−2) × (−2) × (−2) = −8.")),
        (14, mcq("m8u01s3k04", "Quick check: √70 is closest to …", [("8.4", True, "8.4² = 70.56."), ("8.9", False, ""), ("35", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m8u01s3r01", "√169 = ?", 13, "", "13.", obj="O3"),
            num("m8u01s3r02", "∛1000 = ?", 10, "", "10.", obj="O3"),
            num("m8u01s3r03", "∛(−64) = ?", -4, "", "−4.", obj="O3"),
            mcq("m8u01s3r04", "Solve x² = 121.", [("±11", True, ""), ("11 only", False, "")], "", "", obj="O3"),
            mcq("m8u01s3r05", "√45 lies between …", [("6 and 7", True, ""), ("7 and 8", False, "")], "", "", obj="O3"),
            mcq("m8u01s3r06", "Which is NOT an integer?", [("0.5", True, ""), ("−3", False, ""), ("0", False, "")], "", "", obj="O3"),
            num("m8u01s3r07", "(−6)² = ?", 36, "", "36.", obj="O3"),
            num("m8u01s3r08", "A cube has volume 27 cm³. Edge (cm)?", 3, "", "3.", obj="O3"),
        ],
        "prac": [
            num("m8u01s3p01", "Estimate √20 to 1 d.p.", 4.5, "4.5² = 20.25.", "4.5.", tol=0.05, obj="O3"),
            num("m8u01s3p02", "Solve x³ = −343.", -7, "", "−7.", obj="O3"),
            mcq("m8u01s3p03", "Solve 2x² = 98.", [("x = ±7", True, ""), ("x = ±49", False, ""), ("x = 7", False, "")], "", "", obj="O3"),
            num("m8u01s3p04", "A square field has area 2.25 ha = 22 500 m². Side (m)?", 150, "", "150.", obj="O3"),
            explain("m8u01s3p05", "Explain why −16 has no square root among the numbers you know, but −8 has a cube root.", [("square of any number is not negative", ["never negative|positive|both|same sign|non.?negative"]), ("(−2)³ = −8", ["−2|-2"])], 2, "Any number squared is positive (or 0), so nothing squares to −16. But (−2)³ = −8, so ∛(−8) = −2.", "", obj="O3"),
            grid("m8u01s3p06", "Which sets does each number belong to?", ["natural", "integer only", "rational only"], [("12", "natural"), ("−5", "integer only"), ("3/7", "rational only"), ("0", "integer only")], "", "", obj="O3"),
            num("m8u01s3p07", "Estimate ∛50 to the nearest whole number.", 4, "27 < 50 < 64.", "4 (3.7…).", obj="O3"),
            num("m8u01s3p08", "Find the positive solution of x² − 10 = 54.", 8, "", "8.", obj="O3"),
        ],
        "adv": [
            num("m8u01s3a01", "* Advanced. A cube has surface area 150 cm². Find its volume (cm³).", 125, "Each face 25 cm².", "Edge 5 → 125.", diff="H", obj="O3"),
            num("m8u01s3a02", "placeholder", 0, "", "", obj="O3"),
            num("m8u01s3a03", "* Advanced. How many integers n satisfy n² < 50?", 15, "−7 … 7.", "15.", diff="VH", obj="O3"),
        ],
        "more": [
            num("m8u01s3m01", "√225 = ?", 15, "", "15.", obj="O3"),
            num("m8u01s3m02", "∛125 = ?", 5, "", "5.", obj="O3"),
            num("m8u01s3m03", "∛(−1) = ?", -1, "", "−1.", obj="O3"),
            mcq("m8u01s3m04", "x² = 64 →", [("±8", True, ""), ("8 only", False, "")], "", "", obj="O3"),
            mcq("m8u01s3m05", "√60 is between …", [("7 and 8", True, ""), ("8 and 9", False, "")], "", "", obj="O3"),
            num("m8u01s3m06", "(−9)² = ?", 81, "", "81.", obj="O3"),
        ],
    },
)
# fix the comparison question: ∛999 ≈ 9.9967 > √99 ≈ 9.9499
NOTES[(1, "1.3")]["practice"]["adv"][1] = mcq("m8u01s3a02", "* Advanced. Which is larger: √99 or ∛999?", [("∛999", True, "∛999 ≈ 9.997, √99 ≈ 9.950."), ("√99", False, "√99 ≈ 9.95.")], "Both are just under 10 – which is closer?", "∛999.", diff="VH", obj="O3")

# =====================================================================================================
# 1.4 Indices
# =====================================================================================================
NOTES[(1, "1.4")] = L(
    H("Bacteria",
      "A colony of bacteria **doubles every hour**. It starts with 1 cell. After 10 hours there are 2¹⁰ cells.",
      "How many is that? After 10 hours and another 5 hours, how could you write the number as a single power of 2? Try it before you read on."),
    R("Powers",
      "3⁴ = 3 × 3 × 3 × 3 = 81. The small number is the **index** (power).",
      qq=num("m8u01s4t01", "Work out 2⁵.", 32, "", "32.")),
    I("Multiplying and dividing powers",
      "5³ × 5² = (5 × 5 × 5) × (5 × 5) = 5⁵. The indices **add**.",
      "5⁶ ÷ 5² = (5 × 5 × 5 × 5 × 5 × 5) ÷ (5 × 5) = 5⁴. The indices **subtract**.",
      table=[["Rule (same base)", "Example"], ["a^m × a^n = a^(m+n)", "2¹⁰ × 2⁵ = 2¹⁵"], ["a^m ÷ a^n = a^(m−n)", "7⁸ ÷ 7³ = 7⁵"]],
      then=["Bacteria: 2¹⁰ = 1024 cells after 10 hours; after 15 hours 2¹⁰ × 2⁵ = **2¹⁵** = 32 768."]),
    I("The zero index",
      "Look at the pattern: 5³ = 125, 5² = 25, 5¹ = 5, 5⁰ = ? – each step divides by 5, so 5⁰ = 5 ÷ 5 = **1**.",
      "Also 5³ ÷ 5³ = 5⁰, and any number except 0, divided by itself, is 1. So **a⁰ = 1** for any non-zero a.",
      "The rules only work when the **bases are the same**: 2³ × 3² can't be simplified to one power."),
    Y("Simplify",
      short("m8u01s4t02", "Write 4⁷ × 4³ as a single power of 4.", ["4^10", "4¹⁰"], "Add the indices.", "4¹⁰.")),
    M("How do I simplify powers?",
      "Check the bases are the same.",
      "Multiplying: add the indices. Dividing: subtract the indices.",
      "Anything (non-zero) to the power 0 is 1.",
      "Check by writing out a small case in full."),
    W("Dividing",
      "Simplify 9⁸ ÷ 9⁵ and work it out.",
      [("8 − 5 = 3", ""), ("9³ = 729", "")],
      "9³ = 729"),
    W("Mixed",
      "Simplify 3⁴ × 3⁵ ÷ 3⁶.",
      [("3⁴ × 3⁵ = 3⁹", "add"), ("3⁹ ÷ 3⁶ = 3³", "subtract"), ("= 27", "")],
      "3³ = 27"),
    W("A zero index",
      "Work out 7⁰ + 2³.",
      [("7⁰ = 1", ""), ("2³ = 8", ""), ("1 + 8 = 9", "")],
      "9"),
    W("Letters",
      "Simplify x⁵ × x² ÷ x⁴.",
      [("x⁵ × x² = x⁷", ""), ("x⁷ ÷ x⁴ = x³", "")],
      "x³"),
    Y("Missing index",
      num("m8u01s4t03", "6⁹ ÷ 6^☐ = 6². Find ☐.", 7, "9 − ☐ = 2.", "7.", errs=[(11, "Dividing subtracts the indices.")])),
    ER("Multiplying the indices",
       "Simplify 2³ × 2⁴.",
       ["2³ × 2⁴ = 2¹²", "because 3 × 4 = 12"],
       0,
       "When multiplying powers of the same base, ADD the indices: 2 × 2 × 2 times 2 × 2 × 2 × 2 is seven 2s.",
       [("2³ × 2⁴ = 2⁷", "")],
       "Find the first wrong line.", id="m8u01s4t04"),
    X("Multiplying the indices",
      "a^m × a^n = a^(m+n), not a^(m×n)."),
    T("Real life",
      "Computer memory doubles in powers of 2: 2¹⁰ = 1024 bytes is about a kilobyte."),
    K("What to remember",
      "a^m × a^n = a^(m+n).",
      "a^m ÷ a^n = a^(m−n).",
      "a⁰ = 1 (a ≠ 0).",
      "The rules need the same base."),
    stops=[
        (0, num("m8u01s4k01", "Before you go on: 2¹⁰ = ?", 1024, "", "2⁵ = 32, and 2¹⁰ = 32 × 32 = 1024.")),
        (4, short("m8u01s4k02", "Simplify 10⁴ × 10³. Write it as one power of 10. (Type ^ before the power.)", ["10^7", "10⁷"], "Four tens times three tens: how many tens are multiplied?", "4 + 3 = 7, so 10⁷.", mis=[[["10000000", "10 000 000", "10,000,000"], "The value is right. Write it as one power of 10."]])),
        (9, num("m8u01s4k03", "Work out 123⁰.", 1, "", "Every number except 0 gives 1 when the power is 0.")),
        (14, short("m8u01s4k04", "Quick check: simplify y⁹ ÷ y⁹.", ["1", "y^0", "y⁰"], "What is any number divided by itself?", "9 − 9 = 0, and y⁰ = 1.")),
    ],
    practice={
        "req": [
            short("m8u01s4r01", "Simplify 3² × 3⁶.", ["3^8", "3⁸"], "", "3⁸.", obj="O4"),
            short("m8u01s4r02", "Simplify 5⁹ ÷ 5⁴.", ["5^5", "5⁵"], "", "5⁵.", obj="O4"),
            num("m8u01s4r03", "Work out 4⁰.", 1, "", "1.", obj="O4"),
            short("m8u01s4r04", "Simplify a³ × a⁴.", ["a^7", "a⁷"], "", "a⁷.", obj="O4"),
            short("m8u01s4r05", "Simplify b¹⁰ ÷ b³.", ["b^7", "b⁷"], "", "b⁷.", obj="O4"),
            num("m8u01s4r06", "2³ × 2² = 2^☐. Find ☐.", 5, "", "5.", obj="O4"),
            num("m8u01s4r07", "Work out 10⁶ ÷ 10⁴.", 100, "", "100.", obj="O4"),
            mcq("m8u01s4r08", "Can 2³ × 5² be written as a single power?", [("No – different bases", True, ""), ("Yes, 10⁵", False, "")], "", "", obj="O4"),
        ],
        "prac": [
            short("m8u01s4p01", "Simplify 7³ × 7⁵ ÷ 7².", ["7^6", "7⁶"], "", "7⁶.", obj="O4"),
            num("m8u01s4p02", "2^☐ × 2⁴ = 2¹¹. Find ☐.", 7, "", "7.", obj="O4"),
            short("m8u01s4p03", "Simplify x² × x × x⁴. (x = x¹)", ["x^7", "x⁷"], "", "x⁷.", obj="O4"),
            num("m8u01s4p04", "Work out 3⁵ ÷ 3³ + 5⁰.", 10, "", "9 + 1 = 10.", obj="O4"),
            explain("m8u01s4p05", "Use 4³ ÷ 4³ to explain why 4⁰ = 1.", [("index rule gives 4⁰", ["4⁰|4\\^0|3 ?− ?3|subtract"]), ("anything ÷ itself = 1", ["itself|= ?1|equals 1|one"])], 2, "4³ ÷ 4³ = 4⁰ by the index rule, but any number divided by itself is 1, so 4⁰ = 1.", "", obj="O4"),
            short("m8u01s4p06", "Simplify 6m³ × 2m⁴.", ["12m^7", "12m⁷"], "Multiply numbers, add indices.", "12m⁷.", obj="O4"),
            short("m8u01s4p07", "Simplify 20p⁸ ÷ 4p⁵.", ["5p^3", "5p³"], "", "5p³.", obj="O4"),
            num("m8u01s4p08", "After 12 hours the bacteria number is 2¹². After how many more hours is it 2¹⁸?", 6, "", "6.", obj="O4"),
        ],
        "adv": [
            short("m8u01s4a01", "* Advanced. Write 8 × 2⁵ as a single power of 2.", ["2^8", "2⁸"], "8 = 2³.", "2⁸.", diff="H", obj="O4"),
            num("m8u01s4a02", "* Advanced. 9⁴ = 3^☐. Find ☐.", 8, "9 = 3².", "3⁸.", diff="VH", obj="O4"),
            short("m8u01s4a03", "* Advanced. Simplify (x⁴ × x⁶) ÷ (x² × x³).", ["x^5", "x⁵"], "", "x¹⁰ ÷ x⁵ = x⁵.", diff="H", obj="O4"),
        ],
        "more": [
            short("m8u01s4m01", "Simplify 2⁴ × 2⁴.", ["2^8", "2⁸"], "", "2⁸.", obj="O4"),
            short("m8u01s4m02", "Simplify 8⁵ ÷ 8².", ["8^3", "8³"], "", "8³.", obj="O4"),
            num("m8u01s4m03", "Work out 99⁰.", 1, "", "1.", obj="O4"),
            short("m8u01s4m04", "Simplify n⁶ × n.", ["n^7", "n⁷"], "", "n⁷.", obj="O4"),
            num("m8u01s4m05", "10⁵ ÷ 10³ = ?", 100, "", "100.", obj="O4"),
            num("m8u01s4m06", "5³ × 5⁰ = ?", 125, "", "125.", obj="O4"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): prime factors of two numbers in a Venn diagram for HCF/LCM; jumps on a number line when one
# factor is negative; a square of the given area (or a cube of the given volume) for roots; repeated factors as bars for indices.
# The asked value is never written in the picture.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, hop_line, pf_venn, num_of
_SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
_N = r"\(?−?\d+\)?"


def SQ(area, side="?"):
    return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [side, "", "", ""], "right": [0, 1, 2, 3], "note": f"area {area}"}


def CUBE(vol, edge="?"):
    return {"kind": "solid", "solid": "cuboid", "labels": {"a": edge, "b": edge, "c": edge}, "note": f"volume {vol}"}


def POW(*groups):
    """groups of repeated factors as bars: [(base, count, label)] — the learner counts the factors"""
    return {"kind": "bars", "rows": [{"label": lab, "segs": [{"t": b, "w": 1} for _ in range(k)]} for b, k, lab in groups]}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.search(r"(HCF|LCM) of (\d+) and (\d+)\??", p)
    if m and int(m[2]) > 1 and int(m[3]) > 1 and len(p) < 40:
        return pf_venn(int(m[2]), int(m[3])), f"The Venn diagram shows the prime factors of {m[2]} and {m[3]}. " + p
    m = _re.match(rf"^(?:Work out )?({_N}) × ({_N})(?: = \?|\.)$", p)
    if m:
        a, b = num_of(m[1]), num_of(m[2])
        if (a < 0) != (b < 0):
            n, by = (a, b) if a > 0 else (b, a)
            if n <= 10 and abs(by) <= 12: return hop_line(0, by, f"{n} jumps of {by}".replace("-", "−"), n=n)
    m = _re.match(rf"^({_N}) ÷ ({_N}) = \?$", p)
    if m:
        a, b = num_of(m[1]), num_of(m[2])
        if 0 < b <= 10 and a < 0 and a % b == 0 and abs(a) <= 60: return hop_line(0, a // b, f"{a} in {b} equal jumps".replace("-", "−"), n=b)
    m = _re.match(r"^√(\d+) = \?$", p)
    if m: return SQ(f"{m[1]} cm²"), f"A square has an area of {m[1]} cm². √{m[1]} = ? (the length of its side in cm)"
    m = _re.match(r"^∛(\d+) = \?$", p)
    if m and m[1] != "1": return CUBE(f"{m[1]} cm³"), f"A cube has a volume of {m[1]} cm³. ∛{m[1]} = ? (the length of its edge in cm)"
    m = _re.search(r"[√∛](\d+) (?:lies |is )?between", p)
    if m:
        n, r = int(m[1]), 2 if "√" in p else 3; k = int(round(n ** (1 / r)))
        while k ** r > n: k -= 1
        while (k + 1) ** r <= n: k += 1
        lo, hi, sup = k ** r, (k + 1) ** r, "²" if r == 2 else "³"
        return {"kind": "numline", "min": lo, "max": hi, "bare": True, "ticks": [[lo, f"{lo} = {k}{sup}"], [hi, f"{hi} = {k + 1}{sup}"], [n, str(n)]], "marks": [n]}
    m = _re.search(r"A cube has volume (\d+) cm³", p)
    if m: return CUBE(f"{m[1]} cm³")
    m = _re.search(r"square field has area .*?= ([\d  ]+) m²", p)
    if m: return SQ(f"{m[1].strip()} m²")
    m = _re.match(r"^(?:Simplify |Work out )?(\d+)([⁰¹²³⁴⁵⁶⁷⁸⁹]+) ([×÷]) \1([⁰¹²³⁴⁵⁶⁷⁸⁹]+)[.]?(?: = \?)?$", p)
    if m:
        a, b = int(m[2].translate(_SUP)), int(m[4].translate(_SUP))
        if m[3] == "×" and a + b <= 12 and min(a, b) > 0: return POW((m[1], a, f"{m[1]}{m[2]}"), (m[1], b, f"{m[1]}{m[4]}"))
    m = _re.match(r"^(?:Simplify )?([a-z])([⁰¹²³⁴⁵⁶⁷⁸⁹]+) × \1([⁰¹²³⁴⁵⁶⁷⁸⁹]+)\.$", p)
    if m:
        a, b = int(m[2].translate(_SUP)), int(m[3].translate(_SUP))
        if a + b <= 12: return POW((m[1], a, f"{m[1]}{m[2]}"), (m[1], b, f"{m[1]}{m[3]}"))
    m = _re.match(r"^Work out (\d)([⁰¹²³⁴⁵⁶⁷⁸⁹])\.$", p)
    if m and 1 < int(m[2].translate(_SUP)) <= 8: return POW((m[1], int(m[2].translate(_SUP)), f"{m[1]}{m[2]}"))
    return None



def PAT(b, last):
    """multiplication pattern down to a negative times b: the learner continues it ('last' is the asked product, shown as ?)"""
    f = lambda k: f"({k})".replace("-", "−") if k < 0 else str(k)
    rows = [{"label": f"{k} × {f(b)}", "segs": [{"t": str(k * b).replace("-", "−"), "w": 3}]} for k in (2, 1, 0)]
    rows.append({"label": last, "segs": [{"t": "?", "w": 3, "c": 1}]})
    return {"kind": "bars", "rows": rows}


def ZERO(b):
    rows = [{"label": f"{b}{e}", "segs": [{"t": str(b ** k), "w": 3}]} for k, e in ((3, "³"), (2, "²"), (1, "¹"))]
    return {"kind": "bars", "rows": rows + [{"label": f"{b}⁰", "segs": [{"t": "?", "w": 3, "c": 1}]}]}


def _factors(t):
    out = []
    for b, e in _re.findall(r"(\d+)([⁰¹²³⁴⁵⁶⁷⁸⁹]*)", t): out += [b] * (int(e.translate(_SUP)) if e else 1)
    return out


def _pic2(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^(HCF|LCM) of ([\d⁰¹²³⁴⁵⁶⁷⁸⁹ ×]+) and ([\d⁰¹²³⁴⁵⁶⁷⁸⁹ ×]+)\?$", p)
    if m:
        A, B, both = _factors(m[2]), _factors(m[3]), []
        for x in list(A):
            if x in B: both.append(x); A.remove(x); B.remove(x)
        return {"kind": "venn", "sets": [m[2], m[3]], "a": A, "ab": both, "b": B}
    m = _re.match(r"^What number is ([\d⁰¹²³⁴⁵⁶⁷⁸⁹ ×]+)\?$", p)
    if m: return {"kind": "bars", "rows": [{"label": m[1], "segs": [{"t": x, "w": 1} for x in _factors(m[1])]}]}
    m = _re.match(r"^\(−(\d+)\) × \(−(\d+)\) = \?$", p) or _re.match(r"^\(−(\d+)\)(²) = \?$", p)
    if m:
        a = int(m[1]); b = a if m[2] == "²" else int(m[2])
        return PAT(-b, p.replace(" = ?", ""))
    m = _re.match(r"^\((−\d+)\) ÷ \((−\d+)\) = \?$", p)
    if m: return PAT(num_of(m[2]), f"☐ × ({m[2]}) = {m[1]}")
    m = _re.match(r"^\(−(\d+)\)³ = \?$", p)
    if m: return POW((f"−{m[1]}", 3, f"(−{m[1]})³"))
    if p == "−4² = ?": return {"kind": "bars", "rows": [{"label": "−4² = −(4²)", "segs": [{"t": "4", "w": 1}, {"t": "4", "w": 1}]}]}
    m = _re.match(r"^(?:Solve )?x² = (\d+)", p) or _re.search(r"positive solution of x² − 10 = (54)", p)
    if m: return SQ("x² = " + (m[1] if "−" not in p else "x² − 10 = 54"), "x")
    if p.startswith("Solve 2x² = 98"): return SQ("x²", "x") | {"note": "two of these squares make 98"}
    m = _re.match(r"^Estimate ([√∛])(\d+)", p)
    if m:
        n, r = int(m[2]), 2 if m[1] == "√" else 3; k = 1
        while (k + 1) ** r <= n: k += 1
        lo, hi, sup = k ** r, (k + 1) ** r, "²" if r == 2 else "³"
        return {"kind": "numline", "min": lo, "max": hi, "bare": True, "ticks": [[lo, f"{lo} = {k}{sup}"], [hi, f"{hi} = {k + 1}{sup}"], [n, str(n)]], "marks": [n]}
    if "surface area 150" in p: return CUBE("?") | {"note": "surface area 150 cm²"}
    m = _re.match(r"^(?:Simplify |Work out )?(\d+|[a-z])([⁰¹²³⁴⁵⁶⁷⁸⁹]+) ÷ \1([⁰¹²³⁴⁵⁶⁷⁸⁹]+)\.?(?: = \?)?$", p)
    if m:
        a, b = int(m[2].translate(_SUP)), int(m[3].translate(_SUP))
        if a <= 12: return POW((m[1], a, f"{m[1]}{m[2]}"), (m[1], b, f"÷ {m[1]}{m[3]}"))
    m = _re.match(r"^Work out (\d+)⁰\.$", p)
    if m: return ZERO(int(m[1]))
    m = _re.match(r"^2³ × 2² = 2\^☐", p)
    if m: return POW(("2", 3, "2³"), ("2", 2, "2²"))
    if p.startswith("2^☐ × 2⁴ = 2¹¹"): return POW(("2", 11, "2¹¹"), ("2", 4, "2⁴"))
    if p.startswith("Simplify 7³ × 7⁵ ÷ 7²"): return POW(("7", 3, "7³"), ("7", 5, "× 7⁵"), ("7", 2, "÷ 7²"))
    if p.startswith("Simplify x² × x × x⁴"): return POW(("x", 2, "x²"), ("x", 1, "× x"), ("x", 4, "× x⁴"))
    if p.startswith("Simplify n⁶ × n"): return POW(("n", 6, "n⁶"), ("n", 1, "× n"))
    if p.startswith("Simplify 6m³ × 2m⁴"): return {"kind": "bars", "rows": [{"label": "6m³", "segs": [{"t": "6", "w": 1.4, "c": 1}] + [{"t": "m", "w": 1}] * 3}, {"label": "2m⁴", "segs": [{"t": "2", "w": 1.4, "c": 1}] + [{"t": "m", "w": 1}] * 4}]}
    if p.startswith("Simplify 20p⁸ ÷ 4p⁵"): return {"kind": "bars", "rows": [{"label": "20p⁸", "segs": [{"t": "20", "w": 1.4, "c": 1}] + [{"t": "p", "w": 1}] * 8}, {"label": "÷ 4p⁵", "segs": [{"t": "4", "w": 1.4, "c": 1}] + [{"t": "p", "w": 1}] * 5}]}
    if p.startswith("9⁴ = 3^☐"): return {"kind": "bars", "rows": [{"label": "9⁴", "segs": [{"t": "9", "w": 2}] * 4}, {"label": "each 9", "segs": [{"t": "3", "w": 1}, {"t": "3", "w": 1}]}]}
    if p.startswith("Write 8 × 2⁵"): return {"kind": "bars", "rows": [{"label": "8", "segs": [{"t": "2", "w": 1}] * 3}, {"label": "2⁵", "segs": [{"t": "2", "w": 1}] * 5}]}
    if p.startswith("Use 4³ ÷ 4³"): return ZERO(4)
    if p.startswith("Use a pattern to explain why (−3) × (−2)"): return PAT(-2, "(−3) × (−2)")
    if p.startswith("(−3) × 4 − 5"): f = hop_line(0, -3, "4 jumps of −3", n=4); f["hops"].append({"from": -12, "by": -5, "label": "− 5"}); f.update({"min": -19, "max": 2}); return f
    return None

add_figs(NOTES, {
    "m8u01s1p03": {"kind": "numline", "min": 0, "max": 50, "step": 7, "hops": [{"from": 0, "by": 14, "label": "every 14 min", "n": 3}]},
    "m8u01s1p04": {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 6.4], [0, 6.4]], "s": ["450 cm", "360 cm", "", ""], "right": [0, 1, 2, 3]},
})
auto_figs(NOTES, _pic)
auto_figs(NOTES, _pic2)


def _tpic(q):
    """Unit Test wording: try the Practice rules on a normalised prompt, then a few test-only phrasings"""
    p = q["prompt"]
    for t in (p, _re.sub(r"^(?:Work out|Find|Calculate|Simplify) (.*?)\.?$", r"\1 = ?", p)):
        t = _re.sub(r"^−(\d+) ([×÷])", r"(−\1) \2", t)
        for rule in (_pic, _pic2):
            r = rule(dict(q, prompt=t))
            if r is not None: return r[0] if isinstance(r, tuple) else r
    m = _re.search(r"(?:HCF|LCM|highest common factor|lowest common multiple)(?: \((?:HCF|LCM)\))? of (\d+) and (\d+)", p) or _re.search(r"has (\d+) \w+ and (\d+) \w+\. She makes identical", p)
    if m: return pf_venn(int(m[1]), int(m[2]))
    m = _re.search(r"(\d+)([⁰¹²³⁴⁵⁶⁷⁸⁹]+) × \1([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", p)
    if m: return POW((m[1], int(m[2].translate(_SUP)), f"{m[1]}{m[2]}"), (m[1], int(m[3].translate(_SUP)), f"{m[1]}{m[3]}"))
    m = _re.search(r"(\d+)([⁰¹²³⁴⁵⁶⁷⁸⁹]+) ÷ \1([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", p)
    if m and int(m[2].translate(_SUP)) <= 12: return POW((m[1], int(m[2].translate(_SUP)), f"{m[1]}{m[2]}"), (m[1], int(m[3].translate(_SUP)), f"÷ {m[1]}{m[3]}"))
    m = _re.search(r"value of (\d+)⁰", p)
    if m: return ZERO(int(m[1]))
    m = _re.search(r"square (?:garden|field|tile|room) has an area of (\d+) (m²|cm²)", p)
    if m: return SQ(f"{m[1]} {m[2]}")
    m = _re.search(r"☐ × \((−\d+)\) = (\d+)", p)
    if m: return PAT(num_of(m[1]), f"☐ × ({m[1]})")
    m = _re.search(r"√(\d+) to 1 decimal place", p)
    if m: return _pic2(dict(q, prompt=f"Estimate √{m[1]}"))
    m = _re.search(r"(?:says )?\(?−(\d)\)?² and −\1²|says −(\d)² = ", p)
    if m: d = m[1] or m[2]; return {"kind": "bars", "rows": [{"label": f"(−{d})²", "segs": [{"t": f"−{d}", "w": 1}] * 2}, {"label": f"−{d}² = −({d}²)", "segs": [{"t": d, "w": 1}] * 2}]}
    m = _re.search(r"factor tree to write (\d+)", p) or _re.match(r"^(\d+) = 2ⁿ", p)
    if m:
        n = int(m[1]); k = next(d for d in range(2, n) if n % d == 0)
        return {"kind": "bars", "rows": [{"label": f"first step: {n}", "segs": [{"t": str(k), "w": 1, "c": 1}, {"t": str(n // k), "w": 2}]}]}
    m = _re.search(r"Solve x³ = (\d+)", p)
    if m: return CUBE(f"{m[1]} cm³", "x")
    m = _re.search(r"repeat every (\d+) and every (\d+) minutes", p)
    if m: return pf_venn(int(m[1]), int(m[2]))
    m = _re.search(r"\((−\d+)\) × \((−\d+)\) − ", p)
    if m: return PAT(num_of(m[2]), f"({m[1]}) × ({m[2]})")
    m = _re.search(r"Write (\d)([⁰¹²³⁴⁵⁶⁷⁸⁹]) as a power of (\d)", p)
    if m:
        b, k = int(m[1]), int(m[3]); e = 0
        while k ** e < b: e += 1
        if k ** e == b: return {"kind": "bars", "rows": [{"label": f"{m[1]}{m[2]}", "segs": [{"t": m[1], "w": 2}] * int(m[2].translate(_SUP))}, {"label": f"each {m[1]}", "segs": [{"t": str(k), "w": 1}] * e}]}
    return None


test_pic = _tpic
