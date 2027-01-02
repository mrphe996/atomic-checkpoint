# AI in Camday (AI-CF-01, from 2 Jan 2027)
Read before touching the Tutor, AI marks, the speaking partner, photos of working, or what families are told about them.
Owner, 2 Jan 2027, 22:10: the AI of Camday uses Cloudflare too. Until then the five functions were written but had no model; on 21 Dec he had put them off because of the price of tokens.

## How it runs
- One file asks the model: `api/_lib/model.js`; `tools/build-edge.mjs` copies it to `supabase/functions/_shared/model.js`. Model: Gemma 4 26B on Cloudflare Workers AI. Nobody else talks to a model (`tests/ai-model.test.mjs`).
- The way: function of Supabase → `POST /ai` of the site (`cloudflare/worker.js`) → the model. No token of Cloudflare exists for it. The database makes a key for itself (migration `20270102000300_ai_door.sql`, in the vault, read only by the server through `public.ai_door()`); the site knows only its SHA-256, `AI_DOOR` in `wrangler.jsonc`, each site its own. Nobody types or sees a key (the owner, 22:49: he does not want to handle one). Without the key, or with an empty `AI_DOOR`, there is no AI, and everything works as before.
- Written Practice tasks are marked on the mark scheme that the page has (`api/_lib/publicq.js`), never on a second copy.

| What | Function | For whom | A day |
|---|---|---|---|
| Tutor Camday | `tutor` | 1-year plan, the family allows `ai_text`, no test open | 30 questions |
| Explanation in Practice that the keywords did not credit | `tutor`, `explain` | every signed-in learner, `ai_text` | 60 |
| Written task in Practice and Unit Test | `api`, `ai-mark` and `submit-test` | every signed-in learner, `ai_text` | 60 |
| Speaking partner | `api`, `speak` | 1-year plan, `ai_text` | 80 turns |
| Photo of working | `tutor`, `working` | 1-year plan, `ai_photo` | 15 |

- **Price:** 10,000 neurons a day are free for the whole Cloudflare account, both sites together, new at 07:00 in Vietnam. A mark takes about 4.5, a turn of speaking 4, an answer of the Tutor 7.5, a photo 9; that is roughly 50 learners a day. When it is used up nothing breaks: keywords mark, the scripted partner talks, the Tutor says that it cannot answer. Beyond that: Workers Paid, 5 USD a month, and 0.011 USD for every further 1,000 neurons. Use of the day: Cloudflare, AI, Workers AI.
- **Privacy:** the learner's own name, e-mail addresses and phone numbers are taken out first (`api/_lib/hide.js`); Cloudflare keeps nothing and trains on nothing (its docs, "Data usage"). Policy version 2027-01-03 and the question to parents (`web/family.js`) name Cloudflare.

## How the model was chosen (2 Jan 2027)
- Compared on the real prompts: 47 answers written for it (117 points), then 175 answers in pupils' words that had been labelled for the keyword marker before. Gemma 4 agreed with 98 % of the points and with 95 % of the labels, in 0.8 seconds. gpt-oss-120b did as well, but at five times the price and four times as slow; glm-4.7-flash was clearly worse.
- Letting it think first did not make the marks better, cost six times as much and cut off one answer in ten.
- The Tutor and the photo of working write their rough work into fields that stay on the server (`draft`, `lines`, `check`). Without that the Tutor once called a right answer "not yet right"; with it all 45 tries were judged rightly.
- Before another model takes its place: the same comparison again (a closed door on the trial Worker for one evening, commit 9175b853), then the one line in `model.js`.

## Checked live
On production since 2 Jan 2027, 23:29, with the move of camday.academy to Cloudflare (functions `api` and `tutor` at eb9ccf8d, the same as on the trial site). Seen there: the model answers the database with its key, 404 without one, both functions refuse a visitor. No learner has used it on production yet.

2 Jan 2027, 22:56, on the trial site with a signed-in test learner: a right step and a wrong one (in Vietnamese) to the Tutor, an explanation in other words and a wrong one, a written task of English 8, a turn of speaking with a mistake, a photo with a slip and a photo of 360 KB that was all right. All eight were answered by the model and judged rightly, the photos in under five seconds.

## Not done
- Real handwriting and real children's answers; English tasks of Stage 3 to 6 only in a few samples.
- An AI check of explanations that the keywords did credit, and of explanations in Unit Tests: proposed on 21 Dec, waits for the owner.
