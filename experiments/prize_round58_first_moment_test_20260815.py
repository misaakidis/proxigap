#!/usr/bin/env python3
"""
ROUND 58 §4b -- the discriminating measurement.

R51's surviving heuristic for the number of band-vanishing sets in mu_n < F_p^x was

    #orbits ~ n^(s-1) / (s! * p^(s-2)).

R58 §4 argues from the floppy rotation mode that the correct form is

    #orbits ~ n^(s-1) / (s! * p^w),

the naive first moment over s-subsets divided by the size of the rotation orbit -- the one
guaranteed floppy mode of Maxwell counting.  The two agree exactly when s = w+2, which is the
trinomial case and the only case R51 ever measured.  At s = w+3 they differ by a factor of p.

This script measures the truth at s = w+3, w = 3, s = 6, exhaustively, by meet-in-the-middle:
split a 6-set into two 3-sets and match (p1,p2,p3) against its negation.
"""
import itertools
import math
import sys

import numpy as np


def primitive_root(p):
    fac, m, d = [], p - 1, 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
    raise RuntimeError


def mu_subgroup(p, n):
    assert (p - 1) % n == 0
    z = pow(primitive_root(p), (p - 1) // n, p)
    return [pow(z, k, p) for k in range(n)], z


def count_sets(p, n, w=3, s=6, verbose=True):
    """Exhaustive count of s-subsets S of mu_n < F_p^x with p_1(S)=..=p_w(S)=0, by
    meet-in-the-middle over 3+3.  Returns (#sets, #rotation orbits, examples)."""
    assert (s, w) == (6, 3)
    mu, z = mu_subgroup(p, n)
    x = np.array(mu, dtype=np.int64)
    x1, x2, x3 = x % p, (x * x) % p, (x * x % p * x) % p

    tri = np.array(list(itertools.combinations(range(n), 3)), dtype=np.int32)
    a, b, c = tri[:, 0], tri[:, 1], tri[:, 2]
    P1 = (x1[a] + x1[b] + x1[c]) % p
    P2 = (x2[a] + x2[b] + x2[c]) % p
    P3 = (x3[a] + x3[b] + x3[c]) % p
    key = P1 + p * P2 + (p * p) * P3
    neg = ((-P1) % p) + p * ((-P2) % p) + (p * p) * ((-P3) % p)
    del P1, P2, P3

    order = np.argsort(key, kind="stable")
    ks = key[order]
    lo = np.searchsorted(ks, neg, side="left")
    hi = np.searchsorted(ks, neg, side="right")
    cand = np.nonzero(hi > lo)[0]
    if verbose:
        print(f"      triples={len(tri)}  candidate-triples-with-a-partner={len(cand)}  "
              f"total-pairs={int((hi - lo).sum())}")

    found = set()
    for i in cand:
        Ti = tri[i]
        seti = (int(Ti[0]), int(Ti[1]), int(Ti[2]))
        for j in order[lo[i]:hi[i]]:
            Tj = tri[j]
            u = (int(Tj[0]), int(Tj[1]), int(Tj[2]))
            if seti[0] == u[0] or seti[0] == u[1] or seti[0] == u[2]:
                continue
            if seti[1] == u[0] or seti[1] == u[1] or seti[1] == u[2]:
                continue
            if seti[2] == u[0] or seti[2] == u[1] or seti[2] == u[2]:
                continue
            found.add(tuple(sorted(seti + u)))

    # rotation orbits: index k -> k+1 mod n (multiplication by z)
    orbits = set()
    for S in found:
        best = min(tuple(sorted((e + t) % n for e in S)) for t in range(n))
        orbits.add(best)

    # sanity: verify a few
    for S in list(found)[:3]:
        vals = [mu[e] for e in S]
        for r in (1, 2, 3):
            assert sum(pow(v, r, p) for v in vals) % p == 0, (p, n, S, r)
    return len(found), len(orbits), sorted(orbits)[:2], mu


def coset_orbits(p, n, w=3, s=6):
    """How many of the orbits are cosets (the crystal family)?  s=6 does not divide any power of
    two, so at n a power of two there are none; count anyway for honesty."""
    return 0 if n & (n - 1) == 0 and s & (s - 1) else None


def main():
    cells = [
        (97, 32), (193, 64), (257, 128), (769, 256), (257, 256),
    ]
    if len(sys.argv) > 1 and sys.argv[1] == "--quick":
        cells = cells[:3]
    s, w = 6, 3
    print("=" * 100)
    print("§4b  s = w+3 = 6, w = 3 -- exhaustive, the two heuristics differ by a factor of p")
    print("=" * 100)
    print(f"  {'p':>6} {'n':>5} | {'measured sets':>13} {'orbits':>7} | "
          f"{'R58 n^(s-1)/(s!p^w)':>20} {'R51 n^(s-1)/(s!p^(s-2))':>24} | verdict")
    rows = []
    for (p, n) in cells:
        nsets, norb, ex, mu = count_sets(p, n, w, s)
        pred_new = n ** (s - 1) / (math.factorial(s) * p ** w)
        pred_r51 = n ** (s - 1) / (math.factorial(s) * p ** (s - 2))
        dn = norb / pred_new if pred_new else float("inf")
        dr = norb / pred_r51 if pred_r51 else float("inf")
        verdict = ("R58 within 2x" if 0.5 <= dn <= 2 else f"R58 off {dn:.2f}x")
        verdict += " | " + ("R51 within 2x" if 0.5 <= dr <= 2 else f"R51 off {dr:.3g}x")
        print(f"  {p:>6} {n:>5} | {nsets:>13} {norb:>7} | {pred_new:>20.4g} "
              f"{pred_r51:>24.4g} | {verdict}")
        if ex:
            print(f"         example orbit rep (exponents in mu_{n}): {ex[0]}  "
                  f"-> {[mu[e] for e in ex[0]]}")
        rows.append((p, n, nsets, norb, pred_new, pred_r51))
    print()
    print("  ratio measured/predicted:")
    print(f"  {'p':>6} {'n':>5} | {'R58':>10} {'R51':>12}")
    for (p, n, nsets, norb, pn, pr) in rows:
        print(f"  {p:>6} {n:>5} | {(norb/pn if pn else 0):>10.3f} "
              f"{(norb/pr if pr else 0):>12.4g}")


if __name__ == "__main__":
    main()
