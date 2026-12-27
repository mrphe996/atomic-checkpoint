# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 13 Climate – question pictures (Dec 2026): the torch/sunlight-angle model where the question asks how the
model works, the Mauna Loa CO₂ graph (already in s2p23) for the questions that need its data (r21: 354 -> 414 ppm), ice cores,
tree rings, weather stations and places. No picture names an instrument, a zone or a factor that is the answer."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s8_u01 import ART, SCENE

MAUNA = {"kind": "linegraph", "x": {"min": 1960, "max": 2020, "step": 10, "label": "Year"}, "y": {"min": 300, "max": 430, "step": 20, "label": "CO₂ (parts per million)"},
         "series": [{"pts": [[1960, 317], [1970, 326], [1980, 339], [1990, 354], [2000, 370], [2010, 390], [2020, 414]], "label": "Mauna Loa"}]}
def CORE(x0, x1, r, text, more=()):
    """an ice core lying down: layers and air bubbles; more = ovals beside it"""
    n = lambda f: round(x0 + (x1 - x0) * f)
    return SCENE([], text, 214, boxes=[[x0, 95 - r, x1 - x0, 2 * r, "#DDF1FC"]] + [[n(a), 95 - r, round((x1 - x0) * w), 2 * r, "#BFE3F7"] for a, w in ((.14, .1), (.36, .06), (.56, .12), (.8, .06))],
                 ovals=[[x0, 95, 13, r + 1.5, "#222"], [x0 + 3, 95, 13, r - 1, "#DDF1FC"], [x1, 95, 13, r + 1.5, "#222"], [x1, 95, 10.5, r - 1.5, "#EEF9FF"]]
                 + [o for a, d in ((.09, -14), (.2, 12), (.3, -8), (.42, 18), (.5, -20), (.62, 4), (.72, -16), (.78, 16), (.86, -4)) for o in ([n(a), 95 + d, 4.5, 4.5, "#6FA9C9"], [n(a), 95 + d, 3, 3, "#fff"])] + list(more),
                 lines=[[x0, 95 - r, x1, 95 - r, "#222", 3], [x0, 95 + r, x1, 95 + r, "#222", 3]])
RINGS = lambda x: [[x, 95, 74, 70, "#222"], [x, 95, 71, 67, "#7B5236"]] + [o for r in (62, 56, 42, 38, 33, 19, 14, 6) for o in ([x, 95, r, r - 3, "#9C6B3C"], [x, 95, r - 2, r - 5, "#EBCB98"])]
ICE = CORE(110, 360, 36, [["an ice core drilled in Antarctica", 240, 186, 18]])
TOWN = lambda x: [[x, 62, 24, 56, "#B0BEC5", "#222"], [x + 24, 40, 28, 78, "#7FB3E8", "#222"], [x + 52, 72, 24, 46, "#C7B9A6", "#222"]]
COAST = SCENE([], [["a city on the coast", 122, 194, 17], ["a city inland", 358, 194, 17]], 214, boxes=[[20, 18, 204, 100, "#D6ECFB"], [20, 118, 100, 50, "#3D7FD9"], [120, 118, 104, 50, "#9CCC65"],
              [256, 18, 204, 100, "#D6ECFB"], [256, 118, 204, 50, "#9CCC65"]] + TOWN(134) + TOWN(320), lines=[[a, y, b, y, "#fff", 3] for a, y, b in ((34, 132, 58), (74, 132, 98), (50, 150, 74), (88, 150, 110))])
STATION = CARD("thermo", "A school weather station")
SAT = CARD("satellite", "A weather satellite")
FIGS = {}
for ids, f in [
    # 13.1 Weather and climate
    ("s8u13v1k4q", CARD("city", "A temperate city in January")), ("s8u13v1k5q", {"kind": "sciSunAngle"}), ("s8u13s1r03", CARD("cloudrain", "Monthly rainfall")),
    ("s8u13s1r07", CARD("sun", "Death Valley")), ("v2_s8u13_13_1_02", CARD("ice", "A very cold winter")), ("s8u13s1p15", CARD("thermo", "A record hot day")),
    ("s8u13s1a01", COAST), ("s8u13s1a02 s8u13v3Aq11 s8u13v3Bq04", CARD("mountain", "Climbing a mountain")),
    ("s8u13s1a03 s8u13v3Bq24", SAT), ("s8u13v3Bq03", ART("satellite", "a weather satellite")), ("s8u13s1h02 s8u13v3Aq16 s8u13v3Aq17", STATION), ("s8u13v3Aq09", CARDS(("city", "Quito"), ("city", "Guayaquil"))),
    ("s8u13v3Bq09 s8u13v3Bq10 s8u13v3Bq11", CARD("city", "Climate data for a city")),
    # 13.2 Climate change
    ("s8u13v2k4q s8u13r21", MAUNA), ("s8u13s2a03", {"kind": "linegraph", "x": {"min": 1950, "max": 2020, "step": 10, "label": "Year"}, "y": {"min": 300, "max": 440, "step": 20, "label": "CO₂ (parts per million)"}, "series": [{"pts": [[1960, 317], [1970, 326], [1980, 339], [1990, 354], [2000, 370], [2010, 390], [2020, 414]], "names": ["317", "326", "339", "354", "370", "390", "414"]}, {"pts": [[1994, 392]], "line": False, "dots": False, "label": "Mauna Loa", "c": "#0149AF"}]}), ("s8u13s2a05", {"kind": "linegraph", "x": {"min": 1950, "max": 2020, "step": 10, "label": "Year"}, "y": {"min": 300, "max": 440, "step": 20, "label": "CO₂ (parts per million)"}, "series": [{"pts": [[1960, 317], [1970, 326], [1980, 339], [1990, 354], [2000, 370], [2010, 390], [2020, 414]], "names": ["317", "326", "339", "354", "370", "390", "414"]}, {"pts": [[1994, 392]], "line": False, "dots": False, "label": "Mauna Loa", "c": "#0149AF"}]}), ("s8u13v2k5q s8u13v2k6q", CARD("jug", "Two jars under the same lamp")),
    ("s8u13s2r04", CARDS(("factory", "burning fuels"), ("car", "transport"))), ("s8u13s2r05", CARD("thermo", "Global temperature over time")),
    ("v2_s8u13_13_2_04", CARD("factory", "Rising carbon dioxide")), ("s8u13s2p08 s8u13s2a01 s8u13v3Aq18 s8u13v3Aq19 s8u13v3Aq20", ICE), ("s8u13s2a02", CARD("mountain", "Mauna Loa observatory")),
    ("s8u13s2a04", CARD("thermo", "Today's warming")), ("s8u13s2h02", CORE(46, 206, 30, [["ice cores", 126, 186, 18], ["tree rings", 358, 186, 18]], RINGS(358))), ("s8u13v3Aq24", ART("deforestation", "a forest being cut down")),
    ("s8u13v3Bq15 s8u13v3Bq16 s8u13v3Bq17 s8u13v3Bq18", CARD("sun", "Painted tiles in sunlight")),
    ("s8u13v3Bq19 s8u13v3Bq20", SCENE([], [["rings in an old tree", 240, 186, 18]], 214, ovals=RINGS(240))), ("s8u13v3Bq21", ART("mountain", "snow near the top of Mount Kilimanjaro", 170)), ("s8u13v3Bq25", CARD("house", "A household")),
    ("s8u13s1p01 s8u13v1k1q v2_s8u13_13_1_01", CARD("cloudrain", "Today's weather")), ("s8u13s1r05 s8u13s1r06 s8u13v1k7q s8u13s1p07 s8u13s1p08 s8u13s1p09 s8u13s1p10 s8u13v1k6q s8u13s2p14", CARD("globe", "The Earth")),
    ("s8u13s1p03", SAT), ("s8u13s1r08", CARD("thermo", "A very hot day in the cold season")), ("s8u13s1a04", STATION), ("s8u13s2p15", CARD("factory", "Greenhouse gas emissions")),
]:
    for i in ids.split(): FIGS[i] = f
