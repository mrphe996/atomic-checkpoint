# Plans page in steps, with a choice of payment (design, approved 14 Dec 2026 17:51)

## Intent
The plans page (`#plans`, signed-in learner) is one long scroll: plan, subjects, then the VietQR card far below. The owner wants one screen per step, ending with the payment, and a choice between a Vietnamese bank transfer and a foreign gateway, so families abroad can buy too.

## Approaches
- **Paddle (picked):** checkout code already exists (`Backend.buyCourses`, BILLING=paddle); Paddle is merchant of record and handles foreign tax; higher fee. Needs the owner's Paddle account and keys.
- Stripe / PayPal: lower fee, but new integration and the owner handles foreign tax. Not picked.

## What the learner sees
`① Gói → ② Môn học → ③ Cách thanh toán → ④ Thanh toán`, a step bar on top, "← Quay lại" on every step after the first; only the step area changes, no page reload; the browser Back button goes to the previous step.
1. Plan: two cards, 6 months / 1 year with Camday Bot AI.
2. Subjects: the whole stage (cheaper) or one subject; prices follow the plan.
3. Payment method: Vietnamese bank transfer (VND, VietQR, opens by itself) / International card or PayPal (USD). The international card shows "Sắp mở" and cannot be chosen while Paddle is off, and for the 1-year plan (Paddle sells 6-month prices only).
4. Payment: the existing VietQR card (summary, QR, waiting / not-received panels, welcome). International: the Paddle checkout. Test server: the existing test Pay button.

## Constraints
- Keep the VietQR card, SePay watcher and welcome screen as they are.
- `#checkout-<g>` (single course from a stage page) and the sign-up plan step are not changed.
- No new dependency.

## Left to the builder
Markup, ids, styles; how the step is remembered (UI state + hash).
