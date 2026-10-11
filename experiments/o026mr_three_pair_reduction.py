"""o026mr -- the three-pair reduction: the triple mixed term of a three-pair seven-point seed begins at degree four in the pair chords, with a
closed-form square leading coefficient (framework section 185).

Setting (char 2): one single y_s and three pairs {y_a, y_a + h_a}, {y_b, y_b + h_b}, {y_c, y_c + h_c}; S = s_4321 of the seven points;
the lead is the sum of the three two-pair openings Vand(s + P_a + P_b) + Vand(s + P_a + P_c) + Vand(s + P_b + P_c); M_abc = S - lead is the
triple mixed term (inclusion-exclusion; the one-pair openings vanish, three points), divisible by h_a h_b h_c.

Claims.
  (1) [P] (exact over GF(2^31), truncated nilpotents e_i^3 = 0): the h_a h_b h_c coefficient of M_abc is 0, and the degree-four coefficients are
          perfect squares in closed form, C_211 = (y_b + y_c)^2 Sigma^4, C_121 = (y_a + y_c)^2 Sigma^4, C_112 = (y_a + y_b)^2 Sigma^4, with
          Sigma = y_s + y_a + y_b + y_c.  So
          M_abc = h_a h_b h_c Sigma^4 [h_a (y_b + y_c)^2 + h_b (y_a + y_c)^2 + h_c (y_a + y_b)^2] + (terms of degree >= 5 in the h).
          Each coefficient is a square polynomial (formal derivatives through a fourth nilpotent vanish), as in sections 175 and 183.
  (2) [T] square-model margins: the leading term lies at least 9 deeper than the lead on all 245 three-pair seeds through 0 at 64, and at least
          17 deeper on 300 random three-pair seeds at 128; the remaining terms at least 17 and 33 deeper.
  Consequence: link (D) for three pairs at seven points holds on all data with the same square structure as two pairs; a written bound needs the
  closeness-tree case analysis of the section 181 addendum for the factor 6Q + 4 ord Sigma + ord[...] against the openings.
Runtime: about 10 seconds.
"""
import itertools
import random

M31, POLY = 31, (1 << 31) | (1 << 3) | 1


def gm(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> M31:
            a ^= POLY
    return r


CAP = (2, 2, 2, 1)
Z = (0, 0, 0, 0)


def tmul(A, B):
    out = {}
    for k1, v1 in A.items():
        for k2, v2 in B.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            if any(k[i] > CAP[i] for i in range(4)):
                continue
            out[k] = out.get(k, 0) ^ gm(v1, v2)
    return {k: v for k, v in out.items() if v}


def tadd(A, B):
    out = dict(A)
    for k, v in B.items():
        out[k] = out.get(k, 0) ^ v
    return {k: v for k, v in out.items() if v}


def const(c):
    return {Z: c}


def eps(i):
    k = [0, 0, 0, 0]
    k[i] = 1
    return {tuple(k): 1}


def tvand(pts):
    p = const(1)
    for x, y in itertools.combinations(pts, 2):
        p = tmul(p, tadd(x, y))
    return p


def mixed(ys, ya, yb, yc, pert=None):
    base = {'s': ys, 'a': ya, 'b': yb, 'c': yc}
    P = {k: (tadd(const(v), eps(3)) if pert == k else const(v)) for k, v in base.items()}
    pts = [P['s'], P['a'], tadd(P['a'], eps(0)), P['b'], tadd(P['b'], eps(1)), P['c'], tadd(P['c'], eps(2))]
    S = {}
    for B in itertools.combinations(pts, 5):
        S = tadd(S, tvand(B))
    names = 'abc'
    for i, j in ((0, 1), (0, 2), (1, 2)):
        sel = [P['s']]
        for t in (i, j):
            sel += [P[names[t]], tadd(P[names[t]], eps(t))]
        S = tadd(S, tvand(sel))
    return S


rng = random.Random(185)
for _ in range(3):
    ys, ya, yb, yc = (rng.randrange(1, 1 << M31) for _ in range(4))
    M = mixed(ys, ya, yb, yc)
    sg = ys ^ ya ^ yb ^ yc
    s4 = gm(gm(sg, sg), gm(sg, sg))
    sq = lambda t: gm(t, t)  # noqa: E731
    assert M.get((1, 1, 1, 0), 0) == 0
    assert M.get((2, 1, 1, 0), 0) == gm(sq(yb ^ yc), s4)
    assert M.get((1, 2, 1, 0), 0) == gm(sq(ya ^ yc), s4)
    assert M.get((1, 1, 2, 0), 0) == gm(sq(ya ^ yb), s4)
    assert all(min(k[:3]) >= 1 for k in M if k[3] == 0)
    for pt in 'sabc':
        Mp = mixed(ys, ya, yb, yc, pert=pt)
        for k in ((2, 1, 1), (1, 2, 1), (1, 1, 2)):
            assert Mp.get(k + (1,), 0) == 0
print("(1) C_111 = 0, C_211 = (y_b+y_c)^2 Sigma^4 and permutations, all square polynomials (GF(2^31))")

# (2) square-model margins
W = 1 << 9
LANE = 8
_SPREAD = str.maketrans({'0': '0' * LANE, '1': '0' * (LANE - 1) + '1'})


def clmul(a, b, w=W):
    if not a or not b:
        return 0
    p = int(bin(a)[2:].translate(_SPREAD), 2) * int(bin(b)[2:].translate(_SPREAD), 2)
    s = bin(p)[2:]
    s = '0' * ((-len(s)) % LANE) + s
    return int(s[LANE - 1::LANE], 2) & ((1 << w) - 1)


def val(a):
    return (a & -a).bit_length() - 1 if a else None


_D = [0, 2]


def dickson(j):
    while len(_D) <= j:
        _D.append(clmul(2, _D[-1]) ^ _D[-2])
    return _D[j]


_B = {}


def box(j):
    w = 4 * j + 1
    if w not in _B:
        s = 1
        for i in range(1, (w - 1) // 2 + 1):
            s ^= dickson(i)
        _B[w] = s
    return _B[w]


def vand(ys):
    p = 1
    for a, b in itertools.combinations(ys, 2):
        p = clmul(p, a ^ b)
    return p


for m, sample, need_main, need_rest in ((4, None, 9, 17), (5, 300, 17, 33)):
    M2, Q = 1 << m, 1 << (m - 2)
    sets = []
    for A in itertools.combinations(range(M2), 7):
        if A[0] != 0:
            break
        pr = [c for c in A if c < 2 * Q and c + 2 * Q in A]
        if len(pr) == 3:
            sets.append((A, pr))
    if sample:
        sets = random.Random(1851).sample(sets, sample)
    wm = wr = 99
    for A, (a, b, c) in sets:
        s = [j for j in A if j not in (a, a + 2 * Q, b, b + 2 * Q, c, c + 2 * Q)][0]
        y = {j: box(j) for j in A}
        ha, hb, hc = y[a + 2 * Q] ^ y[a], y[b + 2 * Q] ^ y[b], y[c + 2 * Q] ^ y[c]
        lead = 0
        for P1, P2 in ((a, b), (a, c), (b, c)):
            lead ^= vand([y[s], y[P1], y[P1 + 2 * Q], y[P2], y[P2 + 2 * Q]])
        tot = 0
        for B in itertools.combinations([y[j] for j in A], 5):
            tot ^= vand(B)
        Mabc = tot ^ lead
        sg = y[s] ^ y[a] ^ y[b] ^ y[c]
        sq = lambda t: clmul(t, t)  # noqa: E731
        br = clmul(ha, sq(y[b] ^ y[c])) ^ clmul(hb, sq(y[a] ^ y[c])) ^ clmul(hc, sq(y[a] ^ y[b]))
        main = clmul(clmul(clmul(ha, hb), hc), clmul(sq(sq(sg)), br))
        rest = Mabc ^ main
        assert val(main) - val(lead) >= need_main and (rest == 0 or val(rest) - val(lead) >= need_rest), A
        wm = min(wm, val(main) - val(lead))
        wr = min(wr, (val(rest) - val(lead)) if rest else 99)
    print(f"(2) level {4 << m}: {len(sets)} three-pair seeds; leading term >= {wm} deeper than the lead, remaining terms >= {wr}")
