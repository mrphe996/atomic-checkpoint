-- each line prints "what|t"; sitting.sh fails on "|f", on "|" and on any error
create table public.test_starts (learner_id uuid not null references public.learners (id) on delete cascade, unit text not null, form text not null, started_at timestamptz not null default now(), primary key (learner_id, unit, form));
grant all on public.test_starts to service_role;
\ir ../../supabase/migrations/20261215001300_test_starts_expire.sql
\ir ../../supabase/migrations/20270101000300_sitting_papers.sql
\ir ../../supabase/migrations/20270101000300_sitting_papers.sql
\ir ../../supabase/migrations/20270101000400_open_sitting.sql
\ir ../../supabase/migrations/20270101000400_open_sitting.sql

\set mum '''00000000-0000-0000-0000-0000000000a1'''
\set kid '''10000000-0000-0000-0000-0000000000a1'''
insert into auth.users (id, email) values (:mum, 'mum@x.vn'); insert into public.profiles (id) values (:mum);
insert into public.learners (id, user_id, nickname, stage, parent_email) values (:kid, :mum, 'An', 7, 'mum@x.vn');

select 'nobody but the server reads or writes the keys', bool_and(not has_table_privilege(r, 'public.test_papers', p)) from unnest('{anon,authenticated}'::name[]) r, unnest('{select,insert,update,delete}'::text[]) p;
select 'not even with a right on the table: no rule lets a row out', relrowsecurity and not exists (select 1 from pg_policies where tablename = 'test_papers') from pg_class where oid = 'public.test_papers'::regclass;
set role service_role;
insert into public.test_starts (learner_id, unit, form) values (:kid, 'stage7-unit03', 'A'), (:kid, 'stage7-unit03', 'B');
insert into public.test_papers values (:kid, 'stage7-unit03', 'A', '[1]'), (:kid, 'stage7-unit03', 'B', '[2]');
delete from public.test_starts where form = 'A';
select 'handed in: the questions go with the clock, those of the other paper stay', (select array_agg(form) = '{B}' from public.test_papers);
update public.test_starts set started_at = now() - interval '3 days';
insert into public.test_starts (learner_id, unit, form) values (:kid, 'stage7-unit03', 'B') on conflict do nothing;
select 'a new sitting does not get the questions of the old one', (select count(*) = 0 from public.test_papers) and (select count(*) = 1 from public.test_starts);
-- the start of a sitting in one step (AB-SNAPSHOT-RACE-01)
delete from public.test_starts;
select 'nothing runs: a look starts nothing', public.open_sitting(:kid, 'u', 'A', '47 minutes', null) is null and (select count(*) = 0 from public.test_starts);
select 'the first start gets its own questions back', public.open_sitting(:kid, 'u', 'A', '47 minutes', '["old"]')->'paper' = '["old"]';
select 'the clock and the questions are written', (select count(*) = 1 from public.test_papers) and (select count(*) = 1 from public.test_starts);
select 'a second one with other questions gets those of the first, and the same clock', public.open_sitting(:kid, 'u', 'A', '47 minutes', '["new"]') = (select jsonb_build_object('at', started_at, 'paper', '["old"]'::jsonb) from public.test_starts);
update public.test_starts set started_at = now() - interval '46 minutes'; select 'the last minutes still belong to it', public.open_sitting(:kid, 'u', 'A', '47 minutes', '["new"]')->'paper' = '["old"]';
update public.test_starts set started_at = now() - interval '48 minutes'; select 'its time is over: a look finds nothing', public.open_sitting(:kid, 'u', 'A', '47 minutes', null) is null;
select 'late answers still find their questions', public.open_sitting(:kid, 'u', 'A', '1 day', null)->'paper' = '["old"]';
select 'the next start is a new sitting: new clock, new questions', x->'paper' = '["new"]' and (x->>'at')::timestamptz > now() - interval '1 minute' from public.open_sitting(:kid, 'u', 'A', '47 minutes', '["new"]') x;
insert into public.test_starts (learner_id, unit, form) values (:kid, 'u', 'B');
select 'a clock from before this step has no questions, and none are put in its place', public.open_sitting(:kid, 'u', 'B', '47 minutes', '["new"]')->'paper' = 'null';
reset role;
select 'nobody but the server starts or looks', bool_and(not has_function_privilege(r, 'public.open_sitting(uuid, text, text, interval, jsonb)', 'execute')) from unnest('{anon,authenticated}'::name[]) r;
