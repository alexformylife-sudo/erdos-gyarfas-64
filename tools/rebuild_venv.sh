#!/usr/bin/env bash
# Rebuild the workspace venv after a box refresh. Does not change pinned
# solver/verifier sources. Pins: python-sat==1.9.dev25 (Cadical195).
set -euo pipefail
ROOT=/workspace/erdos64_workspace
python3 -m venv "$ROOT/venv"
"$ROOT/venv/bin/pip" install -U pip setuptools wheel
if [[ -f "$ROOT/tools/venv_requirements_freeze.txt" ]]; then
  "$ROOT/venv/bin/pip" install -r "$ROOT/tools/venv_requirements_freeze.txt"
else
  "$ROOT/venv/bin/pip" install 'python-sat==1.9.dev25' networkx numpy
fi
"$ROOT/venv/bin/python" -c "from pysat.solvers import Cadical195; print('Cadical195 OK', Cadical195)"
