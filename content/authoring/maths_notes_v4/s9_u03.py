# -*- coding: utf-8 -*-
"""Stage 9 · Unit 3 Decimals, percentages and rounding – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex
from maths_notes_v4.s9_common import fr

NOTES = {}

# =====================================================================================================
# 3.1 Multiplying and dividing by powers of 10
# =====================================================================================================
NOTES[(3, "3.1")] = L(
    H("Tiny chips",
      "A computer chip has transistors **5 × 10⁻⁹ m** wide. An engineer needs to know how many fit across a **0.003 m** strip.",
      "What does multiplying or dividing by 10⁻⁹ actually do to a number? Think about it before you read on."),
    R("Powers of 10",
      "10³ = 1000; 10⁰ = 1; 10⁻² = 0.01.",
      qq=num("m9u03s1t01", "What is 10⁻³ as a decimal?", 0.001, "", "0.001.")),
    I("Positive and negative powers",
      "**× 10ⁿ** (n positive): digits move n places to the left (the number gets bigger). **÷ 10ⁿ**: digits move n places right.",
      "**× 10⁻ⁿ** is the same as **÷ 10ⁿ**, and **÷ 10⁻ⁿ** is the same as **× 10ⁿ**.",
      table=[["Calculation", "Same as", "Answer"], ["4.7 × 10⁻²", "4.7 ÷ 100", "0.047"], ["0.36 ÷ 10⁻³", "0.36 × 1000", "360"], ["82 × 10⁻¹", "82 ÷ 10", "8.2"], ["5 ÷ 10²", "5 ÷ 100", "0.05"]]),
    I("Why it works",
      "10⁻² = 1/100, so multiplying by 10⁻² means multiplying by 1/100, which is dividing by 100.",
      "Dividing by 10⁻³ means dividing by 1/1000, which is the same as multiplying by 1000.",
      "Chip: 0.003 ÷ (5 × 10⁻⁹) = 0.0006 × 10⁹ = **600 000** transistors."),
    Y("Negative power",
      num("m9u03s1t02", "Work out 6.3 × 10⁻³.", 0.0063, "Divide by 1000.", "0.0063.")),
    M("How do I multiply or divide by a power of 10?",
      "Rewrite: × 10⁻ⁿ → ÷ 10ⁿ; ÷ 10⁻ⁿ → × 10ⁿ.",
      "Count the zeros (n).",
      "Move the digits n places (left to make bigger, right to make smaller).",
      "Check the size: should it be bigger or smaller?"),
    W("Divide by a negative power",
      "Work out 0.072 ÷ 10⁻².",
      [("÷ 10⁻² = × 100", ""), ("7.2", "")],
      "7.2"),
    W("Equal calculations",
      "Which is the odd one out: 30 × 10⁻², 0.3 × 10⁰, 3 ÷ 10¹, 0.03 ÷ 10⁻¹?",
      [("0.3, 0.3, 0.3, 0.3", "")],
      "none – all equal 0.3"),
    W("Missing power",
      "250 × 10ⁿ = 0.025. Find n.",
      [("250 → 0.025 is ÷ 10 000", ""), ("n = −4", "")],
      "−4"),
    W("Units",
      "1 nanometre = 10⁻⁹ m. How many metres is 450 nm?",
      [("450 × 10⁻⁹ = 0.000 000 45 m", "")],
      "4.5 × 10⁻⁷ m"),
    Y("Divide",
      num("m9u03s1t03", "Work out 0.9 ÷ 10⁻³.", 900, "× 1000.", "900.")),
    ER("Wrong direction",
       "Work out 5.4 × 10⁻¹.",
       ["× 10⁻¹ makes it bigger", "54"],
       0,
       "× 10⁻¹ means ÷ 10, so the answer is 0.54.",
       [("÷ 10 → 0.54", "")],
       "Find the first wrong line.", id="m9u03s1t04"),
    X("× 10⁻ⁿ makes it bigger",
      "Multiplying by a negative power of 10 makes a positive number smaller."),
    T("Real life",
      "Scientists switch between nanometres, micrometres and metres using powers of 10."),
    K("What to remember",
      "× 10⁻ⁿ = ÷ 10ⁿ.",
      "÷ 10⁻ⁿ = × 10ⁿ.",
      "Move digits n places.",
      "Check the size of the answer."),
    stops=[
        (0, mcq("m9u03s1k01", "Before you go on: × 10⁻⁹ makes a number …", [("smaller", True, ""), ("bigger", False, "")], "", "")),
        (4, num("m9u03s1k02", "4.7 × 10⁻²?", 0.047, "", "")),
        (9, num("m9u03s1k03", "0.36 ÷ 10⁻³?", 360, "", "")),
        (14, num("m9u03s1k04", "Quick check: 82 × 10⁻¹?", 8.2, "", "")),
    ],
    practice={
        "req": [
            num("m9u03s1r01", "3.5 × 10²?", 350, "", "", obj="O1"),
            num("m9u03s1r02", "3.5 × 10⁻²?", 0.035, "", "", obj="O1"),
            num("m9u03s1r03", "48 ÷ 10³?", 0.048, "", "", obj="O1"),
            num("m9u03s1r04", "0.48 ÷ 10⁻²?", 48, "", "", obj="O1"),
            num("m9u03s1r05", "7 × 10⁻⁴?", 0.0007, "", "", obj="O1"),
            num("m9u03s1r06", "0.002 ÷ 10⁻⁴?", 20, "", "", obj="O1"),
            num("m9u03s1r07", "615 × 10⁻³?", 0.615, "", "", obj="O1"),
            num("m9u03s1r08", "9.1 ÷ 10⁰?", 9.1, "", "", obj="O1"),
        ],
        "prac": [
            num("m9u03s1p01", "0.8 × 10ⁿ = 800. n?", 3, "", "", obj="O1"),
            num("m9u03s1p02", "64 ÷ 10ⁿ = 6400. n?", -2, "", "", obj="O1"),
            num("m9u03s1p03", "How many 2 × 10⁻³ m beads fit along 0.5 m?", 250, "", "", obj="O1"),
            explain("m9u03s1p04", "Explain why dividing by 10⁻² gives the same answer as multiplying by 100.", [("10⁻² = 1/100", ["1/100|0\\.01|hundredth"]), ("dividing by a fraction multiplies", ["reciprocal|flip|multiply|same as"])], 2, "10⁻² = 1/100, and dividing by 1/100 is the same as multiplying by 100.", "", obj="O1"),
            mcq("m9u03s1p05", "Which is largest?", [("0.4 ÷ 10⁻²", True, "40."), ("400 × 10⁻²", False, "4."), ("4 × 10⁰", False, "4.")], "", "", obj="O1"),
            num("m9u03s1p06", "A cell is 7.5 micrometres (1 µm = 10⁻⁶ m). In mm?", 0.0075, "7.5 × 10⁻³ mm.", "", obj="O1"),
            num("m9u03s1p07", "(2.4 × 10⁻²) × 10⁵?", 2400, "", "", obj="O1"),
            num("m9u03s1p08", "0.05 ÷ 10ⁿ = 50. n?", -3, "", "", obj="O1"),
        ],
        "adv": [
            num("m9u03s1a01", "* Advanced. (6 × 10⁻³) ÷ (3 × 10⁻⁵)?", 200, "2 × 10².", "", diff="H", obj="O1"),
            num("m9u03s1a02", "* Advanced. 1 tonne = 10³ kg, 1 g = 10⁻³ kg. How many grams in 2.5 tonnes?", 2500000, "", "", diff="H", obj="O1"),
            explain("m9u03s1a03", "* Advanced. Is 'multiplying always makes a number bigger' true? Use powers of 10.", [("no", ["\\bno\\b|not|false"]), ("× 10⁻ⁿ smaller", ["10\\^?[-−⁻]|smaller|0\\.|less"])], 2, "No – e.g. 5 × 10⁻¹ = 0.5, which is smaller than 5.", "", diff="H", obj="O1"),
        ],
        "more": [
            num("m9u03s1m01", "2 × 10³?", 2000, "", "", obj="O1"),
            num("m9u03s1m02", "2 × 10⁻³?", 0.002, "", "", obj="O1"),
            num("m9u03s1m03", "50 ÷ 10²?", 0.5, "", "", obj="O1"),
            num("m9u03s1m04", "0.5 ÷ 10⁻²?", 50, "", "", obj="O1"),
            num("m9u03s1m05", "13 × 10⁻¹?", 1.3, "", "", obj="O1"),
            num("m9u03s1m06", "0.07 × 10³?", 70, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 3.2 Multiplying and dividing decimals
# =====================================================================================================
NOTES[(3, "3.2")] = L(
    H("Fuel stop",
      "A driver fills **0.4 of a 52-litre tank** with petrol. Later, a **$38.48** fuel bill is shared between friends who each pay **$4.81**.",
      "Without a calculator, how could you work out 0.4 × 52, or how many friends shared the bill? Think about it before you read on."),
    R("Place value",
      "0.4 = 4 ÷ 10; 0.15 = 15 ÷ 100.",
      qq=num("m9u03s2t01", "Work out 6 × 0.7.", 4.2, "6 × 7 = 42, ÷ 10.", "4.2.")),
    I("Multiplying decimals",
      "Multiply the whole numbers, then adjust for the decimal places: the answer has as many decimal places as the two numbers together.",
      table=[["Calculation", "Whole numbers", "Adjust", "Answer"], ["0.4 × 52", "4 × 52 = 208", "÷ 10", "20.8"], ["0.3 × 0.15", "3 × 15 = 45", "÷ 1000", "0.045"], ["1.2 × 2.5", "12 × 25 = 300", "÷ 100", "3"]],
      then=["**Estimate first**: 0.4 × 52 ≈ 0.4 × 50 = 20 ✓."]),
    I("Dividing by a decimal",
      "Make the divisor a whole number by multiplying **both** numbers by the same power of 10 – the answer doesn't change.",
      "−16 ÷ 0.4 = −160 ÷ 4 = **−40**. 7.56 ÷ 0.09 = 756 ÷ 9 = **84**.",
      "Dividing by a number between 0 and 1 makes a positive number **bigger**."),
    Y("Multiply",
      num("m9u03s2t02", "Work out 0.06 × 0.7.", 0.042, "6 × 7 = 42; 3 d.p.", "0.042.")),
    M("How do I multiply and divide decimals?",
      "Estimate the answer.",
      "×: multiply as whole numbers, then put back the total number of decimal places.",
      "÷: multiply both numbers by 10, 100… until the divisor is whole, then divide.",
      "Compare with your estimate."),
    W("Two decimals",
      "Work out 2.4 × 0.35.",
      [("24 × 35 = 840", ""), ("3 d.p. → 0.840", ""), ("estimate 2 × 0.4 = 0.8 ✓", "")],
      "0.84"),
    W("Divide",
      "Work out 1.44 ÷ 0.012.",
      [("× 1000: 1440 ÷ 12", ""), ("= 120", "")],
      "120"),
    W("Negative",
      "Work out −0.5 × −3.2.",
      [("5 × 32 = 160, 2 d.p. → 1.60", ""), ("negative × negative = positive", "")],
      "1.6"),
    W("Equivalent calculations",
      "Which equals 36 ÷ 0.9: 360 ÷ 9 or 3.6 ÷ 9?",
      [("× 10 both: 360 ÷ 9 = 40", "")],
      "360 ÷ 9 = 40"),
    Y("Divide",
      num("m9u03s2t03", "Work out 4.2 ÷ 0.06.", 70, "420 ÷ 6.", "70.")),
    ER("Decimal places",
       "Work out 0.2 × 0.3.",
       ["2 × 3 = 6", "so 0.6"],
       1,
       "There are 2 decimal places in total: 0.06.",
       [("2 d.p. → 0.06", "")],
       "Find the first wrong line.", id="m9u03s2t04"),
    X("Too few decimal places",
      "Count the decimal places in BOTH numbers."),
    T("Real life",
      "Shoppers multiply unit prices by decimal amounts – 0.75 kg of cheese at $12.40 per kg."),
    K("What to remember",
      "Estimate first.",
      "×: total decimal places.",
      "÷: scale both to make the divisor whole.",
      "Dividing by a number between 0 and 1 makes a positive number bigger."),
    stops=[
        (0, num("m9u03s2k01", "Before you go on: a car has a 52-litre fuel tank. The driver fills 0.4 of the tank. How many litres is that?", 20.8, "Work out 4 × 52 first.", "4 × 52 = 208, so 0.4 × 52 = 20.8 litres.", errs=[(208, "That is 4 × 52. Now divide by 10.")])),
        (4, num("m9u03s2k02", "0.3 × 0.15?", 0.045, "", "")),
        (9, num("m9u03s2k03", "−16 ÷ 0.4?", -40, "", "")),
        (14, num("m9u03s2k04", "Quick check: 3 ÷ 0.5?", 6, "", "")),
    ],
    practice={
        "req": [
            num("m9u03s2r01", "0.8 × 9?", 7.2, "", "", obj="O2"),
            num("m9u03s2r02", "0.4 × 0.3?", 0.12, "", "", obj="O2"),
            num("m9u03s2r03", "1.5 × 0.06?", 0.09, "", "", obj="O2"),
            num("m9u03s2r04", "12 ÷ 0.3?", 40, "", "", obj="O2"),
            num("m9u03s2r05", "0.84 ÷ 0.7?", 1.2, "", "", obj="O2"),
            num("m9u03s2r06", "−2.5 × 0.4?", -1, "", "", obj="O2"),
            num("m9u03s2r07", "6.4 ÷ 0.08?", 80, "", "", obj="O2"),
            num("m9u03s2r08", "3.2 × 1.1?", 3.52, "", "", obj="O2"),
        ],
        "prac": [
            num("m9u03s2p01", "0.75 kg cheese at $12.40 per kg. Cost ($)?", 9.3, "", "", obj="O2"),
            num("m9u03s2p02", "How many 0.25 L cups from 4.5 L?", 18, "", "", obj="O2"),
            num("m9u03s2p03", "−0.36 ÷ −0.009?", 40, "", "", obj="O2"),
            explain("m9u03s2p04", "Explain why 5 ÷ 0.2 is bigger than 5.", [("0.2 fits many times / less than 1", ["fits|times|less than 1|smaller than 1|25|how many"])], 1, "You are finding how many 0.2s fit into 5; because 0.2 is less than 1, there are more than 5 of them (25).", "", obj="O2"),
            num("m9u03s2p05", "Area of a rectangle 2.6 m by 0.45 m?", 1.17, "", "", obj="O2"),
            mcq("m9u03s2p06", "Best estimate of 19.6 × 0.48?", [("10", True, "20 × 0.5."), ("100", False, "")], "", "", obj="O2"),
            num("m9u03s2p07", "1.8 × 0.25 × 4?", 1.8, "0.25 × 4 = 1.", "", obj="O2"),
            num("m9u03s2p08", "A 2.16 m pole is cut into 0.12 m pieces. How many?", 18, "", "", obj="O2"),
        ],
        "adv": [
            num("m9u03s2a01", "* Advanced. Given 37 × 46 = 1702, find 0.37 × 4.6.", 1.702, "", "", diff="H", obj="O2"),
            num("m9u03s2a02", "* Advanced. Given 1702 ÷ 46 = 37, find 17.02 ÷ 0.046.", 370, "", "", diff="H", obj="O2"),
            num("m9u03s2a03", "* Advanced. x × 0.04 = 0.0036. x?", 0.09, "", "", diff="VH", obj="O2"),
        ],
        "more": [
            num("m9u03s2m01", "0.5 × 6?", 3, "", "", obj="O2"),
            num("m9u03s2m02", "0.2 × 0.2?", 0.04, "", "", obj="O2"),
            num("m9u03s2m03", "8 ÷ 0.4?", 20, "", "", obj="O2"),
            num("m9u03s2m04", "1.2 × 3?", 3.6, "", "", obj="O2"),
            num("m9u03s2m05", "0.9 ÷ 0.3?", 3, "", "", obj="O2"),
            num("m9u03s2m06", "−4 × 0.25?", -1, "", "", obj="O2"),
        ],
    },
)
# =====================================================================================================
# 3.3 Understanding compound percentages
# =====================================================================================================
NOTES[(3, "3.3")] = L(
    H("Savings account",
      "Ravi puts **$2000** in a savings account that pays **4% interest each year**, added to the account. Interest is then paid on the interest too.",
      "How much after 3 years? Is it just 3 × 4% = 12% more? Try it before you read on."),
    R("Multipliers",
      "Increase by 20% → × 1.2; decrease by 20% → × 0.8.",
      qq=num("m9u03s3t01", "Multiplier for a 7% increase?", 1.07, "", "1.07.")),
    I("Compound percentages",
      "A **compound percentage** change applies a percentage again and again, each time to the **new** amount.",
      "Use the multiplier once for each year: 2000 × 1.04 × 1.04 × 1.04 = 2000 × 1.04³.",
      table=[["Year", "Start ($)", "End = start × 1.04 ($)"], ["1", "2000.00", "2080.00"], ["2", "2080.00", "2163.20"], ["3", "2163.20", "2249.73"]],
      then=["After 3 years: **$2249.73** – more than $2240 (12% simple interest)."]),
    I("Depreciation and mixed changes",
      "Values that fall each year (a car loses 15% a year) use a multiplier less than 1: value = start × 0.85ⁿ.",
      "Different changes multiply together: +10% then −10% gives × 1.1 × 0.9 = × 0.99 – a 1% **decrease** overall, not 0%."),
    Y("Compound",
      num("m9u03s3t02", "$500 grows by 10% a year for 2 years. Total ($)?", 605, "500 × 1.1².", "605.")),
    M("How do I calculate a compound percentage change?",
      "Find the multiplier: 1 + r/100 for an increase, 1 − r/100 for a decrease.",
      "Raise it to the power of the number of periods.",
      "Multiply by the starting amount.",
      "Round only at the end (money: 2 d.p.)."),
    W("Depreciation",
      "A car worth $18 000 loses 15% a year. Value after 2 years?",
      [("18 000 × 0.85² = 18 000 × 0.7225", ""), ("= 13 005", "")],
      "$13 005"),
    W("Population",
      "A town of 25 000 grows 2% a year. After 5 years?",
      [("25 000 × 1.02⁵", ""), ("≈ 27 602", "")],
      "about 27 600"),
    W("Two different changes",
      "A price rises 20%, then falls 25%. Overall change?",
      [("1.2 × 0.75 = 0.9", ""), ("0.9 → 10% decrease", "")],
      "10% decrease"),
    W("How many years?",
      "$1000 at 5% a year. After how many whole years does it first exceed $1200?",
      [("1.05³ ≈ 1.158, 1.05⁴ ≈ 1.216", "")],
      "4 years"),
    Y("Overall",
      mcq("m9u03s3t03", "+50% then −50%. Overall?", [("25% decrease", True, "1.5 × 0.5 = 0.75."), ("no change", False, "")], "", "")),
    ER("Adding percentages",
       "A price rises 10% one year and 10% the next.",
       ["total increase = 20%", "multiplier 1.2"],
       0,
       "The second 10% is of the NEW price: 1.1 × 1.1 = 1.21 → 21% increase.",
       [("1.1² = 1.21", ""), ("21% increase", "")],
       "Find the first wrong line.", id="m9u03s3t04"),
    X("Adding the percentages",
      "Compound changes multiply."),
    T("Real life",
      "Banks, loans, inflation and population growth all work with compound percentages."),
    K("What to remember",
      "Multiplier = 1 ± r/100.",
      "n periods → multiplier ⁿ.",
      "Successive changes multiply.",
      "Round at the end."),
    stops=[
        (0, mcq("m9u03s3k01", "Ravi puts $2000 in a savings account. It pays 4% interest each year, and the interest is added to the account. After 3 years, has the money grown by exactly 12%?", [("No – slightly more than 12%", True, ""), ("Yes, exactly", False, "3 × 4% = 12% would be right if the 4% were of $2000 every year. But the amount grows.")], "In the second year, is the 4% taken of $2000 or of more?", "Each year the 4% is taken of a bigger amount. 2000 × 1.04³ = 2249.73, but 12% more would be only 2240.")),
        (4, num("m9u03s3k02", "Multiplier for 4% each year for 3 years (3 d.p.)?", 1.125, "Each year is × 1.04. Write 3 years as a power, then round to 3 decimal places.", "", tol=0.0005)),
        (9, num("m9u03s3k03", "Multiplier for a 15% decrease?", 0.85, "", "")),
        (14, num("m9u03s3k04", "Quick check: +10% then −10% multiplier?", 0.99, "", "")),
    ],
    practice={
        "req": [
            num("m9u03s3r01", "$400 at 5% for 2 years. Total ($)?", 441, "", "", obj="O3"),
            num("m9u03s3r02", "$1000 at 3% for 2 years. Total ($)?", 1060.9, "", "", obj="O3"),
            num("m9u03s3r03", "$800 loses 10% a year for 2 years. Value ($)?", 648, "", "", obj="O3"),
            num("m9u03s3r04", "Multiplier for an 8% decrease?", 0.92, "", "", obj="O3"),
            num("m9u03s3r05", "1.1³ (3 d.p.)?", 1.331, "", "", obj="O3"),
            mcq("m9u03s3r06", "Which grows money more over 2 years: 10% compound or 20% simple?", [("10% compound (21%)", True, ""), ("20% simple", False, "")], "", "", obj="O3"),
            num("m9u03s3r07", "$2000 at 2% for 3 years (nearest cent)?", 2122.42, "", "", tol=0.005, obj="O3"),
            num("m9u03s3r08", "A 30% rise then a 30% rise. Overall multiplier?", 1.69, "", "", obj="O3"),
        ],
        "prac": [
            num("m9u03s3p01", "A phone worth $900 loses 20% a year. After 3 years ($)?", 460.8, "", "", obj="O3"),
            num("m9u03s3p02", "+25% then −20%. Overall percentage change?", 0, "1.25 × 0.8 = 1.", "", obj="O3"),
            num("m9u03s3p03", "Bacteria double every hour (+100%). Starting at 50, after 5 hours?", 1600, "", "", obj="O3"),
            explain("m9u03s3p04", "Explain why a 10% rise followed by a 10% fall does not return to the original price.", [("second % of a different amount", ["new|bigger|different amount|of the new|larger"]), ("0.99 / 1% less", ["0\\.99|1%|less"])], 2, "The 10% fall is taken from the larger new price, so it removes more than was added: 1.1 × 0.9 = 0.99, a 1% drop.", "", obj="O3"),
            num("m9u03s3p05", "$5000 at 6% a year. Interest earned after 2 years ($)?", 618, "5000 × 1.06² − 5000.", "", obj="O3"),
            num("m9u03s3p06", "Smallest whole number of years for $100 at 10% to exceed $150?", 5, "1.1⁵ ≈ 1.61.", "", obj="O3"),
            num("m9u03s3p07", "A forest of 40 000 trees shrinks by 5% a year. After 2 years?", 36100, "", "", obj="O3"),
            mcq("m9u03s3p08", "Value × 0.9⁴ means …", [("10% decrease each year for 4 years", True, ""), ("90% decrease", False, "")], "", "", obj="O3"),
        ],
        "adv": [
            num("m9u03s3a01", "* Advanced. After a 20% increase a price is $66. Original ($)?", 55, "", "", diff="H", obj="O3"),
            num("m9u03s3a02", "* Advanced. After 2 years of 10% growth an amount is $726. Original ($)?", 600, "726 ÷ 1.21.", "", diff="VH", obj="O3"),
            num("m9u03s3a03", "* Advanced. A price falls by r% and then by r% again, overall × 0.81. r?", 10, "", "", diff="VH", obj="O3"),
        ],
        "more": [
            num("m9u03s3m01", "Multiplier +3%?", 1.03, "", "", obj="O3"),
            num("m9u03s3m02", "Multiplier −40%?", 0.6, "", "", obj="O3"),
            num("m9u03s3m03", "$100 at 10% for 2 years?", 121, "", "", obj="O3"),
            num("m9u03s3m04", "$200 −50% then −50%?", 50, "", "", obj="O3"),
            num("m9u03s3m05", "1.2²?", 1.44, "", "", obj="O3"),
            num("m9u03s3m06", "$1000 at 1% for 2 years?", 1020.1, "", "", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 3.4 Understanding upper and lower bounds
# =====================================================================================================
NOTES[(3, "3.4")] = L(
    H("Crowd size",
      "A news report says **'65 000 fans'** watched a match, rounded to the nearest thousand.",
      "What is the smallest and largest the real crowd could have been? Think about it before you read on."),
    R("Rounding",
      "4.36 to 1 d.p. is 4.4; 2450 to the nearest 100 is 2500.",
      qq=num("m9u03s4t01", "Round 7.849 to 2 d.p.", 7.85, "", "7.85.")),
    I("Upper and lower bounds",
      "A rounded value stands for a range. The **lower bound** is the smallest value that rounds to it; the **upper bound** is the boundary above, which rounds **up** to the next value.",
      "Go **half a unit** down and up: 65 000 to the nearest 1000 → 64 500 ≤ n < 65 500.",
      table=[["Rounded value", "Accuracy", "Lower bound", "Upper bound"], ["65 000", "nearest 1000", "64 500", "65 500"], ["4.7 m", "1 d.p.", "4.65 m", "4.75 m"], ["320 g", "nearest 10 g", "315 g", "325 g"]]),
    I("Writing the interval",
      "Write the range as an inequality: **4.65 ≤ L < 4.75**. The lower bound is included (≤); the upper bound is not (<) because 4.75 rounds up to 4.8.",
      "For counting (discrete) data like the crowd, the largest possible value is 65 499."),
    Y("Bounds",
      num("m9u03s4t02", "A length is 8.3 cm to 1 d.p. Lower bound (cm)?", 8.25, "Half of 0.1 = 0.05.", "8.25.")),
    M("How do I find upper and lower bounds?",
      "Identify the accuracy (the unit it was rounded to).",
      "Halve that unit.",
      "Lower bound = value − half; upper bound = value + half.",
      "Write lower ≤ x < upper."),
    W("Nearest 5",
      "A time is 40 s to the nearest 5 s.",
      [("half of 5 = 2.5", ""), ("37.5 ≤ t < 42.5", "")],
      "37.5 ≤ t < 42.5"),
    W("2 d.p.",
      "A mass is 0.48 kg to 2 d.p.",
      [("half of 0.01 = 0.005", ""), ("0.475 ≤ m < 0.485", "")],
      "0.475 ≤ m < 0.485"),
    W("Significant figures",
      "A population is 3 200 000 to 2 s.f.",
      [("unit = 100 000", ""), ("3 150 000 ≤ P < 3 250 000", "")],
      "3 150 000 ≤ P < 3 250 000"),
    W("Is it possible?",
      "A rope is 12 m to the nearest metre. Could it be 12.6 m?",
      [("bounds 11.5 ≤ L < 12.5", ""), ("12.6 is too long", "")],
      "no"),
    Y("Upper",
      num("m9u03s4t03", "A volume is 250 mL to the nearest 10 mL. Upper bound (mL)?", 255, "", "255.")),
    ER("Wrong half-unit",
       "A mass is 6.2 kg to 1 d.p.",
       ["1 d.p. means to the nearest 0.1 kg", "half of 0.1 is 0.5", "5.7 ≤ m < 6.7"],
       1,
       "Half of 0.1 is 0.05, not 0.5: 6.15 ≤ m < 6.25.",
       [("half of 0.1 is 0.05", ""), ("6.15 ≤ m < 6.25", "")],
       "Find the first wrong line.", id="m9u03s4t04"),
    X("Using a whole unit or the wrong half",
      "Half of the rounding unit, both ways."),
    T("Real life",
      "Engineers give tolerances (10 mm ± 0.05 mm) so parts fit; headline numbers are usually rounded."),
    K("What to remember",
      "Bounds are half a unit either side.",
      "lower ≤ x < upper.",
      "Upper bound itself rounds up.",
      "Check the accuracy carefully (d.p., s.f., nearest n)."),
    stops=[
        (0, num("m9u03s4k01", "A news report says that 65 000 fans watched a match. The number is rounded to the nearest thousand. What is the smallest number of people there can have been?", 64500, "Which number is halfway between 64 000 and 65 000?", "64 500 is the smallest number that rounds up to 65 000.", errs=[(64000, "64 000 stays 64 000 to the nearest thousand."), (64999, "Smaller numbers round up to 65 000, too.")])),
        (4, num("m9u03s4k02", "4.7 m to 1 d.p. Upper bound?", 4.75, "", "")),
        (9, mcq("m9u03s4k03", "Bounds of 320 g to the nearest 10 g?", [("315 ≤ m < 325", True, ""), ("310 ≤ m < 330", False, "")], "", "")),
        (14, num("m9u03s4k04", "Quick check: 90 to the nearest 10. Lower bound?", 85, "", "")),
    ],
    practice={
        "req": [
            num("m9u03s4r01", "70 to the nearest 10. Lower bound?", 65, "", "", obj="O4"),
            num("m9u03s4r02", "70 to the nearest 10. Upper bound?", 75, "", "", obj="O4"),
            num("m9u03s4r03", "5.6 to 1 d.p. Lower bound?", 5.55, "", "", obj="O4"),
            num("m9u03s4r04", "2.34 to 2 d.p. Upper bound?", 2.345, "", "", obj="O4"),
            num("m9u03s4r05", "400 to the nearest 100. Lower bound?", 350, "", "", obj="O4"),
            num("m9u03s4r06", "18 to the nearest whole. Upper bound?", 18.5, "", "", obj="O4"),
            mcq("m9u03s4r07", "Could 9.46 round to 9.4 (1 d.p.)?", [("No – it rounds to 9.5", True, ""), ("Yes", False, "")], "", "", obj="O4"),
            num("m9u03s4r08", "60 to the nearest 20. Lower bound?", 50, "", "", obj="O4"),
        ],
        "prac": [
            num("m9u03s4p01", "0.072 to 2 s.f. Lower bound?", 0.0715, "", "", obj="O4"),
            num("m9u03s4p02", "48 000 to 2 s.f. Upper bound?", 48500, "", "", obj="O4"),
            mcq("m9u03s4p03", "Bounds of 3.0 m to 1 d.p.?", [("2.95 ≤ L < 3.05", True, ""), ("2.5 ≤ L < 3.5", False, "")], "", "", obj="O4"),
            explain("m9u03s4p04", "Why is the upper bound written with < and not ≤?", [("upper bound rounds up", ["round.*up|rounds to|next"])], 1, "The upper bound itself would round up to the next value, so it is not included.", "", obj="O4"),
            num("m9u03s4p05", "A square's side is 6 cm to the nearest cm. Least possible perimeter (cm)?", 22, "4 × 5.5.", "", obj="O4"),
            num("m9u03s4p06", "A box is 20 kg to the nearest kg. Upper bound for 5 boxes (kg)?", 102.5, "", "", obj="O4"),
            num("m9u03s4p07", "Attendance 2300 to the nearest 100 (whole people). Largest possible?", 2349, "", "", obj="O4"),
            num("m9u03s4p08", "A time 12.0 s to 1 d.p. Lower bound?", 11.95, "", "", obj="O4"),
        ],
        "adv": [
            num("m9u03s4a01", "* Advanced. A rectangle is 8 cm by 5 cm, both to the nearest cm. Lower bound of the area (cm²)?", 33.75, "7.5 × 4.5.", "", diff="H", obj="O4"),
            num("m9u03s4a02", "* Advanced. 30 km to the nearest km in 0.5 h to the nearest 0.1 h. Greatest possible speed (km/h)?", 67.8, "30.5 ÷ 0.45.", "≈ 67.8.", tol=0.05, diff="VH", obj="O4"),
            explain("m9u03s4a03", "* Advanced. To find the smallest possible value of a − b, which bounds do you use?", [("lower of a", ["lower.*a|smallest a|least a"]), ("upper of b", ["upper.*b|largest b|biggest b|greatest b"])], 2, "Use the lower bound of a and the upper bound of b.", "", diff="VH", obj="O4"),
        ],
        "more": [
            num("m9u03s4m01", "50 to the nearest 10. Upper bound?", 55, "", "", obj="O4"),
            num("m9u03s4m02", "3.2 to 1 d.p. Lower bound?", 3.15, "", "", obj="O4"),
            num("m9u03s4m03", "200 to the nearest 100. Lower bound?", 150, "", "", obj="O4"),
            num("m9u03s4m04", "7 to the nearest whole. Lower bound?", 6.5, "", "", obj="O4"),
            num("m9u03s4m05", "1.25 to 2 d.p. Upper bound?", 1.255, "", "", obj="O4"),
            num("m9u03s4m06", "1000 to the nearest 1000. Lower bound?", 500, "", "", obj="O4"),
        ],
    },
)

# ---- question pictures (Dec 2026): place-value charts for powers of ten (the answer row left empty), repeated groups and
# hundredth grids for decimal products, year-by-year bars for compound change, and number lines around a rounded value
# for bounds (the halfway points are ticked but not labelled) ----
import re as _re
from decimal import Decimal as _D
from maths_notes_v4.kit4 import auto_figs, add_figs, pv_fig, round_line
_SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿ", "0123456789-n")
_I = r"([⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹ⁿ]+)"
_f = lambda v: format(_D(v).normalize(), "f")


def PV10(x, op, e):
    """x × or ÷ 10^e in a place-value chart (only when every digit fits the chart)"""
    k = e if op == "×" else -e
    res = _D(x) * _D(10) ** k
    if not (res < 100000 and _D(x) < 100000 and -res.normalize().as_tuple().exponent <= 6 and -_D(x).normalize().as_tuple().exponent <= 6): return None
    sup = str(e).translate(str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻"))
    return pv_fig(_f(x), _f(res), f"{op} 10{sup}: digits move {abs(k)} place{'s' if abs(k) != 1 else ''} to the {'left' if k > 0 else 'right'}" if k else f"{op} 10⁰: digits stay", "left" if k >= 0 else "right")


def BOUND(v, step):
    """a number line from v − step to v + step; the halfway ticks are there to find, not labelled"""
    V, S = _D(v), _D(step); h = S / 2
    k = _D(10) ** max(0, -min(V.as_tuple().exponent, h.normalize().as_tuple().exponent)); sc = lambda x: int(x * k)
    return {"kind": "numline", "min": sc(V - S), "max": sc(V + S), "bare": True, "ticks": [[sc(V - S), _f(V - S)], [sc(V - h), ""], [sc(V), _f(V)], [sc(V + h), ""], [sc(V + S), _f(V + S)]], "marks": [sc(V)]}


def YEARS(start, pct, n, sign="+"):
    rows = [{"label": "start", "segs": [{"t": start, "w": 5}]}] + [{"label": f"after year {i}", "segs": [{"t": f"{sign}{pct}% of the year before", "w": 5, "c": 1}, {"t": "?", "w": 1.5}]} for i in range(1, n + 1)]
    return {"kind": "bars", "rows": rows}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^(−?[\d.]+) ([×÷]) 10" + _I + r"(?:\?| = [\d.]+\. n\?)$", p)
    if m:
        if "ⁿ" in m[3]:
            r = _re.search(r"= (\d+(?:\.\d+)?)", p)[1]
            return pv_fig(m[1], r, f"{m[2]} 10ⁿ: how many places do the digits move?", "left" if _D(r) > _D(m[1]) else "right")
        return PV10(m[1], m[2], int(m[3].translate(_SUP)))
    m = _re.match(r"^\(([\d.]+) × 10" + _I + r"\) × 10" + _I + r"\?$", p)
    if m: return PV10(m[1], "×", int(m[2].translate(_SUP)) + int(m[3].translate(_SUP)))
    m = _re.match(r"^(0\.\d) × (0\.\d)\?$", p)
    if m: return {"kind": "fracgrid", "c": 10, "r": 10, "a": int(m[1][2]), "b": int(m[2][2])}
    m = _re.match(r"^(−?[\d.]+) × (\d)\?$", p) or _re.match(r"^(\d) × (−?[\d.]+)\?$", p)
    if m:
        a, b = (m[1], m[2]) if "." in m[1] else (m[2], m[1])
        if int(b) <= 10: return {"kind": "bars", "rows": [{"label": f"{b} lots of {a}", "segs": [{"t": a, "w": 1}] * int(b)}]}
    m = _re.match(r"^(−?[\d.]+) × (−?[\d.]+)\?$", p)
    if m: return {"kind": "areamodel", "side": [m[1]], "top": [m[2]], "cells": [["?"]]}
    m = _re.match(r"^(?:How many )?([\d.]+) ÷ ([\d.]+)\?$", p) 
    if m: return {"kind": "bars", "rows": [{"label": m[1], "segs": [{"t": m[2], "w": 1, "c": 1}, {"t": m[2], "w": 1, "c": 1}, {"t": "…", "w": 1}, {"t": "how many?", "w": 3, "fill": "#fff"}]}]}
    m = _re.search(r"Area of a rectangle ([\d.]+) m by ([\d.]+) m", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": [f"{m[1]} m", f"{m[2]} m", "", ""], "right": [0, 1, 2, 3]}
    m = _re.match(r"^\$([\d ]+) (?:at|loses) (\d+)% (?:a year )?for (\d) years", p) or _re.match(r"^\$(\d+) at (\d+)% for (\d) years", p)
    if m: return YEARS(f"${m[1]}", m[2], int(m[3]), "−" if "loses" in p else "+")
    m = _re.search(r"worth \$(\d+) loses (\d+)% a year\. After (\d) years", p) or _re.search(r"of ([\d ]+) trees shrinks by (\d+)% a year\. After (\d) years", p)
    if m: return YEARS(m[1], m[2], int(m[3]), "−")
    m = _re.search(r"\$(\d+) at (\d+)% a year\. Interest earned after (\d) years", p)
    if m: return YEARS(f"${m[1]}", m[2], int(m[3]))
    m = _re.match(r"^Multiplier ([+−])(\d+)%\?$", p) or _re.match(r"^Multiplier for an? (\d+)% (increase|decrease)\?$", p)
    if m:
        up = m[1] == "+" or m[2] == "increase"; pct = int(m[2] if m[1] in "+−" else m[1])
        return {"kind": "bars", "rows": [{"label": "original", "segs": [{"t": "100%", "w": 5}]}, {"label": "new", "segs": ([{"t": "100%", "w": 5}, {"t": f"+{pct}%", "w": 5 * pct / 100 + .6, "c": 1}] if up else [{"t": f"{100 - pct}%", "w": 5 * (100 - pct) / 100}, {"t": f"−{pct}%", "w": 5 * pct / 100, "c": 3}])}]}
    m = _re.match(r"^(\d[\d ]*(?:\.\d+)?) (?:m |kg |s )?to (?:the nearest (\d+|whole)|(\d) d\.p\.)(?: \(whole people\))?\.?", p)
    if m:
        v = m[1].replace(" ", ""); step = "1" if m[2] == "whole" else m[2] or f"0.{'0' * (int(m[3]) - 1)}1"
        return BOUND(v, step)
    m = _re.match(r"^([\d. ]+) to (\d) s\.f\.", p)
    if m:
        v = _D(m[1].replace(" ", "")); e = v.adjusted() - int(m[2]) + 1
        return BOUND(m[1].replace(" ", ""), _f(_D(10) ** e))
    m = _re.search(r"(?:time|is|Attendance) ([\d.]+)(?: s| cm| kg)? to (?:the nearest (\d+|whole|cm|kg)|(\d) d\.p\.)", p)
    if m:
        step = {"whole": "1", "cm": "1", "kg": "1"}.get(m[2], m[2]) or f"0.{'0' * (int(m[3]) - 1)}1"
        return BOUND(m[1], step)
    return None


add_figs(NOTES, {
"m9u03s2p01": {"kind": "areamodel", "side": ["0.75"], "top": ["12.40"], "cells": [["?"]]},
    "m9u03s4a01": {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 5], [0, 5]], "s": ["8 cm", "5 cm", "", ""], "right": [0, 1, 2, 3], "note": "each to the nearest cm"},
    "m9u03s4p05": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["6 cm", "", "", ""], "right": [0, 1, 2, 3], "note": "to the nearest cm"},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    """Unit Test wording, turned into the practice wording the rules above read"""
    p = q["prompt"]
    m = _re.search(r"recorded as ([\d.]+) (?:cm|kg|m) to the nearest ([\d.]+) (?:cm|kg|m)", p) or _re.search(r"is (\d+) m to the nearest (whole) number", p)
    if m: return BOUND(m[1], "1" if m[2] == "whole" else m[2])
    m = _re.search(r"rectangle is recorded as (\d+) cm by (\d+) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 4], [0, 4]], "s": [f"{m[1]} cm", f"{m[2]} cm", "", ""], "right": [0, 1, 2, 3], "note": "each to the nearest cm"}
    m = _re.search(r"worth \$([\d ]+) loses (\d+)% of its value each year\. Find its value after (\d) years", p)
    if m: return YEARS(f"${m[1]}", m[2], int(m[3]), "−")
    m = _re.search(r"A value of (\d+) increases by (\d+)%, then decreases by (\d+)%", p)
    if m: return {"kind": "bars", "rows": [{"label": "start", "segs": [{"t": m[1], "w": 5}]}, {"label": "step 1", "segs": [{"t": f"+{m[2]}%", "w": 5, "c": 1}, {"t": "?", "w": 1.5}]}, {"label": "step 2", "segs": [{"t": f"−{m[3]}% of step 1", "w": 5, "c": 3}, {"t": "?", "w": 1.5}]}]}
    m = _re.search(r"Round ([\d.]+) to the nearest ([\d.]+)\.", p)
    if m: return round_line(m[1], m[2])
    m = _re.search(r"A ([\d.]+) m plank .*? pieces of ([\d.]+) m", p)
    if m: return _pic(dict(q, prompt=f"How many {m[1]} ÷ {m[2]}?"))
    p = _re.sub(r"^(?:Calculate|Work out) (.+)\.$", r"\1?", p)
    p = _re.sub(r"^(.+ = [\d.]+)\. Find n\.$", r"\1. n?", p)
    p = _re.sub(r"^Write the multiplier for an? (\d+)% (increase|decrease)\.$", r"Multiplier for an \1% \2?", p)
    return _pic(dict(q, prompt=p))


test_pic = _tpic
