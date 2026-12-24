# ESL standard (Stages 1–9, December 2026)

Sources: the owner's work order and handbook (22 Dec 2026), the school's own unit tests (Drive folder "3. Cambridge Unit Test": format, length and level only, never a sentence), Cambridge English as a Second Language 0057 and 0876.
Model unit: Stage 6 Unit 1 (web/content/stage26-unit01.json). Copy its method, never its questions.

## What a question must do
1. It asks for something the learner has to understand or make in English. A sentence of the lesson with one word taken out is not a question.
2. One question, one task. The learner knows exactly what to type: a word, a whole sentence, how many sentences.
3. Every right answer is accepted. A gap has one answer because of its context (a time word, a reason, the verb in brackets, the first letter, two words to choose from), or all the words that fit are accepted.
4. A wrong answer gets its own short sentence ("mis", or the text after "::" of an option). Never only "Not quite".
5. British English, natural sentences for the age, many names and settings, true facts (count the people of a text; look up a number of nature or history).
6. The answer does not stand in another question of the lesson or the paper, nor in the title or the picture.

## Stages
- Stages 1–2 (tap room): one tap, a picture on every card, up to 7 words in an answer, 10 in a question. The Grammar round of a lesson has 5 cards: look (choose what is right for the picture), speak (say a sentence), rule. Every spoken sentence has a recorded clip of the guide (numbers as words).
- Stages 3–5: Practice 8 + 16 + 4–6 questions a lesson; pictures from the library; writing of 1–4 sentences with a reader and a reason.
- Stages 6–9: listening for gist, detail and attitude; "Read to write" (first question about the whole text, three or four questions of evidence, language in the text, a short text of one's own); Use of English in the form of the school's tests; writing for a reader.

## Pictures (Stages 3–9)
- One CamDay drawing of a thing that the question or its text names. Never the answer, an option, or a word of the instruction; none for a question about a colour, a number, a look or the meaning of a word. None under a recording that has its own pictures. A writing task shows what its first two sentences are about. No drawing is better than a loose one.
- `python3 tools/esl_pics.py [course …]` gives every question its drawing (table `content/authoring/esl_pics.json`: words, and the drawing of a text chosen by hand). Run it after new questions, then `python3 tools/build_qfigs.py <course>`. The owner wants a picture on at least 35% of the ESL questions (now 46–72%, the pictures of recordings counted).

## Unit Test (papers A and B)
- Same skills and level in A and B, another situation, reader and text type. No question of Practice, not even with another instruction (check: `content/private/align/esl/copies.py`, by the sentence and the options, not by the instruction).
- The form of the school's papers: vocabulary (first letter and the number of letters, a word from the context), grammar (verb in brackets, one word is wrong, say it in another way, words in order), listening, reading with evidence, writing.
- Paper B has its own recordings from Stage 6 on.

## Progress Check (owner, 23 and 24 Dec 2026: ten papers a stage, 5 normal and 5 hard, every skill in each)
- One paper = four sections with equal marks: Listening, Reading, Use of English, Writing. Stages 1–2: 30 minutes, 20 marks (the guide reads every task aloud, a tap on a picture writes its letter); 3–4: 45 minutes, 40 marks; 5–6: 60 minutes, 48 marks; 7–9: 75 minutes, 60 marks. Papers 1–3, 6 and 7 normal, 4, 5, 8, 9 and 10 hard; ids `esl6-a-p1` … `esl6-j-p1`. All 90 papers are written (24 Dec 2026).
- Listening is done on the platform only: a recording plays at most twice; after the paper is handed in the learner can hear it again and read its words. The printed paper leaves the section out and says so.
- Every answer is written (a word, a short answer, a name, the letter of a labelled picture, text or sentence). Speaking is not part of the paper (neither is it in the Cambridge papers), the computer cannot mark a voice fairly.
- What earns a mark in a writing task is asked for in the task ("Join your ideas with words such as but, because or when."); the checker refuses a task that marks joining words without a word about them.
- How to write one: `pc-fast/english-BRIEF.md` (frame, form of the file, ready-made points for writing tasks in `tools/pc_points.mjs`); second reader: `pc-fast/english-QA.md`; checks: `node tools/pc_english.mjs`; recordings: `tools/pc_rec.py` (words a minute at most: Stage 1 112, Stage 2 118, Stage 3 130, Stage 4 135, from Stage 5 150). Every line of a recording is compared with its script: a voice sometimes says another word (“grandfather's” for “grandmother's”), stutters or leaves a sentence out; such a line is recorded again.

## Marking of paragraphs
Each task has points (what the task asks for, one mark each, in words a learner understands), topic words (without them the answer scores 0), a model, two other right answers and a near miss. The real marker runs all of them before a question is accepted.

## Tools
- `node tools/esl_apply.mjs [--check] <lines.jsonl>`: puts new questions and repairs into the keyed units (private) and the public copy. It refuses unknown keys, a model that fails, a text about something else that scores, copies, US spelling, a recording that is not there. A test question, and a Practice question that does not stand alone, keeps the text and the recording of the question it replaces.
- Blind QA for every new question: a second reader answers from a sheet without keys (text, words of the recording, facts of the picture), adds other right answers and notes; the real marker marks these answers; every loss is repaired.
- Recordings: scripts final first, then VoiceZuno; speech recognition compares every file with its script; about 140 words a minute. Cast (ElevenLabs, British): Alice reads every Listen and say card; girls Emmaline and Lucy, boys Peter and Adam Greene, women Juliet and Adela, men James and Andrew, Harriet and Grandfather Joe for grandparents.
- Tests: `node --test tests/public-tests.test.mjs` (no keys in public papers, True/False balance, recordings present), `python3 tests/e2e_esl_grammar_kids.py`, `python3 tests/e2e_listen_play.py`, `python3 tests/e2e_tap_fit.py 21 22`.
