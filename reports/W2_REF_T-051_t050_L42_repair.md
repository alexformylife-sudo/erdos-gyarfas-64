# W2 REFEREE T-051 — adversarial review of T-050 L42 repair

**Date:** 2026-11-29 16:24:40 CST
**Envelope:** `inbox/REFEREE_T-051.json` sha256 `4c86f16df3409bced9e8b5f7ef96b9dfa5936df98db4ae10ef4873f59611be14`
**Target:** `proofs/W2_THEO_T-050_L42_repair.md` sha256 `8cf64179415bdcf8ea5cb46e21179db5a6025b9d25ed5ff1e73b452bea5780fc` (not rewritten)
**Addendum:** `proofs/W2_THEO_T-050_selftest.py` sha256 `931643b22b3ccc030825de17f0fec6b16b91ab46fb00010b0e509eb771af99ac` (not rewritten)
**T-042:** `proofs/W2_THEO_T-042_lemma_attempt.md` sha256 `55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9` (unchanged, not rewritten)
**Claim level:** `CANDIDATE_RESULT`. Not locked. Not encoded. Not written to `verified_results`. No Track PID signaled. `brain_io/T050_gpt62sol_high_out.md` was not used as authority and was not placed in the opus prompt.

## Verdict

`OVERCLAIM_ONLY` on the repair note. Nothing is `FATAL_FLAW`. The two MAJOR repairs are actually done.

- T047-G1: repaired S10 R1–R5 replaces `δ(H)=δ(G)` with `δ(H)≥3`. The connectedness argument under strong closure is SOUND. Still candidate. Not L42.2.
- T047-G2: D0 is the required definition (deletion strictly increases the number of connected components). Under D0, every sentence of T-042 L42.1 S4 is SOUND. A and B in T-042 S1 are well-defined and distinct, including if G is disconnected. A disconnected bridgeless graph is not claimed connected by L42.1.
- T047-G3, G4, G5: substance repaired. NOT CLOSED is kept. Call 1 CLOSED is not adopted.
- L42.1 and L42.2, on D0, D1, D2, D3, are SOUND as a candidate. They are not a restatement of C1, and L42.1 is not repaired S10.
- `approved_statement_wording` is **null**. Section 7 is not PASSed word for word. The "in addition" sentence restates R1 more narrowly than R1 (it requires weak closure as well as strong). The non-implication paragraph is "what this lemma does not claim", not a proved independence. Do not lock. Do not encode. Do not write `verified_results`.

## External brain

Exactly one call. No `--emergency`. No `--no-stream`. No retry. Model was not switched. T-043 Track 2 prompt was not rerun.

```
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/tools/call_external_brain.py --caller REFEREE --task-id T-051 --round 10 --model claude-opus-5-5 --reasoning-effort high --system-file /workspace/erdos64_workspace/brain_io/T051_system.txt --prompt-file /workspace/erdos64_workspace/brain_io/T051_prompt.md --output-file /workspace/erdos64_workspace/brain_io/T051_opus_high_out.md
```

| item | value |
|---|---|
| status | OK, not EMPTY_CONTENT |
| timestamp_utc | 2026-11-29T08:22:43.867321+00:00 |
| wall | 235.01 s |
| prompt / completion tokens | 30898 / 25426 |
| estimated_usd | 1.32602 |
| SUM estimated_usd after this line | 7.98634 |
| hard stop | $85 not approached |
| `brain_io/T051_system.txt` sha256 | `44e5a010a620e14576860d1da083a2b484ba968fb6e1d741e0ecb4a43515ceab` |
| `brain_io/T051_prompt.md` sha256 | `fe621cdce5f20e7078cea3a1fe88989d8e7d8e05b64322eb6f25ad30e7306d32` |
| `brain_io/T051_opus_high_out.md` sha256 | `649eac76d05a8c201545a2f4851d2e2bddb9b729cf45bcd476efaea73c21c48a` |

Prompt contents, and nothing else: hostile system; on-file C1 from T-003 as comparison only; the full T-050 repair note; the full addendum. T-042 was not inserted, so that the opus would have to attack the repair on its own steps. No THEORIST or ORCH optimism was added as authority. The gpt T-050 output was omitted. No web search.

Opus disposition was GAP, not FALSE, and it found no false sentence in section 7. REFEREE does not rubber-stamp it. Several of its "blocking" items are the same class of claim T-047 already rejected, or they are "not in the prompt" rather than a hole in the note. Accepted and rejected items are listed below. This local line-check is opus-informed and independently checked; it is not a substitute for the opus file, which exists.

## Step-by-step

| step_id | status | critique |
|---|---|---|
| G1 R1–R5 repaired S10 | SOUND | R2: every neighbour of x in a component H lies in H, so deg_H(x)=deg_G(x)≥3, hence δ(H)≥3. Does not claim equality. B1 K4 ⊔ K5 has component deltas 3 and 4. R4: cycles of H are cycles of G. R5: strong closure, and a second component forces smaller order. Conclusion of connectedness under strong closure holds. Still candidate. Not locked. Does not forbid a bridge. Not L42.2. A class that is not strongly closed is outside R1; the note says so. |
| R6 / R7 citation of F0, S11, S12 | SOUND as a pointer, not a lock | F0 is defined in T-042 A1 (all finite simple graphs). S11's three classes are strongly closed: a component of a graph in F0, of a bipartite graph, or of a cubic graph stays in that class, because degrees in a component are preserved and bipartiteness is inherited. Opus called these unverifiable because T-042 was withheld from the prompt. Local check of T-042 confirms the definitions. R7 does not lock Corollary 2.2 and does not close contraction-scope. |
| G2 D0 | SOUND | Bridge iff n_comp(G−e) > n_comp(G), connected or not. Matches NetworkX `nx.bridges`. Explicitly not "deletion disconnects a connected graph". |
| G2 S4 (a)–(f) under D0 | SOUND | (a) Adjacent u,v lie in one component of G. (b) If G is disconnected, a component D not containing u exists, and v∉D. (c) e is not incident to D, no edge leaves D, G[D] is unchanged, so D is a component of G−e. Independent check: H = K4 ⊔ (K4—bridge—K4) has n_comp 2, n_comp(H−e) 3, far K4 remains a component of H−e. (d) D3, copied from T-042, quantifies over **any** component of H−e, not only the two sides. T-042 line 108 is that quantifier. Locally confirmed. (e) S4 already wrote δ(G[D])≥3. B2 M = K5 ⊔ (K4—bridge—K4) has far component delta 4 ≠ 3. (f) u∉D so |D|<n. Contradiction to D2. |
| G2 disconnected bridgeless | SOUND | L42.1's hypothesis fails, so connectedness is not claimed. K4 ⊔ K5 has no D0-bridge. Connectedness of such a V-minimal CE would need strong closure (R1), which this class need not have. |
| G2 R15 S1 A,B under D0 | SOUND | Adding uv to G−e decreases the component count iff u and v lie in distinct components of G−e, and decreases it by exactly 1. D0 says the count does decrease. So A and B are distinct, nonempty, and disjoint, even if G is disconnected. Independent check on H above: A≠B, v∉A, decrease = 1. Then T-042 S2–S3 still give deg = 3 from δ≥3 and V-minimality. REFEREE rechecked that argument under D0; it does not rest only on the T-047 status. |
| G3 R18–R19 / B4 | SOUND | Tautological, not vacuous, of the degree conclusion on any cubic graph. B4: cubic, D0-bridge exists, each side has a degree-2 vertex, so the cubic class fails weak closure. L42's weak-closure hypothesis fails for cubic-restricted minimality. R18's "the hypothesis G has a bridge can hold" is about cubic graphs, not about the existence of a cubic CE. Opus's demand that the full L42 hypothesis be instantiated on a cubic CE is impossible precisely because weak closure fails, and is not a gap. Repaired S10 / R1 still applies to the cubic class by strong closure; that is R6, not L42. |
| G4 R20–R22 | SOUND, one MINOR looseness | R20: every edge of every bipartite graph with an edge lies in no 2^k+1-cycle. R21 first bullet: if no bipartite CE, P is vacuous, and vacuity is not a proof of nonexistence and not a transfer. Second bullet: if a bipartite CE exists, P's conclusion is false of it. NOT CLOSED kept. Call 1 CLOSED not adopted. "Either way the conclusion cannot be asserted of a minimal bipartite CE without changing the statement" is loose in the empty case, where P is vacuously true. The residual (do not transfer the published proof, do not encode) does not depend on that looseness. Do not write P ⇔ no bipartite CE as if it proved the bipartite conjecture. |
| G5 R23–R24 | SOUND | Published contraction of a non-triangular cubic edge leaves the cubic class (deg 4). "Cannot be closed" is not a refutation of the Lemma 2.1 conclusion for cubic graphs. R24's last sentence is a non-claim, and it is true as a non-claim (K4 has 3-cycles; nothing was shown). Opus called it ill-formed; rejected. Triangle edges are the k=1 case of Lemma 2.1 and do not use contraction; T-042 S2 already said that. |
| Section 7 L42.1 and L42.2 | SOUND as candidate, not locked | On D0–D3 and V-minimality. Not C1 (E-minimal, every edge, V≥4 independent; an edge of degrees 3 and d≥4 is allowed by C1 and forbidden as a bridge by L42.2). Not repaired S10 (S10 needs strong closure and gives connectedness with or without a bridge; L42.1 needs weak closure and a bridge). B3 remains a class that is weakly closed and not strongly closed; it contains no CE. |
| Section 7 "If in addition F satisfies strong closure" | GAP, wording | R1 needs only strong closure. The section 7 sentence requires weak closure as well, because it sits under the L42 hypothesis. It is true, but it does not restate R1, and it does not cover the cubic class, which R6 correctly says R1 does cover. This is why section 7 is not PASSed word for word. |
| Section 7 non-implication paragraph | SOUND as "not claimed"; not a proved independence | The proof does not derive 2-edge-connectivity, absence of a bridge, equal sides, a 2^k-cycle, Lemma 2.1, or Corollary 2.2. "Equal sides" is the Theorem 2.3/2.5 language and is not defined in this note. A model of L42's hypotheses would be a CE, whose existence is open, so independence cannot be exhibited. Do not read the paragraph as a theorem of independence. Not a hole in L42.1/L42.2. |
| "Does not apply to cubic-restricted minimality" | SOUND for L42; do not apply it to R1 | Correct for L42.1/L42.2. Repaired S10 does apply to the cubic class. |
| Addendum | Not a proof | REFEREE ran `taskset -c 6-7 venv/bin/python proofs/W2_THEO_T-050_selftest.py`: exit 0, ALL_ASSERTIONS_PASSED, T-042 hashes unchanged. No tested graph is a CE. V-minimality is never exercised. B3 isomorphism check matches the written "up to isomorphism" class and is a real finite check of that class only. Code asserts some C4 in K4 ⊔ K5, not C4 in each component (both components do contain a C4). B5 graphs are not in the addendum; R20 does not need them. Symbol H is overloaded. None of this proves L42 or S10. |

## Adversarial tests run

- Line-check of the full T-050 note against T-042 S10, S1, S4, weak-closure quantifier (T-042 line 108), C1, and D0.
- Addendum rerun on cores 6–7, exit 0. Not a proof.
- K4 ⊔ K5: n_comp=2, no D0-bridge, deltas 3 and 4.
- K4 ⊔ (K4—bridge—K4): D0 holds, n_comp 2→3, far K4 is a component of G−e, A≠B, v∉A, adding the bridge decreases the component count by exactly 1.
- K5 ⊔ (K4—bridge—K4): far component delta 4.
- B3 class up to isomorphism: weak holds, strong fails (addendum).
- Cubic two once-subdivided K4s: D0-bridge, sides have degree 2 (addendum).
- One opus-high call, not rubber-stamped. gpt T-050 output not used as authority.

## Blocking issues

None MAJOR remaining on G1 or G2.

1. **T051-W1** MINOR. Section 7, "If in addition F satisfies strong closure". Restate R1 on strong closure alone, or do not present that sentence as repaired S10. Reason `approved_statement_wording` is null.
2. **T051-W2** MINOR. R21 "either way … cannot be asserted". In the empty case P is vacuously true. Keep the two bullets. Keep NOT CLOSED. Do not encode. Do not treat P as a proof that no bipartite CE exists.
3. **T051-W3** MINOR. Section 7 non-implication paragraph. Say "this lemma does not claim / does not prove" rather than a model-theoretic non-implication. Define "equal sides" if it is kept. Do not apply "does not apply to cubic-restricted minimality" to repaired S10.
4. **T051-W4** MINOR. Addendum. Optionally assert a C4 in each B1 component. Does not affect the lemma.
5. **T051-R1** MAJOR, standing. Do not lock L42 or repaired S10. Do not encode them, or Lemma 2.1 / Corollary 2.2 / Theorem 2.3 / Theorem 2.5, into any solver. Do not write `verified_results`. Selftest and opus are not a proof. T-042 still contains the unrepaired S10 equality and the word "vacuous"; do not cite T-042 alone as the repaired statement.

## approved_statement_wording

`null`. Section 7 is not PASSed word for word. L42.1 and L42.2 on D0–D3 remain `CANDIDATE_RESULT`. Even a later PASS would still require SCOUT before any originality or lock, and ORCH must not self-promote.

## Keep

- Contraction-scope residual NOT CLOSED.
- Call 1 "CLOSED for the published scope" not adopted.
- Do not adopt the T-047-rejected opus claims (NOT CLOSED is itself a GAP; L42.1 restates S10; A0 / Theorem 2.5 unverifiable as a required fix; T-042 selftest HTML entities). T-051 opus repeated the "not in the prompt" style of unverifiability for F0, S11, S14, Lemma 2.1 text, and D3 versus T-042; those were checked locally against T-042 and `dd.html` and are not blocking.

## Spend

Authoritative spend is SUM of `estimated_usd` in `api_cost_ledger.jsonl` = $7.98634 after the T-051 line ($1.32602). Dispatch SUM was $6.66032. Hard stop $85 not approached. Ledger was not rewritten. T-043B remains EMPTY ×2. No third Track 2 opus.

## Recommended next action

Ingest T-051 as OVERCLAIM_ONLY / CANDIDATE_RESULT. Record G1 and G2 as repaired in the T-050 note, not in T-042. Do not lock. Do not encode. Do not rewrite T-042 or T-050 from this receipt. Optional tightening of T051-W1–W3 if a word-for-word statement is wanted later. Do not signal Track PIDs. Do not call any running search UNSAT or a bound.
