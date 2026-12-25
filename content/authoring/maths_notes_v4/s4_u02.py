# -*- coding: utf-8 -*-
"""Stage 4 · Unit 2 Time and timetables – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, short, explain
from maths_notes_v4.s5_u16 import hm, tm

NOTES = {}

# =====================================================================================================
# 2.1 Time
# =====================================================================================================
NOTES[(2, "2.1")] = L(
    H("Two clocks",
      "The oven clock says **18:30**. The kitchen wall clock says **6:30**.",
      "Do they show the same time? How do you know? Think before you read on."),
    R("Telling the time",
      "Half past 6 = 6:30.",
      qq=num("m4u02s1t01", "How many minutes in 1 hour?", 60, "", "60.")),
    I("12-hour and 24-hour clocks",
      "A **12-hour clock** uses a.m. (midnight to midday) and p.m. (midday to midnight). A **24-hour clock** counts the hours from 00 to 23.",
      table=[["12-hour", "24-hour"], ["6:30 a.m.", "06:30"], ["12:00 midday", "12:00"], ["6:30 p.m.", "18:30"], ["11:45 p.m.", "23:45"]],
      then=["For p.m. times, **add 12** to the hour: 6:30 p.m. = 18:30. Both clocks show the same time in the evening."]),
    I("Units of time",
      table=[["Unit", "Equals"], ["1 minute", "60 seconds"], ["1 hour", "60 minutes"], ["1 day", "24 hours"], ["1 week", "7 days"], ["1 year", "12 months (365 or 366 days)"]],
      then=["To change a bigger unit to a smaller one, **multiply**: 3 hours = 3 × 60 = 180 minutes."]),
    Y("Convert",
      tm("m4u02s1t02", "4:15 p.m. in 24-hour time?", "16:15", "", "16:15.")),
    M("How do I change between 12-hour and 24-hour time?",
      "a.m. times: keep the hour (write 2 digits: 07:20).",
      "p.m. times (after 12:59): add 12 to the hour.",
      "24-hour times above 12: subtract 12 and write p.m.",
      "Midnight is 00:00; midday is 12:00."),
    W("To 24-hour",
      "9:05 p.m.",
      [("9 + 12 = 21", "")],
      "21:05"),
    W("To 12-hour",
      "14:40.",
      [("14 − 12 = 2", "")],
      "2:40 p.m."),
    W("Morning",
      "07:10.",
      [("before 12", "")],
      "7:10 a.m."),
    W("Units",
      "How many minutes in 2½ hours?",
      [("2 × 60 = 120", ""), ("+ 30", "")],
      "150 minutes"),
    Y("Units",
      num("m4u02s1t03", "How many days in 3 weeks?", 21, "", "21.")),
    ER("Adding 12 in the morning",
       "8:20 a.m. in 24-hour time.",
       ["8 + 12 = 20:20"],
       0,
       "a.m. times keep the hour: 08:20.",
       [("08:20", "")],
       "Find the first wrong line.", id="m4u02s1t04"),
    X("Adding 12 to a.m. times",
      "Only p.m. hours get 12 added."),
    T("Real life",
      "Train stations, airports and phones often use the 24-hour clock so nobody mixes up morning and evening."),
    K("What to remember",
      "a.m. = morning; p.m. = afternoon/evening.",
      "p.m. → add 12 for 24-hour time.",
      "60 s = 1 min; 60 min = 1 h; 24 h = 1 day; 7 days = 1 week."),
    stops=[
        (0, mcq("m4u02s1k01", "It is evening. The oven clock says 18:30 and the clock on the wall says 6:30. Do they show the same time?", [("yes", True, ""), ("no", False, "On the oven clock 13 is 1 o’clock and 14 is 2 o’clock in the afternoon. What is 18?")], "For times after midday the oven clock goes on counting: 13, 14, 15 …", "6 + 12 = 18, so 6:30 in the evening is 18:30.")),
        (4, tm("m4u02s1k02", "11:45 p.m. in 24-hour time?", "23:45", "For p.m. times, what do you add to the hour?", "11 + 12 = 23, so it is 23:45.", mis=[[["2345"], "The time is right. Write it like 09:30."]])),
        (9, num("m4u02s1k03", "Minutes in 3 hours?", 180, "", "")),
        (14, tm("m4u02s1k04", "Quick check: 8:20 a.m. in 24-hour time?", "08:20", "Is 8:20 a.m. in the morning or in the evening?", "Only p.m. hours get 12 added, so it is 08:20.", mis=[[["0820", "820", "8:20 am", "8:20 a.m."], "The time is right. Write it like 09:30."]])),
    ],
    practice={
        "req": [
            tm("m4u02s1r01", "3:00 p.m.?", "15:00", "", "", obj="O1"),
            tm("m4u02s1r02", "10:25 a.m.?", "10:25", "", "", obj="O1"),
            tm("m4u02s1r03", "7:50 p.m.?", "19:50", "", "", obj="O1"),
            mcq("m4u02s1r04", "13:30 in 12-hour time?", [("1:30 p.m.", True, ""), ("3:30 p.m.", False, "")], "", "", obj="O1"),
            mcq("m4u02s1r05", "22:00 in 12-hour time?", [("10:00 p.m.", True, ""), ("2:00 p.m.", False, "")], "", "", obj="O1"),
            num("m4u02s1r06", "Seconds in 2 minutes?", 120, "", "", obj="O1"),
            num("m4u02s1r07", "Hours in 2 days?", 48, "", "", obj="O1"),
            num("m4u02s1r08", "Months in 1 year?", 12, "", "", obj="O1"),
        ],
        "prac": [
            num("m4u02s1p01", "Minutes in 1½ hours?", 90, "", "", obj="O1"),
            num("m4u02s1p02", "Days in 10 weeks?", 70, "", "", obj="O1"),
            num("m4u02s1p03", "How many hours is 240 minutes?", 4, "", "", obj="O1"),
            explain("m4u02s1p04", "Explain why 17:00 is 5:00 p.m.", [("subtract 12", ["12|twelve"]), ("afternoon / p.m.", ["p\\.?m|afternoon|evening|after"])], 2, "17 − 12 = 5, and it is after midday, so 5:00 p.m.", "", obj="O1"),
            tm("m4u02s1p05", "Quarter to ten at night?", "21:45", "", "", obj="O1"),
            mcq("m4u02s1p06", "Which is in the afternoon?", [("14:10", True, ""), ("04:10", False, "")], "", "", obj="O1"),
            num("m4u02s1p07", "Seconds in 1½ minutes?", 90, "", "", obj="O1"),
            mcq("m4u02s1p08", "Midnight in 24-hour time?", [("00:00", True, ""), ("12:00", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            num("m4u02s1a01", "* Advanced. Minutes in a whole day?", 1440, "24 × 60.", "", diff="H", obj="O1"),
            num("m4u02s1a02", "* Advanced. A film lasts 135 minutes. Whole hours?", 2, "120 min = 2 h, 15 min left.", "", diff="H", obj="O1"),
            explain("m4u02s1a03", "* Advanced. Why do airports use the 24-hour clock?", [("no a.m./p.m. confusion", ["confus|mix|a\\.?m|p\\.?m|clear|mistake"])], 1, "So no one confuses morning and evening times – there is no need for a.m. or p.m.", "", diff="H", obj="O1"),
        ],
        "more": [
            tm("m4u02s1m01", "2:00 p.m.?", "14:00", "", "", obj="O1"),
            tm("m4u02s1m02", "9:00 a.m.?", "09:00", "", "", obj="O1"),
            num("m4u02s1m03", "Minutes in 2 hours?", 120, "", "", obj="O1"),
            num("m4u02s1m04", "Days in 2 weeks?", 14, "", "", obj="O1"),
            mcq("m4u02s1m05", "20:00 is…", [("8:00 p.m.", True, ""), ("10:00 p.m.", False, "")], "", "", obj="O1"),
            num("m4u02s1m06", "Hours in 1 day?", 24, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 2.2 Timetables and time intervals
# =====================================================================================================
NOTES[(2, "2.2")] = L(
    H("Bus to the zoo",
      "The school bus timetable says: **School 08:40 → Park 09:05 → Zoo 09:35**.",
      "How long is the journey from school to the zoo? Try it before you read on."),
    R("Counting on",
      "From 08:40 to 09:00 is 20 minutes.",
      qq=num("m4u02s2t01", "Minutes from 10:45 to 11:00?", 15, "", "15.")),
    I("Reading timetables",
      "A **timetable** shows when things happen. Read **across** a row for one place, **down** a column for one bus.",
      table=[["Stop", "Bus A", "Bus B", "Bus C"], ["School", "08:40", "10:10", "13:25"], ["Park", "09:05", "10:35", "13:50"], ["Zoo", "09:35", "11:05", "14:20"]]),
    I("Finding time intervals",
      "Count on in two jumps: 08:40 → 09:00 (**20 min**) → 09:35 (**35 min**). Total **55 minutes**.",
      "Calendars help with longer intervals: from 3 June to 17 June is 14 days (2 weeks)."),
    Y("Read",
      tm("m4u02s2t02", "When does Bus B reach the park?", "10:35", "", "10:35.")),
    M("How do I find a time interval?",
      "Find the start and end times.",
      "Count on to the next o'clock.",
      "Count on the rest.",
      "Add the jumps (60 minutes = 1 hour)."),
    W("Timetable",
      "Bus C from school to zoo.",
      [("13:25 → 14:00 = 35 min", ""), ("14:00 → 14:20 = 20 min", "")],
      "55 minutes"),
    W("Longer interval",
      "09:50 to 12:15.",
      [("09:50 → 10:00 = 10 min", ""), ("10:00 → 12:00 = 2 h", ""), ("+ 15 min", "")],
      "2 h 25 min"),
    W("Which bus?",
      "Be at the zoo before 11:00.",
      [("Bus A 09:35 ✓, Bus B 11:05 ✗", "")],
      "Bus A"),
    W("Calendar",
      "From Monday 5 May to Monday 19 May.",
      [("two weeks", "")],
      "14 days"),
    Y("Interval",
      num("m4u02s2t03", "Minutes from School to Park on Bus A?", 25, "", "25.")),
    ER("Treating time like ordinary numbers",
       "08:40 to 09:35.",
       ["935 − 840 = 95 minutes"],
       0,
       "There are 60 minutes in an hour. Count on: 20 + 35 = 55 min.",
       [("55 minutes", "")],
       "Find the first wrong line.", id="m4u02s2t04"),
    X("Subtracting times like ordinary numbers",
      "Count on to the hour, then on again."),
    T("Real life",
      "Train, bus and cinema timetables help us plan when to leave and how long a trip takes."),
    K("What to remember",
      "Timetables: rows for places, columns for buses.",
      "Count on to the next hour, then the rest.",
      "60 minutes = 1 hour."),
    stops=[
        (0, num("m4u02s2k01", "Before you go on: minutes from 08:40 to 09:35?", 55, "", "")),
        (4, tm("m4u02s2k02", "Look at the timetable. When does Bus C get to the zoo?", "14:20", "Find the column for Bus C. Then go down to the row for the zoo.", "Bus C is at the zoo at 14:20.", mis=[[["11:05"], "That is Bus B."], [["13:50"], "That is the park. Go down one more row."], [["1420", "2:20 pm", "2:20 p.m."], "The time is right. Write it like 09:30."]], data={'head': ['Stop', 'Bus A', 'Bus B', 'Bus C'], 'rows': [['School', '08:40', '10:10', '13:25'], ['Park', '09:05', '10:35', '13:50'], ['Zoo', '09:35', '11:05', '14:20']]})),
        (9, hm("m4u02s2k03", "How long is it from 09:50 to 12:15?", 2, 25, "Count on to 10:00, then to 12:00, then to 12:15.", "10 minutes, 2 hours and 15 minutes: 2 h 25 min.", mis=[[["145 minutes", "145 min", "2:25", "2h25"], "That is right. Now write it in hours and minutes, like 1 h 40 min."]])),
        (14, num("m4u02s2k04", "Quick check: days from 5 May to 19 May?", 14, "", "")),
    ],
    practice={
        "req": [
            num("m4u02s2r01", "Minutes from 09:15 to 09:50?", 35, "", "", obj="O2"),
            num("m4u02s2r02", "Minutes from 14:30 to 15:10?", 40, "", "", obj="O2"),
            tm("m4u02s2r03", "When does Bus A leave school?", "08:40", "", "", obj="O2"),
            num("m4u02s2r04", "Minutes from Park to Zoo on Bus B?", 30, "", "", obj="O2"),
            hm("m4u02s2r05", "From 10:00 to 13:30?", 3, 30, "", "", obj="O2"),
            tm("m4u02s2r06", "45 minutes after 11:30?", "12:15", "", "", obj="O2"),
            num("m4u02s2r07", "Days from 1 March to 8 March?", 7, "", "", obj="O2"),
            mcq("m4u02s2r08", "Which bus arrives at the zoo at 11:05?", [("Bus B", True, ""), ("Bus A", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            hm("m4u02s2p01", "From 07:35 to 09:10?", 1, 35, "", "", obj="O2"),
            tm("m4u02s2p02", "A 1 h 20 min film starts 16:50. Ends?", "18:10", "", "", obj="O2"),
            mcq("m4u02s2p03", "Arrive at the zoo after lunch (after 13:00)?", [("Bus C", True, ""), ("Bus B", False, "")], "", "", obj="O2"),
            explain("m4u02s2p04", "Explain how to find the time from 10:40 to 11:15.", [("to 11:00 = 20", ["20"]), ("15 more = 35", ["35"])], 2, "10:40 → 11:00 is 20 min, then 15 min more: 35 minutes.", "", obj="O2"),
            num("m4u02s2p05", "How long after Bus A does Bus B leave school (minutes)?", 90, "", "", obj="O2"),
            num("m4u02s2p06", "Days in June and July together?", 61, "30 + 31.", "", obj="O2"),
            tm("m4u02s2p07", "A lesson ends at 14:05 after 50 minutes. Start?", "13:15", "", "", obj="O2"),
            num("m4u02s2p08", "A swim takes 1 h 15 min. In minutes?", 75, "", "", obj="O2"),
        ],
        "adv": [
            hm("m4u02s2a01", "* Advanced. From 21:30 to 01:15 the next morning?", 3, 45, "", "", diff="VH", obj="O2"),
            num("m4u02s2a02", "* Advanced. Buses leave every 25 minutes from 08:00. How many leave before 10:00?", 5, "08:00, 08:25, 08:50, 09:15, 09:40.", "", diff="H", obj="O2"),
            explain("m4u02s2a03", "* Advanced. Sam must be at the park by 10:30. Which bus should he catch and how long will he wait at the park?", [("Bus A", ["\\bA\\b"]), ("85 min wait", ["85|1 ?h ?25"])], 2, "Bus A (Bus B arrives 10:35, too late). He arrives 09:05 and waits 1 h 25 min.", "", diff="VH", obj="O2"),
        ],
        "more": [
            num("m4u02s2m01", "Minutes from 08:00 to 08:30?", 30, "", "", obj="O2"),
            num("m4u02s2m02", "Minutes from 12:45 to 13:00?", 15, "", "", obj="O2"),
            tm("m4u02s2m03", "20 minutes after 09:50?", "10:10", "", "", obj="O2"),
            hm("m4u02s2m04", "From 14:00 to 16:15?", 2, 15, "", "", obj="O2"),
            num("m4u02s2m05", "Days in 1 week?", 7, "", "", obj="O2"),
            tm("m4u02s2m06", "When does Bus C reach the park?", "13:50", "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026): the lesson's bus timetable for the questions that read it ----
from maths_notes_v4.pic_primary import hand
_t = list(NOTES.values())[1]
_tab = next(b["table"] for b in _t["blocks"] if isinstance(b, dict) and isinstance(b.get("table"), dict) and b["table"].get("head", [""])[0] == "Stop")
_TT = {"kind": "ctable", "cols": _tab["head"], "rows": _tab["rows"]}
hand(NOTES, {k: _TT for k in ("s2r03", "s2r04", "s2r08", "s2p03", "s2p05", "s2m06")})
