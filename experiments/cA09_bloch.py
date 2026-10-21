#!/usr/bin/env python3
"""cA09 -- Bloch-Floquet structure of the periodic lines (section CA15 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).
Runtime about 4 s.  Exact census at N = 32 is a scratch run (helper notes/o026_scripts/cA_mod4_20261021/bloch32.c, logs alongside).

Monomial line (x^{k+c1}, x^{k+c2}) at margin a, rate 1/2 (t = N/2 - a), d = c2 - c1; bad = all 2x2 minors of the 2 x a window
matrix vanish (CA8 convention).  For a power of two L with a < L < N/2 put
    F_L = { U u T' : U a union of mu_L-cosets, |T'| = L - a },  |F_L| = C(2M/L, M/L - 1) C(M + L, L - a)  (M = N/2).

Claims asserted:

 (1) [P] Floquet form (the identity [y^k](1 + gamma y^d) E_T = e_k + gamma e_{k-d}; no check needed): T is bad iff for some gamma
     (or gamma = infinity) the polynomial (1 + gamma y^d) E_T(y) has the a coefficients at y^p, ..., y^{p+a-1} equal to zero (p = t - c1).
 (2) [P] Family inclusion: if L | d then every set of F_L is bad (E_T = Q(y^L) E_{T'}, deg E_{T'} < L, and the a - 1 inactive
     residues keep all active window columns in one Bloch block).  Checked exactly in Z[zeta_N] on random members, N = 32, 64.
 (3) [T] Exact census at N = 16, margins 3..6: every bad set is antipodal or lies in some F_L with L | d (192 bad sets at margin 3,
     all in F_4; 16 at margin 4, all antipodal; none at margins 5, 6).
 (4) [T] Exact census at N = 32 (scratch logs): margins 4..7, every bad set is antipodal or in F_8 (margin 7: 768; 6: 8 832 with 384
     antipodal; 5: 64 768; 4: 341 568 with 3 648 antipodal); margin 3: the 16 lines with d = 4 mod 8 have exactly F_4 (1 120 each);
     on the 8 lines with d = 8 the bad sets are exactly F_4 u F_8 (170 656) on the four lines c1 = 2..5, and F_4 u F_8 plus 1 920 or
     2 432 further sets on the truncated lines (0,8), (1,9), (6,14), (7,15), whose conditions contain single windows (line (0,8) is
     bad iff e_6 = e_7 = 0, because its first row is (e_t, 0, 0)).
 (5) [T] Margin 2 is different: at N = 16 the line (0, 4) has 96 non-antipodal bad sets outside every F_L.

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
from cA03_margins import zmul  # noqa: E402

LOGDIR = os.path.join(HERE, "..", "notes", "o026_scripts", "cA_mod4_20261021")


def evecs(T, N, t):
    h = N // 2
    P = [[1] + [0] * (h - 1)] + [[0] * h for _ in range(t)]
    for n, e in enumerate(T):
        x = [0] * h
        x[e % h] = 1 if e < h else -1
        for k in range(n + 1, 0, -1):
            P[k] = [u + v for u, v in zip(P[k], zmul(x, P[k - 1], h))]
    return P


def is_bad(P, N, t, a, c1, c2):
    h = N // 2
    z = [0] * h
    lam = lambda k: P[k] if 0 <= k <= t else z
    p, dl = t - c1, c2 - c1
    r1 = [lam(i) for i in range(p, p + a)]
    r2 = [lam(i - dl) for i in range(p, p + a)]
    return all(not any(u - v for u, v in zip(zmul(r1[i], r2[k], h), zmul(r1[k], r2[i], h)))
               for i in range(a) for k in range(i + 1, a))


def in_family(S, N, t, a, d):
    L = 1
    while L <= a:
        L *= 2
    while L < N // 2:
        if d % L == 0:
            step = N // L
            rest = t - L * sum(1 for c in range(step) if all((c + step * k) in S for k in range(L)))
            if rest == L - a and rest < t:
                return True
        L *= 2
    return False


def check_floquet():
    # gamma from the first column with a nonzero second-row entry; compare with the rank test
    N, h, a = 16, 8, 3
    t = h - a
    rng = random.Random(1)
    n = 0
    for _ in range(300):
        T = rng.sample(range(N), t)
        P = evecs(T, N, t)
        for c1 in range(t + a):
            for c2 in range(c1 + 1, t + a):
                bad = is_bad(P, N, t, a, c1, c2)
                p, d = t - c1, c2 - c1
                z = [0] * h
                lam = lambda k: P[k] if 0 <= k <= t else z
                # (1 + gamma y^d) E with gap at [p, p+a):  e_k + gamma e_{k-d} = 0 for all k in window, projectively
                cols = [(lam(k), lam(k - d)) for k in range(p, p + a)]
                ok = all(not any(u - v for u, v in zip(zmul(c[0], c2_[1], h), zmul(c2_[0], c[1], h)))
                         for i, c in enumerate(cols) for c2_ in cols[i + 1:])
                assert ok == bad
                n += 1
    print("(1) Floquet gap form = rank test on %d (set, line) pairs at N = 16, margin 3" % n)


def check_inclusion():
    rng = random.Random(3)
    n = 0
    for N in (32, 64):
        M = N // 2
        for a in (2, 3, 4, 5, 6, 7):
            t = M - a
            L = 1
            while L <= a:
                L *= 2
            while L < M:
                step = N // L
                for _ in range(4):
                    cos = rng.sample(range(step), M // L - 1)
                    U = [c + step * k for c in cos for k in range(L)]
                    rest = [x for x in range(N) if x not in U]
                    T = U + rng.sample(rest, L - a)
                    P = evecs(sorted(T), N, t)
                    for c1 in range(t + a):
                        for c2 in range(c1 + 1, t + a):
                            if (c2 - c1) % L == 0:
                                assert is_bad(P, N, t, a, c1, c2), (N, a, L, c1, c2)
                                n += 1
                L *= 2
    print("(2) every sampled member of F_L is bad on every line with L | d: %d checks at N = 32, 64" % n)


def check_census_n16():
    N, h = 16, 8
    for a, want in ((3, (192, 0)), (4, (16, 16)), (5, (0, 0)), (6, (0, 0))):
        t = h - a
        sets = list(itertools.combinations(range(N), t))
        EV = [evecs(T, N, t) for T in sets]
        tot = anti = 0
        for c1 in range(t + a):
            for c2 in range(c1 + 1, t + a):
                for T, P in zip(sets, EV):
                    if is_bad(P, N, t, a, c1, c2):
                        S = set(T)
                        isanti = all(((e + h) % N) in S for e in S)
                        assert isanti or in_family(S, N, t, a, c2 - c1), (a, c1, c2, T)
                        tot += 1
                        anti += isanti
        assert (tot, anti) == want, (a, tot, anti)
        print("(3) N = 16, margin %d: %d bad sets (%d antipodal), all antipodal or in some F_L" % (a, tot, anti))
    # margin 2 exception
    a, t = 2, 6
    sets = list(itertools.combinations(range(N), t))
    out = 0
    for T in sets:
        P = evecs(T, N, t)
        if is_bad(P, N, t, a, 0, 4):
            S = set(T)
            if not all(((e + h) % N) in S for e in S) and not in_family(S, N, t, a, 4):
                out += 1
    assert out == 96
    print("(5) N = 16, margin 2, line (0, 4): %d non-antipodal bad sets outside every F_L" % out)


def check_census_n32_logs():
    want = {7: (768, 0), 6: (8832, 384), 5: (64768, 0), 4: (341568, 3648)}
    for a, (tb, ta) in want.items():
        txt = open(os.path.join(LOGDIR, "bloch32_a%d.txt" % a)).read()
        m = re.search(r"SUMMARY a=%d L=8 lines with bad sets \d+ of 120; total bad (\d+) antipodal (\d+) family (\d+) other (\d+)" % a, txt)
        assert m and int(m.group(1)) == tb and int(m.group(2)) == ta and int(m.group(4)) == 0, a
    M, a = 16, 3
    assert comb(8, 3) * comb(20, 1) == 1120 and comb(4, 1) * comb(24, 5) == 170016
    txt = open(os.path.join(LOGDIR, "bloch32_a3.txt")).read()
    for line in re.findall(r"a=3 line \((\d+),(\d+)\) d=(\d+): bad (\d+) antipodal \d+ family (\d+) other (\d+)", txt):
        c1, c2, d, bad, fam, oth = map(int, line)
        if d % 8:
            assert bad == fam == 1120 and oth == 0
    txt = open(os.path.join(LOGDIR, "bloch32b_a3.txt")).read()
    got = {(int(c1), int(c2)): (int(b), int(f), int(o)) for c1, c2, b, f, o in
           re.findall(r"a=3 line \((\d+),(\d+)\) d=8: bad (\d+) antipodal \d+ family (\d+) other (\d+)", txt)}
    assert len(got) == 8
    for (c1, c2), (b, f, o) in got.items():
        assert f == 170656
        assert o == ({0: 2432, 7: 2432, 1: 1920, 6: 1920}.get(c1, 0)) and b == f + o
    print("(4) N = 32 logs: margins 4..7 all bad sets antipodal or in F_8; margin 3: exactly F_4 (d = 4 mod 8) and F_4 u F_8 (d = 8)"
          " except on the four truncated lines")


if __name__ == "__main__":
    check_inclusion()
    check_census_n16()
    check_census_n32_logs()
    print("cA09: all claims hold.")
