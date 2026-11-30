# -*- coding: utf-8 -*-
"""Stage 5 · Unit 10 lesson videos (Camday's own script, spoken by Zib). Helpers and layout rules: prim.py.
ANG draws an angle: one arm along the ground from (x, y), one turned `deg` degrees anticlockwise; RAY just the turned arm."""
import math
from maths_video.prim import *

INK = "#1F2A44"
def RAY(x, y, deg, arm=150, color=INK, **k):
    a = math.radians(deg)
    return dict(a="line", x1=x, y1=y, x2=round(x + arm * math.cos(a)), y2=round(y - arm * math.sin(a)), color=color, solid=True, **k)
def ANG(x, y, deg, arm=150, color=INK, **k):
    return [dict(a="line", x1=x, y1=y, x2=x + arm, y2=y, color=color, solid=True, **k), RAY(x, y, deg, arm, color, **k)]
LINE = lambda x, y, w=420, **k: dict(a="line", x1=x - w // 2, y1=y, x2=x + w // 2, y2=y, color=INK, solid=True, **k)   # a straight line centred on (x, y)
RA = lambda x, y, **k: dict(a="bar", n=1, k=1, x=x, y=y - 30, w=30, h=30, color="#FDE68A", shade=0.1, **k)
VIDEOS = {}

VIDEOS["10.1"] = [
    SC("story", "Laptop screen",
       S("You open a laptop a little. Then wider. Then flat on the table.", EMO("💻", 100, 190, 70, on="open a laptop"), *ANG(300, 300, 30, 120, on="a little"), *ANG(500, 300, 120, 120, on="wider"), *ANG(720, 300, 180, 110, on="flat")),
       S("How can we describe how far it's open, using numbers? Pause the video and choose.", pause="10.1-k1", do=[PAUSE("Angles are measured in… degrees, or centimetres?")])),
    SC("recall", "Right angles",
       S("Let's remember. A square corner is a right angle.", *ANG(100, 300, 90, 120, on="square corner"), RA(100, 300, on="right angle")),
       S("Quick question. How many right angles make a full turn?", T("right angles in a full turn?", x=320, y=230, id="q", on="full turn"), wait=4),
       S("4!", TICK("q"), B("4", x=320, y=290, color=GREEN))),
    SC("idea", "Degrees and types of angle",
       S("Angles are measured in degrees. A full turn is 360 degrees. A right angle is 90 degrees.", T("full turn = **360°** · right angle = **90°**", x=80, y=170, on="full turn")),
       S("An acute angle is less than 90 degrees. A right angle is exactly 90. An obtuse angle is between 90 and 180. And a straight angle is 180.", *ANG(100, 380, 40, 110, on="acute angle"), T("acute < 90°", x=90, y=400, on="acute angle"), *ANG(330, 380, 90, 110, on="exactly 90"), RA(330, 380, on="exactly 90"), T("right 90°", x=320, y=400, on="exactly 90"), *ANG(600, 380, 130, 110, on="obtuse angle"), T("obtuse", x=560, y=400, on="obtuse angle"), *ANG(850, 380, 180, 100, on="straight angle"), T("straight 180°", x=760, y=400, on="straight angle")),
       S("Your turn. What type of angle is 40 degrees? Pause the video and choose.", pause="10.1-k2", do=[PAUSE("40° is… acute, right, obtuse or straight?")]),
       S("Acute!", B("acute", x=80, y=470, color=GREEN))),
    SC("idea", "Estimating and measuring",
       S("Estimate first. Compare with a right angle. Is it smaller, or bigger? Half a right angle is 45 degrees.", *ANG(100, 330, 90, 130, color="#C9D3E3", on="Compare with"), *ANG(100, 330, 45, 130, on="Half a right"), T("**45°**", x=250, y=250, on="45 degrees")),
       S("Then measure with a protractor. Put the centre on the vertex. Line up 0 with one arm. Read the scale that starts at 0 on that arm.", EMO("📐", 480, 200, 70, on="protractor"), T("1. centre on the **vertex**", x=480, y=290, on="centre on"), T("2. **0°** on one arm", x=480, y=340, on="Line up 0"), T("3. read the scale from **0°**", x=480, y=390, on="Read the scale"))),
    SC("ido", "Watch me: a laptop at 120°",
       S("Watch me. This laptop is open wide. It's bigger than a right angle, so it's obtuse. My estimate: about 120 degrees.", *ANG(160, 400, 90, 150, color="#C9D3E3", on="right angle"), *ANG(160, 400, 120, 150, on="open wide"), T("> 90° → **obtuse**", x=480, y=250, on="so it's obtuse"), T("estimate ≈ **120°**", x=480, y=320, on="My estimate")),
       S("The protractor says 120 degrees. My estimate was spot on!", B("120°", x=480, y=400, color=GREEN, on="protractor says"))),
    SC("wedo", "Together: a straight angle",
       S("Let's name this angle together. The laptop is flat on the table. The arms make a straight line. How many degrees is that? Think with me.", *ANG(500, 380, 180, 200, on="flat on the table"), wait=4),
       S("180 degrees: a straight angle!", B("180°", x=440, y=230, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. What type of angle is 180 degrees? Pause the video and choose.", pause="10.1-k3", do=[PAUSE("180° is… acute, right, obtuse or straight?")]),
       S("Straight.", B("straight", x=80, y=190, color=GREEN)),
       S("One more. What type of angle is 135 degrees? Pause here if you need more time.", *ANG(160, 420, 135, 130, on="135"), T("135° is…?", x=420, y=330, id="q", on="135"), wait=10),
       S("Obtuse! It's between 90 and 180.", TICK("q"), B("obtuse", x=420, y=390, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko measured an obtuse angle. He read the wrong scale, and said 60 degrees. Can you spot the mistake?", *ANG(160, 400, 120, 150, on="obtuse angle"), T("“60°”", x=480, y=250, id="bad", on="60 degrees"), wait=4),
       S("An obtuse angle is bigger than 90! So 60 can't be right. It's 120 degrees.", CROSS("bad", on="can't be right"), B("120°", x=480, y=320, color=GREEN, on="120 degrees")),
       S("Remember: estimate first. It tells you which scale is sensible.", T("**Estimate** first!", x=480, y=410, color=RED)),
       S("Quick check. How many degrees are in a full turn? Pause the video and answer.", pause="10.1-k4", do=[PAUSE("Quick check: degrees in a full turn?")]),
       S("360!", B("360°", x=760, y=320, color=GREEN))),
    SC("life", "In real life",
       S("Builders, skateboarders and clock makers all use angles.", EMO("👷", 100, 190, 70, on="Builders"), EMO("🛹", 220, 190, 70, on="skateboarders"), EMO("🕰️", 340, 190, 70, on="clock")),
       S("A skateboard ramp might be 30 degrees: an acute angle!", *ANG(120, 420, 30, 200, on="ramp"), T("30° → **acute**", x=360, y=380, on="acute angle"))),
    SC("story", "Back to the laptop",
       S("So we describe how far it's open in degrees: a little is acute, wide is obtuse, and flat is 180 degrees.", *ANG(160, 330, 30, 120, at=0.1), T("acute", x=180, y=350, on="acute"), *ANG(440, 330, 120, 120, at=0.1), T("obtuse", x=380, y=350, on="obtuse"), *ANG(760, 330, 180, 110, at=0.1), T("180°", x=680, y=350, on="180 degrees")),
       S("Time to type!", EMO("💻", 760, 180, 60, id="l"), MOVE("l", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. Angles are measured in degrees.", T("Angles are measured in **degrees**.", x=80, y=170)),
       S("Acute is less than 90. Obtuse is between 90 and 180.", T("**Acute** < 90° · **obtuse** 90°–180°", x=80, y=230)),
       S("A right angle is 90, a straight angle 180, and a full turn 360.", T("right **90°** · straight **180°** · full turn **360°**", x=80, y=290)),
       S("Estimate first, then measure with a protractor.", T("**Estimate**, then **measure**.", x=80, y=350))),
]

VIDEOS["10.2"] = [
    SC("story", "Bent straw",
       S("A straight straw is bent. One part makes a 65 degree angle with the table.", EMO("🥤", 100, 190, 70, on="straw"), LINE(500, 380, 500, on="straight straw"), RAY(500, 380, 115, 170, on="bent"), T("65°", x=410, y=330, on="65 degree"), T("?", x=560, y=330, on="the table")),
       S("What is the other angle? Pause the video and answer.", pause="10.2-k1", do=[PAUSE("Before you read on: the other angle?")])),
    SC("recall", "Straight angle",
       S("Let's remember. A straight line is a half turn.", LINE(300, 300, 400, on="straight line"), T("**half turn**", x=240, y=320, on="half turn")),
       S("Quick question. How many degrees are on a straight line?", T("degrees on a straight line?", x=540, y=230, id="q", on="How many degrees"), wait=4),
       S("180!", TICK("q"), B("180°", x=540, y=290, color=GREEN))),
    SC("idea", "Angles on a straight line",
       S("Angles that meet at a point on a straight line add up to 180 degrees.", LINE(400, 380, 500, on="straight line"), RAY(400, 380, 115, 170, on="meet at a point"), T("a + b = **180°**", x=640, y=200, on="add up to")),
       S("For the straw: 180 take away 65 is 115 degrees.", T("65°", x=310, y=330, on="For the straw"), MATH("180 − 65 = 115", x=640, y=280, on="180 take away"), T("115°", x=440, y=330, color=GREEN, on="115 degrees")),
       S("Your turn. What is 180 take away 65? Pause the video and answer.", pause="10.2-k2", do=[PAUSE("180 − 65 = ?")]),
       S("115!", B("115°", x=640, y=400, color=GREEN))),
    SC("idea", "More than two angles",
       S("With three angles on a line, add the ones you know, then take that away from 180. 40 plus 70 is 110. 180 take away 110 is 70.", LINE(450, 420, 560, on="three angles"), RAY(450, 420, 40, 190, on="40 plus"), RAY(450, 420, 110, 190, on="70 is"), T("40°", x=560, y=380, on="40 plus"), T("70°", x=470, y=330, on="70 is"), T("?", x=330, y=380, on="take that away"), MATH("40 + 70 = 110", x=80, y=170, on="40 plus 70"), MATH("180 − 110 = 70", x=80, y=240, color=GREEN, on="180 take away 110"))),
    SC("ido", "Watch me: 108°",
       S("Watch me find the missing angle. One angle is 108 degrees. 180 take away 108. 180 take away 100 is 80. Take away 8 more is 72.", LINE(400, 420, 500, on="missing angle"), RAY(400, 420, 72, 170, on="108 degrees"), T("108°", x=290, y=370, on="108 degrees"), MATH("180 − 108 = 72", x=640, y=200, on="180 take away 108"), T("72°", x=470, y=370, color=GREEN, on="is 72"))),
    SC("wedo", "Together: three angles",
       S("Let's do one together. 20 degrees, 100 degrees, and a missing angle on a straight line. 20 plus 100 is 120. 180 take away 120 is? Think with me.", LINE(600, 440, 560, on="straight line"), RAY(600, 440, 20, 190, on="20 degrees"), RAY(600, 440, 120, 190, on="100 degrees"), MATH("20 + 100 = 120", x=80, y=170, on="20 plus 100"), MATH("180 − 120 = ?", x=80, y=240, on="180 take away 120"), wait=4),
       S("60 degrees!", B("60°", x=400, y=232, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. What is 180 take away 108? Pause the video and answer.", pause="10.2-k3", do=[PAUSE("180 − 108 = ?")]),
       S("72.", B("72°", x=80, y=190, color=GREEN)),
       S("One more. One angle on a straight line is 30 degrees. What's the other? Pause here if you need more time.", LINE(500, 440, 500, on="straight line"), RAY(500, 440, 30, 170, on="30 degrees"), T("30°", x=620, y=400, on="30 degrees"), T("?", x=420, y=380, id="q", on="the other"), wait=10),
       S("150 degrees!", TICK("q"), B("150°", x=360, y=300, color=GREEN))),
    SC("error", "Spot the mistake",
       S("One angle on a straight line is 140 degrees. Kiko did 360 take away 140, and got 220. Can you spot the mistake?", LINE(450, 420, 500, on="straight line"), RAY(450, 420, 40, 170, on="140 degrees"), T("140°", x=360, y=370, on="140 degrees"), MATH("360 − 140 = 220", x=80, y=170, id="bad", on="360 take away"), wait=4),
       S("A straight line is 180, not 360! 180 take away 140 is 40 degrees.", CROSS("bad", on="not 360"), MATH("180 − 140 = 40", x=80, y=240, color=GREEN, on="180 take away 140")),
       S("Remember: a straight line is a half turn, 180 degrees.", T("Straight line = **180°**.", x=640, y=240, color=RED)),
       S("Quick check. 90 degrees and something make a straight line. What's missing? Pause the video and answer.", pause="10.2-k4", do=[PAUSE("Quick check: 90° and ? on a straight line.")]),
       S("90 degrees!", B("90°", x=640, y=320, color=GREEN))),
    SC("life", "In real life",
       S("Ramps, ladders and bridges make angles with the ground.", EMO("🪜", 100, 190, 70, on="ladders"), EMO("🌉", 220, 190, 70, on="bridges")),
       S("A ladder at 75 degrees leaves 105 degrees on the other side!", LINE(400, 430, 500, on="ladder"), RAY(400, 430, 75, 180, on="75 degrees"), T("75°", x=470, y=380, on="75 degrees"), T("105°", x=290, y=380, on="105")),
       ),
    SC("story", "Back to the straw",
       S("So the other angle is 180 take away 65: 115 degrees.", LINE(500, 400, 500, at=0.1), RAY(500, 400, 115, 170, at=0.1), T("65°", x=410, y=350, at=0.1), T("115°", x=560, y=350, color=GREEN, on="115 degrees")),
       S("Slurp!", EMO("🥤", 760, 200, 60, id="s"), MOVE("s", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. Angles on a straight line add up to 180 degrees.", T("Angles on a straight line = **180°**.", x=80, y=170)),
       S("Find a missing angle: 180 take away the others.", T("Missing angle = **180° − the others**.", x=80, y=230)),
       S("With three angles, add the ones you know first.", T("Three angles: **add**, then subtract.", x=80, y=290)),
       S("Don't use 360 for a straight line!", T("Not 360°!", x=80, y=350))),
]
