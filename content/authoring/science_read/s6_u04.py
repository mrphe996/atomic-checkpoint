# -*- coding: utf-8 -*-
"""Stage 6 · Unit 4 Food chains and food webs – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "4.1": P(("A hungry meadow", "A rabbit nibbles grass, an owl watches a mouse, and a fox sniffs the air. Who eats who?"),
             [("Producers and consumers", "Green plants make their own food using sunlight: they are **producers**. Animals eat plants or other animals: they are **consumers**. Herbivores eat plants; **predators** hunt **prey**."),
              ("Food chains", "A **food chain** shows how food and energy move: grass → rabbit → fox. The arrows point from the food to the eater – the way the energy moves."),
              ("Food webs", "Most animals eat more than one food. Joined food chains make a **food web**: grass feeds a grasshopper and a rabbit; the fox eats rabbits and mice; the owl eats mice."),
              ("Energy along the chain", "Every chain starts with the Sun's energy caught by plants. Only a little energy passes along each step, because animals use most of it to live and move.")],
             ("Arrows point to the food", "Fox → rabbit → grass.", "The arrows go the other way: energy moves from the **grass** to the rabbit to the fox."),
             ["Producers make food. Consumers eat food.", "Arrows show the way energy moves.", "Food chains join to make food webs."]),
    "4.2": P(("Sick birds", "Years ago scientists saw big birds by a lake getting sick, though nobody had fed them anything strange. What was happening?"),
             [("Toxic substances build up", "Farmers sprayed **pesticides**; rain washed some into the lake. Water plants took in a little poison, small fish ate lots of plants, and big birds ate lots of fish. The poison **accumulates** along the chain, so the top animals get the most."),
              ("Microplastics", "Plastic in the sea breaks into very small pieces, **microplastics**. Tiny animals eat them, fish eat the tiny animals, and people eat the fish."),
              ("Protecting food webs", "Recycle, use less plastic and never drop litter. Some farmers use ladybirds to eat pests instead of spraying poison. Losing habitats harms food webs too.")],
             ("Harm to one animal stays put", "Harm to one animal in a food web doesn't affect the others.", "Food webs are **linked**. If the mice get sick, the foxes and owls that eat them suffer too."),
             ["Toxic substances build up along a food chain.", "Microplastics enter food chains.", "People can protect food webs."]),
}
READ = make(6, 4, SPEC)
