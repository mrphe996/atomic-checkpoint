import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage3-unit04')
lead = lambda t, x1, y1, x2, y2: [L(x1, y1, x2, y2, sw=1.8), T(x2 + (18 if x2 > x1 else -18), y2 + 8, t, size=24, w=700)]

E_.section('Our organs')
body = [C(250, 55, 45, '#FBE3CC', sw=2.5), path('M180 115 Q250 95 320 115 L310 320 L190 320 Z', '#FBE3CC', sw=2.5),
        path('M230 40 Q215 22 240 22 Q250 10 265 22 Q290 22 278 45 Q285 62 262 60 Q250 72 238 60 Q215 62 230 40 Z', '#F4B6C2', sw=2),
        path('M240 130 Q198 135 198 215 Q215 225 240 205 Z M260 130 Q302 135 302 215 Q285 225 260 205 Z', '#9DC3F2', sw=2),
        path('M250 215 C222 195 232 170 250 185 C268 170 278 195 250 215 Z', '#E06666', sw=2),
        path('M262 240 Q305 235 298 270 Q285 300 225 290 Q215 272 238 275 Q268 278 262 240 Z', '#FFE08A', sw=2)]
E_.q('Look at the four organs.', part(2, 'Write the name of each organ.', 'K: brain; L: lungs; M: heart; N: stomach', '2 marks for all four. 1 mark for two or three.', table=(['Letter', 'Name of the organ'], [['K', ''], ['L', ''], ['M', ''], ['N', '']])),
     pic=draw(500, 325, body, lead('K', 270, 40, 390, 40), lead('L', 210, 155, 110, 155), lead('M', 258, 198, 390, 185), lead('N', 285, 272, 390, 280)), alt='An outline of a body with four organs. K is in the head, L and M are in the chest, N is lower down.')
E_.q('Lan counts her heartbeats for 15 seconds, three times.', part(1, 'When did her heart beat fastest?', 'just after skipping', 'Accept: after skipping.'), part(1, 'Why does the heart beat faster then?', 'The muscles need more blood (they are working harder).', lines=1), part(1, 'What will her count be after a long rest? Ring the best.', '20', ring=['5', '20', '39', '50', '60']),
     table=(['When', 'Heartbeats'], [['sitting before skipping', '20'], ['just after skipping', '38'], ['after 2 minutes of rest', '26']]), hard=True)

E_.section('Animal groups and life cycles')
E_.q('Read each clue.', part(2, 'Write mammal, bird or reptile.', 'reptile; bird; mammal', '2 marks for all three. 1 mark for two.', table=(['Clue', 'Animal group'], [['It has dry scales. It lays eggs on land.', ''], ['It has feathers and a beak.', ''], ['It has fur. It feeds its babies milk.', '']])))
box = lambda x, y: R(x - 55, y - 45, 110, 90, '#fff', sw=2.5, rx=10)
E_.q('Here is the life cycle of a chicken.', part(1, 'What is missing from the empty box?', 'a chick', 'Accept a baby chicken.'), part(1, 'What does the hen do to start the cycle again?', 'She lays an egg (eggs).', lines=1),
     pic=draw(500, 270, box(250, 55), art('egg', 250, 55, 80), box(400, 205), box(100, 205), art('hen', 100, 205, 80), arrow(310, 70, 400, 150, sw=3.5, head=14), arrow(340, 215, 165, 215, sw=3.5, head=14), arrow(100, 150, 190, 70, sw=3.5, head=14), T(250, 122, 'egg', size=19), T(100, 268, 'hen', size=19)),
     alt='A circle of arrows: an egg, then an empty box, then a hen, then back to the egg.')
E_.q('Noor watches one water animal from a pond. It has four legs.', part(1, 'What is happening to its tail?', 'It is getting shorter.'), part(1, 'What animal is it growing into?', 'a frog', 'Accept toad or froglet.'),
     table=(['Week', '9', '10', '11'], [['Tail length in mm', '20', '11', '3']]), hard=True)

E_.section('Food chains')
chain = food_chain(5, 60, ['rice', 'rat', 'snake'], box_w=120, gap=65)
E_.q('Look at this food chain from a farm.', part(1, 'What does the snake eat?', 'the rat (rats)'), part(1, 'Which living thing in the chain makes its own food?', 'rice (the rice plant)'),
     pic=draw(500, 120, chain), alt='A food chain: rice, then an arrow to rat, then an arrow to snake.')
E_.q('A grasshopper, a frog, grass and a hawk live in a field.', part(2, 'Write 1, 2, 3 and 4 to make a food chain. Start with 1.', 'grass 1, grasshopper 2, frog 3, hawk 4', '2 marks for all four. 1 mark if the grass is 1 and one other is right.', order=['frog', 'grass', 'hawk', 'grasshopper']))
E_.q('The farmer takes away all the snakes from the farm above.', part(1, 'What happens to the number of rats?', 'There are more rats.'), part(1, 'What happens to the rice then? Say why.', 'There is less rice, because more rats eat it.', lines=2), hard=True)

E_.section('Fossils')
E_.q('', part(2, 'Put a ring round the three fossils.', 'a bone inside old rock; a fish shape in old rock; a footprint in old rock', '2 marks for all three and no other. 1 mark for two of them.', ring=['a bone inside old rock', 'a footprint in wet sand', 'a fish shape in old rock', 'a toy dinosaur', 'a footprint in old rock']))
E_.q('A bird called the dodo lived long ago. None are left alive.', part(1, 'Finish the sentence. The dodo is ▭.', 'extinct', none=True))
def foot(x, y, s): return f'<g transform="translate({x} {y}) scale({s})">' + ''.join(flat([E(0, 14, 17, 22, '#6E5B48'), [E(dx, dy, 7, 17, '#6E5B48', rot=r) for dx, dy, r in ((-22, -18, -35), (0, -28, 0), (22, -18, 35))]])) + '</g>'
E_.q('Sam finds these footprints in very old rock.', part(1, 'Sam says, “Only one animal walked here.” How do you know Sam is wrong?', 'There are big footprints and small footprints.', 'Accept: two sizes of footprint, so at least two animals.', lines=1), part(1, 'Write one thing about the animals that footprints cannot tell us.', 'their colour / the sound they made / what they ate', 'Any sensible one.', lines=1),
     pic=draw(500, 220, R(10, 10, 480, 200, '#D9CBB5', sw=2, rx=30), [foot(x, y, 1) for x, y in ((80, 80), (190, 130), (300, 75), (415, 125))], [foot(x, y, .5) for x, y in ((90, 175), (160, 45), (245, 185), (355, 180), (440, 45))]), alt='Rock with a row of large three-toed footprints and several small three-toed footprints.', hard=True)
E_.save()
