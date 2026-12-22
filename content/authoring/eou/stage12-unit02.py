import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit02')
E_.section('3D shapes')
E_.q('Real things have solid shapes.', part(2, 'Draw lines from the things to their shape names.\nOne name is not needed.', 'can – cylinder; dice – cube; ball – sphere; cone shape – cone', '2 marks for all four. 1 mark for two or three.', match=(['@can', '@dice', '@ball', '@cone'], ['sphere', 'cone', 'cuboid', 'cube', 'cylinder'])))
solids = shapes('cube', 'sphere', 'pyramid', 'cylinder', 'cuboid')
E_.q('Look at the solids.', part(2, 'Put a ring round the solids with only flat faces.', 'P, R and T', '2 marks for all three and no other. 1 mark for two of them.', ring=['P', 'Q', 'R', 'S', 'T']), pic=solids, alt='Five solids. P is a cube, Q is a ball shape, R is a pyramid, S is a tin shape, T is a long box shape.')
E_.q('Noor dips a square-based pyramid in paint.\nShe prints each face once.', part(1, 'How many square prints does she make?', '1'), part(1, 'How many triangle prints does she make?', '4'),
     pic=draw(220, 170, poly([(30, 130), (105, 15), (135, 155)], '#D6E6FA', sw=2.5), poly([(135, 155), (105, 15), (195, 110)], LBL, sw=2.5)), alt='A pyramid with a square base.', hard=True)
E_.section('2D shape and symmetry')
heart = path('M100 160 C10 100 20 30 62 30 C85 30 100 50 100 65 C100 50 115 30 138 30 C180 30 190 100 100 160 Z', '#FFF6DC', sw=3)
house = poly([(235, 90), (310, 25), (385, 90), (385, 160), (235, 160)], '#FFF6DC', sw=3)
kite = poly([(430, 95), (480, 25), (590, 95), (480, 165)], '#FFF6DC', sw=3)
E_.q('Each shape has a line of symmetry.', part(2, 'Draw one line of symmetry on each shape.', 'heart: straight down the middle; house shape: straight down the middle; last shape: across the middle, from the left point to the right point', '2 marks for all three. 1 mark for one or two.', none=True),
     pic=draw(610, 180, heart, house, kite), alt='A heart, a house shape with five sides, and a kite shape lying on its side.')
E_.q('The red line is a line of symmetry.', part(2, 'Colour squares to finish the picture.', 'colour the mirror squares on the right: row 1: the 1st square right of the line; row 2: the 1st and 2nd; row 3: the 1st, 2nd and 3rd; row 4: the 1st', '2 marks if the right side is an exact mirror of the left. 1 mark if only one square is wrong or missing.', none=True),
     pic=grid_shape([(3, 0), (2, 1), (3, 1), (1, 2), (2, 2), (3, 2), (3, 3)], 8, 4, mirror=4, size=46), alt='A square grid with a red line down the middle. Some squares on the left are coloured. The right side is white.')
E_.q('Ben cuts one corner off a square.\nHe cuts along the dashed line.', part(1, 'How many sides does the big piece have?', '5'), part(1, 'What is the name of the big piece?', 'pentagon', 'Spelling does not matter.'),
     pic=draw(220, 200, R(30, 20, 160, 160, '#FFF6DC', sw=3), L(115, 6, 204, 95, '#C0392B', sw=3.5, dash='9 6')), alt='A square. A dashed line crosses the top right corner.', hard=True)
E_.section('Fractions of shapes')
E_.q('Each shape has 4 equal parts.', part(1, 'Colour a half of the circle.', 'any 2 of the 4 parts coloured', none=True), part(1, 'Colour three quarters of the square.', 'any 3 of the 4 parts coloured', none=True),
     pic=draw(420, 170, parts(('circle', 4, 0))[3], C(320, 85, 0, 'none'), R(250, 20, 132, 132, '#fff', sw=2.5), [R(250 + i * 33, 20, 33, 132, '#fff', sw=2.5) for i in range(4)]), alt='A circle cut into four equal parts and a square cut into four equal strips.')
E_.q('Some shapes are cut into halves.', part(2, 'Put a ring round the shapes that show halves.', 'P and S', '1 mark for each. No mark for a letter if more than two are ringed.', ring=['P', 'Q', 'R', 'S', 'T']),
     pic=parts(('circle', 2, 0), ('rectangle', 2, 0, [0.3, 0.7]), ('square', 2, 0, [0.75, 0.25]), ('rectangle', 2, 0), ('square', 2, 0, [0.2, 0.8])), alt='Five shapes P to T, each cut into two parts by one line.')
E_.q('Sam cuts a square into 4 strips.\nSam says, "These are quarters."', part(1, 'Why is Sam wrong?', 'the parts are not the same size', 'Accept any words that say the parts are not equal.', lines=1), part(1, 'Draw lines on the empty square to make quarters.', '4 equal parts: two lines crossing in the middle, or three lines that make 4 equal strips', 'The parts must look the same size.', none=True),
     pic=draw(440, 190, [R(20, 20, 150, 150, '#fff', sw=3)], L(45, 20, 45, 170, sw=3), L(75, 20, 75, 170, sw=3), L(115, 20, 115, 170, sw=3), R(260, 20, 150, 150, '#fff', sw=3)), alt='A square cut into four strips of different widths, next to an empty square.', hard=True)
E_.save()
