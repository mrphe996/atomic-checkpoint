-- Daily study reminders (Web Push). A learner (or parent) turns them on in the app on one or more devices; at 18:03 Vietnam time
-- the `push` edge function sends one reminder to each device of a learner who has a course open and has not studied today.
-- Each device gets at most one reminder a day (last_sent), so calling the function again sends nothing new.
create table if not exists public.push_subs (
  id bigint generated always as identity primary key,
  learner_id uuid not null references public.learners (id) on delete cascade,
  endpoint text not null unique check (char_length(endpoint) <= 600 and endpoint like 'https://%'),
  p256dh text not null check (char_length(p256dh) between 20 and 200),
  auth text not null check (char_length(auth) between 8 and 60),
  created_at timestamptz not null default now(),
  last_sent date
);
create index if not exists push_subs_learner on public.push_subs (learner_id);
alter table public.push_subs enable row level security;
revoke all on public.push_subs from anon, authenticated;
grant all on public.push_subs to service_role;

-- this device: turn reminders on (at most 5 devices per learner) or off
create or replace function public.push_save(p_learner uuid, p_endpoint text, p_p256dh text, p_auth text) returns boolean
language plpgsql security definer set search_path = public as $$
begin
  if not public.owns_learner(p_learner) then raise exception 'forbidden' using errcode = '42501'; end if;
  insert into public.push_subs (learner_id, endpoint, p256dh, auth) values (p_learner, p_endpoint, p_p256dh, p_auth)
    on conflict (endpoint) do update set learner_id = excluded.learner_id, p256dh = excluded.p256dh, auth = excluded.auth;
  delete from public.push_subs where learner_id = p_learner and id not in (select id from public.push_subs where learner_id = p_learner order by created_at desc limit 5);
  return true;
end $$;
create or replace function public.push_remove(p_endpoint text) returns boolean
language plpgsql security definer set search_path = public as $$
begin
  delete from public.push_subs s where s.endpoint = p_endpoint and public.owns_learner(s.learner_id);
  return found;
end $$;
revoke all on function public.push_save(uuid, text, text, text), public.push_remove(text) from public, anon;
grant execute on function public.push_save(uuid, text, text, text), public.push_remove(text) to authenticated;

-- for the edge function (service role): the devices to remind today, marked as sent in the same step
create or replace function public.push_take() returns table (endpoint text, p256dh text, auth text, name text)
language plpgsql security definer set search_path = public as $$
declare v_day date := (now() at time zone 'Asia/Ho_Chi_Minh')::date;
begin
  return query
  update public.push_subs s set last_sent = v_day from public.learners l
   where l.id = s.learner_id and (s.last_sent is null or s.last_sent < v_day)
     and coalesce((l.last_active_at at time zone 'Asia/Ho_Chi_Minh')::date, date '2000-01-01') < v_day   -- not studied today
     and exists (select 1 from public.enrolments e where e.learner_id = l.id and e.status = 'active')
  returning s.endpoint, s.p256dh, s.auth, l.nickname;
end $$;
create or replace function public.push_gone(p_endpoint text) returns void language sql security definer set search_path = public as $$
  delete from public.push_subs where endpoint = p_endpoint
$$;
revoke all on function public.push_take(), public.push_gone(text) from public, anon, authenticated;
grant execute on function public.push_take(), public.push_gone(text) to service_role;

-- every day at 18:03 in Vietnam (11:03 UTC): wake the push function (project URL from the vault, like the mailer)
create or replace function public.push_kick() returns void language plpgsql security definer set search_path = public, extensions as $$
declare v_url text;
begin
  select decrypted_secret into v_url from vault.decrypted_secrets where name = 'project_url';
  if v_url is not null then perform net.http_post(url := v_url || '/functions/v1/push', body := '{}'::jsonb); end if;
end $$;
revoke all on function public.push_kick() from public, anon, authenticated;
do $$ begin
  perform cron.unschedule(jobid) from cron.job where jobname = 'study-reminders';
  perform cron.schedule('study-reminders', '3 11 * * *', 'select public.push_kick()');
end $$;
