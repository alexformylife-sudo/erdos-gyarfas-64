#!/usr/bin/env bash
# T-045 unit-test launcher. Small graphs only. Does NOT run Exoo g420.
# Does not signal Track PIDs. Cores 6-7 only. AS exactly 900000000.
set -u
ROOT=/workspace/erdos64_workspace
WD="$ROOT/runs/g420_lowmem_exact"
PY="$ROOT/venv/bin/python"
AS=900000000
GUARD_MIB=1500
LOG="$WD/logs"
mkdir -p "$LOG"
ts="$(date '+%F %T %Z')"
mem_kb=$(awk '/MemAvailable:/ {print $2}' /proc/meminfo)
mem_mib=$((mem_kb / 1024))
echo "launch_check_cst=$ts MemAvailable_kB=$mem_kb MemAvailable_MiB=$mem_mib guard_MiB=$GUARD_MIB"
if [ "$mem_mib" -lt "$GUARD_MIB" ]; then
  echo "REFUSED_RAM"
  exit 4
fi
if grep -n "candidates/T-012/exoo_g420" "$WD"/test_lowmem_exact.py "$WD"/lowmem_exact.py 2>/dev/null; then
  echo "REFUSED_G420_PATH_IN_CODE"
  exit 5
fi
export OMP_NUM_THREADS=1
export PYTHONUNBUFFERED=1
cd "$WD"
if command -v /usr/bin/time >/dev/null 2>&1; then
  TIMEBIN=/usr/bin/time
else
  TIMEBIN=time
fi
$TIMEBIN -v taskset -c 6-7 prlimit --as=$AS -- "$PY" -m unittest test_lowmem_exact -v \
  > "$LOG/unittest.stdout.log" 2> "$LOG/unittest.stderr.log"
rc=$?
echo "unittest_rc=$rc"
echo "---- stderr tail ----"
tail -n 50 "$LOG/unittest.stderr.log"
echo "---- stdout tail ----"
tail -n 20 "$LOG/unittest.stdout.log"
exit $rc
