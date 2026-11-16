"""Audit for notes/SPARSE_SYNDROME_IDEAL_20261114.md.

Object. For RS[F_p, mu_N, k] with D = N - k syndromes s_j = sum_x w(x) x^j, j in [k, N),
I_e is the ideal of polynomials in the syndromes that vanish on every syndrome of an
error of weight at most e.  If Phi in I_e has degree d < p, then Phi(s_0 + gamma s_1)
vanishes at every challenge gamma where u_0 + gamma u_1 is e-close to the code, so a line
on which Phi is not identically zero has at most d such challenges.

Claims checked here (exact linear algebra modulo one split prime near 60000; every
e-subset E is sampled with enough random amplitude vectors to pin a degree-d form on
span{h_x : x in E}, so the dimensions are those of I_e in that degree).

 1. First degree d_0 with (I_e)_d != 0, and the number of forms in that degree:
      (N, D, e) = (8, 4, 2):  d_0 = 7,  2 forms      (16, 4, 2): d_0 = 15, 2 forms
                  (6, 4, 2):  d_0 = 4,  1 form       (9, 4, 2):  d_0 = 7,  1 form
                  (8, 6, 3):  d_0 = 5,  2 forms      (8, 5, 3):  d_0 = 12, 2 forms
 2. Hilbert function for (8, 4, 2): dim (I_e)_d = 0, 2, 16, 40, 75, 124, 187 for
    d = 6..12, so the Hilbert function of the 28 chords is 28 d - 68 from d = 11.
 3. The two explicit integer forms of degree 4 for (N, D, e) = (5, 4, 2) vanish on
    2-sparse syndromes at a split prime (the ideal is defined over Z).
 3b. The explicit 15-term integer septic of the note (section 7) for (N, D, e) = (8, 4, 2)
    vanishes on 2-sparse syndromes at two split primes.
 4. Root bound at RS[mu_8, 4], e = 2, p = 97: the degree-7 forms do not vanish on a line
    with 6 close challenges (the line found by the Pluecker scan of the note, section 8).
 6. Generation at (8, 4, 2): degrees 7, 8, 11; the ideal generated in degrees <= 8 has
    deficit 3d - 31 at d = 11, 12, 13 (the twisted cubic); dim I_13 = 264.
 7. Off-domain vanishing: at D = 2e the lowest forms vanish on (e-1)-sparse syndromes
    with arbitrary support on the rational normal curve, not on e-sparse ones; at
    (8, 5, 3) only on the curve itself; the septic is double along the curve.
 8. Line cut-out at (8, 4, 2): the forms of degree <= 8 generate exactly I cap I(C) in
    degrees 8..12, so their zeros are the 28 chords and the twisted cubic (no other line);
    the N = 16 analogue (degree <= 20, order 2 along C) is quoted from a scratch run.
 9. Slice independence: the extremal lines at N = 8 (7 collinear slice points at p = 17, 6 at p = 97)
    and random lines at (8,5,3), (16,5,3) have slices imposing independent conditions in the slice degree.
10. Closed forms at the prize: baseline = D C(N,e)^(1/a), slice degree = (a/e) C(N,e)^(1/a) (0.03 bits);
    slice threshold rung in (9100, 9150].
 5. The counting threshold: prod_{j<a} (e+d+j)/(e+j) >= (1 + d/D)^a, checked on a grid.

Runtime: about 1 minute.  Needs numpy only.
The prize is not proved by anything here.
"""

from itertools import combinations, combinations_with_replacement as cwr
from math import comb

import numpy as np


def setup(N):
    """A split prime p = 1 mod N above 60000 and the points of mu_N in F_p."""
    p = 60000 // N * N + 1
    while not (p > 60000 and all(p % q for q in range(2, int(p ** 0.5) + 1))):
        p += N
    w = next(w for w in (pow(g, (p - 1) // N, p) for g in range(2, p))
             if all(pow(w, N // q, p) != 1 for q in range(2, N + 1) if N % q == 0))
    return p, [pow(w, i, p) for i in range(N)]


def rref(A, p):
    A = A % p
    r = 0
    for c in range(A.shape[1]):
        if r == A.shape[0]:
            break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + nz[0]
        if i != r:
            A[[r, i]] = A[[i, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        other = np.nonzero(A[:, c])[0]
        other = other[other != r]
        if len(other):
            A[other] = (A[other] - np.outer(A[other, c], A[r])) % p
        r += 1
    return A[:r]


def ideal_dims(N, D, e, d, seed=0):
    """dim of the degree-d part of I_e, weight by weight (weight = sum of j mod N)."""
    p, xs = setup(N)
    k = N - D
    J = list(range(k, N))
    rng = np.random.default_rng(seed)
    H = np.array([[pow(x, j, p) for j in J] for x in xs], dtype=np.int64)
    byw = {}
    for m in cwr(range(D), d):
        byw.setdefault(sum(J[i] for i in m) % N, []).append(m)
    need = comb(e + d - 1, d) + 2
    dims = {}
    for r, mons in sorted(byw.items()):
        exps = np.zeros((len(mons), D), dtype=np.int64)
        for a, m in enumerate(mons):
            for i in m:
                exps[a, i] += 1
        basis = np.zeros((0, len(mons)), dtype=np.int64)
        for E in combinations(range(N), e):
            S = (rng.integers(1, p, (need, e)) @ H[list(E)]) % p
            P = np.ones((need, D, d + 1), dtype=np.int64)
            for q in range(1, d + 1):
                P[:, :, q] = (P[:, :, q - 1] * S) % p
            V = np.ones((need, len(mons)), dtype=np.int64)
            for l in range(D):
                V = (V * P[:, l, :][:, exps[:, l]]) % p
            basis = rref(np.vstack([basis, V]), p)
            if len(basis) == len(mons):
                break
        dims[r] = len(mons) - len(basis)
    return dims


def claim_1_and_2():
    expected = {
        (8, 4, 2): {6: 0, 7: 2, 8: 16, 9: 40, 10: 75, 11: 124, 12: 187},
        (16, 4, 2): {14: 0, 15: 2},
        (6, 4, 2): {3: 0, 4: 1},
        (9, 4, 2): {6: 0, 7: 1},
        (8, 6, 3): {4: 0, 5: 2},
        (8, 5, 3): {11: 0, 12: 2},
    }
    for (N, D, e), table in expected.items():
        for d, want in table.items():
            got = sum(ideal_dims(N, D, e, d).values())
            assert got == want, (N, D, e, d, got, want)
            print(f"N={N} D={D} e={e} d={d}: dim I_d = {got}")
    hilbert = [comb(d + 3, 3) - v for d, v in expected[(8, 4, 2)].items()]
    assert hilbert[-2:] == [28 * 11 - 68, 28 * 12 - 68]
    print("Hilbert function of the 28 chords of mu_8, d = 6..12:", hilbert)


FORMS_N5 = [  # exponents of (s1, s2, s3, s4): coefficient
    {(3, 1, 0, 0): 1, (2, 0, 0, 2): 2, (1, 1, 1, 1): -8, (1, 0, 3, 0): 1,
     (0, 3, 0, 1): 1, (0, 2, 2, 0): 2, (0, 0, 1, 3): 1},
    {(3, 0, 1, 0): 2, (2, 2, 0, 0): -1, (1, 1, 0, 2): -1, (1, 0, 2, 1): -3,
     (0, 2, 1, 1): 1, (0, 1, 3, 0): 1, (0, 0, 0, 4): 1},
]


def claim_3():
    p, xs = setup(5)
    rng = np.random.default_rng(5)
    for form in FORMS_N5:
        for x, y in combinations(xs, 2):
            for _ in range(20):
                al, be = (int(v) for v in rng.integers(0, p, 2))
                s = [(al * pow(x, j, p) + be * pow(y, j, p)) % p for j in range(1, 5)]
                val = 0
                for ex, c in form.items():
                    term = c
                    for sj, q in zip(s, ex):
                        term = term * pow(sj, q, p) % p
                    val = (val + term) % p
                assert val == 0
        # and it is not the zero function: a random syndrome is not a zero
        s = [int(v) for v in rng.integers(1, p, 4)]
        val = sum(c * np.prod([pow(sj, q, p) for sj, q in zip(s, ex)], dtype=object)
                  for ex, c in form.items()) % p
        assert val != 0
    print("N=5: both explicit integer quartics vanish on all 2-sparse syndromes")


FORM_N8 = {  # exponents of (s4, s5, s6, s7) for RS[mu_8, 4]: coefficient (weight 2 mod 8)
    (5, 0, 0, 2): -1, (4, 1, 1, 1): 6, (4, 0, 3, 0): -1, (3, 3, 0, 1): -4,
    (3, 2, 2, 0): -6, (2, 4, 1, 0): 9, (2, 0, 1, 4): 1, (1, 6, 0, 0): -3,
    (1, 2, 0, 4): -1, (1, 1, 2, 3): -4, (1, 0, 4, 2): 3, (0, 3, 1, 3): 4,
    (0, 2, 3, 2): -2, (0, 1, 5, 1): -2, (0, 0, 7, 0): 1,
}


def claim_3b():
    """The 15-term integer septic vanishes on every 2-sparse syndrome of RS[mu_8, 4]
    at two split primes, and is not the zero function."""
    for p in (65537, 7340033):
        w = next(w for w in (pow(g, (p - 1) // 8, p) for g in range(2, p))
                 if pow(w, 4, p) == p - 1)
        xs = [pow(w, i, p) for i in range(8)]
        rng = np.random.default_rng(p)

        def ev(s):
            val = 0
            for ex, c in FORM_N8.items():
                term = c
                for sj, q in zip(s, ex):
                    term = term * pow(sj, q, p) % p
                val = (val + term) % p
            return val
        for x, y in combinations(xs, 2):
            for _ in range(12):
                al, be = (int(v) for v in rng.integers(0, p, 2))
                assert ev([(al * pow(x, j, p) + be * pow(y, j, p)) % p for j in range(4, 8)]) == 0
        assert ev([int(v) for v in rng.integers(1, p, 4)]) != 0
    print("N=8: the 15-term integer septic vanishes on all 2-sparse syndromes at two primes")


def claim_4():
    """p = 97, RS[mu_8, 4], syndromes s_1..s_4 (the harness o026yg convention; a shift of
    the window [4, 8) by a monomial twist, which permutes the weights only).
    The line below has 6 challenges gamma with s_0 + gamma s_1 2-sparse; the degree-7
    part of the ideal (2 forms) does not vanish identically on it."""
    p = 97
    w = next(w for w in (pow(g, (p - 1) // 8, p) for g in range(2, p)) if pow(w, 4, p) == p - 1)
    xs = [pow(w, i, p) for i in range(8)]
    h = [[pow(x, l, p) for l in range(1, 5)] for x in xs]

    def sparse2(s):
        for i, j in combinations(range(8), 2):
            M = np.array([h[i], h[j], s], dtype=np.int64)
            if len(rref(M, p)) < 3:
                return True
        return False

    # the line: both words have errors on {0,1,2} and on {3,4,5} (span intersection)
    A = np.array([h[0], h[1], h[2]], dtype=np.int64)
    B = np.array([h[3], h[4], h[5]], dtype=np.int64)
    # direct construction: intersection of the two 3-spaces is the kernel of [n_A; n_B]
    def normal(T):
        Rr = rref(np.array(T, dtype=np.int64), p)
        # one linear form vanishing on the 3-space
        # solve n . t = 0 for the three rows
        free = [c for c in range(4) if not any(Rr[i, c] == 1 and all(Rr[i, :c] == 0) for i in range(len(Rr)))]
        f = free[0]
        n = np.zeros(4, dtype=np.int64)
        n[f] = 1
        for i in range(len(Rr)):
            c = int(np.nonzero(Rr[i])[0][0])
            n[c] = (-Rr[i, f]) % p
        return n
    nA, nB = normal(A), normal(B)
    K = rref(np.array([nA, nB], dtype=np.int64), p)
    piv = [int(np.nonzero(r)[0][0]) for r in K]
    free = [c for c in range(4) if c not in piv]
    plane = []
    for f in free:
        v = np.zeros(4, dtype=np.int64)
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-K[i, f]) % p
        plane.append(v)
    u, v = plane
    close = [g for g in range(p) if sparse2((u + g * v) % p)]
    assert len(close) >= 6, close
    # degree-7 forms: evaluate the ideal's evaluation space on the line
    D, d = 4, 7
    mons = list(cwr(range(D), d))
    rng = np.random.default_rng(11)
    rows = []
    for i, j in combinations(range(8), 2):
        for _ in range(d + 3):
            al, be = (int(t) for t in rng.integers(1, p, 2))
            s = [(al * h[i][l] + be * h[j][l]) % p for l in range(4)]
            rows.append([int(np.prod([s[t] for t in m], dtype=object) % p) for m in mons])
    basis = rref(np.array(rows, dtype=np.int64), p)
    assert len(mons) - len(basis) == 2
    # a form of the ideal is orthogonal to every row of `basis`; the line is separated
    # iff the monomial vector of some point of the line is not in the row space
    separated = False
    for g in range(p):
        s = [int(t) for t in (u + g * v) % p]
        mv = np.array([[int(np.prod([s[t] for t in m], dtype=object) % p) for m in mons]], dtype=np.int64)
        if len(rref(np.vstack([basis, mv]), p)) > len(basis):
            separated = True
            break
    assert separated
    print(f"p=97, N=8: line with {len(close)} close challenges is separated by a degree-7 form")


def claim_5():
    for e in (2, 5, 40):
        for a in (1, 2, 7):
            for d in (1, 3, 50, 1000):
                D = e + a
                lhs = 1.0
                for j in range(a):
                    lhs *= (e + d + j) / (e + j)
                assert lhs >= (1 + d / D) ** a * (1 - 1e-12)
    print("counting inequality holds on the grid")


def ideal_forms(N, D, e, d, seed=0):
    """A basis of the degree-d part of I_e as dicts {monomial (tuple of window indices): coeff},
    computed weight by weight (the rotation grading), stopping when a weight space is pinned."""
    p, xs = setup(N)
    k = N - D
    J = list(range(k, N))
    rng = np.random.default_rng(seed)
    H = np.array([[pow(x, j, p) for j in J] for x in xs], dtype=np.int64)
    byw = {}
    for m in cwr(range(D), d):
        byw.setdefault(sum(J[i] for i in m) % N, []).append(m)
    need = comb(e + d - 1, d) + 2
    forms = []
    for r, mons in sorted(byw.items()):
        exps = np.zeros((len(mons), D), dtype=np.int64)
        for a, m in enumerate(mons):
            for i in m:
                exps[a, i] += 1
        basis = np.zeros((0, len(mons)), dtype=np.int64)
        for E in combinations(range(N), e):
            S = (rng.integers(1, p, (need, e)) @ H[list(E)]) % p
            P = np.ones((need, D, d + 1), dtype=np.int64)
            for q in range(1, d + 1):
                P[:, :, q] = (P[:, :, q - 1] * S) % p
            V = np.ones((need, len(mons)), dtype=np.int64)
            for l in range(D):
                V = (V * P[:, l, :][:, exps[:, l]]) % p
            basis = rref(np.vstack([basis, V]), p)
            if len(basis) == len(mons):
                break
        piv = [int(np.nonzero(row)[0][0]) for row in basis]
        for f in (c for c in range(len(mons)) if c not in piv):
            v = {mons[f]: 1}
            for i, c in enumerate(piv):
                if basis[i, f]:
                    v[mons[c]] = (-int(basis[i, f])) % p
            forms.append(v)
    return p, forms


def evaluate(form, s, p):
    out = 0
    for m, c in form.items():
        t = c
        for i in m:
            t = t * s[i] % p
        out = (out + t) % p
    return out


def generated_dim(gens, D, d, p):
    """dim of the degree-d part of the ideal generated by gens = [(degree, form)]."""
    mons = list(cwr(range(D), d))
    idx = {m: i for i, m in enumerate(mons)}
    rows = []
    for dg, f in gens:
        for m in cwr(range(D), d - dg):
            r = np.zeros(len(mons), dtype=np.int64)
            for mm, c in f.items():
                r[idx[tuple(sorted(mm + m))]] = c
            rows.append(r)
    return len(rref(np.array(rows, dtype=np.int64), p))


def claim_6():
    """(8, 4, 2): I is generated in degrees 7, 8, 11; the ideal generated in degrees <= 8
    misses 2, 5, 8 dimensions at d = 11, 12, 13 (deficit 3d - 31, a twisted cubic's
    Hilbert function), and dim I_13 = 264 (Hilbert function 28 d - 68 = 296 there)."""
    N, D, e = 8, 4, 2
    I = {}
    for d in range(7, 14):
        p, I[d] = ideal_forms(N, D, e, d)
    assert [len(I[d]) for d in range(7, 14)] == [2, 16, 40, 75, 124, 187, 264]
    assert comb(13 + 3, 3) - 264 == 28 * 13 - 68
    low = [(d, f) for d in (7, 8) for f in I[d]]
    got = [generated_dim(low, D, d, p) for d in (9, 10, 11, 12, 13)]
    assert got == [40, 75, 122, 182, 256], got
    deficit = [len(I[d]) - g for d, g in zip((11, 12, 13), got[2:])]
    assert deficit == [3 * d - 31 for d in (11, 12, 13)]
    upto11 = low + [(d, f) for d in (9, 10, 11) for f in I[d]]
    assert [generated_dim(upto11, D, d, p) for d in (12, 13)] == [187, 264]
    print("(8,4,2): generated in degrees 7, 8, 11; deficit of degrees <= 8 is 3d - 31")
    return p, I


def claim_7(p8, I8):
    """Off-domain vanishing.  j-sparse syndromes with support on the whole curve
    (points t not in mu_N): the lowest forms vanish on them for j = e - 1 when D = 2e
    ((8,4,2) d = 7, 8; (16,4,2) d = 15; (8,6,3) d = 5), not for j = e; at (8,5,3) d = 12
    they vanish for j = 1 only.  The septic of claim 3b vanishes to order 2 along the curve."""
    rng = np.random.default_rng(17)

    def vanish_count(N, D, e, d, forms, p, j, trials=25):
        k = N - D
        ok = 0
        for _ in range(trials):
            ts = [int(t) for t in rng.integers(2, p, j)]
            al = [int(a) for a in rng.integers(1, p, j)]
            s = [sum(a * pow(t, kk, p) for a, t in zip(al, ts)) % p for kk in range(k, N)]
            ok += all(evaluate(f, s, p) == 0 for f in forms)
        return ok == trials

    cases = [((8, 4, 2, 7), {1: True, 2: False}), ((8, 4, 2, 8), {1: True, 2: False}),
             ((16, 4, 2, 15), {1: True, 2: False}), ((8, 6, 3, 5), {1: True, 2: True, 3: False}),
             ((8, 5, 3, 12), {1: True, 2: False})]
    for (N, D, e, d), want in cases:
        if (N, D, e) == (8, 4, 2):
            p, forms = p8, I8[d]
        else:
            p, forms = ideal_forms(N, D, e, d)
        for j, w in want.items():
            assert vanish_count(N, D, e, d, forms, p, j) == w, (N, D, e, d, j)
    # order 2 along the curve for the explicit septic
    p = 65537
    t = 12345
    P = [pow(t, j, p) for j in range(4, 8)]
    Q = [int(v) for v in rng.integers(0, p, 4)]
    vals = []
    for g in range(8):
        s = [(a + g * b) % p for a, b in zip(P, Q)]
        val = 0
        for ex, c in FORM_N8.items():
            term = c
            for sj, q in zip(s, ex):
                term = term * pow(sj, q, p) % p
            val = (val + term) % p
        vals.append(val)
    # coefficients of the degree-7 restriction by Newton forward differences at g = 0..7
    # (the order of vanishing at g = 0 is the first nonzero Taylor coefficient)
    M = [[pow(g, i, p) for i in range(8)] + [v] for g, v in enumerate(vals)]
    for c in range(8):
        r = next(r for r in range(c, 8) if M[r][c])
        M[c], M[r] = M[r], M[c]
        inv = pow(M[c][c], p - 2, p)
        M[c] = [x * inv % p for x in M[c]]
        for r in range(8):
            if r != c and M[r][c]:
                fct = M[r][c]
                M[r] = [(x - fct * y) % p for x, y in zip(M[r], M[c])]
    coef = [M[i][8] for i in range(8)]
    assert coef[0] == 0 and coef[1] == 0 and coef[2] != 0
    print("off-domain vanishing as stated; the septic is double along the twisted cubic")


def curve_dims(N, D, forms, order):
    """dim of the span of `forms` (a basis of I_d) intersected with I(C)^(order), C the
    rational normal curve s_j = t^j: exact conditions per true weight W = sum of j."""
    k = N - D
    J = list(range(k, N))
    keys = {}
    for f in forms:
        for m in f:
            w = sum(J[i] for i in m)
            keys.setdefault((w, None), None)
            if order >= 2:
                for jv in set(m):
                    keys.setdefault((w, jv), None)
    keys = list(keys)
    pos = {key: i for i, key in enumerate(keys)}
    p = setup(N)[0]
    B = np.zeros((len(forms), len(keys)), dtype=np.int64)
    for a, f in enumerate(forms):
        for m, c in f.items():
            w = sum(J[i] for i in m)
            B[a, pos[(w, None)]] = (B[a, pos[(w, None)]] + c) % p
            if order >= 2:
                for jv in set(m):
                    B[a, pos[(w, jv)]] = (B[a, pos[(w, jv)]] + c * m.count(jv)) % p
    return len(forms) - len(rref(B, p))


def claim_8():
    """Line cut-out at (8, 4, 2): the forms of degree <= 8 generate, in degrees 8..12, exactly
    the forms vanishing on the chords and on the twisted cubic C (dims 16, 40, 75, 122, 182),
    so their common zeros are the chords and C, and no other line.  The two septics alone
    fall short of the order-2 ideal by 6, 15, 26, 38 at d = 9..12.
    Scratch run heart2.py 16 4 2 (about 15 minutes) gives the same picture at N = 16: the forms of
    degree <= 20 generate exactly the forms vanishing on the 120 chords and to order 2 along
    C, at every degree 24..28 (868, 1090, 1339, 1616, 1922)."""
    N, D, e = 8, 4, 2
    I = {}
    for d in range(7, 13):
        p, I[d] = ideal_forms(N, D, e, d)
    gens8 = [(d, f) for d in (7, 8) for f in I[d]]
    gens7 = [(7, f) for f in I[7]]
    for d, want in zip(range(8, 13), (16, 40, 75, 122, 182)):
        assert curve_dims(N, D, I[d], 1) == want
        assert generated_dim(gens8, D, d, p) == want
    for d, gap in zip(range(9, 13), (6, 15, 26, 38)):
        assert curve_dims(N, D, I[d], 2) - generated_dim(gens7, D, d, p) == gap
    print("(8,4,2): forms of degree <= 8 cut out exactly the chords and the twisted cubic")


def slice_rank(N, D, e, s0, s1, p, xs, seed):
    """Slice of the arrangement by U = span(s0, s1, a - 1 random vectors), a = D - e: one point per
    e-subset E (kernel of the a x (a+1) matrix [H(u_i) sigma_E], H the a x (e+1) Hankel matrix of the
    syndromes on the window [N - D, N)).  Returns (#points, #distinct, #points on the line, degree d,
    rank of the degree-d monomials at the points), d least with C(a + d, a) >= C(N, e)."""
    a = D - e
    rng = np.random.default_rng(seed)
    U = [np.array(s0) % p, np.array(s1) % p] + [rng.integers(0, p, D) for _ in range(a - 1)]
    Hs = [np.array([[int(u[r + c]) for c in range(e + 1)] for r in range(a)], dtype=np.int64) for u in U]
    pts = []
    for E in combinations(range(N), e):
        sg = [1]
        for i in E:
            nxt = [0] * (len(sg) + 1)
            for c, v in enumerate(sg):
                nxt[c] = (nxt[c] - xs[i] * v) % p
                nxt[c + 1] = (nxt[c + 1] + v) % p
            sg = nxt
        sg = np.array(sg, dtype=np.int64)
        A = np.stack([(H @ sg) % p for H in Hs], axis=1)
        R = rref(A.copy(), p)
        piv = [int(np.nonzero(row)[0][0]) for row in R]
        free = [c for c in range(a + 1) if c not in piv]
        assert len(free) == 1
        t = np.zeros(a + 1, dtype=np.int64)
        t[free[0]] = 1
        for i, c in enumerate(piv):
            t[c] = (-R[i, free[0]]) % p
        pts.append(t)
    norm = {tuple((t * pow(int(t[np.nonzero(t)[0][0]]), p - 2, p)) % p) for t in pts}
    on_line = sum(1 for t in pts if all(t[2:] == 0))
    d = 0
    while comb(a + d, a) < comb(N, e):
        d += 1
    mons = list(cwr(range(a + 1), d))
    M = np.ones((len(pts), len(mons)), dtype=np.int64)
    for j, m in enumerate(mons):
        for i in m:
            M[:, j] = (M[:, j] * np.array([int(t[i]) for t in pts], dtype=np.int64)) % p
    return len(pts), len(norm), on_line, d, len(rref(M, p))


def claim_9():
    """Slice independence (note section 12).  The extremal lines of RS[mu_8, 4] at agreement 6 (7 close
    challenges at p = 17, 6 at p = 97; found by the Pluecker scan of section 8) have slices of 28
    distinct points in P^2 imposing independent conditions on sextics (rank 28), so every such line
    has at most d + 1 = 7 close challenges, attained at p = 17.  Random lines at (8,5,3) and (16,5,3)
    (list decoding): 56 points independent in degree 10, 560 points independent in degree 32."""
    lines = {17: ([0, 9, 9, 10], [8, 0, 3, 2], 7), 97: ([0, 59, 31, 8], [38, 0, 78, 53], 6)}
    for p, (u, v, want) in lines.items():
        w = next(w for w in (pow(g, (p - 1) // 8, p) for g in range(2, p)) if pow(w, 4, p) == p - 1)
        xs = [pow(w, i, p) for i in range(8)]
        for seed in (1, 2):
            n, distinct, on_line, d, rk = slice_rank(8, 4, 2, u, v, p, xs, seed)
            assert (n, distinct, on_line, d, rk) == (28, 28, want, 6, 28), (p, n, distinct, on_line, d, rk)
    rng = np.random.default_rng(9)
    for (N, D, e), (n_want, d_want) in {(8, 5, 3): (56, 10), (16, 5, 3): (560, 32)}.items():
        p, xs = setup(N)
        n, distinct, on_line, d, rk = slice_rank(N, D, e, rng.integers(0, p, D), rng.integers(0, p, D), p, xs, 3)
        assert (n, distinct, d, rk) == (n_want, n_want, d_want, n_want)
    print("slice independence: extremal lines at N = 8 (7 and 6 collinear points) and list-decoding slices")


def claim_10():
    """Closed forms at the prize (N = 2^20, rate 1/2, a = rung excess, e = D - a): the baseline degree of
    section 10 is D * C(N, e)^(1/a) and the slice degree of section 12 is (a / e_Euler) * C(N, e)^(1/a),
    both to within 0.03 bits at a = 4097, 8193, 9750, 16385; the slice degree fits under eps* p = 2^126.857
    first between a = 9100 and a = 9150."""
    from math import lgamma, log, log2

    def lc(n, k):
        if k == 0:
            return 0.0
        if n > 1e9 * max(k, 1):
            return k * log2(n) - lgamma(k + 1) / log(2)
        return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) / log(2)

    def lsum(v):
        m = max(v)
        return m + log2(sum(2 ** (x - m) for x in v))

    def bisect(ok):
        lo, hi = 0.0, 1000.0
        for _ in range(90):
            mid = (lo + hi) / 2
            if ok(mid):
                hi = mid
            else:
                lo = mid
        return hi

    N, D = 2 ** 20, 2 ** 19
    for a in (4097, 8193, 9750, 16385):
        e = D - a
        root = lc(N, e) / a
        base = bisect(lambda L: lc(D + 2 ** L - 1, D - 1) > lsum([lc(N, j) + lc(2 ** L - 1, j - 1) for j in range(e - 60, e + 1)]))
        sl = bisect(lambda L: lc(a + 2 ** L, a) >= lc(N, e))
        assert abs(base - root - log2(D)) < 0.03
        assert abs(sl - root - log2(a / 2.718281828)) < 0.03
    budget = 126.857
    assert bisect(lambda L: lc(9100 + 2 ** L, 9100) >= lc(N, D - 9100)) > budget
    assert bisect(lambda L: lc(9150 + 2 ** L, 9150) >= lc(N, D - 9150)) < budget
    print("closed forms: baseline = D C(N,e)^(1/a), slice = (a/e) C(N,e)^(1/a); slice threshold a in (9100, 9150]")


if __name__ == "__main__":
    claim_5()
    claim_3()
    claim_3b()
    claim_4()
    claim_1_and_2()
    p8, I8 = claim_6()
    claim_7(p8, I8)
    claim_8()
    claim_9()
    claim_10()
    print("all claims pass")
