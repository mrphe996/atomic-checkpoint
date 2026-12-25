#!/usr/bin/env bash
# Every test once and one summary: the scripts first, then the page tests, two at a time.   bash tests/run_all.sh [tests/e2e_ui.py …]
# PORT=8775: the server of this copy (default 8765; started when none answers). LOGS=<folder>. JOBS=1: one page test at a time, when others use the slots too. PHONE=1 goes through to the tests that know it. Exit 1 when something is red.
# At most two browsers run on one machine: everybody shares the slots /tmp/browser-slot-1 and -2. "Page crashed" is a lack of memory, not a fault: tried once more.
# No faults, and why:
#   e2e_video              skips itself: the lesson films are in the media bucket, not in git
#   align_*, pc-*, pc_*    need content/private; the Progress Check pages (e2e_pc_*) need web/content/demo: both git-ignored, copy them from a machine that has them
#   not run: check_books (private sources), check_esl_s6-s9 (licensed recordings), tests/sql (a Postgres), ui_sweep (takes pictures, no verdict)
cd "$(dirname "$0")/.." || exit 1
export P=${PORT:-8765} L=${LOGS:-/tmp/camday-tests-${PORT:-8765}}; mkdir -p "$L"
one() {
  local name log slot run=node r; name=$(basename "$1"); log=$L/$name.log; [[ $1 == *.py ]] && run=python3
  if [[ $name == e2e* ]]; then for k in 1 2; do exec 9>/tmp/browser-slot-$k; flock -n 9 && slot=$k && break; done
    # both taken: stand in the shorter line. Who only looks now and then never gets in while others wait
    [ "$slot" ] || { k=$(for i in 1 2; do echo "$(lslocks -o MODE,PATH | grep -c "\*.*slot-$i\$") $i"; done | sort -n | head -1 | cut -d' ' -f2); exec 9>/tmp/browser-slot-$k; flock 9; }; fi
  for _ in 1 2; do BASE=http://localhost:$P/ timeout 2400 $run "$1" >"$log" 2>&1 9>&-; r=$?; grep -qE 'Target crashed|Page crashed' "$log" || break; done
  exec 9>&-
  if grep -q '^skipped' "$log"; then echo "skip $name · $(grep -m1 '^skipped' "$log" | cut -c1-140)"
  elif [ $r = 0 ] && ! grep -qE '^(FAIL|not ok)' "$log"; then echo "ok   $name · $(grep -hoE '[0-9]+ ?(/|of) ?[0-9]+ passed' "$log" | tail -1)"
  else echo "RED  $name (exit $r) · $(grep -E '^(FAIL|not ok)|Error: ' "$log" | head -3 | cut -c1-160 | paste -sd'|')"; fi
}
export -f one
[ $# -gt 0 ] || set -- tests/*.test.mjs tests/test_*.mjs tests/stop_answers.mjs tests/*_test.py tests/*.test.py tests/check_maths_video.py tests/check_sci_video.py tests/check_qfigs_reserve.py tests/eou_check.py tests/e2e*.py
pick() { printf '%s\n' "${all[@]}" | grep "$@"; }; all=("$@"); up() { curl -s -o /dev/null -m 5 "localhost:$P/"; }
if pick -q e2e && ! up; then [ -f web/config.js ] || node tools/write-config.mjs >/dev/null; PORT=$P node tools/dev-server.mjs >"$L/server.log" 2>&1 & trap "kill $! 2>/dev/null" EXIT; sleep 2; up || { echo "no server on $P, see $L/server.log"; exit 1; }; fi
{ pick -v e2e | xargs -r -I{} bash -c 'one {}'
  pick e2e | grep -vE 'e2e_(appcard|pc_english|pc_types)' | xargs -r -P "${JOBS:-2}" -I{} bash -c 'one {}'
  pick -E 'e2e_(appcard|pc_english|pc_types)' | xargs -r -I{} bash -c 'one {}'   # these write files of the site for a moment (config, a test paper): alone
} | tee "$L/summary.txt"
echo "== $(grep -c '^ok' "$L/summary.txt") ok, $(grep -c '^skip' "$L/summary.txt") skipped, $(grep -c '^RED' "$L/summary.txt") red · logs in $L"; ! grep '^RED' "$L/summary.txt"
