"""What does max_f |Lambda(delta,f)| ACTUALLY do past the Johnson radius?

Nothing in the repository measures the challenge quantity itself above Johnson.
The obstacle was the quantifier: max over f is q^n words.  Two proved facts make
it feasible:

  Coset.listSize_add_mem     |Lambda(C,delta,f)| depends only on the coset f + C
  FirstMoment.card_weight_eq the exact number of words of each weight

so max_f |Lambda(delta,f)| = max over the q^{n-k} SYNDROMES of the number of
words of weight <= delta*n in that coset.  We therefore enumerate low-weight
words, bucket them by syndrome, and take the max -- never touching q^n.

RS[F_q, mu_n, k]: c is a codeword iff its DFT vanishes on frequencies k..n-1,
so the syndrome is (sum_i c_i g^{-i j})_{j=k..n-1}.

WHAT THIS CAN AND CANNOT SHOW -- read before using the output.

At n = 8, rho = 1/2 the Johnson radius is 1 - sqrt((k-1)/n) = 1 - sqrt(3/8) =
0.3876 and capacity is 0.5, so the whole open window is NARROWER THAN ONE GRID
STEP (1/8 = 0.125): j = 3 is 0.375, still below Johnson, and j = 4 is capacity
itself, where max|Lambda| = C(n,k) is already a theorem
(PerCode.capacity_admissible_iff).  So THESE RUNS SAY NOTHING about the region
past Johnson.  They are kept as a cross-check of the machinery: j = 4 must come
out at exactly C(8,4) = 70, and it does.

The smallest informative point is n = 12, k = 6, j = 5 (delta = 0.4167, against a
Johnson radius of 1 - sqrt(5/12) = 0.3545).  It needs C(12,5)*12^5 = 1.97e8
weight-5 words bucketed into 13^6 = 4.8e6 syndromes -- feasible but well beyond a
few minutes in this loop, so it is NOT run here.  Anyone extending this should
start there, and should vectorise the support loop before trying n = 16.
"""
import numpy as np
from itertools import combinations
from math import comb, isqrt

def find_gen(q, n):
    """an element of exact order n in F_q^*."""
    assert (q - 1) % n == 0
    for a in range(2, q):
        g = pow(a, (q - 1) // n, q)
        if all(pow(g, n // p, q) != 1 for p in {2, 3, 5, 7, 11, 13} if n % p == 0):
            if pow(g, n, q) == 1 and g != 1:
                return g
    raise RuntimeError("no generator")

def coset_max(q, n, k, jmax):
    """max_f |Lambda(j/n, f)| for j = 0..jmax, by syndrome bucketing."""
    g = find_gen(q, n)
    pts = [pow(g, i, q) for i in range(n)]
    ginv = pow(g, q - 2, q)
    # syndrome matrix: rows j = k..n-1, cols i = 0..n-1, entry g^{-i j}
    H = np.array([[pow(ginv, (i * j) % n, q) for i in range(n)]
                  for j in range(k, n)], dtype=np.int64)
    s = n - k
    powq = np.array([q ** t for t in range(s)], dtype=np.int64)
    nsyn = q ** s
    # counts[j] = histogram over syndromes of #words of weight exactly j
    counts = np.zeros((jmax + 1, nsyn), dtype=np.int64)
    counts[0][0] = 1
    for w in range(1, jmax + 1):
        for supp in combinations(range(n), w):
            # all nonzero value tuples on supp
            vals = np.array(np.meshgrid(*[np.arange(1, q)] * w, indexing="ij"),
                            dtype=np.int64).reshape(w, -1)          # w x (q-1)^w
            syn = (H[:, list(supp)] @ vals) % q                     # s x N
            idx = (syn.T * powq).sum(axis=1)                        # N
            np.add.at(counts[w], idx, 1)
    cum = np.cumsum(counts, axis=0)
    return [int(cum[j].max()) for j in range(jmax + 1)], g

def johnson_ok(n, k, j):
    """is j/n strictly below the Johnson radius, i.e. (1-j/n)^2 > (k-1)/n ?"""
    from fractions import Fraction as Fr
    return (1 - Fr(j, n)) ** 2 > Fr(k - 1, n)

def johnson_bound(n, k, j):
    from fractions import Fraction as Fr
    K, d = Fr(k - 1, n), Fr(j, n)
    num, den = (1 - K) - d, (1 - d) ** 2 - K
    return None if den <= 0 else float(num / den)

# only the cases that finish quickly; see the header for why they are
# inconclusive above Johnson, and for the smallest informative point.
for (q, n, k, jmax) in [(17, 8, 4, 4), (41, 8, 4, 4)]:
    mx, g = coset_max(q, n, k, jmax)
    rho = k / n
    print(f"\n=== RS[F_{q}, mu_{n}, {k}]   rho = {rho}   generator g = {g} ===")
    # the bound uses (k-1)/n, not rho = k/n; at small n these differ a lot
    print(f"    Johnson radius 1-sqrt((k-1)/n) = {1 - ((k-1)/n)**0.5:.4f}"
          f"  [1-sqrt(rho) = {1 - rho**0.5:.4f}],  "
          f"capacity = {(n-k)/n:.4f},  C(n,k) = {comb(n,k)}")
    print(f"{'j':>3} {'delta':>7} {'max|L|':>8} {'Johnson':>10} {'packing':>9} {'avg':>12}")
    for j in range(jmax + 1):
        jb = johnson_bound(n, k, j)
        jbs = f"{jb:.2f}" if jb is not None else "vacuous"
        pack = comb(n, k) / comb(n - j, k) if n - j >= k else float("inf")
        # average list size = |C| * V_j / q^n
        V = sum(comb(n, i) * (q - 1) ** i for i in range(j + 1))
        avg = q ** k * V / q ** n
        star = "" if johnson_ok(n, k, j) else "   <-- past Johnson"
        print(f"{j:>3} {j/n:>7.4f} {mx[j]:>8} {jbs:>10} {pack:>9.2f} {avg:>12.3e}{star}")
