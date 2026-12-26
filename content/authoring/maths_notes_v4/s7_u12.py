# -*- coding: utf-8 -*-
"""Stage 7 · Unit 12 Ratio and proportion – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
EM = lambda *g, **k: dict({"kind": "emojis", "groups": [list(x) for x in g]}, **k)

# =====================================================================================================
# 12.1 Simplifying ratios
# =====================================================================================================
NOTES[(12, "12.1")] = L(
    H("Mixing paint",
      "To make a shade of green, a decorator mixes **6 tins of yellow** with **4 tins of blue**. For a small job she wants the same shade with fewer tins.",
      "What is the smallest whole number of tins of each colour that gives the same shade? Try it before you read on.",
      fig=EM(["🟨", 6], ["🟦", 4], per=6)),
    R("Highest common factor",
      "The HCF of two numbers is the biggest number that divides both: HCF of 18 and 24 is 6.",
      qq=num("m7u12s1t01", "What is the HCF of 12 and 30?", 6, "", "6.")),
    I("What a ratio means",
      "A **ratio** compares quantities: yellow : blue = **6 : 4** (read '6 to 4'). The order matters – blue : yellow is 4 : 6.",
      "To **simplify** a ratio, divide every part by a common factor – best by the HCF. 6 : 4 = 3 : 2 (÷ 2). 3 : 2 is in its **simplest form**: no whole number other than 1 divides both.",
      "So 3 tins of yellow with 2 tins of blue gives the same shade."),
    I("Units and three-part ratios",
      "Both parts must be in the **same units** before you simplify: 50 cm : 2 m = 50 cm : 200 cm = 1 : 4.",
      "A ratio can have three parts: 12 : 18 : 30 = 2 : 3 : 5 (÷ 6).",
      "A ratio can be written as a **fraction of the total**: in 3 : 2, yellow is 3/5 of the paint."),
    Y("Simplify",
      short("m7u12s1t02", "Write 15 : 20 in its simplest form.", ["3:4", "3 : 4"], "HCF of 15 and 20.", "÷ 5 → 3 : 4.")),
    M("How do I simplify a ratio?",
      "Make sure all the parts are in the same units (and remove decimals by multiplying).",
      "Find the HCF of all the parts.",
      "Divide every part by the HCF.",
      "Check: the only common factor now is 1; keep the order of the parts."),
    W("Two parts",
      "Simplify 48 : 36.",
      [("HCF of 48 and 36 = 12", ""), ("48 ÷ 12 = 4, 36 ÷ 12 = 3", ""), ("4 : 3", "")],
      "4 : 3"),
    W("Different units",
      "Simplify 750 g : 2 kg.",
      [("2 kg = 2000 g", "same units"), ("750 : 2000", ""), ("÷ 250 → 3 : 8", "")],
      "3 : 8"),
    W("Three parts",
      "A drink uses 40 ml juice, 100 ml water and 60 ml lemonade. Write the ratio in simplest form.",
      [("40 : 100 : 60", ""), ("HCF = 20", ""), ("2 : 5 : 3", "")],
      "2 : 5 : 3"),
    W("Decimals in a ratio",
      "Simplify 1.5 : 4.5.",
      [("× 10 → 15 : 45", "whole numbers"), ("÷ 15 → 1 : 3", "")],
      "1 : 3"),
    Y("Units",
      short("m7u12s1t03", "Simplify 30 minutes : 2 hours.", ["1:4", "1 : 4"], "2 hours = 120 minutes.", "30 : 120 = 1 : 4.")),
    ER("Not fully simplified",
       "Simplify 24 : 60.",
       ["÷ 2 → 12 : 30", "Answer: 12 : 30"],
       1,
       "12 and 30 still share 6. Divide by the HCF (12) straight away: 24 : 60 = 2 : 5.",
       [("÷ 6 → 2 : 5", ""), ("Answer: 2 : 5", "")],
       "Find the first wrong line.", id="m7u12s1t04"),
    X("Changing the order",
      "boys : girls = 3 : 5 is not the same as 5 : 3. Keep the parts in the order asked."),
    T("Real life",
      "Recipes, maps, concrete (cement : sand : gravel) and phone screens (16 : 9) all use ratios."),
    K("What to remember",
      "A ratio compares quantities in a fixed order.",
      "Simplify by dividing every part by the HCF.",
      "Use the same units in every part.",
      "In a : b, the first part is a/(a + b) of the total."),
    stops=[
        (0, short("m7u12s1k01", "Before you go on: a decorator mixes 6 tins of yellow paint with 4 tins of blue paint. What is the simplest ratio of yellow to blue? Write it like 5 : 1.", ["3:2", "3 : 2"], "Divide both by 2.", "Divide both by 2: 3 : 2.")),
        (4, short("m7u12s1k02", "Simplify 14 : 35.", ["2:5", "2 : 5"], "What is the highest common factor of 14 and 35?", "Divide both by 7: 2 : 5.")),
        (9, short("m7u12s1k03", "Simplify 6 : 9 : 12.", ["2:3:4", "2 : 3 : 4"], "What is the highest common factor of 6, 9 and 12?", "Divide every part by 3: 2 : 3 : 4.")),
        (14, short("m7u12s1k04", "Quick check: simplify 80 cm : 1.2 m.", ["2:3", "2 : 3"], "1.2 m = 120 cm.", "80 : 120, and divide both by 40: 2 : 3.")),
    ],
    practice={
        "req": [
            short("m7u12s1r01", "Simplify 10 : 25.", ["2:5", "2 : 5"], "", "2 : 5.", obj="O1"),
            short("m7u12s1r02", "Simplify 18 : 12.", ["3:2", "3 : 2"], "", "3 : 2.", obj="O1"),
            short("m7u12s1r03", "Simplify 56 : 21.", ["8:3", "8 : 3"], "", "8 : 3.", obj="O1"),
            short("m7u12s1r04", "Simplify 5 : 15 : 20.", ["1:3:4", "1 : 3 : 4"], "", "1 : 3 : 4.", obj="O1"),
            short("m7u12s1r05", "Simplify 400 m : 2 km.", ["1:5", "1 : 5"], "", "1 : 5.", obj="O1"),
            short("m7u12s1r06", "In a class there are 12 boys and 18 girls. Write girls : boys in simplest form.", ["3:2", "3 : 2"], "", "3 : 2.", obj="O1"),
            mcq("m7u12s1r07", "Which ratio is the same as 4 : 6?", [("10 : 15", True, ""), ("6 : 8", False, ""), ("8 : 10", False, "")], "", "", obj="O1"),
            short("m7u12s1r08", "Simplify 2.5 : 10.", ["1:4", "1 : 4"], "", "1 : 4.", obj="O1"),
        ],
        "prac": [
            short("m7u12s1p01", "Simplify 90 seconds : 3 minutes.", ["1:2", "1 : 2"], "", "1 : 2.", obj="O1"),
            short("m7u12s1p02", "Simplify 36 : 48 : 60.", ["3:4:5", "3 : 4 : 5"], "", "3 : 4 : 5.", obj="O1"),
            num("m7u12s1p03", "Red : white = 2 : 7. What fraction of the counters are red? Give a decimal to 3 d.p.", 0.222, "2/9.", "2/9 ≈ 0.222.", tol=0.001, obj="O1"),
            short("m7u12s1p04", "A recipe uses 250 g flour and 0.5 kg sugar. Write flour : sugar in simplest form.", ["1:2", "1 : 2"], "", "1 : 2.", obj="O1"),
            mcq("m7u12s1p05", "Which is in simplest form?", [("7 : 12", True, ""), ("6 : 15", False, ""), ("8 : 20", False, "")], "", "", obj="O1"),
            explain("m7u12s1p06", "Lia says 3 : 4 and 4 : 3 are the same ratio. Is she right? Explain.", [("no", ["\\bno\\b|not|wrong"]), ("order matters / example", ["order|first|swap|boys|girls"])], 2, "No – order matters. 3 boys : 4 girls is different from 4 boys : 3 girls.", "", obj="O1"),
            num("m7u12s1p07", "A ratio simplifies to 2 : 3. The first part is 26. What is the second part?", 39, "26 = 2 × 13.", "3 × 13 = 39.", obj="O1"),
            short("m7u12s1p08", "Simplify 0.6 : 1.5.", ["2:5", "2 : 5"], "× 10 then ÷ 3.", "2 : 5.", obj="O1"),
        ],
        "adv": [
            short("m7u12s1a01", "* Advanced. Simplify 1/2 : 1/3.", ["3:2", "3 : 2"], "× 6.", "3 : 2.", diff="H", obj="O1"),
            short("m7u12s1a02", "* Advanced. a : b = 2 : 3 and b : c = 6 : 5. Find a : b : c.", ["4:6:5", "4 : 6 : 5"], "Make b the same.", "4 : 6 : 5.", diff="VH", obj="O1"),
            num("m7u12s1a03", "* Advanced. The ratio of boys to girls is 5 : 4. There are 6 more boys than girls. How many students?", 54, "1 part = 6.", "9 parts = 54.", diff="VH", obj="O1"),
        ],
        "more": [
            short("m7u12s1m01", "Simplify 8 : 12.", ["2:3", "2 : 3"], "", "2 : 3.", obj="O1"),
            short("m7u12s1m02", "Simplify 35 : 14.", ["5:2", "5 : 2"], "", "5 : 2.", obj="O1"),
            short("m7u12s1m03", "Simplify 4 : 8 : 10.", ["2:4:5", "2 : 4 : 5"], "", "2 : 4 : 5.", obj="O1"),
            short("m7u12s1m04", "Simplify 20 cm : 1 m.", ["1:5", "1 : 5"], "", "1 : 5.", obj="O1"),
            short("m7u12s1m05", "Simplify 45 : 60.", ["3:4", "3 : 4"], "", "3 : 4.", obj="O1"),
            short("m7u12s1m06", "Simplify 3.5 : 7.", ["1:2", "1 : 2"], "", "1 : 2.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 12.2 Sharing in a ratio
# =====================================================================================================
NOTES[(12, "12.2")] = L(
    H("Sharing a prize",
      "Two friends enter a competition together. Amira paid **$3** of the entry fee and Ben paid **$2**. They win **$400**.",
      "If they share the prize in the same ratio as they paid, how much does each get? Try it before you read on."),
    R("Dividing into equal parts",
      "$400 shared into 5 equal parts: each part is $80.",
      qq=num("m7u12s2t01", "Share 360 into 8 equal parts. How big is each part?", 45, "", "45.")),
    I("Sharing in a ratio",
      "Share $400 in the ratio 3 : 2.",
      table=[["Step", "Working"], ["1. Total number of parts", "3 + 2 = 5"], ["2. Value of one part", "400 ÷ 5 = 80"], ["3. Multiply each share", "Amira 3 × 80 = $240, Ben 2 × 80 = $160"], ["4. Check", "240 + 160 = 400 ✓"]],
      then=["A bar model helps: draw 5 equal boxes, give 3 to Amira and 2 to Ben."]),
    I("When you know one share",
      "Sometimes you know one person's share instead of the total. Red : blue = 4 : 7 and there are 28 red beads.",
      "4 parts = 28, so 1 part = 7. Blue = 7 × 7 = **49**; total = 11 × 7 = **77**.",
      "Three-part ratios work the same way: share 90 in 2 : 3 : 4 → 9 parts, 1 part = 10 → **20, 30, 40**."),
    Y("Share",
      num("m7u12s2t02", "Share $56 in the ratio 5 : 3. What is the larger share ($)?", 35, "8 parts.", "1 part = 7, 5 × 7 = 35.", errs=[(21, "That is the smaller share."), (11.2, "Divide by the TOTAL number of parts, 8.")])),
    M("How do I share in a ratio?",
      "Add the parts of the ratio to get the total number of parts.",
      "Divide the amount by the total number of parts to find one part.",
      "Multiply one part by each number in the ratio.",
      "Check that the shares add up to the amount."),
    W("Sharing sweets",
      "Share 45 sweets between Kai and Lola in the ratio 4 : 5.",
      [("4 + 5 = 9 parts", ""), ("45 ÷ 9 = 5 per part", ""), ("Kai 4 × 5 = 20, Lola 5 × 5 = 25", "")],
      "Kai 20, Lola 25", check="20 + 25 = 45. ✓"),
    W("Three people",
      "$1200 is shared in the ratio 1 : 2 : 3. Find each share.",
      [("6 parts", ""), ("1200 ÷ 6 = 200", ""), ("200, 400, 600", "")],
      "$200, $400, $600"),
    W("Knowing one share",
      "Concrete uses cement : sand in the ratio 1 : 3. A builder uses 45 kg of sand. How much cement? How much mix?",
      [("3 parts = 45 kg → 1 part = 15 kg", ""), ("cement = 15 kg", ""), ("total = 4 parts = 60 kg", "")],
      "15 kg cement, 60 kg mix"),
    W("A difference",
      "Boys : girls = 3 : 5. There are 12 more girls than boys. How many students?",
      [("difference = 5 − 3 = 2 parts = 12", ""), ("1 part = 6", ""), ("total = 8 parts = 48", "")],
      "48 students"),
    Y("Three-part share",
      num("m7u12s2t03", "Share 72 in the ratio 1 : 3 : 5. What is the largest share?", 40, "9 parts.", "1 part = 8; 5 × 8 = 40.")),
    ER("Dividing by the wrong number",
       "Share $60 in the ratio 2 : 3.",
       ["60 ÷ 2 = 30 and 60 ÷ 3 = 20", "Shares: $30 and $20"],
       0,
       "The shares must add to $60 and the second should be bigger. Add the parts first: 5 parts, 1 part = $12.",
       [("2 + 3 = 5 parts; 60 ÷ 5 = 12", ""), ("Shares: $24 and $36", "")],
       "Find the first wrong line.", id="m7u12s2t04"),
    X("Dividing by each part",
      "Always add the ratio parts first; divide the total by that."),
    T("Bar models",
      "Draw one box per part. Labelling the boxes makes 'one share known' and 'difference' problems easy."),
    K("What to remember",
      "Total parts → value of one part → multiply.",
      "If you know one share, find one part from it.",
      "If you know the difference, use the difference in parts.",
      "Check the shares add up to the total."),
    stops=[
        (0, num("m7u12s2k01", "Before you go on: $400 shared 3 : 2. How much does Amira (3 parts) get ($)?", 240, "5 parts → 1 part = 80.", "240.", errs=[(133.33, "Divide by 5 parts, not 3.")])),
        (4, num("m7u12s2k02", "Share 30 in the ratio 1 : 4. Smaller share?", 6, "", "6.")),
        (9, num("m7u12s2k03", "Red : blue = 2 : 5. There are 14 red. How many blue?", 35, "1 part = 7.", "35.")),
        (14, num("m7u12s2k04", "Quick check: share 100 in 3 : 7. Larger share?", 70, "", "70.")),
    ],
    practice={
        "req": [
            num("m7u12s2r01", "Share 20 in the ratio 1 : 3. Larger share?", 15, "", "15.", obj="O2"),
            num("m7u12s2r02", "Share 42 in the ratio 2 : 5. Smaller share?", 12, "", "12.", obj="O2"),
            num("m7u12s2r03", "Share $90 in the ratio 4 : 5. Larger share ($)?", 50, "", "50.", obj="O2"),
            num("m7u12s2r04", "Share 120 kg in the ratio 1 : 2 : 3. Largest share (kg)?", 60, "", "60.", obj="O2"),
            num("m7u12s2r05", "Cats : dogs = 3 : 4. There are 21 cats. How many dogs?", 28, "", "28.", obj="O2"),
            num("m7u12s2r06", "Orange : water = 1 : 6. Total drink is 350 ml. How much orange (ml)?", 50, "", "50.", obj="O2"),
            num("m7u12s2r07", "Share 64 in the ratio 3 : 5. Difference between shares?", 16, "", "24 and 40 → 16.", obj="O2"),
            num("m7u12s2r08", "Share 1 m in the ratio 2 : 3. Shorter piece (cm)?", 40, "", "40 cm.", obj="O2"),
        ],
        "prac": [
            num("m7u12s2p01", "Share $750 in the ratio 2 : 3 : 5. Middle share ($)?", 225, "", "225.", obj="O2"),
            num("m7u12s2p02", "Gold : copper = 3 : 1 in a ring. The ring has 4.5 g of gold. Mass of the ring (g)?", 6, "", "6 g.", obj="O2"),
            num("m7u12s2p03", "Adults : children = 2 : 7 on a trip. There are 35 more children than adults. How many people?", 63, "5 parts = 35.", "63.", obj="O2"),
            num("m7u12s2p04", "Angles of a triangle are in the ratio 1 : 2 : 3. Largest angle (°)?", 90, "", "90°.", obj="O2"),
            mcq("m7u12s2p05", "Which share is correct for $35 in the ratio 2 : 5?", [("$10 and $25", True, ""), ("$17.50 and $7", False, ""), ("$14 and $21", False, "")], "", "", obj="O2"),
            explain("m7u12s2p06", "Explain how to share 84 in the ratio 3 : 4.", [("add parts 7", ["\\b7\\b|seven"]), ("84 ÷ 7 = 12", ["12"]), ("36 and 48", ["36|48"])], 2, "3 + 4 = 7 parts; 84 ÷ 7 = 12 per part; shares 36 and 48.", "", obj="O2"),
            num("m7u12s2p07", "A 3 kg bag of mix is sand : cement = 5 : 1. How much sand (kg)?", 2.5, "", "2.5 kg.", obj="O2"),
            num("m7u12s2p08", "Ali and Ben share sweets 4 : 9. Ben gets 45. How many altogether?", 65, "", "65.", obj="O2"),
        ],
        "adv": [
            num("m7u12s2a01", "* Advanced. Money is shared 2 : 3 : 7. The largest share is $100 more than the smallest. Total ($)?", 240, "5 parts = 100.", "12 parts = 240.", diff="VH", obj="O2"),
            num("m7u12s2a02", "* Advanced. A class is 3 : 2 girls to boys. 4 more boys join and it becomes 1 : 1. How many girls?", 12, "3p = 2p + 4.", "p = 4, girls = 12.", diff="VH", obj="O2"),
            num("m7u12s2a03", "* Advanced. A rectangle's length : width = 5 : 3 and its perimeter is 64 cm. Area (cm²)?", 240, "Half-perimeter 32 = 8 parts.", "20 × 12 = 240.", diff="VH", obj="O2"),
        ],
        "more": [
            num("m7u12s2m01", "Share 24 in 1 : 2. Larger?", 16, "", "16.", obj="O2"),
            num("m7u12s2m02", "Share 50 in 2 : 3. Smaller?", 20, "", "20.", obj="O2"),
            num("m7u12s2m03", "Share 99 in 4 : 5. Larger?", 55, "", "55.", obj="O2"),
            num("m7u12s2m04", "Share 60 in 1 : 2 : 3. Smallest?", 10, "", "10.", obj="O2"),
            num("m7u12s2m05", "Red : green = 3 : 2; 18 red. Green?", 12, "", "12.", obj="O2"),
            num("m7u12s2m06", "Share $8 in 3 : 5. Larger ($)?", 5, "", "5.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 12.3 Using direct proportion
# =====================================================================================================
NOTES[(12, "12.3")] = L(
    H("Pancakes for a crowd",
      "A pancake recipe for **4 people** uses **200 g flour**, **2 eggs** and **300 ml milk**. Mo is cooking for **10 people**.",
      "How much of each ingredient does Mo need? Try it before you read on."),
    R("Multiplying and dividing",
      "If 1 costs $3, then 6 cost $18; if 6 cost $18, 1 costs $3.",
      qq=num("m7u12s3t01", "5 pens cost $4. How much does 1 pen cost ($)?", 0.8, "", "0.80.")),
    I("Direct proportion",
      "Two quantities are in **direct proportion** if they increase at the same rate: double one and the other doubles; halve one and the other halves.",
      "The **unitary method**: find the value for **one**, then multiply up.",
      table=[["People", "Flour (g)", "Eggs", "Milk (ml)"], ["4", "200", "2", "300"], ["1 (÷ 4)", "50", "0.5", "75"], ["10 (× 10)", "500", "5", "750"]],
      then=["Or scale directly: 10 people is 2.5 × 4 people, so multiply everything by 2.5."]),
    I("Best buys",
      "To compare value, find the price of **the same amount** of each – e.g. the price per 100 g, or how much you get per $1.",
      table=[["Pack", "Price", "Price per 100 g"], ["400 g", "$3.20", "3.20 ÷ 4 = $0.80"], ["750 g", "$5.25", "5.25 ÷ 7.5 = $0.70"]],
      then=["The 750 g pack is better value (cheaper per 100 g)."]),
    Y("Unitary method",
      num("m7u12s3t02", "6 apples cost $2.40. How much do 15 apples cost ($)?", 6, "1 apple first.", "2.40 ÷ 6 = 0.40; × 15 = 6.", errs=[(36, "Find the cost of 1 apple first."), (2.4, "")])),
    M("How do I solve a direct proportion problem?",
      "Check the quantities are in direct proportion (double one → double the other).",
      "Find the value for 1 unit (divide).",
      "Multiply by the number of units you need.",
      "Check the answer makes sense (more items → more cost)."),
    W("Scaling a recipe",
      "A soup for 6 people needs 900 ml stock. How much for 4 people?",
      [("1 person: 900 ÷ 6 = 150 ml", ""), ("4 people: 4 × 150 = 600 ml", "")],
      "600 ml"),
    W("Working",
      "A machine fills 240 bottles in 8 minutes. How many in 15 minutes?",
      [("1 minute: 240 ÷ 8 = 30", ""), ("15 minutes: 15 × 30 = 450", "")],
      "450 bottles"),
    W("Best buy",
      "Juice: 1.5 litres for $2.70, or 2 litres for $3.40. Which is better value?",
      [("1.5 l: 2.70 ÷ 1.5 = $1.80 per litre", ""), ("2 l: 3.40 ÷ 2 = $1.70 per litre", "")],
      "the 2 litre bottle"),
    W("Is it proportional?",
      "A taxi costs $5 for 1 km and $8 for 2 km. Is cost in direct proportion to distance?",
      [("if proportional, 2 km would cost 2 × $5 = $10", ""), ("it costs $8 – there must be a fixed fee", "")],
      "No"),
    Y("Best buy",
      mcq("m7u12s3t03", "Which is the best value?", [("5 kg for $8", True, "$1.60 per kg."), ("2 kg for $3.60", False, "$1.80 per kg."), ("3 kg for $5.10", False, "$1.70 per kg.")], "Find the price per kg.", "")),
    ER("Adding instead of multiplying",
       "4 tickets cost $30. How much do 6 tickets cost?",
       ["6 is 2 more than 4", "So cost = $30 + $2 = $32"],
       1,
       "In proportion, quantities multiply, they don't add. 1 ticket = $7.50, so 6 tickets = $45.",
       [("1 ticket = 30 ÷ 4 = $7.50", ""), ("6 tickets = 6 × 7.50 = $45", "")],
       "Find the first wrong line.", id="m7u12s3t04"),
    X("Adding to scale",
      "Scaling needs multiplying: for 10 people instead of 4, multiply by 2.5 – don't add 6."),
    T("Real life",
      "Supermarkets often print the 'unit price' (per kg or per litre) on shelf labels so you can compare."),
    K("What to remember",
      "Direct proportion: when one doubles, the other doubles.",
      "Unitary method: find one, then multiply.",
      "To compare value, find the price for the same amount.",
      "Fixed charges mean the quantities are NOT in direct proportion."),
    stops=[
        (0, num("m7u12s3k01", "Before you go on: flour for 10 people (4 people need 200 g)?", 500, "Find 1 person first.", "50 × 10 = 500 g.", errs=[(206, "Multiply, don't add.")])),
        (4, num("m7u12s3k02", "3 kg of rice costs $4.50. Cost of 7 kg ($)?", 10.5, "", "1.50 × 7 = 10.50.")),
        (9, num("m7u12s3k03", "A car uses 6 litres of fuel for 80 km. How many litres for 200 km?", 15, "", "15.")),
        (14, mcq("m7u12s3k04", "Quick check: better value?", [("500 g for $2", True, "$0.40 per 100 g."), ("300 g for $1.50", False, "$0.50 per 100 g.")], "", "")),
    ],
    practice={
        "req": [
            num("m7u12s3r01", "3 books cost $24. Cost of 5 books ($)?", 40, "", "40.", obj="O3"),
            num("m7u12s3r02", "8 m of rope cost $12. Cost of 3 m ($)?", 4.5, "", "4.50.", obj="O3"),
            num("m7u12s3r03", "A recipe for 2 uses 150 g rice. Rice for 6 (g)?", 450, "", "450.", obj="O3"),
            num("m7u12s3r04", "A printer prints 45 pages in 3 minutes. Pages in 10 minutes?", 150, "", "150.", obj="O3"),
            mcq("m7u12s3r05", "Better value?", [("1 l for $1.20", True, ""), ("500 ml for $0.70", False, "$1.40 per litre.")], "", "", obj="O3"),
            num("m7u12s3r06", "12 eggs cost $3.60. Cost of 30 eggs ($)?", 9, "", "9.", obj="O3"),
            num("m7u12s3r07", "5 kg of potatoes cost $4. Cost of 1 kg ($)?", 0.8, "", "0.80.", obj="O3"),
            mcq("m7u12s3r08", "Which pair is in direct proportion?", [("number of stamps and their cost (same price each)", True, ""), ("age and height", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            num("m7u12s3p01", "A recipe for 8 uses 600 g meat. Meat for 5 people (g)?", 375, "", "375.", obj="O3"),
            num("m7u12s3p02", "A worker earns $96 for 8 hours. How much for 35 hours ($)?", 420, "", "420.", obj="O3"),
            mcq("m7u12s3p03", "Best value: 250 g $1.75, 400 g $2.60, 1 kg $6.80", [("400 g", True, "$0.65 per 100 g."), ("250 g", False, "$0.70"), ("1 kg", False, "$0.68")], "", "", obj="O3"),
            num("m7u12s3p04", "On a map, 2 cm represents 5 km. How many km is 7 cm?", 17.5, "", "17.5 km.", obj="O3"),
            explain("m7u12s3p05", "A gym charges $20 to join plus $5 per visit. Are cost and visits in direct proportion? Explain.", [("no", ["\\bno\\b|not"]), ("fixed $20 / 0 visits ≠ $0 / doubling doesn't double", ["fixed|join|20|double|zero|0 visits"])], 2, "No: with 0 visits you still pay $20, so doubling the visits doesn't double the cost.", "", obj="O3"),
            num("m7u12s3p06", "Exchange: $1 = 3.8 dirhams. How many dirhams for $45?", 171, "", "171.", obj="O3"),
            num("m7u12s3p07", "A tap fills 18 litres in 4 minutes. How long to fill 45 litres (minutes)?", 10, "", "10.", obj="O3"),
            num("m7u12s3p08", "7 identical boxes weigh 10.5 kg. How much do 11 weigh (kg)?", 16.5, "", "16.5.", obj="O3"),
        ],
        "adv": [
            num("m7u12s3a01", "* Advanced. 4 workers paint a fence in 6 hours. How long would 3 workers take (hours)? (Not direct proportion!)", 8, "Total work = 24 worker-hours.", "8.", diff="VH", obj="O3"),
            mcq("m7u12s3a02", "* Advanced. A 2 kg bag costs $3.10 and a 5 kg bag $7.60. A shop offers 10% off the 2 kg bag. Which is cheaper per kg?", [("the 2 kg bag after the discount", True, "$1.395/kg vs $1.52/kg."), ("the 5 kg bag", False, "")], "", "", diff="VH", obj="O3"),
            num("m7u12s3a03", "* Advanced. y is in direct proportion to x; y = 21 when x = 6. Find y when x = 10.", 35, "y = 3.5x.", "35.", diff="H", obj="O3"),
        ],
        "more": [
            num("m7u12s3m01", "2 pens cost $3. 8 pens cost ($)?", 12, "", "12.", obj="O3"),
            num("m7u12s3m02", "5 m cost $20. 1 m costs ($)?", 4, "", "4.", obj="O3"),
            num("m7u12s3m03", "Recipe for 3: 90 g sugar. For 7 (g)?", 210, "", "210.", obj="O3"),
            num("m7u12s3m04", "60 km in 1 hour. Distance in 2.5 hours (km)?", 150, "", "150.", obj="O3"),
            mcq("m7u12s3m05", "Better: 2 for $5 or 3 for $7?", [("3 for $7", True, "$2.33 each."), ("2 for $5", False, "$2.50 each.")], "", "", obj="O3"),
            num("m7u12s3m06", "4 tickets cost $26. 10 tickets ($)?", 65, "", "65.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): bar models (one box per ratio part) for sharing and for 'there are 21 cats',
# double number lines for direct proportion.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
COLS = [0, 1, 2]


def SHARE(parts, total=None, names=None, given=None):
    """one bar of equal boxes: parts[i] boxes for person i; total under the bar; given = {i: text} writes a known share"""
    segs = []
    for i, k in enumerate(parts):
        segs += [{"t": (names[i] if names and j == 0 else ""), "w": 1, "c": i} for j in range(k)]
    if given is None: return {"kind": "bars", "rows": [dict({"segs": segs}, **({"total": total} if total else {}))]}
    rows = [{"segs": [{"t": "", "w": 1, "c": i}] * k, "label": f"{names[i] if names else ''}" + (f": {given[i]}" if i in given else ": ?"), **({"total": given[i]} if i in given else {})} for i, k in enumerate(parts)]
    return {"kind": "bars", "rows": rows}


def DNL(a, b, pa, pb="?", names=("", "")):
    mx = max(a, b) * 1.15
    return {"kind": "dnl", "max": mx, "top": [[0, "0"], [a, str(a)], [b, str(b)]], "bot": [[0, "0"], [a, str(pa)], [b, str(pb)]], "names": list(names)}


def _pic(q):
    p = q["prompt"]
    m = _re.match(r"^Share \$?([\d.]+) ?(m|kg)? in (?:the ratio )?(\d+) : (\d+)(?: : (\d+))?\.", p)
    if m:
        parts = [int(x) for x in m.groups()[2:] if x]
        if sum(parts) <= 14: return SHARE(parts, (("$" if "$" in p[:8] else "") + m[1] + (" " + m[2] if m[2] else "")), names=["A", "B", "C"][:len(parts)])
    m = _re.match(r"^(\w+) : (\w+) = (\d+) : (\d+)\.? (?:There are )?(\d+) (\w+)\.? (?:How many )?(\w+)\??", p) or _re.match(r"^(\w+) : (\w+) = (\d+) : (\d+); (\d+) (\w+)\. (\w+)\?$", p)
    if m and int(m[3]) + int(m[4]) <= 14: return SHARE([int(m[3]), int(m[4])], names=[m[1], m[2]], given={0: m[5]})
    m = _re.match(r"^(\d+) ([a-z ]+?) cost \$([\d.]+)\. (?:Cost of|How much do) (\d+)", p) or _re.match(r"^(\d+) ([a-z ]+?) cost \$([\d.]+)\. (\d+) [a-z ]+cost", p)
    if m: return DNL(int(m[1]), int(m[4]), "$" + m[3], "?", (m[2], "cost"))
    m = _re.match(r"^(?:A recipe for|Recipe for) (\d+)(?: uses|:) (\d+) g (\w+)\. (?:\w+ for|For) (\d+)", p)
    if m: return DNL(int(m[1]), int(m[4]), m[2] + " g", "?", ("people", m[3]))
    return None


add_figs(NOTES, {
    "m7u12s1r06": SHARE([12, 18][::-1], names=["girls 18", "boys 12"]) if False else {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 0}] * 18, "label": "girls: 18"}, {"segs": [{"t": "", "w": 1, "c": 1}] * 12, "label": "boys: 12"}]},
    "m7u12s1p03": SHARE([2, 7], names=["red", "white"]),
    "m7u12s1p04": {"kind": "bars", "rows": [{"segs": [{"t": "250 g", "w": 250, "c": 0}], "label": "flour"}, {"segs": [{"t": "0.5 kg", "w": 500, "c": 1}], "label": "sugar"}]},
    "m7u12s1p06": {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 0}] * 3 + [{"t": "", "w": 1, "c": 1}] * 4, "label": "3 : 4"}, {"segs": [{"t": "", "w": 1, "c": 0}] * 4 + [{"t": "", "w": 1, "c": 1}] * 3, "label": "4 : 3"}]},
    "m7u12s1p07": SHARE([2, 3], names=["first", "second"], given={0: "26"}),
    "m7u12s1a03": {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 0}] * 5, "label": "boys"}, {"segs": [{"t": "", "w": 1, "c": 1}] * 4 + [{"t": "6 more", "w": 1, "c": 2}], "label": "girls"}]},
    "m7u12s2r06": SHARE([1, 6], "350 ml", ["orange", "water"]),
    "m7u12s2r07": SHARE([3, 5], "64", ["A", "B"]),
    "m7u12s2r08": SHARE([2, 3], "1 m = 100 cm", ["A", "B"]),
    "m7u12s2p02": SHARE([3, 1], names=["gold", "copper"], given={0: "4.5 g"}),
    "m7u12s2p03": {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 0}] * 2, "label": "adults"}, {"segs": [{"t": "", "w": 1, "c": 1}] * 2 + [{"t": "35 more", "w": 5, "c": 2}], "label": "children"}]},
    "m7u12s2p04": SHARE([1, 2, 3], "180°", ["", "", ""]),
    "m7u12s2p05": SHARE([2, 5], "$35", ["", ""]),
    "m7u12s2p06": SHARE([3, 4], "84", ["", ""]),
    "m7u12s2p07": SHARE([5, 1], "3 kg", ["sand", "cement"]),
    "m7u12s2p08": SHARE([4, 9], names=["Ali", "Ben"], given={1: "45"}),
    "m7u12s2a01": {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 0}] * 2, "label": "smallest"}, {"segs": [{"t": "", "w": 1, "c": 1}] * 3}, {"segs": [{"t": "", "w": 1, "c": 2}] * 2 + [{"t": "$100 more", "w": 5, "c": 3}], "label": "largest"}]},
    "m7u12s2a03": {"kind": "shape", "pts": [[0, 0], [5, 0], [5, 3], [0, 3]], "s": ["5 parts", "3 parts", "", ""], "right": [0, 1, 2, 3], "note": "Perimeter = 64 cm"},
    "m7u12s3r02": DNL(8, 3, "$12", "?", ("rope (m)", "cost")),
    "m7u12s3r04": DNL(3, 10, "45", "?", ("minutes", "pages")),
    "m7u12s3r07": DNL(5, 1, "$4", "?", ("kg", "cost")),
    "m7u12s3p02": DNL(8, 35, "$96", "?", ("hours", "pay")),
    "m7u12s3p04": DNL(2, 7, "5 km", "?", ("map (cm)", "real")),
    "m7u12s3p06": DNL(1, 45, "3.8", "?", ("$", "dirhams")),
    "m7u12s3p07": DNL(18, 45, "4 min", "?", ("litres", "time")),
    "m7u12s3p08": DNL(7, 11, "10.5 kg", "?", ("boxes", "mass")),
    "m7u12s3a03": DNL(6, 10, "21", "?", ("x", "y")),
    "m7u12s3m02": DNL(5, 1, "$20", "?", ("m", "cost")),
    "m7u12s3m04": DNL(1, 2.5, "60 km", "?", ("hours", "distance")),
    "m7u12s3p05": {"kind": "linegraph", "x": {"min": 0, "max": 6, "step": 1, "label": "Visits"}, "y": {"min": 0, "max": 50, "step": 10, "label": "Cost ($)"}, "series": [{"pts": [[0, 20], [6, 50]]}]},
})
auto_figs(NOTES, _pic)


def test_pic(q):
    r = _pic(q)
    if r is not None: return r
    p = q["prompt"]
    m = _re.search(r"uses (\d+) litres of fuel to travel (\d+) km\. How much fuel does it use for (\d+) km", p)
    if m: return DNL(int(m[2]), int(m[3]), m[1] + " l", "?", ("km", "fuel"))
    m = _re.search(r"(\w+) and (\w+) share \$(\d+) in the ratio (\d+) : (\d+)", p)
    if m and int(m[4]) + int(m[5]) <= 14: return SHARE([int(m[4]), int(m[5])], "$" + m[3], [m[1], m[2]])
    m = _re.search(r"(\d+) identical boxes have a mass of (\d+) g", p)
    if m: return DNL(int(m[1]), 1, m[2] + " g", "?", ("boxes", "mass"))
    m = _re.search(r"boys and girls in the ratio (\d+) : (\d+)\. There are (\d+) students", p)
    if m: return SHARE([int(m[1]), int(m[2])], m[3], ["boys", "girls"])
    m = _re.search(r"\$(\d+) is shared in the ratio (\d+) : (\d+)", p) or _re.search(r"how to share \$(\d+) in the ratio (\d+) : (\d+)", p)
    if m and int(m[2]) + int(m[3]) <= 14: return SHARE([int(m[2]), int(m[3])], "$" + m[1], ["", ""])
    m = _re.search(r"recipe for (\d+) people uses (\d+) g of (\w+)\. How much \w+ is needed for (\d+)", p)
    if m: return DNL(int(m[1]), int(m[4]), m[2] + " g", "?", ("people", m[3]))
    m = _re.search(r"ratio (\d+) : (\d+)\. The bigger number is (\d+)", p)
    if m: return SHARE([int(m[1]), int(m[2])], names=["smaller", "bigger"], given={1: m[3]})
    m = _re.search(r"Juice and water are mixed in the ratio (\d+) : (\d+)\. How much water is needed for (\d+) ml", p)
    if m: return SHARE([int(m[1]), int(m[2])], names=["juice", "water"], given={0: m[3] + " ml"})
    m = _re.search(r"ratio (\d+) : (\d+)\. Their difference is (\d+)", p) or _re.search(r"ratio (\d+) : (\d+)\. The second person gets \$(\d+) more", p)
    if m: a, b = int(m[1]), int(m[2]); return {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 0}] * a}, {"segs": [{"t": "", "w": 1, "c": 1}] * a + [{"t": m[3], "w": b - a, "c": 2}]}]}
    m = _re.search(r"ratio (\d+) : (\d+)\. The first person gets \$(\d+)", p)
    if m: return SHARE([int(m[1]), int(m[2])], names=["first", "second"], given={0: "$" + m[3]})
    m = _re.search(r"has (\d+) boys and (\d+) girls\. Write the ratio girls : boys", p)
    if m: return {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 0}] * int(m[2]), "label": f"girls: {m[2]}"}, {"segs": [{"t": "", "w": 1, "c": 1}] * int(m[1]), "label": f"boys: {m[1]}"}]}
    m = _re.search(r"Explain why (\d+) : (\d+) and (\d+) : (\d+) are equivalent", p)
    if m: a, b, c, d = map(int, m.groups()); return {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 0}] * a + [{"t": "", "w": 1, "c": 1}] * b, "label": f"{a} : {b}"}, {"segs": [{"t": "", "w": 1, "c": 0}] * c + [{"t": "", "w": 1, "c": 1}] * d, "label": f"{c} : {d}"}]}
    m = _re.search(r"ratio (\d+) m : (\d+) cm", p)
    if m: return {"kind": "bars", "rows": [{"segs": [{"t": m[1] + " m", "w": int(m[1]) * 100, "c": 0}]}, {"segs": [{"t": m[2] + " cm", "w": int(m[2]), "c": 1}]}]}
    return None
