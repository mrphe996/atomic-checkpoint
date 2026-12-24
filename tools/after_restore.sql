-- Right after an older copy of the database was put back, before the site opens again:
--   psql "$DATABASE_URL" -v ids='<id>,<id>,…' -f tools/after_restore.sql
-- ids: the accounts closed after the copy was made. Taken from public.closed_accounts if the old database can still be read, else from the letters "closed <id>" in the mailbox privacy@camday.academy.
-- Permissions taken back after the copy are lost with it: every optional purpose goes back to off, and the parents switch on again what they want.
begin;
delete from auth.users where id = any (string_to_array(nullif(:'ids', ''), ',')::uuid[]);
insert into public.consents (parent_id, learner_id, kind, version, given, actor, method)
select coalesce(l.user_id, l.parent_id), l.id, k, 'restore', false, 'account', 'restore' from public.learners l, unnest(array['ai_text', 'ai_photo', 'voice', 'weekly_report', 'leaderboard']) k
where public.may(l.id, k) and coalesce(l.user_id, l.parent_id) is not null;
commit;
