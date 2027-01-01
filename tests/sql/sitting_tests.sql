-- each line prints "what|t"; sitting.sh fails on "|f", on "|" and on any error
create table public.test_starts (learner_id uuid not null references public.learners (id) on delete cascade, unit text not null, form text not null, started_at timestamptz not null default now(), primary key (learner_id, unit, form));
grant all on public.test_starts to service_role;
\ir ../../supabase/migrations/20261215001300_test_starts_expire.sql
\ir ../../supabase/migrations/20270101000300_sitting_papers.sql
\ir ../../supabase/migrations/20270101000300_sitting_papers.sql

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
reset role;
