import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit11')
def corner(x, a0, a, t):
    p = lambda d: (x + 55 * math.cos(math.radians(d)), 90 - 55 * math.sin(math.radians(d)))
    return [L(x, 90, *p(a0), sw=4), L(x, 90, *p(a0 + a), sw=4), C(x, 90, 4, INK), T(x, 180, t, size=24, w=700)]
E_.section('Angles and turns')
E_.q('Look at these five angles.', part(2, 'Put a ring round the three right angles.', 'P, R and T', '2 marks for all three and no other. 1 mark for two of them.', ring=['P', 'Q', 'R', 'S', 'T']),
     pic=draw(650, 195, corner(40, 0, 90, 'P'), corner(170, 20, 45, 'Q'), corner(325, 45, 90, 'R'), corner(440, 0, 140, 'S'), corner(590, 90, 90, 'T')), alt='Five angles with the letters P, Q, R, S and T.')
E_.q('Mai draws a house shape.', part(1, 'How many right angles are inside this shape?', '2', 'Only the two bottom corners are square corners.'), part(1, 'Draw a shape with 4 right angles.', 'a square or a rectangle', 'The corners should look square. Lines need not be perfect.', none=True),
     pic=draw(460, 200, poly([(40, 185), (40, 90), (115, 45), (190, 90), (190, 185)], '#FFF6DC', sw=4)), alt='A house shape with five straight sides, with empty space next to it for drawing.')
E_.q('Kofi stands in the middle and faces the tree.', part(1, 'Kofi makes a quarter turn clockwise.\nWhat does Kofi face now?', 'the car'), part(1, 'Then Kofi makes a half turn.\nWhat does Kofi face now?', 'the ball', 'From the car, a half turn faces the opposite side.'),
     pic=draw(400, 330, art('tree', 200, 45, 85), art('car', 345, 170, 90), art('house', 200, 285, 80), art('ball', 55, 170, 75), art('boy', 200, 180, 90), arrow(200, 128, 200, 95, sw=5, head=14)), alt='A child in the middle with an arrow pointing to a tree. A car is on the right, a house is below and a ball is on the left.')
def wheel(x, dot, t):
    return [C(x, 90, 70, '#fff', sw=4), C(x, 90, 6, INK), L(x - 70, 90, x + 70, 90, '#999', sw=1.5), L(x, 20, x, 160, '#999', sw=1.5), C(x, 38, 14, INK) if dot else '', T(x, 195, t, size=24, w=700)]
E_.q('Wheel P has a black dot at the top.', part(1, 'It makes a three-quarter turn clockwise.\nDraw the dot on wheel Q.', 'the dot on the left side of wheel Q', none=True),
     part(1, 'Turning anticlockwise can put the dot there too.\nFinish: It needs a ▭ turn.', 'quarter', 'Accept: a quarter turn, 1/4.', none=True), pic=draw(420, 210, wheel(100, True, 'P'), wheel(320, False, 'Q')), alt='Two wheels. Wheel P has a dot at the top. Wheel Q has no dot.', hard=True)
E_.section('Circles')
E_.q('Look at the circle.', part(1, 'Which letter is at the centre?', 'M'), part(1, 'Which letter is on the edge?', 'K'), part(1, 'Draw a line from K through the centre.\nStop at the other edge.', 'a straight line from K through M to the other side of the circle', 'It should pass through the dot at M.', none=True),
     pic=draw(300, 250, C(150, 125, 110, '#fff', sw=4), [[C(x, y, 7, INK), T(x + dx, y + dy, t, size=24, w=700)] for x, y, t, dx, dy in [(150, 125, 'M', 24, 8), (72.2, 47.2, 'K', -22, -2), (185, 180, 'L', 22, 8), (100, 150, 'N', -24, 8)]]), alt='A circle with four dots marked K, L, M and N.')
E_.q('Huy wants to find the centre of a circle.', part(2, 'Write 1, 2, 3 and 4 in the boxes.', '3, 1, 4, 2 (from top to bottom)', 'Fold in half (1), fold in half again (2), open it (3), mark the crossing (4). 2 marks all correct. 1 mark if two are correct.', order=['Open the paper.', 'Fold the circle in half.', 'Mark where the folds cross.', 'Fold it in half again.']))
E_.q('Zara folds a circle twice and opens it.\nShe puts letters at the ends of the folds.', part(1, 'Start at P. Make a quarter turn clockwise.\nWhich letter are you at?', 'Q'), part(1, 'Start at R. Make a three-quarter turn anticlockwise.\nWhich letter are you at?', 'S'),
     pic=draw(320, 300, C(160, 150, 105, '#fff', sw=4), L(55, 150, 265, 150, sw=2, dash='7 6'), L(160, 45, 160, 255, sw=2, dash='7 6'), T(160, 32, 'P', size=26, w=700), T(288, 159, 'Q', size=26, w=700), T(160, 287, 'R', size=26, w=700), T(32, 159, 'S', size=26, w=700)), alt='A circle with two fold lines. P is at the top, Q is on the right, R is at the bottom and S is on the left.')
E_.q('A round mat is 30 cm from centre to edge.\nA square box is 50 cm wide inside.', part(1, 'How far is it across the mat, through the centre?', '60', '30 + 30 = 60.', unit='cm'), part(1, 'Can the mat lie flat in the box? Say why.', 'No, because 60 cm is wider than 50 cm.', 'Accept: no, the mat is too wide. "No" alone gets no mark.'), hard=True)
E_.save()
