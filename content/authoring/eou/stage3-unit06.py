import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage3-unit06')

E_.section('The Earth, the Sun and the Moon')
E_.q('', part(2, 'Put a ring round the three spheres.', 'a football; a marble; an orange', '2 marks for all three and no other. 1 mark for two of them.', ring=['a football', 'a coin', 'a marble', 'a tin can', 'an orange']))
E_.q('Think about the Sun, the Earth and the Moon.', part(1, 'Which one is the biggest?', 'Sun'), part(1, 'Which one is the smallest?', 'the Moon'), part(1, 'Which one is a star?', 'Sun'))
E_.q('Mia holds a coin close to one eye. The coin hides a whole house.', part(2, 'Is the coin bigger than the house? Say why.', 'No. The coin is very near and the house is far away. Near things look bigger.', '1 mark for no. 1 mark for near and far.', lines=2), hard=True)

E_.section('The Moon')
E_.q('Look at the Earth and the Moon.', part(1, 'Draw the path of the Moon as it orbits the Earth.', 'a loop (circle) round the Earth that goes through the Moon', 'The loop must go all the way round the Earth.', none=True), part(1, 'Where does the light of the Moon come from?', 'Sun', lines=1),
     pic=draw(500, 300, C(250, 150, 55, '#9DC3F2', sw=3), T(250, 157, 'Earth', size=20, w=700), C(380, 150, 24, '#D9D9D9', sw=2.5), T(380, 200, 'Moon', size=20, w=700)), alt='The Earth in the middle and the Moon beside it.')
E_.q('An astronaut’s footprint stays on the Moon for years. On a beach it soon goes.', part(1, 'Why does it stay so long on the Moon?', 'There is no wind, rain or water on the Moon to wash or blow it away.', 'Any one of: no wind, no rain, no water, no air.', lines=1),
     pic=draw(500, 160, R(10, 10, 480, 140, '#D9D9D9', sw=2), [C(x, y, r, '#BDBDBD', sw=2) for x, y, r in ((80, 60, 26), (420, 105, 20), (385, 45, 9), (130, 120, 11))], E(250, 62, 30, 42, '#8E8E8E'), E(250, 122, 22, 18, '#8E8E8E'), [L(228, y, 272, y, '#D9D9D9', sw=5) for y in (45, 62, 79)]), alt='A boot print in the grey dust of the Moon.')
E_.q('Leo is planning a trip to the Moon.', part(2, 'He will see craters. Write two other things he will find on the ground.', 'two of: rocks, dust (grey soil), mountains or hills, footprints or things astronauts left', '1 mark for each.', lines=2))
E_.q('Mai drops balls into a tray of flour. She tests if bigger balls make wider craters.', part(1, 'What should she change?', 'the size of the ball', lines=1), part(1, 'Write one thing she must keep the same.', 'the height she drops from / the flour (how deep it is) / how she lets go', 'Any one.', lines=1), part(1, 'What made the craters on the real Moon?', 'rocks from space hitting it', lines=1), hard=True)

E_.section('Phases of the Moon')
def moon(x, k, t, y=45, r=40):   # lit part cream, dark part grey
    lit = '#FFF3B8'; dark = '#5A6272'
    body = {'full': [C(x, y, r, lit, sw=2.5)], 'new': [C(x, y, r, dark, sw=2.5)],
            'half': [C(x, y, r, dark, sw=2.5), path(f'M{x} {y - r} A{r} {r} 0 0 1 {x} {y + r} Z', lit, sw=2.5)],
            'crescent': [C(x, y, r, dark, sw=2.5), path(f'M{x} {y - r} A{r} {r} 0 0 1 {x} {y + r} A{r * 1.12} {r * 1.12} 0 0 0 {x} {y - r} Z', lit, sw=2.5)]}[k]
    return body + [T(x, y + r + 30, t, size=24, w=700)]
E_.q('Here are four shapes of the Moon. The bright part is light yellow.', part(2, 'Write the letter for each name.', 'full Moon: R; crescent: P', '1 mark for each.', table=(['Name', 'full Moon', 'crescent'], [['Letter', '', '']])),
     pic=draw(500, 120, moon(65, 'crescent', 'P'), moon(188, 'new', 'Q'), moon(312, 'full', 'R'), moon(435, 'half', 'S')), alt='Four Moons. P has a thin bright curve. Q is all dark. R is all bright. S is half bright.')
E_.q('Sam sees a thin Moon. Sam says, “Something has bitten a piece off!”', part(1, 'Why does the Moon look like this?', 'We can see only a small part of the side that the Sun lights.', 'Accept: the rest of the Moon is dark, or we see only part of the lit half.', lines=1))
E_.q('Noor saw a full Moon on 3 May.', part(1, 'About when will Noor see the next full Moon?', 'about 1 June (about a month later)', 'Accept any date from 31 May to 3 June, or “in about a month”.'), part(1, 'What shape will the Moon be about two weeks after 3 May?', 'a new Moon (we cannot see it)'), hard=True)
E_.save()
