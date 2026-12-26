# QA of End of Unit Tests (Maths 1-2, Science 1-6): solve blind, read strictly, repair

You did not write these papers. Work alone, start no other agents, no git, scratch files only in /tmp/qa-<first unit>/. Run every command from the repo root. Read BRIEF-units.md in this folder first (rules and kit).
1. **Solve blind.** `python3 content/authoring/eou/pages.py <your units>` prints them; open each /tmp/eou/<unit>.png with Read (for a small detail: `pdftoppm -r 110 -f 3 -l 3 -png /tmp/eou/<unit>.pdf /tmp/qa-x/p`) and answer every part as a good learner of this stage,
   from the page alone. Write your answers down (/tmp/qa-.../<unit>.txt) BEFORE you open a key (web/content/eou/<unit>.key.json) or a script. Then compare. For each difference: is the key wrong, can the question be read in two ways, is the picture unclear, or did you slip?
2. **Strict teacher**, every part: true facts, right numbers (count the things in the picture yourself); one reading; says exactly what to do; everything marked is asked for; inside the lessons of the unit and the stage (the digest: objectives and lesson headings at the top
   of each lesson); short easy words; the picture shows what the words say, is big enough, not cut off, and does not give the answer; no other question or picture gives it away; a guess does not win; the key names every kind of right answer and splits 2-3 marks so that a parent
   who is not a teacher can mark it. Stage 1: no written sentence needed. ★ questions really need one step more.
3. **Copies.** A question that is a Practice or Unit Test question of the digest with other names or numbers, or the same idea twice in your papers: replace the weaker one by a new idea for the same lesson and marks.
4. **Repair** in the script content/authoring/eou/<unit>.py (smallest change), run it until there is no ERROR, `python3 tests/eou_check.py`, print the changed papers again and look at them. A page that is nearly empty because the next question is big: change the order inside the
   section or make the picture more compact if that is easy; otherwise leave it.
Final message, under 200 words: real errors repaired (wrong key, wrong fact, unclear, off the stage, copies) with unit and question number; general lessons (at most 3); what you did not check.
