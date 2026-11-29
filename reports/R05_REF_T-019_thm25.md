# T-019 REFEREE line-check: candidate reconstruction of the omitted proof of Ducoffe–Dumitru Theorem 2.5

**Task.** T-019. Line-check of `proofs/R05_THEO_T-018_dd_thm25.md` (sha256 `046dd370258b51545f50ee3b3934eeeb8352cdaab72d08278035de436a5b40dd`) against the same primary texts: `papers/dd.pdf` p. 3 and `papers/dd.html`, arXiv:2609.28594v1 (PDF sha256 `d66263328ea923cc5b012d1f8895a6a0f3b4c6f4783fa62009e936b2cff22b02`, HTML sha256 `5fe6d3584c4816992f6a3a5bc42eea69507798f614a68975cc5ae8ffd94767b4`). Residual id: `DUCOFFE-THM-2-5-OMITTED`. Claim level remains `CANDIDATE_RESULT`.

**Reviewer.** REFEREE, local line-check only. No external-brain call (claude-opus-5-5 was not retried; gpt-6.2-sol was not used). THEORIST did not self-PASS. Nothing was written into `verified_results`. T-011 and T-012 were not modified. Date of this report: 2026-11-29 01:04 CST (Asia/Shanghai).

**Focus requested.** Section 4 as a whole; the separation of Model C (minimal cubic CE) from Model F (minimal CE in a hereditary, bridge-addable, disjoint-union-closed class, including bipartite graphs); the refusal to copy Theorem 2.3’s appeal to Corollary 2.2 / Lemma 2.1; and S8C (cubic 2-degeneracy by the degree cap 3 plus connectedness of the side, not interchangeable with S8F).

---

## Verdict summary

| item | verdict | one-line reason |
|---|---|---|
| T-018 reconstruction of Theorem 2.5 (S1–S9, both models) | **ACCEPT_WITH_CAVEATS** | The written case analysis is complete and sound as a *candidate* fill-in of the omitted proof; it is still not a published argument and not a locked theorem |
| Residual `DUCOFFE-THM-2-5-OMITTED` | **CANDIDATELY CLOSED** | S1–S9 account for every published conclusion in both models, without Corollary 2.2 and without a new hole inside the argument |
| Refusal to copy Corollary 2.2 / Lemma 2.1 | **SOUND** | Contraction is not class-preserving for cubic or bipartite graphs, and a no-bridge argument would forbid the unique-bridge alternative that Theorem 2.5 itself allows |
| S8C (cubic 2-degeneracy) | **SOUND**, not interchangeable with S8F | A 2-core of a cubic side need not be cubic; the degree-cap argument is the correct replacement and is not a smaller cubic CE |
| Ducoffe–Dumitru, Theorem 2.5 (overall) | **ACCEPT_WITH_CAVEATS** as a preprint *candidate reconstruction* only | The omitted-proof residual is candidately closed; the theorem is still not locked |

This is not `ACCEPT` without caveats, not `REJECT`, and not `GAP`. The residual is candidately closed; it is not still open, and it is not replaced by a new blocking issue inside the reconstruction.

---

## 0. Scope and non-claims

This review does not lock Theorem 2.5, Theorem 2.3, Lemma 2.1, or Corollary 2.2, and it does not write any of them into `verified_results`. It does not reopen C1–C4, T-014/T-015, or T-016/T-017. It does not fill or reopen the after-\(q=2\) “at least two neighbours” compression in Theorem 2.3; that residual was not used here and does not block S1–S9. It does not stop, restart, or modify T-011 or T-012, and it does not authorise \(n=62\). It does not recommend encoding Theorem 2.5, or any of the statements named above, into the running cubic-bipartite \(n=60\) job or any currently running search, even though the published statement covers cubic graphs and classes that include bipartite graphs.

Self-tests in T-018 are on non-CEs (each contains a \(C_4\)). Consistency on a non-CE is not a proof of Theorem 2.5, and is not used below to ACCEPT anything.

The published text, quoted from the HTML and checked against PDF p. 3, states Theorem 2.5 and then says only: “The proof is very similar to that of Theorem 2.3, and therefore it is omitted.” Even a sound write-up remains a reconstruction of steps the authors did not write.

---

## 1. Models, replacements, and the forbidden no-bridge path

The preceding paragraph of the paper states that bipartite graphs and cubic graphs are not stable under edge contractions, so Lemma 2.1, Corollary 2.2, Theorem 2.3, and Corollary 2.4 cannot be applied to minimal bipartite CEs or to minimal cubic CEs, and then offers “a slightly weaker result” for cubic graphs and for bridge-addable classes that are hereditary and closed under disjoint unions. T-018’s reading of “minimal cubic counter-example” as lex-minimal among *cubic* CEs, in parallel with minimality inside \(\mathcal{F}\), is the correct one. A general-graph minimal CE that happened to be cubic would, if Corollary 2.2 applied to it, have no bridge at all, and the unique-bridge alternative would be vacuous.

Two independent reasons, both already flagged by the authors, forbid copying Theorem 2.3’s appeal to Corollary 2.2 / Lemma 2.1:

- Lemma 2.1 contracts an edge, which need not stay inside the cubic class or a bipartite class.
- Theorem 2.5 *allows* a unique bridge. An argument whose endpoint is “there is no bridge” cannot be copied as a whole.

The replacements in Section 2 of the candidate are correctly matched to the models. In Model F, hereditariness supplies induced sides and the 2-core; disjoint unions plus bridge-addability supply the two-copy-plus-bridge graph \(G^\star\). In Model C the class is neither hereditary nor bridge-addable (adding a bridge would raise two degrees to 4); the replacement is stub-joining two copies of a side, each 3-regular except for one degree-2 vertex, which is again cubic. The two 2-degeneracy arguments (S8F versus S8C) are not interchangeable, and the write-up does not swap them.

The word “hereditary” is not further expanded in the paper. The reconstruction uses only closure under induced subgraphs. That reading is the standard one, and it is sufficient for every step that invokes the axiom. The 2-core is an induced subgraph, so the same steps remain available if the authors meant the stronger convention “closed under all subgraphs.” This underspecification is a minor caveat, not a hole.

A labelling typo in Section 2 cites “S10C below” for the cubic degree-cap argument; the actual step is S8C. The typo does not affect the proof.

---

## 2. Step-by-step audit of T-018, Section 4

### S1. Connectedness — SOUND (both models)

In Model C, every component of a disconnected 3-regular graph is itself 3-regular and \(2^k\)-cycle-free, hence a smaller cubic CE. In Model F, every component is an induced subgraph, lies in \(\mathcal{F}\), and inherits minimum degree at least 3, hence is a smaller CE in \(\mathcal{F}\). The published dichotomy (2-edge-connected versus a unique bridge) already presupposes connectedness, so this preliminary is necessary and correctly supplied.

### S2. The 2-edge-connected alternative — SOUND

If \(G\) is connected and has no bridge, it is 2-edge-connected, which is the first alternative of the published statement. The remainder correctly assumes at least one bridge.

### S3. Notation for an arbitrary bridge — SOUND

The notation \(e=uv\), with sides \(A,B\) of \(G\setminus e\), matches the published statement. The count \(|E(G)|=|E(A)|+|E(B)|+1\) is immediate. In Model C, \(\deg_{G[A]}(u)=2\) and every other vertex of \(A\) has degree 3. In Model F, \(\deg_{G[A]}(u)=\deg_G(u)-1\ge 2\), and every other vertex of \(A\) keeps degree at least 3. No cycle of \(G\) can use the bridge, so both sides are \(2^k\)-cycle-free. A one-vertex side is impossible in either model (\(\delta(G)\ge 3\)).

### S4F. Copying construction, Model F — SOUND

\(G^\star\) is the disjoint union of two copies of \(G[A]\), plus the new edge \(uu'\). Hereditariness puts \(G[A]\) (an induced subgraph of \(G\)) in \(\mathcal{F}\); closure under disjoint unions and bridge-addability then put \(G^\star\) in \(\mathcal{F}\). Minimum degree at least 3 is restored at \(u\) and \(u'\), and no \(2^k\)-cycle can use the new bridge, so \(G^\star\) is a CE in \(\mathcal{F}\) of order \(2|A|\) and size \(2|E(A)|+1\). The construction does not use contraction.

### S4C. Copying construction, Model C — SOUND

The same graph \(G^\star\) is 3-regular, because \(\deg_{G^\star}(u)=3\) and every other vertex already had degree 3 in its side, and is \(2^k\)-cycle-free by the same unique-bridge reason. Thus \(G^\star\) is a cubic CE of order \(2|A|\) and size \(2|E(A)|+1\). This does not require the \(\mathcal{F}\)-axioms, and it does not claim to stay inside a merely bridge-addable non-cubic class.

### S5. Equal order — SOUND (both models)

The construction applies to either side of an arbitrary bridge. If \(|A|<|B|\), then \(G^\star\) is a CE in the same model of order \(2|A|<|A|+|B|=|V(G)|\), contradicting minimality. Therefore \(|A|=|B|\), for every bridge. This is the correct analogue of the copying step in Theorem 2.3, with the Model C / Model F replacements in place of the cut-vertex copying used there. The \(q=3\) degree-count of T-016 is not used, and is not needed.

### S6. Equal size — SOUND (both models)

Once \(|A|=|B|\), the graph \(G^\star\) has the same order as \(G\). If \(|E(A)|<|E(B)|\), then \(|E(G^\star)|=2|E(A)|+1<|E(A)|+|E(B)|+1=|E(G)|\), contradicting lex-minimality of size at this order. Therefore \(|E(A)|=|E(B)|\), again for every bridge. (In Model C this size equality is in any case forced by the handshaking lemma once the orders are equal, because both \(G\) and \(G^\star\) are cubic of the same order, and \(|E(A)|=(3|A|-1)/2\). The written comparison remains valid; it is merely redundant for cubic graphs.)

### S7. Uniqueness of the bridge — SOUND (both models)

If \(f\neq e\) is a second bridge, it cannot meet both \(A\) and \(B\). If \(f\) lies in \(G[A]\), the component \(C\) of \(G\setminus f\) that does not contain \(u\) is contained in \(A\), does not contain \(u\), and does not meet \(B\), so \(|C|<|A|\). The two sides of \(f\) are \(C\) and \(V(G)\setminus C\). By S5 they have equal order, and \(|V(G)|=2|A|\), hence \(|C|=|A|\), a contradiction. The argument still holds if \(f\) is incident to \(u\). It is the correct analogue of cut-vertex uniqueness in Theorem 2.3, and it does not use Corollary 2.2 or forbid the one remaining bridge.

### S8F. 2-degeneracy of both sides, Model F — SOUND

If \(G[A]\) is not 2-degenerate, its 2-core \(H\) is a nonempty induced subgraph of \(G[A]\) (hence of \(G\)) with \(\delta(H)\ge 3\), is \(2^k\)-cycle-free, and has order at most \(|A|<|V(G)|\) because \(B\) is nonempty. Hereditariness puts \(H\) in \(\mathcal{F}\), so \(H\) is a smaller CE in \(\mathcal{F}\). The same holds for \(G[B]\). If \(H\) is disconnected, any component would likewise be a smaller CE in \(\mathcal{F}\). This is a minimality claim, not a formal consequence of “two equal sides and a bridge” in a graph of minimum degree 3; that distinction is correctly drawn.

### S8C. 2-degeneracy of both sides, Model C — SOUND, and not interchangeable with S8F

The Model F argument is unavailable: a 2-core of \(G[A]\) with minimum degree at least 3 need not be cubic, so it is not a smaller *cubic* CE. The replacement is correctly the degree cap.

The graph \(G[A]\) is connected, \(\deg_{G[A]}(u)=2\), and \(\deg_{G[A]}(w)=3\) for all \(w\in A\setminus\{u\}\). If \(H\) is a nonempty subgraph of \(G[A]\) with \(\delta(H)\ge 3\), then \(u\notin V(H)\) because \(\deg_{G[A]}(u)=2\). Every vertex \(w\) of \(H\) therefore satisfies \(3=\deg_{G[A]}(w)\le\deg_H(w)\le\deg_{G[A]}(w)\), so every \(G[A]\)-edge incident to \(w\) is an edge of \(H\). Thus \(G[A]\) has no edge from \(V(H)\) to \(A\setminus V(H)\). But \(A\setminus V(H)\) is nonempty (it contains \(u\)) and \(G[A]\) is connected, a contradiction. Therefore no such subgraph exists, and \(G[A]\) is 2-degenerate; likewise \(G[B]\).

This argument uses subgraphs, which is the correct definition of 2-degeneracy, and it does not produce a smaller cubic CE. It cannot be swapped with S8F, and the write-up does not swap them.

### S9. Conclusion — SOUND as a candidate, not a self-PASS

In both models, either \(G\) has no bridge and is 2-edge-connected, or the unique bridge \(e\) has equal-order, equal-size sides, and both induced subgraphs \(G[A]\) and \(G[B]\) are 2-degenerate. That is precisely the published statement. The note does not claim a unique cut-vertex, attachment-degree constraints, or 2-degeneracy of the blocks \(G[A\cup\{v\}]\) rather than of \(G[A]\); those belong to Theorem 2.3 and are correctly omitted.

---

## 3. Completeness of the published conclusions

S1–S9 account for every published conclusion of Theorem 2.5, in both models named in the statement, without appealing to Lemma 2.1 or Corollary 2.2, and without forbidding the unique bridge that the theorem allows. There is no residual case (a second bridge, unequal sides, or a 3-core on a side) left unhandled inside the dichotomy. The residual `DUCOFFE-THM-2-5-OMITTED` is therefore **candidately closed**. It is not replaced by a new blocking issue inside the reconstruction. The standing caveats below are restrictions on claim level, encoding, and the fact of reconstruction, not holes in S1–S9.

---

## 4. Adversarial checks (not a substitute for the line-check)

The following were checked with NetworkX 3.7 on 2026-11-29, Asia/Shanghai. All input graphs contain a \(C_4\) (or, for Petersen, an 8-cycle) and are not CEs. Consistency here is not a lemma PASS.

- Two subdivided \(K_4\) blocks joined by a bridge: 3-regular, order 10, unique bridge, sides of order 5 and size 7, both 2-degenerate with degrees \((2,3,3,3,3)\). Matches S5–S7 and S8C on a non-CE.
- Subdivided \(K_4\) joined to a subdivided triangular prism: 3-regular, order 12, unique bridge, side-orders \(5,7\). The stub-joining copy of the smaller side has order \(10<12\), which is the comparison used in S5 (no contradiction arises, because the graph is not a CE).
- A 3-regular path of a twice-subdivided \(K_4\) between two subdivided \(K_4\) blocks: order 16, *two* bridges, each with side-orders \(5,11\). Matches the uniqueness arithmetic of S7: two bridges cannot both have equal-order sides.
- Two copies of \(K_{3,3}\) joined by a bridge: bipartite, minimum degree 3, unique bridge, equal sides of order 6 and size 9, each side *not* 2-degenerate (2-core of order 6). This does not contradict S8F, because the parent is not a CE and the 2-core contains 4-cycles. It shows that 2-degeneracy in Model F is a minimality claim. The same configuration is impossible in Model C (the bridge endpoints have degree 4).
- \(K_4\), the Petersen graph, and the cube \(Q_3\): cubic and 2-edge-connected (no bridges), which is the first alternative of the statement, again on non-CEs.

A one-vertex or one-edge side is incompatible with \(\delta\ge 3\), as already noted under S3. Under the degree cap of Model C, a connected side with a single degree-2 vertex cannot contain a subgraph of minimum degree 3, which is exactly S8C; no counter-model to that step was found.

---

## 5. Residual issues, even after accepting the reconstruction

### This is a reconstruction — standing caveat, MAJOR for claim level

The authors did not write these steps. Similarity to Theorem 2.3 was a legitimate guide to the copying, equal-order, equal-size, uniqueness, and degeneracy *shape*, not a licence to treat the reconstruction as a published proof. The residual is candidately closed; the statement must remain a `CANDIDATE_RESULT` and must not be locked or entered into `verified_results`.

### Scope and encoding — standing restriction, MAJOR for encoding

Even though the published statement covers cubic graphs and classes that include bipartite graphs, this review does not authorise encoding Theorem 2.5, Lemma 2.1, Corollary 2.2, Theorem 2.3, a strict \(>2/3\) bound, the T-003 C4 equality case, or Ducoffe–Dumitru (C2)/(C3) into the running cubic-bipartite \(n=60\) job or any currently running search. A later encoding decision, if any, is for ORCH, and must not alter T-011 or T-012 in this task.

### Section 2 typo “S10C” — MINOR

Section 2 cites the cubic degree-cap argument as “S10C below”; the actual step is S8C. Correct the cross-reference if the note is revised. This does not reopen the residual.

### “Hereditary” not expanded in the paper — MINOR, handled

The reconstruction uses only induced-subgraph closure, which is sufficient and remains valid under the stronger “all subgraphs” reading. Not a blocking gap.

### Theorem 2.3 after \(q=2\) compression — not this residual

The slight write-up compression “at least two neighbours in each component” in Theorem 2.3 was not used, and does not block S1–S9. It is left as it stood after T-017.

---

## 6. Encoding guidance (Track A)

Prepare nothing from this review for the running cubic-bipartite \(n=60\) job, or for any currently running cubic- or bipartite-restricted encoding. Do not hard-wire Theorem 2.5, and do not revive the T-003 C4 equality case or impose the strict bound \(\ell\ge 2n/3+1\) or (C2)/(C3) on a bipartite-restricted job. Do not stop, restart, or modify T-011 or T-012, and do not authorise \(n=62\).

---

## 7. Approved candidate wording (not for `verified_results`)

The following may be recorded only as a `CANDIDATE_RESULT`, and only with the caveats above.

> Let \(G\) be a lexicographically minimal cubic counter-example, or a lexicographically minimal counter-example in a class \(\mathcal{F}\) that is closed under induced subgraphs, bridge-addable, and closed under disjoint unions. Then either \(G\) is 2-edge-connected, or \(G\) has a unique bridge \(e\) such that the two components \(A,B\) of \(G\setminus e\) satisfy \(|A|=|B|\) and \(|E(A)|=|E(B)|\), and both induced subgraphs \(G[A]\) and \(G[B]\) are 2-degenerate. This is a candidate reconstruction of the omitted proof of Ducoffe–Dumitru Theorem 2.5 (arXiv:2609.28594v1). It is not a locked theorem.

---

## 8. Relation to earlier reports

This report does not amend the Lemma 2.1 same-side verdict of `reports/R03_REF_T-015_lemma21_sameside.md`, the \(q=3\) degree-count verdict of `reports/R04_REF_T-017_thm23_q3.md`, or the C1–C4 and Theorem 3.7 verdicts of `reports/R02_REF_T-005_review.md`. It changes only the status of the residual `DUCOFFE-THM-2-5-OMITTED` recorded there: that residual is candidately closed by T-018, subject to the caveats above. The historical reports and receipts are left in place as the record of those earlier passes.
