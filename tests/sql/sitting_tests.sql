-- each line prints "what|t"; sitting.sh fails on "|f", on "|" and on any error
create table public.test_starts (learner_id uuid not null references public.learners (id) on delete cascade, unit text not null, form text not null, started_at timestamptz not null default now(), primary key (learner_id, unit, form));
grant all on public.test_starts to service_role;
\ir ../../supabase/migrations/20261215001300_test_starts_expire.sql
drop table public.attempts;
\set init `sed -n '/^create table public.attempts/,/^);/p' "$HERE"/../../supabase/migrations/20261120000100_init.sql`
:init
\set more `grep '^alter table public.attempts add column' "$HERE"/../../supabase/migrations/20261120000900_exams_enrol.sql`
:more
grant all on public.attempts to service_role;
\ir ../../supabase/migrations/20270101000300_sitting_papers.sql
\ir ../../supabase/migrations/20270101000300_sitting_papers.sql
\ir ../../supabase/migrations/20270101000400_open_sitting.sql
\ir ../../supabase/migrations/20270101000400_open_sitting.sql

\set mum '''00000000-0000-0000-0000-0000000000a1'''
\set kid '''10000000-0000-0000-0000-0000000000a1'''
insert into auth.users (id, email) values (:mum, 'mum@x.vn'); insert into public.profiles (id) values (:mum);
insert into public.learners (id, user_id, nickname, stage, parent_email) values (:kid, :mum, 'An', 7, 'mum@x.vn');

select 'nobody but the server reads or writes the keys', bool_and(not has_table_privilege(r, t, p)) from unnest('{anon,authenticated}'::name[]) r, unnest('{public.test_papers,public.attempt_papers}'::text[]) t, unnest('{select,insert,update,delete}'::text[]) p;
select 'not even with a right on the table: no rule lets a row out', bool_and(relrowsecurity) and not exists (select 1 from pg_policies where tablename in ('test_papers', 'attempt_papers')) from pg_class where oid in ('public.test_papers'::regclass, 'public.attempt_papers'::regclass);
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
select 'nothing runs: a look starts nothing', public.open_sitting(:kid, 'u', 'A', '47 minutes', null, 0) is null and (select count(*) = 0 from public.test_starts);
select 'the first start gets its own questions back', public.open_sitting(:kid, 'u', 'A', '47 minutes', '["old"]', 0)->'paper' = '["old"]';
select 'the clock and the questions are written', (select count(*) = 1 from public.test_papers) and (select count(*) = 1 from public.test_starts);
select 'a second one with other questions gets those of the first, and the same clock', public.open_sitting(:kid, 'u', 'A', '47 minutes', '["new"]', 0) = (select jsonb_build_object('at', started_at, 'paper', '["old"]'::jsonb) from public.test_starts);
update public.test_starts set started_at = now() - interval '46 minutes'; select 'the last minutes still belong to it', public.open_sitting(:kid, 'u', 'A', '47 minutes', '["new"]', 0)->'paper' = '["old"]';
update public.test_starts set started_at = now() - interval '48 minutes'; select 'its time is over: a look finds nothing', public.open_sitting(:kid, 'u', 'A', '47 minutes', null, 0) is null;
select 'late answers still find their questions', public.open_sitting(:kid, 'u', 'A', '1 day', null, 0)->'paper' = '["old"]';
select 'the next start is a new sitting: new clock, new questions', x->'paper' = '["new"]' and (x->>'at')::timestamptz > now() - interval '1 minute' from public.open_sitting(:kid, 'u', 'A', '47 minutes', '["new"]', 0) x;
insert into public.test_starts (learner_id, unit, form) values (:kid, 'u', 'B');
select 'a clock from before this step has no questions, and none are put in its place', public.open_sitting(:kid, 'u', 'B', '47 minutes', '["new"]', 0)->'paper' = 'null';
-- the hand-in: the clock goes and the marks come in one step, or neither (AB-RENEW-HANDIN-01)
\set row 'jsonb_build_object(''learner_id'', :kid, ''unit'', ''u'', ''n'', 1, ''form'', ''A'', ''client_key'', ''k1'', ''answers'', ''{"q":"x"}''::jsonb, ''per'', ''{}''::jsonb, ''auto'', 24.5, ''score'', 24.5, ''pct'', 81.67, ''status'', ''final'', ''passed'', true, ''by_obj'', null, ''weak'', ''["O1","O2"]''::jsonb, ''remed'', ''[]''::jsonb, ''finalised_at'', now(), ''started_at'', now(), ''duration_s'', 61, ''overtime'', false, ''leaves'', 2, ''auto_submitted'', true)'
select 'answers of another sitting: nothing is saved and the clock that runs stays', public.close_sitting(now() - interval '1 hour', :row) is null and (select count(*) = 0 from public.attempts) and (select count(*) = 1 from public.test_starts where unit = 'u' and form = 'A');
select 'handed in: every field arrives, with a number and a date of its own', x->>'id' is not null and x->>'created_at' is not null and (x - 'id' - 'created_at' - 'finalised_at' - 'started_at' - 'marked_by') = (:row - 'finalised_at' - 'started_at') from public.close_sitting((select started_at from public.test_starts where unit = 'u' and form = 'A'), :row) x;
select 'the clock and its questions are gone', (select count(*) = 0 from public.test_starts where unit = 'u' and form = 'A') and (select count(*) = 0 from public.test_papers where unit = 'u' and form = 'A') and (select count(*) = 1 from public.attempts);
select 'a second hand-in of the same sitting finds no clock', public.close_sitting(now(), :row) is null and (select count(*) = 1 from public.attempts);
select 'a start that was allowed before this paper came in does not begin', public.open_sitting(:kid, 'u', 'A', '47 minutes', '["new"]', 0) = '{"moved": true}' and (select count(*) = 0 from public.test_starts where unit = 'u' and form = 'A');
select 'one that knows of it does', public.open_sitting(:kid, 'u', 'A', '47 minutes', '["new"]', 1)->'paper' = '["new"]';
-- a written answer waits for a teacher: the questions of that day wait with it (AB-MARKER-REV-01)
select 'a paper that is marked leaves no questions behind', (select count(*) = 0 from public.attempt_papers);
select 'one that waits for a teacher is taken', public.close_sitting((select started_at from public.test_starts where unit = 'u' and form = 'A'), :row || '{"n": 2, "client_key": "k2", "status": "pending"}') is not null;
select 'and keeps its own', (select p.paper = '["new"]' from public.attempt_papers p join public.attempts a on a.id = p.attempt_id where a.n = 2);
delete from public.attempts where n = 2; select 'and they go with it', (select count(*) = 0 from public.attempt_papers);
reset role;
select 'nobody but the server starts, looks or hands in', bool_and(not has_function_privilege(r, f, 'execute')) from unnest('{anon,authenticated}'::name[]) r, unnest('{"public.open_sitting(uuid, text, text, interval, jsonb, int)","public.close_sitting(timestamptz, jsonb)"}'::text[]) f;
