#!/bin/sh
# A late save never goes over a newer one (supabase/migrations/20270102000100_progress_newer.sql), on a throwaway database with only the tables it touches.
# Needs a local Postgres on $PGHOST:$PGPORT.
set -e
DB=progress_test_$$; HERE="$(dirname "$0")"; M="$HERE/../../supabase/migrations/20270102000100_progress_newer.sql"
createdb "$DB"; trap 'dropdb --if-exists "$DB"' EXIT
sql() { psql -q -t -A -v ON_ERROR_STOP=1 -d "$DB" "$@"; }
for f in "$HERE/00_supabase_stub.sql" "$HERE/family_tables.sql"; do sql -f "$f" > /dev/null 2>&1 || true; done
sql -c "drop table if exists public.progress" -c "$(sed -n '/^create table public.progress/,/^);/p' "$HERE"/../../supabase/migrations/20261120000100_init.sql)"
sql -f "$M"; sql -f "$M"   # twice: it may run again
KID=$(sql -c "insert into auth.users (id, email) values ('00000000-0000-0000-0000-0000000000a1', 'mum@x.vn'); insert into public.profiles (id) values ('00000000-0000-0000-0000-0000000000a1'); insert into public.learners (id, user_id, nickname, stage, parent_email) values ('10000000-0000-0000-0000-0000000000a1', '00000000-0000-0000-0000-0000000000a1', 'An', 7, 'mum@x.vn') returning id")
save() { echo "insert into public.progress (learner_id, unit, state) values ('$KID', '$1', '$2') on conflict (learner_id, unit) do update set state = excluded.state, updated_at = excluded.updated_at;"; }   # as the page does it through the API
see() { sql -c "select state ->> 'n' from public.progress where unit = '$1'"; }
bad=0; n=0; check() { n=$((n + 1)); if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1: $2, wanted $3"; bad=1; fi; }
sql -c "$(save u '{"n": 1, "ts": 10}')" -c "$(save u '{"n": 2, "ts": 20}')"; check 'a newer save is taken' "$(see u)" 2
sql -c "$(save u '{"n": 1, "ts": 10}')"; check 'an older one that comes late is not' "$(see u)" 2
sql -c "$(save u '{"n": 3, "ts": 20}')"; check 'the same number again is taken' "$(see u)" 3
sql -c "$(save u '{"n": 4}')"; check 'a record without a number is taken' "$(see u)" 4
sql -c "$(save w '{"n": 1}')" -c "$(save w '{"n": 2}')"; check 'the word book and the cards have none' "$(see w)" 2
sql -c "$(save x '{"n": 1, "ts": "later"}')" -c "$(save x '{"n": 2, "ts": 5}')"; check 'a number that is none stops nothing' "$(see x)" 2
sql -c "$(save v '{"n": 1, "ts": 1}')"; sql -c "begin; $(save v '{"n": 3, "ts": 30}') select pg_sleep(1); commit;" > /dev/null & sleep .4
sql -c "$(save v '{"n": 2, "ts": 20}')"; wait; check 'two at the same moment: the newer one stays' "$(see v)" 3
[ $bad = 0 ] && echo "$n checks passed"
