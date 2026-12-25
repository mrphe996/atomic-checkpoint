# -*- coding: utf-8 -*-
"""Stage 7 · Unit 2 Expressions, formulae and equations – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
TILES = lambda *rows: {"kind": "tiles", "rows": [list(r) for r in rows]}
BAL = lambda left, right, ll, rl: {"kind": "balance", "left": left, "right": right, "leftLabel": ll, "rightLabel": rl}
INEQ = lambda **k: dict({"kind": "ineq", "min": -5, "max": 5}, **k)

# =====================================================================================================
# 2.1 Constructing expressions · 7Ae (letters for unknowns, writing expressions)
# =====================================================================================================
NOTES[(2, "2.1")] = L(
    H("Mystery boxes",
      "A box holds an unknown number of pencils. Call that number **n**.",
      "Sara has 3 full boxes and 2 loose pencils. How could you write the number of pencils she has, without knowing n? Try it before you read on.",
      fig=TILES(["one box = n", [[["x", 1]]]], ["3 boxes + 2", [[["x", 3]], [["1", 2]]]])),
    R("Order of operations",
      "Multiply and divide before you add and subtract: 3 × 4 + 2 = 14, but 3 × (4 + 2) = 18.",
      qq=num("m7u02s1t01", "Work out 5 × 6 − 4.", 26, "Multiply first.", "30 − 4 = 26.", errs=[(10, "5 × (6 − 4) does the subtraction first.")])),
    I("Letters stand for numbers",
      "In algebra a **letter** stands for an unknown number, called a **variable**. 3 boxes of n pencils is 3 × n, written **3n** (the number goes first and we leave out ×).",
      "Sara has **3n + 2** pencils. This is an **expression**: numbers and letters joined by +, −, ×, ÷, with no equals sign.",
      table=[["Part of 3n + 2", "Name", "Meaning"], ["3n", "term", "3 lots of n"], ["3", "coefficient", "the number in front of the letter"], ["2", "constant", "a number on its own"]]),
    I("Writing expressions from words",
      table=[["Words", "Expression"], ["5 more than n", "n + 5"], ["4 less than n", "n − 4"], ["n taken away from 4", "4 − n"], ["double n", "2n"], ["n divided by 3", "n/3"], ["n times itself", "n²"], ["3 more than double n", "2n + 3"], ["double (n + 3)", "2(n + 3)"]],
      then=["Watch the order: 'n − 4' and '4 − n' are different. Brackets show what is done **first**: 2(n + 3) means add 3, then double."]),
    Y("Words to algebra",
      mcq("m7u02s1t02", "Which expression means '7 less than three times m'?", [("3m − 7", True, "Three times m is 3m; 7 less is − 7."), ("7 − 3m", False, "That is three times m taken away from 7."),
                                                                       ("3(m − 7)", False, "That subtracts 7 first, then multiplies."), ("3 − 7m", False, "The 3 multiplies m.")],
          "Write 'three times m' first, then take 7 away.", "3m − 7.")),
    I("Expression or equation?",
      "An **expression** has no equals sign: 4x + 1.",
      "An **equation** has an equals sign and is true only for certain values: 4x + 1 = 9 is true when x = 2.",
      "Two expressions are **equivalent** if they are always equal, whatever the letter is: n + n + n and 3n are equivalent."),
    M("How do I write an expression from words?",
      "Choose a letter for the unknown (or use the one given).",
      "Find the operations in the words: more → +, less → −, times/double → ×, shared/divided → ÷.",
      "Put them in the right order; use brackets if something must be done first.",
      "Test with a number: if n = 10, does your expression give what the words say?"),
    W("From words",
      "A cinema ticket costs $t. Popcorn costs $4. Write an expression for the cost of 2 tickets and 1 popcorn.",
      [("2 tickets cost 2 × t = 2t", "number before letter"), ("add the popcorn: 2t + 4", "")],
      "2t + 4", check="If t = 10: 2 × 10 + 4 = 24 dollars – two $10 tickets and $4 popcorn. ✓"),
    W("Brackets matter",
      "Write expressions for (a) 'add 5 to x, then multiply by 3' and (b) 'multiply x by 3, then add 5'.",
      [("(a) (x + 5) × 3 = 3(x + 5)", "the addition is done first, so it goes in brackets"), ("(b) 3x + 5", "multiplying first needs no brackets")],
      "(a) 3(x + 5) (b) 3x + 5", check="x = 1: (a) 18, (b) 8 – different, as they should be. ✓"),
    W("Perimeter",
      "A rectangle is a cm long and b cm wide. Write an expression for its perimeter.",
      [("a + b + a + b", "add all four sides"), ("= 2a + 2b", "two a's and two b's")],
      "2a + 2b (or 2(a + b))", check="a = 5, b = 3: 5 + 3 + 5 + 3 = 16 and 2 × 5 + 2 × 3 = 16. ✓"),
    W("Spot equivalent expressions",
      "Which two of these are equivalent: 4y, y + 4, y + y + y + y?",
      [("y + y + y + y = 4 lots of y = 4y", ""), ("y + 4 is 4 more than y – different", "test y = 1: 5, not 4")],
      "4y and y + y + y + y", check="y = 3: 4y = 12, y + y + y + y = 12, y + 4 = 7. ✓"),
    Y("Write the expression",
      expr("m7u02s1t03", "Bags of rice weigh k kg each. Write an expression for the total mass of 5 bags and a 2 kg bag of flour.", "5k+2", "5 bags of k kg, then add 2.",
           "5 × k + 2 = 5k + 2.", vars="k", lhs=None)),
    ER("Order of the words",
       "Write '6 less than p' as an expression.",
       ["'less than' means subtract", "start with 6, subtract p", "6 − p"],
       1,
       "'6 less than p' starts with p and takes 6 away: p − 6. Test with p = 10: 6 less than 10 is 4, and 10 − 6 = 4.",
       [("start with p", ""), ("p − 6", "")],
       "Find the first wrong line.", id="m7u02s1t04"),
    X("Writing 3n as n3 or 3 + n",
      "3n means 3 × n. Write the number first. 3 + n is a different expression."),
    T("Test with a number",
      "Put n = 10 into your expression and check it matches the words. It catches most mistakes."),
    K("What to remember",
      "A letter (variable) stands for an unknown number; 3n means 3 × n.",
      "An expression has terms, coefficients and constants, but no equals sign.",
      "'4 less than n' is n − 4; brackets show what is done first.",
      "Equivalent expressions are equal for every value of the letter."),
    stops=[
        (0, mcq("m7u02s1k01", "Before you go on: 3 boxes of n pencils and 2 loose pencils. Which shows the total?", [("3n + 2", True, "3 lots of n, plus 2."), ("5n", False, "The 2 loose pencils are not boxes."),
                                                                                                          ("3 + n + 2", False, "There are 3 BOXES of n."), ("32n", False, "")], "3 boxes → 3 × n.", "3n + 2.")),
        (4, mcq("m7u02s1k02", "Which means 'double y, then add 9'?", [("2y + 9", True, ""), ("2(y + 9)", False, "That adds 9 first."), ("y² + 9", False, "Double means × 2.")], "Double first.", "2y + 9.")),
        (10, expr("m7u02s1k03", "Write an expression for 'p shared equally between 4, then add 1'.", "p/4+1", "Divide first, then add.", "p/4 + 1.", vars="p", lhs=None)),
        (15, mcq("m7u02s1k04", "Quick check: which is an equation?", [("2x + 1 = 7", True, "It has an equals sign."), ("2x + 1", False, "No equals sign."), ("5 − x", False, ""), ("x²", False, "")], "Look for =.", "2x + 1 = 7.")),
    ],
    practice={
        "req": [
            expr("m7u02s1r01", "Write an expression for '8 more than n'.", "n+8", "more → +.", "n + 8.", vars="n", lhs=None, obj="O1"),
            expr("m7u02s1r02", "Write an expression for '5 less than m'.", "m-5", "Start with m.", "m − 5.", vars="m", lhs=None, obj="O1"),
            expr("m7u02s1r03", "Write an expression for '4 times x, then subtract 1'.", "4x-1", "", "4x − 1.", vars="x", lhs=None, obj="O1"),
            expr("m7u02s1r04", "Write an expression for 'add 2 to y, then multiply by 5'.", "5(y+2)", "Brackets for the part done first.", "5(y + 2).", vars="y", lhs=None, obj="O1"),
            mcq("m7u02s1r05", "In 7a − 3, what is the coefficient of a?", [("7", True, ""), ("−3", False, "That is the constant."), ("a", False, ""), ("4", False, "")], "The number in front of the letter.", "7.", obj="O1"),
            expr("m7u02s1r06", "Apples cost a cents each and pears cost p cents each. Write an expression for the cost of 3 apples and 2 pears.", "3a+2p", "", "3a + 2p.", vars="ap", lhs=None, obj="O1"),
            grid("m7u02s1r07", "Expression or equation?", ["Expression", "Equation"], [("3x + 4", "Expression"), ("3x + 4 = 10", "Equation"), ("y − 7", "Expression"), ("2y = 18", "Equation")],
                 "Is there an equals sign?", "Equations have =.", obj="O1"),
            mcq("m7u02s1r08", "Which expression is equivalent to n + n + n + n + n?", [("5n", True, ""), ("n + 5", False, "Test n = 2: 10 vs 7."), ("n⁵", False, "That is n × n × n × n × n."), ("5 + n", False, "")],
                "Five lots of n.", "5n.", obj="O1"),
        ],
        "prac": [
            expr("m7u02s1p01", "A square has side s cm. Write an expression for its perimeter.", "4s", "", "4s.", vars="s", lhs=None, obj="O1"),
            expr("m7u02s1p02", "Tom is t years old. His sister is 3 years younger. Write her age in 5 years' time.", "t+2", "t − 3, then + 5.", "t − 3 + 5 = t + 2.", vars="t", lhs=None, diff="H", obj="O1"),
            expr("m7u02s1p03", "A pizza is cut into 8 equal slices. Write the number of slices in p pizzas, after 3 slices are eaten.", "8p-3", "", "8p − 3.", vars="p", lhs=None, obj="O1"),
            mcq("m7u02s1p04", "Which expression means 'x squared, then add 4'?", [("x² + 4", True, ""), ("2x + 4", False, "Squared is x × x."), ("(x + 4)²", False, "That adds first.")], "", "x² + 4.", obj="O1"),
            expr("m7u02s1p05", "Write an expression for 'take 3 away from k, then divide by 2'.", "(k-3)/2", "Brackets round the part done first.", "(k − 3)/2.", vars="k", lhs=None, obj="O1"),
            mcq("m7u02s1p06", "If n = 6, which expression has the value 15?", [("2n + 3", True, "12 + 3 = 15."), ("3n + 2", False, "20."), ("n + 15", False, "21."), ("2(n + 3)", False, "18.")], "Substitute 6.", "2n + 3.", obj="O1"),
            explain("m7u02s1p07", "Explain the difference between 4n and n + 4.", [("4n is 4 × n", ["4 ?× ?n|times|multipl|4 lots"]), ("n + 4 adds 4", ["add|plus|more"]), ("example with a number", ["\\d"])],
                    2, "4n means 4 × n, but n + 4 means n add 4. If n = 5, 4n = 20 but n + 4 = 9.", "Try n = 5.", obj="O1"),
            expr("m7u02s1p08", "A taxi costs $5 plus $2 per km. Write the cost of a d km ride.", "2d+5", "", "2d + 5.", vars="d", lhs=None, obj="O1", skill="Problem solving"),
        ],
        "adv": [
            expr("m7u02s1a01", "* Advanced. The sum of three consecutive whole numbers starting at n. Write it as simply as possible.", "3n+3", "n, n + 1, n + 2.", "n + (n + 1) + (n + 2) = 3n + 3.", vars="n", lhs=None, diff="VH", obj="O1"),
            mcq("m7u02s1a02", "* Advanced. Which statement is always true?", [("2(x + 1) and 2x + 2 are equivalent", True, "Both double x and add 2."), ("x + 2 and 2x are equivalent", False, "Only when x = 2."),
                                                                     ("x² and 2x are equivalent", False, "Only when x = 0 or 2.")], "Test several values.", "2(x + 1) = 2x + 2 for all x.", diff="H", obj="O1"),
            expr("m7u02s1a03", "* Advanced. A rectangle's length is 3 cm more than its width w. Write its perimeter.", "4w+6", "Length = w + 3.", "2(w + 3) + 2w = 4w + 6.", vars="w", lhs=None, diff="H", obj="O1"),
            explain("m7u02s1a04", "* Advanced. Is n + 7 ever equal to 7n? Explain.", [("yes, when n is a particular value", ["yes|when|if"]), ("n = 7/6 or tests values", ["7/6|1\\.16|1\\.17|fraction|not a whole"])],
                    1, "Yes, but only for one value: n + 7 = 7n when 6n = 7, n = 7/6. For whole numbers they are never equal.", "Try making them equal.", obj="O1"),
        ],
        "more": [
            expr("m7u02s1m01", "Write 'n divided by 5'.", "n/5", "", "n/5.", vars="n", lhs=None, obj="O1"),
            expr("m7u02s1m02", "Write 'double a, then subtract b'.", "2a-b", "", "2a − b.", vars="ab", lhs=None, obj="O1"),
            expr("m7u02s1m03", "Write 'add 4 to x, then multiply by 7'.", "7(x+4)", "", "7(x + 4).", vars="x", lhs=None, obj="O1"),
            mcq("m7u02s1m04", "In 9 − 2y, what is the constant?", [("9", True, ""), ("−2", False, "That is the coefficient of y."), ("y", False, "")], "", "9.", obj="O1"),
            expr("m7u02s1m05", "Pens cost c cents. Write the change from 500 cents after buying 4 pens.", "500-4c", "", "500 − 4c.", vars="c", lhs=None, obj="O1"),
            expr("m7u02s1m06", "Write 'm squared, add m'.", "m^2+m", "", "m² + m.", vars="m", lhs=None, obj="O1"),
        ],
    },
)

# =====================================================================================================
# 2.2 Using expressions and formulae · substitution, formulae, deriving formulae
# =====================================================================================================
NOTES[(2, "2.2")] = L(
    H("A phone plan",
      "A phone plan costs **$12 a month** plus **$0.10 for every text**.",
      "How much is the bill for 50 texts? Can you write a rule that works for any number of texts? Try it before you read on."),
    R("Expressions",
      "3n means 3 × n. In 2a + 5, multiply a by 2 first, then add 5.",
      qq=num("m7u02s2t01", "What is 4n − 3 when n = 5?", 17, "Replace n by 5.", "4 × 5 − 3 = 20 − 3 = 17.", errs=[(42, "4n means 4 × 5, not 45."), (8, "4 × (5 − 3) subtracts first.")])),
    I("Substitution",
      "To **substitute** means to replace a letter by a number, then work out the value.",
      table=[["Expression", "a = 4", "a = 10"], ["3a + 2", "3 × 4 + 2 = 14", "3 × 10 + 2 = 32"], ["a²", "4 × 4 = 16", "10 × 10 = 100"], ["5(a − 1)", "5 × 3 = 15", "5 × 9 = 45"], ["a/2 + 1", "2 + 1 = 3", "5 + 1 = 6"]],
      then=["Write the substitution out with × signs, then follow the order of operations: brackets, powers, × ÷, + −."]),
    I("Formulae",
      "A **formula** is a rule that links two or more quantities. It has an equals sign and a subject on its own: **C = 12 + 0.1t** gives the bill C (dollars) for t texts.",
      "You can write a formula in words (cost = 12 + 0.10 × number of texts) or in letters. Letters are shorter and easier to use.",
      "For 50 texts: C = 12 + 0.1 × 50 = 12 + 5 = **$17**."),
    Y("Use a formula",
      num("m7u02s2t02", "The formula for the perimeter of a rectangle is P = 2l + 2w. Find P when l = 8 and w = 5.", 26, "Substitute both, then multiply before adding.", "P = 2 × 8 + 2 × 5 = 16 + 10 = 26.",
          errs=[(13, "You added l and w once; P counts each side twice."), (80, "Add, don't multiply l and w.")])),
    M("How do I substitute?",
      "Write the expression or formula again with each letter replaced by its number (in brackets if it is negative).",
      "Put in the × signs that were hidden: 3a → 3 × a.",
      "Work it out in the right order: brackets, powers, × and ÷, + and −.",
      "Write the units if the formula has them."),
    W("Two letters",
      "Find the value of 3x + 2y when x = 5 and y = 4.",
      [("3 × 5 + 2 × 4", "replace each letter"), ("= 15 + 8", "multiply first"), ("= 23", "")],
      "23", check="Each term separately: 3x = 15, 2y = 8. ✓"),
    W("Powers and brackets",
      "Find (a) 2m² and (b) (2m)² when m = 3.",
      [("(a) 2 × 3² = 2 × 9 = 18", "square only the m"), ("(b) (2 × 3)² = 6² = 36", "brackets first, then square")],
      "(a) 18 (b) 36", check="They are different, because 2m² squares m only. ✓"),
    W("Deriving a formula",
      "Tickets cost $9 each and there is a $3 booking fee per order. Write a formula for the total cost T of n tickets, then find T for 6 tickets.",
      [("n tickets cost 9n", ""), ("add the fee: T = 9n + 3", "a formula has the subject on its own"), ("n = 6: T = 9 × 6 + 3 = 57", "")],
      "T = 9n + 3; $57", check="6 tickets at $9 = $54, plus $3 = $57. ✓"),
    W("Substituting a negative number",
      "Find 10 − 2k when k = −4.",
      [("10 − 2 × (−4)", "use brackets for the negative"), ("= 10 − (−8)", "2 × (−4) = −8"), ("= 18", "subtracting −8 is adding 8")],
      "18", check="A negative k makes −2k positive, so the answer is bigger than 10. ✓"),
    Y("Derive and use",
      num("m7u02s2t03", "A plumber charges $30 to visit plus $25 per hour. Write a formula for the cost C of h hours. What is the cost for 4 hours?", 130,
          "C = 25h + 30.", "C = 25 × 4 + 30 = 100 + 30 = 130.", errs=[(220, "The $30 is paid once, not every hour."), (55, "Multiply 25 by the number of hours.")])),
    ER("A squared slip",
       "Find 3p² when p = 4.",
       ["3p² = (3 × 4)²", "= 12²", "= 144"],
       0,
       "The square applies only to p: 3p² = 3 × p² = 3 × 16 = 48. (3p)² would be 144.",
       [("3 × 4² = 3 × 16", "square p first"), ("= 48", "")],
       "Find the first wrong line.", id="m7u02s2t04"),
    X("Writing 3a as 34",
      "When a = 4, 3a means 3 × 4 = 12, not the digits '34'."),
    T("Show the substitution",
      "Always write the line with the numbers in (3 × 5 + 2 × 4). It earns method marks and shows mistakes."),
    K("What to remember",
      "Substitute: replace each letter by its number, put in the × signs, follow the order of operations.",
      "A formula links quantities and has a subject: C = 12 + 0.1t.",
      "2m² squares only m; (2m)² squares 2m.",
      "To derive a formula, write the rule in words first, then in letters."),
    stops=[
        (0, num("m7u02s2k01", "Before you go on: $12 a month plus $0.10 per text. Bill for 50 texts (dollars)?", 17, "50 × 0.10, then add 12.", "5 + 12 = 17.", errs=[(62, "Each text is $0.10, not $1."), (5, "Add the $12 monthly charge.")])),
        (4, num("m7u02s2k02", "Find 2a + 7 when a = 9.", 25, "", "18 + 7 = 25.", errs=[(36, "2 × 9 + 7, not 2 × (9 + 7) + …")])),
        (9, num("m7u02s2k03", "Find xy − 5 when x = 3 and y = 7.", 16, "xy means x × y.", "21 − 5 = 16.", errs=[(32, "xy is x × y, not '37'.")])),
        (15, num("m7u02s2k04", "Quick check: use v = u + 10t to find v when u = 4 and t = 3.", 34, "Multiply first.", "4 + 30 = 34.", errs=[(42, "10t is 10 × 3 = 30; add u after.")])),
    ],
    practice={
        "req": [
            num("m7u02s2r01", "Find 5x + 1 when x = 6.", 31, "", "31.", obj="O2"),
            num("m7u02s2r02", "Find 4(y − 2) when y = 7.", 20, "Brackets first.", "4 × 5 = 20.", errs=[(26, "4 × 7 − 2 forgets the brackets.")], obj="O2"),
            num("m7u02s2r03", "Find m² + 3 when m = 5.", 28, "", "25 + 3 = 28.", errs=[(13, "m² = 5 × 5.")], obj="O2"),
            num("m7u02s2r04", "Find 2a + 3b when a = 4 and b = 6.", 26, "", "8 + 18 = 26.", obj="O2"),
            num("m7u02s2r05", "Use A = lw to find A when l = 12 and w = 7.", 84, "lw = l × w.", "84.", obj="O2"),
            num("m7u02s2r06", "Find 20 − 3k when k = 4.", 8, "", "20 − 12 = 8.", obj="O2"),
            expr("m7u02s2r07", "Cakes cost $3 each. Write a formula for the cost C of n cakes. (Type the right-hand side.)", "3n", "", "C = 3n.", vars="n", lhs="C", obj="O2"),
            num("m7u02s2r08", "Use F = 2C + 30 (an estimate for °F) to find F when C = 15.", 60, "", "30 + 30 = 60.", obj="O2"),
        ],
        "prac": [
            num("m7u02s2p01", "Find (2m)² when m = 5.", 100, "Brackets first.", "10² = 100.", errs=[(50, "That is 2m².")], obj="O2"),
            num("m7u02s2p02", "Find p/4 + 6 when p = 28.", 13, "", "7 + 6 = 13.", obj="O2"),
            num("m7u02s2p03", "Find 3x − y when x = 2 and y = 10.", -4, "", "6 − 10 = −4.", obj="O2"),
            num("m7u02s2p04", "Find 8 + 2t when t = −3.", 2, "2 × (−3) = −6.", "8 − 6 = 2.", obj="O2"),
            expr("m7u02s2p05", "A gym charges $20 to join and $15 per month. Write a formula for the total cost T after m months.", "15m+20", "", "T = 15m + 20.", vars="m", lhs="T", obj="O2", skill="Problem solving"),
            num("m7u02s2p06", "Use the gym formula T = 15m + 20 to find T for 12 months.", 200, "", "180 + 20 = 200.", obj="O2"),
            mcq("m7u02s2p07", "Which formula gives the number of legs L on c chickens and g goats?", [("L = 2c + 4g", True, ""), ("L = 6cg", False, ""), ("L = 4c + 2g", False, "Chickens have 2 legs."), ("L = c + g", False, "")],
                "Each chicken has 2 legs, each goat 4.", "L = 2c + 4g.", obj="O2"),
            num("m7u02s2p08", "Use s = d/t to find s when d = 150 and t = 3.", 50, "", "150 ÷ 3 = 50.", obj="O2"),
        ],
        "adv": [
            num("m7u02s2a01", "* Advanced. Using T = 15m + 20, after how many months has Kai paid exactly $185?", 11, "Work backwards: undo + 20, then undo × 15.", "185 − 20 = 165, 165 ÷ 15 = 11.", diff="H", obj="O2"),
            mcq("m7u02s2a02", "* Advanced. For which value of a is a² smaller than 2a?", [("a = 1", True, "1 < 2."), ("a = 3", False, "9 > 6."), ("a = 2", False, "Equal."), ("a = 4", False, "16 > 8.")], "Test each value.", "a = 1: 1 < 2.", diff="H", obj="O2"),
            num("m7u02s2a03", "* Advanced. Find a² − 2ab + b² when a = 7 and b = 4.", 9, "Substitute carefully.", "49 − 56 + 16 = 9.", diff="VH", obj="O2"),
            explain("m7u02s2a04", "* Advanced. A formula is C = 25h + 30. Explain what the 25 and the 30 mean for a plumber.", [("25 is the cost per hour", ["per hour|each hour|hourly|every hour"]), ("30 is a fixed charge", ["fixed|call|visit|once|start"])],
                    2, "25 is the charge for each hour; 30 is the fixed call-out charge paid once.", "What changes with h, and what does not?", obj="O2"),
        ],
        "more": [
            num("m7u02s2m01", "Find 6n − 4 when n = 3.", 14, "", "14.", obj="O2"),
            num("m7u02s2m02", "Find 3(b + 5) when b = 2.", 21, "", "21.", obj="O2"),
            num("m7u02s2m03", "Find x² − x when x = 6.", 30, "", "30.", obj="O2"),
            num("m7u02s2m04", "Use P = 4s to find P when s = 13.", 52, "", "52.", obj="O2"),
            num("m7u02s2m05", "Find 5 − 2x when x = −1.", 7, "", "5 + 2 = 7.", obj="O2"),
            num("m7u02s2m06", "Find abc when a = 2, b = 3, c = 5.", 30, "", "30.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 2.3 Collecting like terms
# =====================================================================================================
NOTES[(2, "2.3")] = L(
    H("Bricks in a row",
      "Red bricks are **x cm** long and blue bricks are **y cm** long. You join 3 red bricks, then 2 blue bricks, then 1 more red brick.",
      "How long is the row? Can you write it as briefly as possible? Try it before you read on."),
    R("Terms",
      "In 4x + 3y − 2, the **terms** are 4x, 3y and −2. The sign in front belongs to the term.",
      qq=mcq("m7u02s3t01", "What are the terms of 5a − 2b + 7?", [("5a, −2b and 7", True, ""), ("5a, 2b and 7", False, "The minus belongs to 2b."), ("5, a, 2, b, 7", False, "A term can be a number times a letter.")],
             "Split the expression at + and −, keeping the signs.", "5a, −2b, +7.")),
    I("Like terms",
      "**Like terms** have exactly the same letters (and powers): 3x and 5x are like terms; 3x and 3y are not; x and x² are not.",
      fig=TILES(["3x + 2x", [[["x", 3]], [["x", 2]]]], ["= 5x", [[["x", 5]]]]),
      then=["You can add or subtract like terms by adding or subtracting their **coefficients**: 3x + 2x = 5x, 7y − 4y = 3y.",
            "Unlike terms stay separate: 3x + 2y cannot be simplified. The bricks make **4x + 2y** cm."]),
    Y("Like or unlike?",
      mcq("m7u02s3t02", "Which pair are like terms?", [("4ab and 7ba", True, "ab and ba are the same product."), ("3m and 3n", False, "Different letters."), ("2x and 2x²", False, "x and x² are different."), ("5 and 5p", False, "")],
          "Same letters, same powers.", "ab = ba, so 4ab and 7ba are like terms.")),
    I("Simplifying",
      "To **simplify** an expression, collect each kind of like term together.",
      "6a + 4b − 2a + b: the a terms give 6a − 2a = 4a; the b terms give 4b + b = 5b. So it simplifies to **4a + 5b**.",
      "Remember b means 1b, and the sign in front stays with its term when you move it."),
    M("How do I collect like terms?",
      "Underline or colour each kind of like term (with its sign).",
      "Add or subtract the coefficients of each kind.",
      "Write the answer with each kind once; constants are like terms with each other.",
      "Check by substituting a number into the original and your answer."),
    W("Two letters",
      "Simplify 5x + 3y + 2x − y.",
      [("x terms: 5x + 2x = 7x", ""), ("y terms: 3y − y = 2y", "y is 1y"), ("7x + 2y", "")],
      "7x + 2y", check="x = 1, y = 1: original 5 + 3 + 2 − 1 = 9; answer 7 + 2 = 9. ✓"),
    W("With constants",
      "Simplify 8 + 3n − 5 − 7n.",
      [("n terms: 3n − 7n = −4n", "the minus belongs to 7n"), ("constants: 8 − 5 = 3", ""), ("−4n + 3, usually written 3 − 4n", "")],
      "3 − 4n", check="n = 2: original 8 + 6 − 5 − 14 = −5; answer 3 − 8 = −5. ✓"),
    W("Perimeter",
      "A triangle has sides 2a, 3a + 1 and a + 4 (cm). Write its perimeter as simply as possible.",
      [("2a + 3a + 1 + a + 4", "add the sides"), ("a terms: 6a; constants: 5", "")],
      "6a + 5 cm"),
    W("Terms with x²",
      "Simplify 3x² + 2x − x² + 5x.",
      [("x² terms: 3x² − x² = 2x²", ""), ("x terms: 2x + 5x = 7x", ""), ("2x² + 7x", "x² and x cannot be combined")],
      "2x² + 7x"),
    Y("Simplify",
      expr("m7u02s3t03", "Simplify 9p + 4q − 3p − 6q.", "6p-2q", "Collect p terms, then q terms.", "9p − 3p = 6p; 4q − 6q = −2q. Answer 6p − 2q.",
           vars="pq", lhs=None, must=["^[^()]*$"], formFb="Collect the like terms so each letter appears once.")),
    ER("Mixing unlike terms",
       "Simplify 4m + 3n + 2m.",
       ["4m + 3n + 2m", "= 9mn"],
       1,
       "m and n are unlike terms: they cannot be added. Only 4m and 2m combine.",
       [("4m + 2m = 6m", ""), ("6m + 3n", "")],
       "Find the first wrong line.", id="m7u02s3t04"),
    X("Losing the sign",
      "In 5 − 2x + 3x, the term is −2x. Collect as −2x + 3x = x, not 2x + 3x."),
    T("Check by substituting",
      "Put a small number in for each letter in the question and in your answer. They must give the same value."),
    K("What to remember",
      "Like terms have the same letters and powers.",
      "Collect them by adding or subtracting coefficients; the sign belongs to the term after it.",
      "Unlike terms (x and y, x and x²) stay separate.",
      "Check by substituting numbers."),
    stops=[
        (0, expr("m7u02s3k01", "Before you go on: 3 red (x cm) + 2 blue (y cm) + 1 red brick. Write the total length simply.", "4x+2y", "Count the red bricks.", "3x + 2y + x = 4x + 2y.", vars="xy", lhs=None)),
        (4, expr("m7u02s3k02", "Simplify 7y − 2y + y.", "6y", "", "6y.", vars="y", lhs=None)),
        (10, expr("m7u02s3k03", "Simplify 2a + 5 + 3a − 1.", "5a+4", "", "5a + 4.", vars="a", lhs=None)),
        (15, expr("m7u02s3k04", "Quick check: simplify 6x + 2y − 4x − 5y.", "2x-3y", "", "2x − 3y.", vars="xy", lhs=None)),
    ],
    practice={
        "req": [
            expr("m7u02s3r01", "Simplify 3a + 4a.", "7a", "", "7a.", vars="a", lhs=None, obj="O3"),
            expr("m7u02s3r02", "Simplify 9n − 5n.", "4n", "", "4n.", vars="n", lhs=None, obj="O3"),
            expr("m7u02s3r03", "Simplify 2x + 3y + 4x.", "6x+3y", "", "6x + 3y.", vars="xy", lhs=None, obj="O3"),
            expr("m7u02s3r04", "Simplify 5p + 7 − 2p + 3.", "3p+10", "", "3p + 10.", vars="p", lhs=None, obj="O3"),
            expr("m7u02s3r05", "Simplify 8m − 3n − 5m + 6n.", "3m+3n", "", "3m + 3n.", vars="mn", lhs=None, obj="O3"),
            grid("m7u02s3r06", "Like terms with 4x?", ["Like", "Unlike"], [("−x", "Like"), ("4y", "Unlike"), ("x²", "Unlike"), ("10x", "Like")], "Same letter, same power?", "−x and 10x are like terms.", obj="O3"),
            expr("m7u02s3r07", "Write the perimeter of a rectangle with sides 3y and y + 2, simply.", "8y+4", "Two of each side.", "2(3y) + 2(y + 2) = 8y + 4.", vars="y", lhs=None, obj="O3"),
            mcq("m7u02s3r08", "Which is NOT equivalent to 5k?", [("5 + k", True, "That is not 5 lots of k."), ("2k + 3k", False, ""), ("7k − 2k", False, ""), ("k + k + k + k + k", False, "")], "", "5 + k.", obj="O3"),
        ],
        "prac": [
            expr("m7u02s3p01", "Simplify 4x² + 3x − 2x² + x.", "2x^2+4x", "", "2x² + 4x.", vars="x", lhs=None, obj="O3"),
            expr("m7u02s3p02", "Simplify 10 − 3a + 2a − 4.", "6-a", "", "6 − a.", vars="a", lhs=None, obj="O3"),
            expr("m7u02s3p03", "Simplify 3ab + 2a + 5ba.", "8ab+2a", "ab and ba are like terms.", "8ab + 2a.", vars="ab", lhs=None, obj="O3"),
            expr("m7u02s3p04", "Each side of a regular pentagon is 2t + 1. Write its perimeter simply.", "10t+5", "", "5(2t + 1) = 10t + 5.", vars="t", lhs=None, obj="O3"),
            mcq("m7u02s3p05", "In a magic square each row adds up to the same. Row 1: 2x, 7x, 6x. What is the row total?", [("15x", True, ""), ("84x", False, "Add, don't multiply."), ("15", False, "")], "", "15x.", obj="O3"),
            expr("m7u02s3p06", "Simplify y + y + y − 2y + 4.", "y+4", "", "y + 4.", vars="y", lhs=None, obj="O3"),
            explain("m7u02s3p07", "Explain why 3x + 2y cannot be simplified.", [("unlike terms / different letters", ["unlike|different letter|not like"]), ("x and y can be different numbers", ["different|could|value"])],
                    1, "3x and 2y are unlike terms: x and y stand for different numbers, so they cannot be combined.", "", obj="O3"),
            expr("m7u02s3p08", "Simplify 7 + 2c − 9 + 4c.", "6c-2", "", "6c − 2.", vars="c", lhs=None, obj="O3"),
        ],
        "adv": [
            expr("m7u02s3a01", "* Advanced. The perimeter of a triangle is 9x + 4. Two sides are 2x + 1 and 4x − 3. Find the third side.", "3x+6", "Perimeter minus the two sides.", "9x + 4 − (2x + 1) − (4x − 3) = 3x + 6.", vars="x", lhs=None, diff="VH", obj="O3"),
            mcq("m7u02s3a02", "* Advanced. 3a + 5b + ? = 7a − b. What is the missing expression?", [("4a − 6b", True, "3a + 4a = 7a; 5b − 6b = −b."), ("4a + 6b", False, ""), ("10a + 4b", False, "")],
                "Work out what each kind must add.", "4a − 6b.", diff="H", obj="O3"),
            explain("m7u02s3a03", "* Advanced. Ravi says x² + x² = x⁴. Is he right?", [("no", ["\\bno\\b|wrong"]), ("x² + x² = 2x²", ["2x²|2x\\^2|2 ?x ?²|two lots"])],
                    2, "No. Adding two lots of x² gives 2x². x⁴ would be x² × x².", "Adding or multiplying?", obj="O3"),
        ],
        "more": [
            expr("m7u02s3m01", "Simplify 6b + b.", "7b", "", "7b.", vars="b", lhs=None, obj="O3"),
            expr("m7u02s3m02", "Simplify 5x + 2 + 3x.", "8x+2", "", "8x + 2.", vars="x", lhs=None, obj="O3"),
            expr("m7u02s3m03", "Simplify 4m − 7m.", "-3m", "", "−3m.", vars="m", lhs=None, obj="O3"),
            expr("m7u02s3m04", "Simplify 2p + 3q + p − q.", "3p+2q", "", "3p + 2q.", vars="pq", lhs=None, obj="O3"),
            expr("m7u02s3m05", "Simplify 9 − 4y + 6y.", "9+2y", "", "9 + 2y.", vars="y", lhs=None, obj="O3"),
            expr("m7u02s3m06", "Simplify a² + 2a² + 3a.", "3a^2+3a", "", "3a² + 3a.", vars="a", lhs=None, obj="O3"),
        ],
    },
)

# =====================================================================================================
# 2.4 Expanding brackets (a single bracket)
# =====================================================================================================
NOTES[(2, "2.4")] = L(
    H("Two ways to count",
      "A school orders **4 packs**. Each pack has **n pens and 3 pencils**.",
      "How many items is that altogether? Write it in two different ways. Try it before you read on."),
    R("Multiplying a sum",
      "4 × (10 + 3) = 4 × 13 = 52. You also get 52 from 4 × 10 + 4 × 3 = 40 + 12. Multiplying each part and adding gives the same answer.",
      qq=num("m7u02s4t01", "Work out 6 × 20 + 6 × 7 (it is the same as 6 × 27).", 162, "", "120 + 42 = 162.", errs=[(127, "Multiply both parts by 6.")])),
    I("Expanding a bracket",
      "4(n + 3) means 4 × (n + 3): four lots of (n + 3).",
      table=[["Method", "Working"], ["Count the packs", "(n + 3) + (n + 3) + (n + 3) + (n + 3)"], ["Collect", "4n + 12"], ["Multiply each term", "4 × n + 4 × 3 = 4n + 12"]],
      then=["To **expand** (multiply out) a bracket, multiply **every** term inside by the term outside: **4(n + 3) = 4n + 12**.",
            "A grid helps: put the outside term on the left and the inside terms across the top."]),
    I("Signs inside the bracket",
      "Keep the sign of each term: 5(x − 2) = 5 × x − 5 × 2 = **5x − 10**.",
      "The outside can also be a letter: a(a + 4) = a × a + a × 4 = **a² + 4a**.",
      table=[["×", "x", "−2"], ["5", "5x", "−10"]]),
    Y("Expand",
      mcq("m7u02s4t02", "Expand 3(2y + 5).", [("6y + 15", True, "3 × 2y = 6y, 3 × 5 = 15."), ("6y + 5", False, "Multiply the 5 by 3 as well."), ("5y + 8", False, "Multiply, don't add."), ("6y + 8", False, "")],
          "Multiply each term inside by 3.", "3 × 2y + 3 × 5 = 6y + 15.")),
    M("How do I expand a bracket?",
      "Multiply the term outside by the FIRST term inside.",
      "Multiply it by the SECOND term inside, keeping its sign.",
      "Write the results with the signs; simplify if there are like terms.",
      "Check with a number."),
    W("A simple bracket",
      "Expand 7(m + 4).",
      [("7 × m = 7m", "first term"), ("7 × 4 = 28", "second term"), ("7m + 28", "")],
      "7m + 28", check="m = 1: 7 × 5 = 35 and 7 + 28 = 35. ✓"),
    W("A minus sign inside",
      "Expand 6(2k − 3).",
      [("6 × 2k = 12k", ""), ("6 × (−3) = −18", "keep the minus"), ("12k − 18", "")],
      "12k − 18", check="k = 2: 6 × 1 = 6 and 24 − 18 = 6. ✓"),
    W("Expand and simplify",
      "Expand and simplify 2(x + 5) + 3(x − 1).",
      [("2(x + 5) = 2x + 10", ""), ("3(x − 1) = 3x − 3", ""), ("2x + 10 + 3x − 3 = 5x + 7", "collect like terms")],
      "5x + 7", check="x = 0: 10 − 3 = 7 and 7. ✓"),
    W("A letter outside",
      "Expand y(y − 6).",
      [("y × y = y²", ""), ("y × (−6) = −6y", ""), ("y² − 6y", "")],
      "y² − 6y", check="y = 10: 10 × 4 = 40 and 100 − 60 = 40. ✓"),
    Y("Expand and simplify",
      expr("m7u02s4t03", "Expand and simplify 4(a + 2) + 2(a − 3).", "6a+2", "Expand each bracket, then collect.", "4a + 8 + 2a − 6 = 6a + 2.", vars="a", lhs=None,
           must=["^[^()]*$"], formFb="Expand the brackets and collect like terms.")),
    ER("Only the first term",
       "Expand 5(n + 4).",
       ["5 × n = 5n", "5(n + 4) = 5n + 4"],
       1,
       "The 4 must be multiplied by 5 too: 5 × 4 = 20. Test n = 1: 5(1 + 4) = 25, but 5n + 4 = 9.",
       [("5 × 4 = 20", ""), ("5n + 20", "")],
       "Find the first wrong line.", id="m7u02s4t04"),
    X("Forgetting the second term",
      "Every term in the bracket is multiplied: 5(n + 4) = 5n + 20, not 5n + 4."),
    T("Draw a grid",
      "A little multiplication grid (outside term × each inside term) makes sure nothing is missed."),
    K("What to remember",
      "Expand = multiply every term inside the bracket by the term outside.",
      "Keep the signs: 5(x − 2) = 5x − 10.",
      "a(a + 4) = a² + 4a.",
      "Expand each bracket, then collect like terms; check with a number."),
    stops=[
        (0, expr("m7u02s4k01", "Before you go on: 4 packs, each with n pens and 3 pencils. Write the total without brackets.", "4n+12", "4 lots of n and 4 lots of 3.", "4n + 12.", vars="n", lhs=None)),
        (4, expr("m7u02s4k02", "Expand 2(x + 9).", "2x+18", "", "2x + 18.", vars="x", lhs=None, must=["^[^()]*$"])),
        (9, expr("m7u02s4k03", "Expand 8(3 − p).", "24-8p", "", "24 − 8p.", vars="p", lhs=None, must=["^[^()]*$"])),
        (14, expr("m7u02s4k04", "Quick check: expand and simplify 3(y + 2) + y.", "4y+6", "", "3y + 6 + y = 4y + 6.", vars="y", lhs=None, must=["^[^()]*$"])),
    ],
    practice={
        "req": [
            expr("m7u02s4r01", "Expand 3(x + 4).", "3x+12", "", "3x + 12.", vars="x", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4r02", "Expand 5(y − 2).", "5y-10", "", "5y − 10.", vars="y", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4r03", "Expand 4(2a + 1).", "8a+4", "", "8a + 4.", vars="a", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4r04", "Expand 6(3 − n).", "18-6n", "", "18 − 6n.", vars="n", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4r05", "Expand m(m + 2).", "m^2+2m", "", "m² + 2m.", vars="m", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4r06", "Expand and simplify 2(x + 3) + 5.", "2x+11", "", "2x + 6 + 5 = 2x + 11.", vars="x", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4r07", "Expand and simplify 3(a + 1) + 2(a + 4).", "5a+11", "", "3a + 3 + 2a + 8 = 5a + 11.", vars="a", lhs=None, must=["^[^()]*$"], obj="O4"),
            mcq("m7u02s4r08", "Which is equal to 4(2t − 5)?", [("8t − 20", True, ""), ("8t − 5", False, "Multiply the 5 too."), ("6t − 20", False, "4 × 2t = 8t."), ("8t + 20", False, "Keep the minus.")], "", "8t − 20.", obj="O4"),
        ],
        "prac": [
            expr("m7u02s4p01", "Expand 7(2p + 3q).", "14p+21q", "", "14p + 21q.", vars="pq", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4p02", "Expand x(5 − x).", "5x-x^2", "", "5x − x².", vars="x", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4p03", "Expand and simplify 4(b + 2) + 3(b − 2).", "7b+2", "", "7b + 2.", vars="b", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4p04", "A rectangle is 3 cm by (x + 5) cm. Write its area without brackets.", "3x+15", "Area = length × width.", "3(x + 5) = 3x + 15.", vars="x", lhs=None, must=["^[^()]*$"], obj="O4"),
            mcq("m7u02s4p05", "Fill the gap: ☐(2y + 3) = 10y + 15.", [("5", True, ""), ("8", False, ""), ("10", False, "")], "What times 2y gives 10y?", "5.", obj="O4"),
            num("m7u02s4p06", "Use expanding to work out 9 × 102 in your head.", 918, "9(100 + 2).", "900 + 18 = 918.", obj="O4"),
            explain("m7u02s4p07", "Lily says 2(x + 6) = 2x + 6. Use x = 1 to show she is wrong.", [("2(1 + 6) = 14", ["14"]), ("2 × 1 + 6 = 8", ["\\b8\\b"]), ("correct: 2x + 12", ["2x ?\\+ ?12"])],
                    2, "x = 1: 2(1 + 6) = 14, but 2 × 1 + 6 = 8. The 6 must be doubled: 2x + 12.", "", obj="O4"),
            expr("m7u02s4p08", "Expand and simplify 5(c + 1) + c.", "6c+5", "", "6c + 5.", vars="c", lhs=None, must=["^[^()]*$"], obj="O4"),
        ],
        "adv": [
            expr("m7u02s4a01", "* Advanced. Expand and simplify 2(3x + 4) + 3(x + 2) + x.", "10x+14", "", "6x + 8 + 3x + 6 + x = 10x + 14.", vars="x", lhs=None, must=["^[^()]*$"], diff="H", obj="O4"),
            mcq("m7u02s4a02", "* Advanced. Which expression is equivalent to 12x + 18?", [("6(2x + 3)", True, ""), ("3(4x + 18)", False, "That gives 12x + 54."), ("12(x + 18)", False, ""), ("2(6x + 18)", False, "")],
                "Expand each option.", "6(2x + 3) = 12x + 18.", diff="H", obj="O4"),
            num("m7u02s4a03", "* Advanced. 4(n + 7) = 4n + k. What is k?", 28, "", "4 × 7 = 28.", diff="H", obj="O4"),
            expr("m7u02s4a04", "* Advanced. A square has side (a + 3). Write its perimeter without brackets.", "4a+12", "", "4(a + 3) = 4a + 12.", vars="a", lhs=None, must=["^[^()]*$"], diff="H", obj="O4"),
        ],
        "more": [
            expr("m7u02s4m01", "Expand 2(n + 7).", "2n+14", "", "2n + 14.", vars="n", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4m02", "Expand 9(k − 1).", "9k-9", "", "9k − 9.", vars="k", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4m03", "Expand 3(4 + 5z).", "12+15z", "", "12 + 15z.", vars="z", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4m04", "Expand a(a − 1).", "a^2-a", "", "a² − a.", vars="a", lhs=None, must=["^[^()]*$"], obj="O4"),
            expr("m7u02s4m05", "Expand and simplify 2(y + 4) − 3.", "2y+5", "", "2y + 5.", vars="y", lhs=None, must=["^[^()]*$"], obj="O4"),
            num("m7u02s4m06", "Use expanding: 7 × 53 = 7 × 50 + 7 × 3 = ?", 371, "", "350 + 21 = 371.", obj="O4"),
        ],
    },
)

# =====================================================================================================
# 2.5 Constructing and solving equations (one and two steps)
# =====================================================================================================
NOTES[(2, "2.5")] = L(
    H("A balancing act",
      "On a balance, the left pan holds **2 bags of x marbles and 5 loose marbles**. The right pan holds **13 marbles**. The pans balance.",
      "How many marbles are in each bag? Try it before you read on.",
      fig=BAL([["x", 2], ["1", 5]], [["1", 13]], "2x + 5", "13")),
    R("Inverse operations",
      "+ and − undo each other; × and ÷ undo each other.",
      qq=num("m7u02s5t01", "I think of a number, multiply it by 4 and get 36. What was my number?", 9, "Undo × 4.", "36 ÷ 4 = 9.", errs=[(32, "Undo × 4 by dividing, not subtracting.")])),
    I("Equations and solutions",
      "An **equation** says two things are equal: 2x + 5 = 13. To **solve** it means to find the value of x that makes it true. That value is the **solution**.",
      "An equation is like a balance: whatever you do to one side, you must do to the **other side** too, or it stops balancing."),
    I("Solving step by step",
      "Take the balance: 2x + 5 = 13.",
      table=[["Step", "Working", "Why"], ["1", "2x + 5 − 5 = 13 − 5", "take 5 marbles off BOTH pans – it still balances"], ["2", "2x = 8", "simplify"], ["3", "2x ÷ 2 = 8 ÷ 2", "share both sides into 2 equal parts"], ["4", "x = 4", "each bag holds 4"]],
      then=["Undo the operations in the **reverse order**: the + 5 was done last, so undo it first.",
            "Check by substituting: 2 × 4 + 5 = 13. ✓"]),
    Y("One step",
      num("m7u02s5t02", "Solve x − 7 = 12.", 19, "Add 7 to both sides.", "x − 7 + 7 = 12 + 7, so x = 19. Check: 19 − 7 = 12.", errs=[(5, "You subtracted 7. To undo − 7, add 7.")])),
    M("How do I solve an equation?",
      "Look at what has been done to x, and in what order.",
      "Undo the last operation first, doing the same to BOTH sides.",
      "Keep going until x is on its own.",
      "Check by substituting your answer into the original equation."),
    W("Two steps",
      "Solve 3y − 4 = 17.",
      [("3y − 4 + 4 = 17 + 4", "undo − 4: add 4 to both sides"), ("3y = 21", ""), ("3y ÷ 3 = 21 ÷ 3", "undo × 3: divide both sides by 3"), ("y = 7", "")],
      "y = 7", check="3 × 7 − 4 = 21 − 4 = 17. ✓"),
    W("Division in the equation",
      "Solve n/5 + 2 = 9.",
      [("n/5 = 7", "subtract 2 from both sides"), ("n = 35", "multiply both sides by 5")],
      "n = 35", check="35 ÷ 5 + 2 = 9. ✓"),
    W("Constructing an equation",
      "I think of a number, double it and add 9. The answer is 31. Find my number.",
      [("Let the number be n", "choose a letter"), ("2n + 9 = 31", "write the words as an equation"), ("2n = 22", "subtract 9 from both sides"), ("n = 11", "divide both sides by 2")],
      "11", check="Double 11 is 22, add 9 is 31. ✓"),
    W("A real-life equation",
      "A taxi costs $4 plus $3 per km. A ride cost $25. How far was it?",
      [("3d + 4 = 25", "d = distance in km"), ("3d = 21", "subtract 4"), ("d = 7", "divide by 3")],
      "7 km", check="3 × 7 + 4 = 25. ✓"),
    Y("Construct and solve",
      num("m7u02s5t03", "Ana is 4 years older than twice her brother's age. Ana is 22. How old is her brother?", 9, "Let b = his age: 2b + 4 = 22.", "2b = 18, b = 9. Check: 2 × 9 + 4 = 22.",
          errs=[(13, "Undo + 4 first, then halve: (22 − 4) ÷ 2."), (7, "Halve after subtracting 4.")])),
    ER("Undoing in the wrong order",
       "Solve 4x + 8 = 20.",
       ["4x + 8 = 20", "x + 8 = 5", "x = −3"],
       1,
       "Dividing only the 4x by 4 breaks the balance. Undo + 8 first (last operation), then ÷ 4.",
       [("4x = 12", "subtract 8 from both sides"), ("x = 3", "divide both sides by 4"), ("Check: 4 × 3 + 8 = 20 ✓", "")],
       "Find the first wrong line.", id="m7u02s5t04"),
    X("Doing something to one side only",
      "Every step must be done to BOTH sides, like adding or removing the same weight from both pans."),
    T("Always check",
      "Substitute your answer back into the original equation. If both sides match, you are right."),
    K("What to remember",
      "An equation is a balance; the solution makes both sides equal.",
      "Do the same to both sides; undo the operations in reverse order.",
      "Write each step on a new line, e.g. 3x + 5 − 5 = 20 − 5.",
      "Construct an equation from words by choosing a letter for the unknown."),
    stops=[
        (0, num("m7u02s5k01", "Before you go on: 2 bags of x marbles and 5 marbles balance 13 marbles. How many in each bag?", 4, "Take the 5 off both sides first.", "13 − 5 = 8, 8 ÷ 2 = 4.",
                errs=[(9, "(13 + 5) ÷ 2? Take the 5 away, don't add."), (6.5, "Remove the 5 loose marbles first.")])),
        (4, num("m7u02s5k02", "Solve 5x = 45.", 9, "Divide both sides by 5.", "x = 9.", errs=[(40, "Undo × 5 by dividing.")])),
        (9, num("m7u02s5k03", "Solve 2m + 7 = 19.", 6, "Subtract 7, then divide by 2.", "2m = 12, m = 6.", errs=[(13, "Divide after subtracting 7.")])),
        (14, num("m7u02s5k04", "Quick check: solve y/4 − 1 = 5.", 24, "Add 1, then multiply by 4.", "y/4 = 6, y = 24.", errs=[(16, "Add 1 first, do not take it away. Then multiply by 4.")])),
    ],
    practice={
        "req": [
            num("m7u02s5r01", "Solve x + 9 = 23.", 14, "", "14.", obj="O5"),
            num("m7u02s5r02", "Solve 6y = 54.", 9, "", "9.", obj="O5"),
            num("m7u02s5r03", "Solve n/3 = 8.", 24, "Multiply both sides by 3.", "24.", errs=[(2.67, "Undo ÷ 3 by × 3.")], obj="O5"),
            num("m7u02s5r04", "Solve 4a + 3 = 31.", 7, "", "4a = 28, a = 7.", obj="O5"),
            num("m7u02s5r05", "Solve 5b − 6 = 29.", 7, "", "5b = 35, b = 7.", obj="O5"),
            num("m7u02s5r06", "Solve 2(x + 3) = 20.", 7, "Expand, or divide both sides by 2 first.", "x + 3 = 10, x = 7.", obj="O5"),
            num("m7u02s5r07", "I think of a number, multiply it by 3 and subtract 5. I get 16. What is the number?", 7, "3n − 5 = 16.", "3n = 21, n = 7.", obj="O5"),
            mcq("m7u02s5r08", "Which is the first step to solve 7x − 2 = 26?", [("Add 2 to both sides", True, "Undo the last operation, − 2."), ("Divide both sides by 7", False, "That comes second."), ("Subtract 2 from both sides", False, "Undo − 2 with + 2.")],
                "What was done last?", "Add 2 to both sides.", obj="O5"),
        ],
        "prac": [
            num("m7u02s5p01", "Solve 3x + 11 = 2.", -3, "", "3x = −9, x = −3.", obj="O5"),
            num("m7u02s5p02", "Solve 10 − x = 4.", 6, "What must you take from 10 to get 4?", "x = 6.", errs=[(-6, "Check: 10 − (−6) = 16.")], obj="O5"),
            num("m7u02s5p03", "The perimeter of a square is 52 cm. Write an equation and find the side length (cm).", 13, "4s = 52.", "s = 13.", obj="O5"),
            num("m7u02s5p04", "A gym charges $15 to join and $8 per visit. Lin paid $87. How many visits?", 9, "8v + 15 = 87.", "8v = 72, v = 9.", obj="O5", skill="Problem solving"),
            num("m7u02s5p05", "The angles of a triangle are x, 2x and 3x degrees. Find x.", 30, "They add to 180°.", "6x = 180, x = 30.", diff="H", obj="O5"),
            num("m7u02s5p06", "Solve (k − 4)/2 = 6.", 16, "Multiply by 2 first.", "k − 4 = 12, k = 16.", obj="O5"),
            explain("m7u02s5p07", "Explain each step you would use to solve 5x + 4 = 39.", [("subtract 4 from both sides → 5x = 35", ["35|subtract 4|minus 4|take away 4"]), ("divide both sides by 5 → x = 7", ["\\b7\\b|divide by 5|÷ ?5"]), ("both sides", ["both sides"])],
                    2, "Subtract 4 from both sides: 5x = 35. Divide both sides by 5: x = 7. Check: 5 × 7 + 4 = 39.", "", obj="O5"),
            num("m7u02s5p08", "Solve 3(y − 2) = 21.", 9, "", "y − 2 = 7, y = 9.", obj="O5"),
        ],
        "adv": [
            num("m7u02s5a01", "* Advanced. Three consecutive whole numbers add to 72. What is the smallest?", 23, "n + (n + 1) + (n + 2) = 72.", "3n + 3 = 72, n = 23.", diff="VH", obj="O5"),
            num("m7u02s5a02", "* Advanced. A rectangle has length 2w + 3 and width w. Its perimeter is 36. Find w.", 5, "2(2w + 3) + 2w = 36.", "6w + 6 = 36, w = 5.", diff="VH", obj="O5"),
            num("m7u02s5a03", "* Advanced. Solve 5x + 3 = 2x + 18.", 5, "Take 2x from both sides first.", "3x + 3 = 18, x = 5.", diff="VH", obj="O5"),
            mcq("m7u02s5a04", "* Advanced. Which equation has the solution x = −2?", [("3x + 10 = 4", True, "−6 + 10 = 4."), ("2x + 1 = 5", False, "x = 2."), ("x − 2 = 0", False, "x = 2."), ("4x = 8", False, "")],
                "Substitute −2 into each.", "3(−2) + 10 = 4.", diff="H", obj="O5"),
        ],
        "more": [
            num("m7u02s5m01", "Solve x − 15 = 8.", 23, "", "23.", obj="O5"),
            num("m7u02s5m02", "Solve 9m = 72.", 8, "", "8.", obj="O5"),
            num("m7u02s5m03", "Solve 2p + 5 = 17.", 6, "", "6.", obj="O5"),
            num("m7u02s5m04", "Solve 4q − 7 = 13.", 5, "", "5.", obj="O5"),
            num("m7u02s5m05", "Solve t/6 + 3 = 5.", 12, "", "12.", obj="O5"),
            num("m7u02s5m06", "Solve 6(z + 1) = 42.", 6, "", "6.", obj="O5"),
        ],
    },
)

# =====================================================================================================
# 2.6 Inequalities (open intervals with < and >, number lines)
# =====================================================================================================
NOTES[(2, "2.6")] = L(
    H("Height limit",
      "A ride at a theme park says: **you must be taller than 120 cm**.",
      "Can a child who is exactly 120 cm go on? What about 120.5 cm? How could you write the rule in maths? Try it before you read on."),
    R("Inequality signs",
      "**<** means 'is less than' and **>** means 'is greater than'. The open side faces the bigger number: 3 < 8, 8 > 3.",
      qq=mcq("m7u02s6t01", "Which is true?", [("−4 < −1", True, "−4 is further left on the number line."), ("−4 > −1", False, "−1 is bigger than −4."), ("5 < 2", False, ""), ("0 > 3", False, "")],
             "Picture a number line.", "−4 < −1.")),
    I("Inequalities with a letter",
      "An **inequality** like **h > 120** describes a whole range of values: h can be any number greater than 120 – 121, 130, 120.5 … but not 120 itself.",
      fig=INEQ(min=116, max=126, a=120, dir="right"),
      then=["On a number line we draw an **open circle** at 120 (because 120 is not included) and an arrow to the right (the bigger numbers).",
            "x < −2 means any number less than −2: open circle at −2, arrow to the left."]),
    I("Between two values",
      "−1 < x < 4 means x is greater than −1 **and** less than 4: x is between −1 and 4.",
      fig=INEQ(min=-3, max=6, a=-1, b=4),
      then=["Draw open circles at both ends and join them. If x must be an **integer**, the possible values are 0, 1, 2, 3."]),
    Y("Read the inequality",
      mcq("m7u02s6t02", "Which integers satisfy 2 < n < 6?", [("3, 4, 5", True, "Greater than 2 and less than 6."), ("2, 3, 4, 5, 6", False, "2 and 6 are not included (< not ≤)."),
                                                       ("3, 4, 5, 6", False, "6 is not less than 6."), ("2, 3, 4, 5", False, "2 is not greater than 2.")],
          "The end values are NOT included.", "3, 4 and 5.")),
    M("How do I write and show an inequality?",
      "Decide whether the letter is greater than (>) or less than (<) the boundary.",
      "Draw an open circle at the boundary (the boundary is not included).",
      "Draw the line in the direction of the values that work: right for >, left for <.",
      "For 'between', use two signs: a < x < b."),
    W("From words",
      "Write an inequality for: 'the temperature t was below −3 °C'.",
      [("below means less than", ""), ("t < −3", "")],
      "t < −3", check="−5 works (−5 < −3), −2 does not. ✓"),
    W("From a number line",
      "A number line shows an open circle at 1 and an arrow to the right. Write the inequality.",
      [("open circle → 1 is not included", ""), ("arrow right → bigger numbers", ""), ("x > 1", "")],
      "x > 1", fig=INEQ(a=1, dir="right")),
    W("Integers in a range",
      "List the integers x that satisfy −3 < x < 2.",
      [("greater than −3: start at −2", "−3 is not included"), ("less than 2: stop at 1", "2 is not included"), ("−2, −1, 0, 1", "")],
      "−2, −1, 0, 1", check="4 integers; −3 and 2 are both excluded. ✓"),
    W("Writing the reverse way",
      "Write 10 > y another way.",
      [("10 > y means y is less than 10", "read it from the letter"), ("y < 10", "")],
      "y < 10", check="Both say the same: y = 9 works, y = 11 does not. ✓"),
    Y("Write it",
      mcq("m7u02s6t03", "A lift can carry fewer than 8 people. Which inequality shows p, the number of people?", [("p < 8", True, ""), ("p > 8", False, "Fewer means less than."), ("8 < p", False, "That says p is more than 8.")],
          "'Fewer than' means 'less than'.", "p < 8.")),
    ER("Including the boundary",
       "List the integers that satisfy 4 < x < 8.",
       ["x is between 4 and 8", "so x = 4, 5, 6, 7, 8", "That is 5 integers."],
       1,
       "With < the end values are not included: 4 is not greater than 4 and 8 is not less than 8. The integers are 5, 6, 7.",
       [("x = 5, 6, 7", ""), ("That is 3 integers.", "")],
       "Find the first wrong line.", id="m7u02s6t04"),
    X("Pointing the wrong way",
      "x > 3 goes to the RIGHT (bigger numbers). The arrow follows the open end of the sign when x is written first."),
    T("Test a value",
      "Pick a number on your arrow and check it in the inequality. If it is false, your arrow points the wrong way."),
    K("What to remember",
      "x > a: x is greater than a; x < a: x is less than a. a itself is not included.",
      "On a number line: open circle at the boundary, line towards the values that work.",
      "a < x < b means x is between a and b.",
      "List integers carefully: the boundary values are left out."),
    stops=[
        (0, mcq("m7u02s6k01", "Before you go on: you must be taller than 120 cm. Can someone who is exactly 120 cm go on?", [("No", True, "Exactly 120 is not taller than 120."), ("Yes", False, "'Taller than' leaves out 120 itself.")],
                "Is 120 taller than 120?", "No.")),
        (4, mcq("m7u02s6k02", "Which number satisfies x < −2?", [("−5", True, ""), ("−2", False, "−2 is not less than −2."), ("0", False, ""), ("−1", False, "−1 > −2.")], "", "−5.")),
        (9, num("m7u02s6k03", "How many integers satisfy −2 < x < 3?", 4, "List them.", "−1, 0, 1, 2.", errs=[(6, "−2 and 3 are not included."), (5, "List: −1, 0, 1, 2.")])),
        (14, mcq("m7u02s6k04", "Quick check: which inequality means 'n is at least 1 and less than 5' for integers n = 1, 2, 3, 4?", [("0 < n < 5", True, "For integers, greater than 0 starts at 1."), ("1 < n < 5", False, "That leaves out 1."), ("0 < n < 4", False, "That leaves out 4.")],
                 "Which open interval contains exactly 1, 2, 3, 4?", "0 < n < 5.")),
    ],
    practice={
        "req": [
            mcq("m7u02s6r01", "Which sign makes '−7 ☐ −3' true?", [("<", True, ""), (">", False, "−7 is further left."), ("=", False, "")], "", "<.", obj="O6"),
            mcq("m7u02s6r02", "Which number does NOT satisfy x > 4?", [("4", True, "4 is not greater than 4."), ("4.1", False, ""), ("10", False, ""), ("5", False, "")], "", "4.", obj="O6"),
            mcq("m7u02s6r03", "Which inequality is shown: open circle at 2, arrow to the left?", [("x < 2", True, ""), ("x > 2", False, "Left means smaller."), ("2 < x", False, "")], "", "x < 2.", fig=INEQ(a=2, dir="left"), obj="O6"),
            short("m7u02s6r04", "List the integers that satisfy 1 < x < 5, separated by commas.", ["2, 3, 4", "2,3,4", "/^\\s*2\\s*,\\s*3\\s*,\\s*4\\s*$/"], "1 and 5 are not included.", "2, 3, 4.", obj="O6"),
            num("m7u02s6r05", "What is the largest integer that satisfies n < 7?", 6, "", "6.", errs=[(7, "7 is not less than 7.")], obj="O6"),
            num("m7u02s6r06", "What is the smallest integer that satisfies y > −4?", -3, "", "−3.", errs=[(-4, "−4 is not greater than −4."), (-5, "−5 < −4.")], obj="O6"),
            mcq("m7u02s6r07", "Children under 12 travel free. Which shows the ages a that travel free?", [("a < 12", True, ""), ("a > 12", False, ""), ("12 < a", False, "")], "'Under' = less than.", "a < 12.", obj="O6"),
            mcq("m7u02s6r08", "Which is the same as 9 > m?", [("m < 9", True, ""), ("m > 9", False, ""), ("9 < m", False, "")], "Read it from m.", "m < 9.", obj="O6"),
        ],
        "prac": [
            num("m7u02s6p01", "How many integers satisfy −5 < x < 0?", 4, "", "−4, −3, −2, −1.", obj="O6"),
            mcq("m7u02s6p02", "Which inequality has −1, 0, 1 as its only integer solutions?", [("−2 < x < 2", True, ""), ("−1 < x < 1", False, "Only 0."), ("−2 < x < 1", False, "−1, 0."), ("−1 < x < 2", False, "0, 1.")], "", "−2 < x < 2.", obj="O6"),
            mcq("m7u02s6p03", "The number line shows open circles at −2 and 3 joined by a line. Which inequality?", [("−2 < x < 3", True, ""), ("x > 3", False, ""), ("−2 > x > 3", False, "Impossible.")], "", "−2 < x < 3.", fig=INEQ(a=-2, b=3), obj="O6"),
            mcq("m7u02s6p04", "A bag must weigh less than 23 kg. Which mass is allowed?", [("22.9 kg", True, ""), ("23 kg", False, "Not less than 23."), ("23.1 kg", False, "")], "", "22.9 kg.", obj="O6"),
            num("m7u02s6p05", "x is an integer with 3x > 10 and x < 6. How many values can x take?", 2, "3x > 10 → x > 3.33…", "x = 4 or 5.", diff="H", obj="O6"),
            explain("m7u02s6p06", "Explain the difference between 'x > 5' and 'x = 5'.", [("x > 5 is many values / a range", ["many|range|any|all|infinitely|lots"]), ("5 is not included in x > 5", ["not include|not 5|excluded|bigger than 5"])],
                    2, "x = 5 has one value. x > 5 is a range: any number bigger than 5 (5.1, 6, 100 …), and 5 itself is not included.", "", obj="O6"),
            short("m7u02s6p07", "List the integers that satisfy −1 < x < 3.", ["0, 1, 2", "0,1,2", "/^\\s*0\\s*,\\s*1\\s*,\\s*2\\s*$/"], "", "0, 1, 2.", obj="O6"),
            mcq("m7u02s6p08", "Which number is in −0.5 < x < 0.5?", [("0.25", True, ""), ("0.5", False, "Not included."), ("−1", False, ""), ("0.75", False, "")], "", "0.25.", obj="O6"),
        ],
        "adv": [
            num("m7u02s6a01", "* Advanced. x is an integer and 2x + 1 < 9. What is the largest possible x?", 3, "2x + 1 < 9 → 2x < 8 → x < 4.", "x = 3.", diff="VH", obj="O6"),
            mcq("m7u02s6a02", "* Advanced. Which statement is always true when a < b?", [("a + 3 < b + 3", True, "Adding the same to both keeps the order."), ("−a < −b", False, "Try a = 1, b = 2: −1 > −2."), ("a² < b²", False, "Try a = −3, b = 1.")],
                "Test numbers, including negatives.", "Adding the same number keeps the inequality.", diff="VH", obj="O6"),
            explain("m7u02s6a03", "* Advanced. Give one advantage and one disadvantage of showing an inequality on a number line instead of writing it.", [("advantage: easy to see / visual", ["see|visual|picture|clear|quick"]), ("disadvantage: hard to read exact values / takes space", ["exact|space|longer|hard|decimal|time"])],
                    2, "Advantage: you can see the whole range at a glance. Disadvantage: it is harder to show exact or decimal boundary values, and it takes longer to draw.", "", obj="O6"),
        ],
        "more": [
            mcq("m7u02s6m01", "Which sign makes '0 ☐ −6' true?", [(">", True, ""), ("<", False, "")], "", ">.", obj="O6"),
            num("m7u02s6m02", "Largest integer with x < −1?", -2, "", "−2.", obj="O6"),
            num("m7u02s6m03", "Smallest integer with x > 2.5?", 3, "", "3.", obj="O6"),
            short("m7u02s6m04", "List the integers with 5 < x < 9.", ["6, 7, 8", "6,7,8", "/^\\s*6\\s*,\\s*7\\s*,\\s*8\\s*$/"], "", "6, 7, 8.", obj="O6"),
            mcq("m7u02s6m05", "'The speed limit is 50 km/h.' Speeds s that break the limit:", [("s > 50", True, ""), ("s < 50", False, "")], "", "s > 50.", obj="O6"),
            num("m7u02s6m06", "How many integers satisfy −3 < x < 3?", 5, "", "−2, −1, 0, 1, 2.", obj="O6"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): bar models and function machines for writing expressions and solving equations,
# blocks for like terms, area models for expanding brackets, number lines for inequalities. Two equations become show-your-working.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, steps, tri_pts

BAR = lambda *rows: {"kind": "bars", "rows": list(rows)}
ROW = lambda segs, total=None, label=None: dict({"segs": [s if isinstance(s, dict) else {"t": s[0], "w": s[1], **({"c": s[2]} if len(s) > 2 else {})} for s in segs]}, **({"total": total} if total is not None else {}), **({"label": label} if label else {}))
MAC = lambda inp, ops, out="?": {"kind": "machine", "inp": inp, "ops": list(ops), "out": out}
AREA = lambda side, top, tw=None: dict({"kind": "areamodel", "side": list(side), "top": list(top)}, **({"tw": tw} if tw else {}))
SQ = lambda lab: {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [lab] * 4, "right": [0, 1, 2, 3]}
RECT = lambda w, h, lw, lh: {"kind": "shape", "pts": [[0, 0], [w, 0], [w, h], [0, h]], "s": [lw, lh, "", ""], "right": [0, 1, 2, 3]}
INEQ = lambda a, b=None, lo=-6, hi=8, **k: dict({"kind": "ineq", "min": lo, "max": hi, "a": a}, **({"b": b} if b is not None else {}), **k)
_T = r"(\d*)([a-z])"


def _blocks(expr):
    """'2x + 3y + 4x' → a row of blocks, one colour per letter (positive terms only)"""
    terms = [t.strip() for t in expr.split("+")]
    if any("−" in t or "-" in t for t in terms): return None
    segs, col = [], {}
    for t in terms:
        m = _re.fullmatch(_T, t)
        if m:
            k = int(m[1] or 1); c = col.setdefault(m[2], len(col))
            if k > 10: return None
            segs += [(m[2], 1, c)] * k
        elif t.isdigit() and int(t) <= 10: segs += [("1", 0.5, 4)] * int(t)
        else: return None
    return BAR(ROW(segs, label=expr)) if 2 <= len(segs) <= 14 else None


def _pic(q):
    p = q["prompt"]
    m = _re.match(r"^Simplify (.+)\.$", p)
    if m:
        f = _blocks(m[1])
        if f: return f, f"The blocks show {m[1]}. Simplify it."
    m = _re.match(r"^Expand (\d+|[a-z])\((.+) ([+−]) (.+)\)\.$", p)
    if m: return AREA([m[1]], [m[2], (m[3] if m[3] == "−" else "") + m[4]], [2, 1]), f"Use the area model: write the area of each part, then add them. Expand {m[1]}({m[2]} {m[3]} {m[4]})."
    m = _re.match(r"^Solve (\d*)([a-z]) ([+−]) (\d+) = (\d+)\.$", p)
    if m:
        k, v, op, c, r = int(m[1] or 1), m[2], m[3], m[4], m[5]
        if k <= 8:
            if op == "+": return BAR(ROW([(v, 2)] * k + [(c, 1.5, 1)], r)), p
            return BAR(ROW([(v, 2)] * k, label=f"{k if k > 1 else ''}{v}"), ROW([(r, 2 * k - 1.5, 2), (c, 1.5, 1)], label="the same length")), p
    m = _re.match(r"^Solve (\d+)([a-z]) = (\d+)\.$", p)
    if m and int(m[1]) <= 9: return BAR(ROW([(m[2], 1)] * int(m[1]), m[3])), p
    m = _re.match(r"^Solve ([a-z])/(\d+) = (\d+)\.$", p)
    if m and int(m[2]) <= 8: return BAR(ROW([(m[3], 1)] * int(m[2]), m[1])), p
    m = _re.match(r"^Solve (\d+)\(([a-z]) ([+−]) (\d+)\) = (\d+)\.$", p)
    if m and m[3] == "+" and int(m[1]) <= 6: return BAR(ROW([(m[2], 2), (m[4], 1, 1)] * int(m[1]), m[5])), p
    m = _re.match(r"^Find (.+) when ([a-z]) = (−?\d+)\.$", p)
    if m:
        e, v, x = m[1], m[2], m[3]; ops = None
        mm = _re.fullmatch(rf"(\d+){v} ([+−]) (\d+)", e)
        if mm: ops = [f"× {mm[1]}", f"{mm[2]} {mm[3]}"]
        mm = _re.fullmatch(rf"(\d+)\({v} ([+−]) (\d+)\)", e)
        if mm: ops = [f"{mm[2]} {mm[3]}", f"× {mm[1]}"]
        mm = _re.fullmatch(rf"{v}² ([+−]) (\d+)", e)
        if mm: ops = ["square it", f"{mm[1]} {mm[2]}"]
        if ops: return MAC(x, ops), f"The function machine shows {e}. Find {e} when {v} = {x}."
    m = _re.match(r"^List the integers (?:that satisfy |with )(−?\d+) < x < (−?\d+)", p)
    if m:
        a, b = int(m[1].replace("−", "-")), int(m[2].replace("−", "-")); return INEQ(a, b, min(a, 0) - 2, max(b, 0) + 2)
    m = _re.match(r"^How many integers satisfy (−?\d+) < x < (−?\d+)\?$", p)
    if m:
        a, b = int(m[1].replace("−", "-")), int(m[2].replace("−", "-")); return INEQ(a, b, min(a, 0) - 2, max(b, 0) + 2)
    return None


add_figs(NOTES, {
    "m7u02s1r01": BAR(ROW([("n", 3), ("8", 1.5, 1)], "?")),
    "m7u02s1r02": BAR(ROW([("m", 4)]), ROW([("?", 2.6, 2), ("5", 1.4, 1)])),
    "m7u02s1r03": MAC("x", ["× 4", "− 1"]),
    "m7u02s1r04": MAC("y", ["+ 2", "× 5"]),
    "m7u02s1r06": BAR(ROW([("a", 1), ("a", 1), ("a", 1), ("p", 1.3, 1), ("p", 1.3, 1)], "cost of 3 apples and 2 pears")),
    "m7u02s1r08": BAR(ROW([("n", 1)] * 5, label="n + n + n + n + n")),
    "m7u02s1p01": SQ("s cm"),
    "m7u02s1p03": BAR(ROW([("8", 1)] * 4 + [("…", 1, 4)], "p pizzas of 8 slices"), ROW([("left", 3.5, 2), ("3", 1.5, 1)], label="after 3 are eaten")),
    "m7u02s1p05": MAC("k", ["− 3", "÷ 2"]),
    "m7u02s1p08": MAC("d km", ["× 2", "+ 5"], "cost ($)"),
    "m7u02s1a01": BAR(ROW([("n", 3)]), ROW([("n", 3), ("1", 0.6, 1)]), ROW([("n", 3), ("1", 0.6, 1), ("1", 0.6, 1)])),
    "m7u02s1a03": RECT(7, 3, "w + 3", "w"),
    "m7u02s1m01": MAC("n", ["÷ 5"]),
    "m7u02s1m02": MAC("a", ["× 2", "− b"]),
    "m7u02s1m03": MAC("x", ["+ 4", "× 7"]),
    "m7u02s1m05": BAR(ROW([("500", 1)], label="500 cents"), ROW([("c", 0.15, 1)] * 4 + [("change", 0.4, 2)])),
    "m7u02s1m06": MAC("m", ["square it", "+ m"]),
    "m7u02s2r05": RECT(12, 7, "l = 12", "w = 7"),
    "m7u02s2r06": MAC("4", ["× 3", "take it from 20"]),
    "m7u02s2r07": BAR(ROW([("$3", 1)] * 5 + [("…", 1, 4)], "C for n cakes")),
    "m7u02s2r08": MAC("C = 15", ["× 2", "+ 30"], "F"),
    "m7u02s2p05": MAC("m months", ["× 15", "+ 20"], "T ($)"),
    "m7u02s2p06": MAC("12", ["× 15", "+ 20"], "T"),
    "m7u02s2m01": MAC("3", ["× 6", "− 4"]),
    "m7u02s2m04": SQ("s = 13"),
    "m7u02s2a01": MAC("m", ["× 15", "+ 20"], "185"),
    "m7u02s3r07": RECT(6, 2.5, "3y", "y + 2"),
    "m7u02s3p04": {"kind": "shape", "pts": [[0, 0], [2, 0], [2.618, 1.902], [1, 3.078], [-0.618, 1.902]], "s": ["2t + 1"] * 5},
    "m7u02s3a01": {"kind": "shape", "pts": [[0, 0], [8, 0], [3, 5]], "s": ["4x − 3", "?", "2x + 1"], "note": "Perimeter = 9x + 4"},
    "m7u02s4p04": AREA(["3"], ["x", "5"], [2, 1]),
    "m7u02s4p06": AREA(["9"], ["100", "2"], [4, 1]),
    "m7u02s4m06": AREA(["7"], ["50", "3"], [4, 1]),
    "m7u02s4a04": SQ("a + 3"),
    "m7u02s5r07": MAC("?", ["× 3", "− 5"], "16"),
    "m7u02s5p03": SQ("s"),
    "m7u02s5p05": {"kind": "shape", "pts": tri_pts(30, 60), "ang": ["x", "2x", "3x"]},
    "m7u02s5a01": BAR(ROW([("n", 3)]), ROW([("n", 3), ("1", 0.6, 1)]), ROW([("n", 3), ("1", 0.6, 1), ("1", 0.6, 1)], "72 altogether")),
    "m7u02s5a03": BAR(ROW([("x", 1)] * 5 + [("3", 0.6, 1)], label="5x + 3"), ROW([("x", 1)] * 2 + [("18", 3.6, 2)], label="2x + 18")),
    "m7u02s6r03": INEQ(2, None, -4, 6, dir="left"),
    "m7u02s6r05": INEQ(7, None, 0, 10, dir="left"),
    "m7u02s6r06": INEQ(-4, None, -8, 3),
    "m7u02s6p03": INEQ(-2, 3, -5, 6),
    "m7u02s6p01": INEQ(-5, 0, -7, 3),
    "m7u02s6m02": INEQ(-1, None, -7, 3, dir="left"),
    "m7u02s6m03": {"kind": "numline", "min": 0, "max": 6, "minor": 2, "marks": [2.5]},
    # show your working
    "m7u02s5p04": steps("m7u02s5p04", "A gym charges $15 to join and $8 per visit. Lin paid $87. Write an equation and solve it to find how many visits she made. Show your working.", 9, [[72, 9]],
                        ["15 + 8v = 87", "8v = 72", "v = 9"], "Take away the joining fee first.", "15 + 8v = 87, so 8v = 72 and v = 9 visits.",
                        traps=[(10.875, "87 ÷ 8 forgets the $15 joining fee.")], unit="visits", vars="v", diff="M", obj="O5",
                        fig=BAR(ROW([("15", 1.5, 1)] + [("8", 1)] * 9, "87"))),
    "m7u02s5a02": steps("m7u02s5a02", "* Advanced. A rectangle has length 2w + 3 and width w. Its perimeter is 36. Find w. Show your working.", 5, [[6, 30, 5], [18, 15, 5]],
                        ["2(2w + 3) + 2w = 36", "6w + 6 = 36", "6w = 30", "w = 5"], "Add all four sides, or use half the perimeter: length + width = 18.",
                        "2(2w + 3) + 2w = 6w + 6 = 36, so 6w = 30 and w = 5. Or: 2w + 3 + w = 18, 3w = 15, w = 5.",
                        traps=[(13, "That is the length 2w + 3. The question asks for w.")], unit="", vars="w", diff="VH", obj="O5", fig=RECT(7, 3, "2w + 3", "w")),
})
auto_figs(NOTES, _pic)


def test_pic(q):
    """Unit Test pictures: the practice rules plus the test-only wordings"""
    r = _pic(q)
    if r is not None: return r
    p = q["prompt"]
    m = _re.search(r"cost (\w+) cents and (\w+) cost (\w) cents\. Write an expression for the cost of (\d+) \w+ and (\d+)", p)
    if m: return BAR(ROW([(m[3] if False else "p" if "pens" in p else m[3], 1)] * int(m[4]) + [("r", 1.3, 1)] * int(m[5])))
    m = _re.search(r"value of xy when x = (\d+) and y = (\d+)", p)
    if m: return RECT(int(m[1]), int(m[2]), f"x = {m[1]}", f"y = {m[2]}")
    m = _re.search(r"between (−\d+) and (−\d+)", p)
    if m: a, b = int(m[1].replace("−", "-")), int(m[2].replace("−", "-")); return {"kind": "numline", "min": min(a, b) - 2, "max": max(a, b, 0) + 1, "step": 1 if abs(a - b) < 20 else 5, "marks": [a, b]}
    m = _re.search(r"Kim's expression is (\d+)n \+ (\d+)\. When she uses her number she gets (\d+)", p)
    if m: return BAR(ROW([("n", 1)] * int(m[1]) + [(m[2], 1.5, 1)], m[3]))
    m = _re.search(r"Fill the gap: (\d+)\(x \+ ☐\) = (\d+)x \+ (\d+)", p)
    if m: return AREA([m[1]], ["x", "☐"], [2, 1])
    m = _re.search(r"Explain why (\d+)\(x \+ (\d+)\) is not the same as", p)
    if m: return AREA([m[1]], ["x", m[2]], [2, 1])
    m = _re.search(r"Explain how to solve (\d+)x \+ (\d+) = (\d+)", p)
    if m: return BAR(ROW([("x", 1)] * int(m[1]) + [(m[2], 1, 1)], m[3]))
    m = _re.search(r"a square with side (\d)x, and a rectangle (\d)x by (\d)x", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [f"{m[1]}x"] * 4, "right": [0, 1, 2, 3]}
    m = _re.search(r"angles of a triangle are x°, 2x° and (\d+)°", p)
    if m: x = (180 - int(m[1])) / 3; return {"kind": "shape", "pts": tri_pts(x, 2 * x), "ang": ["x°", "2x°", f"{m[1]}°"]}
    m = _re.search(r"Lily has (\d+) packs and (\d+) extra", p)
    if m: return BAR(ROW([("c", 1)] * int(m[1]) + [(m[2], 1, 1)]))
    m = _re.search(r"Write (\d+)x \+ (\d+) with a bracket", p)
    if m: return AREA([m[1]], ["x", "☐"], [2, 1])
    return None
add_figs(NOTES, {   # second pass: more pictures that carry the numbers or the structure
    "m7u02s1p02": {"kind": "numline", "min": 0, "max": 6, "bare": True, "ticks": [[1, "sister now"], [3, "Tom: t"], [5, "sister in 5 years"]], "hops": [{"from": 3, "by": -2, "label": "− 3"}, {"from": 1, "by": 4, "label": "+ 5"}]},
    "m7u02s1p07": BAR(ROW([("n", 1)] * 4, label="4n"), ROW([("n", 1), ("4", 1.6, 1)], label="n + 4")),
    "m7u02s1a02": AREA(["2"], ["x", "1"], [2, 1]),
    "m7u02s2r04": MAC("a = 4, b = 6", ["2a + 3b"], "?"),
    "m7u02s2p02": MAC("28", ["÷ 4", "+ 6"]),
    "m7u02s2p04": MAC("−3", ["× 2", "add 8"]),
    "m7u02s2p08": MAC("d = 150, t = 3", ["d ÷ t"], "s"),
    "m7u02s2m05": MAC("−1", ["× 2", "take it from 5"]),
    "m7u02s2m06": {"kind": "solid", "solid": "cuboid", "labels": {"a": "a = 2", "b": "b = 3", "c": "c = 5"}},
    "m7u02s2a04": MAC("h hours", ["× 25", "+ 30"], "C ($)"),
    "m7u02s3r02": BAR(ROW([("n", 1)] * 9, label="9n"), ROW([("n", 1, 1)] * 5 + [("?", 4, 2)], label="take away 5n")),
    "m7u02s3r04": BAR(ROW([("p", 1)] * 5 + [("1", 0.5, 4)] * 7, label="5p + 7"), ROW([("p", 1, 1)] * 2 + [("1", 0.5, 4)] * 3, label="− 2p, + 3")),
    "m7u02s3p05": BAR(ROW([("x", 1)] * 2 + [("x", 1, 1)] * 7 + [("x", 1, 2)] * 6, label="2x + 7x + 6x")),
    "m7u02s3m03": BAR(ROW([("m", 1)] * 4, label="4m"), ROW([("m", 1, 1)] * 7, label="take away 7m")),
    "m7u02s4r06": AREA(["2"], ["x", "3"], [2, 1]),
    "m7u02s4r08": AREA(["4"], ["2t", "−5"], [2, 1]),
    "m7u02s4p05": AREA(["☐"], ["2y", "3"], [2, 1]),
    "m7u02s4p08": AREA(["5"], ["c", "1"], [2, 1]),
    "m7u02s4a03": AREA(["4"], ["n", "7"], [2, 1]),
    "m7u02s4m05": AREA(["2"], ["y", "4"], [2, 1]),
    "m7u02s5r08": BAR(ROW([("x", 1)] * 7, label="7x"), ROW([("26", 5.5, 2), ("2", 1.5, 1)], label="the same length")),
    "m7u02s5p02": BAR(ROW([("10", 1)], label="10"), ROW([("x", 0.6, 1), ("4", 0.4, 2)])),
    "m7u02s5p06": BAR(ROW([("6", 1), ("6", 1)], "k − 4")),
    "m7u02s5p07": BAR(ROW([("x", 1)] * 5 + [("4", 1, 1)], "39")),
    "m7u02s5p08": BAR(ROW([("y − 2", 1)] * 3, "21")),
    "m7u02s5m05": BAR(ROW([("t ÷ 6", 2), ("3", 1.4, 1)], "5")),
    "m7u02s6r01": {"kind": "numline", "min": -9, "max": 1, "marks": [-7, -3]},
    "m7u02s6m01": {"kind": "numline", "min": -8, "max": 2, "marks": [0, -6]},
})
