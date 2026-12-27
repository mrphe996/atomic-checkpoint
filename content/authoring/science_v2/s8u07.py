from science_v2.k import Unit
U = Unit("s8u07")

U.q("P", "7.1", "O1", "A thermometer is put in a reaction that releases energy. What does it show?", ("The temperature rises", "Exothermic reactions transfer energy to the surroundings."), [("The temperature falls", "That is endothermic."), ("No change", "Energy is released.")])
U.q("R", "7.1", "O2", "Which is an exothermic change?", ("Burning wood", "Burning releases heat."), [("Melting ice", "Melting takes in energy."), ("Dissolving ammonium nitrate in water", "That gets colder.")])
U.q("E", "7.2", "O3", "A cold pack feels cold. Dan says it is making 'cold energy'. What is the correct explanation?", ("The reaction takes in energy from the surroundings", "It is endothermic."), [("The reaction makes a type of energy called cold", "Cold is a lack of thermal energy."), ("The reaction releases its energy into the surroundings", "Releasing energy would warm it.")])
U.q("R", "7.2", "O4", "Melting ice is an endothermic change. Why?", ("It takes in energy", "Energy is needed to break the forces between particles."), [("It gives out energy", "Freezing gives out energy."), ("The ice is very cold", "Being cold is not the reason.")])
V2 = U.V2
