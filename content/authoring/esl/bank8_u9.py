# -*- coding: utf-8 -*-
"""Camday ESL Stage 8 · Unit 9 Music: practice rounds, Reading rounds, pause questions and Unit Test.
Listening uses the licensed GE8 recordings (Tracks 62–70); every text and question is a Camday original."""
from ekit import MC
from bank6 import A, F, C, W, paper
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD

LD, AP, WH, PS = "Expressions for likes and dislikes", "Adjectives with prepositions", "What meaning 'the thing(s) that'", "Participle clauses and so / neither"
RR, IQ, PW, AB = "Reporting research", "Polite indirect questions", "Writing a personal account", "Telling your own life story"

# ================================================================== 9.1 likes and dislikes (Track 62)
T62 = L("Track 62 · My kind of music", "Five teenagers talk about the music they like and don't like.", "cup:ge8/track62",
        [{"e": "🎤", "t": "Pop"}, {"e": "🥁", "t": "Percussion"}, {"e": "🎧", "t": "Rap"}])
L91 = lis([MC("Listen to Track 62. Why isn't Bella keen on the symphony she heard at school?", "it went on too long", ["it was too loud", "she didn't know the composer"], o="O1", skill=LD, reason="It went on too long – over half an hour!"),
           MC("Listen again. What does Bruno like about the lyrics?", "they're like poetry and you can hear the words clearly", ["they're very funny", "they're in another language"], o="O1", skill=LI, reason="they're like poetry. And you can hear the words really clearly"),
           MC("Listen again. What is Sangita learning?", "the drums and other percussion instruments", ["the guitar", "singing"], o="O1", skill=LI, reason="I'm learning to play the drums but I'm also learning other percussion instruments"),
           MC("Listen again. How does Alfie feel about his parents' old CDs?", "he doesn't like old pop music", ["he loves them", "he has never heard them"], o="O1", skill=LD, reason="old pop music just doesn't do it for me"),
           MC("Listen again. How does music help James?", "it helps him concentrate on his homework", ["it helps him sleep", "it helps him run faster"], o="O1", skill=LI, reason="I think it can help you concentrate. When I'm doing my homework …")], T62)
P91 = [F("Example: I'm really into K-pop.\nNow you: I'm not so keen ___ classical music.", "on", "", "keen on", sk=LD),
       F("I can't stand ___ to loud music. (listen)", "listening", "", "can't stand + -ing", sk=LD), F("I prefer folk music ___ pop.", "to", "", "prefer A to B", sk=LD),
       F("She's crazy ___ rock music.", "about", "", "crazy about", sk=LD), F("He's a big ___ of traditional music.", "fan", "", "a big fan of", sk=LD),
       F("I don't mind ___ to jazz. (listen)", "listening", "", "don't mind + -ing", sk=LD),
       F("Type the word: the words of a song.", "lyrics|the lyrics", "l…", "lyrics", sk="Vocabulary"),
       F("I'm really ___ rap at the moment.", "into", "", "be into", sk=LD), F("Are you keen ___ playing an instrument?", "on", "", "keen on", sk=LD),
       F("My brother can't ___ my music!", "stand", "", "can't stand", sk=LD),
       F("Find the mistake. Type the whole sentence correctly: “I'm not so keen in classical music.”", "I'm not so keen on classical music|I am not so keen on classical music", "", "keen on", sk=LD, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I can't stand listen to rap.”", "I can't stand listening to rap|I cannot stand listening to rap", "", "can't stand + -ing", sk=LD, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I prefer pop than rock.”", "I prefer pop to rock", "", "prefer A to B", sk=LD, d="H"),
       F("Type the word: the main tune of a song.", "melody|the melody", "m…", "melody", sk="Vocabulary"),
       F("Type the word: the music from a film or game.", "soundtrack|a soundtrack|the soundtrack", "s…", "soundtrack", sk="Vocabulary"),
       C("Complete the chat.", "A: What music are you {0} at the moment? B: K-pop! I'm a big {1} of BTS. A: I'm not so keen {2} it. I prefer folk {3} pop.",
         ["into", "fan", "on", "to"], "likes and dislikes", "into / fan / on / to", sk=LD, d="H"),
       F("Practice: I don't mind ___ to classical music. (listen)", "listening", "", "don't mind + -ing", sk=LD),
       F("Write one sentence about music you're really into.", "/\\b(i'?m|i am) (really )?(into|keen on|crazy about|a (big )?fan of)\\b/i", "I'm really into …", "I'm really into Vietnamese folk-pop.", sk=LD, d="H",
         ans="I'm really into Vietnamese folk-pop."),
       F("Write one sentence about music you can't stand, and say why.", "/\\bcan'?t stand\\b[\\s\\S]*\\b(because|as|since)\\b/i", "I can't stand … because …", "I can't stand heavy metal because it's too loud.", sk=LD, d="H",
         ans="I can't stand heavy metal because it's too loud."),
       W("Write 3–4 sentences about your music tastes. Use at least three of: be into, keen on, can't stand, don't mind, prefer … to ….",
         [("uses a 'like' expression", "\\b(into|keen on|crazy about|fan of|love)\\b"), ("uses three expressions", "(\\b(into|keen on|can'?t stand|don'?t mind|prefer|fan of|crazy about)\\b[\\s\\S]*){3}")],
         "I'm really into pop music, especially songs with catchy melodies. I'm not so keen on classical music because the pieces are very long. I don't mind folk music, but I prefer rap to everything else.",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: I'm crazy ___ video game soundtracks.", "about", "", "crazy about", sk=LD),
       F("Review: I prefer jazz ___ rock.", "to", "", "prefer A to B", sk=LD),
       MC("Review: which sentence is correct?", "I can't stand listening to old pop.", ["I can't stand listen to old pop.", "I can't stand to listening old pop."], o="O1", skill=LD, reason="can't stand + -ing."),
       ]
BANK_91 = {"r": L91[:2] + P91[0:5], "p": L91[2:] + P91[5:16], "a": P91[16:19], "m": P91[19:]}

# ================================================================== 9.2 portrait of a musician (light, reading)
P92 = [F("She is good ___ playing the dan bau.", "at", "", "good at", sk=AP), F("He is passionate ___ traditional music.", "about", "", "passionate about", sk=AP),
       F("The village is famous ___ its musicians.", "for", "", "famous for", sk=AP), F("Type the word: the people who watch or listen to a performance.", "audience|the audience|an audience", "a…", "audience", sk="Vocabulary"),
       MC("Which sentence is correct?", "Her parents are proud of her.", ["Her parents are proud for her.", "Her parents are proud about her."], o="O2", skill=AP, reason="proud of"),
       MC("Which word means 'doing something as a job'?", "professional", ["passionate", "talented"], o="O2", skill=RD, reason="professional"),
       F("Find the mistake. Type the whole sentence correctly: “I'm interested on learning the guitar.”", "I'm interested in learning the guitar|I am interested in learning the guitar", "", "interested in", sk=AP, d="H"),
       F("Write one sentence about something you are passionate about or good at.", "/\\b(passionate about|good at|interested in|keen on|proud of)\\b/i", "I'm passionate about …", "I'm passionate about drawing comics.", sk=AP, d="H",
         ans="I'm passionate about drawing comics.")]
BANK_92 = {"r": P92[:7], "p": P92[7:]}

# ================================================================== 9.3 what = the thing(s) that (Track 65)
T65 = L("Track 65 · Music that helps", "Students talk about two music projects that help people.", "cup:ge8/track65",
        [{"e": "🖐️", "t": "Interactive music"}, {"e": "🎸", "t": "Guitar"}, {"e": "😌", "t": "Calm"}])
L93 = lis([MC("Listen to Track 65. What does Boy 1 really like about iMuse?", "it's a great way for people to express themselves", ["it's cheap", "it plays only piano music"], o="O3", skill=WH, reason="What I really like is that it's a great way for people to express themselves."),
           MC("Listen again. What doesn't Girl 2 understand?", "how it works", ["why people like it", "who made it"], o="O3", skill=LI, reason="I don't really understand how it works."),
           MC("Listen again. How does the computer know which instrument you want?", "it picks up the movement of your fingers", ["you speak to it", "you choose from a list"], o="O3", skill=LI, reason="it picks up the movement of your fingers"),
           MC("Listen again. What has Boy 2 been learning recently?", "the guitar", ["the drums", "the piano"], o="O3", skill=LI, reason="I've been learning the guitar recently"),
           MC("Listen again. How does Boy 2 feel when he plays?", "much calmer", ["very tired", "nervous"], o="O3", skill=LI, reason="I'm much calmer when I'm playing the guitar.")], T65)
P93 = [F("Example: What I love is the melody.\nNow you: ___ I've noticed is that music helps them relax.", "What", "", "what = the thing that", sk=WH),
       F("Every session depends on ___ each student likes.", "what", "", "what = the things that", sk=WH), F("What I really like ___ playing in a band.", "is", "", "What … is", sk=WH),
       F("Music helps you say ___ you feel.", "what", "", "what you feel", sk=WH), F("___ surprised me was how calm they became.", "What", "", "what = the thing that", sk=WH),
       F("I can't remember ___ she said.", "what", "", "what = the thing that", sk=WH),
       F("Type the word: believing that you can do things well.", "confidence", "c…", "confidence", sk="Vocabulary"),
       F("What I need ___ more practice.", "is", "", "What … is", sk=WH), F("That's exactly ___ I wanted!", "what", "", "what = the thing that", sk=WH),
       F("I know exactly ___ they mean.", "what", "", "what = the thing that", sk=WH),
       F("Find the mistake. Type the whole sentence correctly: “That I really like is the rhythm.”", "What I really like is the rhythm", "", "What … is", sk=WH, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Music helps you say which you feel.”", "Music helps you say what you feel", "", "what you feel", sk=WH, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “What I need are a new guitar.”", "What I need is a new guitar", "", "What … is", sk=WH, d="H"),
       F("Type the word: show a feeling with words, music or actions.", "express", "e…", "express", sk="Vocabulary"),
       F("Type the word: responding to what you do.", "interactive", "i…", "interactive", sk="Vocabulary"),
       C("Complete the message.", "Hi Mai! {0} I love about the music club is the people. {1} surprised me {2} how friendly everyone was. It's exactly {3} I needed!",
         ["What", "What", "was", "what"], "what = the thing that", "What / What / was / what", sk=WH, d="H"),
       F("Practice: ___ I'd like to do is learn the drums.", "What", "", "what = the thing that", sk=WH),
       F("Write one sentence that starts 'What I really like about music is …'.", "/^what i (really )?(like|love) about music is\\b\\s+\\w+/i", "What I really like about music is …", "What I really like about music is that it changes my mood.", sk=WH, d="H",
         ans="What I really like about music is that it changes my mood."),
       F("Write one sentence that starts 'What surprised me …'.", "/^what surprised me\\b[\\s\\S]*\\b(is|was)\\b\\s+\\w+/i", "What surprised me was …", "What surprised me was how fast I learned the song.", sk=WH, d="H",
         ans="What surprised me was how fast I learned the song."),
       W("Write 3–4 sentences about how music helps you or people you know. Use what meaning 'the thing(s) that' at least twice.",
         [("uses What … is/was", "\\bwhat\\b[^.?!]*\\b(is|was)\\b"), ("uses what twice", "(\\bwhat\\b[\\s\\S]*){2}")],
         "Music helps me a lot when I feel stressed. What I usually do is put on some calm piano music. What surprised me was how quickly I relaxed. My grandmother says music helps her remember what she did when she was young.",
         words=30, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: ___ I need is more time to practice.", "What", "", "what = the thing that", sk=WH),
       F("Review: What I love about it ___ the melody.", "is", "", "What … is", sk=WH),
       MC("Review: which sentence is correct?", "What I really like is the rhythm.", ["That I really like is the rhythm.", "Which I really like is the rhythm."], o="O3", skill=WH, reason="what = the thing that."),
       ]
BANK_93 = {"r": L93[:2] + P93[0:5], "p": L93[2:] + P93[5:16], "a": P93[16:19], "m": P93[19:]}

# ================================================================== 9.4 participle clauses + so / neither (Track 66)
T66 = L("Track 66 · Amaya's piece of music", "Amaya plays a piece of music to her class and the students describe it.", "cup:ge8/track66",
        [{"e": "🎻", "t": "Cello"}, {"e": "🪕", "t": "Sitar"}, {"e": "🥁", "t": "Drums"}])
L94 = lis([MC("Listen to Track 66. What kind of music has Amaya chosen?", "a piece of instrumental music", ["a pop song", "a rap"], o="O4", skill=LI, reason="a piece of instrumental music"),
           MC("Listen again. What can the students hear at the beginning?", "someone playing one long note on a stringed instrument", ["someone singing", "a loud drum"], o="O4", skill=PS, reason="There's someone playing a stringed instrument at the beginning … just playing one long note."),
           MC("Listen again. How do the drums come in?", "very softly", ["very loudly", "very fast"], o="O4", skill=LI, reason="Then the drums come in, very softly."),
           MC("Listen again. What is the other instrument?", "a sitar, a traditional Indian instrument", ["a guitar", "a violin"], o="O4", skill=LI, reason="It's a sitar. … It's a traditional Indian instrument."),
           MC("Listen again. How do the students describe the tempo?", "quite slow", ["very fast", "it keeps changing"], o="O4", skill=LI, reason="It's quite slow.")], T66)
P94 = [F("Example: There's someone playing the drums.\nNow you: It sounds like a bird ___ over a river. (fly)", "flying", "", "participle clause", sk=PS),
       F("I can hear a woman ___ in the background. (sing)", "singing", "", "participle clause", sk=PS), F("'I liked it.' 'So ___ I.'", "did", "", "So did I", sk=PS),
       F("'I love the rhythm.' 'So ___ I.'", "do", "", "So do I", sk=PS), F("'I don't like the ending.' '___ do I.'", "Neither", "", "Neither do I", sk=PS),
       F("'I'd give it 9.' 'So ___ I.'", "would", "", "So would I", sk=PS),
       F("Type the word: the speed of music.", "tempo|the tempo", "t…", "tempo", sk="Vocabulary"),
       F("There's a man ___ the piano at the end. (play)", "playing", "", "participle clause", sk=PS), F("'I can't hear the guitar.' 'Neither ___ I.'", "can", "", "Neither can I", sk=PS),
       F("'I've never heard it before.' 'Neither ___ I.'", "have", "", "Neither have I", sk=PS),
       F("Find the mistake. Type the whole sentence correctly: “There's someone plays the drums.”", "There's someone playing the drums|There is someone playing the drums", "", "participle clause", sk=PS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “'I liked it.' 'So do I.'”", "'I liked it.' 'So did I.'|I liked it. So did I.|'I liked it.' 'So did I'", "", "So did I (past)", sk=PS, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “'I don't like it.' 'So don't I.'”", "'I don't like it.' 'Neither do I.'|I don't like it. Neither do I.|'I don't like it.' 'Neither do I'", "", "Neither do I", sk=PS, d="H"),
       F("Type the word: instruments you hit, like drums.", "percussion", "p…", "percussion", sk="Vocabulary"),
       F("Type the word: full of energy.", "lively", "l…", "lively", sk="Vocabulary"),
       C("Complete the conversation.", "A: I loved that piece! B: So {0} I. There was someone {1} (play) a flute. A: I don't usually like slow music. B: Neither {2} I! A: I'd give it 9. B: So {3} I.",
         ["did", "playing", "do", "would"], "participle clauses and so / neither", "did / playing / do / would", sk=PS, d="H"),
       F("Practice: It sounds like rain ___ on a roof. (fall)", "falling", "", "participle clause", sk=PS),
       F("Describe a piece of music you know with 'It sounds like … -ing …'.", "/\\bsounds? (like|as if)\\b[\\s\\S]*\\b\\w+ing\\b/i", "It sounds like … -ing …", "It sounds like a train racing through the night.", sk=PS, d="H",
         ans="It sounds like a train racing through the night."),
       F("Agree with this: 'I didn't enjoy the concert.' Write your reply.", "/^neither did i[.!]?$/i", "Neither …", "Neither did I.", sk=PS, d="H", ans="Neither did I."),
       W("Describe a piece of music (3–4 sentences): the instruments, the tempo and what it makes you imagine. Use at least one participle clause and one so / neither reply.",
         [("uses a participle clause", "\\b(someone|somebody|a \\w+|an \\w+|the \\w+|like \\w+ \\w+) \\w+ing\\b"), ("uses so / neither + auxiliary", "\\b(so|neither) (do|did|would|can|have|am|was)\\b")],
         "My favourite piece starts with someone playing a flute very softly. The tempo gets faster, and it sounds like a horse galloping across a field. My friend said, 'I love the ending.' So do I!",
         words=28, sent=(3, 5), sk="Writing", d="VH"),
       F("Review: 'I enjoyed it.' 'So ___ I.'", "did", "", "So did I", sk=PS),
       F("Review: There's someone ___ in the background. (sing)", "singing", "", "participle clause", sk=PS),
       MC("Review: which reply is correct? 'I can't play the piano.'", "Neither can I.", ["So can't I.", "Neither do I."], o="O4", skill=PS, reason="neither + same auxiliary."),
       ]
BANK_94 = {"r": L94[:2] + P94[0:5], "p": L94[2:] + P94[5:16], "a": P94[16:19], "m": P94[19:]}

# ================================================================== 9.5 universal language (light, reading)
P95 = [F("Participants ___ asked to listen to short extracts.", "were", "", "past passive", sk=RR), F("The study ___ that most people recognised lullabies. (find)", "found", "", "found that", sk=RR),
       F("This ___ that music is a universal language.", "suggests", "", "suggests that", sk=RR), F("Type the word: a soft song to help a baby sleep.", "lullaby|a lullaby", "l…", "lullaby", sk="Vocabulary"),
       MC("Which sentence reports research?", "The results showed that people were good at identifying songs.", ["I love lullabies.", "Please listen to this song."], o="O5", skill=RR, reason="showed that"),
       MC("Which word means 'the purpose of something'?", "function", ["culture", "extract"], o="O5", skill=RD, reason="function"),
       F("Find the mistake. Type the whole sentence correctly: “The songs was chosen from all over the world.”", "The songs were chosen from all over the world", "", "were chosen", sk=RR, d="H"),
       F("Write one sentence reporting what a study found. Start with 'The study found that …'.", "/^the study found that\\s+\\w+/i", "The study found that …", "The study found that teenagers concentrate better with calm music.", sk=RR, d="H",
         ans="The study found that teenagers concentrate better with calm music.")]
BANK_95 = {"r": P95[:7], "p": P95[7:]}

# ================================================================== 9.6 polite indirect questions (Track 68)
T68 = L("Track 68 · Epigrams about music", "Tom and Raina talk about short sayings about music.", "cup:ge8/track68",
        [{"e": "💬", "t": "Epigram"}, {"e": "📚", "t": "Fairy tales"}, {"e": "🤔", "t": "Philosopher"}])
L96 = lis([MC("Listen to Track 68. What is an epigram?", "a short sentence that expresses an idea in an interesting or amusing way", ["a long poem", "a song for children"], o="O6", skill=LI, reason="short sentences that express an idea in an interesting or amusing way"),
           MC("Listen again. Why was Tom looking things up about music?", "for a project at school", ["for a music exam", "for a concert"], o="O6", skill=LI, reason="for the project we're doing at school"),
           MC("Listen again. What question does Tom ask Raina about the first epigram?", "What do you think this one means?", ["Who wrote it?", "Do you like it?"], o="O6", skill=IQ, reason="What do you think this one means?"),
           MC("Listen again. Why is Raina surprised by who said it?", "because he was a writer", ["because he was a child", "because he was a singer"], o="O6", skill=LI, reason="it's surprising because Hans Christian Andersen was a writer"),
           MC("Listen again. What does Tom think the second epigram means?", "we all need music in our lives", ["music is difficult", "philosophers don't like music"], o="O6", skill=IQ, reason="Do you think it means, 'We all need music in our lives'?")], T68)
P96 = [F("Example: What does that mean? → Do you know what that means?\nNow you: Can you tell me when the concert ___? (start)", "starts", "", "statement order", sk=IQ),
       F("I wonder why they ___ black. (wear)", "wear", "", "no do", sk=IQ), F("What do you ___ that means?", "think", "", "do you think", sk=IQ),
       F("Do you know where the music room ___?", "is", "", "statement order", sk=IQ), F("Do you know ___ the band is playing tonight? (yes/no question)", "if|whether", "", "yes/no → if", sk=IQ),
       F("Can you tell me how long the concert ___? (last)", "lasts", "", "statement order", sk=IQ),
       F("Type the word: a short, clever saying.", "epigram|an epigram", "e…", "epigram", sk="Vocabulary"),
       F("I wonder ___ he chose that song.", "why", "", "I wonder why", sk=IQ), F("Could you tell me what time it ___?", "is", "", "statement order", sk=IQ),
       F("Do you know who ___ this song? (write, past)", "wrote", "", "statement order", sk=IQ),
       F("Find the mistake. Type the whole sentence correctly: “Do you know what does it mean?”", "Do you know what it means?|Do you know what it means", "", "statement order", sk=IQ, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “Can you tell me where is the station?”", "Can you tell me where the station is?|Can you tell me where the station is", "", "statement order", sk=IQ, d="H"),
       F("Find the mistake. Type the whole sentence correctly: “I wonder why did she leave.”", "I wonder why she left|I wonder why she left.", "", "no did", sk=IQ, d="H"),
       F("Type the word: what you think about something.", "opinion|an opinion", "o…", "opinion", sk="Vocabulary"),
       F("Type the word: the kind of person you are.", "personality|your personality", "p…", "personality", sk="Vocabulary"),
       C("Make the questions polite.", "Can you tell me where the concert {0}? Do you know {1} it's free? I wonder what time it {2}. What do you {3} we should wear?",
         ["is", "if|whether", "starts|finishes|ends", "think"], "polite indirect questions", "is / if / starts / think", sk=IQ, d="H"),
       F("Practice: Do you know how much the tickets ___? (cost)", "cost", "", "statement order", sk=IQ),
       F("Make this question polite. Start with 'Can you tell me …': Where is the music shop?", "/^can you tell me where the music shop is\\??$/i", "Can you tell me where …", "Can you tell me where the music shop is?", sk=IQ, d="H",
         ans="Can you tell me where the music shop is?"),
       F("Make this question polite. Start with 'Do you know …': Does she play the piano?", "/^do you know (if|whether) she plays the piano\\??$/i", "Do you know if …", "Do you know if she plays the piano?", sk=IQ, d="H",
         ans="Do you know if she plays the piano?"),
       W("Write three polite questions you could ask a musician in an interview. Use Can you tell me …?, Do you know …? and I wonder … .",
         [("uses Can you tell me", "\\bcan you tell me\\b"), ("uses Do you know or I wonder", "\\b(do you know|i wonder)\\b")],
         "Can you tell me when you started playing the guitar? Do you know how many songs you have written? I wonder what you do before a big concert.",
         words=24, sent=(3, 4), sk="Writing", d="VH"),
       F("Review: I wonder what she ___ about. (sing)", "sings|is singing", "", "statement order", sk=IQ),
       F("Review: Do you know ___ he's coming? (yes/no question)", "if|whether", "", "if", sk=IQ),
       MC("Review: which question is correct?", "Can you tell me when it starts?", ["Can you tell me when does it start?", "Can you tell me when starts it?"], o="O6", skill=IQ, reason="statement order."),
       ]
BANK_96 = {"r": L96[:2] + P96[0:5], "p": L96[2:] + P96[5:16], "a": P96[16:19], "m": P96[19:]}

# ================================================================== 9.7 personal account (light)
P97 = [F("I'm really ___ piano music.", "into", "", "be into", sk=PW), F("What I love about it ___ the melody.", "is", "", "What … is", sk=PW),
       F("Calm music helps me ___ concentrate.", "to", "", "help + to", sk=PW), F("Type the word: a special event.", "occasion|an occasion", "o…", "occasion", sk="Vocabulary"),
       MC("A personal account is written …", "in the first person, about your own experiences", ["in the third person, about a famous person", "as a list of facts"], o="O7", skill=PW, reason="I, my, me"),
       MC("Which sentence gives a personal example?", "My grandmother sings folk songs while she cooks.", ["Music is played in many countries.", "Pop music is popular."], o="O7", skill=PW, reason="a personal example"),
       F("Find the mistake. Type the whole sentence correctly: “One piece that is special for me is our school song.”", "One piece that is special to me is our school song", "", "special to", sk=PW, d="H"),
       F("Write one sentence about a piece of music that is special to you, and why.", "/\\bspecial to me\\b[\\s\\S]*\\b(because|as|since|remind|when)\\b/i", "One song that is special to me is … because …", "One song that is special to me is our class song because it reminds me of my friends.", sk=PW, d="H",
         ans="One song that is special to me is our class song because it reminds me of my friends.")]
BANK_97 = {"r": P97[:7], "p": P97[7:]}

# ================================================================== 9.9 autobiography (Track 69, light)
T69 = L("Track 69 · An autobiography: the prologue", "You will hear the beginning of a famous pianist's autobiography.", "cup:ge8/track69",
        [{"e": "🎹", "t": "Piano"}, {"e": "🚆", "t": "Train"}, {"e": "🏫", "t": "Conservatory"}])
L99 = lis([MC("Listen to Track 69. How old was the writer when his life was going to change?", "nine", ["five", "fifteen"], o="O9", skill=AB, reason="I was only nine years old"),
           MC("Listen again. Where was he going?", "to Beijing", ["to Shenyang", "to London"], o="O9", skill=LI, reason="the train to take us to Beijing, my new home"),
           MC("Listen again. How many children would he compete against?", "three thousand", ["fifteen", "eight"], o="O9", skill=LI, reason="I would be competing against three thousand boys and girls")], T69)
P99 = [F("I had never ___ so many people. (see)", "seen", "", "had never seen", sk=AB), F("I had been ___ since I was four. (practice)", "practicing", "", "had been + -ing", sk=AB),
       F("An autobiography is written in the ___ person.", "first", "", "first person", sk=AB), F("Type the word: the person who leads an orchestra.", "conductor|a conductor|the conductor", "c…", "conductor", sk="Vocabulary"),
       W("Write the opening of your own autobiography (6–8 sentences): an important moment in your life. Use the past simple, the past perfect and the past perfect continuous.",
         [("uses the past perfect", "\\bhad (never |already |just )?\\w+(ed|en|n|t|ne)\\b"), ("uses the past perfect continuous", "\\bhad been \\w+ing\\b")],
         "I was ten when I walked onto the stage for my first school concert. I had never sung in front of so many people. For weeks, I had been practicing the song in my bedroom every evening. My little brother had heard it so many times that he knew all the words. When the music started, my legs were shaking. Then I saw my grandmother smiling in the front row. I took a deep breath and began to sing. From that night on, I knew music would always be part of my life.",
         words=50, sent=(6, 10), sk="Writing", d="VH")]
BANK_99 = {"r": L99 + P99[:4], "p": P99[4:]}

BANK = {"9.1": BANK_91, "9.2": BANK_92, "9.3": BANK_93, "9.4": BANK_94, "9.5": BANK_95, "9.6": BANK_96, "9.7": BANK_97, "9.9": BANK_99}
BANK_KEEP_WRITING = {}


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic and genre of Global English 8, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(2, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")


READ = {
    "9.1": R("Survey report", "Read the results of a class music survey and notice expressions for likes and dislikes.", "Lesson 9.1 (LB pp. 200–201)", "A class asks students about their music tastes.",
             [["survey", "a set of questions you ask many people"], ["catchy", "easy to remember and fun to sing"], ["several", "more than two but not many"], ["except", "but not"]],
             "As you read, find every expression for likes and dislikes.",
             MC("What is the report about?", "the music tastes of students in a class", ["a school concert", "how to play the violin"], o="O1", skill=RD, reason="The whole text."),
             [ev(MC("Which genre was the most popular?", "pop", ["rap", "classical"], o="O1", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about rap and folk music?", 3, 5, "Paragraph 3.", o="O1"),
              ev(MC("What can't Ngoc stand?", "music made only on computers", ["the violin", "pop"], o="O1", skill=LD, reason="Paragraph 4."), 4),
              ev(MC("Who gave the class's favourite answer?", "Tu", ["Hieu", "Bao"], o="O1", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “I prefer rap ___ pop”. Type one word.", "to", "", "prefer A to B", sk=LD),
              F("Paragraph 2: “I'm keen ___ songs with a catchy melody”. Type one word.", "on", "", "keen on", sk=LD)],
             W2("Read to write: write two sentences for the survey about your own music tastes.", [("says what you like", "\\b(into|keen on|love|fan of|prefer|crazy about)\\b"), ("says what you don't like", "\\b(can'?t stand|not (so )?keen|don'?t like|hate)\\b")],
                "I'm really into folk music. I'm not so keen on rap because it's too fast.")),
    "9.2": R("Magazine profile", "Read a profile of a young musician and notice adjectives with prepositions.", "Lesson 9.2 (LB pp. 202–203)", "A young dan bau player wins a national competition.",
             [["note", "a single musical sound"], ["float", "move slowly through the air"], ["judge", "a person who decides who wins"], ["tradition", "something people have done for a long time"]],
             "As you read, find what Chau is passionate about.",
             MC("What is the profile about?", "a talented young dan bau player", ["a music school in Hue", "how to make a dan bau"], o="O2", skill=RD, reason="The whole text."),
             [ev(MC("What happened when Chau walked onto the stage?", "the audience went silent", ["the audience laughed", "the lights went out"], o="O2", skill=RD, reason="Paragraph 1."), 1),
              EVQ("Which paragraph tells us what the judges said?", 3, 5, "Paragraph 3.", o="O2"),
              ev(MC("Who taught Chau to play?", "her grandfather", ["her mother", "a teacher in Ha Noi"], o="O2", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("What does Chau say being a professional musician is about?", "hard work and loving what you do", ["winning prizes", "being famous"], o="O2", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “a village near Hue that is famous ___ its musicians”. Type one word.", "for", "", "famous for", sk=AP),
              F("Paragraph 4: “She's passionate ___ teaching the dan bau”. Type one word.", "about", "", "passionate about", sk=AP)],
             W2("Read to write: write two sentences about a talented person you know. Use adjectives with prepositions.", [("uses an adjective + preposition", "\\b(good at|passionate about|famous for|proud of|interested in|keen on)\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "My cousin is very good at singing. Our family is really proud of her.")),
    "9.3": R("Teacher's account", "Read a teacher's account of how music helps her students and notice what meaning 'the thing(s) that'.", "Lesson 9.3 (LB pp. 204–205)", "A teacher uses an interactive music program at a special school.",
             [["tablet", "a small flat computer with a touch screen"], ["upset", "unhappy and worried"], ["concentrate", "give all your attention to something"], ["voice", "a way of expressing your ideas"]],
             "As you read, find what the teacher has noticed.",
             MC("What is the account about?", "how music helps students at a special school", ["how to build a tablet", "a famous orchestra"], o="O3", skill=RD, reason="The whole text."),
             [ev(MC("How does the program make sounds?", "students move a finger across the screen", ["students sing into it", "a teacher presses a button"], o="O3", skill=RD, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about Kien?", 3, 5, "Paragraph 3.", o="O3"),
              ev(MC("What surprised the teacher most?", "how the students' confidence grew", ["how loud they were", "how much the program cost"], o="O3", skill=WH, reason="Paragraph 4."), 4),
              ev(MC("What does music give the students?", "a voice", ["a job", "a prize"], o="O3", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 3: “___ I've noticed is that students become much calmer”. Type one word.", "What", "", "what = the thing that", sk=WH),
              F("Paragraph 2: “depending on ___ each student likes”. Type one word.", "what", "", "what = the things that", sk=WH)],
             W2("Read to write: write two sentences about what music does for you. Start one with 'What I …'.", [("starts with What I", "\\bwhat i\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "What I love about music is that it makes me calm. It also helps me sleep at night.")),
    "9.4": R("Concert review", "Read a review of a school concert and notice participle clauses and so / neither.", "Lesson 9.4 (LB pp. 206–207)", "Three groups perform at a school Music Night.",
             [["tin roof", "a roof made of thin metal"], ["clap along", "hit your hands together in time with music"], ["drift", "move slowly on water"], ["chase", "run after someone"]],
             "As you read, find what each piece of music sounded like.",
             MC("What is the review about?", "a school concert", ["a music shop", "a famous band"], o="O4", skill=RD, reason="The whole text."),
             [ev(MC("What did the percussion piece sound like?", "heavy rain falling on a tin roof", ["a bird singing", "a train"], o="O4", skill=PS, reason="Paragraph 2."), 2),
              EVQ("Which paragraph is about the dan bau solo?", 3, 5, "Paragraph 3.", o="O4"),
              ev(MC("What were the violins like?", "children chasing each other", ["birds flying", "rain falling"], o="O4", skill=PS, reason="Paragraph 4."), 4),
              ev(MC("Which piece got the highest mark?", "the dan bau solo", ["the percussion piece", "the orchestra"], o="O4", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “it sounded like heavy rain ___ on a tin roof”. Type one word.", "falling", "", "participle clause", sk=PS),
              F("Paragraph 3: “'I loved the dan bau,' said Hai. 'So ___ I,' said Linh.” Type one word.", "did", "", "So did I", sk=PS)],
             W2("Read to write: describe a piece of music in two sentences. Use 'It sounds like … -ing'.", [("uses sounds like", "\\bsounds? like\\b"), ("uses an -ing form", "\\b\\w+ing\\b")],
                "My favourite song starts slowly. It sounds like waves crashing on a beach.")),
    "9.5": R("Science article", "Read about research into music around the world and notice how research is reported.", "Lesson 9.5 (LB pp. 208–209)", "Can people understand music from any culture?",
             [["online", "on the internet"], ["healing", "making people well again"], ["surprisingly", "in a way you didn't expect"], ["wherever", "in any place"]],
             "As you read, find what the study showed.",
             MC("What is the article about?", "a study into how people understand music", ["a new pop song", "how to sing a lullaby"], o="O5", skill=RD, reason="The whole text."),
             [ev(MC("What did the researchers want to find out?", "if people can tell what a song is for", ["which song is the longest", "who sings best"], o="O5", skill=RR, reason="Paragraph 1."), 1),
              EVQ("Which paragraph describes how the study was done?", 2, 5, "Paragraph 2.", o="O5"),
              ev(MC("Which songs were the easiest to recognise?", "dance songs and lullabies", ["love songs", "healing songs"], o="O5", skill=RR, reason="Paragraph 3."), 3),
              ev(MC("What were dance songs usually like?", "fast with a strong rhythm", ["slow and soft", "very quiet"], o="O5", skill=RD, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “Participants ___ asked what each song was used for.” Type one word.", "were", "", "past passive", sk=RR),
              F("Paragraph 4: “This ___ that people everywhere use music in similar ways.” Type one word.", "suggests", "", "suggests that", sk=RR)],
             W2("Read to write: report the main result of the study in two sentences of your own.", [("uses a reporting verb", "\\b(found|showed|suggests|suggested)\\b"), ("mentions songs", "\\b(song|lullab|dance|music)\\w*\\b")],
                "The study found that people could identify the function of most songs. It showed that lullabies and dance songs were the easiest to recognise.")),
    "9.6": R("Radio interview", "Read a school radio interview and notice polite indirect questions.", "Lesson 9.6 (LB pp. 210–211)", "A student interviews a guitar teacher.",
             [["listener", "a person who listens to the radio"], ["shy", "nervous about talking to people"], ["clue", "a small piece of information that helps you guess"], ["secret", "something you don't tell other people"]],
             "As you read, find all the polite questions.",
             MC("What is the interview about?", "music and personality", ["how to fix a guitar", "a school trip"], o="O6", skill=RD, reason="The whole text."),
             [ev(MC("How long has Ms Hanh been teaching the guitar?", "for about ten years", ["for one year", "for twenty years"], o="O6", skill=IQ, reason="Line 1."), 1),
              EVQ("In which line does An ask about sad songs?", 3, 5, "Line 3.", o="O6"),
              ev(MC("What happens to shy students' music taste?", "it changes as they grow in confidence", ["it never changes", "they stop listening to music"], o="O6", skill=RD, reason="Line 2."), 2),
              ev(MC("Why is the ukulele popular?", "it's small, cheap and easy to learn", ["it's very loud", "it's very old"], o="O6", skill=RD, reason="Line 4.")
                 , 4)],
             [F("Line 1: “Can you tell me how long you ___ been teaching the guitar?” Type one word.", "have", "", "statement order", sk=IQ),
              F("Line 4: “Do you know which instrument ___ the most popular?” Type one word.", "is", "", "statement order", sk=IQ)],
             W2("Read to write: write two polite questions you would like to ask your favourite singer.", [("uses a polite opening", "\\b(can you tell me|could you tell me|do you know|i wonder)\\b"), ("writes two questions", "[?.][\\s\\S]*[?.]")],
                "Can you tell me how you write your songs? I wonder what you do before a concert.")),
    "9.7": R("Personal account (model)", "Read a model personal account and notice how the writer uses personal examples.", "Lesson 9.7 (LB pp. 212–213)", "What does music mean to you?",
             [["while", "during the time that"], ["festival", "a special day or time of celebration"], ["bring together", "make people feel close to each other"], ["take you back", "make you remember the past"]],
             "As you read, find one personal example in each paragraph.",
             MC("What is the account about?", "what music means to the writer", ["how to play the piano", "the history of folk music"], o="O7", skill=PW, reason="The whole text."),
             [ev(MC("Who sings folk songs while she cooks?", "the writer's grandmother", ["the writer's teacher", "the writer's sister"], o="O7", skill=PW, reason="Paragraph 1."), 1),
              EVQ("Which paragraph is about music at school?", 3, 4, "Paragraph 3.", o="O7"),
              ev(MC("What puts the writer in a good mood before a test?", "fast music", ["calm music", "no music"], o="O7", skill=RD, reason="Paragraph 2."), 2),
              ev(MC("How does the lullaby make the writer feel?", "safe and calm", ["sad", "excited"], o="O7", skill=PW, reason="Paragraph 4."), 4)],
             [F("Paragraph 2: “Calm music helps me ___ concentrate”. Type one word.", "to", "", "help + to", sk=PW),
              F("Paragraph 4: “One piece that is special ___ me is a lullaby”. Type one word.", "to", "", "special to", sk=PW)],
             W2("Read to write: write two sentences about when you listen to music.", [("says when", "\\b(when|while|before|after|every|on the)\\b"), ("uses I", "\\bi\\b")],
                "I listen to music when I'm walking to school. Calm songs help me to relax before I go to sleep.")),
    "9.9": R("Autobiography extract", "Read part of a young drummer's autobiography and notice the past perfect and past perfect continuous.", "Lesson 9.9 (LB pp. 214–217)", "A young drummer remembers his first big concert.",
             [["mend", "repair"], ["bucket", "a container for carrying water"], ["shake", "move quickly up and down because you are afraid"], ["chopsticks", "two thin sticks used for eating"]],
             "As you read, find what the writer had done before the concert.",
             MC("What is the extract about?", "a boy's first big concert", ["a fishing trip", "a school exam"], o="O9", skill=AB, reason="The whole text."),
             [ev(MC("Where did the writer grow up?", "in a fishing village near Hoi An", ["in Ha Noi", "in Hue"], o="O9", skill=AB, reason="Paragraph 2."), 2),
              EVQ("Which paragraph describes how the conductor found him?", 3, 5, "Paragraph 3.", o="O9"),
              ev(MC("What did the writer realise before the concert?", "he had left his sticks on the bus", ["he had forgotten the music", "he was ill"], o="O9", skill=AB, reason="Paragraph 4."), 4),
              ev(MC("What has the writer done with the chopsticks?", "kept them ever since", ["given them back", "lost them"], o="O9", skill=RD, reason="Paragraph 5."), 5)],
             [F("Paragraph 2: “I had ___ drumming on his old plastic buckets since I was four”. Type one word.", "been", "", "had been + -ing", sk=AB),
              F("Paragraph 1: “I had never ___ so many red seats”. Type one word.", "seen", "", "had never seen", sk=AB)],
             W2("Read to write: write two sentences about something you had never done before an important day.", [("uses had never", "\\bhad never\\b"), ("writes two sentences", "[.!?][\\s\\S]*[.!?]")],
                "Before my first swimming race, I had never swum in a big pool. I had been practicing in the river near my house.")),
}

STOPS = {
    "9.1": [K("O1", "In the survey, which genre was the most popular?", "pop", "rap", "classical", "pop."),
            K("O1", "Which word means “the words of a song”?", "lyrics", "melody", "genre", "lyrics."),
            K("O1", "After can't stand, we use …", "the -ing form", "to + verb", "the past simple", "can't stand listening."),
            K("O1", "I'm not so keen ___ classical music.", "on", "of", "in", "keen on."),
            K("O1", "I prefer folk music ___ pop.", "to", "than", "from", "prefer A to B."),
            K("O1", "I'm really ___ K-pop.", "into", "in", "onto", "be into."),
            K("O1", "Which sentence is correct?", "I don't mind listening to jazz.", "I don't mind listen to jazz.", "I don't mind to listen jazz.", "don't mind + -ing.")],
    "9.2": [K("O2", "In the profile, what instrument does Chau play?", "the dan bau", "the piano", "the guitar", "the dan bau."),
            K("O2", "Which word means “very talented”?", "gifted", "nervous", "proud", "gifted."),
            K("O2", "She is good ___ playing the dan bau.", "at", "in", "on", "good at."),
            K("O2", "The village is famous ___ its musicians.", "for", "of", "about", "famous for."),
            K("O2", "Her parents are proud ___ her.", "of", "for", "about", "proud of."),
            K("O2", "I'm interested ___ learning the guitar.", "in", "on", "about", "interested in."),
            K("O2", "What is Chau passionate about?", "teaching children", "becoming famous", "travelling", "teaching the dan bau.")],
    "9.3": [K("O3", "In the account, where does the teacher work?", "at a special school", "at a concert hall", "at a radio station", "a special school."),
            K("O3", "Which word means “show a feeling with words, music or actions”?", "express", "relax", "focus", "express."),
            K("O3", "What can mean …", "the thing(s) that", "who", "because", "what = the thing that."),
            K("O3", "___ I've noticed is that they're calmer.", "What", "That", "Which", "What."),
            K("O3", "What I really like ___ the rhythm.", "is", "are", "be", "What … is."),
            K("O3", "Music helps you say ___ you feel.", "what", "which", "that", "what."),
            K("O3", "Which sentence is correct?", "What surprised me was their confidence.", "That surprised me was their confidence.", "Which surprised me was their confidence.", "What … was.")],
    "9.4": [K("O4", "In the review, who played the dan bau solo?", "Quynh", "Hai", "Linh", "Quynh."),
            K("O4", "Which word means “the speed of music”?", "tempo", "rhythm", "solo", "tempo."),
            K("O4", "There's someone ___ the drums.", "playing", "plays", "played", "participle clause."),
            K("O4", "'I liked it.' 'So ___ I.'", "did", "do", "was", "So did I."),
            K("O4", "'I don't like it.' '___ do I.'", "Neither", "So", "Either", "Neither do I."),
            K("O4", "'I'd give it 9.' 'So ___ I.'", "would", "will", "do", "So would I."),
            K("O4", "Which reply is correct? 'I can't hear it.'", "Neither can I.", "So can't I.", "Neither do I.", "neither + can.")],
    "9.5": [K("O5", "In the article, how many people took part?", "750", "60", "14", "750."),
            K("O5", "Which word means “a soft song to help a baby sleep”?", "lullaby", "anthem", "extract", "lullaby."),
            K("O5", "Participants ___ asked to listen.", "were", "was", "are", "past passive."),
            K("O5", "The study ___ that most people recognised lullabies.", "found", "find", "founded", "found that."),
            K("O5", "This ___ that music is universal.", "suggests", "suggest", "suggesting", "suggests that."),
            K("O5", "What were lullabies usually like?", "slow and soft", "fast and loud", "very long", "slow and soft."),
            K("O5", "Which sentence reports research?", "The results showed that people were good at it.", "I think people are good at it.", "Be good at it!", "showed that.")],
    "9.6": [K("O6", "In the interview, which instrument is the most popular this year?", "the ukulele", "the piano", "the drums", "the ukulele."),
            K("O6", "Which word means “a short, clever saying”?", "epigram", "quote", "opinion", "epigram."),
            K("O6", "After Do you know …?, we use …", "statement word order", "question word order", "do / does", "statement order."),
            K("O6", "Do you know what that ___?", "means", "does mean", "mean", "means."),
            K("O6", "I wonder why they ___ black.", "wear", "do wear", "wearing", "no do."),
            K("O6", "Do you know ___ she plays the piano?", "if", "that", "does", "yes/no → if."),
            K("O6", "Which question is correct?", "Can you tell me where the station is?", "Can you tell me where is the station?", "Can you tell me where does the station?", "statement order.")],
    "9.7": [K("O7", "In the model account, who sings folk songs while cooking?", "the writer's grandmother", "the writer's mother", "the writer's sister", "grandmother."),
            K("O7", "Which word means “a special event”?", "occasion", "anthem", "mood", "occasion."),
            K("O7", "A personal account is written in the ___ person.", "first", "third", "second", "first person."),
            K("O7", "Calm music helps me ___ concentrate.", "to", "for", "with", "help + to."),
            K("O7", "One piece that is special ___ me is a lullaby.", "to", "with", "at", "special to."),
            K("O7", "Why is music played on important occasions, says the writer?", "it brings people together", "it is cheap", "it is loud", "brings people together."),
            K("O7", "A good personal account includes …", "personal examples and feelings", "only facts and numbers", "no paragraphs", "personal examples.")],
    "9.9": [K("O9", "In the extract, what did the writer play the concert with?", "chopsticks", "his own sticks", "his hands", "chopsticks."),
            K("O9", "Which word means “the person who leads an orchestra”?", "conductor", "audience", "violinist", "conductor."),
            K("O9", "An autobiography is written in the ___ person.", "first", "third", "second", "first person."),
            K("O9", "I had never ___ so many red seats.", "seen", "saw", "see", "had never seen."),
            K("O9", "I had been ___ since I was four.", "drumming", "drummed", "drum", "had been + -ing."),
            K("O9", "I realised I ___ left my sticks on the bus.", "had", "have", "was", "had left."),
            K("O9", "How did the writer feel before the concert?", "very nervous", "bored", "angry", "his hands were shaking.")],
}

# ------------------------------------------------------------------ Unit Test
T62t = L("Track 62 · My kind of music", "Five teenagers talk about their music tastes.", "cup:ge8/track62", [{"e": "🎤", "t": "Pop"}, {"e": "🎧", "t": "Rap"}])
T64t = L("Track 64 · A music project", "A teacher talks about a project that helps young people through music.", "cup:ge8/track64", [{"e": "🎸", "t": "Band"}, {"e": "😊", "t": "Confidence"}])
T70t = L("Track 70 · An autobiography (part 2)", "The pianist remembers saying goodbye to his mother.", "cup:ge8/track70", [{"e": "🚆", "t": "Train"}, {"e": "👩", "t": "Mother"}])
T68t = L("Track 68 · Epigrams about music", "Tom and Raina talk about short sayings about music.", "cup:ge8/track68", [{"e": "💬", "t": "Epigram"}, {"e": "🤔", "t": "Philosopher"}])
LA1 = [MC("According to Bella, how long does a pop song last?", "about four minutes", ["about half an hour", "about ten minutes"], reason="a pop song only lasts about four minutes"),
       MC("How does Bruno describe the melodies of his favourite singer?", "simple and easy to remember", ["long and difficult", "sad and slow"], reason="The melodies are really simple and easy to remember"),
       MC("Where does Sangita go on Saturday mornings?", "to a music school", ["to a sports club", "to her grandmother's"], reason="I go to Saturday morning music school at the Academy of Music"),
       C("Complete the summary. (2 marks)", "James only listens to {0} music. He says the {1} are sometimes very clever.", ["rap", "lyrics"], "", "rap / lyrics", sk=LI)]
LA2 = [MC("What does the project help young people to do?", "learn to play instruments, sing and perform", ["write books", "play football"], reason="we help young people to learn to play instruments, sing and perform"),
       MC("How does making music make them feel?", "happier, calmer and more confident", ["tired and bored", "nervous"], reason="It makes them feel happier, calmer and more confident."),
       MC("How is making music different from sport?", "there are no winners and losers", ["it is more tiring", "you play alone"], reason="But, of course, there are no winners and losers."),
       C("Complete the summary. (2 marks)", "Writing the {0} for a song can help teenagers express their {1}.", ["lyrics", "feelings"], "", "lyrics / feelings", sk=LI)]
LB1 = [MC("Who will meet them in Beijing?", "his father", ["his teacher", "his grandparents"], reason="Your father will meet us at the train station."),
       MC("Why must his mother stay in Shenyang?", "she needs to keep her job", ["she is ill", "she doesn't like Beijing"], reason="I need to stay at my job in Shenyang."),
       MC("What does his given name, Lang, mean?", "brightness and sunshine", ["educated gentleman", "music"], reason="my given name, Lang, means “brightness and sunshine”"),
       C("Complete the summary. (2 marks)", "His mother worked as a telephone {0}. His father was his motivator, but his mother was his emotional {1}.", ["operator", "anchor"], "", "operator / anchor", sk=LI)]
LB2 = [MC("What does Raina think 'Where words fail, music speaks' means?", "there are some things you can't express in words", ["music is better than books", "you should not speak during music"], reason="there are some things you can't express in words"),
       MC("Who was Hans Christian Andersen?", "a writer of fairy tales", ["a composer", "a philosopher"], reason="he wrote fairy tales for children"),
       MC("Who was Confucius?", "a famous Chinese philosopher", ["a Russian composer", "a singer"], reason="Confucius was a famous Chinese philosopher."),
       C("Complete the summary. (2 marks)", "An epigram expresses an idea in an interesting or {0} way. Raina thinks we all need music if we want to be {1}.", ["amusing", "happy"], "", "amusing / happy", sk=LI)]
TXA = """The Bamboo Orchestra
In a small school in the mountains of Lao Cai, there are no pianos and no violins. But every Friday afternoon, the school hall is full of music. What the students play are instruments they have made themselves – from bamboo.
The idea came from Mr Sang, the music teacher. 'I'm really into traditional music,' he says, 'but instruments are expensive. Bamboo grows everywhere here, and it's free.' His students have made flutes, xylophones and drums.
Thuy, 13, plays a bamboo flute. 'I used to be shy,' she says. 'What I love is that nobody laughs when you make a mistake.' Her friend Giang agrees. 'So do I. Making music makes me feel braver.'
Last month, the bamboo orchestra performed at a festival in Sa Pa. The audience asked if they could buy the instruments – but the students said no. 'They're too special to us,' Thuy explained."""
TXB = """Can music help plants grow?
For years, some gardeners have said that their plants grow better when they play music to them. A group of students in Da Lat decided to find out if this is true.
Thirty bean plants were divided into three groups. The first group was played calm piano music for two hours a day. The second group was played loud rock music, and the third group heard no music at all.
After six weeks, the results showed that the plants in the piano group were slightly taller than the others. The rock group and the silent group grew to about the same height.
The students were surprised, but their teacher was careful. 'This suggests that calm music might help,' she said, 'but we need to repeat the experiment with many more plants before we can be sure.'"""
RA = [MC("Where is the school?", "in the mountains of Lao Cai", ["in Ha Noi", "by the sea"], reason="In a small school in the mountains of Lao Cai"),
      MC("What are the students' instruments made from?", "bamboo", ["metal", "plastic"], reason="from bamboo"),
      MC("Why did Mr Sang choose bamboo?", "it grows everywhere and it's free", ["it sounds louder", "the students asked for it"], reason="Bamboo grows everywhere here, and it's free."),
      MC("What instrument does Thuy play?", "a bamboo flute", ["a drum", "a xylophone"], reason="Thuy, 13, plays a bamboo flute."),
      MC("How does making music make Giang feel?", "braver", ["more tired", "shy"], reason="Making music makes me feel braver."),
      F("In paragraph 4, which word means 'played music in front of people'? Type it.", "performed", "", "performed", sk=RD),
      C("Evidence (2 marks): does the school have violins? Type yes or no, then copy the words that show it.", EV, ["no", "/there are no pianos and no violins/i || there are no pianos and no violins"], "", "no – “there are no pianos and no violins”.", sk=RD),
      C("Evidence (2 marks): did the students sell their instruments? Type yes or no, then copy the words that show it.", EV, ["no", "/the students said no/i || the students said no"], "", "no – “the students said no”.", sk=RD)]
RB = [MC("Where did the students do the experiment?", "in Da Lat", ["in Hue", "in Can Tho"], reason="A group of students in Da Lat"),
      MC("How many plants did they use?", "thirty", ["three", "six"], reason="Thirty bean plants"),
      MC("What did the first group hear?", "calm piano music", ["loud rock music", "no music"], reason="The first group was played calm piano music"),
      MC("How long did the experiment last?", "six weeks", ["two hours", "one year"], reason="After six weeks"),
      MC("Which plants grew the tallest?", "the plants in the piano group", ["the plants in the rock group", "the plants with no music"], reason="the plants in the piano group were slightly taller"),
      F("In paragraph 4, which word means 'wanting to avoid mistakes'? Type it.", "careful", "", "careful", sk=RD),
      C("Evidence (2 marks): did the rock group grow taller than the silent group? Type yes or no, then copy the words that show it.", EV, ["no", "/grew to about the same height/i || grew to about the same height"], "", "no – “grew to about the same height”.", sk=RD),
      C("Evidence (2 marks): is the teacher sure that music helps plants? Type yes or no, then copy the words that show it.", EV, ["no", "/before we can be sure/i || we need to repeat the experiment with many more plants before we can be sure"], "", "no – “before we can be sure”.", sk=RD)]
GA = [F("Use of English: I'm not so keen ___ classical music.", "on", "", "on", sk=LD), F("Use of English: I can't stand ___ to rap. (listen)", "listening", "", "listening", sk=LD),
      F("Use of English: The village is famous ___ its musicians.", "for", "", "for", sk=AP), F("Use of English: ___ I really like is the rhythm.", "What", "", "What", sk=WH),
      F("Use of English: There's someone ___ the drums. (play)", "playing", "", "playing", sk=PS), F("Use of English: 'I liked it.' 'So ___ I.'", "did", "", "did", sk=PS),
      F("Use of English: Participants ___ asked to listen.", "were", "", "were", sk=RR), F("Use of English: Do you know what that ___? (mean)", "means", "", "means", sk=IQ),
      F("Use of English: I had never ___ so many people. (see)", "seen", "", "seen", sk=AB),
      MC("Use of English: Choose the correct sentence.", "Can you tell me where the station is?", ["Can you tell me where is the station?", "Can you tell me where does the station?"], reason="statement order")]
GB = [F("Use of English: I prefer folk music ___ pop.", "to", "", "to", sk=LD), F("Use of English: Her parents are proud ___ her.", "of", "", "of", sk=AP),
      F("Use of English: Music helps you say ___ you feel.", "what", "", "what", sk=WH), F("Use of English: 'I don't like it.' '___ do I.'", "Neither", "", "Neither", sk=PS),
      F("Use of English: The study ___ that people recognised lullabies. (find)", "found", "", "found", sk=RR), F("Use of English: I wonder why they ___ black. (wear)", "wear", "", "wear", sk=IQ),
      F("Use of English: Calm music helps me ___ concentrate.", "to", "", "to", sk=PW), F("Use of English: I had been ___ for years. (practice)", "practicing", "", "practicing", sk=AB),
      F("Use of English: Do you know ___ she plays the piano? (yes/no)", "if|whether", "", "if", sk=IQ),
      MC("Use of English: Choose the correct sentence.", "I don't mind listening to jazz.", ["I don't mind listen to jazz.", "I don't mind to listening jazz."], reason="don't mind + -ing")]


def writing_set():
    q27 = W("Q27 (2 marks). Write ONE sentence about music you like or don't like. Use keen on, into, can't stand, don't mind or prefer … to.",
            [("uses a likes/dislikes expression", "\\b(keen on|into|can'?t stand|don'?t mind|prefer)\\b"), ("names a kind of music", "\\b(music|pop|rap|rock|jazz|folk|classical|song|songs|k-pop|soundtracks?)\\b")],
            "I'm not so keen on rock music because it's too loud.", words=6, sent=(1, 1), o="O1", hint="I'm into … / I can't stand …")
    q28 = W("Q28 (2 marks). Write TWO sentences: one polite indirect question and one sentence starting with What I … .",
            [("polite indirect question", "\\b(can you tell me|could you tell me|do you know|i wonder)\\b"), ("What I …", "\\bwhat i\\b")],
            "Can you tell me when the concert starts? What I really want is a seat at the front.", words=14, sent=(2, 2), o="O6", hint="Do you know …? · What I love is …")
    q29 = W("Q29 (6 marks). Write a personal account (80–100 words): What does music mean to you? Say what music you like, when you listen to it, music on special occasions and a piece that is special to you.",
            [("Content: says what music you like", "\\b(into|keen on|love|like|fan of|prefer)\\b"), ("Content: says when you listen", "\\b(when i|while i|every|before|after)\\b"),
             ("Organisation: special occasions", "\\b(festival|wedding|ceremony|birthday|school|occasion|tet|anthem)\\b"), ("Organisation: a special piece", "\\b(special to me|remind|favourite|memorable)\\b"),
             ("Language: what = the thing that", "\\bwhat i\\b"), ("Language: music vocabulary", "\\b(melody|lyrics|rhythm|tempo|instrument|song|genre|soundtrack)\\b")],
            "Music is a big part of my life. I'm really into pop music because the melodies are catchy and the lyrics are easy to understand.\nI usually listen to music when I'm on the bus to school and while I'm doing my homework, because calm songs help me to concentrate.\nAt school, we sing our school song at every ceremony, and there is always music at Tet.\nOne song that is special to me is a lullaby my grandmother sang to me. What I love about it is that it reminds me of her.",
            words=70, sent=(5, 12), o="O7", hint="I'm really into … · I listen to music when … · One song that is special to me is … · What I love about it is …")
    return [q27, q28, q29]


TESTS = {9: (paper((T62t, LA1), (T64t, LA2), TXA, RA, GA, writing_set()), paper((T70t, LB1), (T68t, LB2), TXB, RB, GB, writing_set()))}
