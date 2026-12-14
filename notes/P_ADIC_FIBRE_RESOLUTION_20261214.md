# Resolving product fibres one p-adic digit at a time

Exploratory synthesis, 2026-12-14. The tests identify which modular agreements persist, which split, and which require arithmetic bounds beyond finite-field incidence geometry. **The prize is not proved.**

## Set-up and exact identities

For a half-subset \(U\subset\mu_n\), put \(P_U(X)=\prod_{y\in U}(X-y)\). At an off-domain pole \(\beta\), group subsets by both \(\prod_{y\in U}y\) and \(P_U(\beta)\). Write \(F\) for a fibre size and \(C=\binom n{n/2}\).

- **Joint eigenspaces [P].** The characters of the product labels give commuting diagonal operators on the subset basis. A fibre is a joint eigenspace. The uniform subset state gives outcome \(g\) probability \(F_g/C\). The two-sample collision probability is \(\sum_g(F_g/C)^2\). The fibre bound concerns the maximum single-outcome probability.
- **Swap weights [P].** For ordered disjoint swaps of size \(s\) satisfying both product equalities, the exact midpoint energy weight is \(\binom{n-2s}{n/2-s}/C\). The character-product surrogate uses \(4^{-s}\). Use the exact weight for the energy budget. See §§390–391 of the [round note](PRIZE_PROOF_O026_20260902.md).
- **Antipodal support [P]+[T].** For phases \(a,b\), the factor \(1+\cos a\cos b+z(\cos a+\cos b)\) marks singly occupied antipodal pairs. Character orthogonality gives nonnegative coefficients and even powers of \(z\). At \(n=16,\ p=12289,\ \beta=12169\), the surrogate excess was \(2151/4096\) with constant coefficient zero. Every contributing swap split a pair. At \(\beta=1026\), the total was \(5/256\), with constant coefficient \(1/2048\). See the [§393 harness](../experiments/o026zzzzzy29_antipodal_support.py).
- **Mirror resultant [P]+[T].** Cancel the common core and set \(Q=(P_A-P_B)/X\) for the two disjoint \(s\)-sets. The product constraint gives \(\deg Q\le s-2\). If \(P=\prod A=\prod B\), then \(X^{s-2}\overline Q(1/X)=(-1)^sP^{-1}Q(X)\). A common nonzero root at one split prime gives a reciprocal common root at its mirror prime. Agreement modulo \(p^k\) at a split degree-one prime forces \(p^{2k}\) to divide the absolute norm of a nonzero resultant. The control 4- and 5-swap at \(\beta=1026\) had common roots \(1026\) and \(9618=1026^{-1}\) at mirror embeddings, with resultant norm \(2^{27}12289^2\). A Cayley transform gives the real-subfield form of this obstruction.

## The next-digit measurement

**[P]** Lift the roots of unity by Hensel lifting and write a candidate pole as \(\beta+pt\). In a fixed residue fibre, subset \(U\) has next product digit \(c_U+td_U\) in \(\mathbb F_p\), with \(d_U=P_U(\beta)\sum_{y\in U}(\beta-y)^{-1}\pmod p\).
Here \(c_U\) is the next digit at the chosen representative of \(\beta\), after removing the common residue digit. Distinct slopes give exactly one vote. Equal slopes give either no vote or agreement for every \(t\) at this step. In the dual plane of points \((d_U,c_U)\), a branch is a line \(c+td=k\).

**[P]+[T]** The moments \(M_j(U)=\sum_{y\in U}(\beta-y)^{-j}\) determine Taylor coefficients through Newton identities in the characteristics tested. For an \(s\)-swap at \(\beta\ne0\), the bound on \(\deg Q\) puts the first differing moment at order at most \(s-2\). Every 3-swap is simple. One moment separated all members in 1,216 of 1,552 largest control fibres, and two moments separated all members in all 1,552. At both poles over 12289, the first moment separated every colliding pair. Distinct slopes are compatible with a common lift.
e0), the first differing moment occurs by order (s-2), from the degree bound on (Q). Every 3-swap is simple. One moment separated all members in 1,216 of 1,552 largest control fibres, and two moments separated all members in all 1,552. At both poles over (12289), the first moment separated every colliding pair. Distinct slopes are compatible with a common lift.

## What the control tests found

All rows here use (n=16). The small-prime sweeps cover every nonzero off-domain pole and include all ties for largest fibre.

| Test | Finding | Status |
|---|---|---|
| Sweep over (97,113,257) | All 1,552 largest fibres split at the first extra digit. The largest sizes at the three primes were 18, 14, and 14. The largest surviving classes among fibres of those sizes were 10, 5, and 8. | [T] |
| Heavier pole (12169) over (12289) | Of 4,302 colliding pairs, 4,280 vote for digit 12253. It preserves all 710 fibres of size at least three. Those fibres lift to the same characteristic-zero pole. The other 22 pairs occur in two-member fibres. | [T] |
| Lighter pole (1026) over (12289) | All 198 colliding pairs occur in two-member fibres. Each pair lifts individually. Their votes are spread across 12 digits, and the best retains 70 pairs. | [T] |
| Representative deeper lifts | Branch sizes (18\to10, 14\to5, 14\to8, 5\to5) persisted through \(p^5\). Exact cyclotomic GCDs had degrees (2,1,2,1), respectively, and vanished at the tracked branches. These are representative cases, not a deeper sweep of every fibre. | [T] |
| Counting algebraic branches | One 18-member fibre is covered by certified branches of sizes (10,3,3,3,3). Their sizes sum to 22 and their union has 18 members. They account for only 57 of 153 pairs. At (p=113), some three-member first-digit branches have characteristic-zero GCD 1. | [T] |
| Anchored comparisons | In representative fibres, good fully resolved anchors needed 7, 10, 3, and 1 distinct lifts at (97,113,257,12289), respectively. These lifts separated by (p^2) and did not split further through \(p^6\). Every anchor in the structured five-member fibres used one lift. | [T] |
| Naive integral lift | Small Gaussian rational lifts made the variance estimate vacuous. At (12169), such a lift produced five exact singleton values. The lift recovered from a 3-swap gave one exact class of size five and zero variance. | [T] for partitions, [M] for nonzero numerical variances |

A catalog of individual pair lifts is too permissive. Simple roots lift individually even in dispersed fibres. At the small primes, one largest fibre can yield dozens of distinct pair-level algebraic factors. Counting their pairwise resultants as independent can also overcharge the same obstruction. For example, at (p=257, \beta=15), the three certified lift factors had the same resultant norm \(2\cdot7^{12}\cdot257^2\) for every pair.

## Concentration test and the remaining bound

Let \(C(t)\) count distinct unordered pairs that agree at digit \(t\). The vote count determines \(\sum_t C(t)\), while \(\max_t C(t)\ge\sum_t C(t)^2/\sum_t C(t)\) when some pairs survive.
If the branches have sizes \(F_j(t)\), the collision probability is \(\mathcal P(t)=\sum_j(F_j(t)/F)^2=1/F+2C(t)/F^2\). If their sizes are bounded by \(L\), then \(\mathcal P(t)\le L/F\).

**[T]+[M]** Exact best-digit retention of distinct pairs was substantially higher than in controls that fixed the slopes and assigned independent uniform intercepts. Eight randomized controls per fibre were used for the peak comparison.

| Prime | Median actual peak | Median randomized peak | Maximum actual peak |
|---|---:|---:|---:|
| 97 | 14.3% | 3.9% | 32.0% |
| 113 | 14.1% | 4.4% | 20.5% |
| 257 | 21.4% | 5.6% | 30.8% |

The actual peak exceeded all eight matched controls in 1,254 of 1,552 fibres. The mean over digits was at or below (1/p) throughout this particular small-prime sweep. In a separate one-randomization-per-fibre test, after removing vote pairs sharing an endpoint, disjoint pairs voted for the same digit about 4, 3, and 14 times as often as the randomized controls at (97,113,257). The randomized baselines are descriptive controls, and fibres related by symmetry are not independent samples.

**[C] Closing target.** Prove a quantitative bound on how much one step of reduction can enlarge a fibre at the scalar prime (r) and conductor (256). A possible route is to bound the second moment of (C(t)) from below for any oversized fibre, using the polygon origin of both intercepts and reciprocal-moment slopes. Then bound the size of a branch at a retaining digit, including agreements that die at deeper digits. The mirror resultant can certify sufficiently deep agreement when its norm is bounded. It does not bound the initial loss of concentration or the total mass of several algebraic branches merging at one pole.

**[D] Physical interpretation.** Diffraction motivates studying the concentration of squared amplitudes and the refinement of the recorded outcome. The antisymmetric three-point determinant detects distinct slopes refocusing at one digit. The Leopoldt analogy concerns rank retained by full local logarithms. Here the open question is quantitative loss at the first residue level, even when finer local information separates the states.

## Reproduction outline

For each prime, choose a primitive generator and its order-(n) power. Enumerate half-subsets, bucket by both products, and lift the root of unity as needed to (p^k). For every simple pair, compute the next-digit vote by solving ((d_U-d_V)t=c_V-c_U). Counting branch sizes via the affine values gives the exact retention and pair energy. For lift certification, cancel the common core, take the GCD of the resulting swap polynomials over (mathbb Q(zeta_n)), and evaluate a locally primitive form at the tracked pole to the tested precision. For the peak control, keep the slopes and draw fresh uniform intercepts independently, using NumPy generator seed 56026. The disjoint-pair control used seed 143. The control sweep scripts were scratch experiments. The §393 antipodal-support harness is in the repository worktree.
