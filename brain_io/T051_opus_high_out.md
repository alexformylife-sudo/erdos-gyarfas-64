## Q1. SOUND (as a candidate, on D2 and D3 as written)

R2 shows `deg_H(x) = deg_G(x) ≥ 3` for every `x` in a component `H`, so `δ(H) ≥ 3` is the right inequality. B1 (`K4 ⊔ K5`) correctly refutes the equality. R4 and R5 are correct: cycles of `H` are cycles of `G`, strong closure puts `H` in `F`, and a second component forces `|V(H)| < |V(G)|`. Components of unequal minimum degree do no harm, because only `≥ 3` is used.

Strong closure cannot be dropped. If any CE `G` exists, then `G ⊔ G` is a CE, and `F = {G ⊔ G}` has a disconnected V-minimal CE. R1 claims nothing there.

The defects are outside R1–R5:
- R6 and R7 depend on `F_0`, which this note never defines, and on T-042 S11/S12 and Corollary 2.2, whose text is not supplied.
- R7 calls connectedness "the implicit connectedness step of Corollary 2.2". That assumes it is the only step of the published proof that depends on the class, and nothing in the materials supports it.
- Strong closure of the bipartite and cubic classes is correct (components of a bipartite graph are bipartite, and degrees in a component are preserved) but is only asserted.

## Q2. SOUND on (a)–(f), conditional on D3 being the closure T-042 actually used

- (a) Adjacent vertices share a component.
- (b) With at least two components, a component `D` not containing `u` exists, and `v ∉ D` because `v` is in `u`'s component.
- (c) `e` has no end in `D`, so every edge of `G[D]` survives. No edge of `G` leaves `D`. Hence `D` is a component of `G−e`.
- (d) This step works only because D3 says "any component of `H−e`". On the natural reading, closure under the two sides of `e`, S4 fails here, since `D` is not a side. For connected `H` the readings coincide, so the difference shows only on disconnected `H`. D3 is labelled "unchanged from T-042", but T-042 is not in the materials, so I cannot confirm this is the closure it used.
- (e) `≥ 3` is correct. The `M` witness (B2) refutes equality.
- (f) `u ∉ D`.

A disconnected bridgeless `G` is not wrongly claimed connected, because the hypothesis of L42.1 fails. L42.1 is trivial for connected `G`, and its only content is that a disconnected V-minimal CE in a weakly closed class is bridgeless.

R15 is sound. Adding `e` back to `G−e` lowers the component count iff `u` and `v` are in different components of `G−e`, and D0 says it does. So `A` and `B` are distinct, disjoint and nonempty, and `v ∉ A` gives `|A| < |V(G)|`.

## Q3. Core SOUND, one GAP in wording

- The cubic class fails weak closure under D0. In B4, `K` is cubic and `e = s1s2` is a bridge. Each side has a degree-2 vertex, so it is not cubic.
- "Tautological" is a better word than "vacuous". The conclusion follows from class membership.
- **GAP (R18):** "It is not an empty hypothesis" is shown only for the sub-hypothesis "has a bridge". B4's `K` is not a CE. The full hypothesis (a V-minimal cubic-class CE with a bridge) is not shown satisfiable, and may be empty if the conjecture holds.
- "L42 does not apply to cubic-restricted minimality" is correct as a statement about hypotheses. It must not be read as "no information". R1 gives connectedness of such a CE because the cubic class is strongly closed, and the degree conclusion is trivial. V-minimality is relative to the class, so a CE minimal among cubic graphs need not be minimal among all graphs.

## Q4. R20 SOUND, R21 GAP

R20 is correct. "At least one edge" is redundant.

R21 has two problems:
1. The dichotomy shows that `P` is true iff no bipartite CE exists. If one exists, a V-minimal bipartite CE exists and every edge lies in no odd cycle. So `P` is equivalent to the Erdős–Gyárfás statement for bipartite graphs. The note never says this. Its phrase "either way ... cannot be asserted" is wrong for the first case, where `P` holds vacuously. The correct statement is that `P` is true exactly when the unproved nonexistence claim is true.
2. The text of Lemma 2.1 is not in the materials, so I cannot confirm that `P` is the faithful transfer.

The note does correctly refuse to treat vacuity as a proof, and it keeps NOT CLOSED.

## Q5. R23 SOUND, R24 GAP (minor)

R23 is accurate: contracting a non-triangle edge of a cubic graph gives a degree-4 vertex. The note omits the triangle case, where contraction leaves a degree-2 vertex, so it also leaves the class. The reliance on T-042 S14 cannot be checked.

R24 is right in intent, but its last sentence is ill-formed. "Every cubic graph with δ≥3 ... has been shown to lack a 2^k+1-cycle through a given edge" is false of cubic graphs generally (`K4` triangles), so it is a malformed non-claim.

## Q6. Section 7 is a restatement of neither C1 nor repaired S10. GAP as written.

**Against C1.** With `F` = all graphs, L42.2 (both ends of every bridge of a V-minimal CE have degree 3) implies C1's conclusion for bridge edges of E-minimal CEs. It says nothing about non-bridge edges, where C1's content lies, and it uses a different mechanism (induced sides rather than edge deletion). "This is not C1" is correct but unargued, and the overlap is not acknowledged.

**Against S10.** L42.1 and R1 share a proof skeleton. Their hypotheses are incomparable: cubic is strong but not weak, and B3 is weak but not strong. On any strongly closed `F`, R1 implies L42.1's conclusion. L42.1 adds content only for weak-not-strong classes, and the only such class on file (B3) contains no CE.

**Clause by clause:**
- Item 1 and the strong-closure paragraph are true as written. "In addition" is unnecessary, because R1 needs only strong closure. With it, the paragraph does not cover the cubic class, which contradicts R6.
- Item 2 (L42.2) is true by my own reconstruction, but T-042 S1–S3 are not in the materials, and the note relies on a prior REFEREE status. The argument: `G[A] ∈ F` with `|A| < |V(G)|` and no `2^k`-cycle, so minimality forces `δ(G[A]) ≤ 2`. Only `u` loses a degree, so `deg_G(u) = 3`, and likewise for `v`. I found no flaw, but this is not the text under audit.
- The list "does not imply 2-edge-connectivity, absence of bridges, equal sides, any 2^k-cycle, Lemma 2.1, Corollary 2.2" is unsupported. A non-implication needs a model satisfying L42's hypotheses, and every such model contains a V-minimal CE, which is a counterexample to the conjecture. If the conjecture holds, L42 is vacuous. "Equal sides" is undefined, and "any 2^k-cycle" is unclear. At most this can say what is not claimed.
- "It does not apply to cubic-restricted minimality": "it" is ambiguous. It holds for L42.1 and L42.2, not for R1.

## Q7. The addendum proves neither L42 nor S10

No tested graph is a CE, V-minimality is never exercised, and no V-minimal CE is known. The hypotheses of L42 may never be satisfied.

If the run occurred, `ALL_ASSERTIONS_PASSED` shows that:
- the two T-042 files matched their recorded hashes;
- the small-graph facts listed in the table hold.

The B3 check is exhaustive for its three-member class, so it is a real finite verification of B3 only. The isomorphism test matches the written "up to isomorphism" class.

Mismatches:
- The table says both components of `K4 ⊔ K5` contain `C4`, but the code asserts only that `g` has some 4-cycle.
- "No tested graph is a CE" is asserted in code only for `K4 ⊔ K5`.
- The B5 graphs are not tested.
- The run log and the hash of this note are not supplied, so "ran on cores 6–7" is an unverified statement.
- The symbol `H` means three different graphs (R2, B3, addendum).

## Disposition: GAP (not FALSE)

I found no false sentence in section 7. It cannot pass word for word because of these blocking issues:
1. The L42.2 proof (T-042 S1–S3) is not in the audited text.
2. The non-implication paragraph is unsupported, uses an undefined term ("equal sides"), and cannot be witnessed.
3. The cubic sentences conflict with R6, and "in addition" mis-states R1's hypothesis.
4. R21 misses `P ⇔ no bipartite CE` and misstates the first case. Lemma 2.1's text is absent.
5. `F_0` and the T-042 steps S11, S12, S14, S15 and S17 are used without their text.
6. D3's "any component" clause carries S4(d), and its match to T-042 is unchecked.

Non-blocking: R18, the last sentence of R24, the `H` notation, and the addendum mismatches.

Nothing is locked or promoted. Contraction-scope stays NOT CLOSED, and nothing here supports CLOSED for Lemma 2.1 or Corollary 2.2.