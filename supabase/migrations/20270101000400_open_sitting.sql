-- Starts a Unit Test or goes on with one. The clock and the questions begin in one step: who comes second, from another device or page, gets those of the first, and no clock runs without questions (AB-SNAPSHOT-RACE-01).
-- p_run: how long a sitting runs, after that the next start is a new one. p_paper null: only look, nothing starts. Both functions are called by the server only (api/submit-test.js).
-- p_n: how many papers of this unit had been handed in when the server said yes. When another one has come in since, nothing starts and the server asks again: of a late hand-in and a new start one wins, never both (AB-RENEW-HANDIN-01).
create or replace function public.open_sitting(p_learner uuid, p_unit text, p_form text, p_run interval, p_paper jsonb, p_n int) returns jsonb language plpgsql set search_path = public as $$
begin
  if p_paper is not null then
    perform pg_advisory_xact_lock(hashtextextended(p_learner || ' ' || p_unit, 0));
    if (select count(*) from public.attempts a where a.learner_id = p_learner and a.unit = p_unit) <> p_n then return '{"moved": true}'; end if;
    insert into public.test_starts as s (learner_id, unit, form) values (p_learner, p_unit, p_form)
      on conflict (learner_id, unit, form) do update set started_at = now() where s.started_at + p_run < now();
    if found then
      insert into public.test_papers (learner_id, unit, form, paper) values (p_learner, p_unit, p_form, p_paper) on conflict (learner_id, unit, form) do update set paper = excluded.paper;
    end if;
  end if;
  return (select jsonb_build_object('at', s.started_at, 'paper', p.paper) from public.test_starts s left join public.test_papers p on p.learner_id = s.learner_id and p.unit = s.unit and p.form = s.form
    where s.learner_id = p_learner and s.unit = p_unit and s.form = p_form and s.started_at + p_run >= now());
end $$;
-- The questions of a paper whose written answer waits for a teacher, with the mark scheme: for the server only (api/marking.js), gone once it is marked (AB-MARKER-REV-01).
create table if not exists public.attempt_papers (attempt_id uuid primary key references public.attempts (id) on delete cascade, paper jsonb not null);
alter table public.attempt_papers enable row level security;
revoke all on public.attempt_papers from public, anon, authenticated;
grant all on public.attempt_papers to service_role;
-- The hand-in: the clock that began at p_at goes and the marked paper comes, in one step. Null, and nothing is saved, when that clock is gone: handed in meanwhile, or opened anew on another device.
create or replace function public.close_sitting(p_at timestamptz, p_row jsonb) returns jsonb language plpgsql set search_path = public as $$
declare r public.attempts := jsonb_populate_record(null::public.attempts, p_row); saved public.attempts; asked jsonb;
begin
  perform pg_advisory_xact_lock(hashtextextended(r.learner_id || ' ' || r.unit, 0));
  select paper into asked from public.test_papers t where t.learner_id = r.learner_id and t.unit = r.unit and t.form = r.form;
  delete from public.test_starts s where s.learner_id = r.learner_id and s.unit = r.unit and s.form = r.form and s.started_at = p_at;
  if not found then return null; end if;
  insert into public.attempts (learner_id, unit, n, form, client_key, answers, per, auto, score, pct, status, passed, by_obj, weak, remed, finalised_at, started_at, duration_s, overtime, leaves, auto_submitted)
    values (r.learner_id, r.unit, r.n, r.form, r.client_key, r.answers, r.per, r.auto, r.score, r.pct, r.status, r.passed, r.by_obj, r.weak, r.remed, r.finalised_at, r.started_at, r.duration_s, r.overtime, r.leaves, r.auto_submitted) returning * into saved;
  if r.status = 'pending' and asked is not null then insert into public.attempt_papers values (saved.id, asked); end if;
  return to_jsonb(saved);
end $$;
revoke all on function public.open_sitting(uuid, text, text, interval, jsonb, int), public.close_sitting(timestamptz, jsonb) from public, anon, authenticated;
grant execute on function public.open_sitting(uuid, text, text, interval, jsonb, int), public.close_sitting(timestamptz, jsonb) to service_role;
