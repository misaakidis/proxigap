"""o026kw -- the anatomy of the deepest accident in the square-wave model: every point splits into Frobenius halves (the radix-2 split of the
square pulse), the cross term of a quad is the product of its side cosines and the boxcar at the mean of its diagonal, and the octagon's cap
w - 1 is the mirror's Frobenius defect in that cross term times the derivative along the quad (framework section 159).

Conventions of o026kq: over F_2, T = x + 1/x, D_j(T) = x^j + x^-j (Dickson), Box_w(T) = sum_{|i| <= (w-1)/2} x^i for odd w (the spectrum of the
centred square pulse of width w), the point of class j is Box_(1+4j), S = s_4321 of the seven points, e_min the least committee T-order,
skT = ord_T S - e_min (skeleton = 4 skT).  Bit expansion Box_(1+4j) = sum_{i subset j} a_i.

Claims.
  (1) [P] the Frobenius split of every point: Box_(1+4j) = Box_(2j+1)^2 + T (D_j/T)^2 (even samples of the pulse give the boxcar of half width,
          odd samples the class cosine).  For j = 2j' it is the dilation identity Box_(1+8j') = Box_(1+4j')^2 + D_(j')^4/T.  On bit coefficients:
          a_(2i) = a_i^2 + T^(2i-1) D_i^2.  [T] for j < 120 and i < 64.
  (2) [P] the cross term of a quad {p, p+e1, p+e2, p+e1+e2}: Box_(1+4p) + Box_(1+4(p+e1)) + Box_(1+4(p+e2)) + Box_(1+4(p+e1+e2))
          = D_e1 D_e2 Box_(4p+2e1+2e2+1), the two side cosines times the boxcar at the mean of the diagonal; T-order 2^v2(e1) + 2^v2(e2) = w.
          Its T-half is eps_T = D_e1 D_e2 D_(s/2)^2 / T (s = 2p + e1 + e2 even), of order w - 1 + 2^v2(s).
  (3) [T] knockout: on the deepest class sets at 64 and 128 (skT = 11, 23 = 3 2^(m-2) - 1), removing the T-half of the octagon's cross coefficient
          a_(3Q) (Q = 2^(m-2)) raises skT to 12, 14, 16 at 64 and 26, 24, 24 at 128; removing it from a_Q, a_(2Q) or a_(3Q/2) changes nothing.
  (4) [T] the anatomy: with q the quad's fourth point and S as a polynomial of degree <= 4 in y_q, F_0 = S with eps_T removed from y_q and
          F_1 = dS/dy_q: ord F_1 = e_min - 2^a (2^a the smaller side level), ord eps_T = w - 1 + 2^a, so F_1 eps_T sits at exactly e_min + w - 1,
          while ord F_0 >= e_min + w and ord (S - F_0) = e_min + w - 1: the skeleton is the defect term.  Five deepest class sets at 64 and 128.
  (5) [T] level 256, all 34220 class sets through the top ball {0, 16, 32, 48}: skT 32, 40, 44, 47 on 28060, 1536, 2048, 2576; the maximum
          47 = 3 2^(m-2) - 1 (skeleton 188 = 3n/4 - 4) is below the first carry 48, so by o026kq claim 1 these are true skeletons.
Runtime: about 2 minutes.
"""
import collections
import itertools

W = 1 << 10
MASK = (1 << W) - 1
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


def v2(a):
    return (a & -a).bit_length() - 1


_D = [0, 2]


def dickson(j):
    while len(_D) <= j:
        _D.append(clmul(2, _D[-1]) ^ _D[-2])
    return _D[j]


def boxw(width):
    s = 1
    for i in range(1, (width - 1) // 2 + 1):
        s ^= dickson(i)
    return s


def box(j):
    return boxw(4 * j + 1)


def committee_skeleton(vals, w, r=5):
    N = len(vals)
    unit, dep = {}, {}
    for i, j in itertools.combinations(range(N), 2):
        c = vals[i] ^ vals[j]
        dep[i, j] = val(c)
        unit[i, j] = c >> dep[i, j]
    terms = [(sum(dep[p] for p in itertools.combinations(B, 2)), B) for B in itertools.combinations(range(N), r)]
    f = min(t[0] for t in terms)
    s = 0
    for D, B in terms:
        sh = D - f
        if sh >= w:
            continue
        p = 1
        for q in itertools.combinations(B, 2):
            p = clmul(p, unit[q] & ((1 << (w - sh)) - 1), w - sh)
        s ^= p << sh
    s &= (1 << w) - 1
    return val(s) if s else None


def S_full(vals):
    s = 0
    for B in itertools.combinations(range(len(vals)), 5):
        p = 1
        for i, j in itertools.combinations(B, 2):
            p = clmul(p, vals[i] ^ vals[j])
        s ^= p
    return s


def emin(vals):
    return min(sum(val(vals[i] ^ vals[j]) for i, j in itertools.combinations(B, 2)) for B in itertools.combinations(range(len(vals)), 5))


def dS(vals, q):
    s = 0
    for B in itertools.combinations(range(len(vals)), 5):
        if q in B:
            for c in B:
                if c != q:
                    p = 1
                    for i, j in itertools.combinations(B, 2):
                        if {i, j} != {q, c}:
                            p = clmul(p, vals[i] ^ vals[j])
                    s ^= p
    return s


# (1) Frobenius split, dilation identity, bit-coefficient recursion
for j in range(120):
    A, D = boxw(2 * j + 1), dickson(j)
    assert box(j) == clmul(A, A) ^ (clmul(D, D) >> 1), j
    if j % 2 == 0:
        D2 = dickson(j // 2)
        assert box(j) == clmul(box(j // 2), box(j // 2)) ^ (clmul(clmul(D2, D2), clmul(D2, D2)) >> 1), j
BX = [box(j) for j in range(128)]
a = []
for i in range(128):
    s = 0
    for j in range(i + 1):
        if j & i == j:
            s ^= BX[j]
    a.append(s)
for i in range(1, 64):
    D = dickson(i)
    assert a[2 * i] == clmul(a[i], a[i]) ^ ((clmul(D, D) << (2 * i - 1)) & MASK), i
print("(1) Box_(1+4j) = Box_(2j+1)^2 + T (D_j/T)^2 (j < 120); dilation identity; a_(2i) = a_i^2 + T^(2i-1) D_i^2 (i < 64)")

# (2) cross term of a quad and its T-half
for p, e1, e2 in [(0, 1, 2), (3, 2, 8), (5, 4, 8), (1, 3, 4), (7, 6, 16), (2, 5, 12), (0, 4, 8), (0, 8, 16)]:
    cross = box(p) ^ box(p + e1) ^ box(p + e2) ^ box(p + e1 + e2)
    assert cross == clmul(clmul(dickson(e1), dickson(e2)), boxw(4 * p + 2 * e1 + 2 * e2 + 1)), (p, e1, e2)
    assert val(cross) == (1 << v2(e1)) + (1 << v2(e2))
    s = 2 * p + e1 + e2
    if s % 2 == 0:
        Ds = dickson(s // 2)
        epsT = clmul(clmul(dickson(e1), dickson(e2)), clmul(Ds, Ds)) >> 1
        assert val(epsT) == (1 << v2(e1)) + (1 << v2(e2)) - 1 + (1 << v2(s)), (p, e1, e2)
print("(2) cross term = D_e1 D_e2 Box_(4p+2e1+2e2+1), order w; its T-half has order w - 1 + 2^v2(2p+e1+e2)")


# (3) knockout of the T-half of a bit coefficient
def points_from(coeffs, M2):
    out = []
    for j in range(M2):
        s = 0
        for i in range(M2):
            if i & j == i:
                s ^= coeffs[i]
        out.append(s)
    return out


deep = {4: [(0, 1, 2, 3, 4, 8, 12), (0, 1, 2, 4, 5, 8, 12), (0, 4, 8, 12, 13, 14, 15)],
        5: [(0, 8, 16, 24, 28, 29, 31), (0, 2, 4, 6, 8, 16, 24), (0, 8, 16, 24, 27, 28, 31)]}
expect = {(4, 'base'): [11, 11, 11], (5, 'base'): [23, 23, 23], (4, 12): [12, 14, 16], (5, 24): [26, 24, 24]}
for m in (4, 5):
    M2, Q = 1 << m, 1 << (m - 2)
    co = a[:M2]
    got = [committee_skeleton([points_from(co, M2)[j] for j in cl], 120) for cl in deep[m]]
    assert got == expect[m, 'base'], got
    for idx in (Q, 2 * Q, 3 * Q, 3 * Q // 2):
        c2 = list(co)
        c2[idx] = clmul(co[idx // 2], co[idx // 2])
        P = points_from(c2, M2)
        got = [committee_skeleton([P[j] for j in cl], 120) for cl in deep[m]]
        assert got == (expect[m, 3 * Q] if idx == 3 * Q else expect[m, 'base']), (m, idx, got)
print("(3) knockout: dropping the T-half of a_(3Q) breaks the cap (12,14,16 at 64; 26,24,24 at 128); a_Q, a_2Q, a_(3Q/2) are inert")

# (4) the anatomy on the deepest class sets
for m, cl, quad in [(4, (0, 1, 2, 3, 4, 8, 12), (0, 4, 8, 12)), (4, (0, 1, 2, 4, 5, 8, 12), (0, 4, 8, 12)),
                    (4, (0, 4, 8, 12, 13, 14, 15), (0, 4, 8, 12)), (5, (0, 8, 16, 24, 28, 29, 31), (0, 8, 16, 24)),
                    (5, (0, 2, 4, 6, 8, 16, 24), (0, 8, 16, 24))]:
    vals = [BX[j] for j in cl]
    em, q = emin(vals), cl.index(quad[3])
    p, e1, e2 = quad[0], quad[1] - quad[0], quad[2] - quad[0]
    w, sa = (1 << v2(e1)) + (1 << v2(e2)), 1 << min(v2(e1), v2(e2))
    s = 2 * p + e1 + e2
    Ds = dickson(s // 2)
    epsT = clmul(clmul(dickson(e1), dickson(e2)), clmul(Ds, Ds)) >> 1
    S = S_full(vals)
    v0 = list(vals)
    v0[q] ^= epsT
    F0 = S_full(v0)
    assert val(dS(vals, q)) == em - sa
    assert val(epsT) == w - 1 + sa
    assert val(S) == em + w - 1 and val(S ^ F0) == em + w - 1 and val(F0) >= em + w, (cl, val(S) - em, val(F0) - em)
print("(4) ord dS/dy_q = e_min - 2^a, ord eps_T = w - 1 + 2^a, ord(S - F_0) = e_min + w - 1 = ord S, ord F_0 >= e_min + w on five deepest sets")

# (5) level 256 through the top ball
B6 = [box(j) for j in range(64)]
ball = [0, 16, 32, 48]
d6 = collections.Counter()
for extra in itertools.combinations([j for j in range(64) if j not in ball], 3):
    d6[committee_skeleton([B6[j] for j in sorted(ball + list(extra))], 54)] += 1
assert dict(d6) == {32: 28060, 40: 1536, 44: 2048, 47: 2576}, d6
print("(5) level 256 through the top ball:", dict(sorted(d6.items())), "(T-units); maximum 47 = 3 2^(m-2) - 1, skeleton 188 = 3n/4 - 4")
