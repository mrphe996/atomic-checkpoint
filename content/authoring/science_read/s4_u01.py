# -*- coding: utf-8 -*-
"""Stage 4 · Unit 1 Living things – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "1.1": P(("Something hard inside", "Squeeze your hand gently, tap your knee, touch your chin. Can you feel something hard inside? What is it?"),
             [("Bones make a skeleton", "Those hard parts are **bones**. All your bones together make your **skeleton**."),
              ("Skull, ribs and spine", "Your **skull** is the bone round your head, like a helmet. Your **ribs** make a cage round your heart and lungs. Your **spine** runs down your back."),
              ("Different sizes", "Your leg bone is long; the bones in your ear are tiny. Doctors use X-rays to see bones and check if one is broken.")],
             ("All bones are the same size", "All my bones are the same size.", "Bones come in **different sizes**: the leg bone is long, the ear bones are tiny."),
             ["All your bones make your skeleton.", "The skull protects your brain.", "The ribs protect your heart and lungs."]),
    "1.2": P(("A floppy jellyfish", "Imagine you had no bones at all. You would be floppy, like a jellyfish! Why do we need a skeleton?"),
             [("Support", "Your skeleton holds you up so you can stand tall, like the poles inside a tent. Your backbone keeps you straight."),
              ("Protect", "The skeleton protects soft parts inside: the ribs cover the heart and lungs, and the skull covers the brain."),
              ("Move", "Bones work with your muscles to help you **move**.")],
             ("A skeleton only helps us stand", "My skeleton only helps me stand.", "It has three jobs: **support**, **protect** and **move**."),
             ["The skeleton has three jobs.", "Support, protect and move.", "Ribs and skull protect soft organs."]),
    "1.3": P(("Superhero arm", "Bend your arm like a superhero and put your other hand on top. Can you feel it getting hard? What is working?"),
             [("Muscles pull bones", "That hard part is a **muscle**. Muscles are joined to bones. When a muscle pulls, the bone moves."),
              ("Working in pairs", "Muscles work in **pairs**. To bend your arm the top muscle **contracts** (gets shorter and fatter) and the bottom muscle **relaxes**."),
              ("Joints", "Bones meet at **joints**, like the elbow and the knee. Exercise makes muscles stronger, and your heart is a muscle too.")],
             ("Muscles push bones", "Muscles push my bones to move them.", "Muscles can only **pull**. That is why they work in **pairs**."),
             ["Muscles pull on bones to move them.", "They work in pairs.", "Bones meet at joints, like the elbow and knee."]),
    "1.4": P(("The rock pool", "At a rock pool Ella finds a crab, a snail and a little fish. Do they all have bones like us?"),
             [("Vertebrates", "A fish, a frog, a bird and a dog all have a backbone. Animals with a backbone are **vertebrates**."),
              ("Invertebrates", "Animals with no backbone are **invertebrates**: worms, spiders, snails and insects. Most animals on Earth are invertebrates."),
              ("Outside skeletons", "A snail has a hard shell to protect it. A crab wears its skeleton on the outside, like a suit of armour.")],
             ("Big animals have a backbone", "An octopus is big, so it must have a backbone.", "Size does not matter. An octopus has **no bones** at all – it is an invertebrate."),
             ["Vertebrates have a backbone.", "Invertebrates have no backbone.", "Some have a shell or an outside skeleton."]),
    "1.5": P(("Sam's cold", "Sam has a cold and sneezes – achoo! The next day his friend has a cold too. How did it spread?"),
             [("Germs", "When Sam sneezed, tiny **germs** flew into the air. Germs are too small to see, and they can spread illness."),
              ("Stopping germs", "Sneeze into a tissue or your elbow and put the tissue in the bin. Wash your hands with soap: wet, soap, rub for twenty seconds, rinse, dry."),
              ("Medicines", "When we are ill a doctor may give us **medicine** to help us get better. A **vaccine** helps the body fight germs before we get ill.")],
             ("Pills that look like sweets", "These pills look like sweets – let's try one.", "Never take medicine on your own. Only a **trusted adult** should give it to you."),
             ["Germs are too small to see. They can spread and make us ill.", "Wash your hands and cover sneezes.", "Only take medicine from a trusted adult."]),
}
READ = make(4, 1, SPEC)
