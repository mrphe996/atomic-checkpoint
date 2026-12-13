# -*- coding: utf-8 -*-
"""Stage 4 · Unit 3 Materials – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "3.1": P(("The picnic", "A wooden table, a plastic cup, juice and a balloon full of air. What are they made of, and how are they different?"),
             [("Materials", "Everything is made of **materials**: wood, plastic, glass and metal are materials."),
              ("Solid, liquid, gas", "A **solid** keeps its shape. A **liquid** flows. A **gas** spreads out everywhere. Ice is a solid; steam is a gas."),
              ("Particles", "All materials are made of tiny **particles**. In a solid they are packed tight; in a liquid they slide past each other; in a gas they zoom about, far apart.")],
             ("A gas is not a material", "A gas is not a material, because I can't see it.", "Gases are materials too. They are made of particles, just far apart."),
             ["Materials can be solid, liquid or gas.", "They are made of tiny particles.", "The particles are arranged differently in each."]),
    "3.2": P(("Juice in a glass", "Ana pours juice from a jug into a tall glass, then into a wide bowl. It changes shape each time. Why?"),
             [("Solids keep their shape", "A brick on the table keeps its shape. A wooden spoon does not change shape to fit a cup."),
              ("Liquids flow", "Liquids flow and take the shape of their **container**. Honey is thick and flows slowly, but it is still a liquid."),
              ("Tricky solids", "You can pour rice, sand and flour, but each grain keeps its own shape. Powders and grains are **solids**.")],
             ("Flour pours, so it is a liquid", "Flour pours, so it must be a liquid.", "Each tiny bit of flour keeps its shape. Flour is a **solid** in small pieces."),
             ["Solids keep their shape.", "Liquids flow and take the shape of their container.", "Powders and grains are solids, even though they pour."]),
    "3.3": P(("Dripping ice cream", "On a hot day Leo's ice cream starts to drip, drip, drip. What is happening?"),
             [("Melting", "The Sun heats the ice cream. When a solid gets warm and turns into a liquid, it **melts**. Chocolate melts in a hot hand."),
              ("Solidifying", "Pour juice into a mould and freeze it: it becomes a solid lolly. A liquid turning into a solid is **solidifying**, or **freezing**."),
              ("Both ways", "Butter melts in a warm pan and turns solid again as it cools. Hot liquid rock (lava) cools into solid rock.")],
             ("Melting needs cold", "Melting needs cold.", "Melting needs **heat**. Freezing needs **cold**."),
             ["Heat makes solids melt into liquids.", "Cooling makes liquids solidify, or freeze.", "Melting and freezing can be reversed."]),
    "3.4": P(("Grandma's cake", "Grandma mixes eggs, flour and sugar and bakes it. Now it is a fluffy cake. Is this different from melting?"),
             [("A new material", "Baking makes a **new material**. This is a **chemical reaction**. You cannot turn a cake back into eggs and flour."),
              ("Fizz!", "Add vinegar to baking soda and – fizz! – lots of bubbles. The bubbles are a new gas made by the reaction."),
              ("Signs of a reaction", "Burning paper turns black, gives out heat and light and makes smoke. Rust is a new material too. Signs: **bubbles**, **heat**, **light**, **colour change**, smell.")],
             ("Melting ice is a reaction", "Melting ice is a chemical reaction.", "Melted ice is still water and can freeze again. **No new material** is made."),
             ["A chemical reaction makes a new material.", "We cannot easily change it back.", "Signs include bubbles, heat, light and a colour change."]),
}
READ = make(4, 3, SPEC)
