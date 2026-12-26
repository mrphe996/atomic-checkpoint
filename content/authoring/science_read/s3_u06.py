# -*- coding: utf-8 -*-
"""Stage 3 · Unit 6 The Earth and the Moon – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "6.1": P(("Blast off!", "Our rocket zooms up into space. Look back at the Earth – what shape is it?"),
             [("Spheres", "From space the Earth is round, like a ball. A ball shape is called a **sphere**. The Sun and the Moon are spheres too."),
              ("Sizes", "The **Sun** is a giant ball of very hot gas – the biggest of the three. The Earth is bigger than the Moon, and the **Moon** is the smallest."),
              ("Far things look small", "Hold a football near your eye and look at a far-away house: the football looks bigger. Things in the sky look small because they are very far away.")],
             ("The Earth is flat", "The Earth is flat, like a pancake.", "Photos from space show the Earth is a **sphere**, round like a ball."),
             ["The Earth, the Sun and the Moon are spheres.", "The Sun is the biggest.", "The Moon is the smallest."]),
    "6.2": P(("Watching the Moon", "Every night for a month, Nadia looks at the Moon from her window. It travels across the sky. What is the Moon doing?"),
             [("The Moon orbits the Earth", "The Moon travels round and round the Earth: it **orbits** the Earth. One trip takes about **one month**."),
              ("The Moon's surface", "The Moon is covered in grey rocks and dust, with big round holes called **craters**. There is almost no air. Some dark, cold craters hold water ice."),
              ("Moonlight", "The Moon does not make its own light. It **reflects** light from the Sun. Astronauts' footprints are still there, because no wind blows them away.")],
             ("One orbit every day", "The Moon goes round the Earth once every day.", "One trip round the Earth takes about **a month**."),
             ["The Moon orbits the Earth, about once a month.", "It has craters and almost no air.", "It reflects light from the Sun."]),
    "6.3": P(("A changing Moon?", "Leo sees a big round Moon, a week later half a circle, then just a thin slice. Is the Moon really changing shape?"),
             [("Half is lit", "The Moon is always a round ball, and the Sun always lights up **half** of it. As it orbits the Earth we see different amounts of the bright half."),
              ("The phases", "These shapes are the **phases** of the Moon: **new moon** (we cannot see it), **crescent** (a thin slice), half moon and **full moon** (a big bright circle)."),
              ("A repeating pattern", "Night by night a little more is lit, from crescent to half to full, then less again. The pattern repeats about every month.")],
             ("Something bites the Moon", "Something bites the Moon and makes it smaller.", "Nothing bites it. The Moon stays round; we just see **more or less** of its lit half."),
             ["The Moon is always round. The Sun lights half of it.", "New, crescent, half and full are phases of the Moon.", "The pattern repeats about every month."]),
}
READ = make(3, 6, SPEC)
