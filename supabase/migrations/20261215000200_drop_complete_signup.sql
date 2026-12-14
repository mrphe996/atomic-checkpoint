-- Google log-in was removed (15 Dec 2026): complete_signup only finished a sign-up that began with Google, so it goes too.
drop function if exists public.complete_signup(text, int, text, int, text, text);
