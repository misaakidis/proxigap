#!/usr/bin/env python3
"""ROUND 121 -- the safety side, first real data: how large do RS lists actually
get inside the band, on a multiplicative domain versus a generic one?

Exact for a GIVEN word.  Every codeword within distance delta of w agrees with w
on n - T >= k positions, so it is the interpolant of w through SOME k-subset of
its agreement set.  Hence enumerating all C(n,k) subsets, interpolating, and
keeping those whose total agreement is >= n - T finds EVERY list element, with no
error.  We then search over w (random restarts + hill climbing) for the largest
list, which is a LOWER bound on max_w |Lambda(w, delta)| -- the direction that
matters, since a safety theorem must exceed it.

n = 16, k = 8 (rho = 1/2): the band is (1-sqrt(rho), 1-rho) = (0.2929, 0.5), and
by READING_THE_BAND the ladder puts rungs at delta = 1 - rho - t/n:
   t=2 -> delta = 0.3750 (agreement 10, T=6), family C(16,9)  = 11440
   t=3 -> delta = 0.3125 (agreement 11, T=5), family C(8,5)   = 56   [d=2 crystal]
"""
import sys
import itertools
from math import comb, sqrt
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, primitive_root


def build(dom, k, p):
    """Lagrange tensor L[S, j, v] = prod_{j' != j} (v - u_{j'}) / (u_j - u_{j'})."""
    n = len(dom)
    D = np.array(dom, dtype=np.int64) % p
    subs = np.array(list(itertools.combinations(range(n), k)), dtype=np.int64)
    S = len(subs)
    L = np.zeros((S, k, n), dtype=np.int64)
    pts = D[None, :]                                   # (1, n)
    for j in range(k):
        num = np.ones((S, n), dtype=np.int64)
        den = np.ones(S, dtype=np.int64)
        uj = D[subs[:, j]]
        for jp in range(k):
            if jp == j:
                continue
            up = D[subs[:, jp]]
            num = num * ((pts - up[:, None]) % p) % p
            den = den * ((uj - up) % p) % p
        dinv = np.array([pow(int(x), -1, p) for x in den], dtype=np.int64)
        L[:, j, :] = num * dinv[:, None] % p
    return subs, L


def list_size(w, subs, L, p, tmin):
    vals = np.einsum('sjv,sj->sv', L, w[subs]) % p    # (#subsets, n)
    agree = (vals == w[None, :]).sum(axis=1)
    hit = agree >= tmin
    if not hit.any():
        return 0
    return len(np.unique(vals[hit], axis=0))


def best_over_words(dom, k, p, tmin, subs, L, rng, restarts, steps):
    """Seeded hill climb: start from a codeword corrupted on a random T-set, so the
    list is non-empty and the search has a gradient (a uniformly random w has an
    empty list and every single-coordinate move keeps it empty)."""
    n = len(dom)
    D = np.array(dom, dtype=np.int64) % p
    Vk = np.array([[pow(int(v), j, p) for j in range(k)] for v in D], dtype=np.int64)
    best = 0
    T = n - tmin
    for _ in range(restarts):
        f = Vk @ rng.integers(0, p, size=k) % p          # a random codeword
        w = f.copy()
        for i in rng.choice(n, size=T, replace=False):   # corrupt T positions
            w[i] = int(rng.integers(0, p))
        cur = list_size(w, subs, L, p, tmin)
        for _ in range(steps):
            i = int(rng.integers(0, n))
            old = w[i]
            w[i] = int(rng.integers(0, p))
            new = list_size(w, subs, L, p, tmin)
            if new >= cur:
                cur = new
            else:
                w[i] = old
        best = max(best, cur)
    return best


def main():
    rng = np.random.default_rng(121)
    n, k = 16, 8
    rho = k / n
    john, cap = 1 - sqrt(rho), 1 - rho
    print("=" * 96)
    print(f"121. HOW BIG DO RS LISTS GET IN THE BAND?   n={n} k={k} rho={rho}")
    print(f"     Johnson = {john:.4f}, capacity = {cap:.4f};  ladder rungs at"
          f" delta = 0.3750 and 0.3125")
    print("=" * 96)
    for p in (97, 257):
        if (p - 1) % n:
            continue
        g = primitive_root(p)
        a = pow(g, (p - 1) // n, p)
        mu = [pow(a, i, p) for i in range(n)]
        doms = [("mu_16", mu)]
        for t in range(2):
            doms.append((f"random {t}",
                         [int(x) for x in rng.choice(np.arange(1, p), size=n, replace=False)]))
        print(f"\n  p = {p}")
        print(f"{'domain':>10} " + " ".join(f"{'T=%d (d=%.4f)' % (T, T/n):>17}"
                                            for T in (5, 6, 7)))
        for nm, dom in doms:
            subs, L = build(dom, k, p)
            out = []
            for T in (5, 6, 7):
                b = best_over_words(dom, k, p, n - T, subs, L, rng,
                                    restarts=4, steps=110)
                out.append(b)
            print(f"{nm:>10} " + " ".join(f"{v:>17d}" for v in out))
    print()
    print("  Values are LOWER bounds on max_w |Lambda| (best found by search), exact for")
    print("  each w tested.  T=4 is delta=0.25 (below Johnson), T=5,6 are the two in-band")
    print("  ladder rungs, T=7 is delta=0.4375, deep in the band.")


if __name__ == "__main__":
    main()
