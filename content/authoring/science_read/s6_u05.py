# -*- coding: utf-8 -*-
"""Stage 6 · Unit 5 Forces and electricity – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "5.1": P(("Jumping on the Moon", "An astronaut on the Moon jumps much higher than on Earth, and her suit feels lighter. But she hasn't lost any of herself. What changed?"),
             [("Mass", "**Mass** is the amount of stuff in an object, measured in grams and kilograms with a balance. It is the same on Earth, on the Moon, anywhere."),
              ("Weight", "**Weight** is the force of gravity pulling an object down. It is a force, so it is measured in **newtons (N)** with a forcemeter."),
              ("The pattern", "On Earth every kilogram weighs about **10 N**: a 3 kg bag weighs about 30 N. On the Moon gravity is weaker, so your weight is about one sixth – but your mass stays the same.")],
             ("My weight is 30 kg", "My weight is thirty kilograms.", "Kilograms measure **mass**. Weight is a force, measured in **newtons**."),
             ["Mass is the amount of stuff, in kilograms.", "Weight is the pull of gravity, in newtons.", "On Earth, 1 kg weighs about 10 N."]),
    "5.2": P(("The skydiver", "A skydiver falls faster and faster, then opens her parachute and floats gently down. What changed her speed?"),
             [("What forces do", "Forces can make things start, speed up, slow down, stop, change direction or change shape. We draw them as labelled arrows; a longer arrow means a bigger force."),
              ("Balanced forces", "A book on a table: gravity pulls down and the table pushes up just as hard. The forces are **balanced**, so nothing changes."),
              ("Unbalanced forces", "Just after jumping, gravity's arrow is long and air resistance short: **unbalanced**, so she speeds up. The parachute's big surface makes lots of air resistance; the forces balance and she falls at a slow, steady speed.")],
             ("A still object has no forces", "If something isn't moving, there are no forces on it.", "There can be forces, but they are **balanced** – like the book on the table."),
             ["Balanced forces don't change how something moves.", "Unbalanced forces make things speed up, slow down or turn.", "Air resistance and friction act against movement."]),
    "5.3": P(("Cork and coin", "Noor drops a cork and a coin into water. The cork bobs on top; the coin sinks. Why?"),
             [("Weight and upthrust", "An object in water has its **weight** pulling down and **upthrust** pushing up. If upthrust is as big as the weight, it floats; if the weight is bigger, it sinks."),
              ("Displacement", "An object in water pushes water out of the way – it **displaces** it, and the level rises. The more water displaced, the bigger the upthrust."),
              ("Shape matters", "A ball of clay sinks, but the same clay made into a wide, hollow boat floats. A huge steel ship floats because its shape displaces lots of water. Life jackets are full of air.")],
             ("Heavy things always sink", "Heavy things always sink.", "A giant ship is very heavy but floats. **Shape** matters too."),
             ["Upthrust is the upward push of water.", "Displacing more water gives more upthrust.", "An object floats when upthrust equals its weight."]),
    "5.4": P(("Grandma's fairy lights", "One bulb breaks in Grandma's old fairy lights and the whole string goes dark. Her new ones keep shining. What's the difference?"),
             [("Circuit diagrams", "Electricity flows only round a complete circuit. A **circuit diagram** uses simple symbols for a cell, a lamp, a switch and wires, so anyone can read it."),
              ("Series circuits", "In a **series** circuit everything is in one loop. Add a lamp and both are dimmer – they share the push from the cell. If one lamp breaks, the loop is broken and all go out."),
              ("Parallel circuits and cells", "In a **parallel** circuit each lamp has its own path, so both shine brightly and the others stay on if one breaks. More cells give more push (voltage) and brighter lamps.")],
             ("More lamps in series are brighter", "Adding more lamps in series makes them all brighter.", "More lamps in series **share** the push from the cell, so they are **dimmer**."),
             ["A circuit diagram uses symbols.", "Series: one loop. Parallel: separate branches.", "More cells make lamps brighter."]),
}
READ = make(6, 5, SPEC)
