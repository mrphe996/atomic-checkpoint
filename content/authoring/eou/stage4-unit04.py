import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage4-unit04')
def lead(x, y, px, py, t): return [L(px, py, x, y, INK, sw=2), C(px, py, 4, INK), T(x + 16, y + 8, t, size=24, w=700)]
earth = draw(440, 300, C(170, 150, 140, '#8C6239', sw=2), C(170, 150, 131, '#F6A96B', sw=2), C(170, 150, 62, '#FFE08A', sw=2),
             lead(350, 45, 263, 55, 'K'), lead(350, 135, 265, 140, 'L'), lead(350, 225, 190, 170, 'M'))
E_.section('The structure of the Earth')
E_.q('The picture shows the Earth cut in half. Write the name of each layer.', part(1, '', 'crust', a='K:'), part(1, '', 'mantle', a='L:'), part(1, '', 'core', a='M:'), pic=earth, alt='A circle cut to show a thin outside layer K, a wide middle layer L and a round centre M.')
E_.q('Omar makes a clay model of the Earth with three layers.', part(2, 'What two things must Omar change to make it more like Earth?', 'Make the outside layer (crust) very thin. Make the middle layer (mantle) much thicker.', '1 mark for a thinner outside layer. 1 mark for a thicker middle layer. A bigger centre ball may take the place of one of these.', lines=2), table=(['Part of the model', 'How thick it is'], [['outside layer', '5 cm'], ['middle layer', '1 cm'], ['centre ball (from middle to edge)', '3 cm']]), hard=True)
volcano = draw(480, 300, R(10, 190, 460, 100, '#E3D2B8', sw=2), poly([(70, 190), (215, 75), (265, 75), (410, 190)], '#B9A184', sw=2.5),
    E(240, 252, 80, 30, '#F08A4B', sw=2.5), path('M232 224 L233 80 L247 80 L248 224', '#F08A4B', sw=2), path('M255 76 L268 80 L390 180 L372 188 L262 95 Z', '#DD5030', sw=2),
    [C(x, y, r, '#C9CCD2', sw=2) for x, y, r in ((225, 52, 20), (252, 42, 24), (275, 58, 17))],
    L(135, 250, 165, 250, sw=2), T(115, 258, 'P', size=24, w=700), L(330, 135, 385, 105, sw=2), T(402, 108, 'Q', size=24, w=700), L(205, 45, 150, 40, sw=2), T(132, 48, 'R', size=24, w=700))
E_.section('Volcanoes')
E_.q('The picture shows a volcano erupting.', part(1, 'Which letter shows magma?', 'P'), part(1, 'Which letter shows lava?', 'Q'), part(1, 'R is a grey cloud. What is in this cloud?', 'ash (and gases)', '“Smoke” alone is not enough.'), pic=volcano, alt='A volcano cut open. P is a pool of hot rock under the ground. Q is hot rock running down the side. R is a grey cloud above the top.')
E_.q('Kofi picks up a black rock on the side of an old volcano.', part(1, 'Finish the sentence. Long ago this rock was hot ▭.', 'lava', 'Also accept: melted rock.', none=True), part(1, 'What happened to make it a hard rock?', 'It cooled (and became solid).'))
E_.q('Lava flows towards a village 1,000 metres away. It moves at a steady speed.', part(1, 'How many hours after the start will the lava reach the village?', '5 hours', unit='hours'), part(1, 'What should the people in the village do?', 'Leave and go to a safe place, far from the lava, before it arrives.', lines=1), table=(['Hours after the start', '1', '2', '3'], [['Metres the lava has moved', '200', '400', '600']]), hard=True)
E_.section('Earthquakes')
E_.q('', part(1, 'Finish the sentence. Two stuck plates suddenly ▭. Then the ground shakes.', 'slip', 'Also accept: move, slide, jerk.', none=True))
room = draw(500, 250, R(8, 8, 484, 232, '#FBF7EF', '#777', sw=2),
    R(35, 45, 90, 85, '#CFE6F7', sw=3), L(80, 45, 80, 130, sw=2), L(35, 88, 125, 88, sw=2), T(80, 165, 'K', size=26, w=700),
    R(185, 160, 120, 14, '#C49A6C', sw=2.5), L(197, 174, 197, 238, sw=8), L(293, 174, 293, 238, sw=8), T(245, 213, 'L', size=26, w=700),
    R(385, 40, 85, 200, '#C49A6C', sw=2.5), [L(385, 40 + i * 50, 470, 40 + i * 50, sw=2) for i in (1, 2, 3)], [R(395 + j * 18, 55 + i * 50, 13, 35, (LBL, RED2, GRE, YEL)[(i + j) % 4], sw=1.5) for i in range(3) for j in range(4)], T(357, 120, 'M', size=26, w=700))
E_.q('The ground starts to shake while Mai is in this room.', part(1, 'Which letter shows the safest place for Mai?', 'L (under the strong table)'), part(1, 'Why is place M not safe?', 'The tall shelves or the books can fall on her.', lines=1), pic=room, alt='A room. K is a glass window. L is the space under a strong table. M is beside tall shelves full of books.')
E_.q('The table shows how many earthquakes three towns had in ten years.', part(1, 'Which town is most likely near the place where two plates meet?', 'P'), part(2, 'A new school is planned in this town. How should it be built? Say why.', 'With a strong frame that can bend or sway a little, so that it does not break or fall when the ground shakes.', '1 mark for a way to build it (it can bend, strong frame, low and wide). 1 mark for the reason (so it does not fall when the ground shakes).', lines=2), table=(['Town', 'P', 'Q', 'R'], [['Earthquakes', '38', '2', '0']]), hard=True)
E_.section('Different habitats')
E_.q('A frog lives in a pond.', part(1, 'Write one thing the frog can eat at the pond.', 'insects (flies), worms, snails, slugs', 'Any one small animal. Plants are wrong for a grown frog.'), part(1, 'Write one place at the pond where the frog can shelter.', 'among the water plants / under a stone, log or leaf / in the mud / in the water', 'Any one.'))
sea = draw(500, 220, R(8, 30, 484, 182, '#CFE6F7', '#1F5FBF', sw=2), path('M8 212 Q120 180 250 205 Q380 225 492 190 L492 212 Z', '#E9D8A6', sw=2),
    E(80, 88, 34, 21, '#F28C28', sw=2.5), poly([(48, 88), (24, 68), (24, 108)], '#F28C28', sw=2.5), C(98, 82, 4, INK), art('octopus', 190, 145, 105), art('camel', 310, 120, 115), art('jellyfish', 430, 95, 100))
E_.q('A child drew this picture of an ocean habitat.', part(1, 'Which animal is in the wrong habitat?', 'the camel'), part(1, 'Why can this animal not live there?', 'It cannot breathe under water. / It needs dry land (the desert).', 'Accept any one true reason.', lines=1), pic=sea, alt='Under the sea: a fish, an octopus, a camel and a jellyfish.')
E_.q('Sam looks for small animals in three places.', part(1, 'Write two things the old log can give these animals.', 'any two of: shelter, food, water (it is damp), a dark place', 'Both are needed for the mark.'), part(2, 'Why are there so few animals on the bare path?', 'The path gives no shelter (nowhere to hide, it is dry) and little or no food.', '1 mark for no shelter or it dries out, 1 mark for no food.', lines=2), table=(['Place', 'Number of small animals'], [['under an old log', '23'], ['in long grass', '12'], ['on a bare path', '1']]), hard=True)
E_.save()
