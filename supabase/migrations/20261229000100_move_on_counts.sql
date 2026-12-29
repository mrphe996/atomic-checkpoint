-- What opens the next Stage (owner, 29 Dec 2026): 70 % of the practice that counts and 70 % of the Unit Tests; the page, the payment servers and the test checkout ask the same question (MOVE-ON-02).
-- May be run twice.

-- 1. English 6-9 have nine units. This list (letters to parents, weekly report, certificate, 70 % of the Unit Tests) still had the six units of before, with their old names.
insert into public.stage_units (stage, unit, title, free_sections) values
 (26, 'stage26-unit01', 'My World', array['1.1']),
 (26, 'stage26-unit02', 'Sport', array['2.1']),
 (26, 'stage26-unit03', 'Nature', array['3.1']),
 (26, 'stage26-unit04', 'Technology', array['4.1']),
 (26, 'stage26-unit05', 'Money', array['5.1']),
 (26, 'stage26-unit06', 'Jobs', array['6.1']),
 (26, 'stage26-unit07', 'Nature''s Power', array['7.1']),
 (26, 'stage26-unit08', 'Entertainment', array['8.1']),
 (26, 'stage26-unit09', 'Art and Creativity', array['9.1']),
 (27, 'stage27-unit01', 'Making connections', array['1.1']),
 (27, 'stage27-unit02', 'Time to celebrate', array['2.1']),
 (27, 'stage27-unit03', 'What we wear, what we waste', array['3.1']),
 (27, 'stage27-unit04', 'From A to B', array['4.1']),
 (27, 'stage27-unit05', 'The great outdoors', array['5.1']),
 (27, 'stage27-unit06', 'Sports and games', array['6.1']),
 (27, 'stage27-unit07', 'Success', array['7.1']),
 (27, 'stage27-unit08', 'In the news', array['8.1']),
 (27, 'stage27-unit09', 'The digital world', array['9.1']),
 (28, 'stage28-unit01', 'Languages of the world', array['1.1']),
 (28, 'stage28-unit02', 'Design and architecture', array['2.1']),
 (28, 'stage28-unit03', 'Living together', array['3.1']),
 (28, 'stage28-unit04', 'Advertising', array['4.1']),
 (28, 'stage28-unit05', 'Natural resources', array['5.1']),
 (28, 'stage28-unit06', 'Natural wonders', array['6.1']),
 (28, 'stage28-unit07', 'Figures from the past', array['7.1']),
 (28, 'stage28-unit08', 'Storytelling', array['8.1']),
 (28, 'stage28-unit09', 'Music', array['9.1']),
 (29, 'stage29-unit01', 'Views and voices', array['1.1']),
 (29, 'stage29-unit02', 'Well-being', array['2.1']),
 (29, 'stage29-unit03', 'Tourism', array['3.1']),
 (29, 'stage29-unit04', 'Science', array['4.1']),
 (29, 'stage29-unit05', 'Technology', array['5.1']),
 (29, 'stage29-unit06', 'Rules and laws', array['6.1']),
 (29, 'stage29-unit07', 'Competition', array['7.1']),
 (29, 'stage29-unit08', 'The environment', array['8.1']),
 (29, 'stage29-unit09', 'Achievements and ambitions', array['9.1'])
on conflict (stage, unit) do update set title = excluded.title;

-- 2. % of the Unit Tests passed in the open courses of a level; a course that has ended is not counted, as on the page (Core.levelProgress)
create or replace function public.level_tests_pct(p_learner uuid, p_level int) returns numeric
language sql stable security definer set search_path = public as $$
  with keys as (select stage from public.enrolments where learner_id = p_learner and status = 'active' and stage % 10 = p_level),
       need as (select count(*) n from public.stage_units u join keys k on k.stage = u.stage),
       have as (select count(*) n from public.unit_results r join public.stage_units u on u.unit = r.unit join keys k on k.stage = u.stage where r.learner_id = p_learner)
  select case when (select n from need) = 0 then 0 else round(100.0 * (select n from have) / (select n from need), 1) end
$$;
revoke all on function public.level_tests_pct(uuid, int) from public, anon, authenticated;

-- 3. May the learner buy a course of this level? As Core.canBuy on the page: nothing bought yet, the learner's own Stage, staff, or 70 % of the Unit Tests.
-- The practice half of the rule stays with the page: that record is written by the learner's own browser, so a check of it here would protect nothing.
create or replace function public.may_open_level(p_learner uuid, p_level int) returns boolean
language sql stable security definer set search_path = public as $$
  select not exists (select 1 from public.enrolments e where e.learner_id = l.id and e.status = 'active') or p_level = coalesce(l.stage, 7)
      or exists (select 1 from public.testers t where t.learner_id = l.id) or public.level_tests_pct(l.id, coalesce(l.stage, 7)) >= 70
  from public.learners l where l.id = p_learner
$$;
revoke all on function public.may_open_level(uuid, int) from public, anon, authenticated;
grant execute on function public.may_open_level(uuid, int) to service_role;

-- 4. the test checkout asks it too (it counted ended courses, and had its own copy of the rule)
create or replace function public.enrol_stage(p_learner uuid, p_stage int, p_amount text default null) returns text
language plpgsql security definer set search_path = public as $$
declare v_level int := p_stage % 10;
begin
  if not public.owns_learner(p_learner) then raise exception 'not your learner' using errcode = '42501'; end if;
  if p_stage not in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29) then raise exception 'bad stage' using errcode = '22023'; end if;
  if coalesce((select value from private.app_secrets where name = 'mock_payments'), 'off') <> 'on' then
    raise exception 'payments are not open yet' using errcode = 'P0001';
  end if;
  if not public.may_open_level(p_learner, v_level) then
    raise exception 'stage locked: finish 70%% of Stage % first', (select coalesce(stage, 7) from public.learners where id = p_learner) using errcode = 'P0001';
  end if;
  update public.learners set stage = v_level where id = p_learner and stage is distinct from v_level;
  insert into public.enrolments (learner_id, stage, method, amount) values (p_learner, p_stage, 'test', p_amount)
  on conflict (learner_id, stage) do update set status = 'active';
  insert into public.notifications (parent_id, learner_id, kind, title, body)
  select coalesce(l.parent_id, l.user_id), l.id, 'billing',
         'You are enrolled in Stage ' || v_level || case when p_stage >= 20 then ' English (ESL)' when p_stage >= 10 then ' Mathematics' else ' Science' end,
         'Test checkout – no money was taken.'
  from public.learners l where l.id = p_learner;
  return 'ok';
end $$;
revoke all on function public.enrol_stage(uuid, int, text) from public, anon;
grant execute on function public.enrol_stage(uuid, int, text) to authenticated;

-- 5. the admin page: `counted` = done questions that count (PracticeLevels.counts in shared/practice-levels.js: in English without Reading, Extra and the grammar game); `done` stays every question
create or replace function public.admin_progress_of(p_learner uuid) returns jsonb
language sql stable security definer set search_path = public as $$
  select coalesce(jsonb_agg(jsonb_build_object(
    'unit', g.unit, 'updated_at', g.updated_at,
    'items', (select count(*) from jsonb_object_keys(coalesce(g.state -> 'items', '{}'::jsonb))),
    'done', i.done, 'counted', i.counted,
    'videos', (select count(*) from jsonb_each(case when jsonb_typeof(g.state -> 'video') = 'object' then g.state -> 'video' else '{}'::jsonb end) v where v.value ->> 'completed' = 'true'),
    'placement', case when g.unit = 'placement' then g.state end
  ) order by g.unit), '[]') from public.progress g,
    lateral (select count(*) as done, count(*) filter (where x.key !~ '^e\d+u\d+s\d+[egm]\d+$') as counted
             from jsonb_each(case when jsonb_typeof(g.state -> 'items') = 'object' then g.state -> 'items' else '{}'::jsonb end) x where x.value ->> 'done' = 'true') i
  where g.learner_id = p_learner
$$;
revoke all on function public.admin_progress_of(uuid) from public, anon, authenticated;

-- 6. the letter to a parent when a unit is finished called English 9 "Mathematics Stage 19" and the site by its old name
create or replace function public.record_first_pass() returns trigger
language plpgsql security definer set search_path = public as $$
declare v_l public.learners%rowtype; v_title text; v_n int; v_final boolean := new.unit like '%-final' or new.unit like '%-cp' or new.unit like 'ch-%';
        v_stage int := coalesce(substring(new.unit from 'stage(\d+)')::int, 7);
begin
  select * into v_l from public.learners where id = new.learner_id;
  if new.status = 'final' and new.passed then
    if not v_final then
      insert into public.unit_results (learner_id, unit, stage, first_pass_pct, attempt_id)
      values (new.learner_id, new.unit, v_stage, new.pct, new.id)
      on conflict (learner_id, unit) do nothing;
      get diagnostics v_n = row_count;
      select title into v_title from public.stage_units where unit = new.unit;
    end if;
    insert into public.notifications (parent_id, learner_id, kind, title, body)
    values (coalesce(v_l.parent_id, v_l.user_id), v_l.id, 'test_passed',
            case when new.unit like '%-cp' then 'Checkpoint practice paper ' || new.form || ' marked'
                 when new.unit like 'ch-%' then 'Maths Challenge paper ' || new.form || ' marked'
                 when v_final then 'You passed the end-of-year exam (paper ' || new.form || ')!'
                 else 'You passed Unit ' || ltrim(right(new.unit, 2), '0') || coalesce(': ' || v_title, '') || '!' end,
            'Score ' || round(new.pct, 1) || '%');
    if not v_final and v_n > 0 and v_l.parent_email is not null then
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
