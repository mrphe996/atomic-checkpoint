#!/usr/bin/env python3
"""End of Unit Test papers: Primary Maths Stage 4, Units 10-18 (Camday originals; see BRIEF.md and BRIEF-primary.md).
Writes web/content/eou/stage14-unit1[0-8].json and .key.json. Every computable answer is asserted next to its unit."""
import json
from fractions import Fraction as Fr
from eoulib import P, Q, H, write


def p(l, q, a, m, ans, note=None, **kw):   # a part with its key entry beside it; done() moves the entries into the key
    d = P(l, q, a, m, **kw); d['key'] = {'a': ans, **({'note': note} if note else {})}; return d


def done(paper):
    key = {str(q['n']): {x.get('l', ''): x.pop('key') for x in q['parts']} for s in paper['sections'] for q in s['qs']}
    text = json.dumps(paper, ensure_ascii=False)
    for d in key.values():   # tests/e2e_eou.py E3: no key answer longer than 6 characters may be printed on the paper
        for k in d.values(): assert len(k['a']) <= 6 or k['a'] not in text, (paper['unit'], k['a'])
    return paper, key


def paper(n, title, *sections):
    return done({'unit': f'stage14-unit{n}', 'title': title, 'minutes': 30, 'calculator': False,
                 'sections': [{'k': 'ABC'[i], 'title': t, 'code': c, 'qs': qs} for i, (t, c, qs) in enumerate(sections)]})


def tally(n): return ' '.join(['𝍸'] * (n // 5) + (['|' * (n % 5)] if n % 5 else []))


def perim(cells):   # perimeter of a shape made of unit squares: every side that is not shared
    S = set(cells); return sum((x + dx, y + dy) not in S for x, y in S for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))


assert tally(17) == '𝍸 𝍸 𝍸 ||' and perim([(0, 0)]) == 4 and perim([(0, 0), (1, 0)]) == 6
TF2 = '2 marks for all four correct, 1 mark for three correct'

# ---------------- Unit 10 Collecting and Recording Data ----------------
fruit = {'mango': 14, 'banana': 7, 'apple': 11, 'orange': 4}
assert sum(fruit.values()) == 36 and min(fruit, key=fruit.get) == 'orange' and fruit['mango'] - fruit['banana'] == 7
assert 28 - (2 * 5 + 3) - (1 * 5 + 4) == 6
shoes = 'black, white, black, red, white, black, black, red, white, black, white, black'.split(', ')
assert [shoes.count(c) for c in ('black', 'white', 'red')] == [6, 4, 2] and len(shoes) == 12
V = [8, 9, 12, 20, 21, 24]
assert [x for x in V if x % 4 == 0 and x < 15] == [8, 12] and [x for x in V if x % 4 == 0 and x >= 15] == [20, 24] and [x for x in V if x % 4 and x < 15] == [9] and [x for x in V if x % 4 and x >= 15] == [21]
Cn = [7, 12, 18, 23, 26, 31]
assert [[x for x in Cn if (x % 2 == 1) == o and (x < 20) == s] for s in (True, False) for o in (True, False)] == [[7], [12, 18], [23, 31], [26]]
assert 8 + 3 == 11 and 8 + 3 + 5 + 4 == 20
assert [x for x in range(11, 21) if x % 2 and x % 3] == [11, 13, 17, 19]
u10 = paper(10, 'Collecting and Recording Data',
    ('Planning and collecting data', '4Ss.01', [
        Q(1, 'Hoa asks the children in her class, “Which fruit do you like best?” The tally chart shows their answers. (𝍸 shows a group of 5.)',
          p('a', 'How many children chose apple?', 'Answer:', 1, '11'),
          p('b', 'Which fruit did the fewest children choose?', 'Answer:', 1, 'orange'),
          p('c', 'How many more children chose mango than banana?', 'Answer:', 1, '7', '14 − 7'),
          p('d', 'How many children answered altogether?', 'Answer:', 1, '36', '14 + 7 + 11 + 4'),
          table={'head': ['Fruit', 'Tally'], 'rows': [[f, tally(n)] for f, n in fruit.items()]}),
        Q(2, 'Minh counts 17 motorbikes going past the school gate. Draw the tally marks for 17.', p(None, None, 'Tally:', 1, tally(17), '3 groups of five and 2 single marks')),
        Q(3, 'Tam wants to know how the children in her class travel to school. Which is the best question for her survey?',
          p(None, None, None, 1, 'The question with the choices walk, bike, bus, car or other', ring=['Do you like buses?', 'How do you travel to school: walk, bike, bus, car or other?', 'Is walking good for you?'])),
        Q(4, 'Ben writes this survey question: “Which drink do you like best: water, milk or juice?” Some children like a different drink. Write one more choice that Ben should add so that everyone can answer.',
          p(None, None, 'Answer:', 1, '“Other”', 'Accept “another drink” or “none of these”. A named drink (such as tea) does not let everyone answer: 0 marks')),
        Q(5, 'Lan wants to find the favourite playground game of the Stage 4 children. Put a tick in the correct box for each statement.',
          p(None, None, None, 2, 'False, True, True, True', TF2, tf=['Lan should ask only her best friend.', 'Lan should ask many Stage 4 children.', 'A tally chart is a good way to record the answers.', 'Each child should give one answer.'])),
        H(6, 'A tally chart shows the favourite sport of 28 children. Each child chose one sport.\nFootball has 2 groups of five and 3 single marks. Swimming has 1 group of five and 4 single marks. The other children chose badminton.\nHow many children chose badminton? Show how you know.',
          p(None, None, 'Answer:', 2, '6', 'Football 13, swimming 9. 13 + 9 = 22 and 28 − 22 = 6. 1 mark for 13 and 9 (or 22) seen', lines=3)),
    ]),
    ('Recording and sorting data', '4Ss.02', [
        Q(7, 'Here are the shoe colours of 12 children.\nblack, white, black, red, white, black, black, red, white, black, white, black\nComplete the frequency table.',
          p(None, None, None, 2, 'black 6, white 4, red 2', '2 marks for all three, 1 mark for two correct', table={'head': ['Colour', 'black', 'white', 'red'], 'rows': [['Frequency', '', '', '']]})),
        Q(8, 'Write each of these numbers in the correct place on the Venn diagram.\n8, 9, 12, 20, 21, 24',
          p(None, None, None, 2, 'Overlap: 8 and 12. Multiple of 4 only: 20 and 24. Less than 15 only: 9. Outside both circles: 21', '2 marks for all six, 1 mark for four or five correct',
            fig={'kind': 'venn', 'sets': ['multiple of 4', 'less than 15']})),
        Q(9, 'Write each of these numbers in the correct box of the Carroll diagram.\n7, 12, 18, 23, 26, 31',
          p(None, None, None, 2, 'Less than 20: odd 7; not odd 12, 18. Not less than 20: odd 23, 31; not odd 26', '2 marks for all six, 1 mark for four or five correct',
            table={'head': ['', 'odd', 'not odd'], 'rows': [['less than 20', '', ''], ['not less than 20', '', '']]})),
        Q(10, 'The Venn diagram shows the children in a club. The numbers show how many children are in each part of the diagram.',
          p('a', 'How many children play both football and chess?', 'Answer:', 1, '3'),
          p('b', 'How many children play football?', 'Answer:', 1, '11', '8 + 3'),
          p('c', 'How many children are in the club altogether?', 'Answer:', 1, '20', '8 + 3 + 5 + 4'),
          fig={'kind': 'venn', 'sets': ['plays football', 'plays chess'], 'a': ['8'], 'ab': ['3'], 'b': ['5'], 'out': ['4']}),
        H(11, 'Dung sorts all the whole numbers from 11 to 20 in a Carroll diagram. The headings are “even / not even” and “multiple of 3 / not a multiple of 3”.\nHow many numbers go in the box “not even and not a multiple of 3”? Show how you know.',
          p(None, None, 'Answer:', 2, '4', 'The numbers are 11, 13, 17 and 19. 1 mark for three of these numbers with no wrong number', lines=3)),
    ]))

# ---------------- Unit 11 Fractions and Percentages ----------------
assert Fr(1, 3) == Fr(3, 9) and Fr(3, 5) == Fr(6, 10) and Fr(2, 4) == Fr(1, 2) and Fr(4, 6) == Fr(2, 3)
assert Fr(3, 7) < Fr(5, 7) and Fr(1, 4) > Fr(1, 6) and Fr(1, 2) == Fr(4, 8)
assert sorted([Fr(3, 8), Fr(1, 8), Fr(3, 4), Fr(1, 2)]) == [Fr(1, 8), Fr(3, 8), Fr(1, 2), Fr(3, 4)]
assert max((Fr(1, 2), 'Hoa'), (Fr(5, 12), 'Sam'), (Fr(2, 3), 'Kim'))[1] == 'Kim' and Fr(1, 2) == Fr(6, 12) and Fr(2, 3) == Fr(8, 12)
assert 100 - 42 == 58 and 70 // 2 == 35 and 40 // 4 == 10 and 90 // 10 == 9 and 30 // 10 == 3 and 30 - 3 == 27
assert 80 // 4 == 20 and 38 // 2 == 19 and 20 - 19 == 1
u11 = paper(11, 'Fractions and Percentages',
    ('Equivalent fractions, comparing and ordering', '4Nf.03', [
        Q(1, 'Write the missing number.', p('a', '1/3 = ☐/9', '☐ =', 1, '3'), p('b', '3/5 = ☐/10', '☐ =', 1, '6'), p('c', '2/4 = 1/☐', '☐ =', 1, '2')),
        Q(2, 'The rectangle is cut into equal squares. Some squares are shaded.',
          p('a', 'Write the fraction of the rectangle that is shaded. Use sixths.', 'Answer:', 1, '4/6'),
          p('b', 'Write your fraction in its simplest form.', 'Answer:', 1, '2/3'),
          fig={'kind': 'fracgrid', 'c': 3, 'r': 2, 'a': 2}),
        Q(3, 'Write <, > or = in each box.', p('a', '3/7 ☐ 5/7', None, 1, '<'), p('b', '1/4 ☐ 1/6', None, 1, '>'), p('c', '1/2 ☐ 4/8', None, 1, '=')),
        Q(4, 'Write these fractions in order, smallest first.\n3/8, 1/8, 3/4, 1/2', p(None, None, 'Answer:', 2, '1/8, 3/8, 1/2, 3/4', '1/2 = 4/8 and 3/4 = 6/8. 1 mark for 4/8 or 6/8 seen, or for one fraction out of place', lines=2)),
        H(5, 'Three friends have the same size of water bottle. Hoa drinks 1/2 of her bottle. Sam drinks 5/12 of his bottle. Kim drinks 2/3 of her bottle.\nWho drinks the most? Show how you know.',
          p(None, None, 'Answer:', 2, 'Kim', '1/2 = 6/12 and 2/3 = 8/12, and 8/12 is the largest. 1 mark for 6/12 or 8/12 seen', lines=3)),
    ]),
    ('Percentages', '4Nf.04', [
        Q(6, 'The 100 square has some squares shaded.',
          p('a', 'What percentage of the 100 square is shaded?', 'Answer:', 1, '42%'),
          p('b', 'What percentage of the 100 square is not shaded?', 'Answer:', 1, '58%', '100 − 42'),
          fig={'kind': 'waffle', 'n': 42}),
        Q(7, 'Complete the table.', p(None, None, None, 2, '1/2 = 50%, 1/4 = 25%, 1/10 = 10%', '2 marks for all three, 1 mark for two correct',
                                     table={'head': ['Fraction', '1/2', '', '1/10'], 'rows': [['Percentage', '', '25%', '']]})),
        Q(8, 'Work out.', p('a', '50% of 70', '=', 1, '35'), p('b', '25% of 40', '=', 1, '10'), p('c', '10% of 90', '=', 1, '9')),
        Q(9, 'Put a tick in the correct box for each statement.',
          p(None, None, None, 2, 'True, False, False, True', TF2, tf=['50% is the same as 1/2.', '10% is the same as 1/100.', '25% is bigger than 1/2.', '100% means all of it.'])),
        Q(10, 'A book costs $30. In a sale, 10% is taken off the price.',
          p('a', 'How much money is taken off?', 'Answer: $', 1, '$3', '30 ÷ 10'), p('b', 'What is the sale price of the book?', 'Answer: $', 1, '$27', '30 − 3')),
        H(11, 'Nam scores 25% of 80 points in a game. Ha scores 50% of 38 points.\nWho scores more points? How many more? Show how you know.',
          p(None, None, 'Answer:', 2, 'Nam, by 1 point', 'Nam 80 ÷ 4 = 20. Ha 38 ÷ 2 = 19. 1 mark for 20 or 19 seen', lines=3)),
    ]))

# ---------------- Unit 12 Investigating 3D Shapes and Nets ----------------
pyr = lambda n: (n + 1, 2 * n, n + 1); pri = lambda n: (n + 2, 3 * n, 2 * n)   # (faces, edges, vertices) for a base with n sides
assert pyr(5) == (6, 10, 6) and pri(4) == (6, 12, 8) and pri(3) == (5, 9, 6) and pyr(4) == (5, 8, 5) and pyr(3) == (4, 6, 4)
assert all(f + v - e == 2 for f, e, v in (pyr(3), pyr(4), pyr(5), pri(3), pri(4)))
net = {'A': (1, 0), 'B': (1, 1), 'C': (1, 2), 'D': (1, 3), 'E': (0, 1), 'F': (2, 1)}   # a column of four with one square each side of B: A-C, B-D and E-F are opposite
u12 = paper(12, 'Investigating 3D Shapes and Nets',
    ('The properties of 3D shapes', '4Gg.06', [
        Q(1, 'Look at this pyramid. The dashed lines are edges at the back.',
          p('a', 'What is the name of the 2D shape of its base?', 'Answer:', 1, 'pentagon'),
          p('b', 'How many faces does the pyramid have?', 'Answer:', 1, '6', '5 triangles and the base'),
          p('c', 'How many vertices does it have?', 'Answer:', 1, '6'),
          p('d', 'How many edges does it have?', 'Answer:', 1, '10'),
          fig={'kind': 'solid3', 'shape': 'pyramid', 'n': 5}),
        Q(2, 'Complete the table.', p(None, None, None, 2, 'cube: 12 edges. Triangular prism: 5 faces and 6 vertices. Square-based pyramid: 5 vertices', '2 marks for all four, 1 mark for two or three correct',
                                     table={'head': ['Shape', 'Faces', 'Edges', 'Vertices'], 'rows': [['cube', '6', '', '8'], ['triangular prism', '', '9', ''], ['square-based pyramid', '5', '8', '']]})),
        Q(3, 'Draw a ring around each shape that has a curved surface.', p(None, None, None, 1, 'cylinder, cone and sphere', 'All three and no others', ring=['cube', 'cylinder', 'cone', 'triangular prism', 'sphere', 'cuboid'], ringAll=True)),
        Q(4, 'Write the name of each 3D shape.',
          p('a', 'I have 6 faces. All my faces are rectangles. Not all of them are squares.', 'Answer:', 1, 'cuboid'),
          p('b', 'I have 1 flat face that is a circle, 1 curved surface and a point at the top.', 'Answer:', 1, 'cone')),
        Q(5, 'Put a tick in the correct box for each statement.',
          p(None, None, None, 2, 'True, True, False, True', TF2, tf=['A pyramid has a point at the top called an apex.', 'A triangular prism has 2 faces that are triangles.', 'A cube has 8 edges.', 'A cylinder has no vertices.'])),
        H(6, 'A 3D shape has 5 flat faces. Minh says, “It must be a square-based pyramid.”\nIs Minh correct? Explain how you know.',
          p(None, None, None, 2, 'No. A triangular prism also has 5 faces (2 triangles and 3 rectangles)', '1 mark for “no” with a reason that is not complete, such as “other shapes have 5 faces”', lines=3)),
    ]),
    ('Nets of 3D shapes', '4Gg.07', [
        Q(7, 'This net folds to make a cube.',
          p('a', 'Which face is opposite face E?', 'Answer:', 1, 'F'), p('b', 'Which face is opposite face A?', 'Answer:', 1, 'C'),
          fig={'kind': 'cells', 'cells': [[x, y, None, t] for t, (x, y) in net.items()], 'cols': 3, 'rows': 4}),
        Q(8, 'Complete the table.', p(None, None, None, 2, 'cube: 6 squares. Square-based pyramid: 1 square and 4 triangles. Triangular pyramid: 4 triangles', '2 marks for all four, 1 mark for two or three correct',
                                     table={'head': ['3D shape', 'Squares in its net', 'Triangles in its net'], 'rows': [['cube', '', '0'], ['square-based pyramid', '', ''], ['triangular pyramid', '0', '']]})),
        Q(9, 'Draw a net of a cube on the grid.', p(None, None, None, 2, 'Any net of a cube, for example 4 squares in a row with 1 square above the row and 1 square below it', '1 mark for 6 squares joined edge to edge that do not fold to make a cube',
                                                     fig={'kind': 'cells', 'cells': [], 'cols': 7, 'rows': 5, 'grid': True})),
        Q(10, 'Put a tick in the correct box for each statement.',
          p(None, None, None, 2, 'True, False, True, False', TF2, tf=['A net is a flat shape that folds to make a 3D shape.', 'The net of a square-based pyramid has 5 triangles.', 'The net of a cuboid has 6 rectangles.', 'Six squares in one straight row make a net of a cube.'])),
        H(11, 'Tom draws this shape. He says, “It is a net of a cube because it has 6 squares.”\nIs Tom correct? Explain how you know.',
          p(None, None, None, 2, 'No. The shape cannot fold to make a closed cube: some squares fold on top of each other, so some faces are missing', '1 mark for “no” with a reason that is not complete, such as “it will not fold”', lines=3),
          fig={'kind': 'cells', 'cells': [[x, y] for x in range(3) for y in range(2)], 'cols': 3, 'rows': 2}),
    ]))

# ---------------- Unit 13 Addition and Subtraction ----------------
assert 467 + 99 == 566 and 640 - 98 == 542 and 803 - 797 == 6 and 35 + 48 + 65 == 148 and 35 + 65 == 100
assert 376 + 200 == 576 and 376 + 199 == 575 and 2647 + 385 == 3032 and 5213 - 468 == 4745
assert 438 + 296 == 734 and 734 - 500 == 234 and 904 - 896 == 8 and 543 - 200 == 343 and 543 - 198 == 345
assert Fr(2, 7) + Fr(3, 7) == Fr(5, 7) and Fr(7, 10) - Fr(4, 10) == Fr(3, 10) and Fr(1, 6) + Fr(4, 6) == Fr(5, 6) and 1 - Fr(3, 8) == Fr(5, 8)
assert Fr(3, 9) + Fr(5, 9) == Fr(8, 9) and Fr(3, 5) + Fr(2, 5) == 1 and Fr(11, 12) - Fr(7, 12) == Fr(4, 12)
assert Fr(2, 8) + Fr(3, 8) + Fr(1, 8) == Fr(6, 8) and 1 - Fr(6, 8) == Fr(2, 8)
assert [a + b == 1 for a, b in ((Fr(3, 8), Fr(5, 8)), (Fr(2, 6), Fr(3, 6)), (Fr(7, 10), Fr(3, 10)), (Fr(1, 4), Fr(2, 4)))] == [True, False, True, False]
assert Fr(3, 8) - Fr(1, 8) == Fr(2, 8) and 1 - Fr(3, 8) - Fr(2, 8) == Fr(3, 8)
u13 = paper(13, 'Addition and Subtraction',
    ('Adding and subtracting efficiently', '4Nc.06', [
        Q(1, 'Work out.', p('a', '467 + 99', '=', 1, '566'), p('b', '640 − 98', '=', 1, '542'), p('c', '803 − 797', '=', 1, '6'), p('d', '35 + 48 + 65', '=', 1, '148', '35 + 65 = 100')),
        Q(2, 'Mai wants to work out 376 + 199. She starts like this: 376 + 200 = 576',
          p('a', 'What must Mai do next?', 'Answer:', 1, 'Subtract 1 (she added 1 too many)'), p('b', 'Write the answer to 376 + 199.', 'Answer:', 1, '575')),
        Q(3, 'Work out. Show your working.', p('a', '2647 + 385', '=', 1, '3032', lines=3), p('b', '5213 − 468', '=', 1, '4745', lines=3)),
        Q(4, 'A farmer picks 438 mangoes on Monday and 296 mangoes on Tuesday.',
          p('a', 'How many mangoes does he pick altogether?', 'Answer:', 1, '734', lines=2), p('b', 'He sells 500 of the mangoes. How many mangoes are left?', 'Answer:', 1, '234')),
        Q(5, 'Which calculation is easiest to do by counting on from the smaller number?', p(None, None, None, 1, 'The middle one, 904 − 896 (the numbers are close together)', ring=['652 − 318', '904 − 896', '740 − 250'])),
        H(6, 'Quan works out 543 − 198. He subtracts 200 and then subtracts 2 more. His answer is 341.\nExplain his mistake and write the correct answer.',
          p(None, None, 'Correct answer:', 2, '345', 'He took away 2 too many when he subtracted 200, so he must add 2 back: 343 + 2 = 345. 1 mark for the mistake explained, 1 mark for 345', lines=3)),
    ]),
    ('Adding and subtracting fractions with the same denominator', '4Nf.05', [
        Q(7, 'Work out.', p('a', '2/7 + 3/7', '=', 1, '5/7'), p('b', '7/10 − 4/10', '=', 1, '3/10'), p('c', '1/6 + 4/6', '=', 1, '5/6'), p('d', '1 − 3/8', '=', 1, '5/8')),
        Q(8, 'Write the missing number.', p('a', '3/9 + ☐/9 = 8/9', '☐ =', 1, '5'), p('b', '☐/5 + 2/5 = 1', '☐ =', 1, '3'), p('c', '11/12 − ☐/12 = 4/12', '☐ =', 1, '7')),
        Q(9, 'Huy walks 2/8 km to the shop. Then he walks 3/8 km to the park and 1/8 km home.',
          p('a', 'How far does Huy walk altogether?', 'Answer:', 1, '6/8 km', 'Accept 3/4 km', unit='km'), p('b', 'How much less than 1 km is this?', 'Answer:', 1, '2/8 km', 'Accept 1/4 km', unit='km')),
        Q(10, 'Draw a ring around each pair of fractions that add to make 1.', p(None, None, None, 1, 'The first pair (3/8, 5/8) and the third pair (7/10, 3/10)', 'Both pairs and no others', ring=['3/8 and 5/8', '2/6 and 3/6', '7/10 and 3/10', '1/4 and 2/4'], ringAll=True)),
        H(11, 'Minh, Hoa and Tom share a pizza. It is cut into 8 equal slices. Minh eats 3/8 of the pizza. Hoa eats 1/8 less than Minh. Tom eats the rest.\nWhat fraction of the pizza does Tom eat? Show how you know.',
          p(None, None, 'Answer:', 2, '3/8', 'Hoa eats 2/8. 3/8 + 2/8 = 5/8, so 3/8 is left for Tom. 1 mark for 2/8 or 5/8 seen', lines=3)),
    ]))

# ---------------- Unit 14 Area and Perimeter ----------------
rect = lambda x0, y0, w, h: [(x0 + i, y0 + j) for i in range(w) for j in range(h)]
R62 = rect(1, 1, 6, 2); L6 = [(1, 1), (1, 2), (1, 3), (2, 3), (3, 3), (4, 3)]
SA = rect(1, 1, 4, 2); SB = [(x, 1) for x in range(6, 11)] + [(x, 2) for x in range(6, 9)]
assert len(R62) == 12 and perim(R62) == 16 and len(L6) == 6 and perim(L6) == 14 and 13 + 8 // 2 == 17
assert len(SA) == len(SB) == 8 and perim(SA) == 12 and perim(SB) == 14 and perim(rect(0, 0, 4, 2)) == 12 and perim(rect(0, 0, 8, 1)) == 18
assert 9 * 4 == 36 and 2 * (9 + 4) == 26 and (7 * 3, 2 * (7 + 3)) == (21, 20) and (11 * 4, 2 * (11 + 4)) == (44, 30) and 4 * 9 == 36 and 9 * 9 == 81
assert 40 // 5 == 8 and 22 // 2 - 7 == 4 and 8 * 6 == 48 and 2 * (8 + 6) == 28 and 24 // 2 - 8 == 4 and 8 * 4 == 32
cells = lambda cs, cols, rows, **k: {'kind': 'cells', 'cells': [list(c) for c in cs], 'cols': cols, 'rows': rows, 'grid': True, **k}
u14 = paper(14, 'Area and Perimeter',
    ('Estimating and measuring area and perimeter', '4Gm.01', [
        Q(1, 'The shaded rectangle is drawn on a grid. Each square has sides of 1 cm.',
          p('a', 'What is the area of the shaded rectangle?', 'Area =', 1, '12 cm²', unit='cm²'), p('b', 'What is the perimeter of the shaded rectangle?', 'Perimeter =', 1, '16 cm', unit='cm'),
          fig=cells(R62, 8, 4)),
        Q(2, 'The shaded shape is drawn on a grid. Each square has sides of 1 cm.',
          p('a', 'What is the area of the shaded shape?', 'Area =', 1, '6 cm²', unit='cm²'), p('b', 'What is the perimeter of the shaded shape?', 'Perimeter =', 1, '14 cm', 'Count the 1 cm sides around the outside edge', unit='cm'),
          fig=cells(L6, 6, 5)),
        Q(3, 'A lake on a map is drawn on 1 cm squared paper. It covers 13 whole squares and 8 half squares. Estimate the area of the lake on the map.', p(None, None, 'Area =', 1, '17 cm²', '8 halves make 4 whole squares', unit='cm²')),
        Q(4, 'Put a tick in the correct box for each statement.',
          p(None, None, None, 2, 'True, True, False, True', TF2, tf=['Perimeter is the distance around the edge of a shape.', 'Area can be measured in cm².', 'Two shapes with the same area always have the same perimeter.', 'A square with sides of 1 cm has an area of 1 cm².'])),
        Q(5, 'Each square on the grid has sides of 1 cm.',
          p('a', 'Draw a rectangle with an area of 8 cm² on the grid.', None, 1, 'A 4 cm by 2 cm rectangle (or 8 cm by 1 cm)', fig=cells([], 9, 5)),
          p('b', 'Write the perimeter of your rectangle.', 'Perimeter =', 1, '12 cm', '18 cm for an 8 cm by 1 cm rectangle. Allow the correct perimeter of the rectangle drawn in (a)', unit='cm')),
        H(6, 'Shapes A and B are drawn on a grid. Each square has sides of 1 cm.\nLan says, “The two shapes have the same area, so they have the same perimeter.”\nIs Lan correct? Show how you know.',
          p(None, None, None, 2, 'No. Both areas are 8 cm², but the perimeter of A is 12 cm and the perimeter of B is 14 cm', '1 mark for one correct perimeter, or for both areas found', lines=3),
          fig=cells([c + (None, 'A' if c == (1, 1) else '') for c in SA] + [c + (None, 'B' if c == (6, 1) else '') for c in SB], 12, 4)),
    ]),
    ('Area and perimeter of rectangles', '4Gm.02', [
        Q(7, 'Look at this rectangle.',
          p('a', 'Work out the area of the rectangle.', 'Area =', 1, '36 cm²', '9 × 4', unit='cm²'), p('b', 'Work out the perimeter of the rectangle.', 'Perimeter =', 1, '26 cm', '9 + 4 + 9 + 4', unit='cm'),
          fig={'kind': 'shape', 'pts': [[0, 0], [9, 0], [9, 4], [0, 4]], 's': ['9 cm', '4 cm', '', '']}),
        Q(8, 'Complete the table for these rectangles.', p(None, None, None, 2, 'First rectangle: 21 cm² and 20 cm. Second rectangle: 44 m² and 30 m', '1 mark for each correct row',
                                                           table={'head': ['Length', 'Width', 'Area', 'Perimeter'], 'rows': [['7 cm', '3 cm', '', ''], ['11 m', '4 m', '', '']]})),
        Q(9, 'A square garden has sides of 9 m.', p('a', 'What is the perimeter of the garden?', 'Perimeter =', 1, '36 m', '4 × 9', unit='m'), p('b', 'What is the area of the garden?', 'Area =', 1, '81 m²', '9 × 9', unit='m²')),
        Q(10, 'Find the missing side of each rectangle.',
          p('a', 'The area is 40 cm². The width is 5 cm. What is the length?', 'Length =', 1, '8 cm', '40 ÷ 5', unit='cm'),
          p('b', 'The perimeter is 22 cm. The length is 7 cm. What is the width?', 'Width =', 1, '4 cm', 'Length + width = 11 cm', unit='cm')),
        Q(11, 'A classroom floor is a rectangle 8 m long and 6 m wide.',
          p('a', 'Carpet covers the whole floor. How many square metres of carpet are needed?', 'Answer:', 1, '48 m²', '8 × 6', unit='m²'),
          p('b', 'A wooden strip goes all the way around the edge of the floor. How long is the strip?', 'Answer:', 1, '28 m', '8 + 6 + 8 + 6', unit='m')),
        H(12, 'A rectangle has a perimeter of 24 cm. Its length is 8 cm.\nWork out the area of the rectangle. Show your working.',
          p(None, None, 'Area =', 2, '32 cm²', 'Length + width = 12 cm, so the width is 4 cm. 8 × 4 = 32. 1 mark for width 4 cm', unit='cm²', lines=3)),
    ]))

# ---------------- Unit 15 Special Numbers ----------------
assert -6 < 1 and -2 > -7 and 5830 > 5803 and sorted([3, -6, 0, -1, 5]) == [-6, -1, 0, 3, 5] and sorted([6052, 6502, 6025, 6250], reverse=True) == [6502, 6250, 6052, 6025]
assert (-5 + 1) // 2 == -2 and -2 - (-5) == 1 - (-2) == 3 and -3 - 6 == -9 < -7 < -3
sq = {i * i for i in range(1, 13)}
assert 7 * 7 == 49 and 10 * 10 == 100 and [x for x in sq if 20 < x < 30] == [25] and [x for x in (12, 16, 24, 36, 48, 81) if x in sq] == [16, 36, 81]
assert [9 * i for i in range(1, 6)] == [9, 18, 27, 36, 45] and [x for x in range(1, 31) if x % 3 == 0 and x % 5 == 0] == [15, 30]
assert [x for x in range(1, 100) if x % 4 == 0 and x % 10 == 0][0] == 20 and 20 // 4 == 5 and 20 // 10 == 2
yn = lambda x, d: 'yes' if x % d == 0 else 'no'
assert [[yn(x, d) for d in (2, 5, 10)] for x in (74, 135, 390)] == [['yes', 'no', 'no'], ['no', 'yes', 'no'], ['yes', 'yes', 'yes']]
assert [x for x in (250, 355, 475, 520, 700) if x % 25 == 0] == [250, 475, 700] and 1350 % 50 == 0 and 1350 % 100 == 50
assert [x for x in range(701, 800) if all(x % d == 0 for d in (2, 5, 10, 25, 50)) and x % 100] == [750]
u15 = paper(15, 'Special Numbers',
    ('Ordering and comparing numbers', '4Np.03', [
        Q(1, 'Write <, > or = in each box.', p('a', '−6 ☐ 1', None, 1, '<'), p('b', '−2 ☐ −7', None, 1, '>'), p('c', '5830 ☐ 5803', None, 1, '>')),
        Q(2, 'Write each set of numbers in order.',
          p('a', 'Start with the smallest.\n3, −6, 0, −1, 5', 'Answer:', 1, '−6, −1, 0, 3, 5'),
          p('b', 'Start with the largest.\n6052, 6502, 6025, 6250', 'Answer:', 1, '6502, 6250, 6052, 6025')),
        Q(3, 'Two numbers are marked with dots on the number line.',
          p('a', 'Write the two marked numbers.', 'Answer:', 1, '−5 and 1'),
          p('b', 'Write the whole number that is halfway between the two marked numbers.', 'Answer:', 1, '−2', '3 steps from each dot'),
          fig={'kind': 'numline', 'min': -6, 'max': 6, 'step': 1, 'marks': [-5, 1]}),
        H(4, 'One morning the temperature is −3 °C in Sa Pa. Seoul is 6 degrees colder than Sa Pa. The temperature in Oslo is −7 °C.\nWhich city is the coldest? Show how you know.',
          p(None, None, None, 2, 'Seoul', '6 degrees colder than −3 °C is −9 °C. −9 is further below zero than −7 and −3, so −9 < −7 < −3. 1 mark for −9 °C; 1 mark for Seoul with the comparison', lines=3)),
    ]),
    ('Working with special numbers', '4Ns.02', [
        Q(5, 'Answer these questions about square numbers.',
          p('a', 'Work out 7 × 7.', 'Answer:', 1, '49'), p('b', 'Work out 10 × 10.', 'Answer:', 1, '100'), p('c', 'Write the square number that is between 20 and 30.', 'Answer:', 1, '25', '5 × 5')),
        Q(6, 'Draw a ring around each square number.', p(None, None, None, 1, '16, 36 and 81', 'All three and no others', ring=['12', '16', '24', '36', '48', '81'], ringAll=True)),
        Q(7, 'Answer these questions about multiples.',
          p('a', 'Write the first five multiples of 9.', 'Answer:', 1, '9, 18, 27, 36, 45'),
          p('b', 'Write a number that is a multiple of both 3 and 5.', 'Answer:', 1, '15', 'Accept any multiple of 15, such as 30 or 45')),
        H(8, 'Pencils are sold in packs of 4. Erasers are sold in packs of 10. Thu wants to buy the same number of pencils and erasers.\nWhat is the smallest number of pencils she can buy? How many packs of pencils is this? Show how you know.',
          p(None, None, ['Number of pencils:', 'Packs of pencils:'], 2, '20 pencils, 5 packs', 'Multiples of 4: 4, 8, 12, 16, 20. Multiples of 10: 10, 20. The first number in both lists is 20, and 20 ÷ 4 = 5. 1 mark for 20', lines=3)),
    ]),
    ('Tests of divisibility', '4Nc.07', [
        Q(9, 'Complete the table. Write yes or no in each box.', p(None, None, None, 3, '74: yes, no, no. 135: no, yes, no. 390: yes, yes, yes', '1 mark for each correct row',
                                                                 table={'head': ['Number', 'Divisible by 2?', 'Divisible by 5?', 'Divisible by 10?'], 'rows': [['74', '', '', ''], ['135', '', '', ''], ['390', '', '', '']]})),
        Q(10, 'Draw a ring around each number that is divisible by 25.', p(None, None, None, 1, '250, 475 and 700', 'All three and no others. The last two digits are 00, 25, 50 or 75', ring=['250', '355', '475', '520', '700'], ringAll=True)),
        Q(11, 'Look at the number 1350.',
          p('a', 'Is 1350 divisible by 50? Explain how you know.', None, 1, 'Yes. Its last two digits are 50', lines=2),
          p('b', 'Is 1350 divisible by 100? Explain how you know.', None, 1, 'No. Its last two digits are not 00', lines=2)),
        H(12, 'I am a number between 700 and 800.\nI am divisible by 2, 5, 10, 25 and 50. I am not divisible by 100.\nWhat number am I? Show how you know.',
          p(None, None, 'Answer:', 2, '750', 'A number divisible by 50 ends in 00 or 50. A number that ends in 00 is divisible by 100, so the number ends in 50. 1 mark for “ends in 50” or “ends in 00 or 50”', lines=3)),
    ]))

# ---------------- Unit 16 Data Display and Interpretation ----------------
ice = {'vanilla': 30, 'mango': 25, 'chocolate': 45, 'coconut': 10}
pic = lambda n, k: '●' * (n // k) + ('◐' if n % k else '')
assert all(n % 5 == 0 for n in ice.values()) and pic(25, 10) == '●●◐' and pic(35, 10) == '●●●◐' and ice['chocolate'] - ice['mango'] == 20 and 13 / 2 == 6.5
birds = dict(zip(['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], [12, 7, 16, 4, 10]))
assert min(birds, key=birds.get) == 'Thu' and birds['Mon'] - birds['Thu'] == 8 and 4 * 2 == 8 and 4 * 10 == 40
water = dict(zip(range(2, 8), [1, 3, 5, 2, 4, 1]))
assert max(water, key=water.get) == 4 and sum(water.values()) == 16 and water[6] + water[7] == 5 and water[3] == 3
mode = lambda L: max(set(L), key=L.count)
names = [3, 5, 4, 3, 6, 4, 3, 5, 3, 4]
assert mode([7, 9, 7, 4, 9, 7]) == 7 and mode('cat dog fish dog cat dog'.split()) == 'dog' and [names.count(k) for k in (3, 4, 5, 6)] == [4, 3, 2, 1] and len(names) == 10
pets = {0: 3, 1: 5, 2: 4, 3: 2}; assert max(pets, key=pets.get) == 1
u16 = paper(16, 'Data Display and Interpretation',
    ('Pictograms and bar charts', '4Ss.03', [
        Q(1, 'The pictogram shows the ice creams that a shop sold in one day.\nKey: ● = 10 ice creams and ◐ = 5 ice creams',
          p('a', 'How many chocolate ice creams did the shop sell?', 'Answer:', 1, '45'),
          p('b', 'How many more chocolate ice creams than mango ice creams did it sell?', 'Answer:', 1, '20', '45 − 25'),
          p('c', 'The shop sold 35 strawberry ice creams. Draw the symbols for strawberry in the pictogram.', None, 1, pic(35, 10), '3 whole symbols and 1 half symbol'),
          table={'head': ['Flavour', 'Ice creams sold'], 'rows': [[f, pic(n, 10)] for f, n in ice.items()] + [['strawberry', '']]}),
        Q(2, 'The bar chart shows the number of birds that Lan saw in her garden each day.',
          p('a', 'How many birds did Lan see on Wednesday?', 'Answer:', 1, '16'),
          p('b', 'How many birds did she see on Tuesday?', 'Answer:', 1, '7', 'The bar ends halfway between 6 and 8'),
          p('c', 'On which day did she see the fewest birds?', 'Answer:', 1, 'Thursday (Thu)'),
          p('d', 'How many more birds did she see on Monday than on Thursday?', 'Answer:', 1, '8', '12 − 4'),
          fig={'kind': 'barchart', 'labels': list(birds), 'values': list(birds.values()), 'ymax': 18, 'step': 2, 'ylabel': 'Number of birds', 'xlabel': 'Day'}),
        Q(3, 'Hoa draws a pictogram. Her key is ● = 2 children. How many symbols does she draw to show 13 children?', p(None, None, 'Answer:', 1, '6½', '6 whole symbols and 1 half symbol')),
        Q(4, 'The scale on a bar chart goes up in steps of 10. Where does the bar for 35 end?', p(None, None, None, 1, 'Halfway between the lines for 30 and 40 (the middle choice)', ring=['on the line for 30', 'halfway between 30 and 40', 'on the line for 40'])),
        H(5, 'Two bar charts show the books read by Class 4A and Class 4B. On both charts the bar ends at the 4th line above 0.\nThe scale for Class 4A goes up in steps of 2. The scale for Class 4B goes up in steps of 10.\nKim says, “The two classes read the same number of books.” Is Kim correct? Explain how you know.',
          p(None, None, None, 2, 'No. Class 4A read 8 books and Class 4B read 40 books', '4 × 2 = 8 and 4 × 10 = 40. 1 mark for 8 or 40 seen, or for “no, the scales are different”', lines=3)),
    ]),
    ('Dot plots and interpreting data', '4Ss.04', [
        Q(6, 'The dot plot shows how many glasses of water some children drank yesterday. Each dot shows one child.',
          p('a', 'How many children drank 3 glasses of water?', 'Answer:', 1, '3'),
          p('b', 'What is the mode?', 'Answer:', 1, '4', '4 glasses has the tallest stack (5 dots). Do not accept 5'),
          p('c', 'How many children are shown on the dot plot altogether?', 'Answer:', 1, '16', '1 + 3 + 5 + 2 + 4 + 1'),
          p('d', 'How many children drank more than 5 glasses of water?', 'Answer:', 1, '5', '4 + 1'),
          fig={'kind': 'dotplot', 'labels': [str(k) for k in water], 'counts': list(water.values()), 'xlabel': 'Glasses of water'}),
        Q(7, 'Write the mode of each set of data.', p('a', '7, 9, 7, 4, 9, 7', 'Mode =', 1, '7'), p('b', 'cat, dog, fish, dog, cat, dog', 'Mode =', 1, 'dog')),
        Q(8, 'Ten children count the letters in their first names.\n3, 5, 4, 3, 6, 4, 3, 5, 3, 4',
          p('a', 'Complete the table.', None, 1, '4, 3, 2, 1', table={'head': ['Number of letters', '3', '4', '5', '6'], 'rows': [['Number of children', '', '', '', '']]}),
          p('b', 'Draw dots to complete the dot plot.', None, 1, '4 dots above 3, 3 dots above 4, 2 dots above 5 and 1 dot above 6', fig={'kind': 'dotplot', 'labels': ['3', '4', '5', '6'], 'counts': [0, 0, 0, 0], 'xlabel': 'Number of letters'})),
        Q(9, 'Put a tick in the correct box for each statement.',
          p(None, None, None, 2, 'True, True, False, True', TF2, tf=['The mode is the value that appears most often.', 'A set of data can have two modes.', 'The mode is always the biggest number.', 'The mode can be a word, such as “blue”.'])),
        H(10, 'A dot plot shows the number of pets that some children have. There are 3 dots above 0, 5 dots above 1, 4 dots above 2 and 2 dots above 3.\nSam says, “The mode is 5.” Explain Sam’s mistake and write the correct mode.',
          p(None, None, 'Mode =', 2, '1', 'Sam gave the number of dots in the tallest stack. The mode is the value under the tallest stack, which is 1 pet. 1 mark for the mistake explained, 1 mark for 1', lines=3)),
    ]))

# ---------------- Unit 17 Multiplication and Division ----------------
assert 40 * 6 == 240 and 7 * 6 == 42 and 47 * 6 == 282 and 58 * 7 == 406 and 236 * 4 == 944 and 305 * 8 == 2440 and 300 * 4 == 1200 and 297 * 4 == 1188
assert 45 * 7 == 315 and 132 * 6 == 792 and 25 * 8 == 200 and 792 + 200 == 992
assert 96 // 6 == 16 and 96 % 6 == 0 and 315 // 5 == 63 and 315 % 5 == 0 and 432 // 8 == 54 and 432 % 8 == 0
assert divmod(47, 4) == (11, 3) and divmod(139, 6) == (23, 1) and 43 * 7 == 301 and divmod(75, 6) == (12, 3)
assert 53 % 5 == 3 and 120 // 6 == 20 and 64 // 4 == 16 and 64 % 4 == 0 and 150 - 6 == 144 and 144 // 8 == 18 and 144 % 8 == 0
u17 = paper(17, 'Multiplication and Division',
    ('Developing written methods of multiplication', '4Nc.08', [
        Q(1, 'Lan uses a grid to work out 47 × 6.',
          p('a', 'Write the two missing numbers in the grid.', ['40 × 6 =', '7 × 6 ='], 1, '240 and 42'),
          p('b', 'Write the answer to 47 × 6.', '47 × 6 =', 1, '282', '240 + 42'),
          fig={'kind': 'areamodel', 'side': ['6'], 'top': ['40', '7'], 'cells': [['?', '?']]}),
        Q(2, 'Work out. Show your working.', p('a', '58 × 7', '=', 1, '406', lines=3), p('b', '236 × 4', '=', 1, '944', lines=3), p('c', '305 × 8', '=', 1, '2440', lines=3)),
        Q(3, 'Which is the best estimate for 297 × 4?', p(None, None, None, 1, '1200', '300 × 4', ring=['120', '800', '1200', '12 000'])),
        Q(4, 'Vy reads for 45 minutes every day. How many minutes does she read in 7 days?', p(None, None, 'Answer:', 2, '315 minutes', '45 × 7. 1 mark for 280 or 35 seen, or a correct method with one mistake', unit='minutes', lines=3)),
        H(5, 'A café buys 132 packs of juice and 25 packs of water. Each pack of juice holds 6 bottles. Each pack of water holds 8 bottles.\nHow many bottles does the café buy altogether? Show your working.',
          p(None, None, 'Answer:', 2, '992', '132 × 6 = 792 and 25 × 8 = 200. 792 + 200 = 992. 1 mark for 792 or 200', unit='bottles', lines=4)),
    ]),
    ('Developing written methods of division', '4Nc.09', [
        Q(6, 'Work out. Show your working.', p('a', '96 ÷ 6', '=', 1, '16', lines=3), p('b', '315 ÷ 5', '=', 1, '63', lines=3), p('c', '432 ÷ 8', '=', 1, '54', lines=3)),
        Q(7, 'Work out. Write each answer with a remainder.', p('a', '47 ÷ 4', '=', 1, '11 r 3', lines=2), p('b', '139 ÷ 6', '=', 1, '23 r 1', lines=2)),
        Q(8, 'Dung works out that 301 ÷ 7 = 43. Write a multiplication that he can use to check his answer.', p(None, None, 'Answer:', 1, '43 × 7 = 301', 'Accept 7 × 43 = 301')),
        Q(9, 'Use this fact: 75 ÷ 6 = 12 remainder 3',
          p('a', 'Eggs are packed in boxes of 6. How many full boxes can be made from 75 eggs?', 'Answer:', 1, '12'),
          p('b', 'A minibus carries 6 children. How many minibuses are needed to carry 75 children?', 'Answer:', 1, '13', 'One more minibus is needed for the 3 children left over')),
        Q(10, 'Put a tick in the correct box for each statement.',
          p(None, None, None, 2, 'True, False, True, True', TF2, tf=['53 ÷ 5 has a remainder of 3.', '120 ÷ 6 = 2', 'A remainder is always smaller than the number you divide by.', '64 ÷ 4 = 16'])),
        H(11, 'Hoa has 150 beads. She keeps 6 beads. She shares the rest equally among 8 friends.\nHow many beads does each friend get? Show your working.',
          p(None, None, 'Answer:', 2, '18', '150 − 6 = 144 and 144 ÷ 8 = 18. 1 mark for 144', lines=4)),
    ]))

# ---------------- Unit 18 Position, Direction and Movement ----------------
mv = lambda pt, dx=0, dy=0: (pt[0] + dx, pt[1] + dy)
assert mv((1, 5), dx=4) == (5, 5) and mv((5, 5), dy=-3) == (5, 2) and (6 - 1, 5 - 2) == (5, 3)
TRI = [(1, 2), (3, 2), (3, 5)]; assert [mv(c, 4, 2) for c in TRI] == [(5, 4), (7, 4), (7, 7)]
assert ['north', 'east', 'south', 'west'][(3 + 1) % 4] == 'north' and mv((7, 5), -3, -4) == (4, 1)
flipx = lambda cs, m: sorted((2 * m - 1 - x, y) for x, y in cs); flipy = lambda cs, m: sorted((x, 2 * m - 1 - y) for x, y in cs)   # squares, mirror on the grid line m
S7 = [(1, 0), (1, 1), (1, 2), (2, 2), (3, 2)]; S8 = [(1, 0), (1, 1), (2, 1), (3, 1), (3, 2)]
assert flipx(S7, 4) == [(4, 2), (5, 2), (6, 0), (6, 1), (6, 2)] and flipy(S8, 3) == [(1, 4), (1, 5), (2, 4), (3, 3), (3, 4)]
assert (2 * 5 - 1, 4) == (9, 4) and (2 * 5 - 4, 7) == (6, 7)
HA = [(1, 0), (1, 1), (1, 2), (2, 2)]; HB = [(x + 4, y) for x, y in HA]; assert flipx(HA, 4) == [(5, 2), (6, 0), (6, 1), (6, 2)] != sorted(HB)
grid = lambda **k: {'kind': 'coord', 'x': [0, 9], 'y': [0, 8], **k}
u18 = paper(18, 'Position, Direction and Movement',
    ('Position and movement', '4Gp.01', [
        Q(1, 'Look at the points on the grid.',
          p('a', 'Write the coordinates of point A.', 'A =', 1, '(3, 6)'),
          p('b', 'Write the coordinates of point B.', 'B =', 1, '(5, 2)'),
          p('c', 'Write the coordinates of point C.', 'C =', 1, '(0, 4)'),
          p('d', 'Plot the point (7, 1) on the grid. Label it D.', None, 1, 'A point 7 across and 1 up, labelled D'),
          fig=grid(points=[{'x': 3, 'y': 6, 'l': 'A'}, {'x': 5, 'y': 2, 'l': 'B'}, {'x': 0, 'y': 4, 'l': 'C'}])),
        Q(2, 'A boat is at (1, 5) on a map. North is up the page.',
          p('a', 'The boat moves 4 squares east. Write its new coordinates.', 'Answer:', 1, '(5, 5)'),
          p('b', 'Then the boat moves 3 squares south. Write its new coordinates.', 'Answer:', 1, '(5, 2)')),
        Q(3, 'Point P is at (1, 2). It is translated to (6, 5). Describe the translation.', p(None, None, ['squares right:', 'squares up:'], 2, '5 squares right and 3 squares up', '1 mark for each. Accept 5 east and 3 north')),
        Q(4, 'Translate triangle A 4 squares right and 2 squares up. Draw the new triangle.',
          p(None, None, None, 2, 'A triangle with corners at (5, 4), (7, 4) and (7, 7)', '1 mark for a triangle of the same size moved 4 right or 2 up, or for two corners correct',
            fig=grid(polys=[{'pts': [list(c) for c in TRI], 'l': 'A'}]))),
        Q(5, 'Linh faces west. She makes a quarter turn clockwise. Which direction does she face now?', p(None, None, 'Answer:', 1, 'north')),
        H(6, 'A drone moves 3 squares east and then 4 squares north. It finishes at (7, 5).\nWhere did the drone start? Show how you know.',
          p(None, None, 'Answer:', 2, '(4, 1)', 'Go back 3 west and 4 south: 7 − 3 = 4 and 5 − 4 = 1. 1 mark for one correct coordinate', lines=3)),
    ]),
    ('Reflecting 2D shapes', '4Gp.02', [
        Q(7, 'The dashed line is a mirror line. Shade squares to show the reflection of the shape in the mirror line.',
          p(None, None, None, 2, 'Top row: the 3rd square to the right of the line. Middle row: the 3rd square. Bottom row: the 1st, 2nd and 3rd squares', '1 mark for three or four squares correct, or for a correct shape one square out of place',
            fig=cells(S7, 8, 3, mirror={'x': 4}))),
        Q(8, 'The dashed line is a mirror line. Shade squares to show the reflection of the shape in the mirror line.',
          p(None, None, None, 2, 'Below the line, counting down: row 1 has the 4th square, row 2 has the 2nd, 3rd and 4th squares, row 3 has the 2nd square (counting from the left)', '1 mark for three or four squares correct, or for a correct shape one square out of place',
            fig=cells(S8, 5, 6, mirror={'y': 3}))),
        Q(9, 'A point is 4 squares from a mirror line. The point is reflected in the line.',
          p('a', 'How far is the image from the mirror line?', 'Answer:', 1, '4', unit='squares'),
          p('b', 'How far is the image from the point?', 'Answer:', 1, '8', '4 + 4', unit='squares')),
        Q(10, 'The dashed line is a mirror line.',
          p('a', 'P is reflected in the mirror line. Write the coordinates of its image.', 'Answer:', 1, '(9, 4)', 'P is 4 squares from the line, so the image is 4 squares on the other side'),
          p('b', 'Q is reflected in the mirror line. Write the coordinates of its image.', 'Answer:', 1, '(6, 7)'),
          fig={'kind': 'coord', 'x': [0, 10], 'y': [0, 8], 'points': [{'x': 1, 'y': 4, 'l': 'P'}, {'x': 4, 'y': 7, 'l': 'Q'}], 'lines': [{'x': 5, 'dash': True}]}),
        Q(11, 'Put a tick in the correct box for each statement.',
          p(None, None, None, 2, 'True, True, False, True', TF2, tf=['A reflected shape is the same size as the first shape.', 'A point on the mirror line does not move.', 'A reflection in a vertical mirror line turns a shape upside down.', 'A corner and its image are the same distance from the mirror line.'])),
        H(12, 'The dashed line is a mirror line. An draws shape B. He says, “Shape B is the reflection of shape A.”\nIs An correct? Explain how you know.',
          p(None, None, None, 2, 'No. Shape B is a slide of shape A, not a flip. In a reflection the tall part would be 2 squares from the line on both sides and the foot would point towards the line',
            '1 mark for “no” with a reason that is not complete, such as “it is facing the same way”', lines=3),
          fig=cells([c + (None, 'A' if c == (1, 0) else '') for c in HA] + [c + ('#FDE2C8', 'B' if c == (5, 0) else '') for c in HB], 8, 3, mirror={'x': 4})),
    ]))

write([u10, u11, u12, u13, u14, u15, u16, u17, u18], marks=(20, 30), questions=(10, 14))
