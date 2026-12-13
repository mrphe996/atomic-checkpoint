# -*- coding: utf-8 -*-
"""Stage 5 · Unit 6 Seasons and adaptations – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "6.1": P(("Ten trips round the Sun", "It's Zara's tenth birthday. Grandpa says: 'You have travelled ten times around the Sun!' What does he mean?"),
             [("Spinning", "The Earth spins on its **axis**, like a top, once every **24 hours**. The side facing the Sun has day; the other side has night."),
              ("Orbiting", "The Earth also travels all the way round the Sun. Its path is an **orbit**, and one orbit takes about **365 days** – one year."),
              ("A tilted axis", "The axis is not straight up; it leans over like a tilted top. As the Earth goes round the Sun, first one half, then the other, leans towards the Sun.")],
             ("One spin takes a year", "One spin of the Earth takes a year.", "One spin takes **a day**. One orbit round the Sun takes **a year**."),
             ["The Earth spins once a day: day and night.", "The Earth orbits the Sun once a year.", "The Earth's axis is tilted."]),
    "6.2": P(("Snowman and beach", "In December Tom builds a snowman in London while his cousin Mia eats lunch on a sunny beach in Australia. How?"),
             [("The seasons", "Many countries have four seasons: spring, summer, autumn and winter."),
              ("Tilt makes seasons", "When your half of the Earth leans **towards** the Sun, sunlight is strong, the Sun climbs high and days are long: **summer**. Leaning **away** gives weaker light and short days: **winter**. North and south take turns."),
              ("Shadows and the equator", "Your midday shadow is much longer in December than in June, because the Sun is lower. Near the equator, places like Singapore have a wet season and a dry season.")],
             ("Summer when closest to the Sun", "It is summer when the Earth is closest to the Sun.", "Seasons come from the **tilt**, not the distance. That's why north and south have opposite seasons."),
             ["Seasons happen because the Earth's axis is tilted.", "Leaning towards the Sun: summer. Leaning away: winter.", "North and south have opposite seasons."]),
    "6.3": P(("Arctic and desert", "Explorer Ben visits the freezing Arctic, then the burning-hot desert. Animals live in both. How do they survive?"),
             [("Adaptations", "A polar bear has thick fur and fat to keep warm and white fur to hide in the snow. A camel has wide feet that don't sink in sand. These features are **adaptations**."),
              ("Plants adapt too", "A cactus stores water in its fat stem and has spines instead of leaves: they lose less water and stop animals eating it. A fennec fox's huge ears let heat escape."),
              ("Seasonal changes", "Some animals **hibernate** – sleep all winter when food is scarce. Some birds **migrate** to warmer places with more food. An Arctic hare grows white fur in winter.")],
             ("A polar bear in the desert", "A polar bear would be happy in the desert.", "Its thick fur and fat are adapted for **cold**. In the desert it would overheat."),
             ["Adaptations help living things survive in their habitat.", "Some animals hibernate or migrate as the seasons change.", "Plants have adaptations too."]),
    "6.4": P(("A hidden tiger", "On safari Lila looks for animals in the long grass. A tiger creeps by, but she can hardly see it. Why?"),
             [("Predators and prey", "A **predator** hunts other animals; **prey** animals are hunted. A lion has sharp teeth, claws and eyes at the front to judge distance. A zebra's eyes are on the sides, to see danger all round."),
              ("Camouflage", "**Camouflage** is colours and patterns that help an animal hide: a tiger's stripes, a stick insect that looks like a twig, a chameleon that changes colour."),
              ("Warning colours", "A tiny poison frog is bright red and blue; a wasp has yellow and black stripes. **Warning colours** say: don't eat me! An owl's soft feathers let it fly silently.")],
             ("Bright colours are for hiding", "Bright colours are always for hiding.", "Bright colours often **warn** others to stay away. **Dull** patterns help hiding."),
             ["Predators hunt. Prey are hunted. Both have adaptations.", "Camouflage helps animals hide.", "Warning colours say: stay away!"]),
}
READ = make(5, 6, SPEC)
