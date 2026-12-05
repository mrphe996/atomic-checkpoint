# -*- coding: utf-8 -*-
"""Science Stage 8 · Unit 13 Weather and Climate – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 13.1 Climate and weather
AT["13.1"] = {"s8u13v1k1": 43.8, "s8u13v1k2": 58.6, "s8u13v1k3": 100.2, "s8u13v1k4": 129.9, "s8u13v1k5": 176.8, "s8u13v1k6": 192.9, "s8u13v1k7": 219.7}
QS["13.1"] = {
    "s8u13v1k1": cloze("s8u13v1k1q", "O1", "Complete the sentence about weather.", "Weather is the {0} state of the atmosphere in a specific area. It can change from {1} to day.",
                       [["temporary", "short-term", "current"], ["day"]], "Weather is not the long-term pattern.", "Weather = temporary, day to day; climate = long-term averages."),
    "s8u13v1k2": mt("s8u13v1k2q", "M", "O1", "Match each weather instrument to what it measures.",
                    [("thermometer", "temperature"), ("rain gauge", "rainfall"), ("hygrometer", "humidity"), ("anemometer", "wind speed"), ("wind vane", "wind direction")],
                    hint="Anemo- means wind.", reason="Meteorologists use many instruments to collect weather data."),
    "s8u13v1k3": mt("s8u13v1k3q", "M", "O2", "Match each climate zone to its climate.",
                    [("equatorial", "warm all year with lots of rain"), ("tropical", "clear and warm"), ("temperate", "four seasons, rain all year, snow in winter"), ("polar", "freezing; the snow never melts")],
                    hint="The zones are bands from the equator to the poles.", reason="Climate zones depend on distance from the equator."),
    "s8u13v1k4": mc("s8u13v1k4q", "M", "O1", "In a temperate city, January averages 4 °C. One January day reaches 15 °C. Does this change the city's climate?",
                    ("No – one day is weather; climate is the average over decades.", "Yes, exactly – a single warm day does not change a 30-year average."),
                    [("Yes – the climate is now warmer.", "Climate is based on averages over many years, not one day."), ("Yes – January is now summer.", "One warm day does not change the season."),
                     ("It depends on the wind.", "Climate is about long-term averages, not one day's conditions.")],
                    hint="Climate graphs use readings from thirty years.", reason="Weather is day to day; climate is the long-term pattern.", skill="Data"),
    "s8u13v1k5": ex("s8u13v1k5q", "H", "O2", "Explain how the torch model shows why the poles are colder than the equator.",
                    [("at an angle the same light/energy spreads over a bigger area", ["spread|bigger area|larger area|angle"]), ("near the poles the Sun's rays arrive at a low angle, so less energy per area / colder", ["pole|low angle|less energy|colder|cold"])],
                    "The tilted torch spreads the same light over a bigger area, so each square gets less. Near the poles the Sun's rays arrive at a low angle, so their energy is spread out and it is colder.",
                    hint="Compare the two patches of light.", need=2),
    "s8u13v1k6": fill("s8u13v1k6q", "O2", "The further a place is from the equator, the ______ its climate.", ["cooler", "colder", "cold", "cool"],
                      "Think of the poles.", "Further from the equator → the rays are spread out → cooler climate.", mis=[(["warmer", "hotter"], "The equator is hottest; it gets cooler towards the poles.")]),
    "s8u13v1k7": fill("s8u13v1k7q", "O2", "Name one of the four main factors that affect climate.", ["latitude", "/latitude|altitude|relief|water mass|height|distance from the equator|mountain|near the sea|ocean|large body of water/i"],
                      "Think: distance from the equator, height, landscape, water.", "Latitude, altitude, relief and water mass all affect climate."),
}

# ---------------------------------------------------------------- 13.2 Earth's climate cycles and climate change
AT["13.2"] = {"s8u13v2k1": 15.4, "s8u13v2k2": 30.3, "s8u13v2k3": 45.5, "s8u13v2k4": 78.2, "s8u13v2k5": 90.6, "s8u13v2k6": 127.2, "s8u13v2k7": 158.1}
QS["13.2"] = {
    "s8u13v2k1": fill("s8u13v2k1q", "O3", "What are the cold periods in Earth's history called?", ["ice ages", "ice age", "glacials", "glacial periods"],
                      "There have been five major ones.", "Cold periods are ice ages – and we are in the fifth."),
    "s8u13v2k2": mt("s8u13v2k2q", "M", "O3", "Match each period to what happens.",
                    [("glacial", "colder; glaciers spread and sea levels fall"), ("interglacial", "warmer; ice melts and sea levels rise")],
                    hint="Inter- means between.", reason="An ice age has colder glacials and warmer interglacials."),
    "s8u13v2k3": mt("s8u13v2k3q", "M", "O3", "Match each piece of evidence to what it is.",
                    [("glacial erratics", "rocks carried far from home by glaciers"), ("moraines", "piles of rock left by melting glaciers"), ("ice cores", "ancient ice that records past climates")],
                    hint="Erratic means wandering.", reason="Rocks, ice cores, sediments and tree rings all record past climates.", skill="Knowledge"),
    "s8u13v2k4": fill("s8u13v2k4q", "O4", "At Mauna Loa, carbon dioxide was about 317 ppm in 1960 and 414 ppm in 2020. By how much did it rise, in ppm?", [value(97, "ppm", "parts per million")],
                      "414 − 317", "414 − 317 = 97 ppm, mainly from burning fossil fuels.", mis=[([value(731)], "Subtract, do not add.")], skill="Data"),
    "s8u13v2k5": mc("s8u13v2k5q", "M", "O4", "PREDICT: two jars stand under the same lamp. One is open; the other has a clear lid. Which jar will warm up more?",
                    ("the jar with the lid", "Yes – it reached 33 °C, the open jar only 26 °C."), [("the open jar", "Warm air escapes from the open jar."), ("both the same", "The lid makes a difference."),
                                                                                              ("neither will warm up", "The lamp warms both jars.")],
                    hint="What does the lid stop?", reason="The lid traps the warm air, like a greenhouse.", skill="Prediction"),
    "s8u13v2k6": ex("s8u13v2k6q", "H", "O4", "Explain the result and link it to greenhouse gases.",
                    [("light passes in, but the lid stops warm air escaping / traps heat", ["trap|escap|lid|stop"]), ("greenhouse gases let sunlight in but trap heat that Earth gives off", ["greenhouse|carbon dioxide|methane|atmosphere"])],
                    "Light passes through the lid and warms the jar, but the lid stops the warm air escaping, so heat builds up. Greenhouse gases let sunlight in but trap some of the heat Earth gives off, keeping it warmer.",
                    hint="What does the lid act like?", need=2),
    "s8u13v2k7": fill("s8u13v2k7q", "O4", "Name one greenhouse gas.", ["carbon dioxide", "methane", "CO2", "water vapour", "water vapor"],
                      "One comes from burning fuels; one from farm animals.", "Carbon dioxide and methane are greenhouse gases."),
}
