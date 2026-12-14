# Camday for schools, centres and tutors — design (14 Dec 2026)

Approved by the owner 14/12 09:14 ("Tiếp tục làm điiii") after the proposal in chat.

## Why
Sell in bulk to education providers: one contract brings 50+ learners instead of one family at a time.
Customers: schools, learning centres, independent teachers. Minimum 50 learner accounts. Reference: iMath (its school area is behind a login; not inspected).

## Goals
- Camday admin opens an organisation (org) with a licence: seats (≥ 50), plan 6 months or 1 year, subjects (Science / Maths / English).
- The org manager runs their own area "My school": classes, teachers, students; creates student logins in bulk (no e-mail needed), prints login slips, resets passwords, moves students between classes, sees free seats.
- Teachers see only their classes: each student's practice progress, Unit Tests passed, last active; class weak units; CSV download.
- Students learn exactly like a paying learner of that stage and subjects; they never see prices or checkout.
- Public "For schools" page with a contact form; requests appear in Admin.

## Non-goals (this version)
- Online payment for orgs (orgs pay by bank transfer / invoice; Camday admin opens or renews the licence by hand). No public per-seat price ("price on request").
- Homework assignment, attendance, messaging, timetables (what iMath-style centre software does).
- Translating the school area (English only, like the rest of the signed-in app).
- Moving students between stages by the 70% rule (the class sets the stage).

## Anti-goals
- An org must never see another org's or a family's data, nor content editing, payments or users of Camday.
- Student logins must not be usable to receive e-mail or reset by e-mail (they have no real inbox).
- Removing a student must not happen by a single click (it deletes their learning records).

## Approaches considered
1. **Give orgs the existing Admin console, filtered.** Little new UI, but Admin queries see everything; filtering every RPC is risky and the console shows content tools. Rejected.
2. **A separate "My school" area + org tables + security-definer RPCs, real enrolment rows for org learners (chosen).** Every existing access rule (courses, Tutor on 1-year, expiry cron) works unchanged because an org learner simply has `enrolments` rows with `method = 'org'`.
3. **Class codes: students sign up themselves and join.** Needs e-mails for children and still needs seat control; worse for primary pupils. Rejected for v1 (the owner picked bulk creation by the school).

## Design
### Data (migration `orgs`)
- `orgs`: id, name, kind (school | centre | teacher), country, contact_email, contact_phone, seats int ≥ 50, term ('6m' | '12m'), subjects text[] ⊆ {sci, maths, eng}, expires_at, status (active | expired), slug (login suffix, a–z0–9, unique), created_at, note.
- `org_members`: org_id, user_id, role (manager | teacher). A user belongs to at most one org.
- `org_classes`: id, org_id, name, stage 1–9, teacher_id (nullable).
- `learners` gets `org_id`, `class_id`, `login` (the username shown to the school).
- `org_requests`: contact-form rows (org name, kind, person, e-mail, phone, seats, message, status).
- RLS on all new tables, no direct grants; everything goes through RPCs that check membership (`org_role()`), or through the edge function with the service key.
- Stage codes: Science = stage, Maths = 10 + stage, English = 20 + stage. A student in a stage-7 class of an org with {sci, maths} gets enrolments 7 and 17, term = org term, expires_at = org expires_at.
- Renewing/extending an org updates all its learners' enrolments (status active, new expires_at). The nightly `expire_plans` job expires them like any plan.

### Logins
- Manager and teachers: real e-mail addresses; created with a generated password shown once (they change it in Settings).
- Students: username `firstname.lastname` (unaccented, numbered if taken) + org slug. Stored as auth e-mail `<user>@<slug>.students.camday.academy`; the student types `an.nguyen@truongabc` on the log-in page and the app expands it. Generated 8-character passwords, shown once and on the printable slips. Password reset only by the manager or the class teacher.

### Server
- Edge function `org` (service key, caller checked): `create_org` (Camday admin: org + manager login), `add_teacher`, `add_students` (≤ 100 per call, seat check, creates auth user + learner + enrolments), `reset_password`, `remove_student` (deletes the auth user; learner rows cascade).
- SQL RPCs: `org_me` (org, my role, classes, seats used), `org_class(id)` (students with progress via `admin_progress_of`-style summary, Unit Tests passed, last active), `org_save_class`, `org_move_student`, `org_request` (anon, length checks), and admin `admin_orgs`, `admin_org_save` (seats, term, subjects, expiry, status — propagates to enrolments), `admin_org_requests`.

### App
- Header link "My school" for org members; their home goes to `#school` (they have no learner profile).
- `#school`: tabs Classes · Students · Teachers (manager only) · Licence. Class page: student table, "Add students" (paste names, one per line), "Print login slips", "Download CSV", reset password, move class, remove (with confirmation naming the student).
- Org students: no Prices / checkout / renew banners; course access from their enrolments.
- Admin console: new tab "Schools" (requests list; create org with manager e-mail; edit licence; usage).
- Public: `#schools` page ("Camday for schools": what the school gets, minimum 50 accounts, contact form); footer link "For schools".
- Demo backend implements the same calls so the e2e tests run offline.

## Constraints
- Staging first; production only with the owner's explicit go-ahead.
- No answer keys in the browser; no secrets in git; validation at every RPC and the edge function.

## Left to the builder
Exact layout and wording of the screens; CSV columns; how weak units are computed (lowest average practice score per unit in the class).
