import sys; sys.path.insert(0, 'tools')
from pc_print import *
E_ = UnitTest('stage12-unit07')
def month(name, start, days):
    out = [R(5, 5, 490, 44, LBL, sw=2.5), T(250, 36, name, size=26, w=700)] + [[R(5 + i * 70, 49, 70, 38, '#EEF4FC', sw=1.5), T(40 + i * 70, 75, d, size=20, w=700)] for i, d in enumerate(('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'))]
    rows = (start + days + 6) // 7
    out += [R(5 + k % 7 * 70, 87 + k // 7 * 40, 70, 40, '#fff', sw=1.5) for k in range(rows * 7)] + [T(40 + (start + d) % 7 * 70, 114 + (start + d) // 7 * 40, str(d + 1), size=22) for d in range(days)]
    return draw(500, 92 + rows * 40, out)
E_.section('Units of time')
E_.q('Some times are short and some long.', part(2, 'Write 1, 2, 3, 4 in the boxes.\nStart with the shortest time.', 'week 3, minute 1, year 4, day 2', '2 marks for all four. 1 mark if the shortest and longest are right.', order=['a week', 'a minute', 'a year', 'a day']))
E_.q('Each time can be said another way.', part(2, 'Draw lines to match.\nOne box is not needed.', '1 minute – 60 seconds; 1 day – 24 hours; 1 week – 7 days; 1 year – 12 months', '2 marks for all four. 1 mark for two or three.', match=(['1 minute', '1 day', '1 week', '1 year'], ['7 days', '12 months', '60 seconds', '30 hours', '24 hours'])))
E_.q('How long do things take?', part(2, 'Write seconds, minutes or hours.', 'clap once: seconds; brush your teeth: minutes; sleep all night: hours', '2 marks for all three. 1 mark for two.', table=(['What you do', 'seconds, minutes or hours?'], [['clap your hands once', ''], ['brush your teeth', ''], ['sleep all night', '']])))
E_.q('Sam stays with Gran for 3 weeks.\nHuy stays with Gran for 18 days.', part(1, 'How many days is 3 weeks?', '21'), part(1, 'Who stays longer?', 'Sam', 'Give this mark if it is right for the number of days above.'), hard=True)
E_.section('The calendar and dates')
E_.q('Here is one month.', part(1, 'What day of the week is 8th April?', 'Wednesday', 'Spelling does not matter.'), part(1, 'What is the date of the second Friday?', '10th April', 'Accept 10 or 10th.'), pic=month('April', 2, 30), alt='A calendar for April. 1st April is a Wednesday. The month has 30 days.')
E_.q('The months go in order.', part(2, 'Write the two missing months in the empty boxes.', 'June and September', '1 mark for each. Spelling does not matter.', none=True),
     pic=draw(600, 80, [[R(5 + i * 148, 10, 140, 60, '#fff' if not m else '#EEF4FC', sw=2.5), T(75 + i * 148, 48, m, size=26, w=700) if m else ''] for i, m in enumerate(('', 'July', 'August', ''))]), alt='Four boxes in a row: empty, July, August, empty.')
E_.q('We write a date as day/month.', part(2, 'Fill in the table.', '9th May: 9\u2060/\u20605; 3\u2060/\u206011: 3rd November', '1 mark for each row.', table=(['Date in words', 'Date in numbers'], [['9th May', ''], ['', '3\u2060/\u206011']])),
     pic=draw(160, 130, art('cake', 80, 65, 120)), alt='A birthday cake.')
E_.q('Lan has a party on the last Saturday in June.', part(1, 'Write the party date in numbers (day/month).', '27\u2060/\u20606', 'The last Saturday is 27th June.'), part(1, 'Lan sends the cards one week before.\nWhat is that date?', '20th June', 'Accept 20 or 20\u2060/\u20606. Give this mark if it is one week before the date above.'),
     pic=month('June', 0, 30), alt='A calendar for June. 1st June is a Monday. The month has 30 days.', hard=True)
E_.save()
