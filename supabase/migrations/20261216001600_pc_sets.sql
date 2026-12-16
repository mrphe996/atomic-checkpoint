-- Progress Check papers come in sets: Set A holds Paper 1 and Paper 2, then Set B, and so on.
alter table public.pc_papers add column if not exists set_code text not null default 'A' check (set_code ~ '^[A-Z]$');
create unique index if not exists pc_papers_slot_idx on public.pc_papers (subject, stage, set_code, number);
update public.pc_papers set title = 'Science · Stage 7 · Set A · Paper 1', body = jsonb_set(jsonb_set(body, '{set}', '"A"'), '{title}', '"Science · Stage 7 · Set A · Paper 1"'), updated_at = now() where id = 'sci7-p1';

-- the paper list (no keys) for visitors and learners, in set order
create or replace function public.pc_list(p_stage int)
returns table (id text, subject text, set_code text, stage int, number int, title text, minutes int, max int)
language sql stable security definer set search_path = public as $$
  select id, subject, set_code, stage, number, title, minutes, max from public.pc_papers where live and stage = p_stage order by subject, set_code, number;
$$;
revoke execute on function public.pc_list(int) from public;
grant execute on function public.pc_list(int) to anon, authenticated;

-- the average and leaderboard for a learner of the signed-in account (same owner rule as the api and paper functions)
create or replace function public.pc_board_mine(p_paper text, p_learner uuid)
returns jsonb language plpgsql stable security definer set search_path = public as $$
begin
  if not exists (select 1 from public.learners l where l.id = p_learner and (l.parent_id = auth.uid() or (l.user_id = auth.uid() and l.consent_status <> 'pending'))) then
    raise exception 'not_your_learner' using errcode = '42501';
  end if;
  if not exists (select 1 from public.pc_papers p where p.id = p_paper and p.live) then raise exception 'no_paper' using errcode = 'P0002'; end if;
  return public.pc_board('pc-' || p_paper, p_learner, 10);
end $$;
revoke execute on function public.pc_board_mine(text, uuid) from public, anon;
grant execute on function public.pc_board_mine(text, uuid) to authenticated;
