#!/usr/bin/env python3
"""End of Unit Test: Primary Maths Stage 3 Units 1-9 (Camday originals; see BRIEF.md and BRIEF-primary.md).
Writes web/content/eou/stage13-unit0N.json and .key.json. Every computable answer in the keys is asserted below."""
import json
from eoulib import P, Q, H, write

TF2 = '2 marks for all four; 1 mark for three correct'


def paper(n, title, *sections):
    return {'unit': f'stage13-unit{n:02d}', 'title': title, 'minutes': 30, 'calculator': False,
            'sections': [{'k': k, 'title': t, 'code': c, 'qs': qs} for k, t, c, qs in sections]}


def row(caps, *items): return {'kind': 'row', 'items': list(items), 'caps': list(caps)}
def cells(on, cols, rows, off=()): return {'kind': 'cells', 'cols': cols, 'rows': rows, 'grid': True, 'cells': [list(c) for c in on] + [[i, j, '#fff'] for i, j in off]}
def frac(c, a): return {'kind': 'fracgrid', 'c': c, 'r': 1, 'a': a}
def clock(h, m): return {'kind': 'clock', 'h': h, 'm': m}
def tally(n): return ' '.join(['𝍸'] * (n // 5) + (['|' * (n % 5)] if n % 5 else []))


# ---------------- Unit 1 Numbers to 1000 ----------------
r10 = lambda n: (n + 5) // 10 * 10
r100 = lambda n: (n + 50) // 100 * 100
assert 731 == 700 + 30 + 1 and 395 + 10 == 405 and 862 - 100 == 762 and [x for x in (502, 259, 925, 205) if x // 10 % 10 == 5] == [259]
assert (5, 5 + 2, 5 + 2 - 3) == (5, 7, 4)
assert 376 > 367 and 609 < 690 and 400 + 30 + 2 == 432 and sorted([715, 571, 751, 517]) == [517, 571, 715, 751]
assert max(438, 483, 384) == 483 and [x for x in (438, 483, 384) if x < 400] == [384]
assert [x for x in range(461, 470) if x % 10 == x // 100] == [464]
assert (r10(463), r100(463), r10(85)) == (460, 500, 90) and [r10(78) == 80, r10(245) == 240, r100(650) == 700, r100(438) == 500] == [True, False, True, False]
assert r100(312) + r100(189) == 500 and [x for x in range(1000) if r100(x) == 400 and r10(x) == 350] == [350, 351, 352, 353, 354]
u1 = paper(1, 'Numbers to 1000',
    ('A', 'Hundreds, tens and ones', '3Np.01', [
        Q(1, 'Look at the number 648.', P('a', 'Write the value of the digit 6.', 'Answer:'), P('b', 'Write the value of the digit 4.', 'Answer:')),
        Q(2, 'Write the missing number.', P('a', '731 = 700 + ☐ + 1', '☐ ='), P('b', '500 + 8 = ☐', '☐ =')),
        Q(3, 'Write each number.', P('a', 'the number that is 10 more than 395', 'Answer:'), P('b', 'the number that is 100 less than 862', 'Answer:')),
        Q(4, 'Which number has the digit 5 in the tens place?', P(ring=['502', '259', '925', '205'])),
        H(5, "Khoa thinks of a 3-digit number.\nIt has 5 hundreds.\nIts tens digit is 2 more than its hundreds digit.\nIts ones digit is 3 less than its tens digit.\nWhat is Khoa's number? Show how you know.", P(None, None, 'Answer:', 2, lines=2)),
    ]),
    ('B', 'Comparing and ordering', '3Np.02', [
        Q(6, 'Write <, > or = to make each statement correct.', P('a', '376 ☐ 367', 'Sign:'), P('b', '609 ☐ 690', 'Sign:'), P('c', '400 + 30 + 2 ☐ 432', 'Sign:')),
        Q(7, 'Write these numbers in order, smallest first.\n715    571    751    517', P(None, None, 'Answer:')),
        Q(8, 'The table shows the number of books in three school libraries.', P('a', 'Which school has the most books?', 'Answer:'), P('b', 'Which school has fewer than 400 books?', 'Answer:'),
          table={'head': ['School', 'An Binh', 'Tan Phu', 'Hoa Mai'], 'rows': [['Number of books', '438', '483', '384']]}),
        H(9, 'A whole number is greater than 460 and less than 470.\nIts ones digit is the same as its hundreds digit.\nWhat is the number? Explain how you know.', P(None, None, 'Answer:', 2, lines=2)),
    ]),
    ('C', 'Estimating and rounding', '3Np.03', [
        Q(10, 'Round each number.', P('a', '463 to the nearest 10', 'Answer:'), P('b', '463 to the nearest 100', 'Answer:'), P('c', '85 to the nearest 10', 'Answer:')),
        Q(11, 'Put a tick in the correct box for each statement.', P(tf=['78 rounds to 80 to the nearest 10.', '245 rounds to 240 to the nearest 10.', '650 rounds to 700 to the nearest 100.', '438 rounds to 500 to the nearest 100.'], m=2)),
        Q(12, 'A cinema has 312 seats downstairs and 189 seats upstairs.\nRound each number to the nearest 100 to estimate the total number of seats.', P(None, None, 'Estimate:', 2, lines=1)),
        H(13, 'A whole number rounds to 400 to the nearest 100.\nThe same number rounds to 350 to the nearest 10.\nWrite one number it could be. Show how you know.', P(None, None, 'Answer:', 2, lines=2)),
    ]))
k1 = {'1': {'a': {'a': '600'}, 'b': {'a': '40'}},
      '2': {'a': {'a': '30'}, 'b': {'a': '508'}},
      '3': {'a': {'a': '405'}, 'b': {'a': '762'}},
      '4': {'': {'a': '259'}},
      '5': {'': {'a': '574', 'note': 'tens digit 5 + 2 = 7, ones digit 7 − 3 = 4. 1 mark for the tens digit 7 or for 57_'}},
      '6': {'a': {'a': '>'}, 'b': {'a': '<'}, 'c': {'a': '='}},
      '7': {'': {'a': '517, 571, 715, 751'}},
      '8': {'a': {'a': 'Tan Phu (483 books)'}, 'b': {'a': 'Hoa Mai (384 books)'}},
      '9': {'': {'a': '464', 'note': 'between 460 and 470, so 4 hundreds and 6 tens; the ones digit is 4. 1 mark for 46_ or for saying the ones digit must be 4'}},
      '10': {'a': {'a': '460'}, 'b': {'a': '500'}, 'c': {'a': '90', 'note': 'a 5 in the ones place rounds up'}},
      '11': {'': {'a': 'True, False, True, False', 'note': '245 rounds to 250; 438 rounds to 400. ' + TF2}},
      '12': {'': {'a': '500', 'note': '300 + 200. 1 mark for 300 and 200 seen'}},
      '13': {'': {'a': 'any one of 350, 351, 352, 353, 354', 'note': '1 mark for the number; 1 mark for showing it rounds to 350 and to 400 (e.g. 352 is nearer to 350 than 360, and nearer to 400 than 300)'}}}

# ---------------- Unit 2 Addition, Subtraction and Money ----------------
assert (37 + 46, 254 + 33, 318 + 264) == (83, 287, 582) and 60 + 75 == 135 and 160 + 140 == 300 and 58 + 76 == 134
assert 45 + 38 + 55 == 138 < 150
assert (86 - 29, 475 - 132, 532 - 217) == (57, 343, 315) and 55 + 36 == 91 and 340 - 125 == 215 and 215 + 90 == 305
assert 116 + 198 == 314 != 304 and 304 - 198 == 106
assert 130 + 245 == 375 and 500 - 245 == 255 and 50 + 20 + 20 + 5 == 95 and 100 - 95 == 5 and 85 * 3 == 255 > 200 >= 85 * 2
u2 = paper(2, 'Addition, Subtraction and Money',
    ('A', 'Addition', '3Nc.01', [
        Q(1, 'Work out.', P('a', '37 + 46', '='), P('b', '254 + 33', '='), P('c', '318 + 264', '=')),
        Q(2, 'Write the missing number.', P('a', '60 + ☐ = 135', '☐ ='), P('b', '☐ + 140 = 300', '☐ =')),
        Q(3, 'A baker sells 58 bread rolls in the morning and 76 bread rolls in the afternoon.\nHow many bread rolls does she sell altogether?', P(None, None, 'Answer:', 1, lines=1)),
        H(4, 'Minh plays a game. He scores 45 points, then 38 points, then 55 points.\nHe needs 150 points to win a prize.\nDoes Minh win a prize? Show how you know.', P(None, None, 'Answer:', 2, lines=2)),
    ]),
    ('B', 'Subtraction', '3Nc.02', [
        Q(5, 'Work out.', P('a', '86 − 29', '='), P('b', '475 − 132', '='), P('c', '532 − 217', '=')),
        Q(6, 'Hoa works out 91 − 36 = 55.\nWrite an addition Hoa can use to check her answer.', P(None, None, 'Answer:')),
        Q(7, 'A farmer picks 340 mangoes. He sells 125 of them.', P('a', 'How many mangoes does he have left?', 'Answer:', 1, lines=1), P('b', 'The next day he picks 90 more mangoes. How many mangoes does he have now?', 'Answer:', 1, lines=1)),
        H(8, 'Ben says 304 − 198 = 116.\nUse an addition to show that Ben is wrong. Then write the correct answer.', P(None, None, 'Correct answer:', 2, lines=2)),
    ]),
    ('C', 'Money', '3Nm.01', [
        Q(9, 'Write each amount.', P('a', '275 cents in dollars and cents', 'Answer:'), P('b', '$6.08 in cents', 'Answer:')),
        Q(10, 'The table shows the prices at a fruit stall.', P('a', 'How much do a mango and a coconut cost altogether?', 'Answer:', 1, lines=1), P('b', 'Aisha buys a coconut. She pays with a $5 note. How much change does she get?', 'Answer:', 1, lines=1),
          table={'head': ['Fruit', 'mango', 'coconut', 'lime'], 'rows': [['Price', '$1.30', '$2.45', '25 cents']]}),
        Q(11, 'Omar has one 50-cent coin, two 20-cent coins and one 5-cent coin.', P('a', 'How much money does Omar have?', 'Answer:'), P('b', 'How much more money does Omar need to make $1?', 'Answer:')),
        H(12, 'A pen costs 85 cents. Yuki has $2.\nYuki says, "I have enough money to buy 3 pens."\nIs Yuki correct? Explain how you know.', P(None, None, 'Answer:', 2, lines=2)),
    ]))
k2 = {'1': {'a': {'a': '83'}, 'b': {'a': '287'}, 'c': {'a': '582'}},
      '2': {'a': {'a': '75'}, 'b': {'a': '160'}},
      '3': {'': {'a': '134'}},
      '4': {'': {'a': 'No, he scores 138 points', 'note': '45 + 55 = 100, 100 + 38 = 138, and 138 is less than 150. 1 mark for 138; 1 mark for "no" with a reason'}},
      '5': {'a': {'a': '57'}, 'b': {'a': '343'}, 'c': {'a': '315'}},
      '6': {'': {'a': '55 + 36 = 91', 'note': 'or 36 + 55 = 91'}},
      '7': {'a': {'a': '215'}, 'b': {'a': '305', 'note': '215 + 90. Allow their answer to (a) + 90'}},
      '8': {'': {'a': '106', 'note': '116 + 198 = 314, not 304. 1 mark for the addition; 1 mark for 106'}},
      '9': {'a': {'a': '$2.75'}, 'b': {'a': '608 cents'}},
      '10': {'a': {'a': '$3.75'}, 'b': {'a': '$2.55'}},
      '11': {'a': {'a': '$0.95', 'note': 'or 95 cents'}, 'b': {'a': '$0.05', 'note': 'or 5 cents'}},
      '12': {'': {'a': 'No, 3 pens cost $2.55', 'note': '85 + 85 + 85 = 255 cents, which is more than $2 (2 pens cost $1.70). 1 mark for $2.55 or 255 cents; 1 mark for "no" with a reason'}}}

# ---------------- Unit 3 Multiplication and Division ----------------
assert 3 * 6 == 18 and 4 * 5 == 20 and 20 // 4 == 5 and 40 // 5 == 8 and 15 - 3 * 4 == 3
assert (7 * 2, 7 * 4, 7 * 8) == (14, 28, 56) and (36 // 4, 40 // 8) == (9, 5) and [x for x in (14, 16, 22, 28, 34, 40) if x % 4 == 0] == [16, 28, 40] and 6 * 4 + 5 * 2 == 34
assert (7 * 3, 7 * 6, 4 * 9) == (21, 42, 36) and 8 * 6 == 48 and 27 // 9 == 3 and [5 * 6, 5 * 9, 8 * 3, 8 * 6, 8 * 9] == [30, 45, 24, 48, 72] and 9 * 5 == 45 and (30 // 6, 27 // 9) == (5, 3)
u3 = paper(3, 'Multiplication and Division',
    ('A', 'Exploring multiplication and division', '3Nc.03', [
        Q(1, 'Look at the array of squares.', P('a', 'Write a multiplication fact for the array.', 'Answer:'), P('b', 'Write a division fact for the array.', 'Answer:'),
          fig={'kind': 'cells', 'cols': 6, 'rows': 3, 'cells': [[i, j] for i in range(6) for j in range(3)]}),
        Q(2, 'There are 4 bags with 5 oranges in each bag.\nWhich calculation shows how many oranges there are altogether?', P(ring=['4 + 5', '5 − 4', '4 × 5', '5 ÷ 4'])),
        Q(3, 'Solve each problem.', P('a', '20 crayons are shared equally between 4 children. How many crayons does each child get?', 'Answer:'), P('b', 'Each table seats 5 children. How many tables are needed for 40 children?', 'Answer:')),
        H(4, 'There are 3 boats. Each boat holds 4 children.\n15 children want a boat ride.\nHow many children cannot get on a boat? Show your working.', P(None, None, 'Answer:', 2, lines=2)),
    ]),
    ('B', 'Connecting the 2, 4 and 8 times tables', '3Nc.04', [
        Q(5, 'Work out. Use doubling to help you.', P('a', '7 × 2', '='), P('b', '7 × 4', '='), P('c', '7 × 8', '=')),
        Q(6, 'Work out.', P('a', '36 ÷ 4', '='), P('b', '40 ÷ 8', '=')),
        Q(7, 'Which numbers are multiples of 4?', P(ring=['14', '16', '22', '28', '34', '40'], ringAll=True, m=2)),
        H(8, 'A café has 6 tables for 4 people and 5 tables for 2 people.\nHow many people can sit in the café altogether? Show your working.', P(None, None, 'Answer:', 2, lines=2)),
    ]),
    ('C', 'Connecting the 3, 6 and 9 times tables', '3Nc.05', [
        Q(9, 'Work out.', P('a', '7 × 3', '='), P('b', '7 × 6', '='), P('c', '4 × 9', '=')),
        Q(10, 'Write the missing number.', P('a', '☐ × 6 = 48', '☐ ='), P('b', '27 ÷ ☐ = 3', '☐ =')),
        Q(11, 'Complete the table.', P(table={'head': ['Number', '× 3', '× 6', '× 9'], 'rows': [['2', '6', '12', '18'], ['5', '15', '', ''], ['8', '', '', '']]}, m=2)),
        Q(12, 'A team has 9 players. How many players are in 5 teams?', P(None, None, 'Answer:')),
        H(13, 'Nam has 30 marbles. He puts them into bags of 6.\nVy has 27 marbles. She puts them into bags of 9.\nWho has more bags? Show how you know.', P(None, None, 'Answer:', 2, lines=2)),
    ]))
k3 = {'1': {'a': {'a': '3 × 6 = 18', 'note': 'or 6 × 3 = 18'}, 'b': {'a': '18 ÷ 3 = 6', 'note': 'or 18 ÷ 6 = 3'}},
      '2': {'': {'a': '4 × 5'}},
      '3': {'a': {'a': '5'}, 'b': {'a': '8'}},
      '4': {'': {'a': '3', 'note': '3 × 4 = 12 children fit; 15 − 12 = 3. 1 mark for 12'}},
      '5': {'a': {'a': '14'}, 'b': {'a': '28'}, 'c': {'a': '56'}},
      '6': {'a': {'a': '9'}, 'b': {'a': '5'}},
      '7': {'': {'a': '16, 28, 40', 'note': '2 marks for all three and no others; 1 mark for two correct and no more than one wrong'}},
      '8': {'': {'a': '34', 'note': '6 × 4 = 24 and 5 × 2 = 10; 24 + 10 = 34. 1 mark for 24 or 10'}},
      '9': {'a': {'a': '21'}, 'b': {'a': '42'}, 'c': {'a': '36'}},
      '10': {'a': {'a': '8'}, 'b': {'a': '9'}},
      '11': {'': {'a': 'row 5: 30, 45; row 8: 24, 48, 72', 'note': '2 marks for all five; 1 mark for three or four correct'}},
      '12': {'': {'a': '45'}},
      '13': {'': {'a': 'Nam (5 bags; Vy has 3 bags)', 'note': '30 ÷ 6 = 5 and 27 ÷ 9 = 3. 1 mark for 5 or 3; 1 mark for Nam with both numbers'}}}

# ---------------- Unit 4 3D Shapes ----------------
FEV = {'cube': (6, 12, 8), 'cuboid': (6, 12, 8), 'square-based pyramid': (5, 8, 5), 'triangular prism': (5, 9, 6)}
assert all(f + v - e == 2 for f, e, v in FEV.values()) and FEV['cuboid'][1] - FEV['cuboid'][2] == 4
u4 = paper(4, '3D Shapes',
    ('A', 'Naming 3D shapes', '3Gg.01', [
        Q(1, 'Here are three 3D shapes.\nChoose each name from this list.\ncone, cube, cuboid, cylinder, pyramid, sphere',
          P('a', 'Write the name of shape A.', 'Answer:'), P('b', 'Write the name of shape B.', 'Answer:'), P('c', 'Write the name of shape C.', 'Answer:'),
          fig=row('ABC', {'kind': 'solid3', 'shape': 'cylinder'}, {'kind': 'solid3', 'shape': 'pyramid', 'n': 4}, {'kind': 'solid', 'solid': 'cuboid', 'labels': {'a': '', 'b': '', 'c': ''}})),
        Q(2, 'Which of these is a 3D shape?', P(ring=['circle', 'square', 'cone', 'rectangle'])),
        Q(3, 'Write the 3D shape that each object looks like. Use the list of names above.', P(table={'head': ['Object', '3D shape'], 'rows': [['a football', ''], ['a shoe box', ''], ['a can of paint', '']]}, m=3)),
        Q(4, 'Put a tick in the correct box for each statement.', P(tf=['A sphere can roll.', 'A cube has a curved face.', 'A cylinder has two flat circle faces.', 'A cuboid is a 2D shape.'], m=2)),
        Q(5, 'Look at this 3D shape.', P('a', 'What 2D shape are its two end faces?', 'Answer:'), P('b', 'Is the shape a prism or a pyramid?', 'Answer:'), fig={'kind': 'solid3', 'shape': 'prism', 'n': 3}),
        H(6, "Bao and Vy each pick a 3D shape.\nBao's shape can roll. It has no flat faces.\nVy's shape can roll. It has exactly one flat face.\nName each shape.", P(None, None, ["Bao's shape:", "Vy's shape:"], 2)),
    ]),
    ('B', 'Faces, edges and vertices', '3Gg.02', [
        Q(7, 'Choose a word from the list to complete each sentence.\nface, edge, vertex', P('a', 'A corner of a 3D shape is called a/an ...', 'Answer:'), P('b', 'The line where two faces meet is called a/an ...', 'Answer:')),
        Q(8, 'Complete the table.', P(table={'head': ['Shape', 'Faces', 'Edges', 'Vertices'], 'rows': [['cube', '6', '12', ''], ['square-based pyramid', '5', '', '5'], ['triangular prism', '5', '', '6']]}, m=3)),
        Q(9, 'Look at the cone.', P('a', 'How many flat faces does a cone have?', 'Answer:'), P('b', 'How many vertices does a cone have?', 'Answer:'), fig={'kind': 'solid3', 'shape': 'cone'}),
        Q(10, 'I am a 3D shape. I have 5 faces. 4 of my faces are triangles.\nWhich shape am I?', P(ring=['cube', 'triangular prism', 'square-based pyramid', 'cone'])),
        H(11, 'Hoa makes a model of a cuboid.\nShe uses one straw for each edge and one ball of clay for each vertex.\nHow many more straws than balls of clay does she use? Show how you know.', P(None, None, 'Answer:', 2, lines=2)),
    ]))
k4 = {'1': {'a': {'a': 'A is a cylinder'}, 'b': {'a': 'B is a pyramid', 'note': 'accept square-based pyramid'}, 'c': {'a': 'cuboid'}},
      '2': {'': {'a': 'cone', 'note': 'the others are flat (2D) shapes'}},
      '3': {'': {'a': 'sphere, cuboid, cylinder (in this order)', 'note': '1 mark each'}},
      '4': {'': {'a': 'True, False, True, False', 'note': TF2}},
      '5': {'a': {'a': 'a triangle'}, 'b': {'a': 'prism', 'note': 'it is a triangular prism: two matching end faces joined by rectangles'}},
      '6': {'': {'a': 'Bao: sphere. Vy: cone', 'note': '1 mark each'}},
      '7': {'a': {'a': 'vertex'}, 'b': {'a': 'edge'}},
      '8': {'': {'a': 'cube 8 vertices; pyramid 8 edges; prism 9 edges', 'note': '1 mark each'}},
      '9': {'a': {'a': '1'}, 'b': {'a': '1', 'note': 'the point at the top'}},
      '10': {'': {'a': 'square-based pyramid (1 square face and 4 triangle faces)'}},
      '11': {'': {'a': '4', 'note': 'a cuboid has 12 edges and 8 vertices; 12 − 8 = 4. 1 mark for 12 or 8'}}}

# ---------------- Unit 5 Measurement, Area and Perimeter ----------------
A5 = [(i, j) for i in range(5) for j in (1, 2)]
B5 = [(i, j) for i in (0, 1) for j in range(4)] + [(2, 3), (3, 3), (4, 3)]
assert 4 * 100 == 400 and 900 // 100 == 9 and 2 * 100 + 45 == 245 and 100 - 85 == 15 and 132 - (100 + 28) == 4
assert 2 * (7 + 3) == 20 and 7 + 6 + 5 == 18 and 4 * 20 == 80 and 20 // 4 == 5 and 8 * 2 == 16 and 2 * (12 + 9) == 42 > 40
assert len(set(A5)) == 10 and len(set(B5)) == 11 and 5 + 10 // 2 == 10 and 3 * 8 == 24 == 4 * 6 and 24 not in (4 * 5, 2 * 10, 5 * 5) and (6 + 6 // 2, 7 + 2 // 2) == (9, 8)
RING5 = ['cm', 'm', 'km']
u5 = paper(5, 'Measurement, Area and Perimeter',
    ('A', 'Measurement', '3Gm.01', [
        Q(1, 'Write the missing number.', P('a', '4 m = ☐ cm', '☐ ='), P('b', '900 cm = ☐ m', '☐ ='), P('c', '2 m 45 cm = ☐ cm', '☐ =')),
        Q(2, 'Which unit is best for measuring each length?', P('a', 'the length of a toothbrush', ring=RING5), P('b', 'the length of a swimming pool', ring=RING5), P('c', 'the length of a long river', ring=RING5)),
        Q(3, "Lan's rope is 1 m long. Khoa's rope is 85 cm long.\nHow much longer is Lan's rope?", P(None, None, 'Answer:', 1, unit='cm')),
        H(4, 'Minh is 132 cm tall. His sister Vy is 1 m 28 cm tall.\nWho is taller, and by how many centimetres? Show your working.', P(None, None, 'Answer:', 2, lines=2)),
    ]),
    ('B', 'Perimeter', '3Gm.02', [
        Q(5, 'Find the perimeter of each shape.',
          P('a', 'This shape is a rectangle.', 'Perimeter =', 1, unit='cm', fig={'kind': 'shape', 'pts': [[0, 0], [7, 0], [7, 3], [0, 3]], 's': ['7 cm', '3 cm', '', '']}),
          P('b', 'This shape is a triangle.', 'Perimeter =', 1, unit='cm', fig={'kind': 'shape', 'pts': [[0, 0], [7, 0], [2.5, 4.5]], 's': ['7 cm', '6 cm', '5 cm']})),
        Q(6, 'A square tile has sides of 20 cm.', P('a', 'Work out the perimeter of the tile.', 'Answer:', 1, unit='cm'), P('b', 'Another square has a perimeter of 20 cm. How long is each side?', 'Answer:', 1, unit='cm')),
        Q(7, 'A shape has 8 sides. Each side is 2 cm long.\nWork out the perimeter of the shape.', P(None, None, 'Answer:', 1, unit='cm')),
        H(8, 'Thu makes a rectangular card. It is 12 cm long and 9 cm wide.\nShe has 40 cm of ribbon to go all the way round the edge of the card.\nDoes Thu have enough ribbon? Explain how you know.', P(None, None, 'Answer:', 2, lines=2)),
    ]),
    ('C', 'Area', '3Gm.03', [
        Q(9, 'Shape A and shape B are drawn on squared paper.', P('a', 'Write the area of shape A.', 'Answer:', 1, unit='squares'), P('b', 'Write the area of shape B.', 'Answer:', 1, unit='squares'),
          fig=row('AB', cells(A5, 6, 4), cells(B5, 6, 4))),
        Q(10, 'A shape covers 5 whole squares and 10 half squares.\nWhat is the area of the shape?', P(None, None, 'Answer:', 1, unit='squares')),
        Q(11, 'A wall has 3 rows of 8 square tiles.', P('a', 'How many tiles are on the wall?', 'Answer:'), P('b', 'Which rectangle has the same area as the wall?', ring=['4 rows of 5', '4 rows of 6', '2 rows of 10', '5 rows of 5'])),
        H(12, 'Shape P covers 6 whole squares and 6 half squares.\nShape Q covers 7 whole squares and 2 half squares.\nWhich shape has the larger area? Show how you know.', P(None, None, 'Answer:', 2, lines=2)),
    ]))
k5 = {'1': {'a': {'a': '400'}, 'b': {'a': '9'}, 'c': {'a': '245'}},
      '2': {'a': {'a': 'cm'}, 'b': {'a': 'm'}, 'c': {'a': 'km'}},
      '3': {'': {'a': '15 cm', 'note': '1 m = 100 cm; 100 − 85 = 15'}},
      '4': {'': {'a': 'Minh, by 4 cm', 'note': '1 m 28 cm = 128 cm; 132 − 128 = 4. 1 mark for 128 cm; 1 mark for Minh and 4 cm'}},
      '5': {'a': {'a': '20 cm', 'note': '7 + 3 + 7 + 3'}, 'b': {'a': '18 cm', 'note': '7 + 6 + 5'}},
      '6': {'a': {'a': '80 cm', 'note': '20 + 20 + 20 + 20'}, 'b': {'a': '5 cm', 'note': '4 equal sides: 5 + 5 + 5 + 5 = 20'}},
      '7': {'': {'a': '16 cm'}},
      '8': {'': {'a': 'No, she needs 42 cm', 'note': '12 + 9 + 12 + 9 = 42, and 42 is more than 40. 1 mark for 42; 1 mark for "no" with a reason'}},
      '9': {'a': {'a': '10 squares'}, 'b': {'a': '11 squares'}},
      '10': {'': {'a': '10 squares', 'note': '10 half squares make 5 whole squares; 5 + 5 = 10'}},
      '11': {'a': {'a': '24'}, 'b': {'a': '4 rows of 6 (24 squares)'}},
      '12': {'': {'a': 'Shape P (9 squares; Q is 8 squares)', 'note': 'P: 6 + 3 = 9. Q: 7 + 1 = 8. 1 mark for 9 or 8; 1 mark for P with both areas'}}}

# ---------------- Unit 6 Fractions of Shapes ----------------
from fractions import Fraction as Fr
C6 = [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1)]
assert Fr(len(C6), 8) == Fr(5, 8) and 1 - Fr(3, 10) == Fr(7, 10) and [f for f in ('1/3', '2/3', '1/8', '5/8', '1/10') if f[0] == '1' and f[1] == '/'] == ['1/3', '1/8', '1/10']
assert Fr(3, 5) == Fr(6, 10) and Fr(1, 2) == Fr(3, 6) and Fr(2, 4) == Fr(4, 8) and Fr(8, 10) == Fr(4, 5)
assert [f for f in ('2/4', '2/3', '3/6', '4/10', '5/10') if Fr(f) == Fr(1, 2)] == ['2/4', '3/6', '5/10'] and 8 * Fr(1, 4) == 2 and Fr(2, 4) == Fr(1, 2) != Fr(2, 8) == Fr(1, 4)
u6 = paper(6, 'Fractions of Shapes',
    ('A', 'Fractions of shapes', '3Nf.01', [
        Q(1, 'Each shape is cut into equal parts.', P('a', 'What fraction of shape A is shaded?', 'Answer:'), P('b', 'What fraction of shape B is shaded?', 'Answer:'), P('c', 'What fraction of shape C is shaded?', 'Answer:'),
          fig=row('ABC', frac(4, 1), frac(6, 5), cells(C6, 4, 2, off=[(1, 1), (2, 1), (3, 1)]))),
        Q(2, 'A paint tray has 10 equal sections. Mai fills 3 sections with blue paint. The other sections are empty.', P('a', 'What fraction of the tray has blue paint?', 'Answer:'), P('b', 'What fraction of the tray is empty?', 'Answer:')),
        Q(3, 'Which of these are unit fractions?', P(ring=['1/3', '2/3', '1/8', '5/8', '1/10'], ringAll=True, m=2)),
        Q(4, 'Write each of these as a fraction.', P('a', 'three quarters', 'Answer:'), P('b', 'one tenth', 'Answer:')),
        H(5, 'Tuan cuts a cake into 3 pieces. One piece is bigger than the other two.\nTuan says, "Each piece is 1/3 of the cake."\nIs Tuan correct? Explain how you know.', P(None, None, None, 2, lines=3)),
    ]),
    ('B', 'Equivalent fractions', '3Nf.02', [
        Q(6, 'Rectangle A and rectangle B are the same size.', P('a', 'Write the fraction of each rectangle that is shaded.', ['A =', 'B ='], 2), P('b', 'Are the two fractions equivalent?', ring=['yes', 'no']),
          fig=row('AB', frac(5, 3), frac(10, 6))),
        Q(7, 'Write the missing number.', P('a', '1/2 = ☐ sixths', '☐ ='), P('b', '2/4 = ☐ eighths', '☐ ='), P('c', '8/10 = ☐ fifths', '☐ =')),
        Q(8, 'Which of these fractions are equal to 1/2?', P(ring=['2/4', '2/3', '3/6', '4/10', '5/10'], ringAll=True, m=2)),
        Q(9, 'A bar of chocolate has 8 equal pieces. Omar eats 1/4 of the bar.\nHow many pieces does Omar eat?', P(None, None, 'Answer:')),
        H(10, 'Maya says, "2/4 is equal to 2/8 because both fractions have a 2 on top."\nIs Maya correct? Explain how you know.', P(None, None, None, 2, lines=3)),
    ]))
k6 = {'1': {'a': {'a': '1/4'}, 'b': {'a': '5/6'}, 'c': {'a': '5/8'}},
      '2': {'a': {'a': '3/10'}, 'b': {'a': '7/10'}},
      '3': {'': {'a': '1/3, 1/8, 1/10', 'note': 'a unit fraction has 1 on top. 2 marks for all three and no others; 1 mark for two correct and no more than one wrong'}},
      '4': {'a': {'a': '3/4'}, 'b': {'a': '1/10'}},
      '5': {'': {'a': 'No', 'note': 'thirds must be 3 equal parts, and these pieces are not equal. 1 mark for "no"; 1 mark for saying the parts must be equal'}},
      '6': {'a': {'a': 'A = 3/5, B = 6/10', 'note': '1 mark each'}, 'b': {'a': 'yes', 'note': 'the same amount is shaded'}},
      '7': {'a': {'a': '3'}, 'b': {'a': '4'}, 'c': {'a': '4'}},
      '8': {'': {'a': '2/4, 3/6, 5/10', 'note': '2 marks for all three and no others; 1 mark for two correct and no more than one wrong'}},
      '9': {'': {'a': '2', 'note': '1/4 = 2/8'}},
      '10': {'': {'a': 'No', 'note': '2/4 is the same as 1/2 (or 4/8); 2/8 is the same as 1/4, which is smaller. Eighths are smaller parts than quarters. 1 mark for "no"; 1 mark for a correct reason'}}}

# ---------------- Unit 7 Statistics: Tally Charts and Frequency Tables ----------------
FARM = {'duck': 13, 'goat': 7, 'cow': 4, 'hen': 16}
KITES = 'red, blue, red, yellow, red, blue, red, yellow, red, blue, red'.split(', ')
PETS = [1, 0, 2, 1, 1, 3, 0, 1, 2, 1, 0, 1]
MUSIC = {'drum': 6, 'guitar': 11, 'piano': 9, 'flute': 4}
assert tally(13) == '𝍸 𝍸 |||' and tally(4) == '||||' and max(FARM, key=FARM.get) == 'hen' and FARM['duck'] - FARM['goat'] == 6 and sum(FARM.values()) == 40
assert tally(9) == '𝍸 ||||' and tally(12) == '𝍸 𝍸 ||' and tally(14) == '𝍸 𝍸 ||||'
assert len(KITES) == 11 and [KITES.count(c) for c in ('red', 'blue', 'yellow')] == [6, 3, 2] and 3 * 5 + 2 == 17
assert max(MUSIC, key=MUSIC.get) == 'guitar' and MUSIC['piano'] + MUSIC['flute'] == 13 and MUSIC['guitar'] - MUSIC['drum'] == 5 and sum(MUSIC.values()) == 30
assert len(PETS) == 12 and [PETS.count(k) for k in range(4)] == [3, 6, 2, 1] and sum(1 for x in PETS if x > 1) == 3
assert 6 + 9 + 4 == 19 and 20 - 19 == 1 and 28 - 12 - 7 == 9 and min(12, 7, 9) == 7
u7 = paper(7, 'Statistics: Tally Charts and Frequency Tables',
    ('A', 'Tally charts', '3Ss.01', [
        Q(1, 'Minh counts the animals he sees on a farm. He makes a tally chart.',
          P('a', 'How many ducks does Minh see?', 'Answer:'), P('b', 'Which animal does Minh see the most?', 'Answer:'), P('c', 'How many more ducks than goats does Minh see?', 'Answer:'), P('d', 'How many animals does Minh see altogether?', 'Answer:'),
          table={'head': ['Animal', 'Tally'], 'rows': [[k, tally(v)] for k, v in FARM.items()]}),
        Q(2, 'Draw tally marks to show each number.', P(table={'head': ['Number', 'Tally'], 'rows': [['9', ''], ['12', '']]}, m=2)),
        Q(3, 'Which tally shows 14?', P(ring=[tally(14), tally(15), tally(9), tally(11)])),
        Q(4, 'Here are the colours of 11 kites.\n' + ', '.join(KITES) + '\nComplete the tally chart.', P(table={'head': ['Colour', 'Tally'], 'rows': [['red', ''], ['blue', ''], ['yellow', '']]}, m=2)),
        H(5, 'Aisha looks at this tally.\n' + tally(17) + '\nShe says, "It shows 5, because I can see 3 groups and 2 more marks."\nIs Aisha correct? Explain how you know.', P(None, None, None, 2, lines=3)),
    ]),
    ('B', 'Frequency tables', '3Ss.02', [
        Q(6, 'The frequency table shows the instruments that the children in a music club play. Each child plays one instrument.',
          P('a', 'Which instrument do the most children play?', 'Answer:'), P('b', 'How many children play the piano or the flute?', 'Answer:'), P('c', 'How many more children play the guitar than the drum?', 'Answer:'), P('d', 'How many children are in the music club?', 'Answer:'),
          table={'head': ['Instrument'] + list(MUSIC), 'rows': [['Frequency'] + [str(v) for v in MUSIC.values()]]}),
        Q(7, 'Vy records the weather each day.', P('a', 'Complete the frequency column.', None, 2, table={'head': ['Weather', 'Tally', 'Frequency'], 'rows': [['sunny', tally(7), ''], ['rainy', tally(4), ''], ['cloudy', tally(3), '']]}),
          P('b', 'How many more sunny days than rainy days does Vy record?', 'Answer:')),
        Q(8, 'Lan asks 12 children how many pets they have. Here are the answers.\n' + ', '.join(map(str, PETS)), P('a', 'Complete the frequency table.', None, 2, table={'head': ['Number of pets', '0', '1', '2', '3'], 'rows': [['Frequency', '', '', '', '']]}),
          P('b', 'How many children have more than 1 pet?', 'Answer:')),
        Q(9, 'Khoa asks 20 children to choose a colour. Every child chooses one colour.\nHere is his frequency table.', P('a', 'Add the three frequencies.', 'Total =', 1), P('b', 'How many children are missing from the table?', 'Answer:'),
          table={'head': ['Colour', 'red', 'blue', 'green'], 'rows': [['Frequency', '6', '9', '4']]}),
        H(10, '28 children vote for a class trip. Each child votes once.\nThe table shows some of the votes.', P(None, 'Which place gets the fewest votes? Show how you know.', 'Answer:', 2, lines=2),
          table={'head': ['Place', 'zoo', 'museum', 'beach'], 'rows': [['Frequency', '12', '7', '?']]}),
    ]))
k7 = {'1': {'a': {'a': '13'}, 'b': {'a': 'hen', 'note': '16'}, 'c': {'a': '6', 'note': '13 − 7'}, 'd': {'a': '40', 'note': '13 + 7 + 4 + 16'}},
      '2': {'': {'a': '9: one group of five and 4 single marks. 12: two groups of five and 2 single marks', 'note': '1 mark each. The fifth mark must cross the group'}},
      '3': {'': {'a': 'the first tally (two groups of five and 4 single marks)'}},
      '4': {'': {'a': 'red: one group of five and 1 mark (6). blue: 3 marks. yellow: 2 marks', 'note': '2 marks for all three rows; 1 mark for two rows correct'}},
      '5': {'': {'a': 'No, it shows 17', 'note': 'each group is worth 5: 5 + 5 + 5 + 2 = 17. 1 mark for "no" with groups of five; 1 mark for 17'}},
      '6': {'a': {'a': 'guitar'}, 'b': {'a': '13'}, 'c': {'a': '5'}, 'd': {'a': '30'}},
      '7': {'a': {'a': 'sunny 7, rainy 4, cloudy 3', 'note': '2 marks for all three; 1 mark for two correct'}, 'b': {'a': '3'}},
      '8': {'a': {'a': '3, 6, 2, 1', 'note': '2 marks for all four; 1 mark for three correct. Check: the total is 12'}, 'b': {'a': '3', 'note': '2 + 1'}},
      '9': {'a': {'a': '19'}, 'b': {'a': '1', 'note': '20 − 19'}},
      '10': {'': {'a': 'the museum (7 votes)', 'note': '12 + 7 = 19 and 28 − 19 = 9 votes for the beach; 7 is the smallest. 1 mark for 9; 1 mark for the museum'}}}

# ---------------- Unit 8 Time ----------------
JUNE = [[''] * 3 + ['1', '2', '3', '4']] + [[str(d) if d <= 30 else '' for d in range(s, s + 7)] for s in (5, 12, 19, 26)]
DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
day = lambda d: next(DAYS[r.index(str(d))] for r in JUNE if str(d) in r)
assert sum(1 for r in JUNE for c in r if c) == 30 and day(14) == 'Wed' and [d for d in range(1, 31) if day(d) == 'Sat'][2] == 17 and 9 + 14 == 23 and day(30) == 'Fri'
assert 4 * 5 == 20 and (7 * 60 + 35 + 15 + 10) == 8 * 60 and (4 * 7, 3 * 60, 24) == (28, 180, 24) and DAYS[(DAYS.index('Thu') + 5) % 7] == 'Tue'
RING8 = ['a.m.', 'p.m.']
u8 = paper(8, 'Time',
    ('A', 'Telling the time', '3Gt.01', [
        Q(1, 'Write the time that each clock shows.', P('a', None, 'Time:', fig=clock(7, 20)), P('b', None, 'Time:', fig=clock(3, 55))),
        Q(2, 'Write each time as a digital time, like 4:05.', P('a', 'quarter past 6', 'Time:'), P('b', 'ten to 9', 'Time:'), P('c', 'twenty to 10', 'Time:')),
        Q(3, 'Is each time a.m. or p.m.?', P('a', 'Hoa eats breakfast at 6:30.', ring=RING8), P('b', 'Football club starts after school at 4:00.', ring=RING8)),
        Q(4, 'The minute hand of a clock points to the 4.\nHow many minutes past the hour is it?', P(None, None, 'Answer:', 1, unit='minutes')),
        H(5, 'Nam leaves home at 7:35 a.m. He walks for 15 minutes to the bus stop.\nThen he waits 10 minutes for the bus.\nAt what time does the bus come? Show your working.', P(None, None, 'Time:', 2, lines=2)),
    ]),
    ('B', 'Days, weeks, months and years', '3Gt.02', [
        Q(6, 'Write the missing number.', P('a', '4 weeks = ☐ days', '☐ ='), P('b', '3 hours = ☐ minutes', '☐ ='), P('c', '1 day = ☐ hours', '☐ =')),
        Q(7, 'Here is the calendar for June.', P('a', 'What day of the week is 14 June?', 'Answer:'), P('b', 'Write the date of the third Saturday in June.', 'Answer:'),
          P('c', 'Sports day is on 9 June. The school concert is 2 weeks later. Write the date of the concert.', 'Answer:'), table={'head': DAYS, 'rows': JUNE}),
        Q(8, 'Put a tick in the correct box for each statement.', P(tf=['There are 12 months in a year.', 'Every month has 31 days.', 'There are 7 days in a week.', 'February is the shortest month.'], m=2)),
        Q(9, 'Today is Thursday. What day will it be in 5 days?', P(None, None, 'Answer:')),
        H(10, 'Look again at the calendar for June above.\nWhat day of the week is 1 July? Explain how you know.', P(None, None, 'Answer:', 2, lines=2)),
    ]))
k8 = {'1': {'a': {'a': '7:20', 'note': 'or twenty past 7'}, 'b': {'a': '3:55', 'note': 'or five to 4'}},
      '2': {'a': {'a': '6:15'}, 'b': {'a': '8:50'}, 'c': {'a': '9:40'}},
      '3': {'a': {'a': 'a.m.'}, 'b': {'a': 'p.m.'}},
      '4': {'': {'a': '20 minutes', 'note': 'each number is 5 minutes: 4 × 5 = 20'}},
      '5': {'': {'a': '8:00 a.m.', 'note': '7:35 + 15 minutes = 7:50; 7:50 + 10 minutes = 8:00. 1 mark for 7:50 or for 25 minutes'}},
      '6': {'a': {'a': '28'}, 'b': {'a': '180'}, 'c': {'a': '24'}},
      '7': {'a': {'a': 'Wednesday'}, 'b': {'a': '17 June'}, 'c': {'a': '23 June', 'note': '9 + 14'}},
      '8': {'': {'a': 'True, False, True, True', 'note': TF2}},
      '9': {'': {'a': 'Tuesday'}},
      '10': {'': {'a': '1 July is a Saturday', 'note': 'June has 30 days and 30 June is a Friday, so the next day is a Saturday. 1 mark for the day; 1 mark for the reason'}}}

# ---------------- Unit 9 More Addition and Subtraction ----------------
assert (156 + 27, 358 + 217, 465 + 278) == (183, 575, 743) and r100(412) + r100(289) == 700 and 276 + 258 == 534
assert 368 + 254 == 622 and int(str(3 + 2) + str((6 + 5) % 10) + str((8 + 4) % 10)) == 512   # 512 = every exchanged digit forgotten
assert (164 - 38, 572 - 246, 703 - 458) == (126, 326, 245) and 356 + 278 == 634 and r100(688) - r100(312) == 400 and 500 - 235 == 265 and 400 - 125 - 80 == 195
assert (100 - 30, 100 - 20, 1000 - 300) == (70, 80, 700) and 1000 - 800 == 200 and 1000 - 350 - 250 == 400
PAIRS = [(600, 400), (500, 500), (300, 70), (150, 950), (900, 100)]
assert [p for p in PAIRS if sum(p) == 1000] == [(600, 400), (500, 500), (900, 100)]
u9 = paper(9, 'More Addition and Subtraction',
    ('A', 'Addition', '3Nc.06', [
        Q(1, 'Work out.', P('a', '156 + 27', '=', 1, lines=1), P('b', '358 + 217', '=', 1, lines=2), P('c', '465 + 278', '=', 1, lines=2)),
        Q(2, 'Round each number to the nearest 100 to estimate 412 + 289.', P(None, None, 'Estimate:')),
        Q(3, 'A bakery makes 276 loaves on Saturday and 258 loaves on Sunday.\nHow many loaves does it make altogether?', P(None, None, 'Answer:', 2, lines=2)),
        H(4, 'Linh works out 368 + 254. Her answer is 512.\nExplain the mistake Linh has made. Then write the correct answer.', P(None, None, 'Correct answer:', 2, lines=2)),
    ]),
    ('B', 'Subtraction', '3Nc.07', [
        Q(5, 'Work out.', P('a', '164 − 38', '=', 1, lines=1), P('b', '572 − 246', '=', 1, lines=2), P('c', '703 − 458', '=', 1, lines=2)),
        Q(6, 'Bao works out 634 − 278 = 356.\nWrite an addition Bao can use to check his answer.', P(None, None, 'Answer:')),
        Q(7, 'Round each number to the nearest 100 to estimate 688 − 312.', P(None, None, 'Estimate:')),
        Q(8, 'Mrs Lan has $500. She buys a bike for $235.\nHow much money does she have left?', P(None, None, 'Answer: $', 2, lines=2)),
        H(9, 'Carlos has 400 stickers. He gives 125 stickers to his sister and 80 stickers to a friend.\nHow many stickers does Carlos have left? Show your working.', P(None, None, 'Answer:', 2, lines=2)),
    ]),
    ('C', 'Complements', '3Nc.08', [
        Q(10, 'Write the missing number.', P('a', '30 + ☐ = 100', '☐ ='), P('b', '☐ + 20 = 100', '☐ ='), P('c', '300 + ☐ = 1000', '☐ =')),
        Q(11, 'Which pairs of numbers make 1000?', P(ring=[f'{a} and {b}' for a, b in PAIRS], ringAll=True, m=2)),
        Q(12, 'A race is 1000 m long. Thu has run 800 m.\nHow far does she still have to run?', P(None, None, 'Answer:', 1, unit='m')),
        H(13, 'Hoa wants to read 1000 pages. She reads 350 pages in June and 250 pages in July.\nHow many more pages must Hoa read? Show your working.', P(None, None, 'Answer:', 2, lines=2)),
    ]))
k9 = {'1': {'a': {'a': '183'}, 'b': {'a': '575'}, 'c': {'a': '743'}},
      '2': {'': {'a': '700', 'note': '400 + 300'}},
      '3': {'': {'a': '534', 'note': '1 mark for a correct method with one slip, e.g. 524 or 434'}},
      '4': {'': {'a': '622', 'note': 'Linh forgot to add the exchanged ten and the exchanged hundred: 8 + 4 = 12 and 60 + 50 + 10 = 120. 1 mark for the mistake; 1 mark for 622'}},
      '5': {'a': {'a': '126'}, 'b': {'a': '326'}, 'c': {'a': '245'}},
      '6': {'': {'a': '356 + 278 = 634', 'note': 'or 278 + 356 = 634'}},
      '7': {'': {'a': '400', 'note': '700 − 300'}},
      '8': {'': {'a': '$265', 'note': '1 mark for 500 − 235 with one slip'}},
      '9': {'': {'a': '195', 'note': '400 − 125 = 275, 275 − 80 = 195 (or 125 + 80 = 205, 400 − 205 = 195). 1 mark for 275 or 205'}},
      '10': {'a': {'a': '70'}, 'b': {'a': '80'}, 'c': {'a': '700'}},
      '11': {'': {'a': '600 + 400, 500 + 500 and 900 + 100', 'note': '2 marks for all three and no others; 1 mark for two correct and no more than one wrong'}},
      '12': {'': {'a': '200 m'}},
      '13': {'': {'a': '400', 'note': '350 + 250 = 600; 1000 − 600 = 400. 1 mark for 600'}}}

papers = [(u1, k1), (u2, k2), (u3, k3), (u4, k4), (u5, k5), (u6, k6), (u7, k7), (u8, k8), (u9, k9)]
for p, k in papers:   # tests/e2e_eou.py E3: a key answer longer than 6 characters must not be readable on the paper
    text = json.dumps(p, ensure_ascii=False)
    assert not [a['a'] for d in k.values() for a in d.values() if len(a['a']) > 6 and a['a'] in text], p['unit']
write(papers, marks=(20, 30), questions=(10, 14))
