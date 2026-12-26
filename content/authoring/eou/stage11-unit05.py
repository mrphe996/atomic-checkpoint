import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit05')
row = lambda name, n, x, y, gap=50, s=46: [art(name, x + i * gap, y, s) for i in range(n)]
E_.section('Addition as combining')
pond = lambda x, n: [E(x, 90, 112, 78, '#DCEBFA', sw=3), [art('frog', x - 55 + i % 3 * 55 , 68 + i // 3 * 50, 50) for i in range(n)]]
E_.q('The frogs all jump into one pond.', part(2, 'Finish the number sentence.\n☐ + ☐ = ☐', '3 + 5 = 8 (5 + 3 = 8 is also right)', '1 mark for 3 and 5. 1 mark for 8.', none=True),
     pic=draw(500, 180, pond(125, 3), pond(375, 5)), alt='Two ponds with frogs in each.')
E_.q('Two numbers can make 10.', part(2, 'Draw lines to make 10.\nOne number is not needed.', '9 and 1; 6 and 4; 5 and 5; 8 and 2', '2 marks for all four. 1 mark for two or three.', match=(['9', '6', '5', '8'], ['5', '2', '1', '7', '4'])))
dom = lambda x, a, b, t: [R(x, 10, 140, 76, '#fff', sw=3, rx=8), L(x + 70, 10, x + 70, 86, sw=2), [C(x + ox + dx, 48 + dy, 6, '#222') for ox, n in ((35, a), (105, b)) for dx, dy in {0: [], 1: [(0, 0)], 2: [(-15, -15), (15, 15)], 3: [(-18, -18), (0, 0), (18, 18)], 4: [(-16, -16), (16, -16), (-16, 16), (16, 16)], 5: [(-18, -18), (18, -18), (0, 0), (-18, 18), (18, 18)], 6: [(-16, -20), (16, -20), (-16, 0), (16, 0), (-16, 20), (16, 20)]}[n]], T(x + 70, 115, t, size=22, w=700)]
E_.q('Add the dots on each domino.', part(1, 'Domino K has ☐ dots.', '6', none=True), part(1, 'Domino L has ☐ dots.', '7', none=True), part(1, 'Domino M has ☐ dots.', '9', none=True),
     pic=draw(500, 125, dom(10, 4, 2, 'K'), dom(180, 1, 6, 'L'), dom(350, 5, 4, 'M')), alt='Three dominoes K, L and M with dots on both halves.')
nest = lambda x, t: [path(f'M{x - 105} 45 Q{x} 175 {x + 105} 45 Z', '#E8CFA0', sw=3), path(f'M{x - 80} 75 Q{x} 105 {x + 80} 75', 'none', '#9B7430', sw=2), T(x, 150, t, size=22, w=700)]
E_.q('Zara puts 9 eggs into two nests.\nNest K gets 1 more egg than L.', part(1, 'Draw the eggs in the nests.', '5 eggs in K and 4 eggs in L', 'Any simple circles count as eggs.', none=True),
     part(1, 'Write your sum. ☐ + ☐ = 9', '5 + 4 (4 + 5 is also right)', '', none=True), pic=draw(500, 165, nest(130, 'K'), nest(370, 'L')), alt='Two empty nests marked K and L.', hard=True)

E_.section('Subtraction as take away')
E_.q('Here are 9 balloons. 4 balloons pop.', part(1, 'Cross out the balloons that pop.', 'any 4 balloons crossed out', none=True), part(1, '9 − 4 = ☐', '5', none=True),
     pic=draw(500, 95, row('balloon', 9, 30, 47, 55, 75)), alt='A row of balloons.')
E_.q('Start at 8. Jump back 6.', part(1, 'Draw the jumps on the line.', '6 jumps of one back from 8 to 2 (or one big jump)', none=True), part(1, 'Where do you land? ☐', '2', none=True),
     pic=draw(500, 100, L(15, 60, 485, 60, sw=3), [[L(30 + i * 44, 50, 30 + i * 44, 70, sw=2.5), T(30 + i * 44, 95, str(i), size=21, w=600)] for i in range(11)]), alt='A number line from 0 to 10.')
E_.q('Work out these take aways.', part(2, 'Write each answer in the table.', '7 − 3 = 4; 10 − 5 = 5; 6 − 0 = 6', '2 marks for all three. 1 mark for two.', table=(['Take away', 'Answer'], [['7 − 3', ''], ['10 − 5', ''], ['6 − 0', '']])))
E_.q('A bus has 7 children.\nThen 3 get off and 2 get on.', part(1, 'How many after 3 get off? ☐', '4', none=True), part(1, 'How many are on the bus now? ☐', '6', 'If the first answer is wrong, accept that number plus 2.', none=True),
     pic=draw(300, 130, art('bus', 150, 65, 150)), alt='A bus.', hard=True)
E_.save()
