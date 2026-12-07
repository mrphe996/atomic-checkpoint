# -*- coding: utf-8 -*-
"""Camday ESL Stage 2 (ages 6–7), following the order of Cambridge Global English 2 (Starter + Units 1–9, lessons x.1–x.6).
Original texts and questions written by the Camday teaching team; book recordings are referenced by track (cup:ge2/trackNN),
never copied. Pictures are Camday's own drawings ('@name')."""
from ekit import parse

REBUILT = True
UNITS = [
("A day at school", "Listening and speaking", "Making friends, the calendar, things in our classroom, what we do every day, parts of a book, whose things these are, short vowel sounds and our school.", parse("""
L 1.0 | Welcome! | Say your name, spell it and say what you like.
W friend | a person you like and play with | @friend
W ice cream | a cold sweet food | @icecream
W ball | a round toy you kick or throw | @ball
W flower | a pretty plant with petals | @flower
W cake | a sweet food for a birthday | @cake
W calendar | it shows the days and months | @calendar
G He likes… / She likes… | Say what a friend likes: ‘He likes football.’ ‘She likes flowers.’ | This is my friend. Her name is Ana. She likes flowers.
g This is my friend. ___ name is Ana. | Her | She, His | A girl: her name.
g This is Tom. ___ name is Tom. | His | Her, He | A boy: his name.
g She ___ flowers. | likes | like, liking | She likes…
g He likes ___. | ice cream | ice creams cone, a ice cream | He likes ice cream.
g My birthday is in ___. | May | Monday, morning | Months: January, February… May.
g How do you ___ your name? | spell | spells, spelling | How do you spell…?
g I like cake ___ ice cream. | and | but, or | I like cake and ice cream.
T Meet my friend | dialogue
> Amara: Hello! This is my friend. Her name is Rani.
> Rani: Hello! I like flowers and trees.
> Amara: I like football and ice cream.
> Rani: My birthday is in May. I love birthday cake!
> Amara: Goodbye, Rani! See you tomorrow.
q What is Amara's friend's name? | Rani | Amara, May | Her name is Rani.
q What does Rani like? | flowers and trees | football, cake and milk | I like flowers and trees.
q What does Amara like? | football and ice cream | flowers, trees | I like football and ice cream.
q When is Rani's birthday? | in May | in June, today | My birthday is in May.
q What does Amara say at the end? | Goodbye, Rani! | Hello!, Thank you! | Goodbye, Rani!
t Rani likes flowers. | T | I like flowers and trees.
t Amara likes trees. | F | Amara likes football and ice cream.
t Rani's birthday is in May. | T | My birthday is in May.
o This is my friend.
o Her name is Rani.
o She likes flowers.
s friend | freind, frend
s flower | flowr, flawer
s cake | caik, kake
s ball | bal, boll
e cake | cake
e ball | ball
B ge2/track01 | A girl introduces her new friend.
b Listen. What does the friend like? | tree | car, bed | Yes! She likes trees.
B ge2/track03 | A hello and goodbye chant.
b Listen. What food do you hear? | bread | cake, apple | Yes! Bread and butter.
B ge2/track05 | A song about the months of the year.
b Listen. What is the song about? | calendar | ball, cow | Yes! The months of the year.
r friend | friend | ball, cake
r calendar | calendar | flower, icecream
r She likes flowers. | flower | ball, cake
k This is my friend. | friend
k She likes flowers. | flower
k My birthday is in May. | cake

L 1.1 | Words around us | Name things in the classroom and the days of the week.
W book | it has pages with words and pictures | @book
W map | a picture of the world or a place | @map
W calendar | it shows the days and months | @calendar
W clock | it tells you the time | @clock
W tablet | a small flat computer you touch | @tablet
W train | it goes on a track and has many cars | @train
G How many…? There is… / There are… | Ask and answer: ‘How many books are there?’ ‘There is one clock. There are three books.’ | There is one clock. / There are three books.
g How ___ books are there? | many | much, more | How many…?
g There ___ one clock. | is | are, am | One thing: there is.
g There ___ three books. | are | is, am | More than one: there are.
g There is one ___. | map | maps, mapes | There is one map.
g There are two ___. | tablets | tablet, tablets's | There are two tablets.
g Today is ___. | Monday | May, morning | Days: Monday, Tuesday…
g What day is it ___? | today | yesterday's, todays | What day is it today?
T Open a book | poem
> Open a book and what do you see?
> Lions and trains and a big green tree.
> Maps of the world and a clock on the wall,
> Kings and queens and a football ball.
> Open a book. Come and read with me!
q What can you see in the book? | lions and trains | cows and cars, cakes | Lions and trains and a big green tree.
q What colour is the tree? | green | red, blue | a big green tree.
q Where is the clock? | on the wall | on the table, in a bag | a clock on the wall
q What can you see of the world? | maps | trains, kings | Maps of the world
q What does the poem ask you to do? | read with me | sleep, eat | Come and read with me!
t There is a tree in the book. | T | a big green tree.
t The clock is on the table. | F | It is on the wall.
t The poem asks you to read. | T | Come and read with me!
o There is one clock.
o There are three books.
o Today is Monday.
s book | buk, boock
s clock | clok, klock
s train | trane, tran
s map | mapp, mep
e map | map
e book | book
B ge2/track09 | Listen, point and say: book, map, calendar, clock, tablet.
b Listen. Tap a word you hear. | clock | cat, bed | Yes! Clock.
B ge2/track08 | A song about the days of the week.
b Listen. What is the song about? | calendar | ball, fish | Yes! The days of the week.
B ge2/track10 | A poem about opening a book.
b Listen. Tap something in the poem. | train | cake, bed | Yes! Trains.
r tablet | tablet | book, clock
r clock | clock | map, train
r There are three books. | book | clock, map
k There is one clock. | clock
k There are three books. | book
k Today is Monday. | calendar

L 1.2 | Our busy classroom | Talk about the time, the days and what we do at school.
W sing | make music with your voice | @sing
W read | look at words and understand them | @read
W paint | colour a picture with a brush | @paint
W write | put words on paper with a pencil | @write
W music | the sounds we sing and play | @music
W clock | it tells you the time | @clock
G He sings. / They sing. | Add -s for he, she or one person: ‘The children sing. Marco sings.’ | On Monday, Marco sings. / The children read.
g The children ___. | sing | sings, singing | They sing.
g Marco ___ on Tuesday. | sings | sing, singing | He sings: add -s.
g The children ___ books. | read | reads, reading | They read.
g Marco ___ a book. | reads | read, readings | He reads.
g She ___ a picture. | paints | paint, painting | She paints.
g It's three ___. | o'clock | clock, o'clocks | It's three o'clock.
g What ___ is it? | time | times, clock | What time is it?
T Marco's week | text
> On Monday, Marco sings in music class.
> On Tuesday, he reads a book about trains.
> On Wednesday, he paints a big red sun.
> On Thursday, he writes his name in a card.
> On Friday at three o'clock, he goes home and plays!
q What does Marco do on Monday? | he sings | he paints, he reads | On Monday, Marco sings in music class.
q What is his book about? | trains | lions, cakes | he reads a book about trains.
q What does he paint on Wednesday? | a big red sun | a blue car, a tree | he paints a big red sun.
q What does he write on Thursday? | his name | a song, a book | he writes his name in a card.
q What time does he go home on Friday? | three o'clock | one o'clock, ten o'clock | at three o'clock, he goes home
t Marco sings on Monday. | T | On Monday, Marco sings.
t Marco paints on Tuesday. | F | On Tuesday he reads.
t He goes home at three o'clock. | T | at three o'clock, he goes home
o Marco sings.
o The children read.
o It's three o'clock.
s sing | sinng, seng
s read | reed, red
s write | rite, wright
s paint | pant, paynt
e sing | sing
e paint | paint
B ge2/track11 | Marco does different things on different days.
b Listen. Tap something Marco does. | sing | sleep, swim | Yes! He sings.
r paint | paint | sing, read
r write | write | paint, music
r Marco reads a book. | read | sing, paint
k Marco sings. | sing
k The children read. | read
k It's three o'clock. | clock

L 1.3 | Inside a book | Talk about the title, the author and the pages of a book.
W title | the name of a book or a story | @title
W author | the person who writes a book | @author
W page | one side of the paper in a book | @book
W crayon | you colour pictures with it | @crayon
W paint | colour a picture with a brush | @paint
W uniform | the same clothes all the children wear at school | @uniform
G What is the title? Who is the author? | Ask about a book: ‘What is the title?’ ‘Who is the author?’ | The title is ‘My School’. / The author is Ana Lee.
g What is the ___ of the book? | title | author, page | The title is the name of the book.
g ___ is the author? | Who | What, Where | Who is the author?
g The ___ writes the book. | author | title, page | The author writes it.
g Turn to ___ six. | page | title, author | Turn to page six.
g The children ___ uniforms. | wear | wears, wearing | They wear uniforms.
g We paint ___ art class. | in | on, at | in art class
g Li Na ___ her picture. | shows | show, showing | She shows…
T Our art class | text
> This book is called ‘Our Art Class’. The author is Mr Lee.
> On page two, the children wear blue uniforms.
> On page four, they paint big flowers.
> On page six, Li Na colours a cat with her crayons.
> On page eight, everyone shows their pictures. Well done!
q What is the title of the book? | Our Art Class | Mr Lee, Page Two | This book is called ‘Our Art Class’.
q Who is the author? | Mr Lee | Li Na, the children | The author is Mr Lee.
q What colour are the uniforms? | blue | red, green | the children wear blue uniforms.
q What do they paint on page four? | big flowers | a cat, a sun | they paint big flowers.
q What does Li Na colour? | a cat | a dog, a tree | Li Na colours a cat with her crayons.
t The author is Mr Lee. | T | The author is Mr Lee.
t The uniforms are red. | F | They are blue.
t Li Na uses crayons. | T | with her crayons.
o What is the title?
o Who is the author?
o Turn to page six.
s title | titel, tittle
s page | paje, paig
s crayon | crayen, crain
s author | auther, arthor
e page | page
e crayon | crayon
r author | author | title, crayon
r crayon | crayon | paint, uniform
r The children wear uniforms. | uniform | crayon, book
k What is the title? | title
k Who is the author? | author
k I like art class. | paint

L 1.4 | Talking about possessions | Say who things belong to.
W backpack | a bag you carry on your back | @backpack
W phone | you talk to people with it | @phone
W jumper | a warm top you wear | @jumper
W key | you open a door with it | @key
W sunglasses | dark glasses for the sun | @sunglasses
W pencil | you write with it | @pencil
G Lucy's… / mine / yours | Say who has it: ‘It's Lucy's backpack.’ ‘Is it yours?’ ‘Yes, it's mine.’ | This is Jack's jumper. / Is this your phone? Yes, it's mine.
g This is ___ backpack. | Lucy's | Lucy, Lucys | Lucy's = it belongs to Lucy.
g Is this your phone? Yes, it's ___. | mine | my, me | It's mine.
g Is this ___ key? | your | yours, you | your key
g Is it ___? No, it's Jack's. | yours | your, you | Is it yours?
g ___ backpack? The red one. | Which | Who, What | Which backpack?
g She ___ a yellow jumper. | has | have, haves | She has…
g He has two ___. | keys | key, keyes | two keys
T The mixed-up backpacks | dialogue
> Teacher: Oh no! The backpacks are all mixed up!
> Jill: Is this backpack yours, Jing?
> Jing: No, it isn't. Mine is blue with white stars.
> Jill: This red one is mine. It has my phone and my sunglasses.
> Jing: Look! A blue backpack with stars. It's mine! Thank you!
q What is the problem? | the backpacks are mixed up | the keys are lost, it is raining | The backpacks are all mixed up!
q What colour is Jing's backpack? | blue with white stars | red, yellow | Mine is blue with white stars.
q What colour is Jill's backpack? | red | blue, green | This red one is mine.
q What is in Jill's backpack? | her phone and her sunglasses | a cake, a ball | It has my phone and my sunglasses.
q What does Jing say at the end? | Thank you! | Goodbye!, Oh no! | It's mine! Thank you!
t Jing's backpack has stars. | T | blue with white stars.
t Jill's backpack is blue. | F | Jill's backpack is red.
t Jill's phone is in her backpack. | T | It has my phone.
o Is this yours?
o Yes, it's mine.
o This is Lucy's backpack.
s phone | fone, phon
s key | kee, kay
s jumper | jumpar, jamper
s pencil | pensil, pencel
e key | key
e phone | phone
B ge2/track12 | Children on a trip find their backpacks.
b Listen. What is mixed up? | backpack | cow, cake | Yes! The backpacks.
r jumper | jumper | key, phone
r sunglasses | sunglasses | pencil, backpack
r Is this your key? | key | phone, jumper
k Is this yours? | backpack
k Yes, it's mine. | phone
k This is Lucy's backpack. | backpack

L 1.5 | Review of short vowels | Say and read words with the short vowel sounds a, e, i, o, u.
W apple | a round red or green fruit | @apple
W egg | a hen lays it | @egg
W insect | a small animal with six legs | @bug
W octopus | a sea animal with eight arms | @octopus
W umbrella | it keeps you dry in the rain | @umbrella
W ship | a big boat | @ship
G a, e, i, o, u | The vowels are a, e, i, o and u. Short vowels: a as in apple, e as in egg, i as in insect, o as in octopus, u as in umbrella. | cat, hen, fish, box, duck / sh: ship, ch: chips
g ___ is for apple. | A | E, U | a – apple
g E is for ___. | egg | apple, octopus | e – egg
g I is for ___. | insect | umbrella, egg | i – insect
g O is for ___. | octopus | apple, egg | o – octopus
g U is for ___. | umbrella | insect, apple | u – umbrella
g The ___ is in the box. | cat | cet, cot | c-a-t
g Ship starts with ___. | sh | ch, th | sh – ship
T A, E, I, O, U | poem
> A is for apple, red and round.
> E is for egg, white on the ground.
> I is for insect, small and quick.
> O is for octopus, eight arms that stick.
> U is for umbrella. Rain, go away!
q What is red and round? | the apple | the egg, the insect | A is for apple, red and round.
q What colour is the egg? | white | red, blue | E is for egg, white on the ground.
q What is small and quick? | the insect | the octopus, the umbrella | I is for insect, small and quick.
q How many arms has the octopus? | eight | six, two | eight arms that stick.
q What is U for? | umbrella | apple, egg | U is for umbrella.
t The apple is red. | T | A is for apple, red and round.
t The egg is blue. | F | It is white.
t The octopus has eight arms. | T | eight arms that stick.
o A is for apple.
o E is for egg.
o U is for umbrella.
s apple | aple, appel
s egg | eg, eeg
s ship | shipp, chip
s umbrella | umbrela, ambrella
e egg | egg
e ship | ship
B ge2/track13 | A song about the alphabet.
b Listen. What is the song about? | abcblocks | cake, car | Yes! The alphabet.
B ge2/track14 | Listen, point and say: insect, umbrella, egg, octopus, apple.
b Listen. Tap a word you hear. | umbrella | cake, bus | Yes! Umbrella.
B ge2/track15 | Find the vowel in the middle.
b Listen. Tap a word you hear. | hen | cow, bus | Yes! Hen.
r octopus | octopus | apple, egg
r apple | apple | egg, bug
r A ship on the sea. | ship | apple, umbrella
k A is for apple. | apple
k E is for egg. | egg
k U is for umbrella. | umbrella

L 1.6 | My school | Read and talk about a school day.
W school | a place where children learn | @school
W desk | a table where you work at school | @desk
W window | you look outside through it | @window
W map | a picture of the world or a place | @map
W jacket | a short coat | @jacket
W notebook | a small book you write in | @notebook
G I… / We… | Say ‘I’ for you and ‘we’ for you and your friends: ‘I go to school.’ ‘We play outside.’ | I am in the second grade. / We play outside at break time.
g ___ am in the second grade. | I | We, My | I am…
g ___ play outside at break time. | We | I, Our | We play…
g ___ teacher is Ms Cruz. | My | I, Me | my teacher
g There ___ windows in my classroom. | are | is, am | There are windows.
g I put my homework in my ___. | backpack | window, map | in my backpack
g I ___ my jacket on. | put | puts, putting | I put…
g There is a map ___ the wall. | on | in, at | on the wall
T Our school day | text
> My name is Leo. I am in the second grade.
> In my classroom there are desks and big windows.
> There is a map of the world on the wall.
> At break time we play outside and eat a snack.
> At three o'clock, I put on my jacket and go home.
q What grade is Leo in? | the second grade | the first grade, the fifth grade | I am in the second grade.
q What is on the wall? | a map of the world | a clock, a cat | There is a map of the world on the wall.
q What do they do at break time? | play outside and eat a snack | read, sleep | we play outside and eat a snack.
q When does Leo go home? | at three o'clock | at one o'clock, at night | At three o'clock… go home.
q What does Leo put on? | his jacket | his hat, his shoes | I put on my jacket.
t There are big windows. | T | desks and big windows.
t They play inside at break time. | F | They play outside.
t Leo goes home at three o'clock. | T | At three o'clock…
o I go to school.
o We play outside.
o There is a map on the wall.
s school | scool, skool
s desk | desc, dask
s window | windo, windaw
s jacket | jaket, jackit
e desk | desk
e school | school
B ge2/track16 | A boy writes a book about his school.
b Listen. What is on the wall? | map | cow, boat | Yes! A map of the world.
b Listen again. What does he put on to go home? | jacket | skirt, crown | Yes! His jacket.
r window | window | desk, map
r notebook | notebook | jacket, school
r There is a map on the wall. | map | window, desk
k I go to school. | school
k We play outside. | ball
k There is a map on the wall. | map
""")),

("Good neighbours", "Listening and speaking", "People who work in our neighbourhood, firefighters, where we live, saying where things are, words with er, ar, ir, or and ur, and kids all over the world.", parse("""
L 2.1 | People in your neighbourhood | Talk about people who help in our neighbourhood.
W nurse | a person who helps sick people | @nurse
W police officer | a person who keeps us safe | @police
W bus driver | a person who drives a bus | @busdriver
W reporter | a person who tells the news | @reporter
W window cleaner | a person who cleans windows | @windowcleaner
W grandpa | your mum's or dad's father | @grandpa
G What is he doing? He's helping… | Ask and answer about people: ‘What is the nurse doing?’ ‘She's helping a man.’ | The nurse is helping a boy. / The police officer is talking to a girl.
g The nurse is ___ a boy. | helping | help, helps | is helping
g What ___ the police officer doing? | is | are, am | What is … doing?
g ___ is the nurse helping? | Who | What, Where | Who is she helping?
g The bus driver ___ driving the bus. | is | are, be | He is driving.
g The window cleaner is ___ the windows. | cleaning | clean, cleans | is cleaning
g There are a lot of ___ in my street. | neighbours | neighbour, neighbour's | a lot of neighbours
g My grandpa ___ in my street. | lives | live, living | He lives…
T In my street | text
> Come and meet the people in my street!
> The nurse is helping an old man.
> The police officer is talking to a little girl.
> The bus driver is waving at my grandpa.
> We all help our neighbours in my street.
q Who is the nurse helping? | an old man | a girl, a dog | The nurse is helping an old man.
q Who is the police officer talking to? | a little girl | the nurse, a bus | The police officer is talking to a little girl.
q What is the bus driver doing? | waving | sleeping, eating | The bus driver is waving at my grandpa.
q Who does the bus driver wave at? | my grandpa | the nurse, a cat | waving at my grandpa.
q What do we all do in my street? | help our neighbours | play football, sing songs | We all help our neighbours.
t The nurse is helping an old man. | T | The nurse is helping an old man.
t The police officer is talking to a dog. | F | He is talking to a little girl.
t We help our neighbours. | T | We all help our neighbours.
o The nurse is helping a man.
o Who is she helping?
o I live in a busy street.
s nurse | nerse, nurce
s police | polise, poleece
s driver | drivar, driver's
s cleaner | cleener, claner
e nurse | nurse
e grandpa | grandpa
B ge2/track18 | Listen, point and say: window cleaner, police officer, reporter, nurse, bus driver.
b Listen. Tap a person you hear. | nurse | cow, cake | Yes! A nurse.
b Listen again. Tap a person you hear. | police | duck, bed | Yes! A police officer.
B ge2/track19 | A poem about people in my neighbourhood.
b Listen. Who lives in my neighbourhood? | grandpa | lion, robot | Yes! Grandmas and grandpas.
r nurse | nurse | police, reporter
r bus driver | busdriver | nurse, windowcleaner
r The nurse is helping a man. | nurse | police, busdriver
k The nurse is helping a man. | nurse
k Who is she helping? | nurse
k The bus driver is waving. | busdriver

L 2.2 | Jobs | Learn about the jobs people do and the clothes they wear.
W firefighter | a person who puts out fires | @firefighter
W fire engine | a big red truck for firefighters | @fireengine
W helmet | a hard hat that keeps your head safe | @helmet
W boots | big strong shoes | @boots
W gloves | you wear them on your hands | @glove
W fire | it is hot and burns | @campfire
G She is… She works at… She uses… | Talk about a job: ‘She is a firefighter. She works at the fire station.’ | She is a firefighter. / She uses a hose.
g She ___ a firefighter. | is | are, am | She is…
g She ___ at the fire station. | works | work, working | She works…
g Firefighters ___ out fires. | put | puts, putting | They put out fires.
g They ___ heavy boots. | wear | wears, wearing | They wear…
g A ___ keeps the head safe. | helmet | glove, boot | A helmet keeps your head safe.
g They wear ___ on their hands. | gloves | boots, helmets | gloves on their hands
g ___ is your job? | What | Who, Where | What is your job?
T Miss Dilov's job | dialogue
> Josef: What is your job, Miss Dilov?
> Miss Dilov: I am a firefighter. I work at the fire station.
> Josef: What do you wear?
> Miss Dilov: I wear a helmet, a heavy jacket, boots and gloves. They keep me safe.
> Josef: Thank you! You have a very important job.
q What is Miss Dilov's job? | a firefighter | a nurse, a teacher | I am a firefighter.
q Where does she work? | at the fire station | at school, at the zoo | I work at the fire station.
q What does she wear on her head? | a helmet | a cap, a crown | I wear a helmet.
q Why does she wear these clothes? | they keep her safe | they are pretty, they are new | They keep me safe.
q What does Josef say about her job? | it is very important | it is easy, it is funny | You have a very important job.
t Miss Dilov is a firefighter. | T | I am a firefighter.
t She works at a school. | F | She works at the fire station.
t Her clothes keep her safe. | T | They keep me safe.
o She is a firefighter.
o She works at the fire station.
o What is your job?
s fire | fier, fyre
s helmet | helmit, hellmet
s boots | bootes, buts
s gloves | gloofs, glovs
e fire | campfire
e boots | boots
B ge2/track20 | Read and listen: what firefighters do and wear.
b Listen. What do firefighters put out? | campfire | cake, ball | Yes! Fires.
b Listen again. What do firefighters wear on their heads? | helmet | crown, sunglasses | Yes! Helmets.
B ge2/track21 | A boy interviews a firefighter.
b Listen. Who does the boy talk to? | firefighter | nurse, teacher | Yes! A firefighter.
r helmet | helmet | boots, glove
r fire engine | fireengine | campfire, helmet
r She wears big boots. | boots | glove, helmet
k She is a firefighter. | firefighter
k She works at the fire station. | fireengine
k What is your job? | firefighter

L 2.3 | Where do you live? | Talk about where we live: a city, a country, a continent.
W city | a very big town with lots of buildings | @building
W apartment | a home in a tall building | @building
W map | a picture of the world or a place | @map
W lift | it takes you up and down in a tall building | @lift
W letter | words you write and send to a friend | @envelope
W continent | a very big piece of land, like Africa or Asia | @globe
G first, second, third… | Say which floor: ‘I live on the second floor.’ ‘Press three for the third floor.’ | I live on the second floor. / My grandparents live in the capital.
g I live ___ the second floor. | on | in, at | on the second floor
g I live ___ Mexico. | in | on, at | in a country
g My family lives in an ___. | apartment | apartments, apartmant | an apartment
g Press three for the ___ floor. | third | three, thirty | 3 = third
g Press one for the ___ floor. | first | one, once | 1 = first
g Africa is a ___. | continent | city, country's | Africa is a continent.
g Dear friend, my name ___ Silvia. | is | are, am | My name is…
T A letter from Silvia | letter
> Dear new friend, my name is Silvia. I am eight.
> I live in an apartment in a city in Mexico.
> My family lives on the second floor.
> My grandparents live in a tall building. I love pressing the buttons in the lift!
> Your friend, Silvia.
q How old is Silvia? | eight | six, ten | I am eight.
q Where does Silvia live? | in an apartment in Mexico | on a farm, in a cave | I live in an apartment in a city in Mexico.
q Which floor does her family live on? | the second floor | the first floor, the tenth floor | on the second floor.
q What does Silvia love? | pressing the buttons in the lift | swimming, cooking | I love pressing the buttons in the lift!
q How does the letter end? | Your friend, Silvia | Dear new friend, Goodbye | Your friend, Silvia.
t Silvia lives in Mexico. | T | in a city in Mexico.
t Her family lives on the first floor. | F | They live on the second floor.
t Her grandparents live in a tall building. | T | My grandparents live in a tall building.
o I live in a city.
o I live on the second floor.
o Africa is a continent.
s city | sity, citty
s floor | flor, flore
s letter | leter, lettar
s lift | lif, lyft
e lift | lift
e map | map
B ge2/track23 | A letter from a girl in Mexico.
b Listen. Where does the girl live? | building | cow, tent | Yes! In an apartment.
r map | map | lift, envelope
r continent | globe | map, building
r I live in an apartment. | building | tent, map
k I live in a city. | building
k I live on the second floor. | building
k Africa is a continent. | globe

L 2.4 | Saying where things are | Ask for and give directions; say where things are.
W next to | at the side of something | @nextto
W between | in the middle of two things | @between
W opposite | on the other side, facing it | @opposite
W behind | at the back of something | @behind
W in front of | before something, facing you | @infront
W under | below something | @under
G Where is…? It's next to… | Say where things are: ‘Where is the gift shop?’ ‘It's next to the bookshop.’ | It's between the bookshop and the sweet shop. / Look behind the door.
g Where ___ the gift shop? | is | are, am | Where is…?
g It's next ___ the bookshop. | to | at, of | next to
g It's ___ the bookshop and the sweet shop. | between | next, opposite | between A and B
g The ball is ___ the box. | in | on, of | in the box
g Look ___ the door. | behind | between, opposite | behind the door
g The cat is ___ front of the chair. | in | on, at | in front of
g Go straight ___. | ahead | head, a head | Go straight ahead.
T The treasure hunt | text
> Let's find the treasure! Here is clue one.
> Look under the teacher's chair. There is clue two!
> Look in a red book. There is clue three!
> Look behind the door. There is clue four!
> Look in front of the window. The treasure is there. Hooray!
q Where is clue two? | under the teacher's chair | in a red book, behind the door | Look under the teacher's chair.
q Where is clue three? | in a red book | under the chair, in a box | Look in a red book.
q Where is clue four? | behind the door | under the table, in a bag | Look behind the door.
q Where is the treasure? | in front of the window | under the bed, in the book | Look in front of the window.
q What do the children say at the end? | Hooray! | Oh no!, Goodbye! | The treasure is there. Hooray!
t Clue two is under the teacher's chair. | T | Look under the teacher's chair.
t Clue three is behind the door. | F | It is in a red book.
t They find the treasure. | T | The treasure is there.
o Where is the gift shop?
o It's next to the bookshop.
o Look behind the door.
s under | undar, undur
s behind | behaind, bihind
s between | betwen, betwean
s opposite | oposite, opposit
e under | under
e behind | behind
B ge2/track24 | Listen and follow the directions in the shopping centre.
b Listen. Where are the children? | shop | cow, sea | Yes! At the shops.
B ge2/track25 | Listen and follow: behind, in front of, in, on, under.
b Listen. Tap a word you hear. | behind | cake, bus | Yes! Behind.
B ge2/track26 | Two children on a treasure hunt.
b Listen. What are the children looking for? | treasure | cake, ball | Yes! The treasure.
r between | between | nextto, under
r opposite | opposite | behind, under
r The ball is behind the box. | behind | infront, under
k Where is the gift shop? | shop
k It's next to the bookshop. | nextto
k Look behind the door. | behind

L 2.5 | Vowels followed by r | Read and write words with er, ar, ir, or and ur.
W singer | a person who sings | @sing
W teacher | a person who helps children learn | @teacher
W actor | a person who acts in a play or a film | @act
W painter | a person who paints | @paint
W baker | a person who makes bread | @bakery
W sailor | a person who sails a boat | @sailboat
G -er and -or | Many jobs end in -er or -or: sing + er = singer, act + or = actor. The letters er, ir, or and ur can sound the same. | I sing. I'm a singer. / I act. I'm an actor.
g I sing. I'm a ___. | singer | singor, singar | sing + er
g I teach. I'm a ___. | teacher | teachor, teachar | teach + er
g I act. I'm an ___. | actor | acter, actar | act + or
g I paint pictures. I'm a ___. | painter | paintor, paintar | paint + er
g I bake bread. I'm a ___. | baker | bakor, bakar | bake + r
g I sail boats. I'm a ___. | sailor | sailer, sailar | sail + or
g A ___ helps sick people. | nurse | nerse, nirse | n-ur-se
T What do you want to be? | poem
> Look at all the jobs around the town.
> A singer sings, a baker bakes,
> A painter paints, a sailor sails,
> An actor acts on a big stage.
> What do you want to be one day?
q What does a baker do? | bakes | sings, sails | a baker bakes
q What does a sailor do? | sails | paints, acts | a sailor sails
q Where does an actor act? | on a big stage | on a boat, in a bakery | An actor acts on a big stage.
q What does a painter do? | paints | bakes, sings | A painter paints
q What does the poem ask? | What do you want to be? | Where do you live?, How old are you? | What do you want to be one day?
t A singer sings. | T | A singer sings.
t A baker sails. | F | A baker bakes.
t An actor acts on a stage. | T | An actor acts on a big stage.
o I'm a singer.
o I'm an actor.
o What do you want to be?
s teacher | teachar, teecher
s sailor | sailer, saylor
s baker | bakor, beiker
s actor | acter, aktor
e actor | act
e baker | bakery
B ge2/track27 | Jobs that end in -er and -or.
b Listen. Tap a job you hear. | sing | cow, bus | Yes! A singer.
B ge2/track28 | Read and listen: sounds of vowels followed by r.
b Listen. Tap a word you hear. | sailboat | cake, dog | Yes! A sailboat.
B ge2/track29 | A song about lots of jobs.
b Listen. What is the song about? | teacher | cake, ball | Yes! Jobs.
r painter | paint | bakery, act
r baker | bakery | sing, teacher
r I'm an actor. | act | bakery, sing
k I'm a singer. | sing
k I'm an actor. | act
k What do you want to be? | teacher

L 2.6 | A lot of kids | Read and talk about kids all over the world.
W kid | a child | @friend
W building | a house, a shop or a school | @building
W street | a road in a town with houses | @road
W country | a land with its own people, like Kenya or Mexico | @globe
W world | the Earth and all the people on it | @globe
W friend | a person you like and play with | @friend
G There are a lot of… | Say there are many: ‘There are a lot of kids in the world.’ | There are a lot of buildings on my street. / We are all neighbours.
g There are ___ lot of kids. | a | an, the | a lot of
g There are a lot of ___. | buildings | building, building's | a lot of buildings
g ___ are all neighbours. | We | Us, Our | We are…
g There are a lot of streets ___ this city. | in | on, at | in this city
g Maybe we can be ___. | friends | friend, friendes | best friends
g I live ___ a big city. | in | on, at | in a city
g She is happy. She is not ___. | unhappy | inhappy, nohappy | un + happy
T Kids everywhere | poem
> There are a lot of kids in my building.
> There are a lot of buildings on my street.
> There are a lot of streets in my city,
> And a lot of kids in the world I could meet.
> Maybe one day we can be friends!
q Where are a lot of kids? | in my building | on a boat, in a forest | a lot of kids in my building.
q What is on my street? | a lot of buildings | a lot of cows, a lot of trees | a lot of buildings on my street.
q What is in my city? | a lot of streets | a lot of farms, a lot of seas | a lot of streets in my city
q Who could I meet? | a lot of kids in the world | a lion, a king | a lot of kids in the world I could meet.
q What can we be one day? | friends | teachers, singers | Maybe one day we can be friends!
t There are a lot of kids in my building. | T | a lot of kids in my building.
t There is one street in my city. | F | There are a lot of streets.
t The poem says we can be friends. | T | we can be friends!
o There are a lot of kids.
o We are all neighbours.
o Maybe we can be friends.
s world | wurld, werld
s street | streat, stret
s country | contry, cuntry
s friend | freind, frend
e kid | kid
e street | street
B ge2/track30 | A poem about a lot of kids.
b Listen. What is the poem about? | friend | cake, car | Yes! A lot of kids.
B ge2/track31 | A song about the whole world.
b Listen. What is the song about? | globe | ball, hat | Yes! The whole world.
r building | building | road, globe
r world | globe | building, road
r There are a lot of buildings. | building | globe, road
k There are a lot of kids. | friend
k We are all neighbours. | road
k Maybe we can be friends. | friend
""")),
("Ready, steady, go!", "Listening and speaking", "Ways to move our bodies, staying healthy and strong, what birds can do, actions happening now, long vowel sounds, feelings and a race story.", parse("""
L 3.1 | Ways to move | Move our bodies and name the parts we use.
W wave | move your hand to say hello | @wave
W hop | jump on one foot | @hop
W nod | move your head up and down | @nod
W clap | hit your hands together | @clap
W head | the top part of your body | @head
W toes | the small parts at the end of your foot | @toes
G Wave your… Touch your… | Give actions to a friend: ‘Wave your hand.’ ‘Touch your toes.’ | Nod your head. / Touch your nose.
g ___ your head. | Nod | Nods, Nodding | Nod your head.
g Touch your ___. | toes | toe's, toess | Touch your toes.
g ___ your hands. | Clap | Claps, Clapping | Clap your hands.
g Hop on one ___. | foot | feet, foots | one foot, two feet
g I have two ___. | hands | hand, handes | two hands
g Wave your hand ___ say hello. | to | for, at | wave to say hello
g Stand ___ and turn around. | up | on, at | Stand up.
T Move with me | poem
> Stand up tall and reach up high,
> Wave your hands up to the sky.
> Nod your head and touch your nose,
> Hop, hop, hop, then touch your toes.
> Clap, clap, clap and sit back down!
q What do you wave? | your hands | your feet, your head | Wave your hands up to the sky.
q What do you nod? | your head | your hands, your toes | Nod your head.
q What do you touch after you nod? | your nose | your knees, your ears | Nod your head and touch your nose.
q What do you do three times? | hop | sleep, eat | Hop, hop, hop.
q What do you do at the end? | sit back down | run away, go home | Clap, clap, clap and sit back down!
t You wave your hands to the sky. | T | Wave your hands up to the sky.
t You touch your ears. | F | You touch your nose and your toes.
t At the end you sit down. | T | sit back down!
o Nod your head.
o Touch your toes.
o Wave your hand.
s wave | waive, wav
s head | hed, haed
s clap | klap, clapp
s toes | tose, toez
e hop | hop
e nod | nod
B ge2/track32 | Listen: Julia gets up and moves all day.
b Listen. What does Julia do? | jump | sleep, bus | Yes! She moves and jumps.
B ge2/track33 | Listen, point and say: wave, stand, hop, nod, wiggle.
b Listen. Tap an action you hear. | wave | cake, bus | Yes! Wave.
b Listen again. Tap an action you hear. | hop | cow, bed | Yes! Hop.
B ge2/track34 | A poem: Reach for the sky.
b Listen. What do you reach for? | sky | sea, bed | Yes! The sky.
r hop | hop | wave, nod
r clap | clap | hop, wave
r Nod your head. | nod | clap, hop
k Nod your head. | nod
k Touch your toes. | toes
k Wave your hand. | wave

L 3.2 | Healthy and strong | Talk about things we do and eat to be healthy.
W run | move your legs very fast | @run
W dance | move to music | @dance
W ride a bike | go on a bike | @bicycle
W apple | a round red or green fruit | @apple
W carrot | a long orange vegetable | @carrot
W milk | a white drink from cows | @milk
G and / but | Join ideas: ‘I like running and dancing.’ ‘I like apples, but I don't like carrots.’ | I like milk and apples. / I can run, but I can't swim.
g I like apples ___ carrots. | and | but, or | apples and carrots
g I like milk, ___ I don't like soup. | but | and, so | like … but don't like
g I ___ running. | like | likes, liking | I like running.
g She ___ dancing. | likes | like, liking | She likes…
g I can run, ___ I can't swim. | but | and, or | can … but can't
g Apples ___ good for you. | are | is, am | Apples are good for you.
g I ride my bike ___ the park. | in | on, of | in the park
T My healthy day | text
> In the morning, I drink milk and eat an apple.
> At school, I run and play with my friends.
> After school, I ride my bike in the park.
> I like dancing, but I don't like sitting all day.
> I feel healthy and strong!
q What does the child drink in the morning? | milk | juice, water | I drink milk.
q What does the child do at school? | run and play | sleep, read all day | I run and play with my friends.
q Where does the child ride a bike? | in the park | at school, in the house | I ride my bike in the park.
q What does the child not like? | sitting all day | dancing, apples | I don't like sitting all day.
q How does the child feel? | healthy and strong | sad, tired | I feel healthy and strong!
t The child eats an apple in the morning. | T | I drink milk and eat an apple.
t The child rides a bike at school. | F | In the park, after school.
t The child likes dancing. | T | I like dancing.
o I like running and dancing.
o I like apples, but I don't like carrots.
o I feel healthy and strong.
s apple | aple, appel
s milk | mylk, milc
s dance | danse, dans
s carrot | carot, carrut
e run | run
e milk | milk
B ge2/track35 | Listen and do: balance on one foot.
b Listen. What do you stand on? | feet | head, bed | Yes! One foot.
r carrot | carrot | apple, milk
r ride a bike | bicycle | run, dance
r I like dancing. | dance | run, bicycle
k I like running and dancing. | dance
k I like apples, but I don't like carrots. | carrot
k I feel healthy and strong. | run

L 3.3 | What can birds do? | Read about birds and what they can and can't do.
W bird | an animal with wings and feathers | @bird
W fly | move in the sky with wings | @fly
W swim | move in the water | @swim
W penguin | a black and white bird that swims | @penguin
W hummingbird | a very small bird that flies fast | @hummingbird
W kiwi | a small brown bird that can't fly | @kiwi
G can / can't, all / most / some | Say what birds can do: ‘Penguins can swim. They can't fly.’ ‘Most birds can fly.’ | All birds have wings. / Some birds can't fly.
g Penguins ___ swim. | can | cans, canned | can + verb
g Penguins ___ fly. | can't | can, not | can't fly
g ___ birds have wings. | All | Every, A | All birds…
g ___ birds can fly, but not all. | Most | Much, More | Most birds…
g A kiwi ___ fly. | can't | can, cans | A kiwi can't fly.
g A hummingbird can fly very ___. | fast | slow, fastly | fly fast
g Can a penguin swim? Yes, it ___. | can | can't, is | Yes, it can.
T Amazing birds | text
> All birds have wings and feathers. Most birds can fly.
> A hummingbird is very small. It can fly very fast.
> A penguin can't fly, but it can swim very well.
> A kiwi can't fly. It walks on the ground at night.
> Birds are amazing!
q What do all birds have? | wings and feathers | fur, long tails | All birds have wings and feathers.
q What can a hummingbird do? | fly very fast | swim, talk | It can fly very fast.
q What can a penguin do very well? | swim | fly, sing | It can swim very well.
q When does a kiwi walk on the ground? | at night | in the morning, at lunch | It walks on the ground at night.
q Can a kiwi fly? | no | yes, sometimes | A kiwi can't fly.
t Most birds can fly. | T | Most birds can fly.
t A penguin can fly. | F | A penguin can't fly.
t A hummingbird is very small. | T | A hummingbird is very small.
o Penguins can swim.
o Penguins can't fly.
o Most birds can fly.
s bird | burd, berd
s swim | swimm, swym
s wings | wins, wingz
s fly | fli, flie
e bird | bird
e fly | fly
B ge2/track36 | Read and listen: Amazing birds.
b Listen. What is it about? | bird | cake, cow | Yes! Birds.
b Listen again. Which bird can swim? | penguin | kiwi, hummingbird | Yes! A penguin.
r penguin | penguin | kiwi, hummingbird
r hummingbird | hummingbird | penguin, kiwi
r A penguin can swim. | penguin | fly, kiwi
k Penguins can swim. | penguin
k Penguins can't fly. | penguin
k Most birds can fly. | fly

L 3.4 | What are they doing? | Talk about actions happening now at a sports day.
W climb | go up using your hands and feet | @climb
W kick | hit with your foot | @kick
W balance | stand and not fall | @balance
W win | be the first | @win
W cheer | shout to help your team | @cheer
W jump | go up in the air | @jump
G He is …ing | Say what people are doing now: ‘He is climbing.’ ‘They are cheering.’ | She is kicking the ball. / What are they doing?
g He is ___ the tree. | climbing | climb, climbs | is climbing
g She is ___ the ball. | kicking | kick, kicks | is kicking
g They ___ cheering. | are | is, am | They are…
g What ___ he doing? | is | are, do | What is he doing?
g He is ___ on one foot. | hopping | hoping, hops | hop → hopping
g She is ___ the race. | winning | wining, wins | win → winning
g I am ___. | running | runing, runs | run → running
T Sports day | text
> It's sports day at our school!
> Tom is climbing the rope. Anna is kicking a ball.
> Sam is balancing on one foot. Look, he's wobbling!
> Mia is running very fast. She is winning the race!
> We are all cheering. Go, Mia, go!
q What is Tom doing? | climbing the rope | kicking a ball, running | Tom is climbing the rope.
q What is Anna kicking? | a ball | a rope, a box | Anna is kicking a ball.
q Who is balancing on one foot? | Sam | Mia, Tom | Sam is balancing on one foot.
q Who is winning the race? | Mia | Anna, Sam | She is winning the race!
q What are we all doing? | cheering | sleeping, eating | We are all cheering.
t Tom is climbing the rope. | T | Tom is climbing the rope.
t Sam is kicking a ball. | F | Sam is balancing on one foot.
t Mia is winning the race. | T | She is winning the race!
o He is climbing.
o She is kicking the ball.
o What are they doing?
s climb | clime, klimb
s kick | kik, kic
s jump | jamp, jumpe
s cheer | chear, cheir
e kick | kick
e jump | jump
B ge2/track37 | Listen: sports day at school.
b Listen. Tap an action you hear. | climb | cake, bed | Yes! Climbing.
B ge2/track38 | Listen: who is the mystery boy?
b Listen. What is the boy doing? | climb | sleep, cake | Yes! He is climbing.
r balance | balance | kick, climb
r cheer | cheer | win, jump
r She is kicking the ball. | kick | climb, balance
k He is climbing. | climb
k She is kicking the ball. | kick
k What are they doing? | cheer

L 3.5 | Long vowel sounds | Read words with a_e, i_e and o_e, and talk about feelings.
W cake | a sweet food for birthdays | @cake
W kite | it flies in the wind on a string | @kite
W bike | it has two wheels and you ride it | @bike
W rope | a long thick string | @rope
W happy | feeling good | @happy
W sad | feeling bad, you may cry | @sad
G Magic e | An e at the end makes the vowel say its name: Tim → time, Sam → same, hop → hope. | I can fly a kite. / I feel happy today.
g Tim + e = ___ | time | tame, team | i_e
g Sam + e = ___ | same | seem, sum | a_e
g I fly a ___. | kite | kit, kitt | i_e
g We eat ___ on my birthday. | cake | cak, caik | a_e
g I ride my ___. | bike | bik, biek | i_e
g I am ___ today. I am smiling. | happy | sad, angry | happy = smiling
g I feel ___. I want to cry. | sad | happy, excited | sad
T If you're happy | poem
> If you're happy, happy, happy, clap your hands.
> If you're sad, sad, sad, give a hug.
> If you're tired, tired, tired, go to bed.
> If you're excited, jump up high!
> Feelings change, and that's okay.
q What do you do if you're happy? | clap your hands | go to bed, cry | If you're happy, clap your hands.
q What do you do if you're sad? | give a hug | jump high, clap | If you're sad, give a hug.
q What do you do if you're tired? | go to bed | jump up high, run | If you're tired, go to bed.
q What do you do if you're excited? | jump up high | sleep, sit down | If you're excited, jump up high!
q What does the poem say about feelings? | they change | they stay the same, they are bad | Feelings change, and that's okay.
t If you're happy, clap your hands. | T | clap your hands.
t If you're tired, jump up high. | F | If you're tired, go to bed.
t Feelings change. | T | Feelings change, and that's okay.
o I can fly a kite.
o I feel happy today.
o I ride my bike.
s cake | caik, cak
s kite | kight, kit
s rope | roap, rop
s bike | bik, byke
e cake | cake
e kite | kite
B ge2/track39 | Read and listen: words with a long vowel sound.
b Listen. Tap a word you hear. | kite | cow, bed | Yes! A kite.
B ge2/track40 | Listen: Tim and time, Sam and same.
b Listen. Tap a word you hear. | clock | cow, kite | Yes! Time.
B ge2/track41 | Listen: how are they feeling?
b Listen. Tap a feeling you hear. | happy | cake, bus | Yes! Happy.
B ge2/track42 | A song: If you're happy.
b Listen. What do you do if you're happy? | clap | sleep, cake | Yes! Clap your hands.
r rope | rope | kite, bike
r sad | sad | happy, cake
r I can fly a kite. | kite | rope, bike
k I can fly a kite. | kite
k I feel happy today. | happy
k I ride my bike. | bike

L 3.6 | Bear and Turtle | Read a play about a race between Bear and Turtle.
W bear | a big strong animal with brown fur | @bear
W turtle | a slow animal with a hard shell | @turtle
W race | see who is the fastest | @run
W pond | a small lake | @pond
W clever | good at thinking | @clever
W fast | quick, not slow | @run
G Let's… / I'm faster than you! | Talk in a play: ‘Let's have a race!’ ‘I'm faster than you!’ | Bear is big. Turtle is clever. / Who wins the race?
g ___ have a race! | Let's | Lets, Let | Let's + verb
g I'm ___ than you! | faster | fast, fastest | faster than
g Bear ___ big and strong. | is | are, am | Bear is…
g Turtle is slow, ___ he is clever. | but | and, or | slow but clever
g Who ___ the race? | wins | win, winning | Who wins?
g The animals ___ cheering. | are | is, am | They are…
g Turtle swims ___ the pond. | across | under, between | across the pond
T The big race | play
> Bear: I am big and fast. Let's have a race, Turtle!
> Turtle: Okay, Bear. Let's race to the pond.
> Bear: Ha! You are so slow. I can stop and have a sleep.
> Turtle: I am slow, but I don't stop. Step, step, step.
> Animals: Look! Turtle is at the pond. Turtle wins!
q Who wants to have a race? | Bear | Turtle, the animals | Let's have a race, Turtle!
q Where do they race to? | the pond | the school, the tree | Let's race to the pond.
q What does Bear do in the race? | he has a sleep | he swims, he eats | I can stop and have a sleep.
q What does Turtle do? | he doesn't stop | he sleeps, he runs fast | I am slow, but I don't stop.
q Who wins the race? | Turtle | Bear, nobody | Turtle wins!
t Bear is big and fast. | T | I am big and fast.
t Turtle stops and sleeps. | F | Bear stops; Turtle doesn't stop.
t Turtle wins the race. | T | Turtle wins!
o Let's have a race!
o I'm faster than you!
o Turtle is slow, but clever.
s bear | bair, baer
s race | rase, raice
s pond | pund, ponde
s fast | fasst, fest
e bear | bear
e pond | pond
B ge2/track43 | A play: Bear and Turtle have a race.
b Listen. Who has a race? | turtle | cow, duck | Yes! Bear and Turtle.
b Listen again. Where is the end of the race? | pond | school, bed | Yes! The pond.
r turtle | turtle | bear, pond
r clever | clever | bear, turtle
r Turtle wins the race! | turtle | bear, pond
k Let's have a race! | run
k I'm faster than you! | bear
k Turtle is slow, but clever. | turtle
""")),
]

# the lesson pattern in the video: three pictures, three sentences (esl.young_video)
PATTERN = {
    "1.0": [("friend", "This is my friend."), ("flower", "She likes flowers."), ("cake", "My birthday is in May.")],
    "1.1": [("clock", "There is one clock."), ("book", "There are three books."), ("calendar", "Today is Monday.")],
    "1.2": [("sing", "Marco sings."), ("read", "The children read."), ("clock", "It's three o'clock.")],
    "1.3": [("title", "What is the title?"), ("author", "Who is the author?"), ("book", "Turn to page six.")],
    "1.4": [("backpack", "Is this yours?"), ("phone", "Yes, it's mine."), ("backpack", "This is Lucy's backpack.")],
    "1.5": [("apple", "A is for apple."), ("egg", "E is for egg."), ("umbrella", "U is for umbrella.")],
    "1.6": [("school", "I go to school."), ("ball", "We play outside."), ("map", "There is a map on the wall.")],
    "2.1": [("nurse", "The nurse is helping a man."), ("police", "Who is she helping?"), ("busdriver", "The bus driver is waving.")],
    "2.2": [("firefighter", "She is a firefighter."), ("fireengine", "She works at the fire station."), ("helmet", "She wears a helmet.")],
    "2.3": [("building", "I live in a city."), ("building", "I live on the second floor."), ("globe", "Africa is a continent.")],
    "2.4": [("shop", "Where is the gift shop?"), ("nextto", "It's next to the bookshop."), ("behind", "Look behind the door.")],
    "2.5": [("sing", "I'm a singer."), ("act", "I'm an actor."), ("teacher", "What do you want to be?")],
    "2.6": [("friend", "There are a lot of kids."), ("building", "There are a lot of buildings."), ("friend", "Maybe we can be friends.")],
    "3.1": [("nod", "Nod your head."), ("toes", "Touch your toes."), ("wave", "Wave your hand.")],
    "3.2": [("dance", "I like running and dancing."), ("carrot", "I like apples, but I don't like carrots."), ("run", "I feel healthy and strong.")],
    "3.3": [("penguin", "Penguins can swim."), ("penguin", "Penguins can't fly."), ("fly", "Most birds can fly.")],
    "3.4": [("climb", "He is climbing."), ("kick", "She is kicking the ball."), ("cheer", "What are they doing?")],
    "3.5": [("kite", "I can fly a kite."), ("happy", "I feel happy today."), ("bike", "I ride my bike.")],
    "3.6": [("run", "Let's have a race!"), ("bear", "I'm faster than you!"), ("turtle", "Turtle is slow, but clever.")],
}
# words said with no 'a' or 'the' in the video
BARE = {"sing", "read", "paint", "write", "music", "ice cream", "page", "jumper", "sunglasses", "boots", "gloves", "fire", "next to", "between", "opposite", "behind", "in front of", "under", "grandpa", "city", "world", "wave", "hop", "nod", "clap", "toes", "run", "dance", "ride a bike", "milk", "fly", "swim", "climb", "kick", "balance", "win", "cheer", "jump", "happy", "sad", "clever", "fast", "race"}
