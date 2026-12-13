# -*- coding: utf-8 -*-
"""Stage 6 · Unit 1 The human body – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "1.1": P(("A racing heart", "Yusuf runs a race. When he stops, his heart is going thump, thump, thump. Why is it beating so fast?"),
             [("The heart and blood vessels", "The **heart** is a strong muscle about the size of your fist. Each squeeze pushes blood into **blood vessels** that reach every part of the body. Together they make the **circulatory system**."),
              ("Two sides, two trips", "The **right** side of the heart pumps blood a short way to the **lungs** to pick up oxygen. The stronger **left** side pumps it all round the body. Then it comes back, again and again."),
              ("Arteries, veins and capillaries", "**Arteries** carry blood away from the heart; **veins** bring it back; tiny **capillaries** in between pass oxygen and food to the body and take away carbon dioxide."),
              ("Pulse and exercise", "Two fingers on your wrist feel your **pulse**: one bump per heartbeat. 70 beats a minute at rest, 120 after star jumps. Working muscles need more oxygen and food, so the heart beats faster.")],
             ("Blood never comes back", "Blood goes from the heart to the body and never comes back.", "Blood goes **round and round** in a loop and always returns to the heart – that's why it's called **circulation**."),
             ["The heart and blood vessels make the circulatory system.", "The right side pumps blood to the lungs; the left side round the body.", "Arteries carry blood away from the heart; veins bring it back."]),
    "1.2": P(("Ruby's balloon", "Ruby blows up a balloon – puff, puff, puff! The air comes from her lungs. How do they work?"),
             [("The respiratory system", "Air goes in through the nose or mouth, down the **windpipe**, which splits to carry air into the two **lungs**. The lungs sit inside the **ribs**, with a sheet of muscle, the **diaphragm**, underneath."),
              ("Breathing in and out", "Breathing in: the diaphragm tightens and moves **down** and the ribs move up and out, so the chest gets bigger and air rushes in. Breathing out: the diaphragm relaxes back **up** and air is squeezed out."),
              ("Air sacs", "Deep in the lungs are millions of tiny **air sacs** with blood all round. Oxygen passes into the blood; carbon dioxide passes out and is breathed out."),
              ("A model and a graph", "In a bottle model, pulling down the rubber sheet (the diaphragm) fills the balloon (a lung). A graph shows breathing rising from 16 to 42 breaths a minute with running, then falling back.")],
             ("Lungs suck air in by themselves", "The lungs suck air in all by themselves.", "Lungs have no muscles. The **diaphragm** and **rib muscles** do the work; the lungs just fill up."),
             ["Air goes in through the nose, down the windpipe, into the lungs.", "Breathing in, the diaphragm tightens and moves down.", "Exercise makes us breathe faster, to get more oxygen."]),
    "1.3": P(("A deep voice", "Anna looks at an old photo of her big brother. He was small; now he's tall and his voice is deep. Why do bodies change?"),
             [("Puberty", "Between about 9 and 16, a child's body changes into an adult's. This is **puberty**: growth spurts, hair in new places, oily skin, deeper voices for boys, and changing feelings. Everyone goes at their own speed."),
              ("Hormones", "The changes are started by **hormones**: chemical messengers made in the body and carried by the blood."),
              ("The reproductive system", "A man's **testes** make sperm cells; a woman's **ovaries** make egg cells. About once a month an egg travels along the **oviduct** towards the **uterus**. Fertilisation happens in the oviduct, and a baby grows in the uterus for about nine months.")],
             ("Puberty starts at ten", "Everyone starts puberty on their tenth birthday.", "Puberty starts at **different ages**, from about 9 to about 16. Earlier or later is normal."),
             ["In puberty, a child's body changes into an adult's.", "Hormones cause the changes.", "Fertilisation happens in the oviduct; a baby grows in the uterus."]),
    "1.4": P(("A spreading cold", "Achoo! Ben has a cold. By Friday his sister and two friends are sneezing too. How did it spread?"),
             [("Microorganisms", "Some diseases are caused by tiny living things, **microorganisms** (germs): **fungi**, **bacteria** and **viruses**. Viruses are the smallest and can only multiply inside living cells."),
              ("How germs spread", "Germs spread in drops from coughs and sneezes, by touching things then our mouth, nose or eyes, and in dirty food and water. Some diseases are spread by insect bites."),
              ("Defence and prevention", "**White blood cells** find and destroy germs. A **vaccine** teaches the body to recognise a germ. Sneeze into a tissue, bin it, and wash your hands with soap for twenty seconds.")],
             ("All microorganisms are bad", "All microorganisms are bad for us.", "Many are **helpful**: yeast makes bread rise and some bacteria help us digest food."),
             ["Fungi, bacteria and viruses can cause disease. Viruses are the smallest.", "Germs spread in coughs, sneezes, touch, and dirty food and water.", "Tissues and soap help stop them spreading."]),
}
READ = make(6, 1, SPEC)
