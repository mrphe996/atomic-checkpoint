import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit12')
E_.section('Mass and capacity')
E_.q('Look at the balance.', part(1, 'Which thing is heavier?', 'the banana', 'The heavier side goes down.'), pic=balance_scale('apple', 'banana', tilt=-1), alt='A balance with an apple on one side and a banana on the other. The banana side is lower.')
glass = lambda x, t: [path(f'M{x} 15 L{x + 12} 170 H{x + 98} L{x + 110} 15', '#fff', sw=3.5), T(x + 55, 205, t, size=24, w=700)]
E_.q('Here are three glasses.', part(2, 'Draw water in the glasses.\nMake P full.\nMake Q half full.\nLeave R empty.', 'P: water to the top; Q: water about half way up; R: nothing', '2 marks for all three glasses. 1 mark for two.', none=True), pic=draw(500, 215, glass(40, 'P'), glass(195, 'Q'), glass(350, 'R')), alt='Three empty glasses called P, Q and R.')
E_.q('Think how much each one holds.', part(2, 'Write 1, 2, 3, 4 in the boxes.\n1 holds the least.', 'spoon 1, cup 2, bucket 3, bath 4', '2 marks for all four. 1 mark for two right.', order=['@bucket', '@spoon', '@bath', '@cup']))
E_.q('A jug holds 8 cups of water.\nTom pours in 4 cups.', part(1, 'Draw the water in the jug.', 'water about half way up', 'The top of the water is near the middle line or half way.', none=True), part(1, 'How many more cups will fill it?', '4'),
     pic=draw(500, 240, path('M160 20 L170 220 H330 L340 20', '#fff', sw=4), path('M338 60 C420 60 420 170 331 175', 'none', sw=8), [L(170 - 0, 220 - i * 25, 195, 220 - i * 25, sw=2) for i in range(1, 8)]), alt='An empty jug with marks up one side.', hard=True)
E_.section('How do we measure?')
E_.q('What do we measure with?', part(2, 'Draw lines to the right tool.', 'how long – ruler; how heavy – scales; how much it holds – cup', '2 marks for all three. 1 mark for one.', match=(['how long', 'how heavy', 'how much it holds'], ['@cup', '@ruler', '@weighscale'])))
cube = lambda n, y, x0=20: [R(x0 + i * 46, y, 46, 40, YEL if i % 2 else '#fff', sw=2) for i in range(n)]
E_.q('Use the cubes.', part(1, 'Draw a line 7 cubes long.\nStart at the arrow.', 'a line from the arrow to the end of the 7th cube', none=True), pic=draw(500, 120, arrow(20, 8, 20, 55, sw=4), cube(10, 60)), alt='A row of ten cubes with an arrow at the left end.')
strip = lambda y, n, c, t: [T(18, y + 27, t, size=24, w=700), R(40, y, n * 44, 34, c, sw=2.5, rx=6), [R(40 + i * 44, y + 40, 44, 34, '#fff', sw=2) for i in range(n)]]
E_.q('Count the cubes under each ribbon.', part(2, 'How many cubes long is each one?', 'P: 8; Q: 5; R: 10', '2 marks for all three. 1 mark for two.', table=(['Ribbon', 'Cubes'], [['P', ''], ['Q', ''], ['R', '']])), pic=draw(500, 290, strip(5, 8, RED2, 'P'), strip(100, 5, LBL, 'Q'), strip(195, 10, GRE, 'R')), alt='Three ribbons, P, Q and R, each above a row of cubes.')
E_.q('Lan says: "The rope is 9 cubes long."', part(1, 'How long is the rope really?\n☐ cubes', '6', none=True), part(1, 'Say why Lan is wrong.\nCount from where the rope ▭.', 'starts', 'Accept "begins".', none=True),
     pic=draw(500, 150, path('M158 50 C200 20 230 80 270 50 S350 20 392 50', 'none', '#B07A35', sw=12), [L(158, 30, 158, 80, sw=2, dash='5 4'), L(392, 30, 392, 80, sw=2, dash='5 4')], [[R(41 + i * 39, 80, 39, 36, '#fff', sw=2), T(60 + i * 39, 142, str(i + 1), size=20, w=600)] for i in range(11)]), alt='A rope above a row of numbered cubes. The rope starts some way along the row.', hard=True)
E_.save()
