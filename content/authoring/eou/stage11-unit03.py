import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit03')
lab = lambda x, y, t: T(x, y, t, size=22, w=700)
E_.section('Halves of a shape')
E_.q('Some shapes are cut into halves.', part(2, 'Put a ring round those shapes.', 'P, R and T', '2 marks for all three and no other. 1 mark for two.', none=True),
     pic=draw(520, 135, C(52, 55, 42, '#fff', sw=3), L(52, 13, 52, 97, sw=3), R(112, 20, 74, 74, '#fff', sw=3), L(134, 20, 134, 94, sw=3),
              R(204, 30, 96, 56, '#fff', sw=3), L(204, 58, 300, 58, sw=3), C(360, 55, 42, '#fff', sw=3), [L(360, 55, x, y, sw=3) for x, y in ((360, 13), (396, 76), (324, 76))],
              R(426, 18, 78, 78, '#fff', sw=3), L(426, 18, 504, 96, sw=3), [lab(x, 125, t) for x, t in zip((52, 149, 252, 360, 465), 'PQRST')]), alt='Five shapes marked P to T, each cut by straight lines.')
E_.q('Here are three shapes.', part(2, 'Draw one line on each to make halves.', 'any one straight line on each shape that makes two parts of the same size', '2 marks for all three. 1 mark for two. Judge by eye.', none=True),
     pic=draw(500, 160, R(20, 25, 110, 110, '#fff', sw=3), R(165, 45, 170, 70, '#fff', sw=3), C(430, 80, 60, '#fff', sw=3)), alt='A square, a long rectangle and a circle with no lines inside.')
E_.q('This is one half of a circle.', part(1, 'Draw the other half.', 'a curve on the left that makes a whole circle', 'It need not be perfect. It must be about the same size.', none=True),
     part(1, 'How many halves make 2 circles? ☐', '4', none=True), pic=draw(300, 200, path('M150 20 A80 80 0 0 1 150 180 Z', '#FFE08A', sw=3.5)), alt='Half of a circle.')
E_.q('Kim wants half of this shape coloured.', part(1, 'Colour more squares to make half.', '1 more square (4 of the 8 squares coloured)', 'Any one white square.', none=True),
     part(1, 'How many squares stay white? ☐', '4', none=True), pic=grid_shape([(0, 0), (1, 0), (0, 1)], 4, 2, size=75), alt='A shape made of eight equal squares. Some squares are coloured.', hard=True)

E_.section('Half of a group')
E_.q('Huy and Mia share these fish equally.', part(1, 'Draw a ring round half the fish.', 'a ring round any 4 fish', none=True), part(1, 'Half of 8 is ☐.', '4', none=True),
     pic=many(('fish', 8), per=4, size=70), alt='Fish in two rows.')
E_.q('Two children share things equally.', part(2, 'Write how many each child gets.', 'pears 2, shells 3, pegs 5', '2 marks for all three. 1 mark for two.', table=(['To share', 'Each child gets'], [['4 pears', ''], ['6 shells', ''], ['10 pegs', '']])))
plate = lambda x, t: [E(x, 85, 105, 60, '#EEF4FC', sw=3), lab(x, 175, t)]
E_.q('Sam has 8 cherries and 2 plates.', part(1, 'Draw half of them on each plate.', '4 small circles on each plate', none=True), part(1, 'How many are on one plate? ☐', '4', none=True),
     pic=draw(500, 185, plate(125, 'K'), plate(375, 'L')), alt='Two empty plates marked K and L.')
bowl = lambda x, n, t: [[art('pear', x - 66 + i % 4 * 44, 90 - i // 4 * 48, 44) for i in range(n)], path(f'M{x - 100} 115 Q{x} 205 {x + 100} 115 Z', '#DCE6F2', sw=3), lab(x, 195, t)]
E_.q('The bowls must each have half.', part(1, 'How many pears go from K to L? ☐', '2', none=True), part(1, 'Then how many are in each bowl? ☐', '5', none=True),
     pic=draw(500, 205, bowl(125, 7, 'K'), bowl(375, 3, 'L')), alt='Bowl K has more pears than bowl L.', hard=True)
E_.save()
