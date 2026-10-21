#!/usr/bin/env python3
"""
o026wj — odd prime ideals of the margin-2 minor at conductor 16.

N = 16, t = 6, D = e1 e4 - e5 on all 8008 six-subsets. The characteristic-zero zeros are the
296 structured sets of o026vu. This harness factors the odd part of each nonzero principal
ideal (D) and records the combinatorial shape of each signature.

A signature is the list of odd prime ideals dividing (D), with multiplicity. Shape is the
number of antipodal pairs in the set and the Johnson distance t - |T ∩ S| to the nearest
structured zero.

Claims, all [T]:
  (1) The odd part of N(D) takes 14 values. The only odd primes are
      3, 7, 17, 113, 353, 433, 1009, 1777, 4513.
  (2) There are 111 signatures: 98 of them, covering 2560 sets, have a single shape;
      13 of them, covering 5152 sets, do not. The mixed ones are the empty signature
      and the signatures consisting of exactly one prime above 7 or exactly one prime above 17.
  (3) Inside one prime above 17, the (1-zeta)-valuation splits the three shapes.
      Inside one prime above 7, valuation 8 still contains two shapes.
  (4) A product of two distinct primes above 17 is a conjugate pair exactly for the
      sets with no antipodal pair.
  (5) At the degree-one prime above 113 with root omega, there are 80 accidents, all at
      distance 2: 32 with no antipodal pair and odd part 7^2 * 113, and 48 with one
      antipodal pair and odd part 113. None contains a full mu_4-coset. Those 80 generate
      the full lattice p_113 ∩ (1-zeta)^3, of covolume 904; the 32 generate the further
      intersection of covolume 904 * 49. The shortest accident is longer, in coefficient
      length, than 1568 generic minors.

Runtime: about 15 s. The prize is not proved.
"""
import itertools
from collections import Counter, defaultdict

import o026vu_conjAB_check as vu
from sympy import factorint
from sympy.matrices.normalforms import hermite_normal_form
from sympy import Matrix
from sympy.polys.galoistools import gf_factor_sqf, gf_rem
from sympy.polys.domains import ZZ

N, H, T, P = 16, 8, 6, 113


def field_norm(c):
    A = []
    col = list(c)
    for _ in range(H):
        A.append(col[:])
        col = vu.mul_zeta(col, 1)
    prev, sign = 1, 1
    for k in range(H - 1):
        if A[k][k] == 0:
            sw = next(i for i in range(k + 1, H) if A[i][k])
            A[k], A[sw] = A[sw], A[k]
            sign = -sign
        for i in range(k + 1, H):
            for j in range(k + 1, H):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
            A[i][k] = 0
        prev = A[k][k]
    return sign * A[-1][-1]


FACT = {}


def factors_mod(l):
    if l not in FACT:
        _, fl = gf_factor_sqf([1] + [0] * 7 + [1], l, ZZ)
        FACT[l] = [tuple(int(c) % l for c in fac) for fac in fl]
    return FACT[l]


def divides(fac, a, l):
    pa = [c % l for c in reversed(a)]
    while pa and pa[0] == 0:
        pa = pa[1:]
    if not pa:
        return True
    return not any(gf_rem(pa, list(fac), l, ZZ))


def odd_part(n):
    n = abs(int(n))
    while n and n % 2 == 0:
        n //= 2
    return n


def signature(D, fac):
    sig = []
    for l, eexp in sorted(fac.items()):
        if l == 2:
            continue
        fs = factors_mod(l)
        fdeg = len(fs[0]) - 1
        assert all(len(g) - 1 == fdeg for g in fs)
        flagged = [g for g in fs if divides(g, D, l)]
        assert flagged
        total_v = eexp // fdeg
        assert fdeg * total_v == eexp and total_v % len(flagged) == 0
        v_each = total_v // len(flagged)
        for g in flagged:
            sig.append((l, g, v_each))
    return tuple(sig)


def n_orbits(sets):
    lookup = set(sets)
    seen = set()
    n = 0
    for S in sets:
        if S in seen:
            continue
        n += 1
        for k in range(1, N, 2):
            for b in range(N):
                im = frozenset((k * x + b) % N for x in S)
                if im in lookup:
                    seen.add(im)
    return n


def covolume(vecs):
    Hn = hermite_normal_form(Matrix(vecs).T)
    det = 1
    rank = 0
    for i in range(Hn.rows):
        if Hn[i, i] != 0:
            det *= abs(int(Hn[i, i]))
            rank += 1
    return rank, det


def main():
    paired, cosets = vu.families()
    structured = set(paired) | set(cosets)
    assert len(structured) == 296
    coset4 = [frozenset((r + x) % N for x in range(0, N, 4)) for r in range(4)]
    w = vu.root(P)
    pw = [pow(w, k, P) for k in range(H)]

    rows = []
    odd_hist = Counter()
    acc = []
    gen_L2 = []
    for comb in itertools.combinations(range(N), T):
        e = vu.build_e(comb)
        D = vu.sub(vu.mul(e[1], e[4]), e[5])
        if vu.is_zero(D):
            continue
        Tset = frozenset(comb)
        nrm = abs(field_norm(D))
        fac = factorint(nrm)
        od = odd_part(nrm)
        odd_hist[od] += 1
        pairs = sum(1 for i in range(H) if i in Tset and i + H in Tset)
        best = T
        Ts = set(Tset)
        for S in structured:
            d = T - len(Ts & S)
            if d < best:
                best = d
                if d <= 1:
                    break
        sig = signature(D, fac)
        v = vu.vpi(D)
        rows.append((Tset, v, pairs, best, sig, od, D))
        L2 = sum(x * x for x in D)
        at_p = sum(D[k] * pw[k] for k in range(H)) % P == 0
        if at_p:
            acc.append((Tset, D, pairs, od, L2))
        else:
            gen_L2.append(L2)

    assert len(rows) == 7712
    assert odd_hist == Counter({
        1: 2720, 17: 1920, 289: 640, 49: 512, 113: 384, 5537: 256,
        833: 256, 81: 256, 1009: 128, 353: 128, 7361: 128, 2401: 128,
        4513: 128, 1777: 128,
    })
    acc_min = min(L2 for _, _, _, _, L2 in acc)
    assert acc_min == 8
    gen_shorter = sum(1 for L2 in gen_L2 if L2 < acc_min)
    gen_equal = sum(1 for L2 in gen_L2 if L2 == acc_min)
    assert (gen_shorter, gen_equal, len(gen_L2)) == (1568, 272, 7632)

    # (5) the 80 accidents at omega
    assert len(acc) == 80
    assert all(od == 113 or od == 49 * 113 for _, _, _, od, _ in acc)
    assert sum(1 for _, _, pairs, od, _ in acc if pairs == 0 and od == 49 * 113) == 32
    assert sum(1 for _, _, pairs, od, _ in acc if pairs == 1 and od == 113) == 48
    assert all(not any(c <= Tset for c in coset4) for Tset, _, _, _, _ in acc)
    dists = []
    for Tset, _, _, _, _ in acc:
        best = T
        Ts = set(Tset)
        for S in structured:
            best = min(best, T - len(Ts & S))
        dists.append(best)
    assert Counter(dists) == Counter({2: 80})

    by = defaultdict(list)
    for rec in rows:
        by[rec[4]].append(rec)
    assert len(by) == 111
    pure_n = mixed_n = 0
    mixed_kinds = Counter()
    for sig, items in by.items():
        shapes = {(p, d) for _, _, p, d, _, _, _ in items}
        if len(shapes) == 1:
            pure_n += len(items)
        else:
            mixed_n += len(items)
            if not sig:
                mixed_kinds["2"] += 1
            else:
                mixed_kinds[tuple(p for p, _, _ in sig)] += 1
    assert pure_n == 2560 and mixed_n == 5152
    assert mixed_kinds == Counter({"2": 1, (17,): 8, (7,): 4})

    collapse = Counter()
    v_of = {}
    for sig, items in by.items():
        shapes = {(p, d) for _, _, p, d, _, _, _ in items}
        if len(shapes) != 1:
            continue
        primes = tuple((p, v) for p, _, v in sig)
        sh = next(iter(shapes))
        collapse[(primes, sh, len(items))] += 1
        v_of[(primes, sh, len(items))] = Counter(v for _, v, _, _, _, _, _ in items)
    assert collapse == Counter({
        (((3, 1),), (1, 1), 128): 2,
        (((113, 1),), (1, 2), 48): 8,
        (((17, 2),), (0, 2), 32): 8,
        (((7, 1), (113, 1)), (0, 2), 32): 8,
        (((7, 1), (17, 1)), (0, 2), 32): 8,
        (((17, 1), (17, 1)), (0, 2), 32): 4,
        (((7, 2),), (0, 2), 32): 4,
        (((1009, 1),), (0, 2), 16): 8,
        (((17, 1), (17, 1)), (1, 2), 16): 16,
        (((353, 1),), (1, 2), 16): 8,
        (((17, 1), (433, 1)), (0, 2), 16): 8,
        (((4513, 1),), (1, 2), 16): 8,
        (((1777, 1),), (1, 2), 16): 8,
    })
    for sig, items in by.items():
        shapes = {(p, d) for _, _, p, d, _, _, _ in items}
        if len(shapes) != 1:
            continue
        orbits = n_orbits([rec[0] for rec in items])
        if len(items) == 16:
            assert orbits == 1
        elif len(items) == 32:
            assert orbits in (1, 2)
    assert n_orbits([rec[0] for rec in rows if not rec[4]]) == 34
    assert v_of[(((113, 1),), (1, 2), 48)] == Counter({3: 32, 6: 16})
    assert v_of[(((3, 1),), (1, 1), 128)] == Counter({3: 128})
    assert v_of[(((7, 1), (17, 1)), (0, 2), 32)] == Counter({6: 32})
    assert v_of[(((1009, 1),), (0, 2), 16)] == Counter({6: 16})

    # (3) valuation inside the mixed primes
    cross17 = cross7 = None
    for sig, items in by.items():
        cell = Counter((p, d, v) for _, v, p, d, _, _, _ in items)
        if len(sig) == 1 and sig[0][0] == 17 and sig[0][2] == 1:
            assert cell == Counter({
                (0, 2, 6): 16, (0, 2, 8): 16,
                (1, 1, 4): 128, (1, 1, 5): 64,
                (1, 2, 10): 16,
            })
            if cross17 is None:
                buckets = defaultdict(list)
                for Tset, v, p, d, _, _, _ in items:
                    buckets[(p, d)].append(Tset)
                assert n_orbits(buckets[(0, 2)]) == 2
                assert n_orbits(buckets[(1, 1)]) == 12
                assert n_orbits(buckets[(1, 2)]) == 1
                cross17 = True
        if len(sig) == 1 and sig[0][0] == 7 and sig[0][2] == 1:
            assert cell == Counter({
                (0, 2, 8): 16, (1, 1, 4): 64, (1, 2, 3): 32, (1, 2, 8): 16,
            })
            if cross7 is None:
                buckets = defaultdict(list)
                for Tset, v, p, d, _, _, _ in items:
                    buckets[(p, d)].append(Tset)
                assert n_orbits(buckets[(0, 2)]) == 1
                assert n_orbits(buckets[(1, 1)]) == 2
                assert n_orbits(buckets[(1, 2)]) == 2
                cross7 = True
    assert cross17 and cross7
    twopower = Counter((p, d, v) for _, v, p, d, sig, _, _ in rows if not sig)
    assert twopower == Counter({
        (0, 2, 3): 128, (0, 2, 8): 64,
        (1, 1, 3): 256, (1, 1, 4): 256,
        (1, 2, 6): 128, (1, 2, 8): 192, (1, 2, 10): 64, (1, 2, 11): 192,
        (2, 1, 3): 576, (2, 1, 4): 256, (2, 1, 5): 256, (2, 1, 6): 288, (2, 1, 8): 64,
    })

    # (4) conjugate pairs above 17
    roots = [(-g[1]) % 17 for g in factors_mod(17)]
    facs = factors_mod(17)
    conj_shape = Counter()
    for Tset, v, pairs, dist, sig, od, D in rows:
        if od != 289:
            continue
        hit = [y for g, y in zip(facs, roots) if divides(g, D, 17)]
        if len(hit) != 2:
            continue
        a, b = hit
        conj_shape[(pow(a, -1, 17) == b, pairs)] += 1
    assert conj_shape == Counter({(True, 0): 128, (False, 1): 256})

    # (5) the lattice spanned by the accidents
    native = [D for _, D, _, od, _ in acc if od == 113]
    both = [D for _, D, _, od, _ in acc if od == 49 * 113]
    assert covolume(native) == (8, 904)
    assert covolume(native + both) == (8, 904)
    assert covolume(both) == (8, 904 * 49)
    gens = []
    for i in range(H):
        v = [0] * H
        v[i] = P
        gens.append(v)
    Mw = []
    col = [-w, 1] + [0] * 6
    for _ in range(H):
        Mw.append(col[:])
        col = vu.mul_zeta(col, 1)
    gens.extend(Mw)
    assert covolume(gens) == (8, P)

    print("o026wj: 111 signatures, 98 pure (2560 sets), 13 mixed (5152 sets) at 2, 7 and 17")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
