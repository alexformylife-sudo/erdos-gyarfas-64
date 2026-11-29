#!/usr/bin/env bash
# T-020 resume launcher. Refuses unless the T-020 authorization file is
# present, live sha256 values match, and launch guards pass (T-011 no
# longer running; no certified candidate; no concurrent second n=60).
# n=62 is never started. TIMEOUT is never rewritten as UNSAT.
# Do not run this script while T-011 or a competing T-012 gold job
# should be left alone *and* T-011 is still alive: the runner will refuse.
set -euo pipefail

ROOT=/workspace/erdos64_workspace
SCAF="$ROOT/code/runs/T-020_n60_resume"
AUTH="$SCAF/AUTHORIZATION_FOR_RESUME.json"
PY="$ROOT/venv/bin/python"
RUNNER="$SCAF/run_n60_resume.py"
LOGDIR="$SCAF/logs"

if [[ ! -f "$AUTH" ]]; then
  echo "REFUSED: $AUTH is absent." >&2
  exit 2
fi

# Structural + live-hash check, then launch guards (must not start if T-011 is live).
"$PY" "$RUNNER" --authorize-file "$AUTH" --dry-check-auth >/dev/null
"$PY" "$RUNNER" --authorize-file "$AUTH" --dry-guards

mkdir -p "$LOGDIR"
nohup "$PY" "$RUNNER" --authorize-file "$AUTH" \
  > "$LOGDIR/n60_resume_stdout.log" 2> "$LOGDIR/n60_resume_stderr.log" &
echo $! > "$LOGDIR/n60_resume.pid"
echo "STARTED pid=$(cat "$LOGDIR/n60_resume.pid") logs=$LOGDIR"
