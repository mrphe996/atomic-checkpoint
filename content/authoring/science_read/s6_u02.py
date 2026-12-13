# -*- coding: utf-8 -*-
"""Stage 6 · Unit 2 Materials: properties and changes – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "2.1": P(("Melting chocolate", "On a hot day Leah's chocolate melts all over her fingers, and the ice in her drink melts too. Do all substances melt at the same temperature?"),
             [("Particles and heating", "In a solid, particles are packed tight and wiggle on the spot. Heat them and they break free and slide: the solid **melts**. Heat more and they fly apart: a **gas**."),
              ("Melting points", "Each substance has its own **melting point**: ice 0 °C, chocolate about 34 °C, candle wax about 60 °C, iron about 1500 °C."),
              ("Boiling", "Heat a liquid and big bubbles of gas form all through it: it **boils** at its **boiling point**. Pure water boils at 100 °C, and the thermometer stays at 100 while it boils."),
              ("Evaporation is different", "A puddle dries without bubbling. **Evaporation** happens only at the **surface**, at any temperature; boiling happens all through the liquid, at the boiling point.")],
             ("Everything melts at 0 °C", "All solids melt at zero degrees, like ice.", "Each substance has **its own** melting point. Iron melts at about 1500 °C."),
             ["Every substance has its own melting point and boiling point.", "Pure water boils at 100 °C.", "Evaporation happens at the surface, at any temperature."]),
    "2.2": P(("A hot spoon", "Jun leaves a metal spoon in his hot soup. A minute later he grabs the handle – ouch! How did the heat get there?"),
             [("Conduction", "At the hot end, particles wiggle faster and bump their neighbours, passing energy along. Heat moves through the metal by **conduction**."),
              ("Thermal conductors and insulators", "Metals let heat through easily: **thermal conductors**. Wood, plastic, wool and air do not: **thermal insulators**. That's why pan handles are plastic."),
              ("Electrical conductors and insulators", "Put a material in a gap in a circuit. A steel clip or copper wire lights the lamp: **electrical conductors**. Wood, plastic and rubber do not: **electrical insulators**, so wires are coated in plastic.")],
             ("Wool makes heat", "A woolly jumper makes heat – that's why it's warm.", "Wool is an **insulator** with trapped air. It stops your body's own heat escaping."),
             ["Metals are good thermal and electrical conductors.", "Plastic, wood and wool are insulators.", "Insulators keep us safe and keep heat in."]),
    "2.3": P(("A salty mouthful", "At the beach Sami gets a mouthful of sea water – yuck, salty! But he can't see any salt. Where is it hiding?"),
             [("Reversible changes", "Freeze water into ice, melt it back into water: no new substance is made. A change that can be undone is a **reversible change**."),
              ("Solute, solvent, solution", "Salt dissolves: its particles spread out between the water particles. The **solute** (salt) dissolves in the **solvent** (water) to make a **solution**. Sand is **insoluble**."),
              ("Getting it back, dissolving faster", "Leave salty water on a warm windowsill and the water evaporates, leaving salt crystals. Hot water dissolves things faster because its particles move faster.")],
             ("Dissolving can't be undone", "When salt dissolves it's gone, so the change can't be undone.", "Evaporate the water and the salt comes back. Dissolving is **reversible**."),
             ["Melting, freezing and dissolving are reversible changes.", "The solute dissolves in the solvent to make a solution.", "Hot water dissolves things faster."]),
    "2.4": P(("Burnt toast", "Dad left the bread in the toaster too long. Now it's black and smoky. Can he turn it back into bread?"),
             [("A chemical reaction", "In a **chemical reaction** substances react and make **new** substances: particles break apart and join up in new ways. The starting substances are **reactants**; the new ones are **products**."),
              ("Clues", "Look for bubbles of a new gas, a colour change, a temperature change, light, a smell or a sound. Baking soda and vinegar fizz and make carbon dioxide."),
              ("Irreversible", "Most reactions are **irreversible**: burning, rusting (iron + water + oxygen → rust) and baking a cake cannot be undone.")],
             ("Melting wax is a reaction", "Melting wax is a chemical reaction.", "Melted wax is still wax and sets again. **No new substance**, so it's a reversible change."),
             ["A chemical reaction turns reactants into new products.", "Clues: bubbles, colour, heat, light, smell or sound.", "Most chemical reactions are irreversible."]),
}
READ = make(6, 2, SPEC)
