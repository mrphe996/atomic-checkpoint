import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage3-unit03')
torch = lambda x, y, d=1: [R(x - 40 if d > 0 else x, y - 16, 40, 32, '#9DC3F2', sw=2.5, rx=4), poly([(x, y - 16), (x + 20 * d, y - 28), (x + 20 * d, y + 28), (x, y + 16)], '#FFE08A', sw=2.5)]
wall = lambda x, top, bot: [R(x, top, 16, bot - top, '#E8E2D6', sw=2), T(x + 8, bot + 24, 'wall', size=18)]

E_.section('Shadows')
E_.q('A torch shines on a ball in a dark room.', part(1, 'Draw the shadow of the ball on the wall.', 'a dark patch on the wall, behind the ball, level with it', 'Any clear dark mark on the wall, opposite the torch.', none=True), part(1, 'Why is there a shadow there?', 'The ball blocks the light.', lines=1),
     pic=draw(500, 220, torch(80, 100), T(60, 160, 'torch', size=18), C(250, 100, 30, '#F6A96B', sw=2.5), T(250, 160, 'ball', size=18), wall(440, 15, 185)), alt='A torch on the left, a ball in the middle and a wall on the right.')
E_.q('The Sun shines on a tree.', part(1, 'Write the letter of the place where the shadow falls.', 'K'), part(1, 'Finish the sentence. Light travels in ▭ lines.', 'straight', none=True),
     pic=draw(500, 220, art('sun', 440, 45, 80), art('tree', 250, 125, 150), L(20, 196, 480, 196, '#777', sw=2), [[C(x, y, 17, '#fff', sw=2), T(x, y + 7, t, size=20, w=700)] for x, y, t in ((110, 175, 'K'), (400, 175, 'L'), (100, 45, 'M'))]),
     alt='A tree on flat ground. The Sun is high on the right. K is on the ground left of the tree, L on the ground to the right, M in the sky.')
E_.q('Mia wants a shadow of her toy bear on the wall. She sees no bear shadow.', part(1, 'Why is there no shadow of the bear on the wall?', 'The bear is behind the torch, so it does not block the light.', 'Accept: the bear is not in the light / not between the torch and the wall.', lines=1), part(1, 'Where should Mia put the bear?', 'between the torch and the wall (in the light)', lines=1),
     pic=draw(500, 220, art('teddy', 75, 110, 110), torch(230, 115), T(210, 175, 'torch', size=18), wall(440, 15, 185)), alt='A toy bear on the left, then a torch that points to the right, then a wall.', hard=True)

E_.section('Changing shadows')
post = lambda x, l, t: [R(x - 5, 80, 10, 90, '#B07A3A', sw=2), R(x - 5 - l, 170, l, 11, '#555', '#555', sw=1), T(x, 215, t, size=22, w=700)]
E_.q('Both pictures show the same post on the same sunny day.', part(1, 'Which picture was made at midday?', 'P', unit=''), part(1, 'Where is the Sun in the sky at midday?', 'high (high in the sky)', lines=1),
     pic=draw(500, 225, L(20, 170, 480, 170, '#777', sw=2), post(140, 30, 'P'), post(390, 130, 'Q')), alt='Two pictures of a post. P has a short shadow. Q has a long shadow.')
E_.q('A puppet and a wall stay where they are.', part(1, 'Write one way to make the puppet’s shadow bigger.', 'Move the torch (light) nearer to the puppet.', 'Do not accept moving the puppet or the wall.', lines=1))
E_.q('At 9 o’clock, Noor draws round her shadow. At 3 o’clock she stands on the same spot.', part(1, 'Her new shadow does not fit the drawing. What is different about it?', 'The shadow points a different way (it has moved round).', 'Accept: it points the other way / it is on another side.', lines=1), part(1, 'Why has it changed?', 'The Sun has moved across the sky (the Sun seems to move).', lines=1), hard=True)

E_.section('Transparent and opaque')
E_.q('', part(2, 'Put a ring round the three opaque things.', 'a brick; a metal pan; a wooden lid', '2 marks for all three and no other. 1 mark for two of them.', ring=['a brick', 'clear water', 'a metal pan', 'cling film', 'a wooden lid']))
E_.q('Grandma keeps rice in jars. She wants to see how much is left.', part(1, 'Should her jar be transparent or opaque?', 'transparent'), part(1, 'Say why.', 'Light goes through it, so she can see the rice without opening it.', 'Accept: she can see through it.', lines=1))
E_.q('Sam’s sunglasses are very dark. Sam can see the road clearly through them.', part(2, 'Sam says, “They are dark, so they are opaque.” Is Sam right? Say why.', 'No. Light goes through them (Sam can see clearly), so they are not opaque. They are transparent.', '1 mark for no. 1 mark for: light goes through / you can see through them.', lines=2), hard=True)

E_.section('Translucent materials')
def fish(x, o): return f'<g opacity="{o}">{art("fish", x, 90, 90)}</g>'
sheets = [R(x - 65, 30, 130, 120, 'none', sw=3) for x in (90, 250, 410)]
E_.q('A card with a fish on it is behind each sheet.', part(2, 'Write transparent, translucent or opaque for each sheet.', 'P: transparent; Q: translucent; R: opaque', '2 marks for all three. 1 mark for one.', table=(['Sheet', 'Kind of material'], [['P', ''], ['Q', ''], ['R', '']])),
     pic=draw(500, 190, fish(90, 1), fish(244, .2), fish(256, .2), R(185, 30, 130, 120, 'rgba(255,255,255,0.45)', 'none'), R(345, 30, 130, 120, '#8B5A2B', 'none'), sheets, [T(x, 180, t, size=22, w=700) for x, t in ((90, 'P'), (250, 'Q'), (410, 'R'))]),
     alt='Three sheets, each in front of a fish card. Through P the fish is clear. Through Q it is faint and blurry. At R no fish can be seen.')
E_.q('Leo shines a torch through a pile of thin tracing paper.', part(1, 'What happens to the light on the wall when he adds more sheets?', 'It gets dimmer (less light gets through).', 'Accept: darker / less bright.', lines=1), part(1, 'Is the pile of 40 sheets transparent, translucent or opaque?', 'opaque'), table=(['Number of sheets', 'Light on the wall'], [['1', 'bright'], ['5', 'dim'], ['10', 'very dim'], ['40', 'no light']]))
E_.q('Mai needs a tent window. It must let light in. Nobody must see in clearly.', part(2, 'She has two pieces of plastic. How can she test which one to use?', 'Hold each piece in front of a picture (or torch). Choose the one that lets light through but makes the picture look blurry.', '1 mark for a test: look through each, or shine a torch through each. 1 mark for how to choose: light gets through but things look blurry.', lines=3), hard=True)
E_.save()
