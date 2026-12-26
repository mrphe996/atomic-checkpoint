import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit15')
F = '#FFF6DC'
heart = lambda x: path(f'M{x} 150 C{x - 100} 80 {x - 60} 10 {x} 55 C{x + 60} 10 {x + 100} 80 {x} 150 Z', F, sw=4)
E_.section('Reflection')
E_.q('Each shape has one mirror line.', part(2, 'Draw the mirror line on each shape.', 'heart: up and down the middle; arrow: across the middle; kite: up and down the middle', '2 marks for all three. 1 mark for two.', none=True),
     pic=draw(520, 180, heart(90), poly([(195, 65), (265, 65), (265, 30), (330, 90), (265, 150), (265, 115), (195, 115)], F, sw=4), poly([(430, 15), (490, 70), (430, 170), (370, 70)], F, sw=4)), alt='A heart, an arrow pointing right and a kite shape.')
E_.q('Is each dashed line a mirror line?', part(2, 'Write yes or no in each box.', 'K: yes; L: no; M: no', '2 marks for all three. 1 mark for two.', table=(['Shape', 'Mirror line?'], [['K', ''], ['L', ''], ['M', '']])),
     pic=draw(520, 190, heart(90), L(90, 5, 90, 156, sw=3, dash='8 6'), R(190, 45, 150, 90, F, sw=4), L(180, 39, 350, 141, sw=3, dash='8 6'), poly([(430, 20), (490, 150), (370, 150)], F, sw=4), L(355, 95, 505, 95, sw=3, dash='8 6'), [T(x, 186, t, size=24, w=700) for x, t in [(90, 'K'), (265, 'L'), (430, 'M')]]), alt='K is a heart with a dashed line up and down. L is a rectangle with a dashed line from corner to corner. M is a triangle with a dashed line across.')
E_.q('The dashed line is a mirror line.', part(2, 'Colour squares to make the reflection.', 'right of the line: three squares in the 2nd row; one square in the 3rd and in the 4th row, next to the line', 'Count squares from the line: 2nd row from the top 1st, 2nd and 3rd; 3rd and 4th rows 1st only. 2 marks all 5 right and no more. 1 mark for 3 or 4 right.', none=True),
     pic=grid_shape([(1, 1), (2, 1), (3, 1), (3, 2), (3, 3)], 8, 5, mirror=4, size=45), alt='A grid with five coloured squares on the left of a dashed line. The right side is empty.')
def grid(cells, s=48):
    return draw(5 * s + 20, 6 * s + 20, [R(10 + c * s, 10 + r * s, s, s, LBL if (c, r) in cells else '#fff', '#999', sw=1.5) for r in range(6) for c in range(5)], L(2, 10 + 3 * s, 5 * s + 18, 10 + 3 * s, '#C0392B', sw=4, dash='9 6'))
E_.q('Tom drew a reflection under the dashed line.\nOne square is in the wrong place.', part(1, 'Put a cross on the wrong square.', 'the square under the line in the 2nd row down, 4th column', 'It is the coloured square that sticks out on its own on the right.', none=True), part(1, 'Colour the square that Tom needs.', 'the square just under the line, in the 4th column', 'It is just below the coloured square that is 4th from the left.', none=True),
     pic=grid([(1, 0), (1, 1), (1, 2), (2, 2), (3, 2), (1, 5), (1, 4), (1, 3), (2, 3), (3, 4)]), alt='A grid with a dashed line across the middle. There are coloured squares above and below the line.', hard=True)
E_.section('Turns and movement')
def flag(x, y, a):
    c, s = round(math.cos(math.radians(a))), round(math.sin(math.radians(a)))
    P_ = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    return [L(*P_(0, 40), *P_(0, -40), sw=5), poly([P_(0, -40), P_(36, -26), P_(0, -12)], INK, sw=2), C(x, y, 5, '#fff', sw=2)]
def opt(x, a, t): return [R(x, 10, 100, 110, '#fff', '#999', sw=1.5, rx=8), flag(x + 50, 65, a), T(x + 50, 150, t, size=24, w=700)]
E_.q('Here is a flag. P, Q, R and S show turns.', part(1, 'Which shows the flag after a quarter turn clockwise?', 'R'), part(1, 'Which shows the flag after a half turn?', 'P'),
     pic=draw(610, 165, opt(5, 0, 'start'), L(125, 5, 125, 160, sw=3), opt(140, 180, 'P'), opt(260, 270, 'Q'), opt(380, 90, 'R'), opt(500, 0, 'S')), alt='A flag pointing up with its cloth to the right. Four more pictures show the flag turned in different ways.')
E_.q('Order the turns by size.', part(2, 'Write 1 for the smallest and 4 for the biggest.', '4, 1, 3, 2 (from top to bottom)', '2 marks all correct. 1 mark if two are correct.', order=['a whole turn', 'a quarter turn', 'a three-quarter turn', 'a half turn']))
g = lambda c, r: (43 + c * 66, 43 + r * 66)
E_.q('A robot faces up. It goes forward 2 squares.\nIt turns right a quarter. Then forward 3.', part(1, 'Which thing does the robot reach?', 'the ball'), part(1, 'Now the robot wants to reach the flower.\nFinish: Turn ▭ and go forward 2.', 'left', 'Accept: anticlockwise, a quarter turn left.', none=True),
     pic=draw(350, 350, [R(10 + c * 66, 10 + r * 66, 66, 66, '#fff', '#777', sw=1.5) for r in range(5) for c in range(5)], art('robot', 38, 310, 54), arrow(66, 328, 66, 284, sw=5, head=13), art('ball', *g(3, 2), 70), art('flower', *g(3, 0), 56), art('star', *g(2, 2), 52), art('leaf', *g(0, 1), 52)), alt='A grid with a robot in the bottom left square. A ball, a star, a leaf and a flower are in other squares.')
E_.q('Zara turns a quarter turn left three times.', part(1, 'Write one turn that ends the same way.', 'a quarter turn right', 'Accept: a quarter turn clockwise. A three-quarter turn left is also right.'), part(1, 'She wants to face the start again.\nHow many more quarter turns?', '1'), hard=True)
E_.save()
