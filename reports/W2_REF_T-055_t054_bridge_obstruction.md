# W2 REFEREE T-055 — adversarial review of T-054 D0-bridge obstruction

**Date:** 2026-11-29 17:04:06 CST
**Envelope:** `inbox/REFEREE_T-055.json` sha256 `bedcd8317f31d99ee241b2ead50f643f1744bf51efc58b5861a7c659f3b5e3de`
**Target:** `proofs/W2_THEO_T-054_bridge_from_AB.md` sha256 `89b6703c9d931b4b16cef3bf6e92efb48a424b08ba669465c1462bac2a8e47f5` (not rewritten)
**T-054 receipt:** `inbox/ORCH_T-054_receipt.json` sha256 `a0b722bef9639f30fc18f74b8e7d4027f1860218bfe4333a66e3193531f6f944`
**T-054 gpt (not authority):** `brain_io/T054_gpt62sol_high_out.md` sha256 `ed9269feda551e748c96cdebffbc93d8c184b5ffb42fa48e50e594ec2d7d95bb` (not inserted into the opus prompt)
**T-042:** `proofs/W2_THEO_T-042_lemma_attempt.md` sha256 `55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9` (unchanged, not rewritten)
**T-050:** `proofs/W2_THEO_T-050_L42_repair.md` sha256 `8cf64179415bdcf8ea5cb46e21179db5a6025b9d25ed5ff1e73b452bea5780fc` (unchanged, not rewritten)
**T-050 addendum:** `proofs/W2_THEO_T-050_selftest.py` sha256 `931643b22b3ccc030825de17f0fec6b16b91ab46fb00010b0e509eb771af99ac` (unchanged)
**T-052:** `proofs/W2_THEO_T-052_L42_wording.md` sha256 `abefa325f973f9fb6d37082845cb8475a8aea7521af5da9cef51152ed27ca80e` (unchanged, not rewritten)
**W1 FINAL:** `reports/FINAL_REPORT.md` sha256 `97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f` (unchanged, not rewritten)
**Live Track 2 script:** `runs/track_2_targeted_search/work/general_n16_cegar.py` sha256 `37140090028b830a173c65d68b6a6967a4a897b517bc264674733f82b1cf3e94` (unchanged, not signaled)
**Claim level:** `CANDIDATE_RESULT`. Not locked. Not encoded. Not written to `verified_results`. L42 wording loop stays STOPPED. T053-W2 not in scope.

## Verdict

`OVERCLAIM_ONLY` on the T-054 note. Nothing is `FATAL_FLAW`. No remaining MAJOR mathematical gap in S1–S8 or in the obstruction conclusion as hedged in the last two sentences of S10.

THEORIST’s `OBSTRUCTION_NO_PROOF` is accurate as a candidate, in this sense: from candidate (A)+(B), `\(\delta\ge 3\)`, and V-minimality, without contraction, suppression that adds an edge, Lemma 2.1, or Corollary 2.2, **nothing on file and nothing REFEREE found rules out a D0-bridge**. S7 and S8 are SOUND as candidate degree observations. They still do not forbid the bridge. They are not Corollary 2.2, and they are not 2-edge-connectivity.

The overclaim is completeness and exhaustiveness, not the obstruction:

- S10’s first sentence says **every** ordinary deletion fails the trichotomy. Only the six-row S6 table was audited.
- The status paragraph (line 11) says the reductions that would continue the argument **are** contraction (including suppression) and Lemma 2.1 / Corollary 2.2. That reads as exhaustive. It is not proved. S10’s hedge “by the reductions on file” is the sentence that stands.
- A further ordinary reduction was not audited: in `\(\mathcal{F}_0\)` or any hereditary class, iterated vertex deletion of degree-less-than-3 vertices (the 3-core of each side, **no edge added**) would be a smaller CE if nonempty. So both sides of a D0-bridge of a V-minimal CE in such a class would be 2-degenerate. This **still does not forbid the bridge**. Local schematic B-T054-1 is cubic, has a D0-bridge, and both sides have empty 3-core; it contains a `C_4` and is not a CE. T-042 S6 (“L42 alone does not imply that either side is 2-degenerate”) is not contradicted: under weak closure alone the 3-core need not lie in `\(\mathcal{F}\)`.

Connectedness is cited as (B) / L42.1 and T-050 R1–R5 (`\(\delta(H)\ge 3\)`), never unrepaired T-042 S10 (`\(\delta(H)=\delta(G)\)`). T-042 S12 is not cited as closing 2-edge-connectivity. NOT CLOSED is kept. Call 1 CLOSED is not adopted. Schematics are not treated as CEs. Gold 7-check is not claimed. B-T054-5 vacuity is not treated as a proof.

## External brain

Exactly one call. No `--emergency`. No `--no-stream`. No retry. Model was not switched. Track 2 was not retried. Status OK, not `EMPTY_CONTENT`. No loop.

```
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/tools/call_external_brain.py --caller REFEREE --task-id T-055 --round 11 --model claude-opus-5-5 --reasoning-effort high --system-file /workspace/erdos64_workspace/brain_io/T055_system.txt --prompt-file /workspace/erdos64_workspace/brain_io/T055_prompt.md --output-file /workspace/erdos64_workspace/brain_io/T055_opus_high_out.md
```

Status OK. 2026-11-29T09:02:01.538263+00:00 (17:02:01 CST). Wall 288.95 s. Prompt / completion tokens 40267 / 27976. `estimated_usd` $1.52171. Output `brain_io/T055_opus_high_out.md` sha256 `e934304dbfa48017fde5a4632365f6c2734eaae23d0b99e8c3db4bbf9091b950`. System sha256 `88b922748188075a5cb4a19162c3390c195fa389ff484e97a2cac69d813ec2a7`. Prompt sha256 `899e3ce9bb9bdcaa413294a3dd4fc01583e1137d5bcbaf8e75b9620d78c00531`.

Zero-bias prompt: Document A = full T-054 (status phrases inside the manuscript, under attack, not authority). Document B = T-050 D0–D3 and R1–R17, not section 7, not the encoding section. Document C = T-052 D0–D3 and Statement (A) / (B) hypothesis plus conclusion only. Document D = T-042 unrepaired S10 equality, S12, closure hypotheses, L42 S1 through S4, and S6 non-implications. No ORCH commentary. No gpt file. No T-051 or T-053 verdict file. THEORIST’s gpt output was not authority and was not inserted.

Authoritative spend is SUM of `estimated_usd` in `api_cost_ledger.jsonl`: $11.27978 after this call (27 lines). Dispatch SUM was $9.75807. Hard stop $85. Ledger `cumulative_usd` field 11.2798 is not rewritten and is not the authority.

REFEREE does not rubber-stamp the opus file. Accepted and rejected items are listed below. Local NetworkX checks are **not opus-backed**; they are labeled as such. No tested graph is a CE. They do not exercise V-minimality.

## Step-by-step audit

| step_id | status | critique |
|---|---|---|
| S1 | SOUND, reason MINOR | A, B well-defined and distinct by T-050 R15 / D0. Connectedness from (B) or L42.1. Conclusion “exactly two components, V(G)=A∪B” is true. Written reason “e is the only A–B edge” does not by itself exclude a third component of G−e. Correct reason: a third component of G−e would contain neither u nor v, hence would already be a component of G, contradicting connectedness. Cites R15 and (B) / L42.1, not unrepaired S10, not S12. |
| S2 | SOUND | (A) gives deg u = deg v = 3. δ(G[A])=2, u unique vertex of degree less than 3 in G[A]. Same for G[B]. |
| S3 | SOUND | G[A] in F by weak closure, smaller order, inherits the cycle condition, fails CE only at δ. V-minimality does not fire. Quantifier: every D0-bridge, both sides. Gloss “exactly why L42.2 stops at degree 3” is loose, not a new theorem. |
| S4 | SOUND | x, y distinct and in A. δ(X)≥3 iff both deg_G(x), deg_G(y) ≥ 4. Same for Y. |
| S5 | SOUND | A component of X with neither x nor y would already be a component of G[A], contradiction. At most two components; if disconnected, exactly two, one containing x and one containing y. Local S7G schematic confirms the shape (not a CE). |
| S6 table | SOUND | Each δ, order, and membership cell is correct. Neither closure puts G−u, G−v, G−{u,v}, X, or Y into F in general. F0 exception correct. In F0, S8 blocks the G−{u,v} / X / Y degree condition. Strong-closure “only if that parent graph is already in F” is the one-directional closure, written as if it were “only if”; MINOR ambiguity (T055-W2). Hereditary classes also have automatic induced-subgraph membership; not stated; does not change F0. |
| S7 | SOUND as candidate | If X is disconnected, the only edge leaving C_x is ux. V(G)∖C_x remains connected via u–y, u–v, C_y, G[B]. ncomp goes 1 to 2, so ux and uy are D0-bridges. (A) then gives deg x = deg y = 3. Does not forbid e. Does not use contraction, Lemma 2.1, or Corollary 2.2. Not a covert Corollary 2.2. Local S7G: ux, uy, uv, and the B-side analogue are D0-bridges; C_x is a component of G−ux; V(G)∖C_x connected. Local S7nonCE: on a non-CE, X can be disconnected with neighbour degrees 4 and 5 while ux, uy are still D0-bridges, so the degree conclusion needs (A), not merely a disconnected X. “Even less of a CE” is empty wording (T055-W5). |
| S8 | SOUND as candidate | If X in F and both degrees ≥ 4, then δ(X)≥3, X subgraph so no 2^k-cycle, smaller order, CE in F, contradicts D2, whether or not X is connected (D1 does not require connectedness). So at least one of deg x, deg y equals 3. Does not force both when X is connected. With S4, δ(X)=2 whenever X in F, in particular in F0. Does not forbid e. B-T054-3’s K5-side-minus-end with δ=3 does not contradict S8, because that schematic is not a CE. |
| S9 | SOUND | Replacing x−u−y by a new xy is forbidden suppression/contraction. If xy already present, the result is X, already in S6 / S7 / S8. A cycle through e would give a u–v path in G−e, contradicting S1; that is why Lemma 2.1 / Corollary 2.2 would forbid a bridge **if they applied**. They are not used. NOT CLOSED kept. The length 2^k+1 is the on-file HTML convention of T-042 line 18; any cycle through e already yields the path contradiction. Opus’s “2^k+1 not in the materials” is not a blocking gap. |
| S10 obstruction | SOUND as hedged; first sentence OVERCLAIM | Last sentences stand: no step uses the forbidden tools; these hypotheses do not, **by the reductions on file**, rule out a D0-bridge; not a proof that a bridged CE exists; not a proof that none exists. First sentence “every ordinary deletion” is unaudited beyond the six-row table (T055-W3). “No further degree constraint beyond S7 and S8 is proved here” is true as a “not proved here”, and understates the 3-core constraint that would follow in F0 / hereditary classes (T055-W4). |
| Status paragraph line 11 | OVERCLAIM | “The reductions that would continue the argument are …” reads as exhaustive. Not proved. Same T055-W3. Existence / nonexistence disclaimers in that paragraph are SOUND. |
| Section 2 non-claims | SOUND | Not a theorem of independence. Does not claim a CE, 2-edge-connectivity, Lemma 2.1, Corollary 2.2, CLOSED, or the conjecture. Explicitly says do not read S7 or S8 as 2-edge-connectivity. Omission: does not say the six-row list is not exhaustive (T055-W3). |
| B-T054-1,2,3,4 | SOUND as non-CE schematics | Locally verified. C4 present. Not CEs. Gold 7-check not run and not claimed. B-T054-1 correctly kept outside cubic-restricted (A) and not used to exercise (A) or (B) as a CE. B-T054-2 does not satisfy L42.2 and is not a counterexample to (A). B-T054-4 is the R1–R5 shape, not the side-of-a-bridge shape. Header “two local NetworkX graphs” versus three schematics in section 3 is a process MINOR (B-T054-3 run after the gpt call); not a math claim. |
| B-T054-5 | SOUND | Vacuity is not a proof that no CE exists and not a proof that no CE has a bridge. |
| Cite repaired connectedness | SOUND | Line 7 and S1 cite T-050 R1–R5 / R15 / R8–R14, never unrepaired T-042 S10. S12 not cited as closing 2-edge-connectivity. |
| NOT CLOSED / Call 1 | SOUND | Kept. Call 1 CLOSED not adopted. No transfer to cubic- or bipartite-restricted minimality. |
| Encoding / lock | SOUND as process | Note does not lock or encode S7, S8, (A), (B), Lemma 2.1, or Corollary 2.2. REFEREE also does not. |

## Adversarial local tests (not opus-backed; not a proof; no graph is a CE)

Script `/tmp/t055/local_checks.py`, run `taskset -c 6-7 venv/bin/python`. Output `/tmp/t055/local_out.txt`. ALL_LOCAL True, 54 checks, 0 fail after fixing a test-bug isolated vertex `z2` (that fail was a script error, not a graph fact). D0 implemented as ncomp(G−e) > ncomp(G) and checked equal to `nx.bridges`. C4 by 4-vertex subgraphs / simple cycles, not `cycle_basis` alone.

- B-T054-1: n=10, connected, cubic, D0-bridge sa–sb, ncomp 1 to 2, ends degree 3, each side δ=2 (subdivision vertex degree 2 in the side), sides not cubic, contains C4. Each side’s 3-core is empty. The whole graph’s 3-core is the graph itself. X = side minus end is connected with δ=2.
- B-T054-2: n=9, connected, δ=3, D0-bridge, ends degrees 4 and 5, sides δ 3 and 4, contains C4. Does not satisfy L42.2. Side-minus-end is K3 (δ=2) and K4 (δ=3).
- B-T054-3: n=11, connected, δ=3, D0-bridge, ends degree 3. K4-side neighbours of the end degree 3; that side minus end δ=2, 3-core empty. K5-side neighbours degree 4; that side minus end n=5, δ=3, connected, 3-core nonempty. Contains C4. Does not contradict S8.
- B-T054-4: K4 ⊔ K4, disconnected, cubic, δ=3, no D0-bridge, contains C4. Each component keeps every degree.
- S7G (two subdivided K4s attached at u, same on the v side, bridge uv): n=22, connected, cubic, contains C4. uv, ux, uy, vp, vq are D0-bridges. G−e has exactly two components A, B. G[A] connected, δ=2 at u. X has exactly two components, one containing x and one containing y. C_x is a component of G−ux; V(G)∖C_x connected; ncomp(G−ux)=2. deg x = deg y = 3 on this non-CE.
- S7nonCE (K4 and K5 attached at u, K4 on the v side, bridge uv): connected, δ=3, contains C4. uv, ug0, uh0 are D0-bridges. X disconnected. deg u=3, deg g0=4, deg h0=5. Shows S7’s degree conclusion is not a bare graph identity of “X disconnected”.
- 3-core empty on both sides of B-T054-1 does not remove the D0-bridge. Iterated ordinary deletion is not a forbidding reduction on this non-CE, and it is not a proof about CEs.

## Opus accepted / rejected

Accepted as substance: Q1 no forbidden tool, S7/S8 not Corollary 2.2; Q3, Q4, Q5, Q6, Q8, Q9 S7 and S8 SOUND; Q7 table cells SOUND; Q10 no missed reduction that **forbids** a bridge, 3-core / 2-degenerate sides in F0 or hereditary as an unaudited constraint that still does not forbid; Q12 first sentence of S10 and status exhaustiveness overclaim; Q13 non-claims and vacuity SOUND, missing “list not exhaustive”; Q14 schematics SOUND; Q15 NOT CLOSED, Call 1 not adopted, S12 not used as closing; Q16 S10 existence/nonexistence disclaimer and “no step uses contraction / Lemma 2.1 / Corollary 2.2”.

Rejected as blocking:

- Q2 as a gap that breaks S1. Conclusion SOUND; only the written reason is incomplete (T055-W1 MINOR).
- Q11 “2^k+1 unsupported”. On-file T-042 line 18 HTML convention. The path-in-G−e point needs only some cycle through e. Not a use of Lemma 2.1.
- Q7 “only if parent in F” as more than MINOR ambiguity.
- Any reading that the 3-core constraint forbids a D0-bridge, or that S7/S8 close 2-edge-connectivity.
- Required rewrite of T-054. REFEREE does not rewrite T-054. Optional tightening is listed as issues, not as a rewrite.

## Blocking issues

| issue_id | severity | exact_location | counterexample_or_gap | required_fix |
|---|---|---|---|---|
| T055-W3 | MINOR | T-054 line 11 status paragraph; S10 first sentence (line 73) | “Every ordinary deletion” and “the reductions that would continue … are” are unaudited / exhaustive. Only the six-row table is on file. | Read S10’s hedge “by the reductions on file” as the standing sentence. Do not promote the status paragraph to “no non-contraction proof exists”. Do not lock. Optional: name the six graphs, and say the list is not proved exhaustive. Do not rewrite T-054 from this report unless ORCH assigns a new note. |
| T055-W4 | MINOR | S6 / S10; unaudited | In F0 or a hereditary class, the 3-core of G[A] (iterated ordinary vertex deletion, no edge added) would be a smaller CE if nonempty, so both sides would be 2-degenerate. Also, no proper induced subgraph of a V-minimal CE in F0 has δ≥3. Neither forbids a D0-bridge. B-T054-1 has empty 3-cores on both sides and still has the bridge (not a CE). T-042 S6 is about L42 / weak closure alone. | Record as an unaudited constraint, not as a forbidding reduction, and not as Corollary 2.2. Do not encode. Do not lock. |
| T055-W1 | MINOR | S1, line 28, sentence beginning “Because G is connected and e is the only edge” | Conclusion true. Reason does not exclude a third component of G−e. Correct reason: such a component would already be a component of G. | Optional reason repair in a future note. Do not rewrite T-054 here. |
| T055-W2 | MINOR | S6 paragraph after the table, line 49 | “Strong closure would put a component … only if that parent graph is already in F” states the closure one way and reads as “only if”. | Optional: “closure yields membership of a component only from membership of its parent; it does not put a vertex-deleted subgraph into F.” |
| T055-W5 | MINOR | S7 closing paragraph, line 58 | “Even less of a CE” is empty wording. | Drop or ignore. Does not affect the S7 lead sentence. |
| T055-R1 | MAJOR standing | process | Do not lock or encode S7, S8, (A), (B), Lemma 2.1, Corollary 2.2, or the 3-core constraint. Do not write `verified_results`. Do not cite unrepaired T-042 S10. Do not cite T-042 S12 as closing 2-edge-connectivity. Do not rewrite T-042, T-050, T-052, T-054, or W1 FINAL. Do not adopt Call 1 CLOSED. Keep NOT CLOSED. Do not treat S7 or S8 as Corollary 2.2. Do not signal Track PIDs. Do not retry Track 2. Even a wording PASS remains CANDIDATE. ORCH must not self-promote. | Standing. |

## approved_statement_wording

Still `CANDIDATE_RESULT`. Not locked. Not `verified_results`. These are the lead sentences of S7 and of S8 only, under the hypotheses of T-054 section 0 and S1 through S6 (both closures, G a V-minimal CE in F, e a D0-bridge, X = G[A∖{u}] as in S4). They do **not** forbid a D0-bridge. They are **not** Corollary 2.2. Headings, the words “candidate, still does not forbid a bridge”, the S7 closing “even less of a CE”, S10, and the status paragraph are **not** approved.

**S7 lead, word for word:**
```
If \(X\) is disconnected, then \(\deg_G(x)=\deg_G(y)=3\).
```

**S8 lead, word for word:**
```
If \(X\in\mathcal{F}\), then at least one of \(\deg_G(x)\) and \(\deg_G(y)\) equals 3.
```

S10 first sentence: **null** (would not PASS word for word). Status-paragraph exhaustiveness: **null**. (A) and (B) themselves were already candidate-worded in T-053; this note does not create a new wording of them. L42 wording loop stays STOPPED.

## Recommended next action

Ingest T-055 as `OVERCLAIM_ONLY` / `CANDIDATE_RESULT`, with THEORIST’s `OBSTRUCTION_NO_PROOF` kept as a candidate description of the reductions on file. Do not lock. Do not encode. Do not write `verified_results`. Do not rewrite T-042, T-050, T-052, or T-054 from this receipt. Cite T-050 R1–R5, not unrepaired T-042 S10. Optional future note may hedge S10 / line 11 and record the F0 3-core constraint as not forbidding a bridge. Keep NOT CLOSED. Do not adopt Call 1 CLOSED. Do not treat S7 or S8 as Corollary 2.2. Do not signal Track PIDs. Do not call any running search UNSAT or a bound. Do not retry Track 2. T-043B remains EMPTY x2; no third Track 2 opus.
