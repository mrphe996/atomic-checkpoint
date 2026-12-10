-- Admin: follow each learner's learning. Progress rows now carry practice questions done and lessons finished
-- (the console turns them into % per course with the course index), and the placement quiz result.
-- admin_learners lists every learner with the same data, for the Learners tab.

create or replace function public.admin_progress_of(p_learner uuid) returns jsonb
language sql stable security definer set search_path = public as $$
  select coalesce(jsonb_agg(jsonb_build_object(
    'unit', g.unit, 'updated_at', g.updated_at,
    'items', (select count(*) from jsonb_object_keys(coalesce(g.state -> 'items', '{}'::jsonb))),
    'done', (select count(*) from jsonb_each(case when jsonb_typeof(g.state -> 'items') = 'object' then g.state -> 'items' else '{}'::jsonb end) i where i.value ->> 'done' = 'true'),
    'videos', (select count(*) from jsonb_each(case when jsonb_typeof(g.state -> 'video') = 'object' then g.state -> 'video' else '{}'::jsonb end) v where v.value ->> 'completed' = 'true'),
    'placement', case when g.unit = 'placement' then g.state end
  ) order by g.unit), '[]') from public.progress g where g.learner_id = p_learner
$$;
revoke all on function public.admin_progress_of(uuid) from public, anon, authenticated;

create or replace function public.admin_user(p_id uuid) returns jsonb
language plpgsql stable security definer set search_path = public, auth as $$
declare r jsonb;
begin
  perform public.admin_guard();
  select jsonb_build_object(
    'profile', to_jsonb(p) || jsonb_build_object('email', u.email, 'last_sign_in_at', u.last_sign_in_at),
    'subscription', (select to_jsonb(s) from public.subscriptions s where s.parent_id = p.id order by s.updated_at desc limit 1),
    'learners', (select coalesce(jsonb_agg(jsonb_build_object(
        'learner', to_jsonb(l),
        'tester', exists (select 1 from public.testers t where t.learner_id = l.id),
        'enrolments', (select coalesce(jsonb_agg(to_jsonb(e)), '[]') from public.enrolments e where e.learner_id = l.id),
        'results', (select coalesce(jsonb_agg(jsonb_build_object('unit', r.unit, 'pct', r.first_pass_pct, 'at', r.first_pass_at) order by r.unit), '[]') from public.unit_results r where r.learner_id = l.id),
        'attempts', (select coalesce(jsonb_agg(jsonb_build_object('id', a.id, 'unit', a.unit, 'n', a.n, 'form', a.form, 'status', a.status, 'score', a.score, 'pct', a.pct, 'passed', a.passed, 'created_at', a.created_at, 'leaves', a.leaves, 'overtime', a.overtime) order by a.created_at desc), '[]') from public.attempts a where a.learner_id = l.id),
        'progress', public.admin_progress_of(l.id),
        'certificates', (select coalesce(jsonb_agg(to_jsonb(c)), '[]') from public.certificates c where c.learner_id = l.id)
      )), '[]') from public.learners l where l.user_id = p.id or l.parent_id = p.id)
  ) into r
  from public.profiles p left join auth.users u on u.id = p.id where p.id = p_id;
  if r is null then raise exception 'not found' using errcode = 'P0002'; end if;
  return r;
end $$;

create or replace function public.admin_learners(p_q text default '', p_limit int default 200) returns jsonb
language plpgsql stable security definer set search_path = public, auth as $$
begin
  perform public.admin_guard();
  return (select coalesce(jsonb_agg(x order by x ->> 'last_active_at' desc nulls last), '[]') from (
    select jsonb_build_object(
      'id', l.id, 'nickname', l.nickname, 'stage', l.stage, 'created_at', l.created_at, 'last_active_at', l.last_active_at,
      'account_id', coalesce(l.user_id, l.parent_id), 'email', u.email,
      'tester', exists (select 1 from public.testers t where t.learner_id = l.id),
      'enrolments', (select coalesce(jsonb_agg(e.stage order by e.stage), '[]') from public.enrolments e where e.learner_id = l.id),
      'results', (select coalesce(jsonb_agg(r.unit), '[]') from public.unit_results r where r.learner_id = l.id),
      'pending', (select count(*) from public.attempts a where a.learner_id = l.id and a.status = 'pending'),
      'progress', public.admin_progress_of(l.id)) x
    from public.learners l left join auth.users u on u.id = coalesce(l.user_id, l.parent_id)
    where coalesce(p_q, '') = '' or l.nickname ilike '%' || p_q || '%' or u.email ilike '%' || p_q || '%'
    order by l.last_active_at desc nulls last
    limit greatest(1, least(coalesce(p_limit, 200), 500))) s);
end $$;
revoke all on function public.admin_learners(text, int) from public, anon;
grant execute on function public.admin_learners(text, int) to authenticated;
