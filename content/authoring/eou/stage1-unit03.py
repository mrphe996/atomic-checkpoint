import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage1-unit03')
E_.section('Different materials')
E_.q('Things are made of materials.', part(2, 'What is each made of? Draw lines.\nOne word is not needed.', 'key – metal; T-shirt – fabric; envelope – paper; window – glass', '2 marks for all four. 1 mark for two or three.', match=(['@key', '@tshirt', '@envelope', '@window'], ['paper', 'glass', 'metal', 'rock', 'fabric'])))
E_.q('Look around your home.', part(1, 'Write one thing made of wood.', 'any one thing: table, chair, door, pencil, spoon …', 'Spelling does not matter.'), part(1, 'Write one thing made of plastic.', 'any one thing: bottle, toy brick, ruler, bucket, box …', 'Spelling does not matter.'))
E_.q('Kofi says: “Each thing has one material.”\nLook at this jar.', part(2, 'Write the material of each part.', 'lid K: metal; jar L: glass', '1 mark for each. Also accept plastic for the lid, or clear plastic for the jar.', table=(['Part', 'Material'], [['lid K', ''], ['jar L', '']])), part(1, 'Is Kofi right? Write yes or no.', 'no', 'This one jar is made of two materials.'),
     pic=draw(420, 270, R(140, 60, 140, 190, '#E3F4FD', '#4A90C2', sw=4, rx=22), [C(x, y, 17, c, sw=2) for x, y, c in ((175, 222, '#F19A9A'), (212, 226, '#FFE08A'), (248, 220, '#BFE3C6'), (192, 192, '#C9B6EC'), (232, 190, '#F6A96B'))], L(160, 85, 160, 180, '#fff', sw=8), R(135, 25, 150, 40, '#B8C0CC', sw=3, rx=6), [L(x, 30, x, 60, '#fff', sw=4) for x in (160, 172)], L(285, 45, 350, 45, sw=2), T(372, 54, 'K', size=28, w=700), L(280, 150, 350, 150, sw=2), T(372, 159, 'L', size=28, w=700)),
     alt='A see-through jar of sweets with a grey shiny lid. K points to the lid and L points to the jar.', hard=True)

E_.section('Properties of materials')
E_.q('Some things feel soft.', part(2, 'Put a ring round the three soft things.', 'pillow, teddy, socks', '2 marks for all three and no other. 1 mark for two of them.', ring=['@key', '@pillow', '@rock', '@teddy', '@coin', '@socks']))
E_.q('Think how each thing feels.', part(2, 'Write rough or smooth in each box.', 'a mirror: smooth; tree bark: rough; a brick: rough; a glass window: smooth', '2 marks for all four. 1 mark for two or three.', table=(['Thing', 'Rough or smooth?'], [['a mirror', ''], ['tree bark', ''], ['a brick', ''], ['a glass window', '']])))
E_.q('Leo shuts both eyes and feels things.\nThe table shows what Leo finds.', part(1, 'Which one could be a coin?', 'Q', 'A coin is hard and smooth.'), part(1, 'Which one could be an old towel?', 'P', 'An old towel is soft and rough.'),
     table=(['Thing', 'Hard or soft?', 'Rough or smooth?'], [['P', 'soft', 'rough'], ['Q', 'hard', 'smooth'], ['R', 'hard', 'rough'], ['S', 'soft', 'smooth']]), hard=True)

E_.section('Sorting materials')
E_.q('Sam sorts old things into bins.', part(2, 'Write metal, paper or plastic in each box.', 'nail: metal; newspaper: paper; yoghurt pot: plastic; card box: paper', '2 marks for all four. 1 mark for two or three.', table=(['Old thing', 'Which bin?'], [['a nail', ''], ['a newspaper', ''], ['a yoghurt pot', ''], ['a card box', '']])))
E_.q('Mia puts five things in the paper bin.\nOne thing is a mistake.', part(1, 'Put a ring round the mistake.', 'a metal fork', ring=['an old letter', 'a comic', 'a metal fork', 'a paper bag', 'a cereal box']), part(1, 'Which bin should it go in?', 'the metal bin', 'Accept: metal.'), part(1, 'Finish: Old paper can be made into ▭ things.', 'new', 'This is recycling.', none=True), hard=True)

E_.section('Changing materials')
hand = lambda x, y, dx: arrow(x, y, x + dx, y, '#1F5FBF', sw=7, head=16)
E_.q('The arrows show what hands do.', part(2, 'Write squash, stretch or bend in each box.', 'K: stretch; L: squash; M: bend', '2 marks for all three. 1 mark for one or two.', table=(['Picture', 'What do hands do?'], [['K', ''], ['L', ''], ['M', '']])),
     pic=draw(540, 190, E(90, 85, 45, 18, 'none', '#C0392B', sw=7), hand(45, 85, -35), hand(135, 85, 35), T(90, 175, 'K', size=26, w=700),
              E(270, 105, 52, 28, '#FFE08A', sw=3), arrow(270, 20, 270, 72, '#1F5FBF', sw=7, head=16), arrow(270, 160, 270, 138, '#1F5FBF', sw=7, head=14), T(225, 175, 'L', size=26, w=700),
              path('M370 130 Q450 40 525 130', 'none', '#8B5A2B', sw=12), arrow(375, 60, 375, 110, '#1F5FBF', sw=7, head=16), arrow(520, 60, 520, 110, '#1F5FBF', sw=7, head=16), arrow(448, 145, 448, 100, '#1F5FBF', sw=7, head=16), T(448, 175, 'M', size=26, w=700)),
     alt='K: a loop pulled out at both ends. L: a soft lump pressed from the top and bottom. M: a rod with its ends pushed down and its middle pushed up.')
E_.q('Ana pulls a band along a ruler.\nAna said it would reach 12 cm.', part(1, 'Where does the pulled band end?', '9 cm', 'Accept 9.'), part(1, 'Did it go as far as Ana said?\nWrite yes or no.', 'no', '9 cm is less than 12 cm.'),
     pic=draw(560, 140, R(40, 20, 9 * 40, 26, '#F19A9A', sw=3, rx=12), L(400, 15, 400, 80, sw=2, dash='5 5'), arrow(410, 33, 470, 33, '#1F5FBF', sw=7, head=16), ruler(40, 80, cm=12, px_cm=40, mm=False)),
     alt='A band pulled along a ruler that goes from 0 to 12 cm. The band starts at 0.', hard=True)
E_.save()
