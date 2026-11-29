# T-023 REFEREE independent opus review: candidate reconstruction of Ducoffe–Dumitru Theorem 2.5

**Task.** T-023. Independent adversarial review of `proofs/R05_THEO_T-018_dd_thm25.md` (sha256 `046dd370258b51545f50ee3b3934eeeb8352cdaab72d08278035de436a5b40dd`) against the primary texts `papers/dd.pdf` p. 2–3 and `papers/dd.html`, arXiv:2609.28594v1 (PDF sha256 `d66263328ea923cc5b012d1f8895a6a0f3b4c6f4783fa62009e936b2cff22b02`, HTML sha256 `5fe6d3584c4816992f6a3a5bc42eea69507798f614a68975cc5ae8ffd94767b4`). Residual id: `DUCOFFE-THM-2-5-OMITTED`. Claim level remains `CANDIDATE_RESULT`.

**Reviewer.** REFEREE. This is the single user-authorised override of the overnight no-opus-retry rule: one `claude-opus-5-5` call, `--reasoning-effort high`, default SSE streaming, no `--no-stream`, no `--emergency`. T-019 is background only and was not treated as authoritative; it was not included in the brain prompt. THEORIST did not self-PASS. Nothing was written into `verified_results`. T-011 and T-012 were not modified. Date of this report: 2026-11-29 06:20 CST (Asia/Shanghai).

**Brain call (recorded).** Tool status `OK`. Model `claude-opus-5-5`, reasoning effort `high`, stream default on. Wall time 121.05 s. Prompt tokens 26288, completion tokens 14238, estimated cost \$0.8324, cumulative after this call \$1.0993. Output: `brain_io/T023_opus_high_out.md`. Call log: `brain_io/T023_opus_high_call.log`. Ledger row timestamp `2026-11-28T22:19:35.490421+00:00` in `api_cost_ledger.jsonl`. No second attempt, no model switch.

The zero-bias prompt is in `brain_io/T023_system.txt` and `brain_io/T023_prompt.md`. It contained the published Lemma 2.1, Corollary 2.2, Theorem 2.3 (for the “very similar” comparison only), the paragraph preceding Theorem 2.5, Theorem 2.5 itself, the omission sentence, and the full T-018 write-up. It did not include T-019’s verdict or any optimistic THEORIST or ORCH assessment.

---

## Verdict summary

| item | verdict | one-line reason |
|---|---|---|
| T-018 reconstruction, after independent opus line-check | **ACCEPT_WITH_CAVEATS** | S1–S9 are sound in both models as a *candidate* fill-in; no FATAL gap was found; this remains a reconstruction, not a locked theorem |
| Residual `DUCOFFE-THM-2-5-OMITTED` | **CANDIDATELY CLOSED** | The omitted-proof residual is not still open and is not replaced by a new blocking issue |
| Refusal of Corollary 2.2 / Lemma 2.1 | **SOUND** | Those results are not used in S1–S9; contraction is not class-preserving, and a no-bridge argument would forbid the unique-bridge alternative |
| Model C / Model F separation, and S8C vs S8F | **SOUND**, not interchangeable | Different hypotheses at S4, S6, and S8; a 2-core need not be cubic, and Model F has no degree cap 3 |
| Ducoffe–Dumitru, Theorem 2.5 (overall) | **ACCEPT_WITH_CAVEATS** as a preprint *candidate reconstruction* only | Confirmed independently of T-019; still not locked |

This is not `ACCEPT` without caveats, not `REJECT`, not `GAP`, and not `REVIEW_INCOMPLETE`.

---

## 0. Scope and non-claims

This review does not lock Theorem 2.5, Theorem 2.3, Lemma 2.1, or Corollary 2.2, and it does not write any of them into `verified_results`. It does not encode those statements into the running cubic-bipartite \(n=60\) job or any currently running search, and it does not start a second \(n=60\) or authorise \(n=62\). It does not stop, restart, or modify T-011 or T-012. It does not reopen C1–C4, T-014/T-015, or T-016/T-017. Self-tests on non-CEs are not a lemma PASS.

T-019 remains on file as a prior *local* line-check. This report is an independent model review, not a rubber-stamp of that verdict. Historical T-019 files are left in place.

---

## 1. Independent audit of S1–S9

The opus audit tried to break each written step in both models and found no FATAL or logical error. The remarks below are the official REFEREE record of that audit, checked against the primary text and the T-018 write-up. Minor wording defects are recorded; they do not reopen the residual.

### S1. Connectedness — SOUND (both models)

A component of a disconnected cubic CE is itself a smaller cubic CE. In Model F, a component is an induced subgraph, hence in \(\mathcal{F}\), and has minimum degree at least 3.

### S2. The 2-edge-connected alternative — SOUND

Immediate from S1: a connected graph with no bridge is 2-edge-connected.

### S3. Notation and degrees — SOUND

Matches the published statement. In Model C the attachment vertex has degree 2 in its side and every other vertex of the side has degree 3. In Model F the attachment degree drops by 1 and remains at least 2. A bridge lies on no cycle, so both sides are \(2^k\)-cycle-free.

### S4F. Copying construction, Model F — SOUND

Hereditariness, disjoint-union closure, and bridge-addability put \(G^\star\) in \(\mathcal{F}\); minimum degree at least 3 is restored at the new bridge ends; no \(2^k\)-cycle uses that bridge. A MINOR unstated convention is that \(\mathcal{F}\) is closed under isomorphism, so that a disjoint copy of \(G[A]\) still lies in \(\mathcal{F}\). This is standard and does not affect the argument.

### S4C. Stub-joining, Model C — SOUND

The same graph \(G^\star\) is 3-regular and \(2^k\)-cycle-free, hence a cubic CE of order \(2|A|\). The parenthetical about “a merely bridge-addable class that is not cubic” is unused and poorly phrased (MINOR wording). The argument does not depend on it.

### S5. Equal order — SOUND (both models)

If one side is strictly smaller, \(G^\star\) is a same-model CE of strictly smaller order. Because \(e\) was arbitrary in S3, this holds for every bridge, which S7 needs.

### S6. Equal size — SOUND in Model F; vacuous in Model C

In Model F, at equal order, a strictly smaller side-size yields a same-order smaller-size CE. In Model C the handshaking lemma already forces \(|E(A)|=(3|A|-1)/2\), so equal order implies equal size and the comparison is empty. The write-up says “both models” without noting this. MINOR; the written comparison remains valid.

### S7. Uniqueness of the bridge — SOUND, with a MINOR definition-order defect

The intended arithmetic is correct: a second bridge \(f\) in \(G[A]\) would have one side strictly smaller than \(A\), contradicting S5. Corollary 2.2 and Lemma 2.1 are not used, and the one remaining bridge is not forbidden.

The write-up defines \(C\) as “the component of \(G\setminus f\) that is contained in \(A\)” and only afterwards argues that one component is contained in \(A\). As written, that order is sloppy. The correct order, which repairs the step without changing it, is: \(G\setminus f\) has two components; one contains \(u\) and, via \(e\) and the connected graph \(G[B]\), all of \(B\); let \(C\) be the other component; then \(C\subseteq A\setminus\{u\}\), so \(|C|<|A|\); S5 applied to \(f\) then gives \(|C|=|A|\), a contradiction. A two-bridge hand check is consistent: if \(G\setminus\{e,f\}\) has nonempty middle block \(M\), equal sides at both bridges would require \(|A|=|M|+|B|\) and \(|B|=|A|+|M|\), hence \(M=\emptyset\). This is a MINOR write-up defect, not a new hole replacing the residual.

### S8F. 2-degeneracy, Model F — SOUND in the main line

A nonempty 2-core of a side is an induced subgraph in \(\mathcal{F}\) with minimum degree at least 3 and smaller order, hence a smaller CE in \(\mathcal{F}\). This is a minimality claim. The parenthetical “pitfall” about adding edges when passing from an arbitrary subgraph to an induced subgraph is unused and misleading: adding edges cannot create a \(2^k\)-cycle in a subgraph of a \(2^k\)-cycle-free graph. MINOR wording; the main line is unaffected.

### S8C. 2-degeneracy, Model C — SOUND, complete, and not interchangeable with S8F

The unique degree-2 vertex cannot lie in any subgraph of minimum degree 3; every other vertex of such a subgraph already has degree exactly 3 in the side, so no edge can leave the subgraph; the side is connected and still contains the degree-2 vertex, a contradiction. The argument covers subgraphs and induced subgraphs. It does not produce a smaller cubic CE, and it cannot be swapped with S8F: a 2-core need not be cubic, and Model F has no degree cap 3.

An additional observation, which does not change the verdict: this degree-cap argument does not use minimality or the CE property. It holds for either side of a bridge in any cubic graph. In Model C, published conclusion (3) is therefore formal rather than a minimality consequence; equal order, equal size, and uniqueness still use minimality.

### S9. Conclusion — SOUND as a candidate, not a self-PASS

The write-up accounts for every published conclusion of Theorem 2.5 and does not claim Theorem 2.3 extras (unique cut-vertex, attachment degrees, or 2-degeneracy of \(G[A\cup\{v\}]\)).

---

## 2. Model separation and the forbidden no-bridge path

Models C and F are correctly separated. They use different hypotheses at S4, S6, and S8, and the write-up does not cross them. S8F fails in Model C because cubic graphs are not hereditary and a 2-core with \(\delta\ge 3\) need not be cubic. S8C fails in Model F because there is no degree cap 3 (the two-\(K_{3,3}\) plus bridge shape shows a 3-core that only minimality can exclude).

Nothing in S1–S9 uses Lemma 2.1 or Corollary 2.2. The refusal is sound: edge contraction does not stay inside the cubic class, or inside a class such as the bipartite graphs; a CE that is merely minimal inside \(\mathcal{F}\) need not be minimal among all CEs; and a no-bridge conclusion would contradict the unique-bridge alternative that Theorem 2.5 itself allows.

The candidate’s reading of “minimal cubic counter-example” as lex-minimal among cubic CEs is the correct one for the unique-bridge path. A cubic graph that is already minimal among *all* CEs is also minimal among cubic CEs, so Model C still covers that stricter object; if Corollary 2.2 applied to it, the first alternative (no bridge) would hold and the unique-bridge path would be unused.

---

## 3. Residual status

S1–S9 still account for every published conclusion, in both models, without a new hole inside the argument. The residual `DUCOFFE-THM-2-5-OMITTED` remains **candidately closed**. The MINOR defects (S7 definition order, two unused parentheticals, the “S10C” typo, unstated isomorphism / hereditary / edge-deletion conventions, and the vacuousness of S6 in Model C) do not replace it.

The two MAJOR caveats stand, and the primary text gives no reason to weaken them: this is a reconstruction of an omitted proof in a 2026 preprint, and nothing in the paper authorises encoding the statement into the running cubic-bipartite \(n=60\) job or any currently running search.

---

## 4. Adversarial checks (not a substitute for the line-check)

The opus audit was done by hand and ran no code. The following were used only as consistency or essential-hypothesis checks, all on non-CEs or purely formal shapes, and are not a lemma PASS.

- Two bridges: the middle-block parity argument is consistent with S7.
- A disconnected cubic side would allow a \(K_4\) 3-core; S8C excludes that only through connectedness of \(G[A]\), so connectedness is essential there.
- The candidate’s self-tests A–C (two subdivided \(K_4\) blocks; unequal sides and two bridges; two \(K_{3,3}\) plus a bridge) check out arithmetically on non-CEs and illustrate that S8F is a minimality statement and that S8C does not transfer to Model F.
- S4F fails without bridge-addability, and S8F fails without hereditariness, confirming that both Model F axioms are used.

---

## 5. Residual issues, even after this review

### This is a reconstruction — MAJOR for claim level

The authors did not write these steps. Keep the statement at `CANDIDATE_RESULT`. Do not lock it or write it into `verified_results`.

### Scope and encoding — MAJOR for encoding

Do not encode Theorem 2.5, Lemma 2.1, Corollary 2.2, Theorem 2.3, a strict \(>2/3\) bound, the T-003 C4 equality case, or Ducoffe–Dumitru (C2)/(C3) into the running cubic-bipartite \(n=60\) job or any currently running search. Do not start a second \(n=60\). In Model C, published conclusion (3) is formal for any cubic graph with a bridge, so hard-wiring that clause is pointless; equal order, equal size, and uniqueness would still need a later, separate ORCH encoding decision. This review does not open that decision, and it does not alter T-011 or T-012.

### S7 definition order — MINOR

Define \(C\) as the component of \(G\setminus f\) not containing \(u\), then deduce \(C\subseteq A\setminus\{u\}\). Does not reopen the residual.

### S8F and S4C parentheticals — MINOR

Delete or correct the unused “pitfall” remark in S8F, and delete the unused parenthetical in S4C, if the note is revised.

### Section 2 typo “S10C” — MINOR

The degree-cap argument is S8C. Correct the cross-reference if the note is revised.

### Unstated conventions, and S6 in Model C — MINOR

State that \(\mathcal{F}\) is closed under isomorphism, that “hereditary” is used as closure under induced subgraphs (which also covers the stronger “all subgraphs” reading), and that \(G\setminus e\) is edge deletion. Note that S6 is vacuous in Model C.

---

## 6. Encoding guidance (Track A)

Prepare nothing from this review for the running cubic-bipartite \(n=60\) job, or for any currently running cubic- or bipartite-restricted encoding. Do not hard-wire Theorem 2.5. Do not stop, restart, or modify T-011 or T-012, and do not authorise \(n=62\) or a second \(n=60\). A later encoding decision, if any, is for ORCH and is not opened here.

---

## 7. Approved candidate wording (not for `verified_results`)

The following may be recorded only as a `CANDIDATE_RESULT`, and only with the caveats above.

> Let \(G\) be a lexicographically minimal cubic counter-example, or a lexicographically minimal counter-example in a class \(\mathcal{F}\) that is closed under isomorphism, under induced subgraphs, under disjoint unions, and under adding an edge between two distinct components. Then either \(G\) is 2-edge-connected, or \(G\) has a unique bridge \(e\) such that the two components \(A,B\) of \(G\setminus e\) satisfy \(|A|=|B|\) and \(|E(A)|=|E(B)|\), and both induced subgraphs \(G[A]\) and \(G[B]\) are 2-degenerate. This is a candidate reconstruction of the omitted proof of Ducoffe–Dumitru Theorem 2.5 (arXiv:2609.28594v1). The argument uses a copying construction, not Lemma 2.1 or Corollary 2.2. It is not a locked theorem, and it is not authorised for encoding in any currently running search.

---

## 8. Relation to T-019 and earlier reports

This report does not amend the local T-019 line-check in `reports/R05_REF_T-019_thm25.md`, except to record that an independent `claude-opus-5-5` high-reasoning review reached the same overall verdict (`ACCEPT_WITH_CAVEATS`, residual candidately closed) and added the MINOR S7 definition-order remark, the correction of the S8F parenthetical, and the observation that Model C conclusion (3) is formal for any cubic graph with a bridge. It does not amend T-015, T-017, or the C1–C4 / Theorem 3.7 verdicts of T-005B. Historical reports and receipts are left in place. The standing no-opus-retry rule is again in force after this single authorised call.
