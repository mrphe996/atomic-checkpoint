# -*- coding: utf-8 -*-
"""Stage 6 · Unit 3 Rocks, the rock cycle and soil – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "3.1": P(("Glowing rock", "On TV a volcano erupts. Glowing orange rock pours down the mountain and slowly turns black. What is it?"),
             [("Magma and lava", "Below the crust, in the mantle, some rock melts. Melted rock underground is **magma**. It pushes up through cracks and out of a volcano; on the surface it is **lava**."),
              ("Igneous rock", "When magma or lava cools, it becomes solid **igneous** rock ('made from fire'). Its crystals fit tightly together, so it is very hard."),
              ("Crystal size", "**Basalt** cooled quickly on the surface: tiny crystals. **Granite** cooled slowly deep underground: big crystals. Slow cooling gives crystals time to grow.")],
             ("Magma and lava are different", "Magma and lava are totally different things.", "They are the **same** melted rock: magma underground, lava on the surface."),
             ["Magma is melted rock underground; lava is magma on the surface.", "Igneous rock forms when magma or lava cools.", "Slow cooling makes big crystals."]),
    "3.2": P(("A striped cliff", "At the seaside Elif sees a cliff with stripes like a layer cake, and a shell shape stuck in the rock. How did the stripes get there?"),
             [("Weathering, erosion, sedimentation", "**Weathering**: rain, ice, wind and roots crack rock into pieces. **Erosion**: rivers, wind and ice carry the pieces away. **Sedimentation**: the bits settle in layers in water."),
              ("Sedimentary rock", "Layer after layer settles. Over millions of years the top layers squash the bottom ones into **sedimentary** rock, like sandstone and limestone. Shake gravel, sand and mud in water: heavy bits settle first."),
              ("Fossils", "A shell that sinks into soft mud can be kept as a **fossil** when the mud turns into rock. Fossils are found in sedimentary rock.")],
             ("Sedimentary rock forms in a day", "Sedimentary rock forms in a day.", "It takes **millions of years** for layers to build up and harden into rock."),
             ["Weathering, then erosion, then sedimentation.", "Sedimentary rock forms in layers.", "Sedimentary rock can contain fossils."]),
    "3.3": P(("A marble statue", "Tom sees a shiny white marble statue. The guide says it started as a dull rock called limestone. How can a rock change?"),
             [("Metamorphic rock", "Deep underground, buried rock is squeezed hard and gets very hot. It does **not** melt, but its crystals change and line up. It becomes **metamorphic** rock ('changed in form')."),
              ("Examples and uses", "Limestone becomes **marble**; shale becomes **slate**, which splits into thin waterproof sheets for roofs. Hard granite is used for steps and worktops."),
              ("The rock cycle", "Igneous rock weathers into sediment → sedimentary rock → heat and pressure → metamorphic rock → melts into magma → cools into igneous rock. The **rock cycle** never stops.")],
             ("Metamorphic rocks melt", "Metamorphic rocks form when rocks melt.", "Metamorphic rocks change **without melting**. Melted rock is magma."),
             ["Heat and pressure make metamorphic rock.", "In the rock cycle, rocks slowly change from one type to another.", "We use rocks for their properties."]),
    "3.4": P(("Droopy tomatoes", "Grandad's tomatoes grow well in one bed but are droopy in the other. Could it be the soil?"),
             [("What soil is", "Soil is tiny bits of **weathered rock** mixed with air, water and **humus** – rotted plants and animals that make topsoil dark and full of plant food."),
              ("Sandy, clay and loam", "**Sandy** soil has big grains and drains fast. **Clay** soil has tiny sticky grains and holds lots of water. **Loam** mixes sand, clay and humus – best for most plants."),
              ("A drainage test", "Same amount of soil, same amount of water, five minutes: 80 ml drained through sand, 50 ml through loam, 20 ml through clay. **Compost** adds humus and nutrients; earthworms let air and water in.")],
             ("Soil is just dirt", "Soil is just dirt, with nothing useful in it.", "Soil has rock bits, air, water and **humus**. It feeds the plants that feed us."),
             ["Soil is weathered rock, air, water and humus.", "Loam is best for most plants.", "Compost adds nutrients."]),
}
READ = make(6, 3, SPEC)
