#!/usr/bin/env python3
"""End of Unit Test papers: Cambridge Primary Maths Stage 6, Units 1-9 (Camday originals, see BRIEF.md + BRIEF-primary.md).
Writes web/content/eou/stage16-unit0N.json and .key.json. Every computable answer is asserted next to its unit."""
import itertools, json, math
from decimal import Decimal as D, ROUND_HALF_UP
from fractions import Fraction as Fr
from statistics import mean, median, multimode
from eoulib import P, Q, H, write


def K(a, note=None): return {'a': a, 'note': note} if note else {'a': a}


def paper(n, title, sections): return {'unit': f'stage16-unit{n:02d}', 'title': title, 'minutes': 40, 'calculator': False, 'sections': sections}


def sec(k, title, code, *qs): return {'k': k, 'title': title, 'code': code, 'qs': list(qs)}


def rnd(x, dp): return D(x).quantize(D(1).scaleb(-dp), rounding=ROUND_HALF_UP)   # school rounding, half up


def rng(v): return max(v) - min(v)


def hm(t): h, m = t.split(':'); return int(h) * 60 + int(m)   # '13:10' -> minutes after midnight


def clock(mins): return f'{mins // 60:02d}:{mins % 60:02d}'


def lcm(a, b): return a * b // math.gcd(a, b)


def factors(n): return [k for k in range(1, n + 1) if n % k == 0]


def prime(n): return n > 1 and all(n % k for k in range(2, n))


def neg(x): return str(x).replace('-', '−')


def noleak(p, k):   # tests/e2e_eou.py E3: an answer longer than 6 characters must not be printed on the paper
    text = json.dumps(p, ensure_ascii=False)
    assert '  ' not in text, (p['unit'], 'two spaces in a row print as one: use SEP or a new line')
    for n, d in k.items():
        for part in d.values(): assert len(part['a']) <= 6 or part['a'] not in text, (p['unit'], n, part['a'])
    return p, k


SEP = '\u2003\u2003'   # HTML collapses runs of ordinary spaces, so lists of numbers are set apart with em spaces
TF2 = '2 marks for all four; 1 mark for three correct'
ANS, BOX = 'Answer:', '☐ ='

# ---------------- Unit 1 The Number System ----------------
assert D('27.648') == 20 + 7 + D('0.6') + D('0.04') + D('0.008')
assert 9 + D('0.5') + D('0.02') + D('0.007') == D('9.527') and D('3.086') - 3 - D('0.006') == D('0.08') and 70 + D('0.4') + D('0.003') == D('70.403')
assert D('3.72') * 10 == D('37.2') and D('0.064') * 100 == D('6.4') and D(81) / 1000 == D('0.081') and D('15.9') / 100 == D('0.159')
assert D(520) / D('0.52') == 1000 and D('0.306') * 100 == D('30.6')
ORD1 = ['6.07', '6.7', '6.077', '6.007']
assert sorted(ORD1, key=D) == ['6.007', '6.07', '6.077', '6.7']
assert D(245) / 100 == D('2.45') and D('2.45') * 1000 / 1000 == D('2.45')
assert D('5.408') * 100 == D('540.8') and 5 < D('5.408') < 6 and 8 == 2 * 4
assert [rnd(x, 0) for x in ('7.4', '23.51', '49.5')] == [7, 24, 50]
assert [str(rnd(x, 1)) for x in ('5.27', '12.64', '2.96', '30.05')] == ['5.3', '12.6', '3.0', '30.1']
RING8 = ['7.46', '7.5', '8.09', '8.49', '8.5']
assert [x for x in RING8 if rnd(x, 0) == 8] == ['7.5', '8.09', '8.49']
assert sum(rnd(x, 0) for x in ('5.8', '3.2', '7.6')) == 17 == 6 + 3 + 8 and rnd('19.7', 0) - rnd('6.35', 0) == 14
assert [str(rnd('4.35', 1)) == '4.4', str(rnd('9.96', 1)) == '10.0', rnd('15.49', 0) == 16, str(rnd('0.04', 1)) == '0.1'] == [True, True, False, False]
SWIM = {'An': '31.46', 'Bella': '30.95', 'Chi': '31.52', 'Dev': '31.07'}
assert {n: str(rnd(t, 1)) for n, t in SWIM.items()} == {'An': '31.5', 'Bella': '31.0', 'Chi': '31.5', 'Dev': '31.1'} and rnd(SWIM['Bella'], 0) == 31
CARDS1 = [f'{a}.{b}{c}' for a, b, c in itertools.permutations('368')]
assert sorted(x for x in CARDS1 if rnd(x, 0) == 4) == ['3.68', '3.86'] and [x for x in CARDS1 if str(rnd(x, 1)) == '8.4'] == ['8.36'] and str(rnd('6.38', 1)) == '6.4'
u1 = paper(1, 'The Number System', [
    sec('A', 'Place value', '6Np.01',
        Q(1, 'Here is a number.\n27.648', P('a', 'Write the value of the digit 4.', ANS), P('b', 'Write the value of the digit 8.', ANS), P('c', 'Which digit is in the tenths place?', ANS)),
        Q(2, 'Write the missing number.', P('a', '9 + 0.5 + 0.02 + 0.007 = ☐', BOX), P('b', '3.086 = 3 + ☐ + 0.006', BOX), P('c', '70 + 0.4 + 0.003 = ☐', BOX)),
        Q(3, 'Work out.', P('a', '3.72 × 10', '='), P('b', '0.064 × 100', '='), P('c', '81 ÷ 1000', '='), P('d', '15.9 ÷ 100', '=')),
        Q(4, 'Write the missing number in each box.', P('a', '0.52 × ☐ = 520', BOX), P('b', '☐ ÷ 100 = 0.306', BOX)),
        Q(5, 'Write these numbers in order of size. Start with the smallest.\n' + SEP.join(ORD1), P(None, None, ANS, 1)),
        Q(6, 'A box holds 100 identical nails. The nails have a total mass of 245 g.',
          P('a', 'Work out the mass of one nail.', ANS, unit='g'), P('b', 'Work out the mass of 1000 of these nails. Give your answer in kilograms.', ANS, unit='kg')),
        H(7, 'Sam writes a number with three decimal places.\nThe number is between 5 and 6.\nThe tenths digit is 4.\nThe hundredths digit is 0.\nThe thousandths digit is double the tenths digit.',
          P('a', 'Write Sam’s number.', ANS), P('b', 'Sam multiplies the number by 100. Write the answer.', ANS), P('c', 'Write the value of the digit 8 in your answer to part (b).', ANS))),
    sec('B', 'Rounding decimal numbers', '6Np.02',
        Q(8, 'Round each number to the nearest whole number.', P('a', '7.4', ANS), P('b', '23.51', ANS), P('c', '49.5', ANS)),
        Q(9, 'Round each number to the nearest tenth.', P('a', '5.27', ANS), P('b', '12.64', ANS), P('c', '2.96', ANS), P('d', '30.05', ANS)),
        Q(10, 'Which of these numbers round to 8 to the nearest whole number?', P(ring=RING8, ringAll=True, m=2)),
        Q(11, 'Estimate the answer to each calculation. Round each number to the nearest whole number first.',
          P('a', '5.8 + 3.2 + 7.6', ANS, 1, lines=1), P('b', '19.7 − 6.35', ANS, 1, lines=1)),
        Q(12, 'Put a tick in the correct box for each statement.', P(tf=['4.35 rounded to the nearest tenth is 4.4', '9.96 rounded to the nearest tenth is 10.0',
                                                                    '15.49 rounded to the nearest whole number is 16', '0.04 rounded to the nearest tenth is 0.1'], m=2)),
        Q(13, 'The table shows the times of four swimmers in a race.',
          P('a', 'Round An’s time to the nearest tenth of a second.', ANS, unit='seconds'),
          P('b', 'Two swimmers have the same time when the times are rounded to the nearest tenth of a second. Write their names.', ANS),
          P('c', 'Round Bella’s time to the nearest whole second.', ANS, unit='seconds'),
          table={'head': ['Swimmer'] + list(SWIM), 'rows': [['Time (seconds)'] + list(SWIM.values())]}),
        H(14, 'Kim has three digit cards: 3, 6 and 8.\nKim uses all three cards to make a number with two decimal places.\n☐.☐☐',
          P('a', 'Write the two numbers Kim can make that round to 4 to the nearest whole number.', ANS),
          P('b', 'One of the numbers Kim can make rounds to 8.4 to the nearest tenth. Write this number.', ANS),
          P('c', 'Kim says, “6.38 rounds to 6.3 to the nearest tenth.” Explain why Kim is wrong.', None, 1, lines=2))),
])
k1 = {'1': {'a': K('0.04', 'accept 4 hundredths or 4/100'), 'b': K('0.008', 'accept 8 thousandths or 8/1000'), 'c': K('6')},
      '2': {'a': K('9.527'), 'b': K('0.08'), 'c': K('70.403')},
      '3': {'a': K('37.2'), 'b': K('6.4'), 'c': K('0.081'), 'd': K('0.159')},
      '4': {'a': K('1000'), 'b': K('30.6')},
      '5': {'': K(', '.join(sorted(ORD1, key=D)))},
      '6': {'a': K('2.45', '245 ÷ 100'), 'b': K('2.45', '2.45 × 1000 = 2450 g = 2.45 kg; follow through from part (a)')},
      '7': {'a': K('5.408'), 'b': K('540.8', 'follow through from part (a)'), 'c': K('0.8', 'accept 8 tenths; follow through from part (b)')},
      '8': {'a': K('7'), 'b': K('24'), 'c': K('50')},
      '9': {'a': K('5.3'), 'b': K('12.6'), 'c': K('3.0', 'accept 3'), 'd': K('30.1')},
      '10': {'': K('Ringed: 7.5, 8.09 and 8.49', '2 marks for all three and no others; 1 mark for two correct with no wrong rings, or three correct with one wrong ring')},
      '11': {'a': K('17', '6 + 3 + 8'), 'b': K('14', '20 − 6')},
      '12': {'': K('True, True, False, False', TF2 + '. 15.49 rounds to 15; 0.04 rounds to 0.0')},
      '13': {'a': K('31.5'), 'b': K('An and Chi', 'both round to 31.5'), 'c': K('31')},
      '14': {'a': K('3.68 and 3.86', 'both needed'), 'b': K('8.36'), 'c': K('The hundredths digit is 8, so the tenths digit rounds up: 6.38 rounds to 6.4', 'accept “6.38 is nearer to 6.4 than to 6.3”')}}

# ---------------- Unit 2 Numbers and Sequences ----------------
assert [D('3.1') + D('0.4') * k for k in (1, 2)] == [D('3.5'), D('3.9')] and [-1 - 4 * k for k in (1, 2)] == [-5, -9]
S2 = [9, 15, 21, 27]
assert all(b - a == 6 for a, b in zip(S2, S2[1:])) and [6 * n + 3 for n in range(1, 5)] == S2 and 6 * 20 + 3 == 123 and (63 - 3) // 6 == 10
assert [3 * n + 4 for n in (1, 2, 3, 10, 25)] == [7, 10, 13, 34, 79]
assert [6 - D('0.8') * k for k in range(1, 5)] == [D('5.2'), D('4.4'), D('3.6'), D('2.8')] and next(6 - D('0.8') * k for k in range(1, 20) if 6 - D('0.8') * k < 0) == D('-0.4')
assert [5 * n + 2 for n in (1, 2, 3, 10)] == [7, 12, 17, 52] and (90 - 2) % 5 and 5 * 17 + 2 == 87 and 5 * 18 + 2 == 92
assert [3**3, 8**2 - 2**3, 10**2 - 4**3] == [27, 56, 36]
LIST2 = [15, 23, 27, 36, 49, 51]
assert [n for n in LIST2 if math.isqrt(n)**2 == n] == [36, 49] and [n for n in LIST2 if round(n ** (1 / 3))**3 == n] == [27] and [n for n in LIST2 if prime(n)] == [23]
assert [n for n in range(31, 45) if prime(n)] == [31, 37, 41, 43]
assert prime(2) and not any(prime(n) for n in range(4, 200, 2)) and not prime(1) and 1 == 1**2 == 1**3 and math.isqrt(1 + 4)**2 != 5
assert max(n**3 for n in range(1, 9) if n**3 <= 60) == 27 and 60 - 27 == 33 and max(n**2 for n in range(1, 9) if n**2 <= 33) == 25 and 33 - 25 == 8
assert factors(28) == [1, 2, 4, 7, 14, 28] and factors(42) == [1, 2, 3, 6, 7, 14, 21, 42] and math.gcd(28, 42) == 14
assert [8 * k for k in range(1, 6)] == [8, 16, 24, 32, 40] and lcm(8, 12) == 24
RING35 = [15, 25, 35, 45, 60]
assert [n for n in RING35 if n % 15 == 0] == [15, 45, 60]
assert math.gcd(36, 54) == 18 and 54 // 18 == 3
assert [n for n in range(1, 100) if n % 6 == 0 and n % 9 == 0] == [18, 36, 54, 72, 90] and [n for n in (18, 36, 54, 72, 90) if n % 8 == 0] == [72]
u2 = paper(2, 'Numbers and Sequences', [
    sec('A', 'Counting and sequences', '6Ns.01',
        Q(1, 'Write the next two numbers in each sequence.', P('a', '1.9, 2.3, 2.7, 3.1, …', ANS), P('b', '11, 7, 3, −1, …', ANS)),
        Q(2, 'Here is a sequence.\n9, 15, 21, 27, …', P('a', 'Write the term-to-term rule.', 'Rule:'),
          P('b', 'The position-to-term rule is “multiply the position by 6, then add 3”. Use this rule to find the 20th term.', ANS), P('c', 'Which position has the term 63?', ANS)),
        Q(3, 'The rule for a sequence is\nterm = 3 × position + 4\nComplete the table.', P(table={'head': ['Position', '1', '2', '3', '10', '25'], 'rows': [['Term', '7', '', '', '', '']]}, m=2)),
        Q(4, 'Hoa starts at 6 and counts back in steps of 0.8.', P('a', 'Write the next four numbers Hoa says.', ANS), P('b', 'Write the first negative number Hoa says.', ANS)),
        H(5, 'Mai makes bracelets in a pattern.\nBracelet 1 has 7 beads. Bracelet 2 has 12 beads. Bracelet 3 has 17 beads.\nThe pattern continues in the same way.',
          P('a', 'How many beads does bracelet 10 have?', ANS, 1, unit='beads'),
          P('b', 'Mai says, “One of my bracelets has exactly 90 beads.” Is Mai correct? Explain how you know.', None, 2, lines=3))),
    sec('B', 'Square, cube and prime numbers', '6Ns.02',
        Q(6, 'Work out.', P('a', '3³', '='), P('b', '8² − 2³', '='), P('c', '10² − 4³', '=')),
        Q(7, 'Here are six numbers.\n' + SEP.join(map(str, LIST2)) + '\nChoose numbers from the list.',
          P('a', 'Write the two square numbers.', ANS), P('b', 'Write the cube number.', ANS), P('c', 'Write the prime number.', ANS)),
        Q(8, 'Write all the prime numbers between 30 and 45.', P(None, None, ANS, 2)),
        Q(9, 'Put a tick in the correct box for each statement.', P(tf=['2 is the only even prime number.', '1 is a prime number.', '1 is a square number and a cube number.',
                                                                   'When you add two square numbers, the answer is always a square number.'], m=2)),
        H(10, 'Chi has 60 small cubes. Chi uses some of them to build the largest solid cube possible.',
          P('a', 'How many small cubes are in the solid cube?', ANS, 1),
          P('b', 'Chi lays the cubes that are left flat on the table to make the largest filled square possible. How many cubes are still not used? Show your working.', ANS, 2, lines=3))),
    sec('C', 'Common multiples and common factors', '6Ns.03',
        Q(11, 'Answer these questions about factors.', P('a', 'Write all the factors of 28.', ANS), P('b', 'Write all the factors of 42.', ANS), P('c', 'Write the highest common factor of 28 and 42.', ANS)),
        Q(12, 'Answer these questions about multiples.', P('a', 'Write the first five multiples of 8.', ANS), P('b', 'Write the lowest common multiple of 8 and 12.', ANS)),
        Q(13, 'Which of these numbers are common multiples of 3 and 5?', P(ring=[str(n) for n in RING35], ringAll=True, m=2)),
        Q(14, 'A baker has 36 cheese rolls and 54 plain rolls. The baker puts all the rolls into boxes. Every box has the same number of cheese rolls and the same number of plain rolls.',
          P('a', 'What is the greatest number of boxes the baker can fill?', ANS, 1, unit='boxes'), P('b', 'How many plain rolls are in each box?', ANS, 1)),
        H(15, 'Dung thinks of a number less than 100.\nThe number is a common multiple of 6 and 9.',
          P('a', 'Write all the numbers it could be.', ANS, 2), P('b', 'Dung’s number is also a multiple of 8. Write Dung’s number.', ANS, 1))),
])
k2 = {'1': {'a': K('3.5, 3.9', 'add 0.4 each time'), 'b': K('−5, −9', 'subtract 4 each time')},
      '2': {'a': K('Add 6 (each time)', 'accept “+ 6”'), 'b': K('123', '20 × 6 + 3'), 'c': K('10th', '63 − 3 = 60 and 60 ÷ 6 = 10; accept 10')},
      '3': {'': K('10, 13, 34, 79', '2 marks for all four; 1 mark for two or three correct')},
      '4': {'a': K('5.2, 4.4, 3.6, 2.8'), 'b': K('−0.4', '… 2.8, 2, 1.2, 0.4, −0.4')},
      '5': {'a': K('52', '5 × 10 + 2, or count on in 5s'), 'b': K('No', '1 mark for “No”. 1 mark for a reason, e.g. every number of beads ends in 2 or 7; or 87 and 92 are in the pattern, so 90 is jumped over; or 90 − 2 = 88 is not a multiple of 5')},
      '6': {'a': K('27'), 'b': K('56', '64 − 8'), 'c': K('36', '100 − 64')},
      '7': {'a': K('36 and 49', 'both needed'), 'b': K('27'), 'c': K('23', '15 = 3 × 5 and 51 = 3 × 17')},
      '8': {'': K('31, 37, 41, 43', '2 marks for all four and no others; 1 mark for three correct, or four correct with one extra number')},
      '9': {'': K('True, False, True, False', TF2 + '. For example 1 + 4 = 5, which is not a square number')},
      '10': {'a': K('27', '3 × 3 × 3 = 27; 4 × 4 × 4 = 64 is too many'), 'b': K('8', '1 mark for 60 − 27 = 33 or for 25 seen; 1 mark for 33 − 25 = 8')},
      '11': {'a': K('1, 2, 4, 7, 14, 28'), 'b': K('1, 2, 3, 6, 7, 14, 21, 42'), 'c': K('14')},
      '12': {'a': K('8, 16, 24, 32, 40'), 'b': K('24')},
      '13': {'': K('Ringed: 15, 45 and 60', '2 marks for all three and no others; 1 mark for two correct with no wrong rings, or three correct with one wrong ring')},
      '14': {'a': K('18', 'the highest common factor of 36 and 54'), 'b': K('3', '54 ÷ 18')},
      '15': {'a': K('18, 36, 54, 72, 90', '2 marks for all five and no others; 1 mark for three or four correct'), 'b': K('72')}}

# ---------------- Unit 3 Averages ----------------
AGES = [8, 11, 9, 11, 14, 10, 7]
assert multimode(AGES) == [11] and median(AGES) == 10 and rng(AGES) == 7
LEN3 = [6, 9, 4, 13, 8]; MASS3 = [24, 18, 30, 21, 27, 19]
assert sum(LEN3) == 40 and mean(LEN3) == 8 and sorted(MASS3)[2:4] == [21, 24] and median(MASS3) == 22.5
GOALS = dict(zip(range(5), [2, 5, 3, 1, 1])); GL = [g for g, n in GOALS.items() for _ in range(n)]
assert multimode(GL) == [1] and rng(GL) == 4
TEMP3 = [-3, 2, -1, 4, 3]
assert rng(TEMP3) == 7 and median(TEMP3) == 2
assert 6 * 8 == 48 and 48 - sum([5, 12, 9, 4, 11]) == 7
assert 5 * 12 == 60 and 60 + 24 == 84 and 84 / 6 == 14
BB = {'Kim': [12, 15, 11, 14, 13], 'Leo': [6, 22, 9, 20, 8]}
assert [mean(v) for v in BB.values()] == [13, 13] and [rng(v) for v in BB.values()] == [4, 16]
RUN3 = {'6A': ('18.2', '3.5'), '6B': ('17.6', '6.1')}
assert D(RUN3['6B'][0]) < D(RUN3['6A'][0]) and D(RUN3['6A'][1]) < D(RUN3['6B'][1])
PAGES = {'Ana': [12, 20, 15, 18, 15, 30, 16], 'Ben': [14, 17, 19, 16, 17, 21, 15]}
assert [median(v) for v in PAGES.values()] == [16, 17]
assert 152 - 23 == 129
SUN = {'Port': [6, 8, 5, 9], 'Hill': [2, 11, 10, 9]}
assert [mean(v) for v in SUN.values()] == [7, 8] and [rng(v) for v in SUN.values()] == [4, 9]
RACE = {'Hung': ['14.2', '14.5', '14.1', '14.4', '14.3'], 'Dan': ['13.6', '15.4', '13.9', '15.1', '14.0']}
RD = {n: [D(t) for t in v] for n, v in RACE.items()}
assert [sum(v) / 5 for v in RD.values()] == [D('14.3'), D('14.4')] and [rng(v) for v in RD.values()] == [D('0.4'), D('1.8')] and min(RD['Dan']) < min(RD['Hung'])
u3 = paper(3, 'Averages', [
    sec('A', 'Mode, median, mean and range', '6Ss.03',
        Q(1, 'Here are the ages, in years, of seven children in a chess club.\n' + ', '.join(map(str, AGES)), P('a', 'Find the mode.', ANS), P('b', 'Find the median.', ANS), P('c', 'Find the range.', ANS)),
        Q(2, 'Work out the mean of these five lengths. Show your working.\n' + ', '.join(f'{x} cm' for x in LEN3), P(None, None, ANS, 2, lines=2, unit='cm')),
        Q(3, 'Find the median of these six masses. Show your working.\n' + ', '.join(f'{x} kg' for x in MASS3), P(None, None, ANS, 2, lines=2, unit='kg')),
        Q(4, 'The dot plot shows the number of goals a team scored in each of its matches.', P('a', 'Write the mode.', ANS, unit='goals'), P('b', 'Find the range.', ANS, unit='goals'),
          fig={'kind': 'dotplot', 'labels': [str(g) for g in GOALS], 'counts': list(GOALS.values()), 'xlabel': 'Goals scored in a match'}),
        Q(5, 'The temperature at noon is recorded on five days.\n' + ', '.join(neg(t) + ' °C' for t in TEMP3), P('a', 'Find the range of the temperatures.', ANS, unit='degrees'), P('b', 'Find the median temperature.', ANS, unit='°C')),
        Q(6, 'The mean of six numbers is 8.', P('a', 'Work out the total of the six numbers.', ANS), P('b', 'Five of the numbers are 5, 12, 9, 4 and 11. Find the sixth number.', ANS)),
        H(7, 'Five friends collect stickers. The mean number of stickers they have is 12.\nTuan joins the group. Tuan has 24 stickers.\nWork out the mean number of stickers for the six friends. Show your working.', P(None, None, ANS, 3, lines=3, unit='stickers'))),
    sec('B', 'Comparing two sets of data', '6Ss.04',
        Q(8, 'The table shows the points two basketball players scored in five games.',
          P('a', 'Work out the mean number of points for each player.', ['Kim:', 'Leo:'], 2, lines=2), P('b', 'Work out the range for each player.', ['Kim:', 'Leo:'], 1),
          P('c', 'Which player is more consistent? Give a reason.', None, 1, lines=2),
          table={'head': ['Game', '1', '2', '3', '4', '5'], 'rows': [[n] + [str(x) for x in v] for n, v in BB.items()]}),
        Q(9, 'Two classes run 100 m. The table shows the mean and the range of their times.\nPut a tick in the correct box for each statement.',
          P(tf=['On average, Class 6B was faster.', 'Class 6A has the larger range.', 'The times in Class 6A are closer together.', 'Class 6A has the lower mean time.'], m=2),
          table={'head': ['Class', 'Mean time (seconds)', 'Range (seconds)'], 'rows': [[c, m, r] for c, (m, r) in RUN3.items()]}),
        Q(10, 'Each child in a class writes the name of a favourite fruit on a card. Which of these can be found for the names on the cards?', P(ring=['mean', 'median', 'mode', 'range'], m=1)),
        Q(11, 'Ana and Ben write down how many pages they read each day for a week.\n' + '\n'.join(f'{n}: ' + ', '.join(map(str, v)) for n, v in PAGES.items()),
          P('a', 'Find the median for each child.', ['Ana:', 'Ben:'], 2, lines=2), P('b', 'Who usually reads more pages in a day? Use the medians to give a reason.', None, 1, lines=2)),
        Q(12, 'The tallest child in Class A is 152 cm tall. The range of the heights in Class A is 23 cm.\nWork out the height of the shortest child.', P(None, None, ANS, 1, unit='cm')),
        Q(13, 'The table shows the hours of sunshine in two towns on four days.',
          P('a', 'Complete this table.', None, 2, table={'head': ['Town', 'Mean (hours)', 'Range (hours)'], 'rows': [[t, '', ''] for t in SUN]}),
          P('b', 'Which town had more sunshine on average?', ANS, 1),
          table={'head': ['Town', 'Mon', 'Tue', 'Wed', 'Thu'], 'rows': [[t] + [str(x) for x in v] for t, v in SUN.items()]}),
        H(14, 'A coach must choose one runner for a 100 m race. The table shows the times, in seconds, of two runners in their last five races.\nHung’s mean time is 14.3 seconds. Dan’s mean time is 14.4 seconds.',
          P('a', 'Work out the range of each runner’s times.', ['Hung:', 'Dan:'], 1), P('b', 'Give one reason to choose Hung and one reason to choose Dan.', None, 2, lines=3),
          table={'head': ['Race', '1', '2', '3', '4', '5'], 'rows': [[n] + v for n, v in RACE.items()]})),
])
k3 = {'1': {'a': K('11'), 'b': K('10', '7, 8, 9, 10, 11, 11, 14'), 'c': K('7', '14 − 7')},
      '2': {'': K('8', '1 mark for the total 40; 1 mark for 40 ÷ 5 = 8')},
      '3': {'': K('22.5', '1 mark for ordering and finding the middle pair 21 and 24; 1 mark for 22.5')},
      '4': {'a': K('1'), 'b': K('4', '4 − 0')},
      '5': {'a': K('7', '4 − (−3)'), 'b': K('2', '−3, −1, 2, 3, 4')},
      '6': {'a': K('48', '6 × 8'), 'b': K('7', '48 − 41')},
      '7': {'': K('14', '1 mark for 5 × 12 = 60; 1 mark for 60 + 24 = 84; 1 mark for 84 ÷ 6 = 14')},
      '8': {'a': K('Kim 13, Leo 13', '1 mark each (totals 65 and 65)'), 'b': K('Kim 4, Leo 16', 'both needed'), 'c': K('Kim, because Kim’s range is smaller', 'accept “Kim’s scores are closer together”')},
      '9': {'': K('True, False, True, False', TF2)},
      '10': {'': K('Ringed: mode', 'the data is words, not numbers, so only the most common name can be found')},
      '11': {'a': K('Ana 16, Ben 17', '1 mark each'), 'b': K('Ben, because his median is higher (17 is more than 16)')},
      '12': {'': K('129', '152 − 23')},
      '13': {'a': K('Port: mean 7, range 4. Hill: mean 8, range 9', '2 marks for all four; 1 mark for two or three correct'), 'b': K('Hill', 'the higher mean')},
      '14': {'a': K('Hung 0.4, Dan 1.8', 'seconds; both needed'),
             'b': K('Hung: lower mean time, or smaller range so more consistent. Dan: has run the fastest time (13.6 seconds)', '1 mark for each reason')}}

# ---------------- Unit 4 Addition and Subtraction (1) ----------------
assert [-7 + 3, 6 - 14, -4 - 5, -8 + 15] == [-4, -8, -9, 7] and 2 - (-6) == 8 and -3 + 7 == 4
CITY = {'Harbin': -16, 'Sapa': -2, 'Tokyo': 5, 'Hue': 18}
assert CITY['Tokyo'] - CITY['Harbin'] == 21 and CITY['Sapa'] + 9 == 7 and CITY['Sapa'] - CITY['Harbin'] == 14
assert 5746 + 2885 == 8631 and 30000 - 12475 == 17525
ORD4 = [3, -8, 0, -11, -2]
assert sorted(ORD4) == [-11, -8, -2, 0, 3]
assert -5 + 12 == 7 and 7 - 9 == -2 and -9 + 4 == -5 and -9 + 4 - 7 + 14 == 2
assert [45 - 19, 28 + 14, 63 // 7, 9 * 6] == [26, 42, 9, 54] and 3 * 7 + 5 == 26 and 4 * 9 - 6 == 30
assert [8 + 15, 5 * 8, 3 * 8 - 4] == [23, 40, 20] and [4 * n + 3 for n in (1, 4, 7, 10)] == [7, 19, 31, 43]
assert 11 + (11 + 4) == 26 and 2 * 11 + 4 == 26
assert [True, True, 2 * 5 == 25, 5 - 3 == 3 - 5] == [True, True, False, False]
assert 25 - 16 == 9 and 16 - 9 == 7 and 9 + 9 + 7 == 25
u4 = paper(4, 'Addition and Subtraction (1)', [
    sec('A', 'Positive and negative integers', '6Ni.01',
        Q(1, 'Work out. You can use the number line to help you.', P('a', '−7 + 3', '='), P('b', '6 − 14', '='), P('c', '−4 − 5', '='), P('d', '−8 + 15', '='),
          fig={'kind': 'numline', 'min': -10, 'max': 10, 'step': 1}),
        Q(2, 'Write the missing number.', P('a', '−6 + ☐ = 2', BOX), P('b', '☐ − 7 = −3', BOX)),
        Q(3, 'The table shows the temperature in four cities at midnight.',
          P('a', 'How many degrees colder is Harbin than Tokyo?', ANS, unit='degrees'), P('b', 'The temperature in Sapa rises by 9 degrees. Write the new temperature.', ANS, unit='°C'),
          P('c', 'Find the difference between the temperatures in Harbin and Sapa.', ANS, unit='degrees'),
          table={'head': ['City'] + list(CITY), 'rows': [['Temperature (°C)'] + [neg(v) for v in CITY.values()]]}),
        Q(4, 'Work out. Show your working.', P('a', '5746 + 2885', '=', 1, lines=2), P('b', '30 000 − 12 475', '=', 1, lines=2)),
        Q(5, 'Write these numbers in order. Start with the smallest.\n' + SEP.join(neg(x) for x in ORD4), P(None, None, ANS, 1)),
        Q(6, 'Quan plays a quiz game. Quan’s score is −5 points. Quan wins 12 points and then loses 9 points.\nWork out Quan’s score now. Show your working.', P(None, None, ANS, 2, lines=2, unit='points')),
        H(7, 'Thu says, “−9 + 4 = −13, because 9 + 4 = 13.”',
          P('a', 'Explain the mistake Thu has made.', None, 1, lines=2), P('b', 'Write the correct answer to −9 + 4.', ANS), P('c', 'Start at −9. Add 4, then subtract 7. What number must be added now to reach 2?', ANS, 1, lines=1))),
    sec('B', 'Using letters to represent numbers', '6Ae.01',
        Q(8, 'Find the value of each letter.', P('a', 'a + 19 = 45', 'a ='), P('b', 'b − 14 = 28', 'b ='), P('c', '7c = 63', 'c ='), P('d', 'd ÷ 6 = 9', 'd =')),
        Q(9, 'Find the value of n. Show your working.', P('a', '3n + 5 = 26', 'n =', 1, lines=2), P('b', '4n − 6 = 30', 'n =', 1, lines=2)),
        Q(10, 'When n = 8, find the value of', P('a', 'n + 15', '='), P('b', '5n', '='), P('c', '3n − 4', '=')),
        Q(11, 'Complete the table for y = 4n + 3.', P(table={'head': ['n', '1', '4', '7', '10'], 'rows': [['y', '7', '', '', '']]}, m=2)),
        Q(12, 'Minh is m years old. Minh’s sister is 4 years older than Minh. Their ages add up to 26.',
          P('a', 'Which number sentence matches this story?', None, 1, ring=['m + 4 = 26', '2m + 4 = 26', '2m − 4 = 26', '4m = 26']), P('b', 'Find the value of m.', 'm =')),
        Q(13, 'Put a tick in the correct box for each statement.', P(tf=['4n means 4 × n', 'n + n + n is the same as 3n', 'When n = 5, 2n = 25', 'n − 3 is always the same as 3 − n'], m=2)),
        H(14, 'x and y stand for two numbers.\nx + y = 16\nx + x + y = 25\nFind the value of x and the value of y. Show your working.', P(None, None, ['x =', 'y ='], 3, lines=3))),
])
k4 = {'1': {'a': K('−4'), 'b': K('−8'), 'c': K('−9'), 'd': K('7')},
      '2': {'a': K('8'), 'b': K('4')},
      '3': {'a': K('21', 'from −16 up to 5'), 'b': K('7', '−2 + 9'), 'c': K('14', 'from −16 up to −2')},
      '4': {'a': K('8631'), 'b': K('17 525')},
      '5': {'': K(', '.join(neg(x) for x in sorted(ORD4)))},
      '6': {'': K('−2', '1 mark for −5 + 12 = 7; 1 mark for 7 − 9 = −2')},
      '7': {'a': K('Thu moved the wrong way: adding 4 means moving 4 to the right from −9, not to the left', 'accept “she added 9 and 4 and put a minus sign in front”, or any correct explanation'), 'b': K('−5'), 'c': K('14', '−9 + 4 = −5, then −5 − 7 = −12, and −12 + 14 = 2')},
      '8': {'a': K('26'), 'b': K('42'), 'c': K('9'), 'd': K('54')},
      '9': {'a': K('7', '3n = 21'), 'b': K('9', '4n = 36')},
      '10': {'a': K('23'), 'b': K('40'), 'c': K('20')},
      '11': {'': K('19, 31, 43', '2 marks for all three; 1 mark for two correct')},
      '12': {'a': K('Ringed: 2m + 4 = 26', 'Minh is m and the sister is m + 4'), 'b': K('11', '2m = 22')},
      '13': {'': K('True, True, False, False', TF2 + '. When n = 5, 2n = 10')},
      '14': {'': K('x = 9, y = 7', '1 mark for seeing that the extra x is 25 − 16; 1 mark for x = 9; 1 mark for y = 16 − 9 = 7')}}

# ---------------- Unit 5 2D Shapes ----------------
from fractions import Fraction as _F
assert _F(1, 4) + _F(2, 5) == _F(13, 20) and 1 - _F(13, 20) == _F(7, 20) and _F(1, 5) == _F(4, 20) < _F(7, 20)   # unit 8 ★
assert 360 - (95 + 70 + 110) == 85 and 180 - 72 == 108 and 72 + 108 + 72 + 108 == 360
assert (44 - 2 * 9) / 2 == 13
CIRC = [('6 cm', ''), ('', '22 cm'), ('3.5 m', ''), ('', '15 mm')]
assert [6 * 2, 22 / 2, 3.5 * 2, 15 / 2] == [12, 11, 7, 7.5]
assert 15 / 5 == 3 and 3 / 2 == 1.5 and 48 / 4 == 12 and 12 / 2 == 6
assert 36 // (2 * 3) == 6 and 24 // (2 * 3) == 4 and 6 * 4 == 24
assert 360 / 10 == 36 and 360 / 40 == 9
SHADED = [(0, 0), (1, 0), (0, 2), (3, 3)]
ADD5 = sorted({(3 - c, 3 - r) for c, r in SHADED} - set(SHADED)); DONE5 = set(SHADED) | set(ADD5)
assert ADD5 == [(2, 3), (3, 1)] and {(3 - c, 3 - r) for c, r in DONE5} == DONE5   # exactly two more squares give a half-turn pattern
assert not any({f(c, r) for c, r in DONE5} == DONE5 for f in (lambda c, r: (3 - c, r), lambda c, r: (c, 3 - r), lambda c, r: (r, c), lambda c, r: (3 - r, 3 - c), lambda c, r: (r, 3 - c)))   # no mirror line, not order 4
u5 = paper(5, '2D Shapes', [
    sec('A', 'Quadrilaterals', '6Gg.01',
        Q(1, 'Here is a quadrilateral.', P('a', 'Write the name of this quadrilateral.', ANS), P('b', 'How many pairs of parallel sides does it have?', ANS),
          fig={'kind': 'shape', 'pts': [[0, 0], [8, 0], [6, 4], [1, 4]]}),
        Q(2, 'Write the name of each quadrilateral.', P('a', 'It has 4 equal sides. It has no right angles.', 'Name:'),
          P('b', 'It has two pairs of equal sides. The equal sides are next to each other. It has no parallel sides.', 'Name:'),
          P('c', 'It has 4 right angles. Its sides are not all the same length.', 'Name:')),
        Q(3, 'Put a tick in the correct box for each statement.', P(tf=['Every square is a rectangle.', 'Every rhombus has 4 right angles.', 'A kite has two pairs of parallel sides.',
                                                                   'The two diagonals of a rectangle are the same length.'], m=2)),
        Q(4, 'The angles in a quadrilateral add up to 360°.', P('a', 'Three angles of a quadrilateral are 95°, 70° and 110°. Work out the fourth angle.', ANS, 1, lines=1, unit='°'),
          P('b', 'One angle of a parallelogram is 72°. Write the sizes of the other three angles.', ANS, 2, lines=1)),
        H(5, 'A kite has a perimeter of 44 cm. Two of its sides are each 9 cm long.',
          P('a', 'Work out the length of each of the other two sides. Show your working.', ANS, 2, lines=2, unit='cm'),
          P('b', 'Hai says, “A kite with four equal sides is also a rhombus.” Is Hai correct? Explain how you know.', None, 1, lines=2))),
    sec('B', 'Circles', '6Gg.02',
        Q(6, 'Write the correct word for each part of a circle. Choose from this list.\n' + SEP.join(['centre', 'radius', 'diameter', 'circumference']),
          P('a', 'The distance all the way around the circle.', ANS), P('b', 'A straight line from the centre to the edge of the circle.', ANS),
          P('c', 'A straight line from edge to edge that passes through the centre.', ANS)),
        Q(7, 'Complete the table.', P(table={'head': ['Radius of circle', 'Diameter of circle'], 'rows': [list(r) for r in CIRC]}, m=2)),
        Q(8, 'Five identical coins are placed in a straight row. Each coin touches the next one. The row is 15 cm long.',
          P('a', 'Work out the diameter of one coin.', ANS, unit='cm'), P('b', 'Work out the radius of one coin.', ANS, unit='cm')),
        Q(9, 'A circle fits exactly inside a square. The circle touches all four sides. The perimeter of the square is 48 cm.',
          P('a', 'Work out the length of one side of the square.', ANS, unit='cm'), P('b', 'Work out the radius of the circle.', ANS, unit='cm')),
        H(10, 'A rectangular tray is 36 cm long and 24 cm wide. Round biscuits with a radius of 3 cm are put flat on the tray in straight rows and columns. The biscuits touch but do not overlap.',
          P('a', 'How many biscuits fit in one row along the length of the tray?', ANS, 1), P('b', 'What is the greatest number of biscuits that fit on the tray? Show your working.', ANS, 2, lines=2))),
    sec('C', 'Rotational symmetry', '6Gg.03',
        Q(11, 'Write the order of rotational symmetry of each shape.', P('a', 'an equilateral triangle', ANS), P('b', 'a regular pentagon', ANS), P('c', 'a parallelogram', ANS)),
        Q(12, 'Which of these capital letters have rotational symmetry of order 2?', P(ring=['A', 'S', 'E', 'N', 'K'], ringAll=True, m=2)),
        Q(13, 'Answer these questions about turning shapes.', P('a', 'A pattern has rotational symmetry of order 10. What is the smallest angle it can turn through to look the same?', ANS, unit='°'),
          P('b', 'A badge looks the same after every turn of 40°. What is its order of rotational symmetry?', ANS)),
        Q(14, 'Put a tick in the correct box for each statement.', P(tf=['A kite has rotational symmetry of order 2.', 'A square has rotational symmetry of order 4.',
                                                                    'A shape with rotational symmetry of order 1 only looks the same after a full turn.',
                                                                    'Every shape has the same number of lines of symmetry as its order of rotational symmetry.'], m=2)),
        H(15, 'Four squares are shaded on this grid.',
          P('a', 'Shade two more squares so that the pattern has rotational symmetry of order 2.', None, 2), P('b', 'How many lines of symmetry does your finished pattern have?', ANS, 1),
          fig={'kind': 'cells', 'cells': [[c, r, '#7C8794'] for c, r in SHADED], 'cols': 4, 'rows': 4, 'grid': True})),
])
k5 = {'1': {'a': K('Trapezium'), 'b': K('1')},
      '2': {'a': K('Rhombus'), 'b': K('Kite'), 'c': K('Rectangle', 'accept oblong')},
      '3': {'': K('True, False, False, True', TF2)},
      '4': {'a': K('85', '360 − 275'), 'b': K('72°, 108° and 108°', '1 mark for 72° (the opposite angle); 1 mark for both 108° (180 − 72)')},
      '5': {'a': K('13', '1 mark for 44 − 18 = 26; 1 mark for 26 ÷ 2 = 13'), 'b': K('Yes', 'a rhombus is a quadrilateral with four equal sides, so this kite fits the description')},
      '6': {'a': K('The circumference'), 'b': K('The radius'), 'c': K('The diameter')},
      '7': {'': K('12 cm, 11 cm, 7 m, 7.5 mm', 'reading down the table. 2 marks for all four; 1 mark for two or three correct')},
      '8': {'a': K('3', '15 ÷ 5'), 'b': K('1.5', 'half the diameter; follow through from part (a)')},
      '9': {'a': K('12', '48 ÷ 4'), 'b': K('6', 'the diameter equals the side of the square')},
      '10': {'a': K('6', 'each biscuit is 6 cm across; 36 ÷ 6'), 'b': K('24', '1 mark for 24 ÷ 6 = 4 rows; 1 mark for 6 × 4 = 24')},
      '11': {'a': K('3'), 'b': K('5'), 'c': K('2')},
      '12': {'': K('Ringed: S and N', '1 mark for each; take off 1 mark for each wrong ring')},
      '13': {'a': K('36', '360 ÷ 10'), 'b': K('9', '360 ÷ 40')},
      '14': {'': K('False, True, True, False', TF2 + '. A kite has order 1; a parallelogram has order 2 but no lines of symmetry')},
      '15': {'a': K('Bottom row: the third square from the left. Second row from the top: the last square on the right', '1 mark for each square. A half turn must move every shaded square onto a shaded square'),
             'b': K('0', 'none')}}

# ---------------- Unit 6 Fractions and Percentages ----------------
assert [Fr(4, 7), Fr(19, 6), Fr(23, 4)] == [Fr(4, 7), 3 + Fr(1, 6), 5 + Fr(3, 4)]
assert [Fr(3, 8) * 56, Fr(7, 9) * 63, Fr(5, 4) * 28] == [21, 49, 35] and Fr(7, 4) == 1 + Fr(3, 4)
assert Fr(5, 9) * 72 == 40 and 72 - 40 == 32
assert Fr(3, 7) * 84 == 36 and Fr(1, 4) * 84 == 21 and 84 - 36 - 21 == 27
assert 100 - 37 == 63 and [70 // 10, 86 // 2, 48 // 4, 900 // 100] == [7, 43, 12, 9]
assert 150 * 30 // 100 == 45 and 120 * 15 // 100 == 18 and 240 * 20 // 100 == 48 and 240 - 48 == 192
assert 100 - 45 - 35 == 20 and 300 * 20 // 100 == 60 and 300 * 45 // 100 - 300 * 35 // 100 == 30
assert Fr(18, 24) == Fr(3, 4) and Fr(15, 35) == Fr(3, 7)
assert Fr(3, 4) == Fr(75, 100) and Fr('0.4') == Fr(2, 5) and Fr(9, 20) == Fr(45, 100)
assert Fr(3, 5) < Fr(65, 100) and Fr('0.3') > Fr(1, 4)
ORD6 = {'0.62': Fr('0.62'), '3/5': Fr(3, 5), '58%': Fr(58, 100), '13/20': Fr(13, 20)}
assert sorted(ORD6, key=ORD6.get) == ['58%', '3/5', '0.62', '13/20']
assert Fr(28, 40) == Fr(70, 100) and Fr(37, 50) == Fr(74, 100)
u6 = paper(6, 'Fractions and Percentages', [
    sec('A', 'Understanding fractions', '6Nf.01',
        Q(1, 'Write the answer to each division as a fraction or a mixed number.', P('a', '4 ÷ 7', '='), P('b', '19 ÷ 6', '='), P('c', '23 ÷ 4', '=')),
        Q(2, 'Work out.', P('a', '3/8 of 56', '='), P('b', '7/9 of 63', '='), P('c', '5/4 of 28', '=')),
        Q(3, 'A ribbon is 7 metres long. It is cut into 4 equal pieces.\nWrite the length of one piece as a mixed number.', P(None, None, ANS, 1, unit='m')),
        Q(4, 'There are 72 children in a swimming club. 5/9 of the children are girls.\nHow many of the children are boys? Show your working.', P(None, None, ANS, 2, lines=2, unit='boys')),
        H(5, 'A farmer has 84 animals. 3/7 of the animals are goats. 1/4 of the animals are cows. The rest are ducks.\nHow many ducks does the farmer have? Show your working.', P(None, None, ANS, 3, lines=3, unit='ducks'))),
    sec('B', 'Percentages', '6Nf.02',
        Q(6, 'Here is a grid of 100 equal squares.', P('a', 'What percentage of the grid is shaded?', ANS, unit='%'), P('b', 'What percentage of the grid is not shaded?', ANS, unit='%'), fig={'kind': 'waffle', 'n': 37}),
        Q(7, 'Work out.', P('a', '10% of 70', '='), P('b', '50% of 86', '='), P('c', '25% of 48', '='), P('d', '1% of 900', '=')),
        Q(8, 'Work out. Show your working.', P('a', '30% of 150', '=', 1, lines=1), P('b', '15% of 120', '=', 1, lines=1)),
        Q(9, 'A bike costs $240. In a sale there is 20% off the price.', P('a', 'How much money is taken off the price?', '$'), P('b', 'Work out the sale price of the bike.', '$')),
        H(10, 'There are 300 pupils in a school. 45% of the pupils walk to school. 35% come by bus. The rest cycle.',
          P('a', 'What percentage of the pupils cycle?', ANS, 1, unit='%'), P('b', 'How many pupils cycle?', ANS, 1, lines=1, unit='pupils'),
          P('c', 'How many more pupils walk than come by bus? Show your working.', ANS, 1, lines=2, unit='pupils'))),
    sec('C', 'Equivalent fractions, decimals and percentages', '6Nf.03',
        Q(11, 'Write each fraction in its simplest form.', P('a', '18/24', '='), P('b', '15/35', '=')),
        Q(12, 'Complete the table. Write each fraction in its simplest form.', P(table={'head': ['Fraction', 'Decimal', 'Percentage'], 'rows': [['3/4', '', ''], ['', '0.4', ''], ['9/20', '', '']]}, m=3)),
        Q(13, 'Write <, > or = in each box.', P('a', '3/5 ☐ 65%', ANS), P('b', '0.3 ☐ 1/4', ANS)),
        Q(14, 'Write these in order of size. Start with the smallest.\n' + SEP.join(ORD6), P(None, None, ANS, 2, lines=1)),
        H(15, 'Mai scores 28 out of 40 in a maths test and 37 out of 50 in a science test.\nIn which test did Mai get the higher percentage? Show your working.', P(None, None, ANS, 3, lines=3))),
])
k6 = {'1': {'a': K('4/7'), 'b': K('3 1/6', 'accept 19/6'), 'c': K('5 3/4', 'accept 23/4')},
      '2': {'a': K('21'), 'b': K('49'), 'c': K('35')},
      '3': {'': K('1 3/4', '7 ÷ 4 = 7/4')},
      '4': {'': K('32', '1 mark for 5/9 of 72 = 40 girls (or 4/9 are boys); 1 mark for 32')},
      '5': {'': K('27', '1 mark for 36 goats; 1 mark for 21 cows; 1 mark for 84 − 36 − 21 = 27')},
      '6': {'a': K('37'), 'b': K('63', '100 − 37')},
      '7': {'a': K('7'), 'b': K('43'), 'c': K('12'), 'd': K('9')},
      '8': {'a': K('45', '10% is 15, so 30% is 45'), 'b': K('18', '10% is 12 and 5% is 6')},
      '9': {'a': K('48', '10% is $24'), 'b': K('192', '240 − 48; follow through from part (a)')},
      '10': {'a': K('20', '100 − 45 − 35'), 'b': K('60', '20% of 300; follow through from part (a)'), 'c': K('30', '135 − 105, or 10% of 300')},
      '11': {'a': K('3/4'), 'b': K('3/7')},
      '12': {'': K('0.75 and 75%; 2/5 and 40%; 0.45 and 45%', 'reading across each row. 1 mark for each row with both answers correct')},
      '13': {'a': K('3/5 < 65%', '3/5 = 60%'), 'b': K('0.3 > 1/4', '1/4 = 0.25')},
      '14': {'': K('58%, 3/5, 0.62, 13/20', '2 marks for the correct order; 1 mark for changing all four to the same form (58%, 60%, 62%, 65%) or for three in the correct order')},
      '15': {'': K('Science', '1 mark for maths 28/40 = 70%; 1 mark for science 37/50 = 74%; 1 mark for the conclusion')}}

# ---------------- Unit 7 Exploring Measures ----------------
assert 2 * (9 + 4) == 26 and 9 * 4 == 36 and 10 * 7 / 2 == 35
LSH = [[0, 0], [10, 0], [10, 3], [4, 3], [4, 8], [0, 8]]
assert 10 * 3 + 4 * 5 == 50 == 4 * 8 + 6 * 3 and 10 + 3 + 6 + 5 + 4 + 8 == 36
assert abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(LSH, LSH[1:] + LSH[:1]))) / 2 == 50   # shoelace check of the L-shape
assert 84 / 7 == 12 and 2 * (12 + 7) == 38 and 45 * 2 / 10 == 9 and 28 / 4 == 7 and 7 * 7 == 49
assert 6 * 6 == 36 and 11 - 6 == 5 and 5 * 6 / 2 == 15 and 36 + 15 == 51
T12 = [('7:45 a.m.', ''), ('', '16:20'), ('11:08 p.m.', ''), ('', '00:35')]
assert [3.5 * 60, 0.75 * 60, 4 + 18 / 60, 2.5 * 60] == [210, 45, 4.3, 150] and divmod(195, 60) == (3, 15)
TRAIN = {'Da Nang': ['08:35', '13:50'], 'Tam Ky': ['09:52', '15:02'], 'Quang Ngai': ['10:47', '15:55'], 'Dieu Tri': ['13:20', '18:41']}
assert all(hm(a[i]) < hm(b[i]) for a, b in zip(list(TRAIN.values()), list(TRAIN.values())[1:]) for i in (0, 1))
assert hm(TRAIN['Tam Ky'][0]) - hm(TRAIN['Da Nang'][0]) == 77 and hm(TRAIN['Tam Ky'][1]) - hm('14:40') == 22
assert [hm(TRAIN['Dieu Tri'][i]) - hm(TRAIN['Da Nang'][i]) for i in (0, 1)] == [285, 291]
assert clock(hm('19:40') + 45 + 15 + 45) == '21:25'
LONG7 = {'1.4 hours': 1.4 * 60, '1 hour 30 minutes': 90, '80 minutes': 80, '1 1/4 hours': 75}
assert max(LONG7, key=LONG7.get) == '1 hour 30 minutes' and round(LONG7['1.4 hours']) == 84
assert 5 * 0.75 == 3.75 and 3.75 + 1.5 == 5.25 and divmod(5.25 * 60, 60) == (5, 15)
u7 = paper(7, 'Exploring Measures', [
    sec('A', 'Area and perimeter of rectangles and triangles', '6Gg.04',
        Q(1, 'Here is a rectangle.', P('a', 'Work out the perimeter of the rectangle.', ANS, unit='cm'), P('b', 'Work out the area of the rectangle.', ANS, unit='cm²'),
          fig={'kind': 'shape', 'pts': [[0, 0], [9, 0], [9, 4], [0, 4]], 's': ['9 cm', '4 cm', '', '']}),
        Q(2, 'Work out the area of this right-angled triangle. Show your working.', P(None, None, ANS, 2, lines=2, unit='cm²'),
          fig={'kind': 'shape', 'pts': [[0, 0], [10, 0], [0, 7]], 's': ['10 cm', '', '7 cm'], 'right': [0]}),
        Q(3, 'Here is an L-shape. All the corners are right angles.', P('a', 'Work out the area of the L-shape. Show your working.', ANS, 2, lines=3, unit='cm²'),
          P('b', 'Work out the perimeter of the L-shape. Show your working.', ANS, 2, lines=2, unit='cm'),
          fig={'kind': 'shape', 'pts': LSH, 's': ['10 cm', '3 cm', '', '5 cm', '4 cm', '8 cm']}),
        Q(4, 'A rectangle has an area of 84 cm². Its width is 7 cm.', P('a', 'Work out the length of the rectangle.', ANS, unit='cm'), P('b', 'Work out the perimeter of the rectangle.', ANS, unit='cm')),
        Q(5, 'A right-angled triangle has an area of 45 cm². Its base is 10 cm long.\nWork out the height of the triangle. Show your working.', P(None, None, ANS, 2, lines=2, unit='cm')),
        Q(6, 'A square has a perimeter of 28 cm.\nWork out the area of the square. Show your working.', P(None, None, ANS, 2, lines=2, unit='cm²')),
        H(7, 'This shape is made from a square and a right-angled triangle.\nWork out the area of the shape. Show your working.', P(None, None, ANS, 3, lines=4, unit='cm²'),
          fig={'kind': 'shape', 'pts': [[0, 0], [11, 0], [6, 6], [0, 6]], 's': ['11 cm', '', '6 cm', '6 cm'], 'right': [0, 3]})),
    sec('B', 'Time', '6Gt.01',
        Q(8, 'Complete the table.', P(table={'head': ['12-hour clock', '24-hour clock'], 'rows': [list(r) for r in T12]}, m=2)),
        Q(9, 'Write the missing number.', P('a', '3.5 hours = ☐ minutes', BOX), P('b', '0.75 hours = ☐ minutes', BOX), P('c', '4 hours 18 minutes = ☐ hours', BOX), P('d', '2.5 minutes = ☐ seconds', BOX)),
        Q(10, 'Write 195 seconds in minutes and seconds.', P(None, None, ANS, 1)),
        Q(11, 'Here is part of a train timetable.',
          P('a', 'How many minutes does Train A take to go from Da Nang to Tam Ky?', ANS, 1, unit='minutes'),
          P('b', 'Lan gets to Tam Ky station at 14:40. How many minutes does Lan wait for Train B?', ANS, 1, unit='minutes'),
          P('c', 'Which train takes less time to go from Da Nang to Dieu Tri? How many minutes less? Show your working.', ['Train', 'by'], 2, lines=3),
          table={'head': ['Station', 'Train A', 'Train B'], 'rows': [[s] + t for s, t in TRAIN.items()]}),
        Q(12, 'A football match starts at 19:40. There are two halves of 45 minutes each, with a 15-minute break between them.\nAt what time does the match end? Show your working.', P(None, None, ANS, 2, lines=2)),
        Q(13, 'Which is the longest time?', P(ring=list(LONG7), m=1)),
        H(14, 'Hoa practises the piano for 0.75 hours on each day from Monday to Friday. On Saturday Hoa practises for 1.5 hours.\nWork out the total time Hoa practises in the week. Give your answer in hours and minutes. Show your working.',
          P(None, None, ANS, 3, lines=3))),
])
k7 = {'1': {'a': K('26', '9 + 4 + 9 + 4'), 'b': K('36', '9 × 4')},
      '2': {'': K('35', '1 mark for 10 × 7 = 70; 1 mark for halving to get 35')},
      '3': {'a': K('50', '1 mark for splitting into two rectangles, e.g. 10 × 3 = 30 and 4 × 5 = 20; 1 mark for 50'), 'b': K('36', '1 mark for the missing side 10 − 4 = 6; 1 mark for 10 + 3 + 6 + 5 + 4 + 8 = 36')},
      '4': {'a': K('12', '84 ÷ 7'), 'b': K('38', '2 × (12 + 7); follow through from part (a)')},
      '5': {'': K('9', '1 mark for doubling the area to 90; 1 mark for 90 ÷ 10 = 9')},
      '6': {'': K('49', '1 mark for the side 28 ÷ 4 = 7; 1 mark for 7 × 7 = 49')},
      '7': {'': K('51', '1 mark for the square 6 × 6 = 36; 1 mark for the triangle with base 11 − 6 = 5, area 5 × 6 ÷ 2 = 15; 1 mark for 36 + 15 = 51')},
      '8': {'': K('07:45, 4:20 p.m., 23:08, 12:35 a.m.', 'reading down the table. 2 marks for all four; 1 mark for two or three correct')},
      '9': {'a': K('210'), 'b': K('45'), 'c': K('4.3', '18 ÷ 60 = 0.3'), 'd': K('150')},
      '10': {'': K('3 minutes 15 seconds', '195 = 180 + 15')},
      '11': {'a': K('77', '08:35 to 09:52'), 'b': K('22', '14:40 to 15:02'), 'c': K('Train A, by 6 minutes', '1 mark for 285 minutes (4 h 45 min) or 291 minutes (4 h 51 min); 1 mark for Train A and 6')},
      '12': {'': K('21:25', '1 mark for 45 + 15 + 45 = 105 minutes (1 h 45 min); 1 mark for 21:25; accept 9:25 p.m.')},
      '13': {'': K('Ringed: 1 hour 30 minutes', '1.4 hours = 84 minutes and 1 1/4 hours = 75 minutes')},
      '14': {'': K('5 hours 15 minutes', '1 mark for 5 × 0.75 = 3.75 hours (or 225 minutes); 1 mark for the total 5.25 hours (or 315 minutes); 1 mark for 5 hours 15 minutes')}}

# ---------------- Unit 8 Addition and Subtraction (2) ----------------
assert D('4.7') + D('8.6') == D('13.3') and D('12.4') - D('5.8') == D('6.6')
assert [D('6.38') + D('2.9'), D('15.2') - D('7.46'), D('0.275') + D('3.68'), 20 - D('6.325')] == [D('9.28'), D('7.74'), D('3.955'), D('13.675')]
assert rnd('38.7', 0) + rnd('21.48', 0) == 60 and 8 - D('3.45') == D('4.55') and D('5.36') + D('2.7') == D('8.06')
CAFE = {'Sandwich': '4.85', 'Juice': '2.40', 'Fruit salad': '3.15'}
assert D(CAFE['Sandwich']) + D(CAFE['Juice']) == D('7.25') and 10 - D('7.25') == D('2.75') and D(CAFE['Sandwich']) - D(CAFE['Fruit salad']) == D('1.70')
assert D('1.6') + D('2.45') + D('0.675') == D('4.725')
assert D('1.35') - D('0.8') == D('0.55') and D('0.55') * 2 == D('1.1') and D('1.35') - D('1.1') == D('0.25') == D('0.8') - D('0.55')
assert [Fr(1, 2) + Fr(3, 10), Fr(5, 6) - Fr(1, 4), Fr(2, 3) + Fr(1, 9), Fr(7, 10) - Fr(2, 5)] == [Fr(4, 5), Fr(7, 12), Fr(7, 9), Fr(3, 10)]
assert [Fr(3, 4) + Fr(5, 8), 2 + Fr(1, 3) + 1 + Fr(1, 2), 4 - (1 + Fr(3, 5)), 5 + Fr(1, 6) - (2 + Fr(2, 3))] == [1 + Fr(3, 8), 3 + Fr(5, 6), 2 + Fr(2, 5), 2 + Fr(1, 2)]
assert Fr(2, 3) == Fr(10, 15) and Fr(1, 5) == Fr(3, 15) and Fr(2, 3) + Fr(1, 5) == Fr(13, 15)
assert Fr(5, 8) + Fr(1, 2) == 1 + Fr(1, 8)
assert [Fr(1, 2) + Fr(1, 3) == Fr(2, 5), Fr(3, 4) - Fr(1, 4) == Fr(1, 2), Fr(1, 5) + Fr(3, 10) == Fr(1, 2), 1 - Fr(5, 12) == Fr(7, 12)] == [False, True, True, True]
assert Fr(11, 12) - Fr(1, 3) == Fr(7, 12)
assert Fr(1, 3) + Fr(2, 5) == Fr(11, 15) and 1 - Fr(11, 15) == Fr(4, 15) and Fr(1, 5) == Fr(3, 15) < Fr(4, 15)
u8 = paper(8, 'Addition and Subtraction (2)', [
    sec('A', 'Adding and subtracting decimal numbers', '6Nc.01',
        Q(1, 'Work out.', P('a', '4.7 + 8.6', '='), P('b', '12.4 − 5.8', '=')),
        Q(2, 'Work out. Show your working.', P('a', '6.38 + 2.9', '=', 1, lines=2), P('b', '15.2 − 7.46', '=', 1, lines=2), P('c', '0.275 + 3.68', '=', 1, lines=2), P('d', '20 − 6.325', '=', 1, lines=2)),
        Q(3, 'Which is the best estimate for 38.7 + 21.48?', P(ring=['50', '60', '70', '600'], m=1)),
        Q(4, 'Write the missing number.', P('a', '3.45 + ☐ = 8', BOX), P('b', '☐ − 2.7 = 5.36', BOX)),
        Q(5, 'The table shows some prices at a café.', P('a', 'Tam buys a sandwich and a juice. How much does Tam pay?', '$', 1, lines=1),
          P('b', 'Tam pays with a $10 note. How much change does Tam get?', '$', 1, lines=1), P('c', 'How much more does a sandwich cost than a fruit salad?', '$', 1, lines=1),
          table={'head': ['Item'] + list(CAFE), 'rows': [['Price ($)'] + list(CAFE.values())]}),
        Q(6, 'Three parcels have masses of 1.6 kg, 2.45 kg and 0.675 kg.\nWork out the total mass of the three parcels. Show your working.', P(None, None, ANS, 2, lines=3, unit='kg')),
        H(7, 'A bottle full of water has a mass of 1.35 kg.\nWhen the bottle is exactly half full of water, its mass is 0.8 kg.\nWork out the mass of the empty bottle. Show your working.', P(None, None, ANS, 3, lines=4, unit='kg'))),
    sec('B', 'Adding and subtracting fractions', '6Nf.04',
        Q(8, 'Work out. Give each answer in its simplest form.', P('a', '1/2 + 3/10', '=', 1, lines=1), P('b', '5/6 − 1/4', '=', 1, lines=1), P('c', '2/3 + 1/9', '=', 1, lines=1), P('d', '7/10 − 2/5', '=', 1, lines=1)),
        Q(9, 'Work out. Give each answer as a mixed number.', P('a', '3/4 + 5/8', '=', 1, lines=1), P('b', '2 1/3 + 1 1/2', '=', 1, lines=1), P('c', '4 − 1 3/5', '=', 1, lines=1), P('d', '5 1/6 − 2 2/3', '=', 1, lines=2)),
        Q(10, 'Lan adds 2/3 and 1/5. First Lan changes both fractions to fifteenths.', P('a', 'Write the missing numbers.\n2/3 = ☐ fifteenths\n1/5 = ☐ fifteenths', None, 1), P('b', 'Work out 2/3 + 1/5.', '=', 1)),
        Q(11, 'A recipe uses 5/8 of a cup of milk and 1/2 of a cup of water.\nHow much liquid is this altogether? Give your answer as a mixed number. Show your working.', P(None, None, ANS, 2, lines=2, unit='cups')),
        Q(12, 'Put a tick in the correct box for each statement.', P(tf=['1/2 + 1/3 = 2/5', '3/4 − 1/4 = 1/2', '1/5 + 3/10 = 1/2', '1 − 5/12 = 7/12'], m=2)),
        Q(13, 'Write the missing fraction.\n1/3 + ☐ = 11/12', P(None, None, BOX, 1, lines=1)),
        H(14, 'Dung reads 1/4 of a book on Monday and 2/5 of the book on Tuesday.',
          P('a', 'What fraction of the book has Dung read so far?', ANS, 1, lines=1), P('b', 'What fraction of the book is left to read?', ANS, 1),
          P('c', 'On Wednesday Dung reads 1/5 of the book. Has Dung finished the book? Explain how you know.', None, 1, lines=2))),
])
k8 = {'1': {'a': K('13.3'), 'b': K('6.6')},
      '2': {'a': K('9.28'), 'b': K('7.74'), 'c': K('3.955'), 'd': K('13.675')},
      '3': {'': K('Ringed: 60', '39 + 21')},
      '4': {'a': K('4.55'), 'b': K('8.06')},
      '5': {'a': K('7.25'), 'b': K('2.75', '10 − 7.25; follow through from part (a)'), 'c': K('1.70', '4.85 − 3.15; accept 1.7')},
      '6': {'': K('4.725', '1 mark for lining up the decimal points, or for a correct total of two masses (4.05, 2.275 or 3.125); 1 mark for 4.725')},
      '7': {'': K('0.25', '1 mark for half the water: 1.35 − 0.8 = 0.55; 1 mark for all the water 1.1 (or 0.8 − 0.55); 1 mark for 0.25')},
      '8': {'a': K('4/5', '5/10 + 3/10 = 8/10'), 'b': K('7/12', '10/12 − 3/12'), 'c': K('7/9', '6/9 + 1/9'), 'd': K('3/10', '7/10 − 4/10')},
      '9': {'a': K('1 3/8', '6/8 + 5/8 = 11/8'), 'b': K('3 5/6', '2 2/6 + 1 3/6'), 'c': K('2 2/5'), 'd': K('2 1/2', '31/6 − 16/6 = 15/6; accept 2 3/6')},
      '10': {'a': K('10 and 3', 'both needed'), 'b': K('13/15')},
      '11': {'': K('1 1/8', '1 mark for 5/8 + 4/8 = 9/8; 1 mark for 1 1/8')},
      '12': {'': K('False, True, True, True', TF2 + '. 1/2 + 1/3 = 5/6')},
      '13': {'': K('7/12', '11/12 − 4/12')},
      '14': {'a': K('13/20', '5/20 + 8/20'), 'b': K('7/20', 'follow through from part (a)'), 'c': K('No', '1/5 = 4/20, which is less than the 7/20 that is left (3/20 is still to read)')}}

# ---------------- Unit 9 Probability ----------------
BAG9 = {'red': 3, 'blue': 5, 'green': 2}
assert max(BAG9, key=BAG9.get) == 'blue' and Fr(BAG9['green'], sum(BAG9.values())) == Fr(1, 5) and Fr(BAG9['red'], sum(BAG9.values())) == Fr(30, 100)
SPIN9 = ['3', '1', '4', '3', '2', '4', '3', '2']
assert Fr(SPIN9.count('3'), 8) == Fr(3, 8) and sorted(n for n in set(SPIN9) if SPIN9.count(n) == 2) == ['2', '4'] and all(int(n) < 5 for n in SPIN9)
assert Fr(1, 6) < Fr(1, 2) < Fr(9, 10) and 100 - 35 == 65
assert 40 // 5 == 8 and 40 * 25 // 100 == 10 and 40 - 8 - 10 == 22
assert [n for n in range(1, 7) if n % 3 == 0] == [3, 6] and Fr(2, 6) == Fr(1, 3)
DICE = range(1, 7)
PAIRS9 = {'“an even number” and “a 4”': (lambda n: n % 2 == 0, lambda n: n == 4), '“an odd number” and “a 2”': (lambda n: n % 2 == 1, lambda n: n == 2),
          '“a number less than 3” and “a 1”': (lambda n: n < 3, lambda n: n == 1), '“a prime number” and “a 5”': (prime, lambda n: n == 5)}
assert [k for k, (f, g) in PAIRS9.items() if not any(f(n) and g(n) for n in DICE)] == ['“an odd number” and “a 2”']
assert 90 // 6 == 15 and Fr(3, 8) * 200 == 75
BEAD9 = {'red': 28, 'blue': 15, 'green': 7}
assert sum(BEAD9.values()) == 50 and max(BEAD9, key=BEAD9.get) == 'red' and BEAD9['blue'] * 200 // 50 == 60
assert Fr(2, 4) != Fr(1, 3)
C10 = range(1, 11)
assert Fr(sum(prime(n) for n in C10), 10) == Fr(2, 5) and Fr(sum(n > 7 for n in C10), 10) == Fr(3, 10) and not any(prime(n) for n in C10 if n > 7)
assert sum(n % 2 for n in range(1, 6)) == 3 and sum(n % 2 for n in range(1, 7)) == 3
WORDS9 = SEP.join(['impossible', 'unlikely', 'even chance', 'likely', 'certain'])
u9 = paper(9, 'Probability', [
    sec('A', 'The language of chance', '6Sp.01',
        Q(1, 'Choose a word or phrase from the list to describe the chance of each event.\n' + WORDS9,
          P('a', 'A fair coin lands on tails.', ANS), P('b', 'You roll a 7 on a dice numbered 1 to 6.', ANS), P('c', 'A fair dice numbered 1 to 6 lands on a number greater than 1.', ANS)),
        Q(2, 'Here is a probability scale.',
          P('a', 'Draw an arrow labelled A to show the chance of picking a red counter from a bag with 4 red counters and 4 blue counters.', None, 1),
          P('b', 'Draw an arrow labelled B to show the chance of rolling a 3 on a fair dice numbered 1 to 6.', None, 1),
          fig={'kind': 'numline', 'min': 0, 'max': 6, 'bare': True, 'ticks': [[0, 'impossible'], [3, 'even chance'], [6, 'certain']]}),
        Q(3, 'A bag contains 3 red, 5 blue and 2 green counters. Vy takes one counter without looking.',
          P('a', 'Which colour is Vy most likely to take?', ANS), P('b', 'Write the chance of taking a green counter as a fraction.', ANS), P('c', 'Write the chance of taking a red counter as a percentage.', ANS, unit='%'),
          fig={'kind': 'bag', 'counts': BAG9}),
        Q(4, 'Here is a fair spinner with 8 equal sections.',
          P('a', 'Write the chance of the spinner landing on 3 as a fraction.', ANS), P('b', 'Which two numbers is the spinner equally likely to land on?', ANS),
          P('c', 'Write the word that describes the chance of the spinner landing on a number less than 5.', ANS),
          fig={'kind': 'spinner', 'labels': SPIN9}),
        Q(5, 'Here are three events.\nP: a fair coin lands on heads\nQ: a fair dice numbered 1 to 6 lands on 6\nR: you pick a blue bead from a bag with 9 blue beads and 1 red bead\nWrite the letters in order, from the least likely event to the most likely event.',
          P(None, None, ANS, 1)),
        Q(6, 'The chance of rain tomorrow is 35%.\nWrite the chance that it does not rain tomorrow.', P(None, None, ANS, 1, unit='%')),
        H(7, 'There are 40 pens in a box. Each pen is red, blue or black. Hai takes one pen without looking.\nThe chance of taking a red pen is 1/5.\nThe chance of taking a blue pen is 25%.\nHow many black pens are in the box? Show your working.',
          P(None, None, ANS, 3, lines=3, unit='black pens'))),
    sec('B', 'Outcomes, events and experiments', '6Sp.02',
        Q(8, 'A fair dice numbered 1 to 6 is rolled once.',
          P('a', 'Write all the outcomes that are multiples of 3.', ANS), P('b', 'Write the chance of rolling a multiple of 3 as a fraction.', ANS),
          P('c', 'Which two events are mutually exclusive?', None, 1, ring=list(PAIRS9))),
        Q(9, 'Use the chance of each event to predict the results.',
          P('a', 'A fair dice numbered 1 to 6 is rolled 90 times. About how many times would you expect a 5?', ANS, 1),
          P('b', 'A fair spinner has 8 equal sections. 3 of the sections are red. The spinner is spun 200 times. About how many times would you expect red? Show your working.', ANS, 2, lines=2)),
        Q(10, 'Vy takes a bead from a bag, writes down its colour and puts it back. Vy does this 50 times. The table shows the results.',
          P('a', 'Which colour of bead do you think the bag has most of?', ANS, 1), P('b', 'Use the results to estimate how many times Vy would get blue in 200 turns.', ANS, 1, lines=1),
          P('c', 'Vy says, “There are definitely no yellow beads in the bag.” Explain why Vy cannot be sure.', None, 1, lines=2),
          table={'head': ['Colour'] + list(BEAD9), 'rows': [['Number of times'] + [str(v) for v in BEAD9.values()]]}),
        Q(11, 'Put a tick in the correct box for each statement.', P(tf=['On a fair dice, rolling a 1 and rolling a 6 are equally likely.',
                                                                    'A fair coin lands on heads 5 times in a row. It is now more likely to land on tails.',
                                                                    'If you roll a fair dice 6 times, you always get each number once.',
                                                                    'On one roll of a dice, “an even number” and “a 3” are mutually exclusive.'], m=2)),
        Q(12, 'A spinner has four equal sections. Two sections are red, one is blue and one is green.\nTam says, “There are three colours, so the chance of red is 1/3.”\nExplain why Tam is wrong.', P(None, None, None, 1, lines=2)),
        Q(13, 'Ten cards are numbered from 1 to 10. One card is picked without looking.',
          P('a', 'Write the chance of picking a prime number as a fraction.', ANS), P('b', 'Write the chance of picking a number greater than 7 as a fraction.', ANS),
          P('c', 'Are the events “a prime number” and “a number greater than 7” mutually exclusive? Explain how you know.', None, 1, lines=2)),
        H(14, 'An and Binh play a game with a fair spinner. The spinner has 5 equal sections numbered 1, 2, 3, 4 and 5.\nAn wins if the spinner lands on an odd number. Binh wins if it lands on an even number.',
          P('a', 'Is the game fair? Explain how you know.', None, 2, lines=3),
          P('b', 'One more equal section is added to the spinner to make the game fair. Write a number that could go on the new section.', ANS, 1))),
])
k9 = {'1': {'a': K('Even chance'), 'b': K('Impossible'), 'c': K('Likely', '5 of the 6 numbers')},
      '2': {'a': K('Arrow A at the middle of the scale (even chance)'), 'b': K('Arrow B at the first mark after “impossible” (1/6)', 'accept an arrow between impossible and even chance that is clearly nearer to impossible')},
      '3': {'a': K('Blue'), 'b': K('2/10', 'accept 1/5'), 'c': K('30', '3 out of 10')},
      '4': {'a': K('3/8'), 'b': K('2 and 4', 'two sections each'), 'c': K('Certain', 'every number on the spinner is less than 5')},
      '5': {'': K('Q, P, R', 'chances 1/6, 1/2 and 9/10')},
      '6': {'': K('65', '100 − 35')},
      '7': {'': K('22', '1 mark for 8 red pens (40 ÷ 5); 1 mark for 10 blue pens (a quarter of 40); 1 mark for 40 − 8 − 10 = 22')},
      '8': {'a': K('3 and 6'), 'b': K('2/6', 'accept 1/3'), 'c': K('Ringed: “an odd number” and “a 2”', '2 is not odd, so both cannot happen on the same roll')},
      '9': {'a': K('15', '90 ÷ 6'), 'b': K('75', '1 mark for 3/8 of 200 or 200 ÷ 8 = 25; 1 mark for 75')},
      '10': {'a': K('Red'), 'b': K('60', '15 out of 50 is the same as 60 out of 200 (× 4)'),
             'c': K('A yellow bead may be in the bag but not picked in only 50 turns', 'accept any answer that says the results of an experiment cannot prove that something is impossible')},
      '11': {'': K('True, False, False, True', TF2)},
      '12': {'': K('The colours are not equally likely: red has 2 of the 4 sections, so the chance of red is 2/4 (1/2)', 'accept “there are more red sections than blue or green”')},
      '13': {'a': K('4/10', '2, 3, 5 and 7; accept 2/5'), 'b': K('3/10', '8, 9 and 10'), 'c': K('Yes', '8, 9 and 10 are not prime numbers, so both events cannot happen together. The mark is for the reason')},
      '14': {'a': K('No', '1 mark for “No”. 1 mark for a reason, e.g. there are 3 odd numbers and only 2 even numbers, so the chance An wins is 3/5 and the chance Binh wins is 2/5'),
             'b': K('Any even number, for example 6', 'then there are 3 odd sections and 3 even sections')}}

write([noleak(*x) for x in ((u1, k1), (u2, k2), (u3, k3), (u4, k4), (u5, k5), (u6, k6), (u7, k7), (u8, k8), (u9, k9))], marks=(26, 38), questions=(12, 16))
