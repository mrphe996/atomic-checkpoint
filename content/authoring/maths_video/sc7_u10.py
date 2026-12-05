# -*- coding: utf-8 -*-
"""Science Stage 7 · Unit 10 Forces – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 10.1 Forces around us
O = "O1"
AT["10.1"] = {"s7u10v1k1": 51.4, "s7u10v1k2": 85.7, "s7u10v1k3": 97.8, "s7u10v1k4": 130.1, "s7u10v1k5": 164.4, "s7u10v1k6": 186.8, "s7u10v1k7": 202.6}
QS["10.1"] = {
    "s7u10v1k1": mt("s7u10v1k1q", "M", O, "Match each effect of a force to an example.",
                    [("starts a still object moving", "kicking a ball that was at rest"), ("stops a moving object", "catching a ball"), ("changes its shape", "squashing modelling clay"),
                     ("changes its direction", "hitting a tennis ball back over the net")],
                    hint="A force is a push or a pull.", reason="Forces can change an object's speed, direction or shape."),
    "s7u10v1k2": mt("s7u10v1k2q", "M", O, "Match each contact force to an example.",
                    [("normal force", "the floor pushes up on a box"), ("applied force", "you push the box"), ("friction", "the floor acts against the sliding box"),
                     ("tension", "a rope pulled tight from both ends"), ("spring force", "a stretched spring pulls back")],
                    hint="Friction opposes motion.", reason="Contact forces act only when objects touch.", skill="Application"),
    "s7u10v1k3": mc("s7u10v1k3q", "M", O, "PREDICT: the same block is pulled slowly across glass, wood and sandpaper. On which surface will the force meter show the biggest reading?",
                    ("sandpaper", "Yes – the roughest surface has the most friction."), [("glass", "Glass is the smoothest, so it has the least friction."), ("wood", "Wood is in the middle."),
                                                                                          ("all the same", "The surfaces are different, so the friction is different.")],
                    hint="Which surface grips the block most?", reason="Rougher surfaces → more friction → bigger pull needed.", skill="Prediction"),
    "s7u10v1k4": ex("s7u10v1k4q", "H", O, "The readings were 1.0 N on glass, 2.5 N on wood and 6.0 N on sandpaper. Explain the results.",
                    [("friction acts against the motion", ["friction"]), ("rougher surfaces grip more, so more friction / bigger pull", ["rough|grip|smooth"])],
                    "Friction acts against the motion. Rough surfaces grip each other more, so sandpaper has the most friction and needs the biggest pull; smooth glass has the least.",
                    hint="Why does sandpaper need the biggest pull?", need=2),
    "s7u10v1k5": cloze("s7u10v1k5q", O, "Complete the sentences about forces that act at a distance.", "Opposite charges {0}, and like charges {1}. Gravity, electrical and {2} forces act without touching.",
                       [["attract"], ["repel"], ["magnetic"]], "Magnets and charges both push and pull.", "Opposites attract, likes repel; gravity, electrical and magnetic forces act at a distance.",
                       mis=[(["repel"], "Opposite charges attract each other.")]),
    "s7u10v1k6": cloze("s7u10v1k6q", O, "Complete the sentences about force diagrams.", "Each arrow shows the {0} of a force, and the arrow's {1} shows its size. Force is measured in {2}.",
                       [["direction"], ["length", "size"], ["newtons", "newton", "N"]], "A longer arrow means a bigger force.", "Arrow direction = force direction; arrow length = size; unit: newtons (N)."),
    "s7u10v1k7": fill("s7u10v1k7q", O, "A 100 g apple is pulled down by gravity with about 1 N. About how big is the pull of gravity on a 500 g bag of sugar, in N?", [value(5, "N", "newtons")],
                      "500 g is five times 100 g.", "5 × 100 g → 5 × 1 N = about 5 N.", mis=[([value(500)], "Grams are not newtons. 100 g → 1 N, so 500 g → 5 N.")], skill="Application"),
}

# ---------------------------------------------------------------- 10.2 Gravity
O = "O2"
AT["10.2"] = {"s7u10v2k1": 9.2, "s7u10v2k2": 19.3, "s7u10v2k3": 30.0, "s7u10v2k4": 41.7, "s7u10v2k5": 54.4, "s7u10v2k6": 69.4, "s7u10v2k7": 87.3}
QS["10.2"] = {
    "s7u10v2k1": mt("s7u10v2k1q", "M", O, "Match each object to what gravity does to it.",
                    [("the planets", "keeps them in orbit around the Sun"), ("the Moon", "keeps it in orbit around the Earth"), ("you", "keeps you on the ground")],
                    hint="Gravity is a force of attraction.", reason="Gravity holds the Solar System together and keeps us on Earth."),
    "s7u10v2k2": ex("s7u10v2k2q", "H", O, "Why doesn't the Moon fall down onto the Earth?",
                    [("it is moving sideways", ["sideways|moving|speed"]), ("so it keeps falling around the Earth as the surface curves away", ["curv|around|round|orbit"])],
                    "The Moon is moving sideways, so as Earth pulls it in, Earth's surface curves away. It keeps falling around the Earth, in an orbit.",
                    hint="It is falling – but it is also moving sideways.", need=2),
    "s7u10v2k3": cloze("s7u10v2k3q", O, "Complete the sentence.", "Objects with larger {0} pull with a greater gravitational force.",
                       [["mass", "masses"]], "Why do we notice Earth's gravity so easily?", "The bigger the mass, the bigger the pull of gravity."),
    "s7u10v2k4": fill("s7u10v2k4q", O, "Complete: the further apart two objects are, the ______ the gravitational force between them.", ["weaker", "smaller", "less"],
                      "Astronauts far out in space feel almost weightless.", "More distance → weaker gravitational force.", mis=[(["stronger", "bigger"], "Further apart means a weaker pull.")]),
    "s7u10v2k5": fill("s7u10v2k5q", O, "Rain falls because Earth's gravity pulls every raindrop towards the ______ of the Earth.", ["centre", "center", "middle"],
                      "Gravity pulls towards the middle of the planet.", "Gravity pulls everything towards the centre of the Earth."),
    "s7u10v2k6": mt("s7u10v2k6q", "M", O, "Match each effect to the gravity that causes it.",
                    [("the tides", "the Moon's gravity pulling on the oceans"), ("the air staying around our planet", "Earth's gravity holding the atmosphere"), ("satellites staying in orbit", "Earth's gravity pulling them round")],
                    hint="Which one involves the Moon?", reason="Gravity is at work everywhere, from raindrops to the whole Solar System.", skill="Application"),
    "s7u10v2k7": ex("s7u10v2k7q", "H", O, "The Moon is smaller than the Earth. Why does it pull on the oceans much less strongly than the Earth pulls on you?",
                    [("the Moon has a smaller mass", ["mass|smaller|less matter"]), ("and it is much further away", ["far|distance|away"])],
                    "The Moon has a much smaller mass than the Earth, and it is much further away, so its gravitational pull is weaker.",
                    hint="Gravity depends on two things.", need=2),
}

# ---------------------------------------------------------------- 10.3 Mass and weight
O = "O3"
AT["10.3"] = {"s7u10v3k1": 9.1, "s7u10v3k2": 18.7, "s7u10v3k3": 30.7, "s7u10v3k4": 33.6, "s7u10v3k5": 47.5, "s7u10v3k6": 70.4, "s7u10v3k7": 78.6}
QS["10.3"] = {
    "s7u10v3k1": fill("s7u10v3k1q", O, "On Earth, gravity pulls on a 10 kg object with a force of about 98 N. What is this force called?", ["weight", "its weight"],
                      "It is the pull of gravity on the object.", "The pull of gravity on an object is its weight, in newtons.", mis=[(["mass"], "Mass is in kilograms. The pull of gravity, in newtons, is weight.")]),
    "s7u10v3k2": mc("s7u10v3k2q", "M", O, "The 10 kg object is taken to the Moon. What is its mass there?",
                    ("10 kg", "Yes – it still contains the same amount of matter."), [("16 kg", "16 N is its weight on the Moon, not its mass."), ("0 kg", "The matter has not gone anywhere."),
                                                                               ("about 1.6 kg", "Mass does not depend on gravity.")],
                    hint="Has any matter been added or taken away?", reason="Mass is the same everywhere; only weight changes.", skill="Reasoning"),
    "s7u10v3k3": fill("s7u10v3k3q", O, "In outer space, far from any planet, there is almost no gravity. About what is the 10 kg object's weight there, in N?", [value(0, "N", "newtons")],
                      "Weight is the pull of gravity.", "Almost no gravity → weight of about 0 N (but the mass is still 10 kg).", mis=[([value(10)], "10 is its mass in kg. With no gravity, the weight is about 0 N.")], skill="Application"),
    "s7u10v3k4": mt("s7u10v3k4q", "M", O, "Match each quantity to its description.",
                    [("mass", "the amount of matter, in kilograms – the same everywhere"), ("weight", "the pull of gravity, in newtons – changes from place to place")],
                    hint="Which one is measured on a force meter?", reason="Mass (kg) never changes; weight (N) depends on gravity."),
    "s7u10v3k5": cloze("s7u10v3k5q", O, "Complete the sentences.", "Mass is the amount of {0} in an object, measured in kilograms. Weight is the pull of {1}, measured in {2}.",
                       [["matter"], ["gravity"], ["newtons", "newton", "N"]], "People often mix them up!", "Mass = matter (kg); weight = pull of gravity (N)."),
    "s7u10v3k6": mt("s7u10v3k6q", "M", O, "A 10 kg mass is taken to different worlds. Match each world to its weight there.",
                    [("the Moon", "16 N"), ("Mars", "37 N"), ("Earth", "98 N"), ("Jupiter", "231 N")],
                    hint="Bigger worlds have stronger gravity.", reason="The mass stays 10 kg; the weight depends on each world's gravity.", skill="Data"),
    "s7u10v3k7": ex("s7u10v3k7q", "H", O, "An astronaut has a mass of 70 kg. Does her mass change on Mars? Does her weight change? Explain.",
                    [("mass stays 70 kg / does not change", ["mass"]), ("weight changes – less on Mars because gravity is weaker", ["weight|weigh|gravity|less|lighter"])],
                    "Her mass stays 70 kg, because she has the same amount of matter. Her weight changes: it is less on Mars, because Mars's gravity is weaker.",
                    hint="One depends on gravity; the other does not.", need=2),
}

# ---------------------------------------------------------------- 10.4 Air resistance
O = "O4"
AT["10.4"] = {"s7u10v4k1": 26.5, "s7u10v4k2": 38.7, "s7u10v4k3": 52.5, "s7u10v4k4": 80.5, "s7u10v4k5": 121.2, "s7u10v4k6": 159.7, "s7u10v4k7": 187.9}
QS["10.4"] = {
    "s7u10v4k1": cloze("s7u10v4k1q", O, "Complete the sentence about the skydiver.", "When the parachute opens, its large surface {0} greatly increases the air {1}, so he slows down.",
                       [["area"], ["resistance", "drag"]], "Think about how much air the parachute pushes against.", "Large surface area → more air resistance (drag) → slower fall."),
    "s7u10v4k2": mt("s7u10v4k2q", "M", O, "Match each person to what they do about drag.",
                    [("a racing cyclist", "crouches low over the handlebars to reduce drag"), ("an engineer", "tests vehicles in a wind tunnel"), ("a skydiver", "opens a parachute to increase drag")],
                    hint="Two want less drag; one wants more.", reason="Less drag = faster and less fuel; more drag = a safe, slow landing.", skill="Application"),
    "s7u10v4k3": mc("s7u10v4k3q", "M", O, "PREDICT: a flat sheet and a crumpled ball of the same paper are dropped together. Which lands first?",
                    ("the crumpled ball", "Yes – it has much less air resistance."), [("the flat sheet", "The flat sheet pushes against much more air."), ("both together", "They have the same weight, but different air resistance."),
                                                                                 ("neither – they float", "Gravity pulls both down.")],
                    hint="Which one pushes against more air?", reason="Same weight, but the flat sheet has far more air resistance.", skill="Prediction"),
    "s7u10v4k4": ex("s7u10v4k4q", "H", O, "Explain why the crumpled ball landed first, even though both have the same mass.",
                    [("same mass/weight so gravity pulls equally", ["same|equal|gravity"]), ("the flat sheet has a larger surface area so more air resistance", ["surface|area|air resistance|drag"])],
                    "Both have the same weight, so gravity pulls them equally. But the flat sheet has a much larger surface area, so it has much more air resistance, which slows it down.",
                    hint="Gravity is the same – what is different?", need=2),
    "s7u10v4k5": fill("s7u10v4k5q", O, "What do we call a space with no matter in it, not even air?", ["vacuum", "a vacuum"],
                      "Outer space is almost one.", "In a vacuum there is no air resistance, so a feather and a ball fall at the same rate."),
    "s7u10v4k6": mt("s7u10v4k6q", "M", O, "Match each scientist to their idea about gravity.",
                    [("Brahmagupta", "first described objects falling because of Earth's attraction"), ("Galileo Galilei", "objects of the same shape and size fall at the same rate"),
                     ("Isaac Newton", "published the Law of Universal Gravitation in 1687")],
                    hint="From the oldest to the newest.", reason="Newton 'stood on the shoulders of giants': he built on earlier work."),
    "s7u10v4k7": fill("s7u10v4k7q", O, "An astronaut has a mass of 70 kg on Earth. What is her mass on the Moon, in kg?", [value(70, "kg", "kilograms")],
                      "Does mass depend on gravity?", "Still 70 kg – mass does not change; only weight does.", mis=[([value(11.2), value(12)], "That would be a weight change. Mass stays the same.")], skill="Application"),
}
