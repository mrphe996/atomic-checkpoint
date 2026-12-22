import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage3-unit05')
big = lambda *b: [re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{max(16, int(m[1]))}"', x) for x in flat(b)]   # numbers a child can read

E_.section('Pushes and pulls')
meter = lambda x, v, t: [big(forcemeter(x, 40, v, vmax=10, major=2, minor=1, length=220)), T(x, 345, t, size=20, w=700)]
E_.q('Huy hangs two bags on forcemeters.', part(1, 'What does forcemeter P show?', '4 N', unit='N'), part(1, 'Which bag is pulled down with a bigger force?', 'bag Q (the one on forcemeter Q)', 'Accept Q.'),
     pic=draw(400, 385, meter(100, 4, 'P'), meter(300, 7, 'Q')), alt='Two forcemeters, P and Q, each with a pointer on its scale from 0 to 10.')
E_.q('Zara pulls a toy wagon with a forcemeter. She puts in more bricks.', part(1, 'What force do you expect with 3 bricks?', '8 N', unit='N'), part(1, 'Why does the force get bigger?', 'The wagon gets heavier, so it needs a bigger pull.', 'Accept: more bricks are harder to pull / more weight.', lines=1),
     table=(['Bricks in the wagon', '0', '1', '2'], [['Force in N', '2', '4', '6']]), hard=True)

E_.section('Gravity')
E_.q('Leo throws a ball straight up. It goes up, stops and comes back.', part(1, 'Which force brings the ball back?', 'gravity'), part(1, 'Which way does this force pull while the ball goes up?', 'down (towards the Earth)'))
ground = [C(250, 160, 105, '#9DC3F2', sw=3), path('M205 95 Q245 75 290 100 Q270 135 235 130 Q200 125 205 95 Z M215 190 Q265 170 300 205 Q270 245 235 230 Z', '#BFE3C6', '#3E8E4E', sw=1.5), T(250, 167, 'Earth', size=20, w=700)]
E_.q('Two children on different sides of the Earth each let go of a ball.', part(2, 'Draw an arrow from each ball to show which way it falls.', 'both arrows point to the Earth: ball K down, ball L up the page (towards the middle of the Earth)', '1 mark for each arrow that points to the middle of the Earth.', none=True),
     pic=draw(500, 320, ground, C(250, 20, 12, '#F6A96B', sw=2.5), T(285, 27, 'K', size=22, w=700), C(250, 300, 12, '#F6A96B', sw=2.5), T(285, 307, 'L', size=22, w=700)), alt='The Earth with a ball K above the top of it and a ball L below the bottom of it.', hard=True)

E_.section('Friction')
E_.q('Sam runs in socks on a smooth wooden floor and slips.', part(1, 'Why does Sam slip?', 'There is very little friction between the socks and the floor.', 'Accept: both are smooth, so there is not much friction.', lines=1), part(1, 'Write one thing Sam can do to get more grip.', 'wear shoes with rubber soles / wear socks with rubber dots / walk on a rug', 'Any sensible one.', lines=1))
E_.q('Lan wants to find which of two shoes grips best. She uses a forcemeter.', part(1, 'Write one thing she must keep the same.', 'the floor (surface) / how she pulls / the weight in each shoe', 'Any one.', lines=1), part(1, 'She pulls each shoe. How will she know which shoe grips best?', 'It needs the biggest pull (the biggest number) to move it.', lines=1), hard=True)

E_.section('Amazing magnets')
mag = lambda x, y, a, b: [R(x, y, 55, 38, '#F19A9A' if a == 'N' else '#9DC3F2', sw=2), R(x + 55, y, 55, 38, '#F19A9A' if b == 'N' else '#9DC3F2', sw=2), T(x + 27, y + 27, a, size=22, w=700), T(x + 82, y + 27, b, size=22, w=700)]
E_.q('Look at the two pairs of magnets.', part(2, 'Write attract or repel for each pair.', 'K: repel; L: attract', '1 mark for each.', table=(['Pair', 'Attract or repel?'], [['K', ''], ['L', '']])),
     pic=draw(500, 160, T(30, 45, 'K', size=24, w=700), mag(70, 18, 'N', 'S'), mag(330, 18, 'S', 'N'), T(30, 125, 'L', size=24, w=700), mag(70, 98, 'N', 'S'), mag(330, 98, 'N', 'S')), alt='Pair K: two bar magnets with their S ends facing. Pair L: an S end faces an N end.')
E_.q('Huy walks in a forest. He wants to find which way is north.', part(1, 'Which tool with a small magnet can help him?', 'a compass'))
disc = lambda y: [E(250, y, 85, 22, '#B8C2D1', sw=2.5), E(250, y, 16, 5, '#fff', sw=2)]
E_.q('Tom puts two ring magnets on a pencil. The top magnet floats.', part(1, 'Why does the top magnet float?', 'The two magnets repel: the same poles face each other.', 'Accept: they push apart.', lines=1), part(1, 'Tom turns the top magnet over. What will happen?', 'It will fall and stick to the bottom magnet (they attract).', lines=1),
     pic=draw(500, 180, R(244, 8, 12, 142, '#FFE08A', sw=2), disc(60), R(244, 8, 12, 52, '#FFE08A', sw=2), disc(130), R(244, 82, 12, 48, '#FFE08A', sw=2), R(150, 150, 200, 22, '#B07A3A', sw=2)), alt='A pencil standing upright with two ring magnets on it. There is a gap between the top magnet and the bottom one.', hard=True)

E_.section('Magnetic materials')
E_.q('', part(2, 'Put a ring round the three things a magnet pulls.', 'iron key; steel fork; iron pan', '2 marks for all three and no other. 1 mark for two of them.', ring=['iron key', 'copper pipe', 'steel fork', 'glass cup', 'iron pan', 'foil lid']))
E_.q('A steel paper clip lies at the bottom of a glass of water.', part(2, 'How can Ana get it out with a magnet and stay dry? Say why it works.', 'Hold the magnet outside the glass near the clip and slide it up the side. The magnet pulls through the glass and water.', '1 mark for the magnet outside the glass, moved upwards. 1 mark for: the magnet can pull through glass / without touching.', lines=2), hard=True)
E_.save()
