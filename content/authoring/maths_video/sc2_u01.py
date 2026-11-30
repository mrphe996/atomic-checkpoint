# -*- coding: utf-8 -*-
"""Science Stage 2 · Unit 1 lesson videos (Camday's own script, spoken by Captain Pearl), with moving drawings (art_kids.py, art_earth.py)."""
from maths_video.prim import *
from maths_video.art_kids import sort_board, sort_go, pond, HOP
from maths_video.art_earth import habitats

VIDEOS = {}
HB, PD, SB = "hb", "pd", "sb"
GROUPS = ["mammal", "bird", "fish", "reptile"]
ZOO = [("🦜", 1), ("🐍", 3), ("🐠", 2), ("🐒", 0)]
AN = [("🐶", 0), ("🐔", 1), ("🐟", 2), ("🦎", 3)]
FOODS = ["meat", "plants", "both"]
EAT = [("🦁", 0), ("🐄", 1), ("🐻", 2), ("🐰", 1)]

VIDEOS["1.1"] = [
    SC("story", "Lost frog",
       S("Nina finds a frog on a dry, hot path. It looks tired.", EMO("👧", 600, 200, 100, on="Nina"), EMO("🐸", 760, 260, 80, id="f", on="a frog"), EMO("☀️", 900, 160, 80, on="dry, hot")),
       S("Where should the frog live? Let's find out.", T("Where should it **live**?", x=80, y=420))),
    SC("recall", "Living things need things",
       S("Let's remember. Living things need food and water to stay alive.", EMO("🍎", 620, 220, 90, on="food"), EMO("💧", 780, 220, 90, on="water")),
       S("Quick question. Does a plant need water?", T("Does a plant need water?", x=80, y=320, id="q"), wait=3),
       S("Yes!", TICK("q"), B("Yes!", x=80, y=390, color=GREEN))),
    SC("idea", "A home with everything it needs",
       S("A habitat is the place where a plant or animal lives.", ART(PD, pond(), 520, 150, 460), HIDE(PD, ["frog", "fly", "leaf", "lW", "lF", "lS"]), B("habitat", x=80, y=200, color=BLUE, on="habitat")),
       S("A good habitat gives it food, water and shelter. Shelter is a safe place to hide and rest.", GLOW(PD, "wat", on="water"), SHOW(PD, "lW", on="water"), SHOW(PD, ["fly", "lF"], on="food"), SHOW(PD, ["leaf", "lS"], on="shelter", pt=True), T("food, water, **shelter**", x=80, y=270, w=440, on="shelter")),
       S("A pond is a good habitat for a frog. It has water, insects to eat, and leaves to hide under.", SHOW(PD, "frog", on="for a frog"), PA(PD, "fly", [{"transform": "translate(0,0)"}, {"transform": "translate(-14px,8px)"}], 0.5, rep="end", dir="alternate", fill="none", on="insects", pt=True), PA(PD, "frog", HOP, 1.0, fill="both", on="hide under"))),
    SC("idea", "Fitting the habitat",
       S("Animals fit their habitats. A camel can go a long time without water. So it can live in the hot, dry desert.", ART(HB, habitats(), 520, 160, 460), HIDE(HB, ["hA", "hR", "aA", "aR"]), GLOW(HB, "aD", on="camel", pt=True), T("no water for a long time", x=80, y=200, w=440, on="long time")),
       S("A polar bear has thick fur. It keeps warm on the cold ice.", SHOW(HB, ["hA", "aA"], on="polar bear", pt=True), T("**thick fur** keeps it warm", x=80, y=270, w=440, on="thick fur"))),
    SC("ido", "Watch me",
       S("Watch me find a habitat for a squirrel. It needs nuts to eat, and a tree to hide in. A forest is perfect!", EMO("🐿️", 620, 300, 90, id="sq"), EMO("🌰", 800, 200, 60, on="nuts"), EMO("🌳", 880, 260, 150, on="a tree"), MOVE("sq", 220, -40, on="A forest", dur=1), B("forest", x=80, y=220, color=GREEN, on="A forest"))),
    SC("wedo", "Together",
       S("Let's think together. A monkey climbs and eats fruit. Which habitat fits: a jungle, or the ice? Think with me.", ART(HB, habitats(), 520, 160, 460), HIDE(HB, ["hD", "aD", "aR"]), EMO("🐒", 140, 300, 80), wait=3),
       S("A jungle! Lots of trees and fruit.", SHOW(HB, "aR", at=0.1, pt=True), GLOW(HB, "hR", at=0.3), B("jungle", x=80, y=200, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. Where does a fish live? Up a tree, in water, or in a desert? Pause the video and choose.", EMO("🐟", 700, 260, 100, on="fish"), pause="1.1-k1", do=[PAUSE("Where does a fish live?")]),
       S("In water!", B("in water", x=80, y=200, color=GREEN), EMO("🌊", 860, 300, 90, at=0.1)),
       S("One more. Which animal is best suited to the cold ice? A monkey, a camel, or a penguin? Pause the video and choose.", pause="1.1-k2", do=[PAUSE("Which animal is best suited to the cold ice?")]),
       S("The penguin! Thick feathers and fat keep it warm.", B("penguin", x=80, y=280, color=GREEN), EMO("🐧", 700, 420, 80, at=0.1), EMO("🧊", 820, 440, 70, at=0.2))),
    SC("error", "Spot the mistake",
       S("Kiko said: a lion's habitat is the zoo. Can you spot the mistake?", EMO("🦁", 700, 240, 110), T("habitat = zoo?", x=80, y=200, id="bad", on="the zoo"), wait=3),
       S("A zoo keeps animals. But a lion's natural habitat is where it lives in the wild: the grasslands.", CROSS("bad", on="A zoo keeps"), EMO("🌾", 860, 300, 110, on="grasslands"), B("grasslands", x=80, y=290, color=GREEN, on="grasslands"))),
    SC("life", "In real life",
       S("We can help habitats. Leave water out for birds. Plant flowers for bees. Keep ponds clean.", EMO("🐦", 620, 220, 80, on="birds"), EMO("🐝", 760, 220, 80, on="bees"), EMO("🪷", 900, 220, 80, on="ponds"))),
    SC("story", "Back to the frog",
       S("So Nina takes the frog to a pond. It has water, food and shelter. Splash!", ART(PD, pond(), 520, 150, 460), PA(PD, "frog", HOP, 1.0, fill="both", on="Splash"))),
    SC("summary", "Remember",
       S("Let's remember. A habitat is where a plant or animal lives.", T("**Habitat**: where it lives.", x=80, y=190)),
       S("It gives food, water and shelter. Animals fit their habitats.", T("Food, water, **shelter**.", x=80, y=260), T("Animals **fit** their habitats.", x=80, y=330))),
]

VIDEOS["1.2"] = [
    SC("story", "Zoo trip",
       S("At the zoo, Ali sees a parrot, a snake, a goldfish and a monkey. They all look so different!", ART(SB, sort_board(ZOO, GROUPS), 520, 150, 460), HIDE(SB, ["b0", "b1", "b2", "b3"]), GLOW(SB, "i0", on="parrot"), GLOW(SB, "i1", on="snake"), GLOW(SB, "i2", on="goldfish"), GLOW(SB, "i3", on="monkey")),
       S("How can we sort animals into groups? Let's find out.", SHOW(SB, ["b0", "b1", "b2", "b3"], stag=0.2, on="groups"), T("How do we **sort** animals?", x=80, y=420, w=440))),
    SC("recall", "Habitats",
       S("Let's remember. A habitat gives an animal food, water and shelter.", T("habitat: food, water, shelter", x=80, y=190, w=440, on="habitat")),
       S("Quick question. Where does a camel live?", EMO("🐫", 700, 260, 100), T("camel → ?", x=80, y=290, id="q"), wait=3),
       S("The desert!", TICK("q"), B("desert", x=80, y=370, color=GREEN), EMO("🏜️", 860, 280, 90, at=0.1))),
    SC("idea", "Groups of animals",
       S("Mammals have hair or fur. They feed their babies milk.", ART(SB, sort_board(AN, GROUPS), 520, 150, 460), *sort_go(SB, AN, GROUPS, ["Mammals", None, None, None]), T("**mammals**: fur, milk", x=80, y=190, w=440, on="Mammals")),
       S("Birds have feathers and lay eggs.", *sort_go(SB, AN, GROUPS, [None, "Birds", None, None]), T("**birds**: feathers, eggs", x=80, y=250, w=440, on="Birds")),
       S("Fish have scales and fins, and live in water.", *sort_go(SB, AN, GROUPS, [None, None, "Fish", None]), T("**fish**: scales, fins", x=80, y=310, w=440, on="Fish")),
       S("Reptiles have dry, scaly skin, like a lizard.", *sort_go(SB, AN, GROUPS, [None, None, None, "Reptiles"]), T("**reptiles**: dry, scaly skin", x=80, y=370, w=440, on="Reptiles"))),
    SC("idea", "What do animals eat?",
       S("Some animals eat only meat, like lions. Some eat plants and meat, like bears.", ART(SB, sort_board(EAT, FOODS), 520, 150, 460), *sort_go(SB, EAT, FOODS, ["lions", None, "bears", None])),
       S("And some eat only plants. Like a cow, eating grass all day!", *sort_go(SB, EAT, FOODS, [None, "cow", None, "all day"]))),
    SC("ido", "Watch me",
       S("Watch me sort a cat. It has fur, and feeds its kittens milk. So a cat is a mammal!", EMO("🐈", 700, 260, 110), T("fur ✓ milk ✓", x=80, y=210, on="It has fur"), B("mammal", x=80, y=290, color=GREEN, on="a mammal"))),
    SC("wedo", "Together",
       S("Let's sort together. A shark has fins and lives in the sea. Which group? Think with me.", ART(SB, sort_board([("🦈", 2)], GROUPS), 520, 150, 460), wait=3),
       S("Fish!", *sort_go(SB, [("🦈", 2)], GROUPS, at=0.1), B("fish", x=80, y=200, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. Which animal has feathers? A dog, a parrot, or a snake? Pause the video and choose.", EMO("🐶", 620, 240, 80), EMO("🦜", 760, 240, 80), EMO("🐍", 900, 240, 80), pause="1.2-k1", do=[PAUSE("Which animal has feathers?")]),
       S("The parrot! It is a bird.", B("parrot", x=80, y=200, color=GREEN)),
       S("One more. What does a rabbit eat? Stones, meat, or plants? Pause the video and choose.", EMO("🐰", 700, 420, 90, on="rabbit"), pause="1.2-k2", do=[PAUSE("What does a rabbit eat?")]),
       S("Plants! Carrots, grass and leaves.", B("plants", x=80, y=300, color=GREEN), EMO("🥕", 840, 420, 70, at=0.1))),
    SC("error", "Spot the mistake",
       S("Kiko said: a whale lives in water, so it is a fish. Can you spot the mistake?", EMO("🐋", 720, 250, 130), T("whale = fish?", x=80, y=210, id="bad", on="it is a fish"), wait=3),
       S("A whale breathes air, and feeds its baby milk. So it is a mammal!", CROSS("bad", on="breathes air"), B("whale = mammal", x=80, y=300, color=GREEN, on="a mammal"))),
    SC("life", "In real life",
       S("Zoo keepers know each animal's group and food. They give lions meat, and give zebras grass.", EMO("🦁", 640, 220, 80, on="lions"), EMO("🍖", 760, 230, 60, on="meat"), EMO("🦓", 640, 360, 80, on="zebras"), EMO("🌾", 760, 370, 60, on="grass"))),
    SC("story", "Back to the zoo",
       S("So the parrot is a bird, the snake is a reptile, the goldfish is a fish, and the monkey is a mammal!", ART(SB, sort_board(ZOO, GROUPS), 520, 150, 460), *sort_go(SB, ZOO, GROUPS, ["parrot", "snake", "goldfish", "monkey"]))),
    SC("summary", "Remember",
       S("Let's remember. Mammals, birds, fish and reptiles are animal groups.", T("**mammals**, **birds**, **fish**, **reptiles**", x=80, y=190, w=460)),
       S("Animals eat plants, meat, or both.", T("Plants, meat, or **both**.", x=80, y=300))),
]
