# -*- coding: utf-8 -*-
"""Science Stage 1 · Unit 1 lesson videos (Camday's own script, spoken by Ranger Hoot), with moving drawings (art_kids.py, art_plant.py)."""
from maths_video.prim import *
from maths_video.art_kids import sort_board, sort_go, growth, grow_on
from maths_video.art_plant import plant_parts, drink, grow, wilt

VIDEOS = {}
SB, GR, PP = "sb", "gr", "pp"
ALIVE = ["alive", "not alive"]
PARK = [("🐶", 0), ("🌳", 0), ("🪨", 1), ("🚗", 1)]
AROUND = [("🐦", 0), ("🪑", 1), ("🐞", 0), ("✏️", 1), ("🌾", 0), ("⚽", 1)]
PARTS = ["lRoot", "lStem", "lLeaf", "lFlower"]

VIDEOS["1.1"] = [
    SC("story", "A walk in the park",
       S("Mia walks in the park with her dog. She sees a tree, a rock and a toy car.", ART(SB, sort_board(PARK, ALIVE), 520, 150, 460), HIDE(SB, ["b0", "b1"]), EMO("👧", 140, 300, 90, on="Mia"), GLOW(SB, "i0", on="her dog"), GLOW(SB, "i1", on="a tree"), GLOW(SB, "i2", on="a rock"), GLOW(SB, "i3", on="toy car")),
       S("Which ones are alive? Let's find out.", SHOW(SB, ["b0", "b1"], stag=0.3, on="alive"), T("Which ones are **alive**?", x=80, y=420))),
    SC("recall", "Look and think",
       S("Let's remember. Living things need food and water.", EMO("🍎", 680, 240, 90, on="food"), EMO("💧", 840, 240, 90, on="water"), T("food and water", x=80, y=210, on="Living things")),
       S("Quick question. What does a dog need every day?", EMO("🐶", 760, 440, 90), T("A dog needs …?", x=80, y=300, id="q"), wait=3),
       S("Food and water!", TICK("q"), B("food and water", x=80, y=370, color=GREEN))),
    SC("idea", "Living things",
       S("A dog is alive. It eats, drinks, breathes and moves. It grows bigger, and one day it can have puppies.", ART(GR, growth(["🐶", "🐕", "🐶🐶"], ["puppy", "dog", "puppies"]), 520, 150, 460), *grow_on(GR, 3, ["A dog", "grows bigger", "puppies"]),
         T("**eats**, **drinks**", x=80, y=190, on="eats"), T("**breathes**, **moves**", x=80, y=240, on="breathes"), T("**grows**", x=80, y=290, on="grows")),
       S("A rock is not alive. It does not eat. It does not grow. It cannot make baby rocks.", OUT(GR), EMO("🪨", 760, 300, 140, id="rk", on="A rock"), T("does not **eat**", x=80, y=380, on="does not eat"), T("does not **grow**", x=80, y=430, on="does not grow"), T("no baby rocks", x=80, y=480, on="baby rocks"))),
    SC("idea", "Plants are alive too",
       S("A plant cannot walk. But is it alive?", EMO("🌳", 760, 280, 160), T("cannot walk…", x=80, y=200, on="cannot walk")),
       S("Your turn. Look at the picture. Is a tree alive? Pause the video and choose.", pause="1.1-k1", do=[PAUSE("Look at the picture. Is a tree alive? 🌳")]),
       S("Yes! Look. A seed grows into a little plant, then a big tree. A tree grows, and it needs water and light. It is alive.", B("alive!", x=80, y=270, color=GREEN), ART(GR, growth(["🌰", "🌱", "🌳"], ["seed", "little plant", "big tree"]), 520, 150, 460, at=0.1), *grow_on(GR, 3, ["A seed", "little plant", "big tree"])),
       S("A plant needs water and light. And it makes seeds that grow into new plants.", EMO("💧", 640, 470, 60, on="water"), EMO("☀️", 760, 470, 60, on="light"), EMO("🌰", 880, 470, 50, on="makes seeds"))),
    SC("ido", "Watch me",
       S("Watch me check a cat. I ask three questions. Does it grow? Yes.", ART(GR, growth(["🐱", "🐈"], ["kitten", "cat"]), 520, 150, 460), *grow_on(GR, 2, ["check a cat", "Does it grow"]), T("Does it **grow**? Yes", x=80, y=190, on="Does it grow")),
       S("Does it need food or water? Yes. Can it make new cats? Yes, kittens! So a cat is alive.", T("Food or water? Yes", x=80, y=250, on="food or water"), EMO("🥛", 960, 480, 50, on="food or water"), T("New cats? Yes", x=80, y=310, on="make new cats"), B("alive", x=80, y=380, color=GREEN, on="So a cat"))),
    SC("wedo", "Together",
       S("Let's check a teddy together. Does a teddy grow? Does it eat? Think with me.", EMO("🧸", 760, 280, 140), T("Does it grow? Does it eat?", x=80, y=210, w=440, on="Does a teddy"), wait=3),
       S("No, and no! A teddy is not alive.", B("not alive", x=80, y=300, color=RED))),
    SC("youtry", "Your turn",
       S("Your turn. Which one is not alive? A flower, a car, or a cat? Pause the video and choose.", EMO("🌸", 640, 250, 90, on="A flower"), EMO("🚗", 790, 250, 90, on="a car"), EMO("🐱", 940, 250, 90, on="a cat"), pause="1.1-k2", do=[PAUSE("Which one is NOT alive? 🌸 🚗 🐱")]),
       S("The car! It does not grow, eat or drink.", B("car: not alive", x=80, y=330, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko said: a car moves, so it is alive. Can you spot the mistake?", EMO("🚗", 620, 280, 100, id="c"), MOVE("c", 260, 0, on="moves", dur=1), T("moves, so alive?", x=80, y=210, id="bad", on="so it is alive"), wait=3),
       S("Moving is not enough! A car does not grow or eat. And a tree does not walk, but it is alive.", CROSS("bad", on="not enough"), T("car: does not grow", x=80, y=330, on="does not grow"), T("tree: grows", x=80, y=390, on="tree does not"), EMO("🌳", 760, 460, 110, on="tree does not"))),
    SC("life", "In real life",
       S("Look around you. Birds, bugs and grass are all alive.", ART(SB, sort_board(AROUND, ALIVE), 520, 150, 460), *sort_go(SB, AROUND, ALIVE, ["Birds", None, "bugs", None, "grass", None])),
       S("A chair, a pencil and a ball are not alive.", *sort_go(SB, AROUND, ALIVE, [None, "chair", None, "pencil", None, "ball"]))),
    SC("story", "Back to the park",
       S("So Mia's dog and the tree are alive. The rock and the toy car are not alive.", ART(SB, sort_board(PARK, ALIVE), 520, 150, 460), *sort_go(SB, PARK, ALIVE, ["dog", "tree", "rock", "toy car"])),
       S("What a great walk!", EMO("👧", 140, 300, 90, id="m"), MOVE("m", 60, 0, at=0.1, dur=0.6))),
    SC("summary", "Remember",
       S("Let's remember. Living things grow, and need food or water.", T("Living things **grow** and need **food** or **water**.", x=80, y=190, w=460)),
       S("They can make new living things. Plants are alive too!", T("They make **new** living things.", x=80, y=300, w=460), T("Plants are alive too!", x=80, y=360))),
]

VIDEOS["1.2"] = [
    SC("story", "Sam's sunflower",
       S("Sam plants a sunflower seed. It grows and grows, taller than Sam!", EMO("👦", 140, 300, 90, on="Sam"), ART(GR, growth(["🌰", "🌱", "🌻"]), 520, 150, 460), *grow_on(GR, 3, ["seed", "grows and grows", "taller"])),
       S("What are the parts of a plant? Let's look.", T("What are the **parts** of a plant?", x=80, y=420, w=460))),
    SC("recall", "Plants are alive",
       S("Let's remember. Plants are alive. They need water and light.", EMO("💧", 680, 240, 90, on="water"), EMO("☀️", 840, 240, 90, on="light"), T("Plants need water and light.", x=80, y=210, w=440, on="Plants are")),
       S("Quick question. Does a plant grow?", T("Does a plant grow?", x=80, y=300, id="q"), wait=3),
       S("Yes!", TICK("q"), B("Yes!", x=80, y=370, color=GREEN))),
    SC("idea", "A plant has parts",
       S("A plant has four main parts. Let's start at the bottom.", ART(PP, plant_parts(), 520, 130, 440), HIDE(PP, PARTS), T("4 main parts", x=80, y=180)),
       S("The roots grow under the soil. They take in water.", SHOW(PP, "lRoot", on="The roots", pt=True), drink(PP, on="take in water"), T("**roots**: take in water", x=80, y=250, w=440, on="The roots")),
       S("The stem holds the plant up.", SHOW(PP, "lStem", on="The stem", pt=True), GLOW(PP, "stem", on="holds"), T("**stem**: holds it up", x=80, y=310, on="The stem")),
       S("The leaves use sunlight to make food.", SHOW(PP, "lLeaf", on="The leaves", pt=True), GLOW(PP, ["leafL", "leafR"], on="sunlight"), T("**leaves**: make food", x=80, y=370, on="The leaves")),
       S("And the flower makes seeds.", SHOW(PP, "lFlower", on="the flower", pt=True), PA(PP, "flower", [{"transform": "rotate(0deg)"}, {"transform": "rotate(72deg)"}], 1.2, fill="both", on="makes seeds"), T("**flower**: makes seeds", x=80, y=430, on="the flower"))),
    SC("ido", "Watch me",
       S("Watch me find the parts of a tree. The roots are under the ground. The trunk is a big, strong stem.", EMO("🌳", 760, 260, 200), EMO("〰️", 760, 470, 80, on="roots are"), T("roots: under the ground", x=80, y=200, w=440, on="roots are"), T("trunk = a big **stem**", x=80, y=260, on="The trunk")),
       S("And the leaves are high up, near the sunlight.", T("leaves: high up", x=80, y=320, on="the leaves"), EMO("☀️", 960, 140, 60, on="sunlight"))),
    SC("wedo", "Together",
       S("Let's think together. Which part holds the plant up? Think with me.", ART(PP, plant_parts(), 520, 130, 440), HIDE(PP, PARTS), wait=3),
       S("The stem!", B("stem", x=80, y=220, color=GREEN), SHOW(PP, "lStem", at=0.1, pt=True), GLOW(PP, "stem", at=0.2))),
    SC("youtry", "Your turn",
       S("Your turn. Which part of a plant is under the soil? A flower, a root, or a leaf? Pause the video and choose.", ART(PP, plant_parts(), 520, 130, 440), HIDE(PP, PARTS), pause="1.2-k1", do=[PAUSE("Which part of a plant is under the soil?")]),
       S("The root! Roots take in water from the soil.", B("root", x=80, y=200, color=GREEN), SHOW(PP, "lRoot", at=0.1, pt=True), drink(PP, on="take in water")),
       S("One more. Which part makes seeds? Pause the video and choose.", pause="1.2-k2", do=[PAUSE("Which part makes seeds?")]),
       S("The flower! The flower makes seeds.", B("flower", x=80, y=300, color=GREEN), SHOW(PP, "lFlower", at=0.1, pt=True))),
    SC("error", "Spot the mistake",
       S("Kiko said: grass is not a plant, because it has no big flowers. Can you spot the mistake?", EMO("🌾", 760, 280, 140), T("no flowers, not a plant?", x=80, y=220, w=440, id="bad", on="not a plant"), wait=3),
       S("Grass is a plant! It has roots, a stem and leaves, and tiny flowers.", CROSS("bad", on="Grass is a plant"), B("grass is a plant", x=80, y=320, color=GREEN, on="tiny flowers"))),
    SC("life", "In real life",
       S("We eat lots of plant parts! A carrot is a root.", EMO("🥕", 700, 240, 110, id="ca", on="carrot"), T("carrot = **root**", x=80, y=210, on="is a root")),
       S("Lettuce is leaves, and an apple grows from a flower.", EMO("🥬", 700, 420, 100, on="Lettuce"), T("lettuce = **leaves**", x=80, y=300, on="is leaves"), EMO("🌸", 860, 420, 70, on="apple"), EMO("🍎", 960, 420, 80, on="from a flower"))),
    SC("story", "Back to the sunflower",
       S("So Sam's sunflower has roots, a stem, leaves and a big flower. The flower makes lots of seeds!", ART(PP, plant_parts(), 520, 130, 440), HIDE(PP, PARTS), SHOW(PP, "lRoot", on="roots", pt=True), SHOW(PP, "lStem", on="a stem", pt=True), SHOW(PP, "lLeaf", on="leaves", pt=True), SHOW(PP, "lFlower", on="big flower", pt=True)),
       S("Plant them, and they grow again!", EMO("🌱", 140, 420, 70, id="s"), MOVE("s", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. Roots take in water.", T("**Roots** take in water.", x=80, y=170)),
       S("The stem holds the plant up.", T("The **stem** holds it up.", x=80, y=230)),
       S("Leaves make food, and the flower makes seeds.", T("**Leaves** make food.", x=80, y=290), T("The **flower** makes seeds.", x=80, y=350))),
]
