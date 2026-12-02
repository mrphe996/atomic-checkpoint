# -*- coding: utf-8 -*-
"""Stage 6 Unit 3 (Nature): present simple for facts (3.1), relative clauses (3.2), Wh- questions (3.3).
Listening: Global English 6 Tracks 17 and 23 in practice, Tracks 19 and 18 in the Unit Test (licensed, cup:). Texts are Camday originals."""
from bank6 import F, C, W, paper, WR
from ekit import MC

PS, REL, WH, LIS = "Present simple", "Relative clauses", "Wh- questions", "Listening"
T17 = {"title": "Track 17 · The emperor penguin's winter", "set": "A nature documentary about how emperor penguins raise their chicks.", "audio": "cup:ge6/track17", "lines": [],
       "pics": [{"e": "🐧🥚", "t": "a penguin and its egg"}, {"e": "🌙❄️", "t": "the long dark winter"}]}
T23 = {"title": "Track 23 · How the sundew catches its prey", "set": "A girl explains how one carnivorous plant catches insects.", "audio": "cup:ge6/track23", "lines": [],
       "pics": [{"e": "🌿", "t": "the sundew's leaves"}, {"e": "🐜", "t": "an insect"}]}
T19 = {"title": "Track 19 · A food chain", "set": "A talk about how living things are linked in a food chain.", "audio": "cup:ge6/track19", "lines": [],
       "pics": [{"e": "🌾", "t": "grass"}, {"e": "🦗", "t": "grasshopper"}, {"e": "🐸", "t": "frog"}, {"e": "🦅", "t": "eagle"}]}
T18 = {"title": "Track 18 · Spring in the Antarctic", "set": "The documentary continues: the chicks hatch and the penguins survive the winter.", "audio": "cup:ge6/track18", "lines": [],
       "pics": [{"e": "🐧🐣", "t": "a penguin family"}]}

L31 = [F("Listen to Track 17. Where do emperor penguins live? In the ___.", "Antarctic|Antarctica", "the coldest place on Earth", "emperor penguins in the Antarctic", sk=LIS, listen=T17),
       F("Listen again. How do the penguins keep the egg warm? They balance it on their ___.", "feet", "Look at the picture: where is the egg?", "balancing it on their feet", sk=LIS, listen=T17),
       MC("Listen again. What happens if the egg touches the ice for too long?", "It will freeze.", ["It will hatch.", "It will roll away."], skill=LIS, listen=T17, reason="if the egg touches the ice for too long, it will freeze"),
       F("Listen again. How cold can it get? Down to minus ___ degrees.", "60|sixty", "the temperature, down to …", "down to –60 °C", sk=LIS, listen=T17),
       F("The female ___ (lay) the egg.", "lays", "a fact about she → -s", "The female lays the egg.", (("lay", "she → lays: add -s."), ("is laying", "This is a general fact: present simple.")), sk=PS),
       F("The male penguins ___ (huddle) together to keep warm.", "huddle", "they → no -s", "The males huddle together.", (("huddles", "The penguins = they: no -s."),), sk=PS),
       F("Penguins ___ (not / fly).", "do not fly", "they → don't + verb", "Penguins don't fly.", (("doesn't fly|does not fly", "Penguins = they → don't."), ("not fly", "Use don't + verb.")), sk=PS)]
P31 = [F("The chick ___ (stay) on its mother's feet.", "stays", "it → -s", "The chick stays …", (("stay", "The chick = it → stays."),), sk=PS),
       F("Where ___ the female go to find food?", "does", "Question with she → does", "Where does the female go?", (("do", "The female = she → does."),), sk=PS),
       F("Find the mistake. Type the whole sentence correctly: “The male protect the egg all winter.”", "The male protects the egg all winter", "he → -s", "The male protects …", sk=PS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Penguins doesn't eat in winter.”", "Penguins don't eat in winter|Penguins do not eat in winter", "they → don't", "Penguins don't eat in winter.", sk=PS, d="H"),
       F("Make a question with Do: penguins / eat / fish", "Do penguins eat fish", "Do + they + verb …?", "Do penguins eat fish?", (("Does penguins eat fish", "penguins = they → Do."),), sk=PS, d="H"),
       C("Complete the documentary commentary.", "The sun {0} (disappear) and the land {1} (go) dark. The penguins {2} (wait) for the chicks.", ["disappears", "goes", "wait"],
         "it / it → -s or -es; they → no -s.", "disappears / goes / wait", (("go", "the land = it → goes."),), sk=PS, d="H"),
       W("Write a short documentary commentary (3 sentences) about an animal you know. Use the present simple.",
         [("names the animal and where it lives", "\\blives?\\b|\\bin the\\b"), ("uses he/she/it + -s correctly", "\\b(it|she|he|the \\w+)\\s+\\w+s\\b"), ("says how it survives or what it eats", "eat|hunt|hide|survive|keep|find|catch")],
         "The camel lives in the desert. It stores fat in its hump. It drinks a lot of water when it finds an oasis.", words=18, sent=(3, 4), sk=WR, hint="it / he / she + verb-s; they + verb.")]

R1 = F("A herbivore is an animal ___ eats only plants.", "which|that", "animals and things → which / that", "an animal which (that) eats only plants", (("who", "who is for people. For animals use which or that."),), sk=REL, o="O2")
R2 = F("A zookeeper is a person ___ looks after animals.", "who|that", "people → who / that", "a person who looks after animals", (("which", "which is for animals and things. For people use who."),), sk=REL, o="O2")
R3 = F("The desert is a place ___ very little rain falls.", "where", "a place → ?", "a place where very little rain falls", (("which", "After a place + a full sentence (rain falls) use where."),), sk=REL, o="O2")
R4 = F("The hawk is the bird ___ eats the snake.", "which|that", "a bird → which / that", "the bird which (that) eats the snake", (("who", "A bird is an animal: which or that."),), sk=REL, o="O2")
R5 = F("A cub is a young lion ___ mother hunts at night. (possession)", "whose", "whose = belonging to it", "a young lion whose mother hunts", (("who's|who|who is", "who's = who is. For possession use whose."),), sk=REL, o="O2")
R6 = F("Find the mistake. Type the whole sentence correctly: “The grasshopper is an insect who eats leaves.”", "The grasshopper is an insect which eats leaves|The grasshopper is an insect that eats leaves", "insects → which / that", "… an insect which eats leaves.", sk=REL, o="O2", d="H")
R7 = F("Join with which: “The lizard eats the beetle. The lizard lives in the sand.”", "The lizard which lives in the sand eats the beetle|The lizard that lives in the sand eats the beetle", "Put the clause right after the lizard.", "The lizard which lives in the sand eats the beetle.", sk=REL, o="O2", d="H")
R8 = F("Producers are plants ___ make their own food.", "which|that", "plants → which / that", "plants which make their own food", sk=REL, o="O2")
R9 = F("The scientist ___ studies frogs works in the Biodome.", "who|that", "a person → who / that", "The scientist who studies frogs …", (("which", "A scientist is a person: who."),), sk=REL, o="O2")
R10 = F("Find the mistake. Type the whole sentence correctly: “This is the pond which the frogs lay their eggs.”", "This is the pond where the frogs lay their eggs", "a place + full sentence → where", "This is the pond where the frogs lay their eggs.", sk=REL, o="O2", d="H")
R11 = F("Join with which: “The fox has a white coat. The coat keeps it hidden.”", "The fox has a white coat which keeps it hidden|The fox has a white coat that keeps it hidden", "Replace the second 'the coat' with which.", "The fox has a white coat which keeps it hidden.", sk=REL, o="O2", d="H")
R12 = C("Complete the food chain text.", "Grass is a producer, {0} means it makes its own food. The rabbit is the animal {1} eats the grass. The fox is a hunter {2} home is under the ground.", ["which", "which|that", "whose"],
        "which for a thing or idea; which / that for an animal; whose for possession.", "which / which (that) / whose", sk=REL, o="O2", d="VH")
R13 = F("Re-check: Eagles are top predators ___ have no natural enemies.", "which|that", "animals → which / that", "top predators which have no enemies", sk=REL, o="O2")
R14 = W("Explain a food chain in three sentences. Use who, which or that, and where.",
        [("uses which or that for an animal or plant", "\\b(which|that)\\s+\\w+"), ("uses where for a place", "\\bwhere\\b"), ("explains who eats what", "\\beats?\\b|food|producer|consumer|predator")],
        "In the pond, the plants are producers which make their own food. Tadpoles are animals that eat the plants. The heron is a bird which eats tadpoles in the pond where they live.", words=24, sent=(3, 4), sk=WR, o="O2", hint="who for people, which / that for animals and things, where for places.")

L33 = [F("Listen to Track 23. Where does the sundew grow? In Australia and South ___.", "Africa", "two countries", "mainly in Australia and South Africa", sk=LIS, o="O3", listen=T23),
       F("Listen again. What is at the end of each tiny hair? A sticky ___ of liquid.", "drop", "a small amount of liquid", "a sticky drop of liquid", sk=LIS, o="O3", listen=T23),
       MC("Listen again. Why does the insect go onto the leaf?", "It is attracted by the sweet smell.", ["It wants to sleep.", "It is hiding from a bird."], o="O3", skill=LIS, listen=T23, reason="attracted to the sweet smell of the liquid"),
       F("Listen again. The leaf curls around the insect and ___ it.", "crushes", "a strong action word", "the leaf curls around the insect and crushes it", sk=LIS, o="O3", listen=T23),
       F("___ do carnivorous plants grow? (a place)", "Where", "a place → ?", "Where do they grow?", sk=WH, o="O3"),
       F("What animals ___ they eat?", "do", "Question word + do + they + verb", "What animals do they eat?", (("does", "they → do."),), sk=WH, o="O3"),
       F("Make the question for this answer: “Because the soil is low in nutrients.” ___ do they eat insects?", "Why", "a reason → ?", "Why do they eat insects?", sk=WH, o="O3")]

BANK = {"3.1": {"r": L31, "p": P31},
        "3.2": {"r": [R1, R2, R3, R4, R5, R6, R7], "p": [R8, R9, R10, R11, R12, R13, R14]},
        "3.3": {"r": L33}}

# ------------------------------------------------------------------ Unit Test
LA1 = [F("A food chain always starts with a ___.", "plant", "", "A food chain always starts with a plant."),
       F("The plant is called a ___ because it makes its own food.", "producer", "", "the plant is called a producer"),
       MC("What do herbivores eat?", "only plants", ["only meat", "plants and meat"], reason="primary consumers: creatures who only eat plants"),
       C("Complete. (2 marks)", "Animals that eat plants and meat are called {0}. Lions and sharks have no natural {1}.", ["omnivores", "enemies"], "", "omnivores / enemies")]
LB1 = [F("Where does the plant get its energy from? The ___.", "sun", "", "from the sun"),
       F("Type one herbivore from the talk.", "rabbit|rabbits|mouse|mice|insects|grasshopper|grasshoppers", "", "rabbits, mice and insects such as grasshoppers"),
       MC("Which animals are secondary consumers?", "frogs, lizards, spiders and small birds", ["lions and tigers", "rabbits and mice"], reason="small animals like frogs, lizards, spiders and smaller birds"),
       C("Complete. (2 marks)", "Secondary consumers are {0} whose main diet is meat. The top {1} are at the top of the food chain.", ["carnivores", "predators"], "", "carnivores / predators")]
LA2 = [F("How long have the male penguins gone without food? For ___ months.", "four|4", "", "They haven't eaten for four months!"),
       F("When daylight appears again, thousands of ___ hatch.", "chicks", "", "thousands of chicks hatch"),
       MC("Why do the babies gather together?", "for protection", ["to find food", "to play games"], reason="The babies gather together for protection."),
       C("Complete. (2 marks)", "When summer arrives, the ice {0}. Two-{1} of the chicks have survived.", ["melts", "thirds"], "", "melts / thirds")]
LB2 = [F("Where do the males go to find food? To the ___.", "sea|ocean", "", "the dangerous journey to the sea"),
       F("The babies are a ___ old when both parents feed them.", "month", "", "The babies are a month old now."),
       MC("What happens when summer arrives?", "The ice melts and the storms disappear.", ["It snows even more.", "The penguins lay their eggs."], reason="Summer arrives, the ice melts and the storms disappear."),
       C("Complete. (2 marks)", "The temperature is still minus {0} degrees. By summer, the chicks are almost fully {1}.", ["25|twenty-five", "grown"], "", "25 / grown")]

TXA = """The Night Gardener
In the dry hills of the Biodome there is a small owl which does all its work at night. The elf owl is only twelve centimetres tall, so it is smaller than most people's hands.
It does not build its own home. Instead, it moves into a hole which a woodpecker has made in a giant cactus. There, it is safe from snakes and from the hot afternoon sun.
When the sun goes down, the owl flies out to hunt. It catches moths, beetles and even scorpions, which it carefully holds by the tail. Scientists who study elf owls say that one bird can eat more than a hundred insects a week.
If something frightens it, the owl does something surprising: it stays completely still and pretends to be dead."""
TXB = """The Fish That Walks
Deep in the warm rivers of the Biodome lives a fish which can do something amazing: it can climb out of the water and walk.
The mudskipper uses its strong front fins like arms. It pulls itself across the mud to find food, such as tiny crabs and insects. Because it can keep water in its mouth, it breathes on land for hours.
Mudskippers which live together do not always get on. Males dig holes in the mud and then jump high in the air to show other males that the area belongs to them.
When the river rises, the mudskipper slips back into its hole, where the water keeps it cool and hidden until the next low tide."""
RA = [MC("Where does the elf owl live?", "in the dry hills of the Biodome", ["in a river", "in the snow"], reason="In the dry hills of the Biodome"),
      F("How tall is the elf owl? Type a number.", "12|twelve", "", "only twelve centimetres tall", sk="Reading"),
      F("Which bird makes the hole the owl lives in? A ___.", "woodpecker", "", "a hole which a woodpecker has made", sk="Reading"),
      MC("What is the hole safe from?", "snakes and the hot afternoon sun", ["rain and wind", "other owls"], reason="safe from snakes and from the hot afternoon sun"),
      F("How does the owl hold a scorpion? By the ___.", "tail", "", "holds by the tail", sk="Reading"),
      MC("How many insects can one owl eat in a week?", "more than a hundred", ["about ten", "fewer than fifty"], reason="more than a hundred insects a week"),
      C("Inference with evidence (2 marks): Is the owl careful with scorpions? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["yes", "/(carefully holds by the tail|which it carefully holds) || which it carefully holds by the tail"], "", "yes – “which it carefully holds by the tail”", sk="Reading"),
      C("Inference with evidence (2 marks): How does the owl protect itself when it is frightened? Type one word, then copy the words that show it.", "It {0}. The words that show it: “{1}”",
        ["/^\\s*(pretends|hides|freezes|stays)\\s*$/i || pretends", "/(stays completely still and pretends to be dead|pretends to be dead) || it stays completely still and pretends to be dead"], "", "pretends – “stays completely still and pretends to be dead”", sk="Reading")]
RB = [MC("Where does the mudskipper live?", "in the warm rivers of the Biodome", ["in the dry hills", "in the deep sea"], reason="in the warm rivers of the Biodome"),
      F("What does the mudskipper use like arms? Its front ___.", "fins", "", "strong front fins like arms", sk="Reading"),
      F("Type one food the mudskipper eats.", "crabs|tiny crabs|insects", "", "tiny crabs and insects", sk="Reading"),
      MC("How can it breathe on land for hours?", "It keeps water in its mouth.", ["It has lungs like a frog.", "It stays in the shade."], reason="it can keep water in its mouth"),
      F("Who digs holes in the mud? The ___.", "males", "", "Males dig holes in the mud", sk="Reading"),
      MC("Why do males jump high in the air?", "to show that the area belongs to them", ["to catch insects", "to dry their fins"], reason="to show other males that the area belongs to them"),
      C("Inference with evidence (2 marks): Do mudskippers always share their space happily? Type yes or no, then copy the words that show it.", "{0}. The words that show it: “{1}”",
        ["no", "/(do not always get on|the area belongs to them) || do not always get on"], "", "no – “do not always get on”", sk="Reading"),
      C("Inference with evidence (2 marks): Why is the hole important? Type one word, then copy the words that show it.", "It is {0}. The words that show it: “{1}”",
        ["/^\\s*(safe|cool|hidden|protection)\\s*$/i || safe", "/(keeps it cool and hidden) || the water keeps it cool and hidden"], "", "safe – “keeps it cool and hidden”", sk="Reading")]
GA = [F("A spider ___ (spin) a web to catch flies.", "spins", "", "it → -s", sk=PS),
      F("Frogs ___ (not / live) in the desert.", "do not live", "", "they → don't", sk=PS),
      F("___ a camel drink a lot of water?", "Does", "", "Does + it", sk=PS),
      F("Type the whole sentence correctly: “The bee make honey.”", "The bee makes honey", "", "it → -s", sk=PS),
      F("A vet is a person ___ helps sick animals.", "who|that", "", "who for people", sk=REL, o="O2"),
      F("This is the forest ___ the orangutans live.", "where", "", "where for places", sk=REL, o="O2"),
      F("A cactus is a plant ___ can live without much water.", "which|that", "", "which for plants", sk=REL, o="O2"),
      F("Type the whole sentence correctly: “The shark is a fish who has sharp teeth.”", "The shark is a fish which has sharp teeth|The shark is a fish that has sharp teeth", "", "which / that for animals", sk=REL, o="O2"),
      MC("Choose the right question for the answer “In Australia.”", "Where do koalas live?", ["What do koalas live?", "Where does koalas live?"], o="O3", reason="Where + do + they"),
      MC("Choose the collective noun: a ___ of fish", "school", ["herd", "flock"], o="O5", reason="a school of fish")]
GB = [F("An owl ___ (hunt) at night.", "hunts", "", "it → -s", sk=PS),
      F("Bats ___ (not / see) very well.", "do not see", "", "they → don't", sk=PS),
      F("What ___ a panda eat?", "does", "", "does + it", sk=PS),
      F("Type the whole sentence correctly: “The baby elephant drink milk.”", "The baby elephant drinks milk", "", "it → -s", sk=PS),
      F("A farmer is a person ___ grows food.", "who|that", "", "who for people", sk=REL, o="O2"),
      F("The cave is the place ___ the bats sleep.", "where", "", "where for places", sk=REL, o="O2"),
      F("The bee is an insect ___ makes honey.", "which|that", "", "which for animals", sk=REL, o="O2"),
      F("Type the whole sentence correctly: “I know a girl which has three cats.”", "I know a girl who has three cats|I know a girl that has three cats", "", "who for people", sk=REL, o="O2"),
      MC("Choose the right question for the answer “Because it is cold.”", "Why do the penguins huddle together?", ["Why the penguins huddle together?", "Why does the penguins huddle together?"], o="O3", reason="Why + do + they"),
      MC("Choose the collective noun: a ___ of birds", "flock", ["pod", "swarm"], o="O5", reason="a flock of birds")]


def WS():
    return [W("Q27 (2 marks). Write ONE sentence that explains what a predator is. Use which or that.",
              [("uses which or that after an animal noun", "\\b(animal|creature|bird|fish|insect)s?\\s+(which|that)\\b"), ("the meaning is right: it hunts / eats other animals", "hunt|eat|kill|catch")],
              "A predator is an animal which hunts and eats other animals.", words=6, sent=(1, 1), o="O2"),
            W("Q28 (2 marks). Write ONE question you would ask a scientist about an animal. Start with a question word.",
              [("starts with a question word", "^\\s*(what|where|why|when|how|who|which|whose)\\b"), ("uses do / does / did or be correctly after the question word", "^\\s*\\w+(\\s+\\w+)?\\s+(do|does|did|is|are|was|were|can|will)\\b")],
              "How do sea turtles find the beach where they were born?", words=5, sent=(1, 1), o="O3"),
            W("Q29 (6 marks). Write a fact file about an animal and its habitat (70–90 words). Give it a title. Use the present simple and at least one relative clause (who / which / that / where).",
              [("Content: says where the animal lives", "\\blives?\\b|habitat|\\bin the\\b"), ("Content: says what it eats and how it survives", "eat|food|hunt|survive|hide|protect"),
               ("Organisation: title and facts grouped clearly", "\\n|title|^\\s*[A-Z][^.!?\\n]{2,40}\\n"), ("Organisation: links facts with and / but / because / so", "\\b(because|so|but|also)\\b"),
               ("Language: present simple with -s for it / he / she", "\\b(it|the \\w+)\\s+\\w+s\\b"), ("Language: a relative clause", "\\b(which|who|that|where|whose)\\s+\\w+")],
              "The Polar Bear\nThe polar bear is a large bear which lives in the Arctic. It has thick white fur that keeps it warm and hides it in the snow. It eats seals, which it catches at holes in the ice. Polar bears swim very well and can travel long distances. In summer the ice melts, so they sometimes go hungry. Scientists who study them say that pollution and warmer winters are their biggest dangers.",
              words=60, sent=(5, 10), o="O6")]


TESTS = {3: (paper((T19, LA1), (T18, LA2), TXA, RA, GA, WS()), paper((T19, LB1), (T18, LB2), TXB, RB, GB, WS()))}
