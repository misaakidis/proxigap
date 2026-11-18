"""The cross term of a locator minor (scroll note, sections 54-55).

Exact integer arithmetic in the group ring Z[X]/(X^N-1). The four-triple
matrix is det_coeffs from experiments/o026zzl_two_factor_sector.py. No FFT.

Claims asserted:
  [P] (A + X B)(A' + X B') = (AA' + Y BB') + X (AB' + A'B), Y = X^2,
      on every pair of basis elements at N = 8;
  [P] a 2x2 determinant has even part det(A) + Y det(B), every pair of
      supports of size at most 2 in Z/8Z;
  [P] for three supports the group-ring determinant equals the sum of the
      eight column-mask determinants, every unordered triple of disjoint
      pairs in Z/8Z (420 triples);
  [P] (L_e + z L_o)(u + z v) = (L_e u + Y L_o v) + z (L_e v + L_o u)
      + (z^2 - Y) L_o v, and z^2 - Y = (z - X)(z + X), degree 2 in z;
  [X] N = 4, supports {0,1}, {0,3}, {1,2}: the weight-2 mask sum is
      2(X^2 - 1), an integer times the lower minor X^2 - 1 but not a
      monomial times any elementary-symmetric minor in Z[C_2]. The same
      holds for {0,1}, {1,2}, {2,3}, whose half-determinants are both 0
      and whose cross term is not divisible by 1 + X^2;
  [X] N = 8, supports {0,1}, {2,3}, {4,7}: the weight-2 mask sum is
      1 - 3 X^4 + 2 X^6, content 1, equal to no integer times a monomial
      times an elementary-symmetric minor of at most four supports in Z[C_4];
  [X] N = 8, supports {0,2}, {0,4}, {2,4}: the weight-2 mask sum is 0, hence
      divisible by 1 + X^4, while the half-determinant is -2 + 2 Y^2;
  [T] on {0,1}, {2,6}, {3,4} the even-part determinant 1 - X^4 cancels the
      weight-2 mask sum, and the group-ring determinant that remains is
      2X(1 - X^2)(1 + X^4).
Runtime: about fifteen seconds.
"""
import importlib.util
import itertools
from pathlib import Path

import numpy as np

_p = Path(__file__).resolve().parent / "o026zzl_two_factor_sector.py"
_spec = importlib.util.spec_from_file_location("o026zzl_two_factor_sector", _p)
zzl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(zzl)


def gadd(a, b):
    return [x + y for x, y in zip(a, b)]


def gsub(a, b):
    return [x - y for x, y in zip(a, b)]


def gmul(a, b):
    n = len(a)
    c = [0] * n
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if bj:
                c[(i + j) % n] += ai * bj
    return c


def gpow(exp, n):
    v = [0] * n
    v[exp % n] = 1
    return v


def gscale(n, a):
    return [n * x for x in a]


def egf(support, m, n):
    e = [[0] * n for _ in range(m)]
    e[0][0] = 1
    for a in support:
        new = [[0] * n for _ in range(m)]
        new[0] = e[0][:]
        for j in range(1, m):
            for i, v in enumerate(e[j]):
                new[j][i] += v
            for i, v in enumerate(e[j - 1]):
                new[j][(i + a) % n] += v
        e = new
    return e


def det_rows(rows):
    m = len(rows)
    n = len(rows[0][0])
    total = [0] * n
    for sigma in itertools.permutations(range(m)):
        inv = sum(sigma[i] > sigma[j] for i in range(m) for j in range(i + 1, m))
        term = [1 if inv % 2 == 0 else -1] + [0] * (n - 1)
        for r, c in enumerate(sigma):
            term = gmul(term, rows[r][c])
        total = gadd(total, term)
    return total


def group_det(sets, n):
    m = len(sets)
    return det_rows([egf(T, m, n) for T in sets])


def split_entry(e):
    return e[0::2], e[1::2]


def embed_even(coeffs, n):
    out = [0] * n
    for k, v in enumerate(coeffs):
        out[(2 * k) % n] += v
    return out


def mask_det(sets, n, mask):
    """Determinant with column c taken from the odd part, times X, when bit c is set."""
    m = len(sets)
    splits = []
    for T in sets:
        splits.append([split_entry(ej) for ej in egf(T, m, n)])
    rows = []
    for r in range(m):
        row = []
        for c in range(m):
            even, odd = splits[r][c]
            if (mask >> c) & 1:
                row.append(gmul(gpow(1, n), embed_even(odd, n)))
            else:
                row.append(embed_even(even, n))
        rows.append(row)
    return det_rows(rows)


def mask_sum(sets, n, weight):
    m = len(sets)
    total = [0] * n
    for mask in range(1 << m):
        if bin(mask).count("1") == weight:
            total = gadd(total, mask_det(sets, n, mask))
    return total


def divisible_by_half(element):
    """Whether 1 + X^{N/2} divides element in Z[X]/(X^N - 1)."""
    n = len(element)
    half = n // 2
    return element[:half] == element[half:]


def content(element):
    g = 0
    for x in element:
        g = abs(x) if g == 0 else g
        a, b = g, abs(x)
        while b:
            a, b = b, a % b
        g = a
    return g


def subsets_of(m):
    return [tuple(s) for r in range(m + 1) for s in itertools.combinations(range(m), r)]


def lower_dets(level, max_rows):
    """Elementary-symmetric determinants of at most max_rows supports in Z[C_level]."""
    subs = subsets_of(level)
    rows = {m: {T: egf(T, m, level) for T in subs} for m in range(1, max_rows + 1)}
    out = []
    for m in range(1, max_rows + 1):
        for choice in itertools.product(subs, repeat=m):
            out.append(det_rows([rows[m][T] for T in choice]))
    return out


def monomial_times(target, base):
    if all(x == 0 for x in base):
        return None
    n = len(target)
    for k in range(n):
        prod = gmul(gpow(k, n), base)
        if prod == target:
            return ("+", k)
        if all(p + q == 0 for p, q in zip(prod, target)):
            return ("-", k)
    return None


def integer_times(target, base):
    if all(x == 0 for x in base):
        return None
    n = len(target)
    for k in range(n):
        prod = gmul(gpow(k, n), base)
        pivot = next((i for i, v in enumerate(prod) if v), None)
        if pivot is None:
            continue
        if prod[pivot] == 0 or target[pivot] % prod[pivot] != 0:
            continue
        scalar = target[pivot] // prod[pivot]
        if gscale(scalar, prod) == target:
            return (scalar, k)
    return None


def check_product_rule(n=8):
    half = n // 2
    y = gpow(2, n)
    for i in range(half):
        for j in range(half):
            for bi in (0, 1):
                for bj in (0, 1):
                    left = gmul(gpow(2 * i + bi, n), gpow(2 * j + bj, n))
                    a = gpow(i, half) if bi == 0 else [0] * half
                    b = gpow(i, half) if bi == 1 else [0] * half
                    ap = gpow(j, half) if bj == 0 else [0] * half
                    bp = gpow(j, half) if bj == 1 else [0] * half
                    even = gadd(embed_even(gmul(a, ap), n), gmul(y, embed_even(gmul(b, bp), n)))
                    odd = gmul(
                        gpow(1, n),
                        gadd(embed_even(gmul(a, bp), n), embed_even(gmul(b, ap), n)),
                    )
                    if left != gadd(even, odd):
                        raise AssertionError((i, j, bi, bj, left, even, odd))
    print("product rule: PASS", flush=True)


def check_two_by_two(n=8):
    subs = [s for s in subsets_of(n) if len(s) <= 2]
    y = gpow(2, n)
    for s1, s2 in itertools.product(subs, repeat=2):
        full = group_det((s1, s2), n)
        rows_a = []
        rows_b = []
        for s in (s1, s2):
            ea, eb = [], []
            for ej in egf(s, 2, n):
                even, odd = split_entry(ej)
                ea.append(even)
                eb.append(odd)
            rows_a.append(ea)
            rows_b.append(eb)
        det_a = det_rows(rows_a)
        det_b = det_rows(rows_b)
        # Polarization: one column from A and one from B, both orders.
        mixed = gadd(
            det_rows([[rows_a[0][0], rows_b[0][1]], [rows_a[1][0], rows_b[1][1]]]),
            det_rows([[rows_b[0][0], rows_a[0][1]], [rows_b[1][0], rows_a[1][1]]]),
        )
        predicted = gadd(
            gadd(embed_even(det_a, n), gmul(y, embed_even(det_b, n))),
            gmul(gpow(1, n), embed_even(mixed, n)),
        )
        if full != predicted:
            raise AssertionError((s1, s2, full, predicted))
    print(f"2x2: {len(subs) ** 2} pairs PASS", flush=True)


def check_key_equation():
    # Polynomials in z with coefficients in Z[X]/(X^8-1). Degree is read off z.
    n = 8
    y = gpow(2, n)

    def zmul(p, q):
        out = [[0] * n for _ in range(len(p) + len(q) - 1)]
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                out[i + j] = gadd(out[i + j], gmul(a, b))
        return out

    def zadd(p, q):
        m = max(len(p), len(q))
        out = []
        for i in range(m):
            a = p[i] if i < len(p) else [0] * n
            b = q[i] if i < len(q) else [0] * n
            out.append(gadd(a, b))
        return out

    for e in range(n):
        for f in range(n):
            for g in range(n):
                for h in range(n):
                    le, lo, u, v = gpow(e, n), gpow(f, n), gpow(g, n), gpow(h, n)
                    left = zmul([le, lo], [u, v])
                    # (Le u + Y Lo v) + z (Lo u + Le v) + (z^2 - Y) Lo v
                    right = zadd(
                        [
                            gadd(gmul(le, u), gmul(y, gmul(lo, v))),
                            gadd(gmul(lo, u), gmul(le, v)),
                        ],
                        [gmul(gscale(-1, y), gmul(lo, v)), [0] * n, gmul(lo, v)],
                    )
                    if left != right:
                        raise AssertionError((e, f, g, h))
    # (z - X)(z + X) = z^2 - Y
    x = gpow(1, n)
    fibre = zmul([gscale(-1, x), gpow(0, n)], [x, gpow(0, n)])
    assert fibre == [gscale(-1, y), [0] * n, gpow(0, n)]
    print("key equation: PASS", flush=True)


def check_n4():
    cfg = ((0, 1), (1, 2), (2, 3))
    full = group_det(cfg, 4)
    recon = [0] * 4
    for mask in range(8):
        recon = gadd(recon, mask_det(cfg, 4, mask))
    assert recon == full, (recon, full)
    cross = mask_sum(cfg, 4, 2)
    assert cross == [2, 0, -2, 0], cross
    lower = embed_even(group_det(((0,), (1,)), 2), 4)
    assert lower == [-1, 0, 1, 0], lower
    assert gscale(-2, lower) == cross
    assert monomial_times(cross, lower) is None
    assert not divisible_by_half(cross)
    # Three singletons in columns e0, e1, e2: the last column is zero.
    even_sets, odd_sets = [], []
    for T in cfg:
        even_sets.append(tuple(a // 2 for a in T if a % 2 == 0))
        odd_sets.append(tuple((a - 1) // 2 for a in T if a % 2 == 1))
    assert group_det(tuple(even_sets), 2) == [0, 0]
    assert group_det(tuple(odd_sets), 2) == [0, 0]
    # Every triple of pairs at N=4 is an integer times a lower minor.
    # The integer is not always a unit.
    dets = [embed_even(d, 4) for d in lower_dets(2, 3) if any(d)]
    pairs = list(itertools.combinations(range(4), 2))
    nonzero_miss = []
    for choice in itertools.combinations(pairs, 3):
        c = mask_sum(choice, 4, 2)
        if not any(integer_times(c, emb) for emb in dets):
            raise AssertionError(("integer", choice, c))
        if any(c) and not any(monomial_times(c, emb) for emb in dets):
            nonzero_miss.append((choice, c))
    assert nonzero_miss == [
        (((0, 1), (0, 3), (1, 2)), [-2, 0, 2, 0]),
        (((0, 1), (0, 3), (2, 3)), [2, 0, -2, 0]),
        (((0, 1), (1, 2), (2, 3)), [2, 0, -2, 0]),
        (((0, 3), (1, 2), (2, 3)), [-2, 0, 2, 0]),
    ]
    # Smallest unit failure. Every pair is mixed, so each half is three singletons
    # and column e_2 vanishes.
    smallest = ((0, 1), (0, 3), (1, 2))
    assert mask_sum(smallest, 4, 2) == [-2, 0, 2, 0]
    assert not divisible_by_half(mask_sum(smallest, 4, 2))
    ev, od = [], []
    for T in smallest:
        ev.append(tuple(a // 2 for a in T if a % 2 == 0))
        od.append(tuple((a - 1) // 2 for a in T if a % 2 == 1))
    assert group_det(tuple(ev), 2) == [0, 0]
    assert group_det(tuple(od), 2) == [0, 0]
    print("N=4 cross term: PASS", flush=True)


def check_shape(level_dets):
    cfg = ((0, 1), (2, 3), (4, 7))
    cross = mask_sum(cfg, 8, 2)
    assert cross == [1, 0, 0, 0, -3, 0, 2, 0], cross
    assert content(cross) == 1
    full = group_det(cfg, 8)
    recon = [0] * 8
    for mask in range(8):
        recon = gadd(recon, mask_det(cfg, 8, mask))
    assert recon == full
    hits = 0
    for det in level_dets:
        emb = embed_even(det, 8)
        if integer_times(cross, emb) is not None:
            hits += 1
    assert hits == 0, hits
    print("N=8 shape: PASS", flush=True)


def check_pure_even():
    cfg = ((0, 2), (0, 4), (2, 4))
    cross = mask_sum(cfg, 8, 2)
    assert cross == [0] * 8, cross
    assert divisible_by_half(cross)
    half = tuple(tuple(a // 2 for a in T) for T in cfg)
    h = group_det(half, 4)
    assert h == [-2, 0, 2, 0], h
    assert embed_even(h, 8) == group_det(cfg, 8)
    print("pure even: PASS", flush=True)


def check_named_cancellation():
    cfg = ((0, 1), (2, 6), (3, 4))
    full = group_det(cfg, 8)
    assert full == [0, 2, 0, -2, 0, 2, 0, -2], full
    even_det = mask_det(cfg, 8, 0)
    cross = mask_sum(cfg, 8, 2)
    assert even_det == [1, 0, 0, 0, -1, 0, 0, 0], even_det
    assert cross == [-1, 0, 0, 0, 1, 0, 0, 0], cross
    assert gadd(even_det, cross) == [0] * 8
    odd = gsub(full, gadd(even_det, cross))
    assert odd == full
    assert divisible_by_half(full)
    assert not divisible_by_half(cross)
    print("named cancellation: PASS", flush=True)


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


def check_recon_and_first_miss(level_dets):
    cfgs = disjoint_pair_triples(range(8))
    assert len(cfgs) == 420
    first_unit = None
    first_integer = None
    embedded = [embed_even(d, 8) for d in level_dets if any(d)]
    for cfg in cfgs:
        full = group_det(cfg, 8)
        recon = [0] * 8
        for mask in range(8):
            recon = gadd(recon, mask_det(cfg, 8, mask))
        if recon != full:
            raise AssertionError(("recon", cfg))
        cross = mask_sum(cfg, 8, 2)
        if first_unit is None and not any(monomial_times(cross, emb) for emb in embedded):
            first_unit = (cfg, cross)
        if first_integer is None and not any(integer_times(cross, emb) for emb in embedded):
            first_integer = (cfg, cross)
    assert first_unit[0] == ((0, 1), (2, 3), (4, 7)), first_unit[0]
    assert first_unit[1] == [1, 0, 0, 0, -3, 0, 2, 0], first_unit[1]
    assert first_integer == first_unit
    print("420 triples: PASS", flush=True)


def check_four_triples():
    sets = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11))
    T = np.array([[list(s) for s in sets]], dtype=np.int64)
    d = zzl.det_coeffs(T, 16)[0].tolist()
    assert d == [-2, -2, -2, -7, -11, -9, 1, 11, 12, 12, 12, 11, 1, -9, -11, -7]
    assert group_det(sets, 16) == d
    recon = [0] * 16
    for mask in range(16):
        recon = gadd(recon, mask_det(sets, 16, mask))
    assert recon == d
    cross = mask_sum(sets, 16, 2)
    assert cross == [-2, 0, -1, 0, -8, 0, -1, 0, 8, 0, 11, 0, 2, 0, -9, 0]
    assert content(cross) == 1
    assert sum(x != 0 for x in cross) == 8
    assert monomial_times(cross, mask_det(sets, 16, 0)) is None
    assert not divisible_by_half(cross)
    print("four triples: PASS", flush=True)


if __name__ == "__main__":
    check_product_rule()
    check_two_by_two()
    check_key_equation()
    check_n4()
    print("building lower minors", flush=True)
    dets = lower_dets(4, 4)
    print(f"lower minors: {len(dets)}", flush=True)
    check_shape(dets)
    check_pure_even()
    check_named_cancellation()
    check_recon_and_first_miss(dets)
    check_four_triples()
    print("PASS")
