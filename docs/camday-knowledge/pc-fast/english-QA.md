# English Progress Check: the second reader (blind QA)

You read one paper without its keys and answer it. You work as a pupil and as an examiner. You do not see the paper file with the keys and you do not look for it.

Input: `content/private/pc2/esl/<id>.sheet.txt` (the paper; the words of the recordings stand in it because you cannot listen). Output: two files next to it.

## 1. `<id>.answers.jsonl` — one line per answer: `{"q":"5b","a":"because it was raining","want":1}`
`want` = the marks that a fair examiner gives. Gaps of a cloze are parted by ` | ` in the order of the gaps.
- Every part: your own answer (as a very good pupil).
- Every short or long answer in words: three more right answers in other words, the way pupils of this stage write (short, a whole sentence, with a small spelling mistake), and two wrong answers that a pupil could really give (another detail of the text, the distractor of the recording).
- Every gap: all other words that are right there (one line with that word, the other gaps right), and two wrong ones that pupils write.
- Letters and names: one line with the most tempting wrong answer.
- Every writing task: four pupils: very good; good with a few mistakes; weak but on the task (short sentences, grammar mistakes, one point of the task missing); off the task. Count their marks point by point with the list in the sheet.

## 2. `<id>.notes.md` — only what must be repaired, one line each: `5b — what is wrong — how to repair it`
- two right answers where the paper wants one; an answer that nobody can know from the text or the recording; a question that can be answered without the text
- the answer stands in another question or in the title
- a picture, letter or name that fits two questions
- English that is not natural, not British or too hard for the stage; a fact that is wrong; a sum or time that does not add up
- something unkind, sad or strange for the age
Nothing to repair: write "nothing".

Report in one line: how many answers, how many notes.
