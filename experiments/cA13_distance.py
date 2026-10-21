#!/usr/bin/env python3
r"""cA13 -- the distance theorem: nearby bad sets share a free core, every bad set is a unique rigid core plus free points, and the
exact count (section CA19 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 10 s.  The N = 32 test is a scratch run (about 10 min
of CPU: enum32 of notes/o026_scripts/cA_green_20261021 for the margin-2 hits, then core32.c; source and log in
notes/o026_scripts/cA_distance_20261021/).

Monomial line (c1, c2), rate 1/2, Z_a = bad sets at margin a (|T| = M - a, M = N/2), window rows e_{p+s}, e_{p-d+s} (s < a), p = |T| - c1.
x in T is free if T \ x in Z_{a+1}; T is rigid if it has no free point; s(T) = number of singles (x in T with -x not in T).

Claims asserted:

 (1) [P] Window factorization.  For disjoint C, A with |C| + |A| = M - a, the window of C u A is W(C) B(A), where W(C) is the (a + |A|)-column window
     of C for the same line and B(A) is the banded Toeplitz matrix of e_0(A), ..., e_|A|(A).  Checked in Z[zeta_N] on random sets, N = 32, 64.
 (2) [P] Distance theorem (proof in CA19(b)).  T in Z_a, T' in Z_a' with a' >= a and |T' \ T| <= a - 1 imply T & T' in Z_{a + |T \ T'|}, on lines with
     c1 >= a - 1 - |T' \ T|, or a - 1 - |T' \ T| <= c2 <= M - a + |T' \ T|.  Checked exhaustively at N = 16 (all margins, all pairs), and at N = 32 for
     a = a' (log: 0 violations).
 (3) [P] Unique core.  On lines with c1 >= a - 1 or a - 1 <= c2 <= M - a, every T in Z_a has R = T \ {free points} in Z_{a + #free}, R is rigid, and
     T -> (R, T \ R) is a bijection onto {(R, F) : R rigid in Z_{a+k}, |F| = k, F & R empty}; hence
         |Z_a| = sum_k C(N - M + a + k, k) |Rigid_{a+k}|.
     Checked: N = 16 every line and margin; N = 32 every line, margins 2..8 (log), where the derived Z_3..Z_7 also equal the census of CA15.
 (4) [P] Lifts of rigid sets.  For even a', an antipodal T = lift(Q) is rigid at (N, a') iff Q is rigid at (N/2, a'/2) for the half-line.  Checked:
     N = 32, a' = 4, 8 against N = 16, 8, every line; N = 16, a' = 4 against N = 8.
 (5) [P] Singles.  (i) If d is even and T in Z_a has s(T) <= a, every single is free and T is a cylinder over its doubles; (ii) a rigid set has s = 0
     or s >= a + 2, and its odd-exponent and even-exponent singles number 0 or at least a each (the Galois flip x -> x^{1 + N/2}).  Checked: N = 16
     exhaustively; N = 32 log (2 293 088 sets with s <= a, all singles free; rigid sets with singles: s = 4 or 8 at margin 2, s = 5 at margin 3
     on the truncated lines (0,8), (7,15) only).
 (6) [T] Rigidity conjecture CA17(e) at N = 16, 32: on untruncated lines every rigid set at margin >= 3 is antipodal; rigid sets at odd margins >= 3
     occur only on truncated lines.

The prize is not proved.
"""
import itertools
import os
import random
import re
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA09_bloch import evecs, is_bad  # noqa: E402
from cA03_margins import zmul  # noqa: E402

LOG = os.path.join(HERE, "..", "notes", "o026_scripts", "cA_distance_20261021", "core32_log.txt")


def window(T, N, a, c1, c2):
    h = N // 2
    t = len(T)
    P = evecs(sorted(T), N, t)
    z = [0] * h
    lam = lambda k: P[k] if 0 <= k <= t else z
    p, d = t - c1, c2 - c1
    return [[lam(p + s) for s in range(a)], [lam(p - d + s) for s in range(a)]]


def check_factorization():
    rng = random.Random(5)
    n = 0
    for N in (32, 64):
        h = N // 2
        for _ in range(20):
            a = rng.randrange(2, 6)
            k = rng.randrange(1, 4)
            t = h - a
            pts = rng.sample(range(N), t)
            C, A = sorted(pts[k:]), sorted(pts[:k])
            c1 = rng.randrange(0, t + a - 1)
            c2 = rng.randrange(c1 + 1, t + a)
            W = window(pts, N, a, c1, c2)
            WC = window(C, N, a + k, c1, c2)
            EA = evecs(A, N, k)
            for r in range(2):
                for s in range(a):
                    v = [0] * h
                    for i in range(k + 1):
                        v = [x + y for x, y in zip(v, zmul(EA[i], WC[r][s + k - i], h))]
                    assert v == W[r][s]
                    n += 1
    print("(1) window of C u A = W(C) B(A): %d entries checked at N = 32, 64" % n)


def zero_sets(N):
    h = N // 2
    Z = {}
    for a in range(2, h):
        t = h - a
        sets = list(itertools.combinations(range(N), t))
        EV = [evecs(T, N, t) for T in sets]
        for c1 in range(h - 1):
            for c2 in range(c1 + 1, h):
                Z[(a, c1, c2)] = {frozenset(T) for T, P in zip(sets, EV) if is_bad(P, N, t, a, c1, c2)}
    return Z


def free_points(T, Z, a, c1, c2):
    up = Z.get((a + 1, c1, c2), set())
    return {x for x in T if (T - {x}) in up}


def singles(T, N):
    return {x for x in T if (x + N // 2) % N not in T}


def analyse(N, Z):
    h = N // 2
    rigid = {}
    for (a, c1, c2), Za in Z.items():
        rigid[(a, c1, c2)] = {T for T in Za if not free_points(T, Z, a, c1, c2)}
    nd = nc = nf = ns = 0
    for (a, c1, c2), Za in Z.items():
        if a < 2 or not Za:
            continue
        L = list(Za)
        # (2) distance theorem, all a' >= a
        for ap in range(a, h):
            Zp = Z[(ap, c1, c2)]
            for T in L:
                for Tp in Zp:
                    b = len(Tp - T)
                    if 1 <= b <= a - 1 and Tp != T:
                        if c1 >= a - 1 - b or (a - 1 - b <= c2 <= h - a + b):
                            assert (T & Tp) in Z.get((a + len(T - Tp), c1, c2), set()), (N, a, ap, c1, c2, sorted(T), sorted(Tp))
                            nd += 1
        # (3) unique core and the count
        if c1 >= a - 1 or (a - 1 <= c2 <= h - a):
            for T in L:
                F = free_points(T, Z, a, c1, c2)
                R = T - F
                assert R in rigid.get((a + len(F), c1, c2), set()), (N, a, c1, c2, sorted(T))
                nc += 1
            pred = sum(comb(N - h + a + k, k) * len(rigid.get((a + k, c1, c2), ())) for k in range(h))
            assert pred == len(Za), (N, a, c1, c2, pred, len(Za))
            nf += 1
        # (5) singles
        for T in L:
            S = singles(T, N)
            F = free_points(T, Z, a, c1, c2)
            if (c2 - c1) % 2 == 0 and len(S) <= a:
                assert S <= F, (N, a, c1, c2, sorted(T))
            if not F and S and (c2 - c1) % 2 == 0 and (c1 >= a - 1 or (a - 1 <= c2 <= h - a)):
                assert len(S) >= a + 2
                so = sum(1 for x in S if x % 2)
                assert so == 0 or so >= a, (N, a, c1, c2, sorted(T))
                assert len(S) - so == 0 or len(S) - so >= a
            ns += 1
    return rigid, nd, nc, nf, ns


def lift_rigid_check(N, rigid, rigid_half):
    """(4): rigid antipodal sets at (N, a') = lifts of rigid sets at (N/2, a'/2) of the half-line (floor(c1/2), floor(c1/2) + d/2)"""
    h = N // 2
    n = 0
    for (a, c1, c2), R in rigid.items():
        if a % 2 or a < 2 or (c2 - c1) % 2:
            continue
        anti = {T for T in R if not singles(T, N)}
        H = rigid_half.get((a // 2, c1 // 2, c1 // 2 + (c2 - c1) // 2), set())
        lifts = {frozenset(list(Q) + [q + h for q in Q]) for Q in H}    # Q = exponents of mu_{N/2}; x^2 = zeta_{N/2}^q iff x = zeta_N^q or zeta_N^{q+h}
        assert anti == lifts, (N, a, c1, c2, len(anti), len(lifts))
        n += 1
    return n


def check_n16():
    Z16 = zero_sets(16)
    rigid16, nd, nc, nf, ns = analyse(16, Z16)
    Z8 = zero_sets(8)
    rigid8, *_ = analyse(8, Z8)
    n4 = lift_rigid_check(16, {k: v for k, v in rigid16.items() if k[0] >= 4}, rigid8)
    print("(2)(3)(5) N = 16: distance theorem on %d pairs, unique core on %d sets, count formula on %d (line, margin) pairs, singles on %d sets"
          % (nd, nc, nf, ns))
    print("(4) N = 16: rigid antipodal sets at even margins >= 4 = lifts of the rigid sets at N = 8 (%d lines)" % n4)
    for (a, c1, c2), R in rigid16.items():
        if a >= 3 and c1 >= a - 1 and c2 <= 8 - a:
            assert all(not singles(T, 16) for T in R) and (a % 2 == 0 or not R)
    print("(6) N = 16: rigid sets at margins >= 3 on untruncated lines are antipodal (none at odd margins)")
    return rigid16


def check_n32_log(rigid16):
    txt = open(LOG).read()
    assert "TOTAL distance violations 0 (on lines meeting the condition 0), core violations 0" in txt
    blocks = re.split(r"\n(?=line )", txt)
    nlines = nform = 0
    rig = {}
    for b in blocks:
        m = re.match(r"line \((\d+),(\d+)\) d=(\d+):", b)
        if not m:
            continue
        c1, c2 = int(m.group(1)), int(m.group(2))
        nlines += 1
        for a, z, r, f in re.findall(r"a=(\d+) \|Z\|=(\d+) rigid=(\d+)\s+formula sum_k C\(N-t\+k,k\) rigid_\{a\+k\} = (\d+)", b):
            assert int(z) == int(f)
            nform += 1
        for a, few, bad, ra, rs, mins, gal, hist in re.findall(
                r"singles a=(\d+): sets with s<=a (\d+) \(with a non-free single (\d+)\); rigid antipodal (\d+), rigid with singles (\d+) "
                r"\(min s (-?\d+)\), Galois violations (\d+); rigid s-hist:(.*)", b):
            a = int(a)
            assert int(bad) == 0 and int(gal) == 0
            rig[(a, c1, c2)] = (int(ra), int(rs))
            if int(rs):
                assert int(mins) >= a + 2
                if a >= 3:
                    assert (c1, c2) in ((0, 8), (7, 15)) and a == 3 and hist.strip() == "5:512"
        assert "violations 0" in b and "core violations 0" in b
    assert nlines == 56
    for (a, c1, c2), (ra, rs) in rig.items():
        if a in (4, 8):
            half = rigid16.get((a // 2, c1 // 2, c1 // 2 + (c2 - c1) // 2), set())
            assert ra == len(half), (a, c1, c2, ra, len(half))
    print("(3) N = 32 (log): count formula on all %d (line, margin) pairs of the 56 lines; 0 distance and 0 core violations" % nform)
    print("(4) N = 32 (log): rigid antipodal sets at margins 4 and 8 = rigid sets of the half-line at N = 16, every line")
    print("(5)(6) N = 32 (log): every single of a set with s <= a is free; rigid sets with singles: s >= a + 2, and at margins >= 3 only on the"
          " truncated lines (0,8), (7,15) (512 each, s = 5)")


if __name__ == "__main__":
    check_factorization()
    r16 = check_n16()
    check_n32_log(r16)
    print("cA13: all claims hold.")
