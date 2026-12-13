# -*- coding: utf-8 -*-
"""Stage 5 · Unit 1 Life cycles of flowering plants – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "1.1": P(("A fern with no flowers", "On a plant hunt Rosa finds a cherry tree full of flowers, a huge sunflower and a fern with no flowers at all. Why no flowers?"),
             [("Two groups of plants", "**Flowering plants** grow flowers, and the flowers make seeds. **Non-flowering plants** never flower: mosses and ferns make tiny **spores**, and pine trees make cones."),
              ("Inside a flower", "Coloured **petals** attract insects. Green **sepals** protected the bud. In the middle is the **carpel**, where seeds grow; its sticky top is the **stigma**."),
              ("Stamens", "Around the carpel are the **stamens**, with yellow **pollen** on top of thin stalks. Take a lily apart and you can see them all.")],
             ("Petals make seeds", "The petals are there to make seeds.", "Petals **attract insects**. Seeds grow in the **carpel**."),
             ["Flowering plants make seeds in their flowers.", "Non-flowering plants make spores or cones.", "Stamens make pollen; seeds grow in the carpel."]),
    "1.2": P(("A dusty bee", "A bee lands on a flower to drink nectar. When she flies off, her furry body is covered in yellow dust. What is it for?"),
             [("Pollination", "The dust is **pollen**. The bee carries it to another flower of the same kind, where some rubs onto the sticky stigma. Moving pollen from a stamen to a stigma is **pollination**. Grasses use the wind."),
              ("Fertilisation", "The pollen joins with an egg cell inside the **ovary**, at the bottom of the carpel. This is **fertilisation**, and seeds start to grow."),
              ("Fruits", "The petals fall off and the ovary swells into a **fruit** that holds the seeds. Anything with seeds inside – an apple, a tomato – is a fruit.")],
             ("Bees only steal nectar", "Bees visit flowers just to steal nectar; they don't help.", "Bees **carry pollen**. Without them, many plants could not make seeds."),
             ["Pollination moves pollen from a stamen to a stigma.", "Fertilisation happens in the ovary.", "The ovary becomes a fruit with seeds."]),
    "1.3": P(("A dandelion clock", "Theo blows a dandelion clock and tiny seeds float away on the wind. Why do seeds travel?"),
             [("Seed dispersal", "Seeds that fell right under the parent would be shaded and have to share water. Spreading seeds away is **seed dispersal**: the new plants get light, water and space."),
              ("Ways seeds travel", "**Wind** carries light seeds with wings or parachutes. **Animals** eat juicy fruits and drop the seeds, or burrs hook onto fur. Some pods **explode**. Coconuts float on **water**."),
              ("A fair test", "Drop model seeds from the same height, time each fall several times and find the **average**. A sycamore's wing spins it like a helicopter, so it drifts away.")],
             ("Seeds grow best under the parent", "Seeds grow best right under the parent plant.", "There they get too little **light, water and space**. Further away is better."),
             ["Plants spread seeds so new plants have room to grow.", "Seeds travel by wind, animals, water or by exploding.", "Repeat measurements and find an average."]),
    "1.4": P(("A bean in a jar", "Aisha puts a bean on wet paper in a jar. After three days something pokes out. What is happening?"),
             [("Inside a seed", "A seed is like a tiny lunch box: a baby plant and a store of food to help it start growing."),
              ("Germination", "When conditions are right, a root grows down and a shoot grows up. This is **germination**. Seeds need **water**, **warmth** and **air** – not light or soil at first."),
              ("The life cycle", "Seed → germination → plant → flower → pollination → fertilisation → fruit and seeds → seed dispersal, and round again.")],
             ("Seeds need soil", "Seeds need soil to germinate.", "Aisha's bean grew on wet paper. Seeds need **water, warmth and air**, not soil."),
             ["Seeds need water, warmth and air to germinate.", "A root grows down and a shoot grows up.", "The life cycle goes round: seed, plant, flower, seed."]),
}
READ = make(5, 1, SPEC)
