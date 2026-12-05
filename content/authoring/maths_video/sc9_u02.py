# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 2 Excretion – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 2.1 How does the human excretory system work?
AT["2.1"] = {"s9u02v1k1": 57.4, "s9u02v1k2": 66.6, "s9u02v1k3": 76.7, "s9u02v1k4": 107.6, "s9u02v1k5": 155.6, "s9u02v1k6": 182.5, "s9u02v1k7": 195.6}
QS["2.1"] = {
    "s9u02v1k1": mt("s9u02v1k1q", "M", "O1", "Match each excretory organ to what it removes.",
                    [("lungs", "carbon dioxide and water vapour"), ("skin", "water, salts and a little urea, in sweat"), ("kidneys", "excess water, salts and urea, in urine")],
                    hint="Breath, sweat, urine.", reason="Excretion removes waste made by metabolism."),
    "s9u02v1k2": fill("s9u02v1k2q", "O1", "Urea is made when the body breaks down which nutrient?", ["protein", "proteins"],
                      "Eating more of it than you need means more urea.", "Urea comes from breaking down proteins.", mis=[(["fat", "fats", "carbohydrate"], "Urea contains nitrogen, which comes from proteins.")]),
    "s9u02v1k3": mc("s9u02v1k3q", "M", "O1", "PREDICT: a student breathes out gently onto a cold mirror. What will appear?",
                    ("a misty patch of tiny water droplets", "Yes – water vapour in the breath condenses."), [("nothing at all", "Breathed-out air contains water vapour."), ("a white powder", "The mist is water, which slowly disappears."),
                                                                                                       ("ice crystals", "The mirror is cold, not freezing.")],
                    hint="What do you see when you breathe on a window in winter?", reason="Water vapour condenses on a cold surface.", skill="Prediction"),
    "s9u02v1k4": ex("s9u02v1k4q", "H", "O1", "Explain what appeared on the mirror, and why this shows the lungs are excretory organs.",
                    [("water vapour in breath condensed into droplets", ["water|vapour|condens"]), ("the water vapour is made by respiration in cells, so the lungs excrete it", ["respiration|cells|waste|excret"])],
                    "Breathed-out air contains water vapour, made in our cells by respiration. It condensed into droplets on the cold mirror. Getting rid of this waste shows the lungs are excretory organs.",
                    hint="Where does the water vapour come from?", need=2),
    "s9u02v1k5": fill("s9u02v1k5q", "O2", "An adult loses about 1.5 L of water in urine, 0.5 L in sweat and almost 0.5 L in breath each day. About how much water is lost in total, in litres?",
                      ["2.5", "/^\\s*(about\\s+|around\\s+|almost\\s+)?(2\\.4|2\\.45|2\\.5)\\s*(l|litres|liters)?\\s*\\.?\\s*$/i"],
                      "Add the three amounts.", "1.5 + 0.5 + almost 0.5 ≈ 2.5 litres a day.", mis=[(["1.5"], "That is only the urine. Add the sweat and breath too.")], skill="Data"),
    "s9u02v1k6": mt("s9u02v1k6q", "M", "O3", "Match each part of the excretory system to its job.",
                    [("ureter", "carries urine from a kidney to the bladder"), ("bladder", "stores urine"), ("urethra", "urine leaves the body through it"), ("renal vein", "carries cleaned blood away from the kidney")],
                    hint="Ureter: kidney → bladder. Urethra: bladder → out.", reason="Kidneys → ureters → bladder → urethra.", skill="Knowledge"),
    "s9u02v1k7": cloze("s9u02v1k7q", "O4", "Complete how a kidney works.", "Blood enters through the renal {0}. The kidney filters out urea, excess water and excess {1}. Clean blood leaves through the renal {2}.",
                       [["artery"], ["salts", "salt"], ["vein"]], "Arteries in, veins out.", "Renal artery in → filtering → renal vein out; urine goes to the bladder.",
                       mis=[(["vein"], "Blood ENTERS the kidney through the renal artery.")]),
}
