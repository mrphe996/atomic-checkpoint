#!/bin/sh
# An older copy of the database is put back: accounts closed after the copy must not come back, permissions taken back must stay off (tools/after_restore.sql).
# Needs a local Postgres on $PGHOST:$PGPORT.
set -e
A=restore_a_$$; B=restore_b_$$; HERE="$(dirname "$0")"; createdb "$A"; createdb "$B"; trap 'dropdb --if-exists "$A"; dropdb --if-exists "$B"; rm -f /tmp/restore_$$.*' EXIT
q() { psql -q -t -A -v ON_ERROR_STOP=1 -d "$1" -c "$2"; }
for f in "$HERE/00_supabase_stub.sql" "$HERE/family_tables.sql" "$HERE/../../supabase/migrations/20261224000200_family.sql"; do psql -q -v ON_ERROR_STOP=1 -d "$A" -f "$f" 2>&1 | grep -v NOTICE || true; done
q "$A" "insert into auth.users (id, email) select ('00000000-0000-0000-0000-00000000000' || g)::uuid, 'u' || g || '@x.vn' from generate_series(1, 3) g; insert into public.profiles (id) select id from auth.users;
  insert into public.learners (user_id, nickname, consent_status) select id, email, 'approved' from auth.users;
  insert into public.consents (parent_id, learner_id, kind, version, given, actor) select user_id, id, k, 'v', true, 'parent' from public.learners, unnest(array['parental_consent', 'voice', 'ai_text']) k;"
pg_dump "$A" > /tmp/restore_$$.sql                                   # the copy
q "$A" "delete from auth.users where email = 'u1@x.vn'; insert into public.consents (parent_id, learner_id, kind, version, given, actor) select user_id, id, 'voice', 'v', false, 'account' from public.learners where nickname = 'u2@x.vn';"
q "$A" "select substr(subject, 8) from public.email_outbox where to_email = 'privacy@camday.academy' and kind = 'account_closed'" > /tmp/restore_$$.ids   # the list that is outside the database
psql -q -d "$B" -f /tmp/restore_$$.sql > /dev/null 2>&1               # the crash: only the copy is left
[ "$(q "$B" "select count(*) from auth.users")" = 3 ] || { echo 'FAILED: the copy is not complete'; exit 1; }
psql -q -v ON_ERROR_STOP=1 -v ids="$(paste -sd, /tmp/restore_$$.ids)" -d "$B" -f "$HERE/../../tools/after_restore.sql" > /dev/null
R="$(q "$B" "select (select string_agg(email, ',' order by email) from auth.users) || ' ' || (select count(*) from public.learners l where public.may(l.id, 'voice') or public.may(l.id, 'ai_text')) || ' ' || (select count(*) from public.learners l where public.may(l.id, 'parental_consent')) || ' ' || (select count(*) from public.closed_accounts)")"
[ "$R" = 'u2@x.vn,u3@x.vn 0 2 1' ] && echo 'restore: ok' || { echo "FAILED: $R"; exit 1; }
