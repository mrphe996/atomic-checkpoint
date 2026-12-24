#!/bin/sh
# The family rules (supabase/migrations/20261224000200_family.sql) on a throwaway database with only the tables they touch.
# Needs a local Postgres on $PGHOST:$PGPORT. (run.sh cannot replay every old migration any more.)
set -e
DB=family_test_$$; HERE="$(dirname "$0")"
createdb "$DB"; trap 'dropdb --if-exists "$DB"' EXIT
for f in "$HERE/00_supabase_stub.sql" "$HERE/family_tables.sql" "$HERE/../../supabase/migrations/20261224000200_family.sql"; do psql -q -v ON_ERROR_STOP=1 -d "$DB" -f "$f" 2>&1 | grep -v NOTICE || true; done
OUT=$(psql -q -t -A -v ON_ERROR_STOP=1 -d "$DB" -f "$HERE/family_tests.sql" 2>&1) || { echo "$OUT"; exit 1; }
echo "$OUT" | sed '/^$/d'
if echo "$OUT" | grep -q '|f$'; then echo 'FAILED'; exit 1; fi
echo "$(echo "$OUT" | grep -c '|t$') checks passed"
