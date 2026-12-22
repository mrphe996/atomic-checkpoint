import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage5-unit02')
E_.section('How sounds are made')
E_.q('Lan hits a metal bell and it rings. Then she grabs the bell with her hand.', part(1, 'Why does the sound stop?', 'Her hand stops the bell vibrating.', lines=1))
E_.q('Ben puts one ear on a long metal fence. Far away, Mia taps the fence with a stick.', part(2, 'Write 1, 2, 3 and 4 in the boxes to show the order.', 'taps 1, fence vibrates 2, vibrations travel along the metal 3, Ben hears 4', '2 marks for all four. 1 mark for two in the right place.',
     order=['The vibrations travel along the metal.', 'Ben hears the tap.', 'Mia taps the fence.', 'The fence starts to vibrate.']))
E_.q('Two astronauts work outside their spacecraft with their radios off. They cannot hear each other. Then their helmets touch, and now they can hear a shout.',
     part(2, 'Explain why they can hear only when the helmets touch.', 'There is no air in space to carry the vibrations. When the helmets touch, the vibrations pass through the solid helmets.', '1 mark for: no air (nothing) in space to carry sound. 1 mark for: vibrations travel through the helmets.', lines=2), hard=True)

E_.section('Volume and pitch')
def screen(x, amp, waves, t):
    pts = ' '.join(f'{"M" if i == 0 else "L"}{x + i} {85 - amp * math.sin(2 * math.pi * waves * i / 150):.1f}' for i in range(151))
    return [R(x, 10, 150, 150, '#fff', sw=2), L(x, 85, x + 150, 85, '#999', sw=1, dash='5 4'), path(pts, 'none', '#1F5FBF', sw=3), T(x + 75, 190, t, size=21, w=700) if t else '']
E_.q('A computer shows the waves of three sounds, P, Q and R. The screens have the same scale.', part(1, 'Which sound is the quietest?', 'Q', 'Q has the smallest (lowest) waves.'), part(1, 'Which sound has the highest pitch?', 'R', 'R has the most waves, close together.'), part(1, 'Which two sounds have the same pitch?', 'P and Q'),
     pic=draw(520, 200, screen(10, 60, 2, 'P'), screen(185, 20, 2, 'Q'), screen(360, 60, 5, 'R')), alt='Three wave screens. P has two tall waves. Q has two low waves. R has five tall waves close together.')
E_.q('Kofi hits a drum once. The sound slowly fades away.', part(1, 'Finish. The vibrations of the drum skin get ▭.', 'smaller', 'Accept "weaker". Not "slower".', none=True), part(1, 'A computer shows the sound wave. How does its height change?', 'The waves get lower (shorter in height).', 'Accept "smaller".'))
E_.q('Box K shows the wave of one sound.', part(2, 'In box L, draw a sound with the same volume but a higher pitch.', 'waves as tall as in K, with more waves in the box (closer together)', '1 mark for waves of the same height as K. 1 mark for more than two waves in the box.', none=True),
     pic=draw(520, 200, screen(60, 40, 2, 'K'), screen(310, 40, 2, '')[:2], T(385, 190, 'L', size=21, w=700)), alt='Box K has two waves. Box L is empty, with a dotted middle line.', hard=True)

E_.section('Changing the volume of sound')
def house(x, t): return [art('house', x, 100, 80), T(x, 166, t, size=21, w=700)]
E_.q('A road drill is working. Three houses are near it.', part(1, 'In which house does the drill sound the quietest?', 'house M'), part(1, 'Why is it quietest there?', 'It is the furthest from the drill.', lines=1),
     part(1, 'Sam lives in house K. Write one way to make the drill sound quieter indoors.', 'close the windows / use double windows / hang thick curtains / wear ear defenders or ear plugs', 'Any one sensible way. Moving house is not accepted.', lines=1),
     pic=draw(560, 172, R(15, 70, 34, 50, '#F6A96B', sw=2.5), L(32, 70, 32, 35, sw=5), L(14, 35, 50, 35, sw=5), L(32, 120, 32, 140, sw=6), T(34, 166, 'drill', size=19), L(0, 140, 560, 140, sw=2), house(150, 'K'), house(300, 'L'), house(500, 'M')),
     alt='A road drill on the left. House K is near it, house L is further away and house M is much further away.')
E_.q('Ana wraps a buzzer in a wool scarf. She reads a sound meter three times.', part(1, 'Which reading does not fit with the others?', 'Try 2 (70 dB)'), part(1, 'Write one thing that could make this reading so high.', 'the scarf slipped off or came loose / there was another noise / the meter was closer to the buzzer', 'Any one sensible reason.', lines=1),
     table=(['Try', '1', '2', '3'], [['Sound meter reading', '48 dB', '70 dB', '49 dB']]))
E_.q('Huy tests two materials round a ringing alarm clock. The table shows what he does.', part(2, 'Write two changes that make his test fair.', 'use the same number of layers (same thickness) / listen from the same distance', '1 mark for each. Accept the same clock or the same listener as one of them only if it is not already one of the two above.', lines=2),
     table=(['Material', 'Layers', 'Distance to Huy'], [['card', '1', '1 m'], ['towel', '4', '3 m']]), hard=True)

E_.section('Changing the pitch of sound')
pipes = draw(560, 130, [[R(x - 22, 12, 44, h * 0.75, '#FFE08A', sw=2.5), E(x, 12, 22, 6, '#fff', sw=2), T(x, 123, t, size=21, w=700)] for x, h, t in ((70, 80, 'P'), (200, 115, 'Q'), (330, 50, 'R'), (460, 98, 'S'))])
E_.q('Mai blows across the top of four pipes.', part(1, 'Which pipe plays the lowest note?', 'Q'), part(1, 'Mai wants pipe S to play the same note as pipe P. What can she do to pipe S?', 'cut it (make it shorter) so it is as long as pipe P', 'Accept "make it shorter".', lines=1), part(1, 'What vibrates to make the sound inside a pipe?', 'the air'),
     pic=pipes, alt='Four closed-bottom pipes of different lengths, labelled P, Q, R and S. Q is the longest, then S, then P, and R is the shortest.')
E_.q('A bee beats its wings about 200 times each second. A mosquito beats its wings about 600 times each second.', part(2, 'Which makes the higher sound? Say why.', 'The mosquito. Its wings vibrate faster (more times each second).', '1 mark for the mosquito. 1 mark for faster vibrations (more each second).', lines=1))
E_.q('', part(2, 'Zara’s toy harp has a very short string. Write two ways to make its note lower.', 'use a thicker string / make it looser (less tight)', '1 mark for each. Making it longer is not accepted: it must stay short.', lines=1), hard=True)
E_.save()
