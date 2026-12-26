# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 12 Electrical circuits – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}
from maths_video.lib_sc9 import *   # the Stage 9 drawing library
R = 690   # the explanation cards sit right of the drawings
OLD = {}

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
    "s9u12v1k4": fill("s9u12v1k4q", O, "What unit is current measured in?", ["amperes", "ampere", "amps", "amp", "A", "amperes (A)", "amps (A)"],
                      "It is measured with an ammeter. Which unit gave this instrument its name?", "Current is measured in amperes (amps) with an ammeter."),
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
    "s9u12v2k1": fill("s9u12v2k1q", O, "In a series circuit, components are joined end to end in a single…", ["loop", "path", "circuit", "one loop", "closed loop", "line", "ring", "row"],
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
    "s9u12v3k3": fill("s9u12v3k3q", O, "Lights in a house can be switched on and off separately because they are wired in…", ["parallel", "parallel circuit", "parallel circuits"],
                      "Each lamp has a branch of its own.", "Homes are wired in parallel."),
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
    "s9u12v5k4": fill("s9u12v5k4q", O, "In the class experiment 1.5 V gave 0.1 A, 3 V gave 0.2 A and 6 V gave 0.4 A. What is the resistance of the resistor, in ohms?", [value(15, "ohms", "ohm", "Ω")],
                      "Try 1.5 V ÷ 0.1 A.", "1.5 ÷ 0.1 = 15 Ω, and 3 ÷ 0.2 and 6 ÷ 0.4 give 15 Ω too, so it stays the same.",
                      mis=[([value(0.15)], "That is 1.5 × 0.1. Divide the voltage by the current."), ([value(0.067), value(0.07)], "Divide the voltage by the current, not the other way round.")], skill="Data"),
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


# ---------------------------------------------------------------- the videos, rebuilt on the old voice (user, 11 Dec)
OLD_121 = [None] * 4 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Welcome to Unit 12: Electrical Circuits.',
          'Every electrical device has a circuit: a path for current, from a power source,',
          'through wires and components, and back again.',
          'Understanding circuits helps us stay safe at home and design devices that waste less energy.',
          'An electric current is a flow of electric charge: moving electrons.',
          'Think of it like water flowing through a pipe.',
          'Current is measured in amperes with an ammeter, and it only flows around a complete, closed circuit.',
          'Voltage, or potential difference, is the push that drives the charge, like water pressure.',
          'Cells, batteries and generators provide it. Voltage is measured in volts with a voltmeter.',
          'Circuit diagrams use standard symbols that engineers everywhere understand: cells, lamps, switches,',
          'resistors, ammeters, voltmeters, buzzers and more. A switch opens or closes the circuit.',
]

L1 = lambda a, b=None: " ".join(OLD_121[a:(b or a) + 1])
OLD["12.1"] = ("s9u12_12.1_body.mp3", "s9u12_12.1_body.srt")
VIDEOS["12.1"] = [
    SC("idea", "Circuits, current and voltage",
       S(L1(4, 6), ART("sc", series_circuit(), 40, 140, 600), HIDE("sc", "l3"), HIDE("sc", "g3"), FLOW("sc", "cur", n=10, color=BLUE, lap=4.0, rep="end", r=6, on="path"), NOTE("A complete <b>path</b> for current", R, 170, 540, color=BLUE, on="path", id="a1")),
       ASK("s9u12v1k1", "", "A circuit is a complete path for electric what?"),
       ASK("s9u12v1k2", "", "A circuit goes from the power source, through wires and components, and back where?"),
       S(L1(7, 8), NOTE("Current: moving <b>electrons</b>", R, 300, 540, color=ORANGE, on="electrons", id="a2")),
       ASK("s9u12v1k3", "", "An electric current is a flow of charge. Which particles move?"),
       S(L1(9, 10), OUT("a1", at=0.1), OUT("a2", at=0.1), NOTE("Like water in a pipe · measured in <b>amperes</b>", R, 170, 540, color=BLUE, at=0.6, id="a3")),
       ASK("s9u12v1k4", "", "What unit is current measured in?"),
       S(L1(11), NOTE("<b>Voltage</b>: the push, like water pressure", R, 300, 540, color=RED, on="Voltage", id="a4")),
       ASK("s9u12v1k5", "", "In the water model, what is voltage like?"),
       S(L1(12), NOTE("Volts, measured with a <b>voltmeter</b>", R, 430, 540, color=GREEN, on="voltmeter", id="a5")),
       ASK("s9u12v1k6", "", "Match each quantity to how it is measured."),
       S(L1(13, 14), OUT("sc", at=0.1), *[OUT(f"a{i}", at=0.1) for i in (3, 4, 5)], NOTE('Standard symbols: cell, lamp, <b>switch</b>, resistor, meters', 140, 200, 1000, color=GREY, at=0.6)),
       ASK("s9u12v1k7", "", "Match each component to its job.")),
]

OLD_122 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'In a series circuit, components are connected end to end in a single loop, like a one-lane road.',
          'The current is the same at every point, but the voltage from the cell is shared between the components.',
          'With two identical lamps, each gets half.',
          'Add a third lamp and the voltage is shared even more, so all the lamps get dimmer. And if one lamp breaks,',
          'the only path is broken, so every lamp goes out, just like traffic stopping on a closed one-lane road.',
          'To measure current, connect an ammeter in series, so the current flows through it.',
          'To measure voltage, connect a voltmeter in parallel, across the component.',
]

L2 = lambda a, b=None: " ".join(OLD_122[a:(b or a) + 1])
OLD["12.2"] = ("s9u12_12.2.mp3", "s9u12_12.2.srt")
VIDEOS["12.2"] = [
    SC("idea", "Series circuits",
       S(L2(1), ART("sc", series_circuit(), 40, 140, 600), HIDE("sc", "l3"), HIDE("sc", "g3"), FLOW("sc", "cur", n=10, color=BLUE, lap=4.0, rep="end", r=6, at=0.3), NOTE("One loop: a <b>one-lane road</b>", R, 170, 540, color=BLUE, on="loop", id="s1")),
       ASK("s9u12v2k1", "", "In a series circuit, components are joined how?"),
       S(L2(2), NOTE("Same current · voltage <b>shared</b>", R, 300, 540, color=ORANGE, on="shared", id="s2")),
       ASK("s9u12v2k2", "", "Complete the sentences."),
       S(L2(3), NOTE("Two lamps: <b>half</b> each", R, 430, 540, color=GREEN, on="half", id="s3")),
       ASK("s9u12v2k3", "", "A 6 V cell powers two identical lamps in series. What voltage does each lamp get?"),
       S(L2(4), SHOW("sc", "l3", on="third"), *[PA("sc", g, [{"opacity": 1}, {"opacity": 0.35}], 0.8, on="dimmer", fill="forwards") for g in ("g1", "g2")], SHOW("sc", "g3", on="dimmer"), PA("sc", "g3", [{"opacity": 1}, {"opacity": 0.35}], 0.8, on="dimmer", fill="forwards")),
       ASK("s9u12v2k4", "", "A third identical lamp is added in series. What happens to the brightness?"),
       S(L2(5), *[PA("sc", g, GONE, 0.3, on="out", fill="forwards") for g in ("g1", "g2", "g3")], OUT("s1", at=0.1), OUT("s2", at=0.1), OUT("s3", at=0.1), NOTE("One break → <b>every</b> lamp goes out", R, 170, 540, color=RED, at=0.6, id="s4")),
       ASK("s9u12v2k5", "", "Explain why every lamp goes out when one lamp breaks in a series circuit."),
       ASK("s9u12v2k6", "", "Match each part of a series circuit to its road picture."),
       S(L2(6, 7), OUT("sc", at=0.1), OUT("s4", at=0.1), NOTE('Ammeter in <b>series</b> · voltmeter in <b>parallel</b>', 140, 200, 1000, color=BLUE, at=0.6)),
       ASK("s9u12v2k7", "", "Match each meter to how it is connected.")),
]

OLD_123 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Two identical lamps are connected in series in one circuit, and in parallel in another.',
          'In each circuit, one lamp is unscrewed. Predict: what will happen to the other lamp in each circuit?',
          'Pause and decide.',
          'Watch. In the series circuit, removing one lamp makes the other go out.',
          'In the parallel circuit, removing one lamp leaves the other shining just as brightly.',
          'Explain what you saw. In series there is only one path, so a gap anywhere stops the current everywhere.',
          'In parallel, each lamp is on its own branch with the full voltage,',
          'so the other branch still forms a complete circuit.',
          'That is why the lights in a house can be switched on and off separately.',
          'Pause and explain it in your own words.',
          'In a parallel circuit, components sit on separate branches, like lanes on a highway.',
          "Each branch gets the full voltage, so adding identical lamps doesn't make them dimmer.",
          'If one lamp fails, the others stay on, which is why homes are wired in parallel.',
          'The total current is the sum of the branch currents: three 1-amp lamps draw 3 amps.',
          'Road analogies help us picture circuits, but every model has limitations.',
          'As scientific understanding grows, scientists develop better models and analogies.',
]

L3 = lambda a, b=None: " ".join(OLD_123[a:(b or a) + 1])
OLD["12.3"] = ("s9u12_12.3.mp3", "s9u12_12.3.srt")
VIDEOS["12.3"] = [
    SC("example", "Predict, watch, explain: unscrewing a lamp",
       S(L3(1, 3), ART("pc", parallel_circuit(), 40, 140, 600), HIDE("pc", "gap"), NOTE("What happens to the <b>other</b> lamp?", R, 170, 540, color=YEL, on="Predict", id="p0")),
       ASK("s9u12v3k1", "", "PREDICT: one lamp is unscrewed in each circuit. What happens to the other lamp in each?"),
       S(L3(4), NOTE("Series: the other lamp goes <b>out</b>.", R, 330, 540, color=RED, on="series", id="p1")),
       S(L3(5), SHOW("pc", "gap", on="removing"), PA("pc", "g2", GONE, 0.3, on="removing", fill="forwards"), NOTE("Parallel: the other stays <b>on</b>.", R, 470, 540, color=GREEN, on="parallel", id="p2")),
       S(L3(6, 8), OUT("p0", at=0.1), OUT("p1", at=0.1), OUT("p2", at=0.1), NOTE("Each branch is its own <b>complete circuit</b>.", R, 170, 540, color=BLUE, at=0.6, id="p3")),
       ASK("s9u12v3k2", "", "Explain why the other lamp stayed on in the parallel circuit."),
       S(L3(9, 10), NOTE("Home lights switch <b>separately</b>.", R, 330, 540, color=ORANGE, on="lights", id="p4")),
       ASK("s9u12v3k3", "", "Lights in a house can be switched on and off separately. How are they wired?")),
    SC("idea", "Parallel circuits",
       S(L3(11, 12), NOTE('Branches like <b>lanes</b>; each gets the full voltage', 140, 150, 1000, color=BLUE, id='q1')),
       S(L3(13), NOTE('One fails, the others <b>stay on</b>', 140, 270, 1000, color=GREEN, on='fails', id='q2')),
       ASK("s9u12v3k4", "", "Match each circuit to what happens when one lamp breaks."),
       S(L3(14), NOTE('Total current = sum: three 1 A lamps draw <b>3 A</b>', 140, 390, 1000, color=ORANGE, on='sum', id='q3')),
       ASK("s9u12v3k5", "", "Complete the sentence."),
       S(L3(15), OUT("q1", at=0.1), OUT("q2", at=0.1), OUT("q3", at=0.1), NOTE('Every model has <b>limitations</b>.', 140, 200, 1000, color=GREY, id='q4', at=0.6)),
       ASK("s9u12v3k6", "", "Match each idea to its road picture or limitation."),
       S(L3(16), NOTE('Better understanding → <b>better models</b>', 140, 340, 1000, color=BLUE, on='better', id='q5')),
       ASK("s9u12v3k7", "", "Three lamps in parallel each draw 1 A. What is the total current?")),
]

OLD_124 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'A cell stores energy in chemicals.',
          'In a closed circuit, they react and the energy is transferred by electricity.',
          'A battery is two or more cells joined. In the symbol, the longer line is the positive terminal.',
          'Connect cells in series, positive to negative, and their voltages add up: four 3-volt cells give 12 volts.',
          'The current capacity stays the same.',
          'Connect cells in parallel, and the voltage stays the same as one cell, but the capacity increases,',
          'so the battery lasts longer.',
          'Rechargeable batteries cost more at first, but are cheaper and greener over time.',
]

L4 = lambda a, b=None: " ".join(OLD_124[a:(b or a) + 1])
OLD["12.4"] = ("s9u12_12.4.mp3", "s9u12_12.4.srt")
VIDEOS["12.4"] = [
    SC("idea", "Cells and batteries",
       S(L4(1, 2), NOTE('A cell stores energy in <b>chemicals</b>.', 140, 150, 1000, color=GREEN, id='b1')),
       ASK("s9u12v4k1", "", "A cell stores energy in…"),
       S(L4(3), NOTE('A battery: <b>two or more</b> cells · long line = positive', 140, 270, 1000, color=BLUE, on='battery', id='b2')),
       ASK("s9u12v4k2", "", "A battery is…"),
       S(L4(4), NOTE('In series voltages <b>add</b>: 4 × 3 V = 12 V', 140, 390, 1000, color=ORANGE, on='series', id='b3')),
       ASK("s9u12v4k3", "", "Four 3 V cells are joined in series. What is the total voltage?"),
       S(L4(5), OUT("b1", at=0.1), OUT("b2", at=0.1), OUT("b3", at=0.1), NOTE('Current capacity stays the <b>same</b>.', 140, 150, 1000, color=GREY, id='b4', at=0.6)),
       ASK("s9u12v4k4", "", "Complete the sentence."),
       S(L4(6, 7), NOTE('In parallel: same voltage, <b>lasts longer</b>', 140, 270, 1000, color=GREEN, on='parallel', id='b5')),
       ASK("s9u12v4k5", "", "Two 1.5 V cells are joined in parallel. What is the voltage?"),
       ASK("s9u12v4k6", "", "Match each way of connecting cells to what it changes."),
       S(L4(8), NOTE('Rechargeables: cost more, <b>greener</b> over time', 140, 390, 1000, color=BLUE, on='Rechargeable', id='b6')),
       ASK("s9u12v4k7", "", "Match each fact to what it describes.")),
]

OLD_125 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Resistance is how much a component opposes the current, measured in ohms.',
          "By Ohm's Law, more voltage gives more current, and more resistance gives less.",
          'Resistance equals voltage divided by current.',
          'Example: a light bulb runs on 230 volts with a current of 0.5 amps.',
          'Resistance equals 230 divided by 0.5, which is 460 ohms.',
          'Electric heaters use resistance to turn electrical energy into heat.',
          'A student connects a resistor to a variable power supply,',
          'with an ammeter in series and a voltmeter in parallel.',
          'At 1.5 volts the current is 0.1 amps. At 3 volts it is 0.2 amps, and at 6 volts, 0.4 amps.',
          'The points make a straight line through the origin: doubling the voltage doubles the current.',
          'Pause and decide: what is the resistance of the resistor, and does it stay the same?',
          'Now it is your turn to shine! Pause the video after each question and try to answer it first.',
          'Question 1: What instrument measures current, and how is it connected? Pause the video now.',
          'Answer: An ammeter, connected in series.',
          'Question 2: What happens to the other lamps if one breaks in a series circuit? Pause the video now.',
          'Answer: They all go out.',
          'Question 3: Four 3-volt cells are connected in series. What is the total voltage? Pause the video now.',
          'Answer: 12 volts.',
          'Question 4: Calculate the resistance: 12 volts and 2 amps. Pause the video now.',
          'Answer: 6 ohms.',
]

L5 = lambda a, b=None: " ".join(OLD_125[a:(b or a) + 1])
OLD["12.5"] = ("s9u12_12.5.mp3", "s9u12_12.5.srt")
VIDEOS["12.5"] = [
    SC("idea", "Resistance",
       S(L5(1), NOTE('<b>Resistance</b> opposes current, in ohms (Ω).', 140, 150, 1000, color=RED, id='r1')),
       ASK("s9u12v5k1", "", "What unit is resistance measured in?"),
       S(L5(2, 3), NOTE('R = V ÷ I', 140, 270, 1000, color=BLUE, on='equals', id='r2')),
       S(L5(4, 5), NOTE('230 V ÷ 0.5 A = <b>460 Ω</b>', 140, 390, 1000, color=GREEN, on='460', id='r3')),
       ASK("s9u12v5k2", "", "A bulb runs on 230 V with a current of 0.5 A. What is its resistance, in ohms?"),
       S(L5(6), OUT("r1", at=0.1), OUT("r2", at=0.1), OUT("r3", at=0.1), NOTE('Heaters turn electrical energy into <b>heat</b>.', 140, 200, 1000, color=ORANGE, id='r4', at=0.6))),
    SC("life", "Real data: a resistor",
       S(L5(7, 8), ART("og", ohm_graph(), 40, 140, 620), *[HIDE("og", p) for p in ("ln", "p1", "p2", "p3")]),
       S(L5(9), SHOW("og", "p1", on="1.5"), SHOW("og", "p2", on="3"), SHOW("og", "p3", on="6")),
       ASK("s9u12v5k3", "", "Match each voltage to the current measured."),
       S(L5(10), SHOW("og", "ln", dur=0.1, on="straight"), DRAW("og", "ln", 2.0, on="straight"), NOTE("Double V → double I", R, 170, 540, color=BLUE, on="doubling")),
       S(L5(11), NOTE("R = 1.5 ÷ 0.1 = ?", R, 330, 540, color=YEL, on="resistance")),
       ASK("s9u12v5k4", "", "In the class experiment 1.5 V gave 0.1 A, 3 V gave 0.2 A and 6 V gave 0.4 A. What is the resistance of the resistor, in ohms?")),
    SC("summary", "Your turn to shine",
       S(L5(12), NOTE("Answer each question <b>before</b> you hear the answer.", 200, 200, 880, on="Pause", id="q0")),
       S(L5(13), OUT("q0", at=0.1), NOTE('1. What measures current, and how is it connected?', 200, 160, 880, color=YEL, id="q1", at=0.6)),
       ASK('s9u12v5k5', "", 'Match each meter to what it measures and how it is connected.'),
       S(L5(14), NOTE('An ammeter, connected in series.', 200, 290, 880, color=GREEN, id="a1", on="Answer")),
       S(L5(15), OUT("q1", at=0.1), OUT("a1", at=0.1), NOTE('2. One lamp breaks in a series circuit. What happens?', 200, 160, 880, color=YEL, id="q2", at=0.6)),
       ASK('s9u12v5k6', "", 'One lamp breaks in a series circuit. What happens to the others?'),
       S(L5(16), NOTE('They all go out.', 200, 290, 880, color=GREEN, id="a2", on="Answer")),
       S(L5(17), OUT("q2", at=0.1), OUT("a2", at=0.1), NOTE('3. Four 3 V cells in series: the total voltage?', 200, 160, 880, color=YEL, id="q3", at=0.6), wait=3),
       S(L5(18), NOTE('12 volts.', 200, 290, 880, color=GREEN, id="a3", on="Answer")),
       S(L5(19), OUT("q3", at=0.1), OUT("a3", at=0.1), NOTE('4. Resistance: 12 V and 2 A?', 200, 160, 880, color=YEL, id="q4", at=0.6)),
       ASK('s9u12v5k7', "", 'Calculate the resistance: 12 V and 2 A, in ohms.'),
       S(L5(20), NOTE('6 ohms.', 200, 290, 880, color=GREEN, id="a4", on="Answer")),
       ),
]
