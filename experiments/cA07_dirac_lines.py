#!/usr/bin/env python3
"""cA07 -- the Dirac form of a line (section CA13 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 15 s.

A monomial line (x^{k+c1}, x^{k+c2}), 0 <= c1 < c2 < t + a, at margin a (t = N/2 - a, rate 1/2) has the 2 x a window matrix
R(T) with rows r1_s = e_{t-c1+s}, r2_s = e_{t-c2+s} (s < a); T is bad iff rank R(T) <= 1, i.e. iff the first-order (Dirac)
equation psi^T R(T) = 0 has a solution psi != 0.  Over O = Z_2[zeta_N] a solution can be taken primitive, so reducing mod
pi = 1 - zeta: eps(psi)^T B = 0, B = (C(t, t-c1+s); C(t, t-c2+s)) mod 2, the same for every T.

Claims asserted:

 (1) [P] Level 0: if the two rows of B differ, the line has no bad set.  Level 1: every 2 x 2 minor of columns s < s'
     (not only consecutive ones) is a gap window G = e_A e_B - e_{A+g} e_{B-g}; for t even and A + B odd,
     kappa^[g] = [y^{A+g} z^B](z^g + y^g)(y+z)(1+y)^{t-1}(1+z)^{t-1} = 1 leaves only antipodal bad sets; for t odd, a minor
     with odd augmentation or kappa^[g] = 1 leaves none.  [T] At N = 16, margins 2..6 (28 lines each): every decision agrees
     with the exact bad sets over Z[zeta_16], and every line whose exact bad sets are antipodal or empty is decided
     (CA8(b), consecutive minors only, leaves 0, 4, 6, 6, 10 such lines undecided).
 (2) [P] Closed form.  With d = c2 - c1, P = 2^ceil(log2 a), P' = least power of 2 > a:  d != 0 mod P -> no bad set;
     a = P and d = a mod 2a -> only antipodal bad sets;  P' | d -> open.  Checked equal to the criterion of (1) on every line
     for N = 16, ..., 512 and a = 2, ..., 8; the rows of B coincide iff P | d on all these lines.
 (3) [T] Extent: the open lines number M(M - P')/(2P') (M = N/2); at N = 256 for a = 2..8: 1984, 1984, 960, 960, 960, 960, 448
     of 8128 (CA8(b): 1984, 3008, 2496, 2496, 3520, 4800, 3520).
 (4) [X] of CA12(b): at M = 16, delta = 0, alpha = g^7 + g^9 gives dim ker((sigma_3 - 1) + delta + alpha Fr) = 8 > 2 log2 M - 1 = 7,
     and the e_3 fold with singles {7, 9} and doubles {0, 2, 4, 8, 10, 12} realises it (dim ker l_F = 8 on A); the kernel on
     V_S1, the one entering the count CA9(e), is at most 3 over all folds at N = 16.

The prize is not proved.
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA03_margins import decided as decided_consecutive, zmul  # noqa: E402
from cA04_window_newton import rankF2, ebars, mulA  # noqa: E402
from cA02_char2_descent import rot  # noqa: E402
from cA06_e3_operator import operator_columns, C_columns  # noqa: E402

b2 = lambda n, k: 1 if 0 <= k <= n and (k & ~n) == 0 else 0


def decided_dirac(t, a, c1, c2):
    anti = False
    for s in range(a):
        for s2 in range(s + 1, a):
            A, B, g = t - c2 + s, t - c1 + s2, s2 - s
            K = (b2(t, A) & b2(t, B)) ^ (b2(t, A + g) & b2(t, B - g))
            kap = 0
            for py, pz in ((0, g), (g, 0)):
                for qy, qz in ((1, 0), (0, 1)):
                    kap ^= b2(t - 1, A + g - py - qy) & b2(t - 1, B - pz - qz)
            if t % 2:
                if K or kap:
                    return "none"
            else:
                if K:
                    return "none"
                if (A + B) % 2 and kap:
                    anti = True
    return "antipodal" if anti else None


def closed_form(a, d):
    P = 1
    while P < a:
        P *= 2
    if d % P:
        return "none"
    if a == P and (d // a) % 2:
        return "antipodal"
    return None


def check_exact_n16():
    N, h = 16, 8
    for a in (2, 3, 4, 5, 6):
        t = h - a
        sets = list(itertools.combinations(range(N), t))
        E = []
        for T in sets:
            P = [[1] + [0] * (h - 1)] + [[0] * h for _ in range(t)]
            for n, e in enumerate(T):
                x = [0] * h
                x[e % h] = 1 if e < h else -1
                for k in range(n + 1, 0, -1):
                    P[k] = [u + v for u, v in zip(P[k], zmul(x, P[k - 1], h))]
            E.append(P)
        z = [0] * h
        lam = lambda P, k: [(-1) ** k * c for c in P[k]] if 0 <= k <= t else z
        undecided_dirac = undecided_consec = 0
        for c1 in range(t + a):
            for c2 in range(c1 + 1, t + a):
                p, dl = t - c1, c2 - c1
                bad = nonanti = 0
                for T, P in zip(sets, E):
                    r1 = [lam(P, i) for i in range(p, p + a)]
                    r2 = [lam(P, i - dl) for i in range(p, p + a)]
                    if all(not any(u - v for u, v in zip(zmul(r1[i], r2[k], h), zmul(r1[k], r2[i], h)))
                           for i in range(a) for k in range(i + 1, a)):
                        bad += 1
                        S = set(T)
                        nonanti += not all(((e + h) % N) in S for e in S)
                dd = decided_dirac(t, a, c1, c2)
                if dd == "none":
                    assert bad == 0, (a, c1, c2)
                if dd == "antipodal":
                    assert nonanti == 0, (a, c1, c2)
                if nonanti == 0:
                    undecided_dirac += dd is None
                    undecided_consec += decided_consecutive(t, a, c1, c2) is None
        assert undecided_dirac == 0
        print("(1) N = 16, margin %d: Dirac decisions agree with exact bad sets; lines with no non-antipodal bad set left "
              "undecided: Dirac 0, consecutive minors %d" % (a, undecided_consec))


def check_closed_form():
    n = 0
    for N in (16, 32, 64, 128, 256, 512):
        M = N // 2
        for a in range(2, 9):
            if a >= M:
                continue
            t = M - a
            P = 1
            while P < a:
                P *= 2
            for c1 in range(t + a):
                for c2 in range(c1 + 1, t + a):
                    r1 = [b2(t, t - c1 + s) for s in range(a)]
                    r2 = [b2(t, t - c2 + s) for s in range(a)]
                    assert (r1 == r2) == ((c2 - c1) % P == 0)
                    assert closed_form(a, c2 - c1) == decided_dirac(t, a, c1, c2), (N, a, c1, c2)
                    n += 1
    print("(2) closed form = Dirac criterion and rows equal <=> P | d, on all %d lines, N = 16..512, a = 2..8" % n)


def check_extent():
    M = 128
    want = {2: 1984, 3: 1984, 4: 960, 5: 960, 6: 960, 7: 960, 8: 448}
    for a, w in want.items():
        t = M - a
        Pp = 1
        while Pp <= a:
            Pp *= 2
        opened = sum(1 for c1 in range(t + a) for c2 in range(c1 + 1, t + a) if decided_dirac(t, a, c1, c2) is None)
        assert opened == w == M * (M - Pp) // (2 * Pp), (a, opened)
    print("(3) N = 256: open lines by margin 2..8 = %s of 8128, = M(M - P')/(2P')" % ", ".join(str(want[a]) for a in want))


def check_retraction():
    M = 16
    assert M - rankF2(operator_columns(M, 0, (1 << 7) | (1 << 9))) == 8
    fold = [0] * M
    for r in (7, 9):
        fold[r] = 1
    for r in (0, 2, 4, 8, 10, 12):
        fold[r] = 2
    E = ebars(fold, M, M - 2)
    assert M - rankF2(C_columns(E, M, M - 2)) == 8
    M, t = 8, 6
    worst = 0
    for f in itertools.product(range(3), repeat=M):
        if sum(f) != t:
            continue
        E = ebars(list(f), M, t)
        cols = C_columns(E, M, t)
        vs = [cols[r] for r in range(M) if f[r] == 1]
        worst = max(worst, len(vs) - rankF2(vs))
    assert worst == 3
    print("(4) [X] CA12(b): kernel 8 > 7 at M = 16 (delta = 0, alpha = g^7 + g^9; realised by a fold); "
          "max kernel on V_S1 over all folds at N = 16 is 3")


if __name__ == "__main__":
    check_exact_n16()
    check_closed_form()
    check_extent()
    check_retraction()
    print("cA07: all claims hold.")
