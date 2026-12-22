import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit09')

def frame(x, y, n, s=38):   # a ten frame with n dots
    return [[R(x + i % 5 * s, y + i // 5 * s, s, s, '#fff', sw=2), C(x + i % 5 * s + s / 2, y + i // 5 * s + s / 2, s * .32, INK) if i < n else ''] for i in range(10)]

E_.section('Counting to 20')
E_.q('Count the stars.', part(1, 'How many stars are there?', '13'), pic=many(('star', 13), per=10, size=40), alt='A row of ten stars and a shorter row of stars under it.')
E_.q('These are two ten frames.', part(1, 'Draw dots to show 17.', '17 dots: the first frame full (10) and 7 dots in the other', 'Any 17 dots, one dot in a box.', none=True), pic=draw(500, 100, frame(20, 10, 0), frame(280, 10, 0)), alt='Two empty ten frames.')
E_.q('Each number is ten and some more.', part(2, 'Fill in the table.', '12: 2; 19: 9; 15: 5', '2 marks for all three. 1 mark for two.', table=(['Number', 'Ten and how many more?'], [['12', ''], ['19', ''], ['15', '']])))
pos = [(345, 25), (385, 18), (430, 30), (470, 22), (360, 62), (405, 58), (450, 68), (340, 98), (385, 95), (430, 105), (470, 90), (355, 135), (400, 132), (445, 140)]
E_.q('Look at P, Q and R.', part(1, 'Which two show the same number?\nWrite two letters.', 'P and R', 'Both show 15.'), part(1, 'How many more does Q need\nto show the same?', '1', 'Q shows 14.'),
     pic=draw(500, 190, [R(15 + i % 5 * 26, 20 + i // 5 * 26, 26, 26, LBL if i < 10 else YEL, sw=1.5) for i in range(15)], frame(165, 20, 10, 30), frame(165, 90, 4, 30), [C(x, y, 11, INK) for x, y in pos], C(370, 117, 11, INK), T(80, 182, 'P', size=22, w=700), T(240, 182, 'Q', size=22, w=700), T(405, 182, 'R', size=22, w=700)),
     alt='P is rows of joined cubes. Q is two ten frames with dots. R is loose dots.', hard=True)
E_.section('Counting, comparing, ordering and estimating')
E_.q('Here are four number cards.', part(2, 'Write 1, 2, 3, 4 in the boxes.\nStart with the smallest.', '16: 3; 9: 1; 20: 4; 12: 2', '2 marks for all four. 1 mark for two right.', order=['16', '9', '20', '12']))
beads = [(x + (13 if j % 2 else 0), 62 + j * 34) for j in range(4) for x in (195, 231, 267, 303)][:16] + [(213, 198), (262, 200), (300, 196)]
E_.q('Look at the jar of beads.\nDo not count them.', part(1, 'About how many beads are there?\nPut a ring round one.', '20', 'There are 19 beads. Only 20 is close.', ring=['1', '3', '5', '20', '50']), pic=draw(500, 232, R(170, 28, 160, 190, '#F4FAFF', sw=3, rx=22), R(190, 8, 120, 20, ORA, sw=2.5, rx=4), [C(x, y, 13, RED2, sw=2) for x, y in beads]), alt='A jar full of round beads.')
line = lambda y: [L(15, y, 485, y, sw=2.5)] + [[L(25 + i * 22.5, y - 8, 25 + i * 22.5, y + 8, sw=2), T(25 + i * 22.5, y + 34, str(i), size=19, w=600) if i % 5 == 0 else ''] for i in range(21)]
E_.q('Look at the number line.', part(1, 'Draw an arrow to 14.', 'an arrow to the 4th mark after 10 (one before 15)', none=True), part(1, 'Write the number one less than 14.', '13'), pic=draw(500, 110, line(55)), alt='A number line with marks for each number. Only 0, 5, 10, 15 and 20 are written.')
E_.q('Zara has more shells than Mia.\nZara has fewer shells than Lan.', part(1, 'How many shells can Zara have?', '15 or 16', 'Accept 15 or 16 (or both).'), table=(['Child', 'Shells'], [['Mia', '14'], ['Lan', '17'], ['Zara', '?']]), hard=True)
E_.section('Number patterns')
E_.q('Count in twos.', part(2, 'Write the missing numbers.', '8, 14, 18', '2 marks for all three. 1 mark for two.', none=True), pic=track(2, 20, hide=(8, 14, 18), step=2), alt='A number track counting in twos with three empty boxes.')
E_.q('Look at the pattern.', part(2, 'Draw the next two shapes.', 'a triangle, then a circle', '1 mark for each shape in the right order. No colour needed.', none=True), pic=pattern('circle', 'circle', 'triangle', 'triangle', 'circle', 'circle', 'triangle', gaps=2), alt='A row of circles and triangles, then two empty boxes.')
E_.q('Tom starts at 1.\nTom counts on in twos.', part(1, 'Write the next three numbers.\n1,  3,  5,  ☐  ☐  ☐', '7, 9, 11', 'All three for the mark.', none=True), part(1, 'Tom keeps counting.\nRing two numbers Tom will say.', '13 and 17', 'Both and no other.', ring=['12', '13', '16', '17', '18']), hard=True)
E_.save()
