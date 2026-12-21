#!/usr/bin/env python3
"""End of Unit Test pilot: Maths Stage 8 Units 1-3 (school EOS style, Camday originals).
Writes web/content/eou/<unit>.json (paper) and <unit>.key.json (answer key). Arithmetic in the keys is asserted below."""
import json, math, os
from fractions import Fraction as Fr
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../web/content/eou')


def P(l=None, q=None, a=None, m=1, **k):   # one part
    d = {'l': l, 'q': q, 'a': a, 'm': m, **k}
    return {x: y for x, y in d.items() if y is not None}


def H(n, q, *parts, **k):   # the harder thinking question that ends each section (owner 22 Dec)
    return Q(n, q, *parts, hard=True, **k)


def Q(n, q, *parts, **k):
    return {'n': n, 'q': q, 'parts': list(parts), **k}


def lcm(a, b): return a * b // math.gcd(a, b)


# ---------------- Unit 1 Integers ----------------
assert 60 == 2**2 * 3 * 5 and 140 == 2**2 * 5 * 7 and math.gcd(60, 140) == 20 and lcm(60, 140) == 420
assert 2**3 * 3 * 11 == 264 and 264 * 18 == 2**4 * 3**3 * 11
assert math.gcd(18, 30) == 6 and lcm(18, 30) == 90 and 6 * 90 // 18 == 30
assert lcm(15, 25) == 75 and math.gcd(48, 72) == 24
assert all(59 % d for d in range(2, 8)) and 51 % 3 == 0 and 57 % 3 == 0 and 63 % 3 == 0
assert 20 - 3 * (-2)**2 + 18 // (-6) == 5 and 6 - 2 * (5 + 1) == -6 and 24 // (4 + 2) * -1 == -4
assert 360 == 2**3 * 3**2 * 5 and [k for k in range(1, 361) if 360 % k == 0 and math.isqrt(360 // k)**2 == 360 // k][0] == 10 and 360 // 10 == 6**2
import itertools
assert max(a * (b - c) for a, b, c in itertools.permutations((-5, 2, -3))) == 25 == -5 * (-3 - 2) and sorted(a * (b - c) for a, b, c in itertools.permutations((-5, 2, -3)))[-2] == 21
assert 30 ** (1 / 3) < 10 ** 0.5 < 3.2 and 4**3 * 8**2 == 2**12
assert 4 + 12 == 16 and (-6)**3 == -216 and 14**2 == 196 and 8.3**2 < 70 < 8.4**2 and 27**2 == 729 and 9**3 == 729
u1 = {'unit': 'stage18-unit01', 'title': 'Integers', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Factors, multiples, HCF and LCM', 'code': '8Ni.01', 'qs': [
        Q(2, 'Write each number as a product of its prime factors.', P('a', None, '60 =', 1, lines=2), P('b', None, '140 =', 1, lines=2)),
        Q(3, 'Use your answers to the question above.', P('a', 'Find the highest common factor (HCF) of 60 and 140.', 'HCF =', 1), P('b', 'Find the lowest common multiple (LCM) of 60 and 140.', 'LCM =', 1)),
        Q(4, '264 = 2ᵃ × 3 × 11', P('a', 'Find the value of a.', 'a =', 1), P('b', '264 × 18 = 2ᵇ × 3ᶜ × 11. Find the values of b and c.', ['b =', 'c ='], 2, lines=2)),
        Q(5, 'Two numbers have a highest common factor of 6 and a lowest common multiple of 90. One of the numbers is 18. Find the other number.', P(None, None, 'Answer:', 2, lines=2)),
        Q(6, 'Bus route A leaves the station every 15 minutes. Bus route B leaves every 25 minutes. Both buses leave together at 07:00. At what time do they next leave together?', P(None, None, 'Answer:', 2, lines=2)),
        Q(7, 'Linh has 48 pencils and 72 erasers. She puts them into identical packs with nothing left over.', P('a', 'What is the greatest number of packs she can make?', 'Answer:', 1, lines=1), P('b', 'How many erasers are in each pack?', 'Answer:', 1)),
        H(70, 'N = 2³ × 3² × 5\nFind the smallest positive whole number k so that N ÷ k is a square number. Explain how you know.', P(None, None, 'k =', 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Multiplying and dividing integers', 'code': '8Ni.02', 'qs': [
        Q(8, 'Work out.', P('a', '−9 × 7', '=', 1), P('b', '−56 ÷ −8', '=', 1), P('c', '3 × (−4 − 5)', '=', 1), P('d', '(−36 ÷ 4) × −2', '=', 1)),
        Q(9, 'Write the missing number in each box.', P('a', '−5 × ☐ = 45', '☐ =', 1), P('b', '☐ ÷ −3 = 12', '☐ =', 1)),
        Q(10, 'Work out. Show each step of your working.\n20 − 3 × (−2)² + 18 ÷ (−6)', P(None, None, 'Answer:', 2, lines=3)),
        Q(11, 'Put one pair of brackets in each calculation to make it correct.', P('a', '6 − 2 × 5 + 1 = −6', None, 1, lines=1), P('b', '24 ÷ 4 + 2 × −1 = −4', None, 1, lines=1)),
        H(110, 'Use each of the numbers −5, 2 and −3 once in the boxes.\n☐ × (☐ − ☐)\nMake the answer as large as possible. Write your calculation and its answer.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'C', 'title': 'Square roots and cube roots', 'code': '8Ni.03', 'qs': [
        Q(12, 'Write down', P('a', 'both square roots of 81', 'Answer:', 1), P('b', '∛(−216)', '=', 1), P('c', 'the value of ∛64 + √144', '=', 1)),
        Q(13, 'Which of these is closest to √70?', P(ring=['8.2', '8.4', '8.6', '8.8'], m=1)),
        Q(14, 'Solve these equations. Give all possible values.', P('a', 'x² = 196', 'x =', 1), P('b', 'x³ = −8', 'x =', 1), P('c', 'x² + 25 = 0', 'x =', 1)),
        Q(15, '3⁶ = 729. Use this fact to write down the value of', P('a', '√729', '=', 1), P('b', '∛729', '=', 1)),
        H(150, 'Without using a calculator, write these numbers in order of size, smallest first. Show how you decided.\n3.2    √10    ∛30', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'D', 'title': 'Indices', 'code': '8Ni.04', 'qs': [
        Q(16, 'Draw a ring around the value of 7⁰.', P(ring=['0', '1/7', '1', '7'], m=1)),
        Q(17, 'Write each as a single power.', P('a', '4⁵ × 4³', '=', 1), P('b', '9⁸ ÷ 9²', '=', 1), P('c', '(3⁴)²', '=', 1), P('d', '10⁵ ÷ 10⁷', '=', 1)),
        Q(19, 'Find the value of n.', P('a', '5ⁿ × 5³ = 5¹¹', 'n =', 1), P('b', '6⁷ ÷ 6ⁿ = 6²', 'n =', 1)),
        Q(20, 'Put a tick in the correct box for each statement.', P(tf=['(2³)² = 2⁵', '10⁰ = 1', '10⁻² = 0.01', '3² × 3⁴ = 9⁶'], m=2)),
        H(200, '4³ × 8² = 2ⁿ\nFind the value of n. Show your working.', P(None, None, 'n =', 2, lines=3)),
    ]},
]}
k1 = {'1': {'': {'a': '59', 'note': '51 = 3 × 17, 57 = 3 × 19, 63 = 3 × 21'}},
      '2': {'a': {'a': '60 = 2² × 3 × 5'}, 'b': {'a': '140 = 2² × 5 × 7'}},
      '3': {'a': {'a': '20', 'note': '2² × 5'}, 'b': {'a': '420', 'note': '2² × 3 × 5 × 7'}},
      '4': {'a': {'a': 'a = 3', 'note': '264 = 8 × 33 = 2³ × 3 × 11'}, 'b': {'a': 'b = 4, c = 3', 'note': '18 = 2 × 3², so 264 × 18 = 2⁴ × 3³ × 11. 1 mark each'}},
      '5': {'': {'a': '30', 'note': 'HCF × LCM = product: 6 × 90 ÷ 18 = 30. M1 for 6 × 90 ÷ 18'}},
      '6': {'': {'a': '08:15', 'note': 'LCM of 15 and 25 = 75 minutes. M1 for 75'}},
      '7': {'a': {'a': '24', 'note': 'HCF of 48 and 72'}, 'b': {'a': '3', 'note': '72 ÷ 24'}},
      '8': {'a': {'a': '−63'}, 'b': {'a': '7'}, 'c': {'a': '−27'}, 'd': {'a': '18'}},
      '9': {'a': {'a': '−9'}, 'b': {'a': '−36'}},
      '10': {'': {'a': '5', 'note': '(−2)² = 4; 3 × 4 = 12; 18 ÷ (−6) = −3; 20 − 12 − 3 = 5. M1 for 12 or −3 seen'}},
      '11': {'a': {'a': '6 − 2 × (5 + 1) = −6'}, 'b': {'a': '24 ÷ (4 + 2) × −1 = −4'}},
      '12': {'a': {'a': '9 and −9', 'note': 'both needed'}, 'b': {'a': '−6'}, 'c': {'a': '16', 'note': '4 + 12'}},
      '13': {'': {'a': '8.4', 'note': '8.4² = 70.56, 8.3² = 68.89'}},
      '14': {'a': {'a': 'x = 14 or x = −14'}, 'b': {'a': 'x = −2'}, 'c': {'a': 'no solution', 'note': 'x² = −25: no number squared is negative'}},
      '15': {'a': {'a': '27', 'note': '3⁶ = (3³)²'}, 'b': {'a': '9', 'note': '3⁶ = (3²)³'}},
      '16': {'': {'a': '1'}},
      '17': {'a': {'a': '4⁸'}, 'b': {'a': '9⁶'}, 'c': {'a': '3⁸'}, 'd': {'a': '10⁻²'}},
      '18': {'': {'a': '10⁻³'}},
      '19': {'a': {'a': '8'}, 'b': {'a': '5'}},
      '20': {'': {'a': 'False, True, True, False', 'note': '2 marks for all four; 1 mark for three correct'}},
      '70': {'': {'a': 'k = 10', 'note': 'N = 360. A square number has every prime power even: take one 2 away (2³ → 2²) and take the 5 away, so k = 2 × 5 = 10 and N ÷ k = 36 = 6². M1 for an even-powers reason'}},
      '110': {'': {'a': '−5 × (−3 − 2) = 25', 'note': 'M1 for a correct calculation with a value of 21 or more, e.g. −3 × (−5 − 2) = 21'}},
      '150': {'': {'a': '∛30, √10, 3.2', 'note': '3.1³ ≈ 29.8 so ∛30 ≈ 3.1; 3.16² ≈ 10 so √10 ≈ 3.16; 3.2. M1 for a correct comparison shown'}},
      '200': {'': {'a': 'n = 12', 'note': '4³ = 2⁶ and 8² = 2⁶, so 2⁶ × 2⁶ = 2¹². M1 for 2⁶ seen'}}}

# ---------------- Unit 2 Expressions, formulae and equations ----------------
a, b = -2, 5
assert 5 * a + b == -5 and a**2 - 2 * b == -6 and b * (a - 2) == -20 and (-3) * 4 + 5 == -7 and 3 * 3 - 2 * 7 == -5
x = 8; assert 4 * x - 9 == 23
assert 3 * (7 + 2) == 27 and 7 * 5 + 4 == 2 * 5 + 29 and Fr(-12, 3) + 5 == 1
x = 35; assert x + (2 * x + 10) + (3 * x - 40) == 180 and max(x, 2 * x + 10, 3 * x - 40) == 80
assert 5 * 4 - 3 == 17
n = 5; assert sum(n + i for i in range(5)) == 5 * n + 10 == 5 * (n + 2)
x = 2; assert 2 * (2 * x - 1) + 2 * 5 == 4 * x + 8 and 5 * (x + 2) - 3 * (x - 4) == 2 * x + 22 and 4 * x * (x - 3) - x * (7 - x) == 5 * x**2 - 19 * x
assert 15 * 2**2 * 3 - 25 * 2 * 3**2 == 5 * 2 * 3 * (3 * 2 - 5 * 3)
s_ = 8; assert s_ + 28 + 6 == 3 * (s_ + 6) and s_ + 28 == 36
assert [v for v in range(-10, 20) if 3 * v + 5 > 11 and 2 * v - 1 <= 9] == [3, 4, 5]
u2 = {'unit': 'stage18-unit02', 'title': 'Expressions, Formulae and Equations', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Constructing expressions', 'code': '8Ae.01', 'qs': [
        Q(1, 'Write an expression for each of these.', P('a', '5 more than three times n', 'Answer:', 1),
          P('b', 'A pen costs p dollars. A ruler costs $2 less than a pen. The total cost, in dollars, of 4 pens and 1 ruler. Simplify your answer.', 'Answer:', 2, lines=1),
          P('c', 'Minh is m years old. His sister’s age is 3 less than twice Minh’s age. Write an expression for his sister’s age in 5 years’ time. Simplify your answer.', 'Answer:', 1)),
        Q(2, 'A rectangle is (2x − 1) cm long and 5 cm wide. Write an expression for its perimeter. Simplify your answer.', P(None, None, 'Perimeter =', 2, unit='cm', lines=2)),
        H(20, 'The smallest of five consecutive whole numbers is n.\nWrite an expression for the sum of the five numbers. Use it to show that the sum is always 5 times the middle number.', P(None, None, None, 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Using expressions and formulae', 'code': '8Ae.02', 'qs': [
        Q(3, 'a = −2 and b = 5. Work out the value of', P('a', '5a + b', '=', 1), P('b', 'a² − 2b', '=', 1), P('c', 'b(a − 2)', '=', 1)),
        Q(4, 'y = mx + c\nWork out y when m = −3, x = 4 and c = 5.', P(None, None, 'y =', 1, lines=1)),
        Q(5, 'Make x the subject of the formula y = 4x − 7.', P(None, None, 'x =', 2, lines=2)),
        H(50, 'Here is a formula: T = 3k − 2h', P('a', 'Make h the subject of the formula.', 'h =', 2, lines=2), P('b', 'Use your formula to find h when T = −5 and k = 3.', 'h =', 1, lines=1)),
    ]},
    {'k': 'C', 'title': 'Expanding brackets', 'code': '8Ae.03', 'qs': [
        Q(6, 'Expand.', P('a', '6(2x − 5)', '=', 1), P('b', '−3(4 − y)', '=', 1), P('c', 'x(x − 8)', '=', 1)),
        Q(7, 'Expand and simplify 5(a + 2) − 3(a − 4).', P(None, None, 'Answer:', 2, lines=2)),
        Q(8, 'Ravi writes 5(2n + 1) = 10n + 1. Explain the mistake he has made.', P(None, None, None, 1, lines=2)),
        H(80, 'Expand and simplify 4x(x − 3) − x(7 − x).', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'D', 'title': 'Factorising', 'code': '8Ae.04', 'qs': [
        Q(9, 'Factorise completely.', P('a', '8x + 20', '=', 1), P('b', '15y − 9', '=', 1), P('c', 'x² + 7x', '=', 1), P('d', '6ab − 9a', '=', 1)),
        Q(10, 'Which shows 12m + 18 factorised completely?', P(ring=['2(6m + 9)', '3(4m + 6)', '6(2m + 3)', '12(m + 18)'], m=1)),
        H(100, 'Factorise completely 15x²y − 25xy².', P(None, None, 'Answer:', 2, lines=2)),
    ]},
    {'k': 'E', 'title': 'Constructing and solving equations', 'code': '8Ae.05', 'qs': [
        Q(11, 'Solve these equations.', P('a', '4x − 9 = 23', 'x =', 1, lines=1), P('b', '3(y + 2) = 27', 'y =', 2, lines=2), P('c', '7p + 4 = 2p + 29', 'p =', 2, lines=2), P('d', 'x/3 + 5 = 1', 'x =', 2, lines=2)),
        Q(12, 'The angles of a triangle are x°, (2x + 10)° and (3x − 40)°.', P('a', 'Write an equation in x.', None, 1, lines=1), P('b', 'Solve your equation.', 'x =', 2, lines=2), P('c', 'Write down the size of the largest angle.', 'Answer:', 1, unit='°')),
        H(120, 'Mr Hai is 28 years older than his son. In 6 years’ time, Mr Hai will be three times as old as his son. Let the son’s age now be s. Form and solve an equation to find both ages now.', P(None, None, ['Son:', 'Mr Hai:'], 3, unit='years', lines=3)),
    ]},
    {'k': 'F', 'title': 'Inequalities', 'code': '8Ae.06', 'qs': [
        Q(13, 'Write down the inequality shown on the number line.', P(None, None, 'Answer:', 1), fig={'kind': 'ineq', 'min': -4, 'max': 4, 'a': -1, 'dir': 'right'}),
        Q(14, 'Solve 5x − 3 ≥ 17.', P(None, None, 'Answer:', 2, lines=2)),
        Q(15, 'n is an integer and −2 < n ≤ 3. List all the possible values of n.', P(None, None, 'Answer:', 1)),
        Q(16, 'Show −3 ≤ x < 2 on the number line.', P(None, None, None, 1, fig={'kind': 'numline', 'min': -5, 'max': 5, 'step': 1})),
        H(160, 'x is an integer. 3x + 5 > 11 and 2x − 1 ≤ 9.\nFind all the possible values of x.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
]}
k2 = {'1': {'a': {'a': '3n + 5'}, 'b': {'a': '5p − 2', 'note': '4p + (p − 2). M1 for p − 2 seen'}, 'c': {'a': '2m + 2', 'note': '(2m − 3) + 5'}},
      '2': {'': {'a': '4x + 8', 'note': '2(2x − 1) + 2 × 5. M1 for an unsimplified correct expression'}},
      '3': {'a': {'a': '−5'}, 'b': {'a': '−6', 'note': '4 − 10'}, 'c': {'a': '−20', 'note': '5 × (−4)'}},
      '4': {'': {'a': 'y = −7', 'note': '(−3) × 4 + 5'}},
      '5': {'': {'a': 'x = (y + 7)/4', 'note': 'M1 for y + 7 = 4x'}},
      '6': {'a': {'a': '12x − 30'}, 'b': {'a': '−12 + 3y (or 3y − 12)'}, 'c': {'a': 'x² − 8x'}},
      '7': {'': {'a': '2a + 22', 'note': '5a + 10 − 3a + 12. M1 for both brackets expanded correctly'}},
      '8': {'': {'a': 'He did not multiply the 1 by 5; it should be 10n + 5.'}},
      '9': {'a': {'a': '4(2x + 5)'}, 'b': {'a': '3(5y − 3)'}, 'c': {'a': 'x(x + 7)'}, 'd': {'a': '3a(2b − 3)'}},
      '10': {'': {'a': '6(2m + 3)'}},
      '11': {'a': {'a': 'x = 8'}, 'b': {'a': 'y = 7', 'note': 'M1 for y + 2 = 9 or 3y + 6 = 27'}, 'c': {'a': 'p = 5', 'note': 'M1 for 5p = 25'}, 'd': {'a': 'x = −12', 'note': 'M1 for x/3 = −4'}},
      '12': {'a': {'a': 'x + 2x + 10 + 3x − 40 = 180 (or 6x − 30 = 180)'}, 'b': {'a': 'x = 35', 'note': 'M1 for 6x = 210'}, 'c': {'a': '80', 'note': 'angles 35°, 80°, 65°'}},
      '13': {'': {'a': 'x > −1'}},
      '14': {'': {'a': 'x ≥ 4', 'note': 'M1 for 5x ≥ 20'}},
      '15': {'': {'a': '−1, 0, 1, 2, 3', 'note': 'all five and no others'}},
      '16': {'': {'a': 'Filled circle at −3, open circle at 2, line joining them'}},
      '20': {'': {'a': 'n + (n + 1) + (n + 2) + (n + 3) + (n + 4) = 5n + 10 = 5(n + 2), and n + 2 is the middle number', 'note': 'B1 for 5n + 10; B1 for 5(n + 2) with the reason'}},
      '50': {'a': {'a': 'h = (3k − T)/2', 'note': 'M1 for 2h = 3k − T'}, 'b': {'a': 'h = 7', 'note': '(3 × 3 − (−5)) ÷ 2 = 14 ÷ 2'}},
      '80': {'': {'a': '5x² − 19x', 'note': '4x² − 12x − 7x + x². M1 for both brackets expanded correctly'}},
      '100': {'': {'a': '5xy(3x − 5y)', 'note': '1 mark for a correct partial factorisation, e.g. 5x(3xy − 5y²)'}},
      '120': {'': {'a': 'Son 8 years, Mr Hai 36 years', 'note': 's + 28 + 6 = 3(s + 6) B1; s = 8 M1; both ages A1'}},
      '160': {'': {'a': '3, 4, 5', 'note': 'x > 2 and x ≤ 5. M1 for one inequality solved'}}}

# ---------------- Unit 3 Place value and rounding ----------------
from decimal import Decimal as D
assert D('73') * D('0.1') == D('7.3') and D('3.5') * D('0.01') == D('0.035') and D('7') / D('0.1') == 70 and D('0.26') / D('0.01') == 26 and D('450') * D('0.01') == D('4.5')
assert D(82) * D('0.1') == D('8.2') and D('5.3') / D('0.01') == 530 and D('0.7') / D('0.1') == 7 and D(19) * D('0.01') == D('0.19')
assert 42 / D('0.1') == 420 and 42 * 10 == 420 and D('4.2') * 100 == 420 and D('4200') * D('0.1') == 420 and 42 / 10 != 420 and 420 / D('0.1') != 420
assert D('0.01') * 350 == D('3.5') and D(6) / D('0.1') == 60 and D('4.5') / D('0.01') == 450
r = lambda v, n: float(f'{v:.{n - 1 - math.floor(math.log10(abs(v)))}f}') if n - 1 - math.floor(math.log10(abs(v))) >= 0 else round(v, n - 1 - math.floor(math.log10(abs(v))))
assert r(4729, 2) == 4700 and r(0.06381, 2) == 0.064 and r(18.452, 3) == 18.5 and r(951200, 1) == 1000000 and r(0.0007049, 3) == 0.000705
assert D('0.4') / D('0.01') == 40 == 400 * D('0.1')
assert D('0.465') <= D('0.468') < D('0.475') and D('0.468').quantize(D('0.1'), 'ROUND_HALF_UP') == D('0.5')
assert D(50) / D('0.2') < D('50.3') / D('0.198')
assert (40 * 5) / 0.5 == 400 and 0.3 * 60 + 8 == 26 and 0.02 * 5000 == 100
assert [v for v in (3.45, 3.549, 3.55, 3.44, 3.505) if D(str(v)).quantize(D('0.1'), 'ROUND_HALF_UP') == D('3.5')] == [3.45, 3.549, 3.505]
u3 = {'unit': 'stage18-unit03', 'title': 'Place Value and Rounding', 'minutes': 45, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Multiplying and dividing by 0.1 and 0.01', 'code': '8Np.01', 'qs': [
        Q(1, 'Work these out.', P('a', '73 × 0.1', '=', 1), P('b', '3.5 × 0.01', '=', 1), P('c', '7 ÷ 0.1', '=', 1), P('d', '0.26 ÷ 0.01', '=', 1), P('e', '450 × 0.01', '=', 1)),
        Q(2, 'Write 0.1 or 0.01 in each box to make the calculation correct.', P('a', '82 × ☐ = 8.2', '☐ =', 1), P('b', '5.3 ÷ ☐ = 530', '☐ =', 1), P('c', '0.7 ÷ ☐ = 7', '☐ =', 1), P('d', '19 × ☐ = 0.19', '☐ =', 1)),
        Q(3, 'Draw a ring around each calculation that has the same answer as 42 ÷ 0.1.', P(ring=['42 × 10', '42 ÷ 10', '4.2 × 100', '420 ÷ 0.1', '4200 × 0.1'], ringAll=True, m=2)),
        Q(4, 'Put a tick in the correct box for each statement.', P(tf=['Multiplying a positive number by 0.01 makes it 100 times smaller.', 'Dividing by 0.1 gives the same answer as multiplying by 10.', 'Dividing a positive number by 0.01 makes it smaller.', '8 × 0.1 = 0.08'], m=2)),
        Q(5, 'Solve these problems.', P('a', 'A recipe uses 0.01 kg of salt for each portion. How much salt is needed for 350 portions?', 'Answer:', 1, unit='kg'),
          P('b', 'A 6 m rope is cut into pieces that are each 0.1 m long. How many pieces are there?', 'Answer:', 1),
          P('c', 'A sheet of card is 0.01 cm thick. How many sheets are in a pile 4.5 cm high?', 'Answer:', 1)),
        Q(6, 'Ana says, “Multiplying a number by 0.1 always gives a smaller answer.” Give an example to show that Ana is wrong.', P(None, None, None, 1, lines=2)),
        H(60, 'Without working out either answer, explain why 0.4 ÷ 0.01 and 400 × 0.1 give the same answer.', P(None, None, None, 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Rounding to decimal places and significant figures', 'code': '8Np.02', 'qs': [
        Q(7, 'Round each number.', P('a', '7.46 to 1 decimal place', '=', 1), P('b', '12.951 to 1 decimal place', '=', 1), P('c', '0.3049 to 2 decimal places', '=', 1), P('d', '5.996 to 2 decimal places', '=', 1)),
        Q(8, 'Round each number to the number of significant figures (s.f.) given.', P('a', '4729 (2 s.f.)', '=', 1), P('b', '0.063 81 (2 s.f.)', '=', 1), P('c', '18.452 (3 s.f.)', '=', 1), P('d', '951 200 (1 s.f.)', '=', 1), P('e', '0.000 704 9 (3 s.f.)', '=', 1)),
        Q(9, 'How many significant figures does 0.0405 have?', P(None, None, 'Answer:', 1)),
        Q(10, 'Draw a ring around each number that rounds to 3.5, correct to 1 decimal place.', P(ring=['3.45', '3.549', '3.55', '3.44', '3.505'], ringAll=True, m=2)),
        Q(11, 'Tuan rounds 0.07 to 1 significant figure. He writes 0.1. Explain why Tuan is wrong.', P(None, None, None, 1, lines=2)),
        Q(12, 'A newspaper says that 23 000 people watched a football match. This number is correct to 2 significant figures. Write down the smallest and the largest possible number of people.', P(None, None, ['Smallest =', 'Largest ='], 2)),
        H(120, 'A number has 3 decimal places. Rounded to 2 significant figures it is 0.47. Rounded to 1 decimal place it is 0.5. Write down one possible value of the number and explain why it works.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'C', 'title': 'Estimating', 'code': '8Np.02', 'qs': [
        Q(13, 'Round each number to 1 significant figure to estimate the answer.', P('a', '(38.6 × 5.12) ÷ 0.48', 'Estimate =', 2, lines=2), P('b', '0.29 × 61 + 7.8', 'Estimate =', 1, lines=1)),
        Q(14, 'One grain of rice has a mass of 0.0213 g.', P('a', 'Write 0.0213 correct to 1 significant figure.', 'Answer:', 1, unit='g'),
          P('b', 'A bag has 4800 grains of rice. Round 4800 to 1 significant figure. Use your two rounded numbers to estimate the mass of the rice in the bag.', 'Answer:', 2, unit='g', lines=2)),
        H(140, 'Mai estimates 50.3 ÷ 0.198 by rounding each number to 1 significant figure. Will her estimate be bigger or smaller than the exact answer? Explain without working out the exact answer.', P(None, None, None, 2, lines=3)),
    ]},
]}
k3 = {'1': {'a': {'a': '7.3'}, 'b': {'a': '0.035'}, 'c': {'a': '70'}, 'd': {'a': '26'}, 'e': {'a': '4.5'}},
      '2': {'a': {'a': '0.1'}, 'b': {'a': '0.01'}, 'c': {'a': '0.1'}, 'd': {'a': '0.01'}},
      '3': {'': {'a': '42 × 10, 4.2 × 100, 4200 × 0.1', 'note': '42 ÷ 0.1 = 420. 2 marks for all three and no others; 1 mark for two correct and none wrong'}},
      '4': {'': {'a': 'True, True, False, False', 'note': '2 marks for all four; 1 mark for three correct'}},
      '5': {'a': {'a': '3.5'}, 'b': {'a': '60'}, 'c': {'a': '450'}},
      '6': {'': {'a': 'A negative number, e.g. −5 × 0.1 = −0.5, and −0.5 is bigger than −5 (or 0 × 0.1 = 0)'}},
      '7': {'a': {'a': '7.5'}, 'b': {'a': '13.0', 'note': 'the 0 must be shown'}, 'c': {'a': '0.30'}, 'd': {'a': '6.00'}},
      '8': {'a': {'a': '4700'}, 'b': {'a': '0.064'}, 'c': {'a': '18.5'}, 'd': {'a': '1 000 000'}, 'e': {'a': '0.000 705'}},
      '9': {'': {'a': '3', 'note': '4, 0, 5: zeros before the first 4 do not count'}},
      '10': {'': {'a': '3.45, 3.549, 3.505', 'note': '2 marks for all three and no others; 1 mark for two correct and none wrong'}},
      '11': {'': {'a': '0.07 already has 1 significant figure (the 7), so it stays 0.07.'}},
      '12': {'': {'a': 'Smallest = 22 500, Largest = 23 499', 'note': '1 mark each'}},
      '13': {'a': {'a': '400', 'note': '(40 × 5) ÷ 0.5. M1 for 40, 5 and 0.5 seen'}, 'b': {'a': '26', 'note': '0.3 × 60 + 8'}},
      '14': {'a': {'a': '0.02'}, 'b': {'a': '100', 'note': '0.02 × 5000. M1 for 5000 seen'}},
      '60': {'': {'a': 'Dividing by 0.01 is the same as multiplying by 100, so 0.4 ÷ 0.01 = 0.4 × 100; multiplying by 0.1 is dividing by 10, so 400 × 0.1 = 400 ÷ 10. Both are 40.', 'note': 'B1 for each correct rule used'}},
      '120': {'': {'a': 'Any of 0.465 to 0.474, e.g. 0.468', 'note': 'It must round to 0.47 (from 0.465 up to but not including 0.475) and to 0.5 (from 0.45 up to but not including 0.55). B1 value, B1 reason'}},
      '140': {'': {'a': 'Smaller: 50.3 is rounded down to 50 (less to divide), and 0.198 is rounded up to 0.2 (dividing by a bigger number gives a smaller answer). Both changes make the estimate smaller.', 'note': 'B1 smaller, B1 reason about both changes'}}}

os.makedirs(OUT, exist_ok=True)
for paper, key in ((u1, k1), (u2, k2), (u3, k3)):
    i = 0; nk = {}   # number the questions in order; the key follows its question
    for s in paper['sections']:
        for q in s['qs']: i += 1; nk[str(i)] = key[str(q['n'])]; q['n'] = i
    key = nk
    parts = {(str(q['n']), p.get('l', '')): p['m'] for s in paper['sections'] for q in s['qs'] for p in q['parts']}
    keyparts = {(n, l) for n, d in key.items() for l in d}
    assert set(parts) == keyparts, (paper['unit'], set(parts) ^ keyparts)
    ns = [q['n'] for s in paper['sections'] for q in s['qs']]; assert ns == list(range(1, len(ns) + 1)), ns
    total = sum(parts.values()); assert 38 <= total <= 56 and 16 <= len(ns) <= 24, (paper['unit'], total, len(ns))
    import re; assert not re.search(r'\bquestion \d', json.dumps(paper, ensure_ascii=False)), (paper['unit'], 'question numbers move when the paper is renumbered: say "above"')
    json.dump(paper, open(f"{OUT}/{paper['unit']}.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'unit': paper['unit'], 'answers': key}, open(f"{OUT}/{paper['unit']}.key.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    print(paper['unit'], len(ns), 'questions', total, 'marks')
