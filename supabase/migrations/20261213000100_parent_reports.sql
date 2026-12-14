-- Parent reports: a weekly e-mail every Sunday evening, and the placement quiz result when the account is made.
-- The database gathers the numbers into email_outbox.data; the mailer turns them into the e-mail (shared/report-core.js).

alter table public.email_outbox add column if not exists data jsonb;
alter table public.email_outbox alter column body set default '';

alter table public.learners add column if not exists report_weekly boolean not null default true;   -- the student (or parent) can switch it off; every e-mail has an unsubscribe link
alter table public.learners add column if not exists report_token uuid not null default gen_random_uuid();
grant update (report_weekly) on public.learners to authenticated;

-- one row per learner per week: the running totals, so next week can report the difference
create table if not exists public.weekly_snapshots (
  learner_id uuid not null references public.learners (id) on delete cascade,
  week date not null,
  totals jsonb not null,          -- { time, lessons, questions } summed over all units
  mins int not null default 0,    -- minutes studied in the week that ended on `week`
  primary key (learner_id, week)
);
alter table public.weekly_snapshots enable row level security;   -- server only
grant all on public.weekly_snapshots to service_role;

-- who gets a learner's reports: the parent e-mail the student added, or the family account that owns the learner
create or replace function public.report_to(l public.learners) returns text
language sql stable security definer set search_path = public, auth as $$
  select coalesce(nullif(trim(l.parent_email), ''), (select u.email from auth.users u where u.id = l.parent_id and l.parent_id is distinct from l.user_id))
$$;
revoke all on function public.report_to(public.learners) from public, anon, authenticated;

create or replace function public.report_lang(l public.learners) returns text
language sql stable security definer set search_path = public as $$
  select case when coalesce(l.country, (select p.country from public.profiles p where p.id = coalesce(l.user_id, l.parent_id))) = 'VN' then 'vi' else 'en' end
$$;
revoke all on function public.report_lang(public.learners) from public, anon, authenticated;

create or replace function public.site_url() returns text
language sql stable security definer set search_path = public, private as $$
  select coalesce((select value from private.app_secrets where name = 'site_url'), 'https://camday.academy')
$$;
revoke all on function public.site_url() from public, anon, authenticated;

-- the numbers for one learner's week (also used to check a report by hand: select public.weekly_report_data('<id>'))
create or replace function public.weekly_report_data(p_learner uuid, p_save boolean default false) returns jsonb
language plpgsql security definer set search_path = public as $$
declare
  l public.learners%rowtype; v_week date := (now() at time zone 'Asia/Ho_Chi_Minh')::date;
  v_tot jsonb; v_prev public.weekly_snapshots%rowtype; v_mins int; v_out jsonb;
begin
  select * into l from public.learners where id = p_learner; if not found then return null; end if;
  select jsonb_build_object(
      'time', coalesce(sum(coalesce((g.state ->> 'time')::numeric, 0)), 0),
      'lessons', coalesce(sum((select count(*) from jsonb_each(case when jsonb_typeof(g.state -> 'video') = 'object' then g.state -> 'video' else '{}'::jsonb end) v where v.value ->> 'completed' = 'true')), 0),
      'questions', coalesce(sum((select count(*) from jsonb_each(case when jsonb_typeof(g.state -> 'items') = 'object' then g.state -> 'items' else '{}'::jsonb end) i where i.value ->> 'done' = 'true')), 0))
    into v_tot from public.progress g where g.learner_id = p_learner and g.unit like 'stage%-unit%';
  select * into v_prev from public.weekly_snapshots where learner_id = p_learner and week < v_week order by week desc limit 1;
  v_mins := round(((v_tot ->> 'time')::numeric - coalesce((v_prev.totals ->> 'time')::numeric, 0)) / 60);
  v_out := jsonb_build_object(
    'lang', public.report_lang(l), 'name', l.nickname, 'first', v_prev.learner_id is null,
    'mins', greatest(v_mins, 0), 'mins_prev', case when v_prev.learner_id is null then null else v_prev.mins end,
    'lessons', greatest((v_tot ->> 'lessons')::int - coalesce((v_prev.totals ->> 'lessons')::int, 0), 0),
    'questions', greatest((v_tot ->> 'questions')::int - coalesce((v_prev.totals ->> 'questions')::int, 0), 0),
    'tests', (select coalesce(jsonb_agg(jsonb_build_object('unit', a.unit, 'n', ltrim(right(a.unit, 2), '0')::int, 't', u.title, 'pct', round(a.pct), 'passed', coalesce(a.passed, false)) order by a.created_at), '[]')
              from public.attempts a left join public.stage_units u on u.unit = a.unit
              where a.learner_id = p_learner and a.status = 'final' and a.created_at > now() - interval '7 days' and a.unit like 'stage%-unit%'),
    'current', (select jsonb_build_object('unit', g.unit, 'n', ltrim(right(g.unit, 2), '0')::int, 't', u.title) from public.progress g left join public.stage_units u on u.unit = g.unit
                where g.learner_id = p_learner and g.unit like 'stage%-unit%' and not exists (select 1 from public.unit_results r where r.learner_id = p_learner and r.unit = g.unit)
                order by g.updated_at desc limit 1),
    'courses', (select coalesce(jsonb_agg(jsonb_build_object('code', e.stage, 'units',
                  (select jsonb_agg(jsonb_build_object('unit', u.unit, 'n', ltrim(right(u.unit, 2), '0')::int, 't', u.title,
                     'best', (select round(max(a.pct)) from public.attempts a where a.learner_id = p_learner and a.unit = u.unit and a.status = 'final')) order by u.unit)
                   from public.stage_units u where u.stage = e.stage)) order by e.stage), '[]')
                from public.enrolments e where e.learner_id = p_learner and e.status = 'active'
                  and exists (select 1 from public.stage_units u join public.progress g on g.unit = u.unit and g.learner_id = p_learner where u.stage = e.stage)),   -- only courses the learner has started
    'exam', (select g.state ->> 'exam' from public.progress g where g.learner_id = p_learner and g.unit = 'plan'),
    'unsub', l.report_token, 'site', public.site_url());
  if p_save then
    insert into public.weekly_snapshots (learner_id, week, totals, mins) values (p_learner, v_week, v_tot, greatest(v_mins, 0))
    on conflict (learner_id, week) do update set totals = excluded.totals, mins = excluded.mins;
  end if;
  return v_out;
end $$;
revoke all on function public.weekly_report_data(uuid, boolean) from public, anon, authenticated;

-- Sunday evening: one e-mail per learner with an active course, an address to send to and reports switched on
create or replace function public.queue_weekly_reports() returns int
language plpgsql security definer set search_path = public as $$
declare l public.learners%rowtype; v_to text; v_d jsonb; n int := 0;
begin
  for l in select * from public.learners x where x.report_weekly and exists (select 1 from public.enrolments e where e.learner_id = x.id and e.status = 'active') loop
    v_to := public.report_to(l);
    if v_to is null then continue; end if;
    v_d := public.weekly_report_data(l.id, true);
    insert into public.email_outbox (learner_id, to_email, kind, subject, body, data)
    values (l.id, v_to, 'weekly_report', case when v_d ->> 'lang' = 'vi' then 'Báo cáo tuần của ' || l.nickname || ' – Camday' else l.nickname || '''s week on Camday' end, '', v_d);
    n := n + 1;
  end loop;
  return n;
end $$;
revoke all on function public.queue_weekly_reports() from public, anon, authenticated;

create extension if not exists pg_cron;
do $$ begin
  perform cron.unschedule(jobid) from cron.job where jobname = 'weekly-parent-reports';
  perform cron.schedule('weekly-parent-reports', '7 11 * * 0', 'select public.queue_weekly_reports()');   -- Sunday 18:07 in Vietnam
end $$;

-- the unsubscribe link in each e-mail (no sign-in needed: the random token is the key, and it can only switch reports off)
create or replace function public.report_unsubscribe(p_token uuid) returns boolean
language sql security definer set search_path = public as $$
  with x as (update public.learners set report_weekly = false where report_token = p_token returning 1) select exists (select 1 from x)
$$;
revoke all on function public.report_unsubscribe(uuid) from public;
grant execute on function public.report_unsubscribe(uuid) to anon, authenticated;

-- the placement quiz result, saved once when the account is made, goes to the parent (or the account's own e-mail)
create or replace function public.queue_placement_email() returns trigger
language plpgsql security definer set search_path = public, auth as $$
declare l public.learners%rowtype; v_to text; v_d jsonb;
begin
  if new.unit <> 'placement' or jsonb_typeof(new.state -> 'results') <> 'object' or new.state -> 'results' = '{}'::jsonb then return new; end if;
  select * into l from public.learners where id = new.learner_id;
  v_to := coalesce(public.report_to(l), (select u.email from auth.users u where u.id = l.user_id));
  if v_to is null then return new; end if;
  v_d := new.state || jsonb_build_object('lang', public.report_lang(l), 'name', l.nickname, 'site', public.site_url());
  insert into public.email_outbox (learner_id, to_email, kind, subject, body, data)
  values (l.id, v_to, 'placement_result', case when v_d ->> 'lang' = 'vi' then 'Kết quả kiểm tra đầu vào của ' || l.nickname || ' – Camday' else l.nickname || '''s placement quiz result – Camday' end, '', v_d);
  return new;
exception when others then
  return new;   -- a mail hiccup must never block saving progress
end $$;
revoke all on function public.queue_placement_email() from public, anon, authenticated;
drop trigger if exists queue_placement_email on public.progress;
create trigger queue_placement_email after insert on public.progress
  for each row execute function public.queue_placement_email();
