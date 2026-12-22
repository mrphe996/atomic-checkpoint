#!/usr/bin/env python3
"""End of Unit Test papers: Primary Maths Stage 5, Units 10-18 (Camday originals, see BRIEF.md + BRIEF-primary.md).
Writes web/content/eou/stage15-unit<10..18>.json and .key.json. Every computable answer is asserted next to its unit."""
import itertools, json
from fractions import Fraction as Fr
from eoulib import P, Q, H, write

KEY, N = {}, itertools.count(1)


def p(l, q, a, m, ans, note=None, **k):   # a part and its key entry, written together so they cannot drift apart
    return P(l, q, a, m, **k), (l or '', {'a': ans, **({'note': note} if note else {})})


def tf(rows, **k):   # true/false table; the key comes from the Python truth values
    return p(None, None, None, 2, ', '.join(str(bool(t)) for _, t in rows), '2 marks for all four; 1 mark for three correct', tf=[s for s, _ in rows], **k)


def _q(F):
    def f(stem, *parts, **k):
        n = next(N); KEY[str(n)] = dict(e for _, e in parts); return F(n, stem, *[x for x, _ in parts], **k)
    return f


q, h = _q(Q), _q(H)
TICK = 'Put a tick in the correct box for each statement.'


def paper(unit, title, *sections):
    global KEY
    pp = {'unit': unit, 'title': title, 'minutes': 40, 'calculator': False, 'sections': [{'k': k, 'title': t, 'code': c, 'qs': qs} for k, t, c, qs in sections]}
    text = json.dumps(pp, ensure_ascii=False)
    for d in KEY.values():   # as E3 in tests/e2e_eou.py: a long answer must not be printed on the paper
        for e in d.values(): assert len(e['a']) <= 6 or e['a'] not in text, (unit, e['a'])
    out, KEY = (pp, KEY), {}
    return out


def angle(a): return 'acute' if a < 90 else 'right' if a == 90 else 'obtuse' if a < 180 else 'straight'


def hm(t): return int(t[:2]) * 60 + int(t[3:])            # '09:40' -> minutes
def clock(m): return f'{m // 60 % 24:02d}:{m % 60:02d}'    # minutes -> '09:40'


# ---------------- Unit 10 Angles ----------------
assert [angle(a) for a in (72, 90, 154, 9)] == ['acute', 'right', 'obtuse', 'acute'] and angle(125) == 'obtuse' and 55 + 125 == 180
assert 90 // 2 < 89 < 90 < 100 and 35 + 48 == 83 and 90 - 83 == 7 and 136 // 2 == 68 and angle(68) == 'acute'
assert 180 - 52 == 128 and 180 - 40 - 65 == 75 and 180 - 112 == 68 and 180 // 4 == 45 and 180 // 5 == 36 and 60 + 70 + 60 == 190
pairs = [(95, 85), (120, 70), (45, 135), (108, 82), (16, 164)]
assert [a + b == 180 for a, b in pairs] == [True, False, True, False, True]
assert 50 + 60 + 70 == 180 and (180 - 30) // 3 == 50
u10 = paper('stage15-unit10', 'Angles',
    ('A', 'Estimating and measuring angles', '5Gg.05', [
        q('Write the type of each angle. Choose from: acute, right angle, obtuse.', p('a', '72°', 'Answer:', 1, 'acute'), p('b', '90°', 'Answer:', 1, 'right'), p('c', '154°', 'Answer:', 1, 'obtuse'), p('d', '9°', 'Answer:', 1, 'acute')),
        q('Draw a ring around the best estimate for the size of the marked angle.', p(None, None, None, 1, '125°', ring=['35°', '65°', '125°', '170°']), fig={'kind': 'anglept', 'angles': [125], 'labels': ['?']}),
        q('Tuan measures an obtuse angle with a protractor. The two scales show 55° and 125°.',
          p('a', 'Write the size of the angle.', 'Answer:', 1, '125°'),
          p('b', 'Explain how you know which scale to read.', None, 1, 'The angle is obtuse, so it is more than 90°. Read the scale that gives 125°, not 55°.', lines=2)),
        q('Write these angles in order of size. Start with the smallest.\n100°,  a right angle,  89°,  half a right angle', p(None, None, 'Answer:', 1, 'half a right angle (45°), 89°, a right angle (90°), 100°', lines=1)),
        q('A gate opens through 35°. Then it opens another 48°.', p('a', 'How many degrees has the gate opened altogether?', 'Answer:', 1, '83°'), p('b', 'How many more degrees must the gate open to make a right angle?', 'Answer:', 1, '7°')),
        q(TICK, tf([('An angle of 91° is obtuse.', angle(91) == 'obtuse'), ('Every acute angle is smaller than a right angle.', True), ('Two right angles make 160°.', 2 * 90 == 160), ('An angle of 180° is obtuse.', angle(180) == 'obtuse')])),
        h('Angle P is obtuse.',
          p('a', 'Angle P is 136°. Work out half of angle P. Write the type of this new angle.', ['Half of angle P =', 'Type of angle:'], 1, '68°, acute'),
          p('b', 'Hung says, “Half of any obtuse angle is an acute angle.” Is Hung correct? Explain how you know.', None, 2, 'Yes. An obtuse angle is less than 180°, so half of it is less than 90°.', '1 mark for “less than 180°” (or two correct examples); 1 mark for “so half is less than 90°, which is acute”', lines=3)),
    ]),
    ('B', 'Angles on a straight line', '5Gg.06', [
        q('The two angles are on a straight line. Find the size of angle x.', p(None, None, 'x =', 1, '128°'), fig={'kind': 'anglept', 'line': True, 'angles': [52, 128], 'labels': ['52°', 'x']}),
        q('The three angles are on a straight line. Find the size of angle y. Show your working.', p(None, None, 'y =', 2, '75°', 'M1 for 40 + 65 = 105 or 180 − 40 − 65', lines=2), fig={'kind': 'anglept', 'line': True, 'angles': [40, 75, 65], 'labels': ['40°', 'y', '65°']}),
        q('Draw a ring around each pair of angles that can make a straight line.', p(None, None, None, 2, '95° and 85°; 45° and 135°; 16° and 164°', '2 marks for all three and no others; 1 mark for two correct and no more than one wrong', ring=[f'{a}° and {b}°' for a, b in pairs], ringAll=True)),
        q('Nam opens his laptop. The screen makes an angle of 112° with the keyboard. He pushes the screen back until the screen and the keyboard make one straight line.\nThrough how many more degrees does the screen turn?', p(None, None, 'Answer:', 1, '68°', lines=1)),
        q('Equal angles are on a straight line. How big is each angle when there are', p('a', '4 equal angles?', 'Answer:', 1, '45°'), p('b', '5 equal angles?', 'Answer:', 1, '36°')),
        q('Anna says, “Angles of 60°, 70° and 60° fit together on a straight line.”\nIs Anna correct? Show how you know.', p(None, None, None, 2, 'No. 60 + 70 + 60 = 190°, not 180°.', '1 mark for 190; 1 mark for “No” with a comparison to 180°', lines=2)),
        h('Three angles are on a straight line. The second angle is 10° bigger than the first angle. The third angle is 10° bigger than the second angle.\nFind the size of each angle. Show your working.',
          p(None, None, ['First angle =', 'Second angle =', 'Third angle ='], 3, '50°, 60°, 70°', 'M1 for 180 − 30 = 150 (or a trial that totals 180); M1 for 150 ÷ 3 = 50; A1 for all three angles', lines=3)),
    ]))

# ---------------- Unit 11 Multiplication and Division ----------------
assert 236 * 4 == 944 and 507 * 8 == 4056 and 34 * 27 == 918 == 680 + 238 and 60 * 30 == 1800
assert (40 * 20, 6 * 20, 40 * 3, 6 * 3) == (800, 120, 120, 18) and 800 + 120 + 120 + 18 == 46 * 23 == 1058 and 185 * 7 == 1295 == 700 + 560 + 35
assert 42 * 36 == 1512 == 1212 + 40 * 6 + 2 * 30 and 42 * 30 == 1260 and 42 * 6 == 252
assert 72 // 3 == 24 and 448 // 7 == 64 and 915 // 5 == 183 and 72 % 3 == 448 % 7 == 915 % 5 == 0
assert divmod(317, 6) == (52, 5) and divmod(190, 8) == (23, 6) and divmod(150, 9) == (16, 6) and [n for n in range(60, 71) if n % 8 == 3] == [67]
by50 = [350, 525, 1000, 4250, 905]
assert [n for n in by50 if n % 50 == 0] == [350, 1000, 4250]
assert [d for d in range(10) if (470 + d) % 5 == 0 and (470 + d) % 10] == [5] and [d for d in range(10) if (620 + d) % 4 == 0] == [0, 4, 8] and 1362 % 4 and 62 % 4
assert [n for n in range(411, 490) if n % 25 == 0] == [425, 450, 475] and [n for n in range(411, 490) if n % 50 == 0] == [450] and 450 % 4
u11 = paper('stage15-unit11', 'Multiplication and Division',
    ('A', 'Multiplication', '5Nc.04', [
        q('Work out.', p('a', '236 × 4', '=', 1, '944', lines=2), p('b', '507 × 8', '=', 1, '4056', lines=2), p('c', '34 × 27', '=', 2, '918', 'M1 for 34 × 20 = 680 and 34 × 7 = 238 (or a grid with three correct parts)', lines=3)),
        q('Draw a ring around the best estimate for 58 × 31.', p(None, None, None, 1, '1800', '60 × 30', ring=['180', '1500', '1800', '18 000'])),
        q('Complete the grid to work out 46 × 23.', p(None, None, '46 × 23 =', 2, '1058', 'Grid: 800 and 120, then 120 and 18. 1 mark for the four parts; 1 mark for the total', table={'head': ['×', '40', '6'], 'rows': [['20', '', ''], ['3', '', '']]})),
        q('A ferry carries 185 people on each trip. It makes 7 trips. Every trip is full.\nHow many people does the ferry carry altogether?', p(None, None, 'Answer:', 2, '1295', 'M1 for 185 × 7 with one part correct (700, 560 or 35)', lines=2)),
        h('Minh works out 42 × 36 like this.\n40 × 30 = 1200\n2 × 6 = 12\n1200 + 12 = 1212',
          p('a', 'Explain the mistake Minh has made.', None, 1, 'He has left out two parts: 40 × 6 and 2 × 30.', lines=2),
          p('b', 'Work out the correct answer to 42 × 36.', 'Answer:', 2, '1512', 'M1 for 240 and 60 (or 42 × 30 = 1260 and 42 × 6 = 252)', lines=3)),
    ]),
    ('B', 'Division', '5Nc.05', [
        q('Work out.', p('a', '72 ÷ 3', '=', 1, '24', lines=2), p('b', '448 ÷ 7', '=', 1, '64', lines=2), p('c', '915 ÷ 5', '=', 1, '183', lines=2)),
        q('Work out 317 ÷ 6. Write your answer with a remainder.', p(None, None, 'Answer:', 2, '52 r 5', '1 mark for 52; 1 mark for remainder 5', lines=2)),
        q('A baker has 190 bread rolls. She packs them in bags of 8.', p('a', 'How many full bags can she make?', 'Answer:', 1, '23', lines=2), p('b', 'How many rolls are left over?', 'Answer:', 1, '6')),
        q('A lift can hold 9 people. 150 people are waiting to use the lift.\nWhat is the smallest number of trips needed to carry all of them? Show your working.', p(None, None, 'Answer:', 2, '17', 'M1 for 150 ÷ 9 = 16 r 6; A1 for rounding up to 17', lines=2)),
        h('Lan has between 60 and 70 stickers. She shares them equally between 8 friends and has 3 stickers left over.\nHow many stickers does Lan have? Show how you know.', p(None, None, 'Answer:', 2, '67', 'M1 for 8 × 8 = 64 (or another correct trial); A1 for 64 + 3 = 67', lines=3)),
    ]),
    ('C', 'Tests of divisibility', '5Nc.06', [
        q(TICK, tf([('736 is divisible by 4.', 736 % 4 == 0), ('1450 is divisible by 100.', 1450 % 100 == 0), ('2075 is divisible by 25.', 2075 % 25 == 0), ('918 is divisible by 5.', 918 % 5 == 0)])),
        q('Draw a ring around each number that is divisible by 50.', p(None, None, None, 1, '350, 1000 and 4250', 'all three and no others', ring=[str(n) for n in by50], ringAll=True)),
        q('A digit is missing from each number.',
          p('a', 'Write one digit so that 47☐ is divisible by 5 but not by 10.', '☐ =', 1, '5'),
          p('b', 'Write all the digits that make 62☐ divisible by 4.', 'Answer:', 2, '0, 4 and 8', '620, 624, 628. 2 marks for all three and no others; 1 mark for two correct')),
        q('Use a divisibility test to explain why 1362 is not divisible by 4.', p(None, None, None, 1, 'The last two digits make 62, and 62 is not a multiple of 4 (4 × 15 = 60, 4 × 16 = 64).', lines=2)),
        h('A number is between 410 and 490. It is divisible by 25 and it is divisible by 2.',
          p('a', 'What is the number? Show how you know.', 'Answer:', 2, '450', 'M1 for listing 425, 450, 475 (or for “it ends in 00 or 50”); A1 for 450', lines=2),
          p('b', 'Is your number divisible by 4? Explain how you know.', None, 1, 'No. The last two digits make 50, and 50 is not a multiple of 4.', lines=2)),
    ]))

# ---------------- Unit 12 Data ----------------
travel = 'W B B C W S B W B C B W S B B W C B W B'.split()
assert len(travel) == 20 and [travel.count(x) for x in 'WBCS'] == [6, 9, 3, 2] and 6 - 3 == 3
assert (4 * 6, 5 * 6 - 2 * 6, Fr(15, 6)) == (24, 18, Fr(5, 2))
goals = [3, 5, 4, 2, 0, 1]   # matches with 0, 1, 2, 3, 4, 5 goals
assert sum(goals) == 15 and goals.index(max(goals)) == 1 and sum(g * n for g, n in enumerate(goals)) == 24
fruit = dict(Mango=14, Banana=20, Orange=10, Apple=16, Pear=8)
assert fruit['Banana'] - fruit['Pear'] == 12 and all(v % 2 == 0 for v in fruit.values())
assert Fr(28) / Fr(7, 2) == 8 and Fr(44, 8) == Fr(11, 2)
parcels = [3, 12, 27, 8, 15, 21, 34, 9, 18, 25, 11, 6, 30, 14, 22, 19]
assert len(parcels) == 16 and [sum(1 for x in parcels if x // 10 == g) for g in range(4)] == [4, 6, 4, 2] and sum(1 for x in parcels if x >= 20) == 6
puzzle = [2, 7, 10, 5, 1]
assert puzzle.index(max(puzzle)) == 2 and puzzle[0] + puzzle[1] == 9
puppy = [2, 3, 5, 9, 11, 12, 13]
rise = [b - a for a, b in zip(puppy, puppy[1:])]
assert puppy[4] == 11 and rise.index(max(rise)) == 2 and rise.count(max(rise)) == 1 and puppy[5] - puppy[1] == 9 and (puppy[2] + puppy[3]) / 2 == 7
assert 30 - 4 - 11 - 6 == 9 and 11 + 6 == 17 > 30 / 2
u12 = paper('stage15-unit12', 'Data',
    ('A', 'Representing and interpreting data', '5Ss.01', [
        q('Kim asks 20 children how they travel to school.\nW = walk,  B = bus,  C = car,  S = scooter\n' + ' '.join(travel[:10]) + '\n' + ' '.join(travel[10:]),
          p('a', 'Complete the table.', None, 2, 'Walk 6, Bus 9, Car 3, Scooter 2', '2 marks for four correct frequencies; 1 mark for three correct, or for correct tallies only', table={'head': ['Travel', 'Tally', 'Frequency'], 'rows': [['Walk', '', ''], ['Bus', '', ''], ['Car', '', ''], ['Scooter', '', '']]}),
          p('b', 'Which way of travelling is the mode?', 'Answer:', 1, 'bus'),
          p('c', 'How many more children walk than come by car?', 'Answer:', 1, '3')),
        q('The pictogram shows the number of books borrowed from a class library.\nKey: ● = 6 books',
          p('a', 'How many books were borrowed on Tuesday?', 'Answer:', 1, '24'),
          p('b', 'How many more books were borrowed on Thursday than on Wednesday?', 'Answer:', 1, '18'),
          p('c', 'On Friday, 15 books were borrowed. How many symbols are needed to show Friday?', 'Answer:', 1, '2½', 'two whole symbols and one half symbol'),
          table={'head': ['Day', 'Books borrowed'], 'rows': [['Monday', '● ● ●'], ['Tuesday', '● ● ● ●'], ['Wednesday', '● ●'], ['Thursday', '● ● ● ● ●']]}),
        q('The dot plot shows the number of goals a football team scored in each match.',
          p('a', 'How many matches did the team play?', 'Answer:', 1, '15'),
          p('b', 'Which number of goals is the mode?', 'Answer:', 1, '1'),
          p('c', 'How many goals did the team score altogether? Show your working.', 'Answer:', 2, '24', 'M1 for 5 + 8 + 6 + 5 (at least three correct products)', lines=2),
          fig={'kind': 'dotplot', 'labels': [str(i) for i in range(6)], 'counts': goals, 'xlabel': 'Goals scored in a match'}),
        q('The bar chart shows the fruit sold at a market stall in one morning.',
          p('a', 'How many mangoes were sold?', 'Answer:', 1, '14'),
          p('b', 'How many more bananas than pears were sold?', 'Answer:', 1, '12'),
          fig={'kind': 'barchart', 'labels': list(fruit), 'values': list(fruit.values()), 'ymax': 24, 'step': 4, 'ylabel': 'Number sold', 'xlabel': 'Fruit'}),
        q(TICK, tf([('A pictogram needs a key.', True), ('The bars in a bar chart should have different widths.', False), ('A dot plot has one dot for each piece of data.', True), ('The mode is the value that appears least often.', False)])),
        h('One row of a pictogram has 3 whole symbols and one half symbol. The row shows 28 people.',
          p('a', 'How many people does one whole symbol show? Show your working.', 'Answer:', 2, '8', 'M1 for 7 half symbols, so 28 ÷ 7 = 4 people for each half symbol', lines=2),
          p('b', 'How many symbols are needed to show 44 people?', 'Answer:', 1, '5½', 'five whole symbols and one half symbol')),
    ]),
    ('B', 'Frequency diagrams and line graphs', '5Ss.02', [
        q('Here are the masses, in kilograms, of 16 parcels.\n' + ', '.join(map(str, parcels[:8])) + '\n' + ', '.join(map(str, parcels[8:])),
          p('a', 'Complete the grouped frequency table.', None, 2, '4, 6, 4, 2', '2 marks for all four; 1 mark for three correct', table={'head': ['Mass (kg)', '0–9', '10–19', '20–29', '30–39'], 'rows': [['Frequency', '', '', '', '']]}),
          p('b', 'How many parcels have a mass of 20 kg or more?', 'Answer:', 1, '6')),
        q('The frequency diagram shows how long some children took to finish a puzzle.',
          p('a', 'How many children took 10–19 minutes?', 'Answer:', 1, '7'),
          p('b', 'Which group has the most children?', 'Answer:', 1, '20–29'),
          p('c', 'How many children took less than 20 minutes?', 'Answer:', 1, '9'),
          fig={'kind': 'barchart', 'gap': False, 'labels': ['0–9', '10–19', '20–29', '30–39', '40–49'], 'values': puzzle, 'ymax': 10, 'step': 1, 'ylabel': 'Number of children', 'xlabel': 'Time (minutes)'}),
        q('Which of these is best shown on a line graph?', p(None, None, None, 1, 'The tea temperature (the second one)', 'it changes over time', ring=['The favourite colours of a class', 'The temperature of a cup of tea each minute', 'The number of pets that children have'])),
        q('The line graph shows the mass of a puppy from birth to 6 months old.',
          p('a', 'What was the mass of the puppy at 4 months?', 'Answer:', 1, '11 kg'),
          p('b', 'Between which two months did the mass go up the most?', 'Answer:', 1, 'from month 2 to month 3', 'it went up 4 kg'),
          p('c', 'How much mass did the puppy gain from month 1 to month 5?', 'Answer:', 1, '9 kg'),
          p('d', 'Estimate the mass of the puppy at 2½ months.', 'Answer:', 1, '7 kg', 'halfway between 5 kg and 9 kg; accept 6.5 to 7.5'),
          fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 6, 'step': 1, 'label': 'Age (months)'}, 'y': {'min': 0, 'max': 14, 'step': 1, 'label': 'Mass (kg)'}, 'series': [{'pts': [[i, v] for i, v in enumerate(puppy)]}]}),
        q(TICK, tf([('A score of 20 goes in the group 20–29.', True), ('A frequency diagram has gaps between its bars.', False), ('The groups 0–10 and 10–20 are good groups to use together.', False), ('On a line graph, the points are joined with lines.', True)])),
        h('The table shows the quiz scores of 30 children. One frequency is missing.',
          p('a', 'Work out the missing frequency.', 'Answer:', 1, '9', lines=1),
          p('b', 'Ha says, “More than half of the children scored 20 or more.” Is Ha correct? Explain how you know.', None, 2, 'Yes. 11 + 6 = 17 children scored 20 or more, and half of 30 is 15.', '1 mark for 17; 1 mark for comparing with 15 (half of 30)', lines=2),
          table={'head': ['Score', '0–9', '10–19', '20–29', '30–39'], 'rows': [['Frequency', '4', '', '11', '6']]}),
    ]))

# ---------------- Unit 13 Ratio and Proportion ----------------
assert [2 * k for k in (2, 3)] == [4, 6] and [5 * k for k in (2, 3)] == [10, 15] and 25 // 5 * 2 == 10
assert 24 // 4 * 3 == 18 and 18 + 24 == 42 and 6 * 4 == 24 and 15 // 3 * 5 == 25
same = ['5 : 3', '6 : 8', '9 : 15', '13 : 15']
assert [s for s in same if Fr(*map(int, s.split(' : '))) == Fr(3, 5)] == ['9 : 15']
assert Fr(12, 8) == Fr(3, 2) == Fr(6, 4) and 8 // 2 * 3 == 12 and 15 - 12 == 3 and 8 + 12 == 20 and 15 // 3 * 2 > 8
tiles = '■ ■ □ ■ ■ □ ■ ■ □ ■ ■ □'
assert Fr(tiles.count('■'), len(tiles.split())) == Fr(2, 3) and 30 // 3 == 10
assert 45 // 5 * 3 == 27 and 45 - 27 == 18 and (300 * 2, 300 * 3, 6 * 2, 6 * 3) == (600, 900, 12, 18) and 30 // 2 - 30 // 10 * 3 == 6
assert 9 - 4 == 5 and 18 // 9 * 4 == 8 and 1 + 6 == 7 and 42 // 7 * 6 == 36
u13 = paper('stage15-unit13', 'Ratio and Proportion',
    ('A', 'Ratio', '5Nf.07', [
        q('A fish tank has 5 gold fish and 8 black fish. Write the ratio of', p('a', 'gold fish to black fish', 'Answer:', 1, '5 : 8'), p('b', 'black fish to gold fish', 'Answer:', 1, '8 : 5')),
        q('For every 2 cups of rice, a cook uses 5 cups of water. Complete the table.', p(None, None, None, 2, 'Water: 10 and 15. Rice: 10', '2 marks for all three; 1 mark for two correct', table={'head': ['Cups of rice', '2', '4', '6', ''], 'rows': [['Cups of water', '5', '', '', '25']]})),
        q('A bracelet has 3 green beads for every 4 white beads. Thu uses 24 white beads.', p('a', 'How many green beads does she use?', 'Answer:', 1, '18', lines=1), p('b', 'How many beads does she use altogether?', 'Answer:', 1, '42')),
        q('Use each ratio to find the missing amount.',
          p('a', 'The ratio of cats to dogs is 1 : 4. There are 6 cats. How many dogs are there?', 'Answer:', 1, '24'),
          p('b', 'The ratio of apples to pears is 5 : 3. There are 15 pears. How many apples are there?', 'Answer:', 1, '25')),
        q('Draw a ring around the ratio that is the same as 3 : 5.', p(None, None, None, 1, '9 : 15', '3 × 3 = 9 and 5 × 3 = 15', ring=same)),
        q('A club has 12 boys and 8 girls. ' + TICK, tf([('For every 3 boys there are 2 girls.', True), ('The ratio of girls to boys is 12 : 8.', False), ('For every 4 girls there are 6 boys.', True), ('There are 2 boys for every 3 girls.', False)])),
        h('To make green paint, Ben mixes 2 tins of yellow paint for every 3 tins of blue paint. He has 8 tins of yellow paint and 15 tins of blue paint.',
          p('a', 'Ben uses all 8 tins of yellow paint. How many tins of blue paint does he need?', 'Answer:', 1, '12', lines=1),
          p('b', 'How many tins of green paint does he make, and how many tins of blue paint are left over?', ['Green paint:', 'Blue paint left over:'], 2, '20 tins of green paint; 3 tins of blue paint left over', '1 mark each (8 + 12 = 20; 15 − 12 = 3)', lines=2)),
    ]),
    ('B', 'Proportion', '5Nf.08', [
        q('Here is a row of tiles.\n' + tiles,
          p('a', 'Write the missing number: ☐ in every 3 tiles are black.', '☐ =', 1, '2'),
          p('b', 'What fraction of the tiles are black?', 'Answer:', 1, '2/3', 'accept 8/12'),
          p('c', 'The pattern carries on until there are 30 tiles. How many tiles are white?', 'Answer:', 1, '10', lines=1)),
        q('3 in every 5 children in a choir are girls. There are 45 children in the choir.', p('a', 'How many girls are in the choir?', 'Answer:', 1, '27', lines=1), p('b', 'How many boys are in the choir?', 'Answer:', 1, '18')),
        q('A recipe for 4 people uses 300 g of noodles and 6 prawns. Complete the table.', p(None, None, None, 2, 'Noodles: 600 g and 900 g. Prawns: 12 and 18', '2 marks for all four; 1 mark for two or three correct', table={'head': ['People', '4', '8', '12'], 'rows': [['Noodles (g)', '300', '', ''], ['Prawns', '6', '', '']]})),
        q('In Class 5A, 1 in every 2 children walks to school. In Class 5B, 3 in every 10 children walk to school. Each class has 30 children.\nHow many more children walk to school in Class 5A than in Class 5B? Show your working.', p(None, None, 'Answer:', 2, '6', 'M1 for 15 or 9', lines=2)),
        q('4 in every 9 beads on a necklace are gold. The rest are silver. ' + TICK, tf([('5 in every 9 beads are silver.', True), ('For every 4 gold beads there are 9 silver beads.', False), ('4/9 of the beads are gold.', True), ('In 18 beads, 8 are gold.', True)])),
        h('On a school trip there is 1 teacher for every 6 children.',
          p('a', 'Write the missing number: 1 in every ☐ people on the trip is a teacher.', '☐ =', 1, '7'),
          p('b', '42 people go on the trip. How many of them are children? Show your working.', 'Answer:', 2, '36', 'M1 for 42 ÷ 7 = 6 (groups, or teachers)', lines=2)),
    ]))

# ---------------- Unit 14 Area and Perimeter ----------------
L1 = [[0, 0], [8, 0], [8, 3], [3, 3], [3, 7], [0, 7]]; L2 = [[0, 0], [10, 0], [10, 4], [6, 4], [6, 9], [0, 9]]
side = lambda s: [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(s, s[1:] + s[:1])]
area = lambda s: abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(s, s[1:] + s[:1]))) // 2
grid = [[1, 0], [2, 0], [3, 0], [4, 0], [1, 1], [2, 1], [1, 2], [2, 2]]
assert 2 * (9 + 4) == 26 and 4 * 15 == 60 and 8 * 5 == 40 and 36 // 4 == 9 and (34 - 2 * 11) // 2 == 6
assert side(L1) == [8, 3, 5, 4, 3, 7] and sum(side(L1)) == 30 and 100 - 2 * (20 + 14) == 32 and (4 * 6, 2 * (6 + 3)) == (24, 18)
assert len(grid) == 8 and sum(1 for x, y in grid for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if [x + dx, y + dy] not in grid) == 14
assert (8 * 7, 9 * 9, 12 * 5, 54 // 6) == (56, 81, 60, 9) and side(L2) == [10, 4, 4, 5, 6, 9] and area(L2) == 70 == 10 * 4 + 6 * 5 == 6 * 9 + 4 * 4
assert 7 * 3 // 3 == 7 and 2 * 8 == 4 * 4 and 2 * (2 + 8) != 4 * 4 and 10 * 10 != 40 and 9 * 4 == 6 * 6 and (2 * (9 + 4), 4 * 6) == (26, 24)
u14 = paper('stage15-unit14', 'Area and Perimeter',
    ('A', 'Perimeter', '5Gg.07', [
        q('Find the perimeter of the rectangle.', p(None, None, 'Answer:', 1, '26 cm', unit='cm'), fig={'kind': 'shape', 'pts': [[0, 0], [9, 0], [9, 4], [0, 4]], 's': ['9 cm', '4 cm', '', '']}),
        q('All the sides of each shape are equal.',
          p('a', 'A square has sides of 15 cm. What is its perimeter?', 'Answer:', 1, '60 cm', unit='cm'),
          p('b', 'A regular octagon (8 sides) has sides of 5 cm. What is its perimeter?', 'Answer:', 1, '40 cm', unit='cm'),
          p('c', 'A square has a perimeter of 36 cm. How long is each side?', 'Answer:', 1, '9 cm', unit='cm')),
        q('A rectangle has a perimeter of 34 cm. Its length is 11 cm.\nWork out the width of the rectangle. Show your working.', p(None, None, 'Answer:', 2, '6 cm', 'M1 for 34 − 22 = 12 or 34 ÷ 2 = 17', lines=2, unit='cm')),
        q('All the corners of this shape are right angles. Two sides are marked A and B.',
          p('a', 'Work out the lengths of side A and side B.', ['A =', 'B ='], 2, 'A = 5 cm, B = 4 cm', '1 mark each (8 − 3 = 5; 7 − 3 = 4)'),
          p('b', 'Work out the perimeter of the shape.', 'Answer:', 1, '30 cm', lines=1, unit='cm'),
          fig={'kind': 'shape', 'pts': L1, 's': ['8 cm', '3 cm', 'A', 'B', '3 cm', '7 cm']}),
        q('Mr Tan sticks ribbon around the edge of a rectangular photo. The photo is 20 cm long and 14 cm wide. He has 100 cm of ribbon.\nHow much ribbon is left over? Show your working.', p(None, None, 'Answer:', 2, '32 cm', 'M1 for the perimeter, 68 cm', lines=2, unit='cm')),
        h('A square has sides of 6 cm. Vy cuts the square in half to make two equal rectangles.\nVy says, “The perimeter of each rectangle is half the perimeter of the square.”\nIs Vy correct? Show your working.',
          p(None, None, None, 3, 'No. Square: 4 × 6 = 24 cm. Each rectangle is 6 cm by 3 cm, so its perimeter is 18 cm. Half of 24 is 12, not 18.', '1 mark for 24; 1 mark for 18; 1 mark for “No” with the comparison', lines=4)),
    ]),
    ('B', 'Area', '5Gg.08', [
        q('Each square on the grid is 1 cm².',
          p('a', 'What is the area of the shaded shape?', 'Answer:', 1, '8 cm²', unit='cm²'),
          p('b', 'What is the perimeter of the shaded shape?', 'Answer:', 1, '14 cm', unit='cm'),
          fig={'kind': 'cells', 'cells': grid, 'cols': 6, 'rows': 4, 'grid': True}),
        q('Work out the area of each shape.',
          p('a', 'A rectangle 8 cm long and 7 cm wide', 'Answer:', 1, '56 cm²', unit='cm²'),
          p('b', 'A square with sides of 9 m', 'Answer:', 1, '81 m²', unit='m²'),
          p('c', 'A rectangle 12 m long and 5 m wide', 'Answer:', 1, '60 m²', unit='m²')),
        q('A rectangle has an area of 54 cm². It is 6 cm wide.\nHow long is the rectangle?', p(None, None, 'Answer:', 1, '9 cm', lines=1, unit='cm')),
        q('All the corners of this shape are right angles.\nWork out the area of the shape. Show your working.',
          p(None, None, 'Answer:', 3, '70 m²', 'M1 for one rectangle (10 × 4 = 40 or 6 × 9 = 54); M1 for the other (6 × 5 = 30 or 4 × 4 = 16); A1 for 70', lines=3, unit='m²'),
          fig={'kind': 'shape', 'pts': L2, 's': ['10 m', '4 m', '', '', '6 m', '9 m']}),
        q('A vegetable bed is a rectangle 7 m long and 3 m wide. One bag of compost covers 3 m².\nHow many bags of compost are needed to cover the whole bed?', p(None, None, 'Answer:', 2, '7 bags', 'M1 for the area, 21 m²', lines=2, unit='bags')),
        q(TICK, tf([('Area can be measured in cm².', True), ('A rectangle 2 cm by 8 cm and a square of side 4 cm have the same area.', 2 * 8 == 4 * 4),
                    ('A rectangle 2 cm by 8 cm and a square of side 4 cm have the same perimeter.', 2 * (2 + 8) == 4 * 4), ('A square of side 10 m has an area of 40 m².', 10 * 10 == 40)])),
        h('A rectangle is 9 cm long and 4 cm wide. A square has the same area as the rectangle.',
          p('a', 'How long is each side of the square?', 'Answer:', 1, '6 cm', lines=1, unit='cm'),
          p('b', 'Which shape has the longer perimeter? How much longer is it? Show your working.', None, 2, 'The rectangle, by 2 cm (26 cm and 24 cm).', '1 mark for 26 and 24; 1 mark for “the rectangle, by 2 cm”', lines=3)),
    ]))

# ---------------- Unit 15 Multiplying and Dividing Fractions and Decimals ----------------
assert (Fr(1, 7) * 3, Fr(2, 9) * 4, 5 * Fr(1, 8)) == (Fr(3, 7), Fr(8, 9), Fr(5, 8)) and Fr(3, 4) * 5 == Fr(15, 4) == 3 + Fr(3, 4) and Fr(2, 5) * 8 == Fr(16, 5) == 3 + Fr(1, 5)
assert (Fr(1, 6) * 18, Fr(2, 3) * 12, Fr(3, 5) * 20) == (3, 8, 12) and 3 * Fr(2, 7) == Fr(6, 7) and 7 * Fr(3, 10) == 2 + Fr(1, 10) and 8 * Fr(2, 3) == 5 + Fr(1, 3) > 5
D = lambda s: Fr(s)   # exact decimals
assert (D('0.7') * 6, D('3.4') * 5, D('7.6') * 8) == (D('4.2'), 17, D('60.8')) and (D('8.4') / 4, D('7.2') / 9, D('13.5') / 5) == (D('2.1'), D('0.8'), D('2.7'))
assert 7 * 9 == 63 and D('2.5') * 7 == D('17.5') and D('7.5') / 5 == D('1.5') and D('9.2') / 4 == D('2.3') and D('31.5') / D('4.5') == 7
assert 37 * 6 == 222 and D('3.7') * 6 == D('22.2') and (D('9.6') - 3 * D('1.9')) / 3 == D('1.3') and 3 * D('1.9') == D('5.7')
u15 = paper('stage15-unit15', 'Multiplying and Dividing Fractions and Decimals',
    ('A', 'Multiplying a fraction by a whole number', '5Nf.06', [
        q('Work out. Give each answer as a fraction.', p('a', '1/7 × 3', '=', 1, '3/7'), p('b', '2/9 × 4', '=', 1, '8/9'), p('c', '5 × 1/8', '=', 1, '5/8')),
        q('Work out. Give each answer as an improper fraction or a mixed number.', p('a', '3/4 × 5', '=', 1, '15/4 or 3 3/4'), p('b', '2/5 × 8', '=', 1, '16/5 or 3 1/5')),
        q('Work out. Each answer is a whole number.', p('a', '1/6 × 18', '=', 1, '3'), p('b', '2/3 × 12', '=', 1, '8'), p('c', '3/5 of 20', '=', 1, '12')),
        q('Draw a ring around the fraction that is equal to 3 × 2/7.', p(None, None, None, 1, '6/7', 'multiply the numerator only', ring=['6/21', '6/7', '5/7', '2/21'])),
        q('Each glass holds 3/10 of a litre of juice. Lan fills 7 glasses.\nHow many litres of juice does she use? Give your answer as a mixed number.', p(None, None, 'Answer:', 2, '2 1/10 litres', 'M1 for 21/10', lines=2, unit='litres')),
        h('Hoa needs 2/3 of a metre of ribbon for each gift. She has 5 metres of ribbon.\nDoes Hoa have enough ribbon for 8 gifts? Show your working.',
          p(None, None, None, 3, 'No. 8 × 2/3 = 16/3 = 5 1/3 metres, which is more than 5 metres.', 'M1 for 16/3; M1 for 5 1/3 (or 5 metres = 15/3); A1 for “No” with the comparison', lines=3)),
    ]),
    ('B', 'Multiplying and dividing decimals', '5Nc.07', [
        q('Work out.', p('a', '0.7 × 6', '=', 1, '4.2'), p('b', '3.4 × 5', '=', 1, '17'), p('c', '7.6 × 8', '=', 1, '60.8', lines=2)),
        q('Work out.', p('a', '8.4 ÷ 4', '=', 1, '2.1'), p('b', '7.2 ÷ 9', '=', 1, '0.8'), p('c', '13.5 ÷ 5', '=', 1, '2.7', lines=2)),
        q('Draw a ring around the best estimate for 6.8 × 9.', p(None, None, None, 1, '63', '7 × 9', ring=['6.3', '54', '63', '630'])),
        q('Multiply or divide to solve each problem.',
          p('a', 'A bag of rice has a mass of 2.5 kg. What is the mass of 7 bags?', 'Answer:', 1, '17.5 kg', lines=1, unit='kg'),
          p('b', '7.5 litres of water is shared equally between 5 plants. How much water does each plant get?', 'Answer:', 1, '1.5 litres', lines=1, unit='litres')),
        q('Write the missing number.', p('a', '☐ × 4 = 9.2', '☐ =', 1, '2.3'), p('b', '31.5 ÷ ☐ = 4.5', '☐ =', 1, '7')),
        q('37 × 6 = 222\nUse this fact to write the answer to each calculation.', p('a', '3.7 × 6', '=', 1, '22.2'), p('b', '22.2 ÷ 6', '=', 1, '3.7')),
        h('A plank of wood is 9.6 m long. Dad cuts off 3 pieces that are each 1.9 m long. He cuts the rest of the plank into 3 equal pieces.\nHow long is each of these equal pieces? Show your working.',
          p(None, None, 'Answer:', 3, '1.3 m', 'M1 for 3 × 1.9 = 5.7; M1 for 9.6 − 5.7 = 3.9; A1 for 3.9 ÷ 3 = 1.3', lines=4, unit='m')),
    ]))

# ---------------- Unit 16 Time ----------------
bus = {'Market': ('08:10', '10:35'), 'Lake': ('08:32', '10:57'), 'Museum': ('08:55', '11:20'), 'Station': ('09:25', '')}
assert (7 * 60 + 25, 16 * 60 + 5 - 12 * 60, 23 * 60 + 40, 20 * 60 + 50 - 12 * 60) == (hm('07:25'), hm('04:05'), hm('11:40') + 720, hm('08:50'))
assert 4 * 60 == 240 and 2 * 60 + 35 == 155 and divmod(200, 60) == (3, 20) and divmod(hm('11:15') - hm('09:40'), 60) == (1, 35)
assert hm(bus['Museum'][0]) - hm(bus['Market'][0]) == 45 and clock(hm(bus['Museum'][1]) + hm(bus['Station'][0]) - hm(bus['Museum'][0])) == '11:50'
assert hm(bus['Lake'][0]) < hm('08:40') and divmod(hm(bus['Lake'][1]) - hm('08:40'), 60) == (2, 17)
assert clock(hm('17:35') + 170) == '20:25' and clock(hm('16:00') - 80 - 45) == '13:55'
assert (clock(hm('10:00') + 540), clock(hm('15:30') - 300), clock(hm('13:00') - 420), 9 - 4) == ('19:00', '10:30', '06:00', 5)
assert hm('20:00') + 480 == 1440 + hm('04:00') and clock(hm('10:30') + 300 + 120) == '17:30' and clock(hm('21:00') - 660) == '10:00'
assert (clock(hm('12:00') + 420), clock(hm('10:00') - 480), 7 + 8, clock(hm('09:00') - 420)) == ('19:00', '02:00', 15, '02:00')
assert (clock(hm('08:00') + 420), clock(hm('08:00') + 540), clock(hm('21:00') - 540)) == ('15:00', '17:00', '12:00') and hm('08:00') <= hm('12:00') + 420 <= hm('21:00')
u16 = paper('stage15-unit16', 'Time',
    ('A', 'Time intervals', '5Gt.01', [
        q('Complete the table.', p(None, None, None, 2, '07:25, 4:05 p.m., 23:40, 8:50 p.m.', '2 marks for all four; 1 mark for two or three correct', table={'head': ['12-hour clock', '7:25 a.m.', '', '11:40 p.m.', ''], 'rows': [['24-hour clock', '', '16:05', '', '20:50']]})),
        q('Change the units of time.',
          p('a', 'How many seconds are there in 4 minutes?', 'Answer:', 1, '240'),
          p('b', 'Write 2 minutes 35 seconds in seconds.', 'Answer:', 1, '155'),
          p('c', 'Write 200 minutes in hours and minutes.', 'Answer:', 1, '3 hours 20 minutes')),
        q('A swimming lesson starts at 09:40 and ends at 11:15.\nHow long is the lesson? Give your answer in hours and minutes.', p(None, None, 'Answer:', 2, '1 hour 35 minutes', 'M1 for 20 minutes to 10:00 and then 1 hour 15 minutes, or for 95 minutes', lines=2)),
        q('Here is part of a bus timetable.',
          p('a', 'How many minutes does Bus A take from Market to Museum?', 'Answer:', 1, '45'),
          p('b', 'Bus B takes the same time as Bus A from Museum to Station. What time does Bus B reach Station?', 'Answer:', 1, '11:50'),
          p('c', 'Mai gets to the Lake stop at 08:40. How long does she wait for the next bus? Give your answer in hours and minutes.', 'Answer:', 1, '2 hours 17 minutes', lines=1),
          table={'head': ['Stop', 'Bus A', 'Bus B'], 'rows': [[s, a, b] for s, (a, b) in bus.items()]}),
        q('A train leaves at 17:35. The journey takes 2 hours 50 minutes.\nWhat time does the train arrive? Use the 24-hour clock.', p(None, None, 'Answer:', 2, '20:25', 'M1 for 19:35, or for 25 minutes to 18:00', lines=2)),
        h('A cake must bake for 1 hour 20 minutes. Then it must cool for 45 minutes. It must be ready for a party at 16:00.\nWhat is the latest time to put the cake in the oven? Show your working.',
          p(None, None, 'Answer:', 3, '13:55', 'M1 for 2 hours 5 minutes (or 125 minutes); M1 for counting back from 16:00; A1 for 13:55', lines=3)),
    ]),
    ('B', 'Time zones', '5Gt.02', [
        q('The table shows the time in four cities compared with the time in London.',
          p('a', 'It is 10:00 in London. What time is it in Tokyo?', 'Answer:', 1, '19:00'),
          p('b', 'It is 15:30 in London. What time is it in New York?', 'Answer:', 1, '10:30'),
          p('c', 'It is 13:00 in Hanoi. What time is it in London?', 'Answer:', 1, '06:00'),
          p('d', 'How many hours is Tokyo ahead of Dubai?', 'Answer:', 1, '5'),
          table={'head': ['City', 'Dubai', 'Hanoi', 'Tokyo', 'New York'], 'rows': [['Compared with London', '4 hours ahead', '7 hours ahead', '9 hours ahead', '5 hours behind']]}),
        q('Singapore is 8 hours ahead of London. It is 20:00 on Friday in London.\nWhat are the day and the time in Singapore?', p(None, None, ['Day:', 'Time:'], 2, 'Saturday, 04:00', '1 mark each')),
        q('A plane leaves Hanoi at 10:30. The flight to Tokyo takes 5 hours. Tokyo is 2 hours ahead of Hanoi.\nWhat time is it in Tokyo when the plane lands? Show your working.', p(None, None, 'Answer:', 2, '17:30', 'M1 for 15:30 (Hanoi time on landing) or 12:30 (Tokyo time at take-off)', lines=2)),
        q('Bangkok is 7 hours ahead of London. Los Angeles is 8 hours behind London. ' + TICK,
          tf([('When it is 12:00 in London, it is 19:00 in Bangkok.', True), ('When it is 10:00 in London, it is 18:00 in Los Angeles.', False), ('Bangkok is 15 hours ahead of Los Angeles.', True), ('When it is 09:00 in Bangkok, it is 02:00 in London.', True)])),
        q('Lily lives in London. Her cousin lives in Sydney, which is 11 hours ahead of London. Her cousin goes to bed at 21:00 Sydney time.\nWhat time is it in London when her cousin goes to bed?', p(None, None, 'Answer:', 1, '10:00', '21:00 − 11 hours', lines=1)),
        h('Three friends plan a video call. Ben is in London. An is in Hanoi, 7 hours ahead of London. Chi is in Tokyo, 9 hours ahead of London.\nThe call must start between 08:00 and 21:00 in all three cities.',
          p('a', 'When it is 08:00 in London, what time is it in Hanoi and in Tokyo?', ['Hanoi:', 'Tokyo:'], 1, 'Hanoi 15:00, Tokyo 17:00'),
          p('b', 'What is the latest London time at which the call can start? Explain how you know.', 'Answer:', 2, '12:00', 'M1 for seeing that Tokyo reaches 21:00 first; A1 for 21:00 − 9 hours = 12:00', lines=2)),
    ]))

# ---------------- Unit 17 Number and the Laws of Arithmetic ----------------
assert (9 + 6 * 4, 40 - 28 // 7, (13 - 5) * 6, 54 // (2 + 7)) == (33, 36, 48, 6) and (30 - 12 + 5, 24 // 4 * 3, 8 * 5 - 3 * 7) == (23, 18, 19)
assert (7 + 5) * 4 == 48 != 7 + 5 * 4 and 36 // (6 - 2) == 9 != 36 // 6 - 2 and 20 - (8 - 3) == 15 != 20 - 8 - 3
assert 5 + 2 * 8 == 21 and 6 + 4 * 5 - 2 == 24 and (6 + 4) * 5 - 2 == 48 and 6 + 4 * (5 - 2) != 48
assert 53 - 50 == 3 and 4 * 25 == 100 and 7 * 99 == 7 * 100 - 7 and (25 * 7 * 4, 36 + 47 + 64, 2 * 38 * 50) == (700, 147, 3800)
assert 6 * 40 + 6 * 8 == 6 * 48 == 288 and 8 * 50 + 8 == 8 * 51 == 408 and 12 * 15 == 180 and 180 + 12 == 12 * 16 == 192 and 2 * 180 == 24 * 15 == 360
LAWS = ['commutative', 'associative', 'distributive']
u17 = paper('stage15-unit17', 'Number and the Laws of Arithmetic',
    ('A', 'Order of operations', '5Ni.04', [
        q('Work out.', p('a', '9 + 6 × 4', '=', 1, '33'), p('b', '40 − 28 ÷ 7', '=', 1, '36'), p('c', '(13 − 5) × 6', '=', 1, '48'), p('d', '54 ÷ (2 + 7)', '=', 1, '6')),
        q('Work out.', p('a', '30 − 12 + 5', '=', 1, '23'), p('b', '24 ÷ 4 × 3', '=', 1, '18'), p('c', '8 × 5 − 3 × 7', '=', 1, '19', lines=1)),
        q('Put one pair of brackets in each calculation to make it correct.',
          p('a', '7 + 5 × 4 = 48', None, 1, '(7 + 5) × 4 = 48', lines=1), p('b', '36 ÷ 6 − 2 = 9', None, 1, '36 ÷ (6 − 2) = 9', lines=1), p('c', '20 − 8 − 3 = 15', None, 1, '20 − (8 − 3) = 15', lines=1)),
        q(TICK, tf([('5 + 3 × 2 = 16', 5 + 3 * 2 == 16), ('18 − 6 ÷ 3 = 16', 18 - 6 // 3 == 16), ('(4 + 6) × 5 = 50', (4 + 6) * 5 == 50), ('12 ÷ 2 × 3 = 2', 12 // 2 * 3 == 2)])),
        q('A taxi ride costs $5 plus $2 for each kilometre. Hung rides 8 km.',
          p('a', 'Which calculation gives the cost of the ride in dollars?', None, 1, '5 + 2 × 8 (the second one)', ring=['(5 + 2) × 8', '5 + 2 × 8', '5 × 2 + 8', '5 + 2 + 8']),
          p('b', 'Work out the cost of the ride.', 'Answer: $', 1, '$21')),
        h('Thao says, “6 + 4 × 5 − 2 = 48”.',
          p('a', 'Explain the mistake Thao has made.', None, 1, 'She added 6 + 4 first (working from left to right). The multiplication 4 × 5 must be done first.', lines=2),
          p('b', 'Work out the correct answer.', '6 + 4 × 5 − 2 =', 1, '24'),
          p('c', 'Put one pair of brackets in Thao’s calculation so that the answer is 48.', None, 1, '(6 + 4) × 5 − 2 = 48', lines=1)),
    ]),
    ('B', 'Using the laws of arithmetic', '5Ni.05', [
        q('Write the missing number.', p('a', '37 × 6 = 6 × ☐', '☐ =', 1, '37'), p('b', '9 × 53 = 9 × 50 + 9 × ☐', '☐ =', 1, '3'), p('c', '4 × 19 × 25 = 100 × ☐', '☐ =', 1, '19'), p('d', '7 × 99 = 7 × 100 − ☐', '☐ =', 1, '7')),
        q('Work out. Change the order of the numbers to make each calculation easy. Show what you do.',
          p('a', '25 × 7 × 4', '=', 1, '700', '25 × 4 = 100, then 100 × 7', lines=1), p('b', '36 + 47 + 64', '=', 1, '147', '36 + 64 = 100, then 100 + 47', lines=1), p('c', '2 × 38 × 50', '=', 1, '3800', '2 × 50 = 100, then 100 × 38', lines=1)),
        q('Split a number to make each calculation easy.',
          p('a', 'Work out 6 × 48 by splitting 48 into 40 and 8. Show your working.', '6 × 48 =', 2, '288', 'M1 for 6 × 40 = 240 and 6 × 8 = 48', lines=2),
          p('b', 'Work out 8 × 51 by using 8 × 50. Show your working.', '8 × 51 =', 1, '408', '400 + 8', lines=2)),
        q('Which law of arithmetic does each statement show?',
          p('a', '15 + 28 = 28 + 15', None, 1, 'commutative (the first one)', ring=LAWS), p('b', '4 × 17 = 4 × 10 + 4 × 7', None, 1, 'distributive (the third one)', ring=LAWS)),
        q(TICK, tf([('14 − 6 = 6 − 14', 14 - 6 == 6 - 14), ('7 × 12 = 12 × 7', 7 * 12 == 12 * 7), ('(8 + 5) + 5 = 8 + (5 + 5)', (8 + 5) + 5 == 8 + (5 + 5)), ('20 ÷ 5 = 5 ÷ 20', Fr(20, 5) == Fr(5, 20))])),
        h('Kim knows that 12 × 15 = 180.',
          p('a', 'Show how Kim can use this fact to work out 12 × 16.', '12 × 16 =', 2, '192', 'M1 for 180 + 12 (one more 12)', lines=2),
          p('b', 'Show how Kim can use this fact to work out 24 × 15.', '24 × 15 =', 1, '360', 'double 180, because 24 = 2 × 12', lines=2)),
    ]))

# ---------------- Unit 18 Position and Direction ----------------
move = lambda pt, dx, dy: (pt[0] + dx, pt[1] + dy)
pts = {'A': (2, 5), 'B': (6, 1), 'C': (0, 4), 'D': (7, 7)}
onx = [(0, 6), (6, 0), (3, 3), (0, 0), (9, 0)]
tA = [(1, 1), (3, 1), (1, 4)]; tB = [move(v, 4, 2) for v in tA]; tC = [move(v, 6, 4) for v in tA]
assert [k for k, v in pts.items() if v[0] == 0] == ['C'] and [v for v in onx if v[1] == 0] == [(6, 0), (0, 0), (9, 0)]
assert move((3, 2), 4, 0) == (7, 2) and 6 - 2 == 7 - 3 == 4 and 10 - 4 == 6 and (4 + 10) // 2 == 7
assert 8 - 2 == 6 and 20 // 2 - 6 == 4 and move((8, 3), 0, 4) == (8, 7) and move((2, 3), 0, 4) == (2, 7)
assert (move((3, 4), 5, 0), move((6, 7), -2, -4), move((0, 5), 7, -3)) == ((8, 4), (4, 3), (7, 2)) and (7 - 2, 3 - 6) == (5, -3) and (5 - 9, 4 - 4) == (-4, 0)
assert tB == [(5, 3), (7, 3), (5, 6)] and tC == [(7, 5), (9, 5), (7, 8)] and move((4, 8), 3, -2) == (7, 6) and move((5, 5), 0, -4) == (5, 1)
land = [(1 + 4 * k, 2 + k) for k in range(8)]
assert land[2] == (9, 4) and land[3] == (13, 5) and land[4] == (17, 6) and (13, 6) not in land
G = lambda t: [list(v) for v in t]
u18 = paper('stage15-unit18', 'Position and Direction',
    ('A', 'Coordinates', '5Gp.01', [
        q('The grid shows four points.',
          p('a', 'Write the coordinates of A and B.', ['A:', 'B:'], 2, 'A (2, 5), B (6, 1)', '1 mark each'),
          p('b', 'Which point is on the y-axis?', 'Answer:', 1, 'C'),
          p('c', 'Plot the point (5, 3) on the grid. Label it E.', None, 1, 'A point 5 across and 3 up, labelled E'),
          fig={'kind': 'coord', 'x': [0, 8], 'y': [0, 8], 'points': [{'x': x, 'y': y, 'l': k} for k, (x, y) in pts.items()]}),
        q('Draw a ring around each point that is on the x-axis.', p(None, None, None, 2, '(6, 0), (0, 0) and (9, 0)', '2 marks for all three and no others; 1 mark for two correct and no more than one wrong', ring=[f'({x}, {y})' for x, y in onx], ringAll=True)),
        q('P (3, 2), Q (3, 6) and R (7, 6) are three vertices of a square PQRS.\nWrite the coordinates of S.', p(None, None, 'S:', 1, '(7, 2)')),
        q('A is the point (3, 4). B is the point (3, 10).',
          p('a', 'How many units long is the line from A to B?', 'Answer:', 1, '6'),
          p('b', 'M is the point halfway between A and B. Write the coordinates of M.', 'M:', 1, '(3, 7)')),
        q(TICK, tf([('To plot (4, 7), go 4 across and then 7 up.', True), ('(2, 5) and (5, 2) are the same point.', False), ('(0, 3) is on the y-axis.', True), ('The origin is the point (1, 1).', False)])),
        h('A (2, 3) and B (8, 3) are two vertices of a rectangle ABCD. The perimeter of the rectangle is 20 units. C is above B.',
          p('a', 'How long is the side BC? Show your working.', 'Answer:', 2, '4 units', 'M1 for AB = 6, or for 20 ÷ 2 = 10', lines=2, unit='units'),
          p('b', 'Write the coordinates of C and D.', ['C:', 'D:'], 1, 'C (8, 7), D (2, 7)'),
          fig={'kind': 'coord', 'x': [0, 10], 'y': [0, 10], 'points': [{'x': 2, 'y': 3, 'l': 'A'}, {'x': 8, 'y': 3, 'l': 'B'}]}),
    ]),
    ('B', 'Translation', '5Gp.02', [
        q('Write the new coordinates after each translation.',
          p('a', '(3, 4) is translated 5 right.', 'Answer:', 1, '(8, 4)'), p('b', '(6, 7) is translated 2 left and 4 down.', 'Answer:', 1, '(4, 3)'), p('c', '(0, 5) is translated 7 right and 3 down.', 'Answer:', 1, '(7, 2)')),
        q('Describe each translation.', p('a', 'A point moves from (2, 6) to (7, 3).', 'Answer:', 1, '5 right and 3 down'), p('b', 'A point moves from (9, 4) to (5, 4).', 'Answer:', 1, '4 left')),
        q('Triangle A is translated to triangle B.',
          p('a', 'Describe the translation from A to B.', 'Answer:', 1, '4 right and 2 up'),
          p('b', 'Triangle A is translated 6 right and 4 up to make triangle C. Write the coordinates of the three vertices of triangle C.', 'Answer:', 2, '(7, 5), (9, 5) and (7, 8)', '2 marks for all three; 1 mark for two correct', lines=1),
          fig={'kind': 'coord', 'x': [0, 10], 'y': [0, 9], 'polys': [{'pts': G(tA), 'l': 'A'}, {'pts': G(tB), 'l': 'B'}]}),
        q('After a translation of 3 left and 2 up, a point is at (4, 8).\nWhere did the point start?', p(None, None, 'Answer:', 1, '(7, 6)', lines=1)),
        q(TICK, tf([('A translation changes the size of a shape.', False), ('In a translation, every vertex moves the same distance in the same direction.', True), ('A translation turns a shape around.', False), ('(5, 5) to (5, 1) is a translation of 4 down.', True)])),
        h('A counter starts at (1, 2). Each move is a translation of 4 right and 1 up.',
          p('a', 'Where is the counter after 2 moves?', 'Answer:', 1, '(9, 4)'),
          p('b', 'Minh says, “The counter will land on (13, 6).” Is Minh correct? Show how you know.', None, 2, 'No. After 3 moves the counter is at (13, 5), and after 4 moves it is at (17, 6), so it never lands on (13, 6).', '1 mark for (13, 5); 1 mark for “No” with the reason', lines=3)),
    ]))

write([u10, u11, u12, u13, u14, u15, u16, u17, u18], marks=(26, 38), questions=(12, 16))
