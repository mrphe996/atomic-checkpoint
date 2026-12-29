-- the columns the letters read, beside those of family_tables.sql (copied from staging, 29 Dec 2026)
create table public.events (id bigserial primary key, learner_id uuid references public.learners (id) on delete cascade, parent_id uuid, name text not null, props jsonb not null default '{}', essential boolean not null default true, at timestamptz not null default now());
create table public.stage_units (unit text primary key, stage int, title text); insert into public.stage_units values ('stage14-unit01', 14, 'Numbers and the Number System'), ('stage14-unit02', 14, 'Addition and subtraction');
create table public.unit_results (learner_id uuid references public.learners (id) on delete cascade, unit text, stage int, first_pass_pct numeric, attempt_id bigint, primary key (learner_id, unit));
create table public.notifications (id bigserial primary key, parent_id uuid, learner_id uuid, kind text, title text, body text);
create table public.pc_papers (id text primary key, title text);
alter table public.attempts add column unit text, add column form text, add column pct numeric, add column status text, add column passed boolean, add column weak text[], add column created_at timestamptz not null default now(), add column finalised_at timestamptz;
alter table public.progress add column if not exists updated_at timestamptz not null default now(); alter table public.progress add primary key (learner_id, unit);
alter table public.profiles add column if not exists country text; alter table public.learners add column if not exists country text;
alter table public.enrolments add constraint enrolments_one unique (learner_id, stage);
alter table public.reports add column learner_id uuid, add column status text default 'open', add column message text;
alter table public.email_outbox alter column body set default '';
create function public.site_url() returns text language sql as $$ select 'https://camday.academy' $$;
create function public.admin_guard() returns void language sql as $$ select $$; create function public.admin_log(a text, b text, c jsonb) returns void language sql as $$ select $$;
create function public.plan_end(p_term text, p_from timestamptz) returns timestamptz language sql as $$ select greatest(coalesce(p_from, now()), now()) + case when p_term = '12m' then interval '12 months' else interval '6 months' end $$;
