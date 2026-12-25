# -*- coding: utf-8 -*-
"""Stage 5 · Unit 2 Sound – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "2.1": P(("Jumping rice", "Mo puts some rice on a drum and hits it – boom! The rice jumps up and down. Why?"),
             [("Vibrations", "Hum with your hand on your throat and feel a buzz. A guitar string, a bell and a drum skin all move back and forth very fast. Every sound is made by something **vibrating**."),
              ("Sound travels", "The vibrations pass through the air into your ear: air particles bump into each other and pass the vibration along. Sound also travels through **liquids** (whale songs) and **solids** (an ear on a table)."),
              ("No sound in space", "Sound needs something to travel through. In space there is no air, so there is no sound at all.")],
             ("Shouting on the Moon", "Astronauts can shout to each other on the Moon.", "There is **no air** on the Moon to carry vibrations. Astronauts use radios."),
             ["Every sound is made by something vibrating.", "Sound travels through gases, liquids and solids.", "Sound cannot travel through empty space."]),
    "2.2": P(("Siren and lorry", "A fire engine's siren is loud and high. A big lorry rumbles by, low and deep. How are these sounds different?"),
             [("Volume", "**Volume** is how loud or quiet a sound is. **Big** vibrations make a loud sound; small vibrations make a quiet one. Hit a drum harder for a louder sound."),
              ("Pitch", "**Pitch** is how high or low a sound is. **Fast** vibrations make a high pitch, like a mouse; slow vibrations make a low pitch, like an elephant."),
              ("A twanging ruler", "A long piece of ruler over the table edge wobbles slowly – low sound. A short piece wobbles fast – high sound.")],
             ("Loud means high", "A loud sound is always a high sound.", "Volume and pitch are **different**. A lorry is loud **and** low."),
             ["Volume is loud or quiet. Bigger vibrations are louder.", "Pitch is high or low. Faster vibrations are higher.", "Very loud sounds can hurt your ears."]),
    "2.3": P(("Drilling next door", "Next door they are drilling. Nora shuts the window and puts on a woolly hat, and it's quieter. Why?"),
             [("Distance", "Walk away from a ringing alarm clock and it sounds quieter. The vibrations spread out and get weaker."),
              ("Sound insulators", "Wrap the clock in a thick towel and the sound is muffled. Soft materials like foam and wool **absorb** vibrations; they are good **sound insulators**."),
              ("A fair test", "Wrap a timer in one material at a time and walk away until you cannot hear it. The shorter the distance, the better the insulator.")],
             ("Metal blocks sound best", "Hard metal is the best way to block sound.", "Sound travels **well** through metal. **Soft** materials absorb it better."),
             ["Sounds get quieter further away.", "Soft materials absorb vibrations.", "They are good sound insulators."]),
    # the drawing of the film ("more water, less air, higher note") belongs to "Bottles: tap or blow"; Jay taps, so the hook has plain bottles
    "2.4": P(("Bottle music", "Jay lines up bottles with different amounts of water and taps them – ting! tong! Each sounds different. How do we change pitch?"),
             [("Strings", "A string that is **shorter**, **tighter** or **thinner** vibrates faster and makes a **higher** note. A drummer tightens a drum skin to raise its pitch."),
              ("Air in tubes", "In a recorder or trumpet, air vibrates inside a tube. A **short** column of air makes a high note; a long column makes a low note."),
              ("Bars", "On a xylophone the **longest** bar vibrates most slowly and makes the lowest note."),
              ("Bottles: tap or blow", "**Tap** a bottle: the glass and the water vibrate. More water vibrates more slowly and makes a **lower** note. **Blow** across a bottle: the air inside vibrates. More water leaves a shorter column of air, and that makes a **higher** note.")],
             ("Loosen for a higher note", "To make a higher note, loosen the guitar string.", "A looser string vibrates more slowly: a **lower** note. **Tighten** it to go higher."),
             ["Shorter, tighter or thinner makes a higher pitch.", "Longer or looser makes a lower pitch.", "Musicians tune instruments by changing tension."]),
}
READ = make(5, 2, SPEC)
