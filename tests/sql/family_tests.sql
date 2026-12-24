-- each line prints "what|t"; family.sh fails on "|f" and on any error
\set mum '''00000000-0000-0000-0000-0000000000a1'''
\set kid '''10000000-0000-0000-0000-0000000000a1'''
\set old '''00000000-0000-0000-0000-0000000000b1'''
\set oldkid '''10000000-0000-0000-0000-0000000000b1'''
\set teen '''00000000-0000-0000-0000-0000000000c1'''
\set teenkid '''10000000-0000-0000-0000-0000000000c1'''
create function pg_temp.fails(q text) returns text language plpgsql as $$ begin execute q; return 'no error'; exception when others then return sqlerrm; end $$;
create function pg_temp.y() returns int language sql as $$ select extract(year from now() at time zone 'Asia/Ho_Chi_Minh')::int $$;
insert into auth.users (id, email, raw_user_meta_data) values (:mum, 'mum@x.vn', '{"display_name":"Mẹ An"}'), (:old, 'child@x.vn', '{}'), (:teen, 'teen@x.vn', '{}');
insert into public.profiles (id) values (:mum), (:old), (:teen);
-- what the sign-up function writes for a 10-year-old registered by mum, an account a child made last month, and a 16-year-old
insert into public.learners (id, user_id, nickname, birth_year, consent_status, report_weekly) values (:kid, :mum, 'An', pg_temp.y() - 10, 'pending', false), (:oldkid, :old, 'Bo', pg_temp.y() - 12, 'not_required', true), (:teenkid, :teen, 'Cam', pg_temp.y() - 16, 'not_required', true);
insert into public.consents (parent_id, learner_id, kind, version, given, actor, who, method)
  select :mum, :kid, k, 'v1', k <> 'voice', 'parent', 'Mẹ An <mum@x.vn>', 'code' from unnest(array['terms', 'privacy', 'parental_consent', 'ai_text', 'voice', 'weekly_report', 'leaderboard']) k;
insert into public.consents (parent_id, learner_id, kind, version, actor) values (:teen, :teenkid, 'age16', 'v1', 'learner');
select 'reports go to the parent who asked for them', parent_email = 'mum@x.vn' and report_weekly from public.learners where id = :kid;
select 'allowing the nickname does not show it yet', not leaderboard_opt_in from public.learners where id = :kid;
select 'a purpose not ticked is off, one never asked too', not public.may(:kid, 'voice') and not public.may(:kid, 'ai_photo') and public.may(:kid, 'ai_text');
select 'who still needs a parent', public.needs_parent(b) and not public.needs_parent(a) and not public.needs_parent(c) from public.learners a, public.learners b, public.learners c where a.id = :kid and b.id = :oldkid and c.id = :teenkid;
insert into public.enrolments (learner_id, stage, status) values (:kid, 7, 'active');

set role authenticated; select set_config('request.jwt.claim.sub', :mum, false) is null as x \gset
select 'waiting for the child: nothing can be saved', pg_temp.fails(format('insert into public.progress values (%L, %L, %L)', :kid, 'u', '{}')) like '%row-level security%';
select 'but the parent sees the course they paid for', count(*) = 1 from public.enrolments;
select 'the child says not yet', not public.child_says(:kid, false, 'v1');
select 'still closed', pg_temp.fails(format('insert into public.progress values (%L, %L, %L)', :kid, 'u', '{}')) like '%row-level security%';
select 'the child says yes', public.child_says(:kid, true, 'v1');
insert into public.progress values (:kid, 'u', '{}');
select 'now it is saved', count(*) = 1 from public.progress;
select 'yes is asked once', pg_temp.fails(format('select public.child_says(%L, true, %L)', :kid, 'v1')) = 'bad_request';
select 'the child cannot switch the microphone on', pg_temp.fails(format('select public.set_choice(%L, %L, true, %L)', :kid, 'voice', 'v1')) = 'parent_first';
select 'the browser cannot write a permission itself', pg_temp.fails(format('insert into public.consents (parent_id, learner_id, kind, version) values (%L, %L, %L, %L)', :mum, :kid, 'voice', 'v1')) like 'permission denied%';
select 'nor make a profile, nor change the year of birth', pg_temp.fails(format('insert into public.learners (parent_id, nickname) values (%L, %L)', :mum, 'Zed')) like 'permission denied%' and pg_temp.fails(format('update public.learners set birth_year = 2005 where id = %L', :kid)) like 'permission denied%';
select 'nor show the nickname past the rules', pg_temp.fails(format('update public.learners set leaderboard_opt_in = true where id = %L', :kid)) like 'permission denied%';
select public.set_choice(:kid, 'child_board', true, 'v1') is null as x \gset
select 'the child''s own switch works once the parent allowed it', leaderboard_opt_in from public.learners where id = :kid;
select 'someone else''s child', pg_temp.fails(format('select public.set_choice(%L, %L, false, %L)', :oldkid, 'voice', 'v1')) = 'not_your_learner';
select 'too young to take over', pg_temp.fails(format('select public.turned_16(%L, %L, %L)', :kid, '{}', 'v1')) = 'bad_request';
reset role;
insert into public.learners (id, parent_id, nickname) values ('10000000-0000-0000-0000-0000000000d1', :old, 'Dan');
insert into public.consents (parent_id, learner_id, kind, version, actor) values (:old, '10000000-0000-0000-0000-0000000000d1', 'leaderboard', 'v1', 'parent');
insert into public.study_friends values (:kid, '10000000-0000-0000-0000-0000000000d1');
insert into public.email_outbox (learner_id, kind, status) values (:kid, 'weekly_report', 'queued'), (:kid, 'payment_confirmed', 'queued');
set role authenticated;
select public.set_choice(:kid, 'leaderboard', false, 'v1') is null as a, public.set_choice(:kid, 'weekly_report', false, 'v1') is null as b \gset
select 'taking it back hides the nickname and stops the reports', not leaderboard_opt_in and not report_weekly and parent_email is null from public.learners where id = :kid;
select 'and the child cannot show it again', pg_temp.fails(format('select public.set_choice(%L, %L, true, %L)', :kid, 'child_board', 'v1')) = 'parent_first';
reset role;
select 'friends gone, waiting report gone, other letters kept', (select count(*) = 0 from public.study_friends) and (select array_agg(kind) = '{payment_confirmed}' from public.email_outbox);

-- 16: before, on and after the mark (only the year is known)
set role authenticated; select set_config('request.jwt.claim.sub', :teen, false) is null as x \gset
select public.set_choice(:teenkid, 'ai_text', true, 'v1') is null as x \gset
select 'from 16 the learner decides alone', count(*) = 1 from public.consents where kind = 'ai_text' and given and actor = 'learner' and who = 'teen@x.vn';
select 'a report needs an address', pg_temp.fails(format('select public.set_choice(%L, %L, true, %L)', :teenkid, 'weekly_report', 'v1')) = 'bad_parent_email';
select public.set_choice(:teenkid, 'weekly_report', true, 'v1', 'Dad@x.vn') is null as x \gset
select 'and goes there', parent_email = 'dad@x.vn' and report_weekly from public.learners where id = :teenkid;
reset role; update public.learners set birth_year = pg_temp.y() - 15 where id = :kid; set role authenticated; select set_config('request.jwt.claim.sub', :mum, false) is null as x \gset
select 'the year before 16: no', pg_temp.fails(format('select public.turned_16(%L, %L, %L)', :kid, '{}', 'v1')) = 'bad_request';
reset role; update public.learners set birth_year = pg_temp.y() - 16 where id = :kid; set role authenticated;
select public.turned_16(:kid, '{ai_text}', 'v1') is null as x \gset
select 'the year of 16: yes, with their own choices', consent_status = 'not_required' and not report_weekly from public.learners where id = :kid;
reset role;
select 'both are told', count(*) = 1 from public.email_outbox where kind = 'age16' and to_email = 'mum@x.vn';
select 'only what the learner ticked stays on', public.may(:kid, 'ai_text') and not public.may(:kid, 'voice') and not public.may(:kid, 'weekly_report');

-- the unsubscribe link
select public.report_unsubscribe(report_token) as x from public.learners where id = :teenkid \gset
select 'the link in a report is logged and stops them', (select not report_weekly and parent_email is null from public.learners where id = :teenkid) and (select method = 'mail link' from public.consents where learner_id = :teenkid order by id desc limit 1);

-- codes
select 'first code', public.code_new('a@x.vn', 'h1') = 'ok';
select 'not twice in a row', public.code_new('a@x.vn', 'h2') = 'wait';
select 'wrong guess', not public.code_check('a@x.vn', 'zz');
select 'right one', public.code_check('a@x.vn', 'h1');
select 'works once', not public.code_check('a@x.vn', 'h1');
update public.email_codes set last_at = now() - interval '1 minute';
select 'a new one', public.code_new('a@x.vn', 'h3') = 'ok';
select public.code_check('a@x.vn', 'x' || g) from generate_series(1, 5) g \g /dev/null
select 'five wrong guesses close it', not public.code_check('a@x.vn', 'h3');
update public.email_codes set last_at = now() - interval '1 minute', sent = 6;
select 'six letters a day', public.code_new('a@x.vn', 'h4') = 'limit';
update public.email_codes set last_at = now() - interval '1 minute', sent = 1; select public.code_new('a@x.vn', 'h5') as x \gset
update public.email_codes set expires_at = now() - interval '1 second';
select 'ten minutes', not public.code_check('a@x.vn', 'h5');

select 'the old invite codes are closed', not has_function_privilege('authenticated', 'public.approve_learner(text)', 'execute');

-- the report by its link: no login, only while the reports are on, and a new link after they were off
insert into auth.users (id, email) values ('00000000-0000-0000-0000-0000000000f1', 'f1@x.vn'); insert into public.profiles (id) values ('00000000-0000-0000-0000-0000000000f1');
insert into public.learners (id, user_id, nickname, consent_status) values ('10000000-0000-0000-0000-0000000000f1', '00000000-0000-0000-0000-0000000000f1', 'Fi', 'approved');
select report_token as tok0 from public.learners where nickname = 'Fi' \gset
set role anon;
select 'reports off: the link shows nothing', public.report_view(:'tok0') is null;
reset role;
insert into public.consents (parent_id, learner_id, kind, version, given, actor, who) values ('00000000-0000-0000-0000-0000000000f1', '10000000-0000-0000-0000-0000000000f1', 'weekly_report', 'v', true, 'parent', 'Mẹ <f1@x.vn>');
select report_token as tok1 from public.learners where nickname = 'Fi' \gset
set role anon;
select 'switched on: a fresh link', public.report_view(:'tok0') is null and public.report_view(:'tok1') ->> 'name' = 'Fi';
select 'a guess shows nothing', public.report_view('00000000-0000-0000-0000-000000000000') is null;
reset role;
select public.report_unsubscribe(:'tok1') as x \gset
set role anon;
select 'and dead once they are off', public.report_view(:'tok1') is null;
reset role;
delete from auth.users where id = '00000000-0000-0000-0000-0000000000f1'; delete from public.closed_accounts where id = '00000000-0000-0000-0000-0000000000f1';

-- orders and closing
insert into public.bank_txns (txn, learner_id, stages, amount, status, note, detail) values ('payos:1', :kid, '{7}', 1100, 'ordered', '6m', '{"buyer":{"name":"Mẹ An"},"base":1000,"vat":100}'), ('payos:2', :kid, '{17}', 1100, 'ordered', '6m', '{"buyer":{"name":"Mẹ An"}}');
update public.enrolments set expires_at = '2027-06-24' where learner_id = :kid;
insert into public.bank_txns (txn, amount, status) values ('sepay:payos:1', 1100, 'received');
update public.learners set stage = 5 where id = :kid;
update public.bank_txns set status = 'granted', learner_id = :kid, stages = '{7}' where txn = 'sepay:payos:1';
select 'the learner''s Stage follows the course that was paid for', stage = 7 from public.learners where id = :kid;
set role authenticated;
select 'the family sees both orders, one paid with its last day', count(*) = 2 and count(paid_at) = 1 and max(ends) = '2027-06-24' from public.my_orders(:kid);
select 'and nobody else''s', count(*) = 0 from public.my_orders(:teenkid);
reset role;
delete from auth.users where id = :mum;
select 'closing removes the child and all learning', (select count(*) = 0 from public.learners where id = :kid) and (select count(*) = 0 from public.progress);
select 'the family gets a letter that it is done; our own list outside the database gets the number, no name', (select count(*) = 1 from public.email_outbox where kind = 'account_closed' and to_email = (select email from public.closed_accounts where id = :mum)) and (select count(*) = 1 and bool_and(subject || body !~* 'an|@') from public.email_outbox where to_email = 'privacy@camday.academy' and subject = 'closed ' || :mum);
select 'keeps the paid order and the permissions for three years', jsonb_array_length(orders) = 2 and jsonb_array_length(consents) > 10 and name = 'Mẹ An' and erase_at > now() + interval '1094 days' from public.closed_accounts where id = :mum;
select 'the open ledger has no name left', count(*) = 0 from public.bank_txns where detail ? 'buyer';
delete from auth.users where id = :teen;
select 'no order: only the permissions', orders is null and consents is not null from public.closed_accounts where id = :teen;

-- the night job
insert into auth.users (id, email) values ('00000000-0000-0000-0000-0000000000e1', 'e1@x.vn'), ('00000000-0000-0000-0000-0000000000e2', 'e2@x.vn'), ('00000000-0000-0000-0000-0000000000e3', 'e3@x.vn'); insert into public.profiles (id) select id from auth.users where email like 'e_@x.vn';
insert into public.learners (id, user_id, nickname, consent_status, created_at) values ('10000000-0000-0000-0000-0000000000e1', '00000000-0000-0000-0000-0000000000e1', 'E1', 'pending', now() - interval '8 days'),
  ('10000000-0000-0000-0000-0000000000e2', '00000000-0000-0000-0000-0000000000e2', 'E2', 'pending', now() - interval '6 days'), ('10000000-0000-0000-0000-0000000000e3', '00000000-0000-0000-0000-0000000000e3', 'E3', 'pending', now() - interval '99 days');
insert into public.progress values ('10000000-0000-0000-0000-0000000000e3', 'u', '{}');
insert into auth.users (id, email) values ('00000000-0000-0000-0000-0000000000e4', 'e4@x.vn'); insert into public.profiles (id) values ('00000000-0000-0000-0000-0000000000e4');
insert into public.learners (id, user_id, nickname, consent_status, created_at) values ('10000000-0000-0000-0000-0000000000e4', '00000000-0000-0000-0000-0000000000e4', 'E4', 'pending', now() - interval '99 days');
insert into public.consents (parent_id, learner_id, kind, version, actor, at) select user_id, id, 'parental_consent', 'v', 'parent', created_at from public.learners where nickname in ('E1', 'E2', 'E3');
update public.closed_accounts set erase_at = now() - interval '1 day' where id = :teen;
select public.tidy_family() is null as x \gset
select 'a waiting profile goes after 7 days, never one with work in it or from before the rules', array_agg(nickname order by nickname) = '{Bo,Dan,E2,E3,E4}' from public.learners;
select 'kept papers go when their time is up', count(*) = 0 from public.closed_accounts where id = :teen;

-- the letters before a plan ends: 21 days and 3 days, once each; a family that had the old 14-day letter gets no second first one
insert into public.enrolments (learner_id, stage, status, term, expires_at) values ('10000000-0000-0000-0000-0000000000e2', 7, 'active', '6m', now() + interval '20 days'), ('10000000-0000-0000-0000-0000000000e3', 8, 'active', '6m', now() + interval '10 days');
insert into public.email_outbox (learner_id, to_email, kind, data) select id, 'e3@x.vn', 'plan_ending', jsonb_build_object('ends', ((now() + interval '10 days') at time zone 'Asia/Ho_Chi_Minh')::date::text, 'days', '14') from public.learners where nickname = 'E3';
select 'one letter', public.plan_reminders() = 1;
select 'the one 21 days before', count(*) = 1 from public.email_outbox where to_email = 'e2@x.vn' and kind = 'plan_ending' and data ->> 'days' = '21';
select 'only once', public.plan_reminders() = 0;
