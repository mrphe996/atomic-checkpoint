# -*- coding: utf-8 -*-
"""Stage 3 · Unit 4 Staying alive – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "4.1": P(("After the race", "After a race, Priya puts her hand on her chest: thump, thump, thump! She is breathing fast too. What is working inside her?"),
             [("Organs", "Inside your body are special parts called **organs**. Each organ has an important job."),
              ("Heart, lungs and stomach", "Your **heart** pumps **blood** all around your body. Your **lungs** breathe air in and out. Your **stomach** holds the food you eat."),
              ("The brain", "Your **brain** is in your head. It helps you think, learn and remember. Jump ten times and your heart beats faster – and you breathe faster too.")],
             ("My heart stops when I sleep", "My heart only works when I am awake.", "Your heart and lungs work **all day and all night**, even when you sleep."),
             ["Organs are body parts with special jobs.", "Heart: pumps blood. Lungs: breathe.", "Brain: thinks. Stomach: holds food."]),
    "4.2": P(("Black dots in jelly", "At the pond Ollie sees jelly full of tiny black dots. A week later there are tiny swimmers with tails. What are they?"),
             [("Animal groups", "**Mammals** have fur or hair. **Birds** have feathers and wings. **Fish** have fins and scales. Reptiles, like snakes, have dry, scaly skin."),
              ("A life cycle", "A hen lays an egg, a chick hatches, the chick grows into a hen, and she lays eggs too. This is a **life cycle**."),
              ("Butterflies and frogs", "A butterfly goes egg, caterpillar, chrysalis, butterfly. Frogspawn hatches into **tadpoles**; a tadpole grows legs, its tail gets shorter, and it becomes a frog.")],
             ("A bat is a bird", "A bat is a bird, because it has wings.", "A bat has **fur**, not feathers, and feeds its babies milk. It is a **mammal**."),
             ["Mammals, birds, fish and reptiles are animal groups.", "A life cycle shows how an animal grows and changes.", "Frogspawn → tadpole → frog."]),
    "4.3": P(("In the meadow", "A rabbit nibbles grass while a fox watches from the bushes. Who eats who?"),
             [("Food gives energy", "All animals need food. Food gives them **energy** to move and grow."),
              ("A food chain", "Grass grows using sunlight, a rabbit eats the grass, and a fox eats the rabbit. This is a **food chain**: grass → rabbit → fox."),
              ("Plants start every chain", "Plants make their own food using sunlight, so every food chain starts with a **plant**. The arrow means **is eaten by**.")],
             ("The arrow means 'eats'", "Fox → rabbit → grass, because the arrow means eats.", "The arrow means **is eaten by**, so the chain starts with the plant: grass → rabbit → fox."),
             ["A food chain shows who eats what.", "Every food chain starts with a plant.", "The arrow means is eaten by."]),
    "4.4": P(("A dinosaur skeleton", "Kai sees a giant dinosaur skeleton at the museum. No people were alive when dinosaurs lived, so how do we know about them?"),
             [("How a fossil forms", "Long ago an animal died and mud covered its bones. Over a very long time the mud turned into hard rock, and the shape of the bones was kept in the rock."),
              ("Kinds of fossils", "A **fossil** is the remains of a living thing kept in rock: bones and teeth, shells, and even footprints and leaves."),
              ("Extinct", "Dinosaurs are **extinct**: none are left alive. Fossil scientists dig very carefully, sweeping away dust with a small brush.")],
             ("Every stone is a fossil", "Every stone is a fossil.", "A fossil has the shape of something that was **once alive**, like a shell or a bone. Most stones are not fossils."),
             ["A fossil is the remains of a living thing, kept in rock.", "Fossils can be bones, shells, footprints or leaves.", "Extinct means none are left alive."]),
}
READ = make(3, 4, SPEC)
