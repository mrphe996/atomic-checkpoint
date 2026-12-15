-- May the signed-in account watch the lesson videos of this course? Used by the `media` edge function with the learner's own token.
-- Yes for: a learner of this account with an active, unexpired enrolment in the course; a tester; admin or marker; school staff.
create or replace function public.media_access(p_stage int) returns boolean language sql stable security definer set search_path = public as $$
  select auth.uid() is not null and (
    exists (select 1 from public.profiles p where p.id = auth.uid() and p.role in ('admin', 'marker'))
    or exists (select 1 from public.org_members m where m.user_id = auth.uid())
    or exists (select 1 from public.learners l where (l.user_id = auth.uid() or l.parent_id = auth.uid())
               and (exists (select 1 from public.testers t where t.learner_id = l.id)
                    or exists (select 1 from public.enrolments e where e.learner_id = l.id and e.stage = p_stage and e.status = 'active'
                               and (e.expires_at is null or e.expires_at > now()))))
  )
$$;
revoke all on function public.media_access(int) from public, anon;
grant execute on function public.media_access(int) to authenticated;
