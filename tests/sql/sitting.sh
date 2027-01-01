#!/bin/sh
# The questions kept with the clock of a Unit Test (supabase/migrations/20270101000300_sitting_papers.sql, 20270101000400_open_sitting.sql) on a throwaway database with only the tables it touches.
# Needs a local Postgres on $PGHOST:$PGPORT.
set -e
DB=sitting_test_$$; HERE="$(dirname "$0")"
createdb "$DB"; trap 'dropdb --if-exists "$DB"' EXIT
for f in 00_supabase_stub family_tables; do psql -q -v ON_ERROR_STOP=1 -d "$DB" -f "$HERE/$f.sql" 2>&1 | grep -v NOTICE || true; done
OUT=$(psql -q -t -A -v ON_ERROR_STOP=1 -d "$DB" -f "$HERE/sitting_tests.sql" 2>&1) || { echo "$OUT"; exit 1; }
echo "$OUT" | sed '/^$/d'
if echo "$OUT" | grep -q '|f\?$'; then echo 'FAILED'; exit 1; fi
# two devices start at the same moment with two versions of the questions: the second waits for the first and gets its questions
S="select public.open_sitting('10000000-0000-0000-0000-0000000000a1', 'two', 'A', '47 minutes'"
psql -q -t -A -d "$DB" -c "begin; $S, '[\"first\"]') is null; select pg_sleep(1); commit;" > /dev/null & sleep .4
TWO=$(psql -q -t -A -d "$DB" -c "$S, '[\"second\"]')->'paper'" -c "select count(*), min(paper::text) from public.test_papers where unit = 'two'" | tr '\n' ' '); wait
[ "$TWO" = '["first"] 1|["first"] ' ] || { echo "two starts at once: $TWO"; exit 1; }
echo "$(echo "$OUT" | grep -c '|t$') checks passed, and two starts at once"
