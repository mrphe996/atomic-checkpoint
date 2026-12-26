import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit03')
E_.section('Length')
E_.q('We use centimetres or metres.', part(2, 'Write cm or m in each box.', 'key: cm; swimming pool: m; carrot: cm; football field: m', '2 marks for all four. 1 mark for two or three.', table=(['To measure the length of', 'cm or m?'], [['a key', ''], ['a swimming pool', ''], ['a carrot', ''], ['a football field', '']])))
E_.q('Think about the real things.', part(2, 'Put a ring round the three things longer than 1 metre.', 'bus, door, car', '2 marks for all three and no other. 1 mark for two of them.', ring=['@spoon', '@bus', '@key', '@door', '@leaf', '@car']))
E_.q('Look at the four lengths.', part(2, 'Write 1, 2, 3, 4 in the boxes.\nStart with the shortest.', '1 m is 3, 45 cm is 1, 2 m is 4, 90 cm is 2', '2 marks for all four. 1 mark if the shortest and longest are right.', order=['1 m', '45 cm', '2 m', '90 cm']))
E_.q('Lan lays two sticks end to end.\nOne is 40 cm and one is 35 cm.', part(1, 'How long are the two sticks together?', '75 cm', 'Accept 75.', unit='cm'), part(1, 'How much more is needed to make 1 metre?', '25 cm', '1 metre is 100 cm. Give this mark if it is right for the length above.', unit='cm'),
     pic=draw(520, 105, R(20, 25, 200, 24, ORA, sw=2.5), R(220, 25, 175, 24, GRE, sw=2.5), T(120, 80, '40 cm', size=24, w=700), T(307, 80, '35 cm', size=24, w=700), L(20, 10, 20, 60, sw=2), L(520 - 2, 10, 518, 60, sw=2, dash='6 5'), T(458, 45, '?', size=34, w=700)), alt='Two sticks end to end, 40 cm and 35 cm, then a gap with a question mark up to a dashed line.', hard=True)
E_.section('Drawing and measuring lines')
E_.q('Look at the two strips.', part(1, 'How long is the red strip?', '9 cm', 'Accept 9.', unit='cm'), part(1, 'How much longer is the red strip than the blue?', '4 cm', '9 − 5 = 4. Accept 4.', unit='cm'), pic=measure(('red', 0, 9), ('blue', 0, 5)), alt='A red strip and a blue strip above a ruler. Both start at 0.')
E_.q('The green strip does not start at 0.', part(1, 'How long is the green strip?', '8 cm', 'It goes from 3 to 11. Count the spaces. Accept 8.', unit='cm'), pic=measure(('green', 3, 11), cm=12), alt='A green strip above a ruler. It starts at 3 and ends at 11.')
E_.q('Use your own ruler.', part(1, 'Draw a line 7 cm long. Start at the dot.', 'a straight line 7 cm long', 'Measure it. Allow a little more or less (2 mm).', none=True),
     pic=draw(600, 80, C(30, 40, 7, INK)), alt='A dot on the left with empty space to the right.')
E_.q('Draw a strip above the ruler.', part(1, 'Start at 2. Make it 6 cm long.', 'a strip or line from 2 to 8', 'It must start at 2 and end at 8.', none=True), part(1, 'At which number does your strip end?', '8'),
     pic=draw(580, 110, ruler(40, 50, cm=12, px_cm=40, mm=False)), alt='An empty ruler from 0 to 12 with space above it.')
E_.q('Tom says, "The blue strip is longer.\nIt ends further along."', part(2, 'Write how long each strip is.', 'red 7 cm; blue 6 cm', '1 mark for each.', table=(['Strip', 'Length in cm'], [['red', ''], ['blue', '']])), part(1, 'Is Tom right? Say why.', 'No. The red strip is longer: 7 cm is more than 6 cm.', 'Needs "No" and a reason. Also accept: blue does not start at 0 / it starts later.', lines=1),
     pic=measure(('red', 2, 9), ('blue', 5, 11), cm=12), alt='Two strips above a ruler. The red strip goes from 2 to 9. The blue strip goes from 5 to 11.', hard=True)
E_.save()
