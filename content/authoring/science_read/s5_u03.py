# -*- coding: utf-8 -*-
"""Stage 5 · Unit 3 States and properties of matter – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "3.1": P(("Pizza smell", "Dad opens a pizza box in the kitchen. Seconds later Ella smells it in the living room. How did the smell get there?"),
             [("Particles in each state", "In a solid, particles are packed tightly and only wiggle on the spot. In a liquid they are close together but slide past each other."),
              ("Gases spread out", "In a **gas** the particles are far apart and move fast in all directions, so a gas spreads out to fill its container. A pumped-up football is heavier: air has mass."),
              ("Gases in air", "Air is a mix of gases. We breathe in **oxygen** and breathe out **carbon dioxide**, which also makes the bubbles in fizzy drinks. Helium balloons float.")],
             ("An empty bottle has nothing inside", "An empty bottle has nothing inside.", "It is full of **air**. Air is a gas, and it is real stuff."),
             ["Gas particles are far apart and move fast.", "So gases spread out to fill their container.", "We breathe in oxygen and breathe out carbon dioxide."]),
    "3.2": P(("A dripping lolly", "Hassan takes an ice lolly into the sunshine. Drip, drip – soon there's a sticky puddle. When does ice melt?"),
             [("Three states of water", "Water can be solid **ice**, liquid **water**, or an invisible gas called **water vapour**."),
              ("Melting and boiling points", "Ice melts, and water freezes, at **0 °C**. Water boils at **100 °C**; the big bubbles are water vapour. Melting and freezing are **reversible** changes."),
              ("Ice floats", "Most solids sink in their own liquid, but ice floats. A frozen pond has ice on top, and fish swim in the liquid water below.")],
             ("The white cloud is water vapour", "The white cloud from a kettle is water vapour.", "Water vapour is **invisible**. The white cloud is tiny drops of water cooling in the air."),
             ["Ice melts, and water freezes, at 0 °C.", "Water boils at 100 °C.", "Ice floats on water."]),
    "3.3": P(("The vanishing puddle", "After the rain there's a big puddle in the playground. By home time it's gone. Where did the water go?"),
             [("Evaporation", "The Sun warms the puddle and the water slowly turns into water vapour that rises into the air. A liquid turning into a gas is **evaporation**. Warmth and wind make it faster."),
              ("Condensation", "Drops appear on a cold glass from the fridge: water vapour in the air cools and turns back into liquid. This is **condensation**. A misty mirror after a shower is condensation too."),
              ("The water cycle", "Water evaporates from the sea, condenses into clouds, falls as rain, flows back to the sea – and round again.")],
             ("The glass leaked", "The water on the outside of a cold glass leaked through the glass.", "Glass doesn't leak. The drops came from **water vapour in the air**, condensing."),
             ["Evaporation: a liquid turns into a gas.", "Condensation: a gas turns into a liquid.", "Clouds form when water vapour condenses."]),
    "3.4": P(("Sweet tea", "Priya stirs sugar into her tea and it disappears, but the tea tastes sweet. Where did the sugar go?"),
             [("Dissolving", "The sugar **dissolved**: it broke into tiny particles that spread out between the water particles. A liquid with something dissolved in it is a **solution**."),
              ("Soluble and insoluble", "Salt and sugar are **soluble**. Sand sinks and oil floats on top: they are **insoluble**."),
              ("Faster dissolving and getting it back", "Hot water, stirring and small pieces dissolve faster. To get salt back, leave salty water somewhere warm so the water **evaporates**.")],
             ("Dissolved sugar is gone forever", "When sugar dissolves, it is gone forever.", "It is still there: the tea is sweet, and you can get the sugar back by **evaporating** the water."),
             ["A solution is a liquid with something dissolved in it.", "Heat, stirring and small pieces make things dissolve faster.", "Evaporating the water gets a solid back."]),
}
READ = make(5, 3, SPEC)
