# T-050 repair audit. Do not restate T-042. Do not lock L42. Do not close contraction-scope.

Definitions used throughout.
- A CE is a finite simple undirected graph G with δ(G)≥3 and no simple cycle of length 2^k for any integer k≥2. (C3 is allowed.)
- V-minimal CE within a class F: G is a CE, G∈F, and no CE H∈F has |V(H)| < |V(G)|.
- Strong closure: H∈F and A a connected component of H implies H[A]∈F.
- Weak (bridge-component) closure: H∈F, e a bridge of H, A a component of H−e implies H[A]∈F.
- REQUIRED BRIDGE DEFINITION (write this into any repaired L42.1): an edge e of a graph G is a bridge of G if and only if the number of connected components of G−e is strictly greater than the number of connected components of G.
- Do not use the alternative "a bridge is an edge whose deletion disconnects a connected graph". Under that alternative, a disconnected graph has no bridge and L42.1 would be tautological; that is not the definition to use. Say whether S4 still needs a further repair under the required definition.

## T047-G1. Part A S10 as currently written in T-042 (do not edit that file)

Quoted:

"Let F be closed under taking a connected component (as a graph). Let G be a V-minimal CE within F. If G is disconnected, let H be any component of G. Every neighbour of a vertex of H lies in H, so δ(H)=δ(G)≥3. H is a subgraph of G, so it has no 2^k-cycle. By closure, H∈F. And |V(H)| < |V(G)|. This contradicts V-minimality. Hence G is connected."

Witness that the equality is false: K4 ⊔ K5 has δ=3; the K5 component has δ=4. Confirmed in NetworkX: component deltas 3 and 4, no bridges, 2 components.

Task G1: Rewrite the argument so the degree step is only δ(H)≥3. State quantifiers. Confirm the connectedness conclusion still follows from strong closure. Confirm this is not L42.2 and does not forbid a bridge. Keep it CANDIDATE. Do not lock S10. Do not claim it closes Corollary 2.2 on restricted classes.

## T047-G2. L42.1 S4 as currently written in T-042 (do not edit that file)

L42 statement (CANDIDATE_LEMMA, file-level CANDIDATE_RESULT, not locked):
Let F satisfy weak closure. Let G be a V-minimal CE within F.
1. (L42.1) If G has at least one bridge, then G is connected.
2. (L42.2) If e=uv is a bridge of G, then deg_G(u)=deg_G(v)=3.
If F also satisfies strong closure, every V-minimal CE in F is connected even without a bridge. That stronger connectedness is S10, not a consequence of weak closure alone.

L42.2 S1–S3 (for context; REFEREE called them SOUND; do not reopen unless you find a real hole):
S1. e=uv bridge. A, B = vertex sets of the components of G−e containing u, v. |A|<|V(G)|, |B|<|V(G)|. Weak closure gives G[A], G[B] in F.
S2. For w in A\{u}, deg_{G[A]}(w)=deg_G(w)≥3. deg_{G[A]}(u)=deg_G(u)−1. If deg_G(u)≥4 then δ(G[A])≥3, G[A] is a smaller CE in F, contradiction. Hence deg_G(u)=3.
S3. Same for v. This is L42.2.

L42.1 S4 as written:
"Assume G has a bridge e=uv, and assume for contradiction that G is disconnected. Let D be the vertex set of a component of G that does not contain u. Such a D exists because G is disconnected and u,v lie in the same component of G (they are adjacent). Deleting e does not touch D, so D is also the vertex set of a component of G−e. Weak closure therefore gives G[D]∈F. Every neighbour in G of a vertex of D lies in D, so δ(G[D])≥3. As a subgraph of G, G[D] has no simple 2^k-cycle. And |D|<|V(G)|. So G[D] is a smaller CE within F, contradiction. Hence if G has a bridge, then G is connected."

Witness REFEREE cited: H = K4 ⊔ (K4 —bridge— K4). Disconnected, unique bridge, G−e has three components (the far K4 is a component of H−e). NetworkX confirmed: n=12, 2 components, bridges = the added edge, after deletion 3 components [[0..3],[4..7],[8..11]]. These K4s are not CEs (each has C4). Boundary only.

Task G2:
1. Under the required bridge definition, check each sentence of S4. In particular: why u and v lie in the same component of G; why a component D of G not containing u exists if G is disconnected; why D is a component of G−e; why weak closure applies; why δ(G[D])≥3 (use ≥3, not an equality with δ(G)); why |D|<|V(G)|; why this contradicts V-minimality.
2. Also check S1's claim that A and B are well-defined components of G−e under the required definition, and that |A|<n always.
3. If S4 still fails, write the exact failing sentence and the repair, or say it cannot be repaired as stated. Do not paper over it.
4. Confirm L42.1 is not S10. Weak does not imply strong. Optional one-line reminder of the class {K4, K5, K5 ⊔ (K4—bridge—K4)} if you use it; do not invent a CE.

## T047-G3, G4, G5. Wording only, keep NOT CLOSED

G3. T-042 S6 currently says the degree conclusion of L42.2 is "vacuous" on every cubic graph. REFEREE: the conclusion is tautological on a cubic graph because every degree is already 3; the hypothesis "has a bridge" can hold. Keep: the cubic class fails weak closure, so L42 does not apply to cubic-restricted minimality. Propose the replacement sentence. Do not claim L42 applies to cubic-restricted minimality.

G4. T-042 §0 / S15 currently: for a bipartite graph the published Lemma 2.1 conclusion is false independently of minimality, because every cycle is even and 2^k+1 is odd. Add the quantifier sentence: the transferred quantified statement "every V-minimal (or lex-minimal) bipartite CE has every edge in a 2^k+1-cycle" would be vacuous if no bipartite CE exists, and false of every such CE if one exists. Either way the published proof does not transfer. Do not withdraw NOT CLOSED. Do not treat this as a proof that no bipartite CE exists.

G5. T-042 S14 / S17 "cannot be closed without changing the published statement" must not be read as "the cubic conclusion of Lemma 2.1 is refuted". Supportable wording: the published contraction method does not transfer to cubic-restricted minimality; no other argument for the Lemma 2.1 conclusion under cubic-restricted minimality is on file in this repair note. Keep NOT CLOSED. Do not adopt Call 1 CLOSED.

## Output format
- G1 repaired S10, numbered, candidate, not locked.
- G2 verdict on S4 under the required bridge definition: SOUND as candidate / NEEDS FURTHER REPAIR / FAILS. Numbered check. If further repair, give the repaired S4.
- G3, G4, G5 replacement sentences.
- One line: contraction-scope remains NOT CLOSED; L42 remains CANDIDATE_RESULT; do not encode; do not lock.
