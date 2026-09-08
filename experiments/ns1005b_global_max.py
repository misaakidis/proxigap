#!/usr/bin/env python3
"""NS1005 section 2 -- G(h), the GLOBAL maximum valuation over every fold-injective set.

Harness only; nothing banked.

WHY THIS QUANTITY.  (Theta1)/(K1++) is "depth <= 2", i.e. a ceiling on

    G(h) := max over fold-injective T in Z/2h, over 0 < j < |T|, of v(e_j(T)).

The corpus tracks two different things instead:
  - s58's M(h) = v(e_{h/2-1}) on the RIGID family [0,h)\\{0,h/2} only: 2, 8, 24, 64, 154, ...
  - scattered extremal remarks: s53 reports max v = 2h-2 at n = 32 on MEDIUM folds
    (|V|, j) = (10, 5), i.e. 30 -- which EXCEEDS M(16) = 24, so the rigid family is not
    globally extremal at h = 16; and "margin 2h - v = 4" at n = 64 (sampled), i.e. 60,
    which M(32) = 64 exceeds.

So the rigid family and the global max cross somewhere, and G(h) itself is not tabulated.
G(h) is the sequence a ceiling argument must bound, and -- for the max-plus route -- the
sequence whose growth rate would be a maximum cycle mean.

WHAT THIS MEASURES.  G(h) exactly at h = 4, 8 (exhaustive over all 3^h fold-injective sets
and all layers), and a lower bound at h = 16, 32 from a large structured sample: all
one- and two-point defects with all sections up to a cap, the rigid family, plus uniform
random ternary vectors.  Reports G(h) against 2h, M(h), 5h/2-6 and the target 3h.

Fold-injective sets <-> ternary vectors eps in {0,+-1}^h (s38(a)): eps_v = 0 means v is
not in the fold, +-1 means v is in the fold with section bit 0/1, T = {v + h*[eps_v<0]}.

Runtime: a few minutes.  The prize is not proved.
"""

from itertools import combinations, product
from math import comb
import random


def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


def mul(a, b, h):
    r = [0] * (2 * h - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[i + j] += ai * bj
    out = r[:h]
    for i in range(h, 2 * h - 1):
        out[i - h] -= r[i]
    return out


_PAS = {}


def _pascal(h):
    """signed binomial table: P[i][k] = (-1)^k C(i,k); built once per conductor."""
    if h in _PAS:
        return _PAS[h]
    P = [[0] * h for _ in range(h)]
    for i in range(h):
        row, prev = P[i], P[i - 1] if i else None
        row[0] = 1
        for k in range(1, i + 1):
            row[k] = (prev[k] if k <= i - 1 else 0) - (prev[k - 1])
    _PAS[h] = P
    return P


def val(a, h):
    P = _pascal(h)
    c = [0] * h
    for i, ai in enumerate(a):
        if ai:
            Pi = P[i]
            for k in range(i + 1):
                c[k] += ai * Pi[k]
    best = None
    for k, ck in enumerate(c):
        if ck:
            t = h * v2(ck) + k
            best = t if best is None else min(best, t)
    return best


def _mono(s, h):
    m = [0] * h
    ss = s % (2 * h)
    sgn = 1
    if ss >= h:
        ss -= h
        sgn = -1
    m[ss] = sgn
    return m


def esym(exps, h):
    e = [[0] * h for _ in range(len(exps) + 1)]
    e[0][0] = 1
    for s in exps:
        mono = _mono(s, h)
        for j in range(len(exps), 0, -1):
            t = mul(e[j - 1], mono, h)
            e[j] = [e[j][i] + t[i] for i in range(h)]
    return e


def scan(T, h, best):
    """update best = (v, T, j) over all layers of T; also return the depth histogram delta."""
    r = len(T)
    if r < 2:
        return best, {}
    E = esym(T, h)
    hist = {}
    for j in range(1, r):
        v = val(E[j], h)
        if v is None:
            raise AssertionError(("(K1) FAILED", h, tuple(T), j))
        hist[v // h] = hist.get(v // h, 0) + 1
        if best is None or v > best[0]:
            best = (v, tuple(T), j)
    return best, hist


def M_rigid(h):
    """s58's M(h) on the rigid family, computed directly."""
    T = [s for s in range(h) if s not in (0, h // 2)]
    E = esym(T, h)
    return val(E[h // 2 - 1], h)


def exhaustive(h):
    best = None
    hist = {}
    for eps in product((0, 1, -1), repeat=h):
        T = [v + (h if e < 0 else 0) for v, e in enumerate(eps) if e != 0]
        best, dh = scan(T, h, best)
        for k, c in dh.items():
            hist[k] = hist.get(k, 0) + c
    return best, hist


def sampled(h, n_rand, sec_cap):
    best = None
    hist = {}
    seen = 0

    def go(T):
        nonlocal best, hist, seen
        best2, dh = scan(T, h, best)
        best = best2
        for k, c in dh.items():
            hist[k] = hist.get(k, 0) + c
        seen += 1

    # the rigid family and every one- and two-point defect, with small sections
    folds = [[s for s in range(h)]]
    for w in (1, 2):
        for W in combinations(range(h), w):
            folds.append([s for s in range(h) if s not in W])
    for V in folds:
        r = len(V)
        go(V)
        for k in range(1, sec_cap + 1):
            for S in combinations(range(r), k):
                go([V[i] + (h if i in S else 0) for i in range(r)])
    # uniform random ternary vectors
    for _ in range(n_rand):
        eps = [random.choice((0, 1, -1)) for _ in range(h)]
        T = [v + (h if e < 0 else 0) for v, e in enumerate(eps) if e != 0]
        if len(T) >= 2:
            go(T)
    return best, hist, seen


def main():
    random.seed(3)
    print("G(h) = max over every fold-injective T and every layer j of v(e_j(T))")
    print()
    rows = []

    for h in (4, 8):
        best, hist = exhaustive(h)
        rows.append((h, best, hist, "exhaustive (3^%d sets)" % h))

    for h, nr, cap in ((16, 25000, 2), (32, 4000, 1)):
        best, hist, seen = sampled(h, nr, cap)
        rows.append((h, best, hist, "sampled (%d sets)" % seen))

    print("  h   G(h)   G/h    2h   M(h)  5h/2-6   3h   depth hist        how")
    for h, best, hist, how in rows:
        G = best[0]
        Mh = M_rigid(h)
        print("%3d %6d  %5.2f %5d %6d %7d %5d   %-18s %s"
              % (h, G, G / h, 2 * h, Mh, 5 * h // 2 - 6, 3 * h,
                 str(dict(sorted(hist.items()))), how))
    print()
    for h, best, hist, how in rows:
        G, T, j = best
        Mh = M_rigid(h)
        tag = "= M(h), the rigid family" if G == Mh else (
            "> M(h) = %d  -- the rigid family is NOT the global max here" % Mh if G > Mh
            else "< M(h) = %d  -- sample did not reach the rigid family's value" % Mh)
        print("  h=%3d: G = %d at j=%d, |T|=%d, T=%s%s"
              % (h, G, j, len(T), str(T[:8]) + ("..." if len(T) > 8 else ""), ""))
        print("         %s" % tag)
    print()
    print("Reading: (Theta1) is the statement G(h) < 3h for every h. The table is the")
    print("evidence for it, and G(h) -- not M(h) -- is the sequence a ceiling must bound.")
    print("The prize is not proved. Nothing banked.")


if __name__ == "__main__":
    main()
