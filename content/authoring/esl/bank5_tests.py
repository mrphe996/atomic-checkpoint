# -*- coding: utf-8 -*-
"""Camday ESL Stage 5: the reading texts and writing tasks of the Unit Tests (papers A and B). Every text is a Camday original.
("mc", question, right, wrong1, wrong2) is a choice item; ("ty", question, accepted answers a|b, why) is a typed item.
W: two writing tasks (4 marks, 8 marks): (task, [(point, regex)], model)."""

CAPS = ("uses capital letters and full stops", "[A-Z][^.!?]*[.!?]")
JOIN = ("joins ideas with and, but, because or so", "\\b(and|but|because|so)\\b")

R = {
1: {"A": ("""My cousin Thu
My cousin Thu is twelve, and she lives in a small town by the sea. People say that we look like sisters, but we are very different.
Thu is sociable and funny. She talks to everyone, and she is good at telling jokes. I am quite shy, and I prefer listening.
Every morning Thu gets up at five and swims in the sea before school. She is interested in sharks, and she knows the names of forty kinds.
I am proud of my cousin. She is as brave as a lion, and she inspires me to try new things.""",
        [("mc", "Where does Thu live?", "in a small town by the sea", "in a big city", "on a farm in the hills"),
         ("ty", "How old is Thu? Type a number.", "twelve|12", "My cousin Thu is twelve."),
         ("mc", "What is Thu good at?", "telling jokes", "listening", "drawing sharks"),
         ("ty", "What does Thu do every morning before school? She ___ in the sea. Type one word.", "swims", "She swims in the sea before school."),
         ("ty", "Which animals is Thu interested in? Type one word.", "sharks", "She is interested in sharks."),
         ("mc", "How does the writer feel about Thu?", "proud", "worried", "bored")]),
    "B": ("""The bus driver
Every school day at seven o'clock, a yellow bus stops outside my house. The driver is Mr Chen, and all the children admire him.
Mr Chen is patient and kind. He knows every child's name, and he always waits if somebody is late.
Last winter, the road was covered in ice, and the bus couldn't climb the hill. Mr Chen was determined. He walked with each small child to the school gate, six times up and six times down.
'I am responsible for these children,' he says. 'They are like my own family.'""",
        [("mc", "What time does the bus stop outside the house?", "at seven o'clock", "at six o'clock", "at eight o'clock"),
         ("ty", "What is the driver's name? Mr ___. Type the name.", "Chen", "The driver is Mr Chen."),
         ("mc", "What does Mr Chen do if somebody is late?", "He waits.", "He drives away.", "He phones the school."),
         ("ty", "What was the road covered in last winter? Type one word.", "ice", "The road was covered in ice."),
         ("ty", "How many times did he walk up the hill? Type a number.", "six|6", "Six times up and six times down."),
         ("mc", "What does Mr Chen say the children are like?", "his own family", "his best friends", "his teachers")]),
    "W": [("Write ONE sentence about a friend. Use good at, interested in or proud of.", [("uses an adjective + preposition", "\\b(good at|interested in|proud of|kind to|worried about|keen on)\\b")], "My friend Nam is good at drawing animals."),
          ("Describe a person you admire. Say what they are like, what they do and why you admire them. Write 5 to 7 sentences.",
           [("names the person", "\\b(my|our|[A-Z][a-z]+)\\b"), ("uses personality adjectives", "\\b(kind|brave|patient|generous|honest|hardworking|funny|determined|clever|sociable)\\b"),
            ("uses the present simple for routines (helps, works, gets up, …)", "\\b[a-z]+s\\b"), ("gives a reason with because", "\\bbecause\\b"), CAPS],
           "I admire my grandfather. He is patient and very generous. He gets up at five every morning and works in his garden. He gives vegetables to all the neighbours. He is good at fixing bikes, too. I admire him because he always helps other people. I want to be as kind as he is.")]},
2: {"A": ("""A healthy week
Last month our class did a health project. For one week, everyone wrote down what they ate and how long they slept.
The results were surprising. Most pupils ate fewer vegetables than they thought, and nobody drank enough water. Only three children slept for ten hours every night.
Our teacher gave us some advice. 'You should take a bottle of water to school,' she said. 'And you mustn't look at screens in bed.'
I tried it. If I go to bed at nine, I feel better in the morning. Now I eat less sugar, too.""",
        [("mc", "How long did the project last?", "one week", "one month", "one day"),
         ("ty", "Nobody drank enough ___. Type one word.", "water", "Nobody drank enough water."),
         ("mc", "How many children slept for ten hours every night?", "three", "ten", "nobody"),
         ("ty", "What should the pupils take to school? A bottle of ___. Type one word.", "water", "You should take a bottle of water to school."),
         ("mc", "What mustn't they do in bed?", "look at screens", "read books", "drink water"),
         ("ty", "What does the writer eat less of now? Type one word.", "sugar", "Now I eat less sugar, too.")]),
    "B": ("""Grandma's cold cure
When someone in my family has a cold, Grandma makes her special ginger tea. Everyone says it works better than medicine.
First, she cuts a piece of ginger into thin slices. Then she boils the ginger in a pot of water for ten minutes. She adds a spoon of honey and a slice of lemon.
'You must drink it while it is hot,' she says. 'And you should go to bed early.'
Does it really kill the germs? Our doctor says it doesn't, but it helps a sore throat. If you rest and drink something warm, you will recover faster.""",
        [("mc", "What does Grandma make when someone has a cold?", "ginger tea", "chicken soup", "orange juice"),
         ("ty", "How long does she boil the ginger? ___ minutes. Type a number.", "ten|10", "She boils the ginger for ten minutes."),
         ("mc", "What does she add to the tea?", "honey and lemon", "sugar and milk", "salt and pepper"),
         ("ty", "You must drink it while it is ___. Type one word.", "hot", "You must drink it while it is hot."),
         ("mc", "What does the doctor say?", "It helps a sore throat.", "It kills all the germs.", "It is dangerous."),
         ("ty", "If you rest, you will ___ faster. Type one word.", "recover", "You will recover faster.")]),
    "W": [("Write ONE piece of health advice. Use should, shouldn't, must or mustn't.", [("uses should / must + verb", "\\b(should|shouldn't|must|mustn't)\\s+[a-z]+")], "You should drink six glasses of water every day."),
          ("Write a short blog post about how to stay healthy. Give three tips and say what will happen. Write 5 to 7 sentences.",
           [("gives advice with should, shouldn't or must", "\\b(should|shouldn't|must|mustn't)\\b"), ("uses if and will", "\\b[Ii]f\\b.*\\b(will|won't|'ll)\\b|\\b(will|won't|'ll)\\b.*\\bif\\b"),
            ("talks about food, sleep or exercise", "\\b(eat|food|fruit|vegetables|sleep|bed|exercise|sport|water|walk)\\b"), ("speaks to the reader (you, your)", "\\b(you|your)\\b"), CAPS],
           "Hello, readers! Here are my three tips for a healthy life. First, you should eat fruit and vegetables every day. Second, you shouldn't drink too much juice, because it has a lot of sugar. Third, you must sleep for about ten hours. If you sleep well, you will have more energy at school. Try my tips for one week!")]},
3: {"A": ("""Two homes
During the week, Paolo lives with his mother in a flat in the city centre. At the weekend, he stays with his father in a village in the hills.
The city is noisier and more crowded than the village, but it is more exciting, too. There is a cinema next to Paolo's flat, and the best pizza shop in town is on the corner.
The village is the quietest place Paolo knows. There are only twenty houses. Behind his father's house, there is a river where they go fishing.
Which home is better? 'I can't choose,' says Paolo. 'I need both: the lights of the city and the stars of the village.'""",
        [("mc", "Where does Paolo live during the week?", "in a flat in the city centre", "in a village in the hills", "on a boat"),
         ("ty", "What is next to Paolo's flat? A ___. Type one word.", "cinema", "There is a cinema next to Paolo's flat."),
         ("mc", "What is the village like?", "the quietest place Paolo knows", "noisy and crowded", "bigger than the city"),
         ("ty", "How many houses are there in the village? Type a number.", "twenty|20", "There are only twenty houses."),
         ("ty", "What is behind his father's house? A ___. Type one word.", "river", "Behind his father's house, there is a river."),
         ("mc", "Which home does Paolo choose?", "He can't choose.", "the city", "the village")]),
    "B": ("""The old station
A hundred years ago, the station in our town was the busiest place for miles. Steam trains arrived every hour, and farmers brought their fruit to send to the city.
Then, in 1970, the railway closed. The station stood empty for forty years. The windows were broken, and trees grew on the platform.
Five years ago, some neighbours had an idea. They cleaned the building and painted the walls. An artist painted a mural of a steam train on the side.
Today the old station is a library and a café. People don't wait for trains there any more, but it is busy again.""",
        [("mc", "What was the station like a hundred years ago?", "very busy", "empty", "a library"),
         ("ty", "What did farmers bring to the station? Their ___. Type one word.", "fruit", "Farmers brought their fruit to send to the city."),
         ("ty", "When did the railway close? Type the year.", "1970", "In 1970, the railway closed."),
         ("mc", "How long did the station stand empty?", "for forty years", "for five years", "for a hundred years"),
         ("ty", "What did an artist paint on the side? A ___. Type one word.", "mural|train", "An artist painted a mural of a steam train."),
         ("mc", "What is the old station today?", "a library and a café", "a train museum", "a school")]),
    "W": [("Compare two places in ONE sentence. Use a comparative with than.", [("a comparative with than", "\\b([a-z]+er|more\\s+[a-z]+|better|worse)\\s+than\\b")], "My village is quieter than the city."),
          ("Describe your town or village, in the past and now. Write 5 to 7 sentences.",
           [("uses there is or there are", "\\b[Tt]here (is|are|was|were)\\b"), ("uses the past simple to say how it was", "\\b(was|were|had|lived|walked|worked|built|didn't)\\b"),
            ("uses a comparative or superlative", "\\b([a-z]+(er|est)|more|most|better|best)\\b"), ("says where something is", "\\b(next to|behind|between|near|in the middle of|opposite|on top of)\\b"), CAPS],
           "My town is called Green Hill. Fifty years ago it was a small village, and people walked everywhere. There was only one shop. Now it is bigger and busier. There is a new market next to the river, and there are three schools. The oldest building is the temple. I think my town is the friendliest place in the country.")]},
4: {"A": ("""The night of the lanterns
On the fifteenth day of the eighth month, my family celebrates the Moon Festival. It is in autumn, when the moon is the biggest and brightest of the year.
In the afternoon, Mum makes round cakes which are filled with sweet beans. My job is to decorate my lantern. This year it is shaped like a rabbit.
At seven o'clock, all the children in our street meet at the corner. We walk in a long parade with our lanterns, and the smallest children go first.
Afterwards, we sit on the roof, eat cake and look at the moon. Grandpa tells the story of the rabbit who lives there. It is the same story every year, but nobody is bored.""",
        [("mc", "When is the Moon Festival?", "in autumn", "in spring", "in winter"),
         ("ty", "What are the round cakes filled with? Sweet ___. Type one word.", "beans", "Round cakes which are filled with sweet beans."),
         ("ty", "What shape is the writer's lantern this year? A ___. Type one word.", "rabbit", "It is shaped like a rabbit."),
         ("mc", "What time do the children meet?", "at seven o'clock", "at five o'clock", "at midnight"),
         ("mc", "Who goes first in the parade?", "the smallest children", "the oldest children", "the grandparents"),
         ("ty", "Where do they sit afterwards? On the ___. Type one word.", "roof", "We sit on the roof.")]),
    "B": ("""A surprise for Mrs Kim
Mrs Kim is the teacher who started our school library twenty-five years ago. Next Friday is her last day, and we are planning a surprise.
Everything is arranged. Class 5A is decorating the hall on Thursday evening. The parents are bringing food, and the school band is playing her favourite song.
A big book is being made for her. Every pupil is writing one page about a story that Mrs Kim read to them.
The party starts at two o'clock. Mrs Kim thinks she is coming to a meeting. I am so excited that I can't sleep. I hope nobody tells her!""",
        [("mc", "What did Mrs Kim start twenty-five years ago?", "the school library", "the school band", "the school garden"),
         ("ty", "When is her last day? Next ___. Type the day.", "Friday", "Next Friday is her last day."),
         ("mc", "Who is decorating the hall?", "Class 5A", "the parents", "the school band"),
         ("ty", "What are the parents bringing? Type one word.", "food", "The parents are bringing food."),
         ("ty", "What time does the party start? Type the time.", "two|2|two o'clock|2 o'clock|2:00", "The party starts at two o'clock."),
         ("mc", "What does Mrs Kim think she is coming to?", "a meeting", "a party", "a concert")]),
    "W": [("Write ONE sentence about a plan you have for the weekend. Use the present continuous.", [("uses am / is / are + -ing", "\\b(am|is|are|'m|'s|'re)\\s+(not\\s+)?[a-z]+ing\\b")], "I am visiting my grandparents on Saturday."),
          ("Describe a festival or celebration in your country. Say when it is, what people do and what food is eaten. Write 5 to 7 sentences.",
           [("says when it is with in, on or at", "\\b(in|on|at)\\s+(the\\s+)?(spring|summer|autumn|winter|January|February|March|April|May|June|July|August|September|October|November|December|night|midnight|\\d)"),
            ("says what people do", "\\b(wear|visit|give|sing|dance|decorate|carry|watch|play|clean|meet)\\b"), ("uses the passive for food or traditions (is made, are eaten, …)", "\\b(is|are) (made|eaten|cooked|given|decorated|served|wrapped|called)\\b"),
            ("uses who, which or where", "\\b(who|which|where)\\b"), CAPS],
           "My favourite festival is the lunar new year. It is in January or February. Before the festival, houses are cleaned and decorated with flowers. People visit their grandparents and wear new clothes. A special square cake is made from sticky rice. Children are given red envelopes, which have money inside. It is the happiest time of the year.")]},
5: {"A": ("""Why do we forget?
Have you ever walked into a room and forgotten why you went there? Don't worry. It happens to everyone, and scientists know why.
Your brain collects thousands of pieces of information every day. If it kept all of them, it would be full of useless facts. So it throws most of them away.
When you concentrate on something, your brain marks it as important. If you repeat it, the memory becomes stronger.
That is why you remember your best friend's birthday but not what you ate last Tuesday. Forgetting is not a mistake. It is your brain cleaning its desk.""",
        [("mc", "What does the text say about forgetting?", "It happens to everyone.", "It only happens to old people.", "It is dangerous."),
         ("ty", "How many pieces of information does your brain collect every day? ___ of pieces. Type one word.", "thousands", "Thousands of pieces of information every day."),
         ("mc", "What does the brain do with most information?", "It throws it away.", "It keeps it for ever.", "It sends it to your hands."),
         ("ty", "If you ___ something, the memory becomes stronger. Type one word.", "repeat", "If you repeat it, the memory becomes stronger."),
         ("mc", "Which of these do you remember, according to the text?", "your best friend's birthday", "last Tuesday's lunch", "every phone number"),
         ("ty", "Forgetting is your brain cleaning its ___. Type one word.", "desk", "It is your brain cleaning its desk.")]),
    "B": ("""Left hand, right hand
Our class did an experiment last week. We wanted to find out if people can learn to write with their other hand.
Twenty pupils took part. On Monday, everyone wrote their name with their 'wrong' hand, and we measured the time. The average was nineteen seconds, and the writing was terrible!
Then we practised for five minutes every day. On Friday, we tested everyone again. The average was eleven seconds, and most of the names were easy to read.
Our conclusion is that the brain learns quickly when you practise. Our teacher couldn't do it at all on Monday, but on Friday she was able to write a whole sentence.""",
        [("mc", "What did the class want to find out?", "if people can learn to write with their other hand", "who writes fastest", "if pens are better than pencils"),
         ("ty", "How many pupils took part? Type a number.", "twenty|20", "Twenty pupils took part."),
         ("ty", "What was the average time on Monday? ___ seconds. Type a number.", "nineteen|19", "The average was nineteen seconds."),
         ("mc", "How long did they practise every day?", "for five minutes", "for an hour", "for nineteen seconds"),
         ("ty", "What was the average time on Friday? ___ seconds. Type a number.", "eleven|11", "The average was eleven seconds."),
         ("mc", "What could the teacher do on Friday?", "write a whole sentence", "write with both hands at once", "nothing at all")]),
    "W": [("Write ONE sentence about something that is always true. Use If or When.", [("uses if or when with the present simple", "\\b(If|When|if|when)\\b[^.]*,?[^.]*\\b[a-z]+s?\\b")], "If you don't sleep enough, you feel tired."),
          ("Write a short report about a class experiment. Use the headings Aim, Method, Results and Conclusion. Write 5 to 8 sentences.",
           [("has the four headings", "\\b(Aim|Method|Results?|Conclusion)\\b"), ("uses the past simple to say what you did", "\\b(tested|asked|gave|showed|counted|wrote|measured|practised|looked|remembered)\\b"),
            ("gives a number", "\\b(\\d+|one|two|three|four|five|six|seven|eight|nine|ten|twenty|average|half|most)\\b"), ("says what the results show", "\\b(show|shows|means?|found)\\b"), CAPS],
           "Aim: We wanted to find out if pupils remember more in the morning or in the afternoon. Method: We tested twelve pupils. We showed them ten pictures at nine o'clock and ten new pictures at three o'clock. Results: In the morning the average was eight pictures. In the afternoon the average was six. Conclusion: The results show that our memory works better in the morning.")]},
6: {"A": ("""The missing trophy
On Friday morning, the school football trophy was missing from the glass cupboard. The head teacher was angry, so she asked Detective Kim to help.
First, Kim looked at the cupboard. It wasn't broken, but the key was in the lock. Then she noticed silver polish on the caretaker's hands.
'Did you take it, Mr Lee?' she asked. 'Yes,' he said, 'but I didn't steal it. I was cleaning it for the match tomorrow.'
The trophy was found in the caretaker's room, and it was shining like a star. The head teacher laughed. Although it wasn't a real crime, Kim was proud of her work.""",
        [("mc", "What was missing?", "the football trophy", "the head teacher's keys", "a glass cupboard"),
         ("ty", "On which day was it missing? Type the day.", "Friday", "On Friday morning."),
         ("mc", "What did Kim notice on the caretaker's hands?", "silver polish", "red paint", "chalk"),
         ("ty", "Why did Mr Lee take the trophy? He was ___ it. Type one word.", "cleaning|polishing", "I was cleaning it for the match tomorrow."),
         ("ty", "Where was the trophy found? In the caretaker's ___. Type one word.", "room", "The trophy was found in the caretaker's room."),
         ("mc", "How did Kim feel at the end?", "proud", "angry", "embarrassed")]),
    "B": ("""The fox and the drum
A hungry fox was walking through the forest when he heard a loud noise. Boom! Boom! Boom!
'What a big animal that must be,' he said. 'It will make a wonderful dinner.' He followed the sound, and behind a tree he found a drum. It was hanging from a branch, and the wind was knocking it against the tree.
The fox tore it open with his teeth. Inside, there was nothing at all, only air.
'I was foolish,' said the fox. 'I thought it was full of meat because it was so loud.' The moral: the things that make the most noise are often empty.""",
        [("mc", "What was the fox doing when he heard the noise?", "walking through the forest", "sleeping under a tree", "eating his dinner"),
         ("ty", "What did the fox find behind a tree? A ___. Type one word.", "drum", "Behind a tree he found a drum."),
         ("mc", "What was making the drum sound?", "The wind was knocking it against the tree.", "A boy was playing it.", "A bird was sitting on it."),
         ("ty", "What was inside the drum? Only ___. Type one word.", "air|nothing", "Nothing at all, only air."),
         ("mc", "Why did the fox think the drum was full of meat?", "because it was so loud", "because it smelled good", "because it was heavy"),
         ("ty", "The things that make the most noise are often ___. Type one word.", "empty", "The moral: the things that make the most noise are often empty.")]),
    "W": [("Write ONE sentence that a character says. Use speech marks and said or asked.", [("uses speech marks and a reporting verb", "['‘“\\\"].+[,.!?]['’”\\\"]\\s*(said|asked|shouted|answered)|(said|asked|shouted|answered)[^.]*['‘“\\\"].+['’”\\\"]")], "'Where is my hat?' asked the fox."),
          ("Write a short story about something funny or strange that happened. Use the past continuous and the past simple. Write 6 to 8 sentences.",
           [("uses the past continuous (was / were + -ing)", "\\b(was|were)\\s+[a-z]+ing\\b"), ("uses the past simple", "\\b(saw|heard|ran|fell|went|said|found|came|shouted|laughed|[a-z]+ed)\\b"),
            ("uses when, while or suddenly", "\\b(when|while|suddenly)\\b"), ("uses connectives (but, so, although, finally)", "\\b(but|so|although|finally|then)\\b"), CAPS],
           "Last Sunday I was walking in the park with my little brother. We were eating ice cream when a big bird flew down. It took my brother's ice cream and landed on a bench. My brother was crying, but everyone was laughing. Suddenly the bird dropped the ice cream on a man's hat. The man didn't notice, so he walked away. Finally, my mum bought us two new ice creams.")]},
7: {"A": ("""A letter from Rome
Dear cousin,
I have been in Rome for ten days now, and I think that it is the most exciting city in the empire.
Life here is very different from our farm. People used to tell me that the streets were made of gold. That isn't true, but the roads are straight and clean, and fresh water comes to the city along a stone channel.
Yesterday my uncle took me to the market. Merchants were selling fruit which I had never seen before. In the afternoon, we went to the public baths.
I know that you would love it. Don't forget to feed my goat!
Your cousin, Titus""",
        [("mc", "How long has Titus been in Rome?", "for ten days", "for ten years", "since yesterday"),
         ("ty", "Where did Titus live before? On a ___. Type one word.", "farm", "Life here is very different from our farm."),
         ("mc", "Which sentence is an opinion?", "Rome is the most exciting city in the empire.", "The roads are straight.", "Water comes along a stone channel."),
         ("ty", "Who took Titus to the market? His ___. Type one word.", "uncle", "Yesterday my uncle took me to the market."),
         ("ty", "Where did they go in the afternoon? To the public ___. Type one word.", "baths", "We went to the public baths."),
         ("mc", "What must the cousin not forget?", "to feed the goat", "to write a letter", "to visit Rome")]),
    "B": ("""Boy finds ancient boat
A twelve-year-old boy has discovered a boat that is more than 3,000 years old. On Saturday morning, Karim Hassan was fishing with his grandfather near the village of Deir in Egypt.
The river was lower than usual because it had not rained for months. At about nine o'clock, Karim noticed a dark shape in the mud at the edge of the water.
Archaeologists arrived on Sunday. They say that the boat was used to carry stone to a temple. Inside it, they found two clay pots and a wooden oar.
'I thought it was an old tree,' Karim told reporters. 'My grandfather had fished here for fifty years, and he had never seen it.'""",
        [("mc", "How old is the boat?", "more than 3,000 years old", "fifty years old", "twelve years old"),
         ("ty", "On which day did Karim find it? Type the day.", "Saturday", "On Saturday morning."),
         ("mc", "Why was the river low?", "It had not rained for months.", "It was winter.", "A wall had been built."),
         ("ty", "What was the boat used to carry? Type one word.", "stone", "The boat was used to carry stone to a temple."),
         ("ty", "What did Karim think the boat was? An old ___. Type one word.", "tree", "I thought it was an old tree."),
         ("mc", "How long had his grandfather fished there?", "for fifty years", "for nine years", "for a few months")]),
    "W": [("Write ONE sentence about life long ago. Use used to or didn't use to.", [("uses used to / didn't use to + verb", "\\b(used to|didn't use to|did not use to)\\s+[a-z]+")], "Roman children used to write on wax."),
          ("Write a news report about a discovery. Give it a headline, and say who, what, when and where. Write 6 to 8 sentences.",
           [("says when with on, in or at", "\\b([Oo]n (Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)|[Ll]ast|[Yy]esterday|[Aa]t (about )?\\w+ o'clock|[Ii]n (the )?(morning|afternoon|\\d{4}))\\b"),
            ("says where", "\\b(in|at|near|under|behind|next to|inside) (the|a|our|his|her)\\b"), ("uses the past simple or past perfect", "\\b(found|discovered|saw|was|were|had|dug|said|told)\\b"),
            ("quotes someone with speech marks", "['‘“\\\"][A-Z][^'’”\\\"]*[,.!?]['’”\\\"]"), CAPS],
           "Girl finds Roman coin on beach. On Sunday afternoon, nine-year-old Mia Ross was building a sandcastle near the village of Sandy Bay. At about three o'clock, she saw something green in the sand. It was a coin with the face of an emperor. A museum guide said that it was almost 2,000 years old. 'I had never found anything before,' Mia said. The coin is now in the town museum.")]},
8: {"A": ("""A letter from the forest
Dear Class 5,
My name is Nia, and I have lived in the rainforest since I was born. I am writing to tell you about my home.
Most people think that the forest is quiet. It isn't! In the morning, it is extremely noisy, because thousands of birds and monkeys are calling.
My family has lived here for six generations. We take fruit, nuts and a little wood from the forest, but we never take too much.
For the last few years, big machines have cut down many trees near our village. Please tell your friends: the forest is not empty. It is full of life, and some of that life is us.
From Nia""",
        [("mc", "How long has Nia lived in the rainforest?", "since she was born", "for six years", "for a few months"),
         ("ty", "What is the forest like in the morning? Extremely ___. Type one word.", "noisy", "In the morning, it is extremely noisy."),
         ("mc", "Why is it noisy?", "Birds and monkeys are calling.", "Machines are working.", "It is raining."),
         ("ty", "How many generations has her family lived there? Type a number.", "six|6", "For six generations."),
         ("ty", "Name one thing the family takes from the forest. Type one word.", "fruit|nuts|wood", "We take fruit, nuts and a little wood."),
         ("mc", "What is Nia's message?", "The forest is full of life.", "The forest is empty.", "The forest is too noisy.")]),
    "B": ("""The slowest animal in the trees
High in the rainforest trees of South America lives a very slow, very strange animal. It has long curved claws, small round eyes and thick grey-brown fur.
It moves so slowly that tiny green plants grow in its fur. This is quite useful, because the green colour helps it to hide from eagles.
It sleeps for about fifteen hours a day, and it eats only leaves. It comes down to the ground once a week.
Surprisingly, it is a very good swimmer. In the water, it moves three times faster than in the trees. Its name? It is the sloth, and many people think it is always smiling.""",
        [("mc", "Where does the animal live?", "in the rainforests of South America", "in the deserts of Africa", "in the sea"),
         ("ty", "What colour is its fur? Grey-___. Type one word.", "brown", "Thick grey-brown fur."),
         ("mc", "Why is the green colour useful?", "It helps the animal to hide.", "It keeps the animal warm.", "It is good to eat."),
         ("ty", "How many hours a day does it sleep? About ___. Type a number.", "fifteen|15", "It sleeps for about fifteen hours a day."),
         ("ty", "How often does it come down to the ground? Once a ___. Type one word.", "week", "It comes down to the ground once a week."),
         ("mc", "What is surprising about the animal?", "It is a very good swimmer.", "It can fly.", "It eats meat.")]),
    "W": [("Write ONE sentence with for or since and the present perfect.", [("uses have / has + past participle with for or since", "\\b(have|has|'ve|'s)\\s+[a-z]+(ed|en|n|t|d)\\b.*\\b(for|since)\\b")], "I have lived in this town since 2020."),
          ("Describe a rainforest animal. Say what it looks like, where it lives and what it does. Write 5 to 7 sentences.",
           [("says where it lives", "\\b(lives?|found) (in|near|on)\\b"), ("uses two or more adjectives before a noun", "\\b(tiny|small|little|big|large|long|short|huge|beautiful|lovely|strange|thick|bright)\\s+(\\w+\\s+)?(green|red|blue|yellow|brown|black|white|orange|golden|grey|curved|round)\\b"),
            ("says what it eats or does", "\\b(eats?|hunts?|sleeps?|climbs?|flies|fly|swims?|jumps?|hides?)\\b"), ("uses an adverb of degree", "\\b(very|quite|extremely|a little)\\b"), CAPS],
           "The toucan is a large black bird with an enormous orange beak. It lives in the rainforests of South America. It eats fruit, insects and small lizards. Its beak is very big, but it is quite light. Toucans are extremely noisy, and they sleep in holes in trees. I think it is the most beautiful bird in the forest.")]},
9: {"A": ("""The fox in our street
A fox has lived in our street since last winter. At first, people were afraid of it. Now it is the most popular neighbour we have.
It is a small red fox with a white tip on its tail. During the day, it sleeps under Mr Park's shed. At night, it walks along the garden walls to look for food.
We decided to help it, but the wildlife centre gave us some rules. 'Don't feed it,' they said. 'It needs to hunt so that it stays wild.' So we put out a bowl of water, and we keep our rubbish bins closed.
My mum won't let me touch the fox, but she lets me watch it from my window. Its eyes shine like two small lamps.""",
        [("mc", "How long has the fox lived in the street?", "since last winter", "for ten years", "since yesterday"),
         ("ty", "What colour is the tip of its tail? Type one word.", "white", "A white tip on its tail."),
         ("mc", "Where does the fox sleep during the day?", "under a shed", "in a tree", "in a rubbish bin"),
         ("ty", "The fox needs to ___ so that it stays wild. Type one word.", "hunt", "It needs to hunt so that it stays wild."),
         ("ty", "What do the neighbours put out for the fox? A bowl of ___. Type one word.", "water", "We put out a bowl of water."),
         ("mc", "What does the writer's mum let the writer do?", "watch the fox from the window", "touch the fox", "feed the fox")]),
    "B": ("""Turtles return to Coral Beach
Twenty-six baby turtles have been released into the sea at Coral Beach. Last month, volunteers found a turtle nest in a dangerous place, next to a busy footpath.
The volunteers decided to move the eggs to a quiet part of the beach. They built a small fence around the nest to keep dogs away, and they kept watching it day and night.
On Tuesday evening, the eggs began to open. The tiny turtles managed to climb out of the sand, and the volunteers made a path to the water with their hands.
'Sea turtles are endangered,' said volunteer Dan Reyes. 'We hope to see these turtles again in twenty years, when they come back to lay their own eggs.'""",
        [("mc", "How many baby turtles were released?", "twenty-six", "twenty", "six"),
         ("ty", "Where was the nest? Next to a busy ___. Type one word.", "footpath|path", "Next to a busy footpath."),
         ("mc", "Why did the volunteers build a fence?", "to keep dogs away", "to stop the turtles leaving", "to make shade"),
         ("ty", "On which evening did the eggs begin to open? Type the day.", "Tuesday", "On Tuesday evening."),
         ("mc", "How did the volunteers help the baby turtles?", "They made a path to the water.", "They carried them home.", "They fed them fish."),
         ("ty", "When do they hope to see the turtles again? In ___ years. Type a number.", "twenty|20", "In twenty years.")]),
    "W": [("Write ONE sentence about a pet or an animal. Use let or make.", [("uses let / make + person + verb", "\\b(lets?|won't let|doesn't let|don't let|makes?|made)\\s+(me|us|him|her|them|my \\w+)\\s+[a-z]+")], "My parents let me feed the fish every morning."),
          ("Write a leaflet for a wildlife club or an animal shelter. Say what you do and how people can help. Write 6 to 8 sentences.",
           [("says what the club or shelter does", "\\b(help|helps|look after|looks after|rescue|rescues|protect|protects|feed|feeds|clean|cleans)\\b"), ("asks the reader to do something", "\\b(Come|Join|Donate|Bring|Visit|Phone|Help|Become|Don't)\\b"),
            ("gives a purpose with to or so that", "\\b(so that|to (help|feed|learn|meet|see|make|keep|save|clean|build))\\b"), ("uses verb + to or verb + -ing (want to, enjoy helping, …)", "\\b(want|hope|decide|need|try)s?\\s+to\\b|\\b(enjoy|keep|love|like)s?\\s+[a-z]+ing\\b"), CAPS],
           "Who are we? We are the Hill Street Wildlife Club. What do we do? We look after the birds and frogs in the school pond. We clean the pond every month so that the animals stay healthy. How can you help? Join us on Tuesdays to plant flowers for the bees. Bring old jars and string. If you enjoy helping animals, come and meet us!")]},
}
