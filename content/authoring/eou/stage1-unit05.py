import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage1-unit05')
E_.section('Our bodies')
tag = lambda t, x, y, px, py: [L(x, y, px, py, sw=2), C(px, py, 5, INK), T(x + (18 if x > px else -18), y + 9, t, size=28, w=700)]
limb = lambda *p: path('M' + ' L'.join(f'{a} {b}' for a, b in p), 'none', '#D9A06C', sw=18)
E_.q('Look at the child.', part(2, 'Write head, arm, leg or foot.', 'K: head; L: arm; M: leg; N: foot', '2 marks for all four. 1 mark for two or three.', table=(['Letter', 'Body part'], [['K', ''], ['L', ''], ['M', ''], ['N', '']])),
     pic=draw(420, 320, limb((185, 110), (120, 170)), limb((235, 110), (300, 170)), limb((195, 190), (180, 290), (150, 292)), limb((225, 190), (240, 290), (270, 292)), R(180, 95, 60, 105, '#9DC3F2', sw=2.5, rx=14), C(210, 60, 36, '#D9A06C', sw=2.5), C(198, 54, 4, INK), C(222, 54, 4, INK), path('M197 72 Q210 84 223 72', sw=2.5),
              tag('K', 90, 26, 197, 30), tag('L', 345, 120, 270, 141), tag('M', 345, 230, 233, 240), tag('N', 80, 265, 160, 291)),
     alt='A child standing. K, L, M and N point to four parts of the body.')
E_.q('Finish this face.', part(1, 'Draw two eyes and two ears.', 'two eyes inside the face, one ear on each side', none=True), part(1, 'Draw one nose and one mouth.', 'a nose in the middle and a mouth below it', none=True),
     pic=draw(420, 270, C(210, 135, 115, '#fff', sw=3), path('M110 80 Q210 -20 310 80', 'none', '#6B4226', sw=10)), alt='An empty face with hair and no other parts.')
E_.q('Three children get ready for snow.\nEach child needs gloves on both hands.', part(1, 'How many gloves do they need?', '6', 'Each child has 2 hands: 2, 4, 6.'), part(1, 'They need boots too.\nFinish: Boots go on their ▭.', 'feet', 'Also accept: foot.', none=True), hard=True)

E_.section('Our amazing senses')
E_.q('We use our senses.', part(2, 'Draw lines from the sense to the part.\nOne part is not needed.', 'see – eyes; hear – ears; smell – nose; taste – tongue', '2 marks for all four. 1 mark for two or three.', match=(['see', 'hear', 'smell', 'taste'], ['nose', 'tongue', 'eyes', 'knee', 'ears'])))
E_.q('Zara has a cloth over both eyes.\nZara finds a flower on the table.', part(1, 'Which part can Zara not use now?', 'eyes'), part(2, 'Write two parts Zara can still use\nto find out about the flower.', 'any two: nose, hands (skin, fingers), ears', '1 mark for each. A sense instead of a part (smell, touch) also counts. No mark for tongue: we do not taste unknown plants.', lines=2), hard=True)

E_.section('Similar and different')
E_.q('Look at Mia and Omar.', part(2, 'Write same or different in each box.', 'hair: different; eyes: same; shoe size: different; needs water: same', '2 marks for all four. 1 mark for two or three.', table=(['', 'Mia', 'Omar', 'Same or different?'], [['hair', 'black', 'red', ''], ['eyes', 'brown', 'brown', ''], ['shoe size', '8', '10', ''], ['needs water', 'yes', 'yes', '']])))
E_.q('The blocks show how tall friends are.', part(1, 'Who is just as tall as Ana?', 'Leo', 'Ana and Leo both have 7 blocks.'), part(1, 'Who is the tallest?', 'Ben'), part(1, 'Finish: Friends can be ▭ heights.', 'different (or other)', '', none=True),
     pic=blockgraph({'Ana': 7, 'Ben': 9, 'Leo': 7, 'Mai': 8}), alt='A block graph of the heights of Ana, Ben, Leo and Mai.', hard=True)

E_.section('Staying alive')
E_.q('We need healthy food.', part(2, 'Put a ring round the three healthy foods.', 'apple, carrot, banana', '2 marks for all three and no other. 1 mark for two of them.', ring=['@sweets', '@apple', '@chips', '@carrot', '@cake', '@banana']))
E_.q('Sam has a new puppy.', part(2, 'Write two things the puppy needs\nto stay alive.', 'any two: food, water, air', '1 mark for each. A home or love is kind, but not what this asks.', lines=2))
E_.q('Huy says: “I like cake best.\nI will eat only cake.”', part(1, 'Is this a healthy plan? Write yes or no.', 'no'), part(1, 'Finish: We need a ▭ of foods.', 'mix', 'Also accept: lot, range, variety.', none=True), hard=True)
E_.save()
