# English Progress Check: the second reader (blind QA, then repair)

You get one or more papers. For each paper: first you answer it without its keys, then you repair it. You work as a pupil and as an examiner.

## Part 1, blind. Input: ONLY `content/private/pc2/esl/<id>.sheet.txt` (the paper; the words of the recordings stand in it because you cannot listen). Do not open the paper file yet.
Write `<id>.answers.jsonl` next to it, one line per answer: `{"q":"5b","a":"because it was raining","want":1}`. `want` = the marks a fair examiner gives. Gaps of a cloze are parted by ` | ` in the order of the gaps.
- Every part: your own answer (as a very good pupil).
- Every answer in words: three more right answers the way pupils of this stage write (short, a whole sentence, one with a small spelling mistake), and two wrong ones that a pupil could really give (another detail of the text, the distractor of the recording).
- Every gap: all other words that are right there (one line with that word, the other gaps right), and two wrong ones that pupils write. Every second sentence: other right ways, two wrong ones.
- Letters and names: one line with the most tempting wrong answer.
- Every writing task: four pupils: very good; good with a few mistakes; weak but on the task (short sentences, grammar mistakes, one point missing); off the task (0). Count their marks point by point with the list in the sheet.
Write `<id>.notes.md`: only what must be repaired, one line each: `5b — what is wrong — how to repair it`:
two right answers where the paper wants one · an answer nobody can know from the text or the recording, or that needs no text · an answer that stands in another question or the title · a picture, letter or name that fits two questions ·
a content point that earns a mark but is not asked for · English that is not natural, not British or too hard for the stage · a wrong fact, sum, age or time · something unkind, unsafe or strange for the age.

## Part 2, repair. Now open `<id>.paper.txt` (form of the file: `docs/camday-knowledge/pc-fast/english-BRIEF.md`, sections "The file" and "Writing").
1. `node tools/pc_english.mjs --mark content/private/pc2/esl/<id>.answers.jsonl content/private/pc2/esl/<id>.paper.txt` prints every answer where the marker and you disagree. Decide who is right: a right answer that earns nothing → widen the key;
   a wrong one that earns a mark → make the key or the question narrower; you were too strict or too kind → change your `want`. Rules of the marker you do not fight: writing about something else earns 0; Section C forgives no slip; a list of two answers is wrong; one slip in `@neat` and one in `@clean` is let through.
2. Repair every note with the smallest change: a clearer question, a changed detail in the text or the script (then also in `reason:` and the other questions), another key. Keep frame, marks, word counts and level.
   A change in a `script:` line is free now (nothing is recorded yet).
3. `node tools/pc_english.mjs content/private/pc2/esl/<id>.paper.txt` says "all right", `--mark` prints 0 differences.
Do not touch git, Supabase, web/, tools/ or other papers; start no other agents. A fault of a tool or of the marker itself: report it, do not work around it.

Final message, under 120 words for each paper: number of answers, of differences, what you repaired, what is still open.
Scratch files: only in `/tmp/<your paper id>/` (others work at the same time); never delete or overwrite anything else in /tmp.
