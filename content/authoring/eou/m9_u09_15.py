#!/usr/bin/env python3
"""End of Unit Tests: Maths Stage 9 Units 9-15 (school EOS style, Camday originals; method of m8_pilot.py).
Writes web/content/eou/<unit>.json (paper) and <unit>.key.json (answer key). Arithmetic in the keys is asserted below."""
import json, math, os, itertools
from fractions import Fraction as Fr
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../web/content/eou')


def P(l=None, q=None, a=None, m=1, **k):   # one part
    d = {'l': l, 'q': q, 'a': a, 'm': m, **k}
    return {x: y for x, y in d.items() if y is not None}


def H(n, q, *parts, **k):   # the harder thinking question that ends each section (owner 22 Dec)
    return Q(n, q, *parts, hard=True, **k)


def Q(n, q, *parts, **k):
    return {'n': n, 'q': q, 'parts': list(parts), **k}


TF2 = '2 marks for all four; 1 mark for three correct'

# ---------------- Unit 9 Sequences and functions ----------------
def terms(a, f, n):
    out = [a]
    while len(out) < n: out.append(f(out[-1]))
    return out
assert [round(3.2 + 1.3 * k, 1) for k in range(6)] == [3.2, 4.5, 5.8, 7.1, 8.4, 9.7]
assert [n * n + 1 for n in range(1, 8)] == [2, 5, 10, 17, 26, 37, 50] and terms(1, lambda t: 4 * t, 6)[4:] == [256, 1024]
assert terms(5, lambda t: 2 * t - 3, 4) == [5, 7, 11, 19]
s = [7, 10, 15, 22, 31]; d1 = [b - a for a, b in zip(s, s[1:])]; assert d1 == [3, 5, 7, 9] and {b - a for a, b in zip(d1, d1[1:])} == {2} and 31 + 11 == 42
assert [n * n + 4 for n in (1, 2, 3, 10)] == [5, 8, 13, 104]
v = terms(4, lambda t: 3 * t, 8); assert v[5] < 2000 < v[6] and v[6] == 2916   # day 7
hoa = terms(10, lambda t: 2 * t, 10); an = terms(100, lambda t: t + 50, 10)
assert [h > a for h, a in zip(hoa, an)].index(True) + 1 == 7 and hoa[6] == 640 and an[6] == 400 and hoa[5] == 320 and an[5] == 350
assert [4 * n + 5 for n in (1, 2, 3, 4)] == [9, 13, 17, 21] and [34 - 4 * n for n in (1, 2, 3, 4)] == [30, 26, 22, 18] and [1.5 * n - 1 for n in (1, 2, 3, 4)] == [0.5, 2, 3.5, 5]
assert 7 * 20 - 3 == 137 and (250 + 3) % 7 != 0 and 7 * 36 - 3 == 249 and 7 * 37 - 3 == 256
assert [3 * n + 11 for n in (1, 2, 3)] == [14, 17, 20] and (77 - 11) / 3 == 22
assert [n * n + 3 for n in range(1, 6)] == [4, 7, 12, 19, 28] and [n * n - 1 for n in range(1, 6)] == [0, 3, 8, 15, 24] and 2 * 9**2 == 162
assert (48 - 23) / (9 - 4) == 5 and 5 * 4 + 3 == 23 and min(n for n in range(1, 100) if 5 * n + 3 > 200) == 40 and 5 * 40 + 3 == 203
f = lambda x: 3 * x**2 - 5; assert f(4) == 43 and f(-2) == 7 and f(5) == f(-5) == 70
assert [5 - x * x for x in (-2, -1, 0, 1, 3)] == [1, 4, 5, 4, -4] and (27 + 8) / 5 == 7 and 5 * 7 - 8 == 27
assert (4 - 1)**2 + 6 == 15 and (-2 - 1)**2 + 6 == 15
u9 = {'unit': 'stage19-unit09', 'title': 'Sequences and Functions', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Generating sequences', 'code': '9As.01', 'qs': [
        Q(1, 'Write down the next two terms of each sequence.', P('a', '3.2, 4.5, 5.8, 7.1, …', 'Answer:', 1), P('b', '2, 5, 10, 17, 26, …', 'Answer:', 1), P('c', '1, 4, 16, 64, …', 'Answer:', 1)),
        Q(2, 'The first term of a sequence is 5. The term-to-term rule is ‘multiply by 2, then subtract 3’.\nWrite down the next three terms.', P(None, None, 'Answer:', 2, lines=2)),
        Q(3, 'Here is a sequence: 7, 10, 15, 22, 31, …\nPut a tick in the correct box for each statement.', P(tf=['The sequence is linear.', 'The second differences are all 2.', 'The next term is 42.', 'Every term in the sequence is odd.'], m=2)),
        Q(4, 'The position-to-term rule of a sequence is: term = (position)² + 4', P('a', 'Write down the first three terms.', 'Answer:', 1), P('b', 'Work out the 10th term.', 'Answer:', 1)),
        Q(5, 'A new video has 4 views on day 1. Each day it has 3 times as many views as on the day before.\nOn which day does it first have more than 2000 views in one day?', P(None, None, 'Day', 2, lines=2)),
        H(50, 'Hoa and An save money each week.\nHoa saves 10 000 VND in week 1, and each week she saves double the amount she saved the week before.\nAn saves 100 000 VND in week 1, and each week he saves 50 000 VND more than the week before.\nIn which week does Hoa first save more than An in that week? Show your working.', P(None, None, 'Week', 3, lines=4)),
    ]},
    {'k': 'B', 'title': 'Using the nth term', 'code': '9As.02', 'qs': [
        Q(6, 'Find an expression for the nth term of each sequence.', P('a', '9, 13, 17, 21, …', 'Answer:', 1), P('b', '30, 26, 22, 18, …', 'Answer:', 1), P('c', '0.5, 2, 3.5, 5, …', 'Answer:', 1)),
        Q(7, 'The nth term of a sequence is 7n − 3.', P('a', 'Work out the 20th term.', 'Answer:', 1), P('b', 'Show that 250 is not a term of this sequence.', None, 2, lines=3)),
        Q(8, 'Row 1 of a school hall has 14 chairs. Each row has 3 more chairs than the row in front of it.', P('a', 'Write an expression for the number of chairs in row n.', 'Answer:', 1), P('b', 'Which row has 77 chairs?', 'Row', 1, lines=1)),
        Q(9, 'Use the square numbers to help you.', P('a', 'Find the nth term of 4, 7, 12, 19, 28, …', 'Answer:', 1),
          P('b', 'Draw a ring around the nth term of 0, 3, 8, 15, 24, …', None, 1, ring=['n² + 1', '3n − 3', 'n² − 1', '2n² − 2']),
          P('c', 'The nth term of a sequence is 2n². Which term is equal to 162?', 'Answer:', 1, lines=1)),
        H(90, 'A linear sequence has 4th term 23 and 9th term 48.', P('a', 'Find an expression for the nth term.', 'Answer:', 2, lines=2), P('b', 'Find the first term of the sequence that is greater than 200.', 'Answer:', 1, lines=2)),
    ]},
    {'k': 'C', 'title': 'Representing functions', 'code': '9As.03', 'qs': [
        Q(10, 'Here is a function machine.\nx → square → × 3 → − 5 → y', P('a', 'Find y when x = 4.', 'y =', 1), P('b', 'Find y when x = −2.', 'y =', 1), P('c', 'Write the function as an equation.', 'y =', 1),
          P('d', 'The output is 70. Find both possible inputs.', 'x =', 2, lines=2)),
        Q(11, 'Write each function machine as an equation.', P('a', 'x → + 4 → square → y', 'y =', 1), P('b', 'x → cube → ÷ 2 → y', 'y =', 1)),
        Q(12, 'Complete the table of values for y = 5 − x².', P(None, None, None, 2), table={'head': ['x', '−2', '−1', '0', '1', '3'], 'rows': [['y', '', '', '', '', '']]}),
        Q(13, 'A function is y = 5x − 8.', P('a', 'Find the inverse function. Write x in terms of y.', 'x =', 1, lines=1), P('b', 'Use your answer to find the input when the output is 27.', 'x =', 1)),
        Q(14, 'Tuan writes the function machine x → − 1 → × 5 → y as the equation y = 5x − 1. Explain his mistake and write the correct equation.', P(None, None, None, 1, lines=2)),
        H(140, 'Here is a function machine. k is a number.\nx → − 1 → square → + k → y\nThe input 4 gives the output 15.', P('a', 'Find the value of k.', 'k =', 1, lines=1), P('b', 'A different input also gives the output 15. Find this input.', 'x =', 2, lines=3)),
    ]},
]}
k9 = {'1': {'a': {'a': '8.4, 9.7'}, 'b': {'a': '37, 50', 'note': 'differences 3, 5, 7, 9, 11, 13 (n² + 1)'}, 'c': {'a': '256, 1024', 'note': '× 4'}},
      '2': {'': {'a': '7, 11, 19', 'note': '1 mark for two correct terms'}},
      '3': {'': {'a': 'False, True, True, False', 'note': 'Differences 3, 5, 7, 9; next 31 + 11 = 42; 10 is even. ' + TF2}},
      '4': {'a': {'a': '5, 8, 13'}, 'b': {'a': '104'}},
      '5': {'': {'a': 'Day 7', 'note': '4, 12, 36, 108, 324, 972, 2916. M1 for the terms listed up to 972 or beyond'}},
      '50': {'': {'a': 'Week 7', 'note': 'Hoa: 10, 20, 40, 80, 160, 320, 640 thousand; An: 100, 150, 200, 250, 300, 350, 400 thousand. Week 6: 320 < 350; week 7: 640 > 400. M1 each sequence continued correctly, A1 week 7'}},
      '6': {'a': {'a': '4n + 5'}, 'b': {'a': '34 − 4n'}, 'c': {'a': '1.5n − 1'}},
      '7': {'a': {'a': '137'}, 'b': {'a': '7n − 3 = 250 gives 7n = 253 and n = 36.1…, not a whole number', 'note': 'Or: the 36th term is 249 and the 37th is 256. M1 for 7n = 253 or 249 seen'}},
      '8': {'a': {'a': '3n + 11'}, 'b': {'a': '22', 'note': '3n + 11 = 77'}},
      '9': {'a': {'a': 'n² + 3'}, 'b': {'a': 'n² − 1'}, 'c': {'a': '9', 'note': 'the 9th term: n² = 81'}},
      '90': {'a': {'a': '5n + 3', 'note': 'difference (48 − 23) ÷ 5 = 5. M1 for 5'}, 'b': {'a': '203', 'note': '5n + 3 > 200 gives n > 39.4, so n = 40'}},
      '10': {'a': {'a': '43'}, 'b': {'a': '7'}, 'c': {'a': 'y = 3x² − 5'}, 'd': {'a': 'x = 5 or x = −5', 'note': '3x² = 75, x² = 25. M1 for x² = 25; A1 both values'}},
      '11': {'a': {'a': 'y = (x + 4)²'}, 'b': {'a': 'y = x³/2', 'note': 'or y = x³ ÷ 2'}},
      '12': {'': {'a': '1, 4, 5, 4, −4', 'note': '1 mark for three or four correct'}},
      '13': {'a': {'a': 'x = (y + 8)/5'}, 'b': {'a': '7', 'note': '(27 + 8) ÷ 5'}},
      '14': {'': {'a': 'The machine subtracts 1 first and then multiplies by 5, but his equation multiplies first. Correct: y = 5(x − 1), which is 5x − 5.'}},
      '140': {'a': {'a': 'k = 6', 'note': '(4 − 1)² = 9 and 9 + k = 15'}, 'b': {'a': 'x = −2', 'note': '(x − 1)² = 9, so x − 1 = 3 or −3. M1 for x − 1 = −3'}}}

# ---------------- Unit 10 Graphs ----------------
assert (18 - 3 * 0) / 2 == 9 and 18 / 3 == 6 and (48 - 3 * 8) / 4 == 6 and 48 / 3 == 16 and 2 * 5 - 3 * -2 == 16
sols = [(b, d) for b in range(0, 8) for d in range(0, 11) if 15000 * b + 10000 * d == 100000 and b >= 1 and d >= 1]; assert sols == [(2, 7), (4, 4), (6, 1)]
assert [4 - 2 * x for x in (-1, 0, 1, 2, 3)] == [6, 4, 2, 0, -2] and [60 / v for v in (10, 20, 30, 40)] == [6, 3, 2, 1.5]
tk = [(a, c) for a in range(0, 13) for c in range(0, 17) if 50000 * a + 30000 * c == 480000]; assert tk == [(0, 16), (3, 11), (6, 6), (9, 1)] and [p for p in tk if sum(p) == 12] == [(6, 6)]
assert 20 / 5 == 4 and 20 / 2 == 10 and [4 - x * x for x in range(-3, 4)] == [-5, 0, 3, 4, 3, 0, -5]
on = lambda x, y: y == 7 - 2 * x; assert [on(*p) for p in ((0, 7), (2, 3), (3, -1), (5, -3), (-1, 9))] == [True, True, False, True, True]
a_ = 24 / 6; assert a_ == 4 and 24 / 3 == 8 and 4 * 3 + 3 * 4 == 24
assert (16 - 4) / (3 - -1) == 3 and 4 - 3 * -1 == 7 and (3 - -1) / (2 - 0) == 2
assert (9 - 1) / (6 - 2) == 2 and 5 - 2 * 1 == 3 and -3 / 2 == -1.5
assert 9 / 0.5 == 18 and 9 / 0.75 == 12 and 60 / 40 == 1.5 and 1.5 * 300 == 450
assert 6 / (20 / 60) == 18 and 0.1 * 30 == 3 == 0.3 * (30 - 20) and 0.1 * 40 == 4 and 6 - 4 == 2
u10 = {'unit': 'stage19-unit10', 'title': 'Graphs', 'minutes': 60, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Functions', 'code': '9As.04', 'qs': [
        Q(1, 'x and y satisfy 3x + 4y = 48.', P('a', 'Find y when x = 8.', 'y =', 1), P('b', 'Find x when y = 0.', 'x =', 1)),
        Q(2, 'Show that (5, −2) is a solution of 2x − 3y = 16.', P(None, None, None, 1, lines=2)),
        Q(3, 'A bánh mì costs 15 000 VND and a drink costs 10 000 VND. Hà spends exactly 100 000 VND on b bánh mì and d drinks.', P('a', 'Write an equation linking b and d.', 'Answer:', 1),
          P('b', 'Hà buys at least one of each. List all the possible pairs of values (b, d).', 'Answer:', 2, lines=3)),
        Q(4, 'Draw a ring around the inverse function (as x increases, y decreases and x × y stays the same).', P(ring=['y = 3x', 'xy = 36', 'x + y = 36', 'y = x − 36'], m=1)),
        Q(5, 'y = 4 − 2x', P('a', 'Complete the table of values.', None, 2, table={'head': ['x', '−1', '0', '1', '2', '3'], 'rows': [['y', '', '', '', '', '']]}),
          P('b', 'Explain how the table shows that the graph of y = 4 − 2x is a straight line.', None, 1, lines=2)),
        Q(6, 'A journey is 60 km long. The speed v km/h and the time t hours satisfy vt = 60. Complete the table.', P(None, None, None, 2, table={'head': ['Speed v (km/h)', '10', '20', '30', '40'], 'rows': [['Time t (hours)', '', '', '', '']]})),
        H(60, 'At a water park an adult ticket costs 50 000 VND and a child ticket costs 30 000 VND. A group of 12 people pays exactly 480 000 VND.\nFind how many adults and how many children are in the group. Show your working.', P(None, None, ['Adults:', 'Children:'], 3, lines=4)),
    ]},
    {'k': 'B', 'title': 'Plotting graphs', 'code': '9As.05', 'qs': [
        Q(7, 'The line 3x + 2y = 18', P('a', 'Find where the line crosses the y-axis.', '( , )', 1), P('b', 'Find where the line crosses the x-axis.', '( , )', 1),
          P('c', 'Draw the line on the grid.', None, 1, fig={'kind': 'coord', 'x': [-1, 8], 'y': [-1, 10]})),
        Q(8, 'y = 4 − x²', P('a', 'Complete the table of values.', None, 2, table={'head': ['x', '−3', '−2', '−1', '0', '1', '2', '3'], 'rows': [['y', '', '', '', '', '', '', '']]}),
          P('b', 'Plot the points on the grid and join them with a smooth curve.', None, 2, fig={'kind': 'coord', 'x': [-3, 3], 'y': [-6, 5]}),
          P('c', 'Write down the highest value of y.', 'y =', 1)),
        Q(9, 'Draw a ring around each point that lies on the line y = 7 − 2x.', P(ring=['(0, 7)', '(2, 3)', '(3, −1)', '(5, −3)', '(−1, 9)'], ringAll=True, m=2)),
        H(90, 'The line ax + 3y = 24 crosses the x-axis at (6, 0).', P('a', 'Find the value of a.', 'a =', 1, lines=1), P('b', 'Find where the line crosses the y-axis.', '( , )', 1),
          P('c', 'Does the point (3, 4) lie on the line? Show how you know.', None, 1, lines=2)),
    ]},
    {'k': 'C', 'title': 'Gradient and intercept', 'code': '9As.06', 'qs': [
        Q(10, 'Write down the gradient and the y-intercept of each line.', P('a', 'y = 5x − 2', ['gradient =', 'y-intercept ='], 1), P('b', 'y = 7 − 4x', ['gradient =', 'y-intercept ='], 1),
          P('c', '2y = 6x + 10', ['gradient =', 'y-intercept ='], 1, lines=1), P('d', '4x + 2y = 9', ['gradient =', 'y-intercept ='], 1, lines=1)),
        Q(11, 'A line passes through (−1, 4) and (3, 16).', P('a', 'Find the gradient of the line.', 'Gradient =', 1, lines=1), P('b', 'Find the equation of the line.', 'y =', 1, lines=2)),
        Q(12, 'Draw a ring around each line that is parallel to y = −3x + 2.', P(ring=['y = 3x − 2', 'y = 5 − 3x', '3x + y = 8', '2y = −6x + 1', 'y = −x/3'], ringAll=True, m=2)),
        Q(13, 'Find the equation of the line on the grid.', P(None, None, 'y =', 2, lines=2), fig={'kind': 'coord', 'x': [-2, 4], 'y': [-5, 7], 'lines': [{'m': 2, 'c': -1}], 'points': [{'x': 0, 'y': -1}, {'x': 2, 'y': 3}]}),
        H(130, 'Line L passes through (2, 1) and (6, 9).\nLine M is parallel to L and passes through (1, 5).\nFind where line M crosses the x-axis.', P(None, None, '( , )', 3, lines=4)),
    ]},
    {'k': 'D', 'title': 'Interpreting graphs', 'code': '9As.07', 'qs': [
        Q(14, 'The distance–time graph shows Tâm’s bike ride from home to a lake and back.', P('a', 'How far is the lake from Tâm’s home?', 'Answer:', 1, unit='km'), P('b', 'For how long did Tâm stop?', 'Answer:', 1, unit='minutes'),
          P('c', 'Work out Tâm’s speed on the way to the lake. Give your answer in km/h.', 'Answer:', 2, unit='km/h', lines=2),
          P('d', 'Was Tâm faster on the way to the lake or on the way home? Give a reason using the graph.', None, 1, lines=2),
          fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 90, 'step': 15, 'label': 'Time (minutes)'}, 'y': {'min': 0, 'max': 10, 'step': 1, 'label': 'Distance from home (km)'}, 'series': [{'pts': [[0, 0], [30, 9], [45, 9], [90, 0]]}]}),
        Q(15, 'A runner’s distance–time graph is a straight line through (0, 0) and (40, 60). Time t is in seconds and distance d is in metres.', P('a', 'Work out the runner’s speed.', 'Answer:', 1, unit='m/s'),
          P('b', 'Write an equation for d in terms of t.', 'd =', 1), P('c', 'At the same speed, how far would she run in 5 minutes?', 'Answer:', 1, unit='m', lines=1)),
        Q(16, 'Put a tick in the correct box for each statement about distance–time graphs.', P(tf=['A horizontal line means the object has stopped.', 'A steeper line means a slower speed.', 'A line sloping down means the object is moving back towards its start.', 'The height of the line shows the speed.'], m=2)),
        H(160, 'Huy walks from school to a park 6 km away. 20 minutes after Huy leaves, his sister Linh cycles from the school to the same park along the same road. The graph shows both journeys.',
          P('a', 'Work out Linh’s speed in km/h.', 'Answer:', 1, unit='km/h', lines=1), P('b', 'How many minutes after Huy leaves does Linh pass him, and how far from school are they?', ['Time:', 'Distance:'], 1),
          P('c', 'How far from the park is Huy when Linh arrives there?', 'Answer:', 1, unit='km', lines=1),
          fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 60, 'step': 10, 'label': 'Time after Huy leaves (minutes)'}, 'y': {'min': 0, 'max': 6, 'step': 1, 'label': 'Distance from school (km)'}, 'series': [{'pts': [[0, 0], [60, 6]], 'label': 'Huy'}, {'pts': [[20, 0], [40, 6]], 'label': 'Linh'}]}),
    ]},
]}
k10 = {'1': {'a': {'a': 'y = 6'}, 'b': {'a': 'x = 16'}},
       '2': {'': {'a': '2 × 5 − 3 × (−2) = 10 + 6 = 16'}},
       '3': {'a': {'a': '15 000b + 10 000d = 100 000', 'note': 'or 3b + 2d = 20'}, 'b': {'a': '(2, 7), (4, 4), (6, 1)', 'note': '2 marks all three and no others; 1 mark for two correct'}},
       '4': {'': {'a': 'xy = 36'}},
       '5': {'a': {'a': '6, 4, 2, 0, −2', 'note': '1 mark for three or four correct'}, 'b': {'a': 'y goes down by the same amount (2) each time x goes up by 1'}},
       '6': {'': {'a': '6, 3, 2, 1.5', 'note': '1 mark for two or three correct'}},
       '60': {'': {'a': 'Adults 6, children 6', 'note': '5a + 3c = 48 (in 10 000s) has whole-number solutions (0, 16), (3, 11), (6, 6), (9, 1); only (6, 6) gives 12 people. M1 equation, M1 solutions listed or tested, A1'}},
       '7': {'a': {'a': '(0, 9)'}, 'b': {'a': '(6, 0)'}, 'c': {'a': 'Straight line through (0, 9) and (6, 0)'}},
       '8': {'a': {'a': '−5, 0, 3, 4, 3, 0, −5', 'note': '1 mark for five or six correct'}, 'b': {'a': 'Seven points plotted and joined with a smooth ∩-shaped curve', 'note': 'B1 points, B1 smooth curve (not straight segments)'}, 'c': {'a': 'y = 4'}},
       '9': {'': {'a': '(0, 7), (2, 3), (5, −3), (−1, 9)', 'note': '(3, −1) is not on the line: 7 − 6 = 1. 2 marks all four and no others; 1 mark for three correct and none wrong'}},
       '90': {'a': {'a': 'a = 4', 'note': '6a = 24'}, 'b': {'a': '(0, 8)'}, 'c': {'a': 'Yes: 4 × 3 + 3 × 4 = 24'}},
       '10': {'a': {'a': 'gradient 5, y-intercept −2'}, 'b': {'a': 'gradient −4, y-intercept 7'}, 'c': {'a': 'gradient 3, y-intercept 5', 'note': 'y = 3x + 5'}, 'd': {'a': 'gradient −2, y-intercept 4.5', 'note': 'y = −2x + 4.5'}},
       '11': {'a': {'a': '3', 'note': '(16 − 4) ÷ (3 − (−1)) = 12 ÷ 4'}, 'b': {'a': 'y = 3x + 7', 'note': '4 = 3 × (−1) + c'}},
       '12': {'': {'a': 'y = 5 − 3x, 3x + y = 8, 2y = −6x + 1', 'note': 'all have gradient −3. 2 marks all three and no others; 1 mark for two correct and none wrong'}},
       '13': {'': {'a': 'y = 2x − 1', 'note': 'B1 gradient 2, B1 intercept −1'}},
       '130': {'': {'a': '(−1.5, 0)', 'note': 'gradient of L = 8 ÷ 4 = 2 (M1); M: y = 2x + 3 (M1); 0 = 2x + 3 gives x = −1.5 (A1)'}},
       '14': {'a': {'a': '9 km'}, 'b': {'a': '15 minutes'}, 'c': {'a': '18 km/h', 'note': '9 km in 30 minutes = half an hour. M1 for 9 ÷ 0.5 or 0.3 km per minute'}, 'd': {'a': 'On the way to the lake: that part of the graph is steeper (18 km/h, home 12 km/h)'}},
       '15': {'a': {'a': '1.5 m/s'}, 'b': {'a': 'd = 1.5t'}, 'c': {'a': '450 m', 'note': '5 minutes = 300 s'}},
       '16': {'': {'a': 'True, False, True, False', 'note': TF2}},
       '160': {'a': {'a': '18 km/h', 'note': '6 km in 20 minutes'}, 'b': {'a': '30 minutes, 3 km from school', 'note': 'both needed'}, 'c': {'a': '2 km', 'note': 'Linh arrives at 40 minutes; Huy is 4 km from school then'}}}

# ---------------- Unit 11 Ratio and proportion ----------------
def simp(*v):
    g = 0
    for x in v: g = math.gcd(g, x)
    return tuple(x // g for x in v)
assert simp(45, 75) == (3, 5) and simp(1200, 400) == (3, 1) and simp(24, 36, 60) == (2, 3, 5) and simp(250, 75) == (10, 3)
assert 840000 // 7 * 3 == 360000 and 840000 // 7 * 4 == 480000
assert Fr(5, 8) * 240 == 150 and Fr(3, 8) * 240 == 90
assert 56 // (9 - 2) * 2 == 16
assert 36 // 2 * 10 == 180
assert 8.4 * 25000 / 100000 == 2.1 and 3.5 * 100000 / 25000 == 14
ad, ch = 72 * 4 // 9, 72 * 5 // 9; assert (ad, ch) == (32, 40) and simp(ad - 8, ch + 4) == (6, 11)
r, l, o = 2 * 4, 3 * 4, 3 * 5 // 3 * 3; assert (r, l, o) == (8, 12, 15) and Fr(l, r) == Fr(3, 2) and Fr(o, l) == Fr(5, 4) and 35 % (o - r) == 0 and 35 // (o - r) * l == 60
assert 58000 / 4 * 7 == 101500 and 6 * 10 / 4 == 15 and [36 / 3, 36 / 4] == [12, 9]
assert 46000 / 2 == 23000 and 110000 / 5 == 22000 and 50 * 4 / 80 == 2.5
assert 21 / 6 == 3.5 and 3.5 * 10 == 35 and 3 * 12 / 6 == 6 and 40 * 25000 == 1000000 and 3750000 / 25000 == 150
assert (120 * 15 - 120 * 5) / (120 + 30) == 8
u11 = {'unit': 'stage19-unit11', 'title': 'Ratio and Proportion', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Using ratios', 'code': '9Nf.07', 'qs': [
        Q(1, 'Write each ratio in its simplest form.', P('a', '45 : 75', '=', 1), P('b', '1.2 kg : 400 g', '=', 1, lines=1), P('c', '24 : 36 : 60', '=', 1), P('d', '2.5 : 0.75', '=', 1, lines=1)),
        Q(2, 'Lan and Mai share 840 000 VND in the ratio 3 : 4. How much does each person get?', P(None, None, ['Lan:', 'Mai:'], 2, unit='VND', lines=2)),
        Q(3, 'In a library, the ratio of fiction books to non-fiction books is 5 : 3.', P('a', 'What fraction of the books are fiction?', 'Answer:', 1), P('b', 'There are 240 books. How many are non-fiction?', 'Answer:', 1, lines=1)),
        Q(4, 'On a farm, the ratio of chickens to ducks is 9 : 2. There are 56 more chickens than ducks. How many ducks are there?', P(None, None, 'Answer:', 2, lines=2)),
        Q(5, 'A fruit stall sells mangoes, papayas and dragon fruit in the ratio 5 : 2 : 3. One day it sells 36 papayas. How many fruits does it sell altogether that day?', P(None, None, 'Answer:', 2, lines=2)),
        Q(6, 'A map has a scale of 1 : 25 000.', P('a', 'A road is 8.4 cm long on the map. How long is the real road, in km?', 'Answer:', 1, unit='km', lines=1),
          P('b', 'Two temples are 3.5 km apart. How far apart are they on the map, in cm?', 'Answer:', 1, unit='cm', lines=1)),
        Q(7, 'At a puppet show, the ratio of adults to children is 4 : 5. There are 72 people. Then 8 adults leave and 4 more children arrive.\nWrite the new ratio of adults to children in its simplest form.', P(None, None, 'Answer:', 2, lines=3)),
        H(70, 'In a garden, the ratio of roses to lilies is 2 : 3 and the ratio of lilies to orchids is 4 : 5.\nThere are 35 more orchids than roses. How many lilies are there?', P(None, None, 'Answer:', 3, lines=4)),
    ]},
    {'k': 'B', 'title': 'Direct and inverse proportion', 'code': '9Nf.08', 'qs': [
        Q(8, '4 packets of rice noodles cost 58 000 VND. How much do 7 of the same packets cost?', P(None, None, 'Answer:', 2, unit='VND', lines=2)),
        Q(9, '6 farmers take 10 hours to harvest a rice field. How long would 4 farmers take, working at the same rate?', P(None, None, 'Answer:', 2, unit='hours', lines=2)),
        Q(10, 'Put a tick in the correct box for each statement.', P(tf=['The cost of petrol and the number of litres bought are in direct proportion.', 'For a fixed journey, the speed and the time taken are in direct proportion.',
                                                                    'The number of people sharing a cake equally and the size of each share are in inverse proportion.', 'A child’s age and height are in direct proportion.'], m=2)),
        Q(11, 'y is inversely proportional to x. Write the two missing numbers in the table.', P(None, None, None, 2), table={'head': ['x', '2', '3', '6', '?'], 'rows': [['y', '18', '?', '6', '4']]}),
        Q(12, 'A shop sells rice in two bags: 2 kg for 46 000 VND, or 5 kg for 110 000 VND. Which bag is better value? Show your working.', P(None, None, 'Answer:', 2, lines=3)),
        Q(13, 'A slow train takes 4 hours to travel from Huế to Đà Nẵng and back at an average speed of 50 km/h. How long would a faster train take for the same trip at 80 km/h? Give your answer in hours and minutes.', P(None, None, 'Answer:', 2, lines=2)),
        Q(14, 'y is directly proportional to x, so y = kx. When x = 6, y = 21.', P('a', 'Find the value of k.', 'k =', 1), P('b', 'Find y when x = 10.', 'y =', 1)),
        Q(15, 'At a market, 1 US dollar is worth 25 000 VND.', P('a', 'Change 40 US dollars into VND.', 'Answer:', 1, unit='VND'), P('b', 'Change 3 750 000 VND into US dollars.', 'Answer:', 1, unit='US dollars', lines=1)),
        Q(16, 'Linh says, “3 people take 12 minutes to wash the dishes after a party, so 6 people will take 24 minutes.”\nExplain Linh’s mistake and find the correct time.', P(None, None, 'Answer:', 2, unit='minutes', lines=2)),
        H(160, 'A school camp has enough food for 120 students for 15 days. After 5 days, 30 more students join the camp.\nFor how many more days will the food last? Show your working.', P(None, None, 'Answer:', 3, unit='days', lines=4)),
    ]},
]}
k11 = {'1': {'a': {'a': '3 : 5'}, 'b': {'a': '3 : 1', 'note': '1200 : 400'}, 'c': {'a': '2 : 3 : 5'}, 'd': {'a': '10 : 3', 'note': '250 : 75'}},
       '2': {'': {'a': 'Lan 360 000 VND, Mai 480 000 VND', 'note': '1 part = 120 000. M1 for 840 000 ÷ 7'}},
       '3': {'a': {'a': '5/8'}, 'b': {'a': '90'}},
       '4': {'': {'a': '16', 'note': '7 parts = 56, 1 part = 8, cars = 2 parts. M1 for 56 ÷ 7'}},
       '5': {'': {'a': '180', 'note': '2 parts = 36, 1 part = 18, 10 parts. M1 for 18'}},
       '6': {'a': {'a': '2.1 km', 'note': '210 000 cm'}, 'b': {'a': '14 cm', 'note': '350 000 ÷ 25 000'}},
       '7': {'': {'a': '6 : 11', 'note': '32 adults and 40 children; then 24 : 44. M1 for 32 and 40'}},
       '70': {'': {'a': '60', 'note': 'roses : lilies : orchids = 8 : 12 : 15 (M1); 7 parts = 35, 1 part = 5 (M1); lilies 12 × 5 = 60 (A1)'}},
       '8': {'': {'a': '101 500 VND', 'note': '1 packet = 14 500 VND. M1'}},
       '9': {'': {'a': '15 hours', 'note': 'inverse: 6 × 10 = 60 farmer-hours, 60 ÷ 4. M1 for 60'}},
       '10': {'': {'a': 'True, False, True, False', 'note': TF2}},
       '11': {'': {'a': 'y = 12 when x = 3; x = 9 when y = 4', 'note': 'xy = 36. 1 mark each'}},
       '12': {'': {'a': 'The 5 kg bag', 'note': '2 kg: 23 000 VND per kg; 5 kg: 22 000 VND per kg. M1 for both unit prices (or another correct comparison)'}},
       '13': {'': {'a': '2 hours 30 minutes', 'note': 'distance 200 km; 200 ÷ 80 = 2.5. M1 for 200 (or 4 × 50/80)'}},
       '14': {'a': {'a': 'k = 3.5'}, 'b': {'a': 'y = 35'}},
       '15': {'a': {'a': '1 000 000 VND'}, 'b': {'a': '150 US dollars'}},
       '16': {'': {'a': '6 minutes', 'note': 'More people take less time (inverse proportion): 3 × 12 = 36 person-minutes, 36 ÷ 6. B1 explanation, B1 6 minutes'}},
       '160': {'': {'a': '8 days', 'note': 'Food left = 120 × 10 = 1200 student-days (M1); 150 students (M1); 1200 ÷ 150 = 8 (A1)'}}}

# ---------------- Unit 12 Probability ----------------
x = Fr(1) - Fr('0.35') - Fr('0.2') - Fr('0.15'); assert x == Fr('0.3') and Fr('0.35') + Fr('0.2') == Fr('0.55') and 1 - x == Fr('0.7')
c = list(range(1, 21)); assert [n for n in c if n % 5 == 0 and n % 2] == [5, 15] and Fr(len([n for n in c if n < 4 or n > 16]), 20) == Fr(7, 20)
assert (1 - Fr('0.25')) / 5 == Fr('0.15')
assert 1 - Fr('0.12') - Fr('0.05') == Fr('0.83') and 300 * Fr('0.83') == 249
pb = (1 - Fr('0.4')) / 3; assert pb == Fr('0.2') and 12 / pb == 60
assert Fr(3, 8) == Fr(3, 3 + 5) and Fr(2, 7) == Fr(3 - 1, 8 - 1) and Fr(30, 40) == Fr(45, 60) == Fr(3, 4)
assert Fr('0.5') * Fr('0.3') == Fr('0.15') != Fr('0.12')
prods = [a * b for a in range(1, 5) for b in range(1, 4)]; assert Fr(sum(p % 2 == 0 for p in prods), 12) == Fr(2, 3) and Fr(sum(p > 6 for p in prods), 12) == Fr(1, 4)
assert Fr('0.2')**2 == Fr('0.04') and 2 * Fr('0.2') * Fr('0.8') == Fr('0.32') and Fr(1, 2) * Fr(2, 6) == Fr(1, 6)
assert Fr(sum(t.count('H') == 2 for t in itertools.product('HT', repeat=3)), 8) == Fr(3, 8)
primes = {2, 3, 5, 7, 11}; assert Fr(sum(a + b in primes for a in range(1, 7) for b in range(1, 7)), 36) == Fr(5, 12) == Fr(15, 36)
assert Fr(74, 200) == Fr('0.37') and Fr('0.37') * 1000 == 370 and 400 // 5 == 80
assert Fr(9 + 15 + 22, 200) == Fr('0.23')
x6 = 1 - Fr('0.1') - Fr('0.15') - Fr('0.15') - Fr('0.2') - Fr('0.15'); assert x6 == Fr('0.25') and 500 * x6 == 125 and (Fr('0.15') + Fr('0.2') + x6) * 300 == 180
u12 = {'unit': 'stage19-unit12', 'title': 'Probability', 'minutes': 55, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Mutually exclusive events', 'code': '9Sp.01', 'qs': [
        Q(1, 'A spinner can land on red, blue, green or yellow. The table shows the probabilities.', P('a', 'Find the value of x.', 'x =', 1), P('b', 'Find P(red or blue).', 'Answer:', 1), P('c', 'Find P(not green).', 'Answer:', 1),
          table={'head': ['Colour', 'red', 'blue', 'green', 'yellow'], 'rows': [['Probability', '0.35', '0.2', 'x', '0.15']]}),
        Q(2, 'A card is picked at random from cards numbered 1 to 20.', P('a', 'Are the events ‘a multiple of 5’ and ‘an odd number’ mutually exclusive? Explain your answer.', None, 1, lines=2),
          P('b', 'Find P(the number is less than 4 or greater than 16).', 'Answer:', 1, lines=1)),
        Q(3, 'A bag has only red, blue and white beads. P(red) = 3x, P(blue) = 2x and P(white) = 0.25. Find the value of x.', P(None, None, 'x =', 2, lines=2)),
        Q(4, 'The probability that a bus is late is 0.12. The probability that it is early is 0.05. Otherwise it is on time.', P('a', 'Find the probability that the bus is on time.', 'Answer:', 1), P('b', 'How many of 300 buses would you expect to be on time?', 'Answer:', 1, lines=1)),
        H(40, 'A bag contains only red, green and blue counters. P(red) = 0.4. The probability of green is twice the probability of blue. There are 12 blue counters in the bag.\nHow many counters are in the bag altogether?', P(None, None, 'Answer:', 3, lines=4)),
    ]},
    {'k': 'B', 'title': 'Independent events', 'code': '9Sp.02', 'qs': [
        Q(5, 'Put a tick in the correct box for each statement.', P(tf=['Rolling a 6 on a dice and then rolling a 6 on the next roll are independent events.', 'Taking a red sweet from a bag and eating it, and then taking a red sweet, are independent events.',
                                                                   '‘It is very cloudy today’ and ‘it rains today’ are independent events.', 'A coin landing on heads and a spinner landing on blue are independent events.'], m=2)),
        Q(6, 'A fair coin has landed on tails 5 times in a row. Khoa says, “The next toss is more likely to be heads.”\nExplain why Khoa is wrong, and write down P(heads) for the next toss.', P(None, None, 'P(heads) =', 2, lines=2)),
        Q(7, 'A bag has 3 green and 5 yellow balls. Two balls are taken, one after the other.', P('a', 'The first ball is green and it is put back. Find P(the second ball is green).', 'Answer:', 1),
          P('b', 'The first ball is green and it is not put back. Find P(the second ball is green).', 'Answer:', 1)),
        Q(8, 'A town recorded 100 days. On 30 of the 40 rainy days there was a traffic jam. On 45 of the 60 dry days there was a traffic jam.\nDo these results suggest that ‘it rains’ and ‘there is a traffic jam’ are independent? Explain your answer.', P(None, None, None, 2, lines=3)),
        H(80, 'For two events A and B, P(A) = 0.5, P(B) = 0.3 and P(A and B) = 0.12.', P('a', 'Are A and B independent? Show how you know.', None, 2, lines=2), P('b', 'Are A and B mutually exclusive? Explain.', None, 1, lines=2)),
    ]},
    {'k': 'C', 'title': 'Combined events', 'code': '9Sp.03', 'qs': [
        Q(9, 'Spinner A is numbered 1, 2, 3, 4. Spinner B is numbered 1, 2, 3. Both spinners are fair. They are spun and the two scores are multiplied.', P('a', 'Complete the table.', None, 1, fig={'kind': 'ctable', 'cols': ['×', '1', '2', '3'], 'rows': [['1', '', '', ''], ['2', '', '', ''], ['3', '', '', ''], ['4', '', '', '']]}),
          P('b', 'Find P(the product is even).', 'Answer:', 1), P('c', 'Find P(the product is greater than 6).', 'Answer:', 1)),
        Q(10, 'The probability that Nam’s bus is late is 0.2 on any day, independently of other days. The tree diagram shows Monday and Tuesday.', P('a', 'Complete the tree diagram.', None, 1, fig={'kind': 'tree', 'a': [['late', '0.2'], ['not late', '']], 'b': [['late', ''], ['not late', '']]}),
          P('b', 'Find P(the bus is late on both days).', 'Answer:', 1, lines=1), P('c', 'Find P(the bus is late on exactly one of the two days).', 'Answer:', 2, lines=2)),
        Q(11, 'A fair coin is tossed and a fair dice is rolled. Find P(heads and a score greater than 4).', P(None, None, 'Answer:', 1, lines=1)),
        Q(12, 'Three fair coins are tossed.', P('a', 'List all the possible outcomes.', None, 1, lines=2), P('b', 'Find P(exactly two heads).', 'Answer:', 1)),
        H(120, 'Two fair dice are rolled and the scores are added.\nShow that P(the total is a prime number) = 5/12.', P(None, None, None, 3, lines=5)),
    ]},
    {'k': 'D', 'title': 'Chance experiments', 'code': '9Sp.04', 'qs': [
        Q(13, 'A drawing pin is dropped 200 times. It lands point up 74 times.', P('a', 'Find the relative frequency of landing point up.', 'Answer:', 1), P('b', 'Estimate how many times it would land point up in 1000 drops.', 'Answer:', 1)),
        Q(14, 'A spinner has 5 equal sections numbered 1 to 5. It is spun 400 times and lands on 5 a total of 136 times.', P('a', 'If the spinner is fair, how many times would you expect it to land on 5?', 'Answer:', 1),
          P('b', 'Do you think the spinner is fair? Give a reason.', None, 1, lines=2)),
        Q(15, 'Put a tick in the correct box for each statement.', P(tf=['As the number of trials increases, the relative frequency usually gets closer to the theoretical probability.', 'If a fair dice is rolled 60 times, there will be exactly 10 sixes.',
                                                                    'A relative frequency from 1000 trials is usually more reliable than one from 50 trials.', 'A relative frequency can be greater than 1.'], m=2)),
        Q(16, 'Three groups drop a bottle cap and count how often it lands standing upright.', P('a', 'Whose results are the most reliable? Give a reason.', None, 1, lines=1),
          P('b', 'Use all the results to estimate the probability that the cap lands upright.', 'Answer:', 2, lines=2),
          table={'head': ['Group', 'Number of drops', 'Number upright'], 'rows': [['Group 1', '40', '9'], ['Group 2', '60', '15'], ['Group 3', '100', '22']]}),
        H(160, 'A dice is rolled 500 times. The table shows the relative frequency of each score.', P('a', 'How many times did the dice land on 6?', 'Answer:', 1, lines=2),
          P('b', 'The dice is rolled 300 more times. Estimate how many times it will land on an even number.', 'Answer:', 2, lines=3),
          table={'head': ['Score', '1', '2', '3', '4', '5', '6'], 'rows': [['Relative frequency', '0.1', '0.15', '0.15', '0.2', '0.15', '?']]}),
    ]},
]}
k12 = {'1': {'a': {'a': '0.3'}, 'b': {'a': '0.55'}, 'c': {'a': '0.7'}},
       '2': {'a': {'a': 'No: 5 and 15 are multiples of 5 and also odd, so both can happen together'}, 'b': {'a': '7/20', 'note': '1, 2, 3 and 17, 18, 19, 20'}},
       '3': {'': {'a': 'x = 0.15', 'note': '5x + 0.25 = 1. M1 for 5x = 0.75'}},
       '4': {'a': {'a': '0.83'}, 'b': {'a': '249'}},
       '40': {'': {'a': '60', 'note': 'P(green) + P(blue) = 0.6 (M1); P(blue) = 0.2 (M1); 12 ÷ 0.2 = 60 (A1)'}},
       '5': {'': {'a': 'True, False, False, True', 'note': TF2}},
       '6': {'': {'a': 'P(heads) = 1/2', 'note': 'B1: the coin has no memory; each toss is independent of the ones before. B1: 1/2'}},
       '7': {'a': {'a': '3/8'}, 'b': {'a': '2/7'}},
       '8': {'': {'a': 'Yes: P(jam) is the same on rainy and dry days, 30/40 = 45/60 = 0.75', 'note': 'M1 both proportions; A1 conclusion'}},
       '80': {'a': {'a': 'No: P(A) × P(B) = 0.15, not 0.12', 'note': 'M1 for 0.5 × 0.3; A1'}, 'b': {'a': 'No: P(A and B) = 0.12 is not 0, so A and B can happen together'}},
       '9': {'a': {'a': 'Rows: 1, 2, 3 / 2, 4, 6 / 3, 6, 9 / 4, 8, 12'}, 'b': {'a': '8/12 = 2/3'}, 'c': {'a': '3/12 = 1/4', 'note': '8, 9, 12'}},
       '10': {'a': {'a': 'Monday: not late 0.8. Tuesday branches: late 0.2, not late 0.8 on both pairs'}, 'b': {'a': '0.04'}, 'c': {'a': '0.32', 'note': '0.2 × 0.8 + 0.8 × 0.2. M1 for one product 0.16'}},
       '11': {'': {'a': '1/6', 'note': '1/2 × 2/6'}},
       '12': {'a': {'a': 'HHH, HHT, HTH, THH, HTT, THT, TTH, TTT'}, 'b': {'a': '3/8'}},
       '120': {'': {'a': '15 of the 36 equally likely totals are prime, and 15/36 = 5/12', 'note': 'Totals 2 (1 way), 3 (2), 5 (4), 7 (6), 11 (2). B1 sample space of 36, M1 count 15, A1 simplify to 5/12'}},
       '13': {'a': {'a': '0.37', 'note': '74/200'}, 'b': {'a': '370'}},
       '14': {'a': {'a': '80'}, 'b': {'a': 'No, probably biased: 136 is much more than the 80 expected in a large number of spins'}},
       '15': {'': {'a': 'True, False, True, False', 'note': TF2}},
       '16': {'a': {'a': 'Group 3, because it did the most drops'}, 'b': {'a': '0.23', 'note': '(9 + 15 + 22) ÷ 200 = 46/200. M1 for 46 and 200'}},
       '160': {'a': {'a': '125', 'note': 'relative frequency of 6 = 1 − 0.75 = 0.25; 0.25 × 500'}, 'b': {'a': '180', 'note': 'P(even) ≈ 0.15 + 0.2 + 0.25 = 0.6 (M1); 0.6 × 300 (A1)'}}}

# ---------------- Unit 13 Position and transformation ----------------
back = lambda b: (b + 180) % 360
assert back(64) == 244 and back(290) == 110 and 7.2 * 50000 / 100000 == 3.6 and 4.5 * 100000 / 50000 == 9 and (600 / 50, 450 / 50) == (12, 9) and 360 - 210 == 150
assert 9.6 * 25000 / 100000 == 2.4 and 2.4 / 4 * 60 == 36 and back(305) == 125
assert back(120) == 300 and (300 - 30) % 360 == 270 and 360 - 270 == 90   # angle PQR between bearings 300° and 030°
mid = lambda A, B: ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
frac = lambda A, B, t: (A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1]))
assert mid((-4, 7), (6, -1)) == (1, 3) and mid((-4, 6), (6, -2)) == (1, 2) and frac((-3, 1), (9, 10), Fr(2, 3)) == (5, 7) and frac((2, 8), (12, -2), Fr(3, 5)) == (8, 2)
A, Qp = (-2, 5), (6, -1); B = (A[0] + Fr(3, 2) * (Qp[0] - A[0]), A[1] + Fr(3, 2) * (Qp[1] - A[1])); assert B == (10, -4) and frac(A, B, Fr(2, 3)) == Qp and frac(A, B, Fr(1, 3)) == (2, 2)
TA = [(1, 1), (4, 1), (1, 3)]; assert [(-x, y) for x, y in TA] == [(-1, 1), (-4, 1), (-1, 3)] and [(-x, -y) for x, y in TA] == [(-1, -1), (-4, -1), (-1, -3)] and [(x + 1, y - 5) for x, y in TA] == [(2, -4), (5, -4), (2, -2)]
p = (5, 3); assert (p[1], p[0]) == (3, 5) and (p[1], -p[0]) == (3, -5) and (6 - p[0], p[1]) == (1, 3)
q = (-3 + 5, 4 - 2); assert (q[0], -q[1]) == (2, -2)
T = [(1, 1), (3, 1), (1, 2)]; assert [(x, -y) for x, y in [(-x, y) for x, y in T]] == [(-1, -1), (-3, -1), (-1, -2)]
enl = lambda C, P, k: (C[0] + k * (P[0] - C[0]), C[1] + k * (P[1] - C[1]))
assert [enl((1, 1), v, 2) for v in [(2, 3), (2, 2), (4, 2)]] == [(3, 5), (3, 3), (7, 3)] and enl((1, 3), (4, 5), 2) == (7, 7)
assert 2 * (4 + 2.5) * 3 == 39 and 4 * 2.5 * 9 == 90 and math.isqrt(216 // 24) == 3 and 3**2 * 24 == 216
assert (20 + 36) / 20 == 2.8 and (5 * 2.8)**2 == 196
u13 = {'unit': 'stage19-unit13', 'title': 'Position and Transformation', 'minutes': 55, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Bearings and scale drawings', 'code': '9Gp.01', 'qs': [
        Q(1, 'Write down the three-figure bearing for each of these.', P('a', 'due west', 'Answer:', 1), P('b', 'south-east', 'Answer:', 1),
          P('c', 'The bearing of Q from P is 064°. Find the bearing of P from Q.', 'Answer:', 1, lines=1), P('d', 'The bearing of A from B is 290°. Find the bearing of B from A.', 'Answer:', 1, lines=1)),
        Q(2, 'A map has a scale of 1 : 50 000.', P('a', 'Two villages are 7.2 cm apart on the map. How far apart are they in real life, in km?', 'Answer:', 1, unit='km', lines=1),
          P('b', 'A river is 4.5 km long. How long is it on the map, in cm?', 'Answer:', 1, unit='cm', lines=1)),
        Q(3, 'A classroom is 6 m long and 4.5 m wide. Kiên makes a scale drawing of it with a scale of 1 : 50. Work out the length and the width on his drawing.', P(None, None, ['Length:', 'Width:'], 2, unit='cm', lines=2)),
        Q(4, 'The diagram shows the bearing of C from A. Mai says, “The bearing of C from A is 150°.” Explain Mai’s mistake.', P(None, None, None, 1, lines=2), fig={'kind': 'bearing', 'from': 'A', 'to': 'C', 'bearing': 210, 'angleLabel': '210°'}),
        H(40, 'A map has a scale of 1 : 25 000. On the map, a straight path from a campsite C to a waterfall W is 9.6 cm long. The bearing of W from C is 305°.',
          P('a', 'How long is the real path, in km?', 'Answer:', 1, unit='km', lines=1), P('b', 'Lan walks from W back to C at 4 km/h. How many minutes does she take?', 'Answer:', 1, unit='minutes', lines=2),
          P('c', 'On what bearing does Lan walk?', 'Answer:', 1)),
    ]},
    {'k': 'B', 'title': 'Points on a line segment', 'code': '9Gp.02', 'qs': [
        Q(5, 'Find the midpoint of the line segment from A(−4, 7) to B(6, −1).', P(None, None, '( , )', 1, lines=1)),
        Q(6, 'M is the midpoint of PQ. P is (−4, 6) and M is (1, 2). Find the coordinates of Q.', P(None, None, '( , )', 2, lines=2)),
        Q(7, 'A straight cable is stretched from the top of a pole at P(−3, 1) to a tree at T(9, 10). A lamp hangs on the cable two thirds of the way from P to T. Find the coordinates of the lamp.', P(None, None, '( , )', 2, lines=2)),
        Q(8, 'A is (2, 8) and B is (12, −2). P is on AB and AP : PB = 3 : 2. Find the coordinates of P.', P(None, None, '( , )', 2, lines=2)),
        H(80, 'Points P and Q divide the line segment AB into three equal parts, in the order A, P, Q, B.\nA is (−2, 5) and Q is (6, −1). Find the coordinates of B and of P.', P(None, None, ['B = ( , )', 'P = ( , )'], 3, lines=4)),
    ]},
    {'k': 'C', 'title': 'Transformations', 'code': '9Gp.03', 'qs': [
        Q(9, 'The grid shows triangles A, B, C and D. Describe fully the single transformation that maps', P('a', 'triangle A onto triangle B', None, 1, lines=1), P('b', 'triangle A onto triangle C', None, 2, lines=2), P('c', 'triangle A onto triangle D', None, 2, lines=2),
          fig={'kind': 'coord', 'x': [-5, 6], 'y': [-5, 4], 'polys': [{'pts': [[1, 3], [1, 1], [4, 1]], 'l': 'A'}, {'pts': [[-1, 3], [-1, 1], [-4, 1]], 'l': 'B'}, {'pts': [[-4, -1], [-1, -1], [-1, -3]], 'l': 'C'}, {'pts': [[2, -2], [2, -4], [5, -4]], 'l': 'D'}]}),
        Q(10, 'The point P is (5, 3). Write down the image of P after each transformation.', P('a', 'Reflection in the line y = x', '( , )', 1), P('b', 'Rotation 90° clockwise about (0, 0)', '( , )', 1), P('c', 'Reflection in the line x = 3', '( , )', 1)),
        Q(11, 'The point (−3, 4) is translated 5 units right and 2 units down. The image is then reflected in the x-axis. Find the final image.', P(None, None, '( , )', 2, lines=2)),
        Q(12, 'A shape is translated 3 units right and 1 unit down. The image is then translated 5 units left and 4 units up. Describe fully the single transformation that has the same effect.', P(None, None, None, 2, lines=2)),
        H(120, 'Triangle T has corners (1, 1), (3, 1) and (1, 2). T is reflected in the y-axis to give triangle U. U is reflected in the x-axis to give triangle V.',
          P('a', 'Write down the coordinates of the corners of V.', 'Answer:', 1, lines=1), P('b', 'Describe fully the single transformation that maps T onto V.', None, 2, lines=2)),
    ]},
    {'k': 'D', 'title': 'Enlarging shapes', 'code': '9Gp.04', 'qs': [
        Q(13, 'Triangle B is an enlargement of triangle A.', P('a', 'Write down the scale factor.', 'Answer:', 1), P('b', 'Find the coordinates of the centre of enlargement.', '( , )', 2, lines=1),
          fig={'kind': 'coord', 'x': [0, 8], 'y': [0, 6], 'polys': [{'pts': [[2, 3], [2, 2], [4, 2]], 'l': 'A'}, {'pts': [[3, 5], [3, 3], [7, 3]], 'l': 'B'}]}),
        Q(14, 'The point P(4, 5) is enlarged by scale factor 2 with centre (1, 3). Find the image of P.', P(None, None, '( , )', 1, lines=1)),
        Q(15, 'A rectangular card is 4 cm long and 2.5 cm wide. It is enlarged by scale factor 3.', P('a', 'Find the perimeter of the enlarged card.', 'Answer:', 1, unit='cm', lines=1), P('b', 'Find the area of the enlarged card.', 'Answer:', 1, unit='cm²', lines=1)),
        Q(16, 'A photo has an area of 24 cm². An enlargement of the photo has an area of 216 cm². Find the scale factor of the enlargement.', P(None, None, 'Answer:', 2, lines=2)),
        H(160, 'A square has sides of 5 cm. It is enlarged. The perimeter of the enlarged square is 36 cm more than the perimeter of the original square.\nFind the area of the enlarged square.', P(None, None, 'Answer:', 3, unit='cm²', lines=4)),
    ]},
]}
k13 = {'1': {'a': {'a': '270°'}, 'b': {'a': '135°'}, 'c': {'a': '244°'}, 'd': {'a': '110°'}},
       '2': {'a': {'a': '3.6 km'}, 'b': {'a': '9 cm'}},
       '3': {'': {'a': 'Length 12 cm, width 9 cm', 'note': '1 mark each'}},
       '4': {'': {'a': 'She measured anticlockwise from north (360° − 210°). Bearings are measured clockwise, so the bearing is 210°.'}},
       '40': {'a': {'a': '2.4 km', 'note': '240 000 cm'}, 'b': {'a': '36 minutes', 'note': '2.4 ÷ 4 = 0.6 hours'}, 'c': {'a': '125°', 'note': '305° − 180°'}},
       '5': {'': {'a': '(1, 3)'}},
       '6': {'': {'a': '(6, −2)', 'note': 'M1 for a step of (5, −4) from P to M'}},
       '7': {'': {'a': '(5, 7)', 'note': '(−3, 1) + 2/3 of (12, 9). M1 for (8, 6)'}},
       '8': {'': {'a': '(8, 2)', 'note': '3/5 of the way: (2, 8) + 3/5 of (10, −10). M1 for 3/5 or (6, −6)'}},
       '80': {'': {'a': 'B = (10, −4), P = (2, 2)', 'note': 'one third of AB = half of AQ = (4, −3) (M1); B = Q + (4, −3) (A1); P = A + (4, −3) (A1)'}},
       '9': {'a': {'a': 'Reflection in the y-axis (x = 0)'}, 'b': {'a': 'Rotation 180° about (0, 0)', 'note': 'B1 rotation 180°, B1 centre (0, 0)'}, 'c': {'a': 'Translation 1 right and 5 down, vector (1 over −5)', 'note': 'B1 translation, B1 vector'}},
       '10': {'a': {'a': '(3, 5)'}, 'b': {'a': '(3, −5)'}, 'c': {'a': '(1, 3)'}},
       '11': {'': {'a': '(2, −2)', 'note': 'M1 for (2, 2) after the translation'}},
       '12': {'': {'a': 'Translation 2 units left and 3 units up, vector (−2 over 3)', 'note': 'B1 translation, B1 vector'}},
       '120': {'a': {'a': '(−1, −1), (−3, −1), (−1, −2)'}, 'b': {'a': 'Rotation 180° about (0, 0)', 'note': 'B1 rotation 180°, B1 centre (0, 0)'}},
       '13': {'a': {'a': '2'}, 'b': {'a': '(1, 1)', 'note': 'lines through matching corners meet at the centre. 1 mark for one correct coordinate'}},
       '14': {'': {'a': '(7, 7)', 'note': '(1, 3) + 2 × (3, 2)'}},
       '15': {'a': {'a': '39 cm', 'note': '3 × 13'}, 'b': {'a': '90 cm²', 'note': '12 × 7.5 or 9 × 10'}},
       '16': {'': {'a': '3', 'note': 'area scale factor 216 ÷ 24 = 9 = 3². M1 for 9'}},
       '160': {'': {'a': '196 cm²', 'note': 'perimeters 20 cm and 56 cm, scale factor 2.8 (M1); side 14 cm (M1); 14² = 196 (A1)'}}}

# ---------------- Unit 14 Volume, surface area and symmetry ----------------
assert Fr(1, 2) * 6 * 5 * 12 == 180 and 4**2 * 10 == 160 and Fr(5 + 9, 2) * 4 * 15 == 420 and 540 / 36 == 15 and 50 * 40 * 30 == 60000
assert 8 * 3 + 3 * 4 == 36 and 36 * 10 == 360
assert 6**2 * 5 == 180 and 180 / 3**2 == 20
assert 2 * 3 * 8 == 48 and 48 + 2 * 3**2 == 66 and 6**2 + 8**2 == 10**2 and 2 * (8 * 6 // 2) + (8 + 6 + 10) * 15 == 408 and 6 * 6 + 4 * (6 * 4 // 2) == 84 > 4 * 4 + 4 * (4 * 7 // 2) == 72
assert 2 * 2 * 9 == 2 * 3 * 6 == 36 and 36 + 2 * 2**2 == 44 and 36 + 2 * 3**2 == 54
assert (96 - 4**2) / (2 * 4) == 10 and 4**2 * 10 == 160
planes_prism = lambda n: n + 1   # right prism on a regular n-gon that is not a cube
assert planes_prism(6) == 7 and planes_prism(5) == 6 and planes_prism(3) == 4 and [n for n in range(3, 20) if planes_prism(n) == 9] == [8]
u14 = {'unit': 'stage19-unit14', 'title': 'Volume, Surface Area and Symmetry', 'minutes': 50, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Volume of prisms', 'code': '9Gg.04', 'qs': [
        Q(1, 'The diagram shows a triangular prism. Its cross-section is a right-angled triangle. Work out the volume of the prism.', P(None, None, 'Answer:', 2, unit='cm³', lines=2), fig={'kind': 'solid', 'solid': 'triprism', 'labels': {'a': '6 cm', 'h': '5 cm', 'l': '12 cm'}, 'right': True}),
        Q(2, 'A cylinder has radius 4 cm and height 10 cm. Work out its volume. Give your answer in terms of π.', P(None, None, 'Answer:', 2, unit='cm³', lines=2), fig={'kind': 'solid', 'solid': 'cylinder', 'labels': {'r': '4 cm', 'h': '10 cm'}}),
        Q(3, 'A bar of chocolate is a prism 15 cm long. Its end is a trapezium: the parallel sides are 5 cm and 9 cm long, and the distance between them is 4 cm. Work out the volume of the bar.', P(None, None, 'Answer:', 2, unit='cm³', lines=2)),
        Q(4, 'A wooden beam is a prism. Its volume is 540 cm³ and the area of its end is 36 cm². How long is the beam?', P(None, None, 'Answer:', 1, unit='cm', lines=1)),
        Q(5, 'Use 1 litre = 1000 cm³.', P('a', 'Change 3.5 litres into cm³.', 'Answer:', 1, unit='cm³'), P('b', 'A fish tank is a cuboid 50 cm long, 40 cm wide and 30 cm high. How many litres does it hold when full?', 'Answer:', 1, unit='litres', lines=1)),
        Q(6, 'The diagram shows the cross-section of a prism. All the corners are right angles. The prism is 10 cm long. Work out its volume.', P(None, None, 'Answer:', 2, unit='cm³', lines=3),
          fig={'kind': 'shape', 'pts': [[0, 0], [8, 0], [8, 3], [3, 3], [3, 7], [0, 7]], 's': ['8 cm', '3 cm', '5 cm', '4 cm', '3 cm', '7 cm'], 'note': 'cross-section; the prism is 10 cm long'}),
        H(60, 'Tin A is a cylinder with radius 6 cm and height 5 cm. Tin B is a cylinder with radius 3 cm. Both tins hold the same volume.', P('a', 'Find the height of tin B.', 'Answer:', 2, unit='cm', lines=3),
          P('b', 'Hùng says, “If you halve the radius, you must double the height to keep the same volume.” Explain why Hùng is wrong.', None, 1, lines=2)),
    ]},
    {'k': 'B', 'title': 'Surface area', 'code': '9Gg.05', 'qs': [
        Q(7, 'A cylinder has radius 3 cm and height 8 cm. Give your answers in terms of π.', P('a', 'Find its curved surface area.', 'Answer:', 1, unit='cm²', lines=1), P('b', 'Find its total surface area.', 'Answer:', 2, unit='cm²', lines=2)),
        Q(8, 'The diagram shows a triangular prism. Its cross-section is a right-angled triangle with sides 6 cm, 8 cm and 10 cm. The prism is 15 cm long.\nWork out the total surface area of the prism.', P(None, None, 'Answer:', 3, unit='cm²', lines=4),
          fig={'kind': 'solid', 'solid': 'triprism', 'labels': {'a': '8 cm', 'h': '6 cm', 'l': '15 cm'}, 'right': True}),
        Q(9, 'Two square-based pyramids are made from card.\nPyramid A: base side 6 cm, and each triangular face has a height of 4 cm.\nPyramid B: base side 4 cm, and each triangular face has a height of 7 cm.\nWhich pyramid needs more card (has the larger total surface area)? Show your working.', P(None, None, 'Answer:', 2, lines=3)),
        Q(10, 'Put a tick in the correct box for each statement.', P(tf=['A triangular prism has 5 faces.', 'The net of a cylinder is made of two circles and a rectangle.', 'A square-based pyramid has 4 faces.', 'The curved surface of a cylinder opens out into a rectangle whose length is the circumference of the end.'], m=2)),
        Q(11, 'Cylinder P has radius 2 cm and height 9 cm. Cylinder Q has radius 3 cm and height 6 cm.\nShow that P and Q have the same curved surface area, but different total surface areas.', P(None, None, None, 2, lines=3)),
        H(110, 'An open tin (with a base but no lid) has radius 4 cm. The area of its outside surface (base and curved side) is 96π cm².', P('a', 'Find the height of the tin.', 'Answer:', 2, unit='cm', lines=3),
          P('b', 'Find the volume of the tin. Give your answer in terms of π.', 'Answer:', 1, unit='cm³', lines=1)),
    ]},
    {'k': 'C', 'title': 'Symmetry in 3D shapes', 'code': '9Gg.06', 'qs': [
        Q(12, 'Write down the number of planes of symmetry of each solid.', P('a', 'a cuboid 2 cm × 4 cm × 6 cm', 'Answer:', 1), P('b', 'a cube', 'Answer:', 1), P('c', 'a square-based pyramid with its top directly above the centre of the base', 'Answer:', 1),
          P('d', 'a prism with regular hexagon ends', 'Answer:', 1)),
        Q(13, 'A cuboid measures 6 cm × 6 cm × 9 cm.', P('a', 'How many planes of symmetry does it have?', 'Answer:', 1), P('b', 'Explain why it has more planes of symmetry than a cuboid 6 cm × 7 cm × 9 cm.', None, 1, lines=2)),
        Q(14, 'Draw a ring around the solid with the most planes of symmetry.', P(ring=['cuboid 3 cm × 4 cm × 5 cm', 'prism with equilateral triangle ends', 'square-based pyramid', 'prism with regular pentagon ends'], m=1)),
        Q(15, 'Put a tick in the correct box for each statement.', P(tf=['A cylinder has an infinite number of planes of symmetry.', 'A square-based pyramid has a plane of symmetry parallel to its base.', 'A plane of symmetry cuts a solid into two parts that are mirror images of each other.', 'A cuboid 3 cm × 4 cm × 5 cm has 6 planes of symmetry.'], m=2)),
        H(150, 'A prism has ends that are regular polygons with n sides. The prism is not a cube. It has 9 planes of symmetry.', P('a', 'Find n. Explain your answer.', 'n =', 2, lines=3),
          P('b', 'A pyramid has the same regular polygon as its base, with its top directly above the centre of the base. How many planes of symmetry does the pyramid have?', 'Answer:', 1)),
    ]},
]}
k14 = {'1': {'': {'a': '180 cm³', 'note': 'cross-section ½ × 6 × 5 = 15 cm² (M1); × 12'}},
       '2': {'': {'a': '160π cm³', 'note': 'π × 4² × 10. M1'}},
       '3': {'': {'a': '420 cm³', 'note': 'trapezium ½ × (5 + 9) × 4 = 28 cm² (M1); × 15'}},
       '4': {'': {'a': '15 cm'}},
       '5': {'a': {'a': '3500 cm³'}, 'b': {'a': '60 litres', 'note': '60 000 cm³'}},
       '6': {'': {'a': '360 cm³', 'note': 'area 8 × 3 + 3 × 4 = 36 cm² (M1); × 10'}},
       '60': {'a': {'a': '20 cm', 'note': 'V = π × 36 × 5 = 180π (M1); 180π ÷ 9π = 20 (A1)'}, 'b': {'a': 'The area of the end is π × r², so halving r makes the end 4 times smaller; the height must be 4 times as big, not twice'}},
       '7': {'a': {'a': '48π cm²'}, 'b': {'a': '66π cm²', 'note': '48π + 2 × 9π. M1 for 18π'}},
       '8': {'': {'a': '408 cm²', 'note': 'two triangles 2 × 24 = 48 (M1); rectangles (8 + 6 + 10) × 15 = 360 (M1); total (A1)'}},
       '9': {'': {'a': 'Pyramid A (84 cm² compared with 72 cm²)', 'note': 'A: 36 + 4 × ½ × 6 × 4 = 84; B: 16 + 4 × ½ × 4 × 7 = 72. M1 for one correct total, A1 both and A chosen'}},
       '10': {'': {'a': 'True, True, False, True', 'note': 'a square-based pyramid has 5 faces. ' + TF2}},
       '11': {'': {'a': 'Curved: 2π × 2 × 9 = 36π and 2π × 3 × 6 = 36π (same). Total: P = 36π + 8π = 44π, Q = 36π + 18π = 54π (different).', 'note': 'B1 both curved areas, B1 both totals'}},
       '110': {'a': {'a': '10 cm', 'note': '16π + 8πh = 96π (M1); 8πh = 80π (A1)'}, 'b': {'a': '160π cm³'}},
       '12': {'a': {'a': '3'}, 'b': {'a': '9'}, 'c': {'a': '4'}, 'd': {'a': '7'}},
       '13': {'a': {'a': '5'}, 'b': {'a': 'Its 6 cm × 6 cm ends are squares, so it also has 2 diagonal planes of symmetry (5 planes, not 3)'}},
       '14': {'': {'a': 'prism with regular pentagon ends (6 planes)', 'note': 'others: 3, 4, 4'}},
       '15': {'': {'a': 'True, False, True, False', 'note': TF2}},
       '150': {'a': {'a': 'n = 8', 'note': 'a regular n-sided prism has n planes through its length and 1 across the middle: n + 1 = 9. B1 reason, B1 n = 8'}, 'b': {'a': '8'}}}

# ---------------- Unit 15 Interpreting and discussing results ----------------
assert 4 + 9 + 11 + 6 == 30 and 11 + 6 == 17
pa, pb_ = [2, 7, 10, 5, 1], [1, 3, 6, 10, 5]; assert sum(pa) == sum(pb_) == 25 and pb_[3] + pb_[4] == 15 and max(range(5), key=lambda i: pb_[i]) > max(range(5), key=lambda i: pa[i])
xa = (50 - 10) / 5; assert xa == 8 and (xa + 4 + 6) / 50 == 0.36
pts = [(1, 30), (2, 38), (3, 41), (4, 50), (5, 52), (6, 61), (7, 64), (8, 72), (9, 78), (3, 85)]
lbf = lambda h: 6 * h + 24; assert lbf(0) == 24 and lbf(10) == 84 and lbf(6.5) == 63 and lbf(20) > 100 and max(abs(y - lbf(x)) for x, y in pts if (x, y) != (3, 85)) <= 2
assert 120 - 4 * 15 == 60 and 420 - 35 * 6 == 210 and 420 / 35 == 12
GP = [25, 28, 31, 34, 34, 39, 40, 42, 46, 53, 61]; GQ = [36, 38, 41, 43, 45, 47, 49, 50, 54, 58, 62]
assert len(GP) == len(GQ) == 11 and GP[5] == 39 and GQ[5] == 47 and max(GP) - min(GP) == 36 and max(GQ) - min(GQ) == 26 and sum(v < 40 for v in GP + GQ) == 8 and 34 in GP and 36 in GQ
stem = lambda D: [[v % 10 for v in D if v // 10 == s] for s in range(2, 7)]
fr = [13, 5, 12, 10]; cum = list(itertools.accumulate(fr)); assert sum(fr) == 40 and cum == [13, 18, 30, 40] and 18 < 20 and 21 <= 30 and Fr(sum(f * m for f, m in zip(fr, (1, 3, 5, 7))), 40) == Fr('3.95')
assert not [(p_, 36 - p_) for p_ in range(0, 37) if 8 + p_ >= 26 and 36 - p_ > p_ and 36 - p_ > 8]   # median class 20-40 and modal class 40-60 cannot both hold
assert 126 / 360 * 60 == 21 and Fr(21, 60) == Fr('0.35') > Fr(30, 90)
assert 0.25 * 200 == 50 and 0.25 * 800 == 200
u15 = {'unit': 'stage19-unit15', 'title': 'Interpreting and Discussing Results', 'minutes': 60, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Frequency polygons', 'code': '9Ss.03', 'qs': [
        Q(1, 'The table shows the times 30 pupils take to walk home from school.', P('a', 'Write down the midpoint of each class.', 'Answer:', 1),
          P('b', 'Draw a frequency polygon for the data on the grid.', None, 2, fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 40, 'step': 5, 'label': 'Time t (minutes)'}, 'y': {'min': 0, 'max': 12, 'step': 1, 'label': 'Frequency'}, 'series': []}),
          P('c', 'How many pupils took 20 minutes or more?', 'Answer:', 1),
          table={'head': ['Time t (minutes)', 'Frequency'], 'rows': [['0 ≤ t < 10', '4'], ['10 ≤ t < 20', '9'], ['20 ≤ t < 30', '11'], ['30 ≤ t < 40', '6']]}),
        Q(2, 'The frequency polygons show the reaction times of the pupils in classes 9A and 9B. The classes are 10 ≤ t < 20, 20 ≤ t < 30, and so on.', P('a', 'How many pupils are in class 9A?', 'Answer:', 1),
          P('b', 'Which class generally had slower reaction times? Give a reason.', None, 1, lines=2), P('c', 'How many pupils in 9B had a reaction time of 40 or more?', 'Answer:', 1),
          fig={'kind': 'linegraph', 'x': {'min': 10, 'max': 60, 'step': 5, 'label': 'Reaction time t (hundredths of a second)'}, 'y': {'min': 0, 'max': 12, 'step': 1, 'label': 'Frequency'},
               'series': [{'pts': [[15, 2], [25, 7], [35, 10], [45, 5], [55, 1]], 'label': '9A'}, {'pts': [[15, 1], [25, 3], [35, 6], [45, 10], [55, 5]], 'label': '9B'}]}),
        H(20, 'A frequency polygon shows 50 values in the classes 0 ≤ x < 10, 10 ≤ x < 20, 20 ≤ x < 30 and 30 ≤ x < 40.\nIts points are (5, k), (15, 3k), (25, k + 4) and (35, 6).', P('a', 'Find the value of k.', 'k =', 2, lines=2),
          P('b', 'What percentage of the values are 20 or more?', 'Answer:', 1, unit='%', lines=1)),
    ]},
    {'k': 'B', 'title': 'Scatter graphs', 'code': '9Ss.04', 'qs': [
        Q(3, 'The scatter graph shows the hours of revision and the test marks of 10 students. A line of best fit has been drawn.', P('a', 'Describe the correlation.', 'Answer:', 1),
          P('b', 'One point is an outlier. Write down its coordinates.', '( , )', 1), P('c', 'Use the line of best fit to estimate the mark of a student who revised for 6.5 hours.', 'Answer:', 1),
          P('d', 'Explain why the line should not be used to estimate the mark of a student who revised for 20 hours.', None, 1, lines=2),
          fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 10, 'step': 1, 'label': 'Hours of revision'}, 'y': {'min': 0, 'max': 100, 'step': 10, 'label': 'Test mark'},
               'series': [{'pts': [list(p) for p in pts], 'line': False}, {'pts': [[0, 24], [10, 84]], 'dots': False, 'dash': True}]}),
        Q(4, 'Draw a ring around the type of correlation you would expect between', P('a', 'the age of a motorbike and its value', None, 1, ring=['positive correlation', 'negative correlation', 'no correlation']),
          P('b', 'the temperature and the number of cold drinks a café sells', None, 1, ring=['positive correlation', 'negative correlation', 'no correlation']),
          P('c', 'a pupil’s height and the number of their house', None, 1, ring=['positive correlation', 'negative correlation', 'no correlation'])),
        Q(5, 'A café finds that the line of best fit for its data is y = 120 − 4x, where x is the temperature in °C and y is the number of hot drinks sold in a day.', P('a', 'Estimate the number of hot drinks sold on a day when the temperature is 15 °C.', 'Answer:', 1),
          P('b', 'What does the −4 in the equation tell you?', None, 1, lines=2)),
        H(50, 'A garage collects data about the age a (years) and the value v (million VND) of used cars. The line of best fit is v = 420 − 35a.', P('a', 'Estimate the value of a car that is 6 years old.', 'Answer:', 1, unit='million VND'),
          P('b', 'Find the age at which the line gives a value of 0. Explain why this estimate may not be reliable.', 'Age:', 2, unit='years', lines=3)),
    ]},
    {'k': 'C', 'title': 'Back-to-back stem-and-leaf diagrams', 'code': '9Ss.05', 'qs': [
        Q(6, 'The diagram shows the times, in seconds, that pupils in Group P and Group Q took to solve a puzzle.', P('a', 'Write down the fastest time in Group Q.', 'Answer:', 1, unit='s'),
          P('b', 'Find the median time for each group.', ['Group P:', 'Group Q:'], 2, unit='s', lines=1), P('c', 'Find the range of the times for each group.', ['Group P:', 'Group Q:'], 2, unit='s', lines=1),
          P('d', 'How many of the 22 pupils took less than 40 seconds?', 'Answer:', 1), P('e', 'Make two comparisons between the times of the two groups.', None, 2, lines=3),
          fig={'kind': 'stemleaf', 'stems': [2, 3, 4, 5, 6], 'left': stem(GP), 'right': stem(GQ), 'titles': ['Group P', 'Group Q'], 'key': 'Key: 4 | 3 | 6 means 34 s for Group P and 36 s for Group Q'}),
        H(60, 'Group R has 9 pupils. Their times have the same median as Group Q and a range of exactly 10 seconds.\nWrite down 9 possible times for Group R.', P(None, None, 'Answer:', 3, lines=3)),
    ]},
    {'k': 'D', 'title': 'Statistics for grouped data', 'code': '9Ss.06', 'qs': [
        Q(7, 'The table shows the masses of 40 parcels.', P('a', 'Write down the modal class.', 'Answer:', 1), P('b', 'Which class contains the median mass?', 'Answer:', 1, lines=1),
          P('c', 'Estimate the mean mass of the parcels.', 'Answer:', 3, unit='kg', lines=4), P('d', 'Explain why your answer to part (c) is only an estimate.', None, 1, lines=2),
          table={'head': ['Mass m (kg)', 'Frequency'], 'rows': [['0 ≤ m < 2', '13'], ['2 ≤ m < 4', '5'], ['4 ≤ m < 6', '12'], ['6 ≤ m < 8', '10']]}),
        Q(8, 'Put a tick in the correct box for each statement about a grouped frequency table.', P(tf=['You can find the exact mean from the table.', 'The modal class is the class with the highest frequency.', 'The estimated mean uses the midpoint of each class.', 'The class that contains the median always has the highest frequency.'], m=2)),
        H(80, 'The table shows the ages of 50 people at a party, but two frequencies are missing.\nMai says, “The 25th and 26th ages are both in the class 20 ≤ a < 40, and the modal class is 40 ≤ a < 60.”\nShow that Mai cannot be right.', P(None, None, None, 3, lines=4),
          table={'head': ['Age a (years)', '0 ≤ a < 20', '20 ≤ a < 40', '40 ≤ a < 60', '60 ≤ a < 80'], 'rows': [['Frequency', '8', 'p', 'q', '6']]}),
    ]},
    {'k': 'E', 'title': 'Representing data', 'code': '9Ss.07', 'qs': [
        Q(9, 'Draw a ring around the best diagram to show', P('a', 'how a school spends its budget, as shares of the whole', None, 1, ring=['pie chart', 'scatter graph', 'back-to-back stem-and-leaf diagram', 'frequency polygon']),
          P('b', 'the exact heights of 25 boys and 25 girls, to compare them', None, 1, ring=['pie chart', 'scatter graph', 'back-to-back stem-and-leaf diagram', 'frequency polygon']),
          P('c', 'whether taller pupils have longer arm spans', None, 1, ring=['pie chart', 'scatter graph', 'back-to-back stem-and-leaf diagram', 'frequency polygon'])),
        Q(10, 'Shop A sold 62 bikes and Shop B sold 68 bikes. Explain why this bar chart is misleading.', P(None, None, None, 2, lines=3),
          fig={'kind': 'barchart', 'labels': ['Shop A', 'Shop B'], 'values': [62, 68], 'ymin': 60, 'ymax': 70, 'step': 2, 'ylabel': 'Bikes sold', 'xlabel': ''}),
        Q(11, 'Two pie charts show how pupils travel to school. School X has 200 pupils and School Y has 800 pupils. In both pie charts the ‘walk’ sector is 25%.\nLan says, “The same number of pupils walk to each school.” Explain why Lan is wrong.', P(None, None, None, 2, lines=2)),
        H(110, 'A pie chart shows the favourite fruits of 60 pupils. The sector for mango has an angle of 126°.', P('a', 'How many pupils chose mango?', 'Answer:', 1, lines=1),
          P('b', 'In a second survey of 90 pupils, 30 chose mango. Hoa says, “Mango is more popular in the second survey, because more pupils chose it.” Is Hoa right? Explain.', None, 2, lines=3)),
    ]},
]}
k15 = {'1': {'a': {'a': '5, 15, 25, 35'}, 'b': {'a': 'Points (5, 4), (15, 9), (25, 11), (35, 6) joined with straight lines', 'note': 'B1 points at the midpoints, B1 joined with straight lines'}, 'c': {'a': '17'}},
       '2': {'a': {'a': '25'}, 'b': {'a': '9B: its polygon is further to the right (peak at 45, not 35)'}, 'c': {'a': '15', 'note': '10 + 5'}},
       '20': {'a': {'a': 'k = 8', 'note': 'k + 3k + k + 4 + 6 = 50, 5k = 40. M1 for the equation'}, 'b': {'a': '36%', 'note': '(12 + 6) ÷ 50'}},
       '3': {'a': {'a': 'Positive correlation'}, 'b': {'a': '(3, 85)'}, 'c': {'a': '63', 'note': 'accept 61 to 65'}, 'd': {'a': '20 hours is far outside the data (0 to 9 hours); the line would give a mark over 100'}},
       '4': {'a': {'a': 'Ring: negative'}, 'b': {'a': 'Ring: positive'}, 'c': {'a': 'Ring: no correlation'}},
       '5': {'a': {'a': '60'}, 'b': {'a': 'For each 1 °C rise in temperature, about 4 fewer hot drinks are sold'}},
       '50': {'a': {'a': '210 million VND'}, 'b': {'a': '12 years', 'note': 'B1 12 years; B1 e.g. it is outside the data, or a car never has a value of 0 / the trend may not continue'}},
       '6': {'a': {'a': '36 s'}, 'b': {'a': 'P 39 s, Q 47 s', 'note': '6th of 11 values; 1 mark each'}, 'c': {'a': 'P 36 s, Q 26 s', 'note': 'P 61 − 25, Q 62 − 36; 1 mark each'}, 'd': {'a': '8', 'note': '6 in P and 2 in Q'},
             'e': {'a': 'Group P were faster on average (median 39 s < 47 s); Group Q’s times were more consistent (range 26 s < 36 s)', 'note': 'B1 each comparison using a median and a range'}},
       '60': {'': {'a': 'Any 9 times with 5th (middle) value 47 and highest − lowest = 10, e.g. 42, 43, 44, 46, 47, 48, 49, 50, 52', 'note': 'B1 nine values in order, B1 median 47, B1 range 10'}},
       '7': {'a': {'a': '0 ≤ m < 2'}, 'b': {'a': '4 ≤ m < 6', 'note': 'running totals 13, 18, 30: the 20th and 21st are in this class'}, 'c': {'a': '3.95 kg', 'note': 'midpoints 1, 3, 5, 7 (M1); Σfx = 13 + 15 + 60 + 70 = 158 (M1); 158 ÷ 40 (A1)'},
             'd': {'a': 'The exact masses are not known; the midpoints are used instead'}},
       '8': {'': {'a': 'False, True, True, False', 'note': TF2}},
       '80': {'': {'a': 'p + q = 36. For the 25th and 26th to be in 20 ≤ a < 40, 8 + p ≥ 26, so p ≥ 18. Then q = 36 − p ≤ 18 ≤ p, so 40 ≤ a < 60 cannot have the highest frequency.', 'note': 'B1 p + q = 36, B1 p ≥ 18, B1 conclusion q ≤ p'}},
       '9': {'a': {'a': 'Ring: pie chart'}, 'b': {'a': 'Ring: back-to-back stem-and-leaf'}, 'c': {'a': 'Ring: scatter graph'}},
       '10': {'': {'a': 'The vertical axis starts at 60, not 0, so Shop B’s bar looks 4 times as tall as Shop A’s, but 68 is only about 10% more than 62', 'note': 'B1 axis does not start at 0, B1 comparison of the bars with the real values'}},
       '11': {'': {'a': '25% of 200 = 50 pupils, but 25% of 800 = 200 pupils. The same percentage of different totals is a different number.', 'note': 'B1 each number, or B1 reason only'}},
       '110': {'a': {'a': '21', 'note': '126/360 × 60'}, 'b': {'a': 'No: 21/60 = 35% chose mango in the first survey and 30/90 ≈ 33% in the second, so mango is slightly less popular', 'note': 'B1 both proportions, B1 conclusion'}}}

os.makedirs(OUT, exist_ok=True)
for paper, key in ((u9, k9), (u10, k10), (u11, k11), (u12, k12), (u13, k13), (u14, k14), (u15, k15)):
    i = 0; nk = {}   # number the questions in order; the key follows its question
    for s in paper['sections']:
        assert s['qs'][-1].get('hard') and sum(bool(q.get('hard')) for q in s['qs']) == 1, (paper['unit'], s['k'])   # one ★ per section, at the end
        for q in s['qs']: i += 1; nk[str(i)] = key[str(q['n'])]; q['n'] = i
    assert len(nk) == len(key), (paper['unit'], 'unused key entries')
    key = nk
    parts = {(str(q['n']), p.get('l', '')): p['m'] for s in paper['sections'] for q in s['qs'] for p in q['parts']}
    keyparts = {(n, l) for n, d in key.items() for l in d}
    assert set(parts) == keyparts, (paper['unit'], set(parts) ^ keyparts)
    ns = [q['n'] for s in paper['sections'] for q in s['qs']]; assert ns == list(range(1, len(ns) + 1)), ns
    total = sum(parts.values()); assert 38 <= total <= 56 and 16 <= len(ns) <= 24, (paper['unit'], total, len(ns))
    blob = json.dumps(paper, ensure_ascii=False) + json.dumps(key, ensure_ascii=False); assert '✓' not in blob and '**' not in blob
    json.dump(paper, open(f"{OUT}/{paper['unit']}.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'unit': paper['unit'], 'answers': key}, open(f"{OUT}/{paper['unit']}.key.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    print(paper['unit'], len(ns), 'questions', total, 'marks')
