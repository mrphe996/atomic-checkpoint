# Log in / sign up with Google or Microsoft (design, approved 14 Dec 2026 18:15)

## Intent
Families and learners enter Camday without making a new password: "Continue with Google" / "Continue with Microsoft" on the log-in and sign-up screens.

## Approaches
- **Supabase's own Google and Azure providers (picked):** the auth server already used; redirect flow; no new dependency. The owner registers an app with Google Cloud and with Microsoft Azure and pastes the client id and secret into Supabase.
- A separate auth library or our own OAuth code: more code, a second session system. Not picked.

## What people see
- Log-in and sign-up cards: two big buttons with the Google and Microsoft logos, then "or use e-mail", then the form as before.
- A provider that is not switched on in Supabase: the button says it is not open yet (checked with `/auth/v1/settings`), no broken redirect.
- Back from Google/Microsoft: an account that already has a learner profile goes to the dashboard. One without (first time) gets the sign-up steps without e-mail/password: name filled in from the provider, school year, birth year, stage, plan and the terms box. Saving creates the learner (RPC `complete_signup`, signed-in user only, the same checks as the sign-up function).
- The welcome e-mail goes out as for any new account. School students keep their `login@school` log-in.

## Constraints
- No secrets in the browser or git; provider ids and secrets are entered by the owner in Supabase.
- Staging first, then production.

## Left to the builder
Markup and ids; parsing the tokens the auth server returns in the address; demo-mode stand-in for the provider so the flow can be tested.
