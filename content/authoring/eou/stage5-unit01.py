import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage5-unit01')

def tag(x1, y1, x2, y2, t): return [L(x1, y1, x2, y2, sw=1.5), C(x2, y2, 3, INK), T(x1 + (-14 if x1 < x2 else 14), y1 + 7, t, size=21, w=700)]
flower = draw(520, 290,
    path('M255 225 Q250 260 258 286', 'none', '#3E7D3A', sw=8),
    path('M252 205 Q150 190 130 70 Q215 75 254 185 Z', '#F7C6D9', sw=2), path('M268 205 Q370 190 390 70 Q305 75 266 185 Z', '#F7C6D9', sw=2),
    path('M255 232 Q200 232 178 195 Q225 196 260 218 Z', '#9CCB86', sw=2), path('M265 232 Q320 232 342 195 Q295 196 260 218 Z', '#9CCB86', sw=2),
    path('M245 205 Q215 140 205 92', 'none', INK, sw=3), path('M275 205 Q305 140 315 92', 'none', INK, sw=3),
    E(204, 82, 10, 17, '#FFD54A', sw=2), E(316, 82, 10, 17, '#FFD54A', sw=2),
    E(260, 196, 26, 34, '#CDE7B0', sw=2.5), R(255, 80, 10, 84, '#CDE7B0', sw=2), E(260, 76, 20, 9, '#9CCB86', sw=2),
    [C(x, y, 5, '#fff', sw=1.5) for x, y in ((250, 190), (268, 200), (256, 212))],
    tag(80, 42, 204, 80, 'P'), tag(440, 42, 270, 76, 'Q'), tag(80, 150, 170, 130, 'R'), tag(440, 250, 318, 214, 'S'))
E_.section('Flowering and non-flowering plants')
E_.q('This flower has been cut in half.', part(1, 'Write the letter of the part that makes pollen.', 'P'), part(1, 'Write the letter of the part where pollen must land.', 'Q'), part(1, 'What is the name of part S?', 'sepal', 'Accept "sepals".'),
     pic=flower, alt='A flower cut in half with four labelled parts, P, Q, R and S. P is at the tip of a thin stalk. Q is at the top of the middle part. R is a large pink part. S is a small green part under the flower.')
E_.q('', part(2, 'Put a ring round the three non-flowering plants.', 'fern, moss, pine tree', '2 marks for all three and no other. 1 mark for two of them.', ring=['fern', 'tulip', 'moss', 'grass', 'pine tree', 'mango tree']))
E_.q('A beetle eats all the stamens of one lily flower. The rest of the flower is not harmed.', part(1, 'What can this flower not make now?', 'pollen'),
     part(2, 'The flower can still make seeds. Explain how.', 'Pollen from another lily flower can be carried to its stigma. Then fertilisation happens in the ovary.', '1 mark for: pollen comes from another lily flower (an insect or the wind brings it). 1 mark for: it lands on the stigma, or joins an egg cell in the ovary.', lines=2), hard=True)

E_.section('Pollination, fruits and seeds')
E_.q('A pear flower turns into a pear.', part(2, 'Write 1, 2, 3 and 4 in the boxes to show the order.', 'bee brings pollen 1, male cell joins egg cell 2, petals fall off 3, ovary swells into a pear 4', '2 marks for all four. 1 mark for two in the right place.',
     order=['The petals fall off.', 'The ovary swells into a pear.', 'A bee brings pollen to the stigma.', 'A male cell joins an egg cell.']))
def grass():
    out = [path('M260 290 L260 120', 'none', '#3E7D3A', sw=8), path('M260 290 Q215 245 180 250 Q225 262 260 290 Z', '#9CCB86', sw=2)]
    for x, y in ((175, 172), (210, 205), (310, 205), (345, 172)):
        out += [path(f'M260 135 Q{(x + 260) / 2} 75 {x} {y - 24}', 'none', INK, sw=2), E(x, y, 9, 24, '#FFE08A', sw=2)]
    for d in (-1, 1):
        out += [path(f'M260 112 Q{260 + d * 20} 65 {260 + d * 55} 38', 'none', INK, sw=2.5)] + [L(260 + d * a, b, 260 + d * (a + 20), b + 6, sw=1.5) for a, b in ((17, 81), (28, 66), (41, 51))] + [L(260 + d * a, b, 260 + d * (a - 2), b - 20, sw=1.5) for a, b in ((17, 81), (28, 66), (41, 51))]
    out += [path('M232 132 Q260 170 288 132 Q260 100 232 132 Z', '#BFE3C6', sw=2.5)]
    out += [C(x, y, 3, '#E0A800') for x, y in ((120, 160), (100, 195), (135, 210), (400, 165), (425, 200), (390, 215), (445, 150), (80, 160))]
    return draw(520, 300, out)
E_.q('This grass flower is pollinated by the wind.', part(2, 'Write two things in the picture that help wind pollination.', 'the stamens hang outside the flower / the stigmas are feathery and stick out / there is lots of light pollen blowing away / there are no big petals', '1 mark for each different thing, up to 2.', lines=2),
     pic=grass(), alt='A small green grass flower. Stamens dangle outside it on long thin stalks, two feathery parts stick out of the top and tiny dots blow around it.')
E_.q('Tom counts bee visits to two groups of squash flowers. He cuts the petals off one group.', part(1, 'Which group made more fruits?', 'the group with petals (group K)'),
     part(2, 'Explain why the other group made fewer fruits.', 'Without petals, fewer bees came. So less pollen was brought to the stigmas (fewer flowers were pollinated).', '1 mark for fewer bees or insects were attracted. 1 mark for less pollination (less pollen reached the stigmas).', lines=2),
     table=(['Group of 10 flowers', 'Bee visits', 'Fruits made'], [['K: with petals', '42', '8'], ['L: petals cut off', '7', '2']]), hard=True)

E_.section('How seeds are spread')
def seeds():
    hooks = [C(70, 75, 30, '#C9A26B', sw=2)] + [path(f'M{70 + 30 * math.cos(a):.0f} {75 + 30 * math.sin(a):.0f} L{70 + 48 * math.cos(a):.0f} {75 + 48 * math.sin(a):.0f} q{-10 * math.sin(a):.0f} {10 * math.cos(a):.0f} {-12 * math.cos(a) - 8 * math.sin(a):.0f} {-12 * math.sin(a) + 8 * math.cos(a):.0f}', 'none', sw=2.5) for a in (i * math.pi / 5 for i in range(10))]
    wing = [path('M225 100 Q260 20 335 35 Q320 100 235 112 Z', '#E8D3A8', sw=2), C(230, 103, 17, '#A9793F', sw=2), path('M243 98 Q280 60 325 42', 'none', sw=1.5)]
    pod = [path('M400 75 Q455 10 520 40 Q470 55 400 75 Z', '#BFE3C6', sw=2.5), path('M400 75 Q470 140 530 100 Q470 100 400 75 Z', '#BFE3C6', sw=2.5)] + [C(x, y, 8, '#7A9F45', sw=1.5) for x, y in ((478, 68), (515, 74), (545, 62), (540, 108))]
    return draw(580, 165, hooks, wing, pod, [T(x, 156, t, size=21, w=700) for x, t in ((70, 'K'), (280, 'L'), (470, 'M'))])
E_.q('Look at the seeds and fruits K, L and M.', part(1, 'How is K spread?', 'by animals (it hooks on to fur or clothes)'), part(1, 'How is L spread?', 'by the wind (it has a wing)'), part(1, 'How is M spread?', 'by exploding (the pod bursts open and shoots the seeds out)', 'Accept "by itself".'),
     pic=seeds(), alt='K is a round seed case covered in hooks. L is a seed with one thin flat wing. M is a pod that has split open, with small round seeds flying out.')
E_.q('Zara drops model seeds in front of a fan. She measures how far each one lands from her.', part(1, 'What did Zara change between the two models?', 'the number of paper clips (how heavy the model is)'),
     part(1, 'Work out the average distance for the model with 1 clip.', '135 cm', '(120 + 150 + 135) ÷ 3 = 135', unit='cm'), part(1, 'Which model travels further? Write 1 clip or 3 clips.', '1 clip'),
     table=(['Model', 'Drop 1', 'Drop 2', 'Drop 3'], [['1 paper clip', '120 cm', '150 cm', '135 cm'], ['3 paper clips', '80 cm', '70 cm', '90 cm']]))
E_.q('A new island comes up out of the sea, far from any land. No people go there. After some years, plants grow on it.', part(2, 'Write two ways that seeds could get to the island.', 'by water (seeds float there, like coconuts) / by animals (birds bring them in droppings, or stuck to feathers or feet) / by wind (very light seeds blow there)', '1 mark for each different way, up to 2.', lines=2),
     part(1, 'A seed pod explodes on the mainland. Why can it not throw seeds to the island?', 'It only throws the seeds a short way. / The island is too far.', lines=1), hard=True)

E_.section('Seed germination')
jar = draw(520, 240, path('M170 20 L170 225 L350 225 L350 20', 'none', sw=3), R(172, 60, 176, 163, '#F3EBDD', 'none'), path('M170 20 L170 225 L350 225 L350 20', 'none', sw=3), E(260, 130, 34, 20, '#C98F5A', sw=2.5), C(250, 130, 4, INK), T(90, 180, 'wet paper', size=19), L(135, 176, 215, 170, sw=1.5), T(440, 40, 'top', size=19), T(440, 222, 'bottom', size=19), arrow(440, 190, 440, 60, sw=2))
E_.q('A bean seed lies on its side. Wet paper holds it in a jar. It is warm.', part(1, 'Draw the root that grows out of the seed.', 'a line from the seed going down', 'The root must go down, towards the bottom of the jar.', none=True), part(1, 'Draw the shoot that grows out of the seed.', 'a line from the seed going up', 'The shoot must go up.', none=True),
     pic=jar, alt='A jar with damp paper inside. A bean seed lies on its side in the middle of the wet paper. An arrow points to the top of the jar.')
E_.q('Omar puts seeds at the bottom of a jar. He fills it with boiled, cooled water and closes the lid. The room is warm. The seeds do not germinate.', part(1, 'Which thing that seeds need is missing?', 'air (oxygen)'))
E_.q('Noor thinks seeds need soil to germinate. She has seeds, two dishes, soil, cotton wool and water.', part(1, 'What should be different in the two dishes?', 'one dish has soil and the other has cotton wool'),
     part(1, 'Write one thing that must be the same.', 'the amount of water / the temperature (the same place) / the kind of seed / the number of seeds / the light', 'Any one.'),
     part(1, 'Seeds germinate in both dishes. What does this show about Noor’s idea?', 'Her idea is wrong: seeds do not need soil to germinate.', lines=1), hard=True)
E_.save()
