"""The higher-energy path: is the subgroup Vinogradov main conjecture true on mu_s?

R_k = #{(a,b) in mu_s^{2k} : sum a_i^j = sum b_i^j, 1<=j<=w}
    = (1/p^w) sum_{xi in F_p^w} |P(xi)|^{2k},  P(xi)=sum_{a in mu_s} e_p(xi.(a,...,a^w)).

Diagonal-exact for k<=w (w power sums pin w points). For k>w:
  DIAGONAL  D_k = #{(a,b): multiset a = multiset b} ~ k! s^k (k<<s);
  ANNEALED  N_k = s^{2k}/p^w (main character term).
MAIN CONJECTURE (needed for full Halasz to close w=Theta(s)):
  R_k <= poly(s) * (D_k + N_k)   for all k -- NO accidental (char-p) excess.

The full Halasz sum S ~ e^{-s/4} p^w sum_k R_k/(16^k (2k)!) is O(1) exactly when
R_k ~ annealed and p~s^2 (the p^w and e^{-s/4} cancel). So this is THE remaining
obligation. This script measures R_k / (D_k + N_k) -- if O(poly), conjecture holds.
"""
import itertools, math, cmath
from math import comb, factorial


def powmod(b, e, m):
    r = 1; b %= m
    while e > 0:
        if e & 1: r = r * b % m
        b = b * b % m; e >>= 1
    return r


def find_gen(p):
    n = p - 1; f = []; x = n; q = 2
    while q * q <= x:
        if x % q == 0:
            f.append(q)
            while x % q == 0: x //= q
        q += 1
    if x > 1: f.append(x)
    for g in range(2, p):
        if all(powmod(g, n // pr, p) != 1 for pr in f): return g
    return 2


def diagonal_exact(s, k):
    """D_k = #{(a,b) in [s]^{2k} : multiset a = multiset b} = sum_{compositions}...
    computed via sum over multisets of (k!/prod m!)^2, using the type (partition)."""
    tot = 0
    # iterate partitions of k -> assign distinct values from s
    def parts(n, mx):
        if n == 0:
            yield []
            return
        for first in range(min(n, mx), 0, -1):
            for rest in parts(n - first, first):
                yield [first] + rest
    for lam in parts(k, k):
        # number of distinct values needed = len(lam); choose ordered distinct from s
        r = len(lam)
        ways_values = 1
        for i in range(r): ways_values *= (s - i)
        # but identical parts are interchangeable -> divide by product of (count of each part size)!
        from collections import Counter
        cnt = Counter(lam)
        sym = 1
        for v in cnt.values(): sym *= factorial(v)
        ways_multisets = ways_values // sym
        multinom = factorial(k)
        for m in lam: multinom //= factorial(m)
        tot += ways_multisets * multinom * multinom
    return tot


def run(p, s, w, kmax):
    g = find_gen(p); zeta = powmod(g, (p - 1) // s, p)
    MU = [powmod(zeta, i, p) for i in range(s)]
    cols = [tuple(powmod(a, j, p) for j in range(1, w + 1)) for a in MU]
    # P(xi) for all xi in F_p^w
    absP2 = []
    for xi in itertools.product(range(p), repeat=w):
        acc = 0j
        for c in cols:
            ph = 0
            for j in range(w): ph += xi[j] * c[j]
            acc += cmath.exp(2j * math.pi * (ph % p) / p)
        absP2.append((acc.real * acc.real + acc.imag * acc.imag))
    print(f"=== mu_{s}/F_{p} (w={w}, s/sqrt p={s/p**0.5:.2f}) ===")
    print(f"  {'k':>2} {'R_k':>14} {'D_k(diag)':>14} {'N_k(anneal)':>12} {'R_k/(D+N)':>10} {'note':>8}")
    for k in range(1, kmax + 1):
        Rk = sum(x ** k for x in absP2) / p ** w
        Dk = diagonal_exact(s, k)
        Nk = s ** (2 * k) / p ** w
        ratio = Rk / (Dk + Nk)
        note = "diag-exact" if k <= w else ("diag" if k < 2 * w else "anneal")
        print(f"  {k:>2} {Rk:>14.1f} {Dk:>14} {Nk:>12.2f} {ratio:>10.3f} {note:>8}")
    print(flush=True)


if __name__ == "__main__":
    run(41, 20, 2, 6)
    run(97, 32, 2, 6)
    run(163, 18, 2, 7)
    print()
    print("R_k/(D_k+N_k) = O(poly) for all k  =>  subgroup Vinogradov main conjecture")
    print("holds empirically  =>  full Halasz closes w=Theta(s). Growth => accidental excess.")
