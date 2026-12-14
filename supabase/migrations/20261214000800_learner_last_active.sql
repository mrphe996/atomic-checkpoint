-- "Last active" for Admin › Learners: learners.last_active_at existed only in the 30 Nov migration, which neither database had
-- (the column came with 20261214000700, empty). Keep it up to date from practice and Unit Tests, and fill it from what is there.
-- (The 365-day idle expiry of that migration is still not installed; this file does not add it.)
create or replace function public.touch_learner_active() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  update public.learners set last_active_at = now() where id = new.learner_id and (last_active_at is null or last_active_at < now() - interval '10 minutes');
  return new;
end $$;
revoke all on function public.touch_learner_active() from public, anon, authenticated;
drop trigger if exists progress_last_active on public.progress;
create trigger progress_last_active after insert or update on public.progress for each row execute function public.touch_learner_active();
drop trigger if exists attempts_last_active on public.attempts;
create trigger attempts_last_active after insert on public.attempts for each row execute function public.touch_learner_active();
update public.learners l set last_active_at = coalesce(greatest((select max(p.updated_at) from public.progress p where p.learner_id = l.id),
  (select max(a.created_at) from public.attempts a where a.learner_id = l.id)), l.created_at)
where l.last_active_at is null;
