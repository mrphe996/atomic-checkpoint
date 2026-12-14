# Google / Microsoft Log-in Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** "Continue with Google / Microsoft" on log-in and sign-up, with a finish-profile step for first-time accounts.
**Architecture:** Supabase `/auth/v1/authorize?provider=google|azure` redirect; tokens come back in the address and `Backend.oauthReturn()` keeps the session before `Core.boot`; a signed-in account without a learner is sent to the sign-up steps in `oauth` mode, which end with RPC `complete_signup`.
**Tech Stack:** plain JS, Supabase SQL, Playwright.
**Spec:** docs/superpowers/specs/2026-12-14-google-microsoft-login-design.md

## Global Constraints
- No provider secret in code or git. Staging before production.

## Review Focus
- Provider switched off → button explains, no redirect.
- `#error=…` back from the provider → message on the log-in page.
- Second call of `complete_signup` → no second learner.
- A school staff login (org member) never gets a learner from `complete_signup`.
- Existing e-mail account signing in with Google (same address) → its own learner, no finish step.

### Task 1: Database — `supabase/migrations/20261214000500_complete_signup.sql`
- [ ] `complete_signup(p_name text, p_birth_year int, p_grade text, p_stage int, p_school_other text, p_parent_email text) returns jsonb` — security definer, `auth.uid()` required; returns `{exists:true}` when a learner exists; raises `forbidden` for org members, `bad_name` / `bad_birth_year` / `bad_stage` / `bad_parent_email` like the sign-up function; inserts learner + terms/privacy consents. Execute for `authenticated` only.
- [ ] Rolled-back SQL check on staging: creates once, second call `exists`, bad year refused, anon refused.

### Task 2: Web — `web/backend.js`, `web/core.js`, `web/app.js`, `web/styles.css`
- [ ] Backend (live + demo): `oauthProviders() → {google:boolean, azure:boolean}`, `oauthStart(provider)`, `oauthReturn() → {ok}|{error}`, `completeSignup(form)`; `me()` adds `user.name` from the provider.
- [ ] `Core.boot` calls `Backend.oauthReturn` first.
- [ ] Buttons `#oauthGoogle`, `#oauthMicrosoft` on `#signin` and sign-up step 1; signed-in account with no learner (not staff, not school) → `#signup` with `UI.su.oauth = true`: step 1 shows name only; `#suBtn` calls `Backend.completeSignup`.
- [ ] Tests `tests/e2e_oauth.py` (demo): buttons shown; Google first time → finish steps with name filled, no password field → learner created and plan step works; log out and Google again → dashboard directly; Microsoft same; provider off → message, no navigation; `#error_description=` → message on log-in.
- [ ] Run e2e_oauth, e2e_plans, e2e_purchase, e2e_schools, e2e_vietqr; commit; push staging.
