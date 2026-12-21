#!/usr/bin/env python3
"""End of Unit Test: Maths Stage 8 Units 11-16 (school EOS style, Camday originals; method and helpers from m8_pilot.py).
Writes web/content/eou/<unit>.json (paper) and <unit>.key.json (answer key). Arithmetic in the keys is asserted below."""
import json, os, itertools
from fractions import Fraction as Fr
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../web/content/eou')


def P(l=None, q=None, a=None, m=1, **k):   # one part
    d = {'l': l, 'q': q, 'a': a, 'm': m, **k}
    return {x: y for x, y in d.items() if y is not None}


def H(n, q, *parts, **k):   # the harder thinking question that ends each section (owner 22 Dec)
    return Q(n, q, *parts, hard=True, **k)


def Q(n, q, *parts, **k):
    return {'n': n, 'q': q, 'parts': list(parts), **k}


# ---------------- Unit 11 Graphs ----------------
f = lambda x: 3 * x - 4; assert (f(6), f(-2)) == (14, -10) and f(9) == 23
C = lambda d: 15000 * d + 12000; assert C(8) == 132000 and C(15) == 237000
assert [5 - 2 * x for x in range(4)] == [5, 3, 1, -1]
assert all((4 * x - 7) % 2 == 1 for x in range(-20, 20))
assert [2 * x - 3 for x in (-1, 0, 1, 2, 3)] == [-5, -3, -1, 1, 3]
assert 3 * 4 - 2 == 10 != 9
assert (12 // 3, 0) == (4, 0) and 3 * 4 + 0 == 12
assert 3 + 5 == 3 * 3 - 1 == 8
assert Fr(10 - 2, 3 - 1) == 4 and Fr(-4 - 5, 2 - -1) == -3
assert Fr(12, 4) == 3 and Fr(-8, 4) == -2      # 4y = 12x − 8 → y = 3x − 2
assert Fr(7 - 1, 2 - 0) == 3
c = -1 - (-2) * 4; assert c == 7 and -2 * -1 + 7 == 9
legs = [(0, 0), (1, 18), (1.5, 18), (2, 24), (3, 24), (4, 0)]
sp = [abs(d2 - d1) / (t2 - t1) for (t1, d1), (t2, d2) in zip(legs, legs[1:])]
assert sp == [18, 0, 12, 0, 24] and max(sp) == sp[-1] and (18 + 6 + 24) / 4 == 12
assert 48 * 0.75 == 36 and 9 / 6 == 1.5
assert 120 / 48 == 2.5 and 60 / (2.5 - 60 / 40) == 60
u11 = {'unit': 'stage18-unit11', 'title': 'Graphs', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Functions', 'code': '8Ae.07', 'qs': [
        Q(1, 'A function machine does this:\ninput → × 3 → − 4 → output', P('a', 'Find the output when the input is 6.', 'Answer:', 1), P('b', 'Find the output when the input is −2.', 'Answer:', 1), P('c', 'Find the input when the output is 23.', 'Answer:', 1, lines=1)),
        Q(2, 'A company in Đà Nẵng delivers bottles of drinking water. It charges 12 000 VND for each delivery, plus 15 000 VND for each bottle.', P('a', 'Write a formula for the cost, C VND, of a delivery of n bottles.', 'C =', 1),
          P('b', 'Work out the cost of a delivery of 8 bottles.', 'Answer:', 1, unit='VND'), P('c', 'Linh pays 237 000 VND for one delivery. How many bottles does she get?', 'Answer:', 2, lines=2)),
        Q(3, 'The table shows some inputs x and outputs y of a function.', P(None, 'Write the rule as y = …', 'y =', 2, lines=1), table={'head': ['x', '0', '1', '2', '3'], 'rows': [['y', '5', '3', '1', '−1']]}),
        H(30, 'A function machine multiplies by 4 and then subtracts 7.\nHuy puts whole numbers into the machine. Explain why the output is never an even number.', P(None, None, None, 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Plotting graphs', 'code': '8Ae.08', 'qs': [
        Q(4, None, P('a', 'Complete the table of values for y = 2x − 3.', None, 2, table={'head': ['x', '−1', '0', '1', '2', '3'], 'rows': [['y', '', '−3', '', '', '3']]}),
          P('b', 'Draw the graph of y = 2x − 3 on the grid for values of x from −1 to 3.', None, 2, fig={'kind': 'coord', 'x': [-2, 4], 'y': [-6, 4]})),
        Q(5, 'Is the point (4, 9) on the line y = 3x − 2? Show how you decided.', P(None, None, 'Answer:', 1, lines=1)),
        Q(6, 'The grid shows two straight lines, A and B.', P('a', 'Write down the equation of line A.', 'Answer:', 1), P('b', 'Write down the equation of line B.', 'Answer:', 1), P('c', 'Write down the coordinates of the point where lines A and B cross.', 'Answer:', 1),
          fig={'kind': 'coord', 'x': [-4, 4], 'y': [-4, 4], 'lines': [{'x': -2, 'label': 'A'}, {'y': 3, 'label': 'B'}]}),
        Q(7, 'The line 3x + y = 12 crosses both axes.', P('a', 'Find the coordinates of the point where it crosses the x-axis.', 'Answer:', 1), P('b', 'Find the coordinates of the point where it crosses the y-axis.', 'Answer:', 1)),
        H(70, 'Without drawing the graphs, find the coordinates of the point where the lines y = x + 5 and y = 3x − 1 cross. Show your working.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'C', 'title': 'Gradient and intercept', 'code': '8Ae.09', 'qs': [
        Q(8, 'Write down', P('a', 'the gradient of y = 5x − 2', 'Answer:', 1), P('b', 'the y-intercept of y = 5x − 2', 'Answer:', 1), P('c', 'the gradient of y = 9 − 4x', 'Answer:', 1)),
        Q(9, 'Work out the gradient of the straight line through', P('a', '(1, 2) and (3, 10)', 'Answer:', 1, lines=1), P('b', '(−1, 5) and (2, −4)', 'Answer:', 1, lines=1)),
        Q(10, 'Which line is parallel to y = 4x + 1?', P(ring=['y = x + 4', 'y = 4x − 3', 'y = −4x + 1', 'y = 1 − 4x'], m=1)),
        Q(11, None, P('a', 'Write the equation of the line with gradient −2 and y-intercept 5.', 'y =', 1), P('b', 'The equation of a line is 4y = 12x − 8. Find its gradient and its y-intercept.', ['Gradient =', 'y-intercept ='], 2, lines=2)),
        Q(12, 'Find the equation of the straight line shown on the grid.', P(None, None, 'y =', 2, lines=2), fig={'kind': 'coord', 'x': [-2, 3], 'y': [-2, 8], 'lines': [{'m': 3, 'c': 1}], 'points': [{'x': 0, 'y': 1}, {'x': 2, 'y': 7}]}),
        H(120, 'A straight line has gradient −2 and passes through the point (4, −1).', P('a', 'Find the equation of the line.', 'y =', 2, lines=2), P('b', 'Does the point (−1, 9) lie on this line? Show how you know.', 'Answer:', 1, lines=1)),
    ]},
    {'k': 'D', 'title': 'Interpreting graphs', 'code': '8Ae.10', 'qs': [
        Q(13, 'Minh cycles from home to his grandmother’s house. He stops once on the way for a rest. He stays at his grandmother’s house, then cycles home. The distance–time graph shows his journey.',
          P('a', 'How far from home was Minh after 1 hour?', 'Answer:', 1, unit='km'), P('b', 'For how many minutes did Minh stop the first time?', 'Answer:', 1, unit='minutes'),
          P('c', 'Work out Minh’s speed for the first hour.', 'Answer:', 1, unit='km/h'), P('d', 'On which part of the journey was Minh fastest? Give a reason.', None, 1, lines=2),
          P('e', 'Work out Minh’s average speed for the whole trip, from leaving home to getting back.', 'Answer:', 2, unit='km/h', lines=2),
          fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 4, 'step': 0.5, 'label': 'Time (hours)'}, 'y': {'min': 0, 'max': 30, 'step': 3, 'label': 'Distance from home (km)'}, 'series': [{'pts': [list(p) for p in legs]}]}),
        Q(14, None, P('a', 'A bus travels at a steady speed of 48 km/h for 45 minutes. How far does it travel?', 'Answer:', 1, unit='km', lines=1),
          P('b', 'Lan walks 9 km at a steady 6 km/h. How long does she take? Give your answer in hours and minutes.', 'Answer:', 1, lines=1)),
        Q(15, 'These statements are about distance–time graphs. Put a tick in the correct box for each statement.', P(tf=['A horizontal line means the object is not moving.', 'A steeper line means a slower speed.', 'A line sloping down means the object is coming back towards the start.', 'The height of the line shows the speed.'], m=2)),
        H(150, 'Mai drives 60 km at a steady 40 km/h. She then drives another 60 km at a different steady speed.\nHer average speed for the whole 120 km is 48 km/h. Work out her speed for the second 60 km. Show your working.', P(None, None, 'Answer:', 3, unit='km/h', lines=4)),
    ]},
]}
k11 = {'1': {'a': {'a': '14'}, 'b': {'a': '−10'}, 'c': {'a': '9', 'note': '(23 + 4) ÷ 3'}},
       '2': {'a': {'a': 'C = 15 000n + 12 000'}, 'b': {'a': '132 000', 'note': '15 000 × 8 + 12 000'}, 'c': {'a': '15', 'note': '237 000 − 12 000 = 225 000; ÷ 15 000. M1 for 225 000 seen'}},
       '3': {'': {'a': 'y = 5 − 2x (or y = −2x + 5)', 'note': 'M1 for −2x or for + 5 seen'}},
       '4': {'a': {'a': '−5, −1, 1', 'note': '2 marks for all three; 1 mark for two correct'}, 'b': {'a': 'Points (−1, −5), (0, −3), (1, −1), (2, 1), (3, 3) joined by a straight line', 'note': 'B2 straight line through all five points; B1 for at least 4 points plotted correctly'}},
       '5': {'': {'a': 'No: when x = 4, y = 3 × 4 − 2 = 10, not 9', 'note': 'working needed'}},
       '6': {'a': {'a': 'x = −2'}, 'b': {'a': 'y = 3'}, 'c': {'a': '(−2, 3)'}},
       '7': {'a': {'a': '(4, 0)', 'note': 'y = 0 gives 3x = 12'}, 'b': {'a': '(0, 12)', 'note': 'x = 0'}},
       '8': {'a': {'a': '5'}, 'b': {'a': '−2', 'note': 'or (0, −2)'}, 'c': {'a': '−4'}},
       '9': {'a': {'a': '4', 'note': '8 ÷ 2'}, 'b': {'a': '−3', 'note': '−9 ÷ 3'}},
       '10': {'': {'a': 'y = 4x − 3 (gradient 4)'}},
       '11': {'a': {'a': 'y = −2x + 5 (or y = 5 − 2x)'}, 'b': {'a': 'Gradient 3, y-intercept −2', 'note': 'y = 3x − 2. 1 mark each'}},
       '12': {'': {'a': 'y = 3x + 1', 'note': 'B1 gradient 3 (rise 6, run 2); B1 intercept 1'}},
       '13': {'a': {'a': '18'}, 'b': {'a': '30'}, 'c': {'a': '18'}, 'd': {'a': 'The journey home (3 h to 4 h): it is the steepest part of the graph (24 km/h)'},
              'e': {'a': '12', 'note': 'total distance 48 km ÷ total time 4 h. M1 for 48 ÷ 4'}},
       '14': {'a': {'a': '36', 'note': '48 × 3/4'}, 'b': {'a': '1 hour 30 minutes', 'note': '9 ÷ 6 = 1.5 h'}},
       '15': {'': {'a': 'True, False, True, False', 'note': '2 marks for all four; 1 mark for three correct'}},
       '30': {'': {'a': 'Output = 4n − 7. 4n is always even, and even − odd (7) is always odd, so the output is always odd.', 'note': 'B1 for 4n even (or 4n − 7 = 4(n − 2) + 1); B1 for complete reason'}},
       '70': {'': {'a': '(3, 8)', 'note': 'x + 5 = 3x − 1, so 2x = 6, x = 3, y = 8. M1 for x + 5 = 3x − 1'}},
       '120': {'a': {'a': 'y = −2x + 7', 'note': '−1 = −8 + c so c = 7. M1 for −1 = −2 × 4 + c'}, 'b': {'a': 'Yes: −2 × (−1) + 7 = 9'}},
       '150': {'': {'a': '60 km/h', 'note': 'Total time = 120 ÷ 48 = 2.5 h; first part 60 ÷ 40 = 1.5 h, so the second 60 km takes 1 h. M1 2.5 h; M1 1.5 h (or 1 h left); A1 60 km/h'}}}

# ---------------- Unit 12 Ratio and Proportion ----------------
def simp(*xs):
    fs = [Fr(x) for x in xs]; import math
    l = 1
    for v in fs: l = l * v.denominator // math.gcd(l, v.denominator)
    ns = [int(v * l) for v in fs]; g = 0
    for n in ns: g = math.gcd(g, n)
    return tuple(n // g for n in ns)
assert simp(36, 48) == (3, 4) and simp(45, 30, 75) == (3, 2, 5) and simp(Fr('1.5'), Fr('2.5')) == (3, 5) and simp(Fr(3, 4), Fr(2, 5)) == (15, 8)
assert simp(1200, 300) == (4, 1) and simp(45, 120) == (3, 8) and simp(80, 200) == (2, 5)
assert Fr(10, 4) == Fr(5, 2) == 2.5
assert [r for r in ((4, 9), (6, 21), (7, 2), (10, 35)) if simp(*r) == (2, 7)] == [(6, 21), (10, 35)]
assert simp(300, 50) == (6, 1)
assert simp(150, 400) == (3, 8) and Fr(5, 2) < Fr(8, 3)
assert 360000 // 9 * 4 == 160000 and 360000 // 9 * 5 == 200000
assert 1800 // 9 * 5 == 1000
assert 15 // 3 * 5 == 25 and 25 + 15 == 40
assert 32 % 4 == 0 and 32 // 4 * 3 == 24
assert [180 // 6 * k for k in (1, 2, 3)] == [30, 60, 90]
assert simp(40000, 60000, 100000) == (2, 3, 5) and 54000 // 3 * 10 == 180000 and 54000 // 3 * 5 == 90000
assert 42500 // 5 * 8 == 68000
assert 600 * Fr(10, 4) == 1500 and Fr('1.2') * Fr(10, 4) == 3
assert 36000 // 3 == 12000 and 55000 // 5 == 11000
assert 40 * 25000 == 1000000 and 375000 / 25000 == 15
assert 60000 / 2 == 90000 / 3 == 30000 and 160000 / 5 != 30000
assert min(Fr(3, 1), Fr(10, 4)) == Fr(10, 4) and Fr(10, 4) + 10 == Fr(25, 2)
u12 = {'unit': 'stage18-unit12', 'title': 'Ratio and Proportion', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Simplifying ratios', 'code': '8Nf.13', 'qs': [
        Q(1, 'Write each ratio in its simplest form.', P('a', '36 : 48', '=', 1), P('b', '45 : 30 : 75', '=', 1), P('c', '1.5 : 2.5', '=', 1), P('d', '3/4 : 2/5', '=', 1)),
        Q(2, 'Write each ratio in its simplest form. Change to the same units first.', P('a', '1.2 kg : 300 g', '=', 1), P('b', '45 minutes : 2 hours', '=', 1), P('c', '80 cm : 2 m', '=', 1)),
        Q(3, None, P('a', 'Write 4 : 10 in the form 1 : n.', 'Answer:', 1), P('b', 'Write 5 : 2 in the form n : 1.', 'Answer:', 1)),
        Q(4, 'A fruit drink is made with mango juice and water in the ratio 2 : 7. Draw a ring around each ratio that makes a drink of the same strength.', P(ring=['4 : 9', '6 : 21', '7 : 2', '10 : 35'], ringAll=True, m=2)),
        Q(5, 'Bao says that the ratio 3 m : 50 cm in its simplest form is 3 : 50. Explain his mistake and write the correct ratio.', P(None, None, 'Answer:', 2, lines=2)),
        H(50, 'Two recipes for dipping sauce use fish sauce and water.\nRecipe A: fish sauce : water = 2 : 5\nRecipe B: 150 mL of fish sauce and 0.4 litres of water\nWhich recipe has more fish sauce for each litre of water? Show your working.', P(None, None, 'Answer:', 3, lines=4)),
    ]},
    {'k': 'B', 'title': 'Sharing in a ratio', 'code': '8Nf.14', 'qs': [
        Q(6, 'Mai and Hoa share 360 000 VND in the ratio 4 : 5. How much does each girl get?', P(None, None, ['Mai:', 'Hoa:'], 2, unit='VND', lines=2)),
        Q(7, 'A baker divides 1.8 kg of flour into three bowls in the ratio 1 : 3 : 5. How many grams of flour are in the largest share?', P(None, None, 'Answer:', 2, unit='g', lines=2)),
        Q(8, 'In a school chess club the ratio boys : girls is 5 : 3. There are 15 girls.', P('a', 'How many boys are in the club?', 'Answer:', 1), P('b', 'How many students are in the club altogether?', 'Answer:', 1)),
        Q(9, 'Nam and Phương share some stickers in the ratio 7 : 4. Phương gets 32 stickers. How many more stickers does Nam get than Phương?', P(None, None, 'Answer:', 2, lines=2)),
        Q(10, 'The three angles of a triangle are in the ratio 1 : 2 : 3. What type of triangle is it? Show how you know.', P(None, None, 'Answer:', 2, lines=2)),
        H(100, 'Tuấn, Vy and Khoa start a lemonade stall. Tuấn pays 40 000 VND, Vy pays 60 000 VND and Khoa pays 100 000 VND. They share the profit in the same ratio as the money they paid.\nVy gets 54 000 VND. Work out the total profit and Khoa’s share.', P(None, None, ['Total profit:', 'Khoa:'], 3, unit='VND', lines=3)),
    ]},
    {'k': 'C', 'title': 'Ratio and direct proportion', 'code': '8Nf.15', 'qs': [
        Q(11, '5 notebooks cost 42 500 VND. Work out the cost of 8 of the same notebooks.', P(None, None, 'Answer:', 2, unit='VND', lines=2)),
        Q(12, 'A recipe for phở for 4 people uses 600 g of noodles and 1.2 litres of broth. Work out how much is needed for 10 people.', P('a', 'Noodles', 'Answer:', 1, unit='g'), P('b', 'Broth', 'Answer:', 1, unit='litres')),
        Q(13, 'A shop sells soap in two packs.\nPack A: 3 bars for 36 000 VND\nPack B: 5 bars for 55 000 VND\nWhich pack is better value? Show your working.', P(None, None, 'Answer:', 2, lines=2)),
        Q(14, 'The exchange rate is $1 = 25 000 VND.', P('a', 'Change $40 into VND.', 'Answer:', 1, unit='VND'), P('b', 'Change 375 000 VND into dollars.', 'Answer: $', 1)),
        Q(15, 'The table shows the prices of some bags of apples at a market.\nExplain how you can tell that the price is not in direct proportion to the mass.', P(None, None, None, 1, lines=2), table={'head': ['Mass (kg)', '2', '3', '5'], 'rows': [['Price (VND)', '60 000', '90 000', '160 000']]}),
        H(150, 'Grey paint is made by mixing black paint and white paint in the ratio 1 : 4.\nHải has 3 litres of black paint and 10 litres of white paint. What is the greatest amount of this grey paint he can make? Explain your answer.', P(None, None, 'Answer:', 2, unit='litres', lines=3)),
    ]},
]}
k12 = {'1': {'a': {'a': '3 : 4'}, 'b': {'a': '3 : 2 : 5'}, 'c': {'a': '3 : 5'}, 'd': {'a': '15 : 8', 'note': 'multiply both by 20'}},
       '2': {'a': {'a': '4 : 1', 'note': '1200 : 300'}, 'b': {'a': '3 : 8', 'note': '45 : 120'}, 'c': {'a': '2 : 5', 'note': '80 : 200'}},
       '3': {'a': {'a': '1 : 2.5'}, 'b': {'a': '2.5 : 1'}},
       '4': {'': {'a': '6 : 21 and 10 : 35', 'note': '2 marks for both and no others; 1 mark for one correct and none wrong'}},
       '5': {'': {'a': 'He did not change to the same units: 300 cm : 50 cm = 6 : 1', 'note': 'B1 reason (units); B1 6 : 1'}},
       '6': {'': {'a': 'Mai 160 000, Hoa 200 000', 'note': '1 part = 360 000 ÷ 9 = 40 000. M1 for 40 000'}},
       '7': {'': {'a': '1000', 'note': '1800 g ÷ 9 = 200 g; 5 × 200. M1 for 200'}},
       '8': {'a': {'a': '25', 'note': '1 part = 5'}, 'b': {'a': '40'}},
       '9': {'': {'a': '24', 'note': '4 parts = 32, so 1 part = 8; Nam gets 3 more parts: 3 × 8. M1 for 8'}},
       '10': {'': {'a': 'Right-angled: the angles are 30°, 60° and 90°', 'note': '180 ÷ 6 = 30. M1 for 30; A1 90° shown and right-angled'}},
       '11': {'': {'a': '68 000', 'note': '42 500 ÷ 5 = 8500 each. M1 for 8500'}},
       '12': {'a': {'a': '1500', 'note': '× 2.5'}, 'b': {'a': '3'}},
       '13': {'': {'a': 'Pack B (11 000 VND a bar against 12 000 VND)', 'note': 'M1 both unit prices; A1 B'}},
       '14': {'a': {'a': '1 000 000'}, 'b': {'a': '15'}},
       '15': {'': {'a': '2 kg and 3 kg cost 30 000 VND per kg, but 5 kg costs 32 000 VND per kg (it should be 150 000 VND)'}},
       '50': {'': {'a': 'A (400 mL of fish sauce per litre of water; B has 375 mL)', 'note': 'A: 2 : 5 = 1 : 2.5; B: 150 mL : 400 mL = 3 : 8 = 1 : 2.67, so A has less water for each mL of fish sauce (more fish sauce for each litre of water). M1 same units (150 : 400); M1 both in a form that compares (1 : n, or fish sauce per litre: A 400 mL, B 375 mL); A1 A'}},
       '100': {'': {'a': 'Total profit 180 000, Khoa 90 000', 'note': 'Ratio 2 : 3 : 5. Vy’s 3 parts = 54 000, 1 part = 18 000. B1 ratio 2 : 3 : 5; M1 18 000; A1 both answers'}},
       '150': {'': {'a': '12.5', 'note': '10 litres of white needs 2.5 litres of black (he has enough black), so 2.5 + 10 = 12.5. Using all 3 litres of black would need 12 litres of white. M1 for 2.5 or 12 seen'}}}
assert Fr(1000 * 2, 5) == 400 and Fr(150 * 1000, 400) == 375

# ---------------- Unit 13 Probability ----------------
assert Fr(5, 12) == Fr(5, 4 + 5 + 3) and Fr(8, 12) == Fr(2, 3)
assert 1 - Fr('0.72') == Fr('0.28')
g_ = 1 - Fr('0.4') - Fr('0.25') - Fr('0.15'); assert g_ == Fr('0.2') and Fr('0.4') + Fr('0.25') == Fr('0.65')
cd = list(itertools.product('HT', range(1, 6))); assert len(cd) == 10 and Fr(sum(1 for c_, d in cd if c_ == 'H' and d % 2 == 1), 10) == Fr(3, 10)
sums = [(a + b) for a in (2, 3, 4) for b in (1, 2, 3, 4)]; assert len(sums) == 12 and Fr(sums.count(6), 12) == Fr(1, 4) and Fr(sum(s % 2 == 0 for s in sums), 12) == Fr(1, 2)
assert sums == [3, 4, 5, 6, 4, 5, 6, 7, 5, 6, 7, 8]   # the given cells of the grid below
dice = range(1, 7)
assert Fr(sum(d > 4 for d in dice), 6) == Fr(1, 3) and Fr(5, 6) != Fr(1, 5)
assert Fr(sum(1 for a, b in itertools.product('HT', 'HT') if a != b), 4) == Fr(1, 2)
assert 1 - Fr(3, 8) == Fr(5, 8) and 15 / Fr(5, 8) == 24
diff = [abs(a - b) for a in dice for b in dice]; cnt = {k: diff.count(k) for k in range(6)}
assert cnt == {0: 6, 1: 10, 2: 8, 3: 6, 4: 4, 5: 2} and max(cnt, key=cnt.get) == 1 and Fr(10, 36) == Fr(5, 18)
assert Fr(18, 30) == Fr('0.6') and Fr('0.6') * 50 == 30
assert 300 // 5 == 60 and 300 * 3 // 5 == 180
assert Fr(98, 400) == Fr('0.245')
assert Fr('0.03') * 600 == 18
assert Fr(52, 80) == Fr('0.65') and Fr('0.65') * 300 == 195
assert 31 + 24 + 27 + 18 == 100 and Fr(100 - 18, 100) == Fr('0.82') and Fr(31, 100) * 500 == 155
assert 120 // 6 == 20 and Fr(35, 120) > Fr(1, 6)
u13 = {'unit': 'stage18-unit13', 'title': 'Probability', 'minutes': 45, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Calculating probabilities', 'code': '8Sp.01', 'qs': [
        Q(1, 'A bag contains 4 red, 5 green and 3 yellow counters. Thu takes one counter at random. Find the probability that the counter is', P('a', 'green', 'Answer:', 1), P('b', 'not red', 'Answer:', 1), P('c', 'blue', 'Answer:', 1)),
        Q(2, 'The probability that a sunflower seed grows is 0.72. What is the probability that the seed does not grow?', P(None, None, 'Answer:', 1)),
        Q(3, 'A spinner can land on red, blue, green or yellow. The table shows some of the probabilities.', P('a', 'Work out the probability that the spinner lands on green.', 'Answer:', 1, lines=1), P('b', 'Work out the probability that the spinner lands on red or blue.', 'Answer:', 1),
          table={'head': ['Colour', 'red', 'blue', 'green', 'yellow'], 'rows': [['Probability', '0.4', '0.25', '', '0.15']]}),
        Q(4, 'A fair coin is tossed and a fair spinner with five equal sections numbered 1 to 5 is spun.', P('a', 'How many different outcomes are there?', 'Answer:', 1), P('b', 'Find the probability of getting a head and an odd number.', 'Answer:', 1)),
        Q(5, 'Spinner A has three equal sections numbered 2, 3 and 4. Spinner B has four equal sections numbered 1, 2, 3 and 4. Both spinners are spun and the two numbers are added.',
          P('a', 'Complete the sample space diagram.', None, 1, table={'head': ['+', 'B = 1', 'B = 2', 'B = 3', 'B = 4'], 'rows': [['A = 2', '3', '', '5', ''], ['A = 3', '', '5', '', ''], ['A = 4', '', '', '7', '8']]}),
          P('b', 'Find the probability that the total is 6.', 'Answer:', 1), P('c', 'Find the probability that the total is an even number.', 'Answer:', 1)),
        Q(6, 'A fair six-sided dice is rolled once. Put a tick in the correct box for each statement.', P(tf=['P(rolling a 7) = 0', 'Rolling an even number and rolling a 3 are mutually exclusive.', 'P(not rolling a 5) = 1/5', 'P(rolling a number greater than 4) = 1/3'], m=2)),
        Q(7, 'Two fair coins are tossed.', P('a', 'List all the possible outcomes.', 'Answer:', 1), P('b', 'Find the probability of getting one head and one tail.', 'Answer:', 1)),
        Q(8, 'A box contains only red beads and blue beads. A bead is taken at random. The probability that it is red is 3/8. There are 15 blue beads in the box.', P('a', 'What is the probability that the bead is blue?', 'Answer:', 1), P('b', 'How many beads are in the box altogether?', 'Answer:', 2, lines=2)),
        H(80, 'Tâm rolls two fair six-sided dice. He works out the difference between the two scores (the larger score minus the smaller score, or 0 if they are the same).\nShow that a difference of 1 is the most likely difference, and find its probability. You may use the grid.',
          P(None, None, 'P(difference of 1) =', 3, lines=2), table={'head': ['', '1', '2', '3', '4', '5', '6'], 'rows': [[str(r)] + [''] * 6 for r in range(1, 7)]}),
    ]},
    {'k': 'B', 'title': 'Experimental and theoretical probabilities', 'code': '8Sp.02', 'qs': [
        Q(9, 'Hoa takes 30 basketball shots and scores 18 of them.', P('a', 'Work out the relative frequency of Hoa scoring. Give your answer as a decimal.', 'Answer:', 1), P('b', 'Estimate how many shots she will score if she takes 50 shots.', 'Answer:', 1)),
        Q(10, 'A fair spinner has five equal sections numbered 1 to 5. It is spun 300 times. How many times would you expect it to land on', P('a', 'a 4', 'Answer:', 1), P('b', 'an odd number?', 'Answer:', 1)),
        Q(11, 'Four students spin the same spinner and record how many times it lands on red.',
          P('a', 'Whose results give the best estimate of the probability of red? Give a reason.', 'Answer:', 1, lines=1), P('b', 'Use the results of the student you chose in part (a) to estimate the probability of red. Give your answer as a decimal.', 'Answer:', 1),
          P('c', 'The spinner has 4 equal sections and one of them is red. Write down the theoretical probability of red.', 'Answer:', 1),
          table={'head': ['Student', 'Anh', 'Bình', 'Châu', 'Đức'], 'rows': [['Number of spins', '20', '50', '100', '400'], ['Number of reds', '9', '14', '26', '98']]}),
        Q(12, 'Put a tick in the correct box for each statement.', P(tf=['Experimental probability = frequency ÷ number of trials', 'More trials usually give a better estimate of a probability.', 'A fair coin tossed 10 times always lands on heads exactly 5 times.', 'A relative frequency can be greater than 1.'], m=2)),
        Q(13, 'The probability that a new light bulb is faulty is 0.03. A shop buys 600 light bulbs. How many of them would you expect to be faulty?', P(None, None, 'Answer:', 1)),
        Q(14, 'Khánh throws a paper cup 80 times. It lands on its side 52 times.', P('a', 'Estimate the probability that the cup lands on its side.', 'Answer:', 1), P('b', 'Khánh throws the cup another 300 times. Estimate how many times it lands on its side.', 'Answer:', 1)),
        Q(15, 'The table shows the results of spinning a spinner 100 times.', P('a', 'Estimate the probability of green.', 'Answer:', 1), P('b', 'Estimate the probability of not yellow.', 'Answer:', 1), P('c', 'The spinner is spun 500 times. Estimate how many times it lands on red.', 'Answer:', 1),
          table={'head': ['Colour', 'red', 'blue', 'green', 'yellow'], 'rows': [['Frequency', '31', '24', '27', '18']]}),
        H(150, 'Quang rolls a six-sided dice 120 times. It lands on 6 thirty-five times.', P('a', 'How many sixes would you expect in 120 rolls of a fair dice?', 'Answer:', 1),
          P('b', 'Do Quang’s results suggest that the dice is biased? Explain your answer using numbers.', None, 2, lines=3)),
    ]},
]}
k13 = {'1': {'a': {'a': '5/12'}, 'b': {'a': '8/12 = 2/3'}, 'c': {'a': '0'}},
       '2': {'': {'a': '0.28'}},
       '3': {'a': {'a': '0.2', 'note': '1 − (0.4 + 0.25 + 0.15)'}, 'b': {'a': '0.65'}},
       '4': {'a': {'a': '10', 'note': '2 × 5'}, 'b': {'a': '3/10', 'note': 'H1, H3, H5'}},
       '5': {'a': {'a': 'Row A = 2: 3, 4, 5, 6. Row A = 3: 4, 5, 6, 7. Row A = 4: 5, 6, 7, 8', 'note': 'all correct'}, 'b': {'a': '3/12 = 1/4'}, 'c': {'a': '6/12 = 1/2'}},
       '6': {'': {'a': 'True, True, False, True', 'note': 'P(not 5) = 5/6. 2 marks for all four; 1 mark for three correct'}},
       '7': {'a': {'a': 'HH, HT, TH, TT'}, 'b': {'a': '2/4 = 1/2'}},
       '8': {'a': {'a': '5/8'}, 'b': {'a': '24', 'note': '5/8 of the beads = 15, so 1/8 = 3 and 8/8 = 24. M1 for 15 ÷ 5 or 3 seen'}},
       '9': {'a': {'a': '0.6'}, 'b': {'a': '30', 'note': '0.6 × 50'}},
       '10': {'a': {'a': '60', 'note': '1/5 × 300'}, 'b': {'a': '180', 'note': '3/5 × 300'}},
       '11': {'a': {'a': 'Đức, because he did the most spins (400)'}, 'b': {'a': '0.245', 'note': '98 ÷ 400 (accept 0.25 only with 98/400 seen)'}, 'c': {'a': '1/4 (or 0.25)'}},
       '12': {'': {'a': 'True, True, False, False', 'note': '2 marks for all four; 1 mark for three correct'}},
       '13': {'': {'a': '18', 'note': '0.03 × 600'}},
       '14': {'a': {'a': '0.65 (or 52/80)'}, 'b': {'a': '195', 'note': '0.65 × 300'}},
       '15': {'a': {'a': '0.27'}, 'b': {'a': '0.82', 'note': '1 − 0.18'}, 'c': {'a': '155', 'note': '0.31 × 500'}},
       '80': {'': {'a': '10/36 = 5/18', 'note': 'Grid: difference 0 → 6 ways, 1 → 10, 2 → 8, 3 → 6, 4 → 4, 5 → 2 (36 outcomes). B1 complete correct grid or counts; B1 10 is the greatest count; B1 10/36'}},
       '150': {'a': {'a': '20', 'note': '1/6 × 120'}, 'b': {'a': 'Yes, it is probably biased: 35 is much more than the 20 expected; the relative frequency 35/120 ≈ 0.29 is much bigger than 1/6 ≈ 0.17, and 120 rolls is quite a lot of trials.', 'note': 'B1 a comparison using numbers (35 with 20, or 0.29 with 0.17); B1 conclusion "probably biased" (accept "roll more times to be sure" as well)'}}}

# ---------------- Unit 14 Position and Transformation ----------------
assert (125 + 180) % 360 == 305 and (300 + 180) % 360 == 120
assert (70 + 180) % 360 == 250 and 250 - 180 == 70
mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
assert mid((2, 3), (8, 11)) == (5, 7) and mid((-4, 1), (6, -5)) == (1, -2) and mid((1, 6), (7, -2)) == (4, 2)
assert mid((-1, 2), (7, -4)) == (3, -1) and mid((1, 2), (9, 6)) == (5, 4) and mid((1, 2), (5, 4)) == (3, 3) and mid((5, 4), (9, 6)) == (7, 5)
tr = lambda p, v: (p[0] + v[0], p[1] + v[1])
assert tr((2, 5), (3, -4)) == (5, 1) and tr((-1, -3), (-2, 6)) == (-3, 3)
P8 = [(1, 1), (3, 1), (1, 4)]; Q8 = [tr(p, (4, -5)) for p in P8]; assert Q8 == [(5, -4), (7, -4), (5, -1)]
assert tr(tr((3, -4), (2, 3)), (-5, 1)) == (0, 0)
assert (2 * 4 - 6, 2) == (2, 2) and (-1, 2 * 1 - 4) == (-1, -2) and (-1, 6)[::-1] == (6, -1)
T = [(1, 2), (3, 2), (1, 5)]; assert [(2 * -1 - x, y) for x, y in T] == [(-3, 2), (-5, 2), (-3, 5)] and [(x, 2 * 1 - y) for x, y in T] == [(1, 0), (3, 0), (1, -3)]
assert (7 + -1) / 2 == 3 and 2 * 3 - 0 == 6
cw = lambda p: (p[1], -p[0]); acw = lambda p: (-p[1], p[0])
assert (-4, -1) == (-4, -1) and cw((3, 2)) == (2, -3) and acw((-1, 5)) == (-5, -1)
A12 = [(1, 1), (4, 1), (1, 3)]; assert [cw(p) for p in A12] == [(1, -1), (1, -4), (3, -1)]
assert mid((1, 4), (5, -2)) == (3, 1)
en = lambda p, c, k: (c[0] + k * (p[0] - c[0]), c[1] + k * (p[1] - c[1]))
assert en((2, 3), (0, 0), 3) == (6, 9) and en((4, 2), (1, 1), 2) == (7, 3)
assert (3 * 4, 5 * 4, 2 * (12 + 20)) == (12, 20, 64)
A16 = [(2, 2), (3, 2), (2, 3)]; B16 = [en(p, (1, 1), 3) for p in A16]; assert B16 == [(4, 4), (7, 4), (4, 7)]
assert 60 / (2 * (6 + 4)) == 3 and (6 * 3) * (4 * 3) == 216
pl = lambda pts: [list(p) for p in pts]
u14 = {'unit': 'stage18-unit14', 'title': 'Position and Transformation', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Bearings', 'code': '8Gp.01', 'qs': [
        Q(1, 'Write each direction as a three-figure bearing.', P('a', 'east', 'Answer:', 1, unit='°'), P('b', 'south-west', 'Answer:', 1, unit='°'), P('c', 'north-west', 'Answer:', 1, unit='°')),
        Q(2, 'The diagram shows that the bearing of a school S from a hotel H is 125°. Work out the bearing of the hotel from the school.', P(None, None, 'Answer:', 2, unit='°', lines=2), fig={'kind': 'bearing', 'from': 'H', 'to': 'S', 'bearing': 125}),
        Q(3, 'A boat sails on a bearing of 300°. It turns round and sails back in exactly the opposite direction. On what bearing does it sail now?', P(None, None, 'Answer:', 1, unit='°')),
        H(30, 'A drone flies from its base B on a bearing of 070° to a point P. It then flies due south from P to a point Q. Q is due east of B.', P('a', 'Write down the bearing of B from P.', 'Answer:', 1, unit='°'),
          P('b', 'Work out the size of angle BPQ. Give a reason for your answer.', 'Answer:', 2, unit='°', lines=3), fig={'kind': 'bearing', 'from': 'B', 'to': 'P', 'bearing': 70}),
    ]},
    {'k': 'B', 'title': 'The midpoint of a line segment', 'code': '8Gp.02', 'qs': [
        Q(4, 'Find the midpoint of the line segment joining', P('a', 'A(2, 3) and B(8, 11)', 'Answer:', 1), P('b', 'C(−4, 1) and D(6, −5)', 'Answer:', 1)),
        Q(5, 'On a map of a park, the café is at C(1, 6) and the gate is at G(7, −2). A litter bin is halfway along the straight path CG. Find the coordinates of the litter bin.', P(None, None, 'Answer:', 1)),
        Q(6, 'M(3, −1) is the midpoint of the line segment PQ. P is the point (−1, 2). Find the coordinates of Q.', P(None, None, 'Q = (', 2, lines=2)),
        H(60, 'P is the point (1, 2) and Q is the point (9, 6). Three points on the line segment PQ cut it into four equal parts. Find the coordinates of the three points. Show your method.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'C', 'title': 'Translating 2D shapes', 'code': '8Gp.03', 'qs': [
        Q(7, 'Write down the image of each point after the translation given.', P('a', '(2, 5) translated by the vector (3 over −4)', 'Answer:', 1), P('b', '(−1, −3) translated by the vector (−2 over 6)', 'Answer:', 1)),
        Q(8, 'Triangle P is translated onto triangle Q.', P('a', 'Write down the column vector of this translation.', 'Answer:', 2), P('b', 'Write down the column vector of the translation that maps triangle Q back onto triangle P.', 'Answer:', 1),
          fig={'kind': 'coord', 'x': [-1, 8], 'y': [-5, 5], 'polys': [{'pts': pl(P8), 'l': 'P'}, {'pts': pl(Q8), 'l': 'Q'}]}),
        H(80, 'A point A is translated by the vector (2 over 3). Its image is then translated by the vector (−5 over 1). It ends at the origin, (0, 0). Find the coordinates of A.', P(None, None, 'A = (', 2, lines=3)),
    ]},
    {'k': 'D', 'title': 'Reflecting shapes', 'code': '8Gp.04', 'qs': [
        Q(9, 'Write down the image of each point after the reflection.', P('a', '(6, 2) reflected in the line x = 4', 'Answer:', 1), P('b', '(−1, 4) reflected in the line y = 1', 'Answer:', 1), P('c', '(6, −1) reflected in the line y = x', 'Answer:', 1)),
        Q(10, 'The grid shows triangle T and its image U after a reflection.', P('a', 'Write down the equation of the mirror line.', 'Answer:', 1), P('b', 'Reflect triangle T in the line y = 1. Draw the image on the grid and label it V.', None, 2),
          fig={'kind': 'coord', 'x': [-6, 4], 'y': [-4, 6], 'polys': [{'pts': pl(T), 'l': 'T'}, {'pts': [[-3, 2], [-5, 2], [-3, 5]], 'l': 'U'}]}),
        H(100, 'A reflection maps the point A(2, 7) onto A′(2, −1).', P('a', 'Write down the equation of the mirror line.', 'Answer:', 1), P('b', 'The same reflection maps the point B onto B′(5, 0). Find the coordinates of B.', 'B = (', 1, lines=1)),
    ]},
    {'k': 'E', 'title': 'Rotating shapes', 'code': '8Gp.05', 'qs': [
        Q(11, 'Write down the image of each point after the rotation about the origin, (0, 0).', P('a', '(4, 1) rotated through 180°', 'Answer:', 1), P('b', '(3, 2) rotated through 90° clockwise', 'Answer:', 1), P('c', '(−1, 5) rotated through 90° anticlockwise', 'Answer:', 1)),
        Q(12, 'Describe fully the single transformation that maps shape A onto shape B.', P(None, None, None, 3, lines=2), fig={'kind': 'coord', 'x': [-1, 5], 'y': [-5, 4], 'polys': [{'pts': pl(A12), 'l': 'A'}, {'pts': [list(cw(p)) for p in A12], 'l': 'B'}]}),
        H(120, 'A rotation of 180° maps the point (1, 4) onto the point (5, −2). Find the coordinates of the centre of rotation. Explain your method.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'F', 'title': 'Enlarging shapes', 'code': '8Gp.06', 'qs': [
        Q(13, 'Write down the image of each point after the enlargement.', P('a', '(2, 3), scale factor 3, centre (0, 0)', 'Answer:', 1), P('b', '(4, 2), scale factor 2, centre (1, 1)', 'Answer:', 1, lines=1)),
        Q(14, 'A rectangle 3 cm wide and 5 cm long is enlarged by scale factor 4.', P('a', 'Write down the width and the length of the image.', ['Width =', 'Length ='], 1, unit='cm'), P('b', 'Work out the perimeter of the image.', 'Answer:', 1, unit='cm'), P('c', 'What can you say about the angles of the image?', None, 1, lines=1)),
        Q(15, 'Triangle B is an enlargement of triangle A.', P('a', 'Write down the scale factor of the enlargement.', 'Answer:', 1), P('b', 'Find the coordinates of the centre of enlargement.', 'Answer:', 2, lines=2),
          fig={'kind': 'coord', 'x': [0, 8], 'y': [0, 8], 'polys': [{'pts': pl(A16), 'l': 'A'}, {'pts': pl(B16), 'l': 'B'}]}),
        H(150, 'A rectangle is 6 cm long and 4 cm wide. It is enlarged. The perimeter of the image is 60 cm.\nFind the scale factor of the enlargement and the area of the image.', P(None, None, ['Scale factor =', 'Area ='], 3, lines=3)),
    ]},
]}
k14 = {'1': {'a': {'a': '090'}, 'b': {'a': '225'}, 'c': {'a': '315'}},
       '2': {'': {'a': '305', 'note': '125 + 180. M1 for adding 180'}},
       '3': {'': {'a': '120', 'note': '300 − 180'}},
       '4': {'a': {'a': '(5, 7)'}, 'b': {'a': '(1, −2)'}},
       '5': {'': {'a': '(4, 2)'}},
       '6': {'': {'a': '(7, −4)', 'note': 'P to M is +4 across, −3 up; repeat from M. B1 each coordinate'}},
       '7': {'a': {'a': '(5, 1)'}, 'b': {'a': '(−3, 3)'}},
       '8': {'a': {'a': '(4 over −5)', 'note': 'B1 each number'}, 'b': {'a': '(−4 over 5)'}},
       '9': {'a': {'a': '(2, 2)'}, 'b': {'a': '(−1, −2)'}, 'c': {'a': '(−1, 6)'}},
       '10': {'a': {'a': 'x = −1'}, 'b': {'a': 'V has vertices (1, 0), (3, 0) and (1, −3)', 'note': 'B2 correct triangle; B1 two vertices correct'}},
       '11': {'a': {'a': '(−4, −1)'}, 'b': {'a': '(2, −3)'}, 'c': {'a': '(−5, −1)'}},
       '12': {'': {'a': 'Rotation, 90° clockwise, centre (0, 0)', 'note': 'B1 rotation; B1 90° clockwise (or 270° anticlockwise); B1 centre (0, 0) or the origin'}},
       '13': {'a': {'a': '(6, 9)'}, 'b': {'a': '(7, 3)', 'note': 'from (1, 1): 3 across, 1 up, doubled to 6 across, 2 up'}},
       '14': {'a': {'a': 'Width 12, length 20'}, 'b': {'a': '64'}, 'c': {'a': 'They are the same (all 90°)'}},
       '15': {'a': {'a': '3'}, 'b': {'a': '(1, 1)', 'note': 'lines through corresponding vertices meet there. M1 for at least two correct ray lines or (1, 1) with one coordinate wrong'}},
       '30': {'a': {'a': '250', 'note': '070 + 180'}, 'b': {'a': '70', 'note': 'The north line at P and the north line at B are parallel, so angle BPQ = 70° (alternate angles; PQ points due south). Or: triangle BQP has a right angle at Q and angle PBQ = 90° − 70° = 20°, so BPQ = 70°. B1 70; B1 reason'}},
       '60': {'': {'a': '(3, 3), (5, 4) and (7, 5)', 'note': 'The midpoint of PQ is (5, 4); the midpoints of P to (5, 4) and of (5, 4) to Q give the other two (or each step is 2 across, 1 up). B1 (5, 4); B1 (3, 3) and (7, 5)'}},
       '80': {'': {'a': '(3, −4)', 'note': 'total vector (−3 over 4); undo it from (0, 0). M1 for (−3 over 4) or one coordinate correct'}},
       '100': {'a': {'a': 'y = 3', 'note': 'halfway between 7 and −1'}, 'b': {'a': '(5, 6)', 'note': '0 is 3 below y = 3, so B is 3 above'}},
       '120': {'': {'a': '(3, 1)', 'note': 'The centre of a 180° rotation is the midpoint of a point and its image: ((1 + 5)/2, (4 − 2)/2). M1 for using the midpoint'}},
       '150': {'': {'a': 'Scale factor 3; area 216 cm²', 'note': 'Original perimeter 2 × (6 + 4) = 20 cm; 60 ÷ 20 = 3. Image 18 cm by 12 cm. B1 scale factor 3; M1 18 and 12; A1 216 cm²'}}}

# ---------------- Unit 15 Distance, Area and Volume ----------------
km = lambda mi: Fr(mi) * 8 / 5; mi = lambda k: Fr(k) * 5 / 8
assert km(30) == 48 and mi(120) == 75 and km(Fr('12.5')) == 20
assert max([('40 km', 40), ('30 miles', km(30)), ('45 km', 45), ('26 miles', km(26))], key=lambda t: t[1])[0] == '30 miles'
assert km(75) == 120 and km(55) == 88 > 80
assert km(50) / 64 == Fr(5, 4)
assert 9 * 4 == 36 and (9**2 + 4**2) == 97 and 3**2 + 4**2 == 25   # parallelogram drawn with slant 5 (offset 3, height 4)
assert Fr(1, 2) * (6 + 10) * 5 == 40 and 54 / 9 == 6
assert Fr(1, 2) * (15 + 25) * 6 == 120 and 120 / 8 == 15
x = 8; assert Fr(1, 2) * (x + x + 4) * 5 == 50
assert Fr(1, 2) * 10 * 4 * 9 == 180 and 18 * 15 == 270 and 360 / 24 == 15
assert Fr(1, 2) * 30 * 40 * 100 == 60000 and 60000 / 1000 == 60
assert Fr(1, 2) * 8 * 6 * 10 == 240 and 240 / (Fr(1, 2) * 4 * 15) == 8
assert 6**2 + 8**2 == 10**2 and 2 * Fr(1, 2) * 6 * 8 + (6 + 8 + 10) * 5 == 168
assert 6 * 6 + 4 * Fr(1, 2) * 6 * 9 == 144
assert 4 * 15 == 60
assert (360 - 10 * 10) / 4 == 65 and 65 / (Fr(1, 2) * 10) == 13
u15 = {'unit': 'stage18-unit15', 'title': 'Distance, Area and Volume', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Converting between miles and kilometres', 'code': '8Gg.07', 'qs': [
        Q(1, 'Use 5 miles ≈ 8 km to convert these distances.', P('a', '30 miles to kilometres', 'Answer:', 1, unit='km'), P('b', '120 km to miles', 'Answer:', 1, unit='miles'), P('c', '12.5 miles to kilometres', 'Answer:', 1, unit='km')),
        Q(2, 'Draw a ring around the greatest distance. Use 5 miles ≈ 8 km.', P(ring=['40 km', '30 miles', '45 km', '26 miles'], m=1)),
        Q(3, 'Use 5 miles ≈ 8 km.', P('a', 'Change 75 miles per hour (mph) into km/h.', 'Answer:', 1, unit='km/h'),
          P('b', 'The speed limit on a road is 80 km/h. A visitor’s car shows its speed in mph. He drives at 55 mph. Is he driving faster than the speed limit? Show your working.', 'Answer:', 2, lines=2)),
        H(30, 'Use 5 miles ≈ 8 km.\nA car travels at a steady speed of 64 km/h. How long does it take to travel 50 miles? Give your answer in hours and minutes.', P(None, None, 'Answer:', 3, lines=3)),
    ]},
    {'k': 'B', 'title': 'The area of a parallelogram and trapezium', 'code': '8Gg.08', 'qs': [
        Q(4, 'Work out the area of the parallelogram.', P(None, None, 'Answer:', 2, unit='cm²', lines=2), fig={'kind': 'shape', 'pts': [[0, 0], [9, 0], [12, 4], [3, 4]], 's': ['9 cm', '5 cm', '', ''], 'alt': {'v': 3, 't': '4 cm'}}),
        Q(5, 'Work out the area of the trapezium.', P(None, None, 'Answer:', 2, unit='cm²', lines=2), fig={'kind': 'shape', 'pts': [[0, 0], [10, 0], [8, 5], [2, 5]], 's': ['10 cm', '', '6 cm', ''], 'alt': {'v': 3, 't': '5 cm'}}),
        Q(6, 'A tile in the shape of a parallelogram has an area of 54 cm². Its base is 9 cm. Work out its perpendicular height.', P(None, None, 'Answer:', 1, unit='cm')),
        Q(7, 'A vegetable plot is a trapezium. Its parallel sides are 15 m and 25 m long, and the perpendicular distance between them is 6 m.', P('a', 'Work out the area of the plot.', 'Answer:', 2, unit='m²', lines=2),
          P('b', 'One packet of seeds is enough for 8 m². How many packets are needed for the whole plot?', 'Answer:', 1)),
        H(70, 'A trapezium has parallel sides of x cm and (x + 4) cm. Its perpendicular height is 5 cm and its area is 50 cm².\nForm an equation and solve it to find x.', P(None, None, 'x =', 3, lines=3)),
    ]},
    {'k': 'C', 'title': 'Calculating the volume of triangular prisms', 'code': '8Gg.09', 'qs': [
        Q(8, 'Work out the volume of the triangular prism.', P(None, None, 'Answer:', 2, unit='cm³', lines=2), fig={'kind': 'solid', 'solid': 'triprism', 'labels': {'a': '10 cm', 'h': '4 cm', 'l': '9 cm'}}),
        Q(9, 'A chocolate box is a triangular prism. Its cross-section has an area of 18 cm² and the box is 15 cm long. Work out its volume.', P(None, None, 'Answer:', 1, unit='cm³')),
        Q(10, 'A triangular prism has a volume of 360 cm³. Its cross-section has an area of 24 cm². Work out its length.', P(None, None, 'Answer:', 1, unit='cm')),
        Q(11, 'A water trough is a triangular prism 100 cm long. Its ends are right-angled triangles with shorter sides 30 cm and 40 cm.', P('a', 'Work out the volume of the trough.', 'Answer:', 2, unit='cm³', lines=2), P('b', 'How many litres of water does the trough hold when it is full?', 'Answer:', 1, unit='litres'),
          fig={'kind': 'solid', 'solid': 'triprism', 'right': True, 'labels': {'a': '30 cm', 'h': '40 cm', 'l': '100 cm'}}),
        H(110, 'Prism A and prism B are both triangular prisms with the same volume.\nPrism A: triangle base 8 cm, triangle height 6 cm, length 10 cm\nPrism B: triangle base 4 cm, triangle height 15 cm\nWork out the length of prism B.', P(None, None, 'Answer:', 2, unit='cm', lines=3)),
    ]},
    {'k': 'D', 'title': 'Calculating the surface area of triangular prisms and pyramids', 'code': '8Gg.10', 'qs': [
        Q(12, 'The ends of this triangular prism are right-angled triangles with sides 6 cm, 8 cm and 10 cm. The prism is 5 cm long. Work out its total surface area.', P(None, None, 'Answer:', 3, unit='cm²', lines=3),
          fig={'kind': 'solid', 'solid': 'triprism', 'right': True, 'labels': {'a': '8 cm', 'h': '6 cm', 'l': '5 cm'}}),
        Q(13, 'A square-based pyramid has a base of side 6 cm. Each triangular face has a slant height of 9 cm. Work out its total surface area.', P(None, None, 'Answer:', 2, unit='cm²', lines=2), fig={'kind': 'solid', 'solid': 'pyramid', 'labels': {'a': '6 cm', 'b': '6 cm', 'l': '9 cm'}}),
        Q(14, 'Complete the table.', P(None, None, None, 2, table={'head': ['Solid', 'Faces', 'Edges', 'Vertices'], 'rows': [['Triangular prism', '', '', ''], ['Square-based pyramid', '', '', '']]})),
        H(150, 'A square-based pyramid has a base of side 10 cm. Its total surface area is 360 cm². Work out the slant height of each triangular face.', P(None, None, 'Answer:', 3, unit='cm', lines=3)),
    ]},
]}
k15 = {'1': {'a': {'a': '48'}, 'b': {'a': '75'}, 'c': {'a': '20'}},
       '2': {'': {'a': '30 miles (≈ 48 km)', 'note': '26 miles ≈ 41.6 km'}},
       '3': {'a': {'a': '120'}, 'b': {'a': 'Yes: 55 mph ≈ 88 km/h, which is more than 80 km/h', 'note': 'M1 55 ÷ 5 × 8; A1 88 with "yes"'}},
       '4': {'': {'a': '36', 'note': '9 × 4. M1 for 9 × 4 (not 9 × 5)'}},
       '5': {'': {'a': '40', 'note': '½ × (6 + 10) × 5. M1 for a correct method'}},
       '6': {'': {'a': '6'}},
       '7': {'a': {'a': '120', 'note': '½ × (15 + 25) × 6. M1'}, 'b': {'a': '15'}},
       '8': {'': {'a': '180', 'note': '½ × 10 × 4 = 20 cm²; 20 × 9. M1 for 20'}},
       '9': {'': {'a': '270'}},
       '10': {'': {'a': '15'}},
       '11': {'a': {'a': '60 000', 'note': '½ × 30 × 40 = 600 cm²; × 100. M1 for 600'}, 'b': {'a': '60', 'note': '1 litre = 1000 cm³'}},
       '12': {'': {'a': '168', 'note': 'two triangles 2 × 24 = 48; rectangles 6 × 5 + 8 × 5 + 10 × 5 = 120. M1 triangles; M1 rectangles; A1 168'}},
       '13': {'': {'a': '144', 'note': 'base 36 + 4 × (½ × 6 × 9 = 27). M1 for 27 or 108'}},
       '14': {'': {'a': 'Triangular prism: 5, 9, 6. Square-based pyramid: 5, 8, 5', 'note': '1 mark for each row'}},
       '30': {'': {'a': '1 hour 15 minutes', 'note': '50 miles = 80 km; 80 ÷ 64 = 1.25 h. M1 80 km; M1 80 ÷ 64; A1 1 h 15 min'}},
       '70': {'': {'a': 'x = 8', 'note': '½ × (2x + 4) × 5 = 50 → 2x + 4 = 20 (or 5x + 10 = 50). B1 equation; M1 correct step; A1 8'}},
       '110': {'': {'a': '8', 'note': 'A: ½ × 8 × 6 × 10 = 240 cm³; B: cross-section ½ × 4 × 15 = 30 cm², 240 ÷ 30. M1 for 240'}},
       '150': {'': {'a': '13', 'note': '360 − 100 = 260 for 4 triangles; 65 cm² each; ½ × 10 × l = 65. M1 260; M1 65; A1 13'}}}

# ---------------- Unit 16 Interpreting and Discussing Results ----------------
fd = [4, 8, 14, 10, 4]; assert sum(fd) == 40 and fd.index(max(fd)) == 2 and fd[3] == 10 and fd[0] + fd[1] == 12 and Fr(fd[3] + fd[4], 40) * 100 == 35
ts = [15, 25, 30, 35, 35, 50]; rises = [b - a for a, b in zip(ts, ts[1:])]
assert ts[2] == 30 and rises.index(max(rises)) == 4 and rises.count(max(rises)) == 1 and Fr(ts[-1] - ts[0], 5) == 7 and ts[-1] + 7 == 57
sl = {2: [3, 5, 8], 3: [0, 2, 2, 6, 9], 4: [1, 4, 4, 4, 7], 5: [2, 6]}
vals = sorted(10 * s + l for s, ls in sl.items() for l in ls); assert len(vals) == 15
assert sum(v > 40 for v in vals) == 7 and vals[7] == 39 and max(set(vals), key=vals.count) == 44 and vals[-1] - vals[0] == 33
v2 = sorted(vals + [60]); assert (v2[7] + v2[8]) / 2 == 40 and max(set(v2), key=v2.count) == 44 and v2[-1] - v2[0] == 37
times = [34, 27, 41, 38, 29, 33, 45, 30, 27, 36]; assert sorted(times) == [27, 27, 29, 30, 33, 34, 36, 38, 41, 45]
pie = {'Mango': 120, 'Banana': 90, 'Lychee': 60, 'Watermelon': 90}; assert sum(pie.values()) == 360
assert Fr(120, 360) * 36 == 12 and Fr(90, 360) == Fr(1, 4) and Fr(120 - 60, 360) * 36 == 6
tr16 = [10, 14, 12, 4]; assert sum(tr16) == 40 and [n * 9 for n in tr16] == [90, 126, 108, 36]
assert Fr(120, 360) * 30 == 10 == Fr(100, 360) * 36
d = [7, 3, 9, 3, 8]; assert Fr(sum(d), 5) == 6 and sorted(d)[2] == 7 and max(set(d), key=d.count) == 3 and max(d) - min(d) == 6
s_ = [6, 7, 7, 8, 42]; assert Fr(sum(s_), 5) == 14 and sorted(s_)[2] == 7
assert 5 * 72 - 4 * 70 == 80
u16 = {'unit': 'stage18-unit16', 'title': 'Interpreting and Discussing Results', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Interpreting and drawing frequency diagrams', 'code': '8Ss.03', 'qs': [
        Q(1, 'The frequency diagram shows the times, t seconds, that 40 students took to run 100 m. The first class is 13 ≤ t < 14, the next is 14 ≤ t < 15, and so on.',
          P('a', 'Write down the modal class.', 'Answer:', 1), P('b', 'How many students took less than 15 seconds?', 'Answer:', 1), P('c', 'Explain why there are no gaps between the bars.', None, 1, lines=2),
          fig={'kind': 'barchart', 'labels': ['13–14', '14–15', '15–16', '16–17', '17–18'], 'values': fd, 'gap': False, 'ymax': 16, 'step': 2, 'ylabel': 'Frequency', 'xlabel': 'Time, t seconds'}),
        Q(2, None, P('a', 'Is the number of pets a family has discrete or continuous data? Write D or C.', 'Answer:', 1), P('b', 'Is the mass of a watermelon discrete or continuous data? Write D or C.', 'Answer:', 1),
          P('c', 'One of the runners in the frequency diagram above took exactly 16 seconds. Write down the class that contains this time.', 'Answer:', 1)),
        H(20, 'Use the frequency diagram of the 40 runners above. The coach says that any student who took 16 seconds or more needs extra practice. What percentage of the 40 students need extra practice?', P(None, None, 'Answer:', 2, unit='%', lines=2)),
    ]},
    {'k': 'B', 'title': 'Time series graphs', 'code': '8Ss.04', 'qs': [
        Q(3, 'The time series graph shows how many ice creams a shop sold each week for 6 weeks.', P('a', 'How many ice creams did the shop sell in week 3?', 'Answer:', 1), P('b', 'Describe the trend in the sales.', None, 1, lines=1),
          P('c', 'Between which two weeks did the sales increase the most?', 'Answer:', 1),
          fig={'kind': 'linegraph', 'x': {'min': 1, 'max': 7, 'step': 1, 'label': 'Week'}, 'y': {'min': 0, 'max': 60, 'step': 5, 'label': 'Ice creams sold'}, 'series': [{'pts': [[i + 1, v] for i, v in enumerate(ts)]}]}),
        Q(4, 'Put a tick in the correct box for each statement about time series graphs.', P(tf=['Time goes on the horizontal axis.', 'The plotted points are joined with straight lines.', 'A value read from the line between two plotted points is exact.', 'The trend is the general direction in which the values change.'], m=2)),
        H(40, 'Use the time series graph of ice-cream sales above.', P('a', 'Work out the mean increase in sales per week from week 1 to week 6.', 'Answer:', 2, lines=2), P('b', 'Use your answer to estimate the sales in week 7.', 'Answer:', 1)),
    ]},
    {'k': 'C', 'title': 'Stem-and-leaf diagrams', 'code': '8Ss.05', 'qs': [
        Q(5, 'The stem-and-leaf diagram shows the heights of 15 sunflower plants.', P('a', 'How many plants are taller than 40 cm?', 'Answer:', 1), P('b', 'Find the median height.', 'Answer:', 1, unit='cm'), P('c', 'Find the mode.', 'Answer:', 1, unit='cm'), P('d', 'Find the range.', 'Answer:', 1, unit='cm'),
          fig={'kind': 'stemleaf', 'stems': list(sl), 'right': list(sl.values()), 'key': 'Key: 3 | 2 means 32 cm'}),
        Q(6, 'These are the times, in seconds, that 10 students took to solve a puzzle.\n34   27   41   38   29   33   45   30   27   36\nShow the times in an ordered stem-and-leaf diagram. The stems are drawn for you.', P(None, None, None, 2, fig={'kind': 'stemleaf', 'stems': [2, 3, 4], 'right': [[], [], []], 'key': 'Key: 2 | 7 means 27 seconds'})),
        H(60, 'One more sunflower, 60 cm tall, is added to the 15 plants in the stem-and-leaf diagram above. Find the new median, mode and range. Say which of them have changed.', P(None, None, ['Median =', 'Mode =', 'Range ='], 3, lines=2)),
    ]},
    {'k': 'D', 'title': 'Pie charts', 'code': '8Ss.06', 'qs': [
        Q(7, 'The pie chart shows the favourite fruits of 36 students.', P('a', 'How many students chose mango?', 'Answer:', 1), P('b', 'What fraction of the students chose banana?', 'Answer:', 1), P('c', 'How many more students chose mango than lychee?', 'Answer:', 1),
          fig={'kind': 'pie', 'labels': list(pie), 'values': list(pie.values()), 'angles': True, 'title': '36 students'}),
        Q(8, 'The table shows how 40 people travel to work. Work out the angle of each sector for a pie chart.', P(None, None, None, 2, table={'head': ['Transport', 'Walk', 'Bicycle', 'Bus', 'Car'], 'rows': [['Number of people', '10', '14', '12', '4'], ['Angle', '', '', '', '']]})),
        H(80, 'Two pie charts show the favourite sports of two classes. Class 8A has 30 students and its “swimming” sector is 120°. Class 8B has 36 students and its “swimming” sector is 100°.\nAli says, “More students in 8A chose swimming, because their sector is bigger.” Show that Ali is wrong.', P(None, None, None, 2, lines=3)),
    ]},
    {'k': 'E', 'title': 'Representing data', 'code': '8Ss.07', 'qs': [
        Q(9, 'Choose the best chart or diagram for each set of data.', *[P(l, q, None, 1, ring=['bar chart', 'pie chart', 'time series graph', 'frequency diagram', 'stem-and-leaf diagram']) for l, q in (
            ('a', 'the share of a family’s monthly spending on food, rent, travel and savings'), ('b', 'the temperature in Huế at noon every day for a month'),
            ('c', 'the masses of 200 newborn babies, put into groups'), ('d', 'the test scores of 18 students, showing every score in order'))]),
        Q(10, 'Vy draws a chart of the masses of 30 apples, grouped 100 ≤ m < 120, 120 ≤ m < 140, and so on. She leaves gaps between the bars. Give one way to improve her chart.', P(None, None, None, 1, lines=2)),
        H(100, 'Lan draws a pie chart and a bar chart of the same data: the favourite sports of 30 students.\nGive one thing that is easier to see from the pie chart, and one thing that is easier to see from the bar chart.', P(None, None, ['Pie chart:', 'Bar chart:'], 2, lines=1)),
    ]},
    {'k': 'F', 'title': 'Using statistics', 'code': '8Ss.08', 'qs': [
        Q(11, 'Ngọc’s scores in five spelling tests are 7, 3, 9, 3, 8. Find', P('a', 'the mean', 'Answer:', 1), P('b', 'the median', 'Answer:', 1), P('c', 'the mode', 'Answer:', 1), P('d', 'the range', 'Answer:', 1)),
        Q(12, 'Tuấn and Kiệt play badminton. The table shows the points they scored in their last 10 games. Write two comparisons of their scores.', P(None, None, None, 2, lines=3),
          table={'head': ['', 'Mean', 'Range'], 'rows': [['Tuấn', '15', '4'], ['Kiệt', '17', '12']]}),
        Q(13, 'The monthly pay of the five workers in a small café is 6, 7, 7, 8 and 42 million VND.', P('a', 'Work out the mean pay.', 'Answer:', 1, unit='million VND'), P('b', 'Which average, the mean or the median, better describes the pay of a typical worker? Give a reason.', None, 1, lines=2)),
        H(130, 'Hoa’s mean mark in four tests is 70. After her fifth test, her mean mark for all five tests is 72. What mark did she get in the fifth test?', P(None, None, 'Answer:', 2, lines=3)),
    ]},
]}
k16 = {'1': {'a': {'a': '15 ≤ t < 16'}, 'b': {'a': '12', 'note': '4 + 8'}, 'c': {'a': 'Time is continuous data: every time between 13 and 18 seconds fits in a class, with no gaps between classes.'}},
       '2': {'a': {'a': 'D'}, 'b': {'a': 'C'}, 'c': {'a': '16 ≤ t < 17'}},
       '3': {'a': {'a': '30'}, 'b': {'a': 'Sales go up (an increasing trend)'}, 'c': {'a': 'Week 5 and week 6', 'note': 'an increase of 15'}},
       '4': {'': {'a': 'True, True, False, True', 'note': '2 marks for all four; 1 mark for three correct'}},
       '5': {'a': {'a': '7'}, 'b': {'a': '39', 'note': 'the 8th value'}, 'c': {'a': '44'}, 'd': {'a': '33', 'note': '56 − 23'}},
       '6': {'': {'a': '2 | 7 7 9;  3 | 0 3 4 6 8;  4 | 1 5', 'note': 'B2 all correct and in order; B1 all leaves correct but not in order, or one error'}},
       '7': {'a': {'a': '12', 'note': '120/360 × 36'}, 'b': {'a': '1/4', 'note': '90/360'}, 'c': {'a': '6', 'note': '60/360 × 36'}},
       '8': {'': {'a': 'Walk 90°, Bicycle 126°, Bus 108°, Car 36°', 'note': '1 person = 9°. B2 all four; B1 two or three correct'}},
       '9': {'a': {'a': 'Pie chart (it shows shares)'}, 'b': {'a': 'Time series graph (change over time)'}, 'c': {'a': 'Frequency diagram (grouped continuous data)'}, 'd': {'a': 'Stem-and-leaf diagram (keeps every value)'}},
       '10': {'': {'a': 'Remove the gaps: mass is continuous, so the bars should touch (or use a continuous scale on the horizontal axis)'}},
       '11': {'a': {'a': '6'}, 'b': {'a': '7'}, 'c': {'a': '3'}, 'd': {'a': '6'}},
       '12': {'': {'a': 'Kiệt scores more points on average (higher mean, 17 against 15). Tuấn is more consistent (smaller range, 4 against 12).', 'note': 'B1 each comparison in context, using the mean and the range'}},
       '13': {'a': {'a': '14'}, 'b': {'a': 'Median (7 million VND): the mean is pulled up by the one large value of 42', 'note': 'answer and reason needed'}},
       '20': {'': {'a': '35', 'note': '10 + 4 = 14 students; 14/40 × 100. M1 for 14'}},
       '40': {'a': {'a': '7', 'note': '(50 − 15) ÷ 5. M1 for 35 ÷ 5'}, 'b': {'a': '57', 'note': '50 + 7; follow through their (a)'}},
       '60': {'': {'a': 'Median 40, mode 44, range 37. The median and the range change; the mode stays the same.', 'note': 'Median = (39 + 41) ÷ 2 (16 values); range 60 − 23. 1 mark each'}},
       '80': {'': {'a': '8A: 120/360 × 30 = 10 students. 8B: 100/360 × 36 = 10 students. The same number chose swimming.', 'note': 'M1 one correct calculation; A1 both 10 with conclusion'}},
       '100': {'': {'a': 'Pie chart: the fraction (share) of the class choosing each sport. Bar chart: the actual number of students choosing each sport (or comparing numbers exactly).', 'note': 'B1 each'}},
       '130': {'': {'a': '80', 'note': '5 × 72 = 360; 4 × 70 = 280; 360 − 280. M1 for 360 and 280'}}}

os.makedirs(OUT, exist_ok=True)
for paper, key in ((u11, k11), (u12, k12), (u13, k13), (u14, k14), (u15, k15), (u16, k16)):
    i = 0; nk = {}   # number the questions in order; the key follows its question
    for s in paper['sections']:
        assert s['qs'][-1].get('hard') and sum(1 for q in s['qs'] if q.get('hard')) == 1, (paper['unit'], s['k'])
        for q in s['qs']: i += 1; nk[str(i)] = key[str(q['n'])]; q['n'] = i
    assert len(nk) == len(key), (paper['unit'], 'unused key entries')
    key = nk
    parts = {(str(q['n']), p.get('l', '')): p['m'] for s in paper['sections'] for q in s['qs'] for p in q['parts']}
    keyparts = {(n, l) for n, d in key.items() for l in d}
    assert set(parts) == keyparts, (paper['unit'], set(parts) ^ keyparts)
    ns = [q['n'] for s in paper['sections'] for q in s['qs']]; assert ns == list(range(1, len(ns) + 1)), ns
    total = sum(parts.values()); assert 38 <= total <= 56 and 16 <= len(ns) <= 24, (paper['unit'], total, len(ns))
    assert 'question ' not in json.dumps(paper).lower().replace('thinking question', ''), (paper['unit'], 'question numbers are renumbered: refer to "above" instead')
    assert '✓' not in json.dumps(paper, ensure_ascii=False) + json.dumps(key, ensure_ascii=False)
    json.dump(paper, open(f"{OUT}/{paper['unit']}.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'unit': paper['unit'], 'answers': key}, open(f"{OUT}/{paper['unit']}.key.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    print(paper['unit'], len(ns), 'questions', total, 'marks')
