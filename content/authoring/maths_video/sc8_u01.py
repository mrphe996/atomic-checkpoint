# -*- coding: utf-8 -*-
"""Science Stage 8 · Unit 1 Diet and Growth – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 1.1 Nutrients in food
O1, O2 = "O1", "O2"
AT["1.1"] = {"s8u01v1k1": 65.6, "s8u01v1k2": 77.99, "s8u01v1k3": 107.62, "s8u01v1k4": 154.86,
             "s8u01v1k5": 204.5, "s8u01v1k6": 266.75, "s8u01v1k7": 306.32}
QS["1.1"] = {
    "s8u01v1k1": mt("s8u01v1k1q", "M", O1, "Match each part of our food to its main job in the body.",
                    [("carbohydrates", "give us energy"), ("proteins", "growth and repair"), ("vitamins", "help the body work correctly"),
                     ("water", "a major part of blood and needed for chemical reactions"), ("fibre", "keeps the digestive system healthy")],
                    hint="Energy, building, controlling: which nutrient does which?",
                    reason="Carbohydrates fuel the body, proteins build and repair it, vitamins keep it working; water and fibre are not nutrients but are essential."),
    "s8u01v1k2": ms("s8u01v1k2q", "M", O1, "PREDICT: iodine solution is dropped on bread, sugar, potato and cheese. Which TWO will turn blue-black?",
                    ["bread", "potato"], [("sugar", "Sugar is a carbohydrate, but iodine only tests for starch."), ("cheese", "Cheese is mostly protein and fat.")],
                    hint="Iodine turns blue-black only when starch is present. Which foods are starchy?",
                    reason="Bread and potato are starchy foods, so they turn blue-black.", skill="Prediction"),
    "s8u01v1k3": ex("s8u01v1k3q", "H", O1, "Sugar is a carbohydrate, but it stayed orange-brown with iodine. Explain why.",
                    [("iodine tests only for starch", ["starch"]), ("sugar is not starch / is a simple carbohydrate", ["not starch|isn.t starch|simple|different|no starch"])],
                    "Iodine turns blue-black only with starch. Sugar is a carbohydrate, but it is a simple one, not starch, so the iodine stays orange-brown.",
                    hint="What does iodine test for? Is every carbohydrate starch?", need=2),
    "s8u01v1k4": cloze("s8u01v1k4q", O1, "Complete the sentences about fibre.",
                       "Fibre is a carbohydrate, but we cannot {0} it, so it is not a nutrient. It adds bulk to food, moves {1} through the gut and prevents {2}.",
                       [["digest", "break it down", "break down"], ["waste", "undigested food", "food"], ["constipation"]],
                       "Fibre passes through the gut without being used for energy.", "We cannot digest fibre; it adds bulk, moves waste through the gut and prevents constipation.",
                       mis=[(["absorb"], "Close – the reason is that our body cannot digest (break down) fibre.")]),
    "s8u01v1k5": cloze("s8u01v1k5q", O2, "A bear eats a lot before it hibernates. Complete the sentences about how its body stores energy.",
                       "One gram of fat has more than {0} the energy of one gram of carbohydrate, so the bear stores most of its energy as {1}. Its body breaks down {2} only when carbohydrates and fats run out.",
                       [["double", "twice", "two times", "2 times"], ["fat", "fats", "fat and oil"], ["protein", "proteins", "muscle"]],
                       "Compare the energy in one gram of fat and one gram of carbohydrate. What is used last?",
                       "Fat stores more than twice the energy per gram, so it is the main long-term store; protein (muscle) is broken down only when carbohydrates and fats run out.",
                       mis=[(["glycogen", "carbohydrate", "carbohydrates"], "The liver stores only a little carbohydrate (glycogen). Most stored energy is fat.")], diff="H", skill="Reasoning"),
    "s8u01v1k6": mt("s8u01v1k6q", "M", O1, "A doctor sees these problems. Match each one to the vitamin or mineral that is missing.",
                    [("struggles to see in dim light", "vitamin A"), ("bleeding gums and cuts that heal slowly", "vitamin C"),
                     ("the body cannot absorb enough calcium", "vitamin D"), ("tired and weak, not enough haemoglobin", "iron")],
                    hint="Think about each one's job: eyes, gums and healing, absorbing calcium, carrying oxygen.",
                    reason="A: eyes and skin; C: gums and healing; D: absorbing calcium; iron: haemoglobin that carries oxygen.", skill="Application"),
    "s8u01v1k7": fill("s8u01v1k7q", O2, "Fat gives 37 kJ per gram and carbohydrate gives 17 kJ per gram. How many more kilojoules are in 10 g of fat than in 10 g of carbohydrate?",
                      [value(200, "kJ", "kilojoules")], "Work out 10 × 37 and 10 × 17, then subtract.", "10 × 37 = 370 kJ; 10 × 17 = 170 kJ; 370 − 170 = 200 kJ more in the fat.",
                      mis=[([value(20)], "That is the difference for 1 g. Multiply by 10 for 10 g."), ([value(370)], "That is the energy in 10 g of fat. Now subtract the 170 kJ in 10 g of carbohydrate."),
                           ([value(170)], "That is the energy in 10 g of carbohydrate. Subtract it from the 370 kJ in 10 g of fat.")], diff="H", skill="Data"),
}
