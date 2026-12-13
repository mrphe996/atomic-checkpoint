# -*- coding: utf-8 -*-
"""Stage 3 · Unit 5 Forces and magnets – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "5.1": P(("Moving day", "The Lee family is moving house. They push boxes, pull suitcases and lift heavy bags. How do we make things move?"),
             [("A force is a push or a pull", "A **push** moves something away from you; a **pull** moves it towards you. Opening a drawer is a pull."),
              ("What forces do", "Forces can make things start or stop moving, change direction, and change shape – like squashing play dough."),
              ("Measuring a force", "A **forcemeter** has a spring inside. Pull it, the spring stretches, and the number shows the size of the pull.")],
             ("Forces only make things go", "Forces can only make things go.", "Forces can also **stop** things, **turn** them and change their **shape**."),
             ["A force is a push or a pull.", "Forces start, stop, turn and squash things.", "A forcemeter measures forces."]),
    "5.2": P(("Up and down", "Lily throws a ball up into the air. Up it goes – then down it comes. Why does it always come back down?"),
             [("Gravity", "The Earth pulls everything towards it. This pull is a force called **gravity**. It keeps your feet on the ground."),
              ("Gravity everywhere", "Rain falls down, you slide down a slide, and water runs downhill – that is all gravity."),
              ("Feather and book", "A book falls fast and a feather floats down slowly, because air pushes on the feather. Gravity pulls both down. On the Moon gravity is weaker, so astronauts bounce.")],
             ("Gravity does not pull a balloon", "A balloon floats up, so gravity does not pull it.", "Gravity pulls **everything**. The gas in the balloon is lighter than air, so air pushes it up."),
             ["Gravity is a force.", "The Earth pulls things towards it.", "That is why things fall down."]),
    "5.3": P(("Ice and carpet", "Ben slides fast on smooth ice, then runs onto the carpet and stops quickly. Why does he stop?"),
             [("Friction", "Roll a ball across grass and it slows down and stops. A force called **friction** slows it down."),
              ("Rough and smooth", "Friction happens when two surfaces rub. **Smooth** surfaces like ice have little friction; **rough** surfaces like carpet have lots."),
              ("Useful friction", "Bike brakes rub on the wheels to stop the bike. Bumpy shoe soles **grip** the floor so we do not slip.")],
             ("Friction is always bad", "Friction is always bad – let's get rid of it.", "Friction helps us **walk** and helps cars and bikes **stop**. Without it we would slip everywhere."),
             ["Friction is a force that slows things down.", "Rough surfaces have lots of friction.", "Smooth surfaces have little."]),
    "5.4": P(("Maya's fridge", "Maya sticks her drawing on the fridge with a magnet, and it holds tight. How do magnets work?"),
             [("Attract", "Hold a magnet near a paper clip and – click! – the clip jumps onto it. The magnet **attracts** (pulls) the clip without touching it."),
              ("Poles", "A magnet has two ends called **poles**: a north pole and a south pole. The poles pull the hardest."),
              ("Attract and repel", "A north pole and a south pole snap together: different poles **attract**. Two north poles push apart: the same poles **repel**.")],
             ("Magnets must touch", "Magnets must touch things to pull them.", "Magnets can pull **from a distance**, without touching."),
             ["Magnets attract some things.", "A magnet has a north and a south pole.", "Different poles attract. Same poles repel."]),
    "5.5": P(("Testing the kitchen", "Zayd takes a magnet round the kitchen. Will it stick to everything?"),
             [("Magnetic", "A steel spoon sticks to a magnet; a teddy does not. Things that stick to a magnet are **magnetic**. Iron is magnetic, and steel is made from iron."),
              ("Not magnetic", "Wood, plastic, paper, glass and rubber do not stick. They are **non-magnetic**."),
              ("Not all metals", "A steel food can sticks, but a shiny aluminium drink can does not. A gold ring does not stick either. Only some metals are magnetic.")],
             ("Shiny means magnetic", "It's shiny, so it must be magnetic.", "Shiny does not mean magnetic. **Test** it with a magnet to find out."),
             ["Iron and steel are magnetic.", "Most other materials are not magnetic.", "Most metals are not magnetic."]),
}
READ = make(3, 5, SPEC)
