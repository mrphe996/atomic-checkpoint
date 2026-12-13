# -*- coding: utf-8 -*-
"""Stage 3 · Unit 2 Mixing materials – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "2.1": P(("Mia's breakfast", "Mia has toast, a glass of milk and a hot drink that makes steam. What is the same, and what is different, about them?"),
             [("Solids", "A **solid** keeps its own shape. You can hold it in your hand. An apple, a stone and a brick are solids."),
              ("Liquids", "A **liquid** can flow and pour. It takes the shape of its container: pour juice into a cup and it becomes cup-shaped."),
              ("Gases", "A **gas** spreads out everywhere. Air is a gas. We cannot see it, but we feel it on a windy day, and it fills a balloon. Water can be all three: ice, water and steam.")],
             ("Air is nothing", "Air is nothing, because I can't see it.", "Air is a **gas**. We feel it in the wind, and it fills up balloons."),
             ["Solids keep their shape.", "Liquids flow and pour.", "Gases spread out everywhere."]),
    "2.2": P(("Rice and peas", "Ravi spills his rice and peas together into one bowl. Can he get them apart again?"),
             [("A mixture", "Put rice and peas in a bowl and stir. Now we have a **mixture**: two or more things mixed together."),
              ("Separating", "**Separate** means take apart. We can pick out the peas with our fingers, but that takes a long time."),
              ("A sieve", "A **sieve** has small holes. Small things fall through and big things stay in. A colander is a kind of sieve: the water goes through and the pasta stays in.")],
             ("Stirring separates", "Stir sand and pebbles to separate them.", "Stirring mixes things **more**. Use a **sieve** to separate them."),
             ["A mixture is two or more things mixed together.", "We can separate by picking out, or with a sieve.", "Small things fall through a sieve; big things stay in."]),
    "2.3": P(("Grandpa's tea", "Grandpa stirs a spoon of sugar into his tea. Now he cannot see the sugar. Where did it go?"),
             [("Dissolving", "Stir sugar into warm water and it seems to vanish, but the water tastes sweet. The sugar **dissolved**: it broke into tiny bits, too small to see."),
              ("Some things do not dissolve", "Salt dissolves too. Sand and pebbles do not dissolve – they sink to the bottom."),
              ("Dissolving faster", "**Warm water** and **stirring** make things dissolve faster.")],
             ("Dissolved sugar is gone", "The sugar disappeared. It is gone forever!", "The sugar is **still there**, in tiny bits. That is why the tea tastes sweet."),
             ["Sugar and salt dissolve in water.", "They are still there, in tiny bits. Sand does not dissolve.", "Warm water and stirring help things dissolve faster."]),
    "2.4": P(("Muddy water", "After the rain, Lily scoops up some muddy water. Can she make it cleaner?"),
             [("Too small for a sieve", "Mud is too small for a sieve – it goes straight through the holes. We need a **filter**, which has very, very tiny holes."),
              ("Making a filter", "Put a paper towel in a **funnel** over a jar and pour in the muddy water. Drip, drip: cleaner water comes out and the mud stays in the paper."),
              ("Filters around us", "A coffee paper, a tea bag and the filter in a fish tank all keep bits in and let water through.")],
             ("It looks clean, so I can drink it", "The filtered water looks clean, so it is safe to drink.", "Never drink water from experiments. Tiny germs can still get through."),
             ["A filter has tiny holes.", "It takes mud out of water.", "Filtered water is still not safe to drink."]),
    "2.5": P(("Ana's bike", "Ana's bike is made of metal. Metal comes from rocks in the ground. How do we get useful things out of rocks?"),
             [("Metals from rocks", "Some rocks have metals inside them, like **iron**. We use iron to make cars, spoons and bridges."),
              ("A magnet pulls out iron", "Hold a **magnet** over sand with iron bits in it. The iron jumps onto the magnet and the sand stays behind."),
              ("Salt from the sea", "People put **seawater** in big, flat pools. The Sun warms it, the water goes into the air, and white salt is left behind.")],
             ("A magnet pulls out salt", "Pull salt out of seawater with a magnet.", "Salt does not stick to magnets – only iron does. Let the water **dry up** instead."),
             ["A magnet pulls out iron.", "The Sun dries seawater to leave salt.", "We separate by picking out, sieving, filtering, using a magnet and drying."]),
}
READ = make(3, 2, SPEC)
