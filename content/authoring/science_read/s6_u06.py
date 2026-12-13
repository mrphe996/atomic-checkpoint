# -*- coding: utf-8 -*-
"""Stage 6 · Unit 6 Light and the Solar System – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "6.1": P(("Max's periscope", "Hiding behind a wall, Max peeks through a cardboard tube with two mirrors inside and sees over the wall. How?"),
             [("Seeing things", "Light travels in straight lines from a light source. A book gives out no light; light **reflects** (bounces) off it into our eyes, so we see it. We draw light as **rays**."),
              ("Shiny and rough", "A smooth, shiny mirror reflects light neatly in one direction. A rough surface like paper scatters light everywhere."),
              ("Equal angles", "Shine a ray at a mirror at 40° and it bounces off at 40°; at 30°, it leaves at 30°. The angle in equals the angle out. A periscope's two mirrors turn the light round two corners.")],
             ("Light shoots out of our eyes", "We see things because light shoots out of our eyes.", "Light goes **into** our eyes, after reflecting off things."),
             ["We see things when reflected light enters our eyes.", "Shiny surfaces reflect neatly; rough ones scatter light.", "In a mirror, the angle in equals the angle out."]),
    "6.2": P(("A bent straw", "Lily's straw seems to bend where it goes into the water, but it's straight when she pulls it out. What's going on?"),
             [("Refraction", "Light travels fastest in air and slower in water and glass. Passing from one to another at an angle, it changes direction – it bends. This is **refraction**."),
              ("Lenses", "A **lens** is curved glass that refracts light. Magnifying glasses, spectacles, cameras and your eyes use lenses."),
              ("Splitting white light", "A **prism** splits white light into a **spectrum**: red, orange, yellow, green, blue, indigo, violet. Raindrops refract sunlight like tiny prisms and make a rainbow.")],
             ("Refraction is reflection", "Refraction and reflection are the same thing.", "Reflection **bounces** light back. Refraction **bends** light as it passes through."),
             ["Refraction is the bending of light.", "Lenses use refraction.", "Prisms and raindrops split white light into colours."]),
    "6.3": P(("A bright dot at dusk", "Aiden spots a bright dot near the setting Sun that doesn't twinkle. Dad says it's a planet. What is our Solar System like?"),
             [("Stars and planets", "At the centre is a star, the **Sun**, which gives out its own light. Eight **planets** orbit it and reflect its light. Close planets are hot and go round fast; far ones are cold and slow."),
              ("The planets in order", "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune. Mercury orbits in 88 days; Neptune takes about 165 years."),
              ("Days, years and the Moon", "The Earth spins once a day and orbits the Sun once a year. Our **Moon** orbits the Earth about once a month: its lit part grows (**waxing**) to full moon, then shrinks (**waning**) to new moon.")],
             ("The Moon makes light", "The Moon makes its own light.", "The Moon **reflects** light from the Sun. Only stars make their own."),
             ["Eight planets orbit the Sun. Mercury is closest.", "The Earth spins once a day and orbits once a year.", "The Moon waxes as its lit part grows, and wanes as it shrinks."]),
}
READ = make(6, 6, SPEC)
