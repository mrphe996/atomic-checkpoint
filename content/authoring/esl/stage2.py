# -*- coding: utf-8 -*-
"""Camday ESL Stage 2 (ages 6–7), following the order of Cambridge Global English 2 (Starter + Units 1–9, lessons x.1–x.6).
Original texts and questions written by the Camday teaching team; book recordings are referenced by track (cup:ge2/trackNN),
never copied. Pictures are Camday's own drawings ('@name')."""
from ekit import parse

REBUILT = True
UNITS = [
("A day at school", "Listening and speaking", "Making friends, the calendar, things in our classroom, what we do every day, parts of a book, whose things these are, short vowel sounds and our school.", parse("""
L 1.0 | Welcome! | Greet and introduce friends, spell your name, and say the date and your birthday.
W hello | what you say when you meet someone | @hello
W goodbye | what you say when you go | @goodbye
W friend | a person you like and play with | @friend
W calendar | it shows the days and months | @calendar
W cake | a sweet food for a birthday | @cake
W phone | you talk to people with it | @phone
G Her name is… / My birthday is on… | Introduce a friend and say dates: ‘This is my friend. Her name is Ana.’ ‘My birthday is on the 12th of May.’ First, second, third… | This is my friend. Her name is Ana. She likes flowers.
g This is my friend. ___ name is Ana. | Her | She, His | A girl: her name.
g This is Tom. ___ name is Tom. | His | Her, He | A boy: his name.
g She ___ flowers. | likes | like, liking | She likes…
g How do you ___ your name? | spell | spells, spelling | How do you spell…?
g My birthday is ___ May. | in | on, at | in + month
g My birthday is ___ the 12th of May. | on | in, at | on + date
g 1st = first, 2nd = second, 3rd = ___ | third | three, thirty | 1st first, 2nd second, 3rd third
T Meet my friend | dialogue
> Amara: Hello! This is my friend. Her name is Rani. R-A-N-I.
> Rani: Hello! I like flowers and trees.
> Amara: I like football and ice cream.
> Rani: My birthday is on the 3rd of May. I love birthday cake!
> Amara: Goodbye, Rani! See you tomorrow.
q What is Amara's friend's name? | Rani | Amara, May | Her name is Rani.
q What does Rani like? | flowers and trees | football, cake and milk | I like flowers and trees.
q What does Amara like? | football and ice cream | flowers, trees | I like football and ice cream.
q When is Rani's birthday? | on the 3rd of May | on the 12th of June, today | My birthday is on the 3rd of May.
q What does Amara say at the end? | Goodbye, Rani! | Hello!, Thank you! | Goodbye, Rani!
t Rani likes flowers. | T | I like flowers and trees.
t Amara likes trees. | F | Amara likes football and ice cream.
t Rani's birthday is in May. | T | on the 3rd of May.
o This is my friend.
o Her name is Rani.
o My birthday is in May.
s hello | helo, hallo
s friend | freind, frend
s cake | caik, kake
s phone | fone, phon
e cake | cake
e hello | hello
B ge2/track00 | A boy says and spells his name. | boy, abcblocks
b Listen. What does the boy say first? | hello | goodbye, cake | Yes! Hello!
B ge2/track01 | A girl introduces her new friend. | girl, friend
b Listen. What does the friend like? | tree | car, bed | Yes! She likes trees.
B ge2/track02 | Children introduce a partner. | boy, girl
b Listen. Who do they talk about? | friend | cow, bus | Yes! A friend.
B ge2/track03 | A hello and goodbye chant. | music, girl
b Listen. What food do you hear? | bread | cake, apple | Yes! Bread and butter.
B ge2/track04 | Listen to the dates. | girl, cake
b Listen. What shows the dates? | calendar | ball, phone | Yes! A calendar.
B ge2/track05 | A song about the months of the year. | music, star
b Listen. What is the song about? | calendar | ball, cow | Yes! The months of the year.
B ge2/track06 | Two ways to find a word. | book, girl
b Listen. What can you use to find a word? | phone | cake, ball | Yes! A phone, or a dictionary.
r goodbye | goodbye | hello, cake
r calendar | calendar | phone, friend
r This is my friend. | friend | cake, phone
k This is my friend. | friend
k Hello! Goodbye! | hello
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
B ge2/track08 | A song about the days of the week. | music, school
b Listen. What is the song about? | calendar | ball, fish | Yes! The days of the week.
B ge2/track10 | A poem about opening a book. | book, girl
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
B ge2/track11 | Marco does different things on different days. | boy, school
b Listen. Tap something Marco does. | sing | sleep, swim | Yes! He sings.
r paint | paint | sing, read
r write | write | paint, music
r Marco reads a book. | read | sing, paint
k Marco sings. | sing
k The children read. | read
k It's three o'clock. | clock

L 1.3 | Inside a book | Talk about the title, the author and the pages of a book.
W title | the name of a book or a story | @booktitle
W author | the person who writes a book | @author
W page | one side of the paper in a book | @book
W crayon | you colour pictures with it | @crayon
W paint | colour a picture with a brush | @paint
W uniform | the same clothes all the children wear at school | @uniform
G What is the title? Who is the author? | Ask about a book: ‘What is the title?’ ‘Who is the author?’ | The title is ‘My School’. / The author is Ana Lee.
g What is the ___ of the book? | title | author, page | The title is the name of the book.
g ___ is the author? | Who | Are, When | Who is the author?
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
g ___ backpack? The red one. | Which | Who, Where | Which backpack?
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
B ge2/track12 | Children on a trip find their backpacks. | bus, teacher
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
B ge2/track13 | A song about the alphabet. | music, school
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
B ge2/track16 | A boy writes a book about his school. | boy, school, book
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
g ___ is the nurse helping? | Who | Do, Are | Who is she helping?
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
B ge2/track19 | A poem about people in my neighbourhood. | house, building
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
B ge2/track20 | Read and listen: what firefighters do and wear. | fireengine, building
b Listen. What do firefighters put out? | campfire | cake, ball | Yes! Fires.
b Listen again. What do firefighters wear on their heads? | helmet | crown, sunglasses | Yes! Helmets.
B ge2/track21 | A boy interviews a firefighter. | boy, reporter
b Listen. Who does the boy talk to? | firefighter | nurse, teacher | Yes! A firefighter.
r helmet | helmet | boots, glove
r fire engine | fireengine | campfire, helmet
r She wears big boots. | boots | glove, helmet
k She is a firefighter. | firefighter
k She works at the fire station. | fireengine
k What is your job? | firefighter

L 2.3 | Where do you live? | Talk about where we live: a city, a country, a continent.
W city | a very big town with lots of buildings | @building
W apartment | a home in a tall building | @apartmentblock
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
B ge2/track23 | A letter from a girl in Mexico. | girl, envelope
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
g It's ___ the bookshop and the sweet shop. | between | next, of | between A and B
g The ball is ___ the box. | in | to, of | in the box
g Look ___ the door. | behind | between, next | behind the door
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
B ge2/track24 | Listen and follow the directions in the shopping centre. | boy, girl, map
b Listen. Where are the children? | shop | cow, sea | Yes! At the shops.
B ge2/track25 | Listen and follow: behind, in front of, in, on, under.
b Listen. Tap a word you hear. | behind | cake, bus | Yes! Behind.
B ge2/track26 | Two children on a treasure hunt. | boy, girl, map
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
W actor | a person who acts in a play or a film | @performance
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
B ge2/track29 | A song about lots of jobs. | music, nurse
b Listen. What is the song about? | teacher | cake, ball | Yes! Jobs.
r painter | paint | bakery, act
r baker | bakery | sing, teacher
r I'm an actor. | act | bakery, sing
k I'm a singer. | sing
k I'm an actor. | act
k What do you want to be? | teacher

L 2.6 | A lot of kids | Read and talk about kids all over the world.
W kid | a child | @boy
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
B ge2/track30 | A poem about a lot of kids. | building, house
b Listen. What is the poem about? | friend | cake, car | Yes! A lot of kids.
B ge2/track31 | A song about the whole world. | music, friend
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
B ge2/track32 | Listen: Julia gets up and moves all day. | girl, sun
b Listen. What does Julia do? | jump | sleep, bus | Yes! She moves and jumps.
B ge2/track33 | Listen, point and say: wave, stand, hop, nod, wiggle.
b Listen. Tap an action you hear. | wave | cake, bus | Yes! Wave.
b Listen again. Tap an action you hear. | hop | cow, bed | Yes! Hop.
B ge2/track34 | A poem: Reach for the sky. | girl, music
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
g I like apples ___ carrots. | and | but, so | apples and carrots
g I like milk, ___ I don't like soup. | but | or, so | like … but don't like
g I ___ running. | like | likes, liking | I like running.
g She ___ dancing. | likes | like, liking | She likes…
g I can run, ___ I can't swim. | but | so, or | can … but can't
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
B ge2/track35 | Listen and do: balance on one foot. | boy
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
W kiwi | a small brown bird that can't fly | @kiwibird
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
B ge2/track36 | Read and listen: Amazing birds. | book, tree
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
B ge2/track37 | Listen: sports day at school. | school, ball
b Listen. Tap an action you hear. | climb | cake, bed | Yes! Climbing.
B ge2/track38 | Listen: who is the mystery boy? | boy, school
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
B ge2/track41 | Listen: how are they feeling? | boy, girl
b Listen. Tap a feeling you hear. | happy | cake, bus | Yes! Happy.
B ge2/track42 | A song: If you're happy. | music, girl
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
g Turtle is slow, ___ he is clever. | but | so, or | slow but clever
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
B ge2/track43 | A play: Bear and Turtle have a race. | stage, bear
b Listen. Who has a race? | turtle | cow, duck | Yes! Bear and Turtle.
b Listen again. Where is the end of the race? | pond | school, bed | Yes! The pond.
r turtle | turtle | bear, pond
r clever | clever | bear, turtle
r Turtle wins the race! | turtle | bear, pond
k Let's have a race! | run
k I'm faster than you! | bear
k Turtle is slow, but clever. | turtle

L 3.7 | Check your progress 1 | Play a treasure hunt game and review Units 1–3.
W treasure | a box of gold and special things | @treasure
W map | a picture that shows where places are | @map
W calendar | it shows the days and months | @calendar
W firefighter | a person who puts out fires | @firefighter
W penguin | a black and white bird that swims | @penguin
W kite | it flies in the wind on a string | @kite
G Review: Units 1–3 | Use what you learned: ‘There is a map on the wall.’ ‘She is a nurse.’ ‘He is climbing.’ ‘Penguins can swim.’ | Where is the treasure? It's behind the tree.
g There ___ a map on the wall. | is | are, am | There is…
g There ___ three books. | are | is, am | There are…
g This backpack is ___. It's my backpack. | mine | my, me | mine
g The ball is ___ the box. | behind | between, sad | behind
g He is ___ the tree. | climbing | climb, climbs | is climbing
g Penguins ___ fly. | can't | can, cans | can't fly
g I like apples ___ carrots. | and | but, so | and
T The treasure hunt game | text
> Let's play! Take a card and move your marker.
> Card 1: What day is it today? Say the day.
> Card 2: Name three things in your classroom.
> Card 3: Where is the treasure? It's behind the tree!
> Card 4: Can you hop on one foot? Hop five times. You win!
q What do you take at the start? | a card | a ball, a book | Take a card and move your marker.
q What do you say for card 1? | the day | your name, a colour | What day is it today? Say the day.
q How many classroom things do you name? | three | two, ten | Name three things in your classroom.
q Where is the treasure? | behind the tree | under the bed, in the sea | It's behind the tree!
q How many times do you hop? | five | one, ten | Hop five times.
t You take a card. | T | Take a card.
t The treasure is under the bed. | F | It's behind the tree.
t You hop on one foot. | T | Can you hop on one foot?
o There is a map on the wall.
o Where is the treasure?
o Penguins can swim.
s treasure | treshure, tresure
s map | mapp, mop
s kite | kight, kit
s nurse | nerse, nurce
e map | map
e kite | kite
r firefighter | firefighter | nurse, penguin
r penguin | penguin | kite, bird
r It's behind the tree. | treasure | kite, calendar
k There is a map on the wall. | map
k She is a firefighter. | firefighter
k Penguins can swim. | penguin
""")),
("The big sky", "Reading and writing", "Shadows, light, the Sun, Earth and Moon, a trip into space in the past, long i sounds, and a story about a trip to the Moon.", parse("""
L 4.1 | Shadows | Talk about our shadows in the morning, at midday and in the evening.
W shadow | a dark shape made when you block the light | @shadow
W sun | the big bright star in our sky | @sun
W sky | where you see the sun and clouds | @sky
W morning | the start of the day | @morning
W night | when it is dark and we sleep | @night
W tree | a tall plant with a trunk and leaves | @tree
G long / short, high / low | Compare: ‘In the morning, my shadow is long. At midday, it is short.’ | The sun is high. / My shadow is long.
g In the morning, my shadow is ___. | long | longly, longs | long shadow
g At midday, my shadow is ___. | short | shorts, shortly | short shadow
g At midday, the sun is ___ in the sky. | high | low, tall | high in the sky
g In the evening, the sun is ___. | low | high, short | low in the sky
g My shadow ___ me. | follows | follow, following | It follows me.
g I can see ___ shadow. | my | me, I | my shadow
g The sun ___ in the sky. | is | are, am | The sun is…
T My shadow and me | text
> I have a shadow. It goes everywhere with me.
> In the morning, the sun is low and my shadow is long.
> At midday, the sun is high and my shadow is short.
> At night, there is no sun. Where is my shadow?
> It is sleeping, just like me!
q When is my shadow long? | in the morning | at midday, at night | In the morning … my shadow is long.
q Where is the sun at midday? | high | low, under a tree | At midday, the sun is high.
q When is my shadow short? | at midday | in the morning, in the evening | At midday … my shadow is short.
q Is there a sun at night? | no | yes, sometimes | At night, there is no sun.
q What is my shadow doing at night? | sleeping | running, eating | It is sleeping, just like me!
t My shadow goes everywhere with me. | T | It goes everywhere with me.
t At midday my shadow is long. | F | At midday my shadow is short.
t At night there is no sun. | T | At night, there is no sun.
o My shadow is long.
o The sun is high.
o I can see my shadow.
s shadow | shadou, shaddow
s sky | ski, skie
s night | nite, nigt
s morning | mornin, morening
e sun | sun
e sky | sky
B ge2/track44 | Listen: Sally and her shadow. | girl, sun
b Listen. What does Sally see? | shadow | cake, bus | Yes! Her shadow.
B ge2/track45 | Listen: the sky, low and high, long and short. | girl, tree
b Listen. What is in the sky? | sun | cow, bed | Yes! The sun.
B ge2/track46 | A poem about a shadow. | boy, sun
b Listen. What is the poem about? | shadow | cake, bus | Yes! A shadow.
r shadow | shadow | sun, tree
r morning | morning | night, sky
r The sun is high. | sun | night, tree
k My shadow is long. | shadow
k The sun is high. | sun
k I can see my shadow. | shadow

L 4.2 | Light and shadow | Make shadows with a torch, a lamp and our hands.
W torch | a small light you carry | @torch
W lamp | a light in your home | @lamp
W dark | no light | @night
W bright | full of light | @sun
W hands | you have two of them | @hands
W wall | the side of a room | @wall
G Turn on… Turn off… | Give instructions: ‘Turn on the torch.’ ‘Turn off the lamp.’ | Hold your hands in front of the light. / Look at the wall.
g ___ on the torch. | Turn | Turns, Turning | Turn on…
g Turn ___ the lamp. It's bedtime. | off | of, is | Turn off…
g Hold your hands ___ front of the light. | in | on, at | in front of
g Look ___ the wall. | at | is, of | Look at…
g It is ___. I can't see. | dark | darks, light | dark = no light
g The sun is very ___. | bright | dark, night | bright = lots of light
g A shadow is ___ the wall. | on | in, at | on the wall
T Shadow animals | text
> It is dark in my bedroom. I turn on the torch.
> I hold my hands in front of the light.
> Look at the wall! There is a rabbit with long ears.
> Now there is a bird. It is flapping its wings.
> I turn off the torch, and the animals go to sleep.
q Is the bedroom bright or dark? | dark | bright, sunny | It is dark in my bedroom.
q What do I turn on? | the torch | the TV, the lamp | I turn on the torch.
q Where do I hold my hands? | in front of the light | under the bed, in my pocket | in front of the light.
q What animal has long ears? | a rabbit | a bird, a cat | a rabbit with long ears.
q What happens when I turn off the torch? | the animals go to sleep | the animals run, the sun comes up | the animals go to sleep.
t It is dark in my bedroom. | T | It is dark in my bedroom.
t There is a dog on the wall. | F | There is a rabbit and a bird.
t I turn off the torch at the end. | T | I turn off the torch.
o Turn on the torch.
o Look at the wall.
o It is dark.
s dark | darc, dak
s lamp | lammp, lamb
s torch | torsh, torch's
s wall | wal, wahl
e lamp | lamp
e dark | night
r torch | torch | lamp, wall
r lamp | lamp | torch, hands
r It is dark. | night | sun, lamp
k Turn on the torch. | torch
k Look at the wall. | wall
k It is dark. | night

L 4.3 | The Sun, Earth and Moon | Learn about the Sun, Earth, Moon and stars.
W Earth | the planet we live on | @globe
W moon | it shines in the sky at night | @moon
W star | a small bright light in the night sky | @star
W planet | a big round world that goes around the Sun | @planet
W day | when it is light outside | @sunny
W rocket | it takes people into space | @rocket
G The Earth goes around… | Talk about space: ‘The Earth goes around the Sun.’ ‘The Moon goes around the Earth.’ | We see the Moon at night. / The Sun is a star.
g The Earth ___ around the Sun. | goes | go, going | The Earth goes…
g The Moon goes around the ___. | Earth | Moon, star | The Moon goes around the Earth.
g We see the Moon ___ night. | at | in, on | at night
g The Sun is a ___. | star | planet, moon | The Sun is a star.
g We live ___ planet Earth. | on | in, at | on Earth
g There are a lot of ___ in the sky. | stars | star, star's | a lot of stars
g It is light in the day and dark at ___. | night | day, morning | day and night
T Our home in space | text
> We live on planet Earth.
> The Earth goes around the Sun. The Sun is a star.
> The Moon goes around the Earth.
> In the day, we see the Sun. At night, we see the Moon and the stars.
> Space is big and amazing!
q Where do we live? | on planet Earth | on the Moon, on the Sun | We live on planet Earth.
q What does the Earth go around? | the Sun | the Moon, a star | The Earth goes around the Sun.
q What is the Sun? | a star | a planet, a moon | The Sun is a star.
q What goes around the Earth? | the Moon | the Sun, the stars | The Moon goes around the Earth.
q What do we see at night? | the Moon and the stars | the Sun, rainbows | At night, we see the Moon and the stars.
t We live on the Moon. | F | We live on planet Earth.
t The Sun is a star. | T | The Sun is a star.
t We see stars at night. | T | At night, we see the Moon and the stars.
o The Earth goes around the Sun.
o We see the Moon at night.
o The Sun is a star.
s moon | mune, mon
s star | starr, stare
s planet | planit, plannet
s Earth | Erth, Earht
e moon | moon
e star | star
B ge2/track47 | Read and listen: the Sun, the Earth and the Moon. | book, globe
b Listen. What do we see at night? | moon | sun, cake | Yes! The Moon.
b Listen again. What is the Earth? | planet | star, moon | Yes! A planet.
r moon | moon | star, globe
r rocket | rocket | moon, planet
r We see the Moon at night. | moon | sun, rocket
k The Earth goes around the Sun. | globe
k We see the Moon at night. | moon
k The Sun is a star. | sun

L 4.4 | A trip into space | Talk about the past: travelled, waved, walked, climbed.
W astronaut | a person who travels into space | @astronaut
W float | stay up in the air or water | @float
W travel | go to a place far away | @rocket
W wave | move your hand to say hello or goodbye | @wave
W climb | go up | @climb
W walk | move on your feet | @walk
G Past: -ed | Add -ed to talk about the past: travel → travelled, wave → waved, climb → climbed. | Yesterday, I climbed a tree. / I waved goodbye.
g Yesterday, I ___ a tree. | climbed | climb, climbs | climb → climbed
g I ___ goodbye to my friends. | waved | waves, waving | wave → waved
g We ___ to the Moon. | travelled | travelling, travels | travel → travelled
g She ___ on the Moon. | walked | walk, walking | walk → walked
g He ___ out of the rocket. | jumped | jump, jumping | jump → jumped
g I ___ the stars. | watched | watch, watches | watch → watched
g Paco ___ tired last night. | was | were, is | was (past of is)
T My trip to space | poem
> Last night I climbed into my rocket,
> I waved goodbye and up I flew.
> I travelled past the shining stars,
> I walked on the Moon and floated too!
> Then I woke up in my bed. It was a dream!
q What did I climb into? | my rocket | a tree, a bus | I climbed into my rocket.
q What did I do before I flew? | waved goodbye | slept, ate | I waved goodbye.
q What did I travel past? | the shining stars | the sea, the school | I travelled past the shining stars.
q Where did I walk? | on the Moon | in the park, at school | I walked on the Moon.
q Where did I wake up? | in my bed | on the Moon, in the rocket | I woke up in my bed.
t I climbed into my rocket. | T | I climbed into my rocket.
t I walked on the Sun. | F | I walked on the Moon.
t It was a dream. | T | It was a dream!
o I climbed into my rocket.
o I waved goodbye.
o I walked on the Moon.
s walked | walkd, wolked
s waved | waveed, wavd
s jumped | jumpt, jumpped
s climbed | climed, clymbed
e float | float
e wave | wave
B ge2/track48 | A poem about a trip into outer space. | rocket, astronaut
b Listen. Where does the trip go? | moon | cow, zoo | Yes! Into space.
B ge2/track49 | Listen: what Paco does now and what he did. | boy, calendar
b Listen. Tap an action you hear. | walk | cake, cow | Yes! Walk.
r astronaut | astronaut | rocket, moon
r float | float | walk, climb
r I waved goodbye. | wave | walk, float
k I climbed into my rocket. | rocket
k I waved goodbye. | wave
k I walked on the Moon. | moon

L 4.5 | Long i sounds | Read words with a long i: i_e, igh and y.
W kite | it flies in the wind on a string | @kite
W night | when it is dark and we sleep | @night
W fly | move through the air | @fly
W sunglasses | dark glasses for sunny days | @sunglasses
W raincoat | a coat for rainy days | @raincoat
W sailboat | a boat with a sail | @sailboat
G i_e, igh, y | These letters can all say ‘i’: kite, night, fly. Two small words can make one big word: sun + glasses = sunglasses. | My kite can fly high. / rain + coat = raincoat
g My kite can fly ___. | high | hie, hy | igh
g It is dark at ___. | night | nite, nyt | igh
g Birds can ___. | fly | flie, fligh | y
g rain + coat = ___ | raincoat | rain coat, rainscoat | two words make one
g sun + glasses = ___ | sunglasses | sunsglasses, sun glass | two words make one
g sail + boat = ___ | sailboat | sailsboat, sail boats | two words make one
g It is sunny. I wear my ___. | sunglasses | raincoat, kite | sunny → sunglasses
T Red sky, blue sky | poem
> Red sky at night, the morning will be bright.
> Pack your sunglasses and fly your kite!
> Grey sky, clouds go by. Get your raincoat, keep dry.
> Blue sky, sun so high. Sail your boat and wave goodbye!
> What will the sky be like tomorrow?
q What do you fly when the morning is bright? | a kite | a boat, a plane | fly your kite!
q What do you pack for a bright morning? | sunglasses | a raincoat, a hat | Pack your sunglasses.
q What do you wear when the sky is grey? | a raincoat | sunglasses, a crown | Get your raincoat, keep dry.
q What do you sail when the sky is blue? | your boat | your kite, your bike | Sail your boat.
q What does the poem ask? | what the sky will be like tomorrow | what time it is, where the sea is | What will the sky be like tomorrow?
t Red sky at night means a bright morning. | T | Red sky at night, the morning will be bright.
t You wear sunglasses when the sky is grey. | F | You wear a raincoat.
t You sail your boat when the sky is blue. | T | Blue sky … sail your boat.
o My kite can fly high.
o It is dark at night.
o Put on your raincoat.
s night | nite, nigt
s kite | kight, kyte
s high | hie, hi
s fly | flie, fligh
e kite | kite
e night | night
B ge2/track50 | Read and listen: words with a long i sound.
b Listen. Tap a word you hear. | kite | cake, cow | Yes! A kite.
B ge2/track51 | Listen and spell the long i words.
b Listen. Tap a word you hear. | night | cake, bus | Yes! Night.
B ge2/track52 | A song about the sky. | music, kite
b Listen. What is the song about? | sky | cake, cow | Yes! The sky.
r raincoat | raincoat | sunglasses, sailboat
r sailboat | sailboat | kite, raincoat
r My kite can fly high. | kite | sailboat, night
k My kite can fly high. | kite
k It is dark at night. | night
k Put on your raincoat. | raincoat

L 4.6 | Our trip to the Moon | Read a story about children who visit the Moon.
W moon | it shines in the sky at night | @moon
W rocket | it takes people into space | @rocket
W astronaut | a person who travels into space | @astronaut
W rock | a hard piece of stone | @rock
W float | stay up in the air | @float
W star | a small bright light in the night sky | @star
G First, then, next, at the end | Tell a story in order: ‘First, we got into the rocket. Then we flew to the Moon.’ | Next, we jumped on the Moon. / At the end, we went home.
g ___, we got into the rocket. | First | One, End | First…
g ___ we flew to the Moon. | Then | Than, Them | Then…
g We ___ rocks on the Moon. | collected | collecting, collects | past -ed
g We ___ in the rocket. | floated | floating, floats | past -ed
g At the ___, we went home. | end | first, then | At the end…
g The Moon is ___ and grey. | rocky | rock, rocks | rocky = with lots of rocks
g We ___ at the Earth. | looked | look, looks | past -ed
T Our trip to the Moon | story
> First, Mia and Leo put on their spacesuits and climbed into the rocket.
> Then the rocket zoomed up into the sky. Mia and Leo floated in the rocket!
> Next, they landed on the Moon. It was grey and rocky.
> They jumped very high and collected some rocks.
> At the end, they looked at the Earth and said, ‘Let's go home!’
q What did Mia and Leo put on first? | their spacesuits | their raincoats, their hats | they put on their spacesuits.
q What did they do in the rocket? | they floated | they slept, they ate cake | Mia and Leo floated in the rocket!
q What was the Moon like? | grey and rocky | green and wet, hot and sunny | It was grey and rocky.
q What did they collect? | some rocks | some flowers, some shells | collected some rocks.
q What did they say at the end? | Let's go home! | Let's stay!, Goodbye, Moon! | ‘Let's go home!’
t Mia and Leo climbed into the rocket. | T | climbed into the rocket.
t The Moon was green. | F | It was grey and rocky.
t They looked at the Earth. | T | they looked at the Earth.
o First, we got into the rocket.
o Then we flew to the Moon.
o We collected some rocks.
s rocket | roket, rockit
s rock | rok, roke
s moon | mune, moun
s float | flote, flowt
e rock | rock
e rocket | rocket
B ge2/track53 | Read and listen: a trip to the Moon. | boy, girl, astronaut
b Listen. Where do the children go? | moon | zoo, cow | Yes! To the Moon.
b Listen again. How do they get there? | rocket | bus, bike | Yes! In a rocket.
r rock | rock | moon, star
r astronaut | astronaut | rocket, rock
r They collected some rocks. | rock | rocket, star
k First, we got into the rocket. | rocket
k Then we flew to the Moon. | moon
k We collected some rocks. | rock
""")),
("Let's measure", "Listening and speaking", "Counting in tens, shapes, measuring with hands and feet, a trip to the zoo in the past, words that sound the same, and a story about counting to ten.", parse("""
L 5.1 | Using numbers | Count, and count in tens.
W one | the number 1 | @one
W two | the number 2 | @two
W three | the number 3 | @three
W five | the number 5 | @five
W ten | the number 10 | @ten
W count | say numbers in order | @hands
G How many…? There are… | Ask and answer: ‘How many children are there?’ ‘There are ten.’ Count in tens: 10, 20, 30… 100. | How many pencils are there? / There are twenty.
g How ___ pencils are there? | many | much, more | How many…?
g There ___ ten children. | are | is, am | There are…
g There ___ one teacher. | is | are, be | There is one…
g Ten, twenty, ___, forty. | thirty | thirteen, three | count in tens
g Sixty, seventy, ___, ninety. | eighty | eighteen, eight | count in tens
g Ninety, ___ hundred. | one | ten, two | 100 = one hundred
g I have ten ___. | fingers | finger, fingeres | ten fingers
T Our class | text
> How many children are there in our class? Let's count!
> There are ten boys and ten girls. That's twenty children.
> There is one teacher. Her name is Miss Lee.
> We have thirty pencils and forty books.
> We count in tens every morning: ten, twenty, thirty…
q How many boys are there? | ten | twenty, five | There are ten boys.
q How many children are there? | twenty | ten, thirty | That's twenty children.
q Who is the teacher? | Miss Lee | Mr Brown, Mia | Her name is Miss Lee.
q How many books are there? | forty | thirty, ten | forty books.
q What do they do every morning? | count in tens | sing a song, play football | We count in tens every morning.
t There are ten girls. | T | ten boys and ten girls.
t There are two teachers. | F | There is one teacher.
t They have thirty pencils. | T | We have thirty pencils.
o How many children are there?
o There are twenty.
o Ten, twenty, thirty, forty.
s three | thre, tree
s five | fiv, fife
s ten | tenn, tan
s two | tow, tu
e ten | ten
e one | one
B ge2/track54 | Listen: numbers in our class. | school, teacher
b Listen. How many? | ten | one, three | Yes! Ten.
B ge2/track55 | Listen and count in tens to one hundred.
b Listen. Tap the number you hear first. | ten | two, five | Yes! Ten.
B ge2/track56 | A song about ten little fingers. | music, boy
b Listen. What do we count? | hands | cake, cow | Yes! Fingers.
r three | three | one, five
r five | five | two, ten
r There are ten. | ten | three, one
k How many children are there? | hands
k There are twenty. | ten
k Ten, twenty, thirty, forty. | ten

L 5.2 | Shapes | Name shapes and describe them: a big red circle.
W circle | a round shape | @circle
W square | a shape with four sides the same | @square
W triangle | a shape with three sides | @triangle
W rectangle | a shape with two long and two short sides | @rectangle
W heart | a shape for love | @heart
W star | a shape with five points | @star
G big red circle | Say size, then colour, then the shape: ‘a big red circle’, ‘a small blue square’. | I can see a small yellow star. / It's a big green triangle.
g It's a ___ circle. | big red | red big, bigs red | size, then colour
g I can see a ___ star. | small yellow | yellow small, small yellows | size, then colour
g A triangle has ___ sides. | three | four, two | 3 sides
g A square has ___ sides. | four | three, five | 4 sides
g A ___ is round. | circle | square, triangle | round = circle
g There ___ two hearts. | are | is, am | There are…
g What shape ___ it? | is | are, am | What shape is it?
T Shape monster | text
> Look at my shape monster!
> His head is a big red circle. His eyes are two small blue circles.
> His nose is a small yellow triangle. His body is a big green rectangle.
> He has a pink heart on his body.
> He is not scary. He is funny!
q What shape is the monster's head? | a big red circle | a square, a star | His head is a big red circle.
q What colour are his eyes? | blue | red, green | two small blue circles.
q What is his nose? | a small yellow triangle | a big circle, a heart | His nose is a small yellow triangle.
q What shape is his body? | a big green rectangle | a small square, a star | a big green rectangle.
q Is the monster scary? | no, he is funny | yes, very scary, yes, a little | He is not scary. He is funny!
t His head is a circle. | T | His head is a big red circle.
t His nose is a square. | F | His nose is a triangle.
t He has a heart on his body. | T | a pink heart on his body.
o It's a big red circle.
o A triangle has three sides.
o What shape is it?
s circle | sircle, circel
s square | sqare, squair
s heart | hart, haert
s star | starr, stair
e heart | heart
e star | star
B ge2/track57 | Listen: big red shapes.
b Listen. Tap a shape you hear. | circle | cake, cow | Yes! A circle.
b Listen again. Tap a shape you hear. | triangle | bus, bed | Yes! A triangle.
r square | square | circle, triangle
r rectangle | rectangle | square, heart
r A triangle has three sides. | triangle | circle, star
k It's a big red circle. | circle
k A triangle has three sides. | triangle
k What shape is it? | square

L 5.3 | How long is it? | Measure with hands, feet and a ruler.
W ruler | a long flat stick for measuring | @ruler
W hands | the parts at the end of your arms | @hands
W feet | the parts at the end of your legs | @feet
W steps | how far you go when you walk | @footprint
W tall | long from top to bottom | @tall
W short | not long or not tall | @short
G How long is…? It's … long. | Ask and answer: ‘How long is the table?’ ‘It's six hands long.’ | The door is tall. / The pencil is short.
g How ___ is the table? | long | many, much | How long…?
g It's six hands ___. | long | longs, length | … long
g The pencil is ___. | short | a short, shorts | not long = short
g My dad is ___. | tall | talls, a tall | tall
g Long ago, people measured ___ their hands. | with | on, at | with their hands
g I use a ___ to measure. | ruler | rule, rular | ruler
g The room is ten steps ___. | long | longer, longs | ten steps long
T Measuring long ago | text
> Long ago, people didn't have rulers.
> They measured with their hands and feet.
> A horse was ‘fifteen hands’ tall. A room was ‘ten steps’ long.
> But big people have big hands, and small people have small hands!
> Now we use rulers. A ruler is the same for everyone.
q What didn't people have long ago? | rulers | hands, horses | people didn't have rulers.
q What did people measure with? | hands and feet | books, pencils | with their hands and feet.
q How tall was a horse? | fifteen hands | ten steps, one ruler | A horse was ‘fifteen hands’ tall.
q Why were hands a problem? | people have different hands | hands are dirty, hands are slow | big people have big hands…
q Why is a ruler good? | it is the same for everyone | it is red, it is new | A ruler is the same for everyone.
t Long ago, people had rulers. | F | People didn't have rulers.
t A room was ten steps long. | T | A room was ‘ten steps’ long.
t A ruler is the same for everyone. | T | A ruler is the same for everyone.
o How long is the table?
o It's six hands long.
o I use a ruler.
s ruler | rular, rooler
s long | lonng, lang
s short | shot, shourt
s tall | tal, toll
e ruler | ruler
e tall | tall
r ruler | ruler | hands, feet
r steps | footprint | ruler, tall
r The pencil is short. | short | tall, ruler
k How long is the table? | ruler
k It's six hands long. | hands
k I use a ruler. | ruler

L 5.4 | A day at the zoo | Talk about the past: went, saw, ate.
W zoo | a place where you see wild animals | @zoo
W lion | a big wild cat with a mane | @lion
W elephant | a very big grey animal with a long nose | @elephant
W cheetah | a very fast wild cat with spots | @cheetah
W monkey | an animal that climbs trees | @monkey
W antelope | a fast animal with horns | @antelope
G went, saw, ate | Some verbs change in the past: go → went, see → saw, eat → ate. | Yesterday, I went to the zoo. / I saw a lion.
g Yesterday, I ___ to the zoo. | went | go, goed | go → went
g I ___ a big lion. | saw | sees, seed | see → saw
g The monkey ___ a banana. | ate | eat, eated | eat → ate
g We ___ the elephants. | saw | seeing, sees | see → saw
g Did you go to the zoo? Yes, I ___. | did | do, went | Yes, I did.
g The cheetah ___ very fast. | ran | run, runned | run → ran
g We ___ lunch at the zoo. | had | have, haved | have → had
T Our trip to the zoo | text
> Last Saturday, my family went to the zoo.
> First, we saw the lions. A big lion was sleeping.
> Then we saw the elephants. A baby elephant drank water.
> The monkeys ate bananas and climbed trees.
> We had lunch at the zoo. It was a great day!
q When did the family go to the zoo? | last Saturday | last Monday, today | Last Saturday, my family went to the zoo.
q What was the big lion doing? | sleeping | eating, running | A big lion was sleeping.
q What did the baby elephant drink? | water | milk, juice | A baby elephant drank water.
q What did the monkeys eat? | bananas | apples, leaves | The monkeys ate bananas.
q Where did they have lunch? | at the zoo | at home, at school | We had lunch at the zoo.
t They went to the zoo last Saturday. | T | Last Saturday, my family went to the zoo.
t The lion was running. | F | The lion was sleeping.
t The monkeys climbed trees. | T | The monkeys … climbed trees.
o I went to the zoo.
o I saw a lion.
o The monkey ate a banana.
s zoo | zu, zooh
s lion | lyon, loin
s monkey | munkey, monky
s elephant | elefant, elephent
e zoo | zoo
e lion | lion
B ge2/track58 | Listen: a trip to the zoo. | bus, boy, girl
b Listen. Where did they go? | zoo | school, sea | Yes! To the zoo.
b Listen again. Tap an animal you hear. | lion | cow, duck | Yes! A lion.
B ge2/track59 | A story: Clever Birbal. | stage, book
b Listen. What kind of man is Birbal? | clever | sad, tall | Yes! He is clever.
r cheetah | cheetah | lion, monkey
r antelope | antelope | elephant, cheetah
r I saw a lion. | lion | monkey, elephant
k I went to the zoo. | zoo
k I saw a lion. | lion
k The monkey ate a banana. | monkey

L 5.5 | Words that sound the same | Read words that sound the same but mean different things.
W one | the number 1 | @one
W won | was the winner | @win
W two | the number 2 | @two
W four | the number 4 | @four
W eight | the number 8 | @eight
W ate | had food (past of eat) | @eat
G Sound the same, spell different | one / won, two / too, four / for, eight / ate | I ate eight apples. / This is for you.
g I ___ the race! | won | one, wan | won = was the winner
g I have ___ dog. | one | won, wan | one = 1
g I ___ eight grapes. | ate | eight, ait | ate = had food
g I have ___ hands. | two | too, to | two = 2
g I want to come ___. | too | two, to | too = also
g This present is ___ you. | for | four, fore | for you
g A table has ___ legs. | four | for, fore | four = 4
T The racehorse | poem
> One fast horse ran in a race,
> He won the race and took first place!
> He ate eight apples, one, two, three…
> He ate four carrots, one for me!
> Two fast horses? No, just one. Hooray, he won!
q How many horses ran in the race? | one | two, eight | One fast horse ran in a race.
q Did the horse win? | yes | no, we don't know | He won the race.
q How many apples did he eat? | eight | four, two | He ate eight apples.
q How many carrots did he eat? | four | eight, one | He ate four carrots.
q Who is one carrot for? | me | the horse, a cat | one for me!
t The horse won the race. | T | He won the race.
t The horse ate two apples. | F | He ate eight apples.
t There was one horse. | T | No, just one.
o I won the race.
o I ate eight apples.
o This is for you.
s eight | ate, eigt
s four | for, foor
s two | too, tu
s one | won, wun
e two | two
e four | four
B ge2/track60 | Read and listen: one and won, two and too, four and for, eight and ate.
b Listen. Tap a number you hear. | one | three, ten | Yes! One.
B ge2/track61 | A rhyme about a racehorse. | music, win
b Listen. What animal is it about? | horse | cow, duck | Yes! A horse.
B ge2/track62 | Listen: clever, fast and heavy animals. | book, zoo
b Listen. Which animal is fast? | cheetah | turtle, elephant | Yes! A cheetah.
B ge2/track63 | Listen and count in twos.
b Listen. Tap the number you hear first. | two | one, three | Yes! Two.
r eight | eight | four, two
r won | win | eat, one
r I ate eight apples. | eight | four, two
k I won the race. | win
k I ate eight apples. | eight
k This is for you. | heart

L 5.6 | Many ways to count to ten | Read a story from Africa about counting to ten.
W leopard | a big wild cat with spots | @cheetah
W elephant | a very big grey animal with a long nose | @elephant
W antelope | a fast animal with horns | @antelope
W monkey | an animal that climbs trees | @monkey
W clever | good at thinking | @clever
W brave | not scared | @brave
G count in twos | Count in twos: two, four, six, eight, ten. | Who can count to ten? / Antelope is clever.
g Two, four, ___, eight, ten. | six | five, seven | count in twos
g ___ can count to ten? | Who | When, Where | Who can…?
g Elephant ___ very strong. | is | are, am | Elephant is…
g Antelope counted ___ twos. | in | on, at | count in twos
g Monkey counted too ___. | slowly | slow, slowed | slowly
g The king ___ very happy. | was | were, is | was (past)
g Antelope is ___ than Elephant. | faster | fast, fastest | faster than
T King Leopard's game | story
> King Leopard said, ‘Who can count to ten very fast? The winner gets a prize!’
> Elephant stamped ten times, but it took a long time.
> Monkey counted, ‘One, two, three…’, but he counted too slowly.
> Antelope jumped and said, ‘Two, four, six, eight, ten!’
> ‘Antelope is clever!’ said King Leopard. ‘You win!’
q What did King Leopard want? | an animal to count to ten fast | a big lunch, a new house | Who can count to ten very fast?
q What did Elephant do? | stamped ten times | sang a song, ran away | Elephant stamped ten times.
q Why didn't Monkey win? | he counted too slowly | he was sleeping, he was sad | he counted too slowly.
q How did Antelope count? | in twos | in tens, in ones | ‘Two, four, six, eight, ten!’
q Who won the prize? | Antelope | Monkey, Elephant | ‘You win!’
t King Leopard had a counting game. | T | Who can count to ten very fast?
t Monkey counted in twos. | F | Antelope counted in twos.
t Antelope won. | T | ‘Antelope is clever! You win!’
o Two, four, six, eight, ten.
o Who can count to ten?
o Antelope is clever.
s clever | clevar, cleaver
s brave | braev, brav
s king | kink, keng
s count | cownt, cont
e brave | brave
e six | six
B ge2/track64 | A story: many ways to count to ten. | book, sun
b Listen. Who is the king? | cheetah | lion, cow | Yes! King Leopard.
b Listen again. Who wins? | antelope | elephant, monkey | Yes! Antelope.
r leopard | cheetah | elephant, monkey
r clever | clever | brave, antelope
r Antelope is clever. | antelope | elephant, monkey
k Two, four, six, eight, ten. | ten
k Who can count to ten? | hands
k Antelope is clever. | antelope
""")),
("All about bugs", "Reading and writing", "Bugs in the garden, crickets, ants and spiders, asking questions about insects, long e sounds, and a folktale about a little ant.", parse("""
L 6.1 | Bugs in the garden | Name bugs and say where they are.
W butterfly | an insect with big bright wings | @butterfly
W bee | an insect that makes honey | @bee
W cricket | a green insect that jumps and sings | @cricket
W ant | a very small insect that lives with lots of others | @ant
W worm | a long thin animal that lives in the soil | @worm
W spider | a small animal with eight legs | @spider
G on, under, above, between | Say where bugs are: ‘The bee is on the flower.’ ‘The worm is under the leaf.’ | The butterfly is above the flower. / There's a bug on me!
g The bee is ___ the flower. | on | of, between | on the flower
g The worm is ___ the leaf. | under | of, between | under = below
g The butterfly is ___ the flower. | above | of, between | above = over
g The ant is ___ two leaves. | between | next, of | between A and B
g There's a bug ___ me! | on | of, at | on me
g A spider has ___ legs. | eight | six, four | 8 legs
g ___ is the cricket? It's in the grass. | Where | What, Who | Where is…?
T Bugs in my garden | text
> Come and look in my garden. There are a lot of bugs!
> A bee is on a yellow flower. A butterfly is above the flower.
> A worm is under a leaf. An ant is between two stones.
> A cricket is singing in the grass.
> Oh! There's a spider on my arm! Hello, little spider!
q Where is the bee? | on a yellow flower | under a leaf, in the grass | A bee is on a yellow flower.
q Where is the butterfly? | above the flower | under the flower, on my arm | A butterfly is above the flower.
q Where is the worm? | under a leaf | on a flower, in the sky | A worm is under a leaf.
q What is the cricket doing? | singing | sleeping, eating | A cricket is singing in the grass.
q Where is the spider? | on my arm | under a leaf, in the sky | There's a spider on my arm!
t The bee is on a flower. | T | A bee is on a yellow flower.
t The worm is above the flower. | F | The worm is under a leaf.
t A spider is on my arm. | T | There's a spider on my arm!
o The bee is on the flower.
o The worm is under the leaf.
o There's a bug on me!
s bee | be, bea
s ant | aunt, ent
s worm | wurm, werm
s spider | spyder, spidar
e ant | ant
e bee | bee
B ge2/track65 | Listen and look at the big picture: animals in the garden. | boy, girl
b Listen. Where are the animals? | garden | sea, school | Yes! In the garden.
B ge2/track66 | Listen, point and say: butterfly, bee, cricket, ant, worm, spider.
b Listen. Tap a bug you hear. | butterfly | cow, cake | Yes! A butterfly.
b Listen again. Tap a bug you hear. | spider | duck, bus | Yes! A spider.
B ge2/track67 | A poem: one, two, three, a bug on me. | boy, music
b Listen. Where is the bug? | spider | cake, bed | Yes! On me!
r cricket | cricket | ant, bee
r worm | worm | spider, butterfly
r The bee is on the flower. | bee | worm, ant
k The bee is on the flower. | bee
k The worm is under the leaf. | worm
k There's a bug on me! | spider

L 6.2 | Crickets | Learn what an insect is, and how to keep a pet cricket.
W insect | a small animal with six legs | @cricket
W six | the number 6 | @six
W wings | the parts a bird or insect uses to fly | @butterfly
W leaf | a flat green part of a plant | @leaf
W grass | thin green plants on the ground | @grass
W home | the place where you live | @house
G An insect has… | Say what insects have: ‘An insect has six legs.’ ‘Some insects have wings.’ | A cricket is an insect. / It needs a warm, safe home.
g An insect ___ six legs. | has | have, having | It has…
g A cricket ___ an insect. | is | are, am | A cricket is…
g ___ insects have wings. | Some | Any, A | Some insects…
g A spider has eight legs. It is not an ___. | insect | insects, insect's | not an insect
g My cricket eats ___. | leaves | leafs, leaf | leaf → leaves
g It needs fresh ___. | air | hair, are | fresh air
g Crickets live in the ___. | grass | glass, grasses | in the grass
T My pet cricket | interview
> Reporter: Maylin, what is your pet?
> Maylin: My pet is a cricket. Its name is Chirp.
> Reporter: Is a cricket an insect?
> Maylin: Yes. It has six legs, two long feelers and wings. It sings at night!
> Maylin: Chirp needs a warm, safe home, fresh air and green leaves to eat.
q What is Maylin's pet? | a cricket | a spider, a bee | My pet is a cricket.
q What is its name? | Chirp | Buzz, Sam | Its name is Chirp.
q How many legs does a cricket have? | six | eight, four | It has six legs.
q When does it sing? | at night | in the morning, at lunch | It sings at night!
q What does Chirp eat? | green leaves | meat, cake | green leaves to eat.
t A cricket is an insect. | T | Yes. It has six legs.
t Chirp has eight legs. | F | A cricket has six legs.
t Chirp needs fresh air. | T | Chirp needs … fresh air.
o A cricket is an insect.
o An insect has six legs.
o It needs a safe home.
s insect | insekt, incect
s six | siks, sics
s wings | wins, wingz
s leaf | leef, lief
e six | six
e leaf | leaf
B ge2/track68 | Listen: what is an insect? | book, butterfly
b Listen. How many legs does an insect have? | six | eight, four | Yes! Six.
B ge2/track69 | Listen: Maylin and her grandpa talk about a pet cricket. | girl, grandpa
b Listen. What is the pet? | cricket | cat, dog | Yes! A cricket.
r insect | cricket | spider, worm
r six | six | eight, four
r A cricket eats leaves. | leaf | grass, cricket
k A cricket is an insect. | cricket
k An insect has six legs. | six
k It needs a safe home. | house

L 6.3 | Ants and spiders | Read about ants and spiders and how they are different.
W ant | a very small insect that lives with lots of others | @ant
W spider | a small animal with eight legs | @spider
W web | a net a spider makes | @web
W eight | the number 8 | @eight
W strong | can carry heavy things | @strong
W nest | a home for birds or ants | @nest
G Ants… Spiders… | Compare: ‘Ants have six legs. Spiders have eight legs.’ ‘Ants are insects. Spiders are not insects.’ | Spiders make webs. / Ants are very strong.
g Ants ___ six legs. | have | has, having | They have…
g Spiders have ___ legs. | eight | six, two | 8 legs
g Spiders ___ webs. | make | makes, making | They make…
g Ants ___ very strong. | are | is, am | They are…
g Ants live together in a ___. | nest | web, hive | an ants' nest
g A spider ___ not an insect. | is | are, am | A spider is not…
g Ants can carry ___ things. | heavy | heavily, heavies | heavy things
T Ants and spiders | text
> Ants and spiders are small, but they are very different.
> Ants are insects. They have six legs. They live together in a nest.
> Ants are very strong. They can carry heavy things.
> Spiders are not insects. They have eight legs.
> Spiders make webs with silk. They catch flies in their webs.
q How many legs do ants have? | six | eight, four | They have six legs.
q Where do ants live? | in a nest | in a web, in a hive | They live together in a nest.
q What can ants carry? | heavy things | water, babies only | They can carry heavy things.
q Are spiders insects? | no | yes, sometimes | Spiders are not insects.
q What do spiders make? | webs | nests, honey | Spiders make webs with silk.
t Ants are insects. | T | Ants are insects.
t Spiders have six legs. | F | Spiders have eight legs.
t Spiders catch flies in their webs. | T | They catch flies in their webs.
o Spiders make webs.
o Ants are very strong.
o Spiders have eight legs.
s web | wab, webb
s eight | ate, eigt
s nest | nesst, neist
s strong | strang, srong
e web | web
e nest | nest
B ge2/track70 | Read and listen: ants. | book, leaf
b Listen. What is it about? | ant | cow, cat | Yes! Ants.
B ge2/track71 | Read and listen: spiders. | book, spider
b Listen. What does a spider make? | web | nest, cake | Yes! A web.
r web | web | nest, ant
r eight | eight | six, ten
r Spiders make webs. | web | nest, ant
k Spiders make webs. | web
k Ants are very strong. | ant
k Spiders have eight legs. | spider

L 6.4 | Questions about insects | Ask questions with What, Where, How and Do.
W honey | a sweet food that bees make | @honey
W hive | a home for bees | @hive
W flower | the pretty part of a plant | @flower
W feet | the parts at the end of your legs | @feet
W ears | you hear with them | @ears
W taste | find out how food is | @eat
G What? Where? How? Do…? | Ask questions: ‘What do bees make?’ ‘Where do bees live?’ ‘Do butterflies taste with their feet?’ | Bees make honey. / Do butterflies taste with their feet? Yes, they do.
g ___ do bees make? | What | Where, Who | What…?
g ___ do bees live? | Where | What, Who | Where…?
g ___ butterflies taste with their feet? | Do | Does, Are | Do + they…?
g Yes, they ___. | do | does, are | Yes, they do.
g Bees ___ honey. | make | makes, making | They make…
g Crickets hear ___ their legs. | with | on, at | with their legs
g ___ many legs has a bee? | How | What, Where | How many…?
T Amazing insect facts | text
> What do bees make? Bees make honey from flowers.
> Where do bees live? They live in a hive.
> Do butterflies taste with their feet? Yes, they do!
> Where are a cricket's ears? They are on its legs!
> Insects are amazing. What other questions can you ask?
q What do bees make? | honey | milk, bread | Bees make honey.
q Where do bees live? | in a hive | in a web, in a nest | They live in a hive.
q What do butterflies taste with? | their feet | their wings, their ears | Yes, they do! (with their feet)
q Where are a cricket's ears? | on its legs | on its head, on its wings | They are on its legs!
q What do bees use to make honey? | flowers | leaves, water | Bees make honey from flowers.
t Bees live in a hive. | T | They live in a hive.
t Butterflies taste with their wings. | F | They taste with their feet.
t A cricket's ears are on its legs. | T | They are on its legs!
o What do bees make?
o Where do bees live?
o Yes, they do.
s honey | hunny, honie
s hive | hiv, hyve
s flower | flour, flowr
s ears | eers, eares
e hive | hive
e honey | honey
r honey | honey | hive, flower
r hive | hive | honey, bee
r Bees make honey. | honey | hive, flower
k What do bees make? | honey
k Where do bees live? | hive
k Yes, they do. | butterfly

L 6.5 | Long e sounds | Read words with ee and ea.
W bee | an insect that makes honey | @bee
W tree | a tall plant with a trunk and leaves | @tree
W leaf | a flat green part of a plant | @leaf
W feet | the parts at the end of your legs | @feet
W knees | the middle of your legs, where they bend | @knees
W tea | a hot drink | @cup
G ee and ea | These letters can both say ‘e’: bee, tree, feet, leaf, tea, eat. | A bee is in the tree. / I eat a leaf? No!
g A bee is in the ___. | tree | trea, three | ee
g I drink ___. | tea | tree, tee | ea
g I have two ___. | feet | fet, feat | ee
g A green ___ fell from the tree. | leaf | leef, lef | ea
g Touch your ___. | knees | nees, kneas | ee
g Let's ___ lunch. | eat | eet, et | ea
g A bee can ___ a flower. | see | sea, se | ee
T A bee and a flea | poem
> A bee and a flea sat in a tree,
> They drank some tea, one, two, three.
> The bee said, ‘Please, let's eat some cheese!’
> The flea jumped down onto my knees.
> I said, ‘Go back up to your tree, please!’
q Where did the bee and the flea sit? | in a tree | on a bed, in a boat | sat in a tree.
q What did they drink? | tea | milk, juice | They drank some tea.
q What did the bee want to eat? | cheese | bread, honey | let's eat some cheese!
q Where did the flea jump? | onto my knees | into the sea, onto a leaf | The flea jumped down onto my knees.
q Where did I tell the flea to go? | back up to the tree | to school, into the sea | ‘Go back up to your tree, please!’
t The bee and the flea sat in a tree. | T | sat in a tree.
t They drank milk. | F | They drank tea.
t The flea jumped onto my knees. | T | onto my knees.
o A bee is in the tree.
o Touch your knees.
o I drink tea.
s tree | trea, tre
s feet | feat, fet
s leaf | leef, lif
s tea | tee, te
e tree | tree
e feet | feet
B ge2/track72 | Read and listen: words with ee and ea.
b Listen. Tap a word you hear. | bee | cow, cake | Yes! A bee.
B ge2/track73 | A song: there's a cricket on the floor. | music, boy
b Listen. Where is the cricket? | cricket | cake, bus | Yes! On the floor.
B ge2/track74 | A poem with ee and ea words.
b Listen. Tap a word you hear. | tree | bus, cow | Yes! Tree.
r knees | knees | feet, leaf
r tea | cup | tree, bee
r A bee is in the tree. | bee | cup, knees
k A bee is in the tree. | bee
k Touch your knees. | knees
k I drink tea. | cup

L 6.6 | Little Ant | Read a folktale from Mexico about a little ant.
W ant | a very small insect | @ant
W leaf | a flat green part of a plant | @leaf
W windy | when the wind blows hard | @windy
W mouse | a small grey animal with a long tail | @mouse
W cat | a small animal with soft fur | @cat
W dog | an animal that barks | @dog
G Who is stronger? | Ask and answer in a story: ‘Who is the strongest?’ ‘The wind is stronger than the leaf.’ | The cat is stronger than the mouse. / Little Ant is brave.
g The wind is ___ than the leaf. | stronger | strong, strongest | stronger than
g The cat ___ the mouse. | chases | chase, chasing | The cat chases…
g Who is the ___? | strongest | strongly, strong | the strongest
g It was a ___ autumn day. | chilly | chill, chills | chilly = a bit cold
g The dog ___ the cat. | scares | scare, scaring | The dog scares…
g Little Ant ___ brave. | was | were, is | was (past)
g The wind ___ the leaf. | blew | blow, blowed | blow → blew
T Little Ant and the wind | story
> On a chilly autumn day, a leaf fell on Little Ant's foot.
> Little Ant asked the wind, ‘Are you strong? Please blow the leaf away!’
> The wind blew and blew. The leaf flew away.
> But a mouse said, ‘I am strong!’ And a cat said, ‘I am stronger. I chase mice!’
> Little Ant laughed. ‘We are all strong in different ways!’
q What fell on Little Ant's foot? | a leaf | a stone, an apple | a leaf fell on Little Ant's foot.
q Who did Little Ant ask for help? | the wind | the dog, the sun | Little Ant asked the wind.
q What did the wind do? | blew the leaf away | ate the leaf, slept | The wind blew and blew. The leaf flew away.
q Who chases mice? | the cat | the dog, the ant | I chase mice!
q What did Little Ant learn? | we are all strong in different ways | cats are bad, wind is cold | We are all strong in different ways!
t A leaf fell on Little Ant's foot. | T | a leaf fell on Little Ant's foot.
t The mouse blew the leaf away. | F | The wind blew the leaf away.
t The cat chases mice. | T | I chase mice!
o The wind is stronger than the leaf.
o The cat chases the mouse.
o Little Ant is brave.
s mouse | mous, mowse
s windy | windi, windey
s chase | chace, chais
s dog | dogg, dug
e mouse | mouse
e dog | dog
B ge2/track75 | A folktale from Mexico: Little Ant. | windy, book
b Listen. Who is the story about? | ant | cow, duck | Yes! Little Ant.
b Listen again. What fell on Little Ant? | leaf | cake, ball | Yes! A leaf.
r mouse | mouse | cat, dog
r windy | windy | leaf, ant
r The cat chases the mouse. | cat | dog, ant
k The wind is stronger than the leaf. | windy
k The cat chases the mouse. | mouse
k Little Ant is brave. | ant

L 6.7 | Check your progress 2 | Play a board game and review Units 4–6.
W moon | it shines in the sky at night | @moon
W shadow | a dark shape made when you block the light | @shadow
W circle | a round shape | @circle
W elephant | a very big grey animal with a long nose | @elephant
W spider | a small animal with eight legs | @spider
W bee | an insect that makes honey | @bee
G Review: Units 4–6 | Use what you learned: ‘Yesterday I walked to school.’ ‘I saw a lion.’ ‘A spider has eight legs.’ ‘Bees make honey.’ | Where were you last night? I was at home.
g Yesterday, I ___ to school. | walked | walk, walks | past -ed
g Last year, I ___ a lion at the zoo. | saw | see, seed | see → saw
g Where ___ you last night? | were | was, are | were (past)
g I ___ at home. | was | were, is | was (past)
g A spider has ___ legs. | eight | six, two | 8 legs
g Bees ___ honey. | make | makes, making | They make…
g A circle is ___. | round | square, long | round
T Last night and yesterday | text
> Let's play! Count your steps and move.
> Card 12: Find an animal with eight legs. It's a spider!
> Card 13: Find a heavy animal. It's an elephant!
> Card 14: Where were you last night? I was at home. I looked at the moon.
> Card 15: What did you do yesterday? I played with my shadow. You win!
q What animal has eight legs? | a spider | a bee, an elephant | It's a spider!
q What is the heavy animal? | an elephant | a spider, a bee | It's an elephant!
q Where were you last night? | at home | at the zoo, on the Moon | I was at home.
q What did you look at? | the moon | a book, a spider | I looked at the moon.
q What did you play with yesterday? | my shadow | a ball, a kite | I played with my shadow.
t A spider has eight legs. | T | an animal with eight legs … a spider.
t An elephant is light. | F | An elephant is heavy.
t I was at home last night. | T | I was at home.
o Where were you last night?
o I was at home.
o A spider has eight legs.
s moon | mune, mon
s shadow | shadou, shaddow
s circle | sircle, circel
s spider | spyder, spidar
e bee | bee
e moon | moon
r elephant | elephant | spider, bee
r shadow | shadow | moon, circle
r Bees make honey. | bee | spider, elephant
k I was at home. | moon
k I saw an elephant. | elephant
k A spider has eight legs. | spider
""")),
("The world around us", "Listening and speaking", "Caring for our planet, parts of a plant, gifts from trees, this, these, that and those, long o sounds, and the story of a woman who planted trees.", parse("""
L 7.1 | Caring for planet Earth | Talk about ways to care for our planet.
W plant | a living thing that grows in the ground | @plant
W water | the plants need it to grow | @water
W bin | you put rubbish in it | @bin
W recycle | use old things again to make new things | @recycle
W paper | you write and draw on it | @paper
W planet | a big round world, like Earth | @planet
G He is …ing with… | Say who is helping: ‘He is planting trees with his friends.’ ‘She is picking up rubbish with her aunt.’ | We are watering the plants. / Let's care for our planet!
g He is ___ trees with his friends. | planting | plant, plants | is planting
g She is picking ___ rubbish. | up | on, at | pick up
g We are ___ the plants. | watering | water, waters | are watering
g Put the paper in the ___ bin. | recycling | recycle, recycles | the recycling bin
g She is helping ___ aunt. | her | hers, she | her aunt
g He is working with ___ uncle. | his | her, he | his uncle
g ___ care for our planet! | Let's | Lets, Let | Let's…
T Earth Day | text
> Today is Earth Day. Su Lyn and her friends are helping our planet.
> Su Lyn is planting a tree with her grandma.
> Tom is watering the plants with his uncle.
> Mia is picking up rubbish and putting it in the bin.
> Everyone is recycling paper. Thank you, helpers!
q What day is it? | Earth Day | Sports Day, Monday | Today is Earth Day.
q What is Su Lyn doing? | planting a tree | sleeping, swimming | Su Lyn is planting a tree.
q Who is Tom working with? | his uncle | his aunt, his teacher | Tom is watering the plants with his uncle.
q Where does Mia put the rubbish? | in the bin | in the sea, in her bag | putting it in the bin.
q What is everyone recycling? | paper | food, toys | Everyone is recycling paper.
t Su Lyn is planting a tree with her grandma. | T | Su Lyn is planting a tree with her grandma.
t Tom is picking up rubbish. | F | Tom is watering the plants.
t Everyone is recycling paper. | T | Everyone is recycling paper.
o We are watering the plants.
o Put the rubbish in the bin.
o Let's care for our planet!
s plant | plent, plannt
s water | woter, watter
s paper | papper, payper
s recycle | recicle, recycel
e bin | bin
e plant | plant
B ge2/track77 | Listen: Su Lyn and Earth Day. | girl, grandma
b Listen. What day is it? | planet | cake, bus | Yes! Earth Day.
B ge2/track78 | Listen: planting, watering, picking up rubbish and recycling. | boy, plant
b Listen. Tap an action you hear. | water | cow, cake | Yes! Watering.
B ge2/track79 | A poem about the blue sky and our planet. | music, globe
b Listen. What colour is the sky? | sky | cake, cow | Yes! Blue.
r recycle | recycle | bin, plant
r bin | bin | water, paper
r We are watering the plants. | water | bin, paper
k We are watering the plants. | water
k Put the rubbish in the bin. | bin
k Let's care for our planet! | planet

L 7.2 | Plants | Name the parts of a plant.
W seed | a small thing that grows into a plant | @seed
W roots | the parts of a plant under the ground | @root
W leaf | a flat green part of a plant | @leaf
W flower | the pretty part of a plant | @flower
W tree | a very big plant | @tree
W sun | it gives plants light | @sun
G Plants need… | Say what plants need: ‘Plants need water and sun.’ ‘The roots drink water.’ | A seed grows into a plant. / The flower is pretty.
g Plants ___ water and sun. | need | needs, needing | Plants need…
g The roots ___ water. | drink | drinks, drinking | They drink…
g A seed ___ into a plant. | grows | grow, growing | It grows…
g The roots are ___ the ground. | under | on, above | under the ground
g The flower ___ pretty. | is | are, am | The flower is…
g Leaves are ___. | green | greens, greener | Leaves are green.
g I put the seed ___ the soil. | in | on, at | in the soil
T How a plant grows | text
> First, I put a little seed in the soil.
> I give it water every day. The sun shines on it.
> The roots grow down under the ground. They drink water.
> A green stem grows up, and then some leaves.
> At the end, a pretty flower opens. Hello, flower!
q Where do I put the seed? | in the soil | in a cup, on a table | I put a little seed in the soil.
q What do I give it every day? | water | milk, juice | I give it water every day.
q Where do the roots grow? | under the ground | in the sky, on the leaves | The roots grow down under the ground.
q What do the roots do? | drink water | sing, eat bread | They drink water.
q What opens at the end? | a flower | a door, a book | a pretty flower opens.
t I put the seed in the soil. | T | I put a little seed in the soil.
t The roots grow up into the sky. | F | The roots grow down under the ground.
t A flower opens at the end. | T | a pretty flower opens.
o Plants need water and sun.
o A seed grows into a plant.
o The roots drink water.
s seed | sead, sede
s roots | rutes, rootz
s flower | flour, flowr
s grow | groe, gro
e seed | seed
e sun | sun
B ge2/track80 | A poem: Mother Earth, the roots, the stem, the leaf and the flower. | globe, sun
b Listen. Tap a part of a plant you hear. | flower | cake, cow | Yes! A flower.
r seed | seed | flower, leaf
r roots | roots | sun, seed
r Plants need water and sun. | sun | seed, tree
k Plants need water and sun. | sun
k A seed grows into a plant. | seed
k The roots drink water. | plant

L 7.3 | Gifts from trees | Read about the things trees give us.
W fruit | the sweet part of a plant you can eat | @apple
W nuts | hard seeds you can eat | @nut
W wood | the hard part of a tree | @log
W paper | you write and draw on it | @paper
W nest | a home for birds | @nest
W tree | a very big plant | @tree
G Trees give us… | Say what trees give: ‘Trees give us fruit and nuts.’ ‘Paper comes from trees.’ | Birds make nests in trees. / We can recycle paper.
g Trees ___ us fruit. | give | gives, giving | Trees give…
g Paper ___ from trees. | comes | come, coming | Paper comes from…
g Birds make nests ___ trees. | in | on, at | in trees
g We make tables from ___. | wood | woods, wooden | from wood
g We can ___ paper. | recycle | recycles, recycling | We can recycle…
g Monkeys eat ___ and fruit. | nuts | nut, nuts' | nuts
g Trees are homes ___ animals. | for | four, to | homes for animals
T Gifts from trees | text
> Trees give us a lot of gifts.
> We eat fruit and nuts from trees.
> Trees are homes for birds, insects and monkeys.
> We use wood to make tables and chairs. Paper comes from trees too.
> We can recycle paper to save trees. Thank you, trees!
q What do we eat from trees? | fruit and nuts | meat and fish, bread | We eat fruit and nuts from trees.
q Who lives in trees? | birds, insects and monkeys | fish, cows | Trees are homes for birds, insects and monkeys.
q What do we make with wood? | tables and chairs | clothes, shoes | to make tables and chairs.
q What comes from trees too? | paper | water, glass | Paper comes from trees too.
q How can we save trees? | recycle paper | cut trees, burn paper | We can recycle paper to save trees.
t We eat nuts from trees. | T | We eat fruit and nuts from trees.
t Fish live in trees. | F | Birds, insects and monkeys live in trees.
t Paper comes from trees. | T | Paper comes from trees too.
o Trees give us fruit.
o Paper comes from trees.
o We can recycle paper.
s wood | wud, wod
s fruit | frute, froot
s nuts | nutz, nats
s nest | nesst, neast
e nest | nest
e nut | nut
B ge2/track81 | Read and listen: gifts from trees. | book, tree
b Listen. What do trees give us? | apple | cake, car | Yes! Fruit.
r nuts | nut | paper, log
r wood | log | nut, nest
r Paper comes from trees. | paper | nut, nest
k Trees give us fruit. | apple
k Paper comes from trees. | paper
k We can recycle paper. | recycle

L 7.4 | This, these, that, those | Talk about things near and far.
W potato | a vegetable that grows under the ground | @potato
W onion | a round vegetable that can make you cry | @onion
W mango | a sweet yellow fruit | @mango
W pear | a green fruit, thin at the top | @pear
W watermelon | a big green fruit, red inside | @watermelon
W orange | a round orange fruit | @orange
G this / these, that / those | Near: this mango, these pears. Far: that watermelon, those oranges. | I want these mangoes, please. / How much are those?
g I want ___ mango. It's here. | this | these, those | near, one
g ___ pears are green. They are here. | These | This, That | near, many
g Look at ___ watermelon over there! | that | this, these | far, one
g ___ oranges over there are big. | Those | These, That | far, many
g Can I have ___ potatoes, please? | these | this, that | near, many
g Dig a hole and put the plant ___. | in | on, at | put it in
g Fill the hole ___ soil. | with | on, of | fill with
T At the fruit stand | dialogue
> Boy: Good morning! Can I have this mango, please?
> Seller: Here you are. Anything else?
> Boy: How much are these pears?
> Seller: They are two for one dollar.
> Boy: And that big watermelon over there? Mum loves watermelon!
q What does the boy want first? | this mango | that orange, a potato | Can I have this mango, please?
q What does he ask about next? | these pears | those onions, that pineapple | How much are these pears?
q How much are the pears? | two for one dollar | ten dollars, one each | They are two for one dollar.
q Where is the watermelon? | over there | in his bag, near him | that big watermelon over there?
q Who loves watermelon? | Mum | Dad, the seller | Mum loves watermelon!
t The boy wants this mango. | T | Can I have this mango, please?
t The pears are ten dollars. | F | They are two for one dollar.
t The watermelon is big. | T | that big watermelon
o I want this mango.
o These pears are green.
o Look at that watermelon!
s potato | potatoe, poteto
s onion | onyon, union
s pear | pare, peer
s mango | mangoe, mungo
e pear | pear
e mango | mango
B ge2/track82 | Listen: choosing a plant and planting it. | girl, shop
b Listen. What do they plant? | plant | cake, bus | Yes! A plant.
B ge2/track83 | Listen: at the fruit stand. | boy, shop
b Listen. Tap a fruit you hear. | mango | bread, cake | Yes! Mangoes.
b Listen again. Tap a fruit you hear. | pear | cow, bus | Yes! Pears.
r onion | onion | potato, pear
r watermelon | watermelon | mango, orange
r Those oranges are big. | orange | onion, potato
k I want this mango. | mango
k These pears are green. | pear
k Look at that watermelon! | watermelon

L 7.5 | Long o sounds | Read words with o_e, oa, ow and o.
W boat | it takes you across the water | @boat
W bowl | a round dish for soup | @bowl
W crow | a big black bird | @crowbird
W snow | soft white ice that falls in winter | @snow
W toes | the small parts at the end of your feet | @toes
W rope | a long thick string | @rope
G o_e, oa, ow | These letters can all say ‘o’: rope, boat, snow, bowl, go. | The boat is slow. / I see snow!
g The ___ is on the water. | boat | bote, bowt | oa
g I eat soup from a ___. | bowl | bole, boal | ow
g It is cold. I see ___. | snow | sno, snoa | ow
g A ___ is a big black bird. | crow | croe, cro | ow
g Let's ___ to the park! | go | goe, gow | o
g The turtle is ___. | slow | slo, sloe | ow
g Wiggle your ___. | toes | tows, tose | oe
T Snow day | poem
> Look out the window, oh, what do I see?
> Snow on the boat, snow on the tree!
> A crow on the roof, so black and so slow,
> Hold my hand, let's go in the snow.
> Then home for hot soup in a big blue bowl!
q What does the child see out of the window? | snow | rain, the sun | what do I see? Snow…
q Where is the snow? | on the boat and the tree | in the bowl, on the dog | Snow on the boat, snow on the tree!
q What colour is the crow? | black | white, blue | so black and so slow
q Where do we go? | in the snow | to school, to the beach | let's go in the snow.
q What do we eat at home? | hot soup | ice cream, cake | home for hot soup in a big blue bowl!
t There is snow on the tree. | T | snow on the tree!
t The crow is white. | F | The crow is black.
t The soup is in a blue bowl. | T | in a big blue bowl!
o The boat is slow.
o I see snow!
o Let's go!
s boat | bote, bowt
s snow | sno, snoe
s bowl | bole, bowel
s rope | roap, rop
e boat | boat
e snow | snow
B ge2/track84 | A song: holding hands in the snow. | music, friend
b Listen. What is falling? | snow | cake, ball | Yes! Snow.
B ge2/track85 | Listen and write words with a long o.
b Listen. Tap a word you hear. | boat | cake, cow | Yes! A boat.
B ge2/track86 | A poem: five little seeds. | seed, sun
b Listen. What do the seeds grow into? | flower | cake, car | Yes! Plants and flowers.
r crow | crow | boat, bowl
r bowl | bowl | snow, rope
r I see snow! | snow | boat, crow
k The boat is slow. | boat
k I see snow! | snow
k Let's go! | go

L 7.6 | The woman who planted trees | Read about Wangari Maathai, who planted trees in Kenya.
W tree | a very big plant | @tree
W seed | a small thing that grows into a plant | @seed
W plant | put a seed or tree in the ground | @plant
W water | plants need it to grow | @water
W country | a land with its own people, like Kenya | @globe
W women | more than one woman | @women
G Little things can make a big difference. | Talk about helping: ‘She planted trees.’ ‘Little things can make a big difference.’ | She helped her country. / We can plant trees too.
g Wangari ___ in Kenya. | lived | live, living | past -ed
g She ___ a lot of trees. | planted | plant, planting | past -ed
g She ___ women to plant trees. | helped | help, helping | past -ed
g Little things can ___ a big difference. | make | makes, made | can + verb
g We ___ plant trees too! | can | cans, are | We can…
g People called them ___ Trees. | Mama | Mamas, Mum | Mama Trees
g Trees need water ___ sun. | and | but, or | and
T Wangari and the trees | story
> Wangari Maathai lived in Kenya, a country in Africa.
> One day, she saw that many trees were gone. The land was dry.
> Wangari planted some seeds. She gave them water every day.
> She helped many women to plant trees too. Soon there were millions of trees!
> Wangari said, ‘Little things can make a big difference.’
q Where did Wangari live? | in Kenya | in Mexico, in China | Wangari Maathai lived in Kenya.
q What did she see? | many trees were gone | lots of snow, a big city | many trees were gone.
q What did she plant? | seeds | cakes, rocks | Wangari planted some seeds.
q Who did she help? | many women | the animals, the king | She helped many women to plant trees too.
q What did Wangari say? | little things can make a big difference | trees are bad, let's go home | ‘Little things can make a big difference.’
t Wangari lived in Kenya. | T | Wangari Maathai lived in Kenya.
t Wangari cut down trees. | F | She planted trees.
t Soon there were millions of trees. | T | Soon there were millions of trees!
o She planted trees.
o Little things can make a big difference.
o We can plant trees too.
s tree | trea, tre
s seed | sead, sede
s plant | plent, plannt
s Kenya | Kenia, Kenyia
e tree | tree
e seed | seed
B ge2/track87 | Read and listen: Wangari Maathai. | book, seed
b Listen. What did Wangari plant? | tree | cake, car | Yes! Trees.
b Listen again. Where did she live? | globe | moon, sea | Yes! In Kenya, in Africa.
r seed | seed | tree, water
r water | water | seed, tree
r She planted trees. | tree | seed, water
k She planted trees. | tree
k Little things can make a big difference. | seed
k We can plant trees too. | plant
""")),
("Home, sweet home", "Reading and writing", "Different kinds of homes, rooms and jobs at home, homes around the world, the playground and will, long u and oo sounds, and animal homes.", parse("""
L 8.1 | Kinds of homes | Talk about different homes for people and animals.
W house | a building where people live | @house
W nest | a home for birds | @nest
W hive | a home for bees | @hive
W cave | a big hole in a rock or a hill | @cave
W wall | the side of a room or a building | @wall
W ladder | you climb it to go up | @ladder
G A … lives in a … | Say who lives where: ‘A bird lives in a nest.’ ‘A bee lives in a hive.’ | Mia has a tree house. / Climb up the ladder.
g A bird lives in a ___. | nest | hive, cave | bird → nest
g A bee lives in a ___. | hive | nest, house | bee → hive
g A rabbit lives in a ___. | hole | hive, nest | rabbit → hole
g I live ___ a house. | in | on, at | live in
g Climb ___ the ladder. | up | on, in | climb up
g The tree house has a ___. | roof | rooves, rufe | a roof
g Mia ___ a tree house. | has | have, having | She has…
T Homes | poem
> A nest for a bird, high up in a tree,
> A hive for a bee, buzzing happily.
> A hole for a rabbit, under the ground,
> A cave for a bear, without a sound.
> And a house for me, with my family around!
q Where is the bird's nest? | high up in a tree | under the ground, in a cave | A nest for a bird, high up in a tree.
q Who lives in a hive? | a bee | a bird, a rabbit | A hive for a bee.
q Where is the rabbit's hole? | under the ground | in a tree, on a roof | under the ground.
q Who lives in a cave? | a bear | a bee, me | A cave for a bear.
q Who lives in the house with me? | my family | a bear, a bird | with my family around!
t A bee lives in a hive. | T | A hive for a bee.
t A rabbit lives in a nest. | F | A rabbit lives in a hole.
t I live in a house. | T | a house for me.
o A bird lives in a nest.
o A bee lives in a hive.
o Climb up the ladder.
s house | hous, howse
s nest | nesst, neast
s cave | caev, kave
s ladder | lader, laddar
e cave | cave
e hive | hive
B ge2/track88 | Listen: Mia's tree house. | girl, ladder
b Listen. Where is Mia's house? | tree | sea, bus | Yes! In a tree.
B ge2/track89 | Listen, point and say: roof, wall, stairs, ladder, basket.
b Listen. Tap a word you hear. | ladder | cake, cow | Yes! A ladder.
B ge2/track90 | A poem about homes. | house, music
b Listen. Who lives in a nest? | bird | bee, cow | Yes! A bird.
r hive | hive | nest, cave
r cave | cave | house, hive
r A bird lives in a nest. | nest | hive, cave
k A bird lives in a nest. | nest
k A bee lives in a hive. | hive
k Climb up the ladder. | ladder

L 8.2 | Inside a home | Name rooms and talk about jobs at home.
W kitchen | the room where you cook | @kitchen
W bathroom | the room where you wash | @bathroom
W bedroom | the room where you sleep | @bedroom
W sink | you wash your hands or dishes in it | @kitchensink
W table | you eat at it | @table
W bed | you sleep in it | @bed
G I help at home. I … | Talk about jobs: ‘I make my bed.’ ‘I set the table.’ ‘I tidy my room.’ | Where is the sink? It's in the kitchen. / I wash my hands.
g I ___ my bed every morning. | make | do, makes | make the bed
g I ___ the table for dinner. | set | sit, sets | set the table
g I ___ my room. | tidy | tidies, tidying | tidy my room
g The bed is in the ___. | bedroom | kitchen, bathroom | bed → bedroom
g We cook in the ___. | kitchen | bedroom, bathroom | cook → kitchen
g I wash my hands ___ the sink. | in | on, at | in the sink
g I ___ my teeth in the bathroom. | brush | brushes, brushing | brush my teeth
T Loni helps at home | text
> Loni helps at home every day.
> In the morning, she makes her bed and tidies her bedroom.
> In the bathroom, she washes her hands and brushes her teeth.
> Before dinner, she sets the table in the kitchen.
> After dinner, she puts the dishes in the sink. Thank you, Loni!
q What does Loni do in her bedroom? | makes her bed | cooks, washes dishes | she makes her bed.
q Where does she brush her teeth? | in the bathroom | in the kitchen, in the garden | In the bathroom, she … brushes her teeth.
q When does she set the table? | before dinner | after school, at night | Before dinner, she sets the table.
q Where does she put the dishes? | in the sink | on the bed, in the bin | she puts the dishes in the sink.
q How often does Loni help? | every day | on Sunday, never | Loni helps at home every day.
t Loni makes her bed in the morning. | T | she makes her bed.
t Loni sets the table in the bathroom. | F | She sets the table in the kitchen.
t Loni helps every day. | T | Loni helps at home every day.
o I make my bed.
o I set the table.
o The sink is in the kitchen.
s kitchen | kichen, kitchin
s bedroom | bedrum, bedrom
s table | tabel, taible
s sink | sinc, sinck
e bed | bed
e sink | sink
B ge2/track91 | Listen: Kevin's home. | boy, house
b Listen. Tap a room you hear. | kitchen | cake, cow | Yes! The kitchen.
B ge2/track92 | Listen: Loni helps at home. | girl, house
b Listen. What does Loni make? | bed | cake, kite | Yes! Her bed.
r bathroom | bathroom | kitchen, bedroom
r sink | sink | table, bed
r I set the table. | table | bed, sink
k I make my bed. | bed
k I set the table. | table
k The sink is in the kitchen. | kitchen

L 8.3 | Homes around the world | Read about homes in hot and cold places.
W cave | a big hole in a rock or a hill | @cave
W building | a house, a shop or a school | @building
W hot | very warm | @hot
W cold | not warm | @cold
W boat | it floats on the water | @boat
W snow | soft white ice that falls in winter | @snow
G hot, warm, cool, cold | Talk about homes: ‘In hot places, mud homes stay cool.’ ‘Some homes are on stilts, above the water.’ | Some people live in caves. / It is cold and snowy.
g In hot places, mud homes stay ___. | cool | hot, warm | stay cool
g Some homes are ___ the water. | above | under, between | above the water
g Some people live ___ caves. | in | on, at | in caves
g It is ___ and snowy. | cold | hot, warm | snowy → cold
g A skyscraper is very ___. | tall | short, small | tall building
g Some people live ___ boats. | on | in, at | on a boat
g Cave homes are cool ___ summer. | in | on, at | in summer
T Homes around the world | text
> People live in many kinds of homes.
> In hot places, some homes are made of mud. Mud homes stay cool inside.
> Some homes are on stilts, above the water.
> Some people live in caves. Caves are cool in summer and warm in winter.
> In big cities, a lot of people live in tall buildings called skyscrapers.
q Why are mud homes good in hot places? | they stay cool | they are tall, they float | Mud homes stay cool inside.
q Where are stilt homes? | above the water | under the ground, in a tree | Some homes are on stilts, above the water.
q When are caves warm? | in winter | in summer, at midday | Caves are … warm in winter.
q Where are skyscrapers? | in big cities | on farms, in the sea | In big cities … skyscrapers.
q What is a skyscraper? | a tall building | a small boat, a cave | tall buildings called skyscrapers.
t Mud homes stay cool inside. | T | Mud homes stay cool inside.
t Stilt homes are under the water. | F | They are above the water.
t Skyscrapers are tall buildings. | T | tall buildings called skyscrapers.
o Some people live in caves.
o Mud homes stay cool.
o A skyscraper is very tall.
s cold | colld, coled
s hot | hott, hat
s cool | cule, kool
s mud | mudd, mad
e hot | hot
e cold | cold
B ge2/track93 | Read and listen: homes around the world. | globe, book
b Listen. Where do some people live? | cave | bus, cake | Yes! In caves.
b Listen again. What is very tall? | building | boat, cave | Yes! A skyscraper.
r cold | cold | hot, cave
r building | building | cave, boat
r It is cold and snowy. | snow | hot, building
k Some people live in caves. | cave
k Mud homes stay cool. | hot
k A skyscraper is very tall. | building

L 8.4 | At the playground | Talk about the future with will and won't.
W slide | you go down it at the playground | @slide
W swing | you sit on it and go up and down | @swing
W ladder | you climb it to go up | @ladder
W bridge | it goes over a river or a road | @bridge
W ball | a round toy | @ball
W playground | a place outside where children play | @playground
G Will it…? Yes, it will. / No, it won't. | Guess what will happen: ‘Will the ball slide?’ ‘Yes, it will.’ ‘Will the box roll?’ ‘No, it won't.’ | I will go on the swings. / It won't roll.
g ___ the ball roll? | Will | Is, Are | Will + it…?
g Yes, it ___. | will | won't, be | Yes, it will.
g No, it ___. | won't | will, don't | No, it won't.
g I ___ go on the swings. | will | won't to, am | I will…
g The box ___ roll. It's a square. | won't | will, isn't | won't = will not
g Climb ___ the ladder to the slide. | up | down, in | climb up
g Let's walk ___ the bridge. | across | under, between | across the bridge
T Will it slide? | text
> We are at the playground. Let's do a test!
> Will the ball slide down the slide? Yes, it will. Whoosh!
> Will the book slide down? Yes, it will, but slowly.
> Will the sticky toy slide down? No, it won't. It stays at the top!
> Now I will go down the slide. Wheee!
q Where are the children? | at the playground | at school, at home | We are at the playground.
q Will the ball slide? | yes | no, a little | Yes, it will. Whoosh!
q How does the book slide? | slowly | fast, not at all | Yes, it will, but slowly.
q What won't slide? | the sticky toy | the ball, the book | Will the sticky toy slide down? No, it won't.
q Who goes down the slide at the end? | I do | the teacher, the dog | Now I will go down the slide.
t The ball will slide. | T | Yes, it will.
t The sticky toy will slide. | F | No, it won't.
t I will go down the slide. | T | Now I will go down the slide.
o Will it slide?
o Yes, it will.
o No, it won't.
s slide | slid, slyde
s swing | sweng, swingg
s bridge | brige, bridj
s ladder | lader, laddar
e swing | swing
e ball | ball
B ge2/track94 | Listen: at the playground. | boy, girl, ball
b Listen. Tap a word you hear. | slide | cow, cake | Yes! A slide.
b Listen again. Tap a word you hear. | swing | bus, bed | Yes! The swings.
r swing | swing | slide, ladder
r bridge | bridge | swing, ball
r Will it slide? | slide | bridge, ball
k Will it slide? | slide
k Yes, it will. | ball
k No, it won't. | ball

L 8.5 | Long u and oo sounds | Read words with oo, ue, ew and u_e.
W zoo | a place where you see wild animals | @zoo
W moon | it shines in the sky at night | @moon
W book | you read it | @book
W boot | a big shoe | @boots
W feet | the parts at the end of your legs | @feet
W cook | make food | @chef
G oo, ue, ew | These letters can say ‘oo’: zoo, moon, blue, new. Sometimes oo is short: book, look, foot. | Look at the moon! / I have new blue boots.
g Look at the ___! | moon | mune, moun | oo
g My boots are ___. | blue | bloo, blew | ue
g I have ___ shoes. | new | nue, noo | ew
g I read a ___. | book | buk, boock | short oo
g We went to the ___. | zoo | zu, zue | oo
g ___ at me! | Look | Luk, Lok | short oo
g I put my ___ in the water. | foot | fut, fute | short oo
T A cool house | poem
> I'll build a cool house under the moon,
> With a blue front door and a big round room.
> I'll put new books on a wooden shelf,
> And cook my food all by myself.
> Come to my house soon. Look, it's cool!
q Where will I build my house? | under the moon | in the sea, at the zoo | I'll build a cool house under the moon.
q What colour is the front door? | blue | red, green | With a blue front door.
q What will I put on the shelf? | new books | food, shoes | I'll put new books on a wooden shelf.
q Who will cook the food? | I will | Mum will, the cook will | And cook my food all by myself.
q What is the house like? | cool | small, old | Look, it's cool!
t The door is blue. | T | a blue front door.
t I will put shoes on the shelf. | F | I'll put new books on the shelf.
t The house is under the moon. | T | under the moon.
o Look at the moon!
o I have new blue boots.
o I read a book.
s moon | mune, mon
s book | buk, boock
s blue | bloo, blew
s cook | cuk, kook
e moon | moon
e book | book
B ge2/track95 | Read and listen: a cool house. | house, boy
b Listen. What is in the sky? | moon | cake, cow | Yes! The moon.
B ge2/track96 | Listen: two oo sounds, moon and book.
b Listen. Tap a word you hear. | book | cake, bus | Yes! A book.
B ge2/track97 | A song: let's build a house. | music, ladder
b Listen. What are they building? | house | cake, boat | Yes! A house.
r book | book | moon, zoo
r boot | boots | book, feet
r Look at the moon! | moon | book, zoo
k Look at the moon! | moon
k I have new blue boots. | boots
k I read a book. | book

L 8.6 | Animal homes | Read about animals that build their homes.
W rabbit | an animal with long ears | @rabbit
W bird | an animal with wings and feathers | @bird
W bee | an insect that makes honey | @bee
W ant | a very small insect | @ant
W pond | a small lake | @pond
W tree | a very big plant | @tree
G They build… with… | Say how animals build: ‘Beavers build homes with branches and mud.’ ‘Rabbits dig holes.’ | Bees make hives. / Ants build nests.
g Rabbits ___ holes under the ground. | dig | digs, digging | They dig…
g Beavers build homes ___ branches. | with | on, at | with branches
g Bees ___ hives. | make | makes, making | They make…
g Birds build nests ___ trees. | in | on, at | in trees
g A beaver's home is in a ___. | pond | hive, nest | in a pond
g Termite towers are made of ___. | mud | wood, paper | mud towers
g The queen ___ in the middle. | lives | live, living | She lives…
T Animal builders | text
> Some animals are great builders!
> Rabbits dig long tunnels and holes under the ground.
> Beavers build homes in a pond with branches and mud.
> Termites are tiny insects, but they build very tall towers from mud.
> Birds build nests in trees. What a lot of clever builders!
q What do rabbits dig? | tunnels and holes | ponds, towers | Rabbits dig long tunnels and holes.
q Where do beavers build their homes? | in a pond | in a tree, in a cave | Beavers build homes in a pond.
q What do beavers use? | branches and mud | paper and glue, stones | with branches and mud.
q What do termites build? | tall towers | nests in trees, boats | they build very tall towers from mud.
q Where do birds build nests? | in trees | under the ground, in ponds | Birds build nests in trees.
t Rabbits dig holes. | T | Rabbits dig long tunnels and holes.
t Termites are very big. | F | Termites are tiny insects.
t Birds build nests in trees. | T | Birds build nests in trees.
o Rabbits dig holes.
o Bees make hives.
o Birds build nests in trees.
s rabbit | rabit, rabbet
s pond | pund, ponde
s hole | hol, whole
s mud | mudd, mad
e pond | pond
e bird | bird
B ge2/track98 | Read and listen: animal homes. | book, nest
b Listen. Who digs holes? | rabbit | bird, bee | Yes! Rabbits.
b Listen again. Where do beavers build? | pond | tree, cave | Yes! In a pond.
r pond | pond | rabbit, bee
r bird | bird | rabbit, ant
r Rabbits dig holes. | rabbit | bird, pond
k Rabbits dig holes. | rabbit
k Bees make hives. | hive
k Birds build nests in trees. | nest
""")),
("Let's explore the city!", "Listening and speaking", "Things in a city, a trip to the aquarium, finding our way, past, present and future, opposites, and the story of City Mouse and Country Mouse.", parse("""
L 9.1 | Things in a city | Name things you see and hear in a city.
W helicopter | it flies with big turning blades | @helicopter
W ferry | a boat that carries people across water | @ferry
W train | it runs on a track | @train
W taxi | a car you pay to ride in | @taxi
W bus | a big car for a lot of people | @bus
W traffic light | red means stop and green means go | @trafficlight
G I do too. / I don't. | Agree or not: ‘I like trains.’ ‘I do too!’ ‘I don't like noisy streets.’ ‘I don't either.’ | Wait for the green light. / I like helicopters.
g I like trains. ___ too! | I do | I am, I like | I do too.
g I like taxis. ___. | I don't | I not, I doesn't | I don't.
g Wait ___ the green light. | for | to, of | wait for
g Red ___ stop. | means | mean, meaning | Red means…
g Green means ___. | go | stop, wait | green = go
g We went on a ___ ride. | helicopter | helicopters, helicoptor | a helicopter ride
g The ferry goes ___ the river. | across | under, between | across the river
T At the crossing | poem
> At the crossing, stop and wait,
> The traffic light is red, don't be late!
> Cars and taxis, buses too,
> Wait until the light turns green for you.
> Look left, look right, then cross the road. Off we go!
q Where do you stop and wait? | at the crossing | at school, at the zoo | At the crossing, stop and wait.
q What colour is the light at first? | red | green, blue | The traffic light is red.
q What things are on the road? | cars, taxis and buses | boats, trains | Cars and taxis, buses too.
q When can you cross? | when the light turns green | when it is red, at night | Wait until the light turns green.
q What do you do before you cross? | look left and right | run fast, close your eyes | Look left, look right, then cross the road.
t You stop when the light is red. | T | The traffic light is red … stop and wait.
t You cross when the light is red. | F | You cross when it is green.
t You look left and right. | T | Look left, look right.
o I like trains.
o I do too!
o Wait for the green light.
s train | trane, trein
s taxi | taxy, taksi
s ferry | fery, ferrie
s bus | buss, bas
e bus | bus
e taxi | taxi
B ge2/track99 | Listen: Malik's helicopter ride over the city. | boy, building
b Listen. What does Malik ride in? | helicopter | bus, boat | Yes! A helicopter.
B ge2/track100 | Listen and say: traffic, helicopter, ferry, musicians, underground train.
b Listen. Tap a word you hear. | ferry | cake, cow | Yes! A ferry.
b Listen again. Tap a word you hear. | train | bed, cake | Yes! A train.
B ge2/track101 | A poem about the zebra crossing. | boy, bus
b Listen. Where do you wait? | trafficlight | sea, bed | Yes! At the crossing.
r ferry | ferry | train, taxi
r traffic light | trafficlight | taxi, bus
r Wait for the green light. | trafficlight | train, helicopter
k I like trains. | train
k I do too! | train
k Wait for the green light. | trafficlight

L 9.2 | At the aquarium | Describe sea animals at the aquarium.
W octopus | a sea animal with eight arms | @octopus
W penguin | a black and white bird that swims | @penguin
W turtle | an animal with a hard shell | @turtle
W dolphin | a clever sea animal that jumps | @dolphin
W fish | an animal that lives in water | @fish
W hat | you wear it on your head | @hat
G It's… / They're… | Describe animals: ‘The octopus is clever.’ ‘The penguins are cute and clumsy.’ | The dolphin is fast. / I want that hat!
g The octopus ___ clever. | is | are, am | It is…
g The penguins ___ cute. | are | is, am | They are…
g The dolphin is very ___. | fast | fastly, faster | fast
g The turtle is ___ and gentle. | slow | slowly, slows | slow
g I want ___ hat over there. | that | this, these | far, one
g Can I have ___ gloves over there? | those | that, this | far, many
g An octopus has eight ___. | arms | arm, arm's | eight arms
T A day at the aquarium | text
> Welcome to the city aquarium! Here are our amazing animals.
> Our octopus is very clever. It can open a jar!
> The penguins are cute, but they are clumsy when they walk.
> The sea turtle is big and gentle. It swims slowly.
> Don't miss the dolphin show at three o'clock! The dolphins are very fast.
q What can the octopus do? | open a jar | sing a song, fly | It can open a jar!
q How do the penguins walk? | clumsily | very fast, on their heads | they are clumsy when they walk.
q How does the sea turtle swim? | slowly | fast, backwards | It swims slowly.
q When is the dolphin show? | at three o'clock | at ten o'clock, at night | the dolphin show at three o'clock!
q What are the dolphins like? | very fast | slow, sleepy | The dolphins are very fast.
t The octopus is clever. | T | Our octopus is very clever.
t The sea turtle swims fast. | F | It swims slowly.
t The dolphin show is at three o'clock. | T | at three o'clock!
o The octopus is clever.
o The penguins are cute.
o I want that hat.
s fish | fich, fesh
s turtle | turtel, tertle
s dolphin | dolfin, dolphine
s octopus | octapus, octopos
e fish | fish
e hat | hat
B ge2/track102 | Listen: an announcement at the aquarium. | fish, girl
b Listen. Tap an animal you hear. | octopus | cow, duck | Yes! An octopus.
b Listen again. Tap an animal you hear. | penguin | lion, cat | Yes! A penguin.
B ge2/track103 | Listen: at the aquarium shop. | girl, shop
b Listen. What does the girl want? | hat | cake, bus | Yes! That hat.
r dolphin | dolphin | turtle, fish
r octopus | octopus | penguin, dolphin
r The penguins are cute. | penguin | octopus, turtle
k The octopus is clever. | octopus
k The penguins are cute. | penguin
k I want that hat. | hat

L 9.3 | Going places | Ask the way and give directions.
W map | a picture that shows where places are | @map
W market | a place where people buy food | @market
W museum | a building with old and special things | @museum
W river | a long stretch of water | @riverbank
W bridge | it goes over a river or a road | @bridge
W cafe | a small place to eat and drink | @shop
G Go straight ahead. Turn left. | Give directions: ‘Go straight ahead. Turn right. The museum is next to the market.’ | Where is the cafe? / Take the first left.
g Go ___ ahead. | straight | strait, straightly | straight ahead
g Turn ___ at the bridge. | right | write, rite | turn right
g Take the ___ left. | first | one, firstly | the first left
g ___ is the museum? | Where | Are, Who | Where is…?
g The cafe is ___ the river. | next to | next, near of | next to
g Walk ___ the bridge. | across | under, between | across the bridge
g Can I have a ___, please? | sandwich | sandwichs, sandwiches | a sandwich
T Where are you? | dialogue
> Dad: Where are you, Lily? I'm at the museum.
> Lily: I'm at the market, Dad. How do I get to the museum?
> Dad: Go straight ahead. Walk across the bridge over the river.
> Dad: Then turn right. The museum is next to the Riverside Cafe.
> Lily: Thanks, Dad! See you at the cafe. I want a smoothie!
q Where is Dad? | at the museum | at the market, at the zoo | I'm at the museum.
q Where is Lily? | at the market | at school, at home | I'm at the market, Dad.
q What does Lily walk across? | the bridge | the road, the park | Walk across the bridge over the river.
q What is next to the museum? | the Riverside Cafe | the market, the zoo | next to the Riverside Cafe.
q What does Lily want? | a smoothie | a pizza, a hat | I want a smoothie!
t Dad is at the museum. | T | I'm at the museum.
t Lily turns left after the bridge. | F | She turns right.
t The museum is next to the cafe. | T | next to the Riverside Cafe.
o Go straight ahead.
o Turn right.
o Where is the museum?
s map | mapp, mop
s museum | musium, mewseum
s bridge | brige, bridj
s river | rivar, rever
e map | map
e river | riverbank
B ge2/track104 | Listen and follow the directions on the map. | boy, girl
b Listen. What do they look at? | map | cake, cow | Yes! A map.
B ge2/track105 | Listen: where are you? | girl, phone
b Listen. Tap a place you hear. | market | sea, bed | Yes! The market.
b Listen again. Tap a place you hear. | museum | cow, sea | Yes! The museum.
B ge2/track106 | Listen: ordering at the Riverside Cafe. | boy, girl
b Listen. Where are they eating? | shop | bus, bed | Yes! At the cafe.
r museum | museum | market, map
r river | riverbank | bridge, museum
r Walk across the bridge. | bridge | map, market
k Go straight ahead. | map
k Turn right. | trafficlight
k Where is the museum? | museum

L 9.4 | Yesterday, today, tomorrow | Talk about the past, the present and the future.
W skateboard | a board with wheels you ride | @skateboard
W puppet | a toy you move with your hand or strings | @puppet
W dolphin | a clever sea animal that jumps | @dolphin
W zoo | a place where you see wild animals | @zoo
W today | this day | @sunny
W tomorrow | the day after today | @morning
G went / is going / will go | Talk about time: ‘Yesterday, we went to the zoo. Today, we are skateboarding. Tomorrow, we will see a puppet show.’ | Tomorrow, I will go to the dolphin show. / What will you do tomorrow?
g Yesterday, we ___ to the zoo. | went | go, will go | past
g Today, we ___ skateboarding. | are | were, will | now: are …ing
g Tomorrow, we ___ see a puppet show. | will | did, are | future: will
g What ___ you do tomorrow? | will | did, are | What will you…?
g Yesterday, I ___ a dolphin show. | saw | see, will see | past of see
g Today, my sister ___ playing. | is | was, will | now: is …ing
g Tomorrow, he ___ ride his skateboard. | will | is, did | future: will
T Our city holiday | text
> Yesterday, my brother and I went to the zoo. We saw a lion!
> Today, we are skateboarding in the skate park. It's fun!
> Tomorrow, we will see a puppet show.
> Then we will go to the dolphin show by the river.
> What will you do tomorrow?
q Where did they go yesterday? | to the zoo | to the park, to school | Yesterday … went to the zoo.
q What did they see? | a lion | a dolphin, a puppet | We saw a lion!
q What are they doing today? | skateboarding | swimming, sleeping | Today, we are skateboarding.
q What will they see tomorrow? | a puppet show | a film, a lion | Tomorrow, we will see a puppet show.
q Where is the dolphin show? | by the river | at the zoo, at school | the dolphin show by the river.
t Yesterday they went to the zoo. | T | Yesterday … went to the zoo.
t Today they are at the dolphin show. | F | Today they are skateboarding.
t Tomorrow they will see a puppet show. | T | Tomorrow, we will see a puppet show.
o Yesterday, we went to the zoo.
o Today, we are skateboarding.
o Tomorrow, we will see a show.
s today | todey, tooday
s puppet | pupet, puppit
s zoo | zu, zooh
s show | sho, shoe
e zoo | zoo
e puppet | puppet
B ge2/track107 | Listen: a brother and sister in the city today and tomorrow. | boy, girl, calendar
b Listen. What are they doing today? | skateboard | cake, bed | Yes! Skateboarding.
b Listen again. What will they see? | puppet | cow, bus | Yes! A puppet show.
r skateboard | skateboard | puppet, dolphin
r puppet | puppet | zoo, skateboard
r Tomorrow, we will see a show. | puppet | zoo, skateboard
k Yesterday, we went to the zoo. | zoo
k Today, we are skateboarding. | skateboard
k Tomorrow, we will see a show. | puppet

L 9.5 | Opposites | Learn opposites and words that end in -ly.
W day | when it is light outside | @sunny
W night | when it is dark | @night
W stop | don't move | @stop
W go | start to move | @go
W happy | feeling good | @happy
W sad | feeling bad | @sad
G Opposites and -ly | Opposites: day / night, stop / go, happy / sad, big / small. Add -ly to say how: slow → slowly, quick → quickly. | The turtle walks slowly. / The cheetah runs quickly.
g The opposite of day is ___. | night | morning, sun | day / night
g The opposite of stop is ___. | go | wait, come | stop / go
g The opposite of happy is ___. | sad | angry, big | happy / sad
g The turtle walks ___. | slowly | slow, slowed | slow → slowly
g The cheetah runs ___. | quickly | quick, quicks | quick → quickly
g Please talk ___ in the library. | quietly | quiet, quieter | quiet → quietly
g The opposite of big is ___. | small | tall, long | big / small
T The opposites song | poem
> Day and night, left and right,
> Stop and go, high and low.
> Happy, sad, up and down,
> A big smile and a little frown.
> Opposites are everywhere, look around!
q What is the opposite of day? | night | morning, sun | Day and night.
q What goes with stop? | go | wait, run | Stop and go.
q What goes with high? | low | tall, up | high and low.
q What is the opposite of happy? | sad | angry, up | Happy, sad.
q Where are opposites? | everywhere | at school only, in the sea | Opposites are everywhere.
t Day and night are opposites. | T | Day and night.
t High and tall are opposites. | F | High and low are opposites.
t Stop and go are opposites. | T | Stop and go.
o Day and night.
o Stop and go.
o The turtle walks slowly.
s night | nite, nigt
s stop | stopp, stap
s happy | hapy, happi
s slowly | slowley, slowy
e stop | stop
e go | go
B ge2/track108 | A song about opposites. | music, happy
b Listen. Tap a word you hear. | night | cake, cow | Yes! Night.
B ge2/track109 | Listen: words that end in -ly. | cheetah
b Listen. Tap a word you hear. | turtle | cake, bed | Yes! The turtle walks slowly.
r stop | stop | go, sad
r sad | sad | happy, night
r The turtle walks slowly. | turtle | cheetah, stop
k Day and night. | night
k Stop and go. | stop
k The turtle walks slowly. | turtle

L 9.6 | City Mouse and Country Mouse | Read a play about two mice who visit each other.
W mouse | a small grey animal with a long tail | @mouse
W city | a very big town | @building
W countryside | land with fields and trees, away from towns | @countryside
W taxi | a car you pay to ride in | @taxi
W cat | a small animal with soft fur | @cat
W star | a small bright light in the night sky | @star
G I prefer… | Say what you like more: ‘I like the city. I prefer the lights.’ ‘I prefer the quiet countryside.’ | There are a lot of stars. / Home is the best place.
g I ___ the countryside. | prefer | prefers, preferring | I prefer…
g There ___ a lot of stars. | are | is, am | There are…
g The city is ___ and busy. | noisy | noise, noisily | noisy
g The countryside is ___. | quiet | quite, quietly | quiet
g Cindy ___ in the city. | lives | live, living | She lives…
g The cat ___ the mice. | chased | chase, chases | past -ed
g Home is the ___ place. | best | better, good | the best
T City Mouse and Country Mouse | play
> Callie (City Mouse): Come to the city, Cindy! There are bright lights and parties!
> Cindy (Country Mouse): Okay! Wow, look at the tall buildings and the taxis.
> Callie: Oh no, a big cat! Run!
> Cindy: The city is too noisy for me. I prefer the quiet countryside, with berries and stars.
> Callie and Cindy: We are different, but we are friends. Home is the best place!
q Who lives in the city? | Callie | Cindy, the cat | Callie (City Mouse).
q What does Callie say is in the city? | bright lights and parties | berries and stars, cows | There are bright lights and parties!
q What chases the mice? | a big cat | a dog, a taxi | Oh no, a big cat!
q What does Cindy prefer? | the quiet countryside | the noisy city, the big cat | I prefer the quiet countryside.
q What do the mice say at the end? | home is the best place | let's live in the city, cats are nice | Home is the best place!
t Callie lives in the city. | T | Callie (City Mouse).
t Cindy prefers the city. | F | She prefers the countryside.
t The mice are friends. | T | we are friends.
o I prefer the countryside.
o There are a lot of stars.
o Home is the best place.
s mouse | mous, mowse
s city | sity, citty
s quiet | quite, quiyet
s taxi | taxy, taksi
e mouse | mouse
e cat | cat
B ge2/track110 | A play: City Mouse and Country Mouse. | stage, building, countryside
b Listen. Who is the play about? | mouse | cow, duck | Yes! Two mice.
b Listen again. What chases them in the city? | cat | dog, bus | Yes! A cat.
r countryside | countryside | building, taxi
r city | building | countryside, star
r There are a lot of stars. | star | taxi, cat
k I prefer the countryside. | countryside
k There are a lot of stars. | star
k Home is the best place. | house

L 9.7 | Check your progress 3 | Play a board game and review Units 7–9.
W plant | a living thing that grows in the ground | @plant
W flower | the pretty part of a plant | @flower
W kitchen | the room where you cook | @kitchen
W slide | you go down it at the playground | @slide
W train | it runs on a track | @train
W museum | a building with old and special things | @museum
G Review: Units 7–9 | Use what you learned: ‘These pears are green.’ ‘Will it slide? Yes, it will.’ ‘Yesterday I went to the museum.’ | Name the parts of a plant. / Spell a three-letter word.
g ___ pears are green. They are here. | These | This, That | near, many
g Will it slide? Yes, it ___. | will | won't, is | Yes, it will.
g Tomorrow, we ___ go to the museum. | will | did, are | future: will
g Yesterday, we ___ to the park. | went | go, will go | past
g The roots are ___ the ground. | under | on, above | under
g We cook in the ___. | kitchen | bedroom, bathroom | kitchen
g The turtle walks ___. | slowly | slow, slowed | slowly
T The city board game | text
> Let's play! Count and move along the city streets.
> Card 12: Spell a three-letter word. B-U-S, bus!
> Card 13: Name three things in a house: a kitchen, a bed and a sink.
> Card 15: Name the parts of a plant: roots, a stem, leaves and a flower.
> Card 16: Say something you did yesterday. I went to the museum. You win!
q What word do you spell? | bus | cat, map | B-U-S, bus!
q What things in a house do you name? | a kitchen, a bed and a sink | a slide and a swing, a train | a kitchen, a bed and a sink.
q What part of a plant grows under the ground? | the roots | the flower, the leaves | roots, a stem, leaves and a flower.
q What did I do yesterday? | went to the museum | went to the zoo, played football | I went to the museum.
q Where do you move? | along the city streets | in the sea, up a tree | move along the city streets.
t Bus has three letters. | T | B-U-S.
t A slide is in a house. | F | A kitchen, a bed and a sink are in a house.
t I went to the museum yesterday. | T | I went to the museum.
o These pears are green.
o Will it slide? Yes, it will.
o I went to the museum.
s plant | plent, plannt
s flower | flour, flowr
s kitchen | kichen, kitchin
s museum | musium, mewseum
e bus | bus
e plant | plant
r slide | slide | train, kitchen
r museum | museum | train, plant
r Will it slide? | slide | kitchen, flower
k These pears are green. | pear
k Will it slide? | slide
k I went to the museum. | museum
""")),
]

# the lesson pattern in the video: three pictures, three sentences (esl.young_video)
PATTERN = {
    "1.0": [("friend", "This is my friend."), ("hello", "Hello! Goodbye!"), ("cake", "My birthday is on the 3rd of May.")],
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
    "4.1": [("shadow", "My shadow is long."), ("sun", "The sun is high."), ("shadow", "I can see my shadow.")],
    "4.2": [("torch", "Turn on the torch."), ("wall", "Look at the wall."), ("night", "It is dark.")],
    "4.3": [("globe", "The Earth goes around the Sun."), ("moon", "We see the Moon at night."), ("sun", "The Sun is a star.")],
    "4.4": [("rocket", "I climbed into my rocket."), ("wave", "I waved goodbye."), ("moon", "I walked on the Moon.")],
    "4.5": [("kite", "My kite can fly high."), ("night", "It is dark at night."), ("raincoat", "Put on your raincoat.")],
    "4.6": [("rocket", "First, we got into the rocket."), ("moon", "Then we flew to the Moon."), ("rock", "We collected some rocks.")],
    "5.1": [("hands", "How many children are there?"), ("ten", "There are twenty."), ("ten", "Ten, twenty, thirty, forty.")],
    "5.2": [("circle", "It's a big red circle."), ("triangle", "A triangle has three sides."), ("square", "What shape is it?")],
    "5.3": [("ruler", "How long is the table?"), ("hands", "It's six hands long."), ("ruler", "I use a ruler.")],
    "5.4": [("zoo", "I went to the zoo."), ("lion", "I saw a lion."), ("monkey", "The monkey ate a banana.")],
    "5.5": [("win", "I won the race."), ("eight", "I ate eight apples."), ("heart", "This is for you.")],
    "5.6": [("ten", "Two, four, six, eight, ten."), ("hands", "Who can count to ten?"), ("antelope", "Antelope is clever.")],
    "6.1": [("bee", "The bee is on the flower."), ("worm", "The worm is under the leaf."), ("spider", "There's a bug on me!")],
    "6.2": [("cricket", "A cricket is an insect."), ("six", "An insect has six legs."), ("house", "It needs a safe home.")],
    "6.3": [("web", "Spiders make webs."), ("ant", "Ants are very strong."), ("spider", "Spiders have eight legs.")],
    "6.4": [("honey", "What do bees make?"), ("hive", "Where do bees live?"), ("butterfly", "Yes, they do.")],
    "6.5": [("bee", "A bee is in the tree."), ("knees", "Touch your knees."), ("cup", "I drink tea.")],
    "6.6": [("windy", "The wind is stronger than the leaf."), ("mouse", "The cat chases the mouse."), ("ant", "Little Ant is brave.")],
    "7.1": [("water", "We are watering the plants."), ("bin", "Put the rubbish in the bin."), ("planet", "Let's care for our planet!")],
    "7.2": [("sun", "Plants need water and sun."), ("seed", "A seed grows into a plant."), ("plant", "The roots drink water.")],
    "7.3": [("apple", "Trees give us fruit."), ("paper", "Paper comes from trees."), ("recycle", "We can recycle paper.")],
    "7.4": [("mango", "I want this mango."), ("pear", "These pears are green."), ("watermelon", "Look at that watermelon!")],
    "7.5": [("boat", "The boat is slow."), ("snow", "I see snow!"), ("go", "Let's go!")],
    "7.6": [("tree", "She planted trees."), ("seed", "Little things can make a big difference."), ("plant", "We can plant trees too.")],
    "8.1": [("nest", "A bird lives in a nest."), ("hive", "A bee lives in a hive."), ("ladder", "Climb up the ladder.")],
    "8.2": [("bed", "I make my bed."), ("table", "I set the table."), ("kitchen", "The sink is in the kitchen.")],
    "8.3": [("cave", "Some people live in caves."), ("hot", "Mud homes stay cool."), ("building", "A skyscraper is very tall.")],
    "8.4": [("slide", "Will it slide?"), ("ball", "Yes, it will."), ("ball", "No, it won't.")],
    "8.5": [("moon", "Look at the moon!"), ("boots", "I have new blue boots."), ("book", "I read a book.")],
    "8.6": [("rabbit", "Rabbits dig holes."), ("hive", "Bees make hives."), ("nest", "Birds build nests in trees.")],
    "9.1": [("train", "I like trains."), ("train", "I do too!"), ("trafficlight", "Wait for the green light.")],
    "9.2": [("octopus", "The octopus is clever."), ("penguin", "The penguins are cute."), ("hat", "I want that hat.")],
    "9.3": [("map", "Go straight ahead."), ("trafficlight", "Turn right."), ("museum", "Where is the museum?")],
    "9.4": [("zoo", "Yesterday, we went to the zoo."), ("skateboard", "Today, we are skateboarding."), ("puppet", "Tomorrow, we will see a show.")],
    "9.5": [("night", "Day and night."), ("stop", "Stop and go."), ("turtle", "The turtle walks slowly.")],
    "9.6": [("countryside", "I prefer the countryside."), ("star", "There are a lot of stars."), ("house", "Home is the best place.")],
    "3.7": [("map", "There is a map on the wall."), ("treasure", "Where is the treasure?"), ("penguin", "Penguins can swim.")],
    "6.7": [("moon", "Where were you last night?"), ("moon", "I was at home."), ("spider", "A spider has eight legs.")],
    "9.7": [("pear", "These pears are green."), ("slide", "Will it slide? Yes, it will."), ("museum", "I went to the museum.")],
}
# words said with no 'a' or 'the' in the video
BARE = {"hello", "goodbye", "sing", "read", "paint", "write", "music", "ice cream", "sunglasses", "boots", "gloves", "fire", "next to", "between", "opposite", "behind", "in front of", "under", "grandpa", "world", "wave", "hop", "nod", "clap", "toes", "run", "dance", "ride a bike", "milk", "fly", "swim", "climb", "kick", "balance", "win", "cheer", "jump", "happy", "sad", "clever", "fast", "race", "Earth", "dark", "bright", "hands", "travel", "walk", "float", "sunglasses", "one", "two", "three", "four", "five", "eight", "ten", "count", "steps", "tall", "short", "won", "ate", "brave", "zoo", "day", "six", "eight", "wings", "grass", "home", "strong", "honey", "feet", "ears", "taste", "knees", "tea", "windy", "water", "recycle", "paper", "roots", "fruit", "nuts", "wood", "snow", "toes", "women", "hot", "cold", "cook", "today", "tomorrow", "stop", "go", "countryside"}
