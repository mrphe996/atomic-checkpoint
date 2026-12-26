import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit10')
E_.section('3D shapes')
E_.q('Look at the things.', part(2, 'Draw lines to the shape names.', 'dice – cube; tin – cylinder; orange – sphere; party hat – cone', '2 marks for all four lines. 1 mark for two or three.', match=(['@dice', '@can', '@orange', '@cone'], ['sphere', 'cone', 'cube', 'cylinder'])))
E_.q('Some things can roll.', part(1, 'Tick the two things that roll.', 'the orange and the tin', 'Both and no other.', tick=['@book', '@orange', '@box', '@brick', '@can']))
E_.q('Look at the shapes.', part(2, 'How many flat faces has each shape?', 'P: 6; Q: 1; R: 2; S: 0', '2 marks for all four. 1 mark for two or three.', table=(['Shape', 'Flat faces'], [['P', ''], ['Q', ''], ['R', ''], ['S', '']])), pic=shapes('cube', 'cone', 'cylinder', 'sphere'), alt='Four solid shapes called P, Q, R and S.')
E_.q('Zara says: "A cone cannot roll.\nIt has a flat face."', part(1, 'Is Zara right?\nWrite yes or no.', 'no'), part(1, 'Say why. Finish this.\nA cone has a ▭ face too.', 'curved', 'Accept "round".', none=True), hard=True)
E_.section('2D shapes')
E_.q('Look at the shapes.', part(2, 'Write the number of corners.', 'K: 5; L: 3; M: 6; N: 4', '2 marks for all four. 1 mark for two or three.', table=(['Shape', 'Corners'], [['K', ''], ['L', ''], ['M', ''], ['N', '']])), pic=shapes('pentagon', 'triangle', 'hexagon', 'rectangle', letters='KLMN'), alt='Four flat shapes called K, L, M and N.')
E_.q('Use the dots.', part(1, 'Draw a shape with 5 sides.', 'any closed shape with 5 straight sides', 'Count the sides. Wobbly lines are fine.', none=True), part(1, 'Write the name of your shape.', 'pentagon', 'Spelling does not matter.'), pic=draw(500, 220, [C(40 + i * 60, 30 + j * 53, 5, INK) for i in range(8) for j in range(4)]), alt='Rows of dots to draw on.')
def reg(n, x, y, r=52, a0=0): return poly([(x + r * math.cos(math.radians(a0 + i * 360 / n)), y + r * math.sin(math.radians(a0 + i * 360 / n))) for i in range(n)], '#fff', sw=3)
E_.q('Count the sides of each shape.', part(1, 'Colour all the hexagons.', 'the 1st, 4th and 5th shapes (6 sides)', 'The three hexagons and no other.', none=True),
     pic=draw(500, 250, reg(6, 75, 65), reg(5, 250, 70, 56, -90), R(372, 22, 96, 96, '#fff', sw=3), reg(6, 90, 185, 52, 30), poly([(180, 165), (225, 140), (320, 140), (365, 185), (320, 230), (180, 205)], '#fff', sw=3), C(435, 185, 48, '#fff', sw=3)),
     alt='Six shapes of different kinds to colour.')
E_.q('Noor has 12 straws.\nEach side of a shape is one straw.', part(1, 'Noor makes a hexagon.\nHow many straws are left?', '6'), part(1, 'Can Noor now make a square too?\nWrite yes or no.', 'yes', 'A square needs 4 straws and 6 are left.'), pic=draw(500, 110, [R(22 + i * 39, 10, 12, 90, YEL, sw=2, rx=3) for i in range(12)]), alt='Twelve straws in a row.', hard=True)
E_.save()
