#!/usr/bin/env python3
"""ROUND 117 -- the first SAFETY-side measurement: does the multiplicative domain
really give bigger lists than a generic domain?

READING_THE_BAND says the attack ladder is the subgroup lattice of Z/n, so a
domain that IS a multiplicative subgroup should admit strictly larger lists
inside the band than a generic n-subset of F_p^*.

Exact computation.  For C = RS[F_p, L, k] and any word w,
    |Lambda(w, delta)| = #{ x in w + C : wt(x) <= delta n },
so   max_w |Lambda(w,delta)| = max over syndromes s of
     #{ x : wt(x) <= T, syn(x) = s },     T = delta*n,
with syn(x) = ( sum_v x_v v^j )_{j=1..n-k}   (dual of RS[L,k] = degrees 1..n-k).

No search over words is needed: it is a finite exact maximum, computed here by a
DP over coordinates with the syndrome held as an m-dimensional array and each
symbol contributing a cyclic roll.
"""
import sys
from math import sqrt
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import primitive_root


def list_profile(p, L, k):
    """returns array M[T] = max_s #{x : wt(x) <= T, syn(x) = s}, T = 0..n-k+1."""
    n = len(L)
    m = n - k
    Tmax = m + 1
    shape = (p,) * m
    f = np.zeros((Tmax + 1,) + shape, dtype=np.int64)
    f[0][(0,) * m] = 1
    P = [[pow(int(v), j + 1, p) for j in range(m)] for v in L]
    for v in range(n):
        nf = f.copy()
        for c in range(1, p):
            delta = tuple((c * P[v][j]) % p for j in range(m))
            for w in range(Tmax):
                if f[w].any():
                    nf[w + 1] += np.roll(f[w], shift=delta, axis=tuple(range(m)))
        f = nf
    cum = np.cumsum(f, axis=0)
    return [int(cum[T].max()) for T in range(Tmax + 1)]


def main():
    rng = np.random.default_rng(20260816)
    print("=" * 104)
    print("117. MAX LIST SIZE, EXACT:  MULTIPLICATIVE DOMAIN  vs  GENERIC DOMAIN")
    print("=" * 104)
    cells = ((6, 3, 13), (6, 3, 31), (6, 3, 43), (6, 3, 61),
             (8, 4, 17), (10, 5, 11))
    for (n, k, p) in cells:
        if (p - 1) % n:
            continue
        g = primitive_root(p)
        a = pow(g, (p - 1) // n, p)
        mu = [pow(a, i, p) for i in range(n)]
        rho = k / n
        john = 1 - sqrt(rho)
        cap = 1 - rho
        prof_mu = list_profile(p, mu, k)
        draws = 12 if p < 40 else 6
        prof_r = []
        for _ in range(draws):
            Lr = [int(x) for x in rng.choice(np.arange(1, p), size=n, replace=False)]
            prof_r.append(list_profile(p, Lr, k))
        prof_r = np.array(prof_r)
        print(f"\n  n={n} k={k} p={p}   rho={rho:.3f}  unique={cap/2:.4f}"
              f"  Johnson={john:.4f}  capacity={cap:.4f}   ({draws} random domains)")
        print(f"{'T':>3} {'delta':>8} {'regime':>10} {'mu_n':>10}"
              f" {'random min':>11} {'median':>9} {'max':>9}  verdict")
        for T in range(1, len(prof_mu)):
            delta = T / n
            reg = ("<unique" if delta <= cap / 2 else
                   "<Johnson" if delta <= john else
                   "BAND" if delta < cap else ">=cap")
            mm = prof_mu[T]
            col = prof_r[:, T]
            if mm > col.max():
                verdict = "mu_n BEATS every random domain"
            elif mm == col.max():
                verdict = "ties the best random domain"
            else:
                verdict = ""
            print(f"{T:3d} {delta:8.4f} {reg:>10} {mm:10d}"
                  f" {col.min():11d} {int(np.median(col)):9d} {col.max():9d}  {verdict}")
    print()
    print("  The prediction under test: inside the BAND the multiplicative domain should")
    print("  admit strictly larger lists, because only it has the mu_d-periodic families.")


if __name__ == "__main__":
    main()
