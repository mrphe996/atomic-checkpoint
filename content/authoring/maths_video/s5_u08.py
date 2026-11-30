# -*- coding: utf-8 -*-
"""Stage 5 · Unit 8 lesson videos (Camday's own script, spoken by Zib). Helpers and layout rules: prim.py.
SCALE draws the likelihood line (impossible … certain) at y; AT(p) is the x of chance p on it."""
from maths_video.prim import *

INK = "#1F2A44"
WORDS = ["impossible", "unlikely", "even chance", "likely", "certain"]
AT = lambda p, x0=120, x1=880: x0 + p * (x1 - x0)
def SCALE(y=400, ons=None, **k):   # ons: one cue word per label, so the words appear as they are said
    out = [dict(a="line", x1=AT(0), y1=y, x2=AT(1), y2=y, color=INK, solid=True, **k)]
    for i, w in enumerate(WORDS):
        kk = dict(k, on=ons[i]) if ons else k
        out += [dict(a="line", x1=AT(i / 4), y1=y - 12, x2=AT(i / 4), y2=y + 12, color=INK, solid=True, **k), T(w, x=AT(i / 4) - 5.5 * len(w), y=y + (22 if i % 2 == 0 else -52), **kk)]
    return out
PIN = lambda e, p, y=400, **k: EMO(e, AT(p) - 22, y - 110, 44, **k)
VIDEOS = {}

VIDEOS["8.1"] = [
    SC("story", "Sports day",
       S("The weather app says there's a 90 percent chance of rain on sports day. Your friend says: it might rain.", EMO("🏃", 100, 190, 70, on="sports day"), EMO("📱", 220, 190, 60, on="weather app"), B("90% 🌧️", x=300, y=190, on="90 percent"), T("friend: “it **might** rain”", x=520, y=210, on="might rain")),
       S("Which tells you more? Pause the video and choose.", pause="8.1-k1", do=[PAUSE("Which tells you more: 90% chance of rain, or it might rain?")])),
    SC("recall", "Fractions of a whole",
       S("Let's remember. 3 out of 4 parts is three quarters.", BAR(4, 3, 180, x=80, w=400, on="3 out of 4"), T(F(3, 4), x=520, y=185, on="three quarters")),
       S("Quick question. Which is bigger: one half, or one quarter?", T(F(1, 2) + " or " + F(1, 4) + "?", x=80, y=290, id="q", on="Which is bigger"), wait=4),
       S("One half!", TICK("q"), T(F(1, 2), x=360, y=290, color=GREEN))),
    SC("idea", "The language of chance",
       S("We describe how likely something is with words on a likelihood scale. Impossible. Unlikely. Even chance. Likely. And certain.", *SCALE(y=280, ons=["Impossible.", "Unlikely.", "Even chance.", "Likely.", "certain."], on="likelihood scale")),
       S("Rolling a 7 on a normal dice is impossible. A coin landing heads is an even chance. 90 percent chance of rain is likely. That tells you much more than might!", PIN("🎲", 0, y=330, on="Rolling a 7"), PIN("🪙", 0.5, y=330, on="coin landing"), PIN("🌧️", 0.9, y=330, on="90 percent"), T("90% → **likely**", x=600, y=400, color=GREEN, on="is likely")),
       S("Your turn. How likely is a coin landing heads? Pause the video and choose.", pause="8.1-k2", do=[PAUSE("A coin lands heads: impossible, unlikely, even chance, likely or certain?")]),
       S("Even chance!", B("even chance", x=80, y=400, color=GREEN))),
    SC("idea", "Equally likely outcomes",
       S("Outcomes are equally likely when each has the same chance, like heads or tails on a fair coin, or 1 to 6 on a fair dice.", EMO("🪙", 100, 180, 60, on="fair coin"), EMO("🎲", 200, 180, 60, on="fair dice")),
       S("On this spinner, red has 2 of the 4 equal parts. That's an even chance. Blue and green each have 1 part. They're equally likely, but each one is unlikely.", PIE("s", 640, 330, [1, 1, 1, 1], r=130, shade=[0, 2], color="#F28B82", on="this spinner"), T("red **2 of 4** → even chance", x=80, y=300, on="red has"), T("blue, green **1 of 4** → unlikely", x=80, y=370, on="Blue and green"))),
    SC("ido", "Watch me: less than 6",
       S("Watch me. How likely is rolling a number less than 6 on a dice? 1, 2, 3, 4 and 5 are less than 6. That's 5 of the 6 outcomes. More than half, so it's likely.", EMO("🎲", 100, 180, 60, on="rolling a number"), MATH("1, 2, 3, 4, 5", x=200, y=190, on="1, 2, 3"), T("**5** of 6 > half", x=200, y=270, on="5 of the 6"), *SCALE(y=450, on="More than half"), PIN("🎲", 5 / 6, y=450, on="so it's likely"))),
    SC("wedo", "Together: a bag of counters",
       S("Let's think together. A bag has 1 blue counter, and 9 yellow. You take one without looking. How likely is blue? 1 of 10 is less than half. Think with me.", EMO("🔵", 100, 190, 40, on="1 blue"), EMO("🟡🟡🟡🟡🟡🟡🟡🟡🟡", 160, 190, 40, on="9 yellow", seq=0.08), T("1 of 10 < half", x=100, y=270, on="1 of 10"), wait=4),
       S("Unlikely!", B("unlikely", x=100, y=340, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. How likely is rolling a 0 on a 1 to 6 dice? Pause the video and choose.", pause="8.1-k3", do=[PAUSE("Rolling a 0 on a 1–6 dice: impossible, unlikely, even chance, likely or certain?")]),
       S("Impossible. There is no 0!", B("impossible", x=80, y=190, color=GREEN)),
       S("One more. A bag has 4 red beads and 4 white beads. How likely is red? Pause here if you need more time.", EMO("🔴🔴🔴🔴⚪⚪⚪⚪", 80, 280, 40, on="4 red", seq=0.08), T("red?", x=480, y=290, id="q", on="How likely"), wait=10),
       S("Even chance! 4 of 8 is a half.", TICK("q"), B("even chance", x=80, y=360, color=GREEN))),
    SC("error", "Spot the mistake",
       S("A bag has 2 red sweets and 8 green. Kiko said red is likely, because it could happen. Can you spot the mistake?", EMO("🔴🔴", 100, 180, 40, on="2 red"), EMO("🟢🟢🟢🟢🟢🟢🟢🟢", 200, 180, 40, on="8 green", seq=0.06), T("red: likely", x=100, y=260, id="bad", on="red is likely"), wait=4),
       S("Could happen doesn't mean likely! 2 of 10 is less than half, so red is unlikely.", CROSS("bad", on="doesn't mean"), T("2 of 10 < half → **unlikely**", x=100, y=330, color=GREEN, on="less than half")),
       S("Remember: compare with half.", T("Compare with **half**.", x=100, y=420, color=RED)),
       S("Quick check. 9 blue counters and 1 red. How likely is blue? Pause the video and choose.", pause="8.1-k4", do=[PAUSE("Quick check: 9 blue and 1 red. Blue is…")]),
       S("Likely!", B("likely", x=600, y=330, color=GREEN))),
    SC("life", "In real life",
       S("Weather forecasts, games and sports all use the language of chance.", EMO("🌦️", 100, 190, 70, on="Weather"), EMO("🎲", 220, 190, 70, on="games"), EMO("⚽", 340, 190, 70, on="sports")),
       S("A 10 percent chance of rain? Unlikely. Leave the umbrella!", T("10% → **unlikely**", x=100, y=320, on="10 percent"), EMO("☂️", 400, 300, 60, on="umbrella"))),
    SC("story", "Back to sports day",
       S("So 90 percent chance of rain tells you more. Rain is likely!", *SCALE(y=330, at=0.1), PIN("🌧️", 0.9, y=330, on="Rain is likely"), B("likely", x=600, y=180, color=GREEN, on="likely")),
       S("Pack a raincoat!", EMO("🧥", 120, 180, 60, id="r"), MOVE("r", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. The scale goes impossible, unlikely, even chance, likely, certain.", T("impossible · unlikely · even chance · likely · certain", x=80, y=170)),
       S("Even chance means half the time.", T("**Even chance** = half the time.", x=80, y=230)),
       S("Equally likely outcomes have the same chance.", T("**Equally likely**: same chance.", x=80, y=290)),
       S("Compare with half to decide likely or unlikely.", T("Compare with **half**.", x=80, y=350))),
]

VIDEOS["8.2"] = [
    SC("story", "Paper cup flip",
       S("Flip a paper cup. It can land upright, upside down, or on its side.", EMO("🥤", 100, 190, 70, on="Flip a paper cup"), T("upright · upside down · on its side", x=220, y=210, on="upright")),
       S("Are these equally likely? How could you find out? Pause the video and choose.", pause="8.2-k1", do=[PAUSE("How could you find out: flip it many times and record, or flip it once?")])),
    SC("recall", "Tally",
       S("Let's remember. A tally bundle shows 5.", T(TALLY(5) + " = **5**", x=80, y=190, on="tally bundle")),
       S("Quick question. How many does this tally show?", T(TALLY(12), x=80, y=280, id="q", on="How many"), wait=4),
       S("12!", TICK("q"), B("12", x=360, y=272, color=GREEN))),
    SC("idea", "Chance experiments",
       S("In a chance experiment, you repeat something many times. Each try is a trial. You record the results in a tally chart.", T("each try = a **trial**", x=80, y=170, on="Each try"), TABLE(["Cup lands", "Tally", "Frequency"], [["upright", TALLY(8), "8"], ["upside down", TALLY(10), "10"], ["on its side", TALLY(32), "32"]], "t", x=80, y=230, on="tally chart")),
       S("Upright: 8. Upside down: 10. On its side: 32. On its side happened most. So the outcomes are not equally likely!", ROW("t", 0, on="Upright"), ROW("t", 1, on="Upside down"), ROW("t", 2, on="On its side:"), CELL("t", 2, 2, on="happened most", color=GREEN, out=2), B("not equally likely", x=80, y=480, color=RED, on="not equally")),
       S("Your turn. How many trials were there altogether? Pause the video and answer.", pause="8.2-k2", do=[PAUSE("Total trials: 8 + 10 + 32 = ?")]),
       S("50!", B("50", x=760, y=470, color=GREEN))),
    SC("idea", "Predictions and simulations",
       S("Predict first, then compare. A fair coin, flipped 20 times? Predict about 10 heads. You might get 8, or 12. Results vary!", EMO("🪙", 100, 180, 60, on="fair coin"), T("predict ≈ **10** heads", x=200, y=190, on="Predict about"), T("got 8? 12? results **vary**", x=200, y=250, on="Results vary")),
       S("More trials usually get closer to the prediction.", T("more trials → **closer**", x=200, y=310, color=GREEN, on="More trials")),
       S("A simulation uses something simple to act out a real event, like a dice to choose one of 6 lunches.", EMO("🎲", 100, 400, 60, on="simulation"), T("dice → one of **6** lunches", x=200, y=420, on="6 lunches"))),
    SC("ido", "Watch me: a spinner",
       S("Watch me predict. A spinner is one quarter red. It spins 80 times. 80 divided by 4 is 20. So I predict about 20 reds.", PIE("s", 200, 300, [1, 1, 1, 1], r=110, shade=[0], color="#F28B82", on="one quarter red"), MATH("80 ÷ 4 = 20", x=420, y=230, on="80 divided"), B("≈ 20 reds", x=420, y=320, color=GREEN, on="I predict"))),
    SC("wedo", "Together: a fair coin",
       S("Let's predict together. A fair coin is flipped 50 times. Heads is half the time. Half of 50 is? Think with me.", EMO("🪙", 100, 190, 60, on="fair coin"), MATH("½ of 50 = ?", x=220, y=200, on="Half of 50"), wait=4),
       S("About 25 heads!", B("≈ 25", x=520, y=192, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. A fair coin is flipped 50 times. About how many heads would you expect? Pause the video and answer.", pause="8.2-k3", do=[PAUSE("A fair coin, 50 flips. Expected heads?")]),
       S("About 25.", B("≈ 25", x=80, y=190, color=GREEN)),
       S("One more. A fair dice is rolled 60 times. About how many 4s would you expect? Pause here if you need more time.", EMO("🎲", 80, 280, 50, on="fair dice"), MATH("60 ÷ 6 = ?", x=180, y=290, id="q", on="60 times"), wait=10),
       S("About 10!", TICK("q"), B("≈ 10", x=460, y=282, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko flipped a coin 10 times and got 7 heads. He said the coin is definitely unfair. Can you spot the mistake?", EMO("🪙", 100, 180, 60, on="flipped a coin"), T("10 flips → 7 heads", x=200, y=190, on="7 heads"), T("“definitely unfair”", x=200, y=260, id="bad", on="definitely"), wait=4),
       S("10 flips is too few! Small experiments vary a lot. Repeat many more times before you decide.", CROSS("bad", on="too few"), T("too few trials → **can't tell yet**", x=200, y=330, color=GREEN, on="too few")),
       S("Remember: small experiments vary a lot.", T("Small experiments **vary** a lot.", x=200, y=420, color=RED)),
       S("Quick check. 10 flips, 7 heads. Is the coin unfair? Pause the video and choose.", pause="8.2-k4", do=[PAUSE("Quick check: 10 flips, 7 heads. Unfair? Can't tell yet, or yes, definitely?")]),
       S("We can't tell yet!", B("can't tell yet", x=640, y=480, color=GREEN))),
    SC("life", "In real life",
       S("Scientists, game designers and weather forecasters all run experiments and simulations.", EMO("🔬", 100, 190, 70, on="Scientists"), EMO("🎮", 220, 190, 70, on="game designers"), EMO("🌦️", 340, 190, 70, on="weather")),
       S("The more trials, the more we can trust the results!", T("more trials → more **trust**", x=100, y=320, on="more trials"))),
    SC("story", "Back to the paper cup",
       S("So flip the cup many times and record the results. On its side happens most. The outcomes are not equally likely!", EMO("🥤", 100, 190, 70, at=0.1), T("on its side: **32** of 50", x=220, y=210, on="On its side"), B("not equally likely", x=220, y=280, color=RED, on="not equally")),
       S("Flip, flip, hooray!", EMO("🎉", 760, 300, 60, id="h"), MOVE("h", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. A trial is one try. Repeat it many times.", T("**Trial** = one try; repeat many times.", x=80, y=170)),
       S("Record results in a tally chart.", T("Record in a **tally chart**.", x=80, y=230)),
       S("Predict first, then compare.", T("**Predict**, then compare.", x=80, y=290)),
       S("And more trials give more reliable results.", T("More trials → more **reliable**.", x=80, y=350))),
]
