# W2 REFEREE T-053 — adversarial review of T-052 L42 / R1 split wording

**Date:** 2026-11-29 16:38:58 CST
**Envelope:** `inbox/REFEREE_T-053.json` sha256 `4e4014953b54eef38b55f1f815621aa82c11122137faa0af92e874b363ac88fc`
**Target:** `proofs/W2_THEO_T-052_L42_wording.md` sha256 `abefa325f973f9fb6d37082845cb8475a8aea7521af5da9cef51152ed27ca80e` (not rewritten)
**T-050:** `proofs/W2_THEO_T-050_L42_repair.md` sha256 `8cf64179415bdcf8ea5cb46e21179db5a6025b9d25ed5ff1e73b452bea5780fc` (unchanged, not rewritten)
**T-050 addendum:** `proofs/W2_THEO_T-050_selftest.py` sha256 `931643b22b3ccc030825de17f0fec6b16b91ab46fb00010b0e509eb771af99ac` (unchanged)
**T-042:** `proofs/W2_THEO_T-042_lemma_attempt.md` sha256 `55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9` (unchanged, not rewritten)
**Claim level:** `CANDIDATE_RESULT`. Not locked. Not encoded. Not written to `verified_results`. No Track PID signaled. No selftest was added by T-052, so none was run as a proof. Local boundary graphs below are not a proof.

## Verdict

`OVERCLAIM_ONLY` on the T-052 note as a whole. Nothing is `FATAL_FLAW`. No remaining MAJOR mathematical gap in Statement (A) or Statement (B).

REFEREE would PASS the **hypothesis plus conclusions** of (A) and of (B) **word for word, separately**, as `CANDIDATE_RESULT` only. That is not a lock, not `VERIFIED_LEMMA`, and not `verified_results`. Dependence paragraphs, scope commentary, the CANDIDATE_LEMMA heading, and the W2/W3/process sections are **not** part of the approved wording.

T051-W1 is repaired by the split. (A) has no added strong-closure hypothesis. (B) has no added weak-closure hypothesis. (B) covers the cubic class. T-050 section 7 is not presented as R1.

## External brain

Exactly one call. No `--emergency`. No `--no-stream`. No retry. Model was not switched. Track 2 prompt was not rerun. If this call had been EMPTY, there would have been no loop.

```
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/tools/call_external_brain.py --caller REFEREE --task-id T-053 --round 10 --model claude-opus-5-5 --reasoning-effort high --system-file /workspace/erdos64_workspace/brain_io/T053_system.txt --prompt-file /workspace/erdos64_workspace/brain_io/T053_prompt.md --output-file /workspace/erdos64_workspace/brain_io/T053_opus_high_out.md
```

Status OK, not EMPTY. 2026-11-29T08:36:46.858933+00:00 (16:36:46 CST). Wall 285.25 s. Prompt / completion tokens 36255 / 29130. `estimated_usd` $1.52775. Output `brain_io/T053_opus_high_out.md` sha256 `2fceb3d1082e639984d34c0bc76f438a45bcb056e089103e1f1c5583ffab8b47`.

Zero-bias prompt contains Document A (full T-052, because that is the manuscript under audit), Document B (T-050 from D0 through the boundary table, not the encoding section), Document C (T-042 closure hypotheses and L42 S1–S4 only), Document D (on-file C1). No ORCH commentary. No gpt file. No T-051 verdict file. T-052's own status phrases remain inside Document A and were themselves under attack. System file forbids treating those phrases as authority.

Opus bottom line: accept (A) and (B) hypothesis+conclusions as candidate; do not accept the note as written. REFEREE does not rubber-stamp. Accepted and rejected opus items are listed below. This local line-check is opus-informed and checked against T-042, T-050, C1, and NetworkX boundary graphs. It is not a substitute for the opus file.

## Step-by-step audit

| step_id | status | critique |
|---|---|---|
| T051-W1 split | SOUND | (A) names only weak closure and D0. (B) names only strong closure. Cubic class is inside (B) and outside (A). Line 9 correctly says T-050 section 7 "in addition" requires both closures, does not restate R1, and drops the cubic class. |
| (A) hyp+L42.1+L42.2 | SOUND as candidate | Matches T-050 R8–R14 (L42.1 / T-042 S4 under D0) and T-042 S1–S3 plus T-050 R15 (L42.2). Weak closure is "any component of H−e", so the far component D of a disconnected G is a legitimate trigger. A,B of a D0-bridge are distinct even if G is disconnected; adding the bridge decreases the component count by exactly 1. S2: if deg(u)≥4 then deg on G[A] at u is deg−1 ≥3, other vertices of A keep their degrees, G[A] is a smaller CE in F. Rechecked under D0, not taken from a prior status. Not C1. Not R1. |
| (B) hyp+connected | SOUND as candidate | Matches T-050 R1–R5. Degree step is δ(H)≥3, not δ(H)=δ(G). K4⊔K5 is a witness that the equality-producing inference is false; the note already says that graph is not a CE. Cite T-050 R1–R5, not unrepaired T-042 S10. Does not forbid a bridge. Not L42.2. Not Corollary 2.2. |
| (B) covers F0, bipartite, cubic | SOUND | Each class is strongly closed. A component of a finite simple graph is one. A component of a bipartite graph is bipartite. A component of a cubic (3-regular) graph is cubic, because a component has no leaving edges, so degrees are preserved. Locally checked on K4⊔K4 and on B4. T-042 S11 does name these three classes; the repaired proof to cite is still R1–R5. |
| (A) cubic-restricted minimality | SOUND | If e=uv is a D0-bridge of a cubic graph, deg on the u-side of G−e at u is 2, so that side is not cubic. B4 (two once-subdivided K4s joined at the subdivision vertices) is a cubic graph with a D0-bridge; both sides have min degree 2. T-052 states the degree fact; B4 lives in T-050 B4/R19, which the note cites for repaired steps. "Minimal only among cubic CEs" means F = cubic class, which fails weak closure, so it is outside (A). It does not say a cubic graph is outside every weakly closed F. The tautology remark is kept off (B) and off R1. |
| T051-W3 non-claims | SOUND as non-claims | Explicitly not a proved independence. Equal order / equal size of the two sides of a D0-bridge are defined in section 0 and not proved. (B) has its own non-claim sentence (line 88). Do not read these paragraphs as a theorem of independence. No CE is exhibited. |
| T051-W2 two G4 bullets | SOUND | Empty case: P vacuously true; vacuity is not a proof of nonexistence. Nonempty case: conclusion false of every bipartite CE, by even cycles versus odd 2^k+1. Neither bullet is a proof that no bipartite CE exists. K3,3 / K3,4 / K4,5 illustrate R20 and each contains a C4, so none is a CE. NOT CLOSED kept. Call 1 CLOSED not adopted. |
| T051-W2 "P is not to be written as equivalent" | OVERCLAIM | For the V-minimal reading, P is true iff there is no bipartite CE: if any bipartite CE exists, a minimum-order one is a V-minimal bipartite CE, and R20 makes P false of it. The same holds for lex-minimal among finite simple graphs of each order. The biconditional is therefore true. It is still not a proof of either side, and it is not a transfer of the published proof. Required fix is to forbid using the equivalence as a proof, not to forbid the equivalence. Does not affect (A) or (B). |
| G5 cubic cannot-be-closed | SOUND | Not a refutation of the Lemma 2.1 conclusion under cubic-restricted minimality. Explicitly not a statement that (B) fails on the cubic class. Residual stays NOT CLOSED. |
| CANDIDATE_LEMMA heading | SOUND as label, not a lock | File claim-level paragraph is CANDIDATE_RESULT, denies lock, VERIFIED_LEMMA, self-PASS, approved wording, and originality. Same token convention as T-042 / T-050 / C1. Heading is not a promotion. (B) heading says CANDIDATE rather than CANDIDATE_LEMMA; labelling is inconsistent, not an overclaim of lock. |
| Dependence / status phrases | not a proof | "REFEREE T-051 recorded both as SOUND", "no mathematical hole was found", "T051-W1 defect", "this file adds no new proof step" are process sentences. They are not proof steps and are not in the approved wording. |
| "(B) needs strong closure" (A scope, line 42) | MINOR | True if read as: statement (B) is the strong-closure candidate. False if read as proved necessity that no other hypothesis can give connectedness without a bridge. B3 contains no CE, so it does not prove independence in the class of CEs. Line 70 already says the file does not claim proved independence. |
| "combined sentence is true" (line 9) | MINOR | True as a candidate consequence of R1 when both closures hold. It still does not restate R1. Prefer "follows from (B) when both closures hold". |
| Null / empty graph | MINOR, not blocking | D1 requires δ≥3. An empty or edgeless graph is not a CE. No convention gap in (A) or (B). |

## Adversarial tests run

Local NetworkX checks, `taskset -c 6-7`, `/tmp/t053/local_checks.py`. Not a proof. No tested graph is a CE. V-minimality of a CE is never exercised.

- B1 = K4⊔K5: no D0-bridge; component minimum degrees 3 and 4; both components contain a C4 (confirmed by enumerating 4-vertex subgraphs; `nx.cycle_basis` returns only triangles on complete graphs, so that one script assert was a test bug, not a graph fact).
- B4 cubic with a D0-bridge; each side of G−e has minimum degree 2 and is not cubic. B4 itself is connected and cubic.
- K4⊔K4: disconnected cubic, each component cubic, no D0-bridge. Strong closure of the cubic class holds on this graph; L42.1 does not claim connectedness.
- M = K5⊔(K4—bridge—K4): exactly one D0-bridge, components 2→3, far K5 remains a component of M−e with δ=4. Sides A,B of the bridge are distinct. Adding the bridge back decreases the component count by exactly 1.
- Mixed-degree bridge (K4 joined to a once-subdivided K4): ends of degrees 4 and 3; the degree-4 side has δ=3 after deleting the bridge (endpoint degree drops by 1 to 3); the other side has δ=2. Matches L42.2 S2.
- B3 = {K4, K5, M} up to isomorphism: weak closure holds; strong closure fails (the joined pair of K4s, n=8, m=13, is a component of M and is not in the class). No member is a CE.
- Bipartite: component of K3,3⊔K3,4 is bipartite.
- F0: every component is a finite simple graph.

Classic graphs were not needed as counterexamples to (A) or (B). K4, K5, K3,3 appear above as boundary witnesses only.

## Opus items accepted

- Q1–Q5, Q9, Q11 substance; Q12 accept (A) and (B) hypothesis+conclusions as candidate.
- Q8 mathematical point that P is equivalent to "no bipartite CE exists" under V-minimal (and lex-minimal) quantification. Adopted as T053-W2. The surviving rule is: do not present that equivalence as a proof of either side.
- Status phrases are not proof.
- S2–S3 rechecked rather than taken from "not reopened".

## Opus items rejected as blocking

- Q6 "GAP because B4 is not exhibited in Document A". The degree-2 argument is stated, and B4 is in cited T-050 B4. Locally verified. Not a hole in (A).
- Q7 "2^k exists" non-claim is false. The sentence is that (A) does not claim and does not prove that such a cycle exists. That is a correct non-claim of the lemma. D1 already forbids 2^k-cycles in G for k≥2. Not a hole.
- Q4 "S11 not in the materials". S11 is T-042 line 78. Checked locally. Not blocking.
- Q8 "published proof does not transfer" unsupported. On file in T-042 S15/S17 and T-050 R20–R21: the conclusion is false of every bipartite graph with an edge, so the published statement does not hold of a bipartite CE, and the proof is not a transfer. Keep NOT CLOSED. Do not adopt CLOSED.
- "Witness that the equality is false: K4⊔K5" is not an overclaim. The note says the graph is not a CE. It refutes the inference δ(H)=δ(G) from "all neighbours of vertices of H lie in H", which is the unrepaired S10 step.
- "labelled-up-to-isomorphism class" is awkward English for T-050 B3 (class of graphs isomorphic to those three). The addendum and T-050 already use isomorphism, not labelled equality. Not incoherent as a mathematical class.
- "(B) needs strong closure" as a proved-necessity GAP. MINOR wording only. Line 70 already declines proved independence.
- "combined sentence is true" as a lock-level claim. MINOR. File is CANDIDATE throughout.
- Q10 rename CANDIDATE_LEMMA. Not required. Not a lock. Optional labelling consistency only.
- Q3 null-graph convention. D1 δ≥3 excludes it.
- Extra remarks on triangle contraction and odd order of G/e are not adopted as new theorems and are not used to close or un-close anything.

## Blocking issues

1. **T053-W2** MINOR. Exact location: T-052 line 106. `P` is equivalent to "no bipartite CE exists" on the V-minimal reading (and on the lex-minimal reading). Required fix if the sentence is kept: state that the equivalence, if written, is not a proof of either side and is not a transfer of Lemma 2.1. Do not write that they are not equivalent. Do not encode P. Keep NOT CLOSED.
2. **T053-W1** MINOR. Line 42 "(B) needs strong closure" and line 67 "for L42.1, the existence of a D0-bridge" (L42.2 is also conditional on a bridge). Read as descriptions of the two statements, not as proved necessity or completeness of triggers. Line 70 already says independence is not claimed.
3. **T053-W3** MINOR. Line 9 "The combined sentence is true"; dependence status phrases; CANDIDATE_LEMMA versus CANDIDATE headings. None is a lock. None is in the approved wording.
4. **T053-R1** MAJOR, standing. Do not lock (A) or (B). Do not encode them, or Lemma 2.1 / Corollary 2.2 / Theorem 2.3 / Theorem 2.5 / P, into any solver. Do not write `verified_results`. Do not cite unrepaired T-042 S10 as the repaired step. Cite T-050 R1–R5 for (B). Even this wording PASS remains `CANDIDATE_RESULT` until SCOUT originality and ORCH does not self-promote. Do not rewrite T-042, T-050, or T-052 from this report.

## approved_statement_wording

Still `CANDIDATE_RESULT`. Not locked. Not `verified_results`.

**(A)** only the following, copied word for word from T-052 Statement (A) Hypothesis and Conclusion (not Dependence, not Scope, not the heading):

```
**Hypothesis.** Let \(\mathcal{F}\) be a class of finite simple undirected graphs that satisfies weak closure (D3), with bridge in the sense of D0. No strong-closure hypothesis is added. Let \(G\) be a V-minimal CE within \(\mathcal{F}\) (D1, D2).

**Conclusion.**

1. **(L42.1)** If \(G\) has at least one D0-bridge, then \(G\) is connected.
2. **(L42.2)** If \(e=uv\) is a D0-bridge of \(G\), then \(\deg_G(u)=\deg_G(v)=3\).
```

**(B)** only the following, copied word for word from T-052 Statement (B) Hypothesis and Conclusion (not Dependence, not Scope, not the heading):

```
**Hypothesis.** Let \(\mathcal{F}\) be a class of finite simple undirected graphs that satisfies strong closure (D3). No weak-closure hypothesis is added. Let \(G\) be a V-minimal CE within \(\mathcal{F}\).

**Conclusion.** \(G\) is connected.
```

Not approved as wording: the CANDIDATE_LEMMA / CANDIDATE headings, the Dependence paragraphs, the Scope bullets, the relation list, the non-claim list, T051-W2, T051-W4, and Encoding and process. Those may stay in the note as commentary. Scope of (B) that F0, bipartite, and cubic are strongly closed, and that (B) does not forbid a bridge, is SOUND as commentary, not part of the approved theorem text.

## Keep

- Contraction-scope residual NOT CLOSED.
- Call 1 "CLOSED for the published scope" not adopted.
- Do not adopt previously rejected opus claims. Do not adopt T-053 opus items listed as rejected.
- Unrepaired T-042 S10 equality and the word "vacuous" remain in T-042. Do not cite them as the repaired steps.

## Spend

Authoritative spend is SUM of `estimated_usd` in `api_cost_ledger.jsonl` = $9.51409 after the T-053 line ($1.52775). Dispatch SUM was $7.98634. Hard stop $85 not approached. Ledger was not rewritten. T-043B remains EMPTY ×2. No third Track 2 opus.

## Recommended next action

Ingest T-053 as OVERCLAIM_ONLY / CANDIDATE_RESULT. Record that REFEREE would PASS (A) and (B) hypothesis+conclusions word for word as candidate wording only. Do not lock. Do not encode. Do not write `verified_results`. Do not rewrite T-042, T-050, or T-052 from this receipt. Optional tightening of T053-W2 (equivalence is not a proof) and T053-W1/W3 commentary. Do not signal Track PIDs. Do not call any running search UNSAT or a bound. Do not retry Track 2.
