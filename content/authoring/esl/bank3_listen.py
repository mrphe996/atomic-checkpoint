# -*- coding: utf-8 -*-
"""Camday ESL Stage 3: listening for Units 3–9 (the book's recordings for these units are not available).
Camday original texts, read by Hop, the Stage 3 guide (web/media/practice/s23/listen-uNN-x.mp3).
Each track: (title, set-up line, pictures, text, 4 practice questions, 4 Unit Test questions); a question is (prompt, accepted a|b, why)."""

L = {
3: {"A": ("Hop's desert trip", "Hop tells you about a trip to the desert.", [("@desert", "desert"), ("@lizard", "lizard")],
          "Last summer I went to the desert with my uncle. It was very hot in the day, about forty degrees! We rode in a jeep for three hours. "
          "In the afternoon we stopped at a well and drank cold water. Then I saw a green lizard on a rock. It was faster than me! "
          "At night it was cold, so we slept in a tent under a thousand stars.",
          [("Who did Hop go to the desert with? His ___.", "uncle", "with my uncle"),
           ("How hot was it in the day? About ___ degrees.", "forty|40", "about forty degrees"),
           ("Where did they drink cold water? At a ___.", "well|a well", "we stopped at a well"),
           ("What colour was the lizard?", "green", "a green lizard on a rock")],
          [("When did Hop go to the desert? Last ___.", "summer", "Last summer"),
           ("How long did they ride in the jeep? Three ___.", "hours", "three hours"),
           ("The lizard was ___ than Hop. Type one word.", "faster", "It was faster than me"),
           ("Where did they sleep at night? In a ___.", "tent|a tent", "we slept in a tent")]),
    "B": ("The desert fox", "Listen to a short talk about an animal.", [("@fox", "fox"), ("@night", "night")],
          "The desert fox is the smallest fox in the world. It is smaller than a cat, but its ears are very big. "
          "Why does it have big ears? Because they help it stay cool. They also help it hear small animals under the sand. "
          "The fox sleeps in the day and hunts at night. It eats insects, mice and some fruit. It does not need to drink much water.",
          [("The desert fox is smaller than a ___.", "cat|a cat", "It is smaller than a cat"),
           ("What part of the fox is very big? Its ___.", "ears", "its ears are very big"),
           ("When does the fox hunt? At ___.", "night", "hunts at night"),
           ("Does the fox need to drink much water? Type yes or no.", "no", "It does not need to drink much water")],
          [("The desert fox is the ___ fox in the world. Type one word.", "smallest", "the smallest fox in the world"),
           ("Big ears help the fox stay ___.", "cool", "they help it stay cool"),
           ("When does the fox sleep? In the ___.", "day", "sleeps in the day"),
           ("Name one thing the fox eats. Type one word.", "insects|mice|fruit|insect|mouse", "insects, mice and some fruit")])},
4: {"A": ("Can you find it?", "Hop talks about a picture puzzle.", [("@frog", "frog"), ("@leaf", "leaf")],
          "Look at this picture. Can you find the frog? It is green, and it is sitting on a green leaf, so it is very hard to see. "
          "There is a butterfly too. Its wings look like two brown leaves. I always look at pictures like this twice. "
          "My sister never finds the butterfly, but she usually finds the frog first!",
          [("What colour is the frog?", "green", "It is green"),
           ("Where is the frog sitting? On a ___.", "leaf|a leaf|green leaf", "sitting on a green leaf"),
           ("The butterfly's wings look like two brown ___.", "leaves", "two brown leaves"),
           ("How many times does Hop look at pictures like this?", "twice|two|2|two times", "I always look ... twice")],
          [("What animal is hard to see on the leaf? Type one word.", "frog|the frog", "Can you find the frog?"),
           ("What colour are the butterfly's wings?", "brown", "two brown leaves"),
           ("Hop's sister ___ finds the butterfly. Type one word.", "never", "My sister never finds the butterfly"),
           ("What does Hop's sister usually find first? The ___.", "frog", "she usually finds the frog first")]),
    "B": ("Float or sink", "Listen to Hop's experiment.", [("@float", "float"), ("@egg", "egg")],
          "Today I did an experiment. I filled a big bowl with water. First, I put in a stone. It sank to the bottom. "
          "Next, I put in a cork. It floated. Then I put in an egg. It sank too! Why? Because the egg is heavier than the water. "
          "Finally, I put salt in the water, and the egg floated. Salt water is heavier than fresh water.",
          [("What did Hop fill with water? A big ___.", "bowl", "a big bowl with water"),
           ("What did Hop put in first?", "stone|a stone", "First, I put in a stone"),
           ("Did the cork float or sink?", "float|floated|it floated", "It floated"),
           ("What did Hop put in the water at the end?", "salt", "I put salt in the water")],
          [("What happened to the stone? It ___ to the bottom.", "sank", "It sank to the bottom"),
           ("What did Hop put in third? An ___.", "egg", "Then I put in an egg"),
           ("The egg sank because it is ___ than the water.", "heavier", "the egg is heavier than the water"),
           ("In salt water, the egg ___. Type one word.", "floated|floats", "the egg floated")])},
5: {"A": ("A smart lunch box", "Hop tells you about an invention.", [("@invention", "invention"), ("@battery", "battery")],
          "My friend Mia invented a smart lunch box. It has a small light and a speaker. When it is lunchtime, the light turns on and it says, 'Time to eat!' "
          "Mia made it because she always forgot her lunch. She used an old box, a battery and some wires. "
          "I think it is a great invention. Her teacher agrees with me.",
          [("Who invented the lunch box? Type the name.", "Mia", "My friend Mia invented"),
           ("What does the box say? Time to ___!", "eat", "Time to eat!"),
           ("Why did Mia make it? She always forgot her ___.", "lunch", "she always forgot her lunch"),
           ("Who agrees with Hop? Mia's ___.", "teacher", "Her teacher agrees with me")],
          [("What two things does the lunch box have? A small light and a ___.", "speaker", "a small light and a speaker"),
           ("When does the light turn on? At ___.", "lunchtime|lunch time|lunch", "When it is lunchtime"),
           ("What did Mia use? An old box, a ___ and some wires.", "battery", "an old box, a battery and some wires"),
           ("Hop thinks it is a great ___.", "invention", "a great invention")]),
    "B": ("Plastic at the beach", "Listen to Hop's report.", [("@plastic", "plastic"), ("@turtle", "turtle")],
          "On Saturday my class cleaned the beach. We found a lot of plastic: bottles, bags and straws. "
          "We found more than two hundred bottles! Some bags were in the water, and a turtle was swimming near them. "
          "Turtles think plastic bags are jellyfish. Now our class uses metal water bottles, and we recycle every week.",
          [("When did the class clean the beach? On ___.", "Saturday", "On Saturday"),
           ("How many bottles did they find? More than two ___.", "hundred", "more than two hundred bottles"),
           ("What animal was swimming near the bags?", "turtle|a turtle", "a turtle was swimming near them"),
           ("What does the class do every week?", "recycle|they recycle", "we recycle every week")],
          [("Name one plastic thing they found. Type one word.", "bottles|bags|straws|bottle|bag|straw", "bottles, bags and straws"),
           ("Where were some bags? In the ___.", "water", "Some bags were in the water"),
           ("Turtles think plastic bags are ___.", "jellyfish", "Turtles think plastic bags are jellyfish"),
           ("What kind of water bottles does the class use now? ___ bottles.", "metal", "metal water bottles")])},
6: {"A": ("At the dinosaur museum", "Hop visits a museum.", [("@museum", "museum"), ("@dinosaur", "dinosaur")],
          "Yesterday I went to the dinosaur museum with my class. The biggest skeleton was as long as two buses! "
          "This dinosaur lived about one hundred million years ago. It was a herbivore, so it ate plants. "
          "It couldn't run fast, but it could walk a long way. In the shop I bought a small dinosaur egg made of soap.",
          [("Who did Hop go to the museum with? His ___.", "class", "with my class"),
           ("How long was the biggest skeleton? As long as two ___.", "buses", "as long as two buses"),
           ("What did this dinosaur eat?", "plants", "it ate plants"),
           ("What was the egg made of?", "soap", "a small dinosaur egg made of soap")],
          [("When did Hop go to the museum?", "yesterday", "Yesterday"),
           ("When did this dinosaur live? About one hundred ___ years ago.", "million", "one hundred million years ago"),
           ("The dinosaur couldn't ___ fast. Type one word.", "run", "It couldn't run fast"),
           ("Where did Hop buy the egg? In the ___.", "shop", "In the shop I bought")]),
    "B": ("The fossil hunter", "Listen to a story about a girl and a fossil.", [("@fossil", "fossil"), ("@bones", "bones")],
          "Long ago, a girl called Mary lived by the sea. Every day she walked on the beach and looked for fossils. "
          "One day, when she was twelve, she found a very long skeleton in the rocks. It was a sea reptile! "
          "It took many months to dig it out. Today, people still visit her town to look for fossils.",
          [("Where did Mary live? By the ___.", "sea", "lived by the sea"),
           ("What did Mary look for on the beach?", "fossils|fossil", "looked for fossils"),
           ("How old was Mary when she found the skeleton?", "twelve|12", "when she was twelve"),
           ("What kind of animal was it? A sea ___.", "reptile", "It was a sea reptile")],
          [("What was the girl's name?", "Mary", "a girl called Mary"),
           ("How often did Mary walk on the beach? Every ___.", "day", "Every day"),
           ("Where did she find the skeleton? In the ___.", "rocks", "in the rocks"),
           ("How long did it take to dig it out? Many ___.", "months", "many months")])},
7: {"A": ("A secret message", "Hop has a secret message for you.", [("@envelope", "envelope"), ("@key", "key")],
          "Have you ever written a secret message? Here is one for you. In my code, A is one, B is two and C is three. "
          "My message is: eight, nine. That means H I. Hi! Now try this one: two, five, five. "
          "First, write the alphabet. Then find each letter. Finally, give your message to a friend in an envelope.",
          [("In Hop's code, what number is A?", "one|1", "A is one"),
           ("What does eight, nine mean? Type the word.", "hi", "That means H I. Hi!"),
           ("What is the first step? Write the ___.", "alphabet|the alphabet", "First, write the alphabet"),
           ("What do you put your message in? An ___.", "envelope", "in an envelope")],
          [("In Hop's code, what number is C?", "three|3", "C is three"),
           ("What does two, five, five spell? Type the word.", "bee", "B E E: bee"),
           ("What do you do after you write the alphabet? Find each ___.", "letter", "Then find each letter"),
           ("Who do you give your message to? A ___.", "friend", "give your message to a friend")]),
    "B": ("The treasure hunt", "Listen to the instructions for a treasure hunt.", [("@map", "map"), ("@treasure", "treasure")],
          "Welcome to the treasure hunt! First, take the map from the blue box. Next, walk to the big tree and look for three small red stars. "
          "Under the third star there is a key. Then take the key to the library. The treasure box is behind the door. "
          "Please share the treasure with your team. Have fun!",
          [("Where is the map? In the blue ___.", "box", "the map from the blue box"),
           ("Where do you walk next? To the big ___.", "tree", "walk to the big tree"),
           ("What is under the third star?", "key|a key", "there is a key"),
           ("Who do you share the treasure with? Your ___.", "team", "share the treasure with your team")],
          [("What colour is the box with the map?", "blue", "the blue box"),
           ("How many stars do you look for?", "three|3", "three small red stars"),
           ("Where do you take the key? To the ___.", "library", "take the key to the library"),
           ("Where is the treasure box? Behind the ___.", "door", "behind the door")])},
8: {"A": ("Hop's healthy day", "Hop talks about his day.", [("@healthy", "healthy"), ("@carrot", "carrot")],
          "I always wake up at seven o'clock. Before breakfast, I drink a glass of water. For breakfast I eat bread and a banana. "
          "At school I play football at break. After school I eat a carrot, not sweets. "
          "I brush my teeth after dinner, and I go to bed at eight. Tomorrow I'll walk to school with my friend.",
          [("What time does Hop wake up? At ___ o'clock.", "seven|7", "at seven o'clock"),
           ("What does Hop eat for breakfast? Bread and a ___.", "banana", "bread and a banana"),
           ("What does Hop play at break?", "football", "I play football at break"),
           ("When does Hop brush his teeth? After ___.", "dinner", "after dinner")],
          [("What does Hop drink before breakfast? A glass of ___.", "water", "a glass of water"),
           ("What does Hop eat after school? A ___.", "carrot", "I eat a carrot"),
           ("What time does Hop go to bed? At ___.", "eight|8", "I go to bed at eight"),
           ("What will Hop do tomorrow? He'll ___ to school.", "walk", "Tomorrow I'll walk to school")]),
    "B": ("Your amazing senses", "Listen to a short talk about the senses.", [("@senses", "senses"), ("@brain", "brain")],
          "You have five senses: sight, hearing, smell, taste and touch. Your eyes, ears, nose, tongue and skin send messages to your brain. "
          "Your brain is inside your head, and it works all the time. "
          "Did you know that your nose helps you taste? When you have a cold, food tastes of nothing. So look after your body!",
          [("How many senses do you have?", "five|5", "You have five senses"),
           ("Where do your eyes and ears send messages? To your ___.", "brain", "send messages to your brain"),
           ("Where is your brain? Inside your ___.", "head", "inside your head"),
           ("Which part of your body helps you taste? Your ___.", "nose", "your nose helps you taste")],
          [("Name one of the five senses. Type one word.", "sight|hearing|smell|taste|touch", "sight, hearing, smell, taste and touch"),
           ("You feel things with your ___.", "skin", "Your eyes, ears, nose, tongue and skin"),
           ("When does your brain work? All the ___.", "time", "it works all the time"),
           ("When you have a cold, food tastes of ___.", "nothing", "food tastes of nothing")])},
9: {"A": ("Robo the helper", "Hop talks about a robot.", [("@robot", "robot"), ("@battery", "battery")],
          "My school has a new robot called Robo. It is shorter than me and it has a screen for a face. "
          "Robo can carry books and clean the floor. It can't climb the stairs. Its battery lasts for six hours. "
          "Will robots teach us one day? I don't think so. But I hope they will help us more.",
          [("What is the robot's name?", "Robo", "a new robot called Robo"),
           ("What does Robo have for a face? A ___.", "screen", "a screen for a face"),
           ("What can't Robo do? It can't climb the ___.", "stairs", "It can't climb the stairs"),
           ("How long does the battery last? Six ___.", "hours", "lasts for six hours")],
          [("Robo is ___ than Hop. Type one word.", "shorter", "It is shorter than me"),
           ("What can Robo carry?", "books", "Robo can carry books"),
           ("What can Robo clean? The ___.", "floor", "clean the floor"),
           ("Does Hop think robots will teach us? Type yes or no.", "no", "I don't think so")]),
    "B": ("A space robot", "Listen to a story about a robot in space.", [("@rocket", "rocket"), ("@astronaut", "astronaut")],
          "Zip is a small robot on a rocket. It is the smallest robot, but it is the most helpful. "
          "One day the rocket door would not open. The astronauts couldn't fix it. First, Zip climbed through a tiny window. "
          "Then it found the broken wire. Finally, it fixed the door. Everyone said, 'Thank you, Zip!'",
          [("Where does Zip live? On a ___.", "rocket", "a small robot on a rocket"),
           ("What would not open? The rocket ___.", "door", "the rocket door would not open"),
           ("How did Zip get in? Through a tiny ___.", "window", "climbed through a tiny window"),
           ("What did everyone say? Thank you, ___!", "Zip", "Thank you, Zip!")],
          [("Zip is the ___ robot. Type one word: smallest or biggest.", "smallest", "It is the smallest robot"),
           ("Zip is the most ___ robot. Type one word.", "helpful", "the most helpful"),
           ("What did Zip find? The broken ___.", "wire", "found the broken wire"),
           ("Who couldn't fix the door? The ___.", "astronauts", "The astronauts couldn't fix it")])},
}
