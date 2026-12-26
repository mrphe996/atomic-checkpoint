import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage3-unit01')
big = lambda *b: [re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{max(16, int(m[1]))}"', x) for x in flat(b)]   # numbers a child can read

E_.section('Alive or not alive?')
E_.q('Look at the things in Kofi’s garden shed.', part(2, 'Put one tick in each row.', 'snail: living; chair: once living; coin: never alive; feather: once living; cactus: living', '2 marks for all five. 1 mark for three or four. The chair is made of wood.', table=(['Thing', 'Living', 'Once living', 'Never alive'], [['a snail', '', '', ''], ['a wooden chair', '', '', ''], ['a metal coin', '', '', ''], ['a bird’s feather', '', '', ''], ['a cactus', '', '', '']])))
E_.q('', part(2, 'Put a ring round the three things that all living things do.', 'grow; need food; make young ones', '2 marks for all three and no other. 1 mark for two of them.', ring=['grow', 'rust', 'need food', 'shine', 'make young ones']))
E_.q('After heavy rain, a river moves fast and gets bigger. Kai says, “The river is alive!”', part(2, 'Is Kai right? Say why.', 'No. A river does not feed or have young. It gets bigger because rain adds water.', '1 mark for no. 1 mark for one good reason: it does not feed, have young or grow like a living thing.', lines=2), hard=True)

E_.section('Parts of a plant')
plant = [R(100, 232, 320, 88, '#E9D3B4', '#8B6A4A', sw=1.5), path('M260 236 L260 70', 'none', '#3E8E4E', sw=9),
         path('M260 236 L260 305 M260 245 Q225 262 205 300 M260 248 Q300 265 318 298 M260 270 Q240 280 235 310 M260 268 Q282 285 287 312', 'none', '#8B5A2B', sw=4),
         path('M260 175 Q205 120 150 160 Q205 205 260 175 Z', '#7CC48A', '#2F7A40', sw=2.5), path('M260 140 Q315 92 368 126 Q315 172 260 140 Z', '#7CC48A', '#2F7A40', sw=2.5),
         [C(260 + dx, 55 + dy, 22, '#F19A9A', sw=2) for dx, dy in ((0, -26), (25, -8), (15, 22), (-15, 22), (-25, -8))], C(260, 55, 16, '#FFE08A', sw=2),
         [[L(x1, y1, x2, y2, sw=1.8), T(tx, ty, t, size=24, w=700)] for x1, y1, x2, y2, tx, ty, t in ((282, 38, 430, 38, 450, 46, 'P'), (172, 162, 70, 162, 48, 170, 'Q'), (266, 205, 430, 205, 450, 213, 'R'), (212, 290, 70, 290, 48, 298, 'S'))]]
E_.q('Look at the plant.', part(2, 'Write the name of each part in the table.', 'P: flower; Q: leaf; R: stem; S: root', '2 marks for all four. 1 mark for two or three. “Roots” and “leaves” are fine.', table=(['Letter', 'Name of the part'], [['P', ''], ['Q', ''], ['R', ''], ['S', '']])),
     pic=draw(500, 325, plant), alt='A plant in soil with a red top, two green parts, a long green middle and brown threads under the soil. Letters P, Q, R and S point to them.')
E_.q('Huy’s tall plant flops over. Huy ties it to a stick to hold it up.', part(1, 'Which part of the plant is the stick helping?', 'the stem'), part(1, 'Write one other job that this part does.', 'It carries water (up from the roots to the leaves and flowers).', lines=1))
E_.q('Sam pours water on the leaves of a pot plant every day. The soil stays dry.', part(2, 'What will happen to the plant after some days? Say why.', 'It will wilt (droop or die). Its roots take in water from the soil, and the soil is dry.', '1 mark for wilts, droops or dies. 1 mark for: the roots take in the water.', lines=2), hard=True)

E_.section('Plants need light')
E_.q('This young plant stands in a dark room. The window is the only light.', part(1, 'Draw how the plant will look one week later.', 'the plant bends or leans towards the window (to the right)', 'Any drawing that clearly leans to the window.', none=True), part(1, 'Why does the plant grow that way?', 'to get (more) light', lines=1),
     pic=draw(500, 215, path('M70 150 L150 150 L140 205 L80 205 Z', '#F6A96B', sw=2.5), path('M110 150 L110 75', 'none', '#3E8E4E', sw=7), path('M110 80 Q75 45 55 75 Q80 100 110 80 Z', '#7CC48A', '#2F7A40', sw=2), path('M110 80 Q145 45 165 75 Q140 100 110 80 Z', '#7CC48A', '#2F7A40', sw=2), art('window', 395, 100, 180), L(20, 207, 480, 207, '#777', sw=2)),
     alt='A young plant in a pot on the left. It grows straight up. A window is on the right.')
E_.q('A farmer grows tomato plants inside a greenhouse.', part(1, 'The walls are made of glass, not wood. Why is glass better?', 'Glass lets light in, and plants need light.', 'The answer must be about light.', lines=1), part(1, 'Write one thing that happens to a plant with too little light.', 'Its leaves go pale or yellow. / It grows weak. / It grows tall and thin. / It does not grow well.', 'Any one.', lines=1))
E_.q('Zara wants to find out if mint plants need light. She uses two pots of mint.', part(1, 'What is wrong with her test?', 'The two pots get different amounts of water.', 'Accept: it is not a fair test because the water is not the same.', lines=1), part(1, 'What should she do to make it fair?', 'Give both pots the same amount of water (for example 50 ml each).', lines=1),
     table=(['', 'Pot K', 'Pot L'], [['Place', 'by the window', 'dark cupboard'], ['Water each day', '50 ml', '10 ml']]), hard=True)

E_.section('Plants need water and warmth')
E_.q('Ana forgot her bean plant. The soil is dry and the leaves hang down.', part(1, 'Finish the sentence. A plant that hangs down like this is ▭.', 'wilting', 'Accept wilted or drooping.', none=True), part(1, 'What should Ana do now to help it?', 'water it (give it some water)', lines=1))
th = lambda x, v, t: [big(thermometer(x, 30, 230, v, lo=0, hi=40, step=5, label_step=10)), T(x, 292, t, size=18, w=700)]
E_.q('Kofi’s banana plant likes warm places. He checks two places at night.', part(1, 'What is the temperature in the kitchen?', '25 °C', unit='°C'), part(1, 'Where should the plant stay at night? Say why.', 'In the kitchen, because it is warmer there. The balcony is too cold.', 'The reason is needed for the mark.', lines=1),
     pic=draw(400, 300, th(90, 5, 'balcony'), th(270, 25, 'kitchen')), alt='Two thermometers, one for the balcony and one for the kitchen.')
E_.q('Leo puts 10 seeds in each of three places. All the seeds get water.', part(1, 'In which place did the most seeds grow?', 'in the warm room'), part(2, 'Leo says, “The hotter the place, the more seeds grow.” Is he right? Use the chart.', 'No. The very hot place is hotter than the warm room, but only 2 seeds grew (9 grew in the warm room).', '1 mark for no. 1 mark for comparing the two places or their numbers.', lines=2),
     pic=draw(500, 295, big(bar_chart(80, 220, 390, 190, [('fridge\n4 °C', 1), ('warm room\n20 °C', 9), ('very hot place\n45 °C', 2)], 10, 1, '', 'seeds that grew'))), alt='A bar chart of the number of seeds that grew in a fridge, a warm room and a very hot place.', hard=True)
E_.save()
