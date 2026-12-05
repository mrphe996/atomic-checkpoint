# -*- coding: utf-8 -*-
"""Science Stage 8 · Unit 2 Human Body Systems – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 2.1 The musculoskeletal system
O = "O1"
AT["2.1"] = {"s8u02v1k1": 49.8, "s8u02v1k2": 76.1, "s8u02v1k3": 104.3, "s8u02v1k4": 117.7, "s8u02v1k5": 148.3, "s8u02v1k6": 155.0, "s8u02v1k7": 180.8}
QS["2.1"] = {
    "s8u02v1k1": mt("s8u02v1k1q", "M", O, "Match each part of the skeleton to its job.",
                    [("the skull", "protects the brain"), ("the ribs", "protect the heart and lungs"), ("the whole skeleton", "gives the body support and shape, and allows movement")],
                    hint="Which organs are inside the skull and the rib cage?", reason="The skeleton supports, shapes, moves and protects the body."),
    "s8u02v1k2": fill("s8u02v1k2q", O, "Joints in the skull and the pelvis do not move at all. What are they called?", ["fixed joints", "fixed", "fixed joint"],
                      "They are 'fixed' in place.", "Joints that do not move are fixed joints.", mis=[(["hinge", "hinge joints"], "Hinge joints move back and forth. Skull joints do not move: they are fixed.")]),
    "s8u02v1k3": mt("s8u02v1k3q", "M", O, "Match each kind of joint to an example.",
                    [("ball-and-socket joint", "shoulder and hip"), ("hinge joint", "elbow and knee"), ("fixed joint", "skull")],
                    hint="Which joint can move in a full circle?", reason="Ball-and-socket: many directions; hinge: one direction; fixed: none.", skill="Application"),
    "s8u02v1k4": mc("s8u02v1k4q", "M", O, "PREDICT: the model arm has an elastic strip as the biceps. Will the arm bend if we push the elastic, or only if we pull it?",
                    ("Only if we pull it.", "Yes – pushing the elastic just makes it bend."), [("Only if we push it.", "Pushing the elastic just makes it bend; nothing moves."),
                                                                                          ("Either way.", "Try it: pushing does not move the arm."), ("Neither.", "Pulling the elastic shortens it and lifts the lower arm.")],
                    hint="Can you push with a piece of string?", reason="Like the elastic, a muscle can only pull.", skill="Prediction"),
    "s8u02v1k5": ex("s8u02v1k5q", "H", O, "Explain why muscles work in antagonistic pairs.",
                    [("a muscle can only pull / contract, never push", ["only pull|cannot push|can.t push|only contract|can only"]), ("so a second muscle pulls the other way, e.g. biceps and triceps", ["pair|other|opposite|biceps|triceps|second"])],
                    "A muscle can only pull, by contracting; it cannot push. So muscles work in pairs that pull in opposite directions: the biceps bends the arm and the triceps straightens it.",
                    hint="What can a muscle NOT do?", need=2),
    "s8u02v1k6": fill("s8u02v1k6q", O, "Skeletal muscles are attached to bones by tough cords. What are they called?", ["tendons", "tendon"],
                      "They start with t.", "Tendons attach muscles to bones.", mis=[(["ligaments", "ligament"], "Ligaments join bone to bone. Tendons join muscle to bone.")]),
    "s8u02v1k7": cloze("s8u02v1k7q", O, "Complete the sentence.", "To bend your arm, the {0} contracts and pulls the lower arm up, while the {1} relaxes.",
                       [["biceps"], ["triceps"]], "The biceps is on the front of the upper arm.", "Bend: biceps contracts, triceps relaxes. Straighten: the opposite.",
                       mis=[(["triceps"], "The triceps straightens the arm. To bend it, the biceps contracts.")]),
}

# ---------------------------------------------------------------- 2.2 The respiratory system
AT["2.2"] = {"s8u02v2k1": 22.1, "s8u02v2k2": 49.0, "s8u02v2k3": 75.8, "s8u02v2k4": 104.3, "s8u02v2k5": 129.3, "s8u02v2k6": 173.8, "s8u02v2k7": 211.5}
QS["2.2"] = {
    "s8u02v2k1": cloze("s8u02v2k1q", "O2", "Complete the path of air into the lungs.", "trachea → two {0} → smaller tubes called {1} → tiny air sacs called {2}",
                       [["bronchi", "bronchus"], ["bronchioles", "bronchiole"], ["alveoli", "alveolus"]], "The tubes get smaller and smaller.", "Trachea → bronchi → bronchioles → alveoli."),
    "s8u02v2k2": mt("s8u02v2k2q", "M", "O2", "Breathing in: match each part to what happens.",
                    [("intercostal muscles", "contract, pulling the ribs up and out"), ("diaphragm", "contracts and moves down"), ("air pressure in the lungs", "drops, so air rushes in")],
                    hint="The chest gets bigger.", reason="A bigger chest → lower pressure inside → air from outside rushes in."),
    "s8u02v2k3": mc("s8u02v2k3q", "M", "O3", "PREDICT: room air is pumped through one tube of limewater, and a student breathes out through a straw into another. Which limewater will turn milky first?",
                    ("the tube with breathed-out air", "Yes – breathed-out air has much more carbon dioxide."), [("the tube with room air", "Room air has very little carbon dioxide."),
                                                                                                       ("both at the same time", "The two airs contain very different amounts of carbon dioxide."), ("neither", "Limewater turns milky with carbon dioxide.")],
                    hint="Which air has more carbon dioxide?", reason="Our cells make carbon dioxide in respiration.", skill="Prediction"),
    "s8u02v2k4": ex("s8u02v2k4q", "H", "O3", "Explain why the breathed-out air turned the limewater milky faster.",
                    [("limewater turns milky with carbon dioxide", ["carbon dioxide|co2"]), ("breathed-out air has much more CO2, made by cells in respiration", ["more|respiration|cells|100|hundred|4"])],
                    "Limewater turns milky with carbon dioxide. Breathed-out air has about 4% carbon dioxide, a hundred times more than room air, because our cells make carbon dioxide in respiration.",
                    hint="Where does the extra carbon dioxide come from?", need=2),
    "s8u02v2k5": fill("s8u02v2k5q", "O3", "Air breathed in has 21% oxygen; air breathed out has 16%. What percentage of the air is oxygen taken in by the body?", [value(5, "%", "percent", "per cent")],
                      "Subtract the two percentages.", "21% − 16% = 5% of the air is oxygen taken into the blood.", mis=[([value(37)], "Subtract, do not add.")], skill="Data"),
    "s8u02v2k6": cloze("s8u02v2k6q", "O3", "Complete the sentences about gas exchange.",
                       "Gases move by {0}, from an area of high concentration to an area of {1} concentration. The walls of the alveoli and capillaries are only one {2} thick, so gases pass through quickly.",
                       [["diffusion"], ["low", "lower"], ["cell"]], "Particles spread out from where there are many to where there are few.", "Diffusion: high → low concentration, through very thin walls."),
    "s8u02v2k7": mt("s8u02v2k7q", "M", "O3", "Match each word to its meaning.",
                    [("breathing", "moving air into and out of the lungs"), ("respiration", "a chemical process in cells that releases energy from food"),
                     ("aerobic respiration", "glucose + oxygen → carbon dioxide + water")],
                    hint="Breathing and respiration are different!", reason="Breathing is physical; respiration is chemical, in the mitochondria."),
}

# ---------------------------------------------------------------- 2.3 The circulatory system
O = "O4"
AT["2.3"] = {"s8u02v3k1": 19.8, "s8u02v3k2": 34.2, "s8u02v3k3": 61.3, "s8u02v3k4": 76.3, "s8u02v3k5": 94.8, "s8u02v3k6": 118.8, "s8u02v3k7": 145.6}
QS["2.3"] = {
    "s8u02v3k1": fill("s8u02v3k1q", O, "The heart is a double pump. The right side pumps deoxygenated blood to which organs?", ["lungs", "the lungs", "lung"],
                      "Where does blood pick up oxygen?", "Right side → lungs; left side → the rest of the body.", mis=[(["body", "the body"], "The LEFT side pumps to the body. The right side pumps to the lungs.")]),
    "s8u02v3k2": mt("s8u02v3k2q", "M", O, "Match each blood vessel to its job.",
                    [("arteries", "carry blood away from the heart"), ("veins", "carry blood back to the heart"), ("capillaries", "connect them and deliver oxygen and nutrients to cells")],
                    hint="Arteries – Away.", reason="Arteries away, veins back, capillaries in between."),
    "s8u02v3k3": mc("s8u02v3k3q", "M", O, "Which part of the blood transports glucose and carbon dioxide, and which part carries oxygen?",
                    ("plasma; red blood cells", "Yes – dissolved substances travel in plasma; haemoglobin in red cells carries oxygen."),
                    [("red blood cells; plasma", "That is the wrong way round."), ("platelets; white blood cells", "Platelets clot blood; white cells defend the body."),
                     ("white blood cells; platelets", "Neither of these carries oxygen.")],
                    hint="Which part is red because of haemoglobin?", reason="Plasma carries dissolved substances; red blood cells carry oxygen.", skill="Data"),
    "s8u02v3k4": fill("s8u02v3k4q", O, "An adult has about 5 litres of blood, and about 55% of it is plasma. About how many litres of plasma is that?", [value(2.75, "litres", "L", "l", "liters")],
                      "Find 55% of 5 litres.", "0.55 × 5 = 2.75 litres.", mis=[([value(275)], "Use 55% as 0.55, not 55."), ([value(2.25)], "That is the other 45%.")], skill="Application"),
    "s8u02v3k5": ex("s8u02v3k5q", "H", O, "How do the structure and shape of a red blood cell help it carry oxygen?",
                    [("no nucleus – more room for haemoglobin", ["nucleus|room|space|haemoglobin|hemoglobin"]), ("biconcave disc – large surface area to take in and release oxygen quickly", ["surface area|biconcave|disc|shape"])],
                    "It has no nucleus, leaving more room for haemoglobin, and its biconcave disc shape gives a large surface area, so it takes in and releases oxygen quickly.",
                    hint="Think about what is missing and what shape it is.", need=2),
    "s8u02v3k6": mt("s8u02v3k6q", "M", O, "Match each part of the blood to its job.",
                    [("red blood cells", "carry oxygen using haemoglobin"), ("white blood cells", "defend the body against pathogens"), ("platelets", "help blood clot and form scabs"),
                     ("plasma", "transports dissolved glucose, nutrients and carbon dioxide")],
                    hint="Which part helps a cut stop bleeding?", reason="Each part of the blood has its own job."),
    "s8u02v3k7": fill("s8u02v3k7q", O, "Which blood group is the universal donor?", ["O negative", "O-", "O−", "O neg", "type O negative", "O negative blood"],
                      "It can be given safely to anyone.", "O negative blood can be given to anyone, so it is in high demand for emergencies.",
                      mis=[(["AB positive", "AB+"], "AB positive people are universal RECIPIENTS. The universal donor is O negative.")]),
}
