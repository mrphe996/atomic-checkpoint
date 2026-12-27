# Figure kinds of the kit: fig(kind, ...) with these keys. Copy the shape, change the values. "?" is a good label for what the learner must find.

## Maths
- {"kind": "numline", "min": -65, "max": 5, "step": 5, "hops": [{"from": 0, "by": -7, "label": "−63 in 9 equal jumps", "n": 9}]}
- {"kind": "cells", "cells": [[0, 0], [0, 1], [1, 0], [1, 1], [2, 0], [2, 1], [3, 0], [3, 1], [4, 0], [4, 1], [5, 0], [5, 1]], "cols": 6, "rows": 2, "grid": true}
- {"kind": "fracgrid", "c": 2, "a": 1, "r": 5, "b": 3, "top": "1/2", "side": "3/5"}
- {"kind": "waffle", "n": 83}
- {"kind": "bars", "rows": [{"label": "rope", "segs": [{"t": "?", "w": 1}, {"t": "?", "w": 1}, {"t": "?", "w": 1}], "total": "84 cm"}]}
- {"kind": "pvchart", "cols": ["O", ".", "t"], "rows": [["5", ".", "4"], ["2", ".", "3"], ["", ".", ""]], "labels": ["5.4", "+ 2.3", "answer"], "move": {"text": "Line up the decimal points", "dir": "none"}}
- {"kind": "areamodel", "side": ["2"], "top": ["40", "7"], "cells": [["?", "?"]]}
- {"kind": "machine", "inp": "1st term", "ops": ["÷ 2"], "out": "40"}
- {"kind": "clock", "h": 8, "m": 25}
- {"kind": "coord", "x": [0, 8], "y": [0, 8], "points": [{"x": 2, "y": 5, "l": "A"}, {"x": 6, "y": 3, "l": "B"}]}
- {"kind": "shape", "pts": [[0, 0], [6, 0], [7, 3], [1, 3.5]], "v": ["E", "F", "G", "H"], "ang": ["", "", "?", ""]}
- {"kind": "solid", "solid": "cuboid", "labels": {"a": "6 cm", "b": "4 cm", "c": "3 cm"}}
- {"kind": "solid3", "shape": "sphere", "n": 4}
- {"kind": "anglept", "angles": [90, 90, 90, 90], "start": 0, "labels": ["?", "", "", ""]}
- {"kind": "ctable", "cols": ["Colour", "Red", "Blue", "Green", "Yellow"], "rows": [["Students", "9", "11", "6", "4"]]}
- {"kind": "barchart", "labels": ["0–9", "10–19", "20–29", "30–39"], "values": [8, 8, 7, 7], "ymax": 12, "step": 2, "ylabel": "Frequency"}
- {"kind": "dotplot", "labels": ["2", "3", "4", "5", "6"], "counts": [1, 3, 6, 4, 1], "xlabel": "Shoe size"}
- {"kind": "linegraph", "x": {"min": 0, "max": 60, "step": 10, "label": "Time (min)"}, "y": {"min": 0, "max": 4, "step": 1, "label": "Distance (km)"}, "series": [{"pts": [[0, 0], [20, 3], [40, 3], [60, 4]], "dots": false}]}
- {"kind": "pie", "labels": ["bus", "walk", "car"], "values": [10, 6, 4]}
- {"kind": "venn", "sets": ["has wings", "lays eggs"], "a": ["?"], "ab": ["duck"], "b": ["?"]}
- {"kind": "spinner", "labels": ["red", "red", "blue", "blue", "?", "?"]}
- {"kind": "bag", "counts": {"red": 5, "blue": 4}}
- {"kind": "dice", "faces": [1, 2, 3, 4, 5, 6], "hl": [6]}
- {"kind": "thermometer", "min": 0, "max": 50, "value": 24, "major": 10, "minor": 2}
- {"kind": "row", "items": [{"kind": "clock", "h": 9, "m": 35}, {"kind": "clock", "h": 11, "m": 10}], "caps": ["start", "end"]}
- {"kind": "sciCards", "cards": [{"icon": "ice", "t": "P"}, {"icon": "jug", "t": "Q"}, {"icon": "kettle", "t": "R"}]}
## Science
- {"kind": "sciCards", "cards": [{"icon": "ice", "t": "P"}, {"icon": "jug", "t": "Q"}, {"icon": "kettle", "t": "R"}]}
- {"kind": "sciWeb", "chain": [{"a": "tree", "t": "mangrove"}, {"a": "crab", "t": "crab"}, {"a": "bird", "t": "kingfisher"}, {"a": "snake", "t": "python"}]}
- {"kind": "sciLife", "items": [{"a": "cat", "t": "a mammal"}, {"a": "lizard", "t": "a reptile"}]}
- {"kind": "plant"}
- {"kind": "body"}
- {"kind": "barchart", "labels": ["30 °C", "50 °C", "70 °C"], "values": [80, 40, 20], "ymax": 80, "step": 10, "ylabel": "Time for the bead to fall in s", "xlabel": "Water temperature"}
- {"kind": "linegraph", "x": {"min": 0, "max": 10, "step": 2, "label": "Time (min)"}, "y": {"min": 10, "max": 40, "step": 5, "label": "Breaths per minute"}, "series": [{"pts": [[0, 14], [2, 14], [3, 24], [4, 30], [6, 32], [7, 22], [8, 17], [10, 14]], "label": "breathing rate"}]}
- {"kind": "dotplot", "labels": ["2", "3", "4", "5", "6"], "counts": [1, 3, 6, 4, 1], "xlabel": "Shoe size"}
- {"kind": "thermometer", "min": 0, "max": 50, "value": 24, "major": 10, "minor": 2}
- {"kind": "cylinder", "min": 0, "max": 50, "minor": 1, "major": 10, "value": 25, "unit": "cm³"}
- {"kind": "newtonmeter", "value": 49, "max": 100}
- {"kind": "circuit", "top": ["cell"], "right": ["buzzer"], "bottom": ["switch"], "left": ["ammeter"]}
- {"kind": "barmagnet"}
- {"kind": "sciForce", "obj": "box", "forces": [{"dir": "right", "t": "push 30 N", "n": 4}, {"dir": "left", "t": "friction 12 N", "n": 2}], "ground": true}
- {"kind": "sciChute", "open": true, "up": {"t": "air resistance", "n": 2}, "down": {"t": "weight", "n": 4}}
- {"kind": "ramp"}
- {"kind": "seesaw", "len": 4, "left": [{"w": 600, "d": 1}], "right": []}
- {"kind": "particles", "n": 15, "boxes": [{"state": "solid", "label": "ice"}, {"state": "liquid", "label": "water"}]}   (n: one sample that changes its state has the same number of particles in every box)
- {"kind": "filtration", "letters": true}
- {"kind": "evaporation", "letters": true}
- {"kind": "flaskbalance", "reading": "51.5 g", "cotton": false, "fill": "#F7FBFF"}
- {"kind": "sciOrbit", "centre": {"t": "Earth"}, "body": {"t": "satellite"}, "move": true}
- {"kind": "sciEarth", "names": true}
- {"kind": "sciBoundary", "type": "together", "labels": ["continental plate", "continental plate"]}
- {"kind": "sciWater"}
- {"kind": "venn", "sets": ["has wings", "lays eggs"], "a": ["?"], "ab": ["duck"], "b": ["?"]}
- {"kind": "flow", "nodes": [{"x": 240, "y": 30, "t": "Backbone?"}, {"x": 120, "y": 120, "t": "butterfly", "c": "#DFF4EA"}, {"x": 340, "y": 120, "t": "Feathers?"}, {"x": 240, "y": 210, "t": "pigeon", "c": "#DFF4EA"}, {"x": 400, "y": 210, "t": "Gills and fins?"}, {"x": 330, "y": 290, "t": "goldfish", "c": "#DFF4EA"}, {"x": 426, "y"
- {"kind": "row", "items": [{"kind": "clock", "h": 9, "m": 35}, {"kind": "clock", "h": 11, "m": 10}], "caps": ["start", "end"]}
- {"kind": "numline", "min": -65, "max": 5, "step": 5, "hops": [{"from": 0, "by": -7, "label": "−63 in 9 equal jumps", "n": 9}]}
- {"kind": "clock", "h": 10, "m": 52}
- {"kind": "pie", "labels": ["bus", "walk", "car"], "values": [10, 6, 4]}
## Icons for sciCards / sciLife / sciWeb (icon or a)
leaf flask bolt volcano planet plug bottle car smoke sun bug magnifier mountain ear scales thermo beaker ruler plant sadplant hairflame flame cup wheat phone satellite cloudrain factory turbine solar globe heart hands book ice nail rustynail padlock paper bridge ship plane battery egg statue candle match pan coin ring spoon can bike hammer pencil bulb soap lemon jug track stomach house bus train shirt shoe cake gift football guitar music speech city river rice potato beans meat cheese milk carrot strawberry apple oil plate bed fish shark bird frog lizard snake cat rabbit fox whale bat insect beetle butterfly spider crab snail worm jellyfish mushroom bacterium virus grass tree conifer fern moss flower seaweed leafAsh leafHolly leafBeech leafMaple turtle shrimp mouse caterpillar ladybird seeds bread owl horse camel dog panda
Do not use the icons pin and paperclip (blank), plant in sciWeb (blank: use grass), plug (a lightning bolt), satellite (a rain cloud), spoon (shows a fork too), insect (an ant). sciOrbit always draws a blue centre: not for the Sun.
The spinner colours its parts by itself: never name a colour as a label (use numbers, shapes or words like run). Several cylinders or thermometers side by side: draw() them, in a row they are too small. clock at 2:10, 3:15, 4:20: the hands lie on each other.
