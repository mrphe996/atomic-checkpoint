-- Weekly parent report: also lists the homework a school set for the learner's class (set recently or due soon) and whether it is done.
create or replace function public.weekly_report_data(p_learner uuid, p_save boolean default false) returns jsonb
language plpgsql security definer set search_path = public as $$
declare
  l public.learners%rowtype; v_week date := (now() at time zone 'Asia/Ho_Chi_Minh')::date;
  v_tot jsonb; v_prev public.weekly_snapshots%rowtype; v_mins int; v_out jsonb;
begin
  select * into l from public.learners where id = p_learner; if not found then return null; end if;
  select jsonb_build_object(
      'time', coalesce(sum(coalesce((g.state ->> 'time')::numeric, 0)), 0),
      'lessons', coalesce(sum((select count(*) from jsonb_each(case when jsonb_typeof(g.state -> 'video') = 'object' then g.state -> 'video' else '{}'::jsonb end) v where v.value ->> 'completed' = 'true')), 0),
      'questions', coalesce(sum((select count(*) from jsonb_each(case when jsonb_typeof(g.state -> 'items') = 'object' then g.state -> 'items' else '{}'::jsonb end) i where i.value ->> 'done' = 'true')), 0))
    into v_tot from public.progress g where g.learner_id = p_learner and g.unit like 'stage%-unit%';
  select * into v_prev from public.weekly_snapshots where learner_id = p_learner and week < v_week order by week desc limit 1;
  v_mins := round(((v_tot ->> 'time')::numeric - coalesce((v_prev.totals ->> 'time')::numeric, 0)) / 60);
  v_out := jsonb_build_object(
    'lang', public.report_lang(l), 'name', l.nickname, 'first', v_prev.learner_id is null,
    'mins', greatest(v_mins, 0), 'mins_prev', case when v_prev.learner_id is null then null else v_prev.mins end,
    'lessons', greatest((v_tot ->> 'lessons')::int - coalesce((v_prev.totals ->> 'lessons')::int, 0), 0),
    'questions', greatest((v_tot ->> 'questions')::int - coalesce((v_prev.totals ->> 'questions')::int, 0), 0),
    'tests', (select coalesce(jsonb_agg(jsonb_build_object('unit', a.unit, 'n', ltrim(right(a.unit, 2), '0')::int, 't', u.title, 'pct', round(a.pct), 'passed', coalesce(a.passed, false)) order by a.created_at), '[]')
              from public.attempts a left join public.stage_units u on u.unit = a.unit
              where a.learner_id = p_learner and a.status = 'final' and a.created_at > now() - interval '7 days' and a.unit like 'stage%-unit%'),
    'current', (select jsonb_build_object('unit', g.unit, 'n', ltrim(right(g.unit, 2), '0')::int, 't', u.title) from public.progress g left join public.stage_units u on u.unit = g.unit
                where g.learner_id = p_learner and g.unit like 'stage%-unit%' and not exists (select 1 from public.unit_results r where r.learner_id = p_learner and r.unit = g.unit)
                order by g.updated_at desc limit 1),
    'courses', (select coalesce(jsonb_agg(jsonb_build_object('code', e.stage, 'units',
                  (select jsonb_agg(jsonb_build_object('unit', u.unit, 'n', ltrim(right(u.unit, 2), '0')::int, 't', u.title,
                     'best', (select round(max(a.pct)) from public.attempts a where a.learner_id = p_learner and a.unit = u.unit and a.status = 'final')) order by u.unit)
                   from public.stage_units u where u.stage = e.stage)) order by e.stage), '[]')
                from public.enrolments e where e.learner_id = p_learner and e.status = 'active'
                  and exists (select 1 from public.stage_units u join public.progress g on g.unit = u.unit and g.learner_id = p_learner where u.stage = e.stage)),   -- only courses the learner has started
    'exam', (select g.state ->> 'exam' from public.progress g where g.learner_id = p_learner and g.unit = 'plan'),
    'unsub', l.report_token, 'site', public.site_url());
  -- a school student's homework: set in the last 7 days or due in the next 14, with done (Unit Test passed) or started
  if l.class_id is not null then
    v_out := v_out || jsonb_build_object('homework', (select coalesce(jsonb_agg(jsonb_build_object('unit', public.unit_key(h.course, h.unit), 'n', h.unit, 't', u.title, 'due', h.due,
        'passed', exists (select 1 from public.unit_results r where r.learner_id = p_learner and r.unit = public.unit_key(h.course, h.unit)),
        'started', exists (select 1 from public.progress g where g.learner_id = p_learner and g.unit = public.unit_key(h.course, h.unit))) order by h.due, h.id), '[]')
      from public.org_homework h left join public.stage_units u on u.unit = public.unit_key(h.course, h.unit)
      where h.class_id = l.class_id and h.due between v_week - 7 and v_week + 14));
  end if;
  if p_save then
    insert into public.weekly_snapshots (learner_id, week, totals, mins) values (p_learner, v_week, v_tot, greatest(v_mins, 0))
    on conflict (learner_id, week) do update set totals = excluded.totals, mins = excluded.mins;
  end if;
  return v_out;
end $$;
revoke all on function public.weekly_report_data(uuid, boolean) from public, anon, authenticated;
