# -*- coding: utf-8 -*-
"""Stage 3 · Unit 17 Pattern and symmetry – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, explain

NOTES = {}
SH = lambda pts, **k: dict({"kind": "shape", "pts": pts}, **k)
COLS = {"r": ("#F4A6A6", "R"), "b": ("#9EC1F2", "B"), "y": ("#FCE39A", "Y")}
ROW = lambda s: {"kind": "cells", "cells": [[i, 0, COLS[c][0], COLS[c][1]] for i, c in enumerate(s)], "cols": len(s), "rows": 1}

# =====================================================================================================
# 17.1 Shape and symmetry
# =====================================================================================================
NOTES[(17, "17.1")] = L(
    H("Paper butterfly",
      "Fold a piece of paper, cut half a butterfly shape along the fold, then open it.",
      "Why do both wings match exactly? Think before you read on."),
    R("2D shapes",
      "A rectangle has 4 sides and 4 right angles.",
      qq=num("m3u17s1t01", "Sides on a pentagon?", 5, "", "5.")),
    I("2D shapes",
      table=[["Shape", "Sides", "Corners"], ["triangle", "3", "3"], ["square / rectangle", "4", "4"], ["pentagon", "5", "5"], ["hexagon", "6", "6"], ["octagon", "8", "8"], ["circle", "1 curved", "0"]],
      fig=SH([[0, 0], [4, 0], [4, 2.5], [0, 2.5]])),
    I("Lines of symmetry",
      "A **line of symmetry** is a fold line where the two halves **match exactly** – like the butterfly.",
      "A square has 4 lines of symmetry, a rectangle 2, a circle very many. Some shapes have none."),
    Y("Count",
      num("m3u17s1t02", "Lines of symmetry in a rectangle?", 2, "", "2.")),
    M("How do I find lines of symmetry?",
      "Imagine folding the shape (or use a mirror).",
      "Check the two halves match exactly.",
      "Try up–down, across and corner to corner.",
      "Count every line that works."),
    W("Square",
      "Lines of symmetry in a square.",
      [("up, across and 2 diagonals", "")],
      "4"),
    W("Letter",
      "The letter A.",
      [("one up–down line", "")],
      "1"),
    W("Letter",
      "The letter F.",
      [("no fold matches", "")],
      "0"),
    W("Complete",
      "Half a heart drawn next to a mirror line.",
      [("draw the same on the other side", "")],
      "a whole heart"),
    Y("Letter",
      num("m3u17s1t03", "Lines of symmetry in the letter H?", 2, "", "2.")),
    ER("Diagonals of a rectangle",
       "Lines of symmetry in a rectangle.",
       ["4 (like a square)"],
       0,
       "Diagonal folds don't match on a rectangle: only 2.",
       [("2", "")],
       "Find the first wrong line.", id="m3u17s1t04"),
    X("Thinking every rectangle is like a square",
      "Test each fold – do the halves match?"),
    T("Real life",
      "Butterflies, leaves, faces and many logos are symmetrical."),
    K("What to remember",
      "Name shapes by their sides.",
      "Line of symmetry: halves match.",
      "Square 4, rectangle 2."),
    stops=[
        (0, mcq("m3u17s1k01", "Before you go on: the wings match because…", [("the fold is a line of symmetry", True, ""), ("the paper is red", False, "")], "", "")),
        (4, num("m3u17s1k02", "Sides on a hexagon?", 6, "", "")),
        (9, num("m3u17s1k03", "How many lines of symmetry does the letter A have?", 1, "Think of folding: in which ways do the two halves fit exactly?", "Only the fold straight down the middle fits: 1 line.", errs=[(3, "An A has 3 lines when you write it. But how many folds fit exactly?"), (2, "Fold it across the middle: the halves do not fit.")])),
        (14, num("m3u17s1k04", "Quick check: how many lines of symmetry does a rectangle have? (Not a square.)", 2, "Think of folding: in which ways do the two halves fit exactly?", "It folds from top to bottom and from side to side: 2 lines.", errs=[(4, "Fold a sheet of paper along its diagonal: the halves do not fit. Only a square has 4.")])),
    ],
    practice={
        "req": [
            num("m3u17s1r01", "Sides on a triangle?", 3, "", "", obj="O1"),
            num("m3u17s1r02", "Sides on an octagon?", 8, "", "", obj="O1"),
            num("m3u17s1r03", "Lines in a square?", 4, "", "", obj="O1"),
            num("m3u17s1r04", "Lines in the letter M?", 1, "", "", obj="O1"),
            num("m3u17s1r05", "Lines in the letter G?", 0, "", "", obj="O1"),
            num("m3u17s1r06", "Lines in an equilateral triangle?", 3, "", "", obj="O1"),
            mcq("m3u17s1r07", "A circle has…", [("very many lines of symmetry", True, ""), ("no lines", False, "")], "", "", obj="O1"),
            mcq("m3u17s1r08", "6 sides:", [("hexagon", True, ""), ("pentagon", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            num("m3u17s1p01", "Lines in the letter T?", 1, "", "", obj="O1"),
            num("m3u17s1p02", "Lines in the letter X?", 2, "", "", obj="O1"),
            mcq("m3u17s1p03", "Which letter has a line across the middle?", [("E", True, ""), ("A", False, "")], "", "", obj="O1"),
            explain("m3u17s1p04", "How can a mirror help you check symmetry?", [("mirror on the line shows the other half", ["mirror|reflect|other half|same|whole"])], 1, "Put the mirror on the line – if the reflection makes the whole shape, the line is a line of symmetry.", "", obj="O1"),
            num("m3u17s1p05", "Lines in a regular hexagon?", 6, "", "", obj="O1"),
            mcq("m3u17s1p06", "Which shape has no lines of symmetry?", [("a scribble shape", True, ""), ("a square", False, "")], "", "", obj="O1"),
            num("m3u17s1p07", "Total sides: 2 triangles and 1 square?", 10, "", "", obj="O1"),
            mcq("m3u17s1p08", "Which word has a line of symmetry down the middle?", [("TOT", True, ""), ("CAT", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            explain("m3u17s1a01", "* Advanced. Name a shape with exactly 1 line of symmetry.", [("example", ["isosceles|kite|heart|letter|arrow"])], 1, "e.g. a heart, a kite or an isosceles triangle.", "", diff="H", obj="O1"),
            num("m3u17s1a02", "* Advanced. Lines in a regular octagon?", 8, "", "", diff="H", obj="O1"),
            mcq("m3u17s1a03", "* Advanced. Which number has a line of symmetry across the middle?", [("8", True, ""), ("7", False, "")], "", "", diff="H", obj="O1"),
        ],
        "more": [
            num("m3u17s1m01", "Sides on a square?", 4, "", "", obj="O1"),
            num("m3u17s1m02", "Corners on a triangle?", 3, "", "", obj="O1"),
            num("m3u17s1m03", "Lines in the letter O (round)?", 2, "", "", obj="O1"),
            num("m3u17s1m04", "Lines in the letter L?", 0, "", "", obj="O1"),
            mcq("m3u17s1m05", "Matching halves show…", [("symmetry", True, ""), ("a pattern of numbers", False, "")], "", "", obj="O1"),
            num("m3u17s1m06", "Sides on a pentagon?", 5, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 17.2 Pattern and symmetry
# =====================================================================================================
NOTES[(17, "17.2")] = L(
    H("Bead necklace",
      "Mia threads beads: **red, blue, blue, red, blue, blue, …**",
      "What colour is the 10th bead? Think before you read on."),
    R("Counting in 3s",
      "3, 6, 9, 12.",
      qq=num("m3u17s2t01", "Count in 3s: 3, 6, 9, ?", 12, "", "12.")),
    I("Repeating patterns",
      "A **repeating pattern** has a part that repeats. Find the **repeating unit**: red, blue, blue (3 beads).",
      fig=ROW("rbbrbbrbb"),
      then=["Beads 3, 6, 9 are blue (end of each unit), so bead 10 starts a new unit: **red**."]),
    I("Symmetrical patterns",
      "A pattern can also be **symmetrical** – the same on both sides of a mirror line: R B Y B R. Read from either end, it is the same.",
      fig=ROW("rbybr")),
    Y("Next",
      mcq("m3u17s2t02", "Next: ★ ● ● ★ ● ● ★ …", [("●", True, ""), ("★", False, "")], "", "")),
    M("How do I work with patterns?",
      "Find the repeating unit.",
      "Count how long it is.",
      "Use counting in that number to find later items.",
      "For symmetry: check both sides match."),
    W("Continue",
      "A, B, C, A, B, C, …",
      [("unit ABC", "")],
      "A, B, C"),
    W("Later item",
      "The 12th bead of red, blue, blue…",
      [("12 is a multiple of 3", ""), ("end of a unit → blue", "")],
      "blue"),
    W("Make symmetrical",
      "Complete R Y B _ _ so it is symmetrical.",
      [("mirror: B is the middle", ""), ("Y, R", "")],
      "R Y B Y R"),
    W("Shape pattern",
      "▲ ■ ■ ▲ ■ ■ — how many ■ in 3 units?",
      [("2 per unit", "")],
      "6"),
    Y("Later",
      mcq("m3u17s2t03", "Pattern red, blue. The 7th bead?", [("red", True, ""), ("blue", False, "")], "", "")),
    ER("Wrong unit",
       "Pattern: ● ● ■ ● ● ■ …",
       ["The unit is ● ■."],
       0,
       "The repeating unit is ● ● ■ (3 items).",
       [("● ● ■", "")],
       "Find the first wrong line.", id="m3u17s2t04"),
    X("Choosing the wrong repeating unit",
      "Find where the pattern starts again."),
    T("Real life",
      "Wallpaper, fabric, tiles and music all use repeating and symmetrical patterns."),
    K("What to remember",
      "Repeating pattern: find the unit.",
      "Use multiples to find later items.",
      "Symmetrical: matches on both sides."),
    stops=[
        (0, mcq("m3u17s2k01", "Mia makes a necklace: red, blue, blue, again and again. You can see the first 9 beads. What colour is the 10th bead?", [("red", True, ""), ("blue", False, "Bead 9 ends a group. Which colour starts the next group?")], "After red, blue, blue the pattern starts again.", "3 times red, blue, blue is 9 beads. Bead 10 starts again: red.", fig={'kind': 'cells', 'cells': [[0, 0, '#F4A6A6', 'R'], [1, 0, '#9EC1F2', 'B'], [2, 0, '#9EC1F2', 'B'], [3, 0, '#F4A6A6', 'R'], [4, 0, '#9EC1F2', 'B'], [5, 0, '#9EC1F2', 'B'], [6, 0, '#F4A6A6', 'R'], [7, 0, '#9EC1F2', 'B'], [8, 0, '#9EC1F2', 'B']], 'cols': 9, 'rows': 1})),
        (4, num("m3u17s2k02", "The beads go red, blue, blue, red, blue, blue, red, blue, blue. How many beads are in the repeating unit?", 3, "Where does the pattern start again?", "Red, blue, blue. Then it starts again: 3 beads.", errs=[(2, "There are two colours. How many beads come before the pattern starts again?"), (9, "Those are all the beads. How many come before the pattern starts again?")], fig={'kind': 'cells', 'cells': [[0, 0, '#F4A6A6', 'R'], [1, 0, '#9EC1F2', 'B'], [2, 0, '#9EC1F2', 'B'], [3, 0, '#F4A6A6', 'R'], [4, 0, '#9EC1F2', 'B'], [5, 0, '#9EC1F2', 'B'], [6, 0, '#F4A6A6', 'R'], [7, 0, '#9EC1F2', 'B'], [8, 0, '#9EC1F2', 'B']], 'cols': 9, 'rows': 1})),
        (9, mcq("m3u17s2k03", "The beads go red, blue, blue, again and again. You can see the first 9 beads. What colour is the 12th bead?", [("blue", True, ""), ("red", False, "Red starts each group: beads 1, 4, 7 and 10.")], "Go on after bead 9: bead 10, bead 11, bead 12.", "4 times red, blue, blue is 12 beads. Bead 12 ends a group: blue.", fig={'kind': 'cells', 'cells': [[0, 0, '#F4A6A6', 'R'], [1, 0, '#9EC1F2', 'B'], [2, 0, '#9EC1F2', 'B'], [3, 0, '#F4A6A6', 'R'], [4, 0, '#9EC1F2', 'B'], [5, 0, '#9EC1F2', 'B'], [6, 0, '#F4A6A6', 'R'], [7, 0, '#9EC1F2', 'B'], [8, 0, '#9EC1F2', 'B']], 'cols': 9, 'rows': 1})),
        (14, mcq("m3u17s2k04", "Quick check: unit of ● ● ■ ● ● ■?", [("● ● ■", True, ""), ("● ■", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m3u17s2r01", "Next: 1, 2, 1, 2, 1, ?", [("2", True, ""), ("1", False, "")], "", "", obj="O2"),
            mcq("m3u17s2r02", "Next: ▲ ▲ ● ▲ ▲ ● ▲ ?", [("▲", True, ""), ("●", False, "")], "", "", obj="O2"),
            num("m3u17s2r03", "Length of the unit in A B C D A B C D?", 4, "", "", obj="O2"),
            mcq("m3u17s2r04", "Symmetrical?", [("R B R", True, ""), ("R B B", False, "")], "", "", obj="O2"),
            mcq("m3u17s2r05", "Pattern red, blue. The 4th bead?", [("blue", True, ""), ("red", False, "")], "", "", obj="O2"),
            mcq("m3u17s2r06", "Next: big, small, big, small, ?", [("big", True, ""), ("small", False, "")], "", "", obj="O2"),
            mcq("m3u17s2r07", "Symmetrical?", [("1 2 3 2 1", True, ""), ("1 2 3 1 2", False, "")], "", "", obj="O2"),
            num("m3u17s2r08", "▲ ■ unit. How many ▲ in 5 units?", 5, "", "", obj="O2"),
        ],
        "prac": [
            mcq("m3u17s2p01", "Pattern A B C. The 9th letter?", [("C", True, ""), ("A", False, "")], "", "", obj="O2"),
            mcq("m3u17s2p02", "Pattern A B C. The 10th letter?", [("A", True, ""), ("B", False, "")], "", "", obj="O2"),
            mcq("m3u17s2p03", "Complete symmetrically: B R Y _ _", [("R B", True, ""), ("B R", False, "")], "", "", obj="O2"),
            explain("m3u17s2p04", "In red, red, blue, red, red, blue… how do you find the 15th bead?", [("unit of 3 / 15 multiple of 3", ["3|three|multiple"]), ("blue", ["blue"])], 2, "The unit is 3 beads; 15 is a multiple of 3, so it is the last in a unit: blue.", "", obj="O2"),
            num("m3u17s2p05", "● ● ■ unit, 4 units. How many ●?", 8, "", "", obj="O2"),
            mcq("m3u17s2p06", "Which word is symmetrical (same both ways)?", [("NOON", True, ""), ("MOON", False, "")], "", "", obj="O2"),
            num("m3u17s2p07", "Pattern 2, 4, 2, 4, … Sum of the first 6 numbers?", 18, "", "", obj="O2"),
            mcq("m3u17s2p08", "Next: ↑ → ↓ ← ↑ ?", [("→", True, ""), ("↓", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            mcq("m3u17s2a01", "* Advanced. Pattern R B B Y. The 20th bead?", [("Y", True, "20 is a multiple of 4."), ("R", False, "")], "", "", diff="H", obj="O2"),
            explain("m3u17s2a02", "* Advanced. Make a symmetrical pattern of 7 beads using 3 colours.", [("example", ["[a-z]"])], 1, "e.g. R B Y R Y B R – the same from both ends, mirrored around the middle bead.", "", diff="VH", obj="O2"),
            num("m3u17s2a03", "* Advanced. Unit ★ ● ● (3 items). How many ● in the first 20 items?", 13, "6 units = 18 items (12 ●) + ★ ●.", "", diff="VH", obj="O2"),
        ],
        "more": [
            mcq("m3u17s2m01", "Next: ● ■ ● ■ ?", [("●", True, ""), ("■", False, "")], "", "", obj="O2"),
            mcq("m3u17s2m02", "Next: 5, 6, 5, 6, ?", [("5", True, ""), ("6", False, "")], "", "", obj="O2"),
            mcq("m3u17s2m03", "Symmetrical?", [("A B A", True, ""), ("A B C", False, "")], "", "", obj="O2"),
            num("m3u17s2m04", "Length of unit in X Y X Y?", 2, "", "", obj="O2"),
            mcq("m3u17s2m05", "A repeating pattern has…", [("a part that repeats", True, ""), ("no order", False, "")], "", "", obj="O2"),
            mcq("m3u17s2m06", "Next: up, down, up, down, ?", [("up", True, ""), ("down", False, "")], "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026): bead patterns shown up to the asked bead ----
from maths_notes_v4.pic_primary import hand
_C = {"R": "#F4A6A6", "B": "#9EC1F2", "Y": "#FCE39A", "G": "#A8DDB5", "?": "#FFFFFF"}
_beads = lambda s: {"kind": "cells", "cells": [[i, 0, _C[c], c] for i, c in enumerate(s.split())]}
hand(NOTES, {
    "s2r05": _beads("R B R ?"),
    "s2a01": _beads("R B B Y R B B Y"),
    "s2p03": _beads("B R Y ? ?"),
    "s2r04": {"kind": "row", "items": [_beads("R B R"), _beads("R B B")]},
    "s2p04": _beads("R R B R R B"),
})
