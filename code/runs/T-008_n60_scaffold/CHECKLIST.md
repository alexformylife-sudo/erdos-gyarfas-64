# T-008 n=60 nohup scaffold (prepared, not launched)

This directory is a launch kit only. T-008 did **not** start n=60 or n=62.

## Do not launch until all of the following are true

1. VERIFIER has reviewed `gold_accept.py` and the cubic-bipartite encoding (queued as T-007).
2. ORCH writes an explicit authorization file at
   `AUTHORIZATION_FROM_ORCH.json` with `"from": "ORCH"`, `"authorization_n60": "ALLOW"`, and `"n": 60`.
   EXPERIMENTER must not invent this file.
3. Confirm sha256 still match the manifest:
   - encoder `cubic_bipartite_cegar.py`
   - wrapper `gold_accept.py`
   - gold `verifiers/independent_eg_verifier.py`
4. Re-read the wall timeout in the manifest. Template value is 43200 seconds (12 hours) and may be changed by ORCH.
5. Proof wiring: a bound-producing UNSAT still needs CEGAR proof export (not yet in the encoder). Small-n `with_proof` works; see T-008 smoke.
6. Call `launch_n60.sh` only after (1)–(5). The script refuses without the authorization file.

## Honesty rules (unchanged)

- Wall-clock expiry, `solve_limited` returning `None`, a killed process, or gold ERROR/disagreement is `TIMEOUT` / `INCONCLUSIVE`, never `UNSAT`.
- Do not pass `time_limit` to `Cadical195.solve()`.
- Do not use `interrupt()` (NotImplementedError on this build).
- Do not use `conf_budget(0)` as a timeout; it behaved like unlimited in the PHP(8,7) probe.
- Do not pass the encoder CLI default `--gold-sat-time-limit 10`. The scaffold runner imports `run_cegar` and sets `gold_sat_time_limit_sec=None`.
- Do not hard-wire C2 refinements, C4 equality, or Ducoffe’s strict >2/3.
- A certified candidate must be frozen under `candidates/` and reported as `CANDIDATE_COUNTEREXAMPLE` / P0, not as a refutation.

## Timeout recipe that was empirically tested in T-008

- Working wall-clock bound: run the solver in a child process; on `subprocess.TimeoutExpired`, classify `TIMEOUT`.
- Working conflict budget: `solve_limited()` + `conf_budget(N)` for `N > 0`. A `None` return is `TIMEOUT`.
- Not working: `solve(time_limit=...)`, `interrupt()`, `clear_interrupt()`, `prop_budget()`.

## Commands (after authorization only)

See `manifest_template.json` field `exact_command_after_authorization`, or run `./launch_n60.sh`.
A refusal test (no authorization file present) should exit 2 and start no solver.
