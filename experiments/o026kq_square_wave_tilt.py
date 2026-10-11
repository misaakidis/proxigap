"""o026kq -- the square-wave model of lemma (S): below three quarters of a turn the committee sum is carry-free; in characteristic 2 it is
one staircase Schur polynomial of boxcar spectra; the deepest accidents sit on the heaviest additive parallelogram (framework section 154).

Conventions of o026jn: N = 7 chiral points x_c = zeta^(k_c), k_c = 1 + 4 j_c (j_c the class), S_1 = sum over 5-committees B of Vand(eta_B),
floor 20 + E_min, skeleton = v(S_1) - 20 - E_min.  The square-wave (carry-free) model: x = 1 + pi over F_2, so x^e = sum_{s subset e} pi^s
exactly (Lucas: a product of Rademacher square waves), with the same integer exponents k_c.

Claims.
  (1) [P] the carry lemma.  For Delta = 2^v a (a odd, 2 <= 2^v <= n/2) the unit (zeta^Delta - 1)/(zeta - 1)^(2^v) of Z[zeta] and its square-wave
          model (x^Delta + 1)/pi^(2^v) have the same first n - 2^(v-1) pi-digits and differ at digit n - 2^(v-1): the only carry is
          C(2^v, 2^(v-1)) pi^(-2^(v-1)).  Checked for every v at n = 64, 128 and a = 1, 3, 5, 7.
      Hence, committee by committee, Vand(eta_B)/pi^(20+E(B)) agrees with its model to relative depth n - 2^(v_B - 1) >= 3n/4 (v_B the deepest
          chord of B; the quarter-turn pair is the deepest possible), so S_1/pi^floor = S_1-flat/pi^floor mod pi^(3n/4): the skeleton equals the
          model's skeleton whenever that is < 3n/4.  [T] agreement on the three equality classes and 12 random class sets at 64, 2 at 128.
  (2) [P] in characteristic 2 the committee sum is one Schur polynomial: sum_{|B|=5} prod_{i<j in B} (y_i + y_j) = s_(4,3,2,1)(y_1..y_N) for
          every N with N - 5 even (all odd N), and for N = 7 also = Vand(y) * sum_a y_a / omega'(y_a)^2 (the divided difference of the additive map
          sqrt at the nodes y^2).  [T] in GF(2^31): true for N = 5, 7, 9, 11, false for N = 6, 8.
  (3) [P] every point is a boxcar spectrum.  Over F_2, x^k + x^-k = T * Box_k(x)^2 with T = x + 1/x and Box_k = sum_{|i| <= (k-1)/2} x^i the
          spectrum of the centred square pulse of width k (the Dirichlet kernel, a polynomial in T).  So S_1-flat = T^10 s_4321(Box)^2, v_pi = 20 +
          4 ord_T s_4321(Box), and skeleton = 4 (ord_T s_4321(Box_(k_c)) - e_min) with e(B) = sum_pairs 2^v2(j_c - j_d) = E(B)/4.  The chord
          Box_k + Box_k' has T-order exactly 2^v2(j - j'), and the bit expansion Box_(1+4j) = sum_{i subset j} a_i has ord_T a_i = i exactly.
          [T] identity for j < 64, chord orders for j, j' < 64, a_i for i < 64.
  (4) [T] + (1) the exact skeleton census at level 64, all 11440 class sets, from the square-wave model: skeleton 0, 8, 16, 24, 32, 36, 44 on
          3584, 1536, 3456, 1344, 560, 512, 448 class sets; every value is < 3n/4 = 48, so by (1) this is the census of the true skeleton (lemma (S)
          at 64 by a second route).  The 448 class sets at 44 = n - 20 all contain a full ball {c, c+4, c+8, c+12}.  Replacing Box_(1+4j) by the
          pure character (1+T)^j (the points alone, without their mirrors) gives the same skeleton on all 10480 class sets with skeleton <= 32 and a
          strictly deeper (or vanishing to the truncation) one on the 960 class sets at 36 and 44.
  (5) [T] level 128, all 3276 class sets containing the ball {0, 8, 16, 24}: skeleton 64, 80, 92 on 2172, 512, 592; the maximum 92 = 3n/4 - 4 is
          four ticks below the first carry 96.
  (6) [P] the F_2-linear model vanishes on an affine 3-space minus a point: if y = V minus {p} for an F_2-subspace V of dimension 3, then
          omega'(y_a) = c_0/(y_a + p) (c_0 the linear coefficient of the subspace polynomial), and sum_a y_a (y_a + p)^2 = sum_V (y^3 + p^2 y) = 0 by
          Reed-Muller duality, so S_1 = 0.  [T] in GF(2^31): zero on affine 3-spaces minus a point, nonzero for one affine plane plus three points
          and for two planes with different directions through one point.
  (7) [T] the parallelogram law at 64: with w(A) = max over additive parallelograms {p, p + e1, p + e2, p + e1 + e2} in the class set of
          2^v2(e1) + 2^v2(e2), ord_T s_4321(Box) - e_min <= w(A) - 1 on every class set containing the class 0 (all translation classes), with
          equality attained for w = 10 and w = 12; at 128 (o026kq scratch sample, 3000 random class sets) a generic term up to 2^(m-1) - 2 = 14
          also occurs, conjecturally skeleton <= max(4w - 4, n/2 - 8) (framework section 154).
Runtime: about 2 minutes.
"""
import collections
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import coords, energy  # noqa: E402

# ---------------------------------------------------------------- characteristic-2 power series as Python ints (bit i = coefficient)
LANE = 8
_SPREAD = str.maketrans({'0': '0' * LANE, '1': '0' * (LANE - 1) + '1'})


def clmul(a, b, W):
    if not a or not b:
        return 0
    p = int(bin(a)[2:].translate(_SPREAD), 2) * int(bin(b)[2:].translate(_SPREAD), 2)
    s = bin(p)[2:]
    s = '0' * ((-len(s)) % LANE) + s
    return int(s[LANE - 1::LANE], 2) & ((1 << W) - 1)


def val(a):
    return (a & -a).bit_length() - 1 if a else None


def v2(a):
    return (a & -a).bit_length() - 1


def lucas(e, L):
    """(1 + pi)^e mod pi^L for e >= 0 (sum over submasks of e)."""
    r, s = 0, e
    while True:
        if s < L:
            r |= 1 << s
        if s == 0:
            return r
        s = (s - 1) & e


def box_T(j, W):
    """Box_(1+4j) as a polynomial in T over F_2, mod T^W: 1 + sum_{i=1}^{2j} D_i(T), Dickson D_(i+1) = T D_i + D_(i-1)."""
    Dm, D, s = 0, 2, 1
    for _ in range(2 * j):
        s ^= D
        Dm, D = D, clmul(2, D, W) ^ Dm
    return s


def committee_skeleton(vals, W, r=5):
    """min over B of ord Vand(vals_B) subtracted from ord of the committee sum (units truncated to W); None if >= W."""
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
        if sh >= W:
            continue
        p = 1
        for q in itertools.combinations(B, 2):
            p = clmul(p, unit[q] & ((1 << (W - sh)) - 1), W - sh)
        s ^= p << sh
    s &= (1 << W) - 1
    return val(s) if s else None


# ---------------------------------------------------------------- claim 1: the carry lemma and agreement with the true skeleton
def div_x_minus_1(a):
    n = len(a)
    t = sum(a[1:]) - a[0]
    assert t % 2 == 0
    b = [t // 2]
    for i in range(1, n):
        b.append(b[-1] - a[i])
    return b


def pi_digits(a, D):
    """element of Z[zeta] (power basis, length n) mod 2, rewritten in pi = zeta - 1: first D digits."""
    out = 0
    for j in range(D):
        if sum(a[e] * C.B[e][j] for e in range(j, len(a))) & 1:
            out |= 1 << j
    return out


for n in (64, 128):
    C = Cyc(n)
    for v in range(1, n.bit_length() - 1):
        for a in (1, 3, 5, 7):
            Delta = (1 << v) * a
            u = C.sub(C.mono(Delta), C.mono(0))
            for _ in range(1 << v):
                u = div_x_minus_1(u)
            flat = (lucas(Delta, 2 * n) ^ 1) >> (1 << v)
            dig = pi_digits(u, n)
            first = val(dig ^ (flat & ((1 << n) - 1)))
            assert first == n - (1 << (v - 1)), (n, v, a, first)
print("(1) carry lemma: the chord unit at level 2^v agrees with its square-wave model to exactly n - 2^(v-1) digits (n = 64, 128)")


def eta_flat(k, L):
    return lucas(k % L, L) ^ lucas((-k) % L, L)


def skeleton_true(C, ks):
    eta, _ = coords(C, ks)
    s = [0] * C.n
    for B in itertools.combinations(range(len(ks)), 5):
        r = C.mono(0)
        for i, j in itertools.combinations(B, 2):
            r = C.mul(r, C.sub(eta[i], eta[j]))
        s = C.add(s, r)
    return C.val(s) - 20 - min(energy(S, C.n) for S in itertools.combinations(ks, 5))


def skeleton_flat(ks, n):
    W = 3 * n // 4 + 8
    return committee_skeleton([eta_flat(k, 1 << 12) for k in ks], W)


rng = random.Random(154)
tests = [(64, [1, 5, 9, 13, 17, 33, 49]), (64, [1, 5, 9, 17, 21, 33, 49]), (64, [1, 5, 9, 17, 33, 37, 49])]
tests += [(64, [1 + 4 * j for j in rng.sample(range(16), 7)]) for _ in range(12)]
tests += [(128, [1 + 4 * j for j in rng.sample(range(32), 7)]) for _ in range(2)]
for n, ks in tests:
    st, sf = skeleton_true(Cyc(n), ks), skeleton_flat(ks, n)
    assert sf is not None and sf < 3 * n // 4 and st == sf, (n, ks, st, sf)
print("(1) true skeleton = square-wave skeleton on", len(tests), "class sets (equality classes at 64 included)")

# ---------------------------------------------------------------- claim 2: the Schur identity over F_2 (GF(2^31))
M31, POLY = 31, (1 << 31) | (1 << 3) | 1


def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> M31:
            a ^= POLY
    return r


def gpow(a, e):
    r = 1
    while e:
        if e & 1:
            r = gmul(r, a)
        a, e = gmul(a, a), e >> 1
    return r


def ginv(a):
    return gpow(a, (1 << M31) - 2)


def gdet(Mx):
    Mx = [row[:] for row in Mx]
    d = 1
    for c in range(len(Mx)):
        p = next((r for r in range(c, len(Mx)) if Mx[r][c]), None)
        if p is None:
            return 0
        Mx[c], Mx[p] = Mx[p], Mx[c]
        d = gmul(d, Mx[c][c])
        iv = ginv(Mx[c][c])
        for r in range(c + 1, len(Mx)):
            if Mx[r][c]:
                f = gmul(Mx[r][c], iv)
                Mx[r] = [x ^ gmul(f, y) for x, y in zip(Mx[r], Mx[c])]
    return d


def gschur(lam, ys):
    N = len(ys)
    lam = list(lam) + [0] * (N - len(lam))
    num = gdet([[gpow(y, lam[i] + N - 1 - i) for i in range(N)] for y in ys])
    return gmul(num, ginv(gdet([[gpow(y, N - 1 - i) for i in range(N)] for y in ys])))


def gcommittee(ys, r=5):
    s = 0
    for B in itertools.combinations(ys, r):
        p = 1
        for a, b in itertools.combinations(B, 2):
            p = gmul(p, a ^ b)
        s ^= p
    return s


grng = random.Random(31)
R = lambda: grng.randrange(1, 1 << M31)  # noqa: E731
for N, expect in ((5, True), (6, False), (7, True), (8, False), (9, True), (11, True)):
    for _ in range(2):
        ys = [R() for _ in range(N)]
        assert (gcommittee(ys) == gschur([4, 3, 2, 1], ys)) == expect, N
ys = [R() for _ in range(7)]
lag = 0
for a in range(7):
    w = 1
    for c in range(7):
        if c != a:
            w = gmul(w, ys[a] ^ ys[c])
    lag ^= gmul(ys[a], ginv(gmul(w, w)))
vand = 1
for a, b in itertools.combinations(ys, 2):
    vand = gmul(vand, a ^ b)
assert gmul(vand, lag) == gcommittee(ys)
print("(2) over F_2 the committee sum is s_4321 for N = 5, 7, 9, 11 (not for N = 6, 8); seven points: Vand * sum y_a / omega'(y_a)^2")

# ---------------------------------------------------------------- claim 3: boxcar spectra
OFF = 1 << 9


def laurent_mul(a, b):  # F_2 Laurent polynomials as ints with exponent offset OFF
    r, e = 0, 0
    while b:
        if b & 1:
            r ^= a << e
        b >>= 1
        e += 1
    return r >> OFF


for j in range(64):
    k = 1 + 4 * j
    lhs = (1 << (OFF + k)) ^ (1 << (OFF - k))
    box = 0
    for i in range(-2 * j, 2 * j + 1):
        box ^= 1 << (OFF + i)
    T = (1 << (OFF + 1)) ^ (1 << (OFF - 1))
    assert laurent_mul(T, laurent_mul(box, box)) == lhs, j
WT = 1 << 9
BX = [box_T(j, WT) for j in range(64)]
for a, b in itertools.combinations(range(64), 2):
    assert val(BX[a] ^ BX[b]) == 1 << v2(b - a)
for i in range(64):
    s = 0
    for j in range(i + 1):
        if j & i == j:
            s ^= BX[j]
    assert val(s) == i
print("(3) x^k + x^-k = T Box_k^2 over F_2 (j < 64); ord_T(Box_k + Box_k') = 2^v2(j - j'); bit expansion coefficients a_i of order exactly i")

# ---------------------------------------------------------------- claim 4: exact census at 64 from the square-wave model
m, W4 = 4, 20
CH = [lucas(j, WT) for j in range(16)]
dist, pure_same, deep_set = collections.Counter(), 0, []
for cl in itertools.combinations(range(16), 7):
    sk = committee_skeleton([BX[j] for j in cl], W4)
    pc = committee_skeleton([CH[j] for j in cl], W4)
    dist[4 * sk] += 1
    if sk <= 8:
        assert pc == sk
        pure_same += 1
    else:
        assert pc is None or pc > sk
    if 4 * sk == 44:
        assert any({c, (c + 4) % 16, (c + 8) % 16, (c + 12) % 16} <= set(cl) for c in range(4)), cl
assert dict(dist) == {0: 3584, 8: 1536, 16: 3456, 24: 1344, 32: 560, 36: 512, 44: 448}, dist
assert pure_same == 10480
print("(4) exact skeleton census at 64:", dict(sorted(dist.items())), "; all < 48 = 3n/4; skeleton 44 only with a full ball;",
      "pure character model agrees on", pure_same, "and is deeper on the other 960")

# ---------------------------------------------------------------- claim 5: level 128, all class sets through the ball {0, 8, 16, 24}
W5 = 30
BX5 = [box_T(j, WT) for j in range(32)]
ball = [0, 8, 16, 24]
d5 = collections.Counter()
for extra in itertools.combinations([j for j in range(32) if j not in ball], 3):
    d5[4 * committee_skeleton([BX5[j] for j in sorted(ball + list(extra))], W5)] += 1
assert dict(d5) == {64: 2172, 80: 512, 92: 592}, d5
print("(5) level 128 through a full ball:", dict(sorted(d5.items())), "; maximum 92 = 3n/4 - 4, four ticks below the first carry")

# ---------------------------------------------------------------- claim 6: the linear model vanishes on an affine 3-space minus a point
for _ in range(3):
    a0, u, v, w = R(), R(), R(), R()
    pts = [a0 ^ (u if i & 1 else 0) ^ (v if i & 2 else 0) ^ (w if i & 4 else 0) for i in range(7)]
    assert gcommittee(pts) == 0
    plane = [a0, a0 ^ u, a0 ^ v, a0 ^ u ^ v, R(), R(), R()]
    assert gcommittee(plane) != 0
    u2, v2_ = R(), R()
    two = [a0, a0 ^ u, a0 ^ v, a0 ^ u ^ v, a0 ^ u2, a0 ^ v2_, a0 ^ u2 ^ v2_]
    assert gcommittee(two) != 0
print("(6) the F_2-linear model: committee sum 0 on an affine 3-space minus a point; nonzero on one plane, or two planes in different directions")


# ---------------------------------------------------------------- claim 7: the parallelogram law at 64
def pweight(A, mod):
    S, best = set(A), 0
    for p, q, r in itertools.permutations(A, 3):
        s = (q + r - p) % mod
        if q < r and s in S and s not in (p, q, r):
            best = max(best, (1 << v2((q - p) % mod)) + (1 << v2((r - p) % mod)))
    return best


eq = collections.Counter()
for cl in itertools.combinations(range(16), 7):
    if cl[0] != 0:
        break
    w = pweight(cl, 16)
    sk = committee_skeleton([BX[j] for j in cl], W4)
    assert sk <= w - 1, (cl, w, sk)
    if sk == w - 1:
        eq[w] += 1
assert set(eq) == {10, 12}
print("(7) parallelogram law at 64: ord_T excess <= w(A) - 1 on every class set through 0; equality only at w = 10, 12:", dict(eq))
