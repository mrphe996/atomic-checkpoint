\set mum '''00000000-0000-0000-0000-0000000000a1'''
\set kid '''10000000-0000-0000-0000-0000000000a1'''
\set teen '''00000000-0000-0000-0000-0000000000b1'''
\set teenkid '''10000000-0000-0000-0000-0000000000b1'''
insert into auth.users (id, email, raw_user_meta_data) values (:mum, 'Mai@x.vn', '{"role": "student"}'), (:teen, 'cam@x.vn', '{"role": "student"}'), ('00000000-0000-0000-0000-0000000000c1', 'teacher@x.vn', '{}');
select 'the sign-up function welcomes families, the database only the staff of a school', array_agg(to_email) = '{teacher@x.vn}' from public.email_outbox where kind = 'welcome'; delete from public.email_outbox;
insert into public.profiles (id, display_name, country) values (:mum, 'Trần Thị Mai', 'VN'), (:teen, 'Lê Minh Cam', 'XX');
insert into public.learners (id, user_id, nickname, stage, birth_year, consent_status, country, created_at) values (:kid, :mum, 'An', 4, 2017, 'approved', 'VN', now() - interval '40 days'), (:teenkid, :teen, 'Cam', 9, 2009, 'not_required', 'XX', now() - interval '40 days');
insert into public.consents (parent_id, learner_id, kind, version, given, actor, who) values (:mum, :kid, 'parental_consent', 'v', true, 'parent', 'Trần Thị Mai <mai@x.vn>');

-- the study time counted when the evening job last looked, and a day of study
insert into public.progress (learner_id, unit, state) values (:kid, 'stage14-unit01', '{"time": 1800, "items": {"a": {"done": true}, "b": {"done": true}, "c": {}}}'), (:kid, 'stage14-unit02', '{"time": 300}');
insert into public.report_days values (:kid, 600, now() - interval '20 hours');
insert into public.events (learner_id, name, props, at) select :kid, 'answer', jsonb_build_object('q', 'q' || i, 'unit', 'stage14-unit01', 'ok', true, 'try', 1), now() - interval '2 hours' from generate_series(1, 5) i;

-- nobody is written to every day without a yes that named it
update public.learners set report_weekly = true, parent_email = 'mai@x.vn' where id = :kid;
insert into public.consents (parent_id, learner_id, kind, version, given, actor, who, at) values (:mum, :kid, 'terms', 'v', true, 'parent', 'x', now());
select 'an older yes to the weekly report brings no daily letter', public.queue_daily_reports() = 0;
select 'but the time is counted from there on', secs = 2100 from public.report_days where learner_id = :kid;
update public.report_days set secs = 600, at = now() - interval '20 hours' where learner_id = :kid;
insert into public.consents (parent_id, learner_id, kind, version, given, actor, who) values (:mum, :kid, 'weekly_report', 'v', true, 'parent', 'Trần Thị Mai <mai@x.vn>');
select 'a new yes switches both on', report_weekly and report_daily and parent_email = 'mai@x.vn' from public.learners where id = :kid;
select 'one letter', public.queue_daily_reports() = 1;
select 'to the parent, by name, in English also for a family in Vietnam, with the time of the day', to_email = 'mai@x.vn' and data @> '{"name": "An", "to": "Trần Thị Mai", "self": false, "lang": "en", "trial": true, "mins": 25, "stage": 4, "site": "https://camday.academy"}' and (data ->> 'unsub')::uuid = (select report_token from public.learners where id = :kid) and (data ->> 'until')::timestamptz > (data ->> 'from')::timestamptz from public.email_outbox where kind = 'daily_report';
select 'nothing new since: no second one', public.queue_daily_reports() = 0;
insert into public.events (learner_id, name, props) values (:kid, 'answer', '{"q": "x1"}'), (:kid, 'answer', '{"q": "x1"}'), (:kid, 'answer', '{"q": "x2"}');
update public.report_days set at = now() - interval '1 minute';
select 'two questions are no letter', public.queue_daily_reports() = 0;
insert into public.events (learner_id, name, props) values (:kid, 'video_complete', '{"sec": "1.2"}'); update public.report_days set at = now() - interval '1 minute';
insert into public.email_outbox (learner_id, to_email, kind, subject, data) values (:kid, 'mai@x.vn', 'weekly_report', 'w', '{"name": "Kept"}');
select 'the facts a letter brings itself are kept', data ->> 'name' = 'Kept' and data ->> 'lang' = 'en' from public.email_outbox where kind = 'weekly_report';
select 'on the evening of the weekly report that one is enough', public.queue_daily_reports() = 0;
delete from public.email_outbox where kind = 'weekly_report'; update public.report_days set at = now() - interval '1 minute';
select 'one film watched to its end is a letter', public.queue_daily_reports() = 1;
update public.report_days set at = now() - interval '1 minute'; delete from public.events where learner_id = :kid and name = 'video_complete'; select 'nothing else that evening', public.queue_daily_reports() = 0;
insert into public.attempts (learner_id, unit, form, pct, status, passed, finalised_at) values (:kid, 'pc-mat4-c-p2', 'A', 71, 'final', true, now()); update public.report_days set at = now() - interval '1 minute';
select 'one paper marked is a letter too', public.queue_daily_reports() = 1; delete from public.attempts;
select 'the link in the letter', public.report_daily_off((select report_token from public.learners where id = :kid)); select 'stops the daily ones only', report_weekly and not report_daily from public.learners where id = :kid;
select 'a made-up link stops nothing', not public.report_daily_off(gen_random_uuid());
update public.report_days set at = now() - interval '1 minute'; select 'and no letter comes', public.queue_daily_reports() = 0;
insert into public.consents (parent_id, learner_id, kind, version, given, actor, who) values (:mum, :kid, 'weekly_report', 'v', false, 'account', 'x');
select 'a no stops both and takes back what has not left', (select not report_weekly and not report_daily from public.learners where id = :kid) and not exists (select 1 from public.email_outbox where kind = 'daily_report' and status = 'queued');

-- somebody who starts today, without a count from before; and somebody nobody ever counted
insert into public.progress (learner_id, unit, state) values (:teenkid, 'stage19-unit01', '{"time": 900}'); insert into public.events (learner_id, name, props) select :teenkid, 'answer', jsonb_build_object('q', i) from generate_series(1, 4) i;
update public.learners set report_weekly = true, report_daily = true, parent_email = 'dad@x.vn' where id = :teenkid; insert into public.consents (parent_id, learner_id, kind, version, given, actor, who) values (:teen, :teenkid, 'weekly_report', 'v', true, 'learner', 'x'); update public.learners set parent_email = 'dad@x.vn', report_daily = true where id = :teenkid;
select 'the parent of a learner of 16', public.queue_daily_reports() = 1;
select 'is greeted without a name, and no time is claimed that nobody counted', to_email = 'dad@x.vn' and not data ? 'to' and data -> 'self' = 'false' and data ->> 'lang' = 'en' and coalesce(data -> 'mins', 'null') = 'null' from public.email_outbox where kind = 'daily_report';
delete from public.report_days where learner_id = :teenkid; delete from public.email_outbox; update public.learners set created_at = now() - interval '2 hours' where id = :teenkid;
select 'a new learner gets one at once', public.queue_daily_reports() = 1; select 'and all the time is today''s', (data ->> 'mins')::int = 15 from public.email_outbox; delete from public.email_outbox;

-- the other letters carry their facts
select public.card_grant('t1', :teenkid, '{19, 9}', '12m', 6900, 'US$69', true, 'n') ->> 'granted' = 'true' as x \gset
select 'a payment by card', :'x' and data @> '{"stages": [19, 9], "term": "12m", "amount": "US$69", "self": true, "to": "Lê Minh Cam", "trial": false}' and (data ->> 'ends')::timestamptz > now() + interval '360 days' and body like '%US$69%' from public.email_outbox where kind = 'payment_confirmed';
insert into public.reports (id, kind, learner_id, status) values (77, 'billing', :kid, 'open'); select public.admin_confirm_payment(77, '{14}', '1.078.000đ', '6m') is not null as x \gset
select 'a payment an admin confirmed', data @> '{"stages": [14], "term": "6m", "amount": "1.078.000đ", "self": false, "to": "Trần Thị Mai"}' from public.email_outbox where to_email = 'Mai@x.vn' and kind = 'payment_confirmed';
delete from public.email_outbox; delete from public.enrolments where learner_id = :kid;
select public.bank_auto_confirm('b1', left(replace(:kid, '-', ''), 32), '{14, 4}', 5000000, 980000, 2380000, 10, 'memo', '6m', 30) ->> 'granted' = 'true' as x \gset
select 'a bank transfer', :'x' and data @> '{"stages": [14, 4], "term": "6m", "amount": "5.000.000đ"}' from public.email_outbox where kind = 'payment_confirmed';
delete from public.email_outbox; update public.learners set parent_email = 'mai@x.vn' where id = :kid;
insert into public.attempts (learner_id, unit, form, pct, status, passed, weak) values (:kid, 'stage14-unit01', 'A', 86.67, 'final', true, '{O2}');
select 'a finished unit', data @> '{"unit": "stage14-unit01", "n": 1, "t": "Numbers and the Number System", "pct": 86.67, "weak": ["O2"], "secs": 1800, "done": 2, "name": "An"}' from public.email_outbox where kind = 'unit_complete';
insert into public.attempts (learner_id, unit, form, pct, status, passed) values (:kid, 'stage14-unit02', 'A', 90, 'final', true); select 'also without weak goals', count(*) = 2 and bool_and(data ? 'pct') from public.email_outbox where kind = 'unit_complete';
delete from public.unit_results where unit = 'stage14-unit02'; update public.enrolments set expires_at = now() + interval '20 days' where learner_id = :kid;
select 'a plan that ends', public.plan_reminders() = 1; select 'says the days still open and the courses', (select data @> '{"days": "21", "stages": [4, 14]}' and (data ->> 'left')::int in (19, 20) and (data ->> 'ends')::date - (now() at time zone 'Asia/Ho_Chi_Minh')::date = (data ->> 'left')::int from public.email_outbox where kind = 'plan_ending'); select 'once', public.plan_reminders() = 0;
update public.progress set updated_at = now() - interval '4 days' where learner_id = :kid; update public.learners set report_weekly = true where id = :kid; update public.learners set report_weekly = false where id = :teenkid;
select 'a pause in learning', public.study_nudges() = 1; select 'says how long and where to go on', (select data @> '{"days": 4, "current": {"unit": "stage14-unit02", "n": 2, "t": "Addition and subtraction"}}' from public.email_outbox where kind = 'study_nudge');
select 'what a letter is about never fails for its facts', (select count(*) = 0 from public.email_outbox where learner_id is not null and not data ? 'name');
insert into public.email_outbox (to_email, kind, subject, body) values ('x@x.vn', 'test', 's', 'b'); select 'a letter without a learner stays as it is', data is null from public.email_outbox where kind = 'test';
select 'the evening job runs once a day', count(*) = 1 and max(schedule) = '7 14 * * *' from cron.job where jobname = 'daily-parent-reports';

-- one parent, several children (20270101000100_family_logins.sql): the second child's login name has no mailbox, its letters go to the parent (FAMILY-LOGIN-01)
\set bro '''00000000-0000-0000-0000-0000000000d1'''
insert into auth.users (id, email, raw_app_meta_data) values (:bro, 'minhtb20@home.camday.academy', '{"contact": "mai@x.vn"}'); insert into public.profiles (id, display_name, country) values (:bro, 'Trần Thị Mai', 'VN');
insert into public.learners (user_id, nickname, stage, birth_year, consent_status, country) values (:bro, 'Minh', 1, 2023, 'approved', 'VN'); select 'a child of four has a place', birth_year = 2023 from public.learners where user_id = :bro;
insert into public.consents (parent_id, learner_id, kind, version, given, actor, who) select :bro, id, 'parental_consent', 'v', true, 'parent', 'Trần Thị Mai <mai@x.vn>' from public.learners where user_id = :bro;
select 'the family behind an address', jsonb_path_query_array(public.family_of('MAI@x.vn'), '$[*].login') @> '["mai@x.vn", "minhtb20"]' and jsonb_array_length(public.family_of('mai@x.vn')) = 2;
select 'a login name leads to one child and to the mailbox of the parent', jsonb_array_length(f) = 1 and f -> 0 @> '{"name": "Minh", "to": "mai@x.vn"}' from (select public.family_of('minhtb20@home.camday.academy') f) x;
select 'a stranger has no family here', public.family_of('nobody@x.vn') = '[]'; delete from public.email_outbox;
insert into public.email_outbox (learner_id, to_email, kind, subject) select id, 'Minhtb20@home.camday.academy', 'payment_confirmed', 'p' from public.learners where user_id = :bro;
select 'a letter to the login name goes to the parent, by name', to_email = 'mai@x.vn' and data @> '{"name": "Minh", "to": "Trần Thị Mai", "self": false}' from public.email_outbox where kind = 'payment_confirmed';
insert into public.email_outbox (to_email, kind, subject, status, created_at) values ('minhtb20@home.camday.academy', 'code', 'c', 'sent', now());
select 'a code too', to_email = 'mai@x.vn' from public.email_outbox where subject = 'c';
select 'the page cannot ask who belongs together', not has_function_privilege('authenticated', 'public.family_of(text)', 'execute') and not has_function_privilege('anon', 'public.family_of(text)', 'execute');
select 'the letters the database words itself are in English: ' || f, pg_get_functiondef(('public.' || f)::regproc) !~ 'Xin chào|Chào mừng|khoá học|tài khoản|gói học|tuổi' from unnest(array['admin_confirm_payment', 'bank_auto_confirm', 'card_grant', 'keep_on_close', 'plan_reminders', 'queue_welcome_email', 'turned_16']) f;
delete from public.email_outbox; delete from auth.users where email = 'teacher@x.vn';
select 'the letter about a deleted account: in English, with the time', subject = 'Camday: your account has been deleted' and body ~ '^Hello,\n\nThe Camday account with this address was deleted at \d\d:\d\d on \d\d \w{3} 20\d\d, together' from public.email_outbox where kind = 'account_closed' and to_email = 'teacher@x.vn';
