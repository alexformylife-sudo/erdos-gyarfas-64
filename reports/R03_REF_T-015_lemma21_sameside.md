# T-015 REFEREE line-check: candidate same-side complement of Ducoffe–Dumitru Lemma 2.1

- **Task:** T-015 (local primary-text audit of T-014; no restart of T-005/T-005B)
- **Target draft:** `/workspace/erdos64_workspace/proofs/R03_THEO_T-014_dd_lemma21_sameside.md`
- **SHA-256 of the target:** `2720d20c5584e8178296beab6efaba9fe3ab4d07451ebae58097c62e94ac6765`
- **Claim level of the target:** `CANDIDATE_RESULT`. THEORIST did not self-PASS. Nothing below is promoted to a verified theorem, and Lemma 2.1 is not locked.
- **Reviewer:** REFEREE
- **Time:** 2026-11-29 00:35:33 CST / 2026-11-28T16:35:33Z
- **Primary texts:** Ducoffe–Dumitru, *Towards a more structured search for Erdős-Gyárfás counter-examples*, [arXiv:2609.28594v1](https://arxiv.org/abs/2609.28594), 23 Sep 2026. Local copies `papers/dd.pdf` and `papers/dd.html` were re-read for this review (SHA-256 `d66263328ea923cc5b012d1f8895a6a0f3b4c6f4783fa62009e936b2cff22b02` and `5fe6d3584c4816992f6a3a5bc42eea69507798f614a68975cc5ae8ffd94767b4`). In the PDF, `pdftotext` often renders \(2^k\) as `2k`; length statements follow the HTML, where Lemma 2.1 is a cycle of length \(2^k+1\).
- **Prior review:** `reports/R02_REF_T-005_review.md` (T-005B), which marked Lemma 2.1 as a write-up **GAP**: the published lift does not treat the case in which both cycle-neighbours of the contracted vertex lie in \(N(u)\) or both in \(N(v)\).
- **External brain:** not called. ORCH forbade any brain call on T-015, including a retry of `claude-opus-5-5` or a switch to `gpt-6.2-sol`. None was made.

## Verdict summary

| item | verdict | one-line reason |
|---|---|---|
| T-014 same-side complement (S6–S7), as a candidate write-up | **ACCEPT_WITH_CAVEATS** | The written lift is correct, and miss-\(v_e\) / same-side / opposite-side is a complete dichotomy; still a candidate, not a locked theorem |
| T-005B Lemma 2.1 write-up GAP | **CANDIDATELY CLOSED** | The omitted case distinction is now written and appears complete; no new hole replaces it inside this dichotomy |
| Ducoffe–Dumitru, Lemma 2.1 (full statement) | **ACCEPT_WITH_CAVEATS** as a preprint candidate only | The published proof plus this complement now covers the cases; not locked; only in a class stable under the contraction of \(e\) |
| Ducoffe–Dumitru, Corollary 2.2 (2-edge-connected) | **ACCEPT_WITH_CAVEATS** at the same candidate level | Follows from any cycle through each edge; only as strong as Lemma 2.1; same scope restriction |
| Inherited Lemma 2.1 write-up GAP on Theorem 2.3’s no-bridge / \(q=3\) step | **CANDIDATELY REPAIRED** for that inherited dependence | The separate compressed “if \(q=3\), every edge incident to \(c\) is a bridge” sentence remains thin and is not supplied here; Theorem 2.3 is still not locked |
| Theorem 2.3, thin \(q=3\) sentence | still a write-up **GAP** (thin, not part of this task) | The degree-count that forces \(\deg(c)=3\) and one neighbour in each component is not written; this review does not fill it |
| Theorem 2.5 | still **GAP** | The proof remains omitted on p. 3 of the PDF; this task does not supply it |
| Self-tests on \(K_{3,3}\), \(K_{3,4}\), and the triangular prism | **not a lemma PASS** | Consistency checks on non-CEs only |

No item is entered into `verified_results`. Track A must **not** encode Lemma 2.1, Corollary 2.2, a strict \(\lvert V_3\rvert>2n/3\) bound, the T-003 C4 equality case, or Ducoffe–Dumitru (C2)/(C3) into the running cubic-bipartite \(n=60\) job or any cubic- or bipartite-restricted search.

---

## 0. Scope and non-claims

The target is a `CANDIDATE_RESULT`. This review accepts the written case analysis as a candidate completion of a write-up gap; it does not turn the 2026 preprint, or this independent complement, into a locked theorem.

The argument is claimed only for a minimal counterexample in the class of all finite simple graphs, or in a class \(\mathcal{F}\) that is stable under the edge contraction used in Lemma 2.1 (the authors’ own scope, Section 2, first paragraph, and the warning after Corollary 2.4). It is **not** claimed for a graph that is merely minimal among cubic CEs, or merely minimal among bipartite CEs. After contraction, \(\deg(v_e)\ge 4\), so \(G/e\) leaves the cubic class; and \(v_e\) has neighbours in both colour classes of a bipartite graph, so \(G/e\) need not remain bipartite. The authors already warn: “our results above cannot be applied to minimal bipartite counter-examples, nor to minimal cubic counter-examples.”

Self-tests in T-014 are on non-CEs (each already has a \(2^k\)-cycle). Consistency of a reduction on a non-CE is not a proof of the lemma, and is not used below to ACCEPT anything.

This review does not reopen C1–C4, does not retry T-005/T-005B, and does not supply the omitted proof of Theorem 2.5.

---

## 1. The published lemma and the T-005B gap

**Lemma 2.1, quoted from the HTML.** “In a minimal counter-example \(G=(V,E)\), every edge is contained in a cycle of length \(2^{k}+1\), for some integer \(k\ge 1\).”

**Published proof, quoted in substance from the same HTML (and checked against the PDF).** If \(e\) belongs to a triangle, take \(k=1\). Otherwise the ends of \(e\) have no common neighbours, so the contracted simple graph \(G'=G/e\) still has minimum degree at least 3. By minimality, \(G'\) contains a cycle of length \(2^{k}\) for some \(k\ge 2\). “As this cycle does not exist in \(G\), it must contain the vertex \(v_{e}\) resulting from the contraction of the edge \(e\). Therefore, there is a cycle of length \(2^{k}+1\) in \(G\) that contains the edge \(e\).”

T-005B marked this as a write-up **GAP**, not as a false claim: if both cycle-neighbours of \(v_e\) on that \(2^k\)-cycle lie in \(N_G(u)\), or both in \(N_G(v)\), the cycle would lift to a \(2^k\)-cycle already in \(G\), which a CE cannot have. The missing text is a case distinction. T-014 writes that distinction as a candidate complement only.

---

## 2. Step-by-step audit of T-014, Section 3

Notation as in the draft: \(e=uv\), \(N^\circ(u)=N_G(u)\setminus\{v\}\), \(N^\circ(v)=N_G(v)\setminus\{u\}\), \(G'=G/e\) the simple contracted graph, \(v_e\) the contracted vertex. A CE is a finite simple graph with \(\delta\ge 3\) and no simple cycle of length \(2^k\) for any integer \(k\ge 2\). Minimality is lexicographic in \((|V|,|E|)\).

### S1. Triangle gate — SOUND

If \(e\) lies in a triangle, then \(e\) already lies in a cycle of length \(3=2^{1}+1\), and one does not contract. The parenthetical is also correct: a common neighbour \(z\) of \(u\) and \(v\) loses one degree under contraction, so if \(\deg_G(z)=3\) then \(\delta(G')\le 2\). The gate is necessary for the \(\delta(G')\ge 3\) claim in S2, and is already written in the preprint.

Henceforth \(N^\circ(u)\cap N^\circ(v)=\varnothing\).

### S2. \(\delta(G')\ge 3\) — SOUND

No loops appear, because \(G\) is simple. No multiple edges appear, because \(u\) and \(v\) have no common neighbour. For \(w\notin\{u,v\}\) one has \(\deg_{G'}(w)=\deg_G(w)\ge 3\). For the contracted vertex, the neighbour-set in \(G'\) is the disjoint union \(N^\circ(u)\cup N^\circ(v)\), so
\[
\deg_{G'}(v_e)=\deg_G(u)+\deg_G(v)-2\ge 4.
\]
Thus \(\delta(G')\ge 3\) and \(|V(G')|=|V(G)|-1\). This matches the published argument.

### S3. A \(2^k\)-cycle in \(G'\) — SOUND, with the standing scope restriction

If \(G'\) had no cycle of length \(2^k\) for any \(k\ge 2\), then \(G'\) would be a CE of smaller order. That contradicts minimality of \(G\) only in a class closed under this contraction. For the class of all finite simple graphs, or any such \(\mathcal{F}\), the step is sound. It is not automatic inside the cubic or bipartite classes. The draft states this restriction and does not overclaim it. In particular \(|V(C')|\ge 4\).

### S4. \(C'\) must use \(v_e\) — SOUND

If \(v_e\notin V(C')\), then every vertex and every edge of \(C'\) already lies in \(G\), so \(C'\) is a \(2^k\)-cycle in \(G\), contradicting that \(G\) is a CE. This is the published sentence “as this cycle does not exist in \(G\),” written as a dichotomy rather than a compression. The missed case was not this one.

### S5. The two cycle-neighbours — SOUND

Let \(x,y\) be the two neighbours of \(v_e\) on the simple cycle \(C'\). They are distinct because \(|V(C')|\ge 4\). Writing \(C'\colon v_e-x-P-y-v_e\), the path \(P\) has length \(2^k-2\), is internally disjoint from \(v_e\), and lies entirely in \(V(G)\setminus\{u,v\}\); every edge of \(P\) is already an edge of \(G\). Each of the edges \(v_ex\) and \(v_ey\) in \(G'\) is the image of exactly one original edge, because \(N^\circ(u)\cap N^\circ(v)=\varnothing\). Thus each of \(x,y\) lies in exactly one of those two sets.

### S6. Same-side lift — SOUND

Suppose \(\{x,y\}\subseteq N^\circ(u)\). The closed walk \(u-x-P-y-u\) in \(G\) has vertex set \(\{u\}\cup V(xPy)\). These vertices are pairwise distinct: the vertices of \(xPy\) are already distinct and avoid \(\{u,v\}\), and \(x\neq y\). The edges \(ux\) and \(uy\) exist by the same-side hypothesis, and the edges of \(P\) exist in \(G\) by S5. The length is \((2^k-2)+2=2^k\). This is therefore a simple \(2^k\)-cycle in \(G\), which a CE cannot have.

The symmetric argument applies if \(\{x,y\}\subseteq N^\circ(v)\).

So, in a CE, the same-side configuration cannot occur. It is not a counterexample to Lemma 2.1; it is a configuration already forbidden once the lift is written down. The draft correctly treats the object as a simple cycle, not merely a closed walk.

### S7. Opposite-side lift — SOUND

By S5 and S6, the only remaining possibility is that, up to swapping the labels \(x\) and \(y\), one has \(x\in N^\circ(u)\) and \(y\in N^\circ(v)\). Replacing \(v_e\) by the path \(u-e-v\) yields the closed walk \(u-x-P-y-v-u\) in \(G\). The vertex set is \(\{u,v\}\cup V(xPy)\), which is pairwise distinct. Each consecutive pair is an edge of \(G\), including \(e=uv\). The length is \((2^k-2)+3=2^k+1\). Thus \(e\) lies in a simple cycle of length \(2^k+1\) in \(G\), which is the published claim.

### S8. Conclusion — SOUND as a candidate only

Every edge of a minimal CE, in a class closed under the contraction of S2, lies in a cycle of length \(2^k+1\) for some integer \(k\ge 1\): either a triangle (S1), or the opposite-side lift of S7. The same-side alternative of S6 is impossible in a CE. This completes the published write-up as a candidate argument. It is not a locked theorem.

---

## 3. Completeness of the dichotomy

Fix a simple \(2^k\)-cycle \(C'\) of \(G'\), whose existence is given by S3. Exactly one of the following holds:

1. \(v_e\notin V(C')\) (miss \(v_e\));
2. \(v_e\in V(C')\) and both cycle-neighbours lie in \(N^\circ(u)\);
3. \(v_e\in V(C')\) and both cycle-neighbours lie in \(N^\circ(v)\);
4. \(v_e\in V(C')\) and the two cycle-neighbours lie in opposite sides.

There is no fifth case: a simple cycle of length at least 4 uses \(v_e\) at most once and has exactly two distinct neighbours of \(v_e\) on the cycle, and by S1 and S5 each of those neighbours lies in exactly one of \(N^\circ(u)\) and \(N^\circ(v)\). In a CE, (1)–(3) are each impossible, so (4) must hold, and S7 supplies the stated lift. The same trichotomy (miss / same-side / opposite-side), with same-side split by the endpoint \(u\) or \(v\), is therefore complete. No residual hole remains *inside* this case analysis.

The proof only needs this analysis for one \(2^k\)-cycle of \(G'\). In a CE, in fact every such cycle must be opposite-side, but that stronger remark is not required.

---

## 4. Adversarial checks (not a substitute for the line-check)

The following were checked on paper against the HTML/PDF statement and the written S-steps. They support completeness and length arithmetic; they do not lock the lemma.

- Length arithmetic: \(P\) has length \(2^k-2\); same-side adds 2, opposite-side adds 3. For \(k=2\), these are a \(C_4\) already in \(G\) and a \(C_5\) through \(e\), respectively.
- Vertex distinctness in both lifts, including that \(xPy\) avoids \(\{u,v\}\).
- The triangle gate cannot be dropped: it is what keeps \(\delta(G')\ge 3\).
- Scope attack: the contraction leaves the cubic class, and need not stay inside the bipartite class. The complement inherits this restriction; it does not remove it.
- T-014’s self-tests on \(K_{3,3}\), \(K_{3,4}\), and the triangular prism were read. They are consistent with S1, S6, and S7 on non-CEs (same-side lifts to an existing \(C_4\); an opposite-side lift on the prism gives a \(C_5\) through a pillar; contracting a triangle edge of the prism drops \(\delta\) to 2). They are **not** used as a lemma PASS.

No mechanical counterexample to S6–S7 was found in the written case analysis.

---

## 5. Status of the T-005B write-up GAP

The T-005B gap was that the published proof jumps from “\(C'\) must use \(v_e\)” to “therefore there is a cycle of length \(2^k+1\) through \(e\),” without writing the same-side alternative. T-014 writes that alternative, shows it is impossible in a CE, and writes the remaining opposite-side lift with vertex-distinctness and length. On this reading, that write-up GAP is **candidately closed**. It is not replaced by a new blocking issue inside the dichotomy.

What remains is not a hole in S6–S7, but the standing claim-level and scope restrictions, and two downstream write-up issues that this note correctly does not claim to close.

---

## 6. Residual issues, even after accepting S6

### Scope — standing restriction, MAJOR for encoding

Lemma 2.1, even with the present complement accepted as a candidate, must not be imposed on a cubic- or bipartite-restricted search, including the running cubic-bipartite \(n=60\) job. The authors’ warning after Corollary 2.4 still applies. T-003 C2’s own no-bridge path (the S3–S4 block-sum count) does not use Lemma 2.1 and is not reopened here.

### Corollary 2.2 — candidate only, same scope

“Every edge is in a cycle, so there can be no bridge” follows at the same candidate level. Any cycle through the edge already forbids a bridge; the sharper length \(2^k+1\) is not needed for 2-edge-connectivity. The corollary is only as strong as Lemma 2.1 and has the same class restriction.

### Theorem 2.3 — inherited dependence candidately repaired; thin \(q=3\) sentence remains

Theorem 2.3 uses Corollary 2.2 only to exclude \(q=3\). Accepting the present complement candidately repairs that inherited dependence on the Lemma 2.1 write-up. A distinct thinness remains, and is not part of the same-side case. The published text says: by the degree-drop remark, \(q\le 3\); “Furthermore, if \(q=3\), then every edge incident to \(c\) is a bridge, thus contradicting Corollary 2.2.” The jump to “every incident edge is a bridge” uses that then \(\deg(c)=3\) and \(c\) has exactly one neighbour in each component, which can be filled from the earlier degree-drop remark, but is not written. This review does not supply that sentence. Theorem 2.3 remains a preprint candidate, not a locked theorem, and remains subject to the authors’ scope warning. Equal order and attachment degree 2 are already in the preprint; they are not new T-003 refinements. This task does not reopen that point.

### Theorem 2.5 — still GAP

Confirmed again on p. 3 of `papers/dd.pdf`: “The proof is very similar to that of Theorem 2.3, and therefore it is omitted.” The unique-bridge alternative for a minimal cubic CE, or a minimal CE in a hereditary, bridge-addable class closed under disjoint unions, is **not** accepted on this pass. Track A must not hard-wire it. This task does not supply the proof.

---

## 7. Encoding guidance (Track A)

Prepare nothing new from T-014 or from this review for a running cubic or bipartite-restricted encoding. Do not hard-wire Lemma 2.1, Corollary 2.2, or the contraction alternative of Theorem 2.3 into those searches. Do not revive the T-003 C4 equality case, and do not impose the strict bound \(\ell\ge 2n/3+1\) or (C2)/(C3) on a bipartite-restricted job. If, later, a *general-graph* (not class-restricted) minimal-CE search is opened, Lemma 2.1 and Corollary 2.2 may be prepared as preprint candidate constraints, still not locked, and still not written into `verified_results`.

---

## 8. Approved candidate wording (not for `verified_results`)

In a minimal counterexample \(G\) of the class of all finite simple graphs, or of a class stable under the edge contraction used below, the same-side-neighbour configuration omitted from the published proof of Ducoffe–Dumitru Lemma 2.1 (arXiv:2609.28594v1) cannot occur: if both cycle-neighbours of the contracted vertex \(v_e\) on a simple \(2^k\)-cycle of \(G/e\) lie in \(N_G(u)\) (respectively \(N_G(v)\)), where \(e=uv\), then replacing \(v_e\) by \(u\) (respectively \(v\)) yields a simple \(2^k\)-cycle already in \(G\). The remaining opposite-side case lifts to a simple cycle of length \(2^k+1\) through \(e\). Together with the triangle gate and the fact that a \(2^k\)-cycle of \(G/e\) cannot miss \(v_e\), this is a complete candidate completion of the published write-up. It is not a locked theorem, and it does not apply automatically to minimal counterexamples taken only within the cubic or bipartite classes.

---

## 9. Relation to T-005B

This report does not amend the C1–C4, Carr, or Theorem 3.7 verdicts of `reports/R02_REF_T-005_review.md`. It changes only the status of the Lemma 2.1 *write-up* GAP recorded there: that gap is candidately closed by T-014, subject to the caveats above. The historical T-005B report and receipts are left in place as the record of that earlier pass.
