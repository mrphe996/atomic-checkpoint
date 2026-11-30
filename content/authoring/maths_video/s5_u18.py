# -*- coding: utf-8 -*-
"""Stage 5 · Unit 18 lesson videos (Camday's own script, spoken by Zib). Helpers and layout rules: prim.py.
AXES draws a 0..8 × 0..7 grid (50 px squares, origin OX, OY); P(x, y) is a point's pixel; PIN puts an emoji on it."""
from maths_video.prim import *

INK, OX, OY, Z = "#1F2A44", 120, 560, 50
P = lambda x, y: (OX + x * Z, OY - y * Z)
L = lambda x1, y1, x2, y2, color=INK, **k: dict(a="line", x1=x1, y1=y1, x2=x2, y2=y2, color=color, solid=True, **k)
def AXES(**k):
    out = [L(OX + i * Z, OY, OX + i * Z, OY - 7 * Z, color="#C9D3E3", **k) for i in range(1, 9)] + [L(OX, OY - j * Z, OX + 8 * Z, OY - j * Z, color="#C9D3E3", **k) for j in range(1, 8)]
    out += [L(OX, OY, OX + 8 * Z, OY, **k), L(OX, OY, OX, OY - 7 * Z, **k)]
    out += [T(str(i), x=OX + i * Z - 6, y=OY + 8, **k) for i in range(9)] + [T(str(j), x=OX - 28, y=OY - j * Z - 14, **k) for j in range(1, 8)]
    return out
PIN = lambda e, x, y, size=32, **k: EMO(e, P(x, y)[0] - size // 2, P(x, y)[1] - size // 2, size, **k)
def SHAPE(pts, color=RED, **k):   # join grid points into a closed outline
    q = [P(*p) for p in pts]
    return [L(*q[i], *q[(i + 1) % len(q)], color=color, **k) for i in range(len(q))]
VIDEOS = {}

VIDEOS["18.1"] = [
    SC("story", "Treasure map",
       S("A treasure map has a grid. The treasure is 5 squares across, and 3 squares up from the corner.", EMO("🗺️", 640, 180, 70, on="treasure map"), *AXES(on="has a grid"), PIN("💰", 5, 3, on="The treasure"), T("5 across, 3 up", x=640, y=280, on="5 squares")),
       S("How could you write its position in a short way? Pause the video and answer.", pause="18.1-k1", do=[PAUSE("Before you read on: write the treasure's position.")])),
    SC("recall", "Number lines",
       S("Let's remember. On a number line, count along from 0.", NL("n", 0, 8, y=340, on="count along")),
       S("Quick question. What number is 4 steps right of 0?", JUMP("n", 0, 4, label="4 steps", on="4 steps"), T("4 steps right of 0?", x=80, y=440, id="q", on="Quick question"), wait=4),
       S("4!", TICK("q"), B("4", x=420, y=432, color=GREEN))),
    SC("idea", "Coordinates",
       S("Coordinates give a position as x, then y. Go across first, along the x-axis. Then go up, along the y-axis. The corner, 0, 0, is the origin.", *AXES(on="Coordinates"), T("**(x, y)**", x=640, y=180, on="x, then y"), T("x-axis →", x=540, y=540, color=BLUE, on="along the x-axis"), T("↑ y-axis", x=50, y=150, color=BLUE, on="along the y-axis"), PIN("🔴", 0, 0, id="o", on="the origin"), T("origin", x=150, y=520, on="the origin")),
       S("So the treasure is at 5, 3. Along the corridor, then up the stairs!", MOVE("o", 5 * Z, 0, on="Along the corridor", dur=0.8), MOVE("o", 0, -3 * Z, on="up the stairs", dur=0.6), B("(5, 3)", x=640, y=260, color=GREEN, on="5, 3")),
       S("Your turn. Is the first number in x, y across, or up? Pause the video and choose.", pause="18.1-k2", do=[PAUSE("The first number in (x, y) is… across, or up?")]),
       S("Across!", B("across", x=640, y=340, color=GREEN))),
    SC("idea", "Vertices of shapes",
       S("Plot the vertices of a shape, and join them. A rectangle has vertices at 1, 1; 5, 1; and 5, 4. Where's the fourth?", *AXES(at=0.1), PIN("🔵", 1, 1, on="1, 1"), PIN("🔵", 5, 1, on="5, 1"), PIN("🔵", 5, 4, on="5, 4"), PIN("❓", 1, 4, on="the fourth")),
       S("It has the same x as 1, 1; and the same y as 5, 4. So it's at 1, 4.", *SHAPE([(1, 1), (5, 1), (5, 4), (1, 4)], on="same x"), B("(1, 4)", x=640, y=220, color=GREEN, on="it's at 1, 4"))),
    SC("ido", "Watch me: plot (2, 4)",
       S("Watch me plot 2, 4. I go 2 across first. Then 4 up. There it is!", *AXES(at=0.1), PIN("⭐", 0, 0, id="s", on="Watch me"), MOVE("s", 2 * Z, 0, on="2 across", dur=0.6), MOVE("s", 0, -4 * Z, on="4 up", dur=0.6), B("(2, 4)", x=640, y=220, color=GREEN, on="There it is"))),
    SC("wedo", "Together: on an axis",
       S("Let's think together. Where is 0, 5? We go 0 across. Then 5 up. Which axis is it on? Think with me.", *AXES(at=0.1), PIN("🟢", 0, 5, on="5 up"), wait=4),
       S("The y-axis!", B("y-axis", x=640, y=220, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. Is 0, 5 on the y-axis, or the x-axis? Pause the video and choose.", pause="18.1-k3", do=[PAUSE("(0, 5) is on the… y-axis, or x-axis?")]),
       S("The y-axis.", B("y-axis", x=80, y=190, color=GREEN)),
       S("One more. A rectangle has vertices at 0, 0; 4, 0; and 4, 2. Where's the fourth? Pause here if you need more time.", T("(0, 0), (4, 0), (4, 2), ?", x=80, y=290, id="q", on="vertices at"), wait=10),
       S("0, 2!", TICK("q"), B("(0, 2)", x=520, y=282, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko wanted the point 5 across and 3 up. He wrote 3, 5. Can you spot the mistake?", T("5 across, 3 up", x=640, y=180, on="5 across"), *AXES(at=0.1), PIN("❌", 3, 5, id="bad", on="He wrote"), T("(3, 5)", x=640, y=240, on="3, 5"), wait=4),
       S("He wrote up first! Across comes first: 5, 3.", PIN("✅", 5, 3, on="Across comes"), B("(5, 3)", x=640, y=300, color=GREEN, on="5, 3")),
       S("Remember: x then y. Along the corridor, then up the stairs.", T("**x** then **y**", x=640, y=380, color=RED)),
       S("Quick check. A square has vertices 2, 1; 5, 1; and 5, 4. Where's the fourth? Pause the video and answer.", pause="18.1-k4", do=[PAUSE("Quick check: square (2, 1), (5, 1), (5, 4). Fourth vertex?")]),
       S("2, 4!", B("(2, 4)", x=640, y=440, color=GREEN))),
    SC("life", "In real life",
       S("Maps, games and computer screens all use coordinates.", EMO("🗺️", 100, 190, 70, on="Maps"), EMO("🎮", 220, 190, 70, on="games"), EMO("🖥️", 340, 190, 70, on="computer")),
       S("Every pixel on a screen has its own coordinates!", T("pixel → **(x, y)**", x=100, y=320, on="pixel"))),
    SC("story", "Back to the treasure",
       S("So the treasure is at 5, 3: 5 across, then 3 up!", *AXES(at=0.1), PIN("💰", 5, 3, at=0.1), B("(5, 3)", x=640, y=220, color=GREEN, on="5, 3")),
       S("Treasure found!", EMO("🏴‍☠️", 700, 320, 60, id="p"), MOVE("p", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. Coordinates are x, then y.", T("Coordinates: **(x, y)**.", x=80, y=170)),
       S("Across first, then up.", T("**Across** first, then **up**.", x=80, y=230)),
       S("The origin is 0, 0.", T("Origin = **(0, 0)**.", x=80, y=290)),
       S("Plot vertices, then join them.", T("Plot **vertices**, then join.", x=80, y=350))),
]

SQ_A = [(1, 4), (3, 4), (3, 6), (1, 6)]
SQ_B = [(4, 2), (6, 2), (6, 4), (4, 4)]
VIDEOS["18.2"] = [
    SC("story", "Moving a game piece",
       S("In a computer game, a block slides 3 squares right, and 2 squares down. It doesn't turn, or flip.", EMO("🎮", 640, 180, 70, on="computer game"), *AXES(on="a block"), *SHAPE(SQ_A, color=BLUE, on="a block"), T("3 right, 2 down", x=640, y=280, on="3 squares right")),
       S("Does the block change size? Pause the video and choose.", pause="18.2-k1", do=[PAUSE("Does the block change size? Yes or no?")])),
    SC("recall", "Coordinates",
       S("Let's remember. Coordinates are across, then up.", T("**(x, y)** = across, up", x=80, y=190, on="across, then up")),
       S("Quick question. What point is 3 right of 1, 4?", T("3 right of (1, 4)?", x=80, y=280, id="q", on="3 right"), wait=4),
       S("4, 4!", TICK("q"), B("(4, 4)", x=420, y=272, color=GREEN))),
    SC("idea", "Translation",
       S("A translation slides a shape. Every point moves the same distance, in the same direction. The shape stays the same size, and the same way round.", *AXES(on="translation"), *SHAPE(SQ_A, color=BLUE, on="slides a shape"), PIN("🔴", 1, 4, id="c", on="Every point"), MOVE("c", 3 * Z, 0, on="same distance", dur=0.6), MOVE("c", 0, 2 * Z, on="same direction", dur=0.6), *SHAPE(SQ_B, color=GREEN, on="same size")),
       S("Square A moves 3 right and 2 down. The corner 1, 4 moves to 4, 2.", T("A → B: **3 right, 2 down**", x=640, y=180, on="3 right and 2 down"), MATH("(1, 4) → (4, 2)", x=640, y=250, color=GREEN, on="moves to")),
       S("Your turn. 1, 4 moves 3 right and 2 down. Where does it go? Pause the video and answer.", pause="18.2-k2", do=[PAUSE("(1, 4) moves 3 right, 2 down. Where?")]),
       S("4, 2!", B("(4, 2)", x=640, y=330, color=GREEN))),
    SC("idea", "Translating coordinates",
       S("Right adds to x. Left takes away from x. Up adds to y. Down takes away from y.", TABLE(["Move", "Change", "Example: (2, 5)"], [["right", "add to x", "3 right → (5, 5)"], ["left", "subtract from x", "1 left → (1, 5)"], ["up", "add to y", "2 up → (2, 7)"], ["down", "subtract from y", "4 down → (2, 1)"]], "t", x=80, y=160, on="Right adds"), ROW("t", 0, on="Right adds"), ROW("t", 1, on="Left takes"), ROW("t", 2, on="Up adds"), ROW("t", 3, on="Down takes"))),
    SC("ido", "Watch me: (4, 1)",
       S("Watch me move 4, 1: 2 left, and 5 up. Left takes 2 from x: 4 take away 2 is 2. Up adds 5 to y: 1 plus 5 is 6. So it's 2, 6.", *AXES(at=0.1), PIN("⭐", 4, 1, id="s", on="move 4, 1"), MOVE("s", -2 * Z, 0, on="Left takes", dur=0.6), MOVE("s", 0, -5 * Z, on="Up adds", dur=0.6), MATH("x: 4 − 2 = 2", x=640, y=200, on="4 take away 2"), MATH("y: 1 + 5 = 6", x=640, y=270, on="1 plus 5"), B("(2, 6)", x=640, y=350, color=GREEN, on="So it's"))),
    SC("wedo", "Together: describe it",
       S("Let's describe a move together. 1, 1 moves to 1, 5. x stays the same. y goes from 1 to 5. Think with me.", *AXES(at=0.1), PIN("🔵", 1, 1, id="b", on="1, 1 moves"), MOVE("b", 0, -4 * Z, on="1 to 5", dur=0.8), MATH("y: 1 → 5", x=640, y=220, on="y goes"), wait=4),
       S("4 up!", B("4 up", x=640, y=300, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. 4, 1 moves 2 left and 5 up. Where does it go? Pause the video and answer.", pause="18.2-k3", do=[PAUSE("(4, 1) moves 2 left, 5 up. Where?")]),
       S("2, 6.", B("(2, 6)", x=80, y=190, color=GREEN)),
       S("One more. Translate 2, 5 one right and 3 down. Pause here if you need more time.", T("(2, 5) → 1 right, 3 down?", x=80, y=290, id="q", on="Translate 2, 5"), wait=10),
       S("3, 2!", TICK("q"), B("(3, 2)", x=540, y=282, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko moved 3, 6 two squares down. He added 2 to y, and got 3, 8. Can you spot the mistake?", MATH("(3, 6) → 2 down → (3, 8)", x=80, y=180, id="bad", on="added 2"), wait=4),
       S("Down makes y smaller! Take away 2: 6 take away 2 is 4. So it's 3, 4.", CROSS("bad", on="smaller"), MATH("y: 6 − 2 = 4", x=80, y=260, on="6 take away 2"), B("(3, 4)", x=80, y=340, color=GREEN, on="So it's")),
       S("Remember: down and left make numbers smaller.", T("**Down** and **left** → smaller.", x=80, y=430, color=RED)),
       S("Quick check. Where does 3, 6 go when it moves 2 down? Pause the video and answer.", pause="18.2-k4", do=[PAUSE("Quick check: (3, 6) moves 2 down?")]),
       S("3, 4!", B("(3, 4)", x=600, y=340, color=GREEN))),
    SC("life", "In real life",
       S("Games, animations and robot arms all use translations.", EMO("🎮", 100, 190, 70, on="Games"), EMO("🎬", 220, 190, 70, on="animations"), EMO("🦾", 340, 190, 70, on="robot")),
       S("Every time a game piece slides, its coordinates change!", T("slide → **new coordinates**", x=100, y=320, on="slides"))),
    SC("story", "Back to the game",
       S("So the block slides 3 right and 2 down. It stays the same size, and the same way round!", *AXES(at=0.1), *SHAPE(SQ_A, color=BLUE, at=0.1), *SHAPE(SQ_B, color=GREEN, on="slides"), B("same size", x=640, y=220, color=GREEN, on="same size")),
       S("Level up!", EMO("⭐", 700, 320, 60, id="l"), MOVE("l", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. A translation slides a shape.", T("**Translation** = slide.", x=80, y=170)),
       S("Every point moves the same way.", T("Every point moves the **same** way.", x=80, y=230)),
       S("Right and up add. Left and down take away.", T("Right/up **+** · left/down **−**", x=80, y=290)),
       S("The shape doesn't turn, flip or change size.", T("No turning, flipping or resizing.", x=80, y=350))),
]
