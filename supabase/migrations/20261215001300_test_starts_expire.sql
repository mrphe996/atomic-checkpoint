-- A paper opened earlier whose time ran out without being handed in (page closed, abandoned) used to keep its old start time:
-- opening it again gave an already-expired clock and the app handed it in at 0% within seconds. Now the next open of that
-- paper deletes the expired start first, so the insert records a new sitting with a full clock. (Same rule as api/start-test.js.)
create or replace function public.test_starts_expire() returns trigger language plpgsql security definer set search_path = public as $$
begin
  delete from public.test_starts s
   where s.learner_id = new.learner_id and s.unit = new.unit and s.form = new.form
     and s.started_at + make_interval(mins => case when new.unit = 'ch-olympiad' then 90 when new.unit = 'ch-primary' then 45 when new.unit like 'ch-%' then 60
                                                when new.unit like '%-final' then 60 else 45 end) + interval '2 minutes' < now();
  return new;
end $$;
revoke all on function public.test_starts_expire() from public, anon, authenticated;
drop trigger if exists test_starts_expire on public.test_starts;
create trigger test_starts_expire before insert on public.test_starts for each row execute function public.test_starts_expire();
