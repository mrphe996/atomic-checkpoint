# -*- coding: utf-8 -*-
"""Science Stage 7 · Unit 1 Introducing Science – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms, od

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 1.1 What is science?
O = "O1"
AT["1.1"] = {"s7u01v1k1": 70.2, "s7u01v1k2": 107.4, "s7u01v1k3": 142.4, "s7u01v1k4": 186.7, "s7u01v1k5": 197.2, "s7u01v1k6": 241.3, "s7u01v1k7": 251.0}
QS["1.1"] = {
    "s7u01v1k1": cloze("s7u01v1k1q", O, "Complete the sentences.",
                       "Wood and cotton are natural materials, but many materials are {0}: they were developed by scientists. The rise in Earth's average temperature is called global {1}, and it is causing climate {2}.",
                       [["synthetic", "man-made", "manmade"], ["warming"], ["change"]],
                       "Which word means 'made by people, not found in nature'?", "Synthetic materials are made by scientists; global warming causes climate change."),
    "s7u01v1k2": mc("s7u01v1k2q", "M", O, "Science has two parts: what we have already found out, and the processes we use to find out more. Which of these is a process for finding out more?",
                    ("Testing an idea with an experiment.", "Yes – an experiment is one of the processes scientists use to find out more."),
                    [("A fact written in a textbook.", "That is something we have already found out."), ("Knowing that bread dough rises.", "That is an observation we already know about, not a way of finding out more."),
                     ("Remembering the names of the planets.", "That is knowledge we already have.")],
                    hint="A process is something you do.", reason="The processes of science are the things scientists do to find out more, such as experiments.", skill="Reasoning"),
    "s7u01v1k3": mt("s7u01v1k3q", "M", O, "Match each area of science to what it studies.",
                    [("physics", "energy, motion and forces"), ("chemistry", "what things are made of and how they change"), ("biology", "living things"),
                     ("astronomy", "space, planets, moons and stars"), ("meteorology", "the weather")],
                    hint="'Bio' means life; 'astro' means star.", reason="Physics: energy and forces; chemistry: matter; biology: life; astronomy: space; meteorology: weather."),
    "s7u01v1k4": mt("s7u01v1k4q", "M", O, "Match each scientist at work to the area of science they use most.",
                    [("a forecaster tracking a typhoon", "meteorology"), ("an engineer measuring the electricity from a solar panel", "physics"),
                     ("a researcher testing a new vaccine", "biology"), ("a scientist designing a plastic that breaks down", "chemistry")],
                    hint="Is the work about weather, energy, living things or materials?", reason="Typhoons → weather; electricity → physics; vaccines → living things; new materials → chemistry.", skill="Application"),
    "s7u01v1k5": fill("s7u01v1k5q", O, "Which area of science would study why the Moon looks different each night?", ["astronomy"],
                      "The Moon is in space.", "The Moon is in space, so this is astronomy.", mis=[(["meteorology"], "Meteorology is the weather. The Moon is in space."), (["physics"], "Close – but the study of space, moons and stars is astronomy.")], skill="Application"),
    "s7u01v1k6": ex("s7u01v1k6q", "H", O, "Rosalind Franklin helped to reveal the structure of DNA. Later, Har Gobind Khorana helped to work out how the body uses DNA. Explain what this shows about how science works.",
                    [("later scientists build on earlier work", ["build|built|starting point|used her|uses earlier|based on|from her|her work|earlier work|before"]), ("knowledge grows / discoveries lead to new ones", ["grow|next|new discover|more|lead"])],
                    "Khorana could build on Franklin's earlier work, so each discovery became a starting point for the next and our knowledge grew.",
                    hint="Could Khorana's work have happened without Franklin's?", need=2),
    "s7u01v1k7": cloze("s7u01v1k7q", O, "Complete the sentence about how scientific knowledge grows.",
                       "Some scientists work {0} and some work {1}, but each discovery becomes a {2} for the next.",
                       [["alone", "on their own", "by themselves"], ["together", "in teams", "in a team"], ["starting point", "start", "starting-point"]],
                       "How did the video describe each discovery?", "Each discovery, by one scientist or a team, is a starting point for the next."),
}

# ---------------------------------------------------------------- 1.2 How do we do science?
O2, O3, O4 = "O2", "O3", "O4"
AT["1.2"] = {"s7u01v2k1": 100.4, "s7u01v2k2": 125.6, "s7u01v2k3": 155.4, "s7u01v2k4": 218.9, "s7u01v2k5": 281.8, "s7u01v2k6": 322.7, "s7u01v2k7": 354.1}
QS["1.2"] = {
    "s7u01v2k1": mt("s7u01v2k1q", "M", O2, "Match each step of scientific enquiry to its part of the ice-pop example.",
                    [("observation", "ice pops take longer to freeze than ice cubes"), ("hypothesis", "the speed of freezing depends on how much sugar is dissolved"),
                     ("prediction", "solutions with more sugar will take longer to freeze"), ("conclusion", "the evidence supports the hypothesis")],
                    hint="A prediction says what WILL happen; a hypothesis is the idea that might explain it.", reason="Observation → hypothesis (an idea) → prediction (what will happen) → test → conclusion."),
    "s7u01v2k2": mc("s7u01v2k2q", "M", O2, "Which hypothesis is testable?",
                    ("Seeds sprout faster at 25 °C than at 10 °C.", "Yes – we can grow seeds at each temperature and time how long they take."),
                    [("Bees think flowers are beautiful.", "There is no way to measure what a bee thinks."), ("Plants are happier under blue light.", "A plant's happiness cannot be measured."),
                     ("Roses are the nicest flowers.", "That is an opinion – no experiment can show it is right or wrong.")],
                    hint="Could an experiment measure something to support it or show it is wrong?", reason="A testable hypothesis links two things we can change and measure.", skill="Reasoning"),
    "s7u01v2k3": cloze("s7u01v2k3q", O3, "Complete the sentence about 'the temperature of the water depends on how long it is heated'.",
                       "The heating time is the {0} variable, because we change it on purpose. The temperature is the {1} variable, because it changes as a result.",
                       [["independent"], ["dependent"]], "Which one do we choose? Which one do we measure?", "We change the heating time (independent) and measure the temperature (dependent).",
                       mis=[(["dependent"], "We choose the heating time on purpose, so it is the independent variable.")]),
    "s7u01v2k4": cloze("s7u01v2k4q", O3, "Complete the sentences about heating water.",
                       "The volume of water, the beaker and the burner are kept the same: they are {0} variables. When only the independent variable changes, the investigation is a {1} test.",
                       [["control", "controlled"], ["fair"]], "What do we call the variables we keep the same?", "Variables kept the same are control variables; changing only one variable makes a fair test."),
    "s7u01v2k5": ex("s7u01v2k5q", "H", O3, "Explain why the salted ice melted faster, and say why it was a fair test.",
                    [("salt lowers the freezing point", ["freezing point|lowers|dissolves"]), ("only the salt changed / everything else kept the same", ["only|same|kept|control"])],
                    "Salt dissolves in the thin layer of water on the ice and lowers its freezing point, so the ice melts faster. It was a fair test because only the salt changed: the ice cubes, beakers, room and time were kept the same.",
                    hint="What does salt do to the freezing point? What was changed, and what was kept the same?", need=2),
    "s7u01v2k6": mt("s7u01v2k6q", "M", O4, "Match each word to what it means.",
                    [("accurate", "very close to the true value"), ("precise", "repeated results are close together"), ("reliable", "precise results that can be repeated")],
                    hint="Accurate is about the true value; precise is about the results agreeing.", reason="Accurate = near the true value; precise = close together; reliable = precise and repeatable."),
    "s7u01v2k7": fill("s7u01v2k7q", O4, "Huan's 100 m time fell from 21 seconds to 15 seconds. By how many seconds did his time improve?", [value(6, "s", "seconds", "second", "secs")],
                      "Subtract the last time from the first time.", "21 s − 15 s = 6 s faster.", mis=[([value(36)], "Subtract, do not add: 21 − 15.")], skill="Data"),
}

# ---------------------------------------------------------------- 1.3 Working in the laboratory
O5 = "O5"
AT["1.3"] = {"s7u01v3k1": 58.7, "s7u01v3k2": 74.3, "s7u01v3k3": 82.2, "s7u01v3k4": 105.5, "s7u01v3k5": 121.8, "s7u01v3k6": 140.8, "s7u01v3k7": 157.7}
QS["1.3"] = {
    "s7u01v3k1": mc("s7u01v3k1q", "M", O5, "Why must food and drink stay outside the laboratory?",
                    ("Chemicals could get into them.", "Yes – even a tiny amount of a chemical in your food or drink could harm you."),
                    [("They make the benches sticky.", "Mess is a problem, but the danger is chemicals getting into what you eat or drink."),
                     ("They could catch fire.", "Most food and drink does not catch fire easily – the danger is chemicals getting in."),
                     ("Scientists are too busy to eat.", "The rule is about safety, not time.")],
                    hint="What could get into a drink left on a lab bench?", reason="Food and drink stay outside so that no chemical can be swallowed by accident."),
    "s7u01v3k2": mt("s7u01v3k2q", "M", O5, "Match each student's risk to what they should do instead.",
                    [("Mai lights a Bunsen burner with her hair loose", "tie her hair back"), ("Kim drinks juice at the bench", "keep food and drink outside the lab"),
                     ("Bao heats a test tube pointing at his friend", "point the open end away from everyone"), ("Lan finds a bottle with no label", "not use it, and tell the teacher")],
                    hint="Think about what could go wrong in each case.", reason="Loose hair can catch fire; chemicals can get into drinks; hot liquid can spit out; an unknown substance could be dangerous.", skill="Application"),
    "s7u01v3k3": ex("s7u01v3k3q", "H", O5, "Which of the four risks do you think is the most dangerous? Name it and explain why.",
                    [("names one of the risks", ["hair|drink|juice|test tube|bottle|label|mai|kim|bao|lan"]), ("gives a reason: fire, burns, spitting liquid, poison or an unknown chemical", ["fire|burn|spit|poison|chemical|unknown|harm|hurt|eye|skin|swallow"])],
                    "I think Bao's test tube is the most dangerous, because hot liquid can spit out and burn his friend's face or eyes.",
                    hint="Pick one risk. What harm could it cause, and to whom?", need=2),
    "s7u01v3k4": fill("s7u01v3k4q", O5, "Ethanol catches fire easily. Which word goes with the hazard symbol on its bottle?", ["flammable", "highly flammable"],
                      "Which hazard is about catching fire?", "Substances that catch fire easily are flammable, so keep them away from flames.",
                      mis=[(["corrosive"], "Corrosive substances destroy skin and materials. Catching fire easily is flammable."), (["inflammable"], "That word means the same, but the hazard symbol says 'flammable'.")], skill="Application"),
    "s7u01v3k5": mt("s7u01v3k5q", "M", O5, "Match each hazard to what it means.",
                    [("acutely toxic", "poisonous from a single contact"), ("flammable", "catches fire easily"), ("corrosive", "destroys skin and other materials"),
                     ("hazardous to the environment", "never pour it down the drain"), ("health hazard", "can cause serious long-term damage")],
                    hint="Toxic means poisonous; corrosive means it eats away at things.", reason="Each symbol warns of a different danger, so always check it before you use a substance."),
    "s7u01v3k6": cloze("s7u01v3k6q", O5, "Complete the sentences about apparatus.",
                       "A {0} holds or heats small amounts of a substance. A {1} measures the volume of a liquid accurately.",
                       [["test tube", "test-tube"], ["measuring cylinder", "graduated cylinder"]],
                       "One is small and thin; one has a scale for volume.", "Test tubes hold or heat small amounts; measuring cylinders measure volume accurately.",
                       mis=[(["beaker"], "A beaker holds liquids, but it does not measure volume accurately.")]),
    "s7u01v3k7": cloze("s7u01v3k7q", O5, "Complete the sentence.",
                       "To measure 20 cm³ of water, a 50 cm³ {0} is a better choice than a 500 cm³ beaker, because it is more {1}.",
                       [["measuring cylinder", "graduated cylinder", "cylinder"], ["accurate", "precise"]],
                       "Which apparatus has a scale small enough for 20 cm³?", "A 50 cm³ measuring cylinder has a finer scale, so it measures 20 cm³ much more accurately."),
}

# ---------------------------------------------------------------- 1.4 Using science
O6 = "O6"
AT["1.4"] = {"s7u01v4k1": 69.5, "s7u01v4k2": 85.1, "s7u01v4k3": 120.6, "s7u01v4k4": 133.2, "s7u01v4k5": 170.4, "s7u01v4k6": 204.0, "s7u01v4k7": 288.6}
QS["1.4"] = {
    "s7u01v4k1": mt("s7u01v4k1q", "M", O6, "Match each kind of technology to how it helps us.",
                    [("food technology", "helps farmers grow more, healthier crops"), ("ICT", "lets us communicate quickly"),
                     ("weather technology", "improves forecasts"), ("medical technology", "improves how illnesses are diagnosed and treated")],
                    hint="ICT stands for information and communications technology.", reason="Each kind of technology applies science to a different problem."),
    "s7u01v4k2": cloze("s7u01v4k2q", O6, "Complete the sentences.",
                       "Science develops new {0}. Technology {1} that knowledge to solve problems and make life easier.",
                       [["knowledge", "ideas", "understanding"], ["applies", "uses", "puts"]],
                       "One finds out; the other puts it to use.", "Science finds new knowledge; technology applies it to solve problems."),
    "s7u01v4k3": ex("s7u01v4k3q", "H", O6, "Antibiotics are a great benefit of science. Explain how overusing them can cause a problem.",
                    [("bacteria become resistant", ["resist"]), ("so the antibiotics stop working", ["stop working|no longer work|don.t work|do not work|not work|useless|fail"])],
                    "If antibiotics are overused, bacteria can become resistant to them, so the antibiotics stop working against infections.",
                    hint="What happens to the bacteria? What happens to the medicine?", need=2),
    "s7u01v4k4": cloze("s7u01v4k4q", O6, "Complete the sentences about bias.",
                       "Bias means telling only {0} side of the story. Before you trust what you read online, ask who wrote it and whether other {1} agree.",
                       [["one", "1"], ["sources", "websites", "people", "scientists"]],
                       "Is a biased article fair to every side?", "Biased information shows one side only, so check who wrote it and compare other sources."),
    "s7u01v4k5": mt("s7u01v4k5q", "M", O6, "Match each human activity to the problem it can cause.",
                    [("burning fossil fuels", "adds carbon dioxide to the air, which traps heat"), ("using too much fertiliser and pesticide", "pollutes the environment"),
                     ("throwing away plastic", "harms living things in the oceans")],
                    hint="Which one is linked to global warming?", reason="Fossil fuels → carbon dioxide → global warming; farm chemicals → pollution; plastic waste → harm to ocean life."),
    "s7u01v4k6": nm("s7u01v4k6q", "H", O6, "PREDICT: carbon dioxide was about 317 parts per million in 1960 and about 414 in 2020, and it is rising faster and faster. Use the trend to estimate the value in 2030.",
                    435, "ppm", units=["ppm", "parts per million"], tol=12, errs=[(414, "That is the 2020 value. The line is still rising, so 2030 will be higher.")],
                    hint="It rose by about 24 ppm from 2010 to 2020, and it is rising a little faster each decade.", reason="414 + about 20–25 = roughly 435–440 ppm (answers from about 423 to 447 are reasonable).", skill="Data"),
    "s7u01v4k7": cloze("s7u01v4k7q", O6, "What is peer review? Complete the sentence.",
                       "In peer review, other {0} check an investigation's method and {1} before it is published.",
                       [["scientists", "experts", "researchers"], ["conclusions", "results", "conclusion"]],
                       "Who checks the work? What do they check?", "Other scientists check the method and conclusions, so mistakes can be found."),
}
