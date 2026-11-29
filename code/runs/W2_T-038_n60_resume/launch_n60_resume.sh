#!/usr/bin/env bash
# W2 T-038 resume launcher. Copied from T-020 launch_n60_resume.sh and adapted.
# The T-020 launcher must not be reused in place.
# Refuses unless the W2 authorization file is present, live sha256 values
# match, and launch guards pass (no n=60 already live; no certified candidate).
# n=62 is never started. TIMEOUT is never rewritten as UNSAT.
# Does not modify T-008 / T-020 / T-012 / reports/FINAL_REPORT.md.
# Never signals historical PIDs.
set -euo pipefail

ROOT=/workspace/erdos64_workspace
SCAF="$ROOT/code/runs/W2_T-038_n60_resume"
AUTH="$SCAF/AUTHORIZATION_FROM_ORCH.json"
PY="$ROOT/venv/bin/python"
RUNNER="$SCAF/run_n60_resume.py"
LOGDIR="$SCAF/logs"

if [[ ! -f "$AUTH" ]]; then
  echo "REFUSED: $AUTH is absent." >&2
  exit 2
fi

"$PY" "$RUNNER" --authorize-file "$AUTH" --dry-check-auth >/dev/null
"$PY" "$RUNNER" --authorize-file "$AUTH" --dry-guards

mkdir -p "$LOGDIR" "$SCAF/work"
nohup "$PY" "$RUNNER" --authorize-file "$AUTH" \
  > "$LOGDIR/n60_resume_stdout.log" 2> "$LOGDIR/n60_resume_stderr.log" &
echo $! > "$LOGDIR/n60_resume.pid"
echo "STARTED pid=$(cat "$LOGDIR/n60_resume.pid") logs=$LOGDIR"
