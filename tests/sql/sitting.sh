#!/bin/sh
# The questions kept with the clock of a Unit Test (supabase/migrations/20270101000300_sitting_papers.sql, 20270101000400_open_sitting.sql) on a throwaway database with only the tables it touches.
# Needs a local Postgres on $PGHOST:$PGPORT.
set -e
DB=sitting_test_$$; export HERE="$(dirname "$0")"
createdb "$DB"; trap 'dropdb --if-exists "$DB"' EXIT
for f in 00_supabase_stub family_tables; do psql -q -v ON_ERROR_STOP=1 -d "$DB" -f "$HERE/$f.sql" 2>&1 | grep -v NOTICE || true; done
OUT=$(psql -q -t -A -v ON_ERROR_STOP=1 -d "$DB" -f "$HERE/sitting_tests.sql" 2>&1) || { echo "$OUT"; exit 1; }
echo "$OUT" | sed '/^$/d'
if echo "$OUT" | grep -q '|f\?$'; then echo 'FAILED'; exit 1; fi
# two devices start at the same moment with two versions of the questions: the second waits for the first and gets its questions
KID=10000000-0000-0000-0000-0000000000a1; S="select public.open_sitting('$KID'"
psql -q -t -A -d "$DB" -c "begin; $S, 'two', 'A', '47 minutes', '[\"first\"]', 0) is null; select pg_sleep(1); commit;" > /dev/null & sleep .4
TWO=$(psql -q -t -A -d "$DB" -c "$S, 'two', 'A', '47 minutes', '[\"second\"]', 0)->'paper'" -c "select count(*), min(paper::text) from public.test_papers where unit = 'two'" | tr '\n' ' '); wait
[ "$TWO" = '["first"] 1|["first"] ' ] || { echo "two starts at once: $TWO"; exit 1; }
# a late hand-in and a new start on another device at the same moment: one of them wins, whoever is first (AB-RENEW-HANDIN-01)
late() { psql -q -t -A -d "$DB" -c "insert into public.test_starts values ('$KID', '$1', 'A', '2026-12-31 08:00+07') on conflict (learner_id, unit, form) do update set started_at = excluded.started_at"; }
C="select public.close_sitting('2026-12-31 08:00+07', jsonb_build_object('learner_id', '$KID', 'unit', "; R=", 'n', 1, 'form', 'A', 'client_key', 'k', 'answers', '{}'::jsonb, 'per', '{}'::jsonb, 'auto', 30, 'status', 'final', 'overtime', true, 'leaves', 0, 'auto_submitted', false)) is null"
LEFT="select (select count(*) from public.test_starts where unit = '%s') || ' clocks, ' || (select count(*) from public.attempts where unit = '%s') || ' papers'"
late w1; psql -q -t -A -d "$DB" -c "begin; $C 'w1'$R; select pg_sleep(1); commit;" > /dev/null & sleep .4
W1=$(sleep .3; psql -q -t -A -d "$DB" -c "$S, 'w1', 'A', '47 minutes', '[1]', 0)" -c "$(echo "$LEFT" | sed 's/%s/w1/g')" | tr '\n' ' '); wait
[ "$W1" = '{"moved": true} 0 clocks, 1 papers ' ] || { echo "the hand-in first: $W1"; exit 1; }
late w2; psql -q -t -A -d "$DB" -c "begin; $S, 'w2', 'A', '47 minutes', '[1]', 0) is null; select pg_sleep(1); commit;" > /dev/null & sleep .4
W2=$(sleep .3; psql -q -t -A -d "$DB" -c "$C 'w2'$R" -c "$(echo "$LEFT" | sed 's/%s/w2/g')" | tr '\n' ' '); wait
[ "$W2" = 't 1 clocks, 0 papers ' ] || { echo "the new start first: $W2"; exit 1; }
echo "$(echo "$OUT" | grep -c '|t$') checks passed, two starts at once, a hand-in and a start at once"
