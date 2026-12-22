import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage6-unit03')
big = lambda xs: [re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{max(17, int(m[1]))}"', x) for x in flat(xs)]

E_.section('Igneous rocks')
E_.q('', part(2, 'Put a ring round the three igneous rocks.', 'granite, basalt, pumice', '2 marks for all three and no other. 1 mark for two of them.', ring=['granite', 'sandstone', 'basalt', 'marble', 'pumice', 'chalk']))
E_.q('The drawing shows a volcano. Melted rock is at P and at Q.', part(1, 'What do we call the melted rock at P, under the ground?', 'magma'), part(1, 'Rock forms at P and at Q. Where will the crystals be bigger?', 'at P', unit=''), part(1, 'Why are the crystals bigger there?', 'The rock cools slowly, so the crystals have more time to grow.', lines=1),
     pic=draw(520, 280, poly([(20, 260), (20, 200), (140, 190), (240, 60), (280, 60), (380, 190), (500, 200), (500, 260)], '#D9C3A0', sw=2.5), path('M245 60 L252 180 L270 180 L275 60 Z', '#F6A96B', sw=2), E(260, 215, 95, 35, '#F6A96B', sw=2.5),
              path('M275 62 L330 128 L385 190 L430 196 L372 172 L290 62 Z', '#F19A9A', sw=2), T(260, 224, 'P', size=24, w=700), L(375, 165, 430, 115, sw=2), T(450, 108, 'Q', size=24, w=700)),
     alt='A volcano cut open. P is a large pool of melted rock deep underground. A pipe goes up to the top. Q is melted rock running down the outside.')
E_.q('Mia looks at three igneous rocks through a hand lens.', part(1, 'Which rock most likely formed deepest under the ground?', 'K'), part(2, 'Rock N has 3 mm crystals. Write K, L, M and N in order, fastest cooling first.', 'M, L, N, K', '2 marks for all four in order. 1 mark for M first and K last.'),
     table=(['Rock', 'Size of the crystals'], [['K', '6 mm'], ['L', '1 mm'], ['M', 'too small to see']]), hard=True)

E_.section('Sedimentary rocks and fossils')
E_.q('Write weathering, erosion or sedimentation for each sentence.', part(1, 'Moss on a wall slowly breaks tiny bits off a stone. This is ▭.', 'weathering', none=True), part(1, 'A glacier moves broken rocks down a mountain. This is ▭.', 'erosion', none=True), part(1, 'A river drops its sand where it flows into the sea. This is ▭.', 'sedimentation', 'Also accept: deposition.', none=True))
layer = lambda i, fill, t: [R(40, 20 + i * 70, 400, 70, fill, sw=2.5), T(470, 62 + i * 70, t, size=22, w=700)]
shell = lambda x, y: [path(f'M{x} {y + 18} L{x - 28} {y - 6} Q{x} {y - 32} {x + 28} {y - 6} Z', '#fff', sw=2.5), [L(x, y + 18, x + d, y - 16, sw=1.5) for d in (-16, 0, 16)]]
fern = lambda x, y: [L(x - 40, y + 14, x + 40, y - 18, '#2E6B3A', 3.5), [[L(x - 40 + k * 16, y + 14 - k * 6.4, x - 36 + k * 16, y - 8 - k * 6.4, '#2E6B3A', 3), L(x - 40 + k * 16, y + 14 - k * 6.4, x - 18 + k * 16, y + 16 - k * 6.4, '#2E6B3A', 3)] for k in range(1, 5)]]
E_.q('The drawing shows layers of rock in a cliff. The layers have not moved.', part(1, 'Which is older, the fern or the shell?', 'the fern'), part(1, 'The shell is from a sea animal. What covered this place in layer K?', 'the sea (water)'), part(1, 'How did this place change from layer L to layer K?', 'It was land (plants grew there) and later the sea covered it.', lines=1),
     pic=draw(500, 250, layer(0, '#EAD9B5', 'J'), layer(1, '#CFE0EA', 'K'), layer(2, '#D9C3A0', 'L'), shell(240, 125), fern(240, 195), T(80, 130, 'shell', size=18), T(80, 200, 'fern', size=18)),
     alt='Three flat layers of rock. J is at the top. K, in the middle, holds a shell. L, at the bottom, holds a fern leaf.', hard=True)

E_.section('Metamorphic rocks and the rock cycle')
E_.q('Some limestone has fossil shells in it. Deep underground it changes into another rock.', part(1, 'Write the name of the new rock.', 'marble'), part(1, 'The shells can no longer be seen in the new rock. Why?', 'Heat and pressure changed the crystals, so the shells were destroyed.', 'Accept: heat and squeezing changed the rock.', lines=1))
E_.q('A gardener has three rocks, P, Q and R.', part(1, 'Which rock is best to line the bottom of a fish pond?', 'Q'), part(1, 'Which rock is best for a path where rain must soak through?', 'P'), part(1, 'Why is P a bad choice for a busy doorstep?', 'It is soft and crumbles, so it wears away quickly.', lines=1),
     table=(['Rock', 'What it is like'], [['P', 'soft, crumbles, lets water soak through'], ['Q', 'splits into thin flat sheets, keeps water out'], ['R', 'very hard, does not wear away easily']]))
box = lambda x, y, w, t: [R(x, y, w, 48, '#EEF4FC', sw=2.5, rx=8), T(x + w / 2, y + 31, t, size=18, w=700)]
E_.q('Follow the arrows in the drawing to see how rock changes.', part(1, 'Which type of rock is K?', 'an igneous rock'), part(1, 'Which type of rock is L?', 'a metamorphic rock'), part(1, 'Arrow M changes rock without melting it. Name two things that do this.', 'heating and squeezing (heat and pressure)', 'Both are needed for the mark.'),
     pic=draw(540, 300, box(190, 10, 160, 'melted rock'), box(375, 110, 150, 'rock K'), box(345, 235, 180, 'sediment'), box(20, 235, 210, 'sedimentary rock'), box(15, 110, 150, 'rock L'),
              arrow(352, 34, 440, 106, sw=3), T(420, 60, 'cools', 'start', 18), arrow(450, 162, 450, 231, sw=3), T(440, 202, 'weathering', 'end', 18), arrow(343, 259, 234, 259, sw=3), T(288, 245, 'pressed', size=18),
              arrow(95, 233, 90, 162, sw=3), T(105, 202, 'M', 'start', 22, w=700), arrow(90, 108, 186, 36, sw=3), T(120, 60, 'melts', 'end', 18)),
     alt='A circle of arrows: melted rock cools to rock K; rock K is weathered into sediment; sediment is pressed into sedimentary rock; arrow M leads to rock L; rock L melts into melted rock.')
E_.q('Tom says, “A metamorphic rock is made when melted rock cools down.”', part(2, 'What is wrong with Tom’s idea?', 'That makes igneous rock. A metamorphic rock is a solid rock changed by heat and pressure, without melting.', '1 mark for: cooling melted rock makes igneous rock. 1 mark for: metamorphic rock is changed by heat and pressure without melting.', lines=3), hard=True)

E_.section('Soil')
E_.q('Sam shakes some soil with water in a jar. Then Sam leaves it to settle.', part(1, 'Which layer has the biggest pieces? Write its letter.', 'S'), part(1, 'The dark bits P float. They come from rotted plants and animals. What are they called?', 'humus'),
     pic=draw(420, 290, R(90, 20, 180, 250, '#fff', sw=3, rx=14), R(92, 65, 176, 205, '#CFE6F7', 'none'), [E(115 + i * 27, 70 + i % 2 * 7, 10, 5, '#5A4632') for i in range(6)], R(92, 150, 176, 40, '#C9A57B', sw=1.5), R(92, 190, 176, 40, '#E6C98F', sw=1.5), [C(105 + i * 16, 200 + i % 3 * 10, 3, '#8A6B3A') for i in range(11)],
              [E(115 + i * 36, 250 + i % 2 * 4, 19, 16, '#9AA6B5', sw=2) for i in range(5)], [[L(272, y, 320, y, sw=1.8), T(345, y + 8, t, size=22, w=700)] for t, y in (('P', 73), ('Q', 170), ('R', 210), ('S', 250))]),
     alt='A jar of water with soil settled in it. P floats on top. Layer Q has very fine material, R has small grains, and S at the bottom has large stones.')
E_.q('', part(2, 'Put a ring round the three things that help to make soil good.', 'compost, earthworms, planting trees', '2 marks for all three and no other. 1 mark for two of them.', ring=['compost', 'plastic litter', 'earthworms', 'too much pesticide', 'planting trees', 'spilled oil']))
E_.q('A farmer’s field still has puddles three days after rain.', part(1, 'Which type of soil is it most likely to be?', 'clay soil'), part(1, 'Why are the puddles bad for the roots of plants?', 'The roots cannot get enough air.', 'Accept: the soil is waterlogged, so there is no air (oxygen) for the roots.', lines=1), part(1, 'Next door, rain drains away very fast. Why does compost help that field too?', 'Compost holds water, so the soil stays wet for longer.', lines=2), hard=True)
E_.save()
