# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 1 Introducing Science – question pictures (Dec 2026).
Rule: the picture sets the scene (the set-up, the data, the symbol, the apparatus); it never names the answer.
Hazard symbols that a question asks about are shown with letters (blank) instead of their names."""

def CARD(icon, t, d=None):
    return {"kind": "sciCards", "cards": [dict({"icon": icon, "t": t}, **({"d": d} if d else {}))]}


def CARDS(*cs):
    return {"kind": "sciCards", "cards": [{"icon": i, "t": t} for i, t in cs]}


def HZ(*keys, blank=True):
    return {"kind": "sciHazards", "only": list(keys), "blank": blank}


def BARS(labels, values, ymax, step, ylabel, xlabel=""):
    return {"kind": "barchart", "labels": labels, "values": values, "ymax": ymax, "step": step, "ylabel": ylabel, "xlabel": xlabel}


AREAS = {"kind": "sciAreas"}
GLASS = {"kind": "sciGlass"}
IMPACT = {"kind": "sciImpact"}
ENERGY = {"kind": "sciEnergy"}
JOBS = {"kind": "sciJobs"}
TIMELINE = {"kind": "sciTimeline"}
APPARATUS = {"kind": "sciApparatus"}
CHOOSE = {"kind": "sciChoose"}
GREEN = {"kind": "sciGreenhouse"}
HEAT = {"kind": "heating", "thermometer": True}
CO2 = {"kind": "linegraph", "x": {"min": 1960, "max": 2020, "step": 10, "label": "Year"}, "y": {"min": 300, "max": 420, "step": 20, "label": "CO2 in air (parts per million)"},
       "series": [{"pts": [[1960, 317], [1970, 326], [1980, 339], [1990, 354], [2000, 370], [2010, 390], [2020, 414]]}]}
CYCLE = {"kind": "sciCycle", "title": "Scientific enquiry", "steps": ["Observe", "Ask a question", "Hypothesis", "Plan a fair test", "Collect data", "Conclude"]}

FIGS = {
    # 1.1 What is science?
    "u1s1r1": JOBS, "u1s1r2": AREAS, "u1s1r3": AREAS, "u1s1r5": GLASS, "u1s1r6": TIMELINE,
    "u1s1p02": AREAS, "u1s1p03": AREAS, "u1s1p10": AREAS, "u1s1p18": AREAS, "u1s1a3": AREAS,
    "u1s1p04": CARDS(("bottle", "Plastic bottle"), ("leaf", "Cotton plant")),
    "u1s1p05": GREEN, "u1s1p09": JOBS, "u1s1p12": ENERGY, "u1s1p16": GLASS, "u1s1p17": IMPACT, "u1s1p23": GLASS, "u1s1a1": IMPACT,
    # 1.2 How do we do science?
    "u1s2r2": CYCLE, "u1s2p01": CYCLE,
    "u1s2r3": HEAT, "u1s2a1": HEAT,
    "u1s2r7": BARS(["Before training", "After training"], [21, 15], 25, 5, "Race time (s)"),
    "v2_s7u01_1_2_03": {"kind": "sciVars", "title": "Mia's bounce test", "change": "size of the ball", "measure": "height of the bounce", "same": ["?"], "ic": ["question", "ruler"]},
    "v2_s7u01_1_2_04": BARS(["Try 1", "Try 2", "Try 3"], [12, 13, 31], 35, 5, "Time (s)"),
    "u1s2a2": BARS(["1", "2", "3", "4", "5"], [12.1, 12.3, 15.8, 12.2, 12.0], 18, 2, "Time (s)", "Repeat"),
    "u1s2a3": BARS(["1", "2", "3", "4"], [12.1, 12.3, 12.2, 12.0], 14, 2, "Time (s)", "Repeat"),
    "u1s2p11": CARDS(("thermo", "Thermometer"), ("ruler", "Ruler"), ("scales", "Balance"), ("clock", "Stopwatch")),
    "u1s2p18": {"kind": "sciModels"},
    "u1s2a4": CARD("satellite", "Weather forecast", "made by a computer model"),
    # 1.3 Working in the laboratory
    "u1s3r2": HZ("flammable", "corrosive", "toxic", "harmful", "environment", "health", blank=False),
    "u1s3r3": CARD("tubeAt", "Heating a test tube"),
    "u1s3r4": APPARATUS, "u1s3p07": APPARATUS,
    "u1s3r5": CHOOSE, "u1s3p12": CHOOSE, "u1s3a4": CHOOSE,
    "u1s3r6": HZ("corrosive"), "u1s3r8": HZ("flammable", "harmful"),
    "u1s3p02": HZ("flammable"), "u1s3p03": HZ("corrosive"), "u1s3p05": HZ("environment"),
    "u1s3p04": CARD("nolabel", "A bottle on the bench"),
    "u1s3p06": CARD("cup", "A drink on the lab bench"),
    "u1s3a1": HEAT,
    "u1s3a2": {"kind": "cylinder", "min": 0, "max": 20, "minor": 2, "major": 10, "value": 13, "unit": "cm³"},
    "u1s3a3": HZ("flammable", "corrosive", "toxic", blank=False),
    "u1s3a5": HZ("corrosive", "harmful"),
    "v2_s7u01_1_3_05": CARD("flask", "An unknown gas in a test tube"),
    # 1.4 Using science
    "u1s4r3": IMPACT, "u1s4r6": TIMELINE,
    "u1s4r8": CARD("cloudrain", "Heavy rain and floods"),
    "u1s4p02": CARD("car2", "A driverless car"), "u1s4a1": CARD("car2", "A driverless car"),
    "u1s4p03": ENERGY,
    "u1s4p04": CARD("pill", "Antibiotics"),
    "u1s4p05": CARD("phone", "Using a phone online"), "u1s4p06": CARD("phone", "A hurtful message online"),
    "u1s4p08": CARD("wheat", "Crops sprayed on a farm"),
    "u1s4p11": CARD("scanner", "A hospital scanner"),
    "u1s4p13": CARD("report", "A scientific report"),
    "u1s4p14": CARD("bottle", "Plastic bottles"),
    "u1s4p12": CARD("pill", "Medicines for cancer"), "u1s4p15": CARD("phone", "A website selling a skin cream"),
    "u1s4a4": {"kind": "pie", "labels": ["Solar now", "Other sources"], "values": [20, 80]},
    "u1s4a5": CO2,
}

FRUIT = {"kind": "ctable", "cols": ["Fruit", "Apple", "Banana", "Mango", "Grapes"], "rows": [["Students", "12", "8", "6", "4"]]}
FIGS.update({   # Unit Tests A and B
    "s7u01v3Aq02": CARD("cloudrain", "Weather and climate"),
    "s7u01v3Aq04": CARD("plant", "Bean plants", "each given a different amount of fertiliser"),
    "s7u01v3Aq05": {"kind": "sciTare", "g": 50.0},
    "s7u01v3Aq06": HZ("flammable"),
    "s7u01v3Aq07": {"kind": "cylinder", "min": 0, "max": 50, "minor": 1, "major": 10, "value": 25, "unit": "cm³"},
    "s7u01v3Aq20": CARD("tubeAt", "Heating a liquid in a test tube"),
    "s7u01v3Aq23": JOBS,
    "s7u01v3Aq24": CARD("phone", "Mobile phones"),
    "s7u01v3Aq25": {"kind": "ctable", "cols": ["", "1st", "2nd", "3rd"], "rows": [["Ana", "6.1 cm", "6.2 cm", "6.1 cm"], ["Ben", "5.0 cm", "6.8 cm", "7.4 cm"]], "side": True},
    "s7u01v3Bq01": CARD("flask", "Substances reacting in a flask"),
    "s7u01v3Bq02": CARD("planet", "Stars and planets"),
    "s7u01v3Bq06": HZ("corrosive"),
    "s7u01v3Bq07": CARD("beaker", "Water in a beaker"),
    "s7u01v3Bq12": FRUIT, "s7u01v3Bq13": FRUIT,
    "s7u01v3Bq14": {"kind": "sciMeniscus", "v": 36},
    "s7u01v3Bq16": {"kind": "sciVars", "title": "Mina's stain test", "change": "type of washing powder", "measure": "how clean the cloth is", "same": ["?"], "ic": ["question", "magnifier"]},
    "s7u01v3Bq19": HEAT,
    "s7u01v3Bq20": CARD("hairflame", "Long hair near a Bunsen flame"),
    "s7u01v3Bq21": {"kind": "sciModels"},
    "s7u01v3Bq23": CARD("bottle", "Plastic"),
    "s7u01v3Bq24": CARD("plant", "One plant grown with music"),
    "s7u01v3Bq25": CARD("cup", "Food and drink in the lab"),
})
