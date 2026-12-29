-- The letters to families in one design (shared/mail-core.js), and a new one: the result of the day (owner, 29 Dec 2026).
-- The database says who gets a letter and gives the facts in email_outbox.data; the mailer adds the names of lessons and turns them into HTML and text.

-- ---------- 1. the letter of the day: its own switch, inside the family's permission for study reports ----------
alter table public.learners add column if not exists report_daily boolean not null default false;   -- on with every new yes to the reports (the words of that box name it); families who said yes before are not written to every day
create index if not exists events_learner_at on public.events (learner_id, at);
-- the study time counted so far (seconds, all units) when the evening job last looked: the difference is the time of the day. Server only
create table if not exists public.report_days (learner_id uuid primary key references public.learners (id) on delete cascade, secs int not null, at timestamptz not null default now());
alter table public.report_days enable row level security;
grant all on public.report_days to service_role;
insert into public.report_days (learner_id, secs)
  select p.learner_id, coalesce(sum((p.state ->> 'time')::numeric), 0)::int from public.progress p where p.unit like 'stage%-unit%' group by 1 on conflict do nothing;

create or replace function public.queue_daily_reports() returns int language plpgsql security definer set search_path = public as $$
declare l public.learners%rowtype; d public.report_days%rowtype; v_secs int; v_from timestamptz; v_mins int; v_to text; v_out jsonb := '[]'; n int;
begin
  for l in select x.* from public.learners x where exists (select 1 from public.progress p where p.learner_id = x.id and p.unit like 'stage%-unit%' and p.updated_at > now() - interval '25 hours')
      or exists (select 1 from public.attempts a where a.learner_id = x.id and a.status = 'final' and a.finalised_at > now() - interval '25 hours') loop
    select coalesce(sum((p.state ->> 'time')::numeric), 0)::int into v_secs from public.progress p where p.learner_id = l.id and p.unit like 'stage%-unit%';
    select * into d from public.report_days where learner_id = l.id;
    v_from := greatest(coalesce(d.at, l.created_at), now() - interval '24 hours');
    v_mins := case when d.learner_id is not null then round((v_secs - d.secs) / 60.0) when l.created_at > now() - interval '25 hours' then round(v_secs / 60.0) end;   -- null: nobody counted before, so no time is claimed
    insert into public.report_days (learner_id, secs, at) values (l.id, v_secs, now()) on conflict (learner_id) do update set secs = excluded.secs, at = excluded.at;
    v_to := public.report_to(l);
    continue when not l.report_daily or v_to is null or l.consent_status = 'pending' or not public.may(l.id, 'weekly_report')
      or exists (select 1 from public.email_outbox o where o.learner_id = l.id and o.kind = 'weekly_report' and o.created_at > now() - interval '12 hours')   -- on Sundays the report of the week says it
      or (select count(distinct e.props ->> 'q') filter (where e.name = 'answer') < 3 and count(*) filter (where e.name <> 'answer') = 0
          from public.events e where e.learner_id = l.id and e.at > v_from and e.name in ('answer', 'video_complete', 'lesson_done'))
         and not exists (select 1 from public.attempts a where a.learner_id = l.id and a.status = 'final' and a.finalised_at > v_from);
    v_out := v_out || jsonb_build_object('l', l.id, 'to', v_to, 's', 'Camday: ' || l.nickname, 'd', jsonb_build_object('day', (now() at time zone 'Asia/Ho_Chi_Minh')::date, 'from', v_from, 'until', now(), 'mins', case when v_mins > 0 then v_mins end));
  end loop;
  insert into public.email_outbox (learner_id, to_email, kind, subject, body, data)   -- all in one statement: the mailer is woken once
    select (x ->> 'l')::uuid, x ->> 'to', 'daily_report', x ->> 's', '', x -> 'd' from jsonb_array_elements(v_out) x;
  get diagnostics n = row_count;
  return n;
end $$;
revoke all on function public.queue_daily_reports() from public, anon, authenticated;
do $$ begin
  perform cron.unschedule(jobid) from cron.job where jobname = 'daily-parent-reports';
  perform cron.schedule('daily-parent-reports', '7 14 * * *', 'select public.queue_daily_reports()');   -- 21:07 in Vietnam
end $$;

-- the link "stop the daily letters" in each of them: no sign-in, the random token can only switch this one off
create or replace function public.report_daily_off(p_token uuid) returns boolean language sql security definer set search_path = public as $$
  with x as (update public.learners set report_daily = false where report_token = p_token returning 1) select exists (select 1 from x) $$;
revoke all on function public.report_daily_off(uuid) from public;
grant execute on function public.report_daily_off(uuid) to anon, authenticated;

-- ---------- 2. what every letter needs: whose name stands in it, which language, the links ----------
create or replace function public.email_outbox_facts() returns trigger language plpgsql security definer set search_path = public, auth as $$
declare l public.learners%rowtype; v_mail text; v_name text; v_own boolean;
begin
  if new.learner_id is null then return new; end if;
  select * into l from public.learners where id = new.learner_id; if not found then return new; end if;
  select u.email, p.display_name into v_mail, v_name from auth.users u left join public.profiles p on p.id = u.id where u.id = coalesce(l.user_id, l.parent_id);
  v_own := lower(new.to_email) = lower(v_mail);   -- the account's own mailbox: a parent's, or that of a learner of 16 or over who signed up alone
  new.data := jsonb_strip_nulls(jsonb_build_object('lang', public.report_lang(l), 'name', l.nickname, 'stage', l.stage, 'site', public.site_url(), 'unsub', l.report_token,
      'to', case when v_own then nullif(trim(v_name), '') end,
      'self', v_own and not exists (select 1 from public.consents c where c.learner_id = l.id and c.kind = 'parental_consent' and c.given),
      'trial', not exists (select 1 from public.enrolments e where e.learner_id = l.id and e.status = 'active'))) || coalesce(new.data, '{}'::jsonb);
  return new;
exception when others then
  return new;   -- a letter without its facts keeps its plain words; what the letter is about (a payment, a test) must not fail for it
end $$;
revoke all on function public.email_outbox_facts() from public, anon, authenticated;
drop trigger if exists email_outbox_facts on public.email_outbox;
create trigger email_outbox_facts before insert on public.email_outbox for each row execute function public.email_outbox_facts();

-- ---------- 3. the facts of each letter: only the insert of these functions changes, the rest of them stays as it is ----------
do $do$
declare f record; v_def text;
begin
  for f in select * from (values
    ('admin_confirm_payment', $a$insert into public.email_outbox (learner_id, to_email, kind, subject, body)
    values ($a$, $b$insert into public.email_outbox (data, learner_id, to_email, kind, subject, body)
    values (jsonb_build_object('stages', to_jsonb(p_stages), 'term', p_term, 'ends', v_end, 'amount', p_amount), $b$),
    ('bank_auto_confirm', $a$insert into public.email_outbox (learner_id, to_email, kind, subject, body)
    values ($a$, $b$insert into public.email_outbox (data, learner_id, to_email, kind, subject, body)
    values (jsonb_build_object('stages', to_jsonb(v_stages), 'term', v_term, 'ends', v_end, 'amount', v_amt), $b$),
    ('card_grant', $a$insert into public.email_outbox (learner_id, to_email, kind, subject, body)
    values ($a$, $b$insert into public.email_outbox (data, learner_id, to_email, kind, subject, body)
    values (jsonb_build_object('stages', to_jsonb(p_stages), 'term', v_term, 'ends', v_end, 'amount', p_amount), $b$),
    ('record_first_pass', $a$insert into public.email_outbox (learner_id, to_email, kind, subject, body)
      values ($a$, $b$insert into public.email_outbox (data, learner_id, to_email, kind, subject, body)
      values ((select jsonb_build_object('unit', new.unit, 'n', ltrim(right(new.unit, 2), '0')::int, 't', v_title, 'pct', new.pct, 'weak', to_jsonb(new.weak), 'secs', max((g.state ->> 'time')::numeric)::int,
          'done', max((select count(*) from jsonb_each(case when jsonb_typeof(g.state -> 'items') = 'object' then g.state -> 'items' else '{}'::jsonb end) i where i.value ->> 'done' = 'true')))
        from public.progress g where g.learner_id = v_l.id and g.unit = new.unit), $b$),
    ('plan_reminders', $a$max(l.nickname) as nick,$a$, $b$array_agg(e.stage order by e.stage) as stages, max(l.nickname) as nick,$b$),
    ('plan_reminders', $a$jsonb_build_object('ends', r.ends::text, 'days', r.d::text)$a$, $b$jsonb_build_object('ends', r.ends::text, 'days', r.d::text, 'left', r.ends - (now() at time zone 'Asia/Ho_Chi_Minh')::date, 'stages', to_jsonb(r.stages))$b$),
    ('study_nudges', $a$jsonb_build_object('last', v_last)$a$, $b$jsonb_build_object('last', v_last, 'days', extract(day from now() - v_last)::int, 'current', (select jsonb_build_object('unit', g.unit, 'n', ltrim(right(g.unit, 2), '0')::int, 't', u.title)
        from public.progress g left join public.stage_units u on u.unit = g.unit where g.learner_id = l.id and g.unit like 'stage%-unit%' and not exists (select 1 from public.unit_results r where r.learner_id = l.id and r.unit = g.unit) order by g.updated_at desc limit 1))$b$),
    -- a yes to the reports covers the letter of the day too: the words of the box name it (web/family.js)
    ('consents_apply', $a$set report_weekly = new.given, report_token$a$, $b$set report_weekly = new.given, report_daily = new.given, report_token$b$),
    ('consents_apply', $a$and kind in ('weekly_report', 'study_nudge', 'unit_complete')$a$, $b$and kind in ('weekly_report', 'daily_report', 'study_nudge', 'unit_complete')$b$),
    -- the sign-up function writes the welcome letter of a family itself, once it knows the child (api/signup.js); this trigger keeps it for the staff of a school
    ('queue_welcome_email', $a$if new.email is not null and new.email not ilike '%.students.camday.academy' then$a$, $b$if new.email is not null and new.email not ilike '%.students.camday.academy' and coalesce(new.raw_user_meta_data ->> 'role', '') <> 'student' then$b$)
  ) as t(fn, was, now_is) loop
    v_def := pg_get_functiondef(('public.' || f.fn)::regproc);
    continue when position(f.now_is in v_def) > 0;
    if position(f.was in v_def) = 0 then raise exception 'letters: public.% is not the function this change was written for', f.fn; end if;
    execute replace(v_def, f.was, f.now_is);
  end loop;
end $do$;
