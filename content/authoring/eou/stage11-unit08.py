import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage11-unit08')
days = ['Friday', 'Sunday', 'Tuesday', 'Wednesday', 'Saturday', 'Monday', 'Thursday']
E_.section('Days and parts of the day')
E_.q('Think about one school day.', part(2, 'Write 1, 2, 3, 4 in the boxes.\nStart with the first thing.', 'wake up 1, eat lunch 2, go home 3, go to sleep 4', '2 marks for all four. 1 mark if two are right.', order=['eat lunch', 'wake up', 'go to sleep', 'go home']))
E_.q('Think about your week.', part(2, 'Ring the two weekend days.', 'Saturday and Sunday', '1 mark for each. Take 1 mark off for extra rings.', ring=days))
car = lambda i, t: [R(8 + i % 4 * 128, 10 + i // 4 * 90, 118, 52, '#fff' if len(t) == 1 else '#EEF4FC', sw=2.5, rx=6), T(67 + i % 4 * 128, 43 + i // 4 * 90, t, size=19 if len(t) > 1 else 26, w=700), C(36 + i % 4 * 128, 70 + i // 4 * 90, 9, '#555'), C(98 + i % 4 * 128, 70 + i // 4 * 90, 9, '#555')]
E_.q('The day train has two names missing.', part(2, 'Draw lines from P and Q to days.', 'P – Tuesday; Q – Friday', '1 mark for each.', match=(['P', 'Q'], ['Friday', 'Monday', 'Tuesday'])),
     pic=draw(520, 170, [car(i, t) for i, t in enumerate(['Monday', 'P', 'Wednesday', 'Thursday', 'Q', 'Saturday', 'Sunday'])]), alt='A train of seven carriages for the days of the week. Two carriages have letters.')
E_.q('Mai swims the day after Wednesday.\nOmar swims two days after Mai.', part(1, 'Ring the day Mai swims.', 'Thursday', ring=days), part(1, 'Ring the day Omar swims.', 'Saturday', ring=days), hard=True)

E_.section("O'clock")
E_.q('Read the clocks.', part(1, 'Clock K shows ☐ o\'clock.', '2', none=True), part(1, 'Clock L shows ☐ o\'clock.', '7', none=True), part(1, 'Clock M shows ☐ o\'clock.', '11', none=True),
     pic=clocks((2, 0), (7, 0), (11, 0)), alt='Three clocks K, L and M with hands.')
E_.q('These clocks have no hands.', part(1, "Draw hands on K for 5 o'clock.", 'long hand to 12, short hand to 5', 'The hands must be clearly different lengths.', none=True), part(1, "Draw hands on L for 9 o'clock.", 'long hand to 12, short hand to 9', none=True),
     pic=clocks(None, None), alt='Two clock faces with numbers and no hands.')
E_.q('All three clocks show one morning.', part(2, 'Write 1, 2, 3. Start with the earliest.', 'L 1 (7 o\'clock), M 2 (9 o\'clock), K 3 (10 o\'clock)', '2 marks for all three. 1 mark if one is right.', order=['K', 'L', 'M']),
     pic=clocks((10, 0), (7, 0), (9, 0)), alt='Three clocks K, L and M with hands.')
E_.q('Noor says this clock shows 12 o\'clock.', part(1, 'What time does it really show?', "6 o'clock"), part(1, 'Finish: Noor read the ▭ hand.', 'long', 'Accept "long", "big" or "minute". The short hand tells the hour.', none=True),
     pic=clocks((6, 0)), alt='One clock. The two hands point different ways.', hard=True)
E_.save()
