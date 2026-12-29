-- each line prints "what|t"; move_on.sh fails on "|f", on "|" and on any error
create schema private; create table private.app_secrets (name text primary key, value text); insert into private.app_secrets values ('mock_payments', 'on');
create table public.testers (learner_id uuid primary key);
create table public.stage_units (stage int not null, unit text not null, title text not null, free_sections text[] not null default '{3.1}', primary key (stage, unit));
create table public.unit_results (learner_id uuid, unit text, stage int, first_pass_pct numeric, attempt_id bigint, primary key (learner_id, unit));
create table public.notifications (id bigserial primary key, parent_id uuid, learner_id uuid, kind text, title text, body text);
alter table public.attempts add unit text, add form text, add status text, add passed boolean, add pct numeric;
alter table public.progress add updated_at timestamptz default now();
-- the list as it stood on 28 Dec: Science 9 and Mathematics 9 whole, English 9 and 6 with six old units
insert into public.stage_units (stage, unit, title) select s, 'stage' || s || '-unit' || lpad(n::text, 2, '0'), 'Unit ' || n from (values (9, 14), (19, 15), (8, 14), (29, 6), (26, 6)) v(s, c), generate_series(1, c) n;

\ir ../../supabase/migrations/20261229000100_move_on_counts.sql
\ir ../../supabase/migrations/20261229000100_move_on_counts.sql
\ir ../../supabase/migrations/20261229000200_papers_are_no_units.sql
create trigger attempts_first_pass after insert or update of status on public.attempts for each row execute function public.record_first_pass();

\set mum '''00000000-0000-0000-0000-0000000000a1'''
\set kid '''10000000-0000-0000-0000-0000000000a1'''
insert into auth.users (id, email) values (:mum, 'mum@x.vn'); insert into public.profiles (id) values (:mum);
insert into public.learners (id, user_id, nickname, stage, parent_email) values (:kid, :mum, 'An', 9, 'mum@x.vn');
create function pg_temp.pass(p text, a int, b int) returns void language sql as $$ insert into public.unit_results (learner_id, unit) select '10000000-0000-0000-0000-0000000000a1', p || lpad(n::text, 2, '0') from generate_series(a, b) n on conflict do nothing $$;

select 'English 6-9: nine units with the names of the course', (select count(*) = 36 from public.stage_units where stage between 26 and 29) and (select title = 'Tourism' from public.stage_units where unit = 'stage29-unit03') and (select title = 'Nature''s Power' from public.stage_units where unit = 'stage26-unit07');
select 'nothing bought yet: any Stage', public.may_open_level(:kid, 9) and public.may_open_level(:kid, 3);
insert into public.enrolments (learner_id, stage, status) values (:kid, 9, 'active'), (:kid, 29, 'active');
select 'another subject of the same Stage', public.may_open_level(:kid, 9);
select 'another Stage at the start', not public.may_open_level(:kid, 8);
select pg_temp.pass('stage29-unit', 1, 9) is null as x \gset
select 'every test of one subject is not 70 % of two', not public.may_open_level(:kid, 8);
select pg_temp.pass('stage9-unit', 1, 7) is null as x \gset
select '16 of 23 is under 70 %', not public.may_open_level(:kid, 8);
select pg_temp.pass('stage9-unit', 8, 8) is null as x \gset
select '17 of 23 is enough', public.may_open_level(:kid, 8);
insert into public.enrolments (learner_id, stage, status) values (:kid, 19, 'expired');
select 'a course that has ended is not counted, as on the page', public.may_open_level(:kid, 8);
update public.enrolments set status = 'active' where stage = 19;
select 'with a third open subject there is more to do', not public.may_open_level(:kid, 8);
insert into public.testers values (:kid); select 'staff open any Stage', public.may_open_level(:kid, 8); delete from public.testers;
update public.enrolments set status = 'expired'; select 'every plan has ended: any Stage', public.may_open_level(:kid, 8);
update public.enrolments set status = 'active'; delete from public.enrolments where stage = 19;

-- the test checkout asks the same question
create function pg_temp.fails(q text) returns text language plpgsql as $$ begin execute q; return 'no error'; exception when others then return sqlerrm; end $$;
select set_config('request.jwt.claim.sub', :mum, false) is null as x \gset
delete from public.unit_results where unit = 'stage9-unit08';
select 'test checkout: locked, and nothing is changed', pg_temp.fails(format('select public.enrol_stage(%L, 8)', :kid)) like 'stage locked%' and (select stage = 9 from public.learners) and not exists (select 1 from public.enrolments where stage = 8);
select pg_temp.pass('stage9-unit', 8, 8) is null as x \gset
select 'test checkout: open', public.enrol_stage(:kid, 8) = 'ok';
select 'and the learner moves on', (select stage = 8 from public.learners) and exists (select 1 from public.enrolments where stage = 8);
select 'who may ask', not has_function_privilege('anon', 'public.may_open_level(uuid, int)', 'execute') and not has_function_privilege('authenticated', 'public.may_open_level(uuid, int)', 'execute') and has_function_privilege('service_role', 'public.may_open_level(uuid, int)', 'execute')
  and has_function_privilege('authenticated', 'public.enrol_stage(uuid, int, text)', 'execute') and not has_function_privilege('anon', 'public.enrol_stage(uuid, int, text)', 'execute')
  and not has_function_privilege('authenticated', 'public.admin_progress_of(uuid)', 'execute') and not has_function_privilege('authenticated', 'public.level_tests_pct(uuid, int)', 'execute');

-- the admin page: what counts and what was done
insert into public.progress (learner_id, unit, state) values (:kid, 'stage29-unit01', '{"items": {"e9u01s1r01": {"done": true}, "e9u01s1p01": {"done": true}, "e9u01s1a01": {"tries": 1}, "e9u01s1m01": {"done": true}, "e9u01s1e01": {"done": true}}}'),
  (:kid, 'stage21-unit01', '{"items": {"e1u01s0g01": {"done": true}, "e1u01s0w01": {"done": true}}}'), (:kid, 'stage16-unit01', '{"items": {"m6u01s1e01": {"done": true}}}'), (:kid, 'plan', '{}');
select 'done counts every question, counted only those of the 70 %', string_agg(x ->> 'unit' || ' ' || (x ->> 'done') || ' ' || (x ->> 'counted'), ', ') = 'plan 0 0, stage16-unit01 1 1, stage21-unit01 2 1, stage29-unit01 4 2' from jsonb_array_elements(public.admin_progress_of(:kid)) x;

-- the letter to the parent names the unit and the course as the site does
delete from public.unit_results; delete from public.email_outbox;
insert into public.attempts (learner_id, unit, form, status, passed, pct) values (:kid, 'stage29-unit03', 'A', 'final', true, 80), (:kid, 'stage19-unit02', 'A', 'final', true, 90), (:kid, 'stage26-unit07', 'A', 'final', true, 75), (:kid, 'stage9-unit01', 'A', 'final', true, 75.25);
select 'letter, English', subject = 'An has finished Unit 3: Tourism on Camday' and body like 'Hello,' || E'\n\n' || 'An has just finished Unit 3 (Tourism) of Cambridge Lower Secondary English (ESL) Stage 9 on Camday, passing the Unit Test with 80.0\%.%' and body like '%The Camday teaching team' and body not like '%Atomic%' from public.email_outbox where subject like '%Tourism%';
select 'letter, Mathematics, Science and Primary English', (select count(*) = 1 from public.email_outbox where body like '% (Unit 2) of Cambridge Lower Secondary Mathematics Stage 9 on Camday%') and (select count(*) = 1 from public.email_outbox where body like '% (Unit 1) of Cambridge Lower Secondary Science Stage 9 on Camday%')
  and (select count(*) = 1 from public.email_outbox where body like '% (Nature''s Power) of Cambridge Primary English (ESL) Stage 6 on Camday%');
insert into public.attempts (learner_id, unit, form, status, passed, pct) values (:kid, 'stage29-unit03', 'B', 'final', true, 95), (:kid, 'stage9-final', '01', 'final', true, 75);
select 'one letter for each unit, none for an exam', count(*) = 4 from public.email_outbox;
select 'the first pass is kept', first_pass_pct = 80 from public.unit_results where unit = 'stage29-unit03';
select 'a note on the page for every paper', count(*) = 6 from public.notifications where kind = 'test_passed';

-- a paper of Progress Check or Checkpoint is no unit (PAPER-UNIT-01)
create table if not exists public.pc_papers (id text primary key, title text); insert into public.pc_papers values ('cp6-mat-a-p1', 'Checkpoint Mathematics · Stage 6 · Set A · Paper 1');
insert into public.attempts (learner_id, unit, form, status, passed, pct) values (:kid, 'pc-cp6-mat-a-p1', '1', 'final', true, 80), (:kid, 'pc-gone', '1', 'final', true, 60), (:kid, 'ch-inter', '03', 'final', true, 70), (:kid, 'stage9-cp', '02', 'final', true, 70);
select 'no finished unit and no letter for a paper', (select count(*) = 4 from public.email_outbox) and (select count(*) = 4 from public.unit_results);
select 'the note names the paper', (select count(*) = 4 from public.notifications where title in ('Checkpoint Mathematics · Stage 6 · Set A · Paper 1: marked', 'Practice paper: marked', 'Maths Challenge paper 03 marked', 'Checkpoint practice paper 02 marked'));
