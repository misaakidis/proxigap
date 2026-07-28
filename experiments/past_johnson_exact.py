"""What does max_f |Lambda(delta,f)| ACTUALLY do past the Johnson radius?

Nothing in the repository measures the challenge quantity itself above Johnson.
The obstacle was the quantifier: max over f is q^n words.  Two proved facts make
it feasible:

  Coset.listSize_add_mem   |Lambda(C,delta,f)| depends only on the coset f + C
  FirstMoment.card_weight  the coset of a word is its syndrome

so max_f |Lambda(delta,f)| = max over the q^{n-k} SYNDROMES of the number of
words of weight <= delta*n in that coset.  We therefore enumerate low-weight
words, bucket them by syndrome, and take the max -- never touching q^n.

RS[F_q, mu_n, k]: c is a codeword iff its DFT vanishes on frequencies k..n-1,
so the syndrome is (sum_i c_i g^{-i j})_{j=k..n-1}.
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

for (q, n, k, jmax) in [(17, 8, 4, 4), (41, 8, 4, 4), (97, 8, 4, 4),
                        (17, 8, 2, 5), (13, 12, 6, 4)]:
    mx, g = coset_max(q, n, k, jmax)
    rho = k / n
    print(f"\n=== RS[F_{q}, mu_{n}, {k}]   rho = {rho}   generator g = {g} ===")
    print(f"    Johnson radius 1-sqrt(rho) = {1 - rho**0.5:.4f},  "
          f"capacity (n-k)/n = {(n-k)/n:.4f},  C(n,k) = {comb(n,k)}")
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
