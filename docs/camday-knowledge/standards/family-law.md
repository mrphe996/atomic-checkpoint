# Family accounts, permissions, orders, policies

Read before touching sign-up, Settings, payments, AI calls, letters or the policy pages. Rules of 24 Dec 2026, on production since 27 Dec 2026. The texts are in force as version 2027-01-01 by the owner's word of 1 Jan 2027, 08:36 (for accounts opened before that day from 20 Jan 2027: the Terms promise 15 days); no lawyer has read them yet.

## The rules
- The account is the learner's: full name (printed on the certificate; the first name is the nickname), year of birth, school year. Camday is for 4 to 18, by the age reached this year; the Stages that can be chosen follow the age, one below and one above the usual one (`shared/signup-core.js`, the same file for page and server; owner, 1 Jan 2027).
- Under 16 nothing is made without a parent: their name and address, checked by a six-digit code. A parent may fill in the sign-up, or the child alone (`who: 'child'`): then the letter with the code asks the parent, and giving the code to the child is the yes. That yes covers the account only; every option stays off until the parent switches it on in Settings. From 7 the child says yes too: at the end of a sign-up of their own, or on the first visit; until then nothing they do is saved (`consent_status = 'pending'`, left out by `owns_learner`).
- One address, several children: each has an account. The first logs in with the address, every further one with a login name (`<name>@home.camday.academy` in auth.users, no mailbox; the parent's address in `app_metadata.contact`, which only the server writes). Letters to a login name go to the parent (`email_outbox_facts`), a forgotten password asks for which child, `family_of` lists the accounts of an address and is for the server only. From 16 the learner registers and decides alone. Only the year of birth is asked, so the year someone turns 16 needs the extra question.
- Every purpose is asked for on its own, nothing is ticked in advance, refusing costs no learning: `ai_text`, `ai_photo`, `voice`, `weekly_report`, `leaderboard`. The last row of `public.consents` decides (`public.may`). Off works at once for either of them; on needs the parent's code.
- A new flow that sends a learner's words, picture or voice to another company: gate it with `may(...)` on the server, take names out with `api/_lib/hide.js`, add the receiver to the privacy page, and give it its own purpose if the use is new.
- A visitor may speak without an account (the speaking card of the home page, `web/say.js`): the card names who may receive the sound, says that under 16 a parent is asked first, and offers typing instead. The yes counts until the page is closed or loaded again and is written down nowhere (`CamMic` in `web/family.js`), so the cookie page stays true. In an account only `voice` decides.
- The daily letter to the parent belongs to `weekly_report`, but only for a yes given to the words that name it (since the release after 29 Dec 2026, `learners.report_daily`); who said yes before is not written to every day. Each daily letter has a link that stops only these.
- Before paying the family sees every line of the order and ticks one box; the server refuses another sum than the one on screen. The order (`bank_txns.detail`) and the terms version make the contract page, which stays readable and can be downloaded.
- A policy text is a file per version, `web/legal/<date>.<vi|en>.json`. Vietnamese is binding. A published version is never edited: add a new file (with `changes`: heading and new text of each point) and put its date into `legalNext` in `tools/write-config.mjs`. The Terms page then announces it with what is new, and from that day (Vietnam) it counts by itself. The Terms promise the families a letter 15 days before: on production `legalNext` stays empty until that letter is out; afterwards move the date into `legalVersion` (tests/legal.test.mjs).

## Where it is
| Piece | File |
|---|---|
| Rules in the database | `supabase/migrations/20261224000200_family.sql` (tests: `sh tests/sql/family.sh`, `sh tests/sql/restore.sh`) |
| Sign-up, codes, parent's yes later | `api/signup.js` → function `signup` (`node tests/test_signup.mjs`); ages and login names: `shared/signup-core.js`, `supabase/migrations/20270101000100_family_logins.sql` |
| Screens | `web/family.js`, the sign-up steps and Settings in `web/app.js` (`python3 tests/e2e_family.py`, also with `PHONE=1`) |
| Letters to families: words and look, who gets one and with which facts, the day of a learner | `shared/mail-core.js`, `supabase/migrations/20261229000400_letters.sql`, `supabase/functions/mailer/day.js` (`node tests/mail-core.test.mjs`, `sh tests/sql/letters.sh`, `node tests/test_mailer.mjs`) |
| Steps shared by browser tests | `tests/family_help.py` (the preview's code is 123456) |

## How long things are kept
Codes 2 days · a profile waiting for the child 7 days · letters, AI log, page errors, unpaid orders 90 days (`tidy_family`, every night) · paid orders and the log of permissions 3 years after closing (`closed_accounts`) · everything else until the account is deleted.

## On production since 27 Dec 2026
Database, functions and pages as on staging; `COMPANY_REP` is in `tools/write-config.mjs`. Accounts made before that day only see a reminder to let a parent confirm (`FAMILY_BY` is empty).
Still open, all with the owner:
1. A lawyer reads the texts; changes go into a new version file, and the families hear of them 15 days before. Version 2027-01-20 was announced on 30 Dec 2026 (letters to 5 accounts) with three changes: the sentence about the 70 %, Units 1 and 3 free to try, the daily letter to the parent. Version 2027-01-01 holds these three and the three of the new sign-up (who fills it in, what is stored, several children), and took its place before its day. The accounts opened before 1 Jan have not been told of the last three yet: that letter waits for the owner's yes and has to go out by 5 Jan. Version 2027-01-03 (on staging since 2 Jan, waits for the release with the move to Cloudflare) changes only who receives data: Cloudflare takes the place of Vercel and Anthropic, Google is named for the mailbox.
2. Someone reads the mailboxes support@, billing@, legal@, privacy@ (the pages promise answers within 1 to 7 working days).
3. Supabase → Authentication: "Allow new users to sign up" off (our function creates the accounts).
4. `FAMILY_BY`: the day from which an account of a child without a parent waits for one.

## When something goes wrong
- Restoring an older copy: first save the ids in `closed_accounts` (or the letters "closed <id>" in privacy@), restore, run `tools/after_restore.sql`, only then open the site.
- A leak or loss that can hurt someone: stop it (switch the function or key off), write down what, when, whose data; within 72 hours tell the authority for personal data and the families; then the cause, a fix, a test.
