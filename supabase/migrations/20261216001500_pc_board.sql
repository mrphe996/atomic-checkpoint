-- Progress Check: average and leaderboard for one paper. Each learner counts once, with their best attempt
-- (higher score first, then the quicker time). Test and admin accounts are left out of the average and the list,
-- but still see where their own best would rank. Nicknames show only for learners who chose to be on leaderboards.
-- Called by the `paper` edge function (service role) only.
create or replace function public.pc_board(p_unit text, p_learner uuid, p_top int default 10)
returns jsonb language sql stable security definer set search_path = public as $$
  with best as (
    select distinct on (a.learner_id) a.learner_id, a.score, a.pct, a.duration_s
    from public.attempts a
    where a.unit = p_unit and a.status = 'final'
    order by a.learner_id, a.score desc, a.duration_s asc nulls last
  ), ranked as (
    select b.*, rank() over (order by b.score desc, coalesce(b.duration_s, 999999) asc) as rk
    from best b
    where not exists (select 1 from public.testers t where t.learner_id = b.learner_id)
      and not exists (select 1 from public.learners l join public.profiles p on p.id in (l.user_id, l.parent_id) where l.id = b.learner_id and p.role = 'admin')
  ), mine as (select * from best where learner_id = p_learner)
  select jsonb_build_object(
    'n', (select count(*) from ranked),
    'avg', (select round(avg(score)::numeric, 1) from ranked),
    'avgPct', (select round(avg(pct)::numeric, 1) from ranked),
    'me', (select jsonb_build_object('score', m.score, 'pct', m.pct, 'duration', m.duration_s,
             'ranked', exists (select 1 from ranked r where r.learner_id = m.learner_id),
             'rank', 1 + (select count(*) from ranked r where r.learner_id <> m.learner_id and (r.score > m.score or (r.score = m.score and coalesce(r.duration_s, 999999) < coalesce(m.duration_s, 999999)))),
             'below', (select count(*) from ranked r where r.learner_id <> m.learner_id and r.score < m.score)) from mine m),
    'top', coalesce((select jsonb_agg(jsonb_build_object('rank', t.rk, 'name', case when l.leaderboard_opt_in or t.learner_id = p_learner then l.nickname end,
             'me', t.learner_id = p_learner, 'score', t.score, 'pct', t.pct, 'duration', t.duration_s) order by t.rk, t.duration_s)
           from (select * from ranked order by rk limit greatest(1, least(p_top, 50))) t join public.learners l on l.id = t.learner_id), '[]'::jsonb)
  );
$$;
revoke execute on function public.pc_board(text, uuid, int) from public, anon, authenticated;
grant execute on function public.pc_board(text, uuid, int) to service_role;
