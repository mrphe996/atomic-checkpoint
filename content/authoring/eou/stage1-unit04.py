import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage1-unit04')
E_.section('Planet Earth')
E_.q('Some things are in space.', part(2, 'Put a ring round the three space things.', 'sun, moon, star', '2 marks for all three and no other. 1 mark for two of them.', ring=['@river', '@sun', '@house', '@moon', '@tree', '@star']))
E_.q('This is Earth seen from space.\nW is water. N is land.', part(1, 'Colour the water blue.', 'all the parts marked W are blue', none=True), part(1, 'Colour the land green or brown.', 'all the parts marked N are green or brown', 'Small slips over the lines are fine.', none=True),
     pic=draw(420, 320, C(210, 160, 150, sw=3), path('M110 90 Q170 50 215 90 Q230 140 180 160 Q120 175 100 130 Z', sw=2.5), path('M235 190 Q300 160 325 205 Q310 265 260 270 Q220 240 235 190 Z', sw=2.5), T(155, 122, 'N', size=30, w=700), T(275, 224, 'N', size=30, w=700), T(285, 110, 'W', size=30, w=700), T(140, 240, 'W', size=30, w=700)),
     alt='A round globe with two land shapes marked N. The rest is marked W.')
E_.q('Earth has land, water and air.', part(2, 'Draw lines to where each one is.', 'a kite up high – air; a whale – water; a house – land', '2 marks for all three. 1 mark for one or two.', match=(['@kite', '@whale', '@house'], ['land', 'air', 'water'])), part(1, 'Finish: We breathe ▭.', 'air', none=True), hard=True)

E_.section('Heat and light from the Sun')
E_.q('Look up in the day.\nWe see the Sun.', part(1, 'Finish: The Sun is a very hot ▭.', 'star', 'Also accept: ball of gas.', none=True))
sun = lambda x, y: [C(x, y, 28, '#FFD84D', sw=2.5)] + [L(x + 36 * math.cos(a * math.pi / 4), y + 36 * math.sin(a * math.pi / 4), x + 50 * math.cos(a * math.pi / 4), y + 50 * math.sin(a * math.pi / 4), '#E8A100', sw=4) for a in range(8)]
import math
shade = lambda x, y: [R(x - 12, y - 90, 24, 100, '#8B5A2B', sw=2.5), C(x, y - 115, 55, '#8FD08A', sw=2.5)]
E_.q('The Sun gives us heat and light.', part(2, 'Write heat or light in each box.', 'you feel warm: heat; you can see the park: light; a wet sock dries: heat; it is not dark: light', '2 marks for all four. 1 mark for two or three.', table=(['What happens', 'Heat or light?'], [['you feel warm', ''], ['you can see the park', ''], ['a wet sock dries', ''], ['it is not dark', '']])))
stone = lambda x, t: [path(f'M{x - 55} 200 Q{x - 45} 150 {x} 155 Q{x + 50} 160 {x + 55} 200 Z', '#B8BDC7', sw=2.5), T(x, 250, t, size=26, w=700)]
E_.q('Two same stones sit outside all morning.', part(1, 'Which stone feels warmer, M or N?', 'N', 'N is in the sunshine. M is under the tree.'), part(1, 'Finish: The Sun gives the stone ▭.', 'heat', 'Also accept: warmth.', none=True),
     pic=draw(520, 260, shade(65, 190), E(130, 200, 110, 26, '#C9CED8', '#C9CED8'), stone(140, 'M'), sun(455, 60), stone(390, 'N')), alt='Stone M is under a tree. Stone N is out in the open under the Sun.', hard=True)

E_.section('Rocks')
E_.q('Think about rock and water.', part(2, 'Write rock or water in each box.', 'a pebble: rock; rain: water; a lake: water; a cliff: rock', '2 marks for all four. 1 mark for two or three.', table=(['Thing', 'Rock or water?'], [['a pebble', ''], ['rain', ''], ['a lake', ''], ['a cliff', '']])))
rk = lambda x, s, t: [path(f'M{x - s} 130 Q{x - s} {130 - 1.3 * s} {x} {130 - 1.4 * s} Q{x + s} {130 - 1.2 * s} {x + s} 130 Z', '#A9B1BF', sw=2.5), T(x, 170, t, size=26, w=700)]
E_.q('Mai has four rocks.', part(2, 'Write 1, 2, 3, 4 in the boxes.\n1 is the smallest rock.', 'K 3, L 1, M 4, N 2', '2 marks for all four. 1 mark if two are in the right place.', order=['K', 'L', 'M', 'N']),
     pic=draw(520, 180, rk(70, 46, 'K'), rk(180, 20, 'L'), rk(310, 72, 'M'), rk(450, 32, 'N')), alt='Four rocks of different sizes, marked K, L, M and N.')
dots = lambda x: [C(x + dx, y, 6, INK) for dx, y in ((-22, 112), (4, 88), (24, 113))]
stn = lambda x, t, c, d: [path(f'M{x - 45} 130 Q{x - 40} 65 {x} 68 Q{x + 45} 70 {x + 45} 130 Z', c, sw=2.5), dots(x) if d else '', T(x, 170, t, size=26, w=700)]
E_.q('Ben makes a set of rocks with spots.\nOne rock is a mistake.', part(1, 'Which rock is the mistake?', 'M'), part(1, 'Finish: This rock has no ▭.', 'spots', 'Also accept: dots.', none=True),
     pic=draw(520, 180, stn(65, 'K', '#A9B1BF', True), stn(195, 'L', '#C49A6C', True), stn(325, 'M', '#A9B1BF', False), stn(455, 'N', '#E4E0D8', True)), alt='Four rocks marked K, L, M and N, in different colours. Some have black spots.', hard=True)

E_.section('Soil')
E_.q('Huy looks at this soil.', part(2, 'Count. Write the number in each box.', 'worms: 2; ants: 4; snails: 1; stones: 3', '2 marks for all four. 1 mark for two or three.', table=(['In the soil', 'How many?'], [['worms', ''], ['ants', ''], ['snails', ''], ['stones', '']])),
     pic=draw(520, 310, R(5, 5, 510, 300, '#E9D3B8', sw=2.5, rx=14), art('worm', 80, 60, 95), art('ant', 210, 60, 80), art('snail', 350, 65, 95), art('ant', 460, 100, 80), art('rock', 95, 170, 80), art('ant', 220, 160, 80), art('worm', 370, 180, 95), art('rock', 470, 230, 80), art('ant', 80, 260, 80), art('rock', 240, 255, 80)),
     alt='Soil with worms, ants, a snail and stones in it.')
E_.q('Zara wants to make some soil.', part(2, 'Put a ring round two things to use.', 'tiny bits of rock, old dead leaves', '1 mark for each. Take 1 mark off for a wrong ring.', ring=['bits of glass', 'tiny bits of rock', 'sweets', 'old dead leaves', 'bits of plastic']), part(1, 'Finish: A new plant grows ▭ into the soil.', 'roots', 'Also accept: a root.', none=True), hard=True)
E_.save()
