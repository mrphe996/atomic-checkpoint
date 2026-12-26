#!/usr/bin/env python3
"""End of Unit Test: Maths Stage 9 Units 1-8 (school EOS style, Camday originals; method copied from m8_pilot.py).
Writes web/content/eou/<unit>.json (paper) and <unit>.key.json (answer key). Arithmetic in the keys is asserted below."""
import json, math, os, itertools
from fractions import Fraction as Fr
from decimal import Decimal as D
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../web/content/eou')


def P(l=None, q=None, a=None, m=1, **k):   # one part
    d = {'l': l, 'q': q, 'a': a, 'm': m, **k}
    return {x: y for x, y in d.items() if y is not None}


def H(n, q, *parts, **k):   # the harder thinking question that ends each section (owner 22 Dec)
    return Q(n, q, *parts, hard=True, **k)


def Q(n, q, *parts, **k):
    return {'n': n, 'q': q, 'parts': list(parts), **k}


def same(f, g, xs=(-3, -1.5, 0.5, 2, 7)):   # two expressions agree at several values (algebra keys)
    return all(abs(f(x) - g(x)) < 1e-9 for x in xs)


def isq(n): return math.isqrt(n) ** 2 == n


def icb(n): return round(abs(n) ** (1 / 3)) ** 3 == abs(n)


# ---------------- Unit 1 Number and calculation ----------------
assert [isq(49), isq(50), icb(16), icb(27)] == [True, False, False, True]
assert 7**2 < 58 < 8**2 and 4**3 < 100 < 5**3 and 6.7**2 < 45 < 6.75**2 and 5**2 < 30 < 6**2 and not isq(30)
pq = max((math.isqrt(p * q), p, q) for p in range(1, 21) for q in range(1, 21) if p < q and not isq(p) and not isq(q) and isq(p * q))
assert pq == (12, 8, 18), pq
assert D('4.06e6') == 4060000 and D('7.2e-4') == D('0.00072') and D('3.08e5') == 308000 and D('6e-3') == D('0.006')
assert sorted([D('4.2e-3'), D('3.9e-2'), D('4.1e-3'), D('5e-4')]) == [D('5e-4'), D('4.1e-3'), D('4.2e-3'), D('3.9e-2')]
assert 3e4 * 2e5 == 6e9 and D(8e6) / D('4e-2') == D('2e8') and 6e3 * 5e4 == 3e8 and 5.2e4 + 3e3 == 5.5e4
assert D(2) / D('4e-6') == D('5e5')
assert D('1.5e8') / D('3e5') == 500 and divmod(500, 60) == (8, 20)
assert Fr(1, 4**2) == Fr(1, 16) and D(10) ** -3 == D('0.001')
assert (4 - 7, -2 + 6, 2 * -3, 5 - 5) == (-3, 4, -6, 0) and Fr(1, 2**5) == Fr(1, 32) and -6 + 4 == -2
assert -4 + 6 - 3 == -1 and Fr(1, 2) == 2**-1
n_ = -4; assert 2 * n_ + 3 == -5 and Fr(9)**n_ * 27 == Fr(3)**-5
u1 = {'unit': 'stage19-unit01', 'title': 'Number and Calculation', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Irrational numbers and estimating roots', 'code': '9Ni.01, 9Ni.04', 'qs': [
        Q(1, 'Draw a ring around each irrational number.', P(ring=['√49', '√50', '0.333…', '∛16', '7/9', 'π'], ringAll=True, m=2)),
        Q(2, 'Put a tick in the correct box for each statement.', P(tf=['Every recurring decimal is a rational number.', '√36 is irrational.',
          'The cube root of a whole number that is not a cube number is irrational.', '0.25 is irrational because it is a decimal.'], m=2)),
        Q(3, 'Write down the two consecutive whole numbers that each root lies between.', P('a', '√58', ['Between', 'and'], 1), P('b', '∛100', ['Between', 'and'], 1)),
        Q(4, 'Estimate √45 correct to 1 decimal place. Show your method.', P(None, None, '√45 ≈', 2, lines=3)),
        Q(5, 'A square floor tile has an area of 30 cm².', P('a', 'Between which two whole numbers of centimetres is the length of one side?', ['Between', 'and'], 1, unit='cm'),
          P('b', 'Is the side length rational or irrational? Give a reason.', None, 1, lines=2)),
        Q(6, 'Write down an irrational number that lies between 7 and 8.', P(None, None, 'Answer:', 1)),
        H(60, 'p and q are different whole numbers from 1 to 20.\n√p and √q are both irrational, but √p × √q is a whole number.\nFind the largest possible value of √p × √q. Write down your values of p and q.',
          P(None, None, ['p =', 'q =', '√p × √q ='], 3, lines=3)),
    ]},
    {'k': 'B', 'title': 'Standard form', 'code': '9Ni.03', 'qs': [
        Q(7, 'Write these numbers in standard form.', P('a', '4 060 000', '=', 1), P('b', '0.000 72', '=', 1)),
        Q(8, 'Write these as ordinary numbers.', P('a', '3.08 × 10⁵', '=', 1), P('b', '6 × 10⁻³', '=', 1)),
        Q(9, 'Draw a ring around each number that is NOT written in standard form.', P(ring=['0.7 × 10⁴', '7 × 10⁰', '12 × 10³', '9.9 × 10⁻²', '5.1 × 10¹'], ringAll=True, m=2)),
        Q(10, 'Write these numbers in order of size, smallest first.\n4.2 × 10⁻³    3.9 × 10⁻²    4.1 × 10⁻³    5 × 10⁻⁴', P(None, None, 'Answer:', 2, lines=1)),
        Q(11, 'Work these out. Give each answer in standard form.', P('a', '(3 × 10⁴) × (2 × 10⁵)', '=', 1), P('b', '(8 × 10⁶) ÷ (4 × 10⁻²)', '=', 1, lines=1),
          P('c', '(6 × 10³) × (5 × 10⁴)', '=', 2, lines=2), P('d', '5.2 × 10⁴ + 3 × 10³', '=', 2, lines=2)),
        Q(12, 'One grain of sand has a mass of about 4 × 10⁻⁶ kg. About how many grains of sand are in a 2 kg bag? Give your answer in standard form.', P(None, None, 'Answer:', 2, lines=2)),
        H(120, 'The Sun is about 1.5 × 10⁸ km from the Earth. Light travels about 3 × 10⁵ km every second.\nHow long does light from the Sun take to reach the Earth? Give your answer in minutes and seconds.',
          P(None, None, ['Minutes:', 'Seconds:'], 3, lines=3)),
    ]},
    {'k': 'C', 'title': 'Indices', 'code': '9Ni.02', 'qs': [
        Q(13, 'Write down the value of', P('a', '9⁰', '=', 1), P('b', '4⁻² (as a fraction)', '=', 1), P('c', '10⁻³ (as a decimal)', '=', 1)),
        Q(14, 'Write each as a single power.', P('a', '6⁴ × 6⁻⁷', '=', 1), P('b', '5⁻² ÷ 5⁻⁶', '=', 1), P('c', '(7²)⁻³', '=', 1), P('d', '3⁵ × 3⁻⁵', '=', 1)),
        Q(15, 'Find the value of n.', P('a', '2ⁿ = 1/32', 'n =', 1), P('b', '10ⁿ × 10⁴ = 10⁻²', 'n =', 1)),
        Q(16, 'Put a tick in the correct box for each statement.', P(tf=['2⁻³ is a negative number.', '5⁻¹ = 0.2', '4³ × 4⁻³ = 1', '3⁴ ÷ 3⁻² = 3²'], m=2)),
        Q(17, 'Thu writes:\n2⁻⁴ × 2⁶ ÷ 2³ = 2⁻¹ = −2\nExplain her mistake and write the correct value.', P(None, None, 'Correct value:', 2, lines=2)),
        H(170, '9ⁿ × 27 = 3⁻⁵\nFind the value of n. Show your working.', P(None, None, 'n =', 3, lines=3)),
    ]},
]}
k1 = {'1': {'': {'a': '√50, ∛16, π', 'note': '50 is not square, 16 is not a cube; 0.333… = 1/3, √49 = 7. 2 marks for all three and no others; 1 mark for two correct and none wrong'}},
      '2': {'': {'a': 'True, False, True, False', 'note': '√36 = 6; 0.25 = 1/4. 2 marks for all four; 1 mark for three correct'}},
      '3': {'a': {'a': '7 < √58 < 8', 'note': '49 < 58 < 64'}, 'b': {'a': '4 < ∛100 < 5', 'note': '64 < 100 < 125'}},
      '4': {'': {'a': '6.7', 'note': '36 < 45 < 49, so between 6 and 7 and nearer 7; 6.7² = 44.89, 6.8² = 46.24. M1 for 36 and 49 (or 6 and 7) seen'}},
      '5': {'a': {'a': '5 < √30 < 6', 'note': '25 < 30 < 36'}, 'b': {'a': 'Irrational: 30 is not a square number, so √30 cannot be written as a fraction.'}},
      '6': {'': {'a': 'Any √n with n from 50 to 63, e.g. √50', 'note': 'or another correct irrational number such as π + 4'}},
      '60': {'': {'a': 'p = 8, q = 18 (either order), √p × √q = 12', 'note': '√8 × √18 = √144 = 12. A product must be a square: 2 × 18 = 36, 3 × 12 = 36, 5 × 20 = 100, 8 × 18 = 144; 144 is the largest. B1 for one correct pair; M1 for a reason pq is square; A1 for 12 with 8 and 18'}},
      '7': {'a': {'a': '4.06 × 10⁶'}, 'b': {'a': '7.2 × 10⁻⁴'}},
      '8': {'a': {'a': '308 000'}, 'b': {'a': '0.006'}},
      '9': {'': {'a': 'Ring 0.7 × 10⁴ and 12 × 10³', 'note': 'the first number must be at least 1 and less than 10. 2 marks for both and no others; 1 mark for one correct and none wrong'}},
      '10': {'': {'a': '5 × 10⁻⁴, 4.1 × 10⁻³, 4.2 × 10⁻³, 3.9 × 10⁻²', 'note': '1 mark for three in the correct order'}},
      '11': {'a': {'a': '6 × 10⁹'}, 'b': {'a': '2 × 10⁸', 'note': '8 ÷ 4 = 2; 10⁶ ÷ 10⁻² = 10⁸'}, 'c': {'a': '3 × 10⁸', 'note': '30 × 10⁷. M1 for 30 × 10⁷'},
             'd': {'a': '5.5 × 10⁴', 'note': '52 000 + 3000 = 55 000. M1 for 55 000 or 5.2 × 10⁴ + 0.3 × 10⁴'}},
      '12': {'': {'a': '5 × 10⁵', 'note': '2 ÷ (4 × 10⁻⁶) = 0.5 × 10⁶. M1 for 2 ÷ (4 × 10⁻⁶) or 0.5 × 10⁶'}},
      '120': {'': {'a': '8 minutes 20 seconds', 'note': '(1.5 × 10⁸) ÷ (3 × 10⁵) = 0.5 × 10³ = 500 s; 500 = 8 × 60 + 20. M1 division, A1 500 s, A1 8 min 20 s'}},
      '13': {'a': {'a': '1'}, 'b': {'a': '1/16'}, 'c': {'a': '0.001'}},
      '14': {'a': {'a': '6⁻³'}, 'b': {'a': '5⁴'}, 'c': {'a': '7⁻⁶'}, 'd': {'a': '3⁰ (= 1)'}},
      '15': {'a': {'a': '−5', 'note': '1/32 = 1/2⁵ = 2⁻⁵'}, 'b': {'a': '−6'}},
      '16': {'': {'a': 'False, True, True, False', 'note': '2⁻³ = 1/8; 3⁴ ÷ 3⁻² = 3⁶. 2 marks for all four; 1 mark for three correct'}},
      '17': {'': {'a': '1/2 (or 0.5)', 'note': 'The index −1 is right, but 2⁻¹ means 1/2, not −2: a negative index does not make the number negative. B1 explanation, B1 1/2'}},
      '170': {'': {'a': 'n = −4', 'note': '9ⁿ = 3²ⁿ and 27 = 3³, so 3²ⁿ⁺³ = 3⁻⁵, 2n + 3 = −5, 2n = −8. M1 for writing 9 and 27 as powers of 3; M1 for 2n + 3 = −5'}}}

# ---------------- Unit 2 Expressions and formulae ----------------
a, b, c = -2, 3, Fr(1, 2)
assert a**3 + b == -5 and 3 * a**2 - b == 9 and 4 * c**2 - a == 3 and Fr((a - b)**2, 5) == 5
assert 0.5**3 < 0.5**2 and (-1)**3 < (-1)**2
x = -3; assert x**2 - x == 12
assert all(v * v - v > 0 for v in (-0.1, -1, -2.5, -100))
assert same(lambda h: (h + 5) + (h - 4 + 5) + (3 * (h - 4) + 5), lambda h: 5 * h - 1)
assert same(lambda w: 2 * w + 2 * (2 * w + 5), lambda w: 6 * w + 10) and same(lambda k: (2 * k + k + 7 + 3 * k - 1) / 3, lambda k: 2 * k + 2)
assert same(lambda v: (3 * v**5 * 6 * v**2), lambda v: 18 * v**7) and same(lambda v: 18 * v**9 / (6 * v**3), lambda v: 3 * v**6, (1, 2, -1.5)) and same(lambda v: (3 * v**2)**3, lambda v: 27 * v**6)
assert same(lambda v: v**-2 * v**5, lambda v: v**3, (1, 2, -1.5, 3)) and (2 * 2)**3 != 2 * 2**3 and 3 * 2**2 + 2 * 2**2 != 5 * 2**4
aa, bb = 2, 2; assert (6 * aa**3 * bb**2)**2 / (9 * aa**4 * bb) == 4 * aa**2 * bb**3 == 128
assert same(lambda v: (v + 5) * (v + 3), lambda v: v * v + 8 * v + 15) and same(lambda v: (v - 6) * (v + 2), lambda v: v * v - 4 * v - 12)
assert same(lambda v: (2 * v - 3) * (v + 4), lambda v: 2 * v * v + 5 * v - 12) and same(lambda v: (v - 7)**2, lambda v: v * v - 14 * v + 49)
assert 104 * 96 == 100**2 - 4**2 == 9984
assert same(lambda v: (v + 3)**2 - (v - 1)**2, lambda v: 8 * (v + 1))
assert same(lambda v: v / 5 + v / 3, lambda v: 8 * v / 15) and same(lambda v: 5 * v / 6 - v / 4, lambda v: 7 * v / 12) and same(lambda v: (3 * v / 4) * (2 / v), lambda v: 1.5, (1, 2, -3))
assert same(lambda v: (2 * v / 3) / (v / 6), lambda v: 4, (1, 2, -3)) and same(lambda v: v / 2 + v / 3, lambda v: 5 * v / 6)
assert same(lambda v: (2 * v + 3) / 4 - (v - 1) / 6, lambda v: (4 * v + 11) / 12)
assert 150 + 80 * 3 == 390 and same(lambda y: (y - 7) / 3 * 3 + 7, lambda y: y) and same(lambda q: q - 2 * ((q - 7) / 2), lambda q: 7)
assert math.isqrt(2 * 72 // 4) == 6 and 0.5 * 4 * 6**2 == 72
u2 = {'unit': 'stage19-unit02', 'title': 'Expressions and Formulae', 'minutes': 55, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Substituting into expressions', 'code': '9Ae.03', 'qs': [
        Q(1, 'a = −2, b = 3 and c = 1/2. Work out the value of', P('a', 'a³ + b', '=', 1), P('b', '3a² − b', '=', 1), P('c', '4c² − a', '=', 1), P('d', '(a − b)² ÷ 5', '=', 1)),
        Q(2, 'Kiet says, “n³ is always bigger than n².”\nGive a value of n to show that Kiet is wrong. Show why it works.', P(None, None, 'n =', 1, lines=2)),
        H(20, 'Consider the expression x² − x.', P('a', 'Work out its value when x = −3.', '=', 1), P('b', 'Explain why x² − x is positive for every negative value of x.', None, 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Constructing expressions', 'code': '9Ae.02', 'qs': [
        Q(3, 'Ms Lan buys 3 notebooks at n dong each and 2 pens at p dong each.', P('a', 'Write an expression for the total cost, in dong.', 'Answer:', 1),
          P('b', 'She pays with a 100 000 dong note. Write an expression for her change, in dong.', 'Answer:', 1)),
        Q(4, 'A rectangle is x cm wide. Its length is 5 cm more than twice its width.', P('a', 'Write an expression for its perimeter. Simplify your answer.', 'Perimeter =', 2, unit='cm', lines=2),
          P('b', 'Write an expression for its area.', 'Area =', 1, unit='cm²')),
        Q(5, 'Write an expression for the mean of 2k, k + 7 and 3k − 1. Simplify your answer.', P(None, None, 'Mean =', 2, lines=2)),
        H(50, 'Hoa is h years old. Her brother is 4 years younger than Hoa. Their father is three times as old as her brother.\nWrite an expression for the total of their three ages in 5 years’ time. Simplify your answer.', P(None, None, 'Answer:', 3, unit='years', lines=3)),
    ]},
    {'k': 'C', 'title': 'Expressions and indices', 'code': '9Ae.01', 'qs': [
        Q(6, 'Simplify.', P('a', '3x⁵ × 6x²', '=', 1), P('b', '18y⁹ ÷ 6y³', '=', 1), P('c', '(3a²)³', '=', 1), P('d', 'm⁻² × m⁵', '=', 1)),
        Q(7, 'Put a tick in the correct box for each statement.', P(tf=['(2x)³ = 2x³', 'x⁵ ÷ x⁵ = 1 (x ≠ 0)', '3x² + 2x² = 5x⁴', 'x⁻³ = 1/x³'], m=2)),
        H(70, 'a and b are positive numbers.', P('a', 'Simplify (6a³b²)² ÷ 9a⁴b.', 'Answer:', 2, lines=2), P('b', 'When a = 2 the expression in part (a) has the value 128. Find the value of b.', 'b =', 1, lines=2)),
    ]},
    {'k': 'D', 'title': 'Expanding the product of two expressions', 'code': '9Ae.04', 'qs': [
        Q(8, 'Expand and simplify.', P('a', '(x + 5)(x + 3)', '=', 1), P('b', '(y − 6)(y + 2)', '=', 1), P('c', '(2x − 3)(x + 4)', '=', 2, lines=2), P('d', '(x − 7)²', '=', 1, lines=1)),
        Q(9, 'Use algebra to work out a product.', P('a', 'Expand (n + 4)(n − 4).', '=', 1), P('b', 'Use your answer to part (a) to work out 104 × 96 without a calculator. Show your method.', '=', 2, lines=2)),
        H(90, 'n is a whole number. Show that (n + 3)² − (n − 1)² is always a multiple of 8.', P(None, None, None, 3, lines=4)),
    ]},
    {'k': 'E', 'title': 'Simplifying algebraic fractions', 'code': '9Ae.05', 'qs': [
        Q(10, 'Simplify.', P('a', 'x/5 + x/3', '=', 1), P('b', '5y/6 − y/4', '=', 1), P('c', '(3a/4) × (2/a)', '=', 1), P('d', '(2b/3) ÷ (b/6)', '=', 1)),
        Q(11, 'Linh writes x/2 + x/3 = 2x/5.\nExplain her mistake and write the correct answer.', P(None, None, 'Correct answer:', 2, lines=2)),
        H(110, 'Write (2x + 3)/4 − (x − 1)/6 as a single fraction in its simplest form.', P(None, None, 'Answer:', 3, lines=3)),
    ]},
    {'k': 'F', 'title': 'Deriving and using formulae', 'code': '9Ae.06', 'qs': [
        Q(12, 'A phone repair shop charges 150 thousand dong to check a phone, plus 80 thousand dong for each hour of work.',
          P('a', 'Write a formula for the cost C, in thousands of dong, for h hours of work.', 'C =', 1),
          P('b', 'Make h the subject of your formula.', 'h =', 1, lines=1),
          P('c', 'One repair cost 390 thousand dong. How many hours of work was it?', 'Answer:', 1, unit='hours')),
        Q(13, 'Make x the subject of each formula.', P('a', 'y = 3x + 7', 'x =', 1, lines=1), P('b', 'p = q − 2x', 'x =', 2, lines=2)),
        H(130, 'E = ½mv²', P('a', 'Make v the subject of the formula (v > 0).', 'v =', 2, lines=2), P('b', 'Find v when E = 72 and m = 4.', 'v =', 1, lines=1)),
    ]},
]}
k2 = {'1': {'a': {'a': '−5', 'note': '−8 + 3'}, 'b': {'a': '9', 'note': '3 × 4 − 3'}, 'c': {'a': '3', 'note': '4 × 1/4 + 2'}, 'd': {'a': '5', 'note': '(−5)² ÷ 5'}},
      '2': {'': {'a': 'e.g. n = 1/2: (1/2)³ = 1/8 < 1/4 = (1/2)²', 'note': 'any n < 1 with the values shown, e.g. n = −1 gives −1 < 1; n = 0 or 1 (equal) also accepted'}},
      '20': {'a': {'a': '12', 'note': '9 + 3'}, 'b': {'a': 'x² is positive (a negative squared), and −x is positive when x is negative, so x² − x is positive + positive.', 'note': 'B1 x² > 0, B1 subtracting a negative number adds a positive number'}},
      '3': {'a': {'a': '3n + 2p'}, 'b': {'a': '100 000 − (3n + 2p)', 'note': 'or 100 000 − 3n − 2p'}},
      '4': {'a': {'a': '6x + 10', 'note': '2x + 2(2x + 5). M1 for length 2x + 5'}, 'b': {'a': 'x(2x + 5)', 'note': 'or 2x² + 5x'}},
      '5': {'': {'a': '2k + 2', 'note': '(6k + 6) ÷ 3. M1 for 6k + 6'}},
      '50': {'': {'a': '5h − 1', 'note': 'In 5 years: Hoa h + 5, brother h + 1, father 3(h − 4) + 5 = 3h − 7. B1 brother, B1 father, A1 total'}},
      '6': {'a': {'a': '18x⁷'}, 'b': {'a': '3y⁶'}, 'c': {'a': '27a⁶'}, 'd': {'a': 'm³'}},
      '7': {'': {'a': 'False, True, False, True', 'note': '(2x)³ = 8x³; 3x² + 2x² = 5x². 2 marks for all four; 1 mark for three correct'}},
      '70': {'a': {'a': '4a²b³', 'note': '36a⁶b⁴ ÷ 9a⁴b. M1 for 36a⁶b⁴'}, 'b': {'a': 'b = 2', 'note': '4 × 4 × b³ = 128, b³ = 8'}},
      '8': {'a': {'a': 'x² + 8x + 15'}, 'b': {'a': 'y² − 4y − 12'}, 'c': {'a': '2x² + 5x − 12', 'note': 'M1 for 2x² + 8x − 3x − 12'}, 'd': {'a': 'x² − 14x + 49'}},
      '9': {'a': {'a': 'n² − 16'}, 'b': {'a': '9984', 'note': 'n = 100: 100² − 16 = 10 000 − 16. M1 for n = 100 used'}},
      '90': {'': {'a': '(n² + 6n + 9) − (n² − 2n + 1) = 8n + 8 = 8(n + 1), a multiple of 8', 'note': 'B1 each expansion, B1 8(n + 1) with conclusion'}},
      '10': {'a': {'a': '8x/15'}, 'b': {'a': '7y/12'}, 'c': {'a': '3/2'}, 'd': {'a': '4'}},
      '11': {'': {'a': '5x/6', 'note': 'She added the denominators; use a common denominator: 3x/6 + 2x/6. B1 reason, B1 5x/6'}},
      '110': {'': {'a': '(4x + 11)/12', 'note': '(3(2x + 3) − 2(x − 1))/12 = (6x + 9 − 2x + 2)/12. M1 denominator 12, M1 numerator expanded with +2'}},
      '12': {'a': {'a': 'C = 150 + 80h'}, 'b': {'a': 'h = (C − 150)/80'}, 'c': {'a': '3', 'note': '(390 − 150) ÷ 80'}},
      '13': {'a': {'a': 'x = (y − 7)/3'}, 'b': {'a': 'x = (q − p)/2', 'note': 'M1 for 2x = q − p'}},
      '130': {'a': {'a': 'v = √(2E/m)', 'note': 'M1 for v² = 2E/m'}, 'b': {'a': 'v = 6', 'note': '√(144/4) = √36'}}}

# ---------------- Unit 3 Decimals, percentages and rounding ----------------
assert D('2.6') * 10**3 == 2600 and D('2.6') * D('1e-3') == D('0.0026') and D('0.45') / D('1e-2') == 45 and D(730) / 10**4 == D('0.073')
assert D('5.8') * D('1e-2') == D('0.058') and D('0.09') / D('1e-4') == 900
eq = {'60 × 10⁻²': D(60) * D('1e-2'), '6 ÷ 10⁻¹': D(6) / D('1e-1'), '0.006 × 10²': D('0.006') * 100, '600 × 10⁻²': D(600) * D('1e-2'), '0.06 ÷ 10⁻¹': D('0.06') / D('1e-1')}
assert [k for k, v in eq.items() if v == D('0.6')] == ['60 × 10⁻²', '0.006 × 10²', '0.06 ÷ 10⁻¹']
assert D('4e-2') * 10**5 == 4000
ords = {'0.47 ÷ 10⁻²': D('0.47') / D('1e-2'), '4700 × 10⁻⁴': D(4700) * D('1e-4'), '0.0047 × 10³': D('0.0047') * 1000, '47 ÷ 10³': D(47) / 1000}
assert sorted(ords, key=ords.get) == ['47 ÷ 10³', '4700 × 10⁻⁴', '0.0047 × 10³', '0.47 ÷ 10⁻²']
assert D('0.7') * D('0.08') == D('0.056') and D('2.4') * D('0.3') == D('0.72') and D('0.63') / D('0.09') == 7 and D('4.8') / D('0.06') == 80 and D('-1.2') * D('0.5') == D('-0.6')
assert 23 * 17 == 391 and D('2.3') * D('1.7') == D('3.91') and D('0.23') * 170 == D('39.1') and D('39.1') / D('0.17') == 230
assert D('3.6') / D('0.15') == 24 and 6 * D('0.4') == D('2.4')
assert D(7500) / D('0.25') == 30000 and D(42000) / D('1.5') == 28000
assert D('1.1') ** 2 == D('1.21') and D(5000) * D('1.02') ** 2 == 5202 and D(40) * D('0.9') ** 2 == D('32.4')
assert D('1.2') * D('0.8') != 1 and D('1.05') ** 3 != D('1.15') and D('0.9') ** 2 == D('0.81')
assert D('1.25') * (1 - D('0.2')) == 1
assert 2 * (D('9.5') + D('6.5')) == 32 and D('8.5') * D('5.5') == D('46.75')
cand = [D('444'), D('445'), D('449.9'), D('455'), D('454.9')]
assert [v for v in cand if D(445) <= v < D(455)] == [D(445), D('449.9'), D('454.9')]
u3 = {'unit': 'stage19-unit03', 'title': 'Decimals, Percentages and Rounding', 'minutes': 55, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Multiplying and dividing by powers of 10', 'code': '9Np.01', 'qs': [
        Q(1, 'Work these out.', P('a', '2.6 × 10³', '=', 1), P('b', '2.6 × 10⁻³', '=', 1), P('c', '0.45 ÷ 10⁻²', '=', 1), P('d', '730 ÷ 10⁴', '=', 1)),
        Q(2, 'Find the value of n in each of these.', P('a', '5.8 × 10ⁿ = 0.058', 'n =', 1), P('b', '0.09 ÷ 10ⁿ = 900', 'n =', 1)),
        Q(3, 'Draw a ring around each calculation that has the answer 0.6.', P(ring=['60 × 10⁻²', '6 ÷ 10⁻¹', '0.006 × 10²', '600 × 10⁻²', '0.06 ÷ 10⁻¹'], ringAll=True, m=2)),
        Q(4, 'A tiny screw has a mass of 4 × 10⁻² g. A factory packs 10⁵ screws in a box.', P('a', 'Work out the mass of the screws in the box in grams.', 'Answer:', 1, unit='g'),
          P('b', 'Write this mass in kilograms.', 'Answer:', 1, unit='kg')),
        H(40, 'Without a calculator, write these in order of size, smallest first. Show how you decided.\n0.47 ÷ 10⁻²    4700 × 10⁻⁴    0.0047 × 10³    47 ÷ 10³', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Multiplying and dividing decimals', 'code': '9Nf.07', 'qs': [
        Q(5, 'Work these out.', P('a', '0.7 × 0.08', '=', 1), P('b', '2.4 × 0.3', '=', 1), P('c', '0.63 ÷ 0.09', '=', 1), P('d', '4.8 ÷ 0.06', '=', 1), P('e', '−1.2 × 0.5', '=', 1)),
        Q(6, '23 × 17 = 391\nUse this fact to write down the value of', P('a', '2.3 × 1.7', '=', 1), P('b', '0.23 × 170', '=', 1), P('c', '39.1 ÷ 0.17', '=', 1)),
        Q(7, 'A ribbon is 3.6 m long. It is cut into pieces that are each 0.15 m long. How many pieces are there?', P(None, None, 'Answer:', 2, lines=2)),
        Q(8, 'Minh works out 5.9 × 0.42 and gets 24.78. Use an estimate to show that his answer is wrong.', P(None, None, None, 1, lines=2)),
        H(80, 'Mango juice is sold in two sizes.\nCarton: 0.25 litres for 7 500 dong        Bottle: 1.5 litres for 42 000 dong\nWhich size is better value for money? Show your working.', P(None, None, 'Answer:', 3, lines=3)),
    ]},
    {'k': 'C', 'title': 'Understanding compound percentages', 'code': '9Nf.05', 'qs': [
        Q(9, 'Write down the multiplier for', P('a', 'an increase of 6%', 'Answer:', 1), P('b', 'a decrease of 15%', 'Answer:', 1), P('c', 'an increase of 10% followed by another increase of 10% (one single multiplier)', 'Answer:', 1)),
        Q(10, 'Mr Nam invests $5000 at 2% compound interest per year. Work out the amount in his account after 2 years.', P(None, None, 'Answer: $', 2, lines=2)),
        Q(11, 'A motorbike costs 40 million dong. Its value falls by 10% each year. Work out its value after 2 years.', P(None, None, 'Answer:', 2, unit='million dong', lines=2)),
        Q(12, 'Put a tick in the correct box for each statement.', P(tf=['A 20% increase followed by a 20% decrease leaves a price the same.', 'Multiplying by 1.05 three times is the same as a 15% increase.',
          'The multiplier for a 25% decrease is 0.75.', 'Multiplying by 0.9 and then by 0.9 again is a 19% decrease.'], m=2)),
        H(120, 'A shop increases the price of a fan by 25%. Later, it reduces the new price by x% so that the fan is back to its original price.\nFind the value of x. Show your working.', P(None, None, 'x =', 3, lines=3)),
    ]},
    {'k': 'D', 'title': 'Understanding upper and lower bounds', 'code': '9Np.02', 'qs': [
        Q(13, 'Write down the lower bound and the upper bound of each value.', P('a', '8.4 m, correct to 1 decimal place', ['Lower bound =', 'Upper bound ='], 1, unit='m'),
          P('b', '3700 people, correct to the nearest 100', ['Lower bound =', 'Upper bound ='], 1), P('c', '60 g, correct to the nearest 5 g', ['Lower bound =', 'Upper bound ='], 1, unit='g')),
        Q(14, 'The length L of a desk is 120 cm, correct to the nearest centimetre. Write the error interval for L.', P(None, None, 'Answer:', 2, lines=1)),
        Q(15, 'A tin of beans has a mass of 450 g, correct to the nearest 10 g. Draw a ring around each mass that the tin could have.', P(ring=['444 g', '445 g', '449.9 g', '455 g', '454.9 g'], ringAll=True, m=2)),
        Q(16, 'A length is 6.3 cm, correct to 1 decimal place. Bao says the upper bound is 6.34 cm. Explain why Bao is wrong.', P(None, None, None, 1, lines=2)),
        H(160, 'A rectangle is 9 cm long and 6 cm wide. Both lengths are correct to the nearest centimetre.', P('a', 'Work out the largest possible perimeter.', 'Answer:', 1, unit='cm', lines=1),
          P('b', 'Work out the smallest possible area.', 'Answer:', 2, unit='cm²', lines=2)),
    ]},
]}
k3 = {'1': {'a': {'a': '2600'}, 'b': {'a': '0.0026'}, 'c': {'a': '45'}, 'd': {'a': '0.073'}},
      '2': {'a': {'a': '−2'}, 'b': {'a': '−4'}},
      '3': {'': {'a': 'Ring 60 × 10⁻², 0.006 × 10² and 0.06 ÷ 10⁻¹', 'note': '6 ÷ 10⁻¹ = 60 and 600 × 10⁻² = 6. 2 marks for all three and no others; 1 mark for two correct and none wrong'}},
      '4': {'a': {'a': '4000', 'note': '4 × 10³ g'}, 'b': {'a': '4'}},
      '40': {'': {'a': '47 ÷ 10³, 4700 × 10⁻⁴, 0.0047 × 10³, 0.47 ÷ 10⁻²', 'note': 'values 0.047, 0.47, 4.7, 47. M1 for at least three values correct'}},
      '5': {'a': {'a': '0.056'}, 'b': {'a': '0.72'}, 'c': {'a': '7'}, 'd': {'a': '80'}, 'e': {'a': '−0.6'}},
      '6': {'a': {'a': '3.91'}, 'b': {'a': '39.1'}, 'c': {'a': '230'}},
      '7': {'': {'a': '24', 'note': '3.6 ÷ 0.15 = 360 ÷ 15. M1 for 360 ÷ 15'}},
      '8': {'': {'a': '6 × 0.4 = 2.4, so the answer should be about 2.4, not about 24.'}},
      '80': {'': {'a': 'The bottle', 'note': 'carton: 7500 ÷ 0.25 = 30 000 dong per litre (or 6 cartons = 1.5 litres for 45 000 dong); bottle: 42 000 ÷ 1.5 = 28 000 dong per litre. M1 one correct comparable value, M1 both, A1 bottle'}},
      '9': {'a': {'a': '1.06'}, 'b': {'a': '0.85'}, 'c': {'a': '1.21', 'note': '1.1 × 1.1'}},
      '10': {'': {'a': '5202', 'note': '5000 × 1.02² = 5000 × 1.0404 (or 5100 then 5202). M1 for 5000 × 1.02²'}},
      '11': {'': {'a': '32.4', 'note': '40 × 0.9² = 40 × 0.81. M1 for 36 seen'}},
      '12': {'': {'a': 'False, False, True, True', 'note': '1.2 × 0.8 = 0.96; 1.05³ ≈ 1.158; 0.9² = 0.81. 2 marks for all four; 1 mark for three correct'}},
      '120': {'': {'a': 'x = 20', 'note': 'An item costs 100, then 125; reducing 125 by 25 is 25/125 = 20% (or 1.25 × 0.8 = 1). M1 for 125 (or 1.25), M1 for 25 ÷ 125 or 1 ÷ 1.25 = 0.8'}},
      '13': {'a': {'a': '8.35 and 8.45'}, 'b': {'a': '3650 and 3750'}, 'c': {'a': '57.5 and 62.5'}},
      '14': {'': {'a': '119.5 ≤ L < 120.5', 'note': '1 mark for both bounds correct with wrong signs'}},
      '15': {'': {'a': 'Ring 445 g, 449.9 g and 454.9 g', 'note': '445 ≤ m < 455. 2 marks for all three and no others; 1 mark for two correct and none wrong'}},
      '16': {'': {'a': 'The upper bound is 6.35 cm: half of 0.1 cm above 6.3. Lengths such as 6.345 cm also round to 6.3 cm, so 6.34 is not the boundary.'}},
      '160': {'a': {'a': '32', 'note': '2 × (9.5 + 6.5)'}, 'b': {'a': '46.75', 'note': '8.5 × 5.5. M1 for using both lower bounds 8.5 and 5.5'}}}

# ---------------- Unit 4 Equations and inequalities ----------------
x = 6; assert 7 * x - 4 == 3 * x + 20
x = 14; assert 4 * (2 * x - 3) == 5 * (x + 6)
x = 5; assert Fr(x + 7, 4) == x - 2
x = 10; assert Fr(x, 3) + Fr(x, 6) == 5
x = 3; assert 5 - 3 * x == 2 * x - 10
d = 4; assert 12 + 15 * d == 20 + 13 * d == 72
x = 7; assert 2 * (2 * x + 1) + (x + 7) == 44 and max(2 * x + 1, x + 7) == 15 and x + 7 < 2 * (2 * x + 1)
nn = 4; assert 3 * nn - 4 == Fr(nn + 12, 2) == 8
assert (7 + 4, 7 - 4) == (11, 3) and 3 * 5 + 2 * 2 == 19 and 5 + 2 * 2 == 9 and (lambda x: (2 * x + 1, 3 * x + 2 * x + 1))(4) == (9, 21)
assert 3 * 15 + 2 * 20 == 85 and 15 + 2 * 20 == 55
assert 2 + 1 == 3 == 7 - 2 * 2
assert 9 + 14 == 23 and 3 * 9 - 14 == 13
assert 2 * 3 + 3 * 2 == 12 and 5 * 3 - 2 * 2 == 11
assert [v for v in range(-10, 10) if 4 * v + 3 > 19] == list(range(5, 10)) and [v for v in range(-10, 10) if 5 - 2 * v <= 11] == list(range(-3, 10))
assert [v for v in range(-10, 20) if 3 * (v - 2) < v + 8] == list(range(-10, 7))
assert [v for v in range(-10, 10) if -7 < 2 * v - 1 <= 5] == [-2, -1, 0, 1, 2, 3]
assert [v for v in (-5, -2, 0, 2) if -3 * v > 6] == [-5]
assert max(v for v in range(0, 100) if 2000 + 150 * v <= 6500) == 30
u4 = {'unit': 'stage19-unit04', 'title': 'Equations and Inequalities', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Constructing and solving equations', 'code': '9Ae.07', 'qs': [
        Q(1, 'Solve these equations.', P('a', '7x − 4 = 3x + 20', 'x =', 2, lines=2), P('b', '4(2x − 3) = 5(x + 6)', 'x =', 2, lines=2),
          P('c', '(x + 7)/4 = x − 2', 'x =', 2, lines=2), P('d', 'x/3 + x/6 = 5', 'x =', 2, lines=2)),
        Q(2, 'Duc solves 5 − 3x = 2x − 10. Here is his working.\nLine 1:  5 + 10 = 2x − 3x\nLine 2:  15 = −x\nLine 3:  x = −15',
          P('a', 'Which line has the first mistake?', 'Line', 1), P('b', 'Solve the equation correctly.', 'x =', 1, lines=2)),
        Q(3, 'Taxi Xanh charges 12 thousand dong plus 15 thousand dong for each km. Taxi Vàng charges 20 thousand dong plus 13 thousand dong for each km.',
          P('a', 'Write an equation to show that the two taxis cost the same for a journey of d km.', None, 1, lines=1),
          P('b', 'Solve your equation to find d.', 'd =', 2, lines=2)),
        Q(4, 'The perimeter of this isosceles triangle is 44 cm.', P('a', 'Write an equation in x.', None, 1, lines=1), P('b', 'Solve your equation.', 'x =', 1, lines=1),
          P('c', 'Write down the length of the longest side.', 'Answer:', 1, unit='cm'),
          fig={'kind': 'shape', 'pts': [[0, 0], [14, 0], [7, 13.27]], 's': ['(x + 7) cm', '(2x + 1) cm', '(2x + 1) cm'], 'ticks': [0, 1, 1]}),
        H(40, 'Lan thinks of a number. She multiplies it by 3 and then subtracts 4.\nHuong starts with the same number. She adds 12 and then halves the result.\nThey both get the same answer. Form and solve an equation to find the number.',
          P(None, None, 'Answer:', 3, lines=3)),
    ]},
    {'k': 'B', 'title': 'Simultaneous equations', 'code': '9Ae.08', 'qs': [
        Q(5, 'Solve these simultaneous equations.', P('a', 'x + y = 11\nx − y = 3', ['x =', 'y ='], 2, lines=2), P('b', '3x + 2y = 19\nx + 2y = 9', ['x =', 'y ='], 2, lines=2),
          P('c', 'y = 2x + 1\n3x + y = 21', ['x =', 'y ='], 2, lines=2)),
        Q(6, 'At a bakery, 3 bánh mì and 2 coffees cost 85 000 dong. 1 bánh mì and 2 coffees cost 55 000 dong.\nFind the cost of one bánh mì and the cost of one coffee.',
          P(None, None, ['Bánh mì:', 'Coffee:'], 3, unit='dong', lines=3)),
        Q(7, 'The graph shows the lines y = x + 1 and y = 7 − 2x.\nUse the graph to solve the simultaneous equations y = x + 1 and y = 7 − 2x.', P(None, None, ['x =', 'y ='], 1),
          fig={'kind': 'coord', 'x': [-1, 6], 'y': [-1, 8], 'lines': [{'m': 1, 'c': 1, 'label': 'y = x + 1'}, {'m': -2, 'c': 7, 'label': 'y = 7 − 2x'}]}),
        Q(8, 'The sum of two numbers is 23. Three times the first number minus the second number is 13. Find the two numbers.', P(None, None, ['First number:', 'Second number:'], 2, lines=3)),
        H(80, 'Solve these simultaneous equations. Show your working.\n2x + 3y = 12\n5x − 2y = 11', P(None, None, ['x =', 'y ='], 3, lines=4)),
    ]},
    {'k': 'C', 'title': 'Inequalities', 'code': '9Ae.09', 'qs': [
        Q(9, 'Solve these inequalities.', P('a', '4x + 3 > 19', 'Answer:', 1, lines=1), P('b', '5 − 2x ≤ 11', 'Answer:', 2, lines=2), P('c', '3(x − 2) < x + 8', 'Answer:', 2, lines=2)),
        Q(10, 'Write down the inequality shown on the number line.', P(None, None, 'Answer:', 1), fig={'kind': 'ineq', 'min': -4, 'max': 5, 'a': -2, 'b': 3, 'ca': True}),
        Q(11, 'Show the inequality x ≥ −1 on the number line.', P(None, None, None, 1, fig={'kind': 'numline', 'min': -5, 'max': 5, 'step': 1})),
        Q(12, 'Draw a ring around each value of x that makes −3x > 6 true.', P(ring=['−5', '−2', '0', '2'], ringAll=True, m=1)),
        Q(13, 'n is an integer and −7 < 2n − 1 ≤ 5. List all the possible values of n.', P(None, None, 'Answer:', 2, lines=2)),
        H(130, 'A school hires a bus for a trip. The bus costs 2 million dong plus 150 thousand dong for each student. The school can spend at most 6.5 million dong.\nWrite an inequality for the number of students, n, and solve it. What is the greatest number of students who can go?',
          P(None, None, 'Answer:', 3, lines=3)),
    ]},
]}
k4 = {'1': {'a': {'a': 'x = 6', 'note': 'M1 for 4x = 24'}, 'b': {'a': 'x = 14', 'note': 'M1 for 8x − 12 = 5x + 30'}, 'c': {'a': 'x = 5', 'note': 'M1 for x + 7 = 4x − 8'}, 'd': {'a': 'x = 10', 'note': 'M1 for 2x + x = 30'}},
      '2': {'a': {'a': 'Line 1', 'note': '−3x moved to the other side must become +3x: 5 + 10 = 2x + 3x'}, 'b': {'a': 'x = 3', 'note': '15 = 5x'}},
      '3': {'a': {'a': '12 + 15d = 20 + 13d'}, 'b': {'a': 'd = 4', 'note': 'M1 for 2d = 8'}},
      '4': {'a': {'a': '2(2x + 1) + x + 7 = 44 (or 5x + 9 = 44)'}, 'b': {'a': 'x = 7'}, 'c': {'a': '15', 'note': 'sides 15, 15, 14'}},
      '40': {'': {'a': '4', 'note': '3n − 4 = (n + 12)/2, so 6n − 8 = n + 12, 5n = 20. B1 equation, M1 clearing the fraction, A1 4'}},
      '5': {'a': {'a': 'x = 7, y = 4', 'note': '1 mark for one value correct'}, 'b': {'a': 'x = 5, y = 2', 'note': 'subtract: 2x = 10. 1 mark for one value correct'}, 'c': {'a': 'x = 4, y = 9', 'note': '3x + 2x + 1 = 21. 1 mark for one value correct'}},
      '6': {'': {'a': 'Bánh mì 15 000 dong, coffee 20 000 dong', 'note': '3b + 2c = 85 000, b + 2c = 55 000; subtract: 2b = 30 000. B1 both equations, M1 elimination, A1 both prices'}},
      '7': {'': {'a': 'x = 2, y = 3', 'note': 'where the lines cross'}},
      '8': {'': {'a': '9 and 14', 'note': 'x + y = 23, 3x − y = 13; add: 4x = 36. M1 for two correct equations'}},
      '80': {'': {'a': 'x = 3, y = 2', 'note': '×2 and ×3: 4x + 6y = 24, 15x − 6y = 33; add: 19x = 57. M1 for matching coefficients, A1 x, A1 y'}},
      '9': {'a': {'a': 'x > 4'}, 'b': {'a': 'x ≥ −3', 'note': '−2x ≤ 6; dividing by −2 reverses the sign. M1 for −2x ≤ 6'}, 'c': {'a': 'x < 7', 'note': '3x − 6 < x + 8, 2x < 14. M1 for 2x < 14'}},
      '10': {'': {'a': '−2 ≤ x < 3'}},
      '11': {'': {'a': 'Filled circle at −1 with an arrow (line) to the right'}},
      '12': {'': {'a': 'Ring −5 only', 'note': '−3x > 6 gives x < −2; −2 is not included'}},
      '13': {'': {'a': '−2, −1, 0, 1, 2, 3', 'note': '−6 < 2n ≤ 6, so −3 < n ≤ 3. M1 for −3 < n ≤ 3; A1 all six and no others'}},
      '130': {'': {'a': '30 students', 'note': '2000 + 150n ≤ 6500 (thousand dong), 150n ≤ 4500, n ≤ 30. B1 inequality, M1 n ≤ 30, A1 30'}}}

# ---------------- Unit 5 Angles ----------------
assert 180 - 62 == 118
assert 180 - 112 == 68 and 180 - 2 * 68 == 44 and abs(math.degrees(math.atan2(13.27, 7)) - 62.2) < 0.1   # (unit 4 triangle: just a drawing)
assert abs(math.degrees(math.atan2(9.9, 4)) - 68) < 0.1
x = 30; assert (3 * x + 10) + (2 * x + 20) == 180 and (3 * x + 10, 2 * x + 20) == (100, 80)
Dg = 180 / 4; Cg = (180 - 40) / 2; assert (3 * Dg, Dg, Cg + 40, Cg) == (135, 45, 110, 70) and 3 * Dg + Dg == 180 and (Cg + 40) + Cg == 180
assert (7 - 2) * 180 == 900 and (12 - 2) * 180 / 12 == 150
assert (5 - 2) * 180 - (100 + 120 + 95) == 225 == 3 * 75
assert 2340 / 180 + 2 == 15 and 1000 % 180 != 0
assert 360 / 20 == 18 and 360 / 24 == 15 and 360 / (180 - 160) == 18
assert 360 - (50 + 70 + 40 + 65) == 135 == 3 * 45
assert 180 / 5 == 36 and 360 / 36 == 10 and 4 * 36 + 36 == 180 and 360 % (180 - 130) != 0
assert 60 / 2 / 2 == 15 and 90 / 2 == 45 and 45 / 2 == 22.5
assert 6 * 5 == 30 and 360 / 6 == 60
assert 360 / 8 == 45 and (180 - 45) / 2 == 67.5 and 2 * 67.5 == 135 == (8 - 2) * 180 / 8
assert math.isqrt(8**2 + 15**2) == 17 and math.isqrt(26**2 - 10**2) == 24 and 8**2 + 14**2 == 260 != 16**2
assert 6.5**2 - 2.5**2 == 36
assert math.isqrt(17**2 - 8**2) == 15 and 16 * 15 / 2 == 120
u5 = {'unit': 'stage19-unit05', 'title': 'Angles', 'minutes': 55, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Calculating angles', 'code': '9Gg.07', 'qs': [
        Q(1, 'The diagram shows two parallel lines crossed by a straight line. It is not drawn to scale.', P('a', 'Find the size of angle x. Give a reason for your answer.', ['x =', 'Reason:'], 2, unit='°', lines=1),
          P('b', 'Find the size of angle y.', 'y =', 1, unit='°'), fig={'kind': 'parallel', 'labels': {'a': '62°', 'e': 'x', 'd': 'y'}}),
        Q(2, 'In triangle ABC, AB = AC. The side BC is extended to D. Angle ACD = 112°.\nFind the size of angle BAC. Show your working.', P(None, None, 'Angle BAC =', 3, unit='°', lines=3),
          fig={'kind': 'shape', 'pts': [[0, 0], [8, 0], [4, 9.9]], 'v': ['B', 'C', 'A'], 'ticks': [0, 1, 1], 'ext': {'side': [0, 1], 'v': 'D', 'ang': '112°'}}),
        Q(3, 'Two neighbouring angles of a parallelogram are (3x + 10)° and (2x + 20)°.', P('a', 'Find the value of x.', 'x =', 2, lines=2), P('b', 'Write down the size of the larger angle.', 'Answer:', 1, unit='°')),
        H(30, 'ABCD is a quadrilateral. AB is parallel to DC.\nAngle A is three times angle D. Angle B is 40° more than angle C.\nFind the sizes of all four angles. Give reasons.', P(None, None, ['A =', 'B =', 'C =', 'D ='], 3, unit='°', lines=3)),
    ]},
    {'k': 'B', 'title': 'Interior angles of polygons', 'code': '9Gg.08', 'qs': [
        Q(4, 'Work out', P('a', 'the sum of the interior angles of a heptagon (7 sides)', 'Answer:', 1, unit='°'), P('b', 'the size of each interior angle of a regular dodecagon (12 sides)', 'Answer:', 1, unit='°', lines=1)),
        Q(5, 'The interior angles of a pentagon are 100°, 120°, 95°, 2x and x. Find the value of x.', P(None, None, 'x =', 2, unit='°', lines=2)),
        H(50, 'Polygons and their interior angle sums.', P('a', 'The interior angles of a polygon add up to 2340°. How many sides does the polygon have?', 'Answer:', 2, lines=2),
          P('b', 'Can the interior angles of a polygon add up to 1000°? Explain your answer.', None, 1, lines=2)),
    ]},
    {'k': 'C', 'title': 'Exterior angles of polygons', 'code': '9Gg.08', 'qs': [
        Q(6, 'Regular polygons.', P('a', 'Find the size of each exterior angle of a regular polygon with 20 sides.', 'Answer:', 1, unit='°'),
          P('b', 'Each exterior angle of a regular polygon is 24°. How many sides does it have?', 'Answer:', 1),
          P('c', 'Each interior angle of a regular polygon is 160°. How many sides does it have?', 'Answer:', 1, lines=1)),
        Q(7, 'The exterior angles of a hexagon are 50°, 70°, 40°, 65°, x and 2x. Find the value of x.', P(None, None, 'x =', 2, unit='°', lines=2)),
        H(70, 'Regular polygons and their angles.', P('a', 'Each interior angle of a regular polygon is 4 times its exterior angle. How many sides does the polygon have?', 'Answer:', 2, lines=2),
          P('b', 'Explain why no regular polygon has an interior angle of 130°.', None, 1, lines=2)),
    ]},
    {'k': 'D', 'title': 'Constructions', 'code': '9Gg.11', 'qs': [
        Q(8, 'Mai constructs an angle with a ruler and compasses.\nStep 1: She draws a line AB.\nStep 2: With the compass point on A, she draws an arc that crosses AB at C.\nStep 3: With the same radius and the point on C, she draws an arc that crosses the first arc at D.\nStep 4: She joins A to D.',
          P('a', 'What is the size of angle DAC?', 'Answer:', 1, unit='°'), P('b', 'Explain why.', None, 1, lines=2), P('c', 'How can Mai use her angle to construct an angle of 30°?', None, 1, lines=1)),
        Q(9, 'You can construct angles of 60° and 90° and bisect angles. Draw a ring around each angle you can make by bisecting one of these angles, once or more than once.', P(ring=['15°', '45°', '22.5°', '35°', '50°'], ringAll=True, m=2)),
        Q(10, 'Bich draws a circle of radius 5 cm. Without changing her compasses, she steps them round the circle to mark 6 points, then joins the points to make a regular hexagon.', P('a', 'Explain why each side of the hexagon is 5 cm long.', None, 1, lines=2),
          P('b', 'Find the perimeter of the hexagon.', 'Answer:', 1, unit='cm'), P('c', 'Find the angle at the centre between the radii to two neighbouring corners.', 'Answer:', 1, unit='°')),
        H(100, 'A regular octagon is inscribed in a circle with centre O. Two perpendicular diameters are drawn, and the four right angles between them are bisected. The 8 ends on the circle are the corners.\nP and Q are two neighbouring corners.',
          P('a', 'Find angle POQ.', 'Answer:', 1, unit='°'), P('b', 'Explain why triangle OPQ is isosceles, and find angle OPQ.', 'Angle OPQ =', 1, unit='°', lines=2),
          P('c', 'Use your answer to part (b) to find the size of each interior angle of a regular octagon.', 'Answer:', 1, unit='°')),
    ]},
    {'k': 'E', 'title': 'Pythagoras’ theorem', 'code': '9Gg.12', 'qs': [
        Q(11, 'Find the length of the hypotenuse, h.', P(None, None, 'h =', 2, unit='cm', lines=2), fig={'kind': 'shape', 'pts': [[0, 0], [15, 0], [15, 8]], 's': ['15 cm', '8 cm', 'h'], 'right': [1]}),
        Q(12, 'Find the length of the side marked a.', P(None, None, 'a =', 2, unit='cm', lines=2), fig={'kind': 'shape', 'pts': [[0, 0], [24, 0], [0, 10]], 's': ['a', '26 cm', '10 cm'], 'right': [0]}),
        Q(13, 'Phong cuts a triangle from card with sides of 8 cm, 14 cm and 16 cm. He says it has a right angle. Is he correct? Show how you decide.', P(None, None, 'Answer:', 2, lines=2)),
        Q(14, 'A kite is flown on a straight string 6.5 m long, tied to a peg on level ground. The kite is directly above a point 2.5 m from the peg. How high above the ground is the kite?', P(None, None, 'Answer:', 2, unit='m', lines=3)),
        H(140, 'An isosceles triangle has sides of 17 cm, 17 cm and 16 cm. Find its area. Show your working.', P(None, None, 'Area =', 3, unit='cm²', lines=4)),
    ]},
]}
k5 = {'1': {'a': {'a': 'x = 62°, corresponding angles are equal', 'note': 'B1 angle, B1 reason'}, 'b': {'a': '118°', 'note': 'angles on a straight line: 180 − 62'}},
      '2': {'': {'a': '44°', 'note': 'ACB = 180 − 112 = 68°; ABC = 68° (isosceles); BAC = 180 − 136. M1 for 68 seen, M1 for both base angles 68'}},
      '3': {'a': {'a': 'x = 30', 'note': 'neighbouring angles add to 180°: 5x + 30 = 180. M1 for the equation'}, 'b': {'a': '100'}},
      '30': {'': {'a': 'A = 135°, B = 110°, C = 70°, D = 45°', 'note': 'co-interior angles: A + D = 180 so 4D = 180; B + C = 180 so 2C + 40 = 180. B1 co-interior idea, B1 A and D, B1 B and C'}},
      '4': {'a': {'a': '900'}, 'b': {'a': '150', 'note': '10 × 180 ÷ 12'}},
      '5': {'': {'a': 'x = 75°', 'note': 'sum 540°; 3x = 540 − 315 = 225. M1 for 540 used'}},
      '50': {'a': {'a': '15', 'note': '2340 ÷ 180 = 13 triangles, n − 2 = 13. M1 for 13'}, 'b': {'a': 'No: the sum is always a multiple of 180°, and 1000 is not a multiple of 180.'}},
      '6': {'a': {'a': '18'}, 'b': {'a': '15'}, 'c': {'a': '18', 'note': 'exterior 20°, 360 ÷ 20'}},
      '7': {'': {'a': 'x = 45°', 'note': '3x = 360 − 225 = 135. M1 for 360 used'}},
      '70': {'a': {'a': '10', 'note': 'exterior + 4 × exterior = 180, exterior = 36°, 360 ÷ 36. M1 for 36'}, 'b': {'a': 'The exterior angle would be 50°, and 360 ÷ 50 = 7.2 is not a whole number of sides.'}},
      '8': {'a': {'a': '60'}, 'b': {'a': 'AC, CD and AD are all the same radius, so triangle ACD is equilateral and its angles are 60°.'}, 'c': {'a': 'Bisect angle DAC.'}},
      '9': {'': {'a': '15°, 45°, 22.5°', 'note': '15 = 60 ÷ 2 ÷ 2; 45 = 90 ÷ 2; 22.5 = 90 ÷ 2 ÷ 2. 2 marks for all three and no others; 1 mark for two correct and none wrong'}},
      '10': {'a': {'a': 'The compasses stay set to the radius, 5 cm, so each step from one point to the next (each side) is 5 cm.'}, 'b': {'a': '30'}, 'c': {'a': '60', 'note': '360 ÷ 6'}},
      '100': {'a': {'a': '45', 'note': '360 ÷ 8 (or 90 ÷ 2)'}, 'b': {'a': '67.5', 'note': 'OP and OQ are both radii, so the base angles are equal: (180 − 45) ÷ 2'}, 'c': {'a': '135', 'note': '2 × 67.5'}},
      '11': {'': {'a': '17', 'note': '15² + 8² = 225 + 64 = 289. M1 for 289'}},
      '12': {'': {'a': '24', 'note': '26² − 10² = 676 − 100 = 576. M1 for 576'}},
      '13': {'': {'a': 'No: 8² + 14² = 64 + 196 = 260, but 16² = 256', 'note': 'M1 for 260 and 256'}},
      '14': {'': {'a': '6', 'note': '6.5² − 2.5² = 42.25 − 6.25 = 36. M1 for 36'}},
      '140': {'': {'a': '120', 'note': 'height splits the base into 8 and 8: h² = 17² − 8² = 225, h = 15; area = ½ × 16 × 15. M1 for 8 used, M1 for h = 15, A1 120'}}}

# ---------------- Unit 6 Statistical investigations ----------------
assert 600 // 40 == 15 and [7 + 15 * i for i in range(1, 4)] == [22, 37, 52]
assert [240 * 60 // 600, 200 * 60 // 600, 160 * 60 // 600] == [24, 20, 16] and 240 + 200 + 160 == 600
assert Fr(10, 150) * 360 == 24 and Fr(10, 150) * (360 - 150 - 120) == 6
u6 = {'unit': 'stage19-unit06', 'title': 'Statistical Investigations', 'minutes': 45, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Data collection and sampling', 'code': '9Ss.01, 9Ss.02', 'qs': [
        Q(1, 'Ms Thu wants to investigate this question: “Do students who sleep for longer get higher test scores?”', P('a', 'Write a prediction (hypothesis) that she could test.', None, 1, lines=2),
          P('b', 'Write down the two pieces of data she should collect for each student.', None, 1, lines=2), P('c', 'Suggest one way she could collect the data.', None, 1, lines=1)),
        Q(2, 'Put a tick in the correct box for each statement.', P(tf=['Data that you collect yourself with a questionnaire is primary data.', 'Data taken from a government website is primary data.',
          'A sample is the whole group that you want to find out about.', 'A random sample gives every member of the population the same chance of being chosen.'], m=2)),
        Q(3, 'A head teacher wants to know what the 1200 students in her school think about the new timetable. She asks 80 of them.', P('a', 'What is the population?', 'Answer:', 1), P('b', 'What is the sample size?', 'Answer:', 1)),
        Q(4, 'A list has 600 names. Quan takes a systematic sample of 40 names.', P('a', 'He chooses every kth name. Find k.', 'k =', 1), P('b', 'His first name is number 7 on the list. Write down the numbers of the next three names he chooses.', 'Answer:', 1)),
        Q(41, 'Write down the name of each sampling method: random, systematic or stratified.', P('a', 'Every 10th person who walks into a shop is asked.', 'Answer:', 1),
          P('b', 'Every name is written on a card, and 30 cards are picked from a bag without looking.', 'Answer:', 1),
          P('c', 'Students are chosen from each year group in proportion to the size of the year group.', 'Answer:', 1)),
        Q(5, 'A school has 240 students in Year 7, 200 in Year 8 and 160 in Year 9. A stratified sample of 60 students is taken. Work out how many students from each year should be in the sample.',
          P(None, None, ['Year 7:', 'Year 8:', 'Year 9:'], 3, lines=2)),
        Q(6, 'Anh and Binh each want to estimate the mean pocket money of the 500 students in their school. Anh asks 10 of his friends. Binh asks a random sample of 50 students.\nWhose estimate is likely to be more reliable? Give two reasons.',
          P(None, None, 'Answer:', 2, lines=3)),
        Q(7, 'Give one disadvantage of using a very large sample.', P(None, None, None, 1, lines=2)),
        H(70, 'A sports club has 360 members: 150 are under 12, 120 are aged 12 to 15, and the rest are over 15.\nA stratified sample is taken. It contains 10 members who are under 12.\nHow many members are in the sample altogether? How many of them are over 15?',
          P(None, None, ['Sample size:', 'Over 15:'], 3, lines=3)),
    ]},
    {'k': 'B', 'title': 'Bias', 'code': '9Ss.01', 'qs': [
        Q(8, 'A survey about how often people exercise is done outside a gym. Explain why the results are likely to be biased.', P(None, None, None, 1, lines=2)),
        Q(9, 'Here are two survey questions.\nA: “Don’t you agree that food in the school canteen is too expensive?”\nB: “How would you describe the price of food in the school canteen?  Cheap / About right / Expensive”',
          P('a', 'Which question is better?', 'Answer:', 1), P('b', 'Explain why the other question could cause bias.', None, 1, lines=2)),
        Q(10, 'Here is a question from a questionnaire.\n“How many hours of television do you watch?”\n☐ 0–1    ☐ 1–2    ☐ 2–3    ☐ more than 3', P('a', 'Write down two problems with this question.', None, 2, lines=3), P('b', 'Write a better version of the question, with response boxes.', None, 2, lines=3)),
        Q(101, 'A council asks people what they think about a new park. It only asks people between 9 am and 11 am on a Tuesday. Explain why this could give biased results.', P(None, None, None, 1, lines=2)),
        Q(11, 'A club emails a survey to its 2000 members. Only 50 members reply. Explain why the results may not represent all the members.', P(None, None, None, 1, lines=2)),
        Q(12, 'An advert says, “80% of people asked prefer Sen toothpaste.” Write down two questions you would ask before you trust this claim.', P(None, None, None, 2, lines=3)),
        Q(13, 'Put a tick in the correct box for each statement.', P(tf=['A very large sample cannot be biased.', 'Asking only people at a bus stop about public transport could give biased results.',
          'A leading question can cause bias.', 'Choosing people at random helps to reduce bias.'], m=2)),
        Q(14, 'A bar chart compares the sales of two shops. Its vertical axis starts at 40 instead of 0. Explain why the chart could be misleading.', P(None, None, None, 1, lines=2)),
        H(140, 'Phuong wants to find out how Grade 9 students in her city travel to school. She asks the first 20 students who arrive at her school gate on a rainy Monday.\nGive two different reasons why her results may be biased. Then describe a better plan.',
          P(None, None, None, 3, lines=5)),
    ]},
]}
k6 = {'1': {'a': {'a': 'e.g. Students who sleep for longer get higher test scores.', 'note': 'any testable statement linking sleep and scores'}, 'b': {'a': 'Hours of sleep and test score'},
            'c': {'a': 'e.g. a questionnaire (sleep) and school test results', 'note': 'any sensible method, e.g. a sleep diary'}},
      '2': {'': {'a': 'True, False, False, True', 'note': '2 marks for all four; 1 mark for three correct'}},
      '3': {'a': {'a': 'All 1200 students in the school'}, 'b': {'a': '80'}},
      '4': {'a': {'a': '15', 'note': '600 ÷ 40'}, 'b': {'a': '22, 37, 52'}},
      '5': {'': {'a': 'Year 7: 24, Year 8: 20, Year 9: 16', 'note': '60/600 = 1/10 of each year. 1 mark each'}},
      '6': {'': {'a': 'Binh', 'note': 'any two: his sample is larger; it is random, so not just one group; friends may have similar pocket money (biased). B1 each reason'}},
      '7': {'': {'a': 'e.g. It takes more time or money to collect and analyse the data.'}},
      '70': {'': {'a': 'Sample size 24, over 15: 6', 'note': '10/150 = 1/15 of each group; 360 ÷ 15 = 24; 90 over 15, 90 ÷ 15 = 6. M1 for 1/15 (or 150 ÷ 10 = 15), A1 24, A1 6'}},
      '8': {'': {'a': 'People outside a gym probably exercise more than most people, so the sample does not represent the population.'}},
      '9': {'a': {'a': 'B'}, 'b': {'a': 'Question A is a leading question: it pushes people to agree.'}},
      '41': {'a': {'a': 'Systematic'}, 'b': {'a': 'Random'}, 'c': {'a': 'Stratified'}},
      '10': {'a': {'a': 'The groups overlap (e.g. 1 hour is in two boxes); no time period is given (per day or per week?)', 'note': 'B1 each'},
             'b': {'a': 'e.g. “How many hours of television do you watch each day?” 0 to less than 1 / 1 to less than 2 / 2 to less than 3 / 3 or more', 'note': 'B1 time period given, B1 boxes that do not overlap and cover every answer'}},
      '101': {'': {'a': 'Many people (e.g. those at work or school) cannot be asked at that time, so the sample does not represent the whole town.'}},
      '11': {'': {'a': 'Non-response: only people with strong views may reply, and 50 is a small part of 2000.'}},
      '12': {'': {'a': 'Any two: How many people were asked? Who was asked and how were they chosen? Who did the survey or paid for it? What was the question?', 'note': 'B1 each'}},
      '13': {'': {'a': 'False, True, True, True', 'note': '2 marks for all four; 1 mark for three correct'}},
      '14': {'': {'a': 'The bars are cut off, so a small difference in sales looks much bigger than it really is.'}},
      '140': {'': {'a': 'Reasons (any two): only one school; only 20 students (small sample); only early arrivers; rainy day changes how people travel; Monday may not be typical. Better plan: a random or stratified sample of a larger number of Grade 9 students from several schools, on several normal days.',
                   'note': 'B1 for each of two different reasons, B1 for a better plan (larger, random or stratified, several schools or days)'}}}

# ---------------- Unit 7 Shapes and measurements ----------------
assert (2 * 6, 6**2) == (12, 36) and D('3.14') * 20 == D('62.8') and D('3.14') * 10**2 == 314
assert (Fr(1, 2) * 2 * 4, 2 * 4, Fr(1, 2) * 4**2) == (4, 8, 8)
assert math.isqrt(49) * 2 == 14 and 18 / 2 == 9
assert Fr(22, 7) * 70 == 220 and 2200 / 220 == 10
assert 10 * 4 + 4 * 5 == 60 == 10 * 9 - 6 * 5 and 2 * (10 + 9) == 38 == 10 + 4 + 6 + 5 + 4 + 9
assert 14 * 9 == 126 and 3**2 == 9
assert 2 * 20 + Fr(22, 7) * 14 == 84 and 20 * 14 + Fr(22, 7) * 7**2 == 434
assert 6 * 6 + Fr(1, 2) * 6 * 4 == 48
assert 16 * 8 - 2 * Fr(1, 2) * 4**2 == 128 - 16 and 2 * 16 == 32 and 2 * Fr(1, 2) * 8 == 8   # area 128 − 16π; arcs total 8π
assert D('3.5') * 1000 == 3500 and D(450) / 1000 == D('0.45') and 2 * 10**-6 == 2e-6
assert 5 * 100**2 == 50000 and 3200 / 10**2 == 32 and D('2.5') * 10000 == 25000 and D('1.2') * 1000 == 1200
assert D('1.5') * 1000 * 1000 / 750 == 2000 and 400 * 250 / 10000 == 10 and 10 * 6 * 1000 == 60000
u7 = {'unit': 'stage19-unit07', 'title': 'Shapes and Measurements', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Circumference and area of a circle', 'code': '9Gg.03', 'qs': [
        Q(1, 'The circle has a radius of 6 cm. Give your answers in terms of π.', P('a', 'Find the circumference.', 'Answer:', 1, unit='cm'), P('b', 'Find the area.', 'Answer:', 1, unit='cm²'),
          fig={'kind': 'circle', 'r': '6 cm'}),
        Q(2, 'A round table top has a diameter of 20 cm. Use π = 3.14.', P('a', 'Find the circumference.', 'Answer:', 1, unit='cm', lines=1), P('b', 'Find the area.', 'Answer:', 2, unit='cm²', lines=2), fig={'kind': 'circle', 'd': '20 cm'}),
        Q(3, 'The diagram shows a semicircle with radius 4 cm. Give your answers in terms of π.', P('a', 'Find the perimeter of the semicircle.', 'Answer:', 2, unit='cm', lines=2),
          P('b', 'Find the area of the semicircle.', 'Answer:', 1, unit='cm²', lines=1), fig={'kind': 'circle', 'part': 'semi', 'r': '4 cm'}),
        Q(4, 'Working backwards.', P('a', 'A circle has an area of 49π cm². Find its diameter.', 'Answer:', 2, unit='cm', lines=2), P('b', 'A circle has a circumference of 18π cm. Find its radius.', 'Answer:', 1, unit='cm')),
        Q(5, 'Draw a ring around the exact area of a circle with a diameter of 10 cm.', P(ring=['10π cm²', '20π cm²', '25π cm²', '100π cm²'], m=1)),
        H(50, 'A bicycle wheel has a diameter of 70 cm. Use π = 22/7.\nHow many complete turns does the wheel make when the bicycle travels 22 m?', P(None, None, 'Answer:', 3, lines=3)),
    ]},
    {'k': 'B', 'title': 'Areas of compound shapes', 'code': '9Gg.04', 'qs': [
        Q(6, 'The diagram shows an L-shape. All the corners are right angles.', P('a', 'Find its area.', 'Area =', 2, unit='cm²', lines=2), P('b', 'Find its perimeter.', 'Perimeter =', 2, unit='cm', lines=2),
          fig={'kind': 'shape', 'pts': [[0, 0], [10, 0], [10, 4], [4, 4], [4, 9], [0, 9]], 's': ['10 cm', '4 cm', '', '', '4 cm', '9 cm'], 'right': [0, 1, 2, 4, 5]}),
        Q(7, 'The shape is a square of side 6 cm with a triangle on top. The total height of the shape is 10 cm. Find the area of the shape.', P(None, None, 'Area =', 2, unit='cm²', lines=2),
          fig={'kind': 'shape', 'pts': [[0, 0], [6, 0], [6, 6], [3, 10], [0, 6]], 's': ['6 cm', '6 cm', '', '', ''], 'right': [0, 1], 'note': 'Total height 10 cm'}),
        Q(8, 'A wooden name sign is a rectangle 14 cm by 9 cm. A circular hole of radius 3 cm is cut out of it so that it can hang on a hook. Find the area of wood that is left. Give your answer in terms of π.', P(None, None, 'Answer:', 2, unit='cm²', lines=2)),
        Q(9, 'A school field is a rectangle 20 m by 14 m with a semicircle joined to each of its 14 m ends. Use π = 22/7.', P('a', 'Find the perimeter of the field.', 'Answer:', 2, unit='m', lines=2),
          P('b', 'Find the area of the field.', 'Answer:', 2, unit='m²', lines=2)),
        H(90, 'A rectangle is 16 cm by 8 cm. A semicircle with diameter 8 cm is cut out of each of its two short ends.', P('a', 'Show that the area that is left is (128 − 16π) cm².', None, 1, lines=2),
          P('b', 'Find the perimeter of the shape that is left. Give your answer in terms of π.', 'Answer:', 2, unit='cm', lines=2)),
    ]},
    {'k': 'C', 'title': 'Large and small units', 'code': '9Gg.02', 'qs': [
        Q(10, 'Convert', P('a', '3.5 tonnes to kilograms', 'Answer:', 1, unit='kg'), P('b', '450 mg to grams', 'Answer:', 1, unit='g'), P('c', '6 GB to bytes (1 GB = 10⁹ bytes)', 'Answer:', 1, unit='bytes'),
          P('d', '2 µm to metres (1 µm = 10⁻⁶ m)', 'Answer:', 1, unit='m')),
        Q(11, 'Convert these areas and volumes.', P('a', '5 m² to cm²', 'Answer:', 1, unit='cm²'), P('b', '3200 mm² to cm²', 'Answer:', 1, unit='cm²'), P('c', '2.5 hectares to m² (1 hectare = 10 000 m²)', 'Answer:', 1, unit='m²'),
          P('d', '1.2 m³ to litres (1 m³ = 1000 litres)', 'Answer:', 1, unit='litres')),
        Q(115, 'A water tank holds 1.5 m³ of water. How many 750 mL bottles can be filled from the tank? (1 m³ = 1000 litres)', P(None, None, 'Answer:', 2, lines=2)),
        Q(12, 'Put a tick in the correct box for each statement.', P(tf=['1 km = 10³ m', '1 nm = 10⁻⁶ m', '1 cm² = 100 mm²', '1 m³ = 1000 cm³'], m=2)),
        H(120, 'A rice field is a rectangle 400 m long and 250 m wide.', P('a', 'Find the area of the field in hectares.', 'Answer:', 1, unit='hectares', lines=1),
          P('b', 'The farmer harvests 6 tonnes of rice from each hectare. How many kilograms of rice is that from the whole field? Give your answer in standard form.', 'Answer:', 2, unit='kg', lines=2)),
    ]},
]}
k7 = {'1': {'a': {'a': '12π'}, 'b': {'a': '36π'}},
      '2': {'a': {'a': '62.8', 'note': '3.14 × 20'}, 'b': {'a': '314', 'note': 'radius 10 cm: 3.14 × 10². M1 for r = 10 used'}},
      '3': {'a': {'a': '4π + 8', 'note': 'half of 8π, plus the diameter 8 cm. M1 for 4π'}, 'b': {'a': '8π', 'note': '½ × π × 4²'}},
      '4': {'a': {'a': '14', 'note': 'r² = 49, r = 7. M1 for r = 7'}, 'b': {'a': '9', 'note': '2πr = 18π'}},
      '5': {'': {'a': '25π cm²', 'note': 'r = 5'}},
      '50': {'': {'a': '10', 'note': 'circumference = 22/7 × 70 = 220 cm; 22 m = 2200 cm; 2200 ÷ 220. M1 circumference, M1 units changed to the same, A1 10'}},
      '6': {'a': {'a': '60', 'note': '10 × 4 + 4 × 5 (or 10 × 9 − 6 × 5). M1 for a correct split'}, 'b': {'a': '38', 'note': '10 + 4 + 6 + 5 + 4 + 9. M1 for the missing lengths 6 and 5'}},
      '7': {'': {'a': '48', 'note': '36 + ½ × 6 × 4; the triangle height is 10 − 6 = 4. M1 for 4 used'}},
      '8': {'': {'a': '126 − 9π', 'note': '14 × 9 − π × 3². M1 for 126 or 9π'}},
      '9': {'a': {'a': '84', 'note': '2 × 20 + 22/7 × 14 = 40 + 44. M1 for 44'}, 'b': {'a': '434', 'note': '20 × 14 + 22/7 × 7² = 280 + 154. M1 for 154'}},
      '90': {'a': {'a': '16 × 8 = 128; each semicircle has area ½ × π × 4² = 8π; 128 − 2 × 8π = 128 − 16π'}, 'b': {'a': '32 + 8π', 'note': 'two long sides 2 × 16 = 32; two half circles of diameter 8: 2 × ½ × 8π = 8π. M1 for 8π (or 4π each)'}},
      '10': {'a': {'a': '3500'}, 'b': {'a': '0.45'}, 'c': {'a': '6 × 10⁹'}, 'd': {'a': '2 × 10⁻⁶ (or 0.000 002)'}},
      '11': {'a': {'a': '50 000', 'note': '1 m² = 10 000 cm²'}, 'b': {'a': '32', 'note': '1 cm² = 100 mm²'}, 'c': {'a': '25 000'}, 'd': {'a': '1200'}},
      '115': {'': {'a': '2000', 'note': '1.5 m³ = 1500 litres = 1 500 000 mL; ÷ 750. M1 for 1500 litres or 1 500 000 mL'}},
      '12': {'': {'a': 'True, False, True, False', 'note': '1 nm = 10⁻⁹ m; 1 m³ = 1 000 000 cm³. 2 marks for all four; 1 mark for three correct'}},
      '120': {'a': {'a': '10', 'note': '100 000 m² ÷ 10 000'}, 'b': {'a': '6 × 10⁴', 'note': '60 tonnes = 60 000 kg. M1 for 60 tonnes or 60 000'}}}

# ---------------- Unit 8 Fractions ----------------
def term(f): d_ = Fr(f).denominator; [d_ := d_ // p for p in (2, 5) for _ in range(20) if d_ % p == 0]; return d_ == 1
assert [s for s, f in (('7/20', Fr(7, 20)), ('5/12', Fr(5, 12)), ('9/30', Fr(9, 30)), ('4/15', Fr(4, 15)), ('11/64', Fr(11, 64))) if term(f)] == ['7/20', '9/30', '11/64']
assert Fr(7, 9) == Fr(7, 9) and Fr(27, 99) == Fr(3, 11) and 9 * D('0.025') == D('0.225') and Fr(13, 52) == Fr(1, 4) and Fr(13, 39) == Fr(1, 3)
assert Fr(15, 90) == Fr(1, 6) and abs(1 / 6 - 0.1666666) < 1e-6
assert Fr(7, 8) + Fr(1, 4) * Fr(2, 3) == Fr(25, 24) and (Fr(3, 4) - Fr(1, 3)) / Fr(5, 6) == Fr(1, 2) and 7 - Fr(1, 2)**3 * 4 == Fr(13, 2)
assert (Fr(1, 2) + Fr(1, 4)) * 8 == 6 and Fr(1, 2) + Fr(1, 4) * 8 != 6
assert Fr(3, 2)**2 - Fr(2, 3) / (Fr(1, 4) + Fr(1, 12)) == Fr(1, 4)
assert Fr(4, 9) * Fr(3, 8) == Fr(1, 6) and Fr(9, 4) * Fr(4, 3) == 3 and 20 * Fr(3, 8) == Fr(15, 2) and Fr(5, 6) * Fr(9, 10) * Fr(4, 3) == 1
assert Fr(15, 4) * Fr(2, 5) == Fr(3, 2)
assert Fr(2, 3) * Fr(2, 5) == Fr(4, 15) and 40000 / Fr(4, 15) == 150000
assert Fr(3, 4) / Fr(3, 8) == 2 and Fr(8, 3) / 4 == Fr(2, 3) and Fr(16, 3) / Fr(16, 9) == 3 and 6 / Fr(3, 5) == 10
assert 9 / Fr(3, 4) == 12 and divmod(Fr(10), Fr(3, 4)) == (13, Fr(1, 4))
assert divmod(Fr(27, 4), Fr(5, 8)) == (10, Fr(1, 2))
assert D('0.25') * 47 * 8 == 94 and Fr(3, 7) * 15 + Fr(3, 7) * 6 == 9 and D('0.125') * 72 == 9 and D('4.99') * 7 == D('34.93')
assert Fr(2, 3) * 17 - Fr(2, 3) * 5 == Fr(2, 3) * 12 == 8
assert Fr(5, 8) * Fr('2.4') + Fr('0.625') * Fr('7.6') == Fr(25, 4)
u8 = {'unit': 'stage19-unit08', 'title': 'Fractions', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Fractions and recurring decimals', 'code': '9Nf.01', 'qs': [
        Q(1, 'Draw a ring around each fraction that gives a terminating decimal.', P(ring=['7/20', '5/12', '9/30', '4/15', '11/64'], ringAll=True, m=2)),
        Q(2, 'Write each recurring decimal as a fraction in its simplest form.', P('a', '0.7̇ (= 0.777…)', '=', 1, lines=1), P('b', '0.2̇7̇ (= 0.272727…)', '=', 2, lines=2)),
        Q(3, '1/40 = 0.025\nUse this fact to write 9/40 as a decimal.', P(None, None, '9/40 =', 1)),
        Q(4, 'Without dividing, explain why 13/52 gives a terminating decimal but 13/39 gives a recurring decimal.', P(None, None, None, 2, lines=3)),
        H(40, 'Write 0.16̇ (= 0.1666…) as a fraction in its simplest form. Show your working.', P(None, None, 'Answer:', 3, lines=4)),
    ]},
    {'k': 'B', 'title': 'Fractions and the order of operations', 'code': '9Nf.02', 'qs': [
        Q(5, 'Work these out. Give each answer in its simplest form.', P('a', '7/8 + 1/4 × 2/3', '=', 2, lines=2), P('b', '(3/4 − 1/3) ÷ 5/6', '=', 2, lines=2), P('c', '7 − (1/2)³ × 4', '=', 2, lines=2)),
        Q(6, 'Put one pair of brackets in this calculation to make it correct.\n1/2 + 1/4 × 8 = 6', P(None, None, None, 1, lines=1)),
        H(60, 'Work out (1 1/2)² − 2/3 ÷ (1/4 + 1/12). Show each step of your working.', P(None, None, 'Answer:', 3, lines=4)),
    ]},
    {'k': 'C', 'title': 'Multiplying fractions', 'code': '9Nf.03', 'qs': [
        Q(7, 'Work these out. Give each answer in its simplest form.', P('a', '4/9 × 3/8', '=', 1), P('b', '2 1/4 × 1 1/3', '=', 2, lines=2), P('c', '20 × 3/8', '=', 1), P('d', '5/6 × 9/10 × 4/3', '=', 2, lines=2)),
        Q(8, 'A farm has 3 3/4 hectares of land. Rice is planted on 2/5 of the land. How many hectares of rice are there?', P(None, None, 'Answer:', 2, unit='hectares', lines=2)),
        H(80, 'Nam spends 1/3 of his money on lunch. He then spends 3/5 of the money he has left on books. He now has 40 000 dong.\nHow much money did Nam have at the start? Show your working.', P(None, None, 'Answer:', 3, unit='dong', lines=4)),
    ]},
    {'k': 'D', 'title': 'Dividing fractions', 'code': '9Nf.04', 'qs': [
        Q(9, 'Work these out. Give each answer in its simplest form.', P('a', '3/4 ÷ 3/8', '=', 1), P('b', '2 2/3 ÷ 4', '=', 1), P('c', '5 1/3 ÷ 1 7/9', '=', 1, lines=1), P('d', '6 ÷ 3/5', '=', 1)),
        Q(10, 'Bottles each hold 3/4 of a litre of water.', P('a', 'How many bottles can be filled from 9 litres of water?', 'Answer:', 1),
          P('b', 'How many bottles can be filled completely from 10 litres of water, and how much water is left over?', ['Bottles:', 'Left over:'], 2, unit='litre', lines=2)),
        Q(11, 'Explain why 5 ÷ 1/2 is bigger than 5.', P(None, None, None, 1, lines=2)),
        H(110, 'Mai has a ribbon 6 3/4 m long. She cuts off as many pieces as she can that are each 5/8 m long.\nHow many pieces does she cut, and what length of ribbon is left over? Show your working.', P(None, None, ['Pieces:', 'Left over:'], 3, unit='m', lines=4)),
    ]},
    {'k': 'E', 'title': 'Making calculations easier', 'code': '9Nf.06', 'qs': [
        Q(12, 'Work these out without a calculator. Show how you made each one easier.', P('a', '0.25 × 47 × 8', '=', 1, lines=1), P('b', '3/7 × 15 + 3/7 × 6', '=', 1, lines=1), P('c', '0.125 × 72', '=', 1, lines=1), P('d', '4.99 × 7', '=', 1, lines=1)),
        Q(13, 'Write the missing numbers.\n2/3 × 17 − 2/3 × 5 = 2/3 × ☐ = ☐', P('a', 'First box', '☐ =', 1), P('b', 'Second box', '☐ =', 1)),
        H(130, 'Work out 5/8 × 2.4 + 0.625 × 7.6 without a calculator. Show your method.', P(None, None, 'Answer:', 3, lines=3)),
    ]},
]}
k8 = {'1': {'': {'a': '7/20, 9/30, 11/64', 'note': '9/30 = 3/10; 5/12 and 4/15 have a factor 3 in the denominator. 2 marks for all three and no others; 1 mark for two correct and none wrong'}},
      '2': {'a': {'a': '7/9'}, 'b': {'a': '3/11', 'note': '100x − x = 27, x = 27/99. M1 for 27/99'}},
      '3': {'': {'a': '0.225', 'note': '9 × 0.025'}},
      '4': {'': {'a': '13/52 = 1/4 and 4 = 2 × 2 (only 2s and 5s), so it terminates; 13/39 = 1/3 and 3 is not 2 or 5, so it recurs.', 'note': 'B1 each fraction simplified with the reason'}},
      '40': {'': {'a': '1/6', 'note': 'x = 0.1666…; 100x = 16.666…, 10x = 1.666…; 90x = 15; x = 15/90. M1 for two multiples of x, M1 for 90x = 15 (or 9x = 1.5)'}},
      '5': {'a': {'a': '25/24 (or 1 1/24)', 'note': '7/8 + 1/6 = 21/24 + 4/24. M1 for 1/6'}, 'b': {'a': '1/2', 'note': '5/12 × 6/5. M1 for 5/12'}, 'c': {'a': '13/2 (or 6 1/2)', 'note': '7 − 1/8 × 4 = 7 − 1/2. M1 for 1/8'}},
      '6': {'': {'a': '(1/2 + 1/4) × 8 = 6'}},
      '60': {'': {'a': '1/4', 'note': '9/4 − 2/3 ÷ 1/3 = 9/4 − 2. M1 for 9/4, M1 for 1/3 or 2'}},
      '7': {'a': {'a': '1/6'}, 'b': {'a': '3', 'note': '9/4 × 4/3. M1 for improper fractions'}, 'c': {'a': '15/2 (or 7 1/2)'}, 'd': {'a': '1', 'note': 'M1 for cancelling shown'}},
      '8': {'': {'a': '3/2 (or 1 1/2)', 'note': '15/4 × 2/5. M1 for 15/4'}},
      '80': {'': {'a': '150 000', 'note': 'left after lunch 2/3; left after books 2/5 of 2/3 = 4/15; 40 000 ÷ 4/15. M1 2/3, M1 4/15, A1'}},
      '9': {'a': {'a': '2'}, 'b': {'a': '2/3'}, 'c': {'a': '3', 'note': '16/3 × 9/16'}, 'd': {'a': '10'}},
      '10': {'a': {'a': '12'}, 'b': {'a': '13 bottles, 1/4 litre left', 'note': '10 ÷ 3/4 = 13 1/3; 13 × 3/4 = 9 3/4. 1 mark each'}},
      '11': {'': {'a': 'Dividing by 1/2 means finding how many halves fit into 5, which is 10 (the same as multiplying by 2).'}},
      '110': {'': {'a': '10 pieces, 1/2 m left over', 'note': '27/4 ÷ 5/8 = 27/4 × 8/5 = 54/5 = 10.8; 10 × 5/8 = 50/8; 54/8 − 50/8 = 4/8. M1 division, A1 10, A1 1/2 m'}},
      '12': {'a': {'a': '94', 'note': '(0.25 × 8) × 47 = 2 × 47'}, 'b': {'a': '9', 'note': '3/7 × 21'}, 'c': {'a': '9', 'note': '1/8 × 72'}, 'd': {'a': '34.93', 'note': '5 × 7 − 0.01 × 7 = 35 − 0.07'}},
      '13': {'a': {'a': '12'}, 'b': {'a': '8'}},
      '130': {'': {'a': '6.25 (or 25/4)', 'note': '0.625 = 5/8, so 5/8 × (2.4 + 7.6) = 5/8 × 10. M1 for 0.625 = 5/8, M1 for the common factor, A1'}}}

os.makedirs(OUT, exist_ok=True)
for paper, key in ((u1, k1), (u2, k2), (u3, k3), (u4, k4), (u5, k5), (u6, k6), (u7, k7), (u8, k8)):
    i = 0; nk = {}   # number the questions in order; the key follows its question
    for s in paper['sections']:
        assert s['qs'][-1].get('hard') and sum(bool(q.get('hard')) for q in s['qs']) == 1, (paper['unit'], s['k'])   # one ★ that ends each section
        for q in s['qs']: i += 1; nk[str(i)] = key[str(q['n'])]; q['n'] = i
    key = nk
    parts = {(str(q['n']), p.get('l', '')): p['m'] for s in paper['sections'] for q in s['qs'] for p in q['parts']}
    keyparts = {(n, l) for n, d in key.items() for l in d}
    assert set(parts) == keyparts, (paper['unit'], set(parts) ^ keyparts)
    ns = [q['n'] for s in paper['sections'] for q in s['qs']]; assert ns == list(range(1, len(ns) + 1)), ns
    total = sum(parts.values()); assert 38 <= total <= 56 and 16 <= len(ns) <= 24, (paper['unit'], total, len(ns))
    assert not any(ch in json.dumps(paper, ensure_ascii=False) + json.dumps(key, ensure_ascii=False) for ch in '✓✔✗'), paper['unit']
    json.dump(paper, open(f"{OUT}/{paper['unit']}.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'unit': paper['unit'], 'answers': key}, open(f"{OUT}/{paper['unit']}.key.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    print(paper['unit'], len(ns), 'questions', total, 'marks')
