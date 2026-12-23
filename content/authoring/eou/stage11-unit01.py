import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit01')
row = lambda name, n, x, y, gap=58, s=52: [art(name, x + i * gap, y, s) for i in range(n)]

E_.section('Counting sets of objects')
E_.q('Count the animals in the garden.', part(1, 'How many snails are there? ☐', '6', none=True), part(1, 'How many ladybirds are there? ☐', '9', none=True),
     pic=many(('snail', 6), ('ladybird', 9), per=5, size=56), alt='A group of snails and, under it, a group of ladybirds.')
mix = [('star', 45, 45), ('leaf', 135, 75), ('star', 225, 35), ('star', 320, 80), ('leaf', 420, 40), ('leaf', 60, 130), ('star', 160, 160), ('star', 260, 130), ('leaf', 355, 165), ('star', 455, 135), ('star', 75, 215), ('leaf', 230, 210)]
E_.q('Stars and leaves are all mixed up.', part(1, 'Count only the stars. ☐', '7', none=True), part(1, 'How many things are not stars? ☐', '5', 'These are the leaves.', none=True),
     pic=draw(500, 245, [art(a, x, y, 54) for a, x, y in mix]), alt='Stars and leaves spread out in a box, mixed together.', hard=True)

E_.section('Say, read and write numbers to 10')
box = lambda x, y, t, s=46: [R(x, y, s, s, '#EEF4FC' if t != '' else '#fff', sw=2), T(x + s / 2, y + s / 2 + 8, str(t), size=23, w=700) if t != '' else '']
E_.q('Here is a number track.', part(2, 'Write the four missing numbers.', '0, 4, 7, 9 (in that order, left to right)', '2 marks for all four. 1 mark for two or three.', none=True),
     pic=draw(520, 62, [box(7 + i * 46, 8, '' if i in (0, 4, 7, 9) else i) for i in range(11)]), alt='A number track of eleven boxes. Some boxes are empty.')
stone = lambda i, t: [E(40 + i * 73, 80 - (i % 2) * 30, 33, 26, '#DCE6D8' if t != '' else '#fff', sw=2.5), T(40 + i * 73, 89 - (i % 2) * 30, str(t), size=24, w=700) if t != '' else '']
E_.q('A frog jumps back one each time.', part(2, 'Write the numbers on the empty stones.', '5, 4, 2, 1, 0 (left to right)', '2 marks for all five. 1 mark for three or four.', none=True),
     part(1, 'How many jumps from 6 to 3? ☐', '3', none=True),
     pic=draw(520, 115, [stone(i, t) for i, t in enumerate([6, '', '', 3, '', '', ''])]), alt='Seven stepping stones. Two stones have numbers. The others are empty.', hard=True)

E_.section('Comparing numbers')
E_.q('Look at the cups and spoons.', part(1, 'How many more spoons than cups? ☐', '3', none=True), part(1, 'Finish: There are ▭ cups than spoons.', 'fewer', 'Accept "less".', none=True),
     pic=draw(500, 150, row('cup', 5, 36, 38), row('spoon', 8, 36, 112)), alt='A row of cups above a row of spoons.')
E_.q('Noor has 5 stickers.\nSam has more than Noor.\nSam has fewer than 8.', part(2, 'Ring each number Sam can have.', '6 and 7', '2 marks for 6 and 7 only. 1 mark for one of them, or for both with one wrong number.', ring=['3', '4', '5', '6', '7', '8', '9']), hard=True)

E_.section('Number words')
E_.q('Read the number words.', part(2, 'Draw lines from words to numbers.\nOne number is not needed.', 'seven – 7; three – 3; ten – 10; eight – 8', '2 marks for all four. 1 mark for two or three.', match=(['seven', 'three', 'ten', 'eight'], ['8', '10', '5', '7', '3'])))
E_.q('The label on the basket says nine.', part(1, 'Draw more apples so the label is true.', '3 more apples (9 in the basket)', 'Any simple circles count as apples.', none=True),
     part(1, 'Write the word for one less than nine.', 'eight', 'Spelling need not be perfect. The number 8 alone gets no mark.'),
     pic=draw(500, 200, path('M20 30 L45 165 L375 165 L400 30', '#F3DDB0', sw=4), row('apple', 6, 62, 130, 58, 52), R(405, 80, 88, 50, '#fff', sw=2.5), T(449, 114, 'nine', size=28, w=700)), alt='A basket with some apples in it and a label with a number word.', hard=True)

E_.section('Odd and even numbers')
E_.q('Here are some socks.', part(1, 'Draw a ring round each pair.', '3 rings, 2 socks in each, 1 sock left over', none=True), part(1, 'Finish: 7 is an ▭ number.', 'odd', none=True),
     pic=draw(500, 90, [path(f'M{30 + i * 68} 10 h24 v40 l18 12 q10 16 -8 20 q-12 2 -34 -20 Z', '#9DC3F2', sw=3) for i in range(7)]), alt='A row of socks.')
house = lambda i: (lambda x, y: [poly([(x, y + 30), (x + 42, y), (x + 84, y + 30)], '#F19A9A', sw=2.5), R(x + 4, y + 30, 76, 70, '#FFF6DC', sw=2.5), T(x + 42, y + 53, str(i + 1), size=22, w=700), R(x + 27, y + 62, 30, 38, '#fff', sw=2)])(10 + i % 5 * 100, 8 + i // 5 * 115)
E_.q('Houses with even numbers get red doors.', part(2, 'Colour the doors of those houses red.', 'doors 2, 4, 6, 8, 10', '2 marks for these five only. 1 mark for three or four right with no more than one wrong.', none=True),
     part(1, 'Write an odd number between 6 and 10.', '7 or 9'), pic=draw(510, 232, [house(i) for i in range(10)]), alt='Ten houses with the numbers 1 to 10. Each house has a white door.', hard=True)
E_.save()
