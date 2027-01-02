# Camday Checkpoint – Science Stage 7

Self-study course for Cambridge Lower Secondary Science (Stage 7), sold to families in the UK and South-East Asia.

* **Website** – static HTML/JS in `web/` (no framework, no build step), hosted on **Cloudflare** (`wrangler.jsonc`, `cloudflare/worker.js`; until 2 Jan 2027 on Vercel).
* **Database, sign-in, marking** – **Supabase**: Postgres with row-level security (`supabase/migrations`) and two Edge Functions:
  `api` (Unit Test marking, marker queue, data export/delete) and `signup` (test-phase sign-up without email).
* **Answer keys never reach the browser and are never in git** (`.gitignore`): they live in `content/private/` on the author's machine
  and inside the deployed `api` function only.

```
web/                  the site: app.js (screens), core.js (learning rules), backend.js (demo | live), content/ (public, keys stripped)
shared/               marking + test rules used by the browser AND the server
supabase/migrations/  schema, RLS, grants, student accounts, schools, email outbox supabase/functions/  Edge Functions
api/                  the same server handlers as plain Node modules (tests)
content/authoring/    Python sources of every question (test papers are in content/private/, not in git)
tests/                api.test.mjs, sql/, e2e.py, e2e_beta.py               tools/  build + dev scripts
```

## Two environments

| | **Test** (us and pilot families) | **Production** (paying clients) |
| --- | --- | --- |
| Git branch | `staging` | `main` |
| Website | Worker `camday-staging`, built from `staging` | Worker `camday` (camday.academy), built from `main` |
| Supabase project | `mrphe996's Project` – ref `condufamthngjudcdtgs` (Seoul) | `atomic-production` – ref `camrubtiydncxqyjmkja` (Singapore) |
| `ATOMIC_ENV` | `test` – orange “TEST environment” bar, data may be reset | `production` |
| Payments | `BILLING=off` (everything free) | `off` during the pilot → `on` at launch |
| Sign-up | `DIRECT_SIGNUP=on` (no email needed) | `on` until a mail sender is set up, then `off` |

Flow: work on `staging` → check the Test website → merge `staging` into `main` → Production updates.
Database changes: apply the new file in `supabase/migrations` to **Test first**, then Production.

### Settings of both sites (public values only, in `tools/host.mjs`)

| Variable | Test | Production |
| --- | --- | --- |
| `ATOMIC_MODE` | `live` | `live` |
| `ATOMIC_ENV` | `test` | `production` |
| `SUPABASE_URL` | `https://condufamthngjudcdtgs.supabase.co` | `https://camrubtiydncxqyjmkja.supabase.co` |
| `SUPABASE_ANON_KEY` | test publishable key | production publishable key |
| `API_BASE` | `https://condufamthngjudcdtgs.supabase.co/functions/v1/api` | `https://camrubtiydncxqyjmkja.supabase.co/functions/v1/api` |
| `SIGNUP_URL` | `https://condufamthngjudcdtgs.supabase.co/functions/v1/signup` | `https://camrubtiydncxqyjmkja.supabase.co/functions/v1/signup` |
| `DIRECT_SIGNUP` / `BILLING` | `on` / `off` | `on` / `off` |
| `LOCKED_STAGES` | not set = `19` (Mathematics Stage 9 locked for learners; admins can still open it) · `none` opens every stage | same |

The Supabase service key is only used inside the Edge Functions, where Supabase provides it automatically.

## Run locally (demo mode – no accounts needed)

```
npm run dev          # http://localhost:8765 – accounts, marking and payments simulated in the browser
```

## Content and functions (author's machine – needs content/private/)

```
npm run build:content    # Python sources → web/content (public) + server/private (keys)
npm run build:edge       # supabase/functions/{_shared,api,signup}
supabase functions deploy api --no-verify-jwt --project-ref <ref>
supabase functions deploy signup --no-verify-jwt --project-ref <ref>
```
(Or `EDGE_LIB=https://cdn.jsdelivr.net/gh/mrphe996/atomic-checkpoint@<commit>/supabase/functions/_shared npm run build:edge`
and upload only `api/index.ts`, `api/units.js`, `api/data/*` – this is how the current functions were deployed, from commit `6cf5ba3`.)
After each deploy, `GET /functions/v1/api/health` returns the answer-key checksum and a self-marking check.

## Tests

```
npm run test:api     # server handlers (Node)          npm run test:edge   # the same tests on the Edge build
npm run test:sql     # schema + RLS on local Postgres  npm run test:e2e    # 61 browser checks (demo build)
npm run test:all     # every script and page test once, two browsers at a time, one summary; what cannot run here, and why, stands in tests/run_all.sh
```

## Before selling

1. Lawyer review of `#privacy`, `#terms`, `#cookies` (marked “Draft”).
2. Supabase Pro (no pausing, daily backups).
3. Mail sender (e.g. Resend) + Supabase custom SMTP, then `DIRECT_SIGNUP=off`.
4. Dodo Payments live mode approved, live products and keys (below), then `BILLING=on`.
5. Make this GitHub repository **private** – it holds all course questions. (Edge deploys then use the Supabase CLI.)

## Prices – bought once (26/11/2026)

No subscription. One-time prices, two ways to pay: Vietnamese bank transfer through payOS (by Casso; `supabase/functions/payos`, Vercel env `PAYOS=on`)
and international card through Dodo Payments (merchant of record, adds VAT/GST where it applies; `supabase/functions/dodo`, Vercel env `CARD_PAY=dodo`).
With `PAYOS` off the bank transfer is the older VietQR card (`VIETQR_*`, `supabase/functions/sepay`); with `PAYOS=on` that account is not published at all.

| Plan | 6 months | 1 year |
| --- | --- | --- |
| One subject of a stage | US$49 | US$69 |
| Two subjects of a stage | US$95 | US$133 |
| Whole stage (every subject) | US$119 | US$167 |

* **Free plan:** Unit 3 of the learner's own stage – every lesson video and the 8 Core questions of each section. No Practice / * Advanced, no Unit Test.
* **One year without study:** bought courses expire (`enrolments.status = 'expired'`) and must be bought again. Study = saving progress or sitting a test
  (`learners.last_active_at`, triggers on `progress` / `attempts`). Checked when a learner is opened (`check_access`), by the API before a Unit Test,
  and daily by pg_cron (`expire-idle-learners`). Admin grants and testers never expire.
* **payOS checkout:** `/functions/v1/payos/checkout` (same checks) writes the order to `bank_txns` (`payos:<order>`, `ordered`) and sends the family to payOS's
  page → webhook `/functions/v1/payos/webhook` (checksum signature), or `/payos/check` when the family is back first → `bank_auto_confirm`, once per order
  (`sepay:payos:<order>`). Edge secrets `PAYOS_CLIENT_ID`, `PAYOS_API_KEY`, `PAYOS_CHECKSUM_KEY` come from the payment channel on my.payos.vn; save them first, then
  the channel's webhook address (one address per channel). Prices are in two places and must match: `VND_COURSE`, `VND_BUNDLE`, `VAT_PCT`, `PLAN_YEAR_OFF` in
  Vercel (what the app shows) and in the edge secrets (what is charged). payOS has no test mode: on staging set the edge secret `VND_COURSE=2000` and pay 2.200đ.
* **Card checkout:** `/functions/v1/dodo/checkout` (owner and already-enrolled checks) → Dodo hosted checkout with `metadata { learner_id, stages, term }`
  → webhook `/functions/v1/dodo/webhook` (`payment.succeeded`, read back from Dodo) → `card_grant`. The product decides how many courses open; a
  mismatch is stored in `bank_txns` as `needs_review` and nothing opens.
* **To go live:** Dodo verification approved → create the 6 live products and a live webhook for `payment.succeeded` → Edge secrets
  `DODO_API_KEY` (live), `DODO_WEBHOOK_SECRET`, `DODO_ENV=live`, `DODO_PRODUCTS={"6m":[…3 ids],"12m":[…3 ids]}` and Vercel env `CARD_PAY=dodo`.

## Rules worth knowing

* Unit Test: 30 marks, pass strictly above 70 %. Papers A/B alternate; review questions before a retake. Written answers are marked by staff.
* Ranking score = mean of first-pass % across passed units, fixed by a database trigger. Leaderboard shows only opted-in learners.
* Accounts are **student only** (no parent area). Sign-up has 3 steps: name/email/password → year of birth + school year →
  country → school (from the `schools` table, or typed) + optional parent email. Visitors can try topic 3.1 as a **guest**
  (progress in localStorage, moved into the account at sign-up).
* On a learner's first pass of a unit, `record_first_pass()` queues one row in `email_outbox` for the parent email (if given).
  **Nothing is sent yet** – a mailer function + email provider (e.g. Resend with a verified domain) is still to do.
* Motivation is kept simple: a learning streak (consecutive days with any activity). No points shop.
* **Before selling:** add the parental-consent step each market requires for under-age learners (SG <13, VN <16, MY/ID/PH <18,
  TH minors) and have the privacy notice reviewed; make the GitHub repo private.
