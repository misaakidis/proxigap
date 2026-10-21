#!/usr/bin/env python3
r"""cA18 -- exceptional cores are quadratic phenomena (the analogue of Stark's theorem on Siegel zeros) (section CA24 of
notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 10 s.

Monomial line (c1, c2), rate 1/2, margin a, untruncated (c1 >= a - 1, c2 <= M - a).  S_odd, S_even = the singles of odd / even exponent.
sigma = (zeta -> zeta^{1+N/2}) generates Gal(Q(zeta_N)/Q(zeta_{N/2})); it negates the odd-exponent points and fixes the even ones.

Claims asserted:

 (1) [P] Stark analogue.  If T is bad with s < 2a singles, the smaller of S_odd, S_even has fewer than a points and all of them are free (CA19(f));
     removing them leaves a bad set at a higher margin whose singles all have one exponent parity.  In particular a rigid set with s < 2a has
     S_odd or S_even empty.  Checked exhaustively at N = 16, margins 2..5, untruncated lines.
 (2) [P] Descent.  A set with no odd-exponent singles is fixed by sigma, so every e_k(T) lies in Q(zeta_{N/2}) (its odd power-basis
     coordinates vanish); with no even-exponent singles the same holds for zeta^{-k} e_k(T) after the rotation by zeta.  Checked on the descended
     sets of (1) and on every rigid set of the N = 64 slice search (margin 3, s = 5 < 6 = 2a; logs of CA20).

The prize is not proved.
"""
import itertools
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA09_bloch import evecs, is_bad  # noqa: E402

LOG64 = os.path.join(HERE, "..", "notes", "o026_scripts", "cA_rigid64_20261021")


def descends(T, N):
    """e_k(T) in Q(zeta_{N/2}) for all k: odd coordinates of every e_k vanish (basis zeta^0..zeta^{N/2-1})"""
    E = evecs(sorted(T), N, len(T))
    return all(not any(v[i] for i in range(1, N // 2, 2)) for v in E)


def check_n16():
    N, h = 16, 8
    n = nd = nrig = 0
    for a in (2, 3, 4, 5):
        t = h - a
        sets = list(itertools.combinations(range(N), t))
        EV = {T: evecs(T, N, t) for T in sets}
        for c1 in range(a - 1, t + a):
            for c2 in range(c1 + 1, h - a + 1):
                Z = {frozenset(T) for T in sets if is_bad(EV[T], N, t, a, c1, c2)}
                if not Z:
                    continue
                Zup = {frozenset(T) for T in itertools.combinations(range(N), t - 1) if is_bad(evecs(T, N, t - 1), N, t - 1, a + 1, c1, c2)}
                for T in Z:
                    S = [x for x in T if (x + h) % N not in T]
                    if len(S) >= 2 * a:
                        continue
                    So = [x for x in S if x % 2]
                    Se = [x for x in S if x % 2 == 0]
                    A = So if len(So) <= len(Se) else Se
                    assert len(A) < a
                    F = {x for x in T if (T - {x}) in Zup}
                    assert set(A) <= F, (a, c1, c2, sorted(T))
                    if not F:
                        nrig += 1
                        assert not A
                    R = sorted(T - set(A))
                    if A:
                        assert is_bad(evecs(R, N, len(R)), N, len(R), a + len(A), c1, c2)
                    # descent of R (or of its rotation by zeta)
                    Sr = [x for x in R if (x + h) % N not in R]
                    if all(x % 2 == 0 for x in Sr):
                        assert descends(R, N)
                    else:
                        assert all(x % 2 for x in Sr) and descends([(x + 1) % N for x in R], N)
                    nd += 1
                    n += 1
    print("(1)(2) N = 16, margins 2..5, untruncated lines: %d bad sets with s < 2a; the minority parity class is free and the rest descends to"
          " Q(zeta_8) (up to rotation); %d of them rigid, all with one parity class empty" % (n, nrig))


def check_n64_log():
    N, h = 64, 32
    sets = set()
    for i in range(4):
        for l in open(os.path.join(LOG64, "r64_%d.txt" % i)):
            if not l.startswith("RIGID"):
                continue
            r = l.split()
            k = r.index("Dclasses")
            S = list(map(int, r[6:k]))
            D = list(map(int, r[k + 1:]))
            sets.add(tuple(sorted(S + D + [c + h for c in D])))
    for T in sets:
        S = [x for x in T if (x + h) % N not in T]
        assert len(S) == 5 and all(x % 2 == 0 for x in S)
        assert descends(T, N)
    print("(2) N = 64 slice (margin 3, s = 5 < 2a): all %d distinct rigid sets descend to Q(zeta_32)" % len(sets))


if __name__ == "__main__":
    check_n16()
    check_n64_log()
    print("cA18: all claims hold.")
