-- The questions a learner was given at the start of a Unit Test, with their keys: a change of the questions meanwhile does not take marks (AB-LIVE-SITTING-02).
-- Written and read by the server only (api/start-test.js, api/submit-test.js); gone with the clock of the sitting.
create table if not exists public.test_papers (
  learner_id uuid not null,
  unit text not null,
  form text not null,
  paper jsonb not null,
  primary key (learner_id, unit, form),
  foreign key (learner_id, unit, form) references public.test_starts (learner_id, unit, form) on delete cascade
);
alter table public.test_papers enable row level security;
revoke all on public.test_papers from public, anon, authenticated;
grant all on public.test_papers to service_role;
