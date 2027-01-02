#!/bin/sh
# Who gets a letter and what stands in it (supabase/migrations/20261229000400_letters.sql) on a throwaway database with only the tables it touches.
# The functions it changes come from the migrations that made them, so a change there that breaks the letters shows here. Needs a local Postgres on $PGHOST:$PGPORT.
set -e
DB=letters_test_$$; HERE="$(dirname "$0")"; M="$HERE/../../supabase/migrations"
createdb "$DB"; trap 'dropdb --if-exists "$DB"' EXIT
fn() { awk -v f="create or replace function public.$2(" 'index($0, f) { p = 1 } p { print } p && /\$\$;[ ]*$/ { exit }' "$M/$1"; }   # one function out of a migration
{ cat "$HERE/00_supabase_stub.sql" "$HERE/family_tables.sql" "$M/20261224000200_family.sql" "$HERE/letters_tables.sql"
  fn 20261213000100_parent_reports.sql report_to; fn 20261213000100_parent_reports.sql report_lang; fn 20261214000100_plan_terms.sql admin_confirm_payment; fn 20261214000300_sepay_plans.sql bank_auto_confirm
  fn 20261215000300_card_grant.sql card_grant; fn 20261215000700_study_nudges.sql study_nudges; fn 20261229000200_papers_are_no_units.sql record_first_pass; fn 20261214000400_welcome_learner_accounts.sql queue_welcome_email
  echo "create trigger attempts_first_pass after insert or update on public.attempts for each row execute function public.record_first_pass(); create trigger queue_welcome_email after insert on auth.users for each row execute function public.queue_welcome_email();"
  cat "$M/20261229000400_letters.sql" "$M/20261229000400_letters.sql" "$M/20270101000100_family_logins.sql" "$M/20270101000100_family_logins.sql" "$M/20270103000100_letters_in_english.sql" "$M/20270103000100_letters_in_english.sql"; } > "/tmp/$DB.sql"   # twice: it may run again on a database that has it
psql -q -v ON_ERROR_STOP=1 -d "$DB" -f "/tmp/$DB.sql" 2>&1 | grep -v 'NOTICE\|^ *$' || true; rm -f "/tmp/$DB.sql"
OUT=$(psql -q -t -A -v ON_ERROR_STOP=1 -d "$DB" -f "$HERE/letters_tests.sql" 2>&1) || { echo "$OUT"; exit 1; }
echo "$OUT" | sed '/^$/d'
if echo "$OUT" | grep -q '|f\?$'; then echo 'FAILED'; exit 1; fi
echo "$(echo "$OUT" | grep -c '|t$') checks passed"
