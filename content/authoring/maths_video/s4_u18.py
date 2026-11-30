# -*- coding: utf-8 -*-
"""Stage 4 · Unit 18 lesson videos (Camday's own script, spoken by Polly). Helpers and layout rules: prim.py.
AXES draws a 0..7 × 0..6 coordinate grid (60 px squares, origin at OX, OY); P(x, y) is a grid point's pixel centre.
MIRROR shapes use CELLS on a 50 px grid with a red mirror line."""
from maths_video.prim import *

INK, OX, OY, Z = "#1F2A44", 140, 540, 60
P = lambda x, y: (OX + x * Z, OY - y * Z)
def AXES(**k):
    out = [dict(a="line", x1=OX + i * Z, y1=OY, x2=OX + i * Z, y2=OY - 6 * Z, color="#C9D3E3", solid=True, **k) for i in range(1, 8)]
    out += [dict(a="line", x1=OX, y1=OY - j * Z, x2=OX + 7 * Z, y2=OY - j * Z, color="#C9D3E3", solid=True, **k) for j in range(1, 7)]
    out += [dict(a="line", x1=OX, y1=OY, x2=OX + 7 * Z, y2=OY, color=INK, solid=True, **k), dict(a="line", x1=OX, y1=OY, x2=OX, y2=OY - 6 * Z, color=INK, solid=True, **k)]
    out += [T(str(i), x=OX + i * Z - 6, y=OY + 8, **k) for i in range(8)] + [T(str(j), x=OX - 30, y=OY - j * Z - 14, **k) for j in range(1, 7)]
    return out
PIN = lambda e, x, y, **k: EMO(e, P(x, y)[0] - 18, P(x, y)[1] - 18, 36, **k)
COMPASS = lambda x=760, y=170, **k: [T("**N**", x=x, y=y, **k), T("**S**", x=x, y=y + 140, **k), T("**W**", x=x - 70, y=y + 70, **k), T("**E**", x=x + 70, y=y + 70, **k), EMO("🧭", x - 15, y + 55, 50, **k)]
VIDEOS = {}

VIDEOS["18.1"] = [
    SC("story", "Park map",
       S("On a park map, the café is at 2, 5. The playground is at 6, 1. North is at the top.", *AXES(at=0.1), PIN("☕", 2, 5, on="café"), PIN("🛝", 6, 1, on="playground"), T("**N** ↑", x=700, y=160, on="North")),
       S("Which way do you walk from the café to the playground? East and south, or west and north? Pause the video and choose.", pause="18.1-k1", do=[PAUSE("Café to playground goes… east and south, or west and north?")])),
    SC("recall", "Grids",
       S("Let's remember. On a grid, we go across first, then up.", T("**across** first, then **up**", x=80, y=190, on="across first")),
       S("Quick question. In 2, 5, how far across do we go?", MATH("(2, 5)", x=80, y=280, id="q", on="In 2, 5"), wait=4),
       S("2!", TICK("q"), B("2", x=260, y=272, color=GREEN))),
    SC("idea", "Coordinates",
       S("A point is written across, then up. Start at 0, 0. Go across the bottom, then up the side.", *AXES(on="Start at"), T("**(across, up)**", x=640, y=180, on="across, then up"), PIN("🔴", 0, 0, on="Start at", id="r"), MOVE("r", 2 * Z, 0, on="Go across", dur=0.8), MOVE("r", 0, -5 * Z, on="then up the side", dur=1)),
       S("2 across and 5 up: that's the café, at 2, 5!", PIN("☕", 2, 5, on="the café"), T("café **(2, 5)**", x=640, y=260, on="the café"))),
    SC("idea", "Compass directions",
       S("There are four compass directions. North is up. East is right. South is down. West is left.", *COMPASS(x=780, y=150, on="four compass"), RING(x=765, y=140, w=50, h=50, on="North is", color=BLUE, out=1), RING(x=835, y=210, w=50, h=50, on="East is", color=BLUE, out=1), RING(x=765, y=280, w=50, h=50, on="South is", color=BLUE, out=1), RING(x=695, y=210, w=50, h=50, on="West is", color=BLUE, out=1)),
       S("Moving without turning is called a translation. From the café to the playground is 4 east, and 4 south.", *AXES(at=0.1), PIN("☕", 2, 5, at=0.1, id="c"), PIN("🛝", 6, 1, at=0.1), T("**translation**", x=620, y=430, on="translation"), MOVE("c", 4 * Z, 0, on="4 east", dur=0.8), MOVE("c", 0, 4 * Z, on="4 south", dur=0.8), T("4 **east**, 4 **south**", x=620, y=490, on="4 east")),
       S("Your turn. On a map with north at the top, which direction is right? Pause the video and choose.", pause="18.1-k2", do=[PAUSE("On a map (north at the top), right is…")]),
       S("East!", B("East", x=860, y=330, color=GREEN))),
    SC("ido", "Watch me: a translation",
       S("Watch me move the point 3, 2. It moves 2 east and 3 north.", *AXES(at=0.1), PIN("⭐", 3, 2, on="the point", id="s"), T("(3, 2)", x=640, y=180, on="the point")),
       S("East is across, so 3 plus 2 is 5. North is up, so 2 plus 3 is 5. It lands on 5, 5.", MOVE("s", 2 * Z, 0, on="East is across", dur=0.8), MATH("3 + 2 = 5", x=640, y=260, on="3 plus 2"), MOVE("s", 0, -3 * Z, on="North is up", dur=0.8), MATH("2 + 3 = 5", x=640, y=330, on="2 plus 3"), B("(5, 5)", x=640, y=410, color=GREEN, on="lands on"))),
    SC("wedo", "Together: which way?",
       S("Let's do one together. A point goes from 6, 4 to 2, 4. Up stays the same. Across goes from 6 down to 2. So which way, and how far? Think with me.", *AXES(at=0.1), PIN("🔵", 6, 4, on="6, 4", id="b"), MOVE("b", -4 * Z, 0, on="from 6 down", dur=1), wait=4),
       S("4 west!", B("4 west", x=640, y=180, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. The point 3, 2 moves 2 east and 3 north. Where does it land? Pause the video and answer.", pause="18.1-k3", do=[PAUSE("(3, 2) moves 2 east and 3 north. Where does it land?")]),
       S("5, 5.", B("(5, 5)", x=80, y=190, color=GREEN)),
       S("One more. The point 1, 3 moves 3 east. Where does it land? Pause here if you need more time.", MATH("(1, 3) → 3 east → ?", x=80, y=280, id="q", on="1, 3"), wait=10),
       S("4, 3! Only the across number changes.", TICK("q"), B("(4, 3)", x=80, y=360, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko wanted to plot the point 2 across and 5 up. He wrote 5, 2. Can you spot the mistake?", T("2 across, 5 up", x=80, y=190, on="2 across"), MATH("(5, 2)", x=80, y=260, id="bad", on="5, 2"), wait=4),
       S("He wrote up before across! Across always comes first: 2, 5.", CROSS("bad", on="up before"), B("(2, 5)", x=320, y=252, color=GREEN, on="2, 5")),
       S("Remember: along the corridor, then up the stairs.", EMO("🚶", 80, 360, 60, on="corridor", id="w"), MOVE("w", 200, 0, on="corridor", dur=0.8), EMO("🪜", 320, 330, 60, on="stairs"), T("along, then **up**", x=420, y=360, color=RED, on="along")),
       S("Quick check. Which point is 2 across and 5 up? Pause the video and choose.", pause="18.1-k4", do=[PAUSE("Quick check: 2 across, 5 up?")]),
       S("2, 5!", B("(2, 5)", x=700, y=250, color=GREEN))),
    SC("life", "In real life",
       S("Maps, treasure hunts, board games and robots all use coordinates and directions.", EMO("🗺️", 100, 190, 70, on="Maps"), EMO("💰", 220, 190, 70, on="treasure"), EMO("🎲", 340, 190, 70, on="board games"), EMO("🤖", 460, 190, 70, on="robots")),
       S("A robot might hear: go 3 east, then 2 north!", T("**3 east**, then **2 north**", x=100, y=320, on="3 east"))),
    SC("story", "Back to the park",
       S("So from the café, we walk 4 east and 4 south to reach the playground.", *AXES(at=0.1), PIN("☕", 2, 5, at=0.1, id="c"), PIN("🛝", 6, 1, at=0.1), MOVE("c", 4 * Z, 0, on="4 east", dur=0.8), MOVE("c", 0, 4 * Z, on="4 south", dur=0.8), B("East and south", x=640, y=200, color=GREEN, on="4 east")),
       S("Time to play!", EMO("🎉", 700, 320, 60, id="p"), MOVE("p", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. Coordinates are across, then up.", T("**(across, up)**", x=80, y=180)),
       S("North is up, east is right, south is down, and west is left.", T("**N** up · **E** right · **S** down · **W** left", x=80, y=250)),
       S("A translation slides a shape, with no turning.", T("**Translation**: slide, no turning.", x=80, y=320))),
]

ML, MZ = 380, 50                     # vertical mirror line x, cell size
L_LEFT = [[0, 0], [1, 0], [0, 1], [0, 2]]
L_RIGHT = [[5, 0], [4, 0], [5, 1], [5, 2]]
VIDEOS["18.2"] = [
    SC("story", "Mirror pictures",
       S("Hold a picture of a shape against a mirror. The reflection looks flipped!", EMO("🪞", 100, 190, 80, on="mirror"), EMO("👉", 260, 200, 60, on="picture"), EMO("👈", 380, 200, 60, on="flipped")),
       S("How far behind the mirror does each corner seem to be? The same distance, or twice as far? Pause the video and choose.", pause="18.2-k1", do=[PAUSE("The reflection is… the same distance behind, or twice as far?")])),
    SC("recall", "Symmetry",
       S("Let's remember. A line of symmetry splits a shape into two matching halves.", POLY("h", [(0, 0), (2, 0), (2, 2), (0, 2)], x=120, y=190, fill="#9EC1F2", on="line of symmetry"), dict(a="line", x1=180, y1=170, x2=180, y2=330, color=RED, on="splits")),
       S("Quick question. How many lines of symmetry does a square have?", T("Lines of symmetry in a square?", x=320, y=230, id="q", on="How many"), wait=4),
       S("4!", TICK("q"), B("4", x=320, y=290, color=GREEN), dict(a="line", x1=110, y1=250, x2=250, y2=250, color=RED, at=0.1), dict(a="line", x1=110, y1=180, x2=250, y2=320, color=RED, at=0.2), dict(a="line", x1=250, y1=180, x2=110, y2=320, color=RED, at=0.3))),
    SC("idea", "Reflection",
       S("A reflection flips a shape over a mirror line.", CELLS(6, 3, 130, 220, MZ, L_LEFT, color="#F9C74F", on="a shape"), dict(a="line", x1=280, y1=200, x2=280, y2=390, color=RED, solid=True, on="mirror line")),
       S("Each point of the image is the same distance from the mirror line, on the other side.", CELLS(6, 3, 130, 220, MZ, L_RIGHT, color="#9EC1F2", on="the image"), T("same distance ← | → same distance", x=110, y=410, on="same distance")),
       S("The L-shape on the left is reflected to make the shape on the right. It's flipped!", RING(x=125, y=215, w=110, h=160, on="on the left", color=BLUE, out=2), RING(x=325, y=215, w=110, h=160, on="on the right", color=GREEN, out=2), T("**flipped**", x=640, y=240, on="flipped")),
       S("Your turn. Is the reflected shape the same size? Pause the video and choose.", pause="18.2-k2", do=[PAUSE("Is the reflected shape the same size? Yes or no?")]),
       S("Yes! Same size, but flipped.", B("Yes", x=640, y=300, color=GREEN))),
    SC("idea", "Horizontal mirror lines",
       S("The mirror line can be horizontal too. Squares above the line move the same distance below it.", CELLS(4, 1, 200, 200, MZ, [[0, 0], [1, 0], [2, 0]], color="#F9C74F", on="horizontal"), dict(a="line", x1=180, y1=300, x2=420, y2=300, color=RED, solid=True, on="horizontal"), CELLS(4, 1, 200, 350, MZ, [[0, 0], [1, 0], [2, 0]], color="#9EC1F2", on="below it")),
       S("The image is the same size, but it faces the opposite way.", T("same size, **opposite way**", x=520, y=290, on="opposite way"))),
    SC("ido", "Watch me: corner by corner",
       S("Watch me reflect one corner at a time. This corner is 3 squares left of the mirror line.", dict(a="line", x1=ML, y1=170, x2=ML, y2=450, color=RED, solid=True, at=0.1), EMO("🔴", ML - 3 * MZ - 15, 290, 30, on="This corner"), T("3", x=ML - 85, y=250, on="3 squares")),
       S("I count 3 squares on the other side. 1, 2, 3. The image goes there.", EMO("🔵", ML - 15, 290, 30, id="m"), MOVE("m", 3 * MZ, 0, on="1, 2, 3", dur=1), T("3", x=ML + 60, y=250, on="1, 2, 3")),
       S("A corner on the mirror line stays on the line. Its distance is 0.", EMO("🟢", ML - 15, 380, 30, on="on the mirror line"), T("distance **0**: stays", x=ML + 40, y=380, on="distance is 0"))),
    SC("wedo", "Together: below the line",
       S("Let's do one together. A point is 4 squares below a horizontal mirror line. Where is its image? Think with me.", dict(a="line", x1=150, y1=330, x2=650, y2=330, color=RED, solid=True, on="mirror line"), EMO("🔴", 380, 330 + 4 * 35 - 15, 30, on="4 squares below"), T("4 below", x=420, y=390, on="4 squares"), wait=4),
       S("4 squares above!", EMO("🔵", 380, 330 - 4 * 35 - 15, 30, at=0.1), T("**4 above**", x=420, y=230, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. A corner is on the mirror line. What happens to it? Pause the video and choose.", pause="18.2-k3", do=[PAUSE("A corner on the mirror line…")]),
       S("It stays on the line.", B("stays on the line", x=80, y=190, color=GREEN)),
       S("One more. A corner is 3 squares left of a vertical mirror line. How far right is its image? Pause here if you need more time.", dict(a="line", x1=ML, y1=270, x2=ML, y2=450, color=RED, solid=True, on="vertical"), EMO("🔴", ML - 3 * MZ - 15, 350, 30, on="3 squares left"), T("?", x=ML + 3 * MZ - 5, y=345, id="q", on="How far right"), wait=10),
       S("3 squares right!", TICK("q"), EMO("🔵", ML + 3 * MZ - 15, 350, 30, at=0.1), B("3", x=ML + 3 * MZ - 10, y=390, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko reflected an arrow pointing right in a vertical mirror line. His image still points right. Can you spot the mistake?", EMO("➡️", 160, 260, 70, on="arrow pointing"), dict(a="line", x1=ML, y1=200, x2=ML, y2=400, color=RED, solid=True, on="mirror line"), EMO("➡️", 480, 260, 70, id="bad", on="still points"), wait=4),
       S("Kiko slid the arrow instead of flipping it! The reflection must point left.", CROSS("bad", on="slid"), EMO("⬅️", 480, 360, 70, on="point left")),
       S("Remember: measure each point's distance to the line.", T("Measure each point's **distance** to the line.", x=80, y=470, color=RED)),
       S("Quick check. An arrow pointing right is reflected in a vertical line. Which way does it point? Pause the video and choose.", pause="18.2-k4", do=[PAUSE("Quick check: an arrow pointing right, reflected in a vertical line, points…")]),
       S("Left!", B("Left", x=640, y=360, color=GREEN))),
    SC("life", "In real life",
       S("Lakes reflect mountains, upside down.", EMO("🏔️", 100, 180, 70, on="mountains"), T("lake = **mirror line**", x=220, y=200, on="Lakes")),
       S("And the word ambulance is printed backwards, so drivers can read it in their mirror!", EMO("🚑", 100, 310, 70, on="ambulance"), T("printed **backwards**", x=220, y=330, on="backwards"))),
    SC("story", "Back to the mirror",
       S("So each corner seems to be the same distance behind the mirror!", EMO("🪞", 100, 190, 80, at=0.1), B("same distance", x=240, y=200, color=GREEN, on="same distance")),
       S("Mirror, mirror!", EMO("✨", 700, 240, 60, id="s"), MOVE("s", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. Each image point is the same distance from the mirror line, on the other side.", T("**Same distance**, other side.", x=80, y=180)),
       S("Reflect one corner at a time.", T("Reflect **corner by corner**.", x=80, y=250)),
       S("The image is flipped.", T("The image is **flipped**.", x=80, y=320))),
]
