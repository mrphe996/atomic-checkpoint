#!/usr/bin/env python3
"""End of Unit Test: Maths Stage 7 Units 9-16 (school EOS style, Camday originals; method of m8_pilot.py).
Writes web/content/eou/<unit>.json (paper) and <unit>.key.json (answer key). Arithmetic in the keys is asserted below."""
import json, math, os
from fractions import Fraction as Fr
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../web/content/eou')


def P(l=None, q=None, a=None, m=1, **k):   # one part
    d = {'l': l, 'q': q, 'a': a, 'm': m, **k}
    return {x: y for x, y in d.items() if y is not None}


def H(n, q, *parts, **k):   # the harder thinking question that ends each section (owner 22 Dec)
    return Q(n, q, *parts, hard=True, **k)


def Q(n, q, *parts, **k):
    return {'n': n, 'q': q, 'parts': list(parts), **k}


def seq(first, rule, n):
    t = [first]
    while len(t) < n: t.append(rule(t[-1]))
    return t


def cells(cx, cy, arm):   # a plus-shaped tile pattern: centre cell and four arms of `arm` cells (lower-left corners)
    c = {(cx, cy)} | {(cx + d * i, cy) for d in (-1, 1) for i in range(1, arm + 1)} | {(cx, cy + d * i) for d in (-1, 1) for i in range(1, arm + 1)}
    return sorted(c)


def sq(x, y, **k): return {'pts': [[x, y], [x + 1, y], [x + 1, y + 1], [x, y + 1]], 'c': '#3B7DD8', **k}


# ---------------- Unit 9 Sequences and Functions ----------------
assert seq(4, lambda t: t + 7, 6)[4:] == [32, 39] and seq(96, lambda t: t // 2, 5)[3:] == [12, 6] and seq(5, lambda t: t - 4, 6)[4:] == [-11, -15]
assert seq(3, lambda t: 2 * t - 1, 4) == [3, 5, 9, 17]
assert (19 - 7) % 2 == 0 and 7 + 6 == 13 and 13 + 6 == 19 and 14 // 2 == 7 and seq(50, lambda t: t - 8, 4) == [50, 42, 34, 26]
row = lambda n: 20 + 6 * (n - 1)
assert row(5) == 44 and min(n for n in range(1, 50) if row(n) > 100) == 15 and row(14) == 98 and row(15) == 104
A_, B_ = (lambda n: 2 + 7 * (n - 1)), (lambda n: 80 - 5 * (n - 1))
assert min(n for n in range(1, 50) if A_(n) > B_(n)) == 8 and (A_(8), B_(8), A_(7), B_(7)) == (51, 45, 44, 50)
tiles = lambda n: len(cells(0, 0, n))
assert [tiles(n) for n in (1, 2, 3, 4, 10)] == [5, 9, 13, 17, 41]
assert max(n for n in range(1, 40) if tiles(n) <= 75) == 18 and 75 - tiles(18) == 2 and tiles(19) == 77
assert [7 * n for n in (1, 2, 3)] == [7, 14, 21] and [n + 12 for n in (1, 2, 3)] == [13, 14, 15] and [n - 8 for n in (1, 2, 3)] == [-7, -6, -5]
assert 12 * 15 == 180 and 132 // 12 == 11 and 100 % 12 != 0
assert 20 + 15 == 35 and 42 - 15 == 27
assert [k for k in range(-20, 50) if 9 + k == 3 * (1 + k)] == [3]
mA = lambda x: 5 * x + 2
assert mA(4) == 22 and mA(-1) == -3 and (47 - 2) / 5 == 9
f16 = lambda x: (x - 6) * 2
assert f16(10) == 8 and f16(6) == 0 and f16(21) == 30
assert all(b == 4 * a for a, b in ((3, 12), (5, 20), (8, 32))) and all(b == a + 7 for a, b in ((2, 9), (6, 13), (10, 17)))
assert 4 * 12000 + 5000 == 53000 and (89000 - 5000) / 12000 == 7
assert all((x + 4) * 3 - (3 * x + 4) == 8 for x in range(-10, 11)) and (2 + 4) * 3 != 3 * 2 + 4
pat = [sq(x, y, l=('1' if (x, y) == (1, 4) else None)) for x, y in cells(1, 3, 1)] + \
      [sq(x, y, l=('2' if (x, y) == (6, 5) else None)) for x, y in cells(6, 3, 2)] + \
      [sq(x, y, l=('3' if (x, y) == (13, 6) else None)) for x, y in cells(13, 3, 3)]
pat = [{k: v for k, v in p.items() if v is not None} for p in pat]
u9 = {'unit': 'stage17-unit09', 'title': 'Sequences and Functions', 'minutes': 50, 'calculator': False, 'sections': [
          {'k': 'A', 'title': 'Term-to-term rules and missing terms', 'code': '7As.01', 'qs': [
          Q(1, 'Write down the next two terms of each sequence.', P('a', '4, 11, 18, 25, …', 'Answer:', 1), P('b', '96, 48, 24, …', 'Answer:', 1), P('c', '5, 1, −3, −7, …', 'Answer:', 1)),
          Q(2, 'The first term of a sequence is 3. The term-to-term rule is “multiply by 2, then subtract 1”.\nWrite down the first four terms of the sequence.', P(None, None, 'Answer:', 2, lines=2)),
          Q(3, 'Write the missing terms in each sequence.', P('a', '7, ☐, 19, 25 (the rule adds the same number each time)', '☐ =', 1),
          P('b', '☐, 14, 28, 56 (the rule is “multiply by 2”)', '☐ =', 1), P('c', '50, ☐, ☐, 26 (the rule subtracts the same number each time)', 'Answer:', 2, lines=2)),
          Q(4, 'In a stadium, row 1 has 20 seats. Each row has 6 more seats than the row in front of it.', P('a', 'How many seats are in row 5?', 'Answer:', 1),
          P('b', 'Which is the first row with more than 100 seats?', 'Row', 2, lines=2)),
          H(50, 'Sequence A has first term 2 and the rule “add 7”.\nSequence B has first term 80 and the rule “subtract 5”.\nFind the first position where the term of sequence A is bigger than the term of sequence B. Show your working.', P(None, None, 'Position:', 2, lines=3)),
          ]},
          {'k': 'B', 'title': 'Sequences from patterns; linear sequences', 'code': '7As.02', 'qs': [
          Q(6, 'Here are Pattern 1, Pattern 2 and Pattern 3 of a sequence of tile patterns. Each new pattern adds one tile to the end of every arm.', P('a', 'How many tiles are in Pattern 4?', 'Answer:', 1),
          P('b', 'How many tiles are in Pattern 10?', 'Answer:', 1, lines=1), P('c', 'Use the pictures to explain why the number of tiles goes up by the same amount each time.', None, 1, lines=2),
          fig={'kind': 'coord', 'x': [0, 17], 'y': [0, 7], 'sx': 1, 'sy': 1, 'polys': pat}),
          Q(7, 'Put a tick in the correct box for each statement.', P(tf=['7, 4, 1, −2, … is a linear sequence.', '1, 4, 9, 16, … is a linear sequence.', '3, 6, 12, 24, … is a linear sequence.', '0.5, 1, 1.5, 2, … is a linear sequence.'], m=2)),
          Q(8, 'The triangular numbers start 1, 3, 6, 10, …', P('a', 'Write down the next two triangular numbers.', 'Answer:', 1), P('b', 'Is the sequence of triangular numbers linear? Give a reason.', None, 1, lines=2)),
          H(90, 'Lan has 75 tiles. She makes the biggest pattern she can from the sequence of tile patterns in this section.\nWhich pattern number does she make, and how many tiles are left over?', P(None, None, ['Pattern number:', 'Tiles left over:'], 2, lines=2)),
          ]},
          {'k': 'C', 'title': 'Using the nth term', 'code': '7As.03', 'qs': [
          Q(10, 'Write down the first three terms of the sequence with each nth term.', P('a', '7n', 'Answer:', 1), P('b', 'n + 12', 'Answer:', 1), P('c', 'n − 8', 'Answer:', 1)),
          Q(11, 'The nth term of a sequence is 12n.', P('a', 'Find the 15th term.', 'Answer:', 1), P('b', 'Which term is equal to 132?', 'Answer:', 1), P('c', 'Is 100 a term of the sequence? Explain how you know.', None, 1, lines=2)),
          Q(12, 'Find the nth term of each sequence.', P('a', '11, 22, 33, 44, …', 'nth term =', 1), P('b', '4, 5, 6, 7, …', 'nth term =', 1), P('c', '−2, −1, 0, 1, …', 'nth term =', 1)),
          Q(13, 'In a theatre, row n has n + 15 seats.', P('a', 'How many seats are in row 20?', 'Answer:', 1), P('b', 'Which row has 42 seats?', 'Row', 1)),
          H(140, 'The nth term of a sequence is n + k, where k is a whole number.\nThe 9th term is three times the 1st term. Find the value of k. Show how you know.', P(None, None, 'k =', 2, lines=3)),
          ]},
          {'k': 'D', 'title': 'Functions, function machines and mappings', 'code': '7As.04', 'qs': [
          Q(15, 'Here is a function machine.\nInput → × 5 → + 2 → Output', P('a', 'Find the output when the input is 4.', 'Output =', 1), P('b', 'Find the output when the input is −1.', 'Output =', 1),
          P('c', 'Find the input when the output is 47.', 'Input =', 1, lines=1)),
          Q(16, 'Complete the table for this function machine.\nInput → − 6 → × 2 → Output', P(None, None, None, 2, table={'head': ['Input', '10', '6', ''], 'rows': [['Output', '', '', '30']]})),
          Q(17, 'Each mapping uses a one-step function. Write down the function.', P('a', '3 → 12,  5 → 20,  8 → 32', 'Function:', 1), P('b', '2 → 9,  6 → 13,  10 → 17', 'Function:', 1)),
          Q(18, 'A bakery charges 12 000 VND for each bánh mì, plus 5 000 VND for delivery.\nNumber of bánh mì → × 12 000 → + 5 000 → Total cost (VND)', P('a', 'Find the total cost of 4 bánh mì.', 'Answer:', 1, unit='VND'),
          P('b', 'Minh paid 89 000 VND. How many bánh mì did he buy?', 'Answer:', 2, lines=2)),
          H(190, 'Machine A:  Input → × 3 → + 4 → Output\nMachine B:  Input → + 4 → × 3 → Output', P('a', 'Bao says the two machines always give the same output. Use one input to show that Bao is wrong.', None, 1, lines=2),
          P('b', 'For every input, the output of Machine B is the same amount more than the output of Machine A. Find this amount and explain why it is always the same.', 'Amount:', 2, lines=3)),
          ]},
]}
k9 = {'1': {'a': {'a': '32, 39'}, 'b': {'a': '12, 6'}, 'c': {'a': '−11, −15', 'note': 'both terms needed for each mark'}},
          '2': {'': {'a': '3, 5, 9, 17', 'note': 'M1 for 5 and 9 correct'}},
          '3': {'a': {'a': '13'}, 'b': {'a': '7', 'note': '14 ÷ 2'}, 'c': {'a': '42, 34', 'note': '50 − 26 = 24 over 3 steps, so subtract 8. M1 for 8 seen'}},
          '4': {'a': {'a': '44'}, 'b': {'a': 'Row 15', 'note': 'Row 14 has 98 seats, row 15 has 104. M1 for listing or 20 + 6 × 14'}},
          '50': {'': {'a': 'The 8th term (A: 51, B: 45)', 'note': 'A: 2, 9, 16, 23, 30, 37, 44, 51; B: 80, 75, 70, 65, 60, 55, 50, 45. At the 7th term A = 44 < B = 50. M1 for both sequences listed to at least 7 terms'}},
          '6': {'a': {'a': '17'}, 'b': {'a': '41', 'note': '5 + 9 × 4'}, 'c': {'a': 'There are 4 arms and each arm gets one more tile, so 4 tiles are added each time.'}},
          '7': {'': {'a': 'True, False, False, True', 'note': '2 marks for all four; 1 mark for three correct'}},
          '8': {'a': {'a': '15, 21'}, 'b': {'a': 'No: the differences are 2, 3, 4, 5, … and they are not all the same.'}},
          '90': {'': {'a': 'Pattern 18, with 2 tiles left over', 'note': 'Pattern n has 4n + 1 tiles (or count on in 4s from 5): Pattern 18 uses 73 tiles, Pattern 19 needs 77. B1 each'}},
          '10': {'a': {'a': '7, 14, 21'}, 'b': {'a': '13, 14, 15'}, 'c': {'a': '−7, −6, −5'}},
          '11': {'a': {'a': '180'}, 'b': {'a': 'the 11th term', 'note': '132 ÷ 12 = 11'}, 'c': {'a': 'No: 100 ÷ 12 = 8.33…, not a whole number, so 100 is not in the 12 times table.'}},
          '12': {'a': {'a': '11n'}, 'b': {'a': 'n + 3'}, 'c': {'a': 'n − 3'}},
          '13': {'a': {'a': '35'}, 'b': {'a': 'Row 27', 'note': '42 − 15'}},
          '140': {'': {'a': 'k = 3', 'note': '1st term 1 + k, 9th term 9 + k; 9 + k = 3(1 + k) gives k = 3. Check: 4 and 12. Trial and improvement with a check is fine. M1 for both terms in terms of k (or one trial checked)'}},
          '15': {'a': {'a': '22'}, 'b': {'a': '−3'}, 'c': {'a': '9', 'note': '(47 − 2) ÷ 5'}},
          '16': {'': {'a': 'Outputs 8 and 0; missing input 21', 'note': '30 ÷ 2 + 6 = 21. 2 marks for all three; 1 mark for two'}},
          '17': {'a': {'a': '× 4'}, 'b': {'a': '+ 7'}},
          '18': {'a': {'a': '53 000 VND'}, 'b': {'a': '7', 'note': '(89 000 − 5 000) ÷ 12 000. M1 for 84 000 seen'}},
          '190': {'a': {'a': 'Any input with both outputs, e.g. input 2: A gives 10, B gives 18.'}, 'b': {'a': '8', 'note': 'B adds 4 before multiplying by 3, so it adds 4 × 3 = 12; A adds only 4 after. 12 − 4 = 8. B1 for 8, B1 for the reason'}}}

# ---------------- Unit 10 Percentages ----------------
assert [round(x * 100) for x in (0.37, 0.06, 0.8)] == [37, 6, 80]
assert Fr(7, 20) == Fr(35, 100) and Fr(45, 100) == Fr(9, 20) and Fr(28, 100) == Fr(7, 25) and Fr(125, 1000) == Fr(1, 8)
assert Fr(13, 50) * 100 == 26 and Fr(18, 24) * 100 == 75 and round(200 / 3, 1) == 66.7
assert max(0.71, 0.69, 18 / 25, 0.7) == 18 / 25
assert sorted([(5 / 8, '5/8'), (0.6, '0.6'), (0.61, '61%'), (0.65, '0.65')]) == [(0.6, '0.6'), (0.61, '61%'), (5 / 8, '5/8'), (0.65, '0.65')]
assert Fr(34, 40) * 100 == 85 and Fr(8, 32) * 100 == 25 and Fr(3, 8) == Fr(375, 1000)
assert (Fr(30, 100) * 70, Fr(15, 100) * 260, Fr(1, 100) * 4500, Fr(130, 100) * 40) == (21, 39, 45, 52)
assert Fr(3, 1000) * 2000 == 6 and Fr(25, 10000) * 1200 == 3 and Fr(125, 100) * 8000 == 10000 and Fr(8, 1000) * 5000000 == 40000
assert [s for s, v in (('95% of 80', Fr(95, 100) * 80), ('80% of 100', Fr(80)), ('110% of 80', Fr(110, 100) * 80), ('0.5% of 80', Fr(5, 1000) * 80), ('200% of 40.5', 2 * Fr(81, 2))) if v > 80] == ['110% of 80', '200% of 40.5']
assert 36 * 10 == 360 and Fr(360, 100) == Fr(36, 10) and Fr(5, 1000) * 360 == Fr(18, 10) and Fr(210, 100) * 360 == 756
assert 5000000 * Fr(11, 10) == 5500000 and 5500000 * Fr(11, 10) == 6050000 != 6000000
u10 = {'unit': 'stage17-unit10', 'title': 'Percentages', 'minutes': 50, 'calculator': False, 'sections': [
          {'k': 'A', 'title': 'Fractions, decimals and percentages', 'code': '7Nf.11', 'qs': [
          Q(1, 'Write each decimal as a percentage.', P('a', '0.37', '=', 1), P('b', '0.06', '=', 1), P('c', '0.8', '=', 1)),
          Q(2, 'Write each as a decimal.', P('a', '64%', '=', 1), P('b', '3%', '=', 1), P('c', '7/20', '=', 1)),
          Q(3, 'Write each as a fraction in its simplest form.', P('a', '45%', '=', 1), P('b', '0.28', '=', 1), P('c', '12.5%', '=', 1)),
          Q(4, 'Write each fraction as a percentage.', P('a', '13/50', '=', 1), P('b', '18/24', '=', 1), P('c', '2/3 (to 1 decimal place)', '=', 1)),
          Q(5, 'Draw a ring around the largest number.', P(ring=['0.71', '69%', '18/25', '7/10'], m=1)),
          Q(6, 'Write these numbers in order of size, smallest first.\n5/8, 0.6, 61%, 0.65', P(None, None, 'Answer:', 2, lines=2)),
          Q(7, 'Minh scored 34 out of 40 in a maths test. He scored 82% in a science test.\nIn which test did he do better? Show how you decide.', P(None, None, 'Answer:', 2, lines=2)),
          Q(8, 'Put a tick in the correct box for each statement.', P(tf=['0.5 = 5%', '1/4 = 25%', '0.09 = 90%', '3/10 = 0.3'], m=2)),
          Q(9, 'In a class of 32 students, 24 walk to school.\nWhat percentage of the students do not walk to school?', P(None, None, 'Answer:', 2, unit='%', lines=2)),
          H(100, 'Mai writes:  3/8 = 0.38 = 38%', P('a', 'Explain the mistake Mai has made.', None, 1, lines=2), P('b', 'Write 3/8 correctly as a decimal and as a percentage.', ['Decimal:', 'Percentage:'], 2, lines=2)),
          ]},
          {'k': 'B', 'title': 'Percentages of amounts, large and small', 'code': '7Nf.12', 'qs': [
          Q(11, 'Work out', P('a', '30% of 70', '=', 1), P('b', '15% of 260', '=', 1), P('c', '1% of 4500', '=', 1), P('d', '130% of 40', '=', 1)),
          Q(12, 'Work out', P('a', '0.3% of 2000', '=', 1), P('b', '0.25% of 1200', '=', 1)),
          Q(13, 'Write each decimal as a percentage.', P('a', '1.45', '=', 1), P('b', '0.004', '=', 1)),
          Q(14, 'Last year a bus ticket cost 8 000 VND. Now it costs 125% of last year’s price.\nHow much does the ticket cost now?', P(None, None, 'Answer:', 2, unit='VND', lines=2)),
          Q(15, 'A bank pays 0.8% interest each year. Mrs Thu saves 5 000 000 VND in the bank for one year.\nHow much interest does she get?', P(None, None, 'Answer:', 2, unit='VND', lines=2)),
          Q(16, 'Draw a ring around each calculation whose answer is greater than 80.', P(ring=['95% of 80', '80% of 100', '110% of 80', '0.5% of 80', '200% of 40.5'], ringAll=True, m=2)),
          Q(17, '10% of a number is 36. Find', P('a', '1% of the number', '=', 1), P('b', '0.5% of the number', '=', 1), P('c', '210% of the number', '=', 1)),
          H(180, 'A phone costs 5 000 000 VND. In March its price rises to 110% of this. In April the March price rises to 110% again.\nHoa says, “The April price is 120% of 5 000 000 VND, which is 6 000 000 VND.”\nIs Hoa right? Show your working.', P(None, None, 'Answer:', 3, lines=4)),
          ]},
]}
k10 = {'1': {'a': {'a': '37%'}, 'b': {'a': '6%'}, 'c': {'a': '80%'}},
          '2': {'a': {'a': '0.64'}, 'b': {'a': '0.03'}, 'c': {'a': '0.35', 'note': '35/100'}},
          '3': {'a': {'a': '9/20'}, 'b': {'a': '7/25'}, 'c': {'a': '1/8', 'note': '125/1000'}},
          '4': {'a': {'a': '26%'}, 'b': {'a': '75%', 'note': '18/24 = 3/4'}, 'c': {'a': '66.7%'}},
          '5': {'': {'a': '18/25', 'note': '18/25 = 0.72'}},
          '6': {'': {'a': '0.6, 61%, 5/8, 0.65', 'note': 'As decimals: 0.625, 0.6, 0.61, 0.65. 1 mark for one pair out of order'}},
          '7': {'': {'a': 'The maths test (85%)', 'note': '34/40 = 85% and 85% > 82%. M1 for 85% or 0.85 seen'}},
          '8': {'': {'a': 'False, True, False, True', 'note': '2 marks for all four; 1 mark for three correct'}},
          '9': {'': {'a': '25', 'note': '8 out of 32 do not walk. M1 for 8/32 (or 75% walk)'}},
          '100': {'a': {'a': 'She rounded the decimal: 3 ÷ 8 is 0.375, not 0.38 (0.38 is only correct to 2 decimal places).'}, 'b': {'a': 'Decimal 0.375, percentage 37.5%', 'note': '1 mark each'}},
          '11': {'a': {'a': '21'}, 'b': {'a': '39'}, 'c': {'a': '45'}, 'd': {'a': '52'}},
          '12': {'a': {'a': '6'}, 'b': {'a': '3'}},
          '13': {'a': {'a': '145%'}, 'b': {'a': '0.4%'}},
          '14': {'': {'a': '10 000 VND', 'note': '1.25 × 8 000 (or 8 000 + 2 000). M1 for 2 000 or 1.25 × 8 000'}},
          '15': {'': {'a': '40 000 VND', 'note': '1% is 50 000, so 0.8% is 40 000. M1 for 50 000 or 0.008 × 5 000 000'}},
          '16': {'': {'a': '110% of 80 (= 88) and 200% of 40.5 (= 81)', 'note': '80% of 100 = 80 is not greater than 80. 2 marks for both and no others; 1 mark for one correct and none wrong'}},
          '17': {'a': {'a': '3.6'}, 'b': {'a': '1.8'}, 'c': {'a': '756', 'note': 'the number is 360'}},
          '180': {'': {'a': 'No. March: 5 500 000 VND; April: 110% of 5 500 000 = 6 050 000 VND, not 6 000 000 VND.', 'note': 'M1 for 5 500 000; M1 for 110% of 5 500 000; A1 6 050 000 with “No”'}}}

# ---------------- Unit 11 Graphs ----------------
f = lambda x: 3 * x + 2
assert (f(4), f(0), f(-2)) == (14, 2, -4)
assert [10 - 2 * x for x in (-1, 0, 1, 2, 3)] == [12, 10, 8, 6, 4]
assert all(y == x + 5 for x, y in zip((1, 2, 3, 4), (6, 7, 8, 9))) and all(y == 7 * x for x, y in zip((2, 5, 7), (14, 35, 49)))
assert 2 * 25 + 10 == 60 and (46 - 10) / 2 == 18
assert (23 - 3) / 5 == 4 and (51 - 3) / 4 == 12
assert [2 * x - 1 for x in (-1, 0, 1, 2, 3)] == [-3, -1, 1, 3, 5]
assert [4 * x - 3 == y for x, y in ((2, 5), (0, 3), (-1, -7), (3, 10))] == [True, False, True, False]
assert 2 * 0 + 1 == 1 and 2 * 3 + 1 == 7
assert 4 - 3 * 2 == -2 and 3 * -1 - 2 == -5
assert 2 * (5 + 1) == 12   # rectangle x = −3 to 2, y = 0 to 1
cv = lambda d: 25 * d   # thousand VND per dollar on the graph
assert cv(12) == 300 and 450 / 25 == 18 and cv(60) == 1500
assert 6 / (20 / 60) == 18
pa, pb = (lambda g: 20 * g), (lambda g: 10 * g + 60)
assert [g for g in range(0, 11) if pa(g) == pb(g)] == [6] and pa(8) - pb(8) == 20
u11 = {'unit': 'stage17-unit11', 'title': 'Graphs', 'minutes': 50, 'calculator': False, 'sections': [
          {'k': 'A', 'title': 'Functions', 'code': '7Ae.07', 'qs': [
          Q(1, 'y = 3x + 2. Find the value of y when', P('a', 'x = 4', 'y =', 1), P('b', 'x = 0', 'y =', 1), P('c', 'x = −2', 'y =', 1)),
          Q(2, 'Complete the table of values for y = 10 − 2x.', P(None, None, None, 2, table={'head': ['x', '−1', '0', '1', '2', '3'], 'rows': [['y', '', '', '', '', '']]})),
          Q(3, 'Write each function as an equation, y = …', P('a', 'Multiply x by 4, then subtract 1.', 'y =', 1), P('b', 'x: 1, 2, 3, 4  and  y: 6, 7, 8, 9', 'y =', 1), P('c', 'x: 2, 5, 7  and  y: 14, 35, 49', 'y =', 1)),
          Q(4, 'A print shop uses the function y = 2x + 10 for the cost, y thousand VND, of printing x pages and binding them.', P('a', 'Find the cost of 25 pages.', 'Answer:', 1, unit='thousand VND'),
          P('b', 'Lan paid 46 thousand VND. How many pages did she print?', 'Answer:', 2, lines=2)),
          H(50, 'The function y = ax + 3 gives the output 23 when the input is 5.', P('a', 'Find the value of a.', 'a =', 2, lines=2), P('b', 'Find the input that gives an output of 51.', 'Input =', 1, lines=1)),
          ]},
          {'k': 'B', 'title': 'Graphs of functions', 'code': '7Ae.08', 'qs': [
          Q(6, 'y = 2x − 1', P('a', 'Complete the table of values.', None, 2, table={'head': ['x', '−1', '0', '1', '2', '3'], 'rows': [['y', '', '', '', '', '']]}),
          P('b', 'Draw the graph of y = 2x − 1 on the grid.', None, 2, fig={'kind': 'coord', 'x': [-2, 4], 'y': [-4, 6]})),
          Q(7, 'Put a tick in the correct box for each statement about the line y = 4x − 3.', P(tf=['(2, 5) is on the line.', '(0, 3) is on the line.', '(−1, −7) is on the line.', '(3, 10) is on the line.'], m=2)),
          Q(8, 'The grid shows the graph of a straight line.', P('a', 'Write down the y-coordinate of the point where the line crosses the y-axis.', 'Answer:', 1), P('b', 'Use the graph to find y when x = 3.', 'y =', 1),
          P('c', 'Which is the equation of the line?', ring=['y = x + 1', 'y = 2x + 1', 'y = 2x', 'y = x + 2'], m=1), fig={'kind': 'coord', 'x': [-3, 4], 'y': [-3, 8], 'lines': [{'m': 2, 'c': 1}]}),
          Q(9, 'Answer these without drawing.', P('a', 'Which line is steeper, y = 5x + 2 or y = 3x + 7? Give a reason.', None, 1, lines=2), P('b', 'Which of these lines passes through (0, 0)?', ring=['y = x + 4', 'y = 4x', 'y = 4 − x'], m=1)),
          H(100, 'The line y = 3x + c passes through the point (2, 4).', P('a', 'Find the value of c.', 'c =', 2, lines=2), P('b', 'Does the line pass through the point (−1, −5)? Show how you know.', None, 1, lines=2)),
          ]},
          {'k': 'C', 'title': 'Lines parallel to the axes', 'code': '7Ae.09', 'qs': [
          Q(11, 'Write down the equation of the straight line through each set of points.', P('a', '(4, 1), (4, −3), (4, 6)', 'Answer:', 1), P('b', '(−5, 2), (0, 2), (3, 2)', 'Answer:', 1)),
          Q(12, 'Use the grid.', P('a', 'Draw the line x = −2 and label it.', None, 1), P('b', 'Draw the line y = 3 and label it.', None, 1), P('c', 'Write down the coordinates of the point where your two lines meet.', 'Answer:', 1),
          fig={'kind': 'coord', 'x': [-5, 5], 'y': [-5, 5]}),
          Q(13, 'Put a tick in the correct box for each statement.', P(tf=['The line x = 5 is vertical.', 'The point (2, −4) is on the line y = 2.', 'The x-axis has the equation y = 0.', 'The line y = −1 is parallel to the y-axis.'], m=2)),
          H(140, 'The lines x = 2, x = −3, y = 1 and the x-axis make a rectangle.', P('a', 'Write down the coordinates of the four corners of the rectangle.', 'Answer:', 2, lines=2), P('b', 'Find the perimeter of the rectangle.', 'Answer:', 1, unit='units')),
          ]},
          {'k': 'D', 'title': 'Interpreting graphs', 'code': '7Ae.10', 'qs': [
          Q(15, 'The conversion graph changes US dollars ($) into thousands of Vietnamese dong (VND).', P('a', 'Change $12 into Vietnamese dong.', 'Answer:', 1, unit='VND'), P('b', 'Change 450 000 VND into dollars.', 'Answer: $', 1),
          P('c', 'Use the graph to change $60 into Vietnamese dong. Show how you used the graph.', 'Answer:', 1, unit='VND', lines=2),
          fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 20, 'step': 2, 'label': 'US dollars ($)'}, 'y': {'min': 0, 'max': 500, 'step': 50, 'label': 'Thousand VND'}, 'series': [{'pts': [[0, 0], [20, 500]], 'dots': False}]}),
          Q(16, 'Linh cycles from home to her grandmother’s house, stays there, then cycles home. The graph shows her journey.', P('a', 'How far from home is her grandmother’s house?', 'Answer:', 1, unit='km'),
          P('b', 'How long did Linh stay at her grandmother’s house?', 'Answer:', 1, unit='minutes'), P('c', 'Was Linh faster on the way there or on the way back? Explain how the graph shows this.', None, 1, lines=2),
          P('d', 'Work out Linh’s speed on the way back, in km/h.', 'Answer:', 2, unit='km/h', lines=2),
          fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 60, 'step': 10, 'label': 'Time (minutes)'}, 'y': {'min': 0, 'max': 8, 'step': 1, 'label': 'Distance from home (km)'}, 'series': [{'pts': [[0, 0], [30, 6], [40, 6], [60, 0]], 'dots': False}]}),
          H(170, 'The graph shows the monthly cost of two phone plans, A and B, for different amounts of data.', P('a', 'For how many GB of data do the two plans cost the same?', 'Answer:', 1, unit='GB'),
          P('b', 'Vy uses 8 GB of data each month. Which plan is cheaper for her, and by how much?', 'Answer:', 2, lines=2),
          fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 10, 'step': 1, 'label': 'Data (GB)'}, 'y': {'min': 0, 'max': 200, 'step': 20, 'label': 'Cost (thousand VND)'},
          'series': [{'pts': [[0, 0], [10, 200]], 'dots': False, 'label': 'A'}, {'pts': [[0, 60], [10, 160]], 'dots': False, 'label': 'B'}]}),
          ]},
]}
k11 = {'1': {'a': {'a': '14'}, 'b': {'a': '2'}, 'c': {'a': '−4'}},
          '2': {'': {'a': '12, 10, 8, 6, 4', 'note': '2 marks for all five; 1 mark for three or four'}},
          '3': {'a': {'a': 'y = 4x − 1'}, 'b': {'a': 'y = x + 5'}, 'c': {'a': 'y = 7x'}},
          '4': {'a': {'a': '60 thousand VND'}, 'b': {'a': '18 pages', 'note': '2x + 10 = 46, so 2x = 36. M1 for 36 seen'}},
          '50': {'a': {'a': 'a = 4', 'note': '5a + 3 = 23, so 5a = 20. M1 for 20 seen'}, 'b': {'a': '12', 'note': '(51 − 3) ÷ 4'}},
          '6': {'a': {'a': '−3, −1, 1, 3, 5', 'note': '2 marks for all five; 1 mark for three or four'}, 'b': {'a': 'Points (−1, −3), (0, −1), (1, 1), (2, 3), (3, 5) plotted and joined with one straight line', 'note': 'follow through from their table. 1 mark for at least 4 points plotted correctly'}},
          '7': {'': {'a': 'True, False, True, False', 'note': '(0, 3): y = −3; (3, 10): y = 9. 2 marks for all four; 1 mark for three correct'}},
          '8': {'a': {'a': '1'}, 'b': {'a': '7'}, 'c': {'a': 'y = 2x + 1: it crosses the y-axis at 1 and goes up 2 for every 1 across'}},
          '9': {'a': {'a': 'y = 5x + 2, because 5 is a bigger multiplier of x than 3'}, 'b': {'a': 'y = 4x'}},
          '100': {'a': {'a': 'c = −2', 'note': '4 = 3 × 2 + c. M1 for 4 = 6 + c'}, 'b': {'a': 'Yes: 3 × (−1) − 2 = −5'}},
          '11': {'a': {'a': 'x = 4'}, 'b': {'a': 'y = 2'}},
          '12': {'a': {'a': 'Vertical line through −2 on the x-axis'}, 'b': {'a': 'Horizontal line through 3 on the y-axis'}, 'c': {'a': '(−2, 3)'}},
          '13': {'': {'a': 'True, False, True, False', 'note': '2 marks for all four; 1 mark for three correct'}},
          '140': {'a': {'a': '(2, 0), (2, 1), (−3, 1), (−3, 0)', 'note': 'any order. 2 marks for all four; 1 mark for two or three'}, 'b': {'a': '12 units', 'note': 'sides 5 and 1: 5 + 1 + 5 + 1'}},
          '15': {'a': {'a': '300 000 VND'}, 'b': {'a': '18', 'note': '$18'}, 'c': {'a': '1 500 000 VND', 'note': 'e.g. $20 = 500 thousand VND, so $60 = 3 × 500 thousand = 1 500 thousand VND. Accept $12 → 300 thousand × 5'}},
          '16': {'a': {'a': '6 km'}, 'b': {'a': '10 minutes', 'note': 'from 30 to 40 minutes'}, 'c': {'a': 'On the way back: the line is steeper (6 km in 20 minutes, not 30 minutes)'},
          'd': {'a': '18 km/h', 'note': '6 km in 20 minutes = 6 km in 1/3 hour, so 6 × 3. M1 for 6 km and 20 minutes used'}},
          '170': {'a': {'a': '6 GB', 'note': 'where the lines cross (both 120 thousand VND)'}, 'b': {'a': 'Plan B, by 20 thousand VND', 'note': 'A costs 160, B costs 140 thousand VND. M1 for both costs read'}}}

# ---------------- Unit 12 Ratio and Proportion ----------------
def simp(*a):
    g = 0
    for v in a: g = math.gcd(g, v)
    return tuple(v // g for v in a)
assert simp(12, 30) == (2, 5) and simp(45, 27) == (5, 3) and simp(16, 24, 40) == (2, 3, 5) and simp(15, 45) == (1, 3)
assert simp(600, 2000) == (3, 10) and simp(45, 120) == (3, 8) and simp(25, 150) == (1, 6)
assert simp(18, 30, 12) == (3, 5, 2) and Fr(30, 60) == Fr(1, 2)
assert [r for r in ((2, 3), (8, 12), (6, 4), (20, 30), (12, 16)) if Fr(*r) == Fr(4, 6)] == [(2, 3), (8, 12), (20, 30)]
assert 35 / 5 == 7 and 18 / 4 == 4.5 and simp(600, 450, 150) == (4, 3, 1)
assert (56000 // 7 * 3, 56000 // 7 * 4) == (24000, 32000) and [90 // 9 * k for k in (1, 3, 5)] == [10, 30, 50]
assert 35 // 5 * 2 == 14 and 35 // 5 * 7 == 49 and 1200 // 4 == 300 and 240000 // 8 * 2 == 60000
part = 50000 // (7 - 5); assert part == 25000 and part * 12 == 300000 and part * 7 - part * 5 == 50000
assert 75000 // 5 == 15000 and 15000 * 8 == 120000 and (300 * 10 // 6, 450 * 10 // 6, 120 * 10 // 6) == (500, 750, 200)
assert 46000 / 2 == 23000 > 110000 / 5 == 22000 and 150 / 4 * 6 == 225
assert 21000 * 5 == 105000 and 34000 * 3 == 102000 and 105000 - 102000 == 3000
u12 = {'unit': 'stage17-unit12', 'title': 'Ratio and Proportion', 'minutes': 45, 'calculator': False, 'sections': [
          {'k': 'A', 'title': 'Simplifying ratios', 'code': '7Nf.13', 'qs': [
          Q(1, 'Write each ratio in its simplest form.', P('a', '12 : 30', '=', 1), P('b', '45 : 27', '=', 1), P('c', '16 : 24 : 40', '=', 1), P('d', '1.5 : 4.5', '=', 1)),
          Q(2, 'Write each ratio in its simplest form. Change to the same units first.', P('a', '600 g : 2 kg', '=', 1), P('b', '45 minutes : 2 hours', '=', 1), P('c', '25 cm : 1.5 m', '=', 1)),
          Q(3, 'Mrs Lan’s fruit stall has 18 mangoes, 30 oranges and 12 papayas.', P('a', 'Write the ratio mangoes : oranges : papayas in its simplest form.', 'Answer:', 1), P('b', 'What fraction of the fruit are oranges?', 'Answer:', 1)),
          Q(4, 'Draw a ring around each ratio that is equal to 4 : 6.', P(ring=['2 : 3', '8 : 12', '6 : 4', '20 : 30', '12 : 16'], ringAll=True, m=2)),
          Q(5, 'Write each ratio in the form 1 : n.', P('a', '5 : 35', '=', 1), P('b', '4 : 18', '=', 1)),
          H(60, 'A cake recipe uses 0.6 kg of flour, 450 g of sugar and 150 g of butter.\nWrite the ratio flour : sugar : butter in its simplest form. Show your working.', P(None, None, 'Answer:', 2, lines=3)),
          ]},
          {'k': 'B', 'title': 'Sharing in a ratio', 'code': '7Nf.14', 'qs': [
          Q(7, 'Share', P('a', '56 000 VND in the ratio 3 : 4', 'Answer:', 2, lines=2), P('b', '90 kg in the ratio 1 : 3 : 5', 'Answer:', 2, lines=2)),
          Q(8, 'Phuc and Khoa share some marbles in the ratio 2 : 5. Khoa gets 35 marbles.', P('a', 'How many marbles does Phuc get?', 'Answer:', 1), P('b', 'How many marbles are there altogether?', 'Answer:', 1)),
          Q(9, 'A 1.2 litre jug of lime drink is made from lime juice and water in the ratio 1 : 3.\nHow many millilitres of lime juice are in the jug?', P(None, None, 'Answer:', 2, unit='ml', lines=2)),
          Q(10, 'Hoa and Mai buy a gift that costs 240 000 VND. They share the cost in the ratio 5 : 3.\nHow much more does Hoa pay than Mai?', P(None, None, 'Answer:', 2, unit='VND', lines=2)),
          H(110, 'An, Binh and Chi share some money in the ratio 2 : 3 : 7. Chi gets 50 000 VND more than An and Binh together.\nHow much money do they share altogether?', P(None, None, 'Answer:', 3, unit='VND', lines=4)),
          ]},
          {'k': 'C', 'title': 'Using direct proportion', 'code': '7Nf.15', 'qs': [
          Q(12, '5 notebooks cost 75 000 VND. Find the cost of', P('a', '1 notebook', 'Answer:', 1, unit='VND'), P('b', '8 notebooks', 'Answer:', 1, unit='VND')),
          Q(13, 'A recipe for chè for 6 people uses 300 g of beans, 450 ml of coconut milk and 120 g of sugar.\nFind the amount of each that is needed for 10 people.', P('a', 'Beans', 'Answer:', 1, unit='g'), P('b', 'Coconut milk', 'Answer:', 1, unit='ml'), P('c', 'Sugar', 'Answer:', 1, unit='g')),
          Q(14, 'Rice is sold in two bags.\nBag A: 2 kg for 46 000 VND\nBag B: 5 kg for 110 000 VND\nWhich bag is better value? Show your working.', P(None, None, 'Answer:', 2, lines=2)),
          Q(15, 'A motorbike uses 4 litres of petrol to travel 150 km. How far can it travel on 6 litres?', P(None, None, 'Answer:', 2, unit='km', lines=2)),
          Q(16, 'Put a tick in the correct box for each statement.', P(tf=['The mass of rice at 25 000 VND per kg and its cost are in direct proportion.', 'A person’s age and their height are in direct proportion.',
          'A taxi fare with a 10 000 VND starting charge and the distance travelled are in direct proportion.', 'The number of 50 000 VND tickets bought and their total cost are in direct proportion.'], m=2)),
          H(170, 'Shop P sells 3 pens for 21 000 VND. Shop Q sells 5 pens for 34 000 VND. Minh needs 15 pens.\nWhich shop is cheaper for 15 pens, and by how much?', P(None, None, 'Answer:', 3, lines=4)),
          ]},
]}
k12 = {'1': {'a': {'a': '2 : 5'}, 'b': {'a': '5 : 3'}, 'c': {'a': '2 : 3 : 5'}, 'd': {'a': '1 : 3'}},
          '2': {'a': {'a': '3 : 10', 'note': '600 : 2000'}, 'b': {'a': '3 : 8', 'note': '45 : 120'}, 'c': {'a': '1 : 6', 'note': '25 : 150'}},
          '3': {'a': {'a': '3 : 5 : 2'}, 'b': {'a': '1/2', 'note': '30 out of 60'}},
          '4': {'': {'a': '2 : 3, 8 : 12 and 20 : 30', 'note': '2 marks for all three and no others; 1 mark for two correct and none wrong'}},
          '5': {'a': {'a': '1 : 7'}, 'b': {'a': '1 : 4.5'}},
          '60': {'': {'a': '4 : 3 : 1', 'note': '600 : 450 : 150, then divide by 150. M1 for 600 : 450 : 150'}},
          '7': {'a': {'a': '24 000 VND and 32 000 VND', 'note': '56 000 ÷ 7 = 8 000 for one part. M1'}, 'b': {'a': '10 kg, 30 kg and 50 kg', 'note': '90 ÷ 9 = 10 for one part. M1'}},
          '8': {'a': {'a': '14', 'note': '5 parts = 35, so 1 part = 7'}, 'b': {'a': '49'}},
          '9': {'': {'a': '300 ml', 'note': '1200 ml ÷ 4. M1 for 1200 ml or ÷ 4'}},
          '10': {'': {'a': '60 000 VND', 'note': 'one part = 30 000; Hoa 150 000, Mai 90 000. M1 for 30 000'}},
          '110': {'': {'a': '300 000 VND', 'note': 'Chi has 7 parts and An + Binh have 5 parts, so 2 parts = 50 000 and 1 part = 25 000; 12 parts = 300 000. M1 for 2 parts = 50 000; M1 for 25 000; A1'}},
          '12': {'a': {'a': '15 000 VND'}, 'b': {'a': '120 000 VND'}},
          '13': {'a': {'a': '500 g'}, 'b': {'a': '750 ml'}, 'c': {'a': '200 g', 'note': 'find the amounts for 2 people (÷ 3), then × 5'}},
          '14': {'': {'a': 'Bag B (22 000 VND per kg; Bag A is 23 000 VND per kg)', 'note': 'M1 for both prices per kg (or another fair comparison)'}},
          '15': {'': {'a': '225 km', 'note': '150 ÷ 2 = 75 km for 2 litres, × 3 (or 37.5 km per litre × 6). M1 for 75 or 37.5'}},
          '16': {'': {'a': 'True, False, False, True', 'note': '2 marks for all four; 1 mark for three correct'}},
          '170': {'': {'a': 'Shop Q, by 3 000 VND', 'note': 'P: 5 × 21 000 = 105 000 VND; Q: 3 × 34 000 = 102 000 VND. M1 each cost; A1'}}}

# ---------------- Unit 13 Probability ----------------
assert Fr(2, 7) < Fr(1, 2) and Fr(9, 10) > Fr(1, 2) and Fr(35, 100) == Fr(7, 20)
assert [v for v in (0.7, 1.2, -0.3, 0.45, 5 / 4, 0) if not 0 <= v <= 1] == [1.2, -0.3, 1.25]
assert sorted([(0.6, 'A'), (0.58, 'B'), (0.62, 'C')]) == [(0.58, 'B'), (0.6, 'A'), (0.62, 'C')]
sp = ['1', '2', '2', '3', '3', '3', '4', '6']
pr = lambda ok: Fr(sum(1 for s in sp if ok(int(s))), len(sp))
assert (pr(lambda v: v == 3), pr(lambda v: v % 2 == 0), pr(lambda v: v != 2), pr(lambda v: v == 5)) == (Fr(3, 8), Fr(1, 2), Fr(3, 4), 0)
assert Fr(3, 15) == Fr(1, 5) and Fr(8, 15) == 1 - Fr(7, 15)
cards = range(11, 31); prime = lambda v: v > 1 and all(v % d for d in range(2, v))
assert len(cards) == 20 and Fr(sum(map(prime, cards)), 20) == Fr(3, 10) and Fr(sum(v % 4 == 0 for v in cards), 20) == Fr(1, 4)
assert round(1 - 0.65 - 0.1, 2) == 0.25 and round(1 - 0.65, 2) == 0.35
die = range(1, 7)
me = lambda a, b: not any(a(v) and b(v) for v in die)
assert [me(lambda v: v == 2, lambda v: v % 2), me(lambda v: v % 2 == 0, lambda v: v > 4), me(lambda v: v == 1, lambda v: v == 6), me(prime, lambda v: v % 2 == 0)] == [True, False, True, False]
assert round((1 - 0.4) / 3, 2) == 0.2 and round(60 * 0.4) == 24
assert Fr(18, 50) == Fr(9, 25) and Fr(18, 50) * 200 == 72 and Fr(1, 6) * 90 == 15 and Fr(1, 2) * 90 == 45 and Fr(2, 5) * 150 == 60
assert Fr(42, 80) == Fr(21, 40) and Fr(80, 3) < 27 and Fr(13, 20) == Fr(65, 100) and Fr(104, 200) == Fr(52, 100)
u13 = {'unit': 'stage17-unit13', 'title': 'Probability', 'minutes': 45, 'calculator': False, 'sections': [
          {'k': 'A', 'title': 'The language of chance and the probability scale', 'code': '7Sp.01', 'qs': [
          Q(1, 'Choose the best word from this list for each event.\nimpossible, unlikely, even chance, likely, certain', P('a', 'Rolling a 7 on an ordinary six-sided dice.', 'Answer:', 1), P('b', 'A fair coin lands on heads.', 'Answer:', 1),
          P('c', 'Taking a red ball, without looking, from a bag of 9 red balls and 1 blue ball.', 'Answer:', 1), P('d', 'A day of the week is chosen at random. Its name starts with the letter T.', 'Answer:', 1)),
          Q(2, 'The probability that the school bus is full is 35%.', P('a', 'Write 35% as a decimal.', 'Answer:', 1), P('b', 'Write 35% as a fraction in its simplest form.', 'Answer:', 1)),
          Q(3, 'Mark each probability on the probability scale with an arrow. Label each arrow with its letter.\nA: 0.2, B: 3/4, C: 90%', P(None, None, None, 2, fig={'kind': 'numline', 'min': 0, 'max': 10, 'bare': True, 'ticks': [[0, '0'], [5, '1/2'], [10, '1']]})),
          Q(4, 'Draw a ring around each number that cannot be a probability.', P(ring=['0.7', '1.2', '−0.3', '45%', '5/4', '0'], ringAll=True, m=2)),
          Q(5, 'Write these events in order, from the least likely to the most likely.\nP(A) = 3/5, P(B) = 0.58, P(C) = 62%', P(None, None, 'Answer:', 1, lines=1)),
          H(60, 'The probability that it rains tomorrow is 0.6.\nMai says, “So the probability that it rains tomorrow and also the day after is 0.6 + 0.6 = 1.2.”\nGive two reasons why Mai must be wrong.', P(None, None, None, 2, lines=3)),
          ]},
          {'k': 'B', 'title': 'Equally likely and mutually exclusive outcomes', 'code': '7Sp.02', 'qs': [
          Q(7, 'This fair spinner has 8 equal sections. Find the probability that it lands on', P('a', 'a 3', 'Answer:', 1), P('b', 'an even number', 'Answer:', 1), P('c', 'a number that is not 2', 'Answer:', 1), P('d', 'a 5', 'Answer:', 1),
          fig={'kind': 'spinner', 'labels': sp}),
          Q(8, 'A bag contains 5 red, 3 green and 7 white counters. Kim takes one counter without looking. Find the probability that it is', P('a', 'green', 'Answer:', 1), P('b', 'not white', 'Answer:', 1)),
          Q(9, 'Twenty cards are numbered from 11 to 30. One card is picked at random. Find the probability that its number is', P('a', 'a prime number', 'Answer:', 1, lines=1), P('b', 'a multiple of 4', 'Answer:', 1, lines=1)),
          Q(10, 'The school bus can be early, on time or late.\nP(on time) = 0.65 and P(early) = 0.1', P('a', 'Find P(late).', 'Answer:', 1), P('b', 'Find P(not on time).', 'Answer:', 1)),
          Q(11, 'An ordinary dice is rolled once. Put a tick in the correct box for each statement.', P(tf=['“a 2” and “an odd number” are mutually exclusive.', '“an even number” and “more than 4” are mutually exclusive.',
          '“a 1” and “a 6” are mutually exclusive.', '“a prime number” and “an even number” are mutually exclusive.'], m=2)),
          H(120, 'A bag contains only red, blue and yellow beads. P(red) = 0.4. P(blue) is twice P(yellow).', P('a', 'Find P(yellow).', 'Answer:', 2, lines=2), P('b', 'There are 60 beads in the bag. How many beads are blue?', 'Answer:', 1, lines=1)),
          ]},
          {'k': 'C', 'title': 'Experimental probability', 'code': '7Sp.03', 'qs': [
          Q(13, 'Khoa drops a bottle top 50 times. It lands face up 18 times and face down 32 times.', P('a', 'Find the experimental probability that it lands face up.', 'Answer:', 1),
          P('b', 'Khoa drops the bottle top 200 more times. Estimate how many times it lands face up.', 'Answer:', 1, lines=1)),
          Q(14, 'A fair dice is rolled 90 times. How many times would you expect to get', P('a', 'a 6', 'Answer:', 1), P('b', 'an odd number', 'Answer:', 1)),
          Q(15, 'This fair spinner has 5 equal sections. It is spun 150 times.\nHow many times would you expect it to land on A?', P(None, None, 'Answer:', 1, lines=1), fig={'kind': 'spinner', 'labels': ['A', 'B', 'A', 'C', 'D']}),
          Q(16, 'Bao spins a spinner 80 times. It has three equal sections: red, blue and green. The table shows his results.', P('a', 'Use Bao’s results to estimate the probability of red.', 'Answer:', 1),
          P('b', 'Do Bao’s results suggest that the spinner is fair? Explain your answer.', None, 2, lines=3), table={'head': ['Colour', 'Red', 'Blue', 'Green'], 'rows': [['Frequency', '42', '20', '18']]}),
          Q(17, 'Ana wants to estimate the probability that a drawing pin lands point up. Which number of drops will give her the most reliable estimate?', P(ring=['10', '50', '100', '500'], m=1)),
          H(180, 'Lan and Duc each throw the same coin.\nLan throws it 20 times and gets 13 heads. Duc throws it 200 times and gets 104 heads.', P('a', 'Work out the experimental probability of heads for each of them.', ['Lan:', 'Duc:'], 2, lines=1),
          P('b', 'Whose result gives the better estimate of the probability of heads? Explain.', None, 1, lines=2)),
          ]},
]}
k13 = {'1': {'a': {'a': 'Impossible (P = 0)'}, 'b': {'a': 'Even chance (P = 1/2)'}, 'c': {'a': 'Likely (P = 9/10)'}, 'd': {'a': 'Unlikely (Tuesday, Thursday: P = 2/7)'}},
          '2': {'a': {'a': '0.35'}, 'b': {'a': '7/20'}},
          '3': {'': {'a': 'A at 0.2 (2nd small mark), B at 0.75 (halfway between 1/2 and 1), C at 0.9 (one mark before 1)', 'note': '2 marks for all three; 1 mark for two'}},
          '4': {'': {'a': '1.2, −0.3 and 5/4', 'note': 'a probability is from 0 to 1. 2 marks for all three and no others; 1 mark for two correct and none wrong'}},
          '5': {'': {'a': 'B, A, C', 'note': '0.58, 0.6, 0.62'}},
          '60': {'': {'a': 'A probability cannot be more than 1, but 1.2 is more than 1. Rain on both days is less likely than rain tomorrow, so its probability must be less than 0.6.', 'note': 'B1 for each reason'}},
          '7': {'a': {'a': '3/8'}, 'b': {'a': '1/2', 'note': '2, 2, 4, 6: 4/8'}, 'c': {'a': '3/4', 'note': '6/8'}, 'd': {'a': '0'}},
          '8': {'a': {'a': '1/5', 'note': '3/15'}, 'b': {'a': '8/15'}},
          '9': {'a': {'a': '3/10', 'note': '11, 13, 17, 19, 23, 29: 6/20'}, 'b': {'a': '1/4', 'note': '12, 16, 20, 24, 28: 5/20'}},
          '10': {'a': {'a': '0.25'}, 'b': {'a': '0.35'}},
          '11': {'': {'a': 'True, False, True, False', 'note': '6 is even and more than 4; 2 is prime and even. 2 marks for all four; 1 mark for three correct'}},
          '120': {'a': {'a': '0.2', 'note': 'blue + yellow = 0.6 and blue = 2 × yellow, so 3 × yellow = 0.6. M1 for 0.6 seen'}, 'b': {'a': '24', 'note': 'P(blue) = 0.4; 0.4 × 60'}},
          '13': {'a': {'a': '18/50 (= 9/25 = 0.36)'}, 'b': {'a': '72', 'note': '0.36 × 200'}},
          '14': {'a': {'a': '15'}, 'b': {'a': '45'}},
          '15': {'': {'a': '60', 'note': '2/5 × 150'}},
          '16': {'a': {'a': '42/80 (= 21/40)'}, 'b': {'a': 'Probably not fair: for a fair spinner you expect about 27 of each colour (80 ÷ 3), but red came up 42 times, far more than blue or green.', 'note': 'B1 for the expected number about 27 (or 1/3); B1 for the comparison. Accept “more trials are needed to be sure” with the comparison'}},
          '17': {'': {'a': '500 (the most trials)'}},
          '180': {'a': {'a': 'Lan 13/20 = 0.65; Duc 104/200 = 0.52', 'note': '1 mark each'}, 'b': {'a': 'Duc’s, because he did many more trials (200 instead of 20).'}}}

# ---------------- Unit 14 Position and Transformation ----------------
assert 4 * 40000 == 160000 and 160000 / 100000 == 1.6 and 6 * 100000 / 40000 == 15
assert 3 * 5 == 15 and 2.4 * 5 == 12 and 5 * 100000 == 500000
assert 36 * 100000 / 9 == 400000 and 36 * 100000 / 200000 == 18
A5, B5, C5, D5 = (-3, 2), (4, 2), (4, -3), (-3, -3)
assert B5[0] - A5[0] == 7 and B5[1] - C5[1] == 5 and 2 * (7 + 5) == 24
assert 7 - (-1) == 8 and 7 - (-2) == 9 and 6 - (-4) == 10 and 3 - 10 // 2 == -2 and (-4 + 6) / 2 == 1
tr = lambda pts, dx, dy: [[x + dx, y + dy] for x, y in pts]
assert tr([[1, 1], [3, 1], [1, 4]], 4, -2) == [[5, -1], [7, -1], [5, 2]] and (3 - 5, -2 + 4) == (-2, 2) and (4 - (-1), 2 - 6) == (5, -4)
assert (3 - 2, 1 - 4) == (1, -3) and (0 - 1, 0 + 3) == (-1, 3)
L14 = [[-3, 1], [-1, 1], [-1, 2], [-2, 2], [-2, 4], [-3, 4]]
assert [[2 - x, y] for x, y in L14] == [[5, 1], [3, 1], [3, 2], [4, 2], [4, 4], [5, 4]]
assert (2, -5) == (2, -(5)) and (-3, 2 * 3 - 1) == (-3, 5)
rot = lambda pts: [[y, -x] for x, y in pts]   # 90° clockwise about the origin
assert rot([[1, 1], [4, 1], [1, 3]]) == [[1, -1], [1, -4], [3, -1]] and (-4, -2) == (-(4), -(2))
assert [[-x, y] for x, y in [[1, 1], [3, 1], [3, 2]]] == [[a, -b] for a, b in ([-x, -y] for x, y in [[1, 1], [3, 1], [3, 2]])] == [[-1, 1], [-3, 1], [-3, 2]]
assert (3 * 4, 5 * 4) == (12, 20) and 13.5 / 4.5 == 3 and (2 * 3) * (3 * 3) == 54 == 9 * (2 * 3)
u14 = {'unit': 'stage17-unit14', 'title': 'Position and Transformation', 'minutes': 55, 'calculator': False, 'sections': [
          {'k': 'A', 'title': 'Maps and plans', 'code': '7Gp.01', 'qs': [
          Q(1, 'A map has a scale of 1 : 40 000.', P('a', 'Two schools are 4 cm apart on the map. How far apart are they in real life? Give your answer in km.', 'Answer:', 1, unit='km', lines=1),
          P('b', 'A road is 6 km long. How long is the road on the map?', 'Answer:', 2, unit='cm', lines=2)),
          Q(2, 'A plan of a school hall is drawn with the scale shown on the double number line.\nOn the plan the hall is 3 cm long and 2.4 cm wide. Find the real length and width of the hall.', P(None, None, ['Length =', 'Width ='], 2, unit='m', lines=1),
          fig={'kind': 'dnl', 'max': 4, 'top': [[0, '0'], [1, '1 cm']], 'bot': [[0, '0'], [1, '5 m']], 'names': ['plan', 'real hall']}),
          Q(3, 'Write the scale “1 cm represents 5 km” as a ratio in the form 1 : n.', P(None, None, 'Answer:', 1, lines=1)),
          H(40, 'Two towns are 36 km apart. On Map A they are 9 cm apart.', P('a', 'Find the scale of Map A in the form 1 : n.', 'Answer:', 2, lines=2), P('b', 'Map B has a scale of 1 : 200 000. How far apart are the towns on Map B?', 'Answer:', 1, unit='cm', lines=1)),
          ]},
          {'k': 'B', 'title': 'Coordinates and the distance between two points', 'code': '7Gp.02', 'qs': [
          Q(5, 'ABCD is a rectangle drawn on a coordinate grid.', P('a', 'Write down the coordinates of C.', 'C =', 1), P('b', 'Find the length of AB.', 'Answer:', 1, unit='units'), P('c', 'Find the length of BC.', 'Answer:', 1, unit='units'),
          P('d', 'Find the perimeter of ABCD.', 'Answer:', 1, unit='units'),
          fig={'kind': 'coord', 'x': [-5, 6], 'y': [-5, 4], 'points': [{'x': -3, 'y': 2, 'l': 'A'}, {'x': 4, 'y': 2, 'l': 'B'}, {'x': 4, 'y': -3, 'l': 'C'}, {'x': -3, 'y': -3, 'l': 'D'}], 'segs': [[-3, 2, 4, 2], [4, 2, 4, -3], [4, -3, -3, -3], [-3, -3, -3, 2]]}),
          Q(6, 'Find the distance between each pair of points.', P('a', '(−4, −1) and (−4, 7)', 'Answer:', 1), P('b', '(−2, −5) and (7, −5)', 'Answer:', 1)),
          H(70, 'P is the point (−4, 3) and Q is the point (6, 3). R is directly below Q. The length QR is half the length PQ.', P('a', 'Find the length PQ and the coordinates of R.', ['PQ =', 'R ='], 2, lines=2),
          P('b', 'Write down the coordinates of the point halfway between P and Q.', 'Answer:', 1, lines=1)),
          ]},
          {'k': 'C', 'title': 'Translating shapes', 'code': '7Gp.03', 'qs': [
          Q(8, 'Translate triangle A 4 squares right and 2 squares down. Draw the image and label it B.', P(None, None, None, 2), fig={'kind': 'coord', 'x': [-5, 8], 'y': [-4, 6], 'polys': [{'pts': [[1, 1], [3, 1], [1, 4]], 'l': 'A'}]}),
          Q(9, 'Answer these questions about translations.', P('a', 'The point (3, −2) is translated 5 squares left and 4 squares up. Write down the coordinates of its image.', 'Answer:', 1),
          P('b', 'A point moves from (−1, 6) to (4, 2). Describe the translation.', 'Answer:', 1, lines=1)),
          H(100, 'Shape S is translated 3 squares right and 1 square up to give shape T.\nThen shape T is translated 2 squares left and 4 squares down to give shape U.', P('a', 'Describe the single translation that takes S to U.', 'Answer:', 2, lines=2),
          P('b', 'One corner of U is at (0, 0). Where was this corner on shape S?', 'Answer:', 1, lines=1)),
          ]},
          {'k': 'D', 'title': 'Reflecting and rotating shapes', 'code': '7Gp.04, 7Gp.05', 'qs': [
          Q(11, 'Reflect the shape in the mirror line x = 1. Draw the image.', P(None, None, None, 2), fig={'kind': 'coord', 'x': [-4, 6], 'y': [-1, 5], 'polys': [{'pts': L14}], 'lines': [{'x': 1, 'dash': True, 'label': 'x = 1'}]}),
          Q(12, 'Write down the coordinates of the image of', P('a', '(2, 5) after a reflection in the x-axis', 'Answer:', 1), P('b', '(−3, 1) after a reflection in the line y = 3', 'Answer:', 1, lines=1)),
          Q(13, 'Rotate triangle P 90° clockwise about the origin O. Draw the image.', P(None, None, None, 2), fig={'kind': 'coord', 'x': [-5, 5], 'y': [-5, 5], 'polys': [{'pts': [[1, 1], [4, 1], [1, 3]], 'l': 'P'}], 'points': [{'x': 0, 'y': 0, 'l': 'O'}]}),
          Q(14, 'Answer these questions about rotations.', P('a', 'The point (4, 2) is rotated 180° about the origin. Write down the coordinates of its image.', 'Answer:', 1),
          P('b', 'A shape is rotated 90° clockwise and then 180° clockwise about the same point. Describe one single rotation about that point with the same effect.', 'Answer:', 1, lines=1)),
          H(150, 'Triangle P has corners (1, 1), (3, 1) and (3, 2). It is rotated 180° about the origin. Then the image is reflected in the x-axis.', P('a', 'Write down the coordinates of the corners of the final image.', 'Answer:', 2, lines=2),
          P('b', 'Describe the single transformation that takes triangle P straight to the final image.', 'Answer:', 1, lines=1)),
          ]},
          {'k': 'E', 'title': 'Enlarging shapes', 'code': '7Gp.06', 'qs': [
          Q(16, 'Answer these questions about enlargements.', P('a', 'A rectangle 3 cm by 5 cm is enlarged by scale factor 4. Write down the length and width of the image.', 'Answer:', 1, lines=1),
          P('b', 'A side 4.5 cm long becomes 13.5 cm long after an enlargement. Find the scale factor.', 'Answer:', 1)),
          Q(17, 'Enlarge shape A by scale factor 2. Draw the image anywhere on the grid.', P(None, None, None, 2), fig={'kind': 'coord', 'x': [0, 14], 'y': [0, 8], 'sx': 1, 'polys': [{'pts': [[1, 1], [3, 1], [3, 2], [1, 3]], 'l': 'A'}]}),
          Q(18, 'Put a tick in the correct box for each statement.', P(tf=['The angles of a shape stay the same after an enlargement.', 'An enlargement by scale factor 3 makes the perimeter 3 times as long.',
          'An enlarged shape is congruent to the original shape.', 'A 3 cm by 5 cm rectangle is an enlargement of a 1 cm by 2 cm rectangle.'], m=2)),
          H(190, 'Rectangle A is 2 cm by 3 cm. Rectangle B is an enlargement of A with scale factor 3.', P('a', 'Find the area of rectangle B. Show your working.', 'Answer:', 2, unit='cm²', lines=2),
          P('b', 'Lan says, “The scale factor is 3, so the area of B is 3 times the area of A.” Is Lan right? Explain.', None, 1, lines=2)),
          ]},
]}
k14 = {'1': {'a': {'a': '1.6 km', 'note': '4 × 40 000 = 160 000 cm'}, 'b': {'a': '15 cm', 'note': '6 km = 600 000 cm; ÷ 40 000. M1 for 600 000'}},
          '2': {'': {'a': 'Length 15 m, width 12 m', 'note': '1 mark each'}},
          '3': {'': {'a': '1 : 500 000', 'note': '5 km = 500 000 cm'}},
          '40': {'a': {'a': '1 : 400 000', 'note': '36 km = 3 600 000 cm; ÷ 9. M1 for 3 600 000 cm or 1 cm = 4 km'}, 'b': {'a': '18 cm', 'note': '3 600 000 ÷ 200 000'}},
          '5': {'a': {'a': '(4, −3)'}, 'b': {'a': '7'}, 'c': {'a': '5'}, 'd': {'a': '24', 'note': '7 + 5 + 7 + 5'}},
          '6': {'a': {'a': '8'}, 'b': {'a': '9', 'note': '7 − (−2)'}},
          '70': {'a': {'a': 'PQ = 10 units, R = (6, −2)', 'note': 'QR = 5, so R is 5 below (6, 3). 1 mark each'}, 'b': {'a': '(1, 3)', 'note': '5 units right of P'}},
          '8': {'': {'a': 'Triangle B with corners (5, −1), (7, −1) and (5, 2)', 'note': '1 mark for the correct size and shape in the wrong place, or one direction correct'}},
          '9': {'a': {'a': '(−2, 2)'}, 'b': {'a': '5 squares right and 4 squares down'}},
          '100': {'a': {'a': '1 square right and 3 squares down', 'note': '3 − 2 = 1 right; 1 − 4 = −3, so 3 down. 1 mark for each direction'}, 'b': {'a': '(−1, 3)', 'note': 'undo: 1 left and 3 up from (0, 0)'}},
          '11': {'': {'a': 'Image corners (5, 1), (3, 1), (3, 2), (4, 2), (4, 4), (5, 4)', 'note': '1 mark for a correct reflection in a different vertical line, or 4 corners correct'}},
          '12': {'a': {'a': '(2, −5)'}, 'b': {'a': '(−3, 5)', 'note': '2 units below the line, so 2 units above it'}},
          '13': {'': {'a': 'Image corners (1, −1), (1, −4), (3, −1)', 'note': '1 mark for a 90° anticlockwise rotation, or two corners correct'}},
          '14': {'a': {'a': '(−4, −2)'}, 'b': {'a': '270° clockwise (or 90° anticlockwise)'}},
          '150': {'a': {'a': '(−1, 1), (−3, 1), (−3, 2)', 'note': 'after the rotation: (−1, −1), (−3, −1), (−3, −2). M1 for this'}, 'b': {'a': 'A reflection in the y-axis', 'note': 'the mirror line is needed'}},
          '16': {'a': {'a': '12 cm by 20 cm'}, 'b': {'a': '3'}},
          '17': {'': {'a': 'A shape with a bottom side of 4 squares, a right side of 2 squares, a slanted side going 4 left and 2 up, and a left side of 4 squares', 'note': '1 mark for three sides correct'}},
          '18': {'': {'a': 'True, True, False, False', 'note': '3 ÷ 1 = 3 but 5 ÷ 2 = 2.5, so it is not an enlargement. 2 marks for all four; 1 mark for three correct'}},
          '190': {'a': {'a': '54 cm²', 'note': 'B is 6 cm by 9 cm. M1 for 6 and 9'}, 'b': {'a': 'No: A has area 6 cm² and B has area 54 cm², which is 9 times as big (not 3 times).'}}}
assert 3 / 1 != 5 / 2

# ---------------- Unit 15 Shapes, Area and Volume ----------------
assert (5 * 10000, 8 * 100, 18000 / 10000, 350 / 100) == (50000, 800, 1.8, 3.5) and 2.5 * 0.6 == 1.5 and 250 * 60 == 15000
assert [a for a, v in (('30 cm²', 30 / 10000), ('3000 cm²', 3000 / 10000), ('300 000 mm²', 300000 / 1000000), ('30 000 mm²', 30000 / 1000000), ('3000 mm²', 3000 / 1000000)) if abs(v - 0.3) < 1e-12] == ['3000 cm²', '300 000 mm²']
assert (200 // 25) * (300 // 25) == 96 == 60000 // 625
assert (3 * 10000, 45000 / 10000, 800 / 10000) == (30000, 4.5, 0.08) and 400 * 150 / 10000 == 6
assert 2.4 * 10000 / 200 == 120 and 24000 / 4 == 6000
assert 0.5 * 10 * 6 == 30 and 0.5 * 8 * 5 == 20 and 0.5 * 6 * 4 == 12 and 2 * 6 / 3 == 4 and 3 * 10000 == 30000
assert 0.5 * 12 * 8 == 48 and 12 * 8 - 48 == 48
assert abs(math.dist((0, 0), (3.5, 6)) - 7) < 0.1 and abs(math.dist((8, 0), (0, 5)) - 9.4) < 0.05
assert 8 * 5 * 3 == 120 and 6**3 == 216 and 50 * 30 * 40 == 60000 and 50 * 30 * 30 / 1000 == 45 and 180 / (6 * 5) == 6
assert (9 // 2) * (6 // 2) * (4 // 2) == 24 and 9 * 6 * 4 / 8 == 27
assert 6 * 7**2 == 294 and 2 * (6 * 4 + 6 * 2 + 4 * 2) == 88
net = [[1, 0, 4, 1], [1, 1, 4, 3], [1, 3, 4, 4], [1, 4, 4, 6], [0, 1, 1, 3], [4, 1, 5, 3]]
assert sum((x1 - x0) * (y1 - y0) for x0, y0, x1, y1 in net) == 22 == 2 * (3 * 2 + 3 * 1 + 2 * 1) and 3 * 2 * 1 == 6
assert 2 * (20 * 15 + 20 * 10 + 15 * 10) == 1300
assert 8 * 4 * 2 == 4**3 == 64 and 2 * (8 * 4 + 8 * 2 + 4 * 2) == 112 > 6 * 16 == 96
u15 = {'unit': 'stage17-unit15', 'title': 'Shapes, Area and Volume', 'minutes': 55, 'calculator': False, 'sections': [
          {'k': 'A', 'title': 'Converting between units for area', 'code': '7Gg.08', 'qs': [
          Q(1, 'Convert', P('a', '5 m² to cm²', '=', 1), P('b', '8 cm² to mm²', '=', 1), P('c', '18 000 cm² to m²', '=', 1), P('d', '350 mm² to cm²', '=', 1)),
          Q(2, 'A school banner is a rectangle 2.5 m long and 60 cm wide. Find its area', P('a', 'in m²', 'Answer:', 1, unit='m²', lines=1), P('b', 'in cm²', 'Answer:', 1, unit='cm²')),
          Q(3, 'Draw a ring around each area that is equal to 0.3 m².', P(ring=['30 cm²', '3000 cm²', '300 000 mm²', '30 000 mm²', '3000 mm²'], ringAll=True, m=2)),
          H(40, 'Tuan changes 3 m² into square centimetres. He writes 3 m² = 300 cm².', P('a', 'Explain Tuan’s mistake and write the correct answer.', None, 1, lines=2),
          P('b', 'Square tiles 25 cm by 25 cm are used to cover a floor 2 m by 3 m. How many tiles are needed?', 'Answer:', 2, lines=3)),
          ]},
          {'k': 'B', 'title': 'Using hectares', 'code': '7Gg.09', 'qs': [
          Q(5, 'Convert', P('a', '3 hectares to m²', '=', 1), P('b', '45 000 m² to hectares', '=', 1), P('c', '800 m² to hectares', '=', 1)),
          Q(6, 'A rice field is a rectangle 400 m long and 150 m wide. Find its area in hectares.', P(None, None, 'Answer:', 2, unit='hectares', lines=2)),
          H(70, 'A farmer’s rectangular field has an area of 2.4 hectares. It is 200 m long.', P('a', 'How wide is the field?', 'Answer:', 2, unit='m', lines=2),
          P('b', 'She plants vegetables on 1/4 of the field. What area, in m², has vegetables?', 'Answer:', 1, unit='m²', lines=1)),
          ]},
          {'k': 'C', 'title': 'The area of a triangle', 'code': '7Gg.10', 'qs': [
          Q(8, 'Find the area of each triangle.', P('a', None, 'Area =', 1, unit='cm²', fig={'kind': 'shape', 'pts': [[0, 0], [10, 0], [3.5, 6]], 's': ['10 cm', '', '7 cm'], 'alt': {'v': 2, 't': '6 cm'}}),
          P('b', None, 'Area =', 1, unit='cm²', fig={'kind': 'shape', 'pts': [[0, 0], [8, 0], [0, 5]], 's': ['8 cm', '9.4 cm', '5 cm'], 'right': [0]})),
          Q(9, 'The triangle is drawn on a centimetre grid. Find its area.', P(None, None, 'Area =', 2, unit='cm²', lines=2), fig={'kind': 'coord', 'x': [0, 8], 'y': [0, 6], 'polys': [{'pts': [[1, 1], [7, 1], [4, 5]]}]}),
          Q(10, 'A triangular flag has an area of 6 m². Its height is 3 m. Find the length of its base.', P(None, None, 'Answer:', 2, unit='m', lines=2)),
          H(110, 'Rectangle ABCD is 12 cm long and 8 cm high. P is a point on the side DC. The grid is a centimetre grid.', P('a', 'Find the area of triangle ABP.', 'Answer:', 1, unit='cm²', lines=1),
          P('b', 'P can move to any point on DC. Explain why the area of triangle ABP stays the same.', None, 1, lines=2), P('c', 'Find the total area of the two parts of the rectangle outside triangle ABP.', 'Answer:', 1, unit='cm²'),
          fig={'kind': 'coord', 'x': [0, 12], 'y': [0, 8], 'sx': 1, 'polys': [{'pts': [[0, 0], [12, 0], [12, 8], [0, 8]], 'c': '#8A94A6'}, {'pts': [[0, 0], [12, 0], [5, 8]], 'c': '#3B7DD8'}],
          'points': [{'x': 0, 'y': 0, 'l': 'A'}, {'x': 12, 'y': 0, 'l': 'B'}, {'x': 12, 'y': 8, 'l': 'C'}, {'x': 0, 'y': 8, 'l': 'D'}, {'x': 5, 'y': 8, 'l': 'P'}]}),
          ]},
          {'k': 'D', 'title': 'The volume of cubes and cuboids', 'code': '7Gg.11', 'qs': [
          Q(12, 'Find the volume of the cuboid.', P(None, None, 'Volume =', 1, unit='cm³'), fig={'kind': 'solid', 'solid': 'cuboid', 'labels': {'a': '8 cm', 'b': '5 cm', 'c': '3 cm'}}),
          Q(13, 'A cube has edges of 6 cm. Find its volume.', P(None, None, 'Volume =', 1, unit='cm³', lines=1)),
          Q(14, 'A fish tank is a cuboid 50 cm long, 30 cm wide and 40 cm high.', P('a', 'Find the volume of the tank.', 'Answer:', 1, unit='cm³', lines=1), P('b', 'How many litres does the tank hold when it is full?', 'Answer:', 1, unit='litres'),
          P('c', 'Water is poured into the empty tank to a depth of 30 cm. How many litres of water are in the tank?', 'Answer:', 2, unit='litres', lines=2)),
          Q(15, 'A box has a volume of 180 cm³. Its base is 6 cm by 5 cm. How tall is the box?', P(None, None, 'Answer:', 2, unit='cm', lines=2)),
          H(160, 'A box is 9 cm long, 6 cm wide and 4 cm high. Hai fills it with cubes with edges of 2 cm.\nHe says, “The box holds 9 × 6 × 4 ÷ 8 = 27 cubes.”', P('a', 'Explain why Hai is wrong.', None, 1, lines=2),
          P('b', 'How many of the cubes fit in the box?', 'Answer:', 2, lines=2)),
          ]},
          {'k': 'E', 'title': 'The surface area of cubes and cuboids', 'code': '7Gg.12', 'qs': [
          Q(17, 'Find the surface area of', P('a', 'a cube with edges of 7 cm', 'Answer:', 1, unit='cm²', lines=1), P('b', 'a cuboid 6 cm long, 4 cm wide and 2 cm high', 'Answer:', 2, unit='cm²', lines=2)),
          Q(18, 'The net of a cuboid is drawn on a centimetre grid.', P('a', 'Find the surface area of the cuboid.', 'Answer:', 2, unit='cm²', lines=2), P('b', 'Find the volume of the cuboid.', 'Answer:', 1, unit='cm³'),
          fig={'kind': 'coord', 'x': [0, 6], 'y': [0, 7], 'polys': [{'pts': [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], 'c': '#3B7DD8'} for x0, y0, x1, y1 in net]}),
          Q(19, 'A gift box is a cuboid 20 cm by 15 cm by 10 cm. What area of paper covers all its faces exactly, with no overlap?', P(None, None, 'Answer:', 2, unit='cm²', lines=2)),
          H(200, 'Cuboid X is 8 cm by 4 cm by 2 cm. Cube Y has edges of 4 cm.', P('a', 'Show that X and Y have the same volume.', None, 1, lines=2), P('b', 'Which has the smaller surface area, X or Y? Show your working.', 'Answer:', 2, lines=3)),
          ]},
]}
k15 = {'1': {'a': {'a': '50 000 cm²'}, 'b': {'a': '800 mm²'}, 'c': {'a': '1.8 m²'}, 'd': {'a': '3.5 cm²'}},
          '2': {'a': {'a': '1.5 m²', 'note': '2.5 × 0.6'}, 'b': {'a': '15 000 cm²', 'note': '250 × 60'}},
          '3': {'': {'a': '3000 cm² and 300 000 mm²', 'note': '1 m² = 10 000 cm² = 1 000 000 mm². 2 marks for both and no others; 1 mark for one correct and none wrong'}},
          '40': {'a': {'a': '30 000 cm²: he multiplied by 100, but a 1 m by 1 m square is 100 cm by 100 cm, so 1 m² = 10 000 cm².'}, 'b': {'a': '96 tiles', 'note': '8 tiles along 2 m and 12 tiles along 3 m (or 60 000 cm² ÷ 625 cm²). M1 for 8 and 12, or 60 000 and 625'}},
          '5': {'a': {'a': '30 000 m²'}, 'b': {'a': '4.5 hectares'}, 'c': {'a': '0.08 hectares'}},
          '6': {'': {'a': '6 hectares', 'note': '60 000 m² ÷ 10 000. M1 for 60 000'}},
          '70': {'a': {'a': '120 m', 'note': '2.4 ha = 24 000 m²; ÷ 200. M1 for 24 000'}, 'b': {'a': '6000 m²'}},
          '8': {'a': {'a': '30 cm²', 'note': '½ × 10 × 6; the 7 cm side is not the height'}, 'b': {'a': '20 cm²', 'note': '½ × 8 × 5'}},
          '9': {'': {'a': '12 cm²', 'note': 'base 6 cm, height 4 cm. M1 for both read from the grid'}},
          '10': {'': {'a': '4 m', 'note': '½ × base × 3 = 6, so base = 12 ÷ 3. M1 for 6 × 2 = 12 or a correct equation'}},
          '110': {'a': {'a': '48 cm²', 'note': '½ × 12 × 8'}, 'b': {'a': 'The base AB is always 12 cm and the height is always 8 cm (the distance from AB to DC), so the area is always ½ × 12 × 8.'}, 'c': {'a': '48 cm²', 'note': 'rectangle 96 − 48'}},
          '12': {'': {'a': '120 cm³'}},
          '13': {'': {'a': '216 cm³'}},
          '14': {'a': {'a': '60 000 cm³'}, 'b': {'a': '60 litres', 'note': '1000 cm³ = 1 litre'}, 'c': {'a': '45 litres', 'note': '50 × 30 × 30 = 45 000 cm³. M1 for 45 000'}},
          '15': {'': {'a': '6 cm', 'note': '180 ÷ 30. M1 for 30 (base area)'}},
          '160': {'a': {'a': 'The cubes cannot be cut: only 4 cubes fit along the 9 cm side (8 cm), so 1 cm is left empty.'}, 'b': {'a': '24', 'note': '4 × 3 × 2. M1 for 4, 3 and 2 seen'}},
          '17': {'a': {'a': '294 cm²', 'note': '6 × 49'}, 'b': {'a': '88 cm²', 'note': '2 × (24 + 12 + 8). M1 for 24, 12 and 8'}},
          '18': {'a': {'a': '22 cm²', 'note': 'faces 3 + 6 + 3 + 6 + 2 + 2 (count the squares). M1 for at least 4 faces correct'}, 'b': {'a': '6 cm³', 'note': '3 × 2 × 1'}},
          '19': {'': {'a': '1300 cm²', 'note': '2 × (300 + 200 + 150). M1 for 300, 200 and 150'}},
          '200': {'a': {'a': 'X: 8 × 4 × 2 = 64 cm³; Y: 4 × 4 × 4 = 64 cm³'}, 'b': {'a': 'Y (96 cm² against 112 cm²)', 'note': 'X: 2 × (32 + 16 + 8) = 112; Y: 6 × 16 = 96. M1 for one surface area correct'}}}

# ---------------- Unit 16 Interpreting and Discussing Results ----------------
boys = {'walk': 8, 'bus': 15, 'bike': 5}; girls = {'walk': 17, 'bus': 12, 'bike': 3}
assert sum(boys.values()) == 28 and sum(girls.values()) == 32 == 60 - 28 and (boys['walk'] + girls['walk'], boys['bus'] + girls['bus'], boys['bike'] + girls['bike']) == (25, 27, 8)
assert Fr(8, 60) == Fr(2, 15) and Fr(17, 32) > Fr(8, 28)
g_bike = 14 - 5; b_bike = 18 - g_bike; assert (30 - 14) - b_bike == 7 and Fr(b_bike, 18) == Fr(1, 2)
bk = [12, 8, 6, 10, 14, 9]
assert bk[3] == 10 and max(range(3), key=lambda d: abs(bk[2 * d] - bk[2 * d + 1])) == 2 and sorted(abs(bk[2 * d] - bk[2 * d + 1]) for d in range(3)) == [4, 4, 5] and sum(bk[0::2]) == 32
assert 30 - 15 - 10 == 5 and 40 - 30 == 10
c = (36 - 6) // 3; assert 2 * c + c + 6 == 36 and 2 * c == 20 and 2 * c + c == 30
pie = [120, 60, 150, 30]; assert sum(pie) == 360 and 72 * 120 // 360 == 24 and Fr(150, 360) == Fr(5, 12) and 72 * 150 // 360 - 72 * 60 // 360 == 18
assert [x * 360 // 36 for x in (15, 12, 9)] == [150, 120, 90]
assert 400 * 40 // 100 == 160
assert 84 / 7 == 12 and 360 / 12 == 30 and 5 * 12 == 60
assert 3.5 * 20 == 70 and 150 / 20 == 7.5 and 240 * 3 // 8 == 90
assert 56 - 52 == 4 and (56 - 50) / (52 - 50) == 3
g = [2, 5, 1, 3, 2, 4, 2, 5]; s_ = sorted(g)
assert max(set(g), key=g.count) == 2 and (s_[3] + s_[4]) / 2 == 2.5 and sum(g) / 8 == 3 and max(g) - min(g) == 4
t = [-3, 2, -1, 4, 3]; assert sum(t) / 5 == 1 and max(t) - min(t) == 7
assert 5 * 13 - 4 * 12 == 17 and 6 * 15 - 5 * 13 == 25
u16 = {'unit': 'stage17-unit16', 'title': 'Interpreting and Discussing Results', 'minutes': 50, 'calculator': False, 'sections': [
          {'k': 'A', 'title': 'Two-way tables', 'code': '7Ss.03', 'qs': [
          Q(1, 'The two-way table shows how 60 students travel to school.', P('a', 'Complete the two-way table.', None, 3), P('b', 'What fraction of the students cycle? Give your answer in its simplest form.', 'Answer:', 1, lines=1),
          P('c', 'Is a greater proportion of the boys or of the girls walking to school? Show your working.', 'Answer:', 2, lines=2),
          fig={'kind': 'ctable', 'cols': ['', 'Walk', 'Bus', 'Bike', 'Total'], 'rows': [['Boys', '8', '', '5', '28'], ['Girls', '', '12', '3', ''], ['Total', '', '', '', '60']], 'side': True, 'rh': 50}),
          H(20, 'In a class of 30 students, 14 are girls. 18 students have a bicycle. 5 of the girls do not have a bicycle.\nYou may use the table to help you.', P('a', 'How many boys do not have a bicycle?', 'Answer:', 2, lines=2),
          P('b', 'What fraction of the students who have a bicycle are boys?', 'Answer:', 1),
          fig={'kind': 'ctable', 'cols': ['', 'Bicycle', 'No bicycle', 'Total'], 'rows': [['Girls', '', '', ''], ['Boys', '', '', ''], ['Total', '', '', '']], 'side': True, 'rh': 44}),
          ]},
          {'k': 'B', 'title': 'Dual and compound bar charts', 'code': '7Ss.04', 'qs': [
          Q(3, 'The dual bar chart shows the number of library books borrowed by class 7A (blue bars) and class 7B (orange bars).', P('a', 'How many books did 7B borrow on Tuesday?', 'Answer:', 1),
          P('b', 'On which day was the difference between 7A and 7B the greatest?', 'Answer:', 1), P('c', 'How many books did 7A borrow altogether on these three days?', 'Answer:', 1),
          fig={'kind': 'barchart', 'labels': ['Mon 7A', 'Mon 7B', 'Tue 7A', 'Tue 7B', 'Wed 7A', 'Wed 7B'], 'values': bk, 'ymax': 16, 'step': 2, 'ylabel': 'Books borrowed', 'colours': ['#3B7DD8', '#E07A3F'] * 3}),
          Q(4, 'The compound bar chart shows the ice creams a shop sold on Saturday and on Sunday. V = vanilla, C = chocolate, M = mango. The number under each bar is the total for that day.', P('a', 'How many mango ice creams were sold on Saturday?', 'Answer:', 1),
          P('b', 'How many more ice creams were sold on Sunday than on Saturday?', 'Answer:', 1), P('c', 'Give one reason why a compound bar chart is useful for this data.', None, 1, lines=2),
          fig={'kind': 'bars', 'rows': [{'label': 'Saturday', 'segs': [{'t': 'V 15', 'w': 15, 'c': 0}, {'t': 'C 10', 'w': 10, 'c': 1}, {'t': 'M', 'w': 5, 'c': 2}], 'total': '30'},
          {'label': 'Sunday', 'segs': [{'t': 'V 20', 'w': 20, 'c': 0}, {'t': 'C 12', 'w': 12, 'c': 1}, {'t': 'M', 'w': 8, 'c': 2}], 'total': '40'}]}),
          H(50, 'On Friday the shop sold 36 ice creams. It sold twice as many vanilla as chocolate, and it sold 6 mango.', P('a', 'How many vanilla ice creams did it sell on Friday?', 'Answer:', 2, lines=2),
          P('b', 'Friday’s bar is drawn with vanilla first, then chocolate, then mango. At what number does the chocolate section end?', 'Answer:', 1)),
          ]},
          {'k': 'C', 'title': 'Pie charts and waffle diagrams', 'code': '7Ss.05', 'qs': [
          Q(6, '72 students said how they spend their lunch break. The pie chart shows the results.', P('a', 'How many students chose sport?', 'Answer:', 1),
          P('b', 'What fraction of the students chose chatting? Give your answer in its simplest form.', 'Answer:', 1), P('c', 'How many more students chose chatting than reading?', 'Answer:', 1, lines=1),
          fig={'kind': 'pie', 'labels': ['Sport', 'Reading', 'Chatting', 'Other'], 'values': pie, 'angles': True}),
          Q(7, '36 people chose a drink: 15 chose tea, 12 chose coffee and 9 chose juice.\nWork out the angle of each sector for a pie chart.', P(None, None, None, 2, lines=1, table={'head': ['Drink', 'Tea', 'Coffee', 'Juice'], 'rows': [['Angle', '', '', '']]})),
          Q(8, 'The waffle diagram has 100 squares. The blue squares show the students in a school who cycle to school.', P('a', 'What percentage of the students cycle to school?', 'Answer:', 1, unit='%'),
          P('b', 'The school has 400 students. How many of them cycle to school?', 'Answer:', 1), fig={'kind': 'fracgrid', 'c': 10, 'r': 10, 'a': 4, 'b': 0}),
          H(90, 'Class 7A drew a pie chart of their favourite fruit. The mango sector has an angle of 84° and stands for 7 students.', P('a', 'How many students are in class 7A? Show your working.', 'Answer:', 2, lines=3),
          P('b', 'The banana sector stands for 5 students. What is its angle?', 'Answer:', 1, unit='°', lines=1)),
          ]},
          {'k': 'D', 'title': 'Infographics and choosing how to show data', 'code': '7Ss.06, 7Ss.07', 'qs': [
          Q(10, 'In an infographic, one bus picture stands for 20 students.', P('a', 'How many students do 3½ bus pictures stand for?', 'Answer:', 1), P('b', 'How many bus pictures are needed for 150 students?', 'Answer:', 1)),
          Q(11, 'An infographic says, “3 out of 8 families in the village have a cat.” There are 240 families in the village. How many of them have a cat?', P(None, None, 'Answer:', 1, lines=1)),
          Q(12, 'Write the best type of chart for each set of data. Choose from:\nbar chart, line graph, pie chart, dual bar chart', P('a', 'The temperature in a classroom every hour during one day', 'Answer:', 1),
          P('b', 'How a family’s money is split between food, rent, transport and other things', 'Answer:', 1), P('c', 'The favourite sports of the boys and of the girls in a class', 'Answer:', 1)),
          H(130, 'A shop shows its bike sales on this bar chart.', P('a', 'Mai says, “Tuesday’s sales were three times Monday’s sales.” Explain why the chart makes it look like this.', None, 1, lines=2),
          P('b', 'How many more bikes were sold on Tuesday than on Monday?', 'Answer:', 1), P('c', 'Describe how to redraw the chart so that it is not misleading.', None, 1, lines=2),
          fig={'kind': 'barchart', 'labels': ['Monday', 'Tuesday'], 'values': [52, 56], 'ymin': 50, 'ymax': 57, 'step': 1, 'ylabel': 'Bikes sold'}),
          ]},
          {'k': 'E', 'title': 'Using statistics', 'code': '7Ss.08', 'qs': [
          Q(14, 'These are the numbers of goals a team scored in 8 matches.\n2, 5, 1, 3, 2, 4, 2, 5', P('a', 'Find the mode.', 'Answer:', 1), P('b', 'Find the median.', 'Answer:', 1), P('c', 'Find the mean.', 'Answer:', 1), P('d', 'Find the range.', 'Answer:', 1)),
          Q(15, 'Team A has a mean of 3 goals a match and a range of 4 goals. Team B has a mean of 2.5 goals a match and a range of 1 goal.', P('a', 'Which team scored more goals on average?', 'Answer:', 1),
          P('b', 'Which team was more consistent? Give a reason.', 'Answer:', 1, lines=1)),
          Q(16, 'The temperatures at 6 am in Sa Pa on five days were\n−3 °C, 2 °C, −1 °C, 4 °C, 3 °C', P('a', 'Find the mean temperature.', 'Answer:', 1, unit='°C', lines=1), P('b', 'Find the range of the temperatures.', 'Answer:', 1, unit='°C')),
          H(170, 'The mean of four numbers is 12. A fifth number is added, and the mean of the five numbers is 13.', P('a', 'Find the fifth number.', 'Answer:', 2, lines=2),
          P('b', 'A sixth number is added. The mean of all six numbers is 15. Find the sixth number.', 'Answer:', 1, lines=1)),
          ]},
]}
k16 = {'1': {'a': {'a': 'Boys: bus 15. Girls: walk 17, total 32. Totals: walk 25, bus 27, bike 8', 'note': '3 marks for all six; 2 marks for four or five; 1 mark for two or three'},
          'b': {'a': '2/15', 'note': '8/60'}, 'c': {'a': 'The girls: 17/32 (about 53%) of the girls walk, but only 8/28 (about 29%) of the boys', 'note': 'M1 for both fractions (or percentages) found; follow through from their table'}},
          '20': {'a': {'a': '7', 'note': 'girls with a bicycle 14 − 5 = 9; boys with a bicycle 18 − 9 = 9; boys 30 − 14 = 16; 16 − 9 = 7. M1 for 9 or 16 seen'}, 'b': {'a': '1/2', 'note': '9/18'}},
          '3': {'a': {'a': '10'}, 'b': {'a': 'Wednesday', 'note': 'differences 4, 4, 5'}, 'c': {'a': '32', 'note': '12 + 6 + 14'}},
          '4': {'a': {'a': '5', 'note': '30 − 15 − 10'}, 'b': {'a': '10'}, 'c': {'a': 'It shows the total for each day and also how the total is split into flavours.'}},
          '50': {'a': {'a': '20', 'note': 'vanilla + chocolate = 30 and vanilla = 2 × chocolate, so chocolate = 10. M1 for 30 or 10 seen'}, 'b': {'a': '30', 'note': '20 + 10'}},
          '6': {'a': {'a': '24', 'note': '120/360 × 72'}, 'b': {'a': '5/12', 'note': '150/360'}, 'c': {'a': '18', 'note': 'chatting 30, reading 12'}},
          '7': {'': {'a': 'Tea 150°, coffee 120°, juice 90°', 'note': '10° for each person. 2 marks for all three; 1 mark for one or two, or 10° per person seen'}},
          '8': {'a': {'a': '40'}, 'b': {'a': '160'}},
          '90': {'a': {'a': '30', 'note': '84 ÷ 7 = 12° for each student; 360 ÷ 12 = 30. M1 for 12°'}, 'b': {'a': '60°', 'note': '5 × 12'}},
          '10': {'a': {'a': '70'}, 'b': {'a': '7½', 'note': '150 ÷ 20'}},
          '11': {'': {'a': '90', 'note': '240 ÷ 8 × 3'}},
          '12': {'a': {'a': 'Line graph (it shows change over time)'}, 'b': {'a': 'Pie chart (it shows parts of a whole)'}, 'c': {'a': 'Dual bar chart (it compares two groups side by side)'}},
          '130': {'a': {'a': 'The vertical axis starts at 50, not 0, so the bars are 2 and 6 squares tall.'}, 'b': {'a': '4', 'note': '56 − 52'}, 'c': {'a': 'Start the vertical axis at 0.'}},
          '14': {'a': {'a': '2'}, 'b': {'a': '2.5', 'note': '1, 2, 2, 2, 3, 4, 5, 5'}, 'c': {'a': '3', 'note': '24 ÷ 8'}, 'd': {'a': '4', 'note': '5 − 1'}},
          '15': {'a': {'a': 'Team A (higher mean)'}, 'b': {'a': 'Team B, because its range is smaller'}},
          '16': {'a': {'a': '1 °C', 'note': '5 ÷ 5'}, 'b': {'a': '7 °C', 'note': '4 − (−3)'}},
          '170': {'a': {'a': '17', 'note': '5 × 13 − 4 × 12 = 65 − 48. M1 for 48 or 65 seen'}, 'b': {'a': '25', 'note': '6 × 15 − 65 = 90 − 65'}}}

os.makedirs(OUT, exist_ok=True)
for paper, key in ((u9, k9), (u10, k10), (u11, k11), (u12, k12), (u13, k13), (u14, k14), (u15, k15), (u16, k16)):
    i = 0; nk = {}   # number the questions in order; the key follows its question
    for s in paper['sections']:
        for q in s['qs']: i += 1; nk[str(i)] = key[str(q['n'])]; q['n'] = i
    key = nk
    parts = {(str(q['n']), p.get('l', '')): p['m'] for s in paper['sections'] for q in s['qs'] for p in q['parts']}
    keyparts = {(n, l) for n, d in key.items() for l in d}
    assert set(parts) == keyparts, (paper['unit'], set(parts) ^ keyparts)
    assert all(v.get('a') for d in key.values() for v in d.values()), paper['unit']
    assert all(s['qs'][-1].get('hard') and sum(q.get('hard', False) for q in s['qs']) == 1 for s in paper['sections']), paper['unit']   # one ★, last in each section
    ns = [q['n'] for s in paper['sections'] for q in s['qs']]; assert ns == list(range(1, len(ns) + 1)), ns
    total = sum(parts.values()); assert 38 <= total <= 56 and 16 <= len(ns) <= 24, (paper['unit'], total, len(ns))
    json.dump(paper, open(f"{OUT}/{paper['unit']}.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'unit': paper['unit'], 'answers': key}, open(f"{OUT}/{paper['unit']}.key.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    print(paper['unit'], len(ns), 'questions', total, 'marks')
