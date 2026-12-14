# Short-swap certificates for a common algebraic lift

Exploratory follow-up to [Resolving product fibres one p-adic digit at a time](P_ADIC_FIBRE_RESOLUTION_20261214.md). The prize is not proved.

## Resultant bound at the scalar prime [P]

At conductor \(256\) write \(Q_s=(P_A-P_B)/X\) for a disjoint \(s\)-swap satisfying the label-product constraint. Its degree is at most \(s-2\). By the reciprocal identity in the preceding note, common vanishing of two such equations modulo \(r^k\) at a nonzero pole implies common vanishing modulo the mirror prime to the same depth. A nonzero resultant norm is therefore divisible by \(r^{2k}\).

Let \(B_s\) bound the mean, over all complex embeddings, of the sum of squared coefficient magnitudes of \(Q_s\). The first 128 powers of the primitive root are orthonormal for this coefficient calculation. Exponents differing by 128 contribute with opposite signs.

- \(B_3=24\) suffices. Each of the two coefficients is a signed difference of two sums of three roots. After collecting antipodal exponents the sum of absolute coefficients is at most 6 and each coordinate magnitude is at most 2.
- \(B_4=80\) suffices. Each outer coefficient contributes at most 16. The middle coefficient contributes at most 48. A given product occurs at most twice among the pairs of one four-set, since equal-product pairs form a matching. After antipodal collection the difference has coordinate magnitudes at most 4 and absolute sum at most 12.
- For \(s\ge5\), one sufficient bound is \(B_s=8s+8\lfloor s/2\rfloor\binom{s}{2}+4\sum_{j=3}^{s-3}\binom{s}{j}^2\). The outer coefficients use the same root-sum estimate. The pair-product coefficients use the matching bound, and their complementary coefficients have the same magnitude because both subsets have the same total product. The interior coefficients use the squared absolute sum. This gives \(B_5=200\), \(B_6=2008\), \(B_7=10360\), and \(B_8=45648\).

Hadamard on the Sylvester matrix, followed by the arithmetic–geometric mean inequality across embeddings, gives
\[
|N(\operatorname{Res}(Q_a,Q_b))|
\le B_a^{64(b-2)}B_b^{64(a-2)}.
\]
If this bound is below \(r^{2k}\), the resultant vanishes. The minimum sufficient depths from these bounds are:

| Swap lengths | Depth \(k\) |
|---|---:|
| 3 and 3 | 2 |
| 3 and 4 | 2 |
| 3 and 5 | 3 |
| 3 and 6 | 4 |
| 3 and 7 | 5 |
| 3 and 8 | 6 |
| 4 and 4 | 4 |
| 4 and 5 | 5 |
| 5 and 5 | 6 |

When one comparison is a 3-swap, its equation is linear with unit leading coefficient at the selected prime. A vanished resultant then forces the other comparison to lift at that exact root. For two longer equations, a common factor needs a separate check at the tracked root.

## Triple control checks [T]

At conductor 16, 96 triples that agree modulo \(p^2\) were sampled from each control at \(p=97,113,257\), using seed 20261214. The two cancelled equations had a common factor through the tracked lift in 96, 82, and 95 cases respectively. None of 96 sampled splitting triples at each prime had such a factor. All 96 sampled agreeing triples at the heavier \(12289\) control lifted. The 15 agreeing but coprime exceptions had resultant norms equal to a power of two times \(p^4\). None contained two comparisons from one endpoint of lengths 3 and at most 4. These are sample statements about the three-way tests, rather than a classification of triples at the scalar prime.

## Closing target [C]

Fix an anchor in a residue fibre and a 3-swap identifying its exact pole. The table certifies short comparisons that remain together to the indicated depth. It gives no bound on the number of comparisons that leave earlier, or on the number that are long from the start. A closing proof needs a uniform bound on those departing members, using the polygon and both product constraints. Counting independent Hensel lifts or controlling the size of the largest exact branch alone leaves this gap.

## Escape-depth test at the known control lift [T]

At \(p=12289,\ \beta=12169\), recover the lift from the 3-swap with masks 517 and 16672. The first six base-\(p\) digits are \(12169,12253,11012,8026,643,8273\). Enumerate every unordered colliding pair at the residue pole, cancel its common core, and evaluate its product difference at that lift modulo \(p^6\).

| Swap length | Pairs vanishing modulo \(p^6\) | Pairs with \(p\)-adic valuation exactly 1 |
|---|---:|---:|
| 3 | 3780 | 0 |
| 4 | 420 | 0 |
| 5 | 80 | 0 |
| 6 | 0 | 18 |
| 7 | 0 | 4 |

The 22 pairs that escape are all in two-member residue fibres. Among those 22 pairs there are only five first nonzero digits, with multiplicities \(6,6,6,2,2\). The earlier exact characteristic-zero checks identified the surviving short pairs as agreements at the algebraic pole. This test distinguishes escaping differences from finite-precision survivors directly.

## First escape as a short-vector problem [P]+[C]

Fix the exact lift \(\alpha\) locally and suppose its shifted labels \(u_y=\alpha-y\) are local units. At a split odd prime define
\[
L_y=\frac{\log_r(u_y^{\,r-1})}{r}\pmod r.
\]
For a residue collision with signed swap vector \(v\), its product ratio \(w=\prod_yu_y^{v_y}\) is \(1\) modulo \(r\). By multiplicativity of the logarithm,
\[
\sum_y v_yL_y=(r-1)\frac{w-1}{r}\pmod r.
\]
The first escape occurs exactly when this linear form is nonzero. Its kernel therefore describes agreement through \(r^2\) within the original residue relation set. The remaining conjectural estimate must count feasible signed swaps through one anchor, with their balance and label-product constraints. Taking the rank of the extra form gives no such count by itself.
