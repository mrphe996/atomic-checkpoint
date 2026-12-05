# -*- coding: utf-8 -*-
"""Science Stage 7 · Unit 12 Electricity – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 12.1 Conductors and insulators
O = "O1"
AT["12.1"] = {"s7u12v1k1": 50.8, "s7u12v1k2": 68.0, "s7u12v1k3": 103.5, "s7u12v1k4": 123.5, "s7u12v1k5": 142.6, "s7u12v1k6": 162.9, "s7u12v1k7": 179.0}
QS["12.1"] = {
    "s7u12v1k1": cloze("s7u12v1k1q", O, "Complete the sentences.", "Atoms contain protons, neutrons and {0}, which have a {1} charge. In metals, some of them are {2} to move between atoms.",
                       [["electrons", "electron"], ["negative"], ["free"]], "Which particle carries the charge in a wire?", "A flow of free electrons is electricity."),
    "s7u12v1k2": ms("s7u12v1k2q", "M", O, "PREDICT: which TWO materials will make the lamp light?", ["steel coin", "graphite pencil 'lead'"],
                    [("plastic ruler", "Plastic is an insulator."), ("rubber eraser", "Rubber is an insulator.")],
                    reason="Metals conduct; graphite is an unusual non-metal that conducts too.", skill="Prediction"),
    "s7u12v1k3": ex("s7u12v1k3q", "H", O, "Explain why the coin lit the lamp but the plastic ruler did not.",
                    [("the coin is a metal with free electrons – a conductor", ["free electron|metal|conduct"]), ("plastic is an insulator – electrons not free, so no current", ["insulat|not free|no current|cannot move|can.t move"])],
                    "The steel coin is a metal, a conductor with free electrons, so current flowed. Plastic is an insulator: its electrons are not free to move, so no current flowed.",
                    hint="Which material has free electrons?", need=2),
    "s7u12v1k4": fill("s7u12v1k4q", O, "Materials that let electrons flow through them freely are called electrical ______.", ["conductors", "conductor"],
                      "The opposite of insulators.", "Metals such as copper, gold and iron are good conductors.", mis=[(["insulators"], "Insulators stop electricity flowing.")]),
    "s7u12v1k5": fill("s7u12v1k5q", O, "Which non-metal conducts electricity and is used for the 'lead' in pencils?", ["graphite", "carbon"],
                      "It made the lamp glow dimly.", "Graphite is a non-metal that conducts, though not as well as a metal."),
    "s7u12v1k6": mt("s7u12v1k6q", "M", O, "Match each part to why it keeps us safe or makes things work.",
                    [("rubber gloves and rubber-soled shoes", "rubber does not conduct electricity"), ("the plastic cover of a kettle cord", "an insulator, so it is safe to touch"),
                     ("the metal inside the cord", "carries the current to the kettle")],
                    hint="Which parts are conductors, and which are insulators?", reason="Conductors carry the current; insulators keep it away from us.", skill="Application"),
    "s7u12v1k7": mt("s7u12v1k7q", "M", O, "Match each material to how it is used.",
                    [("copper", "wiring in buildings"), ("aluminium", "long overhead cables"), ("glass", "insulators on electricity pylons")],
                    hint="One is cheaper and lighter for long cables.", reason="Copper is one of the best conductors; aluminium is light; glass insulates.", skill="Application"),
}

# ---------------------------------------------------------------- 12.2 Electrical circuits
O = "O2"
AT["12.2"] = {"s7u12v2k1": 20.6, "s7u12v2k2": 30.0, "s7u12v2k3": 71.7, "s7u12v2k4": 78.2, "s7u12v2k5": 101.2, "s7u12v2k6": 117.6, "s7u12v2k7": 132.4}
QS["12.2"] = {
    "s7u12v2k1": mt("s7u12v2k1q", "M", O, "Match each word to its meaning.",
                    [("closed circuit", "a complete path, so the lamp lights"), ("open circuit", "a gap, so no current flows"), ("switch", "opens or closes the circuit")],
                    hint="Flipping a light switch off opens the circuit.", reason="Electrons can only flow around a complete path."),
    "s7u12v2k2": fill("s7u12v2k2q", O, "What do we call two or more cells joined together?", ["battery", "a battery"],
                      "It starts with b.", "Two or more cells make a battery.", mis=[(["cell"], "One is a cell; two or more joined together make a battery.")]),
    "s7u12v2k3": mt("s7u12v2k3q", "M", O, "Match each device to its kind of switch.",
                    [("torch", "a slide switch"), ("doorbell", "a push switch"), ("fridge light", "a switch in the door frame"), ("traffic lights", "automatic switches on a timer")],
                    hint="Which one works by itself?", reason="Every switch opens or closes a circuit.", skill="Application"),
    "s7u12v2k4": mc("s7u12v2k4q", "M", O, "When the fridge door is shut, is the light's circuit open or closed?",
                    ("Open – so the light is off.", "Yes – opening the door closes the circuit and the light comes on."), [("Closed – so the light is on.", "If it were closed, the light would be on all the time."),
                                                                                                                 ("Both at once.", "A circuit is either open or closed.")],
                    hint="Is the fridge light on when the door is shut?", reason="Door shut → switch open → no current → light off.", skill="Reasoning"),
    "s7u12v2k5": cloze("s7u12v2k5q", O, "Complete the sentence about the cell symbol.", "The long line is the {0} terminal, and the short line is the {1} terminal.",
                       [["positive", "+"], ["negative", "-", "−"]], "Long = plus.", "Long line = positive; short line = negative.",
                       mis=[(["negative"], "The LONG line is the positive terminal.")]),
    "s7u12v2k6": ex("s7u12v2k6q", "M", O, "A doorbell is built with a cell, wires and a buzzer. Explain why it also needs a switch.",
                    [("a switch opens and closes the circuit", ["open|close|break|complete"]), ("so the bell only rings when pressed / does not ring all the time", ["stop|all the time|never stops|only|when pressed|always"])],
                    "Without a switch the circuit would always be closed and the bell would never stop ringing. A push switch closes the circuit only while it is pressed.",
                    hint="What would happen with no switch?", need=2),
    "s7u12v2k7": cloze("s7u12v2k7q", O, "Complete the advice for drawing circuit diagrams.", "Use standard {0}, not pictures, and draw the wires as {1} lines.",
                       [["symbols", "symbol"], ["straight"]], "Scientists all over the world use the same ones.", "Circuit diagrams use standard symbols joined by straight lines."),
}

# ---------------------------------------------------------------- 12.3 Measuring current
O = "O3"
AT["12.3"] = {"s7u12v3k1": 13.7, "s7u12v3k2": 23.5, "s7u12v3k3": 30.3, "s7u12v3k4": 44.2, "s7u12v3k5": 52.6, "s7u12v3k6": 66.8, "s7u12v3k7": 87.4}
QS["12.3"] = {
    "s7u12v3k1": cloze("s7u12v3k1q", O, "Complete the sentence.", "Current is measured in {0}, symbol A, using an {1}.",
                       [["amperes", "amps", "ampere", "amp"], ["ammeter"]], "Amp… and amm…", "Current: amperes (A), measured with an ammeter."),
    "s7u12v3k2": mc("s7u12v3k2q", "M", O, "Which way does conventional current flow?",
                    ("from the positive terminal to the negative terminal", "Yes – early scientists chose this direction, and we still use it."),
                    [("from the negative terminal to the positive terminal", "That is the way electrons actually flow."), ("both ways at once", "Current flows one way round a simple circuit."),
                     ("it does not have a direction", "Conventional current has a direction: + to −.")],
                    hint="It was decided before electrons were discovered.", reason="Conventional current: + → −. Electrons: − → +.", skill="Knowledge"),
    "s7u12v3k3": fill("s7u12v3k3q", O, "Electrons actually flow from the negative terminal to the ______ terminal.", ["positive", "+"],
                      "The opposite way to conventional current.", "Electrons flow from negative to positive."),
    "s7u12v3k4": fill("s7u12v3k4q", O, "Three ammeters in a series circuit all read 0.30 A. What would a fourth ammeter, placed just after the cell, read, in A?", [value(0.3, "A", "amps", "amperes")],
                      "Is current used up in a series circuit?", "The current is the same everywhere in a series circuit: 0.30 A.",
                      mis=[([value(0.9)], "The readings do not add up – the same current flows through every point."), ([value(0)], "Current is not used up.")], skill="Data"),
    "s7u12v3k5": ex("s7u12v3k5q", "H", O, "All three ammeters read 0.30 A. What does this show about current in a series circuit? Is any current used up by the lamps?",
                    [("the current is the same everywhere", ["same|equal"]), ("no current is used up", ["not used|no current is used|isn.t used|not.*used up|none|doesn.t get used"])],
                    "The current is the same everywhere in a series circuit. No current is used up by the lamps – energy is transferred to them, but the charge keeps flowing.",
                    hint="Compare the readings before, between and after the lamps.", need=2),
    "s7u12v3k6": mt("s7u12v3k6q", "M", O, "Match each to how an ammeter is used.",
                    [("an ammeter", "measures the current"), ("connected in series", "in one continuous line with the component"), ("its red terminal", "towards the positive end of the cell")],
                    hint="No branches!", reason="An ammeter goes in series, red (+) towards the + of the cell."),
    "s7u12v3k7": mt("s7u12v3k7q", "M", O, "Match each to what happens in a series circuit with lamps.",
                    [("the charge", "keeps flowing all the way round"), ("the energy", "is transferred to the lamps as light and heat"), ("the current", "is the same at every point")],
                    hint="What is used up and what is not?", reason="Energy is transferred; charge is not used up.", skill="Reasoning"),
}

# ---------------------------------------------------------------- 12.4 Changing the current
O = "O4"
AT["12.4"] = {"s7u12v4k1": 10.1, "s7u12v4k2": 19.0, "s7u12v4k3": 27.0, "s7u12v4k4": 52.3, "s7u12v4k5": 86.5, "s7u12v4k6": 98.0, "s7u12v4k7": 136.6}
QS["12.4"] = {
    "s7u12v4k1": mc("s7u12v4k1q", "M", O, "A second cell is added in series with a lamp. What happens?",
                    ("More current flows and the lamp is brighter.", "Yes – two cells give a bigger push."), [("Less current flows and the lamp is dimmer.", "More cells give a bigger push, not a smaller one."),
                                                                                                        ("Nothing changes.", "The push from the cells is bigger."), ("The lamp goes out.", "The circuit is still complete.")],
                    hint="Cells provide the push.", reason="More cells in series → bigger push → more current → brighter lamp (but too many can damage it).", skill="Reasoning"),
    "s7u12v4k2": fill("s7u12v4k2q", O, "Lamps make it harder for electrons to flow. What is this called?", ["resistance"],
                      "It 'resists' the flow.", "Opposition to the flow of current is resistance."),
    "s7u12v4k3": cloze("s7u12v4k3q", O, "Complete the sentence.", "Two lamps in series give {0} resistance than one, so {1} current flows and each lamp is {2}.",
                       [["more", "greater", "higher"], ["less", "smaller", "a smaller", "lower"], ["dimmer", "less bright"]],
                       "More lamps make it harder for the electrons to flow.", "More resistance → less current → dimmer lamps."),
    "s7u12v4k4": ex("s7u12v4k4q", "H", O, "The current was 0.40 A with one lamp, 0.21 A with two and 0.14 A with three. Explain why adding lamps makes the current smaller.",
                    [("each lamp adds resistance", ["resist"]), ("same cell push, so less current flows", ["less current|smaller|harder|same cell|decrease"])],
                    "Each lamp adds resistance, making it harder for the electrons to flow. With the same cell pushing, less current flows, so the lamps are dimmer.",
                    hint="What does each lamp add to the circuit?", need=2),
    "s7u12v4k5": mt("s7u12v4k5q", "M", O, "Match each to its role on the International Space Station.",
                    [("huge solar cells", "power the electrical circuits from sunlight"), ("electrical muscle stimulation", "currents that make muscles work and grow stronger"),
                     ("hours of exercise", "stop astronauts' muscles losing strength")],
                    hint="Without gravity, muscles get weaker.", reason="Electric current can do far more than light a lamp."),
    "s7u12v4k6": fill("s7u12v4k6q", O, "Metals are good electrical conductors because they have free ______ that can move between atoms.", ["electrons", "electron"],
                      "Which particles carry the charge?", "Metals have free electrons that can move between atoms."),
    "s7u12v4k7": mt("s7u12v4k7q", "M", O, "Match each change to a series circuit with its effect.",
                    [("add another cell", "more current, so the lamp is brighter"), ("add another lamp", "more resistance, so less current and dimmer lamps"), ("add far too many cells", "the lamp can be damaged")],
                    hint="Cells push; lamps resist.", reason="Cells increase the push; lamps increase the resistance.", skill="Application"),
}
