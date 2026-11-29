# Audit of T-018: candidate reconstruction of the omitted proof of Ducoffe–Dumitru Theorem 2.5

I audited against the transcription supplied above, not against an independently retrieved copy of the arXiv paper. I ran no code. Every test below was done by hand.

## verdict

**ACCEPT_WITH_CAVEATS.** I tried to break S1–S9 in both models and found no FATAL or logical error. The problems are one sloppy definition (S7), two garbled parentheticals (S4C, S8F), a mislabelled cross-reference, and unstated conventions. The MAJOR caveats are the ones you required: this is a reconstruction, and it must not be encoded in a cubic- or bipartite-restricted search. The primary text gives no reason to weaken either caveat.

## residual_status

**CANDIDATELY_CLOSED**, for the omitted proof of Theorem 2.5 as stated. No new blocking issue was found.

## step_by_step_audit

- **S1 (connectedness, C and F): SOUND.** In C, a component of a disconnected cubic CE is cubic, has no 2^k-cycle, and has smaller order. In F, a component is an induced subgraph, so it lies in F by hereditariness and has δ≥3. In both cases it is a smaller CE in the same model.
- **S2 (no bridge implies 2-edge-connected): SOUND.** This is immediate from S1.
- **S3 (bridge notation and degrees): SOUND.**
  - G∖e has exactly two components because e is a bridge.
  - e is the only A–B edge, so |E(G)|=|E(A)|+|E(B)|+1.
  - In C, deg_{G[A]}(u)=2, and every other vertex of A has all its neighbours in A, so its degree is 3.
  - In F, deg_{G[A]}(u)=deg_G(u)−1≥2.
  - A bridge lies on no cycle, so every cycle of G lies in G[A] or G[B].
- **S4F (copy and add a bridge, F): SOUND.**
  - G[A] is induced and lies in F by hereditariness.
  - G[A]⊔G[A′] lies in F by closure under disjoint unions.
  - uu′ joins two distinct components, so G* lies in F by bridge-addability.
  - δ(G*)≥3, because u gets back its degree in G. Every cycle of G* lies in a copy of G[A], hence in G, so there is no 2^k-cycle.
  - Hidden hypothesis: F must be closed under isomorphism, because G[A′] is a copy. This is standard and unstated (MINOR).
- **S4C (stub-joining copy, C): SOUND.**
  - G* is 3-regular, simple, and has no 2^k-cycle.
  - The parenthetical "does not stay inside a merely bridge-addable class that is not cubic: the input sides are not 3-regular, but the output is" is unintelligible. It is not used, and the argument does not depend on it (MINOR wording).
- **S5 (equal order, C and F): SOUND.**
  - If |A|<|B|, then G* has order 2|A|<|V(G)| and lies in the same model. This contradicts minimality, and the symmetric case is the same.
  - The statement "for every bridge" is valid because e was arbitrary in S3. S7 depends on this.
- **S6 (equal size): SOUND in F, vacuous in C.**
  - In F, with |A|=|B|, if |E(A)|<|E(B)| then G* has the same order and fewer edges, contradicting lexicographic minimality.
  - In C, 2|E(A)|=3|A|−1 forces |E(A)|=|E(B)| from |A|=|B|, so the step is empty. The candidate says "both models" without noting this.
- **S7 (uniqueness of the bridge): SOUND, but the key object is mis-defined.**
  - The candidate defines C as "the component of G∖f contained in A" and only afterwards argues that C⊊A. That order is circular as written.
  - Correct version: G∖f has two components. One contains u and, via e and the connected G[B], all of B. Let C be the other one. Then C⊆A∖{u}, so |C|<|A|.
  - S5 applied to f gives |C|=|V|/2=|A|, a contradiction.
  - Hand check: with two bridges, G∖{e,f} has components A, M, B with M≠∅. Balance at both bridges would need |A|=|M|+|B| and |B|=|A|+|M|, which forces |M|=0.
  - Neither Corollary 2.2 nor Lemma 2.1 is used.
- **S8F (2-degeneracy, F): SOUND in the main line.**
  - If G[A] is not 2-degenerate, its 2-core H is nonempty with δ(H)≥3. H is induced in G, so it has no 2^k-cycle and lies in F. Since |V(H)|≤|A|<|V(G)|, it is a smaller CE.
  - The parenthetical about non-induced subgraphs and a "pitfall" with adding edges is wrong. Passing to the induced subgraph on V(H) adds edges but creates no 2^k-cycle, because G has none. The remark is unused and misleading (MINOR).
- **S8C (2-degeneracy, C): SOUND and complete.**
  - u has degree 2 in G[A], so u∉V(H) for any H with δ(H)≥3.
  - Every w∈V(H) has deg_{G[A]}(w)=3. With deg_H(w)≥3, all three edges at w lie in H, so no edge leaves V(H).
  - u∈A∖V(H), and G[A] is connected, so this is a contradiction.
  - The argument covers both subgraphs and induced subgraphs, and the degree-2 vertex is handled.
  - It uses neither minimality nor the CE property. It holds for any bridge side of any cubic graph.
- **S9 (conclusion): SOUND.** The conclusions are exactly (1)–(3) of the published statement, and S1 supplies connectedness.

## model_separation

C and F are correctly separated. The two models use different hypotheses at S4, S6, and S8, and the candidate does not cross them.

- **S8F in C:** fails because cubic graphs are not hereditary. A 2-core with δ≥3 is not cubic, so it is not a smaller cubic CE.
- **S8C in F:** fails because there is no degree cap of 3. Self-test C is a concrete shape: a K_{3,3} side has a 3-core, and only minimality can exclude it.
- **Not interchangeable:** the two arguments cannot be swapped.
- **Reading of "minimal cubic CE":** the candidate reads it as lexicographically minimal among cubic CEs. A cubic graph that is minimal among all CEs is also minimal among cubic CEs, so Model C covers the other reading too.

## corollary_2_2_used

**No.** Nothing in S1–S9 uses Lemma 2.1 or Corollary 2.2. Section 2 only cites them to explain why they are not used. The refusal is sound for three reasons.

- Edge contraction leaves the cubic class.
- A minimal CE within F need not be minimal among all CEs.
- A no-bridge conclusion would contradict the allowed alternative.

## blocking_issues

No FATAL issues.

1. **MAJOR. Status.**
   - Location: whole file.
   - Gap: the authors omitted the proof, and this is a third-party reconstruction of a 2026 preprint claim. It is not a locked theorem.
   - Fix: keep it labelled CANDIDATE_RESULT.
2. **MAJOR. Encoding.**
   - Location: Sections 6–7.
   - Gap: nothing in the primary text authorizes use of Theorem 2.5 inside the cubic-bipartite n=60 job or any running search. In Model C, conclusion (3) is a trivial fact about cubic graphs with a bridge, which makes hard-wiring it pointless. Conclusion (2) is the only substantive output there.
   - Fix: make a separate encoding decision after referee review, and do not encode now.
3. **MINOR. S7.**
   - Gap: C is defined before its existence and position are shown.
   - Fix: define C as the component of G∖f not containing u, then deduce C⊆A∖{u}.
4. **MINOR. S8F parenthetical.**
   - Gap: the claimed "pitfall" about adding edges is false.
   - Fix: delete it, or replace it with "a subgraph with δ≥3 spans an induced subgraph with δ≥3, which is cycle-free as a subgraph of G".
5. **MINOR. S4C parenthetical.**
   - Gap: unintelligible and unused.
   - Fix: delete it.
6. **MINOR. Section 2 cross-reference.**
   - Gap: it cites "S10C", which does not exist. The degree-cap argument is S8C.
   - Fix: change the label.
7. **MINOR. Unstated conventions.**
   - Gap: F is assumed closed under isomorphism, "hereditary" is read as closed under induced subgraphs, and G∖e is read as edge deletion.
   - Fix: state all three. The "induced subgraphs" reading is the weakest hypothesis, so it also covers "closed under all subgraphs".
8. **MINOR. S6.**
   - Gap: the step is vacuous in Model C and the file does not say so.
   - Fix: add a one-line note.

## adversarial_tests

All were done by hand, and none constitutes evidence for the theorem.

- **Two bridges e and f:** the parity argument above gives |M|=0, so S7 is consistent.
- **Disconnected side in Model C:** a K4 component would be a 3-core, and S8C excludes it only through the connectedness of G[A]. This shows connectedness is essential in S8C.
- **Self-test A (two subdivided K4's joined by a bridge):** the degrees (2,3,3,3,3) and the 2-degeneracy check out. The graph has a 4-cycle, so it is not a CE.
- **Self-test B:** the orders 5+5, 5+7, and 5+6+5 and the two-bridge imbalance (5 versus 11) check out arithmetically. These are non-CEs and give consistency only.
- **Self-test C (two K_{3,3}'s joined by a bridge):** this shows S8F is a minimality statement and that S8C does not transfer to F. It does not test the theorem.
- **Non-hereditary or non-bridge-addable classes:** S4F fails when bridge-addability fails, and S8F fails when hereditariness fails. This confirms that both hypotheses are used.
- **The NetworkX run:** I did not reproduce it. It is immaterial, since the tests are on non-CEs.

## approved_statement_wording

> **Candidate reconstruction, not a locked theorem.** Let G be a lexicographically minimal (|V|,|E|) counterexample either among cubic graphs, or within a class F that is closed under isomorphism, induced subgraphs, and disjoint unions, and under adding an edge between two components. Then G is connected, and either G is 2-edge-connected, or G has exactly one bridge e. In the second case, the components A and B of G∖e satisfy |A|=|B| and |E(G[A])|=|E(G[B])|, and G[A] and G[B] are 2-degenerate. The argument uses edge copying (S4F/S4C), not Lemma 2.1 or Corollary 2.2, and it is not authorized for encoding in any restricted computational search.