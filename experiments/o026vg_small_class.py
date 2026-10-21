#!/usr/bin/env python3
"""
o026vg — the small-class lemma: a zero of an elementary symmetric function with a parity class of at most two points is tied or
symmetric; and the per-component two-term condition fails (round note §200; lemma and counterexample by lane T).

Runtime: about 20 s.

Setting.  T ⊂ mu_N, N = 2^k, split as T = T_e ⊔ zeta T_o with T_e, T_o ⊂ mu_{N/2}, s = |T_o|; e_j(T) = sum_i zeta^i e_i(T_o) e_{j-i}(T_e) =
A + zeta B (A: i even, B: i odd).  An odd rotation swaps the classes, so it suffices to treat s small.

Claims.
(1) [P] s = 0: T is fixed by x -> x^{1+N/2}.  s = 1, T_o = {y}: e_j(T_e) = e_{j-1}(T_e) = 0, so y is a free point (every y' gives a zero).
    s = 2, T_o = {y, y'}: B = zeta (y + y') e_{j-1}(T_e), so y' = -y (the odd class is antipodally closed: a nontrivial stabiliser) or
    e_{j-1}(T_e) = 0, and then A = e_j(T_e) + eta y y' e_{j-2}(T_e) = 0 makes {y u, y'/u} a zero for every u: the mirror pair of fixed product of
    round note §197.  Checked: every zero of every e_j at N = 16 with a parity class of at most two points, and every zero of e_7 on 14-subsets
    of mu_32 with |T_o| <= 2, lies on the predicted family (the whole family is checked, not only the conditions).
(2) [P] General binomial form: if one component has only the terms i = 0 and i = s and every other term of both components dies through its
    T_e factor, T lies on the (s - 1)-dimensional coset {T_e ⊔ zeta T_o' : prod T_o' = prod T_o}.
(3) [T] The per-component two-term version of the five-term condition fails: the isolated trivial-stabiliser orbits at N = 64 with
    descent pattern (3, 2) (round note §199) have a two-term component whose terms are not monomials; asserted on line 3 of the committed
    representatives.  The five-term condition survives only as a total count [C].

The prize is not proved.
"""
import itertools
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def esyms(A, N):
    r = np.zeros((len(A) + 1, N), dtype=np.int64)
    r[0, 0] = 1
    for a in A:
        r[1:] = r[1:] + np.roll(r[:-1], a, axis=1)
    return r[:, : N // 2] - r[:, N // 2:]


def is_zero(A, N, j):
    E = esyms(A, N)
    return j <= len(A) and not E[j].any()


def split(A):
    return [a for a in A if a % 2 == 0], [a for a in A if a % 2 == 1]


def check_family(A, N, j):
    """A a zero of e_j with |odd class| <= 2 (after rotating so that the small class is odd); verify the predicted family"""
    ev, od = split(A)
    if len(od) > 2:
        A = [(a + 1) % N for a in A]          # rotation by zeta swaps the classes; e_j scales by a root of unity
        ev, od = split(A)
    assert len(od) <= 2
    h = N // 2
    if len(od) == 0:
        return 's0'
    if len(od) == 1:
        for b in range(1, N, 2):
            if b in ev:
                continue
            assert is_zero(ev + [b], N, j), ('free point', A, b)
        return 's1'
    a1, a2 = od
    if (a2 - a1) % N == h:
        return 's2-antipodal'
    # mirror pair of fixed product: exponents (a1 + 2m, a2 - 2m) keep the product and stay odd
    for m in range(h):
        b1, b2 = (a1 + 2 * m) % N, (a2 - 2 * m) % N
        if b1 == b2 or b1 in ev or b2 in ev:
            continue
        assert is_zero(ev + [b1, b2], N, j), ('mirror pair', A, b1, b2)
    return 's2-mirror'


def main():
    from collections import Counter
    cnt = Counter()
    N = 16
    for t in range(1, N):
        for A in itertools.combinations(range(N), t):
            A = list(A)
            ev, od = split(A)
            if min(len(ev), len(od)) > 2:
                continue
            E = esyms(A, N)
            for j in range(1, t + 1):
                if not E[j].any():
                    cnt[check_family(A, N, j)] += 1
    print("(1) N=16, every e_j, every zero with a parity class of at most two points:", dict(cnt))
    cnt = Counter()
    N, t, j = 32, 14, 7
    evens, odds = list(range(0, N, 2)), list(range(1, N, 2))
    for s in (0, 1, 2):
        for od in itertools.combinations(odds, s):
            for ev in itertools.combinations(evens, t - s):
                A = list(ev) + list(od)
                if is_zero(A, N, j):
                    cnt[check_family(A, N, j)] += 1
    print("(1) N=32, e_7 on 14-sets with |T_o| <= 2:", dict(cnt))
    # (3) the counterexample: line 3 of the conductor-64 representatives
    F = os.path.join(HERE, '..', 'notes', 'o026_scripts', 'n64slices_20261021', 'n64_orbit_reps.txt')
    rows = [l for l in open(F) if l.strip() and not l.startswith('#')]
    line = next(l for l in rows if 'descent=3,2' in l and 'sub6=isolated' in l)
    A = list(map(int, line.split('T:')[1].split()))
    ev, od = split(A)
    To = [(a - 1) // 2 for a in od]
    Te = [a // 2 for a in ev]
    Eo, Ee = esyms(To, 32), esyms(Te, 32)
    jj = 15
    odd_terms = [i for i in range(1, jj + 1, 2) if i < len(Eo) and Eo[i].any() and jj - i < len(Ee) and Ee[jj - i].any()]
    assert len(odd_terms) == 2 and all(0 < i < len(To) for i in odd_terms), odd_terms
    print("(3) N=64 isolated orbit with a two-term odd component, terms i =", odd_terms, "(neither i = 0 nor i = s: not monomials)")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
