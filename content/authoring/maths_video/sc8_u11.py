# -*- coding: utf-8 -*-
"""Science Stage 8 · Unit 11 Magnetism – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 11.1 Magnetic fields
O = "O1"
AT["11.1"] = {"s8u11v1k1": 38.7, "s8u11v1k2": 50.2, "s8u11v1k3": 65.5, "s8u11v1k4": 78.6, "s8u11v1k5": 110.7, "s8u11v1k6": 129.3, "s8u11v1k7": 185.4}
QS["11.1"] = {
    "s8u11v1k1": fill("s8u11v1k1q", O, "Two North poles are brought together. Do they attract or repel?", ["repel", "they repel", "repulsion", "push apart"],
                      "Like poles…", "Like poles repel; unlike poles attract.", mis=[(["attract"], "North and North are like poles, so they repel.")]),
    "s8u11v1k2": cloze("s8u11v1k2q", O, "Complete the list of magnetic materials.", "iron, nickel, {0} and {1}",
                       [["cobalt", "steel"], ["steel", "cobalt"]], "One is an alloy of iron.", "Iron, nickel, cobalt and steel are magnetic; copper and aluminium are not."),
    "s8u11v1k3": mt("s8u11v1k3q", "M", O, "Match each kind of magnet to its description.",
                    [("permanent magnet", "keeps its magnetism"), ("temporary magnet (soft iron)", "magnetic only while in a magnetic field"), ("electromagnet", "can be switched on and off")],
                    hint="Heating or dropping a permanent magnet can destroy its magnetism.", reason="Different magnets suit different jobs."),
    "s8u11v1k4": ms("s8u11v1k4q", "M", O, "PREDICT: select ALL the objects the magnet will pick up.", ["an iron nail", "a steel paper clip"],
                    [("a copper coin", "Copper is a metal, but it is not magnetic."), ("an aluminium can", "Aluminium is a metal, but it is not magnetic."), ("a plastic spoon", "Plastic is not magnetic.")],
                    reason="Only magnetic materials are attracted.", skill="Prediction"),
    "s8u11v1k5": ex("s8u11v1k5q", "H", O, "Explain the result. Why is 'all metals are magnetic' wrong?",
                    [("only magnetic materials (iron, steel, nickel, cobalt) were attracted", ["iron|steel|nickel|cobalt|magnetic material"]), ("copper and aluminium are metals but not magnetic", ["copper|aluminium|aluminum"])],
                    "Only magnetic materials such as iron and steel were attracted. Copper and aluminium are metals, but they are not magnetic, so not all metals are magnetic.",
                    hint="Which metals stayed on the table?", need=2),
    "s8u11v1k6": fill("s8u11v1k6q", O, "Where is the magnetic field of a bar magnet strongest?", ["at the poles", "poles", "the poles", "at the ends", "ends"],
                      "Where are the field lines closest together?", "The field lines are closest together at the poles, so the field is strongest there.",
                      mis=[(["in the middle", "middle", "centre"], "The field is weakest in the middle; field lines bunch together at the poles.")]),
    "s8u11v1k7": mt("s8u11v1k7q", "M", O, "Match each to how Earth's magnetic field helps.",
                    [("a compass", "its needle points north"), ("migrating birds", "use it to navigate"), ("fast charged particles from the Sun", "the field protects us from them")],
                    hint="Earth's field is shaped like a bar magnet's.", reason="Moving molten metal in the outer core makes Earth's field."),
}

# ---------------------------------------------------------------- 11.2 Electromagnets
O = "O2"
AT["11.2"] = {"s8u11v2k1": 13.8, "s8u11v2k2": 44.7, "s8u11v2k3": 63.5, "s8u11v2k4": 69.1, "s8u11v2k5": 79.4, "s8u11v2k6": 103.3, "s8u11v2k7": 110.7}
QS["11.2"] = {
    "s8u11v2k1": fill("s8u11v2k1q", O, "Which Danish scientist noticed a compass needle moving when an electric current was switched on?", ["Ørsted", "Oersted", "Orsted", "Hans Christian Ørsted", "Hans Christian Oersted"],
                      "Hans Christian …", "Ørsted showed that electricity and magnetism interact."),
    "s8u11v2k2": mc("s8u11v2k2q", "M", O, "When the current to an electromagnet stops, what happens?",
                    ("It loses its magnetism and the paper clips drop.", "Yes – that is why it can be switched on and off."), [("It stays magnetic for ever.", "That would be a permanent magnet."),
                                                                                                                       ("It becomes a stronger magnet.", "No current means no magnetic field from the coil."), ("It repels the paper clips.", "It simply stops attracting them.")],
                    hint="What makes the magnetic field?", reason="No current → no magnetic field → the clips drop.", skill="Reasoning"),
    "s8u11v2k3": ms("s8u11v2k3q", "M", O, "Select ALL the changes that make an electromagnet stronger.", ["more turns on the coil", "a bigger current"],
                    [("a plastic core instead of iron", "An iron or steel core makes it stronger; plastic does not."), ("fewer cells", "Fewer cells means less current, so a weaker magnet.")],
                    reason="More turns, more current and an iron core all make the field stronger.", skill="Knowledge"),
    "s8u11v2k4": cloze("s8u11v2k4q", O, "Complete the sentence.", "An iron or steel {0} concentrates the magnetic field {1}, making the electromagnet stronger.",
                       [["core"], ["lines"]], "The nail inside the coil.", "An iron core concentrates the field lines."),
    "s8u11v2k5": mt("s8u11v2k5q", "M", O, "In the paper clip investigation, match each variable to its type.",
                    [("the number of turns", "independent variable"), ("the number of paper clips picked up", "dependent variable"), ("the same cell and the same nail", "control variables")],
                    hint="Which one do you change on purpose?", reason="Change only one factor at a time for a fair test.", skill="Data"),
    "s8u11v2k6": mt("s8u11v2k6q", "M", O, "Match each number of turns to the paper clips picked up.",
                    [("10 turns", "3 clips"), ("20 turns", "6 clips"), ("30 turns", "9 clips")],
                    hint="The points rise in an almost straight line.", reason="More turns → more paper clips, in proportion.", skill="Data"),
    "s8u11v2k7": fill("s8u11v2k7q", O, "Use the pattern (10 turns → 3 clips). How many clips would you expect with 60 turns?", [value(18, "clips", "paper clips")],
                      "Each 10 turns picks up about 3 more clips.", "60 turns is 6 × 10 turns, so about 6 × 3 = 18 clips.", mis=[([value(12)], "Check: 30 turns → 9 clips, so 60 turns → 18.")], skill="Data"),
}

# ---------------------------------------------------------------- 11.3 Uses of electromagnets
O = "O3"
AT["11.3"] = {"s8u11v3k1": 15.3, "s8u11v3k2": 31.4, "s8u11v3k3": 46.3, "s8u11v3k4": 88.6, "s8u11v3k5": 99.7, "s8u11v3k6": 130.8, "s8u11v3k7": 145.2}
QS["11.3"] = {
    "s8u11v3k1": cloze("s8u11v3k1q", O, "Complete the sentence about a loudspeaker.", "A changing {0} in the coil makes a changing magnetic {1}, which moves the cone and makes sound.",
                       [["current"], ["field"]], "The coil is an electromagnet.", "Changing current → changing magnetic field → the cone vibrates → sound."),
    "s8u11v3k2": mt("s8u11v3k2q", "M", O, "Match each industrial use to what the electromagnet does.",
                    [("a scrapyard crane", "lifts scrap iron, then drops it"), ("a recycling plant", "pulls magnetic metals out of mixed waste"), ("a power station generator", "spinning electromagnets produce electricity")],
                    hint="Which one makes electricity?", reason="Electromagnets can be switched on and off and controlled.", skill="Application"),
    "s8u11v3k3": fill("s8u11v3k3q", O, "An MRI scanner uses a huge magnet to line up which atoms in your body?", ["hydrogen", "hydrogen atoms"],
                      "Your body contains lots of water, H₂O.", "MRI lines up hydrogen atoms; as they flip back they release energy that builds a picture."),
    "s8u11v3k4": mt("s8u11v3k4q", "M", O, "Match each everyday device to what its electromagnet does.",
                    [("electric doorbell", "pulls a metal striker onto the bell"), ("security door", "holds the door shut until the current is switched off"),
                     ("recycling centre magnet", "lifts steel cans, leaving aluminium cans behind")],
                    hint="Each works because the magnet can be switched on and off.", reason="Switching the current on and off controls the magnet.", skill="Application"),
    "s8u11v3k5": mc("s8u11v3k5q", "M", O, "Why is an electromagnet, not a permanent magnet, used in a security door?",
                    ("It can be switched off to let the door open.", "Yes – a permanent magnet would hold the door shut for ever."), [("It is cheaper than any permanent magnet.", "The key reason is that it can be switched off."),
                                                                                                                       ("It works without electricity.", "An electromagnet needs a current."), ("It is always stronger.", "Strength is not the main reason; switching it off is.")],
                    hint="What happens when a card is accepted?", reason="Electromagnets can be switched on and off.", skill="Reasoning"),
    "s8u11v3k6": fill("s8u11v3k6q", O, "Give one way to make an electromagnet stronger.", ["more turns", "/(more|extra|add).*(turn|coil|current|cell)|(bigger|larger|higher|increase).*(current)|iron core|steel core|(add|use).*(iron|steel)/i"],
                      "Think about the coil, the current and the core.", "More turns, more current, or an iron core."),
    "s8u11v3k7": ex("s8u11v3k7q", "M", O, "Why do scrapyards use electromagnets instead of permanent magnets?",
                    [("they can be switched off", ["switch|turn off|off"]), ("to drop the metal", ["drop|release|let go"])],
                    "Electromagnets can be switched off to drop the metal where it is needed; a permanent magnet would not let go.",
                    hint="What must the crane do after lifting the scrap?", need=2),
}
