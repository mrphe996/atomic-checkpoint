-- the columns and rules of the live tables that the family migration works with (copied from staging, 24 Dec 2026)
create schema cron; create table cron.job (jobid bigserial, jobname text, schedule text, command text);
create function cron.schedule(a text, b text, c text) returns bigint language sql as $$ insert into cron.job (jobname, schedule, command) values (a, b, c) returning jobid $$;
create function cron.unschedule(a bigint) returns boolean language sql as $$ delete from cron.job where jobid = a returning true $$;
create table public.profiles (id uuid primary key references auth.users (id) on delete cascade, role text not null default 'student', display_name text);
create table public.learners (id uuid primary key default gen_random_uuid(), parent_id uuid references public.profiles (id) on delete cascade, user_id uuid unique references public.profiles (id) on delete cascade,
  nickname text not null, certificate_name text, birth_year int, stage int default 7, grade text, school_other text, leaderboard_opt_in boolean not null default false, parent_email text, report_weekly boolean not null default true,
  report_token uuid not null default gen_random_uuid(), friend_code text unique, org_id bigint, consent_status text not null default 'approved' check (consent_status in ('pending', 'approved', 'not_required')), created_at timestamptz not null default now());
create table public.consents (id bigint generated always as identity primary key, parent_id uuid not null references public.profiles (id) on delete cascade, learner_id uuid, kind text not null,
  version text not null, given boolean not null default true, at timestamptz not null default now(),
  constraint consents_kind_check check (kind in ('terms', 'privacy', 'parental_consent', 'leaderboard', 'marketing', 'product_analytics')));
create table public.enrolments (learner_id uuid references public.learners (id) on delete cascade, stage int, method text, amount text, status text default 'active', term text, expires_at timestamptz, created_at timestamptz default now(), primary key (learner_id, stage));
create table public.bank_txns (txn text primary key, learner_id uuid references public.learners (id) on delete set null, stages int[] not null default '{}', amount bigint, status text, note text, created_at timestamptz not null default now(), updated_at timestamptz not null default now());
create table public.email_outbox (id bigserial primary key, learner_id uuid references public.learners (id) on delete cascade, to_email text, kind text, subject text, body text, status text not null default 'queued', created_at timestamptz not null default now(), data jsonb);
create table public.study_friends (a uuid references public.learners (id) on delete cascade, b uuid references public.learners (id) on delete cascade, primary key (a, b), check (a < b));
create table public.reports (id bigserial primary key, kind text, constraint reports_kind_check check (kind in ('bug')));
create table public.progress (learner_id uuid references public.learners (id) on delete cascade, unit text, state jsonb);
create table public.attempts (id bigserial primary key, learner_id uuid references public.learners (id) on delete cascade);
create table public.ai_marks (id bigserial primary key, user_id uuid, unit text, qid text, at timestamptz default now());
create function public.owns_learner(l uuid) returns boolean language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.learners where id = l and (parent_id = auth.uid() or (user_id = auth.uid() and consent_status <> 'pending'))) $$;
create function public.approve_learner(p_code text) returns uuid language sql as $$ select null::uuid $$; grant execute on function public.approve_learner(text) to authenticated;
create function public.report_unsubscribe(p_token uuid) returns boolean language sql as $$ select true $$;
alter table public.learners enable row level security; alter table public.consents enable row level security; alter table public.enrolments enable row level security; alter table public.progress enable row level security; alter table public.bank_txns enable row level security;
create policy l1 on public.learners for select using (user_id = auth.uid()); create policy l2 on public.learners for update using (user_id = auth.uid()) with check (user_id = auth.uid()); create policy l3 on public.learners for all using (parent_id = auth.uid()) with check (parent_id = auth.uid());
create policy c1 on public.consents for select using (parent_id = auth.uid()); create policy consents_insert on public.consents for insert with check (parent_id = auth.uid());
create policy e1 on public.enrolments for select using (public.owns_learner(learner_id)); create policy p1 on public.progress for all using (public.owns_learner(learner_id)) with check (public.owns_learner(learner_id));
grant usage on schema public to anon, authenticated, service_role;
grant select, insert, delete on public.learners to authenticated; grant update (nickname, certificate_name, birth_year, leaderboard_opt_in, parent_email, report_weekly) on public.learners to authenticated;
grant select, insert on public.consents to authenticated; grant select on public.enrolments to authenticated; grant select, insert, update on public.progress to authenticated;
create function public.prune_client_errors() returns void language sql as $$ select $$;
create function public.weekly_report_data(p uuid, b boolean default false) returns jsonb language sql as $$ select jsonb_build_object('name', nickname, 'unsub', report_token) from public.learners where id = p $$;
