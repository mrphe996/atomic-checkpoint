#!/usr/bin/env python3
"""End of Unit Test: Maths Stage 8 Units 4-10 (school EOS style, Camday originals; method copied from m8_pilot.py).
Writes web/content/eou/<unit>.json (paper) and <unit>.key.json (answer key). Arithmetic in the keys is asserted below."""
import json, math, os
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


def mx(s):   # '2 3/8' or '3/8' or '4' -> Fraction (to assert the keys as written)
    s = s.replace('−', '-'); neg = s.startswith('-'); s = s.lstrip('-')
    w, _, f = s.rpartition(' ') if ' ' in s else ('0', '', s)
    v = Fr(int(w)) + Fr(f)
    return -v if neg else v


def tri(A, B):   # apex of a triangle on base (0,0)-(8,0) with base angles A and B, so the picture matches its numbers
    ta, tb = math.tan(math.radians(A)), math.tan(math.radians(B)); x = 8 * tb / (ta + tb)
    return [[0, 0], [8, 0], [round(x, 3), round(x * ta, 3)]]


def terminates(f):   # simplest-form denominator has only the prime factors 2 and 5
    d = Fr(f).denominator
    for p in (2, 5):
        while d % p == 0: d //= p
    return d == 1


DOT = '\u0307'   # combining dot above for recurring digits

# ---------------- Unit 4 Decimals ----------------
assert D('-4.6') < D('-4.06') and D('0.350') == D('0.35') and D('-0.82') < D('-0.8') and D('-5.9') > D('-6.01')
assert sorted([D('-3.15'), D('-3.5'), D('-3.051'), D('-3.105')]) == [D('-3.5'), D('-3.15'), D('-3.105'), D('-3.051')]
assert [v for v in ('-1.85', '-1.69', '-1.75', '-1.08') if D('-1.8') < D(v) < D('-1.7')] == ['-1.75']
assert [D('-0.4') > D('-0.45'), D('-2.3') == D('-2.30'), D('-7.1') < D('-7.12'), D('0.6') != D('0.60')] == [True, True, False, False]
dv = {'Hoa': D('-8.25'), 'Nam': D('-8.5'), 'Lan': D('-8.205')}; assert min(dv, key=dv.get) == 'Nam' and max(dv, key=dv.get) == 'Lan'
assert D('-0.45') > D('-0.5')   # the ★ counter-example: more decimal places, but the bigger number
assert D('0.7') * D('0.6') == D('0.42') and D('3.4') * D('0.2') == D('0.68') and D('0.05') * D('0.9') == D('0.045') and D('1.6') * D('2.5') == 4
assert 37 * 46 == 1702 and D('3.7') * D('4.6') == D('17.02') and D('0.37') * D('0.46') == D('0.1702') and 370 * D('0.046') == D('17.02')
assert 45000 * D('2.6') == 117000 and D('3.5') * D('1.8') == D('6.3')
assert 18500 * D('2.4') == 44400 and 26500 * D('1.6') == 42400
assert 8 / D('0.4') == 20 and D('5.6') / D('0.7') == 8 and D('0.63') / D('0.09') == 7 and D('2.7') / D('0.03') == 90
ops = {'360 ÷ 12': D(360) / 12, '36 ÷ 12': D(36) / 12, '36 ÷ 1.2': 36 / D('1.2'), '0.36 ÷ 0.012': D('0.36') / D('0.012'), '3.6 ÷ 12': D('3.6') / 12}
assert [k for k, v in ops.items() if v == D('3.6') / D('0.12')] == ['360 ÷ 12', '36 ÷ 1.2', '0.36 ÷ 0.012']
assert D('4.2') / D('0.35') == 12 and (D('9.5') - D('1.5')) * D('0.2') == D('1.6') and D('1.6') / D('0.2') + D('1.5') == D('9.5')
assert 15 * D('2.98') == D('44.70') == 15 * 3 - 15 * D('0.02') and D('6.4') * D('7.3') + D('6.4') * D('2.7') == 64
assert D('0.25') * D('36.8') == D('9.2') and D('7.3') / D('0.5') == D('14.6') and D('0.125') * 72 == 9
assert 3 - D('0.4') * D('0.5') == D('2.8') and (D('1.5') - D('0.3'))**2 == D('1.44')
assert D('2.5') * D('3.7') * D('0.4') + D('0.125') * D('3.7') * 8 == D('7.4')
u4 = {'unit': 'stage18-unit04', 'title': 'Decimals', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Ordering decimals', 'code': '8Nf.01', 'qs': [
        Q(1, 'Write <, > or = in each box to make the statement correct.', P('a', '−4.6 ☐ −4.06', '☐ =', 1), P('b', '0.350 ☐ 0.35', '☐ =', 1), P('c', '−0.82 ☐ −0.8', '☐ =', 1), P('d', '−5.9 ☐ −6.01', '☐ =', 1)),
        Q(2, 'These are the lowest temperatures in four towns one winter night.\n−3.15 °C    −3.5 °C    −3.051 °C    −3.105 °C\nWrite the temperatures in order, coldest first.', P(None, None, 'Answer:', 2, lines=1)),
        Q(3, 'Draw a ring around the number that is between −1.8 and −1.7.', P(ring=['−1.85', '−1.69', '−1.75', '−1.08'], m=1)),
        Q(4, 'Put a tick in the correct box for each statement.', P(tf=['−0.4 > −0.45', '−2.3 = −2.30', '−7.1 < −7.12', '0.6 ≠ 0.60'], m=2)),
        Q(5, 'Three groups cool some water with ice and salt in a science lesson. The final temperatures are: Hoa’s group −8.25 °C, Nam’s group −8.5 °C and Lan’s group −8.205 °C.', P('a', 'Whose water is the coldest?', 'Answer:', 1), P('b', 'Whose water is closest to 0 °C?', 'Answer:', 1)),
        H(50, 'Tuan says, “When I compare two negative decimals, the one with more decimal places is always the smaller number.”\nGive an example to show that Tuan is wrong. Explain how to compare two negative decimals.', P(None, None, None, 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Multiplying decimals', 'code': '8Nf.02', 'qs': [
        Q(6, 'Work out.', P('a', '0.7 × 0.6', '=', 1), P('b', '3.4 × 0.2', '=', 1), P('c', '0.05 × 0.9', '=', 1), P('d', '1.6 × 2.5', '=', 1, lines=1)),
        Q(7, '37 × 46 = 1702\nUse this fact to write down the value of', P('a', '3.7 × 4.6', '=', 1), P('b', '0.37 × 0.46', '=', 1), P('c', '370 × 0.046', '=', 1)),
        Q(8, 'Fabric costs 45 000 VND per metre. Mai buys 2.6 m of fabric. How much does she pay?', P(None, None, 'Answer:', 2, unit='VND', lines=2)),
        Q(9, 'A rectangular vegetable bed is 3.5 m long and 1.8 m wide. Work out its area.', P(None, None, 'Area =', 2, unit='m²', lines=2)),
        H(90, 'Mrs Thu buys 2.4 kg of rice at 18 500 VND per kg. Mr Ba buys 1.6 kg of a better rice at 26 500 VND per kg.\nWho pays more, and by how much? Show your working.', P(None, None, 'Answer:', 3, lines=4)),
    ]},
    {'k': 'C', 'title': 'Dividing by decimals', 'code': '8Nf.03', 'qs': [
        Q(10, 'Work out.', P('a', '8 ÷ 0.4', '=', 1), P('b', '5.6 ÷ 0.7', '=', 1), P('c', '0.63 ÷ 0.09', '=', 1), P('d', '2.7 ÷ 0.03', '=', 1)),
        Q(11, 'Draw a ring around each calculation that has the same answer as 3.6 ÷ 0.12.', P(ring=['360 ÷ 12', '36 ÷ 12', '36 ÷ 1.2', '0.36 ÷ 0.012', '3.6 ÷ 12'], ringAll=True, m=2)),
        Q(12, 'A cook shares 4.2 kg of rice into portions of 0.35 kg. How many portions does the cook make?', P(None, None, 'Answer:', 2, lines=2)),
        Q(13, 'Bao says, “9 ÷ 0.3 must be smaller than 9, because dividing makes numbers smaller.” Explain why Bao is wrong.', P(None, None, None, 1, lines=2)),
        H(130, 'A number is divided by 0.2. Then 1.5 is added. The answer is 9.5.\nFind the number. Show your working.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'D', 'title': 'Making decimal calculations easier', 'code': '8Nf.04', 'qs': [
        Q(14, 'A notebook costs $2.98. Work out the cost of 15 notebooks without a calculator. Show your method.', P(None, None, 'Answer: $', 2, lines=2)),
        Q(15, 'Work out 6.4 × 7.3 + 6.4 × 2.7 by taking out a common factor.', P(None, None, 'Answer:', 2, lines=2)),
        Q(16, 'Use an easy method to work out', P('a', '0.25 × 36.8', '=', 1, lines=1), P('b', '7.3 ÷ 0.5', '=', 1, lines=1), P('c', '0.125 × 72', '=', 1, lines=1)),
        Q(17, 'Work out. Use the order of operations.', P('a', '3 − 0.4 × 0.5', '=', 1), P('b', '(1.5 − 0.3)²', '=', 1)),
        H(170, 'Show, without a calculator, that 2.5 × 3.7 × 0.4 + 0.125 × 3.7 × 8 = 7.4', P(None, None, None, 2, lines=3)),
    ]},
]}
k4 = {'1': {'a': {'a': '<'}, 'b': {'a': '='}, 'c': {'a': '<'}, 'd': {'a': '>'}},
      '2': {'': {'a': '−3.5, −3.15, −3.105, −3.051 (°C)', 'note': '1 mark for three in the correct order'}},
      '3': {'': {'a': '−1.75'}},
      '4': {'': {'a': 'True, True, False, False', 'note': '2 marks for all four; 1 mark for three correct'}},
      '5': {'a': {'a': 'Nam', 'note': '8.5 is the biggest size, so −8.5 is the smallest number'}, 'b': {'a': 'Lan', 'note': '−8.205 is closest to zero'}},
      '6': {'a': {'a': '0.42'}, 'b': {'a': '0.68'}, 'c': {'a': '0.045'}, 'd': {'a': '4', 'note': '4.00 accepted'}},
      '7': {'a': {'a': '17.02'}, 'b': {'a': '0.1702'}, 'c': {'a': '17.02'}},
      '8': {'': {'a': '117 000 VND', 'note': '45 000 × 2.6. M1 for 45 × 26 = 1170 or a correct method'}},
      '9': {'': {'a': '6.3 m²', 'note': '35 × 18 = 630, 2 decimal places. M1 for 3.5 × 1.8'}},
      '10': {'a': {'a': '20'}, 'b': {'a': '8'}, 'c': {'a': '7'}, 'd': {'a': '90'}},
      '11': {'': {'a': '360 ÷ 12; 36 ÷ 1.2; 0.36 ÷ 0.012 (each = 30)', 'note': '2 marks for all three and no others; 1 mark for two correct and none wrong'}},
      '12': {'': {'a': '12', 'note': '4.2 ÷ 0.35 = 420 ÷ 35. M1 for an equivalent calculation with a whole-number divisor'}},
      '13': {'': {'a': 'Dividing by a number between 0 and 1 gives a bigger answer: 9 ÷ 0.3 = 30 (there are 30 lots of 0.3 in 9).'}},
      '14': {'': {'a': '$44.70', 'note': '15 × 3 − 15 × 0.02 = 45 − 0.30. M1 for 15 × 3 − 15 × 0.02 or equivalent'}},
      '15': {'': {'a': '64', 'note': '6.4 × (7.3 + 2.7) = 6.4 × 10. M1 for 6.4 × 10'}},
      '16': {'a': {'a': '9.2', 'note': '36.8 ÷ 4'}, 'b': {'a': '14.6', 'note': '7.3 × 2'}, 'c': {'a': '9', 'note': '72 ÷ 8'}},
      '17': {'a': {'a': '2.8', 'note': '3 − 0.2'}, 'b': {'a': '1.44', 'note': '1.2²'}},
      '50': {'': {'a': 'e.g. −0.45 has more decimal places than −0.5, but −0.45 > −0.5. Compare the sizes (ignore the signs): the number with the bigger size is further from zero, so it is the smaller number.', 'note': 'B1 a correct counter-example; B1 a correct rule (bigger size = smaller number, or use a number line)'}},
      '90': {'': {'a': 'Mrs Thu pays 2000 VND more', 'note': 'Mrs Thu 18 500 × 2.4 = 44 400 VND; Mr Ba 26 500 × 1.6 = 42 400 VND. M1 one cost correct; M1 both costs; A1 Mrs Thu and 2000 VND'}},
      '130': {'': {'a': '1.6', 'note': 'Work backwards: 9.5 − 1.5 = 8; 8 × 0.2 = 1.6. M1 for 8 seen'}},
      '170': {'': {'a': '2.5 × 0.4 = 1, so the first part is 3.7; 0.125 × 8 = 1, so the second part is 3.7; 3.7 + 3.7 = 7.4', 'note': 'B1 for one pair that makes 1 used; B1 complete'}}}

# ---------------- Unit 5 Angles and constructions ----------------
assert 180 - 71 == 109 and 2 * 45 + 30 + (45 + 15) == 180 and (2 * 45 + 30, 45 + 15) == (120, 60)
assert (180 - 64, 180 - 70) == (116, 110)
assert [x for x in range(1, 180) if x + 4 * x == 180] == [36]
assert 48 + 67 == 115 and 121 - 39 == 82 and 54 + 71 == 125 and [z for z in range(1, 90) if 2 * z + z == 90] == [30] and 90 + 60 == 180 - 30 == 150
x = 40; assert (x + 15) + 2 * x == 135 and max(x + 15, 2 * x, 180 - 135) == 80
assert 10 / 2 == 5 and 34 * 2 == 68 and 60 / 2 / 2 == 15 and 4 + 5 == 9
u5 = {'unit': 'stage18-unit05', 'title': 'Angles and Constructions', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Parallel lines', 'code': '8Gg.01', 'qs': [
        Q(1, 'The diagram shows two parallel lines crossed by a straight line. Put a tick in the correct box for each statement.', P(tf=['Angle a and angle e are corresponding angles.', 'Angle c and angle f are alternate angles.', 'Angle b and angle d are vertically opposite angles.', 'Angle b is equal to angle g.'], m=2),
          fig={'kind': 'parallel', 'labels': {'a': 'a', 'b': 'b', 'c': 'c', 'd': 'd', 'e': 'e', 'f': 'f', 'g': 'g', 'h': 'h'}}),
        Q(2, 'The lines with arrows are parallel.', P('a', 'Work out the size of angle x. Give a reason.', ['x =', 'Reason:'], 2), P('b', 'Work out the size of angle y. Give a reason.', ['y =', 'Reason:'], 2),
          fig={'kind': 'parallel', 'labels': {'c': '71°', 'e': 'x', 'h': 'y'}}),
        Q(3, 'The lines with arrows are parallel. The two marked angles are co-interior angles.', P('a', 'Work out the value of x.', 'x =', 2, lines=2), P('b', 'Write down the size of the smaller marked angle.', 'Answer:', 1, unit='°'),
          fig={'kind': 'parallel', 'labels': {'d': '2x + 30', 'e': 'x + 15'}}),
        Q(4, 'ABCD is a trapezium. AB is parallel to DC. Angle D = 64° and angle C = 70°.', P('a', 'Work out angle A.', 'A =', 1, unit='°'), P('b', 'Work out angle B.', 'B =', 1, unit='°'), P('c', 'Explain why angle A + angle D = 180°.', None, 1, lines=2),
          fig={'kind': 'shape', 'pts': [[0, 0], [7, 0], [5.908, 3], [1.463, 3]], 'v': ['D', 'C', 'B', 'A'], 'ang': ['64°', '70°', '', '']}),
        H(40, 'A straight line crosses two parallel lines and makes eight angles. One of the eight angles is 4 times the size of another one of the eight angles.\nFind the size of the smaller of these two angles. Explain your reasoning.', P(None, None, 'Answer:', 2, unit='°', lines=3)),
    ]},
    {'k': 'B', 'title': 'The exterior angle of a triangle', 'code': '8Gg.02', 'qs': [
        Q(5, 'Work out the size of each angle marked ?.', P('a', None, '? =', 1, unit='°', fig={'kind': 'shape', 'pts': tri(48, 67), 'ang': ['48°', '67°', ''], 'ext': {'side': [0, 2], 'v': 'D', 'ang': '?'}}),
          P('b', None, '? =', 1, unit='°', fig={'kind': 'shape', 'pts': tri(39, 82), 'ang': ['39°', '?', ''], 'ext': {'side': [0, 2], 'v': 'D', 'ang': '121°'}})),
        Q(6, 'In triangle PQR, angle P = 54° and angle Q = 71°. The side QR is extended to the point S.\nWork out angle PRS. Give a reason for your answer.', P(None, None, ['Angle PRS =', 'Reason:'], 2, lines=1)),
        Q(7, 'In triangle XYZ, angle X = 90° and angle Y is twice the size of angle Z. Work out the exterior angle at Z.', P(None, None, 'Answer:', 2, unit='°', lines=2)),
        Q(8, 'The diagram shows a triangle with one side extended.', P('a', 'Work out the value of x.', 'x =', 2, lines=2), P('b', 'Write down the size of the largest interior angle of the triangle.', 'Answer:', 1, unit='°'),
          fig={'kind': 'shape', 'pts': tri(55, 80), 'ang': ['x + 15', '2x', ''], 'ext': {'side': [0, 2], 'v': 'D', 'ang': '135°'}}),
        Q(9, 'Put a tick in the correct box for each statement about any triangle.', P(tf=['An exterior angle can be obtuse.', 'An exterior angle is equal to the interior angle next to it.', 'An exterior angle is bigger than each of the two interior opposite angles.', 'An exterior angle and the interior angle next to it add up to 180°.'], m=2)),
        H(90, 'A triangle has one exterior angle at each corner. Explain why at least two of these three exterior angles must be obtuse.', P(None, None, None, 2, lines=3)),
    ]},
    {'k': 'C', 'title': 'Constructions', 'code': '8Gg.03', 'qs': [
        Q(10, 'A phone mast must be the same distance from village A and village B. Which construction shows all the possible places for the mast? Draw a ring around your answer.', P(ring=['angle bisector of A', 'perpendicular bisector of AB', 'circle with centre A', 'line parallel to AB'], m=1)),
        Q(11, 'AB = 10 cm. Lam constructs the perpendicular bisector of AB. It crosses AB at M. P is a point on the perpendicular bisector and PA = 8 cm.', P('a', 'Write down the length of AM.', 'AM =', 1, unit='cm'), P('b', 'Write down the length of PB.', 'PB =', 1, unit='cm'), P('c', 'Write down the size of angle PMA.', 'Angle PMA =', 1, unit='°'),
          fig={'kind': 'shape', 'pts': [[0, 0], [8, 0]], 's': ['10 cm'], 'v': ['A', 'B']}),
        Q(12, 'Angles and bisectors.', P('a', 'Minh bisects angle PQR. Each of the two new angles is 34°. What was the size of angle PQR?', 'Answer:', 1, unit='°'),
          P('b', 'Thu constructs an angle of 60° with ruler and compasses. She bisects it, then bisects one of the halves. Draw a ring around the size of the smallest angle she has made.', None, 1, ring=['10°', '15°', '20°', '30°'])),
        Q(13, 'Vy says, “I can construct a triangle with sides of 4 cm, 5 cm and 9 cm, because 4 + 5 = 9.” Explain why Vy is wrong.', P(None, None, None, 1, lines=2)),
        Q(14, 'These are the steps to construct the bisector of an angle, in the wrong order.', P('a', 'Write the letters in the correct order.', 'Order:', 1), P('b', 'In step C, why must the compass width stay the same for both arcs?', None, 1, lines=2),
          table={'head': ['Step', 'Instruction'], 'rows': [['A', 'Draw a straight line from the corner of the angle through the point where the two arcs cross.'], ['B', 'Put the compass point on the corner of the angle and draw an arc that cuts both arms.'], ['C', 'Keep the same compass width. Draw an arc from each point where the first arc cuts an arm, so that the two arcs cross.']]}),
        Q(15, 'Kim is told to construct triangle XYZ with XY = 7 cm, angle X = 90° and XZ = 5 cm. Draw a ring around the type of information Kim is given.', P(ring=['SSS', 'SAS', 'ASA', 'RHS'], m=1)),
        H(150, 'Points A and B are 8 cm apart. Point P is 5 cm from A and 5 cm from B. Point Q is also 5 cm from A and 5 cm from B, on the other side of AB. M is the midpoint of AB.\nExplain why P, M and Q all lie on one straight line, and name this line.', P(None, None, None, 2, lines=3)),
    ]},
]}
k5 = {'1': {'': {'a': 'True, False, True, False', 'note': 'c and f are co-interior; b is obtuse and g is acute. 2 marks for all four; 1 mark for three correct'}},
      '2': {'a': {'a': 'x = 71°; alternate angles are equal', 'note': '1 mark value, 1 mark reason'}, 'b': {'a': 'y = 109°; angles on a straight line add to 180° (180 − 71)', 'note': '1 mark value, 1 mark reason (any correct chain of reasons)'}},
      '3': {'a': {'a': 'x = 45', 'note': '(2x + 30) + (x + 15) = 180, so 3x = 135. M1 for the equation'}, 'b': {'a': '60°', 'note': 'x + 15 = 60; the other angle is 120°'}},
      '4': {'a': {'a': '116°'}, 'b': {'a': '110°'}, 'c': {'a': 'A and D are co-interior angles between the parallel lines AB and DC, so they add up to 180°.'}},
      '5': {'a': {'a': '115°', 'note': '48 + 67'}, 'b': {'a': '82°', 'note': '121 − 39'}},
      '6': {'': {'a': '125°; the exterior angle equals the sum of the two interior opposite angles (54 + 71)', 'note': '1 mark value, 1 mark reason'}},
      '7': {'': {'a': '150°', 'note': 'Y + Z = 90, so 3 × Z = 90 and Z = 30°, Y = 60°. Exterior angle at Z = X + Y = 90 + 60 (or 180 − 30). M1 for Z = 30'}},
      '8': {'a': {'a': 'x = 40', 'note': '(x + 15) + 2x = 135, so 3x = 120. M1 for the equation'}, 'b': {'a': '80°', 'note': 'angles 55°, 80°, 45°'}},
      '9': {'': {'a': 'True, False, True, True', 'note': '2 marks for all four; 1 mark for three correct'}},
      '10': {'': {'a': 'The perpendicular bisector of AB'}},
      '11': {'a': {'a': '5 cm'}, 'b': {'a': '8 cm', 'note': 'every point on the perpendicular bisector is the same distance from A and B'}, 'c': {'a': '90°'}},
      '12': {'a': {'a': '68°'}, 'b': {'a': '15°', 'note': '60 → 30 → 15'}},
      '13': {'': {'a': '4 + 5 is only equal to 9: the 4 cm and 5 cm sides would lie flat along the 9 cm side, so they do not make a triangle. The two shorter sides must add up to more than the longest side.'}},
      '14': {'a': {'a': 'B, C, A'}, 'b': {'a': 'So the crossing point is the same distance from both arms; then the line cuts the angle into two equal halves.'}},
      '15': {'': {'a': 'SAS', 'note': 'the 90° angle is between the two given sides (not RHS: no hypotenuse is given)'}},
      '40': {'': {'a': '36°', 'note': 'The angles are not equal, so one is acute and one is obtuse, and they add to 180°: x + 4x = 180, x = 36. M1 for x + 4x = 180'}},
      '90': {'': {'a': 'The interior angles add to 180°, so at most one is 90° or more; at least two interior angles are acute, and the exterior angle next to an acute angle is 180° − (acute) > 90°.', 'note': 'B1 at least two acute interior angles; B1 exterior = 180° − interior'}},
      '150': {'': {'a': 'P, M and Q are each the same distance from A and from B, so they all lie on the perpendicular bisector of AB.', 'note': 'B1 equidistant from A and B; B1 perpendicular bisector named'}}}

# ---------------- Unit 6 Collecting data ----------------
assert 1500 // 50 == 30 and (7 + 30, 7 + 60) == (37, 67)
yr = [180, 150, 120, 150]; assert [v * 40 // sum(yr) for v in yr] == [12, 10, 8, 10] and all(v * 40 % sum(yr) == 0 for v in yr)
assert Fr(18, 50) * 800 == 288 and 84 / Fr(12, 30) == 210
u6 = {'unit': 'stage18-unit06', 'title': 'Collecting Data', 'minutes': 45, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Data collection', 'code': '8Ss.01', 'qs': [
        Q(1, 'Write whether each type of data is categorical, discrete or continuous.', P('a', 'the number of brothers and sisters a student has', 'Answer:', 1), P('b', 'the time a student takes to walk to school', 'Answer:', 1),
          P('c', 'a student’s favourite fruit', 'Answer:', 1), P('d', 'the mass of a watermelon', 'Answer:', 1)),
        Q(2, 'Is each of these primary data or secondary data?', P('a', 'Phuong counts the cars that pass the school gate in one hour.', 'Answer:', 1), P('b', 'Duc uses rainfall figures for Da Nang from a government website.', 'Answer:', 1),
          P('c', 'A class measures the hand spans of its own students.', 'Answer:', 1)),
        Q(3, 'Thao writes this question for her questionnaire:\n“Most students think the school library should open on Saturdays. Do you agree?”', P('a', 'Explain why this is not a good question.', None, 1, lines=2), P('b', 'Write a better question. Include response boxes.', None, 2, lines=3)),
        Q(4, 'Here is a question from a survey.\n“How much pocket money do you get each week?”\n☐ 0–20 000 VND    ☐ 20 000–50 000 VND    ☐ 50 000–100 000 VND\nWrite down two problems with the response boxes.', P(None, None, ['1:', '2:'], 2, lines=2)),
        Q(5, 'Kiet wants to find out how many buses pass the market each hour. Draw a ring around the best method.', P(ring=['questionnaire', 'observation', 'experiment', 'old records'], m=1)),
        Q(6, 'Khanh wants to investigate this question: “Do Year 8 students spend more time on homework each week than Year 6 students?”', P('a', 'Write down the data Khanh needs to collect.', None, 1, lines=2), P('b', 'Is this data discrete or continuous?', 'Answer:', 1),
          P('c', 'Khanh tests her questionnaire on five students first. Give one reason why this is a good idea.', None, 1, lines=2)),
        Q(7, 'Hien measures the heights of 40 bean plants. The shortest is 12.0 cm and the tallest is 29.5 cm. She thinks about four ways to group the heights, h cm.', P('a', 'Draw a ring around the best set of groups.', None, 1, ring=['A', 'B', 'C', 'D']), P('b', 'Explain what is wrong with set A.', None, 1, lines=2),
          table={'head': ['Set', 'Groups'], 'rows': [['A', '10–15,  15–20,  20–25,  25–30'], ['B', '10 ≤ h < 15,  15 ≤ h < 20,  20 ≤ h < 25,  25 ≤ h < 30'], ['C', '12 ≤ h < 18,  19 ≤ h < 25,  26 ≤ h < 30'], ['D', '10 ≤ h ≤ 20,  20 ≤ h ≤ 30']]}),
        H(70, 'Mr Tam wants to find out whether students who live further from school arrive at school later.\nWrite two linked questions he could ask the students. Give suitable response boxes for one of your questions.', P(None, None, None, 3, lines=5)),
    ]},
    {'k': 'B', 'title': 'Sampling', 'code': '8Ss.02', 'qs': [
        Q(8, 'A school has 900 students. Hiep asks 60 of the students what they think of the school uniform.', P('a', 'What is the population?', 'Answer:', 1), P('b', 'What is the sample size?', 'Answer:', 1)),
        Q(9, 'Name the type of sample: random, systematic, stratified or convenience.', P('a', 'Every 10th name on an alphabetical list is chosen.', 'Answer:', 1), P('b', 'Names are written on cards, mixed in a box and drawn out.', 'Answer:', 1),
          P('c', 'Each class is sampled in proportion to its size.', 'Answer:', 1), P('d', 'A student asks the friends sitting nearby.', 'Answer:', 1)),
        Q(10, 'A shop has a list of 1500 customers. It takes a systematic sample of 50 customers.', P('a', 'Every how many customers on the list should be chosen?', 'Answer: every', 1), P('b', 'The first customer chosen is number 7 on the list. Write down the numbers of the next two customers chosen.', 'Answer:', 1)),
        Q(11, 'A school takes a stratified sample of 40 students by year group. The table shows the number of students in each year. Work out how many students from each year should be in the sample.', P(None, None, ['Year 6:', 'Year 7:', 'Year 8:', 'Year 9:'], 3, lines=2),
          table={'head': ['Year', 'Year 6', 'Year 7', 'Year 8', 'Year 9'], 'rows': [['Number of students', '180', '150', '120', '150']]}),
        Q(12, 'To find out how often people in her town use the bus, Quynh asks 50 people who are waiting at a bus stop.', P('a', 'Explain why her sample is biased.', None, 1, lines=2), P('b', 'Describe a better way for Quynh to choose her sample.', None, 1, lines=2)),
        Q(13, 'Put a tick in the correct box for each statement.', P(tf=['A larger sample usually gives more reliable results.', 'A sample is biased if every member of the population has the same chance of being chosen.', 'A census collects data from every member of the population.', 'A sample of 5 students is enough to represent a school of 1000 students.'], m=2)),
        Q(14, 'In a random sample of 50 students from a school, 18 cycle to school. There are 800 students in the school. Estimate how many students in the school cycle to school.', P(None, None, 'Answer:', 2, lines=2)),
        H(140, 'A badminton club has adult members and junior members. A stratified sample of 30 members has 18 adults and 12 juniors. The club has 84 junior members.\nHow many members does the club have altogether? Show your working.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
]}
k6 = {'1': {'a': {'a': 'Discrete (it is counted)'}, 'b': {'a': 'Continuous (it is measured)'}, 'c': {'a': 'Categorical (it is a word)'}, 'd': {'a': 'Continuous (it is measured)'}},
      '2': {'a': {'a': 'Primary (collected first-hand)'}, 'b': {'a': 'Secondary (it already exists)'}, 'c': {'a': 'Primary (collected first-hand)'}},
      '3': {'a': {'a': 'It is a leading question: telling people what most students think pushes them to answer “yes”.'}, 'b': {'a': 'e.g. “Would you like the school library to open on Saturdays?” ☐ Yes ☐ No ☐ Not sure', 'note': '1 mark for a neutral question, 1 mark for response boxes that cover every answer'}},
      '4': {'': {'a': 'The boxes overlap (20 000 and 50 000 are in two boxes); there is no box for more than 100 000 VND.', 'note': '1 mark each'}},
      '5': {'': {'a': 'Ring: observation'}},
      '6': {'a': {'a': 'The time each student spends on homework in a week, and which year (6 or 8) the student is in.', 'note': 'time and year group both needed'}, 'b': {'a': 'Continuous (time is measured)'},
            'c': {'a': 'To find and fix questions that are unclear, missing boxes or overlaps before the real survey.'}},
      '7': {'a': {'a': 'B'}, 'b': {'a': 'The groups overlap: a height such as 15 cm fits in two groups.'}},
      '8': {'a': {'a': 'All 900 students in the school'}, 'b': {'a': '60'}},
      '9': {'a': {'a': 'Systematic sample'}, 'b': {'a': 'Random sample'}, 'c': {'a': 'Stratified sample'}, 'd': {'a': 'Convenience sample'}},
      '10': {'a': {'a': '30th', 'note': '1500 ÷ 50'}, 'b': {'a': '37 and 67'}},
      '11': {'': {'a': 'Year 6: 12, Year 7: 10, Year 8: 8, Year 9: 10', 'note': 'Total 600, so 40/600 = 1/15 of each year. M1 for 1/15 or 180 × 40 ÷ 600; 3 marks all four, 2 marks for two or three correct'}},
      '12': {'a': {'a': 'Everyone asked already uses the bus; people who never use the bus are left out.'}, 'b': {'a': 'e.g. choose people at random from the whole town (a list of all residents), not only at a bus stop.'}},
      '13': {'': {'a': 'True, False, True, False', 'note': '2 marks for all four; 1 mark for three correct'}},
      '14': {'': {'a': '288', 'note': '18/50 × 800. M1 for 18/50 (36%) used'}},
      '70': {'': {'a': 'e.g. “How far do you live from school?” ☐ less than 1 km ☐ 1 km to less than 3 km ☐ 3 km to less than 5 km ☐ 5 km or more; and “What time did you arrive at school today?”',
                   'note': 'B1 distance question; B1 arrival-time question; B1 response boxes that do not overlap and cover every answer'}},
      '140': {'': {'a': '210', 'note': 'Juniors are 12/30 = 2/5 of the club, so 84 ÷ 2/5 = 210 (or 84 ÷ 12 × 30). M1 for 12/30 used with 84'}}}

# ---------------- Unit 7 Fractions ----------------
assert Fr(7, 20) == D('0.35') and Fr(5, 8) == D('0.625') and Fr(2, 9) == Fr(2, 9) and str(Fr(4, 11) * 99) == '36' and Fr(2, 9) * 9 == 2
assert [f for f in ('3/16', '5/12', '9/30', '7/28', '2/15') if terminates(Fr(f))] == ['3/16', '9/30', '7/28']
assert Fr(21, 60) == Fr(7, 20) and terminates(Fr(21, 60)) and Fr(21, 66) == Fr(7, 22) and not terminates(Fr(21, 66))
assert Fr(4, 7) < Fr(3, 5) and Fr(-5, 6) < Fr(-7, 9) and D('2.4') > D('2.375') == D(3) / 8 + 2
vals = {'−1 1/4': mx('−1 1/4'), '−1.3': Fr(-13, 10), '−1 2/7': mx('−1 2/7'), '−6/5': Fr(-6, 5)}; assert sorted(vals, key=vals.get) == ['−1.3', '−1 2/7', '−1 1/4', '−6/5']
assert [k for k in range(1, 15) if Fr(2, 3) < Fr(k, 15) < Fr(4, 5)] == [11]
assert mx('5 7/8') - mx('2 1/6') == mx('3 17/24') and mx('7 2/5') - mx('3 3/4') == mx('3 13/20') and 6 - mx('3 5/8') == mx('2 3/8') and mx('3 1/2') - mx('1 5/6') == mx('1 2/3')
assert [k for k in range(1, 6) if 5 + Fr(k, 6) - mx('2 3/4') == mx('3 1/12')] == [5]
assert 7 * Fr(2, 3) == mx('4 2/3') and 5 * mx('3 1/4') == mx('16 1/4') and 8 * mx('2 5/6') == mx('22 2/3') and 6 * mx('2 3/8') == mx('14 1/4')
assert 8 * mx('3 3/4') == 30 and 6 * mx('3 3/4') == mx('22 1/2')
assert 4 / Fr(1, 5) == 20 and 6 / Fr(2, 3) == 9 and 5 / Fr(3, 4) == mx('6 2/3') and math.floor(7 / Fr(3, 5)) == 11 and 7 / Fr(3, 5) == mx('11 2/3')
assert 3 / Fr(1, 4) * Fr(2, 5) == mx('4 4/5') and mx('4 4/5') / Fr(2, 5) == 12
assert Fr(2, 9) * 13 + Fr(2, 9) * 5 == 4 and Fr(5, 8) * 7 * 16 == 70 and Fr(1, 3) + Fr(1, 2) * Fr(2, 3) == Fr(2, 3) and Fr(4, 7) * 13 + Fr(3, 7) * 13 == 13
assert Fr(4, 9) * mx('7 1/4') - Fr(4, 9) * mx('2 1/2') + Fr(4, 9) * mx('4 1/4') == 4
u7 = {'unit': 'stage18-unit07', 'title': 'Fractions', 'minutes': 55, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Fractions and recurring decimals', 'code': '8Nf.05', 'qs': [
        Q(1, 'Write each fraction as a decimal. Use dot notation for recurring decimals.', P('a', '7/20', '=', 1, lines=1), P('b', '5/8', '=', 1, lines=1), P('c', '2/9', '=', 1, lines=1), P('d', '4/11', '=', 1, lines=1)),
        Q(2, 'Draw a ring around each fraction that is equal to a terminating decimal.', P(ring=['3/16', '5/12', '9/30', '7/28', '2/15'], ringAll=True, m=2)),
        H(20, 'Without dividing, explain why 21/60 is equal to a terminating decimal but 21/66 is equal to a recurring decimal.', P(None, None, None, 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Ordering fractions', 'code': '8Nf.06', 'qs': [
        Q(3, 'Write < or > in each box.', P('a', '4/7 ☐ 3/5', '☐ =', 1, lines=1), P('b', '−5/6 ☐ −7/9', '☐ =', 1, lines=1), P('c', '2.4 ☐ 2 3/8', '☐ =', 1, lines=1)),
        Q(4, 'Write these numbers in order of size, smallest first.\n−1 1/4    −1.3    −1 2/7    −6/5', P(None, None, 'Answer:', 2, lines=2)),
        H(40, 'Find the fraction with a denominator of 15 that lies between 2/3 and 4/5. Show how you know there is only one.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'C', 'title': 'Subtracting mixed numbers', 'code': '8Nf.07', 'qs': [
        Q(5, 'Work out. Give each answer as a mixed number in its simplest form.', P('a', '5 7/8 − 2 1/6', '=', 1, lines=2), P('b', '7 2/5 − 3 3/4', '=', 2, lines=2), P('c', '6 − 3 5/8', '=', 1, lines=1)),
        Q(6, 'A bag holds 3 1/2 kg of rice. Bich uses 1 5/6 kg of the rice. How much rice is left? Give your answer in its simplest form.', P(None, None, 'Answer:', 2, unit='kg', lines=2)),
        H(60, 'Find the missing number.\n5 ☐/6 − 2 3/4 = 3 1/12', P(None, None, '☐ =', 2, lines=3)),
    ]},
    {'k': 'D', 'title': 'Multiplying an integer by a mixed number', 'code': '8Nf.08', 'qs': [
        Q(7, 'Work out. Give each answer as a mixed number in its simplest form.', P('a', '7 × 2/3', '=', 1, lines=1), P('b', '5 × 3 1/4', '=', 1, lines=1), P('c', '8 × 2 5/6', '=', 2, lines=2)),
        Q(8, 'A noodle shop uses 2 3/8 kg of noodles each day. How many kilograms of noodles does it use in 6 days?', P(None, None, 'Answer:', 2, unit='kg', lines=2)),
        H(80, 'Explain why 8 × 3 3/4 is a whole number but 6 × 3 3/4 is not. Show your working.', P(None, None, None, 2, lines=3)),
    ]},
    {'k': 'E', 'title': 'Dividing an integer by a fraction', 'code': '8Nf.09', 'qs': [
        Q(9, 'Work out. Give each answer in its simplest form.', P('a', '4 ÷ 1/5', '=', 1), P('b', '6 ÷ 2/3', '=', 1, lines=1), P('c', '5 ÷ 3/4', '=', 1, lines=1)),
        Q(10, 'A teacher has 7 m of ribbon. Each prize needs 3/5 m of ribbon. How many prizes can the teacher wrap?', P(None, None, 'Answer:', 2, lines=2)),
        H(100, 'Find the missing number. Give your answer as a mixed number.\n☐ ÷ 2/5 = 3 ÷ 1/4', P(None, None, '☐ =', 2, lines=3)),
    ]},
    {'k': 'F', 'title': 'Making fraction calculations easier', 'code': '8Nf.10', 'qs': [
        Q(11, 'Work out. Use a quick method.', P('a', '2/9 × 13 + 2/9 × 5', '=', 1, lines=1), P('b', '5/8 × 7 × 16', '=', 1, lines=1), P('c', '1/3 + 1/2 × 2/3', '=', 1, lines=1)),
        Q(12, 'Explain why 4/7 × 13 + 3/7 × 13 = 13 without working out either multiplication.', P(None, None, None, 2, lines=2)),
        H(120, 'Work out 4/9 × 7 1/4 − 4/9 × 2 1/2 + 4/9 × 4 1/4\nShow your method.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
]}
k7 = {'1': {'a': {'a': '0.35'}, 'b': {'a': '0.625'}, 'c': {'a': '0.2' + DOT, 'note': '0.222…'}, 'd': {'a': '0.3' + DOT + '6' + DOT, 'note': '0.3636…'}},
      '2': {'': {'a': '3/16; 9/30; 7/28', 'note': '9/30 = 3/10 and 7/28 = 1/4. 2 marks for all three and no others; 1 mark for two correct and none wrong'}},
      '3': {'a': {'a': '<', 'note': '20/35 < 21/35'}, 'b': {'a': '<', 'note': '5/6 = 15/18 is the bigger size'}, 'c': {'a': '>', 'note': '2 3/8 = 2.375'}},
      '4': {'': {'a': '−1.3, −1 2/7, −1 1/4, −6/5 (in that order)', 'note': '−1.3, −1.285…, −1.25, −1.2. 1 mark for three in the correct order'}},
      '5': {'a': {'a': '3 17/24'}, 'b': {'a': '3 13/20', 'note': '7 8/20 − 3 15/20 = 6 28/20 − 3 15/20. M1 for a correct common denominator'}, 'c': {'a': '2 3/8'}},
      '6': {'': {'a': '1 2/3 kg', 'note': '3 3/6 − 1 5/6 = 2 9/6 − 1 5/6 = 1 4/6. M1 for a correct method with sixths'}},
      '7': {'a': {'a': '4 2/3'}, 'b': {'a': '16 1/4'}, 'c': {'a': '22 2/3', 'note': '8 × 2 + 8 × 5/6 = 16 + 6 2/3. M1 for partitioning or 136/6'}},
      '8': {'': {'a': '14 1/4 kg', 'note': '6 × 2 + 6 × 3/8 = 12 + 2 1/4. M1 for a correct method'}},
      '9': {'a': {'a': '20'}, 'b': {'a': '9'}, 'c': {'a': '6 2/3', 'note': '5 × 4/3 = 20/3'}},
      '10': {'': {'a': '11', 'note': '7 ÷ 3/5 = 35/3 = 11 2/3, so 11 whole prizes. M1 for 35/3 or 11 2/3'}},
      '11': {'a': {'a': '4', 'note': '2/9 × 18'}, 'b': {'a': '70', 'note': '5/8 × 16 = 10'}, 'c': {'a': '2/3', 'note': '1/3 + 1/3'}},
      '12': {'': {'a': '4/7 × 13 + 3/7 × 13 = (4/7 + 3/7) × 13 = 1 × 13 = 13', 'note': 'B1 common factor 13 taken out; B1 4/7 + 3/7 = 1'}},
      '20': {'': {'a': '21/60 = 7/20 and 20 = 2² × 5 has only 2s and 5s, so it terminates; 21/66 = 7/22 and 22 = 2 × 11 has the prime factor 11, so it recurs.', 'note': 'B1 each fraction, simplified, with the prime-factor reason'}},
      '40': {'': {'a': '11/15', 'note': '2/3 = 10/15 and 4/5 = 12/15, so 11/15 is the only fifteenth between them. M1 for 10/15 and 12/15'}},
      '60': {'': {'a': '5', 'note': '3 1/12 + 2 3/4 = 3 1/12 + 2 9/12 = 5 10/12 = 5 5/6. M1 for adding back'}},
      '80': {'': {'a': '8 × 15/4 = 120/4 = 30 (whole); 6 × 15/4 = 90/4 = 22 1/2 (not whole)', 'note': '8 is a multiple of 4 but 6 is not. B1 each calculation'}},
      '100': {'': {'a': '4 4/5', 'note': '3 ÷ 1/4 = 12, so ☐ = 12 × 2/5 = 24/5. M1 for 12'}},
      '120': {'': {'a': '4', 'note': '4/9 × (7 1/4 − 2 1/2 + 4 1/4) = 4/9 × 9. M1 for the common factor taken out'}}}

# ---------------- Unit 8 Shapes and symmetry ----------------
pg = [(1, 0), (5, 0), (6, 3), (2, 3)]
vec = lambda a, b: (b[0] - a[0], b[1] - a[1])
assert vec(pg[0], pg[1]) == vec(pg[3], pg[2]) and vec(pg[1], pg[2]) == vec(pg[0], pg[3])   # opposite sides equal and parallel
assert 4**2 != 1**2 + 3**2 and vec(pg[0], pg[1])[0] * vec(pg[1], pg[2])[0] + vec(pg[0], pg[1])[1] * vec(pg[1], pg[2])[1] != 0   # not a rhombus, no right angle
assert D('3.14') * 10 == D('31.4') and 3 * 9 == 27 and 2 * Fr(22, 7) * 21 == 132 and D('62.8') / D('3.14') == 20 and 2 * D('4.5') == 9
assert D('3.14') * 50 * 100 / 100 == 157 and 2 * 6 == 12 and 15 - 12 == 3
n = 6; assert (n + 2, 3 * n, 2 * n) == (8, 18, 12)
assert 2 - 7 - 10 == -15 and 7 + 10 - 15 == 2 and 6 + 8 - 13 == 1 and 5 + 6 - 9 == 2
b = 11 - 1; assert (2 * b, b + 1) == (20, 11) and 11 + 11 - 20 == 2
u8 = {'unit': 'stage18-unit08', 'title': 'Shapes and Symmetry', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Quadrilaterals and polygons', 'code': '8Gg.04', 'qs': [
        Q(1, 'Put a tick in the correct box for each statement.', P(tf=['Every square is a rhombus.', 'Every rectangle is a square.', 'Every rhombus is a parallelogram.', 'Every kite has two pairs of parallel sides.'], m=2)),
        Q(2, 'Write down', P('a', 'the number of lines of symmetry of a regular hexagon', 'Answer:', 1), P('b', 'the order of rotational symmetry of a parallelogram that is not a rectangle or a rhombus', 'Answer:', 1),
          P('c', 'the number of lines of symmetry of a rhombus that is not a square', 'Answer:', 1), P('d', 'the order of rotational symmetry of a regular nonagon (9 sides)', 'Answer:', 1)),
        Q(3, 'Write down the most specific name of each quadrilateral.', P('a', 'Its diagonals are equal in length and cut each other in half, but they are not perpendicular.', 'Answer:', 1),
          P('b', 'Its diagonals are perpendicular, and only one of the diagonals is cut in half by the other.', 'Answer:', 1)),
        Q(4, 'Draw a ring around the quadrilateral that has exactly one line of symmetry.', P(ring=['square', 'kite', 'parallelogram', 'rhombus'], m=1)),
        Q(5, 'Put a tick in the correct box for each statement.', P(tf=['The diagonals of a rhombus are perpendicular.', 'The diagonals of every rectangle are perpendicular.', 'The diagonals of a parallelogram cut each other in half.', 'The diagonals of every kite are equal in length.'], m=2)),
        Q(6, 'The quadrilateral ABCD is drawn on the grid.', P(None, 'Write down the most specific name of ABCD. Explain how you know.', ['Name:', 'Reason:'], 2, lines=2),
          fig={'kind': 'coord', 'x': [0, 7], 'y': [0, 5], 'polys': [{'pts': [[1, 0], [5, 0], [6, 3], [2, 3]]}], 'points': [{'x': 1, 'y': 0, 'l': 'A'}, {'x': 5, 'y': 0, 'l': 'B'}, {'x': 6, 'y': 3, 'l': 'C'}, {'x': 2, 'y': 3, 'l': 'D'}]}),
        H(60, 'A quadrilateral has rotational symmetry of order 2 and exactly two lines of symmetry. Its diagonals are not equal in length.\nWrite down the name of the quadrilateral. Explain why it cannot be a rectangle.', P(None, None, ['Name:', 'Reason:'], 2, lines=2)),
    ]},
    {'k': 'B', 'title': 'The circumference of a circle', 'code': '8Gg.05', 'qs': [
        Q(7, 'Circumferences.', P('a', 'A circle has a diameter of 10 cm. Use π = 3.14 to work out its circumference.', 'C =', 1, unit='cm', fig={'kind': 'circle', 'd': '10 cm'}),
          P('b', 'A round pond has a diameter of 9 m. Use π ≈ 3 to estimate the distance around the pond.', 'Answer:', 1, unit='m')),
        Q(8, 'A round tray has a radius of 21 cm. Use π = 22/7 to work out the circumference of the tray.', P(None, None, 'C =', 2, unit='cm', lines=2), fig={'kind': 'circle', 'r': '21 cm'}),
        Q(9, 'A circular flower bed has a circumference of 62.8 m. Use π = 3.14.', P('a', 'Work out the diameter of the flower bed.', 'd =', 1, unit='m', lines=1), P('b', 'Write down its radius.', 'r =', 1, unit='m')),
        Q(10, 'A coin has a radius of 4.5 mm. Write its circumference in terms of π.', P(None, None, 'C =', 1, unit='mm')),
        Q(11, 'A bicycle wheel has a diameter of 50 cm. Use π = 3.14. How far does the bicycle travel when the wheel turns 100 times? Give your answer in metres.', P(None, None, 'Answer:', 2, unit='m', lines=2)),
        H(110, 'Circle A has a radius of 6 cm. Circle B has a diameter of 15 cm.\nShow that the circumference of circle B is 3π cm longer than the circumference of circle A.', P(None, None, None, 2, lines=3)),
    ]},
    {'k': 'C', 'title': '3D shapes', 'code': '8Gg.06', 'qs': [
        Q(12, 'The picture shows a hexagonal prism. Write down the number of', P('a', 'faces', 'Answer:', 1), P('b', 'edges', 'Answer:', 1), P('c', 'vertices', 'Answer:', 1), fig={'kind': 'solid3', 'shape': 'prism', 'n': 6}),
        Q(13, 'A solid with flat faces has 7 faces and 10 vertices. Use F + V − E = 2 to work out the number of edges.', P(None, None, 'E =', 2, lines=2)),
        Q(14, 'Name each solid.', P('a', 'Its plan is a square. Its front elevation and its side elevation are both triangles.', 'Answer:', 1), P('b', 'Its plan is a circle. Its front elevation is a triangle.', 'Answer:', 1)),
        Q(15, 'Hùng counts a solid. He writes F = 6, V = 8 and E = 13. Use Euler’s rule to show that Hùng has made a mistake.', P(None, None, None, 1, lines=2)),
        Q(16, 'A solid has 5 faces, 9 edges and 6 vertices. Two of its faces are triangles. Name the solid.', P(None, None, 'Answer:', 1)),
        Q(17, 'A cuboid is 5 cm long, 3 cm wide and 2 cm high. It stands on a table on its 5 cm by 3 cm face. Its front face is 5 cm wide. Write down the shape and the measurements of', P('a', 'its plan', 'Answer:', 1), P('b', 'its front elevation', 'Answer:', 1), P('c', 'its side elevation', 'Answer:', 1)),
        H(170, 'A pyramid has 11 faces.\nWork out the number of edges and the number of vertices. Show that your answers fit F + V − E = 2.', P(None, None, ['E =', 'V ='], 2, lines=3)),
    ]},
]}
k8 = {'1': {'': {'a': 'True, False, True, False', 'note': '2 marks for all four; 1 mark for three correct'}},
      '2': {'a': {'a': '6'}, 'b': {'a': '2'}, 'c': {'a': '2', 'note': 'the two diagonals'}, 'd': {'a': '9'}},
      '3': {'a': {'a': 'Rectangle (not a square)'}, 'b': {'a': 'A kite'}},
      '4': {'': {'a': 'kite'}},
      '5': {'': {'a': 'True, False, True, False', 'note': '2 marks for all four; 1 mark for three correct'}},
      '6': {'': {'a': 'Parallelogram: both pairs of opposite sides are parallel (AB and DC go 4 right; BC and AD go 1 right, 3 up), but the sides are not all equal and there are no right angles.', 'note': '1 mark name, 1 mark reason'}},
      '7': {'a': {'a': '31.4 cm'}, 'b': {'a': '27 m'}},
      '8': {'': {'a': '132 cm', 'note': '2 × 22/7 × 21 (or 22/7 × 42). M1 for a correct formula with r = 21'}},
      '9': {'a': {'a': '20 m', 'note': '62.8 ÷ 3.14'}, 'b': {'a': '10 m'}},
      '10': {'': {'a': '9π mm'}},
      '11': {'': {'a': '157 m', 'note': 'One turn: 3.14 × 50 = 157 cm; 100 turns = 15 700 cm = 157 m. M1 for 157 cm'}},
      '12': {'a': {'a': '8'}, 'b': {'a': '18'}, 'c': {'a': '12'}},
      '13': {'': {'a': '15', 'note': '7 + 10 − E = 2. M1 for the substitution'}},
      '14': {'a': {'a': 'Square-based pyramid'}, 'b': {'a': 'A cone'}},
      '15': {'': {'a': '6 + 8 − 13 = 1, not 2, so at least one count is wrong.'}},
      '16': {'': {'a': 'Triangular prism'}},
      '17': {'a': {'a': 'A rectangle 5 cm by 3 cm'}, 'b': {'a': 'A rectangle 5 cm by 2 cm'}, 'c': {'a': 'A rectangle 3 cm by 2 cm'}},
      '60': {'': {'a': 'Rhombus. A rectangle has equal diagonals (and its two lines of symmetry join the midpoints of opposite sides), so it cannot be a rectangle.', 'note': '1 mark name, 1 mark reason using the unequal diagonals'}},
      '110': {'': {'a': 'A: C = 2π × 6 = 12π cm. B: C = π × 15 = 15π cm. 15π − 12π = 3π cm.', 'note': 'B1 both circumferences in terms of π; B1 difference shown'}},
      '170': {'': {'a': 'E = 20, V = 11; 11 + 11 − 20 = 2', 'note': 'The base has 10 sides (11 − 1). B1 E and V; B1 check shown'}}}

# ---------------- Unit 9 Sequences and functions ----------------
t = [5]; [t.append(t[-1] * 2 - 3) for _ in range(3)]; assert t[1:] == [7, 11, 19]
assert [4 * n - 7 for n in (1, 2, 3)] == [-3, 1, 5] and 4 * 25 - 7 == 93 and (1 + 3, 10**2 + 3) == (4, 103)
lin = lambda s: len({b - a for a, b in zip(s, s[1:])}) == 1
assert [lin(s) for s in ([3, 7, 11, 15], [2, 6, 18, 54], [1, 4, 9, 16], [20, 14, 8, 2])] == [True, False, False, True]
assert next(n for n in range(1, 20) if 3**(n - 1) > 2 + 6 * (n - 1)) == 4
assert [4 * n + 1 for n in range(1, 5)] == [5, 9, 13, 17] and 4 * 20 + 1 == 81
s = [1, 3, 6, 10, 15]; assert [b - a for a, b in zip(s, s[1:])] == [2, 3, 4, 5] and not lin(s) and s[-1] + 6 == 21
assert (26 - 11) // 3 == 5 and 11 - 2 * 5 == 1
assert [4 * n + 3 for n in range(1, 5)] == [7, 11, 15, 19] and [7 - 3 * n for n in range(1, 5)] == [4, 1, -2, -5]
assert 5 * 30 + 8 == 158 and (93 - 8) / 5 == 17 and (120 - 8) % 5 != 0
assert [30000 * n + 20000 for n in (1, 2, 3)] == [50000, 80000, 110000] and next(n for n in range(1, 99) if 30000 * n + 20000 > 500000) == 17
assert all((4 * n + 6) % 2 == 0 and (4 * n + 6) % 4 == 2 for n in range(1, 100))
assert 6 * 7 - 4 == 38 and (31 + 4) / 7 == 5 and [3 * x + 2 for x in (1, 2, 3, 4)] == [5, 8, 11, 14]
assert all((5 * y + 3 - 3) / 5 == y for y in range(-5, 6))
assert 2 * 5 + 6 == 16 and 16 / 2 - 6 == 2 and (16 - 6) / 2 == 5
u9 = {'unit': 'stage18-unit09', 'title': 'Sequences and Functions', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Generating sequences', 'code': '8As.01', 'qs': [
        Q(1, 'The first term of a sequence is 5. The term-to-term rule is “multiply by 2, then subtract 3”.\nWrite down the next three terms.', P(None, None, 'Answer:', 2, lines=1)),
        Q(2, 'The position-to-term rule of a sequence is: term = 4n − 7', P('a', 'Write down the first three terms.', 'Answer:', 1), P('b', 'Work out the 25th term.', 'Answer:', 1, lines=1)),
        Q(3, 'Put a tick in the correct box for each statement.', P(tf=['3, 7, 11, 15, … is a linear sequence.', '2, 6, 18, 54, … is a linear sequence.', '1, 4, 9, 16, … is a linear sequence.', '20, 14, 8, 2, … is a linear sequence.'], m=2)),
        Q(4, 'The position-to-term rule of a sequence is: term = n² + 3\nWork out', P('a', 'the 1st term', 'Answer:', 1), P('b', 'the 10th term', 'Answer:', 1)),
        H(40, 'Sequence A starts at 2 and the rule is “add 6”.\nSequence B starts at 1 and the rule is “multiply by 3”.\nAt which position is the term of sequence B bigger than the term of sequence A for the first time? Show your working.', P(None, None, 'Position:', 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Finding rules for sequences', 'code': '8As.02', 'qs': [
        Q(5, 'Write down the term-to-term rule and the next term of each sequence.', P('a', '4, 9, 14, 19, …', ['Rule:', 'Next term:'], 1), P('b', '5, 10, 20, 40, …', ['Rule:', 'Next term:'], 1), P('c', '50, 43, 36, 29, …', ['Rule:', 'Next term:'], 1)),
        Q(6, 'Pentagons are made from sticks in a row. Next to each other, the pentagons share one side. The table shows the number of sticks.', P('a', 'How many sticks are in pattern 4?', 'Answer:', 1),
          P('b', 'Write a rule for the number of sticks in pattern n.', 'Answer:', 2, lines=2), P('c', 'How many sticks are in pattern 20?', 'Answer:', 1),
          table={'head': ['Pattern number', '1', '2', '3', '4'], 'rows': [['Number of sticks', '5', '9', '13', '?']]}),
        Q(7, 'Here is a sequence: 1, 3, 6, 10, 15, …', P('a', 'Write down the differences between the terms.', 'Answer:', 1), P('b', 'Is the sequence linear? Explain your answer.', None, 1, lines=2), P('c', 'Write down the next term.', 'Answer:', 1)),
        H(70, 'A linear sequence has a 3rd term of 11 and a 6th term of 26.\nFind the term-to-term rule and the first term.', P(None, None, ['Rule:', 'First term:'], 2, lines=3)),
    ]},
    {'k': 'C', 'title': 'Using the nth term', 'code': '8As.03', 'qs': [
        Q(8, 'Find the nth term of each sequence.', P('a', '7, 11, 15, 19, …', 'Answer:', 1, lines=1), P('b', '4, 1, −2, −5, …', 'Answer:', 2, lines=2)),
        Q(9, 'The nth term of a sequence is 5n + 8.', P('a', 'Work out the 30th term.', 'Answer:', 1), P('b', 'Which term is equal to 93?', 'Answer:', 1, lines=1), P('c', 'Is 120 a term of the sequence? Explain your answer.', None, 1, lines=2)),
        Q(10, 'Lan saves money each week. She saves 50 000 VND in week 1, 80 000 VND in week 2 and 110 000 VND in week 3. Each week she saves 30 000 VND more than the week before.', P('a', 'Write an expression for the amount she saves in week n.', 'Answer:', 2, unit='VND', lines=2),
          P('b', 'In which week does she first save more than 500 000 VND?', 'Week', 2, lines=2)),
        H(100, 'The nth term of a sequence is 4n + 6.\nShow that every term of the sequence is even, but no term is a multiple of 4.', P(None, None, None, 2, lines=3)),
    ]},
    {'k': 'D', 'title': 'Representing simple functions', 'code': '8As.04', 'qs': [
        Q(11, 'Here is a function machine.\nx  →  × 7  →  − 4  →  y', P('a', 'Work out the output when the input is 6.', 'Answer:', 1), P('b', 'Work out the input when the output is 31.', 'Answer:', 1, lines=1), P('c', 'Write the function as an equation.', 'y =', 1)),
        Q(12, 'The table shows some inputs x and outputs y of a function. Write y in terms of x.', P(None, None, 'y =', 2, lines=2), table={'head': ['x', '1', '2', '3', '4'], 'rows': [['y', '5', '8', '11', '14']]}),
        Q(13, 'Inverse functions.', P('a', 'The function is y = (x − 3)/5. Find the inverse function. Write x in terms of y.', 'x =', 2, lines=2), P('b', 'A function machine is “÷ 2, then + 7”. Write down the inverse function machine.', 'Answer:', 1)),
        H(130, 'Tuan says, “The inverse of y = 2x + 6 is x = y/2 − 6.”\nUse the input x = 5 to show that Tuan is wrong. Then write the correct inverse.', P(None, None, ['Working:', 'x ='], 3, lines=3)),
    ]},
]}
k9 = {'1': {'': {'a': '7, 11, 19', 'note': '1 mark for two correct terms'}},
      '2': {'a': {'a': '−3, 1, 5'}, 'b': {'a': '93'}},
      '3': {'': {'a': 'True, False, False, True', 'note': '2 marks for all four; 1 mark for three correct'}},
      '4': {'a': {'a': '4'}, 'b': {'a': '103'}},
      '5': {'a': {'a': 'add 5; 24'}, 'b': {'a': 'multiply by 2; 80'}, 'c': {'a': 'subtract 7; 22'}},
      '6': {'a': {'a': '17'}, 'b': {'a': '4n + 1', 'note': 'M1 for 4n seen'}, 'c': {'a': '81'}},
      '7': {'a': {'a': '2, 3, 4, 5'}, 'b': {'a': 'No: the differences are not all the same.'}, 'c': {'a': '21'}},
      '8': {'a': {'a': '4n + 3'}, 'b': {'a': '7 − 3n (or −3n + 7)', 'note': 'M1 for −3n seen'}},
      '9': {'a': {'a': '158'}, 'b': {'a': '17th term', 'note': '5n + 8 = 93 gives n = 17'}, 'c': {'a': 'No: 5n + 8 = 120 gives n = 22.4, which is not a whole number.'}},
      '10': {'a': {'a': '30 000n + 20 000', 'note': 'M1 for 30 000n seen'}, 'b': {'a': 'Week 17', 'note': 'Week 16 is exactly 500 000 VND, which is not more. M1 for 30 000n + 20 000 > 500 000 or week 16 = 500 000'}},
      '11': {'a': {'a': '38'}, 'b': {'a': '5', 'note': '(31 + 4) ÷ 7'}, 'c': {'a': 'y = 7x − 4'}},
      '12': {'': {'a': 'y = 3x + 2', 'note': 'M1 for 3x seen'}},
      '13': {'a': {'a': 'x = 5y + 3', 'note': 'M1 for 5y = x − 3'}, 'b': {'a': '“− 7, then × 2”', 'note': 'both the order and the operations'}},
      '40': {'': {'a': 'Position 4', 'note': 'A: 2, 8, 14, 20; B: 1, 3, 9, 27. B1 both sequences to the 4th term; B1 answer'}},
      '70': {'': {'a': 'Rule: add 5; first term: 1', 'note': '3 steps add 15, so each step adds 5; 11 − 5 − 5 = 1. 1 mark each'}},
      '100': {'': {'a': '4n + 6 = 2(2n + 3), so it is always 2 × a whole number (even). 4n + 6 = 4(n + 1) + 2, so it is always 2 more than a multiple of 4.', 'note': 'B1 each part'}},
      '130': {'': {'a': '5 → 2 × 5 + 6 = 16, then 16/2 − 6 = 2, not 5, so Tuan is wrong. Correct inverse: x = (y − 6)/2', 'note': 'B1 16 found; B1 2 ≠ 5 shown; B1 correct inverse (or x = y/2 − 3)'}}}

# ---------------- Unit 10 Percentages ----------------
pc = lambda p, v: D(p) / 100 * v
assert pc(15, 60) == 9 and pc(35, 240) == 84 and pc('2.5', 400) == 10
assert 80 + pc(15, 80) == 92 and 450 - pc(12, 450) == 396 and 640 + pc(5, 640) == 672 and 50 - pc(18, 50) == 41
chg = lambda a, b: D(b - a) / a * 100
assert chg(400000, 340000) == -15 and chg(250, 290) == 16 and chg(80000, 104000) == 30 and chg(20000, 25000) == 25 and chg(100000, 110000) == 10
assert 2400 - pc(5, 2400) == 2280 and chg(2280, 2508) == 10
assert (1 + D(18) / 100, 1 - D(7) / 100, 1 - D(40) / 100) == (D('1.18'), D('0.93'), D('0.6'))
assert 15000000 * D('0.85') == 12750000 and 24000 * D('1.025') == 24600 and 12000000 * D('1.035') == 12420000
r = {'80 × 0.3': 80 * D('0.3'), '80 × 0.7': 80 * D('0.7'), '80 − 0.3 × 80': 80 - D('0.3') * 80, '80 × 1.3': 80 * D('1.3'), '0.7 × 80': D('0.7') * 80}
assert [k for k, v in r.items() if v == 80 - pc(30, 80)] == ['80 × 0.7', '80 − 0.3 × 80', '0.7 × 80']
assert D('0.9') * D('1.2') == D('1.08') and 25000 * D('1.04') == 26000 and 25000 * D('1.04')**2 == 27040 and (D('1.04')**2 - 1) * 100 == D('8.16')
u10 = {'unit': 'stage18-unit10', 'title': 'Percentages', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Percentage increases and decreases', 'code': '8Nf.11', 'qs': [
        Q(1, 'Work out', P('a', '15% of 60', '=', 1), P('b', '35% of 240', '=', 1, lines=1), P('c', '2.5% of 400', '=', 1, lines=1)),
        Q(2, 'Work out', P('a', 'Increase 80 by 15%.', 'Answer:', 1, lines=1), P('b', 'Decrease 450 by 12%.', 'Answer:', 2, lines=2)),
        Q(3, 'A school had 640 students last year. This year the number of students rose by 5%. How many students does the school have this year?', P(None, None, 'Answer:', 2, lines=2)),
        Q(4, 'A farmer picks 50 kg of mangoes. 18% of the mangoes are bruised and cannot be sold. How many kilograms of mangoes can be sold?', P(None, None, 'Answer:', 2, unit='kg', lines=2)),
        Q(5, 'The price of a pair of shoes falls from 400 000 VND to 340 000 VND. Work out the percentage decrease.', P(None, None, 'Answer:', 2, unit='%', lines=2)),
        Q(6, 'The number of visitors to a museum rose from 250 on Monday to 290 on Tuesday. Work out the percentage increase.', P(None, None, 'Answer:', 2, unit='%', lines=2)),
        Q(7, 'Ms Hoa buys a hat for 80 000 VND and sells it for 104 000 VND. Work out her profit as a percentage of the price she paid.', P(None, None, 'Answer:', 2, unit='%', lines=2)),
        Q(8, 'The price of a bowl of phở at café A rose from 20 000 VND to 25 000 VND. At café B it rose from 100 000 VND to 110 000 VND.', P('a', 'Which café had the bigger actual increase in price?', 'Answer:', 1), P('b', 'Which café had the bigger percentage increase? Show how you decide.', 'Answer:', 1, lines=2)),
        H(80, 'A farm harvested 2400 kg of rice last year. This year it harvested 5% less. Next year it hopes to harvest 2508 kg.\nShow that 2508 kg would be a 10% increase on this year’s harvest.', P(None, None, None, 3, lines=4)),
    ]},
    {'k': 'B', 'title': 'Using a multiplier', 'code': '8Nf.12', 'qs': [
        Q(9, 'Write down the decimal multiplier for', P('a', 'an increase of 18%', 'Answer:', 1), P('b', 'a decrease of 7%', 'Answer:', 1), P('c', 'a decrease of 40%', 'Answer:', 1)),
        Q(10, 'Describe the percentage change for each multiplier.', P('a', '× 1.06', 'Answer:', 1), P('b', '× 0.75', 'Answer:', 1)),
        Q(11, 'A laptop costs 15 000 000 VND. In a sale the price is reduced by 15%. Use a multiplier to find the sale price.', P(None, None, 'Answer:', 2, unit='VND', lines=2)),
        Q(12, 'A town has 24 000 people. The number of people increases by 2.5%. Use a multiplier to find the new number of people.', P(None, None, 'Answer:', 2, lines=2)),
        Q(13, 'Draw a ring around each calculation that decreases 80 by 30%.', P(ring=['80 × 0.3', '80 × 0.7', '80 − 0.3 × 80', '80 × 1.3', '0.7 × 80'], ringAll=True, m=2)),
        Q(14, 'Mr Long earns 12 000 000 VND each month. He gets a pay rise of 3.5%. Use a multiplier to find his new monthly pay.', P(None, None, 'Answer:', 2, unit='VND', lines=2)),
        Q(15, 'The price of a bag falls by 10%. Then the new price rises by 20%.', P('a', 'Write down the single multiplier for the two changes.', 'Answer:', 1, lines=1), P('b', 'Describe the overall percentage change.', 'Answer:', 1)),
        H(150, 'An online reading club has 25 000 members. The number of members grows by 4% each year.\nShow that after 2 years the club has 27 040 members. Then find the total percentage increase over the 2 years.', P(None, None, 'Percentage increase:', 3, unit='%', lines=3)),
    ]},
]}
k10 = {'1': {'a': {'a': '9'}, 'b': {'a': '84'}, 'c': {'a': '10'}},
       '2': {'a': {'a': '92'}, 'b': {'a': '396', 'note': '12% of 450 = 54. M1 for 54'}},
       '3': {'': {'a': '672', 'note': '5% of 640 = 32. M1 for 32'}},
       '4': {'': {'a': '41 kg', 'note': '18% of 50 = 9. M1 for 9'}},
       '5': {'': {'a': '15%', 'note': '60 000 ÷ 400 000 × 100. M1 for 60 000 ÷ 400 000'}},
       '6': {'': {'a': '16%', 'note': '40 ÷ 250 × 100. M1 for 40 ÷ 250 (not 40 ÷ 290)'}},
       '7': {'': {'a': '30%', 'note': '24 000 ÷ 80 000 × 100. M1 for 24 000 ÷ 80 000'}},
       '8': {'a': {'a': 'Café B (10 000 VND)'}, 'b': {'a': 'Café A: 25% (B is 10%)', 'note': '5 000 ÷ 20 000 = 25%; 10 000 ÷ 100 000 = 10%'}},
       '9': {'a': {'a': '1.18'}, 'b': {'a': '0.93'}, 'c': {'a': '0.6'}},
       '10': {'a': {'a': 'a 6% increase'}, 'b': {'a': 'a 25% decrease'}},
       '11': {'': {'a': '12 750 000 VND', 'note': '15 000 000 × 0.85. M1 for × 0.85'}},
       '12': {'': {'a': '24 600', 'note': '24 000 × 1.025. M1 for × 1.025'}},
       '13': {'': {'a': '80 × 0.7; 80 − 0.3 × 80; 0.7 × 80', 'note': '2 marks for all three and no others; 1 mark for two correct and none wrong'}},
       '14': {'': {'a': '12 420 000 VND', 'note': '12 000 000 × 1.035. M1 for × 1.035'}},
       '15': {'a': {'a': '1.08', 'note': '0.9 × 1.2'}, 'b': {'a': 'an 8% increase'}},
       '80': {'': {'a': 'This year: 2400 − 120 = 2280 kg. 10% of 2280 = 228, and 2280 + 228 = 2508 kg.', 'note': 'B1 2280; B1 228 (or 2280 × 1.1); B1 2508 shown'}},
       '150': {'': {'a': '25 000 × 1.04 = 26 000; 26 000 × 1.04 = 27 040. Increase 2040 ÷ 25 000 = 8.16%', 'note': 'B1 26 000; B1 27 040 shown; B1 8.16% (not 8%)'}}}

os.makedirs(OUT, exist_ok=True)


def strings(o):   # every printed string of a paper (for the "no answer on the paper" self-check, as e2e E3)
    if isinstance(o, str): yield o
    elif isinstance(o, dict): yield from (s for k, v in o.items() if k not in ('unit', 'code', 'kind') for s in strings(v))
    elif isinstance(o, list): yield from (s for v in o for s in strings(v))


for paper, key in ((u4, k4), (u5, k5), (u6, k6), (u7, k7), (u8, k8), (u9, k9), (u10, k10)):
    assert all(s['code'].startswith('8') for s in paper['sections']) and all(sum(q.get('hard', False) for q in s['qs']) == 1 and s['qs'][-1].get('hard') for s in paper['sections'])
    i = 0; nk = {}   # number the questions in order; the key follows its question
    for s in paper['sections']:
        for q in s['qs']: i += 1; nk[str(i)] = key[str(q['n'])]; q['n'] = i
    assert len(nk) == len(key), (paper['unit'], 'unused key entries')
    key = nk
    parts = {(str(q['n']), p.get('l', '')): p['m'] for s in paper['sections'] for q in s['qs'] for p in q['parts']}
    keyparts = {(n, l) for n, d in key.items() for l in d}
    assert set(parts) == keyparts, (paper['unit'], set(parts) ^ keyparts)
    ns = [q['n'] for s in paper['sections'] for q in s['qs']]; assert ns == list(range(1, len(ns) + 1)), ns
    total = sum(parts.values()); assert 38 <= total <= 56 and 16 <= len(ns) <= 24, (paper['unit'], total, len(ns))
    txt = '\n'.join(strings(paper['sections']))
    leak = [k['a'] for d in key.values() for k in d.values() if len(k['a']) > 6 and k['a'] in txt]; assert not leak, (paper['unit'], leak)
    assert '✓' not in txt and '✓' not in json.dumps(key, ensure_ascii=False)
    json.dump(paper, open(f"{OUT}/{paper['unit']}.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'unit': paper['unit'], 'answers': key}, open(f"{OUT}/{paper['unit']}.key.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    print(paper['unit'], len(ns), 'questions', total, 'marks')
