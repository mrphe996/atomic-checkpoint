# -*- coding: utf-8 -*-
"""Stage 4 · Unit 2 Energy – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "2.1": P(("Your day", "You ran and played, a lamp lit your room, and a cooker made your dinner hot. What do all of these need?"),
             [("Everything needs energy", "Everything that happens needs **energy**."),
              ("Kinds of energy", "**Light** energy lets us see. **Heat** energy keeps us warm. **Sound** energy lets us hear. **Movement** energy makes things go."),
              ("A campfire", "A campfire glows (light), is warm (heat) and crackles (sound). The Sun gives us light and heat; wind gives movement energy.")],
             ("Only machines use energy", "Only machines use energy.", "People, animals and plants use energy too. You need energy to run and think."),
             ["Everything that happens needs energy.", "Light, heat, sound and movement are kinds of energy.", "One thing can give out several kinds."]),
    "2.2": P(("Goal!", "Ravi runs up and kicks the ball into the net. Where did the ball get its energy?"),
             [("Energy is transferred", "Your moving leg has movement energy. When you kick, the energy moves into the ball. To **transfer** means to move from one thing to another."),
              ("A chain of energy", "Food gives energy to your body, your body gives energy to the ball – energy moves along a chain."),
              ("Stored energy", "**Food**, **fuel** and **batteries** store energy. Winding a toy car stores energy in a spring; let go, and it makes the car move.")],
             ("Energy disappears", "After I kick the ball, the energy just disappears.", "Energy does not disappear. It moves to the ball, then to the air and ground as heat and sound."),
             ["Energy can be transferred from one thing to another.", "Food, fuel and batteries store energy.", "Burning wood gives out heat and light."]),
    "2.3": P(("Mia's torch", "Camping in the dark, Mia switches on her torch – click! Now she can see. What happens to the energy inside?"),
             [("Energy changes", "The torch battery stores energy and the bulb changes it into **light**. Energy can change from one kind to another."),
              ("Machines that change energy", "A **kettle** changes electricity into heat. A **speaker** changes it into sound. A **fan** changes it into movement. A TV gives light and sound."),
              ("Warm hands", "Rub your hands together fast and they feel warm: movement energy changed into heat energy.")],
             ("A bulb only makes light", "A light bulb only makes light.", "An old bulb gets hot: it makes light **and some heat** too."),
             ["Energy can change from one kind to another.", "A bulb makes light. A kettle makes heat.", "A speaker makes sound. A fan makes movement."]),
    "2.4": P(("The sunny meadow", "Grass grows tall, a rabbit nibbles it, and a fox watches the rabbit. Where does each one get its energy?"),
             [("Producers", "Plants make their own food in their leaves, using energy from **sunlight**. They are **producers**."),
              ("Consumers", "Animals cannot make their own food. They eat plants or other animals. They are **consumers**."),
              ("Food chains", "Grass → rabbit → fox is a **food chain**: energy passes along it. In the sea: seaweed → small fish → shark.")],
             ("Plants get food from the soil", "Plants get their food from the soil.", "Plants take in water from the soil, but **make their food in their leaves**, using sunlight."),
             ["Plants are producers. They use sunlight to make food.", "Animals are consumers.", "Energy passes along a food chain."]),
}
READ = make(4, 2, SPEC)
