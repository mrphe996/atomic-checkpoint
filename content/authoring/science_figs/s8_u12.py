# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 12 Energy resources – question pictures (Dec 2026): the place or machine a question names (power
stations, turbines, solar panels, dams, hospitals, data centres), black and shiny cans in the sun, and the two charts r11 and r21
refer to (none was shown): world energy shares adding to 80% fossil, and the IPCC CO₂ per kWh bars already used in s2p22.
No picture where it would name the resource that is the answer."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s8_u01 import ART, SCENE

SOLAR, WIND = CARD("solar", "Solar panels"), CARD("turbine", "Wind turbines")
COAL, HEALTH = CARD("factory", "A coal power station"), ART("nurse", "a nurse")
DOME = lambda x: [[x, 80, 60, 50, "#222"], [x, 80, 57, 47, "#E8EDF3"], [x, 88, 57, 46, "#E8EDF3"]]   # drawn without smoke
NUCLEAR = SCENE([["@atom", 210, 114, 70]], [["a nuclear power station", 240, 206, 18]], 226, ovals=DOME(210),
                boxes=[[150, 80, 120, 96, "#E8EDF3", "#222"], [270, 120, 92, 56, "#B0BEC5", "#222"]] + [[x, 134, w, 14, "#FFE08A", "#222"] for x, w in ((284, 18), (312, 18), (340, 14))])
COALNUC = SCENE([["@factory", 122, 104, 150], ["@atom", 350, 114, 70]], [["a coal power station", 122, 206, 16], ["a nuclear power station", 358, 206, 16]], 226, ovals=DOME(350),
                boxes=[[290, 80, 120, 96, "#E8EDF3", "#222"], [410, 124, 48, 52, "#B0BEC5", "#222"], [423, 138, 22, 14, "#FFE08A", "#222"]])
DATA = SCENE([], [["a data centre", 240, 206, 18]], 226, boxes=[[x, 24, 60, 150, "#37474F", "#222"] for x in (132, 210, 288)],
             lines=[l for x in (132, 210, 288) for r in range(6) for y in (42 + r * 23,) for l in ([x + 7, y, x + 53, y, "#90A4AE", 12], [x + 12, y, x + 30, y, "#37474F", 3], [x + 42, y, x + 47, y, "#7CFC8A" if (r + x) % 3 else "#FFD54F", 5])])
CRACK = lambda x: [[x, 177, x - 6, 172, "#222", 2], [x - 6, 172, x + 4, 167, "#222", 2], [x + 4, 167, x - 3, 161, "#222", 2], [x + 26, 191, x + 20, 195, "#222", 2], [x + 20, 195, x + 30, 198, "#222", 2], [x + 30, 198, x + 24, 203, "#222", 2]]
FRACK = SCENE([], [["fracking for gas", 240, 230, 18]], 250, boxes=[[30, 14, 420, 66, "#CFE9FB"], [30, 80, 420, 26, "#8D6E63"], [30, 106, 420, 50, "#C9B8A8"], [30, 156, 420, 50, "#7D8A99"]],
              lines=[[120, 80, 142, 24, "#222", 4], [164, 80, 142, 24, "#222", 4], [128, 62, 156, 62, "#222", 3], [134, 44, 150, 44, "#222", 3], [142, 80, 142, 184, "#222", 8], [138, 184, 404, 184, "#222", 8],
                     [142, 82, 142, 184, "#8FD0F5", 3], [142, 184, 402, 184, "#8FD0F5", 3]] + CRACK(210) + CRACK(262) + CRACK(314) + CRACK(366))
MIRROR = lambda x, l, r: [[x, 128, x, 152, "#90A4AE", 3], [x + l[0], l[1], x + r[0], r[1], "#9AD0F5", 7]]
SALT = SCENE([], [["a solar thermal plant at night", 240, 206, 18]], 226, boxes=[[30, 14, 420, 138, "#1F2A4A"], [30, 152, 420, 24, "#5D4E37"], [232, 54, 16, 98, "#B0BEC5", "#222"], [225, 40, 30, 20, "#78909C", "#222"]],
             ovals=[[402, 46, 15, 15, "#FFE9A8"], [395, 41, 14, 14, "#1F2A4A"]] + [[x, y, 2, 2, "#fff"] for x, y in ((80, 40), (150, 62), (300, 34), (190, 30), (340, 70))],
             lines=[l for x in (78, 128, 178) for l in MIRROR(x, (-13, 116), (15, 132))] + [l for x in (302, 352, 402) for l in MIRROR(x, (-15, 132), (13, 116))])
FIRE, CITY, LEAF = CARD("flame", "Wood burning"), CARD("city", "A city"), CARD("leaf", "Biomass")
PIE = {"kind": "pie", "labels": ["oil 31%", "coal 27%", "gas 22%", "nuclear 4%", "renewables 16%"], "values": [31, 27, 22, 4, 16]}
CO2 = {"kind": "barchart", "labels": ["coal", "natural gas", "solar PV", "nuclear", "wind"], "values": [820, 490, 48, 12, 11], "ymax": 900, "step": 150, "ylabel": "CO₂ per kWh over whole life (g)"}
CANS = {"kind": "cans", "items": [{"label": "matt black can", "colour": "#222"}, {"label": "shiny silver can", "colour": "#D9DEE4"}]}
FIGS = {}
for ids, f in [
    # 12.1 Energy and society
    ("s8u12v1k1q s8u12s1r06 s8u12s1p07 s8u12s1p08 s8u12v3Aq06", SOLAR), ("s8u12v1k2q s8u12s1r08 s8u12s1p12", FIRE), ("s8u12v1k6q s8u12s1r04 s8u12s1p11", CITY),
    ("s8u12v1k7q s8u12s1p14", HEALTH), ("s8u12v3Bq25", CARD("wheat", "A modern farm")), ("s8u12v1k4q", CARDS(("house", "homes"), ("factory", "industry"), ("car", "transport"), ("heart", "healthcare"))),
    ("s8u12s1r07 s8u12s1p22 s8u12s1a01", CARD("globe", "World energy use")), ("s8u12s1p05", DATA), ("s8u12v3Aq25", CARD("factory", "A factory")),
    ("s8u12s1p06", CARD("wheat", "A farm")), ("s8u12s1p10", CARD("pan", "Cooking at home")), ("s8u12s1a02", CARD("bulb", "Electricity at home")), ("s8u12s1a03", CARD("battery", "Cells")),
    ("s8u12r11", PIE),
    # 12.2 Non-renewable resources
    ("s8u12v2k3q s8u12s2r03 v2_s8u12_12_2_02 s8u12v3Aq03", COAL), ("s8u12v3Aq21", CARD("newspaper", "A newspaper claim about fracking")), ("s8u12v2k6q", CARDS(("solar", "solar"), ("turbine", "wind"), ("factory", "nuclear"))),
    ("s8u12v2k7q s8u12s2r04 s8u12s2r07 s8u12s2p12 s8u12s2p13 s8u12s2p23 s8u12s2a04 s8u12v3Aq22 s8u12v3Bq23", NUCLEAR), ("s8u12s2r08", FRACK),
    ("s8u12s2p14", CARD("river", "A river beside a power station")), ("s8u12s2a01 s8u12s2a03", COALNUC),
    ("s8u12s2a02", CARD("factory", "A power station")), ("s8u12s2a05 s8u12r21", CO2), ("s8u12v3Aq05", CARD("factory", "Smoke from burning coal")), ("s8u12v3Bq21", CARD("factory", "A gas-fired power station")),
    # 12.3 Renewable resources
    ("s8u12v3k2q s8u12s3r07", SALT), ("s8u12v3k3q s8u12v3k5q", CANS), ("s8u12v3k7q s8u12s3r08 s8u12v3Aq08", LEAF),
    ("s8u12s3r04", CARD("river", "A river valley")), ("s8u12s3p02 s8u12v3Bq22 s8u12v3Aq13 s8u12v3Aq14 s8u12v3Bq15 s8u12v3Bq16 s8u12v3Bq17 s8u12v3Bq18", WIND),
    ("s8u12s3p01", CARD("sun", "Sunshine for a solar thermal plant")), ("s8u12s3r05 v2_s8u12_12_3_03 s8u12s3p11 s8u12s3p12 s8u12v3Aq15 s8u12v3Aq16 s8u12v3Aq17 s8u12v3Aq18", SOLAR),
    ("s8u12s3a01", SCENE([["@strongwinds", 122, 90, 140], ["@sunny", 358, 90, 140]], [["strong winds", 122, 186, 18], ["sunny days", 358, 186, 18]], 210)), ("s8u12s3a02 s8u12r32", CARDS(("solar", "solar panels"), ("turbine", "wind turbines"))),
    ("s8u12s3a03", CARD("bottle", "An 'eco' bottle")), ("s8u12v3Aq19 s8u12v3Aq20", CARD("school", "A school's energy plans")), ("s8u12v3Aq23", CARD("wheat", "Crops for biofuel")),
    ("s8u12v3Aq24 s8u12s3p18", ART("hydroelectric", "a hydroelectric dam")), ("s8u12v3Bq19 s8u12v3Bq20", CARDS(("sun", "sunny"), ("turbine", "windy"), ("river", "a fast river"))),
    ("s8u12v3Bq24", CARD("flame", "Burning wood")),
    ("s8u12v3Bq06", SCENE([], [["solar thermal panels on a roof", 240, 206, 18]], 226, boxes=[[140, 104, 200, 72, "#FFF3DC", "#222"], [222, 128, 34, 48, "#8D6E63", "#222"], [160, 122, 34, 26, "#BFE3FF", "#222"],
        [286, 122, 34, 26, "#BFE3FF", "#222"], [124, 36, 232, 68, "#B5651D", "#222"], [176, 46, 128, 48, "#1F2933", "#222"]], lines=[[188, y, 292, y, "#C46A2B", 3] for y in (53, 87)] + [[x, 53, x, 87, "#C46A2B", 3] for x in (194, 212, 230, 248, 266, 284)])),
    ("s8u12v1k3q", CARDS(("sun", "the Sun"), ("flame", "a fuel"))), ("s8u12s1p18", SOLAR), ("s8u12s3p03 s8u12s3a04", WIND), ("s8u12v2k2q s8u12v2k4q s8u12s2r01 s8u12s2p05", COAL),
    ("s8u12s2p11", NUCLEAR), ("s8u12s3r02", CARDS(("solar", "solar"), ("turbine", "wind"), ("river", "hydroelectric"))), ("s8u12s3p10", CARD("newspaper", "An advert")),
]:
    for i in ids.split(): FIGS[i] = f
