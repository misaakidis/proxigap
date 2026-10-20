#!/usr/bin/env python3
"""
o026va — the censuses of zero sets and of minimal error supports of monomial lines at conductor 32 (round note §191; engines by lanes X
and T, scratch runs of 2026-10-20, committed with their outputs in notes/o026_scripts/census32_20261020/).

Runtime: about 10 s (parses the committed count tables and analysis log; checks one identity numerically).  The full runs:
zeros.c (lane X, orbit-reduced under the 512-element affine group x -> zeta^b x^u, 9 min) and minsup.c (lane T, minimal supports,
15 min + 9 min analysis); every zero re-verified exactly in Z[zeta_32].

Claims [T] unless marked.
(1) Exhaustive zero sets of all monomial lines x^{k+c1}, x^{k+c2} on mu_32 at agreement margin 2 and 3, all sizes t: orbit weights
    reproduce C(32, t); 0 exact mismatches; 0 zeros on sets evenly spread over every 2-adic scale (round note §188(d)); the
    Alexeev-Cahill-Mixon line criterion (§187(c)) holds on all margin-2 lines with 0 disagreements.  Zero (set, line) pairs: 357 632 274 at
    margin 2, 204 876 902 at margin 3; not of the form "coset core plus free points": 47 042 816 and 23 123 296.
(2) Minimal error supports at margin 2, t = 14 (lane T): 486 800 on 64 reversal classes of lines; 376 912 have a symmetry whose whole
    equivariant family is bad; 48 960 have a symmetry whose family is not entirely bad; 60 928 have trivial affine stabiliser, all of size 14,
    50 688 of them on the line (c1, c2) = (0, 8) (lane T's (1, 9)), which carries 151 492 minimal supports.
(3) [P] On that line the bad sets are exactly the 14-sets with e_7(T) = 0: the two Hankel rows give [[lambda_0, lambda_8], [0, lambda_7]] with
    lambda_0 != 0, and lambda_7 is a multiple of e_7(T^{-1}) = e_7(T)/e_14(T).  More generally every monomial line with c1 = 0 at margin 2
    is the vanishing of one elementary symmetric function.  Checked numerically on random and antipodally symmetric 14-sets.

The prize is not proved.
"""
import math
import os
import re
from collections import defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'notes', 'o026_scripts', 'census32_20261020')


def parse_x(N=32, nt=5):
    Z = defaultdict(lambda: [0, 0, 0, 0])
    T = defaultdict(lambda: [0, 0])
    mism = ev = 0
    for i in range(nt):
        for l in open(os.path.join(D, 'n32_counts_%d.txt' % i)):
            f = l.split()
            if not f:
                continue
            if f[0] == 'MISMATCH':
                mism += int(f[1])
                ev += int(f[3])
            elif f[0] == 'T':
                T[int(f[1])][0] += int(f[2])
                T[int(f[1])][1] += int(f[3])
            elif f[0] == 'Z':
                k = tuple(map(int, f[1:5]))
                for j in range(4):
                    Z[k][j] += int(f[5 + j])
    assert all(T[t][1] == math.comb(N, t) for t in range(1, N - 2))
    assert mism == 0 and ev == 0
    dis = 0
    for t in range(1, N - 2):
        for c1 in range(t + 2):
            for c2 in range(c1 + 1, t + 2):
                R = [r for r in range(t + 2) if r not in (c1, c2)]
                unb = False
                d = 2
                while d <= N:
                    cnt = [sum(1 for r in R if r % d == j) for j in range(d)]
                    lo, hi = len(R) // d, -(-len(R) // d)
                    if any(c not in (lo, hi) for c in cnt):
                        unb = True
                    d *= 2
                dis += (((2, t, c1, c2) in Z) != unb)
    assert dis == 0
    tot = {a: (sum(v[1] for k, v in Z.items() if k[0] == a), sum(v[3] for k, v in Z.items() if k[0] == a)) for a in (2, 3)}
    return tot


def parse_t():
    log = open(os.path.join(D, 'ms32_analysis.txt')).read()
    get = lambda pat: int(re.search(pat, log).group(1))
    out = {
        'minimal': get(r'minimal supports \(all rotations\) (\d+)'),
        'free': get(r'stabilised: free\s+(\d+)'),
        'not free': get(r'stabilised: NOT free\s+(\d+)'),
        'trivial': get(r'trivial stabiliser\s+(\d+)'),
    }
    m = re.search(r'\[1, 9\] (\d+) (\d+) (\d+)', log)
    out['line (0,8)'] = (int(m.group(1)), int(m.group(2)))
    return out


def e7_identity(trials=200, seed=191):
    N, k, t = 32, 16, 14
    z = np.exp(2j * np.pi / N)
    rng = np.random.default_rng(seed)

    def locator(T):
        c = np.array([1.0 + 0j])
        for x in T:
            c = np.convolve(c, np.array([1.0, -1 / x]))
        return c[::-1]

    def e(T, j):
        c = np.array([1.0 + 0j])
        for x in T:
            c = np.convolve(c, np.array([1.0, x]))
        return c[j]

    n = 0
    for i in range(trials):
        if i % 4 == 0:
            half = rng.choice(16, 7, replace=False)
            A = sorted(int(h) for h in half) + [int(h) + 16 for h in half]
        else:
            A = sorted(rng.choice(N, t, replace=False).tolist())
        T = [z ** a for a in A]
        lam = locator(T)
        M = np.array([[lam[0], lam[8]], [0, lam[7]]])          # rows r = 16, 17; columns s = e_16, e_24
        bad = abs(np.linalg.det(M)) < 1e-8
        assert bad == (abs(e(T, 7)) < 1e-8), A
        n += 1
    return n


def main():
    tot = parse_x()
    assert tot == {2: (357632274, 47042816), 3: (204876902, 23123296)}, tot
    print("(1) zero (set, line) pairs and those not coset core plus free points:", tot,
          "; orbit weights, exactness, evenly spread zeros and the Alexeev-Cahill-Mixon line criterion all check")
    tt = parse_t()
    assert tt == {'minimal': 486800, 'free': 376912, 'not free': 48960, 'trivial': 60928, 'line (0,8)': (151492, 50688)}, tt
    print("(2) minimal supports at (32, 2), t = 14:", tt)
    print("(3) line (0,8) at t = 14: bad iff e_7(T) = 0, checked on %d sets" % e7_identity())
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
