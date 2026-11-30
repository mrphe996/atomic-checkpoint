# -*- coding: utf-8 -*-
"""Science Stage 1 · Unit 5 lesson videos (Camday's own script, spoken by Ranger Hoot), with moving drawings (art_sound.py, art_kids.py)."""
from maths_video.prim import *
from maths_video.art_sound import drum, boom, spread, clock_away, wave
from maths_video.art_kids import noisy, sort_board, sort_go, growth, grow_on

VIDEOS = {}
NZ, DR, CA, WV, SB, GR = "nz", "dr", "ca", "wv", "sb", "gr"
LQ = ["loud", "quiet"]
LOUDQ = [("🥁", 0), ("🤫", 1), ("🚒", 0), ("🐭", 1)]
KAI = [("🤫", 1), ("⛈️", 0)]
SPR = lambda i, n, **k: spread(NZ, p=f"r{i}_", **k)

VIDEOS["5.1"] = [
    SC("story", "A sound walk",
       S("Tom goes on a sound walk. He hears a bird sing, a dog bark, and a car go by.", EMO("👦", 140, 300, 90, on="Tom"), ART(NZ, noisy(["🐦", "🐕", "🚗"]), 520, 170, 460), *SPR(0, 3, on="bird sing"), *SPR(1, 3, on="dog bark"), *SPR(2, 3, on="car go by")),
       S("Where do sounds come from? Let's find out.", T("Where do **sounds** come from?", x=80, y=420, w=460))),
    SC("recall", "Our senses",
       S("Let's remember. We have five senses: see, hear, smell, taste and touch.", ART(GR, growth(["👀", "👂", "👃", "👅", "✋"], ["see", "hear", "smell", "taste", "touch"], row=True), 520, 180, 460), *grow_on(GR, 5, ["see", "hear", "smell", "taste", "touch"], row=True)),
       S("Quick question. Which sense do we use to see a rainbow?", EMO("🌈", 140, 300, 80), T("see a rainbow → ?", x=80, y=400, id="q"), wait=3),
       S("Sight! We use our eyes.", TICK("q"), B("eyes", x=80, y=470, color=GREEN))),
    SC("idea", "Listen!",
       S("Sounds come from things around us. A bird singing. A door closing. People talking.", ART(NZ, noisy(["🐦", "🚪", "🗣️"], ["bird", "door", "people"]), 520, 170, 460), *SPR(0, 3, on="bird singing"), *SPR(1, 3, on="door closing"), *SPR(2, 3, on="People talking"), T("sounds come from **things**", x=80, y=200, w=440, on="Sounds come")),
       S("Sounds travel to us, and we hear them.", OUT(NZ), ART(DR, drum(), 520, 160, 460), HIDE(DR, ["rice"]), *boom(DR, on="travel"), T("sound **travels** to us", x=80, y=280, on="travel"))),
    SC("ido", "Watch me",
       S("Watch me listen. I close my eyes for one minute. I hear the wind, and a clock ticking. That's 2 sounds!", EMO("😌", 140, 320, 90, on="close my eyes"), ART(NZ, noisy(["🌬️", "🕰️"], ["wind", "clock"]), 520, 170, 460), HIDE(NZ, ["e0", "e1", "n0", "n1"]), SHOW(NZ, ["e0", "n0"], on="the wind", pt=True), *SPR(0, 2, on="the wind"), SHOW(NZ, ["e1", "n1"], on="clock ticking", pt=True), *SPR(1, 2, on="clock ticking"), B("2 sounds!", x=80, y=220, color=GREEN, on="2 sounds"))),
    SC("wedo", "Together",
       S("Let's think together. A drum. Does it make a sound? Think with me.", ART(DR, drum(), 520, 160, 460), HIDE(DR, ["rice"]), wait=3),
       S("Yes! Bang, bang!", B("Yes!", x=80, y=200, color=GREEN), *boom(DR, at=0.1))),
    SC("youtry", "Your turn",
       S("Your turn. Which body part do we use to hear sounds? Pause the video and choose.", EMO("🎵", 760, 170, 90), pause="5.1-k1", do=[PAUSE("Which body part do we use to hear sounds?")]),
       S("Our ears!", B("ears", x=80, y=200, color=GREEN), EMO("👂", 900, 170, 90, at=0.1)),
       S("One more. Which one makes a sound you can hear? A picture, a bell, or a rainbow? Pause the video and choose.", ART(NZ, noisy(["🖼️", "🔔", "🌈"]), 520, 330, 460), pause="5.1-k2", do=[PAUSE("Which one makes a sound you can hear?")]),
       S("The bell! Ding, ding!", B("bell", x=80, y=320, color=GREEN), *SPR(1, 3, at=0.1))),
    SC("error", "Spot the mistake",
       S("Kiko said: we hear with our eyes. Can you spot the mistake?", EMO("👀", 760, 260, 110), T("hear with our eyes?", x=80, y=210, id="bad", on="hear with our eyes"), wait=3),
       S("We see with our eyes. We hear with our ears!", CROSS("bad", on="see with"), B("hear: ears", x=80, y=300, color=GREEN, on="ears"), EMO("👂", 900, 260, 110, on="ears"))),
    SC("life", "In real life",
       S("Sounds help us. A school bell tells us it is time. A fire alarm warns us. A phone rings.", ART(NZ, noisy(["🔔", "🚨", "📱"], ["school bell", "fire alarm", "phone"]), 520, 170, 460), *SPR(0, 3, on="school bell"), *SPR(1, 3, on="fire alarm"), *SPR(2, 3, on="phone"))),
    SC("story", "Back to the walk",
       S("So Tom heard sounds from a bird, a dog and a car. Sounds are all around us!", ART(NZ, noisy(["🐦", "🐕", "🚗"]), 520, 170, 460), *SPR(0, 3, on="a bird"), *SPR(1, 3, on="a dog"), *SPR(2, 3, on="a car"), B("all around us!", x=80, y=200, color=GREEN, on="all around"))),
    SC("summary", "Remember",
       S("Let's remember. We hear sounds with our ears.", T("We hear with our **ears**.", x=80, y=190)),
       S("Sounds come from things around us.", T("Sounds come from things **around us**.", x=80, y=260, w=460))),
]

VIDEOS["5.2"] = [
    SC("story", "Shh, baby is sleeping",
       S("Baby Kai is sleeping. Dad whispers. But then thunder goes BOOM!", EMO("👶", 140, 300, 90, on="Baby Kai"), ART(NZ, noisy(["🤫", "⛈️"]), 520, 170, 460), *spread(NZ, p="r0_", size=1.6, on="whispers"), *spread(NZ, p="r1_", size=5, lap=0.8, on="BOOM")),
       S("Why do some sounds wake us up? Let's find out.", T("Why do some sounds **wake** us?", x=80, y=420, w=460))),
    SC("recall", "Sounds around us",
       S("Let's remember. We hear sounds with our ears.", EMO("👂", 760, 260, 110), T("hear with **ears**", x=80, y=210, on="ears")),
       S("Quick question. Does a clock make a sound?", EMO("🕰️", 140, 320, 80), T("a clock?", x=80, y=400, id="q"), wait=3),
       S("Yes! Tick, tock.", TICK("q"), B("Yes!", x=80, y=470, color=GREEN))),
    SC("idea", "Loud and quiet",
       S("Some sounds are loud, like a drum, or a fire engine.", ART(WV, wave("loud"), 520, 140, 460), DRAW(WV, "w", 1.2, on="loud"), T("**loud**", x=80, y=200, id="tl", on="loud"), EMO("🥁", 140, 300, 70, id="e1", on="drum"), EMO("🚒", 240, 300, 70, id="e2", on="fire engine")),
       S("Some sounds are quiet, like a whisper.", ART("wv2", wave("quiet"), 520, 360, 460), DRAW("wv2", "w", 1.2, on="quiet"), T("**quiet**", x=80, y=400, id="tq", on="quiet"), EMO("🤫", 140, 470, 70, id="e3", on="whisper")),
       S("The same sound is quieter when you are further away from it.", OUT(WV), OUT("wv2"), OUT("tl"), OUT("tq"), OUT("e1"), OUT("e2"), OUT("e3"), ART(CA, clock_away(), 520, 160, 460), HIDE(CA, ["towel"]), *spread(CA, on="same sound"), PA(CA, "kid", [{"transform": "translateX(0)"}, {"transform": "translateX(220px)"}], 2.0, fill="both", on="further away"), T("further away: **quieter**", x=80, y=280, w=440, on="further away"))),
    SC("ido", "Watch me",
       S("Watch me walk away from a bell. Near the bell, it is loud. Far away, it is quiet.", ART(CA, clock_away(), 520, 160, 460), HIDE(CA, ["towel"]), *spread(CA, size=5, at=0.2), T("near: **loud**", x=80, y=210, on="Near the bell"), PA(CA, "kid", [{"transform": "translateX(0)"}, {"transform": "translateX(220px)"}], 2.0, fill="both", on="Far away"), T("far: **quiet**", x=80, y=270, on="Far away"))),
    SC("wedo", "Together",
       S("Let's think together. A mouse squeaks. Is that loud, or quiet? Think with me.", EMO("🐭", 760, 280, 110), wait=3),
       S("Quiet!", B("quiet", x=80, y=200, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. Which sound is loud? Thunder, a cat purring, or a whisper? Pause the video and choose.", EMO("⛈️", 640, 250, 90), EMO("🐱", 790, 250, 90), EMO("🤫", 940, 250, 90), pause="5.2-k1", do=[PAUSE("Which sound is LOUD?")]),
       S("Thunder!", B("thunder", x=80, y=200, color=GREEN)),
       S("One more. You walk away from a radio. Does the sound get louder, quieter, or stay the same? Pause the video and choose.", EMO("📻", 760, 450, 100, on="radio"), pause="5.2-k2", do=[PAUSE("You walk away from a radio. The sound gets…")]),
       S("Quieter!", B("quieter", x=80, y=300, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko said: a sound gets louder when you walk away. Can you spot the mistake?", T("walk away: louder?", x=80, y=210, id="bad", on="walk away"), ART(CA, clock_away(), 520, 160, 460), HIDE(CA, ["towel"]), *spread(CA, at=0.2), wait=3),
       S("Walking away makes a sound quieter. Walking closer makes it louder!", CROSS("bad", on="Walking away"), PA(CA, "kid", [{"transform": "translateX(0)"}, {"transform": "translateX(220px)"}, {"transform": "translateX(0)"}], 3.0, fill="both", on="Walking away"), B("away: quieter", x=80, y=300, color=GREEN, on="quieter"), T("closer: louder", x=80, y=380, on="closer"))),
    SC("life", "In real life",
       S("We whisper in a library. We shout to a friend far away. Loud sounds can hurt our ears, so we cover them!", ART(SB, sort_board(LOUDQ, LQ), 520, 150, 460), *sort_go(SB, LOUDQ, LQ, at=0.3), EMO("🙉", 140, 420, 80, on="cover them"))),
    SC("story", "Back to the baby",
       S("So the whisper was quiet, but the thunder was loud. That is why baby Kai woke up!", ART(SB, sort_board(KAI, LQ), 520, 150, 460), *sort_go(SB, KAI, LQ, ["whisper was quiet", "thunder was loud"]), EMO("👶", 140, 400, 80, id="b", on="woke up"), MOVE("b", 0, -20, on="woke up", dur=0.3))),
    SC("summary", "Remember",
       S("Let's remember. Some sounds are loud, and some are quiet.", T("**Loud** and **quiet** sounds.", x=80, y=190)),
       S("A sound is quieter when you are further away.", T("Further away: **quieter**.", x=80, y=260))),
]
