# -*- coding: utf-8 -*-
"""Camday ESL Stage 1 (ages 5–6). Original texts and questions written by the Camday teaching team.
Pictures are Camday's own drawings (web/art1.js): '@name' in the third field of a word line. Very short texts, mostly
listening and tap-the-picture questions; the app reads every question aloud for this stage."""
from ekit import parse

UNITS = [
("Hello, School!", "Listening and speaking", "Saying hello, our names, and the things in our classroom.", parse("""
L 1.1 | Hello, friends! | Say hello and goodbye, and say your name.
W hello | what you say when you meet someone | @hello
W goodbye | what you say when you go | @goodbye
W boy | a young child who will be a man | @boy
W girl | a young child who will be a woman | @girl
W friend | someone you like to play with | @friend
W teacher | the person who helps you learn at school | @teacher
G I am… / My name is… | Say ‘I am’ or ‘my name is’ and then your name. | I am Ali. / My name is Mia.
g I ___ Sam. | am | is, are | I am…
g My ___ is Zara. | name | names, nam | My name is…
g ___ am Leo. | I | My, Me | I am…
g ___ name is Ana. | My | I, Me | My name is…
g Hello! I ___ Kim. | am | is, are | I am…
g I am a ___. | girl | girls, a girl | One girl: a girl.
g I am a ___. | boy | boys, an boy | One boy: a boy.
T Hello, Ben! | dialogue
> Mia: Hello! My name is Mia.
> Ben: Hello, Mia! I am Ben.
> Mia: Is she your teacher?
> Ben: Yes. She is Miss Rose.
> Mia: Goodbye, Ben!
> Ben: Goodbye, Mia!
q What is the girl's name? | Mia | Ben, Rose | My name is Mia.
q What is the boy's name? | Ben | Mia, Sam | I am Ben.
q Who is Miss Rose? | the teacher | a girl, a friend | She is Miss Rose, the teacher.
q What do they say at the end? | Goodbye! | Hello!, Thank you! | They say goodbye.
q What does Mia say first? | Hello! | Goodbye!, Yes. | Mia says hello.
t The boy is Ben. | T | I am Ben.
t Miss Rose is a girl in the class. | F | She is the teacher.
t Mia says goodbye at the end. | T | Goodbye, Ben!
o My name is Mia.
o I am Ben.
o Hello, Mia!
s hello | helo, hallo
s girl | gril, gerl
s boy | bou, boi
s friend | frend, freind
s teacher | techer, teecher

L 1.2 | My classroom | Name things in the classroom and say ‘I can see a…’.
W pencil | you write and draw with it | @pencil
W book | it has pages with words and pictures | @book
W bag | you carry your things in it | @bag
W crayon | you colour pictures with it | @crayon
W ruler | you draw straight lines with it | @ruler
W chair | you sit on it | @chair
G I can see a… | Say ‘I can see a’ and the thing you see. | I can see a book. / I can see a red crayon.
g I can ___ a pencil. | see | sees, seeing | I can see…
g I ___ see a bag. | can | cans, is | I can see…
g I can see ___ chair. | a | an, two | One chair: a chair.
g I can see a ___. | ruler | rulers, ruler's | One thing: a ruler.
g ___ can see a book. | I | My, Me | I can see…
g I can see a blue ___. | bag | bags, bages | a blue bag.
g I can see ___ book. | a | an, the books | One book: a book.
T In my classroom | description
> This is my classroom.
> I can see a big table.
> I can see a red chair.
> I can see a book and a pencil.
> My bag is green.
q What colour is the chair? | red | green, blue | I can see a red chair.
q Is the table big or small? | big | small, long | I can see a big table.
q What colour is the bag? | green | red, yellow | My bag is green.
q What can you see with the book? | a pencil | a crayon, a ruler | a book and a pencil.
q Where are we? | in the classroom | in the garden, at home | This is my classroom.
t The bag is green. | T | My bag is green.
t The chair is blue. | F | It is a red chair.
t I can see a pencil. | T | a book and a pencil.
o I can see a book.
o My bag is green.
o This is my classroom.
s pencil | pensil, pencel
s book | bok, buk
s chair | chare, chiar
s ruler | ruller, rular
s crayon | crayen, creyon
""")),

("My Family", "Listening and reading", "The people in our family and the food we like to eat at home.", parse("""
L 2.1 | My family | Name family members and say ‘This is my…’.
W mother | your mum | @mother
W father | your dad | @father
W sister | a girl in your family | @sister
W brother | a boy in your family | @brother
W baby | a very small child | @baby
W grandma | your mum's or dad's mum | @grandma
G This is my… | Say ‘This is my’ and the person. | This is my mother. / This is my baby brother.
g This ___ my sister. | is | am, are | This is…
g ___ is my father. | This | These, I | This is…
g This is ___ grandma. | my | I, me | This is my…
g This is my ___. | brother | brothers, bruther | one brother.
g ___ is my baby. | This | My, I | This is…
g This is my ___. (your mum) | mother | father, brother | Your mum is your mother.
g This is my ___. (your dad) | father | mother, sister | Your dad is your father.
T My family | description
> This is my family.
> This is my mother. She is tall.
> This is my father. He is funny.
> This is my sister, Lily.
> And this is our baby. He is sleeping.
q Who is tall? | the mother | the father, the baby | My mother is tall.
q Who is funny? | the father | the mother, Lily | My father is funny.
q What is the sister's name? | Lily | Mia, Rose | This is my sister, Lily.
q What is the baby doing? | sleeping | eating, running | He is sleeping.
q Who do we meet? | a family | a class, a teacher | This is my family.
t The father is funny. | T | He is funny.
t The sister is called Lily. | T | My sister, Lily.
t The baby is running. | F | The baby is sleeping.
o This is my mother.
o This is my sister.
o He is funny.
s mother | muther, mothr
s father | farther, fathr
s sister | sistor, sisster
s baby | babby, bayby
s brother | bruther, brothr

L 2.2 | Food at home | Name food and say ‘I like…’ and ‘I don't like…’.
W apple | a round fruit, red or green | @apple
W banana | a long yellow fruit | @banana
W bread | you make toast and sandwiches with it | @bread
W milk | a white drink from cows | @milk
W egg | hens lay it; you can cook it | @egg
W rice | small white grains you cook and eat | @rice
G I like… / I don't like… | Say ‘I like’ for food you enjoy. Say ‘I don't like’ for food you do not enjoy. | I like apples. / I don't like eggs.
g I ___ bananas. 😀 | like | likes, liking | I like…
g I ___ like milk. 🙁 | don't | not, no | I don't like…
g I like ___. | apples | apple, an apples | Many apples: apples.
g ___ like bread. | I | My, Me | I like…
g I don't ___ eggs. | like | likes, liked | I don't like…
g I ___ rice. 😀 | like | don't like, likes | A happy face: I like.
g I ___ bananas. 🙁 | don't like | like, likes | A sad face: I don't like.
T Lunch with Grandma | story
> It is lunch time.
> Grandma has rice and eggs.
> Sam likes rice.
> Sam does not like eggs.
> He has a banana and a cup of milk.
> Yum!
q What time is it? | lunch time | bed time, play time | It is lunch time.
q What does Grandma have? | rice and eggs | bread and milk, apples | Grandma has rice and eggs.
q What does Sam not like? | eggs | rice, bananas | Sam does not like eggs.
q What fruit does Sam have? | a banana | an apple, a pear | He has a banana.
q What does Sam drink? | milk | water, juice | a cup of milk.
t Sam likes rice. | T | Sam likes rice.
t Sam likes eggs. | F | Sam does not like eggs.
t Sam has a cup of milk. | T | a cup of milk.
o I like apples.
o I don't like eggs.
o Sam likes rice.
s apple | aple, appel
s banana | bananna, banan
s bread | bred, braed
s milk | milc, mlik
s egg | eg, egk
""")),

("Let's Play", "Speaking and listening", "Toys and games, and where things are: in, on and under.", parse("""
L 3.1 | My toys | Name toys and ask ‘Is it a…?’.
W ball | a round toy you kick or throw | @ball
W kite | it flies in the wind on a long string | @kite
W doll | a toy that looks like a small person | @doll
W car | a toy that has four wheels | @car
W teddy | a soft toy bear | @teddy
W blocks | you build towers with them | @blocks
G Is it a…? Yes, it is. / No, it isn't. | Ask ‘Is it a…?’. Say ‘Yes, it is’ or ‘No, it isn't’. | Is it a ball? Yes, it is. / Is it a car? No, it isn't. It's a kite.
g ___ it a kite? | Is | Are, Am | Is it a…?
g Is it a ball? Yes, it ___. | is | isn't, are | Yes, it is.
g Is it a doll? No, it ___. | isn't | is, aren't | No, it isn't.
g Is ___ a car? | it | he, I | Is it a…?
g It's a ___. | teddy | teddys, teddies | one teddy: a teddy.
g Is it ___ ball? | a | an, two | one ball: a ball.
g No, it isn't. ___ a kite. | It's | Is, Its | It's = it is.
T What is in the box? | dialogue
> Dad: Look! A box for you.
> Ana: Is it a doll?
> Dad: No, it isn't.
> Ana: Is it a ball?
> Dad: No, it isn't. Look!
> Ana: Oh! It's a kite! Thank you!
q Who has the box? | Dad | Ana, Grandma | Dad says: a box for you.
q What does Ana ask first? | Is it a doll? | Is it a ball?, Is it a car? | Her first question: Is it a doll?
q Is it a ball? | No, it isn't. | Yes, it is., I like it. | Dad says: No, it isn't.
q What is in the box? | a kite | a doll, a ball | It's a kite!
q What does Ana say at the end? | Thank you! | Goodbye!, Hello! | Ana says thank you.
t It is a doll. | F | It is a kite.
t Ana says thank you. | T | Thank you!
t The box is for Ana. | T | A box for you.
o Is it a ball?
o It's a kite!
o No, it isn't.
s ball | bal, boll
s kite | kit, kyte
s doll | dol, dool
s teddy | tedy, teddie
s blocks | bloks, blokcs

L 3.2 | Where is the duck? | Say where things are with ‘in’, ‘on’ and ‘under’.
W in | inside something | @in
W on | on top of something | @on
W under | below something | @under
W box | a thing you put toys in | @box
W bed | you sleep in it | @bed
W table | you eat and work at it | @table
G in / on / under | Use ‘in’, ‘on’ and ‘under’ to say where something is. | The duck is in the box. / The cat is under the table.
g The duck is ___ the box. (inside) | in | on, under | Inside: in.
g The ball is ___ the bed. (below) | under | in, on | Below: under.
g The book is ___ the table. (on top) | on | in, under | On top: on.
g The teddy is ___ the bed. (on top) | on | under, in | On top: on.
g The cat is ___ the table. (below) | under | on, in | Below: under.
g The car is ___ the box. (inside) | in | on, under | Inside: in.
g ___ is the duck? | Where | What, Who | We ask: Where is…?
T Where is Duck? | story
> Where is Duck?
> Is Duck in the box? No.
> Is Duck on the bed? No.
> Is Duck under the table? Yes!
> Hello, Duck!
q Is Duck in the box? | No | Yes, I don't know | Is Duck in the box? No.
q Is Duck on the bed? | No | Yes, I don't know | Is Duck on the bed? No.
q Where is Duck? | under the table | in the box, on the bed | Under the table? Yes!
q What do we say to Duck? | Hello, Duck! | Goodbye, Duck!, Thank you! | Hello, Duck!
q Who are we looking for? | Duck | Cat, Teddy | Where is Duck?
t Duck is in the box. | F | Duck is under the table.
t Duck is under the table. | T | Yes!
t Duck is on the bed. | F | Is Duck on the bed? No.
o The duck is in the box.
o Where is the duck?
o The cat is under the table.
s under | undr, undar
s table | tabel, tabl
s bed | bedd, bad
s box | boks, bocs
""")),

("Colours and Clothes", "Reading and speaking", "Colours all around us and the clothes we wear.", parse("""
L 4.1 | Colours | Name colours and say ‘It is…’.
W red | the colour of a strawberry | @red
W blue | the colour of the sky on a sunny day | @blue
W yellow | the colour of a banana | @yellow
W green | the colour of grass | @green
W pink | a light red colour | @pink
W orange | the colour of an orange | @orange
G It is… | Say ‘It is’ and the colour. | The sun is yellow. / It is red.
g The grass ___ green. | is | am, are | The grass is…
g It ___ blue. | is | am, are | It is…
g The banana is ___. | yellow | blue, pink | Bananas are yellow.
g The sky is ___. | blue | red, orange | The sky is blue.
g ___ is red. | It | I, My | It is…
g The leaf is ___. | green | pink, blue | A leaf is green.
g The orange is ___. | orange | green, blue | An orange is orange!
T My paints | description
> I have got six paints.
> Red, blue and yellow.
> Green, pink and orange.
> I paint a big yellow sun.
> I paint a green tree.
> Look! It is a picture of my garden.
q How many paints are there? | six | two, ten | I have got six paints.
q What colour is the sun? | yellow | red, blue | a big yellow sun.
q What colour is the tree? | green | pink, orange | a green tree.
q What is the picture of? | my garden | my school, my bed | It is a picture of my garden.
q Is the sun big or small? | big | small, long | a big yellow sun.
t The sun is yellow. | T | a big yellow sun.
t The tree is pink. | F | It is a green tree.
t There are six paints. | T | six paints.
o The sun is yellow.
o I paint a green tree.
o It is red.
s yellow | yelow, yello
s green | gren, grean
s blue | blu, bleu
s orange | orenge, oranje
s pink | pinc, pnik

L 4.2 | My clothes | Name clothes and say ‘I am wearing…’.
W hat | you wear it on your head | @hat
W shoes | you wear them on your feet | @shoes
W dress | a girl's clothes in one piece, from top to knees | @dress
W T-shirt | a top with short arms | @tshirt
W socks | you wear them on your feet, in your shoes | @socks
W coat | you wear it over your clothes when it is cold | @coat
G I am wearing… | Say ‘I am wearing’ and the clothes. | I am wearing a hat. / I am wearing red shoes.
g I am ___ a coat. | wearing | wear, wears | I am wearing…
g I ___ wearing a dress. | am | is, are | I am wearing…
g I am wearing a ___. (on your head) | hat | shoes, socks | You wear a hat on your head.
g I am wearing ___. (on your feet) | shoes | a hat, a coat | Shoes go on your feet.
g I am wearing ___ T-shirt. | a | an, two | One T-shirt: a T-shirt.
g ___ am wearing socks. | I | My, Me | I am wearing…
g It is cold. I am wearing a ___. | coat | T-shirt, hat | It is cold: a coat.
T Rain! | story
> It is raining.
> Leo is wearing a blue coat.
> He is wearing a yellow hat.
> He is wearing big red boots.
> Splash! Leo loves the rain.
q What is the weather? | It is raining. | It is sunny., It is snowing. | It is raining.
q What colour is Leo's coat? | blue | yellow, red | a blue coat.
q What colour is the hat? | yellow | blue, green | a yellow hat.
q What colour are the boots? | red | blue, yellow | big red boots.
q How does Leo feel about the rain? | He loves it. | He is sad., He is cold. | Leo loves the rain.
t Leo is wearing a blue coat. | T | a blue coat.
t The hat is red. | F | The hat is yellow.
t Leo loves the rain. | T | Leo loves the rain.
o I am wearing a hat.
o Leo loves the rain.
o It is raining.
s shoes | shose, shooz
s dress | dres, dreas
s socks | soks, socs
s coat | cote, caot
s hat | het, haat
""")),

("On the Farm", "Listening and reading", "Animals on the farm, the sounds they make and what they can do.", parse("""
L 5.1 | Farm animals | Name farm animals and say ‘It's a…’.
W cow | a big farm animal that gives us milk | @cow
W hen | a farm bird that lays eggs | @hen
W duck | a bird that swims and says quack | @duck
W sheep | a farm animal with soft wool | @sheep
W pig | a pink farm animal with a curly tail | @pig
W horse | a big animal you can ride | @horse
G What is it? It's a… | Ask ‘What is it?’. Say ‘It's a’ and the animal. | What is it? It's a cow. / It's a pig.
g ___ is it? | What | Who, Where | What is it?
g What is it? It's ___ hen. | a | an, two | one hen: a hen.
g It's a ___. (it says moo) | cow | pig, duck | A cow says moo.
g It's a ___. (it says quack) | duck | hen, sheep | A duck says quack.
g It's a ___. (it says oink) | pig | cow, horse | A pig says oink.
g What ___ it? | is | are, am | What is it?
g ___ a sheep. | It's | Its, Is | It's = it is.
T Who says moo? | poem
> Who says moo? The cow!
> Who says quack? The duck!
> Who says oink? The pig!
> Who says baa? The sheep!
> And who says cock-a-doodle-doo? Not me!
q Who says moo? | the cow | the pig, the duck | The cow says moo.
q Who says quack? | the duck | the hen, the sheep | The duck says quack.
q Who says baa? | the sheep | the cow, the horse | The sheep says baa.
q What does the pig say? | oink | baa, moo | Who says oink? The pig!
q How many animal sounds are in the poem? | five | two, ten | moo, quack, oink, baa, cock-a-doodle-doo.
t The cow says moo. | T | Who says moo? The cow!
t The duck says baa. | F | The duck says quack.
t The pig says oink. | T | Who says oink? The pig!
o It's a cow.
o What is it?
o The duck says quack.
s sheep | shep, sheap
s horse | hors, horce
s duck | duk, dukc
s pig | pigg, pik
s cow | caw, kow

L 5.2 | Animals can… | Say what animals can and can't do.
W run | move fast on your legs | @run
W jump | go up into the air from the ground | @jump
W swim | move in water | @swim
W fly | move in the air, like a bird | @fly
W eat | put food in your mouth | @eat
W sleep | close your eyes and rest at night | @sleep
G can / can't | Say ‘can’ when an animal is able to do it. Say ‘can't’ when it is not able to do it. | A duck can swim. / A pig can't fly.
g A duck ___ swim. | can | can't, cans | Ducks swim.
g A pig ___ fly. | can't | can, cans | Pigs do not fly.
g A horse can ___. | run | fly, swims | Horses run fast.
g A bird ___ fly. | can | can't, cans | Birds fly.
g A cow ___ jump very high. | can't | can, cans | Cows do not jump high.
g A fish can ___. | swim | fly, run | Fish swim.
g I ___ jump! | can | cans, cant | I can jump.
T Duck can swim | story
> Hen can run, but she can't swim.
> Pig can eat, but he can't fly.
> Duck can run.
> Duck can fly.
> And Duck can swim. Splash!
q Can Hen swim? | No, she can't. | Yes, she can., She can fly. | Hen can't swim.
q What can Pig do? | eat | fly, swim | Pig can eat.
q Can Pig fly? | No, he can't. | Yes, he can., He can swim. | Pig can't fly.
q Who can swim? | Duck | Hen, Pig | Duck can swim.
q What sound does the water make? | Splash! | Moo!, Quack! | Splash!
t Duck can fly. | T | Duck can fly.
t Hen can swim. | F | She can't swim.
t Pig can eat. | T | Pig can eat.
o A duck can swim.
o A pig can't fly.
o I can jump.
s jump | jamp, jumpe
s swim | swimm, swin
s sleep | slep, sleap
s run | runn, ran
""")),

("Me and My Senses", "Speaking and reading", "Our body, our five senses and words that tell us what things are like.", parse("""
L 6.1 | My body | Name parts of the body and say ‘I … with my…’.
W eyes | you see with them | @eyes
W ears | you hear with them | @ears
W nose | you smell with it | @nose
W mouth | you eat and talk with it | @mouth
W hands | you hold things and clap with them | @hands
W feet | you walk and jump on them | @feet
G I see with my eyes | Say what you do and what you do it with: ‘I see with my eyes.’ | I hear with my ears. / I smell with my nose.
g I see with my ___. | eyes | ears, nose | You see with your eyes.
g I hear with my ___. | ears | eyes, feet | You hear with your ears.
g I smell with my ___. | nose | mouth, hands | You smell with your nose.
g I clap with my ___. | hands | feet, ears | You clap with your hands.
g I walk on my ___. | feet | hands, eyes | You walk on your feet.
g I eat with my ___. | mouth | nose, ears | You eat with your mouth.
g I see ___ my eyes. | with | on, in | I see with my eyes.
T Clap and stamp | song
> Clap, clap, clap your hands.
> Stamp, stamp, stamp your feet.
> Touch your nose and touch your ears.
> Open your eyes. Now sit down!
q What do you clap? | your hands | your feet, your ears | Clap your hands.
q What do you stamp? | your feet | your hands, your nose | Stamp your feet.
q What do you touch? | your nose and ears | your feet, your bag | Touch your nose and touch your ears.
q What do you open? | your eyes | your mouth, the door | Open your eyes.
q What do you do at the end? | sit down | stand up, run | Now sit down!
t You stamp your hands. | F | You stamp your feet.
t You touch your nose. | T | Touch your nose.
t At the end you sit down. | T | Now sit down!
o I see with my eyes.
o Clap your hands.
o Stamp your feet.
s eyes | eys, ayes
s nose | noze, nos
s mouth | mouf, moth
s hands | hans, handz
s feet | fiet, feat

L 6.2 | Big and small | Say what things are like: big, small, hot, cold, loud, quiet.
W big | not small | @big
W small | not big | @small
W hot | like the sun in summer | @hot
W cold | like ice and snow | @cold
W loud | a sound that is very easy to hear, like a drum | @loud
W quiet | a sound that is very soft, like a mouse | @quiet
G It is… (big / small / hot / cold) | Say ‘It is’ and a describing word. | The elephant is big. / The ice is cold.
g The elephant is ___. | big | small, quiet | Elephants are big.
g The mouse is ___. | small | big, loud | Mice are small.
g The sun is ___. | hot | cold, small | The sun is hot.
g The ice is ___. | cold | hot, loud | Ice is cold.
g The drum is ___. | loud | quiet, small | Drums are loud.
g The mouse is ___. Shh! | quiet | loud, hot | Mice are quiet.
g The soup ___ hot. | is | am, are | The soup is…
T Elephant and Mouse | story
> Elephant is big. Mouse is small.
> Elephant is loud. STOMP, STOMP!
> Mouse is quiet. Tip, tip, tip.
> They are good friends.
> They eat a cold ice cream on a hot day.
q Who is big? | Elephant | Mouse, the ice cream | Elephant is big.
q Who is quiet? | Mouse | Elephant, the drum | Mouse is quiet.
q What sound does Elephant make? | STOMP, STOMP! | Tip, tip, tip., Shh! | Elephant is loud. STOMP!
q What do they eat? | a cold ice cream | a hot soup, an apple | a cold ice cream.
q Are they friends? | Yes, they are. | No, they aren't., I don't know. | They are good friends.
t Mouse is small. | T | Mouse is small.
t Elephant is quiet. | F | Elephant is loud.
t The day is hot. | T | on a hot day.
o The ice is cold.
o Elephant is big.
o The drum is loud.
s small | smal, smoll
s cold | coald, colt
s quiet | quite, qiet
s loud | lowd, laud
s big | bigg, bik
""")),
]

# the lesson's sentence pattern said with three pictures in the video (picture, sentence)
PATTERN = {
    "1.1": [("boy", "Hello! I am Ben."), ("girl", "Hello! My name is Mia."), ("teacher", "Hello! I am Miss Rose.")],
    "1.2": [("pencil", "I can see a pencil."), ("bag", "I can see a bag."), ("chair", "I can see a chair.")],
    "2.1": [("mother", "This is my mother."), ("father", "This is my father."), ("baby", "This is my baby brother.")],
    "2.2": [("apple", "I like apples."), ("banana", "I like bananas."), ("egg", "I don't like eggs.")],
    "3.1": [("ball", "Is it a ball? Yes, it is."), ("car", "Is it a kite? No, it isn't. It's a car."), ("teddy", "Is it a teddy? Yes, it is.")],
    "3.2": [("in", "The duck is in the box."), ("on", "The duck is on the box."), ("under", "The duck is under the table.")],
    "4.1": [("red", "It is red."), ("blue", "It is blue."), ("yellow", "It is yellow.")],
    "4.2": [("hat", "I am wearing a hat."), ("coat", "I am wearing a coat."), ("shoes", "I am wearing shoes.")],
    "5.1": [("cow", "What is it? It's a cow."), ("pig", "What is it? It's a pig."), ("sheep", "What is it? It's a sheep.")],
    "5.2": [("swim", "A duck can swim."), ("fly", "A bird can fly."), ("jump", "I can jump!")],
    "6.1": [("eyes", "I see with my eyes."), ("ears", "I hear with my ears."), ("nose", "I smell with my nose.")],
    "6.2": [("big", "The elephant is big."), ("small", "The mouse is small."), ("cold", "The ice is cold.")],
}

# words said with no 'a' or 'the' in the video (greetings, plurals, colours, actions, describing words, in/on/under, food you cannot count)
BARE = {"hello", "goodbye", "blocks", "in", "on", "under", "red", "blue", "yellow", "green", "pink", "orange", "shoes", "socks",
        "run", "jump", "swim", "fly", "eat", "sleep", "eyes", "ears", "hands", "feet", "big", "small", "hot", "cold", "loud", "quiet",
        "bread", "milk", "rice"}
