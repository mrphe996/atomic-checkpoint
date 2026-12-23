-- Progress Check list: how many learners have handed in each paper (shown as "Learners took" on the paper cards).
-- A count only; no learner data leaves the database.
drop function if exists public.pc_list(int);
create function public.pc_list(p_stage int)
returns table (id text, subject text, set_code text, level text, stage int, number int, title text, minutes int, max int, takers int)
language sql stable security definer set search_path = public as $$
  select p.id, p.subject, p.set_code, p.level, p.stage, p.number, p.title, p.minutes, p.max,
    (select count(distinct a.learner_id)::int from public.attempts a where a.unit = 'pc-' || p.id and a.status = 'final') as takers
  from public.pc_papers p where p.live and p.stage = p_stage order by p.subject, p.set_code, p.number;
$$;
revoke execute on function public.pc_list(int) from public;
grant execute on function public.pc_list(int) to anon, authenticated;
