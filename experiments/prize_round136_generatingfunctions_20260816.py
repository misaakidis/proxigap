#!/usr/bin/env python3
"""ROUND 136 -- the analytic-combinatorics pass: generating functions, complex
counting, eigenvalues/minors, Gauss periods, alternating tails.

P1. THE AGREEMENT GENERATING FUNCTION AND ITS EXACT DECOMPOSITION.
    For w in F_p^n and the RS code C (MDS, dim k), define
        A_w(z) = sum_{c in C} z^{agree(w,c)} = sum_a A_a z^a ,
        N_j(w) = #{j-subsets S : w|_S extends to a codeword}          (j > k:
                 each S is claimed by AT MOST one codeword, so
                 N_j = sum_c C(agree(w,c), j) exactly).
    Claims (to verify exactly):
      (i)   N_j(w) = C(n,j) p^{k-j} for EVERY w when j <= k  (MDS universality)
      (ii)  A_w(z) = p^{k-n} (z + p - 1)^n  +  sum_{j>k} E_j(w) (z-1)^j ,
            E_j := N_j - C(n,j) p^{k-j}     (mean + excess, excess above k only)
      (iii) |Lambda_{>=tau}| = sum_{j>=tau} (-1)^{j-tau} C(j-1, tau-1) N_j(w)
            (binomial tail inversion -- the alternating tail functional)

P2. COMPLEX COUNTING / GAUSS PERIODS.  With e_p(x) = exp(2 pi i x / p),
        N(lam) := #{S subset mu_n, |S| = s, sum(S) = lam}
                = [x^s] (1/p) sum_t e_p(-lam t) prod_{v in mu_n} (1 + x e_p(tv)),
    and log prod = sum_m (-1)^{m+1} (x^m/m) eta(mt),  eta(u) = sum_v e_p(uv)
    the GAUSS PERIODS.  Verify, and measure max_t |[x^s] prod| -- the quantity
    that controls max-vs-mean through pure exponential sums.

P3. EIGENVALUES / MINORS OVER C.  The prize code's evaluation matrix is the
    truncated DFT.  Over C its k x k minors never vanish (distinct nodes); the
    bad primes of the corpus are the prime factors of these algebraic integers.
    Measure |det| of all C(16,8) minors of [alpha^{ij}] (alpha = e^{2 pi i/16}),
    grouped by the number of antipodal pairs in the row set.
"""
import sys
import itertools
from fractions import Fraction
from math import comb, log2, pi

import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup


# ------------------------------------------------------------------- P1 -----
def all_codewords(mu, k, p):
    n = len(mu)
    V = np.zeros((k, n), dtype=np.int64)
    for d in range(k):
        V[d] = [pow(int(x), d, p) for x in mu]
    cs = np.array(list(itertools.product(range(p), repeat=k)), dtype=np.int64)
    return cs @ V % p                          # (p^k, n)


def p1(n, k, p, tau_list, trials=4):
    alpha, _ = setup(n, p)
    mu = np.array([pow(int(alpha), i, p) for i in range(n)], dtype=np.int64)
    CW = all_codewords(mu, k, p)
    rng = np.random.default_rng(1)
    print(f"--- P1: n={n}, k={k}, p={p}  ({p**k} codewords enumerated) ---")
    okA = okB = okC = True
    for trial in range(trials):
        if trial == 0:
            w = CW[rng.integers(len(CW))].copy()
            w[rng.choice(n, 3, replace=False)] = rng.integers(0, p, 3)   # near-codeword
        else:
            w = rng.integers(0, p, n)
        agree = (CW == w[None, :]).sum(axis=1)
        A = np.bincount(agree, minlength=n + 1)                 # A_a
        N = [int(sum(int(A[a]) * comb(a, j) for a in range(n + 1)))
             for j in range(n + 1)]
        # (i)
        for j in range(k + 1):
            if N[j] != comb(n, j) * p ** (k - j):
                okA = False
        # (ii) exact with Fractions
        E = [N[j] - Fraction(comb(n, j) * p ** k, p ** j) for j in range(n + 1)]
        assert all(E[j] == 0 for j in range(k + 1))
        for a in range(n + 1):
            mean_a = Fraction(comb(n, a) * (p - 1) ** (n - a) * p ** k, p ** n)
            exc_a = sum(E[j] * (-1) ** (j - a) * comb(j, a)
                        for j in range(max(a, k + 1), n + 1))
            if mean_a + exc_a != A[a]:
                okB = False
        # (iii)
        for tau in tau_list:
            lhs = int(A[tau:].sum())
            rhs = sum((-1) ** (j - tau) * comb(j - 1, tau - 1) * N[j]
                      for j in range(tau, n + 1))
            if lhs != rhs:
                okC = False
        if trial < 2:
            Es = {j: int(E[j]) for j in range(k + 1, n + 1) if E[j] != 0}
            print(f"    w#{trial}: |Lam>={tau_list[0]}| = {int(A[tau_list[0]:].sum()):4d}"
                  f"   excess profile E_j (j>k): {Es}")
    print(f"    (i) MDS universality N_j = C(n,j)p^(k-j) for j<=k, all w: {okA}")
    print(f"    (ii) A(z) = p^(k-n)(z+p-1)^n + sum E_j (z-1)^j  exactly:   {okB}")
    print(f"    (iii) tail identity |Lam| = alternating sum of N_j:        {okC}")
    print()


# ------------------------------------------------------------------- P2 -----
def p2(n, s, p):
    alpha, _ = setup(n, p)
    mu = [pow(int(alpha), i, p) for i in range(n)]
    e = lambda x: np.exp(2j * pi * (x % p) / p)
    # direct
    from collections import Counter
    cnt = Counter()
    for S in itertools.combinations(mu, s):
        cnt[sum(S) % p] += 1
    # GF
    print(f"--- P2: n={n}, s={s}, p={p}  Gauss periods ---")
    coef_s = np.zeros(p, dtype=complex)
    for t in range(p):
        poly = np.array([1.0 + 0j])
        for v in mu:
            poly = np.convolve(poly, np.array([1.0, e(t * v)]))
        coef_s[t] = poly[s]
    worst = 0.0
    for lam in range(p):
        Nlam = np.real(sum(e(-lam * t) * coef_s[t] for t in range(p)) / p)
        worst = max(worst, abs(Nlam - cnt.get(lam, 0)))
    eta = np.array([sum(e(t * v) for v in mu) for t in range(p)])
    print(f"    GF identity max error over all lam: {worst:.2e}")
    print(f"    mean N = C(n,s)/p = {comb(n,s)/p:.4f};  max_lam N = {max(cnt.values())}")
    print(f"    max_t!=0 |eta(t)| = {abs(eta[1:]).max():.4f}   (trivial bound n = {n},"
          f" sqrt-heuristic sqrt(n) = {n**0.5:.3f})")
    print(f"    max_t!=0 |[x^s]prod| = {abs(coef_s[1:]).max():.4f}"
          f"   (controls max-mean: (1/p)*sum_t!=0 <= {abs(coef_s[1:]).sum()/p:.4f})")
    print()


# ------------------------------------------------------------------- P3 -----
def p3(n=16, k=8):
    print(f"--- P3: |det| of all C({n},{k}) k x k minors of the mu_{n} DFT over C ---")
    alpha = np.exp(2j * pi / n)
    F = np.array([[alpha ** (i * j) for j in range(k)] for i in range(n)])
    from collections import defaultdict
    stats = defaultdict(list)
    for S in itertools.combinations(range(n), k):
        pairs = sum(1 for i in S if (i + n // 2) % n in S) // 2
        d = abs(np.linalg.det(F[list(S), :]))
        stats[pairs].append(d)
    print(f"    {'antipodal pairs':>16} {'#subsets':>9} {'min|det|':>10} {'median':>10} {'max|det|':>10}")
    for pr in sorted(stats):
        v = np.array(stats[pr])
        print(f"    {pr:16d} {len(v):9d} {v.min():10.4f} {np.median(v):10.4f} {v.max():10.4f}")
    allv = np.concatenate([np.array(v) for v in stats.values()])
    print(f"    global: min = {allv.min():.4f} (never 0: Vandermonde, distinct nodes),"
          f" product of all |det|^2 = 1e{2*np.sum(np.log10(allv)):.1f}")
    print()


def main():
    print("=" * 100)
    print("136. GENERATING FUNCTIONS, COMPLEX COUNTING, MINORS")
    print("=" * 100)
    p1(8, 4, 17, [5, 6, 7])
    p1(8, 4, 41, [5, 6, 7], trials=3)
    p2(8, 4, 17)
    p2(8, 4, 41)
    p2(16, 8, 97)
    p3()


if __name__ == "__main__":
    main()
