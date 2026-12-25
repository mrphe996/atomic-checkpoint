# -*- coding: utf-8 -*-
"""Stage 8 · Unit 12 Ratio and proportion – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}


def rt(id, prompt, ans, hint, reason, **kw):
    a = ans.replace(" ", "")
    return short(id, prompt, [ans, a, a.replace(":", " : ")], hint, reason, **kw)


# =====================================================================================================
# 12.1 Simplifying ratios
# =====================================================================================================
NOTES[(12, "12.1")] = L(
    H("Pastry",
      "A pastry recipe uses **0.5 kg flour** and **250 g butter**. A bakery wants to compare it with another recipe that uses flour and butter in the ratio **3 : 2**.",
      "Which recipe is more buttery? Try it before you read on."),
    R("Simplest form",
      "Divide all parts by the HCF: 12 : 18 = 2 : 3.",
      qq=rt("m8u12s1t01", "Simplify 45 : 60.", "3:4", "HCF 15.", "3 : 4.")),
    I("Different units",
      "Change to the **same units** first: 0.5 kg : 250 g = 500 g : 250 g = **2 : 1**.",
      "To compare with 3 : 2, write both as 'flour per 1 butter' (the form **n : 1**): 2 : 1 and 1.5 : 1. The second recipe has less flour per butter, so it is **more buttery**.",
      table=[["Ratio", "Form 1 : n", "Form n : 1"], ["2 : 5", "1 : 2.5", "0.4 : 1"], ["3 : 2", "1 : 0.67", "1.5 : 1"]]),
    I("Decimals, fractions and three parts",
      "Clear decimals by multiplying: 1.2 : 0.8 = 12 : 8 = 3 : 2. Clear fractions by multiplying by a common denominator: ½ : ⅓ = 3 : 2.",
      "Three-part ratios simplify the same way: 24 : 36 : 60 = 2 : 3 : 5."),
    Y("Units",
      rt("m8u12s1t02", "Simplify 1.5 m : 60 cm.", "5:2", "150 cm : 60 cm.", "5 : 2.")),
    M("How do I simplify and compare ratios?",
      "Convert to the same units; clear decimals or fractions.",
      "Divide all parts by the HCF.",
      "To compare, write each in the form 1 : n or n : 1.",
      "Keep the order of the parts."),
    W("Fractions",
      "Simplify ¾ : ⅔.",
      [("× 12: 9 : 8", "common denominator 12")],
      "9 : 8"),
    W("Form 1 : n",
      "A map's scale is 4 cm : 1 km. Write it as 1 : n.",
      [("1 km = 100 000 cm", ""), ("4 : 100 000", ""), ("÷ 4 → 1 : 25 000", "")],
      "1 : 25 000"),
    W("Comparing",
      "Class A: 12 boys, 18 girls. Class B: 10 boys, 14 girls. Which has more girls per boy?",
      [("A: 18 ÷ 12 = 1.5", ""), ("B: 14 ÷ 10 = 1.4", "")],
      "Class A"),
    W("Three parts with units",
      "Simplify 2 h : 45 min : 1.5 h.",
      [("120 : 45 : 90 (minutes)", ""), ("÷ 15 → 8 : 3 : 6", "")],
      "8 : 3 : 6"),
    Y("n : 1",
      num("m8u12s1t03", "Write 7 : 2 in the form n : 1. n = ?", 3.5, "", "3.5.")),
    ER("Units ignored",
       "Simplify 300 g : 2 kg.",
       ["÷ 2 → 150 : 1"],
       0,
       "Change to the same units first: 300 g : 2000 g = 3 : 20.",
       [("300 g : 2000 g", ""), ("= 3 : 20", "")],
       "Find the first wrong line.", id="m8u12s1t04"),
    X("Mixed units",
      "A ratio needs both parts in the same unit (then the units disappear)."),
    T("Real life",
      "Screens (16 : 9), maps (1 : 25 000) and recipes use ratios; n : 1 makes comparisons easy."),
    K("What to remember",
      "Same units, no decimals or fractions, then divide by the HCF.",
      "1 : n or n : 1 forms help compare.",
      "Three-part ratios work the same way.",
      "Keep the order."),
    stops=[
        (0, mcq("m8u12s1k01", "Before you go on: which recipe is more buttery?", [("3 : 2 (less flour per butter)", True, ""), ("0.5 kg : 250 g", False, "That is 2 : 1.")], "", "")),
        (4, rt("m8u12s1k02", "Simplify 400 m : 1.2 km.", "1:3", "Change 1.2 km into metres first.", "400 : 1200, and divide both by 400: 1 : 3.")),
        (9, rt("m8u12s1k03", "Simplify 0.6 : 1.5.", "2:5", "Multiply both by 10 to get whole numbers.", "6 : 15, and divide both by 3: 2 : 5.")),
        (14, num("m8u12s1k04", "Quick check: 5 : 8 as 1 : n. n = ?", 1.6, "", "Divide both by 5: 8 ÷ 5 = 1.6.")),
    ],
    practice={
        "req": [
            rt("m8u12s1r01", "Simplify 28 : 42.", "2:3", "", "2 : 3.", obj="O1"),
            rt("m8u12s1r02", "Simplify 750 mL : 2 L.", "3:8", "", "3 : 8.", obj="O1"),
            rt("m8u12s1r03", "Simplify 2.4 : 3.6.", "2:3", "", "2 : 3.", obj="O1"),
            rt("m8u12s1r04", "Simplify 15 : 25 : 40.", "3:5:8", "", "3 : 5 : 8.", obj="O1"),
            num("m8u12s1r05", "3 : 12 as 1 : n. n?", 4, "", "4.", obj="O1"),
            num("m8u12s1r06", "9 : 4 as n : 1. n?", 2.25, "", "2.25.", obj="O1"),
            rt("m8u12s1r07", "Simplify ½ : ¼.", "2:1", "", "2 : 1.", obj="O1"),
            rt("m8u12s1r08", "Simplify 40 min : 2 h.", "1:3", "", "1 : 3.", obj="O1"),
        ],
        "prac": [
            rt("m8u12s1p01", "Simplify 2.5 kg : 750 g : 1 kg.", "10:3:4", "", "10 : 3 : 4.", obj="O1"),
            rt("m8u12s1p02", "Simplify ⅖ : ⅗.", "2:3", "", "2 : 3.", obj="O1"),
            mcq("m8u12s1p03", "More blue paint: mix A blue : white 3 : 5, mix B 4 : 7?", [("A", True, "0.6 vs 0.57 blue per white."), ("B", False, "")], "", "", obj="O1"),
            num("m8u12s1p04", "A plan at 1 : 200. A wall is 3.5 cm on the plan. Real length (m)?", 7, "", "7.", obj="O1"),
            explain("m8u12s1p05", "Why must the units be the same before simplifying 50 cm : 2 m?", [("2 m = 200 cm / otherwise wrong", ["200|same unit|1 : 4|wrong|different"])], 1, "50 : 2 would suggest 25 : 1, but really it is 50 cm : 200 cm = 1 : 4.", "", obj="O1"),
            rt("m8u12s1p06", "Simplify 1 1/2 : 2 1/4.", "2:3", "3/2 : 9/4 → × 4 → 6 : 9.", "2 : 3.", obj="O1"),
            num("m8u12s1p07", "Screen 16 : 9. Width 48 cm. Height (cm)?", 27, "", "27.", obj="O1"),
            mcq("m8u12s1p08", "Which is NOT equal to 4 : 6?", [("8 : 10", True, ""), ("10 : 15", False, ""), ("2 : 3", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            rt("m8u12s1a01", "* Advanced. a : b = 3 : 4, b : c = 6 : 7. Find a : b : c.", "9:12:14", "Make b = 12.", "9 : 12 : 14.", diff="VH", obj="O1"),
            num("m8u12s1a02", "* Advanced. x : 12 = 5 : 8. Find x.", 7.5, "", "7.5.", diff="H", obj="O1"),
            explain("m8u12s1a03", "* Advanced. Is 2 : 3 the same as 3 : 2? Give a real example.", [("no", ["\\bno\\b|not"]), ("example order matters", ["order|boys|girls|flour|first"])], 2, "No – order matters: 2 boys : 3 girls is different from 3 boys : 2 girls.", "", diff="H", obj="O1"),
        ],
        "more": [
            rt("m8u12s1m01", "Simplify 18 : 24.", "3:4", "", "3 : 4.", obj="O1"),
            rt("m8u12s1m02", "Simplify 500 g : 1 kg.", "1:2", "", "1 : 2.", obj="O1"),
            rt("m8u12s1m03", "Simplify 0.4 : 1.", "2:5", "", "2 : 5.", obj="O1"),
            rt("m8u12s1m04", "Simplify 6 : 9 : 15.", "2:3:5", "", "2 : 3 : 5.", obj="O1"),
            num("m8u12s1m05", "4 : 10 as 1 : n. n?", 2.5, "", "2.5.", obj="O1"),
            rt("m8u12s1m06", "Simplify 30 cm : 1.2 m.", "1:4", "", "1 : 4.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 12.2 Sharing in a ratio
# =====================================================================================================
NOTES[(12, "12.2")] = L(
    H("Sharing the profit",
      "Three friends buy a painting together: Ana pays **$200**, Ben **$300**, Cara **$100**. Later they sell it for **$840**.",
      "How should they share the money fairly? Try it before you read on."),
    R("Sharing in a ratio",
      "Share 60 in 2 : 3: 5 parts, 1 part = 12 → 24 and 36.",
      qq=num("m8u12s2t01", "Share 90 in 4 : 5. Larger share?", 50, "", "50.")),
    I("Shares from contributions",
      "Ana : Ben : Cara paid 200 : 300 : 100 = **2 : 3 : 1** (6 parts).",
      table=[["Step", "Working"], ["one part", "840 ÷ 6 = 140"], ["Ana", "2 × 140 = $280"], ["Ben", "3 × 140 = $420"], ["Cara", "1 × 140 = $140"], ["check", "280 + 420 + 140 = 840 ✓"]]),
    I("Other information",
      "If you know **one share**: Ben got $420 = 3 parts → 1 part = $140.",
      "If you know the **difference**: Ben got $280 more than Cara = 2 parts → 1 part = $140.",
      "Ratios can also be used with **profit**: profit = 840 − 600 = $240, shared 2 : 3 : 1 → $80, $120, $40."),
    Y("Three-way share",
      num("m8u12s2t02", "Share $360 in 1 : 2 : 5. Largest share?", 225, "8 parts.", "225.")),
    M("How do I solve a ratio-sharing problem?",
      "Simplify the ratio if possible.",
      "Decide what you know: the total, one share, or a difference.",
      "Find the value of one part.",
      "Multiply to get each share; check the total."),
    W("From a difference",
      "Red : blue sweets = 5 : 3. There are 12 more red than blue. Total?",
      [("difference = 2 parts = 12", ""), ("1 part = 6", ""), ("total = 8 parts = 48", "")],
      "48"),
    W("Decimal answers",
      "Share $100 in 3 : 4.",
      [("7 parts → 100 ÷ 7 = 14.285…", ""), ("3 parts: $42.86; 4 parts: $57.14", "round to cents"), ("check: 100.00", "")],
      "$42.86 and $57.14"),
    W("Changing ratio",
      "A class has boys : girls = 3 : 4 with 28 students. 2 more boys join. New ratio?",
      [("boys 12, girls 16", ""), ("boys 14 : girls 16", ""), ("7 : 8", "")],
      "7 : 8"),
    W("Angles",
      "A triangle's angles are in the ratio 2 : 3 : 4. Find them.",
      [("9 parts = 180°", ""), ("1 part = 20°", ""), ("40°, 60°, 80°", "")],
      "40°, 60°, 80°"),
    Y("Difference",
      num("m8u12s2t03", "A : B = 7 : 4; A gets $45 more than B. Total ($)?", 165, "3 parts = 45.", "11 × 15 = 165.")),
    ER("Wrong number of parts",
       "Share $720 in 2 : 3 : 4.",
       ["720 ÷ 3 = 240 (three people)", "shares 480, 720, 960"],
       0,
       "Divide by the total number of PARTS (9), not people: 1 part = 80 → 160, 240, 320.",
       [("720 ÷ 9 = 80", ""), ("shares 160, 240, 320", "")],
       "Find the first wrong line.", id="m8u12s2t04"),
    X("Dividing by the number of people",
      "Divide by the sum of the ratio parts."),
    T("Bar models",
      "Draw one box per part; label what you know."),
    K("What to remember",
      "Total ÷ number of parts = one part.",
      "From one share or a difference, find one part first.",
      "Shares must add to the total.",
      "Profits and angles can be shared in ratios too."),
    stops=[
        (0, num("m8u12s2k01", "Before you go on: Ana's fair share of $840 (ratio 2 : 3 : 1)?", 280, "", "280.")),
        (4, num("m8u12s2k02", "Share 56 in 3 : 4 : 7. Smallest?", 12, "", "12.")),
        (9, num("m8u12s2k03", "Cats : dogs = 2 : 5; 15 dogs. Cats?", 6, "", "6.")),
        (14, num("m8u12s2k04", "Quick check: angles 1 : 1 : 2 in a triangle. Largest?", 90, "", "90.")),
    ],
    practice={
        "req": [
            num("m8u12s2r01", "Share 72 in 5 : 3. Larger?", 45, "", "45.", obj="O2"),
            num("m8u12s2r02", "Share $500 in 1 : 4. Smaller ($)?", 100, "", "100.", obj="O2"),
            num("m8u12s2r03", "Share 120 in 2 : 3 : 5. Middle?", 36, "", "36.", obj="O2"),
            num("m8u12s2r04", "A : B = 3 : 8. A = 24. B?", 64, "", "64.", obj="O2"),
            num("m8u12s2r05", "A : B = 9 : 4. A is 35 more than B. A?", 63, "", "63.", obj="O2"),
            num("m8u12s2r06", "Angles 3 : 4 : 5. Largest?", 75, "", "75.", obj="O2"),
            num("m8u12s2r07", "Share 1 kg in 7 : 3. Larger (g)?", 700, "", "700.", obj="O2"),
            num("m8u12s2r08", "Paid $40 and $60; won $250. Share of the $40 payer ($)?", 100, "", "100.", obj="O2"),
        ],
        "prac": [
            num("m8u12s2p01", "Share $1000 in 3 : 7 : 10. Largest ($)?", 500, "", "500.", obj="O2"),
            num("m8u12s2p02", "Concrete cement : sand : gravel = 1 : 2 : 4. 350 kg of gravel used. Total mix (kg)?", 612.5, "", "612.5.", obj="O2"),
            num("m8u12s2p03", "Ratio 4 : 5 : 6; biggest share is $20 more than the smallest. Total ($)?", 150, "", "150.", obj="O2"),
            explain("m8u12s2p04", "Three people invested $2000, $3000 and $5000. Explain how to share a $1500 profit fairly.", [("ratio 2 : 3 : 5", ["2 ?: ?3 ?: ?5"]), ("300, 450, 750", ["300|450|750"])], 2, "Ratio 2 : 3 : 5 (10 parts); 1 part = $150; shares $300, $450, $750.", "", obj="O2"),
            num("m8u12s2p05", "Boys : girls = 5 : 6. 3 boys leave; now 4 : 6. How many girls?", 18, "5p − 3 = 4p.", "18.", obj="O2"),
            num("m8u12s2p06", "Share $50 in 2 : 7. Smaller share to the nearest cent?", 11.11, "", "11.11.", tol=0.005, obj="O2"),
            num("m8u12s2p07", "A rectangle's sides are in the ratio 3 : 5 and its perimeter is 48 cm. Area?", 135, "9 × 15.", "135.", obj="O2"),
            mcq("m8u12s2p08", "$90 shared 2 : 3 : 4. Is it right that the shares are 20, 30, 40?", [("Yes", True, ""), ("No", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m8u12s2a01", "* Advanced. A : B = 2 : 3 and B : C = 4 : 5. Share $430 in A : B : C. C gets ($)?", 150, "8 : 12 : 15.", "150.", diff="VH", obj="O2"),
            num("m8u12s2a02", "* Advanced. In a bag red : green = 3 : 5. 6 red are added; now 3 : 4. How many green?", 40, "", "40.", diff="VH", obj="O2"),
            num("m8u12s2a03", "* Advanced. Money is shared 4 : 5. If it were shared 1 : 2 instead, the first person would get $10 less. Total ($)?", 90, "4/9 − 1/3 = 1/9.", "90.", diff="VH", obj="O2"),
        ],
        "more": [
            num("m8u12s2m01", "Share 40 in 1 : 3. Larger?", 30, "", "30.", obj="O2"),
            num("m8u12s2m02", "Share 81 in 4 : 5. Smaller?", 36, "", "36.", obj="O2"),
            num("m8u12s2m03", "Share 60 in 1 : 2 : 3. Largest?", 30, "", "30.", obj="O2"),
            num("m8u12s2m04", "2 : 7; first = 10. Second?", 35, "", "35.", obj="O2"),
            num("m8u12s2m05", "Angles 1 : 2 : 3. Smallest?", 30, "", "30.", obj="O2"),
            num("m8u12s2m06", "5 : 2; difference 18. Total?", 42, "", "42.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 12.3 Ratio and direct proportion
# =====================================================================================================
NOTES[(12, "12.3")] = L(
    H("Paint shades",
      "To make a shade of green, Ali mixes **2 litres of blue with 3 litres of yellow**. Bea mixes **3 litres of blue with 5 litres of yellow**.",
      "Will the shades be the same? Which is bluer? Try it before you read on."),
    R("Unitary method",
      "4 pens cost $6 → 1 pen $1.50 → 7 pens $10.50.",
      qq=num("m8u12s3t01", "5 kg cost $8. Cost of 12 kg ($)?", 19.2, "", "19.20.")),
    I("Ratio and proportion",
      "Two quantities are in **direct proportion** if their ratio stays the same: blue : yellow must be equal for the same shade.",
      "Ali 2 : 3 = 0.67 : 1; Bea 3 : 5 = 0.6 : 1. Different ratios → **different shades**; Ali's is bluer.",
      "To make Ali's shade with 12 litres of yellow: 2 : 3 = x : 12 → multiply by 4 → **8 litres of blue**."),
    I("Comparing and best buys",
      "Compare by making one quantity the same, or by finding a unit rate:",
      table=[["Pack", "Price", "Per 100 g"], ["400 g", "$3.60", "$0.90"], ["650 g", "$5.53", "$0.85"]],
      then=["The 650 g pack is better value."]),
    Y("Same shade",
      num("m8u12s3t02", "Blue : yellow = 2 : 3. How much blue with 15 litres of yellow?", 10, "× 5.", "10.")),
    M("How do I use ratio for proportion problems?",
      "Write the known ratio with the units in the same order.",
      "Find the multiplier from the known quantity (or use the unitary method).",
      "Multiply the other part by the same number.",
      "To compare ratios, write them in the form 1 : n or find unit prices."),
    W("Recipe",
      "Flour : sugar = 5 : 2. How much flour with 350 g sugar?",
      [("2 parts = 350 → 1 part = 175", ""), ("5 parts = 875 g", "")],
      "875 g"),
    W("Is it proportional?",
      "x: 2, 5, 8; y: 7, 17.5, 28. Are x and y in direct proportion?",
      [("y ÷ x: 3.5, 3.5, 3.5", "constant"), ("yes, y = 3.5x", "")],
      "Yes"),
    W("Best buy",
      "Juice: 1.5 L for $2.85 or 2 L for $3.70. Which is better value?",
      [("1.5 L: $1.90 per litre", ""), ("2 L: $1.85 per litre", "")],
      "2 L"),
    W("Exchange rate",
      "$1 = 0.8 pounds. How many dollars is 120 pounds?",
      [("1 : 0.8 = x : 120", ""), ("x = 120 ÷ 0.8 = 150", "")],
      "$150"),
    Y("Proportional?",
      mcq("m8u12s3t03", "Which table shows direct proportion?", [("x 2, 4, 6; y 5, 10, 15", True, ""), ("x 2, 4, 6; y 5, 9, 13", False, "")], "", "")),
    ER("Adding instead of scaling",
       "Ali's mix 2 blue : 3 yellow. He uses 6 yellow. How much blue?",
       ["yellow went up by 3", "so blue = 2 + 3 = 5"],
       0,
       "Ratios scale by multiplying: yellow × 2, so blue × 2 = 4.",
       [("yellow × 2", ""), ("blue = 2 × 2 = 4", "")],
       "Find the first wrong line.", id="m8u12s3t04"),
    X("Adding to keep a ratio",
      "Multiply both parts by the same number."),
    T("Real life",
      "Mixing paint, concrete or medicine relies on keeping ratios the same."),
    K("What to remember",
      "Direct proportion: the ratio stays the same.",
      "Scale both parts by the same multiplier.",
      "Compare using 1 : n or unit rates.",
      "Best buy = lowest price per unit."),
    stops=[
        (0, mcq("m8u12s3k01", "Ali mixes 2 litres of blue paint with 3 litres of yellow. Bea mixes 3 litres of blue with 5 litres of yellow. Will the two shades of green be the same?", [("No – 2 : 3 ≠ 3 : 5", True, ""), ("Yes", False, "Bea has 1 litre more blue but 2 litres more yellow. Compare 2/3 with 3/5.")], "How much blue is there for 1 litre of yellow in each mix?", "Ali has 2 ÷ 3, about 0.67 litres of blue for 1 litre of yellow, and Bea has 3 ÷ 5 = 0.6. The ratios are different, so the shades are different.")),
        (4, num("m8u12s3k02", "Sand : cement = 4 : 1. Cement for 26 kg sand?", 6.5, "", "26 ÷ 4 = 6.5 kg.")),
        (9, mcq("m8u12s3k03", "Better: 300 g $2.40 or 500 g $3.90?", [("500 g ($0.78 per 100 g)", True, ""), ("300 g", False, "$0.80.")], "", "")),
        (14, num("m8u12s3k04", "Quick check: y ∝ x; y = 12 when x = 3. y when x = 10?", 40, "", "12 ÷ 3 = 4, so y = 4x, and 4 × 10 = 40.")),
    ],
    practice={
        "req": [
            num("m8u12s3r01", "3 : 5 = 12 : ?", 20, "", "20.", obj="O3"),
            num("m8u12s3r02", "Water : squash = 7 : 1. Water for 150 mL squash (mL)?", 1050, "", "1050.", obj="O3"),
            num("m8u12s3r03", "8 m cost $14. Cost of 20 m ($)?", 35, "", "35.", obj="O3"),
            mcq("m8u12s3r04", "Better: 6 for $4.20 or 10 for $6.80?", [("10 for $6.80", True, "$0.68 each."), ("6 for $4.20", False, "$0.70 each.")], "", "", obj="O3"),
            mcq("m8u12s3r05", "Same ratio as 4 : 6?", [("6 : 9", True, ""), ("5 : 7", False, "")], "", "", obj="O3"),
            num("m8u12s3r06", "$1 = 3.7 riyals. $25 = ? riyals", 92.5, "", "92.5.", obj="O3"),
            num("m8u12s3r07", "A car uses 7 L per 100 km. Fuel for 350 km?", 24.5, "", "24.5.", obj="O3"),
            num("m8u12s3r08", "y ∝ x. y = 18 when x = 4. y when x = 6?", 27, "", "27.", obj="O3"),
        ],
        "prac": [
            mcq("m8u12s3p01", "Recipe A sugar : flour 2 : 7, B 3 : 10. Sweeter?", [("B", True, "0.3 vs 0.29."), ("A", False, "")], "", "", obj="O3"),
            num("m8u12s3p02", "A map: 3 cm represents 7.5 km. Real distance for 11 cm (km)?", 27.5, "", "27.5.", obj="O3"),
            mcq("m8u12s3p03", "Best value?", [("1.2 kg for $5.40", True, "$4.50/kg."), ("750 g for $3.45", False, "$4.60/kg."), ("2 kg for $9.20", False, "$4.60/kg.")], "", "", obj="O3"),
            explain("m8u12s3p04", "How can you tell from a table that two quantities are in direct proportion?", [("ratio y ÷ x constant", ["constant|same|ratio|divide"])], 1, "Divide each y by its x: if you always get the same number, they are in direct proportion.", "", obj="O3"),
            num("m8u12s3p05", "12 workers build a wall in 5 days. Wages $3600 for that. Wage for 20 days of the same team ($)?", 14400, "", "14 400.", obj="O3"),
            num("m8u12s3p06", "Brass copper : zinc = 13 : 7. 91 kg of copper. Mass of brass (kg)?", 140, "", "140.", obj="O3"),
            num("m8u12s3p07", "Euros : dollars = 0.92 : 1. €230 = $?", 250, "", "250.", obj="O3"),
            mcq("m8u12s3p08", "x 3, 6, 9; y 4, 8, 13. Direct proportion?", [("No – 13 should be 12", True, ""), ("Yes", False, "")], "", "", obj="O3"),
        ],
        "adv": [
            num("m8u12s3a01", "* Advanced. Mix A blue : white 2 : 3 (5 L). How much blue must be added to make 1 : 1?", 1, "Need 3 blue.", "1 L.", diff="H", obj="O3"),
            num("m8u12s3a02", "* Advanced. 3 parts A to 2 parts B costs $6.40 per litre; A $8/L. Price of B ($/L)?", 4, "3(8) + 2B = 32.", "4.", diff="VH", obj="O3"),
            explain("m8u12s3a03", "* Advanced. Is the number of workers and the time to finish a job in direct proportion? Explain.", [("no", ["\\bno\\b|not|inverse"]), ("more workers → less time", ["less time|fewer days|inverse|decreases"])], 2, "No – more workers means less time (inverse proportion), not more.", "", diff="H", obj="O3"),
        ],
        "more": [
            num("m8u12s3m01", "2 : 7 = 6 : ?", 21, "", "21.", obj="O3"),
            num("m8u12s3m02", "3 kg for $4.50. 5 kg?", 7.5, "", "7.50.", obj="O3"),
            mcq("m8u12s3m03", "Same as 1 : 4?", [("3 : 12", True, ""), ("3 : 7", False, "")], "", "", obj="O3"),
            num("m8u12s3m04", "Oil : vinegar 3 : 1. Oil for 40 mL vinegar?", 120, "", "120.", obj="O3"),
            num("m8u12s3m05", "$1 = 1.35 AUD. $40 = ? AUD", 54, "", "54.", obj="O3"),
            mcq("m8u12s3m06", "Better: 250 mL $1 or 1 L $3.60?", [("1 L", True, ""), ("250 mL", False, "")], "", "", obj="O3"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): bar models — one box per ratio part, the whole amount under the bar — for sharing; two rows of
# boxes when one part is known; bars to scale for simplifying; double number lines for direct proportion and conversions.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
_f = lambda t: float(t.replace(",", "").replace("$", ""))


def SHARE(parts, total, names=None):
    segs = []
    for i, k in enumerate(parts): segs += [{"t": "", "w": 1, "c": i % 3}] * k
    return {"kind": "bars", "rows": [{"label": " : ".join(names) if names else " : ".join(str(k) for k in parts), "segs": segs, "total": total}]}


def TWO(a, b, ta, tb, la="A", lb="B"):
    row = lambda lab, k, c, t: dict({"label": lab, "segs": [{"t": "", "w": 1, "c": c}] * k}, **({"total": t} if t else {}))
    return {"kind": "bars", "rows": [row(la, a, 0, ta), row(lb, b, 1, tb)]}


def PROP(a, ua, b, ub, c, uc_top=True):
    """a (top unit) ↔ b (bottom unit); the asked value at c on the top (uc_top) or bottom line"""
    mx = max(a, c) * 1.1
    fmt = lambda v, u: f"${v:g}" if u == "$" else f"{v:g} {u}"
    if uc_top: return {"kind": "dnl", "max": mx, "top": [[0, "0"], [a, fmt(a, ua)], [c, fmt(c, ua)]], "bot": [[0, "0"], [a, fmt(b, ub)], [c, "?"]], "names": [ua, ub]}
    return None


_U = {"mL": 1, "L": 1000, "g": 1, "kg": 1000, "min": 1, "h": 60, "cm": 1, "m": 100}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^Simplify ([\d.]+) ?(mL|L|g|kg|min|h|cm|m)? : ([\d.]+) ?(mL|L|g|kg|min|h|cm|m)?(?: : ([\d.]+) ?(kg|g)?)?\.$", p)
    if m:
        vals = [(m[1], m[2]), (m[3], m[4])] + ([(m[5], m[6])] if m[5] else [])
        rows = [{"label": f"{v}{(' ' + u) if u else ''}", "segs": [{"t": "", "w": float(v) * _U.get(u or "", 1), "c": i}]} for i, (v, u) in enumerate(vals)]
        return {"kind": "bars", "rows": rows}
    m = _re.match(r"^Share \$?([\d.]+ ?k?g?) in ([\d :]+)\.", p)
    if m:
        parts = [int(x) for x in m[2].split(" : ")]
        if sum(parts) <= 24: return SHARE(parts, m[1].replace("1 kg", "1000 g") if "kg" in m[1] else ("$" + m[1] if "$" in p else m[1]))
    m = _re.match(r"^A : B = (\d+) : (\d+)\. A = (\d+)\. B\?$|^(\d+) : (\d+); first = (\d+)\. Second\?$", p)
    if m: a, b, ta = [int(x) for x in m.groups() if x]; return TWO(a, b, str(ta), "?")
    m = _re.match(r"^A : B = (\d+) : (\d+)\. A is (\d+) more than B\. A\?$|^(\d+) : (\d+); difference (\d+)\. Total\?$", p)
    if m: a, b, d = [int(x) for x in m.groups() if x]; return TWO(a, b, "?" if "A?" in p else "", "", "A" if "A :" in p else "first", "B" if "A :" in p else "second") | {"note": f"difference {d}"}
    m = _re.match(r"^Angles ([\d :]+)\. (?:Largest|Smallest)\?$", p)
    if m: return SHARE([int(x) for x in m[1].split(" : ")], "180°")
    m = _re.match(r"^(\d+) : (\d+) as (1 : n|n : 1)\. n\?$", p)
    if m: return {"kind": "bars", "rows": [{"label": m[1], "segs": [{"t": "", "w": int(m[1]), "c": 0}]}, {"label": m[2], "segs": [{"t": "", "w": int(m[2]), "c": 1}]}]}
    m = _re.match(r"^(\d+) : (\d+) = (\d+) : \?$", p)
    if m: a, b, c = int(m[1]), int(m[2]), int(m[3]); return {"kind": "dnl", "max": max(c, b * c / a) * 1.1, "top": [[0, "0"], [a, str(a)], [c, str(c)]], "bot": [[0, "0"], [a, str(b)], [c, "?"]], "names": ["first", "second"]}
    m = _re.match(r"^([\d.]+) (m|kg) cost \$([\d.]+)\. Cost of ([\d.]+) m|^([\d.]+) (kg) for \$([\d.]+)\. ([\d.]+) kg\?$", p)
    if m:
        a, u, b, c = [x for x in m.groups() if x]; return PROP(_f(a), u, _f(b), "$", _f(c))
    m = _re.match(r"^\$1 = ([\d.]+) (\w+)\. \$(\d+) = \? \w+$", p)
    if m: return PROP(1, "$", _f(m[1]), m[2], _f(m[3]))
    m = _re.search(r"uses (\d+) L per (\d+) km\. Fuel for (\d+) km", p)
    if m: return {"kind": "dnl", "max": int(m[3]) * 1.1, "top": [[0, "0 km"], [int(m[2]), f"{m[2]} km"], [int(m[3]), f"{m[3]} km"]], "bot": [[0, "0 L"], [int(m[2]), f"{m[1]} L"], [int(m[3]), "?"]], "names": ["distance", "fuel"]}
    m = _re.search(r"y = (\d+) when x = (\d+)\. y when x = (\d+)", p)
    if m: a, b, c = int(m[2]), int(m[1]), int(m[3]); return {"kind": "dnl", "max": max(a, c) * 1.1, "top": [[0, "0"], [a, f"x = {a}"], [c, f"x = {c}"]], "bot": [[0, "0"], [a, f"y = {b}"], [c, "?"]], "names": ["x", "y"]}
    m = _re.search(r"(?:Water|Oil) : (?:squash|vinegar) = (\d+) : 1\. (?:Water|Oil) for (\d+) mL", p)
    if m: return TWO(int(m[1]), 1, "?", f"{m[2]} mL", "water" if "Water" in p else "oil", "squash" if "squash" in p else "vinegar")
    return None


add_figs(NOTES, {
    "m8u12s1p04": {"kind": "dnl", "max": 4, "top": [[0, "0 cm"], [1, "1 cm"], [3.5, "3.5 cm"]], "bot": [[0, "0 m"], [1, "2 m"], [3.5, "?"]], "names": ["plan", "real"]},
    "m8u12s1p07": {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 4.5], [0, 4.5]], "s": ["48 cm", "?", "", ""], "right": [0, 1, 2, 3], "note": "16 : 9"},
    "m8u12s2r08": TWO(2, 3, "$40", "$60", "paid", "paid") | {"note": "won $250, shared in the same ratio"},
    "m8u12s2p02": {"kind": "bars", "rows": [{"label": "cement : sand : gravel", "segs": [{"t": "", "w": 1, "c": 0}] + [{"t": "", "w": 1, "c": 1}] * 2 + [{"t": "", "w": 1, "c": 2}] * 4, "total": "?"}], "note": "gravel = 350 kg"},
    "m8u12s2p07": {"kind": "shape", "pts": [[0, 0], [5, 0], [5, 3], [0, 3]], "s": ["5 parts", "3 parts", "", ""], "right": [0, 1, 2, 3], "note": "perimeter 48 cm"},
    "m8u12s2p05": TWO(5, 6, "", "", "boys", "girls"), "m8u12s3p02": {"kind": "dnl", "max": 12, "top": [[0, "0 cm"], [3, "3 cm"], [11, "11 cm"]], "bot": [[0, "0 km"], [3, "7.5 km"], [11, "?"]], "names": ["map", "real"]},
    "m8u12s3p06": TWO(13, 7, "91 kg", "", "copper", "zinc"), "m8u12s3p07": {"kind": "dnl", "max": 260, "top": [[0, "€0"], [0.92 * 100, "€92"], [230, "€230"]], "bot": [[0, "$0"], [92, "$100"], [230, "?"]], "names": ["euros", "dollars"]},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    r = _pic(q)
    if r is not None: return r
    m = _re.search(r"(?:Write|Simplify the ratio) ([\d.]+ ?(?:cm|m|g|kg|ml|litres)? : [\d.]+ ?(?:cm|m|g|kg|ml|litres)?(?: : [\d.]+)?) in its simplest form|Simplify the ratio ([\d. :]+)\. Type", p)
    if m: return _pic(dict(q, prompt=f"Simplify {(m[1] or m[2]).replace('ml', 'mL').replace('litres', 'L')}."))
    m = _re.search(r"(?:share|shared|Share|Divide) \$?([\d.]+ ?k?g?)(?: of \w+)? (?:is shared )?in the ratio ([\d :]+)", p) or _re.search(r"\$(\d+) is shared in the ratio ([\d :]+)", p)
    if m: parts = [int(x) for x in m[2].strip().split(" : ")]; return SHARE(parts, ("$" if "$" in p else "") + m[1].strip())
    m = _re.search(r"ratio of \w+ to \w+ (?:counters )?is (\d+) : (\d+)\. There are (\d+) (\w+)", p)
    if m: return TWO(int(m[1]), int(m[2]), m[3], "?", "red", "blue")
    m = _re.search(r"Write (\d+) : (\d+) in the form 1 : n", p)
    if m: return _pic(dict(q, prompt=f"{m[1]} : {m[2]} as 1 : n. n?"))
    m = _re.search(r"(\d+) [\w ]+? cost \$(\d+)\. How much do (\d+)", p) or _re.search(r"for (\d+) people uses (\d+) g of rice\. How much rice is needed for (\d+)", p)
    if m: a, b, c = int(m[1]), int(m[2]), int(m[3]); return {"kind": "dnl", "max": max(a, c) * 1.1, "top": [[0, "0"], [a, str(a)], [c, str(c)]], "bot": [[0, "0"], [a, f"${b}" if "$" in p else f"{b} g"], [c, "?"]], "names": ["number", "cost" if "$" in p else "rice"]}
    m = _re.search(r"\$1 = €([\d.]+)\. Change \$(\d+)", p)
    if m: return PROP(1, "$", _f(m[1]), "€", _f(m[2]))
    m = _re.search(r"angles in a triangle are in the ratio ([\d :]+)\.", p)
    if m: return SHARE([int(x) for x in m[1].split(" : ")], "180°")
    m = _re.search(r"scale of 1 : (\d+)\. The model is ([\d.]+) cm", p)
    if m: return {"kind": "dnl", "max": float(m[2]) * 1.1, "top": [[0, "0"], [1, "1 cm"], [float(m[2]), f"{m[2]} cm"]], "bot": [[0, "0"], [1, f"{m[1]} cm"], [float(m[2]), "?"]], "names": ["model", "real"]}
    m = _re.search(r"Cement and sand are mixed in the ratio (\d+) : (\d+)\. How much sand is needed with (\d+) kg", p)
    if m: return TWO(int(m[1]), int(m[2]), f"{m[3]} kg", "?", "cement", "sand")
    m = _re.search(r"ratio of drum players to trumpet players is (\d+) : (\d+)\. There are (\d+) more", p)
    if m: return TWO(int(m[1]), int(m[2]), "", "", "drums", "trumpets") | {"note": f"{m[3]} more drum players"}
    m = _re.search(r"ratio of (?:girls to boys|boys to girls) is (\d+) : (\d+)", p)
    if m: return SHARE([int(m[1]), int(m[2])], _re.search(r"There are (\d+) students", p)[1] if "There are" in p else "class")
    m = _re.search(r"When x = (\d+), y = (\d+)\. Find y when x = (\d+)", p)
    if m: return _pic(dict(q, prompt=f"y = {m[2]} when x = {m[1]}. y when x = {m[3]}?"))
    m = _re.search(r"shared in the ratio ([\d :]+)\. The biggest share is \$(\d+)", p)
    if m: return SHARE([int(x) for x in m[1].split(" : ")], "?") | {"note": f"biggest share ${m[2]}"}
    m = _re.search(r"paid \$(\d+) per hour", p)
    if m: return {"kind": "dnl", "max": 5.5, "top": [[0, "0 h"], [1, "1 h"], [5, "5 h"]], "bot": [[0, "$0"], [1, f"${m[1]}"], [5, "?"]], "names": ["time", "pay"]}
    return None


test_pic = _tpic
