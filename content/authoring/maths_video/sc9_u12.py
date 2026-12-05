# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 12 Electrical circuits – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 12.1 The flow of electric current
O = "O1"
AT["12.1"] = {"s9u12v1k1": 24.2, "s9u12v1k2": 30.4, "s9u12v1k3": 38.2, "s9u12v1k4": 44.8, "s9u12v1k5": 54.0, "s9u12v1k6": 57.3, "s9u12v1k7": 70.0}
QS["12.1"] = {
    "s9u12v1k1": fill("s9u12v1k1q", O, "A circuit is a complete path for electric…", ["current", "charge", "electricity"],
                      "What flows around a circuit?", "A circuit is a complete path for electric current."),
    "s9u12v1k2": mc("s9u12v1k2q", "M", O, "A circuit goes from the power source, through wires and components, and then…",
                    ("back to the power source.", "Yes – it is a complete loop."), [("into the ground.", "A circuit is a closed loop."),
                                                                                      ("stops at the last component.", "There must be a way back."), ("out into the air.", "Current stays in the conductors.")],
                    hint="A circuit is a loop.", reason="A circuit runs from the source and back again."),
    "s9u12v1k3": fill("s9u12v1k3q", O, "An electric current is a flow of charge, carried by moving…", ["electrons", "electron"],
                      "Tiny negative particles.", "Current is a flow of charge: moving electrons."),
    "s9u12v1k4": fill("s9u12v1k4q", O, "What unit is current measured in?", ["amperes", "ampere", "amps", "amp", "A"],
                      "Its short form is A.", "Current is measured in amperes (amps) with an ammeter."),
    "s9u12v1k5": mc("s9u12v1k5q", "M", O, "In the water model, what is voltage like?",
                    ("the water pressure", "Yes – voltage is the push that drives the charge."), [("the water flowing", "That is like the current."),
                                                                                                  ("the pipe", "The pipe is like the wire."), ("a leak", "A leak is not part of the model.")],
                    hint="What pushes the water along?", reason="Voltage (potential difference) is the push, like pressure."),
    "s9u12v1k6": mt("s9u12v1k6q", "M", O, "Match each quantity to how it is measured.",
                    [("current", "in amperes, with an ammeter"), ("voltage", "in volts, with a voltmeter")],
                    hint="The meter is named after the unit.", reason="Ammeter → amperes; voltmeter → volts."),
    "s9u12v1k7": mt("s9u12v1k7q", "M", O, "Match each component to its job.",
                    [("switch", "opens or closes the circuit"), ("cell", "provides the voltage"), ("ammeter", "measures current"), ("voltmeter", "measures voltage")],
                    hint="Standard symbols mean the same everywhere.", reason="Each standard symbol stands for one component."),
}

# ---------------------------------------------------------------- 12.2 Series circuits
O = "O2"
AT["12.2"] = {"s9u12v2k1": 5.5, "s9u12v2k2": 11.7, "s9u12v2k3": 14.6, "s9u12v2k4": 20.4, "s9u12v2k5": 24.8, "s9u12v2k6": 28.4, "s9u12v2k7": 39.0}
QS["12.2"] = {
    "s9u12v2k1": fill("s9u12v2k1q", O, "In a series circuit, components are joined end to end in a single…", ["loop", "path", "circuit"],
                      "Like a one-lane road.", "Series: one single loop."),
    "s9u12v2k2": cloze("s9u12v2k2q", O, "Complete the sentences.", "In series, the current is {0} at every point. The voltage is {1} between the components.",
                       [["the same", "same", "equal"], ["shared", "split", "divided"]], "One path for the current…", "Same current everywhere; the voltage is shared."),
    "s9u12v2k3": fill("s9u12v2k3q", O, "A 6 V cell powers two identical lamps in series. What voltage does each lamp get?", [value(3, "V", "volts", "volt")],
                      "The voltage is shared equally.", "6 V ÷ 2 = 3 V each.", mis=[([value(6)], "In series the voltage is shared, so each gets half.")], skill="Application"),
    "s9u12v2k4": mc("s9u12v2k4q", "M", O, "A third identical lamp is added in series. What happens?",
                    ("All the lamps get dimmer.", "Yes – the voltage is shared more."), [("All the lamps get brighter.", "Each lamp now gets less voltage."),
                                                                                         ("Only the new lamp is dim.", "Identical lamps share the voltage equally."), ("Nothing changes.", "The voltage is now shared three ways.")],
                    hint="Share the voltage three ways.", reason="More lamps in series → less voltage each → dimmer.", skill="Prediction"),
    "s9u12v2k5": ex("s9u12v2k5q", "H", O, "Explain why every lamp goes out when one lamp in a series circuit breaks.",
                    [("there is only one path", ["one path|single|only path|one loop"]), ("the break stops the current everywhere", ["break|gap|stop|no current|incomplete"])],
                    "A series circuit has only one path. A broken lamp makes a gap, so the current stops everywhere and every lamp goes out.",
                    hint="Think of a closed one-lane road.", need=2),
    "s9u12v2k6": mt("s9u12v2k6q", "M", O, "Match each part of a series circuit to what happens.",
                    [("current", "the same at every point"), ("voltage", "shared between the components"), ("one lamp breaks", "all the lamps go out")],
                    hint="One path only.", reason="Series circuits share voltage but not current."),
    "s9u12v2k7": mt("s9u12v2k7q", "M", O, "Match each meter to how it is connected.",
                    [("ammeter", "in series, so the current flows through it"), ("voltmeter", "in parallel, across the component")],
                    hint="Voltage is measured across something.", reason="Ammeter in series; voltmeter in parallel."),
}

# ---------------------------------------------------------------- 12.3 Parallel circuits
O = "O3"
AT["12.3"] = {"s9u12v3k1": 11.0, "s9u12v3k2": 27.2, "s9u12v3k3": 39.1, "s9u12v3k4": 46.3, "s9u12v3k5": 57.3, "s9u12v3k6": 62.6, "s9u12v3k7": 78.2}
QS["12.3"] = {
    "s9u12v3k1": mc("s9u12v3k1q", "M", O, "PREDICT: one lamp is unscrewed in each circuit. What will the other lamp do?",
                    ("Series: it goes out. Parallel: it stays on.", "Let's watch and see."), [("It goes out in both circuits.", "Think about the separate branches in parallel."),
                                                                                                ("It stays on in both circuits.", "A series circuit has only one path."), ("Series: it stays on. Parallel: it goes out.", "It is the other way round.")],
                    hint="How many paths does each circuit have?", reason="Series has one path; parallel has separate branches.", skill="Prediction"),
    "s9u12v3k2": ex("s9u12v3k2q", "H", O, "Explain why the other lamp stayed on in the parallel circuit.",
                    [("each lamp is on its own branch", ["branch|separate|own path"]), ("the other branch is still a complete circuit", ["complete|closed|still flows|still a"])],
                    "In parallel each lamp is on its own branch. Removing one lamp leaves the other branch as a complete circuit, so current still flows through it.",
                    hint="Count the paths.", need=2),
    "s9u12v3k3": fill("s9u12v3k3q", O, "Lights in a house can be switched on and off separately because they are wired in…", ["parallel"],
                      "Not series.", "Homes are wired in parallel."),
    "s9u12v3k4": mt("s9u12v3k4q", "M", O, "Match each circuit to what happens when there is a gap.",
                    [("series", "one path: a gap stops the current everywhere"), ("parallel", "separate branches: the other branches still work")],
                    hint="Count the paths.", reason="Parallel branches each form their own circuit."),
    "s9u12v3k5": cloze("s9u12v3k5q", O, "Complete the sentence.", "In parallel, each branch gets the {0} voltage, so adding identical lamps does {1} make them dimmer.",
                       [["full", "same", "whole"], ["not"]], "Each branch is connected straight across the cell.", "Each branch gets the full voltage, so the lamps do not get dimmer."),
    "s9u12v3k6": mt("s9u12v3k6q", "M", O, "Match each idea to its road picture or result.",
                    [("series circuit", "a one-lane road"), ("parallel circuit", "lanes on a highway"), ("one lamp fails in parallel", "the others stay on")],
                    hint="More lanes, more paths.", reason="Road analogies help us picture circuits."),
    "s9u12v3k7": fill("s9u12v3k7q", O, "Three lamps in parallel each draw 1 A. What is the total current?", [value(3, "A", "amps", "amp", "amperes")],
                      "Add the branch currents.", "1 + 1 + 1 = 3 A.", mis=[([value(1)], "The total current is the sum of the branch currents.")], skill="Application"),
}

# ---------------------------------------------------------------- 12.4 Electrical cells and batteries
O = "O4"
AT["12.4"] = {"s9u12v4k1": 6.6, "s9u12v4k2": 12.9, "s9u12v4k3": 18.3, "s9u12v4k4": 23.0, "s9u12v4k5": 28.3, "s9u12v4k6": 31.6, "s9u12v4k7": 36.9}
QS["12.4"] = {
    "s9u12v4k1": fill("s9u12v4k1q", O, "A cell stores energy in…", ["chemicals", "chemical", "chemical energy", "a chemical store"],
                      "They react when the circuit is closed.", "A cell stores energy in chemicals."),
    "s9u12v4k2": mc("s9u12v4k2q", "M", O, "A battery is…",
                    ("two or more cells joined together.", "Yes."), [("one single cell.", "That is just a cell."), ("a type of lamp.", "It provides the voltage."), ("a wire that stores current.", "Wires do not store energy.")],
                    hint="Count the cells.", reason="A battery is two or more cells joined."),
    "s9u12v4k3": fill("s9u12v4k3q", O, "Four 3 V cells are joined in series. What is the total voltage?", [value(12, "V", "volts", "volt")],
                      "In series the voltages add up.", "4 × 3 V = 12 V.", mis=[([value(3)], "In series the voltages add: 3 + 3 + 3 + 3.")], skill="Application"),
    "s9u12v4k4": cloze("s9u12v4k4q", O, "Complete the sentence.", "In series, the voltages {0}, but the current capacity stays the {1}.",
                       [["add", "add up", "add together"], ["same"]], "Positive to negative…", "The voltages add up; the capacity stays the same."),
    "s9u12v4k5": mc("s9u12v4k5q", "M", O, "Two 1.5 V cells are joined in parallel. What is the voltage?",
                    ("1.5 V", "Yes – the same as one cell."), [("3 V", "That is for cells in series."), ("0.75 V", "The voltage is not halved."), ("6 V", "Too big.")],
                    hint="Parallel keeps the voltage of one cell.", reason="Parallel: same voltage, more capacity.", skill="Application"),
    "s9u12v4k6": mt("s9u12v4k6q", "M", O, "Match each way of connecting cells to its effect.",
                    [("cells in series", "the voltages add up"), ("cells in parallel", "the same voltage, but the battery lasts longer")],
                    hint="Series adds voltage.", reason="Series → more voltage; parallel → more capacity."),
    "s9u12v4k7": mt("s9u12v4k7q", "M", O, "Match each fact to what it describes.",
                    [("the longer line in the cell symbol", "the positive terminal"), ("rechargeable batteries", "cost more at first, but cheaper and greener over time")],
                    hint="Look back at the symbol.", reason="The longer line is positive; rechargeables save money and waste."),
}

# ---------------------------------------------------------------- 12.5 Resistance
O = "O5"
AT["12.5"] = {"s9u12v5k1": 12.9, "s9u12v5k2": 26.8, "s9u12v5k3": 47.1, "s9u12v5k4": 57.2, "s9u12v5k5": 72.0, "s9u12v5k6": 84.2, "s9u12v5k7": 104.9}
QS["12.5"] = {
    "s9u12v5k1": fill("s9u12v5k1q", O, "What unit is resistance measured in?", ["ohms", "ohm", "Ω"],
                      "Its symbol is Ω.", "Resistance is measured in ohms (Ω)."),
    "s9u12v5k2": fill("s9u12v5k2q", O, "A bulb runs on 230 V with a current of 0.5 A. What is its resistance in ohms?", [value(460, "ohms", "ohm", "Ω")],
                      "Resistance = voltage ÷ current.", "230 ÷ 0.5 = 460 Ω.", mis=[([value(115)], "That is 230 × 0.5. Divide the voltage by the current.")], skill="Calculation"),
    "s9u12v5k3": mt("s9u12v5k3q", "M", O, "Match each voltage to the current measured in the class experiment.",
                    [("1.5 V", "0.1 A"), ("3 V", "0.2 A"), ("6 V", "0.4 A")],
                    hint="Doubling the voltage doubles the current.", reason="The points make a straight line through the origin.", skill="Data"),
    "s9u12v5k4": fill("s9u12v5k4q", O, "Use the class data. What is the resistance of the resistor, in ohms?", [value(15, "ohms", "ohm", "Ω")],
                      "Try 1.5 V ÷ 0.1 A.", "1.5 ÷ 0.1 = 15 Ω, and 3 ÷ 0.2 and 6 ÷ 0.4 give 15 Ω too, so it stays the same.",
                      mis=[([value(0.15)], "Divide the voltage by the current, not the other way round.")], skill="Data"),
    "s9u12v5k5": mt("s9u12v5k5q", "M", O, "Match each meter to what it measures and how it is connected.",
                    [("ammeter", "current, connected in series"), ("voltmeter", "voltage, connected in parallel")],
                    hint="Current flows through the meter.", reason="Ammeter in series; voltmeter in parallel."),
    "s9u12v5k6": mc("s9u12v5k6q", "M", O, "One lamp breaks in a series circuit. What happens to the other lamps?",
                    ("They all go out.", "Yes – the only path is broken."), [("They get brighter.", "No current can flow."), ("Nothing changes.", "The circuit is no longer complete."),
                                                                             ("Only the next lamp goes out.", "All of them do.")],
                    hint="One path only.", reason="A break in series stops the current everywhere."),
    "s9u12v5k7": mc("s9u12v5k7q", "M", O, "Calculate the resistance: 12 V and 2 A.",
                    ("6 Ω", "Yes – 12 ÷ 2 = 6."), [("24 Ω", "That is 12 × 2. Divide instead."), ("10 Ω", "That is 12 − 2."), ("0.17 Ω", "That is 2 ÷ 12. Divide voltage by current.")],
                    hint="R = V ÷ I", reason="12 ÷ 2 = 6 Ω.", skill="Calculation"),
}
