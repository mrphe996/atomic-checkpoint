-- Friend streaks: two learners who swap a 6-letter code see each other's nickname and the number of days in a row both studied.
-- Nothing else is shared (no messages, no names, no results). Up to 5 friends; either side can remove the link.
alter table public.learners add column if not exists friend_code text unique;

create table if not exists public.study_friends (
  a uuid not null references public.learners (id) on delete cascade,
  b uuid not null references public.learners (id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (a, b),
  check (a < b)
);
alter table public.study_friends enable row level security;   -- through the functions below only
grant all on public.study_friends to service_role;

-- the learner's code (made on first use); letters without look-alikes (no I, L, O, 0, 1)
create or replace function public.friend_code(p_learner uuid) returns text
language plpgsql security definer set search_path = public as $$
declare v text;
begin
  if not public.owns_learner(p_learner) then raise exception 'forbidden'; end if;
  select friend_code into v from public.learners where id = p_learner;
  while v is null loop
    v := (select string_agg(substr('ABCDEFGHJKMNPQRSTUVWXYZ23456789', 1 + floor(random() * 31)::int, 1), '') from generate_series(1, 6));
    begin update public.learners set friend_code = v where id = p_learner; exception when unique_violation then v := null; end;
  end loop;
  return v;
end $$;

create or replace function public.friend_add(p_learner uuid, p_code text) returns text
language plpgsql security definer set search_path = public as $$
declare f uuid;
begin
  if not public.owns_learner(p_learner) then raise exception 'forbidden'; end if;
  select id into f from public.learners where friend_code = upper(trim(p_code));
  if f is null then return 'not_found'; end if;
  if f = p_learner then return 'self'; end if;
  if exists (select 1 from public.study_friends where a = least(f, p_learner) and b = greatest(f, p_learner)) then return 'already'; end if;
  if (select count(*) from public.study_friends where p_learner in (a, b)) >= 5 or (select count(*) from public.study_friends where f in (a, b)) >= 5 then return 'full'; end if;
  insert into public.study_friends (a, b) values (least(f, p_learner), greatest(f, p_learner));
  return 'ok';
end $$;

create or replace function public.friend_remove(p_learner uuid, p_friend uuid) returns void
language plpgsql security definer set search_path = public as $$
begin
  if not public.owns_learner(p_learner) then raise exception 'forbidden'; end if;
  delete from public.study_friends where a = least(p_friend, p_learner) and b = greatest(p_friend, p_learner);
end $$;

-- each friend: id, nickname and the days they studied in the last 60 days (frozen days included)
create or replace function public.friend_list(p_learner uuid) returns table (id uuid, nickname text, days text[])
language plpgsql stable security definer set search_path = public as $$
begin
  if not public.owns_learner(p_learner) then raise exception 'forbidden'; end if;
  return query
    select l.id, l.nickname, coalesce((select array_agg(distinct d order by d) from (
        select jsonb_array_elements_text(coalesce(p.state -> 'days', '[]')) d from public.progress p where p.learner_id = l.id
        union select jsonb_array_elements_text(coalesce(p.state -> 'used', '[]')) from public.progress p where p.learner_id = l.id and p.unit = 'streak') x
      where d >= to_char(now() - interval '60 days', 'YYYY-MM-DD')), '{}')
    from public.study_friends s join public.learners l on l.id = case when s.a = p_learner then s.b else s.a end
    where p_learner in (s.a, s.b) order by s.created_at;
end $$;

revoke all on function public.friend_code(uuid), public.friend_add(uuid, text), public.friend_remove(uuid, uuid), public.friend_list(uuid) from public, anon;
grant execute on function public.friend_code(uuid), public.friend_add(uuid, text), public.friend_remove(uuid, uuid), public.friend_list(uuid) to authenticated;
