-- One device at a time for learner accounts: the newest log-in keeps its session, the account's other sessions are removed
-- (their refresh fails and the auth server rejects their tokens). Admin, marker and school staff accounts are left alone.
create or replace function public.claim_device() returns int
language plpgsql security definer set search_path = public, auth as $$
declare u uuid := auth.uid(); sid uuid := nullif(auth.jwt() ->> 'session_id', '')::uuid; n int := 0;
begin
  if u is null or sid is null then return 0; end if;
  if exists (select 1 from profiles where id = u and role in ('admin', 'marker')) or exists (select 1 from org_members where user_id = u) then return 0; end if;
  delete from auth.sessions where user_id = u and id <> sid; get diagnostics n = row_count;
  return n;
end $$;
-- false when this device's session was removed by a log-in elsewhere
create or replace function public.device_ok() returns boolean
language sql stable security definer set search_path = public, auth as $$
  select auth.uid() is null or nullif(auth.jwt() ->> 'session_id', '') is null
      or exists (select 1 from auth.sessions where id = (auth.jwt() ->> 'session_id')::uuid and user_id = auth.uid());
$$;
revoke all on function public.claim_device() from public, anon;
revoke all on function public.device_ok() from public, anon;
grant execute on function public.claim_device() to authenticated;
grant execute on function public.device_ok() to authenticated;
