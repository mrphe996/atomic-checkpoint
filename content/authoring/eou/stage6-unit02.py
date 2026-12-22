import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage6-unit02')
big = lambda xs: [re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{max(17, int(m[1]))}"', x) for x in flat(xs)]

E_.section('Properties of substances')
E_.q('An adult puts three solids into small dishes. The dishes float in warm water.', part(1, 'Read the thermometer. What is the temperature of the warm water?', '45', unit='°C'), part(1, 'Write the names of all the solids that melt in this water.', 'coconut oil and butter', 'Both names are needed, and no other.'),
     pic=draw(560, 320, big(thermometer(90, 30, 270, 45, lo=0, hi=100, step=5, label_step=10)), [[R(200, 60 + i * 52, 340, 52, '#EEF4FC' if i == 0 else '#fff', sw=1.8), L(390, 60 + i * 52, 390, 112 + i * 52, sw=1.8), T(295, 93 + i * 52, a, size=18, w=700 if i == 0 else 400), T(465, 93 + i * 52, b, size=18, w=700 if i == 0 else 400)] for i, (a, b) in enumerate([('Solid', 'Melting point'), ('coconut oil', '25 °C'), ('butter', '35 °C'), ('candle wax', '60 °C')])]),
     alt='A thermometer marked from 0 to 100 °C and a table of melting points: coconut oil 25 °C, butter 35 °C, candle wax 60 °C.')
dots = [C(52 + i * 36, 172 - j * 36, 17, LBL, sw=1.5) for i in range(4) for j in range(3)]
E_.q('The first box shows the particles in a solid. The solid melts.', part(2, 'Draw 12 circles in the empty box to show the particles in the liquid.', 'circles mostly touching, not in neat rows, at the bottom of the box', '1 mark for: close together (most circles touch). 1 mark for: no neat pattern. The size of the circles must stay about the same.', none=True),
     pic=draw(520, 240, R(30, 20, 180, 175, '#F5F8FD', sw=2.5), dots, R(300, 20, 180, 175, '#fff', sw=2.5), arrow(225, 108, 285, 108, sw=4), T(120, 225, 'solid', size=20, w=700), T(390, 225, 'liquid', size=20, w=700)),
     alt='A box with twelve particles packed in neat rows, an arrow, and an empty box for the liquid.')
E_.q('Noor leaves a dish of water in a room. The room is never warmer than 24 °C.', part(1, 'Where has the missing water gone?', 'It has evaporated: it is now a gas (water vapour) in the air.'), part(1, 'How do you know that the water did not boil?', 'The temperature was far below 100 °C, the boiling point of water.', 'Also accept: there were no bubbles all through the water.', lines=1),
     table=(['Day', '1', '2', '3', '4'], [['Water in the dish', '100 ml', '81 ml', '63 ml', '46 ml']]), hard=True)

E_.section('Thermal and electrical conductors')
E_.q('', part(2, 'Put a ring round the three objects that let electricity pass through.', 'copper coin, steel paper clip, aluminium foil', '2 marks for all three and no other. 1 mark for two of them.', ring=['copper coin', 'plastic ruler', 'steel paper clip', 'wooden stick', 'aluminium foil', 'rubber band']))
E_.q('An adult heats one end of a metal rod. Three pins are stuck to the rod with wax.', part(1, 'Which pin falls off first?', 'P'), part(2, 'How does the heat travel along the rod to the pins? Write about particles.', 'By conduction: the particles at the hot end shake (vibrate) more and pass the energy to the particles next to them.', '1 mark for: particles vibrate more or faster. 1 mark for: it is passed from particle to particle.', lines=2),
     pic=draw(520, 180, R(70, 60, 420, 22, '#C9D1DC', sw=2.5), [[E(x, 90, 11, 9, '#FFE08A', sw=2), L(x, 98, x, 138, sw=3), C(x, 143, 7, '#D0443C', sw=2), T(x, 40, t, size=21, w=700)] for x, t in ((190, 'P'), (300, 'Q'), (410, 'R'))],
              path('M85 160 Q55 130 85 98 Q115 130 85 160 Z', '#F6A96B', sw=2.5), R(72, 160, 26, 14, '#9AA6B5')), alt='A rod with a flame under its left end. Pins P, Q and R hang from the rod; P is nearest the flame and R is furthest.')
E_.q('Kofi says, “If I wrap an ice pop in a wool scarf, the scarf will warm it. It will melt faster.”', part(2, 'Is Kofi right? Say why.', 'No. Wool is a thermal insulator, so it slows down the heat going into the ice pop. It melts more slowly.', '1 mark for: no, it melts more slowly. 1 mark for: wool is an insulator or slows the heat.', lines=2), part(2, 'Write how Kofi can test this with two ice pops.', 'Wrap one and not the other. Use ice pops of the same size in the same place, and compare how much has melted after the same time (or time how long each takes to melt).', '1 mark for: one wrapped, one not wrapped. 1 mark for: a fair way to compare (same size, same place or same time).', lines=3), hard=True)

E_.section('Reversible changes')
E_.q('Zara stirs a spoon of sand into one glass of water. She stirs sugar into a second glass.', part(1, 'Which glass now holds a solution?', 'the glass with sugar (the second glass)'), part(1, 'Zara wants the sugar back. What should she do?', 'Let the water evaporate (or warm it with an adult until the water has gone).', 'Do not accept: filter it.', lines=1))
E_.q('Each change below can be undone. Write what you do to undo it.', part(1, 'Juice has frozen into a lolly. To get runny juice again, I ▭ it.', 'warm / heat / melt', none=True), part(1, 'Melted chocolate must be hard again. To do this, I ▭ it.', 'cool / chill / freeze', none=True))
E_.q('Huy times how long one sugar cube takes to dissolve in water. He uses five temperatures.', part(1, 'Which temperature has a result that does not fit the pattern?', '40 °C', unit='°C'), part(1, 'What should Huy do about this result?', 'Test 40 °C again (repeat it).', lines=1), part(1, 'Huy finds that he did not stir the 40 °C water. Why does this explain the result?', 'Sugar dissolves more slowly without stirring, so it took longer.', 'Accept: stirring makes sugar dissolve faster.', lines=1),
     table=(['Water temperature', '20 °C', '30 °C', '40 °C', '50 °C', '60 °C'], [['Time in seconds', '96', '74', '88', '40', '31']]), hard=True)

E_.section('Chemical reactions')
E_.q('Lan writes what happens in three tests.', part(1, 'Which test shows a chemical reaction?', 'Q'), part(1, 'Write one sign in the table that tells you this.', 'it fizzes (bubbles of gas) / it gets warm', 'Any one.'),
     table=(['Test', 'What Lan sees'], [['P', 'A white powder mixes into water. When dried, it is back.'], ['Q', 'A tablet goes into water. It fizzes and the water gets warm.'], ['R', 'An ice cube on a plate turns into a puddle.']]))
tube = lambda x, t, *b: [path(f'M{x - 40} 20 L{x - 40} 180 A40 40 0 0 0 {x + 40} 180 L{x + 40} 20', 'none', sw=3), *b, T(x, 255, t, size=22, w=700)]
water = lambda x, y: path(f'M{x - 38} {y} L{x - 38} 180 A38 38 0 0 0 {x + 38} 180 L{x + 38} {y} Z', '#CFE6F7', '#1F5FBF', sw=2)
nail = lambda x: [R(x - 5, 134, 10, 76, '#9AA6B5', sw=2), R(x - 13, 126, 26, 9, '#9AA6B5', sw=2)]
E_.q('Three iron nails stay in three tubes for one week. The water in tube R has no air in it.', part(1, 'In which tube does the nail go rusty?', 'Q'), part(1, 'Which two things must touch iron to make rust?', 'water and air (oxygen)', 'Both are needed for the mark.'),
     pic=draw(560, 270, tube(95, 'P', *nail(95), T(95, 68, 'dry air', size=18)), tube(280, 'Q', water(280, 160), *nail(280), T(280, 55, 'air', size=18), T(280, 240 - 80, '', size=18), T(348, 175, 'water', 'start', 18)),
              tube(465, 'R', water(465, 108), R(427, 95, 76, 13, '#FFE08A', sw=1.5), *nail(465), T(465, 60, 'oil on top', size=18), L(465, 68, 465, 93, sw=1.5))),
     alt='Tube P: a nail in dry air. Tube Q: a nail half in water and half in air. Tube R: a nail fully under water that has no air in it, with oil on top.')
E_.q('Ben adds lemon juice to warm milk. Soft white lumps form, which were not there before.', part(1, 'Write the names of the two reactants.', 'milk and lemon juice', 'Both are needed.'), part(1, 'Why do the lumps show that this is a chemical reaction?', 'A new material (a new solid) has been made from the two liquids.', lines=1), part(1, 'Will cooling the cup turn it back into milk and juice? Say why.', 'No. It was a chemical reaction, so it cannot be undone.', 'The reason is needed. Accept: a new material has been made.', lines=1), hard=True)
E_.save()
