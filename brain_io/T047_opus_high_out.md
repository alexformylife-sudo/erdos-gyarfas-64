## Q1. GAP

The direction is right: do not transfer to cubic or bipartite minimality, and encode nothing. The justification overreaches in three places.

- The residual is a prohibition, and the authors already state it after Cor. 2.4. No published statement needs changing, so "cannot be closed without changing the published statement" has no referent.
- **Bipartite.** The transferred statement is equivalent to "no bipartite CE exists". If one exists, no edge of it lies in a 2^k+1 cycle. If none exists, the statement is vacuous. §0's "false as a graph-theoretic statement, independently of minimality" is therefore false as written. It holds only conditionally on an open question. The accurate reason is that closing the bipartite transfer would settle Erdős–Gyárfás for bipartite graphs. "Contraction leaves the class" is not the reason.
- **Cubic.** S14 shows that this proof fails, because G/e has a degree-4 vertex. It does not show that the conclusion fails or is unprovable for V-minimal cubic CEs. "Cannot be closed" is unsupported there. The supportable claim is "not closed by the published method, and no other argument is on file".

## Q2. The refusal is SOUND

Call 1's sentence is not false for the unrestricted class, since I rechecked S2–S8 and they hold. It is overstated in two ways.

- It labels CLOSED a residual about cubic and bipartite minimality, which it admits it does not touch.
- Its "already-written lift dichotomy" is team-written. The published proof, as excerpted, goes from "contains v_e" straight to "cycle of length 2^k+1" and skips the same-side case. The published proof is incomplete as written, even in the unrestricted class.

The note and Call 1 agree on the mathematics and differ only in the label. The note should say so.

## Q3. Line-check of S1–S17

- **S1–S6, S8, S9: SOUND.** I checked these directly:
  - The degree of v_e is deg u + deg v − 2.
  - Every other vertex keeps its degree, because no vertex is adjacent to both ends.
  - P has 2^k−2 edges, and the lifted cycle has 2^k+1 vertices.
  - Edges of C′ not at v_e are edges of G.
- **S1 and A0: scope paraphrase unverifiable.** The supplied excerpt says only "these operations". The enumeration "edge and vertex deletions, contractions, 1-clique-sum" is not in the supplied text, so it is unverified.
- **S7: SOUND.** The two-line proof stands on its own, since u ∉ P gives a simple 2^k-cycle. "Not reopened, see T-014/T-015" is not a justification, because those files are not in the audit materials.
- **S10: GAP (local).** "δ(H)=δ(G)" is false for an arbitrary component H. For K₄⊔K₅ with H=K₅, δ(H)=4. The correct statement is δ(H) ≥ 3, and the conclusion survives.
- **S11, S12: SOUND.** Whether S10 is a "fill" depends on whether the paper's "2-edge-connected" includes connectedness. The excerpt's proof argues only "no bridge".
- **S13: loose wording.** "Valid only if" should read "the appeal to minimality is justified only if". The note does not claim that no other proof exists.
- **S14: SOUND as a local claim.** It does not support the extension to "cannot be closed" (see Q1).
- **S15: SOUND.** It is conditional on a bipartite CE existing.
- **S16: unverifiable.** "Theorem 2.5 is the authors' weaker substitute" and the T-033 status are not in the supplied materials. They carry no proof step.
- **S17:** see Q1.

## Q4. L42

**L42.2 (bridge ends have degree exactly 3): SOUND, but elementary.**

- The proof gives deg(u) ≤ 3 by contradiction. With δ ≥ 3 this forces deg(u) = 3, which answers (b).
- The proof needs w ≠ v for w ∈ A∖{u}, and this holds because v ∉ A.
- It uses only closure under G[A] and G[B] for the two sides of the bridge.

**L42.1 (a bridge forces connectedness): SOUND as written, but weaker than it looks.**

- **(a)** The far component D is a component of G−e, so the quantifier "any component of H−e" covers it. This works only if "bridge" means "deletion increases the number of components". The note never defines bridge for disconnected H. Under the reading "deletion disconnects H", S4 collapses.
- **Misnamed hypothesis.** "Weak closure" includes closure under components that never touch e. On bridged graphs that is strong closure, and S4 uses exactly that part. L42.1 is S10 with the extra hypothesis "has a bridge" and the same proof. It is a restatement of the note's own S10, not an independent lemma.
- The note offers no natural class that satisfies weak closure but not strong closure.

**S5 and self-test 5: GAP.**

- The class {K₄⊔K₅} contains no CE, so there is no V-minimal CE for the lemma to say anything about.
- The example shows only that the proof does not go through. It does not show independence. A genuine witness would need a disconnected bridgeless CE, whose existence is open.

**(c) V-minimal versus lex-minimal.** This does not matter. Every lex-minimal CE is V-minimal, and L42 uses only order. The note never defines "V-minimal" itself; the definition is in the C1 file.

**(d) The cubic class fails weak closure: SOUND.** The 10-vertex cubic graph in self-test 4 is a valid witness. This is the one place where a finite check is a legitimate proof of an existential claim.

**(e) "L42.2 is vacuous on every cubic graph": wrong word.** The conclusion is tautological, not vacuous. The hypothesis "has a bridge" can hold in a cubic graph. L42.1 would still apply to cubic graphs through strong closure, but L42 as stated excludes them.

**Content inside the unrestricted class.** If candidate S12 holds there, there are no bridges, so L42 is empty. It carries content only in weak-closed, non-contraction-stable classes such as bipartite graphs.

## Q5. Not a restatement of C1

- C1 says that no edge of an E-minimal CE has both ends of degree ≥ 4.
- L42.2 says that a bridge of a V-minimal CE in a weak-closed class has both ends of degree exactly 3.
- The hypotheses and conclusions differ, and neither implies the other.
- L42.1 is unrelated to C1.
- C2–C4 were not supplied, so the "original relative to C1–C4" claim cannot be checked.

## Q6. The self-test does not prove L42

`ALL_ASSERTIONS_PASSED` would show only that NetworkX degree and bipartiteness arithmetic holds on seven fixed graphs. I could not run it. As supplied, the script contains `&lt;` and `&gt;`, which would be a syntax error unless that is an artifact of the transport.

- No tested graph is a CE. Each contains a C₃ or C₄, or is bipartite with a C₄. L42's hypothesis is never instantiated, and V-minimality is never exercised.
- Test 5 asserts only that K₄⊔K₅ is disconnected and bridgeless. It says nothing about any class.
- Test 7 has a dead variable `ve` and does not check that the degree-4 vertex is the merged one.
- Only test 4 supports a real claim, as a witness that cubic weak closure fails.

## Disposition: keep as CANDIDATE_RESULT. Nothing is FATAL.

Blocking issues to fix before further review:

1. Restate the closure hypotheses honestly. L42.2 needs only side-closure at a bridge. L42.1 needs component closure on bridged graphs, which is S10 restricted. Either drop L42.1 or admit it is S10.
2. Define "bridge" for disconnected graphs.
3. Delete or replace S5 and self-test 5, which witness nothing.
4. Fix S10's "δ(H)=δ(G)".
5. Split §0 and S17 into three claims: the bipartite transfer is equivalent to no bipartite CE, the cubic transfer is unproven and unrefuted, and the authors already state the restriction.
6. Replace "vacuous" with "tautological" for the cubic case.
7. Mark the A0 enumeration, Theorem 2.5 and T-033 as not checkable from the supplied excerpts.