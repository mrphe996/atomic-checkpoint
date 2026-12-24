# -*- coding: utf-8 -*-
"""Camday ESL Stage 6 (ages 10-11), rebuilt unit by unit to follow the school course (9 units, 6 lessons each).
Every text, listening script, question and model answer is a Camday original. The story: Noor and Leo cross the Future City
looking for Professor Quill's treasure; each lesson's task earns the next clue. Written by the Camday teaching team."""
from ekit import parse
REBUILT = True

UNITS = [
("My World", "Listening, reading and writing", "Feelings that connect us, finding places on a map, people we admire, first-time experiences and a story about a name.", parse("""
L 1.1 | What connects us? | Talk about feelings and say what causes them; use the present perfect for recent events.
W nervous | worried about something that is going to happen | 😬
W awesome | extremely good | 🤩
W pollution | dirty air, water or land that harms living things | 🏭
W harm | to hurt or damage | 🤕
W starve | to suffer or die because there is no food | 🍽️
W mean | unkind to other people | 😠
W scratch | to cut the skin a little with something sharp, like claws | 🐱
W bully | a person who hurts or frightens someone again and again | 🚫
G Present perfect for recent events | Use have / has + past participle when something happened recently and the time is not important. Use just for a moment ago, yet in questions and negatives, and ever to ask about experiences. | I have drawn a robot. / Have you finished yet? / She has just seen a drone.
g Have you ___ your clue card yet? | finished | finish, finishing | have + past participle: finished.
g Leo has ___ drawn a city bus. | just | yet, ever | just = a moment ago.
g Have you ___ been scared of a robot? | ever | yet, just | ever asks about any time in your life.
g Noor ___ written the word 'storm'. | has | have, is | she + has.
g We haven't found the second gem ___. | yet | just, ever | yet goes at the end of a negative sentence.
g Why ___ you drawn a kitten? | have | has, did | you + have.
g I've ___ my card into six parts. | divided | divide, dividing | have + past participle: divided.
g The guide has ___ us an example. | shown | show, showed | have + past participle: shown.
g They ___ played this game before. | have never | has never, never has | they + have never + past participle.
A The clue cards | Noor and Leo are at the gate of the Future City. They look at four picture cards and say how each one makes them feel.
a Leo: Card one is a street dog. Dogs make me feel nervous. A dog chased me last year.
a Noor: Really? I feel happy when I see a dog. But card two makes me angry. It shows a river full of plastic.
a Leo: Me too. Pollution harms the fish. I get angry when people throw rubbish in the water.
a Noor: Look at card three. It's a rollercoaster! I get excited when I go fast.
a Leo: Not me. Rollercoasters make me feel scared. I have never been on one.
a Noor: And card four is a telescope. I'm interested in the stars. I've just read a book about planets.
a Leo: So we both get angry about pollution. That is our connection!
l How does the dog card make Leo feel? | nervous | happy, excited | Leo says dogs make him feel nervous.
l Which card makes both children angry? | the river full of plastic | the telescope, the rollercoaster | Noor is angry about card two and Leo says 'Me too'.
l Why does Leo feel scared of card three? | He has never been on a rollercoaster. | A rollercoaster chased him., He fell off one last year. | Leo says he has never been on one.
l What has Noor just done? | read a book about planets | bought a telescope, been on a rollercoaster | She says: I've just read a book about planets.
l What is the children's connection? | They both get angry about pollution. | They both love dogs., They are both scared of the stars. | Leo says it at the end.
T The Connections game | instructions
> Welcome to the Future City, explorers! Before the gate opens, you must play the Connections game.
> First, take a card and divide it into six parts. In each part, draw a picture or write a word for one feeling: happy, excited, nervous, angry, interested and scared.
> Next, swap cards with your partner. Ask questions about the drawings. Why have you drawn a storm? Why have you written 'bully'?
> Listen to the answers. When you both feel the same way about something, you have found a connection.
> The gate has just opened for the last team because they found three connections. How many can you find?
q What must explorers do before the gate opens? | play the Connections game | draw a map of the city, find six gems | you must play the Connections game
q How many parts does each card have? | six | three, four | divide it into six parts
q What do the players ask about? | their partner's drawings and words | the weather, the gate | Ask questions about the drawings.
q When have two players found a connection? | when they feel the same way about something | when they draw the same animal, when they finish first | When you both feel the same way about something
q Why did the gate open for the last team? | They found three connections. | They drew the best pictures., They asked the guide. | because they found three connections
q What is the purpose of the game? | to find out what the players have in common | to learn to draw, to win a prize | The game is about finding connections between people.
t Players write or draw six feelings. | T | One feeling in each of the six parts.
t Players keep their own card and do not show it. | F | They swap cards with a partner.
t 'Why have you drawn a storm?' is a question in the present perfect. | T | have + you + past participle.
t The game shows how people are connected. | T | It finds feelings that players share.
o Why have you drawn a storm?
o Pollution makes me feel angry.
o I get excited when I go fast.
o We have just found a connection.
s nervous | nervus, nervious
s awesome | awsome, awesume
s pollution | polution, pollusion
s excited | exited, excitted
s scratch | scrach, skratch
P Write for the gate guide: choose three feelings and say what makes you feel each one and why. Use 'makes me feel' or 'I get ... when', and one sentence with have/has + past participle. | the guide at the city gate | so the guide can find your connections with other explorers | 4-6 | 30
p names at least two different feelings | happy; excited; nervous; angry; interested; scared
p says what causes a feeling (makes me feel / I get ... when) | makes me feel; make me feel; I get \\w+ when; I feel \\w+ when
p gives a reason with because | because
p uses the present perfect | \\b(have|has|'ve|'s) (just |never |ever )?\\w+(ed|en|ne|wn|ought|ad|ut)\\b
M Thunderstorms make me feel nervous because the noise is so loud. I get excited when my team scores a goal. Rubbish on the beach makes me feel angry because it harms sea animals. I have just joined a clean-up club, so now I feel proud too.
x I am happy. I like dogs. I like football. It is fun. | 1 | Names feelings, but does not say what causes them or give a reason.

L 1.2 | Where in the world am I? | Read how places are found on a world map and use prepositions before nouns.
W equator | the imaginary line around the middle of the Earth | 🌍
W latitude | lines on a map that run from east to west | ↔️
W longitude | lines on a map that run from the North Pole to the South Pole | ↕️
W degree | a unit for measuring position on a map | 📐
W coordinate | a code of two numbers that shows an exact position | 📍
W parallel | always the same distance apart | 🟰
W pole | the most northern or the most southern point of the Earth | 🧊
W continent | one of the very large areas of land on Earth, such as Asia | 🗺️
G Prepositions before nouns | Use at for exact places, on for surfaces, lines, islands and transport, in for cities, countries and continents, and from for where something starts. | The tower is at 12 Sky Street. / We travelled on the sky train. / Hanoi is in Asia. / The line runs from north to south.
g The control room is ___ the top of the tower. | at | in, from | at + an exact point.
g Nairobi is ___ Kenya. | in | on, at | in + a country.
g The city lies ___ the equator. | on | in, at | on + a line.
g Lines of longitude run ___ the North Pole to the South Pole. | from | at, on | from ... to ...
g We arrived ___ the sky train. | on | in, at | on + public transport.
g Kenya is ___ Africa. | in | on, from | in + a continent.
g Meet me ___ the map station. | at | from, on | at + a specific place.
g The treasure is hidden ___ an island. | on | in, at | on + an island.
g The explorers come ___ many countries. | from | at, on | from + origin.
T The map room | information text
> The second zone of the Future City is the Map Room. A huge globe turns slowly in the middle of the hall. How do explorers find one small place on such a large planet?
> Map makers cover the globe with imaginary lines. The equator circles the middle of the Earth at zero degrees. Other lines of latitude run from east to west, parallel to the equator. They are numbered up to 90 degrees north and 90 degrees south.
> Lines of longitude are different. They run from the North Pole to the South Pole, so they meet at the poles. They are numbered up to 180 degrees east and 180 degrees west.
> Where a line of latitude crosses a line of longitude, we can write a coordinate. Latitude always comes first. Nairobi, in Kenya, is at about 1 degree south and 37 degrees east. Hanoi, in Vietnam, is at about 21 degrees north and 106 degrees east.
> On the wall, Noor finds Professor Quill's note: 'My next clue waits in a capital city in South America, on the equator.' Leo checks the globe. Quito, in Ecuador, lies at about 0 degrees and 78 degrees west. They have found the place!
q What is in the middle of the Map Room? | a huge globe | a treasure chest, a sky train | A huge globe turns slowly in the middle of the hall.
q Which line is at zero degrees latitude? | the equator | the North Pole, a line of longitude | The equator circles the middle of the Earth at zero degrees.
q Which way do lines of latitude run? | from east to west | from pole to pole, from top to bottom | Other lines of latitude run from east to west
q Where do the lines of longitude meet? | at the poles | at the equator, in Asia | they meet at the poles
q Which number comes first in a coordinate? | the latitude | the longitude, the bigger number | Latitude always comes first.
q Which city did Professor Quill's note describe? | Quito | Nairobi, Hanoi | a capital city in South America, on the equator
q Which city is furthest north? | Hanoi | Nairobi, Quito | Hanoi is at 21 degrees north; the others are at or near the equator.
t Lines of latitude are parallel to the equator. | T | They never meet.
t You can see the equator when you stand on it. | F | The lines are imaginary.
t Nairobi is south of the equator. | T | It is at about 1 degree south.
t Lines of longitude are numbered up to 90 degrees. | F | Up to 180 degrees east and west.
o Lines of latitude run from east to west.
o Quito lies on the equator.
o Hanoi is in Asia.
o A coordinate shows an exact position.
s equator | equater, ecuator
s latitude | lattitude, latitood
s longitude | longditude, longitood
s coordinate | cordinate, coordinat
s parallel | paralel, parralel

L 1.3 | Inspiring people | Follow a three-part presentation about an admired person and notice how it is organised.
W admire | to think very well of someone | 🌟
W activist | a person who takes action to support what they believe | ✊
W campaign | to organise activities to change something | 📣
W protest | to say strongly that you disagree | 🪧
W ban | to refuse to allow something | ⛔
W media | newspapers, TV, radio and the internet | 📰
W audience | the people who listen to a talk | 👥
W decision | a choice that you make after thinking | ✅
G Sequencing phrases in a presentation | Tell your audience where you are in your talk: start with Today, I'm going to talk about, move on with By this time and Since then, and finish with To sum up. | Today, I'm going to talk about a hero. / Since then, she has planted many trees. / To sum up, I admire her courage.
g Today, I'm ___ to talk about a brave scientist. | going | go, went | I'm going to + verb.
g ___ sum up, she changed her country. | To | For, At | To sum up = at the end.
g By this ___, she was famous in Kenya. | time | then, when | By this time.
g ___ then, the group has planted millions of trees. | Since | From, For | Since then + present perfect.
g As I ___ in my introduction, she loved nature. | said | say, saying | As I said (past).
g First, I want you to ___ who it is. | guess | guessing, guessed | want you to + verb.
g She has ___ many prizes for her work. | won | win, wins | has + past participle.
g The government tried to ___ the meetings. | ban | banned, banning | tried to + verb.
g I ___ her because she never gave up. | admire | admires, admiring | I + admire.
A Leo's presentation | In the Hall of Voices, Leo gives a talk to the other explorers. It has three parts.
a Leo: Good morning, explorers. Today, I'm going to talk about a person I admire. But first, can you guess who it is? Here is a clue. This woman helped to plant more than thirty million trees.
a Leo: Her name is Wangari Maathai. She was born in Kenya in 1940. As a child, she loved the green forests near her village. When she grew up, she saw that people were cutting the forests down.
a Leo: In 1977 she started a group called the Green Belt Movement. It paid women in villages to plant trees. Some powerful people did not like her protests, but she did not stop.
a Leo: By this time, the media all over the world were telling her story. In 2004 she won the Nobel Peace Prize.
a Leo: To sum up, I chose Wangari Maathai because she shows that one person with a small idea can change a whole country. Thank you for listening.
l How does Leo get the attention of his audience at the start? | He asks them to guess the person. | He sings a song., He shows a film. | He says: can you guess who it is?
l What did Wangari Maathai love as a child? | the forests near her village | the city streets, the sea | She loved the green forests near her village.
l What did the Green Belt Movement pay women to do? | plant trees | cut down forests, write for newspapers | It paid women in villages to plant trees.
l What happened in 2004? | She won the Nobel Peace Prize. | She was born., She started her group. | In 2004 she won the Nobel Peace Prize.
l Why does Leo admire her? | One person with a small idea changed a country. | She was very rich., She was a famous singer. | He explains this after 'To sum up'.
l Which part of the talk tells us about her early life? | the second part | the first part, the last part | After the guessing clue, Leo talks about her childhood.
T How to build a talk | advice
> In the Hall of Voices, every explorer must give a short talk. The best talks have three clear parts.
> In the first part, tell your audience the purpose of your talk and catch their attention. You can ask a question, give a surprising fact or show a picture.
> In the second part, give the background: the person's early life, their work and why they are famous. Put the events in order and use phrases like 'By this time' and 'Since then'.
> In the last part, explain why you chose this person. Then sum up your talk in one sentence and thank your audience.
> Before you speak, practice with a partner. Speak slowly, look up from your notes, and remember the ending of words like education and decision: we say 'shun' and 'zhun'.
q How many parts do the best talks have? | three | two, five | The best talks have three clear parts.
q What should you do in the first part? | give the purpose and catch attention | thank the audience, explain your choice | tell your audience the purpose of your talk and catch their attention
q Which is a good way to catch attention? | give a surprising fact | read very fast, look at your notes | ask a question, give a surprising fact or show a picture
q Where does the person's early life belong? | in the second part | in the first part, in the last part | In the second part, give the background
q What do you do at the very end? | sum up and thank the audience | ask a question, show a picture | sum up your talk in one sentence and thank your audience
q What should you do before you speak? | practice with a partner | write a longer talk, learn it in one minute | Before you speak, practice with a partner.
t 'To sum up' belongs at the beginning of a talk. | F | It belongs at the end.
t A question can catch the attention of an audience. | T | It is one of three ways in the text.
t The ending of 'education' sounds like 'shun'. | T | -tion is said 'shun'.
t You should read every word from your notes. | F | Look up from your notes.
o Today, I'm going to talk about my hero.
o Since then, she has won many prizes.
o To sum up, I admire her courage.
o Can you guess who it is?
s admire | admier, addmire
s campaign | campain, campagne
s audience | audiance, awdience
s decision | desision, decission
s education | educasion, edducation
P Plan a short talk about a person you admire. Write it in three parts: catch attention and name the person; say what they did; say why you admire them. Use at least two sequencing phrases. | the explorers in the Hall of Voices | to make them want to listen and to explain your choice | 5-8 | 45
p opens by catching attention or giving the purpose | Today, I.?m going to talk; I am going to talk; Did you know; Can you guess; Have you ever
p says what the person did | \\b(was|were|started|helped|won|made|invented|wrote|built|saved|worked|played|taught)\\b
p uses a sequencing phrase in the middle | By this time; Since then; After that; Later; As I said; Then
p explains why the writer admires the person | because
p sums up at the end | To sum up; In conclusion; That is why
M Did you know that one teacher can change a whole village? Today, I'm going to talk about my grandmother. She was born in a small village and started its first reading club. Since then, more than a hundred children have learned to read there. By this time, everyone in the village knew her name. To sum up, I admire her because she never stopped helping other people.
x I like my dad. He is nice. He helps me. He is my hero. | 1 | Says who, but there is no opening, no order and no reason.

L 1.4 | A first time for everything | Describe a first-time experience and your feelings, using verb patterns and noun and adjective pairs.
W amazement | a feeling of great surprise | 😲
W terror | very great fear | 😱
W pride | the good feeling when you have done something well | 🏅
W bravery | the quality of doing something that frightens you | 🦁
W satisfaction | the happy feeling when you have achieved something | 😌
W excitement | the feeling of being very happy and full of energy | 🎉
W terrifying | making you feel very afraid | 🎢
W achieve | to succeed in doing something difficult | 🎯
G Verb patterns | Some verbs need an object and then a second part. give / show / tell + person + thing. ask / teach / tell / want + person + to + verb. | The guide gave me a helmet. / My aunt taught me to ride a bike. / Leo asked me to go first.
g My dad taught me ___ swim. | to | for, at | teach + person + to + verb.
g The pilot gave ___ a funny smile. | me | to me, my | give + person + thing.
g Noor asked Leo ___ with her. | to come | come, coming | ask + person + to + verb.
g The guide showed ___ the control room. | us | to us, our | show + person + thing.
g She told me ___ my eyes. | to close | close, closing | tell + person + to + verb.
g I felt a sense of ___ when I finished. | pride | proud, proudly | a sense of + noun.
g The ride was ___ and exciting at the same time. | terrifying | terror, terrify | was + adjective.
g I looked at the city in ___. | amazement | amazing, amazed | in + noun.
g I have never ___ afraid of heights again. | been | be, was | have never + past participle.
T Three first times | descriptions
> Kofi, 11. Last month I flew in a sky pod for the first time. My cousin asked me to sit next to the window. I was terrified, but I decided to be brave. The pod climbed higher and higher, and then I saw the whole city below us. I looked at it in amazement. Since then, I have never been afraid of heights.
> Mai, 10. I remember the first time I spoke on stage. My teacher gave me the microphone and told me to breathe slowly. My hands were shaking, but everyone listened. When I finished, I felt a sense of pride. It doesn't seem so difficult now.
> Samir, 12. My grandfather taught me to cook rice when I was eight. The first pot was terrible! He showed me the right amount of water and I tried again. The second pot was perfect. I felt great satisfaction because I had achieved something by myself.
q What did Kofi do for the first time? | flew in a sky pod | spoke on stage, cooked rice | I flew in a sky pod for the first time.
q Who asked Kofi to sit next to the window? | his cousin | his teacher, his grandfather | My cousin asked me to sit next to the window.
q How did Mai feel when she finished? | proud | terrified, bored | I felt a sense of pride.
q What did Mai's teacher tell her to do? | breathe slowly | speak loudly, close her eyes | told me to breathe slowly
q What went wrong for Samir at first? | The first pot of rice was terrible. | He burned his hand., He forgot the rice. | The first pot was terrible!
q Why did Samir feel satisfaction? | He had achieved something by himself. | His grandfather cooked for him., He won a prize. | because I had achieved something by myself
q Which child is no longer afraid of something? | Kofi | Mai, Samir | Since then, I have never been afraid of heights.
t Kofi enjoyed the view from the pod. | T | He looked at it in amazement.
t Mai's hands were steady on stage. | F | Her hands were shaking.
t 'My grandfather taught me to cook' uses verb + person + to + verb. | T | taught + me + to cook.
t All three children felt only fear. | F | They also felt amazement, pride and satisfaction.
o My cousin asked me to sit next to the window.
o I looked at the city in amazement.
o My grandfather taught me to cook rice.
o I felt a sense of pride.
s amazement | amazment, amasement
s terrifying | terifying, terrifing
s satisfaction | satisfacsion, sattisfaction
s achieve | acheive, achive
s bravery | braivery, bravry
P Write a description of something you did for the first time. Say what you did, why it was special and how it made you feel. Use the past simple, one sentence with have/has never or have/has + past participle, and feeling words such as pride, terrifying or amazement. | Professor Quill's memory wall in the Future City | to share a real first-time experience with other explorers | 5-8 | 45
p says what the writer did for the first time | first time; first learned; first saw; first went; first tried
p uses the past simple to tell what happened | \\b(was|were|went|saw|felt|asked|gave|told|taught|decided|tried|learned|climbed|looked)\\b
p describes a feeling with a noun or adjective | pride; proud; terrif; amaz; excite; brave; scared; nervous; satisf; happy
p says why it was special or gives a reason | because; special; so that; that is why
p uses the present perfect | \\b(have|has|'ve|'s) (just |never |ever |only )?\\w+(ed|en|ne|wn|ought|ad|ut)\\b
M Last year I went on a night train for the first time. My uncle asked me to choose the top bed, and I climbed up nervously. It was special because I had never slept on a train before. I looked out of the window in amazement at the lights of the villages. In the morning I felt a sense of pride. Since then, I have travelled by train three times.
x I went to the zoo. It was good. I saw animals. I was happy. | 2 | Past simple and a feeling, but nothing about a first time, no reason and no present perfect.

L 1.5 | A boy called River | Read a story about an unusual name, answer inference questions and work out new words from context.
W inherit | to get a feature from your parents, like eye colour | 🧬
W unusual | not common; different from most | 🦄
W sketch | a quick, simple drawing | ✏️
W swoop | to fly down very fast | 🦅
W intense | very strong | 🔥
W tease | to laugh at someone and make jokes about them | 😏
W unique | the only one of its kind | 💎
W stand out | to be easy to notice because you are different | 🌟
G Clues for inference | An inference question is not answered in the words of the story. Use a clue from the text and what you know to decide. Words like must, probably and I think show an inference. | He looks at the floor, so he is probably shy. / She must be proud because she is smiling.
g He hides his name badge, so he ___ feels embarrassed. | probably | never, yet | probably shows a likely conclusion.
g She keeps drawing rivers. She ___ love water. | must | can't, mustn't | must = I am sure from the clues.
g His eyes are red. I ___ he has been crying. | think | thinks, thinking | I think + clause.
g The clue is in the text, ___ the answer is not written there. | but | so, because | Contrast: but.
g Use a clue and your own ___ to decide. | experience | experiences of, experienced | your own experience.
g The door is locked, so nobody ___ be at home. | can | must, has | so nobody can be at home.
g 'Stand out' ___ 'be easy to notice'. | means | mean, meaning | third person: means.
g He walked away slowly. He was ___ sad. | clearly | clear, clearest | adverb before the adjective.
g Why do you ___ she chose that name? | think | thinks, thought of | do you think.
T A boy called River | story
> If you ever have a baby, give it an ordinary name. Give it a name that fits on a football shirt. Do not call it River.
> My parents did. Eleven years ago they stood on a bridge in the rain, looked down at the brown water, and decided. I have asked them why about a hundred times. Dad only smiles and says, 'You will see.'
> It could be worse, I suppose. I have inherited Dad's long legs, so at least I am fast. But every September a new teacher reads the register, stops, and looks up. 'River? Is that right?' Then somebody at the back makes a noise like a tap.
> So I draw. In every lesson my pencil makes rivers in the corners of my books: thin ones, wide ones, rivers that swoop round the page numbers. My friend Tomas says my maths book looks like a map of a very wet country. He says it is a bit intense.
> Last week our class visited the Water Tower in the old part of the city. The guide showed us a sketch from long ago. 'Before the city had pipes,' she said, 'one small river kept everybody here alive. Without it, there would be no city at all.'
> Tomas looked at me. Nobody made the tap noise. On the way home I wrote my name on the window of the bus, slowly, in big letters. For the first time, I did not rub it out.
q Where did River's parents choose his name? | on a bridge in the rain | at the Water Tower, in a classroom | they stood on a bridge in the rain
q What has River inherited from his dad? | long legs | his name, a pencil | I have inherited Dad's long legs
q What happens every September? | A new teacher stops at his name. | He changes school., His dad explains the name. | a new teacher reads the register, stops, and looks up
q What does River draw in his books? | rivers | bridges, football shirts | my pencil makes rivers in the corners of my books
q What did the guide say about the small river? | It kept everybody in the city alive. | It flooded the city., It was full of fish. | one small river kept everybody here alive
q How does River probably feel at the end? | proud of his name | angry with Tomas, bored of drawing | He writes his name in big letters and does not rub it out.
q Why does somebody make a noise like a tap? | to tease River about his name | to ask for water, to stop the teacher | A tap makes the sound of running water, like a river.
t River has always liked his name. | F | He tells readers not to call a baby River.
t River's dad has explained the name clearly. | F | He only smiles and says 'You will see.'
t The story never says River feels proud, but the ending shows it. | T | This is an inference from his actions.
t Tomas thinks River's drawings are a bit intense. | T | He says so about the maths book.
o I have inherited Dad's long legs.
o One small river kept everybody alive.
o He must be proud of his name.
o Nobody made the tap noise.
s inherit | inherrit, inharit
s unusual | unusal, unusuall
s unique | uneek, unicue
s intense | intence, intens
s sketch | scetch, sketsh

L 1.6 | Our names | Write a paragraph about a name and present information in a clear order.
W meaning | what a word or name tells us | 💬
W research | to find out facts about a subject | 🔎
W popular | liked or chosen by many people | 📈
W reflection | the image you see in water or a mirror | 🪞
W heading | the title at the top of a piece of writing | 🔠
W generation | all the people in a family who are about the same age | 👪
W nickname | a short or funny name that friends use | 🙂
W origin | the place where something began | 🌱
G Giving information in order | Start with a topic sentence, add facts with also and too, give a reason with because, and finish with your own opinion. | My name is Linh. It means spirit. / It is also my grandmother's name. / I like it because it is short.
g My name ___ 'bright star'. | means | mean, meaning | third person: means.
g It is ___ the name of a famous river. | also | too, because | also goes before the main noun phrase.
g My parents chose it ___ they loved the sound. | because | also, but | because + reason.
g My brother has an unusual name ___. | too | also, because | too goes at the end.
g The name comes ___ an old language. | from | at, on | come from + origin.
g I have ___ researched the history of my name. | just | yet, ever | just = a moment ago.
g It was the most popular name ___ my country last year. | in | on, at | in + a country.
g My friends ___ me Bo. | call | calls, calling | plural subject: call.
g In my ___, it is a strong name. | opinion | opinions, think | In my opinion.
T The name wall | poster text
> At the end of the first district, the explorers find a wall covered with posters. Each poster has a large heading, a paragraph and a picture.
> ANH. My name means 'bright light'. It comes from Vietnam. My parents chose it because I was born early in the morning, when the sun was rising. It is also my grandfather's middle name. My friends call me Sunny. I like my name because it is short and easy to say.
> ZURI. My name means 'beautiful' in Swahili, a language from East Africa. It was my mother's idea. I have just researched it, and I found out that it has become more popular every year. In my opinion, it is a happy name.
> Under the posters is a message from Professor Quill: 'A name is the first story anyone tells about you. Add your own poster, and the next gate will open.'
q What does each poster have? | a heading, a paragraph and a picture | a map and a clue, only a name | Each poster has a large heading, a paragraph and a picture.
q What does the name Anh mean? | bright light | beautiful, sunny | My name means 'bright light'.
q Why did Anh's parents choose the name? | Anh was born when the sun was rising. | It was a popular name., A friend chose it. | I was born early in the morning, when the sun was rising
q Which language does Zuri come from? | Swahili | Vietnamese, English | 'beautiful' in Swahili
q What has Zuri just done? | researched her name | made a poster for Anh, opened the gate | I have just researched it
q What must the explorers do to open the next gate? | add their own poster | find Professor Quill, change their names | Add your own poster, and the next gate will open.
q What is Anh's nickname? | Sunny | Zuri, Light | My friends call me Sunny.
t Both children say what their name means. | T | 'bright light' and 'beautiful'.
t Zuri's father chose her name. | F | It was her mother's idea.
t Each paragraph ends with the writer's opinion. | T | 'I like my name because...' and 'In my opinion...'.
t Professor Quill says a name is a kind of story. | T | A name is the first story anyone tells about you.
o My name means bright light.
o My parents chose it because I was born at sunrise.
o In my opinion, it is a happy name.
o It is also my grandfather's name.
s meaning | meening, meanning
s research | reserch, reasearch
s popular | populer, popullar
s nickname | nikname, nickneme
s opinion | opinnion, oppinion
P Write a paragraph for the name wall. Say what your name means or where it comes from, why your family chose it, and what you think about it. Start with a topic sentence and use also or too, and because. | explorers who read the name wall | to tell the story of your name on a poster | 4-7 | 35
p starts by giving the name | My name is; My name means; I am called; My name comes
p gives the meaning or origin | means; comes from; from
p says who chose it or why | because; chose; idea; named
p adds a fact with also or too | \\balso\\b; \\btoo\\b
p ends with an opinion | I like; I love; In my opinion; I think; I am proud
M My name is Minh. It means 'bright' and it comes from Vietnam. My grandmother chose it because she wanted me to enjoy learning. It is also the name of my favourite uncle. In my opinion, it is a good name because it is short and strong.
x My name is Tom. I like it. It is nice. | 1 | Gives the name and an opinion, but no meaning, reason or extra fact.
""")),
("Sport", "Listening, reading and writing", "Sports and equipment, food for energy, warm-up instructions, a sports star's biography and a story about a match.", parse("""
L 2.1 | What can we get from sport? | Name sports and their equipment and understand why people enjoy a sport.
W racquet | a bat with strings, used in tennis and badminton | 🎾
W goggles | glasses that keep water out of your eyes | 🥽
W shin pads | hard covers that protect the front of your legs | 🦵
W goalposts | the two posts that make a goal | 🥅
W pitch | a field where football or hockey is played | 🏟️
W court | a flat area marked with lines for tennis or basketball | 🏀
W trunks | shorts for swimming | 🩳
W shuttlecock | the light object you hit in badminton | 🏸
G Giving reasons | Say why you like a sport with because, so and as long as. Use you can / you need to explain what the sport is like. | I love it because you can play anywhere. / You need goggles, so your eyes don't hurt. / You can play as long as there is space.
g I love hockey ___ you work as a team. | because | so, unless | because + reason.
g You don't need a proper pitch ___ there is enough space. | as long as | because, unless | as long as = on condition that.
g I wear goggles ___ the water doesn't hurt my eyes. | so | because of, as long as | so + result.
g You ___ to take your own racquet. | need | needs, needing | you + need to.
g In badminton you hit a ___. | shuttlecock | goalpost, shin pad | badminton uses a shuttlecock.
g Swimmers wear ___ and goggles. | trunks | racquets, shin pads | trunks are for swimming.
g Hockey players wear ___ to protect their legs. | shin pads | goggles, trunks | shin pads protect the legs.
g We play basketball on a ___. | court | pitch, pool | a court has lines for basketball.
g You ___ play it anywhere, even in the park. | can | must, need | can = it is possible.
A Voices of the Sports Dome | The Sports Dome is the next zone of the Future City. Four young athletes tell Noor and Leo why they love their sport. Listen and match each speaker to a sport.
a Ravi: My sport is great because you can play it almost anywhere. On a beach, in a park, in the street. You just need a ball and two jackets for goalposts.
a Hana: Last month a stick hit my leg during a match. My shin pads were old, so it really hurt. But I still love my sport, because the team works together and we help each other.
a Tomas: I feel full of energy after training, because you use every muscle in your body. You don't need much equipment, only trunks and goggles to protect your eyes.
a Leila: I can play with one friend or in a group of four. There is a court at the sports centre. We take our own racquets, and the centre lends us the shuttlecocks.
l Which sport does Ravi play? | football | tennis, swimming | a ball and jackets for goalposts
l Why did Hana's leg hurt? | Her shin pads were old. | She fell in the pool., She lost her racquet. | My shin pads were old, so it really hurt.
l What does Hana love about her sport? | working together as a team | winning every match, playing alone | the team works together
l Which sport does Tomas do? | swimming | hockey, badminton | trunks and goggles
l How does Tomas feel after training? | full of energy | tired and hungry, bored | I feel full of energy after training
l What does the sports centre lend Leila? | shuttlecocks | racquets, goggles | the centre lends us the shuttlecocks
T The Sports Dome survey | report
> The Sports Dome keeps a record of every visitor. Last week, forty explorers answered one question: what do you get from sport?
> Eighteen said they liked being part of a team. Ten liked meeting new friends. Seven said sport made them feel healthy, and five enjoyed playing in a competition.
> Noor read the results aloud. 'So most people play for their team, not to win,' she said.
> Leo pointed at a door with a picture of a racquet on it. 'Professor Quill's clue says: find the sport you can play with one friend or four. That must be badminton!'
q How many explorers answered the survey? | forty | eighteen, ten | forty explorers answered
q What was the most popular reason? | being part of a team | meeting new friends, winning a competition | Eighteen said they liked being part of a team.
q How many people liked playing in a competition? | five | seven, ten | five enjoyed playing in a competition
q What does Noor learn from the results? | Most people play for their team, not to win. | Most people want to win., Nobody likes sport. | So most people play for their team
q Which sport does Leo think the clue describes? | badminton | football, swimming | That must be badminton!
t More people liked meeting new friends than feeling healthy. | T | Ten against seven.
t The survey asked about favourite foods. | F | It asked what people get from sport.
t Leo uses the picture on the door to find the clue. | T | The door has a picture of a racquet.
o I love it because you can play anywhere.
o You need goggles to protect your eyes.
o We take our own racquets.
o Hockey players wear shin pads.
s racquet | raquet, rackit
s goggles | gogles, goggels
s equipment | equipmant, ekwipment
s shuttlecock | shuttlecok, shutelcock
s competition | competision, compitition
P Answer the Sports Dome question for the visitors' wall: what is your favourite sport, what equipment do you need, and what do you get from it? Give at least two reasons. | visitors to the Sports Dome | to explain why your sport is worth trying | 4-6 | 35
p names a sport | football; tennis; badminton; swimming; hockey; basketball; judo; gymnastics; volleyball; running; athletics; cycling; table tennis; karate
p names equipment for the sport | ball; racquet; goggles; shin pads; trunks; shuttlecock; stick; net; helmet; shoes; bike; goalposts; mat
p gives a reason with because or so | because; \\bso\\b; as long as
p says what the writer gets from the sport | team; friends; healthy; energy; fit; fun; strong; happy; confident
M My favourite sport is badminton. You need a racquet and a shuttlecock, and you can play on any flat court. I love it because I can play with one friend or with four. It makes me feel full of energy, and I have met new friends at the sports centre.

L 2.2 | Eat for strength and energy | Understand health tips and use the first conditional with if and unless.
W carbohydrate | food such as bread and rice that gives you energy | 🍞
W protein | food such as eggs and beans that builds and repairs muscles | 🥚
W muscle | the part of the body that helps you move | 💪
W nutrient | something in food that you need to live and grow | 🥦
W digest | to change food so your body can use it | 🍽️
W thirsty | needing a drink | 💧
W energy | the power to be active | ⚡
W bones | the hard parts inside your body | 🦴
G First conditional with if and unless | Use if / unless + present simple, then will / won't + verb for a real possible result. Unless means if not. | If you drink water, you won't feel thirsty. / You won't run fast unless you eat breakfast.
g If you eat brown rice, you ___ have energy for longer. | will | would, are | if + present, will + verb.
g You won't feel strong ___ you eat enough protein. | unless | if, so | unless = if not.
g If you ___ too much before a race, you'll feel sick. | eat | will eat, ate | present simple after if.
g ___ you drink plenty of water, you won't get thirsty. | If | Unless, Because | If + positive condition.
g Your muscles won't repair ___ you rest. | unless | if, so that | unless = if you don't.
g If you eat sweets now, you ___ have energy for long. | won't | don't, aren't | will not = won't.
g Milk ___ help you build strong bones. | will | is, does | will + verb.
g If she ___ fruit, she will feel better. | eats | eat, will eat | she + eats.
g You'll get tired quickly ___ you have breakfast. | unless | if, because | unless = if not.
T Energy tips from the Dome kitchen | tips
> Top athletes think about what they eat as much as how they train. The chef in the Sports Dome kitchen gives every explorer four tips.
> Tip 1: Eat healthy carbohydrates like brown rice, pasta and wholemeal bread. If you eat these foods, you will get energy slowly for many hours.
> Tip 2: Eat protein, like eggs, fish and lentils. Protein repairs your muscles after exercise. Your muscles won't get stronger unless you give them protein.
> Tip 3: Don't eat a big meal just before sport. If you do, your body will be busy trying to digest it, and you won't run as fast.
> Tip 4: Drink plenty of water before, during and after exercise. If you drink enough, you won't feel thirsty or tired.
> 'Remember,' says the chef, handing Noor the next clue, 'sugary snacks give you energy, but it will not last long.'
q What do top athletes think about? | what they eat and how they train | only how they train, what they wear | as much as how they train
q Which food is a healthy carbohydrate? | brown rice | eggs, fish | brown rice, pasta and wholemeal bread
q What does protein do? | It repairs your muscles. | It makes you thirsty., It gives fast energy. | Protein repairs your muscles after exercise.
q Why shouldn't you eat a big meal just before sport? | Your body will be busy digesting it. | You will feel thirsty., It will build your bones. | your body will be busy trying to digest it
q What happens if you drink enough water? | You won't feel thirsty or tired. | You will run slowly., Your muscles will hurt. | If you drink enough, you won't feel thirsty or tired.
q What is the problem with sugary snacks? | Their energy doesn't last long. | They have no energy., They repair muscles. | it will not last long
t Lentils contain protein. | T | eggs, fish and lentils
t The chef says to eat a big meal just before a race. | F | Tip 3 says not to.
t 'Your muscles won't get stronger unless you give them protein' means they need protein to get stronger. | T | unless = if not.
o If you drink water, you won't feel thirsty.
o Protein repairs your muscles.
o You won't run fast unless you eat well.
o Carbohydrates give you energy.
s carbohydrate | carbohidrate, carbohydrat
s protein | protien, protine
s muscle | mussle, muscel
s nutrient | nutriant, nutrent
s energy | energie, enerjy
P Make an energy tips poster for young athletes. Write four tips. Each tip must use if or unless and say what will happen. | young athletes at the Sports Dome | to help them eat and drink well for sport | 4-6 | 35
p uses if with a will / won't result | \\bif\\b.*\\b(will|won.t|'ll)\\b
p uses unless | \\bunless\\b
p names a food or drink | water; rice; bread; pasta; eggs; fish; fruit; vegetables; milk; lentils; beans; snack; breakfast
p gives a result about the body or energy | energy; strong; tired; thirsty; muscles; bones; healthy; fast; sick
M If you eat brown rice or pasta, you will have energy for a long time. You won't feel thirsty if you drink water before and after sport. Your muscles won't get stronger unless you eat eggs, fish or beans. If you eat a big meal before a race, you will feel slow.

L 2.3 | Ready to go! | Follow and give instructions for warm-up exercises with need to, should and mustn't.
W warm up | to do gentle exercises to get ready for sport | 🤸
W stretch | to make your body long and straight | 🧘
W ankle | the joint between your leg and your foot | 🦶
W shoulder | the part where your arm joins your body | 🙆
W thigh | the top part of your leg | 🦵
W hamstring | the muscle at the back of your thigh | 🏃
W rotate | to turn round in a circle | 🔄
W injury | damage to the body | 🩹
G need to, should and mustn't | need to = it is necessary. should = it is a good idea. mustn't = do not do it, it is not allowed or not safe. All three are followed by a verb without to (need takes to). | You need to warm up first. / Your back should be straight. / You mustn't go too fast.
g You ___ to warm up before every race. | need | should, mustn't | need to + verb.
g Your arms ___ be straight. | should | need, must not to | should + verb.
g You ___ run on the wet floor. | mustn't | need, should | not safe: mustn't.
g We ___ to stretch our hamstrings. | need | mustn't, should | need to.
g You ___ rotate your arms too fast, or you'll hurt your shoulders. | mustn't | need, should | mustn't = don't.
g Your feet ___ be about one metre apart. | should | need, mustn't | should = it is a good idea.
g You need ___ do about fifteen turns. | to | -, for | need to + verb.
g You mustn't ___ your knees. | lock | to lock, locking | mustn't + verb.
g We ___ drink water after the warm-up. | should | mustn't, need not to | should = good idea.
A Coach Sam's warm-up | Before the Sports Dome race, Coach Sam leads a warm-up. Listen and follow each step in your head.
a Sam: Good morning, runners! Before the race, you need to warm up, or you could get an injury. Let's start with your ankles.
a Sam: Stand on your left foot and rotate your right ankle ten times. Then change feet. You mustn't hurry, so go slowly.
a Sam: Now your thighs and hamstrings. Put your feet apart and reach down to your toes. Your back should be straight. Hold it for ten seconds.
a Sam: Last, your shoulders. Lift your arms out to the side. They should be straight. Make small circles, about fifteen turns. You mustn't rotate them too fast, or you'll hurt your shoulders.
a Sam: Great! Now you're ready to go.
l Why do the runners need to warm up? | so they don't get an injury | to win a prize, to feel hungry | or you could get an injury
l Which part of the body do they start with? | their ankles | their shoulders, their thighs | Let's start with your ankles.
l How many times do they rotate each ankle? | ten | fifteen, five | rotate your right ankle ten times
l What should their back be like? | straight | bent, round | Your back should be straight.
l How many circles do they make with their arms? | about fifteen | ten, fifty | about fifteen turns
l What mustn't they do with their arms? | rotate them too fast | lift them, make small circles | You mustn't rotate them too fast
T Rules of the Sports Dome track | rules
> Every runner on the Sports Dome track must follow these rules.
> You need to wear running shoes. You mustn't run in sandals or socks, because the track is slippery.
> You should drink water before you start. You mustn't eat a big meal in the hour before a race.
> On the track, you need to stay in your lane. You mustn't push other runners.
> When you finish, you should walk for two minutes and stretch your legs. This helps your muscles to cool down.
> At the finish line, Leo finds a card from Professor Quill: 'A good explorer warms up before every adventure. The next clue is where champions tell their stories.'
q What do runners need to wear? | running shoes | sandals, socks | You need to wear running shoes.
q Why mustn't you run in socks? | The track is slippery. | Socks are too hot., It is not fair. | because the track is slippery
q What should runners do before they start? | drink water | eat a big meal, push other runners | You should drink water before you start.
q Where must runners stay on the track? | in their lane | behind the line, at the finish | stay in your lane
q What should you do when you finish? | walk and stretch your legs | sit down quickly, run again | walk for two minutes and stretch your legs
q Where is the next clue? | where champions tell their stories | in the kitchen, on the track | where champions tell their stories
t Pushing other runners is allowed. | F | You mustn't push other runners.
t Stretching after a race helps your muscles cool down. | T | This helps your muscles to cool down.
t 'You should drink water' is a strong rule that you must never break. | F | should is advice, a good idea.
o You need to warm up first.
o Your back should be straight.
o You mustn't run in socks.
o Rotate your ankle ten times.
s ankle | ankel, ancle
s shoulder | sholder, shoulda
s thigh | thie, thygh
s injury | injurie, ingury
s stretch | strech, streatch
P Write warm-up instructions for younger explorers before a race. Give at least four steps. Use need to, should and mustn't, and name the parts of the body. | younger explorers at the Sports Dome | to help them warm up safely | 4-7 | 40
p uses need to | need to; needs to
p uses should | \\bshould\\b
p uses mustn't | mustn.t; must not
p names parts of the body | ankle; shoulder; thigh; hamstring; arm; leg; knee; back; neck; wrist; toe; foot; feet
p gives steps in order | first; then; next; after that; last; finally
M First, you need to rotate each ankle ten times. Then put your feet apart and reach down to your toes. Your back should be straight. Next, lift your arms and make small circles with your shoulders. You mustn't do it too fast. Finally, you should drink some water.

L 2.4 | Our sports stars | Read and write a biography with paragraphs, dates and the past simple and present perfect.
W biography | a true story of a person's life | 📖
W gymnast | a person who does gymnastics | 🤸
W champion | the winner of a competition | 🏆
W setback | a problem that stops you for a time | 🚧
W medal | a round metal prize | 🥇
W support | help and encouragement | 🤝
W talent | a natural ability to do something well | ✨
W career | the work someone does for a long time | 💼
G Past simple and present perfect in a biography | Use the past simple for finished events with a time (in 2010, when she was eight). Use the present perfect for her life up to now, with no time (She has won ten medals). | She started running in 2010. / She has won ten medals. / She has never given up.
g In 2015 she ___ her first race. | won | has won, wins | finished time (in 2015): past simple.
g She ___ eight world titles so far. | has won | won, wins | up to now: present perfect.
g He ___ born in Nairobi in 2003. | was | has been, is | past simple: was born.
g When she was nine, she ___ a swimming club. | joined | has joined, joins | when she was nine: past simple.
g He has never ___ up, even after injuries. | given | gave, give | has never + past participle.
g Since then, she ___ in four countries. | has competed | competed, competes | since then: present perfect.
g In 2019 he ___ his leg. | broke | has broken, breaks | in 2019: past simple.
g Her family ___ always supported her. | have | has, are | family (they) + have.
g She ___ her first medal at the age of twelve. | won | has won, wins | at the age of twelve: past simple.
T The Hall of Champions | biography
> At the Hall of Champions, every screen tells the story of an athlete. Noor stops at one about a runner called Amina Kiprop.
> Amina Kiprop is one of the fastest long-distance runners in Africa. She has won six international races and she has broken her country's record twice.
> Amina was born in a small village in Kenya in 2003. When she was seven, she ran four kilometres to school every morning. A teacher saw her talent and invited her to join the school team.
> In 2018 she won her first national race. A year later she had a serious setback: she hurt her ankle and could not run for eight months. With the support of her family and her coach, she trained again, slowly at first.
> Since then, Amina has become a champion. She has visited schools to talk to young runners. 'Running taught me one thing,' she says. 'A setback is just the start of a comeback.'
q What is the Hall of Champions? | a place where screens tell athletes' stories | a running track, a kitchen | every screen tells the story of an athlete
q Where was Amina born? | in a village in Kenya | in a big city, in Ethiopia | in a small village in Kenya in 2003
q Why did she run to school? | It was how she got to school every morning. | She was late., Her coach told her to. | she ran four kilometres to school every morning
q What happened in 2018? | She won her first national race. | She hurt her ankle., She was born. | In 2018 she won her first national race.
q What was her setback? | She hurt her ankle and could not run for eight months. | She lost a race., She moved to a new school. | she hurt her ankle
q What has Amina done since then? | She has become a champion and visited schools. | She has stopped running., She has become a teacher. | Since then, Amina has become a champion.
q What does her quote mean? | A problem can lead to success later. | Running is dangerous., Never run again after an injury. | A setback is just the start of a comeback.
t The first paragraph tells us why Amina is famous today. | T | It gives her present-day success.
t Amina won her first national race when she was seven. | F | She won it in 2018.
t Dates help the reader follow the order of events. | T | 2003, 2018, a year later.
o She was born in Kenya in 2003.
o She has won six international races.
o She has never given up.
o A teacher saw her talent.
s biography | biografy, biograpy
s champion | champian, chempion
s gymnast | gymnest, jimnast
s support | suport, supporrt
s career | carreer, carier
P Write a short biography of a sports star you know about (real or from your country). Use paragraphs: why the person is famous today, their childhood, how they worked hard, and a setback or a quote. Use dates, the past simple and the present perfect. | readers of the Hall of Champions screens | to tell an interesting true life story in order | 6-10 | 60
p says why the person is famous now | famous; one of the best; champion; most successful; has won; has become
p gives childhood or early life with a date or age | was born; when (he|she) was; in (19|20)\\d\\d; at the age of
p uses the past simple for events | \\b(won|started|joined|began|trained|moved|played|was|were|hurt|broke|became)\\b
p uses the present perfect | \\b(has|have) (never |already )?\\w+(ed|en|ne|wn|ught|ad|ut|on|ome)\\b
p mentions a setback, hard work or a quote | setback; injur; hard; trained; practis; ' 
M Son Heung-min is one of the most famous footballers in Asia. He has scored more than one hundred goals in England. He was born in South Korea in 1992. When he was a child, his father trained him every day. In 2008 he moved to Germany to play. He had difficult days, but he never stopped working hard. Since then, he has become the captain of his country's team.

L 2.5 | The big match | Read a match story, find words that show feelings and read with expression.
W fans | people who support a team | 📣
W stadium | a large place with seats for watching sport | 🏟️
W cheer | to shout to support someone | 🙌
W tackle | to try to take the ball from another player | ⚽
W striker | the player who tries to score goals | 🥅
W groan | to make a low sound when you are unhappy | 😩
W roar | a very loud noise from a crowd | 🦁
W gasp | to breathe in quickly because you are surprised | 😮
G Words that bring a scene to life | Writers use strong verbs (roar, groan, gasp), adverbs (suddenly, slowly) and short sentences to show excitement. When you read aloud, stress the important words. | The crowd roared. / Suddenly, the ball hit the post. / Silence.
g The crowd ___ when the ball went in. | roared | said, went | a strong verb: roared.
g ___, the striker turned and shot. | Suddenly | Sudden, Suddenness | an adverb: Suddenly.
g Everyone ___ as the ball hit the post. | gasped | told, made | gasp = breathe in in surprise.
g The home fans ___ when their team lost the ball. | groaned | cheered, smiled | groan = unhappy sound.
g He ran ___ towards the goal. | quickly | quick, quicker | an adverb: quickly.
g The ___ tried to tackle him. | defender | stadium, fan | a defender tackles.
g The ___ was full of noise. | stadium | striker, tackle | the place: stadium.
g We ___ for our team all match. | cheered | groaned, gasped | cheer = support.
g The ball flew ___ the net. | into | onto, at | into = inside.
T The last minute | story
> The Future City stadium was full. Thirty thousand fans had come to see the final, and Leo and Noor had the last two seats, high up under the roof.
> With one minute to go, it was still nil-nil. The home team, the City Comets, had the ball. Their striker, a tall girl called Rosa Diaz, ran down the left side of the pitch.
> A defender slid in to tackle her. The crowd gasped. But Rosa jumped over his leg, kept the ball and looked up.
> She shot. The ball curved through the air, hit the post – and dropped over the line.
> For a second there was silence. Then the stadium roared. Strangers hugged each other. Leo was shouting so loudly that he could not hear himself.
> When the fans were quiet enough to talk, Noor pointed at the big screen. Under the score was a message: 'Explorers, your next clue is at the top of the tower.'
q Where were Leo and Noor sitting? | high up under the roof | next to the pitch, on the team bench | the last two seats, high up under the roof
q What was the score with one minute to go? | nil-nil | one-nil, two-one | it was still nil-nil
q Who is Rosa Diaz? | the City Comets' striker | a defender, the coach | Their striker, a tall girl called Rosa Diaz
q Why did the crowd gasp? | A defender slid in to tackle Rosa. | Rosa fell over., The ball hit a fan. | A defender slid in to tackle her. The crowd gasped.
q How did the ball go into the goal? | It hit the post and dropped over the line. | Rosa kicked it straight in., The goalkeeper dropped it. | hit the post – and dropped over the line
q Which short sentence builds tension before the crowd roars? | For a second there was silence. | The stadium was full., She shot. | Silence before the noise makes the moment stronger.
q Where is the next clue? | at the top of the tower | under the seats, on the pitch | your next clue is at the top of the tower
t The City Comets won the match. | T | Rosa scored in the last minute.
t Leo could hear his own voice clearly. | F | he could not hear himself
t 'The crowd gasped' shows the fans were surprised. | T | gasp = breathe in suddenly in surprise.
o The crowd gasped.
o Then the stadium roared.
o The ball hit the post.
o Strangers hugged each other.
s stadium | stadiam, staydium
s striker | stryker, strikker
s tackle | tackel, takle
s cheered | cheerd, cheared
s suddenly | suddenley, sudenly

L 2.6 | Sports day report | Write a short report about a sports event, using the unit's language.
W report | a piece of writing that tells what happened | 📰
W event | something important that happens | 🗓️
W relay | a race in which team members run one after another | 🏃
W finish line | the line at the end of a race | 🏁
W score | the number of points or goals | 🔢
W result | the final score or the winner | ✅
W record | the best result ever | 📈
W team spirit | the feeling of working well together | 🤝
G Writing a report | Start with what, where and when. Then give the events in order with the past simple. End with the result and how people felt. | The Future City sports day took place on Saturday. / First, ... Then, ... / In the end, the Blue team won.
g The sports day ___ place on Saturday. | took | has taken, takes | past simple: took place.
g ___, there was a relay race. | First | Firstly of, At first of | First = the first event.
g The Blue team ___ the relay. | won | has won, wins | past simple for the event.
g ___ the end, everyone had a picnic. | In | At, On | In the end.
g The crowd ___ loudly for every runner. | cheered | groaned, gasped | supporting: cheered.
g It was ___ exciting race of the day. | the most | most, the more | superlative: the most.
g We ___ never had such a good sports day before. | have | has, had to | We + have never.
g After that, the Red team ___ a new record. | set | sets, has set | past simple: set.
g Everyone felt proud ___ their team spirit. | of | for, at | proud of.
T The Future City sports day | report
> The Future City sports day took place on Saturday at the Sports Dome. More than two hundred explorers from six teams took part.
> First, there was a swimming race. Tomas from the Green team won it easily. Then came the badminton final, which went on for almost an hour.
> After lunch, the teams ran the relay. The Red team dropped the baton, but they picked it up and still finished second. The Blue team won and set a new Dome record.
> In the end, the Blue team had the highest score. 'We have never had such strong team spirit,' said their captain. Even the teams that lost were cheering at the finish line.
q Where did the sports day take place? | at the Sports Dome | at the stadium, at a school | on Saturday at the Sports Dome
q How many teams took part? | six | two hundred, three | explorers from six teams
q What was the first event? | a swimming race | the relay, the badminton final | First, there was a swimming race.
q What went wrong for the Red team? | They dropped the baton. | They fell in the pool., They lost their shoes. | The Red team dropped the baton
q Which team won the sports day? | the Blue team | the Red team, the Green team | the Blue team had the highest score
q How did the teams that lost behave? | They cheered at the finish line. | They went home early., They were angry. | Even the teams that lost were cheering
t The report starts with what, where and when. | T | It names the event, the place and the day.
t The badminton final was very short. | F | It went on for almost an hour.
t The report gives the events in the order they happened. | T | First, then, after lunch, in the end.
o The sports day took place on Saturday.
o The Blue team set a new record.
o In the end, everyone cheered.
o First, there was a swimming race.
s report | raport, reportt
s relay | relai, reley
s record | recourd, recorde
s result | resalt, rezult
s spirit | spirrit, spirt
P Write a report of a sports event at your school or in your town for the Future City newspaper. Say what, where and when; give at least three events in order; give the result and how people felt. | readers of the Future City newspaper | to tell them what happened at the event | 5-8 | 50
p says what, where or when at the start | took place; on (Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday); at the; in our school; last
p gives events in order | first; then; after that; next; after lunch; later; finally; in the end
p uses the past simple | \\b(won|ran|played|was|were|took|scored|finished|lost|cheered|came|set)\\b
p gives the result or winner | won; winner; result; score; first place; champion; the end
p says how people felt | proud; happy; excited; tired; sad; nervous; cheered; team spirit
M Our school sports day took place last Friday on the school field. First, the younger children ran a sack race. Then the older classes played a football match, and our class scored three goals. After lunch there was a relay. In the end, the Yellow team won the cup. Everyone was tired but very proud of their team.
""")),
("Nature", "Listening, reading and writing", "How animals survive, food chains, carnivorous plants, animal groups and a story about a whale.", parse("""
L 3.1 | Strategies for survival | Follow a nature documentary about how an animal survives and use the present simple for facts.
W survive | to stay alive | 🌱
W freezing | extremely cold | 🥶
W shelter | a place that protects you from danger or bad weather | 🏠
W fur | the thick hair that covers some animals | 🦊
W hibernate | to sleep through the winter | 😴
W prey | an animal that is hunted for food | 🐁
W predator | an animal that hunts other animals | 🦅
W strategy | a plan for doing something well | 🧠
G Present simple for facts and commentary | Use the present simple for things that are always true and to describe what happens step by step in a documentary. Add -s for he, she and it. | The fox grows a thick coat. / In winter, the sun disappears. / It doesn't hibernate.
g In winter, the Arctic fox ___ a white coat. | grows | grow, is growing | it + grows.
g Arctic foxes ___ hibernate. | don't | doesn't, aren't | they + don't.
g The fox ___ for lemmings under the snow. | listens | listen, listening | it + listens.
g When the sun ___, the temperature falls. | disappears | disappear, disappeared | the sun + disappears.
g ___ the fox sleep in a den? | Does | Do, Is | Does + it + verb.
g Its thick fur ___ it warm. | keeps | keep, keeping | its fur (it) + keeps.
g In spring, the young foxes ___ to hunt. | learn | learns, learning | they + learn.
g The snow ___ the den from the wind. | protects | protect, protecting | the snow (it) + protects.
g It ___ its tail around its body like a blanket. | wraps | wrap, wrapping | it + wraps.
A The Arctic fox | In the Biodome of the Future City, Noor and Leo watch a nature documentary on a giant screen.
a Narrator: Every animal has a survival story. In the far north, the Arctic fox lives where the winter temperature falls to minus fifty degrees.
a Narrator: In autumn, the fox's brown summer coat falls out, and a thick white coat grows in its place. Now it is almost invisible in the snow.
a Narrator: The fox does not hibernate. Instead, it walks for many kilometres every day, searching for food.
a Narrator: Listen. Under the snow, a lemming is moving. The fox hears it, jumps high into the air and dives head first into the snow.
a Narrator: When a storm comes, the fox digs a den in the snow and wraps its long tail around its body like a warm blanket.
a Narrator: In spring, the white coat changes back to brown, and the young foxes leave the den for the first time.
l How cold can the Arctic winter be? | minus fifty degrees | minus five degrees, zero degrees | the winter temperature falls to minus fifty degrees
l Why does the fox grow a white coat? | to be almost invisible in the snow | to look beautiful, to swim better | Now it is almost invisible in the snow.
l What does the fox do instead of hibernating? | walks many kilometres to find food | sleeps in a cave, flies south | it walks for many kilometres every day
l How does the fox find the lemming? | It hears it under the snow. | It smells it in the air., It sees it on a tree. | The fox hears it
l What does the fox do in a storm? | digs a den and wraps its tail around its body | runs to the sea, climbs a tree | the fox digs a den in the snow
l What happens in spring? | The coat turns brown and the young leave the den. | The fox hibernates., The snow gets deeper. | In spring, the white coat changes back to brown
T Survival in the snow | documentary notes
> The Biodome screen shows four animals that live in freezing places. Each one has its own strategy.
> The snowshoe hare has very large back feet. They work like snowshoes, so the hare does not sink into deep snow when a predator chases it.
> The musk ox has a coat with two layers. The long outer hair keeps out the wind, and the soft inner hair keeps in the heat.
> Ptarmigans are birds that dig into the snow at night. The snow is a shelter, and it is warmer inside than outside.
> Under the screen, Professor Quill has left a note: 'Every survivor has a plan. Find the plan that keeps two coats warm, and you will find my next clue.'
q How many animals does the screen show? | four | two, six | The Biodome screen shows four animals
q Why doesn't the snowshoe hare sink into the snow? | It has very large back feet. | It is very light., It can fly. | very large back feet
q What does the musk ox's outer hair do? | keeps out the wind | keeps in the heat, changes colour | The long outer hair keeps out the wind
q Where do ptarmigans sleep? | in holes they dig in the snow | in trees, in a den | dig into the snow at night
q Which animal does Quill's note point to? | the musk ox | the snowshoe hare, the ptarmigan | the plan that keeps two coats warm
t The snowshoe hare's feet help it escape from predators. | T | It does not sink when a predator chases it.
t It is colder inside a snow shelter than outside. | F | It is warmer inside.
t The notes use the present simple because they describe facts. | T | They are always true.
o The fox grows a white coat in winter.
o It doesn't hibernate.
o The snow keeps the bird warm.
o The hare has very large feet.
s survive | servive, survieve
s freezing | freezeing, freazing
s predator | predater, preditor
s strategy | stratergy, stratagy
s hibernate | hybernate, hibernait
P Write a short documentary commentary about how one animal survives in a hard place (cold, hot or dry). Describe at least four steps or facts in order, in the present simple. | viewers of the Biodome screen | to explain the animal's survival strategy | 4-7 | 45
p names the animal and its home | lives in; lives where; desert; Arctic; Antarctic; ocean; mountain; forest; snow; ice
p uses the present simple with -s for facts | \\b(it|he|she|the \\w+) \\w+s\\b
p explains a strategy or body feature | fur; coat; feet; tail; shell; skin; den; burrow; shelter; hibernate; store; hide; migrate
p gives the facts in order | first; then; when; in winter; in summer; in spring; at night; after that
M The camel lives in the hot, dry desert. During the day, it stores fat in its hump, so it can go for days without food. When it drinks, it can drink a hundred litres of water in ten minutes. Its long eyelashes protect its eyes from sand. At night, its thick coat keeps it warm.

L 3.2 | Nature's food chains | Read and explain a food chain using defining relative clauses.
W food chain | the order in which living things eat each other | 🔗
W producer | a living thing, like a plant, that makes its own food | 🌿
W consumer | an animal that eats other living things | 🐛
W energy | what living things need to grow and move | ⚡
W herbivore | an animal that eats only plants | 🐇
W carnivore | an animal that eats only meat | 🐺
W decomposer | a living thing that breaks down dead plants and animals | 🍄
W habitat | the natural home of a plant or animal | 🏞️
G Defining relative clauses | Use who for people, which or that for animals and things, where for places and whose for possession. The clause tells us exactly which one we mean. | A producer is a plant which makes its own food. / The desert is a place where few plants grow. / The scorpion is the animal whose tail has a sting.
g A herbivore is an animal ___ eats only plants. | which | who, where | animal: which or that.
g The desert is a place ___ it rarely rains. | where | which, who | place: where.
g A scientist ___ studies animals is called a zoologist. | who | which, where | person: who.
g The hawk is a bird ___ eyes can see a mouse from far away. | whose | which, who | possession: whose.
g Grass is a producer ___ makes its own food from sunlight. | that | who, whose | thing: that or which.
g The snake ___ ate the lizard was hiding under a rock. | that | who, where | animal: that or which.
g This is the cave ___ the bats sleep. | where | which, who | place: where.
g The ranger ___ showed us the nest was very kind. | who | which, whose | person: who.
g Mushrooms are decomposers ___ break down dead leaves. | which | who, where | things: which.
T A desert food chain | information text
> In the Biodome's desert room, the air is hot and dry. It looks empty, but it is full of life that depends on other life.
> Every food chain starts with a producer. In the desert, the producer is often a cactus or a bush which makes its own food from sunlight.
> Next come the consumers. A desert locust is a herbivore that eats the leaves of the bush. A lizard which is fast and hungry eats the locust.
> At the top of the chain is the hawk, a carnivore whose sharp eyes can see a lizard from high in the sky.
> When the hawk dies, decomposers such as beetles and bacteria break down its body. They return nutrients to the soil, where new plants can grow. The chain starts again.
q How does the desert room look at first? | empty | crowded, cold | It looks empty
q What does every food chain start with? | a producer | a carnivore, a decomposer | Every food chain starts with a producer.
q Which animal eats the bush? | the desert locust | the hawk, the lizard | A desert locust is a herbivore that eats the leaves
q What eats the locust? | a lizard | a hawk, a beetle | A lizard which is fast and hungry eats the locust.
q Why can the hawk catch lizards? | It has sharp eyes that see from high up. | It runs very fast., It digs in the sand. | whose sharp eyes can see a lizard
q What do decomposers return to the soil? | nutrients | water, sunlight | They return nutrients to the soil
t The hawk is a herbivore. | F | It is a carnivore.
t In this chain, energy passes from the bush to the locust to the lizard to the hawk. | T | That is the order of the chain.
t 'A carnivore whose sharp eyes...' uses whose for possession. | T | The eyes belong to the carnivore.
o A producer is a plant which makes its own food.
o The hawk is a bird whose eyes are sharp.
o The desert is a place where few plants grow.
o Decomposers break down dead animals.
s carnivore | carnivor, carnavore
s herbivore | herbivor, herbavore
s decomposer | decomposser, decompozer
s consumer | consummer, consumor
s producer | produser, prodducer
P Explain a food chain from a habitat you know (a forest, a pond, the sea or a garden). Name at least four living things in order and use at least two relative clauses with which, that, who, where or whose. | your classmates in the Biodome | to explain how energy passes along the chain | 4-7 | 45
p names a producer such as a plant | plant; grass; leaves; tree; seaweed; algae; bush; flower; producer
p names consumers or a predator | eats; herbivore; carnivore; predator; consumer; prey
p uses a relative clause | \\b(which|that|who|where|whose)\\b
p shows the order of the chain | first; then; next; at the top; after that; finally; is eaten by
M In a pond, the chain starts with algae, which make their own food from sunlight. Then tadpoles that live in the water eat the algae. Next, a fish whose mouth is large eats the tadpoles. At the top is the heron, a bird which catches fish with its long beak. The pond is a place where every living thing needs another.

L 3.3 | Plants that eat insects | Follow a talk about carnivorous plants, predict before listening and ask Wh- questions.
W carnivorous | eating meat or insects | 🪴
W trap | something that catches an animal | 🪤
W sticky | covered with something that holds on, like glue | 🍯
W nectar | the sweet liquid in flowers | 🌸
W lid | a cover on the top of a container | 🫙
W slippery | difficult to hold or stand on because it is smooth or wet | 🧊
W digest | to break down food so it can be used | 🍽️
W swamp | wet, soft land with a lot of water | 🌾
G Wh- questions | Question word + do / does / did + subject + verb, or question word + be + subject. If the question word is the subject, there is no do. | Where does the pitcher plant grow? / Why do plants eat insects? / What happens to the insect?
g Where ___ the pitcher plant grow? | does | do, is | the plant (it) + does.
g Why ___ these plants need insects? | do | does, are | these plants (they) + do.
g What ___ to the insect inside the trap? | happens | does happen it, happen | What is the subject: no do.
g How ___ the plant catch insects? | does | do, is | the plant + does.
g ___ is the lid for? | What | Who, Where | asking about a thing: What.
g When ___ the trap close? | does | do, is | it + does.
g ___ plants grow in swamps? | Which | Who, Whose | choosing between plants: Which.
g How long ___ it take to digest a fly? | does | do, is | it + does.
g Why ___ the insects fall in? | do | does, are | they + do.
A Noor's plant talk | In the Biodome greenhouse, Noor gives a short talk about the pitcher plant. Before you listen, think: how could a plant catch an insect?
a Noor: Today I'm going to answer four questions about a strange plant, the pitcher plant. First question: where does it grow?
a Noor: Pitcher plants grow in swamps and wet forests, where the soil is poor. The soil has very few nutrients, so the plants get them from insects.
a Noor: Second question: how does it catch insects? Each leaf makes a tall tube, like a jug. The top smells sweet because of nectar.
a Noor: When an insect lands on the edge, it slips. The inside is very slippery, and the insect falls into a pool of liquid at the bottom.
a Noor: Third question: what happens next? The liquid slowly digests the insect, and the plant takes in the nutrients. A small lid at the top stops rain from filling the tube.
a Noor: Last question: are pitcher plants dangerous to people? No! They only eat small insects. Thank you for listening.
l Where do pitcher plants grow? | in swamps and wet forests | in deserts, on mountains | Pitcher plants grow in swamps and wet forests
l Why do they need insects? | The soil has very few nutrients. | They have no leaves., They cannot drink water. | so the plants get them from insects
l What attracts insects to the top? | a sweet smell from nectar | bright lights, warm air | The top smells sweet because of nectar.
l Why does the insect fall in? | The inside is very slippery. | The lid pushes it., The plant grabs it with hairs. | The inside is very slippery
l What does the lid do? | It stops rain from filling the tube. | It traps the insect., It makes nectar. | A small lid at the top stops rain
l How does Noor organise her talk? | with four questions | with a story, with a song | Today I'm going to answer four questions
T The sundew and the flytrap | fact cards
> The Biodome greenhouse has two more carnivorous plants, each with a fact card.
> SUNDEW. Where does it grow? In wet, sunny places. How does it trap insects? Its leaves are covered with tiny hairs. Each hair has a drop of sticky liquid that shines like dew. An insect lands, gets stuck, and the leaf slowly curls around it.
> VENUS FLYTRAP. How does it trap insects? Its leaf has two halves, like a mouth. When an insect touches the hairs inside twice, the halves close in less than a second. Why does it need two touches? So that it does not close on a falling raindrop.
> The last card asks a question: 'Which plant moves fastest? Take its name to the gate.'
q Where does the sundew grow? | in wet, sunny places | in dry deserts, in dark caves | In wet, sunny places.
q What covers the sundew's leaves? | tiny hairs with drops of sticky liquid | sharp spines, a slippery tube | tiny hairs ... a drop of sticky liquid
q What does the sundew leaf do after an insect gets stuck? | It curls around it. | It snaps shut., It falls off. | the leaf slowly curls around it
q How quickly does the flytrap close? | in less than a second | in an hour, in one minute | the halves close in less than a second
q Why does the flytrap need two touches? | so it does not close on a raindrop | so it can count insects, so it can sleep | So that it does not close on a falling raindrop.
q Which name must the explorers take to the gate? | Venus flytrap | sundew, pitcher plant | Which plant moves fastest?
t The sundew's sticky drops look like dew. | T | shines like dew
t The flytrap closes when one hair is touched once. | F | It needs two touches.
t The fact cards are organised by questions. | T | Where...? How...? Why...?
o Where does the pitcher plant grow?
o Why do these plants eat insects?
o What happens to the insect?
o How does the flytrap catch flies?
s carnivorous | carnivourous, carnivorus
s sticky | stickey, stikky
s slippery | slipery, slippry
s nectar | nector, necter
s swamp | swomp, swampp
P Plan a short talk about one carnivorous plant or one unusual animal. Write four Wh- questions that organise your talk, and answer each one in a sentence. | your class in the Biodome greenhouse | to help the audience follow your talk | 6-8 | 45
p asks a Where question | where (does|do|is|are)
p asks a How or Why question | how (does|do)|why (does|do)
p asks a What question | what (does|do|happens|is|are)
p answers with facts in the present simple | \\b(grows|lives|eats|catches|traps|uses|needs|has|makes)\\b
M Where does the chameleon live? It lives in trees in warm forests. How does it catch insects? It shoots out a long, sticky tongue. Why does it change colour? It changes colour to show its feelings and to hide. What does it eat? It eats crickets, flies and grasshoppers.

L 3.4 | Animal types | Classify animals and write a short, clear infographic text.
W mammal | an animal that feeds its babies with milk | 🐘
W reptile | an animal with dry, scaly skin that lays eggs, like a snake | 🦎
W amphibian | an animal that lives in water and on land, like a frog | 🐸
W invertebrate | an animal without a backbone | 🐌
W scales | small hard plates that cover fish and reptiles | 🐟
W cold-blooded | having a body that is as warm or cold as the air around it | 🌡️
W lay eggs | to produce eggs from the body | 🥚
W backbone | the line of bones down the middle of the back | 🦴
G Short, clear sentences for an infographic | Keep sentences short. Use key words and numbers. Start with the most important fact. Join two short facts with and or but. | Reptiles are cold-blooded. / Most reptiles lay eggs, but some have live young. / There are more than 10,000 kinds.
g Reptiles ___ dry, scaly skin. | have | has, having | plural: have.
g Most amphibians ___ eggs in water. | lay | lays, laying | plural: lay.
g A whale is a mammal, ___ it lives in the sea. | but | so, because | contrast: but.
g Frogs breathe through their skin ___ their lungs. | and | but, or not | adding: and.
g There ___ more than 6,000 kinds of frog. | are | is, has | there are + plural.
g A snake ___ a backbone. | has | have, is | it + has.
g Insects are invertebrates, ___ they have no backbone. | so | but, although | result: so.
g Fish ___ cold-blooded. | are | is, has | plural: are.
g A bat is ___ only mammal that can really fly. | the | a, an | the only.
T Meet the reptiles | infographic text
> REPTILES – the cold-blooded survivors
> • Reptiles live on every continent except Antarctica.
> • They have dry skin covered with scales.
> • They are cold-blooded, so they lie in the sun to get warm.
> • Most reptiles lay eggs on land, but some snakes give birth to live young.
> • There are four main groups: snakes, lizards, turtles and crocodiles.
> • The smallest reptile is a chameleon the size of a fingernail. The largest is the saltwater crocodile, which can be over 6 metres long.
> At the bottom of the infographic, a sticker shows a frog with a question mark: 'Not a reptile! Find the room for animals that live in water and on land.'
q Where don't reptiles live? | Antarctica | Africa, Asia | every continent except Antarctica
q Why do reptiles lie in the sun? | They are cold-blooded and need to get warm. | They like light., They want to sleep. | cold-blooded, so they lie in the sun
q How do most reptiles have babies? | They lay eggs on land. | They lay eggs in water., They feed them milk. | Most reptiles lay eggs on land
q How many main groups of reptiles are there? | four | two, ten | four main groups
q What is the largest reptile? | the saltwater crocodile | the chameleon, the turtle | The largest is the saltwater crocodile
q Which room does the sticker point to? | the amphibian room | the reptile room, the mammal room | animals that live in water and on land
t Every reptile lays eggs. | F | Some snakes give birth to live young.
t A frog is an amphibian, not a reptile. | T | The sticker says so.
t The infographic uses short sentences and numbers. | T | That makes it quick to read.
o Reptiles are cold-blooded.
o Most reptiles lay eggs on land.
o Frogs are amphibians.
o A whale is a mammal.
s reptile | reptil, reptyle
s amphibian | amfibian, amphibean
s mammal | mamal, mammel
s invertebrate | invertibrate, invertebrat
s scales | scails, skales
P Write the text for an infographic about one group of animals (mammals, birds, fish, amphibians, insects) or one animal. Write five to seven short facts. Start with the most important fact and include at least two numbers. | visitors to the Biodome | to give clear facts quickly | 5-7 | 40
p names the animal group or animal | mammal; bird; fish; amphibian; reptile; insect; invertebrate
p gives a body feature | skin; fur; feathers; scales; backbone; wings; legs; blooded
p gives how they have babies or what they eat | eggs; milk; young; babies; eat; eats
p includes numbers | \\d
M BIRDS – the feathered flyers. Birds are the only animals with feathers. They are warm-blooded and have a backbone. All birds lay eggs. There are about 10,000 kinds of bird. The ostrich is the largest bird and can run at 70 kilometres an hour. Not all birds can fly: penguins swim instead.

L 3.5 | The song in the sea | Read a story about a connection between a girl and a whale and use collective nouns.
W pod | a group of whales or dolphins | 🐋
W migrate | to travel to another place at a certain time of year | 🗺️
W marine | connected with the sea | 🌊
W plankton | very small plants and animals that float in the sea | 🦠
W frequency | how high or low a sound is | 🎵
W lonely | sad because you are alone | 😔
W hydrophone | a microphone that records sounds under water | 🎙️
W herd | a large group of animals such as elephants or cows | 🐘
G Collective nouns | A collective noun is a word for a group: a pod of whales, a herd of elephants, a flock of birds, a swarm of bees, a school of fish, a litter of puppies. | A pod of dolphins swam past. / A flock of birds flew over the sea.
g We saw a ___ of whales near the boat. | pod | herd, swarm | whales: a pod.
g A ___ of bees flew out of the tree. | swarm | flock, pod | bees: a swarm.
g A ___ of fish swam under the boat. | school | herd, litter | fish: a school.
g Our dog had a ___ of five puppies. | litter | pod, flock | puppies: a litter.
g A ___ of birds followed the ship. | flock | school, swarm | birds: a flock.
g A ___ of elephants walked to the river. | herd | pod, litter | elephants: a herd.
g The pod ___ moving south. | was | were being, be | a pod (one group) + was.
g Whales ___ to warm water every winter. | migrate | migrates, migrating | plural: migrate.
g The girl listened ___ the hydrophone. | through | in, at | listen through a device.
T The song in the sea | story
> Mai's grandfather was a marine scientist, and his old boat was full of machines that listened to the sea. Mai liked one machine best: the hydrophone, a microphone that hung deep under the water.
> Most nights the hydrophone heard the same things: the engines of ships, the clicks of a pod of dolphins, the crackle of a school of fish. But one night in October, Mai heard something new. It was a long, low song, lower than any whale she had ever heard.
> 'That frequency is strange,' said Grandpa, frowning at the screen. 'No other whale sings that low. The others won't understand it.'
> Mai listened every night after that. The song travelled south with the season, always alone. She began to think of the whale as a friend who was singing and waiting for an answer.
> On the last night of the trip, Mai had an idea. She recorded the song, played it back through the speaker, and lowered it into the sea. For a long time there was nothing. Then, very faintly, the hydrophone heard a reply.
q What was Mai's grandfather's job? | a marine scientist | a fisherman, a ship captain | Mai's grandfather was a marine scientist
q What is a hydrophone? | a microphone that hangs under the water | a kind of boat, a whale's song | a microphone that hung deep under the water
q What was special about the new song? | It was lower than any whale she had heard. | It was very loud., It was a dolphin's click. | lower than any whale she had ever heard
q Why was Grandpa worried? | Other whales would not understand the song. | The machine was broken., The boat was sinking. | The others won't understand it.
q What did Mai think of the whale as? | a friend waiting for an answer | a danger to the boat, a machine | a friend who was singing and waiting for an answer
q What did Mai do on the last night? | played the song back into the sea | turned off the hydrophone, sang to the whale herself | played it back through the speaker
q How does the story end? | The hydrophone hears a faint reply. | The whale swims to the boat., Mai goes home sad. | the hydrophone heard a reply
t The whale was travelling with a big pod. | F | It was always alone.
t Mai felt a connection with the whale. | T | She thought of it as a friend.
t 'A school of fish' is a collective noun. | T | school = a group of fish.
o A pod of dolphins swam past the boat.
o The song travelled south with the season.
o She lowered the speaker into the sea.
o Whales migrate to warm water.
s migrate | migrait, migrete
s marine | mareen, marin
s hydrophone | hydrofone, hidrophone
s frequency | frequancy, frecuency
s plankton | plancton, planktun

L 3.6 | Biodome fact file | Use the unit's language to write a fact file about an animal and its habitat.
W fact file | a short document with important facts about one subject | 📁
W endangered | in danger of disappearing for ever | ⚠️
W protect | to keep safe from harm | 🛡️
W diet | the food an animal usually eats | 🥗
W lifespan | how long an animal usually lives | ⏳
W wildlife | animals and plants that live in nature | 🦋
W conservation | protecting animals, plants and nature | ♻️
W population | the number of animals of one kind living in a place | 📊
G Linking facts in a fact file | Use the present simple for facts, a relative clause to add detail, and because or so to explain. | The orangutan is an ape which lives in rainforests. / It is endangered because people cut down the trees.
g The orangutan is an ape ___ lives in rainforests. | which | who, where | animal: which.
g It is endangered ___ people cut down its forest. | because | so, but | reason: because.
g Borneo is the island ___ most orangutans live. | where | which, who | place: where.
g Orangutans ___ mostly fruit. | eat | eats, eating | plural: eat.
g The population is falling, ___ we must protect it. | so | because, although | result: so.
g Rangers ___ protect the forest work every day. | who | which, whose | people: who.
g An orangutan ___ for about 40 years. | lives | live, living | it + lives.
g It is an animal ___ arms are longer than its legs. | whose | which, who | possession: whose.
g ___ do orangutans sleep? In nests in the trees. | Where | What, Who | asking about a place: Where.
T The orangutan fact file | fact file
> ORANGUTAN
> Habitat: rainforests on the islands of Borneo and Sumatra, in Asia.
> Diet: mostly fruit, also leaves, flowers and insects.
> Lifespan: about 40 years in the wild.
> Amazing fact: orangutans make a new nest of leaves in the trees every night. They use large leaves as umbrellas when it rains.
> Why is it endangered? Its population has fallen by more than half in 60 years, because people cut down the rainforest for farms.
> How can we help? Buy products that do not harm the forest, and support conservation groups whose rangers protect wildlife.
> Inside the last page, Noor finds Professor Quill's map piece. The Biodome is complete!
q Where do orangutans live? | in rainforests on Borneo and Sumatra | in African grasslands, in cold forests | rainforests on the islands of Borneo and Sumatra
q What do orangutans mostly eat? | fruit | insects, fish | mostly fruit
q How long do they live in the wild? | about 40 years | about 10 years, about 100 years | about 40 years in the wild
q What do they make every night? | a new nest of leaves | a hole in the ground, a fire | a new nest of leaves in the trees every night
q Why is the orangutan endangered? | People cut down the rainforest. | It has too much food., It lives too long. | because people cut down the rainforest
q What does Noor find on the last page? | a piece of Professor Quill's map | a photo of an orangutan, a new key | Professor Quill's map piece
t Orangutans use leaves as umbrellas. | T | when it rains
t The orangutan population has grown. | F | It has fallen by more than half.
t The fact file uses headings to organise information. | T | Habitat, Diet, Lifespan...
o The orangutan is an ape which lives in rainforests.
o It is endangered because people cut down trees.
o Rangers protect the wildlife.
o They make a new nest every night.
s endangered | endangerd, indangered
s conservation | conservasion, consurvation
s population | populasion, popullation
s wildlife | wildlive, wyldlife
s habitat | habbitat, habitate
P Write a fact file about an animal you would like to protect. Use headings: Habitat, Diet, Lifespan, Amazing fact, How can we help? Use at least one relative clause and one because or so. | visitors to the Biodome conservation wall | to help people understand and protect the animal | 5-8 | 50
p gives the habitat | habitat; lives in; forest; ocean; sea; desert; grassland; river; mountain
p gives the diet | diet; eats; food
p gives an amazing fact or the lifespan | amazing; lifespan; years; can
p explains with because or so | because; \\bso\\b
p says how people can help | help; protect; save; stop; support; plant; recycle
M SEA TURTLE. Habitat: warm oceans all over the world. Diet: sea grass, jellyfish and crabs. Lifespan: about 60 years. Amazing fact: a female returns to the beach where she was born to lay her eggs. It is endangered because many turtles eat plastic bags, which look like jellyfish. How can we help? Use fewer plastic bags and keep beaches clean.
""")),
("Technology", "Listening, reading and writing", "Gadgets, robots, ideas for inventions, persuasive essays and a story about a small idea.", parse("""
L 4.1 | Gadgets and us | Listen for specific information about gadgets and give advantages and disadvantages.
W gadget | a small, useful machine or tool | 📱
W device | a machine made for a special job | 🖥️
W charge | to put electricity into a battery | 🔋
W battery | a small object that gives electricity to a machine | 🪫
W screen | the flat part of a device that shows pictures | 📺
W advantage | something that makes a thing good or useful | 👍
W disadvantage | something that makes a thing less good | 👎
W headphones | a device you wear over your ears to listen | 🎧
G Advantages and disadvantages | Use One advantage is that... / The best thing about it is... / One disadvantage is that... / The problem is that... Use it lets me + verb and I can use it to + verb. | One advantage is that it is light. / I can use it to take photos. / The problem is that the battery runs out.
g One advantage ___ that it is very light. | is | are, has | One advantage is that...
g I can use it ___ take photos. | to | for, at | use it to + verb.
g The problem is ___ the battery runs out quickly. | that | what, than | The problem is that...
g It lets me ___ to music anywhere. | listen | to listen, listening | let + person + verb.
g The best thing ___ my watch is the alarm. | about | for, of to | The best thing about...
g I ___ live without my headphones. | can't | don't can, can't to | can't + verb.
g One ___ is that it is expensive. | disadvantage | advantage, device | a bad point: disadvantage.
g You need to ___ it every night. | charge | charging, charges | need to + verb.
g It is easier ___ carry than a laptop. | to | for, than | easier to + verb.
A What can't you live without? | In the Tech Tower lift, three explorers answer the guide's question: which gadget can't you live without?
a Guide: Here's a question for the ride up. Which gadget can't you live without?
a Sami: My smartwatch. I can use it to check the time, count my steps and get messages. One advantage is that I never lose it, because it's on my wrist. The problem is that the screen is very small.
a Ella: For me, it's my headphones. They let me listen to music on the bus, and they block out noise when I'm reading. One disadvantage is that I need to charge them every day.
a Kwame: I'd choose my bike light. It's not exciting, but it keeps me safe in the dark, and the battery lasts for two weeks. The only problem is that it's easy to forget it on the bike, and then someone takes it.
a Guide: Great answers. Here's floor forty. The next clue is in the robot lab.
l What is Sami's favourite gadget? | a smartwatch | a tablet, headphones | My smartwatch.
l Why does Sami never lose it? | It is on his wrist. | It has an alarm., He keeps it in a box. | because it's on my wrist
l What is the problem with Sami's gadget? | The screen is very small. | It is heavy., The battery is weak. | the screen is very small
l What do Ella's headphones help her to do when she reads? | block out noise | find books, see better | they block out noise when I'm reading
l How long does Kwame's battery last? | two weeks | one day, two hours | the battery lasts for two weeks
l What is the disadvantage of Kwame's light? | People take it if he forgets it. | It is too bright., It needs charging every day. | easy to forget it on the bike, and then someone takes it
T The gadget museum | museum labels
> On the thirty-ninth floor of the Tech Tower is a small museum of old gadgets.
> THE PORTABLE CASSETTE PLAYER (1979). People could listen to music while walking for the first time. Disadvantage: you could carry only one or two tapes.
> THE MOBILE PHONE (1983). One of the first models weighed almost a kilogram. Its battery lasted only thirty minutes.
> THE DIGITAL CAMERA (1990s). People could see a photo straight away, without waiting for it to be printed. The problem was that early cameras stored very few photos.
> The last label is blank. It says: 'What will the gadget of the future be? Write your answer and take it to the robot lab.'
q What could people do with the cassette player for the first time? | listen to music while walking | make phone calls, take photos | People could listen to music while walking
q What was the problem with the cassette player? | You could carry only one or two tapes. | It was too quiet., It had no battery. | you could carry only one or two tapes
q How heavy was an early mobile phone? | almost a kilogram | ten grams, five kilograms | weighed almost a kilogram
q How long did its battery last? | thirty minutes | two days, ten hours | lasted only thirty minutes
q What was the advantage of the digital camera? | You could see a photo straight away. | It was very cheap., It could call people. | People could see a photo straight away
t Early digital cameras stored many photos. | F | They stored very few.
t Each label gives a date. | T | 1979, 1983, 1990s.
t The last label asks visitors to imagine a future gadget. | T | It is blank and asks a question.
o One advantage is that it is light.
o I can use it to take photos.
o The problem is that the screen is small.
o It lets me listen to music.
s gadget | gaget, gadjet
s battery | batery, battary
s advantage | advantige, advantadge
s device | devise, divice
s headphones | headfones, hedphones
P Write about the gadget or piece of equipment you can't live without. Say what you use it for, two advantages and one disadvantage. | the Tech Tower guide | to explain your choice | 4-6 | 40
p names the gadget | phone; tablet; watch; headphones; camera; laptop; computer; bike; light; speaker; console; calculator; torch; e-reader
p says what it is used for | use it to; lets me; can; helps me
p gives an advantage | advantage; best thing; good thing; useful; easy
p gives a disadvantage | disadvantage; problem; only thing; but
M The gadget I can't live without is my e-reader. I use it to read books at night, because the screen has its own light. One advantage is that it holds hundreds of books. Another good thing is that the battery lasts for weeks. The only problem is that I can't lend a book to a friend.

L 4.2 | Robots in the lab | Read about a robot and use the past simple to give facts about the past.
W robot | a machine that can do jobs by itself | 🤖
W invent | to make something that did not exist before | 💡
W engineer | a person who designs machines | 👷
W sensor | a part of a machine that notices light, sound or movement | 📡
W program | to give a computer instructions | 💻
W balance | to stay steady without falling | ⚖️
W prototype | the first model of a new machine | 🧪
W develop | to make something better over time | 📈
G Past simple review | Use the past simple for finished actions, often with a time: in 2010, ten years ago, at first. Regular verbs add -ed. Learn irregular verbs: build - built, make - made, fall - fell, take - took. | Engineers started the project in 2015. / The first robot fell over. / They built a new model.
g Engineers ___ the robot in 2015. | built | build, have built | in 2015: past simple of build.
g The first prototype ___ over after three steps. | fell | falled, falls | fall - fell.
g They ___ new sensors to its feet. | added | add, adds | regular: added.
g ___ the robot walk in 2018? | Did | Does, Was | past question: Did.
g It ___ climb stairs at first. | didn't | doesn't, wasn't | past negative: didn't.
g The team ___ it to recognise faces. | taught | teached, teach | teach - taught.
g The robot ___ its first job in 2020. | began | begun, begins | begin - began.
g People ___ surprised when it spoke. | were | was, are | they + were.
g Ten years ago, nobody ___ a robot at home. | had | has, have had | have - had.
T The story of Pip | article
> In the robot lab of the Tech Tower, the most famous robot is a small helper called Pip.
> Pip's story began in 2015, when a team of engineers decided to build a robot that could help older people at home. The first prototype was very simple. It could move forward, but it fell over every few steps.
> The team did not give up. They added sensors to Pip's feet so it could feel the floor, and it learned to balance. By 2018, Pip could walk up stairs and carry a cup without spilling it.
> Next, the engineers programmed Pip to understand speech. In 2020, Pip started its first real job in a care home. It reminded people to take their medicine and read them the news every morning.
> Today Pip stands in a glass case next to a sign: 'Robots are not here to replace people. They are here to help them.'
q When did Pip's story begin? | in 2015 | in 2018, in 2020 | Pip's story began in 2015
q Who was Pip built to help? | older people at home | children at school, factory workers | help older people at home
q What was wrong with the first prototype? | It fell over every few steps. | It could not move., It was too big. | it fell over every few steps
q What helped Pip to balance? | sensors in its feet | a longer body, bigger wheels | They added sensors to Pip's feet
q What could Pip do by 2018? | walk up stairs and carry a cup | speak five languages, fly | Pip could walk up stairs and carry a cup
q What was Pip's first real job? | helping in a care home | teaching at school, cleaning the lab | started its first real job in a care home
q What does the sign say robots are for? | to help people | to replace people, to win prizes | They are here to help them.
t The engineers gave up after the first prototype. | F | The team did not give up.
t Pip read the news to people in the care home. | T | read them the news every morning
t 'It fell over' uses an irregular past simple verb. | T | fall - fell.
o The first prototype fell over.
o They added sensors to its feet.
o Pip started its first job in 2020.
o The team did not give up.
s robot | robbot, robit
s engineer | enginear, enjineer
s sensor | censor, sensore
s prototype | prototipe, protoype
s balance | ballance, balanse
P Write a short history of an invention or machine you know (a bicycle, a phone, a robot, an aeroplane). Give at least four facts in order with dates or time words, in the past simple. | visitors to the robot lab | to tell how the invention started and changed | 5-7 | 45
p names the invention | bicycle; bike; phone; robot; plane; aeroplane; car; computer; camera; television; light bulb; radio; internet; train
p uses dates or time words | \\d{4}; at first; later; then; after that; years ago; in the past
p uses past simple verbs | \\b\\w+ed\\b; \\b(made|built|began|took|was|were|had|became|flew|sold|came)\\b
p gives facts in order | first; then; later; next; after that; today; by
M The first bicycles appeared in Germany in 1817. At first they had no pedals, so people pushed them with their feet. In the 1860s, engineers added pedals to the front wheel. Later, in 1885, John Kemp Starley built a bike with a chain, which was much safer. Today millions of people ride bicycles every day.

L 4.3 | Bright ideas | Follow a presentation about a new invention and make predictions with will and won't.
W invention | a new thing that someone has made | 🛠️
W prediction | what you think will happen in the future | 🔮
W solar | using the power of the sun | ☀️
W waste | things that people throw away | 🗑️
W design | to plan how something will look and work | ✏️
W solve | to find an answer to a problem | 🧩
W environment | the air, water and land around us | 🌍
W probably | almost certainly | 🤔
G will for future predictions | Use will / won't + verb to say what you think will happen. Use I think, probably and definitely to show how sure you are. The form never changes: I will, she will, they won't. | This invention will save water. / It probably won't be expensive. / I think people will love it.
g This invention ___ save energy. | will | wills, is | will + verb, same for every person.
g It probably ___ cost much. | won't | doesn't will, isn't | will not = won't.
g I think people ___ use it every day. | will | are, would to | will + verb.
g ___ it work in the rain? | Will | Does it will, Is | question: Will + it + verb.
g It will ___ the problem of waste. | solve | solves, solving | will + verb.
g In ten years, every home ___ have one. | will | is going, has | prediction: will.
g It ___ definitely help the environment. | will | is, does | will definitely + verb.
g She thinks it ___ be too heavy. | won't | not will, isn't will | negative prediction: won't.
g My idea ___ make school bags lighter. | will | wills, is will | will + verb.
A Kim's bright idea | In the Tech Tower's Ideas Room, Kim presents her invention to the explorers. Listen and put her talk in order.
a Teacher: Good afternoon. Today Kim is going to present her invention. Please listen carefully and think of a question to ask at the end.
a Kim: Thank you. Have you ever carried a heavy school bag on a hot day? My invention will solve that problem. It's called the Solar Rucksack.
a Kim: First, the design. The rucksack has small solar panels on the outside. They collect energy from the sun while you walk.
a Kim: Second, what it does. The energy powers two tiny wheels at the bottom, so on flat ground the bag will roll beside you. It will also charge your phone.
a Kim: Finally, why it's important. I think it will protect children's backs, and it won't use any electricity from the city, so it will help the environment. Thank you. Any questions?
a Leo: Will it work on a cloudy day?
a Kim: Yes, it will. The battery stores energy for two days.
l What problem will Kim's invention solve? | carrying heavy school bags | losing your phone, getting lost | Have you ever carried a heavy school bag on a hot day?
l What is on the outside of the rucksack? | solar panels | wheels, lights | small solar panels on the outside
l What does the energy power? | two tiny wheels | a fan, a radio | powers two tiny wheels at the bottom
l Why will the rucksack help the environment? | It won't use electricity from the city. | It is made of paper., It collects waste. | it won't use any electricity from the city
l What does Leo ask about? | a cloudy day | the price, the colour | Will it work on a cloudy day?
l In what order does Kim give her talk? | the problem, the design, what it does, why it is important | the price, the colour, the design, the problem | First, the design ... Second, what it does ... Finally
T The Ideas Room board | predictions board
> On the wall of the Ideas Room, explorers have written their predictions for the year 2050.
> 'Cars won't need drivers. They will take you to school while you read.' – Sami
> 'I think people will grow vegetables on the roofs of every building.' – Ella
> 'Robots will probably clean our streets at night, but they won't replace teachers.' – Kwame
> 'Plastic bags will definitely disappear. Shops will use bags that you can eat!' – Noor
> At the bottom, in Professor Quill's handwriting: 'The best inventions start with a problem. Find one, and you will find the next door.'
q Who thinks cars won't need drivers? | Sami | Ella, Noor | 'Cars won't need drivers.' – Sami
q Where will people grow vegetables, according to Ella? | on the roofs of buildings | in space, under the sea | on the roofs of every building
q What won't robots replace, according to Kwame? | teachers | street cleaners, drivers | they won't replace teachers
q How sure is Noor about her prediction? | very sure | not sure at all, a little sure | definitely
q What does Professor Quill say the best inventions start with? | a problem | a robot, a drawing | The best inventions start with a problem.
t Kwame is completely sure about robots cleaning streets. | F | He says probably.
t All the predictions use will or won't. | T | That is how we make predictions.
t Noor thinks shops will use bags you can eat. | T | bags that you can eat
o This invention will save energy.
o It probably won't be expensive.
o I think people will love it.
o Will it work in the rain?
s invention | invension, invenshun
s prediction | predicsion, pridiction
s environment | enviroment, environmant
s probably | probly, probabley
s solar | soler, sollar
P Plan a presentation about your own idea for an invention. Say what problem it solves, how it works, and what you think will happen when people use it. Use will and won't at least three times. | the explorers in the Ideas Room | to persuade them that your idea is useful | 5-8 | 50
p explains the problem | problem; have you ever; difficult; hard; too
p explains how it works | it has; works; uses; powered; panel; button; sensor; wheels; app
p makes predictions with will or won't | \\b(will|won.t|'ll)\\b
p uses order words for the talk | first; second; then; finally; to sum up
M Have you ever forgotten to water your plants? My invention will solve that problem. First, it is a small pot with a sensor in the soil. When the soil is dry, the pot will water the plant from a tank. Second, it will send a message to your phone when the tank is empty. Finally, I think it will save a lot of water, and plants won't die when you go on holiday.

L 4.4 | Changing the world | Write a persuasive essay about an important invention, giving opinions and reasons.
W persuade | to make someone agree with you | 🗣️
W essay | a short piece of writing about one subject | 📝
W opinion | what you think about something | 💭
W revolutionary | changing things completely | 🔄
W communicate | to share information with other people | 💬
W furthermore | also; and more importantly | ➕
W conclusion | the end part of an essay | 🏁
W argument | a reason that supports an opinion | ⚖️
G Opinions and reasons in a persuasive essay | Start with your opinion (In my opinion, I strongly believe). Give reasons in order (Firstly, Secondly, Furthermore) with examples (For example). End with a conclusion (To conclude, That is why). | In my opinion, the printing press changed the world. / Firstly, it made books cheaper. / To conclude, ...
g ___ my opinion, the wheel is the most important invention. | In | On, At | In my opinion.
g ___, it made travel faster. | Firstly | First of, Firstly of | Firstly = the first reason.
g ___, it helped farmers carry food. | Furthermore | However, Unless | Furthermore adds another reason.
g I strongly ___ that the internet changed everything. | believe | believes, believing | I + believe.
g ___ example, doctors use it to share information. | For | As, By | For example.
g ___ conclude, it is the most important invention. | To | For, At | To conclude.
g Some people think the car is more important. ___, I disagree. | However | Furthermore, Firstly | contrast: However.
g This is ___ it changed the world. | why | because, that is | That is why.
g It made life ___ for millions of people. | easier | more easy, easiest | comparative: easier.
T The most important invention | persuasive essay
> Hassan's essay won the Tech Tower writing prize. It is printed on the wall.
> In my opinion, the most important invention in history is the printing press. Before it, every book was copied by hand, so books were rare and expensive.
> Firstly, the printing press made books cheaper. For example, in the fifteenth century one press could print as many pages in a day as a writer could copy in a year. Suddenly, ordinary people could own books.
> Furthermore, it helped ideas travel. Scientists in different countries could read each other's work and build new ideas together.
> Some people think the internet is more important. However, without printed books, there would be no schools for everyone, and nobody would have invented the internet.
> To conclude, I strongly believe the printing press changed the world, because it gave knowledge to everyone.
q What is Hassan's opinion? | The printing press is the most important invention. | The internet is the most important invention., The car changed the world. | In my opinion, the most important invention in history is the printing press.
q How were books made before the printing press? | copied by hand | printed by machines, typed | every book was copied by hand
q What is Hassan's first reason? | It made books cheaper. | It helped ideas travel., It created the internet. | Firstly, the printing press made books cheaper.
q What example does he give? | One press printed in a day what a writer copied in a year. | Books became heavier., Computers printed faster. | For example, in the fifteenth century...
q What opinion does Hassan argue against? | that the internet is more important | that books are expensive, that schools are useless | Some people think the internet is more important. However...
q How does the essay end? | with a conclusion that repeats his opinion | with a question, with a joke | To conclude, I strongly believe...
t Hassan gives his opinion in the first paragraph. | T | He states it at the start.
t He uses 'Furthermore' to add a second reason. | T | Furthermore, it helped ideas travel.
t Hassan agrees that the internet is more important. | F | He disagrees with that opinion.
o In my opinion, the wheel changed the world.
o Firstly, it made travel faster.
o To conclude, it is the most important invention.
o For example, farmers used it to carry food.
s persuade | persuaid, perswade
s opinion | opinnion, opinon
s furthermore | furthurmore, furthermor
s conclusion | conclusian, conclution
s revolutionary | revolutionery, revolusionary
P Write a persuasive essay: what is the most important invention of all time? Give your opinion, at least two reasons with an example, one opposite opinion with However, and a conclusion. | readers of the Tech Tower writing wall | to persuade them to agree with you | 6-10 | 70
p states an opinion at the start | in my opinion; i (strongly )?believe; i think; the most important
p gives reasons in order | firstly; secondly; first of all; furthermore; another reason; also
p gives an example | for example; for instance; such as
p answers an opposite opinion | however; some people; although
p ends with a conclusion | to conclude; in conclusion; that is why; to sum up
M In my opinion, the most important invention of all time is the vaccine. Firstly, vaccines protect people from dangerous diseases. For example, smallpox killed millions of people, but vaccines made it disappear. Furthermore, vaccines help whole communities, because sick people cannot pass the disease on. Some people think the computer is more important. However, a computer cannot keep you alive. To conclude, I strongly believe vaccines have changed the world more than any other invention.

L 4.5 | Start small, think big | Read a story about a young inventor and use multi-word verbs.
W multi-word verb | a verb with two or three parts, like give up | 🔗
W give up | to stop trying | 🏳️
W come up with | to think of an idea | 💡
W find out | to discover information | 🔎
W set up | to start something, like a club or a business | 🏗️
W run out of | to have no more of something | 🫙
W carry on | to continue | ▶️
W turn into | to become something different | 🔄
G Multi-word verbs | A multi-word verb is a verb + a small word (up, out, on, into). Together they have a new meaning: give up = stop trying, find out = discover. | She came up with an idea. / They ran out of money. / Don't give up!
g She ___ up with a clever idea. | came | went, took | come up with = think of.
g Don't give ___! You can do it. | up | out, on | give up = stop trying.
g We ran ___ of batteries. | out | up, on | run out of = have no more.
g He wanted to find ___ how the machine worked. | out | up, on | find out = discover.
g They set ___ a repair club at school. | up | out, on | set up = start.
g She carried ___ working until midnight. | on | up, out | carry on = continue.
g The small shop turned ___ a big company. | into | up, out | turn into = become.
g When the power went off, we ___ out of light. | ran | run, runned | past of run: ran.
g He ___ up after the third try. | gave | give, gived | past of give: gave.
T The lamp girl | story
> In Amara's village, the electricity often went off at night. When it did, her little brother could not do his homework, and her mother had to buy expensive candles.
> One evening, when they ran out of candles again, Amara decided to do something. She wanted to find out how a lamp could work without the city's electricity.
> At first, nothing worked. Her first lamp, made from an old torch and a broken solar panel, gave light for only five minutes. Her friends laughed. 'Give up, Amara,' they said. 'It's impossible.'
> But she carried on. She borrowed books from the school library and came up with a new design: a plastic bottle filled with water, which spread the light from a tiny bulb across the whole room.
> It worked. Soon her neighbours wanted one too. With her teacher's help, Amara set up a small workshop after school. A year later, her small idea had turned into a business that lit up two hundred homes.
q Why did Amara's brother have problems with homework? | The electricity often went off at night. | He had no books., He was too tired. | the electricity often went off at night
q What made Amara decide to act? | They ran out of candles again. | Her teacher asked her., She saw a lamp on TV. | when they ran out of candles again
q How long did her first lamp work? | five minutes | five hours, all night | gave light for only five minutes
q How did her friends react? | They laughed and told her to give up. | They helped her., They bought a lamp. | Her friends laughed.
q What was special about the new design? | A bottle of water spread the light across the room. | It used candles., It was very big. | a plastic bottle filled with water
q What did Amara set up? | a small workshop after school | a school club for football, a shop for candles | Amara set up a small workshop after school
q What is the message of the story? | A small idea can grow if you don't give up. | Never listen to friends., Electricity is dangerous. | her small idea had turned into a business
t Amara gave up after her first lamp failed. | F | She carried on.
t The library books helped her come up with a new design. | T | She borrowed books and came up with a new design.
t In the end, the lamps lit up two hundred homes. | T | That is the last sentence.
o She came up with a new design.
o They ran out of candles again.
o Don't give up!
o Her idea turned into a business.
s workshop | workshopp, wurkshop
s borrowed | borowed, borrowd
s impossible | imposible, impossibel
s neighbours | neighbors, nieghbours
s electricity | electrisity, electricty
P Write the next part of Amara's story, or a short story about another young inventor. Use at least three multi-word verbs, such as give up, find out, come up with, run out of, carry on or set up. | readers of the Tech Tower story wall | to entertain them and show how a small idea grows | 6-9 | 70
p uses a multi-word verb | gave up|give up|giving up; came up with|come up with; found out|find out; ran out|run out; carried on|carry on; set up|sets up; turned into|turn into
p uses a second multi-word verb | gave up|give up|carried on|carry on|set up|turned into|found out|came up with|ran out
p tells events in the past | \\b\\w+ed\\b; \\b(was|were|had|made|said|went|came|began|took)\\b
p includes a problem and how it was solved | problem; but; however; at first; finally; in the end; worked
M A year after the lamps, Amara found out that many families in the next village had no clean water. At first she did not know what to do. Then she came up with an idea: a filter made from sand and charcoal. The first filters broke, but she carried on. She set up a team of five friends, and they ran out of money twice. In the end, their filters gave clean water to the whole village.

L 4.6 | Gadget of the future | Write a description of an invented gadget, using the present simple, will and opinion language.
W feature | an important part of a device | ⭐
W waterproof | not letting water in | 💧
W portable | easy to carry | 🎒
W user | a person who uses something | 🧑
W recharge | to fill a battery with electricity again | 🔌
W voice control | using your voice to tell a machine what to do | 🎤
W price | how much money something costs | 🏷️
W review | a piece of writing that gives an opinion about something | ⭐
G Describing a product | Use the present simple for what it is and does (It has, It weighs). Use will for what it will do for the user. Add an opinion with I think or In my opinion. | It has a waterproof screen. / It will help you find your keys. / In my opinion, every family needs one.
g It ___ two cameras and a speaker. | has | have, is | it + has.
g It ___ only 200 grams. | weighs | weigh, is weigh | it + weighs.
g This gadget ___ make your mornings easier. | will | wills, is | will + verb.
g You can control it ___ your voice. | with | by the, from | control with your voice.
g It is ___ enough to carry in your pocket. | small | smaller, smallest | small enough to.
g In my opinion, it ___ worth the price. | is | are, be | it + is.
g Users ___ need to charge it every week. | won't | doesn't will, aren't | will not = won't.
g It ___ light up when someone rings the bell. | will | wills, does | will + verb.
g The battery ___ for three days. | lasts | last, lasting | it + lasts.
T The Finder Band | product page
> On the top floor of the Tech Tower, Leo and Noor find a screen with a product page. It is their final test.
> THE FINDER BAND – never lose anything again!
> What is it? A soft, waterproof band that you wear on your wrist. It weighs only 30 grams.
> What does it do? Put tiny stickers on your keys, your bag and your water bottle. When you lose one, say 'Find my keys!' and the band will point to them and beep.
> Battery: it recharges in the sun and lasts for a week.
> Price: 25 dollars.
> Our opinion: The Finder Band is simple, portable and clever. It won't make you tidier, but it will save you a lot of time.
> Under the page, the last piece of Professor Quill's map is glowing. The Tech Tower is complete!
q What is the Finder Band? | a waterproof band you wear on your wrist | a robot, a phone | a soft, waterproof band that you wear on your wrist
q How heavy is it? | 30 grams | 300 grams, 3 kilograms | It weighs only 30 grams.
q How do you use it to find your keys? | You say 'Find my keys!' and it points and beeps. | You shake it., You open an app. | say 'Find my keys!'
q How does it recharge? | in the sun | with a cable, with batteries | it recharges in the sun
q What will it not do? | make you tidier | save you time, find your bag | It won't make you tidier
q What do Leo and Noor find under the page? | the last piece of the map | a gadget, a robot | the last piece of Professor Quill's map
t The band needs a new battery every day. | F | It lasts for a week.
t The product page ends with an opinion. | T | Our opinion: ...
t The page uses will to say what the band will do for the user. | T | it will save you a lot of time
o It has a waterproof screen.
o It will help you find your keys.
o In my opinion, every family needs one.
o The battery lasts for a week.
s waterproof | waterprof, waterpruf
s portable | portabel, portible
s feature | feture, featur
s recharge | richarge, recharje
s review | reveiw, reviw
P Invent a gadget of the future and write its product page. Say what it is, what it does, one or two features, the battery or price, and your opinion. Use the present simple and will. | visitors to the top of the Tech Tower | to make them want your gadget | 5-8 | 55
p says what the gadget is | it is; it's; a small; a band; a machine; a device; a robot; a pen; a bag
p uses the present simple for facts | \\b(has|weighs|lasts|costs|uses|works|comes)\\b
p says what it will do for the user | \\b(will|won.t|'ll)\\b
p gives a feature, battery or price | battery; price; dollars; costs; waterproof; portable; screen; sensor; voice
p gives an opinion | in my opinion; i think; our opinion; i believe; best
M THE HOMEWORK HELPER PEN. It is a pen that reads your handwriting. It has a tiny camera and a speaker. When you make a spelling mistake, it will vibrate gently. The battery lasts for a month and it costs 15 dollars. In my opinion, it is the best pen for students, because it will help you learn from your mistakes.
""")),
("Money", "Listening, reading and writing", "Spending and saving, running a small business, sharing ideas for spending, pocket money and a story about a rich boy.", parse("""
L 5.1 | Spend or save? | Follow a discussion about spending money and compare actions with comparative adverbs.
W save | to keep money so you can use it later | 🐷
W spend | to use money to buy things | 💸
W afford | to have enough money to buy something | 💰
W bargain | something you buy for a lower price than usual | 🏷️
W pocket money | money that parents give children regularly | 🪙
W budget | a plan for how to spend your money | 📒
W quality | how good something is | ✅
W last | to stay in good condition | ⏳
G Comparative adverbs | Adverbs describe how we do something. To compare, add -er to short adverbs (faster, longer, harder) or use more / less + adverb (more quickly, more carefully). Irregular: well - better, badly - worse. | I spend money more quickly than I save it. / Good shoes last longer. / She chooses better than me.
g Expensive shoes usually last ___ than cheap ones. | longer | more long, longest | short adverb: long - longer.
g I spend money ___ than I can save it. | more quickly | quicklier, more quick | -ly adverb: more quickly.
g If you buy it yourself, you look after it ___. | more carefully | carefuller, most carefully | more + adverb.
g My sister saves ___ than I do. | better | gooder, more good | well - better.
g He shops ___ than his brother. | less often | less oftener, fewer often | less + adverb.
g You will save money ___ if you make a budget. | more easily | easier more, most easy | more + adverb.
g Cheap trainers broke ___ than mine. | faster | more fast, fastest | short adverb: fast - faster.
g I did ___ in the money quiz than last time. | worse | badder, more bad | badly - worse.
g She thinks ___ before she buys something. | more carefully | carefully more, more careful | more + -ly adverb.
A The trainers question | In the Market Square of the Future City, three friends try a money quiz. Question 4: would you buy expensive trainers, or cheap trainers and save the rest?
a Zara: I'd buy the expensive ones. Good trainers last longer, so in the end you save money.
a Ben: Maybe, but I grow so fast. My feet get bigger more quickly than my trainers wear out! I'd buy cheap ones and save the rest.
a Zara: But cheap ones can hurt your feet. When I play football, I run faster in good shoes.
a Ben: OK, that's true for sport. But for school, I don't need the best quality. I'd rather save for something special, like a camera.
a Mia: I agree with both of you. If I paid for them myself, I'd look after them more carefully, whatever the price.
a Zara: So, what's the answer? Let's write: it depends what you need them for.
l Why does Zara want expensive trainers? | They last longer. | They look cooler., They are a bargain. | Good trainers last longer
l Why doesn't Ben want expensive trainers? | His feet grow quickly. | He doesn't like sport., He has no money. | My feet get bigger more quickly than my trainers wear out
l What does Ben want to save for? | a camera | a phone, a bike | I'd rather save for something special, like a camera.
l What does Mia say about paying for things yourself? | You look after them more carefully. | You buy cheaper things., You spend more quickly. | I'd look after them more carefully
l What answer do they agree on? | It depends what you need them for. | Always buy cheap trainers., Always buy expensive trainers. | it depends what you need them for
T The Market Square money quiz | quiz
> The Market Square has a big screen with a money quiz. Every explorer must answer before the stalls open.
> 1. You get 20 dollars for your birthday. Do you spend it quickly, or save some for later?
> 2. Your headphones break. Do you buy the cheapest pair, or save for a better pair that will last longer?
> 3. You see a bargain: a game is half price, but you don't really need it. Do you buy it?
> 4. You have 10 dollars left at the end of the month. Do you spend it, give some to a charity, or keep it?
> Result: Mostly SAVE? You plan more carefully than most people. Mostly SPEND? You enjoy life, but make a budget. A mix? You choose wisely!
> Under the results, a stall keeper hands Noor a coin with a number on it: the next clue.
q When must explorers answer the quiz? | before the stalls open | after shopping, at night | before the stalls open
q In question 2, why might you save for a better pair? | It will last longer. | It is cheaper., It looks the same. | a better pair that will last longer
q What is the problem with the bargain in question 3? | You don't really need it. | It is too expensive., It is broken. | you don't really need it
q What does 'Mostly SPEND' tell you to do? | make a budget | stop buying things, save everything | You enjoy life, but make a budget.
q What does the stall keeper give Noor? | a coin with a number | a camera, a map | a coin with a number on it
t Question 4 gives three choices. | T | spend, give to charity or keep.
t The quiz says that saving people plan less carefully. | F | They plan more carefully.
t 'Save for a better pair that will last longer' uses a comparative adverb. | T | longer.
o Good trainers last longer.
o I spend money more quickly than I save it.
o She looks after her things more carefully.
o It depends what you need them for.
s budget | budjet, buget
s bargain | bargin, bargian
s afford | aford, affourd
s quality | qualitty, kwality
s pocket | pockit, poket
P Answer one question from the money quiz in a short paragraph. Give your choice, two reasons, and use at least two comparative adverbs (longer, more carefully, more quickly, better). | the Market Square quiz board | to explain your choice about spending or saving | 4-6 | 40
p gives a clear choice | i would; i'd; i will; i choose; i prefer; i would rather; i'd rather
p uses a comparative adverb | longer; faster; better; worse; more (quickly|carefully|easily|slowly|often); less (often|quickly)
p gives a reason | because; \\bso\\b
p mentions money words | save; spend; budget; bargain; afford; price; money; cost
M I would save for the better headphones. Cheap headphones break faster, so I would need to buy them again. Good ones last longer and sound better. Also, if I wait and save, I will choose more carefully. I can afford them in two months if I save my pocket money.

L 5.2 | The brownie business | Work out costs and profit for a small business and use quantifiers.
W entrepreneur | a person who starts a business | 🧑‍💼
W ingredients | the foods you mix to make something | 🥣
W cost | the money you pay to make or buy something | 🧾
W profit | the money you make after paying all the costs | 📈
W charity | an organisation that helps people in need | 💝
W total | the amount when everything is added together | ➕
W per | for each | ✖️
W raise money | to collect money for a good cause | 🎗️
G Quantifiers | With countable nouns use many, a few, a lot of, enough. With uncountable nouns use much, a little, a lot of, enough. Use some in positive sentences and any in questions and negatives. | We need a few eggs. / There isn't much flour. / Have we got enough sugar?
g We need ___ eggs: only three. | a few | a little, much | countable, small number: a few.
g There isn't ___ butter left. | much | many, a few | uncountable + negative: much.
g How ___ bags do we need? | many | much, little | countable question: many.
g Add ___ salt, just a pinch. | a little | a few, many | uncountable, small amount: a little.
g Have we got ___ chocolate? | any | some of, a few | question: any.
g We sold ___ brownies – almost two hundred! | a lot of | a little, much | large number: a lot of.
g Is there ___ money to buy more paper bags? | enough | many, a few | enough = as much as we need.
g We have ___ sugar, so we can start. | some | any, many | positive sentence: some.
g How ___ does one egg cost? | much | many, few | price question: How much.
T The brownie stall | business plan
> Two explorers, Ana and Kofi, want to raise money for an animal charity. They decide to sell brownies at the Market Square.
> To make 100 brownies they need: 16 eggs (2.50 dollars), 1 kilogram of flour (1.50 dollars), 2 kilograms of sugar (3 dollars), 1 kilogram of chocolate (8 dollars) and 100 paper bags (5 dollars). The total cost is 20 dollars.
> They sell each brownie for 50 cents. If they sell all 100, they will get 50 dollars. That is a profit of 30 dollars.
> On market day they sell all the brownies in two hours! There aren't any left for the explorers who arrive late. So the next week they make twice as many.
> 'We didn't have enough brownies,' laughs Kofi. 'That's a good problem for a business to have.'
q Why are Ana and Kofi selling brownies? | to raise money for an animal charity | to buy a game, to pay for school | to raise money for an animal charity
q What is the total cost of 100 brownies? | 20 dollars | 50 dollars, 30 dollars | The total cost is 20 dollars.
q How much is one brownie? | 50 cents | 1 dollar, 20 cents | They sell each brownie for 50 cents.
q What is their profit for 100 brownies? | 30 dollars | 50 dollars, 20 dollars | That is a profit of 30 dollars.
q Which ingredient costs the most? | chocolate | eggs, flour | 1 kilogram of chocolate (8 dollars)
q What do they do the next week? | make twice as many brownies | sell them more expensively, close the stall | they make twice as many
t They sold all the brownies in two hours. | T | in two hours
t There were a few brownies left at the end. | F | There aren't any left.
t Profit = money from sales minus costs. | T | 50 - 20 = 30 dollars.
o We need a few more eggs.
o There isn't much flour left.
o Have we got enough paper bags?
o They made a profit of thirty dollars.
s entrepreneur | entrepreneure, entreprenur
s ingredients | ingrediants, ingredience
s profit | proffit, profitt
s charity | charaty, charitty
s business | buisness, bussiness
P Plan a stall to raise money for a charity. Write what you will sell, what you need (use quantifiers), the total cost, the price, and the profit if you sell everything. | the Market Square organisers | to get a place for your stall | 5-8 | 50
p names the charity or the product | charity; sell; lemonade; cookies; cakes; bracelets; cards; brownies; plants; juice
p uses quantifiers | a few; a little; much; many; a lot of; enough; some; any
p gives costs or a price with numbers | \\d
p says the profit | profit; make; earn; raise
M We will sell lemonade to raise money for the children's hospital. We need a lot of lemons, a little sugar, some water and 50 paper cups. The total cost is 10 dollars. We will sell each cup for 50 cents. If we sell all 50 cups, we will get 25 dollars, so our profit will be 15 dollars. We think there will be enough lemonade for a hot afternoon.

L 5.3 | Spending plans | Follow a group discussion, make suggestions and respond to other people's ideas.
W suggestion | an idea you offer to other people | 💡
W vote | to choose by putting up your hand or writing your choice | 🗳️
W fair | right and equal for everyone | ⚖️
W equipment | the things you need for an activity | 🎒
W share | to use or have something together | 🤝
W agree | to have the same opinion | ✅
W disagree | to have a different opinion | ❌
W compromise | an agreement where everyone gets part of what they want | 🧩
G Making and answering suggestions | Suggest: Why don't we + verb? How about + -ing? I think we should + verb. Agree: That's a great idea. Disagree politely: That's a good idea, but... | Why don't we buy books? / How about spending it on plants? / That's a good idea, but it's too expensive.
g Why don't we ___ a garden? | make | making, to make | Why don't we + verb.
g How about ___ new footballs? | buying | buy, to buy | How about + -ing.
g I think we ___ spend it on the library. | should | shoulds, should to | should + verb.
g That's a good idea, ___ it costs too much. | but | so, because | polite disagreement: but.
g ___ don't we ask the teacher? | Why | What, How | Why don't we...?
g How about ___ a vote? | having | have, to have | How about + -ing.
g I ___ with you. Let's do it. | agree | agrees, am agree | I + agree.
g Let's ___ the money between two ideas. | share | sharing, to share | Let's + verb.
g ___ we could use a small amount for paint? | Maybe | May, Might | Maybe + we could...
A The 825 dollars | The Market Square has given 825 dollars to the explorers' class. The class discusses how to spend it.
a Teacher: We've got 825 dollars to spend on something for everyone. I'd like to hear your ideas.
a Omar: Why don't we spend it on new sports equipment? Our footballs are old and two of them are flat.
a Lina: That's a good idea, but only some people play football. How about buying books for the reading corner? Everyone can use them.
a Sam: I think we should make a garden on the roof. We could grow vegetables and sell them.
a Lina: I like that, but a garden needs a lot of work in the holidays. Who will water it?
a Omar: Maybe we could use a small amount for footballs and the rest for books. That's fair for everyone.
a Teacher: A compromise! Let's vote. Hands up for Omar's plan... That's twenty out of twenty-eight. The plan is agreed.
l How much money does the class have? | 825 dollars | 285 dollars, 82 dollars | We've got 825 dollars
l What is wrong with the old footballs? | Two of them are flat. | They are lost., They are too small. | two of them are flat
l Why does Lina prefer books? | Everyone can use them. | They are cheaper., She doesn't like sport. | Everyone can use them.
l What problem does Lina see with the garden? | Nobody will water it in the holidays. | It is too small., Vegetables are expensive. | Who will water it?
l What is Omar's final suggestion? | some money for footballs and the rest for books | all the money for a garden, all the money for books | a small amount for footballs and the rest for books
l How many students vote for Omar's plan? | twenty | twenty-eight, eight | twenty out of twenty-eight
T How to have a good discussion | guide
> Before the vote, the class reads a guide on the wall of the Market Square meeting room.
> 1. Listen to every idea before you give your own.
> 2. Introduce your idea clearly: 'I think we should...', 'Why don't we...?'
> 3. When you disagree, be polite. Say what is good about the idea first: 'That's a good idea, but...'
> 4. Give a reason for every opinion.
> 5. Look for a compromise, so that everyone gets something.
> 6. When you have talked enough, vote.
> At the end of the guide, Professor Quill has written: 'A group that listens is richer than a group with money.'
q What should you do before giving your own idea? | listen to every idea | vote, leave the room | Listen to every idea before you give your own.
q How should you start when you disagree? | say what is good about the idea | say 'No!', change the subject | Say what is good about the idea first
q What must every opinion have? | a reason | a number, a picture | Give a reason for every opinion.
q What is a compromise? | an agreement where everyone gets something | a vote, an argument | so that everyone gets something
q What does Professor Quill say is richer than money? | a group that listens | a big bank, a new garden | A group that listens is richer than a group with money.
t The guide says you should vote first. | F | You vote at the end.
t 'That's a good idea, but...' is a polite way to disagree. | T | Rule 3.
t The guide has six rules. | T | 1 to 6.
o Why don't we buy new books?
o How about making a garden?
o That's a good idea, but it costs too much.
o I think we should vote.
s suggestion | sugestion, suggesion
s compromise | compromize, comprimise
s equipment | equipmant, ekwipment
s disagree | dissagree, disagre
s fair | fare, faire
P Your class has 500 dollars to spend on something for everyone. Write what you would say in the discussion: make a suggestion with a reason, answer one other idea politely, and suggest a compromise. | your classmates in the discussion | to help the class agree on a plan | 5-7 | 45
p makes a suggestion | why don't we; how about; i think we should; let's; maybe we could
p gives a reason | because; \\bso\\b; everyone
p answers another idea politely | good idea, but; i like that, but; i agree; that's true, but
p suggests a compromise or a vote | compromise; some of the money; the rest; both; share; vote; half
M I think we should buy plants for the classroom, because they make the air cleaner and everyone can enjoy them. Sam wants new tablets. That's a good idea, but tablets are very expensive and they break easily. Why don't we use half of the money for plants and the rest for two new tablets? Then everyone gets something. Let's vote.

L 5.4 | Should children get pocket money? | Read a discussion essay and write one with points for and against, using reflexive pronouns.
W discussion essay | an essay that gives points for and against | ⚖️
W for | supporting an idea | 👍
W against | not supporting an idea | 👎
W responsible | able to make good choices on your own | 🧑‍⚖️
W independent | able to do things without help | 🦅
W chores | small jobs at home, like washing up | 🧹
W earn | to get money for work | 💵
W balance | a fair mix of two things | ⚖️
G Reflexive pronouns | Use myself, yourself, himself, herself, itself, ourselves, yourselves, themselves when the subject and object are the same person, or to say 'without help'. | I bought it myself. / Children can learn to look after themselves. / She taught herself to save.
g I bought my bike ___. | myself | me, mine | I ... myself.
g Children learn to look after ___. | themselves | theirselves, them | children ... themselves.
g She taught ___ to make a budget. | herself | her, hers | she ... herself.
g We organised the sale ___. | ourselves | ourself, us | we ... ourselves.
g Did you make this card ___? | yourself | you, yourselves self | you (one person) ... yourself.
g He paid for the ticket ___. | himself | hisself, him | he ... himself.
g ___ the other hand, money can cause arguments. | On | In, At | On the other hand.
g Some people argue ___ children should earn money. | that | what, than | argue that...
g ___ conclusion, a small amount is a good idea. | In | On, At | In conclusion.
T Pocket money: yes or no? | discussion essay
> In the Market Square library, Noor reads an essay by a girl called Rita.
> Many children get pocket money every week, but should they? There are good arguments on both sides.
> On the one hand, pocket money helps children to become responsible. When you have to pay for things yourself, you learn to make a budget and save. Children who earn their money by doing chores also learn that money comes from work.
> On the other hand, some people argue that pocket money makes children want to buy more things. Not every family can afford it, and children may compare themselves with friends who get more.
> In conclusion, I believe a small amount of pocket money is a good idea, as long as children learn to look after it themselves. The most important thing is to find a balance.
q What is the essay about? | whether children should get pocket money | how to spend money on holiday, how banks work | Many children get pocket money every week, but should they?
q What is one argument for pocket money? | It helps children become responsible. | It makes children rich., Parents don't need to work. | pocket money helps children to become responsible
q What do children learn from doing chores for money? | Money comes from work. | Chores are boring., Money grows on trees. | money comes from work
q What is one argument against? | It can make children want to buy more things. | It is too heavy., It is not real money. | makes children want to buy more things
q What is Rita's conclusion? | A small amount is a good idea if children look after it themselves. | Children should never get money., Children should get a lot. | a small amount of pocket money is a good idea
q Where does Rita give her own opinion? | in the conclusion | in the first paragraph, nowhere | In conclusion, I believe...
t The essay only gives arguments for pocket money. | F | It gives both sides.
t 'On the other hand' introduces the arguments against. | T | It shows the other side.
t 'Look after it themselves' uses a reflexive pronoun. | T | themselves.
o Children can look after themselves.
o On the other hand, not every family can afford it.
o I bought it myself.
o In conclusion, a balance is important.
s responsible | responsable, responsibel
s independent | independant, indipendent
s themselves | themselfs, theirselves
s against | agianst, aganst
s conclusion | conclusian, conclution
P Write a discussion essay: should children get pocket money, or another question of your choice (Should children have phones? Should homework be banned?). Write an introduction, one paragraph for, one against, and a conclusion with your opinion. | readers of the Market Square library | to show both sides fairly before giving your opinion | 7-10 | 80
p introduces the question | should; question; many children; some people; both sides
p gives a point for | on the one hand; one advantage; firstly; for example; helps
p gives a point against | on the other hand; however; some people argue; disadvantage
p ends with a conclusion and an opinion | in conclusion; to conclude; i believe; i think
p uses a reflexive pronoun | myself; yourself; himself; herself; itself; ourselves; yourselves; themselves
M Should children have their own phones? Many parents ask themselves this question. On the one hand, a phone helps children to stay safe, because they can call their family. It also helps them to organise themselves and do research for school. On the other hand, some people argue that phones take time away from sport and sleep. Children may also spend too much money on games. In conclusion, I believe children over ten can have a phone, as long as the family agrees on clear rules.

L 5.5 | The richest boy in the city | Read a story about a rich boy and understand characters' feelings from clues.
W billionaire | a person who has a thousand million dollars | 🤑
W spoilt | having too many things, so you are not happy with what you have | 🎁
W lonely | sad because you have no friends to be with | 😔
W envy | wanting what another person has | 😒
W genuine | real and honest | 💯
W brag | to talk proudly about what you have | 🦚
W generous | happy to give things to other people | 🎀
W homemade | made at home, not bought in a shop | 🖍️
G Showing feelings without naming them | Writers often show a feeling through actions and words instead of saying it. Look for clues: what does the character do, say or not say? | He stared at the floor. (sad or ashamed) / She grinned from ear to ear. (very happy)
g He stared at the floor and said nothing. He ___ felt ashamed. | probably | never, yet | a likely inference: probably.
g Her eyes ___ with tears. She was upset. | filled | full, filling | past simple: filled.
g He bragged ___ his new watch. | about | for, of to | brag about something.
g She was ___ to everyone and shared her lunch. | generous | spoilt, lonely | sharing = generous.
g ___ he had everything, he wasn't happy. | Although | Because, So | contrast: Although.
g Everyone left, so he felt ___. | lonely | generous, genuine | alone = lonely.
g The card was ___, not bought in a shop. | homemade | spoilt, genuine | made at home: homemade.
g They were ___ friends, not just friends of his money. | genuine | spoilt, envious | real = genuine.
g She grinned from ear ___ ear. | to | at, from | from ear to ear.
T The richest boy in the city | story
> Felix Gold had everything. He had a robot that tidied his room, a cinema in his basement and a gold-coloured scooter that could talk. His mother had invented the umbrella that folds itself, and she was the richest person in the Future City.
> For his eleventh birthday, Felix invited his whole class to a party. Every guest got a bag with a new game, a watch and a box of chocolates. All afternoon he bragged about the price of everything.
> The guests opened their bags, played on the giant slide and ate the cake. By five o'clock they had all gone. Nobody said goodbye. Felix sat on the stairs, surrounded by empty bags and wrapping paper.
> Then the doorbell rang. It was Bilal, a quiet boy from his class. He was holding a homemade card with a drawing of Felix on his scooter. 'Sorry I'm late,' he said. 'I had to help my dad at his shop.'
> Felix looked at the card for a long time. Then he looked at the mess. 'Everyone else has gone,' he said quietly.
> Bilal picked up a bag of rubbish. 'Then let's tidy up,' he said. 'Your robot can have the evening off.' For the first time that day, Felix laughed.
q What had Felix's mother invented? | an umbrella that folds itself | a talking scooter, a robot | the umbrella that folds itself
q What did every guest get? | a bag with a game, a watch and chocolates | a homemade card, a scooter | a new game, a watch and a box of chocolates
q What did Felix do all afternoon? | bragged about the price of everything | helped in the kitchen, played with Bilal | he bragged about the price of everything
q How did the guests leave? | Nobody said goodbye. | They thanked Felix., They stayed for dinner. | Nobody said goodbye.
q Why was Bilal late? | He had to help his dad at his shop. | He forgot the time., He was ill. | I had to help my dad at his shop.
q What was special about Bilal's present? | It was a homemade card. | It was very expensive., It was a robot. | a homemade card with a drawing of Felix
q Why did Felix laugh at the end? | He felt that Bilal was a genuine friend. | The robot fell over., The card was funny. | Bilal stays to help, which shows real friendship.
t The guests stayed because they liked Felix. | F | They left as soon as the fun was over.
t Felix sitting on the stairs among empty bags shows he felt lonely. | T | The story shows the feeling through the scene.
t The story says 'Felix felt lonely' in those words. | F | It shows the feeling through actions.
o Nobody said goodbye.
o He bragged about the price of everything.
o Bilal was holding a homemade card.
o For the first time that day, Felix laughed.
s billionaire | billionair, bilionaire
s generous | generus, genorous
s genuine | genuin, genuwine
s lonely | lonley, lonly
s homemade | homemaid, home-mad
P Write the next part of the story: what do Felix and Bilal do and say the next day at school? Show feelings through actions and words, not only by naming them. | readers of the Market Square story corner | to continue the story so it makes sense | 5-8 | 55
p continues with the two boys | bilal; felix
p shows a feeling through an action | looked; smiled; laughed; stared; grinned; shrugged; hugged; walked; cried; waved; blushed
p uses speech marks for dialogue | ['‘“"]
p gives an ending or a lesson | friend; money; again; from then on; the next day; in the end; together
M The next morning, Felix walked into the classroom with a small box. He did not brag about it. He went straight to Bilal's desk and blushed. 'I made it myself,' he said. Inside was a drawing of Bilal's shop, a bit messy but full of colour. Bilal grinned from ear to ear. 'Not bad for a billionaire,' he said. From then on, the two boys sat together every day.

L 5.6 | Market day report | Write a short report about a charity sale, using quantifiers, comparatives and money words.
W stall | a table where things are sold at a market | 🛒
W customers | people who buy things | 🧑‍🤝‍🧑
W sold out | with nothing left to sell | 🚫
W income | the money that comes in | 💵
W expenses | the money that goes out to pay for things | 🧾
W donate | to give money to a charity | 🎁
W successful | having a good result | 🏆
W target | the amount you hope to reach | 🎯
G Reporting results | Give the facts first, then the numbers, then compare and say how people felt. Use the past simple, quantifiers and comparatives. | We sold a lot of cards. / Our income was higher than last year. / We had a few cakes left.
g We sold ___ bracelets than cards. | more | most, many | comparative: more ... than.
g There ___ many customers in the morning. | were | was, are | past plural: were.
g Our income was ___ than our target. | higher | more high, highest | comparative: higher.
g We had ___ cakes left at the end, only two. | a few | a little, much | countable, small number: a few.
g The lemonade sold ___ quickly than the cookies. | more | most, much | more + adverb + than.
g We ___ all the money to the hospital. | donated | donate, have donate | past simple: donated.
g The cards were sold ___ by noon. | out | up, off | sold out.
g There wasn't ___ time to clean up. | much | many, a few | uncountable + negative: much.
g It was the ___ successful market day ever. | most | more, much | superlative: the most.
T The Market Square charity day | report
> On Saturday, six classes ran stalls in the Market Square to raise money for the city animal shelter.
> The cake stall was the busiest. It sold out by eleven o'clock, much more quickly than last year. The plant stall had fewer customers, but each plant was more expensive, so it still made a lot of money.
> The total income was 640 dollars. The expenses, for ingredients, cups and paint, were 140 dollars, so the profit was 500 dollars. That was 100 dollars more than our target.
> All the money was donated to the animal shelter. 'This is our most successful market day ever,' said the head teacher.
> As the stalls closed, a parrot from the shelter landed on Noor's shoulder with a rolled paper in its beak: the last piece of the Market Square map!
q What was the money raised for? | the city animal shelter | a new school, the market | to raise money for the city animal shelter
q Which stall was the busiest? | the cake stall | the plant stall, the lemonade stall | The cake stall was the busiest.
q How did the plant stall still make a lot of money? | Each plant was more expensive. | It had more customers., It sold out first. | each plant was more expensive
q What was the profit? | 500 dollars | 640 dollars, 140 dollars | the profit was 500 dollars
q How much more than the target did they make? | 100 dollars | 500 dollars, 40 dollars | 100 dollars more than our target
q What did the parrot bring? | the last piece of the map | a coin, a cake | the last piece of the Market Square map
t The cake stall sold out more quickly than last year. | T | much more quickly than last year
t The plant stall had more customers than the cake stall. | F | It had fewer customers.
t Profit = income minus expenses. | T | 640 - 140 = 500.
o The cake stall sold out by eleven.
o We had a few cakes left.
o Our income was higher than our target.
o All the money was donated.
s customers | costumers, customors
s income | incom, inncome
s expenses | expences, expensis
s donated | donnated, donatid
s successful | succesful, successfull
P Write a report about a charity sale or market day (real or imagined). Say what it was for, which stall did best, the income, expenses and profit, and how people felt. Use at least one comparative and one quantifier. | readers of the school newsletter | to tell them what happened and what the money did | 5-8 | 55
p says what the event was for | raise money; charity; for the; to help; shelter; hospital
p gives numbers for money | \\d
p uses money words | income; profit; expenses; target; cost; donated; dollars; raised
p uses a comparative | more; less; fewer; higher; lower; better; \\w+er than
p uses a quantifier | a few; a little; a lot of; many; much; enough; some; any
M Last Friday, our school held a market day to raise money for the children's hospital. The book stall was the most popular, and it sold a lot of books before lunch. The juice stall made more money than we expected because it was a hot day. Our income was 300 dollars and our expenses were 60 dollars, so the profit was 240 dollars. We had a few cookies left, so we shared them with the teachers. Everyone felt proud when we donated the money.
""")),
("Jobs", "Listening, reading and writing", "Why people do their jobs, designing a uniform, an astronaut interview, job adverts and a poem about the future.", parse("""
L 6.1 | How do you get a job? | Listen to people describing their jobs and use compound nouns and adjectives with prepositions.
W firefighter | a person whose job is to put out fires | 🧑‍🚒
W zookeeper | a person who looks after animals in a zoo | 🦒
W web designer | a person who plans and makes websites | 💻
W vet | a doctor for animals | 🐶
W chef | a cook in a restaurant | 👩‍🍳
W pilot | a person who flies a plane | 🧑‍✈️
W qualification | an exam or course you have passed | 🎓
W experience | knowledge you get from doing something | 🧭
G Adjectives + prepositions | Some adjectives are followed by a fixed preposition: good at, interested in, keen on, fascinated by, afraid of, proud of. After the preposition, use a noun or the -ing form. | She is good at drawing. / I'm interested in animals. / He is keen on cooking.
g She's very good ___ maths. | at | in, on | good at.
g I've always been interested ___ space. | in | at, of | interested in.
g He is keen ___ cooking for his family. | on | in, at | keen on.
g They are fascinated ___ volcanoes. | by | of, in | fascinated by.
g My brother is afraid ___ heights. | of | from, by | afraid of.
g I'm proud ___ my first job. | of | for, at | proud of.
g She is good at ___ with children. | working | work, to work | preposition + -ing.
g A ___ looks after the animals at the zoo. | zookeeper | firefighter, pilot | compound noun: zoo + keeper.
g He wanted to become a web ___. | designer | design, designing | web designer.
A How I got my job | On Work Street in the Future City, three people tell Noor and Leo how they got their jobs.
a Paula: I'm a firefighter. When I was a child, I was afraid of fire. Then a firefighter came to our school and showed us how to stay safe. I was fascinated by her calm voice. I trained for two years and passed some very hard physical tests.
a Jun: I'm a zookeeper. I've always been keen on animals. At sixteen I worked at the zoo every Saturday, cleaning the cages. That experience helped me get the job after I finished my qualification in animal care.
a Rosa: I'm a web designer. I wasn't very good at art at school, but I was really interested in computers. I made websites for my friends for free, and one day a company saw my work and offered me a job.
a Leo: So all three of you started with something you were interested in. That's our clue: start with what you love.
l What was Paula afraid of as a child? | fire | heights, animals | When I was a child, I was afraid of fire.
l Who made Paula want to be a firefighter? | a firefighter who visited her school | her father, a teacher | a firefighter came to our school
l What did Jun do at the zoo when he was sixteen? | cleaned the cages every Saturday | fed the lions, sold tickets | I worked at the zoo every Saturday, cleaning the cages.
l What helped Jun get the job? | his experience and his qualification | a lucky phone call, his website | That experience helped me get the job
l What was Rosa interested in at school? | computers | art, animals | I was really interested in computers.
l How did Rosa get her job? | A company saw websites she made for friends. | She won a competition., Her teacher called a company. | one day a company saw my work
T The job board | job board
> Halfway down Work Street is a board where people pin cards about their work.
> 'I'm a vet. You need to be good at science and kind to frightened animals. The best part? Seeing a sick dog run home again.'
> 'I'm a chef. I was keen on cooking from the age of seven. Now I start work at five in the morning, but I love feeding hungry people.'
> 'I'm a pilot. I was fascinated by planes as a child. You need a lot of training, but you see the sunrise above the clouds.'
> At the bottom of the board is a card with no job on it. It says: 'What are YOU good at? Write it here, and Work Street will show you the next clue.'
q What do vets need to be good at? | science | cooking, flying | You need to be good at science
q What is the best part of being a vet? | seeing a sick animal get better | working at night, earning money | Seeing a sick dog run home again.
q When does the chef start work? | at five in the morning | at five in the evening, at noon | Now I start work at five in the morning
q What does the pilot see? | the sunrise above the clouds | the sea, the stars at night | you see the sunrise above the clouds
q What does the last card ask? | What are you good at? | What is your favourite food?, Where do you live? | What are YOU good at?
t The chef became interested in cooking as an adult. | F | from the age of seven
t Every card says what you need for the job. | T | good at science, keen on cooking, a lot of training
t 'Fascinated by planes' uses an adjective + preposition. | T | fascinated by.
o She is good at science.
o I've always been interested in animals.
o He was keen on cooking.
o A zookeeper looks after animals.
s firefighter | firefigher, fire-fiter
s qualification | qualificasion, qualifacation
s experience | experiance, expirience
s designer | desiner, designor
s interested | intrested, interrested
P Write a card for the Work Street job board about a job you would like to do. Say what the job is, what you are good at or interested in, and why you would like it. Use at least two adjective + preposition phrases. | people who read the job board | to explain why the job suits you | 4-6 | 40
p names a job | vet; doctor; teacher; pilot; chef; firefighter; zookeeper; designer; engineer; scientist; nurse; footballer; artist; farmer; writer; astronaut; police
p uses an adjective + preposition | good at; interested in; keen on; fascinated by; proud of; afraid of
p gives a reason | because; \\bso\\b; i love; i like
p says what the person would do in the job | help; look after; design; make; teach; cook; fly; build; protect
M I would like to be an engineer. I'm good at maths and I'm interested in how bridges stay up. I'm also fascinated by robots. I would like to design bridges that are strong and beautiful, because good bridges help people get to work and school safely.

L 6.2 | Design a uniform | Read a description of a design and describe features, materials and reasons.
W uniform | special clothes that people wear for their job | 👔
W feature | an important part of something | ⭐
W material | what something is made of, like cotton or plastic | 🧵
W reflective | sending back light, so it can be seen in the dark | 🦺
W breathable | letting air pass through, so you don't get hot | 🌬️
W pocket | a small bag sewn into clothes | 👖
W suitable | right for a particular purpose | ✅
W protect | to keep safe from harm | 🛡️
G Describing a design | Use It has / There is / There are for features, It is made of for materials, and so that / to + verb for reasons. | It has reflective stripes so that drivers can see you. / It is made of breathable cotton. / There are two pockets to carry tools.
g It ___ made of waterproof material. | is | has, are | It is made of...
g There ___ four pockets on the jacket. | are | is, has | there are + plural.
g It has reflective stripes so ___ drivers can see you. | that | what, than | so that = in order that.
g The boots are suitable ___ wet ground. | for | to, at | suitable for.
g The helmet ___ a light on the front. | has | have, is | it + has.
g It is made ___ cotton so it is breathable. | of | from to, by | made of.
g There is a clip ___ hold your radio. | to | for, so | to + verb = purpose.
g The gloves protect your hands ___ heat. | from | of, by | protect from.
g The design is ___ than the old uniform. | lighter | more light, lightest | comparative: lighter.
T The rescue team uniform | design description
> Seb is an explorer who wants to help the Future City mountain rescue team. On the noticeboard of Work Street, he has pinned his design for their new uniform.
> 'My uniform is designed for rescuers who work in the mountains in all weather. The jacket is bright orange so that the team can see each other in the snow. It is made of a waterproof material that is also breathable, so rescuers stay dry but don't get too hot.
> There are reflective stripes on the arms and back, to make the rescuer visible at night. There are four large pockets for first-aid equipment, and a clip on the shoulder to hold a radio.
> The trousers have extra padding on the knees, because rescuers often kneel on rocks. Finally, the boots have a special sole that grips the ice.'
> The rescue team chose Seb's design, and they gave him the next clue: a small brass key.
q Who is the uniform for? | the mountain rescue team | firefighters, chefs | a new uniform for the mountain rescue team
q Why is the jacket bright orange? | so the team can see each other in the snow | because it is cheap, because orange is warm | so that the team can see each other in the snow
q What is special about the material? | It is waterproof and breathable. | It is very heavy., It is made of paper. | waterproof material that is also breathable
q What are the reflective stripes for? | to make the rescuer visible at night | to keep warm, to carry tools | to make the rescuer visible at night
q Why do the trousers have padding on the knees? | Rescuers often kneel on rocks. | It looks good., It keeps the legs dry. | because rescuers often kneel on rocks
q What do the boots do? | grip the ice | keep the feet cool, light up | a special sole that grips the ice
t The jacket has two pockets. | F | There are four large pockets.
t Every feature in the design has a reason. | T | so that, to, because.
t 'It is made of a waterproof material' describes the material. | T | made of...
o It is made of waterproof material.
o There are four pockets for equipment.
o The jacket is orange so that people can see it.
o The boots grip the ice.
s uniform | uniforme, youniform
s material | materiel, matirial
s reflective | reflektive, reflecktive
s breathable | breathible, breatheable
s suitable | suitible, sutable
P Design a uniform for a job (a gardener, a deep-sea diver, a space cook, a school PE teacher). Describe the clothes, at least three features with a reason for each, and the material. | the people who will choose the uniform | to show why your design is the best for the job | 5-8 | 55
p names the job the uniform is for | for; designed for; gardener; diver; cook; teacher; nurse; pilot; rescue; firefighter; astronaut
p describes features | it has; there is; there are; pocket; stripe; hood; light; boots; gloves; helmet; belt
p gives reasons for features | so that; to (keep|carry|protect|hold|help|see); because; so
p names the material | made of; cotton; waterproof; plastic; rubber; wool; breathable; metal
M My uniform is designed for a deep-sea diver. The suit is made of thick rubber to keep the diver warm in cold water. There is a bright yellow helmet so that the boat can see the diver when she comes up. It has a light on the front to help her see in the dark. There are two pockets on the belt to carry tools and a camera. The gloves have soft fingers so the diver can pick up small things.

L 6.3 | An astronaut's job | Follow an interview with an astronaut and report what she said with reported speech.
W astronaut | a person who travels into space | 👩‍🚀
W spacewalk | time spent outside a spacecraft in space | 🌌
W gravity | the force that pulls things down to the ground | 🍎
W float | to move gently in the air or on water | 🎈
W mission | an important job, often a journey | 🚀
W patient | able to wait calmly without getting angry | ⏳
W calm | not worried or excited | 😌
W team player | a person who works well with others | 🤝
G Reported speech | When we report what someone said, the verb usually moves one step back in time: am / is - was, are - were, can - could, will - would, present simple - past simple. Change I to he or she. | 'I am an astronaut.' - She said that she was an astronaut. / 'I can float.' - She told us she could float.
g 'I am an astronaut.' She said that she ___ an astronaut. | was | is, were | am - was.
g 'I love my job.' She said that she ___ her job. | loved | loves, has loved | present simple - past simple.
g 'We can see the Earth.' She told us they ___ see the Earth. | could | can, will | can - could.
g 'I will go again.' She said she ___ go again. | would | will, can | will - would.
g 'The food is dry.' She said the food ___ dry. | was | is, were | is - was.
g She ___ us that she missed her family. | told | said, say | tell + person.
g She ___ that it was very quiet in space. | said | told, telled | say + that.
g 'We are a team.' She said they ___ a team. | were | are, was | are - were.
g 'I don't sleep much.' She said she ___ sleep much. | didn't | doesn't, don't | don't - didn't.
A Interview with Commander Lee | In the Future City space centre, a school reporter interviews Commander Grace Lee, who has just come back from the space station.
a Reporter: Commander Lee, what is the hardest part of your job?
a Lee: The training. We train for years before a mission. I can swim, fly a plane and fix a robot arm. But the hardest thing is learning to be patient.
a Reporter: What is life like on the space station?
a Lee: There is no gravity, so everything floats. We sleep in sleeping bags tied to the wall. The food is fine, but I miss fresh fruit.
a Reporter: Have you done a spacewalk?
a Lee: Yes, I have done two. The first one lasted seven hours. I was nervous, but the view of the Earth was the most beautiful thing I have ever seen.
a Reporter: What qualities does an astronaut need?
a Lee: You need to stay calm when things go wrong, and you must be a team player. In space, you can't do anything alone.
l What does Commander Lee say is the hardest part of her job? | the training | the food, the spacewalks | The training.
l What is the hardest thing to learn? | to be patient | to swim, to fly a plane | the hardest thing is learning to be patient
l Where do astronauts sleep? | in sleeping bags tied to the wall | in beds, on the floor | We sleep in sleeping bags tied to the wall.
l What does she miss? | fresh fruit | her bed, television | I miss fresh fruit.
l How long did her first spacewalk last? | seven hours | two hours, seven days | The first one lasted seven hours.
l Which qualities does an astronaut need? | being calm and a team player | being funny and fast, being tall and strong | You need to stay calm ... you must be a team player.
T The reporter's article | news report
> The next day, the school reporter wrote about the interview.
> Commander Grace Lee told us that the training was the hardest part of her job. She said that she could swim, fly a plane and fix a robot arm, but that learning to be patient was harder than all of them.
> She explained that there was no gravity on the space station, so everything floated. She said that the food was fine, but she missed fresh fruit.
> Commander Lee told us that she had done two spacewalks. She said the view of the Earth was the most beautiful thing she had ever seen.
> At the end, she said that astronauts needed to stay calm and be team players. 'In space,' she reminded us, 'you can't do anything alone.'
> The reporter gave Noor a copy, with a star drawn next to the word 'team'. It was the next clue.
q What did the commander say about the training? | It was the hardest part of her job. | It was easy., It was boring. | the training was the hardest part of her job
q How does the report change 'I can swim'? | She said that she could swim. | She said that she can swam., She told that she swims. | She said that she could swim
q What did she say about the food? | It was fine, but she missed fresh fruit. | It was delicious., There was no food. | the food was fine, but she missed fresh fruit
q How many spacewalks had she done? | two | one, seven | she had done two spacewalks
q Which sentence is not in reported speech? | 'In space, you can't do anything alone.' | She said the food was fine., She told us she had done two spacewalks. | It is a direct quote in quotation marks.
q What clue does Noor get? | a star next to the word 'team' | a map of space, a rocket | a star drawn next to the word 'team'
t The report uses 'told us' and 'said that'. | T | Both are reporting verbs.
t In the report, 'is' changes to 'was'. | T | there was no gravity
t The reporter wrote every sentence in direct speech. | F | Most sentences are reported speech.
o She said that she was an astronaut.
o She told us that she missed fresh fruit.
o She said that everything floated.
o She told us she could fly a plane.
s astronaut | astronot, astranaut
s gravity | gravaty, gravitty
s mission | mision, missoin
s patient | pacient, patiant
s spacewalk | spacewalck, space-wolk
P Interview someone you know about their job (or imagine one). Then write a short report of the interview for the school newspaper, using reported speech (said that, told me that) at least four times. | readers of the school newspaper | to tell them about the person's job | 5-8 | 55
p names the person and their job | my (mum|dad|aunt|uncle|grandmother|grandfather|neighbour|teacher|cousin|brother|sister); is a; works as; job
p uses said that or told me / us that | said (that)?; told (me|us|them) (that)?
p backshifts a verb | \\b(was|were|could|would|had|liked|loved|worked|needed|wanted|went)\\b
p reports a quality, skill or favourite part | quality; skill; favourite part; best part; need to; patient; calm; kind; strong
M I interviewed my aunt, who is a nurse at the city hospital. She told me that she worked at night three times a week. She said that the best part of her job was helping children feel less afraid. She told me that nurses needed to be patient and calm. She also said that she had learned to sleep in the daytime. She said that she would never choose a different job.

L 6.4 | Wanted! | Read job advertisements and write one, using the present continuous and must be able to.
W advertisement | a notice that tells people about a job or a product | 📢
W candidate | a person who wants to get a job | 🙋
W apply | to ask for a job in writing | ✉️
W flexible | able to bend easily, or able to change plans easily | 🧘
W responsibility | a duty to look after something | 🧑‍⚖️
W skills | things you are able to do well | 🛠️
W interview | a meeting where someone asks you questions for a job | 🗣️
W hours | the times when you work | 🕘
G Writing a job advert | Use the present continuous for what you are doing now: We are looking for... Use must be + adjective and must be able to + verb for what the candidate needs. Use will for what happens next. | We are looking for a zookeeper. / You must be good with animals. / You must be able to swim. / Interviews will be held on Monday.
g We ___ looking for a friendly chef. | are | is, have | We are + -ing.
g You must be able ___ work at weekends. | to | for, at | must be able to + verb.
g You must ___ good with children. | be | being, to be | must + verb.
g The circus ___ looking for a juggler. | is | are, has | the circus (it) + is.
g Interviews ___ be held in the lighthouse. | will | are, would to | will + be + past participle.
g Candidates must be ___ by science. | fascinated | fascinating, fascinate | fascinated by.
g Must ___ able to balance on one leg. | be | being, to | Must be able to...
g ___ now! The job starts on 1 June. | Apply | Applying, Applies | imperative: Apply.
g We ___ offering a free uniform. | are | is, do | present continuous: are offering.
T Work Street notices | job advertisements
> Three advertisements are pinned on the Work Street notice wall.
> LIGHTHOUSE KEEPER WANTED. We are looking for a calm, patient person to look after the Future City lighthouse. You must be good with heights and you must be able to stay awake at night. You must not be afraid of storms. Interviews will be held at the top of the lighthouse.
> SPACE GARDENER NEEDED. Our team is growing vegetables for the next Moon mission. You must be fascinated by plants and able to work in a small space. Experience with robots is useful. Interviews will be held in the greenhouse.
> CIRCUS TRAINEE. The Starlight Circus is looking for a young performer. You must be very flexible and strong, and you must be able to balance on a rope. Apply by sending a short video. Interviews will be held on the tightrope!
q What must the lighthouse keeper be able to do? | stay awake at night | swim, grow vegetables | you must be able to stay awake at night
q Where will the lighthouse interviews be held? | at the top of the lighthouse | in the greenhouse, on a boat | Interviews will be held at the top of the lighthouse.
q Why does the space team need a gardener? | to grow vegetables for a Moon mission | to plant trees in the city, to sell flowers | growing vegetables for the next Moon mission
q What is useful for the space gardener? | experience with robots | a driving licence, a big garden | Experience with robots is useful.
q How do you apply for the circus job? | by sending a short video | by phone, by letter | Apply by sending a short video.
q Who would be the best candidate for the circus? | someone who is flexible and strong | someone afraid of heights, someone who likes quiet work | You must be very flexible and strong
t All three adverts say where interviews will be held. | T | lighthouse, greenhouse, tightrope.
t The lighthouse keeper must be afraid of storms. | F | You must not be afraid of storms.
t 'We are looking for' is in the present continuous. | T | are + looking.
o We are looking for a lighthouse keeper.
o You must be able to stay awake at night.
o Interviews will be held on Monday.
o You must be good with heights.
s advertisement | advertisment, advertismant
s candidate | candidat, canditate
s responsibility | responsability, responsibilty
s flexible | flexable, flexibel
s interview | intervew, interveiw
P Write a job advertisement for an unusual job in the Future City (a dragon trainer, a robot doctor, a chocolate taster). Say who you are looking for, what the person must be or must be able to do, and where interviews will be held. | young explorers looking for a job | to find the right candidate | 4-7 | 45
p uses the present continuous to introduce the job | (we are|we're|is|are) looking for; (is|are) needed; wanted
p says what the candidate must be | must be (\\w+ )?(good|calm|patient|strong|kind|friendly|fascinated|interested|keen|brave)
p says what the candidate must be able to do | must be able to; must not
p says where or when interviews will be held | interviews will be held; will be held; apply by
M ROBOT DOCTOR WANTED. The Future City Robot Hospital is looking for a patient and careful person to fix sick robots. You must be good at science and you must be able to use small tools. You must not be afraid of loud beeping. Experience with computers is useful. Interviews will be held in the repair room on Friday.

L 6.5 | You could be anything | Read a poem about future jobs and use could (+ be) for possibilities.
W possibility | something that might happen | ✨
W verse | a group of lines in a poem | 📜
W rhyme | words with the same sound at the end, like sky and fly | 🎵
W dream | something you really want to happen | 💭
W heal | to make someone healthy again | 💗
W explore | to travel to new places to learn about them | 🧭
W protect | to keep safe from harm | 🛡️
W discover | to find something for the first time | 🔍
G could for possibilities | Use could + verb (or could be + noun) to talk about things that are possible in the future. | You could be a doctor and heal the sick. / You could explore the deepest sea. / One day you could discover a new star.
g You could ___ a pilot and fly over the sea. | be | being, to be | could + be.
g One day she ___ discover a new planet. | could | can to, coulds | could + verb.
g You could ___ the deepest oceans. | explore | explores, exploring | could + verb.
g He could be a vet and ___ animals. | heal | heals, healing | and + verb (same form).
g In the poem, 'sky' rhymes with ___. | fly | sea, star | same end sound.
g We could be anything we ___. | want | wants, wanting | we + want.
g A poem is made of lines and ___. | verses | rhymes, chapters | groups of lines: verses.
g You ___ be a chef and cook for kings. | could | can to, coulds | could + be.
g They could ___ forests and rivers. | protect | protects, protecting | could + verb.
T You could be anything | poem
> On the last door of Work Street, a poem is painted in gold letters.
> You could be a builder and reach for the sky,
> Or fly a red plane where the seagulls fly.
> You could be a doctor and heal the sick,
> Or a magician whose fingers are quick.
> You could be a farmer who grows all our bread,
> Or a writer whose stories are read before bed.
> You could explore oceans no one has seen,
> Or keep a whole forest healthy and green.
> But whatever you choose, and whatever you do,
> The very best job is the one that is you.
q How many pairs of rhyming lines does the poem have? | five | three, ten | The poem has five pairs of rhyming lines.
q What could a doctor do in the poem? | heal the sick | grow bread, fly a plane | You could be a doctor and heal the sick
q Which word rhymes with 'sick'? | quick | sky, seen | the sick / are quick
q What does the farmer do in the poem? | grows all our bread | writes stories, explores oceans | a farmer who grows all our bread
q What is the message of the last two lines? | The best job is one that suits who you are. | Doctors have the best job., You must choose quickly. | The very best job is the one that is you.
t The poem uses 'could' to talk about possibilities. | T | You could be...
t The writer in the poem writes stories read before bed. | T | whose stories are read before bed
t The poem says the best job is the one that pays the most. | F | It says the best job is the one that is you.
o You could be a doctor and heal the sick.
o You could explore oceans no one has seen.
o The very best job is the one that is you.
o You could be anything you want.
s possibility | posibility, possibilty
s magician | magicion, magishan
s explore | explor, exploor
s discover | dicover, discoverr
s verse | vurse, verce
P Write two or three more pairs of lines for the poem. Use 'You could be a ... and ...' or 'You could + verb'. Try to make the last words of each pair rhyme. | visitors who read the gold door | to add your own ideas of future jobs | 4-8 | 30
p uses could | \\bcould\\b
p names at least one job | doctor; pilot; chef; teacher; vet; engineer; scientist; artist; singer; dancer; astronaut; gardener; firefighter; builder; nurse; explorer; inventor; coder; driver
p says what the person could do | and \\w+; heal; build; cook; fly; teach; help; save; grow; find; make; explore
M You could be a chef and cook for a king. You could be a singer and make the whole city sing. You could be a scientist who studies the stars. You could be an engineer building quiet electric cars.

L 6.6 | Apply for the job | Write a short letter applying for a job, using the language of the unit.
W application | a letter or form to ask for a job | 📄
W Dear | the word we use to start a letter | ✉️
W suitable | right for a particular job | ✅
W reliable | someone you can trust to do what they say | 🤝
W hard-working | working with a lot of effort | 💪
W available | free to do something | 🗓️
W Yours sincerely | a polite way to end a letter | 🖋️
W reference | a person who can say good things about you | 🗒️
G A letter of application | Start with Dear... Say which job you are applying for and where you saw the advert. Explain why you are suitable (I am good at..., I have...). Say when you are available. End with I look forward to hearing from you and Yours sincerely. | I am writing to apply for the job of lighthouse keeper. / I am good at staying calm. / I look forward to hearing from you.
g I am writing to apply ___ the job of chef. | for | to, at | apply for.
g I saw your advert ___ the Work Street wall. | on | in, at | on a wall.
g I am very interested ___ plants. | in | on, at | interested in.
g I ___ worked in a garden for two summers. | have | has, am | I have + past participle.
g I am available ___ Mondays and Fridays. | on | in, at | on + days.
g I look forward to ___ from you. | hearing | hear, heard | look forward to + -ing.
g ___ sincerely, | Yours | Your, You're | Yours sincerely.
g I think I would ___ a good space gardener. | be | being, am | would + be.
g My teacher said that I ___ very reliable. | was | am, were | reported speech: am - was.
T Noor's application | letter
> Before the last gate of Work Street, every explorer must apply for one job. Noor chose the space gardener.
> Dear Space Garden Team,
> I am writing to apply for the job of space gardener, which I saw on the Work Street notice wall.
> I am fascinated by plants, and I have grown tomatoes and herbs on our balcony for three years. I am also good at working in small spaces, because I share a very small bedroom with my sister!
> My science teacher said that I was hard-working and reliable. I have also built a simple watering robot for a school project.
> I am available after school and at weekends. I look forward to hearing from you.
> Yours sincerely,
> Noor Hassan
> A minute later, the gate opened. Inside, the last piece of the Work Street map was waiting on a desk.
q Which job did Noor apply for? | space gardener | lighthouse keeper, circus trainee | the job of space gardener
q Where did she see the advert? | on the Work Street notice wall | in a newspaper, on TV | which I saw on the Work Street notice wall
q What has Noor grown on her balcony? | tomatoes and herbs | flowers and trees, potatoes | I have grown tomatoes and herbs on our balcony
q Why is she good at working in small spaces? | She shares a small bedroom with her sister. | She lives on a boat., She is very small. | because I share a very small bedroom with my sister
q What did her teacher say about her? | that she was hard-working and reliable | that she was funny, that she was fast | My science teacher said that I was hard-working and reliable.
q When is Noor available? | after school and at weekends | every morning, only in the holidays | I am available after school and at weekends.
t The letter starts with 'Dear' and ends with 'Yours sincerely'. | T | That is the form of a formal letter.
t Noor says she has no experience. | F | She has grown plants and built a robot.
t 'My teacher said that I was reliable' is reported speech. | T | said that ... was.
o I am writing to apply for the job.
o I am fascinated by plants.
o I look forward to hearing from you.
o I am available at weekends.
s application | aplication, applicasion
s sincerely | sincerly, sinserely
s reliable | relyable, reliabel
s available | availible, avaliable
s experience | experiance, expirience
P Write a letter applying for one of the Work Street jobs (lighthouse keeper, space gardener, circus trainee) or a job you invented. Say why you are suitable, what experience you have, and when you are available. Start and end the letter correctly. | the people who will choose the candidate | to get an interview for the job | 6-10 | 70
p starts and ends the letter correctly | dear; yours (sincerely|faithfully)
p says which job and where the advert was | apply for; job of; saw (your|the) advert; notice
p explains why the writer is suitable | good at; interested in; fascinated by; keen on; i have; experience
p says when the writer is available | available; free
p closes politely | look forward to hearing; thank you
M Dear Lighthouse Team, I am writing to apply for the job of lighthouse keeper, which I saw on the Work Street wall. I am fascinated by the sea and I am not afraid of storms. I am good at staying calm, and I have looked after my grandfather's boat for two summers. My teacher said that I was reliable and patient. I am available in the evenings and at weekends. I look forward to hearing from you. Yours sincerely, Leo Park
""")),
("Nature's Power", "Listening, reading and writing", "Volcanoes, lightning, earthquake safety, special places and a poem to the sun.", parse("""
L 7.1 | The power of volcanoes | Listen to a photographer's story about a volcano and use the past continuous with the past simple.
W volcano | a mountain with a hole at the top where hot rock can come out | 🌋
W erupt | when a volcano throws out lava, ash and gas | 💥
W lava | hot liquid rock from a volcano | 🔥
W ash | the grey powder from a volcano or a fire | 🌫️
W crater | the large hole at the top of a volcano | 🕳️
W fertile | good for growing plants | 🌾
W rumble | a long, low sound | 🔊
W evacuate | to move people away from a dangerous place | 🚨
G Past continuous and past simple | Use the past continuous (was / were + -ing) for a longer action in the past. Use the past simple for a short action that happened in the middle of it. Join them with when or while. | We were filming when the volcano erupted. / While we were walking, the ground started to shake.
g We ___ filming when the volcano erupted. | were | was, are | we + were + -ing.
g The ground started to shake while I ___ my camera. | was checking | checked, am checking | longer action: past continuous.
g She was sleeping when the alarm ___. | rang | was ringing, rings | short action: past simple.
g ___ we were climbing, we heard a loud rumble. | While | When did, During | While + past continuous.
g The villagers ___ when the lava reached the road. | were leaving | was leaving, leave | they + were + -ing.
g What ___ you doing when the ash fell? | were | was, did | you + were.
g He ___ a photo when the smoke appeared. | was taking | took, takes | longer action.
g The sky ___ dark when the eruption began. | went | was going, goes | short action: past simple.
g It ___ raining, so the lava made huge clouds of steam. | was | were, is | it + was + -ing.
A A photographer at the volcano | In the Weather Station of the Future City, Noor and Leo listen to a recording of Marco, a photographer.
a Marco: Three years ago, my team was making a film about a volcano in Indonesia. We were camping two kilometres from the crater.
a Marco: On the fourth night, we were cooking dinner when we heard a deep rumble. The ground started to shake.
a Marco: While we were packing our cameras, the top of the volcano lit up. Red lava was pouring down the side, and ash was falling like grey snow.
a Marco: The local guides had a plan. They told everyone to evacuate to the village by the river. We walked for three hours in the dark.
a Marco: In the morning, the village was safe. I was surprised when an old farmer smiled at the mountain. He said the ash makes the soil fertile, so his rice grows well.
l Where was Marco's team making a film? | in Indonesia | in Iceland, in Italy | a film about a volcano in Indonesia
l What were they doing when they heard the rumble? | cooking dinner | sleeping, filming the crater | we were cooking dinner when we heard a deep rumble
l What was falling like grey snow? | ash | lava, rain | ash was falling like grey snow
l Where did everyone evacuate to? | the village by the river | the top of the mountain, the airport | evacuate to the village by the river
l How long did they walk? | three hours | three days, thirty minutes | We walked for three hours in the dark.
l Why was the farmer happy? | The ash makes the soil good for rice. | His house was new., The volcano was quiet. | the ash makes the soil fertile, so his rice grows well
T Why do people live near volcanoes? | information text
> About 800 million people in the world live near an active volcano. Why do they stay?
> The main reason is the soil. When ash from an eruption breaks down, it adds minerals to the ground. Farms near volcanoes often grow more coffee, rice and fruit than farms far away.
> Volcanoes also give us energy. In some countries, the heat under the ground warms water and makes electricity.
> Today, scientists watch volcanoes very closely. They measure small earthquakes and changes in gas. When they see warning signs, they tell people to evacuate early.
> Under the text, the Weather Station screen flashes a message from Professor Quill: 'Nature is powerful, but knowledge keeps us safe. Look for the next clue where the lightning lives.'
q How many people live near an active volcano? | about 800 million | about 800 thousand, about 8 million | About 800 million people
q What is the main reason people stay? | the fertile soil | the beautiful views, cheap houses | The main reason is the soil.
q Which crops grow well near volcanoes? | coffee, rice and fruit | only wheat, cotton and tea | coffee, rice and fruit
q How can volcanoes give us energy? | Underground heat warms water to make electricity. | Lava is burned as fuel., Ash is used in batteries. | the heat under the ground warms water and makes electricity
q What do scientists measure? | small earthquakes and changes in gas | the colour of the sky, the number of tourists | They measure small earthquakes and changes in gas.
t Volcano ash makes the soil poorer. | F | It adds minerals to the ground.
t Scientists warn people to evacuate early. | T | When they see warning signs...
t The text gives both advantages and dangers of volcanoes. | T | soil and energy, but also warnings.
o We were filming when the volcano erupted.
o While we were packing, the ground shook.
o Ash was falling like grey snow.
o Everyone evacuated to the village.
s volcano | volcanoe, vulcano
s erupted | errupted, irupted
s crater | creater, crator
s evacuate | evacuat, evackuate
s fertile | fertil, furtile
P Imagine you were at the scene when a volcano erupted. Write a description of what you saw and heard. Use the past continuous for what was happening and the past simple for what suddenly happened. | viewers of a Weather Station documentary | to make them feel they were there | 5-8 | 55
p uses the past continuous | \\b(was|were) \\w+ing\\b
p uses the past simple for a sudden event | \\b(erupted|exploded|shook|started|began|heard|saw|ran|fell|lit|felt)\\b
p uses when or while to join actions | \\bwhen\\b; \\bwhile\\b
p describes the volcano with unit words | lava; ash; smoke; crater; rumble; erupt; steam; rock
M We were walking along the beach when we heard a loud rumble. The ground started to shake under our feet. While we were running to the car, the volcano erupted. Red lava was pouring down the side of the mountain and grey ash was falling everywhere. Birds were flying away from the crater. We drove to the next village, where everyone was safe.

L 7.2 | How lightning happens | Read and listen to an explanation of a natural event and explain a process in order.
W lightning | a flash of bright light in the sky during a storm | ⚡
W thunder | the loud noise after lightning | ⛈️
W electricity | a form of energy that gives power to machines | 🔌
W charge | the electricity that something carries | ➕
W ice crystals | very small pieces of ice | ❄️
W spark | a small flash of electricity | ✨
W expand | to get bigger | 🎈
W strike | to hit suddenly | 🎯
G Explaining a process | Use the present simple, sequencing words (first, then, next, finally, as a result) and the passive when the action matters more than who does it. | First, ice crystals bump into each other. / As a result, the cloud becomes charged. / The air is heated to 30,000 degrees.
g ___, tiny pieces of ice bump into each other. | First | Firstly of, At first of | First = step 1.
g The air ___ heated to 30,000 degrees. | is | are, has | passive: is + heated.
g As ___ result, the cloud becomes charged. | a | the, - | As a result.
g Light travels ___ than sound. | faster | more fast, fastest | comparative: faster.
g The hot air expands very quickly, ___ makes a loud noise. | which | who, where | relative: which.
g Then a giant spark ___ between the cloud and the ground. | jumps | jump, jumping | it + jumps.
g ___, we hear the thunder. | Finally | Final, Finish | Finally = last step.
g Lightning ___ the ground about 100 times every second. | strikes | strike, striking | it + strikes.
g You see the flash before you hear the thunder ___ light is faster. | because | so, although | reason: because.
T Inside a storm cloud | explanation
> In the Weather Station's storm room, a model cloud fills the ceiling. A voice explains what happens inside a real storm.
> First, warm, wet air rises quickly into the sky and cools. Water turns into tiny ice crystals and small balls of ice.
> Next, strong winds throw the ice around inside the cloud. The pieces bump into each other millions of times. As a result, the cloud becomes charged with electricity: the top becomes positive and the bottom becomes negative.
> Then, when the charge is strong enough, a giant spark jumps between the cloud and the ground. This is lightning. The air around it is heated to about 30,000 degrees, five times hotter than the surface of the sun.
> Finally, the hot air expands so fast that it makes a huge bang: thunder. Because light travels much faster than sound, we always see the flash before we hear the thunder.
> The model cloud flashes, and a card drops from the ceiling: the next clue.
q What happens to warm, wet air first? | It rises quickly and cools. | It falls to the ground., It turns into lightning. | warm, wet air rises quickly into the sky and cools
q What makes the cloud charged? | ice pieces bumping into each other | the sun shining, rain falling | The pieces bump into each other millions of times.
q Which part of the cloud becomes negative? | the bottom | the top, the middle | the bottom becomes negative
q How hot does the air around lightning get? | about 30,000 degrees | about 300 degrees, about 3,000 degrees | heated to about 30,000 degrees
q What makes the sound of thunder? | hot air expanding very fast | clouds hitting each other, rain on the ground | the hot air expands so fast that it makes a huge bang
q Why do we see lightning before we hear thunder? | Light travels faster than sound. | Thunder happens later., Our eyes work faster than our ears. | light travels much faster than sound
t Lightning is hotter than the surface of the sun. | T | five times hotter
t The explanation uses sequencing words. | T | First, Next, Then, Finally.
t Thunder is made by ice falling. | F | It is made by hot air expanding.
o First, warm air rises and cools.
o As a result, the cloud becomes charged.
o The air is heated to thirty thousand degrees.
o Light travels faster than sound.
s lightning | lightening, litening
s thunder | thundar, thuder
s electricity | electrisity, electricty
s crystals | cristals, crystels
s expand | expend, expandd
P Explain how a natural event happens (a rainbow, a thunderstorm, a tsunami, rain, a tornado). Write at least four steps in order, with the present simple and sequencing words. | younger explorers visiting the Weather Station | to help them understand the process step by step | 5-8 | 55
p names the natural event | rain; rainbow; storm; thunder; lightning; tornado; tsunami; snow; wind; earthquake; flood; hurricane
p uses sequencing words | first; then; next; after that; finally; as a result
p uses the present simple to explain | \\b\\w+s\\b; \\b(rises|falls|becomes|turns|makes|moves|happens|forms)\\b
p explains a cause with because, so or as a result | because; \\bso\\b; as a result; which
M A rainbow happens when sunlight shines through rain. First, the sun must be behind you and the rain must be in front of you. Then the light goes into the raindrops. Inside each drop, the light bends and splits into seven colours. Next, the colours come out of the raindrops at different angles. As a result, we see a curved band of red, orange, yellow, green, blue, indigo and violet.

L 7.3 | Stay safe! | Follow a public safety broadcast and give safety instructions using connecting words.
W earthquake | a sudden shaking of the ground | 🌍
W broadcast | a programme on radio or TV | 📻
W shelter | to stay in a safe place | 🏠
W crawl | to move on your hands and knees | 🐛
W cover | to put something over something to protect it | 🛡️
W emergency kit | a bag of things you need in a dangerous situation | 🎒
W aftershock | a smaller earthquake after a big one | 〰️
W stay put | to stay where you are | 📍
G Connecting words for safety advice | before, during, after, as soon as, until, while and when tell us when to do something. Use imperatives (Drop, Cover, Hold on, Don't run). | Before an earthquake, prepare an emergency kit. / Don't move until the shaking stops. / As soon as it stops, go outside.
g ___ an earthquake, prepare an emergency kit. | Before | During, Until | before = earlier.
g Don't move ___ the shaking stops. | until | during, before | until = up to the time.
g ___ the shaking, hold on to a table. | During | While, Until | during + noun.
g As ___ as it stops, go outside carefully. | soon | quickly, fast | as soon as.
g ___ you are outside, stay away from buildings. | When | During, Until | when + clause.
g ___ run outside while the ground is shaking. | Don't | Not, No | negative imperative: Don't.
g After the earthquake, be ready ___ aftershocks. | for | to, at | ready for.
g ___ the ground is shaking, protect your head. | While | During, Until | while + clause.
g Drop, cover and ___ on! | hold | holding, held | imperative: hold.
A Earthquake broadcast | The Weather Station radio plays a public safety broadcast for the Future City.
a Presenter: Good morning. This is Future City Radio with today's safety message: what to do in an earthquake.
a Presenter: Before an earthquake, prepare an emergency kit with water, a torch, a first-aid kit and a whistle. Keep it near the door.
a Presenter: During the shaking, remember three words: drop, cover and hold on. Drop to the floor, cover your head under a strong table, and hold on until the shaking stops.
a Presenter: Don't run outside while the ground is shaking, and stay away from windows. If you are outside, move to an open space, away from buildings and trees.
a Presenter: As soon as the shaking stops, check if anyone is hurt. Then leave the building carefully, and be ready for aftershocks.
l What should you put in an emergency kit? | water, a torch, a first-aid kit and a whistle | toys, a TV and books, money and a phone only | water, a torch, a first-aid kit and a whistle
l Where should you keep the kit? | near the door | under the bed, in the car | Keep it near the door.
l What are the three words to remember? | drop, cover and hold on | run, hide and call, stop, look and listen | drop, cover and hold on
l What shouldn't you do while the ground is shaking? | run outside | hold on to a table, cover your head | Don't run outside while the ground is shaking
l Where should you go if you are outside? | to an open space away from buildings | into a building, under a tree | move to an open space
l What should you be ready for afterwards? | aftershocks | a flood, a fire alarm | be ready for aftershocks
T Flood safety card | safety card
> Next to the radio is a card for another natural danger.
> FLOODS: BE READY, STAY SAFE
> Before a flood: listen to the weather news and move important things upstairs.
> During a flood: go to higher ground as soon as you hear a warning. Don't walk or cycle through moving water: just 15 centimetres can knock you over.
> Stay away from rivers until the water goes down.
> After a flood: don't drink tap water until the city says it is safe. Wash your hands after you touch flood water.
> At the bottom of the card, a small map is drawn in pencil: the Weather Station roof, with an X.
q What should you do before a flood? | move important things upstairs | drink tap water, go to the river | move important things upstairs
q When should you go to higher ground? | as soon as you hear a warning | after the water goes down, at night | as soon as you hear a warning
q How much moving water can knock you over? | 15 centimetres | 15 metres, 1.5 metres | just 15 centimetres can knock you over
q When can you drink tap water again? | when the city says it is safe | the next morning, as soon as the rain stops | until the city says it is safe
q What is drawn at the bottom of the card? | a map of the roof with an X | a flood, a radio | the Weather Station roof, with an X
t You should cycle through moving water if it is shallow. | F | Don't walk or cycle through moving water.
t The card uses imperatives. | T | move, go, don't walk, wash
t 'until the water goes down' tells you how long to stay away. | T | until = up to that time
o Don't move until the shaking stops.
o Before an earthquake, prepare a kit.
o As soon as it stops, go outside.
o Drop, cover and hold on.
s earthquake | earthquack, erthquake
s emergency | emergancy, emergensy
s aftershock | aftershok, after-shock
s broadcast | brodcast, broadcastt
s shelter | sheltar, shellter
P Write a safety broadcast for one natural danger (a storm, a flood, a heatwave, a forest fire, a tsunami). Give advice for before, during and after, with imperatives and at least three connecting words. | listeners of Future City Radio | to help them stay safe | 6-9 | 60
p names the natural danger | storm; flood; heatwave; fire; tsunami; hurricane; tornado; earthquake; snow
p uses imperatives | \\b(don't|do not|stay|go|move|keep|drink|check|listen|close|wear|take|prepare)\\b
p gives advice for before, during and after | before; during; after
p uses other connecting words | until; as soon as; while; when
M Good evening. This is Future City Radio with advice for a heatwave. Before a heatwave, buy plenty of water and check that your fan works. During the hottest part of the day, stay inside and close the curtains. Don't play sport in the sun until the evening. Drink water as soon as you feel thirsty. After the heatwave, check on older neighbours.

L 7.4 | A special place | Read a description of a special place and use adjectives with prepositions to describe it.
W ancient | very old, from thousands of years ago | 🏛️
W ruins | the parts of a building that are left after it is destroyed | 🧱
W preserved | kept in good condition | 🫙
W fascinating | extremely interesting | 🤩
W surrounded | with things all around | ⭕
W famous | known by many people | 🌟
W peaceful | calm and quiet | 🕊️
W landscape | everything you can see in an area of land | 🏞️
G Adjectives + prepositions to describe places | famous for, full of, surrounded by, covered in, close to, popular with, different from. | The town is famous for its hot springs. / The lake is surrounded by mountains. / The streets were full of tourists.
g The island is famous ___ its black sand. | for | of, by | famous for.
g The lake is surrounded ___ pine trees. | by | of, with of | surrounded by.
g The market was full ___ colourful fruit. | of | with of, by | full of.
g The mountain was covered ___ snow. | in | of, at | covered in.
g Our hotel was close ___ the beach. | to | of, at | close to.
g The park is popular ___ families. | with | for, by | popular with.
g This city is different ___ my town. | from | to of, at | different from.
g The ruins are ___ than the new town. | older | more old, oldest | comparative: older.
g It was the most ___ place I've ever visited. | peaceful | peace, peacefully | adjective after the most.
T The buried town | description
> In the Weather Station library, Leo finds a travel diary by an explorer called Hannah.
> Herculaneum is a small Roman town on the coast of Italy, close to the city of Naples. It is famous for its amazingly preserved houses.
> In the year 79, the volcano Vesuvius erupted. A wave of hot ash and mud covered the town completely. For almost 1,700 years, it was hidden under twenty metres of rock.
> When I visited, I was surprised by how much was still there. Some houses still had wooden doors and beds. The walls were covered in paintings of birds and gardens, and one shop was still full of jars.
> The ruins are surrounded by the modern town, and Vesuvius is still there in the background, quiet and green. It was the most fascinating place I have ever visited, but standing there made me feel very small.
q Where is Herculaneum? | on the coast of Italy, close to Naples | in Greece, in the mountains | on the coast of Italy, close to the city of Naples
q What is it famous for? | its preserved houses | its beaches, its food | famous for its amazingly preserved houses
q What happened in the year 79? | Vesuvius erupted and covered the town. | The town was built., A flood destroyed it. | In the year 79, the volcano Vesuvius erupted.
q How long was the town hidden? | almost 1,700 years | 79 years, 20 years | For almost 1,700 years
q What surprised Hannah? | how much was still there | how big it was, how hot it was | I was surprised by how much was still there.
q What were the walls covered in? | paintings of birds and gardens | ash, snow | The walls were covered in paintings
q How did the place make Hannah feel? | very small | bored, angry | standing there made me feel very small
t The town was under twenty metres of rock. | T | twenty metres of rock
t Vesuvius is no longer there. | F | It is still there in the background.
t 'Surrounded by the modern town' uses an adjective + preposition. | T | surrounded by.
o The town is famous for its preserved houses.
o The walls were covered in paintings.
o The ruins are surrounded by the modern town.
o It is close to Naples.
s ancient | anchient, ancent
s preserved | presserved, preservd
s surrounded | surounded, surroundid
s fascinating | facinating, fascinatting
s landscape | landscap, landskape
P Write a description of a special place you have visited or would like to visit. Say where it is, what it is famous for, what you saw, and how it made you feel. Use at least three adjective + preposition phrases. | readers of the Weather Station travel diary | to make them want to visit the place | 6-9 | 60
p says where the place is | is in; is on; is near; close to; located; in the (north|south|east|west)
p uses adjective + preposition phrases | famous for; full of; surrounded by; covered in; close to; popular with; different from
p describes what the writer saw | saw; there (is|are|was|were); you can see; i visited
p says how the place made the writer feel | made me feel; i felt; felt; peaceful; amazing; fascinating; happy; small
M Ha Long Bay is in the north of Vietnam, close to the city of Ha Long. It is famous for its thousands of limestone islands. When I visited, the water was surrounded by tall green rocks, and the sky was full of white birds. We went into a cave that was covered in strange shapes. The bay was very different from my busy city. It made me feel calm and peaceful.

L 7.5 | Thank you, sun | Read and enjoy a poem written as a thank-you letter and notice rhythm and rhyme.
W grateful | feeling thanks for something | 🙏
W ripen | to become ready to eat | 🍓
W shadow | a dark shape made when something blocks the light | 👤
W gleam | to shine softly | ✨
W horizon | the line where the sky seems to meet the land or sea | 🌅
W melt | to change from solid to liquid with heat | 🧊
W blaze | to burn or shine very brightly | 🔥
W rhythm | a regular pattern of sounds | 🥁
G Writing a thank-you poem | Talk to the thing you are thanking (Dear Sun, thank you for...). Give a reason in every verse with for + noun or -ing. Use pairs of rhyming words at the ends of the lines. | Thank you for the light you bring. / Thank you for warming the sea.
g Thank you ___ the light you bring. | for | to, of | thank you for.
g Thank you for ___ the sea. | warming | warm, to warm | for + -ing.
g Dear Moon, thank you for ___ me home. | guiding | guide, guided | for + -ing.
g The word 'bring' rhymes ___ 'sing'. | with | to, at | rhyme with.
g You ___ the ice in spring. | melt | melts, melting | you + melt.
g Without you, the fruit would never ___. | ripen | ripens, ripening | would + verb.
g Your light ___ on the water. | gleams | gleam, gleaming | it + gleams.
g We are ___ for every sunny day. | grateful | gratefully, gratitude | be + adjective.
g You rise above the ___ every morning. | horizon | shadow, rhythm | where sky meets land.
T Dear Sun | poem
> On the roof of the Weather Station, the X marks a small brass plate. A poem is written on it.
> Dear Sun, I'm writing just to say,
> Thank you for every summer day,
> For climbing up the morning sky
> And painting gold on clouds nearby.
> Thank you for warming the cold blue sea,
> For ripening the apples on our tree,
> For melting the ice on the mountain stream,
> And making the city windows gleam.
> I know you're far – a long, long way –
> But you visit us every single day.
> So when you sink at the end of the light,
> I'll whisper: thank you, and good night.
q Who is the poem written to? | the Sun | the Moon, a friend | Dear Sun
q What does the sun paint on the clouds? | gold | blue, silver | painting gold on clouds nearby
q What does the sun do to the apples? | ripens them | paints them, melts them | ripening the apples on our tree
q What does the sun do to the ice? | melts it | freezes it, paints it | melting the ice on the mountain stream
q Which word rhymes with 'sea'? | tree | stream, sky | the cold blue sea / on our tree
q What does the writer say at the end of the day? | thank you, and good night | come back soon, go away | I'll whisper: thank you, and good night.
t The poem is written like a letter. | T | It starts with 'Dear Sun'.
t The writer complains about the sun. | F | Every verse thanks the sun.
t Each pair of lines rhymes. | T | say / day, sky / nearby...
o Thank you for every summer day.
o You ripen the apples on our tree.
o I'm writing just to say thank you.
o The windows gleam in the sun.
s grateful | greatful, gratefull
s horizon | horison, horrizon
s rhythm | rythm, rhythem
s shadow | shaddow, shadoe
s melting | melteing, meltting
P Write a short thank-you poem to something in nature (the rain, the moon, the wind, a tree, the sea). Start with 'Dear...', say 'thank you for' at least three times, and try to make pairs of lines rhyme. | visitors to the Weather Station roof | to show what you are grateful for in nature | 4-8 | 35
p starts like a letter | dear
p says thank you for something | thank you for; thanks for
p thanks more than once | thank you for[\\s\\S]*thank you for
p names things from nature | rain; moon; wind; tree; sea; river; stars; flowers; snow; sky; clouds; leaves; birds
M Dear Rain, thank you for the puddles we jump in. Thank you for washing the dust from the town. Thank you for filling the river again. Thank you for the flowers that grow on the ground. When you tap on my window at night, I sleep, and the garden is green in the morning light.

L 7.6 | Storm report | Write a news report about a storm, using past tenses and connecting words.
W headline | the title of a news report | 📰
W reporter | a person who writes the news | 🎙️
W damage | harm done to something | 🏚️
W rescue | to save someone from danger | 🛟
W power cut | a time when there is no electricity | 🔦
W wind speed | how fast the wind is moving | 🌬️
W residents | people who live in a place | 🏘️
W according to | as said by someone | 💬
G A news report | Give the headline, then the key facts (what, where, when). Use the past simple for events and the past continuous for the background. Add a quote from someone who was there. | Strong winds hit the city on Monday. / While people were sleeping, trees fell. / 'It was terrifying,' said one resident.
g A huge storm ___ the city on Monday night. | hit | hits, was hitting | past simple: hit.
g While people ___ sleeping, the wind grew stronger. | were | was, are | people + were + -ing.
g Many trees ___ onto the roads. | fell | felled, were falling down | fall - fell.
g 'It was terrifying,' ___ one resident. | said | told, says | quote + said.
g ___ to the weather centre, the wind reached 120 km/h. | According | Accordingly, Accord | According to.
g Firefighters ___ a family from a flooded car. | rescued | rescue, rescues | past simple: rescued.
g There was a power cut ___ the storm. | during | while, until | during + noun.
g The schools stayed closed ___ the roads were clear. | until | during, while | until = up to that time.
g Nobody ___ badly hurt. | was | were, is | nobody + was.
T Storm hits the Future City | news report
> STORM HITS THE FUTURE CITY – NOBODY HURT
> A powerful storm hit the Future City on Monday night. According to the Weather Station, the wind reached 130 kilometres per hour.
> The storm arrived at about midnight. While most residents were sleeping, strong winds pulled down trees and damaged roofs in the east of the city. Thousands of homes had a power cut for six hours.
> Firefighters rescued a family whose car was trapped by a fallen tree. 'We were driving home when the tree came down in front of us,' said the father. 'The firefighters were amazing.'
> Schools stayed closed on Tuesday until the roads were clear. Thanks to the early warning, nobody was badly hurt.
> Under the report, Noor finds the last piece of the Weather Station map, folded in the shape of a lightning bolt.
q When did the storm hit? | on Monday night | on Tuesday morning, on Sunday | on Monday night
q How fast was the wind? | 130 kilometres per hour | 30 kilometres per hour, 1,300 kilometres per hour | the wind reached 130 kilometres per hour
q What were most residents doing when the storm arrived? | sleeping | driving home, having dinner | While most residents were sleeping
q How long was the power cut? | six hours | six days, sixty minutes | a power cut for six hours
q Who rescued the family? | firefighters | the police, neighbours | Firefighters rescued a family
q Why was nobody badly hurt? | because of the early warning | because the storm was weak, because everyone left the city | Thanks to the early warning
t The report includes a quote from someone who was there. | T | the father's words
t The storm damaged roofs in the west of the city. | F | in the east of the city
t The headline gives the most important news. | T | Storm hits, nobody hurt.
o A powerful storm hit the city.
o While residents were sleeping, trees fell.
o Firefighters rescued a family.
o Nobody was badly hurt.
s headline | hedline, headlin
s damaged | dammaged, damageed
s rescued | resqued, rescude
s residents | residants, recidents
s according | acording, accordding
P Write a news report about a storm, flood or other natural event (real or imagined). Include a headline, what, where and when, events in the past simple and past continuous, and a quote from someone who was there. | readers of the Future City news | to inform them about what happened | 6-9 | 65
p has a headline in capitals or a short title line | [A-Z]{4,}; ^.{5,60}$
p says where and when | on (monday|tuesday|wednesday|thursday|friday|saturday|sunday); last night; yesterday; in the; at (about )?\\d
p uses the past continuous | \\b(was|were) \\w+ing\\b
p includes a quote | ['‘“"]
p uses according to or a number | according to; \\d
M FLOODS CLOSE CITY BRIDGE. Heavy rain caused floods in the north of the city on Friday. According to the river police, the water rose two metres in one night. While children were walking to school, the river covered the main bridge. Police closed the bridge at eight o'clock. 'We were watching the water rise from our window,' said one resident. Nobody was hurt, and the bridge opened again on Sunday.
""")),
("Entertainment", "Listening, reading and writing", "Fun at home, the history of film, screen time, storyboards and a dinosaur adventure.", parse("""
L 8.1 | Entertainment at home | Listen to someone describe a video game and use -ed and -ing adjectives.
W video game | a game you play on a screen | 🎮
W level | one stage of a video game | 🪜
W character | a person or animal in a story or game | 🧙
W board game | a game played on a board, like chess | ♟️
W graphics | the pictures in a computer game | 🖼️
W addictive | so enjoyable that it is hard to stop | 🔁
W relaxing | making you feel calm | 😌
W challenging | difficult in an interesting way | 🧗
G -ed and -ing adjectives | -ing adjectives describe the thing that causes a feeling (a boring film). -ed adjectives describe how a person feels (I was bored). | The game is exciting. / I am excited about the new level. / The ending was surprising, so I was surprised.
g The last level was really ___. | exciting | excited, excite | the thing: -ing.
g I was ___ when the film ended so early. | disappointed | disappointing, disappoint | the person's feeling: -ed.
g That puzzle game is very ___. | relaxing | relaxed, relax | the thing: -ing.
g My sister gets ___ when she loses. | annoyed | annoying, annoy | the person's feeling: -ed.
g The graphics were ___. | amazing | amazed, amaze | the thing: -ing.
g Are you ___ in board games? | interested | interesting, interest | the person: -ed.
g The story was so ___ that I fell asleep. | boring | bored, bore | the thing: -ing.
g We were ___ by the ending. | surprised | surprising, surprise | the person: -ed.
g It's a ___ game, but I love it. | challenging | challenged, challenge | the thing: -ing.
A Rory's favourite game | In the Cinema District of the Future City, a boy called Rory tells Leo about his favourite way to have fun at home.
a Rory: My favourite thing at home is a video game called Island Builders. You start with an empty island and you build a whole town.
a Rory: The best thing is that you can play it with your friends online. We work as a team, so it's never boring.
a Rory: It's challenging, too. When a storm comes, you have to protect your houses. The graphics are amazing: the waves look real.
a Rory: My mum was worried at first, but now she plays it with me. I was really surprised! She still doesn't let me play it all the time, though.
a Rory: It can be addictive. But you have to know when to stop. After an hour, I usually go outside and play football.
l What do you do in Island Builders? | build a whole town on an island | race cars, fight monsters | you build a whole town
l Who does Rory play with? | his friends online | his teacher, nobody | play it with your friends online
l What makes the game challenging? | protecting houses from storms | finding the island, reading instructions | When a storm comes, you have to protect your houses.
l How did Rory feel about his mum playing? | surprised | annoyed, bored | I was really surprised!
l What does Rory usually do after an hour? | goes outside and plays football | plays another game, goes to sleep | I usually go outside and play football.
l Why does Rory say you have to know when to stop? | The game can be addictive. | His mum is angry., The game is boring. | It can be addictive.
T Family games night | blog post
> Every Friday, Noor's cousin Lina writes a blog about her family's games night.
> This week we played three games. First, we tried a new board game about trains. The rules were confusing at first, and my little brother was very annoyed. But after twenty minutes it became exciting, and Dad was amazed when Mum won.
> Then we played a word game on the tablet. It was quite relaxing, but Grandma was bored because the letters were too small for her.
> Finally, we watched a short film about a lost robot. The ending was so surprising that we all shouted.
> My rating: board game 4 stars, word game 2 stars, film 5 stars. Next week Grandma is choosing!
q When is the family's games night? | every Friday | every Sunday, once a month | Every Friday
q How did Lina's brother feel about the rules at first? | annoyed | bored, relaxed | my little brother was very annoyed
q Who won the board game? | Mum | Dad, Lina's brother | Dad was amazed when Mum won
q Why was Grandma bored with the word game? | The letters were too small for her. | It was too fast., She doesn't like words. | the letters were too small for her
q What happened at the end of the film? | It was so surprising that everyone shouted. | Everyone fell asleep., The tablet broke. | The ending was so surprising that we all shouted.
q Which game got the lowest rating? | the word game | the board game, the film | word game 2 stars
t The board game was exciting from the very beginning. | F | It was confusing at first.
t 'Dad was amazed' describes how Dad felt. | T | -ed adjective for a person's feeling.
t Grandma will choose next week's game. | T | Next week Grandma is choosing!
o The game is really exciting.
o I was surprised by the ending.
o The rules were confusing at first.
o Grandma was bored.
s graphics | grafics, graphix
s addictive | adictive, addicktive
s challenging | chalenging, challanging
s character | charachter, caracter
s relaxing | relaxxing, rilaxing
P Write about your favourite way to have fun at home (a game, a film, a book, music, cooking). Say what it is, what you like about it, and how it makes you feel. Use at least two -ing adjectives and one -ed adjective correctly. | readers of the Cinema District fan wall | to explain why you enjoy it | 4-7 | 45
p names the activity | game; film; book; music; cooking; drawing; puzzle; board game; series; video; model; building; painting; reading; dancing; lego
p uses -ing adjectives for the thing | exciting; boring; relaxing; amazing; interesting; surprising; challenging; confusing; annoying; frightening
p uses an -ed adjective for a feeling | excited; bored; relaxed; amazed; interested; surprised; annoyed; confused; frightened; tired
p gives a reason | because; \\bso\\b; the best thing
M My favourite way to have fun at home is building model planes. It is quite challenging, because the pieces are tiny. But it is also relaxing, so I do it after homework. The best thing is when the plane is finished and looks amazing. I always feel excited when I paint the last piece.

L 8.2 | A short history of film | Read about the history of cinema and use the past simple passive for events.
W cinema | a place where people watch films | 🎬
W silent film | a film with no sound | 🤫
W projector | a machine that shows films on a screen | 📽️
W animated | made from drawings or models that seem to move | 🎨
W special effects | tricks that make impossible things look real in a film | 🪄
W studio | a place where films are made | 🏢
W audience | the people who watch a film | 👥
W timeline | a line showing events in the order they happened | 📆
G Past simple passive | Use was / were + past participle when the action is more important than who did it. Add by + person if you want to say who did it. | The first films were shown in 1895. / Sound was added in the 1920s. / The film was directed by a woman.
g The first films ___ shown in Paris in 1895. | were | was, are | plural: were + past participle.
g Sound ___ added to films in the 1920s. | was | were, is | singular: was + past participle.
g The first animated film was ___ by hand. | drawn | drew, draw | past participle: drawn.
g Colour films ___ made popular in the 1930s. | were | was, are | plural: were.
g The film was directed ___ a young woman. | by | from, of | passive + by.
g Special effects ___ created with computers. | were | was, are being | plural: were.
g The projector ___ invented by two brothers. | was | were, has | singular: was.
g Many films ___ made in this studio. | were | was, are made | plural: were.
g Was the film ___ in black and white? | made | make, making | was + made.
T From flicker to film | information text
> The Cinema District has a museum, and the first room tells the history of film.
> In 1895, two French brothers, Auguste and Louis Lumière, showed short films to a paying audience in Paris. One film showed a train arriving at a station, and some people in the audience were frightened.
> The first films were silent. Music was played by a pianist in the cinema, and words were shown on cards between the scenes.
> In 1927, a film with spoken words was shown for the first time, and soon silent films disappeared.
> Animated films became popular in the 1930s. Every picture was drawn by hand, so one short film needed thousands of drawings.
> Today, many special effects are made with computers. But in the museum, the old Lumière projector is still kept in a glass case, and next to it is Professor Quill's next clue.
q Who showed films to a paying audience in 1895? | the Lumière brothers | Professor Quill, a pianist | two French brothers, Auguste and Louis Lumière
q Why were some people frightened? | The film showed a train arriving. | The cinema was dark., The music was loud. | One film showed a train arriving at a station
q How did silent films have music? | A pianist played in the cinema. | The film had sound., Nobody played music. | Music was played by a pianist in the cinema
q When was a film with spoken words first shown? | in 1927 | in 1895, in the 1930s | In 1927
q Why did a short animated film need thousands of drawings? | Every picture was drawn by hand. | Computers were slow., The films were very long. | Every picture was drawn by hand
q Where is Professor Quill's clue? | next to the old projector | under a seat, on the screen | next to it is Professor Quill's next clue
t The first films had spoken words. | F | They were silent.
t 'Music was played by a pianist' is in the passive. | T | was + played (by...).
t Today many special effects are made with computers. | T | That is the last fact.
o The first films were shown in 1895.
o Music was played by a pianist.
o Every picture was drawn by hand.
o Sound was added in the 1920s.
s cinema | sinema, cinemma
s projector | projecter, prodjector
s animated | animatted, annimated
s audience | audiance, awdience
s effects | efects, affects
P Make a timeline of another form of entertainment (video games, television, music players, toys). Write at least four events in order with years, using the past simple passive at least three times. | visitors to the Cinema District museum | to show how the entertainment changed over time | 4-7 | 40
p names the form of entertainment | game; television; tv; radio; music; toy; phone; camera; record; film
p uses dates | \\d{4}
p uses the past simple passive | \\b(was|were) \\w+(ed|en|wn|ade|ld|ght|ut)\\b
p shows change over time | first; then; later; today; now; became; by
M The first television pictures were shown in 1926. In the 1950s, televisions were bought by millions of families. Colour television was introduced in the 1960s. The first remote controls were made later, in the 1970s. Today, many programmes are watched on phones and tablets.

L 8.3 | Screen time | Follow a class discussion about screen time and use adverbs of time and frequency.
W screen time | the time you spend looking at screens | 📱
W schedule | a plan of when things will happen | 🗓️
W distract | to stop someone thinking about what they should do | 🐝
W sociable | enjoying being with other people | 🧑‍🤝‍🧑
W bad-tempered | easily annoyed | 😤
W limit | the greatest amount allowed | 🚧
W device | a phone, tablet or computer | 💻
W properly | in the right way | ✅
G Adverbs of frequency and time | Frequency adverbs (always, usually, often, sometimes, rarely, never) go before the main verb but after be. Time phrases (every day, at weekends, after dinner, twice a week) usually go at the end. | I never use my phone in bed. / We usually watch a film at weekends. / She is always tired after screens.
g I ___ use my tablet before school. | never | ever, not | frequency adverb before the verb.
g We usually watch a film ___ weekends. | at | in, on the | at weekends.
g He is ___ bad-tempered after gaming. | often | oftenly, many | after be: is often.
g I play games ___ a week. | twice | two times of, double | twice a week.
g She ___ reads before bed. | always | ever, still | frequency adverb before the verb.
g We switch off all screens ___ dinner. | during | while, until | during + noun.
g I check messages only ___ my homework. | after | while, during | after + noun.
g Do you ___ sleep with your phone? | ever | never, always not | question: ever.
g Screens can ___ you from school work. | distract | distracts, distracting | can + verb.
A Our screen-time schedule | In the Cinema District school, Mr Stern's class plans a screen-time schedule.
a Mr Stern: Too much screen time can make us tired and bad-tempered. Let's make a schedule together. What do you suggest?
a Anya: I think we should never use screens in the hour before bed. Then we can sleep properly.
a Jamal: And no phones during dinner. We usually talk more when the screens are off.
a Anya: On school days, we can play games for one hour, but only after homework.
a Jamal: At weekends it can be two hours, because we have more free time.
a Mr Stern: Good. Anything else?
a Anya: Yes! Every Sunday we should do something outside with no devices at all. Maybe a walk or a bike ride.
l Why does Mr Stern want a schedule? | Too much screen time can make us tired and bad-tempered. | The school has no computers., The class wants more games. | Too much screen time can make us tired and bad-tempered.
l When should they never use screens? | in the hour before bed | on Sundays, after school | never use screens in the hour before bed
l What do people usually do when screens are off at dinner? | talk more | eat faster, sleep | We usually talk more when the screens are off.
l How long can they play games on school days? | one hour, after homework | two hours, no time at all | for one hour, but only after homework
l Why can they have more time at weekends? | They have more free time. | There is no homework ever., Parents are at work. | because we have more free time
l What should they do every Sunday? | something outside with no devices | play a long game, watch a film | Every Sunday we should do something outside
T Mia's screen diary | diary
> Noor finds a screen-time diary on the classroom wall. It belongs to a girl called Mia.
> Monday: I watched videos for two hours after school and didn't finish my homework. I was bad-tempered at dinner.
> Tuesday: I put my tablet in the kitchen before bed. I slept properly for the first time this week!
> Wednesday: I usually play games on Wednesdays, but today I went to the park with my sister instead. We rarely do that.
> Thursday: I used the computer for my project, which was fine, but I was often distracted by messages.
> Friday: Our family never uses screens during dinner now. Dad told the funniest story about his school.
> My plan for next week: always finish homework first, and switch off the tablet at eight o'clock.
q What happened on Monday? | Mia watched videos for two hours and didn't finish her homework. | She went to the park., She slept well. | I watched videos for two hours
q Why did Mia sleep properly on Tuesday? | She left her tablet in the kitchen. | She was very tired., She read a book. | I put my tablet in the kitchen before bed.
q What did Mia do instead of playing games on Wednesday? | went to the park with her sister | watched a film, did a project | I went to the park with my sister instead.
q What distracted her on Thursday? | messages | her sister, the park | I was often distracted by messages.
q What is the new rule at dinner? | Nobody uses screens. | Everyone watches TV., Only Dad uses a phone. | Our family never uses screens during dinner now.
q What will Mia always do first next week? | finish her homework | play a game, call a friend | always finish homework first
t Mia goes to the park with her sister very often. | F | We rarely do that.
t Using a screen for a project can be useful. | T | which was fine
t Mia's plan uses a frequency adverb. | T | always finish homework first
o I never use screens before bed.
o We usually talk more at dinner.
o She was often distracted by messages.
o I play games twice a week.
s schedule | shedule, schedual
s distracted | distrackted, distracted
s sociable | sociabel, socialble
s properly | propperly, proprely
s device | devise, divice
P Write your own screen-time schedule for one week. Give at least four rules with adverbs of frequency or time phrases, and explain one rule with because. | your family | to help everyone use screens in a healthy way | 4-7 | 45
p uses adverbs of frequency | always; usually; often; sometimes; rarely; never
p uses time phrases | every day; at weekends; on (monday|tuesday|wednesday|thursday|friday|saturday|sunday|school days); after (dinner|school|homework); before (bed|school); a week; a day; during
p names screens or devices | screen; phone; tablet; computer; tv; television; game; device; laptop
p explains a rule | because; \\bso\\b; so that
M On school days, I will only use my tablet after homework, for one hour. I will never take my phone to bed, because I want to sleep properly. We always switch off the TV during dinner. At weekends, I can play games for two hours. Every Sunday, we usually go cycling with no devices.

L 8.4 | Creating film scenes | Plan film scenes on a storyboard and write dialogue with correct speech punctuation.
W storyboard | a set of drawings that plan the scenes of a film | 🎞️
W scene | one part of a film in one place | 🎬
W trailer | a short film that advertises a new film | 🍿
W thought bubble | a shape that shows what a character is thinking | 💭
W dialogue | the words that characters say | 💬
W sound effect | a sound added to a film, like thunder | 🔊
W close-up | a picture taken very near to something | 🔍
W genre | a type of film, like comedy or adventure | 🗂️
G Punctuating direct speech | Put the spoken words inside speech marks. Put a comma, full stop, question mark or exclamation mark inside the speech marks. Use said, asked or shouted + the speaker. | 'Wait for me!' shouted Tom. / 'Where are we?' asked Mia. / 'It's dark,' said Dad.
g ___Where is the key?' asked Ali. | ' | ", ( | speech starts with a speech mark.
g 'It's too dark___' said Mum. | , | ., ! | a comma before said.
g 'Help!___ shouted the boy. | ' | ., , | close the speech marks after !.
g 'Are you ready?' ___ the director. | asked | said?, told | a question: asked.
g 'Quiet, everyone,' ___ the teacher. | said | asked, told | a statement: said.
g 'Run!' ___ Leo. | shouted | asked, whispered quietly | an exclamation: shouted.
g The first ___ shows a dark castle. | scene | genre, trailer | one part of the film: scene.
g A funny film is a ___. | comedy | thriller, documentary | the genre: comedy.
g We drew a ___ to plan the film. | storyboard | trailer, sound effect | drawings that plan a film: storyboard.
T The haunted lift | storyboard
> In the Cinema District studio, Leo and Noor find a storyboard for a short comedy film.
> Scene 1: A tall, dark hotel. Thunder. Three brothers arrive with heavy suitcases. 'This is the cheapest hotel in the city,' said Dad.
> Scene 2: The lift doors open with a loud creak. A sign says: ROOM 13 – TOP FLOOR. 'I'm not going in there,' whispered the youngest brother, Pip.
> Scene 3: Close-up of the lift buttons. They light up on their own. 'Who pressed that?' asked Max.
> Scene 4: The lift stops between two floors. The lights go out. A thought bubble above Pip: Why did I come here?
> Scene 5: The lights come back on. A small dog is sitting on the buttons, wagging its tail. 'So you're the ghost!' laughed Dad.
q What genre is the film? | a comedy | a documentary, a news report | a storyboard for a short comedy film
q Why did the family choose the hotel? | It was the cheapest. | It was the biggest., It had a pool. | 'This is the cheapest hotel in the city,' said Dad.
q Who didn't want to go in the lift? | Pip | Max, Dad | whispered the youngest brother, Pip
q What happens in the close-up scene? | The buttons light up on their own. | The dog barks., Dad laughs. | Close-up of the lift buttons. They light up on their own.
q What is in the thought bubble? | Pip thinking 'Why did I come here?' | Dad's plan, a map of the hotel | A thought bubble above Pip
q Who was pressing the buttons? | a small dog | a ghost, Max | A small dog is sitting on the buttons
t Each scene has a number and a short description. | T | Scene 1 to Scene 5.
t 'Who pressed that?' asked Max. is punctuated correctly. | T | question mark inside the speech marks, then asked.
t The film ends with a real ghost. | F | It is a dog.
o 'Wait for me!' shouted Pip.
o 'Who pressed that?' asked Max.
o 'So you're the ghost!' laughed Dad.
o The lift stops between two floors.
s storyboard | storybored, story-bord
s dialogue | dialog, dialouge
s scene | seen, sene
s whispered | wispered, whisperd
s genre | jenre, genra
P Continue the storyboard with three more scenes (Scene 6, 7 and 8). For each scene, write one sentence about what we see and one line of dialogue with correct speech punctuation. | the film crew in the Cinema District studio | to plan the next part of the film | 6-9 | 50
p numbers the scenes | scene 6; scene 7; scene 8
p uses speech marks | ['‘’“”"]
p uses a speaking verb | said; asked; shouted; whispered; laughed; cried; replied
p describes what we see | close-up; we see; the (lift|door|dog|lights|room|hotel)|in the
M Scene 6: The dog runs out of the lift and down a long corridor. 'Come back!' shouted Max. Scene 7: The family follows the dog into Room 13. It is full of balloons. 'What is this?' asked Pip. Scene 8: The hotel owner jumps out with a cake. 'Happy birthday, Pip!' everyone said.

L 8.5 | The valley of giants | Read an adventure extract, notice how tension is built and predict what happens next.
W dinosaur | a very large animal that lived millions of years ago | 🦖
W fossil | the shape of a very old animal or plant kept in rock | 🦴
W ancient | very old | 🏺
W footprint | a mark made by a foot | 👣
W tremble | to shake a little because of fear or cold | 🫨
W valley | low land between hills or mountains | 🏞️
W freeze | to stop moving suddenly | 🧊
W enormous | extremely big | 🐘
G Building tension | Writers build tension with short sentences, sounds, details that come closer and closer, and questions the reader wants answered. | Silence. / Then the ground trembled. / Something was moving behind the trees.
g ___, the ground began to tremble. | Suddenly | Sudden, Suddenness | an adverb to start a sentence.
g Silence. ___ a branch snapped. | Then | Than, That | Then = next.
g Something ___ moving behind the trees. | was | were, is | something + was.
g The footprints were ___ than a car. | bigger | more big, biggest | comparative: bigger.
g Nobody ___. Nobody breathed. | moved | move, moving | past simple: moved.
g It was the most ___ animal she had ever seen. | enormous | enormously, enormity | adjective after the most.
g Her hands began ___ tremble. | to | for, at | began to + verb.
g They ___ still and listened. | froze | freezed, frozen | freeze - froze.
g What ___ they find in the valley? | will | would to, are | prediction question: will.
T The valley of giants | adventure story
> The last door of the Cinema District led to a virtual reality room. When Noor put on the headset, she was standing in a hot, green valley full of giant ferns.
> 'Leo?' she called. Her voice sounded strange in the heavy air.
> 'Over here,' said Leo. He was kneeling next to a footprint in the mud. It was wider than a car tyre and it had three long toes.
> 'It's only a game,' said Noor. But her hands were trembling.
> Then they heard it. A low sound, like a drum, far away. Boom. Then again, closer. Boom. The water in the footprint began to shake in small circles.
> Leo stood up slowly. 'Noor,' he whispered. 'Don't move.'
> Through the ferns, a head appeared, higher than the trees. Enormous yellow eyes looked down. And then the dinosaur did something that neither of them expected: it lowered its head and gently dropped a small golden key at Noor's feet.
q Where was Noor when she put on the headset? | in a hot, green valley | in a cold cave, on a ship | standing in a hot, green valley full of giant ferns
q What did Leo find? | a huge footprint in the mud | a fossil, a map | kneeling next to a footprint in the mud
q How big was the footprint? | wider than a car tyre | as small as a hand, as big as a house | It was wider than a car tyre
q What made the water in the footprint shake? | the dinosaur's heavy steps | the wind, Leo's hand | Boom ... The water in the footprint began to shake
q Why did Leo tell Noor not to move? | He was afraid the dinosaur would see them. | He wanted to take a photo., She was standing on a fossil. | He sensed danger coming closer.
q What did the dinosaur do in the end? | It dropped a golden key at Noor's feet. | It ran away., It attacked them. | gently dropped a small golden key at Noor's feet
q How does the writer build tension with the sound? | It gets closer and closer. | It stops suddenly., It is very quiet all the time. | Boom. Then again, closer. Boom.
t Noor was completely calm. | F | Her hands were trembling.
t 'Boom.' is a very short sentence that builds tension. | T | Short sentences make readers feel uneasy.
t The ending is a surprise. | T | neither of them expected
o Then they heard it.
o Her hands were trembling.
o The footprint was wider than a car tyre.
o Don't move.
s dinosaur | dinasaur, dinosour
s footprint | footprnit, foot-print
s enormous | enormus, inormous
s trembling | trembeling, tremblin
s valley | vally, valey
P Write a short adventure scene where explorers meet something surprising. Build tension with at least two short sentences, a sound that comes closer, and an unexpected ending. | readers of the Cinema District story wall | to keep them excited until the last line | 6-10 | 60
p uses short sentences for tension | (^|[.!?] )[A-Z][a-z]+[.!]
p uses a sound | boom; crack; snap; rumble; roar; thud; crash; splash; creak; hiss; scratch; knock; bang; buzz; howl; sound; noise
p shows something coming closer | closer; nearer; came towards; louder; appeared
p has a surprise at the end | but; suddenly; then; unexpected; instead; to (our|their|her|his) surprise
M The cave was cold and dark. Mia held the torch tightly. Silence. Then they heard a scratching sound, far away. Scratch. Then closer. Scratch, scratch. The torch began to shake in her hand. Something was coming towards them along the wall. Tom grabbed her arm. And then, out of the shadows, came a tiny white kitten, carrying the lost map in its mouth.

L 8.6 | Film review | Write a film or game review that describes the story and gives a recommendation.
W review | a piece of writing that gives an opinion about a film, book or game | ⭐
W plot | what happens in a story | 🗺️
W director | the person who makes a film | 🎬
W recommend | to say that something is good and someone should try it | 👍
W rating | a score, often given in stars | 🌟
W hilarious | extremely funny | 😂
W gripping | so exciting that you can't stop watching | 🎢
W predictable | easy to guess what will happen | 🔮
G Writing a review | Give the title and genre, a short summary of the plot without the ending, what you liked and didn't like, and a recommendation with a rating. Use the present simple to tell the plot. | 'Lost Robot' is an animated adventure. / A small robot gets lost in a big city. / I would recommend it to anyone who likes...
g 'Lost Robot' ___ an animated adventure. | is | was being, are | present simple: is.
g In the film, a robot ___ lost in a big city. | gets | got, getting | present simple for the plot.
g I would recommend it ___ anyone who loves animals. | to | for, at | recommend it to someone.
g The ending was a bit ___, so I guessed it. | predictable | gripping, hilarious | easy to guess: predictable.
g The jokes were ___. I laughed all the time. | hilarious | boring, predictable | very funny: hilarious.
g I give it four ___ of five. | out | from, in | four out of five.
g It ___ by a young director from Brazil. | was directed | directed, is directing | passive: was directed.
g The best ___ was the race at the end. | scene | genre, rating | one part: scene.
g I ___ enjoyed the music. | really | real, reals | adverb before the verb.
T The Cinema District review wall | reviews
> At the end of the Cinema District, explorers leave reviews of films they have seen.
> 'Paper Planes' is a family drama about a boy who wants to win a paper plane competition. The plot is simple but gripping, and the scenes in the sky are beautiful. The only problem is that the ending is a bit predictable. I would recommend it to anyone who likes stories about friendship. Rating: 4 out of 5. – Sami
> 'Space Cats' is an animated comedy. Three cats accidentally fly a rocket to the Moon. The jokes are hilarious and the music is great, but it is too long for small children. Rating: 3 out of 5. – Ella
> Below the reviews, the last piece of the Cinema District map is pinned with a golden star.
q What genre is 'Paper Planes'? | a family drama | a comedy, a horror film | a family drama
q What does Sami think of the ending? | It is a bit predictable. | It is surprising., It is hilarious. | the ending is a bit predictable
q Who would Sami recommend the film to? | people who like stories about friendship | small children, people who like horror | anyone who likes stories about friendship
q What happens in 'Space Cats'? | Three cats fly a rocket to the Moon. | A boy wins a competition., Cats build a town. | Three cats accidentally fly a rocket to the Moon.
q What is Ella's problem with 'Space Cats'? | It is too long for small children. | The jokes are bad., The music is boring. | it is too long for small children
q Which film got the higher rating? | 'Paper Planes' | 'Space Cats', They got the same rating. | 4 out of 5 against 3 out of 5
t Both reviews give a rating. | T | 4 out of 5 and 3 out of 5.
t The reviews tell the ending of the films. | F | They only give a short summary.
t The plots are told in the present simple. | T | wants, fly
o I would recommend it to my friends.
o The jokes are hilarious.
o The ending is a bit predictable.
o I give it four out of five.
s review | reveiw, reviw
s recommend | recomend, reccommend
s hilarious | hillarious, hilarius
s predictable | predictible, predictabel
s director | directer, derector
P Write a review of a film, series, book or video game you know. Give the title and genre, a short summary of the plot (don't give away the ending), what you liked and didn't like, a recommendation and a rating. | other explorers on the review wall | to help them decide whether to watch or play it | 5-8 | 60
p gives the title and genre | is a; is an; comedy; drama; adventure; animated; fantasy; horror; documentary; game; series; book
p summarises the plot in the present simple | \\b(is about|tells|follows|wants|tries|finds|lives|has to|goes)\\b
p gives a good point and a bad point | but; however; the only problem; i liked; i didn't like; the best
p recommends it | recommend; you should; perfect for; great for
p gives a rating | out of; stars; /10; /5
M 'Moon Garden' is an animated adventure about a girl who finds a secret garden on the Moon. She has to protect it from a greedy company. The pictures are beautiful and the music is gripping. However, the middle part is a bit slow. I would recommend it to anyone who likes nature and space. I give it four out of five stars.
""")),
("Art and Creativity", "Listening, reading and writing", "Art in public places, an orchestra of recycled instruments, plans for a day out, a poem about a building and a story about creative thinking.", parse("""
L 9.1 | Amazing art around us | Listen to descriptions of public artworks and use the present perfect with for and since.
W sculpture | a work of art made from stone, metal or wood | 🗿
W mural | a large painting on a wall | 🖼️
W public | open to everyone | 🏙️
W installation | a work of art made for one space, often with many objects | 🧩
W message | an idea that an artist wants to share | 💌
W abandoned | left empty and not used any more | 🏚️
W decorate | to make something look more beautiful | 🎨
W textiles | cloth and materials made from threads | 🧵
G Present perfect with for and since | Use the present perfect for something that started in the past and is still true now. Use for + a length of time and since + a point in time. | The mural has been here for ten years. / The statue has stood in the square since 1998. / How long have you lived here?
g The mural ___ been on this wall for five years. | has | have, is | it + has.
g The sculpture has stood here ___ 2010. | since | for, from | since + a point in time.
g People have visited the park ___ many years. | for | since, during | for + a length of time.
g How long ___ the artists worked here? | have | has, did | the artists (they) + have.
g I ___ loved this painting since I was six. | have | has, am | I + have.
g The old factory has been empty ___ ten years. | for | since, ago | for + a length of time.
g She has ___ murals for twenty years. | painted | paint, painting | has + past participle.
g The children ___ decorated the wall since Monday. | have | has, are | they + have.
g It has been my favourite ___ last summer. | since | for, ago | since + a point in time.
A An art tour | In the Art Quarter of the Future City, a guide takes Noor and Leo on a tour of three public artworks.
a Guide: Our first stop is the giant whale sculpture in the square. It's made from three thousand plastic bottles that people found on the beach. It has stood here since 2019, and its message is simple: keep our oceans clean.
a Guide: Now look up at that wall. This mural shows the faces of the people who built the city. Local schoolchildren painted it, and it has been here for twelve years.
a Guide: And here is my favourite: an old, abandoned bus station. For five years, artists have decorated it with textiles. Every bench is covered in knitted wool, and the old timetable is made of embroidered flowers.
a Guide: The artists want to show that empty places can become beautiful again. Which one do you like best?
l What is the whale sculpture made from? | plastic bottles found on the beach | metal and stone, old buses | made from three thousand plastic bottles
l Since when has the whale stood in the square? | since 2019 | for 2019 years, since 1990 | It has stood here since 2019
l What is the message of the whale? | Keep our oceans clean. | Whales are dangerous., Buy more bottles. | its message is simple: keep our oceans clean
l Who painted the mural? | local schoolchildren | a famous artist, the guide | Local schoolchildren painted it
l How long have artists decorated the bus station? | for five years | for twelve years, since 2019 | For five years, artists have decorated it
l What do the artists want to show? | Empty places can become beautiful again. | Buses are old., Wool is cheap. | empty places can become beautiful again
T Art in our streets | blog post
> Lina writes about public art for the Art Quarter blog.
> I have lived in the Art Quarter since I was born, and I have watched it change. Ten years ago, the streets were grey. Now there is art everywhere.
> Public art is for everyone. You don't need a ticket, and you don't need to be quiet like in a museum. Some artworks make you smile. Others make you think about a problem, like plastic in the sea or how lonely cities can be.
> Not everyone agrees. Some people think painting on old buildings is messy. But when artists work together with the people who live there, I think public art makes a place feel like home.
> At the end of the post is a photo of a door with a painted key, and the words: 'Your next clue has been waiting here for a long time.'
q How long has Lina lived in the Art Quarter? | since she was born | for one year, since last summer | I have lived in the Art Quarter since I was born
q What were the streets like ten years ago? | grey | full of art, very noisy | Ten years ago, the streets were grey.
q How is public art different from a museum? | You don't need a ticket or to be quiet. | It is more expensive., You can't take photos. | You don't need a ticket, and you don't need to be quiet
q What do some people think about painting old buildings? | It is messy. | It is too quiet., It is too expensive. | Some people think painting on old buildings is messy.
q When does Lina think public art works best? | when artists work with the local people | when it is very big, when it is in a museum | when artists work together with the people who live there
t Lina gives more than one opinion about public art. | T | She mentions people who disagree.
t All public art makes you smile. | F | Others make you think about a problem.
t 'I have lived here since I was born' is the present perfect. | T | have + lived.
o The mural has been here for twelve years.
o I have lived here since I was born.
o The sculpture is made from plastic bottles.
o Public art is for everyone.
s sculpture | sculpchure, skulpture
s mural | murral, murel
s installation | instalation, installasion
s abandoned | abandonned, abandond
s decorate | decorait, decoratte
P Describe a piece of public art (real or imagined): what it is made of, how long it has been there, what it shows and what message it has. Use the present perfect with for or since at least twice. | readers of the Art Quarter blog | to make them want to go and see it | 5-8 | 50
p says what the artwork is and what it is made of | sculpture; mural; painting; statue; installation; made (of|from); metal; stone; paint; wood; plastic
p uses the present perfect with for or since | \\b(has|have) (\\w+ )?(been|stood|lived|decorated|painted|watched|loved)\\b[^.]*\\b(for|since)\\b
p uses for or since a second time | (for|since)[\\s\\S]*(for|since)
p explains the message or meaning | message; shows; means; want(s)? to; makes (you|people)
M In the park near my school there is a sculpture of a giant hand made from old bicycle parts. It has stood there since 2015, and children have climbed on it for years. The hand is holding a small green tree. I think the message is that we must look after nature. It has been my favourite place to meet friends since I was eight.

L 9.2 | The rubbish orchestra | Read an article about instruments made from rubbish and tell concrete nouns from abstract nouns.
W orchestra | a large group of musicians who play together | 🎻
W recycled | made from something that was used before | ♻️
W instrument | an object you play to make music, like a violin | 🎺
W landfill | a large place where rubbish is buried | 🗑️
W tune | a series of musical notes | 🎵
W hope | a feeling that good things can happen | 🌈
W pride | the good feeling when you do something well | 🏅
W talent | a natural ability to do something well | ✨
G Concrete and abstract nouns | Concrete nouns are things you can see or touch (violin, bottle, stage). Abstract nouns are ideas and feelings you can't touch (hope, pride, talent, friendship). Many abstract nouns end in -ness, -ship, -ment, -ion or -ity. | The violin is made from a tin. (concrete) / Music gives the children hope. (abstract)
g ___ is an abstract noun. | Friendship | Drum, Bottle | you can't touch friendship.
g The ___ was made from an old oil can. | cello | hope, pride | a thing you can touch: concrete.
g The orchestra gave the town a feeling of ___. | pride | proud, proudly | noun form: pride.
g Their ___ grew every year. | confidence | confident, confidently | noun form: confidence.
g The children ___ played in many countries since 2012. | have | has, are | they + have.
g The concert filled everyone with ___. | happiness | happy, happily | -ness noun.
g A ___ is a concrete noun. | guitar | kindness, freedom | you can touch a guitar.
g The teacher believed in their ___. | talent | talented, talents of | noun after their.
g The ___ is next to the village. | landfill | hope, talent | a place you can see: concrete.
T Music from the landfill | article
> In the Art Quarter concert hall, a poster tells the story of a very unusual orchestra.
> Near a village in South America there is a huge landfill. Many families live next to it and collect rubbish to sell. There was no money for musical instruments, so a music teacher had an idea: why not make them from the rubbish?
> A carpenter helped him. They made violins from old cake tins and wooden spoons, a cello from an oil can, and flutes from water pipes and coins. The sound was surprisingly beautiful.
> Since then, the young musicians have played in many countries around the world. 'People throw away rubbish,' says one violinist, 'but they shouldn't throw away people.'
> The orchestra has given the children more than music. It has given them confidence, friendship and hope.
> Under the poster is a small flute made from a pipe. When Leo blows it, it plays three notes: the code for the next door.
q Why did the village have no instruments? | There was no money for them. | Nobody liked music., The landfill was too noisy. | There was no money for musical instruments
q Who helped the music teacher? | a carpenter | a famous singer, a doctor | A carpenter helped him.
q What was the cello made from? | an oil can | a cake tin, water pipes | a cello from an oil can
q What have the musicians done since then? | played in many countries | built a new school, closed the landfill | the young musicians have played in many countries
q What does the violinist's quote mean? | People are valuable, even if they are poor. | Rubbish is useful., Violins are cheap. | they shouldn't throw away people
q Which three abstract nouns does the orchestra give the children? | confidence, friendship and hope | tins, spoons and pipes, money, rubbish and coins | It has given them confidence, friendship and hope.
t The instruments sounded terrible. | F | The sound was surprisingly beautiful.
t 'Oil can' is a concrete noun. | T | You can see and touch it.
t 'Hope' is a concrete noun. | F | It is an abstract noun.
o The violin was made from a cake tin.
o The orchestra has given them hope.
o They have played in many countries.
o The sound was surprisingly beautiful.
s orchestra | orkestra, orchestera
s instrument | instrumant, insturment
s recycled | recicled, recycleed
s confidence | confidance, confidense
s friendship | frendship, freindship
P Write instructions for making a musical instrument from recycled things. Give the materials, at least four steps with imperatives, and say how to change the sound. End with one sentence using an abstract noun about how music makes people feel. | younger children at a recycling workshop | to help them make their own instrument | 6-9 | 60
p lists materials | you need; materials; bottle; tin; can; box; rubber band; rice; paper; pipe; spoon; lid; string
p uses imperatives for steps | \\b(take|put|fill|cut|stretch|tape|glue|cover|shake|tie|add|close|decorate)\\b
p uses order words | first; then; next; after that; finally
p explains how to change the sound | sound; louder; quieter; higher; lower; more; less
p uses an abstract noun | happiness; joy; hope; pride; confidence; friendship; fun; excitement; peace
M You need an empty plastic bottle, some dry rice, tape and coloured paper. First, take the bottle and make sure it is clean and dry. Then put two spoons of rice inside. Next, close the lid and cover it with tape. After that, decorate the bottle with coloured paper. Finally, shake it to make a rhythm. For a louder sound, add more rice. Playing music together gives everyone a feeling of joy.

L 9.3 | A day out for the arts | Follow a conversation about plans and use present tenses with a future meaning.
W itinerary | a plan of a journey or a day out | 🗺️
W exhibition | a show of art or objects for the public | 🖼️
W workshop | a class where you make or practice something | 🛠️
W performance | a show of music, dance or theatre | 🎭
W gallery | a building where art is shown | 🏛️
W arrangement | a plan for something to happen | 📋
W timetable | a list of times when things happen | 🕘
W ticket | a piece of paper that lets you enter a place | 🎫
G Present tenses with a future meaning | Use the present continuous for fixed personal arrangements (We're meeting at nine). Use the present simple for timetables and programmes (The museum opens at ten. The show starts at 3 p.m.). | We're visiting the gallery on Saturday. / The train leaves at 8.15. / The workshop begins at two.
g We ___ meeting Grandma at the station at nine. | are | do, will be meet | arrangement: present continuous.
g The museum ___ at ten o'clock. | opens | is opening, open | timetable: present simple.
g The dance show ___ at three. | starts | is starting to, start | programme: present simple.
g What ___ you doing on Saturday? | are | do, will | arrangement question: are you doing.
g I'm ___ a painting workshop after lunch. | doing | do, done | present continuous.
g The last bus ___ at six fifteen. | leaves | is leaving at, leave | timetable: present simple.
g ___ the gallery close at five? | Does | Is, Do | present simple question: Does.
g My cousins ___ coming with us. | are | is, do | they + are + -ing.
g We ___ having lunch in the park. | are | is, do | present continuous for a plan.
A Dom's plans | Dom is planning a day out in the Art Quarter for his cousins, who are visiting from another city. He talks to Noor.
a Noor: So what are you doing with your cousins on Wednesday?
a Dom: In the morning we're going to the Glass Gallery. It opens at ten, and there's a new exhibition of glass birds.
a Noor: Lovely. And then?
a Dom: At twelve we're having lunch at the street market. After that, my cousin Aya is doing a pottery workshop. It starts at two and lasts one hour.
a Noor: What about your other cousin? He loves music.
a Dom: Yes, Ben's coming with me to the drum performance in the square. It begins at half past two. Then we're all meeting at the fountain at four.
a Noor: Don't forget the last tram leaves at six!
l Where are they going on Wednesday morning? | the Glass Gallery | the street market, the fountain | we're going to the Glass Gallery
l What time does the gallery open? | at ten | at twelve, at two | It opens at ten
l Where are they having lunch? | at the street market | at the gallery, at home | we're having lunch at the street market
l What is Aya doing in the afternoon? | a pottery workshop | a drum performance, a dance class | my cousin Aya is doing a pottery workshop
l When does the drum performance begin? | at half past two | at two, at four | It begins at half past two.
l What time does the last tram leave? | at six | at four, at ten | the last tram leaves at six
T The Art Quarter programme | programme
> SATURDAY IN THE ART QUARTER
> 9.30 – The Glass Gallery opens. Exhibition: 'Birds of Light'.
> 11.00 – Street painting workshop for children (bring old clothes!). The workshop lasts 90 minutes.
> 13.00 – Lunch at the street market. Food from twelve countries.
> 14.30 – Shadow puppet performance in the old bus station.
> 16.00 – Open-air orchestra in the square, playing recycled instruments.
> 18.00 – All galleries close. The last tram leaves the square at 18.20.
> On the back of the programme, someone has written in pencil: 'Professor Quill is coming to the 16.00 concert. Don't be late.'
q What time does the Glass Gallery open? | 9.30 | 11.00, 18.00 | 9.30 – The Glass Gallery opens.
q What should you bring to the street painting workshop? | old clothes | a ticket, an umbrella | bring old clothes!
q How long does the workshop last? | 90 minutes | one hour, all day | The workshop lasts 90 minutes.
q Where is the shadow puppet performance? | in the old bus station | in the square, in the Glass Gallery | in the old bus station
q What is happening at four o'clock? | an open-air orchestra plays recycled instruments | the galleries close, lunch at the market | 16.00 – Open-air orchestra in the square
q Who is coming to the concert? | Professor Quill | Dom's cousins, the guide | Professor Quill is coming to the 16.00 concert.
t The programme uses the present simple for timetabled events. | T | opens, lasts, leaves, close
t The last tram leaves at 18.00. | F | It leaves at 18.20.
t 'Professor Quill is coming' is a personal arrangement. | T | present continuous for a plan.
o We're visiting the gallery on Saturday.
o The museum opens at ten.
o The workshop lasts ninety minutes.
o We're meeting at the fountain at four.
s exhibition | exibition, exhibitian
s itinerary | itinery, itinarary
s performance | performence, preformance
s gallery | galery, gallary
s arrangement | arangement, arrangment
P Plan a day out for visitors to your town or city. Write an itinerary with at least four times. Use the present simple for timetables (opens, starts, leaves) and the present continuous for your arrangements (we're meeting, we're having lunch). | visitors coming to your town | to show them a fun day out with art and culture | 5-8 | 55
p includes times | \\d{1,2}(\\.|:)\\d{2}; \\d{1,2} ?(am|pm|a\\.m\\.|p\\.m\\.); o'clock; half past
p uses the present simple for timetables | \\b(opens|starts|begins|leaves|closes|finishes|lasts)\\b
p uses the present continuous for arrangements | \\b(we're|we are|i'm|i am|they're|they are|is|are) \\w+ing\\b
p names cultural places or events | museum; gallery; theatre; concert; workshop; exhibition; market; show; performance; park; temple
M On Sunday we're showing our visitors the old town. At 9.00 we're meeting at the station. The history museum opens at 9.30, and there is an exhibition of old photos. At 12.00 we're having lunch at the night market. The water puppet show starts at 3 p.m. Then we're walking around the lake. The last bus leaves at 7.30.

L 9.4 | Amazing architecture | Read a poem about a building and use similes with like and as.
W architecture | the design of buildings | 🏛️
W simile | a comparison using like or as | 🔗
W dome | a round roof | 🕌
W spire | a tall, pointed top of a building | ⛪
W reflect | to send back light, like a mirror | 🪞
W curve | a line that bends smoothly | ➰
W tower | a tall, narrow building | 🗼
W glitter | to shine with small flashes of light | ✨
G Similes with like and as | A simile compares two things to make a picture in the reader's mind: like + noun, or as + adjective + as + noun. | The roof is like the sails of a ship. / The tower is as tall as a mountain. / The windows glitter like stars.
g The roof curves ___ a wave. | like | as, than | like + noun.
g The tower is as tall ___ a mountain. | as | like, than | as ... as.
g The windows shine ___ diamonds. | like | as, so | like + noun.
g The dome is as round ___ the moon. | as | like, than | as ... as.
g At night the bridge glitters ___ a necklace. | like | as, as like | like + noun.
g 'The wall is as white as snow' is a ___. | simile | rhyme, verse | comparison with as: simile.
g The building ___ the sky like a mirror. | reflects | reflect, reflecting | it + reflects.
g The spire points up ___ a pencil. | like | as, than | like + noun.
g The hall is as quiet ___ a library. | as | like, than | as ... as.
T The Glass Lantern | poem
> In the middle of the Art Quarter stands a strange new building, and a poem about it is carved into the steps.
> The Glass Lantern
> It rises from the square like a bottle made of light,
> As tall as twenty trees and as thin as a kite.
> By day its walls are mirrors that hold the passing sky,
> The clouds swim across it like fish swimming by.
> Its roof curves like a wave that never reaches shore,
> And a staircase twists inside it like a shell on the sea floor.
> By night it glows like a lantern lifted high,
> As bright as a moon that has fallen from the sky.
q What is the building called? | the Glass Lantern | the Moon Tower, the Shell Hall | The Glass Lantern
q How tall is the building in the poem? | as tall as twenty trees | as tall as a mountain, as tall as a house | As tall as twenty trees
q What do the walls do by day? | They reflect the sky like mirrors. | They glow like a lantern., They change colour. | its walls are mirrors that hold the passing sky
q What is the roof compared to? | a wave | a kite, a shell | Its roof curves like a wave
q What does the staircase look like? | a shell | a kite, a bottle | a staircase twists inside it like a shell
q What does the building look like at night? | a lantern and a fallen moon | a dark mirror, a bottle of water | By night it glows like a lantern
t The poem uses similes with both like and as. | T | like a bottle / as tall as
t The poem says the building is made of stone. | F | It is made of glass and light.
t 'The clouds swim across it like fish' compares clouds to fish. | T | That is a simile.
o The roof curves like a wave.
o The tower is as tall as a mountain.
o The windows shine like stars.
o By night it glows like a lantern.
s architecture | architechture, arkitecture
s simile | similie, simmile
s reflect | reflekt, refflect
s glitter | gliter, glittar
s curve | curv, kurve
P Write a short poem about an amazing building (real or imagined). Describe how it looks by day and by night. Use at least three similes with like or as ... as. | visitors to the Art Quarter | to help them see the building in their minds | 4-8 | 40
p uses a simile with like | \\blike (a|an|the)? ?\\w+
p uses a simile with as ... as | \\bas \\w+ as\\b
p describes the building | roof; wall; window; tower; dome; door; stairs; bridge; spire; glass; stone; light
p describes day and night | by day; by night; at night; in the morning; in the evening; day; night
M The library stands by the river like a giant open book. Its roof is as green as a summer leaf. By day its windows shine like the eyes of a cat. Its stairs climb up like a ladder to the clouds. By night it glows as softly as a candle, and the river carries its light like a gift.

L 9.5 | The girl who drew doors | Read a story about creative thinking and use adjectives in the right order.
W creative | good at making new things or having new ideas | 🎨
W imagination | the ability to make pictures and ideas in your mind | 🌈
W solution | the answer to a problem | 🔑
W curious | wanting to know or learn about something | 🧐
W sketchbook | a book with empty pages for drawing | 📓
W chalk | a soft white or coloured stick for drawing | 🖍️
W pavement | the path at the side of a road where people walk | 🛣️
W unusual | different from what is normal | 🦄
G Order of adjectives | When we use more than one adjective, the usual order is: opinion - size - age - shape - colour - material - noun. | a beautiful big old round blue glass bottle / a strange little green door / a lovely old wooden box
g She found a ___ box. | small old wooden | wooden old small, old wooden small | size - age - material.
g He drew a ___ door. | strange little green | green little strange, little strange green | opinion - size - colour.
g They saw a ___ ball. | big round red | red round big, round big red | size - shape - colour.
g She wore a ___ scarf. | lovely long woollen | woollen long lovely, long woollen lovely | opinion - size - material.
g It was a ___ building. | tall new glass | glass new tall, new tall glass | size - age - material.
g He had a ___ sketchbook. | battered old blue | blue old battered, old blue battered | opinion - age - colour.
g Her drawings were full of ___. | imagination | imagine, imaginative | noun after full of.
g She was ___ about everything. | curious | curiosity, curiously | adjective after was.
g They found a ___ to the problem. | solution | solve, solving | noun after a.
T The girl who drew doors | story
> Wren always carried a battered old blue sketchbook and a box of coloured chalk. Wherever she went, she drew doors: tiny green doors at the bottom of trees, tall red doors on blank walls, round golden doors on the pavement.
> 'Why doors?' her friends asked.
> 'Because a door means there is something on the other side,' said Wren.
> One morning, the Art Quarter had a problem. The concert was starting at four, but the musicians were stuck. A delivery lorry had broken down in the narrow street, and nobody could get past it.
> Everyone was arguing. Wren looked at the lorry for a long time. Then she took out her chalk and drew a big curved arrow on the pavement, round the corner, through the little park and into the square.
> 'There's a door,' she said, pointing at the park's old iron gate. Nobody had opened it for years. The musicians followed the arrow, through the gate, across the grass, and arrived in the square with two minutes to spare.
> That afternoon, at the back of the crowd, an old man with a silver pen smiled. 'Imagination,' said Professor Quill, 'is the best key of all.'
q What did Wren always carry? | a sketchbook and coloured chalk | a camera and a map, a key | a battered old blue sketchbook and a box of coloured chalk
q Why did Wren draw doors? | A door means there is something on the other side. | She liked the colour., Her teacher told her to. | Because a door means there is something on the other side
q What was the problem on the morning of the concert? | A lorry blocked the street. | It was raining., The musicians were ill. | A delivery lorry had broken down in the narrow street
q What did Wren draw on the pavement? | an arrow through the park | a door to the concert hall, a picture of the lorry | a big curved arrow on the pavement
q Which 'door' did she find? | the park's old iron gate | a door in the lorry, a door in the wall | pointing at the park's old iron gate
q When did the musicians arrive? | with two minutes to spare | an hour late, the next day | with two minutes to spare
q What does Professor Quill say is the best key? | imagination | money, a golden key | Imagination is the best key of all.
t Wren drew only one kind of door. | F | tiny green, tall red, round golden doors
t Everyone else found the solution before Wren. | F | Everyone was arguing; Wren found it.
t 'A battered old blue sketchbook' has the adjectives in the right order. | T | opinion - age - colour.
o She drew a strange little green door.
o Wren carried an old blue sketchbook.
o Imagination is the best key of all.
o The musicians followed the arrow.
s imagination | imaganation, imaginasion
s creative | creatife, creetive
s curious | curius, curiouse
s solution | solusion, soluton
s pavement | pavment, pavemant
P Write a short story about someone who solves a problem in a creative way. Describe at least two objects with two or three adjectives in the correct order, and explain the clever solution. | readers of the Art Quarter story wall | to show how imagination can solve problems | 6-10 | 65
p describes an object with adjectives in order | \\b(big|small|little|tiny|tall|long|huge)\\b \\b(old|new|young)?\\b ?\\b(red|blue|green|yellow|white|black|brown|orange|purple|silver|golden|wooden|metal|plastic|paper|glass|round|square)\\b
p has a problem | problem; stuck; broke; lost; couldn't; could not; no way; blocked
p explains a creative solution | idea; so she; so he; instead; solution; used; made; drew; built; turned
p tells the story in the past | \\b\\w+ed\\b; \\b(was|were|had|made|saw|found|went|took)\\b
M The class kite was stuck at the top of a tall old tree. Nobody could climb that high, and the long wooden ladder was too short. Everyone was sad. Then Tam had an idea. He took a big red balloon and tied a light paper hook to its string. He let the balloon float up past the branches, and the hook caught the kite. Slowly, he pulled it down. The teacher said it was the most creative solution she had ever seen.

L 9.6 | The treasure of the Future City | Look back on the journey and write a reflective letter using the language of the whole stage.
W reflect | to think carefully about something that has happened | 💭
W journey | travelling from one place to another, or a long experience | 🧭
W achieve | to succeed in doing something | 🏆
W improve | to get better | 📈
W challenge | something difficult that tests you | 🧗
W memorable | easy to remember because it was special | 🌟
W skill | an ability to do something well | 🛠️
W goal | something you want to do in the future | 🎯
G A reflective letter | Use the present perfect for what you have learned and achieved (I have learned...), the past simple for specific moments (The best moment was when...), and will or going to for goals. | I have learned to write a persuasive essay. / The hardest moment was when I gave my talk. / Next year I'm going to read more books in English.
g I ___ learned to use reported speech. | have | has, am | I + have + past participle.
g The best moment ___ when we found the key. | was | has been, is | specific past moment: was.
g I have ___ a lot more confident. | become | became, becomes | have + past participle.
g Next year I'm going ___ write a blog. | to | for, - | going to + verb.
g I ___ never forget the Weather Station. | will | am, have | promise: will.
g My writing has ___ a lot. | improved | improve, improving | has + past participle.
g The hardest challenge was ___ my presentation. | giving | give, gave | was + -ing noun.
g Thank you ___ the clues. | for | to, of | thank you for.
g I have visited nine zones ___ the start of the year. | since | for, during | since + point in time.
T The treasure | story
> At the end of the Art Quarter, the nine pieces of the map fitted together. They showed a small door at the top of the Glass Lantern.
> Noor and Leo climbed the twisting staircase. At the top, behind the little door, there was no gold and no jewels. There was a wooden desk, a lamp, and a large book with an empty cover.
> On the first page, Professor Quill had written: 'You have walked through the whole Future City. You have listened to athletes and astronauts, read about volcanoes and orchestras, and written reports, poems, essays and stories. Your words are the treasure. Fill this book with them.'
> Leo turned the pages. They were already full: every piece of writing they had done on the journey was there, in their own handwriting.
> Noor smiled. 'So the treasure was in us all the time.'
> On the last page, there was one empty space and one instruction: 'Write a letter to the next explorers.'
q How many pieces of the map were there? | nine | six, twelve | the nine pieces of the map fitted together
q Where was the treasure? | behind a small door at the top of the Glass Lantern | under the square, in the Biodome | a small door at the top of the Glass Lantern
q What was behind the door? | a desk, a lamp and a large book | gold and jewels, a robot | a wooden desk, a lamp, and a large book
q What does Professor Quill say the treasure is? | their words | the book's cover, the city | Your words are the treasure.
q What was already in the book? | every piece of writing they had done | photos of the city, maps | every piece of writing they had done on the journey
q What is the last instruction? | Write a letter to the next explorers. | Close the book., Go back to the gate. | Write a letter to the next explorers.
t Noor and Leo found gold at the top of the tower. | F | There was no gold and no jewels.
t The book contained their own writing. | T | in their own handwriting
t Professor Quill's message uses the present perfect. | T | You have walked... You have listened...
o Your words are the treasure.
o We have walked through the whole city.
o The treasure was in us all the time.
o Write a letter to the next explorers.
s journey | jurney, journy
s achieved | acheived, achived
s improved | improoved, improvd
s challenge | chalenge, challange
s memorable | memorible, memmorable
P Write a letter to the next explorers who will start the journey through the Future City. Tell them what you have learned, the best or hardest moment, one piece of advice, and one goal you have for next year. | the next group of explorers | to help and encourage them on their journey | 7-10 | 80
p opens like a letter | dear
p says what the writer has learned with the present perfect | (i have|i've) (learned|learnt|improved|become|written|read|discovered|practiced)
p describes a moment in the past simple | (the best|the hardest|my favourite) (moment|part|lesson) was; when (i|we)
p gives advice | you should; don't; remember to; try to; my advice
p gives a goal for the future | (i'm|i am) going to; i will; i'll; next year; my goal
M Dear new explorers, This year I have learned so much in English. I have written a persuasive essay, a news report and my first poem. The best moment was when I gave my talk about Wangari Maathai in the Hall of Voices. The hardest part was the reported speech, but now I can use it. My advice is to read every text twice and never give up on your writing. Next year I'm going to start an English blog about animals. Good luck on your journey! From Noor
""")),
]
