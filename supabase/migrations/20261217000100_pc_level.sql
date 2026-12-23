-- Progress Check papers have a level: Normal (Sets A–E) or Hard (Sets F–J), shown on the list and the search pages.
alter table public.pc_papers add column if not exists level text not null default 'normal' check (level in ('normal', 'hard'));
drop function if exists public.pc_list(int);
create function public.pc_list(p_stage int)
returns table (id text, subject text, set_code text, level text, stage int, number int, title text, minutes int, max int)
language sql stable security definer set search_path = public as $$
  select id, subject, set_code, level, stage, number, title, minutes, max from public.pc_papers where live and stage = p_stage order by subject, set_code, number;
$$;
revoke execute on function public.pc_list(int) from public;
grant execute on function public.pc_list(int) to anon, authenticated;
