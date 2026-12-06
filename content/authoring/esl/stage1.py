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
        "bread", "milk", "rice", "head", "knees", "toes", "shoulders", "black", "white", "read", "write", "sing", "happy", "surprised", "grass", "eat", "dance", "games", "tv", "sleep", "noodles", "soup", "chicken", "music", "carrot"}
