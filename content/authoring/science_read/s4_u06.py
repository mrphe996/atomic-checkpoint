# -*- coding: utf-8 -*-
"""Stage 4 · Unit 6 Electricity – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "6.1": P(("Zara's tent lamp", "Zara builds a lamp for her tent with a battery, wires and a bulb, but the bulb stays dark. How can she make it light?"),
             [("A circuit", "Join the battery, wires and bulb in a loop and electricity flows round it. This is a **circuit**. It must be a complete loop with no gaps."),
              ("Conductors and insulators", "Materials that let electricity flow are **conductors**. Materials that do not are **insulators**."),
              ("Testing materials", "Put things in a gap in the circuit. A paper clip or a coin: the bulb lights – metal conducts. A rubber, wood or plastic: the bulb stays dark.")],
             ("It lights with a gap", "The bulb will light, even with a gap in the circuit.", "A gap **stops** the flow. The loop must be **complete**."),
             ["A circuit must be a complete loop.", "Conductors let electricity through, like metals.", "Insulators do not, like wood and plastic."]),
    "6.2": P(("A radio in the bath", "Leo wants to play music in the bath on a radio that plugs into the wall. Mum says 'Stop!' Why?"),
             [("Water conducts", "A scientist carefully put the wires of a small battery circuit into salty water, and the bulb glowed. **Water can conduct electricity.**"),
              ("Mains electricity is dangerous", "Electricity from a socket is very strong. With water it can flow through your body, and that can kill."),
              ("Staying safe", "Dry your hands before touching a switch. If a drink spills near a socket, do not touch it – tell an adult.")],
             ("Water near a socket is fine", "Water is fine near sockets, it is only a drink.", "Water can conduct electricity. Keep water **away** from sockets and plugs."),
             ["Water can conduct electricity.", "Never mix water and mains electricity.", "Dry your hands before touching switches."]),
    "6.3": P(("Ben's plug", "The pins of a plug are shiny metal, but the case is plastic. Why two materials?"),
             [("Metal pins", "Metal is a **conductor**, so electricity flows through the pins."),
              ("Plastic case", "Plastic is an **insulator**, so the case keeps us safe. A wire has a copper core inside and a plastic coat outside."),
              ("Safe tools", "An electrician's screwdriver has a metal tip to turn screws and a thick rubber handle to keep her hand safe.")],
             ("A metal coat is stronger", "Let's make the wire's coat out of metal, so it is stronger.", "A metal coat would let electricity reach your hand. The coat must be an **insulator**."),
             ["Conductors carry electricity, like metal wires.", "Insulators keep us safe, like plastic and rubber.", "Plugs, wires and tools use both."]),
    "6.4": P(("Ding dong!", "Ava presses the doorbell and it rings. When she lets go, it stops. How do we turn things on and off?"),
             [("A switch", "A **switch** is a component that opens or closes a circuit."),
              ("Closed and open", "**Closed**: the loop is complete, electricity flows, the bulb is on. **Open**: there is a gap, and the bulb is off."),
              ("Make a switch", "Two drawing pins and a paper clip: touch the clip to both pins – on; lift it – off. Turning lights off saves electricity.")],
             ("A switch takes out the battery", "Turning off a switch takes out the battery.", "The battery stays. The switch just **opens a gap** in the loop."),
             ["A closed switch completes the circuit.", "An open switch makes a gap.", "Switches save electricity."]),
    "6.5": P(("A dim torch", "Kai's torch is very dim and he can hardly see the path. How can he make it brighter?"),
             [("Components", "A battery, a bulb, a buzzer and a switch are the parts of a circuit, called **components**."),
              ("More bulbs, dimmer", "Add a second bulb to the same loop: both bulbs share the battery, so each is **dimmer**. Two buzzers buzz more quietly."),
              ("More batteries, brighter", "Add another battery and the bulb gets **brighter**. Big torches hold more batteries.")],
             ("More bulbs make each brighter", "More bulbs on one battery makes each one brighter.", "The bulbs share the battery, so each one gets **dimmer**."),
             ["Components are the parts of a circuit.", "More batteries: brighter.", "More bulbs: dimmer."]),
}
READ = make(4, 6, SPEC)
