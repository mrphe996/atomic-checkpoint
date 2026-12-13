# -*- coding: utf-8 -*-
"""Stage 4 · Unit 4 Earth and its habitats – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "4.1": P(("A peach", "Cut a peach in half: a thin skin, soft fruit and a hard stone in the middle. Our Earth has layers too."),
             [("The crust", "We live on the **crust**: the thin, rocky outside layer."),
              ("The mantle and core", "Under the crust is the **mantle**, very hot rock that moves slowly. In the middle is the **core**, the hottest part of all."),
              ("Like a peach", "The skin is like the crust, the soft fruit like the mantle, and the stone like the core.")],
             ("The crust is the thickest layer", "The crust is the thickest layer.", "The crust is the **thinnest** layer, like the skin of a peach."),
             ["The Earth has three layers: crust, mantle and core.", "We live on the crust.", "The core is in the middle, and hottest."]),
    "4.2": P(("A rumbling mountain", "A quiet mountain starts to rumble… boom! Red hot rock flows down its side. What is happening?"),
             [("Magma", "Deep inside, hot melted rock pushes up. Melted rock inside the Earth is called **magma**."),
              ("Eruption", "The **volcano** erupts. Melted rock that comes out is called **lava**. Volcanoes also blow out ash and smoke."),
              ("After an eruption", "When lava cools it turns into solid rock. Soil near volcanoes is very good for growing food.")],
             ("Magma and lava are different things", "Magma and lava are totally different things.", "They are the **same melted rock**: magma underground, lava when it comes out."),
             ["Magma is melted rock underground.", "Lava is melted rock that comes out.", "Volcanoes erupt lava, ash and smoke."]),
    "4.3": P(("The ground shakes", "In a quiet town the ground suddenly shakes. Cups rattle and a picture falls off the wall. What happened?"),
             [("Plates", "The Earth's crust is broken into huge pieces, like a giant jigsaw. They are called **plates**."),
              ("An earthquake", "Plates move very slowly. Sometimes they get stuck, then slip suddenly – jolt! That makes an **earthquake**."),
              ("Staying safe", "**Drop** to the floor, take **cover** under a strong table, and **hold on**. Keep away from windows.")],
             ("Run outside fast", "In an earthquake, run outside fast!", "Running can make you fall, and things can drop on you. **Drop, cover and hold on.**"),
             ["The crust is broken into plates.", "When they slip, the ground shakes.", "Drop, cover and hold on."]),
    "4.4": P(("Uncle Raj's postcards", "Postcards from the hot desert, the icy Arctic and a green rainforest. Which animals live in each place?"),
             [("A habitat", "A **habitat** is the place where a plant or animal lives. A polar bear lives in the Arctic, a fish in the ocean, a monkey in the rainforest."),
              ("What a habitat gives", "A good habitat gives **food**, **water** and **shelter** – a safe place to rest and hide."),
              ("Fitting the habitat", "A camel can go a long time without water in the desert. A penguin needs cold water and lots of fish. Cutting down forests takes habitats away.")],
             ("A polar bear in the rainforest", "A polar bear would be happy in the rainforest.", "Its thick fur keeps it warm in the icy Arctic. In the rainforest it would be **far too hot**."),
             ["A habitat is where a plant or animal lives.", "It gives food, water and shelter.", "Each animal fits its habitat."]),
}
READ = make(4, 4, SPEC)
