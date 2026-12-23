import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage6-unit06')
eye = lambda x, y: [path(f'M{x - 30} {y} Q{x} {y - 24} {x + 30} {y} Q{x} {y + 24} {x - 30} {y} Z', '#fff', sw=2.5), C(x, y, 9, INK)]

E_.section('Reflection')
E_.q('', part(2, 'Put a ring round the three things that can show a clear reflection.', 'still pond, polished metal tray, new shiny spoon', '2 marks for all three and no other. 1 mark for two of them.', ring=['still pond', 'wool jumper', 'polished metal tray', 'brick wall', 'new shiny spoon']))
E_.q('A lamp lights a book. Huy can see the book.', part(2, 'Draw two straight arrows to show how light lets Huy see the book.', 'an arrow from the lamp to the book, then an arrow from the book to the eye', '1 mark for each arrow with its head pointing the right way.', none=True),
     pic=draw(500, 230, C(70, 55, 26, '#FFE08A', sw=2.5), [L(70 + dx, 55 + dy, 70 + 1.5 * dx, 55 + 1.5 * dy, sw=2) for dx, dy in ((0, -28), (-28, 0), (-20, -20), (20, -20))], T(70, 115, 'lamp', size=19), poly([(200, 190), (250, 172), (300, 190), (300, 205), (250, 188), (200, 205)], '#9DC3F2', sw=2.5), T(250, 225, 'book', size=19), eye(430, 60), T(430, 115, 'eye', size=19)),
     alt='A lamp at the top left, an open book in the middle at the bottom, and an eye at the top right.')
E_.q('A ray of light hits a flat mirror. The dashed line is at a right angle to the mirror.', part(1, 'Draw the reflected ray on the picture.', 'a ray going up to the right from the point where the ray hits, at the same angle to the dashed line', 'The angle on the right must look equal to the angle on the left.', none=True), part(1, 'The angle marked is 40°. What is the angle of reflection?', '40°', unit='°'),
     pic=draw(440, 210, R(40, 180, 360, 14, '#C9D1DC', sw=2), T(60, 172, 'mirror', 'start', 18), L(220, 180, 220, 15, sw=2, dash='7 6'), arrow(92, 27, 220, 180, '#C0392B', 4), path('M220 120 Q200 120 181 134', 'none', sw=2), T(190, 108, '40°', size=19)),
     alt='A ray comes down from the left and hits a flat mirror. The angle between the ray and the dashed line is 40 degrees.')
E_.q('The drawing shows a periscope. Ana uses it to look over a wall at a tree.', part(2, 'Draw the path of light from the tree to Ana’s eye.', 'light goes straight from the tree to the top mirror, down to the bottom mirror, then straight to the eye', '1 mark for: it turns down at the top mirror. 1 mark for: it turns towards the eye at the bottom mirror.', none=True), part(1, 'Ana takes out the bottom mirror. Why can Ana not see the tree now?', 'The light goes straight down and is not reflected into Ana’s eye.', lines=2),
     pic=draw(500, 365, L(180, 30, 280, 30, sw=3), L(280, 130, 280, 330, sw=3), L(280, 330, 180, 330, sw=3), L(180, 30, 180, 230, sw=3), L(195, 115, 265, 45, '#1F5FBF', 7), L(195, 315, 265, 245, '#1F5FBF', 7),
              C(440, 75, 36, '#BFE3C6', sw=2.5), R(432, 109, 16, 45, '#C9A57B'), T(440, 180, 'tree', size=19), R(330, 130, 26, 195, '#D9C3A0', sw=2.5), T(343, 352, 'wall', size=19), eye(90, 280), T(90, 325, 'eye', size=19)),
     alt='A periscope tube with an opening at the top facing a tree and an opening at the bottom facing an eye. It has a slanting mirror at the top and another at the bottom. A wall stands between.', hard=True)

E_.section('Refraction')
E_.q('', part(1, 'A lens that is thicker in the middle than at the edges is a ▭ lens.', 'convex', 'Also accept: converging.', none=True), part(1, 'White light through a prism makes a band of colours called a ▭.', 'spectrum', none=True))
E_.q('A prism splits white light into colours. Some colours are missing from this list.', part(2, 'Write the two missing colours: red, orange, ▭, green, blue, indigo, ▭.', 'yellow, violet', '1 mark for each colour in its place. Accept: purple for violet.', none=True))
E_.q('Three rays of light pass through a lens. They meet at point K.', part(1, 'What do we call point K?', 'the focal point', 'Accept: focus.'), part(1, 'Write one object that has a lens like this.', 'magnifying glass / camera / glasses / telescope / microscope / the eye', 'Any one.'),
     pic=draw(480, 210, path('M200 20 Q250 105 200 190 Q150 105 200 20 Z', '#CFE6F7', '#1F5FBF', sw=2.5), [[L(30, y, 200, y, '#C0392B', 3), L(200, y, 370, 105, '#C0392B', 3), L(370, 105, 440, 105 + (105 - y) * 70 / 170, '#C0392B', 3)] for y in (55, 105, 155)], C(370, 105, 5, INK), T(370, 80, 'K', size=23, w=700)),
     alt='Three parallel rays enter a lens that is thicker in the middle. They bend and cross at point K.')
E_.q('A boy sees a fish in a pond. It seems to be at P, drawn with dashes.', part(1, 'He wants to touch the fish with a stick. Should he aim above P, at P or below P?', 'below P'), part(2, 'Why is the fish not really where it seems to be?', 'Light from the fish bends as it leaves the water. Our eyes think light travels in a straight line, so the fish seems higher up.', '1 mark for: light bends (refracts). 1 mark for: where it happens (as it leaves the water into the air).', lines=2),
     pic=draw(500, 240, R(20, 100, 460, 130, '#CFE6F7', 'none'), L(20, 100, 480, 100, '#1F5FBF', 3), eye(80, 35), arrow(200, 100, 115, 50, '#C0392B', 3), L(200, 100, 290, 153, '#C0392B', 2.5, dash='7 6'),
              path('M288 170 A30 13 0 1 0 348 170 A30 13 0 1 0 288 170 M346 170 L368 158 L368 182 Z', 'none', sw=2.5, dash='7 5'), T(318, 147, 'P', size=23, w=700)),
     alt='An eye above a pond. A line of light goes from the water surface to the eye. A dashed line carries straight on into the water to a fish at P, drawn with a dashed outline.', hard=True)

E_.section('The Solar System')
E_.q('The planets are in order from the Sun. Two names are missing.', part(2, 'Write the missing planets: Mercury, ▭, Earth, Mars, ▭, Saturn.', 'Venus, Jupiter', '1 mark for each planet in its place.', none=True))
E_.q('The drawing shows sunlight falling on the Earth. K and L are two places.', part(1, 'Which place has night now?', 'L'), part(1, 'Why will place K have night about 12 hours later?', 'The Earth spins, so K turns away from the Sun.', lines=1),
     pic=draw(480, 230, C(60, 115, 48, '#FFE08A', sw=2.5), T(60, 122, 'Sun', size=21, w=700), [arrow(130, y, 240, y, '#E08A1E', 3) for y in (60, 115, 170)], C(350, 115, 85, '#9DC3F2', sw=2.5), path('M350 30 A85 85 0 0 1 350 200 Z', '#3B4A66', sw=2.5), C(280, 100, 6, '#C0392B'), T(300, 108, 'K', size=23, w=700), C(420, 130, 6, '#fff'), T(398, 138, 'L', size=23, w=700, fill='#fff')),
     alt='The Sun on the left and the Earth on the right. The half of the Earth facing the Sun is light and the other half is dark. K is on the light side and L is on the dark side.')
def moon(x, t, kind):
    d = {'full': '', 'new': C(x, 60, 45, '#3B4A66', sw=2.5), 'half': path(f'M{x} 15 A45 45 0 0 0 {x} 105 Z', '#3B4A66', sw=2), 'crescent': path(f'M{x} 15 A45 45 0 0 0 {x} 105 A26 45 0 0 0 {x} 15 Z', '#3B4A66', sw=2)}[kind]
    return [C(x, 60, 45, '#FFF3C4', sw=2.5), d, T(x, 140, t, size=22, w=700)]
E_.q('The drawings show the Moon on four nights. The dark part is in shadow.', part(1, 'Which drawing shows a full Moon?', 'R'), part(1, 'Which drawing shows a crescent Moon?', 'P'),
     pic=draw(520, 150, moon(65, 'P', 'crescent'), moon(195, 'Q', 'half'), moon(325, 'R', 'full'), moon(455, 'S', 'new')), alt='Four Moons. P has a thin bright curve on the right. Q is bright on its right half. R is all bright. S is all dark.')
E_.q('Leo says, “The Moon changes shape because it makes less light on some nights.”', part(2, 'What is wrong with Leo’s idea?', 'The Moon makes no light and does not change shape. It reflects sunlight, and as it goes round the Earth we see more or less of its lit half.', '1 mark for: the Moon makes no light, it reflects sunlight. 1 mark for: we see different amounts of the lit half as it orbits the Earth.', lines=3), part(1, 'About how long is it from one full Moon to the next?', 'about one month (29 or 30 days)', 'Accept 28 to 30 days.'), hard=True)
E_.save()
