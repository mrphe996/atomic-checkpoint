-- A passed paper of Progress Check or Checkpoint is no finished unit (PAPER-UNIT-01). record_first_pass knew the exam (-final), the old Checkpoint paper (-cp) and the challenge (ch-) by name and took
-- every other name for a Unit Test: "pc-mat7-a-p1" would have sent the parent "… has finished Unit p1", counted as a passed unit of Stage 7 on the leaderboard and among the tests passed of a class.
-- Now a unit is what is called stage<n>-unit<n>. May be run twice; no learner had passed a paper before.
create or replace function public.record_first_pass() returns trigger
language plpgsql security definer set search_path = public as $$
declare v_l public.learners%rowtype; v_title text; v_n int; v_unit boolean := new.unit ~ '^stage\d+-unit\d+$';
        v_stage int := coalesce(substring(new.unit from 'stage(\d+)')::int, 7);
begin
  select * into v_l from public.learners where id = new.learner_id;
  if new.status = 'final' and new.passed then
    if v_unit then
      insert into public.unit_results (learner_id, unit, stage, first_pass_pct, attempt_id)
      values (new.learner_id, new.unit, v_stage, new.pct, new.id)
      on conflict (learner_id, unit) do nothing;
      get diagnostics v_n = row_count;
      select title into v_title from public.stage_units where unit = new.unit;
    elsif new.unit like 'pc-%' then
      select title into v_title from public.pc_papers where id = substr(new.unit, 4);
    end if;
    insert into public.notifications (parent_id, learner_id, kind, title, body)
    values (coalesce(v_l.parent_id, v_l.user_id), v_l.id, 'test_passed',
            case when v_unit then 'You passed Unit ' || ltrim(right(new.unit, 2), '0') || coalesce(': ' || v_title, '') || '!'
                 when new.unit like 'pc-%' then coalesce(v_title, 'Practice paper') || ': marked'
                 when new.unit like '%-cp' then 'Checkpoint practice paper ' || new.form || ' marked'
                 when new.unit like 'ch-%' then 'Maths Challenge paper ' || new.form || ' marked'
                 else 'You passed the end-of-year exam (paper ' || new.form || ')!' end,
            'Score ' || round(new.pct, 1) || '%');
    if v_unit and v_n > 0 and v_l.parent_email is not null then
      insert into public.email_outbox (learner_id, to_email, kind, subject, body)
      values (v_l.id, v_l.parent_email, 'unit_complete',
        v_l.nickname || ' has finished Unit ' || ltrim(right(new.unit, 2), '0') || coalesce(': ' || v_title, '') || ' on Camday',
        'Hello,' || E'\n\n' || v_l.nickname || ' has just finished Unit ' || ltrim(right(new.unit, 2), '0') || coalesce(' (' || v_title || ')', '')
        || ' of Cambridge ' || case when v_stage % 10 <= 6 then 'Primary' else 'Lower Secondary' end
        || case when v_stage >= 20 then ' English (ESL)' when v_stage >= 10 then ' Mathematics' else ' Science' end || ' Stage ' || v_stage % 10
        || ' on Camday, passing the Unit Test with ' || round(new.pct, 1) || '%.'
        || E'\n\n' || 'You are receiving this because ' || v_l.nickname || ' added your email address when signing up. They can remove it at any time in their settings.'
        || E'\n\n' || 'The Camday teaching team');
    end if;
  elsif new.status = 'final' and tg_op = 'UPDATE' and old.status = 'pending' then
    insert into public.notifications (parent_id, learner_id, kind, title, body)
    values (coalesce(v_l.parent_id, v_l.user_id), v_l.id, 'test_marked', 'Your test has been marked', 'Score ' || round(new.pct, 1) || '%');
  end if;
  return new;
end $$;
