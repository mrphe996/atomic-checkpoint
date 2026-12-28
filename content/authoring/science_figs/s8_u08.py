# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 8 Forces and motion – question pictures (Dec 2026): force diagrams and seesaws carrying only the values
the question gives, a ramp with a light gate, and the three distance–time graphs that questions referred to but never showed
(Lee's run A–D, the cheetah and the man, the cyclist), drawn to match the keyed answers."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s8_u01 import ART

def LG(xl, xmax, xs, yl, ymax, ys, *series):
    return {"kind": "linegraph", "x": {"min": 0, "max": xmax, "step": xs, "label": xl}, "y": {"min": 0, "max": ymax, "step": ys, "label": yl}, "series": list(series)}
def FORCE(obj, *forces, shape="box"):
    return {"kind": "sciForce", "obj": obj, "shape": shape, "ground": True, "forces": [{"dir": d, "t": t, "n": n} for d, t, n in forces]}
def SEE(w, d, length=4):
    return {"kind": "seesaw", "len": length, "left": [{"w": w, "d": d}], "right": []}
# Lee: A–B 8 km in 1 h, rest B–C, C–D 8 km in 1.5 h (s2r04/r05/p06/p18)
LEE = LG("Time (h)", 3, 0.5, "Distance (km)", 20, 4, {"pts": [[0, 0], [1, 8], [1.5, 8], [3, 16]], "names": ["A", "B", "C", "D"]})
# cheetah stops at 400 m after about 20 s; the man runs on to 800 m and overtakes (s2r06/r07/p08/p09/p10)
CHEETAH = LG("Time (s)", 120, 20, "Distance (m)", 900, 100, {"pts": [[0, 0], [20, 400], [120, 400]], "label": "cheetah"}, {"pts": [[0, 0], [120, 800]], "label": "man"})
# cyclist: 100 m at 40 s, 300 m at 80 s -> 5 m/s, 3.75 m/s average (s2a02/a03)
CYCLIST = LG("Time (s)", 80, 10, "Distance (m)", 300, 50, {"pts": [[0, 0], [40, 100], [80, 300]], "label": "cyclist"})
BUS = LG("Time (min)", 40, 10, "Distance (km)", 12, 2, {"pts": [[0, 0], [20, 6], [30, 6], [40, 10]], "label": "bus"})
RAMP = {"kind": "ramp"}
CHUTE = {"kind": "sciChute", "open": True}
DOOR, SPANNER = ART("door", "a door with its handle", 150), ART("wrench", "a spanner", 150)
FIGS = {}
for ids, f in [
    # 8.1 Speed
    ("s8u08s1r01", CARD("track", "100 m in 10 s")), ("s8u08s1r02", CARD("car", "150 km at 50 km/h")), ("s8u08s1r05 s8u08s1a2", RAMP),
    ("s8u08s1r06 s8u08s1a1", CARD("track", "A runner's first seconds")), ("s8u08s1r07 s8u08s1a05", ART("satellite", "the Mars Climate Orbiter")),
    ("s8u08s1f1", CARD("track", "100 m in 12.5 s")), ("s8u08s1f2", CARD("train", "80 km/h for 3 hours")), ("s8u08s1f3", CARD("bike", "150 km at 25 km/h")),
    ("s8u08s1a3", CARD("shoe", "3 km in 45 minutes")), ("v2_s8u08_8_1_01", CARD("car", "120 km in 2 hours")), ("s8u08s1p15", CARD("bike", "5 m/s for 60 s")),
    ("s8u08s1p16", CARD("train", "90 km in 1.5 h")), ("s8u08s1p23", CARD("clock", "Timing a toy car over 1 m")), ("s8u08s1a01", CARD("car", "20 m/s for 2 minutes")),
    ("s8u08s1a02 s8u08s1a03", CARD("car", "A car passes two speed cameras")), ("s8u08s1h01", CARD("ship", "A ferry at 12 m/s")), ("s8u08s1h02", CARDS(("shoe", "Lan, 5 m/s"), ("bike", "Minh, 8 m/s"))),
    # 8.2 Distance–time graphs
    ("s8u08s2r04 s8u08s2r05 s8u08s2p06 s8u08s2p18", LEE), ("s8u08s2r06 s8u08s2r07 s8u08s2p08 s8u08s2p09 s8u08s2p10", CHEETAH),
    ("s8u08s2a02 s8u08s2a03", CYCLIST), ("s8u08s2a3", BUS), ("s8u08s2a2", LG("Time (s)", 50, 10, "Distance (m)", 200, 50, {"pts": [[0, 0], [50, 200]]})),
    ("s8u08s2p14", LG("Time (s)", 10, 2, "Distance (m)", 50, 10, {"pts": [[0, 0], [10, 50]]})), ("s8u08s2p17", LG("Time (s)", 40, 10, "Distance (m)", 120, 20, {"pts": [[0, 0], [40, 120]]})),
    ("s8u08s2f5", CARD("car", "600 m in 30 s")),
    # 8.3 Characteristics of forces
    ("s8u08s3r01", FORCE("ball", ("right", "12 N", 4), ("left", "5 N", 2), shape="ball")), ("s8u08s3r04 s8u08s3a3 s8u08s3a02", CHUTE),
    ("s8u08s3r08 s8u08s3p13", CARD("car", "A car on a motorway")), ("s8u08s3f1", FORCE("sledge", ("right", "pull 50 N", 4), ("left", "friction 20\u00a0N", 2))),
    ("s8u08s3a2", FORCE("cyclist", ("right", "pedal force 120\u00a0N", 3), ("left", "120\u00a0N drag + friction", 3), shape="person")),
    ("s8u08s3p16", FORCE("box", ("right", "25 N", 2), ("left", "40 N", 3))), ("s8u08s3p22 s8u08s3a04", CARD("bike", "A racing cyclist")),
    ("s8u08s3a03", ART("satellite", "a spacecraft in deep space")),
    # 8.4 Turning effect of a force
    ("s8u08s4r04 s8u08s4p03 s8u08s4p04 v2_s8u08_8_4_04 s8u08s4a04", DOOR), ("s8u08s4f1", SEE(30, 2)), ("s8u08s4f5", SEE(200, 1.5)), ("s8u08s4a2", SEE(600, 1)),
    ("s8u08s4p08", SEE(10, 2)), ("s8u08s4p21", SEE(3, 0.4, 1)), ("s8u08s4a01 s8u08s4h02", SEE(400, 1.5)),
    # Unit Tests
    ("s8u08v3Aq01", CARD("map", "A sat-nav")), ("s8u08v3Aq02", ART("sprint", "a sprinter")), ("s8u08v3Aq13 s8u08v3Aq14", FORCE("box", ("right", "push 50 N", 4), ("left", "friction 35\u00a0N", 3))),
    ("s8u08v3Aq17", {"kind": "scene", "h": 290, "boxes": [[20, 236, 440, 10, "#E6D3B3"], [331, 168, 14, 68, "#6B7A90"], [325, 160, 26, 12, "#6B7A90"]], "ovals": [[98, 123, 7, 7, "#222"], [138, 141, 7, 7, "#222"]], "lines": [[60, 112, 328, 234, "#C99A5B", 6], [60, 112, 60, 234, "#C99A5B", 6], [60, 234, 328, 234, "#C99A5B", 6], [36, 112, 36, 234, "#222", 2], [29, 112, 43, 112, "#222", 2], [29, 234, 43, 234, "#222", 2], [102, 112, 142, 130, "#D64545", 16], [338, 190, 338, 226, "#E5484D", 3]], "text": [["h", 20, 174, 18], ["toy car", 176, 92, 17], ["light gate", 402, 180, 17], ["ramp", 150, 212, 17]]}), ("s8u08v3Aq16", {"kind": "scene", "h": 290, "boxes": [[20, 236, 440, 10, "#E6D3B3"], [331, 168, 14, 68, "#6B7A90"], [325, 160, 26, 12, "#6B7A90"]], "ovals": [[98, 123, 7, 7, "#222"], [138, 141, 7, 7, "#222"]], "lines": [[60, 112, 328, 234, "#C99A5B", 6], [60, 112, 60, 234, "#C99A5B", 6], [60, 234, 328, 234, "#C99A5B", 6], [36, 112, 36, 234, "#222", 2], [29, 112, 43, 112, "#222", 2], [29, 234, 43, 234, "#222", 2], [102, 112, 142, 130, "#D64545", 16], [338, 190, 338, 226, "#E5484D", 3]], "text": [["h", 20, 174, 18], ["toy car", 176, 92, 17], ["light gate", 402, 180, 17], ["ramp", 150, 212, 17]]}), ("s8u08v3Aq15", {"kind": "scene", "h": 290, "boxes": [[20, 236, 440, 10, "#E6D3B3"], [331, 168, 14, 68, "#6B7A90"], [325, 160, 26, 12, "#6B7A90"]], "ovals": [[98, 123, 7, 7, "#222"], [138, 141, 7, 7, "#222"]], "lines": [[60, 112, 328, 234, "#C99A5B", 6], [60, 112, 60, 234, "#C99A5B", 6], [60, 234, 328, 234, "#C99A5B", 6], [36, 112, 36, 234, "#222", 2], [29, 112, 43, 112, "#222", 2], [29, 234, 43, 234, "#222", 2], [102, 112, 142, 130, "#D64545", 16], [338, 190, 338, 226, "#E5484D", 3]], "text": [["h", 20, 174, 18], ["toy car", 176, 92, 17], ["light gate", 402, 180, 17], ["ramp", 150, 212, 17]]}), ("s8u08v3Aq18 s8u08v3Aq19 s8u08v3Aq20", SEE(2, 0.3, 1)), ("s8u08v3Aq21p", CARD("robot", "A delivery robot")),
    ("s8u08v3Aq22", CARD("football", "A ball rolling across grass")), ("s8u08v3Bq01", CARD("track", "400 m in 80 s")), ("s8u08v3Bq09 s8u08v3Bq10 s8u08v3Bq11", CARD("bus", "Two bus journeys")),
    ("s8u08v3Bq12 s8u08v3Bq13 s8u08v3Bq14", SEE(400, 1.5)), ("s8u08v3Bq15 s8u08v3Bq16 s8u08v3Bq17", CARD("clock", "Timing a 100 m run")),
    ("s8u08v3Bq18 s8u08v3Bq19 s8u08v3Bq20", SPANNER), ("s8u08v3Bq21p", SEE(2, 0.2, 1)), ("s8u08v3Bq22", CARD("car", "A car braking")),
    ("s8u08v3Bq23", CARD("snail", "A snail")), ("s8u08v3Bq24", CARD("bike", "12 km in 30 minutes")),
    ("s8u08s1p01 s8u08s1p04 s8u08s1p05 s8u08s1p10", CARD("car", "A car journey")), ("s8u08s1p07", CARD("car", "A long car journey")),
    ("s8u08s1p08 s8u08s3p12", CARD("car", "A car pulling away")), ("s8u08s1p09", CARD("car", "A car coming to traffic lights")),
    ("s8u08s1p11 s8u08s1r08 s8u08v3Aq08 s8u08v3Bq02", CARD("car", "A car passes a speed camera")), ("s8u08s1a04", ART("satellite", "a space probe")),
    ("s8u08s2p16", CARDS(("track", "runner A"), ("track", "runner B"))), ("s8u08s2a04", CARD("car", "A car at traffic lights")),
    ("s8u08s3f2", CARD("car", "Two people pushing a car")), ("s8u08s3m2", CHUTE), ("s8u08s3p03 s8u08v3Aq24", ART("truck", "a lorry on a level road")),
    ("v2_s8u08_8_3_03", CARD("football", "A ball thrown upwards")), ("s8u08s3p06", ART("hit", "a bat hits a ball")), ("s8u08s3p07", CARD("book", "A book sliding on a table")),
    ("s8u08s4r01 s8u08s4r07 s8u08s4f2 s8u08s4a1 s8u08s4h01 s8u08v3Aq25", SPANNER), ("s8u08s4p14", ART("switchon", "a light switch", 150)),
]:
    for i in ids.split(): FIGS[i] = f
