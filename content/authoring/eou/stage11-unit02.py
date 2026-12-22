import sys; sys.path.insert(0, 'tools')
from pc_print import *
from pc_print import _solid
E_ = UnitTest('stage11-unit02')
E_.section('3D shapes')
E_.q('Look at the shapes.', part(2, 'Draw lines from the names to the letters.', 'sphere – L; cube – N; cylinder – M; cone – K', '2 marks for all four. 1 mark for two or three.', match=(['sphere', 'cube', 'cylinder', 'cone'], ['K', 'L', 'M', 'N'])),
     pic=shapes('cone', 'sphere', 'cylinder', 'cube', letters='KLMN'), alt='Four solid shapes in a row, marked K, L, M and N.')
E_.q('Will it roll?', part(2, 'Write yes or no for each shape.', 'sphere yes, cube no, cylinder yes, cone yes', '2 marks for all four. 1 mark for two or three.', table=(['Shape', 'Does it roll?'], [['a sphere', ''], ['a cube', ''], ['a cylinder', ''], ['a cone', '']])))
robot = [_solid('cone', 250, 50), _solid('cube', 250, 147), _solid('cuboid', 250, 228)] + [_solid('cylinder', x, y) for x, y in ((150, 228), (350, 228), (205, 312), (295, 312))]
E_.q('This robot is made of solid shapes.', part(1, 'How many cylinders are there? ☐', '4', 'The two arms and the two legs.', none=True), part(1, 'How many cones are there? ☐', '1', none=True),
     pic=draw(500, 355, robot), alt='A robot built from solid shapes: a hat, a head, a body, two arms and two legs.')
tow = lambda x, a, b, t: [_solid(b, x, 162), _solid(a, x, 78), T(x, 240, t, size=26, w=700)]
E_.q('Leo makes two towers.', part(1, 'Which tower will fall? Write P or Q.', 'Q', 'In tower Q the sphere is under the cube, so the cube rolls off it.'),
     part(1, 'Finish: The sphere in Q can ▭.', 'roll', 'Accept "move".', none=True),
     pic=draw(440, 250, tow(110, 'sphere', 'cube', 'P'), tow(330, 'cube', 'sphere', 'Q'), L(30, 205, 410, 205, sw=3)), alt='Tower P has a cube at the bottom and a sphere on top. Tower Q has a sphere at the bottom and a cube on top.', hard=True)

E_.section('2D shapes')
tri = lambda *p: poly(list(p), '#fff', sw=3)
E_.q('Look for triangles.', part(2, 'Colour all the triangles.', 'shapes P, R and T only', '2 marks for all three and no other. 1 mark for two.', none=True),
     pic=draw(520, 165, tri((20, 30), (110, 60), (35, 115)), R(130, 45, 80, 80, '#fff', sw=3), tri((225, 45), (320, 45), (270, 122)), C(375, 80, 42, '#fff', sw=3), tri((430, 120), (505, 20), (500, 120)),
              [T(x, 155, t, size=22, w=700) for x, t in zip((60, 170, 272, 375, 475), 'PQRST')]), alt='Five flat shapes marked P to T.')
rect = lambda x, y, w, h: R(x, y, w, h, '#fff', sw=3)
E_.q('This picture of a house uses shapes.', part(3, 'Count the shapes. Fill in the table.', 'circles 3 (roof window, sun, bush); triangles 2; squares 4', '1 mark for each correct number.', table=(['Shape', 'How many?'], [['circle', ''], ['triangle', ''], ['square', '']])),
     pic=draw(500, 300, poly([(70, 115), (210, 20), (350, 115)], '#fff', sw=3), rect(90, 115, 240, 165), rect(115, 140, 55, 55), rect(250, 140, 55, 55), rect(115, 215, 40, 40), rect(260, 215, 40, 40), rect(185, 195, 50, 85),
              C(210, 80, 20, '#fff', sw=3), C(440, 55, 35, '#fff', sw=3), C(45, 252, 28, '#fff', sw=3), poly([(375, 215), (425, 100), (475, 215)], '#fff', sw=3), rect(416, 215, 18, 65), L(20, 281, 480, 281, sw=3)),
     alt='A house with a roof, windows and a door, a sun above and a tree beside it.')
dots = [C(40 + i * 45, 25 + j * 45, 4, '#777') for i in range(9) for j in range(4)]
E_.q('Ana starts to draw a rectangle.', part(1, 'Draw two more sides to finish it.', 'the other long side and the other short side, closing the rectangle', 'Wobbly lines are fine if the shape is closed.', none=True),
     part(1, 'How many corners does it have? ☐', '4', none=True), pic=draw(440, 185, dots, path('M85 70 L310 70 M85 70 L85 160', 'none', '#222', sw=4)), alt='A dot grid with two sides of a rectangle drawn.')
E_.q('Tom says, "This is not a square."', part(1, 'Is Tom right? Write yes or no.', 'no', 'It is a square that has been turned.'), part(1, 'Finish: All 4 sides are the ▭ length.', 'same', 'Accept "equal".', none=True),
     pic=draw(300, 200, poly([(150, 12), (238, 100), (150, 188), (62, 100)], '#FFF6DC', sw=3.5)), alt='A shape with four equal sides, standing on one corner.', hard=True)
E_.save()
