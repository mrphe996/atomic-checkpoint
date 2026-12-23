# Progress Check English: how to write a paper (Stages 3–9)

You are the author of the papers named in your order. Read ONLY: this file, the sample `content/private/pc2/esl/esl6-a-p1.paper.txt` (copy its form and level of care, never its
questions), your packet `content/private/pc2/esl/packet<stage>.md` (what the course teaches; what is used already) and the lines of your papers in `content/private/pc2/esl/PLAN.md`
(`grep -A2 "^### 6-b"`). Work alone, start no other agents. Write only files `content/private/pc2/esl/esl<stage>-<letter>-p1.paper.txt`. Do not touch git, Supabase, web/, tools/.

## What a good paper is
- A real end-of-stage exam: every skill in one paper, short clear tasks, each part tests one thing, easy parts first in every section. Every answer is WRITTEN: a word, a short answer,
  a name, the letter of a picture, text or sentence that stands in the paper. Never A/B/C choices of an answer, true/false or "choose the right word".
- One right answer, and the paper itself decides it. The learner finds it by understanding: the question says it in other words than the text or the recording, a tempting wrong detail
  stands near, and the text shows why it is wrong. Nobody can answer from general knowledge, the title, another question or a picture.
- Natural British English for the age (inside the stage: grammar and words of the packet and of earlier stages). Real situations with a small surprise, a joke or a feeling, not
  textbook talk. Kind and safe: no child goes off with a stranger, climbs, swims or makes fire alone; nobody dies; nobody is laughed at.
- Invented people, places and firms. A fact of the real world only when you are sure of it. Every time, price, sum, age and date adds up.
- Names from the two countries of the plan (easy to say aloud); within one paper no two names with the same first letter, nobody named like a person of the sample.
- Hard papers (letters d, e and h, i, j): same form, same grammar and same words as the stage, but the learner has to put two details together, understand a hint, a change of mind or a feeling that is
  not named; texts in the upper half of the word range.

## The frame (the checker refuses anything else)
| | Stages 3–4: 45 min, 4 × 10 = 40 marks | Stages 5–6: 60 min, 4 × 12 = 48 | Stages 7–9: 75 min, 4 × 15 = 60 |
|---|---|---|---|
| A · Listening | 1 [5] five short conversations, eight pictures, letters · 2 [5] one call or talk, notes with five gaps | 1 [5] as Stage 3 · 2 [4] talk or message, notes with four gaps · 3 [3] interview, short answers | 1 [5] five short recordings in one file, one short answer each (1–4 words) · 2 [5] talk, notes with five gaps · 3 [5] interview or discussion, short answers: a detail, a reason, an opinion, a feeling, what somebody will do |
| words heard | St 3: 250–480 · St 4: 300–540 | St 5: 450–800 · St 6: 500–900 | St 7: 650–1100 · St 8: 700–1200 · St 9: 750–1300 |
| B · Reading | 3 [4] six short texts A–F in a table, four questions, answer = letter · 4 [6] story or article, short answers | 4 [4] four children, answer = name · 5 [8] story or article, short answers, one part [2] `explain` | 4 [5] either an article with gaps (1)–(5) and seven sentences A–G, or five people and seven texts A–G; answer = letter · 5 [10] long text, 8 parts or so, one or two of them [2] `explain` with proof from the text |
| length of the long text | St 3: 140–190 · St 4: 190–250 words | St 5: 260–340 · St 6: 320–420 | St 7: 380–480 · St 8: 430–540 · St 9: 480–620 |
| C · Use of English | 5 [4] four pictures A–D and a clue, word with its first letter · 6 [4] text of 45–70 words, four gaps (the word in brackets in the right form, or ONE word) · 7 [2] put the words in order, two sentences | 6 [4] first letter and one line a letter · 7 [5] text with five gaps, ONE word each · 8 [3] second sentence, word in brackets | 6 [5] text of 90–130 words, five gaps, ONE word each · 7 [5] text of 90–130 words, five gaps, the word in brackets in the right form (word formation: strong → strength) · 8 [5] five second sentences, word in brackets |
| D · Writing | 8 [4] note · 9 [6] story, description, diary, letter | 9 [4] message · 10 [8] story, report, description, review … | 9 [5] email or message · 10 [10] article, essay, letter, review, report, story |
| words asked for | St 3: 15 to 25 / 35 to 50 · St 4: 20 to 30 / 45 to 65 | St 5: 20 to 35 / 60 to 90 · St 6: 25 to 40 / 80 to 120 | St 7: 35 to 50 / 110 to 150 · St 8: 40 to 60 / 130 to 170 · St 9: 45 to 70 / 150 to 200 |

In the long text ask about: a detail said in other words · the reason for something · a word of the text ("Find a word in paragraph 2 that means …") · what "it / they / there" stands for ·
how somebody feels and what shows it · what the writer wants to say (Stages 7–9). Follow the order of the text.

## The file (see the sample; a field stands at the start of a line, a line with two spaces in front goes on with the field above)
Head: `paper:` id · `subject: English as a Second Language` · `set:` capital letter · `level:` normal or hard · `stage:` · `number: 1` · `minutes:` · `note:` as in the sample ·
`cast: Narrator guide, Kate girl, Leo boy2, …` (types: guide, girl, boy, woman, man, grandma, grandpa; a second voice of the type: girl2, boy2, woman2, man2; two people who talk with each other never have the same type).
Then `section: A · Listening`, `=== 1`, lines of the lead-in, `pics: @ladder | @torch | …` (drawings of the library, A, B, C …), `listen: 1.mp3 | title` with `script: Name: words`, then the parts: `--- a [1] short LIS`.
Codes: LIS, REA, USE, WRI. Parts are lettered a, b, c in each question. In the lead-in: `> # Title`, `> text`, a bare `>` between paragraphs = a framed text; `| Letter | Text |` lines = a table (first line = heading; `**Title.**` in a cell is bold).
- `short`: `accept: hammer | a hammer` (every right form; a letter or name alone when that is asked) or `accept: /\b(?:broke|broken|hurt)\b[^.]*\bleg\b/` with `model: She broke her leg.` A pattern must want the
  thing that makes the answer right and nothing of the wrong ones. Write numbers and times in every form (quarter to four, 3.45, 3:45, 15.45).
- `cloze`: `text: … {1} … {2} …` (`\n` = new line), one `gap: word | other right word` line for each gap.
- `explain` [2]: `point: it was freezing = freez\w* | froze\w* | \bcold\b` lines, `need: 2`, `model:`.
- `para`: see Writing. · Every part has `reason:` = the words of the text or the rule that prove the answer (shown to the learner after marking).
- Section C: `strict: 1` in every part and ALL words that are right there; the context must leave only them. First letter with lines: `b _ _ _` (one line for each other letter). In "word in brackets" tasks the word stands at the end of the
  first sentence: `You won't catch the bus if you don't hurry. (unless)` and the gap takes two or three words (Stages 8–9: two to five). A comment line `# unit 5: quantifiers` above a part says what it tests.
- The marker: capitals, full stops and, outside `strict`, one wrong letter do not matter; a short answer may stand in a whole sentence; two answers with "or", "and" or a comma are wrong.

## Recordings
Written to be spoken: short sentences, short forms, no brackets, no sounds in words, no line under five letters ("Yes!" alone). Times and prices in words ("half past four"); a spelt name in letters with commas ("M, A, R, L, O").
Question 1: the Narrator opens each one: "Conversation one. What did the boy leave at home?" Stages 3–6: each conversation names two or three of the pictures, the wrong ones are refused for a reason one can hear; three of the eight pictures are never an answer.
Choose drawings a child names at once (things, animals, food, clothes, tools, vehicles, places): all names are in `content/private/pc2/esl/drawings.txt`; look at them with `python3 content/private/pc2/esl/pics.py @fox @owl …`, no two alike.
The notes of question 2 follow the order of the talk but not its words; each gap has a tempting wrong word (the usual time and today's time). Only words the learner can write down.

## Writing (the computer marks it: one `point:` = one mark)
- The task says who reads it, what it is, and names EVERY content point that earns a mark, in the same words as the `point:` label. It ends: "Write 80 to 120 words."
- `topic:` six or more words that a text on this task has (two of them must be there, or the text earns 0); `words:` the lower number; `model:` a text a good pupil of the stage could write, inside the word range; `reason:` as in the sample.
- [4]: three content points + `@neat`. [5]: three content points + `@neat` + `@clean`. [6]: three content points + one of `<<past3>>`, `<<describe>>`, `<<links2>>` + `@words` (lower number) + `@neat`.
  [8]: four content points + `<<past>>` or `<<links3>>` + `@words` + `@neat` + `@clean`. [10]: five content points + `<<links4>>` + one more of the text type (`<<past>>`, `<<both>>`, `<<end>>`, `<<formal>>`, `<<recommend>>`) + `@words` + `@neat` + `@clean`.
- Content points: a pattern of your own for the thing itself, or a ready one: `point: says when the party starts = <<when>>`, `point: says what was broken = \b(?:broke|broken|smashed|cracked)\b | \bin pieces\b`.
  Ready ones: when, where, meet (a place to meet), plan (what you will do together), bring, invite, sorry, thanks, ask (asks something), reason, opinion, recommend, feel, future, suggest, advice, describe (two adjectives), describe3, example, speech,
  both (two sides), end (an ending with one's view), hello, bye, formal (Dear … Yours …), past (five verbs in the past), past3 (three), links2, links3, links4 (joining words). They can be joined: `<<reason>> | \bdentist\b`.
  A point must not be earned by every text: what is special in your task needs your own words. Think of what pupils really write: short, simple, with mistakes.
- Under each writing part four learner answers as comments: `# ok:` a good one in quite other words than the model, `# ok:` or `# 7:` a second idea, `# 5:` a weak one with grammar mistakes and one point missing (count its marks honestly), `# bad:` a good text about something else.
Under every `short` answer with a pattern and every `explain`: two `# ok:` in a pupil's words and two `# bad:` (the tempting wrong detail; the words of the question given back).

## What second readers had to repair most in Papers 1–5 (look for it before you hand in)
- A key that refuses right answers: write down how five different pupils would say it (one word, a whole sentence, another word for it, a time or price in every form) and make the pattern take all five; then the two wrong details, which it must refuse.
- A second fair answer: for every question read the whole text or script again and look for another sentence that also answers it. Take that sentence out or make the question narrower ("How is the boy going to help at the library?").
- "Put the words in order" with two right orders, a gap with two right words (with / using, when / while), a second sentence with a second natural form (are having / have been having; just, already, still): one context word more, or all of them in the key.
- An answer nobody can know from the paper alone (it needs geography, or the script only hints at it): somebody says it once in plain words.
- "it", "they", "there" with nothing near that they can stand for; a sum, a date or an age that does not add up; a proof point in `explain` that every answer earns.

## Order of work
1. Read. 2. Plan each paper in your head: what is heard, what is asked, where the trap is. 3. Write one paper with one Write. 4. `node tools/pc_english.mjs content/private/pc2/esl/<id>.paper.txt` until it says "all right" (it checks frame, keys, letters, lengths, your comments,
copies of the course). A "copy" line for a common short sentence: change a word. 5. Stages 3–6: `python3 content/private/pc2/esl/pics.py <file>` and look at the picture once. 6. Read `node tools/pc_english.mjs --sheet <file>` as a pupil and answer every part: is there a second right
answer? is the wrong detail really wrong? does another question give it away? Repair. 7. Next paper.
At the end: `node tools/pc_english.mjs content/private/pc2/esl/esl<stage>-*.paper.txt` (all papers of the stage at once: it also finds sentences that stand in two papers) and `node content/private/pc2/esl/overview.mjs esl<stage>-` (names, first-letter words and pictures that come twice: change yours, the older papers a–e are finished and stay as they are).
Final message, under 100 words: what you changed in the plan, what you are unsure of, faults of the tools.
## Stages 1–2 (children of 5 to 7 years; the paper is done on a tablet, an adult may sit next to the child)
The same file and rules, but another frame: **30 minutes, 4 × 5 = 20 marks, 8 questions**. Sample: `esl2-a-p1.paper.txt`. Every word and pattern comes from the list of the stage in `packet12.md`.
| | Stage 1 | Stage 2 |
|---|---|---|
| A · Listening (words heard, the guide's instructions not counted: 60–160 / 90–220) | 1 [3] three very short talks (2–3 lines), six pictures, letters · 2 [2] one talk, `cloze` with two gaps: a number and a word | the same |
| B · Reading | 3 [3] three sentences, five pictures, letters · 4 [2] framed text of 20–35 words, two answers of one word or number | 3 the same with two short sentences each · 4 text of 35–60 words |
| C · Words and sentences (section name `C · Use of English`) | 5 [3] three pictures, word with its first letter (3–5 letters) · 6 [2] put 3–4 words in order | 5 words of 3–7 letters · 6 put 4–6 words in order |
| D · Writing | 7 [2] `cloze`, two sentences about oneself, any true answer counts · 8 [3] a picture (`pics:` with one drawing), "Write two sentences." | the same; 8 asks for a reason or a colour, too |
- `say: q1.mp3 | Look at the pictures. Listen. Write the letter.` stands in every question (q1 to q8): the guide reads the instruction, so that a child who cannot read it yet can work. The same instruction stands in the lead-in, short.
  In question 3 and 4 the sentences and the text are NOT read aloud: that is what the child has to do.
- One idea in a sentence, 3–8 words. The names of the children in the talks are short. Something nice or funny happens in every talk and text. Two of the three wrong pictures are named and refused ("Is it a dog?" "No, it isn't!").
- 7: `gap: six | /^(?:[4-9]|four|five|six|seven|eight|nine)$/` and `gap: cake | /^[a-z][a-z ]{1,24}$/`. 8: `point: names what is in the picture = …`, `point: says something about it = …`, `point: capital letters and full stops are right (one slip is let through) = @neat`, `words: 4`, `topic:` words of the picture (one of them is enough when the list is short).
- Learner answers under 8: two `# ok:`, one `# 2:` or `# 1:`, one `# bad:`.

Scratch files: only in `/tmp/<your paper id>/` (others work at the same time); never delete or overwrite anything else in /tmp.
