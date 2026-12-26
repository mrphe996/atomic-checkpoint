#!/usr/bin/env python3
"""End of Unit Test: Primary Maths Stage 3 Units 10-17 (school style, Camday originals; see BRIEF.md and BRIEF-primary.md).
Writes web/content/eou/<unit>.json (paper) and <unit>.key.json (answer key). Every computable answer is asserted below."""
import json
from fractions import Fraction as Fr
from eoulib import P, Q, H, write


def K(a, note=None):   # one key entry
    return {'a': str(a), **({'note': note} if note else {})}


def paper(n, title, *sections):   # sections: (skill title, framework code, [questions])
    return {'unit': f'stage13-unit{n}', 'title': title, 'minutes': 30, 'calculator': False,
            'sections': [{'k': 'ABC'[i], 'title': t, 'code': c, 'qs': qs} for i, (t, c, qs) in enumerate(sections)]}


def mins(t):   # '9:45' -> minutes
    h, m = t.split(':'); return int(h) * 60 + int(m)


def clock(m):   # minutes -> '9:45'
    return f'{m // 60}:{m % 60:02d}'


CHANCE = ['will happen', 'might happen', 'will not happen']
TF = lambda *v: ', '.join('True' if x else 'False' for x in v)
TF2 = '2 marks for all four correct; 1 mark for three correct'

# ---------------- Unit 10 More Multiplication and Division ----------------
assert (3 * 9, 8 * 8, 54 // 6, 80 // 10) == (27, 64, 9, 8) and 54 % 6 == 0 and 80 % 10 == 0
assert 6 * 4 == 24 and 28 // 7 == 4 and 5 * 8 == 40 and 72 // 8 == 9 and 4 * 6 == 24 and 24 // 3 == 8
six = [34, 57, 60, 125, 208, 371]; odd = [n for n in six if n % 2]; assert odd == [57, 125, 371]
assert [n for n in range(372, 375) if n % 2 == 0] == [372, 374]
tf10 = (45 % 5 == 0, 26 % 5 == 0, 70 % 10 == 0, all(n % 5 == 0 for n in range(10, 1000, 10))); assert tf10 == (True, False, True, True)
assert [24 + 4, 24 + 8] == [28, 32] and [30 - 5, 30 - 10] == [25, 20]
assert [n for n in range(33, 48) if n % 5 == 0] == [35, 40, 45] and [n for n in (35, 40, 45) if n % 2 == 0] == [40]
assert (43 * 10, 85 * 10, 34 * 2, 23 * 3) == (430, 850, 68, 69)
assert (20 * 3, 8 * 3, 28 * 3) == (60, 24, 84) and 24 * 3 == 72 and 26 * 3 == 78 and 78 - 70 == 8
u10 = paper(10, 'More Multiplication and Division',
    ('Multiplication and division facts', '3Nc.09', [
        Q(1, 'Work out.', P('a', '3 × 9', '='), P('b', '8 × 8', '='), P('c', '54 ÷ 6', '='), P('d', '80 ÷ 10', '=')),
        Q(2, 'Write the missing number in each box.', P('a', '☐ × 4 = 24', '☐ ='), P('b', '28 ÷ ☐ = 7', '☐ =')),
        Q(3, 'Stickers come in sheets. Each sheet has 8 stickers.',
          P('a', 'How many stickers are on 5 sheets?', 'Answer:', 1, unit='stickers'),
          P('b', 'Lan needs 72 stickers. How many sheets does she need?', 'Answer:', 1, unit='sheets')),
        H(4, 'Nam has 4 bags. Each bag holds 6 marbles. He shares all the marbles equally between 3 friends.\nHow many marbles does each friend get? Show your working.',
          P(None, None, 'Answer:', 2, lines=2, unit='marbles')),
    ]),
    ('Odd and even numbers and multiples', '3Nc.10', [
        Q(5, 'Here are six numbers.',
          P('a', 'Which of the numbers are odd?', None, 1, ring=[str(n) for n in six], ringAll=True),
          P('b', 'Write an even number that is greater than 371 and less than 375.', 'Answer:', 1)),
        Q(6, 'Put a tick in the correct box for each statement.',
          P(tf=['45 is a multiple of 5.', '26 is a multiple of 5.', '70 is a multiple of 10.', 'Every multiple of 10 is also a multiple of 5.'], m=2)),
        Q(7, 'Write the next two numbers in each pattern.', P('a', '12, 16, 20, 24, …', None, 1, lines=1), P('b', '45, 40, 35, 30, …', None, 1, lines=1)),
        H(8, 'Aisha thinks of a number.\nIt is a multiple of 5. It is an even number. It is between 32 and 48.\nWhat is her number? Explain how you know.',
          P(None, None, 'Answer:', 2, lines=2)),
    ]),
    ('Multiplying by 10 and by a 1-digit number', '3Nc.11', [
        Q(9, 'Work out.', P('a', '43 × 10', '='), P('b', '85 × 10', '='), P('c', '34 × 2', '='), P('d', '23 × 3', '=')),
        Q(10, 'Linh uses a grid to work out 28 × 3.',
          P('a', 'Complete the grid.', None, 1, table={'head': ['×', '20', '8'], 'rows': [['3', '', '']]}),
          P('b', 'Use the grid to work out 28 × 3.', '28 × 3 =', 1)),
        Q(11, 'A book has 24 pages. Omar reads 3 of these books. How many pages does he read altogether?', P(None, None, 'Answer:', 1, lines=1, unit='pages')),
        H(12, 'A coach has 26 seats. A school uses 3 coaches for a trip. 70 children go on the trip. No adults sit on the seats.\nHow many seats are empty? Show your working.',
          P(None, None, 'Answer:', 2, lines=2, unit='seats')),
    ]))
k10 = {'1': {'a': K(27), 'b': K(64), 'c': K(9), 'd': K(8)},
       '2': {'a': K(6), 'b': K(4)},
       '3': {'a': K(40), 'b': K(9)},
       '4': {'': K('8 marbles', '1 mark for 4 × 6 = 24 marbles; 1 mark for 24 ÷ 3 = 8')},
       '5': {'a': K('57, 125 and 371', 'all three ringed and no others'), 'b': K('372 or 374')},
       '6': {'': K(TF(*tf10), TF2)},
       '7': {'a': K('28 and 32', 'add 4 each time'), 'b': K('25 and 20', 'take away 5 each time')},
       '8': {'': K('40', '1 mark for 40; 1 mark for a reason, e.g. the multiples of 5 between 32 and 48 are 35, 40 and 45, and only 40 is even')},
       '9': {'a': K(430), 'b': K(850), 'c': K(68), 'd': K(69)},
       '10': {'a': K('60 and 24', 'both boxes correct'), 'b': K('84', '60 + 24')},
       '11': {'': K('72 pages')},
       '12': {'': K('8 seats', '1 mark for 26 × 3 = 78 seats; 1 mark for 78 − 70 = 8')}}

# ---------------- Unit 11 More Fractions ----------------
assert (Fr(1, 2) * 18, Fr(1, 4) * 28, Fr(1, 3) * 24, Fr(1, 10) * 70) == (9, 7, 8, 7)
assert (Fr(3, 4) * 16, Fr(2, 5) * 35) == (12, 14) and Fr(1, 5) * 40 == 8
assert Fr(1, 4) * 24 == 6 and Fr(1, 3) * 24 == 8 and 24 - 6 - 8 == 10
assert Fr(1, 3) > Fr(1, 6) and Fr(4, 7) < Fr(6, 7) and Fr(1, 10) < Fr(1, 8)
o1 = [Fr(5, 8), Fr(2, 8), Fr(7, 8), Fr(3, 8)]; assert sorted(o1) == [Fr(2, 8), Fr(3, 8), Fr(5, 8), Fr(7, 8)]
o2 = [Fr(1, 4), Fr(1, 2), Fr(1, 10), Fr(1, 3)]; assert sorted(o2) == [Fr(1, 10), Fr(1, 4), Fr(1, 3), Fr(1, 2)]
assert max(Fr(1, 5), Fr(1, 2), Fr(1, 8), Fr(1, 3)) == Fr(1, 2) and Fr(1, 3) > Fr(1, 8)
assert Fr(2, 7) + Fr(3, 7) == Fr(5, 7) and Fr(3, 9) + Fr(4, 9) == Fr(7, 9) and Fr(6, 8) - Fr(1, 8) == Fr(5, 8) and Fr(7, 10) - Fr(4, 10) == Fr(3, 10)
assert 1 - Fr(2, 5) == Fr(3, 5) and Fr(4, 6) + Fr(2, 6) == 1 and Fr(3, 10) + Fr(5, 10) == Fr(8, 10)
assert 3 * Fr(2, 7) == Fr(6, 7) and 1 - Fr(6, 7) == Fr(1, 7)
u11 = paper(11, 'More Fractions',
    ('Fractions of numbers', '3Nf.03', [
        Q(1, 'Work out.', P('a', '1/2 of 18', '='), P('b', '1/4 of 28', '='), P('c', '1/3 of 24', '='), P('d', '1/10 of 70', '=')),
        Q(2, 'Work out.', P('a', '3/4 of 16', '='), P('b', '2/5 of 35', '=')),
        Q(3, 'There are 40 books on a shelf. 1/5 of the books are story books. How many story books are on the shelf?', P(None, None, 'Answer:', 1, lines=1, unit='story books')),
        H(4, 'Tuan has 24 stickers. He gives 1/4 of them to his sister and 1/3 of them to his brother.\nHow many stickers does Tuan have left? Show your working.',
          P(None, None, 'Answer:', 2, lines=2, unit='stickers')),
    ]),
    ('Comparing and ordering fractions', '3Nf.04', [
        Q(5, 'Write <, > or = on each line to make the statement correct.', P('a', '1/3 ______ 1/6', None), P('b', '4/7 ______ 6/7', None), P('c', '1/10 ______ 1/8', None)),
        Q(6, 'Write each set of fractions in order. Start with the smallest.',
          P('a', '5/8,  2/8,  7/8,  3/8', None, 1, lines=1), P('b', '1/4,  1/2,  1/10,  1/3', None, 1, lines=1)),
        Q(7, 'Which fraction is the largest?', P(ring=['1/5', '1/2', '1/8', '1/3'], m=1)),
        H(8, 'Maya and Leo have glasses of juice that are the same size. Maya drinks 1/3 of her juice. Leo drinks 1/8 of his juice.\nLeo says, “I drank more because 8 is bigger than 3.”\nIs Leo correct? Explain how you know.',
          P(None, None, None, 2, lines=3)),
    ]),
    ('Adding and subtracting fractions', '3Nf.05', [
        Q(9, 'Work out.', P('a', '2/7 + 3/7', '='), P('b', '3/9 + 4/9', '='), P('c', '6/8 − 1/8', '='), P('d', '7/10 − 4/10', '=')),
        Q(10, 'Write the missing number in each box.', P('a', '1 − 2/5 = ☐/5', '☐ ='), P('b', '4/6 + ☐/6 = 1', '☐ =')),
        Q(11, 'Hoa walks 3/10 of the way to school and stops to tie her shoe. Then she walks another 5/10 of the way.\nWhat fraction of the way has she walked so far?', P(None, None, 'Answer:', 1, lines=1)),
        H(12, 'A jug is full of juice. Three children each drink 2/7 of the jug.\nWhat fraction of the jug is left? Show your working.',
          P(None, None, 'Answer:', 2, lines=2)),
    ]))
k11 = {'1': {'a': K(9), 'b': K(7), 'c': K(8), 'd': K(7)},
       '2': {'a': K(12, '16 ÷ 4 = 4, then 4 × 3'), 'b': K(14, '35 ÷ 5 = 7, then 7 × 2')},
       '3': {'': K('8 story books', '40 ÷ 5')},
       '4': {'': K('10 stickers', '1 mark for 6 and 8 (or 14 given away); 1 mark for 24 − 6 − 8 = 10')},
       '5': {'a': K('>'), 'b': K('<'), 'c': K('<')},
       '6': {'a': K('2/8, 3/8, 5/8, 7/8'), 'b': K('1/10, 1/4, 1/3, 1/2', 'a bigger bottom number means smaller equal parts')},
       '7': {'': K('1/2')},
       '8': {'': K('No, Leo is not correct', '1 mark for No; 1 mark for a reason, e.g. eighths are smaller parts than thirds because the same glass is split into more equal parts, so 1/3 is more than 1/8')},
       '9': {'a': K('5/7'), 'b': K('7/9'), 'c': K('5/8'), 'd': K('3/10')},
       '10': {'a': K(3), 'b': K(2)},
       '11': {'': K('8/10', 'accept 4/5')},
       '12': {'': K('1/7', '1 mark for 2/7 + 2/7 + 2/7 = 6/7; 1 mark for 1 − 6/7 = 1/7')}}

# ---------------- Unit 12 Measure ----------------
assert 100 // 5 == 20 and 8 * 20 == 160 and 4 * 1000 == 4000 and 6000 // 1000 == 6 and 1000 + 500 == 1500
assert 1000 - 350 - 250 == 400
assert 5 * 1000 == 5000 and 8000 // 1000 == 8 and 2 * 1000 + 100 == 2100
tf12 = (True, False, 1500 > 1000, 900 > 1000); assert tf12 == (True, False, True, False)   # a teaspoon is about 5 ml; a bucket is about 10 litres
assert 200 // 4 == 50 and 6 * 50 == 300 and 300 + 50 == 350 <= 400 and 3 * 150 == 450 and 1000 - 450 == 550
temps = {'Hanoi': 31, 'Da Lat': 19, 'Sydney': 24, 'Seoul': 7}
assert 26 % 2 == 0 and 26 - 8 == 18 and min(temps, key=temps.get) == 'Seoul' and temps['Hanoi'] - temps['Da Lat'] == 12
assert 19 + 6 == 25 and 25 - 9 == 16
u12 = paper(12, 'Measure',
    ('Mass in grams and kilograms', '3Gm.04', [
        Q(1, 'A lemon is put on a scale. The scale is marked 0 g, 100 g and 200 g. The arrow shows the mass of the lemon.',
          P('a', 'How many grams does each small step on the scale show?', 'Answer:', 1, unit='g'),
          P('b', 'What is the mass of the lemon?', 'Answer:', 1, unit='g'),
          fig={'kind': 'numline', 'min': 0, 'max': 10, 'bare': True, 'ticks': [[0, '0 g'], [5, '100 g'], [10, '200 g']], 'mark': 8}),
        Q(2, 'Write the missing number in each box.', P('a', '4 kg = ☐ g', '☐ ='), P('b', '6000 g = ☐ kg', '☐ ='), P('c', '1 kg 500 g = ☐ g', '☐ =')),
        Q(3, 'Which is the best estimate for the mass of an apple?', P(ring=['15 g', '150 g', '15 kg', '150 kg'], m=1)),
        H(4, 'A sack holds 1 kg of rice. Mai cooks 350 g of the rice on Monday and 250 g on Tuesday.\nHow many grams of rice are left in the sack? Show your working.',
          P(None, None, 'Answer:', 2, lines=2, unit='g')),
    ]),
    ('Capacity in millilitres and litres', '3Gm.05', [
        Q(5, 'Write the missing number in each box.', P('a', '5 litres = ☐ ml', '☐ ='), P('b', '8000 ml = ☐ litres', '☐ ='), P('c', '2 litres 100 ml = ☐ ml', '☐ =')),
        Q(6, 'Put a tick in the correct box for each statement.',
          P(tf=['A teaspoon holds about 5 ml.', 'A bucket holds about 10 ml.', '1500 ml is more than 1 litre.', '900 ml is more than 1 litre.'], m=2)),
        Q(7, 'This is the scale on the side of a measuring jug. It is marked 0 ml, 200 ml and 400 ml. The arrow shows the level of the water.',
          P('a', 'How much water is in the jug?', 'Answer:', 1, unit='ml'),
          P('b', 'Leo pours in 50 ml more water. How much water is in the jug now?', 'Answer:', 1, unit='ml'),
          fig={'kind': 'numline', 'min': 0, 'max': 8, 'bare': True, 'ticks': [[0, '0 ml'], [4, '200 ml'], [8, '400 ml']], 'mark': 6}),
        H(8, 'A bottle holds 1 litre of water. Carlos fills 3 cups from the bottle. Each cup holds 150 ml.\nHow much water is left in the bottle? Show your working.',
          P(None, None, 'Answer:', 2, lines=2, unit='ml')),
    ]),
    ('Temperature in degrees Celsius', '3Gm.06', [
        Q(9, 'Look at the thermometer. It is numbered 0, 10, 20, 30 and 40.',
          P('a', 'Write the temperature that it shows.', 'Answer:', 1, unit='°C'),
          P('b', 'The temperature falls by 8 degrees. What is the new temperature?', 'Answer:', 1, unit='°C'),
          fig={'kind': 'thermometer', 'min': 0, 'max': 40, 'value': 26, 'major': 10, 'minor': 2}),
        Q(10, 'The table shows the temperature in four cities at midday.',
          P('a', 'Which city is the coldest?', 'Answer:', 1),
          P('b', 'How many degrees warmer is Hanoi than Da Lat?', 'Answer:', 1, unit='degrees'),
          table={'head': ['City'] + list(temps), 'rows': [['Temperature (°C)'] + [str(v) for v in temps.values()]]}),
        Q(11, 'Which is the best estimate for the temperature of a cold drink with ice in it?', P(ring=['4 °C', '40 °C', '70 °C', '100 °C'], m=1)),
        H(12, 'On Monday the temperature at midday is 19 °C. On Tuesday it is 6 degrees warmer than on Monday. On Wednesday it is 9 degrees colder than on Tuesday.\nWhat is the temperature at midday on Wednesday? Show your working.',
          P(None, None, 'Answer:', 2, lines=2, unit='°C')),
    ]))
k12 = {'1': {'a': K('20 g', '100 g ÷ 5 steps'), 'b': K('160 g')},
       '2': {'a': K(4000), 'b': K(6), 'c': K(1500)},
       '3': {'': K('150 g')},
       '4': {'': K('400 g', '1 mark for 1 kg = 1000 g or for 350 + 250 = 600; 1 mark for 1000 − 600 = 400')},
       '5': {'a': K(5000), 'b': K(8), 'c': K(2100)},
       '6': {'': K(TF(*tf12), TF2)},
       '7': {'a': K('300 ml', 'each small step is 50 ml'), 'b': K('350 ml', 'follow through from part (a): their answer + 50')},
       '8': {'': K('550 ml', '1 mark for 3 × 150 = 450 ml (or 150 + 150 + 150); 1 mark for 1000 − 450 = 550')},
       '9': {'a': K('26 °C', 'each small step is 2 degrees'), 'b': K('18 °C', 'follow through from part (a): their answer − 8')},
       '10': {'a': K('Seoul'), 'b': K('12', '31 − 19')},
       '11': {'': K('4 °C')},
       '12': {'': K('16 °C', '1 mark for Tuesday 19 + 6 = 25 °C; 1 mark for 25 − 9 = 16')}}

# ---------------- Unit 13 Time (2) ----------------
assert [mins(b) - mins(a) for a, b in (('3:10', '3:45'), ('8:40', '9:05'), ('11:30', '12:20'))] == [35, 25, 50]
assert clock(mins('4:20') + 35) == '4:55' and clock(mins('6:15') - 45) == '5:30' and 60 + 25 == 85 and 100 - 60 == 40
assert (mins('4:15') - mins('3:40'), mins('5:00') - mins('4:20')) == (35, 40) and max(75, 70, 65, 80) == 80 and (60 + 15, 60 + 5) == (75, 65)
assert clock(mins('9:45') + 90) == '11:15' and clock(mins('11:15') + 20) == '11:35'
stops = ['School', 'Market', 'Library', 'Park']; gaps = [0, 15, 35, 50]
bus = {b: [clock(mins(s) + g) for g in gaps] for b, s in (('Bus 1', '8:05'), ('Bus 2', '8:35'), ('Bus 3', '9:15'))}
assert bus['Bus 2'][1] == '8:50' and [b for b in bus if bus[b][3] == '8:55'] == ['Bus 1'] and mins(bus['Bus 3'][2]) - mins(bus['Bus 3'][0]) == 35
assert min(t[2] for t in bus.values() if mins(t[2]) >= mins('9:00')) == '9:10'
day = [['Art', '9:00', '9:40'], ['Music', '9:40', '10:10'], ['Break', '10:10', '10:30'], ['Science', '10:30', '11:25']]
assert all(day[i][2] == day[i + 1][1] for i in range(3)) and mins('11:25') - mins('10:30') == 55 and mins('9:25') - mins('9:00') == 25
assert (clock(mins('3:15') + 30), clock(mins('4:30') - 30), clock(mins('4:40') + 30)) == ('3:45', '4:00', '5:10')
arrive = {b: mins(b) + 25 for b in ('7:40', '7:55', '8:10')}; assert max(b for b in arrive if arrive[b] <= mins('8:30')) == '7:55' and clock(arrive['7:55']) == '8:20' and clock(arrive['8:10']) == '8:35'
u13 = paper(13, 'Time (2)',
    ('Time intervals', '3Gt.03', [
        Q(1, 'How many minutes are there', P('a', 'from 3:10 to 3:45?', 'Answer:', 1, unit='minutes'), P('b', 'from 8:40 to 9:05?', 'Answer:', 1, unit='minutes'), P('c', 'from 11:30 to 12:20?', 'Answer:', 1, unit='minutes')),
        Q(2, 'Work out each time.',
          P('a', 'A film starts at 4:20 and lasts 35 minutes. What time does it end?', 'Answer:', 1),
          P('b', 'A swimming lesson lasts 45 minutes. It ends at 6:15. What time does it start?', 'Answer:', 1)),
        Q(3, 'Write the missing number in each box.', P('a', '1 hour 25 minutes = ☐ minutes', ['☐ =']), P('b', '100 minutes = 1 hour ☐ minutes', ['☐ ='])),
        Q(4, 'Mai has a piano lesson from 3:40 to 4:15. Nam has a piano lesson from 4:20 to 5:00.\nWhose lesson is longer? How many minutes longer is it?',
          P(None, None, ['Name:', 'Minutes longer:'], 2, lines=1)),
        Q(5, 'Which is the longest time?', P(ring=['1 hour 15 minutes', '70 minutes', '1 hour 5 minutes', '80 minutes'], m=1)),
        H(6, 'Aisha gets on a train at 9:45. The train journey takes 1 hour 30 minutes. Then she walks for 20 minutes to her grandmother’s house.\nWhat time does Aisha arrive at the house? Show your working.',
          P(None, None, 'Answer:', 2, lines=2)),
    ]),
    ('Reading and using timetables', '3Gt.04', [
        Q(7, 'Here is a morning bus timetable.',
          P('a', 'What time does Bus 2 leave the Market?', 'Answer:', 1),
          P('b', 'Which bus gets to the Park at 8:55?', 'Answer:', 1),
          P('c', 'How many minutes does Bus 3 take to go from the School to the Library?', 'Answer:', 1, unit='minutes'),
          P('d', 'Omar gets to the Library bus stop at 9:00. What time does the next bus leave the Library?', 'Answer:', 1),
          table={'head': ['Bus stop'] + list(bus), 'rows': [[s] + [bus[b][i] for b in bus] for i, s in enumerate(stops)]}),
        Q(8, 'Here is the Tuesday morning timetable for Class 3.',
          P('a', 'What starts at 9:40?', 'Answer:', 1),
          P('b', 'How many minutes does Science last?', 'Answer:', 1, unit='minutes'),
          P('c', 'Khoa arrives at 9:25. How many minutes of Art has he missed?', 'Answer:', 1, unit='minutes'),
          table={'head': ['Activity', 'Starts', 'Ends'], 'rows': day}),
        Q(9, 'Each class at a dance club lasts 30 minutes. Complete the timetable.',
          P(None, None, None, 2, table={'head': ['Class', 'Starts', 'Ends'], 'rows': [['Ballet', '3:15', ''], ['Tap', '', '4:30'], ['Hip-hop', '4:40', '']]})),
        H(10, 'Lan must be at school by 8:30. The bus journey to school takes 25 minutes. Buses leave her bus stop at 7:40, 7:55 and 8:10.\nWhich is the latest bus that Lan can take? Explain how you know.',
          P(None, None, 'Answer:', 2, lines=3)),
    ]))
k13 = {'1': {'a': K('35'), 'b': K('25', '20 minutes to 9:00, then 5 more'), 'c': K('50', '30 minutes to 12:00, then 20 more')},
       '2': {'a': K('4:55'), 'b': K('5:30')},
       '3': {'a': K(85), 'b': K(40)},
       '4': {'': K('Nam, 5 minutes longer', '1 mark for 35 minutes and 40 minutes; 1 mark for Nam and 5')},
       '5': {'': K('80 minutes is ringed', '1 hour 15 minutes = 75 minutes and 1 hour 5 minutes = 65 minutes')},
       '6': {'': K('11:35', '1 mark for 11:15 (the train arrives); 1 mark for 11:15 + 20 minutes = 11:35')},
       '7': {'a': K('8:50'), 'b': K('Bus 1'), 'c': K('35', 'from 9:15 to 9:50'), 'd': K('9:10', 'Bus 2')},
       '8': {'a': K('Music'), 'b': K('55'), 'c': K('25')},
       '9': {'': K('Ballet ends 3:45; Tap starts 4:00; Hip-hop ends 5:10', '2 marks for all three correct; 1 mark for two correct')},
       '10': {'': K('The 7:55 bus', '1 mark for 7:55; 1 mark for a reason, e.g. 7:55 + 25 minutes = 8:20, which is before 8:30, but the 8:10 bus arrives at 8:35, which is too late')}}

# ---------------- Unit 14 Angles and Movement ----------------
assert 2 * 1 == 2 and 4 * 1 == 4 and 2 * 2 == 4   # right angles in a half turn; quarter turns and half turns in a whole turn
hand = lambda start, quarters: (start + 3 * quarters - 1) % 12 + 1   # clock number after a turn (clockwise +)
assert hand(4, 2) == 10 and hand(4, -1) == 1 and 1 * 2 + 3 * 1 == 5 and 5 % 4 == 1
trap = [[0, 0], [5, 0], [3, 3], [0, 3]]
dot = lambda i: sum((trap[i - 1][k] - trap[i][k]) * (trap[(i + 1) % 4][k] - trap[i][k]) for k in (0, 1))   # 0 at a right angle, negative at a bigger angle, positive at a smaller one
corner = ['right' if dot(i) == 0 else 'bigger' if dot(i) < 0 else 'smaller' for i in range(4)]; assert dict(zip('ABCD', corner)) == {'A': 'right', 'B': 'smaller', 'C': 'bigger', 'D': 'right'}
NESW = ['North', 'East', 'South', 'West']; turn = lambda d, quarters: NESW[(NESW.index(d) + quarters) % 4]   # clockwise +
assert turn('North', 1) == 'East' and turn('East', 2) == 'West'
pts = {'A': (1, 2), 'B': (5, 4), 'C': (3, 5)}; assert (pts['B'][0] - pts['A'][0], pts['B'][1] - pts['A'][1]) == (4, 2) and (4, 1) not in pts.values()
assert (6 - 4, 5 - 2) == (2, 3) and 4 - 1 == 3
tf14 = (turn('East', 2) == 'West', turn('South', 1) == 'East', turn('East', 2) == 'West', True); assert tf14 == (True, False, True, True)   # last: North changes the second number, e.g. (1, 2) to (1, 3)
car = (5, 1); car = (car[0], car[1] + 3); assert car == (5, 4); car = (car[0] - 4, car[1]); assert car == (1, 4); car = (car[0], car[1] - 1); assert car == (1, 3)
u14 = paper(14, 'Angles and Movement',
    ('Angles and turns', '3Gg.03', [
        Q(1, 'Write the missing number in each box.', P('a', 'A half turn is the same as ☐ right angles.', '☐ ='), P('b', '☐ quarter turns make one whole turn.', '☐ ='), P('c', '☐ half turns make one whole turn.', '☐ =')),
        Q(2, 'Minh checks each corner of this shape with the corner of a sheet of paper.',
          P('a', 'Which two corners are right angles?', 'Corners', 1),
          P('b', 'Which corner is bigger than a right angle?', 'Corner', 1),
          P('c', 'Which corner is smaller than a right angle?', 'Corner', 1),
          fig={'kind': 'shape', 'pts': trap, 'v': list('ABCD')}),
        Q(3, 'The minute hand of a clock points to 4.',
          P('a', 'The hand makes a half turn. Which number does it point to now?', 'Answer:', 1),
          P('b', 'The hand starts at 4 again. It makes a quarter turn anticlockwise. Which number does it point to now?', 'Answer:', 1)),
        Q(5, 'Mai faces the door. She turns clockwise until she faces the door again for the first time. Which turn does she make?',
          P(ring=['quarter turn', 'half turn', 'three-quarter turn', 'whole turn'], m=1)),
        H(6, 'A toy robot makes a half turn clockwise. Then it makes 3 quarter turns clockwise.\nHow many right angles has the robot turned through altogether? Is it facing the way it started? Explain how you know.',
          P(None, None, None, 2, lines=3)),
    ]),
    ('Compass directions and position on a grid', '3Gp.01', [
        Q(7, 'Hoa faces North.',
          P('a', 'She makes a quarter turn clockwise. Which direction does she face now?', 'Answer:', 1),
          P('b', 'Next she makes a half turn. Which direction does she face now?', 'Answer:', 1)),
        Q(8, 'Three points are marked on the grid. The grid lines are numbered from 0 to 6. North is up the page and East is to the right.\nA position is written (across, up). For example, (4, 1) is 4 across and 1 up.',
          P('a', 'Write the position of point A.', 'A is at', 1),
          P('b', 'Which point is at (3, 5)?', 'Point', 1),
          P('c', 'How many squares East and how many squares North is the move from A to B?', ['Squares East:', 'Squares North:'], 1),
          fig={'kind': 'coord', 'x': [0, 6], 'y': [0, 6], 'xl': ' ', 'yl': 'North', 'points': [{'x': x, 'y': y, 'l': k} for k, (x, y) in pts.items()]}),
        Q(9, 'Positions on a grid are written like (3, 2).',
          P('a', 'A counter is at (6, 5). It moves 4 squares West and 2 squares South. Where is it now?', 'Answer:', 1),
          P('b', 'A counter moves in a straight line from (1, 4) to (1, 1). How many squares does it move, and in which direction?', ['Number of squares:', 'Direction:'], 1)),
        Q(10, 'Put a tick in the correct box for each statement.',
          P(tf=['East is opposite to West.', 'A quarter turn clockwise from South faces East.', 'A half turn from East faces West.', 'Moving North changes the second number of a position.'], m=2)),
        H(11, 'Sofia’s toy car starts at (5, 1) on a grid. It moves 3 squares North, then 4 squares West, then 1 square South.\nWhere does the car finish? Show your working.',
          P(None, None, 'Answer:', 2, lines=2)),
    ]))
k14 = {'1': {'a': K(2), 'b': K(4), 'c': K(2)},
       '2': {'a': K('A and D'), 'b': K('C'), 'c': K('B')},
       '3': {'a': K(10), 'b': K(1, 'a quarter turn is 3 numbers on the clock face')},
       '5': {'': K('whole turn is ringed')},
       '6': {'': K('5 right angles; No, it is not facing the way it started', '1 mark for 2 + 3 = 5 right angles; 1 mark for No with a reason, e.g. a whole turn is 4 right angles, so the robot has gone one quarter turn past its start')},
       '7': {'a': K('East'), 'b': K('West')},
       '8': {'a': K('(1, 2)'), 'b': K('C'), 'c': K('4 East and 2 North', 'both numbers correct')},
       '9': {'a': K('(2, 3)'), 'b': K('3 squares, South', 'both correct')},
       '10': {'': K(TF(*tf14), TF2 + '; a quarter turn clockwise from South faces West')},
       '11': {'': K('(1, 3)', '1 mark for (5, 4) or (1, 4) seen, or for one number correct; 2 marks for (1, 3)')}}

# ---------------- Unit 15 Graphs ----------------
books = {'Monday': 3, 'Tuesday': 5, 'Wednesday': 2, 'Thursday': 4}   # pictures, each = 10 books
assert books['Tuesday'] * 10 == 50 and (books['Thursday'] - books['Wednesday']) * 10 == 20 and 60 // 10 == 6 and 4 * 10 + 10 // 2 == 45
travel = {'Walk': 8, 'Bike': 5, 'Bus': 10, 'Car': 4}
assert travel['Bus'] == 10 and travel['Bike'] == 5 and travel['Walk'] - travel['Car'] == 4 and sum(travel.values()) == 27
assert (15 // 5, 2 * 5, 5 // 5) == (3, 10, 1) and (8 + 10) // 2 == 9 and (7 * 2, 4 * 2, 7 * 2 - 4 * 2) == (14, 8, 6)
venn = {'a': [60, 90], 'ab': [20, 40], 'b': [7, 33], 'out': [75]}; where = lambda n: ('a' if n >= 50 else 'ab') if n % 10 == 0 else 'b' if n < 50 else 'out'
assert all(where(n) == k for k, v in venn.items() for n in v) and where(45) == 'b' and all(where(n) == 'a' for n in (50, 70, 100))
nums = [9, 14, 23, 30, 37, 6]; box = lambda o, big: [n for n in nums if (n % 2 == 1) == o and (n > 20) == big]
assert (box(True, True), box(False, True), box(True, False), box(False, False)) == ([23, 37], [30], [9], [14, 6])
glasses = {'girls': (3, 9), 'boys': (4, 8)}; assert glasses['boys'][0] == 4 and sum(glasses['girls']) == 12
assert [n for n in range(10) if n % 2 == 0] == [0, 2, 4, 6, 8] and 12 == 3 * 4 and 12 % 2 == 0
u15 = paper(15, 'Graphs',
    ('Pictograms and bar charts', '3Ss.03', [
        Q(1, 'The pictogram shows the number of books borrowed from a school library.\nKey: ● = 10 books',
          P('a', 'How many books were borrowed on Tuesday?', 'Answer:', 1),
          P('b', 'How many more books were borrowed on Thursday than on Wednesday?', 'Answer:', 1),
          P('c', 'On Friday 60 books are borrowed. How many ● are needed to show this?', 'Answer:', 1),
          P('d', 'On Saturday the row has ● ● ● ● and half a ●. How many books is this?', 'Answer:', 1),
          table={'head': ['Day', 'Books borrowed'], 'rows': [[d, ' '.join('●' * n)] for d, n in books.items()]}),
        Q(2, 'The bar chart shows how the children in Class 3 travel to school. The scale is numbered 0, 2, 4, 6, 8, 10.',
          P('a', 'How many children come by bus?', 'Answer:', 1),
          P('b', 'How many children come by bike?', 'Answer:', 1),
          P('c', 'How many more children walk than come by car?', 'Answer:', 1),
          P('d', 'How many children are in Class 3 altogether?', 'Answer:', 1),
          fig={'kind': 'barchart', 'labels': list(travel), 'values': list(travel.values()), 'ymax': 10, 'step': 2, 'ylabel': 'Number of children'}),
        Q(3, 'Minh counts the birds in a park. He wants to draw a pictogram with the key ● = 5 birds.\nComplete the table.',
          P(None, None, None, 2, table={'head': ['Bird', 'Number of birds', 'Number of ●'], 'rows': [['Sparrow', '15', ''], ['Pigeon', '', '2'], ['Robin', '5', '']]})),
        Q(4, 'Nam draws a bar chart. The scale is numbered 0, 2, 4, 6, 8, 10. He draws a bar to show 9 ice creams. Where is the top of the bar?',
          P(ring=['on the line for 8', 'halfway between 8 and 10', 'on the line for 10', 'halfway between 9 and 10'], m=1)),
        H(5, 'In a pictogram, ● = 2 children. The row for cats has 7 pictures. The row for dogs has 4 pictures.\nLan says, “3 more children chose cats than dogs.”\nIs Lan correct? Explain how you know.',
          P(None, None, None, 2, lines=3)),
    ]),
    ('Venn diagrams and Carroll diagrams', '3Ss.04', [
        Q(6, 'Some numbers are sorted in a Venn diagram.',
          P('a', 'Write one number from the diagram that is a multiple of 10 and also less than 50.', 'Answer:', 1),
          P('b', 'Where does the number 45 go?', None, 1, ring=['in “multiple of 10” only', 'in the overlap', 'in “less than 50” only', 'outside both circles']),
          P('c', 'Write a new number that goes in the “multiple of 10” circle but not in the overlap.', 'Answer:', 1),
          fig={'kind': 'venn', 'sets': ['multiple of 10', 'less than 50'], **{k: [str(n) for n in v] for k, v in venn.items()}}),
        Q(7, 'Write each of these numbers in the correct box of the Carroll diagram.\n' + ',  '.join(str(n) for n in nums),
          P(None, None, None, 2, table={'head': ['', 'odd', 'not odd'], 'rows': [['more than 20', '', ''], ['not more than 20', '', '']]})),
        Q(8, 'The Carroll diagram shows the number of children in a club.',
          P('a', 'How many boys wear glasses?', 'Answer:', 1),
          P('b', 'How many girls are in the club altogether?', 'Answer:', 1),
          table={'head': ['', 'wears glasses', 'does not wear glasses'], 'rows': [[k, str(a), str(b)] for k, (a, b) in glasses.items()]}),
        Q(9, 'Omar draws a Venn diagram. One circle is for numbers less than 10. The other circle is for even numbers.',
          P('a', 'Write a number that goes in the overlap.', 'Answer:', 1),
          P('b', 'Write a number that goes outside both circles.', 'Answer:', 1)),
        H(10, 'Bao sorts numbers into a Venn diagram. One circle is for odd numbers. The other circle is for numbers in the 3 times table.\nBao puts 12 in the overlap.\nIs Bao correct? Explain how you know.',
          P(None, None, None, 2, lines=3)),
    ]))
k15 = {'1': {'a': K(50), 'b': K(20, '40 − 20, or 2 more pictures'), 'c': K(6), 'd': K(45, 'half a picture shows 5 books')},
       '2': {'a': K(10), 'b': K(5, 'the bar is halfway between 4 and 6'), 'c': K(4, '8 − 4'), 'd': K(27, '8 + 5 + 10 + 4')},
       '3': {'': K('Sparrow 3 pictures; Pigeon 10 birds; Robin 1 picture', '2 marks for all three correct; 1 mark for two correct')},
       '4': {'': K('“halfway between 8 and 10” is ringed')},
       '5': {'': K('No, Lan is not correct', '1 mark for No; 1 mark for a reason, e.g. each picture shows 2 children, so 3 more pictures means 6 more children (14 − 8 = 6)')},
       '6': {'a': K('20 or 40'), 'b': K('“less than 50” only is ringed', '45 is less than 50 but it is not a multiple of 10'), 'c': K('Any multiple of 10 that is 50 or more', 'e.g. 50, 70, 80 or 100 (60 and 90 are already in the diagram)')},
       '7': {'': K('odd and more than 20: 23, 37; not odd and more than 20: 30; odd and not more than 20: 9; not odd and not more than 20: 14, 6', '2 marks for all six numbers correct; 1 mark for four or five correct')},
       '8': {'a': K(4), 'b': K(12, '3 + 9')},
       '9': {'a': K('0, 2, 4, 6 or 8'), 'b': K('Any odd number that is 11 or more', 'e.g. 11, 13 or 25')},
       '10': {'': K('No, Bao is not correct', '1 mark for No; 1 mark for a reason, e.g. 12 is in the 3 times table (3 × 4) but it is even, not odd, so it goes only in the “3 times table” circle')}}

# ---------------- Unit 16 Chance ----------------
bag = {'red': 5, 'green': 3}; chance = lambda n: CHANCE[0] if n == sum(bag.values()) else CHANCE[1] if n else CHANCE[2]
ev16 = [chance(bag.get(c, 0)) for c in ('red', 'blue')] + [chance(bag['red'] + bag['green']), chance(bag['green'])]; assert ev16 == ['might happen', 'will not happen', 'will happen', 'might happen']
spin = ['2', '4', '6', '4', '8', '4']; assert max(set(spin), key=spin.count) == '4' and all(int(x) % 2 == 0 for x in spin) and '5' not in spin
assert 7 > 2 and 5 + 2 + 1 == 8 and 5 < 8
picks = 'Y G Y Y R G Y Y R Y G Y Y Y G'.split(); cnt = {c: picks.count(c) for c in 'YGR'}; assert cnt == {'Y': 9, 'G': 4, 'R': 2} and len(picks) == 15 and cnt['Y'] - cnt['G'] == 5
cards = {'Circle': 12, 'Square': 6, 'Triangle': 10, 'Star': 4}; assert cards['Triangle'] == 10 and cards['Circle'] - cards['Star'] == 8 and sum(cards.values()) == 32
tf16 = (True, True, True, False); assert 25 - 14 == 11
u16 = paper(16, 'Chance',
    ('Describing chance', '3Sp.01', [
        Q(1, 'A bag has 5 red cubes and 3 green cubes. Linh takes one cube without looking.\nPut a tick in the correct box for each event.',
          P(None, None, None, 2, table={'head': ['Event'] + CHANCE, 'rows': [[e, '', '', ''] for e in ('The cube is red.', 'The cube is blue.', 'The cube is red or green.', 'The cube is green.')]})),
        Q(2, 'Khoa spins this spinner.',
          P('a', 'Which number is the spinner most likely to land on?', 'Answer:', 1),
          P('b', 'How likely is it that the spinner lands on an even number?', None, 1, ring=CHANCE),
          P('c', 'How likely is it that the spinner lands on 5?', None, 1, ring=CHANCE),
          fig={'kind': 'spinner', 'labels': spin}),
        Q(3, 'A box has 7 lemon sweets and 2 mint sweets. Emma takes one sweet without looking.',
          P('a', 'Which flavour is she more likely to take?', 'Answer:', 1),
          P('b', 'Explain how you know.', None, 1, lines=2)),
        Q(4, 'Which of these will not happen?',
          P(ring=['It will rain tomorrow.', 'Friday will come after Thursday.', 'You will grow to be 10 metres tall.', 'You will eat rice this week.'], m=1)),
        H(5, 'Leo makes a spinner with 8 equal parts. He colours 5 parts green, 2 parts orange and 1 part pink.\nLeo says, “My spinner will land on green.”\nIs Leo correct to say “will”? Explain how you know.',
          P(None, None, None, 2, lines=3)),
    ]),
    ('Chance experiments and recording results', '3Sp.02', [
        Q(6, 'Ravi takes a counter from a bag, writes down its colour and puts it back. He does this 15 times.\nY = yellow, G = green, R = red\n' + '   '.join(picks),
          P('a', 'Complete the table of his results.', None, 2, table={'head': ['Colour', 'Number of times'], 'rows': [['yellow', ''], ['green', ''], ['red', '']]}),
          P('b', 'How many more times did Ravi take yellow than green?', 'Answer:', 1)),
        Q(7, 'Aisha takes a shape card from a pack without looking, then puts it back. The bar chart shows her results. The scale is numbered 0, 2, 4, 6, 8, 10, 12.',
          P('a', 'How many times did she take a triangle?', 'Answer:', 1),
          P('b', 'How many more times did she take a circle than a star?', 'Answer:', 1),
          P('c', 'How many times did Aisha take a card altogether?', 'Answer:', 1),
          fig={'kind': 'barchart', 'labels': list(cards), 'values': list(cards.values()), 'ymax': 12, 'step': 2, 'ylabel': 'Number of times'}),
        Q(8, 'Put a tick in the correct box for each statement.',
          P(tf=['You should write down each result of an experiment.', 'A table is a good way to record the results of an experiment.',
                'A coin can land on heads three times in a row.', 'After a coin lands on heads five times in a row, the next flip must be tails.'], m=2)),
        Q(9, 'Yuki takes a button from a tin without looking, writes “round” or “square” and puts it back. She does this 25 times. She writes “round” 14 times.',
          P('a', 'How many times does she write “square”?', 'Answer:', 1),
          P('b', 'Yuki does the whole experiment again. How likely is it that she writes “round” exactly 14 times again?', None, 1, ring=CHANCE)),
        H(10, 'Emma flips a coin 10 times and gets 6 heads. Tuan flips the same coin 10 times and gets 3 heads.\nTuan says, “One of us made a mistake, because our results are different.”\nIs Tuan correct? Explain how you know.',
          P(None, None, None, 2, lines=3)),
    ]))
k16 = {'1': {'': K('; '.join(ev16), TF2 + ' (rows in order)')},
       '2': {'a': K(4, 'three of the six parts show 4'), 'b': K('“will happen” is ringed', 'every number on the spinner is even'), 'c': K('“will not happen” is ringed', 'there is no 5 on the spinner')},
       '3': {'a': K('lemon'), 'b': K('There are more lemon sweets than mint sweets', 'accept 7 is more than 2')},
       '4': {'': K('“You will grow to be 10 metres tall” is ringed')},
       '5': {'': K('No, Leo is not correct', '1 mark for No; 1 mark for a reason, e.g. green is the most likely colour, but the spinner might land on orange or pink, so green “might happen”')},
       '6': {'a': K('yellow 9, green 4, red 2', '2 marks for all three correct; 1 mark for two correct'), 'b': K(5, '9 − 4; follow through from their table')},
       '7': {'a': K(10), 'b': K(8, '12 − 4'), 'c': K(32, '12 + 6 + 10 + 4')},
       '8': {'': K(TF(*tf16), TF2)},
       '9': {'a': K(11, '25 − 14'), 'b': K('“might happen” is ringed', 'the results of a chance experiment can change each time')},
       '10': {'': K('No, Tuan is not correct', '1 mark for No; 1 mark for a reason, e.g. each flip is down to chance, so the number of heads can be different every time you do the experiment')}}

# ---------------- Unit 17 Pattern and Symmetry ----------------
shaded = [[2, 0], [1, 1], [2, 1], [0, 2], [2, 3]]; mirror = sorted([5 - c, r] for c, r in shaded)
assert mirror == [[3, 0], [3, 1], [3, 3], [4, 1], [5, 2]] and all(c >= 3 for c, r in mirror) and len(mirror) == 5
unit = ['■', '●', '●', '▲']; shown = [unit[i % 4] for i in range(10)]; assert [unit[i % 4] for i in (10, 11)] == ['●', '▲'] and unit[(14 - 1) % 4] == '●'
rep = [3, 5, 5]; seq = [rep[i % 3] for i in range(10)]; assert seq[:7] == [3, 5, 5, 3, 5, 5, 3] and seq[7:10] == [5, 5, 3] and seq[:9].count(5) == 6
pats = ['A B A', 'A B B', 'B A A B', 'A B A B', 'C A B A C']; sym = [p for p in pats if p.split() == p.split()[::-1]]; assert sym == ['A B A', 'B A A B', 'C A B A C']
left = ['R', 'B', 'B', 'Y']; assert left[::-1] == ['Y', 'B', 'B', 'R']
beads = ['red', 'blue', 'blue', 'green']; row9 = beads + ['yellow'] + beads[::-1]; assert len(row9) == 9 and row9[8 - 1] == 'blue' == row9[2 - 1]
u17 = paper(17, 'Pattern and Symmetry',
    ('2D shapes and lines of symmetry', '3Gg.04', [
        Q(1, 'Complete the table.', P(None, None, None, 2, table={'head': ['Name of shape', 'Number of sides'], 'rows': [['pentagon', ''], ['', '6'], ['octagon', '']]})),
        Q(2, 'How many lines of symmetry does each capital letter have?', P('a', 'Letter A', 'Answer:'), P('b', 'Letter H', 'Answer:'), P('c', 'Letter F', 'Answer:')),
        Q(3, 'Shape A is a rectangle. Shape B is a triangle with two equal sides.',
          P('a', 'How many lines of symmetry does shape A have?', 'Answer:', 1),
          P('b', 'How many lines of symmetry does shape B have?', 'Answer:', 1),
          fig={'kind': 'row', 'items': [{'kind': 'shape', 'pts': [[0, 0], [6, 0], [6, 3], [0, 3]]}, {'kind': 'shape', 'pts': [[0, 0], [4, 0], [2, 5]]}], 'caps': ['A', 'B']}),
        Q(4, 'Shade 5 more squares so that the dashed line is a line of symmetry for the pattern.', P(None, None, None, 2),
          fig={'kind': 'cells', 'cells': shaded, 'cols': 6, 'rows': 4, 'grid': True, 'mirror': {'x': 3}}),
        H(5, 'Omar says, “The capital letter N has a line of symmetry, because its two halves look the same.”\nIs Omar correct? Explain how you know.',
          P(None, None, None, 2, lines=3)),
    ]),
    ('Repeating and symmetrical patterns', '3Gg.05', [
        Q(6, 'Here is the start of a repeating pattern.\n' + '   '.join(shown) + '   …',
          P('a', 'Draw the next two shapes.', None, 1, lines=1),
          P('b', 'How many shapes are in the part that repeats?', 'Answer:', 1),
          P('c', 'Which shape is the 14th shape in the pattern?', 'Answer:', 1)),
        Q(7, 'Here is the start of a repeating number pattern.\n' + ', '.join(str(n) for n in seq[:7]) + ', …',
          P('a', 'Write the next three numbers.', None, 1, lines=1),
          P('b', 'How many times does the number 5 come in the first 9 numbers of the pattern?', 'Answer:', 1)),
        Q(8, 'A symmetrical pattern reads the same from left to right and from right to left. Which of these patterns are symmetrical?', P(ring=pats, ringAll=True, m=2)),
        Q(9, 'A row of 8 beads is symmetrical about the dashed line. R = red, B = blue, Y = yellow.\nWrite the letters of the four missing beads in order. Start at the dashed line.', P(None, None, 'Missing beads:', 1),
          fig={'kind': 'cells', 'cells': [[i, 0, '#fff', c] for i, c in enumerate(left)], 'cols': 8, 'rows': 1, 'grid': True, 'mirror': {'x': 4}}),
        H(10, 'A symmetrical pattern has 9 beads in a row. The first four beads are red, blue, blue, green. The middle bead is yellow.\nWhat colour is the 8th bead? Explain how you know.',
          P(None, None, 'Answer:', 2, lines=2)),
    ]))
k17 = {'1': {'': K('5 sides; hexagon; 8 sides', '2 marks for all three correct; 1 mark for two correct')},
       '2': {'a': K(1, 'down the middle'), 'b': K(2, 'one down the middle and one across the middle'), 'c': K(0)},
       '3': {'a': K(2), 'b': K(1)},
       '4': {'': K('The mirror image of each shaded square is shaded', '2 marks for all 5 correct and no extra squares; 1 mark for 3 or 4 correct. Counting squares from the left: ' +
                   '; '.join(f'row {r + 1}: ' + ' and '.join(f'square {c + 1}' for c, rr in mirror if rr == r) for r in range(4)))},
       '5': {'': K('No, Omar is not correct', '1 mark for No; 1 mark for a reason, e.g. when N is folded down the middle or across the middle the two halves do not fit on top of each other, so N has no line of symmetry')},
       '6': {'a': K('● then ▲'), 'b': K(4), 'c': K('●', '12 shapes make 3 full repeats, so the 14th shape is the 2nd shape of the repeat')},
       '7': {'a': K('5, 5 and 3'), 'b': K(6, 'the number 5 comes twice in each repeat of 3 numbers')},
       '8': {'': K(', '.join(sym[:-1]) + ' and ' + sym[-1], '2 marks for all three ringed and no others; 1 mark for two correct')},
       '9': {'': K(', '.join(left[::-1]))},
       '10': {'': K('blue', '1 mark for blue; 1 mark for a reason, e.g. the last four beads are the first four in reverse order (green, blue, blue, red), so the 8th bead matches the 2nd bead')}}

papers = [(u10, k10), (u11, k11), (u12, k12), (u13, k13), (u14, k14), (u15, k15), (u16, k16), (u17, k17)]
for p, k in papers:   # the e2e test (E3) fails when a key answer longer than 6 characters is printed on the paper
    text = json.dumps(p, ensure_ascii=False)
    assert not [d['a'] for q in k.values() for d in q.values() if len(d['a']) > 6 and d['a'] in text], p['unit']
write(papers, marks=(20, 30), questions=(10, 14))
