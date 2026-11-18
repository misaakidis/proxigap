"""Norm descent of the locator minor (scroll note, sections 52-53).

Exact integer arithmetic in Z[zeta_N] = Z[X]/(X^{N/2}+1) and in the group ring
Z[X]/(X^N-1). The four-triple matrix is det_coeffs from
experiments/o026zzl_two_factor_sector.py. No FFT.

Claims asserted:
  [P] one support: the elementary generating function is P_{E'}(Z) * P_{O'}(X Z),
      every subset of Z/8 and every subset of size at most 6 in Z/16;
  [P] two singletons: D = iota(D_0) + X iota(D_1), and the field norm equals
      D_0^2 - Y D_1^2, every pair at N = 4, 8, 16, 32;
  [X] N = 4, supports {0} and {1}: D = X - 1, field norm 2, not a monomial
      times that norm;
  [X] N = 8, supports {0,1}, {2,6}, {3,4}: group-ring determinant
      2X(1-X^2)(1+X^4), zero in Z[zeta_8], even-half determinant 2;
  [X] N = 8, supports {0,1}, {2,3}, {4,6}: field norm 28, half norm-form 2Y;
  [P] a support in one coset of the even exponents descends by iota, or by
      X^{m(m-1)/2} iota, on every triple of disjoint pairs in either coset of Z/16;
  [T] N = 16, four disjoint triples {0,1,2}, {3,4,5}, {6,7,8}, {9,10,11}:
      both the even and the odd part of the cyclotomic image are nonzero.
Runtime: a few seconds.
"""
import importlib.util
import itertools
from pathlib import Path

import numpy as np

_p = Path(__file__).resolve().parent / "o026zzl_two_factor_sector.py"
_spec = importlib.util.spec_from_file_location("o026zzl_two_factor_sector", _p)
zzl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(zzl)


def cyc_pow(exp, deg):
    exp %= 2 * deg
    v = [0] * deg
    if exp < deg:
        v[exp] = 1
    else:
        v[exp - deg] = -1
    return v


def cyc_mul(a, b):
    deg = len(a)
    c = [0] * deg
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if not bj:
                continue
            k = i + j
            if k < deg:
                c[k] += ai * bj
            else:
                c[k - deg] -= ai * bj
    return c


def cyc_add(a, b):
    return [x + y for x, y in zip(a, b)]


def cyc_sub(a, b):
    return [x - y for x, y in zip(a, b)]


def det(sets, N):
    """Determinant of (e_j(T_i)) in Z[zeta_N], sets of any size at most m-1."""
    m = len(sets)
    deg = N // 2
    rows = []
    for T in sets:
        e = [[0] * deg for _ in range(m)]
        e[0][0] = 1
        for a in T:
            xa = cyc_pow(a, deg)
            new = [e[0][:]]
            for j in range(1, m):
                new.append(cyc_add(e[j], cyc_mul(xa, e[j - 1])))
            e = new
        rows.append(e)
    total = [0] * deg
    for sigma in itertools.permutations(range(m)):
        inv = sum(sigma[i] > sigma[j] for i in range(m) for j in range(i + 1, m))
        term = [1 if inv % 2 == 0 else -1] + [0] * (deg - 1)
        for r, c in enumerate(sigma):
            term = cyc_mul(term, rows[r][c])
        total = cyc_add(total, term)
    return total


def group_det(sets, N):
    """Same determinant in the group ring Z[X]/(X^N-1)."""
    m = len(sets)
    rows = []
    for T in sets:
        e = [[0] * N for _ in range(m)]
        e[0][0] = 1
        for a in T:
            new = [[0] * N for _ in range(m)]
            new[0] = e[0][:]
            for j in range(1, m):
                for i, v in enumerate(e[j]):
                    new[j][i] += v
                for i, v in enumerate(e[j - 1]):
                    new[j][(i + a) % N] += v
            e = new
        rows.append(e)
    total = [0] * N
    for sigma in itertools.permutations(range(m)):
        inv = sum(sigma[i] > sigma[j] for i in range(m) for j in range(i + 1, m))
        term = [1 if inv % 2 == 0 else -1] + [0] * (N - 1)
        for r, c in enumerate(sigma):
            acc = [0] * N
            row = rows[r][c]
            for i, ai in enumerate(term):
                if not ai:
                    continue
                for j, bj in enumerate(row):
                    if bj:
                        acc[(i + j) % N] += ai * bj
            term = acc
        total = [x + y for x, y in zip(total, term)]
    return total


def embed(coeffs, shift, deg):
    """Embed a polynomial in Y = X^2, times X^shift, into Z[X]/(X^deg+1)."""
    out = [0] * deg
    for k, c in enumerate(coeffs):
        if not c:
            continue
        exp = (2 * k + shift) % (2 * deg)
        if exp < deg:
            out[exp] += c
        else:
            out[exp - deg] -= c
    return out


def halves(sets):
    even, odd = [], []
    for T in sets:
        even.append(tuple(a // 2 for a in T if a % 2 == 0))
        odd.append(tuple((a - 1) // 2 for a in T if a % 2 == 1))
    return even, odd


def norm_of(element):
    deg = len(element)
    half = deg // 2
    A = [element[2 * k] for k in range(half)]
    B = [element[2 * k + 1] for k in range(half)]
    AA = cyc_mul(A, A)
    BB = cyc_mul(B, B)
    return cyc_sub(AA, cyc_mul(cyc_pow(1, half), BB)), A, B


def norm_form(d0, d1):
    return cyc_sub(cyc_mul(d0, d0), cyc_mul(cyc_pow(1, len(d0)), cyc_mul(d1, d1)))


def egf(points, N):
    e = [[0] * N]
    e[0][0] = 1
    for a in points:
        new = [[0] * N for _ in range(len(e) + 1)]
        for j, ej in enumerate(e):
            for i, v in enumerate(ej):
                if not v:
                    continue
                new[j][i] += v
                new[j + 1][(i + a) % N] += v
        e = new
    return e


def check_entry(N, max_size):
    mismatches = 0
    points = range(N)
    for size in range(max_size + 1):
        for comb in itertools.combinations(points, size):
            direct = egf(comb, N)
            even = [a // 2 for a in comb if a % 2 == 0]
            odd = [(a - 1) // 2 for a in comb if a % 2 == 1]
            eE = egf(even, N // 2)
            eO = egf(odd, N // 2)
            prod = [[0] * N for _ in range(len(eE) + len(eO) - 1)]
            embedded_E = []
            for ei in eE:
                Ei = [0] * N
                for k, c in enumerate(ei):
                    Ei[(2 * k) % N] += c
                embedded_E.append(Ei)
            for i, Ei in enumerate(embedded_E):
                for j, ej in enumerate(eO):
                    # coefficient of Z^j in P_{O'}(X Z) is X^j times e_j(O')
                    term = [0] * N
                    for k, c in enumerate(ej):
                        term[(2 * k + j) % N] += c
                    for p, vp in enumerate(Ei):
                        if not vp:
                            continue
                        for q, vq in enumerate(term):
                            if vq:
                                prod[i + j][(p + q) % N] += vp * vq
            if prod != direct:
                mismatches += 1
                if mismatches <= 3:
                    print("entry mismatch", N, comb)
    if mismatches:
        raise AssertionError(("entry", N, mismatches))
    print(f"entry N={N} size<={max_size}: PASS", flush=True)


def check_pairs(N):
    mismatches = 0
    for a, b in itertools.combinations(range(N), 2):
        D = det([{a}, {b}], N)
        T0, T1 = halves(({a}, {b}))
        D0 = det(T0, N // 2)
        D1 = det(T1, N // 2)
        built = cyc_add(embed(D0, 0, N // 2), embed(D1, 1, N // 2))
        if built != D:
            mismatches += 1
            continue
        form = norm_form(D0, D1)
        got, _, _ = norm_of(D)
        if got != form:
            mismatches += 1
    if mismatches:
        raise AssertionError(("pairs", N, mismatches))
    print(f"pairs N={N}: PASS", flush=True)


def counterexamples():
    D = det([{0}, {1}], 4)
    assert D == [-1, 1], D
    D0 = det(halves(({0}, {1}))[0], 2)
    D1 = det(halves(({0}, {1}))[1], 2)
    assert D0 == [-1] and D1 == [1], (D0, D1)
    got, A, B = norm_of(D)
    assert A == [-1] and B == [1] and got == [2], (A, B, got)
    # a monomial times the norm 2 is a one-term element ±2 X^k
    one_term = False
    for k in range(4):
        mon = cyc_pow(k, 2)
        if cyc_mul(mon, [2]) == D:
            one_term = True
    assert not one_term

    cfg = ((0, 1), (2, 6), (3, 4))
    g = group_det(cfg, 8)
    assert g == [0, 2, 0, -2, 0, 2, 0, -2], g
    assert det(cfg, 8) == [0, 0, 0, 0]
    T0, T1 = halves(cfg)
    assert det(T0, 4) == [2, 0], det(T0, 4)
    assert det(T1, 4) == [0, 0], det(T1, 4)
    assert norm_form(det(T0, 4), det(T1, 4)) == [4, 0]

    cfg2 = ((0, 1), (2, 3), (4, 6))
    D = det(cfg2, 8)
    assert D == [0, -4, -2, -4], D
    D0 = det(halves(cfg2)[0], 4)
    D1 = det(halves(cfg2)[1], 4)
    assert D0 == [-1, -1] and D1 == [0, 0], (D0, D1)
    assert norm_form(D0, D1) == [0, 2]
    got, _, _ = norm_of(D)
    assert got == [28, 0], got
    print("counterexamples: PASS", flush=True)


def disjoint_pair_triples(points):
    out = []

    def rec(pool, acc):
        if len(acc) == 3:
            out.append(tuple(acc))
            return
        pool = sorted(pool)
        for comb in itertools.combinations(pool, 2):
            if acc and comb < acc[-1]:
                continue
            rec(set(pool) - set(comb), acc + [comb])

    rec(set(points), [])
    return out


def check_coset(N=16):
    even_pts = list(range(0, N, 2))
    odd_pts = list(range(1, N, 2))
    shift = 3  # m = 3, exponent m(m-1)/2
    for pts, kind, sh in ((even_pts, "even", 0), (odd_pts, "odd", shift)):
        bad = 0
        cfgs = disjoint_pair_triples(pts)
        for cfg in cfgs:
            D = det(cfg, N)
            if kind == "even":
                half = tuple(tuple(a // 2 for a in T) for T in cfg)
            else:
                half = tuple(tuple((a - 1) // 2 for a in T) for T in cfg)
            lower = det(half, N // 2)
            if embed(lower, sh, N // 2) != D:
                bad += 1
        if bad or len(cfgs) == 0:
            raise AssertionError((kind, len(cfgs), bad))
        print(f"coset {kind}: {len(cfgs)} triples PASS", flush=True)


def check_four_triples():
    T = np.array([[[0, 1, 2], [3, 4, 5], [6, 7, 8], [9, 10, 11]]], dtype=np.int64)
    d = zzl.det_coeffs(T, 16)[0]
    assert d.tolist() == [-2, -2, -2, -7, -11, -9, 1, 11, 12, 12, 12, 11, 1, -9, -11, -7]
    red = [int(d[i] - d[i + 8]) for i in range(8)]
    assert red == [-14, -14, -14, -18, -12, 0, 12, 18], red
    A, B = red[0::2], red[1::2]
    assert any(A) and any(B)
    print("four triples: PASS", flush=True)


if __name__ == "__main__":
    check_entry(8, 8)
    check_entry(16, 6)
    for N in (4, 8, 16, 32):
        check_pairs(N)
    counterexamples()
    check_coset()
    check_four_triples()
    print("PASS")
