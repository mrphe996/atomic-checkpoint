# Plans Page in Steps Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `#plans` becomes a 4-step flow (plan → subjects → payment method → payment) with a Vietnamese bank / international card choice.

**Architecture:** `viewPlans()` in `web/app.js` draws one step at a time from `UI.wiz = { step, keys, pay }`; steps are kept in `location.hash` as `plans/<n>` so Back works. Step 4 reuses `vietqrCard(keys)` and the existing test/Paddle `Core.buy`.

**Tech Stack:** plain JS (`el()` helper), CSS in `web/styles.css` → `node tools/build-theme.mjs`, Playwright tests.

**Spec:** docs/superpowers/specs/2026-12-14-plans-steps-design.md

## Global Constraints
- VietQR card, SePay watcher and welcome screen unchanged.
- `#checkout-<g>` and the sign-up plan step unchanged.
- International option disabled ("Sắp mở") unless `billing === 'paddle'` and term is `6m`.

## Review Focus
- Refresh on `#plans/4` with no subjects chosen → back to step 2, not a blank page.
- Back from step 4 keeps the plan and subjects chosen.
- Learner with every subject already bought → "You have every subject" card, no steps.
- School student → `#orgManaged` as before.
- 1-year plan → international card disabled with the reason.

---

### Task 1: Steps on the plans page

**Files:**
- Modify: `web/app.js` (`viewPlans`, router hash `plans/<n>`), `web/styles.css`
- Test: `tests/e2e_vietqr.py` (bank flow), `tests/e2e_plans.py`, `tests/e2e_purchase.py`, `tests/e2e.py` (test-server buying through the steps)

**Interfaces:**
- Produces: ids `#planSteps` (step bar, `li.on` = current), `#wizBack`, `#wizNext`, `.wizterm[data-term]`, `.wizsub[data-pick="<keys space-joined>"]`, `.wizpay[data-pay="vn"|"intl"]` (`.off` when disabled), step 4 = `#vietqr` (bank) or `#wizPay` (test / Paddle button).

- [ ] **Step 1: Tests** — V21 in e2e_vietqr: `#plans` shows `#planSteps` with step 1 on; choose 12m → Next → choose `[data-pick="27"]`… (stage-7 learner) → Next → `.wizpay[data-pay="intl"].off` exists and `[data-pay="vn"]` → Next → `#vietqr` with `#vqrTotal == '1.925.000đ'`; `#wizBack` returns to step 3 with vn still on. Test-server tests buy with helper `buy_steps(pg, '7')`: step 1 Next, pick 7, Next, pick vn/test, Next, click `#wizPay` → `#home`.
- [ ] **Step 2: Run, see them fail.**
- [ ] **Step 3: Implement** the steps as in Interfaces; reuse `termPicker`-like cards, `planPrice`, `vietqrCard`, `Core.buy`.
- [ ] **Step 4: Run** e2e_vietqr, e2e_plans, e2e_purchase, e2e, e2e_schools: all pass.
- [ ] **Step 5: Commit** and push to staging.
