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
> Before you speak, practise with a partner. Speak slowly, look up from your notes, and remember the ending of words like education and decision: we say 'shun' and 'zhun'.
q How many parts do the best talks have? | three | two, five | The best talks have three clear parts.
q What should you do in the first part? | give the purpose and catch attention | thank the audience, explain your choice | tell your audience the purpose of your talk and catch their attention
q Which is a good way to catch attention? | give a surprising fact | read very fast, look at your notes | ask a question, give a surprising fact or show a picture
q Where does the person's early life belong? | in the second part | in the first part, in the last part | In the second part, give the background
q What do you do at the very end? | sum up and thank the audience | ask a question, show a picture | sum up your talk in one sentence and thank your audience
q What should you do before you speak? | practise with a partner | write a longer talk, learn it in one minute | Before you speak, practise with a partner.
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
]
