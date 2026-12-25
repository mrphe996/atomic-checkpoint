# -*- coding: utf-8 -*-
"""Stage 3 · Unit 8 Time – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, short, explain

NOTES = {}
CLOCK = lambda h, m: {"kind": "clock", "h": h, "m": m}


def t12(id, prompt, h, m, hint, reason, **kw):
    """a 12-hour digital time like 3:25"""
    s = f"{h}:{m:02d}"
    rx = rf"/^\s*0?{h}\s*[:.]\s*{m:02d}\s*(a\.?m\.?|p\.?m\.?)?\s*$/i"
    like = next(t for t in ("4:05", "8:25", "2:50") if not set(t.split(":")) & {str(h), f"{m:02d}"})   # an example that gives no part of the answer away (EXAMPLE-ANSWER-01)
    return short(id, prompt + f" Write it like {like}.", [s, rx], hint, reason, skill="Application", **kw)


# =====================================================================================================
# 8.1 Telling the time
# =====================================================================================================
NOTES[(8, "8.1")] = L(
    H("School bell",
      "The school bell rings when the minute hand points to **5** and the hour hand is just past **9**.",
      "What time is it? Is it morning or evening? Think before you read on."),
    R("O'clock and half past",
      "Half past 3 is 3:30.",
      qq=num("m3u08s1t01", "Minutes in half an hour?", 30, "", "30.")),
    I("Reading to 5 minutes",
      "The **minute hand** (long) counts in 5s: each number is 5 more minutes. The **hour hand** (short) shows the hour.",
      fig=CLOCK(9, 25),
      then=["Minute hand on 5 → 25 minutes; hour hand just past 9 → **9:25** (twenty-five past nine)."]),
    I("a.m. and p.m.",
      "**a.m.** is from midnight to midday (morning). **p.m.** is from midday to midnight (afternoon and evening).",
      "School starts at 9:25 a.m.; you might eat dinner at 6:30 p.m."),
    Y("Read",
      t12("m3u08s1t02", "Minute hand on 4, hour hand just past 2. Time?", 2, 20, "4 × 5 = 20.", "2:20.")),
    M("How do I read a clock?",
      "Find the hour hand: which hour has it passed?",
      "Count the minute hand in 5s from 12.",
      "Write hours:minutes (e.g. 9:25).",
      "Decide a.m. or p.m."),
    W("Past",
      "Minute hand on 3, hour hand past 7.",
      [("3 × 5 = 15", "")],
      "7:15 (quarter past 7)"),
    W("To",
      "Minute hand on 9, hour hand nearly 4.",
      [("9 × 5 = 45", "")],
      "3:45 (quarter to 4)"),
    W("Words",
      "Twenty to six.",
      [("60 − 20 = 40 minutes past 5", "")],
      "5:40"),
    W("a.m. or p.m.",
      "Eating breakfast at 7:30.",
      [("morning", "")],
      "7:30 a.m."),
    Y("Words",
      t12("m3u08s1t03", "Ten past eleven?", 11, 10, "", "11:10.")),
    ER("Reading the hands the wrong way",
       "Minute hand on 2, hour hand just past 10.",
       ["2:50"],
       0,
       "Short hand = hour (10), long hand on 2 = 10 minutes: 10:10.",
       [("10:10", "")],
       "Find the first wrong line.", id="m3u08s1t04"),
    X("Mixing up the hands",
      "Short hand = hours; long hand = minutes."),
    T("Real life",
      "Bus times, TV shows and school bells all need us to read the time."),
    K("What to remember",
      "Minute hand counts in 5s.",
      "Hour hand shows the hour it has passed.",
      "a.m. morning; p.m. afternoon/evening."),
    stops=[
        (0, t12("m3u08s1k01", "What time does the clock show?", 9, 25, "The short hand is just past 9. Count in fives round to the long hand.", "The long hand on 5 means 25 minutes, and the short hand is past 9: it is 9:25.", mis=[[["9:05", "9.05"], "The long hand is on 5. Each number is 5 minutes, so count in fives."]], fig={'kind': 'clock', 'h': 9, 'm': 25})),
        (4, mcq("m3u08s1k02", "School at 9:25 is…", [("a.m.", True, ""), ("p.m.", False, "")], "", "")),
        (9, t12("m3u08s1k03", "Write “twenty to six” as a time.", 5, 40, "It is 20 minutes before 6 o’clock.", "60 − 20 = 40, so it is 40 minutes past 5: 5:40.")),
        (14, t12("m3u08s1k04", "Quick check: the minute hand is on 2 and the hour hand is just past 10. What time is it?", 10, 10, "The short hand shows the hour. For the long hand, count in fives.", "The short hand is just past 10, and the long hand on 2 means 10 minutes: 10:10.")),
    ],
    practice={
        "req": [
            num("m3u08s1r01", "Minute hand on 6. Minutes past?", 30, "", "", obj="O1"),
            num("m3u08s1r02", "Minute hand on 1. Minutes past?", 5, "", "", obj="O1"),
            num("m3u08s1r03", "Minute hand on 11. Minutes past?", 55, "", "", obj="O1"),
            t12("m3u08s1r04", "Quarter past 4?", 4, 15, "", "", obj="O1"),
            t12("m3u08s1r05", "Half past 8?", 8, 30, "", "", obj="O1"),
            t12("m3u08s1r06", "Five past 1?", 1, 5, "", "", obj="O1"),
            mcq("m3u08s1r07", "Bedtime at 8:00 in the evening is…", [("p.m.", True, ""), ("a.m.", False, "")], "", "", obj="O1"),
            mcq("m3u08s1r08", "The short hand shows…", [("hours", True, ""), ("minutes", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            t12("m3u08s1p01", "Quarter to 3?", 2, 45, "", "", obj="O1"),
            t12("m3u08s1p02", "Twenty-five to 7?", 6, 35, "", "", obj="O1"),
            mcq("m3u08s1p03", "4:50 in words?", [("ten to five", True, ""), ("ten past four", False, "")], "", "", obj="O1"),
            explain("m3u08s1p04", "Explain why the minute hand on 7 means 35 minutes.", [("count in 5s / 7 × 5", ["5|five|7 ?[×x] ?5"])], 1, "Each number is 5 minutes: 7 × 5 = 35.", "", obj="O1"),
            t12("m3u08s1p05", "Minute hand on 10, hour hand nearly 12?", 11, 50, "", "", obj="O1"),
            mcq("m3u08s1p06", "Lunch at 12:30 is…", [("p.m.", True, ""), ("a.m.", False, "")], "", "", obj="O1"),
            num("m3u08s1p07", "Minutes from 3:10 to 3:35?", 25, "", "", obj="O1"),
            t12("m3u08s1p08", "15 minutes after 6:50?", 7, 5, "", "", obj="O1"),
        ],
        "adv": [
            t12("m3u08s1a01", "* Advanced. A film starts at 5:40 and lasts 45 minutes. Ends?", 6, 25, "", "", diff="H", obj="O1"),
            explain("m3u08s1a02", "* Advanced. At 3:30, why is the hour hand between 3 and 4, not on 3?", [("half way / moves", ["half|between|move|30"])], 1, "The hour hand moves slowly; half an hour past 3 it is halfway to 4.", "", diff="VH", obj="O1"),
            num("m3u08s1a03", "* Advanced. How many times does the minute hand go round in 3 hours?", 3, "", "", diff="H", obj="O1"),
        ],
        "more": [
            t12("m3u08s1m01", "Half past 2?", 2, 30, "", "", obj="O1"),
            t12("m3u08s1m02", "Quarter past 9?", 9, 15, "", "", obj="O1"),
            num("m3u08s1m03", "Minute hand on 2. Minutes past?", 10, "", "", obj="O1"),
            num("m3u08s1m04", "Minute hand on 12. Minutes past?", 0, "", "", obj="O1"),
            mcq("m3u08s1m05", "Breakfast at 7:00 is…", [("a.m.", True, ""), ("p.m.", False, "")], "", "", obj="O1"),
            num("m3u08s1m06", "Minutes in an hour?", 60, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 8.2 Days, weeks, months and years
# =====================================================================================================
NOTES[(8, "8.2")] = L(
    H("Birthday countdown",
      "Today is **3 May**. Leo's birthday is **17 May**.",
      "How many days until his birthday? How many weeks is that? Think before you read on."),
    R("Days of the week",
      "Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
      qq=num("m3u08s2t01", "Days in a week?", 7, "", "7.")),
    I("Units of time",
      table=[["Unit", "Equals"], ["1 minute", "60 seconds"], ["1 hour", "60 minutes"], ["1 day", "24 hours"], ["1 week", "7 days"], ["1 year", "12 months, 52 weeks, 365 days (366 in a leap year)"]]),
    I("Using a calendar",
      "Count on in a calendar: 3 May → 17 May is **14 days** = **2 weeks**.",
      "Months have 28–31 days. '30 days has September, April, June and November'; February has 28 (29 in a leap year); the rest have 31."),
    Y("Days",
      num("m3u08s2t02", "Days in 3 weeks?", 21, "", "21.")),
    M("How do I use units of time and a calendar?",
      "Know the conversions (7 days = 1 week…).",
      "On a calendar, count on from the start date.",
      "Remember how many days each month has.",
      "Change days to weeks by dividing by 7."),
    W("Weeks",
      "28 days in weeks.",
      [("28 ÷ 7", "")],
      "4 weeks"),
    W("Next month",
      "28 June + 5 days.",
      [("June has 30 days", ""), ("29, 30, 1, 2, 3", "")],
      "3 July"),
    W("Order",
      "The month after August.",
      [("…July, August, September", "")],
      "September"),
    W("Day",
      "If today is Tuesday, what day is it in 10 days?",
      [("7 days → Tuesday", ""), ("3 more → Friday", "")],
      "Friday"),
    Y("Month",
      num("m3u08s2t03", "Days in April?", 30, "", "30.")),
    ER("Thinking every month has 30 days",
       "Days in January.",
       ["30"],
       0,
       "January has 31 days.",
       [("31", "")],
       "Find the first wrong line.", id="m3u08s2t04"),
    X("Thinking all months are the same length",
      "Use the rhyme or your knuckles to check."),
    T("Real life",
      "Planning holidays, counting down to birthdays and school terms use calendars."),
    K("What to remember",
      "60 s = 1 min; 60 min = 1 h; 24 h = 1 day; 7 days = 1 week.",
      "12 months = 1 year.",
      "Months have 28–31 days."),
    stops=[
        (0, num("m3u08s2k01", "Today is 3 May. Leo's birthday is on 17 May. How many days is it until Leo's birthday?", 14, "Count on from 3 to 17.", "17 − 3 = 14 days.", errs=[(15, "Do not count today. The first day is 4 May.")])),
        (4, num("m3u08s2k02", "Hours in a day?", 24, "", "")),
        (9, num("m3u08s2k03", "28 days in weeks?", 4, "", "")),
        (14, num("m3u08s2k04", "Quick check: days in January?", 31, "", "")),
    ],
    practice={
        "req": [
            num("m3u08s2r01", "Months in a year?", 12, "", "", obj="O2"),
            num("m3u08s2r02", "Days in 2 weeks?", 14, "", "", obj="O2"),
            num("m3u08s2r03", "Seconds in 1 minute?", 60, "", "", obj="O2"),
            num("m3u08s2r04", "Days in a normal year?", 365, "", "", obj="O2"),
            num("m3u08s2r05", "Days in December?", 31, "", "", obj="O2"),
            mcq("m3u08s2r06", "The day after Friday?", [("Saturday", True, ""), ("Thursday", False, "")], "", "", obj="O2"),
            mcq("m3u08s2r07", "The month before March?", [("February", True, ""), ("April", False, "")], "", "", obj="O2"),
            num("m3u08s2r08", "Days in September?", 30, "", "", obj="O2"),
        ],
        "prac": [
            num("m3u08s2p01", "Days from 10 March to 24 March?", 14, "", "", obj="O2"),
            mcq("m3u08s2p02", "Today is Monday. What day in 9 days?", [("Wednesday", True, ""), ("Tuesday", False, "")], "", "", obj="O2"),
            num("m3u08s2p03", "Hours in 2 days?", 48, "", "", obj="O2"),
            explain("m3u08s2p04", "Which months have 30 days?", [("April June September November", ["april.*june|september|november"])], 1, "April, June, September and November.", "", obj="O2"),
            mcq("m3u08s2p05", "30 January + 3 days?", [("2 February", True, ""), ("3 February", False, "")], "", "", obj="O2"),
            num("m3u08s2p06", "Weeks in 35 days?", 5, "", "", obj="O2"),
            num("m3u08s2p07", "Days in February in a leap year?", 29, "", "", obj="O2"),
            num("m3u08s2p08", "Minutes in 2 hours?", 120, "", "", obj="O2"),
        ],
        "adv": [
            num("m3u08s2a01", "* Advanced. Days in June, July and August together?", 92, "30 + 31 + 31.", "", diff="H", obj="O2"),
            mcq("m3u08s2a02", "* Advanced. 1 March is a Sunday. What day is 1 April?", [("Wednesday", True, "31 days = 4 weeks + 3 days."), ("Sunday", False, "")], "", "", diff="VH", obj="O2"),
            num("m3u08s2a03", "* Advanced. Hours in a week?", 168, "", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m3u08s2m01", "Days in 1 week?", 7, "", "", obj="O2"),
            num("m3u08s2m02", "Minutes in 1 hour?", 60, "", "", obj="O2"),
            mcq("m3u08s2m03", "The day before Sunday?", [("Saturday", True, ""), ("Monday", False, "")], "", "", obj="O2"),
            mcq("m3u08s2m04", "The first month of the year?", [("January", True, ""), ("December", False, "")], "", "", obj="O2"),
            num("m3u08s2m05", "Days in March?", 31, "", "", obj="O2"),
            num("m3u08s2m06", "Weeks in 14 days?", 2, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026) ----
from maths_notes_v4.pic_primary import hand, BARS, S
hand(NOTES, {
    "s2p01": {"kind": "numline", "min": 8, "max": 26, "step": 1, "hops": [{"from": 10, "by": 14, "label": "?"}]},
    "s2p06": BARS([{"label": "weeks of 7 days", "segs": [S("7", 1), S("7", 1), S("…", 2, 1)], "total": "35 days"}]),
    "s2m06": BARS([{"label": "weeks of 7 days", "segs": [S("7", 1), S("…", 1, 1)], "total": "14 days"}]),
})
