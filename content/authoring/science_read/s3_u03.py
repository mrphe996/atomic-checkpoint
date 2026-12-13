# -*- coding: utf-8 -*-
"""Stage 3 · Unit 3 Light and shadows – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "3.1": P(("Tom's dark shape", "On a sunny day Tom runs in the park, and a dark shape runs with him everywhere he goes. What is it?"),
             [("Light travels in straight lines", "The Sun and a torch are light sources. Light shines in **straight lines**."),
              ("Making a shadow", "Your body is in the way and **blocks** the light. Behind you the light cannot reach. That dark place is your **shadow**."),
              ("No light, no shadow", "On a very cloudy day shadows are faint. In a completely dark room there is no shadow at all.")],
             ("My shadow is in front of me", "My shadow is between me and the Sun.", "Your shadow is **behind** you, on the side away from the light."),
             ["Light travels in straight lines.", "A shadow forms when something blocks the light.", "No light, no shadow."]),
    "3.2": P(("A giant teddy", "At a puppet show, a tiny teddy makes a giant shadow on the wall. How?"),
             [("Near the light", "Hold a teddy between a torch and a wall. Move it **close to the torch** and the shadow gets **big**."),
              ("Near the wall", "Move the teddy close to the wall, away from the torch, and the shadow gets **smaller**."),
              ("Shadows during the day", "In the morning and evening the Sun is low and your shadow is **long**. At midday the Sun is high and your shadow is **shortest**.")],
             ("A red ball makes a red shadow", "A red ball makes a red shadow.", "Shadows have **no colours**. A red ball makes a dark, round shadow."),
             ["Close to the light: big shadow.", "Far from the light: small shadow.", "Shadows are long in the morning and evening, and short at midday."]),
    "3.3": P(("Window and wall", "Jack looks through the window and sees trees and sky. He looks at the wall and sees nothing behind it. Why?"),
             [("Transparent", "Light goes straight through glass. Glass is **transparent**: see-through. Clear water and cling film are transparent too."),
              ("Opaque", "Wood, brick, metal and a thick book let no light through. They are **opaque**, and they make dark shadows."),
              ("Choosing a material", "Windows are glass so light comes in and we can see out. Thick curtains are opaque, to keep the light out at bedtime.")],
             ("A glass front door", "Let's make a front door out of clear glass.", "Everyone could see in. A door is **opaque**, so nobody can see inside."),
             ["Transparent materials let light through. We can see through them.", "Opaque materials let no light through.", "We choose a material for its job."]),
    "3.4": P(("Mei's lantern", "Mei's paper lantern glows softly. Light comes through, but you cannot see the candle clearly. What kind of material is it?"),
             [("Translucent", "A bumpy bathroom window lets light in, but everything looks **blurry**. Materials like this are **translucent**."),
              ("Three groups", "**Transparent** lets all the light through. **Translucent** lets some light through. **Opaque** lets no light through."),
              ("Testing", "Hold a thin plastic bag up to a window: light comes through but you cannot see clearly. It is translucent, like tissue paper and frosted glass.")],
             ("Frosted glass is transparent", "Frosted glass is transparent, because it is glass.", "Frosted glass only lets **some** light through. It is **translucent**."),
             ["Transparent: all light.", "Translucent: some light – things look blurry.", "Opaque: no light."]),
}
READ = make(3, 3, SPEC)
