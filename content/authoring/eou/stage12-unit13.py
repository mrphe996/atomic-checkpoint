import sys; sys.path.insert(0, 'tools')
from pc_print import *
import camday_draw as cd
big = lambda xs: [re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{max(17, int(m[1]))}"', x) if isinstance(x, str) else x for x in flat(xs)]   # numbers a child can read
E_ = UnitTest('stage12-unit13')
E_.section('Mass and temperature')
E_.q('Think how heavy each thing is.\nThe case is full of clothes.', part(2, 'Draw a line to the best mass.\nOne mass is not needed.', 'strawberry – 15 g; cat – 4 kg; full suitcase – 20 kg', '2 marks for all three. 1 mark for one or two.', match=(['@strawberry', '@cat', '@suitcase'], ['4 kg', '20 kg', '500 kg', '15 g'])))
def dial(value):
    p = lambda v, r: (200 - r * math.cos(math.pi * v / 500), 190 - r * math.sin(math.pi * v / 500))
    return [path('M40 190 A160 160 0 0 1 360 190 Z', '#fff', sw=3), [L(*p(v, 160), *p(v, 144 if v % 100 == 0 else 150), sw=3 if v % 100 == 0 else 2) for v in range(0, 501, 50)], [T(p(v, 122)[0], p(v, 122)[1] + (-4 if v in (0, 500) else 6), str(v), size=19, w=600) for v in range(0, 501, 100)], arrow(200, 190, *p(value, 140), sw=4, head=13), C(200, 190, 9, INK), T(135, 165, 'grams', size=19)]
E_.q('Mia puts flour on the scale.', part(1, 'How much flour is on the scale?', '350', 'The arrow is half way between 300 and 400.', unit='g'), part(1, 'Mia adds 100 grams more.\nHow much flour is there now?', '450', unit='g'), pic=draw(400, 205, dial(350)), alt='A round scale in grams from 0 to 500 with an arrow.')
E_.q('Huy reads the thermometer in the morning and at noon.', part(1, 'How warm is it at noon?', '25', unit='°C'), part(1, 'How many degrees warmer is noon than morning?', '15', '25 − 10 = 15.', unit='degrees'),
     pic=draw(360, 232, big(cd.thermometer(80, 30, 160, 10, lo=0, hi=40, step=5, label_step=10)), big(cd.thermometer(250, 30, 160, 25, lo=0, hi=40, step=5, label_step=10)), T(80, 222, 'morning', size=20, w=700), T(250, 222, 'noon', size=20, w=700)), alt='Two thermometers, one for the morning and one for noon.')
def bal(x, l, r):   # the left side is down
    box = lambda cx, y, t: [R(cx - 27, y - 46, 54, 46, '#FFF6DC', sw=2.5), T(cx, y - 14, t, size=26, w=700)]
    return [L(x + 40, 100, x + 240, 60, sw=6), L(x + 140, 80, x + 140, 165, sw=6), poly([(x + 105, 175), (x + 175, 175), (x + 140, 150)], '#9AA6B5', sw=2.5), L(x + 5, 100, x + 75, 100, sw=4), L(x + 205, 60, x + 275, 60, sw=4), box(x + 40, 100, l), box(x + 240, 60, r)]
E_.q('Look at parcels P, Q and R on the balances.', part(2, 'Write P, Q and R from lightest to heaviest.', 'R, Q, P', '2 marks for the right order. 1 mark if only the lightest or heaviest is right.'), part(1, 'Parcel Q is 400 g.\nRing the mass that P could be.', '700 g', 'P is heavier than Q, so more than 400 g.', ring=['100 g', '200 g', '300 g', '400 g', '700 g']),
     pic=draw(610, 185, bal(5, 'P', 'Q'), bal(325, 'Q', 'R')), alt='Two balances. On the first, the side with parcel P is lower than the side with parcel Q. On the second, the side with Q is lower than the side with R.', hard=True)
E_.section('Capacity')
def jug(x, v, t):
    Y = lambda n: 240 - n * 20
    return [R(x, Y(v), 90, v * 20, LBL, sw=1.5) if v else '', path(f'M{x} 20 L{x} 240 L{x + 90} 240 L{x + 90} 20', 'none', sw=3.5), [L(x, Y(n), x + (24 if n % 2 == 0 else 14), Y(n), sw=2) for n in range(11)], [T(x - 8, Y(n) + 6, str(n), 'end', 18) for n in range(0, 11, 2)], T(x + 45, 16, 'litres', size=18), T(x + 45, 270, t, size=22, w=700) if t else '']
E_.q('Look at the water in jugs P and Q.', part(1, 'How much water is in jug P?', '3', unit='litres'), part(1, 'How much more water is in jug Q than P?', '5', 'Q has 8 litres. 8 − 3 = 5.', unit='litres'), pic=draw(440, 280, jug(60, 3, 'P'), jug(280, 8, 'Q')), alt='Two jugs with a litre scale and water in them.')
E_.q('This jug is empty.', part(1, 'Colour the water to show 7 litres.', 'coloured from the bottom up to the line half way between 6 and 8', 'Colouring need not be neat.', none=True), part(1, 'Then you pour out 2 litres.\nHow many litres are left?', '5', '7 − 2 = 5.', unit='litres'),
     pic=draw(230, 250, jug(80, 0, '')), alt='An empty jug with a scale from 0 to 10 litres.')
E_.q('Litres or millilitres?', part(2, 'Write litres or ml in each box.', 'medicine spoon: ml; bath: litres; mug: ml; mop bucket: litres', '2 marks for all four. 1 mark for two or three. Accept l for litres and millilitres for ml.', table=(['Water in', 'litres or ml?'], [['a medicine spoon: 5 …', ''], ['a bath: 80 …', ''], ['a mug: 250 …', ''], ['a mop bucket: 8 …', '']])))
E_.q('Kim fills a pot with 4 big cups.\nLeo fills a pan with 6 small cups.', part(1, 'Leo says the pan holds more.\nIs Leo sure to be right? Say why.', 'No, because the cups are not the same size.', 'Accept: no, big cups hold more than small cups.'), part(1, 'How can they test which holds more?', 'fill both with the same cup and count; or pour the water from one into the other', 'Accept either way.'),
     pic=draw(400, 150, art('cup', 100, 60, 110), art('cup', 300, 82, 66), T(100, 142, 'big cup', size=20), T(300, 142, 'small cup', size=20)), alt='A big cup and a small cup.', hard=True)
E_.save()
