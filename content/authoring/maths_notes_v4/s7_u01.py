# -*- coding: utf-8 -*-
"""Stage 7 · Unit 1 Integers – v4 lessons (Camday's own text, numbers and questions; scope: Stage 7 curriculum)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, BK, Ex

NOTES = {}
NL = lambda mn, mx, **k: dict({"kind": "numline", "min": mn, "max": mx}, **k)

# =====================================================================================================
# 1.1 Adding and subtracting integers · 7Ni.01
# =====================================================================================================
NOTES[(1, "1.1")] = L(
    H("Below freezing",
      "At 6 a.m. the temperature on a mountain is **−4 °C**. By noon it is **9 degrees warmer**. In the evening it falls **12 degrees**.",
      "What is the temperature at noon? And in the evening? Try it before you read on."),
    R("Integers and the number line",
      "**Integers** are the whole numbers and their negatives: …, −3, −2, −1, 0, 1, 2, 3, … Zero is neither positive nor negative.",
      "On a number line, numbers get **bigger to the right**. So −2 > −7, even though 7 is bigger than 2.",
      qq=mcq("m7u01s1t01", "Which is the smallest?", [("−9", True, "−9 is furthest left on the number line."), ("−1", False, "−1 is just left of 0 – it is the biggest negative here."),
                                                    ("0", False, "0 is bigger than every negative number."), ("−5", False, "−5 is to the right of −9.")],
             "Picture a number line: which is furthest to the left?", "On a number line −9 is furthest left, so it is the smallest.")),
    I("Adding: move along the number line",
      "To **add a positive** number, move **right**. To **add a negative** number, move **left**.",
      fig=NL(-6, 6, ticks=[]),
      then=["−4 + 9: start at −4 and move 9 to the right → **5**.", "3 + (−5): start at 3 and move 5 to the left → **−2**.",
            "Adding a negative number gives the same answer as subtracting the positive: 3 + (−5) = 3 − 5."]),
    I("Subtracting: think of the opposite move",
      "To **subtract a positive** number, move **left**: 5 − 12 = −7.",
      "To **subtract a negative** number, move **right**. Subtracting −3 is the same as adding 3: 2 − (−3) = 2 + 3 = **5**.",
      table=[["Calculation", "Same as", "Answer"], ["6 + (−2)", "6 − 2", "4"], ["6 − (−2)", "6 + 2", "8"], ["−6 + 2", "move 2 right from −6", "−4"], ["−6 − 2", "move 2 left from −6", "−8"]],
      then=["Why does subtracting a negative move right? Subtraction finds the **difference**: from −3 up to 2 is 5 steps, so 2 − (−3) = 5."]),
    Y("Which way do you move?",
      mcq("m7u01s1t02", "Work out −3 − (−8).", [("5", True, "Subtracting −8 is the same as adding 8: −3 + 8 = 5."), ("−11", False, "That is −3 − 8. Subtracting a NEGATIVE moves right."),
                                                ("11", False, "Start at −3, not at 3."), ("−5", False, "−3 + 8 is positive: you pass 0.")],
          "Rewrite: subtracting −8 is the same as adding 8.", "−3 − (−8) = −3 + 8 = 5.")),
    M("How do I add and subtract integers?",
      "Replace 'subtract a negative' by 'add', and 'add a negative' by 'subtract'.",
      "Start at the first number on a number line (or in your head).",
      "Move right to add, left to subtract.",
      "Check: does the answer make sense? Adding a positive number should make the answer bigger."),
    W("Temperature changes",
      "It is −4 °C. It gets 9 degrees warmer, then falls 12 degrees. Find both temperatures.",
      [("−4 + 9 = 5", "warmer → add → move right"), ("5 − 12 = −7", "falls → subtract → move left, past 0")],
      "5 °C at noon, −7 °C in the evening",
      given="start −4 °C; +9; −12", find="the two new temperatures", plan="Write each change as + or −, then move along a number line.",
      check="From −7 back up to −4 is 3 degrees, and −12 + 9 = −3. ✓"),
    W("Subtracting a negative",
      "Work out 7 − (−4) and −10 − (−6).",
      [("7 − (−4) = 7 + 4", "subtracting −4 is the same as adding 4"), ("= 11", ""),
       ("−10 − (−6) = −10 + 6", "subtracting −6 is the same as adding 6"), ("= −4", "start at −10, move 6 right")],
      "11 and −4",
      check="Difference check: from −4 up to 7 is 11 steps; from −6 down to −10 is −4. ✓"),
    W("Find the missing number",
      "Find the missing number: ☐ + (−5) = −2.",
      [("☐ − 5 = −2", "adding −5 is subtracting 5"), ("☐ = −2 + 5", "undo − 5 by adding 5"), ("☐ = 3", "")],
      "3",
      plan="Use the inverse operation.", check="3 + (−5) = −2. ✓"),
    W("Difference between two temperatures",
      "In Oslo it is −6 °C and in Cairo it is 23 °C. How much warmer is Cairo?",
      [("23 − (−6)", "difference = higher − lower"), ("= 23 + 6 = 29", "")],
      "29 degrees warmer",
      check="Count on: −6 to 0 is 6, 0 to 23 is 23, total 29. ✓"),
    Y("A number puzzle",
      num("m7u01s1t03", "Find the missing number: ☐ − (−4) = 1.", -3, "Subtracting −4 is the same as adding 4. Then undo + 4.",
          "☐ + 4 = 1, so ☐ = 1 − 4 = −3. Check: −3 − (−4) = −3 + 4 = 1.",
          errs=[(5, "Check: 5 − (−4) = 9, not 1. Undo + 4 by subtracting 4."), (-5, "Check: −5 − (−4) = −1.")])),
    ER("Two minus signs",
       "Work out −5 − (−2).",
       ["Two minus signs make a plus.", "So −5 − (−2) = 5 + 2", "= 7"],
       1,
       "Only the subtraction and the sign of the −2 combine: −5 − (−2) = −5 + 2. The first number stays −5.",
       [("−5 − (−2) = −5 + 2", "subtracting −2 is adding 2"), ("= −3", "start at −5, move 2 right")],
       "Find the first wrong line.", id="m7u01s1t04"),
    X("Changing the sign of the first number",
      "In −5 − (−2) only the '− (−2)' becomes '+ 2'. The −5 does not change."),
    T("Draw a quick number line",
      "For any calculation with negatives, a quick sketch of a number line stops sign mistakes."),
    K("What to remember",
      "Integers are whole numbers, positive, negative or zero. Further right on the number line means bigger.",
      "Adding a negative = subtracting: 3 + (−5) = 3 − 5.",
      "Subtracting a negative = adding: 2 − (−3) = 2 + 3.",
      "Difference = bigger number − smaller number, even when one is negative."),
    stops=[
        (0, num("m7u01s1k01", "Before you go on: it is −4 °C and it gets 9 degrees warmer. What is the temperature now (°C)?", 5, "Start at −4, move 9 up.", "−4 + 9 = 5.",
                errs=[(-13, "Warmer means up, so add 9."), (13, "Start at −4, not 4.")])),
        (4, num("m7u01s1k02", "Work out −2 − (−9).", 7, "Subtracting −9 is adding 9.", "−2 + 9 = 7.", errs=[(-11, "That is −2 − 9. Subtracting a negative means adding.")])),
        (9, num("m7u01s1k03", "It is 15 °C in Lima and −8 °C in Moscow. How many degrees warmer is Lima?", 23, "Higher − lower.", "15 − (−8) = 15 + 8 = 23.",
                errs=[(7, "15 − 8 = 7 forgets that −8 is below zero.")])),
        (14, num("m7u01s1k04", "Quick check: work out −6 + (−7).", -13, "Adding a negative means subtracting.", "−6 − 7 = −13.", errs=[(1, "Adding −7 moves LEFT."), (13, "Both numbers are negative. Is the answer to the left or to the right of 0?")])),
    ],
    practice={
        "req": [
            num("m7u01s1r01", "Work out −8 + 5.", -3, "Start at −8 and move 5 to the right.", "−8 + 5 = −3.", errs=[(3, "You end up left of 0: −3."), (-13, "Adding 5 moves right.")], obj="O1"),
            num("m7u01s1r02", "Work out 4 − 11.", -7, "Start at 4 and move 11 left.", "4 − 11 = −7.", errs=[(7, "Move left past 0: −7.")], obj="O1"),
            num("m7u01s1r03", "Work out 6 + (−9).", -3, "Adding −9 = subtracting 9.", "6 − 9 = −3.", errs=[(15, "Adding a negative moves left.")], obj="O1"),
            num("m7u01s1r04", "Work out 5 − (−6).", 11, "Subtracting −6 = adding 6.", "5 + 6 = 11.", errs=[(-1, "Subtracting a negative moves RIGHT.")], obj="O1"),
            num("m7u01s1r05", "Work out −7 − (−3).", -4, "Subtracting −3 = adding 3.", "−7 + 3 = −4.", errs=[(-10, "That is −7 − 3."), (4, "The first number is −7, so the answer stays negative.")], obj="O1"),
            table("m7u01s1r06", "Complete the table of temperatures (°C).", ["Start", "Change", "End"], [["−3", "up 8", [5]], ["2", "down 10", [-8]], ["−6", "down 4", [-10]]],
                  "Up → add, down → subtract.", "−3 + 8 = 5; 2 − 10 = −8; −6 − 4 = −10.", obj="O1"),
            num("m7u01s1r07", "A diver is at −14 m. She rises 9 m. What is her new depth (in metres, use a negative number)?", -5, "Rising = moving up = adding.", "−14 + 9 = −5 m.",
                errs=[(5, "She is still below the surface: −5 m."), (-23, "Rising means add.")], obj="O1", skill="Problem solving"),
            mcq("m7u01s1r08", "Which calculation has the answer −2?", [("3 − 5", True, "3 − 5 = −2."), ("−3 − (−5)", False, "−3 + 5 = 2."), ("−5 + (−3)", False, "−5 − 3 = −8."), ("5 − (−3)", False, "5 + 3 = 8.")],
                "Work each one out.", "3 − 5 = −2.", obj="O1"),
        ],
        "prac": [
            num("m7u01s1p01", "Work out −12 + 20 − 15.", -7, "Work from left to right.", "−12 + 20 = 8, then 8 − 15 = −7.", obj="O1"),
            num("m7u01s1p02", "Find the missing number: ☐ + (−6) = −1.", 5, "Adding −6 is subtracting 6. Undo it.", "☐ − 6 = −1, ☐ = 5.", errs=[(-7, "Check: −7 + (−6) = −13.")], obj="O1"),
            num("m7u01s1p03", "Find the missing number: 4 − ☐ = 10.", -6, "What do you subtract from 4 to get MORE? A negative number.", "4 − (−6) = 4 + 6 = 10.", errs=[(6, "4 − 6 = −2, not 10.")], obj="O1"),
            num("m7u01s1p04", "A lift goes from floor −3 up to floor 7. How many floors does it go up?", 10, "Difference = higher − lower.", "7 − (−3) = 10.", errs=[(4, "7 − 3 forgets that −3 is below ground.")], obj="O1"),
            mcq("m7u01s1p05", "Put in order, smallest first: −4, 2, −9, 0, −1.", [("−9, −4, −1, 0, 2", True, ""), ("−1, −4, −9, 0, 2", False, "−9 is the smallest: furthest left."),
                                                                                  ("0, −1, 2, −4, −9", False, "Smallest first.")], "Further left is smaller.", "−9 < −4 < −1 < 0 < 2.", obj="O1"),
            table("m7u01s1p06", "In a magic square each row adds to 0. Complete the row: −5, 2, ☐", ["1st", "2nd", "3rd"], [["−5", "2", [3]]],
                  "−5 + 2 + ☐ = 0.", "−5 + 2 = −3, so ☐ = 3.", obj="O1"),
            num("m7u01s1p07", "A bank account has −$35. $50 is paid in, then $28 is taken out. What is the balance in dollars?", -13, "Paid in = add; taken out = subtract.",
                "−35 + 50 = 15; 15 − 28 = −13.", obj="O1", skill="Problem solving"),
            mcq("m7u01s1p08", "Sam says −8 − (−8) = −16. Is he right?", [("No, it is 0", True, "−8 + 8 = 0."), ("Yes", False, "Subtracting −8 means adding 8."), ("No, it is 16", False, "−8 + 8 = 0.")],
                "Subtracting a number from itself gives?", "Any number minus itself is 0: −8 − (−8) = 0.", obj="O1"),
            explain("m7u01s1p09", "Explain why 3 − (−4) is bigger than 3.", [("subtracting a negative is adding / = 3 + 4", ["\\+ ?4|add|plus|same as adding"]), ("= 7 / moves right", ["\\b7\\b|right|bigger"])],
                    2, "Subtracting −4 is the same as adding 4, so 3 − (−4) = 3 + 4 = 7, which is bigger than 3.", "What is the same as subtracting −4?", obj="O1"),
        ],
        "adv": [
            num("m7u01s1a01", "* Advanced. The sum of two integers is −3 and their difference is 11. What is the bigger integer?", 4, "Try pairs that differ by 11.", "4 and −7: 4 + (−7) = −3 and 4 − (−7) = 11.",
                errs=[(-7, "−7 is the smaller one.")], diff="VH", obj="O1"),
            mcq("m7u01s1a02", "* Advanced. 'Subtracting a negative number always gives a bigger answer.' Always, sometimes or never?",
                [("Always", True, "Subtracting −n is adding n, which makes the number bigger."), ("Sometimes", False, "Try examples: it always increases."), ("Never", False, "2 − (−3) = 5 > 2.")],
                "Subtracting −n is the same as adding n.", "Adding a positive number always increases the result.", diff="H", obj="O1"),
            num("m7u01s1a03", "* Advanced. The temperature falls by the same amount each hour, from 5 °C at 8 p.m. to −7 °C at midnight. By how many degrees does it fall each hour?", 3,
                "Find the total fall, then share it over the hours.", "5 − (−7) = 12 degrees over 4 hours: 3 per hour.", errs=[(12, "That is the total fall over 4 hours.")], diff="H", obj="O1"),
            num("m7u01s1a04", "* Advanced. Work out −1 + 2 − 3 + 4 − 5 + 6 − 7 + 8.", 4, "Pair them: (−1 + 2) + (−3 + 4) + …", "Each pair makes 1, and there are 4 pairs: 4.", diff="H", obj="O1"),
            explain("m7u01s1a05", "* Advanced. Is a − b always smaller than a? Use integers to explain.", [("no", ["\\bno\\b|not always"]), ("example with negative b", ["− ?\\(?−|-\\s*\\(?-|negative"])],
                    2, "No. If b is negative, subtracting b adds, so a − b is bigger than a: 5 − (−2) = 7.", "Try a negative value of b.", obj="O1"),
        ],
        "more": [
            num("m7u01s1m01", "Work out −15 + 8.", -7, "Move 8 right from −15.", "−7.", obj="O1"),
            num("m7u01s1m02", "Work out −4 − 9.", -13, "Move 9 left from −4.", "−13.", obj="O1"),
            num("m7u01s1m03", "Work out 0 − (−12).", 12, "Subtracting −12 = adding 12.", "12.", obj="O1"),
            num("m7u01s1m04", "Work out −20 − (−20).", 0, "A number minus itself.", "0.", obj="O1"),
            num("m7u01s1m05", "A submarine at −120 m dives 45 m deeper. New depth?", -165, "Deeper = more negative.", "−120 − 45 = −165.", obj="O1"),
            num("m7u01s1m06", "Mount Everest is 8849 m above sea level; the Dead Sea shore is −430 m. Difference in height (m)?", 9279, "Higher − lower.", "8849 − (−430) = 9279.", obj="O1", skill="Problem solving"),
            num("m7u01s1m07", "Find the missing number: −9 + ☐ = −2.", 7, "Undo + ☐.", "−2 − (−9) = 7.", obj="O1"),
            num("m7u01s1m08", "Work out 3 + (−3) + (−3).", -3, "3 − 3 − 3.", "−3.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 1.2 Multiplying and dividing integers · 7Ni.02 (negative × positive, negative ÷ positive)
# =====================================================================================================
NOTES[(1, "1.2")] = L(
    H("Losing points",
      "In a quiz you **lose 3 points** for every wrong answer. Write a lost point as −1.",
      "Mia gets 4 answers wrong. What is her score change? Try it before you read on."),
    R("Multiplying is repeated adding",
      "4 × 3 means 3 + 3 + 3 + 3 = 12. The answer to a multiplication is called the **product**.",
      "Division undoes multiplication: 4 × 3 = 12, so 12 ÷ 3 = 4.",
      qq=num("m7u01s2t01", "Work out −2 + (−2) + (−2) + (−2) + (−2).", -10, "Adding −2 five times.", "−2 − 2 − 2 − 2 − 2 = −10.", errs=[(10, "Each step moves LEFT, so the answer is negative.")])),
    I("A negative times a positive",
      "4 lots of −3 is (−3) + (−3) + (−3) + (−3) = **−12**. So 4 × (−3) = −12, and in the other order (−3) × 4 = −12.",
      table=[["Calculation", "Answer"], ["3 × 4", "12"], ["(−3) × 4", "−12"], ["3 × (−4)", "−12"]],
      then=["Rule: when **one** of the numbers is negative, the product is **negative**. Work out the size as usual, then give it a minus sign."]),
    I("Dividing a negative by a positive",
      "Division is the inverse of multiplication. Because (−3) × 4 = −12, we know that **−12 ÷ 4 = −3**.",
      "Rule: a negative number divided by a positive number gives a negative answer. −20 ÷ 5 = −4; −36 ÷ 9 = −4.",
      "Think of sharing a debt: a debt of $20 shared equally by 5 people is a debt of $4 each."),
    Y("Sign first",
      mcq("m7u01s2t02", "What is 7 × (−6)?", [("−42", True, "One negative → negative product; 7 × 6 = 42."), ("42", False, "One of the numbers is negative, so the product is negative."),
                                         ("−13", False, "That is adding, not multiplying."), ("1", False, "Multiply, don't add.")],
          "Decide the sign, then multiply 7 by 6.", "One negative number → negative answer: −42.")),
    M("How do I multiply or divide with one negative number?",
      "Ignore the signs and work out the size of the answer.",
      "If exactly one number is negative, the answer is negative.",
      "Check with the inverse: multiply your quotient back, or divide your product back."),
    W("Multiplying",
      "Work out (a) 8 × (−5) (b) (−9) × 3.",
      [("(a) 8 × 5 = 40", "size first"), ("8 × (−5) = −40", "one negative → negative"), ("(b) 9 × 3 = 27", ""), ("(−9) × 3 = −27", "")],
      "(a) −40 (b) −27", check="−40 ÷ 8 = −5 ✓ (inverse)."),
    W("Dividing",
      "Work out −56 ÷ 7.",
      [("56 ÷ 7 = 8", "size first"), ("−56 ÷ 7 = −8", "negative ÷ positive → negative")],
      "−8", check="(−8) × 7 = −56. ✓"),
    W("Missing numbers",
      "Find the missing number: 6 × ☐ = −24.",
      [("☐ = −24 ÷ 6", "undo × 6"), ("☐ = −4", "negative ÷ positive")],
      "−4", check="6 × (−4) = −24. ✓"),
    W("Brackets first",
      "Work out 4 × (−7 + 2).",
      [("−7 + 2 = −5", "brackets first"), ("4 × (−5) = −20", "one negative → negative")],
      "−20", check="Or 4 × (−7) + 4 × 2 = −28 + 8 = −20. Both ways agree. ✓"),
    Y("Debt shared",
      num("m7u01s2t03", "A club owes $72 (−$72). Six members share the debt equally. What is each member's share, as a negative number?", -12, "Divide −72 by 6.", "−72 ÷ 6 = −12.",
          errs=[(12, "It is a debt: each share is negative, −12."), (-66, "Divide, don't subtract.")])),
    ER("A sign slip",
       "Work out 5 × (−3 − 1).",
       ["−3 − 1 = −2", "5 × (−2) = −10", "The answer is −10."],
       0,
       "−3 − 1 means start at −3 and move 1 further left: −4, not −2.",
       [("−3 − 1 = −4", ""), ("5 × (−4) = −20", "")],
       "Find the first wrong line.", id="m7u01s2t04"),
    X("Forgetting the sign",
      "Work out the size, then always ask: how many negatives? One negative (and no zero) → negative answer. Never divide by zero."),
    T("Check with the inverse",
      "After dividing, multiply back. After multiplying, divide back. It catches sign mistakes."),
    K("What to remember",
      "A positive × a negative (in either order) is negative.",
      "A negative ÷ a positive is negative.",
      "Find the size first, then decide the sign.",
      "Brackets first, then multiply or divide."),
    stops=[
        (0, num("m7u01s2k01", "Before you go on: each wrong answer is −3 points. Mia has 4 wrong answers. What is her change in score?", -12, "4 lots of −3.", "−3 × 4 = −12.",
                errs=[(12, "She LOSES points, so the change is negative.")])),
        (4, num("m7u01s2k02", "Work out 6 × (−4).", -24, "One negative.", "−24.", errs=[(24, "One negative → negative.")])),
        (9, num("m7u01s2k03", "Find the missing number: ☐ ÷ 5 = −3.", -15, "Undo ÷ 5 by × 5.", "−3 × 5 = −15.", errs=[(15, "The answer must be negative.")])),
        (14, num("m7u01s2k04", "Quick check: work out −48 ÷ 8.", -6, "Size, then sign.", "−6.", errs=[(6, "Negative ÷ positive is negative.")])),
    ],
    practice={
        "req": [
            num("m7u01s2r01", "Work out 9 × (−3).", -27, "One negative.", "−27.", errs=[(27, "Sign!")], obj="O2"),
            num("m7u01s2r02", "Work out (−7) × 8.", -56, "One negative.", "−56.", obj="O2"),
            num("m7u01s2r03", "Work out −35 ÷ 5.", -7, "Negative ÷ positive.", "−7.", errs=[(7, "Sign!")], obj="O2"),
            num("m7u01s2r04", "Find the missing number: 3 × ☐ = −21.", -7, "Undo × 3.", "−21 ÷ 3 = −7.", obj="O2"),
            num("m7u01s2r05", "Find the missing number: ☐ ÷ 4 = −6.", -24, "Undo ÷ 4.", "−6 × 4 = −24.", obj="O2"),
            num("m7u01s2r06", "Work out 2 × (−5 − 3).", -16, "Brackets first.", "−5 − 3 = −8; 2 × (−8) = −16.", errs=[(-4, "−5 − 3 = −8, not −2.")], obj="O2"),
            table("m7u01s2r07", "Complete the multiplication grid.", ["×", "4", "−2"], [["3", [12], [-6]], ["−5", [-20], "–"]],
                  "One negative → negative.", "3 × 4 = 12, 3 × (−2) = −6, −5 × 4 = −20.", obj="O2"),
            mcq("m7u01s2r08", "The product of two integers is −10. Which pair could they be?", [("2 and −5", True, "2 × (−5) = −10."), ("−2 and −5", False, "That pair has two negatives."),
                                                                                       ("2 and 5", False, "That gives 10."), ("−10 and −1", False, "Two negatives.")],
                "One of them must be negative.", "2 × (−5) = −10.", obj="O2"),
        ],
        "prac": [
            num("m7u01s2p01", "Work out −144 ÷ 12.", -12, "", "−12.", obj="O2"),
            num("m7u01s2p02", "A diver descends 4 metres every minute (−4 m). How far does she move in 9 minutes (negative number)?", -36, "9 × (−4).", "−36 m.", obj="O2", skill="Problem solving"),
            num("m7u01s2p03", "Work out 10 × (−3) + 7.", -23, "Multiply first.", "−30 + 7 = −23.", obj="O2"),
            num("m7u01s2p04", "Estimate −29.6 ÷ 5.1 to the nearest whole number.", -6, "Round: −30 ÷ 5.", "−30 ÷ 5 = −6.", obj="O2"),
            mcq("m7u01s2p05", "Two integers multiply to −15 and add to 2. What are they?", [("5 and −3", True, "5 × (−3) = −15 and 5 + (−3) = 2."), ("−5 and 3", False, "They add to −2."),
                                                                                    ("15 and −1", False, "They add to 14."), ("3 and 5", False, "They multiply to 15, not −15.")],
                "One must be negative. Try the factor pairs of 15.", "Pairs: 1 & 15, 3 & 5. With one negative: 5 + (−3) = 2.", diff="H", obj="O2"),
            num("m7u01s2p06", "The temperature drops 2 °C every hour for 7 hours, starting at 5 °C. Final temperature?", -9, "Change = 7 × (−2).", "5 + (−14) = −9.", obj="O2", skill="Problem solving"),
            num("m7u01s2p07", "Find ☐: −8 × ☐ = −40.", 5, "Undo × (−8).", "−8 × 5 = −40, so ☐ = 5.", obj="O2"),
            mcq("m7u01s2p08", "Ben says 3 × (−4) is bigger than 3 × 4. Is he right?", [("No: −12 is smaller than 12", True, ""), ("Yes", False, "−12 is left of 12 on the number line.")],
                "Work out both.", "3 × (−4) = −12 < 12.", obj="O2"),
            explain("m7u01s2p09", "Explain why −20 ÷ 4 = −5, using multiplication.", [("−5 × 4 = −20 / 4 × (−5) = −20", ["−5 ?× ?4|4 ?× ?\\(?−5|-5 ?x ?4|inverse"]), ("division undoes multiplication", ["inverse|undo|opposite|check"])],
                    2, "Division is the inverse of multiplication. (−5) × 4 = −20, so −20 ÷ 4 = −5.", "Multiply your answer back by 4.", obj="O2"),
        ],
        "adv": [
            num("m7u01s2a01", "* Advanced. Work out 3 × (−2) × 5.", -30, "One negative in the whole product.", "3 × (−2) = −6; −6 × 5 = −30.", diff="H", obj="O2"),
            num("m7u01s2a02", "* Advanced. The mean of five temperatures is −4 °C. What is their total?", -20, "Mean × number of values.", "−4 × 5 = −20.", diff="H", obj="O2"),
            mcq("m7u01s2a03", "* Advanced. In a 'product pyramid', each block is the product of the two below it. The bottom row is −2, 3, 1. What is the top?",
                [("−18", True, "Middle row: −6, 3. Top: −6 × 3 = −18."), ("18", False, "One negative in the middle row."), ("−6", False, "Keep going to the top.")],
                "Work up one row at a time.", "−2 × 3 = −6, 3 × 1 = 3, then −6 × 3 = −18.", diff="H", obj="O2"),
            num("m7u01s2a04", "* Advanced. Find ☐: 4 × (☐ + 3) = −8.", -5, "Undo × 4 first, then undo + 3.", "☐ + 3 = −2, ☐ = −5.", diff="VH", obj="O2"),
            explain("m7u01s2a05", "* Advanced. Is it possible to divide a negative integer by a positive integer and get a positive answer? Explain.",
                    [("no", ["\\bno\\b|never|not possible|impossible"]), ("reason: positive × positive is positive", ["positive ?× ?positive|positive times positive|would be positive|inverse"])],
                    2, "No. If the answer were positive, multiplying it back by the positive divisor would give a positive number, not the negative one we started with.", "Use the inverse.", obj="O2"),
        ],
        "more": [
            num("m7u01s2m01", "Work out 11 × (−4).", -44, "", "−44.", obj="O2"),
            num("m7u01s2m02", "Work out −63 ÷ 9.", -7, "", "−7.", obj="O2"),
            num("m7u01s2m03", "Work out (−6) × 6.", -36, "", "−36.", obj="O2"),
            num("m7u01s2m04", "Work out −90 ÷ 10.", -9, "", "−9.", obj="O2"),
            num("m7u01s2m05", "Find ☐: ☐ × 7 = −49.", -7, "", "−7.", obj="O2"),
            num("m7u01s2m06", "Work out 5 × (2 − 9).", -35, "Brackets first.", "5 × (−7) = −35.", obj="O2"),
            num("m7u01s2m07", "A phone loses 3% battery each hour (−3). Change after 8 hours?", -24, "8 × (−3).", "−24.", obj="O2"),
            num("m7u01s2m08", "Work out −100 ÷ 25.", -4, "", "−4.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 1.3 Lowest common multiples · 7Ni.03
# =====================================================================================================
NOTES[(1, "1.3")] = L(
    H("Two buses",
      "Bus A leaves the station every **6 minutes** and Bus B every **8 minutes**. They both leave at 9:00.",
      "When do they next leave together? Try it before you read on."),
    R("Multiples",
      "The **multiples** of a number are the answers in its times table: multiples of 6 are 6, 12, 18, 24, 30, …",
      qq=short("m7u01s3t01", "Write the first five multiples of 8, separated by commas.", ["8, 16, 24, 32, 40", "8,16,24,32,40", "/^\\s*8\\s*,\\s*16\\s*,\\s*24\\s*,\\s*32\\s*,\\s*40\\s*$/"],
               "8 × 1, 8 × 2, …", "8, 16, 24, 32, 40.")),
    I("Common multiples and the LCM",
      "A **common multiple** of two numbers is a multiple of both.",
      table=[["Multiples of 6", "6, 12, 18, **24**, 30, 36, 42, **48**, …"], ["Multiples of 8", "8, 16, **24**, 32, 40, **48**, …"]],
      then=["The common multiples of 6 and 8 are 24, 48, 72, … The smallest one, **24**, is the **lowest common multiple (LCM)**.",
            "So the buses next leave together after 24 minutes, at **9:24**."]),
    Y("Spot the LCM",
      mcq("m7u01s3t02", "What is the LCM of 4 and 10?", [("20", True, "Multiples of 10: 10, 20 – and 20 is a multiple of 4."), ("40", False, "40 is a common multiple, but not the lowest."),
                                                      ("2", False, "2 is a common FACTOR."), ("10", False, "10 is not a multiple of 4.")],
          "List multiples of the bigger number until one is in the other's table.", "10 (no), 20 (yes): LCM = 20.")),
    I("A quicker method",
      "List the multiples of the **bigger** number and stop at the first one that the smaller number divides.",
      "LCM of 9 and 12: 12 (not ÷ 9), 24 (no), **36** (36 ÷ 9 = 4 ✓). LCM = 36.",
      "For three numbers, find the LCM of two of them, then the LCM of that answer and the third number."),
    M("How do I find the LCM?",
      "Write the multiples of the bigger number in order.",
      "For each one, test whether the other number(s) divide it.",
      "The first one that works is the LCM.",
      note="The LCM is never smaller than the bigger number, and it is never more than the two numbers multiplied together."),
    W("Two numbers",
      "Find the LCM of 6 and 15.",
      [("Multiples of 15: 15, 30, …", "start with the bigger number"), ("15 ÷ 6 is not whole", "not a multiple of 6"), ("30 ÷ 6 = 5 ✓", "the first one that works")],
      "30", check="30 is in both lists: 6 × 5 and 15 × 2. ✓"),
    W("When one divides the other",
      "Find the LCM of 7 and 21.",
      [("21 ÷ 7 = 3 ✓", "21 is already a multiple of 7")],
      "21", plan="Check the bigger number first.", check="The LCM cannot be smaller than 21, and 21 works. ✓"),
    W("Three numbers",
      "Find the LCM of 4, 6 and 10.",
      [("LCM of 4 and 6 = 12", "12 is the first multiple of 6 that 4 divides"), ("LCM of 12 and 10: 12, 24, 36, 48, 60", "test multiples of 12"), ("60 ÷ 10 = 6 ✓", "")],
      "60", check="60 ÷ 4 = 15, 60 ÷ 6 = 10, 60 ÷ 10 = 6. ✓"),
    W("A real-life problem",
      "Hot dogs come in packs of 10 and buns in packs of 8. What is the smallest number of each you can buy to have equal numbers?",
      [("LCM of 10 and 8", "equal numbers = a common multiple"), ("Multiples of 10: 10, 20, 30, 40", ""), ("40 ÷ 8 = 5 ✓", "")],
      "40 of each: 4 packs of hot dogs, 5 packs of buns", check="4 × 10 = 40 and 5 × 8 = 40. ✓"),
    Y("Flashing lights",
      num("m7u01s3t03", "One light flashes every 4 seconds and another every 14 seconds. They flash together now. After how many seconds do they next flash together?", 28,
          "Find the LCM of 4 and 14.", "Multiples of 14: 14, 28. 28 ÷ 4 = 7 ✓. LCM = 28.",
          errs=[(56, "56 is a common multiple, but 28 comes first."), (2, "2 is a common factor, not a multiple.")])),
    ER("Multiplying is not always the LCM",
       "Find the LCM of 6 and 9.",
       ["The LCM is the two numbers multiplied together.", "6 × 9 = 54", "LCM = 54"],
       0,
       "Multiplying always gives a common multiple, but not always the LOWEST. 18 is a multiple of both 6 and 9.",
       [("Multiples of 9: 9, 18", ""), ("18 ÷ 6 = 3 ✓", ""), ("LCM = 18", "")],
       "Find the first wrong line.", id="m7u01s3t04"),
    X("Mixing up LCM and HCF",
      "The LCM is a MULTIPLE: it is at least as big as the bigger number. The HCF (next lesson) is a factor: it is at most the smaller number."),
    T("Start with the bigger number",
      "Listing multiples of the bigger number gets to the LCM fastest."),
    K("What to remember",
      "A common multiple is in both times tables; the LCM is the smallest one.",
      "List multiples of the bigger number and test each.",
      "The LCM is between the bigger number and the product of the numbers.",
      "Problems about things 'happening together again' or 'equal packs' use the LCM."),
    stops=[
        (0, num("m7u01s3k01", "Before you go on: buses leave every 6 and every 8 minutes, together at 9:00. After how many minutes do they next leave together?", 24, "Find a number in both tables.", "6, 12, 18, 24 and 8, 16, 24: after 24 minutes.",
                errs=[(48, "48 works, but a smaller number does, too. Look at both tables again."), (14, "Add? No – find a common multiple.")])),
        (3, num("m7u01s3k02", "Find the LCM of 8 and 12.", 24, "Multiples of 12: 12, … Which is the first that is also a multiple of 8?", "24 ÷ 8 = 3 ✓.", errs=[(96, "Common, but not lowest."), (4, "That is the HCF.")])),
        (9, num("m7u01s3k03", "Find the LCM of 3, 5 and 6.", 30, "LCM of 5 and 6 first.", "LCM(5, 6) = 30, and 3 divides 30.", errs=[(90, "Not the lowest.")])),
        (14, num("m7u01s3k04", "Quick check: find the LCM of 9 and 15.", 45, "Multiples of 15: 15, 30, … Which is the first that is also a multiple of 9?", "45 ÷ 9 = 5 ✓.", errs=[(135, "Not the lowest."), (3, "That is the HCF.")])),
    ],
    practice={
        "req": [
            num("m7u01s3r01", "Find the LCM of 4 and 6.", 12, "Multiples of 6.", "12.", errs=[(24, "Not the lowest.")], obj="O3"),
            num("m7u01s3r02", "Find the LCM of 5 and 7.", 35, "No common factors other than 1.", "35.", obj="O3"),
            num("m7u01s3r03", "Find the LCM of 10 and 25.", 50, "Multiples of 25: 25, 50.", "50.", errs=[(250, "Not the lowest.")], obj="O3"),
            num("m7u01s3r04", "Find the LCM of 3 and 12.", 12, "Does 3 divide 12?", "12.", obj="O3"),
            num("m7u01s3r05", "Find the LCM of 2, 3 and 8.", 24, "LCM(3, 8) first.", "24.", obj="O3"),
            mcq("m7u01s3r06", "Which number is a common multiple of 6 and 10 but NOT the LCM?", [("60", True, "60 is a multiple of both, but 30 is lower."), ("30", False, "30 is the LCM."), ("20", False, "20 is not a multiple of 6.")],
                "Find the LCM first.", "LCM = 30; 60 is the next common multiple.", obj="O3"),
            num("m7u01s3r07", "Pencils come in boxes of 12 and erasers in boxes of 18. What is the smallest number of each so that there are equal numbers?", 36, "LCM of 12 and 18.", "36.", obj="O3", skill="Problem solving"),
            explain("m7u01s3r08", "Explain how to find the LCM of 8 and 20.", [("list multiples of 20", ["multiples? of 20|20, 40"]), ("40 is the first that 8 divides", ["40"])],
                    2, "List multiples of 20: 20, 40. 20 ÷ 8 is not whole, but 40 ÷ 8 = 5, so LCM = 40.", "Start with the bigger number.", obj="O3"),
        ],
        "prac": [
            num("m7u01s3p01", "Find the LCM of 14 and 21.", 42, "Multiples of 21.", "42.", obj="O3"),
            num("m7u01s3p02", "Find the LCM of 12 and 16.", 48, "", "48.", obj="O3"),
            num("m7u01s3p03", "Two runners lap a track in 60 s and 90 s. They start together. After how many seconds are they together at the start again?", 180, "LCM of 60 and 90.", "180.", obj="O3", skill="Problem solving"),
            num("m7u01s3p04", "Find the LCM of 4, 9 and 12.", 36, "", "36.", obj="O3"),
            mcq("m7u01s3p05", "The LCM of 6 and a number is 42. Which could the number be?", [("7", True, "LCM(6, 7) = 42."), ("12", False, "LCM(6, 12) = 12."), ("8", False, "LCM(6, 8) = 24.")],
                "Test each option.", "Only 7 gives 42.", diff="H", obj="O3"),
            num("m7u01s3p06", "Find the smallest number that leaves no remainder when divided by 2, 3, 4 or 5.", 60, "LCM of 2, 3, 4, 5.", "60.", obj="O3"),
            mcq("m7u01s3p07", "Is the LCM of two different prime numbers always their product?", [("Yes", True, "They have no common factor other than 1."), ("No", False, "Try 3 and 5: 15.")],
                "Try some pairs.", "Two different primes share no factor except 1, so the LCM is the product.", diff="H", obj="O3"),
            num("m7u01s3p08", "Find the LCM of 18 and 24.", 72, "", "72.", obj="O3"),
        ],
        "adv": [
            num("m7u01s3a01", "* Advanced. Three lighthouses flash every 6, 10 and 15 seconds. They flash together at midnight. How many seconds until they next flash together?", 30, "LCM of 6, 10, 15.", "30.", diff="H", obj="O3"),
            num("m7u01s3a02", "* Advanced. The LCM of two numbers is 36 and one of them is 9. The other is even and less than 9. What is it?", 4, "Test even numbers below 9.", "LCM(9, 4) = 36.", diff="VH", obj="O3"),
            num("m7u01s3a03", "* Advanced. What is the smallest number of sweets that can be shared equally by 4, 6 or 9 children?", 36, "LCM of 4, 6, 9.", "36.", diff="H", obj="O3"),
            explain("m7u01s3a04", "* Advanced. Can the LCM of two numbers be smaller than both numbers? Explain.", [("no", ["\\bno\\b|never|cannot|can't"]), ("multiple of the bigger number is at least that number", ["at least|bigger|multiple"])],
                    2, "No. The LCM is a multiple of the bigger number, so it is at least as big as the bigger number.", "What is the smallest multiple of a number?", obj="O3"),
            mcq("m7u01s3a05", "* Advanced. Which pair has LCM 24 and both numbers greater than 4?", [("6 and 8", True, ""), ("4 and 6", False, "4 is not greater than 4."), ("12 and 16", False, "LCM(12, 16) = 48."), ("3 and 8", False, "3 is not greater than 4.")],
                "Check each pair.", "6 and 8 → 24.", diff="H", obj="O3"),
        ],
        "more": [
            num("m7u01s3m01", "Find the LCM of 6 and 9.", 18, "", "18.", obj="O3"),
            num("m7u01s3m02", "Find the LCM of 8 and 10.", 40, "", "40.", obj="O3"),
            num("m7u01s3m03", "Find the LCM of 15 and 20.", 60, "", "60.", obj="O3"),
            num("m7u01s3m04", "Find the LCM of 2, 5 and 7.", 70, "", "70.", obj="O3"),
            num("m7u01s3m05", "Find the LCM of 11 and 22.", 22, "", "22.", obj="O3"),
            num("m7u01s3m06", "Find the LCM of 12 and 20.", 60, "", "60.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 1.4 Highest common factors · 7Ni.04
# =====================================================================================================
NOTES[(1, "1.4")] = L(
    H("Party bags",
      "Leo has **24 sweets** and **36 stickers**. He wants to make identical party bags with nothing left over.",
      "What is the greatest number of bags he can make? Try it before you read on."),
    R("Factors",
      "A **factor** of a number divides it exactly. Factors come in pairs: 24 = 1 × 24 = 2 × 12 = 3 × 8 = 4 × 6.",
      "So the factors of 24 are 1, 2, 3, 4, 6, 8, 12, 24.",
      qq=short("m7u01s4t01", "Write all the factors of 18, smallest first, separated by commas.", ["1, 2, 3, 6, 9, 18", "1,2,3,6,9,18", "/^\\s*1\\s*,\\s*2\\s*,\\s*3\\s*,\\s*6\\s*,\\s*9\\s*,\\s*18\\s*$/"],
               "Find the factor pairs: 1 × 18, 2 × 9, 3 × 6.", "1 × 18, 2 × 9, 3 × 6, so 1, 2, 3, 6, 9, 18.")),
    I("Common factors and the HCF",
      "A **common factor** divides both numbers.",
      table=[["Factors of 24", "**1, 2, 3, 4, 6**, 8, **12**, 24"], ["Factors of 36", "**1, 2, 3, 4, 6**, 9, **12**, 18, 36"]],
      then=["The common factors of 24 and 36 are 1, 2, 3, 4, 6 and 12. The biggest, **12**, is the **highest common factor (HCF)**.",
            "So Leo can make **12 bags**, each with 2 sweets and 3 stickers."]),
    Y("Spot the HCF",
      mcq("m7u01s4t02", "What is the HCF of 16 and 40?", [("8", True, "8 divides 16 and 40; 16 does not divide 40."), ("4", False, "4 is a common factor, but 8 is bigger."),
                                                     ("80", False, "80 is a common MULTIPLE."), ("16", False, "16 does not divide 40.")],
          "Test the factors of the smaller number, biggest first.", "Factors of 16: 16 (no), 8 (40 ÷ 8 = 5 ✓). HCF = 8.")),
    I("A quicker method",
      "Test the factors of the **smaller** number, starting with the **biggest**. The first one that divides the other number is the HCF.",
      "HCF of 18 and 45: factors of 18 from the top are 18 (45 ÷ 18 not whole), **9** (45 ÷ 9 = 5 ✓). HCF = 9.",
      "For three numbers, find the HCF of two, then the HCF of that answer and the third."),
    M("How do I find the HCF?",
      "List the factors of the smaller number.",
      "Start with the biggest and test whether it divides the other number(s).",
      "The first one that works is the HCF.",
      note="The HCF is never bigger than the smaller number. If the only common factor is 1, the HCF is 1."),
    W("Two numbers",
      "Find the HCF of 28 and 42.",
      [("Factors of 28: 1, 2, 4, 7, 14, 28", "factor pairs 1 × 28, 2 × 14, 4 × 7"), ("42 ÷ 28 no; 42 ÷ 14 = 3 ✓", "test from the biggest")],
      "14", check="28 = 2 × 14 and 42 = 3 × 14. ✓"),
    W("HCF of 1",
      "Find the HCF of 8 and 15.",
      [("Factors of 8: 1, 2, 4, 8", ""), ("15 ÷ 8, 15 ÷ 4, 15 ÷ 2 – none whole", ""), ("only 1 works", "")],
      "1", check="8 is even, 15 is odd and not a multiple of 2 or 4. ✓"),
    W("Three numbers",
      "Find the HCF of 30, 45 and 60.",
      [("HCF of 30 and 45 = 15", "factors of 30 from the top: 30 (no), 15 (45 ÷ 15 = 3 ✓)"), ("HCF of 15 and 60 = 15", "60 ÷ 15 = 4 ✓")],
      "15", check="15 divides 30, 45 and 60. ✓"),
    W("A real-life problem",
      "A floor is 120 cm by 84 cm. It is covered with equal square tiles, as large as possible, with no cutting. What is the side of each tile?",
      [("The tile side must divide 120 and 84", "a common factor"), ("as large as possible → HCF", ""), ("Factors of 84 from the top: 84 (no), 42 (no), 28 (no), 21 (no), 14 (no), 12 ✓", "120 ÷ 12 = 10")],
      "12 cm", check="120 ÷ 12 = 10 tiles and 84 ÷ 12 = 7 tiles along each side. ✓"),
    Y("Equal groups",
      num("m7u01s4t03", "A teacher has 32 pencils and 48 pens. She puts them into identical packs with nothing left over. What is the greatest number of packs?", 16,
          "Find the HCF of 32 and 48.", "Factors of 32 from the top: 32 (no), 16 (48 ÷ 16 = 3 ✓). HCF = 16 packs of 2 pencils and 3 pens.",
          errs=[(8, "8 works, but a bigger number does too."), (96, "96 is a common multiple, not a factor.")])),
    ER("A wrong 'highest'",
       "Find the HCF of 12 and 30.",
       ["Factors of 12: 1, 2, 3, 4, 6, 12", "Common factors with 30: 1, 2, 3", "HCF = 3"],
       1,
       "6 also divides 30 (30 ÷ 6 = 5), so it was missed.",
       [("Common factors: 1, 2, 3, 6", ""), ("HCF = 6", "")],
       "Find the first wrong line.", id="m7u01s4t04"),
    X("Giving a multiple",
      "The HCF divides both numbers, so it can't be bigger than the smaller number. If your answer is bigger, you found a multiple."),
    T("Use factor pairs",
      "Writing factors in pairs (1 × 28, 2 × 14, 4 × 7) makes sure you don't miss any."),
    K("What to remember",
      "A common factor divides both numbers; the HCF is the biggest.",
      "Test the factors of the smaller number from the top down.",
      "The HCF is at most the smaller number, and at least 1.",
      "Problems about 'largest equal groups' or 'biggest equal tiles' use the HCF."),
    stops=[
        (0, num("m7u01s4k01", "Before you go on: 24 sweets and 36 stickers go into identical bags with none left over. Greatest number of bags?", 12, "Find a number that divides both.", "12 divides 24 and 36.",
                errs=[(6, "6 works, but there is a bigger one."), (72, "72 is a common multiple.")])),
        (3, num("m7u01s4k02", "Find the HCF of 12 and 18.", 6, "Factors of 12 from the top.", "12 (no), 6 (18 ÷ 6 = 3 ✓).", errs=[(36, "That is the LCM."), (3, "3 works, but a bigger number does, too. Try the other factors of 12.")])),
        (9, num("m7u01s4k03", "Find the HCF of 20, 30 and 50.", 10, "HCF of 20 and 30 first.", "10, and 10 divides 50.")),
        (14, num("m7u01s4k04", "Quick check: find the HCF of 27 and 63.", 9, "Write the factors of 27, the biggest first. Which is the first that also divides 63?", "63 ÷ 9 = 7 ✓.", errs=[(3, "3 works, but a bigger number does, too. Try the other factors of 27.")])),
    ],
    practice={
        "req": [
            num("m7u01s4r01", "Find the HCF of 8 and 12.", 4, "", "4.", errs=[(24, "That is the LCM.")], obj="O4"),
            num("m7u01s4r02", "Find the HCF of 15 and 25.", 5, "", "5.", obj="O4"),
            num("m7u01s4r03", "Find the HCF of 9 and 14.", 1, "Any common factor except 1?", "1.", obj="O4"),
            num("m7u01s4r04", "Find the HCF of 24 and 60.", 12, "", "12.", obj="O4"),
            num("m7u01s4r05", "Find the HCF of 16, 24 and 40.", 8, "", "8.", obj="O4"),
            mcq("m7u01s4r06", "Which number is a common factor of 18 and 30 but NOT the HCF?", [("3", True, "3 divides both, but 6 is higher."), ("6", False, "6 is the HCF."), ("9", False, "9 does not divide 30.")],
                "Find the HCF first.", "HCF = 6; 3 is a smaller common factor.", obj="O4"),
            num("m7u01s4r07", "45 red and 60 blue beads are made into identical necklaces with none left over. Greatest number of necklaces?", 15, "HCF of 45 and 60.", "15.", obj="O4", skill="Problem solving"),
            explain("m7u01s4r08", "Explain how to find the HCF of 18 and 24.", [("factors of 18 listed / tested", ["factors? of 18|18, 9, 6|1, 2, 3, 6"]), ("6 is the biggest that divides 24", ["\\b6\\b"])],
                    2, "Factors of 18: 1, 2, 3, 6, 9, 18. From the top, 18 and 9 don't divide 24, but 6 does. HCF = 6.", "Test from the biggest factor.", obj="O4"),
        ],
        "prac": [
            num("m7u01s4p01", "Find the HCF of 42 and 70.", 14, "", "14.", obj="O4"),
            num("m7u01s4p02", "Find the HCF of 36 and 54.", 18, "", "18.", obj="O4"),
            num("m7u01s4p03", "A garden 48 m by 30 m is split into equal square plots, as large as possible. Side of each plot (m)?", 6, "HCF of 48 and 30.", "6 m.", obj="O4", skill="Problem solving"),
            mcq("m7u01s4p04", "The HCF of 20 and a number is 5. Which could the number be?", [("15", True, "HCF(20, 15) = 5."), ("10", False, "HCF(20, 10) = 10."), ("40", False, "HCF = 20."), ("12", False, "HCF = 4.")],
                "Test each.", "15.", diff="H", obj="O4"),
            num("m7u01s4p05", "Find the HCF of 25, 50 and 75.", 25, "", "25.", obj="O4"),
            mcq("m7u01s4p06", "Is the HCF of two different prime numbers always 1?", [("Yes", True, "Each prime's only factors are 1 and itself."), ("No", False, "Try 3 and 7.")], "", "Yes.", diff="H", obj="O4"),
            num("m7u01s4p07", "Find the HCF of 56 and 98.", 14, "", "14.", obj="O4"),
            num("m7u01s4p08", "Ribbons of 72 cm and 90 cm are cut into equal pieces, as long as possible, with no waste. Length of each piece (cm)?", 18, "HCF of 72 and 90.", "18 cm.", obj="O4", skill="Problem solving"),
        ],
        "adv": [
            num("m7u01s4a01", "* Advanced. The HCF of two numbers is 6 and their LCM is 36. One number is 12. What is the other?", 18, "HCF × LCM = product of the two numbers.", "6 × 36 = 216; 216 ÷ 12 = 18. Check: HCF(12, 18) = 6, LCM = 36.", diff="VH", obj="O4"),
            explain("m7u01s4a02", "* Advanced. Can the HCF of two numbers be bigger than both of them? Explain.", [("no", ["\\bno\\b|never|cannot"]), ("a factor is not bigger than the number", ["factor|divide|at most|not bigger|smaller"])],
                    2, "No. The HCF is a factor of each number, and a factor is never bigger than the number it divides.", "What do you know about the size of a factor?", obj="O4"),
            num("m7u01s4a03", "* Advanced. Find the smallest number bigger than 20 whose HCF with 20 is 4.", 24, "Try 21, 22, 23, …", "HCF(24, 20) = 4. (21 → 1, 22 → 2, 23 → 1.)", diff="H", obj="O4"),
            mcq("m7u01s4a04", "* Advanced. HCF or LCM? 'Two traffic lights change every 40 s and 60 s; when do they change together?'", [("LCM", True, "Happening together again → common multiple."), ("HCF", False, "Equal groups → HCF; together again → LCM.")],
                "Is the answer bigger or smaller than the numbers?", "LCM (120 s).", diff="H", obj="O4"),
            num("m7u01s4a05", "* Advanced. Find the HCF of 84, 126 and 210.", 42, "", "42.", diff="H", obj="O4"),
        ],
        "more": [
            num("m7u01s4m01", "Find the HCF of 10 and 35.", 5, "", "5.", obj="O4"),
            num("m7u01s4m02", "Find the HCF of 21 and 28.", 7, "", "7.", obj="O4"),
            num("m7u01s4m03", "Find the HCF of 32 and 80.", 16, "", "16.", obj="O4"),
            num("m7u01s4m04", "Find the HCF of 13 and 39.", 13, "", "13.", obj="O4"),
            num("m7u01s4m05", "Find the HCF of 44 and 66.", 22, "", "22.", obj="O4"),
            num("m7u01s4m06", "Find the HCF of 12, 18 and 30.", 6, "", "6.", obj="O4"),
        ],
    },
)

# =====================================================================================================
# 1.5 Tests for divisibility · 7Ni.05 (2, 3, 4, 5, 6, 8, 9, 10, 25)
# =====================================================================================================
NOTES[(1, "1.5")] = L(
    H("Equal teams",
      "**4716** people sign up for a charity run. The organisers want equal teams of 3, or of 4, or of 9.",
      "Which team sizes work with nobody left over? Can you decide without dividing? Try it before you read on."),
    R("Divisible",
      "A number is **divisible** by another if it divides with **no remainder**. 30 is divisible by 5 (30 ÷ 5 = 6), but not by 4 (30 ÷ 4 = 7 remainder 2).",
      qq=mcq("m7u01s5t01", "Is 46 divisible by 4?", [("No", True, "46 ÷ 4 = 11 remainder 2."), ("Yes", False, "4 × 11 = 44 and 4 × 12 = 48.")], "Is there a remainder?", "46 ÷ 4 = 11 remainder 2, so no.")),
    I("Tests using the last digits",
      "These tests only look at the **end** of the number:",
      table=[["Divisible by", "Test", "Example"], ["2", "last digit is even (0, 2, 4, 6, 8)", "538 ✓"], ["5", "last digit is 0 or 5", "1 235 ✓"], ["10", "last digit is 0", "4 760 ✓"],
             ["4", "the last two digits make a multiple of 4", "4 716: 16 ✓"], ["8", "the last three digits make a multiple of 8", "5 136: 136 ✓"], ["25", "ends in 00, 25, 50 or 75", "3 175 ✓"]],
      then=["Why do these work? 100 is divisible by 4 and by 25, so only the last two digits matter; 1000 is divisible by 8, so only the last three digits matter."]),
    I("Tests using the digit sum",
      "Add the digits. 4716 → 4 + 7 + 1 + 6 = **18**.",
      table=[["Divisible by", "Test", "4716?"], ["3", "digit sum is a multiple of 3", "18 ✓"], ["9", "digit sum is a multiple of 9", "18 ✓"], ["6", "divisible by 2 AND by 3", "even and 18 ✓"]],
      then=["So 4716 people can make teams of 3, 4, 6 or 9 – but not 5, 8 or 10."]),
    Y("Test a number",
      mcq("m7u01s5t02", "Which of these divides 2 346 exactly?", [("6", True, "It is even and 2 + 3 + 4 + 6 = 15, a multiple of 3."), ("4", False, "46 is not a multiple of 4."),
                                                         ("9", False, "Digit sum 15 is not a multiple of 9."), ("5", False, "It does not end in 0 or 5.")],
          "Use the tests: last digits for 4 and 5, digit sum for 9, both 2 and 3 for 6.", "2346 is even and its digit sum is 15 (a multiple of 3), so it is divisible by 6.")),
    M("How do I test divisibility?",
      "For 2, 5, 10: look at the last digit.",
      "For 4 and 25: look at the last two digits. For 8: the last three digits.",
      "For 3 and 9: add the digits.",
      "For 6: test 2 and 3."),
    W("Test one number for everything",
      "Is 7 560 divisible by 2, 3, 4, 5, 6, 8, 9, 10 and 25?",
      [("Last digit 0 → divisible by 2, 5, 10", ""), ("Last two digits 60: 60 ÷ 4 = 15 ✓; 60 is not 00, 25, 50, 75", "4 yes, 25 no"),
       ("Last three digits 560: 560 ÷ 8 = 70 ✓", "8 yes"), ("Digit sum 7 + 5 + 6 + 0 = 18", "3 yes, 9 yes, and so 6 yes")],
      "Divisible by 2, 3, 4, 5, 6, 8, 9 and 10 – not 25", check="7 560 ÷ 9 = 840. ✓"),
    W("A missing digit",
      "The number 52☐ is divisible by 3. What could the missing digit be?",
      [("Digit sum = 5 + 2 + ☐ = 7 + ☐", ""), ("7 + ☐ must be 9, 12 or 15", "multiples of 3 that are possible"), ("☐ = 2, 5 or 8", "")],
      "2, 5 or 8", check="522 ÷ 3 = 174, 525 ÷ 3 = 175, 528 ÷ 3 = 176. ✓"),
    W("Divisible by both",
      "Is 1 350 divisible by 25 and by 9?",
      [("Ends in 50 → divisible by 25", ""), ("Digit sum 1 + 3 + 5 + 0 = 9 → divisible by 9", "")],
      "Yes, both", check="1 350 ÷ 25 = 54 and 1 350 ÷ 9 = 150. ✓"),
    Y("Find the digit",
      num("m7u01s5t03", "The number 4☐8 is divisible by 9. What is the missing digit?", 6, "4 + ☐ + 8 must be a multiple of 9.", "4 + 8 = 12; 12 + 6 = 18. ☐ = 6. Check: 468 ÷ 9 = 52.",
          errs=[(3, "4 + 3 + 8 = 15 is a multiple of 3, but not of 9.")])),
    ER("Using the wrong test",
       "Is 3 418 divisible by 4?",
       ["3 418 is even.", "Every even number is divisible by 4.", "So 3 418 is divisible by 4."],
       1,
       "Being even only proves divisibility by 2. For 4, test the last two digits: 18 ÷ 4 = 4 remainder 2.",
       [("Last two digits: 18", ""), ("18 is not a multiple of 4", ""), ("So 3 418 is not divisible by 4", "")],
       "Find the first wrong line.", id="m7u01s5t04"),
    X("Last digit for 4",
      "A number ending in 4 is not always divisible by 4 (14, 34 are not). Use the last TWO digits."),
    T("Digit sum twice",
      "For a long number, add the digits, then add the digits of the answer: 98 784 → 36 → 9. Divisible by 9."),
    K("What to remember",
      "2, 5, 10: last digit. 4, 25: last two digits. 8: last three digits.",
      "3 and 9: digit sum.",
      "6: divisible by 2 and by 3.",
      "Use the tests to find factors and missing digits quickly."),
    stops=[
        (-1, mcq("m7u01s5k01", "Before you go on: 6 divides 12 and 3 divides 12. Does 'divisible by 3' always mean 'divisible by 6'?",
                 [("No", True, "9 is divisible by 3 but not by 6."), ("Yes", False, "Try 9 or 15.")], "Find an odd multiple of 3.", "9 is divisible by 3 but not 6, so no.")),
        (4, mcq("m7u01s5k02", "Which number is divisible by 4?", [("1 316", True, "16 is a multiple of 4."), ("1 318", False, "18 is not."), ("1 326", False, "26 is not."), ("1 334", False, "34 is not.")],
                "Last two digits.", "16 ÷ 4 = 4.")),
        (9, num("m7u01s5k03", "The number 73☐ is divisible by 5 and by 2. What is the missing digit?", 0, "Divisible by 10.", "Ends in 0.", errs=[(5, "735 is odd, so not divisible by 2.")])),
        (14, mcq("m7u01s5k04", "Quick check: is 2 475 divisible by 25?", [("Yes", True, "It ends in 75."), ("No", False, "Endings 00, 25, 50, 75 all work.")], "Last two digits.", "Ends in 75 → yes.")),
    ],
    practice={
        "req": [
            grid("m7u01s5r01", "Is 3 528 divisible by each number?", ["Yes", "No"], [("2", "Yes"), ("3", "Yes"), ("5", "No"), ("8", "Yes")],
                 "Last digit for 2 and 5, digit sum for 3, last three digits for 8.", "Even ✓; 3+5+2+8 = 18 ✓; ends in 8, not 0/5 ✗; 528 ÷ 8 = 66 ✓.", obj="O5"),
            mcq("m7u01s5r02", "Which number is divisible by 9?", [("5 184", True, "5+1+8+4 = 18."), ("5 149", False, "Digit sum 19."), ("4 181", False, "Digit sum 14."), ("7 302", False, "Digit sum 12.")],
                "Digit sum must be a multiple of 9.", "5 184: 18 ✓.", obj="O5"),
            num("m7u01s5r03", "The number 2☐4 is divisible by 3. What is the smallest possible missing digit?", 0, "2 + ☐ + 4 must be a multiple of 3.", "6 is already a multiple of 3, so ☐ = 0 works (204).", obj="O5"),
            mcq("m7u01s5r04", "Which is divisible by 6?", [("4 302", True, "Even and digit sum 9."), ("4 305", False, "Odd."), ("4 303", False, "Odd."), ("4 304", False, "Digit sum 11.")], "Even AND digit sum multiple of 3.", "4 302.", obj="O5"),
            mcq("m7u01s5r05", "Which is divisible by 8?", [("6 120", True, "120 ÷ 8 = 15."), ("6 140", False, "140 ÷ 8 = 17.5."), ("6 100", False, "100 ÷ 8 = 12.5."), ("6 012", False, "12 ÷ 8 is not whole.")],
                "Last three digits.", "120 ÷ 8 = 15.", obj="O5"),
            grid("m7u01s5r06", "Divisible by 25?", ["Yes", "No"], [("1 425", "Yes"), ("2 040", "No"), ("3 350", "Yes"), ("5 205", "No")], "Ends in 00, 25, 50 or 75?", "1 425 ✓, 2 040 ✗, 3 350 ✓, 5 205 ✗.", obj="O5"),
            num("m7u01s5r07", "642 students are put into equal groups of 3, 4, 5 or 6. How many of these group sizes work with nobody left over?", 2, "Test each.",
                "3: digit sum 12 ✓. 4: 42 ✗. 5: ✗. 6: even + 3 ✓. So 2 sizes (3 and 6).", obj="O5", skill="Problem solving"),
            explain("m7u01s5r08", "Explain how you know 1 236 is divisible by 4 without dividing it.", [("look at the last two digits 36", ["36|last two"]), ("36 is a multiple of 4", ["multiple of 4|36 ?÷ ?4|9 ?× ?4|4 ?× ?9"])],
                    2, "100 is divisible by 4, so only the last two digits matter: 36 = 4 × 9, so 1 236 is divisible by 4.", "Which digits matter for 4?", obj="O5"),
        ],
        "prac": [
            num("m7u01s5p01", "The number 3☐1 is divisible by 9. Missing digit?", 5, "3 + ☐ + 1 = 9 or 18.", "3 + 5 + 1 = 9.", obj="O5"),
            num("m7u01s5p02", "The number 8☐0 is divisible by 4. What is the LARGEST possible missing digit?", 8, "Look at the last two digits, ☐0. Which of 00, 10, …, 90 are multiples of 4?",
                "00, 20, 40, 60, 80 are multiples of 4, so the largest digit is 8 (880 ÷ 4 = 220).", errs=[(9, "90 is not a multiple of 4.")], obj="O5"),
            mcq("m7u01s5p03", "A number is divisible by both 4 and 9. Which must it also be divisible by?", [("36", True, "4 and 9 share no factor except 1, so 4 × 9 = 36."), ("8", False, "12 is divisible by 4 but not 8."), ("27", False, "36 is not divisible by 27.")],
                "Think about 36.", "Since 4 and 9 have HCF 1, the number is a multiple of 36.", diff="H", obj="O5"),
            num("m7u01s5p04", "What is the smallest number greater than 1000 that is divisible by 9?", 1008, "1 + 0 + 0 + 8 = 9.", "1008.", obj="O5"),
            grid("m7u01s5p05", "Is 9 072 divisible by each number?", ["Yes", "No"], [("4", "Yes"), ("6", "Yes"), ("9", "Yes"), ("25", "No")], "Use the tests.", "72 ✓; even, digit sum 18 ✓; 18 ✓; ends 72 ✗.", obj="O5"),
            num("m7u01s5p06", "How many of the numbers 120, 125, 130, 135, 140 are divisible by 3?", 2, "Digit sums.", "120 (3) ✓, 135 (9) ✓: 2 numbers.", obj="O5"),
            mcq("m7u01s5p07", "Amy says: 'A number divisible by 2 and by 4 is divisible by 8.' Is she right?", [("No", True, "12 is divisible by 2 and 4, but not 8."), ("Yes", False, "Try 12.")],
                "Find a counter-example.", "12 is a counter-example.", diff="H", obj="O5"),
            num("m7u01s5p08", "Tins are packed in boxes of 8. Is 4 248 a whole number of boxes? Enter the number of boxes, or 0 if not.", 531, "248 ÷ 8.", "248 ÷ 8 = 31, so yes: 4 248 ÷ 8 = 531.", obj="O5"),
        ],
        "adv": [
            num("m7u01s5a01", "* Advanced. 5☐2☐ is divisible by 10 and by 9. What is the first missing digit?", 2, "Ends in 0; digit sum 5 + ☐ + 2 + 0 must be 9 or 18.", "5 + 2 + 2 + 0 = 9 → 5220.", diff="VH", obj="O5"),
            mcq("m7u01s5a02", "* Advanced. Why does the test for 3 work for 4 716?", [("4716 = 4×999 + 7×99 + 1×9 + (4+7+1+6), and the first parts are all multiples of 3", True, ""),
                                                                                ("Because 4 716 is even", False, "Being even is about 2."), ("Because 16 is a multiple of 4", False, "That is the test for 4.")],
                "Think about 1000 = 999 + 1, 100 = 99 + 1, 10 = 9 + 1.", "Each place value is a multiple of 9 plus 1, so the remainder comes only from the digit sum.", diff="VH", obj="O5"),
            num("m7u01s5a03", "* Advanced. Find the largest three-digit number divisible by 25 and by 4.", 900, "Divisible by 100.", "Divisible by 4 and 25 → by 100: 900.", diff="H", obj="O5"),
            explain("m7u01s5a04", "* Advanced. Is a number divisible by 3 and by 6 always divisible by 18? Explain.", [("no", ["\\bno\\b|not always"]), ("counter-example: 6 or 12 or 24 or 30", ["\\b(6|12|24|30|42|48)\\b"])],
                    2, "No. 12 is divisible by 3 and 6 but not by 18 (3 and 6 share the factor 3).", "Try 12.", obj="O5"),
            num("m7u01s5a05", "* Advanced. How many two-digit numbers are divisible by 25?", 3, "List them.", "25, 50, 75.", diff="H", obj="O5"),
        ],
        "more": [
            mcq("m7u01s5m01", "Is 7 125 divisible by 25?", [("Yes", True, "Ends in 25."), ("No", False, "")], "", "Yes.", obj="O5"),
            mcq("m7u01s5m02", "Is 2 718 divisible by 9?", [("Yes", True, "2+7+1+8 = 18."), ("No", False, "")], "", "Yes.", obj="O5"),
            mcq("m7u01s5m03", "Is 5 314 divisible by 4?", [("No", True, "14 is not a multiple of 4."), ("Yes", False, "")], "", "No.", obj="O5"),
            mcq("m7u01s5m04", "Is 9 336 divisible by 6?", [("Yes", True, "Even, digit sum 21."), ("No", False, "")], "", "Yes.", obj="O5"),
            num("m7u01s5m05", "7☐5 is divisible by 3. Smallest missing digit?", 0, "7 + ☐ + 5 = 12, 15, 18.", "705 (12).", obj="O5"),
            mcq("m7u01s5m06", "Is 3 104 divisible by 8?", [("Yes", True, "104 ÷ 8 = 13."), ("No", False, "")], "", "Yes.", obj="O5"),
        ],
    },
)

# =====================================================================================================
# 1.6 Square roots and cube roots · 7Ni.06 (squares to 20², cubes to 5³, roots, estimating)
# =====================================================================================================
NOTES[(1, "1.6")] = L(
    H("A square garden",
      "A square garden has an area of **169 m²**. How long is each side?",
      "A cube-shaped box holds **64** small cubes. How many small cubes long is each edge? Try both before you read on."),
    R("Squares and cubes",
      "A **square number** is a number times itself: 7 × 7 = 49. We write 7² = 49 ('7 squared'). The small 2 is called an **index**.",
      "A **cube number** is a number times itself three times: 4 × 4 × 4 = 64, written 4³ ('4 cubed').",
      qq=num("m7u01s6t01", "Work out 3³.", 27, "3 × 3 × 3.", "3 × 3 = 9, 9 × 3 = 27.", errs=[(9, "That is 3²."), (6, "3³ means 3 × 3 × 3, not 3 + 3 or 3 × 2.")])),
    I("Square roots",
      "The **square root** undoes squaring. Because 13² = 169, the square root of 169 is 13. We write **√169 = 13**.",
      table=[["n", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20"], ["n²", "121", "144", "169", "196", "225", "256", "289", "324", "361", "400"]],
      then=["Learn these squares to 20 × 20: they let you find square roots instantly. The garden's sides are 13 m."]),
    I("Cube roots",
      "The **cube root** undoes cubing. Because 4³ = 64, the cube root of 64 is 4. We write **∛64 = 4**.",
      table=[["n", "1", "2", "3", "4", "5"], ["n³", "1", "8", "27", "64", "125"]],
      then=["So the box has edges of 4 small cubes."]),
    Y("Square or cube root?",
      mcq("m7u01s6t02", "What is ∛125?", [("5", True, "5 × 5 × 5 = 125."), ("25", False, "25 × 25 is not 125; you need a number cubed."), ("11", False, "11² = 121."), ("41.7", False, "Not ÷ 3.")],
          "Which number cubed makes 125?", "5³ = 125, so ∛125 = 5.")),
    I("Estimating a square root",
      "√50 is not a whole number. Find the two square numbers either side: 49 = 7² and 64 = 8².",
      "50 is between 49 and 64, so **√50 is between 7 and 8** – and very close to 7, because 50 is very close to 49."),
    M("How do I find or estimate a root?",
      "For √n, ask: which number times itself gives n? For ∛n: which number cubed gives n?",
      "If n is not a square (or cube) number, find the square (or cube) numbers just below and above it.",
      "The root is between their roots; decide which it is closer to."),
    W("Using roots in a calculation",
      "Work out √81 + ∛8.",
      [("√81 = 9", "9 × 9 = 81"), ("∛8 = 2", "2 × 2 × 2 = 8"), ("9 + 2 = 11", "")],
      "11", check="Square and cube first, then add. ✓"),
    W("Estimating",
      "Between which two consecutive integers is √90? Which is it closer to?",
      [("81 = 9² and 100 = 10²", "the squares either side of 90"), ("90 is between 81 and 100", ""), ("90 − 81 = 9, 100 − 90 = 10", "90 is a little closer to 81")],
      "Between 9 and 10, slightly closer to 9", check="9.5² = 90.25, so √90 is just below 9.5. ✓"),
    W("A real-life square root",
      "A square tablecloth has area 2.25 m². How long is each side?",
      [("2.25 m² = 22 500 cm²", "or think 1.5 × 1.5"), ("15 × 15 = 225, so 1.5 × 1.5 = 2.25", "")],
      "1.5 m", check="1.5 × 1.5 = 2.25. ✓"),
    W("Equivalent statements",
      "Write 17² = 289 as a square-root statement, and 5³ = 125 as a cube-root statement.",
      [("√289 = 17", "square root undoes squaring"), ("∛125 = 5", "cube root undoes cubing")],
      "√289 = 17 and ∛125 = 5"),
    Y("Closest integer",
      num("m7u01s6t03", "Which integer is closest to √150?", 12, "Find the squares either side of 150.", "12² = 144 and 13² = 169. 150 is closer to 144, so 12.",
          errs=[(13, "169 is 19 away from 150; 144 is only 6 away."), (75, "Square root is not halving.")])),
    ER("Halving is not square rooting",
       "Find √64.",
       ["√64 means half of 64.", "64 ÷ 2 = 32", "√64 = 32"],
       0,
       "The square root is the number that multiplies by ITSELF to give 64. 8 × 8 = 64.",
       [("8 × 8 = 64", ""), ("√64 = 8", "")],
       "Find the first wrong line.", id="m7u01s6t04"),
    X("Mixing up ² and × 2",
      "5² = 5 × 5 = 25, not 5 × 2 = 10. 2³ = 8, not 6."),
    T("Know the lists",
      "Squares to 20² and cubes to 5³ come up all the time. Learn them like times tables."),
    K("What to remember",
      "n² = n × n; n³ = n × n × n.",
      "√ undoes squaring, ∛ undoes cubing.",
      "Squares to 400 (20²) and cubes to 125 (5³) are worth knowing by heart.",
      "To estimate √n, use the square numbers either side."),
    stops=[
        (0, num("m7u01s6k01", "Before you go on: a square garden has area 169 m². Length of each side (m)?", 13, "Which number times itself makes 169?", "13 × 13 = 169.",
                errs=[(84.5, "Square root is not halving."), (42.25, "Divide? No – find the number times itself.")])),
        (4, num("m7u01s6k02", "Find √144.", 12, "Which number times itself?", "12 × 12 = 144.", errs=[(72, "Not half.")])),
        (9, num("m7u01s6k03", "Work out √49 − ∛27.", 4, "Roots first.", "7 − 3 = 4.")),
        (15, num("m7u01s6k04", "Quick check: find ∛64 + 2².", 8, "∛64 = 4; 2² = 4.", "4 + 4 = 8.")),
    ],
    practice={
        "req": [
            num("m7u01s6r01", "Work out 15².", 225, "15 × 15.", "225.", errs=[(30, "15² = 15 × 15.")], obj="O6"),
            num("m7u01s6r02", "Find √196.", 14, "", "14 × 14 = 196.", obj="O6"),
            num("m7u01s6r03", "Work out 5³.", 125, "5 × 5 × 5.", "125.", errs=[(15, "5³ = 5 × 5 × 5.")], obj="O6"),
            num("m7u01s6r04", "Find ∛8.", 2, "", "2³ = 8.", obj="O6"),
            num("m7u01s6r05", "Which integer is closest to √40?", 6, "36 and 49.", "40 is closer to 36: 6.", obj="O6"),
            table("m7u01s6r06", "Complete the table.", ["n", "16", "18", "20"], [["n²", [256], [324], [400]]], "Multiply each by itself.", "256, 324, 400.", obj="O6"),
            num("m7u01s6r07", "Work out √100 − √36.", 4, "Roots first.", "10 − 6 = 4.", errs=[(8, "√64 is not √100 − √36.")], obj="O6"),
            mcq("m7u01s6r08", "√70 is between …", [("8 and 9", True, "64 < 70 < 81."), ("7 and 8", False, "8² = 64 < 70."), ("35 and 36", False, "Not halving."), ("9 and 10", False, "9² = 81 > 70.")],
                "Find the squares either side.", "64 < 70 < 81.", obj="O6"),
        ],
        "prac": [
            num("m7u01s6p01", "Find √361.", 19, "", "19.", obj="O6"),
            num("m7u01s6p02", "Find ∛27 × √16.", 12, "", "3 × 4 = 12.", obj="O6"),
            num("m7u01s6p03", "A cube has volume 125 cm³. Edge length (cm)?", 5, "∛125.", "5.", obj="O6", skill="Problem solving"),
            num("m7u01s6p04", "A square has area 289 cm². Perimeter (cm)?", 68, "Side first.", "Side 17; perimeter 4 × 17 = 68.", errs=[(17, "That is the side; find the perimeter.")], obj="O6", skill="Problem solving"),
            mcq("m7u01s6p05", "Which is bigger: 2⁵ or 5²?", [("2⁵ = 32", True, "5² = 25."), ("5² = 25", False, "2⁵ = 32."), ("They are equal", False, "")], "Work both out.", "32 > 25.", obj="O6"),
            num("m7u01s6p06", "Which integer is closest to √200?", 14, "196 and 225.", "200 is closer to 196: 14.", obj="O6"),
            mcq("m7u01s6p07", "Which number is both a square number and a cube number?", [("64", True, "8² and 4³."), ("16", False, "Not a cube."), ("27", False, "Not a square."), ("125", False, "Not a square.")],
                "Check both lists.", "64 = 8² = 4³.", diff="H", obj="O6"),
            explain("m7u01s6p08", "Show that √215 is between 14 and 15.", [("14² = 196", ["196"]), ("15² = 225", ["225"]), ("215 between 196 and 225", ["between|<"])],
                    2, "14² = 196 and 15² = 225. 196 < 215 < 225, so √215 is between 14 and 15.", "Square 14 and 15.", obj="O6"),
        ],
        "adv": [
            num("m7u01s6a01", "* Advanced. How many square numbers are between 50 and 300?", 10, "From 8² = 64 to 17² = 289.", "8² … 17²: 10 numbers.", diff="H", obj="O6"),
            explain("m7u01s6a02", "* Advanced. Explain why every square number has an odd number of factors.", [("factors come in pairs", ["pair"]), ("the square root pairs with itself", ["itself|same|square root|repeated|twice"])],
                    2, "Factors come in pairs (a × b), but for a square number one pair is the square root times itself, which counts once – so the total is odd.", "List the factors of 36 in pairs.", obj="O6"),
            num("m7u01s6a03", "* Advanced. Find the smallest whole number n so that n² is bigger than 500.", 23, "22² = 484.", "22² = 484 < 500, 23² = 529.", diff="H", obj="O6"),
            mcq("m7u01s6a04", "* Advanced. ∛100 is between …", [("4 and 5", True, "64 < 100 < 125."), ("9 and 10", False, "That is √100 region."), ("33 and 34", False, "Not dividing by 3.")], "Cubes either side.", "4³ = 64, 5³ = 125.", diff="H", obj="O6"),
            num("m7u01s6a05", "* Advanced. A square photo has area 0.64 m². Side length (m)?", 0.8, "0.8 × 0.8.", "0.8 m.", errs=[(0.08, "0.08² = 0.0064.")], diff="H", obj="O6"),
        ],
        "more": [
            num("m7u01s6m01", "Work out 12².", 144, "", "144.", obj="O6"),
            num("m7u01s6m02", "Find √121.", 11, "", "11.", obj="O6"),
            num("m7u01s6m03", "Work out 4³.", 64, "", "64.", obj="O6"),
            num("m7u01s6m04", "Find √400.", 20, "", "20.", obj="O6"),
            num("m7u01s6m05", "Find ∛1.", 1, "", "1.", obj="O6"),
            num("m7u01s6m06", "Which integer is closest to √60?", 8, "49 and 64.", "60 is closer to 64.", obj="O6"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): number lines with the jump drawn (not where it lands), prime factors in
# Venn diagrams for LCM and HCF, squares and cubes for powers and roots. Divisibility (1.5) stays text: the digits are the evidence.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, hop_line, pf_venn, num_of, steps
_N = r"\(?[−-]?\d+\)?"


def _pic(q):
    p = q["prompt"]
    m = _re.match(rf"^Work out ({_N}) ([+−]) ({_N})\.$", p)
    if m:
        a, op, b = num_of(m[1]), m[2], num_of(m[3])
        return hop_line(a, b if op == "+" else -b, f"{op} {m[3]}"), p.replace("Work out", "Use the number line. Work out", 1)
    m = _re.match(rf"^Work out ({_N}) × ({_N})\.$", p)
    if m:
        a, b = num_of(m[1]), num_of(m[2])
        if (a < 0) != (b < 0):
            n, by = (a, b) if a > 0 else (b, a)
            if n <= 12: return hop_line(0, by, f"{n} jumps of {by}".replace("-", "−"), n=n), p.replace("Work out", "The number line shows the jumps. Work out", 1)
    m = _re.match(rf"^Work out ({_N}) ÷ ({_N})\.$", p)
    if m:
        a, b = num_of(m[1]), num_of(m[2])
        if b > 0 and a < 0 and b <= 12 and a % b == 0: return hop_line(0, a // b, f"{a} in {b} equal jumps".replace("-", "−"), n=b), p.replace("Work out", "The number line shows the division as equal jumps. Work out", 1)
    m = _re.search(rf"(?:Find the missing number|Find ☐): ({_N}|☐) × ({_N}|☐) = ({_N})\.$", p)
    if m:
        k = num_of(m[2] if m[1] == "☐" else m[1]); t = num_of(m[3])
        if 0 < k <= 12 and t % k == 0: return hop_line(0, t // k, f"{k} equal jumps of ☐", n=k)
    m = _re.match(rf"^Work out ({_N}) ([+−]) ({_N}) ([+−]) ({_N})\.$", p)
    if m:
        a, b, c = num_of(m[1]), num_of(m[3]), num_of(m[5]); b = b if m[2] == "+" else -b; c = c if m[4] == "+" else -c
        f = hop_line(a, b, f"{m[2]} {m[3]}"); f["hops"].append({"from": a + b, "by": c, "label": f"{m[4]} {m[5]}"})
        lo, hi = min(a, a + b, a + b + c, 0) - 2, max(a, a + b, a + b + c, 0) + 2; f.update({"min": lo, "max": hi, "step": 1 if hi - lo <= 24 else 5}); return f
    m = _re.search(r"([√∛])(\d+) is between", p)
    if m:
        n, r = int(m[2]), (2 if m[1] == "√" else 3); k = int(round(n ** (1 / r), 9)); k = k if (k + 1) ** r > n else k + 1
        while k ** r > n: k -= 1
        lo, hi = k ** r, (k + 1) ** r; sup = "²" if r == 2 else "³"
        return {"kind": "numline", "min": lo, "max": hi, "bare": True, "ticks": [[lo, f"{lo} = {k}{sup}"], [hi, f"{hi} = {k + 1}{sup}"], [n, str(n)]], "marks": [n]}
    m = _re.search(r"(LCM|HCF|lowest common multiple|highest common factor) of (\d+) and (\d+)\.$", p)
    if m and int(m[2]) > 1 and int(m[3]) > 1:
        return pf_venn(int(m[2]), int(m[3])), f"The Venn diagram shows the prime factors of {m[2]} and {m[3]}. " + p
    m = _re.match(r"^Work out (\d+)²\.$", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [f"{m[1]} cm", f"{m[1]} cm", "", ""], "right": [0, 1, 2, 3], "note": "Area = ?"}, f"The square has sides of {m[1]} cm. Work out {m[1]}² to find its area (cm²)."
    m = _re.match(r"^Find √(\d+)\.$", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["?", "", "", ""], "right": [0, 1, 2, 3], "note": f"Area = {m[1]} cm²"}, f"The square has an area of {m[1]} cm². Find √{m[1]}, the length of its side (cm)."
    m = _re.match(r"^Work out (\d)³\.$", p)
    if m: return {"kind": "solid", "solid": "cuboid", "labels": {"a": f"{m[1]} cm", "b": f"{m[1]} cm", "c": f"{m[1]} cm"}}, f"The cube has edges of {m[1]} cm. Work out {m[1]}³ to find its volume (cm³)."
    m = _re.match(r"^Find ∛(\d+)\.$", p)
    if m and m[1] != "1": return {"kind": "solid", "solid": "cuboid", "labels": {"a": "?", "b": "?", "c": "?"}}, f"A cube has a volume of {m[1]} cm³. Find ∛{m[1]}, the length of its edges (cm)."
    m = _re.match(r"^Which integer is closest to √(\d+)\?$", p)
    if m:
        n = int(m[1]); k = int(n ** 0.5); lo, hi = k * k, (k + 1) ** 2
        return {"kind": "numline", "min": lo, "max": hi, "bare": True, "ticks": [[lo, f"{lo} = {k}²"], [hi, f"{hi} = {k + 1}²"], [n, str(n)]], "marks": [n]}, p
    return None


add_figs(NOTES, {   # word problems: the picture holds the numbers to work with
    "m7u01s1r07": (hop_line(-14, 9, "rises 9 m"), "A diver is at −14 m. She rises 9 m (the jump on the number line). What is her new depth (in metres, use a negative number)?"),
    "m7u01s1p04": {"kind": "numline", "min": -5, "max": 9, "marks": [-3, 7]},
    "m7u01s1p07": {"kind": "numline", "min": -40, "max": 20, "step": 5, "hops": [{"from": -35, "by": 50, "label": "+50"}, {"from": 15, "by": -28, "label": "−28"}]},
    "m7u01s1m05": hop_line(-120, -45, "dives 45 m"),
    "m7u01s2p02": hop_line(0, -4, "9 jumps of −4", n=9),
    "m7u01s2p06": {"kind": "thermometer", "min": -15, "max": 10, "value": 5, "minor": 1, "major": 5},
    "m7u01s3r07": (pf_venn(12, 18), "The Venn diagram shows the prime factors of 12 and 18. Pencils come in boxes of 12 and erasers in boxes of 18. What is the smallest number of each so that there are the same number of pencils and erasers?"),
    "m7u01s3p03": pf_venn(60, 90),
    "m7u01s4r07": pf_venn(45, 60),
    "m7u01s4p03": dict(pf_venn(48, 30), sets=["Prime factors of 48", "Prime factors of 30"]),
    "m7u01s4p08": pf_venn(72, 90),
    "m7u01s6p03": {"kind": "solid", "solid": "cuboid", "labels": {"a": "?", "b": "?", "c": "?"}},
    "m7u01s6p04": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["?", "", "", ""], "right": [0, 1, 2, 3], "note": "Area = 289 cm²"},
    "m7u01s6a05": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["?", "", "", ""], "right": [0, 1, 2, 3], "note": "Area = 0.64 m²"},
    # show your working: two steps, either order
    "m7u01s1p07": steps("m7u01s1p07", "A bank account has −$35. $50 is paid in, then $28 is taken out. What is the balance in dollars? Show your working.", -13, [[15, -13]],
                        ["−35 + 50 = 15", "15 − 28 = −13"], "Paid in means add; taken out means subtract.", "−35 + 50 = 15, then 15 − 28 = −13. The balance is −$13.",
                        traps=[(13, "Check the sign: is the account still in debt?")], unit="$", diff="M", obj="O1",
                        fig={"kind": "numline", "min": -40, "max": 20, "step": 5, "hops": [{"from": -35, "by": 50, "label": "+50"}, {"from": 15, "by": -28, "label": "−28"}]}),
    "m7u01s4p03": steps("m7u01s4p03", "A garden 48 m by 30 m is split into equal square plots, as large as possible, with nothing left over. How long is the side of each plot (m)? Show your working.", 6, [[6]],
                        ["48 = 2 × 2 × 2 × 2 × 3", "30 = 2 × 3 × 5", "HCF = 2 × 3 = 6"], "The side must divide both 48 and 30: find their highest common factor.", "HCF(48, 30) = 2 × 3 = 6, so the plots are 6 m by 6 m.",
                        traps=[(240, "240 is the LCM. Does a 240 m plot fit inside the garden?"), (2, "2 divides both, but is it the largest number that does?")], unit="m", diff="M", obj="O4",
                        fig=pf_venn(48, 30)),
})
auto_figs(NOTES, _pic)


def test_pic(q):
    """the same pictures for Unit Test questions (build_maths.py calls this for each test question without a figure)"""
    r = _pic(q)
    if r is None:
        m = _re.search(r"(\\d+) (?:\\w+ ){0,3}?(?:and|,) (\\d+) (\\w+)(?: and (\\d+) \\w+)?\\. (?:They are put|She puts)", q["prompt"])
        m2 = _re.search(r"every (\\d+) minutes and the other every (\\d+) min", q["prompt"])
        if m2: return pf_venn(int(m2[1]), int(m2[2]))
        m3 = _re.search(r"between (−?\\d+) °C and (−?\\d+) °C", q["prompt"])
        if m3: a, b = num_of(m3[1]), num_of(m3[2]); return {"kind": "thermometer", "min": min(a, b) - 5, "max": max(a, b) + 5, "value": max(a, b), "minor": 1, "major": 5}
        p = q["prompt"]; B = lambda *rows: {"kind": "bars", "rows": list(rows)}
        m4 = _re.match(r"^Work out (\d+) \+ (\d+) × (\d+)\.$", p)
        if m4 and int(m4[2]) <= 9: return B({"segs": [{"t": m4[1], "w": 1.2, "c": 1}] + [{"t": m4[3], "w": 1}] * int(m4[2])})
        m4 = _re.match(r"^Work out (\d+) ÷ \((\d+) \+ (\d+)\)\.$", p)
        if m4 and int(m4[2]) + int(m4[3]) <= 9: return B({"segs": [{"t": "?", "w": 1}] * (int(m4[2]) + int(m4[3])), "total": m4[1]})
        m4 = _re.search(r"has (\d+) \w+, (\d+) \w+ and (\d+) \w+\. They are put into identical", p)
        if m4: return {"kind": "venn", "sets": [f"Prime factors of {m4[1]}", f"Prime factors of {m4[2]}"], **{k: v for k, v in pf_venn(int(m4[1]), int(m4[2])).items() if k in ("a", "ab", "b")}}, p + f" (The Venn diagram shows the first two numbers; {m4[3]} = " + " × ".join(map(str, __import__("maths_notes_v4.kit4", fromlist=["primes_of"]).primes_of(int(m4[3])))) + ".)"
        m4 = _re.search(r"has (\d+) \w+ and (\d+) \w+\. She puts them into identical", p)
        if m4: return pf_venn(int(m4[1]), int(m4[2]))
        m4 = _re.search(r"How many groups of (\d+) are there in (\d+)", p)
        if m4: return B({"segs": [{"t": m4[1], "w": 1}] * 6 + [{"t": "…", "w": 2, "c": 4}], "total": m4[2]})
        m4 = _re.search(r"Find the LCM of (\d+), (\d+) and (\d+)", p)
        if m4: return {"kind": "venn", "sets": [f"Prime factors of {m4[1]}", f"Prime factors of {m4[2]}"], **{k: v for k, v in pf_venn(int(m4[1]), int(m4[2])).items() if k in ("a", "ab", "b")}}, p + f" (The Venn diagram shows {m4[1]} and {m4[2]}; {m4[3]} = " + " × ".join(map(str, __import__("maths_notes_v4.kit4", fromlist=["primes_of"]).primes_of(int(m4[3])))) + ".)"
    return r


def _pf_table(*ns):   # prime factorisations to work from (three or more numbers do not fit a Venn diagram)
    from maths_notes_v4.kit4 import primes_of
    return {"head": ["Number", "Product of primes"], "rows": [[str(n), " × ".join(map(str, primes_of(n)))] for n in ns]}


for _qid, _ns in {"m7u01s3r05": (2, 3, 8), "m7u01s3p04": (4, 9, 12), "m7u01s3p06": (2, 3, 4, 5), "m7u01s3m04": (2, 5, 7), "m7u01s4r05": (16, 24, 40),
                  "m7u01s4p05": (25, 50, 75), "m7u01s4a05": (84, 126, 210), "m7u01s4m06": (12, 18, 30)}.items():
    for _les in NOTES.values():
        for _lst in (_les.get("practice") or {}).values():
            for _q in _lst:
                if _q["id"] == _qid: _q["data"] = _pf_table(*_ns)
add_figs(NOTES, {
    "m7u01s1p08": hop_line(-8, 8, "− (−8)"),
    "m7u01s1a03": {"kind": "thermometer", "min": -10, "max": 10, "value": 5, "minor": 1, "major": 5},
    "m7u01s1m06": {"kind": "numline", "min": -1000, "max": 9000, "step": 1000, "marks": [-430, 8849]},
    "m7u01s2p03": {"kind": "numline", "min": -32, "max": 2, "step": 5, "hops": [{"from": 0, "by": -3, "n": 10, "label": "10 × (−3)"}, {"from": -30, "by": 7, "label": "+7"}]},
    "m7u01s2m07": hop_line(0, -3, "8 hours of −3", n=8),
    "m7u01s1p03": ({"kind": "numline", "min": -2, "max": 12, "hops": [{"from": 4, "by": 6, "label": "− ☐"}]}, "The number line shows 4 − ☐ = 10: subtracting ☐ moved 6 to the RIGHT. Find the missing number ☐."),
    "m7u01s6a01": {"kind": "numline", "min": 50, "max": 300, "bare": True, "ticks": [[50, "50"], [300, "300"]], "marks": [50, 300]},
    "m7u01s2r06": {"kind": "numline", "min": -10, "max": 2, "hops": [{"from": 0, "by": -5, "label": "−5"}, {"from": -5, "by": -3, "label": "−3"}]},
    "m7u01s1p09": hop_line(3, 4, "− (−4)"),
    "m7u01s2p09": hop_line(0, -5, "4 equal jumps", n=4),
    "m7u01s3r06": pf_venn(6, 10),
    "m7u01s3r08": pf_venn(8, 20),
    "m7u01s4r06": pf_venn(18, 30),
    "m7u01s4r08": pf_venn(18, 24),
    "m7u01s6p08": {"kind": "numline", "min": 196, "max": 225, "bare": True, "ticks": [[196, "196 = 14²"], [225, "225 = 15²"], [215, "215"]], "marks": [215]},
    "m7u01s6a03": {"kind": "numline", "min": 484, "max": 529, "bare": True, "ticks": [[484, "22² = 484"], [500, "500"], [529, "23² = ?"]], "marks": [500]},
})


def _tpic(q):
    """Unit Test prompts: squares and cubes labelled by area or volume (sides left for the learner); a number's digits as cards
    for divisibility; points on a number line or thermometer scale (no jumps drawn)"""
    p = q["prompt"]
    m = _re.match(r"^Work out ((?:[√∛]\d+ ?[+−]? ?)+)\.$", p)
    if m:
        terms = _re.findall(r"([√∛])(\d+)", m[1]); sq = [n for r, n in terms if r == "√"]; cu = [n for r, n in terms if r == "∛"]
        rows = ([["Square: area"] + sq, ["side"] + ["?"] * len(sq)] if sq else []) + ([["Cube: volume"] + cu, ["edge"] + ["?"] * len(cu)] if cu else [])
        return {"kind": "ctable", "rows": rows, "side": True}
    m = _re.search(r"√(\d+) \+ ∛(\d+)", p)
    if m: return {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [3, 0], [3, 3], [0, 3]], "s": ["?", "", "", ""], "note": f"area {m[1]}"}, {"kind": "solid", "solid": "cuboid", "labels": {"a": "?"}, "note": f"volume {m[2]}"}]}
    m = _re.search(r"\b(\d{4,5}|\d\d☐) (?:is )?divisible|digit sum of (\d+)|divide exactly into (\d+)|shows that (\d+) is divisible|that (\d+) is divisible|you know (\d+) is divisible", p)
    if m:
        n = next(x for x in m.groups() if x)
        return {"kind": "bars", "rows": [{"segs": [{"t": d if d != "☐" else "?", "w": 1, "fill": "#fff"} for d in n]}]}
    m = _re.search(r"why (−\d+) is smaller than (−\d+)", p)
    if m: a, b = num_of(m[1]), num_of(m[2]); return {"kind": "numline", "min": a - 2, "max": 2, "step": 1, "marks": [a, b]}
    m = _re.search(r"difference between (−?\d+) °C and (−?\d+) °C", p)
    if m: a, b = num_of(m[1]), num_of(m[2]); return {"kind": "numline", "min": min(a, b) - 5, "max": max(a, b) + 5, "step": 5, "marks": [a, b]}
    m = _re.search(r"has (\d+) (\w+), (\d+) (\w+) and (\d+) (\w+)\. They are put into identical", p) or _re.search(r"has (\d+) (\w+) and (\d+) (\w+)\. She puts them into identical", p)
    if m:
        g = m.groups(); its = [(int(g[i]), g[i + 1]) for i in range(0, len(g), 2)]; mx = max(n for n, _ in its)
        return {"kind": "bars", "rows": [{"segs": [{"t": f"{n} {w}", "w": n, "c": i}], "total": ""} for i, (n, w) in enumerate(its)], "note": "same packs, nothing left over"}
    m = _re.search(r"groups of (\d+) are there in (\d+)", p)
    if m: return {"kind": "bars", "rows": [{"segs": [{"t": m[1], "w": 1, "c": 0}] * 3 + [{"t": "…", "w": 3, "fill": "#fff"}], "total": m[2]}]}
    m = _re.search(r"number between (\d+) and (\d+)\. The square root", p)
    if m: return {"kind": "numline", "min": int(m[1]), "max": int(m[2]), "step": (int(m[2]) - int(m[1])) // 10, "bare": True, "ticks": [[int(m[1]), m[1]], [int(m[2]), m[2]]]}
    m = _re.search(r"buses leave the station together at (\d+):00", p)
    if m: return {"kind": "clock", "h": int(m[1]), "m": 0}
    return _pic(q)


test_pic = _tpic
