#!/usr/bin/env python3
"""cA11 -- the Johnson-graph structure of bad sets: links, cylinders, lifts (section CA17 of
notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 45 s.

Monomial line (c1, c2) at margin a, rate 1/2 (t = N/2 - a); Z(N, a) = its bad sets (all 2x2 minors of the 2 x a window vanish).
Cyl(Z) = {T0 u {x} : T0 in Z, x not in T0}.  Rigid(N, a) = Z(N, a) minus Cyl(Z(N, a+1)).

Claims asserted:

 (1) [P] Link lemma.  For a >= 2 and a (t-1)-set T0 (N - t + 1 >= 3): adding x to T0 turns the window into the pencil R0 + x R1, whose
     2x2 minors are quadratics in x.  Hence either every completion T0 u {x} is bad -- exactly when T0 is bad for the same line at
     margin a + 1 (Kronecker: an identically rank-one pencil of 2 x a matrices with shared columns has its whole (a+1)-column window
     of rank <= 1) -- or at most two completions are.  So Z(N, a) = Cyl(Z(N, a+1)) u Rigid(N, a), disjointly, and in Rigid every
     (t-1)-subset has at most two bad completions.  Checked on every line at N = 16, margins 2..5.
 (2) [P] Lift lemma.  For a even and T antipodal, T = {x : x^2 in Q}, the odd e_k(T) vanish and e_{2m}(T) = (-1)^m e_m(Q), so T is
     bad for (c1, c2) at (N, a) iff Q is bad for (floor(c1/2), floor(c1/2) + d/2) at (N/2, a/2).  Checked: the antipodal bad sets
     of every line at N = 32, margin 4, are exactly the lifts of the bad sets of its half-line at N = 16, margin 2.
 (3) [T] N = 16: Rigid(16, a) = antipodal sets for a = 3, 4, 5 (0, 16, 0 sets); at margin 2 the rigid sets are 576 antipodal and 192
     others (the sporadic core).
 (4) [X] of CA15(d).  T = {1,3,5,12,14,15,16,17,18,19,21,26,30,31} is a D_{2,9} zero at N = 32, not antipodal, with no three
     mu_4-cosets and no mu_8-coset; its lift (28 points of mu_64) is bad for the untruncated open line (10, 26) at margin 4, so by (1)
     every lift + {x} is bad at margin 3 -- not antipodal and in no coset family F_L.  Checked exactly in Z[zeta_64].

The prize is not proved.
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA09_bloch import evecs, is_bad, in_family  # noqa: E402

N16, H16 = 16, 8


def bad_sets(N, a, c1, c2, cache={}):
    key = (N, a, c1, c2)
    if key not in cache:
        t = N // 2 - a
        cache[key] = {frozenset(T) for T in itertools.combinations(range(N), t) if is_bad(evecs(T, N, t), N, t, a, c1, c2)}
    return cache[key]


def antipodal(S, N):
    return all(((e + N // 2) % N) in S for e in S)


def check_link_n16():
    rigid_kinds = {}
    for a in (2, 3, 4, 5):
        t = H16 - a
        for c1 in range(t + a):
            for c2 in range(c1 + 1, t + a):
                Za = bad_sets(N16, a, c1, c2)
                Zup = bad_sets(N16, a + 1, c1, c2) if c2 < t + a and a + 1 < H16 else set()
                cyl = {T0 | {x} for T0 in Zup for x in range(N16) if x not in T0}
                assert cyl <= Za
                for T in Za - cyl:
                    for x in T:
                        T0 = T - {x}
                        assert sum(1 for y in range(N16) if y not in T0 and (T0 | {y}) in Za) <= 2
                    k = "antipodal" if antipodal(T, N16) else "other"
                    rigid_kinds[(a, k)] = rigid_kinds.get((a, k), 0) + 1
    assert rigid_kinds.get((2, "antipodal")) == 576 and rigid_kinds.get((2, "other")) == 192
    assert rigid_kinds.get((4, "antipodal")) == 16
    assert not any(rigid_kinds.get((a, "other")) for a in (3, 4, 5)) and not rigid_kinds.get((3, "antipodal"))
    print("(1)(3) N = 16: Z = Cyl(Z one margin up) u Rigid on every line, margins 2..5; rigid sets: margin 2: 576 antipodal + 192 other;"
          " margins 3..5: antipodal only (0, 16, 0)")


def check_lift():
    N, h, a = 32, 16, 4
    t = h - a
    lines = [(c1, c2) for c1 in range(t + a) for c2 in range(c1 + 1, t + a) if (c2 - c1) % 2 == 0]
    direct = {l: set() for l in lines}
    for Q in itertools.combinations(range(h), t // 2):
        T = sorted(list(Q) + [q + h for q in Q])
        P = evecs(T, N, t)
        for l in lines:
            if is_bad(P, N, t, a, *l):
                direct[l].add(frozenset(Q))
    for c1, c2 in lines:
        half = bad_sets(N16, 2, c1 // 2, c1 // 2 + (c2 - c1) // 2)
        assert direct[(c1, c2)] == half, (c1, c2, len(direct[(c1, c2)]), len(half))
    print("(2) N = 32, margin 4: on all %d lines with d even, antipodal bad sets = lifts of the half-line's bad sets at N = 16, margin 2"
          % len(lines))


def check_counterexample():
    T = [1, 3, 5, 12, 14, 15, 16, 17, 18, 19, 21, 26, 30, 31]
    N, h, t = 32, 16, 14
    S = set(T)
    assert is_bad(evecs(T, N, t), N, t, 2, 5, 13) and not antipodal(S, N)
    assert sum(1 for c in range(8) if all((c + 8 * k) in S for k in range(4))) < 3
    assert not any(all((c + 4 * k) in S for k in range(8)) for c in range(4))
    T2 = sorted(T + [e + 32 for e in T])
    assert is_bad(evecs(T2, 64, 28), 64, 28, 4, 10, 26)
    x = next(y for y in range(64) if y not in T2)
    T3 = sorted(T2 + [x])
    assert is_bad(evecs(T3, 64, 29), 64, 29, 3, 10, 26)
    S3 = set(T3)
    assert not antipodal(S3, 64) and not in_family(S3, 64, 29, 3, 16)
    print("(4) [X] CA15(d): lift of a sporadic D_{2,9} zero + one point is a non-family, non-antipodal bad set of the untruncated "
          "line (10,26) at N = 64, margin 3")


if __name__ == "__main__":
    check_link_n16()
    check_lift()
    check_counterexample()
    print("cA11: all claims hold.")
