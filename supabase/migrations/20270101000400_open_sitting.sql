-- Starts a Unit Test or goes on with one. The clock and the questions begin in one step: who comes second, from another device or page, gets those of the first, and no clock runs without questions (AB-SNAPSHOT-RACE-01).
-- p_run: how long a sitting runs, after that the next start is a new one. p_paper null: only look, nothing starts. Called by the server only (api/submit-test.js).
create or replace function public.open_sitting(p_learner uuid, p_unit text, p_form text, p_run interval, p_paper jsonb) returns jsonb language plpgsql set search_path = public as $$
begin
  if p_paper is not null then
    insert into public.test_starts as s (learner_id, unit, form) values (p_learner, p_unit, p_form)
      on conflict (learner_id, unit, form) do update set started_at = now() where s.started_at + p_run < now();
    if found then
      insert into public.test_papers (learner_id, unit, form, paper) values (p_learner, p_unit, p_form, p_paper) on conflict (learner_id, unit, form) do update set paper = excluded.paper;
    end if;
  end if;
  return (select jsonb_build_object('at', s.started_at, 'paper', p.paper) from public.test_starts s left join public.test_papers p on p.learner_id = s.learner_id and p.unit = s.unit and p.form = s.form
    where s.learner_id = p_learner and s.unit = p_unit and s.form = p_form and s.started_at + p_run >= now());
end $$;
revoke all on function public.open_sitting(uuid, text, text, interval, jsonb) from public, anon, authenticated;
grant execute on function public.open_sitting(uuid, text, text, interval, jsonb) to service_role;
