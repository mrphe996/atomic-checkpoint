# -*- coding: utf-8 -*-
"""Camday ESL Stage 3: the reading texts and writing tasks of the Unit Tests (papers A and B). Every text is a Camday original.
("mc", question, right, wrong1, wrong2) is a choice item; ("ty", question, accepted answers a|b, why) is a typed item.
W: two writing tasks (2 marks, 4 marks): (task, [(point, regex)], model)."""

R = {
1: {"A": ("""Sports day at Hill School
On Friday, Hill School had a sports day. There were four teams: red, blue, green and yellow.
First, the children ran a race. Then they pulled a long rope. The blue team was very strong, and they won the rope game.
Mia is in the yellow team. She likes running, but she doesn't like jumping. She came second in the race.
At the end, the head teacher gave every team a big cheer. ‘You must all be proud,’ she said.""",
        [("mc", "When was sports day?", "on Friday", "on Monday", "on Sunday"),
         ("ty", "How many teams were there? Type a word.", "four|4", "There were four teams."),
         ("mc", "What did the children do first?", "They ran a race.", "They pulled a rope.", "They had a cheer."),
         ("ty", "Which team won the rope game? Type the colour.", "blue|the blue team|blue team", "The blue team was very strong, and they won."),
         ("mc", "What does Mia not like doing?", "jumping", "running", "cheering"),
         ("ty", "In the race, Mia came ___. Type one word.", "second|2nd", "She came second in the race.")]),
    "B": ("""The class play
Class 3 is putting on a play about a lion and a mouse. Everybody has a job.
Leo is the lion. He loves acting, and he has a big yellow costume. Sara is the mouse. She is small and quick.
Ben doesn't like acting. He is painting the trees for the stage. Two girls are making the music with drums.
‘You must speak loudly,’ says the teacher. ‘Then everyone can hear you.’""",
        [("mc", "What is the play about?", "a lion and a mouse", "a bird and a bat", "a dragon"),
         ("ty", "Who is the lion? Type the name.", "Leo", "Leo is the lion."),
         ("mc", "What colour is Leo's costume?", "yellow", "red", "green"),
         ("ty", "What is Ben painting? Type one word.", "trees|the trees", "He is painting the trees for the stage."),
         ("mc", "How do the two girls make the music?", "with drums", "with a piano", "with their voices"),
         ("ty", "The teacher says: You must speak ___. Type one word.", "loudly", "You must speak loudly.")]),
    "W": [("Write ONE rule for a game. Use must.", [("a rule with must + verb", "\\bmust\\s+(not\\s+)?[a-z]+")], "You must take turns."),
          ("Write about your class team day: say what two people are doing in a picture and say one thing you like doing. Write 3 or 4 sentences.",
           [("says what people are doing (is / are + -ing)", "\\b(is|are|am)\\s+\\w+ing\\b"), ("says what the writer likes doing (like + -ing)", "\\b(like|love)s?\\s+\\w+ing\\b"),
            ("uses capital letters and full stops", "[A-Z][^.!?]*[.!?]"), ("joins ideas with and or but", "\\b(and|but)\\b")],
           "Tam is carrying a ball. Linh and Omar are pulling a rope. I like running, but I don't like jumping.")]},
2: {"A": ("""Grandpa's birthday
Last Sunday was my grandpa's birthday. He was seventy years old! All the family came to his house.
My aunt made a big cake, and my cousins sang a song. Grandpa was very happy.
Was there a present? Yes, there was. We gave him a kite. He couldn't fly a kite when he was a boy, but now he can!
His birthday is on the third of May. My favourite month is May because there are two birthdays in it.""",
        [("mc", "When was Grandpa's birthday?", "last Sunday", "last Monday", "next Sunday"),
         ("ty", "How old was Grandpa? Type the number in words or digits.", "seventy|70", "He was seventy years old."),
         ("mc", "Who made the cake?", "the writer's aunt", "the writer's cousins", "Grandpa"),
         ("ty", "What did the family give Grandpa? Type one word.", "kite|a kite", "We gave him a kite."),
         ("mc", "What couldn't Grandpa do when he was a boy?", "fly a kite", "sing a song", "make a cake"),
         ("ty", "Why does the writer like May? Because there are two ___ in it.", "birthdays", "there are two birthdays in it")]),
    "B": ("""A new friend from Peru
Nina is new in our class. She is from Peru. ‘It's nice to meet you,’ I said on her first day.
Nina told me about her family. Her grandma lives in the mountains. Last year Nina visited her. Did she like it? Yes, she did!
First, they walked up a hill. Next, they saw some llamas. Finally, they ate hot soup in Grandma's kitchen.
Nina couldn't speak English last year. Now she can speak it very well.""",
        [("mc", "Where is Nina from?", "Peru", "Vietnam", "Egypt"),
         ("ty", "Where does Nina's grandma live? In the ___.", "mountains|the mountains", "Her grandma lives in the mountains."),
         ("mc", "What did they do first?", "They walked up a hill.", "They saw some llamas.", "They ate soup."),
         ("ty", "What animals did they see? Type one word.", "llamas|llama", "they saw some llamas"),
         ("mc", "Where did they eat soup?", "in Grandma's kitchen", "on the hill", "at school"),
         ("ty", "Last year Nina ___ speak English. Type one word.", "couldn't|could not", "Nina couldn't speak English last year.")]),
    "W": [("Write ONE question about a party last weekend. Start with Was, Were or Did.", [("a past question that starts with Was, Were or Did", "^\\s*(was|were|did)\\b.*\\?")], "Did you eat birthday cake?"),
          ("Write about a special memory. Use First, Next, Then or Finally. Write 3 or 4 sentences.",
           [("tells events in order (First / Next / Then / Finally)", "\\b(first|next|then|finally)\\b"), ("uses past verbs", "\\b(was|were|went|saw|had|ate|played|\\w+ed)\\b"),
            ("says how the writer felt", "\\b(happy|proud|sad|excited|scared|tired)\\b"), ("uses capital letters and full stops", "[A-Z][^.!?]*[.!?]")],
           "Last summer I went to the sea with my family. First, we swam. Next, we built a sandcastle. Finally, we ate ice cream. I was very happy.")]},
3: {"A": ("""The camel's day
Camels live in hot deserts. Many camels walk for days with people and their bags.
In the morning, a camel drank a lot of water at a well. Then it walked across the sand all day. It didn't stop.
Camels have long legs and big feet. Their feet are bigger than a horse's feet, so they don't sink in the sand.
Some camels have one hump. Other camels have two humps. The hump keeps fat, not water!""",
        [("mc", "Where do camels live?", "in hot deserts", "in cold forests", "in the sea"),
         ("ty", "Where did the camel drink water? At a ___.", "well|a well", "it drank a lot of water at a well"),
         ("mc", "What did the camel do all day?", "It walked across the sand.", "It slept in the shade.", "It swam in the river."),
         ("ty", "A camel's feet are ___ than a horse's feet. Type one word.", "bigger", "Their feet are bigger than a horse's feet."),
         ("mc", "Why don't camels sink in the sand?", "They have big feet.", "They have humps.", "They drink a lot."),
         ("ty", "What does the hump keep? Type one word.", "fat", "The hump keeps fat, not water!")]),
    "B": ("""The thirsty fox
One hot afternoon, a little fox was very thirsty. Why did it walk to the rocks? Because there was some shade.
Under a big rock, the fox found a small pool of water. It drank and drank.
Then a lizard came. It was smaller than the fox, but it was faster. ‘This is my pool!’ said the lizard.
The fox laughed. ‘We can both drink,’ it said. Now the fox and the lizard are friends.""",
        [("mc", "How did the fox feel?", "thirsty", "cold", "sleepy"),
         ("ty", "Why did the fox walk to the rocks? Because there was some ___.", "shade", "Because there was some shade."),
         ("mc", "What did the fox find under the rock?", "a small pool of water", "a snake", "some food"),
         ("ty", "The lizard was ___ than the fox. Type one word: small or fast.", "smaller|faster", "It was smaller than the fox, but it was faster."),
         ("mc", "What did the lizard say?", "This is my pool!", "Go away, fox!", "Let's be friends."),
         ("ty", "What are the fox and the lizard now? Type one word.", "friends", "Now the fox and the lizard are friends.")]),
    "W": [("Write ONE sentence to compare two desert animals. Use -er than or more … than.", [("compares with -er than or more … than", "\\b(\\w+er|more\\s+\\w+)\\s+than\\b")], "A snake is longer than a lizard."),
          ("Write a short report about a desert animal. Say what it looks like and what it did yesterday. Write 3 or 4 sentences.",
           [("names a desert animal", "\\b(camel|fox|lizard|snake|tortoise|mouse|scorpion)s?\\b"), ("says what it looks like", "\\b(has|have|is|are)\\b"),
            ("uses past verbs for yesterday", "\\b(was|went|saw|ate|drank|ran|slept|\\w+ed)\\b"), ("uses capital letters and full stops", "[A-Z][^.!?]*[.!?]")],
           "The desert fox is small and has big ears. Yesterday it slept under a rock. At night it hunted for food.")]},
4: {"A": ("""The hidden frog
Tam always looks for animals in the park. On Saturday he saw a leaf on the pond. It was green and round.
He looked again. It wasn't a leaf! It was a frog. Its colour hid it well.
‘Why does the frog sit so still?’ asked Tam's sister. ‘Because a bird is in the tree,’ said Tam.
The bird never saw the frog. Tam usually takes a photo, but this time he just watched.""",
        [("mc", "Where did Tam see the leaf?", "on the pond", "in a tree", "on the grass"),
         ("ty", "What was the leaf really? Type one word.", "frog|a frog", "It was a frog."),
         ("mc", "Why did the frog sit so still?", "A bird was in the tree.", "It was asleep.", "It was cold."),
         ("ty", "Tam ___ looks for animals in the park. Type the word that means every time.", "always", "Tam always looks for animals."),
         ("mc", "Did the bird see the frog?", "No, it never saw it.", "Yes, it caught it.", "Yes, it ate it."),
         ("ty", "What does Tam usually do? He takes a ___.", "photo|picture", "Tam usually takes a photo.")]),
    "B": ("""Float or sink?
Linh did an experiment with a bowl of water. She put in a stone, a leaf and an apple.
First, she predicted the results. ‘The stone will sink. The leaf and the apple will float,’ she said.
The stone sank to the bottom. The leaf floated. The apple floated too! Why? Because it has air inside.
Linh sometimes does experiments at home. She never forgets to clean up after them.""",
        [("mc", "What did Linh use for her experiment?", "a bowl of water", "a glass of milk", "a box of sand"),
         ("ty", "How many things did she put in the water? Type a number.", "three|3", "a stone, a leaf and an apple"),
         ("mc", "What happened to the stone?", "It sank.", "It floated.", "It broke."),
         ("ty", "Why did the apple float? Because it has ___ inside.", "air", "Because it has air inside."),
         ("mc", "What did Linh do first?", "She predicted the results.", "She ate the apple.", "She cleaned up."),
         ("ty", "Linh ___ forgets to clean up. Type the word that means not at any time.", "never", "She never forgets to clean up.")]),
    "W": [("Write ONE sentence about how often you do something. Use always, usually, sometimes or never.", [("uses a frequency word before the verb", "\\b(always|usually|often|sometimes|never)\\s+[a-z]+")], "I usually walk to school."),
          ("Write about a picture with a hidden animal. Say where it is and why it is hard to see. Use it or them. Write 3 or 4 sentences.",
           [("says where the animal is", "\\b(on|in|under|behind|next to)\\b"), ("explains why it is hard to see (because)", "\\bbecause\\b"),
            ("uses it or them", "\\b(it|them)\\b"), ("uses capital letters and full stops", "[A-Z][^.!?]*[.!?]")],
           "There is a green frog on a green leaf. It is hard to see because it is the same colour as the leaf. Can you find it?")]},
5: {"A": ("""The pencil helper
Omar's little brother couldn't hold a pencil well. His hand always hurt.
Omar wanted to help him. He hoped to make a better pencil. First, he drew a design with a pen.
He put a soft ball on the pencil. ‘I use the ball to hold it,’ said his brother. ‘It doesn't hurt now!’
Omar thinks his invention is useful. His teacher agrees with him. The class wants to make more.""",
        [("mc", "What was the brother's problem?", "He couldn't hold a pencil well.", "He lost his pencil.", "He couldn't read."),
         ("ty", "What did Omar want to do? He wanted to ___ his brother.", "help", "Omar wanted to help him."),
         ("mc", "What did Omar draw his design with?", "a pen", "a pencil", "a crayon"),
         ("ty", "What did Omar put on the pencil? A soft ___.", "ball", "He put a soft ball on the pencil."),
         ("mc", "Who agrees with Omar?", "his teacher", "his brother", "nobody"),
         ("ty", "The brother uses the ball ___ hold the pencil. Type one word.", "to", "I use the ball to hold it.")]),
    "B": ("""Bottle garden
There is a lot of plastic in our school bins. Many bottles go to the bin every day.
Our class had an idea. We used old bottles to make a garden! We cut the bottles with scissors and filled them with soil.
Some bottles have flowers. Other bottles have beans. We water them every morning.
‘I think it is a great invention,’ said Linh. ‘I agree,’ said Tam. ‘And we hope to make a bigger one next year.’""",
        [("mc", "What is in the school bins?", "a lot of plastic", "a lot of paper", "a lot of food"),
         ("ty", "What did the class make? A bottle ___.", "garden", "We used old bottles to make a garden!"),
         ("mc", "What did they cut the bottles with?", "scissors", "a knife", "their hands"),
         ("ty", "What grows in some bottles? Type one word: flowers or beans.", "flowers|beans", "Some bottles have flowers. Other bottles have beans."),
         ("mc", "When do they water the garden?", "every morning", "every evening", "on Fridays"),
         ("ty", "What does Tam hope? To make a ___ one next year.", "bigger", "we hope to make a bigger one next year")]),
    "W": [("Write ONE sentence about what you use something for. Use to + verb.", [("says what a thing is for with to + verb", "\\b(use|used|uses)\\b.*\\bto\\s+[a-z]+")], "I use a torch to see in the dark."),
          ("Plan an invention. Say what it is, what it does and why you want to make it. Write 3 or 4 sentences.",
           [("says what the invention is", "\\b(invention|invent|it is|called)\\b"), ("says what it does", "\\b(can|helps|makes|carries|opens|cleans)\\b"),
            ("gives a reason with because", "\\bbecause\\b"), ("uses capital letters and full stops", "[A-Z][^.!?]*[.!?]")],
           "My invention is a bag that can walk. It carries my books to school. I want to make it because my bag is very heavy.")]},
6: {"A": ("""The big footprint
Long ago, about 100 million years ago, a dinosaur walked by a lake. It left a footprint in the mud.
Last year a girl found the footprint. It was as big as a car tyre! Scientists came to see it.
‘This dinosaur was a herbivore,’ said a scientist. ‘It couldn't run fast, but it could walk a long way.’
Now the footprint is in the town museum. Both the girl and her dad are very proud.""",
        [("mc", "When did the dinosaur walk by the lake?", "about 100 million years ago", "last year", "100 years ago"),
         ("ty", "Where did the dinosaur leave its footprint? In the ___.", "mud", "It left a footprint in the mud."),
         ("mc", "How big was the footprint?", "as big as a car tyre", "as big as a house", "as small as a hand"),
         ("ty", "What did the dinosaur eat? It was a ___.", "herbivore", "This dinosaur was a herbivore."),
         ("mc", "What could the dinosaur do?", "walk a long way", "run fast", "fly"),
         ("ty", "Where is the footprint now? In the town ___.", "museum", "Now the footprint is in the town museum.")]),
    "B": ("""Rex the toy dinosaur
Omar has a toy dinosaur called Rex. It is the biggest toy in his room. It is green with orange spots.
Rex is very old. It was his dad's toy thirty years ago. Dad couldn't sleep without it!
Last week Rex's tail broke. Omar and Dad fixed it together. First, they found the broken piece. Then they used glue.
Now Rex is as good as new. ‘Both of us love Rex,’ says Omar.""",
        [("mc", "What is Rex?", "a toy dinosaur", "a real dinosaur", "a dog"),
         ("ty", "Rex is the ___ toy in Omar's room. Type one word.", "biggest", "It is the biggest toy in his room."),
         ("mc", "Whose toy was Rex thirty years ago?", "Omar's dad's", "Omar's grandma's", "Omar's teacher's"),
         ("ty", "What broke last week? Rex's ___.", "tail", "Last week Rex's tail broke."),
         ("mc", "What did they use to fix Rex?", "glue", "tape", "string"),
         ("ty", "Now Rex is as good ___ new. Type one word.", "as", "Now Rex is as good as new.")]),
    "W": [("Write ONE sentence about what a dinosaur could or couldn't do.", [("uses could or couldn't + verb", "\\b(could|couldn't|could not)\\s+[a-z]+")], "Some dinosaurs could swim."),
          ("Describe an imaginary dinosaur. Give it a name, say what it looks like and compare it with another animal. Write 3 or 4 sentences.",
           [("gives the dinosaur a name", "\\b(called|name|is)\\b"), ("describes it with describing words", "\\b(big|small|long|tall|green|red|fierce|gentle|enormous|tiny)\\b"),
            ("compares it (-er than, the -est, as … as)", "\\b(\\w+er than|the \\w+est|as \\w+ as|more \\w+ than|the most)\\b"), ("uses capital letters and full stops", "[A-Z][^.!?]*[.!?]")],
           "My dinosaur is called Ziggy. It is green and has a very long tail. It is taller than a giraffe. It could eat leaves from the top of the trees.")]},
7: {"A": ("""The code in the lunch box
On Monday, Tam found a note in his lunch box. It said: 8-9 20-1-13.
‘Have you ever seen a code like this?’ he asked Linh. ‘Yes, I have!’ she said. ‘A is 1, B is 2.’
First, they wrote the alphabet. Then they found the letters. The message said HI TAM.
‘Who wrote it?’ asked Tam. Linh smiled. ‘I can't tell you,’ she said. But she had two small blue stars on her bag, and so did the note!""",
        [("mc", "Where did Tam find the note?", "in his lunch box", "in his bag", "on his desk"),
         ("ty", "When did Tam find the note? Type the day.", "Monday|on Monday", "On Monday, Tam found a note."),
         ("mc", "In the code, what number is A?", "1", "2", "26"),
         ("ty", "What did the message say? Type the two words.", "hi tam", "The message said HI TAM."),
         ("mc", "What did they do first?", "They wrote the alphabet.", "They found the letters.", "They asked the teacher."),
         ("ty", "What was on Linh's bag? Two small blue ___.", "stars", "two small blue stars on her bag")]),
    "B": ("""The fair share
Grandma gave three oranges to Omar and his two sisters. ‘Share them,’ she said.
Omar took one orange and gave it to his big sister. Then he gave one to his little sister.
‘And the last one is for me,’ he said. Everyone was happy. It was fair.
The next day Grandma gave them one big cake. ‘How can we share it?’ asked the little sister. ‘Let's cut it into three pieces,’ said Omar.""",
        [("mc", "How many oranges did Grandma give?", "three", "two", "one"),
         ("ty", "Who did Omar give the first orange to? His big ___.", "sister", "gave it to his big sister"),
         ("mc", "Who got the last orange?", "Omar", "Grandma", "the little sister"),
         ("ty", "Was the sharing fair? Type yes or no.", "yes", "Everyone was happy. It was fair."),
         ("mc", "What did Grandma give the next day?", "one big cake", "three cakes", "more oranges"),
         ("ty", "How many pieces will they cut? Type a word or a number.", "three|3", "Let's cut it into three pieces.")]),
    "W": [("Write ONE question to ask a friend about an experience. Start with Have you ever …?", [("a question with Have you ever + past participle", "^\\s*have you ever\\s+\\w+")], "Have you ever ridden a horse?"),
          ("Write instructions for a secret code game. Use First, Next, Then and Finally. Write 3 or 4 sentences.",
           [("starts with First", "\\bfirst\\b"), ("uses Next or Then for the middle steps", "\\b(next|then)\\b"), ("ends with Finally", "\\bfinally\\b"), ("each step starts with a verb", "(^|[.!]\\s*)(first|next|then|finally)?,?\\s*[a-z]+\\b")],
           "First, write the alphabet. Next, write a number under each letter. Then write your message in numbers. Finally, give it to a friend.")]},
8: {"A": ("""A healthy morning
Linh always wakes up at six o'clock. Before breakfast, she drinks a glass of water.
For breakfast, she eats eggs and an apple. She won't eat sweets in the morning. ‘They are bad for my teeth,’ she says.
After breakfast, she brushes her teeth for two minutes. Then she walks to school with her brother.
‘Shall I carry your bag?’ he asks. ‘No, thank you,’ says Linh. ‘I'm strong!’""",
        [("mc", "When does Linh wake up?", "at six o'clock", "at eight o'clock", "at seven o'clock"),
         ("ty", "What does Linh drink before breakfast? A glass of ___.", "water", "she drinks a glass of water"),
         ("mc", "What does Linh eat for breakfast?", "eggs and an apple", "sweets and bread", "rice and soup"),
         ("ty", "How long does she brush her teeth? For two ___.", "minutes", "she brushes her teeth for two minutes"),
         ("mc", "Who does Linh walk to school with?", "her brother", "her mum", "her friend"),
         ("ty", "What does her brother offer? ___ I carry your bag? Type one word.", "Shall", "‘Shall I carry your bag?’ he asks.")]),
    "B": ("""Our healthy week plan
Next week our class will try a healthy plan. On Monday, we'll walk around the park. On Wednesday, we'll play football.
Every day we'll eat fruit at break. We won't drink fizzy drinks.
Our teacher will help us. She'll put a star on the wall for every healthy day.
Tam says, ‘I'll go to bed at eight o'clock every night. Sleep is important for your brain!’""",
        [("mc", "When will the class try the plan?", "next week", "last week", "today"),
         ("ty", "What will they do on Wednesday? They'll play ___.", "football", "On Wednesday, we'll play football."),
         ("mc", "What will they eat at break?", "fruit", "sweets", "chips"),
         ("ty", "What won't they drink? ___ drinks. Type one word.", "fizzy", "We won't drink fizzy drinks."),
         ("mc", "What will the teacher put on the wall?", "a star", "a photo", "a plan"),
         ("ty", "What time will Tam go to bed? At ___ o'clock.", "eight|8", "I'll go to bed at eight o'clock.")]),
    "W": [("Write ONE offer to help a friend. Start with Shall I …?", [("an offer with Shall I + verb", "^\\s*shall i\\s+[a-z]+")], "Shall I help you with your homework?"),
          ("Write your plan for a healthy weekend. Say what you will do and one thing you won't do. Write 3 or 4 sentences.",
           [("says what the writer will do (will / 'll)", "\\b(will|'ll|’ll)\\b"), ("says one thing the writer won't do", "\\b(won't|won’t|will not)\\b"),
            ("names a day or time", "\\b(saturday|sunday|morning|afternoon|evening|night)\\b"), ("uses capital letters and full stops", "[A-Z][^.!?]*[.!?]")],
           "On Saturday I'll ride my bike in the park. On Sunday morning I'll help my mum cook vegetables. I won't play computer games all day.")]},
9: {"A": ("""Robo at the library
Our town library has a new robot. Its name is Robo. It is shorter than me, and it has a screen for a face.
Robo can find books. You say the name of the book, and Robo goes to the shelf. It is faster than the librarian!
Some children love Robo. Other children are a little scared of it.
Will Robo read stories one day? ‘Yes, it will,’ says the librarian. ‘Next month!’""",
        [("mc", "Where is the new robot?", "at the town library", "at school", "in a hospital"),
         ("ty", "What does Robo have for a face? A ___.", "screen", "it has a screen for a face"),
         ("mc", "What can Robo do?", "find books", "cook dinner", "drive a car"),
         ("ty", "Robo is ___ than the librarian. Type one word.", "faster", "It is faster than the librarian!"),
         ("mc", "How do other children feel?", "a little scared", "very angry", "sleepy"),
         ("ty", "When will Robo read stories? Next ___.", "month", "Next month!")]),
    "B": ("""The robot café
In a café in Tokyo, robots serve the food. The menu has rice, noodles and soup.
‘How much rice would you like?’ asks the robot. ‘How many bowls of soup?’
The robots are the most popular thing in the café. More than five hundred people come every day.
The robots never get tired. But they can't make jokes. The people still do that!""",
        [("mc", "Where is the café?", "in Tokyo", "in Hanoi", "in London"),
         ("ty", "Who serves the food? Type one word.", "robots|the robots", "robots serve the food"),
         ("mc", "What is on the menu?", "rice, noodles and soup", "pizza and chips", "cake and tea"),
         ("ty", "How many people come every day? More than five ___.", "hundred", "More than five hundred people"),
         ("mc", "What can't the robots do?", "make jokes", "serve food", "carry soup"),
         ("ty", "The robots are the ___ popular thing in the café. Type one word.", "most", "The robots are the most popular thing in the café.")]),
    "W": [("Write ONE question about robots in the future. Start with Will …?", [("a future question with Will + verb", "^\\s*will\\s+\\w+\\s+\\w+")], "Will robots drive our cars?"),
          ("Write instructions for a robot to make a sandwich. Use First, Then, Next and Finally. Write 4 or 5 sentences.",
           [("starts with First", "\\bfirst\\b"), ("uses Then or Next", "\\b(then|next)\\b"), ("ends with Finally", "\\bfinally\\b"), ("uses food words", "\\b(bread|cheese|egg|tomato|butter|plate|knife)\\b")],
           "First, take two pieces of bread. Then put butter on the bread. Next, add cheese and tomato. Finally, put the sandwich on a plate.")]},
}
