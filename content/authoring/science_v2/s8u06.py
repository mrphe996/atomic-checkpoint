from science_v2.k import Unit
U = Unit("s8u06")

U.q("P", "6.1", "O1", "Magnesium is heated in air. What forms?", ("Magnesium oxide", "Metal + oxygen → metal oxide."), [("Magnesium carbonate", "Carbon is not involved."), ("Nothing – magnesium does not react", "Magnesium burns with a bright white flame.")])
U.q("P", "6.2", "O2", "A small piece of potassium is put in water. What happens?", ("It fizzes violently and gives a lilac flame", "Potassium is very reactive."), [("Nothing: metals do not react with water", "Potassium reacts very quickly with water."), ("It sinks and slowly turns to rust over a few days", "That describes iron.")])
U.q("F", "6.3", "O3", "To compare how reactive metals are with acid, what should be kept the same?", ("The volume of the acid and the size of the metal pieces", "Only the type of metal should change."), [("The type of metal and the volume of the acid", "That is what is being tested."), ("The number of bubbles that each metal makes in one minute", "That is what is observed.")])
U.q("R", "6.4", "O4", "Why is copper used for water pipes rather than magnesium?", ("Copper is less reactive, so it does not react with water", "Magnesium would react."), [("Copper is the cheapest metal, so the pipes cost less", "Reactivity is the key reason."), ("Magnesium is a non-metal, so it cannot be made into pipes", "Magnesium is a metal.")])
V2 = U.V2
