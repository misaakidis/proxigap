#!/usr/bin/env python3
"""
o026vp — the Graeffe (root-squaring) descent: the zeros of the degree-two windows e_2 and h_2 on subsets of mu_N are unions of
mu_4-cosets over at most 2^{O(sqrt(N) log N)} cores (round note §206).

Runtime: about 1 min.  numpy only; exact integer arithmetic in Z[zeta_N] = Z[x]/(x^{N/2} + 1).

Setting.  N = 2^m >= 8, T ⊂ mu_N.  T = P ⊔ R: P = the union of the antipodal pairs {x, -x} in T, R = the singles (antipodal-free).
Q = {x^2 : x in P} ⊂ mu_{N/2} (one square per pair).  F_T(y) = prod_{x in T} (1 + x y).

Claims.
(1) [P] Graeffe factorisation.  F_T(y) = F_Q(-y^2) F_R(y), so e_j(T) = sum_k (-1)^k e_k(Q) e_{j-2k}(R); likewise
    H_T(y) = H_Q(y^2) H_R(y) for the complete homogeneous functions.  In particular e_2(T) = e_2(R) - e_1(Q),
    h_2(T) = h_2(R) + e_1(Q), e_3(T) = e_3(R) - e_1(Q) e_1(R).
(2) [P] Structure for e_2 (and h_2).  If e_2(T) = 0 then R lies in one parity class (the odd part of e_2(R) is e_1(R_even) e_1(R_odd),
    and a sign-sum over a nonempty antipodal-free set is a nonzero power-basis vector); e_1(Q) = e_2(R) fixes Q up to antipodal pairs of
    mu_{N/2}, and an antipodal pair {q, -q} in Q is a mu_4-coset in T.  So T = C ⊔ ±sqrt(Q_0) ⊔ R, with C a union of mu_4-cosets and
    Q_0 the antipodal-free set with e_1(Q_0) = e_2(R) (resp. -h_2(R)); the core R is admissible iff e_2(R) is a {0, ±1} power-basis
    vector whose set Q_0 avoids R^2.  Conversely every admissible core with any mu_4-cosets in the free classes is a zero.  Checked:
    the counts by size rebuilt from the cores equal the exhaustive counts at N = 8, 16 (e_2 and h_2).
(3) [P] Core bound.  With X = e_1(R) (|R| = s, one parity class, rescaled to mu_M, M = N/2) and the power-basis norm
    ||x||^2 = E_iota |iota(x)|^2 (Parseval over the M/2 embeddings): X^2 = p_2(R) + 2 e_2(R), ||p_2(R)||^2 <= s, ||e_2(R)||^2 <= M/2, so
    s^2 = (E|X|^2)^2 <= E|X|^4 = ||X^2||^2 <= (sqrt(s) + sqrt(N))^2, i.e. s - sqrt(s) <= sqrt(N).  Hence at most
    1 + 2 sum_{s <= s_max} C(N/4, s) 2^s = 2^{O(sqrt(N) log N)} cores, and Z(e_2)_t <= #cores · max_R |F_R(t)| (F_R(t) the
    size-t mu_4-coset family over the core R): a weak form of Conjecture A, factor 2^{O(sqrt(N) log N)} in place of N^c.
    Admissible cores at N = 8, 16, 32: 17, 97, 1345 (largest 2, 3, 4), and 75 393 at N = 64 (largest 6; scratch run e2core_vec.py,
    254 s), all within the bound (s_max = 5, 6, 8, 11).
(4) [T] Degree three.  For j = 3 and R nonempty, e_1(Q) = e_3(R)/e_1(R) again fixes Q up to mu_4-cosets; the zeros with R empty are the
    antipodally closed sets.  Checked: counts rebuilt from the cores equal the exhaustive counts at N = 16.

The prize is not proved.
"""
import itertools
import math

import numpy as np


def mul(a, b, h):
    f = np.convolve(a, b)
    o = f[:h].copy()
    o[: len(f) - h] -= f[h:]
    return o


def elt(exps, N):
    h = N // 2
    v = np.zeros(h, dtype=np.int64)
    for e in exps:
        e %= N
        if e < h:
            v[e] += 1
        else:
            v[e - h] -= 1
    return v


def esym(exps, N, jmax):
    """e_0..e_jmax as vectors in Z[zeta_N]"""
    h = N // 2
    E = [np.zeros(h, dtype=np.int64) for _ in range(jmax + 1)]
    E[0][0] = 1
    for a in exps:
        x = elt([a], N)
        for j in range(jmax, 0, -1):
            E[j] = E[j] + mul(E[j - 1], x, h)
    return E


def hsym2(exps, N):
    h = N // 2
    p1, p2 = elt(exps, N), elt([2 * e for e in exps], N)
    s = mul(p1, p1, h) + p2
    return s // 2


def exhaustive(N, kind):
    by = {}
    for mask in range(1, 1 << N):
        S = [e for e in range(N) if mask >> e & 1]
        v = esym(S, N, 2)[2] if kind == "e2" else hsym2(S, N) if kind == "h2" else esym(S, N, 3)[3]
        if not v.any():
            by[len(S)] = by.get(len(S), 0) + 1
    return by


def set_of(v, N):
    """the antipodal-free set Q_0 ⊂ mu_N (exponents) with e_1(Q_0) = v, or None if v is not a {0, ±1} vector"""
    if np.abs(v).max(initial=0) > 1:
        return None
    h = N // 2
    return {int(i if v[i] > 0 else i + h) for i in np.nonzero(v)[0]}


def exact_div(a, b, h):
    """a / b in Z[x]/(x^h + 1) if exact, else None"""
    M = np.zeros((h, h))
    for j in range(h):
        col = np.zeros(h, dtype=np.int64)
        col[j] = 1
        M[:, j] = mul(b, col, h)
    q = np.rint(np.linalg.solve(M, a.astype(float))).astype(np.int64)
    return q if np.array_equal(mul(b, q, h), a) else None


def rebuild(N, kind):
    """zero counts by size from admissible cores R and free mu_4-cosets"""
    h = N // 2
    by = {}
    seen = set()
    for eps in (0, 1) if kind != "e3" else (None,):
        cls = [a for a in range(h) if eps is None or a % 2 == eps]
        for choice in itertools.product((0, 1, 2), repeat=len(cls)):
            R = [(a if c == 1 else a + h) for a, c in zip(cls, choice) if c]
            key = frozenset(R)
            if key in seen:
                continue
            seen.add(key)
            if kind == "e2":
                v = esym(R, N, 2)[2]
            elif kind == "h2":
                v = -hsym2(R, N)
            else:
                if not R:
                    continue
                E = esym(R, N, 3)
                v = exact_div(E[3], E[1], h)
                if v is None:
                    continue
            if v[1::2].any():                       # e_1(Q) lies in Z[zeta_{N/2}] (even positions)
                continue
            Q0 = set_of(v, N)
            if Q0 is None:
                continue
            sq = {(2 * a) % N for a in R}
            if Q0 & sq:
                continue
            used = Q0 | sq
            free = sum(1 for e in range(0, h, 2) if e not in used and (e + h) % N not in used)
            for k in range(free + 1):
                t = len(R) + 2 * len(Q0) + 4 * k
                by[t] = by.get(t, 0) + math.comb(free, k)
    if kind == "e3":                                 # R empty: every antipodally closed set
        for q in range(1, h + 1):
            by[2 * q] = by.get(2 * q, 0) + math.comb(h, q)
    by.pop(0, None)
    return by


def core_counts(N):
    """admissible e_2 cores by size (both parity classes, empty core once)"""
    h = N // 2
    by = {0: 1}
    for eps in (0, 1):
        cls = [a for a in range(h) if a % 2 == eps]
        for choice in itertools.product((0, 1, 2), repeat=len(cls)):
            R = [(a if c == 1 else a + h) for a, c in zip(cls, choice) if c]
            if not R:
                continue
            Q0 = set_of(esym(R, N, 2)[2], N)
            if Q0 is None or Q0 & {(2 * a) % N for a in R}:
                continue
            by[len(R)] = by.get(len(R), 0) + 1
    return by


def s_max(N):
    s = 0
    while (s + 1) - math.sqrt(s + 1) <= math.sqrt(N):
        s += 1
    return s


def main():
    for N in (8, 16):
        for kind in ("e2", "h2"):
            ex, rb = exhaustive(N, kind), rebuild(N, kind)
            assert ex == rb, (N, kind, ex, rb)
        print("(2) N = %d: zero counts of e_2 and h_2 rebuilt from cores and mu_4-cosets equal the exhaustive counts" % N)
    assert exhaustive(16, "e2") == {1: 16, 4: 52, 5: 48, 8: 70, 9: 80, 12: 20, 13: 16, 16: 1}
    totals = {}
    for N in (8, 16, 32):
        c = core_counts(N)
        totals[N] = (sum(c.values()), max(c))
        assert max(c) <= s_max(N)
    assert totals == {8: (17, 2), 16: (97, 3), 32: (1345, 4)}, totals
    assert [s_max(N) for N in (8, 16, 32, 64)] == [5, 6, 8, 11]
    print("(3) admissible e_2 cores (total, largest) at N = 8, 16, 32:", totals, "; bound s_max =", [s_max(N) for N in (8, 16, 32, 64)])
    ex3, rb3 = exhaustive(16, "e3"), rebuild(16, "e3")
    assert ex3 == rb3, (ex3, rb3)
    print("(4) N = 16: zero counts of e_3 rebuilt from cores (and the antipodally closed sets) equal the exhaustive counts:", ex3)
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
