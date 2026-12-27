// The ready-made points of a piece of writing (tools/pc_points.mjs) on sentences as pupils write them, through the real marker.
import test from 'node:test'; import assert from 'node:assert/strict'; import { createRequire } from 'node:module'; import { expand, POINTS } from '../tools/pc_points.mjs'; import { addNear } from '../tools/pc_words.mjs';
const PC = createRequire(import.meta.url)('../shared/paper-core.js');
const hit = (name, text) => { const P = addNear(PC.parse(expand(`paper: esl6-z-p1\nsubject: English as a Second Language\nset: Z\nstage: 6\nnumber: 1\nsection: D · Writing\n=== 1\n--- a [1] para WRI\nWrite.\ntopic: \\w+\npoint: x = <<${name}>>\nmodel: x\n`))); return PC.mark(P, { 'esl6-z-p1-q1a': text }).score === 1; };
const YES = {
  when: ['We start on Saturday.', 'Come at half past four.', 'It begins at 3.30 pm.', "Let's go at 9 o’clock.", 'It was in the summer holidays.', 'The party is on 12 May.', 'Two years ago I moved here.', 'I saw it last week.', 'We can go after school.', 'on the 4th of july', 'It happened one evening.'],
  where: ['We were at the old train station.', 'I live near a big forest.', 'We went to Paris.', 'Come to my house.', 'He was walking through the woods.', 'We visited a castle.', 'They stayed home.', 'She sat in her little boat.', 'We had lunch in a small café.', 'My uncle lives in Hue.', 'We flew to Japan.'],
  meet: ['I will meet you at the bus stop.', 'I’ll wait for you outside the cinema.', "Let's meet in front of the school.", 'Come to my house at ten.', 'I can pick you up at the airport.'],
  plan: ["We're going to visit the zoo.", 'Let’s play football.', 'Then we can bake a cake.', 'You can swim in the lake.'],
  bring: ['Please bring a towel.', "Don't forget your hat.", 'You need warm clothes.', 'Remember your ticket.', 'Wear old shoes.'],
  invite: ['Would you like to come?', 'Do you want to join us?', 'I would like to invite you to my party.', 'Can you come on Friday?', "I'd love you to come.", 'You are invited.', "Why don't you come with me?"],
  sorry: ["I'm so sorry about your window.", 'I apologise for the noise.', 'It was my fault.', 'Please forgive me.'],
  thanks: ['Thank you for the book.', 'Thanks a lot!', 'I am very grateful.'],
  ask: ['Can you help me?', 'What time does it start?', 'Please tell me when you are free.', 'Let me know if you can come.', "I'd like to know the price."],
  reason: ['because it was raining', 'I was ill, so I stayed at home.', "That's why I like it.", 'I missed the bus, so my dad drove me.', 'as it was very late'],
  opinion: ['I think it is a good idea.', 'In my opinion, homework helps.', 'It was really boring.', 'I really enjoyed the music.', 'My favourite part was the end.', 'Children should learn to cook.', 'The food was delicious.'],
  recommend: ['I recommend it to everybody.', 'You must see it!', 'If you like animals, go there.', "You'll love it.", 'It is perfect for families.', 'It is worth a visit.', 'I give it four stars.', 'You should really try the soup.'],
  feel: ['I was very happy.', 'She felt nervous.', 'We laughed a lot.', "I couldn't believe my eyes.", 'He was proud of us.', 'They were suprised.'],
  past: ['We went to the lake. It was hot. We swam and ate ice cream. Then we took the bus home.'], past3: ['I lost my cat. We looked in the garden. She was in a box.'],
  future: ['We will go by train.', "I'm going to sing.", 'We are leaving at six.', "I'll help you.", "They won't be late."],
  links2: ['I was tired, but I went on. Then we stopped.'], links3: ['First we ate. Then it rained, so we ran home because we were wet.'], links4: ['At first I was scared, but then I tried it. When I jumped, everybody clapped, so I did it again.'],
  describe: ['It is a small house with a red door.', 'He is tall and he has curly hair.'], describe3: ['The market is old, noisy and very colourful.'],
  hello: ['Dear Anna,\nHow are you?', 'Hi Tom!', 'Hello Mrs Lane,'],
  bye: ['Come soon.\nSee you on Friday!\nMai', 'Write back soon,\nLeo', 'I miss you.\nLove,\nSara', 'Yours sincerely,\nMinh Tran'],
  formal: ['Dear Sir or Madam,\nI am writing about the park.\nYours faithfully,\nLan', 'Dear Ms Roberts,\nI would like to apply.\nKind regards,\nOmar'],
  both: ['On the other hand, it costs a lot.', 'Some people do not like it.', 'It is fun, but it is dangerous.'],
  end: ['In conclusion, we need both.', 'That is why I agree.', 'For these reasons, I say yes.', 'To sum up, books are better.'],
  example: ['For example, my brother cooks on Sundays.', 'Last year our class made a film.', 'animals such as foxes'],
  speech: ['“Where are you?” she asked.', '"Help me!" he shouted.', 'He told me to wait.'],
  suggest: ['We should plant more trees.', "Why don't we open a club?", 'I suggest a new bike path.', 'It would be good to have a bench.', 'I would like the town to build a pool.'],
  advice: ['You should wear a coat.', "Don't touch the plants.", 'Try to speak slowly.', 'If I were you, I would call her.', 'Make sure that you have a map.', 'Never swim alone.'],
  paras2: ['We left early.\n\nThe bus was full.', 'Hi Tom,\nThanks!'], paras3: ['One.\nTwo.\nThree.'], vary: ['I like tea. It is hot. I drink it.', 'I went home. Mum was there. I ate. I slept. Then he came.'],
  complex1: ['I left because it was late.', 'The man who lives here is kind.'], complex2: ['I left because it was late, and when mum came in I was asleep.'], time: ['First we ran. Then we sat down.', 'When it stopped, we finally went out.'],
};
const NO = {   // a sentence without the thing: a point that everything earns marks nothing
  when: ['My dog is brown and it likes water.', 'We can go by bus.'], where: ['I like pizza with cheese.', 'She is very kind to me.', 'Give it to Mum.', 'It starts in March.', 'I like it in summer.', 'I want to help.', 'We go to bed late.', 'She came to help us.'], meet: ['I like football.', 'I want to meet your sister.'], plan: ['My name is Tom and I am ten.'], bring: ['See you on Friday at the park.'],
  invite: ['I am ill today.', 'The party was great.'], sorry: ['I broke your window.'], thanks: ['I think it is good.'], ask: ['I will come on Friday.', 'Please write back soon.'], reason: ['I like my school. It is big.', 'It was so big!'], opinion: ['We went there by bus on Friday.'],
  recommend: ['I went to the museum with my aunt.'], feel: ['We walked to the station and took a train.'], past: ['I like my school. We play and eat and sing.'], past3: ['I am in the park. We play here.'], future: ['Yesterday we played chess.', 'It was amazing.'],
  links2: ['I like it. It is big.'], links3: ['I was tired, but I went on.'], links4: ['First we ate and then we slept.'], describe: ['We went by bus.'], describe3: ['It has a red door.'], hello: ['I am writing to you.'], bye: ['The bus is late.'], formal: ['Hi Tom, see you. Bye'],
  both: ['It is a good idea and it is cheap.'], end: ['Dogs are animals.'], example: ['Reading helps people.'], speech: ['We walked home in the rain.'], suggest: ['Our park is dirty.'], advice: ['The weather was nice.'],
  paras2: ['We left early. The bus was full.'], paras3: ['One.\nTwo.'], vary: ['I went home. I ate. I slept. Then he came.', 'One sentence only.'], complex1: ['I left. It was late.'], complex2: ['I left because it was late.'], time: ['We ran and sat down.'],
};
test('every ready-made point finds what pupils write', () => { const bad = []; for (const [n, L] of Object.entries(YES)) L.forEach(t => { if (!hit(n, t)) bad.push(`${n}: "${t}" is not found`); }); assert.deepEqual(bad, []); });
test('no ready-made point is earned by any sentence', () => { const bad = []; for (const [n, L] of Object.entries(NO)) L.forEach(t => { if (hit(n, t)) bad.push(`${n}: "${t}" earns the point`); }); assert.deepEqual(bad, []); });
test('every point has both kinds of sentences, and an unknown name stops the paper', () => { assert.deepEqual(Object.keys(POINTS).filter(n => !YES[n] || !NO[n]), []); assert.throws(() => expand('point: x = <<nothing>>')); });
