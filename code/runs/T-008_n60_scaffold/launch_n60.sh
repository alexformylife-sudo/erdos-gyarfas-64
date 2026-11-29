#!/usr/bin/env bash
# T-011 launcher. Refuses unless ORCH authorization is present and live
# sha256 values match required_live_sha256 in that file. n=62 is never started.
set -euo pipefail

ROOT=/workspace/erdos64_workspace
SCAF="$ROOT/code/runs/T-008_n60_scaffold"
AUTH="$SCAF/AUTHORIZATION_FROM_ORCH.json"
PY="$ROOT/venv/bin/python"
RUNNER="$SCAF/run_n60_scaffolded.py"
LOGDIR="$SCAF/logs"

if [[ ! -f "$AUTH" ]]; then
  echo "REFUSED: $AUTH is absent." >&2
  echo "ORCH must write AUTHORIZATION_FROM_ORCH.json with from=ORCH, authorization_n60=ALLOW, n=60." >&2
  exit 2
fi

# Structural + live-hash check before nohup (the Python runner repeats it).
"$PY" "$RUNNER" --authorize-file "$AUTH" --dry-check-auth

mkdir -p "$LOGDIR"
nohup "$PY" "$RUNNER" --authorize-file "$AUTH" \
  > "$LOGDIR/n60_stdout.log" 2> "$LOGDIR/n60_stderr.log" &
echo $! > "$LOGDIR/n60.pid"
echo "STARTED pid=$(cat "$LOGDIR/n60.pid") logs=$LOGDIR"
