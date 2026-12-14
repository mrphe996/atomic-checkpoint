# One device at a time for learner accounts (design, approved 14 Dec 2026 20:45)

## Intent
A learner account is used on one device at a time, so a paid account is not shared and a Unit Test is not done by someone else.

## Approaches
- **Newest log-in wins (picked):** the new device keeps going; the old one is signed out with a message. Nobody gets locked out by a forgotten school computer.
- Block the new device while the old one is active: stricter, but locks learners out. Not picked.
- Supabase's own single-session setting alone: the old device keeps working up to an hour. Not picked.

## What happens
- After a fresh log-in (password, Google, sign-up, school login) the app calls `claim_device()`: every other auth session of that account is deleted (learner accounts only; admin, marker and school staff are left alone).
- The old device notices within ~20 s (check `device_ok()` every 20 s, when the tab comes back, before a Unit Test starts or is sent) and shows: "Your account was just signed in on another device. Each account can be used on one device at a time." with "Log in again on this device"; it is signed out.
- The server refuses the old device on its own: its session no longer exists, so the auth server rejects its token for Unit Tests (edge `api` checks the user with `/auth/v1/user`) and its refresh fails.
- Answers already saved stay saved.

## Left out
- Admin "last device" column (not built in this round).
- shortcut: direct database writes with the old token are not blocked until it expires (≤1 h); the 20 s check signs the device out long before.
