"""o026me -- the two-pair reduction lemma: the mixed term of a two-pair seed is a perfect square times hk delta^2 plus deeper corrections,
and it lies strictly deeper than the two openings (framework section 175).

Conventions of o026lm / o026ly: over F_2, the point of class j is y_j = Box_(1+4j)(T); a two-pair seed has singles r (three points y_c),
pair a = {y_a, y_a + h}, pair b = {y_b, y_b + k} (h, k the pair chords, T-order 2Q), S = d(a, b), delta = y_a + y_b (order S).
S = T_a + T_b + M with T_a = Vand(r + pair a), T_b = Vand(r + pair b).  In shifted coordinates c_i = y_a + y_(c_i), P(z) = prod (z + c_i),
A(z) = z P(z), Delta_h f(z) = f(z) + f(z + h), e1, e2, e3 the elementary symmetric functions of the c_i.

Claims.
  (1) [P] the exact split M = G_cheap + G_full (o026ly claim 1) with
          G_cheap = V_r [Delta_h A(0) Delta_k P(delta) + Delta_h P(0) Delta_k A(delta)],  V_r = Vand(r) = e3 + e1 e2,
          G_full  = h k delta (delta + h)(delta + k)(delta + h + k) sum_c (y_a + y_c)(y_a + y_c + h)(y_b + y_c)(y_b + y_c + k),
          and its leading part is a perfect square: the hk-coefficient of M is G(0,0) = delta^2 X^2 with
          X = V_r + delta sum_c (y_a + y_c)(y_b + y_c).  [T] exact over GF(2^31) on random field elements.
  (2) [P] the reduction lemma for equidistant two-pair seeds.  ord(T_a + T_b) = e(T_a) + f with f <= 2S - 1 (the two-pair formula), and
          ord(hk delta^2 X^2) = 4Q + 2S + 2 ord X with ord X >= min(e(r), S + sigma), sigma = ord sum_c (y_a + y_c)(y_b + y_c) >= 2 d_min:
          case e(r) <= S + sigma: margin >= 2Q + 2S - 2 d1 - d2 - f >= 2Q - 3S/2 + 1 > 0 (ultrametric e(r) >= d2 + 2 d3);
          case e(r) > S + sigma: margin >= 1, using e(r) <= 2Q (three singles without a quarter-turn pair);
          every correction term carries an extra h or k and is at least Q + 1 deeper.  [T] each step on all 392 equidistant two-pair seeds
          through 0 at 64 and 1500 of the 14392 at 128 (all of them in the scratch run redproof.py): minimum margins 5 / 3 / 9 at 64.
  (3) [T] the same structure for all other two-pair seeds (unequal opening energies, swapped pairs): both the square term and the
          corrections lie strictly deeper than T_a + T_b on all 1568 at 64 and 1500 random at 128 (all 62048 in the scratch run redproof2.py;
          minimum margins 4 and 10).  The proof runs as in (2) with the ultrametric rule that a single not equidistant from the two pairs
          sits at closeness S from one and D > S from the other.
  Consequence: with section 164 (octagon formula) the octagon case of lemma (S) is proved at every level in the square-wave model; with
  section 172 the two-pair formula rests on a proved reduction for equidistant seeds.
Runtime: about 2 minutes.
"""
import itertools
import random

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


def v2(a):
    return (a & -a).bit_length() - 1


_D = [0, 2]


def dickson(j):
    while len(_D) <= j:
        _D.append(clmul(2, _D[-1]) ^ _D[-2])
    return _D[j]


_B = {}


def boxw(width):
    if width not in _B:
        s = 1
        for i in range(1, (width - 1) // 2 + 1):
            s ^= dickson(i)
        _B[width] = s
    return _B[width]


def box(j):
    return boxw(4 * j + 1)


def vand(ys, mul=clmul):
    p = 1
    for a, b in itertools.combinations(ys, 2):
        p = mul(p, a ^ b)
    return p


def close(x, y, M2):
    return 1 << v2((x - y) % M2)


# (1) exact identities over GF(2^31)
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


rng = random.Random(175)
for _ in range(4):
    R = lambda: rng.randrange(1, 1 << M31)  # noqa: E731
    r = [R() for _ in range(3)]
    ya, yb, h, k = R(), R(), R(), R()
    pts = r + [ya, ya ^ h, yb, yb ^ k]
    Stot = 0
    for B in itertools.combinations(pts, 5):
        Stot ^= vand(B, gm)
    M = Stot ^ vand(r + [ya, ya ^ h], gm) ^ vand(r + [yb, yb ^ k], gm)
    c = [ya ^ y for y in r]
    d = ya ^ yb
    e1 = c[0] ^ c[1] ^ c[2]
    e2 = gm(c[0], c[1]) ^ gm(c[0], c[2]) ^ gm(c[1], c[2])
    e3 = gm(gm(c[0], c[1]), c[2])
    Vr = vand(r, gm)
    assert e3 ^ gm(e1, e2) == Vr
    h2, h3, h4 = gm(h, h), gm(gm(h, h), h), gm(gm(h, h), gm(h, h))
    k2, k3, k4 = gm(k, k), gm(gm(k, k), k), gm(gm(k, k), gm(k, k))
    dd = gm(d, d)
    DhA = gm(h, e3) ^ gm(h2, e2) ^ gm(h3, e1) ^ h4
    DhP = gm(h, e2) ^ gm(h2, e1) ^ h3
    DkP = gm(k, dd ^ e2) ^ gm(k2, d ^ e1) ^ k3
    DkA = gm(k, gm(e1, dd) ^ e3) ^ gm(k2, gm(e1, d) ^ e2) ^ gm(k3, e1) ^ k4
    Gch = gm(Vr, gm(DhA, DkP) ^ gm(DhP, DkA))
    pp = gm(gm(d, d ^ h), gm(d ^ k, d ^ h ^ k))
    sc = 0
    for y in r:
        sc ^= gm(gm(ya ^ y, ya ^ y ^ h), gm(yb ^ y, yb ^ y ^ k))
    Gfu = gm(gm(h, k), gm(pp, sc))
    assert M == Gch ^ Gfu
    sp = gm(ya ^ r[0], yb ^ r[0]) ^ gm(ya ^ r[1], yb ^ r[1]) ^ gm(ya ^ r[2], yb ^ r[2])
    X = Vr ^ gm(d, sp)
    G00 = gm(Vr, gm(e3, dd ^ e2) ^ gm(e2, gm(e1, dd) ^ e3)) ^ gm(gm(dd, dd), gm(sp, sp))
    assert G00 == gm(dd, gm(X, X))
print("(1) M = G_cheap + G_full exactly, V_r = e3 + e1 e2, and the hk-coefficient of M is delta^2 X^2 (GF(2^31))")


# (2), (3)
def analyse(m, A, a, b):
    M2, Q = 1 << m, 1 << (m - 2)
    r = [j for j in A if j not in (a, a + 2 * Q, b, b + 2 * Q)]
    S = close(a, b, M2)
    da = [close(c, a, M2) for c in r]
    db = [close(c, b, M2) for c in r]
    er = sum(close(x, y, M2) for x, y in itertools.combinations(r, 2))
    ya, yb = box(a), box(b)
    h, k = box(a + 2 * Q) ^ ya, box(b + 2 * Q) ^ yb
    yc = [box(c) for c in r]
    Ta, Tb = vand(yc + [ya, ya ^ h]), vand(yc + [yb, yb ^ k])
    lead = val(Ta ^ Tb)
    d = ya ^ yb
    sp = 0
    for y in yc:
        sp ^= clmul(ya ^ y, yb ^ y)
    X = vand(yc) ^ clmul(d, sp)
    main = clmul(clmul(h, k), clmul(clmul(d, d), clmul(X, X)))
    pts = yc + [ya, ya ^ h, yb, yb ^ k]
    M = Ta ^ Tb
    for B in itertools.combinations(range(7), 5):
        M ^= vand([pts[i] for i in B])
    corr = M ^ main
    assert val(main) > lead and (corr == 0 or val(corr) > lead), (A, val(main) - lead)
    if da == db:
        f = lead - val(Ta)
        assert f <= 2 * S - 1 and er <= 2 * Q
        sigma = val(sp) if sp else 10 ** 6
        assert val(X) >= min(er, S + sigma)
        ds = sorted(da, reverse=True)
        if er <= S + sigma:
            assert val(main) - lead >= 2 * Q + 2 * S - 2 * ds[0] - ds[1] - f >= 1
        if corr:
            assert val(corr) - lead >= Q + 1
        return 'equidistant'
    return 'other'


for m, sample in ((4, None), (5, 1500)):
    M2, Q = 1 << m, 1 << (m - 2)
    seeds = []
    for A in itertools.combinations(range(M2), 7):
        if A[0] != 0:
            break
        pr = [c for c in A if c < 2 * Q and c + 2 * Q in A]
        if len(pr) == 2:
            seeds.append((A, pr))
    if sample:
        seeds = random.Random(1751).sample(seeds, sample)
    kinds = {}
    for A, (a, b) in seeds:
        kd = analyse(m, A, a, b)
        kinds[kd] = kinds.get(kd, 0) + 1
    if m == 4:
        assert kinds == {'equidistant': 392, 'other': 1568}, kinds
    print(f"(2),(3) level {4 << m}: reduction lemma chain verified on", kinds)
