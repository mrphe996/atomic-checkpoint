-- One device at a time, part 2:
-- 1. a device whose session was removed by a log-in elsewhere cannot write practice progress or paper answers any more,
--    even before its access token runs out (restrictive policies; device_ok() is true for every account that was not signed out this way)
-- 2. Admin › Learners shows each learner's last device (from the newest auth session)
alter table public.learners add column if not exists last_active_at timestamptz;   -- staging lacked it; production already has it

drop policy if exists one_device_ins on public.progress;
drop policy if exists one_device_upd on public.progress;
create policy one_device_ins on public.progress as restrictive for insert to authenticated with check (public.device_ok());
create policy one_device_upd on public.progress as restrictive for update to authenticated using (public.device_ok()) with check (public.device_ok());
drop policy if exists one_device_ins on public.paper_attempts;
drop policy if exists one_device_upd on public.paper_attempts;
create policy one_device_ins on public.paper_attempts as restrictive for insert to authenticated with check (public.device_ok());
create policy one_device_upd on public.paper_attempts as restrictive for update to authenticated using (public.device_ok()) with check (public.device_ok());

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
      'device', (select jsonb_build_object('agent', s.user_agent, 'at', coalesce(s.refreshed_at, s.updated_at, s.created_at), 'sessions', count(*) over ())
                   from auth.sessions s where s.user_id = coalesce(l.user_id, l.parent_id) order by coalesce(s.refreshed_at, s.updated_at, s.created_at) desc nulls last limit 1),
      'progress', public.admin_progress_of(l.id)) x
    from public.learners l left join auth.users u on u.id = coalesce(l.user_id, l.parent_id)
    where coalesce(p_q, '') = '' or l.nickname ilike '%' || p_q || '%' or u.email ilike '%' || p_q || '%'
    order by l.last_active_at desc nulls last
    limit greatest(1, least(coalesce(p_limit, 200), 500))) s);
end $$;
revoke all on function public.admin_learners(text, int) from public, anon;
grant execute on function public.admin_learners(text, int) to authenticated;
