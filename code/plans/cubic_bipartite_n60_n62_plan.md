# Cubic bipartite n=60 / n=62 search plan (T-004)

Status: plan only. This task does **not** start n=60 or n=62 solving.
Authorization from ORCH is required before any long run. Jobs expected to
exceed 10 minutes must be started with `nohup` and must record PID plus
logs under `code/runs/`.

## Target

Search the class of simple 3-regular bipartite graphs on 60 and 62 vertices
for a graph with no simple cycle of length 4, 8, 16 or 32 (64 is already
larger than n). A SAT model that the gold verifier certifies would be frozen
as `CANDIDATE_COUNTEREXAMPLE` (not a declared refutation). A complete solver
`UNSAT` (never a timeout) would be a computational zero at that order, and
would still need a proof log plus VERIFIER/REFEREE review before it can be
treated as a bound.

## What is and is not locked

- Locked (classical, still author-reported computer search without
  certificates in the paper): general δ≥3 has n≤15; cubic has n≤28.
- Tranquilli, arXiv:2608.02675: every simple cubic bipartite graph on at
  most 58 vertices has a C4, C8 or C16, hence CE≥60. Claim status
  `PREPRINT_CLAIM`. The Moore-bound reduction is stated as valid below 62,
  so n=60 is inside that range and n=62 sits just outside.
- sallerk, official forum 2026-08-31: exhaustive generation through n=62
  with no survivor, CE≥64. Claim status `FORUM_CLAIM`. The author flags the
  generator as the weak point. Do not lock ≥64 from this claim.
- Ducoffe–Dumitru bipartite n≤66 and cubic n≤48 are also `PREPRINT_CLAIM`.
  A cubic-bipartite result does not lift to non-cubic bipartite graphs.

An independent certified zero at n=60 would reproduce/extend Tranquilli's
preprint into the first even order he claims is open as a raw search
(`implied_ce_order_lower_bound=60`). A certified zero at both 60 and 62
would reach the forum claim's next implied bound (64) without locking it
until certificates pass VERIFIER. A certified survivor would refute the
forum claim (and, at n=60, the preprint lower bound) and must be frozen
immediately.

## Encoding (already implemented for small-n smoke)

File: `code/cubic_bipartite_cegar.py`.

1. Fix the bipartition as Left `{0,...,n/2-1}` and Right `{n/2,...,n-1}`.
   Every cubic bipartite graph has equal part sizes, so this labeling is
   existence-lossless.
2. One Boolean variable per Left–Right possible edge; each vertex has
   degree exactly 3 (k-mtotalizer cardinality).
3. Optional explicit C4-forbidding clauses: every bipartite C4 is a 2×2
   biclique. Cheap at n=62 (`C(31,2)^2 ≈ 2.16e5` clauses).
4. C8 / C16 / C32 are *not* enumerated up front (too many 4+4 tuples).
   They are cut by CEGAR: each SAT model is sent to
   `verifiers/independent_eg_verifier.py` via `code/gold_accept.py`. A
   validated 2^k cycle adds the clause “at least one of these cycle edges
   is absent”.
5. Optional existence-lossless symmetry break `--sb-pin-n0`: permute Right
   so that N(0) = {n/2, n/2+1, n/2+2}. No further lex-leader or SMS
   breaking is enabled. Any stronger breaking needs a written losslessness
   argument and REFEREE review before an `UNSAT` may be submitted as a bound.

## Acceptance and honesty rules

- The only acceptance oracle is the gold verifier (sha256 must match the
  VERIFIER/ORCH receipt). `cycle_detect.py` is not used for acceptance.
- `TIMEOUT`, `ERROR`, interrupt, `solve() is None`, hitting `--max-models`,
  or dual-algorithm disagreement is `INCONCLUSIVE`, never `UNSAT`.
- `CERTIFIED_CANDIDATE` is only the gold verifier’s
  `is_candidate_counterexample=True`.
- If a candidate appears: freeze the edge list under
  `candidates/candidate_counterexample_*.json` and
  `code/runs/`, report `claim_level=CANDIDATE_COUNTEREXAMPLE`, priority P0,
  and do not announce that the conjecture is refuted.

## Proposed n=60 / n=62 run protocol (after authorization)

1. Reproduce a published small zero first (already started in T-004: n=6,8,10,12
   with C4 forbidden should be complete `UNSAT`; n=14 with C4 forbidden
   should yield a Heawood-type model that the gold verifier rejects for C8).
2. Enable `--sb-pin-n0` plus explicit `--forbid-c4`. Keep a second, slower
   confirmation configuration without `--sb-pin-n0` only if the first returns
   `UNSAT` and we need an independent encoding check.
3. Turn on CaDiCaL proof logging (`with_proof=True` / DRAT) before any
   bound-producing `UNSAT` attempt. Store the proof path in the run
   manifest. A zero without a checkable proof is an empirical observation,
   not a submitted bound.
4. Launch each of n=60 and n=62 as a separate `nohup` job under
   `code/runs/T-00X_n60/` and `..._n62/`, with a manifest JSON containing
   the exact command, seed, PID, start time, timeout, and sha256 of the
   encoder and gold verifier. Checkpoints: dump the current blocking-clause
   set after every model (or every k seconds) so the run can resume.
5. Budget: n=62 may overflow a single night. Do not start both at full
   effort if CPU is scarce; prefer n=60 first (inside Tranquilli’s
   Moore-bound range). Wall-clock limits must be set; expiry is reported
   as `TIMEOUT`, not `UNSAT`.
6. External brain is optional and was not required to write this encoding.
   If used later, stay within the assigned budget and the default streaming
   caller.

## Risks

- A bug in the generator or in cardinality encoding can produce a false
  zero. Independent gold checks only fire on SAT models; they cannot catch
  a missing model. This is why proofs and a second encoding (or SMS) matter
  before locking a bound.
- Stronger unpublished symmetry breaking can also produce a false zero.
- Success at these orders is still only a cubic-bipartite computational
  result, not a proof of the conjecture and not a general bipartite bound.
