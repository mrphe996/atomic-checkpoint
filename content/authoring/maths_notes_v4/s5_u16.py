# -*- coding: utf-8 -*-
"""Stage 5 · Unit 16 Time – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, short, explain

NOTES = {}


def hm(id, prompt, h, m, hint, reason, **kw):
    s = f"{h} h {m} min"
    rx = rf"/^\s*{h}\s*(h|hours?|hrs?)\s*(and\s*)?{m}\s*(min|mins|minutes?|m)\s*$/i"
    like = next(f"{a} h {b} min" for a, b in ((2, 15), (1, 40), (3, 20)) if a != h and b != m)   # an example that gives no part of the answer away
    return short(id, prompt + f" Write it like {like}.", [s, rx], hint, reason, skill="Application", **kw)


def tm(id, prompt, t, hint, reason, **kw):
    h, m = t.split(":")
    rx = rf"/^\s*0?{int(h)}\s*[:.]\s*{m}\s*$/"
    like = next(x for x in ("09:30", "07:45", "13:10") if not set(x.split(":")) & {h, m})   # an example that gives no part of the answer away (EXAMPLE-ANSWER-01)
    return short(id, prompt + f" Use the 24-hour clock, like {like}.", [t, rx], hint, reason, skill="Application", **kw)


# =====================================================================================================
# 16.1 Time intervals
# =====================================================================================================
NOTES[(16, "16.1")] = L(
    H("Train journey",
      "A train leaves at **09:45** and arrives at **13:20**.",
      "How long is the journey? Try it before you read on."),
    R("Units of time",
      "60 seconds = 1 minute; 60 minutes = 1 hour; 24 hours = 1 day.",
      qq=num("m5u16s1t01", "How many minutes in 2 hours?", 120, "", "120.")),
    I("12-hour and 24-hour clocks",
      table=[["12-hour", "24-hour"], ["7:15 a.m.", "07:15"], ["12:00 noon", "12:00"], ["3:40 p.m.", "15:40"], ["11:05 p.m.", "23:05"]],
      then=["For p.m. times (after noon), add 12 to the hour."]),
    I("Finding a time interval",
      "Count on in steps on a time line: 09:45 → 10:00 (**15 min**) → 13:00 (**3 h**) → 13:20 (**20 min**).",
      "Total: 3 h + 15 min + 20 min = **3 h 35 min**.",
      "Do not subtract times like ordinary numbers – there are 60 minutes in an hour, not 100."),
    Y("Convert",
      mcq("m5u16s1t02", "4:25 p.m. in 24-hour time?", [("16:25", True, ""), ("14:25", False, "")], "", "")),
    M("How do I find a time interval?",
      "Write both times in the same clock (24-hour is easiest).",
      "Count on to the next o'clock.",
      "Count on whole hours, then the minutes left.",
      "Add the parts."),
    W("Short interval",
      "10:50 to 11:25.",
      [("10:50 → 11:00 = 10 min", ""), ("11:00 → 11:25 = 25 min", "")],
      "35 min"),
    W("Across noon",
      "11:30 a.m. to 2:15 p.m.",
      [("11:30 → 12:00 = 30 min", ""), ("12:00 → 14:00 = 2 h", ""), ("+ 15 min", "")],
      "2 h 45 min"),
    W("End time",
      "A film starts 18:40 and lasts 1 h 55 min.",
      [("18:40 + 2 h = 20:40", ""), ("− 5 min", "")],
      "20:35"),
    W("Seconds",
      "A runner takes 135 seconds.",
      [("120 s = 2 min", "")],
      "2 min 15 s"),
    Y("Interval",
      num("m5u16s1t03", "Minutes from 08:20 to 09:05?", 45, "40 + 5 min.", "45 min.")),
    ER("Subtracting like decimals",
       "From 09:45 to 13:20.",
       ["13.20 − 9.45 = 3.75, so 3 h 75 min"],
       0,
       "Time is not base 10. Count on: 3 h 35 min.",
       [("3 h 35 min", "")],
       "Find the first wrong line.", id="m5u16s1t04"),
    X("Subtracting times as if 100 minutes = 1 hour",
      "Count on using a time line."),
    T("Real life",
      "Timetables, cooking times and sports results are all time intervals."),
    K("What to remember",
      "p.m. → add 12 for 24-hour time.",
      "Count on: to the next hour, whole hours, then minutes.",
      "60 s = 1 min; 60 min = 1 h."),
    stops=[
        (0, mcq("m5u16s1k01", "A train leaves at 09:45 and arrives at 13:20. How long is the journey?", [("3 h 35 min", True, ""), ("3 h 75 min", False, "75 minutes is more than an hour. One hour has 60 minutes, not 100, so count on instead.")], "Count on from 09:45 to 10:00, then to 13:00, then to 13:20.", "15 minutes, 3 hours and 20 minutes: 3 h 35 min.")),
        (4, mcq("m5u16s1k02", "11:05 p.m. is…", [("23:05", True, ""), ("13:05", False, "")], "", "")),
        (9, num("m5u16s1k03", "10:50 to 11:25 in minutes?", 35, "", "")),
        (14, tm("m5u16s1k04", "Quick check: what time is 1 hour 55 minutes after 18:40?", "20:35", "Count on 1 hour first. Then count on to the next full hour.", "18:40 to 19:40 is 1 hour, 20 minutes to 20:00 and 35 more: 20:35.", mis=[[["2035", "8:35 pm", "8:35 p.m."], "The time is right. Write it like 09:30."]])),
    ],
    practice={
        "req": [
            tm("m5u16s1r01", "2:30 p.m. in 24-hour time?", "14:30", "", "", obj="O1"),
            tm("m5u16s1r02", "9:10 p.m. in 24-hour time?", "21:10", "", "", obj="O1"),
            mcq("m5u16s1r03", "17:45 in 12-hour time?", [("5:45 p.m.", True, ""), ("7:45 p.m.", False, "")], "", "", obj="O1"),
            num("m5u16s1r04", "Minutes from 14:15 to 14:50?", 35, "", "", obj="O1"),
            num("m5u16s1r05", "Minutes from 07:40 to 08:10?", 30, "", "", obj="O1"),
            hm("m5u16s1r06", "From 10:00 to 12:30?", 2, 30, "", "", obj="O1"),
            num("m5u16s1r07", "Seconds in 3 minutes?", 180, "", "", obj="O1"),
            tm("m5u16s1r08", "45 minutes after 13:30?", "14:15", "", "", obj="O1"),
        ],
        "prac": [
            hm("m5u16s1p01", "From 08:35 to 11:10?", 2, 35, "", "", obj="O1"),
            hm("m5u16s1p02", "From 10:45 a.m. to 3:20 p.m.?", 4, 35, "", "", obj="O1"),
            tm("m5u16s1p03", "A bus leaves 16:50; journey 1 h 25 min. Arrives?", "18:15", "", "", obj="O1"),
            explain("m5u16s1p04", "Explain why 14:20 − 13:50 is not 70 minutes.", [("60 minutes in an hour", ["60"]), ("30 min", ["30"])], 2, "An hour is 60 minutes, not 100. 13:50 → 14:00 is 10 min, then 20 min more: 30 min.", "", obj="O1"),
            tm("m5u16s1p05", "A lesson ends at 11:15 after 55 minutes. Start?", "10:20", "", "", obj="O1"),
            num("m5u16s1p06", "A race: 2 min 40 s. In seconds?", 160, "", "", obj="O1"),
            hm("m5u16s1p07", "Timetable: Town 07:55, City 10:20. Journey?", 2, 25, "", "", obj="O1"),
            mcq("m5u16s1p08", "Which is longer?", [("1 h 20 min", True, ""), ("75 min", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            hm("m5u16s1a01", "* Advanced. A night flight: 22:40 to 05:15 the next day.", 6, 35, "22:40 → 00:00 = 1 h 20 min.", "", diff="VH", obj="O1"),
            num("m5u16s1a02", "* Advanced. A tap drips every 15 seconds. Drips in 1 hour?", 240, "", "", diff="H", obj="O1"),
            explain("m5u16s1a03", "* Advanced. Three activities: 35 min, 1 h 10 min, 50 min. Can they fit between 13:00 and 15:30? Explain.", [("total 2 h 35 min", ["2 ?h ?35|155"]), ("no", ["\\bno\\b|not|too long|5 min"])], 2, "Total 2 h 35 min, but only 2 h 30 min is available – no (5 min short).", "", diff="VH", obj="O1"),
        ],
        "more": [
            tm("m5u16s1m01", "1:00 p.m. in 24-hour?", "13:00", "", "", obj="O1"),
            num("m5u16s1m02", "Minutes from 09:00 to 09:40?", 40, "", "", obj="O1"),
            num("m5u16s1m03", "Minutes in 1½ hours?", 90, "", "", obj="O1"),
            tm("m5u16s1m04", "30 minutes after 10:45?", "11:15", "", "", obj="O1"),
            hm("m5u16s1m05", "From 12:00 to 15:20?", 3, 20, "", "", obj="O1"),
            num("m5u16s1m06", "Hours in 2 days?", 48, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 16.2 Time zones
# =====================================================================================================
NOTES[(16, "16.2")] = L(
    H("Video call",
      "Lan in Hanoi wants to call her cousin in London at **19:00** Hanoi time. Hanoi is **7 hours ahead** of London.",
      "What time will it be in London? Is that a good time to call? Decide before you read on."),
    R("Adding and subtracting hours",
      "19:00 − 3 h = 16:00.",
      qq=tm("m5u16s2t01", "08:00 + 5 h?", "13:00", "", "13:00.")),
    I("Time zones",
      "The Earth turns, so it is day in some places and night in others. The world is split into **time zones**.",
      "If a place is **ahead**, its clock shows a **later** time; if it is **behind**, an **earlier** time.",
      table=[["City", "Difference from London"], ["Hanoi", "+7 h (ahead)"], ["Dubai", "+4 h"], ["London", "0"], ["New York", "−5 h (behind)"]],
      then=["19:00 in Hanoi − 7 h = **12:00** in London – lunchtime, a good time to call."]),
    I("Using the differences",
      "Going east usually means ahead (add); going west means behind (subtract). Cross midnight carefully: 03:00 − 5 h = 22:00 **the day before**.",
      "(Differences can change by 1 hour when some countries change their clocks in summer.)"),
    Y("Ahead",
      tm("m5u16s2t02", "London 10:00. Dubai (+4 h)?", "14:00", "", "14:00.")),
    M("How do I find the time in another zone?",
      "Find the difference between the two places.",
      "Ahead → add; behind → subtract.",
      "Check if you cross midnight (change the day).",
      "Give the time in 24-hour clock."),
    W("Behind",
      "London 15:00. New York (−5 h)?",
      [("15 − 5", "")],
      "10:00"),
    W("Between two cities",
      "Dubai 09:00. Hanoi?",
      [("Hanoi is 3 h ahead of Dubai", "")],
      "12:00"),
    W("Crossing midnight",
      "Hanoi 02:00 on Tuesday. London?",
      [("02:00 − 7 h", "")],
      "19:00 on Monday"),
    W("Flight",
      "Leave London 10:00, fly 7 h to Dubai.",
      [("London time on arrival 17:00", ""), ("+4 h", "")],
      "21:00 Dubai time"),
    Y("Behind",
      tm("m5u16s2t03", "London 20:00. New York?", "15:00", "", "15:00.")),
    ER("Adding instead of subtracting",
       "Hanoi 19:00. London (7 h behind Hanoi)?",
       ["19:00 + 7 h = 02:00"],
       0,
       "London is behind, so subtract: 12:00.",
       [("12:00", "")],
       "Find the first wrong line.", id="m5u16s2t04"),
    X("Adding when the place is behind",
      "Behind → earlier → subtract."),
    T("Real life",
      "Online gamers, pilots and families living abroad check time zones before calling or flying."),
    K("What to remember",
      "Ahead → add; behind → subtract.",
      "Watch for changing day at midnight.",
      "Flights: add journey time, then the time difference."),
    stops=[
        (0, tm("m5u16s2k01", "It is 19:00 in Hanoi. Hanoi is 7 hours ahead of London. What time is it in London?", "12:00", "Hanoi is ahead. So is it earlier or later in London?", "19:00 − 7 hours = 12:00.", mis=[[["02:00", "2:00", "26:00"], "Hanoi is ahead, so it is earlier in London."], [["12", "1200", "12 o'clock", "12 noon", "noon", "12 pm", "12 p.m.", "12:00 pm", "12:00 p.m."], "The time is right. Write it like 09:30."]])),
        (4, tm("m5u16s2k02", "It is 15:00 in London. New York is 5 hours behind London. What time is it in New York?", "10:00", "Behind: is that earlier or later?", "15:00 − 5 hours = 10:00.", mis=[[["20:00"], "New York is behind, so it is earlier there."], [["10", "1000", "10 o'clock", "10 am", "10 a.m.", "10:00 am", "10:00 a.m."], "The time is right. Write it like 09:30."]])),
        (9, tm("m5u16s2k03", "It is 09:00 in Dubai. Dubai is 4 hours ahead of London, and Hanoi is 7 hours ahead of London. What time is it in Hanoi?", "12:00", "How many hours is Hanoi ahead of Dubai?", "7 − 4 = 3 hours ahead: 09:00 + 3 hours = 12:00.", mis=[[["16:00"], "7 hours is the difference from London, not from Dubai."], [["06:00", "6:00"], "Hanoi is ahead of Dubai, so it is later there."], [["12", "1200", "12 o'clock", "12 noon", "noon", "12 pm", "12 p.m.", "12:00 pm", "12:00 p.m."], "The time is right. Write it like 09:30."]])),
        (14, mcq("m5u16s2k04", "Quick check: a place 'behind' shows…", [("an earlier time", True, ""), ("a later time", False, "")], "", "")),
    ],
    practice={
        "req": [
            tm("m5u16s2r01", "London 08:00. Hanoi?", "15:00", "", "", obj="O2"),
            tm("m5u16s2r02", "London 13:00. Dubai?", "17:00", "", "", obj="O2"),
            tm("m5u16s2r03", "London 18:00. New York?", "13:00", "", "", obj="O2"),
            tm("m5u16s2r04", "Hanoi 16:00. London?", "09:00", "", "", obj="O2"),
            tm("m5u16s2r05", "Dubai 20:00. London?", "16:00", "", "", obj="O2"),
            tm("m5u16s2r06", "New York 07:00. London?", "12:00", "", "", obj="O2"),
            num("m5u16s2r07", "Hours between Dubai and Hanoi?", 3, "", "", obj="O2"),
            num("m5u16s2r08", "Hours between New York and Hanoi?", 12, "", "", obj="O2"),
        ],
        "prac": [
            tm("m5u16s2p01", "New York 09:00. Hanoi?", "21:00", "", "", obj="O2"),
            tm("m5u16s2p02", "Hanoi 05:00. New York (previous day)?", "17:00", "", "", obj="O2"),
            mcq("m5u16s2p03", "London 23:00 Monday. Hanoi?", [("06:00 Tuesday", True, ""), ("16:00 Monday", False, "")], "", "", obj="O2"),
            explain("m5u16s2p04", "Explain why it can be morning in New York but evening in Hanoi.", [("Earth turns / time zones", ["turn|rotat|zone|sun"]), ("12 hours", ["12|ahead|behind"])], 2, "The Earth turns, so places face the Sun at different times; Hanoi is 12 hours ahead of New York.", "", obj="O2"),
            tm("m5u16s2p05", "Leave Dubai 08:00, fly 5 h to Hanoi. Arrive (Hanoi time)?", "16:00", "", "", obj="O2"),
            tm("m5u16s2p06", "A match starts 20:00 in London. Time in Dubai?", "00:00", "", "", obj="O2"),
            mcq("m5u16s2p07", "Best time to call New York from Hanoi?", [("20:00 Hanoi (08:00 NY)", True, ""), ("10:00 Hanoi (22:00 NY)", False, "")], "", "", obj="O2"),
            tm("m5u16s2p08", "Hanoi 12:30. Dubai?", "09:30", "", "", obj="O2"),
        ],
        "adv": [
            tm("m5u16s2a01", "* Advanced. Leave London 21:00, fly 12 h to Hanoi. Arrival in Hanoi time?", "16:00", "London 09:00 next day, +7.", "", diff="VH", obj="O2"),
            hm("m5u16s2a02", "* Advanced. A flight leaves Dubai 10:00 and lands in London at 14:30 London time. Flight time?", 8, 30, "14:30 London = 18:30 Dubai.", "", diff="VH", obj="O2"),
            explain("m5u16s2a03", "* Advanced. Lan says 'New York and Hanoi have the same clock time, just a different day'. When is she right?", [("12 hours / a.m.-p.m.", ["12|a\\.?m|p\\.?m|day|night"])], 1, "The difference is exactly 12 hours, so the clock numbers match on a 12-hour clock (8 a.m. vs 8 p.m.), but one is morning and the other evening.", "", diff="VH", obj="O2"),
        ],
        "more": [
            tm("m5u16s2m01", "London 10:00. Hanoi?", "17:00", "", "", obj="O2"),
            tm("m5u16s2m02", "London 12:00. Dubai?", "16:00", "", "", obj="O2"),
            tm("m5u16s2m03", "London 14:00. New York?", "09:00", "", "", obj="O2"),
            mcq("m5u16s2m04", "Hanoi is ___ London.", [("ahead of", True, ""), ("behind", False, "")], "", "", obj="O2"),
            tm("m5u16s2m05", "Dubai 12:00. London?", "08:00", "", "", obj="O2"),
            num("m5u16s2m06", "Hours between London and Hanoi?", 7, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026): the lesson's time-difference table for the time-zone questions ----
from maths_notes_v4.pic_primary import hand
_t = list(NOTES.values())[1]
_tab = next(b["table"] for b in _t["blocks"] if isinstance(b, dict) and isinstance(b.get("table"), dict) and b["table"].get("head", [""])[0] == "City")
_TZ = {"kind": "ctable", "cols": _tab["head"], "rows": _tab["rows"]}
hand(NOTES, {k: _TZ for k in ("s2r01", "s2r02", "s2r03", "s2r04", "s2r05", "s2r06", "s2r07", "s2r08", "s2p01", "s2p02", "s2p03", "s2p05", "s2p07", "s2p08", "s2a01", "s2a02", "s2m01", "s2m02", "s2m03", "s2m05", "s2m06")})
