#!/usr/bin/env python3
"""Audit for section 32 of notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.

Classical devices adapted to e_j(T) = [z^j] prod_{t in T} (1 + zeta^t z),
zeta of order N = 2d, T pair-free.

Claims asserted:

  1. Geometric series (exact, in Z[zeta]).  With H2 the set of classes
     2v mod N, v a class modulo d not met by T, and h_k the complete
     homogeneous symmetric functions,
         e_j(T) = sum_b h_(j-2b)(T) h_b(H2)        for 0 <= j < N.
     For a complete section this reads h_j(S) = e_j(S).  Checked for every
     pair-free T at N = 8 and N = 16.

  2. Two-block coincidence criterion (floating point, margin 1e-9; the
     statement is proved in the note).  Split a dilate of T into two cyclic
     blocks of sizes n1, n2, each inside an arc shorter than a half circle,
     and enclose them in closed discs D1, D2.  If D1 misses -r D2 for every
     root -r of J(rho) = sum_a C(n1,a) C(n2,j-a) rho^a, then e_j(T) != 0.
     (If j > n2, J has the root 0 and D1 must miss 0; if j > n1, D2 must
     miss 0.)  By complement duality the index n-j may be used instead.
     (a) J has only real, non-positive roots (checked for n1+n2 <= 12).
     (b) Soundness: over every subset of Z/16 of size <= 6 and every j, the
         criterion never certifies an instance with e_j = 0 (716 zeros).
     (c) Coverage at N = 16: of the 1,344 pair-free sets lying in no open
         half circle under any odd dilation (7,616 instances (T,j)), it
         certifies 3,584 instances, and every j for all 64 sets of size 5
         and for no set of size 6, 7 or 8.

Runtime: about four minutes.  Requires numpy.
"""
import itertools
import math
from math import comb

import numpy as np

# ---------- exact arithmetic in Z[zeta], zeta^d = -1 ----------


def mono(N, e):
    d = N // 2
    v = [0] * d
    e %= N
    if e >= d:
        v[e - d] = -1
    else:
        v[e] = 1
    return v


def mul(x, y):
    d = len(x)
    z = [0] * d
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                if b:
                    k = i + j
                    if k >= d:
                        z[k - d] -= a * b
                    else:
                        z[k] += a * b
    return z


def add(x, y):
    return [a + b for a, b in zip(x, y)]


def esym(N, exps, top):
    d = N // 2
    e = [mono(N, 0)] + [[0] * d for _ in range(top)]
    for t in exps:
        m = mono(N, t)
        for j in range(top, 0, -1):
            e[j] = add(e[j], mul(e[j - 1], m))
    return e


def hsym(N, exps, top):
    d = N // 2
    h = [mono(N, 0)] + [[0] * d for _ in range(top)]
    for t in exps:
        m = mono(N, t)
        for j in range(1, top + 1):
            h[j] = add(h[j], mul(h[j - 1], m))
    return h


def pair_free_sets(N):
    d = N // 2
    for V in itertools.product((0, 1, 2), repeat=d):
        yield [v + (d if s == 2 else 0) for v, s in enumerate(V) if s]


def check_geometric_series(N):
    d = N // 2
    count = 0
    for T in pair_free_sets(N):
        occupied = {t % d for t in T}
        H2 = [2 * v for v in range(d) if v not in occupied]
        top = N - 1
        e = esym(N, T, top)
        hT = hsym(N, T, top)
        hH = hsym(N, H2, top // 2)
        for j in range(N):
            acc = [0] * d
            for b in range(j // 2 + 1):
                acc = add(acc, mul(hT[j - 2 * b], hH[b]))
            assert acc == e[j], (N, T, j)
            count += 1
    return count


# ---------- the two-block criterion ----------

SHIFTS = [0.0, 0.02, 0.05, 0.1, 0.2, 0.4, 0.8, 1.6, 4.0]


def in_semicircle(N, T):
    for a in range(1, N, 2):
        pts = sorted((a * t) % N for t in T)
        n = len(pts)
        if n == 1:
            return True
        if max((pts[(i + 1) % n] - pts[i]) % N for i in range(n)) * 2 > N:
            return True
    return False


def discs(lo, hi):
    """Closed discs through the end points of the arc [lo, hi] (shorter than
    a half circle) that contain the arc: centre s e^(i mid), s >= cos(half)."""
    h, m = (hi - lo) / 2, (hi + lo) / 2
    out = []
    for ds in SHIFTS:
        s = math.cos(h) + ds
        out.append((s * np.exp(1j * m),
                    math.sqrt(max(s * s - 2 * s * math.cos(h) + 1, 0.0))))
    return out


def j_roots(n1, n2, j):
    co = [comb(n1, a) * comb(n2, j - a) for a in range(j + 1)]
    while co and co[-1] == 0:
        co.pop()
    lo = 0
    while lo < len(co) and co[lo] == 0:
        lo += 1
    co = co[lo:]
    if len(co) <= 1:
        return np.array([])
    return np.roots(co[::-1])


def certified(N, T, j):
    n = len(T)
    for a in range(1, N, 2):
        pts = sorted({(a * t) % N for t in T})
        if len(pts) < n:
            continue
        ang = [2 * math.pi * p / N for p in pts]
        for i in range(n):
            for k in range(1, n):
                b1 = [ang[(i + q) % n] for q in range(k)]
                b2 = [ang[(i + k + q) % n] for q in range(n - k)]
                l1, h1 = b1[0], b1[-1] + (2 * math.pi if b1[-1] < b1[0] else 0)
                l2, h2 = b2[0], b2[-1] + (2 * math.pi if b2[-1] < b2[0] else 0)
                if h1 - l1 >= math.pi - 1e-9 or h2 - l2 >= math.pi - 1e-9:
                    continue
                rs = [-z.real for z in j_roots(k, n - k, j)]
                for c1, r1 in discs(l1, h1):
                    if j > n - k and abs(c1) <= r1 + 1e-9:
                        continue        # root rho = 0: needs 0 outside D1
                    for c2, r2 in discs(l2, h2):
                        if j > k and abs(c2) <= r2 + 1e-9:
                            continue    # root at infinity: 0 outside D2
                        if all(abs(c1 + r * c2) > r1 + r * r2 + 1e-9
                               for r in rs):
                            return True
    return False


def certified_dual(N, T, j):
    """e_(n-j)(T) = e_n(T) conj(e_j(T)) on the unit circle, so either index
    certifies both."""
    return certified(N, T, j) or certified(N, T, len(T) - j)


def main():
    for N in (8, 16):
        c = check_geometric_series(N)
        print(f"N={N}: e_j(T) = sum_b h_(j-2b)(T) h_b(H2) on {c} "
              f"(pair-free T, j) instances, exact")

    worst = 0.0
    for n1 in range(1, 12):
        for n2 in range(1, 12 - n1 + 1):
            for j in range(1, n1 + n2):
                for z in j_roots(n1, n2, j):
                    worst = max(worst, abs(z.imag))
                    assert z.real < 1e-9
    assert worst < 1e-6
    print(f"J(rho) real-rooted with non-positive roots for n1+n2 <= 12 "
          f"(largest imaginary part {worst:.1e})")

    N = 16
    zeros = wrong = 0
    for s in range(2, 7):
        for T in itertools.combinations(range(N), s):
            e = esym(N, T, s)
            for j in range(1, s):
                if not any(e[j]):
                    zeros += 1
                    wrong += certified_dual(N, list(T), j)
    assert zeros == 716 and wrong == 0, (zeros, wrong)
    print(f"soundness: {zeros} zeros among subsets of Z/16 of size <= 6, "
          f"none certified")

    sets = inst = cov = 0
    by_size = {}
    for T in pair_free_sets(N):
        if len(T) < 3 or in_semicircle(N, T):
            continue
        sets += 1
        ok = True
        for j in range(1, len(T)):
            inst += 1
            c = certified_dual(N, T, j)
            cov += c
            ok &= c
        b = by_size.setdefault(len(T), [0, 0])
        b[0] += 1
        b[1] += ok
    assert (sets, inst, cov) == (1344, 7616, 3584), (sets, inst, cov)
    assert by_size == {5: [64, 64], 6: [512, 0], 7: [576, 0], 8: [192, 0]}
    print(f"coverage at N=16: {sets} pair-free sets in no open half circle, "
          f"{cov} of {inst} instances certified; all 64 five-point sets "
          f"at every j, no larger set at every j")
    print("PASS")


if __name__ == "__main__":
    main()
