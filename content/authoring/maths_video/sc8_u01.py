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

# ---------------------------------------------------------------- 1.2 A balanced diet
O3 = "O3"
AT["1.2"] = {"s8u01v2k1": 13.1, "s8u01v2k2": 17.1, "s8u01v2k3": 33.3, "s8u01v2k4": 57.3, "s8u01v2k5": 77.0, "s8u01v2k6": 99.3, "s8u01v2k7": 119.6}
QS["1.2"] = {
    "s8u01v2k1": cloze("s8u01v2k1q", O3, "Complete the sentence.", "The energy in food is measured in {0} or kilocalories. To keep a healthy body mass, we balance the energy we take in with the energy we {1}.",
                       [["kilojoules", "kJ", "kilojoule"], ["use", "use up", "spend"]], "It is shown on food labels.", "Energy in (kJ from food) should balance energy out (activity and body processes)."),
    "s8u01v2k2": fill("s8u01v2k2q", O3, "If you take in more energy than you use, how is the extra stored in the body?", ["fat", "as fat", "body fat"],
                      "It is the body's main energy store.", "Extra energy is stored as fat.", mis=[(["muscle"], "Extra energy is stored as fat, not muscle.")]),
    "s8u01v2k3": mt("s8u01v2k3q", "M", O3, "Match each person to what they especially need.",
                    [("a growing child", "plenty of calcium and protein for bones and muscles"), ("an older adult", "more vitamin D and fibre"), ("a very active athlete", "more energy from food")],
                    hint="Energy needs depend on age, sex and activity.", reason="Not everyone needs the same amount of each nutrient.", skill="Application"),
    "s8u01v2k4": fill("s8u01v2k4q", O3, "On a healthy eating plate, what fraction should be fruit and vegetables?", ["half", "1/2", "a half", "one half", "50%"],
                      "It is the biggest part of the plate.", "Half fruit and vegetables, a quarter starchy foods, a quarter protein.", mis=[(["a quarter", "1/4", "quarter"], "A quarter is starchy foods, and a quarter protein. Fruit and vegetables are half.")]),
    "s8u01v2k5": mt("s8u01v2k5q", "M", O3, "Match each kind of malnutrition to its effect.",
                    [("a severe lack of protein", "kwashiorkor"), ("much more energy than is used, for a long time", "obesity"), ("eating too little", "a weak and tired body")],
                    hint="Malnutrition can be too little OR too much.", reason="Malnutrition means not getting the right amounts of nutrients."),
    "s8u01v2k6": mc("s8u01v2k6q", "M", O3, "Why is the egg filling an important part of the balanced lunch box?",
                    ("It gives protein for growth and repair.", "Yes – the body uses protein to grow and repair cells."), [("It gives fibre for the gut.", "Fibre comes from the wholegrain bread, carrots and orange."),
                                                                                                                ("It gives vitamin C.", "Vitamin C comes from the orange."), ("It keeps you hydrated.", "The water does that.")],
                    hint="Eggs are a protein food.", reason="Each item in the lunch box gives different nutrients.", skill="Application"),
    "s8u01v2k7": ms("s8u01v2k7q", "M", O3, "A friend's lunch is crisps, chocolate and a fizzy drink. Which TWO things is it missing most?",
                    ["protein", "vitamins and fibre from fruit and vegetables"], [("sugar", "Chocolate and fizzy drinks already contain lots of sugar."), ("fat", "Crisps and chocolate already contain plenty of fat.")],
                    reason="It has plenty of sugar and fat, but no protein food and no fruit or vegetables.", skill="Reasoning"),
}

# ---------------------------------------------------------------- 1.3 Healthy and unhealthy habits
O4 = "O4"
AT["1.3"] = {"s8u01v3k1": 10.5, "s8u01v3k2": 34.0, "s8u01v3k3": 56.8, "s8u01v3k4": 69.9, "s8u01v3k5": 117.2, "s8u01v3k6": 131.3, "s8u01v3k7": 173.3}
QS["1.3"] = {
    "s8u01v3k1": fill("s8u01v3k1q", O4, "About how many hours of good-quality sleep help you feel rested and help your brain work better?", [value(8, "hours", "h", "hrs")],
                      "Most of a night.", "About 8 hours of good-quality sleep.", skill="Knowledge"),
    "s8u01v3k2": mt("s8u01v3k2q", "M", O4, "Match each kind of exercise to its main benefit.",
                    [("running and jumping", "strengthen the heart"), ("lifting weights", "builds muscle strength"), ("stretching and yoga", "make joints and muscles flexible")],
                    hint="Always warm up and cool down too!", reason="Different exercise helps the heart, muscles and joints in different ways."),
    "s8u01v3k3": fill("s8u01v3k3q", O4, "A student's resting heart rate fell from 78 to 69 beats per minute after eight weeks of exercise. By how many beats per minute did it fall?", [value(9, "bpm", "beats per minute", "beats")],
                      "Subtract the new rate from the old rate.", "78 − 69 = 9 beats per minute.", mis=[([value(147)], "Subtract, do not add.")], skill="Data"),
    "s8u01v3k4": ex("s8u01v3k4q", "H", O4, "Why does a stronger heart need fewer beats per minute at rest?",
                    [("a stronger heart pumps more blood with each beat", ["more blood|each beat|per beat|stronger"]), ("so fewer beats give the body the blood/oxygen it needs", ["fewer|less|same amount|enough|oxygen|need"])],
                    "A stronger heart muscle pumps more blood with each beat, so it needs fewer beats per minute to send the same amount of blood and oxygen around the body.",
                    hint="What changes about each beat?", need=2),
    "s8u01v3k5": mt("s8u01v3k5q", "M", O4, "Match each substance in tobacco smoke to its effect.",
                    [("nicotine", "addictive; raises heart rate and blood pressure"), ("carbon monoxide", "stops the blood carrying oxygen"), ("tar", "coats the lungs and raises the risk of lung cancer")],
                    hint="Which one is addictive?", reason="Smoking and vaping are very harmful – to smokers and to people nearby."),
    "s8u01v3k6": mc("s8u01v3k6q", "M", O4, "Why does a growing demand for meat affect forests?",
                    ("More land is needed for grazing and animal feed, so forests are cut down.", "Yes – this leads to deforestation."),
                    [("Cattle eat the trees.", "Cattle eat grass and feed; the land is cleared to grow it."), ("Meat factories are built in forests.", "The main cause is land for grazing and feed."),
                     ("Methane from cattle kills trees.", "Methane is a greenhouse gas; the forests are lost because land is cleared.")],
                    hint="Where do the cattle and their food grow?", reason="More meat → more land for grazing and feed → deforestation.", skill="Reasoning"),
    "s8u01v3k7": fill("s8u01v3k7q", O4, "Which nutrient is needed for the growth and repair of cells?", ["protein", "proteins"],
                      "Meat, fish, eggs and beans are rich in it.", "Proteins are needed for growth and repair.", mis=[(["carbohydrates", "carbohydrate"], "Carbohydrates give energy; proteins build and repair.")]),
}
