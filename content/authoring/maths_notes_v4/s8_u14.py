# -*- coding: utf-8 -*-
"""Stage 8 · Unit 14 Position and transformation – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
CO = lambda x, y, **k: dict({"kind": "coord", "x": x, "y": y}, **k)
P = lambda pts, l=None, c=None: dict({"pts": pts}, **({"l": l} if l else {}), **({"c": c} if c else {}))
BR = lambda a, b, deg, **k: dict({"kind": "bearing", "from": a, "to": b, "bearing": deg}, **k)


def pt(id, prompt, x, y, hint, reason, also=(), **kw):
    s = f"({x}, {y})"
    return short(id, prompt, [s, s.replace(" ", ""), f"{x},{y}", f"{x}, {y}", *also], hint, reason, **kw)


def bg(id, prompt, deg, hint, reason, **kw):
    return short(id, prompt + " Write three figures, e.g. 045.", [f"{deg:03d}", f"{deg:03d}°"], hint, reason, **kw)


# =====================================================================================================
# 14.1 Bearings
# =====================================================================================================
NOTES[(14, "14.1")] = L(
    H("Lost in the fog",
      "A boat leaves a harbour and sails on a bearing of **070°**. The coastguard sees it from a lighthouse that is due south of the harbour.",
      "Which way does the boat head? What bearing would take it straight back? Try it before you read on."),
    R("Compass directions",
      "North 0°, east 90°, south 180°, west 270° – measured clockwise from north.",
      qq=num("m8u14s1t01", "How many degrees clockwise from north to south-east?", 135, "", "135.")),
    I("What a bearing is",
      "A **bearing** is the direction of one point from another, measured **from north, clockwise**, and always written with **three figures**: 070°, 245°, 008°.",
      "'The bearing of B from A' means: stand at A, face north, turn clockwise until you face B.",
      fig=BR("A", "B", 70)),
    I("Back bearings",
      "The bearing of A from B differs by **180°**: if B is 070° from A, then A is 070° + 180° = **250°** from B.",
      "If the bearing is more than 180°, subtract 180° instead: 300° → 120°.",
      table=[["Bearing of B from A", "Bearing of A from B"], ["070°", "250°"], ["135°", "315°"], ["300°", "120°"]]),
    Y("Three figures",
      bg("m8u14s1t02", "B is due east of A. Bearing of B from A?", 90, "", "090.")),
    M("How do I find or use a bearing?",
      "Find the point you are measuring FROM and draw north there.",
      "Measure clockwise from north to the line joining the points.",
      "Write the answer with three figures.",
      "For the reverse direction, add or subtract 180°."),
    W("Reading a bearing",
      "In the diagram the angle clockwise from north at P to Q is 115°. Bearing of Q from P and of P from Q?",
      [("Q from P = 115°", ""), ("P from Q = 115° + 180° = 295°", "")],
      "115° and 295°",
      fig=BR("P", "Q", 115)),
    W("Using angles",
      "The angle from north anticlockwise to C at D is 40°. Bearing of C from D?",
      [("clockwise = 360° − 40° = 320°", "")],
      "320°"),
    W("Scale drawing",
      "A drone flies 5 km on a bearing of 060° (scale 1 cm : 1 km). How do you draw it?",
      [("mark the start and draw north", ""), ("measure 60° clockwise with a protractor", ""), ("draw a 5 cm line", "")],
      "a 5 cm line at 60° from north"),
    W("Small bearings",
      "Write the bearing for an angle of 8° clockwise from north.",
      [("three figures: 008°", "")],
      "008°"),
    Y("Back bearing",
      bg("m8u14s1t03", "Bearing of Y from X is 210°. Bearing of X from Y?", 30, "210 − 180.", "030.")),
    ER("Measured the wrong way",
       "The angle from north anticlockwise to T is 65°.",
       ["bearing = 065°"],
       0,
       "Bearings go CLOCKWISE: 360° − 65° = 295°.",
       [("bearing = 295°", "")],
       "Find the first wrong line.", id="m8u14s1t04"),
    X("Anticlockwise or two figures",
      "Always clockwise from north, and always three figures."),
    T("Real life",
      "Pilots, sailors and hikers navigate with bearings; runways are numbered by bearing (runway 07 points 070°)."),
    K("What to remember",
      "Bearings: from north, clockwise, three figures.",
      "'From A' means stand at A.",
      "Back bearing = bearing ± 180°.",
      "Use a protractor and a scale for drawings."),
    stops=[
        (0, mcq("m8u14s1k01", "Before you go on: a bearing of 070° points roughly …", [("east-north-east", True, ""), ("south-west", False, "")], "", "")),
        (4, bg("m8u14s1k02", "Bearing of due west?", 270, "Start at north and turn clockwise: east, south, west.", "Three quarter turns from north: 3 × 90 = 270.")),
        (9, bg("m8u14s1k03", "The bearing on the way out is 070°. What is the back bearing?", 250, "The way back differs by half a turn.", "70 + 180 = 250.")),
        (14, bg("m8u14s1k04", "Quick check: south-west as a bearing?", 225, "South is 180° and west is 270°.", "Halfway between 180 and 270: 225.")),
    ],
    practice={
        "req": [
            bg("m8u14s1r01", "Due south?", 180, "", "180.", obj="O1"),
            bg("m8u14s1r02", "North-east?", 45, "", "045.", obj="O1"),
            bg("m8u14s1r03", "North-west?", 315, "", "315.", obj="O1"),
            bg("m8u14s1r04", "Bearing 040°. Back bearing?", 220, "", "220.", obj="O1"),
            bg("m8u14s1r05", "Bearing 290°. Back bearing?", 110, "", "110.", obj="O1"),
            bg("m8u14s1r06", "Angle 25° anticlockwise from north. Bearing?", 335, "", "335.", obj="O1"),
            mcq("m8u14s1r07", "Which is written correctly?", [("064°", True, ""), ("64°", False, "Needs three figures.")], "", "", obj="O1"),
            bg("m8u14s1r08", "Angle 5° clockwise from north?", 5, "", "005.", obj="O1"),
        ],
        "prac": [
            bg("m8u14s1p01", "B is 150° from A. Bearing of A from B?", 330, "", "330.", obj="O1"),
            bg("m8u14s1p02", "Facing 080°, a ship turns 120° clockwise. New bearing?", 200, "", "200.", obj="O1"),
            bg("m8u14s1p03", "Facing 030°, a plane turns 90° anticlockwise. New bearing?", 300, "", "300.", obj="O1"),
            num("m8u14s1p04", "Scale 1 cm : 2 km. A 7.5 km journey is how long on the map (cm)?", 3.75, "", "3.75.", obj="O1"),
            explain("m8u14s1p05", "Why do bearings of A from B and B from A always differ by 180°?", [("opposite directions / straight line", ["opposite|180|straight|parallel|reverse"])], 1, "The two directions point opposite ways along the same line, and north lines at A and B are parallel, so the angles differ by 180°.", "", obj="O1"),
            bg("m8u14s1p06", "C is due south of A; D is due east of C. Bearing of C from D?", 270, "", "270.", obj="O1"),
            mcq("m8u14s1p07", "Bearing of 180° means …", [("due south", True, ""), ("due west", False, "")], "", "", obj="O1"),
            bg("m8u14s1p08", "A hiker walks due east then turns to face back exactly towards the start. Bearing?", 270, "", "270.", obj="O1"),
        ],
        "adv": [
            bg("m8u14s1a01", "* Advanced. A is 040° from B, C is 130° from B. B to C is the same distance as B to A. Angle ABC is a right angle? Give the bearing of C from B again for checking.", 130, "", "130.", diff="H", obj="O1"),
            num("m8u14s1a02", "* Advanced. Bearing of Q from P is 065°, bearing of R from P is 140°. Angle QPR?", 75, "", "75.", diff="H", obj="O1"),
            explain("m8u14s1a03", "* Advanced. A ship sails 4 km due north then 3 km due east. Explain how to find the straight-line bearing back to the start using a scale drawing.", [("draw to scale", ["scale|draw|ruler"]), ("measure clockwise from north at the end", ["protractor|measure|north|clockwise"])], 2, "Draw 4 cm north then 3 cm east, join the end to the start, draw north at the end and measure clockwise (about 217°).", "", diff="VH", obj="O1"),
        ],
        "more": [
            bg("m8u14s1m01", "Due east?", 90, "", "090.", obj="O1"),
            bg("m8u14s1m02", "South-east?", 135, "", "135.", obj="O1"),
            bg("m8u14s1m03", "Back bearing of 100°?", 280, "", "280.", obj="O1"),
            bg("m8u14s1m04", "Back bearing of 350°?", 170, "", "170.", obj="O1"),
            bg("m8u14s1m05", "Angle 70° anticlockwise from north?", 290, "", "290.", obj="O1"),
            bg("m8u14s1m06", "Angle 12° clockwise from north?", 12, "", "012.", obj="O1"),
        ],
    },
)
NOTES[(14, "14.1")]["practice"]["adv"][0] = num("m8u14s1a01", "* Advanced. From a lighthouse, ship A is on a bearing of 035° and ship B on 290°. What is the angle between the two directions (the smaller one)?", 105, "360 − 290 + 35.", "105.", diff="H", obj="O1")

# =====================================================================================================
# 14.2 The midpoint of a line segment
# =====================================================================================================
NOTES[(14, "14.2")] = L(
    H("Meeting halfway",
      "Two friends live at **(2, 7)** and **(10, 3)** on a town grid. They want to meet at the point exactly halfway between their homes.",
      "Where should they meet? Try it before you read on."),
    R("Coordinates",
      "(x, y): across first, then up.",
      qq=num("m8u14s2t01", "What number is halfway between 2 and 10?", 6, "", "6.")),
    I("The midpoint",
      "The **midpoint** of a line segment is halfway along it. Its x-coordinate is halfway between the x-coordinates; its y-coordinate is halfway between the y-coordinates.",
      "Midpoint of (x₁, y₁) and (x₂, y₂) = **((x₁ + x₂)/2, (y₁ + y₂)/2)**: the mean of the xs and the mean of the ys.",
      "For the friends: ((2 + 10)/2, (7 + 3)/2) = **(6, 5)**.",
      fig=CO([0, 11], [0, 8], points=[{"x": 2, "y": 7, "l": "A"}, {"x": 10, "y": 3, "l": "B"}, {"x": 6, "y": 5, "l": "M"}], segs=[[2, 7, 10, 3]])),
    I("Negative numbers and finding an end",
      "With negatives, add carefully: midpoint of (−4, 1) and (2, −5) is (−1, −2).",
      "If you know the midpoint M and one end A, the other end is the same step again: B = M + (M − A)."),
    Y("Midpoint",
      pt("m8u14s2t02", "Midpoint of (1, 4) and (7, 10)?", 4, 7, "", "(4, 7).")),
    M("How do I find a midpoint?",
      "Add the two x-coordinates and halve.",
      "Add the two y-coordinates and halve.",
      "Write the point (x, y).",
      "To find a missing end, step from the known end to the midpoint, then repeat."),
    W("Negatives",
      "Midpoint of (−3, 6) and (5, −2).",
      [("x: (−3 + 5)/2 = 1", ""), ("y: (6 + −2)/2 = 2", "")],
      "(1, 2)"),
    W("Halves",
      "Midpoint of (0, 3) and (5, 8).",
      [("x: 5/2 = 2.5", ""), ("y: 11/2 = 5.5", "")],
      "(2.5, 5.5)"),
    W("Missing end",
      "M(4, 1) is the midpoint of AB with A(1, −3). Find B.",
      [("A → M: +3 across, +4 up", ""), ("B = (4 + 3, 1 + 4)", "")],
      "(7, 5)"),
    W("Diagonals",
      "A square has opposite corners (1, 1) and (5, 5). Where do the diagonals cross?",
      [("diagonals bisect each other: midpoint", ""), ("(3, 3)", "")],
      "(3, 3)"),
    Y("Negatives",
      pt("m8u14s2t03", "Midpoint of (−6, −2) and (2, 8)?", -2, 3, "", "(−2, 3).")),
    ER("Subtracting",
       "Midpoint of (2, 3) and (8, 9).",
       ["x: (8 − 2)/2 = 3", "y: (9 − 3)/2 = 3"],
       0,
       "ADD the coordinates, then halve: (5, 6).",
       [("x: (2 + 8)/2 = 5", ""), ("y: (3 + 9)/2 = 6", "")],
       "Find the first wrong line.", id="m8u14s2t04"),
    X("Halving the difference",
      "That gives half the length, not the midpoint position."),
    T("Real life",
      "Maps apps find meeting points, and engineers place supports at midpoints of beams."),
    K("What to remember",
      "Midpoint = (mean of xs, mean of ys).",
      "Take care with negatives.",
      "Missing end: repeat the step from end to midpoint.",
      "Diagonals of parallelograms meet at their midpoints."),
    stops=[
        (0, pt("m8u14s2k01", "Two friends live at (2, 7) and (10, 3). They want to meet exactly halfway between their homes. What are the coordinates of the meeting point?", 6, 5, "What is halfway between 2 and 10? And between 7 and 3?", "(2 + 10) ÷ 2 = 6 and (7 + 3) ÷ 2 = 5: (6, 5).", mis=[[["(5, 6)"], "Across comes first, then up."], [["(12, 10)"], "Those are the two sums. Halfway is half of each."]])),
        (4, pt("m8u14s2k02", "Midpoint of (0, 0) and (8, 6)?", 4, 3, "What is halfway between 0 and 8? And between 0 and 6?", "(0 + 8) ÷ 2 = 4 and (0 + 6) ÷ 2 = 3: (4, 3).")),
        (9, pt("m8u14s2k03", "M (2, 2) is the midpoint of the line segment AB. A is at (0, 0). Where is B?", 4, 4, "Go from A to M. Then take the same step again.", "From A to M is 2 across and 2 up. The same step from M goes to (4, 4).", mis=[[["(1, 1)"], "That is halfway between A and M. B is on the other side of M."]])),
        (14, pt("m8u14s2k04", "Quick check: midpoint of (−4, 0) and (4, 0)?", 0, 0, "What is halfway between −4 and 4?", "−4 + 4 = 0 and 0 + 0 = 0: (0, 0).", also=["origin", "the origin"])),
    ],
    practice={
        "req": [
            pt("m8u14s2r01", "Midpoint of (2, 2) and (6, 8)?", 4, 5, "", "", obj="O2"),
            pt("m8u14s2r02", "Midpoint of (3, 1) and (9, 5)?", 6, 3, "", "", obj="O2"),
            pt("m8u14s2r03", "Midpoint of (−2, 4) and (6, 0)?", 2, 2, "", "", obj="O2"),
            pt("m8u14s2r04", "Midpoint of (1, 2) and (4, 7)?", 2.5, 4.5, "", "", obj="O2"),
            pt("m8u14s2r05", "Midpoint of (−5, −3) and (−1, −7)?", -3, -5, "", "", obj="O2"),
            pt("m8u14s2r06", "M(3, 4), A(1, 1). B?", 5, 7, "", "", obj="O2"),
            pt("m8u14s2r07", "Midpoint of (0, −4) and (0, 10)?", 0, 3, "", "", obj="O2"),
            pt("m8u14s2r08", "Midpoint of (7, 7) and (7, 7)?", 7, 7, "", "", obj="O2"),
        ],
        "prac": [
            pt("m8u14s2p01", "M(−1, 2), A(3, 5). B?", -5, -1, "", "", obj="O2"),
            pt("m8u14s2p02", "Rectangle corners (−2, 1) and (6, 5) opposite. Centre?", 2, 3, "", "", obj="O2"),
            num("m8u14s2p03", "Midpoint of (a, 4) and (10, 8) is (7, 6). a?", 4, "", "4.", obj="O2"),
            explain("m8u14s2p04", "Explain why the midpoint's x-coordinate is the mean of the two x-coordinates.", [("halfway between / average", ["halfway|mean|average|middle|half"])], 1, "Halfway between two numbers is their mean, and the midpoint is halfway across and halfway up.", "", obj="O2"),
            pt("m8u14s2p05", "Midpoint of (−3.5, 2) and (1.5, −6)?", -1, -2, "", "", obj="O2"),
            mcq("m8u14s2p06", "Is (3, 4) the midpoint of (1, 2) and (5, 7)?", [("No – it is (3, 4.5)", True, ""), ("Yes", False, "")], "", "", obj="O2"),
            pt("m8u14s2p07", "A(2, 9), B(8, 1); M midpoint of AB; N midpoint of AM. N?", 3.5, 7, "M = (5, 5).", "", obj="O2"),
            pt("m8u14s2p08", "M(0, 0), B(−4, 6). A?", 4, -6, "", "", obj="O2"),
        ],
        "adv": [
            pt("m8u14s2a01", "* Advanced. Parallelogram ABCD: A(1, 1), B(5, 2), C(6, 6). Use midpoints of diagonals to find D.", 2, 5, "Midpoint AC = (3.5, 3.5) = midpoint BD.", "(2, 5).", diff="VH", obj="O2"),
            num("m8u14s2a02", "* Advanced. Midpoint of (2p, 5) and (6, 3q) is (p + 4, 7). Find q.", 3, "(5 + 3q)/2 = 7.", "3.", diff="H", obj="O2"),
            explain("m8u14s2a03", "* Advanced. Points divide a segment into four equal parts. How can you find them using midpoints only?", [("midpoint of whole", ["midpoint"]), ("then midpoints of each half", ["each half|halves|again|both halves"])], 2, "Find the midpoint M of AB, then the midpoints of AM and MB.", "", diff="H", obj="O2"),
        ],
        "more": [
            pt("m8u14s2m01", "Midpoint of (0, 2) and (4, 6)?", 2, 4, "", "", obj="O2"),
            pt("m8u14s2m02", "Midpoint of (5, 1) and (9, 3)?", 7, 2, "", "", obj="O2"),
            pt("m8u14s2m03", "Midpoint of (−4, 2) and (2, −2)?", -1, 0, "", "", obj="O2"),
            pt("m8u14s2m04", "Midpoint of (1, 1) and (2, 4)?", 1.5, 2.5, "", "", obj="O2"),
            pt("m8u14s2m05", "M(1, 0), A(0, 0). B?", 2, 0, "", "", obj="O2"),
            pt("m8u14s2m06", "Midpoint of (−6, −6) and (6, 6)?", 0, 0, "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 14.3 Translating 2D shapes
# =====================================================================================================
TRI = [[1, 1], [4, 1], [1, 3]]
NOTES[(14, "14.3")] = L(
    H("Sliding furniture",
      "In a room-planning app, a sofa is dragged **5 squares right and 2 squares down**. The app records the move as a pair of numbers stacked in brackets.",
      "How would you write that move? Does the sofa change shape or size? Think about it before you read on."),
    R("Translations",
      "A translation slides a shape; it does not turn or flip.",
      qq=pt("m8u14s3t01", "Move (2, 3) 4 right and 1 up.", 6, 4, "", "(6, 4).")),
    I("Column vectors",
      "A translation is described with a **column vector**: top number = move right (+) or left (−); bottom number = move up (+) or down (−).",
      "The sofa move is the vector (5 over −2). The **image** is **congruent** to the **object** – same shape, same size, same way round.",
      fig=CO([-1, 9], [-3, 4], polys=[P(TRI, "A"), P([[x + 4, y - 3] for x, y in TRI], "B")])),
    I("Describing and reversing",
      "To describe a translation, pick one vertex and count across, then up/down, to its image vertex: A → B above is (4 over −3).",
      "The reverse translation has both signs changed: B → A is (−4 over 3)."),
    Y("Write a vector",
      mcq("m8u14s3t02", "3 left and 5 up as a column vector?", [("(−3 over 5)", True, ""), ("(5 over −3)", False, "Top is across.")], "", "")),
    M("How do I translate a shape by a vector?",
      "Read the top number: move each vertex that many right (+) or left (−).",
      "Read the bottom number: move up (+) or down (−).",
      "Plot the image vertices and join them.",
      "To describe a translation, count from one vertex to its image."),
    W("Translate",
      "Triangle (1, 1), (4, 1), (1, 3) by (−2 over 3).",
      [("add −2 to x, +3 to y", ""), ("(−1, 4), (2, 4), (−1, 6)", "")],
      "(−1, 4), (2, 4), (−1, 6)"),
    W("Describe",
      "A vertex moves from (3, −1) to (−2, 4). Vector?",
      [("x: −2 − 3 = −5", ""), ("y: 4 − (−1) = 5", "")],
      "(−5 over 5)"),
    W("Two translations",
      "Translate by (3 over 1), then by (−1 over 4). Single vector?",
      [("add tops: 2", ""), ("add bottoms: 5", "")],
      "(2 over 5)"),
    W("Reverse",
      "Shape P → Q by (6 over −2). Vector from Q to P?",
      [("change both signs", "")],
      "(−6 over 2)"),
    Y("Image of a point",
      pt("m8u14s3t03", "(−1, 5) translated by (4 over −7)?", 3, -2, "", "(3, −2).")),
    ER("Top and bottom swapped",
       "Translate (2, 2) by (1 over 4).",
       ["4 right, 1 up → (6, 3)"],
       0,
       "The top number is across: 1 right, 4 up → (3, 6).",
       [("(2 + 1, 2 + 4) = (3, 6)", "")],
       "Find the first wrong line.", id="m8u14s3t04"),
    X("Mixing up top and bottom",
      "Top = x (across), bottom = y (up/down) – same order as coordinates."),
    T("Real life",
      "Game sprites and app layouts move by vectors; animators chain translations."),
    K("What to remember",
      "Column vector: top across, bottom up/down.",
      "Translations keep shapes congruent and the same way round.",
      "Describe by counting from a vertex to its image.",
      "Reverse: change both signs."),
    stops=[
        (0, mcq("m8u14s3k01", "In a room planning app, a sofa is dragged 5 squares right and 2 squares down. The app records the move as two numbers, one above the other. How is that move written?", [("(5 over −2)", True, ""), ("(−2 over 5)", False, "The move across goes on top. The move up or down goes underneath.")], "Think of coordinates: the move across comes first.", "The top number is the move across: 5. The bottom number is the move up or down, and down is negative: −2.")),
        (4, mcq("m8u14s3k02", "A translated image is …", [("congruent", True, ""), ("larger", False, "")], "", "")),
        (9, pt("m8u14s3k03", "The point (0, 0) is translated by the vector (−3 over −4). Where is its image?", -3, -4, "The top number is for across, the bottom number for up or down.", "3 left and 4 down from (0, 0): (−3, −4).", mis=[[["(3, 4)"], "Both numbers are negative: left and down."], [["(-4, -3)"], "The top number is for across."]])),
        (14, mcq("m8u14s3k04", "Quick check: reverse of (2 over −5)?", [("(−2 over 5)", True, ""), ("(5 over −2)", False, "")], "", "")),
    ],
    practice={
        "req": [
            pt("m8u14s3r01", "(3, 4) by (2 over 1)?", 5, 5, "", "", obj="O3"),
            pt("m8u14s3r02", "(1, −2) by (−4 over 3)?", -3, 1, "", "", obj="O3"),
            pt("m8u14s3r03", "(−5, 0) by (5 over −5)?", 0, -5, "", "", obj="O3"),
            mcq("m8u14s3r04", "(2, 1) → (6, 0). Vector?", [("(4 over −1)", True, ""), ("(−1 over 4)", False, "")], "", "", obj="O3"),
            mcq("m8u14s3r05", "2 right, 0 up/down?", [("(2 over 0)", True, ""), ("(0 over 2)", False, "")], "", "", obj="O3"),
            mcq("m8u14s3r06", "Reverse of (−3 over −1)?", [("(3 over 1)", True, ""), ("(−3 over 1)", False, "")], "", "", obj="O3"),
            pt("m8u14s3r07", "(0, 3) by (−2 over −6)?", -2, -3, "", "", obj="O3"),
            mcq("m8u14s3r08", "Which changes in a translation?", [("position", True, ""), ("size", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            mcq("m8u14s3p01", "(−3, 2) → (1, −4). Vector?", [("(4 over −6)", True, ""), ("(−4 over 6)", False, "")], "", "", obj="O3"),
            mcq("m8u14s3p02", "(1 over 5) then (−4 over −2). Single vector?", [("(−3 over 3)", True, ""), ("(5 over 3)", False, "")], "", "", obj="O3"),
            pt("m8u14s3p03", "Image of (2, −3) is (−1, 1). Image of (5, 0) under the same translation?", 2, 4, "Vector (−3 over 4).", "", obj="O3"),
            explain("m8u14s3p04", "Explain why a translated shape is congruent to the original.", [("every point moves the same / no turn or size change", ["same|every point|not|size|shape|turn"])], 1, "Every point moves by the same vector, so lengths and angles do not change and the shape does not turn.", "", obj="O3"),
            pt("m8u14s3p05", "A point is translated by (3 over −2) to (0, 0). Original point?", -3, 2, "", "", obj="O3"),
            mcq("m8u14s3p06", "Which vector moves a shape furthest?", [("(6 over 8)", True, "10 units."), ("(7 over 1)", False, "About 7.1.")], "", "", obj="O3"),
            pt("m8u14s3p07", "(a, 2) by (3 over b) gives (1, −1). Find (a, b).", -2, -3, "", "", obj="O3"),
            mcq("m8u14s3p08", "A square translated by (0 over 4) moves …", [("4 up", True, ""), ("4 right", False, "")], "", "", obj="O3"),
        ],
        "adv": [
            num("m8u14s3a01", "* Advanced. Translation (k over 2k) moves (1, 1) to (4, 7). k?", 3, "", "3.", diff="H", obj="O3"),
            explain("m8u14s3a02", "* Advanced. Translating by (a over b) then (c over d) gives the same as (c over d) then (a over b). Explain why.", [("addition order doesn't matter", ["order|commutative|add|same total|a ?\\+ ?c"])], 1, "The total move is (a + c over b + d) either way, because addition can be done in any order.", "", diff="H", obj="O3"),
            pt("m8u14s3a03", "* Advanced. A rectangle has corners (1, 1), (5, 1), (5, 3), (1, 3). After a translation its centre is at (0, 0). Where is the image of (5, 3)?", 2, 1, "Centre (3, 2) → (0, 0): vector (−3 over −2).", "", diff="VH", obj="O3"),
        ],
        "more": [
            pt("m8u14s3m01", "(1, 1) by (2 over 2)?", 3, 3, "", "", obj="O3"),
            pt("m8u14s3m02", "(4, 4) by (−4 over 0)?", 0, 4, "", "", obj="O3"),
            pt("m8u14s3m03", "(2, −1) by (1 over 1)?", 3, 0, "", "", obj="O3"),
            mcq("m8u14s3m04", "(0, 0) → (3, −2)?", [("(3 over −2)", True, ""), ("(−2 over 3)", False, "")], "", "", obj="O3"),
            mcq("m8u14s3m05", "Reverse of (4 over 1)?", [("(−4 over −1)", True, ""), ("(1 over 4)", False, "")], "", "", obj="O3"),
            pt("m8u14s3m06", "(−2, −2) by (5 over 3)?", 3, 1, "", "", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 14.4 Reflecting shapes
# =====================================================================================================
NOTES[(14, "14.4")] = L(
    H("Lake reflections",
      "A photo shows a mountain reflected in a still lake. The water line is perfectly horizontal.",
      "If the peak is 3 units above the water, where is its reflection? Think about it before you read on."),
    R("Lines on a grid",
      "x = 3 is a vertical line; y = −1 is a horizontal line.",
      qq=mcq("m8u14s4t01", "The line y = 2 is …", [("horizontal", True, ""), ("vertical", False, "")], "", "")),
    I("Reflecting in a line",
      "Each point of the image is the **same distance** from the mirror line as the object point, on the **other side**, measured at right angles to the line.",
      "Reflect in **x = 2**: the point (5, 3) is 3 to the right, so its image is 3 to the left: (−1, 3).",
      fig=CO([-4, 6], [-1, 5], lines=[{"x": 2, "label": "x = 2"}], polys=[P([[3, 1], [5, 1], [3, 4]], "A"), P([[1, 1], [-1, 1], [1, 4]], "B")])),
    I("Diagonal mirror lines and identifying the line",
      "Reflecting in **y = x** swaps the coordinates: (4, 1) → (1, 4). Reflecting in **y = −x** swaps and changes both signs: (4, 1) → (−1, −4).",
      "To identify a mirror line, find the midpoints of object–image pairs: the mirror line passes through them all.",
      "A reflection keeps the shape congruent but **flips** it (the vertices go the other way round)."),
    Y("Vertical mirror",
      pt("m8u14s4t02", "Reflect (6, 2) in x = 4.", 2, 2, "2 right → 2 left.", "(2, 2).")),
    M("How do I reflect a shape in a given line?",
      "Draw the mirror line (x = a vertical, y = b horizontal, y = x diagonal).",
      "For each vertex, count the perpendicular distance to the line.",
      "Count the same distance on the other side and plot the image.",
      "Join the image vertices; check the shape has flipped."),
    W("Horizontal line",
      "Reflect (1, 5) and (3, −1) in y = 1.",
      [("(1, 5): 4 above → 4 below → (1, −3)", ""), ("(3, −1): 2 below → 2 above → (3, 3)", "")],
      "(1, −3) and (3, 3)"),
    W("y = x",
      "Reflect the triangle (2, 0), (4, 0), (4, 1) in y = x.",
      [("swap coordinates", ""), ("(0, 2), (0, 4), (1, 4)", "")],
      "(0, 2), (0, 4), (1, 4)"),
    W("Identify the line",
      "(2, 5) → (2, −1) and (4, 6) → (4, −2). Mirror line?",
      [("midpoints: (2, 2) and (4, 2)", ""), ("horizontal line through y = 2", "")],
      "y = 2"),
    W("Point on the line",
      "Reflect (−3, 4) in x = −3.",
      [("it is on the line", "it stays put")],
      "(−3, 4)"),
    Y("y = x",
      pt("m8u14s4t03", "Reflect (−2, 5) in y = x.", 5, -2, "", "(5, −2).")),
    ER("Counted from the axis",
       "Reflect (5, 1) in x = 3.",
       ["(5, 1) → (−5, 1)"],
       0,
       "That is the reflection in the y-axis. Count from x = 3: 2 right → 2 left → (1, 1).",
       [("distance from x = 3 is 2", ""), ("image (1, 1)", "")],
       "Find the first wrong line.", id="m8u14s4t04"),
    X("Using the axis instead of the mirror line",
      "Always measure from the given line."),
    T("Real life",
      "Designers mirror logos and buildings; symmetric layouts use reflections in lines like x = a."),
    K("What to remember",
      "Same perpendicular distance, other side.",
      "x = a vertical; y = b horizontal; y = x swaps coordinates.",
      "Find a mirror line from midpoints of object–image pairs.",
      "Reflections flip a shape but keep it congruent."),
    stops=[
        (0, mcq("m8u14s4k01", "A mountain is reflected in a still lake. Its peak is 3 units above the water. Where is the reflection of the peak?", [("3 units below the water", True, ""), ("6 units below", False, "6 units is the distance from the peak to its reflection. How far is the reflection from the water?")], "The water line is the mirror line.", "A reflection is the same distance from the mirror line, on the other side: 3 units below the water.")),
        (4, pt("m8u14s4k02", "Reflect (5, 3) in x = 2.", -1, 3, "How far is the point from the line x = 2? Go the same distance on the other side.", "It is 3 to the right of the line, so its image is 3 to the left: (−1, 3).")),
        (9, pt("m8u14s4k03", "Reflect (4, 1) in y = x.", 1, 4, "In this line (3, 1) becomes (1, 3).", "The coordinates change places: (1, 4).")),
        (14, pt("m8u14s4k04", "Quick check: reflect (0, 4) in y = 1.", 0, -2, "How far above the line y = 1 is the point?", "It is 3 above the line, so its image is 3 below: (0, −2).")),
    ],
    practice={
        "req": [
            pt("m8u14s4r01", "(3, 2) in x = 1?", -1, 2, "", "", obj="O4"),
            pt("m8u14s4r02", "(−2, 4) in x = 0?", 2, 4, "", "", obj="O4"),
            pt("m8u14s4r03", "(1, 6) in y = 3?", 1, 0, "", "", obj="O4"),
            pt("m8u14s4r04", "(4, −2) in y = −1?", 4, 0, "", "", obj="O4"),
            pt("m8u14s4r05", "(3, 7) in y = x?", 7, 3, "", "", obj="O4"),
            pt("m8u14s4r06", "(2, 5) in y = −x?", -5, -2, "", "", obj="O4"),
            mcq("m8u14s4r07", "(1, 3) → (5, 3). Mirror line?", [("x = 3", True, ""), ("y = 3", False, "")], "", "", obj="O4"),
            mcq("m8u14s4r08", "Reflection in y = 0 is reflection in …", [("the x-axis", True, ""), ("the y-axis", False, "")], "", "", obj="O4"),
        ],
        "prac": [
            pt("m8u14s4p01", "(−4, 2) in x = −1?", 2, 2, "", "", obj="O4"),
            pt("m8u14s4p02", "(0, −5) in y = 2?", 0, 9, "", "", obj="O4"),
            mcq("m8u14s4p03", "(2, 1) → (2, 7). Mirror line?", [("y = 4", True, ""), ("x = 4", False, "")], "", "", obj="O4"),
            mcq("m8u14s4p04", "(1, 4) → (4, 1) and (0, 3) → (3, 0). Mirror line?", [("y = x", True, ""), ("y = −x", False, "")], "", "", obj="O4"),
            explain("m8u14s4p05", "How can you tell an image is a reflection and not a translation?", [("flipped / order reversed", ["flip|mirror|reversed|other way|back to front|orientation"])], 1, "A reflection flips the shape, so the vertices go round the other way; a translation keeps it the same way round.", "", obj="O4"),
            pt("m8u14s4p06", "Reflect (3, 1) in x = 2, then reflect the image in y = 3.", 1, 5, "", "", obj="O4"),
            pt("m8u14s4p07", "Image of P in x = 5 is (8, −2). P?", 2, -2, "", "", obj="O4"),
            mcq("m8u14s4p08", "Which point does not move when reflected in y = x?", [("(3, 3)", True, ""), ("(3, 0)", False, "")], "", "", obj="O4"),
        ],
        "adv": [
            mcq("m8u14s4a01", "* Advanced. Reflecting in x = 1 then x = 4 is the same as …", [("translation (6 over 0)", True, "Twice the gap."), ("reflection in x = 5", False, "")], "", "", diff="VH", obj="O4"),
            pt("m8u14s4a02", "* Advanced. Reflect (−3, 1) in y = −x.", -1, 3, "", "", diff="H", obj="O4"),
            explain("m8u14s4a03", "* Advanced. A point (a, b) is reflected in y = x. Explain why the image is (b, a).", [("swap / symmetric about y = x", ["swap|change places|symmetric|b, ?a|switch"])], 1, "The line y = x is the set of points with equal coordinates; reflecting across it swaps the distances across and up, so (a, b) becomes (b, a).", "", diff="H", obj="O4"),
        ],
        "more": [
            pt("m8u14s4m01", "(2, 2) in x = 0?", -2, 2, "", "", obj="O4"),
            pt("m8u14s4m02", "(2, 2) in y = 0?", 2, -2, "", "", obj="O4"),
            pt("m8u14s4m03", "(5, 1) in x = 3?", 1, 1, "", "", obj="O4"),
            pt("m8u14s4m04", "(1, 0) in y = 2?", 1, 4, "", "", obj="O4"),
            pt("m8u14s4m05", "(6, 2) in y = x?", 2, 6, "", "", obj="O4"),
            mcq("m8u14s4m06", "x = −2 is …", [("vertical", True, ""), ("horizontal", False, "")], "", "", obj="O4"),
        ],
    },
)

# =====================================================================================================
# 14.5 Rotating shapes
# =====================================================================================================
NOTES[(14, "14.5")] = L(
    H("A turning door",
      "A revolving door turns **90° clockwise** about its centre post every time someone pushes it.",
      "To describe a turn exactly, what three facts do you need? Think about it before you read on."),
    R("Turns",
      "A quarter turn = 90°, a half turn = 180°.",
      qq=mcq("m8u14s5t01", "A three-quarter turn clockwise equals …", [("a quarter turn anticlockwise", True, ""), ("a half turn", False, "")], "", "")),
    I("Describing a rotation",
      "A rotation needs **three facts**: the **angle**, the **direction** (clockwise or anticlockwise; 180° needs no direction) and the **centre of rotation** (a point).",
      "The image is congruent to the object. The centre is the only point that does not move.",
      fig=CO([-4, 4], [-4, 4], polys=[P([[0, 0], [3, 0], [0, 2]], "A"), P([[0, 0], [0, -3], [-2, 0]], "B")])),
    I("Rotating with tracing paper and with rules",
      "Use tracing paper: trace the shape, pin the centre, turn the paper, mark the new vertices.",
      "About the origin: 90° clockwise (x, y) → (y, −x); 90° anticlockwise (x, y) → (−y, x); 180° (x, y) → (−x, −y).",
      "About another centre: work with the position relative to the centre, rotate that, then add the centre back."),
    Y("180°",
      pt("m8u14s5t02", "Rotate (3, −2) through 180° about the origin.", -3, 2, "", "(−3, 2).")),
    M("How do I rotate or describe a rotation?",
      "Find the angle, the direction and the centre.",
      "Trace the shape and pin the centre (or use the coordinate rules).",
      "Turn through the angle in the given direction and plot the image.",
      "To describe one, find a point that stays fixed (the centre) and the angle turned."),
    W("90° clockwise about the origin",
      "Rotate (2, 5).",
      [("(x, y) → (y, −x)", ""), ("(5, −2)", "")],
      "(5, −2)"),
    W("Another centre",
      "Rotate (4, 3) 90° anticlockwise about (1, 1).",
      [("relative to the centre: (3, 2)", ""), ("rotate: (−2, 3)", "(x, y) → (−y, x)"), ("add the centre: (−1, 4)", "")],
      "(−1, 4)"),
    W("Describe",
      "Triangle A (0,0), (3,0), (0,2) maps to B (0,0), (0,−3), (−2,0). Describe the rotation.",
      [("(0, 0) stays fixed → centre (0, 0)", ""), ("(3, 0) → (0, −3): a quarter turn clockwise", "")],
      "90° clockwise about (0, 0)"),
    W("Equivalent turns",
      "Describe 270° anticlockwise another way.",
      [("360 − 270 = 90", "")],
      "90° clockwise"),
    Y("Anticlockwise",
      pt("m8u14s5t03", "Rotate (1, 4) 90° anticlockwise about the origin.", -4, 1, "(−y, x).", "(−4, 1).")),
    ER("Missing information",
       "Describe the transformation A → B (a quarter turn).",
       ["rotation of 90°"],
       0,
       "A rotation needs the direction AND the centre: '90° clockwise about (0, 0)'.",
       [("rotation 90° clockwise about (0, 0)", "")],
       "Find the first wrong line.", id="m8u14s5t04"),
    X("Leaving out the centre or direction",
      "Angle + direction + centre, every time."),
    T("Real life",
      "Wind turbines, clock hands and phone screens (portrait → landscape) rotate about a centre."),
    K("What to remember",
      "Angle, direction, centre.",
      "Rotations keep shapes congruent.",
      "Origin rules: 90° cw (y, −x); 90° acw (−y, x); 180° (−x, −y).",
      "For other centres, work relative to the centre."),
    stops=[
        (0, mcq("m8u14s5k01", "Before you go on: three facts are …", [("angle, direction, centre", True, ""), ("length, width, height", False, "")], "", "")),
        (4, mcq("m8u14s5k02", "The only fixed point in a rotation is …", [("the centre", True, ""), ("the top vertex", False, "")], "", "")),
        (9, pt("m8u14s5k03", "Rotate (2, 5) 90° clockwise about (0, 0).", 5, -2, "Use the rule: (x, y) goes to (y, −x).", "y is 5 and −x is −2: (5, −2).")),
        (14, pt("m8u14s5k04", "Quick check: rotate (4, 1) through 180° about (0, 0).", -4, -1, "After half a turn the point is just as far away, on the opposite side of (0, 0).", "A half turn changes both signs: (−4, −1).")),
    ],
    practice={
        "req": [
            pt("m8u14s5r01", "(3, 1) 90° cw about (0, 0)?", 1, -3, "", "", obj="O5"),
            pt("m8u14s5r02", "(3, 1) 90° acw about (0, 0)?", -1, 3, "", "", obj="O5"),
            pt("m8u14s5r03", "(−2, 4) 180° about (0, 0)?", 2, -4, "", "", obj="O5"),
            pt("m8u14s5r04", "(0, 5) 90° cw about (0, 0)?", 5, 0, "", "", obj="O5"),
            mcq("m8u14s5r05", "270° clockwise = ?", [("90° anticlockwise", True, ""), ("90° clockwise", False, "")], "", "", obj="O5"),
            mcq("m8u14s5r06", "Which rotation needs no direction?", [("180°", True, ""), ("90°", False, "")], "", "", obj="O5"),
            pt("m8u14s5r07", "(−3, −1) 90° acw about (0, 0)?", 1, -3, "", "", obj="O5"),
            mcq("m8u14s5r08", "Rotated shapes are …", [("congruent", True, ""), ("similar but bigger", False, "")], "", "", obj="O5"),
        ],
        "prac": [
            pt("m8u14s5p01", "(5, 2) 90° cw about (1, 1)?", 2, -3, "Relative (4, 1) → (1, −4).", "", obj="O5"),
            pt("m8u14s5p02", "(3, 3) 180° about (2, 1)?", 1, -1, "", "", obj="O5"),
            pt("m8u14s5p03", "(0, 4) 90° acw about (2, 2)?", 0, 0, "Relative (−2, 2) → (−2, −2).", "", obj="O5"),
            mcq("m8u14s5p04", "(4, 0) → (0, 4), centre (0, 0). Rotation?", [("90° anticlockwise", True, ""), ("90° clockwise", False, "")], "", "", obj="O5"),
            explain("m8u14s5p05", "How can you find the centre of a rotation by looking at an object and its image?", [("point that doesn't move / tracing paper / equal distance", ["fixed|stays|doesn't move|tracing|same distance|equidistant"])], 1, "Look for a point that stays fixed, or try tracing paper pinned at different points until the object turns onto the image.", "", obj="O5"),
            pt("m8u14s5p06", "Rotate (2, −3) 90° cw then another 90° cw about (0, 0).", -2, 3, "Same as 180°.", "", obj="O5"),
            mcq("m8u14s5p07", "(1, 2) → (−1, −2). Single rotation?", [("180° about (0, 0)", True, ""), ("90° about (0, 0)", False, "")], "", "", obj="O5"),
            pt("m8u14s5p08", "(6, 1) 90° acw about (3, 1)?", 3, 4, "", "", obj="O5"),
        ],
        "adv": [
            pt("m8u14s5a01", "* Advanced. Under a rotation 90° clockwise about C, (1, 5) → (3, 3) and (1, 3) → (1, 3). Centre C?", 1, 3, "Which point is fixed?", "", diff="VH", obj="O5"),
            explain("m8u14s5a02", "* Advanced. Is a 180° rotation about the origin the same as reflecting in the x-axis then the y-axis? Explain with a point.", [("yes", ["\\byes\\b|same"]), ("example (x,y)→(x,−y)→(−x,−y)", ["−x|-x|\\(-?\\d|\\(x"])], 2, "Yes: (x, y) → (x, −y) → (−x, −y), which is the 180° rule.", "", diff="H", obj="O5"),
            num("m8u14s5a03", "* Advanced. How many times must you rotate a shape by 72° to get back to the start?", 5, "", "5.", diff="H", obj="O5"),
        ],
        "more": [
            pt("m8u14s5m01", "(1, 0) 90° acw about (0, 0)?", 0, 1, "", "", obj="O5"),
            pt("m8u14s5m02", "(0, 2) 180° about (0, 0)?", 0, -2, "", "", obj="O5"),
            pt("m8u14s5m03", "(2, 2) 90° cw about (0, 0)?", 2, -2, "", "", obj="O5"),
            pt("m8u14s5m04", "(−1, 3) 180° about (0, 0)?", 1, -3, "", "", obj="O5"),
            mcq("m8u14s5m05", "90° anticlockwise = ? clockwise", [("270°", True, ""), ("90°", False, "")], "", "", obj="O5"),
            pt("m8u14s5m06", "(4, 2) 90° acw about (0, 0)?", -2, 4, "", "", obj="O5"),
        ],
    },
)

# =====================================================================================================
# 14.6 Enlarging shapes
# =====================================================================================================
NOTES[(14, "14.6")] = L(
    H("Projector",
      "A projector lamp shines a small slide onto a wall. The picture on the wall is **3 times** as wide as the slide, and every line in the picture points back to the lamp.",
      "Is the picture the same shape? Where is it positioned? Think about it before you read on."),
    R("Scale factor",
      "An enlargement with scale factor 2 doubles every length.",
      qq=num("m8u14s6t01", "A 4 cm side is enlarged by scale factor 3. New length (cm)?", 12, "", "12.")),
    I("Enlargement from a centre",
      "An **enlargement** changes the size but not the shape: all lengths × **scale factor**, all angles the same.",
      "The **centre of enlargement** fixes the position: the distance from the centre to each image vertex = scale factor × the distance to the object vertex.",
      fig=CO([0, 10], [0, 7], polys=[P([[1, 1], [3, 1], [3, 2], [1, 2]], "A"), P([[1, 1], [7, 1], [7, 4], [1, 4]], "B")], points=[{"x": 1, "y": 1, "l": "C"}])),
    I("Finding the centre and the scale factor",
      "Scale factor = image length ÷ object length.",
      "To find the centre, draw lines through pairs of corresponding vertices: they all meet at the centre (like light rays back to the lamp).",
      "With coordinates: image = centre + k × (point − centre)."),
    Y("Scale factor",
      num("m8u14s6t02", "Object side 2.5 cm, image side 10 cm. Scale factor?", 4, "", "4.")),
    M("How do I enlarge a shape from a centre?",
      "From the centre, count the steps across and up to a vertex.",
      "Multiply those steps by the scale factor.",
      "Count the new steps from the centre and plot the image vertex.",
      "Repeat for every vertex; check the image lengths are k times longer."),
    W("Centre the origin",
      "Enlarge the triangle (1, 1), (3, 1), (1, 2) by scale factor 3, centre (0, 0).",
      [("multiply each coordinate by 3", ""), ("(3, 3), (9, 3), (3, 6)", "")],
      "(3, 3), (9, 3), (3, 6)"),
    W("Another centre",
      "Enlarge (4, 3) by scale factor 2, centre (2, 1).",
      [("from the centre: 2 across, 2 up", ""), ("× 2: 4 across, 4 up", ""), ("image: (6, 5)", "")],
      "(6, 5)"),
    W("Find the scale factor and centre",
      "Rectangle A (1,1), (3,1), (3,2), (1,2) maps to B (1,1), (7,1), (7,4), (1,4).",
      [("widths 2 → 6: scale factor 3", ""), ("(1, 1) is fixed and lines through vertices meet there", "")],
      "scale factor 3, centre (1, 1)"),
    W("Perimeter",
      "A shape with perimeter 14 cm is enlarged by scale factor 4. New perimeter?",
      [("all lengths × 4", ""), ("14 × 4 = 56", "")],
      "56 cm"),
    Y("Centre the origin",
      pt("m8u14s6t03", "Enlarge (2, −1) by scale factor 4, centre (0, 0).", 8, -4, "", "(8, −4).")),
    ER("Added instead of multiplied",
       "Enlarge (3, 2) by scale factor 2, centre (1, 1).",
       ["steps from centre: 2 across, 1 up", "add 2: 4 across, 3 up → (5, 4)"],
       1,
       "MULTIPLY the steps by 2: 4 across, 2 up → (5, 3).",
       [("× 2: 4 across, 2 up", ""), ("image (5, 3)", "")],
       "Find the first wrong line.", id="m8u14s6t04"),
    X("Adding the scale factor",
      "Enlargement multiplies distances from the centre."),
    T("Real life",
      "Projectors, photocopiers (200%) and map zooms are enlargements with a centre."),
    K("What to remember",
      "Lengths × scale factor; angles unchanged.",
      "Distances from the centre × scale factor.",
      "Scale factor = image length ÷ object length.",
      "Lines through corresponding vertices meet at the centre."),
    stops=[
        (0, mcq("m8u14s6k01", "Before you go on: same shape?", [("Yes – only the size changes", True, ""), ("No", False, "")], "", "")),
        (4, mcq("m8u14s6k02", "In an enlargement, angles …", [("stay the same", True, ""), ("are multiplied", False, "")], "", "")),
        (9, pt("m8u14s6k03", "Enlarge (4, 3) by scale factor 2, centre (2, 1).", 6, 5, "How far across and up is the point from the centre? Double these steps.", "From (2, 1) it is 2 across and 2 up. Doubled: 4 across and 4 up, to (6, 5).")),
        (14, num("m8u14s6k04", "Quick check: side 3 cm, scale factor 5. Image side?", 15, "", "3 × 5 = 15 cm.")),
    ],
    practice={
        "req": [
            pt("m8u14s6r01", "(2, 3) by 2, centre (0, 0)?", 4, 6, "", "", obj="O6"),
            pt("m8u14s6r02", "(1, −2) by 3, centre (0, 0)?", 3, -6, "", "", obj="O6"),
            pt("m8u14s6r03", "(3, 3) by 2, centre (1, 1)?", 5, 5, "", "", obj="O6"),
            num("m8u14s6r04", "Object 3 cm, image 21 cm. Scale factor?", 7, "", "7.", obj="O6"),
            num("m8u14s6r05", "Perimeter 9 cm, scale factor 3. New perimeter?", 27, "", "27.", obj="O6"),
            mcq("m8u14s6r06", "A 40° angle after enlargement by 2?", [("40°", True, ""), ("80°", False, "")], "", "", obj="O6"),
            pt("m8u14s6r07", "(4, 1) by 3, centre (2, 1)?", 8, 1, "", "", obj="O6"),
            mcq("m8u14s6r08", "Scale factor 1 gives …", [("a congruent copy in the same place", True, ""), ("a bigger shape", False, "")], "", "", obj="O6"),
        ],
        "prac": [
            pt("m8u14s6p01", "(0, 4) by 2, centre (2, 2)?", -2, 6, "", "", obj="O6"),
            pt("m8u14s6p02", "(5, 0) by 3, centre (3, 1)?", 9, -2, "", "", obj="O6"),
            pt("m8u14s6p03", "Image of P by scale factor 2, centre (0, 0), is (6, −10). P?", 3, -5, "", "", obj="O6"),
            explain("m8u14s6p04", "Explain how to find the centre of an enlargement on a grid.", [("lines through corresponding vertices", ["line|join|ray"]), ("meet at the centre", ["meet|cross|intersect"])], 2, "Join each image vertex to its object vertex and extend; the lines meet at the centre.", "", obj="O6"),
            num("m8u14s6p05", "A 2 cm × 3 cm rectangle is enlarged by scale factor 3. New area (cm²)?", 54, "6 × 9.", "54.", obj="O6"),
            mcq("m8u14s6p06", "Area scale factor when lengths × 3?", [("9", True, ""), ("3", False, "")], "", "", obj="O6"),
            pt("m8u14s6p07", "(1, 2) → (3, 6) and (2, 2) → (6, 6). Centre?", 0, 0, "", "", obj="O6"),
            num("m8u14s6p08", "Using Question 7, scale factor?", 3, "", "3.", obj="O6"),
        ],
        "adv": [
            pt("m8u14s6a01", "* Advanced. (2, 2) → (5, 5) and (3, 2) → (7, 5). Find the centre.", -1, -1, "Scale factor 2 (gap 1 → 2), so image = 2P − C.", "C = 2(2, 2) − (5, 5) = (−1, −1).", diff="VH", obj="O6"),
            num("m8u14s6a02", "* Advanced. A triangle has area 6 cm². After enlargement its area is 54 cm². Scale factor?", 3, "Area × 9.", "3.", diff="VH", obj="O6"),
            explain("m8u14s6a03", "* Advanced. Is an enlargement with scale factor 2 the same as doubling the coordinates? Explain when.", [("only when centre is origin", ["origin|\\(0, ?0\\)|centre"])], 1, "Only when the centre is the origin; for other centres you double the distances from the centre, not the coordinates.", "", diff="H", obj="O6"),
        ],
        "more": [
            pt("m8u14s6m01", "(1, 1) by 5, centre (0, 0)?", 5, 5, "", "", obj="O6"),
            pt("m8u14s6m02", "(3, 0) by 2, centre (0, 0)?", 6, 0, "", "", obj="O6"),
            num("m8u14s6m03", "Object 5, image 15. Scale factor?", 3, "", "3.", obj="O6"),
            pt("m8u14s6m04", "(2, 2) by 3, centre (1, 1)?", 4, 4, "", "", obj="O6"),
            num("m8u14s6m05", "Side 1.5 cm × 4?", 6, "", "6.", obj="O6"),
            mcq("m8u14s6m06", "Enlargements keep …", [("angles", True, ""), ("lengths", False, "")], "", "", obj="O6"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): the bearing drawn with its angle (the asked back bearing is not marked); the given points on a grid
# for midpoints and translations; the point and the mirror line for reflections; the point and the centre for rotations and
# enlargements. The image is never drawn.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
_P = r"\((−?[\d.]+), (−?[\d.]+)\)"
_n = lambda t: float(t.replace("−", "-"))


def GRID(pts, lines=(), extra=()):
    xs = [x for x, y, _ in pts] + list(extra); ys = [y for x, y, _ in pts] + list(extra)
    lo = int(min(xs + ys + [0])) - 3; hi = int(max(xs + ys + [0])) + 3
    return {"kind": "coord", "x": [lo, hi], "y": [lo, hi], "points": [{"x": x, "y": y, "l": l} for x, y, l in pts], "lines": list(lines)}


def _line(t):
    t = t.strip()
    if t == "y = x": return {"m": 1, "c": 0, "label": "y = x"}
    if t == "y = −x": return {"m": -1, "c": 0, "label": "y = −x"}
    m = _re.fullmatch(r"([xy]) = (−?[\d.]+)", t)
    if m: return {m[1]: _n(m[2]), "label": t}
    return None


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "").split(" Write three figures")[0]
    m = _re.match(r"^Bearing (\d+)°\. Back bearing\?$|^Back bearing of (\d+)°\?$", p)
    if m: b = int(m[1] or m[2]); return {"kind": "bearing", "from": "A", "to": "B", "bearing": b, "angleLabel": f"{b:03d}°"}
    m = _re.match(r"^Angle (\d+)° (anticlockwise|clockwise) from north", p)
    if m: a = int(m[1]); b = a if m[2] == "clockwise" else 360 - a; return {"kind": "bearing", "from": "A", "to": "B", "bearing": b, "angleLabel": f"{a}°" if m[2] == "clockwise" else ""}
    m = _re.match(rf"^Midpoint of {_P} and {_P}\?$", p)
    if m: return GRID([(_n(m[1]), _n(m[2]), "A"), (_n(m[3]), _n(m[4]), "B")])
    m = _re.match(rf"^M{_P}, (A|B){_P}\. (B|A)\?$", p)
    if m: return GRID([(_n(m[1]), _n(m[2]), "M"), (_n(m[4]), _n(m[5]), m[3])])
    m = _re.match(rf"^{_P} by \((−?\d+) over (−?\d+)\)\?$", p)
    if m: return GRID([(_n(m[1]), _n(m[2]), "P")]) | {"note": f"translate by ({m[3]} over {m[4]})"}
    m = _re.match(rf"^{_P} → {_P}\. Vector\?$|^{_P} → {_P}\?$", p)
    if m: v = [x for x in m.groups() if x]; return GRID([(_n(v[0]), _n(v[1]), "A"), (_n(v[2]), _n(v[3]), "A′")])
    m = _re.match(rf"^{_P} in (y = −?x|[xy] = −?[\d.]+)\?$", p)
    if m:
        ln = _line(m[3])
        if ln: return GRID([(_n(m[1]), _n(m[2]), "P")], [ln])
    m = _re.match(rf"^{_P} (90° cw|90° acw|180°) about {_P}\?$", p)
    if m: return GRID([(_n(m[1]), _n(m[2]), "P"), (_n(m[4]), _n(m[5]), "C")])
    m = _re.match(rf"^{_P} by (\d+), centre {_P}\?$", p)
    if m: return GRID([(_n(m[1]), _n(m[2]), "P"), (_n(m[4]), _n(m[5]), "C")])
    m = _re.match(rf"^{_P} → {_P} and {_P} → {_P}\.", p)
    if m: v = [_n(x) for x in m.groups()]; return GRID([(v[0], v[1], "A"), (v[2], v[3], "A′"), (v[4], v[5], "B"), (v[6], v[7], "B′")])
    return None


add_figs(NOTES, {
    "m8u14s1p01": {"kind": "bearing", "from": "A", "to": "B", "bearing": 150, "angleLabel": "150°"},
    "m8u14s1p02": {"kind": "bearing", "from": "S", "to": "", "bearing": 80, "angleLabel": "080°"},
    "m8u14s1p03": {"kind": "bearing", "from": "P", "to": "", "bearing": 30, "angleLabel": "030°"},
    "m8u14s1a01": {"kind": "bearing", "from": "L", "to": "A", "bearing": 35, "angleLabel": "035°"},
    "m8u14s1p04": {"kind": "dnl", "max": 8.2, "top": [[0, "0 cm"], [1, "1 cm"], [3.75, "?"]], "bot": [[0, "0 km"], [1, "2 km"], [3.75, "7.5 km"]], "names": ["map", "real"]},
    "m8u14s1a03": {"kind": "coord", "x": [-1, 5], "y": [-1, 5], "segs": [[0, 0, 0, 4], [0, 4, 3, 4]], "points": [{"x": 0, "y": 0, "l": "start"}]},
    "m8u14s2p02": GRID([(-2, 1, ""), (6, 5, "")]) | {"polys": [{"pts": [[-2, 1], [6, 1], [6, 5], [-2, 5]]}]},
    "m8u14s2p07": GRID([(2, 9, "A"), (8, 1, "B")]), "m8u14s2a01": GRID([(1, 1, "A"), (5, 2, "B"), (6, 6, "C")]),
    "m8u14s3p03": GRID([(2, -3, "A"), (-1, 1, "A′"), (5, 0, "B")]), "m8u14s4p06": GRID([(3, 1, "P")], [{"x": 2, "label": "x = 2"}, {"y": 3, "label": "y = 3"}]),
    "m8u14s4p07": GRID([(8, -2, "P′")], [{"x": 5, "label": "x = 5"}]), "m8u14s5p06": GRID([(2, -3, "P"), (0, 0, "O")]),
    "m8u14s6p03": GRID([(6, -10, "P′"), (0, 0, "O")]), "m8u14s6p05": {"kind": "shape", "pts": [[0, 0], [3, 0], [3, 2], [0, 2]], "s": ["3 cm", "2 cm", "", ""], "right": [0, 1, 2, 3], "note": "scale factor 3"},
    "m8u14s3a03": {"kind": "coord", "x": [0, 7], "y": [0, 5], "polys": [{"pts": [[1, 1], [5, 1], [5, 3], [1, 3]]}]},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    r = _pic(q)
    if r is not None: return r
    m = _re.search(rf"point {_P} is enlarged by scale factor (\d+) with centre (?:the origin|{_P})", p)
    if m: c = (_n(m[4]), _n(m[5])) if m[4] else (0, 0); return GRID([(_n(m[1]), _n(m[2]), "P"), (c[0], c[1], "C")])
    m = _re.search(rf"towns are at {_P} and {_P}", p)
    if m: return GRID([(_n(m[1]), _n(m[2]), "A"), (_n(m[3]), _n(m[4]), "B")])
    m = _re.search(rf"point {_P} is translated by the vector \((−?\d+) over (−?\d+)\)", p)
    if m: return GRID([(_n(m[1]), _n(m[2]), "P")]) | {"note": f"translate by ({m[3]} over {m[4]})"}
    m = _re.search(rf"reflection of {_P} in the x-axis|Reflect the point {_P} in the x-axis", p)
    if m: v = [x for x in m.groups() if x]; return GRID([(_n(v[0]), _n(v[1]), "P")], [{"y": 0, "label": "x-axis"}])
    m = _re.search(rf"point {_P} is reflected in the line (y = −?\d+)", p)
    if m: return GRID([(_n(m[1]), _n(m[2]), "P")], [_line(m[3])])
    m = _re.search(r"bearing of (\d+)°\. It turns (\d+)° clockwise|bearing of Q from P is (\d+)°", p)
    if m:
        b = int(m[1] or m[3]); return {"kind": "bearing", "from": "P", "to": "" if m[1] else "Q", "bearing": b, "angleLabel": f"{b:03d}°"}
    m = _re.search(rf"M ?{_P} is the midpoint of AB\. A is {_P}|M{_P} is the midpoint of A{_P} and B", p)
    if m: v = [x for x in m.groups() if x]; return GRID([(_n(v[0]), _n(v[1]), "M"), (_n(v[2]), _n(v[3]), "A")])
    m = _re.search(rf"Rotate the point {_P} 90° (?:anti)?clockwise about the origin", p)
    if m: return GRID([(_n(m[1]), _n(m[2]), "P"), (0, 0, "O")])
    m = _re.search(r"rectangle (\d+) cm by (\d+) cm is enlarged|square of side (\d+) cm is enlarged", p)
    if m:
        a, b = (m[1], m[2]) if m[1] else (m[3], m[3])
        return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4 * int(b) / int(a)], [0, 4 * int(b) / int(a)]], "s": [f"{a} cm", f"{b} cm", "", ""], "right": [0, 1, 2, 3]}
    m = _re.search(r"translated by \((−?\d+) over (−?\d+)\) and then by \((−?\d+) over (−?\d+)\)", p)
    if m: a, b, c, d = [_n(x) for x in m.groups()]; return {"kind": "coord", "x": [-2, 8], "y": [-4, 6], "points": [{"x": 0, "y": 0, "l": "start"}], "segs": [[0, 0, a, b], [a, b, a + c, b + d]]}
    return None


test_pic = _tpic
