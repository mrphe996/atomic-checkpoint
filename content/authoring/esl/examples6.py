# -*- coding: utf-8 -*-
"""English Stage 6: one example sentence, one example question and a small picture scene (2-3 emojis that move together in the
video and the practice box) for every new word. Camday's own sentences, set in the Future City story.
EX[lesson][word] = (sentence, question, scene)"""

EX = {}

def put(sec, rows):
    EX[sec] = {w: (s, q, e) for w, s, q, e in (r.split(" | ") for r in rows.strip().split("\n"))}

put("1.1", """
nervous | Leo felt nervous before the gate opened. | Do you feel nervous before a test? | 😬🚪
awesome | The view from the top of the city was awesome. | What is the most awesome place you have seen? | 🤩🏙️
pollution | Smoke from old cars causes air pollution. | How can we stop pollution in our city? | 🚗💨🌫️
harm | Plastic in the sea can harm turtles. | What can harm a young plant? | 🐢🛍️
starve | Without food, the birds would starve in winter. | Why do some animals starve in winter? | 🐦❄️
mean | It is mean to laugh when someone falls over. | Has anyone been mean to you? | 😠🤕
scratch | The cat gave Leo a small scratch on his hand. | How did you get that scratch? | 🐱✋
bully | A bully pushed Noor's friend in the playground. | What should you do if you see a bully? | 😤🧒
""")
put("1.2", """
equator | It is hot all year near the equator. | Which countries are on the equator? | 🌍☀️
latitude | Hanoi is at a latitude of about 21 degrees north. | What is the latitude of your city? | 🌐➖
longitude | Lines of longitude run from the North Pole to the South Pole. | How many lines of longitude are on the globe? | 🌐↕️
degree | The map point is 10 degrees north of the equator. | How many degrees are there in a circle? | 📐🌍
coordinate | Noor typed the coordinates into the map. | What are the coordinates of the treasure? | 📍🗺️
parallel | The two railway lines are parallel. | Are these two roads parallel? | 🛤️📏
pole | Polar bears live near the North Pole. | Which animals live near the South Pole? | 🐻‍❄️🧭
continent | Asia is the biggest continent. | Which continent do you live on? | 🌏🗺️
""")
put("1.3", """
admire | I admire my grandmother because she is very brave. | Who do you admire most? | 👵💪
activist | The young activist asked people to save the forest. | What does an activist do? | 🧑‍🎤🌳
campaign | The children started a campaign to clean the beach. | Would you join a campaign to plant trees? | 📢🏖️
protest | People marched to protest about dirty air. | Why did the people protest? | ✊🪧
ban | The city decided to ban plastic bags. | Should schools ban phones in class? | 🚫🛍️
media | The story was in all the media: TV, radio and the internet. | Which media do you use most? | 📺📻💻
audience | The audience clapped at the end of the talk. | How big was the audience? | 👏👥
decision | Choosing a new school was a big decision. | What is the hardest decision you have made? | 🤔🔀
""")
put("1.4", """
amazement | Kofi looked down at the city in amazement. | What made you stare in amazement? | 😲🏙️
terror | The loud thunder filled the puppy with terror. | What fills you with terror? | 🐶⛈️
pride | Mai felt great pride when she finished her speech. | When did you feel pride in yourself? | 🎤🏅
bravery | The firefighter got a medal for her bravery. | Who has shown bravery in your family? | 🧑‍🚒🎖️
satisfaction | He smiled with satisfaction at his finished model. | What gives you satisfaction? | 😌🛠️
excitement | The children jumped up and down with excitement. | What fills you with excitement? | 🤸🎉
terrifying | The first ride on the roller coaster was terrifying. | What is the most terrifying ride you know? | 🎢😱
achieve | If you practise every day, you will achieve your goal. | What do you want to achieve this year? | 🎯🏆
""")
put("1.5", """
inherit | River inherited his grey eyes from his dad. | What did you inherit from your parents? | 👀👨‍👦
unusual | River is an unusual name for a boy. | Do you know someone with an unusual name? | 🏞️🏷️
sketch | Mia made a quick sketch of the bridge. | Can you make a sketch of your house? | ✏️🌉
swoop | The eagle swooped down to catch a fish. | Which birds swoop down to catch food? | 🦅🐟
intense | The colours of the sunset were intense. | Have you ever felt an intense pain? | 🌅🔥
tease | His classmates teased him about his name. | Why is it unkind to tease people? | 😝🧒
unique | Every snowflake is unique. | What makes you unique? | ❄️✨
stand out | Her red coat made her stand out in the crowd. | How can a poster stand out on a wall? | 🧥👥
""")
put("1.6", """
meaning | The meaning of my name is 'bright light'. | Do you know the meaning of your name? | 💡📖
research | We did some research about our names on the internet. | How do you do research for a project? | 🔎💻
popular | Football is a popular sport all over the world. | What is the most popular name in your class? | ⚽🌍
reflection | Anh saw her reflection in the lake. | Where can you see your reflection? | 🪞🏞️
heading | Write a big heading at the top of your poster. | What heading will you give your poster? | 🔠📰
generation | Three generations of my family live in our house. | How many generations live in your home? | 👴👨👦
nickname | My friends call me by my nickname, Sunny. | Do you have a nickname? | ☀️😊
origin | The origin of the name 'Leo' is a Latin word for lion. | What is the origin of your name? | 🦁📜
""")
put("2.1", """
racquet | She hit the ball hard with her racquet. | Do you have a tennis racquet? | 🎾🏸
goggles | Swimmers wear goggles to protect their eyes. | Why do swimmers wear goggles? | 🥽🏊
shin pads | Football players wear shin pads under their socks. | Why do football players need shin pads? | ⚽🦵
goalposts | The ball hit one of the goalposts. | How far apart are the goalposts? | 🥅⚽
pitch | The players ran onto the football pitch. | Is there a football pitch near your home? | 🏟️🏃
court | We play basketball on the school court. | What can you play on a court? | 🏀🧱
trunks | He put on his swimming trunks and jumped in. | Where did you leave your swimming trunks? | 🩳🏊
shuttlecock | The shuttlecock flew over the net. | Is a shuttlecock lighter than a ball? | 🏸🪶
""")
put("2.2", """
carbohydrate | Rice and bread are full of carbohydrates. | Which foods are high in carbohydrates? | 🍚🍞
protein | Eggs and beans give us protein for our muscles. | Which food gives you the most protein? | 🥚🫘💪
muscle | Running makes the muscles in your legs stronger. | Which muscle do you use to lift a bag? | 💪🏃
nutrient | Vegetables are full of nutrients. | Which nutrients are in milk? | 🥦🥕
digest | It takes a few hours to digest a big meal. | Why is it hard to run just after a big meal? | 🍽️⏳
thirsty | After the race, Leo was very thirsty. | What do you drink when you are thirsty? | 🥤🏃
energy | A banana gives you energy before a game. | What gives you energy in the morning? | 🍌⚡
bones | Milk helps to keep your bones strong. | How many bones are in the human body? | 🦴🥛
""")
put("2.3", """
warm up | Always warm up before you run. | How do you warm up before sport? | 🤸🔥
stretch | Stretch your arms up to the sky. | Do you stretch after you exercise? | 🙆‍♀️☁️
ankle | Noor hurt her ankle when she fell. | Have you ever hurt your ankle? | 🦶🤕
shoulder | Roll your shoulders back slowly. | Which sports use your shoulders a lot? | 💪🔄
thigh | Your thigh is the top part of your leg. | Which muscles are in your thigh? | 🦵⬆️
hamstring | The runner stretched his hamstring before the race. | Where is your hamstring? | 🦵🏃
rotate | Rotate your arms in big circles. | Can you rotate your head slowly? | 🔄💪
injury | A good warm-up helps to stop injury. | What is the most common sports injury? | 🤕🩹
""")
put("2.4", """
biography | I read a biography of a famous runner. | Whose biography would you like to read? | 📖🏃‍♀️
gymnast | The gymnast did a perfect flip. | What does a gymnast need to be good at? | 🤸‍♀️⭐
champion | She became the world champion at nineteen. | Who is your favourite champion? | 🏆👑
setback | Breaking her leg was a big setback. | How do you deal with a setback? | 🦵🩼
medal | He won a gold medal at the Olympics. | Have you ever won a medal? | 🥇🎉
support | Her family gave her lots of support. | Who gives you support when things are hard? | 🤗👨‍👩‍👧
talent | Amina had a talent for running from an early age. | What is your special talent? | ✨🏃‍♀️
career | His football career lasted fifteen years. | What career would you like to have? | ⚽📅
""")
put("2.5", """
fans | The fans waved their flags and sang. | Are you a fan of a football team? | 🙌🚩
stadium | Thirty thousand people filled the stadium. | Have you ever been to a stadium? | 🏟️👥
cheer | Everyone cheered when the team came out. | What do you shout when you cheer? | 📣😃
tackle | The defender made a strong tackle. | Is it hard to tackle a fast player? | ⚽🦵
striker | The striker scored in the last minute. | Who is the best striker in your team? | ⚽🥅
groan | The fans groaned when the ball missed. | Why did the crowd groan? | 😩⚽
roar | A huge roar came from the crowd. | When do crowds roar? | 🗣️🔊
gasp | Everyone gasped as the ball hit the post. | What made you gasp? | 😮⚽
""")
put("2.6", """
report | Noor wrote a report about sports day. | What will you put in your report? | 📝🏅
event | The relay was the last event of the day. | Which event did you enjoy most? | 📅🏃
relay | Our team won the relay race. | How many runners are in a relay team? | 🏃‍♂️🏃‍♀️🥢
finish line | Tomas crossed the finish line first. | Who crossed the finish line first? | 🏁🏃
score | The final score was three to two. | What was the score at half time? | 🔢⚽
result | The result of the match was a draw. | What was the result of the race? | 📊🏆
record | She broke the school record for the long jump. | Who holds the record in your school? | 📈🥇
team spirit | The Blue team showed great team spirit. | How can you show team spirit? | 🤝💙
""")
put("3.1", """
survive | The Arctic fox can survive in freezing snow. | How do animals survive the winter? | 🦊❄️
freezing | It was freezing on top of the mountain. | What do you wear when it is freezing? | 🥶🏔️
shelter | The hare found shelter under a rock. | Where do birds find shelter in a storm? | 🐇🪨
fur | The fox's thick white fur keeps it warm. | Which animals have thick fur? | 🦊🧥
hibernate | Bears hibernate in caves during the winter. | Which animals hibernate? | 🐻💤
prey | Lemmings are prey for the Arctic fox. | What is the prey of an owl? | 🐭🦊
predator | The wolf is a dangerous predator. | Which predator lives in the sea? | 🐺⚠️
strategy | Hiding in the snow is the hare's best strategy. | What strategy helps you remember new words? | 🧠🗺️
""")
put("3.2", """
food chain | A food chain starts with a plant. | What is the first link in a food chain? | 🌵🦗🦎
producer | A cactus is a producer because it makes its own food. | Why is grass called a producer? | 🌵☀️
consumer | A lizard is a consumer because it eats insects. | Are people consumers? | 🦎🦗
energy | Plants get energy from the sun. | Where do animals get their energy? | ☀️⚡🌱
herbivore | A camel is a herbivore. | Which herbivores live in the desert? | 🐪🌿
carnivore | The fox is a carnivore that hunts at night. | Is a lion a carnivore? | 🦊🍖
decomposer | Worms are decomposers in the soil. | Why do we need decomposers? | 🪱🍂
habitat | The desert is the habitat of the scorpion. | What is the habitat of a frog? | 🏜️🦂
""")
put("3.3", """
carnivorous | A sundew is a carnivorous plant. | Have you ever seen a carnivorous plant? | 🌿🪰
trap | The flytrap closes its leaves to trap a fly. | How does a flytrap trap insects? | 🪤🪰
sticky | The leaves are covered in sticky drops. | What is sticky in your kitchen? | 🍯💧
nectar | Bees drink sweet nectar from flowers. | Which insects drink nectar? | 🐝🌸
lid | The pitcher plant has a lid like a little roof. | Why does the pitcher plant have a lid? | 🫙🌧️
slippery | The inside of the plant is very slippery. | Why are wet floors slippery? | 🧊🪰
digest | The plant slowly digests the insect. | How long does it take to digest a fly? | 🌿⏳
swamp | Many carnivorous plants grow in swamps. | What animals live in a swamp? | 🐸🌾💧
""")
put("3.4", """
mammal | A whale is a mammal, not a fish. | Is a bat a mammal or a bird? | 🐋🍼
reptile | A snake is a reptile with dry, scaly skin. | Which reptile is the biggest? | 🐍🦎
amphibian | A frog is an amphibian. | Where do amphibians lay their eggs? | 🐸💧
invertebrate | A worm is an invertebrate because it has no backbone. | Is a spider an invertebrate? | 🪱🕷️
scales | The crocodile's back is covered in hard scales. | Which animals have scales? | 🐊🛡️
cold-blooded | Lizards are cold-blooded, so they lie in the sun. | Why do cold-blooded animals lie in the sun? | 🦎☀️
lay eggs | Turtles lay eggs in the sand. | Which birds lay the biggest eggs? | 🐢🥚
backbone | Fish, birds and mammals all have a backbone. | Does a jellyfish have a backbone? | 🦴🐟
""")
put("3.5", """
pod | A pod of dolphins swam beside the boat. | How many dolphins are in a pod? | 🐬🐬🐬
migrate | Many whales migrate to warm water in winter. | Which birds migrate in autumn? | 🐋➡️🌡️
marine | Mai's grandfather was a marine scientist. | What does a marine scientist study? | 🌊🔬
plankton | Huge whales eat tiny plankton. | Why is plankton important in the sea? | 🐋🦐
frequency | The whale sang at a very low frequency. | Can people hear every frequency? | 🎵📉
lonely | The whale sounded lonely in the dark sea. | When do you feel lonely? | 🐋🌑
hydrophone | The hydrophone recorded the whale's song. | What can a hydrophone hear? | 🎙️🌊
herd | A herd of elephants walked to the river. | Which animals live in a herd? | 🐘🐘🐘
""")
put("3.6", """
fact file | Noor made a fact file about orangutans. | What will you put in your fact file? | 📇🦧
endangered | Orangutans are endangered animals. | Which animals are endangered in your country? | 🦧⚠️
protect | Rangers protect the forest from fires. | How can we protect wild animals? | 🛡️🌳
diet | An orangutan's diet is mostly fruit. | What is a healthy diet? | 🦧🍌
lifespan | The lifespan of an orangutan is about 40 years. | What is the lifespan of a dog? | ⏳🦧
wildlife | The island is full of amazing wildlife. | What wildlife lives near your home? | 🦜🐒🌴
conservation | Conservation helps rare animals to survive. | Why is conservation important? | 🌳🤝
population | The orangutan population is getting smaller. | What is the population of your city? | 📉🦧
""")
put("4.1", """
gadget | A phone is a useful gadget. | What is your favourite gadget? | 📱✨
device | This small device can play music. | Which device do you use every day? | 🎧📟
charge | I charge my tablet every night. | How long does it take to charge your phone? | 🔌🔋
battery | The battery in the torch is empty. | How long does the battery last? | 🔋⚡
screen | The screen is too bright at night. | How big is your phone's screen? | 📱💡
advantage | One advantage of a bike is that it is cheap. | What is one advantage of a tablet? | 🚲👍
disadvantage | A disadvantage of the old player was its size. | What is a disadvantage of video calls? | 📼👎
headphones | Leo listens to music with his headphones. | Do you use headphones on the bus? | 🎧🎶
""")
put("4.2", """
robot | The robot can carry heavy boxes. | What would you like a robot to do for you? | 🤖📦
invent | Who invented the first telephone? | What would you like to invent? | 💡🛠️
engineer | The engineer fixed the robot's leg. | What does an engineer do? | 👩‍🔧🤖
sensor | A sensor tells the robot when to stop. | Which gadgets have sensors? | 📡🛑
program | Pip's engineers programmed it to speak. | Can you program a computer game? | 💻⌨️
balance | The robot could not balance on one leg. | Can you balance on one leg? | 🤖⚖️
prototype | The first prototype fell over. | Why do engineers build a prototype? | 🧪🤖
develop | The team developed a better robot. | How did the team develop Pip? | 📈🤖
""")
put("4.3", """
invention | The wheel is a very old invention. | What is the best invention ever? | 🛞💡
prediction | My prediction is that cars will fly. | What is your prediction for 2050? | 🔮🚗
solar | Solar panels make electricity from the sun. | Do you have solar panels at home? | ☀️🔋
waste | We throw away too much food waste. | How can we make less waste? | 🗑️🍎
design | She designed a backpack with a lamp. | What would you like to design? | ✏️🎒
solve | This invention will solve a big problem. | How can we solve the traffic problem? | 🧩✅
environment | Electric buses are better for the environment. | How can you help the environment? | 🌍🌱
probably | It will probably rain tomorrow. | Will people probably live on Mars one day? | 🌧️🤔
""")
put("4.4", """
persuade | Hassan wants to persuade readers to agree with him. | How would you persuade your parents to get a pet? | 🗣️👍
essay | Hassan's essay won the writing prize. | What is your essay about? | 📝🏆
opinion | In my opinion, books are better than films. | What is your opinion about homework? | 💭📚
revolutionary | The printing press was a revolutionary invention. | Which invention was revolutionary? | 🖨️⚡
communicate | Phones help us communicate with friends far away. | How do you communicate with your family? | 📞💬
furthermore | Bikes are cheap. Furthermore, they are good for you. | What can you add after furthermore? | 🚲➕
conclusion | Write your opinion again in the conclusion. | What goes in the conclusion of an essay? | 🔚📝
argument | His best argument was that books became cheap. | What is your strongest argument? | 💪💬
""")
put("4.5", """
multi-word verb | 'Give up' is a multi-word verb. | Can you name another multi-word verb? | 🧩🔤
give up | Amara did not give up when her lamp broke. | Have you ever wanted to give up? | 💪🙅
come up with | She came up with a clever idea. | How do you come up with new ideas? | 💡🧠
find out | She wanted to find out how solar lamps work. | How can you find out the answer? | 🔎❓
set up | Amara set up a small lamp business. | What club would you like to set up? | 🏪🔧
run out of | We ran out of candles again. | What do you do when you run out of paper? | 🕯️❌
carry on | She carried on working until midnight. | Why is it hard to carry on when you are tired? | ➡️⏰
turn into | Her small idea turned into a big business. | What can a caterpillar turn into? | 🐛🦋
""")
put("4.6", """
feature | The best feature is the tiny camera. | Which feature do you like most? | ⭐📷
waterproof | This watch is waterproof, so you can swim with it. | Is your watch waterproof? | ⌚💧
portable | A portable speaker is easy to carry. | Why are portable gadgets popular? | 🔊🎒
user | The band beeps to help the user find keys. | What does the user need to do first? | 🧑🔑
recharge | You can recharge it in one hour. | How often do you recharge your tablet? | 🔌🔄
voice control | With voice control, you just say 'Find my keys'. | Which gadgets have voice control? | 🗣️📱
price | The price is 25 dollars. | What is the price of the band? | 🏷️💵
review | I read a review before I bought it. | Do you read a review before you buy something? | ⭐📝
""")
put("5.1", """
save | I save some of my money every week. | What are you saving for? | 🐷🪙
spend | Don't spend all your money at once. | What do you spend your money on? | 💸🛍️
afford | We can't afford a new car this year. | Can you afford these trainers? | 💰❓
bargain | The bike was a bargain at only ten dollars. | What is the best bargain you have found? | 🚲🏷️
pocket money | Leo gets pocket money every Saturday. | Do you get pocket money? | 💵🧒
budget | Make a budget before you go shopping. | How do you plan a budget? | 📋💰
quality | Good quality shoes last longer. | Is quality more important than price? | 👟⭐
last | These boots will last for years. | How long does a phone usually last? | 👢⏳
""")
put("5.2", """
entrepreneur | Ana is a young entrepreneur with a brownie stall. | Would you like to be an entrepreneur? | 👩‍💼🍫
ingredients | The ingredients are eggs, flour, sugar and chocolate. | What ingredients do you need for a cake? | 🥚🍫🧈
cost | The total cost of the ingredients was 20 dollars. | How much does it cost to make one brownie? | 💵🧾
profit | They made a profit of 30 dollars. | How can you make a bigger profit? | 📈💰
charity | All the money went to an animal charity. | Which charity would you help? | 🐶❤️
total | The total was 50 dollars. | What is the total of the two prices? | ➕💵
per | The brownies cost one dollar per piece. | How much is it per person? | 🍫1️⃣
raise money | The class wants to raise money for the shelter. | How could your class raise money? | 💰🐾
""")
put("5.3", """
suggestion | Noor made a great suggestion. | Do you have a suggestion for our trip? | 💡🗣️
vote | The class voted for the garden. | What did you vote for? | ✋🗳️
fair | It is fair that everyone gets a turn. | Is it fair to choose without a vote? | ⚖️😊
equipment | We need new sports equipment. | What equipment do you need for football? | ⚽🥅
share | We can share the books with the other class. | What do you share with your friends? | 🤝📚
agree | I agree with your idea. | Do you agree with me? | 👍🙂
disagree | I disagree, because it is too expensive. | Why do you disagree? | 👎🤔
compromise | We made a compromise: half for books, half for plants. | Can you find a compromise? | 🤝⚖️
""")
put("5.4", """
discussion essay | A discussion essay gives both sides. | What will your discussion essay be about? | 📝⚖️
for | One argument for pocket money is that children learn to save. | What is one argument for school uniforms? | ✅💵
against | One argument against it is that children may waste money. | What is one argument against homework? | ❌💵
responsible | Rita became more responsible with money. | How can children become more responsible? | 🧒✅
independent | Older children want to be more independent. | When did you start to feel independent? | 🚶✨
chores | I do chores like washing up and tidying. | Which chores do you do at home? | 🧽🧹
earn | You can earn money by washing cars. | How can children earn money? | 🚗💧💵
balance | A balance of saving and spending is best. | How do you keep a balance between work and play? | ⚖️💰
""")
put("5.5", """
billionaire | Felix's mother was a billionaire. | What would you do if you were a billionaire? | 🤑🏰
spoilt | Felix was spoilt and not very happy. | Why are spoilt children sometimes unhappy? | 🎁😒
lonely | Felix felt lonely in his huge house. | What can you do if a friend feels lonely? | 🏠😔
envy | Some classmates looked at his scooter with envy. | Have you ever felt envy? | 🛴😒
genuine | Sam was a genuine friend. | How do you know someone is a genuine friend? | 🤝💛
brag | Felix bragged about the price of everything. | Why don't people like it when you brag? | 🗣️💲
generous | It was generous of Sam to share his lunch. | Who is the most generous person you know? | 🥪🤲
homemade | Sam gave him a homemade card. | Do you like homemade presents? | 💌✂️
""")
put("5.6", """
stall | The cake stall was the busiest. | What would you sell at a market stall? | 🧁🏪
customers | Lots of customers came in the morning. | How can a stall get more customers? | 👥🛒
sold out | The cakes were sold out by eleven o'clock. | What sold out first? | 🧁❌
income | Our income was 300 dollars. | What was the total income? | 💰⬆️
expenses | Our expenses were only 40 dollars. | What were the expenses for the stall? | 🧾⬇️
donate | We donated all the money to the shelter. | What would you like to donate? | 🎁🐾
successful | The charity day was very successful. | What makes a stall successful? | 🎉🏆
target | Our target was 250 dollars, and we beat it! | Did you reach your target? | 🎯✅
""")
put("6.1", """
firefighter | The firefighter put out the fire. | Would you like to be a firefighter? | 🧑‍🚒🔥
zookeeper | The zookeeper feeds the penguins every morning. | What does a zookeeper do? | 🧑‍🌾🐧
web designer | A web designer made our school website. | What does a web designer need to learn? | 💻🎨
vet | The vet helped our sick dog. | Have you ever taken a pet to the vet? | 🩺🐕
chef | The chef cooks delicious noodles. | What would you cook if you were a chef? | 👨‍🍳🍜
pilot | The pilot flew the plane over the sea. | Would you like to be a pilot? | 👩‍✈️✈️
qualification | A vet needs a university qualification. | Which qualification do you need to be a teacher? | 🎓📜
experience | She has a lot of experience with animals. | What experience do you have with children? | 🐾⭐
""")
put("6.2", """
uniform | The rescue team wears a bright uniform. | Do you wear a school uniform? | 🦺🧑‍🚒
feature | The best feature is the hood with a light. | Which feature is the most useful? | ⭐🔦
material | The jacket is made of a waterproof material. | Which material is the warmest? | 🧵🧥
reflective | Reflective stripes shine in car lights. | Why do runners wear reflective clothes? | ✨🚗
breathable | Breathable material keeps you cool. | Is cotton breathable? | 🌬️👕
pocket | There is a pocket for the radio. | What do you keep in your pocket? | 👖📻
suitable | These boots are suitable for snow. | Are trainers suitable for the mountains? | 🥾❄️
protect | The helmet protects your head. | What protects your eyes from the sun? | ⛑️🛡️
""")
put("6.3", """
astronaut | The astronaut lived in space for six months. | Would you like to be an astronaut? | 👩‍🚀🚀
spacewalk | Her first spacewalk lasted seven hours. | What happens on a spacewalk? | 🧑‍🚀🌌
gravity | There is almost no gravity on the space station. | What would you do without gravity? | 🍎⬇️
float | In space, the astronauts float around. | Can you float in a swimming pool? | 🧑‍🚀🎈
mission | The mission was to fix a solar panel. | What is the mission of the rescue team? | 🎯🛰️
patient | You have to be patient when you wait for news. | Are you a patient person? | ⏳🙂
calm | The pilot stayed calm in the storm. | How do you stay calm before a test? | 😌🌊
team player | A team player helps everyone in the group. | Are you a good team player? | 🤝⚽
""")
put("6.4", """
advertisement | Noor read an advertisement for a lighthouse keeper. | Where can you see a job advertisement? | 📰📢
candidate | The best candidate got the job. | What makes a good candidate? | 🧑‍💼⭐
apply | I want to apply for the job of chef. | Which job would you apply for? | ✉️📝
flexible | A gymnast must be very flexible. | Is your school timetable flexible? | 🤸🔄
responsibility | Looking after the lighthouse is a big responsibility. | What responsibility do you have at home? | 🗼🔑
skills | You need good computer skills for this job. | What skills are you good at? | 🛠️💻
interview | The interview was at the top of the lighthouse. | What questions are asked in an interview? | 🗣️🪑
hours | The working hours are 6 p.m. to 6 a.m. | What are your school hours? | 🕕🌙
""")
put("6.5", """
possibility | There is a possibility of snow tonight. | What is a possibility for your future? | ❄️🔮
verse | The poem has five verses. | Can you write one more verse? | 📜🎵
rhyme | 'Sky' and 'fly' rhyme. | Which word rhymes with 'star'? | 🔤🎶
dream | My dream is to travel round the world. | What is your biggest dream? | 💭🌍
heal | Doctors help people heal. | How long does a cut take to heal? | 🩹❤️
explore | One day I want to explore the deepest sea. | Which place would you like to explore? | 🤿🌊
protect | You could protect the forests of the world. | How can you protect animals? | 🛡️🌳
discover | Scientists discovered a new kind of frog. | What would you like to discover? | 🔍🐸
""")
put("6.6", """
application | Noor sent her application to the space garden. | What did you write in your application? | ✉️🌱
Dear | Start your letter with 'Dear'. | How do you start a letter? | ✉️👋
suitable | I am suitable for the job because I love plants. | Why are you suitable for the job? | ✅🌿
reliable | A reliable person always arrives on time. | Are you a reliable friend? | ⏰🤝
hard-working | Noor is hard-working and careful. | Who is the most hard-working person you know? | 💪📚
available | I am available on Saturdays. | When are you available? | 📅✅
Yours sincerely | End your letter with 'Yours sincerely'. | How do you end a formal letter? | ✉️🖊️
reference | My teacher can give me a reference. | Who could give you a reference? | 👩‍🏫📄
""")
put("7.1", """
volcano | The volcano is still active. | Have you ever seen a volcano? | 🌋🔥
erupt | The volcano erupted in the middle of the night. | What happens when a volcano erupts? | 🌋💥
lava | Red lava flowed down the mountain. | How hot is lava? | 🌋🔴
ash | Grey ash covered the cars. | Where does volcanic ash go? | 🌫️🚗
crater | Smoke came out of the crater. | How deep is the crater? | 🕳️💨
fertile | The soil near the volcano is very fertile. | Why is the soil near a volcano fertile? | 🌱🌋
rumble | We heard a low rumble under the ground. | What makes a rumble? | 🔊🌋
evacuate | People had to evacuate the village. | When do people need to evacuate? | 🚶‍♀️🚶🏃
""")
put("7.2", """
lightning | Lightning lit up the whole sky. | Is it safe to swim when there is lightning? | ⚡🌩️
thunder | The thunder was so loud that the windows shook. | Are you afraid of thunder? | 🌩️🔊
electricity | Lightning is a giant spark of electricity. | What uses electricity in your home? | ⚡💡
charge | The bottom of the cloud gets a negative charge. | What gives the cloud its charge? | ➖☁️
ice crystals | Tiny ice crystals bump into each other. | Where do ice crystals form? | ❄️☁️
spark | A spark jumped from the cloud to the ground. | Have you seen a spark? | ✨⚡
expand | The hot air expands very fast. | What happens when air expands? | 💨↔️
strike | Lightning can strike tall trees. | Why does lightning strike tall buildings? | ⚡🌳
""")
put("7.3", """
earthquake | The earthquake shook the whole city. | What should you do in an earthquake? | 🌏〰️
broadcast | We listened to a radio broadcast about the storm. | Which broadcast do you listen to? | 📻📡
shelter | We took shelter under a strong table. | Where can you take shelter in a storm? | 🏠🛡️
crawl | Crawl under the table and hold on. | Why should you crawl in a smoky room? | 🧎🪑
cover | Cover your head with your arms. | What should you cover first? | 🙇🛡️
emergency kit | Our emergency kit has water and a torch. | What is in your emergency kit? | 🎒🔦💧
aftershock | An aftershock came ten minutes later. | Why are aftershocks dangerous? | 〰️⏰
stay put | Stay put until the shaking stops. | When should you stay put? | 🧍⏸️
""")
put("7.4", """
ancient | Herculaneum is an ancient Roman town. | Which ancient place would you like to visit? | 🏛️⏳
ruins | We walked through the ruins of old houses. | Have you ever visited any ruins? | 🧱🏚️
preserved | The houses are well preserved under the ash. | How were the houses preserved? | 🏛️🌋
fascinating | The old paintings were fascinating. | What do you find fascinating? | 🤩🖼️
surrounded | The town is surrounded by hills. | What is your school surrounded by? | ⛰️🏘️
famous | The town is famous for its old houses. | What is your city famous for? | ⭐🏛️
peaceful | The garden was quiet and peaceful. | Where is the most peaceful place you know? | 🌿🕊️
landscape | The landscape around the volcano is green. | Describe the landscape near your home. | 🏞️🌋
""")
put("7.5", """
grateful | I am grateful for the warm sun. | What are you grateful for? | 🙏☀️
ripen | The sun helps the mangoes ripen. | Which fruits ripen in summer? | 🥭☀️
shadow | My shadow is long in the evening. | When is your shadow the shortest? | 👤🌅
gleam | The river gleams in the morning light. | What gleams in the sunshine? | ✨🏞️
horizon | The sun rose over the horizon. | What can you see on the horizon? | 🌅〰️
melt | The ice cream melted in the sun. | What melts in the heat? | 🍦☀️
blaze | The sun blazed in the summer sky. | When does the sun blaze? | ☀️🔥
rhythm | The poem has a happy rhythm. | Can you clap the rhythm of the poem? | 🥁👏
""")
put("7.6", """
headline | The headline was in big black letters. | What headline would you write? | 📰🔠
reporter | A reporter spoke to the residents. | What does a reporter ask? | 🎤🧑‍💼
damage | The storm caused a lot of damage. | What damage can a storm do? | 🏚️🌪️
rescue | Firefighters rescued a cat from a tree. | Who rescued the people? | 🧑‍🚒🐱
power cut | There was a power cut all night. | What do you do in a power cut? | 💡❌
wind speed | The wind speed reached 130 kilometres per hour. | How do scientists measure wind speed? | 🌬️📏
residents | Residents cleaned the streets the next day. | How did the residents help? | 🏘️🧹
according to | According to the news, nobody was hurt. | According to the report, what happened? | 📰🗣️
""")
put("8.1", """
video game | Lina's brother plays a video game every evening. | What is your favourite video game? | 🎮📺
level | The last level was really difficult. | Which level are you on? | 🎮🔝
character | My favourite character is a brave fox. | Who is your favourite character? | 🦊🎮
board game | We played a board game about trains. | Which board game does your family play? | 🎲🚂
graphics | The graphics in this game are amazing. | Are good graphics important in a game? | 🖼️✨
addictive | This puzzle game is very addictive. | Which game is the most addictive? | 🧩🔁
relaxing | Drawing is relaxing after a busy day. | What do you find relaxing? | 🎨😌
challenging | The quiz was challenging but fun. | What is the most challenging game you know? | 🧠💪
""")
put("8.2", """
cinema | We watched the new film at the cinema. | When did you last go to the cinema? | 🎬🍿
silent film | In a silent film, there is music but no talking. | Have you ever watched a silent film? | 🎞️🤫
projector | The projector shows the film on a big screen. | Where is the projector in a cinema? | 📽️🖥️
animated | My favourite animated film is about a robot. | What animated film do you like? | 🤖🎬
special effects | The dragon was made with special effects. | Which film has the best special effects? | 🐉✨
studio | The film was made in a big studio. | What happens in a film studio? | 🎥🏢
audience | The audience laughed at the funny scene. | How did the audience feel? | 👥😂
timeline | The timeline shows the history of film. | What would you put on your timeline? | 📅➡️
""")
put("8.3", """
screen time | Mia wants to reduce her screen time. | How much screen time do you have each day? | 📱⏰
schedule | I made a new schedule for the week. | What is on your schedule today? | 📋🗓️
distract | Phones can distract you from homework. | What distracts you when you study? | 📱📚
sociable | Mia is more sociable without her tablet. | Are you a sociable person? | 👫😊
bad-tempered | He was bad-tempered after gaming all night. | What makes you bad-tempered? | 😠🎮
limit | We have a limit of one hour a day. | What limit do your parents set? | ⏱️🚫
device | Put your device away at dinner time. | Which device do you use most? | 📱💻
properly | I can't sleep properly after screens. | Do you sleep properly before school? | 😴🛏️
""")
put("8.4", """
storyboard | Leo drew a storyboard for the film. | What will you draw on your storyboard? | 🎬✏️
scene | The first scene is in a dark hotel. | Where is the first scene of your film? | 🏨🌙
trailer | We watched the trailer before the film. | Which trailer made you want to see a film? | 🎞️▶️
thought bubble | A thought bubble shows what the boy is thinking. | What would you write in the thought bubble? | 💭🧒
dialogue | The dialogue between the brothers is funny. | Who speaks in the dialogue? | 💬💬
sound effect | We added a sound effect of thunder. | What sound effect would make it scarier? | 🔊⛈️
close-up | A close-up shows the boy's scared face. | Why do films use a close-up? | 🔍😨
genre | The genre of the film is comedy. | What is your favourite film genre? | 🎭🍿
""")
put("8.5", """
dinosaur | A huge dinosaur walked through the valley. | Which dinosaur do you like most? | 🦕🌿
fossil | Scientists found a dinosaur fossil in the rock. | Where can you see fossils? | 🦴🪨
ancient | Giant ferns grew in the ancient forest. | What ancient animal would you like to see? | 🌿⏳
footprint | Noor saw a footprint as big as a car. | Whose footprint is this? | 👣🦖
tremble | The ground began to tremble. | What makes the ground tremble? | 〰️🌍
valley | The valley was green and hot. | What lives in the valley? | 🏞️🌴
freeze | Noor froze when she heard the noise. | What would you do if you froze with fear? | 🧍❄️
enormous | An enormous head appeared above the trees. | What is the most enormous animal? | 🦖🌳
""")
put("8.6", """
review | Sami wrote a review of the film. | Did you read the review of the film? | ⭐📝
plot | The plot is simple but gripping. | What is the plot of your favourite film? | 📖🔁
director | The director made the film in Vietnam. | Who is your favourite director? | 🎬🪑
recommend | I would recommend this film to my friends. | Which book would you recommend? | 👍📚
rating | I give it a rating of four stars. | What rating would you give it? | ⭐⭐⭐⭐
hilarious | The talking dog was hilarious. | What is the most hilarious film you have seen? | 🐶😂
gripping | The last part of the film was gripping. | Which story did you find gripping? | 😮🎬
predictable | The ending was a bit predictable. | Why are some endings predictable? | 🔮😐
""")
put("9.1", """
sculpture | The whale sculpture is made of plastic bottles. | What is the sculpture made of? | 🗿🐋
mural | Schoolchildren painted a mural on the wall. | What would you paint on a mural? | 🖼️🧱
public | Public art is free for everyone. | Is there public art in your town? | 🏙️🎨
installation | The installation fills a whole room. | What would your installation look like? | 🧩🏛️
message | The message of the sculpture is to keep the sea clean. | What is the message of this artwork? | 💌🌊
abandoned | The abandoned bus station is full of art now. | Have you seen an abandoned building? | 🏚️🚌
decorate | We decorated the benches with wool. | How would you decorate your classroom? | 🎨🪑
textiles | The artists used textiles like wool and cotton. | Which textiles are soft? | 🧶🧵
""")
put("9.2", """
orchestra | The orchestra played on the stage. | Have you heard an orchestra? | 🎻🎺
recycled | The violin is made from recycled tins. | What can you make from recycled things? | ♻️🎻
instrument | The flute is my favourite instrument. | Which instrument can you play? | 🎷🎵
landfill | Families live next to the landfill. | Why are landfills bad for the planet? | 🗑️🏔️
tune | She played a happy tune on the flute. | Can you hum your favourite tune? | 🎵😊
hope | Music gave the children hope. | What gives you hope? | 🌈🎶
pride | The town felt pride in its orchestra. | When do you feel pride? | 🏅😊
talent | He has a real talent for music. | What is your talent? | ✨🎻
""")
put("9.3", """
itinerary | Our itinerary starts at the gallery. | What is on your itinerary? | 🗺️🕘
exhibition | There is an exhibition of glass birds. | What exhibition would you like to see? | 🖼️🐦
workshop | Aya is doing a pottery workshop. | Which workshop would you choose? | 🏺🛠️
performance | The drum performance begins at half past two. | When does the performance start? | 🥁🎭
gallery | The gallery opens at ten. | Is there a gallery in your city? | 🏛️🖼️
arrangement | We have an arrangement to meet at four. | What arrangements do you have this weekend? | 📅🤝
timetable | Check the timetable for the last tram. | What time does the timetable say? | 🕘📋
ticket | You don't need a ticket for public art. | How much is a ticket? | 🎫🎨
""")
put("9.4", """
architecture | The architecture of the city is modern. | What do you like about old architecture? | 🏛️🏙️
simile | 'As tall as a tree' is a simile. | Can you make a simile about the moon? | 🌳📏
dome | The building has a golden dome. | Which buildings have a dome? | 🕌✨
spire | The church spire points to the sky. | How tall is the spire? | ⛪☝️
reflect | The glass walls reflect the clouds. | What can reflect light? | 🪞☁️
curve | The roof has a beautiful curve. | Can you draw a curve? | 〰️🏠
tower | The tower is as tall as twenty trees. | What can you see from the top of a tower? | 🗼🌳
glitter | The windows glitter at night. | What glitters in the dark? | ✨🌃
""")
put("9.5", """
creative | Wren is very creative. | How are you creative? | 🎨💡
imagination | Use your imagination to draw a new world. | What does your imagination show you? | 🌈🧠
solution | Wren found a clever solution. | What is the solution to the problem? | 🔑✅
curious | Curious children ask lots of questions. | What are you curious about? | 🧐❓
sketchbook | She carries her sketchbook everywhere. | What is in your sketchbook? | 📓✏️
chalk | She drew a door with green chalk. | What would you draw with chalk? | 🖍️🚪
pavement | The arrow was drawn on the pavement. | Do children draw on the pavement near you? | 🛣️🖍️
unusual | It was an unusual way to solve the problem. | What unusual idea have you had? | 🦄💡
""")
put("9.6", """
reflect | Take a moment to reflect on your journey. | What do you reflect on at the end of the year? | 💭🧭
journey | Our journey through the city was exciting. | What was the best part of your journey? | 🧭🏙️
achieve | We achieved more than we expected. | What have you achieved this year? | 🏆🎉
improve | My writing has improved a lot. | How can you improve your English? | 📈📝
challenge | The hardest challenge was the talk. | What was your biggest challenge? | 🧗💪
memorable | Finding the treasure was a memorable moment. | What is your most memorable day? | 🌟📸
skill | Writing a report is a useful skill. | Which new skill did you learn? | 🛠️✍️
goal | My goal is to read ten books in English. | What is your goal for next year? | 🎯📚
""")
