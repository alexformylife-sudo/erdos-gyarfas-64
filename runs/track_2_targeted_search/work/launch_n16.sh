#!/usr/bin/env bash
set -euo pipefail
ROOT=/workspace/erdos64_workspace
T2=$ROOT/runs/track_2_targeted_search
PY=$ROOT/venv/bin/python
HARD_END=$(date -d "2026-11-30 10:00:00" +%s)
NOW=$(date +%s)
WALL=$((HARD_END - NOW))
if [ "$WALL" -lt 30 ]; then echo "REFUSE wall too small $WALL"; exit 3; fi
MEMA=$(awk '/MemAvailable:/ {print int($2/1024)}' /proc/meminfo)
if [ "$MEMA" -lt 1200 ]; then echo "REFUSE MemAvailable ${MEMA}MiB < 1200"; exit 3; fi
# refuse if any n=60 already live besides T-038 is not our job; we must not start n=60.
# Direction A n=16 only.
cd "$T2"
echo "wall=$WALL mema_mib=$MEMA start=$(date '+%F %T %Z')" | tee "$T2/logs/launch_n16.meta"
nohup taskset -c 2-3 prlimit --as=900000000 -- \
  "$PY" "$T2/work/general_n16_cegar.py" \
    --n 16 --timeout-sec "$WALL" --seed 0 \
    --workdir "$T2/work" \
    --json-out "$T2/work/n16_cegar_result.json" \
  > "$T2/logs/n16_cegar.stdout.log" 2> "$T2/logs/n16_cegar.stderr.log" &
echo $! > "$T2/logs/n16_cegar.pid"
echo STARTED pid=$(cat "$T2/logs/n16_cegar.pid") wall=$WALL
