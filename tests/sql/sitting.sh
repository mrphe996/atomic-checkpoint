#!/bin/sh
# The questions kept with the clock of a Unit Test (supabase/migrations/20270101000300_sitting_papers.sql) on a throwaway database with only the tables it touches.
# Needs a local Postgres on $PGHOST:$PGPORT.
set -e
DB=sitting_test_$$; HERE="$(dirname "$0")"
createdb "$DB"; trap 'dropdb --if-exists "$DB"' EXIT
for f in 00_supabase_stub family_tables; do psql -q -v ON_ERROR_STOP=1 -d "$DB" -f "$HERE/$f.sql" 2>&1 | grep -v NOTICE || true; done
OUT=$(psql -q -t -A -v ON_ERROR_STOP=1 -d "$DB" -f "$HERE/sitting_tests.sql" 2>&1) || { echo "$OUT"; exit 1; }
echo "$OUT" | sed '/^$/d'
if echo "$OUT" | grep -q '|f\?$'; then echo 'FAILED'; exit 1; fi
echo "$(echo "$OUT" | grep -c '|t$') checks passed"
