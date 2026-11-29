# T-043 — Track 2 n=16 C4 cut and `sb_pin_maxdeg_n0` existence-losslessness (cold-start audit)

- **Task:** T-043 (Research Window 2, Round 9)
- **Target:** live script `runs/track_2_targeted_search/work/general_n16_cegar.py` sha256 `37140090028b830a173c65d68b6a6967a4a897b517bc264674733f82b1cf3e94` (14248 bytes, 337 lines)
- **Claim level:** `CANDIDATE_RESULT` / audit. Not a lemma lock. Not a VERIFIER PASS of the search. Nothing promoted, nothing encoded, nothing written into `verified_results`.
- **Overall verdict:** `OVERCLAIM_ONLY`
- **Brain called:** yes, exactly one user-authorized (`t58u` 15:42 CST) `claude-opus-5-5` `--reasoning-effort high` default-SSE-streamed call. No `--no-stream`, no `--emergency`, no model switch.
- **Call result:** `EMPTY_CONTENT` (`stream or body contained no assistant content`, wall 52.62 s, HTTP code null, `$0.0` recorded, `origin_billing_unknown: true`). Output file `brain_io/T043_opus_high_out.md` was **not created**. **No retry**, per `max_calls: 1` and the standing EMPTY_CONTENT/524 stop rule.
- **Date:** 2026-11-29 15:54:46 CST (Asia/Shanghai)

The implemented joint encoding (δ ≥ 3 + complete C4 cut + `sb_pin_maxdeg_n0`) is candidately **existence-lossless** for an unlabeled simple-graph counterexample search, by an n-general relabeling argument, with no counterexample found. Two **wording** defects remain: the module docstring claims the SB alone represents every unlabeled finite graph (false when Δ ≤ 2), and the launch JSON says the SB forces “nested N(0) edges” (the code does not force any edge inside N(0)). The live n=16 CEGAR is **RUNNING**, is **not UNSAT**, and is **not a bound**.

This audit did not wait for or rubber-stamp VERIFIER T-044. At write time `inbox/ORCH_T-044_receipt.json` and `reports/W2_VER_T-044_track2_sb_code_test.md` did not exist. Local tests below are REFEREE’s own, on a copy of the script, not a T-044 result.

## 1. Mandate and artefacts

Envelope: `inbox/REFEREE_T-043.json` (sha256 `b7c26cfab670d61fb1b7a81464da275c1c4f2fdfccc348383b2b6daad66b5091`), 2026-11-29 15:47:04 CST, msg_id `W2R9-REF-T-043`. Authorization recorded by ORCH as user t58u in the ORCH chat, 15:42 CST, one `claude-opus-5-5` high call, budget hint $6, hard stop $85, no `--emergency`. Pre-call ledger cumulative on the last REFEREE-relevant line was `$5.1165` (see §7 for the T-042 line). A $6 call could not cross $85.

Do-not-touch checks at write time:

| Check | Result |
|---|---|
| Live script sha256 | `37140090028b830a173c65d68b6a6967a4a897b517bc264674733f82b1cf3e94` (unchanged; REFEREE did not edit it) |
| PID 241098 | `241098    01:09:06 R`; cmdline still the live script; REFEREE sent no signal |
| `n16_cegar_result.json` | exists = `False` |
| Partial status | `RUNNING`, iterations `27460`, histogram `{'8': 27460}`, certified_candidate `False`, wall_time_sec `4145.318` |

Copy used for local tests: `/tmp/t043_script.py`, same sha256. Tests wrote only under `/tmp/t043_audit/`. They did not write into the live work directory, did not start another n=16 CEGAR, and did not import a second live solver against the live workdir.

Zero-bias brain files (claims, full source, live RUNNING snapshot, launch-note sentence to check; no ORCH/EXPERIMENTER/THEORIST optimism as authority):

| File | sha256 | bytes |
|---|---|---|
| `brain_io/T043_system.txt` | `f18fbb2154ee8b3a6cfa3782d5b16244d3d6bb5648fb2eb24241e6df6f9e852e` | 1941 |
| `brain_io/T043_prompt.md` | `5c75cb6f051200848b803f5f4ef41c1c5365a66afbe8b301bee91d961c842b5d` | 18947 |

Reproducibility command actually run (default streaming):

```
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/tools/call_external_brain.py --caller REFEREE --task-id T-043 --round 9 --model claude-opus-5-5 --reasoning-effort high --system-file /workspace/erdos64_workspace/brain_io/T043_system.txt --prompt-file /workspace/erdos64_workspace/brain_io/T043_prompt.md --output-file /workspace/erdos64_workspace/brain_io/T043_opus_high_out.md
```

EXIT 6, `REQUEST_ERROR: stream or body contained no assistant content`. Ledger line 17 records `status: EMPTY_CONTENT`. Stopped. Did not retry.

## 2. Step-by-step audit

### C1. Complete C4 cut (lines 95–105) — `SOUND`

The code, for every `a < c` and every distinct `b, d ∈ V \ {a,c}`, adds `(¬x_ab ∨ ¬x_ad ∨ ¬x_cb ∨ ¬x_cd)`.

- If a simple 4-cycle `a-b-c-d-a` exists, then `a` and `c` have two distinct common neighbours `b, d`, so that clause is violated.
- Conversely, if some `a < c` and distinct `b, d ∈ V \ {a,c}` have all four edges `ab, ad, cb, cd`, then `{a,b,c,d}` are four distinct vertices and `a-b-c-d-a` is a simple 4-cycle (chords, if any, do not remove the C4).
- So in a simple loopless undirected graph, the cut is violated **iff** the graph contains a C4. This is n-general. It is not an enumeration of all n=16 graphs.

Local confirmation (copy of the class, `forbid_c4=True`, `sb_pin_maxdeg_n0=False`, CNF acceptance compared with an independent common-neighbour C4 test and an independent 4-cycle walk test, also requiring δ ≥ 3 because `_build` always adds `CardEnc.atleast(..., bound=3)`):

- n=4: 64 labeled graphs, cut vs walk disagree 0, CNF vs (C4-free ∧ δ ≥ 3) disagree 0.
- n=5: 1024 graphs, both disagrees 0.
- n=6: 32768 graphs, both disagrees 0.
- Cube Q3 (n=8, 3-regular, has C4): CNF with C4 cut rejects; CNF without C4 cut accepts.

### C2. Forbidding C4 is existence-lossless for a CE search — `SOUND`

C4 is a simple cycle of length `2^2`. Any graph containing a C4 is not an Erdős–Gyárfás counterexample. Omitting those graphs cannot omit a CE. This still does **not** enumerate all n=16 graphs, and it does **not** by itself prove there is no CE on n=16.

### C3. `sb_pin_maxdeg_n0` as implemented (lines 106–121) — code `SOUND` jointly with Δ ≥ 3; docstring `GAP`; launch phrase `FALSE` as a description of the code

What the code actually does:

1. Unit clauses `x_{0,1}, x_{0,2}, x_{0,3}` (lines 107–108). Requires `deg(0) ≥ 3`.
2. `(¬x_{0,i} ∨ x_{0,i-1})` for `i = 4..n-1` (lines 109–110). Together with (1), `N(0)` is forced to be an **initial segment** `{1, 2, ..., d}` of `{1..n-1}`, with `d = deg(0) ≥ 3`.
3. For each `v ≥ 1`, `CardEnc.atleast(d0 + ¬deg(v), bound=n-1)` (lines 111–121).

**Does the code force edges inside N(0)? No.** The only unit-forced edges at n=8 and n=16 are `{0,1}, {0,2}, {0,3}`. There is no unit clause on `ev(1,2)`, `ev(1,3)`, or `ev(2,3)`. The implication chain constrains membership in `N(0)`, not edges among neighbours. Launch JSON `encoding_note` phrase “nested N(0) edges” is **inaccurate**. The module docstring’s “N(0) is an initial segment of {1..n-1}” matches the code. REFEREE did not modify the live script or the launch JSON.

**CardEnc vs `deg(0) ≥ deg(v)`, including the overlapping literal `x_{0,v}`.** Let `S = V \ {0,v}`, `|S| = n-2`.

```
sum(d0) + sum(¬deg(v))
  = deg(0) + (n-1 - deg(v))
  = [x_{0,v} + sum_{u in S} x_{0,u}] + [¬x_{0,v} + sum_{u in S} ¬x_{v,u}]
  = 1 + (deg(0) - x_{0,v}) + ((n-2) - (deg(v) - x_{0,v}))
  = deg(0) - deg(v) + (n-1)
```

So `sum ≥ n-1` iff `deg(0) ≥ deg(v)`. The overlapping literal cancels. Local check: all 32768 labeled n=6 graphs, algebraic disagreement 0. Sampled SAT models of the SB encoding (C4 cut off) on n=4..8: every model inspected satisfied the SB predicate and `deg(0) = Δ`.

**Standalone docstring “every unlabeled finite graph has at least one labeling satisfying this” — `GAP` / false without Δ ≥ 3.** The forced edges `{0,1}, {0,2}, {0,3}` require `deg(0) ≥ 3`, hence `Δ ≥ 3`. Concrete counterexamples (no labeling satisfies the SB predicate):

- n=4 path `P_4`: edges `{0,1}, {1,2}, {2,3}`, degrees `[1,2,2,1]`.
- n=5 cycle `C_5`: degrees all 2.
- n=6 cycle `C_6`: degrees all 2.

These graphs are irrelevant to a δ ≥ 3 search, but the docstring as written is not true of every finite graph. This is a wording defect, not a lost CE class under the joint encoding.

### C4. Joint δ ≥ 3 + C4 cut + SB — `SOUND` (candidate; n-general; no counterexample found)

Argument: let `G` be a finite simple graph with `δ(G) ≥ 3`. Then `Δ(G) ≥ 3`. Pick any maximum-degree vertex `v`, label it `0`, label `N(v)` as `{1, ..., d}` in any order (`d = deg(v) ≥ 3`), and label the remaining vertices as `d+1, ..., n-1` arbitrarily. The resulting labeled graph has:

- `δ ≥ 3` unchanged;
- `{0,1}, {0,2}, {0,3}` present;
- `N(0) = {1, ..., d}` an initial segment;
- `deg(0) = Δ ≥ deg(u)` for every `u`;
- the same C4-freeness as `G` (relabeling does not create or destroy cycles).

Hence every unlabeled C4-free simple `δ ≥ 3` graph has at least one labeling accepted by the joint CNF. The argument does not depend on `n = 16`. SB is **not** complete isomorphism breaking: many labelings of one unlabeled graph may remain. That does not lose an unlabeled graph.

Local tests (copy only; not an n=16 enumeration; not a proof by themselves):

- Exhaustive unlabeled C4-free `δ ≥ 3` graphs on n=4,5,6,7: **0** such graphs; missing SB+CNF representatives = 0 (vacuous).
- Independent backtrack, **not** using the SAT C4 cut: n=8, 112745 calls, 0 C4-free `δ ≥ 3` graphs; n=9, 3369092 calls, 0 such graphs. Full joint CNF on n=8 and n=9 is UNSAT, consistent with that, and is **not** a statement about n=16.
- n=10 Petersen graph (3-regular, C4-free): all `3! × 6! = 4320` labelings that place vertex 0 at 0 and order `N(0)` as `{1,2,3}` with the rest permuted satisfy SB and are accepted by the joint CNF; 0 cases of SB-ok but CNF-reject.
- 25 labeled C4-free `δ ≥ 3` SAT models at n=10 and 25 at n=11 (C4 cut on, SB off, then blocked exactly) each had at least one SB+CNF labeling. Incomplete sample, not a proof for those n, and not a proof for n=16.
- Joint CNF SAT at n=10,11,12 returned models that independently had `δ ≥ 3`, no C4, and satisfied the SB predicate.

No C4-free `δ ≥ 3` graph was found that cannot be represented. REFEREE does not lock this as a theorem. It stays a candidate audit conclusion.

### C5. What a future complete UNSAT would and would not mean; current job — `SOUND` as a classification, not a bound

Observed at 15:52:17 CST (prompt) and again at write time: PID 241098 alive; partial `RUNNING`; blocked cycle lengths all `8`; `certified_candidate` false; `n16_cegar_result.json` absent. **The running search is not UNSAT and not a bound.** Mid-run `_gold_graph_*.json` are rejected SAT models, not counterexamples. TIMEOUT / UNKNOWN / ERROR / INCONCLUSIVE / kill / still-running must never be rewritten as UNSAT.

If later the solver returns `False` on the accumulated CNF (`status == "UNSAT"` in `run_cegar`), that would mean: there is no remaining **labeled** n-vertex simple graph satisfying δ ≥ 3, the C4 cut, `sb_pin_maxdeg_n0`, and the edge-negation of every blocked labeled cycle added so far. Under the candidate joint losslessness above, and **only if** every non-CE model that can appear is eventually given a *correct* validated `2^k`-cycle blocking clause, a *complete* such UNSAT would mean there is no general simple `δ ≥ 3` CE on that n.

It would **not** mean:

- that all n=16 graphs were enumerated (C4 graphs are omitted; non-SB labelings are omitted);
- that the result is a certified bound (the script itself says it does not self-certify and that DRAT is not audited here);
- that gold is correct. This audit did **not** line-check `gold_accept.py` / `accept_graph_subprocess`. The CEGAR uses `validated_cycles[0]` only (line 233). If gold ever misses a `2^k`-cycle, the code takes the `INCONCLUSIVE` branch (lines 240–247), not UNSAT — unless gold returns `REJECTED_HAS_POWER_OF_TWO_CYCLE` with a non-cycle or a wrong vertex list, which would be a different, gold-level defect outside this encoding audit;
- that the current RUNNING job has that status. It does not.

REFEREE did not treat partial iteration counts as a lower bound, and did not authorize encoding any unlocked lemma into this solver.

## 3. Adversarial tests run (local, on script copy)

| ID | Test | Result |
|---|---|---|
| A-1 | C4 cut iff simple C4, all labeled n=4,5,6 | 0 disagreements |
| A-2 | Cube Q3 with/without C4 cut | reject / accept as expected |
| A-3 | Unit-forced edges n=8 and n=16 | only `{0,1}, {0,2}, {0,3}`; no N(0) internal edge forced |
| A-4 | `deg(0) ≥ deg(v)` identity with overlapping `x_{0,v}`, all n=6 graphs | 0 disagreements |
| A-5 | SB models n=4..8 sample | all satisfied SB predicate |
| A-6 | `P_4`, `C_5`, `C_6` against standalone SB docstring | no SB labeling; docstring overclaim confirmed |
| A-7 | Exhaustive C4-free δ ≥ 3 on n=4..7 | 0 graphs |
| A-8 | Independent backtrack C4-free δ ≥ 3 on n=8,9 | 0 graphs |
| A-9 | Petersen, 4320 SB labelings of a fixed max-degree vertex | 4320 accepted, 0 CNF rejects |
| A-10 | 25+25 labeled models n=10,11 | each had an SB+CNF labeling (incomplete) |
| A-11 | Live PID / script hash / result file | script unchanged; PID alive; no result file; RUNNING / C8 only |

## 4. Blocking issues

| issue_id | severity | exact_location | counterexample_or_gap | required_fix |
|---|---|---|---|---|
| T043-W1 | MINOR | `general_n16_cegar.py` docstring lines 9–14 | Standalone claim “every finite graph has at least one maximum-degree vertex; … force edges {0,1},{0,2},{0,3}” fails for Δ ≤ 2 (`P_4`, `C_5`, `C_6`) | Do **not** edit the live running script. After the job ends, or in any future copy, restrict the sentence to graphs with Δ ≥ 3 / to the joint δ ≥ 3 encoding. Not required in order to keep the current search. |
| T043-W2 | MINOR | `runs/track_2_targeted_search/status/TRACK2_LAUNCH.json` `encoding_note` | “nested N(0) edges” does not match lines 106–121; code forces N(0) as an initial segment, not edges among neighbours | Correct the launch note / any W2 report that copies it. Do not describe the live SB as forcing a clique, path, or other edges inside N(0). |
| T043-R1 | MAJOR (standing) | live job PID 241098 / future `n16_cegar_result.json` | Job is RUNNING; C8 blocks only; no result file | Never report the current job as UNSAT or as a bound. If it later ends TIMEOUT / ERROR / INCONCLUSIVE / missing file, that is not UNSAT. A solver `False` would still not be a submitted bound until independent audit of gold + any DRAT. |

No `FATAL_FLAW` in the joint encoding. No lost C4-free `δ ≥ 3` isomorphism class was exhibited.

## 5. Permitted wording (not for `verified_results`; not a lock)

Candidate audit statement only:

> On the live Track 2 script `general_n16_cegar.py` (sha256 `37140090028b830a173c65d68b6a6967a4a897b517bc264674733f82b1cf3e94`), the complete C4 cut is equivalent to “the simple graph contains a C4”, and forbidding C4 is existence-lossless for an Erdős–Gyárfás counterexample search because C4 is a 2^k-cycle. The implemented `sb_pin_maxdeg_n0` does not force edges inside N(0); it forces `{0,1}, {0,2}, {0,3}`, forces N(0) to be an initial segment of `{1..n-1}`, and constrains `deg(0) ≥ deg(v)`. Jointly with δ ≥ 3, this SB is candidately existence-lossless for unlabeled simple graphs by labeling a maximum-degree vertex as 0 and its neighbours as an initial segment. The standalone docstring claim that every finite graph has such a labeling is false when Δ ≤ 2. The live n=16 CEGAR is running, is not UNSAT, and is not a bound. This is not a VERIFIER PASS and not a certified non-existence result on n=16.

## 6. What this audit explicitly did not do

- Did not modify `general_n16_cegar.py`, launch JSON, partial JSON, gold files, or PID 241098.
- Did not start a second n=16, n=60, or n=62 job.
- Did not encode Corollary 2.2, Theorem 2.3, Theorem 2.5, PC1–PC4, or any other unlocked lemma.
- Did not wait for or adopt T-044.
- Did not retry the EMPTY_CONTENT opus call, and did not switch model.
- Did not line-check `gold_accept.py` beyond the call pattern in `run_cegar`.
- Did not treat local small-n UNSAT of the joint CNF on n=8,9 as a bound of any kind.

## 7. Ledger note (not an encoding issue)

`api_cost_ledger.jsonl` after this call has 17 lines. Line 14 REFEREE T-035: cumulative `$5.1165`. Line 15 THEORIST T-042: `estimated_usd` `$0.09562`, `cumulative_usd` `$5.2121`. Lines 16 EXPERIMENTER T-045 and 17 REFEREE T-043 are `EMPTY_CONTENT` at `$0.0` with `cumulative_usd` written back as `$5.1165`. REFEREE did not rewrite the ledger. A later cost line that cites `$5.1165` as “current spend” should not silently drop T-042’s `$0.09562` if that line is accepted as a real charge. Hard stop `$85` is not approached either way. Origin-side billing of the EMPTY_CONTENT call is unknown, as the ledger itself records.
