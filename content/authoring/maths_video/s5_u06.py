# -*- coding: utf-8 -*-
"""Stage 5 · Unit 6 lesson videos (Camday's own script, spoken by Zib). Helpers and layout rules: prim.py.
NET draws 6 squares as CELLS; BOX draws a cuboid from 12 solid edges; PRISM a triangular prism from 9."""
from maths_video.prim import *

INK = "#1F2A44"
L = lambda x1, y1, x2, y2, **k: dict(a="line", x1=x1, y1=y1, x2=x2, y2=y2, color=INK, solid=True, **k)
def BOX(x, y, w, h, d=50, **k):
    f = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    b = [(px + d, py - d) for px, py in f]
    return [L(*f[i], *f[(i + 1) % 4], **k) for i in range(4)] + [L(*b[i], *b[(i + 1) % 4], **k) for i in range(4)] + [L(*f[i], *b[i], **k) for i in range(4)]
def PRISM(x, y, w=150, h=110, d=150, **k):   # triangle front (base w, height h), slid back by (d, -d/3)
    f = [(x, y + h), (x + w, y + h), (x + w / 2, y)]
    b = [(px + d, py - d / 3) for px, py in f]
    return [L(*f[i], *f[(i + 1) % 3], **k) for i in range(3)] + [L(*b[i], *b[(i + 1) % 3], **k) for i in range(3)] + [L(*f[i], *b[i], **k) for i in range(3)]
NET = lambda cells, x, y, size=50, color="#9EC1F2", **k: CELLS(4, 4, x, y, size, cells, color=color, **k)
CROSS6 = [[1, 0], [0, 1], [1, 1], [2, 1], [3, 1], [1, 2]]
T6 = [[0, 1], [1, 1], [2, 1], [3, 1], [1, 0], [1, 2]]
BLOCK = [[0, 0], [1, 0], [2, 0], [0, 1], [1, 1], [2, 1]]
VIDEOS = {}

VIDEOS["6.1"] = [
    SC("story", "Dice factory",
       S("A toy factory makes paper dice. Each one is cut from a flat card of 6 squares, then folded up.", EMO("🎲", 100, 190, 70, on="paper dice"), NET(CROSS6, 260, 160, 45, on="flat card"), EMO("📦", 520, 200, 60, on="folded up")),
       S("Will any arrangement of 6 squares fold into a cube? Pause the video and choose.", pause="6.1-k1", do=[PAUSE("Will any 6 squares fold into a cube? Yes or no?")])),
    SC("recall", "Cubes",
       S("Let's remember. A cube has 6 square faces.", *BOX(100, 220, 120, 120, 50, on="A cube"), T("**6** square faces", x=360, y=230, on="6 square")),
       S("Quick question. How many edges does a cube have?", T("Edges of a cube?", x=360, y=310, id="q", on="How many edges"), wait=4),
       S("12!", TICK("q"), B("12", x=680, y=302, color=GREEN))),
    SC("idea", "Nets of a cube",
       S("A net of a cube is a flat shape of 6 squares. It folds into a cube with no gaps, and no overlaps.", T("**net** = 6 squares that fold into a cube", x=80, y=170, on="A net"), NET(CROSS6, 100, 230, 55, on="6 squares")),
       S("This cross shape works! Fold up the four sides, and the last square is the lid.", RING(x=150, y=280, w=65, h=65, on="Fold up", color=BLUE, out=1.5), RING(x=150, y=225, w=65, h=65, on="the lid", color=GREEN, out=1.5), *BOX(560, 300, 120, 120, 50, on="This cross")),
       S("There are 11 different nets of a cube.", B("11 nets", x=760, y=330, color=GREEN, on="11 different")),
       S("Your turn. How many different cube nets are there? Pause the video and answer.", pause="6.1-k2", do=[PAUSE("How many different nets of a cube are there?")]),
       S("11!", B("11", x=760, y=430, color=GREEN))),
    SC("idea", "Testing a net",
       S("Some shapes don't work. A row of more than 4 squares overlaps itself. And a 2 by 3 block makes faces overlap.", CELLS(6, 1, 80, 200, 50, color="#F2B880", on="more than 4"), T("✗", x=400, y=205, color=RED, on="overlaps itself"), NET(BLOCK, 80, 300, 50, color="#F2B880", on="2 by 3"), T("✗", x=250, y=330, color=RED, on="faces overlap")),
       S("On a dice, opposite faces add to 7. In a net, opposite faces never touch.", NET(CROSS6, 560, 200, 55, at=0.1), T("1", x=640, y=215, on="opposite faces"), T("6", x=640, y=325, on="add to 7"), T("1 + 6 = **7**", x=560, y=430, on="add to 7"))),
    SC("ido", "Watch me: a T shape",
       S("Watch me test this net. 4 squares in a row, with one above and one below the second square.", NET(T6, 100, 200, 60, on="4 squares"), RING(x=95, y=255, w=250, h=70, on="in a row", color=BLUE, out=1.5), RING(x=155, y=195, w=70, h=190, on="one above", color=BLUE, out=1.5)),
       S("The row of 4 folds round to make the sides. The two extra squares make the top and bottom. So it's a net!", *BOX(560, 300, 120, 120, 50, on="folds round"), B("a net ✓", x=560, y=180, color=GREEN, on="So it's"))),
    SC("wedo", "Together: a 2 × 3 block",
       S("Let's test a 2 by 3 block of squares together. Fold up the sides. Do any faces overlap? Think with me.", NET(BLOCK, 100, 220, 60, on="2 by 3"), wait=4),
       S("Yes! Faces overlap. So it's not a net.", B("not a net", x=420, y=250, color=RED))),
    SC("youtry", "Your turn",
       S("Your turn. A 2 by 3 block of squares. Is it a net, or not a net? Pause the video and choose.", pause="6.1-k3", do=[PAUSE("A 2 × 3 block of squares is… a net, or not a net?")]),
       S("Not a net.", B("not a net", x=80, y=190, color=RED)),
       S("One more. Six squares in a straight row. Is it a net? Pause here if you need more time.", CELLS(6, 1, 80, 290, 50, color="#9EC1F2", on="straight row"), T("a net?", x=420, y=300, id="q", on="Is it"), wait=10),
       S("No! The squares overlap when you fold.", TICK("q"), B("not a net", x=420, y=370, color=RED))),
    SC("error", "Spot the mistake",
       S("Kiko said a 2 by 3 block is a net, because it has 6 squares. Can you spot the mistake?", NET(BLOCK, 100, 200, 55, on="2 by 3"), T("6 squares → a net", x=420, y=220, id="bad", on="has 6 squares"), wait=4),
       S("Kiko only counted the squares! You must test by folding. The faces overlap, so it's not a net.", CROSS("bad", on="only counted"), B("not a net", x=420, y=290, color=RED, on="not a net")),
       S("Remember: test a net by imagining the fold.", T("Test by **folding**.", x=80, y=420, color=RED)),
       S("Quick check. On a dice, opposite faces add to what? Pause the video and answer.", pause="6.1-k4", do=[PAUSE("Quick check: opposite faces on a dice add to?")]),
       S("7!", B("7", x=700, y=380, color=GREEN))),
    SC("life", "In real life",
       S("Boxes for cereal, gifts and pizza all start as flat nets.", EMO("🥣", 100, 190, 70, on="cereal"), EMO("🎁", 220, 190, 70, on="gifts"), EMO("🍕", 340, 190, 70, on="pizza")),
       S("They're folded up in the factory!", EMO("🏭", 100, 310, 70, on="factory"))),
    SC("story", "Back to the dice factory",
       S("So not every 6 squares work. Only 11 nets fold into a cube!", NET(CROSS6, 100, 190, 50, at=0.1), B("11 nets", x=420, y=220, color=GREEN, on="Only 11")),
       S("Roll the dice!", EMO("🎲", 700, 320, 60, id="d"), MOVE("d", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. A cube net has 6 squares.", T("A cube net has **6** squares.", x=80, y=170)),
       S("There are 11 different cube nets.", T("There are **11** cube nets.", x=80, y=230)),
       S("Test a net by imagining the fold.", T("Test by imagining the **fold**.", x=80, y=290)),
       S("Opposite faces never touch in the net.", T("Opposite faces **never touch**.", x=80, y=350))),
]

VIDEOS["6.2"] = [
    SC("story", "Mystery shape",
       S("A friend describes a hidden shape. It has 5 faces: 2 triangles, and 3 rectangles. It has 9 edges, and 6 vertices.", EMO("🎁", 100, 190, 70, on="hidden shape"), T("**5** faces: 2 ▲ + 3 ▭", x=240, y=190, on="5 faces"), T("**9** edges · **6** vertices", x=240, y=250, on="9 edges")),
       S("What is it? Pause the video and choose.", pause="6.2-k1", do=[PAUSE("The mystery shape: a triangular prism, or a square pyramid?")])),
    SC("recall", "3D shape names",
       S("Let's remember the names: cube, cuboid, sphere, cylinder, cone, pyramid and prism.", T("cube · cuboid · sphere · cylinder · cone · pyramid · prism", x=80, y=190, on="cube, cuboid")),
       S("Quick question. A tin of soup is shaped like a what?", EMO("🥫", 80, 270, 70, id="q", on="tin of soup"), wait=4),
       S("A cylinder!", TICK("q"), B("cylinder", x=200, y=280, color=GREEN))),
    SC("idea", "Faces, edges and vertices",
       S("The mystery shape is a triangular prism. It has 5 faces, 9 edges, and 6 vertices.", *PRISM(100, 200, on="triangular prism"), T("triangular prism", x=100, y=340, on="triangular prism")),
       S("Here are some more. A cube has 6 faces, 12 edges and 8 vertices. A square-based pyramid has 5, 8 and 5. A triangular pyramid has 4, 6 and 4.", TABLE(["Shape", "Faces", "Edges", "Vertices"], [["cube / cuboid", "6", "12", "8"], ["triangular prism", "5", "9", "6"], ["square-based pyramid", "5", "8", "5"], ["triangular pyramid", "4", "6", "4"], ["cylinder", "3", "2", "0"]], "t", x=420, y=150, on="some more"), ROW("t", 0, on="A cube"), ROW("t", 1, on="some more"), ROW("t", 2, on="square-based"), ROW("t", 3, on="triangular pyramid"), ROW("t", 4, on="triangular pyramid")),
       S("Your turn. How many faces does a triangular pyramid have? Pause the video and answer.", pause="6.2-k2", do=[PAUSE("How many faces does a triangular pyramid have?")]),
       S("4!", B("4", x=100, y=430, color=GREEN))),
    SC("idea", "Drawing 3D shapes",
       S("We draw 3D shapes on isometric paper. Vertical edges stay vertical. The other edges slope at the same angle.", *BOX(120, 260, 140, 110, 60, on="isometric"), T("vertical edges: **vertical**", x=420, y=230, on="Vertical edges")),
       S("A prism has the same shape all along it. A pyramid narrows to a point, called the apex.", T("**prism**: same shape all along", x=420, y=310, on="A prism"), T("**pyramid**: narrows to an **apex**", x=420, y=370, on="A pyramid"), POLY("py", [(0, 3), (4, 3), (2, 0)], x=440, y=420, scale=35, fill="#F9C74F", on="apex"))),
    SC("ido", "Watch me: a pyramid",
       S("Watch me count a square-based pyramid. Faces: 1 square, and 4 triangles. That's 5.", POLY("p", [(0, 4), (4, 4), (2, 0)], x=100, y=170, scale=45, fill="#F9C74F", on="square-based"), T("faces: 1 ■ + 4 ▲ = **5**", x=420, y=200, on="Faces")),
       S("Edges: 4 round the base, and 4 up to the apex. That's 8. Vertices: 4 corners, plus the apex. That's 5.", T("edges: 4 + 4 = **8**", x=420, y=270, on="Edges"), T("vertices: 4 + 1 = **5**", x=420, y=340, on="Vertices"))),
    SC("wedo", "Together: a cuboid",
       S("Let's count a cuboid together. 6 faces. 12 edges. How many vertices, or corners? Think with me.", *BOX(100, 260, 180, 100, 60, on="a cuboid"), T("faces **6** · edges **12** · vertices ?", x=420, y=230, on="6 faces"), wait=4),
       S("8!", B("8", x=420, y=310, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. How many vertices does a square-based pyramid have? Pause the video and answer.", pause="6.2-k3", do=[PAUSE("Vertices of a square-based pyramid?")]),
       S("5.", B("5", x=80, y=190, color=GREEN)),
       S("One more. How many vertices does a triangular prism have? Pause here if you need more time.", *PRISM(80, 290, 120, 90, 130, on="triangular prism"), T("vertices?", x=420, y=330, id="q", on="How many vertices"), wait=10),
       S("6! 3 at the front, 3 at the back.", TICK("q"), B("6", x=640, y=322, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko counted the edges of a cube in a drawing. He only counted the ones he could see, and got 9. Can you spot the mistake?", *BOX(100, 260, 140, 140, 60, on="in a drawing"), T("9 edges", x=420, y=230, id="bad", on="got 9"), wait=4),
       S("There are hidden edges at the back! A cube has 12 edges.", CROSS("bad", on="hidden edges"), B("12", x=420, y=300, color=GREEN, on="12 edges")),
       S("Remember: imagine the back of the shape too.", T("Imagine the **back** too.", x=420, y=390, color=RED)),
       S("Quick check. How many edges does a cuboid have? Pause the video and answer.", pause="6.2-k4", do=[PAUSE("Quick check: edges of a cuboid?")]),
       S("12!", B("12", x=720, y=300, color=GREEN))),
    SC("life", "In real life",
       S("Tents, chocolate bars and roofs can be triangular prisms.", EMO("⛺", 100, 190, 70, on="Tents"), EMO("🍫", 220, 190, 70, on="chocolate"), EMO("🏠", 340, 190, 70, on="roofs")),
       S("And the pyramids in Egypt are square-based pyramids!", EMO("🏜️", 100, 310, 70, on="pyramids"), T("square-based **pyramid**", x=220, y=330, on="square-based"))),
    SC("story", "Back to the mystery shape",
       S("So 5 faces, 9 edges and 6 vertices make a triangular prism!", *PRISM(100, 220, at=0.1), B("triangular prism", x=460, y=300, color=GREEN, on="triangular prism")),
       S("Mystery solved!", EMO("🔍", 700, 340, 60, id="m"), MOVE("m", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. Count faces, edges and vertices.", T("Count **faces**, **edges**, **vertices**.", x=80, y=170)),
       S("A prism has the same shape all along.", T("**Prism**: same shape all along.", x=80, y=230)),
       S("A pyramid has a base, and triangles up to an apex.", T("**Pyramid**: base + triangles to an apex.", x=80, y=290)),
       S("Use isometric paper to draw them.", T("Draw on **isometric** paper.", x=80, y=350))),
]
