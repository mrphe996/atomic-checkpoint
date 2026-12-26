#!/usr/bin/env python3
"""End of Unit Test papers: Cambridge Primary Maths Stage 6, Units 10-17 (Camday originals, see BRIEF.md + BRIEF-primary.md).
Writes web/content/eou/stage16-unit1N.json and .key.json. Every computable answer is asserted next to its unit."""
import json, math
from fractions import Fraction as Fr
from eoulib import P, Q, H, write


def K(a, note=None): return {'a': a, 'note': note} if note else {'a': a}


def paper(n, title, sections): return {'unit': f'stage16-unit{n:02d}', 'title': title, 'minutes': 40, 'calculator': False, 'sections': sections}


def sec(k, title, code, *qs): return {'k': k, 'title': title, 'code': code, 'qs': list(qs)}


def digsum(n): return sum(map(int, str(n)))


def neg(v): return str(v).replace('-', '−')


def co(p): return f'({neg(p[0])}, {neg(p[1])})'   # (−4, 2)


def tri(a, b, **k):   # triangle drawn to scale: angle a at the left of the base, angle b at the right
    r = 10 * math.sin(math.radians(b)) / math.sin(math.radians(180 - a - b))
    return {'kind': 'shape', 'pts': [[0, 0], [10, 0], [round(r * math.cos(math.radians(a)), 2), round(r * math.sin(math.radians(a)), 2)]], **k}


def grid(x, y, **k): return {'kind': 'coord', 'x': x, 'y': y, **k}


def named(**pts): return [{'x': p[0], 'y': p[1], 'l': l} for l, p in pts.items()]


def move(p, dx, dy): return (p[0] + dx, p[1] + dy)


def cw(p, c): return (c[0] + p[1] - c[1], c[1] - (p[0] - c[0]))   # 90° clockwise about c


def acw(p, c): return (c[0] - (p[1] - c[1]), c[1] + p[0] - c[0])   # 90° anticlockwise about c


assert cw((0, 1), (0, 0)) == (1, 0) and acw((1, 0), (0, 0)) == (0, 1) and cw(acw((3, -2), (1, 4)), (1, 4)) == (3, -2)

TF2 = '2 marks for all four; 1 mark for three correct'
ANS, BOX, GREY = 'Answer:', '☐ =', '#7C8794'

# ---------------- Unit 10 Multiplication and Division (1) ----------------
assert 2763 * 4 == 11052 and 6209 * 8 == 49672 and 518 * 30 == 15540 and 5000 * 20 == 100000
assert [40 * 300, 40 * 20, 40 * 6, 7 * 300, 7 * 20, 7 * 6] == [12000, 800, 240, 2100, 140, 42] and 12000 + 800 + 240 + 2100 + 140 + 42 == 326 * 47 == 15322
assert 1365 * 14 == 19110 and 24 * 144 == 3456 and 3500 - 3456 == 44
assert 936 // 4 == 234 and 936 % 4 == 0 and 595 // 7 == 85 and 595 % 7 == 0 and divmod(884, 26) == (34, 0) and divmod(317, 8) == (39, 5)
assert divmod(185, 14) == (13, 3) and 800 // 20 == 40 and divmod(952, 8) == (119, 0) and divmod(119, 7) == (17, 0)
assert [n % d == 0 for n, d in ((4518, 9), (2734, 4), (7305, 6), (5172, 3))] == [True, False, False, True]
RING6 = [252, 314, 471, 738, 906]
assert [n for n in RING6 if n % 6 == 0] == [252, 738, 906]
assert [d for d in range(10) if (580 + d) % 9 == 0] == [5] and 585 % 6 != 0 and 585 % 2 == 1
assert next(n for n in range(1000, 10000) if n % 9 == 0) == 1008 and [n for n in range(641, 655) if n % 15 == 0] == [645]
assert digsum(462) == 12 and 462 % 3 == 0 and 462 % 6 == 0 and 462 % 9 != 0
u10 = paper(10, 'Multiplication and Division (1)', [
    sec('A', 'Multiplication', '6Nc.04',
        Q(1, 'Work out.', P('a', '2763 × 4', '=', lines=2), P('b', '6209 × 8', '=', lines=2), P('c', '518 × 30', '=', lines=2)),
        Q(2, 'Which is the best estimate for 4879 × 21?', P(ring=['1000', '10 000', '100 000', '1 000 000'], m=1)),
        Q(3, 'Complete the grid. Use it to work out 326 × 47.', P(None, None, '326 × 47 =', 2),
          fig={'kind': 'areamodel', 'side': ['40', '7'], 'top': ['300', '20', '6'], 'cells': [['', '', ''], ['', '', '']]}),
        Q(4, 'A factory packs 1365 bottles each day.\nHow many bottles does it pack in 14 days? Show your working.', P(None, None, ANS, 2, lines=3, unit='bottles')),
        H(5, 'Lan’s school has 3500 pupils. The school orders 24 boxes of exercise books. Each box holds 144 books.\nIs there a book for every pupil? Show how you know.',
          P(None, None, None, 3, lines=4))),
    sec('B', 'Division', '6Nc.05',
        Q(6, 'Work out.', P('a', '936 ÷ 4', '=', lines=2), P('b', '595 ÷ 7', '=', lines=2)),
        Q(7, 'Work out 884 ÷ 26. Show your working.', P(None, None, ANS, 2, lines=3)),
        Q(8, 'Here is a division.\n317 ÷ 8', P('a', 'Work out the division. Write your answer with a remainder.', ANS, lines=2),
          P('b', 'Write your answer to part (a) as a mixed number.', ANS)),
        Q(9, 'There are 185 children at a camp.', P('a', 'A minibus holds 14 children. How many minibuses are needed to carry all the children?', ANS, lines=2),
          P('b', 'The children sit at tables of 14. How many tables are completely full?', ANS)),
        Q(10, 'Which is the best estimate for 812 ÷ 19?', P(ring=['4', '40', '400', '4000'], m=1)),
        H(11, 'Every seat is sold for a school show. Each ticket costs $8. The school collects $952.\nThe seats are in 7 equal rows. How many seats are in each row? Show your working.',
          P(None, None, ANS, 3, lines=4, unit='seats'))),
    sec('C', 'Tests of divisibility', '6Nc.06',
        Q(12, 'Put a tick in the correct box for each statement.', P(tf=['4518 is divisible by 9.', '2734 is divisible by 4.', '7305 is divisible by 6.', '5172 is divisible by 3.'], m=2)),
        Q(13, 'Which of these numbers are divisible by 6?', P(ring=[str(n) for n in RING6], ringAll=True, m=2)),
        Q(14, 'The number 58☐ is divisible by 9.', P('a', 'Write the missing digit.', BOX), P('b', 'Is your number also divisible by 6? Explain how you know.', None, 1, lines=2)),
        Q(15, 'Write down', P('a', 'the smallest 4-digit number that is divisible by 9', ANS), P('b', 'a number between 640 and 655 that is divisible by 3 and by 5', ANS)),
        H(16, 'Mai has 462 stickers. She wants to share them equally between some albums, with no stickers left over.\nShe can use 3 albums, 6 albums or 9 albums. Which of these work? Use divisibility tests to explain.',
          P(None, None, None, 3, lines=4))),
])
k10 = {'1': {'a': K('11 052'), 'b': K('49 672'), 'c': K('15 540', '518 × 3 = 1554, then × 10')},
       '2': {'': K('Ringed: 100 000', '5000 × 20')},
       '3': {'': K('15 322', 'Grid: 12 000, 800, 240 / 2100, 140, 42. 1 mark for at least five correct cells; 1 mark for 15 322')},
       '4': {'': K('19 110', '1365 × 10 = 13 650 and 1365 × 4 = 5460. 1 mark for a correct method with one slip; 2 marks for 19 110')},
       '5': {'': K('No. There are 3456 books, 44 too few.', '1 mark for 24 × 144; 1 mark for 3456; 1 mark for “No” with 44 short or 3456 < 3500')},
       '6': {'a': K('234'), 'b': K('85')},
       '7': {'': K('34', '26 × 30 = 780, 884 − 780 = 104 = 26 × 4. 1 mark for a correct method; 1 mark for 34')},
       '8': {'a': K('39 r 5'), 'b': K('39 5/8', 'follow through from part (a)')},
       '9': {'a': K('14', '185 ÷ 14 = 13 r 3, so round up'), 'b': K('13', 'round down: the 3 children left do not fill a table')},
       '10': {'': K('Ringed: 40', '800 ÷ 20')},
       '11': {'': K('17', '952 ÷ 8 = 119 tickets, 119 ÷ 7 = 17. 1 mark for 952 ÷ 8; 1 mark for 119; 1 mark for 17')},
       '12': {'': K('True, False, False, True', TF2 + '. Digit sums 18 and 15; 34 is not a multiple of 4; 7305 is odd')},
       '13': {'': K('Ringed: 252, 738, 906', '2 marks for all three and no others; 1 mark for two correct and no more than one wrong')},
       '14': {'a': K('5', '5 + 8 + 5 = 18'), 'b': K('No', '585 is odd, so it is not divisible by 2 (it must be divisible by 2 and by 3)')},
       '15': {'a': K('1008', '1 + 0 + 0 + 8 = 9'), 'b': K('645', 'ends in 5 and 6 + 4 + 5 = 15')},
       '16': {'': K('3 albums and 6 albums work. 9 albums do not.', '1 mark for the digit sum 12; 1 mark for 3 and 6 (12 is a multiple of 3 and 462 is even); 1 mark for not 9 because 12 is not a multiple of 9')}}

# ---------------- Unit 11 3D Shapes ----------------
FEV = {'cuboid': (6, 12, 8), 'pentagonal prism': (7, 15, 10), 'hexagonal pyramid': (7, 12, 7)}
prism = lambda n: (n + 2, 3 * n, 2 * n); pyramid = lambda n: (n + 1, 2 * n, n + 1)   # faces, edges, vertices for an n-sided base
assert FEV == {'cuboid': prism(4), 'pentagonal prism': prism(5), 'hexagonal pyramid': pyramid(6)} and all(f + v - e == 2 for f, e, v in FEV.values())
assert prism(6)[2] == 12 and prism(3) == (5, 9, 6) and pyramid(3)[0] == 4 and pyramid(4) == (5, 8, 5) and prism(4)[1] == 12
NET = {'A': (1, 0), 'B': (0, 1), 'C': (1, 1), 'D': (2, 1), 'E': (1, 2), 'F': (1, 3)}   # cross net: faces two squares apart in a straight strip are opposite
assert NET['E'][1] - NET['A'][1] == 2 and NET['F'][1] - NET['C'][1] == 2 and NET['D'][0] - NET['B'][0] == 2
assert 4 * (9 + 5 + 4) == 72 and prism(8) == (10, 24, 16) and 24 // 3 == 8
assert 3400 / 1000 == 3.4 and 0.75 * 1000 == 750 and 2 * 1000 + 50 == 2050 and sorted([1200, 950, 1030, 1250]) == [950, 1030, 1200, 1250]
assert 7 * 3 == 21 and 7 * 3 * 4 == 84 and 1500 - 3 * 350 == 450 and 5 * 2 * 3 == 30 and 48 // (4 * 4) == 3 and 42 // (3 * 2) == 7
assert 60 // 15 == 4 and next(n for n in range(1, 20) if 15 * n > 100) == 7 and 7 - 4 == 3 and 15 * 7 == 105
u11 = paper(11, '3D Shapes', [
    sec('A', 'Shapes and nets', '6Gg.05',
        Q(1, 'Complete the table.', P(None, None, None, 3, table={'head': ['3D shape', 'Faces', 'Edges', 'Vertices'], 'rows': [[s, '', '', ''] for s in FEV]})),
        Q(2, 'Here is a 3D shape.', P('a', 'Write the name of this shape.', ANS), P('b', 'How many vertices does it have?', ANS), fig={'kind': 'solid3', 'shape': 'prism', 'n': 6}),
        Q(3, 'Write the name of each 3D shape.', P('a', 'I have 6 vertices and 9 edges. Two of my faces are triangles.', ANS), P('b', 'I have 4 faces. Every face is a triangle.', ANS)),
        Q(4, 'Hoa cuts out 1 square and 4 identical triangles. She joins them to make a net.\nWhich 3D shape can she make?',
          P(ring=['cube', 'triangular prism', 'square-based pyramid', 'triangular-based pyramid'], m=1)),
        Q(5, 'Here is the net of a cube. The net is folded to make the cube.', P('a', 'Which face is opposite face A?', 'Face'), P('b', 'Which face is opposite face C?', 'Face'),
          fig={'kind': 'cells', 'cells': [[c, r, '#DCE8FB', l] for l, (c, r) in NET.items()], 'cols': 3, 'rows': 4}),
        Q(6, 'Put a tick in the correct box for each statement.', P(tf=['A cube and a cuboid have the same number of edges.', 'Every pyramid has a square base.',
                                                                    'A prism has two identical end faces.', 'The faces of a triangular prism are all triangles.'], m=2)),
        Q(7, 'Sofia makes the frame of a cuboid from straws. The cuboid is 9 cm long, 5 cm wide and 4 cm tall.\nWhat is the total length of straw she needs? Show your working.',
          P(None, None, ANS, 2, lines=2, unit='cm'), fig={'kind': 'solid', 'solid': 'cuboid', 'labels': {'a': '9 cm', 'b': '5 cm', 'c': '4 cm'}}),
        H(8, 'A prism has 24 edges altogether.\nHow many faces does the prism have? Explain how you know.', P(None, None, ANS, 3, lines=3, unit='faces'))),
    sec('B', 'Capacity and volume', '6Gg.06',
        Q(9, 'Write the missing number.', P('a', '3400 ml = ☐ litres', BOX), P('b', '0.75 litres = ☐ ml', BOX), P('c', '2 litres 50 ml = ☐ ml', BOX)),
        Q(10, 'Write these amounts in order of size. Start with the smallest.\n1.2 litres      950 ml      1 litre 30 ml      1250 ml', P(None, None, None, 1, lines=1)),
        Q(11, 'Which is the most likely capacity of a bucket?', P(ring=['10 ml', '100 ml', '10 litres', '1000 litres'], m=1)),
        Q(12, 'This cuboid is made of 1 cm cubes. It is 7 cubes long, 3 cubes wide and 4 cubes high.', P('a', 'How many cubes are in the bottom layer?', ANS),
          P('b', 'What is the volume of the cuboid?', ANS, unit='cm³'), fig={'kind': 'solid', 'solid': 'cuboid', 'labels': {'a': '7 cm', 'b': '3 cm', 'c': '4 cm'}}),
        Q(13, 'Put a tick in the correct box for each statement.', P(tf=['Capacity is how much a container can hold.', 'A 2 litre bottle that is half full has a capacity of 1 litre.',
                                                                     'Volume can be measured in cm³.', '1000 cm³ of water fills a 1 litre jug.'], m=2)),
        Q(14, 'A jug holds 1.5 litres of juice. Hoa pours out 3 glasses. Each glass holds 350 ml.\nHow much juice is left in the jug? Show your working.', P(None, None, ANS, 2, lines=2, unit='ml')),
        Q(15, 'Each cuboid is made of 1 cm cubes. Complete the table.',
          P(None, None, None, 3, table={'head': ['Length (cm)', 'Width (cm)', 'Height (cm)', 'Volume (cm³)'], 'rows': [['5', '2', '3', ''], ['4', '4', '', '48'], ['', '3', '2', '42']]})),
        H(16, 'A cuboid is made of 1 cm cubes. Its bottom layer has 15 cubes. Its volume is 60 cm³.\nDung adds more layers of 15 cubes on top. He stops when the volume is more than 100 cm³.\n'
              'What is the smallest number of layers he adds? Show your working.', P(None, None, ANS, 3, lines=3, unit='layers'))),
])
k11 = {'1': {'': K('cuboid: 6, 12, 8. pentagonal prism: 7, 15, 10. hexagonal pyramid: 7, 12, 7', '1 mark for each correct row')},
       '2': {'a': K('Hexagonal prism'), 'b': K('12', '6 at each end')},
       '3': {'a': K('Triangular prism'), 'b': K('Triangular-based pyramid', 'accept tetrahedron')},
       '4': {'': K('Ringed: square-based pyramid')},
       '5': {'a': K('E'), 'b': K('F')},
       '6': {'': K('True, False, True, False', TF2 + '. Both have 12 edges; a triangular prism has 2 triangles and 3 rectangles')},
       '7': {'': K('72', '4 × 9 + 4 × 5 + 4 × 4 = 36 + 20 + 16. 1 mark for 4 of each length (or 12 edges used correctly); 1 mark for 72')},
       '8': {'': K('10', 'Each end has 24 ÷ 3 = 8 edges, so the ends are octagons: 8 rectangles + 2 ends. 1 mark for 24 ÷ 3 = 8 (or an 8-sided end face); 1 mark for 8 + 2; 1 mark for 10')},
       '9': {'a': K('3.4'), 'b': K('750'), 'c': K('2050')},
       '10': {'': K('950 ml, 1 litre 30 ml, 1.2 litres, 1250 ml', '950, 1030, 1200, 1250 ml')},
       '11': {'': K('Ringed: 10 litres')},
       '12': {'a': K('21', '7 × 3'), 'b': K('84', '4 layers of 21')},
       '13': {'': K('True, False, True, True', TF2 + '. The capacity of the bottle is still 2 litres')},
       '14': {'': K('450', '3 × 350 = 1050 and 1500 − 1050. 1 mark for 1050 or 1500 seen; 1 mark for 450')},
       '15': {'': K('30 cm³; 3 cm; 7 cm', '1 mark for each. 48 ÷ 16 = 3 and 42 ÷ 6 = 7')},
       '16': {'': K('3', '60 ÷ 15 = 4 layers now. 7 layers = 105 cm³ (6 layers = 90). 1 mark for 4 layers; 1 mark for 7 layers or 105; 1 mark for 3')}}

# ---------------- Unit 12 Ratio and Proportion ----------------
def simp(*r): g = math.gcd(*r); return tuple(x // g for x in r)


assert simp(4, 6) == (2, 3) and Fr(4, 10) == Fr(2, 5) and simp(12, 20) == (3, 5) and simp(35, 14) == (5, 2) and simp(24, 36, 12) == (2, 3, 1)
assert Fr(2, 7) == Fr(10, 35) and Fr(4, 9) == Fr(16, 36)
RING68 = [(3, 4), (12, 14), (9, 12), (8, 6), (30, 40)]
assert [r for r in RING68 if r[0] * 8 == r[1] * 6] == [(3, 4), (9, 12), (30, 40)]
assert Fr(1, 1 + 3) == Fr(1, 4) != Fr(1, 3) and simp(5, 15) == (1, 3) and 10 % 4 != 0
assert 28 // 7 * 4 == 16 and 16 + 28 == 44 and 40 // 8 == 5 and (3 * 5, 5 * 5) == (15, 25)
assert (30 // 5 * 2, 30 // 5 * 3) == (12, 18) and simp(12 + 6, 18) == (1, 1)
assert 150 * 2 == 300 and 240 // 2 == 120 and 6 // 2 * 6 == 18 and Fr('4.50') / 5 == Fr('0.90') and 8 * Fr('0.90') == Fr('7.20')
assert 30 // 2 == 15 and [15 * 5, 15 * 8, 180 // 15] == [75, 120, 12] and 7 * 5 == 35 and 20 // 5 == 4
assert Fr(6, 4) == Fr('1.50') and Fr('8.40') / 6 == Fr('1.40') and 400 // 5 * 30 == 2400 and Fr(45, 6) == Fr('7.5') and 7 * Fr('7.5') == Fr('52.5') < 60 <= 8 * Fr('7.5')
u12 = paper(12, 'Ratio and Proportion', [
    sec('A', 'Ratio', '6Nf.07',
        Q(1, 'Here are 10 squares. Some are grey and some are white.', P('a', 'Write the ratio of grey squares to white squares in its simplest form.', ANS),
          P('b', 'What fraction of the squares are grey?', ANS),
          fig={'kind': 'cells', 'cells': [[c, r, GREY if (c, r) in ((0, 0), (1, 0), (3, 0), (2, 1)) else '#FFFFFF'] for r in range(2) for c in range(5)], 'cols': 5, 'rows': 2}),
        Q(2, 'Write each ratio in its simplest form.', P('a', '12 : 20', '='), P('b', '35 : 14', '='), P('c', '24 : 36 : 12', '=')),
        Q(3, 'Write the missing number.', P('a', '2 : 7 = 10 : ☐', BOX), P('b', '4 : 9 = ☐ : 36', BOX)),
        Q(4, 'Which of these ratios are equivalent to 6 : 8?', P(ring=[f'{a} : {b}' for a, b in RING68], ringAll=True, m=2)),
        Q(5, 'In a bag, the ratio of red counters to blue counters is 1 : 3.\nPut a tick in the correct box for each statement.',
          P(tf=['There are more blue counters than red counters.', 'One third of the counters are red.', 'There could be 5 red counters and 15 blue counters.', 'There could be 10 counters altogether.'], m=2)),
        Q(6, 'On a farm, the ratio of ducks to hens is 4 : 7. There are 28 hens.', P('a', 'How many ducks are there?', ANS, lines=1), P('b', 'How many ducks and hens are there altogether?', ANS)),
        Q(7, 'Khoa and Emma share 40 stickers in the ratio 3 : 5.\nHow many stickers does each child get? Show your working.', P(None, None, ['Khoa:', 'Emma:'], 2, lines=2)),
        H(8, 'A club has 30 members. The ratio of boys to girls is 2 : 3.\nThen 6 more boys join the club.\nWrite the new ratio of boys to girls in its simplest form. Show your working.',
          P(None, None, ANS, 3, lines=3))),
    sec('B', 'Direct proportion', '6Nf.08',
        Q(9, 'Here is a recipe for 6 pancakes.', P('a', 'How much flour is needed for 12 pancakes?', ANS, unit='g'), P('b', 'How much milk is needed for 3 pancakes?', ANS, unit='ml'),
          P('c', 'Tam has 6 eggs and plenty of flour and milk. How many pancakes can he make?', ANS),
          table={'head': ['Ingredient', 'flour', 'milk', 'eggs'], 'rows': [['For 6 pancakes', '150 g', '240 ml', '2']]}),
        Q(10, '5 pens cost $4.50.', P('a', 'Find the cost of 1 pen.', ANS), P('b', 'Find the cost of 8 pens.', ANS)),
        Q(11, 'A machine fills bottles at a steady rate. Complete the table.', P(None, None, None, 3, table={'head': ['Time (minutes)', '2', '5', '8', ''], 'rows': [['Bottles filled', '30', '', '', '180']]})),
        Q(12, 'On a map, 1 cm stands for 5 km.', P('a', 'Two towns are 7 cm apart on the map. How far apart are they really?', ANS, unit='km'),
          P('b', 'A river is 20 km long. How long is it on the map?', ANS, unit='cm')),
        Q(13, 'Shop A sells 4 notebooks for $6. Shop B sells 6 of the same notebooks for $8.40.\nWhich shop is cheaper for one notebook? Show your working.', P(None, None, 'Shop', 2, lines=2)),
        Q(14, 'Nga walks at a steady speed. She walks 400 m in 5 minutes.\nHow far does she walk in 30 minutes?', P(None, None, ANS, 1, unit='m')),
        H(15, '6 tins of paint cover 45 m² of wall. Lan has 7 tins of the same paint. She wants to paint 60 m² of wall.\nDoes Lan have enough paint? Show how you know.',
          P(None, None, None, 3, lines=4))),
])
k12 = {'1': {'a': K('2 : 3', '4 : 6 simplified'), 'b': K('2/5', 'accept 4/10')},
       '2': {'a': K('3 : 5'), 'b': K('5 : 2'), 'c': K('2 : 3 : 1')},
       '3': {'a': K('35'), 'b': K('16')},
       '4': {'': K('Ringed: 3 : 4, 9 : 12, 30 : 40', '2 marks for all three and no others; 1 mark for two correct and no more than one wrong')},
       '5': {'': K('True, False, True, False', TF2 + '. One quarter are red; the total must be a multiple of 4')},
       '6': {'a': K('16', '28 ÷ 7 = 4 in one part, 4 × 4'), 'b': K('44')},
       '7': {'': K('Khoa 15, Emma 25', '40 ÷ 8 = 5 in one part. 1 mark for 8 parts or 5 seen; 1 mark for both answers')},
       '8': {'': K('1 : 1', '30 ÷ 5 = 6, so 12 boys and 18 girls; then 18 boys and 18 girls. 1 mark for 12 and 18; 1 mark for 18 : 18; 1 mark for 1 : 1')},
       '9': {'a': K('300'), 'b': K('120'), 'c': K('18', '3 times the recipe')},
       '10': {'a': K('$0.90', 'accept 90 cents'), 'b': K('$7.20')},
       '11': {'': K('75 bottles, 120 bottles, 12 minutes', '1 mark for each. 15 bottles each minute')},
       '12': {'a': K('35'), 'b': K('4')},
       '13': {'': K('Shop B', 'A: $6 ÷ 4 = $1.50. B: $8.40 ÷ 6 = $1.40. 1 mark for either price of one notebook; 1 mark for Shop B with both prices')},
       '14': {'': K('2400', '80 m each minute, or 6 × 400. Accept 2.4 km')},
       '15': {'': K('No. 7 tins cover only 52.5 m².', '45 ÷ 6 = 7.5 m² for one tin. 1 mark for 7.5; 1 mark for 52.5 (or 60 ÷ 7.5 = 8 tins needed); 1 mark for “No” with a correct comparison')}}

# ---------------- Unit 13 Angles ----------------
kind = lambda a: 'acute' if a < 90 else 'right' if a == 90 else 'obtuse' if a < 180 else 'reflex'
TYPES = [74, 168, 203, 90]
assert [kind(a) for a in TYPES] == ['acute', 'obtuse', 'reflex', 'right']
LINE = [67, 65, 48]; POINT = [110, 85, 90, 75]; HPT = [90, 126, 72, 72]
assert sum(LINE) == 180 and sum(POINT) == 360 and sum(HPT) == 360 and (360 - 90 - 126) // 2 == 72
assert 180 - 145 == 35 and kind(35) == 'acute' and 5 * 30 == 150 and 360 - 150 == 210 and 6 * 30 == 180 and 360 // 8 == 45 and 180 // 5 == 36
assert 180 - 62 - 71 == 47 and 180 - 90 - 37 == 53 and (180 - 76) // 2 == 52 and 180 - 2 * 35 == 110
TRIS = [(60, 60, 60), (90, 50, 50), (100, 45, 35), (80, 70, 20), (120, 40, 30)]
assert [t for t in TRIS if sum(t) == 180] == [(60, 60, 60), (100, 45, 35)]
assert 180 - 130 == 50 and 180 - 75 - 50 == 55 and 180 - 28 - 124 == 28 and (180 - 70) // 2 == 55 and 180 - 2 * 70 == 40
u13 = paper(13, 'Angles', [
    sec('A', 'Measuring and drawing angles', '6Gg.07',
        Q(1, 'Complete the table. Write acute, right, obtuse or reflex.', P(None, None, None, 2, table={'head': ['Angle', 'Type of angle'], 'rows': [[f'{a}°', ''] for a in TYPES]})),
        Q(2, 'The diagram shows three angles on a straight line.\nWork out the size of angle x. Show your working.', P(None, None, 'x =', 2, lines=2, unit='°'),
          fig={'kind': 'anglept', 'line': True, 'angles': LINE, 'labels': ['67°', 'x', '48°']}),
        Q(3, 'Four angles meet at a point.\nWork out the size of angle y. Show your working.', P(None, None, 'y =', 2, lines=2, unit='°'),
          fig={'kind': 'anglept', 'angles': POINT, 'labels': ['110°', '85°', '90°', 'y']}),
        Q(4, 'Which is the best estimate for the size of this angle?', P(ring=['50°', '90°', '130°', '170°'], m=1), fig={'kind': 'anglept', 'angles': [130], 'labels': [' ']}),
        Q(5, 'Hoa measures this angle with a protractor. She writes 145°.', P('a', 'Explain how you know Hoa is wrong without measuring.', None, 1, lines=2),
          P('b', 'Hoa read the wrong scale on the protractor. Write the correct size of the angle.', ANS, unit='°'), fig={'kind': 'anglept', 'angles': [35], 'labels': [' ']}),
        Q(6, 'The clock shows 5 o’clock.', P('a', 'What is the smaller angle between the two hands?', ANS, unit='°'), P('b', 'What is the reflex angle between the two hands?', ANS, unit='°'),
          P('c', 'At which o’clock time do the two hands make a straight line?', ANS), fig={'kind': 'clock', 'h': 5, 'm': 0}),
        Q(7, 'Work out the size of one angle.', P('a', '8 equal angles fit around a point.', ANS, unit='°'), P('b', '5 equal angles fit on a straight line.', ANS, unit='°')),
        H(8, 'Four angles meet at a point. Angle a is a right angle. Angle b is 126°. Angles c and d are equal.\nWork out the size of angle c. Show your working.',
          P(None, None, 'c =', 3, lines=3, unit='°'), fig={'kind': 'anglept', 'angles': HPT, 'labels': ['a', 'b', 'c', 'd']})),
    sec('B', 'Angles in a triangle', '6Gg.08',
        Q(9, 'Work out the missing angle in each triangle.', P('a', None, 'x =', 1, unit='°', fig=tri(62, 71, ang=['62°', '71°', 'x'])),
          P('b', None, 'y =', 1, unit='°', fig=tri(90, 37, ang=['', '37°', 'y'], right=[0]))),
        Q(10, 'These questions are about isosceles triangles.', P('a', 'Work out the size of angle m. Show your working.', 'm =', 2, lines=2, unit='°', fig=tri(52, 52, ang=['m', '', '76°'], ticks=[0, 1, 1])),
          P('b', 'Another isosceles triangle has two equal angles of 35°. Work out the third angle.', ANS, unit='°')),
        Q(11, 'Put a tick in the correct box for each statement.', P(tf=['A triangle can have two right angles.', 'An equilateral triangle has three angles of 60°.',
                                                                     'The angles of any triangle add up to 360°.', 'A right-angled triangle can also be isosceles.'], m=2)),
        Q(12, 'Which sets of angles could be the three angles of a triangle?', P(ring=['°, '.join(map(str, t)) + '°' for t in TRIS], ringAll=True, m=2)),
        Q(13, 'In the diagram, ABD is a straight line.', P('a', 'Work out the angle inside the triangle at B.', ANS, unit='°'), P('b', 'Work out the size of angle w.', 'w =', unit='°'),
          fig=tri(75, 50, ang=['75°', '', 'w'], v=['A', 'B', 'C'], ext={'side': [0, 1], 'v': 'D', 'ang': '130°'})),
        Q(14, 'A triangle has angles of 28° and 124°.', P('a', 'Work out the third angle.', ANS, unit='°'), P('b', 'What type of triangle is it? Explain how you know.', None, 1, lines=2)),
        H(15, 'An isosceles triangle has one angle of 70°.\nThere are two different triangles this could be. Write the other two angles for each triangle. Show your working.',
          P(None, None, ['Triangle 1:', 'Triangle 2:'], 3, lines=3))),
])
k13 = {'1': {'': K('acute, obtuse, reflex, right', '2 marks for all four; 1 mark for three correct')},
       '2': {'': K('65', '180 − 67 − 48. 1 mark for using 180; 1 mark for 65')},
       '3': {'': K('75', '360 − 110 − 85 − 90. 1 mark for using 360; 1 mark for 75')},
       '4': {'': K('Ringed: 130°')},
       '5': {'a': K('The angle is acute (less than 90°), but 145° is obtuse.'), 'b': K('35', '180 − 145')},
       '6': {'a': K('150', '5 × 30'), 'b': K('210', '360 − 150'), 'c': K('6 o’clock')},
       '7': {'a': K('45', '360 ÷ 8'), 'b': K('36', '180 ÷ 5')},
       '8': {'': K('72', '360 − 90 − 126 = 144, 144 ÷ 2. 1 mark for 360 − 90 − 126; 1 mark for 144; 1 mark for 72')},
       '9': {'a': K('47', '180 − 62 − 71'), 'b': K('53', '180 − 90 − 37')},
       '10': {'a': K('52', '180 − 76 = 104, 104 ÷ 2. 1 mark for 104; 1 mark for 52'), 'b': K('110', '180 − 35 − 35')},
       '11': {'': K('False, True, False, True', TF2)},
       '12': {'': K('Ringed: 60°, 60°, 60° and 100°, 45°, 35°', '1 mark for each; take off 1 mark for each wrong set ringed. The others add up to 190°, 170° and 190°')},
       '13': {'a': K('50', '180 − 130, angles on a straight line'), 'b': K('55', '180 − 75 − 50; follow through from part (a)')},
       '14': {'a': K('28'), 'b': K('Isosceles, because two of its angles are equal.', 'accept obtuse-angled, because one angle is greater than 90°')},
       '15': {'': K('55° and 55°; 70° and 40°', '70° is the angle between the equal sides: (180 − 70) ÷ 2 = 55. Or 70° is one of the two equal angles: 180 − 70 − 70 = 40. 1 mark for 55° and 55°; 1 mark for 70° and 40°; 1 mark for correct working for both')}}

# ---------------- Unit 14 Multiplication and Division (2) ----------------
D = Fr
assert D('0.7') * 6 == D('4.2') and D('3.4') * 7 == D('23.8') and D('2.15') * 4 == D('8.6') and 6 * 30 == 180 and D('4.6') * 23 == D('105.8') and 46 * 23 == 1058
assert 38 * 14 == 532 and D('3.8') * 14 == D('53.2') and D('0.38') * 14 == D('5.32')
assert 15 * D('0.85') == D('12.75') and 2 * D('6.25') == D('12.50') and D('12.75') - D('12.50') == D('0.25')
assert Fr(2, 9) * 4 == Fr(8, 9) and Fr(3, 8) * 6 == 2 + Fr(1, 4) and Fr(5, 6) * 3 == 2 + Fr(1, 2)
assert Fr(6, 7) / 3 == Fr(2, 7) and Fr(3, 4) / 5 == Fr(3, 20) and Fr(1, 6) / 4 == Fr(1, 24) and Fr(3, 4) * 5 == 3 + Fr(3, 4)
assert Fr(3, 7) * 2 == Fr(6, 7) != Fr(6, 14) and Fr(5, 8) / 5 == Fr(1, 8) and Fr(1, 3) / 4 < Fr(1, 3) and Fr(2, 5) * 5 == 2
assert Fr(3, 4) / 6 == Fr(1, 8) and Fr(1, 8) * 2 == Fr(1, 4)
assert D('8.4') / 4 == D('2.1') and D('7.35') / 5 == D('1.47') and D('0.96') / 8 == D('0.12') and D('31.2') / 13 == D('2.4') and 60 // 6 == 10
assert D('10.80') / 8 == D('1.35') and D('14.70') / 6 == D('2.45') and 4 * D('2.45') == D('9.80') and 10 - D('9.80') == D('0.20')
u14 = paper(14, 'Multiplication and Division (2)', [
    sec('A', 'Multiplying decimals', '6Nc.07',
        Q(1, 'Work out.', P('a', '0.7 × 6', '='), P('b', '3.4 × 7', '='), P('c', '2.15 × 4', '=')),
        Q(2, 'Which is the best estimate for 5.8 × 32?', P(ring=['18', '180', '1800', '18 000'], m=1)),
        Q(3, 'Work out 4.6 × 23. Show your working.', P(None, None, ANS, 2, lines=3)),
        Q(4, '38 × 14 = 532\nUse this fact to write down the answer to each calculation.', P('a', '3.8 × 14', '='), P('b', '0.38 × 14', '=')),
        H(5, 'Lan needs 15 bottles of water. One bottle costs $0.85. A pack of 8 bottles costs $6.25.\nLan can buy 15 single bottles or 2 packs. Which is cheaper, and by how much? Show your working.',
          P(None, None, None, 3, lines=4))),
    sec('B', 'Multiplying and dividing fractions', '6Nf.05',
        Q(6, 'Work out. Write each answer in its simplest form.', P('a', '2/9 × 4', '='), P('b', '3/8 × 6', '='), P('c', '5/6 × 3', '=')),
        Q(7, 'Work out.', P('a', '6/7 ÷ 3', '='), P('b', '3/4 ÷ 5', '='), P('c', '1/6 ÷ 4', '=')),
        Q(8, 'One lap of a park is 3/4 km. Vy runs 5 laps.\nHow far does Vy run? Write your answer as a mixed number.', P(None, None, ANS, 2, lines=2, unit='km')),
        Q(9, 'Put a tick in the correct box for each statement.', P(tf=['3/7 × 2 = 6/14', '5/8 ÷ 5 = 1/8', '1/3 ÷ 4 is smaller than 1/3', '2/5 × 5 = 2'], m=2)),
        H(10, 'Tam cuts 3/4 of a cake into 6 equal slices. He eats 2 of the slices.\nWhat fraction of the whole cake does Tam eat? Show your working.', P(None, None, ANS, 3, lines=3))),
    sec('C', 'Dividing decimals', '6Nc.08',
        Q(11, 'Work out.', P('a', '8.4 ÷ 4', '='), P('b', '7.35 ÷ 5', '='), P('c', '0.96 ÷ 8', '=')),
        Q(12, 'Work out 31.2 ÷ 13. Show your working.', P(None, None, ANS, 2, lines=3)),
        Q(13, 'Which is the best estimate for 59.4 ÷ 6?', P(ring=['0.1', '1', '10', '100'], m=1)),
        Q(14, 'A pack of 8 batteries costs $10.80.\nWhat is the cost of one battery? Show your working.', P(None, None, ANS, 2, lines=2)),
        H(15, 'Hoa pays $14.70 for 6 identical cups. Omar wants to buy 4 of the same cups. He has $10.\nDoes Omar have enough money? Show how you know.', P(None, None, None, 3, lines=4))),
])
k14 = {'1': {'a': K('4.2'), 'b': K('23.8'), 'c': K('8.6', 'accept 8.60')},
       '2': {'': K('Ringed: 180', '6 × 30')},
       '3': {'': K('105.8', '46 × 23 = 1058, then ÷ 10; or 4.6 × 20 = 92 and 4.6 × 3 = 13.8. 1 mark for a correct method; 1 mark for 105.8')},
       '4': {'a': K('53.2'), 'b': K('5.32')},
       '5': {'': K('2 packs are cheaper, by $0.25', '15 × $0.85 = $12.75 and 2 × $6.25 = $12.50. 1 mark for each total; 1 mark for the packs with 25 cents')},
       '6': {'a': K('8/9'), 'b': K('2 1/4', 'accept 9/4; 18/8 is not in its simplest form'), 'c': K('2 1/2', 'accept 5/2')},
       '7': {'a': K('2/7'), 'b': K('3/20'), 'c': K('1/24')},
       '8': {'': K('3 3/4', '3/4 × 5 = 15/4. 1 mark for 15/4; 1 mark for the mixed number')},
       '9': {'': K('False, True, True, True', TF2 + '. 3/7 × 2 = 6/7: only the numerator is multiplied')},
       '10': {'': K('1/4', '3/4 ÷ 6 = 3/24 = 1/8 for one slice, then 1/8 × 2. 1 mark for 3/4 ÷ 6; 1 mark for 1/8 (or 3/24); 1 mark for 1/4 (accept 2/8)')},
       '11': {'a': K('2.1'), 'b': K('1.47'), 'c': K('0.12')},
       '12': {'': K('2.4', '312 ÷ 13 = 24, then ÷ 10. 1 mark for a correct method; 1 mark for 2.4')},
       '13': {'': K('Ringed: 10', '60 ÷ 6')},
       '14': {'': K('$1.35', '1 mark for 10.80 ÷ 8; 1 mark for $1.35')},
       '15': {'': K('Yes. 4 cups cost $9.80.', '$14.70 ÷ 6 = $2.45 for one cup, 4 × $2.45 = $9.80. 1 mark for 2.45; 1 mark for 9.80; 1 mark for “Yes” with $9.80 < $10')}}

# ---------------- Unit 15 Data ----------------
TRAVEL = {'Walk': 9, 'Bike': 6, 'Bus': 12, 'Car': 5}
assert TRAVEL['Walk'] - TRAVEL['Car'] == 4 and sum(TRAVEL.values()) == 32
BOOKS = [1, 3, 5, 4, 2, 1]   # children who read 0, 1, … 5 books
assert BOOKS[3] == 4 and sum(BOOKS[4:]) == 3 and sum(BOOKS) == 16
assert 28 * 50 // 100 == 14 and [n * 100 // 20 for n in (10, 6, 4)] == [50, 30, 20]
PIE = {'Football 50%': 50, 'Basketball 25%': 25, 'Swimming 15%': 15, 'Tennis 10%': 10}
assert sum(PIE.values()) == 100 and Fr(50, 100) == Fr(1, 2) and 60 * 25 // 100 == 15 and 60 * 15 // 100 - 60 * 10 // 100 == 3
SEASON = {'Spring': 8, 'Summer': 16, 'Autumn': 6, 'Winter': 0}
assert 40 - sum(SEASON.values()) == 10 and 16 * 100 // 40 == 40
SCORES = [7, 12, 25, 18, 3, 21, 15, 9, 28, 14, 11, 22]
assert len(SCORES) == 12 and [sum(1 for s in SCORES if lo <= s <= lo + 9) for lo in (0, 10, 20)] == [3, 5, 4]
TIMES = {'0–10': 5, '10–20': 12, '20–30': 8, '30–40': 3}
assert TIMES['20–30'] + TIMES['30–40'] == 11
TEMP = [[8, 14], [10, 16], [12, 22], [14, 26], [16, 24], [18, 18]]
assert dict(map(tuple, TEMP))[12] == 22 and (16 + 22) // 2 == 19 and 26 - 18 == 8
ICE = [[20, 10], [22, 15], [24, 25], [26, 30], [26, 35], [28, 40], [30, 45], [32, 55]]
assert len(ICE) == 8 and [s for t, s in ICE if t == 28] == [40] and sum(1 for t, s in ICE if s > 30) == 4
BATH = [[0, 0], [4, 24], [10, 24], [16, 0]]
assert 10 - 4 == 6 and 24 // 4 == 6 > 24 // (16 - 10) == 4
u15 = paper(15, 'Data', [
    sec('A', 'Bar charts, dot plots, waffle diagrams and pie charts', '6Ss.01',
        Q(1, 'The bar chart shows how the children in Class 6B travel to school.', P('a', 'How many children travel by bus?', ANS), P('b', 'How many more children walk than travel by car?', ANS),
          P('c', 'How many children are in Class 6B?', ANS),
          fig={'kind': 'barchart', 'labels': list(TRAVEL), 'values': list(TRAVEL.values()), 'ymax': 14, 'step': 2, 'ylabel': 'Number of children'}),
        Q(2, 'The dot plot shows the number of books some children read last month.', P('a', 'How many children read 3 books?', ANS), P('b', 'How many children read more than 3 books?', ANS),
          P('c', 'How many children are shown on the dot plot?', ANS),
          fig={'kind': 'dotplot', 'labels': [str(i) for i in range(6)], 'counts': BOOKS, 'xlabel': 'Number of books read'}),
        Q(3, 'A school asks 50 children if they have a pet. The shaded part of the waffle diagram shows the children who have a pet.',
          P('a', 'What percentage of the children have a pet?', ANS, unit='%'), P('b', 'How many of the 50 children have a pet?', ANS), fig={'kind': 'waffle', 'n': 28}),
        Q(4, 'Lan asks 20 friends to choose a drink. She shows the results in a waffle diagram with 100 squares.\nComplete the table.',
          P(None, None, None, 2, table={'head': ['Drink', 'Number of friends', 'Squares to shade'], 'rows': [['juice', '10', ''], ['milk', '6', ''], ['water', '4', '']]})),
        Q(5, 'The pie chart shows the favourite sport of 60 children.', P('a', 'What fraction of the children chose football?', ANS), P('b', 'How many children chose basketball?', ANS),
          P('c', 'How many more children chose swimming than tennis?', ANS), fig={'kind': 'pie', 'labels': list(PIE), 'values': list(PIE.values())}),
        Q(6, 'Which chart is best for showing how a whole is split into parts?', P(ring=['line graph', 'pie chart', 'scatter graph', 'frequency diagram'], m=1)),
        H(7, 'The bar chart shows the favourite season of 40 children. Each child chose one season. The bar for winter is missing.',
          P('a', 'How many children chose winter? Show your working.', ANS, 2, lines=2), P('b', 'What percentage of the 40 children chose summer?', ANS, 1, unit='%'),
          fig={'kind': 'barchart', 'labels': list(SEASON), 'values': list(SEASON.values()), 'ymax': 18, 'step': 2, 'ylabel': 'Number of children'})),
    sec('B', 'Frequency diagrams, line graphs and scatter graphs', '6Ss.02',
        Q(8, 'Here are the scores of 12 children in a quiz.\n' + ', '.join(map(str, SCORES)) + '\nComplete the frequency table.',
          P(None, None, None, 2, table={'head': ['Score', '0–9', '10–19', '20–29'], 'rows': [['Number of children', '', '', '']]})),
        Q(9, 'The frequency diagram shows how long the children in a class take to travel to school.\n10–20 means 10 minutes or more, but less than 20 minutes.', P('a', 'How many children take between 10 and 20 minutes?', ANS),
          P('b', 'How many children take 20 minutes or more?', ANS), P('c', 'Can you tell how many children take exactly 15 minutes? Explain your answer.', None, 1, lines=2),
          fig={'kind': 'barchart', 'gap': False, 'labels': list(TIMES), 'values': list(TIMES.values()), 'ymax': 14, 'step': 2, 'xlabel': 'Time (minutes)', 'ylabel': 'Number of children'}),
        Q(10, 'The line graph shows the temperature in a garden during one day. The time is shown as the hour of the day, so 14 means 14:00.',
          P('a', 'What was the temperature at 12:00?', ANS, unit='°C'), P('b', 'Use the graph to estimate the temperature at 11:00.', ANS, unit='°C'),
          P('c', 'How many degrees did the temperature fall between 14:00 and 18:00?', ANS, unit='degrees'),
          fig={'kind': 'linegraph', 'x': {'min': 8, 'max': 18, 'step': 2, 'label': 'Time (hour of the day)'}, 'y': {'min': 10, 'max': 28, 'step': 2, 'label': 'Temperature (°C)'}, 'series': [{'pts': TEMP}]}),
        Q(11, 'The scatter graph shows the temperature and the number of ice creams a shop sold on 8 days.', P('a', 'On one day the temperature was 28 °C. How many ice creams were sold that day?', ANS),
          P('b', 'On how many days were more than 30 ice creams sold?', ANS), P('c', 'What does the graph show about the temperature and the number of ice creams sold?', None, 1, lines=2),
          fig={'kind': 'linegraph', 'x': {'min': 18, 'max': 34, 'step': 2, 'label': 'Temperature (°C)'}, 'y': {'min': 0, 'max': 60, 'step': 5, 'label': 'Ice creams sold'}, 'series': [{'line': False, 'pts': ICE}]}),
        Q(12, 'Aisha measures the height of a bean plant every week for 8 weeks.\nWhich graph is best to show how the height changes?', P(ring=['pie chart', 'line graph', 'waffle diagram', 'scatter graph'], m=1)),
        Q(13, 'Put a tick in the correct box for each statement.', P(tf=['A line graph is good for showing change over time.', 'The bars in a frequency diagram for measurements have gaps between them.',
                                                                     'The points on a scatter graph are joined with a line.', 'A flat part of a line graph shows no change.'], m=2)),
        H(14, 'The line graph shows the depth of water in a bath.', P('a', 'For how many minutes did the depth stay the same?', ANS, 1, unit='minutes'),
          P('b', 'Does the bath fill faster or empty faster? Explain how you know.', None, 2, lines=3),
          fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 16, 'step': 2, 'label': 'Time (minutes)'}, 'y': {'min': 0, 'max': 28, 'step': 4, 'label': 'Depth (cm)'}, 'series': [{'pts': BATH, 'dots': False}]})),
])
k15 = {'1': {'a': K('12'), 'b': K('4', '9 − 5'), 'c': K('32', '9 + 6 + 12 + 5')},
       '2': {'a': K('4'), 'b': K('3', '2 + 1'), 'c': K('16')},
       '3': {'a': K('28'), 'b': K('14', '28% of 50, or half of 28')},
       '4': {'': K('50, 30, 20', 'each friend is 5 squares. 2 marks for all three; 1 mark for two correct')},
       '5': {'a': K('1/2', 'accept 50/100'), 'b': K('15', '25% (one quarter) of 60'), 'c': K('3', '9 − 6, or 5% of 60')},
       '6': {'': K('Ringed: pie chart')},
       '7': {'a': K('10', '8 + 16 + 6 = 30, 40 − 30. 1 mark for 30; 1 mark for 10'), 'b': K('40', '16 out of 40')},
       '8': {'': K('3, 5, 4', '2 marks for all three; 1 mark for two correct')},
       '9': {'a': K('12'), 'b': K('11', '8 + 3'), 'c': K('No. The times are in groups, so the diagram does not show each child’s exact time.')},
       '10': {'a': K('22'), 'b': K('19', 'halfway between 16 and 22; accept 18 to 20'), 'c': K('8', '26 − 18')},
       '11': {'a': K('40'), 'b': K('4', '35, 40, 45 and 55'), 'c': K('On hotter days the shop sells more ice creams.', 'accept: as the temperature goes up, the number sold goes up')},
       '12': {'': K('Ringed: line graph')},
       '13': {'': K('True, False, False, True', TF2)},
       '14': {'a': K('6', 'from 4 minutes to 10 minutes'),
              'b': K('It fills faster.', 'It takes 4 minutes to fill 24 cm (6 cm each minute) but 6 minutes to empty (4 cm each minute); the line going up is steeper. 1 mark for “fills faster”; 1 mark for a reason')}}

# ---------------- Unit 16 The Laws of Arithmetic ----------------
assert [7 + 3 * 6, 30 - 12 // 4, (9 + 6) * 4, 48 // (10 - 4)] == [25, 27, 60, 8] and [6 * 5 - 4 * 3, 40 - (7 + 5) * 2, 36 // 4 + 3 * 7] == [18, 16, 30]
assert (4 + 6) * 5 == 50 != 4 + 6 * 5 and 24 // (8 - 2) == 4 != 24 // 8 - 2
assert [v for v in (3 * (7 - 2) + 1, (3 * 7 - 2) + 1, 3 * (7 - 2 + 1), 3 * 7 - (2 + 1), (3 * 7) - 2 + 1) if v == 16] == [16]   # only one place for the brackets
assert [8 + 2 * 5 == 50, (8 + 2) * 5 == 50, 20 - 6 - 4 == 20 - (6 - 4), 12 // 2 * 3 == 18] == [False, True, False, True]
COST = ['4 + 3 × 5', '4 × 3 + 5', '4 × (3 + 5)', '(4 + 3) × 5']
assert 4 * 3 + 5 == 17 and 17 not in [4 + 3 * 5, 4 * (3 + 5), (4 + 3) * 5]   # only one option gives the right total
assert (5 + 4) * 3 == 27 and 50 - 7 * 6 == 8 and 6 + 4 * 5 - 3 == 23 and (6 + 4) * 5 - 3 == 47
assert 5 * 37 * 2 == 370 and 25 * 13 * 4 == 1300 and 36 + 58 + 64 == 158 and 7 * 46 == 7 * 40 + 7 * 6 and 8 * 99 == 8 * 100 - 8 * 1 and 6 * 23 + 6 * 7 == 6 * 30
assert 6 * 198 == 6 * 200 - 6 * 2 == 1188 and 14 * 7 + 14 * 3 == 14 * 10 == 140
assert [9 - 4 == 4 - 9, 6 * 15 == 15 * 6, (20 / 10) / 2 == 20 / (10 / 2), (3 + 7) + 9 == 3 + (7 + 9)] == [False, True, False, True]
assert 8 * 27 + 8 * 73 == 8 * 100 == 800 and 24 * 15 == 360 and 24 * 16 == 360 + 24 == 384 and 23 * 15 == 360 - 15 == 345
u16 = paper(16, 'The Laws of Arithmetic', [
    sec('A', 'Order of operations', '6Ni.04',
        Q(1, 'Work out.', P('a', '7 + 3 × 6', '='), P('b', '30 − 12 ÷ 4', '='), P('c', '(9 + 6) × 4', '='), P('d', '48 ÷ (10 − 4)', '=')),
        Q(2, 'Work out.', P('a', '6 × 5 − 4 × 3', '='), P('b', '40 − (7 + 5) × 2', '='), P('c', '36 ÷ 4 + 3 × 7', '=')),
        Q(3, 'Put one pair of brackets in each calculation to make it correct.', P('a', '4 + 6 × 5 = 50', None, 1, lines=1), P('b', '24 ÷ 8 − 2 = 4', None, 1, lines=1),
          P('c', '3 × 7 − 2 + 1 = 16', None, 1, lines=1)),
        Q(4, 'Put a tick in the correct box for each statement.', P(tf=['8 + 2 × 5 = 50', '(8 + 2) × 5 = 50', '20 − 6 − 4 = 20 − (6 − 4)', '12 ÷ 2 × 3 = 18'], m=2)),
        Q(5, 'Thu buys 4 cakes at $3 each and one drink for $5.\nWhich calculation gives the total cost in dollars?', P(ring=COST, m=1)),
        Q(6, 'Write the missing number.', P('a', '(☐ + 4) × 3 = 27', BOX), P('b', '50 − ☐ × 6 = 8', BOX)),
        H(7, 'Leo works out 6 + 4 × 5 − 3. He writes the answer 47.', P('a', 'Explain the mistake Leo made.', None, 1, lines=2), P('b', 'Write the correct answer.', ANS, 1),
          P('c', 'Write 6 + 4 × 5 − 3 with one pair of brackets so that the answer is 47.', None, 1, lines=1))),
    sec('B', 'Using the laws of arithmetic', '6Ni.05',
        Q(8, 'Work out. Use the laws of arithmetic to make each calculation easier.', P('a', '5 × 37 × 2', '='), P('b', '25 × 13 × 4', '='), P('c', '36 + 58 + 64', '=')),
        Q(9, 'Write the missing number.', P('a', '7 × 46 = 7 × 40 + 7 × ☐', BOX), P('b', '8 × 99 = 8 × 100 − 8 × ☐', BOX), P('c', '6 × 23 + 6 × 7 = 6 × ☐', BOX)),
        Q(10, 'Use the distributive law.', P('a', 'Show how to work out 6 × 198 in an easy way.', '6 × 198 =', 2, lines=2), P('b', 'Work out 14 × 7 + 14 × 3.', ANS, 1)),
        Q(11, 'Which law does each number sentence show? Write commutative, associative or distributive.', P('a', '17 × 6 = 6 × 17', 'Law:'), P('b', '(8 + 5) + 15 = 8 + (5 + 15)', 'Law:'),
          P('c', '4 × (20 + 3) = 4 × 20 + 4 × 3', 'Law:')),
        Q(12, 'Put a tick in the correct box for each statement.', P(tf=['9 − 4 = 4 − 9', '6 × 15 = 15 × 6', '(20 ÷ 10) ÷ 2 = 20 ÷ (10 ÷ 2)', '(3 + 7) + 9 = 3 + (7 + 9)'], m=2)),
        Q(13, 'Tickets for a show cost $8 each. 27 tickets are sold in the morning and 73 tickets in the afternoon.\nShow a quick way to work out the total money from the tickets.',
          P(None, None, ANS, 2, lines=2)),
        H(14, 'Lan knows that 24 × 15 = 360.\nUse this fact. Do not do a long multiplication.', P('a', 'Work out 24 × 16.', '24 × 16 =', 1),
          P('b', 'Work out 23 × 15. Show how you used the fact.', '23 × 15 =', 2, lines=2))),
])
k16 = {'1': {'a': K('25'), 'b': K('27'), 'c': K('60'), 'd': K('8')},
       '2': {'a': K('18', '30 − 12'), 'b': K('16', '40 − 24'), 'c': K('30', '9 + 21')},
       '3': {'a': K('(4 + 6) × 5 = 50'), 'b': K('24 ÷ (8 − 2) = 4'), 'c': K('3 × (7 − 2) + 1 = 16')},
       '4': {'': K('False, True, False, True', TF2 + '. 8 + 2 × 5 = 18; 20 − 6 − 4 = 10 but 20 − (6 − 4) = 18')},
       '5': {'': K('Ringed: 4 × 3 + 5', '4 lots of $3, then add $5: $17')},
       '6': {'a': K('5', '27 ÷ 3 = 9, 9 − 4'), 'b': K('7', '50 − 8 = 42, 42 ÷ 6')},
       '7': {'a': K('He added first (6 + 4 = 10, then × 5). Multiplication must be done before addition and subtraction.'), 'b': K('23', '6 + 20 − 3'), 'c': K('(6 + 4) × 5 − 3')},
       '8': {'a': K('370', '5 × 2 = 10 first'), 'b': K('1300', '25 × 4 = 100 first'), 'c': K('158', '36 + 64 = 100 first')},
       '9': {'a': K('6'), 'b': K('1'), 'c': K('30')},
       '10': {'a': K('1188', '6 × 200 − 6 × 2 = 1200 − 12. 1 mark for 6 × 200 − 6 × 2 (or 6 × 100 + 6 × 90 + 6 × 8); 1 mark for 1188'), 'b': K('140', '14 × 10')},
       '11': {'a': K('Commutative law'), 'b': K('Associative law'), 'c': K('Distributive law')},
       '12': {'': K('False, True, False, True', TF2 + '. Subtraction and division do not follow these laws')},
       '13': {'': K('$800', '8 × 27 + 8 × 73 = 8 × (27 + 73) = 8 × 100. 1 mark for adding the tickets first (100); 1 mark for $800')},
       '14': {'a': K('384', '360 + 24'), 'b': K('345', '23 × 15 = 24 × 15 − 15 = 360 − 15. 1 mark for taking away one 15; 1 mark for 345')}}

# ---------------- Unit 17 Transformations ----------------
PTS = {'A': (3, 4), 'B': (-4, 3), 'C': (-2, -5), 'D': (5, -3)}
RECT = {'P': (-3, 1), 'Q': (2, 1), 'R': (2, -2)}; S = (RECT['P'][0], RECT['R'][1])
assert S == (-3, -2) and move((-5, 3), 7, -4) == (2, -1) and move((4, -2), -5, 3) == (-1, 1)
T1 = {'A': (1, 1), 'B': (4, 1), 'C': (1, 3)}; T1m = [move(p, -5, -4) for p in T1.values()]
assert T1m == [(-4, -3), (-1, -3), (-4, -1)]
SQ = [(-3, -1), (1, -1), (1, 3), (-3, 3)]   # A, B, C, D: side 4, C and D above AB
assert SQ[1][0] - SQ[0][0] == 4 == SQ[2][1] - SQ[1][1] and move(SQ[0], 3, 1) == (0, 0) and move(SQ[2], 3, 1) == (4, 4)
rx = lambda p: (p[0], -p[1]); ry = lambda p: (-p[0], p[1]); rd = lambda p: (p[1], p[0]); rv = lambda p, k: (2 * k - p[0], p[1])   # mirror lines: x-axis, y-axis, the diagonal y = x, the vertical line x = k
assert rx((3, -4)) == (3, 4) and ry((-6, 3)) == (6, 3)
T2 = {'P': (2, 1), 'Q': (5, 1), 'R': (2, 4)}; T2m = [ry(p) for p in T2.values()]
assert T2m == [(-2, 1), (-5, 1), (-2, 4)]
MA = [(5, 4), (3, 1), (5, 1)]; MB = [rv(p, 2) for p in MA]
assert MB == [(-1, 4), (1, 1), (-1, 1)] and MB != [rx(p) for p in MA] and MB != [ry(p) for p in MA]
KK, LL = (5, 2), (-3, 0); STAY = [(4, -4), (0, 3), (3, 3), (-3, 3)]
assert rd(KK) == (2, 5) and rd(LL) == (0, -3) and [p for p in STAY if rd(p) == p] == [(3, 3)]
T3 = {'A': (2, 2), 'B': (5, 2), 'C': (5, 4)}
assert (2 + -4) / 2 == -1 and rv(T3['A'], -1) == (-4, 2) and rv(T3['C'], -1) == (-7, 4)
R1 = {'A': (1, 2), 'B': (1, 5), 'C': (3, 2)}
assert cw(R1['A'], R1['A']) == R1['A'] and cw(R1['B'], R1['A']) == (4, 2) and cw(R1['C'], R1['A']) == (1, 0)
PP, CC = (2, 5), (2, 1)
assert acw(PP, CC) == (-2, 1) and cw(PP, CC) == (6, 1)
LA = [(1, 1), (3, 1), (3, 2), (2, 2), (2, 4), (1, 4)]   # an L shape: no symmetry, so each move is of one kind only
LB = [move(p, -3, -5) for p in LA]; LC = [ry(p) for p in LA]; LD = [cw(p, (1, 1)) for p in LA]
assert LB[0] == (-2, -4) and LC[1] == (-3, 1) and LD == [(1, 1), (1, -1), (2, -1), (2, 0), (4, 0), (4, 1)]
RC = [(0, 0), (4, 0), (4, 2), (0, 2)]
assert [acw(p, (0, 0)) for p in RC[1:3]] == [(0, 4), (-2, 4)] and acw(acw(RC[2], (0, 0)), (0, 0)) == (-4, -2)
u17 = paper(17, 'Transformations', [
    sec('A', 'Coordinates and translations', '6Gp.01',
        Q(1, 'Here is a coordinate grid.', P('a', 'Write the coordinates of point B.', ANS), P('b', 'Write the coordinates of point C.', ANS), P('c', f'Which point is at {co(PTS["D"])}?', ANS),
          fig=grid([-6, 6], [-6, 6], points=named(**PTS))),
        Q(2, 'P is the point (−3, 1), Q is (2, 1) and R is (2, −2).', P('a', 'Plot the points P, Q and R on the grid.', None, 1), P('b', 'PQRS is a rectangle. Write the coordinates of S.', ANS),
          fig=grid([-5, 5], [-4, 4])),
        Q(3, 'These questions are about translations.', P('a', 'Point T is at (−5, 3). It is translated 7 squares right and 4 squares down. Write its new coordinates.', ANS),
          P('b', 'A point moves from (4, −2) to (−1, 1). Describe the translation.', None, 1, lines=1)),
        Q(4, 'Triangle ABC is translated 5 squares left and 4 squares down.\nWrite the new coordinates of each vertex.', P(None, None, ['A moves to', 'B moves to', 'C moves to'], 2),
          fig=grid([-5, 5], [-4, 4], polys=[{'pts': list(T1.values())}], points=named(**T1))),
        H(5, 'ABCD is a square. A is the point (−3, −1) and B is the point (1, −1). C and D are above the line AB.', P('a', 'Write the coordinates of C and D.', ['C', 'D'], 1),
          P('b', 'The square is translated so that A moves to (0, 0). Write the new coordinates of C. Show your working.', ANS, 2, lines=2), fig=grid([-5, 5], [-3, 5]))),
    sec('B', 'Reflections', '6Gp.02',
        Q(6, 'Write the coordinates of each image.', P('a', 'The point (3, −4) is reflected in the x-axis.', ANS), P('b', 'The point (−6, 3) is reflected in the y-axis.', ANS)),
        Q(7, 'Triangle PQR is reflected in the y-axis.\nWrite the coordinates of the image of each vertex.', P(None, None, ['Image of P', 'Image of Q', 'Image of R'], 2),
          fig=grid([-6, 6], [-1, 5], polys=[{'pts': list(T2.values())}], points=named(**T2))),
        Q(8, 'Shape B is a reflection of shape A.\nWhich line is the mirror line?', P(ring=['the x-axis', 'the y-axis', 'the line x = 2', 'the line y = 2'], m=1),
          fig=grid([-3, 7], [-1, 5], polys=[{'pts': MA, 'l': 'A'}, {'pts': MB, 'l': 'B'}])),
        Q(9, 'The dashed line is a mirror line.', P('a', 'Write the coordinates of the image of K.', ANS), P('b', 'Write the coordinates of the image of L.', ANS),
          P('c', 'Which of these points does not move when it is reflected in this mirror line?', None, 1, ring=[co(p) for p in STAY]),
          fig=grid([-6, 6], [-6, 6], lines=[{'m': 1, 'c': 0, 'dash': True, 'label': 'mirror line'}], points=named(K=KK, L=LL))),
        H(10, 'Triangle ABC has vertices A(2, 2), B(5, 2) and C(5, 4). It is reflected in a vertical mirror line. The image of A is the point (−4, 2).',
          P('a', 'Where is the mirror line? Explain how you know.', None, 2, lines=2), P('b', 'Write the coordinates of the image of C.', ANS, 1), fig=grid([-8, 6], [-1, 5]))),
    sec('C', 'Rotations', '6Gp.03',
        Q(11, 'An arrow points north. Write the direction it points after each turn.', P('a', '90° clockwise', ANS), P('b', '90° anticlockwise', ANS)),
        Q(12, 'Triangle ABC is rotated 90° clockwise about vertex A.', P('a', 'Which vertex does not move?', ANS), P('b', 'Write the new coordinates of B.', ANS), P('c', 'Write the new coordinates of C.', ANS),
          fig=grid([-5, 5], [-2, 6], polys=[{'pts': list(R1.values())}], points=named(**R1))),
        Q(13, 'P is the point (2, 5). C is the point (2, 1).', P('a', 'P is rotated 90° anticlockwise about C. Write the new coordinates of P.', ANS),
          P('b', 'Instead, P is rotated 90° clockwise about C. Write the new coordinates of P.', ANS), fig=grid([-4, 8], [-1, 6], points=named(P=PP, C=CC))),
        Q(14, 'Shape A is moved to shapes B, C and D.\nWrite translation, reflection or rotation for each move.', P(None, None, ['A to B:', 'A to C:', 'A to D:'], 3),
          fig=grid([-5, 5], [-5, 5], polys=[{'pts': LA[5:] + LA[:5], 'l': 'A'}, {'pts': LB[5:] + LB[:5], 'l': 'B'}, {'pts': LC[4:] + LC[:4], 'l': 'C'}, {'pts': LD[5:] + LD[:5], 'l': 'D'}])),
        H(15, 'Rectangle ABCD has vertices A(0, 0), B(4, 0), C(4, 2) and D(0, 2). It is rotated 90° anticlockwise about A.', P('a', 'Write the new coordinates of B and C.', ['B moves to', 'C moves to'], 2),
          P('b', 'The new rectangle is rotated another 90° anticlockwise about A. Write the coordinates of C now.', ANS, 1), fig=grid([-5, 5], [-3, 5]))),
])
k17 = {'1': {'a': K(co(PTS['B'])), 'b': K(co(PTS['C'])), 'c': K('D')},
       '2': {'a': K('P, Q and R plotted', '1 mark for all three points in the correct places'), 'b': K(co(S))},
       '3': {'a': K(co((2, -1))), 'b': K('5 squares left and 3 squares up', 'both parts needed')},
       '4': {'': K(', '.join(map(co, T1m)), '2 marks for all three; 1 mark for two correct')},
       '5': {'a': K(f'C {co(SQ[2])}, D {co(SQ[3])}', 'the side AB is 4 squares long'), 'b': K(co((4, 4)), 'the translation is 3 right and 1 up. 1 mark for the translation; 1 mark for (4, 4). Follow through from C in part (a)')},
       '6': {'a': K(co((3, 4))), 'b': K(co((6, 3)))},
       '7': {'': K(', '.join(map(co, T2m)), '2 marks for all three; 1 mark for two correct')},
       '8': {'': K('Ringed: the line x = 2')},
       '9': {'a': K(co((2, 5))), 'b': K(co((0, -3))), 'c': K('Ringed: (3, 3)', 'it is on the mirror line')},
       '10': {'a': K('The vertical line through −1 on the x-axis (the line x = −1).', 'The mirror line is halfway between A and its image: A and its image are each 3 squares from it. 1 mark for the line; 1 mark for a reason'),
              'b': K(co((-7, 4)), 'C is 6 squares from the mirror line')},
       '11': {'a': K('east'), 'b': K('west')},
       '12': {'a': K('A'), 'b': K(co((4, 2))), 'c': K(co((1, 0)))},
       '13': {'a': K(co((-2, 1))), 'b': K(co((6, 1)))},
       '14': {'': K('B: translation. C: reflection. D: rotation.', '1 mark for each. B is 3 left and 5 down; C is a reflection in the y-axis; D is a 90° clockwise turn about the corner (1, 1)')},
       '15': {'a': K('B (0, 4), C (−2, 4)', '1 mark for each'), 'b': K(co((-4, -2)), 'a half turn altogether')}}


def strings(x):   # every piece of text a paper shows, pictures included
    if isinstance(x, str): yield x
    elif isinstance(x, dict): yield from (s for v in x.values() for s in strings(v))
    elif isinstance(x, list): yield from (s for v in x for s in strings(v))


PAPERS = [(u10, k10), (u11, k11), (u12, k12), (u13, k13), (u14, k14), (u15, k15), (u16, k16), (u17, k17)]
for p, k in PAPERS:   # the paper must not print a key answer (tests/e2e_eou.py E3)
    shown = list(strings(p['sections']))
    leak = [a['a'] for d in k.values() for a in d.values() if len(a['a']) > 6 and any(a['a'] in s for s in shown)]
    assert not leak, (p['unit'], leak)
write(PAPERS, marks=(26, 38), questions=(12, 16))
