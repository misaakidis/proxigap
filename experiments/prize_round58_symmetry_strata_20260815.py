#!/usr/bin/env python3
"""
ROUND 58 §5 -- the decisive test the symmetry-extended rule asks for.

Fowler & Guest's rule separates self-stress into the part FORCED BY SYMMETRY (visible in the
character equation) and the part that is ACCIDENTAL (invisible to it).  Transposed here:

    a band-vanishing configuration with s <= 2w is self-stressed over R.  Is its self-stress
    symmetry-forced -- i.e. does the configuration have a nontrivial rotation group -- or is it
    accidental?

The rule cannot forbid accidental self-stress, so it cannot settle the prize.  What it CAN do is
sort the known solutions.  This script measures the point group of every solution it can reach:

  §5a  every solution at s = 6, w = 3 (found exhaustively in §4b)
  §5b  the two published counterexamples: R50's witness in mu_256 < F_257^x and R51's index-3
       witness in mu_{2^18} < F_786433^x
  §5c  a census at s = 6, w = 4 (the trinomial case, exhaustive over X^6 + aX + b)

Prediction under the rule: a solution whose self-stress is symmetry-forced is a PULLBACK (R-P) and
therefore not a genuine sporadic; a solution with trivial point group is genuinely accidental.
"""
import itertools
import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from prize_round58_first_moment_test_20260815 import (  # noqa: E402
    count_sets, mu_subgroup, primitive_root,
)


def point_group(S_exponents, n):
    """The rotation group {t : S + t = S mod n}.  Returns (order m, generator step)."""
    Sset = set(e % n for e in S_exponents)
    stab = [t for t in range(n) if set((e + t) % n for e in Sset) == Sset]
    m = len(stab)
    g = min(t for t in stab if t) if m > 1 else 0
    return m, g


def exponents_of(vals, p, n):
    mu, z = mu_subgroup(p, n)
    idx = {v: k for k, v in enumerate(mu)}
    return sorted(idx[v % p] for v in vals)


def band_check(vals, p, w):
    return [sum(pow(v, r, p) for v in vals) % p for r in range(1, w + 1)]


# ---------------------------------------------------------------------------------------------

def sec5a(cells):
    print("=" * 100)
    print("§5a  point groups of every solution at s = 6, w = 3  (s = 2w: self-stressed over R)")
    print("=" * 100)
    print(f"  {'p':>6} {'n':>5} | {'sets':>6} {'orbits':>7} | point-group orders (order: count of sets)")
    grand = {}
    for (p, n) in cells:
        nsets, norb, ex, mu = count_sets(p, n, 3, 6, verbose=False)
        # recount, keeping the sets
        sets = _all_sets(p, n)
        hist = {}
        for S in sets:
            m, g = point_group(S, n)
            hist[m] = hist.get(m, 0) + 1
            grand[m] = grand.get(m, 0) + 1
        h = "  ".join(f"C_{m}: {c}" for m, c in sorted(hist.items()))
        print(f"  {p:>6} {n:>5} | {len(sets):>6} {norb:>7} | {h or '(none)'}")
    print(f"\n  ALL CELLS POOLED: " + "  ".join(f"C_{m}: {c}" for m, c in sorted(grand.items())))
    tot = sum(grand.values())
    triv = grand.get(1, 0)
    print(f"  trivial point group (genuinely accidental self-stress): {triv}/{tot}")
    return grand


_CACHE = {}


def _all_sets(p, n):
    if (p, n) in _CACHE:
        return _CACHE[(p, n)]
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
    order = np.argsort(key, kind="stable")
    ks = key[order]
    lo = np.searchsorted(ks, neg, "left")
    hi = np.searchsorted(ks, neg, "right")
    out = set()
    for i in np.nonzero(hi > lo)[0]:
        t = tuple(int(v) for v in tri[i])
        for j in order[lo[i]:hi[i]]:
            u = tuple(int(v) for v in tri[j])
            if set(t) & set(u):
                continue
            out.add(tuple(sorted(t + u)))
    _CACHE[(p, n)] = sorted(out)
    return _CACHE[(p, n)]


def sec5b():
    print()
    print("=" * 100)
    print("§5b  the two published counterexamples -- are they symmetry-forced or accidental?")
    print("=" * 100)
    wits = [
        ("R50", 257, 256, 4, [17, 58, 115, 164, 172, 245]),
        ("R51", 786433, 1 << 18, 4,
         [1, 110329, 185967, 263059, 341957, 671553]),
    ]
    for src, p, n, w, vals in wits:
        pr = band_check(vals, p, w)
        exps = exponents_of(vals, p, n)
        m, g = point_group(exps, n)
        ssR = max(2 * w - len(vals) + 1, 0)
        print(f"  {src}:  p={p}  n={n}  w={w}  s={len(vals)}")
        print(f"        p_1..p_w mod p = {pr}   (all zero: {all(v == 0 for v in pr)})")
        print(f"        exponents in mu_n = {exps}")
        print(f"        POINT GROUP = C_{m}" + (f" (generator: shift by {g})" if m > 1 else ""))
        print(f"        ss over R = {ssR}   ->  "
              f"{'SYMMETRY-FORCED' if m > 1 else 'ACCIDENTAL (invisible to the character equation)'}")
        print()


def sec5c(cells):
    print("=" * 100)
    print("§5c  census at s = 6, w = 4 (trinomial X^6 + aX + b), point groups")
    print("=" * 100)
    print(f"  {'p':>7} {'n':>6} | {'sets':>5} | point groups")
    for (p, n) in cells:
        mu, z = mu_subgroup(p, n)
        muset = {v: k for k, v in enumerate(mu)}
        sets = []
        for a in range(p):
            for b in range(p):
                roots = [v for v in mu if (pow(v, 6, p) + a * v + b) % p == 0]
                if len(roots) == 6:
                    sets.append(tuple(sorted(muset[v] for v in roots)))
        sets = sorted(set(sets))
        hist = {}
        for S in sets:
            m, _ = point_group(S, n)
            hist[m] = hist.get(m, 0) + 1
        h = "  ".join(f"C_{m}: {c}" for m, c in sorted(hist.items()))
        print(f"  {p:>7} {n:>6} | {len(sets):>5} | {h or '(none)'}")
        for S in sets[:2]:
            print(f"          e.g. exponents {list(S)} -> {[mu[e] for e in S]}")


if __name__ == "__main__":
    cells = [(97, 32), (193, 64), (257, 128), (769, 256), (257, 256)]
    if "--quick" in sys.argv:
        cells = cells[:3]
    sec5a(cells)
    sec5b()
    if "--trinomial" in sys.argv:
        sec5c([(97, 32), (193, 64), (257, 256)])
