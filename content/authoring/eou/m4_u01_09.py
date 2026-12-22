#!/usr/bin/env python3
"""End of Unit Test papers: Cambridge Primary Maths Stage 4, Units 1-9 (Camday originals, see BRIEF.md + BRIEF-primary.md).
Writes web/content/eou/stage14-unit0N.json and .key.json. Every computable answer is asserted next to its unit."""
import datetime, json, math
from fractions import Fraction as Fr
from eoulib import P, Q, H, write


def K(a, note=None): return {'a': a, 'note': note} if note else {'a': a}


def paper(n, title, sections): return {'unit': f'stage14-unit{n:02d}', 'title': title, 'minutes': 30, 'calculator': False, 'sections': sections}


def sec(k, title, code, *qs): return {'k': k, 'title': title, 'code': code, 'qs': list(qs)}


def rnd(x, to): return (x + to // 2) // to * to   # school rounding, half up


def hm(t): h, m = t.split(':'); return int(h) * 60 + int(m)   # '13:10' -> minutes after midnight


def clock(mins): return f'{mins // 60:02d}:{mins % 60:02d}'


TF2 = '2 marks for all four; 1 mark for three correct'
ANS, BOX = 'Answer:', '☐ ='

# ---------------- Unit 1 Numbers and the Number System ----------------
assert [41 + 9, 41 + 18] == [50, 59] and [60 - 12, 60 - 24] == [48, 36] and 23 - 14 == 9 and 96 - 84 == 12
assert 27 + 6 * 2 == 39 and 9 - 4 * 3 == -3 and 13 - 6 == 7 and 6 + 7 * 7 == 55
assert 40 not in range(5, 60, 4) and 37 in range(5, 60, 4) and 41 in range(5, 60, 4)
T1 = {'Seoul': -7, 'Moscow': -12, 'London': 3, 'Beijing': -4}
assert min(T1, key=T1.get) == 'Moscow' and sorted(T1.values()) == [-12, -7, -4, 3] and T1['London'] - T1['Beijing'] == 7
assert -8 < -3 and 2 > -6 and -6 + 9 == 3 and 4 - 11 == -7
assert next(m for m in range(1, 20) if -9 + 2 * m > 0) == 5 and [-9 + 2 * m for m in range(1, 6)] == [-7, -5, -3, -1, 1]
assert 7305 // 100 % 10 == 3 and 4000 + 800 + 60 + 2 == 4862 and 6000 + 90 + 4 == 6094
assert 76 * 10 == 760 and 38 * 100 == 3800 and 5200 // 100 == 52 and 910 // 10 == 91 and 23 * 100 + 6 * 10 == 2360
u1 = paper(1, 'Numbers and the Number System', [
    sec('A', 'Counting and sequences', '4Ns.01',
        Q(1, 'Write the next two numbers in each sequence.', P('a', '14, 23, 32, 41, …', ANS), P('b', '96, 84, 72, 60, …', ANS)),
        Q(2, 'Write the missing number in each sequence.', P('a', '27, 33, ☐, 45, 51', BOX), P('b', '9, 5, 1, ☐, −7', BOX)),
        Q(3, 'Here is a sequence.\n6, 13, 20, 27, …', P('a', 'Write the rule for the sequence.', 'Rule:'), P('b', 'Find the 8th number in the sequence.', ANS)),
        H(4, 'Mai starts at 5 and counts on in steps of 4.\n5, 9, 13, 17, …\nMai says, “I will say the number 40.”\nIs Mai correct? Explain how you know.', P(None, None, None, 2, lines=3))),
    sec('B', 'Negative numbers', '4Ni.01',
        Q(5, 'The table shows the temperature at 6 a.m. in four cities.',
          P('a', 'Which city was the coldest?', ANS), P('b', 'Write the four temperatures in order. Start with the coldest.', ANS),
          P('c', 'How many degrees warmer was London than Beijing?', ANS, unit='degrees'),
          table={'head': ['City'] + list(T1), 'rows': [['Temperature (°C)'] + [str(v).replace('-', '−') for v in T1.values()]]}),
        Q(6, 'Write < or > to make each statement correct.', P('a', '−8 ☐ −3', ANS), P('b', '2 ☐ −6', ANS)),
        Q(7, 'Work out. You can use the number line to help you.', P('a', '−6 + 9', '='), P('b', '4 − 11', '='), fig={'kind': 'numline', 'min': -8, 'max': 8, 'step': 1}),
        H(8, 'The temperature in a freezer is −9 °C. Minh opens the door. The temperature rises 2 degrees every minute.\nAfter how many minutes is the temperature first above 0 °C? Show how you know.',
          P(None, None, ANS, 2, lines=3, unit='minutes'))),
    sec('C', 'Place value', '4Np.01',
        Q(9, 'Here is a number.\n7305', P('a', 'Write the value of the digit 3.', ANS), P('b', 'Write the number in words.', None, 1, lines=1)),
        Q(10, 'Write the missing number.', P('a', '4000 + ☐ + 60 + 2 = 4862', BOX), P('b', '6000 + 90 + 4 = ☐', BOX)),
        Q(11, 'Work out.', P('a', '76 × 10', '='), P('b', '38 × 100', '='), P('c', '5200 ÷ 100', '='), P('d', '910 ÷ 10', '=')),
        H(12, 'A shop sells stickers in boxes of 100 and packs of 10. Bao buys 23 boxes and 6 packs.\nHow many stickers does Bao buy? Show your working.', P(None, None, ANS, 2, lines=3, unit='stickers'))),
])
k1 = {'1': {'a': K('50, 59', 'add 9 each time'), 'b': K('48, 36', 'subtract 12 each time')},
      '2': {'a': K('39', 'add 6'), 'b': K('−3', 'subtract 4')},
      '3': {'a': K('Add 7 (each time)', 'accept “+ 7” or “count on in 7s”'), 'b': K('55', '6 + 7 lots of 7, or 6, 13, 20, 27, 34, 41, 48, 55')},
      '4': {'': K('No', '1 mark for “No”. 1 mark for a reason, e.g. she says 33, 37, 41, so she jumps over 40')},
      '5': {'a': K('Moscow'), 'b': K('−12, −7, −4, 3 (°C)'), 'c': K('7')},
      '6': {'a': K('−8 < −3'), 'b': K('2 > −6')},
      '7': {'a': K('3'), 'b': K('−7')},
      '8': {'': K('5 minutes', '−7, −5, −3, −1, 1. 1 mark for counting on in 2s from −9; 1 mark for 5')},
      '9': {'a': K('300', 'accept 3 hundreds'), 'b': K('Seven thousand, three hundred and five')},
      '10': {'a': K('800'), 'b': K('6094')},
      '11': {'a': K('760'), 'b': K('3800'), 'c': K('52'), 'd': K('91')},
      '12': {'': K('2360', '23 × 100 = 2300 and 6 × 10 = 60. 1 mark for 2300 or 60 seen; 1 mark for 2360')}}

# ---------------- Unit 2 Time and Timetables ----------------
assert 3 + 12 == 15 and 11 + 12 == 23 and 20 - 12 == 8 and 5 * 60 == 300 and 4 * 24 == 96 and 6 * 7 == 42 and 180 // 60 == 3
assert divmod(145, 60) == (2, 25) and 3 * 60 + 10 == 190
BUS = {'Old Town': ['07:20', '09:45', '13:10'], 'Market': ['07:38', '10:03', '13:28'], 'Museum': ['08:05', '10:30', '13:55'], 'Beach': ['08:30', '10:55', '14:20']}
assert all(hm(BUS[s][1]) - hm(BUS[s][0]) == 145 and hm(BUS[s][2]) - hm(BUS[s][1]) == 205 for s in BUS)   # the three buses take the same time between stops
assert hm(BUS['Museum'][0]) - hm(BUS['Old Town'][0]) == 45 and next(t for t in BUS['Market'] if hm(t) >= hm('10:10')) == '13:28'
assert hm('09:50') - hm('09:15') == 35 and hm('12:25') - hm('11:40') == 45 and clock(hm('14:30') + 55) == '15:25'
assert divmod(hm('17:25') - hm('15:40'), 60) == (1, 45)
MAY = [datetime.date(2025, 5, d) for d in range(1, 32)]; assert MAY[0].strftime('%A') == 'Thursday' and MAY[9].strftime('%A') == 'Saturday'
assert [d.day for d in MAY if d.weekday() == 0][2] == 19
assert clock(hm('14:05') - 20) == '13:45' and clock(hm('14:05') - 20 - 35) == '13:10'
u2 = paper(2, 'Time and Timetables', [
    sec('A', 'Time', '4Gt.01',
        Q(1, 'Write the time the clock shows.', P(None, None, ANS), fig={'kind': 'clock', 'h': 7, 'm': 40}),
        Q(2, 'Complete the table.', P(None, None, None, 2, table={'head': ['12-hour time', '24-hour time'], 'rows': [['3:25 p.m.', ''], ['', '08:10'], ['11:55 p.m.', ''], ['', '20:30']]})),
        Q(3, 'Write the missing number.', P('a', '5 minutes = ☐ seconds', BOX), P('b', '4 days = ☐ hours', BOX), P('c', '6 weeks = ☐ days', BOX), P('d', '180 minutes = ☐ hours', BOX)),
        Q(4, 'Change the units.', P('a', 'Write 145 minutes in hours and minutes.', ANS), P('b', 'Write 3 hours 10 minutes in minutes.', ANS, unit='minutes')),
        H(5, 'Quang says, “Half past midnight is 12:30 on the 24-hour clock.”\nIs Quang correct? Explain how you know.', P(None, None, None, 2, lines=3))),
    sec('B', 'Timetables and time intervals', '4Gt.02',
        Q(6, 'Here is part of a bus timetable.',
          P('a', 'What time does Bus 2 leave Market?', ANS), P('b', 'How many minutes does Bus 1 take to go from Old Town to Museum?', ANS, unit='minutes'),
          P('c', 'Sara gets to Market at 10:10. What time does the next bus leave Market?', ANS),
          table={'head': ['Stop', 'Bus 1', 'Bus 2', 'Bus 3'], 'rows': [[s] + BUS[s] for s in BUS]}),
        Q(7, 'Complete the table for these three lessons.', P(None, None, None, 3, table={'head': ['Lesson', 'Starts', 'Ends', 'How long'],
          'rows': [['Art', '09:15', '09:50', ''], ['Music', '11:40', '12:25', ''], ['Sport', '14:30', '', '55 minutes']]})),
        Q(8, 'A football match starts at 15:40 and ends at 17:25.\nHow long is the match? Give your answer in hours and minutes.', P(None, None, ANS, 2, lines=2)),
        Q(9, 'The 1st of May is a Thursday.', P('a', 'What day of the week is the 10th of May?', ANS), P('b', 'A school trip is on the third Monday in May. What is the date of the trip?', ANS)),
        H(10, 'A train leaves at 14:05. Thu must be at the station 20 minutes before the train leaves. Her walk to the station takes 35 minutes.\nWhat is the latest time Thu can leave home? Show your working.', P(None, None, ANS, 2, lines=3))),
])
k2 = {'1': {'': K('7:40', 'accept twenty to eight')},
      '2': {'': K('15:25; 8:10 a.m.; 23:55; 8:30 p.m.', '2 marks for all four; 1 mark for two or three correct')},
      '3': {'a': K('300'), 'b': K('96'), 'c': K('42'), 'd': K('3')},
      '4': {'a': K('2 hours 25 minutes', '120 minutes = 2 hours, 25 minutes left'), 'b': K('190', '180 + 10')},
      '5': {'': K('No', '1 mark for “No”. 1 mark for a reason, e.g. midnight is 00:00, so half past midnight is 00:30 (12:30 is half past midday)')},
      '6': {'a': K('10:03'), 'b': K('45', '07:20 to 08:05'), 'c': K('13:28', 'the 10:03 bus has gone')},
      '7': {'': K('Art 35 minutes; Music 45 minutes; Sport ends 15:25', '1 mark for each')},
      '8': {'': K('1 hour 45 minutes', 'e.g. 15:40 → 16:00 is 20 min, 16:00 → 17:25 is 1 h 25 min. 1 mark for a correct method or 105 minutes; 1 mark for the answer')},
      '9': {'a': K('Saturday', 'Thursdays are the 1st and 8th'), 'b': K('19 May', 'Mondays are the 5th, 12th, 19th')},
      '10': {'': K('13:10', '14:05 − 20 minutes = 13:45; 13:45 − 35 minutes = 13:10. 1 mark for 13:45 or for taking 55 minutes from 14:05; 1 mark for 13:10')}}

# ---------------- Unit 3 Addition and Subtraction of Whole Numbers ----------------
OPS = {'+': lambda a, b: a + b, '−': lambda a, b: a - b, '×': lambda a, b: a * b, '÷': lambda a, b: a / b}
assert 26 + 17 == 43 and 61 - 23 == 38 and 200 - 125 == 75 and 240 + 260 == 500
assert [o for o in OPS if OPS[o](36, 9) == 27] == ['−'] and [o for o in OPS if OPS[o](8, 6) == 48] == ['×']
assert 52 - 18 == 34 and 75 + 25 - 40 == 60 and 60 + 40 - 25 == 75
assert 356 + 218 == 574 and 479 + 264 == 743 and 683 - 247 == 436 and 702 - 356 == 346
assert rnd(412, 100) + rnd(293, 100) == 700 and 325 + 248 == 573 and 573 - 186 == 387 and 356 + 178 == 534
assert [(a, b) for a in range(10) for b in range(10) if 407 + 10 * a + 250 + b == 703] == [(4, 6)]
assert (147 + 235) % 2 == 0 and (612 - 87) % 2 == 1 and (58 + 364 + 21) % 2 == 1
u3 = paper(3, 'Addition and Subtraction of Whole Numbers', [
    sec('A', 'Missing numbers and operations', '4Ae.01',
        Q(1, 'Find the missing number.', P('a', '☐ + 17 = 43', BOX), P('b', '61 − ☐ = 38', BOX), P('c', '☐ − 125 = 75', BOX), P('d', '240 + ☐ = 500', BOX)),
        Q(2, 'Write +, −, × or ÷ in the circle to make each number sentence correct.', P('a', '36 ○ 9 = 27', ANS), P('b', '8 ○ 6 = 48', ANS)),
        Q(3, 'Nam has 52 marbles. He gives some marbles to his sister. Now he has 34 marbles.',
          P('a', 'Which number sentence matches this story?', None, 1, ring=['52 + ▲ = 34', '52 − ▲ = 34', '34 − ▲ = 52', '52 + 34 = ▲']), P('b', 'Find the value of ▲.', '▲ =')),
        H(4, 'Chi thinks of a number. She adds 25. Then she subtracts 40. Her answer is 60.\nWhat number did Chi think of? Show your working.', P(None, None, ANS, 2, lines=3))),
    sec('B', 'Addition and subtraction of whole numbers', '4Nc.01',
        Q(5, 'Work out. Show your working.', P('a', '356 + 218', '=', 1, lines=2), P('b', '479 + 264', '=', 1, lines=2), P('c', '683 − 247', '=', 1, lines=2), P('d', '702 − 356', '=', 1, lines=2)),
        Q(6, 'Which is the best estimate for 412 + 293?', P(ring=['600', '700', '800', '900'], m=1)),
        Q(7, 'A library has 325 story books and 248 fact books.', P('a', 'How many books does the library have altogether?', ANS, 1, lines=1),
          P('b', '186 of these books are out on loan. How many books are still in the library?', ANS, 1, lines=1)),
        Q(8, 'Leo works out 534 − 178 = 356.\nWrite an addition that Leo can use to check his answer.', P(None, None, ANS)),
        H(9, 'In this addition, ▲ and ● each stand for one missing digit.\n4▲7 + 25● = 703\nFind the two missing digits. Show how you know.', P(None, None, ['▲ =', '● ='], 2, lines=3))),
    sec('C', 'Odd and even numbers', '4Nc.02',
        Q(10, 'Put a tick in the correct box for each statement.', P(tf=['odd + odd = even', 'even + odd = even', 'even − even = even', 'odd − even = odd'], m=2)),
        Q(11, 'Do not work out the answers. Write odd or even for each answer.', P('a', '147 + 235', ANS), P('b', '612 − 87', ANS), P('c', '58 + 364 + 21', ANS)),
        H(12, 'An thinks of two whole numbers. The sum of her numbers is odd.\nAn says, “The difference between my numbers must be odd too.”\nIs An correct? Explain how you know.', P(None, None, None, 2, lines=3))),
])
k3 = {'1': {'a': K('26'), 'b': K('23'), 'c': K('200'), 'd': K('260')},
      '2': {'a': K('−', '36 − 9 = 27'), 'b': K('×', '8 × 6 = 48')},
      '3': {'a': K('Ringed: 52 − ▲ = 34'), 'b': K('18', '52 − 34')},
      '4': {'': K('75', 'Work backwards: 60 + 40 = 100, then 100 − 25 = 75. 1 mark for 100 seen or for using the inverse operations; 1 mark for 75')},
      '5': {'a': K('574'), 'b': K('743'), 'c': K('436'), 'd': K('346')},
      '6': {'': K('Ringed: 700', '400 + 300')},
      '7': {'a': K('573'), 'b': K('387', '573 − 186; follow through from part (a)')},
      '8': {'': K('356 + 178 = 534', 'accept 178 + 356 = 534')},
      '9': {'': K('▲ = 4, ● = 6', '447 + 256 = 703. Ones: 7 + 6 = 13. Tens: 4 + 5 + 1 = 10. 1 mark for each digit')},
      '10': {'': K('True, False, True, True', TF2)},
      '11': {'a': K('even', 'odd + odd'), 'b': K('odd', 'even − odd'), 'c': K('odd', 'even + even + odd')},
      '12': {'': K('Yes', '1 mark: an odd sum means one number is odd and the other is even. 1 mark: odd − even (or even − odd) is always odd. Accept 1 mark for two correct examples, e.g. 7 + 4 = 11 and 7 − 4 = 3')}}

# ---------------- Unit 4 Probability ----------------
BAGS = {'A': (5, 5), 'B': (10, 0), 'C': (1, 9), 'D': (0, 10), 'E': (8, 2)}   # bag: (red, white)
assert all(r + w == 10 for r, w in BAGS.values()) and [b for b in BAGS if BAGS[b][0] == BAGS[b][1]] == ['A'] and [b for b in BAGS if BAGS[b][0] == 0] == ['D']
assert sorted(BAGS, key=lambda b: BAGS[b][0]) == ['D', 'C', 'A', 'E', 'B']
SPIN = ['red', 'blue', 'red', 'green', 'red', 'red', 'blue', 'red']
assert max(set(SPIN), key=SPIN.count) == 'red' and SPIN.count('red') == 5 and SPIN.count('blue') == 2 and SPIN.count('green') == 1
assert 3 < 7 and 3 * 2 < 10 and 12 * 2 == 24 and 14 * 2 < 30 and 5 < len(range(1, 9)) < 10   # yellow unlikely; 4A even chance, 4B below half; 8 of the 10 cards are less than 9: likely, not certain
ROLLS = [4, 6, 3, None, 8, 4]; miss = 30 - sum(x for x in ROLLS if x); ROLLS[3] = miss
assert miss == 5 and ROLLS.index(max(ROLLS)) + 1 == 5 and ROLLS[1] + ROLLS[3] + ROLLS[5] == 15
BAR = {'red': 16, 'blue': 8, 'green': 6, 'yellow': 10}; assert sum(BAR.values()) == 40 and BAR['red'] - BAR['green'] == 10
assert 80 // 4 == 20 and 40 - 17 == 23 and abs(52 - 50) < abs(7 * 10 - 50)
u4 = paper(4, 'Probability', [
    sec('A', 'Likelihood', '4Sp.01',
        Q(1, 'Choose the best word from the list for each event.\nimpossible      unlikely      even chance      likely      certain',
          P('a', 'A fair coin lands on tails.', ANS), P('b', 'You roll a 9 on a dice numbered 1 to 6.', ANS),
          P('c', 'The day after Friday is Saturday.', ANS), P('d', 'Ten cards are numbered 1 to 10. You take one card without looking. Its number is less than 9.', ANS)),
        Q(2, 'Here is a fair spinner with 8 equal parts.', P('a', 'Which colour is the spinner most likely to land on?', ANS), P('b', 'Which colour is the spinner least likely to land on?', ANS),
          fig={'kind': 'spinner', 'labels': SPIN, 'colours': [{'red': '#F6C9C9', 'blue': '#C9DCF6', 'green': '#CBEBD3'}[c] for c in SPIN]}),
        Q(3, 'Thu has five bags of beads. She takes one bead from each bag without looking.',
          P('a', 'From which bag does Thu have an even chance of taking a red bead?', 'Bag'), P('b', 'From which bag is it impossible to take a red bead?', 'Bag'),
          P('c', 'Write the five bags in order. Start with the bag that is least likely to give a red bead.', ANS),
          table={'head': ['Bag', 'Red beads', 'White beads'], 'rows': [[b, str(r), str(w)] for b, (r, w) in BAGS.items()]}),
        Q(4, 'A bag has 7 blue counters and 3 yellow counters. Tuan takes one counter without looking.\nHow likely is it that the counter is yellow?',
          P(ring=['impossible', 'unlikely', 'even chance', 'likely', 'certain'], m=1)),
        H(5, 'In Class 4A, 12 of the 24 children walk to school. In Class 4B, 14 of the 30 children walk to school.\nOne child is picked from each class without looking.\n'
             'Omar says, “More children walk in Class 4B, so the child from 4B is more likely to be a walker.”\nIs Omar correct? Explain how you know.', P(None, None, None, 2, lines=4))),
    sec('B', 'Chance experiments', '4Sp.02',
        Q(6, 'Amira rolls a dice 30 times. The table shows her results. One result is missing.',
          P('a', 'How many times did Amira roll a 4?', ANS), P('b', 'Which number did she roll most often?', ANS), P('c', 'How many times did she roll an even number?', ANS),
          table={'head': ['Number on dice', '1', '2', '3', '4', '5', '6'], 'rows': [['Times rolled'] + [str(x) if i != 3 else '' for i, x in enumerate(ROLLS)]]}),
        Q(7, 'Khang spins a spinner 40 times. The bar chart shows his results.', P('a', 'How many times did the spinner land on blue?', ANS),
          P('b', 'How many more times did it land on red than on green?', ANS), fig={'kind': 'barchart', 'labels': list(BAR), 'values': list(BAR.values()), 'ymax': 20, 'step': 2}),
        Q(8, 'A fair spinner has 4 equal parts. One part is purple. Hoa spins it 80 times.\nAbout how many times do you expect it to land on purple?', P(None, None, ANS)),
        Q(9, 'Kim flips a coin 40 times. It lands on heads 17 times.\nHow many times does it land on tails?', P(None, None, ANS)),
        Q(10, 'Put a tick in the correct box for each statement.', P(tf=['On a fair dice, 2 and 5 are equally likely.', 'A fair coin lands on heads 3 times in a row. The next flip must be tails.',
          'More tries give a better idea of the chances.', 'A fair coin flipped 20 times always gives exactly 10 heads.'], m=2)),
        H(11, 'Bich and Nga test the same coin.\nBich flips it 10 times and gets 7 heads. She says, “The coin is not fair.”\nNga flips it 100 times and gets 52 heads. She says, “The coin is probably fair.”\n'
              'Who do you agree with? Explain how you know.', P(None, None, None, 2, lines=4))),
])
k4 = {'1': {'a': K('Even chance', '1 of the 2 sides'), 'b': K('Impossible', 'there is no 9'), 'c': K('Certain'), 'd': K('Likely', '8 of the 10 cards')},
      '2': {'a': K('red', '5 of the 8 parts'), 'b': K('green', 'only 1 of the 8 parts')},
      '3': {'a': K('A', '5 red and 5 white'), 'b': K('D', 'no red beads'), 'c': K('D, C, A, E, B')},
      '4': {'': K('Ringed: unlikely', '3 of the 10 counters are yellow, fewer than half')},
      '5': {'': K('No', '1 mark: in 4A exactly half walk (12 of 24), an even chance. 1 mark: in 4B fewer than half walk (14 is less than 15), so the 4B child is less likely to be a walker')},
      '6': {'a': K('5', '30 − (4 + 6 + 3 + 8 + 4) = 30 − 25'), 'b': K('5', 'rolled 8 times'), 'c': K('15', '6 + 5 + 4; follow through from part (a)')},
      '7': {'a': K('8'), 'b': K('10', '16 − 6')},
      '8': {'': K('20', '80 ÷ 4; accept “about 20”')},
      '9': {'': K('23', '40 − 17')},
      '10': {'': K('True, False, True, False', TF2)},
      '11': {'': K('Nga', '1 mark: Nga did many more flips, so her results are a better guide (10 flips are too few). 1 mark: 52 heads is close to half of 100, as expected for a fair coin')}}

# ---------------- Unit 5 Multiplication, Multiples and Factors ----------------
NUMS = [12, 18, 21, 27, 30, 36, 40]
assert 6 * 9 == 54 and 4 * 8 == 32 and 42 // 6 == 7 and 81 // 9 == 9
assert [n for n in NUMS if n % 6 == 0] == [12, 18, 30, 36] and [n for n in NUMS if n % 4 == 0 and n % 5 == 0] == [40]
assert [f for f in range(1, 29) if 28 % f == 0] == [1, 2, 4, 7, 14, 28]
RING45 = [3, 5, 6, 9, 10, 15]; assert [f for f in RING45 if 45 % f == 0] == [3, 5, 9, 15]
assert 6 * 8 // math.gcd(6, 8) == 24 and 24 // 6 == 4 and 24 // 8 == 3
assert 64 * 10 == 640 and 7 * 100 == 700 and 9 * 60 == 540 and rnd(68, 10) * 5 == 350
assert 40 * 7 == 280 and 6 * 7 == 42 and 46 * 7 == 322 and 38 * 4 == 152 and 87 * 6 == 522 and 24 * 8 == 192 and 15 * 8 == 120 and 120 - 95 == 25
u5 = paper(5, 'Multiplication, Multiples and Factors', [
    sec('A', 'Tables, multiples and factors', '4Nc.03',
        Q(1, 'Work out.', P('a', '6 × 9', '='), P('b', '4 × 8', '='), P('c', '42 ÷ 6', '='), P('d', '81 ÷ 9', '=')),
        Q(2, 'Here are some numbers.\n12     18     21     27     30     36     40', P('a', 'Write all the numbers that are multiples of 6.', ANS),
          P('b', 'Write the number that is a multiple of both 4 and 5.', ANS)),
        Q(3, 'Write all the factors of 28.', P(None, None, ANS, 2)),
        Q(4, 'Which of these numbers are factors of 45?', P(ring=[str(x) for x in RING45], ringAll=True, m=2)),
        H(5, 'Bread rolls come in packs of 6. Sausages come in packs of 8. Mr Long wants the same number of rolls and sausages.\nWhat is the smallest number of rolls he can buy? Show how you know.',
          P(None, None, ANS, 2, lines=3, unit='rolls'))),
    sec('B', 'Multiplication', '4Nc.04',
        Q(6, 'Work out.', P('a', '64 × 10', '='), P('b', '7 × 100', '='), P('c', '9 × 60', '=')),
        Q(7, 'Which is the best estimate for 68 × 5?', P(ring=['35', '300', '350', '3500'], m=1)),
        Q(8, 'Complete the grid. Use it to work out 46 × 7.', P(None, None, '46 × 7 =', 2), fig={'kind': 'areamodel', 'side': ['7'], 'top': ['40', '6'], 'cells': [['', '']]}),
        Q(9, 'Work out. Show your working.', P('a', '38 × 4', '=', 1, lines=2), P('b', '87 × 6', '=', 1, lines=2)),
        Q(10, 'A tray holds 24 eggs. A café buys 8 trays.\nHow many eggs does the café buy?', P(None, None, ANS, 1, lines=2, unit='eggs')),
        H(11, 'Ben saves $15 every week for 8 weeks. Then he buys a skateboard for $95.\nHow much money does Ben have left? Show your working.', P(None, None, '$', 2, lines=3))),
])
k5 = {'1': {'a': K('54'), 'b': K('32'), 'c': K('7'), 'd': K('9')},
      '2': {'a': K('12, 18, 30, 36', 'all four and no others'), 'b': K('40')},
      '3': {'': K('1, 2, 4, 7, 14, 28', '2 marks for all six and no others; 1 mark for four or five correct factors and no more than one wrong number')},
      '4': {'': K('Ringed: 3, 5, 9 and 15', '2 marks for all four and no others; 1 mark for three correct with no wrong rings, or four correct with one wrong ring')},
      '5': {'': K('24', 'Multiples of 6: 6, 12, 18, 24. Multiples of 8: 8, 16, 24. 24 is the first number in both lists (4 packs of rolls, 3 packs of sausages). 1 mark for listing multiples of 6 and 8; 1 mark for 24')},
      '6': {'a': K('640'), 'b': K('700'), 'c': K('540')},
      '7': {'': K('Ringed: 350', '70 × 5')},
      '8': {'': K('322', 'grid: 280 and 42. 1 mark for 280 and 42 in the grid; 1 mark for 322')},
      '9': {'a': K('152', '120 + 32'), 'b': K('522', '480 + 42')},
      '10': {'': K('192', '160 + 32')},
      '11': {'': K('$25', '15 × 8 = 120; 120 − 95 = 25. 1 mark for 120; 1 mark for 25')}}

# ---------------- Unit 6 2D Shapes ----------------
L_SHAPE = [[0, 0], [6, 0], [6, 2], [3, 2], [3, 5], [0, 5]]
sides = [math.dist(L_SHAPE[i], L_SHAPE[(i + 1) % 6]) for i in range(6)]; assert len(L_SHAPE) == 6 and len(set(sides)) > 1
assert 5 * 9 == 45 and 6 * 8 == 48 and 48 // 4 == 12
SHADED = [(0, 0), (1, 1), (2, 1), (2, 2), (1, 3)]; COLS = 6   # the mirror line is between columns 3 and 4
REFL = sorted(((COLS - 1 - c, r) for c, r in SHADED), key=lambda t: (t[1], t[0]))
assert all(c < 3 for c, r in SHADED) and REFL == [(5, 0), (3, 1), (4, 1), (3, 2), (4, 3)]
REFL_TXT = '; '.join(f"row {r + 1}: column{'s' if len(cs) > 1 else ''} {' and '.join(map(str, cs))}" for r, cs in sorted({r: [c + 1 for c, rr in REFL if rr == r] for _, r in REFL}.items()))
assert REFL_TXT == 'row 1: column 6; row 2: columns 4 and 5; row 3: column 4; row 4: column 5'
u6 = paper(6, '2D Shapes', [
    sec('A', '2D shapes and tessellation', '4Gg.01',
        Q(1, 'Complete the table.', P(None, None, None, 2, table={'head': ['Name of shape', 'Number of sides'], 'rows': [['pentagon', ''], ['', '8'], ['quadrilateral', ''], ['', '6']]})),
        Q(2, 'Here is a shape.', P('a', 'Write the name of this shape.', ANS), P('b', 'Is the shape regular or irregular? Explain how you know.', None, 1, lines=2), fig={'kind': 'shape', 'pts': L_SHAPE}),
        Q(3, 'Put a tick in the correct box for each statement.', P(tf=['A square is a regular polygon.', 'Every rectangle is a regular polygon.', 'A regular hexagon has 6 equal sides.', 'A circle is a polygon.'], m=2)),
        Q(4, 'Which of these shapes does not tessellate?', P(ring=['square', 'rectangle', 'circle', 'regular hexagon'], m=1)),
        Q(5, 'A regular pentagon has sides of 9 cm.\nFind the total length of all its sides.', P(None, None, ANS, 1, unit='cm')),
        H(6, 'A regular hexagon has sides of 8 cm. A square has the same perimeter as the hexagon.\nHow long is each side of the square? Show your working.', P(None, None, ANS, 2, lines=3, unit='cm'))),
    sec('B', 'Symmetry', '4Gg.02',
        Q(7, 'Write the number of lines of symmetry for each shape.', P('a', 'a square', ANS), P('b', 'a rectangle that is not a square', ANS), P('c', 'an equilateral triangle', ANS), P('d', 'a regular pentagon', ANS)),
        Q(8, 'Here are five capital letters.', P('a', 'Which letters have a vertical line of symmetry?', None, 2, ring=['B', 'T', 'N', 'W', 'E'], ringAll=True),
          P('b', 'Write the letter from the list that has no lines of symmetry.', ANS)),
        Q(9, 'The dashed line is a mirror line.\nShade five more squares to make the pattern symmetrical.', P(None, None, None, 2),
          fig={'kind': 'cells', 'cells': [[c, r, '#7C8794'] for c, r in SHADED], 'cols': COLS, 'rows': 4, 'grid': True, 'mirror': {'x': 3}}),
        Q(10, 'Put a tick in the correct box for each statement.', P(tf=['A circle has more than 10 lines of symmetry.', 'An isosceles triangle that is not equilateral has 1 line of symmetry.',
          'A regular hexagon has 6 lines of symmetry.', 'Every triangle has 3 lines of symmetry.'], m=2)),
        H(11, 'Kien says, “A shape with more sides always has more lines of symmetry.”\nGive an example to show that Kien is wrong. Explain how you know.', P(None, None, None, 2, lines=4))),
])
k6 = {'1': {'': K('5; octagon; 4; hexagon', '2 marks for all four; 1 mark for two or three correct')},
      '2': {'a': K('Hexagon (6 sides)'), 'b': K('Irregular', 'its sides are not all the same length (accept: its angles are not all equal)')},
      '3': {'': K('True, False, True, False', TF2)},
      '4': {'': K('Ringed: circle', 'circles leave gaps')},
      '5': {'': K('45', '5 × 9')},
      '6': {'': K('12', '6 × 8 = 48 cm; 48 ÷ 4 = 12 cm. 1 mark for 48; 1 mark for 12')},
      '7': {'a': K('4'), 'b': K('2'), 'c': K('3'), 'd': K('5')},
      '8': {'a': K('Ringed: T and W', '1 mark for each; take off 1 mark for each wrong ring'), 'b': K('N')},
      '9': {'': K('Shaded squares, counting from the top left: ' + REFL_TXT, '2 marks for all five; 1 mark for three or four correct')},
      '10': {'': K('True, True, True, False', TF2)},
      '11': {'': K('e.g. an equilateral triangle has 3 sides and 3 lines of symmetry, but a rectangle has 4 sides and only 2 lines of symmetry',
                   '1 mark for two shapes where the one with more sides has the same number of lines or fewer; 1 mark for the correct numbers of lines of symmetry')}}

# ---------------- Unit 7 Fractions ----------------
assert Fr(2, 5) + Fr(3, 5) == 1 and Fr(1, 6) == Fr(1) / 6 and Fr(4, 9) == Fr(4) / 9 and Fr(3) / 8 == Fr(3, 8)
assert Fr(1, 3) > Fr(1, 8) and Fr(1, 10) < Fr(1, 6) and Fr(3, 10) == 1 - Fr(3, 10) - Fr(4, 10) and Fr(3) / 4 == Fr(3, 4) < 1
assert Fr(1, 2) * 26 == 13 and Fr(1, 3) * 27 == 9 and Fr(1, 4) * 28 == 7 and Fr(1, 10) * 60 == 6
assert Fr(2, 3) * 18 == 12 and Fr(3, 4) * 24 == 18 and Fr(5, 6) * 30 == 25 and Fr(3, 8) * 40 == 15
assert Fr(1, 3) * 600 == 200 and 600 - 200 == 400 and Fr(1, 6) * 48 == 8 and Fr(1, 4) * 48 == 12 and 48 - 8 - 12 == 28
u7 = paper(7, 'Fractions', [
    sec('A', 'Understanding fractions', '4Nf.01',
        Q(1, 'The shape is divided into equal parts.', P('a', 'What fraction of the shape is shaded?', ANS), P('b', 'What fraction of the shape is not shaded?', ANS),
          fig={'kind': 'cells', 'cells': [[0, 0, '#7C8794'], [1, 0, '#7C8794'], [2, 0, '#FFFFFF'], [3, 0, '#FFFFFF'], [4, 0, '#FFFFFF']], 'cols': 5, 'rows': 1}),
        Q(2, 'Write each division as a fraction.', P('a', '1 ÷ 6', '='), P('b', '4 ÷ 9', '=')),
        Q(3, '3 pancakes are shared equally between 8 children.\nWhat fraction of a pancake does each child get?', P(None, None, ANS)),
        Q(4, 'Write < or > to make each statement correct.', P('a', '1/3 ☐ 1/8', ANS), P('b', '1/10 ☐ 1/6', ANS)),
        Q(5, 'A chocolate bar has 10 equal pieces. Nhi eats 3 pieces and her brother eats 4 pieces.', P('a', 'What fraction of the bar does Nhi eat?', ANS), P('b', 'What fraction of the bar is left?', ANS)),
        H(6, 'Four friends share 3 pies equally. The pies are all the same size.\nDuc says, “Each friend gets 3/4 of a pie.” Khoa says, “Each friend gets 4/3 of a pie.”\nWho is correct? Explain how you know.',
          P(None, None, None, 2, lines=3))),
    sec('B', 'Fractions as operators', '4Nf.02',
        Q(7, 'Work out.', P('a', '1/2 of 26', '='), P('b', '1/3 of 27', '='), P('c', '1/4 of 28', '='), P('d', '1/10 of 60', '=')),
        Q(8, 'Work out. Show your working.', P('a', '2/3 of 18', '=', 1, lines=1), P('b', '3/4 of 24', '=', 1, lines=1), P('c', '5/6 of 30', '=', 1, lines=1)),
        Q(9, 'A rope is 40 m long. Minh cuts off 3/8 of the rope.\nHow long is the piece he cuts off?', P(None, None, ANS, 1, lines=1, unit='m')),
        Q(10, 'A jug holds 600 ml of juice. Lan drinks 1/3 of the juice.\nHow much juice is left in the jug? Show your working.', P(None, None, ANS, 2, lines=2, unit='ml')),
        H(11, 'Hung has 48 marbles. He gives 1/6 of them to Bao and 1/4 of them to Chi.\nHow many marbles does Hung have left? Show your working.', P(None, None, ANS, 2, lines=3, unit='marbles'))),
])
k7 = {'1': {'a': K('2/5'), 'b': K('3/5')},
      '2': {'a': K('1/6'), 'b': K('4/9')},
      '3': {'': K('3/8', '3 ÷ 8')},
      '4': {'a': K('1/3 > 1/8', 'fewer equal parts, so each part is bigger'), 'b': K('1/10 < 1/6')},
      '5': {'a': K('3/10'), 'b': K('3/10', '10 − 3 − 4 = 3 pieces left')},
      '6': {'': K('Duc', '1 mark for Duc. 1 mark for a reason, e.g. 3 ÷ 4 = 3/4, or there are fewer pies than friends so each friend gets less than one whole pie')},
      '7': {'a': K('13'), 'b': K('9'), 'c': K('7'), 'd': K('6')},
      '8': {'a': K('12', '18 ÷ 3 = 6, 6 × 2'), 'b': K('18', '24 ÷ 4 = 6, 6 × 3'), 'c': K('25', '30 ÷ 6 = 5, 5 × 5')},
      '9': {'': K('15', '40 ÷ 8 = 5, 5 × 3')},
      '10': {'': K('400', '600 ÷ 3 = 200 ml drunk; 600 − 200 = 400 ml. 1 mark for 200; 1 mark for 400')},
      '11': {'': K('28', '48 ÷ 6 = 8 and 48 ÷ 4 = 12; 48 − 8 − 12 = 28. 1 mark for 8 and 12; 1 mark for 28')}}

# ---------------- Unit 8 Angles ----------------
ABC = {'A': 30, 'B': 90, 'C': 60}; assert sum(ABC.values()) == 180 and sorted(ABC, key=ABC.get) == ['A', 'C', 'B'] and min(ABC, key=ABC.get) == 'A'
assert 90 - 28 == 62 and 9 * 30 % 360 in (90, 270) and all(h * 30 not in (90, 270) for h in (1, 6, 11)) and 34 + 47 == 81 < 90
kind = lambda d: 'acute' if d < 90 else 'right' if d == 90 else 'obtuse'
assert [kind(d) for d in (38, 152, 90, 95)] == ['acute', 'obtuse', 'right', 'obtuse']
QUAD = [[0, 0], [5, 0], [3, 3], [0, 3]]
def corner(i):
    p, a, b = QUAD[i], QUAD[i - 1], QUAD[(i + 1) % 4]
    return round(math.degrees(math.acos(((a[0] - p[0]) * (b[0] - p[0]) + (a[1] - p[1]) * (b[1] - p[1])) / (math.dist(a, p) * math.dist(b, p)))), 1)
assert [kind(corner(i)) for i in range(4)] == ['right', 'acute', 'obtuse', 'right'] and corner(1) == 56.3 and corner(2) == 123.7
assert 179 / 2 < 90 and 360 // 4 == 90 and 360 // 2 == 180 and 90 // 2 == 45 and 4 * 30 == 120
assert min((50, 90, 130, 20), key=lambda e: abs(e - 50)) == 50 and min((50, 95, 140, 175), key=lambda e: abs(e - 140)) == 140 and (90 + 180) / 2 == 135 and min((130, 100, 170), key=lambda e: abs(e - 135)) == 130
u8 = paper(8, 'Angles', [
    sec('A', 'Comparing angles', '4Gg.03',
        Q(1, 'Write the missing number or word.', P('a', 'A three-quarter turn is the same as ☐ right angles.', BOX), P('b', 'Two right angles make a ☐ turn.', BOX)),
        Q(2, 'Here are three angles on a straight line. Angle B is a right angle.', P('a', 'Which is the smallest angle?', 'Angle'), P('b', 'Write the three angles in order of size. Start with the smallest.', ANS),
          fig={'kind': 'anglept', 'line': True, 'angles': list(ABC.values()), 'labels': list(ABC)}),
        Q(3, 'Two angles fit together to make a right angle. One angle is 28°.\nWhat is the size of the other angle?', P(None, None, ANS, 1, unit='°')),
        Q(4, 'At which time do the hands of a clock make a right angle?', P(ring=['1 o’clock', '6 o’clock', '9 o’clock', '11 o’clock'], m=1)),
        H(5, 'An angle of 34° and an angle of 47° are put together to make one new angle.\nIs the new angle bigger or smaller than a right angle? Show how you know.', P(None, None, None, 2, lines=3))),
    sec('B', 'Acute and obtuse angles', '4Gg.04',
        Q(6, 'Write acute, right or obtuse for each angle.', P('a', '38°', ANS), P('b', '152°', ANS), P('c', '90°', ANS), P('d', '95°', ANS)),
        Q(7, 'Here is a quadrilateral. Its corners are labelled A, B, C and D.', P('a', 'At which corner is the angle acute?', 'Corner'), P('b', 'At which corner is the angle obtuse?', 'Corner'),
          P('c', 'How many right angles does the shape have?', ANS), fig={'kind': 'shape', 'pts': QUAD, 'v': ['A', 'B', 'C', 'D'], 'right': [0, 3]}),
        Q(8, 'Put a tick in the correct box for each statement.', P(tf=['An acute angle is smaller than a right angle.', 'An obtuse angle is smaller than 90°.',
          'All the angles of a square are right angles.', 'A triangle can have two obtuse angles.'], m=2)),
        H(9, 'An obtuse angle is cut into two equal angles.\nDung says, “Each new angle must be acute.”\nIs Dung correct? Explain how you know.', P(None, None, None, 2, lines=3))),
    sec('C', 'Estimating angles', '4Gg.05',
        Q(10, 'Estimate the size of each angle.', P('a', 'Which is the best estimate for this angle?', None, 1, fig={'kind': 'anglept', 'angles': [50], 'labels': ['?']}, ring=['20°', '50°', '90°', '130°']),
          P('b', 'Which is the best estimate for this angle?', None, 1, fig={'kind': 'anglept', 'angles': [140], 'labels': ['?']}, ring=['50°', '95°', '140°', '175°'])),
        Q(11, 'Write the size of each turn in degrees.', P('a', 'a quarter turn', ANS, unit='°'), P('b', 'a half turn', ANS, unit='°'), P('c', 'half of a right angle', ANS, unit='°')),
        Q(12, 'The clock shows 4 o’clock. The turn from one number to the next number on a clock is 30°.\nWhat is the size of the smaller angle between the two hands?', P(None, None, ANS, 1, unit='°'),
          fig={'kind': 'clock', 'h': 4, 'm': 0}),
        H(13, 'An angle is halfway between a right angle and a straight line.\nSara estimates 130°. Phong estimates 100°. Tu estimates 170°.\nWhose estimate is the best? Explain how you know.', P(None, None, None, 2, lines=3))),
])
k8 = {'1': {'a': K('3'), 'b': K('half')},
      '2': {'a': K('A'), 'b': K('A, C, B')},
      '3': {'': K('62', '90 − 28')},
      '4': {'': K('Ringed: 9 o’clock')},
      '5': {'': K('Smaller', '34 + 47 = 81, and 81° is less than 90°. 1 mark for 81; 1 mark for comparing with 90° and saying smaller')},
      '6': {'a': K('acute'), 'b': K('obtuse'), 'c': K('right'), 'd': K('obtuse')},
      '7': {'a': K('B'), 'b': K('C'), 'c': K('2', 'at corners A and D')},
      '8': {'': K('True, False, True, False', TF2)},
      '9': {'': K('Yes', '1 mark: an obtuse angle is less than 180° (a straight line). 1 mark: half of it is less than 90°, so each new angle is acute. Accept 1 mark for one correct example, e.g. half of 120° is 60°')},
      '10': {'a': K('Ringed: 50°', 'a bit more than half a right angle'), 'b': K('Ringed: 140°', 'about halfway between a right angle and a straight line')},
      '11': {'a': K('90'), 'b': K('180'), 'c': K('45')},
      '12': {'': K('120', '4 × 30')},
      '13': {'': K('Sara', '1 mark for Sara. 1 mark for a reason: a right angle is 90° and a straight line is 180°; halfway between them is 135°, and 130° is the closest')}}

# ---------------- Unit 9 Comparing, Rounding and Dividing ----------------
assert [rnd(3748, t) for t in (10, 100, 1000)] == [3750, 3700, 4000] and [rnd(6251, t) for t in (10, 100, 1000)] == [6250, 6300, 6000]
assert 5309 < 5390 and 8120 > 8102 and sorted([4605, 4560, 4065, 4650]) == [4065, 4560, 4605, 4650]
R5 = [4499, 4500, 5099, 5499, 5500]; assert [n for n in R5 if rnd(n, 1000) == 5000] == [4500, 5099, 5499]
assert [n for n in range(6000, 7000) if rnd(n, 100) == 6500][::len(range(6450, 6550)) - 1] == [6450, 6549] and rnd(3482, 100) == 3500
assert 52 // 4 == 13 and 84 // 6 == 14 and 96 // 8 == 12 and 75 // 3 == 25 and not any((52 % 4, 84 % 6, 96 % 8, 75 % 3))
assert divmod(29, 4) == (7, 1) and divmod(47, 5) == (9, 2) and divmod(68, 9) == (7, 5) and divmod(67, 8) == (8, 3)
DIVS = [(36, 4), (45, 5), (50, 6), (63, 7)]; assert [d for d in DIVS if d[0] % d[1]] == [(50, 6)]
assert -(-30 // 4) == 8 and 8 * 4 - 30 == 2
u9 = paper(9, 'Comparing, Rounding and Dividing', [
    sec('A', 'Rounding, ordering and comparing whole numbers', '4Np.02',
        Q(1, 'Complete the table.', P(None, None, None, 3, table={'head': ['Number', 'To the nearest 10', 'To the nearest 100', 'To the nearest 1000'], 'rows': [['3748', '', '', ''], ['6251', '', '', '']]})),
        Q(2, 'Write < or > to make each statement correct.', P('a', '5309 ☐ 5390', ANS), P('b', '8120 ☐ 8102', ANS)),
        Q(3, 'Write these numbers in order of size. Start with the smallest.\n4605     4560     4065     4650', P(None, None, ANS)),
        Q(4, 'Which of these numbers round to 5000 when they are rounded to the nearest 1000?', P(ring=[str(n) for n in R5], ringAll=True, m=2)),
        Q(5, 'The number of people at a football match is 6500 when it is rounded to the nearest 100.', P('a', 'Write the smallest possible number of people.', ANS),
          P('b', 'Write the largest possible number of people.', ANS)),
        H(6, 'Thuy rounds 3482 to the nearest 100. She writes 3400.\nExplain the mistake Thuy has made. Write the correct answer.', P(None, None, 'Correct answer:', 2, lines=3))),
    sec('B', 'Division of 2-digit numbers', '4Nc.05',
        Q(7, 'Work out.', P('a', '52 ÷ 4', '='), P('b', '84 ÷ 6', '='), P('c', '96 ÷ 8', '='), P('d', '75 ÷ 3', '=')),
        Q(8, 'Work out. Write each answer with a remainder.', P('a', '29 ÷ 4', '='), P('b', '47 ÷ 5', '='), P('c', '68 ÷ 9', '=')),
        Q(9, 'Lan puts 67 pencils into pots. She puts 8 pencils in each pot.', P('a', 'How many full pots does Lan make?', ANS), P('b', 'How many pencils are left over?', ANS)),
        Q(10, 'Which of these divisions has a remainder?', P(ring=[f'{a} ÷ {b}' for a, b in DIVS], m=1)),
        H(11, 'Cupcakes are sold in boxes of 4. Mrs Lan needs 30 cupcakes for a party.\nHow many boxes must she buy? How many cupcakes will she have left over? Show your working.',
          P(None, None, ['Number of boxes:', 'Cupcakes left over:'], 2, lines=3))),
])
k9 = {'1': {'': K('3748: 3750, 3700, 4000. 6251: 6250, 6300, 6000', '3 marks for all six; 2 marks for four or five correct; 1 mark for two or three correct')},
      '2': {'a': K('5309 < 5390'), 'b': K('8120 > 8102')},
      '3': {'': K('4065, 4560, 4605, 4650')},
      '4': {'': K('Ringed: 4500, 5099 and 5499', '2 marks for all three and no others; 1 mark for two correct with no wrong rings, or three correct with one wrong ring')},
      '5': {'a': K('6450'), 'b': K('6549')},
      '6': {'': K('3500', '1 mark for the reason: the tens digit is 8 (5 or more), so she must round up, not down. 1 mark for 3500')},
      '7': {'a': K('13'), 'b': K('14'), 'c': K('12'), 'd': K('25')},
      '8': {'a': K('7 r 1'), 'b': K('9 r 2'), 'c': K('7 r 5')},
      '9': {'a': K('8', '8 × 8 = 64'), 'b': K('3', '67 − 64')},
      '10': {'': K('Ringed: 50 ÷ 6', '50 ÷ 6 = 8 r 2')},
      '11': {'': K('8 boxes, 2 cupcakes left over', '30 ÷ 4 = 7 r 2, so 7 boxes are not enough. 8 × 4 = 32 and 32 − 30 = 2. 1 mark for 8 boxes; 1 mark for 2 left over')}}

PAPERS = [(u1, k1), (u2, k2), (u3, k3), (u4, k4), (u5, k5), (u6, k6), (u7, k7), (u8, k8), (u9, k9)]
for p, k in PAPERS:   # tests/e2e_eou.py E3: a key answer longer than 6 characters must not be readable on the paper itself
    text = ' '.join(x for s in p['sections'] for q in s['qs'] for x in [q['q']] + [y for part in q['parts'] for y in [part.get('q') or ''] + part.get('ring', []) + part.get('tf', [])])
    for d in k.values():
        for e in d.values(): assert len(e['a']) <= 6 or e['a'] not in text, (p['unit'], e['a'])
write(PAPERS, marks=(20, 30), questions=(10, 14))
