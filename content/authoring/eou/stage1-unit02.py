import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage1-unit02')
E_.section('Sound sources')
E_.q('Look at the pictures.', part(2, 'Put a ring round the three sound sources.', 'drum, dog, bell', '2 marks for all three and no other. 1 mark for two of them.', ring=['@socks', '@drum', '@rock', '@dog', '@bell', '@pillow']))
E_.q('Think of your home.', part(1, 'Write one thing that makes a sound.', 'any one thing: clock, phone, TV, tap, door, dog …', 'Spelling does not matter.'))
E_.q('Lan closes her eyes.\nShe hears three sounds.', part(2, 'Draw lines from the sounds to their sources.\nOne picture is not needed.', 'moo – cow; beep beep – car; tick tock – clock', '2 marks for all three. 1 mark for one or two.', match=(['moo', 'beep beep', 'tick tock'], ['@car', '@teddy', '@clock', '@cow'])), hard=True)
E_.section('Loud and quiet')
E_.q('Some sounds are loud.\nSome are quiet.', part(2, 'Write loud or quiet in each box.', 'thunder: loud; whisper: quiet; a leaf falls: quiet; fire engine: loud', '2 marks for all four. 1 mark for two or three.', table=(['Sound', 'Loud or quiet?'], [['thunder', ''], ['a whisper', ''], ['a leaf falls', ''], ['a fire engine', '']])))
E_.q('Ben stands next to a loud machine.', part(1, 'Finish: Ben must cover his ▭.', 'ears', none=True))
beat = lambda x, up, t: [art('drum', x, 170, 130), arrow(x - 80, 170 - up, x - 80, 165, sw=5), T(x, 262, t, size=22, w=700)]
E_.q('Zara taps one drum two times.\nThe arrow shows how hard she taps.', part(1, 'Which tap is louder, P or Q?', 'P'), part(1, 'Zara wants a very quiet beat.\nRing how she must tap.', 'gently', ring=['fast', 'hard', 'gently', 'slowly']), pic=draw(520, 270, beat(150, 140, 'P'), beat(400, 45, 'Q')), alt='Two drums. A long arrow points down next to drum P. A short arrow points down next to drum Q.', hard=True)
E_.section('Sound moves')
kid = lambda x, t: [art('boy', x, 90, 80), T(x, 156, t, size=22, w=700)]
E_.q('A bell rings.', part(1, 'Who hears the loudest sound?', 'K', 'K is the nearest to the bell.'), part(1, 'Who hears the quietest sound?', 'M'), pic=draw(520, 170, art('bell', 50, 84, 84), kid(150, 'K'), kid(300, 'L'), kid(470, 'M'), L(10, 132, 510, 132, sw=2)), alt='A bell on the left. Child K stands near it, child L further away and child M at the far end.')
E_.q('A plane comes nearer and nearer.', part(1, 'Finish: The sound gets ▭.', 'louder', none=True))
E_.q('Huy walks away from a small clock.\nHe writes what he hears.', part(1, 'How many steps away is the sound quiet?', '5'), part(1, 'Huy goes 12 steps away.\nWhat does he hear?', 'nothing / no sound', 'At 9 steps he hears no more, so further away he hears nothing.'), table=(['Steps', 'What Huy hears'], [['2', 'loud'], ['5', 'quiet'], ['9', 'no sound']]), hard=True)
E_.save()
