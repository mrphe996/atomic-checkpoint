#!/usr/bin/env python3
"""End of Unit Test papers: Cambridge Primary Maths Stage 5, Units 1-9 (Camday originals, see BRIEF.md + BRIEF-primary.md).
Writes web/content/eou/stage15-unit0N.json and .key.json. Every computable answer in the keys is asserted or computed below."""
import itertools, json
from fractions import Fraction as Fr
from eoulib import P, Q, H, write

D = Fr          # D('4.7') is an exact decimal
TF = 'Put a tick in the correct box for each statement.'


def median(v):
    s = sorted(v); n = len(s)
    return s[n // 2] if n % 2 else Fr(s[n // 2 - 1] + s[n // 2], 2)


def modes(v):
    top = max(v.count(x) for x in v)
    return sorted({x for x in v if v.count(x) == top}) if top > 1 else []


def net(cells):
    """Roll a cube over the squares: {square: face that lands on it} if the six squares fold into a cube, else None. Opposite faces differ by 1 (0/1, 2/3, 4/5)."""
    cells = [tuple(c[:2]) for c in cells]; seen = {cells[0]: (0, 1, 2, 3, 4, 5)}; todo = [cells[0]]   # (up, down, north, south, east, west)
    while todo:
        c = todo.pop(); U, Dn, N, S, E, W = seen[c]
        for d, st in (((1, 0), (W, E, N, S, U, Dn)), ((-1, 0), (E, W, N, S, Dn, U)), ((0, 1), (N, S, Dn, U, E, W)), ((0, -1), (S, N, U, Dn, E, W))):
            n = (c[0] + d[0], c[1] + d[1])
            if n in cells and n not in seen: seen[n] = st; todo.append(n)
    face = {c: s[1] for c, s in seen.items()}
    return face if len(cells) == 6 and len(set(face.values())) == 6 else None


def opposite(cells, c):
    f = net(cells); return next(k for k, v in f.items() if v == f[tuple(c)] ^ 1)


def sym_lines(cells, C, R):
    s = {tuple(c) for c in cells}
    n = (s == {(C - 1 - c, r) for c, r in s}) + (s == {(c, R - 1 - r) for c, r in s})
    return n + ((s == {(r, c) for c, r in s}) + (s == {(C - 1 - r, C - 1 - c) for c, r in s}) if C == R else 0)


CROSS = [[1, 0], [0, 1], [1, 1], [2, 1], [1, 2], [1, 3]]
assert net(CROSS) and not net([[0, 0], [1, 0], [0, 1], [1, 1], [0, 2], [1, 2]]) and not net([[c, 0] for c in range(6)])   # self-check of net()

# ================= Unit 1 The Number System =================
assert D('4.7') * 10 == 47 and D('0.62') * 100 == 62 and Fr(85, 10) == D('8.5') and Fr(309, 100) == D('3.09')
assert D('7.3') * 100 == 730 and D('51.6') / 10 == D('5.16') and 60 + 2 + D('0.05') == D('62.05') and 40 + 7 + D('0.3') + D('0.08') == D('47.38')
assert sorted(map(D, ['3.5', '3.05', '3.45', '3.4'])) == list(map(D, ['3.05', '3.4', '3.45', '3.5']))
assert Fr(45, 100) == D('0.45') and 10 * D('1.25') == D('12.5')
cards = [D(f'{a}{b}.{c}{d}') for a, b, c, d in itertools.permutations('2479')]
assert min(cards, key=lambda x: abs(x - 50)) == D('49.72') and sorted(abs(x - 50) for x in cards)[1] > D('0.28')
rnd = lambda x: int(D(x) + Fr(1, 2))      # nearest whole number, halves up (positive numbers)
assert [rnd(x) for x in ('6.8', '23.4', '49.5', '0.7')] == [7, 23, 50, 1]
assert [x for x in ('19.4', '19.5', '20.4', '20.5', '21.0') if rnd(x) == 20] == ['19.5', '20.4']
assert rnd('13.6') == 14 and rnd('7.6') + rnd('12.3') == 20 and rnd('15.2') - rnd('8.7') == 6 and rnd('37.5') == 38
r26 = [Fr(n, 10) for n in range(200, 300) if rnd(Fr(n, 10)) == 26]; assert (min(r26), max(r26)) == (D('25.5'), D('26.4'))
assert rnd('6.2') == 6 < D('6.2')
u1 = {'unit': 'stage15-unit01', 'title': 'The Number System', 'minutes': 40, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Understanding place value', 'code': '5Np.01', 'qs': [
        Q(1, 'Here is a number.\n2706.39', P('a', 'Write the value of the digit 7.', 'Answer:', 1), P('b', 'Write the value of the digit 3.', 'Answer:', 1), P('c', 'Write the value of the digit 9.', 'Answer:', 1)),
        Q(2, 'Write each number as a decimal.', P('a', '6 tens, 2 ones and 5 hundredths', 'Answer:', 1), P('b', '40 + 7 + 0.3 + 0.08', 'Answer:', 1)),
        Q(3, 'Work out.', P('a', '4.7 × 10', '=', 1), P('b', '0.62 × 100', '=', 1), P('c', '85 ÷ 10', '=', 1), P('d', '309 ÷ 100', '=', 1)),
        Q(4, 'Write the missing number in each box.', P('a', '☐ × 100 = 730', '☐ =', 1), P('b', '51.6 ÷ ☐ = 5.16', '☐ =', 1)),
        Q(5, 'Write these numbers in order of size, smallest first.\n3.5, 3.05, 3.45, 3.4', P(None, None, 'Answer:', 1)),
        Q(6, 'Use place value to answer each part.', P('a', 'A box of 100 paper clips has a mass of 45 g. What is the mass of one paper clip?', 'Answer:', 1, unit='g'),
          P('b', 'One notebook costs $1.25. Lan buys 10 notebooks. How much does Lan pay?', 'Answer: $', 1)),
        H(7, 'Here are four digit cards.\n2      4      7      9\nUse each card once to make a number like this: ☐☐.☐☐\nWrite the number that is closest to 50. Show how you decided.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Rounding decimal numbers', 'code': '5Np.02', 'qs': [
        Q(8, 'Round each number to the nearest whole number.', P('a', '6.8', 'Answer:', 1), P('b', '23.4', 'Answer:', 1), P('c', '49.5', 'Answer:', 1), P('d', '0.7', 'Answer:', 1)),
        Q(9, 'Which of these numbers round to 20, to the nearest whole number?', P(ring=['19.4', '19.5', '20.4', '20.5', '21.0'], ringAll=True, m=2)),
        Q(10, 'The arrow points to a number on the number line.', P('a', 'Write the number the arrow points to.', 'Answer:', 1), P('b', 'Round this number to the nearest whole number.', 'Answer:', 1),
          fig={'kind': 'numline', 'min': 12, 'max': 14, 'step': 1, 'mark': 13.6}),
        Q(11, 'Estimate each answer. Round each number to the nearest whole number first.', P('a', '7.6 + 12.3', 'Estimate:', 1, lines=1), P('b', '15.2 − 8.7', 'Estimate:', 1, lines=1)),
        Q(12, 'A ribbon is 37.5 cm long. Mai says, "To the nearest centimetre, the ribbon is 37 cm long."\nIs Mai correct? Explain your answer.', P(None, None, None, 1, lines=2)),
        Q(13, 'The mass of a parcel in kilograms has one decimal place. To the nearest kilogram, the mass is 26 kg.', P('a', 'Write the smallest mass the parcel could have.', 'Answer:', 1, unit='kg'), P('b', 'Write the largest mass the parcel could have.', 'Answer:', 1, unit='kg')),
        H(14, 'Hoa says, "When you round a number with one decimal place to the nearest whole number, the answer is always bigger than the number you started with."\nGive an example to show that Hoa is wrong. Explain your example.', P(None, None, None, 2, lines=3)),
    ]},
]}
k1 = {'1': {'a': {'a': '700', 'note': '7 hundreds'}, 'b': {'a': '0.3', 'note': 'Accept 3 tenths or 3/10'}, 'c': {'a': '0.09', 'note': 'Accept 9 hundredths or 9/100'}},
      '2': {'a': {'a': '62.05', 'note': 'The 0 holds the tenths place'}, 'b': {'a': '47.38'}},
      '3': {'a': {'a': '47'}, 'b': {'a': '62'}, 'c': {'a': '8.5'}, 'd': {'a': '3.09'}},
      '4': {'a': {'a': '7.3'}, 'b': {'a': '10'}},
      '5': {'': {'a': '3.05, 3.4, 3.45, 3.5'}},
      '6': {'a': {'a': '0.45 g', 'note': '45 ÷ 100'}, 'b': {'a': '$12.50', 'note': '1.25 × 10. Accept 12.5'}},
      '7': {'': {'a': '49.72', 'note': '1 mark for 49 as the whole-number part or for comparing a number just below 50 with one above (the nearest above is 72.49). 2 marks for 49.72'}},
      '8': {'a': {'a': '7'}, 'b': {'a': '23'}, 'c': {'a': '50'}, 'd': {'a': '1'}},
      '9': {'': {'a': '19.5 and 20.4', 'note': '2 marks for both and no others. 1 mark for one correct and none wrong, or both correct with one wrong'}},
      '10': {'a': {'a': '13.6'}, 'b': {'a': '14', 'note': 'Follow through from part (a)'}},
      '11': {'a': {'a': '20', 'note': '8 + 12'}, 'b': {'a': '6', 'note': '15 − 9'}},
      '12': {'': {'a': 'No. The tenths digit is 5, so 37.5 rounds up to 38 cm.', 'note': 'The reason is needed for the mark'}},
      '13': {'a': {'a': '25.5 kg'}, 'b': {'a': '26.4 kg', 'note': '26.5 rounds up to 27'}},
      '14': {'': {'a': 'Any number with a tenths digit of 1 to 4, for example 6.2 rounds to 6, and 6 is smaller than 6.2.', 'note': '1 mark for a correct example with its rounded value. 1 mark for saying the rounded answer is smaller (it rounds down). Also accept a tenths digit of 0, for example 6.0 rounds to 6: the second mark is then for saying the answer is the same, so it is not bigger'}}}

# ================= Unit 2 2D Shapes =================
assert 7 + 12 > 12 and 6 + 7 > 10 and round((7**2 - 2**2) ** 0.5, 1) == 6.7 and 7 + 7 + 4 == 18     # the triangles exist; the drawing is to scale
assert 42 // 3 == 14 and 42 % 3 == 0 and 30 - 2 * 11 == 8 and 70 + 70 + 40 == 180 == 90 + 25 + 65
assert 36 - 2 * 10 == 16 and 10 + 10 > 16 and (36 - 10) // 2 == 13 and (36 - 10) % 2 == 0
top10 = [[0, 0], [1, 1], [2, 1], [4, 0], [5, 1]]; refl10 = sorted((3 - r, c) for c, r in top10)      # mirror line under row 2 of a 6 × 4 grid
assert refl10 == [(2, 1), (2, 2), (2, 5), (3, 0), (3, 4)] and len(top10) * 2 == 10
pat11 = [[0, 0], [3, 0], [1, 1], [2, 1], [0, 2], [3, 2]]; assert sym_lines(pat11, 4, 3) == 2
para12 = [[0, 0], [5, 0], [7, 3], [2, 3]]; assert 5 * 2 + 0 * 3 != 0 and 5 ** 2 != 2 ** 2 + 3 ** 2      # not a rectangle (no right angle) and not a rhombus (sides differ)
q14 = [[0, 0], [2, 1], [1, 2]]; full14 = {p for c, r in q14 for p in ((c, r), (5 - c, r), (c, 5 - r), (5 - c, 5 - r))}
assert len(full14) == 12 and sym_lines(full14, 6, 6) >= 2
u2 = {'unit': 'stage15-unit02', 'title': '2D Shapes', 'minutes': 40, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Triangles', 'code': '5Gg.01', 'qs': [
        Q(1, 'Here are the side lengths of three triangles. Write the type of each triangle: equilateral, isosceles or scalene.',
          P('a', '9 cm, 9 cm, 9 cm', 'Answer:', 1), P('b', '7 cm, 12 cm, 7 cm', 'Answer:', 1), P('c', '6 cm, 7 cm, 10 cm', 'Answer:', 1)),
        Q(2, 'The diagram shows a triangle.', P('a', 'Write the type of this triangle.', 'Answer:', 1), P('b', 'Work out the perimeter of the triangle.', 'Answer:', 1, unit='cm'),
          fig={'kind': 'shape', 'pts': [[0, 0], [4, 0], [2, 6.7]], 's': ['4 cm', '7 cm', '7 cm']}),
        Q(3, 'Draw a ring around the best name for each triangle.', P('a', 'A triangle with angles of 70°, 70° and 40°', ring=['equilateral', 'isosceles', 'scalene'], m=1),
          P('b', 'A triangle with angles of 90°, 25° and 65°', ring=['right-angled isosceles', 'right-angled scalene', 'equilateral'], m=1)),
        Q(4, TF, P(tf=['Every angle in an equilateral triangle is 60°.', 'A scalene triangle has two equal sides.', 'A triangle can have two right angles.', 'An isosceles triangle has two equal angles.'], m=2)),
        Q(5, 'Work out each missing length.', P('a', 'An equilateral triangle has a perimeter of 42 cm. How long is each side?', 'Answer:', 1, unit='cm'),
          P('b', 'An isosceles triangle has a perimeter of 30 cm. Each of its two equal sides is 11 cm long. How long is the third side?', 'Answer:', 1, unit='cm')),
        Q(6, 'On the grid, draw an isosceles triangle. Put each corner where two grid lines cross.', P(None, None, None, 1, fig={'kind': 'cells', 'cells': [], 'cols': 8, 'rows': 5, 'grid': True})),
        H(7, 'Thu has a piece of wire 36 cm long. Thu bends all of the wire to make an isosceles triangle. One side of the triangle is 10 cm long.\nFind the two different triangles Thu could make. Write the three side lengths of each triangle.',
          P(None, None, ['Triangle 1:', 'Triangle 2:'], 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Symmetry', 'code': '5Gg.02', 'qs': [
        Q(8, 'Write the number of lines of symmetry of each shape.', P('a', 'a rectangle that is not a square', 'Answer:', 1), P('b', 'an equilateral triangle', 'Answer:', 1),
          P('c', 'a regular hexagon', 'Answer:', 1), P('d', 'a scalene triangle', 'Answer:', 1)),
        Q(9, 'Here are five capital letters.\nA, E, H, N, T', P('a', 'Which letters have a vertical line of symmetry?', ring=['A', 'E', 'H', 'N', 'T'], ringAll=True, m=2),
          P('b', 'Which one of the five letters has exactly two lines of symmetry?', 'Answer:', 1)),
        Q(10, 'The dashed line is a mirror line. Five squares above the line are shaded.', P('a', 'Shade squares below the line to make the pattern symmetrical.', None, 2),
          P('b', 'How many squares are shaded in the finished pattern?', 'Answer:', 1),
          fig={'kind': 'cells', 'cells': top10, 'cols': 6, 'rows': 4, 'grid': True, 'mirror': {'y': 2}}),
        Q(11, 'Six squares of this grid are shaded. How many lines of symmetry does the pattern have?', P(None, None, 'Answer:', 1), fig={'kind': 'cells', 'cells': pat11, 'cols': 4, 'rows': 3, 'grid': True}),
        Q(12, 'The diagram shows a parallelogram.\nHoa says, "This parallelogram has 2 lines of symmetry."\nExplain why Hoa is wrong.', P(None, None, None, 1, lines=2), fig={'kind': 'shape', 'pts': para12}),
        Q(13, 'Write the name of a type of triangle that has', P('a', 'exactly one line of symmetry', 'Answer:', 1), P('b', 'a right angle and exactly one line of symmetry', 'Answer:', 1)),
        H(14, 'Both dashed lines are lines of symmetry of a pattern. The diagram shows only the shaded squares in the top left quarter.',
          P('a', 'Shade squares to complete the pattern.', None, 2), P('b', 'How many squares are shaded in the complete pattern?', 'Answer:', 1),
          fig={'kind': 'cells', 'cells': q14, 'cols': 6, 'rows': 6, 'grid': True, 'mirror': {'x': 3, 'y': 3}}),
    ]},
]}
rows10 = {r: [c + 1 for rr, c in refl10 if rr == r] for r in (2, 3)}
k2 = {'1': {'a': {'a': 'equilateral (all three sides equal)'}, 'b': {'a': 'isosceles (two equal sides)'}, 'c': {'a': 'scalene (no equal sides)'}},
      '2': {'a': {'a': 'isosceles (two sides of 7 cm)'}, 'b': {'a': '18 cm', 'note': '7 + 7 + 4'}},
      '3': {'a': {'a': 'isosceles (two equal angles)'}, 'b': {'a': 'right-angled scalene (a 90° angle and three different angles)'}},
      '4': {'': {'a': 'True, False, False, True', 'note': '2 marks for all four. 1 mark for three correct'}},
      '5': {'a': {'a': '14 cm', 'note': '42 ÷ 3'}, 'b': {'a': '8 cm', 'note': '30 − 11 − 11'}},
      '6': {'': {'a': 'Any triangle with exactly two equal sides, for example a base of 4 squares with the top corner above the middle of the base.', 'note': 'Check by counting squares that two sides are equal'}},
      '7': {'': {'a': '10 cm, 10 cm, 16 cm and 10 cm, 13 cm, 13 cm', 'note': '1 mark for each triangle. 36 − 10 − 10 = 16; (36 − 10) ÷ 2 = 13'}},
      '8': {'a': {'a': '2'}, 'b': {'a': '3'}, 'c': {'a': '6'}, 'd': {'a': '0'}},
      '9': {'a': {'a': 'A, H and T', 'note': '2 marks for all three and no others. 1 mark for two correct and none wrong, or three correct with one wrong'}, 'b': {'a': 'H'}},
      '10': {'a': {'a': f'Row 3 (just below the line): squares {rows10[2][0]}, {rows10[2][1]} and {rows10[2][2]} from the left. Row 4: squares {rows10[3][0]} and {rows10[3][1]} from the left.', 'note': '2 marks for all five squares and no others. 1 mark for four correct'},
             'b': {'a': '10', 'note': '5 + 5. Follow through from part (a) if the pattern is symmetrical'}},
      '11': {'': {'a': '2', 'note': 'One vertical and one horizontal line through the centre'}},
      '12': {'': {'a': 'When this parallelogram is folded in half along any line, the two halves do not fit exactly on top of each other. It has no lines of symmetry.', 'note': 'Accept: the slanting sides (or the corners) do not match when you fold it'}},
      '13': {'a': {'a': 'isosceles triangle (not equilateral)'}, 'b': {'a': 'right-angled isosceles triangle (two equal sides and a 90° angle)'}},
      '14': {'a': {'a': 'Each of the 3 shaded squares is reflected in both lines, so every quarter of the grid has 3 shaded squares, as mirror images.', 'note': '2 marks for all 9 new squares and no others. 1 mark for one more quarter correct. Top right: row 1 square 6, row 2 square 4, row 3 square 5. The bottom half is the top half turned over'},
             'b': {'a': '12', 'note': '4 × 3. Follow through from part (a) if the pattern has both lines of symmetry'}}}

# ================= Unit 3 Numbers and Sequences =================
seq = lambda a, d, n: [a + d * i for i in range(n)]
assert seq(14, 9, 6) == [14, 23, 32, 41, 50, 59] and seq(9, -4, 6) == [9, 5, 1, -3, -7, -11] and seq(D('2.4'), D('0.7'), 5)[3:] == [D('4.5'), D('5.2')]
assert seq(60, -8, 8) == [60, 52, 44, 36, 28, 20, 12, 4] and seq(7, 6, 6) == [7, 13, 19, 25, 31, 37] and seq(12, 7, 7)[:4] == [12, 19, 26, 33] and seq(12, 7, 7)[6] == 54
both = sorted(set(seq(3, 4, 30)) & set(seq(40, -5, 30))); assert both == [15, 35]
sq = [n * n for n in range(1, 13)]; tri = [n * (n + 1) // 2 for n in range(1, 13)]
assert sq[8] == 81 and tri[5] == 21 and tri[3] == 10 and tri[6] == 28
lst = [12, 16, 28, 36, 45, 50]; assert [x for x in lst if x in sq] == [16, 36] and [x for x in lst if x in tri] == [28, 36, 45]
assert [x for x in sq if 50 < x < 70] == [64] and [(a, b) for a in sq for b in sq if a < b and a + b == 100] == [(36, 64)]
assert 10 + 15 == 25 == 5 * 5 and [(a, b) for a, b in zip(tri, tri[1:]) if a + b == 49] == [(21, 28)]
stairs = [[c, r] for r in range(4) for c in range(r + 1)]; assert len(stairs) == 10
prime = lambda n: n > 1 and all(n % d for d in range(2, n))
assert [d for d in range(1, 29) if 28 % d == 0] == [1, 2, 4, 7, 14, 28]
assert [x for x in (9, 13, 21, 27, 31, 39) if prime(x)] == [13, 31] and next(n for n in range(51, 99) if prime(n)) == 53
assert [n for n in range(61, 70, 2) if not prime(n)] == [63, 65, 69]
assert [n for n in range(31, 40) if prime(n)] == [31, 37] and [n for n in (31, 37) if (n - 2) % 5 == 0] == [37]
u3 = {'unit': 'stage15-unit03', 'title': 'Numbers and Sequences', 'minutes': 40, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Counting and sequences', 'code': '5Ns.01', 'qs': [
        Q(1, 'Write the next two numbers in each sequence.', P('a', '14, 23, 32, 41, …', 'Answer:', 1), P('b', '9, 5, 1, −3, …', 'Answer:', 1), P('c', '2.4, 3.1, 3.8, …', 'Answer:', 1)),
        Q(2, 'Here is a sequence.\n60, 52, 44, 36, …', P('a', 'Write the term-to-term rule.', 'Rule:', 1), P('b', 'Work out the 8th term of the sequence.', 'Answer:', 1, lines=1)),
        Q(3, 'This sequence goes up in equal steps. Write the two missing numbers.\n7, ☐, 19, 25, ☐, 37', P(None, None, 'Answer:', 2)),
        Q(4, 'Mai saves the same amount of money every week. The table shows the total in the money box.',
          P('a', 'How much does Mai save each week?', 'Answer: $', 1), P('b', 'What will the total be in week 7?', 'Answer: $', 1, lines=1),
          table={'head': ['Week', '1', '2', '3', '4'], 'rows': [['Total ($)', '12', '19', '26', '33']]}),
        H(5, 'Lan writes a sequence. It starts at 3 and the rule is "add 4".\nNam writes a sequence. It starts at 40 and the rule is "subtract 5".\nFind the two numbers that are in both sequences. Show your working.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Square and triangular numbers', 'code': '5Ns.02', 'qs': [
        Q(6, 'Write down', P('a', 'the 9th square number', 'Answer:', 1), P('b', 'the 6th triangular number', 'Answer:', 1)),
        Q(7, 'Here is a list of numbers.\n12, 16, 28, 36, 45, 50', P('a', 'Which numbers in the list are square numbers?', ring=['12', '16', '28', '36', '45', '50'], ringAll=True, m=1),
          P('b', 'Write all the numbers in the list that are triangular numbers.', 'Answer:', 2)),
        Q(8, 'The diagram shows the 4th triangular number made from squares. Each new row has one more square.', P('a', 'How many squares are in the diagram?', 'Answer:', 1),
          P('b', 'Thu adds one more row at the bottom to show the 5th triangular number. How many squares are in the new row?', 'Answer:', 1),
          P('c', 'How many squares are needed to show the 7th triangular number?', 'Answer:', 1, lines=1), fig={'kind': 'cells', 'cells': stairs}),
        Q(9, 'Use square numbers to answer each part.', P('a', 'Write the square number that is between 50 and 70.', 'Answer:', 1), P('b', 'Write two different square numbers that add to make 100.', 'Answer:', 1)),
        H(10, 'Omar says, "When I add two triangular numbers that are next to each other, the answer is always a square number."',
          P('a', 'Show that Omar is right for the triangular numbers 10 and 15.', None, 1, lines=1), P('b', 'Two triangular numbers that are next to each other add to make 49. Find the two numbers.', 'Answer:', 2, lines=2)),
    ]},
    {'k': 'C', 'title': 'Prime and composite numbers', 'code': '5Ns.03', 'qs': [
        Q(11, 'Look at the number 28.', P('a', 'Write all the factors of 28.', 'Answer:', 2), P('b', 'Is 28 a prime number or a composite number? Give a reason.', None, 1, lines=1)),
        Q(12, 'Which of these numbers are prime numbers?', P(ring=['9', '13', '21', '27', '31', '39'], ringAll=True, m=2)),
        Q(13, TF, P(tf=['2 is a prime number.', 'Every odd number is a prime number.', '1 is a prime number.', 'A composite number has more than two factors.'], m=2)),
        Q(14, 'Write down', P('a', 'the smallest prime number that is greater than 50', 'Answer:', 1), P('b', 'an odd composite number between 60 and 70', 'Answer:', 1)),
        H(15, 'Leo has some marbles. The number of marbles is a prime number between 30 and 40.\nLeo gives away 2 marbles. Now Leo can share the rest equally between 5 friends.\nHow many marbles did Leo have at the start? Show your working.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
]}
k3 = {'1': {'a': {'a': '50, 59', 'note': 'add 9'}, 'b': {'a': '−7, −11', 'note': 'subtract 4'}, 'c': {'a': '4.5, 5.2', 'note': 'add 0.7'}},
      '2': {'a': {'a': 'subtract 8', 'note': 'Accept "take away 8" or "− 8"'}, 'b': {'a': '4', 'note': '60, 52, 44, 36, 28, 20, 12, 4'}},
      '3': {'': {'a': '13 and 31', 'note': '1 mark each. The step is 6'}},
      '4': {'a': {'a': '$7'}, 'b': {'a': '$54', 'note': '33 + 7 + 7 + 7'}},
      '5': {'': {'a': '15 and 35', 'note': '1 mark for each number, or 1 mark for both sequences written correctly (3, 7, 11, 15, … and 40, 35, 30, 25, …)'}},
      '6': {'a': {'a': '81', 'note': '9 × 9'}, 'b': {'a': '21', 'note': '1 + 2 + 3 + 4 + 5 + 6'}},
      '7': {'a': {'a': '16 and 36', 'note': 'Both and no others'}, 'b': {'a': '28, 36 and 45', 'note': '2 marks for all three and no others. 1 mark for two correct and none wrong'}},
      '8': {'a': {'a': '10'}, 'b': {'a': '5'}, 'c': {'a': '28', 'note': '10 + 5 + 6 + 7'}},
      '9': {'a': {'a': '64'}, 'b': {'a': '36 and 64'}},
      '10': {'a': {'a': '10 + 15 = 25 and 25 = 5 × 5', 'note': 'Both the total and 5 × 5 (or "25 is a square number") are needed'}, 'b': {'a': '21 and 28', 'note': '1 mark for listing triangular numbers up to at least 28, or for a pair of neighbours added'}},
      '11': {'a': {'a': '1, 2, 4, 7, 14, 28', 'note': '2 marks for all six and no others. 1 mark for four or five correct and none wrong'}, 'b': {'a': 'Composite: it has more than two factors.', 'note': 'Accept a named extra factor, for example "2 is a factor"'}},
      '12': {'': {'a': '13 and 31', 'note': '2 marks for both and no others. 1 mark for one correct and none wrong, or both with one wrong. 39 = 3 × 13'}},
      '13': {'': {'a': 'True, False, False, True', 'note': '2 marks for all four. 1 mark for three correct'}},
      '14': {'a': {'a': '53'}, 'b': {'a': '63, 65 or 69', 'note': 'Any one of these'}},
      '15': {'': {'a': '37', 'note': '1 mark for 31 and 37 as the primes between 30 and 40. 37 − 2 = 35 and 35 ÷ 5 = 7; 31 − 2 = 29 cannot be shared equally by 5'}}}

# ================= Unit 4 Averages =================
assert modes([7, 3, 9, 3, 5, 3, 7]) == [3] and modes([2.5, 1.5, 2, 2.5, 1]) == [2.5] and modes('blue green blue red green blue'.split()) == ['blue']
sport = dict(zip(['Football', 'Swimming', 'Badminton', 'Running', 'Chess'], [8, 6, 10, 4, 6])); assert max(sport, key=sport.get) == 'Badminton' and sorted(sport.values())[-2:] == [8, 10]
pets = [5, 9, 6, 9, 2]; assert [i for i, f in enumerate(pets) if f == max(pets)] == [1, 3]
sets = {'A': [4, 4, 5, 6], 'B': [3, 5, 7, 9], 'C': [2, 2, 8, 8], 'D': [1, 6, 6, 6]}; assert [k for k, v in sets.items() if not modes(v)] == ['B'] and [k for k, v in sets.items() if len(modes(v)) == 2] == ['C']
rolls = [4, 1, 6, 4, 2, 6, 3, 6, 5, 4]; freq = [rolls.count(s) for s in range(1, 7)]; assert freq == [1, 1, 1, 3, 1, 3] and modes(rolls) == [4, 6]
mon, tue = [6, 9, 7, 3], [8, 4, 10, 5]; both4 = [a + b for a, b in zip(mon, tue)]; assert mon.index(max(mon)) == 1 and both4 == [14, 13, 17, 8] and both4.index(max(both4)) == 2
assert median([3, 8, 12, 15, 20]) == 12 and median([31, 18, 25, 40, 22]) == 25 and median([6, 14, 9, 11]) == 10
pups = ['2.4', '3.1', '2.8', '3.5', '2.2', '3.0', '2.8']; assert sorted(pups) == ['2.2', '2.4', '2.8', '2.8', '3.0', '3.1', '3.5'] and median(list(map(D, pups))) == D('2.8')
assert median([9, 2, 7, 4, 5]) == 5 and median([4, 7, 3, 10, 6, 8]) == D('6.5') and median([4, 7, 3, 10, 6, 8, 12]) == 7
d11 = [5, 9, 5, 12, 8, 5, 12]; assert modes(d11) == [5] and median(d11) == 8
assert median([12, 18, 15, 9]) == D('13.5') and min(x for x in range(0, 31) if median([12, 18, 15, 9, x]) == 15) == 15
u4 = {'unit': 'stage15-unit04', 'title': 'Averages', 'minutes': 40, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'The mode', 'code': '5Ss.03', 'qs': [
        Q(1, 'Find the mode of each set of data.', P('a', '7, 3, 9, 3, 5, 3, 7', 'Mode:', 1), P('b', '2.5, 1.5, 2, 2.5, 1', 'Mode:', 1), P('c', 'blue, green, blue, red, green, blue', 'Mode:', 1)),
        Q(2, 'The bar chart shows the favourite sport of the children in a club.', P('a', 'Which sport is the mode?', 'Answer:', 1), P('b', 'How many children chose this sport?', 'Answer:', 1),
          fig={'kind': 'barchart', 'labels': list(sport), 'values': list(sport.values()), 'ymax': 12, 'step': 2, 'ylabel': 'Number of children'}),
        Q(3, 'The table shows how many pets the children in a class have.\nLinh says, "The mode is 9."', P('a', 'Explain the mistake Linh has made.', None, 1, lines=2), P('b', 'Write the two modes for the number of pets.', 'Answer:', 1),
          table={'head': ['Number of pets', '0', '1', '2', '3', '4'], 'rows': [['Number of children'] + [str(x) for x in pets]]}),
        Q(4, 'Here are four sets of data.', P('a', 'Which set has no mode?', 'Set', 1), P('b', 'Which set has two modes?', 'Set', 1),
          table={'head': ['Set', 'Data'], 'rows': [[k, ', '.join(map(str, v))] for k, v in sets.items()]}),
        Q(5, 'Arun rolls a dice 10 times. Here are the scores.\n4, 1, 6, 4, 2, 6, 3, 6, 5, 4', P('a', 'Complete the frequency table.', None, 2, table={'head': ['Score', '1', '2', '3', '4', '5', '6'], 'rows': [['Frequency', '', '', '', '', '', '']]}),
          P('b', 'Write the mode or modes of the scores.', 'Answer:', 1)),
        Q(6, TF, P(tf=['The mode is the value that appears most often.', 'A set of data always has exactly one mode.', 'The mode can be a word, such as a colour.', 'To find the mode you must add all the values.'], m=2)),
        H(7, 'The table shows the sizes of the T-shirts sold in a shop on two days.', P('a', 'Write the modal size for Monday.', 'Answer:', 1), P('b', 'Find the modal size for the two days together. Show your working.', 'Answer:', 2, lines=3),
          table={'head': ['Size', 'S', 'M', 'L', 'XL'], 'rows': [['Monday'] + [str(x) for x in mon], ['Tuesday'] + [str(x) for x in tue]]}),
    ]},
    {'k': 'B', 'title': 'The median', 'code': '5Ss.04', 'qs': [
        Q(8, 'Find the median of each set of data.', P('a', '3, 8, 12, 15, 20', 'Median:', 1), P('b', '31, 18, 25, 40, 22', 'Median:', 1, lines=1), P('c', '6, 14, 9, 11', 'Median:', 1, lines=1)),
        Q(9, 'Here are the masses, in kilograms, of seven puppies.\n2.4, 3.1, 2.8, 3.5, 2.2, 3.0, 2.8', P('a', 'Write the masses in order, smallest first.', None, 1, lines=1), P('b', 'Write the median mass.', 'Answer:', 1, unit='kg')),
        Q(10, 'Hoa says, "The median of 9, 2, 7, 4, 5 is 7, because 7 is in the middle."', P('a', 'Explain the mistake Hoa has made.', None, 1, lines=2), P('b', 'Write the correct median.', 'Answer:', 1)),
        Q(11, 'The table shows how many books six children read in a month.', P('a', 'Find the median number of books.', 'Answer:', 1, lines=1),
          P('b', 'A seventh child, Gia, read 12 books. Find the median for all seven children.', 'Answer:', 1, lines=1),
          table={'head': ['Child', 'An', 'Bao', 'Chi', 'Dung', 'Emma', 'Finn'], 'rows': [['Books', '4', '7', '3', '10', '6', '8']]}),
        Q(12, 'Here are the points a team scored in seven games.\n5, 9, 5, 12, 8, 5, 12', P('a', 'Write the mode.', 'Answer:', 1), P('b', 'Find the median.', 'Answer:', 1, lines=1)),
        H(13, 'Nam scores 12, 18, 15 and 9 in four spelling tests.', P('a', 'Find the median of the four scores.', 'Answer:', 1, lines=1),
          P('b', 'Nam takes a fifth test. The median of the five scores is 15. What is the lowest score Nam could have in the fifth test? Explain how you know.', 'Answer:', 2, lines=3)),
    ]},
]}
k4 = {'1': {'a': {'a': '3'}, 'b': {'a': '2.5'}, 'c': {'a': 'blue'}},
      '2': {'a': {'a': 'Badminton (the tallest bar)'}, 'b': {'a': '10'}},
      '3': {'a': {'a': '9 is the number of children (the frequency), not a number of pets. The mode is the number of pets that most children have.'}, 'b': {'a': '1 and 3', 'note': 'Both are needed: 9 children have 1 pet and 9 children have 3 pets'}},
      '4': {'a': {'a': 'B', 'note': 'Every value appears once'}, 'b': {'a': 'C', 'note': '2 and 8 both appear twice'}},
      '5': {'a': {'a': 'Frequencies: 1, 1, 1, 3, 1, 3', 'note': '2 marks for all six. 1 mark for four or five correct'}, 'b': {'a': '4 and 6', 'note': 'Both are needed. Follow through from the table'}},
      '6': {'': {'a': 'True, False, True, False', 'note': '2 marks for all four. 1 mark for three correct'}},
      '7': {'a': {'a': 'M'}, 'b': {'a': 'L', 'note': '1 mark for adding the two days for at least two sizes (S 14, M 13, L 17, XL 8). 1 mark for L'}},
      '8': {'a': {'a': '12'}, 'b': {'a': '25', 'note': '18, 22, 25, 31, 40'}, 'c': {'a': '10', 'note': '6, 9, 11, 14: halfway between 9 and 11'}},
      '9': {'a': {'a': '2.2, 2.4, 2.8, 2.8, 3.0, 3.1, 3.5'}, 'b': {'a': '2.8 kg'}},
      '10': {'a': {'a': 'Hoa did not put the numbers in order first.'}, 'b': {'a': '5', 'note': '2, 4, 5, 7, 9'}},
      '11': {'a': {'a': '6.5', 'note': '3, 4, 6, 7, 8, 10: halfway between 6 and 7'}, 'b': {'a': '7', 'note': '3, 4, 6, 7, 8, 10, 12'}},
      '12': {'a': {'a': '5'}, 'b': {'a': '8', 'note': '5, 5, 5, 8, 9, 12, 12'}},
      '13': {'a': {'a': '13.5', 'note': '9, 12, 15, 18: halfway between 12 and 15'}, 'b': {'a': '15', 'note': '1 mark for 15. 1 mark for the reason: with five scores the median is the 3rd score in order, so 15 must be 3rd; a fifth score below 15 would push 15 to 4th place'}}}

# ================= Unit 5 Addition and Subtraction (1) =================
assert D('3.6') + D('5.8') == D('9.4') and D('12.4') - D('7.9') == D('4.5') and 3684 + 2759 == 6443 and 8002 - 3567 == 4435
assert rnd('18.7') + rnd('6.2') == 25 and D('18.7') + D('6.2') == D('24.9') and 11 - D('4.6') == D('6.4') and D('5.5') + D('2.7') == D('8.2')
price = {'Juice': '1.80', 'Sandwich': '3.40', 'Fruit pot': '2.60', 'Cake': '2.90'}
assert D(price['Sandwich']) + D(price['Cake']) == D('6.30') and 10 - D('6.30') == D('3.70')
assert D('2.8') + D('3.5') + D('4.9') == D('11.2') and 15 - D('11.2') == D('3.8')
assert D('5.3') + D('2.48') == D('7.78') and D('0.53') + D('2.48') == D('3.01')
half = D('1.3') - D('0.8'); assert half == D('0.5') and D('1.3') - 2 * half == D('0.3')
assert -6 + 4 == -2 and 3 - 9 == -6 and -5 - 3 == -8 and -2 + 11 == 9
temp = {'Oslo': -7, 'Toronto': -2, 'Paris': 4, 'Da Lat': 11}; assert min(temp, key=temp.get) == 'Oslo' and temp['Paris'] - temp['Oslo'] == 11 and temp['Toronto'] - 6 == -8
assert sorted([3, -8, 0, -1, 5]) == [-8, -1, 0, 3, 5] and 3 - (-4) == 7 and 1 - (-8) == 9 and 6 - 9 == -3 and -3 + 5 == 2
assert -7 - 4 == -11 and -11 + 15 == 4 and 4 - (-7) == 11
neg = lambda n: str(n).replace('-', '−')
u5 = {'unit': 'stage15-unit05', 'title': 'Addition and Subtraction (1)', 'minutes': 40, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Adding and subtracting whole numbers and decimals', 'code': '5Nc.01', 'qs': [
        Q(1, 'Work out.', P('a', '3.6 + 5.8', '=', 1, lines=1), P('b', '12.4 − 7.9', '=', 1, lines=1), P('c', '3684 + 2759', '=', 1, lines=2), P('d', '8002 − 3567', '=', 1, lines=2)),
        Q(2, 'Look at the calculation 18.7 + 6.2', P('a', 'Estimate the answer. Round each number to the nearest whole number first.', 'Estimate:', 1, lines=1), P('b', 'Work out the exact answer.', 'Answer:', 1, lines=1)),
        Q(3, 'Write the missing number in each box.', P('a', '4.6 + ☐ = 11', '☐ =', 1), P('b', '☐ − 2.7 = 5.5', '☐ =', 1)),
        Q(4, 'The table shows the prices in a school café.', P('a', 'Mai buys a sandwich and a cake. How much do they cost altogether?', 'Answer: $', 1, lines=1),
          P('b', 'Mai pays with a $10 note. How much change does Mai get?', 'Answer: $', 1, lines=1),
          table={'head': ['Item'] + list(price), 'rows': [['Price'] + ['$' + v for v in price.values()]]}),
        Q(5, 'Lan runs 2.8 km on Monday, 3.5 km on Tuesday and 4.9 km on Wednesday.', P('a', 'How far does Lan run altogether?', 'Answer:', 1, unit='km', lines=1),
          P('b', 'Lan wants to run 15 km this week. How much further does Lan need to run?', 'Answer:', 1, unit='km', lines=1)),
        Q(6, 'Minh says, "5.3 + 2.48 = 3.01"', P('a', 'Explain the mistake Minh has made.', None, 1, lines=2), P('b', 'Work out the correct answer to 5.3 + 2.48', 'Answer:', 1, lines=2)),
        H(7, 'A bottle full of water has a mass of 1.3 kg.\nWhen exactly half of the water has been drunk, the bottle and water have a mass of 0.8 kg.\nWork out the mass of the empty bottle. Show your working.', P(None, None, 'Answer:', 2, unit='kg', lines=3)),
    ]},
    {'k': 'B', 'title': 'Adding and subtracting positive and negative numbers', 'code': '5Ni.01', 'qs': [
        Q(8, 'Work out.', P('a', '−6 + 4', '=', 1), P('b', '3 − 9', '=', 1), P('c', '−5 − 3', '=', 1), P('d', '−2 + 11', '=', 1)),
        Q(9, 'The table shows the temperature in four cities at midnight.', P('a', 'Which city is the coldest?', 'Answer:', 1), P('b', 'How many degrees warmer is Paris than Oslo?', 'Answer:', 1, unit='degrees'),
          P('c', 'The temperature in Toronto falls by 6 degrees. What is the new temperature in Toronto?', 'Answer:', 1, unit='°C'),
          table={'head': ['City'] + list(temp), 'rows': [['Temperature (°C)'] + [neg(v) for v in temp.values()]]}),
        Q(10, 'Write these temperatures in order, coldest first.\n3 °C, −8 °C, 0 °C, −1 °C, 5 °C', P(None, None, 'Answer:', 1)),
        Q(11, 'Write the missing number in each box.', P('a', '−4 + ☐ = 3', '☐ =', 1), P('b', '1 − ☐ = −8', '☐ =', 1)),
        Q(12, 'A lift is on floor 6. It goes down 9 floors to the car park.', P('a', 'Which floor is the car park on?', 'Floor', 1), P('b', 'The lift then goes up 5 floors. Which floor is it on now?', 'Floor', 1)),
        H(13, 'At midnight the temperature was −7 °C.\nBy 6 a.m. the temperature had fallen by 4 degrees.\nBy midday it was 15 degrees warmer than at 6 a.m.\nHow many degrees warmer was it at midday than at midnight? Show your working.', P(None, None, 'Answer:', 3, unit='degrees', lines=3)),
    ]},
]}
k5 = {'1': {'a': {'a': '9.4'}, 'b': {'a': '4.5'}, 'c': {'a': '6443'}, 'd': {'a': '4435'}},
      '2': {'a': {'a': '25', 'note': '19 + 6'}, 'b': {'a': '24.9'}},
      '3': {'a': {'a': '6.4'}, 'b': {'a': '8.2'}},
      '4': {'a': {'a': '$6.30', 'note': '3.40 + 2.90. Accept 6.3'}, 'b': {'a': '$3.70', 'note': 'Follow through: 10 − the answer to part (a)'}},
      '5': {'a': {'a': '11.2 km'}, 'b': {'a': '3.8 km', 'note': 'Follow through: 15 − the answer to part (a)'}},
      '6': {'a': {'a': 'Minh did not line up the decimal points. Minh added 5.3 as if it were 0.53.', 'note': 'Accept: the 3 tenths were put under the 8 hundredths'}, 'b': {'a': '7.78'}},
      '7': {'': {'a': '0.3 kg', 'note': '1 mark for 0.5 kg as half of the water (1.3 − 0.8), or for 1 kg of water. Then 0.8 − 0.5 = 0.3'}},
      '8': {'a': {'a': '−2'}, 'b': {'a': '−6'}, 'c': {'a': '−8'}, 'd': {'a': '9'}},
      '9': {'a': {'a': 'Oslo'}, 'b': {'a': '11 degrees', 'note': 'From −7 up to 0 is 7, then 4 more'}, 'c': {'a': '−8 °C'}},
      '10': {'': {'a': '−8 °C, −1 °C, 0 °C, 3 °C, 5 °C'}},
      '11': {'a': {'a': '7'}, 'b': {'a': '9'}},
      '12': {'a': {'a': '−3'}, 'b': {'a': '2'}},
      '13': {'': {'a': '11 degrees', 'note': '1 mark for −11 °C at 6 a.m. 1 mark for 4 °C at midday. 1 mark for 11. Accept 15 − 4 = 11 for full marks'}}}

# ================= Unit 6 3D Shapes =================
netA = [[c, r] for c, r in CROSS]; netB = [[4, 0], [5, 0], [4, 1], [5, 1], [4, 2], [5, 2]]; netC = [[8, 0], [8, 1], [8, 2], [8, 3], [7, 0], [9, 3]]; netD = [[11, 0], [12, 0], [13, 0], [11, 1], [11, 2], [11, 3]]
assert [k for k, v in zip('ABCD', (netA, netB, netC, netD)) if net(v)] == ['A', 'C']
lab = lambda cells, t: [c + ['#DCE8FB', t] if i == 0 else c for i, c in enumerate(cells)]
dice_given = {(1, 0): 1, (0, 1): 2, (1, 1): 3}; dice_all = dict(dice_given)
for c, v in dice_given.items(): dice_all[opposite(CROSS, c)] = 7 - v
assert dice_all == {(1, 0): 1, (0, 1): 2, (1, 1): 3, (2, 1): 5, (1, 2): 6, (1, 3): 4}
col = [[0, 1], [1, 1], [2, 1], [3, 1], [1, 0], [2, 2]]; assert net(col)       # row of four, one square above the 2nd and one below the 3rd
assert opposite(col, [0, 1]) == (2, 1) and opposite(col, [1, 1]) == (3, 1) and opposite(col, [1, 0]) == (2, 2)
solids = {'Cuboid': (6, 12, 8), 'Triangular prism': (5, 9, 6), 'Square-based pyramid': (5, 8, 5)}; assert all(f + v - e == 2 for f, e, v in solids.values())
prism = lambda n: (n + 2, 3 * n, 2 * n); pyramid = lambda n: (n + 1, 2 * n, n + 1)       # (faces, edges, vertices)
assert prism(4) == solids['Cuboid'] and prism(3) == solids['Triangular prism'] and pyramid(4) == solids['Square-based pyramid']
assert prism(5) == (7, 15, 10) and pyramid(6)[1] == 12 and prism(7)[2] == 14 and prism(7)[0] == 9 and prism(3)[2] == 6
u6 = {'unit': 'stage15-unit06', 'title': '3D Shapes', 'minutes': 40, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Nets of cubes and other 3D shapes', 'code': '5Gg.03', 'qs': [
        Q(1, 'Here are four shapes made from six squares.', P('a', 'Which shapes are nets of a cube?', ring=['A', 'B', 'C', 'D'], ringAll=True, m=2), P('b', 'Explain why shape B cannot be folded to make a cube.', None, 1, lines=2),
          fig={'kind': 'cells', 'cells': lab(netA, 'A') + lab(netB, 'B') + lab(netC, 'C') + lab(netD, 'D'), 'cols': 14, 'rows': 4}),
        Q(2, 'This net folds to make a dice. Opposite faces of a dice add up to 7.\nWrite the three missing numbers on the net.', P(None, None, None, 2),
          fig={'kind': 'cells', 'cells': [c + ['#FFFFFF', str(dice_given.get(tuple(c), ''))] for c in CROSS]}),
        Q(3, 'Write the name of the 3D shape that each net makes.', P('a', 'A net with 1 square and 4 triangles', 'Answer:', 1), P('b', 'A net with 2 triangles and 3 rectangles', 'Answer:', 1), P('c', 'A net with 6 rectangles that are not all the same size', 'Answer:', 1)),
        Q(4, TF, P(tf=['A net of a cube has 6 squares.', 'Any 6 squares joined edge to edge make a net of a cube.', 'On a net of a cube, two faces that will be opposite never share an edge.', 'Six squares in one straight row fold to make a cube.'], m=2)),
        Q(5, 'Think about the nets of these 3D shapes.', P('a', 'An open box is a cube with no lid. How many squares does a net of an open box have?', 'Answer:', 1), P('b', 'A net of a closed cylinder has three shapes. Write what the three shapes are.', 'Answer:', 1, lines=1)),
        H(6, 'This net folds to make a cube. Opposite faces of the cube are the same colour.\nThe cube has 2 red faces (R), 2 blue faces (B) and 2 green faces (G).\nWrite R, B or G on each empty square of the net.', P(None, None, None, 2),
          fig={'kind': 'cells', 'cells': [c + ['#FFFFFF', {(0, 1): 'R', (1, 1): 'B'}.get(tuple(c), '')] for c in col]}),
    ]},
    {'k': 'B', 'title': 'Describing 3D shapes', 'code': '5Gg.04', 'qs': [
        Q(7, 'Complete the table.', P(None, None, None, 3, table={'head': ['Shape', 'Faces', 'Edges', 'Vertices'], 'rows': [['Cuboid', '6', '', '8'], ['Triangular prism', '', '9', ''], ['Square-based pyramid', '', '', '5']]})),
        Q(8, 'Here is a drawing of a 3D shape. The dashed lines are edges at the back.', P('a', 'Write the name of the shape.', 'Answer:', 1), P('b', 'How many faces does it have?', 'Answer:', 1), P('c', 'How many vertices does it have?', 'Answer:', 1),
          fig={'kind': 'solid3', 'shape': 'prism', 'n': 5}),
        Q(9, 'Write the name of each 3D shape.', P('a', 'It has one flat circular face, one curved surface and a point at the top.', 'Answer:', 1), P('b', 'It has no flat faces, no edges and no vertices.', 'Answer:', 1)),
        Q(10, 'Which shape has exactly 6 vertices?', P(ring=['cube', 'triangular prism', 'square-based pyramid', 'cylinder'], m=1)),
        Q(11, 'A pyramid has a base with 6 sides.', P('a', 'How many triangular faces does the pyramid have?', 'Answer:', 1), P('b', 'How many edges does the pyramid have?', 'Answer:', 1)),
        Q(12, 'Think about looking at each shape from directly above. Write the name of the 2D shape you see.', P('a', 'A cylinder standing on one of its circular faces', 'Answer:', 1), P('b', 'A square-based pyramid standing on its base', 'Answer:', 1)),
        H(13, 'Maria says, "A prism always has an even number of vertices."', P('a', 'Explain why Maria is right.', None, 1, lines=2), P('b', 'A prism has 14 vertices. How many faces does it have? Show your working.', 'Answer:', 2, lines=2)),
    ]},
]}
k6 = {'1': {'a': {'a': 'A and C', 'note': '2 marks for both and no others. 1 mark for one correct and none wrong, or both with one wrong'}, 'b': {'a': 'When B is folded, some squares land on top of each other, so one face of the cube is left open.', 'note': 'Accept: faces overlap, or there is a gap'}},
      '2': {'': {'a': 'Right-hand square of the row of three: 5. Square below the 3: 6. Bottom square: 4.', 'note': '2 marks for all three. 1 mark for one or two correct. 5 is opposite 2, 6 is opposite 1, 4 is opposite 3'}},
      '3': {'a': {'a': 'square-based pyramid (a square base and 4 triangles)'}, 'b': {'a': 'triangular prism (the 2 triangles are its ends)'}, 'c': {'a': 'cuboid'}},
      '4': {'': {'a': 'True, False, True, False', 'note': '2 marks for all four. 1 mark for three correct'}},
      '5': {'a': {'a': '5', 'note': 'a cube has 6 faces; the lid is missing'}, 'b': {'a': '2 circles and 1 rectangle', 'note': 'The rectangle rolls up to make the curved surface. Accept a square in place of the rectangle'}},
      '6': {'': {'a': 'Row of four, left to right: R, B, R, B. The square above the row and the square below the row: G.', 'note': '1 mark for the row R, B, R, B (in a row of four the 1st and 3rd are opposite, and the 2nd and 4th). 1 mark for G on both other squares (they fold to the top and the bottom)'}},
      '7': {'': {'a': 'Cuboid: 12 edges. Triangular prism: 5 faces, 6 vertices. Square-based pyramid: 5 faces, 8 edges.', 'note': '3 marks for all five numbers. 2 marks for three or four. 1 mark for one or two'}},
      '8': {'a': {'a': 'pentagonal prism'}, 'b': {'a': '7', 'note': '2 pentagons and 5 rectangles'}, 'c': {'a': '10'}},
      '9': {'a': {'a': 'cone'}, 'b': {'a': 'sphere'}},
      '10': {'': {'a': 'triangular prism (3 vertices at each end)'}},
      '11': {'a': {'a': '6'}, 'b': {'a': '12', 'note': '6 round the base and 6 going up to the top'}},
      '12': {'a': {'a': 'circle'}, 'b': {'a': 'square', 'note': 'Accept a square with its diagonals drawn'}},
      '13': {'a': {'a': 'A prism has two ends that are exactly the same, so the number of vertices is 2 × the number of corners on one end. Any number multiplied by 2 is even.'},
             'b': {'a': '9', 'note': '1 mark for 14 ÷ 2 = 7 sides on each end. 7 rectangles + 2 ends = 9 faces'}}}

# ================= Unit 7 Fractions, Decimals and Percentages =================
assert Fr(1, 5) * 35 == 7 and Fr(3, 4) * 36 == 27 and Fr(5, 8) * 56 == 35 and Fr(4, 9) * 45 == 20 and 45 - 20 == 25 and 9 * 6 == 54
thu, yuki = 80 - Fr(3, 4) * 80, 96 - Fr(2, 3) * 96; assert (thu, yuki) == (20, 32) and yuki - thu == 12
assert Fr(7, 10) == D('0.7') == Fr(70, 100) and D('0.09') == Fr(9, 100) and Fr(75, 100) == Fr(3, 4) == D('0.75') and Fr(1, 5) == Fr(20, 100) and Fr(80, 100) == Fr(4, 5)
score = {'Aisha': Fr(9, 10), 'Ben': Fr(43, 50), 'Chi': Fr(88, 100)}; assert [int(v * 100) for v in score.values()] == [90, 86, 88] and sorted(score, key=score.get, reverse=True) == ['Aisha', 'Chi', 'Ben']
assert Fr(2, 3) == Fr(8, 12) and Fr(15, 20) == Fr(3, 4) and Fr(6, 9) == Fr(2, 3) and Fr(10, 25) == Fr(2, 5)
assert Fr(5, 9) < Fr(7, 9) and D('0.6') > D('0.58') and Fr(2, 5) > D('0.25')
assert sorted(map(D, ['0.4', '0.34', '0.43', '0.3'])) == list(map(D, ['0.3', '0.34', '0.4', '0.43'])) and Fr(3, 8) < Fr(1, 2) < Fr(3, 4)
ways7 = [f'{a}/{b} = {c}/16' for a, b, c in itertools.permutations((1, 2, 4, 8), 3) if Fr(a, b) == Fr(c, 16)]
assert ways7 == ['1/2 = 8/16', '1/8 = 2/16', '2/4 = 8/16', '2/8 = 4/16']
u7 = {'unit': 'stage15-unit07', 'title': 'Fractions, Decimals and Percentages', 'minutes': 40, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Understanding fractions', 'code': '5Nf.01', 'qs': [
        Q(1, 'Work out.', P('a', '1/5 of 35', '=', 1), P('b', '3/4 of 36', '=', 1), P('c', '5/8 of 56', '=', 1)),
        Q(2, 'Write each answer as a fraction.', P('a', '3 pizzas are shared equally between 5 children. What fraction of a pizza does each child get?', 'Answer:', 1), P('b', 'Write 7 ÷ 9 as a fraction.', 'Answer:', 1)),
        Q(3, 'A market stall has 45 mangoes. 4/9 of the mangoes are ripe.', P('a', 'How many mangoes are ripe?', 'Answer:', 1, lines=1), P('b', 'How many mangoes are not ripe?', 'Answer:', 1)),
        Q(4, 'Omar has some money. Omar spends 1/6 of it on a book. The book costs $9.\nHow much money did Omar have at the start?', P(None, None, 'Answer: $', 1, lines=1)),
        H(5, 'Thu has a book with 80 pages. Thu has read 3/4 of it.\nYuki has a book with 96 pages. Yuki has read 2/3 of it.\nWho has more pages left to read? How many more? Show your working.', P(None, None, ['Name:', 'How many more pages:'], 3, lines=3)),
    ]},
    {'k': 'B', 'title': 'Percentages, decimals and fractions', 'code': '5Nf.02', 'qs': [
        Q(6, 'The grid has 100 equal squares.', P('a', 'What percentage of the grid is shaded?', 'Answer:', 1, unit='%'), P('b', 'Write the shaded part as a decimal.', 'Answer:', 1), P('c', 'What percentage of the grid is not shaded?', 'Answer:', 1, unit='%'),
          fig={'kind': 'waffle', 'n': 37}),
        Q(7, 'Complete the table. Each row shows the same value in three ways. Write each fraction in its simplest form.', P(None, None, None, 3, table={'head': ['Fraction', 'Decimal', 'Percentage'], 'rows': [['7/10', '', ''], ['', '0.09', ''], ['', '', '75%']]})),
        Q(8, 'Which of these is equal to 1/5?', P(ring=['0.5', '15%', '20%', '0.05'], m=1)),
        Q(9, 'On a bus, 80% of the seats are taken.', P('a', 'What percentage of the seats are empty?', 'Answer:', 1, unit='%'), P('b', 'Write 80% as a fraction in its simplest form.', 'Answer:', 1)),
        H(10, 'Three children take three different quizzes.\nAisha scores 9 out of 10. Ben scores 43 out of 50. Chi scores 88%.\nWrite the scores of Aisha and Ben as percentages. Then write the three names in order, highest score first.',
          P(None, None, ['Aisha:', 'Ben:', 'Order:'], 3, lines=2)),
    ]},
    {'k': 'C', 'title': 'Equivalence and comparison', 'code': '5Nf.03', 'qs': [
        Q(11, 'Write the missing number in each box.', P('a', '2/3 = ☐/12', '☐ =', 1), P('b', '15/20 = 3/☐', '☐ =', 1)),
        Q(12, 'Write each fraction in its simplest form.', P('a', '6/9', '=', 1), P('b', '10/25', '=', 1)),
        Q(13, 'Write <, > or = in each box to make the statement correct.', P('a', '5/9  ☐  7/9', None, 1), P('b', '0.6  ☐  0.58', None, 1), P('c', '2/5  ☐  0.25', None, 1)),
        Q(14, 'Write each set of numbers in order, smallest first.', P('a', '0.4, 0.34, 0.43, 0.3', 'Answer:', 1), P('b', '1/2, 3/8, 3/4', 'Answer:', 1, lines=1)),
        H(15, 'Here are four digit cards.\n1      2      4      8\nUse three different cards to make this statement correct: ☐/☐ = ☐/16\nFind two different ways to do it.', P(None, None, ['First way:', 'Second way:'], 2, lines=2)),
    ]},
]}
k7 = {'1': {'a': {'a': '7'}, 'b': {'a': '27', 'note': '36 ÷ 4 = 9, 9 × 3'}, 'c': {'a': '35', 'note': '56 ÷ 8 = 7, 7 × 5'}},
      '2': {'a': {'a': '3/5'}, 'b': {'a': '7/9'}},
      '3': {'a': {'a': '20', 'note': '45 ÷ 9 = 5, 5 × 4'}, 'b': {'a': '25', 'note': 'Follow through: 45 − the answer to part (a)'}},
      '4': {'': {'a': '$54', 'note': '9 × 6'}},
      '5': {'': {'a': 'Yuki, 12 more pages', 'note': '1 mark for 60 pages read or 20 pages left for Thu. 1 mark for 64 pages read or 32 pages left for Yuki. 1 mark for Yuki and 12'}},
      '6': {'a': {'a': '37%'}, 'b': {'a': '0.37'}, 'c': {'a': '63%', 'note': '100 − 37'}},
      '7': {'': {'a': '7/10 = 0.7 = 70%;  9/100 = 0.09 = 9%;  3/4 = 0.75 = 75%', 'note': '1 mark for each row with both entries correct'}},
      '8': {'': {'a': '20%', 'note': '1/5 = 2/10 = 20/100'}},
      '9': {'a': {'a': '20%'}, 'b': {'a': '4/5', 'note': '80/100 = 8/10 = 4/5'}},
      '10': {'': {'a': 'Aisha 90%, Ben 86%. Order: Aisha, Chi, Ben', 'note': '1 mark for 90%. 1 mark for 86% (43/50 = 86/100). 1 mark for the order, following through from the two percentages'}},
      '11': {'a': {'a': '8'}, 'b': {'a': '4'}},
      '12': {'a': {'a': '2/3'}, 'b': {'a': '2/5'}},
      '13': {'a': {'a': '<'}, 'b': {'a': '>', 'note': '0.60 is more than 0.58'}, 'c': {'a': '>', 'note': '2/5 = 0.4'}},
      '14': {'a': {'a': '0.3, 0.34, 0.4, 0.43'}, 'b': {'a': '3/8, 1/2, 3/4', 'note': 'In eighths: 3/8, 4/8, 6/8'}},
      '15': {'': {'a': 'Any two of: ' + ';  '.join(ways7), 'note': '1 mark for each correct way. A card may be used only once in each way'}}}

# ================= Unit 8 Probability =================
spin = ['red', 'blue', 'red', 'red', 'green', 'red', 'blue', 'red']; assert len(spin) == 8 and spin.count('red') == 5 > 4 and spin.count('green') == 1 and 'yellow' not in spin
bag = {'red': 3, 'blue': 6, 'yellow': 1}; assert max(bag, key=bag.get) == 'blue' and min(bag, key=bag.get) == 'yellow' and bag['blue'] * 2 > sum(bag.values()) == 10
ev = {'A': sum(n > 6 for n in range(1, 13)), 'B': sum(n < 11 for n in range(1, 13)), 'C': sum(n % 4 == 0 for n in range(1, 13))}
assert ev == {'A': 6, 'B': 10, 'C': 3} and sorted(ev, key=ev.get) == ['C', 'A', 'B']
pens = {'black': 6, 'blue': 4, 'red': 2}; assert sum(pens.values()) == 12 == 2 * pens['black'] and min(pens, key=pens.get) == 'red'
assert Fr(3, 4) > Fr(5, 10) == Fr(1, 2)
designs = [(5, b, g) for b in range(6) for g in range(1, 6) if b + g == 5 and g < b]; assert designs == [(5, 3, 2), (5, 4, 1)]
spins = [13, 9, None, 7]; miss = 40 - sum(x for x in spins if x); assert miss == 11 and max(13, 9, miss, 7) == 13
assert 100 // 5 == 20 and 120 // 2 == 60
rolled = [9, 11, 10, 8, 12, 10]; assert sum(rolled) == 60 and 60 // 6 == 10 and max(abs(x - 10) for x in rolled) <= 2
assert 20 - 5 == 15 and Fr(5, 20) * 100 == 25 and Fr(40, 50) * 10 == 8
u8 = {'unit': 'stage15-unit08', 'title': 'Probability', 'minutes': 40, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Likelihood', 'code': '5Sp.01', 'qs': [
        Q(1, 'This spinner has 8 equal sections. Choose a word or phrase from the list to describe each event.\nimpossible, unlikely, even chance, likely, certain',
          P('a', 'The spinner lands on red.', 'Answer:', 1), P('b', 'The spinner lands on green.', 'Answer:', 1), P('c', 'The spinner lands on yellow.', 'Answer:', 1), P('d', 'The spinner lands on red, blue or green.', 'Answer:', 1),
          fig={'kind': 'spinner', 'labels': spin, 'colours': [{'red': '#F6CFCF', 'blue': '#CFE0F6', 'green': '#D3EDD8'}[c] for c in spin]}),
        Q(2, 'A bag contains 3 red counters, 6 blue counters and 1 yellow counter. Nam takes one counter without looking.',
          P('a', 'Which colour is Nam most likely to take?', 'Answer:', 1), P('b', 'Which colour is Nam least likely to take?', 'Answer:', 1),
          P('c', 'Nam says, "There is an even chance that I take a blue counter." Is Nam correct? Explain your answer.', None, 1, lines=2)),
        Q(3, 'Cards numbered 1 to 12 are shuffled. One card is taken without looking.\nEvent A: the number is greater than 6.\nEvent B: the number is less than 11.\nEvent C: the number is a multiple of 4.',
          P('a', 'Which event has an even chance?', 'Event', 1), P('b', 'Write the letters A, B and C in order, from least likely to most likely.', 'Answer:', 1)),
        Q(4, TF, P(tf=['On a fair coin, heads and tails are equally likely.', 'A spinner has 3 red and 2 blue equal sections. Blue is more likely than red.', 'It is impossible to roll a 0 on a dice numbered 1 to 6.', 'An unlikely event can never happen.'], m=2)),
        Q(5, 'A box holds 12 pens: 6 black, 4 blue and 2 red. One pen is taken without looking. Write a colour to complete each sentence.',
          P('a', 'There is an even chance that the pen is …', 'Answer:', 1), P('b', 'The pen is least likely to be …', 'Answer:', 1)),
        Q(6, 'Bag X holds 3 red cubes and 1 blue cube. Bag Y holds 5 red cubes and 5 blue cubes.\nMinh wants to take a red cube without looking. Which bag should Minh choose? Explain your answer.', P(None, None, 'Bag', 2, lines=2)),
        H(7, 'Mai makes a spinner with 10 equal sections. Each section is red, blue or green.\nLanding on red has an even chance.\nLanding on green is possible, but it is less likely than landing on blue.\nWrite how many sections of each colour the spinner could have.',
          P(None, None, ['Red:', 'Blue:', 'Green:'], 2, lines=2)),
    ]},
    {'k': 'B', 'title': 'Experiments and simulations', 'code': '5Sp.02', 'qs': [
        Q(8, 'Leo spins a spinner 40 times. The table shows the results. One number is missing.', P('a', 'Work out the missing frequency.', 'Answer:', 1, lines=1), P('b', 'Which colour came up most often?', 'Answer:', 1),
          P('c', 'Leo says, "The spinner has 4 equal sections, so each colour should come up exactly 10 times." Is Leo correct? Explain your answer.', None, 1, lines=2),
          table={'head': ['Colour', 'red', 'blue', 'green', 'yellow'], 'rows': [['Frequency', '13', '9', '', '7']]}),
        Q(9, 'Write the number of times you would expect each result.', P('a', 'A fair spinner has 5 equal sections numbered 1 to 5. It is spun 100 times. About how many times will it land on 3?', 'Answer:', 1),
          P('b', 'A fair dice numbered 1 to 6 is rolled 120 times. About how many times will it show an odd number?', 'Answer:', 1)),
        Q(10, 'Hoa rolls a dice 60 times. The table shows the results.', P('a', 'If the dice is fair, how many times would you expect each score?', 'Answer:', 1), P('b', 'Do you think this dice is fair? Give a reason.', None, 1, lines=2),
          table={'head': ['Score', '1', '2', '3', '4', '5', '6'], 'rows': [['Frequency'] + [str(x) for x in rolled]]}),
        Q(11, 'Arun takes a bead from a bag, writes down its colour and puts it back. Arun does this 20 times and gets a yellow bead 5 times.',
          P('a', 'How many times was the bead not yellow?', 'Answer:', 1), P('b', 'Arun does the experiment 100 times. About how many yellow beads would you expect?', 'Answer:', 1, lines=1)),
        Q(12, 'Lan wants to choose one of three ice cream flavours so that each flavour has the same chance. Lan has a fair dice numbered 1 to 6.\nDescribe how Lan can use the dice to choose.', P(None, None, None, 1, lines=2)),
        H(13, 'A bag holds 10 cubes. Some are red and the rest are blue. Thu takes a cube, writes down its colour and puts it back.\nThu does this 50 times and gets red 40 times and blue 10 times.',
          P('a', 'How many red cubes do you think are in the bag? Show how you decided.', 'Answer:', 2, lines=2), P('b', 'Explain why Thu cannot be certain how many red cubes are in the bag.', None, 1, lines=2)),
    ]},
]}
k8 = {'1': {'a': {'a': 'likely', 'note': '5 of the 8 sections are red, which is more than half'}, 'b': {'a': 'unlikely (only 1 of the 8 sections)'}, 'c': {'a': 'impossible (no yellow section)'}, 'd': {'a': 'certain (every section is one of these colours)'}},
      '2': {'a': {'a': 'blue'}, 'b': {'a': 'yellow'}, 'c': {'a': 'No. 6 of the 10 counters are blue, which is more than half, so blue is likely. An even chance would need 5 blue counters.', 'note': 'The reason is needed for the mark'}},
      '3': {'a': {'a': 'A', 'note': '6 of the 12 cards are greater than 6'}, 'b': {'a': 'C, A, B', 'note': 'C has 3 cards (4, 8, 12), A has 6 cards, B has 10 cards'}},
      '4': {'': {'a': 'True, False, True, False', 'note': '2 marks for all four. 1 mark for three correct'}},
      '5': {'a': {'a': 'black', 'note': '6 of 12 is half'}, 'b': {'a': 'red'}},
      '6': {'': {'a': 'Bag X. In bag X, 3 of the 4 cubes are red, which is more than half. In bag Y, half of the cubes are red (an even chance).', 'note': '1 mark for X. 1 mark for comparing 3 out of 4 with 5 out of 10 (a half)'}},
      '7': {'': {'a': 'Red 5, blue 3, green 2  or  red 5, blue 4, green 1', 'note': '1 mark for 5 red. 1 mark for blue and green that add to 5 with green less than blue and at least 1 green'}},
      '8': {'a': {'a': '11', 'note': '40 − 13 − 9 − 7'}, 'b': {'a': 'red'}, 'c': {'a': 'No. 10 is what we expect for each colour, but the results of an experiment do not usually match the prediction exactly.', 'note': 'The reason is needed for the mark'}},
      '9': {'a': {'a': '20', 'note': '100 ÷ 5'}, 'b': {'a': '60', 'note': 'Half of 120'}},
      '10': {'a': {'a': '10', 'note': '60 ÷ 6'}, 'b': {'a': 'Yes, it is probably fair: every frequency is close to 10.', 'note': 'Accept "probably fair" with a reason that compares the results with 10'}},
      '11': {'a': {'a': '15'}, 'b': {'a': '25', 'note': '100 is 5 lots of 20, so 5 × 5'}},
      '12': {'': {'a': 'Give each flavour two numbers, for example 1 or 2 = first flavour, 3 or 4 = second flavour, 5 or 6 = third flavour. Roll the dice once.', 'note': 'Any rule that gives each flavour two of the six numbers'}},
      '13': {'a': {'a': '8', 'note': '1 mark for seeing that red came up 40 times out of 50, which is 4 out of 5 (or 8 out of 10). 1 mark for 8'}, 'b': {'a': 'The results of an experiment change each time and only give an estimate. Another 50 tries could give a different number of reds.'}}}

# ================= Unit 9 Addition and Subtraction (2) =================
assert Fr(2, 7) + Fr(3, 7) == Fr(5, 7) and Fr(4, 11) + Fr(5, 11) == Fr(9, 11) and Fr(3, 10) + Fr(3, 10) == Fr(3, 5)
assert Fr(1, 2) + Fr(3, 10) == Fr(4, 5) and Fr(2, 3) + Fr(2, 9) == Fr(8, 9) and Fr(4, 9) + Fr(5, 9) == 1 and Fr(1, 4) + Fr(4, 12) == Fr(7, 12)
assert Fr(5, 8) + Fr(7, 8) == Fr(12, 8) == 1 + Fr(1, 2) and Fr(2, 5) + Fr(3, 10) == Fr(7, 10) and Fr(1, 3) + Fr(1, 6) == Fr(1, 2)
cards9 = [Fr(1, 2), Fr(1, 4), Fr(3, 8), Fr(1, 8)]; assert [c for c in itertools.combinations(cards9, 3) if sum(c) == 1] == [(Fr(1, 2), Fr(3, 8), Fr(1, 8))]
assert Fr(6, 7) - Fr(2, 7) == Fr(4, 7) and Fr(9, 10) - Fr(3, 10) == Fr(3, 5) and 1 - Fr(4, 11) == Fr(7, 11)
assert Fr(3, 4) - Fr(3, 8) == Fr(3, 8) and Fr(11, 12) - Fr(2, 3) == Fr(1, 4) and Fr(7, 9) - Fr(5, 9) == Fr(2, 9) and Fr(5, 10) - Fr(1, 5) == Fr(3, 10)
assert Fr(5, 6) - Fr(1, 3) == Fr(1, 2)
tf9 = ['5/6 − 1/6 = 4/6', '1 − 3/5 = 2/5', '3/4 − 1/2 = 2/2', '9/10 − 1/5 = 7/10']
assert [Fr(5, 6) - Fr(1, 6) == Fr(4, 6), 1 - Fr(3, 5) == Fr(2, 5), Fr(3, 4) - Fr(1, 2) == Fr(2, 2), Fr(9, 10) - Fr(1, 5) == Fr(7, 10)] == [True, True, False, True]
ways9 = [f'{n}/8 − 1/{d} = 3/8' for d in range(1, 100) for n in range(1, 100) if Fr(n, 8) - Fr(1, d) == Fr(3, 8)]
assert ways9 == ['11/8 − 1/1 = 3/8', '7/8 − 1/2 = 3/8', '5/8 − 1/4 = 3/8', '4/8 − 1/8 = 3/8']
u9 = {'unit': 'stage15-unit09', 'title': 'Addition and Subtraction (2)', 'minutes': 40, 'calculator': False, 'sections': [
    {'k': 'A', 'title': 'Adding fractions', 'code': '5Nf.04', 'qs': [
        Q(1, 'Work out. Write each answer in its simplest form.', P('a', '2/7 + 3/7', '=', 1), P('b', '4/11 + 5/11', '=', 1), P('c', '3/10 + 3/10', '=', 1)),
        Q(2, 'Work out. Show your working.', P('a', '1/2 + 3/10', '=', 2, lines=2), P('b', '2/3 + 2/9', '=', 2, lines=2)),
        Q(3, 'Write the missing number in each box.', P('a', '4/9 + ☐/9 = 1', '☐ =', 1), P('b', '1/4 + ☐/12 = 7/12', '☐ =', 1)),
        Q(4, 'Work out 5/8 + 7/8\nGive your answer as a mixed number in its simplest form.', P(None, None, 'Answer:', 2, lines=2)),
        Q(5, 'A recipe uses 2/5 of a litre of milk and 3/10 of a litre of water.\nHow much liquid is this altogether? Show your working.', P(None, None, 'Answer:', 2, unit='litre', lines=2)),
        Q(6, 'Ben says, "1/3 + 1/6 = 2/9"', P('a', 'Explain the mistake Ben has made.', None, 1, lines=2), P('b', 'Work out the correct answer to 1/3 + 1/6', 'Answer:', 1, lines=1)),
        H(7, 'Here are four fraction cards.\n1/2, 1/4, 3/8, 1/8\nThree of the cards add to make exactly 1. Which three? Show your working.', P(None, None, 'Answer:', 2, lines=3)),
    ]},
    {'k': 'B', 'title': 'Subtracting fractions', 'code': '5Nf.05', 'qs': [
        Q(8, 'Work out. Write each answer in its simplest form.', P('a', '6/7 − 2/7', '=', 1), P('b', '9/10 − 3/10', '=', 1), P('c', '1 − 4/11', '=', 1)),
        Q(9, 'Work out. Show your working.', P('a', '3/4 − 3/8', '=', 2, lines=2), P('b', '11/12 − 2/3', '=', 2, lines=2)),
        Q(10, 'Write the missing number in each box.', P('a', '7/9 − ☐/9 = 2/9', '☐ =', 1), P('b', '☐/10 − 1/5 = 3/10', '☐ =', 1)),
        Q(11, 'A water tank is 5/6 full. Hoa uses 1/3 of a tank of water for the garden.\nWhat fraction of the tank is full now? Show your working.', P(None, None, 'Answer:', 2, lines=2)),
        Q(12, TF, P(tf=tf9, m=2)),
        H(13, 'Yuki writes a subtraction. Each box holds one whole number.\n☐/8 − 1/☐ = 3/8\nFind two different ways to complete Yuki\'s subtraction.', P(None, None, ['First way:', 'Second way:'], 2, lines=2)),
    ]},
]}
k9 = {'1': {'a': {'a': '5/7'}, 'b': {'a': '9/11'}, 'c': {'a': '3/5', 'note': '6/10 = 3/5. The simplest form is needed'}},
      '2': {'a': {'a': '4/5', 'note': '1 mark for 5/10 + 3/10 or for 8/10. 1 mark for 4/5 (accept 8/10)'}, 'b': {'a': '8/9', 'note': '1 mark for 6/9 + 2/9. 1 mark for 8/9'}},
      '3': {'a': {'a': '5'}, 'b': {'a': '4', 'note': '1/4 = 3/12'}},
      '4': {'': {'a': '1 1/2', 'note': '1 mark for 12/8 or 1 4/8. 1 mark for 1 1/2'}},
      '5': {'': {'a': '7/10 litre', 'note': '1 mark for 4/10 + 3/10. 1 mark for 7/10'}},
      '6': {'a': {'a': 'Ben added the numerators and added the denominators. The denominators must be made the same first, and then only the numerators are added.'}, 'b': {'a': '1/2', 'note': '2/6 + 1/6 = 3/6. Accept 3/6'}},
      '7': {'': {'a': '1/2, 3/8 and 1/8', 'note': '1 mark for changing the cards to eighths (4/8, 2/8, 3/8, 1/8). 1 mark for the three cards: 4/8 + 3/8 + 1/8 = 8/8'}},
      '8': {'a': {'a': '4/7'}, 'b': {'a': '3/5', 'note': '6/10 = 3/5. The simplest form is needed'}, 'c': {'a': '7/11', 'note': '11/11 − 4/11'}},
      '9': {'a': {'a': '3/8', 'note': '1 mark for 6/8 − 3/8. 1 mark for 3/8'}, 'b': {'a': '1/4', 'note': '1 mark for 11/12 − 8/12. 1 mark for 3/12 or 1/4'}},
      '10': {'a': {'a': '5'}, 'b': {'a': '5', 'note': '1/5 = 2/10'}},
      '11': {'': {'a': '1/2', 'note': '1 mark for 5/6 − 2/6. 1 mark for 3/6 or 1/2'}},
      '12': {'': {'a': 'True, True, False, True', 'note': '2 marks for all four. 1 mark for three correct. 3/4 − 1/2 = 1/4'}},
      '13': {'': {'a': 'Any two of: ' + ';  '.join(ways9[1:]), 'note': '1 mark for each correct way. Also accept ' + ways9[0]}}}

ALL = [(u1, k1), (u2, k2), (u3, k3), (u4, k4), (u5, k5), (u6, k6), (u7, k7), (u8, k8), (u9, k9)]


def texts(o):   # every string a learner can read on the paper
    if isinstance(o, str): yield o
    elif isinstance(o, dict): yield from (t for v in o.values() for t in texts(v))
    elif isinstance(o, list): yield from (t for v in o for t in texts(v))


for paper, key in ALL:   # tests/e2e_eou.py E3: no key answer longer than 6 characters may be printed on the paper
    page = '\n'.join(texts(paper))
    for n, d in key.items():
        for l, k in d.items(): assert len(k['a']) <= 6 or k['a'] not in page, (paper['unit'], n, l, 'the answer is printed on the paper')

if __name__ == '__main__':
    write(ALL, marks=(26, 38), questions=(12, 16))
