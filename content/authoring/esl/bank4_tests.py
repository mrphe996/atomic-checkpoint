# -*- coding: utf-8 -*-
"""Camday ESL Stage 4: the reading texts and writing tasks of the Unit Tests (papers A and B). Every text is a Camday original.
("mc", question, right, wrong1, wrong2) is a choice item; ("ty", question, accepted answers a|b, why) is a typed item.
W: two writing tasks (4 marks, 8 marks): (task, [(point, regex)], model)."""

CAPS = ("uses capital letters and full stops", "[A-Z][^.!?]*[.!?]")
JOIN = ("joins ideas with and, but or because", "\\b(and|but|because|so)\\b")

R = {
1: {"A": ("""The street party
Every summer, the people on Rose Street have a party. They close the road, and everybody brings food.
Mr Diaz always makes rice with chicken. Mrs Bell usually brings a big lemon cake. The children often help to put up the flags.
This year, there was a new family on the street. Their names were Amir and Lila. Amir enjoys playing football, and Lila loves drawing.
At first, Lila was shy. But then she drew a picture of every house on the street. Everyone wanted to see it!""",
        [("mc", "When do the people on Rose Street have a party?", "every summer", "every winter", "every Sunday"),
         ("ty", "What does Mrs Bell usually bring? A big lemon ___. Type one word.", "cake", "Mrs Bell usually brings a big lemon cake."),
         ("mc", "What do the children often do?", "They help to put up the flags.", "They cook the rice.", "They close the road."),
         ("ty", "What does Amir enjoy playing? Type one word.", "football", "Amir enjoys playing football."),
         ("mc", "How did Lila feel at first?", "shy", "angry", "bored"),
         ("ty", "What did Lila draw? A picture of every ___ on the street. Type one word.", "house", "she drew a picture of every house on the street")]),
    "B": ("""Our school garden
Our school has a small garden behind the library. Class 4 looks after it.
On Mondays, we water the plants. On Fridays, we usually pick the vegetables. We never use chemicals on the garden.
Our teacher, Ms Okoro, grew up on a farm. She knows a lot about plants, and she teaches us how to look after them.
Last month we grew forty carrots! We gave them to the school kitchen, and the cook made carrot soup for everyone.""",
        [("mc", "Where is the school garden?", "behind the library", "next to the gate", "on the roof"),
         ("ty", "What do they do on Mondays? They ___ the plants. Type one word.", "water", "On Mondays, we water the plants."),
         ("mc", "What do they never use on the garden?", "chemicals", "water", "seeds"),
         ("ty", "Where did Ms Okoro grow up? On a ___. Type one word.", "farm", "Ms Okoro grew up on a farm."),
         ("ty", "How many carrots did they grow? Type a number.", "forty|40", "Last month we grew forty carrots!"),
         ("mc", "What did the cook make?", "carrot soup", "carrot cake", "a salad")]),
    "W": [("Write ONE rule for a class poster. Start with a verb, for example Be, Help or Don't.", [("starts with a verb (an imperative)", "^\\s*(don't|do not|never|always|please\\s+)?[a-z]+\\b")], "Help new children in the playground."),
          ("Write about a person who helps your community. Say what they do and how often. Write 4 to 6 sentences.",
           [("names a helper", "\\b(he|she|they|my|our|the)\\b"), ("uses an adverb of frequency", "\\b(always|usually|often|sometimes|never)\\b"),
            ("uses the present simple (works, helps, …)", "\\b[a-z]+s\\b"), CAPS, JOIN],
           "Mrs Lin is our school nurse. She always smiles at the children. She usually helps children when they are ill. She sometimes visits our class and talks about healthy food. I like her because she is very kind.")]},
2: {"A": ("""A trip to the planetarium
Last week, Class 4 went to the planetarium. It is a building with a round ceiling, and you can see the stars on it.
First, we watched a film about the planets. Jupiter is the biggest planet, and Mercury is the smallest. Venus is hotter than Mercury, because it has thick clouds.
Then a scientist talked to us. She used to work at a space centre. She showed us a real rock from the Moon!
It was the most interesting trip of the year.""",
        [("mc", "What can you see on the ceiling of the planetarium?", "the stars", "the sea", "a map"),
         ("ty", "Which is the biggest planet? Type the name.", "Jupiter", "Jupiter is the biggest planet."),
         ("mc", "Why is Venus hotter than Mercury?", "It has thick clouds.", "It is bigger.", "It is nearer to the Sun."),
         ("ty", "Where did the scientist use to work? At a space ___. Type one word.", "centre|center", "She used to work at a space centre."),
         ("mc", "What did the scientist show them?", "a rock from the Moon", "a rocket", "a telescope"),
         ("ty", "It was the most ___ trip of the year. Type one word.", "interesting", "It was the most interesting trip of the year.")]),
    "B": ("""Kofi's telescope
For his birthday, Kofi got a telescope. Tonight he is standing in the garden with his dad.
The sky is very dark, and it is cold. Kofi is wearing his warm coat. His dad is holding a torch.
'Look, Kofi! Can you see that bright light? That isn't a star. It's Mars,' says Dad.
Kofi is looking through the telescope. Mars is red, and it is smaller than he thought. He is smiling. He wants to be an astronaut one day.""",
        [("mc", "What did Kofi get for his birthday?", "a telescope", "a torch", "a coat"),
         ("ty", "Who is Kofi with? His ___. Type one word.", "dad|father", "he is standing in the garden with his dad"),
         ("mc", "What is the weather like?", "It is cold.", "It is hot.", "It is raining."),
         ("ty", "What is Dad holding? A ___. Type one word.", "torch", "His dad is holding a torch."),
         ("mc", "What is the bright light?", "Mars", "a star", "the Moon"),
         ("ty", "What colour is Mars? Type one word.", "red", "Mars is red")]),
    "W": [("Compare two planets in ONE sentence. Use a comparative, for example bigger than.", [("a comparative with than", "\\b([a-z]+er|more\\s+[a-z]+)\\s+than\\b")], "Jupiter is much bigger than Earth."),
          ("Write a short fact file about the Moon or a planet. Give 4 to 6 facts.",
           [("names the Moon or a planet", "\\b(moon|mercury|venus|earth|mars|jupiter|saturn|uranus|neptune)\\b"), ("uses the present simple (is, has, …)", "\\b(is|has|are|goes|takes)\\b"),
            ("uses a comparative or superlative", "\\b([a-z]+(er|est)|more|most)\\b"), CAPS, JOIN],
           "Mars is the fourth planet from the Sun. It is smaller than Earth. It is red because of the rocks and dust. It has two small moons. It is colder than Earth, and nobody lives there.")]},
3: {"A": ("""A house on the water
Tuan lives in a house on the river. The house stands on tall wooden legs, so the water can go under it.
The walls are made of wood, and the roof is made from leaves. There are two rooms. In the morning, Tuan goes to school by boat.
'Would you like to live on the river?' his cousin asks. 'Yes!' says Tuan. 'I can fish from my window!'
In the rainy season the river gets higher, but the house stays dry.""",
        [("mc", "Where is Tuan's house?", "on the river", "on a hill", "in a city"),
         ("ty", "What are the walls made of? Type one word.", "wood", "The walls are made of wood"),
         ("mc", "How many rooms are there?", "two", "three", "one"),
         ("ty", "How does Tuan go to school? By ___. Type one word.", "boat", "Tuan goes to school by boat."),
         ("mc", "What can Tuan do from his window?", "fish", "swim", "fly a kite"),
         ("ty", "In the rainy season, the house stays ___. Type one word.", "dry", "the house stays dry")]),
    "B": ("""Moving day
Today Mia's family is moving to a new apartment. It is on the ninth floor, and there is a lift.
'Could the sofa go in the lift?' asks Mia. 'It might be too big,' says Mum. They try. It just fits!
Mia's new bedroom is small, but it has a big window. She can see the park and the river from it.
She would like to paint the walls yellow. 'We can do that at the weekend,' says Dad.""",
        [("mc", "Where is the new apartment?", "on the ninth floor", "on the first floor", "next to a lake"),
         ("ty", "What does the family put in the lift? The ___. Type one word.", "sofa", "Could the sofa go in the lift?"),
         ("mc", "What is Mia's bedroom like?", "small with a big window", "big with no window", "dark and cold"),
         ("ty", "What can Mia see from her window? The park and the ___. Type one word.", "river", "She can see the park and the river from it."),
         ("ty", "What colour would Mia like to paint the walls? Type one word.", "yellow", "She would like to paint the walls yellow."),
         ("mc", "When can they paint?", "at the weekend", "tonight", "next year")]),
    "W": [("Write ONE sentence about your dream home. Use would like to.", [("uses would like to + verb", "\\b(would|'d)\\s+like\\s+to\\s+[a-z]+")], "I would like to live in a house by the sea."),
          ("Describe your home or a home you would like. Say where it is, what it is made of and what rooms it has. Write 4 to 6 sentences.",
           [("says where it is", "\\b(in|on|near|next to|by)\\b"), ("says what it is made of", "\\bmade\\s+(of|from)\\b"),
            ("names a room", "\\b(kitchen|bedroom|bathroom|living room|garden|room|rooms)\\b"), CAPS, JOIN],
           "My dream home is near the sea. It is made of wood and glass. It has three bedrooms and a big kitchen. There is a garden with a tree house. I would like to read books in the tree house.")]},
4: {"A": ("""Market day
On Saturday, Grandma and I went to the market. We needed some rice, some onions and some fruit.
'Are there any mangoes?' Grandma asked. 'Sorry, there aren't any today,' said the woman. 'But we have lots of pineapples.'
We bought one pineapple and a bag of oranges. Then we bought some fresh fish.
At home, Grandma cut the pineapple slowly and carefully. It was sweet and juicy. Grandma cooked the fish with onions for dinner.""",
        [("mc", "When did they go to the market?", "on Saturday", "on Sunday", "on Monday"),
         ("ty", "Were there any mangoes? Type yes or no.", "no", "there aren't any today"),
         ("mc", "How many pineapples did they buy?", "one", "two", "none"),
         ("ty", "What fruit was in the bag? Type one word.", "oranges|orange", "a bag of oranges"),
         ("mc", "How did Grandma cut the pineapple?", "slowly and carefully", "quickly", "badly"),
         ("ty", "Grandma cooked the fish with ___. Type one word.", "onions", "Grandma cooked the fish with onions")]),
    "B": ("""How rice is grown
Rice is grown in many countries, for example China, India and Viet Nam.
First, the fields are filled with water. Next, small rice plants are put into the water by hand or by machine.
After about four months, the plants turn yellow. Then the rice is cut and dried in the sun.
Finally, the rice is taken to a mill, where the brown outside is removed. Half the people in the world eat rice every day!""",
        [("mc", "Which country is NOT in the text?", "Brazil", "China", "India"),
         ("ty", "What are the fields filled with first? Type one word.", "water", "the fields are filled with water"),
         ("mc", "How are the small plants put into the water?", "by hand or by machine", "by plane", "by boat"),
         ("ty", "What colour do the plants turn? Type one word.", "yellow", "the plants turn yellow"),
         ("ty", "Where is the rice dried? In the ___. Type one word.", "sun", "dried in the sun"),
         ("mc", "How many people in the world eat rice every day?", "half", "all", "very few")]),
    "W": [("Write ONE sentence about your kitchen. Use some or any.", [("uses some or any", "\\b(some|any)\\b")], "There are some eggs in the fridge."),
          ("Write how to make a fruit salad or a sandwich. Use First, Next, Then and Finally. Write 4 to 6 sentences.",
           [("uses First", "\\bfirst\\b"), ("uses Next or Then", "\\b(next|then)\\b"), ("uses Finally", "\\bfinally\\b"),
            ("starts steps with a verb (cut, put, wash, …)", "\\b(cut|put|wash|add|mix|take|peel|spread)\\b"), CAPS],
           "First, wash two apples and a banana. Next, cut the fruit into small pieces. Then put the pieces in a bowl. Add some orange juice. Finally, mix it carefully and eat it.")]},
5: {"A": ("""The lost kite
On a windy afternoon, Leo and his sister Ana took their new kite to the beach.
The kite flew high. Suddenly the string broke, and the kite flew away over the rocks.
'We've got to find it!' shouted Ana. They ran along the beach, but they couldn't see it.
Then an old fisherman waved at them. He had got the kite in his boat! 'Is this yours?' he asked with a smile.
'Thank you!' said Leo. 'You're our hero!'""",
        [("mc", "Where did Leo and Ana go?", "to the beach", "to the park", "to the mountains"),
         ("ty", "What was the weather like? It was ___. Type one word.", "windy", "On a windy afternoon"),
         ("mc", "What broke?", "the string", "the kite", "the boat"),
         ("ty", "Could they see the kite at first? Type yes or no.", "no", "they couldn't see it"),
         ("mc", "Who found the kite?", "an old fisherman", "their mum", "a dog"),
         ("ty", "Leo said: You're our ___! Type one word.", "hero", "You're our hero!")]),
    "B": ("""Captain Cloud
Captain Cloud is a superhero. She has got a silver cape and blue boots, but she hasn't got a mask.
When she was a girl, she couldn't fly. Now she can fly faster than a plane.
One day, a big storm came to the city. 'Help!' cried the people. Captain Cloud flew up into the sky.
She blew and blew, and the dark clouds moved away. The sun came out, and everybody cheered.""",
        [("mc", "What colour is Captain Cloud's cape?", "silver", "blue", "red"),
         ("ty", "Has she got a mask? Type yes or no.", "no", "she hasn't got a mask"),
         ("mc", "What couldn't she do when she was a girl?", "fly", "swim", "run"),
         ("ty", "Now she can fly faster than a ___. Type one word.", "plane", "faster than a plane"),
         ("mc", "What came to the city?", "a big storm", "a dragon", "a robot"),
         ("ty", "What came out at the end? The ___. Type one word.", "sun", "The sun came out")]),
    "W": [("Write ONE sentence that a character says. Use speech marks.", [("uses speech marks", "[\"'‘“].+[\"'’”]")], "'Follow me!' said the brave hero."),
          ("Write a short adventure story. Say who, where and what happened. Use the past simple. Write 5 to 7 sentences.",
           [("says where it happened", "\\b(in|on|at|near)\\s+(the|a)\\b"), ("uses the past simple (went, found, saw, …)", "\\b(went|found|saw|ran|was|were|had|[a-z]+ed)\\b"),
            ("uses a time word (one day, then, suddenly, …)", "\\b(one day|then|suddenly|after that|finally|at last)\\b"), CAPS, JOIN],
           "One day, Sam and his dog went to the forest. Suddenly they heard a strange noise. They walked behind a big tree and saw a baby owl on the ground. Sam was worried, but he was very careful. He put the owl back in its nest. Then the mother owl came back. Sam was very happy.")]},
6: {"A": ("""A day in the city
Yesterday, Mai and her mum went to the city to visit the museum.
They got the train at eight o'clock. When they got off the train, they walked along the river and over a bridge.
Mai was looking at the boats when Mum said, 'Look! There's the museum, opposite the park.'
Inside, there was a dinosaur as tall as a house! Mai thought it was like a giant bird.
They got home at six o'clock. Mai was tired but happy.""",
        [("mc", "Where did Mai and Mum go?", "to the museum", "to the zoo", "to the beach"),
         ("ty", "What time did they get the train? Type the time.", "eight|8|eight o'clock|8 o'clock|8:00", "They got the train at eight o'clock."),
         ("mc", "What did they walk over?", "a bridge", "a hill", "a road"),
         ("ty", "Where is the museum? Opposite the ___. Type one word.", "park", "opposite the park"),
         ("mc", "What was Mai doing when Mum spoke?", "looking at the boats", "eating", "reading"),
         ("ty", "Mai thought the dinosaur was like a giant ___. Type one word.", "bird", "it was like a giant bird")]),
    "B": ("""Safe on two wheels
Many children ride bikes to school. Here are some tips from the police.
You should always wear a helmet. You should wear bright clothes, so drivers can see you.
You shouldn't ride with headphones on, because you can't hear the cars.
Before you turn, you should look behind you and put out your arm. At night, your bike should have a white light at the front and a red light at the back.""",
        [("mc", "Who are the tips from?", "the police", "a teacher", "a doctor"),
         ("ty", "What should you always wear? A ___. Type one word.", "helmet", "You should always wear a helmet."),
         ("mc", "Why should you wear bright clothes?", "so drivers can see you", "to look nice", "to keep warm"),
         ("ty", "You shouldn't ride with ___ on. Type one word.", "headphones", "You shouldn't ride with headphones on"),
         ("mc", "What should you do before you turn?", "look behind you and put out your arm", "ride faster", "close your eyes"),
         ("ty", "What colour is the light at the back? Type one word.", "red", "a red light at the back")]),
    "W": [("Write ONE piece of advice for a new cyclist. Use should or shouldn't.", [("uses should / shouldn't + verb", "\\bshould(n't| not)?\\s+[a-z]+")], "You should check your brakes before you ride."),
          ("Write directions from your school gate to the library or the canteen. Write 4 to 6 sentences.",
           [("uses a direction word (left, right, straight)", "\\b(left|right|straight)\\b"), ("uses a preposition of direction (along, past, through, …)", "\\b(along|past|through|across|up|down|into|out of|over)\\b"),
            ("starts with a verb (go, turn, walk, …)", "\\b(go|turn|walk|cross|take)\\b"), CAPS, ("uses then or next", "\\b(then|next|after that)\\b")],
           "Go through the school gate. Walk along the path past the big tree. Then turn left at the playground. Go up the stairs. The library is on your right, next to Class 4.")]},
7: {"A": ("""Weather in Australia this weekend
Saturday will be sunny in Sydney, with a top temperature of 30 degrees.
In Melbourne, it will be cloudy in the morning, and it will rain in the afternoon. Take an umbrella!
In the north, near Darwin, there will be storms on Sunday. It will be very windy, so stay away from the beach.
In the desert, it won't rain at all. It will be hot in the day but cold at night.""",
        [("mc", "What will the weather be like in Sydney on Saturday?", "sunny", "rainy", "snowy"),
         ("ty", "What will the top temperature be in Sydney? Type a number.", "30|thirty", "a top temperature of 30 degrees"),
         ("mc", "What should people take in Melbourne?", "an umbrella", "sunglasses", "a coat"),
         ("ty", "When will there be storms near Darwin? On ___. Type the day.", "Sunday", "there will be storms on Sunday"),
         ("mc", "Will it rain in the desert?", "No, it won't.", "Yes, it will.", "Only at night."),
         ("ty", "In the desert, it will be cold at ___. Type one word.", "night", "cold at night")]),
    "B": ("""My blog: the Great Barrier Reef
I'm Zoe and I'm on holiday in Australia with my family. Today I've been snorkelling for the first time!
We went out on a boat in the morning. The water was very clear, and I saw hundreds of fish. Have you ever seen a turtle? I have! It swam right under me.
Tomorrow we're flying to Uluru. I've never been to a desert before. Dad says it's very hot, so I'm packing my hat.""",
        [("mc", "Who is Zoe on holiday with?", "her family", "her class", "her friends"),
         ("ty", "What has Zoe done for the first time? Type one word.", "snorkelling|snorkeling", "Today I've been snorkelling for the first time!"),
         ("mc", "How did they go out to the reef?", "on a boat", "by plane", "by car"),
         ("ty", "What animal swam under Zoe? A ___. Type one word.", "turtle", "It swam right under me."),
         ("mc", "Where are they going tomorrow?", "to Uluru", "to Sydney", "home"),
         ("ty", "What is Zoe packing? Her ___. Type one word.", "hat", "I'm packing my hat")]),
    "W": [("Write ONE sentence about something you have done. Use I have or I've.", [("uses the present perfect (have + past participle)", "\\b(have|'ve|has)\\s+(never\\s+|ever\\s+)?[a-z]+(ed|en|n|t)\\b|\\b(have|'ve)\\s+(been|seen|done|eaten|swum|flown|made|had)\\b")], "I have seen a kangaroo at the zoo."),
          ("Write a holiday blog post. Say where you are, what you have done and what you are doing tomorrow. Write 5 to 7 sentences.",
           [("says where you are", "\\b(in|at)\\s+[A-Z]"), ("uses the present perfect (I've seen, I have been, …)", "\\b(have|'ve|has)\\s+(never\\s+|ever\\s+)?[a-z]+\\b"),
            ("says a plan for tomorrow (am / are + -ing, will, going to)", "\\b(tomorrow|next)\\b"), CAPS, JOIN],
           "Hello from Perth in Australia! I am here with my mum and my brother. I have swum in the Indian Ocean, and it was cold. I've seen a kangaroo in a park. Tomorrow we are visiting a wildlife park. I'm going to take lots of photos.")]},
8: {"A": ("""The beach clean-up
Last Saturday, forty people came to clean Sandy Bay beach. Everyone had to wear gloves.
They picked up bottles, bags and old fishing nets. Fishing nets are dangerous for animals that live in the sea.
Rosa, who is nine, found a plastic toy car that was older than her! 'We must stop throwing rubbish on the beach,' she said.
At the end of the day, the beach was clean. 'We will come back next month,' said the organiser.""",
        [("mc", "How many people came to the clean-up?", "forty", "fourteen", "four"),
         ("ty", "What did everyone have to wear? Type one word.", "gloves", "Everyone had to wear gloves."),
         ("mc", "Why are fishing nets dangerous?", "They hurt animals that live in the sea.", "They are heavy.", "They are old."),
         ("ty", "How old is Rosa? Type a number.", "nine|9", "Rosa, who is nine"),
         ("mc", "What did Rosa find?", "a plastic toy car", "a fishing net", "a shell"),
         ("ty", "When will they come back? Next ___. Type one word.", "month", "We will come back next month")]),
    "B": ("""The bee hotel
Bees are very important. They help flowers and fruit trees to grow. But in many places there are fewer bees than before.
Class 4 decided to help. They made a bee hotel from wood and old bamboo sticks. Bees can sleep and lay eggs inside the sticks.
'You mustn't put it in a dark place,' said their teacher. 'Bees like the sun.'
They put the hotel in the school garden, near the flowers. After two weeks, the first bees moved in!""",
        [("mc", "What do bees help to grow?", "flowers and fruit trees", "grass and rocks", "fish"),
         ("ty", "Are there more or fewer bees than before? Type one word.", "fewer", "there are fewer bees than before"),
         ("mc", "What did Class 4 make the hotel from?", "wood and bamboo sticks", "plastic bottles", "metal"),
         ("ty", "Bees like the ___. Type one word.", "sun", "Bees like the sun."),
         ("mc", "Where did they put the hotel?", "in the school garden", "in the classroom", "on the roof"),
         ("ty", "After how many weeks did the first bees move in? Type a number.", "two|2", "After two weeks, the first bees moved in!")]),
    "W": [("Write ONE rule to protect nature. Use must or mustn't.", [("uses must / mustn't + verb", "\\bmust(n't| not)?\\s+[a-z]+")], "You mustn't leave rubbish in the park."),
          ("Write a recount of a day when you helped the environment. Say when, what you did and how you felt. Write 5 to 7 sentences.",
           [("says when (last week, on Saturday, …)", "\\b(last|yesterday|on (monday|tuesday|wednesday|thursday|friday|saturday|sunday))\\b"), ("uses the past simple", "\\b(went|did|picked|planted|collected|was|were|had|[a-z]+ed)\\b"),
            ("uses a time word (first, then, after that, finally)", "\\b(first|then|after that|finally|at the end)\\b"), CAPS, JOIN],
           "Last Sunday, my family and I went to the park. First, we picked up rubbish near the lake. Then we planted three small trees. After that, we put the bottles in the recycling bin. I was tired, but I felt proud because the park looked clean.")]},
9: {"A": ("""Summer plans
School finishes next Friday, and everybody is talking about the holidays.
Kim is going to stay with her grandparents in the mountains. She is going to learn to ride a horse.
Omar isn't going away. He is going to help at his uncle's café. 'I'm going to make the best pancakes in town,' he says.
Lucy is going to a sports camp. She can swim faster than anyone in the class, but she wants to learn to sail.
'Why don't we send each other postcards?' says Kim. 'Good idea!' says everybody.""",
        [("mc", "When does school finish?", "next Friday", "next month", "tomorrow"),
         ("ty", "Where do Kim's grandparents live? In the ___. Type one word.", "mountains", "her grandparents in the mountains"),
         ("mc", "What is Kim going to learn?", "to ride a horse", "to sail", "to cook"),
         ("ty", "Where is Omar going to help? At his uncle's ___. Type one word.", "café|cafe", "He is going to help at his uncle's café."),
         ("mc", "What does Lucy want to learn?", "to sail", "to swim", "to dance"),
         ("ty", "What will the children send each other? Type one word.", "postcards", "Why don't we send each other postcards?")]),
    "B": ("""An invitation
Dear Class 4,
We would like to invite you to our end-of-year show on Thursday 20th July at two o'clock in the school hall.
There will be songs, a short play and a magic show by Mr Hill! After the show, there will be juice and cake in the playground.
Please bring your parents. Would you like to help? We need two people to give out programmes at the door.
Please reply to Mrs Park by Monday.
From Class 5""",
        [("mc", "Who wrote the invitation?", "Class 5", "Class 4", "Mrs Park"),
         ("ty", "What day is the show? Type the day.", "Thursday", "on Thursday 20th July"),
         ("mc", "Where is the show?", "in the school hall", "in the playground", "in the library"),
         ("ty", "Who is doing a magic show? Mr ___. Type the name.", "Hill", "a magic show by Mr Hill"),
         ("mc", "What will there be after the show?", "juice and cake", "a film", "a football match"),
         ("ty", "By which day should they reply? Type the day.", "Monday", "Please reply to Mrs Park by Monday.")]),
    "W": [("Write ONE sentence about your holiday plans. Use going to.", [("uses going to + verb", "\\bgoing\\s+to\\s+[a-z]+")], "I am going to visit my aunt in the city."),
          ("Write an invitation to a party or a school event. Say what it is, when and where, and what people will do. Write 4 to 6 sentences.",
           [("says what the event is", "\\b(party|show|picnic|event|day|celebration|fair)\\b"), ("says when (a day or a time)", "\\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday|o'clock|\\d)\\b"),
            ("says where", "\\b(at|in)\\s+(the|my|our)\\b"), ("uses would like or will", "\\b(would like|'d like|will)\\b"), CAPS],
           "Dear Sam, I would like to invite you to my birthday party. It is on Saturday at three o'clock. It will be in the park near my house. We will play games and eat pizza. Please come!")]},
}
