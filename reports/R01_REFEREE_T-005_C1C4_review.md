# T-005 REFEREE review of C1–C4 — INCOMPLETE (external brain returned no content)

- **Task:** T-005
- **Target artifact:** `/workspace/erdos64_workspace/proofs/R01_THEO_T-003_minimal_ce_conditions_draft.md` (sha256 `e81b8f1ce4ce5c084384a96d5e5b5271a25e1883e4be9768cd7627adc7bea533`)
- **Claim level of the target:** `CANDIDATE_RESULT` (not a theorem)
- **Reviewer:** REFEREE
- **Time:** 2026-11-28 23:52:31 CST / 2026-11-28T15:52:31.625Z
- **Review status:** **INCOMPLETE**. No per-candidate verdict (`PASS` / `PASS_WITH_CAVEATS` / `REJECT`) is issued.

## 1. Mandate and what was attempted

The assignment required one compact high-effort streamed review on `claude-opus-5-5`, and, if HTTP 524 or empty content, exactly one medium-effort fallback with the same prompt, then stop. A local long substitute report is not to be invented if both calls fail.

Zero-bias prompts (proposition, definitions, written S-steps, and stated dependencies only; no THEORIST/ORCH evaluative language) were written to:

- `/workspace/erdos64_workspace/brain_io/T005_system.txt` (sha256 `bf95285faee90b15e72a3cda64e8f3163f9ed0a58170c79c2fe06abb67d0c440`)
- `/workspace/erdos64_workspace/brain_io/T005_prompt.txt` (sha256 `64d1fbf0b865a64d62b8a4660ac7dae360cd058c195f190d09c7612fe5ec293b`)

Default SSE streaming was used (`--no-stream` was not passed).

## 2. External-brain outcome

Both allowed calls failed with `EMPTY_CONTENT`. No output file was written. Recorded cost for both is `$0.00000`; origin-side billing, if any, is unknown. Cumulative ledger after these calls remains `$0.2536`.

| attempt | model | reasoning_effort | wall_time_sec | http_code | status | estimated_usd |
|---|---|---|---|---|---|---|
| 1 | claude-opus-5-5 | high | 43.5 | none | EMPTY_CONTENT | 0.0 |
| 2 (allowed fallback) | claude-opus-5-5 | medium | 42.12 | none | EMPTY_CONTENT | 0.0 |

Shared error detail (both): `stream or body contained no assistant content`. Prompt and completion tokens were recorded as 0.

Reproducibility commands:

```
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/tools/call_external_brain.py --caller REFEREE --task-id T-005 --round 1 --system-file /workspace/erdos64_workspace/brain_io/T005_system.txt --prompt-file /workspace/erdos64_workspace/brain_io/T005_prompt.txt --output-file /workspace/erdos64_workspace/brain_io/T005_out.md --model claude-opus-5-5 --reasoning-effort high --max-tokens 6000
```

The fallback used the same arguments except `--reasoning-effort medium` and `--output-file /workspace/erdos64_workspace/brain_io/T005_out_medium_fallback.md`.

No third call was made.

## 3. What is not being claimed

Because the mandated audit model returned no text, this report does **not**:

- assign `PASS`, `PASS_WITH_CAVEATS`, or `REJECT` to C1, C2, C3, or C4;
- approve any wording for `verified_results`;
- authorize Track A to hard-wire C2 refinements, C4 equality, or a strict `>2/3` constraint;
- treat Carr (arXiv:2605.22844) or Ducoffe–Dumitru (arXiv:2609.28594) as locked theorems.

C1–C4 remain `CANDIDATE_RESULT` pending a completed independent line-check.

## 4. Ancillary notes (not a substitute audit)

These are process observations only.

1. **Markström 2004 primary text.** An attempt to re-fetch `http://abel.math.umu.se/~klasm/Uppsatser/cycex.pdf` (and nearby HTTPS mirrors) on 2026-11-28 23:44 CST returned HTTP 500 or a TLS unexpected-EOF. The C1 attribution therefore was not re-quoted from the 2004 PDF in this task. The literature registry already records the §4 independence statement as `LOCKED_FROM_PRIMARY_TEXT` from an earlier SCOUT fetch; that earlier lock is not re-certified here.

2. **Local mechanical checks on non-CE graphs.** A 1-clique-sum of two copies of a subdivided \(K_4\) (attachment degree 2) had order 9, minimum degree 3, identified-vertex degree 4, and **zero** simple cycles using both copies. The same block pair joined by a bridge would have order 10, which is strictly larger than \(2|V(B)|-1=9\). On Petersen, the C3 radius-2 bound and the \(r=2\) Moore bound both equal 10; Petersen has an 8-cycle and is **not** a CE, so the bound does not detect \(C_8\). These checks illustrate local mechanics only and are not evidence that C2 or C3 holds for actual counterexamples.

## 5. Blocking issue and next action

- **Blocking issue (process, FATAL for this gate):** mandated `claude-opus-5-5` review produced no content on high effort and on the single allowed medium fallback. T-005 cannot be closed as a mathematical verdict.
- **Recommended next action:** ORCH triage. A retry, if authorized, should diagnose the empty streamed body on `claude-opus-5-5` (both attempts died in ~42–43s with no HTTP status and zero tokens; a prior streamed `gpt-6.2-sol` call on this stack did return content). Until a completed audit exists, do not promote C1–C4.
