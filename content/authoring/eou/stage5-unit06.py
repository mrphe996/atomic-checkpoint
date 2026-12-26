import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage5-unit06')
E_.section('The Earth moving around the Sun')
E_.q('Sunlight shines on the Earth. K and L are two places.', part(1, 'Which place has night now?', 'L'), part(1, 'About how many hours later will place K be in the middle of the night?', '12 hours', 'Half of one spin.', unit='hours'),
     pic=draw(520, 220, [arrow(30, y, 170, y, '#E0A800', sw=4) for y in (50, 110, 170)], T(70, 205, 'sunlight', size=19), C(330, 110, 90, '#9DC3F2', sw=2.5), path('M330 20 A90 90 0 0 1 330 200 Z', '#4A5578', sw=2.5), L(330, 4, 330, 216, sw=2, dash='7 5'), C(240, 110, 9, '#F19A9A', sw=2), T(266, 118, 'K', size=23, w=700), C(420, 110, 9, '#F19A9A', sw=2), T(446, 118, 'L', size=23, w=700)),
     alt='Arrows of sunlight come from the left to a round Earth. The left half is light and the right half is dark. K is on the left edge and L is on the right edge.')
E_.q('', part(1, 'How many times does the Earth spin in one week?', '7', 'Accept "about 7".'), part(1, 'How many times does the Earth go round the Sun in 5 years?', '5'))
E_.q('The Earth spins round an imaginary line through its North and South Poles.', part(1, 'What is this line called?', 'the axis'))
E_.q('Omar says, “Night comes because the Sun goes round to the other side of the Earth.”', part(2, 'Explain what really makes night.', 'The Earth spins on its axis. Our side turns away from the Sun.', '1 mark for: the Earth spins (turns). 1 mark for: our side faces away from the Sun.', lines=2), hard=True)

E_.section('Seasonal changes')
def scene(x, sx, sy, t, sh):
    return [C(x + sx, sy, 24, '#FFE08A', sw=2.5), R(x + 110, 100, 12, 60, '#C98F5A', sw=2), C(x + 116, 80, 34, '#BFE3C6', sw=2), L(x, 160, x + 240, 160, sw=2.5), L(x + 122, 164, x + 122 + sh, 164, '#4A5578', sw=9), T(x + 120, 200, t, size=22, w=700)]
E_.q('The pictures show one tree at midday on two days of the year, in England.', part(1, 'Which picture was drawn in summer?', 'K'), part(1, 'How can you tell?', 'The Sun is high in the sky / the shadow is short.', 'Either one.', lines=1),
     pic=draw(520, 210, scene(0, 66, 28, 'K', 30), scene(270, 30, 80, 'L', 110)), alt='In K the Sun is high and the tree has a short shadow. In L the Sun is low and the tree has a long shadow.')
E_.q('It is June.', part(1, 'Which season is it in England?', 'summer'), part(1, 'Which season is it in New Zealand, in the southern half of the Earth?', 'winter'))
E_.q('Mia measures the midday shadow of the same stick in her town.', part(1, 'In which of these months is it summer in her town?', 'December'), part(1, 'Is her town in the north or the south half of the Earth?', 'the south half (southern hemisphere)'), part(1, 'Explain how you know.', 'The shadow is shortest in December, so the Sun is highest then: summer in December happens in the south.', '1 mark for using the short shadow (high Sun) or summer in December.', lines=2),
     table=(['Month', 'March', 'June', 'September', 'December'], [['Shadow length', '70 cm', '165 cm', '68 cm', '25 cm']]), hard=True)

E_.section('Plants and animals adapted to their environments')
E_.q('', part(2, 'Match each adaptation to how it helps.', 'duck: push the water when swimming; camel: keep sand out of the eyes; penguins: stay warm; fennec fox: lose heat', '2 marks for all four. 1 mark for two or three.',
     match=(['a duck’s webbed feet', 'a camel’s long eyelashes', 'penguins standing close together', 'a fennec fox’s very big ears'], ['to lose heat and stay cool', 'to push water when swimming', 'to stay warm', 'to keep sand out of the eyes'])))
E_.q('Many small desert animals stay in holes under the ground all day. They come out at night.', part(1, 'How does this help them?', 'It is cooler under the ground (and at night), so they do not get too hot or lose too much water.', 'Accept either "keeps cool" or "saves water".', lines=1))
E_.q('A scientist finds a new animal. It has thick white fur, very small ears and wide, furry feet.', part(1, 'What kind of place does it probably live in?', 'a cold, snowy place (polar region / Arctic)'), part(2, 'Choose two of its features. Say how each one helps it there.', 'thick fur: keeps it warm / white: hides it in snow / small ears: lose less heat / wide feet: stop it sinking in snow / furry feet: keep feet warm', '1 mark for each feature with a correct reason.', lines=2), hard=True)

E_.section('Adaptations of predators and prey')
def moth(x, y, col): return [path(f'M{x} {y} L{x - 45} {y - 24} L{x - 34} {y + 22} Z M{x} {y} L{x + 45} {y - 24} L{x + 34} {y + 22} Z', col, '#555', sw=2), E(x, y, 6, 20, col, '#555', sw=2)]
bark = [R(30, 10, 460, 170, '#9B9186', sw=2.5)] + [path(f'M{x} 12 q12 40 0 84 q-12 40 2 82', 'none', '#7D746B', sw=3) for x in range(55, 490, 38)]
E_.q('Two moths, P and Q, rest on a tree trunk. Birds eat moths.', part(1, 'Which moth is a bird more likely to eat first?', 'Q'), part(1, 'What is it called when an animal’s colours help it hide?', 'camouflage'),
     pic=draw(520, 215, bark, moth(150, 95, '#948A7F'), moth(370, 95, '#FFFFFF'), T(150, 207, 'P', size=22, w=700), T(370, 207, 'Q', size=22, w=700)), alt='A grey-brown tree trunk with two moths on it. P is about the same colour as the bark. Q is white.')
E_.q('', part(1, 'A cat’s eyes face forward. How does this help it hunt?', 'It can judge how far away its prey is.', 'Accept "judge distance".', lines=1), part(1, 'A deer’s eyes are on the sides of its head. How does this help it?', 'It can see predators coming from nearly all round.', 'Accept "see more around it".', lines=1))
E_.q('A young bird tries to eat a bright red frog. The frog tastes very bad and the bird spits it out.', part(1, 'What will the bird probably do when it sees another red frog?', 'leave it alone (not try to eat it)'), part(1, 'Another kind of frog tastes good, but is bright red too. Why may this bird leave it alone?', 'The bird thinks it will taste bad, like the first red frog.', 'Needs the idea that the colour makes the bird expect a bad taste.', lines=2), hard=True)
E_.save()
