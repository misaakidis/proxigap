#!/usr/bin/env python3
"""Two trigonometric theorems on the crystal, and the char-0 gap law.

The crystal is mu_n subset S^1 with n = 2^v; the fold x -> x^2 is the DOUBLING
MAP of the circle restricted to n-torsion.

Theorem T1 (dyadic telescoping).  For theta = 2 pi j / n,
    prod_{k=0}^{v-1} 2 cos(2^k theta) = sin(n theta) / sin(theta) = 0
whenever j is not 0 mod n and j != n/2, and the UNIQUE vanishing factor sits at
    k* = v - v_2(j) - 2 .
So "how many folds until the frequency reaches the quarter turn" is exactly
v - v_2(j) - 2: the trigonometric avatar of Theorem N' (the closed 2-adic
coordinate) and of Lemma D (folding doubles v_2).

Theorem T2 (the moment law).  For delta = 1_A - 1_B with A,B 3-multisets and
M_r = p_r(A) - p_r(B) the moment differences,
    alpha(zeta^j) = sum_r (i j theta)^r M_r / r! .
Newton: M_1 = M_2 = M_3 = 0 forces A = B (k=3 rigidity, the "one free
coefficient").  So for A != B a CLUSTERED configuration has, at best,
M_1 = M_2 = 0 and M_3 != 0 -- which is exactly an INTEGER collision -- and then
    H := |alpha(zeta)|^2 + |alpha(zeta^2)|^2
       = (65/36) (2 pi)^6 M_3^2 n^{-6} + O(n^{-7}) .
That predicts min H asymptotic to C n^{-6}, C = (65/36)(2pi)^6 M_3(min)^2,
explaining the measured law in physics_transfers_with_the_hamiltonian.md 8.3
(whose fitted local exponent drifts 2.7 -> 6.0 as the asymptotic sets in).

Usage:
  python3 experiments/char0_gap_law.py t1
  python3 experiments/char0_gap_law.py t2
  python3 experiments/char0_gap_law.py gap
  python3 experiments/char0_gap_law.py m3
"""
from __future__ import annotations

import math
import sys
from itertools import combinations_with_replacement

import numpy as np


# ---------------------------------------------------------------- Theorem T1

def v2(m: int) -> int:
    k = 0
    while m % 2 == 0:
        m //= 2
        k += 1
    return k


def check_T1(vs=(3, 4, 5, 6, 7)) -> None:
    print("T1: dyadic telescoping on the crystal")
    print(f"{'n':>5} {'j':>5} {'v2(j)':>6} {'k*=v-v2-2':>10} {'zero at k*?':>12} {'prod':>10}")
    for v in vs:
        n = 1 << v
        bad = 0
        shown = 0
        for j in range(1, n):
            th = 2 * math.pi * j / n
            factors = [2 * math.cos((1 << k) * th) for k in range(v)]
            prod = math.prod(factors)
            # identity sin(n th)/sin(th) = 0 unless sin(th)=0
            s = v2(j)
            if s <= v - 2:
                kstar = v - s - 2
                ok = abs(factors[kstar]) < 1e-9 and abs(prod) < 1e-9
                # uniqueness of the vanishing factor
                nzero = sum(1 for f in factors if abs(f) < 1e-9)
                ok = ok and nzero == 1
                if not ok:
                    bad += 1
                if shown < 3 and v == 5:
                    print(
                        f"{n:5d} {j:5d} {s:6d} {kstar:10d} {str(ok):>12} {prod:10.2e}"
                    )
                    shown += 1
            else:  # j = n/2
                if abs(prod) < 1e-9:
                    bad += 1
        print(f"  n={n}: failures={bad}")
        assert bad == 0
    print("  -> the vanishing index is exactly v - v_2(j) - 2, unique. T1 holds.\n")


# ---------------------------------------------------------------- Theorem T2

def moments(A: tuple[int, ...], B: tuple[int, ...]) -> tuple[int, int, int]:
    m1 = sum(A) - sum(B)
    m2 = sum(a * a for a in A) - sum(b * b for b in B)
    m3 = sum(a**3 for a in A) - sum(b**3 for b in B)
    return m1, m2, m3


def H_of(A, B, n: int) -> float:
    z = 2j * np.pi / n
    tot = 0.0
    for j in (1, 2):
        s = sum(np.exp(z * j * a) for a in A) - sum(np.exp(z * j * b) for b in B)
        tot += abs(s) ** 2
    return float(tot)


def check_T2() -> None:
    """The explicit integer collision {1,1,4} vs {0,3,3}, transplanted."""
    A, B = (1, 1, 4), (0, 3, 3)
    m1, m2, m3 = moments(A, B)
    print("T2: the moment law")
    print(f"  integer collision A={A} B={B}: M1={m1} M2={m2} M3={m3}")
    assert (m1, m2) == (0, 0) and m3 != 0
    C = (65 / 36) * (2 * math.pi) ** 6 * m3**2
    print(f"  predicted H ~ C/n^6 with C = (65/36)(2pi)^6 M3^2 = {C:.4e}")
    print(f"{'n':>6} {'H(family)':>12} {'C/n^6':>12} {'ratio':>8}")
    for v in range(3, 12):
        n = 1 << v
        h = H_of(A, B, n)
        pred = C / n**6
        print(f"{n:6d} {h:12.5e} {pred:12.5e} {h/pred:8.4f}")
    print("  -> ratio -> 1: the family realises H ~ C n^-6 exactly.\n")


# ---------------------------------------------------------------- the gap

def exact_min_gap(n: int) -> dict:
    """min over A != B of H, as a closest-pair problem in R^4."""
    from scipy.spatial import cKDTree

    idx = list(combinations_with_replacement(range(n), 3))
    k = np.arange(n)
    e1 = np.exp(2j * np.pi * k / n)
    e2 = np.exp(2j * np.pi * 2 * k / n)
    arr = np.array(idx, dtype=np.int64)
    s1 = e1[arr[:, 0]] + e1[arr[:, 1]] + e1[arr[:, 2]]
    s2 = e2[arr[:, 0]] + e2[arr[:, 1]] + e2[arr[:, 2]]
    pts = np.column_stack([s1.real, s1.imag, s2.real, s2.imag])

    tree = cKDTree(pts)
    d, nb = tree.query(pts, k=2)
    dist = d[:, 1]
    i = int(np.argmin(dist))
    j = int(nb[i, 1])
    return dict(n=n, minH=float(dist[i] ** 2), A=idx[i], B=idx[j], count=len(idx))


def cluster_reps(A, B, n: int):
    """Rotate so the 6 points are clustered; return integer representatives."""
    best = None
    for t in range(n):
        ra = [((a - t + n // 2) % n) - n // 2 for a in A]
        rb = [((b - t + n // 2) % n) - n // 2 for b in B]
        span = max(ra + rb) - min(ra + rb)
        if best is None or span < best[0]:
            best = (span, tuple(sorted(ra)), tuple(sorted(rb)))
    return best[1], best[2], best[0]


def run_gap(vs=(3, 4, 5, 6, 7, 8)) -> None:
    print("the char-0 gap, exact (closest pair in R^4):")
    print(
        f"{'n':>6} {'#multisets':>11} {'min H':>12} {'H*n^6':>12} "
        f"{'M1':>4} {'M2':>4} {'M3':>5} {'span':>5}"
    )
    for v in vs:
        n = 1 << v
        r = exact_min_gap(n)
        ra, rb, span = cluster_reps(r["A"], r["B"], n)
        m1, m2, m3 = moments(ra, rb)
        print(
            f"{n:6d} {r['count']:11d} {r['minH']:12.5e} {r['minH']*n**6:12.5e} "
            f"{m1:4d} {m2:4d} {m3:5d} {span:5d}"
        )
        assert r["minH"] > 0, "a char-0 collision would contradict Proposition D"
    C = (65 / 36) * (2 * math.pi) ** 6 * 144
    print(f"  predicted H*n^6 -> C = {C:.5e} for |M3| = 12")
    print("  (minH > 0 at every n independently re-verifies Proposition D)\n")


# ---------------------------------------------------------------- minimal M3

def min_abs_M3(R: int = 14) -> None:
    """Smallest |M_3| over integer collisions (M_1 = M_2 = 0, A != B)."""
    print(f"minimal |M3| over integer collisions in [0,{R}]:")
    best: list[tuple[int, tuple, tuple]] = []
    ms = list(combinations_with_replacement(range(R + 1), 3))
    table: dict[tuple[int, int], list[tuple]] = {}
    for A in ms:
        key = (sum(A), sum(a * a for a in A))
        table.setdefault(key, []).append(A)
    for key, group in table.items():
        if len(group) < 2:
            continue
        for A, B in combinations_with_replacement(group, 2):
            if A >= B:
                continue
            m1, m2, m3 = moments(A, B)
            assert (m1, m2) == (0, 0)
            if m3 != 0:
                best.append((abs(m3), A, B))
    best.sort()
    for b in best[:8]:
        print(f"  |M3|={b[0]:4d}  A={b[1]}  B={b[2]}")
    if best:
        print(f"  -> minimal |M3| = {best[0][0]}")
    # rigidity: M1=M2=M3=0 forces A=B
    viol = [(A, B) for _, g in table.items() for A, B in
            combinations_with_replacement(g, 2)
            if A < B and moments(A, B)[2] == 0]
    print(f"  Newton rigidity check: pairs with M1=M2=M3=0 and A!=B: {len(viol)}")
    assert not viol
    print()


def main() -> None:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "t1"):
        check_T1()
    if which in ("all", "t2"):
        check_T2()
    if which in ("all", "m3"):
        min_abs_M3()
    if which in ("all", "gap"):
        run_gap()


if __name__ == "__main__":
    main()
