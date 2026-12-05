# -*- coding: utf-8 -*-
"""Science Stage 7 · Unit 2 Measurements – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 2.1 Physical quantities
O = "O1"
AT["2.1"] = {"s7u02v1k1": 60.4, "s7u02v1k2": 99.7, "s7u02v1k3": 108.4, "s7u02v1k4": 139.2, "s7u02v1k5": 179.7, "s7u02v1k6": 189.7, "s7u02v1k7": 206.4}
QS["2.1"] = {
    "s7u02v1k1": ex("s7u02v1k1q", "H", O, "A running track is exactly the same length all around the world. Explain why measurements must be made in standard units.",
                    [("so measurements can be compared", ["compar|same|everywhere|fair"]), ("e.g. athletes from different countries / world records", ["record|countr|athlete|world|other people"])],
                    "Standard units mean a metre is the same everywhere, so we can compare measurements fairly, such as times of athletes from different countries, and keep world records.",
                    hint="What could we not do if every country used its own units?", need=2),
    "s7u02v1k2": mt("s7u02v1k2q", "M", O, "Match each person to the measurement they make.",
                    [("pharmacist", "5 millilitres of medicine"), ("baker", "250 grams of flour"), ("nurse", "a temperature of 38.5 °C"), ("race official", "a sprint time of 10.52 seconds")],
                    hint="Volume, mass, temperature, time: who needs which?", reason="Every measurement is a number and a unit."),
    "s7u02v1k3": mc("s7u02v1k3q", "M", O, "Which of these four measurements is already given in an SI unit?",
                    ("10.52 seconds", "Yes – the second is the SI unit of time."),
                    [("250 grams", "The SI unit of mass is the kilogram, not the gram."), ("5 millilitres", "The SI unit of volume is the cubic metre."),
                     ("38.5 °C", "The SI unit of temperature is the kelvin.")],
                    hint="SI units: metre, kilogram, second, kelvin, ampere.", reason="Only the second is an SI base unit here; grams, millilitres and °C are everyday units.", skill="Reasoning"),
    "s7u02v1k4": cloze("s7u02v1k4q", O, "Complete the sentences.",
                       "'The car is very fast' is a {0} observation, because it is described in words. 'The car travels 30 metres in 2 seconds' is a {1} observation, because it uses numbers.",
                       [["qualitative"], ["quantitative"]], "Quality = words; quantity = numbers.", "Words → qualitative; numbers from measuring → quantitative.",
                       mis=[(["quantitative"], "Described in words only, so it is qualitative.")], skill="Application"),
    "s7u02v1k5": cloze("s7u02v1k5q", O, "Complete the sentences about the cubit.",
                       "A cubit was the length from the {0} to the tip of the longest finger. It was not a standard unit, because people's {1} are not all the same size.",
                       [["elbow"], ["arms", "arm", "bodies", "body"]], "Which body part does the cubit start from?", "A cubit is elbow to fingertip, and arms differ, so cubits differ from person to person."),
    "s7u02v1k6": fill("s7u02v1k6q", O, "Length, mass, time and temperature can all be measured. What do scientists call them? (two words)", ["physical quantities", "physical quantity"],
                      "They are things in the physical world that can be measured.", "Something in the physical world that can be measured is a physical quantity.",
                      mis=[(["SI units", "units"], "Units are what we measure them in (metre, kilogram…). The things measured are physical quantities.")]),
    "s7u02v1k7": mt("s7u02v1k7q", "M", O, "Match each physical quantity to its SI unit.",
                    [("length", "metre"), ("mass", "kilogram"), ("time", "second"), ("temperature", "kelvin"), ("electric current", "ampere")],
                    hint="Careful: the SI unit of mass is not the gram, and of temperature is not °C.", reason="SI units: metre, kilogram, second, kelvin, ampere."),
}

# ---------------------------------------------------------------- 2.2 Measuring length
O2, O3 = "O2", "O3"
AT["2.2"] = {"s7u02v2k1": 36.5, "s7u02v2k2": 75.5, "s7u02v2k3": 106.4, "s7u02v2k4": 116.3, "s7u02v2k5": 155.0, "s7u02v2k6": 193.6, "s7u02v2k7": 230.5}
QS["2.2"] = {
    "s7u02v2k1": cloze("s7u02v2k1q", O2, "Complete the conversions.", "1 km = {0} m. 1 m = {1} cm. 1 cm = {2} mm.",
                       [["1000", "1 000", "1,000"], ["100"], ["10"]], "Kilo means a thousand; centi means a hundredth; milli means a thousandth.", "1 km = 1000 m; 1 m = 100 cm; 1 cm = 10 mm."),
    "s7u02v2k2": mt("s7u02v2k2q", "M", O2, "Match each job to the best instrument.",
                    [("the width of a pin", "vernier calipers"), ("the size of your waist", "soft tape measure"), ("the length of a sports field", "measuring wheel"), ("the length of a pen", "30 cm rule")],
                    hint="Small, curved, long or short?", reason="The instrument must match the job: tiny → calipers, curved → soft tape, very long → wheel, short → rule.", skill="Application"),
    "s7u02v2k3": mc("s7u02v2k3q", "M", O2, "Two students read the same pencil: one says 19.8 cm, the other 20.0 cm. The first student looked at the scale from the side. What went wrong?",
                    ("A parallax error: the eye was not directly above the mark.", "Yes – always look vertically down at the mark."),
                    [("The rule was too short.", "The rule was long enough; the problem was the angle of the eye."), ("The pencil changed length.", "The pencil is the same – only the reading changed."),
                     ("The rule did not start at zero.", "Both used the same rule; reading from the side causes the error.")],
                    hint="Where should your eye be when you read a scale?", reason="Reading from an angle gives a parallax error.", skill="Reasoning"),
    "s7u02v2k4": mc("s7u02v2k4q", "M", O3, "PREDICT: how can you find the thickness of ONE sheet of paper with a ruler?",
                    ("Measure a stack of 100 identical sheets, then divide by 100.", "Yes – the stack is thick enough to read on the ruler."),
                    [("Measure one sheet very carefully.", "One sheet is far too thin for the ruler's smallest marks."), ("Fold one sheet in half and measure it.", "Two layers are still far too thin to read."),
                     ("It cannot be done with a ruler.", "It can – think of measuring many sheets together.")],
                    hint="How could you make the length big enough to read?", reason="Measuring many and dividing makes a tiny length measurable.", skill="Prediction"),
    "s7u02v2k5": fill("s7u02v2k5q", O3, "A stack of 200 identical sheets of card is 18 mm thick. How thick is one sheet, in mm?", [value(0.09, "mm", "millimetres")],
                      "Divide the thickness of the stack by the number of sheets.", "18 mm ÷ 200 = 0.09 mm.", mis=[([value(3600)], "Divide, do not multiply: 18 ÷ 200."), ([value(0.9)], "Check the division: 18 ÷ 200 = 0.09.")], skill="Application"),
    "s7u02v2k6": fill("s7u02v2k6q", O3, "Clip Y is measured three times: 4.1 cm, 4.3 cm and 41.0 cm. Leave out the outlier. What is the average length, in cm?", [value(4.2, "cm")],
                      "Which reading is obviously wrong? Average the other two.", "41.0 cm is an outlier. (4.1 + 4.3) ÷ 2 = 4.2 cm.",
                      mis=[([value(16.47), value(16.5)], "Leave out the outlier (41.0 cm) first."), ([value(8.4)], "Now divide by 2.")], skill="Data"),
    "s7u02v2k7": mt("s7u02v2k7q", "M", O3, "Match each dartboard to how good the throws are.",
                    [("all close together, near the centre", "accurate and precise"), ("all close together, far from the centre", "precise but not accurate"), ("spread out, far from the centre", "neither accurate nor precise")],
                    hint="Accurate = near the centre (true value); precise = close to one another.", reason="Accuracy is about the target; precision is about the grouping."),
}

# ---------------------------------------------------------------- 2.3 Area
O4 = "O4"
AT["2.3"] = {"s7u02v3k1": 20.9, "s7u02v3k2": 31.8, "s7u02v3k3": 43.0, "s7u02v3k4": 53.0, "s7u02v3k5": 69.2, "s7u02v3k6": 75.0, "s7u02v3k7": 94.4}
QS["2.3"] = {
    "s7u02v3k1": mt("s7u02v3k1q", "M", O4, "Match each rectangle to its area.",
                    [("4 cm by 5 cm", "20 cm²"), ("10 cm by 10 cm", "100 cm²"), ("2 m by 3 m", "6 m²"), ("8 cm by 15 cm", "120 cm²")],
                    hint="Area of a rectangle = base × height. Keep the units.", reason="Multiply base by height; cm × cm = cm², m × m = m²."),
    "s7u02v3k2": fill("s7u02v3k2q", O4, "A phone screen is 15 cm long and 7 cm high. What is its area, in cm²?", [value(105, "cm²", "cm2", "square centimetres", "sq cm")],
                      "Area = base × height.", "15 × 7 = 105 cm².", mis=[([value(44)], "That is the perimeter. For area, multiply: 15 × 7."), ([value(22)], "Multiply, do not add: 15 × 7.")], skill="Application"),
    "s7u02v3k3": cloze("s7u02v3k3q", O4, "Complete the conversion.", "1 m = 100 cm, so 1 m² = 100 × 100 = {0} cm². So 3 m² = {1} cm².",
                       [["10000", "10 000", "10,000"], ["30000", "30 000", "30,000"]], "Square the length factor: 100 × 100.", "1 m² = 10 000 cm², so 3 m² = 30 000 cm².",
                       mis=[(["100", "300"], "For area, square the factor: 100 × 100, not just 100.")]),
    "s7u02v3k4": mc("s7u02v3k4q", "M", O4, "PREDICT: a leaf is not a rectangle. How could you find its area with 1 cm squared paper?",
                    ("Draw round it and count the squares it covers.", "Yes – each square is 1 cm², so counting squares gives the area."),
                    [("Measure its length and width and multiply.", "That only works for rectangles – a leaf would be overestimated."), ("Weigh it on a balance.", "That measures mass, not area."),
                     ("Measure round the edge with a string.", "That measures the perimeter, not the area.")],
                    hint="Each square on the paper has an area of 1 cm².", reason="Counting 1 cm² squares inside the outline estimates the area.", skill="Prediction"),
    "s7u02v3k5": mt("s7u02v3k5q", "M", O4, "Match each area to the best unit.",
                    [("a postage stamp", "cm²"), ("a football pitch", "m²"), ("a country", "km²"), ("the head of a pin", "mm²")],
                    hint="Use a unit that gives a sensible number.", reason="Small areas → mm² or cm²; rooms and pitches → m²; countries → km².", skill="Application"),
    "s7u02v3k6": fill("s7u02v3k6q", O4, "Another leaf covers 15 whole squares, 9 squares more than half and 6 squares less than half. Each square is 1 cm². Estimate its area, in cm².", [value(24, "cm²", "cm2", "square centimetres")],
                      "Count whole squares and more-than-half squares; ignore less-than-half ones.", "15 + 9 = 24 cm² (the 6 small pieces are ignored).",
                      mis=[([value(30)], "Ignore the squares that are less than half covered."), ([value(15)], "Also count the squares that are more than half covered.")], skill="Application"),
    "s7u02v3k7": ex("s7u02v3k7q", "H", O4, "Explain why using 0.5 cm squares instead of 1 cm squares gives a more accurate area for the leaf.",
                    [("smaller squares fit the curved edge better", ["edge|fit|curve|closer|follow"]), ("less error from part squares / counting halves", ["error|less|smaller|part|half|fewer"])],
                    "Smaller squares fit the curved edge more closely, so there is less error from the part squares at the edge.",
                    hint="Where does the error in counting squares come from?", need=2),
}

# ---------------------------------------------------------------- 2.4 Volume
O5 = "O5"
AT["2.4"] = {"s7u02v4k1": 24.4, "s7u02v4k2": 58.1, "s7u02v4k3": 67.9, "s7u02v4k4": 85.0, "s7u02v4k5": 97.8, "s7u02v4k6": 114.5, "s7u02v4k7": 131.4}
QS["2.4"] = {
    "s7u02v4k1": cloze("s7u02v4k1q", O5, "Complete the sentences.", "1 litre = {0} millilitres = 1000 cm³. So 1 millilitre = {1} cm³.",
                       [["1000", "1 000", "1,000"], ["1", "one"]], "How many millilitres in a litre?", "1 L = 1000 mL = 1000 cm³, so 1 mL = 1 cm³."),
    "s7u02v4k2": mt("s7u02v4k2q", "M", O5, "Match each object to its volume.",
                    [("medicine spoon", "5 mL"), ("can of drink", "330 mL"), ("large water bottle", "1.5 L"), ("Olympic swimming pool", "2500 m³")],
                    hint="Small to enormous!", reason="Volumes range from millilitres to millions of litres."),
    "s7u02v4k3": fill("s7u02v4k3q", O5, "How many 5 mL medicine spoons would fill a 1.5 litre bottle?", [value(300, "spoons", "spoonfuls")],
                      "Change 1.5 L into mL first.", "1.5 L = 1500 mL; 1500 ÷ 5 = 300 spoons.", mis=[([value(0.3)], "Change litres to millilitres first: 1.5 L = 1500 mL."), ([value(7500)], "Divide, do not multiply: 1500 ÷ 5.")], skill="Application"),
    "s7u02v4k4": mc("s7u02v4k4q", "M", O5, "Why should your eye be level with the surface of the liquid when you read a measuring cylinder?",
                    ("To avoid a parallax error.", "Yes – looking from above or below gives the wrong reading."),
                    [("So the liquid does not spill.", "Spilling is about how you hold it, not where your eye is."), ("To make the liquid level rise.", "Your eye cannot change the liquid level."),
                     ("Because the scale is only printed at eye level.", "The scale runs all the way up the cylinder.")],
                    hint="What happens if you read a scale from an angle?", reason="Eye level avoids parallax error.", skill="Reasoning"),
    "s7u02v4k5": cloze("s7u02v4k5q", O5, "Complete the sentence.", "The curved surface of the liquid is called the {0}. For an accurate reading, read the level at the {1} of it.",
                       [["meniscus"], ["bottom", "lowest point", "base"]], "It curves up where the water touches the glass.", "Read the bottom of the meniscus, with your eye level with it.",
                       mis=[(["top"], "For water, read the bottom of the curve.")]),
    "s7u02v4k6": ex("s7u02v4k6q", "H", O5, "PREDICT and EXPLAIN: what will happen to the water level when the stone is lowered into the cylinder, and why?",
                    [("the water level rises", ["rise|go up|goes up|higher|increase"]), ("the stone takes up space / pushes aside its own volume of water", ["space|push|displace|its own volume|room|take"])],
                    "The water level will rise, because the stone takes up space and pushes aside its own volume of water.",
                    hint="Can the stone and the water be in the same place?", need=2),
    "s7u02v4k7": mt("s7u02v4k7q", "M", O5, "A key is lowered into a measuring cylinder. The water rises from 20 cm³ to 26 cm³. Match each to its value.",
                    [("volume of water before", "20 cm³"), ("volume of water and key", "26 cm³"), ("volume of the key", "6 cm³")],
                    hint="Volume of the object = final reading − starting reading.", reason="26 − 20 = 6 cm³: the key pushed aside 6 cm³ of water.", skill="Application"),
}

# ---------------------------------------------------------------- 2.5 Mass
O6 = "O6"
AT["2.5"] = {"s7u02v5k1": 13.9, "s7u02v5k2": 27.4, "s7u02v5k3": 51.2, "s7u02v5k4": 55.4, "s7u02v5k5": 68.5, "s7u02v5k6": 92.7, "s7u02v5k7": 95.4}
QS["2.5"] = {
    "s7u02v5k1": cloze("s7u02v5k1q", O6, "Complete the conversions.", "1 kg = {0} g. 1 g = {1} mg. So 2.5 kg = {2} g.",
                       [["1000", "1 000", "1,000"], ["1000", "1 000", "1,000"], ["2500", "2 500", "2,500"]], "Kilo means a thousand; milli means a thousandth.", "1 kg = 1000 g; 1 g = 1000 mg; 2.5 × 1000 = 2500 g."),
    "s7u02v5k2": mt("s7u02v5k2q", "M", O6, "Match each object to its likely mass.",
                    [("a feather", "0.008 g"), ("an apple", "150 g"), ("a cat", "4 kg"), ("a full suitcase", "20 kg")],
                    hint="Think about which is lightest and which is heaviest.", reason="Masses range from fractions of a gram to many kilograms.", skill="Application"),
    "s7u02v5k3": fill("s7u02v5k3q", O6, "An empty beaker has a mass of 80 g. With some salt in it, the balance reads 105 g. What is the mass of the salt, in g?", [value(25, "g", "grams")],
                      "Take away the mass of the beaker.", "105 g − 80 g = 25 g.", mis=[([value(185)], "Subtract the beaker, do not add it: 105 − 80."), ([value(105)], "That includes the beaker. Subtract 80 g.")], skill="Application"),
    "s7u02v5k4": ex("s7u02v5k4q", "M", O6, "Explain what the tare button does, and why it is useful.",
                    [("sets the reading back to zero with the container on", ["zero|0|reset"]), ("so only the mass of the substance is shown", ["only|substance|without the|not include|container"])],
                    "Tare sets the reading back to zero with the empty container on the balance, so it then shows only the mass of the substance you add.",
                    hint="What does the reading show after you press it?", need=2),
    "s7u02v5k5": mc("s7u02v5k5q", "M", O6, "PREDICT: a dish of ice reads 150 g on a balance. When all the ice has melted, the reading will…",
                    ("stay at 150 g.", "Yes – melting changes the state, not the amount of matter."),
                    [("go up, because water is heavier than ice.", "The same matter is still there – nothing is added."), ("go down, because the ice disappears.", "The ice becomes water; no matter leaves the dish."),
                     ("fall to 0 g.", "The water is still in the dish.")],
                    hint="Is any matter added or taken away?", reason="Mass stays the same when a substance changes state.", skill="Prediction"),
    "s7u02v5k6": cloze("s7u02v5k6q", O6, "Complete the explanation.", "When the ice melted, no matter was {0} or taken away, so the {1} stayed the same. Only the volume and {2} changed.",
                       [["added", "gained"], ["mass"], ["shape", "state"]], "What is mass?", "Mass is the amount of matter; melting does not add or remove matter."),
    "s7u02v5k7": mt("s7u02v5k7q", "M", O6, "Match each mass to the best unit.",
                    [("a medicine tablet", "milligrams"), ("a spoonful of sugar", "grams"), ("a bag of rice", "kilograms")],
                    hint="Choose a unit that gives a sensible number.", reason="Tiny → mg; small → g; large → kg."),
}

# ---------------------------------------------------------------- 2.6 Time
O7 = "O7"
AT["2.6"] = {"s7u02v6k1": 8.0, "s7u02v6k2": 21.6, "s7u02v6k3": 30.8, "s7u02v6k4": 56.9, "s7u02v6k5": 68.1, "s7u02v6k6": 81.5, "s7u02v6k7": 109.1}
QS["2.6"] = {
    "s7u02v6k1": fill("s7u02v6k1q", O7, "How many seconds are there in 1 hour?", [value(3600, "s", "seconds")],
                      "1 hour = 60 minutes, and 1 minute = 60 seconds.", "60 × 60 = 3600 s.", mis=[([value(60)], "That is minutes in an hour. Multiply by 60 again."), ([value(120)], "Multiply, do not add: 60 × 60.")], skill="Application"),
    "s7u02v6k2": mt("s7u02v6k2q", "M", O7, "Match each way of telling the time to how it works.",
                    [("sundial", "the Sun's shadow moves round"), ("hourglass", "sand falls through a narrow neck"), ("smartphone", "an electronic clock keeps the time of day")],
                    hint="Which one needs sunshine?", reason="People have measured time with shadows, sand and now electronic clocks."),
    "s7u02v6k3": mt("s7u02v6k3q", "M", O7, "Match each task to the best instrument.",
                    [("how long a ball takes to roll down a ramp", "stopwatch"), ("the length of a desk", "metre rule"), ("the mass of an apple", "balance"), ("the volume of some juice", "measuring cylinder")],
                    hint="Time, length, mass, volume.", reason="A time interval is measured with a stopwatch or laboratory timer.", skill="Application"),
    "s7u02v6k4": fill("s7u02v6k4q", O7, "Reaction test: the ruler fell 18, 16, 31, 17 and 18 cm. Leave out the outlier (31 cm). What is the mean distance, in cm?", [value(17.25, "cm")],
                      "Add the other four, then divide by 4.", "(18 + 16 + 17 + 18) ÷ 4 = 69 ÷ 4 = 17.25 cm.",
                      mis=[([value(20)], "Leave out the outlier (31 cm) before you work out the mean."), ([value(69)], "Now divide by 4.")], skill="Data"),
    "s7u02v6k5": fill("s7u02v6k5q", O7, "Convert 2.5 km into metres.", [value(2500, "m", "metres")],
                      "1 km = 1000 m. Big unit to small unit: multiply.", "2.5 × 1000 = 2500 m.", mis=[([value(0.0025)], "Big unit to small unit: multiply, not divide."), ([value(250)], "1 km = 1000 m, so multiply by 1000.")], skill="Application"),
    "s7u02v6k6": ex("s7u02v6k6q", "M", O7, "What is the bottom of the curved liquid surface called, and why do we read it at eye level?",
                    [("meniscus", ["menisc"]), ("to avoid a parallax error", ["parallax|angle|wrong reading"])],
                    "It is the meniscus. Reading it at eye level avoids a parallax error.", hint="You met it in the volume lesson.", need=2),
    "s7u02v6k7": mc("s7u02v6k7q", "M", O7, "Darts land close together but far from the target. Are the throws accurate or precise?",
                    ("Precise but not accurate.", "Yes – close to each other, but not to the true value."),
                    [("Accurate but not precise.", "Accurate means close to the target – these are far from it."), ("Both accurate and precise.", "They are far from the target, so not accurate."),
                     ("Neither accurate nor precise.", "They are close together, so they are precise.")],
                    hint="Accurate = near the target; precise = near each other.", reason="Grouped but off-target = precise, not accurate.", skill="Reasoning"),
}
