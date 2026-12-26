# -*- coding: utf-8 -*-
"""Stage 7 · Unit 4 Decimals – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}

# =====================================================================================================
# 4.1 Ordering decimals
# =====================================================================================================
NOTES[(4, "4.1")] = L(
    H("Photo finish",
      "Four swimmers finish a race in **58.4 s, 58.39 s, 58.04 s and 58.415 s**.",
      "Who won? Who came last? Try putting the times in order before you read on."),
    R("Inequality signs",
      "< means 'is less than', > means 'is greater than'. = means 'is equal to' and ≠ means 'is not equal to'.",
      qq=mcq("m7u04s1t01", "Which statement is true?", [("0.5 = 0.50", True, "A zero at the end after the point changes nothing."), ("0.5 ≠ 0.50", False, "They are the same number."), ("0.5 < 0.50", False, ""), ("0.5 > 0.50", False, "")],
             "Think of 0.5 as 5 tenths and 0.50 as 50 hundredths.", "0.5 = 0.50.")),
    I("Compare place by place",
      "To compare decimals, compare the **whole-number parts** first. If they are the same, compare the **tenths**, then the **hundredths**, then the **thousandths**, and so on.",
      table=[["Number", "Ones", "tenths", "hundredths", "thousandths"], ["58.4", "58", "4", "0", "0"], ["58.39", "58", "3", "9", "0"], ["58.04", "58", "0", "4", "0"], ["58.415", "58", "4", "1", "5"]],
      then=["The tenths are 4, 3, 0, 4. So 58.04 is smallest, then 58.39. For 58.4 and 58.415 the tenths are equal, so look at the hundredths: 0 < 1.",
            "Order: **58.04, 58.39, 58.4, 58.415**. The winner swam 58.04 s."]),
    I("Fill the gaps with zeros",
      "Writing zeros at the end so every number has the same number of decimal places makes comparing easier: 58.400, 58.390, 58.040, 58.415. Now compare them like whole numbers: 400 > 390 > 040.",
      "A longer number is **not** always bigger: 0.7 > 0.6999 because 7 tenths > 6 tenths."),
    Y("Compare",
      mcq("m7u04s1t02", "Which sign goes in the box? 3.07 ☐ 3.7", [("<", True, "0 tenths < 7 tenths."), (">", False, "Compare the tenths: 0 and 7."), ("=", False, "")],
          "Compare the tenths digits.", "3.07 < 3.7.")),
    M("How do I order decimals?",
      "Line the numbers up by the decimal point (or write them in a place-value table).",
      "Fill empty places with zeros so they all have the same number of decimal places.",
      "Compare the whole numbers, then the tenths, hundredths … until the digits differ.",
      "Write them in order and check the question: smallest or largest first?"),
    W("Ordering four decimals",
      "Write in order, smallest first: 6.2, 6.05, 6.199, 6.21.",
      [("6.200, 6.050, 6.199, 6.210", "same number of decimal places"), ("tenths: 2, 0, 1, 2 → 6.050 is smallest, then 6.199", ""), ("6.200 and 6.210: hundredths 0 < 1", ""), ("6.05, 6.199, 6.2, 6.21", "")],
      "6.05, 6.199, 6.2, 6.21"),
    W("Negative decimals",
      "Which is smaller: −1.4 or −1.35?",
      [("1.40 > 1.35", "compare the sizes without the signs"), ("−1.4 is further left on the number line", "the bigger size is the more negative"), ("−1.4 < −1.35", "")],
      "−1.4", check="On a thermometer, −1.4 °C is colder than −1.35 °C. ✓"),
    W("Using = and ≠",
      "Write = or ≠: (a) 4.30 ☐ 4.3 (b) 0.09 ☐ 0.9",
      [("4.30 has 3 tenths and 0 hundredths – the same as 4.3", ""), ("0.09 is 9 hundredths, 0.9 is 9 tenths", "")],
      "(a) =  (b) ≠"),
    Y("Order",
      mcq("m7u04s1t03", "Which list is in order, largest first?", [("2.8, 2.75, 2.705, 2.07", True, ""), ("2.705, 2.75, 2.8, 2.07", False, "The longest is not the largest."), ("2.8, 2.705, 2.75, 2.07", False, "2.75 > 2.705."), ("2.07, 2.705, 2.75, 2.8", False, "That is smallest first.")],
          "Write them all with 3 decimal places.", "2.800, 2.750, 2.705, 2.070.")),
    ER("Longer means bigger?",
       "Put in order, smallest first: 0.8, 0.75, 0.125.",
       ["0.125 has the most digits, so it is biggest", "Order: 0.8, 0.75, 0.125"],
       0,
       "The number of digits does not tell you the size. Compare tenths: 8, 7, 1.",
       [("0.800, 0.750, 0.125", ""), ("Order: 0.125, 0.75, 0.8", "")],
       "Find the first wrong line.", id="m7u04s1t04"),
    X("Comparing after the point like whole numbers",
      "0.45 is not bigger than 0.5 just because 45 > 5. Fill with zeros first: 0.45 < 0.50."),
    T("Money helps",
      "Think of decimals as money: $0.5 is 50 cents, $0.45 is 45 cents."),
    K("What to remember",
      "Compare whole numbers, then tenths, hundredths, … in turn.",
      "Add zeros at the end so the numbers have the same number of decimal places.",
      "More digits does not mean bigger.",
      "With negatives, the number further from zero is smaller."),
    stops=[
        (0, num("m7u04s1k01", "Four swimmers finish a race in 58.4 s, 58.39 s, 58.04 s and 58.415 s. The smallest time wins. Which time won?", 58.04, "Compare the tenths.", "58.04 has 0 tenths, the others have 3 or 4.", errs=[(58.39, "3 tenths is less than 4 tenths. Is there a time with fewer tenths still?"), (58.415, "More digits do not make a number smaller. Compare the tenths.")])),
        (4, mcq("m7u04s1k02", "Which is the largest?", [("0.6", True, "6 tenths."), ("0.59", False, "5 tenths."), ("0.599", False, "5 tenths.")], "Compare tenths.", "0.6.")),
        (9, mcq("m7u04s1k03", "Which is smaller: −0.3 or −0.25?", [("−0.3", True, "It is further below zero."), ("−0.25", False, "")], "Think of a number line.", "−0.3.")),
        (14, num("m7u04s1k04", "Quick check: how many of 1.5, 1.05, 1.505, 1.055 are greater than 1.1?", 2, "", "1.5 and 1.505.")),
    ],
    practice={
        "req": [
            mcq("m7u04s1r01", "Which sign? 5.08 ☐ 5.8", [("<", True, ""), (">", False, "")], "", "<.", obj="O1"),
            mcq("m7u04s1r02", "Which sign? 12.4 ☐ 12.395", [(">", True, ""), ("<", False, "Compare hundredths: 0.400 > 0.395.")], "", ">.", obj="O1"),
            mcq("m7u04s1r03", "= or ≠? 7.50 ☐ 7.5", [("=", True, ""), ("≠", False, "")], "", "=.", obj="O1"),
            mcq("m7u04s1r04", "= or ≠? 0.3 ☐ 0.03", [("≠", True, ""), ("=", False, "3 tenths vs 3 hundredths.")], "", "≠.", obj="O1"),
            mcq("m7u04s1r05", "Smallest first:", [("1.09, 1.9, 1.91", True, ""), ("1.9, 1.09, 1.91", False, ""), ("1.91, 1.9, 1.09", False, "")], "", "1.09, 1.9, 1.91.", obj="O1"),
            num("m7u04s1r06", "Which is largest: 0.4, 0.38, 0.409, 0.399?", 0.409, "", "0.409.", obj="O1"),
            mcq("m7u04s1r07", "Which is smallest?", [("−2.6", True, ""), ("−2.06", False, ""), ("−2.5", False, "")], "", "−2.6.", obj="O1"),
            num("m7u04s1r08", "Write a number with 2 decimal places between 3.4 and 3.5.", 3.45, "Any of 3.41 … 3.49.", "e.g. 3.45.", obj="O1", tol=0.045),
        ],
        "prac": [
            mcq("m7u04s1p01", "Masses: 1.25 kg, 1.2 kg, 1.205 kg, 1.52 kg. Which is heaviest?", [("1.52 kg", True, ""), ("1.25 kg", False, ""), ("1.205 kg", False, "")], "", "1.52 kg.", obj="O1"),
            mcq("m7u04s1p02", "Which is between 0.7 and 0.71?", [("0.705", True, ""), ("0.75", False, ""), ("0.07", False, ""), ("0.711", False, "")], "", "0.705.", obj="O1"),
            grid("m7u04s1p03", "True or false?", ["true", "false"], [("0.45 > 0.5", "false"), ("−1.2 < −1.02", "true"), ("3.10 = 3.1", "true"), ("0.08 > 0.1", "false")], "", "", obj="O1"),
            mcq("m7u04s1p04", "Largest first: −0.5, 0.05, −0.05, 0.5", [("0.5, 0.05, −0.05, −0.5", True, ""), ("0.5, 0.05, −0.5, −0.05", False, ""), ("−0.5, −0.05, 0.05, 0.5", False, "Smallest first.")], "", "", obj="O1"),
            explain("m7u04s1p05", "Jo says 2.15 > 2.5 because 15 is bigger than 5. Is she right? Explain.", [("no", ["\\bno\\b|wrong|not right|incorrect"]), ("compare tenths 1 < 5 / 2.15 < 2.50", ["tenth|2\\.50|1 ?< ?5"])],
                    2, "No. Compare tenths: 2.15 has 1 tenth and 2.5 has 5 tenths, so 2.15 < 2.5 (2.15 < 2.50).", "", obj="O1"),
            num("m7u04s1p06", "Using the digits 3, 0, 7 once each, what is the smallest number of the form ☐.☐☐ with a non-zero first digit?", 3.07, "", "3.07.", obj="O1"),
            mcq("m7u04s1p07", "Rain: Mon 2.4 mm, Tue 2.04 mm, Wed 2.44 mm, Thu 2.404 mm. Which day was wettest?", [("Wed", True, ""), ("Thu", False, ""), ("Mon", False, "")], "", "Wed.", obj="O1"),
            short("m7u04s1p08", "Fill in = or ≠: 6.200 ☐ 6.02", ["≠", "!=", "not equal"], "", "≠.", obj="O1"),
        ],
        "adv": [
            num("m7u04s1a01", "* Advanced. How many numbers with exactly 2 decimal places are greater than 4.9 and less than 5?", 9, "4.91 … 4.99", "9.", diff="H", obj="O1"),
            mcq("m7u04s1a02", "* Advanced. a = 0.3, b = 0.29, c = −0.31. Which is true?", [("c < b < a", True, ""), ("b < a < c", False, ""), ("c < a < b", False, "")], "", "−0.31 < 0.29 < 0.3.", diff="H", obj="O1"),
            explain("m7u04s1a03", "* Advanced. Is there a decimal between 0.99 and 1? Explain.", [("yes", ["yes"]), ("example e.g. 0.995", ["0\\.99\\d"])], 2, "Yes – e.g. 0.995, 0.999. There is always another decimal between two decimals.", "", diff="H", obj="O1"),
        ],
        "more": [
            mcq("m7u04s1m01", "Which sign? 0.6 ☐ 0.59", [(">", True, ""), ("<", False, "")], "", ">.", obj="O1"),
            mcq("m7u04s1m02", "Which sign? 9.009 ☐ 9.09", [("<", True, ""), (">", False, "")], "", "<.", obj="O1"),
            num("m7u04s1m03", "Smallest of 2.31, 2.13, 2.301, 2.103?", 2.103, "", "2.103.", obj="O1"),
            mcq("m7u04s1m04", "= or ≠? 0.40 ☐ 0.4", [("=", True, ""), ("≠", False, "")], "", "=.", obj="O1"),
            mcq("m7u04s1m05", "Which is larger: −3.1 or −3.01?", [("−3.01", True, ""), ("−3.1", False, "")], "", "−3.01.", obj="O1"),
            num("m7u04s1m06", "Largest of 0.08, 0.8, 0.088, 0.808?", 0.808, "", "0.808.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 4.2 Adding and subtracting decimals
# =====================================================================================================
NOTES[(4, "4.2")] = L(
    H("Shopping receipt",
      "Lena buys a book for **$7.85** and a pen for **$2.4**. She pays with a **$20** note.",
      "How much change should she get? Try it before you read on."),
    R("Column addition",
      "Line up ones under ones, tens under tens, and carry when a column adds to 10 or more.",
      qq=num("m7u04s2t01", "Work out 476 + 58.", 534, "Line up the ones.", "534.", errs=[(1056, "Line the 58 up under 76, not under 47.")])),
    I("Line up the decimal points",
      "When adding or subtracting decimals, write the numbers in columns with the **decimal points in a line**. Then every digit is under a digit with the same place value.",
      table=[["", "O", ".", "t", "h"], ["", "7", ".", "8", "5"], ["+", "2", ".", "4", "0"], ["", "1 0", ".", "2", "5"]],
      then=["Fill gaps with zeros (2.4 = 2.40). Then add as normal and put the decimal point in the answer straight below the others: 7.85 + 2.4 = **10.25**."]),
    I("Subtracting",
      "20 − 10.25: write 20 as 20.00 and subtract column by column, exchanging when needed: 20.00 − 10.25 = **9.75**.",
      "Lena's change is $9.75. Check by adding back: 9.75 + 10.25 = 20. ✓",
      "With negative numbers, use the integer rules: 4.2 − (−1.3) = 4.2 + 1.3 = 5.5 and −2.6 + 1.1 = −1.5."),
    Y("Add",
      num("m7u04s2t02", "Work out 12.6 + 3.85.", 16.45, "Write 12.6 as 12.60.", "12.60 + 3.85 = 16.45.", errs=[(4.71, "Line up the decimal points, not the right-hand digits."), (15.91, "Line up the points.")])),
    M("How do I add or subtract decimals?",
      "Estimate first by rounding.",
      "Write the numbers with the decimal points lined up; fill gaps with zeros.",
      "Add or subtract column by column from the right, carrying or exchanging.",
      "Put the decimal point in the answer under the others, then compare with your estimate."),
    W("Adding three decimals",
      "Work out 4.7 + 0.36 + 12.05.",
      [("Estimate: 5 + 0 + 12 = 17", ""), ("4.70 + 0.36 + 12.05", "line up the points"), ("hundredths: 0 + 6 + 5 = 11 → 1, carry 1", ""), ("= 17.11", "")],
      "17.11", check="Close to the estimate 17. ✓"),
    W("Subtracting with zeros",
      "Work out 8 − 2.374.",
      [("8.000 − 2.374", "write 8 with 3 decimal places"), ("exchange: 7 ones, 9 tenths, 9 hundredths, 10 thousandths", ""), ("= 5.626", "")],
      "5.626", check="5.626 + 2.374 = 8. ✓"),
    W("Negative decimals",
      "Work out −3.4 − 1.85.",
      [("Start at −3.4 and go down 1.85", "subtracting moves left"), ("3.40 + 1.85 = 5.25", "the distance from zero"), ("−5.25", "")],
      "−5.25", check="Estimate: −3 − 2 = −5. ✓"),
    W("A real problem",
      "A recipe needs 0.75 kg of flour. Ama has 2.1 kg. She uses the flour for the recipe twice. How much is left?",
      [("0.75 + 0.75 = 1.5 kg used", ""), ("2.10 − 1.50 = 0.6 kg", "")],
      "0.6 kg", check="1.5 + 0.6 = 2.1. ✓"),
    Y("Subtract",
      num("m7u04s2t03", "Work out 15 − 6.08.", 8.92, "15.00 − 6.08", "8.92.", errs=[(9.08, "Exchange carefully: 15.00 − 6.08."), (9.92, "Check the ones column after exchanging.")])),
    ER("Lining up the right-hand digits",
       "Work out 3.6 + 1.25.",
       ["  3.6", "+1.25", "= 1.61"],
       0,
       "The digits were lined up on the right, so 6 tenths was added to 5 hundredths. Line up the decimal points and fill in a zero.",
       [("3.60 + 1.25", ""), ("= 4.85", "")],
       "Find the first wrong line.", id="m7u04s2t04"),
    X("Not lining up the points",
      "Always line up the decimal points, never the last digits."),
    T("Estimate first",
      "7.85 + 2.4 ≈ 8 + 2 = 10. An answer like 8.09 or 31.8 is clearly wrong."),
    K("What to remember",
      "Line up the decimal points and fill gaps with zeros.",
      "Add or subtract as with whole numbers, carrying or exchanging.",
      "Use the integer rules for negative decimals.",
      "Estimate first and check by the inverse operation."),
    stops=[
        (0, num("m7u04s2k01", "Before you go on: how much change from $20 for $7.85 + $2.40?", 9.75, "First add, then subtract from 20.", "20 − 10.25 = 9.75.", errs=[(10.25, "That is the total spent."), (9.85, "7.85 + 2.40 = 10.25.")])),
        (4, num("m7u04s2k02", "Work out 0.9 + 0.35.", 1.25, "", "1.25.", errs=[(0.44, "Line up the points: 0.90 + 0.35.")])),
        (9, num("m7u04s2k03", "Work out 2.5 − (−0.7).", 3.2, "Subtracting a negative = adding.", "3.2.", errs=[(1.8, "Subtracting −0.7 is adding 0.7.")])),
        (14, num("m7u04s2k04", "Quick check: 10 − 0.01 = ?", 9.99, "", "9.99.", errs=[(9.9, "Take away 1 hundredth, not 1 tenth.")])),
    ],
    practice={
        "req": [
            num("m7u04s2r01", "Work out 5.4 + 2.3.", 7.7, "", "7.7.", obj="O2"),
            num("m7u04s2r02", "Work out 6.85 + 1.2.", 8.05, "", "8.05.", obj="O2"),
            num("m7u04s2r03", "Work out 9.6 − 4.25.", 5.35, "", "5.35.", obj="O2"),
            num("m7u04s2r04", "Work out 23 + 0.47.", 23.47, "", "23.47.", obj="O2"),
            num("m7u04s2r05", "Work out 7 − 3.62.", 3.38, "", "3.38.", obj="O2"),
            num("m7u04s2r06", "Work out −1.5 + 4.2.", 2.7, "", "2.7.", obj="O2"),
            num("m7u04s2r07", "Work out 3.1 − 5.6.", -2.5, "", "−2.5.", obj="O2"),
            num("m7u04s2r08", "A drink costs $1.35 and a sandwich $3.9. What is the total ($)?", 5.25, "", "$5.25.", obj="O2"),
        ],
        "prac": [
            num("m7u04s2p01", "Work out 14.08 + 6.9 + 0.125.", 21.105, "", "21.105.", obj="O2"),
            num("m7u04s2p02", "Work out 100 − 37.46.", 62.54, "", "62.54.", obj="O2"),
            num("m7u04s2p03", "Work out −2.75 − 1.4.", -4.15, "", "−4.15.", obj="O2"),
            num("m7u04s2p04", "Work out 0.6 − (−2.35).", 2.95, "", "2.95.", obj="O2"),
            num("m7u04s2p05", "A 2 m ribbon has 0.65 m and 0.8 m cut off. How much is left (m)?", 0.55, "", "0.55 m.", obj="O2", skill="Problem solving"),
            num("m7u04s2p06", "The temperature was −1.8 °C and rose by 4.5 degrees. What is it now (°C)?", 2.7, "", "2.7 °C.", obj="O2"),
            num("m7u04s2p07", "Find the missing number: 4.37 + ☐ = 10.", 5.63, "10 − 4.37.", "5.63.", obj="O2"),
            explain("m7u04s2p08", "Sam works out 6 − 1.4 = 5.4. Explain the mistake and give the right answer.", [("he took 1.4 as 1 and 0.4 added / didn't exchange", ["exchange|6\\.0|borrow|took away 1|0\\.4"]), ("answer 4.6", ["4\\.6"])],
                    2, "6 − 1.4: write 6.0 − 1.4 = 4.6. Sam only subtracted the 1 and then wrote the .4 back on.", "", obj="O2"),
        ],
        "adv": [
            num("m7u04s2a01", "* Advanced. Three numbers add to 10. Two of them are 3.47 and 2.6. What is the third?", 3.93, "", "10 − 6.07 = 3.93.", diff="H", obj="O2"),
            num("m7u04s2a02", "* Advanced. In a magic square each row adds to 4.5. A row has 1.25 and 2.08. Find the third number.", 1.17, "", "4.5 − 3.33 = 1.17.", diff="H", obj="O2"),
            num("m7u04s2a03", "* Advanced. Work out −0.25 − 0.75 − (−1.5).", 0.5, "", "−1 + 1.5 = 0.5.", diff="H", obj="O2"),
        ],
        "more": [
            num("m7u04s2m01", "Work out 3.7 + 4.6.", 8.3, "", "8.3.", obj="O2"),
            num("m7u04s2m02", "Work out 12.5 − 0.75.", 11.75, "", "11.75.", obj="O2"),
            num("m7u04s2m03", "Work out 0.08 + 0.4.", 0.48, "", "0.48.", obj="O2"),
            num("m7u04s2m04", "Work out 5 − 0.36.", 4.64, "", "4.64.", obj="O2"),
            num("m7u04s2m05", "Work out −4.2 + 1.9.", -2.3, "", "−2.3.", obj="O2"),
            num("m7u04s2m06", "Work out 2.3 − (−0.45).", 2.75, "", "2.75.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 4.3 Multiplying decimals
# =====================================================================================================
NOTES[(4, "4.3")] = L(
    H("Petrol",
      "Petrol costs **$1.36 per litre**. A car's tank takes **42 litres**.",
      "Roughly how much does a full tank cost? Can you work it out exactly? Try it before you read on."),
    R("Multiplying by 10, 100",
      "Multiplying by 10 moves each digit one place left: 0.03 × 10 = 0.3.",
      qq=num("m7u04s3t01", "Work out 136 × 42.", 5712, "Long multiplication: 136 × 40 + 136 × 2.", "5440 + 272 = 5712.", errs=[(816, "Multiply by 40 as well as 2.")])),
    I("Ignore the point, then put it back",
      "To multiply a decimal by a whole number:",
      table=[["Step", "1.36 × 42"], ["1. Multiply without the point", "136 × 42 = 5712"], ["2. Count decimal places in the question", "1.36 has 2"], ["3. Give the answer the same number", "57.12"]],
      then=["Why does this work? 1.36 = 136 ÷ 100, so 1.36 × 42 = 136 × 42 ÷ 100 = 5712 ÷ 100 = 57.12.",
            "A full tank costs **$57.12**. Estimate check: 1.4 × 40 = 56. ✓"]),
    I("Decimal × decimal",
      "The same idea works with two decimals: count the decimal places in **both** numbers.",
      "0.3 × 0.2: 3 × 2 = 6, and tenths × tenths make hundredths: 6 hundredths. That is 1 + 1 = 2 decimal places → **0.06**.",
      "Notice: multiplying a positive number by a number between 0 and 1 makes it **smaller**."),
    Y("Mental multiplying",
      num("m7u04s3t02", "Work out 0.004 × 7.", 0.028, "4 × 7 = 28, then 3 decimal places.", "0.028.", errs=[(0.28, "0.004 has 3 decimal places, so the answer needs 3."), (0.0028, "Only 3 decimal places in total.")])),
    M("How do I multiply decimals?",
      "Estimate by rounding.",
      "Multiply the numbers as if there were no decimal points.",
      "Count the total number of decimal places in the question.",
      "Put the decimal point so the answer has that many decimal places; compare with the estimate."),
    W("A whole number and a decimal",
      "Work out 50 × 0.07.",
      [("5 × 7 = 35, so 50 × 7 = 350", ""), ("0.07 has 2 decimal places", ""), ("350 → 3.50 = 3.5", "move the point 2 places")],
      "3.5", check="0.07 is about 7 hundredths; 50 lots of 7 cents is $3.50. ✓"),
    W("Written method",
      "Work out 23.8 × 6.",
      [("Estimate: 24 × 6 = 144", ""), ("238 × 6 = 1428", "200 × 6 + 30 × 6 + 8 × 6 = 1200 + 180 + 48"), ("1 decimal place → 142.8", "")],
      "142.8", check="Close to 144. ✓"),
    W("Two decimals",
      "Work out 1.5 × 0.4.",
      [("15 × 4 = 60", ""), ("1 + 1 = 2 decimal places", ""), ("0.60 = 0.6", "")],
      "0.6", check="Half of 1.2 … 1.5 × 0.4 is less than 1.5 because 0.4 < 1. ✓"),
    W("A real problem",
      "Fabric costs $4.65 per metre. How much do 3.2 m cost?",
      [("Estimate: 5 × 3 = 15", ""), ("465 × 32 = 14 880", "465 × 30 + 465 × 2 = 13 950 + 930"), ("2 + 1 = 3 decimal places → 14.880", ""), ("$14.88", "money to 2 d.p.")],
      "$14.88", check="Close to 15. ✓"),
    Y("Multiply",
      num("m7u04s3t03", "Work out 3.4 × 0.6.", 2.04, "34 × 6 = 204; 2 decimal places.", "2.04.", errs=[(20.4, "Count the decimal places in both numbers: 1 + 1 = 2."), (0.204, "Only 2 decimal places.")])),
    ER("Counting the decimal places",
       "Work out 0.2 × 0.3.",
       ["2 × 3 = 6", "0.2 × 0.3 = 0.6"],
       1,
       "There are 1 + 1 = 2 decimal places in the question, so the answer needs 2: 0.06. Also, 0.2 of 0.3 must be less than 0.3.",
       [("2 decimal places in total", ""), ("0.2 × 0.3 = 0.06", "")],
       "Find the first wrong line.", id="m7u04s3t04"),
    X("Multiplying always makes bigger",
      "Not with decimals: × 0.5 halves a number. 8 × 0.5 = 4."),
    T("Trailing zeros",
      "Count decimal places in the question BEFORE removing zeros at the end of the answer: 1.5 × 0.4 = 0.60 = 0.6."),
    K("What to remember",
      "Multiply without the points, then count the decimal places in the question.",
      "The answer has the same total number of decimal places.",
      "Multiplying a positive number by a number between 0 and 1 makes it smaller.",
      "Always estimate to check where the point goes."),
    stops=[
        (0, num("m7u04s3k01", "Before you go on: estimate the cost of 42 litres at $1.36 by working out 40 × 1.4.", 56, "Work out 4 × 14 instead. One number is 10 times smaller, the other 10 times bigger, so the answer is the same.", "56.", errs=[(5.6, "1.4 is more than 1, so 40 × 1.4 is bigger than 40. Where does the decimal point go?"), (560, "1.4 is less than 2: 40 × 1.4 < 80.")])),
        (4, num("m7u04s3k02", "Work out 2.7 × 3.", 8.1, "", "8.1.", errs=[(81, "Put back 1 decimal place.")])),
        (9, num("m7u04s3k03", "Work out 0.9 × 0.9.", 0.81, "", "0.81.", errs=[(8.1, "2 decimal places in total.")])),
        (14, mcq("m7u04s3k04", "Quick check: which answer is smaller than 12?", [("12 × 0.8", True, "0.8 < 1."), ("12 × 1.8", False, ""), ("12 × 8", False, "")], "", "12 × 0.8 = 9.6.")),
    ],
    practice={
        "req": [
            num("m7u04s3r01", "Work out 0.6 × 4.", 2.4, "", "2.4.", obj="O3"),
            num("m7u04s3r02", "Work out 0.05 × 9.", 0.45, "", "0.45.", obj="O3"),
            num("m7u04s3r03", "Work out 1.8 × 5.", 9, "", "9.", obj="O3"),
            num("m7u04s3r04", "Work out 40 × 0.3.", 12, "", "12.", obj="O3"),
            num("m7u04s3r05", "Work out 6.25 × 4.", 25, "", "25.", obj="O3"),
            num("m7u04s3r06", "Work out 0.7 × 0.8.", 0.56, "", "0.56.", obj="O3"),
            num("m7u04s3r07", "Work out 14.3 × 7.", 100.1, "", "100.1.", obj="O3"),
            num("m7u04s3r08", "Apples are $0.35 each. How much do 12 cost ($)?", 4.2, "", "$4.20.", obj="O3"),
        ],
        "prac": [
            num("m7u04s3p01", "Work out 2.09 × 13.", 27.17, "", "27.17.", obj="O3"),
            num("m7u04s3p02", "Work out 0.12 × 0.5.", 0.06, "", "0.060 = 0.06.", obj="O3"),
            num("m7u04s3p03", "Work out 3.6 × 2.5.", 9, "36 × 25 = 900.", "9.00 = 9.", obj="O3"),
            num("m7u04s3p04", "A rectangle is 4.2 m by 3.5 m. Find its area (m²).", 14.7, "", "14.7 m².", obj="O3"),
            num("m7u04s3p05", "Given 47 × 38 = 1786, work out 4.7 × 3.8.", 17.86, "", "17.86.", obj="O3"),
            num("m7u04s3p06", "Given 47 × 38 = 1786, work out 0.47 × 380.", 178.6, "", "178.6.", obj="O3"),
            mcq("m7u04s3p07", "Which is the best estimate of 9.87 × 3.1?", [("30", True, "10 × 3."), ("3", False, ""), ("300", False, "")], "", "30.", obj="O3"),
            explain("m7u04s3p08", "Kai says 'multiplying always makes a number bigger'. Give a counter-example.", [("× number less than 1 / decimal", ["0\\.\\d|less than 1|half"]), ("result smaller", ["smaller|less|\\d"])],
                    2, "6 × 0.5 = 3, which is smaller than 6. Multiplying by a number between 0 and 1 makes it smaller.", "", obj="O3"),
        ],
        "adv": [
            num("m7u04s3a01", "* Advanced. Work out 0.3³ (0.3 × 0.3 × 0.3).", 0.027, "", "0.027.", diff="H", obj="O3"),
            num("m7u04s3a02", "* Advanced. A phone plan costs $0.08 per minute. Ben talks for 2.5 hours. How much does it cost ($)?", 12, "150 minutes.", "150 × 0.08 = 12.", diff="H", obj="O3"),
            num("m7u04s3a03", "* Advanced. 0.4 × ☐ = 0.12. Find the missing number.", 0.3, "", "0.3.", diff="H", obj="O3"),
        ],
        "more": [
            num("m7u04s3m01", "Work out 0.9 × 3.", 2.7, "", "2.7.", obj="O3"),
            num("m7u04s3m02", "Work out 0.08 × 6.", 0.48, "", "0.48.", obj="O3"),
            num("m7u04s3m03", "Work out 2.4 × 5.", 12, "", "12.", obj="O3"),
            num("m7u04s3m04", "Work out 70 × 0.04.", 2.8, "", "2.8.", obj="O3"),
            num("m7u04s3m05", "Work out 0.6 × 0.6.", 0.36, "", "0.36.", obj="O3"),
            num("m7u04s3m06", "Work out 5.3 × 8.", 42.4, "", "42.4.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 4.4 Dividing decimals
# =====================================================================================================
NOTES[(4, "4.4")] = L(
    H("Sharing the bill",
      "Six friends share a pizza bill of **$38.70** equally.",
      "How much does each pay? Try it before you read on."),
    R("Short division",
      "To work out 774 ÷ 6: 7 ÷ 6 = 1 r 1, 17 ÷ 6 = 2 r 5, 54 ÷ 6 = 9 → 129.",
      qq=num("m7u04s4t01", "Work out 936 ÷ 4.", 234, "9 ÷ 4 = 2 r 1, 13 ÷ 4 = 3 r 1, 16 ÷ 4 = 4.", "234.", errs=[(232, "Carry the remainders.")])),
    I("Keep the point in line",
      "To divide a decimal by a whole number, use short division and write the decimal point in the answer **directly above** the point in the question.",
      table=[["Step", "38.70 ÷ 6"], ["3 ÷ 6", "0 r 3 → carry 3"], ["38 ÷ 6", "6 r 2 → write 6, carry 2"], ["point", "write the point above the point"], ["27 ÷ 6", "4 r 3 → write 4, carry 3"], ["30 ÷ 6", "5 → write 5"]],
      then=["38.70 ÷ 6 = **6.45**. Each friend pays $6.45. Check: 6.45 × 6 = 38.70. ✓"]),
    I("When it doesn't divide exactly",
      "If there is a remainder at the end, write extra zeros after the decimal point and keep dividing: 7.3 ÷ 4 → 7.300 ÷ 4 = **1.825**.",
      "Dividing by a two-digit number works the same way; use multiples of the divisor to help: for ÷ 15, list 15, 30, 45, 60 …"),
    Y("Divide",
      num("m7u04s4t02", "Work out 9.36 ÷ 3.", 3.12, "Divide each digit; keep the point in line.", "3.12.", errs=[(312, "Put the decimal point above the point."), (31.2, "Line up the decimal point.")])),
    M("How do I divide a decimal by a whole number?",
      "Estimate first.",
      "Set out short division; write the point in the answer above the point in the question.",
      "Divide digit by digit, carrying remainders.",
      "If there is a remainder at the end, add zeros and continue. Check by multiplying back."),
    W("Simple division",
      "Work out 14.56 ÷ 4.",
      [("Estimate: 16 ÷ 4 = 4", ""), ("14 ÷ 4 = 3 r 2", "write 3, then the point"), ("25 ÷ 4 = 6 r 1", ""), ("16 ÷ 4 = 4", ""), ("3.64", "")],
      "3.64", check="3.64 × 4 = 14.56. ✓"),
    W("Adding zeros",
      "Work out 5.1 ÷ 4.",
      [("5 ÷ 4 = 1 r 1", ""), ("11 ÷ 4 = 2 r 3", "after the point"), ("30 ÷ 4 = 7 r 2", "add a zero: 5.10"), ("20 ÷ 4 = 5", "add another zero: 5.100"), ("1.275", "")],
      "1.275", check="1.275 × 4 = 5.1. ✓"),
    W("A two-digit divisor",
      "Work out 52.8 ÷ 16.",
      [("Estimate: 48 ÷ 16 = 3", ""), ("52 ÷ 16 = 3 r 4", "16 × 3 = 48"), ("48 ÷ 16 = 3", "after the point: bring down 8"), ("3.3", "")],
      "3.3", check="3.3 × 16 = 52.8. ✓"),
    W("A real problem",
      "A 2.85 m plank is cut into 5 equal pieces. How long is each piece, in cm?",
      [("2.85 ÷ 5 = 0.57 m", "2 ÷ 5 = 0 r 2, 28 ÷ 5 = 5 r 3, 35 ÷ 5 = 7"), ("0.57 m = 57 cm", "× 100")],
      "57 cm", check="5 × 57 = 285 cm = 2.85 m. ✓"),
    Y("Divide with zeros",
      num("m7u04s4t03", "Work out 2.6 ÷ 8.", 0.325, "Add zeros: 2.600 ÷ 8.", "0.325.", errs=[(3.25, "8 doesn't go into 2: the answer starts 0.")])),
    ER("Dropping the point",
       "Work out 7.2 ÷ 3.",
       ["7 ÷ 3 = 2 r 1", "12 ÷ 3 = 4", "Answer: 24"],
       2,
       "The point was forgotten. It goes in the answer straight above the point in 7.2: 2.4. The estimate 7 ÷ 3 ≈ 2 shows 24 is far too big.",
       [("Answer: 2.4", ""), ("Check: 2.4 × 3 = 7.2 ✓", "")],
       "Find the first wrong line.", id="m7u04s4t04"),
    X("Stopping with a remainder",
      "With decimals, don't write 'r'. Add zeros and keep dividing."),
    T("Check by multiplying",
      "Division and multiplication are inverses: answer × divisor should give the number you started with."),
    K("What to remember",
      "Put the point in the answer above the point in the question.",
      "Divide digit by digit, carrying remainders.",
      "Add zeros after the point to keep dividing.",
      "Estimate first; check by multiplying."),
    stops=[
        (0, num("m7u04s4k01", "Before you go on: $38.70 shared by 6. How much each ($)?", 6.45, "38 ÷ 6 = 6 r 2 …", "6.45.", errs=[(64.5, "Keep the point: the answer is about 6.")])),
        (4, num("m7u04s4k02", "Work out 8.4 ÷ 2.", 4.2, "", "4.2.")),
        (9, num("m7u04s4k03", "Work out 3 ÷ 8.", 0.375, "Write 3 as 3.000.", "0.375.", errs=[(2.67, "That is 8 ÷ 3.")])),
        (14, num("m7u04s4k04", "Quick check: 0.9 ÷ 3 = ?", 0.3, "", "0.3.", errs=[(3, "The answer is less than 0.9.")])),
    ],
    practice={
        "req": [
            num("m7u04s4r01", "Work out 6.8 ÷ 2.", 3.4, "", "3.4.", obj="O4"),
            num("m7u04s4r02", "Work out 12.6 ÷ 3.", 4.2, "", "4.2.", obj="O4"),
            num("m7u04s4r03", "Work out 0.45 ÷ 5.", 0.09, "", "0.09.", obj="O4"),
            num("m7u04s4r04", "Work out 17.5 ÷ 7.", 2.5, "", "2.5.", obj="O4"),
            num("m7u04s4r05", "Work out 4.2 ÷ 8.", 0.525, "", "0.525.", obj="O4"),
            num("m7u04s4r06", "Work out 31.5 ÷ 9.", 3.5, "", "3.5.", obj="O4"),
            num("m7u04s4r07", "Work out 1 ÷ 4.", 0.25, "", "0.25.", obj="O4"),
            num("m7u04s4r08", "Four books cost $27.80. What is the mean price of a book ($)?", 6.95, "", "$6.95.", obj="O4"),
        ],
        "prac": [
            num("m7u04s4p01", "Work out 45.6 ÷ 12.", 3.8, "", "3.8.", obj="O4"),
            num("m7u04s4p02", "Work out 7.02 ÷ 6.", 1.17, "", "1.17.", obj="O4"),
            num("m7u04s4p03", "Work out 9.1 ÷ 14.", 0.65, "", "0.65.", obj="O4"),
            num("m7u04s4p04", "A 1.5 litre bottle fills 6 equal glasses. How much in each glass (litres)?", 0.25, "", "0.25 l.", obj="O4"),
            num("m7u04s4p05", "The perimeter of a regular pentagon is 23.5 cm. How long is each side (cm)?", 4.7, "", "4.7 cm.", obj="O4"),
            num("m7u04s4p06", "Work out 11 ÷ 8.", 1.375, "", "1.375.", obj="O4"),
            num("m7u04s4p07", "Fill the gap: ☐ ÷ 7 = 0.8.", 5.6, "Inverse: 0.8 × 7.", "5.6.", obj="O4"),
            explain("m7u04s4p08", "Ria works out 8.4 ÷ 4 = 21. How can she tell from an estimate that this is wrong?", [("estimate about 2", ["\\b2\\b|8 ÷ 4|two"]), ("21 too big / point missing", ["too big|point|2\\.1"])],
                    2, "8 ÷ 4 = 2, so the answer should be about 2; 21 is ten times too big. The answer is 2.1.", "", obj="O4"),
        ],
        "adv": [
            num("m7u04s4a01", "* Advanced. 5 identical pens and a $2.40 ruler cost $9.15 altogether. How much is one pen ($)?", 1.35, "9.15 − 2.40, then ÷ 5.", "6.75 ÷ 5 = 1.35.", diff="H", obj="O4"),
            num("m7u04s4a02", "* Advanced. Work out 67.2 ÷ 24.", 2.8, "", "2.8.", diff="H", obj="O4"),
            num("m7u04s4a03", "* Advanced. The mean of 4 numbers is 3.65. Three of them are 2.1, 4.5 and 3.8. Find the fourth.", 4.2, "Total = 4 × 3.65.", "14.6 − 10.4 = 4.2.", diff="VH", obj="O4"),
        ],
        "more": [
            num("m7u04s4m01", "Work out 9.6 ÷ 3.", 3.2, "", "3.2.", obj="O4"),
            num("m7u04s4m02", "Work out 0.84 ÷ 4.", 0.21, "", "0.21.", obj="O4"),
            num("m7u04s4m03", "Work out 22.5 ÷ 5.", 4.5, "", "4.5.", obj="O4"),
            num("m7u04s4m04", "Work out 5.4 ÷ 6.", 0.9, "", "0.9.", obj="O4"),
            num("m7u04s4m05", "Work out 3.5 ÷ 4.", 0.875, "", "0.875.", obj="O4"),
            num("m7u04s4m06", "Work out 1.08 ÷ 9.", 0.12, "", "0.12.", obj="O4"),
        ],
    },
)

# =====================================================================================================
# 4.5 Making decimal calculations easier
# =====================================================================================================
NOTES[(4, "4.5")] = L(
    H("Mental shortcut",
      "A market seller sells **9 boxes** of mangoes at **$6.80** each.",
      "Can you work out the total in your head, without written multiplication? Try it before you read on."),
    R("Laws of arithmetic",
      "You can multiply in any order (3 × 7 = 7 × 3), group in any way ((2 × 5) × 9 = 2 × (5 × 9)) and split a number: 6 × 14 = 6 × 10 + 6 × 4.",
      qq=num("m7u04s5t01", "Work out 25 × 7 × 4 in your head.", 700, "Do 25 × 4 first.", "100 × 7 = 700.")),
    I("Use a nearby round number (compensation)",
      "9 × 6.80 is just one less than 10 × 6.80:",
      table=[["", "Working"], ["10 boxes", "10 × 6.80 = 68.00"], ["take off one box", "68.00 − 6.80 = 61.20"]],
      then=["So 9 boxes cost **$61.20**. In symbols: 9 × 6.8 = (10 − 1) × 6.8 = 68 − 6.8 = 61.2.",
            "Similarly 4.99 × 7 = 5 × 7 − 0.01 × 7 = 35 − 0.07 = 34.93."]),
    I("Use place value and factors",
      "**Decimals as divisions**: 0.06 = 6 ÷ 100, so 0.06 × 3500 = 6 × 3500 ÷ 100 = 6 × 35 = 210.",
      "**Split the divisor**: ÷ 40 is ÷ 4 then ÷ 10. 13.6 ÷ 40 = 3.4 ÷ 10 = 0.34.",
      "**Split a number**: 3.2 × 15 = 3.2 × 10 + 3.2 × 5 = 32 + 16 = 48.",
      "**Re-order**: 0.5 × 7.3 × 20 = (0.5 × 20) × 7.3 = 10 × 7.3 = 73."),
    Y("Compensation",
      num("m7u04s5t02", "Work out 19 × 2.5 by doing 20 × 2.5 first.", 47.5, "20 × 2.5 = 50; take off one 2.5.", "50 − 2.5 = 47.5.", errs=[(49, "Subtract one lot of 2.5, not 1.")])),
    M("How do I make a decimal calculation easier?",
      "Look at the numbers: is one close to a round number? Is there a pair that makes 1, 10 or 100?",
      "Choose a strategy: compensate, split, re-order, or write the decimal as a division.",
      "Write the steps so they can be checked.",
      "Check the answer with an estimate."),
    W("Re-ordering",
      "Work out 0.25 × 9.7 × 4.",
      [("0.25 × 4 = 1", "re-order: do the easy pair first"), ("1 × 9.7 = 9.7", "")],
      "9.7"),
    W("A decimal as a division",
      "Work out 0.08 × 450.",
      [("0.08 = 8 ÷ 100", ""), ("8 × 450 = 3600", ""), ("3600 ÷ 100 = 36", "")],
      "36", check="0.08 is about a tenth; a tenth of 450 is 45, so 36 is sensible. ✓"),
    W("Splitting the divisor",
      "Work out 7.2 ÷ 30.",
      [("÷ 30 = ÷ 3 then ÷ 10", ""), ("7.2 ÷ 3 = 2.4", ""), ("2.4 ÷ 10 = 0.24", "")],
      "0.24", check="0.24 × 30 = 7.2. ✓"),
    W("Compensation with money",
      "A ticket costs $11.95. How much do 6 tickets cost?",
      [("6 × 12 = 72", "round up to $12"), ("6 × 0.05 = 0.30", "the extra 5 cents on each"), ("72 − 0.30 = 71.70", "")],
      "$71.70"),
    Y("Choose a method",
      num("m7u04s5t03", "Work out 2.4 × 25 by splitting 25 into 4 × … or by another easy method.", 60, "2.4 × 100 ÷ 4.", "240 ÷ 4 = 60.", errs=[(6, "2.4 × 25 is more than 25.")])),
    ER("Compensating the wrong way",
       "Work out 9 × 3.4 using 10 × 3.4.",
       ["10 × 3.4 = 34", "9 is one less than 10, so subtract 1", "34 − 1 = 33"],
       1,
       "9 × 3.4 is ONE LOT OF 3.4 less than 10 × 3.4, not 1 less. Subtract 3.4.",
       [("34 − 3.4 = 30.6", "")],
       "Find the first wrong line.", id="m7u04s5t04"),
    X("Subtracting 1 instead of one lot",
      "When you round a multiplier, take off one lot of the OTHER number: 9 × 3.4 = 34 − 3.4."),
    T("Look for pairs",
      "Spot pairs that make round numbers: 0.5 × 2 = 1, 0.25 × 4 = 1, 0.2 × 5 = 1, 2.5 × 4 = 10."),
    K("What to remember",
      "Compensation: round, calculate, then adjust (9 × a = 10 × a − a).",
      "Split numbers or divisors: ÷ 40 = ÷ 4 ÷ 10.",
      "Re-order to use easy pairs like 0.25 × 4 = 1.",
      "A decimal is a division: 0.06 = 6 ÷ 100."),
    stops=[
        (0, num("m7u04s5k01", "Before you go on: 9 boxes at $6.80 each. Total ($)?", 61.2, "10 boxes, then take one away.", "68 − 6.80 = 61.20.", errs=[(67, "Take off one box ($6.80), not $1.")])),
        (4, num("m7u04s5k02", "Work out 0.5 × 4.6 × 2.", 4.6, "0.5 × 2 = 1.", "4.6.")),
        (9, num("m7u04s5k03", "Work out 8.4 ÷ 20.", 0.42, "÷ 2 then ÷ 10.", "0.42.", errs=[(4.2, "Then divide by 10.")])),
        (14, num("m7u04s5k04", "Quick check: 99 × 0.3 = ?", 29.7, "100 × 0.3 − 0.3.", "30 − 0.3 = 29.7.")),
    ],
    practice={
        "req": [
            num("m7u04s5r01", "Work out 9 × 1.5.", 13.5, "10 × 1.5 − 1.5", "13.5.", obj="O5"),
            num("m7u04s5r02", "Work out 0.2 × 8.3 × 5.", 8.3, "", "8.3.", obj="O5"),
            num("m7u04s5r03", "Work out 0.03 × 600.", 18, "", "18.", obj="O5"),
            num("m7u04s5r04", "Work out 6.4 ÷ 20.", 0.32, "", "0.32.", obj="O5"),
            num("m7u04s5r05", "Work out 1.99 × 4.", 7.96, "", "8 − 0.04 = 7.96.", obj="O5"),
            num("m7u04s5r06", "Work out 4.5 × 12.", 54, "4.5 × 10 + 4.5 × 2", "54.", obj="O5"),
            num("m7u04s5r07", "Work out 0.25 × 36.", 9, "A quarter of 36.", "9.", obj="O5"),
            num("m7u04s5r08", "Work out 15.6 ÷ 30.", 0.52, "", "0.52.", obj="O5"),
        ],
        "prac": [
            num("m7u04s5p01", "Work out 19 × 0.6.", 11.4, "", "12 − 0.6 = 11.4.", obj="O5"),
            num("m7u04s5p02", "Work out 0.004 × 2500.", 10, "", "10.", obj="O5"),
            num("m7u04s5p03", "Work out 2.5 × 3.7 × 4.", 37, "", "10 × 3.7 = 37.", obj="O5"),
            num("m7u04s5p04", "Work out 18.9 ÷ 90.", 0.21, "", "0.21.", obj="O5"),
            num("m7u04s5p05", "A café sells 21 coffees at $2.95. What is the total ($)?", 61.95, "21 × 3 − 21 × 0.05.", "63 − 1.05 = 61.95.", obj="O5", skill="Problem solving"),
            mcq("m7u04s5p06", "Which is the easiest way to work out 3.6 × 5?", [("3.6 × 10 ÷ 2", True, "36 ÷ 2 = 18."), ("3 × 5 + 6 × 5", False, "That splits 3.6 wrongly."), ("3.6 + 5", False, "")], "", "18.", obj="O5"),
            explain("m7u04s5p07", "Explain an easy way to work out 0.5 × 68.4.", [("half / ÷ 2", ["half|÷ ?2|divide by 2"]), ("34.2", ["34\\.2"])], 2, "× 0.5 is the same as halving: 68.4 ÷ 2 = 34.2.", "", obj="O5"),
            num("m7u04s5p08", "Work out 7 × 3.98.", 27.86, "", "28 − 0.14 = 27.86.", obj="O5"),
        ],
        "adv": [
            num("m7u04s5a01", "* Advanced. Work out 1.25 × 2.4 × 8 ÷ 0.5.", 48, "1.25 × 8 = 10.", "10 × 2.4 = 24; ÷ 0.5 = × 2 = 48.", diff="VH", obj="O5"),
            num("m7u04s5a02", "* Advanced. Work out 4.7 × 6 + 4.7 × 4.", 47, "Take out 4.7.", "4.7 × 10 = 47.", diff="H", obj="O5"),
            num("m7u04s5a03", "* Advanced. Work out 3.3 × 101.", 333.3, "", "330 + 3.3 = 333.3.", diff="H", obj="O5"),
        ],
        "more": [
            num("m7u04s5m01", "Work out 9 × 4.2.", 37.8, "", "37.8.", obj="O5"),
            num("m7u04s5m02", "Work out 0.5 × 7.8 × 2.", 7.8, "", "7.8.", obj="O5"),
            num("m7u04s5m03", "Work out 0.07 × 300.", 21, "", "21.", obj="O5"),
            num("m7u04s5m04", "Work out 9.6 ÷ 40.", 0.24, "", "0.24.", obj="O5"),
            num("m7u04s5m05", "Work out 2.99 × 3.", 8.97, "", "8.97.", obj="O5"),
            num("m7u04s5m06", "Work out 0.25 × 4.4 × 4.", 4.4, "", "4.4.", obj="O5"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): place-value charts to line up decimals (compare, add, subtract), area models
# that split a decimal into its whole and decimal parts for multiplying, bar models for sharing (dividing).
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, pv_fig, steps
_D = r"(\d+(?:\.\d+)?)"
BAR = lambda segs, total=None: {"kind": "bars", "rows": [dict({"segs": [{"t": t, "w": w} for t, w in segs]}, **({"total": total} if total else {}))]}


def _rows(nums, labels, text):
    """place-value chart with one row per number (decimal points lined up) and, if text says so, an empty answer row"""
    from decimal import Decimal
    big = max(nums, key=lambda v: (len(str(Decimal(v).normalize()).split(".")[0]), 0))
    w = pv_fig(big, min(nums, key=lambda v: -len(v.partition(".")[2])), text, "none")
    for v in nums:   # widen the chart until every number fits
        g = pv_fig(v, v, text, "none")
        if len(g["cols"]) > len(w["cols"]) or set(g["cols"]) - set(w["cols"]):
            cols = [c for c in ["TTh", "Th", "H", "T", "O", ".", "t", "h", "th", "tth", "hth", "mth"] if c in set(w["cols"]) | set(g["cols"])]; w = dict(w, cols=cols)
    def row(v):
        if v is None: return ["." if c == "." else "" for c in w["cols"]]
        h = pv_fig(v, v, text, "none"); m = dict(zip(h["cols"], h["rows"][0])); return ["." if c == "." else m.get(c, "") for c in w["cols"]]
    return dict(w, rows=[row(v) for v in nums] + ([row(None)] if "answer" in labels else []), labels=labels)


def _area(a, b):
    """a × b with the decimal factor split into whole and decimal parts (area model)"""
    from decimal import Decimal
    A, B = Decimal(a), Decimal(b)
    dec, other = (A, b) if A != A.to_integral() else (B, a)
    if dec == dec.to_integral(): return None
    whole, frac = int(dec), dec - int(dec)
    top = [str(whole), format(frac.normalize(), "f")] if whole else [format(dec.normalize(), "f")]
    return {"kind": "areamodel", "side": [other], "top": top, "tw": [max(1, whole) * 2, 1] if whole else [1]}


def _pic(q):
    p = q["prompt"]
    m = _re.match(rf"^Work out {_D} ([+−]) {_D}\.$", p)
    if m: return _rows([m[1], m[3]], [m[1], f"{m[2]} {m[3]}", "answer"], "Line up the decimal points"), p
    m = _re.match(rf"^Work out {_D} × {_D}\.$", p)
    if m:
        f = _area(m[1], m[2])
        if f: return f, p.replace("Work out", "Use the area model: find each part, then add. Work out", 1)
    m = _re.match(rf"^Work out {_D} ÷ (\d+)\.$", p)
    if m and int(m[2]) <= 12: return BAR([("?", 1)] * int(m[2]), m[1]), p.replace("Work out", "Share equally into the parts of the bar. Work out", 1)
    m = _re.match(rf"^(?:Which sign\?|= or ≠\?) {_D} ☐ {_D}$", p)
    if m: return _rows([m[1], m[2]], [m[1], m[2]], "Compare the digits column by column")
    m = _re.match(rf"^(?:Smallest|Largest) of {_D}, {_D}, {_D}, {_D}\?$", p) or _re.match(rf"^Which is largest: {_D}, {_D}, {_D}, {_D}\?$", p)
    if m: return _rows(list(m.groups()), list(m.groups()), "Compare the digits column by column")
    return None


add_figs(NOTES, {
    "m7u04s1p01": _rows(["1.25", "1.2", "1.205", "1.52"], ["1.25 kg", "1.2 kg", "1.205 kg", "1.52 kg"], "Compare column by column"),
    "m7u04s1p07": {"kind": "barchart", "labels": ["Mon", "Tue", "Wed", "Thu"], "values": [2.4, 2.04, 2.44, 2.404], "ylabel": "Rain (mm)", "ymax": 3, "step": 0.5},
    "m7u04s1p05": _rows(["2.15", "2.5"], ["2.15", "2.5"], "Compare the tenths first"),
    "m7u04s1p08": _rows(["6.200", "6.02"], ["6.200", "6.02"], "Compare column by column"),
    "m7u04s2r08": BAR([("$1.35", 1.35), ("$3.90", 3.9)], "total"),
    "m7u04s2p05": BAR([("0.65", 0.65), ("0.8", 0.8), ("left", 0.55)], "2 m"),
    "m7u04s2p06": {"kind": "thermometer", "min": -5, "max": 5, "value": -1.8, "minor": 0.5, "major": 1},
    "m7u04s2p07": BAR([("4.37", 4.37), ("☐", 5.63)], "10"),
    "m7u04s2p08": _rows(["6.0", "1.4"], ["6", "− 1.4", "answer"], "Write 6 as 6.0 and line up the points"),
    "m7u04s2a01": BAR([("3.47", 3.47), ("2.6", 2.6), ("?", 3.93)], "10"),
    "m7u04s2a02": BAR([("1.25", 1.25), ("2.08", 2.08), ("?", 1.17)], "4.5"),
    "m7u04s3r08": BAR([("$0.35", 1)] * 12, "12 apples"),
    "m7u04s3p04": {"kind": "shape", "pts": [[0, 0], [4.2, 0], [4.2, 3.5], [0, 3.5]], "s": ["4.2 m", "3.5 m", "", ""], "right": [0, 1, 2, 3]},
    "m7u04s3a02": {"kind": "machine", "inp": "2.5 hours", "ops": ["× 60", "× $0.08"], "out": "cost"},
    "m7u04s4r08": BAR([("?", 1)] * 4, "$27.80 for 4 books"),
    "m7u04s4p04": BAR([("?", 1)] * 6, "1.5 litres"),
    "m7u04s4p05": {"kind": "shape", "pts": [[0, 0], [2, 0], [2.618, 1.902], [1, 3.078], [-0.618, 1.902]], "s": ["?"] * 5, "note": "Perimeter = 23.5 cm"},
    "m7u04s4p07": BAR([("0.8", 1)] * 7, "☐"),
    "m7u04s4a03": BAR([("2.1", 2.1), ("4.5", 4.5), ("3.8", 3.8), ("?", 4.2)], "4 × 3.65"),
    "m7u04s5r05": {"kind": "areamodel", "side": ["4"], "top": ["2", "− 0.01"], "tw": [6, 1]},
    "m7u04s5p05": {"kind": "areamodel", "side": ["21"], "top": ["$3", "− $0.05"], "tw": [6, 1]},
    "m7u04s5p08": {"kind": "areamodel", "side": ["7"], "top": ["4", "− 0.02"], "tw": [6, 1]},
    "m7u04s5a03": {"kind": "areamodel", "side": ["3.3"], "top": ["100", "1"], "tw": [6, 1]},
    "m7u04s5m05": {"kind": "areamodel", "side": ["3"], "top": ["3", "− 0.01"], "tw": [6, 1]},
    "m7u04s4a01": steps("m7u04s4a01", "* Advanced. 5 identical pens and a $2.40 ruler cost $9.15 altogether. How much is one pen ($)? Show your working.", 1.35, [[6.75, 1.35]],
                        ["9.15 − 2.40 = 6.75", "6.75 ÷ 5 = 1.35"], "Take away the ruler first, then share between the pens.", "9.15 − 2.40 = 6.75 for 5 pens; 6.75 ÷ 5 = $1.35.",
                        traps=[(1.83, "9.15 ÷ 5 shares the ruler's price too. Take the ruler away first.")], unit="$", diff="VH", obj="O4", tol=0.001,
                        fig=BAR([("pen", 1.35)] * 5 + [("ruler $2.40", 2.4)], "$9.15")),
})
auto_figs(NOTES, _pic)


def test_pic(q):
    r = _pic(q)
    if r is not None: return r
    p = q["prompt"]
    m = _re.search(rf"ribbon {_D} m long is cut into (\d+) equal", p)
    if m: return BAR([("?", 1)] * int(m[2]), f"{m[1]} m")
    m = _re.search(rf"between {_D} and {_D}\?\s+{_D} ☐", p)
    if m: return _rows([m[1], m[2]], [m[1], m[2]], "Compare column by column")
    m = _re.search(rf"costs \${_D}\. How much change from \$(\d+)", p)
    if m: return BAR([(f"${m[1]}", float(m[1])), ("change", float(m[2]) - float(m[1]))], f"${m[2]}")
    m = _re.search(rf"Work out {_D} \+ {_D} \+ {_D} mentally", p)
    if m: return BAR([(m[1], float(m[1])), (m[2], float(m[2])), (m[3], float(m[3]))], "?")
    m = _re.search(rf"difference between {_D} and {_D}", p)
    if m: return _rows([m[1], m[2]], [m[1], f"− {m[2]}", "answer"], "Line up the decimal points")
    m = _re.search(rf"costs \${_D}\. How much do (\d+) \w+ cost", p)
    if m: return _area(m[2], m[1])
    m = _re.search(rf"halfway between {_D} and {_D}", p)
    if m: a, b = round(float(m[1]) * 100), round(float(m[2]) * 100); return {"kind": "numline", "min": a, "max": b, "bare": True, "ticks": [[a, m[1]], [b, m[2]]], "marks": [(a + b) // 2]}
    m = _re.search(r"Ella buys (.+)\. She pays with a \$10 note", p)
    if m: items = _re.findall(r"(\w+) for \$([\d.]+)", m[1]); return BAR([(f"{n} ${v}", float(v)) for n, v in items] + [("change", 10 - sum(float(v) for _, v in items))], "$10")
    m = _re.search(rf"Find the missing number: {_D} ÷ ☐ = {_D}", p)
    if m: return BAR([(m[2], 1)] * 4 + [("…", 1.5)], m[1])
    m = _re.search(rf"Find the missing number: {_D} \+ ☐ = {_D}", p)
    if m: return BAR([(m[1], float(m[1])), ("☐", float(m[2]) - float(m[1]))], m[2])
    m = _re.search(rf"Work out {_D} × (\d+) mentally|easy way to work out {_D} × (\d+)|how you know {_D} × (\d+) must|works out (\d+) × {_D} as", p)
    if m: g = [x for x in m.groups() if x]; return _area(g[0], g[1]) if "." in g[0] else _area(g[1], g[0])
    m = _re.search(rf"Explain why {_D} ÷ (\d+) = ", p)
    if m: return BAR([("?", 1)] * int(m[2]), m[1])
    m = _re.search(rf"Sam says {_D} ÷ (\d+) = ", p)
    if m: return BAR([("?", 1)] * int(m[2]), m[1])
    m = _re.search(rf"writes {_D} \+ {_D} = ", p)
    if m: return _rows([m[1], m[2]], [m[1], f"+ {m[2]}", "answer"], "Line up the decimal points")
    m = _re.search(rf"put {_D}, {_D} and {_D} in order", p)
    if m: return _rows(list(m.groups()), list(m.groups()), "Compare column by column")
    m = _re.search(rf"Tom says {_D} is bigger than {_D}", p)
    if m: return _rows([m[1], m[2]], [m[1], m[2]], "Compare the tenths first")
    return None
