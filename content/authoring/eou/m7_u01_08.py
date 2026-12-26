#!/usr/bin/env python3
"""End of Unit Test: Maths Stage 7 Units 1-8 (school EOS style, Camday originals; method copied from m8_pilot.py).
Writes web/content/eou/<unit>.json (paper) and <unit>.key.json (answer key). Arithmetic in the keys is asserted below."""
import json, math, os, itertools
from fractions import Fraction as Fr
from decimal import Decimal as D
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '../../../web/content/eou')
SRC = os.path.join(HERE, '../../../web/content')


def P(l=None, q=None, a=None, m=1, **k):   # one part
    d = {'l': l, 'q': q, 'a': a, 'm': m, **k}
    return {x: y for x, y in d.items() if y is not None}


def H(n, q, *parts, **k):   # the harder thinking question that ends each section (owner 22 Dec)
    return Q(n, q, *parts, hard=True, **k)


def Q(n, q, *parts, **k):
    return {'n': n, 'q': q, 'parts': list(parts), **k}


def K(a, note=None):   # one key entry
    return {'a': a, **({'note': note} if note else {})}


def S(unit, i, qs):   # section i (0-based): title and framework code come from the unit's own lesson file
    d = json.load(open(f'{SRC}/{unit}.json')); s = d['sections'][i]
    return {'k': 'ABCDEFGH'[i], 'title': s['title'], 'code': d['objectives'][s['objs'][0]]['code'], 'qs': qs}


def lcm(*v): return math.lcm(*v)


def mixed(f):   # Fraction -> '3 5/6'
    w, r = divmod(f.numerator, f.denominator)
    return (f'{w} ' if w else '') + (f'{Fr(r, f.denominator)}' if r else '') if (w or r) else '0'


def rnd(x, dp):   # school rounding (half up) of a decimal string
    return D(x).quantize(D(1).scaleb(-dp), 'ROUND_HALF_UP')


# ---------------- Unit 1 Integers ----------------
U = 'stage17-unit01'
assert (-7 + 12, 3 - 10, -4 - 6, 8 + (-13)) == (5, -7, -10, -5)
assert 7 + (-4) == 3 and -8 - (-5) == -3
T1 = {'Moscow': -12, 'Hà Nội': 9, 'Seoul': -5, 'Harbin': -21}
assert max(T1.values()) - min(T1.values()) == 30 and T1['Seoul'] - T1['Harbin'] == 16
assert -2 - (-5) == 3
assert (6 * -7, -8 * 9, -54 // 6, -3 * 4 * 5) == (-42, -72, -9, -60) and 7 * -9 == -63 and -40 / 5 == -8
assert 4 * (2 - 9) + 10 == -18 and -35 - 12 * 5 == -95 and (-15 - -95) / 4 == 20
assert [12 * k for k in range(1, 6)] == [12, 24, 36, 48, 60] and lcm(12, 15) == 60 and lcm(4, 6, 9) == 36 and lcm(4, 10) == 20 and 1 + 20 == 21
assert lcm(6, 8) == 24 and 24 // 6 == 4 and 24 // 8 == 3
assert [d for d in range(1, 37) if 36 % d == 0] == [1, 2, 3, 4, 6, 9, 12, 18, 36] and math.gcd(36, 48) == 12 and math.gcd(18, 27, 45) == 9
assert [math.gcd(a, b) for a, b in ((12, 20), (15, 28), (9, 21), (14, 35))] == [4, 1, 3, 7]
assert math.gcd(42, 56) == 14 and 42 // 14 == 3 and 56 // 14 == 4
assert [2520 % d == 0 for d in (4, 8, 9, 25)] == [True, True, True, False]
assert [v for v in (314, 522, 735, 1038, 2046) if v % 6 == 0] == [522, 1038, 2046]
assert [d for d in range(10) if (700 + 10 * d + 2) % 9 == 0] == [0, 9]
assert [d for d in range(10) if (560 + d) % 12 == 0] == [4]
assert (14**2, math.isqrt(225), round(125 ** (1 / 3)), 3**3) == (196, 15, 5, 27) and 9 + 2 == 11 and 12 // 3 == 4
assert 9**2 < 90 < 10**2 and math.isqrt(256) == 16 and math.isqrt(9 * 16) == 12 and 4 * 12 == 48
u1 = {'unit': U, 'title': 'Integers', 'minutes': 50, 'calculator': False, 'sections': [
    S(U, 0, [
        Q(1, 'Work out.', P('a', '−7 + 12', '=', 1), P('b', '3 − 10', '=', 1), P('c', '−4 − 6', '=', 1), P('d', '8 + (−13)', '=', 1)),
        Q(2, 'Write the missing number in each box.', P('a', '☐ + (−4) = 3', '☐ =', 1), P('b', '−8 − ☐ = −3', '☐ =', 1)),
        Q(3, 'The table shows the lowest temperature in four cities on one night in January.',
          P('a', 'Work out the difference between the highest and the lowest of these temperatures.', 'Answer:', 1, unit='degrees', lines=1),
          P('b', 'How many degrees warmer was Seoul than Harbin?', 'Answer:', 1, unit='degrees', lines=1),
          table={'head': ['City', 'Moscow', 'Hà Nội', 'Seoul', 'Harbin'], 'rows': [['Temperature (°C)', '−12', '9', '−5', '−21']]}),
        H(30, 'Kim says, “When you subtract a negative number from a negative number, the answer is always negative.”\nGive an example to show that Kim is wrong. Explain how your example shows this.', P(None, None, None, 2, lines=3)),
    ]),
    S(U, 1, [
        Q(4, 'Work out.', P('a', '6 × (−7)', '=', 1), P('b', '−8 × 9', '=', 1), P('c', '−54 ÷ 6', '=', 1), P('d', '−3 × 4 × 5', '=', 1)),
        Q(5, 'Write the missing number in each box.', P('a', '7 × ☐ = −63', '☐ =', 1), P('b', '☐ ÷ 5 = −8', '☐ =', 1)),
        Q(6, 'Work out 4 × (2 − 9) + 10. Show your working.', P(None, None, 'Answer:', 2, lines=2)),
        H(60, 'A submarine is at −35 m (35 m below the surface of the sea). It goes down 12 m every minute for 5 minutes. Then it goes up the same number of metres every minute for 4 minutes. It ends at −15 m.\nHow many metres does it go up each minute? Show your working.', P(None, None, 'Answer:', 2, unit='m', lines=3)),
    ]),
    S(U, 2, [
        Q(7, None, P('a', 'Write down the first five multiples of 12.', 'Answer:', 1), P('b', 'Find the lowest common multiple (LCM) of 12 and 15.', 'LCM =', 1, lines=1),
          P('c', 'Find the LCM of 4, 6 and 9.', 'LCM =', 1, lines=1)),
        Q(8, 'Lan goes swimming every 4 days. Huy goes swimming every 10 days. They both go swimming on 1 March.\nOn what date do they next both go swimming?', P(None, None, 'Answer:', 2, lines=2)),
        H(80, 'Cups are sold in packs of 6. Plates are sold in packs of 8. Mai wants exactly the same number of cups and plates.\nWhat is the smallest number of packs of cups and of plates she can buy? Show how you found your answer.', P(None, None, ['Packs of cups:', 'Packs of plates:'], 2, lines=3)),
    ]),
    S(U, 3, [
        Q(9, None, P('a', 'Write down all the factors of 36.', 'Answer:', 1), P('b', 'Find the highest common factor (HCF) of 36 and 48.', 'HCF =', 1, lines=1),
          P('c', 'Find the HCF of 18, 27 and 45.', 'HCF =', 1, lines=1)),
        Q(10, 'Draw a ring around the pair of numbers that has a highest common factor of 1.', P(ring=['12 and 20', '15 and 28', '9 and 21', '14 and 35'], m=1)),
        H(100, 'A florist has 42 roses and 56 lilies. She makes identical bunches of flowers with none left over. She makes as many bunches as possible.',
          P('a', 'How many bunches does she make?', 'Answer:', 1, lines=2), P('b', 'How many roses and how many lilies are in each bunch?', ['Roses:', 'Lilies:'], 2, lines=1)),
    ]),
    S(U, 4, [
        Q(11, 'Put a tick in the correct box for each statement. Use the tests for divisibility.', P(tf=['2520 is divisible by 4.', '2520 is divisible by 8.', '2520 is divisible by 9.', '2520 is divisible by 25.'], m=2)),
        Q(12, 'Draw a ring around each number that is divisible by 6.', P(ring=['314', '522', '735', '1038', '2046'], ringAll=True, m=2)),
        Q(13, 'The three-digit number 7☐2 is divisible by 9. Find the two possible digits that could go in the box.', P(None, None, 'Answer:', 2, lines=2)),
        H(130, 'The three-digit number 56☐ is divisible by 3 and also by 4.\nFind the missing digit. Explain how you know it is the only possible digit.', P(None, None, 'Answer:', 2, lines=3)),
    ]),
    S(U, 5, [
        Q(14, 'Write down the value of', P('a', '14²', '=', 1), P('b', '√225', '=', 1), P('c', '∛125', '=', 1), P('d', '3³', '=', 1)),
        Q(15, 'Work out.', P('a', '√81 + ∛8', '=', 1), P('b', '√144 ÷ ∛27', '=', 1),
          P('c', '√90 lies between two consecutive whole numbers. Write down these two whole numbers.', ['Between', 'and'], 1)),
        Q(16, 'A square classroom floor has an area of 256 m². Find the length of one side of the floor.', P(None, None, 'Answer:', 1, unit='m')),
        H(160, 'A square has the same area as a rectangle that is 9 cm long and 16 cm wide.\nFind the perimeter of the square. Show your working.', P(None, None, 'Answer:', 2, unit='cm', lines=3)),
    ]),
]}
k1 = {'1': {'a': K('5'), 'b': K('−7'), 'c': K('−10'), 'd': K('−5')},
      '2': {'a': K('7'), 'b': K('−5', '−8 − (−5) = −8 + 5 = −3')},
      '3': {'a': K('30', '9 − (−21)'), 'b': K('16', '−5 − (−21)')},
      '30': {'': K('e.g. −2 − (−5) = 3, and 3 is positive', 'B1 a correct example with a negative minus a negative; B1 states the answer is positive (or zero), so Kim is wrong')},
      '4': {'a': K('−42'), 'b': K('−72'), 'c': K('−9'), 'd': K('−60')},
      '5': {'a': K('−9'), 'b': K('−40')},
      '6': {'': K('−18', '2 − 9 = −7; 4 × (−7) = −28; −28 + 10 = −18. M1 for −28')},
      '60': {'': K('20', '−35 − 12 × 5 = −95; from −95 up to −15 is 80 m; 80 ÷ 4 = 20. M1 for −95 (or 80) seen')},
      '7': {'a': K('12, 24, 36, 48, 60'), 'b': K('60'), 'c': K('36')},
      '8': {'': K('21 March', 'LCM of 4 and 10 is 20 days. M1 for 20')},
      '80': {'': K('4 packs of cups and 3 packs of plates (24 of each)', 'M1 for LCM of 6 and 8 = 24; A1 for both numbers of packs')},
      '9': {'a': K('1, 2, 3, 4, 6, 9, 12, 18, 36', 'all nine and no others'), 'b': K('12'), 'c': K('9')},
      '10': {'': K('Ringed: 15 and 28')},
      '100': {'a': K('14', 'HCF of 42 and 56'), 'b': K('3 roses and 4 lilies', '42 ÷ 14 and 56 ÷ 14. 1 mark each')},
      '11': {'': K('True, True, True, False', '20 ÷ 4 = 5; 520 ÷ 8 = 65; digit sum 9; 20 is not 00, 25, 50 or 75. 2 marks for all four; 1 mark for three correct')},
      '12': {'': K('522, 1038, 2046', 'even and digit sum divisible by 3. 2 marks for all three and no others; 1 mark for two correct and none wrong')},
      '13': {'': K('0 or 9', '7 + ☐ + 2 must be 9 or 18. 1 mark each')},
      '130': {'': K('4', 'For 4: the last two digits 6☐ must be 60, 64 or 68. For 3: 5 + 6 + ☐ must be a multiple of 3, so ☐ = 1, 4 or 7. Only 4 is in both. B1 for 4; B1 for the reason using both tests')},
      '14': {'a': K('196'), 'b': K('15'), 'c': K('5'), 'd': K('27')},
      '15': {'a': K('11', '9 + 2'), 'b': K('4', '12 ÷ 3'), 'c': K('9 and 10', '81 < 90 < 100')},
      '16': {'': K('16')},
      '160': {'': K('48', 'Area = 9 × 16 = 144 cm²; side = √144 = 12 cm; perimeter = 4 × 12. M1 for 144 and 12 seen')}}

# ---------------- Unit 2 Expressions, formulae and equations ----------------
U = 'stage17-unit02'
R = range(1, 30); assert all(2 * x % 2 == 0 for x in R) and any((x + 2) % 2 for x in R) and any((x + 1) % 2 for x in R) and all((2 * x + 1) % 2 for x in R)
for x in R:   # every expression key checked against its words or its simplified form
    assert 6 * x + 3 * x == 9 * x and 8 * x - x == 7 * x
    a, b = x, x + 3; assert 4 * a + 5 * b - a + 2 * b == 3 * a + 7 * b and 9 + 2 * x - 4 + 5 * x == 7 * x + 5
    assert 2 * x + (x + 4) + (3 * x - 1) == 6 * x + 3 and (3 * x + 2 + x + 5) + (x + 5 + 2 * x - 1) == 7 * x + 11
    assert 7 * (x + 2) == 7 * x + 14 and 6 * (2 * x - 1) == 12 * x - 6 and 5 * (4 + 3 * x) == 20 + 15 * x
    assert 7 * (x + 3) + 2 * (6 * x - 1) == 19 * x + 19 and 5 * (3 * x + 2) == 15 * x + 10 and 4 * (2 * x - 3) == 8 * x - 12
    assert 3 * (2 * x + 4) - 2 * (x + 1) == 4 * x + 10 == 2 * (2 * x + 5)
a, b = 5, 3; assert (4 * a + b, 2 * a - 3 * b, a * b + 7) == (23, 1, 22)
assert 12 * 6 + 10 == 82 and (130 - 10) / 12 == 10
assert (50 - 6) / 4 == 11 and all(4 * n + 6 != 75 for n in range(100))
assert (31 - 14, 63 // 7, (43 - 8) / 5, 6 * 4) == (17, 9, 7, 24) and (49 - 7) / 6 == 7
x = 9; assert x + (2 * x + 3) + (x + 5) == 44 and (2 * x + 3, x + 5) == (21, 14)
assert -3 > -8 and -7 < 1 and list(range(-4, 1)) == [-4, -3, -2, -1, 0]
assert min(range(-2, 3)) == -2 and max(v * v for v in range(-2, 3)) == 4
u2 = {'unit': U, 'title': 'Expressions, Formulae and Equations', 'minutes': 55, 'calculator': False, 'sections': [
    S(U, 0, [
        Q(1, 'Write an expression for each of these.', P('a', '6 less than k', 'Answer:', 1), P('b', 'y multiplied by 7, then 2 added', 'Answer:', 1),
          P('c', 'Subtract 1 from w, then double the result.', 'Answer:', 1)),
        Q(2, 'A bus ticket costs b thousand dong. A taxi ride costs 45 thousand dong more than a bus ticket.',
          P('a', 'Write an expression for the cost of the taxi ride.', 'Answer:', 1, unit='thousand dong'),
          P('b', 'Hương pays for one bus ticket with a 200 thousand dong note. Write an expression for her change.', 'Answer:', 1, unit='thousand dong')),
        Q(3, 'Draw a ring around the expression that means “5 less than double x”.', P(ring=['5 − 2x', '2x − 5', '2(x − 5)', 'x² − 5'], m=1)),
        H(30, 'x is a whole number. Draw a ring around the expression that is always an even number. Explain how you know.',
          P(None, None, None, 2, ring=['x + 2', '2x', 'x + 1', '2x + 1'], lines=2)),
    ]),
    S(U, 1, [
        Q(4, 'a = 5 and b = 3. Work out the value of', P('a', '4a + b', '=', 1), P('b', '2a − 3b', '=', 1), P('c', 'ab + 7', '=', 1)),
        Q(5, 'A taxi company uses the formula F = 12d + 10, where F is the fare in thousand dong and d is the distance in km.',
          P('a', 'Work out F when d = 6.', 'F =', 1, lines=1), P('b', 'A fare is 130 thousand dong. Find the distance d.', 'd =', 1, unit='km', lines=1)),
        Q(6, 'Each table in a school canteen seats 8 students. Write a formula for the number of seats S when there are t tables.', P(None, None, 'S =', 1)),
        H(60, 'A pattern is made from tiles. The formula T = 4n + 6 gives the number of tiles T in pattern number n.',
          P('a', 'Which pattern number uses exactly 50 tiles?', 'n =', 1, lines=2), P('b', 'Can a pattern use exactly 75 tiles? Explain your answer.', None, 2, lines=2)),
    ]),
    S(U, 2, [
        Q(7, 'Simplify.', P('a', '6m + 3m', '=', 1), P('b', '8k − k', '=', 1), P('c', '4a + 5b − a + 2b', '=', 1), P('d', '9 + 2y − 4 + 5y', '=', 1)),
        Q(8, 'The sides of this triangle are 2x cm, (x + 4) cm and (3x − 1) cm. Write an expression for its perimeter. Simplify your answer.',
          P(None, None, 'Perimeter =', 2, unit='cm', lines=2), fig={'kind': 'shape', 'pts': [[0, 0], [8, 0], [3, 4]], 's': ['2x', 'x + 4', '3x − 1']}),
        Q(9, 'Put a tick in the correct box for each statement.', P(tf=['5p + 2q simplifies to 7pq', '3y + y = 4y', 'x² + x² = 2x²', '6n − 6 = n'], m=2)),
        H(90, 'In a brick wall, each brick is the sum of the two bricks under it. The bottom row is 3x + 2, x + 5 and 2x − 1.\nFind an expression for the top brick. Simplify your answer.',
          P(None, None, 'Top brick =', 2, lines=3)),
    ]),
    S(U, 3, [
        Q(10, 'Expand.', P('a', '7(x + 2)', '=', 1), P('b', '6(2y − 1)', '=', 1), P('c', '5(4 + 3k)', '=', 1)),
        Q(11, 'Expand and simplify 7(m + 3) + 2(6m − 1).', P(None, None, 'Answer:', 2, lines=2)),
        Q(12, 'Write the missing term in each box.', P('a', '☐(3n + 2) = 15n + 10', '☐ =', 1), P('b', '4(☐ − 3) = 8x − 12', '☐ =', 1)),
        H(120, 'Show that 3(2x + 4) − 2(x + 1) = 2(2x + 5).', P(None, None, None, 2, lines=4)),
    ]),
    S(U, 4, [
        Q(13, 'Solve these equations.', P('a', 'x + 14 = 31', 'x =', 1), P('b', '7y = 63', 'y =', 1), P('c', '5a + 8 = 43', 'a =', 2, lines=2), P('d', 'm/4 = 6', 'm =', 1)),
        Q(14, '6 identical pens and an eraser cost 49 thousand dong in total. The eraser costs 7 thousand dong. Let p be the cost of one pen in thousand dong.',
          P('a', 'Write an equation in p.', None, 1, lines=1), P('b', 'Solve your equation to find the cost of one pen.', 'p =', 2, lines=2)),
        H(140, 'Bảo has x stickers. Chi has 3 more than twice as many stickers as Bảo. Dũng has 5 more stickers than Bảo. Altogether they have 44 stickers.\nForm and solve an equation to find how many stickers each person has.',
          P(None, None, ['Bảo:', 'Chi:', 'Dũng:'], 3, lines=4)),
    ]),
    S(U, 5, [
        Q(15, 'Write < or > in each box.', P('a', '−3 ☐ −8', None, 1), P('b', '−7 ☐ 1', None, 1)),
        Q(16, 'Write an inequality for each of these.', P('a', 'The number line shows the values of x.', 'Answer:', 1, fig={'kind': 'ineq', 'min': -3, 'max': 5, 'a': 2, 'dir': 'left'}),
          P('b', 'To go on a ride you must be at least 130 cm tall. Use h for a person’s height in cm.', 'Answer:', 1)),
        Q(17, 'x is an integer and −4 ≤ x < 1. List all the possible values of x.', P(None, None, 'Answer:', 1)),
        Q(18, 'Show x ≥ −2 on the number line.', P(None, None, None, 1, fig={'kind': 'numline', 'min': -5, 'max': 5, 'step': 1})),
        H(180, 'x is an integer. x ≥ −2 and x < 3.', P('a', 'Write down the smallest possible value of x.', 'x =', 1),
          P('b', 'Find the largest possible value of x². Explain your answer.', 'Answer:', 2, lines=2)),
    ]),
]}
k2 = {'1': {'a': K('k − 6'), 'b': K('7y + 2'), 'c': K('2(w − 1) or 2w − 2')},
      '2': {'a': K('b + 45'), 'b': K('200 − b')},
      '3': {'': K('Ringed: 2x − 5')},
      '30': {'': K('2x is ringed: 2 times any whole number is even', 'B1 2x; B1 reason (e.g. x + 2 and x + 1 depend on x; 2x + 1 is always odd)')},
      '4': {'a': K('23'), 'b': K('1', '10 − 9'), 'c': K('22', '15 + 7')},
      '5': {'a': K('F = 82', '12 × 6 + 10'), 'b': K('d = 10', '12d = 120')},
      '6': {'': K('S = 8t')},
      '60': {'a': K('n = 11', '4n = 44'), 'b': K('No: 4n + 6 is always even (or 4n = 69 has no whole-number answer)', 'B1 no; B1 correct reason')},
      '7': {'a': K('9m'), 'b': K('7k'), 'c': K('3a + 7b'), 'd': K('7y + 5')},
      '8': {'': K('6x + 3', 'M1 for 2x + x + 4 + 3x − 1 seen')},
      '9': {'': K('False, True, True, False', '2 marks for all four; 1 mark for three correct')},
      '90': {'': K('7x + 11', 'middle bricks 4x + 7 and 3x + 4. M1 for both middle bricks')},
      '10': {'a': K('7x + 14'), 'b': K('12y − 6'), 'c': K('20 + 15k (or 15k + 20)')},
      '11': {'': K('19m + 19', '7m + 21 + 12m − 2. M1 for both brackets expanded correctly')},
      '12': {'a': K('5'), 'b': K('2x')},
      '120': {'': K('3(2x + 4) − 2(x + 1) = 6x + 12 − 2x − 2 = 4x + 10, and 2(2x + 5) = 4x + 10, so both sides are equal', 'M1 for 6x + 12 − 2x − 2 (sign of −2 correct); A1 for 4x + 10 shown for both sides')},
      '13': {'a': K('x = 17'), 'b': K('y = 9'), 'c': K('a = 7', 'M1 for 5a = 35'), 'd': K('m = 24')},
      '14': {'a': K('6p + 7 = 49'), 'b': K('p = 7', 'M1 for 6p = 42')},
      '140': {'': K('Bảo 9, Chi 21, Dũng 14', 'x + (2x + 3) + (x + 5) = 44 B1; 4x + 8 = 44 so x = 9 M1; all three A1')},
      '15': {'a': K('>'), 'b': K('<')},
      '16': {'a': K('x < 2'), 'b': K('h ≥ 130')},
      '17': {'': K('−4, −3, −2, −1, 0', 'all five and no others')},
      '18': {'': K('Filled circle at −2, line or arrow to the right')},
      '180': {'a': K('x = −2'), 'b': K('4', 'x can be −2, −1, 0, 1, 2; (−2)² = 2² = 4 is the largest. B1 for 4; B1 for checking −2 as well as 2 (x = 3 is not allowed)')}}

# ---------------- Unit 3 Place value and rounding ----------------
U = 'stage17-unit03'
assert (D('3.6') * 10, D('0.58') * 100, D(47) / 100, D('2.9') / 10) == (36, 58, D('0.47'), D('0.29'))
assert (D('0.073') * 1000, D(5) / 1000, D('6.1') * 10**2, D(820) / 10**3) == (73, D('0.005'), 610, D('0.82'))
assert D('0.9') * 1000 == 900 and D(35) / 100 == D('0.35') and D('0.06') * 10 == D('0.6') and 10**4 == 10000
assert D('3.7') * 100 == 370 and D(2450) / 1000 == D('2.45') and D('0.8') * 1000 == 800 and D(45) / 100 == D('0.45') and D('7.05') / 10 == D('0.705')
assert D(560) == D('5.6') * 100 and D('0.4') * 10**3 == 400 and D(56) / 10**2 == D('0.56') and D('3.2') / 100 != D('0.32')
assert D('2.7') / 100 * 1000 * 10 == 270
assert [round(6284, -k) for k in (1, 2, 3)] == [6280, 6300, 6000]
assert [rnd(*t) for t in (('8.36', 1), ('15.049', 2), ('0.7352', 3), ('4.97', 1))] == [D('8.4'), D('15.05'), D('0.735'), D('5.0')]
assert rnd('2.847', 0) == 3 and rnd('2.847', 2) == D('2.85') and rnd('5.08', 1) == D('5.1') and rnd('0.6667', 2) == D('0.67')
assert [v for v in ('7.25', '7.34', '7.351', '7.29', '7.205') if rnd(v, 1) == D('7.3')] == ['7.25', '7.34', '7.29']
assert 6 * 3 == 18 and all(rnd(f'1.5{d}', 1) == D('1.6') for d in '56789') and rnd('1.54', 1) != D('1.6')
assert all(int(D(v).quantize(D('1E2'), 'ROUND_HALF_UP')) == 3500 for v in (3450, 3549)) and int(D(3449).quantize(D('1E2'), 'ROUND_HALF_UP')) == 3400 and int(D(3550).quantize(D('1E2'), 'ROUND_HALF_UP')) == 3600
u3 = {'unit': U, 'title': 'Place Value and Rounding', 'minutes': 45, 'calculator': False, 'sections': [
    S(U, 0, [
        Q(1, 'Work these out.', P('a', '3.6 × 10', '=', 1), P('b', '0.58 × 100', '=', 1), P('c', '47 ÷ 100', '=', 1), P('d', '2.9 ÷ 10', '=', 1)),
        Q(2, 'Work these out.', P('a', '0.073 × 1000', '=', 1), P('b', '5 ÷ 1000', '=', 1), P('c', '6.1 × 10²', '=', 1), P('d', '820 ÷ 10³', '=', 1)),
        Q(3, 'Write the missing number in each box.', P('a', '0.9 × ☐ = 900', '☐ =', 1), P('b', '35 ÷ ☐ = 0.35', '☐ =', 1), P('c', '☐ × 10 = 0.6', '☐ =', 1)),
        Q(4, 'Write 10 000 as a power of 10.', P(None, None, 'Answer:', 1)),
        Q(5, '1 m = 100 cm, 1 kg = 1000 g and 1 litre = 1000 ml. Change', P('a', '3.7 m into centimetres', 'Answer:', 1, unit='cm'),
          P('b', '2450 g into kilograms', 'Answer:', 1, unit='kg'), P('c', '0.8 litres into millilitres', 'Answer:', 1, unit='ml')),
        Q(6, 'A packet of 100 identical stickers has a mass of 45 g. Find the mass of one sticker.', P(None, None, 'Answer:', 1, unit='g')),
        Q(7, 'Nam says, “To divide by 10 you cross out a zero, so 7.05 ÷ 10 = 7.5.”\nExplain why Nam is wrong and write the correct answer.', P(None, None, 'Correct answer:', 2, lines=2)),
        Q(8, 'Put a tick in the correct box for each statement.', P(tf=['Multiplying by 1000 and then dividing by 10 is the same as multiplying by 100.', '0.4 × 10³ = 400', '56 ÷ 10² = 0.56', '3.2 ÷ 100 = 0.32'], m=2)),
        H(80, 'A pile of 100 identical cards is 2.7 cm high. 1 cm = 10 mm.\nHow high, in millimetres, is a pile of 1000 of these cards? Show your working.', P(None, None, 'Answer:', 2, unit='mm', lines=3)),
    ]),
    S(U, 1, [
        Q(9, 'Round 6284 to the nearest', P('a', '10', '=', 1), P('b', '100', '=', 1), P('c', '1000', '=', 1)),
        Q(10, 'Round each number to the number of decimal places (d.p.) given.', P('a', '8.36 (1 d.p.)', '=', 1), P('b', '15.049 (2 d.p.)', '=', 1),
          P('c', '0.7352 (3 d.p.)', '=', 1), P('d', '4.97 (1 d.p.)', '=', 1)),
        Q(11, 'A melon has a mass of 2.847 kg. Round its mass', P('a', 'to the nearest kilogram', 'Answer:', 1, unit='kg'), P('b', 'to 2 decimal places', 'Answer:', 1, unit='kg')),
        Q(12, 'Draw a ring around each number that rounds to 7.3, correct to 1 decimal place.', P(ring=['7.25', '7.34', '7.351', '7.29', '7.205'], ringAll=True, m=2)),
        Q(13, 'Tuấn rounds 5.08 to 1 decimal place. He writes 5.8. Explain his mistake and write the correct answer.', P(None, None, 'Correct answer:', 1, lines=2)),
        Q(14, 'Round each number to the nearest whole number to estimate 5.8 × 3.2.', P(None, None, 'Estimate =', 1, lines=1)),
        Q(15, 'Mai’s height is 1.6 m, correct to 1 decimal place. Her real height is less than 1.6 m. Write down a possible height for Mai with 2 decimal places.', P(None, None, 'Answer:', 1, unit='m')),
        Q(16, '2 ÷ 3 = 0.6666… Write this number correct to 2 decimal places.', P(None, None, 'Answer:', 1)),
        H(160, 'A whole number rounds to 3500 to the nearest 100.\nWrite down the smallest and the largest number it could be. Explain your answer.', P(None, None, ['Smallest =', 'Largest ='], 2, lines=2)),
    ]),
]}
k3 = {'1': {'a': K('36'), 'b': K('58'), 'c': K('0.47'), 'd': K('0.29')},
      '2': {'a': K('73'), 'b': K('0.005'), 'c': K('610'), 'd': K('0.82')},
      '3': {'a': K('1000'), 'b': K('100'), 'c': K('0.06')},
      '4': {'': K('10⁴')},
      '5': {'a': K('370'), 'b': K('2.45'), 'c': K('800')},
      '6': {'': K('0.45', '45 ÷ 100')},
      '7': {'': K('0.705', 'B1: dividing by 10 moves every digit one place to the right (the 0 in 7.05 is a place holder); B1: 0.705')},
      '8': {'': K('True, True, True, False', '3.2 ÷ 100 = 0.032. 2 marks for all four; 1 mark for three correct')},
      '80': {'': K('270', 'one card 0.027 cm; 1000 cards 27 cm = 270 mm (or 2.7 × 10 = 27 cm). M1 for 27 cm')},
      '9': {'a': K('6280'), 'b': K('6300'), 'c': K('6000')},
      '10': {'a': K('8.4'), 'b': K('15.05'), 'c': K('0.735'), 'd': K('5.0', 'the 0 must be shown')},
      '11': {'a': K('3'), 'b': K('2.85')},
      '12': {'': K('7.25, 7.34, 7.29', '2 marks for all three and no others; 1 mark for two correct and none wrong')},
      '13': {'': K('5.1', 'He used the wrong digit: the tenths digit is 0 and the next digit 8 rounds it up to 5.1')},
      '14': {'': K('18', '6 × 3')},
      '15': {'': K('Any of 1.55, 1.56, 1.57, 1.58, 1.59')},
      '16': {'': K('0.67')},
      '160': {'': K('Smallest 3450, largest 3549', '3450 is the first number that rounds up to 3500; 3550 would round to 3600. 1 mark each')}}

# ---------------- Unit 4 Decimals ----------------
U = 'stage17-unit04'
assert D('6.09') < D('6.9') and D('0.60') == D('0.6') and D('-3.6') < D('-3.06')
assert sorted(['4.5', '4.05', '4.505', '4.55', '4.055'], key=D) == ['4.05', '4.055', '4.5', '4.505', '4.55'] and D('2.3') < D('2.305') < D('2.31')
cands = [D(f'{a}.{b}{c}') for a, b, c in itertools.permutations('409')]; assert min(cands, key=lambda v: abs(v - 5)) == D('4.90')
assert (D('4.6') + D('3.82'), 12 - D('4.35'), D('7.25') - D('3.9'), D('-3.5') + D('1.2')) == (D('8.42'), D('7.65'), D('3.35'), D('-2.3'))
assert D('1.25') + D('0.6') + D('2.4') == D('4.25') and 5 - D('4.25') == D('0.75') and D('5.45') + D('2.7') == D('8.15') and D('15.4') / 2 - D('4.95') == D('2.75')
assert (D('0.7') * 6, D('3.4') * 5, D('0.4') * D('0.3'), D('2.15') * 4) == (D('4.2'), 17, D('0.12'), D('8.6')) and 26 * 34 == 884
assert (D('2.6') * 34, D('2.6') * D('3.4'), D('0.26') * D('3.4')) == (D('88.4'), D('8.84'), D('0.884')) and 7 * D('0.85') == D('5.95') and D('6.5') * D('4.2') == D('27.3')
assert (D('8.4') / 4, D('0.56') / 7, D('13.5') / 5, D('7.4') / 4, D('2.7') / 6) == (D('2.1'), D('0.08'), D('2.7'), D('1.85'), D('0.45'))
assert [s for s in ('0.9 ÷ 3', '2.4 ÷ 6', '1.5 ÷ 5', '2.1 ÷ 7', '0.6 ÷ 3') if D(s.split(' ÷ ')[0]) / int(s.split(' ÷ ')[1]) == D('0.3')] == ['0.9 ÷ 3', '1.5 ÷ 5', '2.1 ÷ 7']
assert D('7.2') / 8 - D('0.15') == D('0.75')
assert D('0.25') * 4 * D('7.3') == D('7.3') and 10 * D('4.5') - D('4.5') == 9 * D('4.5') == D('40.5') and 2 * 6 - D('0.01') * 6 == D('11.94') == D('1.99') * 6 and D('0.03') * 400 == 12
assert (D('5.6') + D('4.4')) * D('3.7') == D('5.6') * D('3.7') + D('4.4') * D('3.7') == 37 and D('14.4') / 4 / 10 == D('0.36') == D('14.4') / 40
assert 50 * D('0.75') - D('0.75') == 49 * D('0.75') == D('36.75')
u4 = {'unit': U, 'title': 'Decimals', 'minutes': 50, 'calculator': False, 'sections': [
    S(U, 0, [
        Q(1, 'Write <, > or = in each box.', P('a', '6.09 ☐ 6.9', None, 1), P('b', '0.60 ☐ 0.6', None, 1), P('c', '−3.6 ☐ −3.06', None, 1)),
        Q(2, 'Write these numbers in order of size, smallest first.\n4.5    4.05    4.505    4.55    4.055', P(None, None, 'Answer:', 2, lines=1)),
        Q(3, 'Write down a number that is bigger than 2.3 and smaller than 2.31.', P(None, None, 'Answer:', 1)),
        H(30, 'Use each of the digits 4, 0 and 9 once to make a number with one digit before the decimal point and two digits after it, like ☐.☐☐\nMake the number that is as close to 5 as possible. Explain how you know it is the closest.', P(None, None, 'Answer:', 2, lines=3)),
    ]),
    S(U, 1, [
        Q(4, 'Work out.', P('a', '4.6 + 3.82', '=', 1), P('b', '12 − 4.35', '=', 1), P('c', '7.25 − 3.9', '=', 1), P('d', '−3.5 + 1.2', '=', 1)),
        Q(5, 'At the market, Hoa buys 1.25 kg of rice, 0.6 kg of beans and 2.4 kg of potatoes.', P('a', 'Work out the total mass of her shopping.', 'Answer:', 1, unit='kg', lines=1),
          P('b', 'Her bag can hold 5 kg. How much more mass can it hold?', 'Answer:', 1, unit='kg', lines=1)),
        Q(6, 'Write the missing number in the box.\n☐ − 2.7 = 5.45', P(None, None, '☐ =', 1, lines=1)),
        H(60, 'The perimeter of a rectangle is 15.4 cm. Its length is 4.95 cm.\nFind its width. Show your working.', P(None, None, 'Width =', 2, unit='cm', lines=3)),
    ]),
    S(U, 2, [
        Q(7, 'Work out.', P('a', '0.7 × 6', '=', 1), P('b', '3.4 × 5', '=', 1), P('c', '0.4 × 0.3', '=', 1), P('d', '2.15 × 4', '=', 1)),
        Q(8, '26 × 34 = 884\nUse this fact to write down the value of', P('a', '2.6 × 34', '=', 1), P('b', '2.6 × 3.4', '=', 1), P('c', '0.26 × 3.4', '=', 1)),
        Q(9, 'A teacher cuts 7 pieces of string. Each piece is 0.85 m long. What is the total length of string?', P(None, None, 'Answer:', 1, unit='m', lines=1)),
        H(90, 'A rectangular vegetable garden is 6.5 m long and 4.2 m wide.\nWork out its area. Show your working.', P(None, None, 'Area =', 2, unit='m²', lines=3)),
    ]),
    S(U, 3, [
        Q(10, 'Work out.', P('a', '8.4 ÷ 4', '=', 1), P('b', '0.56 ÷ 7', '=', 1), P('c', '13.5 ÷ 5', '=', 1), P('d', '7.4 ÷ 4', '=', 1, lines=1)),
        Q(11, 'A plank of wood 2.7 m long is cut into 6 equal pieces. How long is each piece?', P(None, None, 'Answer:', 1, unit='m', lines=1)),
        Q(12, 'Draw a ring around each division that has the answer 0.3.', P(ring=['0.9 ÷ 3', '2.4 ÷ 6', '1.5 ÷ 5', '2.1 ÷ 7', '0.6 ÷ 3'], ringAll=True, m=2)),
        H(120, 'Mr Long pours 7.2 litres of water equally into 8 bottles. Then he pours 0.15 litres out of each bottle.\nHow much water is now in each bottle? Show your working.', P(None, None, 'Answer:', 2, unit='litres', lines=3)),
    ]),
    S(U, 4, [
        Q(13, 'Use a quick method to work these out.', P('a', '0.25 × 4 × 7.3', '=', 1), P('b', '9 × 4.5', '=', 1), P('c', '1.99 × 6', '=', 1), P('d', '0.03 × 400', '=', 1)),
        Q(14, 'Work out 5.6 × 3.7 + 4.4 × 3.7 without working out 5.6 × 3.7. Show your method.', P(None, None, 'Answer:', 2, lines=2)),
        Q(15, 'Work out 14.4 ÷ 40 by dividing by 4 and then by 10.', P(None, None, 'Answer:', 1, lines=1)),
        H(150, 'A shop has 49 bags of sugar. Each bag has a mass of 0.75 kg.\nUse a quick method to find the total mass of the sugar. Show your method.', P(None, None, 'Answer:', 2, unit='kg', lines=3)),
    ]),
]}
k4 = {'1': {'a': K('<'), 'b': K('='), 'c': K('<')},
      '2': {'': K('4.05, 4.055, 4.5, 4.505, 4.55', '1 mark for one pair the wrong way round')},
      '3': {'': K('Any number between them, e.g. 2.305')},
      '30': {'': K('4.90 (4.9)', 'it is 0.1 below 5; the next closest, 4.09, is 0.91 below 5 and the numbers starting with 9 or 0 are more than 4 away. B1 for 4.90; B1 for a comparison with another number')},
      '4': {'a': K('8.42'), 'b': K('7.65'), 'c': K('3.35'), 'd': K('−2.3')},
      '5': {'a': K('4.25'), 'b': K('0.75')},
      '6': {'': K('8.15', '5.45 + 2.7')},
      '60': {'': K('2.75', '15.4 ÷ 2 = 7.7; 7.7 − 4.95 = 2.75. M1 for 7.7 (or 15.4 − 9.9 = 5.5)')},
      '7': {'a': K('4.2'), 'b': K('17 (or 17.0)'), 'c': K('0.12'), 'd': K('8.6')},
      '8': {'a': K('88.4'), 'b': K('8.84'), 'c': K('0.884')},
      '9': {'': K('5.95')},
      '90': {'': K('27.3', '6.5 × 4.2 = 65 × 42 ÷ 100 = 2730 ÷ 100 (or 6 × 4.2 + 0.5 × 4.2 = 25.2 + 2.1). M1 for a correct method')},
      '10': {'a': K('2.1'), 'b': K('0.08'), 'c': K('2.7'), 'd': K('1.85')},
      '11': {'': K('0.45')},
      '12': {'': K('0.9 ÷ 3, 1.5 ÷ 5, 2.1 ÷ 7', '2 marks for all three and no others; 1 mark for two correct and none wrong')},
      '120': {'': K('0.75', '7.2 ÷ 8 = 0.9; 0.9 − 0.15 = 0.75. M1 for 0.9')},
      '13': {'a': K('7.3', '0.25 × 4 = 1'), 'b': K('40.5', '45 − 4.5'), 'c': K('11.94', '12 − 0.06'), 'd': K('12', '3 × 4')},
      '14': {'': K('37', '(5.6 + 4.4) × 3.7 = 10 × 3.7. M1 for 10 × 3.7')},
      '15': {'': K('0.36', '14.4 ÷ 4 = 3.6')},
      '150': {'': K('36.75', '50 × 0.75 − 0.75 = 37.5 − 0.75 (or 49 × 3 ÷ 4). M1 for a correct quick method')}}

# ---------------- Unit 5 Angles and constructions ----------------
U = 'stage17-unit05'
assert 360 - 140 - 75 == 145 and (360 - 90 - 110) / 2 == 80 and 360 - 95 - 70 - 120 == 75
assert [sum(s) == 360 for s in ((90, 90, 90, 90), (120, 60, 120, 60), (80, 95, 100, 75), (150, 30, 100, 90))] == [True, True, False, False]
assert 360 / 5 == 72 and (360 - 60 - 140) / 2 == 80 and 360 - 230 == 130 and (360 - 60) / 6 == 50 and 3 * 50 == 150
assert 180 - 125 == 55 and 180 - 48 - 67 == 65 and 180 - 62 - 45 == 73 and max(62, 73, 45) < 90 and (180 - 36) / 2 == 72 and 50 + 60 + 80 == 190
assert (180 - 70 + 30) / 2 == 70 and 70 - 30 == 40 and 70 + 40 + 70 == 180
assert 180 - 64 == 116
assert D(9) / 2 == D('4.5') and D(7) / 2 == D('3.5')
u5 = {'unit': U, 'title': 'Angles and Constructions', 'minutes': 50, 'calculator': False, 'sections': [
    S(U, 0, [
        Q(1, 'Three angles meet at a point. Work out the size of angle a.', P(None, None, 'a =', 1, unit='°', lines=1), fig={'kind': 'anglept', 'angles': [140, 75, 145], 'start': 20, 'labels': ['140°', '75°', 'a']}),
        Q(2, 'Four angles meet at a point. The two angles marked b are equal. Work out the size of angle b.', P(None, None, 'b =', 2, unit='°', lines=2),
          fig={'kind': 'anglept', 'angles': [90, 110, 80, 80], 'start': 0, 'labels': ['90°', '110°', 'b', 'b']}),
        Q(3, 'Work out the size of angle c in this quadrilateral.', P(None, None, 'c =', 1, unit='°', lines=1), fig={'kind': 'shape', 'pts': [[0, 0], [7, 0], [6, 4], [1, 4.5]], 'ang': ['95°', '70°', '120°', 'c']}),
        Q(4, 'Put a tick in the correct box for each statement.', P(tf=['90°, 90°, 90°, 90° could be the angles of a quadrilateral.', '120°, 60°, 120°, 60° could be the angles of a quadrilateral.', '80°, 95°, 100°, 75° could be the angles of a quadrilateral.', '150°, 30°, 100°, 90° could be the angles of a quadrilateral.'], m=2)),
        Q(5, 'A ceiling fan has 5 identical blades that are equally spaced around its centre. Work out the angle between two blades that are next to each other.', P(None, None, 'Answer:', 1, unit='°', lines=1)),
        Q(6, 'This kite has angles of 60° and 140°. The other two angles, e, are equal. Work out the size of angle e.', P(None, None, 'e =', 2, unit='°', lines=2),
          fig={'kind': 'shape', 'pts': [[0, 0], [3, -1.2], [6, 0], [3, 4.5]], 'ang': ['e', '140°', 'e', '60°']}),
        Q(7, 'Two angles meet at a point. One of them is a reflex angle of 230°. Work out the size of the other angle.', P(None, None, 'Answer:', 1, unit='°')),
        H(70, 'Four angles meet at a point. They are x, 2x, 3x and 60°.\nWork out the value of x and the size of the largest angle. Show your working.', P(None, None, ['x =', 'Largest angle ='], 3, lines=3),
          fig={'kind': 'anglept', 'angles': [50, 100, 150, 60], 'start': 10, 'labels': ['x', '2x', '3x', '60°']}),
    ]),
    S(U, 1, [
        Q(8, 'Two straight lines cross.', P('a', 'Find angle p. Give a reason.', 'p =', 1, unit='°', lines=1), P('b', 'Find angle q. Give a reason.', 'q =', 1, unit='°', lines=1),
          fig={'kind': 'anglept', 'angles': [125, 55, 125, 55], 'start': 0, 'labels': ['125°', 'p', 'q', '']}),
        Q(9, 'Three angles lie on a straight line. Work out the size of angle r.', P(None, None, 'r =', 1, unit='°', lines=1),
          fig={'kind': 'anglept', 'angles': [48, 65, 67, 180], 'start': 0, 'labels': ['48°', 'r', '67°', ''], 'line': True}),
        Q(10, 'A triangle has angles of 62°, 45° and t.', P('a', 'Work out the size of angle t.', 't =', 1, unit='°', lines=1),
          P('b', 'Which word describes this triangle?', None, 1, ring=['acute-angled', 'right-angled', 'obtuse-angled'])),
        Q(11, 'This triangle is isosceles. The marked sides are equal. Work out the size of each angle marked b.', P(None, None, 'b =', 2, unit='°', lines=2),
          fig={'kind': 'shape', 'pts': [[0, 0], [8, 0], [4.0, 12.3]], 'v': [], 'ang': ['b', 'b', '36°'], 'ticks': [0, 1, 1]}),
        Q(12, 'Put a tick in the correct box for each statement.', P(tf=['Vertically opposite angles add up to 180°.', 'A triangle can have two obtuse angles.', 'The angles on a straight line add up to 180°.', 'Perpendicular lines meet at 90°.'], m=2)),
        Q(13, 'Can a triangle have angles of 50°, 60° and 80°? Explain your answer.', P(None, None, None, 1, lines=2)),
        H(130, 'In triangle ABC, angle C = 70°. Angle A is 30° bigger than angle B.\nWork out the sizes of angle A and angle B. Show your working.', P(None, None, ['Angle A =', 'Angle B ='], 3, lines=4)),
    ]),
    S(U, 2, [
        Q(14, 'Put a tick in the correct box for each statement.', P(tf=['A rectangle has two pairs of parallel sides.', 'Two sides of a square that meet at a corner are perpendicular.', 'A rhombus always has four right angles.', 'The two diagonals of a rectangle are the same length.'], m=2)),
        Q(15, 'This parallelogram has an angle of 64°.', P('a', 'Work out the size of angle x.', 'x =', 1, unit='°'), P('b', 'Work out the size of angle y.', 'y =', 1, unit='°'),
          fig={'kind': 'shape', 'pts': [[0, 0], [6, 0], [7.5, 3], [1.5, 3]], 'ang': ['64°', 'x', 'y', '']}),
        Q(16, 'Kiên draws a rectangle ABCD. AB = 7 cm and BC = 4 cm.', P('a', 'Write down the lengths of CD and AD.', ['CD =', 'AD ='], 1, unit='cm'), P('b', 'What size is each angle of the rectangle?', 'Answer:', 1, unit='°'),
          P('c', 'He measures one diagonal. It is 8.1 cm long. How long should the other diagonal be?', 'Answer:', 1, unit='cm')),
        Q(17, 'On a plan of a school, 1 cm stands for 2 m. A rectangular classroom is 9 m long and 7 m wide. Work out the length and the width of the classroom on the plan.', P(None, None, ['Length =', 'Width ='], 2, unit='cm', lines=1)),
        Q(18, 'Draw a ring around the instrument you use to measure and draw an angle of 70°.', P(ring=['compasses', 'protractor', 'set square', 'calculator'], m=1)),
        H(180, 'Hùng draws a quadrilateral ABCD. AB = 5 cm, angle A = 90° and angle B = 90°. BC = 3 cm and AD = 3 cm. C and D are on the same side of AB.\nWhat special quadrilateral has he drawn? Explain how you know.', P(None, None, 'Answer:', 2, lines=3)),
    ]),
]}
k5 = {'1': {'': K('145')},
      '2': {'': K('80', '360 − 90 − 110 = 160; 160 ÷ 2. M1 for 160')},
      '3': {'': K('75', '360 − 285')},
      '4': {'': K('True, True, False, False', 'sums 360, 360, 350, 370. 2 marks for all four; 1 mark for three correct')},
      '5': {'': K('72', '360 ÷ 5')},
      '6': {'': K('80', '360 − 60 − 140 = 160; 160 ÷ 2. M1 for 160')},
      '7': {'': K('130', '360 − 230')},
      '70': {'': K('x = 50, largest angle 150°', '6x + 60 = 360 B1; 6x = 300 so x = 50 M1; 150° A1')},
      '8': {'a': K('55', 'angles on a straight line add up to 180°'), 'b': K('125', 'vertically opposite angles are equal')},
      '9': {'': K('65', '180 − 48 − 67')},
      '10': {'a': K('73', '180 − 62 − 45'), 'b': K('acute-angled (ringed)', 'all three angles are less than 90°')},
      '11': {'': K('72', '(180 − 36) ÷ 2. M1 for 144')},
      '12': {'': K('False, False, True, True', '2 marks for all four; 1 mark for three correct')},
      '13': {'': K('No, because 50 + 60 + 80 = 190, not 180')},
      '130': {'': K('A = 70°, B = 40°', 'A + B = 110 B1; B + 30 + B = 110 so 2B = 80 M1; both A1')},
      '14': {'': K('True, True, False, True', '2 marks for all four; 1 mark for three correct')},
      '15': {'a': K('116', 'neighbouring angles of a parallelogram add up to 180°'), 'b': K('64', 'opposite angles are equal')},
      '16': {'a': K('CD = 7 cm, AD = 4 cm', 'both needed'), 'b': K('90'), 'c': K('8.1', 'the diagonals of a rectangle are equal')},
      '17': {'': K('Length 4.5 cm, width 3.5 cm', '1 mark each')},
      '18': {'': K('protractor (ringed)')},
      '180': {'': K('Rectangle ABCD', 'AD and BC are both perpendicular to AB, so they are parallel, and both are 3 cm, so DC = 5 cm and every angle is 90°. B1 rectangle; B1 reason')}}

# ---------------- Unit 6 Collecting data ----------------
U = 'stage17-unit06'
TRAVEL = 'B W M B C W B M B W B B C W M B W B M B'.split()
cnt = {k: TRAVEL.count(k) for k in 'BWMC'}; assert cnt == {'B': 9, 'W': 5, 'M': 4, 'C': 2} and sum(cnt.values()) == 20 and cnt['B'] - cnt['C'] == 7
TIMES = [3.5, 7.2, 12.0, 5.8, 9.4, 4.1, 10.6, 6.3, 8.8, 2.7, 11.5, 7.9, 5.0, 9.9, 6.6, 13.2]
g = [sum(lo <= t < lo + 5 for t in TIMES) for lo in (0, 5, 10)]; assert g == [3, 9, 4] and sum(g) == 16
assert 300 * 40 // 400 == 30 and 100 * 40 // 400 == 10 and 18 * 500 // 50 == 180 and 5000 // 100 == 50 and Fr(12, 20) > Fr(1, 2) > Fr(45, 100)
fmt = lambda s: ', '.join(s)
u6 = {'unit': U, 'title': 'Collecting Data', 'minutes': 45, 'calculator': False, 'sections': [
    S(U, 0, [
        Q(1, 'Draw a ring around the type of each set of data.', *[P(l, t, None, 1, ring=['categorical', 'discrete', 'continuous']) for l, t in (
            ('a', 'The colours of the cars in a car park'), ('b', 'The number of brothers and sisters students have'), ('c', 'The times taken to run 100 m'), ('d', 'The shoe sizes of students in a class'))]),
        Q(2, 'Twenty students say how they travel to school. B = bus, W = walk, M = motorbike, C = car.\n' + '  '.join(TRAVEL),
          P('a', 'Complete the frequency table.', None, 2), P('b', 'Which way of travelling is the most common?', 'Answer:', 1), P('c', 'How many more students travel by bus than by car?', 'Answer:', 1),
          table={'head': ['Way of travelling', 'Tally', 'Frequency'], 'rows': [['Bus', '', ''], ['Walk', '', ''], ['Motorbike', '', ''], ['Car', '', '']]}),
        Q(3, 'Draw a ring around the statistical question.', P(ring=['How many days are there in March?', 'How long do students in my class sleep on a school night?', 'What time does our school day start?'], m=1)),
        Q(4, 'Lan weighs 30 mangoes. She plans to use these groups for the masses: 200–300 g, 300–400 g, 400–500 g.', P('a', 'Explain why these groups are a problem.', None, 1, lines=2),
          P('b', 'Lan changes the groups to 200 ≤ m < 300, 300 ≤ m < 400 and 400 ≤ m < 500. Which group does a mango of exactly 300 g go in?', 'Answer:', 1)),
        Q(5, 'Draw a ring around the best way to collect the data for each question.', *[P(l, t, None, 1, ring=['survey', 'observation', 'experiment']) for l, t in (
            ('a', 'How many cars pass the school gate between 7 a.m. and 8 a.m.?'), ('b', 'What is the favourite fruit of the students in Grade 7?'), ('c', 'How high does a ball bounce when it is dropped from different heights?'))]),
        Q(6, 'The times, in minutes, that 16 students took to finish a puzzle are\n' + '   '.join(f'{t:.1f}' for t in TIMES),
          P('a', 'Complete the frequency table.', None, 2), P('b', 'Which group has the highest frequency?', 'Answer:', 1), P('c', 'How many students took 10 minutes or more?', 'Answer:', 1),
          table={'head': ['Time, t (minutes)', 'Tally', 'Frequency'], 'rows': [['0 ≤ t < 5', '', ''], ['5 ≤ t < 10', '', ''], ['10 ≤ t < 15', '', '']]}),
        Q(7, 'Explain why “Do you eat a lot of fruit?” is not a good question to use in a survey.', P(None, None, None, 1, lines=2)),
        H(70, 'Phong predicts: “Students who sleep for longer do better in a maths quiz.”', P('a', 'What two pieces of data should he collect from each student?', None, 1, lines=2),
          P('b', 'Is each piece of data categorical, discrete or continuous? Explain.', None, 1, lines=2), P('c', 'Give one way to make his test fair.', None, 1, lines=2)),
    ]),
    S(U, 1, [
        Q(8, 'A school has 800 students. The head teacher asks 50 of them what they think of the canteen food.', P('a', 'What is the population?', 'Answer:', 1), P('b', 'What is the sample size?', 'Answer:', 1)),
        Q(9, 'Put a tick in the correct box for each statement.', P(tf=['A bigger random sample usually gives more reliable results.', 'A good sample represents the population.', 'Asking only your friends gives a random sample.', 'Using a sample is usually quicker and cheaper than asking everyone.'], m=2)),
        Q(10, 'Vy wants to find out the favourite type of music of all the students in her school. She asks 30 students in the school music club.', P('a', 'Explain why her sample may be biased.', None, 1, lines=2),
          P('b', 'Describe a better sample she could use.', None, 1, lines=2)),
        Q(11, 'Draw a ring around the method that gives a random sample of 20 students from a school.', P(ring=['Ask the first 20 students who arrive at school', 'Pick 20 names from a box with the name of every student in it', 'Ask 20 students in the football team', 'Ask 20 of your friends'], m=1)),
        Q(12, 'A school has 300 students in Grade 6 and 100 students in Grade 7. Ms Thảo chooses a sample of 40 students. The two grades should be in the same proportion in the sample as in the school. How many students from each grade should be in the sample?', P(None, None, ['Grade 6:', 'Grade 7:'], 2, lines=2)),
        Q(13, 'In a random sample of 50 students from a school, 18 walk to school. The school has 500 students.', P('a', 'Estimate how many students in the school walk to school.', 'Answer:', 2, lines=2),
          P('b', 'Why is your answer only an estimate?', None, 1, lines=1)),
        Q(14, 'A factory makes 5000 bottles a day. It tests 1 bottle in every 100. How many bottles does it test each day?', P(None, None, 'Answer:', 1)),
        Q(15, 'Kim asks 5 people in her town which supermarket they use. Explain why her results may not be reliable.', P(None, None, None, 1, lines=2)),
        H(150, 'Two random samples of students from the same school are asked, “Do you like the new uniform?”\nSample A: 20 students, 12 say yes.    Sample B: 100 students, 45 say yes.\nMrs Hoa says, “More than half of the students in the school like the new uniform.”\nWhich sample is more reliable? Is Mrs Hoa likely to be right? Explain your answer.', P(None, None, None, 3, lines=4)),
    ]),
]}
k6 = {'1': {'a': K('categorical (ringed)'), 'b': K('discrete (ringed)'), 'c': K('continuous (ringed)'), 'd': K('discrete (ringed)')},
      '2': {'a': K('Bus 9, Walk 5, Motorbike 4, Car 2', 'tallies and frequencies; 2 marks all correct, 1 mark for three correct frequencies'), 'b': K('Bus'), 'c': K('7', '9 − 2')},
      '3': {'': K('Ringed: How long do students in my class sleep on a school night', 'the answers vary and need data')},
      '4': {'a': K('They overlap: 300 g (and 400 g) would fit in two groups'), 'b': K('300 ≤ m < 400 (the middle group)')},
      '5': {'a': K('observation (ringed)'), 'b': K('survey (ringed)'), 'c': K('experiment (ringed)')},
      '6': {'a': K('3, 9, 4', '2 marks all three; 1 mark for two correct. 5.0 goes in 5 ≤ t < 10'), 'b': K('5 ≤ t < 10 (the middle group)'), 'c': K('4')},
      '7': {'': K('“A lot” means different things to different people (it is vague); give clear choices, e.g. how many pieces each day')},
      '70': {'a': K('How long each student sleeps and each student’s quiz score'), 'b': K('Sleep time is continuous (measured); quiz score is discrete (counted)'), 'c': K('e.g. all students do the same quiz, at the same time, with the same time limit; use a large sample')},
      '8': {'a': K('All 800 students in the school'), 'b': K('50')},
      '9': {'': K('True, True, False, True', '2 marks for all four; 1 mark for three correct')},
      '10': {'a': K('Students in the music club are more likely to like some kinds of music; they do not represent the whole school'), 'b': K('e.g. a random sample of students from every grade of the school')},
      '11': {'': K('Ringed: pick 20 names from a box with every name')},
      '12': {'': K('Grade 6: 30, Grade 7: 10', '40 is 1/10 of 400. M1 for 300 ÷ 10 or 3/4 of 40')},
      '13': {'a': K('180', '18 × 10. M1 for 500 ÷ 50 = 10'), 'b': K('Another sample could give a different number; the sample may not match the school exactly')},
      '14': {'': K('50')},
      '15': {'': K('The sample is too small (5 people may not represent the town)')},
      '150': {'': K('Sample B is more reliable because it is bigger; only 45 out of 100 (less than half) said yes, so Mrs Hoa is probably wrong', 'B1 sample B; B1 because it is larger; B1 45/100 is less than half so she is probably wrong')}}

# ---------------- Unit 7 Fractions ----------------
U = 'stage17-unit07'
assert mixed(Fr(23, 6)) == '3 5/6' and 2 + Fr(4, 7) == Fr(18, 7) and Fr(4, 5) < Fr(6, 7) and Fr(7, 12) < Fr(5, 8)
assert sorted([Fr(2, 3), Fr(5, 9), Fr(7, 12)]) == [Fr(5, 9), Fr(7, 12), Fr(2, 3)] and [n for n in range(11) if Fr(1, 3) < Fr(n, 10) < Fr(1, 2)] == [4]
assert Fr(2, 5) + Fr(1, 6) == Fr(17, 30) and Fr(5, 6) - Fr(1, 4) == Fr(7, 12) and mixed(Fr(7, 5) + Fr(9, 4)) == '3 13/20' and mixed(Fr(21, 5) - Fr(3, 2)) == '2 7/10'
assert mixed(Fr(7, 2) - Fr(7, 4)) == '1 3/4' and mixed(9 - Fr(8, 3) - Fr(13, 4)) == '3 1/12'
assert Fr(2, 5) * Fr(3, 4) == Fr(3, 10) and mixed(6 * Fr(2, 9)) == '1 1/3' and Fr(3, 8) * Fr(4, 9) == Fr(1, 6) and Fr(3, 5) * 45 == 27 and Fr(3, 4) * 2000 == 1500 and Fr(3, 4) * Fr(2, 5) == Fr(3, 10)
assert 36 * Fr(2, 3) == 24 and 24 * Fr(3, 8) == 9
assert (Fr(4, 5) / 2, Fr(3, 7) / 3, Fr(2, 3) / 4, Fr(3, 4) / 6) == (Fr(2, 5), Fr(1, 7), Fr(1, 6), Fr(1, 8)) and Fr(3, 5) / 3 == Fr(1, 5) and Fr(2, 9) / 4 == Fr(2, 9) * Fr(1, 4) != Fr(8, 9)
assert Fr(5, 6) / 5 == Fr(1, 6) > Fr(3, 5) / 4 == Fr(3, 20)
assert Fr(7, 8) * 320 == 320 - 40 == 280 and Fr(1, 12) * 720 == 720 / 4 / 3 == 60 and Fr(11, 12) * 360 == 330 and Fr(14, 25) * Fr(15, 28) == Fr(3, 10)
assert 60 / 4 * 3 == 45 == Fr(3, 4) * 60 and 60 / 3 * 4 != 45 and Fr(4, 5) * 7 * Fr(5, 4) * 6 == 42
fg = {'kind': 'fracgrid', 'c': 4, 'a': 3, 'r': 5, 'b': 2, 'top': '3/4', 'side': '2/5'}
u7 = {'unit': U, 'title': 'Fractions', 'minutes': 50, 'calculator': False, 'sections': [
    S(U, 0, [
        Q(1, None, P('a', 'Write 23/6 as a mixed number.', 'Answer:', 1), P('b', 'Write 2 4/7 as an improper fraction.', 'Answer:', 1)),
        Q(2, 'Write < or > in each box. Show your working.', P('a', '4/5 ☐ 6/7', None, 1, lines=1), P('b', '7/12 ☐ 5/8', None, 1, lines=1)),
        Q(3, 'Write these fractions in order of size, smallest first. Show your working.\n2/3,  5/9,  7/12', P(None, None, 'Answer:', 2, lines=2)),
        H(30, 'Find a fraction with a denominator of 10 that lies between 1/3 and 1/2. Explain how you know it is between them.', P(None, None, 'Answer:', 2, lines=3)),
    ]),
    S(U, 1, [
        Q(4, 'Work out. Give each answer in its simplest form.', P('a', '2/5 + 1/6', '=', 1, lines=1), P('b', '5/6 − 1/4', '=', 1, lines=1),
          P('c', '1 2/5 + 2 1/4', '=', 1, lines=1), P('d', '4 1/5 − 1 1/2', '=', 2, lines=2)),
        Q(5, 'Lan has a ribbon 3 1/2 m long. She cuts off 1 3/4 m. How much ribbon is left?', P(None, None, 'Answer:', 2, unit='m', lines=2)),
        H(50, 'The perimeter of a triangle is 9 m. Two of its sides are 2 2/3 m and 3 1/4 m long.\nFind the length of the third side. Show your working.', P(None, None, 'Answer:', 2, unit='m', lines=3)),
    ]),
    S(U, 2, [
        Q(6, 'Work out. Give each answer in its simplest form.', P('a', '2/5 × 3/4', '=', 1), P('b', '6 × 2/9', '=', 1), P('c', '3/8 × 4/9', '=', 1)),
        Q(7, 'Work out', P('a', '3/5 of 45', '=', 1), P('b', '3/4 of 2 kg, in grams', '=', 1, unit='g')),
        Q(8, 'A rectangle is 3/4 m long and 2/5 m wide. Work out its area.', P(None, None, 'Area =', 1, unit='m²', lines=1), fig=fg),
        H(80, 'A class has 36 students. 2/3 of the students have a bicycle. 3/8 of the students with a bicycle ride it to school.\nHow many students ride a bicycle to school? Show your working.', P(None, None, 'Answer:', 2, lines=3)),
    ]),
    S(U, 3, [
        Q(9, 'Work out. Give each answer in its simplest form.', P('a', '4/5 ÷ 2', '=', 1), P('b', '3/7 ÷ 3', '=', 1), P('c', '2/3 ÷ 4', '=', 1), P('d', '3/4 ÷ 6', '=', 1)),
        Q(10, '3/5 of a cake is shared equally between 3 friends. What fraction of the whole cake does each friend get?', P(None, None, 'Answer:', 1)),
        Q(11, 'Draw a ring around the calculation that has the same answer as 2/9 ÷ 4.', P(ring=['2/9 × 4', '2/9 × 1/4', '8/9', '4/9 ÷ 2'], m=1)),
        H(110, 'Tâm pours 5/6 litre of juice equally into 5 glasses. Lan pours 3/5 litre of juice equally into 4 glasses.\nWhose glasses each hold more juice? Show how you know.', P(None, None, 'Answer:', 2, lines=3)),
    ]),
    S(U, 4, [
        Q(12, 'Use a quick method to work these out.', P('a', '7/8 of 320', '=', 1), P('b', '1/12 of 720', '=', 1), P('c', '11/12 of 360', '=', 1)),
        Q(13, 'Cancel common factors first, then work out 14/25 × 15/28. Give your answer in its simplest form.', P(None, None, 'Answer:', 2, lines=2)),
        Q(14, 'Draw a ring around the calculation that gives 3/4 of 60.', P(ring=['60 ÷ 3 × 4', '60 ÷ 4 × 3', '60 × 4 ÷ 3', '60 − 4'], m=1)),
        H(140, 'Work out 4/5 × 7 × 5/4 × 6 in your head. Explain the quick method you used.', P(None, None, 'Answer:', 2, lines=3)),
    ]),
]}
assert all(v != Fr(1, 18) for v in (Fr(2, 9) * 4, Fr(8, 9), Fr(4, 9) / 2))   # the other ring options are wrong
k7 = {'1': {'a': K('3 5/6'), 'b': K('18/7')},
      '2': {'a': K('<', '28/35 < 30/35'), 'b': K('<', '14/24 < 15/24')},
      '3': {'': K('5/9, 7/12, 2/3', '20/36, 21/36, 24/36. M1 for a common denominator')},
      '30': {'': K('4/10', '1/3 = 0.333… and 1/2 = 0.5 (or 1/2 = 5/10 and 1/3 is bigger than 3/10), so 4/10 is between. B1 4/10; B1 reason')},
      '4': {'a': K('17/30'), 'b': K('7/12'), 'c': K('3 13/20'), 'd': K('2 7/10', '3 + 1/5 − 1/2 or 21/5 − 3/2 = 42/10 − 15/10. M1 for a correct common denominator')},
      '5': {'': K('1 3/4', '7/2 − 7/4 = 14/4 − 7/4 = 7/4. M1 for a correct method')},
      '50': {'': K('3 1/12', '2 2/3 + 3 1/4 = 5 11/12; 9 − 5 11/12. M1 for 5 11/12')},
      '6': {'a': K('3/10'), 'b': K('1 1/3 (or 4/3)'), 'c': K('1/6')},
      '7': {'a': K('27'), 'b': K('1500')},
      '8': {'': K('3/10', '6/20 simplified')},
      '80': {'': K('9', '2/3 of 36 = 24; 3/8 of 24 = 9. M1 for 24')},
      '9': {'a': K('2/5'), 'b': K('1/7'), 'c': K('1/6'), 'd': K('1/8')},
      '10': {'': K('1/5')},
      '11': {'': K('Ringed: 2/9 × 1/4', 'both equal 1/18')},
      '110': {'': K('Tâm’s glasses', 'Tâm: 5/6 ÷ 5 = 1/6 litre; Lan: 3/5 ÷ 4 = 3/20 litre; 1/6 = 10/60 > 9/60 = 3/20. M1 for 1/6 and 3/20; A1 Tâm with a correct comparison')},
      '12': {'a': K('280', '320 − 40'), 'b': K('60', '720 ÷ 4 ÷ 3'), 'c': K('330', '360 − 30')},
      '13': {'': K('3/10', '(14/28) × (15/25) = 1/2 × 3/5. M1 for cancelling seen')},
      '14': {'': K('Ringed: 60 ÷ 4 × 3')},
      '140': {'': K('42', '4/5 × 5/4 = 1, so the answer is 7 × 6. B1 42; B1 explains re-ordering to pair 4/5 with 5/4')}}

# ---------------- Unit 8 Shapes and symmetry ----------------
U = 'stage17-unit08'
assert 4.5 * 6 == 27 and 7 * 2 == 14 and 4 * 6 / 3 == 8 and 20 - 6 - 4 - 5 == 5 and 360 - 70 - 110 - 80 == 100
F_, V_ = 7, 10; E_ = F_ + V_ - 2; assert E_ == 15 and (5 + 2, 2 * 5, 3 * 5) == (F_, V_, E_)   # pentagonal prism
assert (6, 12, 8) == (6, 4 * 3, 8) and (3 + 2, 3 * 3, 3 * 2) == (5, 9, 6) and (4 + 1, 4 * 2, 4 + 1) == (5, 8, 5)
u8 = {'unit': U, 'title': 'Shapes and Symmetry', 'minutes': 50, 'calculator': False, 'sections': [
    S(U, 0, [
        Q(1, 'For each shape, write down the number of lines of symmetry and the order of rotational symmetry.', P('a', 'A rectangle that is not a square', ['Lines:', 'Order:'], 1),
          P('b', 'An equilateral triangle', ['Lines:', 'Order:'], 1), P('c', 'A regular hexagon', ['Lines:', 'Order:'], 1)),
        Q(2, 'Here is a kite.', P('a', 'How many lines of symmetry does the kite have?', 'Answer:', 1), P('b', 'What is its order of rotational symmetry?', 'Answer:', 1),
          fig={'kind': 'shape', 'pts': [[0, 3], [-2, 0], [0, -5], [2, 0]]}),
        Q(3, 'Draw a ring around each letter that has rotational symmetry of order 2.', P(ring=['H', 'N', 'T', 'S', 'E', 'Z'], ringAll=True, m=2)),
        H(30, 'This parallelogram is not a rectangle and not a rhombus.\nExplain why it has rotational symmetry of order 2 but no lines of symmetry.', P(None, None, None, 2, lines=3),
          fig={'kind': 'shape', 'pts': [[0, 0], [6, 0], [8, 3], [2, 3]]}),
    ]),
    S(U, 1, [
        Q(4, 'Write down the name of each part of a circle.', P('a', 'The distance from the centre to the edge of the circle', 'Answer:', 1), P('b', 'The distance all the way round the circle', 'Answer:', 1),
          P('c', 'A straight line that joins two points on the circle', 'Answer:', 1), P('d', 'A straight line outside the circle that touches it at only one point', 'Answer:', 1)),
        Q(5, 'This circle has a radius of 7 cm. Work out its diameter.', P(None, None, 'Diameter =', 1, unit='cm'), fig={'kind': 'circle', 'r': '7 cm'}),
        Q(6, 'Write down the name of a polygon with', P('a', '7 sides', 'Answer:', 1), P('b', '10 sides', 'Answer:', 1)),
        Q(7, 'A regular hexagon has sides of 4.5 cm. Work out its perimeter.', P(None, None, 'Perimeter =', 1, unit='cm', lines=1)),
        Q(8, 'Draw a ring around the name of each triangle.', P('a', 'A triangle with sides of 5 cm, 5 cm and 5 cm', None, 1, ring=['equilateral', 'isosceles', 'scalene']),
          P('b', 'A triangle with sides of 4 cm, 6 cm and 7 cm', None, 1, ring=['equilateral', 'isosceles', 'scalene'])),
        H(80, 'An equilateral triangle and a square have the same perimeter. The square has sides of 6 cm.\nHow long is each side of the triangle? Show your working.', P(None, None, 'Answer:', 2, unit='cm', lines=3)),
    ]),
    S(U, 2, [
        Q(9, 'Triangles ABC and PQR are congruent. A matches P, B matches Q and C matches R. Write down', P('a', 'the length of PQ', 'PQ =', 1, unit='cm'), P('b', 'the length of QR', 'QR =', 1, unit='cm'),
          P('c', 'the size of angle R', 'Angle R =', 1, unit='°'), fig={'kind': 'shape', 'pts': [[0, 0], [7, 0], [4.5, 3.5]], 'v': ['A', 'B', 'C'], 's': ['7 cm', '5 cm', ''], 'ang': ['', '', '48°']}),
        Q(10, 'Put a tick in the correct box for each statement.', P(tf=['A square with sides of 4 cm and a square with sides of 5 cm are congruent.', 'A shape and its reflection are congruent.', 'Two circles that each have a radius of 3 cm are congruent.', 'Two triangles with the same three angles are always congruent.'], m=2)),
        Q(11, 'A rectangle 6 cm by 4 cm is cut along both of its diagonals into four triangles. Are all four triangles congruent? Explain your answer.', P(None, None, None, 1, lines=2)),
        H(110, 'Quadrilaterals ABCD and PQRS are congruent. A matches P, B matches Q, C matches R and D matches S.\nAB = 6 cm, QR = 4 cm, CD = 5 cm and the perimeter of PQRS is 20 cm. Angle A = 70°, angle Q = 110° and angle R = 80°.',
          P('a', 'Find the length of SP.', 'SP =', 1, unit='cm', lines=2), P('b', 'Find the size of angle S. Show your working.', 'Angle S =', 2, unit='°', lines=2)),
    ]),
    S(U, 3, [
        Q(12, 'Write down the number of faces, edges and vertices of each solid.', P('a', 'Triangular prism', ['Faces:', 'Edges:', 'Vertices:'], 2, fig={'kind': 'solid3', 'shape': 'prism', 'n': 3}),
          P('b', 'Square-based pyramid', ['Faces:', 'Edges:', 'Vertices:'], 2, fig={'kind': 'solid3', 'shape': 'pyramid', 'n': 4})),
        Q(13, 'Write down the name of each solid.', P('a', 'It has one curved face, one flat circular face and one vertex.', 'Answer:', 1), P('b', 'It has 6 faces that are all squares.', 'Answer:', 1),
          P('c', 'It is a prism. Its cross-section is a pentagon.', 'Answer:', 1)),
        Q(14, 'What shape is', P('a', 'the top view of a cylinder standing on its circular base?', 'Answer:', 1), P('b', 'the front view of a square-based pyramid?', 'Answer:', 1)),
        H(140, 'A prism has 7 faces and 10 vertices.\nUse faces + vertices − edges = 2 to find the number of edges. Then name the solid.', P(None, None, ['Edges:', 'Name:'], 3, lines=3)),
    ]),
]}
k8 = {'1': {'a': K('Lines 2, order 2'), 'b': K('Lines 3, order 3'), 'c': K('Lines 6, order 6', 'each part needs both numbers')},
      '2': {'a': K('1'), 'b': K('1')},
      '3': {'': K('H, N, S, Z', '2 marks for all four and no others; 1 mark for three correct and none wrong')},
      '30': {'': K('A half turn (180°) about its centre fits it onto itself, so order 2; folding along any line does not make the halves match (a diagonal or a middle line gives halves that do not fit), so no lines of symmetry', 'B1 rotation reason; B1 no-line reason')},
      '4': {'a': K('radius'), 'b': K('circumference'), 'c': K('chord'), 'd': K('tangent')},
      '5': {'': K('14')},
      '6': {'a': K('heptagon'), 'b': K('decagon')},
      '7': {'': K('27', '6 × 4.5')},
      '8': {'a': K('equilateral (ringed)'), 'b': K('scalene (ringed)')},
      '80': {'': K('8', 'perimeter 4 × 6 = 24 cm; 24 ÷ 3. M1 for 24')},
      '9': {'a': K('7'), 'b': K('5'), 'c': K('48')},
      '10': {'': K('False, True, True, False', '2 marks for all four; 1 mark for three correct')},
      '11': {'': K('No: two of the triangles have a 6 cm side and the other two have a 4 cm side, so they are not all the same. (The triangles opposite each other are congruent.)')},
      '110': {'a': K('5', 'PQ = AB = 6 and RS = CD = 5, so SP = 20 − 6 − 4 − 5'), 'b': K('100', 'angle P = angle A = 70°; 360 − 70 − 110 − 80. M1 for using angle P = 70° (or the angle sum 360°)')},
      '12': {'a': K('Faces 5, edges 9, vertices 6', '1 mark for two correct'), 'b': K('Faces 5, edges 8, vertices 5', '1 mark for two correct')},
      '13': {'a': K('cone'), 'b': K('cube'), 'c': K('pentagonal prism')},
      '14': {'a': K('circle'), 'b': K('Triangle (front view)')},
      '140': {'': K('15 edges; a pentagonal prism', '7 + 10 − E = 2 so E = 15 M1 A1; pentagonal prism B1 (2 pentagons + 5 rectangles = 7 faces)')}}

os.makedirs(OUT, exist_ok=True)
for paper, key in ((u1, k1), (u2, k2), (u3, k3), (u4, k4), (u5, k5), (u6, k6), (u7, k7), (u8, k8)):
    i = 0; nk = {}   # number the questions in order; the key follows its question
    for s in paper['sections']:
        assert s['qs'][-1].get('hard') and sum(bool(q.get('hard')) for q in s['qs']) == 1, (paper['unit'], s['k'])   # one ★, at the end
        for q in s['qs']: i += 1; nk[str(i)] = key[str(q['n'])]; q['n'] = i
    assert len(nk) == len(key), (paper['unit'], 'key entries without a question')
    key = nk
    parts = {(str(q['n']), p.get('l', '')): p['m'] for s in paper['sections'] for q in s['qs'] for p in q['parts']}
    keyparts = {(n, l) for n, d in key.items() for l in d}
    assert set(parts) == keyparts, (paper['unit'], set(parts) ^ keyparts)
    ns = [q['n'] for s in paper['sections'] for q in s['qs']]; assert ns == list(range(1, len(ns) + 1)), ns
    total = sum(parts.values()); assert 38 <= total <= 56 and 16 <= len(ns) <= 24, (paper['unit'], total, len(ns))
    assert '✓' not in json.dumps(paper, ensure_ascii=False) + json.dumps(key, ensure_ascii=False)
    json.dump(paper, open(f"{OUT}/{paper['unit']}.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'unit': paper['unit'], 'answers': key}, open(f"{OUT}/{paper['unit']}.key.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    print(paper['unit'], len(ns), 'questions', total, 'marks', len(paper['sections']), 'sections')
