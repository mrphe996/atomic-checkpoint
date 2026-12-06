# -*- coding: utf-8 -*-
"""Camday ESL Stage 1 (ages 5–6). Original texts and questions written by the Camday teaching team.
Pictures are Camday's own drawings (web/art1.js): '@name' in the third field of a word line. Very short texts, mostly
listening and tap-the-picture questions; the app reads every question aloud for this stage."""
from ekit import parse

UNITS = [
("Welcome to school", "Listening and speaking", "Hello and goodbye, our body, the things in our classroom, colours, what we do at school, friends and the alphabet.", parse("""
L 1.0 | Hello! | Say hello and goodbye, and name parts of the body.
W hello | what you say when you meet someone | @hello
W goodbye | what you say when you go | @goodbye
W head | the top part of your body | @head
W shoulders | the parts of your body next to your neck | @shoulders
W knees | the parts in the middle of your legs | @knees
W toes | the small parts at the end of your feet | @toes
G Touch your… | Say ‘Touch your’ and a part of the body. | Touch your head. / Touch your knees.
g ___ your head. | Touch | Touches, Touching | Touch your…
g Touch ___ toes. | your | you, yours | Touch your…
g Touch your ___. | knees | knee's, kneees | Touch your knees.
g Hello! I ___ Puddle. | am | is, are | I am…
g ___! See you soon. | Goodbye | Hello, Good | We say goodbye when we go.
g Touch your ___. | shoulders | shoulder's, shoulderes | Touch your shoulders.
g ___ your toes. | Touch | Touches, Touched | Touch your…
T Hello, Puddle! | dialogue
> Puddle: Hello! I am Puddle.
> Sam: Hello, Puddle! I am Sam.
> Puddle: Touch your head, Sam!
> Sam: Head! Now touch your toes!
> Puddle: Goodbye, Sam!
q Who is the duck? | Puddle | Sam, Ben | Hello! I am Puddle.
q What does Sam touch first? | his head | his toes, his knees | Touch your head, Sam!
q What does Puddle say at the end? | Goodbye! | Hello!, Thank you! | Goodbye, Sam!
q Who says ‘Now touch your toes’? | Sam | Puddle, the teacher | Head! Now touch your toes!
q What does Puddle say first? | Hello! | Goodbye!, Yes! | Hello! I am Puddle.
t The duck is Puddle. | T | Hello! I am Puddle.
t Sam touches his knees first. | F | He touches his head.
t Puddle says goodbye. | T | Goodbye, Sam!
o Touch your head.
o Hello, I am Sam.
o Touch your toes.
s hello | helo, hallo
s head | hed, haed
s knees | nees, kness
s toes | tose, tows
B starter-d | A song about our body.
b Listen to the song. Tap a part of the body in the song. | head | cake, bed | Yes! Head!
b Listen again. Tap a part of the body in the song. | knees | hat, ball | Yes! Knees!
B starter-f | Sami makes a paper hat.
b Listen. What colour is Sami's hat? | blue | red, green | Yes! A blue hat.
r hello | hello | goodbye, toes
r head | head | knees, toes
r toes | toes | head, shoulders
k Hello! | hello
k Touch your head. | head
k Touch your toes. | toes

L 1.1 | What do we do at school? | Name the things in our classroom.
W table | you sit at it to work and eat | @table
W computer | a machine with a screen that helps you learn | @computer
W whiteboard | the big white board the teacher writes on | @whiteboard
W chair | you sit on it | @chair
W crayon | you colour pictures with it | @crayon
W book | it has pages with words and pictures | @book
G a… / …s | One thing: ‘a table’. More than one: add s: ‘chairs’. | a table and two chairs / a book and three books
g I can see ___ table. | a | an, two | One table: a table.
g I can see two ___. | chairs | chair, a chair | More than one: chairs.
g I have a ___. | crayon | crayons, two crayon | One crayon: a crayon.
g We read ___. | books | book, a books | More than one: books.
g ___ computer is on the table. | A | An, Two | One computer: a computer.
g There are three ___. | crayons | crayon, a crayon | More than one: crayons.
g The teacher writes on the ___. | whiteboard | whiteboards, a whiteboards | One whiteboard: the whiteboard.
T Our classroom | description
> Here is our classroom.
> We have a big table and six chairs.
> We have a computer and a whiteboard.
> I have a box of crayons.
> We read our books. Hello, school!
q How many chairs are there? | six | two, ten | a big table and six chairs.
q What do they read? | books | crayons, the whiteboard | We read our books.
q What is in the box? | crayons | books, chairs | a box of crayons.
q Is the table big or small? | big | small, long | a big table.
q Where are we? | in the classroom | at home, in the garden | Here is our classroom.
t They have a computer. | T | We have a computer and a whiteboard.
t There are two chairs. | F | There are six chairs.
t The table is big. | T | a big table.
o We have a big table.
o I have a crayon.
o We read our books.
s table | tabel, tabl
s chair | chare, chiar
s book | bok, buk
s crayon | crayen, creyon
B track02 | Listen and point to the things in a classroom.
b Listen. Tap a thing you hear. | computer | bed, ball | Yes! A computer.
b Listen again. Tap a thing you hear. | whiteboard | kite, cake | Yes! A whiteboard.
B track03 | A poem about school.
b Listen to the poem. Tap a thing in the poem. | table | car, apple | Yes! A table.
b Listen again. Tap a thing in the poem. | crayon | hat, duck | Yes! Crayons.
r table | table | chair, book
r computer | computer | whiteboard, crayon
r a book and a crayon | book | table, chair
k a table | table
k a computer | computer
k I can see two chairs. | chair

L 1.2 | In the classroom | Name colours and say my favourite colour.
W red | the colour of a strawberry | @red
W blue | the colour of the sky on a sunny day | @blue
W yellow | the colour of a banana | @yellow
W green | the colour of grass | @green
W black | the colour of the night | @black
W white | the colour of snow | @white
G My favourite colour is… | Say ‘My favourite colour is’ and the colour. | My favourite colour is red. / What's your favourite colour?
g My favourite colour ___ blue. | is | are, am | My favourite colour is…
g What's ___ favourite colour? | your | you, yours | your favourite colour
g I have a ___ ruler. | red | reds, a red | The colour comes before the thing: a red ruler.
g My ___ colour is green. | favourite | favourites, favourit | My favourite colour…
g The grass is ___. | green | greens, a green | The grass is green.
g Snow is ___. | white | whites, a white | Snow is white.
g I have a ___ book. | blue | blues, a blue | a blue book
T My favourite colour | dialogue
> Lena: What's your favourite colour, Ben?
> Ben: My favourite colour is blue.
> Lena: I like blue too!
> Ben: What's your favourite colour?
> Lena: My favourite colour is yellow.
q What is Ben's favourite colour? | blue | yellow, red | My favourite colour is blue.
q What is Lena's favourite colour? | yellow | blue, green | My favourite colour is yellow.
q Who asks first? | Lena | Ben, the teacher | What's your favourite colour, Ben?
q Does Lena like blue? | yes | no, she does not say | I like blue too!
q What do they talk about? | colours | books, chairs | favourite colour
t Ben likes blue. | T | My favourite colour is blue.
t Lena's favourite colour is red. | F | It is yellow.
t Lena likes blue too. | T | I like blue too!
o My favourite colour is red.
o I have a blue book.
o The grass is green.
s red | rad, redd
s blue | blu, bleu
s green | gren, grene
s black | blak, blck
B starter-g | A song about colours.
b Listen to the song. Tap a colour. | red | dog, bus | Yes! Red.
B track05 | Matteo looks for things in his classroom.
b Listen. Tap a thing on Matteo's list. | clock | bed, duck | Yes! A clock.
b Listen again. Tap a thing on Matteo's list. | computer | kite, boat | Yes! A computer.
r red | red | blue, green
r black | black | white, yellow
r a white chair | white | black, red
k red | red
k My favourite colour is blue. | blue
k a yellow book | yellow

L 1.3 | Children around the world | Say what we do at school and how we go to school.
W read | look at words and understand them | @read
W write | put words on paper | @write
W sing | make music with your voice | @sing
W bus | a big car that takes lots of people | @bus
W boat | it takes people on water | @boat
W bicycle | it has two wheels; you ride it | @bicycle
G I… at school. / I go by… | Say what you do: ‘I read at school.’ Say how you go: ‘I go by bus.’ | I sing at school. / I go by bicycle.
g I ___ at school. | read | reads, reading | I read at school.
g I go ___ bus. | by | in, on | I go by bus.
g We ___ at school. | sing | sings, singing | We sing at school.
g I go by ___. | boat | boats, a boat | I go by boat.
g I ___ to school. | walk | walks, walking | I walk to school.
g She ___ at school. | writes | write, writing | She writes at school.
g They go by ___. | bicycle | bicycles, a bicycle | They go by bicycle.
T Lily and Max | description
> My name is Lily. I am six.
> I read and sing at school.
> I go to school by bus.
> My friend Max is seven.
> He goes to school by bicycle.
q How old is Lily? | six | seven, five | I am six.
q How does Lily go to school? | by bus | by boat, by bicycle | I go to school by bus.
q How does Max go to school? | by bicycle | by bus, by car | He goes to school by bicycle.
q What does Lily do at school? | read and sing | write and draw, play football | I read and sing at school.
q How old is Max? | seven | six, eight | My friend Max is seven.
t Lily is six. | T | I am six.
t Max goes to school by bus. | F | He goes by bicycle.
t Lily sings at school. | T | I read and sing at school.
o I go to school by bus.
o I read at school.
o He goes by bicycle.
s read | reed, rid
s sing | sang, seng
s bus | bas, buss
s boat | bot, bote
B track06 | Three children say what they do at school.
b Listen. What does Marat do at school? | read | sing, bus | Yes! He reads.
b Listen. What does Zak do at school? | maths | sing, boat | Yes! He does maths.
B track07 | How do children go to school?
b Listen. Tap a way to go to school. | bus | kite, cake | Yes! By bus.
b Listen again. Tap a way to go to school. | boat | bed, apple | Yes! By boat.
r bus | bus | boat, bicycle
r I read at school. | read | sing, write
r I go by boat. | boat | bus, bicycle
k I read at school. | read
k I go by bus. | bus
k I sing at school. | sing

L 1.4 | This is my friend | Introduce a friend: name, age and favourite colour.
W friend | someone you like to play with | @friend
W boy | a young child who will be a man | @boy
W girl | a young child who will be a woman | @girl
W teacher | the person who helps you learn at school | @teacher
W happy | feeling good | @happy
W sing | make music with your voice | @sing
G He is… / She is… | Say ‘he’ for a boy and ‘she’ for a girl. His name… Her name… | This is my friend. He is a boy. / Her name is Rosa.
g This is my friend. ___ is a boy. | He | She, His | A boy: he.
g This is my friend. ___ is a girl. | She | He, Her | A girl: she.
g ___ name is Tom. | His | He, Her | A boy's name: his name.
g ___ name is Rosa. | Her | She, His | A girl's name: her name.
g He ___ seven. | is | am, are | He is seven.
g She ___ happy. | is | am, are | She is happy.
g His favourite colour ___ green. | is | are, am | His favourite colour is green.
T This is Tom | description
> This is my friend.
> He is a boy.
> His name is Tom.
> He is seven.
> His favourite colour is green.
q What is the boy's name? | Tom | Ben, Sam | His name is Tom.
q How old is Tom? | seven | six, eight | He is seven.
q What is his favourite colour? | green | blue, red | His favourite colour is green.
q Is Tom a boy or a girl? | a boy | a girl, a teacher | He is a boy.
q Who is Tom? | my friend | my teacher, my brother | This is my friend.
t Tom is a boy. | T | He is a boy.
t Tom is six. | F | He is seven.
t Tom likes green. | T | His favourite colour is green.
o This is my friend.
o His name is Tom.
o She is happy.
s friend | frend, freind
s boy | bou, boi
s girl | gril, gerl
s happy | hapy, happi
B track08 | A song: we sing together.
b Listen to the song. Who sings first? | boy | girl, teacher | Yes! He sings first.
b Listen again. Then who sings? | girl | boy, teacher | Yes! She sings.
r a boy | boy | girl, teacher
r She is a girl. | girl | boy, teacher
r He is happy. | happy | sing, boy
k This is my friend. | friend
k He is a boy. | boy
k She is happy. | happy

L 1.5 | The alphabet | Say the letters and find words that start with them.
W apple | A is for apple | @apple
W book | B is for book | @book
W cat | C is for cat | @cat
W duck | D is for duck | @duck
W egg | E is for egg | @egg
W fish | F is for fish | @fish
G A is for apple. | Say the letter and a word that starts with it. | A is for apple. / B is for book.
g A is for ___. | apple | book, cat | Apple starts with A.
g B is ___ book. | for | to, of | B is for book.
g C is for ___. | cat | duck, egg | Cat starts with C.
g ___ is for duck. | D | B, E | Duck starts with D.
g E is for ___. | egg | apple, fish | Egg starts with E.
g F is for ___. | fish | cat, book | Fish starts with F.
g ___ is for book. | B | D, F | Book starts with B.
T Our word wall | description
> We make a word wall.
> A is for apple. B is for book.
> C is for cat. D is for duck.
> E is for egg. F is for fish.
> Can you find your letter?
q What is A for? | apple | egg, cat | A is for apple.
q What is D for? | duck | book, fish | D is for duck.
q What do they make? | a word wall | a book, a cake | We make a word wall.
q What is F for? | fish | egg, duck | F is for fish.
q What is C for? | cat | apple, book | C is for cat.
t B is for book. | T | B is for book.
t E is for apple. | F | E is for egg.
t C is for cat. | T | C is for cat.
o A is for apple.
o C is for cat.
o We make a word wall.
s apple | aple, appel
s cat | kat, catt
s duck | duk, dack
s fish | fsh, fich
B track09 | A poem with the letters A to Z.
b Listen to the poem. Then tap your head! | head | toes, knees | Yes! Hands on your head!
B track10 | A spelling song about a farmer's dog.
b Listen to the song. What is Bingo? | dog | cat, duck | Yes! Bingo is a dog.
r A is for apple. | apple | egg, fish
r D is for duck. | duck | cat, book
r F is for fish. | fish | duck, egg
k A is for apple. | apple
k B is for book. | book
k C is for cat. | cat

L 1.6 | What do you see? | Read a poem and say what we see and how we feel.
W flower | a pretty plant with colours | @flower
W bird | an animal with wings that can fly | @bird
W tree | a tall plant with a trunk and leaves | @tree
W grass | the green plant on the ground | @grass
W lizard | a small animal with four legs and a long tail | @lizard
W surprised | how you feel when you see something you did not know | @surprised
G I see… | Say ‘I see’ and the thing. | I see a bird. / I see a lizard on the wall.
g I ___ a bird. | see | sees, seeing | I see…
g I see ___ lizard. | a | an, two | One lizard: a lizard.
g I see two ___. | birds | bird, a birds | More than one: birds.
g The grass ___ green. | is | are, am | The grass is green.
g I see a bird ___ the tree. | in | at, of | in the tree
g I feel ___. | surprised | surprise, surprises | I feel surprised.
g I see a ___ flower. | red | reds, a red | a red flower
T On the way to school | poem
> Look left, look right,
> what do I see?
> A bird in the tree,
> a lizard on the wall,
> I feel surprised! What a walk!
q What is in the tree? | a bird | a lizard, a flower | A bird in the tree.
q Where is the lizard? | on the wall | in the tree, on the grass | a lizard on the wall.
q How does the child feel? | surprised | sad, angry | I feel surprised!
q Where is the child going? | to school | to the park, home | On the way to school
q What do you do first? | look left | look up, sit down | Look left, look right.
t There is a bird in the tree. | T | A bird in the tree.
t The lizard is in the tree. | F | It is on the wall.
t The child feels surprised. | T | I feel surprised!
o I see a bird.
o I see a lizard on the wall.
o I feel surprised.
s bird | brid, burd
s tree | tre, trea
s grass | gras, grase
s flower | flowr, flouer
B track11 | A poem about the way to school.
b Listen to the poem. What is on the wall? | lizard | bird, cat | Yes! A lizard.
b Listen again. What is in the sky and on the tree? | bird | lizard, fish | Yes! Birds.
r a bird | bird | tree, flower
r I see a lizard. | lizard | bird, grass
r green grass | grass | tree, flower
k I see a bird. | bird
k I see a tree. | tree
k I feel surprised. | surprised
""")),

("Family time", "Listening and speaking", "The people in our family, what we do at home, counting, breakfast food, the short a sound and what families do together.", parse("""
L 2.1 | What do families do together? | Name the people in a family.
W mother | the woman who looks after you; your mum | @mother
W father | the man who looks after you; your dad | @father
W brother | a boy in your family | @brother
W sister | a girl in your family | @sister
W grandma | your mum's or dad's mother | @grandma
W baby | a very young child | @baby
G This is my… | Say ‘This is my’ and the person. | This is my mother. / This is my baby brother.
g This ___ my sister. | is | are, am | This is my…
g This is ___ father. | my | me, I | This is my…
g ___ is my grandma. | This | These, That's | This is my…
g This is my baby ___. | brother | brothers, a brother | my baby brother
g This is my ___. | mother | mothers, a mother | This is my mother.
g I ___ a sister. | have | has, having | I have a sister.
g This is my ___ sister. | big | bigs, a big | my big sister
T Max and his family | description
> This is my family.
> This is my mother and this is my father.
> This is my big sister, Lin.
> This is my grandma. She makes cakes.
> And this is me, Max!
q Who is Lin? | Max's sister | Max's mother, Max's grandma | This is my big sister, Lin.
q Who makes cakes? | grandma | father, Lin | This is my grandma. She makes cakes.
q Who is talking? | Max | Lin, grandma | And this is me, Max!
q Is Lin big or little? | big | little, a baby | my big sister, Lin.
q What does grandma make? | cakes | soup, hats | She makes cakes.
t Lin is Max's sister. | T | This is my big sister, Lin.
t Max's father makes cakes. | F | His grandma makes cakes.
t Max has a big sister. | T | my big sister, Lin.
o This is my mother.
o This is my baby brother.
o This is my family.
s mother | muther, mothr
s father | farther, fathr
s sister | sistr, sistar
s baby | babey, bayby
B track13 | Listen, point and say: the people in a family.
b Listen. Tap a person you hear. | grandma | teacher, cat | Yes! Grandma.
b Listen again. Tap a person you hear. | baby | dog, teacher | Yes! Baby.
B track14 | A poem about a family.
b Listen to the poem. Tap the little baby. | baby | grandma, teacher | Yes! My little baby brother.
r mother | mother | father, baby
r sister | sister | brother, grandma
r my baby brother | baby | father, sister
k This is my mother. | mother
k This is my father. | father
k This is my baby brother. | baby

L 2.2 | At home | Say what we do at home with our family.
W eat | put food in your mouth | @eat
W dance | move your body to music | @dance
W read | look at a book and understand it | @read
W games | things you play with your family and friends | @games
W TV | a screen at home with shows to watch | @tv
W sleep | close your eyes and rest at night | @sleep
G We… at home. | Say what we do: ‘We dance at home.’ | We eat dinner at home. / We play games at home.
g We ___ dinner at home. | eat | eats, eating | We eat dinner.
g We play ___ at home. | games | game, a games | We play games.
g We ___ TV. | watch | watches, watching | We watch TV.
g I ___ in my bed. | sleep | sleeps, sleeping | I sleep in my bed.
g We ___ books. | read | reads, reading | We read books.
g Do you dance? Yes, I ___. | do | does, am | Yes, I do.
g We dance ___ home. | at | in, on | at home
T At home with Dad | description
> I am at home with Dad.
> We eat dinner.
> We play games and we dance.
> Then I read a book.
> I sleep in my bed. Good night!
q Who is at home with me? | Dad | Mum, Grandma | I am at home with Dad.
q What do they eat? | dinner | cake, breakfast | We eat dinner.
q What do I read? | a book | the TV, a map | Then I read a book.
q Where do I sleep? | in my bed | on a chair, at school | I sleep in my bed.
q What do they play? | games | football, music | We play games.
t They eat dinner. | T | We eat dinner.
t They watch TV. | F | They play games and dance.
t I sleep in my bed. | T | I sleep in my bed.
o We eat dinner at home.
o We play games.
o I sleep in my bed.
s eat | eet, ate
s dance | danse, dans
s read | reed, red
s sleep | slep, sleap
B track15 | Listen, point and say: things we do at home.
b Listen. Tap a thing we do at home. | dance | bus, kite | Yes! Dance.
b Listen again. Tap a thing we do at home. | tv | boat, car | Yes! Watch TV.
r dance | dance | sleep, eat
r games | games | tv, read
r We watch TV. | tv | games, dance
k We eat dinner at home. | eat
k We play games. | games
k I sleep in my bed. | sleep

L 2.3 | Let's count! | Count things in a house and say how many.
W house | a building where a family lives | @house
W door | you open it to go into a room | @door
W window | you look out of it; it is made of glass | @window
W bed | you sleep in it | @bed
W tree | a tall plant with leaves | @tree
W flower | a pretty plant with colours | @flower
G There is… / There are… | One thing: ‘There is 1 house.’ More: ‘There are 4 windows.’ | There is 1 door. / There are 2 beds.
g There ___ 1 house. | is | are, am | One thing: there is.
g There ___ 4 windows. | are | is, am | More than one: there are.
g There are 2 ___. | beds | bed, a bed | More than one: beds.
g There is 1 ___. | door | doors, a door | One thing: 1 door.
g How ___ trees are there? | many | much, more | How many…?
g There are 3 ___. | flowers | flower, a flower | More than one: flowers.
g ___ are 5 windows. | There | They, Their | There are…
T My house | description
> This is my house.
> There is 1 door.
> There are 4 windows.
> There are 2 trees and 3 flowers.
> Can you count them with me?
q How many doors are there? | 1 | 2, 4 | There is 1 door.
q How many windows are there? | 4 | 1, 3 | There are 4 windows.
q How many trees are there? | 2 | 3, 5 | There are 2 trees.
q How many flowers are there? | 3 | 2, 4 | 3 flowers.
q What is this text about? | my house | my school, my bed | This is my house.
t There is 1 door. | T | There is 1 door.
t There are 2 windows. | F | There are 4 windows.
t There are 3 flowers. | T | 3 flowers.
o There is 1 house.
o There are 4 windows.
o How many trees are there?
s house | hous, howse
s door | dor, dore
s window | windo, windou
s flower | flowr, flouer
B track17 | A counting song about a bed.
b Listen to the song. Tap where they are. | bed | boat, bus | Yes! In the bed.
b Listen again. Count with the song, then tap the bed. | bed | chair, table | Yes! The bed.
r house | house | door, tree
r window | window | door, bed
r There are 3 flowers. | flower | tree, house
k There is 1 house. | house
k There are 4 windows. | window
k There are 2 trees. | tree

L 2.4 | What do you eat for breakfast? | Say what I eat and what I like.
W rice | small white grains you cook and eat | @rice
W bread | you make toast and sandwiches with it | @bread
W egg | a hen lays it; you can cook it | @egg
W noodles | long thin food you eat with a fork or chopsticks | @noodles
W soup | hot food you eat with a spoon | @soup
W banana | a long yellow fruit | @banana
G I eat… / He eats… | I eat bread. My brother eats eggs. With he or she, add s. | I eat rice. / She eats noodles.
g I ___ bread for breakfast. | eat | eats, eating | I eat…
g My brother ___ eggs. | eats | eat, eating | He eats…
g Do you like bananas? Yes, I ___. | do | does, am | Yes, I do.
g Do you like soup? No, I ___. | don't | doesn't, not | No, I don't.
g She ___ noodles. | eats | eat, eating | She eats…
g I eat ___ for breakfast. | rice | rices, a rice | I eat rice.
g I like ___. | bananas | banana, a bananas | I like bananas.
T Breakfast time | dialogue
> Mia: What do you eat for breakfast, Leo?
> Leo: I eat bread and eggs.
> Mia: I eat noodles. Do you like noodles?
> Leo: Yes, I do! Do you like bananas?
> Mia: No, I don't. I like apples.
q What does Leo eat for breakfast? | bread and eggs | rice and soup, noodles | I eat bread and eggs.
q What does Mia eat? | noodles | eggs, bread | I eat noodles.
q Does Leo like noodles? | yes | no, he does not say | Yes, I do!
q Does Mia like bananas? | no | yes, she does not say | No, I don't.
q What fruit does Mia like? | apples | bananas, oranges | I like apples.
t Leo eats bread and eggs. | T | I eat bread and eggs.
t Mia likes bananas. | F | She likes apples.
t Leo likes noodles. | T | Yes, I do!
o I eat bread for breakfast.
o My brother eats eggs.
o Do you like bananas?
s rice | rise, rais
s bread | bred, braed
s egg | eg, eeg
s soup | sup, soop
B track19 | Listen, point and say: breakfast food.
b Listen. Tap a food you hear. | rice | car, ball | Yes! Rice.
b Listen again. Tap a food you hear. | egg | kite, hat | Yes! Eggs.
B track20 | Fruit names.
b Listen. Tap a fruit you hear. | banana | bus, cat | Yes! Bananas.
r bread | bread | rice, egg
r noodles | noodles | soup, banana
r I eat eggs. | egg | bread, soup
k I eat bread for breakfast. | bread
k I like bananas. | banana
k My brother eats eggs. | egg

L 2.5 | Short a | Say and read words with the short a sound.
W cat | a small furry pet that says miaow | @cat
W hat | you wear it on your head | @hat
W map | a picture that shows where places are | @map
W cap | a small hat with a peak at the front | @cap
W apple | a round fruit, red or green | @apple
W bag | you carry things in it | @bag
G a as in cat | Many short words have the short a sound in the middle: c-a-t. | cat, hat, map, cap
g The cat has a ___. | hat | hut, hit | h-a-t: hat
g The ___ has a map. | cat | cot, cut | c-a-t: cat
g I have a red ___. | cap | cup, cop | c-a-p: cap
g Look at the ___! | map | mop, mup | m-a-p: map
g An ___ is a fruit. | apple | eple, opple | a-p-p-l-e
g My ___ is blue. | bag | bug, big | b-a-g: bag
g ___ rhymes with cat. | hat | hot, hit | cat, hat
T The cat and the hat | story
> A cat has a hat.
> The cat has a map too.
> Look! The map is in a bag.
> The cat claps and claps.
> Now the cat has a nap.
q What does the cat have on? | a hat | a cap, a bag | A cat has a hat.
q Where is the map? | in a bag | on the hat, in a box | The map is in a bag.
q What does the cat do? | claps | sings, reads | The cat claps and claps.
q What does the cat do at the end? | has a nap | eats, runs | Now the cat has a nap.
q Who is the story about? | a cat | a dog, a duck | A cat has a hat.
t The cat has a hat. | T | A cat has a hat.
t The map is in a box. | F | It is in a bag.
t The cat has a nap. | T | Now the cat has a nap.
o A cat has a hat.
o The map is in a bag.
o The cat has a nap.
s cat | kat, cet
s hat | het, hatt
s map | mep, mapp
s bag | beg, bagg
B track22 | Listen, look and say: words with short a.
b Listen. Tap a word you hear. | cat | dog, duck | Yes! Cat.
B track24 | A story about a cat.
b Listen to the story. What does the cat have on its head? | hat | bag, ball | Yes! A hat.
b Listen again. What does the cat have? | map | book, cake | Yes! A map.
r cat | cat | hat, cap
r map | map | bag, apple
r The cat has a hat. | hat | map, bag
k A cat has a hat. | hat
k The cat has a map. | map
k I have a bag. | bag

L 2.6 | Three families | Read about what families do and make a shopping list.
W milk | a white drink from cows | @milk
W carrot | a long orange vegetable | @carrot
W orange | a round orange fruit | @orange
W chicken | meat from a hen that we cook | @chicken
W music | sounds you sing or play | @music
W ball | a round toy you kick or throw | @ball
G We like to… | Say what your family likes to do: ‘We like to sing.’ | We like to play games. / We like to eat chicken.
g We like ___ sing. | to | too, two | We like to…
g We ___ to play music. | like | likes, liking | We like to…
g Dad ___ milk. | buys | buy, buying | He buys…
g We like to ___ football. | play | plays, playing | We like to play…
g There are ___ on the list. | carrots | carrot, a carrots | More than one: carrots.
g I want ___ orange. | an | a, two | an orange
g We like ___ eat chicken. | to | too, two | We like to…
T Our shopping list | description
> Today we go shopping with Grandpa.
> I read the list: milk, carrots and oranges.
> My sister puts chicken in the bag.
> At home, Mum plays music.
> We like to dance and sing!
q Who goes shopping with us? | Grandpa | Mum, Dad | We go shopping with Grandpa.
q What is on the list? | milk, carrots and oranges | rice and soup, bread and eggs | milk, carrots and oranges.
q Who puts chicken in the bag? | my sister | Grandpa, Mum | My sister puts chicken in the bag.
q What does Mum do at home? | plays music | cooks rice, reads | Mum plays music.
q What do we like to do? | dance and sing | sleep, watch TV | We like to dance and sing!
t Milk is on the list. | T | milk, carrots and oranges.
t Grandpa plays music. | F | Mum plays music.
t We like to sing. | T | We like to dance and sing!
o We like to sing.
o Milk is on the list.
o Mum plays music.
s milk | mlik, milc
s carrot | carot, carrut
s orange | orang, ornage
s music | musik, musc
B track25 | A story about three families.
b Listen. Tap a thing on the shopping list. | milk | ball, hat | Yes! Milk.
b Listen again. Tap a thing on the shopping list. | carrot | kite, bus | Yes! Carrots.
r milk | milk | orange, carrot
r chicken | chicken | milk, ball
r Mum plays music. | music | ball, chicken
k We like to sing. | sing
k We like to play football. | ball
k Milk is on the list. | milk
""")),

("Fun and games", "Listening and speaking", "Playing with a ball, saying what we can do, games from around the world, where things are, the short u sound and a play about a scary sound.", parse("""
L 3.1 | Let's have fun! | Say what we can do with a ball.
W throw | send a ball through the air with your hand | @throw
W catch | take a ball in your hands when it comes to you | @catch
W roll | push a ball so it goes round and round on the floor | @roll
W hit | touch a ball hard with a bat | @hit
W kick | hit a ball with your foot | @kick
W bounce | make a ball go down and up again | @bounce
G I can… the ball. | Say what you can do: ‘I can kick the ball.’ | I can throw the ball. / I can catch the ball.
g I ___ kick the ball. | can | cans, canning | I can…
g I can ___ the ball. | throw | throws, throwing | I can throw…
g Can you catch ___ ball? | the | a the, an | catch the ball
g I can ___ the ball to you. | roll | rolls, rolling | I can roll…
g She can ___ the ball. | bounce | bounces, bouncing | She can bounce…
g Can you ___ the ball? Yes, I can. | hit | hits, hitting | Can you hit…?
g He can ___ the ball. | kick | kicks, kicking | He can kick…
T Ball games | description
> Look at my red ball!
> I can throw the ball and I can catch it.
> I can bounce the ball 4 times.
> My friend Sam can kick the ball.
> We roll the ball. It's fun!
q What colour is the ball? | red | blue, green | Look at my red ball!
q How many times can I bounce the ball? | 4 | 2, 10 | I can bounce the ball 4 times.
q Who can kick the ball? | Sam | Max, Lin | My friend Sam can kick the ball.
q What do we do at the end? | roll the ball | hit the ball, sleep | We roll the ball.
q Is it fun? | yes | no, it does not say | It's fun!
t The ball is red. | T | Look at my red ball!
t I can bounce the ball 10 times. | F | I can bounce it 4 times.
t Sam can kick the ball. | T | My friend Sam can kick the ball.
o I can throw the ball.
o I can catch the ball.
o Sam can kick the ball.
s throw | thro, trow
s catch | cach, kach
s kick | kik, kickk
s roll | rol, rool
B track29 | Listen, point and say: things we do with a ball.
b Listen. Tap a thing you can do with a ball. | kick | sleep, eat | Yes! Kick.
b Listen again. Tap a thing you can do with a ball. | bounce | read, sing | Yes! Bounce.
B track31 | A poem about a ball.
b Listen to the poem. Tap a thing we do with the ball. | roll | sleep, read | Yes! Roll it.
r kick | kick | throw, roll
r catch | catch | hit, bounce
r I can bounce the ball. | bounce | kick, hit
k I can throw the ball. | throw
k I can catch the ball. | catch
k I can kick the ball. | kick

L 3.2 | Can you do it? | Ask and answer: Can you…? Yes, I can. No, I can't.
W ball | a round toy you play with | @ball
W box | a thing with sides that you put things in | @box
W jump | go up into the air from your feet | @jump
W run | move fast on your feet | @run
W swim | move in water with your arms and legs | @swim
W fly | move through the air like a bird | @fly
G Can you…? | Ask ‘Can you…?’ Answer ‘Yes, I can.’ or ‘No, I can't.’ | Can you swim? Yes, I can. / Can you fly? No, I can't.
g ___ you swim? | Can | Do, Are | Can you…?
g Can you fly? No, I ___. | can't | can, don't | No, I can't.
g Can you run? Yes, I ___. | can | can't, do | Yes, I can.
g I can ___ very high. | jump | jumps, jumping | I can jump…
g Can a bird ___? Yes, it can. | fly | flies, flying | Can a bird fly?
g Put the ball ___ the box. | in | on to, at | in the box
g A fish can ___. | swim | swims, swimming | A fish can swim.
T Can you do it? | dialogue
> Tom: Can you jump, Ana?
> Ana: Yes, I can! Can you swim, Tom?
> Tom: Yes, I can. Can you fly?
> Ana: No, I can't! I am not a bird.
> Tom: Ha ha! Let's throw the ball into the box.
q Can Ana jump? | yes | no, she does not say | Yes, I can!
q Can Tom swim? | yes | no, he does not say | Yes, I can.
q Can Ana fly? | no | yes, she does not say | No, I can't!
q Where do they throw the ball? | into the box | into the pond, on the bed | into the box.
q Why can't Ana fly? | she is not a bird | she is tired, she is small | I am not a bird.
t Ana can jump. | T | Yes, I can!
t Ana can fly. | F | No, I can't!
t Tom can swim. | T | Yes, I can.
o Can you swim?
o Yes, I can.
o No, I can't.
s jump | jumpe, jamp
s swim | swimm, swin
s ball | bal, boll
s box | boks, bocs
B track28 | Children having fun in a sports hall.
b Listen. Tap a thing the children play with. | ball | bed, cake | Yes! A ball.
r jump | jump | run, swim
r swim | swim | fly, jump
r Can a bird fly? | fly | swim, run
k Can you swim? | swim
k Yes, I can jump. | jump
k No, I can't fly. | fly

L 3.3 | Games from around the world | Play a hand game and say who wins.
W rock | a big hard stone | @rock
W paper | thin white sheets you write on | @paper
W scissors | you cut paper with them | @scissors
W bird | an animal with wings that can fly | @bird
W water | a clear drink; it is in rivers and the sea | @water
W win | be the best in a game | @win
G … wins! | Say who is the winner: ‘Paper wins!’ | Rock wins! / You win! Well played!
g Paper ___! | wins | win, winning | Paper wins.
g You ___! Well played! | win | wins, winning | You win!
g Scissors can ___ paper. | cut | cuts, cutting | Scissors can cut…
g Paper can cover a ___. | rock | rocks, a rock | cover a rock
g A bird can ___ water. | drink | drinks, drinking | A bird can drink…
g Let's ___ again! | play | plays, playing | Let's play again!
g ___ played! | Well | Good, Fine | Well played!
T A hand game | dialogue
> Kim: Let's play! One, two, three, go!
> Leo: Rock!
> Kim: Paper! Paper can cover a rock. Paper wins!
> Leo: Well played, Kim!
> Kim: Thank you. Let's play again!
q What does Leo show? | rock | paper, scissors | Rock!
q What does Kim show? | paper | rock, scissors | Paper!
q Who wins? | Kim | Leo, nobody | Paper wins!
q What does Leo say? | Well played, Kim! | I win!, Goodbye! | Well played, Kim!
q What do they do next? | play again | go home, sleep | Let's play again!
t Kim shows paper. | T | Paper!
t Leo wins the game. | F | Kim wins.
t They play again. | T | Let's play again!
o Paper wins!
o Well played!
o Let's play again!
s rock | rok, rocc
s paper | papper, papr
s water | watter, wotar
s win | wen, winn
B track32 | Listen and read: a hand game.
b Listen. Tap a sign in the game. | rock | cake, bus | Yes! Rock.
b Listen again. Tap a sign in the game. | scissors | hat, car | Yes! Scissors.
B track33 | Another hand game: bird, water, rock.
b Listen. Tap a sign in this game. | water | bed, kite | Yes! Water.
r rock | rock | paper, scissors
r paper | paper | water, rock
r Scissors can cut paper. | scissors | rock, bird
k Paper wins! | paper
k Rock wins! | rock
k You win! Well played! | win

L 3.4 | Where is the duck? | Say where things are: on, under, next to.
W duck | a bird that swims and says quack | @duck
W table | you sit at it to eat and work | @table
W on | on top of something | @on
W under | below something | @under
W next to | at the side of something | @nextto
W box | a thing with sides that you put things in | @box
G Where is…? It's on / under / next to… | Ask ‘Where is the duck?’ Answer ‘The duck is on the table.’ | The duck is under the table. / The ball is next to the box.
g Where ___ the duck? | is | are, am | Where is…?
g The duck is ___ the table. | on | in to, of | on the table
g The ball is ___ the box. | under | down, below of | under the box
g The cat is next ___ the box. | to | at, on | next to
g ___ is the ball? | Where | What, Who | Where is…?
g The duck is under ___ table. | the | a the, an | under the table
g The box is ___ to the chair. | next | near, side | next to
T Where is the duck? | dialogue
> Mia: Where is my duck?
> Dad: Is it on the table?
> Mia: No, it isn't.
> Dad: Look! It's under the table, next to the box.
> Mia: Thank you, Dad!
q What is Mia looking for? | her duck | her ball, her book | Where is my duck?
q Is the duck on the table? | no | yes, it does not say | No, it isn't.
q Where is the duck? | under the table | on the table, in the box | It's under the table.
q What is next to the duck? | the box | the bed, the ball | next to the box.
q Who helps Mia? | Dad | Mum, Sam | Look! … Thank you, Dad!
t The duck is on the table. | F | It is under the table.
t The duck is next to the box. | T | next to the box.
t Dad helps Mia. | T | Thank you, Dad!
o Where is the duck?
o The duck is under the table.
o It's next to the box.
s duck | duk, dack
s under | undr, ander
s table | tabel, tabl
s next | nekst, nex
B track34 | A song: point to your body.
b Listen to the song. Tap a part of the body. | nose | bus, cake | Yes! Nose.
b Listen again. Tap a part of the body. | toes | hat, ball | Yes! Toes.
r on | on | under, nextto
r under | under | on, nextto
r The duck is next to the table. | nextto | on, under
k Where is the duck? | duck
k The duck is on the table. | on
k The duck is under the table. | under

L 3.5 | Short u | Say and read words with the short u sound.
W cup | you drink from it | @cup
W bug | a very small animal with six legs | @bug
W sun | it is big and hot and shines in the sky | @sun
W nut | a hard seed from a tree that you can eat | @nut
W truck | a big car that carries heavy things | @truck
W rug | a small soft carpet on the floor | @rug
G u as in sun | Many short words have the short u sound in the middle: s-u-n. | cup, bug, sun, nut, rug
g I drink from a ___. | cup | cap, cop | c-u-p: cup
g A ___ is on the rug. | bug | bag, big | b-u-g: bug
g The ___ is hot. | sun | son, sin | s-u-n: sun
g The duck is in the ___. | mud | mad, mid | m-u-d: mud
g A ___ is big and red. | truck | track, trick | t-r-u-ck: truck
g I sit on the ___. | rug | rag, rig | r-u-g: rug
g ___ rhymes with bug. | rug | rag, rig | bug, rug
T Run, little duck! | story
> A little duck runs in the sun.
> Oh no! The duck is stuck in the mud.
> A man comes in a big red truck.
> He pulls the duck up, up, up!
> Thank you! Now the duck can run again.
q Where does the duck run? | in the sun | in the rain, in a cup | A little duck runs in the sun.
q Where is the duck stuck? | in the mud | in a box, on a rug | stuck in the mud.
q What does the man come in? | a big red truck | a bus, a boat | a big red truck.
q What does the man do? | pulls the duck up | eats a nut, sleeps | He pulls the duck up.
q What can the duck do at the end? | run again | fly, swim | Now the duck can run again.
t The duck is stuck in the mud. | T | stuck in the mud.
t The truck is blue. | F | It is a big red truck.
t The duck can run again. | T | Now the duck can run again.
o The duck runs in the sun.
o The duck is in the mud.
o A big red truck comes.
s cup | cap, cupp
s sun | sunn, son
s bug | bag, bugg
s truck | truk, trak
B track35 | Listen, look and say: words with short u.
b Listen. Tap a word you hear. | bug | bag, bed | Yes! Bug.
b Listen again. Tap a word you hear. | cup | cap, cat | Yes! Cup.
B track37 | A story: a duck in the mud.
b Listen to the story. What helps the duck? | truck | bus, car | Yes! A truck.
r cup | cup | cap, bug
r sun | sun | nut, rug
r A bug is on the rug. | bug | cup, sun
k The duck runs in the sun. | sun
k I drink from a cup. | cup
k A big red truck comes. | truck

L 3.6 | The Ker-PLUNK | Read and act out a play about a scary sound.
W rabbit | a small animal with long ears | @rabbit
W duck | a bird that swims and says quack | @duck
W frog | a small green animal that jumps and swims | @frog
W lion | a big wild cat; it is brave and wise | @lion
W nut | a hard seed from a tree | @nut
W pond | a small lake | @pond
G It's… / Don't be scared! | Talk about feelings: ‘It's very scary!’ ‘Don't be scared!’ | It's not scary. / Don't be scared, Rabbit!
g It's very ___! | scary | scare, scared | It's very scary!
g Don't ___ scared! | be | is, are | Don't be scared!
g The nut ___ into the pond. | falls | fall, falling | The nut falls…
g ___, run, run! | Run | Runs, Running | Run, run, run!
g The rabbit ___ a sound. | hears | hear, hearing | The rabbit hears…
g It's ___ scary. | not | no, don't | It's not scary.
g Let's ___ home. | go | goes, going | Let's go home.
T Splash in the pond | play
> Rabbit: Help! A big scary sound! Run, run, run!
> Duck: What's wrong, Rabbit?
> Frog: Oh no! Jump, jump, jump!
> Lion: Stop! Look. A nut fell into the pond. Splash!
> Rabbit: Oh! It's not scary. Let's go home.
q Who hears the sound first? | Rabbit | Lion, Frog | Help! A big scary sound!
q What falls into the pond? | a nut | a rock, a ball | A nut fell into the pond.
q Who says ‘Stop!’? | Lion | Duck, Frog | Stop! Look.
q What does Frog do? | jumps | flies, sleeps | Jump, jump, jump!
q Is the sound scary at the end? | no | yes, very | It's not scary.
t Rabbit hears a sound. | T | Help! A big scary sound!
t A rock falls into the pond. | F | A nut falls into the pond.
t Lion is wise. | T | Lion looks and sees the nut.
o Help! A scary sound!
o A nut fell into the pond.
o It's not scary.
s rabbit | rabit, rabbet
s frog | frogg, frag
s lion | lyon, loin
s pond | pont, pound
B track38 | A play from China: the Ker-PLUNK.
b Listen. Who is having a nap? | rabbit | cow, pig | Yes! The rabbit.
b Listen again. What falls into the pond? | nut | ball, apple | Yes! A nut.
b Listen again. Who says ‘Stop!’? | lion | frog, duck | Yes! The lion.
r rabbit | rabbit | frog, lion
r pond | pond | nut, duck
r The frog can jump. | frog | rabbit, lion
k Help! A scary sound! | rabbit
k A nut fell into the pond. | nut
k It's not scary. | lion
""")),

("Making things", "Listening and speaking", "Clothes for a fun day, making puppets, shapes, painting a picture together, the short e sound and a story about a shoemaker.", parse("""
L 4.1 | What are they wearing? | Name clothes and say what people are wearing.
W dress | girls and women wear it; it is one piece | @dress
W skirt | it goes from your waist down over your legs | @skirt
W jacket | a short coat | @jacket
W trousers | they cover each of your legs | @trousers
W shoes | you wear them on your feet | @shoes
W glasses | you wear them to see better | @glasses
G She's wearing… | Say what someone has on: ‘She's wearing a red dress.’ | He's wearing a blue jacket. / I'm wearing glasses.
g She's ___ a red dress. | wearing | wear, wears | She's wearing…
g He's wearing a blue ___. | jacket | jackets, a jacket | a blue jacket
g I'm wearing ___. | glasses | glass, a glasses | I'm wearing glasses.
g She's wearing ___ skirt. | a | an, two | a skirt
g He's wearing black ___. | trousers | trouser, a trousers | black trousers
g I'm wearing new ___. | shoes | shoe, a shoes | new shoes
g ___ wearing a hat. | He's | He, His | He's wearing…
T The fun day | description
> Today is the fun day!
> Lucy is wearing a red dress and a crown.
> Grandpa is wearing a blue jacket and glasses.
> Mum is wearing a white hat. She is a cook.
> What are you wearing?
q What is Lucy wearing? | a red dress | a blue jacket, a white hat | Lucy is wearing a red dress.
q Who is wearing glasses? | Grandpa | Lucy, Mum | Grandpa is wearing … glasses.
q What colour is Grandpa's jacket? | blue | red, white | a blue jacket
q Who is a cook? | Mum | Lucy, Grandpa | She is a cook.
q What is on Lucy's head? | a crown | a hat, glasses | a red dress and a crown.
t Lucy is wearing a red dress. | T | Lucy is wearing a red dress.
t Grandpa is wearing a red jacket. | F | It is blue.
t Mum is wearing a white hat. | T | Mum is wearing a white hat.
o She's wearing a red dress.
o He's wearing a blue jacket.
o I'm wearing glasses.
s dress | dres, drass
s skirt | skert, skrit
s jacket | jaket, jackit
s shoes | shooes, shose
B track40 | Listen, point and say: clothes.
b Listen. Tap a thing you hear. | dress | cat, bus | Yes! A dress.
b Listen again. Tap a thing you hear. | glasses | cake, kite | Yes! Glasses.
B track41 | A poem: who am I?
b Listen to the poem. What colour are the glasses? | yellow | blue, red | Yes! Yellow glasses.
r skirt | skirt | dress, jacket
r trousers | trousers | shoes, skirt
r He's wearing a jacket. | jacket | dress, glasses
k She's wearing a red dress. | dress
k He's wearing a blue jacket. | jacket
k I'm wearing glasses. | glasses

L 4.2 | Making puppets | Say what I am making for my puppet.
W puppet | a toy person you move with your hand | @puppet
W socks | you wear them on your feet in your shoes | @socks
W glove | you wear it on your hand | @glove
W spoon | you eat soup with it | @spoon
W crown | a king or queen wears it on their head | @crown
W hat | you wear it on your head | @hat
G I'm making… for my puppet. | Say what you are making: ‘I'm making a crown for my puppet.’ | I'm making a hat. / What are you making?
g I'm ___ a crown. | making | make, makes | I'm making…
g What ___ you making? | are | is, am | What are you making?
g I'm making a hat ___ my puppet. | for | to, of | for my puppet
g ___ making a puppet. | I'm | I, I is | I'm making…
g I'm making a puppet from a ___. | sock | socks, a sock | from a sock
g He's making ___ puppet. | a | an, two | a puppet
g I'm making a ___ for my puppet. | crown | crowns, a crown | a crown
T Puppet day | dialogue
> Ben: What are you making, Zoe?
> Zoe: I'm making a puppet from a sock.
> Ben: I'm making a puppet from a big spoon.
> Zoe: Look! I'm making a crown for my puppet.
> Ben: Great! My puppet has a hat.
q What is Zoe making? | a puppet from a sock | a hat, a crown from a glove | I'm making a puppet from a sock.
q What is Ben using? | a big spoon | a sock, a glove | from a big spoon.
q What is Zoe making for her puppet? | a crown | glasses, a skirt | I'm making a crown for my puppet.
q What does Ben's puppet have? | a hat | a crown, glasses | My puppet has a hat.
q Who asks the first question? | Ben | Zoe, the teacher | What are you making, Zoe?
t Zoe is making a puppet from a sock. | T | from a sock.
t Ben is using a glove. | F | He is using a big spoon.
t Ben's puppet has a hat. | T | My puppet has a hat.
o I'm making a puppet.
o I'm making a crown for my puppet.
o What are you making?
s puppet | pupet, puppit
s glove | gluv, glov
s spoon | spon, spune
s crown | crowne, croun
B track42 | Families making puppets.
b Listen. What are the families making? | puppet | cake, kite | Yes! Puppets.
b Listen again. Tap a thing they use. | spoon | ball, car | Yes! Spoons.
B track43 | Look at the pictures: things for a puppet.
b Listen. Tap a thing for the puppet. | crown | bed, bus | Yes! A crown.
r puppet | puppet | spoon, glove
r crown | crown | hat, socks
r I'm making a glove puppet. | glove | spoon, crown
k I'm making a puppet. | puppet
k I'm making a crown for my puppet. | crown
k I'm making a hat. | hat

L 4.3 | Colourful quilts with shapes | Name shapes and count them.
W circle | a round shape | @circle
W square | a shape with four sides the same | @square
W triangle | a shape with three sides | @triangle
W rectangle | a long shape with four sides | @rectangle
W diamond | a shape like a square standing on a corner | @diamond
W star | a shape with five points | @star
G How many…? I can see… | Ask ‘How many triangles can you see?’ Answer ‘I can see 5 triangles.’ | How many circles? I can see 3 circles.
g How ___ squares can you see? | many | much, more | How many…?
g I can see 4 ___. | triangles | triangle, a triangle | More than one: triangles.
g I'm cutting red ___. | squares | square, a squares | red squares
g She likes red ___ white. | and | or, with | red and white
g I can see ___ circle. | a | an, two | a circle
g He's cutting ___ triangles. | green | greens, a green | green triangles
g How many ___ can you see? | stars | star, a star | How many stars?
T Our quilt | description
> We are making a quilt.
> Mei is cutting red squares.
> Kim is cutting green triangles.
> I am cutting blue circles.
> How many shapes can you see?
q What are we making? | a quilt | a puppet, a hat | We are making a quilt.
q What is Mei cutting? | red squares | green triangles, blue circles | Mei is cutting red squares.
q What colour are Kim's triangles? | green | red, blue | green triangles.
q What am I cutting? | blue circles | red squares, stars | I am cutting blue circles.
q What shape is red? | square | circle, triangle | red squares.
t Mei is cutting red squares. | T | Mei is cutting red squares.
t Kim is cutting blue circles. | F | Kim is cutting green triangles.
t We are making a quilt. | T | We are making a quilt.
o I can see 3 triangles.
o She's cutting red squares.
o How many circles can you see?
s circle | sircle, circel
s square | sqare, squere
s triangle | triangel, tryangle
s star | starr, ster
B track44 | Read and listen: two children making pictures.
b Listen. What shape is the girl cutting? | square | circle, star | Yes! Squares.
b Listen. What shape is the boy cutting? | triangle | circle, diamond | Yes! Triangles.
r circle | circle | square, triangle
r diamond | diamond | star, rectangle
r I can see a rectangle. | rectangle | circle, star
k I can see 3 triangles. | triangle
k She's cutting red squares. | square
k I can see a star. | star

L 4.4 | Painting a mural | Say what people are doing.
W paint | you put colour on a picture with it | @paint
W jet | a very fast plane | @jet
W bridge | it goes over a river so you can cross | @bridge
W star | a shape with five points | @star
W house | a building where a family lives | @house
W teacher | the person who helps you learn | @teacher
G is …ing / are …ing | One person: ‘Liz is painting.’ More: ‘They are painting.’ | Liz is painting a jet. / The children are painting a picture.
g Liz ___ painting a jet. | is | are, am | One person: is.
g The children ___ painting. | are | is, am | More than one: are.
g Tom is ___ stars. | cutting | cut, cuts | is cutting
g They are painting ___ bridge. | a | an, two | a bridge
g The teacher ___ painting too. | is | are, am | One person: is.
g We ___ painting our school. | are | is, am | We are…
g She is painting a red ___. | jet | jets, a jet | a red jet
T Our big picture | description
> The children are painting a picture on the wall.
> Liz is painting a red jet.
> Emma and Ava are painting a gold bridge.
> Tom is cutting silver stars.
> The teacher is painting too!
q What is Liz painting? | a red jet | a bridge, stars | Liz is painting a red jet.
q Who is painting a bridge? | Emma and Ava | Liz, Tom | Emma and Ava are painting a gold bridge.
q What colour is the bridge? | gold | silver, red | a gold bridge.
q What is Tom doing? | cutting stars | painting a jet, sleeping | Tom is cutting silver stars.
q Is the teacher painting? | yes | no, it does not say | The teacher is painting too!
t Liz is painting a red jet. | T | Liz is painting a red jet.
t Tom is painting a bridge. | F | Tom is cutting stars.
t The teacher is painting too. | T | The teacher is painting too!
o Liz is painting a jet.
o They are painting a bridge.
o Tom is cutting stars.
s paint | pant, peint
s jet | jett, gat
s bridge | brige, bridj
s house | hous, howse
B track45 | Look and listen: children painting a picture.
b Listen. Tap what Liz is painting. | jet | bus, boat | Yes! A jet.
b Listen again. Tap what two girls are painting. | bridge | house, car | Yes! A bridge.
B track46 | A song about a bridge.
b Listen to the song. What is falling down? | bridge | boat, tree | Yes! The bridge.
r jet | jet | bridge, star
r paint | paint | jet, house
r They are painting a bridge. | bridge | jet, star
k Liz is painting a jet. | jet
k They are painting a bridge. | bridge
k Tom is cutting stars. | star

L 4.5 | Short e | Say and read words with the short e sound.
W egg | a hen lays it | @egg
W pen | you write with it | @pen
W hen | a bird on a farm that lays eggs | @hen
W bed | you sleep in it | @bed
W tent | a little house made of cloth | @tent
W jet | a very fast plane | @jet
G e as in hen | Many short words have the short e sound in the middle: h-e-n. | egg, pen, hen, bed, tent, ten
g The ___ has a pen. | hen | hat, hit | h-e-n: hen
g Meg has an ___. | egg | agg, ogg | e-g-g: egg
g I write with a ___. | pen | pan, pin | p-e-n: pen
g I sleep in my ___. | bed | bad, bid | b-e-d: bed
g Let's make a ___. | tent | tant, tint | t-e-n-t: tent
g I can count to ___. | ten | tan, tin | t-e-n: ten
g ___ rhymes with hen. | pen | pan, pin | hen, pen
T The red tent | story
> Let's make a tent!
> Look! A red tent next to the bed.
> Let's put the teddy in the tent.
> Let's put ten pens in the tent.
> This tent is the best!
q What do the children make? | a tent | a bed, a puppet | Let's make a tent!
q What colour is the tent? | red | blue, green | A red tent.
q Where is the tent? | next to the bed | under the table, in the garden | next to the bed.
q How many pens? | ten | two, five | ten pens.
q What goes in the tent first? | the teddy | the pens, the bed | Let's put the teddy in the tent.
t The tent is red. | T | A red tent.
t There are two pens. | F | There are ten pens.
t The tent is next to the bed. | T | next to the bed.
o Let's make a tent.
o The hen has a pen.
o This tent is the best!
s egg | eg, agg
s pen | pan, penn
s hen | han, henn
s tent | tant, tente
B track47 | Listen, look and say: words with short e.
b Listen. Tap a word you hear. | pen | cup, cap | Yes! Pen.
b Listen again. Tap a word you hear. | egg | bag, bug | Yes! Egg.
B track49 | A story: the tent.
b Listen to the story. What do the children make? | tent | cake, house | Yes! A tent.
b Listen again. What goes in the tent? | teddy | cat, dog | Yes! The teddy.
r pen | pen | hen, egg
r tent | tent | bed, jet
r The hen has a pen. | hen | egg, bed
k The hen has a pen. | hen
k Let's make a tent. | tent
k I sleep in my bed. | bed

L 4.6 | The Elves and the Shoemaker | Read and talk about a story.
W shoemaker | a person who makes shoes | @shoemaker
W elf | a very small magic person in stories | @elf
W shoes | you wear them on your feet | @shoes
W boots | big shoes that cover your feet and legs | @boots
W jacket | a short coat | @jacket
W sleep | close your eyes and rest at night | @sleep
G is making / are working | Say what people are doing in the story: ‘The elves are working.’ | The shoemaker is sleeping. / The elves are making shoes.
g The shoemaker ___ sleeping. | is | are, am | One person: is.
g The elves ___ working. | are | is, am | More than one: are.
g He ___ very tired. | is | are, am | He is tired.
g The elves are making ___. | shoes | shoe, a shoes | making shoes
g The shoemaker is ___ the shoes. | selling | sell, sells | is selling
g Thank ___, elves! | you | your, yours | Thank you!
g The elves ___ happy. | are | is, am | The elves are happy.
T The little helpers | story
> An old shoemaker is very tired.
> At night he is sleeping. Two little elves come in.
> The elves are making red shoes!
> In the morning, a lady buys the shoes.
> The shoemaker makes new jackets for the elves. Thank you!
q Who is tired? | the shoemaker | the elves, the lady | An old shoemaker is very tired.
q Who comes in at night? | two little elves | a cat, the lady | Two little elves come in.
q What colour are the shoes? | red | blue, black | red shoes!
q Who buys the shoes? | a lady | the elves, a boy | a lady buys the shoes.
q What does the shoemaker make for the elves? | new jackets | boots, hats | new jackets for the elves.
t The shoemaker is tired. | T | very tired.
t The elves make blue shoes. | F | They make red shoes.
t The shoemaker makes jackets for the elves. | T | new jackets for the elves.
o The shoemaker is sleeping.
o The elves are making shoes.
o Thank you, elves!
s shoes | shoos, shose
s boots | botes, buts
s elf | elff, alf
s sleep | slep, sleap
B track50 | A story from Germany: the elves and the shoemaker.
b Listen. Who makes shoes? | shoemaker | teacher, baby | Yes! The shoemaker.
b Listen again. Who helps the shoemaker? | elf | lion, rabbit | Yes! The elves.
b Listen again. What colour are the shoes the lady likes? | red | blue, green | Yes! Red shoes.
r elf | elf | shoemaker, boots
r boots | boots | shoes, jacket
r The shoemaker is sleeping. | sleep | elf, shoes
k The shoemaker is sleeping. | sleep
k The elves are making shoes. | elf
k Thank you, elves! | elf
""")),

("On the farm", "Listening and speaking", "Animals and machines on a farm, farm work, how plants and animals grow, vegetables and animal sounds, the short i sound and the little red hen.", parse("""
L 5.1 | What can you find on a farm? | Name animals and things on a farm.
W tractor | a strong farm machine with big wheels | @tractor
W cow | a big farm animal that gives us milk | @cow
W sheep | a farm animal with soft white wool | @sheep
W hen | a farm bird that lays eggs | @hen
W horse | a big animal you can ride | @horse
W goat | a farm animal with horns and a beard | @goat
G This is… / That's… | Near you: ‘This is my horse.’ Far away: ‘That's a cow.’ | This is a hen. / That's a tractor.
g ___ is my horse. | This | These, Those | This is…
g That's ___ cow. | a | an, two | That's a cow.
g This is ___ apple for you. | an | a, two | an apple
g Hello to the ___ on his tractor. | farmer | farmers, a farmer | the farmer
g I can see three ___. | sheep | sheeps, a sheep | one sheep, three sheep
g The ___ is in the field. | goat | goats, a goat | The goat is…
g That's ___ big tractor. | a | an, two | a big tractor
T A day on the farm | description
> This is our farm.
> Dad is on the red tractor.
> I give my horse an apple.
> The hens are next to the barn.
> The sheep and the goats are under the tree.
q Who is on the tractor? | Dad | Mum, the horse | Dad is on the red tractor.
q What colour is the tractor? | red | blue, green | the red tractor.
q What do I give my horse? | an apple | milk, an egg | I give my horse an apple.
q Where are the hens? | next to the barn | under the tree, on the tractor | next to the barn.
q Where are the sheep? | under the tree | in the house, on the tractor | under the tree.
t Dad is on the tractor. | T | Dad is on the red tractor.
t The tractor is blue. | F | It is red.
t The sheep are under the tree. | T | under the tree.
o This is my horse.
o That's a tractor.
o The hens are next to the barn.
s cow | cou, kow
s sheep | sheap, shep
s horse | hors, horce
s goat | gote, goet
B track52 | Listen, point and say: things on a farm.
b Listen. Tap a farm animal you hear. | cow | bus, kite | Yes! A cow.
b Listen again. Tap a farm animal you hear. | horse | car, boat | Yes! A horse.
B track55 | A poem: hello to the farm.
b Listen to the poem. What is the farmer on? | tractor | bus, bicycle | Yes! A tractor.
r tractor | tractor | cow, goat
r sheep | sheep | hen, horse
r That's a goat. | goat | cow, sheep
k This is my horse. | horse
k That's a tractor. | tractor
k Hello, hens! | hen

L 5.2 | Living on the farm | Say what people are doing on a farm.
W farmer | a person who works on a farm | @farmer
W feed | give food to an animal | @feed
W pick | take fruit off a plant or tree | @pick
W plant | a living thing that grows in the ground | @plant
W seed | a small thing a plant grows from | @seed
W water | a clear drink; plants need it too | @water
G Are you…ing? Yes, I am. / No, I'm not. | Ask ‘Are you picking apples?’ Answer ‘Yes, I am.’ or ‘No, I'm not.’ | Are you feeding the hens? Yes, I am.
g Are you ___ apples? | picking | pick, picks | Are you picking…?
g Are you feeding the hens? Yes, I ___. | am | is, are | Yes, I am.
g Are you planting seeds? No, I'm ___. | not | no, don't | No, I'm not.
g They are planting ___. | seeds | seed, a seeds | planting seeds
g She is ___ the hens. | feeding | feed, feeds | is feeding
g Plants need ___ to grow. | water | waters, a water | need water
g He is driving ___ tractor. | a | an, two | a tractor
T Farm helpers | description
> Grandpa and I are planting seeds.
> My sister is feeding the hens.
> Dad is driving the tractor.
> Mum is picking strawberries.
> Plants need water and sun to grow.
q What are Grandpa and I doing? | planting seeds | feeding the hens, driving | planting seeds.
q Who is feeding the hens? | my sister | Dad, Mum | My sister is feeding the hens.
q What is Dad driving? | the tractor | a bus, a car | Dad is driving the tractor.
q What is Mum picking? | strawberries | apples, seeds | Mum is picking strawberries.
q What do plants need? | water and sun | milk, eggs | Plants need water and sun.
t Grandpa is planting seeds. | T | Grandpa and I are planting seeds.
t Mum is driving the tractor. | F | Dad is driving the tractor.
t Plants need water. | T | Plants need water and sun.
o Are you picking apples?
o Yes, I am.
o She is feeding the hens.
s farmer | farmr, fermer
s feed | fead, fed
s plant | plent, plan
s seed | sead, sed
B track56 | Interviews with farm families.
b Listen. Tap a thing the families are doing. | feed | sleep, swim | Yes! Feeding the animals.
b Listen again. What is one family driving? | tractor | boat, jet | Yes! A tractor.
B track57 | Read and listen: living things.
b Listen. Tap a living thing. | plant | rock, computer | Yes! A plant is a living thing.
r farmer | farmer | feed, pick
r seed | seed | plant, water
r She is feeding the hens. | feed | pick, seed
k Are you picking apples? | pick
k Yes, I am. | farmer
k She is feeding the hens. | feed

L 5.3 | Life cycles | Say how a plant and a hen grow.
W seed | a small thing a plant grows from | @seed
W bean | a long green vegetable with seeds inside | @bean
W plant | a living thing that grows in the ground | @plant
W egg | a hen lays it | @egg
W chick | a baby hen | @chick
W hen | a farm bird that lays eggs | @hen
G First… then… | Say what happens in order: ‘First a seed, then a plant.’ | The chick grows. Then it becomes a hen.
g The seed ___ into a plant. | grows | grow, growing | The seed grows…
g A chick ___ inside the egg. | grows | grow, growing | A chick grows…
g The chick ___ out of the egg. | comes | come, coming | The chick comes out…
g The chick becomes ___ hen. | a | an, two | a hen
g The hen ___ an egg. | lays | lay, laying | The hen lays…
g A bean grows ___ the plant. | on | in to, at | on the plant
g ___, a seed is planted. | First | One, Firstly of | First, …
T The life of a hen | description
> First, there is an egg.
> A tiny chick grows inside the egg.
> Then the chick comes out of the egg.
> The yellow chick eats and grows.
> The chick becomes a hen. The hen lays an egg!
q What is there first? | an egg | a chick, a hen | First, there is an egg.
q What grows inside the egg? | a chick | a seed, a bean | A tiny chick grows inside the egg.
q What colour is the chick? | yellow | red, black | The yellow chick
q What does the chick become? | a hen | a duck, a cow | The chick becomes a hen.
q What does the hen lay? | an egg | a seed, a bean | The hen lays an egg!
t A chick grows inside the egg. | T | A tiny chick grows inside the egg.
t The chick is red. | F | The chick is yellow.
t The hen lays an egg. | T | The hen lays an egg!
o First, there is an egg.
o The chick becomes a hen.
o The seed grows into a plant.
s seed | sead, sed
s bean | been, bene
s chick | chik, chikk
s egg | eg, eeg
B track58 | Listen and read: the life of a bean.
b Listen. Tap what is planted in the ground. | seed | rock, ball | Yes! A seed.
B track59 | Listen and read: the life of a hen.
b Listen. Tap what comes out of the egg. | chick | cat, dog | Yes! A chick.
b Listen again. Tap what the hen lays. | egg | ball, apple | Yes! An egg.
r bean | bean | seed, plant
r chick | chick | hen, egg
r The hen lays an egg. | egg | chick, seed
k First, there is an egg. | egg
k The chick becomes a hen. | hen
k The seed grows into a plant. | plant

L 5.4 | What is happening on the farm? | Ask and answer about vegetables and animals.
W carrot | a long orange vegetable | @carrot
W potato | a vegetable that grows under the ground | @potato
W onion | a round vegetable with many layers | @onion
W pepper | a red, green or yellow vegetable | @pepper
W tomato | a round red fruit we eat like a vegetable | @tomato
W duck | a bird that swims and says quack | @duck
G Is it…? / Are they…? Yes, … No, … | Ask ‘Are the carrots in the ground?’ Answer ‘Yes, they are.’ | Is the duck saying quack? Yes, it is.
g Are the carrots in the ground? Yes, they ___. | are | is, am | Yes, they are.
g Is the girl picking peppers? Yes, she ___. | is | are, am | Yes, she is.
g ___ the potatoes under the ground? | Are | Is, Am | Are they…?
g The cow says ___. | moo | quack, baa | A cow says moo.
g The duck says ___. | quack | moo, woof | A duck says quack.
g ___ the duck swimming? Yes, it is. | Is | Are, Am | Is it…?
g Tomatoes grow ___ the ground. | above | upper, top | above the ground
T The vegetable garden | dialogue
> Sam: Are the carrots in the ground?
> Nana: Yes, they are. The potatoes are in the ground too.
> Sam: Are the tomatoes in the ground?
> Nana: No, they're not. They grow above the ground.
> Sam: Listen! The duck is saying quack!
q Where are the carrots? | in the ground | above the ground, in a bag | Yes, they are … in the ground.
q Are the potatoes in the ground? | yes | no, it does not say | The potatoes are in the ground too.
q Where do tomatoes grow? | above the ground | in the ground, in water | They grow above the ground.
q What is the duck saying? | quack | moo, woof | The duck is saying quack!
q Who answers Sam? | Nana | Dad, the duck | Nana: Yes, they are.
t Carrots grow in the ground. | T | Yes, they are.
t Tomatoes grow in the ground. | F | They grow above the ground.
t The duck says quack. | T | The duck is saying quack!
o Are the carrots in the ground?
o Yes, they are.
o The duck says quack.
s carrot | carot, carrut
s potato | potatoe, poteto
s onion | onoin, oneon
s tomato | tomatoe, tomoto
B track60 | Listen to the animals.
b Listen. Which animal says moo? | cow | duck, cat | Yes! A cow says moo.
b Listen again. Which animal says quack? | duck | cow, dog | Yes! A duck says quack.
B track61 | A song about a farm.
b Listen to the song. Tap the animal in the song. | cow | lion, fish | Yes! A cow.
r potato | potato | onion, carrot
r pepper | pepper | tomato, onion
r The carrots are in the ground. | carrot | pepper, tomato
k Are the carrots in the ground? | carrot
k Yes, they are. | potato
k The duck says quack. | duck

L 5.5 | Short i | Say and read words with the short i sound.
W pig | a pink farm animal | @pig
W fish | an animal that lives and swims in water | @fish
W ship | a very big boat | @ship
W chick | a baby hen | @chick
W big | not small | @big
W kick | hit a ball with your foot | @kick
G i as in pig | Many short words have the short i sound in the middle: p-i-g. | pig, big, fish, ship, kick
g A ___ pig! | big | bag, bug | b-i-g: big
g The ___ can swim. | fish | fash, fush | f-i-sh: fish
g The fish is fixing a ___. | ship | shop, shap | sh-i-p: ship
g The ___ is yellow. | chick | check, chuck | ch-i-ck: chick
g I can ___ the ball. | kick | keck, kack | k-i-ck: kick
g The ___ is pink. | pig | peg, pag | p-i-g: pig
g ___ rhymes with big. | pig | peg, pug | big, pig
T Fix-It Fish | story
> This fish can fix things.
> He is fixing a big ship.
> He is fixing a swing for the little fish.
> Can you fix my wing, please? Yes, I can!
> Thank you, Fix-It Fish! You're welcome!
q What can the fish do? | fix things | fly, sing | This fish can fix things.
q What is he fixing first? | a big ship | a swing, a wing | He is fixing a big ship.
q Who is the swing for? | the little fish | the bird, the pig | a swing for the little fish.
q What does the bird say at the end? | Thank you | Goodbye, Help | Thank you, Fix-It Fish!
q Is the ship big or little? | big | little, tiny | a big ship.
t The fish can fix things. | T | This fish can fix things.
t The ship is little. | F | It is a big ship.
t The fish fixes a swing. | T | He is fixing a swing.
o This fish can fix things.
o He is fixing a big ship.
o Thank you, Fix-It Fish!
s pig | pigg, peg
s fish | fesh, fich
s ship | shipp, sheep
s big | bigg, beg
B track62 | Listen, look and say: words with short i.
b Listen. Tap a word you hear. | chick | duck, cat | Yes! Chick.
b Listen again. Tap a word you hear. | big | small, hot | Yes! Big.
r fish | fish | ship, pig
r chick | chick | pig, fish
r A big pig. | pig | chick, ship
k This fish can fix things. | fish
k He is fixing a big ship. | ship
k I can kick the ball. | kick

L 5.6 | The Little Red Hen | Read and act out a story about helping.
W hen | a farm bird that lays eggs | @hen
W duck | a bird that swims and says quack | @duck
W chick | a baby hen | @chick
W wheat | a plant we make flour and bread from | @wheat
W bread | food made from flour; you make toast with it | @bread
W eat | put food in your mouth | @eat
G Can you help me…? / Sorry, I'm busy. | Ask for help: ‘Can you help me, please?’ | Can you help me pick the wheat? Sorry, I'm busy.
g Can you ___ me, please? | help | helps, helping | Can you help me?
g Sorry, I'm ___. | busy | bussy, a busy | Sorry, I'm busy.
g I am ___ bread today. | making | make, makes | I am making…
g I am picking the wheat ___. | myself | me, my | myself
g Can we ___ your bread? | eat | eats, eating | Can we eat…?
g Thank you. You are very ___. | helpful | help, helps | You are very helpful.
g The hen ___ the bread. | makes | make, making | The hen makes…
T The Little Red Hen | story
> Little Red Hen finds some wheat.
> "Can you help me pick the wheat?" "Sorry, I'm busy," say Duck and Chick.
> So Little Red Hen picks the wheat herself.
> She makes bread. It smells good!
> "Can we eat the bread?" "Yes, but now you can help me wash the dishes!"
q What does Little Red Hen find? | wheat | an egg, a fish | Little Red Hen finds some wheat.
q Who says ‘Sorry, I'm busy’? | Duck and Chick | the farmer, the cow | say Duck and Chick.
q Who picks the wheat? | Little Red Hen | Duck, Chick | picks the wheat herself.
q What does she make? | bread | cake, soup | She makes bread.
q What must Duck and Chick do at the end? | wash the dishes | pick wheat, sleep | help me wash the dishes!
t Duck and Chick help pick the wheat. | F | They say they are busy.
t Little Red Hen makes bread. | T | She makes bread.
t The bread smells good. | T | It smells good!
o Can you help me, please?
o Sorry, I'm busy.
o I am making bread.
s wheat | weat, wheet
s bread | bred, braed
s duck | duk, dack
s chick | chik, chek
B track65 | A story told in many countries: the little red hen.
b Listen. Who is making bread? | hen | cow, lion | Yes! The little red hen.
b Listen again. What does the hen pick? | wheat | apple, flower | Yes! The wheat.
b Listen again. What do they all eat at the end? | bread | cake, rice | Yes! The bread.
r wheat | wheat | bread, hen
r duck | duck | chick, hen
r I am making bread. | bread | wheat, duck
k Can you help me, please? | hen
k Sorry, I'm busy. | duck
k I am making bread. | bread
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
    "1.0": [("head", "Touch your head."), ("knees", "Touch your knees."), ("toes", "Touch your toes.")],
    "1.1": [("table", "I can see a table."), ("computer", "I can see a computer."), ("chair", "I can see two chairs.")],
    "1.2": [("red", "My favourite colour is red."), ("blue", "My favourite colour is blue."), ("yellow", "My favourite colour is yellow.")],
    "1.3": [("read", "I read at school."), ("sing", "I sing at school."), ("bus", "I go to school by bus.")],
    "1.4": [("boy", "This is my friend. He is a boy."), ("girl", "This is my friend. She is a girl."), ("happy", "She is happy.")],
    "1.5": [("apple", "A is for apple."), ("book", "B is for book."), ("cat", "C is for cat.")],
    "1.6": [("bird", "I see a bird."), ("tree", "I see a tree."), ("lizard", "I see a lizard on the wall.")],
    "2.1": [("mother", "This is my mother."), ("father", "This is my father."), ("baby", "This is my baby brother.")],
    "2.2": [("eat", "We eat dinner at home."), ("games", "We play games."), ("sleep", "I sleep in my bed.")],
    "2.3": [("house", "There is 1 house."), ("window", "There are 4 windows."), ("tree", "There are 2 trees.")],
    "2.4": [("bread", "I eat bread for breakfast."), ("banana", "I like bananas."), ("egg", "My brother eats eggs.")],
    "2.5": [("hat", "A cat has a hat."), ("map", "The cat has a map."), ("bag", "I have a bag.")],
    "2.6": [("sing", "We like to sing."), ("ball", "We like to play football."), ("milk", "Milk is on the list.")],
    "3.1": [("throw", "I can throw the ball."), ("catch", "I can catch the ball."), ("kick", "I can kick the ball.")],
    "3.2": [("swim", "Can you swim? Yes, I can."), ("jump", "I can jump."), ("fly", "No, I can't fly.")],
    "3.3": [("paper", "Paper wins!"), ("rock", "Rock wins!"), ("win", "You win! Well played!")],
    "3.4": [("on", "The duck is on the table."), ("under", "The duck is under the table."), ("nextto", "The duck is next to the table.")],
    "3.5": [("sun", "The duck runs in the sun."), ("cup", "I drink from a cup."), ("truck", "A big red truck comes.")],
    "3.6": [("rabbit", "Help! A scary sound!"), ("nut", "A nut fell into the pond."), ("lion", "It's not scary.")],
    "4.1": [("dress", "She's wearing a red dress."), ("jacket", "He's wearing a blue jacket."), ("glasses", "I'm wearing glasses.")],
    "4.2": [("puppet", "I'm making a puppet."), ("crown", "I'm making a crown for my puppet."), ("hat", "I'm making a hat.")],
    "4.3": [("triangle", "I can see 3 triangles."), ("square", "She's cutting red squares."), ("star", "I can see a star.")],
    "4.4": [("jet", "Liz is painting a jet."), ("bridge", "They are painting a bridge."), ("star", "Tom is cutting stars.")],
    "4.5": [("hen", "The hen has a pen."), ("tent", "Let's make a tent."), ("bed", "I sleep in my bed.")],
    "4.6": [("sleep", "The shoemaker is sleeping."), ("elf", "The elves are making shoes."), ("shoes", "Thank you, elves!")],
    "5.1": [("horse", "This is my horse."), ("tractor", "That's a tractor."), ("hen", "Hello, hens!")],
    "5.2": [("pick", "Are you picking apples?"), ("farmer", "Yes, I am."), ("feed", "She is feeding the hens.")],
    "5.3": [("egg", "First, there is an egg."), ("hen", "The chick becomes a hen."), ("plant", "The seed grows into a plant.")],
    "5.4": [("carrot", "Are the carrots in the ground?"), ("potato", "Yes, they are."), ("duck", "The duck says quack.")],
    "5.5": [("fish", "This fish can fix things."), ("ship", "He is fixing a big ship."), ("kick", "I can kick the ball.")],
    "5.6": [("hen", "Can you help me, please?"), ("duck", "Sorry, I'm busy."), ("bread", "I am making bread.")],
    "6.1": [("eyes", "I see with my eyes."), ("ears", "I hear with my ears."), ("nose", "I smell with my nose.")],
    "6.2": [("big", "The elephant is big."), ("small", "The mouse is small."), ("cold", "The ice is cold.")],
}

# words said with no 'a' or 'the' in the video (greetings, plurals, colours, actions, describing words, in/on/under, food you cannot count)
BARE = {"hello", "goodbye", "blocks", "in", "on", "under", "red", "blue", "yellow", "green", "pink", "orange", "shoes", "socks",
        "run", "jump", "swim", "fly", "eat", "sleep", "eyes", "ears", "hands", "feet", "big", "small", "hot", "cold", "loud", "quiet",
        "bread", "milk", "rice", "head", "knees", "toes", "shoulders", "black", "white", "read", "write", "sing", "happy", "surprised", "grass", "eat", "dance", "games", "tv", "sleep", "noodles", "soup", "chicken", "music", "carrot", "throw", "catch", "roll", "hit", "kick", "bounce", "jump", "run", "swim", "fly", "water", "win", "on", "under", "next to", "paper", "scissors", "feed", "pick", "big", "water"}
