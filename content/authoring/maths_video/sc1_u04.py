# -*- coding: utf-8 -*-
"""Science Stage 1 · Unit 4 lesson videos (Camday's own script, spoken by Ranger Hoot), with moving drawings (art_force.py, art_kids.py)."""
from maths_video.prim import *
from maths_video.art_force import box_forces, slide_box
from maths_video.art_kids import race, drive, kick_turn, ROLL_TURN, sort_board, sort_go

VIDEOS = {}
BX, RC, KT, SB = "bx", "rc", "kt", "sb"
DAY = [("🍼", 0), ("🧥", 1), ("🔘", 0), ("🚪", 1)]
PP = ["push", "pull"]

VIDEOS["4.1"] = [
    SC("story", "At the playground",
       S("At the playground, Ana pushes a swing. Then she pulls a wagon.", EMO("👧", 140, 300, 90, on="Ana"), EMO("🪢", 700, 230, 90, id="sw", on="a swing"), MOVE("sw", 120, 0, on="pushes", dur=0.6), EMO("🛒", 900, 420, 90, id="w", on="a wagon"), MOVE("w", -200, 0, on="pulls", dur=0.8)),
       S("What is a push? What is a pull? Let's find out.", T("**push** or **pull**?", x=80, y=420))),
    SC("recall", "Things move",
       S("Let's remember. Things can move. A ball rolls. A car drives.", EMO("⚽", 620, 230, 80, id="b", on="A ball"), MOVE("b", 260, 0, on="rolls", rot=360, dur=1), EMO("🚗", 620, 400, 80, id="c", on="A car"), MOVE("c", 300, 0, on="drives", dur=1)),
       S("Quick question. Can a rock move on its own?", EMO("🪨", 140, 300, 80), T("Can a rock move on its own?", x=80, y=420, w=440, id="q"), wait=3),
       S("No! Something must move it.", TICK("q"), B("No!", x=80, y=490, color=GREEN))),
    SC("idea", "Pushes and pulls",
       S("A push moves something away from you.", ART(BX, box_forces(), 520, 160, 460), HIDE(BX, ["pull", "rope"]), SHOW(BX, "push", on="A push", pt=True), slide_box(BX, 150, on="away"), T("**push**: away", x=80, y=200, on="away")),
       S("A pull moves something towards you.", OUT(BX), ART("bx2", box_forces(), 520, 160, 460), HIDE("bx2", ["push"]), SHOW("bx2", "pull", on="A pull", pt=True), slide_box("bx2", 150, on="towards"), T("**pull**: towards", x=80, y=270, on="towards")),
       S("We push a door to close it. We pull a door to open it.", T("push to **close**", x=80, y=360, on="to close"), T("pull to **open**", x=80, y=420, on="to open"), EMO("🚪", 140, 490, 70, on="door"))),
    SC("ido", "Watch me",
       S("Watch me. I ask: is it moving away from me, or towards me? I roll a ball to my friend. It moves away. So rolling it is a push!", T("away or towards?", x=80, y=190, on="I ask"), EMO("🧒", 600, 300, 90), EMO("⚽", 680, 330, 60, id="b"), MOVE("b", 260, 0, on="roll a ball", rot=360, dur=1.2), EMO("👦", 960, 300, 90, on="my friend"), B("push!", x=80, y=280, color=GREEN, on="So rolling"))),
    SC("wedo", "Together",
       S("Let's think together. You pull up your socks. Is that a push, or a pull? Think with me.", EMO("🧦", 760, 320, 110, id="sk"), wait=3),
       S("A pull! They move towards you.", B("pull", x=80, y=200, color=GREEN), MOVE("sk", 0, -80, at=0.2, dur=0.8))),
    SC("youtry", "Your turn",
       S("Your turn. You kick a ball. Is that a push, or a pull? Pause the video and choose.", EMO("⚽", 760, 260, 100, on="kick a ball"), pause="4.1-k1", do=[PAUSE("You kick a ball. Is that a push or a pull?")]),
       S("A push!", B("push", x=80, y=200, color=GREEN)),
       S("One more. You open a drawer. Is that a push, or a pull? Pause the video and choose.", EMO("🗄️", 760, 440, 100), pause="4.1-k2", do=[PAUSE("You open a drawer. Is that a push or a pull?")]),
       S("A pull! The drawer comes towards you.", B("pull", x=80, y=320, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko said: closing a door is a pull. Can you spot the mistake?", EMO("🚪", 760, 260, 120, id="dr"), T("close a door = pull?", x=80, y=210, id="bad", on="closing a door"), wait=3),
       S("The door moves away from you. So closing it is a push!", CROSS("bad", on="moves away"), MOVE("dr", 120, 0, on="moves away", dur=0.8), B("push", x=80, y=300, color=GREEN, on="is a push"))),
    SC("life", "In real life",
       S("We push and pull all day. Push a pram. Pull a zip. Push a button!", ART(SB, sort_board(DAY, PP), 520, 150, 460), *sort_go(SB, DAY, PP, ["pram", "zip", "button", None]))),
    SC("story", "Back to the playground",
       S("So Ana pushes the swing away, and pulls the wagon towards her.", ART(BX, box_forces(), 520, 160, 460), HIDE(BX, ["pull", "rope"]), slide_box(BX, 150, on="pushes"), T("push: away", x=80, y=210, on="pushes"), T("pull: towards", x=80, y=280, on="pulls"), EMO("🛒", 900, 470, 80, id="w", on="pulls"), MOVE("w", -200, 0, on="towards her", dur=0.8))),
    SC("summary", "Remember",
       S("Let's remember. A push moves something away from you.", T("**Push**: away from you.", x=80, y=190)),
       S("A pull moves something towards you.", T("**Pull**: towards you.", x=80, y=260))),
]

VIDEOS["4.2"] = [
    SC("story", "Toy car race",
       S("Max and Lily race toy cars. Max gives a gentle push. Lily gives a big push!", ART(RC, race(), 520, 150, 460), HIDE(RC, ["pA", "pB"]), SHOW(RC, "pA", on="gentle push", pt=True), SHOW(RC, "pB", on="big push", pt=True)),
       S("Whose car goes further? Let's find out.", T("Whose car goes **further**?", x=80, y=420, w=460))),
    SC("recall", "Push and pull",
       S("Let's remember. A push moves something away. A pull moves it towards you.", ART(BX, box_forces(), 520, 160, 460), HIDE(BX, ["pull", "rope"]), slide_box(BX, 120, on="away"), T("**push**: away, **pull**: towards", x=80, y=190, w=440, on="A push")),
       S("Quick question. You throw a ball. Is that a push, or a pull?", EMO("⚾", 140, 300, 70), T("throw = ?", x=80, y=380, id="q"), wait=3),
       S("A push!", TICK("q"), B("push", x=80, y=450, color=GREEN))),
    SC("idea", "Changing how things move",
       S("A bigger push makes a ball go faster, and further.", ART(RC, race(), 520, 150, 460), HIDE(RC, ["pA", "pB"]), SHOW(RC, "pA", on="bigger push"), drive(RC, "cA", 120, 1.6, on="bigger push"), SHOW(RC, "pB", on="faster"), drive(RC, "cB", 300, 0.9, on="faster"), T("bigger push: **faster**, **further**", x=80, y=200, w=440, on="bigger push")),
       S("A push against a moving ball can slow it down, or stop it.", OUT(RC), EMO("⚽", 620, 300, 70, id="b2"), MOVE("b2", 200, 0, on="moving ball", rot=360, dur=1), EMO("🧤", 900, 300, 80, id="gl", on="stop it"), T("push against: **slow** or **stop**", x=80, y=290, w=440, on="slow it down")),
       S("A push from the side makes it change direction.", OUT("gl"), OUT("b2"), ART(KT, kick_turn(), 520, 150, 460), HIDE(KT, ["side"]), SHOW(KT, "side", on="from the side", pt=True), PA(KT, "ball", ROLL_TURN, 2.0, fill="both", on="push from"), T("push from the side: **turn**", x=80, y=380, w=440, on="from the side"))),
    SC("ido", "Watch me",
       S("Watch me roll a ball, and push it from the side. It turns, and goes a new way!", ART(KT, kick_turn(), 520, 150, 460), HIDE(KT, ["side"]), PA(KT, "ball", ROLL_TURN, 2.4, fill="both", on="roll a ball"), SHOW(KT, "side", on="from the side", pt=True), B("new direction!", x=80, y=250, color=GREEN, on="new way"))),
    SC("wedo", "Together",
       S("Let's think together. You push a swing gently, then harder. When does it go higher? Think with me.", EMO("🪢", 760, 260, 110, id="sw"), MOVE("sw", 40, -10, on="gently", dur=0.5), MOVE("sw", 0, 0, on="then harder", dur=0.5), wait=3),
       S("Harder! A bigger push makes it go higher.", B("harder push", x=80, y=200, color=GREEN), MOVE("sw", 120, -60, on="higher", dur=0.6))),
    SC("youtry", "Your turn",
       S("Your turn. Which push makes a toy car go further? A gentle push, or a big push? Pause the video and choose.", ART(RC, race(), 520, 150, 460), pause="4.2-k1", do=[PAUSE("Which push makes a toy car go further?")]),
       S("A big push!", B("a big push", x=80, y=200, color=GREEN), drive(RC, "cA", 110, 1.6, at=0.1), drive(RC, "cB", 320, 1.0, at=0.1)),
       S("One more. A goalkeeper stops a ball. What did the push do? Pause the video and choose.", OUT(RC), EMO("🧤", 860, 300, 100, on="goalkeeper"), EMO("⚽", 620, 300, 70, id="gb"), MOVE("gb", 180, 0, at=0.3, dur=0.8), pause="4.2-k2", do=[PAUSE("A goalkeeper stops a ball. What did the push do?")]),
       S("It stopped the ball!", B("stopped it", x=80, y=300, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko said: a gentle push makes a ball go further than a big push. Can you spot the mistake?", T("gentle push: further?", x=80, y=210, w=440, id="bad", on="gentle push"), ART(RC, race(), 520, 150, 460), wait=3),
       S("A bigger push makes things go faster and further!", CROSS("bad", on="bigger push"), drive(RC, "cA", 110, 1.6, on="bigger push"), drive(RC, "cB", 320, 1.0, on="bigger push"), B("big push: further", x=80, y=300, color=GREEN, on="further"))),
    SC("life", "In real life",
       S("In football, players kick hard to shoot far, and kick gently to pass to a friend.", EMO("⚽", 620, 260, 70, id="fb"), MOVE("fb", 300, -60, on="kick hard", dur=0.6), EMO("🥅", 960, 200, 80, on="shoot far"), T("hard: far", x=80, y=200, on="kick hard"), T("gentle: near", x=80, y=260, on="kick gently"))),
    SC("story", "Back to the race",
       S("So Lily's big push made her car go faster and further. She wins!", ART(RC, race(), 520, 150, 460), drive(RC, "cA", 110, 1.6, at=0.1), drive(RC, "cB", 330, 1.0, on="faster"), EMO("🏆", 140, 320, 90, on="She wins"))),
    SC("summary", "Remember",
       S("Let's remember. A bigger push makes things go faster and further.", T("Bigger push: **faster**, **further**.", x=80, y=190, w=460)),
       S("A push can slow things down, stop them, or change their direction.", T("A push can **slow**, **stop** or **turn**.", x=80, y=290, w=460))),
]
