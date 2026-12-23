import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage1-unit01')
soil = lambda x, y, w: R(x, y, w, 14, '#B98A5E', sw=2)
leaf = lambda x, y, a: E(x, y, 30, 12, '#8FD08A', sw=2, rot=a)
bloom = lambda x, y: [[C(x + dx, y + dy, 15, '#F19A9A', sw=2) for dx, dy in ((0, -20), (19, -6), (12, 17), (-12, 17), (-19, -6))], C(x, y, 12, '#FFE08A', sw=2)]
roots = lambda x, y, d: [path(f'M{x} {y} Q{x + dx / 3} {y + d / 2} {x + dx} {y + d}', 'none', '#8B5A2B', sw=4) for dx in (-d * .7, 0, d * .7)]
stem = lambda x, a, b: L(x, a, x, b, '#2E9E5B', sw=9)

E_.section('Animals and plants alive!')
E_.q('Look at the pictures.', part(2, 'Put a ring round the three living things.', 'frog, tree, ant', '2 marks for all three and no other. 1 mark for two of them.', ring=['@rock', '@frog', '@chair', '@tree', '@kite', '@ant']))
E_.q('Think about a park.', part(1, 'In box K, draw one living thing.', 'any animal or plant: bird, dog, tree, grass, a person …', 'The drawing does not need to be neat. Ask what it is.', none=True), part(1, 'In box L, draw one never-alive thing.', 'any thing that was never alive: stone, bench, swing, ball …', 'Do not accept an animal or a plant.', none=True),
     pic=draw(520, 210, R(10, 10, 240, 190, sw=2.5, rx=10), R(270, 10, 240, 190, sw=2.5, rx=10), T(32, 40, 'K', size=24, w=700), T(292, 40, 'L', size=24, w=700)), alt='Two empty boxes, K and L, to draw in.')
balloon = lambda x, y, r: [E(x, y, r, r * 1.2, '#F19A9A', sw=2.5), path(f'M{x} {y + r * 1.2} q-8 16 4 30', 'none', sw=2)]
E_.q('Zara sees P and Q get bigger.', part(1, 'Which one is alive, P or Q?', 'P', 'The chick grows into a hen. It is alive.'), part(1, 'Finish: Zara blew air into the ▭.', 'balloon', 'Q gets bigger, but it does not grow. It has never been alive.', none=True),
     pic=draw(520, 215, T(24, 70, 'P', size=26, w=700), art('chick', 110, 66, 70), arrow(180, 66, 270, 66, sw=4), art('hen', 390, 60, 105), L(10, 112, 510, 112, sw=1.5, dash='6 6'), T(24, 164, 'Q', size=26, w=700), balloon(110, 155, 16), arrow(180, 155, 270, 155, sw=4), balloon(390, 147, 32)),
     alt='Row P: a small chick, an arrow, a big hen. Row Q: a small balloon, an arrow, a big balloon.', hard=True)

E_.section('Parts of a plant')
tag = lambda t, x, y, px, py: [L(x, y, px, py, sw=2), C(px, py, 4, INK), T(x + (16 if x > px else -16), y + 8, t, size=26, w=700)]
E_.q('Look at the plant.', part(2, 'Write a letter in each box.', 'flower: M; leaf: K; stem: N; roots: L', '2 marks for all four. 1 mark for two or three.', table=(['Part', 'Letter'], [['flower', ''], ['leaf', ''], ['stem', ''], ['roots', '']])),
     pic=draw(420, 225, stem(210, 50, 165), leaf(180, 108, 25), leaf(240, 130, -25), bloom(210, 45), soil(100, 165, 220), roots(210, 179, 40), tag('K', 90, 82, 170, 104), tag('L', 330, 214, 232, 208), tag('M', 320, 30, 232, 39), tag('N', 320, 85, 214, 85)),
     alt='A plant in soil with four lines: K, L, M and N point to four of its parts.')
E_.q('This plant has some parts missing.', part(1, 'Draw a flower on the plant.', 'a flower at the top of the stem', none=True), part(1, 'Draw roots on the plant.', 'lines going down into the soil from the bottom of the stem', none=True),
     pic=draw(420, 215, stem(210, 45, 140), leaf(180, 85, 25), leaf(240, 105, -25), soil(90, 140, 240), R(90, 154, 240, 58, '#F0DEC8', sw=1.5)), alt='A stem with two leaves standing in soil, with space above and below.')
bush = lambda x, t, d: [stem(x, 50, 120), leaf(x - 30, 75, 25), leaf(x + 30, 90, -25), bloom(x, 45), soil(x - 100, 120, 200), R(x - 100, 134, 200, 66, '#F0DEC8', sw=1.5), roots(x, 134, d), T(x, 228, t, size=26, w=700)]
E_.q('A strong wind blows.\nLook at P and Q.', part(1, 'Which plant will blow over first?', 'Q', 'Q has very small roots.'), part(1, 'Finish: Roots hold a plant in the ▭.', 'soil', 'Also accept: ground, earth.', none=True),
     pic=draw(520, 235, bush(140, 'P', 58), bush(390, 'Q', 16)), alt='Two plants. Plant P has long roots deep in the soil. Plant Q has very small roots.', hard=True)

E_.section('Plants and light')
E_.q('Some places are dark.\nSome places get light.', part(2, 'Write light or dark in each box.', 'in a shut bag: dark; on a sunny step: light; in a box with a lid: dark; in a sunny park: light', '2 marks for all four. 1 mark for two or three.', table=(['Place for a plant', 'Light or dark?'], [['in a shut bag', ''], ['on a sunny step', ''], ['in a box with a lid', ''], ['in a sunny park', '']])))
pot = lambda x, y: [stem(x, y - 70, y), leaf(x - 26, y - 45, 25), leaf(x + 26, y - 60, -25), poly([(x - 36, y), (x + 36, y), (x + 26, y + 45), (x - 26, y + 45)], '#F6A96B', sw=2.5)]
E_.q('Leo does a fair test with light.\nPlant P gets 1 cup of water.', part(1, 'How many cups must plant Q get?', '1', 'In a fair test only the light is different.'), part(1, 'After two weeks, which plant looks yellow?', 'Q', 'Q had no light in the dark cupboard.'),
     pic=draw(520, 240, R(20, 20, 130, 110, '#CFE8FB', sw=3), L(85, 20, 85, 130, sw=3), C(52, 52, 18, '#FFD84D', sw=2), pot(185, 165), T(140, 232, 'P by a window', size=22, w=600), R(290, 10, 220, 195, '#6B5B4B', sw=3), R(312, 32, 176, 160, '#8A7A69', sw=2), pot(400, 145), T(400, 232, 'Q in a shut cupboard', size=22, w=600)),
     alt='Plant P in a pot by a sunny window. Plant Q in a pot inside a cupboard.', hard=True)

E_.section('Plants need water')
E_.q('This plant is drooping.\nThe soil is very dry.', part(1, 'What does the plant need? Write one word.', 'water'), part(1, 'Draw the plant after it gets this.', 'the same plant standing up, with its leaves up', 'Accept any drawing where the stem and leaves no longer hang down.', none=True),
     pic=draw(520, 180, path('M130 120 Q130 20 180 30 Q205 38 205 65', 'none', '#2E9E5B', sw=9), leaf(100, 70, -60), leaf(165, 80, 65), poly([(80, 120), (180, 120), (165, 175), (95, 175)], '#F6A96B', sw=2.5), R(280, 5, 230, 170, sw=2, rx=10, dash='6 6')),
     alt='A drooping plant in a pot, with its leaves hanging down. Next to it an empty box to draw in.')
E_.q('Mai gives water to only one plant.\nThen Mai writes what Mai sees.', part(1, 'Which plant got no water?', 'L'), part(1, 'On which day did it first droop?', 'Wednesday'),
     table=(['Day', 'Plant K', 'Plant L'], [['Monday', 'leaves up', 'leaves up'], ['Wednesday', 'leaves up', 'leaves droop'], ['Friday', 'leaves up', 'dry and brown']]), hard=True)
E_.save()
